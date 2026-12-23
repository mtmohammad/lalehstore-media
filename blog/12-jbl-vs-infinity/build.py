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
t1=table(['مشخصه',f'جی بی ال<br>{bd("Stage3 607CF")}',f'اینفینیتی<br>{bd("6530cx")}'],[['توان RMS (وات)','50','90'],['مقاومت (اهم)','3','3'],['حساسیت (دسی بل)','92','93'],['پاسخ فرکانسی (هرتز)','۵۵ تا ۲۰ هزار','۵۳ تا ۲۱ هزار'],['عمق نصب (میلی متر)','48.5','52']])
U='https://lalehstore.com/'
P={'S634':('Stage2 634',U+'jbl-stage2-634/'),'A6530':('Alpha 6530',U+'infinity-alpha-6530/'),'GX':('GX9638',U+'jbl-gx9638/'),'REF':('Reference 9633ix',U+'infinity-reference-9633ix/')}
s=open(D+'article.src.html').read()
for k,(c,u) in P.items(): s=s.replace('{{L:'+k+'}}',f'<a href="{u}">{bd(c)}</a>')
s=s.replace('<p>',f'<p {J}>').replace('<li>',f'<li {J}>').replace('{{TABLE1}}',t1)
s=s.replace('{{HUB}}',U+urllib.parse.quote('برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران')+'/')
M='/on/demandware.static/-/Sites-masterCatalog_Harman/default/'
s=s.replace('{{S2PDF}}','https://vn.jbl.com'+M+'dw5b656167/pdfs/CA_JBL_Stage%202_OM_Global_online_V2_EN.pdf')
s=s.replace('{{ALPDF}}','https://ru.harmanaudio.com'+M+'dw1b32683b/pdfs/Infinity_Alpha_Speakers_Spec_Sheet_English.pdf')
s=s.replace('{{GXPDF}}','https://vn.jbl.com'+M+'dwb12a94e1/pdfs/JBL_GX_Series_Speakers_Spec_Sheet_English.pdf')
open(D+'article.html','w').write(s)
t=re.sub(r'\{\{IMG:[^}]+\}\}','',s); txt=re.sub(r'<[^>]+>',' ',t)
print('words',len(txt.split()))
print('banned',re.findall(r'تومان|ریال|قیمت امروز|ارزان ?ترین|هم ?قیمت|نمایندگی رسمی|ما تست|تجربه ما|مشتریان ما|۱۴۰۵|—|پرفروش|محبوب|فوق العاده|بی نظیر|امروزه|قطعاً',s))
hr=re.findall(r'href="([^"]+)"',t); print('int',sum(h.startswith(U) for h in hr),'ext',sum(not h.startswith(U) for h in hr),'dup',[k for k,v in collections.Counter(hr).items() if v>1])
for p in re.findall(r'<(?:p|li)[^>]*>.*?</(?:p|li)>',t,re.S):
    if p.count('<a ')>2: print('>2:',re.sub(r'<[^>]+>','',p)[:60])
print('first',len(re.sub(r'<[^>]+>',' ',s.split('</p>')[0]).split()))
