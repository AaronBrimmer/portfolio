"""Resize every image in a folder for the web and copy it into the site's images/.

Usage: python -E -P -X utf8 resize_photos.py "<photo folder>" "<repo>/images" <prefix>
- Longest side capped at 1600 px; EXIF rotation applied.
- JPEG quality 82 (progressive); PNGs stay PNG (diagrams, screenshots).
- Output name: <prefix>-<original name, lowercased, spaces to dashes>.jpg|png
- Prints: filename width height ratio(w/h) size. Use the ratio for --r in .photo-row.
Needs Pillow: python -m pip install --user pillow
"""
import os, re, sys
from PIL import Image, ImageOps

src, dst, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(dst, exist_ok=True)
# HEIC needs the pillow-heif plugin; ask the user to export HEIC photos as JPEG.
exts = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}
for f in sorted(os.listdir(src)):
    name, ext = os.path.splitext(f)
    if ext.lower() not in exts:
        continue
    try:
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, f)))
    except Exception as e:
        print(f"SKIPPED {f}: {e}")
        continue
    im.thumbnail((1600, 1600))
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if ext.lower() == ".png":
        out = f"{prefix}-{slug}.png"
        im.save(os.path.join(dst, out), optimize=True)
    else:
        out = f"{prefix}-{slug}.jpg"
        im.convert("RGB").save(os.path.join(dst, out), quality=82, optimize=True, progressive=True)
    w, h = im.size
    kb = os.path.getsize(os.path.join(dst, out)) // 1024
    print(f"{out}\t{w}\t{h}\t{w / h:.2f}\t{kb} KB")
