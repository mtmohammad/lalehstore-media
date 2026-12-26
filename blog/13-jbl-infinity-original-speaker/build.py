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
t1=table(['مدل','توان RMS (وات)','مقاومت (اهم)','حساسیت (دسی بل)','پاسخ فرکانسی (هرتز)'],
 [[f'جی بی ال<br>{bd("Stage2 634")}','40','4','91','۵۵ تا ۲۰ هزار'],
  [f'اینفینیتی<br>{bd("Alpha 6530")}','40','4','91','۵۵ تا ۲۰ هزار'],
  [f'جی بی ال<br>{bd("GX9638")}<br><small>بیضی ۶×۹</small>','100','2.3','94','۴۵ تا ۲۱ هزار']])
U='https://lalehstore.com/'
P={'S634':('Stage2 634',U+'jbl-stage2-634/'),'A6530':('Alpha 6530',U+'infinity-alpha-6530/'),'GX':('GX9638',U+'jbl-gx9638/')}
s=open(D+'article.src.html').read()
for k,(c,u) in P.items(): s=s.replace('{{L:'+k+'}}',f'<a href="{u}">{bd(c)}</a>')
s=s.replace('<p>',f'<p {J}>').replace('<li>',f'<li {J}>').replace('{{TABLE1}}',t1)
s=s.replace('{{HUB}}',U+urllib.parse.quote('برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران')+'/')
s=s.replace('{{PIONEER}}',U+urllib.parse.quote('باند-پایونیر-6975').lower()+'/')
M='/on/demandware.static/-/Sites-masterCatalog_Harman/default/'
s=s.replace('{{ALPDF}}','https://ru.harmanaudio.com'+M+'dw1b32683b/pdfs/Infinity_Alpha_Speakers_Spec_Sheet_English.pdf')
s=s.replace('{{BUYAUTH}}','https://support.jbl.com/customer-service/buy-authentic.html')
s=s.replace('{{HARMANPR}}','https://www.harman.com/india/pages/HARMAN-takes-strict-action-against-manufacturing-and-sale-of-Counterfeit-JBL%C2%AE-and-Infinity%C2%AE-Products-in-India.aspx')
assert '{{' not in re.sub(r'\{\{IMG:[^}]+\}\}','',s), re.findall(r'\{\{[^}]+\}\}',s)
open(D+'article.html','w').write(s)
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); txt=re.sub(r'<[^>]+>',' ',t)
print('words',len(txt.split()))
print('banned',re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|1405|—|پرفروش|محبوب|فوق العاده|بی نظیر|امروزه|قطعاً|بدون شک|لازم به ذکر|شایان ذکر',s))
hr=re.findall(r'href="([^"]+)"',t); print('int',sum(h.startswith(U) for h in hr),'ext',sum(not h.startswith(U) for h in hr),'dup',[k for k,v in collections.Counter(hr).items() if v>1])
for p in re.findall(r'<(?:p|li)[^>]*>.*?</(?:p|li)>',t,re.S):
    if p.count('<a ')>2: print('>2:',re.sub(r'<[^>]+>','',p)[:60])
print('first',len(re.sub(r'<[^>]+>',' ',s.split('</p>')[0]).split()))
print('\n'.join(sorted(set(hr))))
