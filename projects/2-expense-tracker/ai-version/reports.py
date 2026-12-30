def list_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for expense in expenses:
        expense_date = expense.get("date", "No date")
        print(f"{expense_date} | {expense['title']} | {expense['category']} | {expense['amount']:.2f}")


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


def expenses_by_month(expenses):
    months = {}
    for expense in expenses:
        expense_date = expense.get("date")
        if expense_date:
            month = expense_date[:7]
        else:
            month = "No date"
        if month not in months:
            months[month] = []
        months[month].append(expense)
    return months


def show_months(expenses):
    months = expenses_by_month(expenses)
    if len(months) == 0:
        print("No expenses yet.")
        return
    order = sorted([month for month in months if month != "No date"], reverse=True)
    if "No date" in months:
        order.append("No date")
    for month in order:
        month_expenses = months[month]
        total = total_spent(month_expenses)
        categories = category_totals(month_expenses)
        top = max(categories, key=categories.get)
        print(month)
        print(f"  Total: {total:.2f}")
        print(f"  Top category: {top} ({categories[top]:.2f})")
