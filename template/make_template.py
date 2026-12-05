from PIL import Image, ImageDraw, ImageFont
import os
here = os.path.dirname(os.path.abspath(__file__))
FW = FH = 32
ROWS = [("DOWN", "front"), ("LEFT", "faces left"), ("RIGHT", "faces right"), ("UP", "back")]
COLS = [("0", "step A"), ("1", "STAND"), ("2", "step B")]
F = lambda s, b=False: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", s)

# ---- 1) guide ที่มีป้ายอธิบาย ----
S = 8; LM, TM = 150, 70
W, H = LM + 3*FW*S + 10, TM + 4*FH*S + 50
g = Image.new("RGB", (W, H), "#1f2335"); d = ImageDraw.Draw(g)
d.text((10, 10), "Walker sprite template  (96x128 px, 3 cols x 4 rows, 32x32 per cell)", font=F(15, True), fill="#fff")
for c, (n, t) in enumerate(COLS):
    x = LM + c*FW*S
    d.text((x+8, 36), f"Frame {n}", font=F(14, True), fill="#9fb4ff"); d.text((x+8, 52), t, font=F(12), fill="#aaa")
for r, (n, t) in enumerate(ROWS):
    y = TM + r*FH*S
    d.text((10, y+100), n, font=F(18, True), fill="#ffd27f"); d.text((10, y+124), t, font=F(12), fill="#aaa")
    for c in range(3):
        x0, y0 = LM + c*FW*S, y
        d.rectangle([x0, y0, x0+FW*S-1, y0+FH*S-1], fill="#2a3050" if (r+c) % 2 else "#252a45", outline="#55608f")
        for k in range(1, 4):                      # เส้นกริดทุก 8px
            d.line([x0+k*8*S, y0, x0+k*8*S, y0+FH*S], fill="#343b63")
            d.line([x0, y0+k*8*S, x0+FW*S, y0+k*8*S], fill="#343b63")
        cx = x0 + FW*S//2
        d.line([cx, y0, cx, y0+FH*S], fill="#4a5380")                   # เส้นกลางตัว
        d.line([x0+2*S, y0+30*S, x0+30*S, y0+30*S], fill="#d9534f", width=2)  # เส้นพื้น (เท้า)
        d.line([x0+2*S, y0+2*S, x0+30*S, y0+2*S], fill="#5cb85c", width=1)     # ขอบบนศีรษะ
        # หุ่นบอกตำแหน่ง
        sx = {"DOWN":0,"UP":0,"LEFT":-1*S,"RIGHT":1*S}[n]
        d.ellipse([cx-6*S+sx, y0+3*S, cx+6*S+sx, y0+15*S], outline="#8fa0ff", width=2)       # หัว
        d.rectangle([cx-5*S+sx, y0+15*S, cx+5*S+sx, y0+25*S], outline="#8fa0ff", width=2)    # ตัว
        off = [-1, 0, 1][c]
        if n in ("DOWN", "UP"):
            d.line([cx-3*S, y0+25*S, cx-3*S, y0+(30+off)*S - (0 if off<=0 else 0)], fill="#8fa0ff", width=3)
            d.line([cx+3*S, y0+25*S, cx+3*S, y0+(30-off)*S], fill="#8fa0ff", width=3)
        else:
            sgn = -1 if n == "LEFT" else 1
            d.line([cx+sx, y0+25*S, cx+sx+off*sgn*3*S, y0+30*S], fill="#8fa0ff", width=3)
            d.line([cx+sx, y0+25*S, cx+sx-off*sgn*3*S, y0+30*S], fill="#8fa0ff", width=3)
        arrow = {"DOWN":"v","UP":"^","LEFT":"<","RIGHT":">"}[n]
        d.text((x0+6, y0+6), f"{n[0]}{c}", font=F(13, True), fill="#fff")
        d.text((x0+FW*S-24, y0+4), arrow, font=F(18, True), fill="#ffd27f")
d.text((10, H-42), "green line = top of head   red line = feet baseline   center line = body axis", font=F(12), fill="#ccc")
d.text((10, H-24), "Walk cycle: 1 -> 0 -> 1 -> 2 -> 1 ...   Frame 1 = idle pose, keep feet together", font=F(12), fill="#ccc")
g.save(os.path.join(here, "template_guide.png"))

# ---- 2) ไฟล์ว่าง 96x128 โปร่งใส (วาดแล้ว export ตัวนี้) ----
Image.new("RGBA", (96, 128), (0,0,0,0)).save(os.path.join(here, "template_blank_96x128.png"))

# ---- 3) กริดซ้อนบนงานวาด (4x = 384x512) โปร่งใส มีเฉพาะเส้น ----
o = Image.new("RGBA", (384, 512), (0,0,0,0)); od = ImageDraw.Draw(o); s = 4
for r in range(4):
    for c in range(3):
        x0, y0 = c*FW*s, r*FH*s
        od.rectangle([x0, y0, x0+FW*s-1, y0+FH*s-1], outline=(255,80,80,200))
        od.line([x0+FW*s//2, y0, x0+FW*s//2, y0+FH*s], fill=(80,160,255,140))
        od.line([x0, y0+30*s, x0+FW*s, y0+30*s], fill=(255,60,60,170))
        od.line([x0, y0+2*s, x0+FW*s, y0+2*s], fill=(60,200,90,150))
o.save(os.path.join(here, "template_grid_overlay_4x.png"))
