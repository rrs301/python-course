from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from ai_tools import generate_script
from database import engine, Script

app = FastAPI()


class ScriptRequest(BaseModel):
    topic: str


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/script")
def create_script(data: ScriptRequest):
    script = generate_script(data.topic)
    with Session(engine) as session:
        session.add(Script(topic=data.topic, content=script))
        session.commit()
    return {"script": script}


@app.get("/")
def page():
    return FileResponse(Path(__file__).parent / "index.html")


@app.post("/api/title")
def create_title(data: ScriptRequest):
    return {"title": data.topic.title()}


@app.get("/api/scripts")
def list_scripts():
    with Session(engine) as session:
        result = []
        for row in session.scalars(select(Script).order_by(Script.id.desc())):
            result.append({"id": row.id, "topic": row.topic, "content": row.content})
        return result