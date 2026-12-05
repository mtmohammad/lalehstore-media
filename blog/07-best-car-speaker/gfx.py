import sys,os; os.environ["CUT_DIR"]="/home/claude/work7/cut"
sys.path.insert(0,"/home/claude/lalehstore-media/tools/blog")
from sysgfx import *
B="<bdi dir='ltr'>%s</bdi>"
OUT="/home/claude/lalehstore-media/blog/07-best-car-speaker/"
jobs={}
jobs["best-car-speaker-1405-cover"]=article_cover("بهترین باند ماشین<br>گرد و بیضی","راهنمای انتخاب ۱۴۰۵",["ref9633ix","stadium62f","ps1797"],ac="#ff6a00")
jobs["jbl-stadium-62f-vs-kenwood-ps1797"]=compare_banner("باند بدون آمپ یا باند آمپ خور؟",
  dict(cut="stadium62f",name="JBL Stadium 62F"),dict(cut="ps1797",name="Kenwood KFC-PS1797"),
  [("توان RMS (وات)","85","100"),("مقاومت (اهم)","3","4"),("حساسیت (دسی بل)",B%"93 @2.83V",B%"88 @1W/1m"),
   ("پاسخ فرکانسی (هرتز)",B%"45 – 40k",B%"73 – 18k"),("مناسب برای","پخش، بدون آمپ","آمپلی فایر")],ac="#ff6a00")
jobs["infinity-9633ix-vs-jbl-stage1-9631"]=compare_banner("باند بیضی ۶×۹: حساسیت ۹۴ یا ۸۹ دسی بل؟",
  dict(cut="ref9633ix",name="Infinity REF 9633ix"),dict(cut="stage1-9631",name="JBL Stage1 9631"),
  [("توان RMS (وات)","100","60"),("مقاومت (اهم)","3","4"),("حساسیت (دسی بل)","94","89"),
   ("پاسخ فرکانسی (هرتز)",B%"46 – 30k",B%"50 – 21k"),("مناسب برای","پخش یا آمپ","آمپلی فایر")],ac="#c9a227")
jobs["speaker-system-door-deck-no-amp"]=system_banner("سیستم بدون آمپ: باند گرد درب و بیضی طاقچه",
  "هر دو ۳ اهم با حساسیت بالا؛ مستقیم به پخش ماشین",
  [dict(cut="stadium62f",label="باند گرد درب جلو",name="<bdi dir=ltr style=white-space:nowrap>JBL Stadium 62F</bdi><br>۳ اهم، ۹۳ دسی بل",pos="fl"),
   dict(cut="ref9633ix",label="باند بیضی طاقچه عقب",name="<bdi dir=ltr style=white-space:nowrap>Infinity REF 9633ix</bdi><br>۳ اهم، ۹۴ دسی بل",pos="deck")],
  ac="#ff6a00",note="اگر بعداً آمپ ۴ کانال اضافه کنید، همین دو جفت باند به چهار کانال آن وصل می‌شوند")
w,h,html=jobs["speaker-system-door-deck-no-amp"]
html=html.replace("grid-template-columns:1fr 1fr","grid-template-columns:1fr").replace(".it img{width:150px",".it img{width:230px")
jobs["speaker-system-door-deck-no-amp"]=(w,h,html)
render(jobs,OUT)
