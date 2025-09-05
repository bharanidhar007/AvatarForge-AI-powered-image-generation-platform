
from sqlmodel import SQLModel, Field, create_engine, Session, select
from typing import Optional
from datetime import datetime
from backend.config import settings

engine = create_engine(settings.DATABASE_URL, echo=False)

class Job(SQLModel, table=True):
    id: str = Field(primary_key=True)
    prompt: str
    status: str = "queued"  # queued|running|succeeded|failed
    params: str  # JSON
    image_path: Optional[str] = None
    error: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class GeneratedImage(SQLModel, table=True):
    id: int = Field(primary_key=True)
    job_id: str
    path: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

def init_db():
    SQLModel.metadata.create_all(engine)

def SessionDep():
    return Session(engine)
