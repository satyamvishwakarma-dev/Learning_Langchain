from langchain_core.tools import tool

@tool
def add_expense(expense: str) -> str:
    """
    Add an expense to the expense tracker.

    Args:
        expense (str): The expense to add.

    Returns:
        str: Confirmation message.
    """
    # Here you would add the logic to save the expense to a database or file
    return f"Expense '{expense}' added successfully!"


@tool
def get_expenses() -> str:
    """
    Retrieve all expenses from the expense tracker.

    Returns:
        str: A list of all expenses.
    """
    # Here you would add the logic to retrieve expenses from a database or file
    return "List of all expenses."


