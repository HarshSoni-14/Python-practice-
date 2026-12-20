"""
Problem: Daily Expense Analyzer
Ask the user for the number of expenses made today. Using a for loop, collect all expense amounts into a list and calculate:
1. Total Expense
2. Highest Expense
3. Average Expense (rounded to 2 decimal places)
"""

n = int(input("Enter how many times you spent today: "))
expenses = []

for i in range(n):
    amount = float(input("Enter spent value: "))
    expenses.append(amount)

total_expenses = sum(expenses)
highest_expense = max(expenses)
avg_expense = total_expenses / n

print(f"Total expense: {total_expenses:.2f}")
print(f"Highest expense: {highest_expense:.2f}")
print(f"Average expense: {avg_expense:.2f}")
