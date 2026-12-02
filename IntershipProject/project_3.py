
import csv
import os

FILE_NAME = "expenses.csv"


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


# Add new expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    date = input("Enter date (DD-MM-YYYY): ").strip()
    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    try:
        amount = float(input("Enter amount: "))

        if not date or not category or not description:
            print("All fields are required!")
            return

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


# View all expenses
def view_expenses():
    print("\n===== ALL EXPENSES =====")

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        found = False

        for row in reader:
            found = True
            print(
                row["Date"], "|",
                row["Category"], "|",
                "Rs.", row["Amount"], "|",
                row["Description"]
            )

        if not found:
            print("No expenses found.")


# Filter expenses by category
def filter_expenses():
    category = input("Enter category to filter: ").strip().lower()

    print("\n===== FILTERED EXPENSES =====")

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Category"].lower() == category:
                found = True
                print(row)

    if not found:
        print("No expenses found in this category.")


# Category-wise summary
def category_summary():
    print("\n===== CATEGORY SUMMARY =====")

    summary = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            summary[category] = summary.get(category, 0) + amount

    if not summary:
        print("No expenses available.")
        return

    for category, total in summary.items():
        print(category, ":", round(total, 2))

    grand_total = sum(summary.values())

    print("-------------------------")
    print("Total Expenses:", round(grand_total, 2))


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


main()
