# 2026-12-23: JBL speaker category 3082 - ONE merged text (old text + earlier ls-seo block + keyword map).
# Facts: product attributes (live 2026-12-23); Stage3 527F RMS (40 W) disagrees with the site attribute -> left out.
import re, hashlib
S='https://lalehstore.com/'
TH='padding:8px;text-align:center;vertical-align:middle;white-space:nowrap;background:#f4f4f4;font-weight:700'
TD='padding:8px;text-align:center;vertical-align:middle;white-space:nowrap'
TDW='padding:8px;text-align:right;vertical-align:top;white-space:normal;min-width:120px'
def a(s,t): return f'<a href="{S}{s}">{t}</a>'
rows=[('jbl-stage1-42f/','Stage1 42F','گرد','۴ اینچ','۴۰','۴','۸۸'),
('jbl-stage3-427f/','Stage3 427F','گرد','۴ اینچ','۳۰','۳','۹۰'),
('jbl-stage1-52f/','Stage1 52F','گرد','۵ اینچ','۴۰','۴','۸۸'),
('jbl-stage3-527f/','Stage3 527F','گرد','۵ اینچ','-','۳','۹۱'),
('jbl-stage1-621f/','Stage1 621F','گرد','۶.۵ اینچ','۳۵','۴','۹۰'),
('jbl-stage2-634/','Stage2 634','گرد','۶.۵ اینچ','۴۰','۴','۹۱'),
('jbl-club-6520/','Club 6520','گرد','۶.۵ اینچ','۵۰','۳','۹۲'),
('jbl-club-64sq/','Club 64SQ','گرد','۶.۵ اینچ','۷۵','۳','۹۳'),
('jbl-stadium-62f/','Stadium 62F','گرد','۶.۵ اینچ','۸۵','۳','۹۳'),
('jbl-stage1-9631/','Stage1 9631','بیضی','۶×۹','۶۰','۴','۸۹'),
('jbl-stage3-9637/','Stage3 9637','بیضی','۶×۹','۷۵','۳','۹۳'),
('jbl-gx9638/','GX9638','بیضی','۶×۹','۱۰۰','۲.۳','۹۴')]
table=('<div style="overflow:auto">\n<table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0">\n<thead>\n<tr>'
 +''.join(f'<th style="{TH}">{h}</th>' for h in ['مدل','شکل','سایز','RMS (وات)','اهم','حساسیت (dB)'])+'</tr>\n</thead>\n<tbody>\n'
 +''.join('<tr>'+f'<td style="{TDW}">{a(r[0],"JBL "+r[1])}</td>'+''.join(f'<td style="{TD}">{x}</td>' for x in r[2:])+'</tr>\n' for r in rows)
 +'</tbody>\n</table>\n</div>')
