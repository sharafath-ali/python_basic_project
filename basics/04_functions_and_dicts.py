"""Lesson 4: Functions and dictionaries."""


def format_currency(amount: float) -> str:
    """Return a number formatted as US dollars."""
    return f"${amount:.2f}"


def summarize_by_category(items: list[dict]) -> dict[str, float]:
    """Sum expense amounts grouped by category."""
    totals: dict[str, float] = {}
    for item in items:
        category = item["category"]
        totals[category] = totals.get(category, 0.0) + item["amount"]
    return totals


# A dictionary stores key -> value pairs.
sample_expenses = [
    {"title": "Coffee", "category": "Food", "amount": 4.50},
    {"title": "Bus ticket", "category": "Transport", "amount": 2.75},
    {"title": "Lunch", "category": "Food", "amount": 13.25},
]

summary = summarize_by_category(sample_expenses)
print("Spending by category:")
for category, total in summary.items():
    print(f"  {category}: {format_currency(total)}")
