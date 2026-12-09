"""8-Sekunden-Reel für das Raunacht-Angebot (E-Book + Raunacht-Paket).

    python3 content/kampagnen/raunacht-angebot/make_video.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from assistant.design import draw_motif, fit_text, font, hex_rgb, ornament, wrap  # noqa: E402

HERE = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
GOLD, CREAM, DARK = "#e8c77a", "#fbf3e2", "#0d1612"

# Hintergrund: eigenes Winterbild, groß skaliert, weich gezeichnet, abgedunkelt
src = Image.open(HERE / "hintergrund.png").convert("RGB")
scale = max(W / src.width, H / src.height) * 1.12
bg_big = src.resize((int(src.width * scale), int(src.height * scale)), Image.LANCZOS)
bg_big = bg_big.filter(ImageFilter.GaussianBlur(26))
bg_big = ImageEnhance.Color(ImageEnhance.Brightness(bg_big).enhance(0.75)).enhance(1.25)
# Tannengrüner Verlauf darüber: oben/unten dunkler, Mitte lässt warmes Licht durch
grad = Image.new("L", (1, bg_big.height))
for y in range(bg_big.height):
    t = abs(y / bg_big.height - 0.5) * 2
    grad.putpixel((0, y), int(95 + 100 * t))
veil = Image.new("RGB", bg_big.size, (14, 30, 22))
bg_big = Image.composite(veil, bg_big, grad.resize(bg_big.size))


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def background(t):
    z = 1 + 0.06 * (t / 8)                  # langsamer Zoom
    bw, bh = int(W * z * 1.0), int(H * z * 1.0)
    cx, cy = bg_big.width / 2, bg_big.height / 2 - 40 * (t / 8)
    box = (int(cx - W / 2 / z * 1.0 * z), int(cy - H / 2), int(cx + W / 2), int(cy + H / 2))
    crop = bg_big.crop((int(cx - bw / 2), int(cy - bh / 2), int(cx + bw / 2), int(cy + bh / 2))).resize((W, H))
    return crop.convert("RGBA")


def layer():
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return l, ImageDraw.Draw(l)


def text_c(d, text, f, y, fill, alpha=1.0, max_w=W - 160, lh=1.12):
    r, g, b = hex_rgb(fill)
    lines = wrap(text, f, max_w)
    for line in lines:
        d.text(((W - f.getlength(line)) / 2, y), line, font=f, fill=(r, g, b, int(255 * alpha)))
        y += int(f.size * lh)
    return y


def panel(d, top, bottom, alpha):
    d.rounded_rectangle((70, top, W - 70, bottom), 40, fill=(13, 22, 18, int(170 * alpha)),
                        outline=(*hex_rgb(GOLD), int(200 * alpha)), width=3)


def scene_hook(img, t):
    a = ease(t / 0.5)
    draw_motif(img, "moon", W / 2, 560, int(300 + 30 * a), GOLD, DARK)
    l, d = layer()
    f = font("serif", 112, "Bold")
    y = text_c(d, "Die Raunächte stehen vor der Tür", f, 800 - int(30 * a), CREAM, a, W - 140, 1.02)
    ornament(d, W // 2, y + 40, 360, GOLD)
    text_c(d, "Zeit zum Wünschen, Loslassen und Reflektieren", font("sans", 44, "Medium"), y + 90, CREAM,
           ease((t - 0.4) / 0.5), W - 200, 1.3)
    img.alpha_composite(l)


def scene_ebook(img, t):
    a = ease(t / 0.4)
    l, d = layer()
    panel(d, 560, 1360, a)
    text_c(d, "E-BOOK", font("sans", 40, "Bold"), 620, GOLD, a)
    y = text_c(d, "Yule & die Raunächte", font("serif", 118, "Bold"), 690, CREAM, a, W - 200, 1.0)
    text_c(d, "Traditionen · Wilde Jagd · 13-Wünsche-Ritual · Journal für 13 Nächte",
           font("sans", 40, "Medium"), y + 30, CREAM, ease((t - 0.2) / 0.4), W - 240, 1.35)
    b = ease((t - 0.35) / 0.4)
    text_c(d, "14,90 €", font("serif", 150, "Bold"), 1130, GOLD, b)
    text_c(d, "Sofort-Download", font("sans", 36, "SemiBold"), 1300, CREAM, b)
    img.alpha_composite(l)


def scene_paket(img, t):
    a = ease(t / 0.4)
    l, d = layer()
    panel(d, 470, 1450, a)
    text_c(d, "DAS RAUNACHT-PAKET", font("sans", 40, "Bold"), 530, GOLD, a)
    text_c(d, "26 persönliche Legungen", font("serif", 104, "Bold"), 600, CREAM, a, W - 200, 1.0)
    text_c(d, "Ich begleite dich durch alle 13 Nächte – mit E-Book, Tagesenergie und deinem Monat",
           font("sans", 40, "Medium"), 860, CREAM, ease((t - 0.2) / 0.4), W - 240, 1.35)
    b = ease((t - 0.45) / 0.4)
    # alter Preis durchgestrichen, Frühbucherpreis groß
    f_old = font("sans", 64, "SemiBold")
    old = "statt 111 €"
    ow = f_old.getlength(old)
    sw = f_old.getlength("statt ")
    r, g, bb = hex_rgb(CREAM)
    d.text(((W - ow) / 2, 1060), old, font=f_old, fill=(r, g, bb, int(220 * b)))
    top, bot = f_old.getbbox("111")[1], f_old.getbbox("111")[3]
    ym = 1060 + (top + bot) / 2
    d.line(((W - ow) / 2 + sw - 8, ym, (W + ow) / 2 + 8, ym), fill=(*hex_rgb(GOLD), int(255 * b)), width=6)
    text_c(d, "99 €", font("serif", 170, "Bold"), 1150, GOLD, b)
    text_c(d, "Frühbucherpreis bis 15.12.", font("sans", 40, "SemiBold"), 1360, CREAM, b)
    img.alpha_composite(l)


def scene_cta(img, t):
    a = ease(t / 0.4)
    draw_motif(img, "candle", W / 2, 600, 340, GOLD, DARK)
    l, d = layer()
    y = text_c(d, "Die Plätze sind begrenzt", font("serif", 110, "Bold"), 820, CREAM, a, W - 160, 1.02)
    y = text_c(d, "Buchung bis 22. Dezember", font("sans", 48, "SemiBold"), y + 45, CREAM, a)
    b = ease((t - 0.3) / 0.4)
    fb = font("sans", 46, "Bold")
    s = "LINK IN BIO"
    bw = fb.getlength(s) + 120
    yb = y + 50
    d.rounded_rectangle(((W - bw) / 2, yb, (W + bw) / 2, yb + 100), 50, fill=(*hex_rgb(GOLD), int(255 * b)))
    d.text(((W - fb.getlength(s)) / 2, yb + 24), s, font=fb, fill=(*hex_rgb(DARK), int(255 * b)))
    img.alpha_composite(l)


SCENES = [(1.9, scene_hook), (2.0, scene_ebook), (2.4, scene_paket), (1.7, scene_cta)]   # = 8,0 s


def main():
    out = HERE / "raunacht-angebot-8s.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    clock = 0.0
    for dur, fn in SCENES:
        n = int(round(dur * FPS))
        for k in range(n):
            t = k / FPS
            img = background(clock + t)
            fn(img, t)
            fade = min(1.0, t / 0.2, (dur - t) / 0.2) if fn is not SCENES[-1][1] else min(1.0, t / 0.2)
            if fade < 1:
                img = Image.blend(background(clock + t), img, max(0.0, fade))
            p.stdin.write(img.convert("RGB").tobytes())
        clock += dur
    p.stdin.close()
    p.wait()
    print(out)


if __name__ == "__main__":
    main()
