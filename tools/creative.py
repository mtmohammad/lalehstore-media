"""lalehstore CREATIVE story renderer (2026-11-15, after Mohammad: «طرح خلاقانه تری نداری»).

Three bold story concepts, 1080x1920, Laleh colours (pink #EC5581 -> violet #9B6FE0 -> blue #3E95F7),
each tied to the day's reel:

  "poster" — full-bleed brand gradient, giant outlined number behind a big tilted product,
             Lalezar display headline, diagonal ticker tape, rotated spec stickers.
  "versus" — the reel's two products as a fighting-game VS card: diagonal pink/blue split,
             lightning VS badge, side-by-side stat rows (winner highlighted), poll-sticker slot.
  "night"  — dark night-drive dashboard: neon glow, big gauge whose needle points at the key
             number, glass spec cards, product glowing on a reflective floor.

Spec JSON:
{
 "style": "poster" | "versus" | "night" | "cover" | "spot",
 # cover (APPROVED 2026-12-03 «پکیج امنه»): reel cover; headline, headline2 (yellow box), badge, big {v,k},
 #        brandline; 1 product, or 2 products for a comparison (VS badge, big hidden)
 # spot  (APPROVED 2026-12-03): story; headline, sub, big {v,k}, 3 specs, slot (question-sticker hint), cta, warranty
 "tag": "",               # optional small pill; leave empty (Mohammad 2026-11-15: no «از ریل امشب»)
 "headline": "بلندتر با وات کمتر",          # short, Persian, max ~4 words
 "sub": "باند بیضی 6 در 9 سه راهه",
 "products": [ {"img": "a.png", "brand": "اینفینیتی", "model": "Primus 693M",
                "crop": [x0,y0,x1,y1] (optional)}, {...second, versus only} ],
 "big": {"v": "93dB", "k": "حساسیت"},       # poster/night: the key number
 "gauge": {"min": 80, "max": 100, "val": 93, "unit": "dB", "step": 1},   # night only; step = tick spacing (e.g. 20 for 0-400W)
 "specs": [{"k": "توان RMS", "v": "60W"}, ...],             # poster 3-4, night 4
 "rows": [{"k": "حساسیت", "a": "93dB", "b": "90dB", "win": "a"}, ...],   # versus 4
 "ticker": "INFINITY • PRIMUS 693M • 6×9 3WAY",              # poster only (Latin)
 "question": "تو کدومو برمیداری؟",                            # versus: text above the poll-sticker slot
 "warranty": "12 ماه ضمانت صوت ایران کیش",
 "cta": "استعلام قیمت در دایرکت"
}
Facts ONLY from the store's product pages. No prices.
Usage: python3 -I creative.py spec.json out.jpg
"""
import html
import json
import re
import sys
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_post as mp  # noqa: E402

mp.FONT_DIR = str(HERE / "fonts")
mp.LATIN_FONT = str(HERE / "fonts" / "quicksand-latin-700-normal.woff")
F = (HERE / "fonts").as_uri()
FA = re.compile(r"[؀-ۿ]")


def t(s):
    s = html.escape(str(s))
    if not FA.search(s):
        return f'<span class="num">{s}</span>'
    return re.sub(r"([A-Za-z0-9][A-Za-z0-9.+/×x\-–:%]*(?:\s[A-Za-z0-9][A-Za-z0-9.+/×x\-–:%]*)*)",
                  r'<span class="lat">\1</span>', s)


