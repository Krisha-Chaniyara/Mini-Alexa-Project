# Virtual AI Assistant (Mini Alexa)

## Project Description
Mini Alexa is a beginner-friendly, text-based Virtual AI Assistant built with Python. It runs in the terminal, understands simple commands using keyword detection and pattern matching, and responds using predefined rules and functions.

This project is designed for a beginner AI internship submission. It demonstrates basic Artificial Intelligence (AI), Machine Learning (ML), and Deep Learning (DL) concepts using simple Python logic only. The assistant works completely offline.

## Features
- Welcome banner and personalized greeting
- Remembers the user's name during the current session
- Shows the current date and time
- Performs basic calculator operations (+, -, *, /)
- Tells motivational quotes, jokes, and random facts
- Includes a number guessing game (1 to 20, 5 attempts)
- Provides a rule-based activity recommendation
- Demonstrates a simplified perceptron (artificial neuron)
- Shows a help menu
- Handles unknown commands safely
- Exits gracefully with a personalized goodbye

## Requirements
- Python 3.x
- No external libraries or packages
- No internet connection required

Only Python standard library modules are used (`random`, `datetime`, `re`, `math`, `unittest`, etc.).

## Project Structure
```text
virtual-ai-assistant/
├── main.py              # Main program, input loop, and command routing
├── greetings.py         # Welcome banner, name input, greeting/goodbye messages
├── datetime_utils.py    # Current date and time functions
├── calculator.py        # Expression parsing and calculator logic
├── content.py           # Quotes, jokes, facts, and random selection functions
├── game.py              # Number guessing game
├── ai_concepts.py       # Rule-based recommendation and perceptron demo
├── help_menu.py         # Help menu display
├── README.md            # Project documentation
├── test_assistant.py    # Automated unit tests
└── .gitignore           # Ignores Python cache files
```

## Setup Instructions
1. Make sure Python 3.x is installed.
2. Download or copy the `virtual-ai-assistant` folder to your computer.
3. Open a terminal (Command Prompt, PowerShell, or Terminal).
4. Change into the project folder:

```bash
cd virtual-ai-assistant
```

No `pip install` step is needed because this project uses only the Python standard library.

## How to Run the Project
Run the assistant with:

```bash
python main.py
```

On some systems you may need:

```bash
python3 main.py
```

## Available Commands
Type one of these commands in the terminal:

| Command | Description |
|---|---|
| `hello` / `hi` | Greet Mini Alexa |
| `what is your name` | Ask the assistant's name |
| `what is my name` | Hear the name you entered |
| `date` | Show the current date |
| `time` | Show the current time |
| `calculate <expression>` | Calculate a math expression (examples: `calculate 12 + 8`, `what is 12 + 8`) |
| `quote` | Show a motivational quote |
| `joke` | Tell a joke |
| `fact` | Share a random fact |
| `game` | Play the number guessing game |
| `recommend` | Get a time-based activity suggestion |
| `perceptron` | Run the simplified perceptron demonstration |
| `help` | Show the help menu |
| `exit` / `quit` / `bye` / `goodbye` | Close Mini Alexa (also accepts polite forms like `please quit`) |

The calculator accepts exactly two numbers and one operator (`+`, `-`, `*`, `/`).

## Example Usage
```text
Your name: Alex
Nice to meet you, Alex! I am happy to assist you today. Type 'help' to see the available commands.

Alex> what is 12 + 8
Addition result: 12 + 8 = 20

Alex> quote
Here is a motivational quote for you, Alex:
Start where you are. Use what you have. Do what you can. - Arthur Ashe

Alex> bye
Goodbye, Alex! It was nice talking to you. Have a great day!
```

## Machine Learning Concepts (Simple Analogies)

This project is rule-based and offline. It does **not** train or learn from data. The items below are beginner-friendly analogies to ML ideas.

- **Learning user preferences (analogy):** `main.py` (`main()`) stores the name returned by `greetings.py` (`get_user_name()`) in the `user_name` variable and reuses it during the session. This is simple session memory, not real machine learning.
- **Predicting simple outcomes (analogy):** `ai_concepts.py` (`recommend_activity()`) uses the current hour to choose a suggestion. It predicts/selects an outcome using fixed rules, not a trained prediction model.
- **Basic classification (analogy):** `main.py` (`detect_intent()`) uses `if/elif` rules to assign the user's input to a command category (intent). Real ML classifiers can learn from data; this project uses fixed rules.
- **Recommendation logic (analogy, honest):** `content.py` (`get_random_quote()`, `get_random_joke()`, `get_random_fact()`) pick an item from a predefined list using `random.choice()`. This is a random choice (not a real recommender system and not personalized learning).
- **Similarity matching (analogy):** `main.py` (`contains_keyword()`) checks for exact keyword matches (word boundaries). Real ML/NLP systems may use similarity scores; this project uses simple keyword matching.
- **Decision trees (analogy):** The `if/elif` chains in `main.py` (`detect_intent()`) and `ai_concepts.py` (`recommend_activity()`) behave like simple decision-tree branches (each condition leads to a decision).

## AI / ML / DL Demonstrations

### 1. Rule-Based AI (Decision System)
The `recommend` command uses a simple rule-based AI approach in `ai_concepts.py` (`recommend_activity()`).

How it works:
- The program gets the current hour using `datetime`.
- It uses `if/elif/else` rules to decide what activity to suggest.
- Example rules:
  - Morning (5:00-11:59): breakfast or light exercise
  - Afternoon (12:00-16:59): lunch or productive work/study
  - Evening (17:00-20:59): relax or enjoy a hobby
  - Night (21:00-4:59): rest or sleep

This is a basic AI decision system because it follows rules to make a decision based on input (time).

### 2. Simplified Perceptron (DL Concept Demo)
The `perceptron` command demonstrates how a single artificial neuron works in `ai_concepts.py` (`perceptron_demo()` / `calculate_perceptron()`).

How it works (forward propagation):
- The user enters 2 or 3 numeric inputs.
- The program uses fixed, hand-picked weights and a fixed bias (not trained or learned from data).
- It calculates the weighted sum.
- It applies a step activation function.
- It produces an output (0 or 1).

Forward propagation flow:

```text
inputs -> weights and bias -> activation -> output
```

Weighted sum formula (2 inputs):

```text
Weighted Sum = (Input1 x Weight1) + (Input2 x Weight2) + Bias
```

For 3 inputs:

```text
Weighted Sum = (Input1 x Weight1) + (Input2 x Weight2) + (Input3 x Weight3) + Bias
```

- A **weight** controls how much influence an input has on the result.
- A **bias** shifts the decision threshold up or down.

Activation rule:
- If weighted sum > 0, output = 1
- Otherwise, output = 0

This is only a conceptual demonstration. The project does **not** train a real machine learning or deep learning model.

## How to Run Tests
From inside the `virtual-ai-assistant` folder, run:

```bash
python -m unittest discover -v
```

You can also compile-check the project files with:

```bash
python -m compileall -q .
```

## Notes
- The assistant works offline.
- No external APIs or third-party packages are used.
- Invalid input is handled safely so the program does not crash.
