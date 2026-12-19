# builds article.html for blog 11 (best oval car speaker)
import re, urllib.parse, collections
D='/home/claude/lalehstore-media/blog/11-best-oval-car-speaker/'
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
t1=table(["مدل","توان RMS (وات)","مقاومت (اهم)","حساسیت (دسی بل)","پاسخ فرکانسی (هرتز)","عمق نصب (میلی متر)"],[
 [f"جی بی ال<br>{bd('GX9638')}","100","2.3","94","۴۵ تا ۲۱ هزار","-"],
 [f"اینفینیتی<br>{bd('Reference 9633ix')}","100","3","94","۴۶ تا ۳۰ هزار","77.8"],
 [f"اینفینیتی<br>{bd('Kappa 693M')}","120","3","94<br><small>شرط ذکر نشده</small>","۳۵ تا ۴۰ هزار","80.1"],
 [f"اینفینیتی<br>{bd('Primus 693M')}","60","3","93<br><small>شرط ذکر نشده</small>","۵۰ تا ۲۰ هزار","-"],
 [f"جی بی ال<br>{bd('Stage1 9631')}","60","4","89","۵۰ تا ۲۱ هزار","76"],
 [f"کنوود<br>{bd('KFC-HQR710EX')}<br><small>بیضی <bdi dir=ltr>۷×۱۰</bdi></small>","155","3","97<br><small>در ۱ وات</small>","۶۳ تا ۲۳ هزار","88"],
])
P={  # token -> (latin code, product url or None)
 'GX9638':('GX9638','https://lalehstore.com/jbl-gx9638/'),
 'REF9633':('Reference 9633ix','https://lalehstore.com/infinity-reference-9633ix/'),
 'KAPPA':('Kappa 693M','https://lalehstore.com/infinity-kappa-693m/'),
 'K710':('710EX','https://lalehstore.com/%d8%a8%d8%a7%d9%86%d8%af-%da%a9%d9%86%d9%88%d9%88%d8%af-710ex/'),
 'PRIMUS':('Primus 693M',None),'S9631':('Stage1 9631',None),
 'CRX6986':('CRX-6986',None),'CRX6970':('CRX-6970',None),'CRX6946':('CRX-6946',None),'CRX6960':('CRX-6960',None),
 'ZN967':('ZN-967',None),'ZN963':('ZN-963',None),'ZN960':('ZN-960',None),
}
s=open(D+'article.src.html').read()
for k,(code,url) in P.items():
    s=s.replace('{{L:'+k+'}}',f'<a href="{url}">{bd(code)}</a>')
    s=s.replace('{{'+k+'}}',bd(code))
s=s.replace('{{TABLE1}}',t1).replace('{{J}}',J)
s=s.replace('{{HUBJBL}}','https://lalehstore.com/'+urllib.parse.quote('برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران')+'/')
s=s.replace('{{KWPAGE}}','https://www2.jvckenwood.com/sg/car/speaker&amp;amplifier/pm_hqr')
s=s.replace('{{GXPDF}}','https://vn.jbl.com/on/demandware.static/-/Sites-masterCatalog_Harman/default/dwb12a94e1/pdfs/JBL_GX_Series_Speakers_Spec_Sheet_English.pdf')
s=s.replace('{{S1PDF}}','https://id.jbl.com/on/demandware.static/-/Sites-masterCatalog_Harman/default/dwe9aac96d/pdfs/JBL_Stage1_Speakers_Spec_Sheet_English.pdf')
assert '{{' not in re.sub(r'\{\{IMG:[^}]+\}\}','',s), re.findall(r'\{\{[^}]+\}\}',s)
open(D+'article.html','w').write(s)
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); body=t.split('<h2>مقالات مرتبط</h2>')[0]; txt=re.sub(r'<[^>]+>',' ',t)
print('words',len(txt.split()))
print('banned',re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|1405|میلیون|—|پرفروش|محبوب|فوق العاده|بی نظیر|لازم به ذکر|امروزه|قطعاً|بدون شک|مارشال|کاروزریا|CRX',s))
print('links int',len(re.findall(r'href="https://lalehstore',body)),'ext', len(re.findall(r'href="https://(?!lalehstore)',body)))
print('kw first 100:', 'بهترین باند بیضی' in ' '.join(txt.split()[:100]))
hr=re.findall(r'href="([^"]+)"',body); print('dup',[k for k,v in collections.Counter(hr).items() if v>1])
for p in re.findall(r'<(?:p|li)[^>]*>.*?</(?:p|li)>',body,re.S):
    n=p.count('<a ');
    if n>2: print('>2 links:',re.sub(r'<[^>]+>','',p)[:80])
print('zwnj words', sorted(set(w for w in re.findall(r'\S*‌\S*',txt) if not re.match(r'^(می‌|.*‌ها)',w))))
fp=re.sub(r'<[^>]+>',' ',s.split('</p>')[0]).split(); print('first para words',len(fp))
