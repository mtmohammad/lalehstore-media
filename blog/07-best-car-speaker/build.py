# builds article.html for blog 07 (table rows generated)
J='style="text-align:justify;text-justify:inter-word"'
TH='style="padding:8px 10px;text-align:center;vertical-align:middle;white-space:nowrap;border-bottom:1px solid #e3e3e3;background:#f4f4f4;font-weight:700"'
TH1='style="padding:8px 10px;text-align:right;vertical-align:middle;white-space:normal;min-width:120px;max-width:170px;border-bottom:1px solid #e3e3e3;background:#f4f4f4;font-weight:700"'
TD='style="padding:8px 10px;text-align:center;vertical-align:middle;white-space:nowrap;border-bottom:1px solid #e3e3e3"'
TD1='style="padding:8px 10px;text-align:right;vertical-align:middle;white-space:normal;min-width:120px;max-width:170px;border-bottom:1px solid #e3e3e3"'
def bd(x): return f'<bdi dir="ltr" style="white-space:nowrap">{x}</bdi>'
rows=[ # fa, model, note, size, rms, ohm, sens
 ("جی بی ال","Stadium 62F","گرد ۲ راهه","16.5","85","3","93"),
 ("جی بی ال","Club 64SQ","گرد ۲ راهه","16.5","75","3","93"),
 ("جی بی ال","Club 6520","گرد ۲ راهه","16.5","50","3","92"),
 ("جی بی ال","Stage2 634","گرد ۳ راهه","16.5","40","4","91"),
 ("اینفینیتی","Alpha 6530","گرد ۳ راهه","16.5","40","4","91"),
 ("کنوود","KFC-PS1797","گرد ۲ راهه","17","100","4","88"),
 ("اینفینیتی","REF 9633ix","بیضی ۳ راهه","6×9","100","3","94"),
 ("جی بی ال","GX9638","بیضی ۳ راهه","6×9","100","2.3","94"),
 ("جی بی ال","Stage3 9637","بیضی ۳ راهه","6×9","75","3","93"),
 ("جی بی ال","Stage1 9631","بیضی ۳ راهه","6×9","60","4","89"),
]
tr="".join(f'<tr><td {TD1}>{fa}<br>{bd(m)}<br><small>{n}</small></td><td {TD}>{s}</td><td {TD}>{r}</td><td {TD}>{o}</td><td {TD}>{se}{"<br><small>1W/1m</small>" if m=="KFC-PS1797" else ""}</td></tr>\n' for fa,m,n,s,r,o,se in rows)
table=f'''<div class="ls-table-scroll" style="overflow:auto;-webkit-overflow-scrolling:touch;max-width:100%;margin:0 0 1.5em">
<table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0">
<thead><tr><th {TH1}>مدل</th><th {TH}>سایز (سانت / اینچ)</th><th {TH}>توان RMS (وات)</th><th {TH}>مقاومت (اهم)</th><th {TH}>حساسیت (دسی بل)</th></tr></thead>
<tbody>
{tr}</tbody>
</table>
</div>'''
s=open('/home/claude/work7/article.src.html').read().replace('{{TABLE}}',table).replace('{{J}}',J)
open('/home/claude/lalehstore-media/blog/07-best-car-speaker/article.html','w').write(s)
import re
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); print('words',len(re.sub(r'<[^>]+>',' ',t).split()))
print(re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|1405|هزار|میلیون|—|پرفروش|محبوب',s))
