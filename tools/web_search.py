
from ddgs import DDGS
from smolagents import tool


@tool
def web_search(query: str) -> str:
    """
    Search the internet for relevant information.

    Args:
        query: The search query to look up.
    """

    try:
        results = DDGS().text(
            query,
            max_results=5
        )

        if not results:
            return "No search results found."

        formatted_results = []

        for index, result in enumerate(results, 1):
            formatted_results.append(
                f"Result {index}\n"
                f"Title: {result.get('title', '')}\n"
                f"URL: {result.get('href', '')}\n"
                f"Summary: {result.get('body', '')}"
            )

        return "\n\n".join(formatted_results)

    except Exception as error:
        return f"Search failed: {error}"
