
import os, random, torch
from pathlib import Path
from diffusers import StableDiffusionPipeline, EulerAncestralDiscreteScheduler
from backend.config import settings
from backend.models_impl.utils import postprocess_cartoon

_pipe_cache = None

class DiffusersAdapter:
    def _pipe(self):
        global _pipe_cache
        if _pipe_cache is None:
            pipe = StableDiffusionPipeline.from_pretrained(
                settings.DIFFUSERS_MODEL,
                torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
                safety_checker=None if not settings.DIFFUSERS_SAFETY_CHECKER else None,
            )
            pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
            if torch.cuda.is_available():
                pipe = pipe.to("cuda")
            _pipe_cache = pipe
        return _pipe_cache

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
        seed = params.get("seed") or random.randint(0, 2**31-1)

        # Style prompt assembly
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

        generator = torch.Generator(device="cuda" if torch.cuda.is_available() else "cpu").manual_seed(seed)
        out = self._pipe()(
            prompt,
            width=width, height=height,
            guidance_scale=guidance,
            num_inference_steps=steps,
            generator=generator
        ).images[0]

        media_root = settings.MEDIA_ROOT
        os.makedirs(media_root, exist_ok=True)
        out_path = os.path.join(media_root, f"gen_{seed}.png")
        out.save(out_path)
        postprocess_cartoon(out_path)
        return out_path
