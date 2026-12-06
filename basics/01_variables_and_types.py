"""Lesson 1: Variables, basic data types, and user input/output."""

# 1. Variables store values by name (no type declaration needed).
name = "Alex"          # str (text)
age = 25               # int (whole number)
coffee_price = 4.50    # float (decimal number)
is_learning = True     # bool (True or False)

# 2. f-strings let you embed variables directly inside text.
print(f"Hi {name}, age {age}.")
print(f"Coffee costs ${coffee_price:.2f}. Learning Python? {is_learning}")

# 3. Basic arithmetic
cups_per_week = 5
weekly_cost = coffee_price * cups_per_week
print(f"Weekly coffee cost ({cups_per_week} cups): ${weekly_cost:.2f}")

# 4. Checking types with type()
print("Types:", type(name).__name__, type(age).__name__, type(coffee_price).__name__)

# 5. Interactive input (uncomment the lines below when you want to try input())
# user_name = input("What is your name? ")
# print(f"Welcome to Python, {user_name}!")
