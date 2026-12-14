# rag. Academy

An educational learning product about Retrieval-Augmented Generation, created by Shivam Tomar as an assignment project. It is not an official NxtWave product.

## Main pages

- **Home** `/` — introduction and a labeled, simulated evidence experiment.
- **Learn** `/learn` — interactive RAG article, vector math and chunking lab.
- **Watch** `/classroom` — one shared, persistent masterclass video and local personal notes. Once uploaded, the page shows the video player without replace or remove controls.
- **Practice** `/assessment` — five learning challenges.
- **Study AI** `/study` — persistent PDF workspace with page-aware extraction, Qdrant retrieval, Groq answers, PDF preview, citations and study tools.

## Local setup

Requirements: Node.js 18+, Python 3.11+, and Docker.

```bash
npm install
cp .env.example .env.local
npm run dev
```

In a second terminal, run Qdrant and the API:

```bash
docker compose up -d qdrant
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# backend/.env is ignored by git and contains the selected server settings
uvicorn app.main:app --reload
```

The site is at http://localhost:3000 and the API is at http://localhost:8000. The supplied `backend/.env` uses the attached Supabase Storage, Groq and local embedding configuration. The database/JWT credentials from that config are not used by this app and are not copied into it.

## Persistence and free deployment

In local development, the private Supabase bucket is used for PDFs and the shared video when reachable; the backend can fall back to `backend/data`. Local Qdrant data lives in the Docker volume.

For the free deployment, `render.yaml` creates a free Render API service. Render Free has an ephemeral filesystem and spins down after 15 minutes idle, so its local files are not durable. The production config therefore requires Supabase Storage for original PDFs and video, and an external Qdrant Cloud cluster for vectors. In Render, set `QDRANT_URL`, `QDRANT_API_KEY`, `SUPABASE_URL`, `SUPABASE_SECRET_KEY`, `SUPABASE_STORAGE_BUCKET`, `GROQ_API_KEY`, `CLASSROOM_UPLOAD_TOKEN`, and `ALLOWED_ORIGINS`; keep all secret values in the Render environment settings.

Create a private Supabase Storage bucket matching `SUPABASE_STORAGE_BUCKET`. Supabase's Free plan includes 1 GB of file storage. Qdrant Cloud's Free cluster includes 4 GB disk and can be suspended after one week and deleted after four weeks without activity. Render Free services sleep after 15 minutes idle and may take about a minute to wake. These free tiers suit a demo, but have inactivity and capacity limits.

Deploy this repository to Render as a Blueprint, then create a free Qdrant Cloud cluster and put its URL and API key in the Render service settings. Deploy the Next.js project on Vercel from the repository root; set `NEXT_PUBLIC_API_BASE_URL` to the Render API URL. Set `ALLOWED_ORIGINS` on Render to the Vercel production URL and redeploy the API. The first video upload asks for `CLASSROOM_UPLOAD_TOKEN`. New PDF sources are linked to the random session ID in the browser that uploaded them; this app has no account recovery. Existing local uploads are not copied automatically to the hosted services, so upload the video and PDFs again after deploying.

PDF uploads are limited to 20 MB and 500 pages by default. Only selectable PDF text is indexed; scanned PDFs need OCR, which is not implemented. Embeddings use BAAI/bge-small-en-v1.5 through Qdrant FastEmbed (384 dimensions); generation uses the configured Groq model. Never put API keys in frontend variables or commit them to Git.

## Evaluation and checks

```bash
npm run typecheck
npm run build
cd backend && .venv/bin/pytest -q
```

The evaluation harness is a starting point and does not establish reliability. Similarity thresholds are heuristics; inspect the cited evidence before relying on generated answers.
