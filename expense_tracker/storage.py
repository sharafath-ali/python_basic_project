"""JSON file storage helpers for the Expense Tracker."""

import json
from pathlib import Path

DEFAULT_DATA_FILE = Path(__file__).resolve().parent.parent / "expenses.json"


def load_expenses(file_path: Path = DEFAULT_DATA_FILE) -> list[dict]:
    """Load expenses from a JSON file. Returns an empty list if not found."""
    if not file_path.exists():
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_expenses(expenses: list[dict], file_path: Path = DEFAULT_DATA_FILE) -> None:
    """Save the list of expenses to a JSON file."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)
