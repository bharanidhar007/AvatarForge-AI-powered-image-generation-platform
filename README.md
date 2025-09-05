
# AvatarForge — AI Cartoon/Avatar Generation Platform

AvatarForge is an end-to-end platform to generate **cartoon-style avatars** from prompts or reference images, with a roadmap toward **3D character generation**. It ships with:

- **Backend (FastAPI + Celery + Redis + Postgres)** for job-based image generation
- **Model adapters** for Local **Diffusers**, **AUTOMATIC1111** API, **ComfyUI** API, and **Replicate** (bring-your-own-key)
- **Worker** to run long image jobs off the web thread
- **React (Vite + TypeScript + Tailwind + shadcn)** frontend for delightful UX
- **Docker Compose** for one-command spin-up in dev
- **Clean code & docs**, with an explicit architecture and milestone mapping

> ⚠️ This repository contains runnable scaffolding and reference implementations. To actually generate images, you must configure a model backend (e.g., Diffusers with a local GPU, AUTOMATIC1111, ComfyUI, or Replicate). See **/docs/setup-models.md**.

---

## Quick Start (Docker)

```bash
# 1) Clone and enter
git clone <your-fork-or-local-path> avatarforge && cd avatarforge

# 2) Copy env template and adjust
cp .env.example .env
# Edit .env to point to your chosen model backend (one of: DIFFUSERS, AUTOMATIC1111, COMFYUI, REPLICATE)

# 3) Launch services
docker compose up --build

# API at http://localhost:8000
# Web at http://localhost:5173
# Flower (task monitor) at http://localhost:5555
```

## Local Dev (no Docker)

```bash
# Backend
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r backend/requirements.txt
cp .env.example .env
uvicorn backend.app:app --reload --port 8000

# Worker
celery -A backend.worker.celery_app worker --loglevel=info

# Frontend
cd frontend
npm install
npm run dev
```

## Architecture

- `backend/` — FastAPI app exposing REST endpoints. Uses Postgres via SQLModel, Redis for queues, and Celery workers for generation tasks.
- `backend/models_impl/` — Pluggable **ModelAdapter** implementations:
  - `diffusers_adapter.py` — Local Hugging Face Diffusers (SDXL / cartoon checkpoints)
  - `automatic1111_adapter.py` — AUTOMATIC1111 REST API
  - `comfyui_adapter.py` — ComfyUI HTTP API
  - `replicate_adapter.py` — Replicate.com API
- `backend/worker/` — Celery tasks and job orchestration.
- `frontend/` — Vite React + Tailwind + shadcn. Let users: enter prompt, upload reference image, choose style, hair/outfit/color, seed, guidance, and queue jobs. Shows gallery/history.
- `docs/` — Technical plan, milestone tracking, and setup guides.
- `docker-compose.yml` — API, worker, Redis, Postgres, web, and Flower.

## API Highlights

- `POST /api/generate` — queue a generation job (prompt + optional reference + config)
- `GET /api/jobs/{id}` — poll job status and fetch result metadata
- `GET /api/images` — list generated images (paginated)
- `GET /api/styles` — supported styles + tokens
- `POST /api/upscale` — optional 2x/4x upscale via model adapter
- `GET /healthz` — health check

See **/docs/api.md** for full request/response schemas.

## 3D Roadmap

See **/docs/3d-roadmap.md** for an incremental path from 2D avatars to 3D characters using:
- Pose estimation + depth (ControlNet)
- Mesh from image using **SMPL/PIXIE** or **PIFuHD**
- Textured mesh refinement (Neural textures / DreamHuman)
- Export to **GLB/FBX** for engines (Unity/Unreal)

## License

MIT (see LICENSE). Use responsibly. Ensure you have rights to prompts, references, and generated content in your jurisdiction.
