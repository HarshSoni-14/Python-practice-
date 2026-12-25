"""
Problem: Safe Calculator
Build a crash-proof, menu-driven CLI calculator using modular functions and try/except.
Handle invalid menu choices, non-numeric inputs (ValueError), and division by zero (ZeroDivisionError).
"""


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def multi(a, b):
    return a * b


def divide(a, b):
    return a / b


while True:
    print("\n--- Calculator ---")
    print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Exit")

    try:
        choice = int(input("Enter operation (1-5): "))

        if choice in [1, 2, 3, 4]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                print("Result:", add(a, b))
            elif choice == 2:
                print("Result:", sub(a, b))
            elif choice == 3:
                print("Result:", multi(a, b))
            elif choice == 4:
                print("Result:", divide(a, b))
        elif choice == 5:
            print("Exiting...")
            break
        else:
            print("Enter a valid choice (1-5).")
    except ValueError:
        print("Enter a valid numeric value.")
    except ZeroDivisionError:
        print("Division by 0 is not defined.")
      
