import json

FILE = "10-files-json/visits.json"

try:
    with open(FILE, "r") as file:
        visits = json.load(file)
except FileNotFoundError:
    visits = 0

visits += 1

with open(FILE, "w") as file:
    json.dump(visits, file)

print(f"Run number: {visits}")