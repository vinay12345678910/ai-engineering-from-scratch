import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key
}

body = {
    "contents": [
        {
            "parts": [
                {"text": "What is machine learning? Explain in simple words."}
            ]
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=body,
    timeout=60
)

print(response.status_code)

if response.status_code != 200:
    print(response.json()["error"]["message"])
    exit()

data = response.json()

answer = data["candidates"][0]["content"]["parts"][0]["text"]

print(answer)
