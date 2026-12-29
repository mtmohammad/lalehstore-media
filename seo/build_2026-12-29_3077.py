# 2026-12-29: main speaker category 3077 باند ماشین (/car-speaker/) - ONE merged text (old 79-word text + keyword map).
# Facts: attributes of the 35 in-stock speakers (live 2026-12-29), old text of the category, blog posts (best-car-speaker,
# best-oval-car-speaker, speaker-without-amplifier). CRX-6926 RMS left out (attribute 300W disputed, log 2026-12-27);
# CRX-404 has no RMS/sensitivity attribute. No prices, no dealer word (generic group: dealer_word_allowed false).
import re, hashlib
S='https://lalehstore.com/'
TH='padding:8px;text-align:center;vertical-align:middle;white-space:nowrap;background:#f4f4f4;font-weight:700'
TD='padding:8px;text-align:center;vertical-align:middle;white-space:nowrap'
TDW='padding:8px;text-align:right;vertical-align:top;white-space:normal;min-width:120px'
def a(s,t): return f'<a href="{S}{s}">{t}</a>'
K1666='%d8%a8%d8%a7%d9%86%d8%af-%da%a9%d9%86%d9%88%d9%88%d8%af-1666/'
K1676='%d8%a8%d8%a7%d9%86%d8%af-%da%a9%d9%86%d9%88%d9%88%d8%af-1676ex/'
K710='%d8%a8%d8%a7%d9%86%d8%af-%da%a9%d9%86%d9%88%d9%88%d8%af-710ex/'
C6970='%d8%a8%d8%a7%d9%86%d8%af-%da%a9%d8%a7%d8%b1%d9%88%d8%b2%d8%b1%db%8c%d8%a7-6970/'
G='گرد'; B='بیضی'
s4='۴ اینچ (۱۰ سانت)'; s5='۵ اینچ (۱۳ سانت)'; s6='۶ اینچ (۱۶ سانت)'; s65='۶.۵ اینچ (۱۶.۵ سانت)'; s69='۶×۹ اینچ'
# (slug, model, brand, size, RMS, ohm, dB)
rows=[
('jbl-stage1-42f/','JBL Stage1 42F','جی بی ال',s4,'۴۰','۴','۸۸'),
('jbl-stage3-427f/','JBL Stage3 427F','جی بی ال',s4,'۳۰','۳','۹۰'),
('infinity-reference-4032cfx/','Infinity Reference 4032CFX','اینفینیتی',s4,'۳۵','۳','۹۲'),
('carozeria-crx-404/','Carozeria CRX-404','کاروزریا',s4,'-','۴','-'),
('jbl-stage1-52f/','JBL Stage1 52F','جی بی ال',s5,'۴۰','۴','۸۸'),
('jbl-stage3-527f/','JBL Stage3 527F','جی بی ال',s5,'۳۰','۳','۹۱'),
('infinity-primus-503f/','Infinity Primus 503F','اینفینیتی',s5,'۴۰','۳','۹۱'),
('kenwood-kfc-s1366/','Kenwood KFC-S1366','کنوود',s5,'۳۰','۴','۸۹'),
('carozeria-crx-505/','Carozeria CRX-505','کاروزریا',s5,'-','۴','۹۱'),
('jbl-club-6520/','JBL Club 6520','جی بی ال',s6,'۵۰','۳','۹۲'),
('jbl-stage2-634/','JBL Stage2 634','جی بی ال',s6,'۴۰','۴','۹۱'),
('jbl-stage1-621f/','JBL Stage1 621F','جی بی ال',s6,'۳۵','۴','۹۰'),
('infinity-alpha-6530/','Infinity Alpha 6530','اینفینیتی',s6,'۴۰','۴','۹۱'),
(K1666,'Kenwood KFC-S1666','کنوود',s6,'۳۰','۴','۹۰'),
(K1676,'Kenwood KFC-S1676EX','کنوود',s6,'۶۰','۴','۸۷'),
('carozeria-crx-626/','Carozeria CRX-626','کاروزریا',s6,'۸۰','۴','۸۹'),
('jbl-club-64sq/','JBL Club 64SQ','جی بی ال',s65,'۷۵','۳','۹۳'),
('infinity-alpha-603/','Infinity Alpha 603','اینفینیتی',s65,'۶۰','۴','۹۰'),
('carozeria-crx-616/','Carozeria CRX-616','کاروزریا',s65,'۷۰','۴','۸۹'),
('kenwood-kfc-ps1797/','Kenwood KFC-PS1797','کنوود','۱۷ سانت','۱۰۰','۴','۸۸'),
('jbl-stage1-9631/','JBL Stage1 9631','جی بی ال',s69,'۶۰','۴','۸۹'),
('jbl-stage3-9637/','JBL Stage3 9637','جی بی ال',s69,'۷۵','۳','۹۳'),
('jbl-gx9638/','JBL GX9638','جی بی ال',s69,'۱۰۰','۲.۳','۹۴'),
('infinity-primus-693m/','Infinity Primus 693M','اینفینیتی',s69,'۶۰','۳','۹۳'),
('infinity-reference-9633ix/','Infinity Reference 9633ix','اینفینیتی',s69,'۱۰۰','۳','۹۴'),
('infinity-kappa-693m/','Infinity Kappa 693M','اینفینیتی',s69,'۱۲۰','۳','۹۴'),
('carozeria-crx-6946/','Carozeria CRX-6946','کاروزریا',s69,'۱۰۰','۴','۹۰'),
('carozeria-crx-6986/','Carozeria CRX-6986','کاروزریا',s69,'۱۱۰','۴','۹۰'),
('carozeria-crx-6960/','Carozeria CRX-6960','کاروزریا',s69,'۱۰۰','۴','۹۰'),
(C6970,'Carozeria CRX-6970','کاروزریا',s69,'۱۲۰','۴','۹۰'),
('carozeria-crx-6926/','Carozeria CRX-6926','کاروزریا',s69,'-','۴','۹۰'),
('zenon-zn-960/','Zenon ZN-960','زنون',s69,'۵۰','۴','۹۰'),
('zenon-zn-963/','Zenon ZN-963','زنون',s69,'۱۰۰','۴','۹۰'),
('zenon-zn-967/','Zenon ZN-967','زنون',s69,'۱۱۰','۴','۹۰'),
(K710,'Kenwood KFC-HQR710EX','کنوود','۷×۱۰ اینچ','۱۵۵','۳','۹۷'),
]
assert len(rows)==35
table=('<div style="overflow:auto">\n<table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0">\n<thead>\n<tr>'
 +''.join(f'<th style="{TH}">{h}</th>' for h in ['مدل','برند','سایز','RMS (وات)','اهم','حساسیت (dB)'])+'</tr>\n</thead>\n<tbody>\n'
 +''.join('<tr>'+f'<td style="{TDW}">{a(r[0],r[1])}</td>'+''.join(f'<td style="{TD}">{x}</td>' for x in r[2:])+'</tr>\n' for r in rows)
 +'</tbody>\n</table>\n</div>')
