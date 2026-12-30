import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

load_dotenv()

address = os.environ["DATABASE_URL"].replace("postgresql://", "postgresql+psycopg://")
engine = create_engine(address, pool_pre_ping=True)

class Base(DeclarativeBase):
    pass

class Job(Base):
    __tablename__ = "jobs"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    company: Mapped[str]
    url: Mapped[str]
    score: Mapped[int]
    matching: Mapped[str]
    missing: Mapped[str]
    advice: Mapped[str]
    applied: Mapped[bool] = mapped_column(default=False)

Base.metadata.create_all(engine)