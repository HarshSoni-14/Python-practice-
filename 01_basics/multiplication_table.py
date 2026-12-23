"""
Problem: Smart Multiplication Table (Even-Only Filter)
Take an integer n as input from the user. Using a for loop,
generate its multiplication table from 1 to 10, but print only
those steps where the resulting product is an even number.
"""

n = int(input("enter your int: "))
for x in range(1, 11):
    if (n * x % 2 == 0):
        print(f"{n}x{x}={n*x}")
      
