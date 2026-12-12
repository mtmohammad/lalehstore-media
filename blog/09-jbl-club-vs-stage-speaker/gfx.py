# graphics for blog 09 (cutouts from lalehstore product photos, see review.md)
import sys,os; os.environ["CUT_DIR"]="/tmp/claude-0/w9/cut"
sys.path.insert(0,"/home/claude/lalehstore-media/tools/blog")
from sysgfx import *
B="<bdi dir='ltr'>%s</bdi>"
OUT="/home/claude/lalehstore-media/blog/09-jbl-club-vs-stage-speaker/"
jobs={}
jobs["jbl-club-vs-stage-speaker-cover"]=article_cover("تفاوت سری <bdi dir='ltr'>Club</bdi> و <bdi dir='ltr'>Stage</bdi><br>باند جی بی ال","و سری Alpha و Reference اینفینیتی",["club64sq","ref9633ix","stage2634"],ac="#ff6a00")
# four series cards
cols=[("stage2634","JBL","Stage2","Stage2 634",["4","PEI گنبدی","پلی پروپیلن"]),
      ("club6520","JBL","Club","Club 6520",["3","PEI گنبدی","پلی پروپیلن Plus One"]),
      ("alpha6530","INFINITY","Alpha","Alpha 6530",["4","PEI گنبدی","پلی پروپیلن تزریقی"]),
      ("ref9633ix","INFINITY","Reference","REF 9633ix",["3","پارچه ای، تحریک از لبه","Plus One"])]
labels=["مقاومت (اهم)","تیوتر","مخروط ووفر"]
cards=""
for c,br_,ser,mod,vals in cols:
    acc="#ff6a00" if br_=="JBL" else "#c9a227"
    cards+=(f'<div class="c"><div class="tag" style="background:{acc}">{br_}</div><img src="{img(c)}"><b>{ser}</b><small>{mod}</small>'
            +"".join(f'<div class="r"><span>{l}</span><i>{v}</i></div>' for l,v in zip(labels,vals))+'</div>')
html=f"""<html><head><style>{FONTS}
body{{width:1200px;height:720px;background:#fff}}
.h{{position:absolute;top:22px;left:0;right:0;text-align:center;direction:rtl;font-weight:900;font-size:31px;color:#111}}
.s{{position:absolute;top:72px;left:0;right:0;text-align:center;direction:rtl;font-weight:500;font-size:18px;color:#555}}
.w{{position:absolute;top:116px;left:36px;right:36px;display:flex;gap:16px;direction:rtl}}
.c{{position:relative;flex:1;background:#f4f5f7;border-radius:18px;padding:14px 12px;display:flex;flex-direction:column;align-items:center}}
.tag{{position:absolute;top:12px;right:12px;color:#111;font-family:MI;font-size:11px;letter-spacing:2px;padding:4px 10px;border-radius:12px}}
.c img{{width:200px;height:170px;object-fit:contain;filter:drop-shadow(0 10px 12px #0003);margin-top:18px}}
.c b{{font-family:MI;font-size:22px;color:#111;margin-top:8px}}
.c small{{font-family:MI;font-size:12px;color:#666;margin:2px 0 6px;direction:ltr}}
.r{{width:100%;background:#fff;border-radius:10px;padding:7px 10px;margin-top:8px;direction:rtl;text-align:center}}
.r span{{display:block;font-weight:500;font-size:14px;color:#666}} .r i{{display:block;font-style:normal;font-weight:900;font-size:18px;color:#111;margin-top:2px}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:40px;background:#111;color:#fff;display:flex;align-items:center;justify-content:center;font-family:MI;font-size:13px;letter-spacing:5px}}
</style></head><body><div class="h">چهار سری باند ماشین جی بی ال و اینفینیتی</div>
<div class="s">مشخصات از برگه رسمی هر سری؛ مدل نمونه زیر نام هر سری آمده است</div>
<div class="w">{cards}</div><div class="foot">LALEHSTORE.COM</div></body></html>"""
jobs["jbl-infinity-speaker-series-club-stage-alpha-reference"]=(1200,720,html)
jobs["jbl-club-64sq-vs-stage2-634-specs"]=compare_banner("مشخصات رسمی باند جی بی ال Club 64SQ و Stage2 634",
  dict(cut="club64sq",name="JBL Club 64SQ"),dict(cut="stage2634",name="JBL Stage2 634"),
  [("توان RMS / پیک (وات)",B%"75 / 225",B%"40 / 250"),("مقاومت (اهم)","3","4"),
   ("حساسیت در ۲٫۸۳ ولت (دسی بل)","93","91"),("پاسخ فرکانسی (هرتز)","۴۸ تا ۲۱ هزار","۵۵ تا ۲۰ هزار"),
   ("نوع","دو راهه (2Way)","سه راهه (3Way)")],ac="#ff6a00")
jobs["club-64sq-ref-9633ix-a704-system"]=system_banner("باند Club 64SQ و REF 9633ix با آمپ ۴ کانال",
  "درب جلو جی بی ال، طاقچه عقب اینفینیتی؛ هر دو ۳ اهم",
  [dict(cut="club64sq",label="باند درب جلو",name="<bdi dir=ltr style=white-space:nowrap>JBL Club 64SQ</bdi><br><nobr>۷۵ وات RMS</nobr><br>۳ اهم",pos="fl"),
   dict(cut="ref9633ix",label="باند طاقچه عقب",name="<bdi dir=ltr style=white-space:nowrap>Infinity REF 9633ix</bdi><br><nobr>۱۰۰ وات RMS</nobr><br>۳ اهم",pos="deck"),
   dict(cut="a704",label="آمپ ۴ کانال",name="<bdi dir=ltr style=white-space:nowrap>Concert A704</bdi><br><nobr>۴ × ۷۰ وات در ۴ اهم</nobr><br><nobr>۴ × ۹۰ وات در ۲ اهم</nobr>",pos="seat")],
  ac="#ff6a00",note="کانال ۱ و ۲ برای درب جلو، کانال ۳ و ۴ برای طاقچه عقب. آمپ در ۲ اهم توان اعلام شده دارد، پس بار ۳ اهم برایش مشکلی ندارد.")
render(jobs,OUT)
