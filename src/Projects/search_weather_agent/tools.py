from langchain.tools import tool
from langchain_nimble import NimbleSearchTool

search_tool = NimbleSearchTool(output_format="markdown")


@tool
def web_search(query: str) -> str:
    """Search the web and return the top results as markdown.

    Args:
        query: The search query.

    Returns:
        The search results in markdown, or an error message.
    """
    try:
        return search_tool.invoke({"query": query, "max_results": 5})
    except Exception as e:
        return f"Web search failed: {e}"


@tool
def weather_tool(location: str) -> str:
    """Get the current weather for a location.

    Args:
        location: The city or place to check.

    Returns:
        A weather summary for the location.
    """
    # Placeholder: replace with a real weather API call.
    return f"Weather for {location}: 30°C, sunny (mock data)"


ALL_TOOLS = [web_search, weather_tool]