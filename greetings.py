"""Greeting and user-name handling for Mini Alexa."""

ASSISTANT_NAME = "Mini Alexa"


def print_welcome_banner():
    """Display a welcome banner introducing Mini Alexa."""
    line = "=" * 50
    print(line)
    print("      Welcome to Mini Alexa - Your Virtual AI Assistant")
    print(line)
    print(f"Hello! I am {ASSISTANT_NAME}, your text-based assistant.")
    print("I am here to help you with simple tasks offline.")
    print(line)


def get_user_name(input_func=input, output_func=print):
    """
    Ask the user for their name and return it.

    Conceptual ML analogy (learning user preferences): the returned name is
    stored by the main program and reused during the session. This is simple
    session memory only, not real machine learning.

    Args:
        input_func: Function used to read user input (for testing).
        output_func: Function used to display messages (for testing).

    Returns:
        str: The user's name, or 'Friend' if no name is entered.
    """
    output_func("What is your name?")
    try:
        name = input_func("Your name: ").strip()
    except (EOFError, KeyboardInterrupt):
        output_func("")
        output_func("No name entered. I will call you Friend.")
        return "Friend"

    if not name:
        output_func("I did not catch your name, so I will call you Friend.")
        return "Friend"
    return name


def build_greeting(name):
    """
    Build a polite greeting message for the user.

    Args:
        name (str): The user's name.

    Returns:
        str: A friendly greeting message.
    """
    return (
        f"Nice to meet you, {name}! I am happy to assist you today. "
        "Type 'help' to see the available commands."
    )


def build_goodbye(name):
    """
    Build a personalized goodbye message.

    Args:
        name (str): The user's name.

    Returns:
        str: A friendly goodbye message.
    """
    return f"Goodbye, {name}! It was nice talking to you. Have a great day!"
