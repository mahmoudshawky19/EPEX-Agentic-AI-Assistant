from langchain_core.tools import tool

from app.knowledge.vector_store import VectorStoreService


vector_service = VectorStoreService()


@tool
def knowledge_search(query: str) -> str:
    """
    Search the EPEX internal knowledge base.

    Use this tool when the user asks about EPEX,
    its tools, supported platforms, or tool capabilities.
    """

    results = vector_service.search(
        query=query,
        k=3
    )

    if not results:
        return "No relevant information was found in the EPEX knowledge base."

    output = []

    for document in results:

        source = document.metadata.get(
            "source",
            "unknown"
        )

        output.append(
            f"Source: {source}\n"
            f"{document.page_content}"
        )

    return "\n\n---\n\n".join(output)