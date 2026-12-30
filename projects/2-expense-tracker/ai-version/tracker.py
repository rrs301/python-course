from prompts import get_amount, get_date
from reports import (
    list_expenses,
    show_categories,
    show_months,
    show_one_category,
    show_totals,
)
from storage import load_expenses, save_expenses


def add_expense(expenses):
    title = input("What did you buy? ").strip()
    category = input("Category: ").strip().title()
    amount = get_amount()
    expense_date = get_date()
    expense = {"title": title, "category": category, "amount": amount, "date": expense_date}
    expenses.append(expense)
    save_expenses(expenses)
    print("Saved!")


def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add  2. List  3. Totals  4. Categories  5. Quit  6. One category  7. Months")
        choice = input("Choose 1-7: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_totals(expenses)
        elif choice == "4":
            show_categories(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        elif choice == "6":
            show_one_category(expenses)
        elif choice == "7":
            show_months(expenses)
        else:
            print("That choice does not work.")


main()
