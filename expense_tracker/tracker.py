"""Core business logic for managing expenses."""

from datetime import date


def _next_id(expenses: list[dict]) -> int:
    """Return the next sequential integer ID."""
    if not expenses:
        return 1
    return max(item["id"] for item in expenses) + 1


def add_expense(
    expenses: list[dict],
    title: str,
    amount: float,
    category: str = "General",
    expense_date: str | None = None,
) -> dict:
    """Validate inputs, append a new expense dict, and return it."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Title cannot be empty.")
    if amount <= 0:
        raise ValueError("Amount must be greater than 0.")

    clean_category = category.strip() or "General"
    entry = {
        "id": _next_id(expenses),
        "title": clean_title,
        "amount": round(float(amount), 2),
        "category": clean_category,
        "date": expense_date or date.today().isoformat(),
    }
    expenses.append(entry)
    return entry


def delete_expense(expenses: list[dict], expense_id: int) -> bool:
    """Delete an expense by ID. Returns True if removed, False if not found."""
    for index, item in enumerate(expenses):
        if item["id"] == expense_id:
            expenses.pop(index)
            return True
    return False


def summarize_expenses(expenses: list[dict]) -> tuple[float, dict[str, float]]:
    """Return (grand_total, totals_by_category)."""
    grand_total = 0.0
    by_category: dict[str, float] = {}
    for item in expenses:
        amount = float(item["amount"])
        category = item["category"]
        grand_total += amount
        by_category[category] = round(by_category.get(category, 0.0) + amount, 2)
    return round(grand_total, 2), by_category
