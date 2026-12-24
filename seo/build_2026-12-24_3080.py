# 2026-12-24: Infinity speaker category 3080 - ONE merged text (old text + earlier ls-seo block + keyword map).
# Facts: product attributes (live 2026-12-24) and the store's own product pages.
import re, hashlib
S='https://lalehstore.com/'
TH='padding:8px;text-align:center;vertical-align:middle;white-space:nowrap;background:#f4f4f4;font-weight:700'
TD='padding:8px;text-align:center;vertical-align:middle;white-space:nowrap'
TDW='padding:8px;text-align:right;vertical-align:top;white-space:normal;min-width:120px'
def a(s,t): return f'<a href="{S}{s}">{t}</a>'
rows=[('infinity-reference-4032cfx/','Reference 4032CFX','گرد','۴ اینچ','۳۵','۳','۹۲'),
('infinity-primus-503f/','Primus 503F','گرد','۵ اینچ','۴۰','۳','۹۱'),
('infinity-alpha-6530/','Alpha 6530','گرد','۱۶ سانت','۴۰','۴','۹۱'),
('infinity-alpha-603/','Alpha 603','گرد','۶.۵ اینچ','۶۰','۴','۹۰'),
('infinity-primus-693m/','Primus 693M','بیضی','۶×۹','۶۰','۳','۹۳'),
('infinity-reference-9633ix/','Reference 9633ix','بیضی','۶×۹','۱۰۰','۳','۹۴'),
('infinity-kappa-693m/','Kappa 693M','بیضی','۶×۹','۱۲۰','۳','۹۴')]
table=('<div style="overflow:auto">\n<table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0">\n<thead>\n<tr>'
 +''.join(f'<th style="{TH}">{h}</th>' for h in ['مدل','شکل','سایز','RMS (وات)','اهم','حساسیت (dB)'])+'</tr>\n</thead>\n<tbody>\n'
 +''.join('<tr>'+f'<td style="{TDW}">{a(r[0],r[1])}</td>'+''.join(f'<td style="{TD}">{x}</td>' for x in r[2:])+'</tr>\n' for r in rows)
 +'</tbody>\n</table>\n</div>')
