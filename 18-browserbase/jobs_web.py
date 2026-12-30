import os

from browserbase import Browserbase
from dotenv import load_dotenv

load_dotenv()

browser = Browserbase(api_key=os.environ["BROWSERBASE_API_KEY"])

JOB_SITES = ["job-boards.greenhouse.io", "jobs.lever.co"]


def search_jobs(title):
    response = browser.search.web(
        query=f"{title} job",
        num_results=15,
        include_domains=JOB_SITES,
        provider="exa",
        mode="fast",
    )
    return response.results


def read_page(url):
    page = browser.fetch_api.create(url=url, format="markdown")
    if page.status_code != 200:
        return None
    return page.content


def find_open_jobs(title, count=5):
    jobs = []
    for result in search_jobs(title):
        url = result.url.replace("http://", "https://")
        text = read_page(url)
        if text:
            jobs.append({"title": result.title, "url": url, "text": text})
        if len(jobs) == count:
            break
    return jobs


if __name__ == "__main__":
    for job in find_open_jobs("python developer"):
        print(job["title"])
        print(job["url"], len(job["text"]), "characters")