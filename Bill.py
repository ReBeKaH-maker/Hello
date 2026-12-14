def calculate_balance(amount_due, amount_paid):
    return amount_due - amount_paid


bill = calculate_balance(4, 2.5)
print(f"He should pay: {bill:.2f}")