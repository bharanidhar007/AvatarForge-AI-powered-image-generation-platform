
import os, httpx, random
from backend.config import settings
from backend.models_impl.utils import postprocess_cartoon

class Automatic1111Adapter:
    def generate(self, **params):
        prompt = params.get("prompt")
        style = params.get("style", "cartoon")
        hair = params.get("hair")
        outfit = params.get("outfit")
        palette = params.get("color_palette")
        width = int(params.get("width", 768))
        height = int(params.get("height", 768))
        guidance = float(params.get("guidance", 7.0))
        steps = int(params.get("steps", 28))
        seed = params.get("seed") or -1

        style_suffix = ""
        if style == "cartoon":
            style_suffix = ", cel-shaded, clean lineart, bold outlines, vibrant colors"
        elif style == "anime":
            style_suffix = ", anime style, high-contrast shading, crisp lines"
        elif style == "pixar":
            style_suffix = ", soft 3D toon, subsurface scattering, cinematic lighting"

        if hair: prompt += f", {hair} hair"
        if outfit: prompt += f", wearing {outfit}"
        if palette: prompt += f", color palette: {palette}"
        prompt += style_suffix

        payload = {
            "prompt": prompt,
            "seed": seed,
            "cfg_scale": guidance,
            "steps": steps,
            "width": width,
            "height": height,
            "sampler_index": "Euler a",
        }
        url = f"{settings.A1111_BASE_URL}/sdapi/v1/txt2img"
        with httpx.Client(timeout=180.0) as client:
            r = client.post(url, json=payload)
            r.raise_for_status()
            b64 = r.json()["images"][0]
        import base64
        img_bytes = base64.b64decode(b64.split(",",1)[-1])
        media_root = settings.MEDIA_ROOT
        os.makedirs(media_root, exist_ok=True)
        out_path = os.path.join(media_root, f"a1111_{random.randint(0,1e9):09d}.png")
        with open(out_path, "wb") as f:
            f.write(img_bytes)
        postprocess_cartoon(out_path)
        return out_path
