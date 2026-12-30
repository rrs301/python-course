from jobs_web import browser

page = browser.fetch_api.create(url="https://example.com", format="markdown")
print(page.status_code)
print(page.content)