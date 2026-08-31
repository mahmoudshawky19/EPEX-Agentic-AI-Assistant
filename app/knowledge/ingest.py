from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.knowledge.vector_store import VectorStoreService


KNOWLEDGE_DIR = Path("app/knowledge")

def load_documents():

    documents = []

    for file_path in KNOWLEDGE_DIR.glob("*.txt"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        document = Document(
            page_content=content,
            metadata={
                "source": file_path.name,
                "category": "epex_knowledge"
            }
        )

        documents.append(document)

    return documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    return splitter.split_documents(documents)


def main():

    documents = load_documents()

    if not documents:
        print("No knowledge documents found.")
        return

    chunks = split_documents(documents)

    print(
        f"Loaded {len(documents)} documents."
    )

    print(
        f"Created {len(chunks)} chunks."
    )

    vector_service = VectorStoreService()

    vector_store = vector_service.get_vector_store()

    vector_store.add_documents(chunks)

    print(
        "Knowledge base successfully indexed."
    )


if __name__ == "__main__":
    main()