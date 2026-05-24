from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TermReference(BaseModel):
    id: str
    name: str
    phonetic_guide: str
    category: str
    mispronunciation_patterns: list[str]


class EvalResult(BaseModel):
    term_id: str
    term_name: str
    transcript: str
    score: int = Field(ge=0, le=100)
    passed: bool
    phoneme_errors: list[str]
    feedback: str
    confidence: str  # "high" | "medium" | "low"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    audio_duration_ms: Optional[int] = None


class BatchReport(BaseModel):
    results: list[EvalResult]
    pass_rate: float
    avg_score: float
    total_terms: int
    hardest_terms: list[str]
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
