"""Lesson 2: Conditionals (if / elif / else) and comparison operators."""

budget = 50.00
spent = 35.00

remaining = budget - spent
print(f"Budget: ${budget:.2f} | Spent: ${spent:.2f} | Remaining: ${remaining:.2f}")

if remaining > 20:
    print("Status: You are well within budget.")
elif remaining >= 0:
    print("Status: Getting close to your budget limit.")
else:
    print("Status: Over budget!")

# Logical operators: and, or, not
is_weekend = True
has_coupon = False

if is_weekend and not has_coupon:
    print("Tip: Check for weekend deals before buying.")
elif is_weekend or has_coupon:
    print("Tip: Good time to save!")
