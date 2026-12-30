from rich.console import Console
from rich.table import Table

import temperature

cities = {"London": 10, "Delhi": 30, "Toronto": -5}

table = Table(title="Weather")
table.add_column("City")
table.add_column("°F", justify="right")

for city, celsius in cities.items():
    table.add_row(city, f"{temperature.c_to_f(celsius):.1f}")

Console().print(table)