CSS = f"""
@font-face{{font-family:V;src:url({F}/Vazirmatn-Black.ttf);font-weight:900}}
@font-face{{font-family:V;src:url({F}/Vazirmatn-Bold.ttf);font-weight:700}}
@font-face{{font-family:V;src:url({F}/Vazirmatn-Medium.ttf);font-weight:500}}
@font-face{{font-family:L;src:url({F}/lalezar-arabic-400-normal.woff)}}
@font-face{{font-family:M;src:url({F}/Michroma.woff2)}}
@font-face{{font-family:Q;src:url({F}/quicksand-latin-700-normal.woff)}}
:root{{--pink:#EC5581;--blue:#3E95F7;--vio:#9B6FE0;--ink:#1C1E2A;--navy:#14122b;
--grad:linear-gradient(90deg,#EC5581,#9B6FE0,#3E95F7)}}
*{{margin:0;box-sizing:border-box}} html,body{{overflow:hidden}}
body{{width:1080px;height:1920px;font-family:V;color:var(--ink)}}
#c{{position:absolute;inset:0;overflow:hidden}}
.lat{{direction:ltr;unicode-bidi:isolate}}
.num{{font-family:M;direction:ltr;unicode-bidi:isolate;letter-spacing:-1px}}
.gt{{background:var(--grad);-webkit-background-clip:text;color:transparent}}
.abs{{position:absolute}}
.grain{{position:absolute;inset:0;opacity:.18;mix-blend-mode:overlay;
background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>")}}
.logo{{background:#fff;border-radius:50px;padding:14px 26px;box-shadow:0 10px 30px rgba(20,18,43,.25)}}
.logo img{{height:46px;display:block}}
.cta{{background:#fff;color:var(--ink);font-weight:900;font-size:30px;border-radius:60px;padding:16px 36px;box-shadow:0 14px 34px rgba(20,18,43,.3)}}
.cta b{{background:var(--grad);-webkit-background-clip:text;color:transparent}}
"""


def logo_bar(top, dark=False):
    return (f'<div class="abs" style="top:{top}px;left:0;right:0;display:flex;justify-content:center">'
            f'<div class="logo"><img src="logo.png"></div></div>')


# ---------------------------------------------------------------- poster
def poster(sp, P):
    big = sp["big"]
    specs = sp["specs"]
    tick = (html.escape(sp.get("ticker", "")) + " ✦ ") * 6
    stick = ""
    pos = [(60, 1440, -2, "#fff", "var(--ink)"), (650, 1430, 2, "var(--ink)", "#fff"),
           (120, 1570, 2, "#FFE45C", "var(--ink)"), (620, 1580, -2, "#fff", "var(--ink)")]
    for s, (x, y, r, bg, fg) in zip(specs, pos):
        stick += (f'<div class="abs" style="left:{x}px;top:{y}px;transform:rotate({r}deg);background:{bg};color:{fg};'
                  f'border-radius:26px;padding:14px 30px;box-shadow:0 16px 30px rgba(20,18,43,.28);text-align:center;min-width:260px">'
                  f'<div style="font-family:M;font-size:44px;line-height:1.1">{html.escape(s["v"])}</div>'
                  f'<div style="font-weight:700;font-size:24px;opacity:.8">{t(s["k"])}</div></div>')
    p = P[0]
    return f"""
<div class="abs" style="inset:0;background:linear-gradient(160deg,#EC5581 0%,#B062C9 45%,#3E95F7 100%)"></div>
<div class="abs" style="width:900px;height:900px;border-radius:50%;left:-260px;top:-260px;background:radial-gradient(circle,rgba(255,255,255,.35),transparent 65%)"></div>
<div class="abs" style="width:1000px;height:1000px;border-radius:50%;right:-420px;bottom:-200px;background:radial-gradient(circle,rgba(20,18,43,.35),transparent 65%)"></div>
<div class="grain"></div>
{logo_bar(150)}
<div class="abs" style="top:270px;left:0;right:0;text-align:center;color:#fff">
  {('<span style="display:inline-block;border:3px solid #fff;border-radius:40px;padding:6px 26px;font-weight:700;font-size:30px">' + t(sp["tag"]) + "</span>") if sp.get("tag") else ""}
  <div style="font-family:L;font-size:140px;line-height:1.05;margin-top:0;text-shadow:0 10px 30px rgba(20,18,43,.3)">{t(sp["headline"])}</div>
  <div style="font-weight:900;font-size:46px;margin-top:4px">{t(p_brand(sp))}</div>
  <div style="font-weight:700;font-size:32px;opacity:.9;margin-top:2px">{t(sp["sub"])}</div>
</div>
<div class="abs" style="top:640px;left:0;right:0;text-align:center;font-family:M;font-size:{180 if len(str(big["v"])) >= 4 else 250}px;line-height:1;
  color:transparent;-webkit-text-stroke:5px rgba(255,255,255,.75);letter-spacing:-6px;direction:ltr">{html.escape(big["v"])}</div>
<div class="abs" style="top:615px;left:0;right:0;text-align:center"><span style="background:var(--ink);color:#fff;font-weight:900;font-size:32px;padding:6px 26px;border-radius:14px">{t(big["k"])}</span></div>
<img src="{p}" class="abs" style="left:250px;top:760px;width:580px;transform:rotate(-8deg);filter:drop-shadow(0 50px 50px rgba(20,18,43,.45))">
<div class="abs" style="top:1345px;left:-60px;width:1200px;transform:rotate(-5deg);background:var(--ink);color:#fff;padding:14px 0;white-space:nowrap;overflow:hidden;font-family:M;font-size:30px;direction:ltr;letter-spacing:2px">{tick}</div>
{stick}
<div class="abs" style="top:1720px;left:0;right:0;display:flex;justify-content:center;gap:18px;align-items:center">
  <span class="cta"><b>{t(sp.get("cta", "استعلام قیمت در دایرکت"))}</b></span>
  <span style="color:#fff;font-weight:700;font-size:26px">✅ {t(sp["warranty"])}</span></div>
"""


