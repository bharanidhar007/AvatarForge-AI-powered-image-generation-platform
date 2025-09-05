
import os
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

def postprocess_cartoon(path: str):
    # Lightweight, optional: slight sharpen & saturation bump
    im = Image.open(path).convert("RGB")
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=120, threshold=3))
    sat = ImageEnhance.Color(im).enhance(1.1)
    sat.save(path)
    return path
