import os
from dotenv import load_dotenv
import httpx

load_dotenv()
key = os.environ["GEMINI_API_KEY"]
print("key loaded:", len(key), "characters")

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent"
headers = {"x-goog-api-key": key, "Content-Type": "application/json"}
body = {"contents": [{"parts": [{"text": "What is a linked list? Answer in one sentence."}]}]}

r = httpx.post(url, headers=headers, json=body)
print("status:", r.status_code)
data = r.json()
print("Answer:", data["candidates"][0]["content"]["parts"][0]["text"])




