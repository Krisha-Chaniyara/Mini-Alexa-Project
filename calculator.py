"""Calculator functions for Mini Alexa.

Supports addition, subtraction, multiplication, and division without using eval().
"""

import re


SUPPORTED_OPERATORS = {"+", "-", "*", "/"}


def _extract_numbers(text):
    """Extract numeric tokens (integers/decimals, optional leading minus)."""
    return re.findall(r"-?\d+(?:\.\d+)?", text)


def _parse_natural_language_expression(cleaned):
    """
    Parse supported natural-language calculator requests.

    Returns:
        tuple: (left_number, operator, right_number) when a supported pattern matches.

    Raises:
        ValueError: If a pattern is recognized but operands are invalid/ambiguous.
    """
    # Each pattern returns (left, right, operator) in the correct order.
    patterns = [
        # Addition
        (r"\badd\s+(-?\d+(?:\.\d+)?)\s+(?:and|to)\s+(-?\d+(?:\.\d+)?)\b", "+", "normal"),
        (r"\bsum\s+of\s+(-?\d+(?:\.\d+)?)\s+(?:and|plus)\s+(-?\d+(?:\.\d+)?)\b", "+", "normal"),
        (r"(-?\d+(?:\.\d+)?)\s+plus\s+(-?\d+(?:\.\d+)?)", "+", "normal"),
        # Subtraction
        (r"\bsubtract\s+(-?\d+(?:\.\d+)?)\s+from\s+(-?\d+(?:\.\d+)?)\b", "-", "reverse"),
        (r"\bdifference\s+between\s+(-?\d+(?:\.\d+)?)\s+and\s+(-?\d+(?:\.\d+)?)\b", "-", "normal"),
        (r"(-?\d+(?:\.\d+)?)\s+minus\s+(-?\d+(?:\.\d+)?)", "-", "normal"),
        # Multiplication
        (r"\bmultiply\s+(-?\d+(?:\.\d+)?)\s+(?:by|and)\s+(-?\d+(?:\.\d+)?)\b", "*", "normal"),
        (r"\bproduct\s+of\s+(-?\d+(?:\.\d+)?)\s+(?:and|by)\s+(-?\d+(?:\.\d+)?)\b", "*", "normal"),
        (r"(-?\d+(?:\.\d+)?)\s+times\s+(-?\d+(?:\.\d+)?)", "*", "normal"),
        # Division
        (r"\bdivide\s+(-?\d+(?:\.\d+)?)\s+by\s+(-?\d+(?:\.\d+)?)\b", "/", "normal"),
        (r"(-?\d+(?:\.\d+)?)\s+divided\s+by\s+(-?\d+(?:\.\d+)?)", "/", "normal"),
    ]

    for pattern, operator, order in patterns:
        match = re.search(pattern, cleaned)
        if not match:
            continue

        numbers = _extract_numbers(cleaned)
        if len(numbers) != 2:
            raise ValueError(
                "I can only calculate expressions with exactly two numbers. "
                "Please provide two numbers and one operation."
            )

        first_text, second_text = match.groups()
        first_number = float(first_text)
        second_number = float(second_text)

        if order == "reverse":
            # "subtract 5 from 20" means 20 - 5
            return second_number, operator, first_number
        return first_number, operator, second_number

    return None


def parse_expression(expression):
    """
    Parse a simple math expression into two numbers and one operator.

    Supports standard expressions (e.g. "12 + 8") and common natural-language
    calculator requests (e.g. "sum of 12 and 8", "subtract 5 from 20").

    Args:
        expression (str): The expression to parse, such as "12 + 8",
            "calculate 12 + 8", or "what is 12 + 8".

    Returns:
        tuple: (left_number, operator, right_number) when parsing succeeds.

    Raises:
        ValueError: If the expression is missing or not in a supported format.
    """
    if expression is None:
        raise ValueError("No expression was provided.")

    cleaned = expression.strip().lower()
    if cleaned.startswith("calculate"):
        cleaned = cleaned[len("calculate"):].strip()
    elif cleaned.startswith("what is"):
        cleaned = cleaned[len("what is"):].strip()
    elif cleaned.startswith("what's"):
        cleaned = cleaned[len("what's"):].strip()
    elif cleaned.startswith("whats"):
        cleaned = cleaned[len("whats"):].strip()

    # Remove common trailing punctuation from natural phrasing (e.g. "12 / 4?").
    cleaned = cleaned.strip().rstrip("?.! ")

    if not cleaned:
        raise ValueError("Please provide a math expression to calculate.")

    # Strict match: exactly two numbers and one supported operator.
    # This prevents extra operands/operators from being silently ignored.
    pattern = r"^\s*(-?\d+(?:\.\d+)?)\s*([\+\-\*/])\s*(-?\d+(?:\.\d+)?)\s*$"
    match = re.match(pattern, cleaned)
    if match:
        left_text, operator, right_text = match.groups()
        left_number = float(left_text)
        right_number = float(right_text)
        return left_number, operator, right_number

    # Try supported natural-language calculator phrasing.
    natural_result = _parse_natural_language_expression(cleaned)
    if natural_result is not None:
        return natural_result

    # If there are more than 2 numbers, give a clear message.
    numbers = _extract_numbers(cleaned)
    if len(numbers) > 2:
        raise ValueError(
            "I can only calculate expressions with exactly two numbers. "
            "Please provide two numbers and one operation."
        )

    raise ValueError(
        "Please enter a valid expression with exactly two numbers and one operator "
        "(+ , -, *, /). Example: calculate 12 + 8"
    )


def _format_number(value):
    """Format a number so whole numbers are shown without .0."""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def calculate(expression):
    """
    Calculate the result of a simple math expression.

    Args:
        expression (str): The user-provided expression.

    Returns:
        str: A friendly message containing the result or an error message.
    """
    try:
        left_number, operator, right_number = parse_expression(expression)
    except ValueError as error:
        return f"Calculation error: {error}"

    if operator == "+":
        result = left_number + right_number
        symbol_name = "Addition"
    elif operator == "-":
        result = left_number - right_number
        symbol_name = "Subtraction"
    elif operator == "*":
        result = left_number * right_number
        symbol_name = "Multiplication"
    elif operator == "/":
        if right_number == 0:
            return "Calculation error: Division by zero is not allowed. Please try another number."
        result = left_number / right_number
        symbol_name = "Division"
    else:
        return "Calculation error: Unsupported operator. Please use +, -, *, or /."

    left_display = _format_number(left_number)
    right_display = _format_number(right_number)
    result_display = _format_number(result)

    return (
        f"{symbol_name} result: {left_display} {operator} {right_display} = {result_display}"
    )
