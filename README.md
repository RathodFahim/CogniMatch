# Redrob Candidate Ranking Engine

> **Hackathon submission** — Rank 100 000 candidates from JSONL against a fixed Senior AI Engineer job description. Everything runs **offline** (no APIs, no network). Output: a CSV with exactly **100 rows**: `candidate_id, rank, score, reasoning`.

---

## Architecture

```
candidates.jsonl ──► candidate_loader ──► feature_extractor ──┐
                                                              │
                     jd_profile (Senior AI Engineer)          │
                         │                                    │
                         ▼                                    ▼
                  ┌──────────────── SCORING PIPELINE ─────────────────┐
                  │                                                   │
                  │  ┌─────────────┐  ┌──────────────┐               │
                  │  │ TF-IDF      │  │ BM25 Keyword │               │
                  │  │ Semantic    │  │ Matching     │               │
                  │  │ (0.20)      │  │ (0.10)       │               │
                  │  └──────┬──────┘  └──────┬───────┘               │
                  │         │                │                        │
                  │  ┌──────┴──────┐  ┌──────┴───────┐               │
                  │  │ Skill Match │  │ Experience   │               │
                  │  │ (0.25)      │  │ Fit (0.20)   │               │
                  │  └──────┬──────┘  └──────┬───────┘               │
                  │         │                │                        │
                  │  ┌──────┴──────┐  ┌──────┴───────┐               │
                  │  │ Career      │  │ Behavioral   │               │
                  │  │ Quality     │  │ Signals      │               │
                  │  │ (0.15)      │  │ (0.10)       │               │
                  │  └──────┬──────┘  └──────┬───────┘               │
                  │         │                │                        │
                  │         ▼                ▼                        │
                  │      hybrid_scorer (weighted aggregation)         │
                  │              │                                    │
                  │              ▼                                    │
                  │      honeypot_detector (zero-score fakes)         │
                  │              │                                    │
                  └──────────────┼────────────────────────────────────┘
                                 │
                                 ▼
                       reasoning_generator
                                 │
                                 ▼
                         output_writer
                                 │
                                 ▼
                        submission.csv (100 rows)
```

---

## Setup

```bash
# 1. Clone and enter the project
cd candidate-ranking-engine/

# 2. Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Place your data
#    Put `candidates.jsonl` in the data/ directory
cp /path/to/candidates.jsonl ./data/
```

### Requirements

| Package        | Version   | Purpose                          |
|----------------|-----------|----------------------------------|
| pandas         | ≥ 2.2.0   | Data manipulation                |
| numpy          | ≥ 1.26.0  | Numerical arrays                 |
| scikit-learn   | ≥ 1.4.0   | TF-IDF vectorisation             |
| rank-bm25      | ≥ 0.2.2   | BM25 keyword scoring             |
| fastapi        | ≥ 0.111.0 | API demo endpoint                |
| uvicorn        | ≥ 0.30.0  | ASGI server                      |
| rich           | ≥ 13.7.0  | Console output & progress bars   |
| pydantic       | ≥ 2.7.0   | Request/response validation      |

---

## Quick Start

```bash
python rank.py --candidates ./data/candidates.jsonl --out ./outputs/submission.csv
```

The engine will:
1. Load and parse all candidates from the JSONL file
2. Run honeypot detection to flag synthetic/fake profiles
3. Score every candidate across 6 dimensions
4. Aggregate scores with configurable weights
5. Generate human-readable reasoning for the top 100
6. Write the submission CSV

Expected runtime: **< 5 minutes** on a single CPU core with < 16 GB RAM.

---

## Web Sandbox Demo (FastAPI + React)

To present the engine with a premium UI, we built a modern **React Frontend** that hooks into the FastAPI backend.

### 1. Start the Backend API
```bash
uvicorn api.main:app --host 127.0.0.1 --port 8000
```

### 2. Start the Frontend UI
```bash
cd frontend
npm install
npm run dev
```
Navigate to **`http://127.0.0.1:5173`** in your browser.

**Features of the UI:**
- **Premium Dark Mode**: Built with Vite, React, and a custom Linear-inspired minimal CSS architecture.
- **Instant Demo**: Injects the Top 10 actual candidates dynamically to show live ranking, scores, and AI reasoning without locking up the browser.

### API Endpoints

| Method | Path      | Description                                      |
|--------|-----------|--------------------------------------------------|
| POST   | `/rank`   | Score & rank ≤ 100 candidates, return top-N JSON  |
| GET    | `/health` | Liveness probe → `{"status": "ok"}`              |
| GET    | `/stats`  | Engine metadata, weights, version info            |

---

## Scoring Methodology

The engine evaluates every candidate across **six orthogonal dimensions**, each producing a normalised score ∈ \[0, 1\]:

### 1. TF-IDF Semantic Similarity (weight: 0.20)
Builds TF-IDF vectors from the JD and each candidate's profile text, then computes cosine similarity. Captures overall semantic alignment beyond exact keyword matches.

### 2. Skill Match (weight: 0.25)
Extracts required and preferred skills from the JD specification and matches them against each candidate's listed skills. Uses fuzzy matching and synonym expansion (e.g. "ML" ↔ "Machine Learning"). The **highest-weighted component** — directly measures technical qualification.

### 3. Experience Fit (weight: 0.20)
Evaluates years of experience against the ideal range (5–9 years for a Senior role, centred on 7). Uses a Gaussian decay curve — candidates in the sweet spot score highest, with graceful degradation for under- or over-experienced profiles.

