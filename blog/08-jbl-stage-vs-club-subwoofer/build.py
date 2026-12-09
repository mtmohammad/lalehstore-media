# builds article.html for blog 08
import re, urllib.parse
D='/home/claude/lalehstore-media/blog/08-jbl-stage-vs-club-subwoofer/'
J='style="text-align:justify;text-justify:inter-word"'
B='padding:8px 10px;vertical-align:middle;border-bottom:1px solid #e3e3e3'
TH=f'style="{B};text-align:center;white-space:nowrap;background:#f4f4f4;font-weight:700"'
TH1=f'style="{B};text-align:right;white-space:normal;min-width:120px;max-width:170px;background:#f4f4f4;font-weight:700"'
TD=f'style="{B};text-align:center;white-space:nowrap"'
TD1=f'style="{B};text-align:right;white-space:normal;min-width:120px;max-width:170px"'
def bd(x): return f'<bdi dir="ltr" style="white-space:nowrap">{x}</bdi>'
def table(head, rows):
    h=f'<th {TH1}>{head[0]}</th>'+''.join(f'<th {TH}>{x}</th>' for x in head[1:])
    b=''.join('<tr>'+f'<td {TD1}>{r[0]}</td>'+''.join(f'<td {TD}>{x}</td>' for x in r[1:])+'</tr>\n' for r in rows)
    return f'''<div class="ls-table-scroll" style="overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;margin:0 0 1.5em">
<table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0">
<thead><tr>{h}</tr></thead>
<tbody>
{b}</tbody>
</table>
</div>'''
t1=table(["مشخصه",f"جی بی ال<br>{bd('Stage 122')}",f"جی بی ال<br>{bd('Club WS1200')}"],[
 ["سایز (اینچ)","12","12"],
 ["توان RMS (وات)","250","250"],
 ["توان پیک (وات)","1000","1000"],
 ["مقاومت (اهم)","4","2 یا 4<br><small>کلید SSI</small>"],
 ["حساسیت (دسی بل)","91","92"],
 ["پاسخ فرکانسی (هرتز)","34 تا 200","27 تا 175"],
 ["عمق نصب (میلی متر)","151<br><small>صفحه محصول</small>","83"],
 ["نوع","معمولی","کم عمق"],
])
t2=table(["مشخصه",f"اینفینیتی<br>{bd('Alpha 121W')}",f"اینفینیتی<br>{bd('Primus 1270')}",f"اینفینیتی<br>{bd('Reference 123WSL')}"],[
 ["توان RMS (وات)","250","300","400"],
 ["حداکثر توان (وات)","1800","1200","1200"],
 ["مقاومت (اهم)","4","4","2 یا 4"],
 ["حساسیت (دسی بل)","90","91","85"],
 ["پاسخ فرکانسی (هرتز)","35 تا 200","35 تا 200","30 تا 500"],
 ["عمق نصب (میلی متر)","ثبت نشده","ثبت نشده","82.5"],
])
s=open(D+'article.src.html').read().replace('{{TABLE1}}',t1).replace('{{TABLE2}}',t2).replace('{{J}}',J)
hub='https://lalehstore.com/برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران/'
s=s.replace(hub,'https://lalehstore.com/'+urllib.parse.quote('برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران')+'/')
open(D+'article.html','w').write(s)
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); txt=re.sub(r'<[^>]+>',' ',t)
print('words',len(txt.split()))
print('banned',re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|1405|هزار|میلیون|—|پرفروش|محبوب|فوق العاده|بی نظیر|لازم به ذکر|امروزه|قطعاً|بدون شک',s))
print('links',len(re.findall(r'href="https://lalehstore',s)), len(re.findall(r'href="https://(?!lalehstore)',s)))
print('kw first 100:', 'تفاوت ساب Stage و Club' in ' '.join(txt.split()[:100]))
