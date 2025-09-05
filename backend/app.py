
import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from backend.config import settings
from backend.db import init_db, SessionDep
from backend.schemas import GenerateRequest, JobOut, ImageOut, StyleOut
from backend.crud import create_job, get_job, list_images, list_styles
from backend.worker.tasks import enqueue_generation
from pathlib import Path

app = FastAPI(title="AvatarForge API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.CORS_ALLOW_ORIGINS],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_start():
    init_db()
    Path(settings.MEDIA_ROOT).mkdir(parents=True, exist_ok=True)

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.get("/api/styles", response_model=List[StyleOut])
def api_styles():
    return list_styles()

@app.post("/api/generate", response_model=JobOut)
async def api_generate(
    prompt: str = Form(...),
    seed: Optional[int] = Form(None),
    guidance: float = Form(7.0),
    steps: int = Form(28),
    width: int = Form(768),
    height: int = Form(768),
    style: str = Form("cartoon"),
    hair: Optional[str] = Form(None),
    outfit: Optional[str] = Form(None),
    color_palette: Optional[str] = Form(None),
    reference: Optional[UploadFile] = File(None),
):
    # Save reference if provided
    ref_path = None
    if reference is not None:
        ext = os.path.splitext(reference.filename)[1] or ".png"
        ref_path = os.path.join(settings.MEDIA_ROOT, f"ref_{os.urandom(4).hex()}{ext}")
        with open(ref_path, "wb") as f:
            f.write(await reference.read())

    payload = GenerateRequest(
        prompt=prompt,
        seed=seed,
        guidance=guidance,
        steps=steps,
        width=width,
        height=height,
        style=style,
        hair=hair,
        outfit=outfit,
        color_palette=color_palette,
        reference_path=ref_path,
    )
    job = create_job(payload)
    enqueue_generation(job.id)
    return job

@app.get("/api/jobs/{job_id}", response_model=JobOut)
def api_job(job_id: str):
    job = get_job(job_id)
    if not job:
        raise HTTPException(404, "Job not found")
    return job

@app.get("/api/images", response_model=List[ImageOut])
def api_images(limit: int = 24, offset: int = 0):
    return list_images(limit=limit, offset=offset)

@app.get("/media/{filename}")
def media(filename: str):
    path = os.path.join(settings.MEDIA_ROOT, filename)
    if not os.path.exists(path):
        raise HTTPException(404, "File not found")
    return FileResponse(path)
