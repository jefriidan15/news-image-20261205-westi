"""Draw the 5 December 2026 world-news front page (westi entry).

Pure PIL drawing, deterministic: no randomness, no timestamps, no network.
Run: python3 gen_image.py  ->  writes entry.png (1024x1024) next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (246, 241, 229)
INK = (20, 20, 24)
NAVY = (20, 33, 61)
GOLD = (198, 156, 66)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
GREY = (90, 90, 96)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def starburst(draw, cx, cy, r1, r2, n, color):
    import math

    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=color)


def flame(draw, x, y, s, color):
    # teardrop flame: outer white body, inner yellow core
    cx, cy = x + s / 2, y + s / 2
    outer = [
        (cx - s * 0.34, cy + s * 0.42),
        (cx - s * 0.40, cy + s * 0.10),
        (cx - s * 0.18, cy - s * 0.22),
        (cx, cy - s * 0.46),
        (cx + s * 0.16, cy - s * 0.14),
        (cx + s * 0.38, cy + s * 0.08),
        (cx + s * 0.34, cy + s * 0.42),
    ]
    draw.polygon(outer, fill=color)
    inner = [
        (cx - s * 0.16, cy + s * 0.34),
        (cx - s * 0.20, cy + s * 0.10),
        (cx - s * 0.06, cy - s * 0.10),
        (cx, cy - s * 0.24),
        (cx + s * 0.10, cy - s * 0.02),
        (cx + s * 0.18, cy + s * 0.12),
        (cx + s * 0.16, cy + s * 0.34),
    ]
    draw.polygon(inner, fill=(255, 214, 120))


def draw_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer border
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=4)

    # ---- masthead ----
    d.rectangle([10, 10, W - 11, 132], fill=NAVY)
    f_mast = font("DejaVuSerif-Bold.ttf", 82)
    d.text((W // 2, 50), "THE WORLD", font=f_mast, fill=WHITE, anchor="mm")
    d.rectangle([60, 92, W - 61, 95], fill=GOLD)
    f_date = font("DejaVuSans-Bold.ttf", 30)
    d.text((W // 2, 114), "SATURDAY  •  5 DECEMBER 2026", font=f_date, fill=GOLD, anchor="mm")

    # ---- lead story: Kyiv ----
    lx, ly, lw, lh = 24, 142, 976, 318
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=WHITE, outline=INK, width=3)
    # drawn scene on the right half: night sky, buildings, explosion
    sx, sy, sw, sh = lx + 560, ly + 12, 404, lh - 24
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(28, 30, 48))
    for bx, bw, bh in [(0, 70, 150), (80, 90, 210), (180, 70, 170), (260, 90, 230), (350, 54, 140)]:
        d.rectangle([sx + bx, sy + sh - bh, sx + bx + bw, sy + sh], fill=(12, 12, 22))
    for wx in range(8, sw - 12, 26):
        for wy in range(14, sh - 120, 30):
            if (wx * 7 + wy * 3) % 5 < 2:
                d.rectangle([sx + wx, sy + wy, sx + wx + 8, sy + wy + 10], fill=(255, 214, 120))
    starburst(d, sx + sw // 2, sy + 92, 66, 30, 10, (255, 176, 32))
    starburst(d, sx + sw // 2, sy + 92, 40, 18, 10, (255, 232, 150))
    d.ellipse([sx + 40, sy + 150, sx + 130, sy + 210], fill=(120, 120, 130))
    d.ellipse([sx + 240, sy + 170, sx + 330, sy + 225], fill=(100, 100, 112))
    f_kicker = font("DejaVuSans-Bold.ttf", 26)
    d.text((lx + 24, ly + 26), "WAR IN EUROPE", font=f_kicker, fill=RED)
    f_head = font("DejaVuSans-Bold.ttf", 47)
    head = wrap(d, "KYIV HIT BY DEADLY RUSSIAN AIRSTRIKES", f_head, 520)
    y = ly + 62
    for line in head:
        d.text((lx + 24, y), line, font=f_head, fill=INK)
        y += 54
    f_body = font("DejaVuSans.ttf", 27)
    body = wrap(d, "25 killed overnight; German embassy damaged in the capital.", f_body, 520)
    for line in body:
        d.text((lx + 24, y + 4), line, font=f_body, fill=GREY)
        y += 34

    # ---- six story tiles ----
    tiles = [
        ((178, 34, 34), "SAROV", "Sarov nuclear-centre fire kills 5", "flame"),
        ((34, 120, 60), "INDIA", "Central bank holds repo rate at 6%", "chart"),
        ((160, 30, 40), "CHINA", "Kim Jong Un visits China", "flag"),
        ((24, 90, 160), "AFRICA", "UN seeks $2.8B for Horn of Africa", "globe"),
        ((180, 130, 20), "MARKETS", "Bitcoin falls below $50,000", "coin"),
        ((16, 120, 110), "WILDLIFE", "Four cheetah cubs born at Kuno, India", "paw"),
    ]
    tx, ty = 24, 474
    tw, th, gap = 483, 146, 10
    f_tag = font("DejaVuSans-Bold.ttf", 24)
    f_th = font("DejaVuSans-Bold.ttf", 30)
    for i, (color, tag, headline, kind) in enumerate(tiles):
        x = tx + (i % 2) * (tw + gap)
        y = ty + (i // 2) * (th + gap)
        d.rectangle([x, y, x + tw, y + th], fill=WHITE, outline=INK, width=2)
        d.rectangle([x, y, x + 118, y + th], fill=color)
        # pictogram in the color block
        cx, cy = x + 59, y + th // 2
        if kind == "flame":
            flame(d, cx - 26, cy - 34, 52, WHITE)
        elif kind == "chart":
            # three equal bars: the rate is held steady
            for i, bx in enumerate([cx - 36, cx - 12, cx + 12]):
                d.rectangle([bx, cy - 22, bx + 20, cy + 26], fill=WHITE)
        elif kind == "flag":
            d.rectangle([cx - 34, cy - 26, cx + 34, cy + 26], outline=WHITE, width=4)
            d.line([cx - 34, cy, cx + 34, cy], fill=WHITE, width=4)
            d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=WHITE)
        elif kind == "globe":
            d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], outline=WHITE, width=5)
            d.ellipse([cx - 14, cy - 32, cx + 14, cy + 32], outline=WHITE, width=3)
            d.line([cx - 32, cy, cx + 32, cy], fill=WHITE, width=3)
        elif kind == "coin":
            d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], outline=WHITE, width=5)
            d.text((cx, cy - 2), "B", font=font("DejaVuSans-Bold.ttf", 44), fill=WHITE, anchor="mm")
        elif kind == "paw":
            d.ellipse([cx - 16, cy + 2, cx + 16, cy + 30], fill=WHITE)
            for ox, oy in [(-30, -14), (-11, -26), (11, -26), (30, -14)]:
                d.ellipse([cx + ox - 8, cy + oy - 8, cx + ox + 8, cy + oy + 8], fill=WHITE)
        d.text((x + 134, y + 16), tag, font=f_tag, fill=color)
        lines = wrap(d, headline, f_th, tw - 150)
        yy = y + 52
        for line in lines[:2]:
            d.text((x + 134, yy), line, font=f_th, fill=INK)
            yy += 36

    # ---- footer ticker ----
    fy = 962
    d.rectangle([10, fy, W - 11, 1014], fill=NAVY)
    f_foot = font("DejaVuSans.ttf", 23)
    d.text(
        (W // 2, 988),
        "ALSO: Estonia closes Russia border  •  Duterte faces ICC trial  •  Italy general strike",
        font=f_foot,
        fill=WHITE,
        anchor="mm",
    )

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    draw_image()
