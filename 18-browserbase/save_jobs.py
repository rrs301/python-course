import json

from jobs_web import find_open_jobs

title = input("Job title: ").strip()
jobs = find_open_jobs(title, count=3)

with open("jobs.json", "w", encoding="utf-8") as file:
    json.dump(jobs, file, indent=2)

print("Saved", len(jobs), "jobs")