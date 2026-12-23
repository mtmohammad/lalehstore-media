import os,sys; os.environ.setdefault("CUT_DIR","/tmp/claude-0/w12/cut")
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(D,'..','..','tools','blog'))
from sysgfx import *
ac="#ff6a00"
L=lambda x:f'<bdi dir=ltr>{x}</bdi>'
jobs={}
jobs["jbl-vs-infinity-cover"]=article_cover("جی بی ال یا اینفینیتی؟","مقایسه دو برند هارمن برای ماشین",["gx9638","wsl123","alpha6530"],ac=ac)
jobs["jbl-stage2-634-vs-infinity-alpha-6530"]=compare_banner("باند گرد سه راهه: دو مدل با مشخصات نزدیک",
 dict(cut="stage634",name="JBL Stage2 634"),dict(cut="alpha6530",name="Infinity Alpha 6530"),
 [("توان RMS","۴۰ وات","۴۰ وات"),("توان پیک","۲۵۰ وات","۲۹۰ وات"),("مقاومت","۴ اهم","۴ اهم"),("حساسیت در ۲٫۸۳ ولت","۹۱ دسی بل","۹۱ دسی بل"),("پاسخ فرکانسی",f"۵۵ هرتز تا ۲۰ کیلوهرتز",f"۵۵ هرتز تا ۲۰ کیلوهرتز")],ac=ac)
jobs["jbl-gx9638-vs-infinity-reference-9633ix"]=compare_banner(f"باند بیضی {L('۶×۹')}: تفاوت اصلی در مقاومت",
 dict(cut="gx9638",name="JBL GX9638"),dict(cut="ref9633",name="Infinity REF 9633ix"),
 [("توان RMS","۱۰۰ وات","۱۰۰ وات"),("مقاومت","۲٫۳ اهم","۳ اهم"),("حساسیت در ۲٫۸۳ ولت","۹۴ دسی بل","۹۴ دسی بل"),("پاسخ فرکانسی","۴۵ هرتز تا ۲۱ کیلوهرتز","۴۶ هرتز تا ۳۰ کیلوهرتز")],ac=ac)
jobs["jbl-club-ws1200-vs-infinity-reference-123wsl"]=compare_banner("ساب ۱۲ اینچ کم عمق",
 dict(cut="ws1200",name="JBL Club WS1200"),dict(cut="wsl123",name="Infinity REF 123WSL"),
 [("توان RMS","۲۵۰ وات","۴۰۰ وات"),("مقاومت","۲ یا ۴ اهم","۲ یا ۴ اهم"),("حساسیت (شرط اندازه گیری متفاوت)",f"۹۲ دسی بل {L('2.83V/1m')}",f"۸۵ دسی بل {L('1W/1m')}"),("عمق نصب","۸۳ میلی متر","۸۲٫۵ میلی متر")],ac=ac)
render(jobs,D+"/")
