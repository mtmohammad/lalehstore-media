"""lalehstore STUDIO renderer: the light story look + cinematic motion (flat animated products).

Same JSON spec as cinema.py / collage.py (hook / steps / outro / music / seed / format).

Look (same as the daily story, story.py): light background with soft pink/blue glows, the
lalehstore lockup, brand-gradient pills, white rounded cards, Vazirmatn type.
Motion (kept from cinema.py): word-by-word kinetic typography (right to left), eased entrances,
slow camera push with parallax, and a full-screen torn-paper wipe between scenes (the sheets are
now white / brand gradient / soft pink / soft blue with the logo).
Products: the store's own photo, cut out, on a spotlight with a soft shadow; it slides and scales
in, then floats and slowly pushes in (flat 2D, no 3D — Mohammad's choice, 2026-10-31).

Text-only content (tech news / education, no product photo): leave out hook "images" and step
"products" and give "big" (+ optional "big_sub") instead — a huge gradient key word/number on a
white card, e.g. {"title": "...", "big": "Wi-Fi 7", "big_sub": "...", "notes": [...]}.

MODERN look (Mohammad 2026-12-03, goals: views / comments / saves / sales) — add "look": "modern":
  progress bar on top, zoom-punch on every cut, and these optional spec keys:
  hook.badge  "۱۵ ثانیه"                         tilted dark sticker on the hook
  step.stat   {"v": "93dB", "k": "حساسیت"}       huge count-up number card (then only 1 note shows)
  rule        {"title": "قانون انتخاب", "lines": [["بدون آمپ", "حساسیت بالاتر"], ["با آمپ", "RMS بالاتر"]],
               "save": "ذخیره کن تا موقع خرید یادت بمونه"}   save-trigger frame before the outro
  outro.comment "کامنت کن: ۱ یا ۲؟"              pulsing comment-prompt pill
  Never use arrow glyphs (← →): the font has none. Sample: posts/sample-modern/spec.json

Usage:
  python3 -I studio.py spec.json out.mp4 [--preview DIR]
  python3 -I studio.py spec.json x.mp4 --slides DIR     # carousel stills (slide_01.jpg ...), use "format": "post"
"""
import json
import math
import os
import random
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import collage as cl  # noqa: E402
import make_post as mp  # noqa: E402
from collage import paper_texture, torn_mask  # noqa: E402
from make_wa import BLUE, PINK  # noqa: E402

mp.FONT_DIR = str(HERE / "fonts")
mp.LATIN_FONT = str(HERE / "fonts" / "quicksand-latin-700-normal.woff")

FPS = 30
W, H = 1080, 1920
WIPE = 0.36
BG = (246, 247, 251)
INK = (28, 30, 42)
MUTED = (110, 114, 132)
WHITE = (255, 255, 255)
SOFT_PINK = (253, 226, 235)
SOFT_BLUE = (222, 236, 255)
PHONE, SITE = "021-33917554", "lalehstore.com"
SS = 2


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def pr(t, a, d):
    return clamp((t - a) / d) if d > 0 else (1.0 if t >= a else 0.0)


def out_expo(x):
    x = clamp(x)
    return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)


def in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def out_back(x, s=1.6):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1


def spring(x, k=7.0, z=0.42):
    """Damped spring 0→1 (overshoots a little, settles)."""
    x = max(0.0, x)
    return 1 - math.exp(-z * k * x) * math.cos(k * math.sqrt(1 - z * z) * x)


def is_fa(s):
    return any("؀" <= ch <= "ۿ" for ch in s)


def with_alpha(im, a):
    if a >= 0.999:
        return im
    im = im.copy()
    im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    return im


def blur_rgba(im, r):
    return im.convert("RGBa").filter(ImageFilter.GaussianBlur(r)).convert("RGBA")


