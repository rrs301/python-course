def get_amount():
    while True:
        text = input("Amount: ").strip()
        if text.replace(".", "", 1).isdecimal() and float(text) > 0:
            return float(text)
        print("Type a number above 0, such as 250 or 99.50")


def add_expense(expenses):
    title = input("What did you buy? ").strip()
    category = input("Category: ").strip().title()
    amount = get_amount()
    expense = {"title": title, "category": category, "amount": amount}
    expenses.append(expense)
    print("Saved!")

def list_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for expense in expenses:
        print(f"{expense['title']} | {expense['category']} | {expense['amount']:.2f}")


def total_spent(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return total


def highest_expense(expenses):
    highest = expenses[0]
    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense
    return highest


def show_totals(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    total = total_spent(expenses)
    print(f"Total spent: {total:.2f}")
    highest = highest_expense(expenses)
    print(f"Highest: {highest['title']} ({highest['amount']:.2f})")

def category_totals(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        if category not in totals:
            totals[category] = 0
        totals[category] = totals[category] + expense["amount"]
    return totals


def show_categories(expenses):
    totals = category_totals(expenses)
    if len(totals) == 0:
        print("No expenses yet.")
        return
    for category in totals:
        print(f"{category}: {totals[category]:.2f}")


def show_one_category(expenses):
    wanted = input("Which category? ").strip().title()
    found = 0
    for expense in expenses:
        if expense["category"] == wanted:
            print(f"{expense['title']}: {expense['amount']:.2f}")
            found = found + 1
    if found == 0:
        print("Nothing in that category.")


def main():
    expenses = []
    while True:
        print("\n1. Add  2. List  3. Totals  4. Categories  5. Quit  6. One category")
        choice = input("Choose 1-6: ").strip()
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
        else:
            print("That choice does not work.")


main()