html=f'''<!-- ls-seo:start -->
<h2>باند اینفینیتی</h2>
<p>اینفینیتی (Infinity) برند آمریکایی گروه هارمن است؛ همان گروهی که JBL هم عضو آن است. برای خرید باند اینفینیتی اول سایز جای نصب و بعد نوع سیستم خودتان را مشخص کنید. در این دسته باند گرد و بیضی سری‌های Alpha، Primus، Reference و Kappa موجود است، همه اصل و با ۱۲ ماه ضمانت. قیمت باند اینفینیتی عدد روز است و در صفحه همان محصول آمده.</p>
<h2>راهنمای خرید بلندگو اینفینیتی</h2>
<h3>سری‌های Alpha، Primus، Reference و Kappa</h3>
<p>Alpha سری اقتصادی ۴ اهمی برای جایگزینی بلندگوی فابریک است. Primus، Reference و Kappa امپدانس ۳ اهم دارند و از رادیو پخش توان بیشتری می‌گیرند. معرفی برند در <a href="https://www.infinitysystems.com/" rel="noopener" target="_blank">سایت رسمی Infinity</a> آمده است.</p>
<h3>باند گرد اینفینیتی</h3>
<ul>
<li>باند ۴ اینچ (۱۰ سانت): Reference 4032CFX</li>
<li>باند ۵ اینچ (۱۳ سانت): Primus 503F</li>
<li>باند ۱۶ سانت: Alpha 6530 سه‌راهه</li>
<li>باند ۶.۵ اینچ (۱۶.۵ سانت): Alpha 603 دوراهه</li>
</ul>
<p>Alpha 6530 با سوپر تیوتر، جزئیات صدای زیر را بیشتر نشان می‌دهد. Alpha 603 ووفر Plus One دارد و با ۶۰ وات RMS برای کسی مناسب‌تر است که بعداً آمپلی فایر اضافه می‌کند. قبل از خرید، سایز و عمق جای باند خودروی خود را اندازه بگیرید.</p>
<h3>باند بیضی اینفینیتی</h3>
<p>طاقچه عقب سواری‌ها معمولاً جای باند ۶ در ۹ اینچ دارد. Primus 693M با ۶۰ وات RMS، مدل Reference 9633ix با ۱۰۰ وات و Kappa 693M با ۱۲۰ وات، هر سه سه‌راهه و ۳ اهم هستند.</p>
<h3>با آمپلی فایر یا بدون آن؟</h3>
<p>بدون آمپ، حساسیت بالا و امپدانس ۳ اهم مهم‌تر از توان است. با آمپ، توان RMS هر کانال را ملاک بگیرید و آن را با بلندگو هماهنگ کنید.</p>
<h2>مدل‌های موجود و مشخصات</h2>
<p>اعداد جدول از بخش مشخصات صفحه هر محصول است.</p>
{table}
<h2>صفحات مرتبط</h2>
<ul>
<li>{a('best-car-speaker/','بهترین باند ماشین')}: گرد و بیضی، با آمپ و بدون آمپ</li>
<li>برای طاقچه عقب: {a('best-oval-car-speaker/','بهترین باند بیضی ماشین')}</li>
<li>{a('jbl-vs-infinity/','جی بی ال یا اینفینیتی')}: مقایسه دو برند هارمن</li>
<li>{a('jbl-club-vs-stage-speaker/','تفاوت سری‌های Alpha و Reference')} با سری‌های JBL</li>
<li>همه برندها در دسته {a('car-speaker/','باند ماشین')}؛ برند هم‌گروه: {a('car-speaker/jbl-car-speaker/','باند جی بی ال')}</li>
<li>برای تیوتر جدا بالای درب {a('component/infinity-component/','کامپوننت اینفینیتی')}، برای بیس عمیق {a('car-subwoofer/sub-woofer-infinity/','ساب ووفر اینفینیتی')} و برای توان بیشتر {a('amplifier/amplifier-infinity/','آمپلی فایر اینفینیتی')} را ببینید</li>
<li>همه محصولات Infinity در {a('برچسب-محصولات/نمایندگی-اینفینیتی-در-تهران/','نمایندگی اینفینیتی')}</li>
</ul>
<h2>سؤالات متداول</h2>
<h3>کدام مدل بدون آمپلی فایر صدای بلندتری می‌دهد؟</h3>
<p>مدل‌های ۳ اهم با حساسیت بالا: Reference 9633ix و Kappa 693M با ۹۴ دسی‌بل و Primus 693M با ۹۳ دسی‌بل.</p>
<h3>اینفینیتی و جی بی ال چه ارتباطی دارند؟</h3>
<p>هر دو از برندهای گروه هارمن هستند.</p>
<h3>دنبال باند اینفینیتی قدیمی هستید؟</h3>
<p>مدلی را که قبلاً داشتید با سایز جای نصب و امپدانس آن بسنجید و از میان مدل‌های موجود در جدول جایگزین انتخاب کنید. کارشناسان لاله استور هم کمک می‌کنند.</p>
<h3>گارانتی این بلندگوها چقدر است؟</h3>
<p>همه مدل‌های این دسته ۱۲ ماه ضمانت دارند و نام دقیق ضمانت هر مدل در صفحه همان محصول نوشته شده است.</p>
<!-- ls-seo:end -->
'''
for v in re.findall(r'="([^"]*)"',html): assert not re.search(r'[\s\'<>`]',v),v
unq=re.sub(r'="([^"]*)"',lambda m:'='+m.group(1),html)
open('seo/blocks/2026-12-24-3080.html','w').write(html)
open('seo/blocks/2026-12-24-3080.unquoted.html','w').write(unq)
print('words',len(re.sub(r'<[^>]+>',' ',html).split()),len(unq),hashlib.sha256(html.encode()).hexdigest(),hashlib.sha256(unq.encode()).hexdigest())
