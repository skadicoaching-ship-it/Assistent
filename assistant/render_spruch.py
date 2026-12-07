"""Spruch-Bilder im TikTok-Foto-Stil (1080x1920): knalliger Hintergrund, riesige Schrift.

Ein Wort in *Sternchen* wird in der Akzentfarbe hervorgehoben.
"""
from __future__ import annotations

import random
import zlib
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .design import FONTS, config, hex_rgb

W, H = 1080, 1920

# Farbwelten: Hintergrund oben, unten, Schrift, Hervorhebung
PALETTEN = {
    "pink":    ("#ff1aa8", "#e0007f", "#0b0b0b", "#ffffff"),
    "orange":  ("#ff6a00", "#ff3d00", "#0b0b0b", "#fff3c4"),
    "lime":    ("#c6ff00", "#8eea00", "#0b0b0b", "#ff1aa8"),
    "kobalt":  ("#2b3cff", "#1020c8", "#ffffff", "#ffe600"),
    "rot":     ("#ff1f3d", "#c4001d", "#0b0b0b", "#ffffff"),
    "gelb":    ("#ffe600", "#ffc400", "#0b0b0b", "#ff1f3d"),
    "violett": ("#8a2be2", "#5b0fb3", "#ffffff", "#c6ff00"),
    "schwarz": ("#111111", "#000000", "#ffffff", "#ff1aa8"),
    "tuerkis": ("#00e5d0", "#00b3a4", "#0b0b0b", "#ffffff"),
}


@lru_cache(maxsize=64)
def _font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / "Anton-Regular.ttf"), size)


def _sans(size: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / "Montserrat.ttf"), size)
    try:
        f.set_variation_by_name("Bold")
    except Exception:
        pass
    return f


def _tokens(text: str) -> list[tuple[str, bool]]:
    out = []
    for word in text.split():
        hl = word.startswith("*") or word.endswith("*") or word.strip(".,!?").endswith("*")
        out.append((word.replace("*", ""), hl))
    return out


def _layout(tokens, max_w, max_h):
    for size in range(300, 60, -4):
        f = _font(size)
        space = f.getlength(" ")
        lines, cur, cur_w = [], [], 0.0
        for word, hl in tokens:
            if word == "/":            # erzwungener Zeilenumbruch
                lines.append(cur); cur, cur_w = [], 0.0
                continue
            w = f.getlength(word)
            if cur and cur_w + space + w > max_w:
                lines.append(cur); cur, cur_w = [], 0.0
            cur.append((word, hl, w)); cur_w += (space if len(cur) > 1 else 0) + w
        if cur:
            lines.append(cur)
        lh = int(size * 1.02)
        if len(lines) * lh <= max_h and all(sum(x[2] for x in l) + space * (len(l) - 1) <= max_w for l in lines):
            return f, lines, lh, space
    return f, lines, lh, space


def render_spruch(item: dict, out: Path) -> Path:
    top, bottom, ink, accent = PALETTEN[item.get("palette", "pink")]
    seed = zlib.crc32(item["id"].encode())
    # Verlauf + weiches Leuchten
    a, b = hex_rgb(top), hex_rgb(bottom)
    col = Image.new("RGB", (1, H))
    for y in range(H):
        t = y / (H - 1)
        col.putpixel((0, y), tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    img = col.resize((W, H))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((-200, 300, W + 200, 1500), fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    img = Image.composite(Image.new("RGB", (W, H), tuple(min(255, c + 40) for c in a)), img, glow)
    # feines Korn
    rnd = random.Random(seed)
    noise = Image.effect_noise((W // 2, H // 2), 22).resize((W, H)).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.05)

    d = ImageDraw.Draw(img)
    tokens = _tokens(item["text"].upper())
    max_w = W - 220                       # rechts liegen in TikTok die Buttons
    max_h = 1050 if item.get("kicker") else 1150
    f, lines, lh, space = _layout(tokens, max_w, max_h)
    top_off, bot_off = f.getbbox("ÄÖÜ")[1], f.getbbox("QÄg,")[3]
    total = (len(lines) - 1) * lh + (bot_off - top_off)
    y = (H - total) // 2 - 40 - top_off
    if item.get("kicker"):
        y = max(y, 430 - top_off)        # Platz für die Zeile oben
    # Schrift mit leichtem Schlagschatten für Tiefe
    shadow = tuple(max(0, c - 70) for c in b) if ink != "#ffffff" else (0, 0, 0)
    for line in lines:
        lw = sum(x[2] for x in line) + space * (len(line) - 1)
        x = (W - lw) / 2
        for word, hl, w in line:
            d.text((x + 6, y + 8), word, font=f, fill=shadow)
            d.text((x, y), word, font=f, fill=accent if hl else ink)
            x += w + space
        y += lh

    # Kleine Zeile oben und Signatur unten
    if item.get("kicker"):
        fk = _sans(30)
        k = item["kicker"].upper()
        d.text(((W - fk.getlength(k)) / 2, 330), k, font=fk, fill=ink)
        d.line(((W - 120) / 2, 385, (W + 120) / 2, 385), fill=ink, width=4)
    sig = config()["brand"].get("signatur") or config()["brand"].get("name", "")
    fs = _sans(30)
    text_bottom = y - lh + bot_off
    d.text(((W - fs.getlength(sig)) / 2, min(text_bottom + 45, H - 400)), sig, font=fs, fill=ink)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    return out
