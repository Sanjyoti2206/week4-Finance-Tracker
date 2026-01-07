from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.reports import monthly_report, category_report
from finance_tracker.file_handler import export_to_csv
from finance_tracker.utils import get_float, get_string

def main():
    manager = ExpenseManager()

    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Report")
        print("4. Category Report")
        print("5. Export to CSV")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            amount = get_float("Amount: ")
            category = get_string("Category: ")
            description = get_string("Description: ")
            manager.add_expense(amount, category, description)
            print("Expense added successfully")

        elif choice == "2":
            for i, e in enumerate(manager.list_expenses()):
                print(f"{i+1}. {e}")

        elif choice == "3":
            month = get_string("Enter month (YYYY-MM): ")
            total = monthly_report(manager.list_expenses(), month)
            print(f"Total expense for {month}: ₹{total}")

        elif choice == "4":
            report = category_report(manager.list_expenses())
            for cat, amt in report.items():
                print(f"{cat}: ₹{amt}")

        elif choice == "5":
            export_to_csv(manager.list_expenses(), "expenses.csv")
            print("Exported to data/exports/expenses.csv")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")
