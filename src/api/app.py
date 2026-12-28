import json
import time
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.router.router import RetailAssistant
from google.genai.errors import ServerError

ROOT = Path(__file__).resolve().parents[2]
LOG_PATH = ROOT / "logs" / "queries.jsonl"

app = FastAPI(title="Retail Analytics RAG API", version="0.1.0")

_assistant: RetailAssistant | None = None


def get_assistant() -> RetailAssistant:
    global _assistant
    if _assistant is None:
        _assistant = RetailAssistant()
    return _assistant


class AskRequest(BaseModel):
    question: str


def log_query(question: str, result: dict, latency_ms: float) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "question": question,
        "route": result["route"],
        "refused": result["refused"],
        "latency_ms": round(latency_ms, 1),
        "num_sources": len(result["sources"]),
        "has_sql": result["sql"] is not None,
    }
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(req: AskRequest):
    question = req.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    start = time.perf_counter()
    try:
        result = get_assistant().ask(question)
    except ServerError:
        raise HTTPException(
            status_code=503,
            detail="LLM service is temporarily busy. Please try again in a moment.",
        )
    latency_ms = (time.perf_counter() - start) * 1000

    log_query(question, result, latency_ms)
    return {**result, "latency_ms": round(latency_ms, 1)}