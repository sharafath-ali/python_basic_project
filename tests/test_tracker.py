"""Unit tests for the Expense Tracker using Python's built-in unittest module."""

import tempfile
import unittest
from pathlib import Path

from expense_tracker.storage import load_expenses, save_expenses
from expense_tracker.tracker import add_expense, delete_expense, summarize_expenses


class TestExpenseTracker(unittest.TestCase):
    def test_add_and_summarize(self) -> None:
        expenses: list[dict] = []
        add_expense(expenses, "Coffee", 4.50, "Food", "2026-12-06")
        add_expense(expenses, "Bus", 2.75, "Transport", "2026-12-06")
        add_expense(expenses, "Lunch", 12.25, "Food", "2026-12-06")

        total, by_category = summarize_expenses(expenses)
        self.assertEqual(total, 19.50)
        self.assertEqual(by_category, {"Food": 16.75, "Transport": 2.75})

    def test_add_rejects_invalid_input(self) -> None:
        expenses: list[dict] = []
        with self.assertRaises(ValueError):
            add_expense(expenses, "   ", 5.0)
        with self.assertRaises(ValueError):
            add_expense(expenses, "Coffee", -1.0)

    def test_delete_expense(self) -> None:
        expenses: list[dict] = []
        first = add_expense(expenses, "Coffee", 4.50, "Food")
        second = add_expense(expenses, "Book", 15.00, "Education")

        self.assertTrue(delete_expense(expenses, first["id"]))
        self.assertFalse(delete_expense(expenses, 999))
        self.assertEqual(len(expenses), 1)
        self.assertEqual(expenses[0]["id"], second["id"])

    def test_storage_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            data_file = Path(tmp_dir) / "expenses.json"
            self.assertEqual(load_expenses(data_file), [])

            expenses = [{"id": 1, "title": "Tea", "amount": 3.0, "category": "Food", "date": "2026-12-06"}]
            save_expenses(expenses, data_file)
            self.assertEqual(load_expenses(data_file), expenses)


if __name__ == "__main__":
    unittest.main()
