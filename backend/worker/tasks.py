
import os, json, time
from pathlib import Path
from backend.worker.celery_app import celery_app
from backend.crud import set_job_running, set_job_result, set_job_error, get_job
from backend.config import settings
from backend.models_impl.adapter import get_adapter

def enqueue_generation(job_id: str):
    generate_task.delay(job_id)

@celery_app.task
def generate_task(job_id: str):
    job = get_job(job_id)
    if not job:
        return
    set_job_running(job_id)
    params = json.loads(job.params)
    prompt = params["prompt"]

    try:
        adapter = get_adapter()
        out_path = adapter.generate(**params)
        set_job_result(job_id, out_path)
    except Exception as e:
        set_job_error(job_id, str(e))
