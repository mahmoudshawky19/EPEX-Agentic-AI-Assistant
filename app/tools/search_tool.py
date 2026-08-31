import os

from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient


load_dotenv()


@tool
def web_search(query: str) -> str:
    """
    Search the web for up-to-date information.
    Use this tool when the user asks about recent, current,
    or information that may have changed over time.
    """

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return "Web search is not configured."

    client = TavilyClient(api_key=api_key)

    try:
        response = client.search(
            query=query,
            search_depth="advanced",
            max_results=5
        )

        results = response.get("results", [])

        if not results:
            return "No search results found."

        formatted_results = []

        for result in results:
            title = result.get("title", "")
            content = result.get("content", "")
            url = result.get("url", "")

            formatted_results.append(
                f"Title: {title}\n"
                f"Content: {content}\n"
                f"URL: {url}"
            )

        return "\n\n---\n\n".join(formatted_results)

    except Exception as e:
        return f"Search failed: {str(e)}"