from langchain_core.tools import tool

from app.knowledge.vector_store import VectorStoreService


vector_service = VectorStoreService()


@tool
def knowledge_search(query: str) -> str:
    """
    Search the internal company knowledge base.
    Use this tool when the user asks about company policies,
    products, services, support procedures, or other internal information.
    """

    try:

        results = vector_service.search(
            query=query,
            k=4
        )

        if not results:
            return "No relevant information found."

        formatted_results = []

        for document in results:

            source = document.metadata.get(
                "source",
                "unknown"
            )

            formatted_results.append(
                f"Source: {source}\n"
                f"Content: {document.page_content}"
            )

        return "\n\n---\n\n".join(
            formatted_results
        )

    except Exception as e:

        return f"Knowledge search failed: {str(e)}"