# ---------------------------------------------------------------- versus
def versus(sp, P):
    a, b = sp["products"][0], sp["products"][1]
    rows = ""
    for r in sp["rows"]:
        wa = r.get("win") == "a"
        wb = r.get("win") == "b"
        cell = ('flex:1;text-align:center;font-family:M;font-size:44px;padding:10px 0;border-radius:20px;')
        rows += (f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:14px">'
                 f'<div style="{cell}{"background:#fff;color:var(--pink);box-shadow:0 10px 24px rgba(236,85,129,.35)" if wa else "color:#fff"}">{html.escape(r["a"])}</div>'
                 f'<div style="width:230px;text-align:center;font-weight:900;font-size:30px;color:#fff;background:rgba(20,18,43,.55);border-radius:16px;padding:12px 0">{t(r["k"])}</div>'
                 f'<div style="{cell}{"background:#fff;color:var(--blue);box-shadow:0 10px 24px rgba(62,149,247,.35)" if wb else "color:#fff"}">{html.escape(r["b"])}</div></div>')
    return f"""
<div class="abs" style="inset:0;background:#3E95F7"></div>
<div class="abs" style="inset:0;background:linear-gradient(160deg,#ff6f98,#EC5581);clip-path:polygon(0 0,100% 0,100% 30%,0 58%)"></div>
<div class="abs" style="inset:0;background:linear-gradient(200deg,#5aa8ff,#3E7BF7);clip-path:polygon(0 58%,100% 30%,100% 100%,0 100%)"></div>
<div class="abs" style="left:-100px;right:-100px;top:780px;height:16px;background:#fff;transform:rotate(-14.5deg);box-shadow:0 0 40px #fff"></div>
<div class="grain"></div>
{logo_bar(140)}
<div class="abs" style="top:250px;right:60px;color:#fff;text-align:right">
  <div style="font-weight:700;font-size:30px;opacity:.9">{t(sp["tag"]) if sp.get("tag") else ""}</div>
  <div style="font-family:L;font-size:96px;line-height:1.05">{t(a["brand"])}</div>
  <div style="font-family:M;font-size:42px">{html.escape(a["model"])}</div></div>
<img src="{P[0]}" class="abs" style="left:40px;top:250px;width:520px;transform:rotate(-10deg);filter:drop-shadow(0 30px 30px rgba(20,18,43,.4))">
<div class="abs" style="left:400px;top:600px;width:280px;height:280px;display:flex;align-items:center;justify-content:center">
  <svg width="280" height="280" viewBox="0 0 300 300" style="position:absolute"><polygon points="150,8 185,105 290,110 205,170 240,280 150,215 60,280 95,170 10,110 115,105" fill="#FFE45C" stroke="#1C1E2A" stroke-width="10" stroke-linejoin="round"/></svg>
  <span style="position:relative;font-family:M;font-size:84px;color:var(--ink);font-style:italic;letter-spacing:-4px">VS</span></div>
<img src="{P[1]}" class="abs" style="right:50px;top:930px;width:500px;transform:rotate(6deg);filter:drop-shadow(0 30px 30px rgba(20,18,43,.4))">
<div class="abs" style="top:900px;left:60px;color:#fff;text-align:left;direction:ltr">
  <div style="font-family:L;font-size:96px;line-height:1.05;direction:rtl;text-align:left">{t(b["brand"])}</div>
  <div style="font-family:M;font-size:42px">{html.escape(b["model"])}</div></div>
<div class="abs" style="top:1150px;left:50px;right:50px">
  <div style="display:flex;gap:14px;margin-bottom:10px;color:#fff;font-weight:900;font-size:26px;text-align:center">
    <div style="flex:1">{t(a["brand"])}</div><div style="width:230px"></div><div style="flex:1">{t(b["brand"])}</div></div>
  {rows}</div>
<div class="abs" style="top:1560px;left:0;right:0;text-align:center">
  <div style="font-family:L;font-size:70px;color:#fff;text-shadow:0 6px 20px rgba(20,18,43,.35)">{t(sp.get("question", "تو کدومو برمیداری؟"))}</div>
  <div style="margin:8px auto 0;width:560px;height:110px;border:4px dashed rgba(255,255,255,.8);border-radius:26px;color:rgba(255,255,255,.85);font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center">جای استیکر نظرسنجی</div></div>
<div class="abs" style="top:1810px;left:0;right:0;text-align:center;color:#fff;font-weight:700;font-size:26px">{t(sp.get("cta", "استعلام قیمت در دایرکت"))} · lalehstore.com</div>
"""


