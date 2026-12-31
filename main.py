"""Main entry point for the Mini Alexa virtual assistant.

This module controls the conversation loop, normalizes user input,
detects intent using keyword and pattern matching, and routes commands
to the appropriate module.
"""

import re

from ai_concepts import perceptron_demo, recommend_activity
from calculator import calculate
from content import get_random_fact, get_random_joke, get_random_quote
from datetime_utils import get_current_date, get_current_time
from game import play_guessing_game
from greetings import build_goodbye, build_greeting, get_user_name, print_welcome_banner
from help_menu import print_help


EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye"}


def normalize_input(user_input):
    """
    Normalize user input for command detection.

    Converts text to lowercase, strips surrounding spaces, and collapses
    repeated whitespace.

    Args:
        user_input (str): Raw user input.

    Returns:
        str: Normalized input text.
    """
    if user_input is None:
        return ""
    return " ".join(user_input.strip().lower().split())


def contains_keyword(text, keyword):
    """
    Check whether a keyword appears as a whole word in text.

    This is a simple keyword-matching approach (a basic form of text matching).
    Conceptual ML analogy (similarity matching): real ML systems often compare
    how similar texts are using scores. Here we only check for an exact keyword
    match, which is simpler and rule-based.

    Args:
        text (str): Normalized user input.
        keyword (str): Keyword to search for.

    Returns:
        bool: True if the keyword is found.
    """
    pattern = r"\b" + re.escape(keyword) + r"\b"
    return re.search(pattern, text) is not None


def is_exit_command(text):
    """
    Return True if the input is an exit command.

    Supports common exit phrases such as "exit", "quit", "bye", "goodbye",
    and polite/punctuated forms like "please quit", "exit!", or "quit.".
    Sentences that negate exit intent (for example "do not exit") are not
    treated as exit commands.
    """
    cleaned = text.strip().lower().strip("!.?, ")
    cleaned = " ".join(cleaned.split())

    # Do not exit when the user is explicitly asking not to exit.
    negation_phrases = ["do not exit", "don't exit", "dont exit", "never exit", "do not quit", "don't quit", "dont quit"]
    for phrase in negation_phrases:
        if phrase in cleaned:
            return False

    if cleaned in EXIT_COMMANDS:
        return True

    # Allow polite forms like "please quit" / "please exit".
    if cleaned.startswith("please "):
        requested = cleaned[len("please "):].strip()
        if requested in EXIT_COMMANDS:
            return True

    return False


def is_math_expression(text):
    """
    Check whether the text looks like a simple math expression.

    This helps route inputs like "12 + 8" to the calculator while avoiding
    accidental matches inside unrelated sentences.
    """
    expression_pattern = r"^\s*calculate\s+.+$"
    direct_pattern = r"^\s*-?\d+(?:\.\d+)?\s*[\+\-\*/]\s*-?\d+(?:\.\d+)?\s*$"
    return re.search(expression_pattern, text) is not None or re.search(direct_pattern, text) is not None


def is_natural_math_question(text):
    """
    Check for natural calculator phrasing like "what is 12 + 8" or "what's 12 / 4?".

    The text must contain a math expression. This avoids routing name questions
    such as "what is your name" to the calculator.
    """
    has_math = re.search(r"-?\d+(?:\.\d+)?\s*[\+\-\*/]\s*-?\d+(?:\.\d+)?", text) is not None
    starts_like_question = (
        text.startswith("what is ")
        or text.startswith("what's ")
        or text.startswith("whats ")
    )
    return starts_like_question and has_math


def is_natural_calculation_request(text):
    """
    Check for natural-language calculation requests.

    Requires both a calculation phrase and at least two numbers to avoid
    misclassifying ordinary sentences as calculator commands.
    """
    numbers = re.findall(r"-?\d+(?:\.\d+)?", text)
    if len(numbers) < 2:
        return False

    calc_patterns = [
        r"\badd\s+-?\d+(?:\.\d+)?\s+(?:and|to)\s+-?\d+(?:\.\d+)?\b",
        r"\bsum\s+of\s+-?\d+(?:\.\d+)?\s+(?:and|plus)\s+-?\d+(?:\.\d+)?\b",
        r"\bsubtract\s+-?\d+(?:\.\d+)?\s+from\s+-?\d+(?:\.\d+)?\b",
        r"\bdifference\s+between\s+-?\d+(?:\.\d+)?\s+and\s+-?\d+(?:\.\d+)?\b",
        r"\bmultiply\s+-?\d+(?:\.\d+)?\s+(?:by|and)\s+-?\d+(?:\.\d+)?\b",
        r"\bproduct\s+of\s+-?\d+(?:\.\d+)?\s+(?:and|by)\s+-?\d+(?:\.\d+)?\b",
        r"\bdivide\s+-?\d+(?:\.\d+)?\s+by\s+-?\d+(?:\.\d+)?\b",
        r"-?\d+(?:\.\d+)?\s+plus\s+-?\d+(?:\.\d+)?",
        r"-?\d+(?:\.\d+)?\s+minus\s+-?\d+(?:\.\d+)?",
        r"-?\d+(?:\.\d+)?\s+times\s+-?\d+(?:\.\d+)?",
        r"-?\d+(?:\.\d+)?\s+divided\s+by\s+-?\d+(?:\.\d+)?",
    ]
    return any(re.search(pattern, text) for pattern in calc_patterns)


