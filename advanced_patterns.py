"""
Problem: Advanced Pattern Collection
Generate 4 advanced loop & boundary-logic patterns based on user selection:
1. Palindromic Number Pyramid
2. Symmetric Odd-Number Half-Diamond
3. Hollow Pyramid Cutout
4. 'Z' Pattern (2D Grid Logic)
"""


def palindromic_number_pyramid(n):
    for x in range(n):
        for y in range(n - x - 1):
            print(" ", end=" ")
        for y in range(x + 1):
            print(y + 1, end=" ")
        for y in range(x, 0, -1):
            print(y, end=" ")
        print()


def odd_number_half_diamond(n):
    if n % 2 == 0:
        print("Please enter an odd number of rows for a symmetric pattern.")
        return

    for x in range(n):
        if x <= n // 2:
            for y in range(2 * x + 1):
                print(y + 1, end=" ")
        else:
            for y in range(2 * n - 2 * x - 1):
                print(y + 1, end=" ")
        print()


def hollow_pyramid_cutout(n):
    for x in range(n):
        for y in range(n - x):
            print("*", end=" ")
        if x == 0:
            for y in range(n - 1):
                print("*", end=" ")
        else:
            for y in range(2 * x - 1):
                print(" ", end=" ")
            for y in range(n - x):
                print("*", end=" ")
        print()


def z_pattern(n):
    for row in range(n):
        for col in range(n):
            if row == 0 or row == n - 1 or row + col == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


print("Choose a pattern:")
print("1. Palindromic Number Pyramid")
print("2. Symmetric Odd-Number Half-Diamond")
print("3. Hollow Pyramid Cutout")
print("4. 'Z' Pattern")

choice = int(input("\nEnter your choice (1-4): "))
rows = int(input("Enter number of rows: "))
print()

if choice == 1:
    palindromic_number_pyramid(rows)
elif choice == 2:
    odd_number_half_diamond(rows)
elif choice == 3:
    hollow_pyramid_cutout(rows)
elif choice == 4:
    z_pattern(rows)
else:
    print("Invalid choice! Please select between 1 and 4.")
  
