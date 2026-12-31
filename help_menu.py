"""Help menu for Mini Alexa."""


def get_help_text():
    """
    Return the help menu text for Mini Alexa.

    Returns:
        str: Formatted help text showing available commands.
    """
    lines = [
        "Mini Alexa - Available Commands",
        "-" * 45,
        "hello / hi            Greet Mini Alexa",
        "what is your name     Ask the assistant's name",
        "what is my name       Show the name you entered",
        "date                  Show the current date",
        "time                  Show the current time",
        "calculate <expression> Calculate a math problem",
        "                      Examples: calculate 12 + 8",
        "                      what is 12 + 8",
        "quote                 Show a motivational quote",
        "joke                  Tell a joke",
        "fact                  Share a random fact",
        "game                  Play the number guessing game",
        "recommend             Get a time-based activity suggestion",
        "perceptron            Run the simplified perceptron demo",
        "help                  Show this help menu",
        "exit / quit / bye     Close Mini Alexa",
        "                      (also: goodbye, please quit)",
        "-" * 45,
        "Tip: Type a command and press Enter.",
    ]
    return "\n".join(lines)


def print_help():
    """Display the help menu with available commands."""
    print(get_help_text())
