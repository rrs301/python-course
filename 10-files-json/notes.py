import json
import sys

FILE = "10-files-json/notes.json"

try:
    with open(FILE, "r") as file:
        notes = json.load(file)
except FileNotFoundError:
    print("No saved notes yet. Starting a new list.")
    notes = []
except json.JSONDecodeError:
    print("notes.json is broken. Fix it, then run again.")
    sys.exit()
note = input("New note: ")
notes.append(note)

with open(FILE, "w") as file:
    json.dump(notes, file, indent=2)

print("Your notes:")
for item in notes:
    print("-", item)