# ---------------------------------------------------------------- night
def night(sp, P):
    g = sp["gauge"]
    lo, hi, val = g["min"], g["max"], g["val"]
    import math
    cx, cy, R = 540, 760, 300
    ticks = ""
    step = g.get("step", 1)                     # tick spacing for big scales (e.g. 0-400W, step 20)
    n = round((hi - lo) / step)
    for i in range(n + 1):
        ang = math.radians(180 + 180 * i / n)
        r1 = R - (34 if i % 5 == 0 else 18)
        x1, y1 = cx + R * math.cos(ang), cy + R * math.sin(ang)
        x2, y2 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        hot = lo + i * step >= val
        ticks += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{"#EC5581" if hot else "#7fb6ff"}" '
                  f'stroke-width="{6 if i % 5 == 0 else 3}" stroke-linecap="round"/>')
        if i % 5 == 0:
            xl, yl = cx + (R - 80) * math.cos(ang), cy + (R - 80) * math.sin(ang)
            ticks += f'<text x="{xl:.1f}" y="{yl + 10:.1f}" fill="#c9d3ff" font-family="M" font-size="28" text-anchor="middle">{lo + i * step:g}</text>'
    na = math.radians(180 + 180 * (val - lo) / (hi - lo))
    nx, ny = cx + (R - 115) * math.cos(na), cy + (R - 115) * math.sin(na)
    frac = (val - lo) / (hi - lo)
    arc_len = math.pi * (R + 26)
    cards = ""
    for s in sp["specs"][:4]:
        cards += (f'<div style="flex:1;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:18px 8px;text-align:center;backdrop-filter:blur(6px)">'
                  f'<div style="font-family:M;font-size:40px;color:#fff">{html.escape(s["v"])}</div>'
                  f'<div style="font-weight:700;font-size:24px;color:#c9d3ff;margin-top:4px">{t(s["k"])}</div></div>')
    p = P[0]
    return f"""
<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 30%,#2a2160 0%,#14122b 55%,#0b0a1a 100%)"></div>
<div class="abs" style="width:700px;height:700px;left:-250px;top:900px;border-radius:50%;background:radial-gradient(circle,rgba(236,85,129,.45),transparent 65%)"></div>
<div class="abs" style="width:700px;height:700px;right:-250px;top:700px;border-radius:50%;background:radial-gradient(circle,rgba(62,149,247,.45),transparent 65%)"></div>
<div class="abs" style="inset:0;background-image:radial-gradient(rgba(255,255,255,.5) 1.5px,transparent 2px);background-size:90px 110px;opacity:.25"></div>
{logo_bar(130)}
<div class="abs" style="top:240px;left:0;right:0;text-align:center;color:#fff">
  <span style="font-weight:700;font-size:28px;color:#ff8fb0;letter-spacing:1px">{t(sp["tag"]) if sp.get("tag") else ""}</span>
  <div style="font-family:L;font-size:96px;line-height:1.1;text-shadow:0 0 30px rgba(236,85,129,.8)">{t(sp["headline"])}</div></div>
<svg class="abs" style="left:0;top:0" width="1080" height="1000" viewBox="0 0 1080 1000">
  <defs><linearGradient id="ng" x1="0" x2="1"><stop offset="0" stop-color="#3E95F7"/><stop offset=".6" stop-color="#9B6FE0"/><stop offset="1" stop-color="#EC5581"/></linearGradient>
  <filter id="gl" filterUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1000"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
  <path d="M {cx - R - 26} {cy} A {R + 26} {R + 26} 0 0 1 {cx + R + 26} {cy}" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="18" stroke-linecap="round"/>
  <path d="M {cx - R - 26} {cy} A {R + 26} {R + 26} 0 0 1 {cx + R + 26} {cy}" fill="none" stroke="url(#ng)" stroke-width="18" stroke-linecap="round"
        stroke-dasharray="{arc_len * frac:.1f} 9999" filter="url(#gl)"/>
  {ticks}
  <line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#EC5581" stroke-width="10" stroke-linecap="round" filter="url(#gl)"/>
  <circle cx="{cx}" cy="{cy}" r="26" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="12" fill="#EC5581"/>
</svg>
<div class="abs" style="top:790px;left:0;right:0;text-align:center;color:#fff">
  <div style="font-family:M;font-size:110px;line-height:1;text-shadow:0 0 30px rgba(62,149,247,.9)">{html.escape(sp["big"]["v"])}</div>
  <div style="font-weight:700;font-size:34px;color:#c9d3ff">{t(sp["big"]["k"])}</div></div>
<div class="abs" style="top:985px;left:0;right:0;text-align:center;color:#fff">
  <div style="font-weight:900;font-size:50px">{t(p_brand(sp))}</div>
  <div style="font-weight:500;font-size:30px;color:#c9d3ff">{t(sp["sub"])}</div></div>
<div class="abs" style="left:240px;top:1470px;width:600px;height:60px;border-radius:50%;background:radial-gradient(ellipse,rgba(155,111,224,.7),transparent 70%)"></div>
<img src="{p}" class="abs" style="left:330px;top:1120px;width:420px;height:410px;object-fit:contain;filter:drop-shadow(0 0 40px rgba(155,111,224,.7))">
<div class="abs" style="top:1560px;left:50px;right:50px;display:flex;gap:16px;direction:rtl">{cards}</div>
<div class="abs" style="top:1705px;left:0;right:0;text-align:center;color:#c9d3ff;font-weight:700;font-size:28px">✅ {t(sp["warranty"])}</div>
<div class="abs" style="top:1740px;left:0;right:0;display:flex;justify-content:center"><span class="cta" style="padding:8px 34px"><b>{t(sp.get("cta", "استعلام قیمت در دایرکت"))}</b></span></div>
"""


