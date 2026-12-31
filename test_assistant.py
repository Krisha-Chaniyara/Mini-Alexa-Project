"""Automated tests for the Mini Alexa virtual assistant.

Run with:
    python -m unittest discover -v
or:
    python -m unittest -v test_assistant.py
"""

import os
import sys
import io
import unittest

# Ensure local imports work when tests are run from another directory.
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)
from contextlib import redirect_stdout
from datetime import datetime
from unittest.mock import patch

from ai_concepts import calculate_perceptron, perceptron_demo, recommend_activity, step_activation
from calculator import calculate, parse_expression
from content import FACTS, JOKES, QUOTES, get_random_fact, get_random_joke, get_random_quote
from datetime_utils import get_current_date, get_current_time
from game import play_guessing_game
from greetings import build_goodbye, build_greeting, get_user_name
from help_menu import get_help_text, print_help
from main import detect_intent, handle_command, normalize_input


class TestGreetings(unittest.TestCase):
    """Tests for greeting and name handling."""

    def test_build_greeting_contains_name(self):
        message = build_greeting("Alex")
        self.assertIn("Alex", message)
        self.assertIn("Nice to meet you", message)

    def test_build_goodbye_contains_name(self):
        message = build_goodbye("Alex")
        self.assertIn("Alex", message)
        self.assertIn("Goodbye", message)

    def test_get_user_name_returns_entered_name(self):
        outputs = []

        def fake_input(prompt=""):
            return "  Alex  "

        def fake_print(message=""):
            outputs.append(message)

        name = get_user_name(input_func=fake_input, output_func=fake_print)
        self.assertEqual(name, "Alex")

    def test_get_user_name_defaults_when_blank(self):
        outputs = []

        def fake_input(prompt=""):
            return "   "

        def fake_print(message=""):
            outputs.append(message)

        name = get_user_name(input_func=fake_input, output_func=fake_print)
        self.assertEqual(name, "Friend")
        self.assertTrue(any("Friend" in str(message) for message in outputs))

    def test_get_user_name_handles_eof(self):
        outputs = []

        def eof_input(prompt=""):
            raise EOFError()

        def fake_print(message=""):
            outputs.append(message)

        name = get_user_name(input_func=eof_input, output_func=fake_print)
        self.assertEqual(name, "Friend")
        self.assertTrue(any("Friend" in str(message) for message in outputs))


class TestDateTimeUtils(unittest.TestCase):
    """Tests for date and time functions."""

    def test_get_current_date_formats_date(self):
        fixed = datetime(2026, 5, 10, 14, 30, 0)
        result = get_current_date(now=fixed)
        self.assertEqual(result, "Today's date is Sunday, May 10, 2026.")

    def test_get_current_time_formats_time(self):
        fixed = datetime(2026, 5, 10, 14, 5, 0)
        result = get_current_time(now=fixed)
        self.assertEqual(result, "The current time is 02:05 PM.")


class TestCalculator(unittest.TestCase):
    """Tests for calculator parsing and operations."""

    def test_parse_expression(self):
        left, operator, right = parse_expression("calculate 12 + 8")
        self.assertEqual((left, operator, right), (12.0, "+", 8.0))

    def test_addition(self):
        result = calculate("calculate 12 + 8")
        self.assertIn("20", result)

    def test_subtraction(self):
        result = calculate("calculate 20 - 5")
        self.assertIn("15", result)

    def test_multiplication(self):
        result = calculate("calculate 6 * 4")
        self.assertIn("24", result)

    def test_division(self):
        result = calculate("calculate 15 / 3")
        self.assertIn("5", result)

    def test_decimal_calculation(self):
        result = calculate("calculate 7.5 + 2.5")
        self.assertIn("10", result)

    def test_division_by_zero(self):
        result = calculate("calculate 10 / 0")
        self.assertIn("Division by zero", result)

    def test_invalid_expression(self):
        result = calculate("calculate twelve plus eight")
        self.assertIn("calculation error", result.lower())
        self.assertIn("valid expression", result.lower())

    def test_extra_operands_rejected(self):
        result = calculate("calculate 12 + 8 + 5")
        self.assertIn("calculation error", result.lower())
        self.assertIn("exactly two numbers", result.lower())

    def test_incomplete_expression_rejected(self):
        result = calculate("calculate 12 +")
        self.assertIn("calculation error", result.lower())

    def test_empty_calculation(self):
        result = calculate("calculate")
        self.assertIn("provide a math expression", result.lower())


