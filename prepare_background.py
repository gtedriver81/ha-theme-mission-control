#!/usr/bin/env python3
"""Builds www/background.jpg (2560x1440) from NASA's "Black Marble - Americas" (Suomi NPP,
2012; NASA imagery, public domain): the night globe, large and cropped, on near-black.
Usage: prepare_background.py <path to GSFC_20171208_Archive_e001587~orig.jpg>
Source: https://images.nasa.gov/details/GSFC_20171208_Archive_e001587"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance

W, H = 2560, 1440
D = 1750                       # globe diameter on the canvas (taller than the screen, like the mockup)
CX, CY = int(W * 0.56), int(H * 0.56)

src = Image.open(sys.argv[1]).convert("RGB")      # 8192 x 8192, globe roughly centred
s = src.size[0]
# globe spans about 74 % of the frame; crop a square with a small margin around it
half = int(s * 0.40)
c = s // 2
globe = src.crop((c - half, c - half, c + half, c + half))
size = int(D / 0.74 * 0.80)
globe = globe.resize((size, size), Image.LANCZOS)
bg = globe.getpixel((5, 5))
canvas = Image.new("RGB", (W, H), bg)
canvas.paste(globe, (CX - size // 2, CY - size // 2))
canvas = ImageEnhance.Brightness(canvas).enhance(0.92)
out = Path(__file__).parent / "www" / "background.jpg"
canvas.save(out, "JPEG", quality=84, optimize=True, progressive=True)
print(out, out.stat().st_size, "background colour", "#%02x%02x%02x" % bg)
