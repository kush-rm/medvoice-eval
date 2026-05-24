import asyncio
import json
import logging
import os
from datetime import datetime

import anthropic
from deepgram import DeepgramClient

from models import BatchReport, EvalResult

logger = logging.getLogger(__name__)

SCORE_THRESHOLD = 80


class MedVoiceEvaluator:
    def __init__(self):
        dg_key = os.getenv("DEEPGRAM_API_KEY")
        if not dg_key:
            raise ValueError(
                "Deepgram API key not configured. See .env.example"
            )
        anthropic_key = os.getenv("ANTHROPIC_API_KEY")
        if not anthropic_key:
            raise ValueError(
                "Anthropic API key not configured. See .env.example"
            )

        # deepgram-sdk v6 reads DEEPGRAM_API_KEY from env automatically
        self.deepgram = DeepgramClient()
        self.anthropic = anthropic.AsyncAnthropic(api_key=anthropic_key)

    async def transcribe_audio(self, audio_bytes: bytes, mimetype: str) -> str:
        """Transcribe audio bytes using Deepgram Nova-2."""
        try:
            loop = asyncio.get_event_loop()

            def _transcribe():
                response = self.deepgram.listen.v1.media.transcribe_file(
                    request=audio_bytes,
                    model="nova-2",
                    smart_format=True,
                    punctuate=True,
                    language="en-US",
                )
                # response.results.channels[0].alternatives[0].transcript
                channels = response.results.channels
                if not channels or not channels[0].alternatives:
                    return ""
                return channels[0].alternatives[0].transcript or ""

            transcript = await loop.run_in_executor(None, _transcribe)
            return transcript.strip()

        except Exception as e:
            logger.error(f"Deepgram transcription error: {e}")
            raise RuntimeError(f"Audio transcription failed: {str(e)}")

    async def score_pronunciation(
        self,
        transcript: str,
        reference_term: str,
        phonetic_guide: str,
        mispronunciation_patterns: list[str],
    ) -> dict:
        """Use Claude as an LLM-judge to score pronunciation accuracy."""

        patterns_str = "\n".join(f"  - {p}" for p in mispronunciation_patterns)

        prompt = f"""You are an expert clinical pharmacist and phonetics specialist evaluating AI voice agent pronunciation accuracy.

## Reference Term
**Term:** {reference_term}
**Correct Pronunciation:** {phonetic_guide}

## Known Mispronunciation Patterns to Watch For
{patterns_str}

## Transcript to Evaluate
The AI voice agent said: "{transcript}"

## Your Task
Compare the transcript to the reference term and assess pronunciation accuracy. Consider:
1. Whether the transcript matches the reference term (accounting for ASR transcription artifacts)
2. Specific phoneme errors or stress pattern mistakes
3. Whether common mispronunciation patterns were exhibited

Respond ONLY with valid JSON in this exact format (no markdown, no extra text):
{{
  "score": <integer 0-100>,
  "passed": <boolean, true if score >= 80>,
  "phoneme_errors": [<list of specific error strings, empty if none>],
  "feedback": "<1-2 sentences of specific, actionable feedback>",
  "confidence": "<one of: high, medium, low>"
}}

Scoring guidance:
- 90-100: Correct pronunciation with proper stress and all phonemes accurate
- 80-89: Minor deviation, still clinically acceptable
- 60-79: Noticeable errors that could cause confusion
- 40-59: Significant mispronunciation; multiple phoneme errors
- 0-39: Unintelligible or completely wrong pronunciation"""

        async def _call_claude() -> dict:
            message = await self.anthropic.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=512,
                messages=[{"role": "user", "content": prompt}],
            )
            raw = message.content[0].text.strip()
            return json.loads(raw)

        try:
            result = await _call_claude()
        except json.JSONDecodeError:
            # Retry once on malformed JSON
            try:
                result = await _call_claude()
            except json.JSONDecodeError as e:
                raise RuntimeError(
                    f"Claude returned malformed JSON after retry: {str(e)}"
                )

        result["passed"] = result.get("score", 0) >= SCORE_THRESHOLD
        return result

    async def run_batch_eval(
        self,
        term_ids: list[str],
        audio_map: dict[str, tuple[bytes, str]],
    ) -> BatchReport:
        """Run concurrent evals for multiple terms."""
        from terms import get_term

        async def _eval_one(term_id: str) -> EvalResult | None:
            term = get_term(term_id)
            if term is None or term_id not in audio_map:
                return None
            audio_bytes, mimetype = audio_map[term_id]
            try:
                transcript = await self.transcribe_audio(audio_bytes, mimetype)
                scored = await self.score_pronunciation(
                    transcript,
                    term.name,
                    term.phonetic_guide,
                    term.mispronunciation_patterns,
                )
                return EvalResult(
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
            except Exception as e:
                logger.error(f"Batch eval failed for {term_id}: {e}")
                return None

        results = await asyncio.gather(*[_eval_one(tid) for tid in term_ids])
        results = [r for r in results if r is not None]

        if not results:
            return BatchReport(
                results=[],
                pass_rate=0.0,
                avg_score=0.0,
                total_terms=0,
                hardest_terms=[],
                timestamp=datetime.utcnow(),
            )

        pass_rate = sum(1 for r in results if r.passed) / len(results)
        avg_score = sum(r.score for r in results) / len(results)
        sorted_by_score = sorted(results, key=lambda r: r.score)
        hardest = [r.term_name for r in sorted_by_score[:5]]

        return BatchReport(
            results=results,
            pass_rate=round(pass_rate, 4),
            avg_score=round(avg_score, 2),
            total_terms=len(results),
            hardest_terms=hardest,
            timestamp=datetime.utcnow(),
        )