# ---------------------------------------------------------------- cover (reel cover, 2026-12-03)
def cover(sp, P):
    """Reel cover 1080x1920: thumbnail look. Everything important sits inside the centre
    1080x1350 (y 285..1635) so the 4:5 profile-grid crop keeps it."""
    hl = sp["headline"]                       # max ~3 words, huge
    hl2 = sp.get("headline2", "")             # optional second line, yellow highlight box
    p = P[0]
    badge = sp.get("badge", "")
    if len(P) >= 2:                           # comparison: two products + VS badge
        # bigger products (Mohammad 2026-12-09: «عکس محصول در کاور ها خیلی کوچکه»); override with cmp_w / cmp_h / cmp_top
        cw, ch, ct = sp.get("cmp_w", 580), sp.get("cmp_h", 660), sp.get("cmp_top", 800)
        imgs = (f'<img src="{P[0]}" class="abs" style="left:{1080 - cw - 4}px;top:{ct}px;width:{cw}px;height:{ch}px;object-fit:contain;transform:rotate(7deg);filter:drop-shadow(0 40px 40px rgba(20,18,43,.5))">'
                f'<img src="{P[1]}" class="abs" style="left:4px;top:{ct}px;width:{cw}px;height:{ch}px;object-fit:contain;transform:rotate(-7deg);filter:drop-shadow(0 40px 40px rgba(20,18,43,.5))">'
                f'<div class="abs" style="left:440px;top:{ct + ch // 2 - 100}px;width:200px;height:200px;border-radius:50%;background:#FFE45C;border:8px solid var(--ink);'
                'display:flex;align-items:center;justify-content:center;font-family:M;font-size:72px;color:var(--ink);transform:rotate(-8deg);box-shadow:0 14px 0 var(--ink)">VS</div>')
    else:
        imgs = (f'<img src="{p}" class="abs" style="left:{sp.get("img_left", 180)}px;top:{sp.get("img_top", 780)}px;width:{sp.get("img_w", 760)}px;'
                f'height:{sp.get("img_h", 860)}px;object-fit:contain;transform:rotate({sp.get("img_rot", 6)}deg);filter:drop-shadow(0 40px 40px rgba(20,18,43,.5))">')
    big = sp.get("big") if len(P) < 2 else None
    big_html = ""
    if big:
        big_html = (f'<div class="abs" style="left:56px;top:1170px;transform:rotate(-6deg);background:#fff;border-radius:36px;'
                    f'padding:18px 34px;box-shadow:0 24px 50px rgba(20,18,43,.35);text-align:center">'
                    f'<div style="font-family:M;font-size:92px;line-height:1;direction:ltr" class="gt">{html.escape(big["v"])}</div>'
                    f'<div style="font-weight:900;font-size:30px;margin-top:6px">{t(big["k"])}</div></div>')
    return f"""
<div class="abs" style="inset:0;background:linear-gradient(150deg,#EC5581 0%,#B062C9 50%,#3E95F7 100%)"></div>
<div class="abs" style="inset:0;background:repeating-conic-gradient(from 0deg at 50% 62%,rgba(255,255,255,.10) 0 6deg,transparent 6deg 18deg)"></div>
<div class="abs" style="width:1100px;height:1100px;left:-10px;top:560px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.85) 0%,rgba(255,255,255,.35) 35%,transparent 68%)"></div>
<div class="grain"></div>
{logo_bar(300)}
<div class="abs" style="top:400px;left:30px;right:30px;text-align:center">
  <div style="font-family:L;font-size:{sp.get('hl_px', 150)}px;line-height:1.05;color:#fff;
       -webkit-text-stroke:3px var(--ink);paint-order:stroke fill;text-shadow:0 12px 0 var(--ink),0 18px 40px rgba(20,18,43,.45)">{t(hl)}</div>
  {('<div style="display:inline-block;margin-top:18px;background:#FFE45C;color:var(--ink);font-family:L;font-size:84px;line-height:1.15;padding:4px 34px 10px;border-radius:22px;transform:rotate(-2deg);box-shadow:0 14px 0 var(--ink)">' + t(hl2) + '</div>') if hl2 else ''}
</div>
{imgs}
{big_html}
{('<div class="abs" style="right:40px;top:1420px;transform:rotate(7deg);background:var(--ink);color:#fff;font-weight:900;font-size:40px;border-radius:50px;padding:16px 34px;box-shadow:0 16px 30px rgba(20,18,43,.35)">' + t(badge) + '</div>') if badge else ''}
<div class="abs" style="top:1560px;left:0;right:0;text-align:center">
  <span style="background:#fff;border-radius:60px;padding:14px 40px;font-weight:900;font-size:38px;box-shadow:0 14px 30px rgba(20,18,43,.3)"><b class="gt">{t(sp.get("brandline", p_brand(sp)))}</b></span></div>
"""


