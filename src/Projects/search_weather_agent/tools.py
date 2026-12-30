from re import search

from langchain_nimble import NimbleSearchTool
from langchain.tools import tool

search_tool = NimbleSearchTool(
    k = 5,
    parsing_type = "markdown"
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
    return search_tool.invoke(query)


