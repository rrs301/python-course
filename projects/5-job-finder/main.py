import csv
import io
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

from fastapi import FastAPI, Form, HTTPException, Response, UploadFile
from fastapi.responses import FileResponse
from openai import OpenAIError
from pydantic import BaseModel
from pypdf.errors import PdfReadError
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Job, engine
from jobs_web import find_open_jobs
from matcher import score_job
from resume import read_resume

app = FastAPI(title="AI Job Finder")
PAGE = Path(__file__).parent / "static" / "index.html"


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(PAGE)


def to_dict(job):
    return {
        "id": job.id,
        "title": job.title,
        "company": job.company,
        "url": job.url,
        "score": job.score,
        "matching": job.matching.splitlines(),
        "missing": job.missing.splitlines(),
        "advice": job.advice,
        "applied": job.applied,
    }


@app.post("/api/search")
def search(resume: UploadFile, title: str = Form(min_length=3, max_length=80)):
    try:
        resume_text = read_resume(resume.file)
    except PdfReadError:
        raise HTTPException(status_code=400, detail="Please upload your resume as a PDF file.")
    pages = find_open_jobs(title)

    def score_page(page):
        return score_job(resume_text, page["text"])

    try:
        with ThreadPoolExecutor() as pool:
            matches = list(pool.map(score_page, pages))
    except (ValueError, OpenAIError):
        raise HTTPException(status_code=502, detail="The AI did not give a usable answer. Please try again.")

    with Session(engine) as session:
        jobs = []
        for page, match in zip(pages, matches):
            job = session.scalars(select(Job).where(Job.url == page["url"])).first()
            if job is None:
                job = Job(url=page["url"], applied=False)
                session.add(job)
            job.title = match.title
            job.company = match.company
            job.score = match.score
            job.matching = "\n".join(match.matching)
            job.missing = "\n".join(match.missing)
            job.advice = match.advice
            jobs.append(job)
        session.commit()
        return [to_dict(job) for job in jobs]


@app.get("/api/jobs")
def list_jobs():
    with Session(engine) as session:
        jobs = session.scalars(select(Job).order_by(Job.score.desc())).all()
        return [to_dict(job) for job in jobs]


def csv_cell(value):
    # Text from job pages must not run as a formula in Excel or Google Sheets.
    text = str(value)
    return "'" + text if text[:1] in ("=", "+", "-", "@", "\t", "\r") else text


@app.get("/api/jobs.csv")
def download_jobs():
    with Session(engine) as session:
        jobs = session.scalars(select(Job).order_by(Job.score.desc())).all()
        out = io.StringIO()
        writer = csv.writer(out)
        writer.writerow(["Score", "Title", "Company", "Applied", "Matching skills", "Missing skills", "Advice", "Link"])
        for job in jobs:
            writer.writerow([csv_cell(cell) for cell in [
                job.score,
                job.title,
                job.company,
                "Yes" if job.applied else "No",
                "; ".join(job.matching.splitlines()),
                "; ".join(job.missing.splitlines()),
                job.advice,
                job.url,
            ]])
    name = f"saved-jobs-{date.today().isoformat()}.csv"
    # The BOM tells Excel the file is UTF-8, so accents and symbols show correctly.
    return Response(
        "\ufeff" + out.getvalue(),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{name}"'},
    )


class AppliedChange(BaseModel):
    applied: bool


@app.patch("/api/jobs/{job_id}")
def set_applied(job_id: int, change: AppliedChange):
    with Session(engine) as session:
        job = session.get(Job, job_id)
        if job is None:
            raise HTTPException(status_code=404, detail="This job is no longer saved. Please reload the page.")
        job.applied = change.applied
        session.commit()
        return to_dict(job)


@app.delete("/api/jobs/{job_id}", status_code=204)
def delete_job(job_id: int):
    with Session(engine) as session:
        job = session.get(Job, job_id)
        if job is None:
            raise HTTPException(status_code=404, detail="This job is no longer saved. Please reload the page.")
        session.delete(job)
        session.commit()