"""Simple AI, rule-based, and perceptron demonstrations for Mini Alexa."""

import math
from datetime import datetime

# Hand-picked perceptron values for demonstration only (not trained or learned from data).
# A weight controls how much influence an input has on the result.
PERCEPTRON_WEIGHTS_2_INPUTS = [0.7, 0.3]
PERCEPTRON_WEIGHTS_3_INPUTS = [0.5, 0.3, 0.2]

# A bias shifts the decision threshold up or down.
# These bias values are also hand-picked for demonstration only.
PERCEPTRON_BIAS_2_INPUTS = -0.5
PERCEPTRON_BIAS_3_INPUTS = -0.6


def recommend_activity(current_hour=None):
    """
    Recommend an activity based on the current time of day.

    Conceptual ML analogy (predicting simple outcomes): this function predicts
    a suitable suggestion from the current hour. It is rule-based, not a real
    trained prediction model.

    Conceptual ML analogy (decision trees): the if/elif/else rules act like
    branches in a simple decision tree.

    Args:
        current_hour (int, optional): Hour in 24-hour format (0-23). If None,
            the current system hour is used.

    Returns:
        str: An activity recommendation message.
    """
    if current_hour is None:
        current_hour = datetime.now().hour

    if not isinstance(current_hour, int) or current_hour < 0 or current_hour > 23:
        return "I could not determine the time. Please try again later."

    # Rule-based AI decision system: choose an activity based on the hour.
    if 5 <= current_hour < 12:
        time_of_day = "morning"
        suggestion = "have a healthy breakfast or do some light exercise"
    elif 12 <= current_hour < 17:
        time_of_day = "afternoon"
        suggestion = "eat lunch or focus on productive work or study"
    elif 17 <= current_hour < 21:
        time_of_day = "evening"
        suggestion = "relax, go for a walk, or spend time on a hobby"
    else:
        time_of_day = "night"
        suggestion = "rest, unwind, and get enough sleep"

    return (
        f"Rule-based AI recommendation ({time_of_day}, {current_hour:02d}:00): "
        f"I recommend that you {suggestion}."
    )


def step_activation(weighted_sum):
    """
    Apply a step activation function.

    Args:
        weighted_sum (float): The weighted sum plus bias.

    Returns:
        int: 1 if weighted_sum > 0, otherwise 0.
    """
    return 1 if weighted_sum > 0 else 0


def calculate_perceptron(inputs, weights=None, bias=None):
    """
    Calculate the output of a simplified perceptron.

    This demonstrates forward propagation:
    inputs -> weights and bias -> activation -> output.
    The values are calculated with fixed, hand-picked weights and bias
    (not trained or learned from data).

    Args:
        inputs (list[float]): Two or three numeric input values.
        weights (list[float], optional): Weights for each input.
        bias (float, optional): Bias value added to the weighted sum.

    Returns:
        dict: Calculation details including weighted sum and output.

    Raises:
        ValueError: If inputs are not valid or lengths do not match.
    """
    if not isinstance(inputs, list) or len(inputs) not in (2, 3):
        raise ValueError("Please provide 2 or 3 numeric inputs.")

    for value in inputs:
        if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(float(value)):
            raise ValueError("All inputs must be valid finite numbers (not NaN or infinity).")

    if weights is None:
        if len(inputs) == 2:
            weights = PERCEPTRON_WEIGHTS_2_INPUTS
        else:
            weights = PERCEPTRON_WEIGHTS_3_INPUTS

    if bias is None:
        bias = PERCEPTRON_BIAS_2_INPUTS if len(inputs) == 2 else PERCEPTRON_BIAS_3_INPUTS

    if len(weights) != len(inputs):
        raise ValueError("The number of weights must match the number of inputs.")

    for weight_value in weights:
        if not isinstance(weight_value, (int, float)) or isinstance(weight_value, bool) or not math.isfinite(float(weight_value)):
            raise ValueError("Weights must be valid finite numbers.")

    if not isinstance(bias, (int, float)) or isinstance(bias, bool) or not math.isfinite(float(bias)):
        raise ValueError("Bias must be a valid finite number.")

    weighted_products = []
    for index, (input_value, weight_value) in enumerate(zip(inputs, weights), start=1):
        product = float(input_value) * float(weight_value)
        weighted_products.append(
            {
                "index": index,
                "input": float(input_value),
                "weight": float(weight_value),
                "product": float(product),
            }
        )

    weighted_sum = sum(item["product"] for item in weighted_products) + float(bias)
    output = step_activation(weighted_sum)

    return {
        "inputs": [float(value) for value in inputs],
        "weights": [float(value) for value in weights],
        "bias": float(bias),
        "weighted_products": weighted_products,
        "weighted_sum": float(weighted_sum),
        "output": output,
    }


