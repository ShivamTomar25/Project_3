# rag. Academy

An educational learning product about Retrieval-Augmented Generation, created by Shivam Tomar as an assignment project. It is not an official NxtWave product.

## Main pages

- **Home** `/` — introduction and a labeled, simulated evidence experiment.
- **Learn** `/learn` — interactive RAG article, vector math and chunking lab.
- **Watch** `/classroom` — one shared, persistent masterclass video and local personal notes. Once uploaded, the page shows the video player without replace or remove controls.
- **Practice** `/assessment` — five learning challenges.
- **Study AI** `/study` — persistent PDF workspace with page-aware extraction, Supabase-backed vector retrieval, Groq answers, PDF preview, citations and study tools.

## Local setup

Requirements: Node.js 18+ and Python 3.11+.

```bash
npm install
cp .env.example .env.local
npm run dev
```

In a second terminal, start the API (with `backend/.env` configured for Supabase Storage and Groq):

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# backend/.env is ignored by git and contains the selected server settings
uvicorn app.main:app --reload
```

The site is at http://localhost:3000 and the API is at http://localhost:8000. The supplied `backend/.env` uses the attached Supabase Storage, Groq and local embedding configuration. The database/JWT credentials from that config are not used by this app and are not copied into it.

## Persistence and free deployment

In local development and deployment, the private Supabase bucket is the only storage for PDFs, indexes and the shared video. The API no longer saves or serves uploaded media from local files. The local video already in `backend/data` is ignored; upload it to Supabase after compressing it below the free plan's per-file limit.

For the free deployment, `render.yaml` creates a free Render API service. Render Free has an ephemeral filesystem and spins down after 15 minutes idle, so its local files are not durable. The production config stores the video, original PDFs and compact vector indexes in private Supabase Storage. It does not require a Qdrant Cloud cluster or Qdrant API key. In Render, set `SUPABASE_URL`, `SUPABASE_SECRET_KEY`, `SUPABASE_STORAGE_BUCKET`, `GROQ_API_KEY`, `CLASSROOM_UPLOAD_TOKEN`, and `ALLOWED_ORIGINS`; keep secret values in the Render environment settings.

Create a private Supabase Storage bucket named `rag-academy`. Supabase's Free plan includes 1 GB of file storage, shared by the video, PDFs and indexes. Render Free services sleep after 15 minutes idle and may take about a minute to wake. These free tiers suit a demo, but have inactivity and capacity limits.


PDF uploads are limited to 20 MB and 500 pages by default. Classroom video uploads are limited to 50 MB to fit Supabase Free's maximum file size. Only selectable PDF text is indexed; scanned PDFs need OCR, which is not implemented. Embeddings use BAAI/bge-small-en-v1.5 through FastEmbed (384 dimensions); generation uses the configured Groq model. Never put API keys in frontend variables or commit them to Git.

## Evaluation and checks

```bash
npm run typecheck
npm run build
cd backend && .venv/bin/pytest -q
```

The evaluation harness is a starting point and does not establish reliability. Similarity thresholds are heuristics; inspect the cited evidence before relying on generated answers.
