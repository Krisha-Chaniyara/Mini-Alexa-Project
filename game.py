"""Number guessing game for Mini Alexa."""

import random


def play_guessing_game(secret_number=None, max_attempts=5, input_func=input, output_func=print):
    """
    Play a number guessing game with the user.

    The game picks a number between 1 and 20. The player gets a limited number
    of attempts to guess it.

    Args:
        secret_number (int, optional): The number to guess. If None, a random
            number between 1 and 20 is chosen.
        max_attempts (int): Maximum number of guesses allowed.
        input_func: Function used to read input (for testing).
        output_func: Function used to display messages (for testing).

    Returns:
        dict: A summary with keys 'won' (bool), 'secret_number' (int), and
            'attempts_used' (int).
    """
    if secret_number is None:
        secret_number = random.randint(1, 20)

    output_func("Let's play the Number Guessing Game!")
    output_func("I am thinking of a number between 1 and 20.")
    output_func(f"You have {max_attempts} attempts to guess it.")

    attempts_used = 0

    for attempt in range(1, max_attempts + 1):
        attempts_used = attempt
        output_func(f"Attempt {attempt} of {max_attempts}")
        try:
            raw_guess = input_func("Enter your guess: ").strip()
        except (EOFError, KeyboardInterrupt):
            output_func("")
            output_func("Game interrupted. Returning to the main menu.")
            return {
                "won": False,
                "secret_number": secret_number,
                "attempts_used": attempts_used,
                "interrupted": True,
            }

        try:
            guess = int(raw_guess)
        except ValueError:
            output_func("That is not a valid whole number. This attempt is used.")
            if attempt < max_attempts:
                output_func("Please try again with a number between 1 and 20.")
            continue

        if guess < 1 or guess > 20:
            output_func("Please guess a number between 1 and 20. This attempt is used.")
            continue

        if guess == secret_number:
            output_func(f"Correct! You guessed the number in {attempt} attempt(s). You win!")
            return {
                "won": True,
                "secret_number": secret_number,
                "attempts_used": attempts_used,
            }

        if guess > secret_number:
            output_func("Too high.")
        else:
            output_func("Too low.")

        if attempt < max_attempts:
            remaining = max_attempts - attempt
            output_func(f"You have {remaining} attempt(s) left.")

    output_func(f"Game over! You used all {max_attempts} attempts.")
    output_func(f"The correct number was {secret_number}. Better luck next time!")
    return {
        "won": False,
        "secret_number": secret_number,
        "attempts_used": attempts_used,
    }
