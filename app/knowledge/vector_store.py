import os

from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams


load_dotenv()


class VectorStoreService:

    def __init__(self):

        self.qdrant_url = os.getenv(
            "QDRANT_URL",
            "http://localhost:6333"
        )

        self.collection_name = os.getenv(
            "QDRANT_COLLECTION",
            "knowledge_base"
        )

        self.client = QdrantClient(
            url=self.qdrant_url
        )

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self._create_collection_if_not_exists()

        self.vector_store = QdrantVectorStore(
            client=self.client,
            collection_name=self.collection_name,
            embedding=self.embeddings
        )

    def _create_collection_if_not_exists(self):

        collections = self.client.get_collections()

        exists = any(
            collection.name == self.collection_name
            for collection in collections.collections
        )

        if exists:
            print(
                f"Collection '{self.collection_name}' already exists."
            )
            return

        print(
            f"Creating collection '{self.collection_name}'..."
        )

        self.client.create_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )

        print(
            f"Collection '{self.collection_name}' created."
        )

    def get_vector_store(self):

        return self.vector_store

    def search(
        self,
        query: str,
        k: int = 4
    ):

        return self.vector_store.similarity_search(
            query,
            k=k
        )