# ---------------------------------------------------------------- spot (story, 2026-12-03)
def spot(sp, P):
    """Sales story: big product on a bright stage (top), ink panel (bottom) with Lalezar headline,
    3 spec chips, an EMPTY slot for Instagram's question/poll sticker, and the DM-keyword CTA."""
    p = P[0]
    big = sp["big"]
    chips = "".join(
        f'<div style="flex:1;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:16px 8px;text-align:center">'
        f'<div style="font-family:M;font-size:40px;color:#fff;line-height:1.15;direction:ltr">{html.escape(s["v"])}</div>'
        f'<div style="font-weight:700;font-size:24px;color:#b9bfe0">{t(s["k"])}</div></div>' for s in sp["specs"][:3])
    return f"""
<div class="abs" style="inset:0;background:#FFF4F7"></div>
<div class="abs" style="left:0;right:0;top:0;height:1060px;background:linear-gradient(160deg,#FFD6E4 0%,#E9DCFF 55%,#D3E7FF 100%)"></div>
<div class="abs" style="width:900px;height:900px;left:90px;top:170px;border-radius:50%;background:radial-gradient(circle,#fff 0%,rgba(255,255,255,.6) 40%,transparent 70%)"></div>
<div class="abs" style="left:60px;top:330px;font-family:M;font-size:300px;line-height:1;color:rgba(155,111,224,.12);direction:ltr;letter-spacing:-10px">{html.escape(big["v"])}</div>
{logo_bar(120)}
<img src="{p}" class="abs" style="left:190px;top:270px;width:700px;height:700px;object-fit:contain;filter:drop-shadow(0 40px 40px rgba(20,18,43,.35))">
<div class="abs" style="right:50px;top:300px;transform:rotate(8deg);background:var(--grad);border-radius:50%;width:250px;height:250px;
  display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;box-shadow:0 20px 40px rgba(155,111,224,.5);border:6px solid #fff">
  <div style="font-family:M;font-size:{44 if len(big["v"]) > 4 else (54 if len(big["v"]) == 4 else 72)}px;line-height:1;direction:ltr">{html.escape(big["v"])}</div>
  <div style="font-weight:900;font-size:26px;margin-top:8px">{t(big["k"])}</div></div>
<div class="abs" style="left:0;right:0;top:980px;bottom:0;background:var(--navy);border-radius:70px 70px 0 0;box-shadow:0 -20px 50px rgba(20,18,43,.25)"></div>
<div class="abs" style="top:1020px;left:50px;right:50px;text-align:center;color:#fff">
  <div style="font-weight:700;font-size:30px;color:#ff8fb0">{t(p_brand(sp))}</div>
  <div style="font-family:L;font-size:104px;line-height:1.1">{t(sp["headline"])}</div>
  <div style="font-weight:500;font-size:32px;color:#b9bfe0;margin-top:2px">{t(sp["sub"])}</div></div>
<div class="abs" style="top:1330px;left:50px;right:50px;display:flex;gap:16px;direction:rtl">{chips}</div>
<div class="abs" style="top:1490px;left:120px;right:120px;height:170px;border:3px dashed rgba(255,255,255,.35);border-radius:34px;
  display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.55);font-weight:700;font-size:28px">{t(sp.get("slot", "جای استیکر سؤال"))}</div>
<div class="abs" style="top:1700px;left:0;right:0;display:flex;justify-content:center"><span class="cta" style="font-size:34px;padding:18px 44px"><b>{t(sp["cta"])}</b></span></div>
<div class="abs" style="top:1790px;left:0;right:0;text-align:center;color:#b9bfe0;font-weight:700;font-size:26px">✅ {t(sp["warranty"])}</div>
"""


