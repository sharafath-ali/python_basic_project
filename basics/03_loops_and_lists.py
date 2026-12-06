"""Lesson 3: Lists and loops (for and while)."""

# A list holds an ordered collection of items.
expenses = [12.50, 4.75, 29.99, 8.00]
expenses.append(6.25)  # Add an item to the end

print("All expenses:", expenses)
print("First expense:", expenses[0])
print("Last expense:", expenses[-1])

# Loop over a list with `for`
total = 0.0
for index, amount in enumerate(expenses, start=1):
    print(f"  {index}. ${amount:.2f}")
    total += amount

print(f"Total spent: ${total:.2f}")

# List comprehension: a concise way to transform or filter a list
big_expenses = [amount for amount in expenses if amount >= 10.0]
print("Expenses >= $10:", big_expenses)

# `while` loop: repeats until a condition becomes False
countdown = 3
while countdown > 0:
    print(f"Countdown: {countdown}")
    countdown -= 1
print("Done!")
