import json
import os
from datetime import datetime   # for date validation1

FILE_NAME = "expenses.json"


def load_from_file():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


def save_to_file(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):

    #Amount validation added
    while True:
        try:
            amount = float(input("Enter amount: "))
            break
        except ValueError:
            print("Invalid input! Please enter numbers only.")

    category = input("Enter category: ")

    # Date validation added
    while True:
        date = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD.")

    note = input("Enter note: ")

    expense = {
        "amount": amount,
        "category": category,
        "date": date,
        "note": note
    }

    expenses.append(expense)
    save_to_file(expenses)
    print("Expense added successfully!\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['date']} | {expense['category']} | ₹{expense['amount']} | {expense['note']}")
    print()


def filter_by_category(expenses):
    category = input("Enter category to filter: ")

    filtered = [e for e in expenses if e["category"].lower() == category.lower()]

    if not filtered:
        print("No matching expenses found.\n")
        return

    for expense in filtered:
        print(f"{expense['date']} | {expense['category']} | ₹{expense['amount']} | {expense['note']}")
    print()


def calculate_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"Total Spending: ₹{total}\n")


def main():
    expenses = load_from_file()

    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter by Category")
        print("4. Calculate Total")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            filter_by_category(expenses)
        elif choice == "4":
            calculate_total(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
