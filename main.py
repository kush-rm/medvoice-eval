import json
import logging
import os
from datetime import datetime
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

# Load .env relative to this file so it works regardless of CWD
load_dotenv(Path(__file__).parent / ".env", override=True)

from evaluator import MedVoiceEvaluator
from models import BatchReport, ErrorResponse, EvalResult
from terms import get_all_terms, get_term

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="MedVoice Eval", version="1.0.0")

HISTORY_FILE = Path("eval_history.json")
MAX_AUDIO_BYTES = 10 * 1024 * 1024  # 10 MB

MIME_MAP = {
    "audio/mpeg": "audio/mpeg",
    "audio/mp3": "audio/mpeg",
    "audio/wav": "audio/wav",
    "audio/wave": "audio/wav",
    "audio/x-wav": "audio/wav",
    "audio/m4a": "audio/mp4",
    "audio/mp4": "audio/mp4",
    "video/mp4": "audio/mp4",
}

_evaluator: MedVoiceEvaluator | None = None


def get_evaluator() -> MedVoiceEvaluator:
    global _evaluator
    if _evaluator is None:
        _evaluator = MedVoiceEvaluator()
    return _evaluator


def load_history() -> list[dict]:
    if HISTORY_FILE.exists():
        try:
            return json.loads(HISTORY_FILE.read_text())
        except Exception:
            return []
    return []


def save_to_history(result: EvalResult) -> None:
    history = load_history()
    history.append(json.loads(result.model_dump_json()))
    history = history[-100:]  # Keep last 100
    HISTORY_FILE.write_text(json.dumps(history, indent=2, default=str))


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)},
    )


# --- Static files ---
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def index():
    return FileResponse("static/index.html")


# --- Health check ---
@app.get("/health")
async def health():
    status = {"status": "ok", "deepgram": "unconfigured", "anthropic": "unconfigured"}

    if os.getenv("DEEPGRAM_API_KEY"):
        status["deepgram"] = "configured"
    if os.getenv("ANTHROPIC_API_KEY"):
        status["anthropic"] = "configured"

    return status


# --- Terms ---
@app.get("/terms")
async def list_terms():
    return [t.model_dump() for t in get_all_terms()]


# --- Single eval ---
@app.post("/eval/single")
async def eval_single(
    audio: UploadFile = File(...),
    term_id: str = Form(...),
):
    if audio.size and audio.size > MAX_AUDIO_BYTES:
        raise HTTPException(
            status_code=413,
            detail="Audio file exceeds 10MB limit. Please upload a smaller file.",
        )

    term = get_term(term_id)
    if term is None:
        raise HTTPException(status_code=404, detail=f"Term '{term_id}' not found.")

    audio_bytes = await audio.read()
    if len(audio_bytes) > MAX_AUDIO_BYTES:
        raise HTTPException(
            status_code=413,
            detail="Audio file exceeds 10MB limit.",
        )
    if len(audio_bytes) == 0:
        raise HTTPException(status_code=400, detail="Audio file is empty.")

    content_type = audio.content_type or "audio/wav"
    mimetype = MIME_MAP.get(content_type, "audio/wav")

    try:
        evaluator = get_evaluator()
    except ValueError as e:
        raise HTTPException(status_code=503, detail=str(e))

    try:
        transcript = await evaluator.transcribe_audio(audio_bytes, mimetype)
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

    try:
        scored = await evaluator.score_pronunciation(
            transcript,
            term.name,
            term.phonetic_guide,
            term.mispronunciation_patterns,
        )
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

    result = EvalResult(
        term_id=term_id,
        term_name=term.name,
        transcript=transcript,
        score=scored["score"],
        passed=scored["passed"],
        phoneme_errors=scored.get("phoneme_errors", []),
        feedback=scored.get("feedback", ""),
        confidence=scored.get("confidence", "medium"),
        timestamp=datetime.utcnow(),
    )

    save_to_history(result)
    return result.model_dump()


# --- Batch eval ---
@app.post("/eval/batch")
async def eval_batch(payload: dict):
    term_ids = payload.get("term_ids", [])
    if not term_ids:
        raise HTTPException(status_code=400, detail="No term_ids provided.")

    # Batch eval with real audio requires audio_map; for demo we return a stub
    # Real batch eval via /eval/single for each term is the recommended flow
    raise HTTPException(
        status_code=501,
        detail=(
            "Batch eval via API requires audio files for each term. "
            "Use the UI batch runner or call /eval/single per term. "
            "See README for batch eval instructions."
        ),
    )


# --- History ---
@app.get("/history")
async def history():
    return load_history()[-100:]


# --- Stats ---
@app.get("/stats")
async def stats():
    history = load_history()
    if not history:
        return {
            "total_evals": 0,
            "overall_pass_rate": 0.0,
            "avg_score": 0.0,
            "terms_evaluated": 0,
            "hardest_terms": [],
        }

    total = len(history)
    passed = sum(1 for e in history if e.get("passed"))
    scores = [e.get("score", 0) for e in history]
    avg_score = sum(scores) / total

    # Aggregate by term
    term_scores: dict[str, list[int]] = {}
    for e in history:
        tid = e.get("term_name", e.get("term_id", "unknown"))
        term_scores.setdefault(tid, []).append(e.get("score", 0))

    term_avgs = {t: sum(s) / len(s) for t, s in term_scores.items()}
    hardest = sorted(term_avgs, key=lambda t: term_avgs[t])[:10]

    return {
        "total_evals": total,
        "overall_pass_rate": round(passed / total, 4),
        "avg_score": round(avg_score, 2),
        "terms_evaluated": len(term_scores),
        "hardest_terms": hardest,
    }
