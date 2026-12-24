"""
Problem: Safe Divider
Take two numbers from the user and divide them safely using try/except.
Keep prompting until valid inputs are provided, handling ValueError and ZeroDivisionError.
"""

while True:
    try:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))
        calculate = n1 / n2
        print(f"Result: {round(calculate, 2)}")
        break
    except ValueError:
        print("Enter a valid number.")
    except ZeroDivisionError:
        print("Not divisible by 0.")
      
