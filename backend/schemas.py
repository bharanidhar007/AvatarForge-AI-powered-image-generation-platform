
from pydantic import BaseModel
from typing import Optional, List

class GenerateRequest(BaseModel):
    prompt: str
    seed: Optional[int] = None
    guidance: float = 7.0
    steps: int = 28
    width: int = 768
    height: int = 768
    style: str = "cartoon"
    hair: Optional[str] = None
    outfit: Optional[str] = None
    color_palette: Optional[str] = None
    reference_path: Optional[str] = None

class JobOut(BaseModel):
    id: str
    prompt: str
    status: str
    params: str
    image_path: Optional[str] = None
    error: Optional[str] = None

class ImageOut(BaseModel):
    path: str

class StyleOut(BaseModel):
    key: str
    label: str
    tokens: List[str]
