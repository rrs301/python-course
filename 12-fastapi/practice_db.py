from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine, Script

with Session(engine) as session:
    row = session.scalars(select(Script)).first()
    session.delete(row)
    session.commit()

    for row in session.scalars(select(Script)):
        print(row.id, row.topic, row.content)