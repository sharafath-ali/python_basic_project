# Learn Python From Scratch (No Frameworks)

A hands-on, zero-dependency Python learning project. Everything here uses **only the Python Standard Library**—no `pip` packages, no frameworks.

---

## 1. Prerequisites: Install Python on Windows

Before running any code, check if Python is installed:

```powershell
python --version
```

If Python is not installed yet, install it using **winget** in PowerShell:

```powershell
winget install Python.Python.3.13
```

> After installing, **close and reopen your terminal** so `python` is added to your `PATH`, then verify:
>
> ```powershell
> python --version
> ```

*(Optional)* If you ever want an isolated virtual environment later:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

---

## 2. Project Structure

```text
python_project/
├── README.md
├── basics/                        # Step-by-step beginner scripts
│   ├── 01_variables_and_types.py
│   ├── 02_control_flow.py
│   ├── 03_loops_and_lists.py
│   ├── 04_functions_and_dicts.py
│   └── 05_files_and_errors.py
├── expense_tracker/               # Simple framework-free CLI project
│   ├── __init__.py
│   ├── storage.py                 # JSON read/write
│   ├── tracker.py                 # Core logic (add, delete, summarize)
│   └── main.py                    # Interactive menu + CLI commands
└── tests/
    └── test_tracker.py            # Built-in unittest tests
```

---

## 3. Step 1: Learn the Basics

Run each script in order from the project root (`c:\Users\shara\python_project`) and read the code inside each file as you go:

```powershell
# Lesson 1: Variables, types (str, int, float, bool), f-strings, arithmetic
python basics/01_variables_and_types.py

# Lesson 2: Conditionals (if / elif / else) and logical operators
python basics/02_control_flow.py

# Lesson 3: Lists, for loops, list comprehensions, and while loops
python basics/03_loops_and_lists.py

# Lesson 4: Functions, type hints, and dictionaries
python basics/04_functions_and_dicts.py

# Lesson 5: Reading/writing JSON files and try/except error handling
python basics/05_files_and_errors.py
```

---

## 4. Step 2: Run the Mini-Project (Expense Tracker)

This project combines everything from Lessons 1–5 into a working command-line Expense Tracker that saves your data to `expenses.json`.

### Option A: Interactive Menu Mode

```powershell
python -m expense_tracker.main
```

Follow the on-screen menu (`1` Add, `2` List, `3` Summary, `4` Delete, `5` Exit).

### Option B: Direct CLI Commands

```powershell
# Add expenses
python -m expense_tracker.main add "Coffee" 4.50 --category Food
python -m expense_tracker.main add "Bus ticket" 2.75 --category Transport
python -m expense_tracker.main add "Lunch" 13.25 --category Food

# List all expenses
python -m expense_tracker.main list

# View spending summary by category
python -m expense_tracker.main summary

# Delete an expense by ID
python -m expense_tracker.main delete 1

# See all available flags and commands
python -m expense_tracker.main --help
```

---

## 5. Step 3: Run the Automated Tests

Python includes a built-in testing module called `unittest`. Run all tests with:

```powershell
python -m unittest discover -s tests -v
```

---

## 6. Next Challenges (Practice on Your Own)

Once you understand every file in `basics/` and `expense_tracker/`, try adding these features yourself without any external libraries:

1. **Filter by category**: Add `--category Food` to `python -m expense_tracker.main list`.
2. **Monthly budget alert**: Store a budget limit and warn the user when `summarize_expenses()` exceeds it.
3. **CSV export**: Use Python's built-in `csv` module to export `expenses.json` to `expenses.csv`.
4. **Edit an expense**: Add an `edit` command to update the title or amount of an existing expense ID.
