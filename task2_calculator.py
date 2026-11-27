# CodSoft Task 2: Advanced Command-Line Calculator
import math

OPERATIONS = {
    "+": "Addition",
    "-": "Subtraction",
    "*": "Multiplication",
    "/": "Division",
    "//": "Floor division",
    "%": "Modulus (remainder)",
    "**": "Power",
    "sqrt": "Square root",
}


def calculate(operation, first, second=None):
    """Calculate one operation and return its result."""
    if operation == "+":
        return first + second
    if operation == "-":
        return first - second
    if operation == "*":
        return first * second
    if operation == "/":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    if operation == "//":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first // second
    if operation == "%":
        if second == 0:
            raise ZeroDivisionError("Cannot find a remainder with zero.")
        return first % second
    if operation == "**":
        return first ** second
    if operation == "sqrt":
        if first < 0:
            raise ValueError("Square root of a negative number is not real.")
        return math.sqrt(first)
    raise ValueError("Unknown operation.")


def main():
    history = []
    print("=== Advanced Calculator ===")
    print("Supports +, -, *, /, //, %, **, and sqrt")
    print("Type 'history' to view calculations or 'q' to quit.\n")

    while True:
        operation = input("Operation: ").strip().lower()
        if operation in ("q", "quit", "exit"):
            print("Calculator closed. Goodbye!")
            break
        if operation == "history":
            if history:
                print("\n--- Calculation History ---")
                for item in history:
                    print(item)
                print()
            else:
                print("No calculations yet.\n")
            continue
        if operation not in OPERATIONS:
            print("Choose one of: +, -, *, /, //, %, **, sqrt, history, q.\n")
            continue

        try:
            first = float(input("Enter the number: "))
            if operation == "sqrt":
                result = calculate(operation, first)
                expression = "sqrt({:g})".format(first)
            else:
                second = float(input("Enter the second number: "))
                result = calculate(operation, first, second)
                expression = "{:g} {} {:g}".format(first, operation, second)

            line = "{} = {:g}".format(expression, result)
            print("Result:", line.split(" = ", 1)[1], "\n")
            history.append(line)
        except ValueError as error:
            # Distinguish invalid numeric input from an invalid square root.
            if "could not convert" in str(error):
                print("Please enter a valid number.\n")
            else:
                print("Error:", error, "\n")
        except ZeroDivisionError as error:
            print("Error:", error, "\n")
        except OverflowError:
            print("That result is too large to calculate.\n")


if __name__ == "__main__":
    main()
