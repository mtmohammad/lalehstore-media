import sys,os; os.environ["CUT_DIR"]="/tmp/claude-0/w11/cut"
sys.path.insert(0,"/home/claude/lalehstore-media/tools/blog")
from sysgfx import *
OUT="/home/claude/lalehstore-media/blog/11-best-oval-car-speaker/"
ac="#ff6a00"
jobs={}
jobs["best-oval-car-speaker-cover"]=article_cover(
  "بهترین باند بیضی ماشین",
  "جی بی ال، اینفینیتی و کاروزریا؛ با آمپ و بدون آمپ",["ref9633","gx9638","crx6986"],ac=ac)

# 1) sensitivity / impedance cards
cards=[("gx9638","JBL GX9638","94","2.3","100","۲٫۸۳ ولت"),
       ("ref9633","Infinity Reference 9633ix","94","3","100","۲٫۸۳ ولت"),
       ("kappa693","Infinity Kappa 693M","94","3","120","شرط ذکر نشده"),
       ("stage9631","JBL Stage1 9631","89","4","60","۲٫۸۳ ولت")]
ch="".join(f"""<div class="c"><img src="{img(c)}"><div class="n">{n}</div>
<div class="r"><span>حساسیت</span><b>{db} <i>دسی بل</i></b></div><div class="sm">{cond}</div>
<div class="r"><span>مقاومت</span><b>{oh} <i>اهم</i></b></div>
<div class="r"><span>توان RMS</span><b>{w} <i>وات</i></b></div></div>""" for c,n,db,oh,w,cond in cards)
html=f"""<html><head><style>{FONTS}
body{{width:1200px;height:720px;background:linear-gradient(135deg,#f7f8fa,#e9edf2)}}
.h{{position:absolute;top:24px;left:0;right:0;text-align:center;direction:rtl;font-weight:900;font-size:32px;color:#111}}
.s{{position:absolute;top:76px;left:0;right:0;text-align:center;direction:rtl;font-weight:500;font-size:18px;color:#555}}
.g{{position:absolute;top:122px;left:40px;right:40px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;direction:rtl}}
.c{{background:#fff;border-radius:18px;box-shadow:0 6px 18px #0000001a;padding:14px 16px;height:500px;display:flex;flex-direction:column;align-items:center}}
.c img{{width:230px;height:170px;object-fit:contain;filter:drop-shadow(0 10px 10px #0003)}}
.n{{font-family:MI;font-size:13px;color:#111;direction:ltr;margin:10px 0 12px;text-align:center;height:36px}}
.r{{width:100%;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #e6e6e6;padding:10px 2px;direction:rtl}}
.r span{{font-weight:700;font-size:17px;color:#444}} .r b{{font-weight:900;font-size:26px;color:#111;direction:rtl}} .r b i{{font-style:normal;font-size:15px;font-weight:500;color:#666}}
.sm{{width:100%;text-align:left;font-size:13px;color:#888;margin-top:-6px;margin-bottom:4px;direction:rtl}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:46px;background:{ac};color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 40px;direction:rtl}}
.foot b{{font-size:16px}} .foot s{{text-decoration:none;font-family:MI;font-size:13px;letter-spacing:5px;direction:ltr}}
</style></head><body><div class="h">باند بیضی بدون آمپ: حساسیت و اهم را ببینید</div>
<div class="s">حساسیت بالاتر و اهم کمتر یعنی صدای بلندتر با همان پخش ماشین</div>
<div class="g">{ch}</div>
<div class="foot"><b>منبع: برگه مشخصات JBL، صفحه پشتیبانی هارمن و صفحه محصول لاله استور</b><s>LALEHSTORE.COM</s></div></body></html>"""
jobs["oval-speaker-sensitivity-impedance"]=(1200,720,html)

# 2) mounting depth + cutout + ring
deps=[("stage9631","JBL Stage1 9631","۷۶","۲۱۳ × ۱۴۳"),
      ("ref9633","Infinity Reference 9633ix","۷۷٫۸","۲۱۴٫۶ × ۱۴۴٫۶"),
      ("kappa693","Infinity Kappa 693M","۸۰٫۱","۲۲۰ × ۱۴۷")]
