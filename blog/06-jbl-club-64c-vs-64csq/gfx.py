import sys,os; os.environ["CUT_DIR"]="/home/claude/work6/cut"
sys.path.insert(0,"/home/claude/lalehstore-media/tools/blog")
from sysgfx import *
B="<bdi dir='ltr'>%s</bdi>"
OUT="/home/claude/lalehstore-media/blog/06-jbl-club-64c-vs-64csq/"
jobs={}
jobs["jbl-club-64c-vs-64csq-cover"]=article_cover("تفاوت Club 64C<br>و Club 64CSQ","مقایسه کامپوننت جی بی ال",["club64csq-set","club64c-set"],ac="#ff6a00")
jobs["club-64c-vs-64csq-specs"]=compare_banner("مشخصات رسمی Club 64C و Club 64CSQ",
  dict(cut="club64c-back",name="JBL Club 64C"),dict(cut="club64csq-back",name="JBL Club 64CSQ"),
  [("توان RMS / پیک (وات)",B%"70 / 210",B%"95 / 285"),("حساسیت (دسی بل)","92","93"),("پاسخ فرکانسی (هرتز)",B%"55 – 20k",B%"48 – 21k"),
   ("نقطه کراس اوور","۵٫۵ کیلوهرتز","۵ کیلوهرتز"),("جنس مخروط ووفر","پلی پروپیلن","فیبر کربن"),("مقاومت (اهم)","3","3")],ac="#ff6a00")
jobs["club-64c-vs-64csq-woofer-fs"]=compare_banner("پارامترهای ووفر از دفترچه رسمی جی بی ال",
  dict(cut="club64c-set",name="Club 64C"),dict(cut="club64csq-set",name="Club 64CSQ"),
  [("فرکانس رزونانس Fs (هرتز)","82.7","59.7"),("Qts","1.194","0.670"),("Vas (لیتر)","6.41","13.36"),
   ("سطح مخروط Sd (cm²)","132.7","132.7"),("تیوتر","جنس اعلام نشده","ابریشمی، درایو از لبه")],ac="#ff6a00")
jobs["club-64csq-a704-system"]=system_banner("کامپوننت Club 64CSQ با آمپ ۴ کانال جی بی ال",
  "ووفر در درب جلو، تیوتر بالای درب یا روی داشبورد، آمپ زیر صندلی",
  [dict(cut="club64csq-set",label="کامپوننت جی بی ال",name="<bdi dir=ltr style=white-space:nowrap>Club 64CSQ</bdi><br>۹۵ وات RMS<br>مقاومت ۳ اهم",pos="fl"),
   dict(cut="a704",label="آمپ ۴ کانال جی بی ال",name="<bdi dir=ltr style=white-space:nowrap>Concert A704</bdi><br>۴ × ۷۰ وات در ۴ اهم<br>۴ × ۹۰ وات در ۲ اهم",pos="seat")],
  ac="#ff6a00",note="دو کانال آمپ برای کامپوننت جلو؛ دو کانال دیگر برای باند عقب یا بریج برای ساب")
w,h,html=jobs["club-64csq-a704-system"]
html=html.replace("grid-template-columns:1fr 1fr","grid-template-columns:1fr").replace(".it img{width:150px",".it img{width:230px")
jobs["club-64csq-a704-system"]=(w,h,html)
render(jobs,OUT)