# ------------------------------------------------------------------ type
def word_img(word, px, color, weight="Black"):
    f = mp.font(weight, px * SS)
    hh = int(px * 2.4 * SS)
    ww = int(len(word) * px * SS * 1.2 + 4 * px * SS)
    layer = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((ww // 2, int(px * 1.6 * SS)), word, font=f, fill=(0, 0, 0, 255),
                               anchor="ms", direction="rtl" if is_fa(word) else "ltr")
    bb = layer.getchannel("A").getbbox()
    layer = layer.crop((bb[0], 0, bb[2], hh))
    layer = layer.resize((max(1, layer.width // SS), hh // SS), Image.LANCZOS)
    return layer.getchannel("A")


def chunks(text):
    out = []
    for tok in text.split():
        if out and not is_fa(tok) and not is_fa(out[-1]):
            out[-1] += " " + tok
        else:
            out.append(tok)
    return out


class KText:
    """Kinetic line(s): words rise and settle one by one, right to left. color = rgb or "grad"."""

    def __init__(self, text, px, color=INK, weight="Black", max_w=None, lines=2):
        max_w = max_w or W - 120
        parts = chunks(text)
        while True:
            masks = [word_img(p, px, color, weight) for p in parts]
            gap = int(px * 0.28)
            rows, cur, cw = [], [], 0
            for m in masks:
                if cur and cw + gap + m.width > max_w:
                    rows.append(cur)
                    cur, cw = [], 0
                cw += (gap if cur else 0) + m.width
                cur.append(m)
            rows.append(cur)
            if (len(rows) <= lines and all(m.width <= max_w for m in masks)) or px <= 26:
                break
            px = int(px * 0.92)
        top = min(m.getbbox()[1] for m in masks)
        bot = max(m.getbbox()[3] for m in masks)
        lh = bot - top
        lead = int(lh * 0.22)
        widths = [sum(m.width for m in r) + gap * (len(r) - 1) for r in rows]
        self.w = max(widths)
        self.h = lh * len(rows) + lead * (len(rows) - 1)
        if color == "grad":
            fill = mp.brand_gradient(self.w, self.h)
        else:
            fill = Image.new("RGBA", (self.w, self.h), tuple(color) + (255,))
        self.words = []
        y = 0
        for r, rw in zip(rows, widths):
            x = self.w - (self.w - rw) // 2      # centred block, RTL fill
            for m in r:
                x -= m.width
                a = Image.new("L", (self.w, self.h), 0)
                a.paste(m.crop((0, top, m.width, bot)), (x, y))
                bb = (x, y, x + m.width, y + lh)
                piece = fill.crop(bb)
                piece.putalpha(a.crop(bb))
                self.words.append((piece, x, y))
                x -= gap
            y += lh + lead
        self.full = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        for p, x, y in self.words:
            self.full.alpha_composite(p, (x, y))

    def frame(self, t):
        if t <= 0:
            return None
        if t > 0.06 * len(self.words) + 0.6:
            return self.full
        pad = 60
        out = Image.new("RGBA", (self.w, self.h + pad), (0, 0, 0, 0))
        for i, (p, x, y) in enumerate(self.words):
            q = pr(t, i * 0.06, 0.5)
            if q <= 0:
                continue
            dy = (1 - out_back(q, 1.8)) * 46
            out.alpha_composite(with_alpha(p, clamp(q * 2.5)), (x, int(y + dy)))
        return out.crop((0, 0, self.w, self.h + pad))


# ------------------------------------------------------------------ brand parts
def g_pill(text, px=34, padx=36, pady=16):
    t = mp.text_img(text, "Black", px, WHITE)
    w, h = t.width + 2 * padx, t.height + 2 * pady
    g = mp.brand_gradient(w, h)
    g.putalpha(mp.rounded(w, h, h // 2, (255, 255, 255, 255)).getchannel("A"))
    g.alpha_composite(t, (padx, pady))
    return soft_shadow(g, 14, 45, (0, 8))


def w_pill(text, px=34, fg=INK, padx=36, pady=16, weight="Bold", rtl=True):
    t = mp.text_img(text, weight, px, fg, rtl=rtl)
    w, h = t.width + 2 * padx, t.height + 2 * pady
    p = mp.rounded(w, h, h // 2, WHITE + (255,))
    p.alpha_composite(t, (padx, pady))
    return soft_shadow(p, 14, 32, (0, 8))


def soft_shadow(im, blur=16, opacity=40, off=(0, 10)):
    s, pad = mp.shadow(im, blur=blur, opacity=opacity, offset=off)
    s.alpha_composite(im, (pad, pad))
    return s


def note_card(text, w_max):
    """White rounded card, gradient check dot on the right (RTL)."""
    t = mp.text_img(text, "Bold", 38, INK, rtl=is_fa(text))
    if t.width > w_max - 150:
        t = mp.fit(t, w_max - 150, t.height)
    h = max(92, t.height + 46)
    w = t.width + 150
    c = mp.rounded(w, h, 26, WHITE + (255,))
    d = 46
    dot = mp.brand_gradient(d, d)
    m = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    dot.putalpha(m.resize((d, d), Image.LANCZOS))
    ck = Image.new("RGBA", (d * 4, d * 4), (0, 0, 0, 0))
    ImageDraw.Draw(ck).line([(d * 1.1, d * 2.1), (d * 1.75, d * 2.75), (d * 2.95, d * 1.35)],
                            fill=(255, 255, 255, 255), width=int(d * 0.42), joint="curve")
    dot.alpha_composite(ck.resize((d, d), Image.LANCZOS))
    c.alpha_composite(dot, (w - 30 - d, (h - d) // 2))
    c.alpha_composite(t, (w - 30 - d - 22 - t.width, (h - t.height) // 2))
    return soft_shadow(c, 18, 34, (0, 10))


def big_card(text, sub=None, w_max=900, px=150):
    """Text-only visual for news / education (no product): white rounded card with a huge
    gradient key word or number (e.g. «Wi-Fi 7», «IP66», «۳ ثانیه») and an optional muted line."""
    rtl = is_fa(text)
    t = mp.gradient_text(text, "Black", px, rtl=rtl)
    while t.width > w_max - 120 and px > 60:
        px = int(px * 0.9)
        t = mp.gradient_text(text, "Black", px, rtl=rtl)
    st = mp.text_img(sub, "Bold", 40, MUTED, rtl=is_fa(sub)) if sub else None
    if st is not None and st.width > w_max - 120:
        st = mp.fit(st, w_max - 120, st.height)
    w = max(t.width, st.width if st else 0) + 120
    h = t.height + (st.height + 30 if st else 0) + 110
    c = mp.rounded(w, h, 48, WHITE + (255,))
    c.alpha_composite(t, ((w - t.width) // 2, 55))
    if st is not None:
        c.alpha_composite(st, ((w - st.width) // 2, 55 + t.height + 30))
    return soft_shadow(c, 26, 40, (0, 14))


def big_el(text, sub, x, y, t_in, w_max=900):
    card = big_card(text, sub, w_max)

    def src(lt):
        f = 1 + 0.012 * math.sin(lt * 1.6)
        if abs(f - 1) < 0.002:
            return card
        return card.resize((int(card.width * f), int(card.height * f)), Image.BICUBIC)
    return El(src, x, y, t_in, enter="pop", dur=0.6, depth=1.15)


NUM_RE = __import__("re").compile(r"^(\D*?)(\d+(?:\.\d+)?)(.*)$")


def stat_card(v, k, w_max):
    """MODERN: huge gradient key number + muted label on a white card (no shadow pad returned)."""
    t = mp.gradient_text(v, "Black", 150, rtl=False)
    px = 150
    while t.width > w_max - 140 and px > 60:
        px = int(px * 0.9)
        t = mp.gradient_text(v, "Black", px, rtl=False)
    st = mp.text_img(k, "Bold", 42, MUTED, rtl=is_fa(k))
    w = max(t.width, st.width) + 140
    h = t.height + st.height + 26 + 70
    c = mp.rounded(w, h, 44, WHITE + (255,))
    c.alpha_composite(t, ((w - t.width) // 2, 34))
    c.alpha_composite(st, ((w - st.width) // 2, 34 + t.height + 26))
    return c


def stat_el(v, k, x, y, t_in, w_max):
    """Count-up number (e.g. 0 -> 93dB in 0.8 s), then a gentle pulse."""
    m = NUM_RE.match(v)
    final = stat_card(v, k, w_max)
    fw, fh = final.size
    cache = {}

    def src(lt):
        q = out_expo(pr(lt, 0, 0.9))
        if m and q < 0.999:
            num = float(m.group(2)) * q
            dec = len(m.group(2).split(".")[1]) if "." in m.group(2) else 0
            txt = f"{m.group(1)}{num:.{dec}f}{m.group(3)}"
            im = cache.get(txt)
            if im is None:
                im = stat_card(txt, k, w_max)
                cache[txt] = im
            box = Image.new("RGBA", (max(fw, im.width), fh), (0, 0, 0, 0))
            box.alpha_composite(im, ((box.width - im.width) // 2, 0))
            return soft_shadow(box, 20, 38, (0, 12))
        f = 1 + 0.02 * math.sin(max(0, lt - 0.9) * 4)
        im = soft_shadow(final, 20, 38, (0, 12))
        return im if abs(f - 1) < 0.003 else im.resize((int(im.width * f), int(im.height * f)), Image.BICUBIC)
    return El(src, x, y, t_in, enter="pop", dur=0.5, depth=1.1), fh


def rule_card(line, w_max):
    """Rule line: ["بدون آمپ", "حساسیت بالاتر"] -> dark condition pill (right) + big gradient result
    (left) on one white card; a plain string -> big gradient text. Never use arrow glyphs."""
    if isinstance(line, str):
        t = mp.gradient_text(line, "Black", 76, rtl=is_fa(line))
        if t.width > w_max - 100:
            t = mp.fit(t, w_max - 100, t.height)
        w, h = t.width + 100, t.height + 80
        c = mp.rounded(w, h, 40, WHITE + (255,))
        c.alpha_composite(t, ((w - t.width) // 2, 40))
        return soft_shadow(c, 20, 36, (0, 10))
    a, b = line[0], line[1]
    ta = mp.text_img(a, "Black", 46, WHITE, rtl=is_fa(a))
    pa = mp.rounded(ta.width + 70, ta.height + 40, (ta.height + 40) // 2, INK + (255,))
    pa.alpha_composite(ta, (35, 20))
    tb = mp.gradient_text(b, "Black", 74, rtl=is_fa(b))
    gap = 36
    if pa.width + gap + tb.width > w_max - 90:
        tb = mp.fit(tb, w_max - 90 - pa.width - gap, tb.height)
    w = pa.width + gap + tb.width + 90
    h = max(pa.height, tb.height) + 80
    c = mp.rounded(w, h, 40, WHITE + (255,))
    c.alpha_composite(pa, (w - 45 - pa.width, (h - pa.height) // 2))
    c.alpha_composite(tb, (45, (h - tb.height) // 2))
    return soft_shadow(c, 20, 36, (0, 10))


def pulse_pill(img, t_start=1.0, amp=0.05, speed=6):
    def src(lt):
        if lt < t_start:
            return img
        f = 1 + amp * max(0, math.sin((lt - t_start) * speed))
        return img.resize((int(img.width * f), int(img.height * f)), Image.BICUBIC)
    return src


def dark_pill(text, px=40, padx=40, pady=18):
    t = mp.text_img(text, "Black", px, WHITE, rtl=is_fa(text))
    w, h = t.width + 2 * padx, t.height + 2 * pady
    p = mp.rounded(w, h, h // 2, INK + (255,))
    p.alpha_composite(t, (padx, pady))
    return soft_shadow(p, 14, 45, (0, 8))


def spotlight(w, h):
    s = Image.new("RGBA", (w + 300, h + 300), (0, 0, 0, 0))
    ImageDraw.Draw(s).ellipse((150, 150, w + 150, h + 150), fill=(255, 255, 255, 235))
    return blur_rgba(s, 80)


def background():
    bg = Image.new("RGBA", (W, H), BG + (255,))
    big = Image.new("RGBA", (int(W * 1.4), int(H * 1.4)), (0, 0, 0, 0))
    g = ImageDraw.Draw(big)
    g.ellipse((-200, -200, 900, 900), fill=PINK + (60,))
    g.ellipse((int(W * 1.4) - 1000, int(H * 1.4) - 1100, int(W * 1.4) + 150, int(H * 1.4) + 100),
              fill=BLUE + (60,))
    return bg, blur_rgba(big, 220)


# ------------------------------------------------------------------ product (flat, animated)
def cutout(img):
    """Product photo with the background removed (keeps an existing transparent background)."""
    im = img.convert("RGBA")
    if np.asarray(im.getchannel("A")).min() > 250:      # opaque photo → cut the white away
        im = mp.remove_white_bg(im.convert("RGB"))
    return mp.trim(im)


class Product:
    """Flat product photo on a spotlight with a soft contact shadow.
    Enters with a slide + scale (side=1 from the right, -1 from the left), then floats gently
    with a slow push-in, so the image is always moving."""

    def __init__(self, img, box_w, box_h, seed=1, side=1):
        self.im = mp.fit(cutout(img), box_w, box_h)
        self.spot = spotlight(int(box_w * 1.15), int(box_h * 0.95))
        self.phase = random.Random(seed).uniform(0, 6.28)
        self.side = side
        w, h = self.im.size
        sh = Image.new("RGBA", (int(w * 0.9) + 120, 160), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((60, 55, int(w * 0.9) + 60, 105), fill=(30, 30, 60, 85))
        self.shadow = blur_rgba(sh, 18)
        self.cache = {}

    def frame(self, t, scale=1.0):
        if t <= 0:
            return None, 0
        p = out_expo(pr(t, 0, 0.8))
        a = clamp(t / 0.3)
        s = scale * (0.86 + 0.14 * p) * (1 + 0.025 * clamp((t - 0.8) / 4))
        dx = (1 - p) * 320 * self.side
        dy = math.sin(t * 1.6 + self.phase) * 7 * clamp(t - 0.6)
        rot = (1 - p) * 6 * self.side + math.sin(t * 1.1 + self.phase) * 0.6 * clamp(t - 0.6)
        key = (round(s, 3), round(rot, 1))
        im = self.cache.get(key)
        if im is None:
            im = self.im.resize((max(1, int(self.im.width * s)), max(1, int(self.im.height * s))), Image.BICUBIC)
            if abs(rot) > 0.05:
                im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
            if len(self.cache) < 300:
                self.cache[key] = im
        pad = 60
        W_ = max(im.width, self.spot.width) + 2 * pad + 700
        H_ = max(im.height, self.spot.height) + 2 * pad + 60
        out = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
        cx, cy = W_ // 2, H_ // 2
        out.alpha_composite(with_alpha(self.spot, a), (cx - self.spot.width // 2, cy - self.spot.height // 2))
        out.alpha_composite(with_alpha(self.shadow, a), (cx - self.shadow.width // 2 + int(dx * 0.6),
                                                         cy + im.height // 2 - 90))
        out.alpha_composite(with_alpha(im, a), (int(cx - im.width / 2 + dx), int(cy - im.height / 2 + dy)))
        return out, cy + im.height // 2


# ------------------------------------------------------------------ stage
class El:
    """Generic element: src(lt) -> Image|None, placed at (x, y) centre, entrance + parallax."""

    def __init__(self, src, x, y, t_in=0.0, enter="rise", depth=1.0, dur=0.6, anchor="c"):
        self.src, self.x, self.y, self.t_in = src, x, y, t_in
        self.enter, self.depth, self.dur, self.anchor = enter, depth, dur, anchor

    def draw(self, c, t, cam):
        lt = t - self.t_in
        if lt <= 0 and self.enter != "none":
            return
        im = self.src(lt) if callable(self.src) else self.src
        if im is None:
            return
        x, y, a, s = self.x, self.y, 1.0, 1.0
        if self.enter != "none":
            p = out_expo(pr(lt, 0, self.dur))
            a = clamp(lt / (self.dur * 0.4))
            if self.enter == "rise":
                y += (1 - p) * 80
            elif self.enter == "slide_r":
                x += (1 - p) * 260
            elif self.enter == "pop":
                s = 0.7 + 0.3 * out_back(pr(lt, 0, self.dur), 2.0)
        z, px_, py_ = cam
        zz = 1 + (z - 1) * self.depth
        x = W / 2 + (x - W / 2) * zz + px_ * self.depth
        y = H / 2 + (y - H / 2) * zz + py_ * self.depth
        s *= zz
        if abs(s - 1) > 0.003:
            im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)
        im = with_alpha(im, a)
        if self.anchor == "r":          # x = right edge
            c.alpha_composite(im, (int(x - im.width), int(y - im.height / 2)))
        else:
            c.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


class Scene:
    def __init__(self, start, dur, els, pan=(1, 1), lead=0.0, punch=False):
        self.start, self.dur, self.els, self.pan, self.lead = start, dur, els, pan, lead
        self.punch = punch

    def cam(self, lt):
        q = in_out_cubic(pr(lt, 0, self.dur + WIPE))
        z = 1 + 0.04 * q
        if self.punch:                      # MODERN: quick zoom-punch on every cut
            z += 0.07 * (1 - out_expo(pr(lt - self.lead, 0, 0.55)))
        return z, self.pan[0] * 18 * q, self.pan[1] * -12 * q

    def draw(self, c, t):
        lt = t - self.start + self.lead
        cam = self.cam(lt)
        for e in self.els:
            e.draw(c, lt, cam)


def kt(text, px, color=INK, weight="Black", max_w=None, lines=2):
    k = KText(text, px, color, weight, max_w, lines)
    return k.frame


def product_el(path, x, y, box_w, box_h, t_in, seed, side=1, depth=1.2):
    pm = Product(Image.open(path), box_w, box_h, seed=seed, side=side)

    def src(lt):
        im, _ = pm.frame(lt)
        return im
    return El(src, x, y, t_in, enter="none", depth=depth)


def caption_img(text):
    """Product caption under the model: brand in gradient, model in ink (like the story)."""
    parts = text.split()
    k = 0
    while k < len(parts) and is_fa(parts[k]):
        k += 1
    if 0 < k < len(parts):
        b = mp.gradient_text(" ".join(parts[:k]), "Black", 40, rtl=True)
        m = mp.text_img(" ".join(parts[k:]), "Black", 56, INK, rtl=False)
        out = Image.new("RGBA", (max(b.width, m.width), b.height + m.height + 12), (0, 0, 0, 0))
        out.alpha_composite(b, ((out.width - b.width) // 2, 0))
        out.alpha_composite(m, ((out.width - m.width) // 2, b.height + 12))
        return out
    return mp.text_img(text, "Black", 56, INK, rtl=is_fa(text))


# ------------------------------------------------------------------ template
def build(spec, base: Path):
    global W, H
    W, H = (1080, 1920) if spec.get("format", "reel") == "reel" else (1080, 1350)
    cl.W, cl.H = W, H
    reel = H == 1920
    modern = spec.get("look") == "modern"
    STATE["modern"] = modern
    sd = random.Random(spec.get("seed", 7))
    rs = lambda: sd.randint(1, 10_000)  # noqa: E731
    top = 150 if reel else 70
    logo = mp.brand_lockup(58 if reel else 50)
    logo_el = lambda: El(logo, W / 2, top, 0, enter="none", depth=0.5)  # noqa: E731
    pans = [(1, 1), (-1, 1), (1, -1), (-1, -1)]
    scenes, t0 = [], 0.0
    nsteps = len(spec["steps"])

    # ---- hook (readable from frame 0)
    hk = spec["hook"]
    els = [logo_el()]
    y = top + (150 if reel else 110)
    if hk.get("sub"):
        els.append(El(g_pill(hk["sub"], 34 if reel else 30), W / 2, y, 0, enter="none", depth=0.7))
        if modern and hk.get("badge"):     # MODERN: tilted sticker on the hook (e.g. «۱۵ ثانیه»)
            bd = dark_pill(hk["badge"], 34).rotate(-7, expand=True, resample=Image.BICUBIC)
            els.append(El(pulse_pill(bd, 0.6, 0.04, 5), W - 70 - bd.width / 2, y - 95, 0, enter="none", depth=1.2))
        y += 115 if reel else 95
    else:
        y += 20
    l1 = KText(hk["l1"], 104 if reel else 88, max_w=W - 90, lines=1)
    els.append(El(lambda lt, k=l1: k.full, W / 2, y + l1.h / 2, 0, enter="none", depth=0.8))
    y += l1.h + 28
    l2 = KText(hk["l2"], 92 if reel else 76, "grad", max_w=W - 90, lines=1)
    els.append(El((lambda lt, k=l2: k.full) if hk.get("instant_images") else l2.frame, W / 2, y + (l2.h + 60) / 2, 0 if hk.get("instant_images") else 0.15, enter="none", depth=0.8))
    y += l2.h + 40
    ims = hk.get("images", [])[:3]
    n = len(ims)
    if n:
        area_top, area_bot = y + 110, H - (300 if reel else 110)
        cyp = (area_top + area_bot) / 2
        if n == 1:
            spots = [(W / 2, cyp, 820, 640 if reel else 470)]
        elif n == 2:
            spots = ([(W / 2, cyp - 300, 860, 430), (W / 2, cyp + 300, 860, 430)] if reel
                     else [(W * 0.73, cyp, 470, 420), (W * 0.27, cyp, 470, 420)])
        else:
            spots = ([(W / 2, cyp - 330, 640, 330), (W * 0.29, cyp + 230, 440, 330), (W * 0.71, cyp + 230, 440, 330)]
                     if reel else [(W * 0.78, cyp, 320, 330), (W * 0.5, cyp, 320, 330), (W * 0.22, cyp, 320, 330)])
        for i, (p, (sx, sy, bw, bh)) in enumerate(zip(ims, spots)):
            els.append(product_el(base / p, sx, sy, bw, bh, -1.0 if hk.get("instant_images") else 0.25 + i * 0.22, rs(), side=1 if i % 2 == 0 else -1))
    elif hk.get("big"):
        area_top, area_bot = y + 60, H - (300 if reel else 90)
        els.append(big_el(hk["big"], hk.get("big_sub"), W / 2, (area_top + area_bot) / 2, 0.3))
    scenes.append(Scene(t0, 3.4, els, pans[0], punch=False))
    t0 += 3.4

    # ---- steps
    for k, st in enumerate(spec["steps"]):
        els = [logo_el()]
        y = top + (140 if reel else 100)
        els.append(El(g_pill(f"نکته {k + 1} از {nsteps}" if nsteps > 1 else "نکته", 30), W / 2, y, 0.05,
                      enter="pop", dur=0.45, depth=0.7))
        y += 100 if reel else 80
        tt = KText(st["title"], 76 if reel else 62, INK, max_w=W - 140)
        els.append(El(tt.frame, W / 2, y + (tt.h + 60) / 2, 0.15, enter="none", depth=0.8))
        y += tt.h + 20
        stat = st.get("stat") if modern else None
        notes = st.get("notes", [])[:(1 if stat else 3)]
        cards = [note_card(nt, W - 120) for nt in notes]
        notes_h = sum(c.height - 108 for c in cards) + (len(cards) - 1) * 20
        stat_h = 0
        if stat:
            stat_h = stat_card(stat["v"], stat["k"], W - 160).height
            notes_h += stat_h + 30
        bottom_safe = H - (330 if reel else 70)
        area_top, area_bot = y + 20, bottom_safe - notes_h - 20
        prods = st.get("products", [])[:2]
        cyp = (area_top + area_bot) / 2
        cap_h = 150
        avail = area_bot - area_top
        if len(prods) == 1:
            bh = min(560, avail - cap_h - 120)
            spots = [(W / 2, area_top + 30 + bh / 2, 860, bh)]
        elif len(prods) == 2 and reel and avail > 600:
            bh = min(360, (avail - 2 * cap_h - 60) / 2)
            y1 = area_top + 20 + bh / 2
            y2 = y1 + bh + cap_h + 70
            spots = [(W / 2, y1, 820, bh), (W / 2, y2, 820, bh)]
        elif prods:
            bh = max(220, min(420, avail - cap_h - 120))
            spots = [(W * 0.73, area_top + 30 + bh / 2, 470, bh), (W * 0.27, area_top + 30 + bh / 2, 470, bh)]
        else:
            spots = []
            if st.get("big"):
                els.append(big_el(st["big"], st.get("big_sub"), W / 2, (area_top + area_bot) / 2, 0.3))
        for i, (pd, (sx, sy, bw_, bh_)) in enumerate(zip(prods, spots)):
            els.append(product_el(base / pd["img"], sx, sy, bw_, bh_, 0.3 + i * 0.25, rs(),
                                  side=1 if (i + k) % 2 == 0 else -1))
            if pd.get("caption"):
                els.append(El(caption_img(pd["caption"]), sx, sy + bh_ * 0.5 + 115, 0.75 + i * 0.25,
                              enter="rise", depth=1.1))
        if st.get("tag") and spots:
            sx, sy, bw_, bh_ = spots[0]
            tg = g_pill(st["tag"], 32)
            els.append(El(tg, W - 50 - tg.width / 2, sy - bh_ * 0.5 + 10,
                          0.9, enter="pop", dur=0.45, depth=1.25))
        t_note = 1.0
        yy = bottom_safe - notes_h
        if stat:
            el, _ = stat_el(stat["v"], stat["k"], W / 2, yy + stat_h / 2, 0.8, W - 160)
            els.append(el)
            yy += stat_h + 30
            t_note = 1.6
        for i, cimg in enumerate(cards):
            els.append(El(cimg, W - 6, yy + (cimg.height - 108) / 2, t_note + i * 0.42, enter="slide_r",
                          dur=0.55, depth=1.05, anchor="r"))
            yy += cimg.height - 108 + 20
        dur = max(3.4, t_note + 0.42 * len(notes) + 1.7)
        scenes.append(Scene(t0, dur, els, pans[(k + 1) % 4], lead=0.3, punch=modern))
        t0 += dur

    # ---- MODERN: save-trigger rule frame («قانون انتخاب» + «ذخیره کن»)
    rule = spec.get("rule") if modern else None
    if rule:
        els = [logo_el()]
        y = top + 150
        els.append(El(dark_pill(rule.get("title", "قانون انتخاب"), 40), W / 2, y, 0.05, enter="pop", dur=0.45, depth=0.7))
        y += 230
        for i, ln in enumerate(rule["lines"][:3]):
            card = rule_card(ln, W - 110)
            els.append(El(card, W / 2, y + card.height / 2, 0.35 + i * 0.45, enter="slide_r", dur=0.5, depth=1.05))
            y += card.height + 10
        sv = g_pill(rule.get("save", "ذخیره کن تا موقع خرید یادت بمونه"), 44, padx=50, pady=24)
        els.append(El(pulse_pill(sv, 1.6), W / 2, max(y + 120, H - 560), 1.3, enter="pop", dur=0.5, depth=1.1))
        rdur = 2.2 + 0.45 * len(rule["lines"][:3])
        scenes.append(Scene(t0, rdur, els, pans[(nsteps + 2) % 4], lead=0.3, punch=True))
        t0 += rdur

    # ---- outro
    oc = spec["outro"]
    els = []
    cy = H * (0.30 if reel else 0.20)
    big = mp.brand_lockup(110 if reel else 90)
    els.append(El(big, W / 2, cy, 0.0, enter="pop", dur=0.5, depth=0.7))
    o1 = KText(oc["l1"], 80 if reel else 66, max_w=W - 90, lines=1)
    els.append(El(o1.frame, W / 2, cy + 190 + o1.h / 2, 0.2, enter="none", depth=0.85))
    yy = cy + 190 + o1.h + 40
    o2 = KText(oc["l2"], 54 if reel else 46, "grad", weight="Black")
    els.append(El(o2.frame, W / 2, yy + o2.h / 2 + 20, 0.45, enter="none", depth=0.85))
    yy += o2.h + 140
    phone = g_pill(PHONE, 58, padx=50, pady=22)
    els.append(El(lambda lt, p=phone: p if lt < 1.4 else p.resize(
        (int(p.width * (1 + 0.035 * math.sin((lt - 1.4) * 5))), int(p.height * (1 + 0.035 * math.sin((lt - 1.4) * 5)))),
        Image.BICUBIC), W / 2, yy, 0.75, enter="pop", dur=0.5))
    yy += 140
    els.append(El(w_pill(SITE, 44, rtl=False, weight="Black"), W / 2, yy, 0.95, enter="rise"))
    yy += 120
    if oc.get("warranty"):
        els.append(El(w_pill(oc["warranty"], 38), W / 2, yy, 1.15, enter="rise"))
        yy += 120
    if modern and oc.get("comment"):      # MODERN: comment prompt (e.g. «کامنت کن: A یا B؟»)
        cm = dark_pill(oc["comment"], 48, padx=48, pady=22)
        els.append(El(pulse_pill(cm, 1.9, 0.05, 6), W / 2, yy + 20, 1.4, enter="pop", dur=0.5))
    scenes.append(Scene(t0, 3.8, els, pans[(nsteps + 1) % 4], lead=0.3, punch=modern))
    t0 += 3.8
    durations = spec.get("export", {}).get("scene_durations")
    if durations is not None:
        if len(durations) != len(scenes) or any(float(d) < 2 for d in durations):
            raise ValueError("scene_durations must give at least 2 seconds per scene")
        t0 = 0.0
        for scene, duration in zip(scenes, durations):
            scene.start, scene.dur = t0, float(duration)
            t0 += scene.dur
    return scenes, t0


# ------------------------------------------------------------------ render
STATE = {}


def make_static():
    bg, glow = background()
    rng = np.random.default_rng(5)
    grains = [rng.normal(0, 3.0, (H // 2, W // 2)).astype(np.float32) for _ in range(4)]
    grains = [np.asarray(Image.fromarray(g).resize((W, H), Image.BILINEAR))[..., None] for g in grains]
    sheets = []
    stamp = mp.brand_lockup(120)
    for i, kind in enumerate(["white", "grad", "pink", "blue"]):
        sw, shh = int(W * 1.7), int(H * 1.5)
        if kind == "grad":
            sh = mp.brand_gradient(sw, shh)
            st = mp.brand_lockup(120)
            st = Image.merge("RGBA", (*[Image.new("L", st.size, 255)] * 3, st.getchannel("A")))
        else:
            col = {"white": WHITE, "pink": SOFT_PINK, "blue": SOFT_BLUE}[kind]
            sh = paper_texture(sw, shh, col, seed=200 + i, grain=4)
            st = stamp
        sh.putalpha(torn_mask(sw, shh, 300 + i, rough=28, step=22))
        sh.alpha_composite(st, ((sw - st.width) // 2, (shh - st.height) // 2))
        pad = 60
        full = Image.new("RGBA", (sw + 2 * pad, shh + 2 * pad), (0, 0, 0, 0))
        dark = Image.new("RGBA", sh.size, (40, 40, 80, 255))
        dark.putalpha(sh.getchannel("A").point(lambda v: v * 70 // 255))
        full.alpha_composite(dark, (pad + 14, pad + 20))
        full = cl.blur(full, 18)
        full.alpha_composite(sh, (pad, pad))
        sheets.append(full.rotate(-9 if i % 2 == 0 else 9, expand=True, resample=Image.BICUBIC))
    return bg, glow, grains, sheets


def frame_at(T):
    scenes, total = STATE["scenes"], STATE["total"]
    bg, glow, grains, sheets = STATE["static"]
    c = bg.copy()
    q = T / max(total, 1)
    ox = int((glow.width - W) / 2 + math.sin(q * math.pi * 2) * 120)
    oy = int((glow.height - H) / 2 + math.cos(q * math.pi * 1.4) * 140)
    c.alpha_composite(glow.crop((ox, oy, ox + W, oy + H)))
    idx = 0
    for i, s in enumerate(scenes):
        if T >= s.start:
            idx = i
    scenes[idx].draw(c, T)
    for i, s in enumerate(scenes[1:], start=1):
        b = s.start
        if b - WIPE <= T <= b + WIPE:
            p = in_out_cubic(pr(T, b - WIPE, 2 * WIPE))
            sh = sheets[(i - 1) % len(sheets)]
            d = 1 if i % 2 else -1
            cx = W / 2 + d * (1 - 2 * p) * (sh.width * 0.5 + W * 0.55)
            cy = H / 2 + (1 - 2 * p) * 120
            c.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2)))
    if STATE.get("modern"):              # MODERN: thin retention progress bar at the very top
        bw = int(W * clamp(T / max(total, 0.01)))
        if bw > 2:
            if "bar" not in STATE:
                STATE["bar"] = mp.brand_gradient(W, 12)
            c.alpha_composite(STATE["bar"].crop((0, 0, bw, 12)), (0, 0))
    arr = np.asarray(c.convert("RGB"), dtype=np.float32)
    return np.clip(arr + grains[int(T * FPS) // 2 % 4], 0, 255).astype(np.uint8)


def _init(spec_path):
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    STATE["scenes"], STATE["total"] = build(spec, Path(spec_path).parent)
    STATE["static"] = make_static()


def _job(k):
    return frame_at(k / FPS).tobytes()


def main():
    spec_path, out = Path(sys.argv[1]), sys.argv[2]
    _init(spec_path)
    total = STATE["total"]
    if "--preview" in sys.argv:
        d = Path(sys.argv[sys.argv.index("--preview") + 1])
        d.mkdir(parents=True, exist_ok=True)
        times = [0.0, 0.6, 1.8]
        for s in STATE["scenes"][1:]:
            times += [s.start - 0.1, s.start + 0.7, s.start + s.dur - 0.4]
        for T in times:
            Image.fromarray(frame_at(T)).save(d / f"k_{T:05.2f}.jpg", quality=86)
        print(f"preview {len(times)} frames, {total:.1f}s")
        return
    if "--slides" in sys.argv:
        # carousel: the settled last moment of every scene as a still (use format "post" = 1080x1350)
        d = Path(sys.argv[sys.argv.index("--slides") + 1])
        d.mkdir(parents=True, exist_ok=True)
        for i, s in enumerate(STATE["scenes"], start=1):
            Image.fromarray(frame_at(s.start + s.dur - WIPE - 0.12)).save(d / f"slide_{i:02d}.jpg", quality=93)
        print(f"slides {len(STATE['scenes'])} -> {d}")
        return
    n = int(total * FPS)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    mu = spec.get("music", {})
    if mu.get("mood") == "none":
        audio_in = ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"]
        afilter = []
    else:
        import music
        cuts = [s.start for s in STATE["scenes"][1:]]
        st, info = music.make(total, cuts, mu.get("mood"), int(spec.get("seed", 7)))
        wav = str(out).replace(".mp4", "-music.wav")
        music.write_wav(wav, st)
        print("music", info)
        audio_in = ["-i", wav]
        afilter = ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11"]
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           *audio_in, "-shortest", *afilter,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-profile:v", "high", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
           "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    workers = max(1, min(4, os.cpu_count() or 1))
    with Pool(workers, initializer=_init, initargs=(str(spec_path),)) as pool:
        for buf in pool.imap(_job, range(n), chunksize=8):
            proc.stdin.write(buf)
    proc.stdin.close()
    proc.wait()
    Image.fromarray(frame_at(2.2)).save(str(out).replace(".mp4", "-cover.jpg"), quality=92)
    print(f"{'reel' if H == 1920 else 'post'} {W}x{H} {total:.1f}s")


if __name__ == "__main__":
    main()
