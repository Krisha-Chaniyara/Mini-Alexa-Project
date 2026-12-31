"""Predefined content and random selection helpers for Mini Alexa.

Conceptual ML analogy (recommendation logic): these functions "recommend" a
quote, joke, or fact by picking one from a predefined list. To be honest, this
is just a random choice (not a real ML recommender system and not learned from
user data). It is only a simple analogy.
"""

import random


QUOTES = [
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "The only way to do great work is to love what you do. - Steve Jobs",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
    "Start where you are. Use what you have. Do what you can. - Arthur Ashe",
    "Dream big and dare to fail. - Norman Vaughan",
    "Small steps every day lead to big results.",
    "Your future is created by what you do today, not tomorrow.",
]

JOKES = [
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the math book sad? Because it had too many problems.",
    "What do you call a robot that takes the long way around? R2-Detour!",
    "Why did the student eat his homework? Because the teacher said it was a piece of cake!",
    "Why did the smartphone need glasses? It lost its contacts!",
]

FACTS = [
    "Honey never spoils. Archaeologists have found edible honey in ancient tombs.",
    "The Earth takes about 365.25 days to orbit the Sun, which is why we have leap years.",
    "Octopuses have three hearts and blue blood.",
    "A group of flamingos is called a flamboyance.",
    "Bananas are berries, but strawberries are not.",
    "The human brain uses about 20 percent of the body's energy.",
    "Lightning can be hotter than the surface of the Sun.",
]


def get_random_quote(rng=None):
    """
    Return a random motivational quote.

    Conceptual analogy only: this looks like a recommendation, but it is a
    random selection from a fixed list (no learning from data).

    Args:
        rng: Optional random-compatible object with a choice() method.

    Returns:
        str: A motivational quote.
    """
    chooser = rng if rng is not None else random
    return chooser.choice(QUOTES)


def get_random_joke(rng=None):
    """
    Return a random joke.

    Conceptual analogy only: random selection from a fixed list, not a real
    personalized recommendation model.

    Args:
        rng: Optional random-compatible object with a choice() method.

    Returns:
        str: A joke.
    """
    chooser = rng if rng is not None else random
    return chooser.choice(JOKES)


def get_random_fact(rng=None):
    """
    Return a random fact.

    Conceptual analogy only: random selection from a fixed list, not a real
    personalized recommendation model.

    Args:
        rng: Optional random-compatible object with a choice() method.

    Returns:
        str: An interesting fact.
    """
    chooser = rng if rng is not None else random
    return chooser.choice(FACTS)
