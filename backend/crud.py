
import json, uuid, os
from sqlmodel import Session, select
from backend.db import Job, GeneratedImage, SessionDep
from backend.schemas import GenerateRequest, StyleOut

STYLES = [
    StyleOut(key="cartoon", label="Cartoon", tokens=["cel", "toon", "flat shading"]),
    StyleOut(key="anime", label="Anime", tokens=["anime style", "2D anime", "clean lines"]),
    StyleOut(key="pixar", label="Pixar", tokens=["3D toon", "soft lighting", "big eyes"]),
]

def list_styles():
    return STYLES

def create_job(payload: GenerateRequest) -> Job:
    job_id = uuid.uuid4().hex
    job = Job(
        id=job_id,
        prompt=payload.prompt,
        status="queued",
        params=json.dumps(payload.model_dump()),
    )
    with SessionDep() as s:
        s.add(job)
        s.commit()
        s.refresh(job)
    return job

def get_job(job_id: str) -> Job | None:
    with SessionDep() as s:
        stmt = select(Job).where(Job.id == job_id)
        job = s.exec(stmt).first()
        return job

def set_job_running(job_id: str):
    with SessionDep() as s:
        job = s.get(Job, job_id)
        if job:
            job.status = "running"
            s.add(job); s.commit()

def set_job_result(job_id: str, image_path: str):
    with SessionDep() as s:
        job = s.get(Job, job_id)
        if job:
            job.status = "succeeded"
            job.image_path = image_path
            s.add(job)
            s.add(GeneratedImage(job_id=job_id, path=image_path))
            s.commit()

def set_job_error(job_id: str, error: str):
    with SessionDep() as s:
        job = s.get(Job, job_id)
        if job:
            job.status = "failed"
            job.error = error
            s.add(job); s.commit()

def list_images(limit: int = 24, offset: int = 0):
    with SessionDep() as s:
        rows = s.exec(select(GeneratedImage).order_by(GeneratedImage.id.desc()).offset(offset).limit(limit)).all()
        return [{"path": r.path} for r in rows]