class TestContent(unittest.TestCase):
    """Tests for random content functions."""

    def test_quote_selection(self):
        with patch("content.random.choice", return_value=QUOTES[0]) as mock_choice:
            result = get_random_quote()
        self.assertEqual(result, QUOTES[0])
        mock_choice.assert_called_once_with(QUOTES)

    def test_joke_selection(self):
        with patch("content.random.choice", return_value=JOKES[0]) as mock_choice:
            result = get_random_joke()
        self.assertEqual(result, JOKES[0])
        mock_choice.assert_called_once_with(JOKES)

    def test_fact_selection(self):
        with patch("content.random.choice", return_value=FACTS[0]) as mock_choice:
            result = get_random_fact()
        self.assertEqual(result, FACTS[0])
        mock_choice.assert_called_once_with(FACTS)

    def test_content_lists_are_not_empty(self):
        self.assertGreater(len(QUOTES), 0)
        self.assertGreater(len(JOKES), 0)
        self.assertGreater(len(FACTS), 0)


class TestGame(unittest.TestCase):
    """Tests for the number guessing game."""

    def test_winning_condition(self):
        inputs = iter(["10"])
        output = io.StringIO()

        result = play_guessing_game(
            secret_number=10,
            max_attempts=5,
            input_func=lambda prompt="": next(inputs),
            output_func=lambda message="": output.write(str(message) + "\n"),
        )

        self.assertTrue(result["won"])
        self.assertEqual(result["attempts_used"], 1)
        self.assertIn("You win", output.getvalue())

    def test_attempt_limit(self):
        inputs = iter(["1", "2", "3", "4", "5"])
        output = io.StringIO()

        result = play_guessing_game(
            secret_number=10,
            max_attempts=5,
            input_func=lambda prompt="": next(inputs),
            output_func=lambda message="": output.write(str(message) + "\n"),
        )

        self.assertFalse(result["won"])
        self.assertEqual(result["attempts_used"], 5)
        text = output.getvalue()
        self.assertIn("Game over", text)
        self.assertIn("10", text)

    def test_invalid_input_does_not_crash(self):
        inputs = iter(["abc", "10"])
        output = io.StringIO()

        result = play_guessing_game(
            secret_number=10,
            max_attempts=5,
            input_func=lambda prompt="": next(inputs),
            output_func=lambda message="": output.write(str(message) + "\n"),
        )

        self.assertTrue(result["won"])
        self.assertEqual(result["attempts_used"], 2)
        self.assertIn("not a valid whole number", output.getvalue())

    def test_game_eof_handling(self):
        def eof_input(prompt=""):
            raise EOFError()

        output = io.StringIO()
        result = play_guessing_game(
            secret_number=10,
            max_attempts=5,
            input_func=eof_input,
            output_func=lambda message="": output.write(str(message) + "\n"),
        )

        self.assertFalse(result["won"])
        self.assertTrue(result.get("interrupted"))
        self.assertIn("interrupted", output.getvalue().lower())


