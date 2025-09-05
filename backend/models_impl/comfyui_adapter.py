
# Minimal ComfyUI HTTP client for a simple workflow; users should adapt to their graph.
import os, httpx, random, json
from backend.config import settings
from backend.models_impl.utils import postprocess_cartoon

class ComfyUIAdapter:
    def generate(self, **params):
        prompt = params.get("prompt")
        style = params.get("style", "cartoon")
        hair = params.get("hair")
        outfit = params.get("outfit")
        palette = params.get("color_palette")
        width = int(params.get("width", 768))
        height = int(params.get("height", 768))

        if hair: prompt += f", {hair} hair"
        if outfit: prompt += f", wearing {outfit}"
        if palette: prompt += f", color palette: {palette}"

        graph = {
            "prompt": prompt,
            "width": width,
            "height": height,
            "style": style
        }

        url = f"{settings.COMFYUI_BASE_URL}/generate"
        with httpx.Client(timeout=180.0) as client:
            r = client.post(url, json=graph)
            r.raise_for_status()
            b64 = r.json()["image"]
        import base64
        img_bytes = base64.b64decode(b64.split(",",1)[-1])
        media_root = settings.MEDIA_ROOT
        os.makedirs(media_root, exist_ok=True)
        out_path = os.path.join(media_root, f"comfy_{random.randint(0,1e9):09d}.png")
        with open(out_path, "wb") as f:
            f.write(img_bytes)
        postprocess_cartoon(out_path)
        return out_path