def p_brand(sp):
    p = sp["products"][0]
    return f'{p["brand"]} {p["model"]}'


def render(spec_path, out_path):
    spec_path = Path(spec_path).resolve()
    base = spec_path.parent
    sp = json.loads(spec_path.read_text())
    tmp = Path(tempfile.mkdtemp(prefix="creative_"))
    names = []
    for i, p in enumerate(sp["products"]):
        im = Image.open(base / p["img"]).convert("RGBA")
        if p.get("crop"):
            im = im.crop(tuple(p["crop"]))
        if im.getextrema()[3][0] == 255:
            im = mp.remove_white_bg(im)
        im = mp.trim(im)
        im.save(tmp / f"p{i}.png")
        names.append(f"p{i}.png")
    mp.brand_lockup(120).save(tmp / "logo.png")
    body = {"poster": poster, "versus": versus, "night": night, "cover": cover, "spot": spot}[sp["style"]](sp, names)
    (tmp / "fonts").symlink_to(HERE / "fonts", target_is_directory=True)
    local_css = CSS.replace(F, "/fonts")
    (tmp / "s.html").write_text(f'<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{local_css}</style></head>'
                                f'<body><div id="c">{body}</div></body></html>')
    from playwright.sync_api import sync_playwright
    from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
    from functools import partial
    from threading import Thread
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(tmp)))
    Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as pw:
        import shutil
        b = pw.chromium.launch(executable_path=shutil.which("chromium") or None)
        pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=2)
        pg.goto(f"http://127.0.0.1:{server.server_port}/s.html")
        pg.wait_for_timeout(800)
        pg.screenshot(path=str(tmp / "big.png"))
        b.close()
    server.shutdown()
    server.server_close()
    Image.open(tmp / "big.png").convert("RGB").resize((1080, 1920), Image.LANCZOS).save(out_path, quality=93)
    print("creative ok", out_path)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
