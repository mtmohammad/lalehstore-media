# builds article.html for blog 10
import re, urllib.parse, collections
D='/home/claude/lalehstore-media/blog/10-infinity-primus-1270-vs-reference-123wsl/'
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
t1=table(["مشخصه",f"اینفینیتی<br>{bd('Primus 1270')}",f"اینفینیتی<br>{bd('Reference 123WSL')}"],[
 ["توان RMS (وات)","300","400"],
 ["حداکثر توان (وات)","1200","1200"],
 ["مقاومت (اهم)","4","2 یا 4<br><small>کلید SSI</small>"],
 ["حساسیت (دسی بل)","91<br><small>در ۲٫۸۳ ولت</small>","85<br><small>۱ وات، ۱ متر</small>"],
 ["پاسخ فرکانسی (هرتز)","۳۵ تا ۲۰۰","۳۰ تا ۵۰۰<br><small>افت ۶ دسی بل</small>"],
 ["قطر کویل (اینچ)","2","2"],
 ["عمق نصب (میلی متر)","149.5","82.5<br><small>کم عمق</small>"],
 ["قطر برش (میلی متر)","278.5","279.04"],
 ["جنس مخروط","پلی پروپیلن","آلومینیوم"],
])
s=open(D+'article.src.html').read().replace('{{TABLE1}}',t1).replace('{{J}}',J)
s=s.replace('{{HUB}}','https://lalehstore.com/'+urllib.parse.quote('برچسب-محصولات/نمایندگی-اینفینیتی-در-ایران')+'/')
open(D+'article.html','w').write(s)
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); body=t.split('<h2>مقالات مرتبط</h2>')[0]; txt=re.sub(r'<[^>]+>',' ',t)
print('words',len(txt.split()))
print('banned',re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|1405|میلیون|—|پرفروش|محبوب|فوق العاده|بی نظیر|لازم به ذکر|امروزه|قطعاً|بدون شک|رسمی اینفینیتی',s))
print('links int',len(re.findall(r'href="https://lalehstore',body)),'ext', len(re.findall(r'href="https://(?!lalehstore)',body)))
print('kw first 100:', 'ساب اینفینیتی' in ' '.join(txt.split()[:100]), 'رفرنس' in ' '.join(txt.split()[:100]))
hr=re.findall(r'href="([^"]+)"',body); print('dup',[k for k,v in collections.Counter(hr).items() if v>1])
print('zwnj words', sorted(set(w for w in re.findall(r'\S*‌\S*',txt) if not re.match(r'^(می‌|.*‌ها)',w))))