html=f'''<!-- ls-seo:start -->
<h2>باند جی بی ال</h2>
<p>JBL عضو گروه هارمن (HARMAN) است و از شناخته‌شده‌ترین برندهای بلندگوی خودرو در ایران؛ از مدل‌های اقتصادی برای کار با رادیو پخش تا مدل‌های پرقدرت برای سیستم آمپلی‌دار. برای خرید باند جی بی ال اول سایز جای نصب و بعد نوع سیستم خودتان را مشخص کنید. در این دسته باند ۴، ۵ و ۶.۵ اینچ و بیضی ۶×۹ موجود است، همه اصل و با ۱۲ ماه ضمانت. قیمت باند جی بی ال برای یک جفت است و عدد روز هر مدل در صفحه همان محصول آمده.</p>
<h2>راهنمای خرید بلندگو جی بی ال</h2>
<h3>سری‌های Stage، Club، Stadium و GX</h3>
<p>Stage1 و Stage2 سری‌های اقتصادی ۴ اهمی برای جایگزینی بلندگوی فابریک هستند. Stage3 امپدانس ۳ اهم دارد و از رادیو پخش توان بیشتری می‌گیرد. Club و Stadium رده بالاترند و GX با حساسیت بالا برای طاقچه عقب و سیستم‌های پرصدا مناسب است. معرفی سری‌ها در <a href="https://www.jbl.com/car-speakers/" rel="noopener" target="_blank">سایت رسمی JBL</a> هم آمده است.</p>
<h3>باند گرد جی بی ال</h3>
<p>جای باند درب بیشتر خودروها ۱۶ سانت است، ولی قبل از خرید سایز خودروی خودتان را اندازه بگیرید یا از کارشناسان لاله استور بپرسید.</p>
<ul>
<li>باند ۴ اینچ (۱۰ سانت): Stage1 42F و Stage3 427F</li>
<li>باند ۵ اینچ (۱۳ سانت): Stage1 52F و Stage3 527F</li>
<li>باند ۶.۵ اینچ (۱۶.۵ سانت): Stage1 621F، Stage2 634، Club 6520، Club 64SQ و Stadium 62F</li>
</ul>
<h3>باند بیضی جی بی ال</h3>
<p>طاقچه عقب سواری‌ها معمولاً جای باند ۶ در ۹ اینچ دارد. Stage1 9631 مدل ۴ اهمی است، Stage3 9637 سه‌اهمی و سه‌راهه، و GX9638 با ۱۰۰ وات RMS پرقدرت‌ترین بیضی JBL فروشگاه است.</p>
<h3>با آمپلی فایر یا بدون آن؟</h3>
<p>بدون آمپ، حساسیت بالا و امپدانس ۳ اهم مهم‌تر از توان است. با آمپ، توان RMS هر کانال را ملاک بگیرید و آن را با باند هماهنگ کنید.</p>
<h2>مدل‌های موجود و مشخصات</h2>
<p>اعداد جدول از بخش مشخصات صفحه هر محصول است.</p>
{table}
<h2>صفحات مرتبط</h2>
<ul>
<li>{a('best-car-speaker/','بهترین باند ماشین')}: گرد و بیضی، با آمپ و بدون آمپ</li>
<li>برای طاقچه عقب: {a('best-oval-car-speaker/','بهترین باند بیضی ماشین')}</li>
<li>{a('jbl-club-vs-stage-speaker/','تفاوت سری Club و Stage')} جی بی ال، با مقایسه سری‌های اینفینیتی</li>
<li>همه برندها در دسته {a('car-speaker/','باند ماشین')}؛ برند هم‌گروه: {a('car-speaker/infinity-car-speakers/','باند اینفینیتی')}</li>
<li>اگر تیوتر جدا بالای درب می‌خواهید {a('component/jbl-component/','کامپوننت جی بی ال')}، برای بیس عمیق {a('car-subwoofer/sub-woofer-jbl/','ساب ووفر جی بی ال')} و برای توان بیشتر {a('amplifier/amplifier-jbl/','آمپلی فایر جی بی ال')} را ببینید</li>
<li>همه محصولات JBL در {a('برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران/','نمایندگی جی بی ال')}</li>
</ul>
<h2>سؤالات متداول</h2>
<h3>کدام باند JBL بدون آمپلی فایر صدای بلندتری می‌دهد؟</h3>
<p>مدل‌های ۳ اهم با حساسیت بالا: Club 64SQ، Stadium 62F و Stage3 9637 با ۹۳ دسی‌بل. GX9638 هم ۹۴ دسی‌بل و ۲.۳ اهم دارد.</p>
<h3>باند اصل JBL را از کجا بشناسیم؟</h3>
<p>کارت ضمانت معتبر را بررسی کنید. همه مدل‌های این دسته ۱۲ ماه ضمانت دارند و نام دقیق ضمانت هر مدل در صفحه همان محصول نوشته شده است.</p>
<h3>قیمت برای یک عدد است یا یک جفت؟</h3>
<p>قیمت بلندگوهای این دسته برای یک جفت است.</p>
<h3>فرق باند و کامپوننت چیست؟</h3>
<p>در باند معمولی تیوتر روی ووفر نصب است. در کامپوننت تیوتر جداست و بالای درب نصب می‌شود تا صدای خواننده از روبه‌رو شنیده شود.</p>
<!-- ls-seo:end -->
'''
for v in re.findall(r'="([^"]*)"',html): assert not re.search(r'[\s\'<>`]',v),v
unq=re.sub(r'="([^"]*)"',lambda m:'='+m.group(1),html)
open('seo/blocks/2026-12-23-3082.html','w').write(html)
open('seo/blocks/2026-12-23-3082.unquoted.html','w').write(unq)
print('words',len(re.sub(r'<[^>]+>',' ',html).split()),'sha',hashlib.sha256(html.encode()).hexdigest(),hashlib.sha256(unq.encode()).hexdigest(),len(unq))
