"""lalehstore HERO renderer (2026-12-30, Mohammad: every product gets a reel that suits it).
The real product photo is the whole show: no illustration, no 3D. One look (Laleh theme), but the
MOTION depends on the kind of product:

  "bass"     subwoofers              product and words pulse hard on the beat, rings leave the cone
  "sound"    speakers, components,   light pulse, sound rings travel out of the cone
             6x9, tweeters
  "amp"      amplifiers              product stands still, level bars rise behind it, words punch
  "screen"   Android monitors        no pulse: smooth camera, finger taps, swipe cuts, calm music
  "headunit" Pioneer / Sony players  no pulse: taps on the buttons, swipe cuts, level bars
  "camera"   dash cams, rear cameras no pulse: focus frame locks on the product, slow zoom, calm music
  "package"  2-3 products together   pieces are shown one by one, then snap together

Usage:
  python3 -I hero.py reel  spec.json out.mp4     # also writes <out>-cover.jpg (= frame 0) and <out>-sheet.jpg
  python3 -I hero.py story spec.json story.jpg   # daily story in the same look (uses "story" of the spec)
  add --sheet-only to "reel" for a fast check (8 frames, no video)

Spec (paths relative to the spec file):
 {"motion": "bass", "img": "a.png",            # package: "imgs": ["a.png","b.png"(,"c.png")] instead of img
  "hook": ["ساب می‌خوای", "ولی صندوقت", "جا نداره؟"],   # line 1, line 2, highlighted end of line 2
  "h1_px": 178, "h2_px": 116,                   # lower them when a line is too wide
  "answer": "بذارش پشت صندلی", "model": "JBL Club WS1200",
  "shots": [{"t": small line, "h": highlighted 1-3 words, "from": [x,y,zoom], "to": [x,y,zoom], "tap": [x,y]}, x3],
            # x,y = 0..1 point of the photo the camera looks at; tap only for screen/headunit (a real button)
            # package: from/to may be left out (camera visits piece 1, 2, 3 / all)
  "center": [0.45, 0.5],                        # cone centre for the rings (bass/sound)
  "cta_word": "ساب", "warranty": "...", "seed": 1230,
  "story": {"hook": [..3 parts..], "specs": [{"v": "83mm", "k": "عمق نصب"}, x3], "cta": "برای قیمت دایرکت بده"}}
Facts only from the product page. Digits inside Lalezar lines: Persian digits (۹), not Latin.
The cuts and pulses follow the video's OWN music bed (tools/music.py): publish with the video's own sound.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import creative as c  # noqa: E402

FPS = 30
# mood + seconds per beat (tempo of tools/music.py), cuts in beats, product pulse, smooth words, swipe cuts, extras
MOTION = {
    'bass':     dict(mood='pop', beat=60 / 104, cuts=[0, 4, 7, 10, 13, 18], pulse=1.0, smooth=0, swipe=0, fx=['rings']),
    'sound':    dict(mood='pop', beat=60 / 104, cuts=[0, 4, 7, 10, 13, 18], pulse=.35, smooth=0, swipe=0, fx=['rings']),
    'amp':      dict(mood='house', beat=60 / 118, cuts=[0, 5, 8, 11, 14, 20], pulse=0, smooth=0, swipe=0, fx=['bars']),
    'screen':   dict(mood='lofi', beat=60 / 84, cuts=[0, 3, 6, 9, 12, 15], pulse=0, smooth=1, swipe=1, fx=['tap']),
    'headunit': dict(mood='pop', beat=60 / 104, cuts=[0, 4, 7, 10, 13, 18], pulse=0, smooth=1, swipe=1, fx=['tap', 'bars']),
    'camera':   dict(mood='lofi', beat=60 / 84, cuts=[0, 3, 6, 9, 12, 15], pulse=0, smooth=1, swipe=1, fx=['focus']),
    'package':  dict(mood='pop', beat=60 / 104, cuts=[0, 4, 7, 10, 13, 18], pulse=.35, smooth=0, swipe=0, fx=['snap']),
}
L = 'font-family:L;line-height:1.08;'
GRAD = 'linear-gradient(90deg,#3E95F7,#9B6FE0,#EC5581)'

FX = '''<div id="rings" class="abs" style="inset:0;display:none">''' + ''.join(f'<div id="r{i}" class="abs" style="border-radius:50%;border:10px solid #fff"></div>' for i in range(3)) + '''</div>
<div id="bars" class="abs" style="left:40px;right:40px;top:760px;height:760px;display:none;direction:ltr">''' + ''.join(f'<div class="abs" style="left:{i * 67}px;bottom:0;width:46px;border-radius:14px"></div>' for i in range(15)) + '</div>'
FOCUS = '<div id="focus" class="abs" style="display:none">' + ''.join(f'<div class="abs" style="{p};width:110px;height:110px;border:0 solid #EC5581;{b}"></div>' for p, b in (
    ('left:0;top:0', 'border-left-width:12px;border-top-width:12px;border-top-left-radius:30px'), ('right:0;top:0', 'border-right-width:12px;border-top-width:12px;border-top-right-radius:30px'),
    ('left:0;bottom:0', 'border-left-width:12px;border-bottom-width:12px;border-bottom-left-radius:30px'), ('right:0;bottom:0', 'border-right-width:12px;border-bottom-width:12px;border-bottom-right-radius:30px'))) + '</div>'


def page(sp, w, h, n=1):
    M = MOTION[sp.get('motion', 'bass')]
    B, CUT = M['beat'], [b * M['beat'] for b in M['cuts']]
    k = min(900 / w, 760 / h)               # full-product size on the cover
    W, H = w * k, h * k
    hi = f'<span style="background:{GRAD};color:#fff;border-radius:20px;padding:0 24px 12px;display:inline-block" '
    shots = ''.join(
        f'<div id="x{i}" class="abs" style="top:430px;left:0;right:0;text-align:center;{L}color:{"#14122b" if i == 1 else "#fff"}">'
        f'<div style="font-size:92px">{s["t"]}</div>'
        f'<div style="font-size:138px;margin-top:6px">'
        + (hi + f'>{s["h"]}</span>' if i == 1 else f'<span style="background:#fff;color:#14122b;border-radius:20px;padding:0 24px 12px;display:inline-block">{s["h"]}</span>')
        + '</div></div>' for i, s in enumerate(sp['shots']))
    body = f'''
<div class="abs" style="inset:0;background:linear-gradient(170deg,#FFF4F7 0%,#F3ECFF 55%,#E3F0FF 100%)"></div>
<div id="band" class="abs" style="left:-300px;right:-300px;top:1180px;height:2600px;background:linear-gradient(100deg,#EC5581 12%,#9B6FE0 50%,#3E95F7 88%);transform-origin:50% 0"></div>
<div id="glow" class="abs" style="left:-60px;top:560px;width:1200px;height:1200px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.75),rgba(255,255,255,0) 65%)"></div>
{FX}
<div id="view" class="abs" style="inset:0"><div id="prod" class="abs" style="left:0;top:0;width:{W}px;height:{H}px;transform-origin:0 0">
 {"".join(f'<img id="l{i}" src="l{i}.png" class="abs" style="left:0;top:0;width:100%;height:100%;filter:drop-shadow(0 34px 30px rgba(20,18,43,.5))">' for i in range(n))}
 <div id="sheen" class="abs" style="inset:0;-webkit-mask:url(p.png) 0 0/100% 100%;background:linear-gradient(105deg,transparent 46%,rgba(255,255,255,.3) 50%,transparent 54%);background-size:300% 100%"></div>
 <div id="ring" class="abs" style="width:150px;height:150px;border-radius:50%;border:8px solid #fff"></div><div id="dot" class="abs" style="width:64px;height:64px;border-radius:50%;background:rgba(255,255,255,.9);box-shadow:0 6px 18px rgba(0,0,0,.4)"></div></div></div>
{FOCUS}
<div class="abs" style="top:300px;left:0;right:0;display:flex;justify-content:center"><div class="logo"><img src="logo.png"></div></div>
<div id="hook" class="abs" style="top:420px;left:60px;right:60px;text-align:right;{L}color:#14122b">
 <div id="h1" style="font-size:{sp.get("h1_px", 178)}px;line-height:1;transform-origin:right">{sp["hook"][0]}</div>
 <div style="font-size:{sp.get("h2_px", 116)}px;margin-top:22px;white-space:nowrap">{sp["hook"][1]} {hi}id="h2">{sp["hook"][2]}</span></div></div>
<div id="ans" class="abs" style="top:1535px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#fff;border-radius:50px;padding:6px 48px 14px;box-shadow:0 14px 30px rgba(20,18,43,.3)">
 <span style="display:block;{L}font-size:60px;color:#14122b">{sp["answer"]}</span><span style="display:block;font-family:Q;font-size:32px;direction:ltr;color:#9B6FE0">{sp["model"]}</span></span></div>
{shots}
<div id="cta" class="abs" style="top:430px;left:0;right:0;text-align:center;{L}color:#14122b"><div id="c1" style="font-size:146px">قیمت می‌خوای؟</div>
 <div id="c2" style="font-size:100px;margin-top:16px">کامنت کن: {hi}>{sp["cta_word"]}</span></div></div>
<div id="war" class="abs" style="top:1690px;left:0;right:0;text-align:center;color:#fff;font-weight:700;font-size:30px">{sp["warranty"]}</div>
<div id="wipe" class="abs" style="top:-200px;height:2400px;width:900px;background:linear-gradient(90deg,#EC5581,#9B6FE0,#3E95F7);transform:skewX(-14deg)"></div>'''
    js = f'''const PULSE={M['pulse']},SM={M['smooth']},SW={M['swipe']},FX={json.dumps(M['fx'])},CEN={json.dumps(sp.get('center', [.5, .5]))},NL={n},B={B},C={json.dumps(CUT)},W={W},H={H},SH={json.dumps(sp["shots"])};
const $=i=>document.getElementById(i),cl=x=>Math.max(0,Math.min(1,x)),out=x=>1-Math.pow(1-cl(x),3),mix=(a,b,k)=>a+(b-a)*k;
const back=x=>{{x=cl(x)-1;return 1+2.7*x*x*x+1.7*x*x}}, vis=(i,v)=>$(i).style.display=v?'block':'none';
window.seek=t=>{{
 const n=Math.floor(t/B+1e-6),beat=t>.05?Math.exp(-((t/B)%1)*8):0,hit=SM?0:beat,hp=beat*PULSE;
 let s=0; while(s<4&&t>=C[s+1]-1e-6)s++;
 const u=t-C[s],p=cl(u/(C[s+1]-C[s]));
 vis('hook',s==0);vis('ans',s==0||s==4);vis('cta',s==4);vis('war',s==4); SH.forEach((_,i)=>vis('x'+i,s==i+1));
 // brand colour floods the frame on shots 1 and 3, sits low as on the cover otherwise
 const full=s==1||s==3, was=s==2||s==4, m=SW?mix(was?1:0,full?1:0,out(u/.45)):(full?1:0); $('band').style.transform=`translateY(${{-1500*m}}px) rotate(-7deg)`;
 $('glow').style.opacity=full?.35+.4*hp:.7+.3*hp; $('glow').style.transform=`scale(${{1+hp*.12}})`;
 let x,y,k,r=0;
 if(s==0||s==4){{ // whole product, always fully visible
   k=(s==4?.9:1)*(1+hp*.035); const e=s==4&&!SM&&NL==1?out(u/.45):1;
   x=540-W*k/2; y=(s==4?1150:1140)-H*k/2+(1-e)*600+Math.sin(t*2)*(t>.05?6:0);
 }}else{{ // slow camera travel over the real photo
   const a=SH[s-1].from,b=SH[s-1].to,q=SM?p*p*(3-2*p):p*.75+.25*out(p*2.2); k=mix(a[2],b[2],q)*(1+hp*.02);
   x=540-W*k*mix(a[0],b[0],q); y=1240-H*k*mix(a[1],b[1],q); if(NL==1)y=Math.max(775,y+30); // never slide under the headline
   const e=$('x'+(s-1)).children, z=SM?1:back((u-.08)/.3); if(!SM){{e[0].style.transform=`translateY(${{(1-out(u/.25))*60}}px)`; e[0].style.opacity=cl(u/.15);}}
   e[1].style.transform=`scale(${{z*(1+(u>B?hit*.05:0))}})`;
 }}
 $('prod').style.transform=`translate(${{x}}px,${{y}}px) scale(${{k}})`;
 $('sheen').style.backgroundPosition=`${{s==0?150-cl((t-2*B)/.8)*200:150-cl((u-.15)/1.1)*200}}% 0`;
 if(s==0&&!SM){{ $('h1').style.transform=`scale(${{1+(n==1?hit*.08:0)}})`; $('h2').style.transform=`rotate(${{n>=2?-3*out((t-2*B)/.2):0}}deg) scale(${{1+(n>=2?hit*.14:0)}})`; }}
 if(s==4&&!SM){{ $('c1').style.transform=`scale(${{.6+.4*back(u/.35)}})`; $('c2').style.transform=`scale(${{back((u-B)/.35)+(u>2*B?hit*.07:0)}})`; $('ans').style.transform=`scale(${{back((u-.4)/.3)}})`; }}
 // rings: sound leaving the cone, one ring per beat
 if(FX.includes('rings')&&t>.05){{ $('rings').style.display='block'; const cx=x+W*k*CEN[0],cy=y+H*k*CEN[1],R=Math.min(W,H)*k*.42;
  for(let i=0;i<3;i++){{const a=((t/B+i)%3)/3,d=2*R*(1+a*1.15),e=$('r'+i).style; e.width=e.height=d+'px'; e.left=(cx-d/2)+'px'; e.top=(cy-d/2)+'px'; e.opacity=(1-a)*.75; e.borderColor=full?'#fff':'#EC5581';}} }} else $('rings').style.display='none';
 // bars: level meter behind the product (decoration, not a measurement)
 if(FX.includes('bars')){{ $('bars').style.display='block'; [...$('bars').children].forEach((e,i)=>{{const v=.35+.25*Math.sin(t*5+i*1.7)+.18*Math.sin(t*8.3+i*.9)+.22*beat*((i%3)+1)/3;
  e.style.height=Math.max(60,(t<.05?.55+.3*Math.sin(i*1.7):v)*(s==0?.8:1)*700)+'px'; e.style.background=full?'rgba(255,255,255,.35)':'linear-gradient(#EC5581,#9B6FE0,#3E95F7)'; e.style.opacity=full?1:.4;}}); }}
 // focus: the camera frame hunts, then locks on the product
 if(FX.includes('focus')){{ const f=$('focus').style, a=out(u/.7), g=mix(1.35,1,a)+(a<1?.03*Math.sin(u*30):0), fw=Math.min(980,W*k)*g+40, fh=Math.min(740,H*k)*g+40;
  const cy=s==0||s==4?y+H*k/2:Math.min(y+H*k/2,1240); f.display='block'; f.width=fw+'px'; f.height=fh+'px'; f.left=(540-fw/2)+'px'; f.top=(cy-fh/2)+'px'; if(t<.05){{const w0=W*k+50,h0=H*k+50;f.width=w0+'px';f.height=h0+'px';f.left=(540-w0/2)+'px';f.top=(cy-h0/2)+'px';}}
  [...$('focus').children].forEach(e=>e.style.borderColor=a>.97||t<.05?(full?'#fff':'#EC5581'):'#14122b'); }}
 // package: in the outro the pieces come in one by one and snap together
 for(let i=0;i<NL;i++) $('l'+i).style.transform=s==4&&NL>1?`translateX(${{(1-back((u-.12-i*B*.75)/.35))*(i%2?1400:-1400)}}px)`:'none';
 if(NL>1) for(let i=0;i<NL;i++) $('l'+i).style.opacity=s>0&&s<4&&s<=NL&&i!=s-1?0:1; // one piece per close-up
 if(NL>1) $('sheen').style.display=s==0||(s==4&&u>1.6)?'block':'none';
 // a finger taps the display, and cuts are swiped like a touch screen
 const tp=FX.includes('tap')&&s>0&&s<4?SH[s-1].tap:null, tt=u-.75; $('ring').style.display=$('dot').style.display=tp&&tt>-.3&&tt<.7?'block':'none';
 if(tp){{ const px=W*tp[0],py=H*tp[1],a=out((tt+.3)/.3);
  $('dot').style.left=(px-32)+'px'; $('dot').style.top=(py-32+(1-a)*90)+'px'; $('dot').style.opacity=a*(1-cl((tt-.3)/.3)); $('dot').style.transform=`scale(${{tt>0&&tt<.18?.75:1}})`;
  $('ring').style.left=(px-75)+'px'; $('ring').style.top=(py-75)+'px'; $('ring').style.transform=`scale(${{.3+1.1*out(tt/.6)}})`; $('ring').style.opacity=tt<0?0:1-cl(tt/.6); }}
 if(SW){{ let o=0; for(let i=1;i<5;i++){{const d=t-C[i]; if(d<0&&d>-.2)o=-1180*Math.pow(1+d/.2,2); else if(d>=0&&d<.45)o=1180*(1-out(d/.45));}}
  ['view','hook','ans','cta','war','x0','x1','x2'].forEach(i=>$(i).style.transform=`translateX(${{o}}px)`); }}
 // bass mode: diagonal colour wipe centred on every cut
 let w=9; for(let i=1;i<5;i++){{const d=t-C[i]; if(!SW&&Math.abs(d)<.2)w=d/.2;}}
 $('wipe').style.display=w<2?'block':'none'; $('wipe').style.left=(90-w*1500)+'px'; $('wipe').style.width='900px';
 if(w<2&&Math.abs(w)<.45){{$('wipe').style.left='-500px';$('wipe').style.width='2100px';}}
}};'''
    return (f'<!doctype html><html dir="rtl"><meta charset="utf-8"><style>{c.CSS.replace(c.F, "/fonts")}#prod{{direction:ltr}}</style>'
            f'<body><div id="c">{body}</div><script>{js}</script></body></html>')

def prepare(spec, t):
    spec = Path(spec).resolve(); sp = json.loads(spec.read_text())
    ims = []
    for f in sp.get('imgs') or [sp['img']]:
        im = Image.open(spec.parent / f).convert('RGBA')
        if im.getextrema()[3][0] == 255:
            im = c.mp.remove_white_bg(im)
        ims.append(c.mp.trim(im))
    n = len(ims)
    if n > 1:                                # package: lay the pieces out on one canvas
        big = n == 2
        box = [(0, 0, 1000, 760), (800, 640, 1000, 760)] if big else [(0, 0, 950, 660), (850, 0, 950, 660), (250, 570, 1300, 720)]
        size = (1800, 1400) if big else (1800, 1290)
        layers, cen = [], []
        for im, (x, y, w, h) in zip(ims, box):
            f = min(w / im.width, h / im.height); im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
            la = Image.new('RGBA', size); la.alpha_composite(im, (x + (w - im.width) // 2, y + (h - im.height) // 2)); layers.append(la)
            cen.append(((x + w / 2) / size[0], (y + h / 2) / size[1]))
        for i, s in enumerate(sp['shots']):
            cx, cy = cen[i] if i < n else (.5, .5)
            z = 1.7 if i < n else 1.05
            s.setdefault('from', [cx, cy, z * .9]); s.setdefault('to', [cx, cy, z])
    else:                                    # clean upscale so the close-ups stay smooth
        f = max(1, 1800 / max(ims[0].size))
        layers = [ims[0].resize((round(ims[0].width * f), round(ims[0].height * f)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 70, 2))]
    whole = Image.new('RGBA', layers[0].size)
    for i, la in enumerate(layers):
        la.save(t / f'l{i}.png'); whole.alpha_composite(la)
    whole.save(t / 'p.png'); c.mp.brand_lockup(120).save(t / 'logo.png')
    (t / 'fonts').symlink_to(HERE / 'fonts', target_is_directory=True)
    return sp, whole.size, n


def story_page(sp, w, h, n):
    """Same look as the reel: hook, big product, three facts, one request."""
    st = sp['story']; H = st['hook']
    doc = page({**sp, 'hook': H, 'answer': '-', 'h1_px': st.get('h1_px', 150), 'h2_px': st.get('h2_px', 108)}, w, h, n)
    chips = ''.join(f'<div style="flex:1;background:#fff;border-radius:30px;padding:18px 6px 16px;text-align:center;box-shadow:0 14px 30px rgba(20,18,43,.25)">'
                    f'<div style="font-family:M;font-size:42px;direction:ltr;color:#14122b">{s["v"]}</div><div style="font-weight:700;font-size:28px;color:#7b6aa8">{s["k"]}</div></div>' for s in st['specs'])
    extra = (f'<div class="abs" style="top:1395px;left:60px;right:60px;display:flex;gap:20px">{chips}</div>'
             f'<div class="abs" style="top:1330px;left:0;right:0;text-align:center"><span style="font-family:Q;font-size:36px;direction:ltr;background:#14122b;color:#fff;border-radius:30px;padding:8px 30px">{sp["model"]}</span></div>'
             f'<div class="abs" style="top:1570px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#fff;border-radius:60px;padding:8px 54px 18px;{L}font-size:66px;color:#14122b;box-shadow:0 14px 30px rgba(20,18,43,.3)">{st["cta"]}</span></div>'
             f'<div class="abs" style="top:1700px;left:0;right:0;text-align:center;color:#fff;font-weight:700;font-size:30px">{sp["warranty"]}</div>')
    # product a little smaller and higher than in the reel, so the facts fit under it; everything else is moved up 130px
    return doc.replace('</div><script>', extra + '</div><script>').replace('</style>', '#ans{display:none!important}#view,#rings,#bars,#focus,#glow{margin-top:-165px}</style>') \
        .replace('k=(s==4?.9:1)', 'k=.8').replace('top:300px;left:0;right:0;display:flex', 'top:210px;left:0;right:0;display:flex').replace('id="hook" class="abs" style="top:420px', 'id="hook" class="abs" style="top:330px')


def shoot(t, html_text, jobs, size=(1080, 1920), scale=1):
    """jobs: [(seconds, file)]"""
    (t / 's.html').write_text(html_text)

    class Q(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = ThreadingHTTPServer(('127.0.0.1', 0), partial(Q, directory=str(t))); Thread(target=srv.serve_forever, daemon=True).start()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': size[0], 'height': size[1]}, device_scale_factor=scale)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(f'http://127.0.0.1:{srv.server_port}/s.html'); pg.wait_for_load_state('networkidle')
        pg.evaluate('seek(0)'); pg.wait_for_timeout(600)
        for sec, f in jobs:
            pg.evaluate(f'seek({sec})'); pg.screenshot(path=str(f), type='jpeg', quality=94)
        br.close()
    srv.shutdown()
    if errs:
        raise SystemExit('page error: ' + errs[0])


def main(argv):
    kind, spec, out = argv[0], argv[1], Path(argv[2]).resolve()
    t = Path(tempfile.mkdtemp(prefix='hero_'))
    sp, (w, h), n = prepare(spec, t)
    if kind == 'story':
        shoot(t, story_page(sp, w, h, n), [(sp['story'].get('at', .3), t / 'story.jpg')], scale=2)
        Image.open(t / 'story.jpg').resize((1080, 1920), Image.LANCZOS).save(out, quality=94)
        print('hero story ok', out); shutil.rmtree(t); return
    M = MOTION[sp.get('motion', 'bass')]; cut = [b * M['beat'] for b in M['cuts']]; dur = cut[-1]
    marks = [0, cut[1] - .7, cut[1] + .45, cut[1] + 1.15, cut[2] + .8, cut[3] + .5, cut[4] - .4, dur - .6]
    fr = t / 'frames'; fr.mkdir()
    fast = '--sheet-only' in argv
    idx = [round(m * FPS) for m in marks] if fast else range(round(dur * FPS))
    shoot(t, page(sp, w, h, n), [(i / FPS, fr / f'{i:04d}.jpg') for i in idx])
    stem = out.with_suffix('')
    sh = Image.new('RGB', (8 * 270, 480))
    for j, m in enumerate(marks):
        sh.paste(Image.open(fr / f'{round(m * FPS):04d}.jpg').resize((270, 480)), (j * 270, 0))
    sh.save(f'{stem}-sheet.jpg')
    if not fast:
        shutil.copy(fr / '0000.jpg', f'{stem}-cover.jpg')
        subprocess.run([sys.executable, '-I', str(HERE / 'music.py'), str(t / 'm.wav'), f'{dur:.3f}', '--cuts', ','.join(f'{x:.2f}' for x in cut[1:-1]),
                        '--mood', M['mood'], '--seed', str(sp.get('seed', 7))], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(fr / '%04d.jpg'), '-i', str(t / 'm.wav'), '-c:v', 'libx264', '-crf', '18',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(out)], check=True)
    print('hero reel ok', out, f'{dur:.1f}s'); shutil.rmtree(t)


if __name__ == '__main__':
    main(sys.argv[1:])
