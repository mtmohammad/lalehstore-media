import sys,os; os.environ["CUT_DIR"]="/tmp/claude-0/w10/cut"
sys.path.insert(0,"/home/claude/lalehstore-media/tools/blog")
from sysgfx import *
B="<bdi dir='ltr'>%s</bdi>"
OUT="/home/claude/lalehstore-media/blog/10-infinity-primus-1270-vs-reference-123wsl/"
ac="#c9a227"
jobs={}
jobs["infinity-primus-1270-vs-reference-123wsl-cover"]=article_cover(
  "ساب اینفینیتی<br><bdi dir='ltr'>Primus 1270</bdi><br>یا <bdi dir='ltr'>Reference 123WSL</bdi>؟",
  "مقایسه دو ساب ۱۲ اینچ اینفینیتی",["primus1270","ref123wsl"],ac=ac)
jobs["infinity-primus-1270-vs-reference-123wsl-specs"]=compare_banner("مشخصات رسمی ساب اینفینیتی Primus 1270 و Reference 123WSL",
  dict(cut="primus1270",name="Infinity Primus 1270"),dict(cut="ref123wsl",name="Infinity Reference 123WSL"),
  [("توان RMS / حداکثر (وات)",B%"300 / 1200",B%"400 / 1200"),("مقاومت (اهم)","4","2 یا 4 (کلید SSI)"),
   ("حساسیت (دسی بل)","91 در ۲٫۸۳ ولت","85 در ۱ وات"),("عمق نصب (میلی متر)","149.5","82.5 (کم عمق)"),("جنس مخروط","پلی پروپیلن","آلومینیوم")],ac=ac)
# depth graphic: side views at the same display height
H=380
html=f"""<html><head><style>{FONTS}
body{{width:1200px;height:720px;background:linear-gradient(135deg,#f7f8fa,#e9edf2)}}
.h{{position:absolute;top:26px;left:0;right:0;text-align:center;direction:rtl;font-weight:900;font-size:32px;color:#111}}
.s{{position:absolute;top:78px;left:0;right:0;text-align:center;direction:rtl;font-weight:500;font-size:19px;color:#555}}
.col{{position:absolute;top:140px;width:520px;height:500px;display:flex;flex-direction:column;align-items:center}}
.c1{{right:60px}} .c2{{left:60px}}
.box{{height:{H}px;display:flex;align-items:center;justify-content:center}}
.box img{{height:{H}px;filter:drop-shadow(0 14px 16px #0003)}}
.n{{font-family:MI;font-size:17px;color:#111;direction:ltr;margin-top:10px}}
.d{{margin-top:8px;background:#111;color:#fff;border-radius:30px;padding:6px 22px;font-weight:900;font-size:24px;direction:rtl}}
.d b{{color:{ac}}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:40px;background:{ac};color:#111;display:flex;align-items:center;justify-content:center;font-family:MI;font-size:13px;letter-spacing:5px}}
</style></head><body><div class="h">عمق نصب ساب اینفینیتی Primus 1270 و Reference 123WSL</div>
<div class="s">نمای کنار دو ساب ۱۲ اینچ؛ عمق نصب طبق دفترچه و صفحه رسمی اینفینیتی</div>
<div class="col c1"><div class="box"><img src="{img('primus1270_side')}"></div><div class="n">Infinity Primus 1270</div><div class="d">عمق نصب <b>۱۴۹٫۵</b> میلی متر</div></div>
<div class="col c2"><div class="box"><img src="{img('ref123wsl_side')}"></div><div class="n">Infinity Reference 123WSL</div><div class="d">عمق نصب <b>۸۲٫۵</b> میلی متر</div></div>
<div class="foot">LALEHSTORE.COM</div></body></html>"""
jobs["primus-1270-vs-reference-123wsl-mounting-depth"]=(1200,720,html)
jobs["reference-123wsl-a704-bridge-system"]=system_banner("ساب کم عمق 123WSL با آمپ ۴ کانال",
  "ساب کم عمق در باکس باریک صندوق، آمپ زیر صندلی",
  [dict(cut="ref123wsl",label="ساب کم عمق اینفینیتی",name="<bdi dir=ltr style=white-space:nowrap>Reference 123WSL</bdi><br>۴۰۰ وات RMS<br>کلید SSI روی ۴ اهم",pos="trunk"),
   dict(cut="a704",label="آمپ ۴ کانال جی بی ال",name="<bdi dir=ltr style=white-space:nowrap>Concert A704</bdi><br>بریج: ۲ × ۱۸۰ وات در ۴ اهم",pos="seat")],
  ac=ac,note="کانال ۱ و ۲ برای باندهای جلو؛ کانال ۳ و ۴ بریج شده برای ساب (۱۸۰ وات، کمتر از ۴۰۰ وات RMS ساب)")
render(jobs,OUT)
