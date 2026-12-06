"""Command-line and interactive entry point for the Expense Tracker."""

import argparse
import sys
from pathlib import Path

# Allow running `python main.py` directly as well as `python -m expense_tracker.main`.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from expense_tracker.storage import DEFAULT_DATA_FILE, load_expenses, save_expenses
from expense_tracker.tracker import add_expense, delete_expense, summarize_expenses


def print_expenses(expenses: list[dict]) -> None:
    """Print expenses in a readable table."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'ID':<4} {'Date':<12} {'Category':<14} {'Amount':>10}  Title")
    print("-" * 58)
    for item in expenses:
        print(
            f"{item['id']:<4} {item['date']:<12} {item['category']:<14} "
            f"${item['amount']:>9.2f}  {item['title']}"
        )


def print_summary(expenses: list[dict]) -> None:
    """Print total spending and breakdown by category."""
    total, by_category = summarize_expenses(expenses)
    if not expenses:
        print("No expenses to summarize.")
        return

    print("Spending by Category:")
    for category, amount in sorted(by_category.items()):
        print(f"  {category:<16} ${amount:>9.2f}")
    print("-" * 28)
    print(f"  {'Total':<16} ${total:>9.2f}")


def run_interactive(data_file: Path) -> None:
    """Run an interactive menu loop until the user chooses to exit."""
    expenses = load_expenses(data_file)
    print("Welcome to Expense Tracker (Python Standard Library Only)")

    while True:
        print("\nChoose an option:")
        print("  1. Add expense")
        print("  2. List expenses")
        print("  3. View summary")
        print("  4. Delete expense")
        print("  5. Exit")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            title = input("Title (e.g. Coffee): ")
            category = input("Category (default: General): ")
            raw_amount = input("Amount (e.g. 4.50): ")
            try:
                amount = float(raw_amount)
                entry = add_expense(expenses, title, amount, category)
                save_expenses(expenses, data_file)
                print(f"Added #{entry['id']}: {entry['title']} (${entry['amount']:.2f})")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            print_expenses(expenses)

        elif choice == "3":
            print_summary(expenses)

        elif choice == "4":
            raw_id = input("Enter expense ID to delete: ").strip()
            try:
                expense_id = int(raw_id)
            except ValueError:
                print("Error: ID must be a whole number.")
                continue

            if delete_expense(expenses, expense_id):
                save_expenses(expenses, data_file)
                print(f"Deleted expense #{expense_id}.")
            else:
                print(f"Expense #{expense_id} not found.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(description="Simple framework-free Expense Tracker")
    parser.add_argument(
        "--file",
        type=Path,
        default=DEFAULT_DATA_FILE,
        help="Path to the JSON data file (default: expenses.json)",
    )

    subparsers = parser.add_subparsers(dest="command")

    add_cmd = subparsers.add_parser("add", help="Add a new expense")
    add_cmd.add_argument("title", help="Short description of the expense")
    add_cmd.add_argument("amount", type=float, help="Expense amount (must be > 0)")
    add_cmd.add_argument("--category", default="General", help="Expense category")

    subparsers.add_parser("list", help="List all recorded expenses")
    subparsers.add_parser("summary", help="Show total spending by category")

    del_cmd = subparsers.add_parser("delete", help="Delete an expense by ID")
    del_cmd.add_argument("id", type=int, help="Expense ID to delete")

    return parser


def main() -> None:
    """Entry point: runs CLI subcommands if given, otherwise interactive mode."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        run_interactive(args.file)
        return

    expenses = load_expenses(args.file)

    if args.command == "add":
        try:
            entry = add_expense(expenses, args.title, args.amount, args.category)
            save_expenses(expenses, args.file)
            print(f"Added #{entry['id']}: {entry['title']} (${entry['amount']:.2f})")
        except ValueError as error:
            print(f"Error: {error}")
            raise SystemExit(1)

    elif args.command == "list":
        print_expenses(expenses)

    elif args.command == "summary":
        print_summary(expenses)

    elif args.command == "delete":
        if delete_expense(expenses, args.id):
            save_expenses(expenses, args.file)
            print(f"Deleted expense #{args.id}.")
        else:
            print(f"Expense #{args.id} not found.")
            raise SystemExit(1)


if __name__ == "__main__":
    main()
