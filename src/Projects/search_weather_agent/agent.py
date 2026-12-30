from langchain.agents import create_agent
from langchain_groq import ChatGroq
from tools import ALL_TOOLS



def get_agent() -> create_agent:
    """
    Create and return a LangChain agent with the specified tools.

    Returns:
        create_agent: A LangChain agent instance.
    """
    agent = create_agent(
        llm=ChatGroq(
            model="gpt-4o",
            temperature=0.7
        ),
        tools=ALL_TOOLS,
        verbose=True
    )
    return agent