# Personal Expense Manager
# A small Python project with classes, file handling and a menu.

import json
import os
from datetime import date


# Part 1 - Expense class

class Expense:
    def __init__(self, title, amount, category, expense_date=None):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.title = title
        self.amount = float(amount)
        self.category = category
        self.date = expense_date or str(date.today())

    def to_dict(self):
        return {"title": self.title, "amount": self.amount,
                "category": self.category, "date": self.date}

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["amount"], data["category"], data["date"])

    def __str__(self):
        return f"{self.date} | {self.category:<12} | {self.title:<20} | {self.amount:,.0f}"


# Part 2 - Expense manager class

class ExpenseManager:
    def __init__(self, file_name="expenses.json"):
        self.file_name = file_name
        self.expenses = []
        self.load()

    def load(self):
        if not os.path.exists(self.file_name):
            self.expenses = []
            return
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                data = json.load(file)
            self.expenses = [Expense.from_dict(item) for item in data]
        except (json.JSONDecodeError, KeyError, ValueError):
            print("Warning: data file is damaged, starting with an empty list")
            self.expenses = []

    def save(self):
        data = [expense.to_dict() for expense in self.expenses]
        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)

    def add_expense(self, title, amount, category):
        expense = Expense(title, amount, category)
        self.expenses.append(expense)
        self.save()
        return expense

    def delete_expense(self, index):
        if index < 0 or index >= len(self.expenses):
            raise IndexError("Invalid expense number")
        removed = self.expenses.pop(index)
        self.save()
        return removed

    def total(self):
        return sum(expense.amount for expense in self.expenses)

    def total_by_category(self):
        result = {}
        for expense in self.expenses:
            result[expense.category] = result.get(expense.category, 0) + expense.amount
        return dict(sorted(result.items(), key=lambda item: item[1], reverse=True))

    def search(self, keyword):
        keyword = keyword.lower()
        return [e for e in self.expenses
                if keyword in e.title.lower() or keyword in e.category.lower()]

    def show_all(self):
        if not self.expenses:
            print("No expenses yet")
            return
        for i, expense in enumerate(self.expenses, start=1):
            print(f"{i}. {expense}")
        print(f"Total: {self.total():,.0f}")


# Part 3 - Menu

def show_menu():
    print("\n--- Personal Expense Manager ---")
    print("1. Add expense")
    print("2. Show all expenses")
    print("3. Show total by category")
    print("4. Search expenses")
    print("5. Delete expense")
    print("0. Exit")


def main():
    manager = ExpenseManager()
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                title = input("Title: ")
                amount = float(input("Amount: "))
                category = input("Category: ")
                manager.add_expense(title, amount, category)
                print("Expense added")
            elif choice == "2":
                manager.show_all()
            elif choice == "3":
                for category, amount in manager.total_by_category().items():
                    print(f"{category}: {amount:,.0f}")
            elif choice == "4":
                keyword = input("Keyword: ")
                results = manager.search(keyword)
                for expense in results:
                    print(expense)
                print(f"{len(results)} result(s) found")
            elif choice == "5":
                manager.show_all()
                index = int(input("Expense number to delete: ")) - 1
                removed = manager.delete_expense(index)
                print(f"Deleted: {removed.title}")
            elif choice == "0":
                print("Goodbye")
                break
            else:
                print("Invalid option, try again")
        except ValueError:
            print("Error: please enter a valid number")
        except IndexError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
