"""
Problem: E-Commerce Bill Calculator
Write a function calculate_total(price, quantity=1, discount=0.0, tax_rate=0.05) that:
1. Applies the percentage discount (0.0 to 1.0) to the subtotal before tax.
2. Applies sales tax on the discounted amount.
3. Returns the final payable amount rounded to 2 decimal places.
"""


def calculate_total(price, quantity=1, discount=0.0, tax_rate=0.05):
    subtotal = price * quantity
    discounted_amount = subtotal - (subtotal * discount)
    total = discounted_amount + (discounted_amount * tax_rate)
    return round(total, 2)


print(calculate_total(price=5000))                       # 5250.0
print(calculate_total(30000, 5, 0.3, 0.05))              # 110250.0
print(calculate_total(199.99, quantity=2, discount=0.15)) # 356.98
