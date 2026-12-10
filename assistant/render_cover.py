"""Titelbilder (1080x1920) für gefilmte Serien, z. B. „12 Zeichen vor den Raunächten“.

Felder: kicker, title (groß), glyph (Unicode-Symbol), subline, footer, theme
"""
from __future__ import annotations

import zlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .design import config, draw_stars, font, gradient, hex_rgb, ornament, stars, theme
from .render_spruch import _font as anton

W, H = 1080, 1920
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def _center(d, text, f, y, fill):
    d.text(((W - f.getlength(text)) / 2, y), text, font=f, fill=fill)


def render_cover(item: dict, out: Path) -> Path:
    th = theme(item.get("theme", "tanne"))
    acc, txt, bg0 = th["accent"], th["text"], th["bg"][0]
    img = gradient((W, H), *th["bg"]).convert("RGBA")
    draw_stars(img, stars((W, H), zlib.crc32(item["id"].encode()), 160), acc, 3)
    # goldener Leuchtkreis mit Sternzeichen-Symbol
    cx, cy, r = W / 2, 640, 230
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((cx - r * 1.3, cy - r * 1.3, cx + r * 1.3, cy + r * 1.3), fill=(*hex_rgb(acc), 70))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(80)))
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=acc, width=6)
    d.ellipse((cx - r + 22, cy - r + 22, cx + r - 22, cy + r - 22), outline=(*hex_rgb(acc), 120), width=2)
    g = ImageFont.truetype(DEJAVU, 250)
    glyph = item.get("glyph", "")
    if glyph:
        bb = g.getbbox(glyph)
        d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), glyph, font=g, fill=acc)

    if item.get("kicker"):
        _center(d, item["kicker"].upper(), font("sans", 38, "Bold"), 300, acc)
    # Titel in Anton, so groß wie möglich
    title = item.get("cover_title", item["title"]).upper()
    size = 230
    while anton(size).getlength(title) > W - 140 and size > 80:
        size -= 6
    ft = anton(size)
    top = ft.getbbox(title)[1]
    y = 940 - top
    _center(d, title, ft, y, txt)
    y = 940 + (ft.getbbox(title)[3] - top) + 40
    ornament(d, W // 2, y + 10, 420, acc)
    if item.get("subline"):
        fs = font("serif", 64, "SemiBold")
        _center(d, item["subline"], fs, y + 50, txt)
        y += 50 + 80
    if item.get("footer"):
        ff = font("sans", 38, "Medium")
        for line in item["footer"].split("\n"):
            _center(d, line, ff, y + 40, txt)
            y += 54
    sig = config()["brand"].get("signatur", "")
    _center(d, sig, font("serif", 40, "SemiBold"), max(H - 400, y + 70), acc)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, "PNG", optimize=True)
    return out
