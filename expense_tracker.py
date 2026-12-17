
import csv
import os
import math
from datetime import datetime

FILE_NAME = "expenses.csv"

CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]

FIELD_NAMES = ["date", "category", "description", "amount"]


# Step 1: Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()


# Step 2: Load expenses from CSV
def load_expenses():
    create_file()

    expenses = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["amount"] = float(row["amount"])
                expenses.append(row)
            except (ValueError, KeyError):
                continue

    return expenses


# Step 3: Save a new expense
def save_expense(expense):
    create_file()

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
        writer.writerow(expense)


# Step 4: Add an expense
def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            date_obj = datetime.strptime(date, "%Y-%m-%d")

            if date_obj.strftime("%Y-%m-%d") != date:
                raise ValueError

            break

        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category}")

    while True:
        try:
            choice = int(input("Choose category (1-5): "))

            if 1 <= choice <= 5:
                category = CATEGORIES[choice - 1]
                break

            print("Please choose a number from 1 to 5.")

        except ValueError:
            print("Enter a valid number.")

    description = input("Enter description: ")

    while True:
        try:
            amount = float(input("Enter amount: "))

            if not math.isfinite(amount) or amount < 0:
                print("Amount cannot be negative.")
                continue

            break

        except ValueError:
            print("Enter a valid amount.")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# Step 5: Display expenses in a table
def display_expenses(expenses):

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 75)
    print(f"{'Date':<14}{'Category':<12}{'Description':<25}{'Amount':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<14}"
            f"{expense['category']:<12}"
            f"{expense['description'][:24]:<25}"
            f"{expense['amount']:>12.2f}"
        )

    print("-" * 75)


# Step 6: View all expenses
def view_expenses():
    expenses = load_expenses()

    print("\n--- ALL EXPENSES ---")
    display_expenses(expenses)


# Step 7: Filter expenses
def filter_expenses():
    expenses = load_expenses()

    print("\n--- FILTER EXPENSES ---")
    print("1. Filter by Category")
    print("2. Filter by Month")
    print("3. Filter by Both")

    choice = input("Enter your choice: ")

    if choice in ["1", "3"]:
        print("\nCategories:")
        for i, category in enumerate(CATEGORIES, 1):
            print(f"{i}. {category}")

        try:
            category_choice = int(input("Choose category: "))

            if not 1 <= category_choice <= 5:
                print("Invalid category.")
                return

            selected_category = CATEGORIES[category_choice - 1]

            expenses = [
                e for e in expenses
                if e["category"] == selected_category
            ]

        except ValueError:
            print("Invalid input.")
            return

    if choice in ["2", "3"]:
        month = input("Enter month (YYYY-MM): ")

        try:
            month_date = datetime.strptime(month, "%Y-%m")

            if month_date.strftime("%Y-%m") != month:
                raise ValueError

        except ValueError:
            print("Invalid month format.")
            return

        expenses = [
            e for e in expenses
            if e["date"][:7] == month
        ]

    if choice not in ["1", "2", "3"]:
        print("Invalid choice.")
        return

    print("\n--- FILTERED EXPENSES ---")
    display_expenses(expenses)


# Step 8: Display expense summaries
def show_summary():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses available for summary.")
        return

    category_totals = {}

    grand_total = 0

    biggest_expense = expenses[0]

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

        grand_total += amount

        if amount > biggest_expense["amount"]:
            biggest_expense = expense

    print("\n--- EXPENSE SUMMARY ---")

    print("\nTotal spending by category:")

    for category, total in category_totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print(f"\nGrand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print("Description:", biggest_expense["description"])
    print("Category:", biggest_expense["category"])
    print(f"Amount: Rs. {biggest_expense['amount']:.2f}")


# Main menu
def main():

    create_file()

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Try again.")


# Run the program
if __name__ == "__main__":
    main()
