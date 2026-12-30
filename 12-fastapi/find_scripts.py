from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine, Script

word = input("Search topic: ").strip().lower()
found = 0

with Session(engine) as session:
    for row in session.scalars(select(Script)):
        if word in row.topic.lower():
            print(row.id, row.topic)
            found = found + 1

if found == 0:
    print("No script matches that word.")