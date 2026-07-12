# Redline — AI Resume & Job Match Assistant

Upload a resume (PDF) and a job description. The app parses the resume,
retrieves similar strong example bullets from a small knowledge base (RAG,
via ChromaDB), and calls Claude to:

- flag matched / missing / nice-to-have skills against the job description
- rewrite each resume bullet with stronger phrasing (shown as a red-pen markup)
- draft a tailored cover letter
- write a first-person answer to "Why do you fit this role?"

## Stack

- **Frontend:** React + Vite (plain CSS, no framework)
- **Backend:** FastAPI
- **LLM:** Anthropic API (Claude)
- **RAG / vector store:** ChromaDB (local, persisted to disk), with a small
  seeded knowledge base of example resume bullets in
  `backend/knowledge_base/seed_examples.py`
- **PDF parsing:** pdfplumber

## Project layout

```
resume-job-match/
├── backend/
│   ├── main.py              # FastAPI app + /api/analyze endpoint
│   ├── resume_parser.py     # PDF text + bullet extraction
│   ├── rag.py                # ChromaDB retrieval layer
│   ├── llm_service.py        # Anthropic API calls (skills, rewrites, letter, why-fit)
│   ├── knowledge_base/
│   │   └── seed_examples.py  # starter RAG knowledge base
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   └── components/
    │       ├── UploadForm.jsx
    │       └── ResultsPanel.jsx
    ├── package.json
    └── vite.config.js
```

## Setup

### 1. Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# edit .env and paste your ANTHROPIC_API_KEY

uvicorn main:app --reload --port 8000
```

The first request that touches ChromaDB will download a small local
embedding model (`all-MiniLM-L6-v2`, a few dozen MB) — this needs internet
access once, then it's cached locally. No OpenAI key is needed; retrieval
runs fully offline after that.

Check it's alive: open `http://localhost:8000/api/health` or
`http://localhost:8000/docs` for interactive API docs.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. It talks to the backend at
`http://localhost:8000` by default — override with a `.env` file containing
`VITE_API_BASE=http://your-backend-host:8000` if needed.

## How the RAG piece works

`backend/knowledge_base/seed_examples.py` holds ~18 example resume bullets
across domains (software, data science, product, analytics, research,
leadership, marketing), each with strong action-verb phrasing and
quantified impact. On first run, `rag.py` embeds these into a persistent
ChromaDB collection. When a job description comes in, the backend retrieves
the most semantically similar examples and passes them to Claude as style
references when rewriting the candidate's bullets — so rewrites follow
proven structure (verb, mechanism, quantified result) instead of generic
LLM filler.

To make this genuinely useful, replace the seed data with real, anonymized
strong bullets relevant to the roles you're targeting, or call
`rag.add_custom_example(...)` to grow the collection over time.

## Notes / things to harden before treating this as production

- No auth, no rate limiting, no file-size cap on uploads — add these before
  deploying anywhere public.
- The PDF bullet-extraction is heuristic (looks for bullet markers, falls
  back to action-verb sentence matching). Resumes with unusual formatting
  or scanned/image-only PDFs won't parse well — you'd want OCR
  (e.g. `pytesseract`) for the latter.
- Swap ChromaDB's `PersistentClient` for a hosted Pinecone client if you
  want the knowledge base shared across multiple backend instances —
  `rag.py` isolates that logic so the rest of the app doesn't need to change.
- The Anthropic model name is set via `ANTHROPIC_MODEL` in `.env`
  (defaults to `claude-sonnet-5`) — check
  https://docs.claude.com for the current recommended model string.