### 4. Career Quality (weight: 0.15)
Assesses career trajectory: number of roles held, seniority progression, company quality. Penalises job-hopping (< 1 year per role) and rewards stable upward progression at recognised organisations.

### 5. Behavioral Signals (weight: 0.10)
Incorporates engagement metrics: response rate, profile completeness, platform activity. Higher engagement correlates with candidate availability and interest.

### 6. BM25 Keyword Matching (weight: 0.10)
Probabilistic keyword-level matching using the Okapi BM25 algorithm. Complements TF-IDF by weighting rare, discriminative terms more heavily.

---

## Honeypot Detection

The engine identifies and **zero-scores** synthetic or fraudulent profiles using multi-signal heuristics:

- **Duplicate content detection** — near-identical profiles across candidates
- **Statistical anomalies** — impossibly perfect skill coverage, unrealistic experience claims
- **Pattern matching** — known fake-profile templates, placeholder text
- **Consistency checks** — timeline gaps, contradictory data points

Flagged candidates receive a final score of **0.0** and are excluded from the top-100 output.

---

## Anti-Pattern Penalties

Several patterns trigger score reductions:

| Anti-Pattern               | Impact                                   |
|----------------------------|------------------------------------------|
| Consulting-only career     | Career quality penalty (TCS, Infosys…)   |
| Extremely short tenures    | Career quality reduction                 |
| No production ML evidence  | Skill match penalty                      |
| Non-relevant titles        | Experience fit reduction                 |
| Low platform engagement    | Behavioral score decrease                |

---

## Reasoning Generation

Each of the 100 output candidates receives a **specific, honest, 1–2 sentence** reasoning string that:

- References **real data** from the candidate profile (title, years, specific skills, company)
- Adapts **tone by rank tier**:
  - **Top 10**: Confident — highlights strengths directly
  - **Ranks 30–60**: Balanced — notes both strengths and gaps
  - **Ranks 80–100**: Hedged — acknowledges limitations honestly
- Mentions practical factors: notice period, engagement rate, career trajectory
- Never hallucinate details not present in the source data

**Examples:**
```
"ML Engineer with 6.8 yrs at product companies; strong embeddings + FAISS experience; 30-day notice; high engagement (0.78 response rate)."

"Data Scientist with 4.1 yrs; some NLP exposure but primarily tabular ML; limited production evidence; moderate platform engagement."

"Backend Engineer with 8.2 yrs; relevant Python + search infrastructure experience but no explicit ML/AI skills; included for strong career trajectory and engagement."
```

---

## Compute Constraints

This engine is designed for **hackathon compliance**:

| Constraint          | Limit         | Status |
|---------------------|---------------|--------|
| Runtime             | < 5 minutes   | ✅      |
| Memory              | < 16 GB RAM   | ✅      |
| CPU-only            | No GPU needed | ✅      |
| Offline             | No network    | ✅      |
| Output              | Exactly 100   | ✅      |

---

## Project Structure

```
candidate-ranking-engine/
├── rank.py                  # CLI entry point
├── requirements.txt         # Python dependencies
├── README.md                # This file
│
├── src/
│   ├── __init__.py
│   ├── config.py            # All hyperparameters & weights
│   ├── candidate_loader.py  # JSONL loading & validation
│   ├── feature_extractor.py # Profile text builder
│   ├── jd_profile.py        # JD text & parsed structure
│   ├── honeypot_detector.py # Fake profile detection
│   ├── tfidf_scorer.py      # TF-IDF cosine similarity
│   ├── bm25_scorer.py       # BM25 keyword matching
│   ├── skill_matcher.py     # Skill set comparison
│   ├── experience_scorer.py # Experience fit Gaussian
│   ├── behavioral_scorer.py # Engagement signals
│   ├── hybrid_scorer.py     # Weighted score aggregation
│   ├── reasoning_generator.py # Human-readable explanations
│   ├── output_writer.py     # CSV writer & validator
│   └── pipeline.py          # Full orchestrator
│
├── api/
│   ├── __init__.py
│   └── main.py              # FastAPI demo app
│
├── frontend/                # Premium React Web UI
│   ├── src/
│   │   ├── App.jsx          # Ranking Dashboard UI
│   │   ├── index.css        # Minimalist Dark Mode CSS
│   │   └── sample_data.js   # Real top-10 candidates for demo
│   └── package.json
│
├── data/
│   └── candidates.jsonl     # Input data (not committed)
│
├── outputs/
│   └── submission.csv       # Generated output
│
└── tests/
    └── ...                  # Unit tests
```

---

## Limitations & Future Improvements

### Current Limitations
- **No deep semantic understanding** — relies on TF-IDF/BM25, not transformer embeddings
- **Keyword-level skill matching** — may miss implied skills from project descriptions
- **Template reasoning** — not LLM-generated; follows fixed patterns per rank tier
- **Single JD** — hardcoded for Senior AI Engineer; would need refactoring for multi-JD support

### Future Improvements
- **Sentence-transformer embeddings** (e.g. `all-MiniLM-L6-v2`) for richer semantic similarity
- **LLM-powered reasoning** with local models (Llama 3, Phi-3) for more natural language
- **Configurable JD input** — accept arbitrary JDs via CLI or API
- **Resume PDF parsing** — extract text from uploaded resumes
- **A/B testing framework** — compare scoring configurations empirically
- **Explainability dashboard** — visual breakdown of scoring components per candidate

---

## License

Built for the Redrob hackathon. Internal use only.
