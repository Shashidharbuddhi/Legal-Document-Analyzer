# Legal Document Analyzer

Legal Document Analyzer is a full-stack AI-assisted application for uploading contracts and legal files, extracting important clauses, generating summaries, and surfacing risks and obligations through a clean dashboard.

## Features

- Upload and parse `PDF`, `DOCX`, and `TXT` files
- Detect key legal clauses with confidence scoring
- Generate `TL;DR` and structured summaries
- Highlight obligations, risky language, and named entities
- Persist analyzed documents in SQLite
- React dashboard with upload, analysis, clause explorer, and risk cards
- Docker support for local containerized runs

## Project Structure

```text
legal-document-analyzer/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── data/
│   │   └── samples/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── lib/
│   │   └── styles/
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## Backend Overview

The backend uses `FastAPI` and a hybrid NLP pipeline:

- Parsing:
  - `PyMuPDF` or `pdfplumber` for PDF
  - `python-docx` for DOCX
  - plain text reader for TXT
- Clause detection:
  - Rule-based legal phrase matching with confidence scoring
  - Sentence-level chunking for section extraction
  - Optional Hugging Face model loading for future upgrades
- Summarization:
  - Local extractive summarizer by default
  - Optional transformer summarizer via environment variable
- Risk analysis:
  - Pattern-based risk and obligation detection
- Storage:
  - SQLite via SQLAlchemy

## Frontend Overview

The frontend uses `React` + `Vite` and provides:

- Drag-and-drop style upload form
- Clause cards with confidence indicators
- Risk level badges and flagged phrases
- Structured summary panels
- Entity extraction view
- Multi-document history sidebar

## Quick Start

### 1. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API starts on `http://localhost:8000`.

Optional ML extras for transformer summarization and PyMuPDF support:

```bash
pip install -r requirements-optional-ml.txt
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

The UI starts on `http://localhost:5173`.

## API Endpoints

- `POST /upload` uploads and parses a document
- `POST /analyze/{document_id}` runs clause extraction, summary, risk analysis, and entity extraction
- `GET /summary/{document_id}` returns generated summaries
- `GET /clauses/{document_id}` returns extracted clauses
- `GET /documents` lists stored analyses
- `GET /documents/{document_id}` returns the full stored analysis payload

## Evaluation

The repository includes a small labeled benchmark for clause classification at `backend/data/evaluation/clause_eval.json`.

Run:

```bash
cd backend
python scripts/evaluate_clause_detector.py
```

This prints:

- accuracy
- per-class precision / recall / F1
- macro averages
- confusion matrix

## Environment Variables

Backend supports these optional variables:

```bash
TRANSFORMER_SUMMARY_MODEL=sshleifer/distilbart-cnn-12-6
USE_TRANSFORMER_SUMMARY=false
MAX_UPLOAD_SIZE_MB=15
```

If `USE_TRANSFORMER_SUMMARY=true`, the app attempts to load a Hugging Face summarization pipeline. When unavailable, it safely falls back to extractive summarization. Those heavier dependencies are split into `backend/requirements-optional-ml.txt` so the base app stays easy to run locally.

## Sample Dataset Usage

The repository includes a sample agreement at [backend/data/samples/sample_contract.txt](/home/shashidhar/anlp%20presentation/backend/data/samples/sample_contract.txt).

For larger experimentation:

- `CUAD`: map labeled clause spans to the clause taxonomy used in `backend/app/services/clause_detector.py`
- `LEDGAR`: fine-tune or benchmark clause section classification against the same categories

The current implementation is modular so you can replace the rule-based classifier with a fine-tuned transformer in `backend/app/services/clause_detector.py`.

## Docker

```bash
docker compose up --build
```

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`

## Suggested Next Upgrades

- Plug in `nlpaueb/legal-bert-base-uncased` or another legal encoder for clause classification
- Add sentence span highlighting in a PDF viewer
- Add chat-based Q&A over uploaded contracts
- Compare multiple documents side by side
- Fine-tune clause classifiers on CUAD or LEDGAR