class TestAIConcepts(unittest.TestCase):
    """Tests for rule-based recommendation and perceptron demo."""

    def test_recommendation_morning(self):
        result = recommend_activity(current_hour=8)
        self.assertIn("morning", result.lower())
        self.assertIn("breakfast", result.lower())

    def test_recommendation_afternoon(self):
        result = recommend_activity(current_hour=14)
        self.assertIn("afternoon", result.lower())

    def test_recommendation_evening(self):
        result = recommend_activity(current_hour=19)
        self.assertIn("evening", result.lower())

    def test_recommendation_night(self):
        result = recommend_activity(current_hour=23)
        self.assertIn("night", result.lower())

    def test_step_activation(self):
        self.assertEqual(step_activation(0.5), 1)
        self.assertEqual(step_activation(0), 0)
        self.assertEqual(step_activation(-1), 0)

    def test_perceptron_output_zero(self):
        result = calculate_perceptron([0, 0], weights=[0.7, 0.3], bias=-0.5)
        self.assertEqual(result["output"], 0)
        self.assertAlmostEqual(result["weighted_sum"], -0.5)

    def test_perceptron_output_one(self):
        result = calculate_perceptron([1, 1], weights=[0.7, 0.3], bias=-0.5)
        self.assertEqual(result["output"], 1)
        self.assertAlmostEqual(result["weighted_sum"], 0.5)

    def test_perceptron_three_inputs(self):
        result = calculate_perceptron([1, 1, 1], weights=[0.5, 0.3, 0.2], bias=-0.6)
        self.assertEqual(result["output"], 1)

    def test_perceptron_demo_interactive(self):
        inputs = iter(["2", "1", "1"])
        output = io.StringIO()

        result = perceptron_demo(
            input_func=lambda prompt="": next(inputs),
            output_func=lambda message="": output.write(str(message) + "\n"),
        )

        self.assertEqual(result["output"], 1)
        text = output.getvalue()
        self.assertIn("Perceptron output: 1", text)
        self.assertIn("Weighted Sum", text)

    def test_perceptron_demo_eof_handling(self):
        def eof_input(prompt=""):
            raise EOFError()

        output = io.StringIO()
        result = perceptron_demo(
            input_func=eof_input,
            output_func=lambda message="": output.write(str(message) + "\n"),
        )

        self.assertIn("error", result)
        self.assertIn("interrupted", output.getvalue().lower())


class TestMainRouting(unittest.TestCase):
    """Tests for command normalization and routing."""

    def test_normalize_input(self):
        self.assertEqual(normalize_input("  HeLLo   WORLD  "), "hello world")

    def test_detect_intent(self):
        self.assertEqual(detect_intent("calculate 2 + 2"), "calculate")
        self.assertEqual(detect_intent("what is the date"), "date")
        self.assertEqual(detect_intent("tell me the time"), "time")
        self.assertEqual(detect_intent("tell me a joke"), "joke")
        self.assertEqual(detect_intent("random fact"), "fact")
        self.assertEqual(detect_intent("play game"), "game")
        self.assertEqual(detect_intent("recommend something"), "recommend")
        self.assertEqual(detect_intent("perceptron demo"), "perceptron")
        self.assertEqual(detect_intent("help"), "help")
        self.assertEqual(detect_intent("bye"), "exit")

    def test_command_detection_avoids_false_play_match(self):
        # "display" contains "play" as letters, but it should NOT trigger game.
        self.assertEqual(detect_intent("display current date"), "date")
        self.assertEqual(detect_intent("show current time"), "time")
        self.assertEqual(detect_intent("please display the time"), "time")

    def test_command_detection_varied_phrasing(self):
        self.assertEqual(detect_intent("what day is it"), "date")
        self.assertEqual(detect_intent("current time please"), "time")
        self.assertEqual(detect_intent("i want to play a game"), "game")
        self.assertEqual(detect_intent("guessing game"), "game")
        self.assertEqual(detect_intent("tell me a motivational quote"), "quote")
        self.assertEqual(detect_intent("share a random fact"), "fact")
        self.assertEqual(detect_intent("give me a recommendation"), "recommend")
        self.assertEqual(detect_intent("run perceptron demo"), "perceptron")
        self.assertEqual(detect_intent("quit"), "exit")
        self.assertEqual(detect_intent("exit"), "exit")

    def test_unrelated_words_do_not_trigger_commands(self):
        self.assertEqual(detect_intent("I had a playful day"), "unknown")
        self.assertEqual(detect_intent("this is random text"), "unknown")

    def test_unknown_command_handling(self):
        output = io.StringIO()
        with redirect_stdout(output):
            should_continue = handle_command("blorb xyz", "Alex")

        self.assertTrue(should_continue)
        text = output.getvalue()
        self.assertIn("did not understand", text.lower())
        self.assertIn("help", text.lower())

    def test_exit_command_handling(self):
        output = io.StringIO()
        with redirect_stdout(output):
            should_continue = handle_command("bye", "Alex")

        self.assertFalse(should_continue)
        text = output.getvalue()
        self.assertIn("Goodbye, Alex", text)

    def test_quit_and_exit_commands(self):
        for command in ["quit", "exit"]:
            output = io.StringIO()
            with redirect_stdout(output):
                should_continue = handle_command(command, "Alex")
            self.assertFalse(should_continue)
            self.assertIn("Goodbye, Alex", output.getvalue())

    def test_help_command_handling(self):
        output = io.StringIO()
        with redirect_stdout(output):
            should_continue = handle_command("help", "Alex")

        self.assertTrue(should_continue)
        text = output.getvalue()
        self.assertIn("calculate", text.lower())
        self.assertIn("exit", text.lower())


