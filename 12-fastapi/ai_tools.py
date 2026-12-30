import os

import requests
from dotenv import load_dotenv

load_dotenv()

ERRORS = {
    401: "the API key was not accepted",
    402: "no credits left",
    403: "this plan cannot call AI models",
    429: "too many requests, wait a moment",
}

def generate_script(topic, tone="friendly"):
    url = os.environ["AI_BASE_URL"].rstrip("/") + "/chat/completions"
    headers = {"Authorization": "Bearer " + os.environ["AI_API_KEY"]}
    body = {
        "model": os.environ.get("AI_MODEL", "openai/gpt-5-mini"),
        "messages": [
            {"role": "user", "content": f"Write a 15-second {tone} video script about {topic}."}
        ],
    }
    try:
        response = requests.post(url, headers=headers, json=body, timeout=60)
    except requests.exceptions.RequestException:
        return "Error: could not reach the AI service. Check your internet."
    if response.status_code != 200:
        reason = ERRORS.get(response.status_code, "the request failed")
        return f"Error {response.status_code}: {reason}"
    return response.json()["choices"][0]["message"]["content"]

if __name__ == "__main__":
    topic = input("Topic: ")
    tone = input("Tone: ") or "friendly"
    print(generate_script(topic, tone))