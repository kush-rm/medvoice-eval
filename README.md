# MedVoice Eval

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat-square&logo=fastapi)
![Claude](https://img.shields.io/badge/Claude-Sonnet_4-orange?style=flat-square)
![Deepgram](https://img.shields.io/badge/Deepgram-Nova--2-8b5cf6?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**Automated pronunciation scoring for AI voice agents on pharmaceutical and clinical terminology.** Upload or record audio, get instant phoneme-level feedback powered by Deepgram ASR + Claude LLM-judging.

---

## Why This Exists

AI voice agents are being deployed in clinical settings — reading drug names, dosing instructions, and adverse event descriptions to patients and providers. A mispronounced drug name isn't just embarrassing: it erodes trust, causes confusion, and in high-stakes contexts can contribute to medication errors. MedVoice Eval gives voice AI teams a fast, repeatable evaluation pipeline to catch pronunciation regressions before they reach production.

---

## Architecture

```
┌──────────────┐     audio bytes      ┌─────────────────────┐
│   Browser    │ ──────────────────▶  │   FastAPI Backend   │
│  (Upload /   │                      │     (main.py)       │
│   Record)    │ ◀──────────────────  │                     │
└──────────────┘    EvalResult JSON   └──────────┬──────────┘
                                                 │
                          ┌──────────────────────┼──────────────────────┐
                          │                      │                      │
                          ▼                      ▼                      ▼
               ┌──────────────────┐  ┌─────────────────────┐  ┌──────────────────┐
               │  Deepgram Nova-2 │  │  Claude Sonnet 4    │  │ Local JSON Store │
               │  (Transcription) │  │  (LLM Judge /       │  │ (eval_history    │
               │                  │  │   Phoneme Scoring)  │  │  .json)          │
               └──────────────────┘  └─────────────────────┘  └──────────────────┘
```

---

## Setup

### 1. Clone & Install

```bash
git clone https://github.com/your-username/medvoice-eval.git
cd medvoice-eval
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
cp .env.example .env
# Edit .env and add your keys:
# ANTHROPIC_API_KEY=sk-ant-...
# DEEPGRAM_API_KEY=...
```

Get your keys:
- Anthropic: https://console.anthropic.com
- Deepgram: https://console.deepgram.com

### 3. Run

```bash
uvicorn main:app --reload
```

Open http://localhost:8000 in your browser.

---

## How It Works

### Step 1 — Transcription (Deepgram Nova-2)
Audio is sent to Deepgram's Nova-2 medical-optimized ASR model. Nova-2 outperforms generic ASR on clinical terminology, reducing transcription error rates that would otherwise corrupt the downstream scoring.

### Step 2 — LLM Judging (Claude Sonnet 4)
The raw transcript is passed to Claude alongside:
- The reference term and correct IPA/phonetic guide
- Known mispronunciation patterns for that specific drug
- Scoring rubric (0–100, threshold 80 to pass)

Claude returns structured JSON with score, pass/fail, specific phoneme errors detected, and 1-2 sentences of actionable feedback.

### Step 3 — Structured Report
Results are stored locally in `eval_history.json` and surfaced through the web UI with score history, distribution charts, and hardest-term rankings.

---

## Example Eval Output

```json
{
  "term_id": "pembrolizumab",
  "term_name": "pembrolizumab",
  "transcript": "pem bro liz oo mab",
  "score": 91,
  "passed": true,
  "phoneme_errors": [],
  "feedback": "Pronunciation is accurate with correct stress on the third syllable. The 'zumab' suffix is rendered cleanly.",
  "confidence": "high",
  "timestamp": "2025-05-24T10:32:11.204Z",
  "audio_duration_ms": null
}
```

Failing example:

```json
{
  "term_id": "trastuzumab",
  "term_name": "trastuzumab",
  "transcript": "tras tuh zoo mab",
  "score": 62,
  "passed": false,
  "phoneme_errors": [
    "Incorrect stress: 'TUH' instead of 'TOO' on second syllable",
    "Vowel reduction in 'zu' syllable"
  ],
  "feedback": "The second syllable stress is misplaced, producing 'tras-TUH-zoo-mab' instead of the correct 'tras-TOO-zoo-mab'. The 'u' in the second syllable should be a full /uː/ not a schwa.",
  "confidence": "high",
  "timestamp": "2025-05-24T10:33:44.881Z"
}
```

---

## API Reference

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Web UI |
| GET | `/health` | API status + key configuration check |
| GET | `/terms` | All 50 reference terms |
| POST | `/eval/single` | Evaluate a single audio file (multipart: `audio` + `term_id`) |
| GET | `/history` | Last 100 eval results |
| GET | `/stats` | Aggregate stats + hardest terms |

---

## Golden Reference Dataset

50 terms across 8 categories:

| Category | Examples |
|----------|---------|
| Biologics | pembrolizumab, trastuzumab, dupilumab, rituximab |
| Cardiovascular | atorvastatin, sacubitril, ivabradine |
| Oncology | ibrutinib, venetoclax, nivolumab, bortezomib |
| Rare Disease | elosulfase alfa, cerliponase alfa |
| Neurology | natalizumab, lecanemab, nusinersen |
| Endocrinology | semaglutide, tirzepatide, empagliflozin |
| Infectious Disease | remdesivir, nirmatrelvir, dolutegravir |
| Clinical Terms | tachycardia, anaphylaxis, pharmacokinetics |

---

## Tech Stack

- **Backend**: FastAPI, Uvicorn, Pydantic v2, python-dotenv
- **ASR**: Deepgram Nova-2 via `deepgram-sdk`
- **LLM Judge**: Anthropic Claude Sonnet 4 (`claude-sonnet-4-20250514`)
- **Frontend**: Vanilla HTML/CSS/JS, Chart.js
- **Storage**: Local JSON file (no database required)

---

## License

MIT — see [LICENSE](LICENSE).

---

*Built as a technical prototype for Synthio Labs engineering evaluation.*