dc="".join(f"""<div class="c"><img src="{img(c)}"><div class="n">{n}</div>
<div class="r"><span>عمق نصب</span><b>{d} <i>میلی متر</i></b></div>
<div class="r"><span>ابعاد برش</span><b class="m"><bdi dir=ltr>{cu}</bdi> <i>میلی متر</i></b></div></div>""" for c,n,d,cu in deps)
html2=f"""<html><head><style>{FONTS}
body{{width:1200px;height:720px;background:linear-gradient(135deg,#f7f8fa,#e9edf2)}}
.h{{position:absolute;top:24px;left:0;right:0;text-align:center;direction:rtl;font-weight:900;font-size:32px;color:#111}}
.s{{position:absolute;top:76px;left:0;right:0;text-align:center;direction:rtl;font-weight:500;font-size:18px;color:#555}}
.g{{position:absolute;top:122px;right:40px;width:840px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;direction:rtl}}
.c{{background:#fff;border-radius:18px;box-shadow:0 6px 18px #0000001a;padding:14px;height:390px;display:flex;flex-direction:column;align-items:center}}
.c img{{width:220px;height:160px;object-fit:contain;filter:drop-shadow(0 10px 10px #0003)}}
.n{{font-family:MI;font-size:12px;color:#111;direction:ltr;margin:10px 0;text-align:center;height:32px}}
.r{{width:100%;display:flex;flex-direction:column;align-items:center;border-top:1px solid #e6e6e6;padding:10px 0;direction:rtl}}
.r span{{font-weight:700;font-size:15px;color:#555}} .r b{{font-weight:900;font-size:26px;color:#111}} .r b.m{{font-size:21px}} .r b i{{font-style:normal;font-size:14px;font-weight:500;color:#666}}
.ring{{position:absolute;top:122px;left:40px;width:280px;height:390px;background:#fff;border:3px solid {ac};border-radius:18px;padding:16px;display:flex;flex-direction:column;align-items:center;direction:rtl;color:#222}}
.ring img{{width:230px;height:170px;object-fit:contain;filter:drop-shadow(0 10px 10px #0003)}}
.ring b{{font-weight:900;font-size:22px;margin-top:12px;color:{ac}}} .ring p{{font-weight:500;font-size:16px;line-height:1.7;text-align:center;margin-top:8px}}
.note{{position:absolute;top:530px;left:40px;right:40px;direction:rtl;text-align:center;font-weight:700;font-size:19px;color:#222;line-height:1.8}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:46px;background:#111;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 40px;direction:rtl}}
.foot b{{font-size:16px}} .foot s{{text-decoration:none;font-family:MI;font-size:13px;letter-spacing:5px;direction:ltr}}
</style></head><body><div class="h">عمق نصب و ابعاد برش باندهای بیضی <bdi dir=ltr>۶×۹</bdi></div>
<div class="s">قبل از خرید، این دو عدد را با جای باند در طاقچه عقب مقایسه کنید</div>
<div class="g">{dc}</div>
<div class="ring"><img src="{img('ring')}"><b>رینگ باند بیضی <bdi dir=ltr>۶×۹</bdi></b><p>قاب پلاستیکی با دیواره بلند برای عمق نصب بیشتر؛ برای هر باند یک عدد</p></div>
<div class="note">Kappa 693M برش بزرگ تری می‌خواهد؛ اگر سوراخ طاقچه با باند جدید جور نیست، رینگ کمک می‌کند.</div>
<div class="foot"><b>منبع: صفحه محصول در لاله استور</b><s>LALEHSTORE.COM</s></div></body></html>"""
jobs["oval-speaker-mounting-depth-ring"]=(1200,720,html2)

# 3) system
jobs["ref-9633ix-a704-rear-deck-system"]=system_banner("باند بیضی عقب با آمپ ۴ کانال",
  "باند ۳ اهم روی طاقچه عقب، آمپ زیر صندلی",
  [dict(cut="ref9633",label="باند بیضی اینفینیتی",name="<bdi dir=ltr style=white-space:nowrap>Reference 9633ix</bdi><br>۱۰۰ وات RMS<br>مقاومت ۳ اهم",pos="deck"),
   dict(cut="a704",label="آمپ ۴ کانال جی بی ال",name="<bdi dir=ltr style=white-space:nowrap>Concert A704</bdi><br>۴ اهم: ۷۰ وات RMS<br>۲ اهم: ۹۰ وات RMS",pos="seat")],
  ac=ac,note="کانال ۱ و ۲ برای باندهای جلو؛ کانال ۳ و ۴ برای باند بیضی عقب (۳ اهم: بین ۷۰ و ۹۰ وات)")
render(jobs,OUT)
