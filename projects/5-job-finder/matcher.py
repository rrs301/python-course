import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"], timeout=60)

RULES = """Compare the resume with the job. Reply in JSON with:
title (the job title), company (string), score (whole number from 0 to 100),
matching (list of up to 5 skills that the resume and the job share),
missing (list of up to 5 skills the job asks for and the resume does not show),
advice (one short sentence for the applicant).
Use only facts from the resume and the job page."""


class Match(BaseModel):
    title: str
    company: str
    score: int = Field(ge=0, le=100)
    matching: list[str]
    missing: list[str]
    advice: str


def ask_ai(resume_text, job_text):
    reply = client.chat.completions.create(
        model="google/gemini-3.8-flash",
        messages=[
            {"role": "system", "content": RULES},
            {"role": "user", "content": f"RESUME:\n{resume_text}\n\nJOB:\n{job_text[:12000]}"},
        ],
        response_format={"type": "json_object"},
    )
    return reply.choices[0].message.content


def score_job(resume_text, job_text):
    for attempt in range(1, 3):
        reply = ask_ai(resume_text, job_text)
        try:
            return Match.model_validate_json(reply)
        except ValidationError:
            print(f"Attempt {attempt}: the AI reply was not valid")
    raise ValueError("The AI did not send a valid answer. Please try again.")