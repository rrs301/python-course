import os
from dotenv import load_dotenv
from openai import OpenAI
from pathlib import Path
import requests
import base64
import time

load_dotenv()

client = OpenAI(
    base_url=os.environ["AI_BASE_URL"],
    api_key=os.environ["AI_API_KEY"],
    timeout=120,
)

OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)


def generate_script(topic, model="openai/gpt-5-mini"):
    reply = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": f"Write a spoken video script of about 80 words on: {topic}"}
        ],
    )
    return reply.choices[0].message.content


def generate_image(prompt, model="google/gemini-nano-banana-3"):
    result = client.images.generate(
        model=model,
        prompt=prompt,
        response_format="url",
        extra_body={"aspect_ratio": "16:9", "resolution": "1K"},
    )
    image = result.data[0]
    if image.url:
        response = requests.get(image.url, timeout=60)
        response.raise_for_status()
        data = response.content
    else:
        data = base64.b64decode(image.b64_json)
    path = OUTPUT / f"image-{int(time.time())}.png"
    path.write_bytes(data)
    return path


def generate_voice(text, voice="db6b0ed5-d5d3-463d-ae85-518a07d3c2b4"):
    speech = client.audio.speech.create(
        model="cartesia/sonic-3.6",
        voice=voice,
        input=text,
        extra_body={"language": "en"},
    )
    path = OUTPUT / f"voice-{int(time.time())}.mp3"
    path.write_bytes(speech.content)
    return path