"""Date and time utility functions for Mini Alexa."""

from datetime import datetime


def get_current_date(now=None):
    """
    Return the current system date as a readable string.

    Args:
        now (datetime, optional): A datetime object for testing. Uses the
            current system time when not provided.

    Returns:
        str: The formatted current date.
    """
    if now is None:
        now = datetime.now()
    formatted_date = now.strftime("%A, %B %d, %Y")
    return f"Today's date is {formatted_date}."


def get_current_time(now=None):
    """
    Return the current system time as a readable string.

    Args:
        now (datetime, optional): A datetime object for testing. Uses the
            current system time when not provided.

    Returns:
        str: The formatted current time.
    """
    if now is None:
        now = datetime.now()
    formatted_time = now.strftime("%I:%M %p")
    return f"The current time is {formatted_time}."