class TestHelpMenu(unittest.TestCase):
    """Tests for the help menu."""

    def test_help_text_contains_commands(self):
        text = get_help_text().lower()
        for command in ["hello", "your name", "my name", "date", "time", "calculate", "quote", "joke", "fact", "game", "recommend", "perceptron", "help", "exit"]:
            self.assertIn(command, text)

    def test_print_help_outputs_text(self):
        output = io.StringIO()
        with redirect_stdout(output):
            print_help()
        self.assertIn("Mini Alexa", output.getvalue())


class TestNewRequirements(unittest.TestCase):
    """Tests for newly requested fixes (items 4-7)."""

    def test_perceptron_rejects_nan_inf_inputs(self):
        with self.assertRaises(ValueError):
            calculate_perceptron([float("nan"), 1])
        with self.assertRaises(ValueError):
            calculate_perceptron([float("inf"), 1])
        with self.assertRaises(ValueError):
            calculate_perceptron([float("-inf"), 1])

    def test_perceptron_demo_rejects_non_finite_input(self):
        inputs = iter(["2", "nan", "1"])
        output = io.StringIO()
        result = perceptron_demo(
            input_func=lambda prompt="": next(inputs),
            output_func=lambda message="": output.write(str(message) + "\n"),
        )
        self.assertIn("error", result)
        self.assertIn("finite", output.getvalue().lower())

    def test_exit_command_variations(self):
        for command in ["goodbye", "exit!", "quit.", "please quit"]:
            normalized = normalize_input(command)
            self.assertEqual(detect_intent(normalized), "exit", msg=command)

    def test_exit_negative_case_do_not_exit(self):
        self.assertNotEqual(detect_intent(normalize_input("do not exit")), "exit")
        self.assertEqual(detect_intent(normalize_input("do not exit")), "unknown")

    def test_natural_calculator_phrasing(self):
        self.assertEqual(detect_intent(normalize_input("what is 12 + 8")), "calculate")
        self.assertEqual(detect_intent(normalize_input("what's 12 / 4?")), "calculate")
        self.assertIn("20", calculate("what is 12 + 8"))
        self.assertIn("3", calculate("what's 12 / 4?"))

    def test_name_questions_still_work(self):
        self.assertEqual(detect_intent(normalize_input("what is your name")), "assistant_name")
        self.assertEqual(detect_intent(normalize_input("what is my name")), "user_name")

    def test_quote_joke_fact_include_user_name(self):
        with patch("main.get_random_quote", return_value="QUOTE"), \
             patch("main.get_random_joke", return_value="JOKE"), \
             patch("main.get_random_fact", return_value="FACT"):
            for command, label in [("quote", "QUOTE"), ("joke", "JOKE"), ("fact", "FACT")]:
                output = io.StringIO()
                with redirect_stdout(output):
                    handle_command(command, "Alex")
                text = output.getvalue()
                self.assertIn("Alex", text, msg=command)
                self.assertIn(label, text, msg=command)