def detect_intent(text):
    """
    Detect the user's intent from normalized text.

    Uses simple keyword detection and pattern matching.

    Conceptual ML analogy (basic classification): this function assigns the
    user's input to a category (intent) using if/elif rules. Real ML classifiers
    can learn patterns from data, but this project uses fixed rules only.

    Conceptual ML analogy (decision trees): the if/elif chain works like a
    simple decision tree, where each condition is a branch that leads to a
    decision.

    Args:
        text (str): Normalized user input.

    Returns:
        str: The detected intent name.
    """
    if not text:
        return "empty"

    # Exit commands have highest priority.
    if is_exit_command(text):
        return "exit"

    # Help command.
    if (
        text == "help"
        or text == "menu"
        or contains_keyword(text, "help")
        or "commands" in text
        or "show menu" in text
    ):
        return "help"

    # Name questions first so "what is your name" is not treated as math.
    if "your name" in text:
        return "assistant_name"

    if "my name" in text or "who am i" in text:
        return "user_name"

    # Calculator command (specific patterns only).
    if (
        text.startswith("calculate")
        or contains_keyword(text, "calculate")
        or is_math_expression(text)
        or is_natural_math_question(text)
        or is_natural_calculation_request(text)
    ):
        return "calculate"

    # Date and time detection.
    if contains_keyword(text, "date") or "day is it" in text or "today's date" in text:
        return "date"

    if contains_keyword(text, "time") or "current time" in text:
        return "time"

    # Content commands.
    if contains_keyword(text, "quote") or contains_keyword(text, "motivation") or contains_keyword(text, "motivational"):
        return "quote"

    if contains_keyword(text, "joke") or contains_keyword(text, "funny"):
        return "joke"

    if contains_keyword(text, "fact") or contains_keyword(text, "facts"):
        return "fact"

    # AI concept commands.
    if (
        contains_keyword(text, "recommend")
        or contains_keyword(text, "recommendation")
        or contains_keyword(text, "suggestion")
        or contains_keyword(text, "suggest")
        or "what should i do" in text
        or contains_keyword(text, "activity")
    ):
        return "recommend"

    if (
        contains_keyword(text, "perceptron")
        or contains_keyword(text, "neuron")
        or "deep learning" in text
        or "artificial neuron" in text
    ):
        return "perceptron"

    # Game command (use word boundaries to avoid matching words like "display").
    if (
        contains_keyword(text, "game")
        or contains_keyword(text, "guess")
        or contains_keyword(text, "play")
        or "guessing game" in text
        or "number game" in text
    ):
        return "game"

    # Friendly small talk (simple pattern matching).
    if contains_keyword(text, "hello") or contains_keyword(text, "hi") or contains_keyword(text, "hey"):
        return "hello"

    return "unknown"


def handle_command(user_input, user_name):
    """
    Handle one user command.

    Args:
        user_input (str): The raw user input.
        user_name (str): The stored user name.

    Returns:
        bool: True if the assistant should continue running, False to exit.
    """
    normalized = normalize_input(user_input)
    intent = detect_intent(normalized)

    if intent == "empty":
        print("Please type a command. Type 'help' to see the available options.")
        return True

    if intent == "exit":
        print(build_goodbye(user_name))
        return False

    if intent == "help":
        print_help()
        return True

    if intent == "date":
        print(get_current_date())
        return True

    if intent == "time":
        print(get_current_time())
        return True

    if intent == "calculate":
        # Pass the original input so the calculator can parse the expression.
        result = calculate(user_input)
        print(result)
        return True

    if intent == "quote":
        # Recommendation-style content selection (conceptual analogy only):
        # we pick a random quote from a predefined list. This is not a real
        # ML recommender and does not learn from user data.
        print(f"Here is a motivational quote for you, {user_name}:")
        print(get_random_quote())
        return True

    if intent == "joke":
        # Recommendation-style content selection (conceptual analogy only):
        # random choice from a predefined list, not learned personalization.
        print(f"Here is a joke for you, {user_name}:")
        print(get_random_joke())
        return True

    if intent == "fact":
        # Recommendation-style content selection (conceptual analogy only):
        # random choice from a predefined list, not learned personalization.
        print(f"Here is a random fact for you, {user_name}:")
        print(get_random_fact())
        return True

    if intent == "game":
        play_guessing_game()
        return True

    if intent == "recommend":
        print("Sure! Here is a suggestion for you:")
        print(recommend_activity())
        return True

    if intent == "perceptron":
        print("Great choice! Let's explore a simple artificial neuron.")
        perceptron_demo()
        return True

    if intent == "hello":
        print("Hello! How can I help you today? Type 'help' to see commands.")
        return True

    if intent == "assistant_name":
        print("My name is Mini Alexa. I am your virtual assistant.")
        return True

    if intent == "user_name":
        print(f"Your name is {user_name}. I remembered it for this session!")
        return True

    print("Sorry, I did not understand that command. Type 'help' to see what I can do.")
    return True


def main():
    """Run the Mini Alexa assistant conversation loop."""
    print_welcome_banner()
    # Conceptual ML analogy (learning user preferences): we store the user's
    # name in a variable and reuse it during this session. This is simple
    # session memory only (not real learning and not saved to a file).
    user_name = get_user_name()
    print(build_greeting(user_name))

    while True:
        try:
            user_input = input(f"\n{user_name}> ")
        except (EOFError, KeyboardInterrupt):
            # Handle unexpected end of input gracefully.
            print()
            print(build_goodbye(user_name))
            break

        should_continue = handle_command(user_input, user_name)
        if not should_continue:
            break


if __name__ == "__main__":
    main()
