
import os, httpx, random
from backend.config import settings
from backend.models_impl.utils import postprocess_cartoon

class ReplicateAdapter:
    def generate(self, **params):
        prompt = params.get("prompt")
        headers = {"Authorization": f"Token {settings.REPLICATE_API_TOKEN}"}
        payload = {
            "input": {"prompt": prompt}
        }
        model = settings.REPLICATE_MODEL
        with httpx.Client(timeout=300.0) as client:
            r = client.post(f"https://api.replicate.com/v1/predictions", json={"version": model, **payload}, headers=headers)
            r.raise_for_status()
            pred = r.json()
            # naive polling
            url = pred["urls"]["get"]
            while True:
                s = client.get(url, headers=headers).json()
                if s["status"] in ("succeeded","failed","canceled"):
                    if s["status"] != "succeeded":
                        raise RuntimeError(f"Replicate job failed: {s.get('error')}")
                    image_url = s["output"][0]
                    img = client.get(image_url).content
                    break
        media_root = settings.MEDIA_ROOT
        os.makedirs(media_root, exist_ok=True)
        out_path = os.path.join(media_root, f"rep_{random.randint(0,1e9):09d}.png")
        with open(out_path, "wb") as f:
            f.write(img)
        postprocess_cartoon(out_path)
        return out_path
