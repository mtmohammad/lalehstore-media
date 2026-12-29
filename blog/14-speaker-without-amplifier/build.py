import re,urllib.parse,collections,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
J='style="text-align:justify;text-justify:inter-word"'
B='padding:8px 10px;vertical-align:middle;border-bottom:1px solid #e3e3e3'
C=f'{B};text-align:center;white-space:nowrap'
F=f'{B};text-align:right;white-space:normal;min-width:120px;max-width:170px'
H=';background:#f4f4f4;font-weight:700'
def bd(x): return f'<bdi dir="ltr" style="white-space:nowrap">{x}</bdi>'
def table(head,rows):
    h=f'<th style="{F}{H}">{head[0]}</th>'+''.join(f'<th style="{C}{H}">{x}</th>' for x in head[1:])
    b=''.join(f'<tr><td style="{F}">{r[0]}</td>'+''.join(f'<td style="{C}">{x}</td>' for x in r[1:])+'</tr>\n' for r in rows)
    return f'<div class="ls-table-scroll" style="overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;margin:0 0 1.5em">\n<table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0">\n<thead><tr>{h}</tr></thead>\n<tbody>\n{b}</tbody>\n</table>\n</div>'
NA='<small>ذکر نشده</small>'
t1=table(['مدل','سایز (سانت)','توان RMS (وات)','مقاومت (اهم)','حساسیت (دسی بل)','عمق نصب (میلی متر)'],
 [[f'جی بی ال<br>{bd("Stage3 427F")}','10','30','3','90','46.8'],
  [f'اینفینیتی<br>{bd("Primus 503F")}','13','40','3','91','46'],
  [f'کاروزریا<br>{bd("CRX-505")}<br><small>مخصوص پخش</small>','13',NA,'4','91',NA],
  [f'جی بی ال<br>{bd("Club 64SQ")}','16.5','75','3','93','51.5'],
  [f'اینفینیتی<br>{bd("Alpha 6530")}','16','40','4','91',NA],
  [f'کاروزریا<br>{bd("CRX-616")}<br><small>مخصوص پخش</small>','16','70','4','89',NA],
  [f'اینفینیتی<br>{bd("Reference 9633ix")}<br><small>بیضی</small>','6×9 اینچ','100','3','94','77.8']])
U='https://lalehstore.com/'
P={'C64':('Club 64SQ',U+'jbl-club-64sq/'),'A6530':('Alpha 6530',U+'infinity-alpha-6530/'),'S427':('Stage3 427F',U+'jbl-stage3-427f/'),'R9633':('Reference 9633ix',U+'infinity-reference-9633ix/')}
s=open(D+'article.src.html').read()
for k,(c,u) in P.items(): s=s.replace('{{L:'+k+'}}',f'<a href="{u}">{bd(c)}</a>')
s=s.replace('<p>',f'<p {J}>').replace('<li>',f'<li {J}>').replace('{{TABLE1}}',t1)
s=s.replace('{{PIOMAN}}','https://pioneer-car.eu/ch/fr/asset/user_manuals/UPLOAD_ID_12754/6b9e1c38f5dea44f259b2caeb19373ebf4b583af/')
s=s.replace('{{STAGE3PDF}}','https://ca.jbl.com/on/demandware.static/-/Sites-masterCatalog_Harman/default/dw614e083c/pdfs/JBL_Stage3_Speakers_Spec_Sheet_English_GLOBAL(NO%20USA).pdf')
s=s.replace('{{REF9633}}','https://support.harmanaudio.com/gb/en/car-marine/car-speakers/car-speakers-multi-element/REFERENCE+9633IX.html')
assert '{{' not in re.sub(r'\{\{IMG:[^}]+\}\}','',s), re.findall(r'\{\{[^}]+\}\}',s)
open(D+'article.html','w').write(s)
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); txt=re.sub(r'<[^>]+>',' ',t)
print('words',len(txt.split()))
print('banned',re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|1405|—|پرفروش|محبوب|فوق العاده|بی نظیر|امروزه|قطعاً|بدون شک|لازم به ذکر|شایان ذکر|بهترین باند ماشین بدون',s))
hr=re.findall(r'href="([^"]+)"',t); print('int',sum(h.startswith(U) for h in hr),'ext',sum(not h.startswith(U) for h in hr),'dup',[k for k,v in collections.Counter(hr).items() if v>1])
for p in re.findall(r'<(?:p|li)[^>]*>.*?</(?:p|li)>',t,re.S):
    if p.count('<a ')>2: print('>2:',re.sub(r'<[^>]+>','',p)[:60])
print('first',len(re.sub(r'<[^>]+>',' ',s.split('</p>')[0]).split()))
print('kw count',txt.count('باند بدون آمپلی'))
print('\n'.join(sorted(set(hr))))
