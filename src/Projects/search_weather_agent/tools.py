from langchain_nimble import NimbleSearchTool
from langchain.tools import tool

search_tool = NimbleSearchTool(
    output_format="markdown",
)

@tool
def google_search(query: str) -> str:
    """
    Perform a Google search using the NimbleSearchTool.

    Args:
        query (str): The search query.

    Returns:
        str: The search results in markdown format.
    """
    return search_tool.invoke(
        {
            "query": query,
            "max_results": 5,
            "search_depth": "deep",
        }
    )


@tool
def weather_tool(location: str) -> str:
    """
    Get the weather information for a given location.

    Args:
        location (str): The location to get the weather for.

    Returns:
        str: The weather information for the given location.
    """
    return f"Weather information for {location}: 30°C, sunny"  # Replace with actual weather data retrieval logic

ALL_TOOLS = [google_search, weather_tool]