def _format_number(value):
    """Format numbers for display."""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def perceptron_demo(input_func=input, output_func=print):
    """
    Run an interactive simplified perceptron demonstration.

    The user enters 2 or 3 numeric inputs. The function uses fixed, hand-picked
    weights and a fixed bias to calculate the perceptron output.

    Forward propagation (demonstration):
    inputs -> weights and bias -> activation -> output.

    Args:
        input_func: Function used to read input (for testing).
        output_func: Function used to display messages (for testing).

    Returns:
        dict: The perceptron calculation result, or an error summary.
    """
    output_func("Simplified Perceptron Demonstration")
    output_func("A perceptron takes inputs, multiplies them by weights, adds a bias,")
    output_func("and uses a step activation function to produce 0 or 1.")
    output_func("This demo uses hand-picked weights/bias (not trained or learned from data).")
    output_func("Forward propagation flow: inputs -> weights and bias -> activation -> output.")
    output_func("")

    try:
        count_text = input_func("How many inputs do you want to use (2 or 3)? ").strip()
    except (EOFError, KeyboardInterrupt):
        output_func("")
        output_func("Perceptron demo interrupted. Returning to the main menu.")
        return {"error": "Interrupted."}

    if count_text not in ("2", "3"):
        output_func("Invalid choice. Please enter 2 or 3.")
        return {"error": "Invalid input count."}

    input_count = int(count_text)
    inputs = []

    for number in range(1, input_count + 1):
        try:
            raw_value = input_func(f"Enter input {number}: ").strip()
        except (EOFError, KeyboardInterrupt):
            output_func("")
            output_func("Perceptron demo interrupted. Returning to the main menu.")
            return {"error": "Interrupted."}

        try:
            value = float(raw_value)
        except ValueError:
            output_func("Invalid input. Please enter numeric values only.")
            return {"error": "Invalid numeric input."}

        if not math.isfinite(value):
            output_func("Invalid input. Please enter a finite number (not NaN or infinity).")
            return {"error": "Non-finite numeric input."}

        inputs.append(value)

    try:
        result = calculate_perceptron(inputs)
    except ValueError as error:
        output_func(f"Perceptron error: {error}")
        return {"error": str(error)}

    output_func("")
    output_func("Forward propagation (step by step):")
    for item in result["weighted_products"]:
        output_func(
            f"Input{item['index']} ({_format_number(item['input'])}) x "
            f"Weight{item['index']} ({_format_number(item['weight'])}) = "
            f"{_format_number(item['product'])}"
        )

    product_sum = sum(item["product"] for item in result["weighted_products"])
    output_func(f"Sum of weighted inputs = {_format_number(product_sum)}")
    output_func(f"Bias = {_format_number(result['bias'])} (shifts the decision threshold)")
    output_func(
        "Weighted Sum = "
        + " + ".join(
            f"(Input{item['index']} x Weight{item['index']})"
            for item in result["weighted_products"]
        )
        + " + Bias"
    )
    output_func(
        f"Weighted Sum = {_format_number(product_sum)} + {_format_number(result['bias'])} = "
        f"{_format_number(result['weighted_sum'])}"
    )
    output_func("Activation rule (step activation): if weighted sum > 0, output is 1; otherwise output is 0.")
    output_func(f"Perceptron output: {result['output']}")

    return result
