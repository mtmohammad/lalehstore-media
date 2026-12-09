import sys,os; os.environ["CUT_DIR"]="/tmp/claude-0/w8/cut"
sys.path.insert(0,"/home/claude/lalehstore-media/tools/blog")
from sysgfx import *
B="<bdi dir='ltr'>%s</bdi>"
OUT="/home/claude/lalehstore-media/blog/08-jbl-stage-vs-club-subwoofer/"
jobs={}
jobs["jbl-stage-vs-club-subwoofer-cover"]=article_cover("ساب جی بی ال<br><bdi dir='ltr'>Stage</bdi> یا <bdi dir='ltr'>Club</bdi>؟","تفاوت سری‌های ساب جی بی ال و اینفینیتی",["stage122","clubws1200","primus1270"],ac="#ff6a00")
jobs["jbl-stage-122-vs-club-ws1200-specs"]=compare_banner("مشخصات رسمی ساب جی بی ال Stage 122 و Club WS1200",
  dict(cut="stage122",name="JBL Stage 122"),dict(cut="clubws1200",name="JBL Club WS1200"),
  [("توان RMS / پیک (وات)",B%"250 / 1000",B%"250 / 1000"),("مقاومت (اهم)","4","2 یا 4 (کلید SSI)"),
   ("حساسیت (دسی بل)","91","92"),("پاسخ فرکانسی (هرتز)","۳۴ تا ۲۰۰","۲۷ تا ۱۷۵"),("عمق نصب (میلی متر)","151","83 (کم عمق)")],ac="#ff6a00")
jobs["club-ws1200-a704-bridge-system"]=system_banner("ساب Club WS1200 با آمپ ۴ کانال جی بی ال",
  "ساب کم عمق در باکس باریک صندوق، آمپ زیر صندلی",
  [dict(cut="clubws1200",label="ساب کم عمق جی بی ال",name="<bdi dir=ltr style=white-space:nowrap>Club WS1200</bdi><br>۲۵۰ وات RMS<br>کلید SSI روی ۴ اهم",pos="trunk"),
   dict(cut="a704",label="آمپ ۴ کانال جی بی ال",name="<bdi dir=ltr style=white-space:nowrap>Concert A704</bdi><br>بریج: ۲ × ۱۸۰ وات در ۴ اهم",pos="seat")],
  ac="#ff6a00",note="کانال ۱ و ۲ برای باندهای جلو؛ کانال ۳ و ۴ بریج شده برای ساب (۱۸۰ وات، کمتر از ۲۵۰ وات RMS ساب)")
# three-way Infinity banner (custom, same style as compare_banner)
cols=[("alpha121w","Infinity Alpha 121W",["250","1800","4","90"]),("primus1270","Infinity Primus 1270",["300","1200","4","91"]),("ref123wsl","Infinity Reference 123WSL",["400","1200","2 یا 4","85"])]
labels=["توان RMS (وات)","حداکثر توان (وات)","مقاومت (اهم)","حساسیت (دسی بل)"]
ac="#c9a227"
cards="".join(f'<div class="c"><img src="{img(c)}"><b>{n}</b>'+"".join(f'<div class="r"><span>{l}</span><i>{v}</i></div>' for l,v in zip(labels,vals))+'</div>' for c,n,vals in cols)
html=f"""<html><head><style>{FONTS}
body{{width:1200px;height:720px;background:#fff}}
.h{{position:absolute;top:24px;left:0;right:0;text-align:center;direction:rtl;font-weight:900;font-size:32px;color:#111}}
.s{{position:absolute;top:74px;left:0;right:0;text-align:center;direction:rtl;font-weight:500;font-size:18px;color:#555}}
.w{{position:absolute;top:120px;left:50px;right:50px;display:flex;gap:24px;direction:rtl}}
.c{{flex:1;background:#f4f5f7;border-radius:18px;padding:14px 18px;display:flex;flex-direction:column;align-items:center}}
.c img{{width:200px;height:200px;object-fit:contain;filter:drop-shadow(0 12px 14px #0003)}}
.c b{{font-family:MI;font-size:14px;color:#111;direction:ltr;margin:10px 0 8px}}
.r{{width:100%;display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:10px;padding:8px 12px;margin-top:8px}}
.r span{{font-weight:700;font-size:16px;color:#333}} .r i{{font-style:normal;font-weight:900;font-size:19px;color:#111;direction:rtl}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:40px;background:{ac};color:#111;display:flex;align-items:center;justify-content:center;font-family:MI;font-size:13px;letter-spacing:5px}}
</style></head><body><div class="h">سه سری ساب اینفینیتی: Alpha، Primus و Reference</div>
<div class="s">هر سه ۱۲ اینچ؛ Reference 123WSL کم عمق است (عمق نصب ۸۲٫۵ میلی متر)</div>
<div class="w">{cards}</div><div class="foot">LALEHSTORE.COM</div></body></html>"""
jobs["infinity-alpha-primus-reference-subwoofer"]=(1200,720,html)
render(jobs,OUT)
# 2026-12-09 fix: site photos of Reference 123WSL and Club WS1200 have stair-stepped alpha edges;
# cutouts ref123wsl/clubws1200 rebuilt with a smooth elliptical mask (bbox of the alpha, inset 4 px, 4x supersampled).
