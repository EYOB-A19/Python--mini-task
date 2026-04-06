# Data Science Bootcamp Projects

This repository contains a series of Python programming exercises designed for a data science bootcamp. The exercises are organized into progressive difficulty levels, starting from basic programming concepts and building up to more complex structures like functions and user interfaces. These projects demonstrate fundamental Python skills essential for data science, including input handling, loops, conditionals, and modular code design.

## Project Structure

- `Level1.py`: Basic factorial calculation using loops.
- `Level2.py`: Finding the maximum value in a list.
- `Level3.py`: A command-line calculator with multiple operations.

## Levels

### Level 1: Factorial Calculator

This program introduces basic input handling and iterative computation. It calculates the factorial of a number entered by the user using a for loop.

**Key Concepts:**

- User input with `input()`
- For loops
- Basic arithmetic operations

**Example Usage:**

```
python Level1.py
Enter a number: 5
Factorial of 5 is 120
```

### Level 2: Largest Number Finder

This exercise demonstrates list iteration and comparison logic to identify the largest number in a predefined list.

**Key Concepts:**

- List data structures
- Loop iteration
- Conditional statements

**Example Output:**

```
The largest number is: 90
```

**Usage:**

```
python Level2.py
```

### Level 3: CLI Calculator

A more advanced program that implements a command-line interface for basic arithmetic operations. It uses functions to organize code and provides a menu-driven interface.

**Key Concepts:**

- Function definitions
- While loops for menus
- Error handling (division by zero)
- User choice handling

**Features:**

- Addition, subtraction, multiplication, division
- Input validation
- Loop until user chooses to exit

**Example Usage:**

```
python Level3.py

--- Simple Calculator ---
1. Add
2. Subtract
3. Multiply
4. Divide
5. Exit
Enter choice (1-5): 1
Enter first number: 10
Enter second number: 5
Result: 15.0
```

## Requirements

- Python 3.x (tested with Python 3.8+)

## Installation

1. Ensure Python 3.x is installed on your system.
2. Clone or download this repository.
3. No additional dependencies are required.

## Running the Projects

Navigate to the project directory and run each level individually:

```bash
cd "c:\DATA SCEINCE BOOTCAMP PROJECTS"
python Level1.py
python Level2.py
python Level3.py
```

## Learning Objectives

By completing these exercises, you'll gain proficiency in:

- Basic Python syntax and data types
- Control structures (loops, conditionals)
- Function creation and modular programming
- User input and output handling
- Error prevention and handling

## Troubleshooting

- **Input Errors:** Ensure you enter valid numbers when prompted. Non-numeric input may cause errors.
- **Division by Zero:** In Level 3, attempting to divide by zero displays an error message instead of crashing.
- **Python Version:** If you encounter syntax errors, verify you're using Python 3.x.
- **File Paths:** Run the scripts from the correct directory to avoid import issues (though these scripts don't import external files).

## Contributing

Feel free to enhance these exercises by adding more levels, improving error handling, or incorporating data science libraries like NumPy or Pandas in future versions.
