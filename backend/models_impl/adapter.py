
from backend.config import settings
from .diffusers_adapter import DiffusersAdapter
from .automatic1111_adapter import Automatic1111Adapter
from .comfyui_adapter import ComfyUIAdapter
from .replicate_adapter import ReplicateAdapter

def get_adapter():
    backend = settings.MODEL_BACKEND.upper()
    if backend == "DIFFUSERS":
        return DiffusersAdapter()
    if backend == "AUTOMATIC1111":
        return Automatic1111Adapter()
    if backend == "COMFYUI":
        return ComfyUIAdapter()
    if backend == "REPLICATE":
        return ReplicateAdapter()
    raise ValueError(f"Unknown MODEL_BACKEND: {backend}")
