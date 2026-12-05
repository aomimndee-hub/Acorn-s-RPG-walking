#!/usr/bin/env python3
"""ใช้: python slice.py sheet.png ชื่อสไปรต์ [scale=4]
sheet = RPG Maker แบบ 1 ตัว (3 คอลัมน์ x 4 แถว: down, left, right, up)"""
import sys, os, json
from PIL import Image
src, name = sys.argv[1], sys.argv[2]
scale = int(sys.argv[3]) if len(sys.argv) > 3 else 4
im = Image.open(src).convert("RGBA")
fw, fh = im.width // 3, im.height // 4
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sprites", name)
os.makedirs(out, exist_ok=True)
for r, d in enumerate(["down", "left", "right", "up"]):
    for c in range(3):
        f = im.crop((c*fw, r*fh, (c+1)*fw, (r+1)*fh)).resize((fw*scale, fh*scale), Image.NEAREST)
        f.save(os.path.join(out, f"{d}_{c}.png"))
idx = os.path.join(os.path.dirname(out), "index.json")
names = json.load(open(idx)) if os.path.exists(idx) else []
if name not in names: names.append(name)
json.dump(names, open(idx, "w"))
print("ok", name, fw*scale, "x", fh*scale)
