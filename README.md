# Personal Expense Manager

A small command-line Python project for managing personal expenses — no machine learning, just core Python: classes, file handling, error handling and a menu.

## Features

- Add, show, search and delete expenses
- Total amount and total by category
- Data saved in a JSON file (`expenses.json`), so expenses stay after closing the program
- Error handling for invalid amounts, numbers and menu choices

## How to run

```bash
python expense_manager.py
```

Then choose from the menu:

```text
--- Personal Expense Manager ---
1. Add expense
2. Show all expenses
3. Show total by category
4. Search expenses
5. Delete expense
0. Exit
```

The notebook `expense_manager.ipynb` shows the same project step by step (Part 1 to Part 4).

## Python concepts used

- Classes and objects (`Expense`, `ExpenseManager`), `__init__`, `__str__`, `@classmethod`
- Lists, dictionaries and sorting with `lambda`
- File handling: reading/writing JSON with `with open(...)`
- `try` / `except` error handling and raising `ValueError`
- String formatting and f-strings
- Functions and a `while` menu loop

## Requirements

Python 3 only — standard library, nothing to install.

---

*Note: this project was created with the help of Orion (AI assistant) at my request, in my own coding style, to practice and show core Python skills.*
