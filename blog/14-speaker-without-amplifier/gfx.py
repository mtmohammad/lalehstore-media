import os,sys; os.environ.setdefault("CUT_DIR","/tmp/claude-0/w14/cut")
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(D,'..','..','tools','blog'))
from sysgfx import *
ac="#ff6a00"
L=lambda x:f'<bdi dir=ltr style=white-space:nowrap>{x}</bdi>'
N=lambda x:f'<span style=white-space:nowrap;display:inline>{x}</span>'
jobs={}
jobs["speaker-without-amplifier-cover"]=article_cover("باند بدون آمپلی؛ کدام باند با پخش ماشین کار می‌کند؟","حساسیت، اهم و سایز",["club64sq","ref9633","s720"],ac=ac)
jobs["head-unit-speaker-no-amp-system"]=system_banner("سیستم بدون آمپ: باند مستقیم روی پخش",
  "هر باند به یکی از ۴ خروجی بلندگوی پخش وصل می‌شود",
  [dict(cut="s720",label="پخش پایونیر",name=f"{L('DEH-S720DAB')}<br>{L('50W x 4')}",pos="dash"),
   dict(cut="club64sq",label="باند درب جلو",name=f"{L('Club 64SQ')}<br>{N('۹۳ دسی بل')}<br>{N('۳ اهم')}",pos="fl"),
   dict(cut="ref9633",label="باند طاقچه عقب",name=f"{L('Reference 9633ix')}<br>{N('۹۴ دسی بل')}<br>{N('۳ اهم')}",pos="deck")],
  ac=ac,note="بدون آمپ، حساسیت بالاتر یعنی صدای بلندتر با همان خروجی پخش")
# info graphic
cards=[("50W x 4","عدد روی پنل پخش","توان حداکثر است، نه توان پیوسته"),
       ("22W x 4","توان پیوسته در ۴ اهم","دفترچه رسمی پایونیر<br><bdi dir=ltr style=white-space:nowrap>DEH-S410DAB</bdi>"),
       ("+3 dB","حساسیت بیشتر","برای همان بلندی صدا، تقریباً نصف توان"),
       ("94 / 89 dB","اختلاف ۵ دسی بل","حدود یک سوم توان برای همان صدا")]
ch="".join(f'<div class="c"><b>{a}</b><span>{b}</span><p>{c}</p></div>' for a,b,c in cards)
html=f"""<html><head><style>{FONTS}
body{{width:1200px;height:600px;background:radial-gradient(ellipse at 30% 50%,#2b2c30 0,#111 62%,#050506 100%)}}
.h{{position:absolute;top:34px;right:60px;left:60px;direction:rtl;text-align:right;color:#fff;font-weight:900;font-size:38px}}
.h i{{font-style:normal;color:{ac}}}
.s{{position:absolute;top:96px;right:60px;left:60px;direction:rtl;text-align:right;color:#c9c9cc;font-weight:500;font-size:20px}}
.g{{position:absolute;top:160px;left:60px;right:60px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;direction:rtl}}
.c{{border:1.5px solid #ffffff3a;border-radius:16px;background:#ffffff0d;padding:22px 16px;height:300px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.c b{{font-family:MI;font-size:26px;color:{ac};direction:ltr;margin-top:18px}}
.c span{{color:#fff;font-weight:900;font-size:21px;margin-top:30px}}
.c p{{color:#c9c9cc;font-weight:500;font-size:17px;margin-top:16px;line-height:1.7}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:58px;background:{ac};display:flex;align-items:center;justify-content:space-between;padding:0 60px;direction:rtl;color:#fff}}
.foot .w{{font-weight:700;font-size:19px}} .foot .s2{{font-family:MI;font-size:14px;letter-spacing:5px;direction:ltr}}
</style></head><body><div class="h">پخش ماشین <i>چند وات</i> به باند می‌دهد؟</div>
<div class="s">برای باند بدون آمپلی، توان پیوسته پخش و حساسیت باند را ببینید</div>
<div class="g">{ch}</div>
<div class="foot"><span class="w">منبع: دفترچه رسمی پایونیر؛ محاسبه حساسیت: ۱۰ به توان ۰٫۵ ≈ ۳٫۲</span><span class="s2">LALEHSTORE.COM</span></div></body></html>"""
jobs["speaker-sensitivity-ohm-head-unit"]=(1200,600,html)
jobs["jbl-club-64sq-vs-infinity-alpha-6530"]=compare_banner("باند درب جلو بدون آمپ: ۳ اهم یا ۴ اهم؟",
  dict(cut="club64sq",name="JBL Club 64SQ"),dict(cut="alpha6530",name="Infinity Alpha 6530"),
  [("مقاومت","۳ اهم","۴ اهم"),("حساسیت (۲٫۸۳ ولت)","۹۳ دسی بل","۹۱ دسی بل"),("توان RMS","۷۵ وات","۴۰ وات"),
   ("نوع","گرد دو راهه","گرد سه راهه (3Way)"),("محدوده ۴ تا ۸ اهم پایونیر","پایین تر از محدوده","داخل محدوده")],ac=ac)
render(jobs,D+"/")
