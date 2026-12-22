import os
from dotenv import load_dotenv
import httpx

load_dotenv()
key = os.environ["GEMINI_API_KEY"]
print("key loaded:", len(key), "characters")

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent"
headers = {"x-goog-api-key": key, "Content-Type": "application/json"}
PROMPT = "What is linked list? Answer in  one sentence."

def ask(prompt, temperature):
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": temperature},
    }
    r = httpx.post(url, headers=headers, json=body, timeout=30)

    if r.status_code != 200:
         return f"[HTTP {r.status_code}] {r.text[:200]}"
    
    data = r.json()

    candidates  = data.get("candidates", [])
    if not candidates:
        return "[No candidates returned]"
    
    parts = candidates[0].get("content", {}).get("parts", [])
    if not parts:
        return f"[no text] finishReason={candidates[0].get('finishReason')}"
    
    return parts[0].get("text", "").strip()

for t in [0, 2]:
    print(f"\n=== temperature {t} ===")
    runs = [ask(PROMPT, t) for _ in range(3)]
    for i, answer in enumerate(runs):
        print(f"{i}: {answer}")
    print("run0 == run1:", runs[0] == runs[1])
    print("run1 == run2:", runs[1] == runs[2])

        