class TestNaturalLanguageCalculator(unittest.TestCase):
    """Tests for natural-language calculator understanding."""

    def test_acceptance_examples(self):
        cases = [
            ("Tell me the sum of 12 and 8", "20"),
            ("Add 15 to 25", "40"),
            ("Subtract 5 from 20", "15"),
            ("Difference between 20 and 5", "15"),
            ("Multiply 6 by 4", "24"),
            ("Product of 6 and 4", "24"),
            ("Divide 20 by 4", "5"),
            ("20 divided by 4", "5"),
            ("What is 12.5 plus 7.5", "20"),
            ("Calculate 12 + 8", "20"),
        ]
        for expression, expected in cases:
            with self.subTest(expression=expression):
                result = calculate(expression)
                self.assertIn(expected, result)
                self.assertTrue(result.lower().startswith(("addition", "subtraction", "multiplication", "division")))

    def test_natural_language_patterns(self):
        cases = [
            ("What is the sum of 12 plus 8?", "20"),
            ("Add 12 and 8.", "20"),
            ("Can you add 15 to 25?", "40"),
            ("Find the difference between 20 and 5.", "15"),
            ("Subtract 5 from 20.", "15"),
            ("What is the product of 6 and 4?", "24"),
            ("Multiply 6 by 4.", "24"),
            ("Divide 20 by 4.", "5"),
            ("What is 20 divided by 4?", "5"),
            ("Calculate the result of 12 plus 8.", "20"),
        ]
        for expression, expected in cases:
            with self.subTest(expression=expression):
                self.assertIn(expected, calculate(expression))

    def test_decimal_and_negative_numbers(self):
        self.assertIn("3", calculate("What is 1.5 plus 1.5"))
        self.assertIn("-2", calculate("Subtract 5 from 3"))
        self.assertIn("2", calculate("Add -5 to 7"))

    def test_reversed_subtraction_order(self):
        self.assertIn("15", calculate("Subtract 5 from 20"))
        self.assertNotIn("-15", calculate("Subtract 5 from 20"))

    def test_invalid_and_incomplete_inputs(self):
        for expression in ["", None, "add apples and oranges", "sum of 12 and", "multiply by 4"]:
            with self.subTest(expression=expression):
                result = calculate(expression)
                self.assertIn("calculation error", result.lower())

    def test_extra_operands_rejected(self):
        result = calculate("add 12 and 8 and 5")
        self.assertIn("calculation error", result.lower())
        self.assertIn("two numbers", result.lower())

    def test_division_by_zero_natural_language(self):
        result = calculate("Divide 10 by 0")
        self.assertIn("division by zero", result.lower())

    def test_detect_intent_recognizes_natural_calculation(self):
        phrases = [
            "Tell me the sum of 12 and 8",
            "Add 15 to 25",
            "Subtract 5 from 20",
            "Difference between 20 and 5",
            "Multiply 6 by 4",
            "Product of 6 and 4",
            "Divide 20 by 4",
            "20 divided by 4",
        ]
        for phrase in phrases:
            with self.subTest(phrase=phrase):
                self.assertEqual(detect_intent(normalize_input(phrase)), "calculate")

    def test_detect_intent_does_not_misclassify_ordinary_sentences(self):
        phrases = [
            "I had a playful day",
            "add me to your list",
            "what is your name",
            "what is the date",
            "tell me a joke",
        ]
        for phrase in phrases:
            with self.subTest(phrase=phrase):
                self.assertNotEqual(detect_intent(normalize_input(phrase)), "calculate", msg=phrase)


if __name__ == "__main__":
    unittest.main()