html=f'''<!-- ls-seo:start -->
<h2>باند ماشین</h2>
<p>بلندگوها یکی از مهم‌ترین اجزای سیستم صوتی خودرو هستند و در ایران بیشتر به آن‌ها «باند» می‌گویند. باند ماشین در سایزهای مختلف ساخته می‌شود و بسته به اندازه و توانش، صدا را با حجم و کیفیت متفاوتی پخش می‌کند. در این دسته بلندگو خودرو گرد و بیضی برندهای جی بی ال، اینفینیتی، کنوود، کاروزریا و زنون را کنار هم می‌بینید. پیش از خرید باند ماشین، سایز جای نصب و نوع رادیو پخش یا آمپلی فایر خود را مشخص کنید. قیمت باند ماشین عدد روز است و در صفحه هر مدل آمده است.</p>
<h2>راهنمای انتخاب باند</h2>
<h3>باند گرد</h3>
<p>باندهای گرد بیشتر در درب‌ها و در بعضی خودروها در طاقچه عقب نصب می‌شوند. سایزهای موجود در فروشگاه:</p>
<ul>
<li>باند ۴ اینچ (۱۰ سانت): JBL Stage1 42F و Stage3 427F، Infinity Reference 4032CFX و Carozeria CRX-404</li>
<li>باند ۵ اینچ (۱۳ سانت): JBL Stage1 52F و Stage3 527F، Infinity Primus 503F، Kenwood KFC-S1366 و Carozeria CRX-505</li>
<li>باند ۶ اینچ (۱۶ سانت): JBL Club 6520، Stage2 634 و Stage1 621F، Infinity Alpha 6530، Kenwood KFC-S1666 و KFC-S1676EX و Carozeria CRX-626</li>
<li>باند ۶.۵ اینچ (۱۶.۵ سانت): JBL Club 64SQ، Infinity Alpha 603 و Carozeria CRX-616</li>
<li>باند ۱۷ سانت: Kenwood KFC-PS1797</li>
</ul>
<h3>باند بیضی</h3>
<p>باند بیضی ۶ در ۹ اینچ جای استاندارد طاقچه عقب بیشتر خودروهای سواری است و به خاطر مخروط بزرگ‌تر، بیس بیشتری از مدل‌های گرد تولید می‌کند. در این سایز از سری‌های اقتصادی کاروزریا و زنون تا JBL Stage و GX و Infinity Primus، Reference و Kappa موجود است. Kenwood KFC-HQR710EX هم بیضی ۷ در ۱۰ اینچ است. برای مقایسه مدل‌ها، مقاله {a('best-oval-car-speaker/','بهترین باند بیضی')} را ببینید.</p>
<h3>توان RMS، نه حداکثر توان</h3>
<p>عدد بزرگی که روی جعبه نوشته می‌شود حداکثر توان لحظه‌ای است. توان پیوسته و قابل مقایسه بلندگو عدد RMS است. اگر باند را مستقیم به رادیو پخش می‌بندید، RMS بالا مزیت زیادی ندارد؛ اما با آمپلی فایر، RMS بلندگو باید با توان هر کانال آمپ هماهنگ باشد.</p>
<h3>اهم و حساسیت</h3>
<p>حساسیت (dB) نشان می‌دهد بلندگو با توان کم چقدر بلند صدا می‌دهد. حساسیت مدل‌های این دسته از ۸۷ تا ۹۷ دسی‌بل است و هر چه بالاتر باشد، با توان محدود رادیو پخش صدای بلندتری می‌گیرید. مقاومت بیشتر مدل‌ها ۴ اهم است؛ مدل‌های ۳ اهم مثل سری‌های Stage3 و Club جی بی ال و بیشتر مدل‌های اینفینیتی با همان رادیو پخش توان بیشتری می‌گیرند. توضیح کامل این دو عدد در مقاله {a('speaker-without-amplifier/','باند بدون آمپلی')} آمده است.</p>
<h3>دو راهه، سه راهه یا بیشتر؟</h3>
<p>باندهای این دسته کواکسیال هستند؛ یعنی توییتر روی خود ووفر نصب شده و برای نصب به جای باند فابریک، سیم‌کشی جداگانه لازم نیست. تعداد راه (2Way، 3Way و بیشتر) تعداد بلندگوهای روی هر باند است. در باندهای اقتصادی تفاوت ۴ راه و ۵ راه کم است و سایز، RMS و حساسیت مهم‌تر هستند. اگر صدای تفکیک‌شده‌تر می‌خواهید و توییتر جدا را می‌پذیرید، دسته {a('component/','کامپوننت')} را ببینید.</p>
<h3>نصب، رینگ و ارتفاع نصب</h3>
<p>عمق جای نصب در بعضی درب‌ها کم است؛ عدد «ارتفاع نصب» را در مشخصات مدل با جای نصب خودرو مقایسه کنید. اگر قطر یا شکل جای نصب با باند جدید یکی نیست، از {a('car-speaker/speaker-ring/','رینگ بلندگو')} استفاده کنید. {a('car-speaker/speaker-foam/','فوم بلندگو')} هم برای پر کردن فاصله دور باند و جلوگیری از هدر رفتن صدا به کار می‌رود.</p>
<h2>مدل‌های موجود و مشخصات</h2>
<p>جدول زیر همه باندهای موجود را نشان می‌دهد و اعداد آن از بخش مشخصات صفحه هر محصول است. جایی که عددی در مشخصات نیامده، خط تیره گذاشته شده است.</p>
{table}
<h2>برندهای موجود</h2>
<ul>
<li>{a('car-speaker/jbl-car-speaker/','باند جی بی ال')}: سری‌های Stage1، Stage2، Stage3، Club و GX در سایزهای ۴ اینچ تا ۶×۹</li>
<li>{a('car-speaker/infinity-car-speakers/','باند اینفینیتی')}: سری‌های Alpha، Primus، Reference و Kappa با حساسیت ۹۰ تا ۹۴ دسی‌بل</li>
<li>{a('car-speaker/kenwood-car-speaker/','باند کنوود')}: مدل‌های ۱۳ و ۱۶ و ۱۷ سانت و بیضی ۷×۱۰</li>
<li>{a('car-speaker/car-speaker-carozeria/','باند کاروزریا')} و {a('car-speaker/car-speaker-zenon/','باند زنون')}: باندهای اقتصادی ۴ اهم برای تعویض باند فابریک</li>
</ul>
<h2>مقالات و صفحات مرتبط</h2>
<ul>
<li>{a('best-car-speaker/','بهترین باند ماشین')}: انتخاب باند گرد و بیضی با آمپ و بدون آمپ</li>
<li>{a('jbl-vs-infinity/','جی بی ال یا اینفینیتی')}: مقایسه دو برند پرفروش</li>
<li>{a('jbl-club-vs-stage-speaker/','تفاوت club و stage جی بی ال')}</li>
<li>{a('jbl-infinity-original-speaker/','باند جی بی ال اصل')}: راه‌های تشخیص کالای اصل</li>
<li>برای بیس بیشتر: {a('car-subwoofer/','ساب ووفر')}؛ برای توان بیشتر: {a('amplifier/','آمپلی فایر ماشین')}</li>
</ul>
<h2>سؤالات متداول</h2>
<h3>سایز باند خودروی من چند است؟</h3>
<p>سایز را از روی باند فابریک (قطر یا ابعاد آن) یا دفترچه خودرو پیدا کنید. درب‌ها معمولاً بلندگوی گرد ۴ تا ۶.۵ اینچ دارند و طاقچه عقب بیشتر خودروهای سواری جای بلندگوی بیضی ۶×۹ است. بعد مدل هم‌سایز را از جدول بالا انتخاب کنید.</p>
<h3>باند گرد بهتر است یا بیضی؟</h3>
<p>هیچ‌کدام به‌تنهایی بهتر نیست؛ جای نصب تعیین می‌کند کدام را بخرید. در طاقچه عقب، مدل بیضی ۶×۹ به خاطر مخروط بزرگ‌تر بیس بیشتری می‌دهد و در درب‌ها مدل گرد هم‌سایز جای فابریک نصب می‌شود.</p>
<h3>آیا باند ۳ اهم را می‌شود به رادیو پخش بست؟</h3>
<p>بله. مدل‌های ۳ اهم برای کار با رادیو پخش ساخته شده‌اند و از همان رادیو پخش توان بیشتری نسبت به باند ۴ اهم می‌گیرند. با آمپلی فایر، کمترین اهمی را که آمپ برای هر کانال پشتیبانی می‌کند در مشخصات آمپ ببینید.</p>
<h3>قیمت باند برای یک عدد است یا یک جفت؟</h3>
<p>تعداد بلندگوی داخل بسته در بخش «اقلام همراه» صفحه هر مدل آمده است؛ برای نمونه بسته JBL Stage1 42F شامل ۲ عدد بلندگو است.</p>
<h3>گارانتی باندها در لاله استور چیست؟</h3>
<p>همه باندهای این دسته گارانتی دارند و نام و مدت گارانتی هر مدل در بخش مشخصات صفحه همان محصول آمده است.</p>
<!-- ls-seo:end -->
'''
for v in re.findall(r'="([^"]*)"',html): assert not re.search(r'[\s\'<>`]',v),v
unq=re.sub(r'="([^"]*)"',lambda m:'='+m.group(1),html)
open('seo/blocks/2026-12-29-3077.html','w').write(html)
open('seo/blocks/2026-12-29-3077.unquoted.html','w').write(unq)
txt=re.sub(r'<[^>]+>',' ',html)
print('words',len(txt.split()),len(unq),hashlib.sha256(html.encode()).hexdigest()[:16])
for k in ['باند ماشین','بلندگو خودرو','خرید باند ماشین','قیمت باند ماشین','باند بیضی','باند گرد']: print(k,txt.count(k))
print('h2',html.count('<h2>'),'h3',html.count('<h3>'),'links',html.count('<a '))
anch=re.findall(r'<a [^>]*>([^<]+)</a>',html); print('dup anchors',[x for x in set(anch) if anch.count(x)>1])
hrefs=re.findall(r'href="([^"]+)"',html); print(len(hrefs),len(set(hrefs)))
