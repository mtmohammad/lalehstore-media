import os,sys; os.environ.setdefault("CUT_DIR","/tmp/claude-0/w13/cut")
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(D,'..','..','tools','blog'))
from sysgfx import *
ac="#ff6a00"
jobs={}
jobs["jbl-infinity-original-speaker-cover"]=article_cover("باند جی بی ال و اینفینیتی اصل","فروشنده مجاز، گارانتی، برچسب",["alpha6530back","stage634","gx9638r"],ac=ac)
jobs["infinity-alpha-6530-magnet-label"]=product_banner("infinity","ALPHA 6530",
 "برچسب پشت مگنت را با <b>برگه رسمی</b> بسنجید",
 [("40Wrms","توان RMS روی برچسب"),("290W PEAK","توان پیک روی برچسب"),("40 / 290","همان اعداد برگه رسمی Alpha")],
 "alpha6530back","عکس پشت بلندگو از صفحه محصول اینفینیتی Alpha 6530")
jobs["jbl-stage2-634-official-specs"]=product_banner("jbl","STAGE2 634",
 "مشخصات رسمی برای <b>مقایسه با جعبه</b>",
 [("40W","توان RMS"),("4Ω","مقاومت"),("91dB","حساسیت در ۲٫۸۳ ولت"),("55Hz-20kHz","پاسخ فرکانسی")],
 "stage634","طبق دفترچه رسمی سری Stage2 جی بی ال")
jobs["jbl-gx9638-official-specs"]=product_banner("jbl","GX9638",
 "مقاومت این باند بیضی <b>۲٫۳ اهم</b> است، نه ۴ اهم",
 [("100W","توان RMS"),("2.3Ω","مقاومت"),("94dB","حساسیت در ۲٫۸۳ ولت"),("45Hz-21kHz","پاسخ فرکانسی")],
 "gx9638r","طبق برگه رسمی سری GX جی بی ال")
render(jobs,D+"/")
