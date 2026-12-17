# Reduit le poids des photos .webp (garde le meme nom). Utilisation : python compress.py
from PIL import Image
import glob, os
files = sorted(set(glob.glob("*.webp") + glob.glob("*.webP")))
for f in files:
    if f.lower() == "hero.webp":
        continue
    before = os.path.getsize(f) // 1024
    im = Image.open(f).convert("RGB")
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    im.save(f, "WEBP", quality=75, method=6)
    print(f, before, "KB ->", os.path.getsize(f) // 1024, "KB")
print("Termine.")