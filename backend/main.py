"""JU Prep backend: /health and /ask."""

import os
from typing import Optional

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

load_dotenv()

GEMINI_KEY = os.environ["GEMINI_API_KEY"]
GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-flash-lite-latest:generateContent"
)

app = FastAPI(title="JU Prep")


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    tokens_in: int
    tokens_out: int
    finish_reason: Optional[str] = None


@app.get("/health")
def health():
    return {"status": "ok"}


SYSTEM_PROMPT = """You are a study assistant for Jammu University B.E. IT students.
Answer in plain text, no markdown. Be brief — 3 to 4 sentences.
If you are not sure, say so instead of guessing."""

@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    headers = {"x-goog-api-key": GEMINI_KEY, "Content-Type": "application/json"}
    body = {
        "systemInstruction": {
        "parts": [{"text": SYSTEM_PROMPT}]
    },
        "contents": [{"parts": [{"text": req.question}]}],
        "generationConfig": {"temperature": 0, "maxOutputTokens": 300},
    }

    try:
        r = httpx.post(GEMINI_URL, headers=headers, json=body, timeout=30)
    except httpx.RequestError as exc:
        raise HTTPException(status_code=504, detail=f"upstream unreachable: {exc}")

    if r.status_code != 200:
        raise HTTPException(
            status_code=502, detail=f"gemini {r.status_code}: {r.text[:200]}"
        )

    data = r.json()
    usage = data.get("usageMetadata", {})
    candidates = data.get("candidates", [])

    if not candidates:
        raise HTTPException(
            status_code=502, detail=f"blocked: {data.get('promptFeedback')}"
        )

    candidate = candidates[0]
    parts = candidate.get("content", {}).get("parts", [])
    text = parts[0].get("text", "").strip() if parts else ""

    return AskResponse(
        answer=text,
        tokens_in=usage.get("promptTokenCount", 0),
        tokens_out=usage.get("candidatesTokenCount", 0),
        finish_reason=candidate.get("finishReason"),
    )