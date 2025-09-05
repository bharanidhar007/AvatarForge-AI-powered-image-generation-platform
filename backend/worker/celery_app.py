
import os
from celery import Celery
from backend.config import settings

celery_app = Celery(
    "avatarforge",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)
