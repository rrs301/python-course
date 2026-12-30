from datetime import date

from rich.console import Console
from rich.table import Table

import money

expenses = [
    {"name": "Hotel", "cost": 1200},
    {"name": "Food", "cost": 300},
    {"name": "Taxi", "cost": 50},
]

table = Table(title=f"Expenses on {date.today()}")
table.add_column("Item")
table.add_column("With tax", justify="right")

for expense in expenses:
    total = money.add_tax(expense["cost"])
    table.add_row(expense["name"], money.format_money(total))

console = Console()
console.print(table)