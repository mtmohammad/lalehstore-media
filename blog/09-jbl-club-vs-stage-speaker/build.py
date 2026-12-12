# builds article.html for blog 09
import re, urllib.parse
D='/home/claude/lalehstore-media/blog/09-jbl-club-vs-stage-speaker/'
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
G='گرد ۱۶٫۵ سانت'; E='بیضی <bdi dir="ltr">6×9</bdi>'
t1=table(["مدل","سری","نوع","توان RMS (وات)","مقاومت (اهم)","حساسیت (دسی بل)"],[
 [f"جی بی ال<br>{bd('Club 64SQ')}","Club SQ",f"{G}<br><small>۲ راهه</small>","75","3","93"],
 [f"جی بی ال<br>{bd('Club 6520')}","Club",f"{G}<br><small>۲ راهه</small>","50","3","92"],
 [f"جی بی ال<br>{bd('Stage2 634')}","Stage2",f"{G}<br><small>۳ راهه</small>","40","4","91"],
 [f"جی بی ال<br>{bd('Stage3 9637')}","Stage3",f"{E}<br><small>۳ راهه</small>","75","3","93"],
 [f"جی بی ال<br>{bd('Stage1 9631')}","Stage1",f"{E}<br><small>۳ راهه</small>","60","4","89"],
 [f"اینفینیتی<br>{bd('Alpha 6530')}","Alpha",f"{G}<br><small>۳ راهه</small>","40","4","91"],
 [f"اینفینیتی<br>{bd('REF 9633ix')}","Reference",f"{E}<br><small>۳ راهه</small>","100","3","94"],
])
t2=table(["گروه","سری جی بی ال","سری اینفینیتی","ویژگی مشترک در برگه رسمی"],[
 ["باند ۴ اهم","Stage1، Stage2","Alpha","ووفر پلی پروپیلن، تیوتر گنبدی"],
 ["باند ۳ اهم","Stage3، Club، Club SQ","Reference","مخروط Plus One"],
])
s=open(D+'article.src.html').read().replace('{{TABLE1}}',t1).replace('{{TABLE2}}',t2).replace('{{J}}',J)
s=s.replace('{{HUB}}','https://lalehstore.com/'+urllib.parse.quote('برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران')+'/')
open(D+'article.html','w').write(s)
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); txt=re.sub(r'<[^>]+>',' ',t)
print('words',len(txt.split()))
print('banned',re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|1405|میلیون|—|پرفروش|محبوب|فوق العاده|بی نظیر|لازم به ذکر|امروزه|قطعاً|بدون شک|رسمی جی بی ال',s))
print('links int',len(re.findall(r'href="https://lalehstore',s)),'ext', len(re.findall(r'href="https://(?!lalehstore)',s)))
print('kw first 100:', 'تفاوت Club و Stage جی بی ال' in ' '.join(txt.split()[:100]))
hr=re.findall(r'href="([^"]+)"',s); import collections; print([k for k,v in collections.Counter(hr).items() if v>1])
