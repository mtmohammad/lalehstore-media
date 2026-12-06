#!/usr/bin/env python3
"""Daily SEO run 2026-12-05 (covers the missed 2026-12-04 priority items too).
Output: seo/blocks/2026-12-05.json, applied from the logged-in wp-admin tab."""
import json, os

S = "https://lalehstore.com"
TH = "padding:8px 10px;text-align:center;vertical-align:middle;white-space:nowrap;border-bottom:1px solid #e3e3e3;background:#f4f4f4;font-weight:700"
TD = "padding:8px 10px;text-align:center;vertical-align:middle;white-space:nowrap;border-bottom:1px solid #e3e3e3"
FIRST = ";text-align:right;white-space:normal;min-width:120px;max-width:170px"
WRAP = '<div class="ls-table-scroll" style="overflow:auto;max-width:100%;margin:0 0 1.5em">'
TABLE = '<table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0">'
P = '<p style="text-align:justify">'


def a(url, text):
    return f'<a href="{url if url.startswith("http") else S + url}">{text}</a>'


def table(head, rows):
    h = "".join(f'<th style="{TH + (FIRST if i == 0 else "")}">{c}</th>' for i, c in enumerate(head))
    b = "".join("<tr>" + "".join(f'<td style="{TD + (FIRST if i == 0 else "")}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f"{WRAP}{TABLE}<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>"


def block(inner):
    return f"<!-- ls-seo:start -->\n{inner}\n<!-- ls-seo:end -->\n"


def model(fa, code, url):
    return f'{a(url, fa)}<br><bdi dir="ltr" style="white-space:nowrap">{code}</bdi>'


def spec(title, rows):
    return f"<h2>{title}</h2>\n" + table(["مشخصه", "مقدار"], rows)


CATHEAD = ["مدل", "سایز", "RMS (وات)", "اهم", "حساسیت (dB)"]
JBLHUB = "/برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران/"
KENHUB = "/برچسب-محصولات/kenwood-agent/"

# ---------------- categories ----------------
ken_rows = [
    [model("باند کنوود 1366", "KFC-S1366", "/kenwood-kfc-s1366/"), "13 سانت", "30", "4", "89"],
    [model("باند کنوود 1666", "KFC-S1666", "/باند-کنوود-1666/"), "16 سانت", "30", "4", "90"],
    [model("باند کنوود 1676EX", "KFC-S1676EX", "/باند-کنوود-1676ex/"), "16 سانت", "60", "4", "87"],
    [model("باند کنوود 1797", "KFC-PS1797", "/kenwood-kfc-ps1797/"), "17 سانت", "100", "4", "88"],
    [model("باند بیضی کنوود 710EX", "KFC-HQR710EX", "/باند-کنوود-710ex/"), "7×10", "155", "3", "97"],
]
# ======================= 2026-12-06 =======================
INFHUB = "/برچسب-محصولات/نمایندگی-اینفینیتی-در-تهران/"
SPKP = "/best-car-speaker/"
REL = '<p><strong>مقالات مرتبط:</strong> <a href="https://lalehstore.com/best-car-speaker/">بهترین باند ماشین</a></p>'

inf_rows = [
    [model("باند اینفینیتی", "Reference 4032CFX", "/infinity-reference-4032cfx/"), "4 اینچ", "35", "3", "92"],
    [model("باند اینفینیتی", "Primus 503F", "/infinity-primus-503f/"), "5 اینچ", "40", "3", "91"],
    [model("باند اینفینیتی", "Alpha 6530", "/infinity-alpha-6530/"), "-", "40", "4", "91"],
    [model("باند اینفینیتی", "Alpha 603", "/infinity-alpha-603/"), "6.5 اینچ", "60", "4", "90"],
    [model("باند بیضی اینفینیتی", "Primus 693M", "/infinity-primus-693m/"), "6×9", "60", "3", "93"],
    [model("باند بیضی اینفینیتی", "Reference 9633ix", "/infinity-reference-9633ix/"), "6×9", "100", "3", "94"],
    [model("باند بیضی اینفینیتی", "Kappa 693M", "/infinity-kappa-693m/"), "6×9", "120", "3", "94"],
]
cat3080 = {
    "id": 3080, "url": S + "/car-speaker/infinity-car-speakers/",
    "title": "باند اینفینیتی اصل | نمایندگی اینفینیتی در لاله استور",
    "description": "خرید باند اینفینیتی (Infinity) اصل با 12 ماه ضمانت صوت ایران؛ باند گرد 4، 5 و 6.5 اینچ و بیضی 6×9 سری Alpha، Primus، Reference و Kappa با قیمت روز.",
    "focus": "باند اینفینیتی,بلندگو اینفینیتی",
    "block": block("\n".join([
        "<h2>مدل‌های موجود باند اینفینیتی</h2>",
        P + "باند اینفینیتی در لاله استور در چهار سری موجود است: سری Alpha با 4 اهم و حساسیت 90 تا 91 دسی بل برای جایگزینی ساده باند فابریک، "
        "و سری‌های Primus، Reference و Kappa با 3 اهم و حساسیت 91 تا 94 دسی بل که با رادیو پخش صدای بلندتری می‌دهند و توان آمپلی فایر را هم می‌گیرند. "
        "باند گرد 4، 5 و 6.5 اینچ و بیضی 6×9 (تا 120 وات RMS در Kappa 693M) موجود است و همه 12 ماه ضمانت دارند. لاله استور "
        + a(INFHUB, "نمایندگی اینفینیتی") + " است؛ قیمت روز هر مدل در صفحه همان محصول آمده است.</p>",
        table(CATHEAD, inf_rows),
        "<h3>راهنمای انتخاب</h3>",
        "<ul>"
        f"<li>{a(SPKP, 'بهترین باند ماشین')}: انتخاب باند گرد و بیضی، با آمپ و بدون آمپ</li>"
        f"<li>{a(INFHUB, 'نمایندگی اینفینیتی')}: همه محصولات اینفینیتی در لاله استور</li>"
        f"<li>محصولات هم‌برند: {a('/component/infinity-component/', 'کامپوننت اینفینیتی')}، {a('/car-subwoofer/sub-woofer-infinity/', 'ساب ووفر اینفینیتی')} و {a('/amplifier/amplifier-infinity/', 'آمپلی فایر اینفینیتی')}</li>"
        "</ul>",
        "<h3>سؤالات متداول باند اینفینیتی</h3>",
        "<p><strong>گارانتی باند اینفینیتی در لاله استور چیست؟</strong><br>همه باندهای این دسته 12 ماه ضمانت دارند؛ نام دقیق ضمانت هر مدل (صوت ایران یا صوت ایران کیش) در صفحه همان محصول نوشته شده است.</p>",
        "<p><strong>کدام باند اینفینیتی بدون آمپلی فایر صدای بهتری می‌دهد؟</strong><br>برای کار بدون آمپ، حساسیت بالا و مقاومت 3 اهم مهم‌تر از توان RMS است؛ مثل Reference 9633ix و Kappa 693M (94 دسی بل، 3 اهم)، Primus 693M (93 دسی بل) و Reference 4032CFX (92 دسی بل).</p>",
        "<p><strong>باند بیضی 6×9 اینفینیتی کدام است؟</strong><br>Primus 693M (60 وات RMS)، Reference 9633ix (100 وات RMS) و Kappa 693M (120 وات RMS)، هر سه 3 اهم و سه راهه.</p>",
        REL,
    ])),
}

hub = {
    "id": 3013, "url": S + INFHUB,
    "title": "نمایندگی اینفینیتی در تهران | آدرس و محصولات Infinity",
    "description": "نمایندگی اینفینیتی (Infinity) در تهران: لاله استور، میدان امام خمینی، نرسیده به پاساژ لباف، پلاک 23. باند، ساب، کامپوننت و آمپ اینفینیتی با قیمت روز.",
    "focus": "نمایندگی اینفینیتی در تهران,نمایندگی اینفینیتی",
    "block": block("\n".join([
        "<h2>نمایندگی اینفینیتی در تهران: آدرس لاله استور</h2>",
        P + "آدرس فروشگاه: تهران، میدان امام خمینی، ضلع شمال شرقی، نرسیده به پاساژ لباف، فروشگاه لاله، پلاک 23. تلفن: 021-33917554. "
        "ساعت کاری غیر از ایام تعطیل و جمعه‌ها از 10:00 تا 19:00 است (از صفحه " + a("/contact-us/", "تماس با ما") + ").</p>",
        "<h3>سیستم صوتی خودرو اینفینیتی</h3>",
        "<ul>"
        f"<li>{a('/car-speaker/infinity-car-speakers/', 'باند اینفینیتی')}</li>"
        f"<li>{a('/car-subwoofer/sub-woofer-infinity/', 'ساب ووفر اینفینیتی')}</li>"
        f"<li>{a('/component/infinity-component/', 'کامپوننت اینفینیتی')}</li>"
        f"<li>{a('/amplifier/amplifier-infinity/', 'آمپلی فایر اینفینیتی')}</li>"
        "</ul>",
        "<h3>راهنماهای خرید</h3>",
        "<ul>"
        f"<li>{a(SPKP, 'بهترین باند ماشین')}</li>"
        f"<li>{a('/best-car-subwoofer/', 'بهترین ساب ووفر ماشین')}</li>"
        f"<li>{a('/best-car-component/', 'بهترین کامپوننت ماشین')}</li>"
        f"<li>{a('/best-car-amplifier/', 'بهترین آمپلی فایر ماشین')}</li>"
        "</ul>",
        "<h3>محصولات پرطرفدار موجود</h3>",
        "<ul>"
        f"<li>{a('/infinity-kappa-693m/', 'باند بیضی اینفینیتی Kappa 693M')}</li>"
        f"<li>{a('/infinity-reference-9633ix/', 'باند بیضی اینفینیتی Reference 9633ix')}</li>"
        f"<li>{a('/infinity-primus-1270/', 'ساب اینفینیتی Primus 1270')}</li>"
        f"<li>{a('/infinity-reference-123wsl/', 'ساب کم عمق اینفینیتی Reference 123WSL')}</li>"
        f"<li>{a('/infinity-reference-6530cx/', 'کامپوننت اینفینیتی Reference 6530CX')}</li>"
        f"<li>{a('/infinity-alpha-2804a/', 'آمپلی فایر اینفینیتی Alpha 2804A')}</li>"
        "</ul>",
    ])),
}
tag3025 = {"id": 3025, "url": S + "/برچسب-محصولات/نمایندگی-خودرو-اینفینیتی-در-ایران/",
           "robots": ["noindex", "follow"],
           "block": block(P + "همه محصولات اینفینیتی و آدرس فروشگاه در صفحه " + a(INFHUB, "نمایندگی اینفینیتی در تهران") + " آمده است.</p>")}
dlink = {"id": 7023, "url": S + "/modem/d-link-modem/",
         "title": "مودم دی لینک | قیمت روز مودم D-Link ADSL و VDSL",
         "description": "مودم دی لینک (D-Link) اصل؛ مودم ADSL، VDSL و 4G با مشخصات کامل و قیمت روز در لاله استور. مدل‌های موجود با 36 ماه ضمانت.",
         "focus": "مودم دی لینک,قیمت مودم دی لینک,مودم dlink"}
blog_sync = {"terms": [["product_cat", 3082], ["product_cat", 3118], ["product_tag", 3023]], "insert": REL}

products = [
    {"id": 56618, "title": "آمپلی فایر اینفینیتی Alpha 2804A | مشخصات و قیمت روز",
     "description": "آمپلی فایر اینفینیتی Alpha 2804A چهار کانال با 70 وات RMS در هر کانال (4 اهم)؛ 12 ماه ضمانت صوت ایران کیش. مشخصات و قیمت روز، نمایندگی اینفینیتی.",
     "focus": "آمپلی فایر اینفینیتی Alpha 2804A,آمپ اینفینیتی,infinity alpha 2804a",
     "block": block("\n".join([
         spec("مشخصات آمپلی فایر اینفینیتی Alpha 2804A", [["تعداد کانال", "4"], ["RMS در 4 اهم", "70W × 4"], ["ضمانت", "12 ماه ضمانت صوت ایران کیش"]]),
         P + "با 70 وات RMS در هر کانال (4 اهم)، Alpha 2804A برای راه‌اندازی 4 بلندگو یا 2 کامپوننت مناسب است. مدل‌های دیگر را در دسته "
         + a("/amplifier/amplifier-infinity/", "آمپلی فایر اینفینیتی") + " و راهنما را در " + a("/best-car-amplifier/", "بهترین آمپلی فایر ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/jbl-concert-a704/", "آمپلی فایر جی بی ال Concert A704") + "، " + a("/kenwood-kac-ps804ex/", "آمپلی فایر کنوود 804") + ".</p>",
         "<h2>سؤالات متداول</h2>",
         "<h3>آمپ اینفینیتی Alpha 2804A چند کانال و چند وات است؟</h3>",
         "<p>چهار کانال؛ 70 وات RMS در هر کانال در مقاومت 4 اهم.</p>",
         "<h3>گارانتی آمپ اینفینیتی Alpha 2804A چیست؟</h3>",
         "<p>12 ماه ضمانت صوت ایران کیش.</p>",
     ]))},
    {"id": 57023, "title": "باند کنوود 1366 KFC-S1366 | مشخصات و قیمت روز",
     "description": "باند کنوود 1366 (KFC-S1366) سایز 13 سانت 2Way با 30 وات RMS، حساسیت 89dB و 4 اهم؛ 18 ماه ضمانت نت الکترونیک. قیمت روز، نمایندگی کنوود.",
     "focus": "باند کنوود 1366,کنوود 1366,KFC-S1366",
     "block": block("\n".join([
         spec("مشخصات باند کنوود 1366", [["سایز", "13 سانت (5 اینچ)"], ["نوع", "کواکسیال 2Way"], ["توان RMS", "30W"], ["حداکثر توان", "260W"], ["مقاومت", "4ohm"],
                                          ["حساسیت", "89dB"], ["عمق نصب", "43.7mm"], ["ضمانت", "18 ماه ضمانت نت الکترونیک"]]),
         P + "عمق نصب 43.7 میلی متر و حساسیت 89 دسی بل یعنی باند کنوود 1366 برای جای باند 13 سانت درب‌ها و اتصال مستقیم به رادیو پخش مناسب است. "
         "مدل‌های دیگر را در دسته " + a("/car-speaker/kenwood-car-speaker/", "باند کنوود") + " و راهنما را در " + a(SPKP, "بهترین باند ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/باند-کنوود-1666/", "باند کنوود 1666") + "، " + a("/infinity-primus-503f/", "باند اینفینیتی Primus 503F") + ".</p>",
     ]))},
    {"id": 56553, "title": "باند اینفینیتی Alpha 6530 سه راهه | مشخصات و قیمت روز",
     "description": "باند اینفینیتی Alpha 6530 کواکسیال 3Way با 40 وات RMS، 290 وات حداکثر، 4 اهم و حساسیت 91dB؛ 12 ماه ضمانت صوت ایران کیش. قیمت روز.",
     "focus": "باند اینفینیتی Alpha 6530,infinity alpha 6530,باند اینفینیتی آلفا 6530",
     "block": block("\n".join([
         spec("مشخصات باند اینفینیتی Alpha 6530", [["نوع", "کواکسیال 3Way"], ["توان RMS", "40W"], ["حداکثر توان", "290W"], ["مقاومت", "4ohm"],
                                                    ["حساسیت", "91dB"], ["پاسخ فرکانسی", "55Hz – 20000Hz"], ["ضمانت", "12 ماه ضمانت صوت ایران کیش"]]),
         P + "حساسیت 91 دسی بل یعنی Alpha 6530 با خروجی خود رادیو پخش صدای کافی می‌دهد و برای جایگزینی باند فابریک بدون آمپ مناسب است. "
         "مدل‌های دیگر را در دسته " + a("/car-speaker/infinity-car-speakers/", "باند اینفینیتی") + " و راهنما را در " + a(SPKP, "بهترین باند ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/infinity-alpha-603/", "باند اینفینیتی Alpha 603") + "، " + a("/jbl-stage1-621f/", "باند جی بی ال Stage1 621F") + ".</p>",
         "<h2>سؤالات متداول</h2>",
         "<h3>باند Infinity Alpha 6530 چند وات است؟</h3>",
         "<p>40 وات RMS و 290 وات حداکثر توان، در مقاومت 4 اهم.</p>",
         "<h3>Infinity Alpha 6530 چند راهه است؟</h3>",
         "<p>کواکسیال سه راهه (3Way) با پاسخ فرکانسی 55 تا 20000 هرتز.</p>",
     ]))},
    {"id": 56556, "title": "کامپوننت اینفینیتی Alpha 650C | مشخصات و قیمت روز",
     "description": "کامپوننت اینفینیتی Alpha 650C سایز 6.5 اینچ 2Way با 45 وات RMS، 4 اهم و حساسیت 91dB؛ 12 ماه ضمانت صوت ایران کیش. قیمت روز، نمایندگی اینفینیتی.",
     "focus": "کامپوننت اینفینیتی Alpha 650C,کامپوننت اینفینیتی آلفا 650,infinity alpha 650c",
     "block": block("\n".join([
         spec("مشخصات کامپوننت اینفینیتی Alpha 650C", [["سایز", "6.5 اینچ"], ["نوع", "کامپوننت 2Way"], ["توان RMS", "45W"], ["حداکثر توان", "315W"], ["مقاومت", "4ohm"],
                                                        ["حساسیت", "91dB"], ["پاسخ فرکانسی", "55Hz – 20000Hz"], ["ضمانت", "12 ماه ضمانت صوت ایران کیش"]]),
         P + "حساسیت 91 دسی بل یعنی Alpha 650C با رادیو پخش هم صدای کافی می‌دهد؛ با آمپلی فایر حدود 45 وات RMS در هر کانال بهتر جواب می‌دهد. "
         "مدل‌های دیگر را در دسته " + a("/component/infinity-component/", "کامپوننت اینفینیتی") + " و راهنما را در " + a("/best-car-component/", "بهترین کامپوننت ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/infinity-reference-6530cx/", "کامپوننت اینفینیتی Reference 6530CX") + "، " + a("/jbl-stage3-607cf/", "کامپوننت جی بی ال Stage3 607CF") + ".</p>",
     ]))},
]
for p in products:
    assert len(p["title"]) <= 60 and len(p["description"]) <= 160, (p["id"], len(p["title"]), len(p["description"]))
for c in (cat3080, hub, dlink):
    assert len(c["title"]) <= 60 and len(c["description"]) <= 160, (c["id"], len(c["title"]), len(c["description"]))

R = {48973: ("/میکروفون-یقه-ای-بویا-مدل-by-v20-v2-0/", "میکروفون یقه ای بویا BY-V20 V2.0"),
     48394: ("/میکروفون-یقه-ای-بویا-مدل-omic-u/", "میکروفون یقه ای بویا Omic U"),
     55669: ("/boya-mini-2-02/", "میکروفون بویا Mini 2-02"),
     53031: ("/d-link-dsl-124-modem-router/", "مودم دی لینک DSL-124"),
     52564: ("/modem-tp-link-td-w9960/", "مودم تی پی لینک TD-W9960"),
     55588: ("/harman-kardon-aura-studio-5-speaker/", "اسپیکر هارمن کاردن Aura Studio 5"),
     38100: ("/اسپیکر-بلوتوثی-قابل-حمل-ساندتک-پرودو-مدل-soundtec-soul/", "اسپیکر بلوتوثی پرودو SoundTec Soul"),
     47373: ("/محافظ-4-خانه-ارت-دار-پارت-الکتریک-1-8-متری/", "محافظ 4 خانه ارت دار پارت الکتریک"),
     47303: ("/محافظ-برق-6-خانه-پارت-الکتریک-1-8-متری/", "محافظ برق 6 خانه پارت الکتریک")}


def oos_block(reps):
    lis = "".join(f'<li><a href="{S}{R[r][0]}">{R[r][1]}</a></li>' for r in reps)
    return block('<div style="border:1px solid #e3e3e3;border-radius:10px;padding:12px 16px;margin:0 0 1.5em;background:#fafafa">'
                 '<p style="margin:0 0 6px;font-weight:700">این مدل در حال حاضر موجود نیست.</p>'
                 '<p style="margin:0 0 6px">مدل‌های موجود هم‌رده:</p>'
                 f'<ul style="margin:0">{lis}</ul></div>')


T = " (مدل قدیمی) | لاله استور"
MIC = [48973, 48394, 55669]
MOD = [53031, 52564]
oos_plan = [
    (47467, 42, "مشخصات تبدیل AV به HDMI ای فورتک", []),
    (49047, 104, "مشخصات میکروفون یقه ای بویا BY-V30", MIC),
    (48758, 57, "مشخصات میکروفون بویا Mini 12 Combo", MIC),
    (46395, 37, "مشخصات پلی استیشن 5 اسلیم دیجیتال", []),
    (46929, 43, "مشخصات میکروفون بویا BOYALINK A1", MIC),
    (45449, 37, "مشخصات میکروفون یقه ای بویا BOYAMIC", MIC),
    (53226, 165, "مشخصات مودم دی لینک DSL-224", MOD),
    (46323, 74, "مشخصات ایکس باکس سری اس 1 ترابایت", []),
    (52978, 38, "مشخصات مودم 4G تی پی لینک MR100", MOD),
    (49301, 38, "مشخصات میکروفون بویا Mini 14", MIC),
    (47918, 30, "مشخصات دانگل MHL HDMI آی فورتک", []),
    (46879, 126, "مشخصات پلی استیشن 5 پرو", []),
    (50671, 40, "مشخصات میکروفون بویا BY-PM500", []),
    (48066, 50, "مشخصات کلید دو پل پارت الکتریک برکه", []),
    (47075, 40, "مشخصات میکروفون بویا BOYALINK A2", MIC),
    (21201, 279, "مشخصات هدفون جی بی ال Live 500BT", []),
    (55170, 41, "مشخصات مودم تی پی لینک TD-W9950", MOD),
    (52525, 30, "مشخصات محافظ برق فروزش FR231", [47373, 47303]),
    (18428, 32, "مشخصات پاوربانک تسکو TP 865", []),
    (52259, 21, None, MIC), (53294, 7, None, MOD), (44936, 15, None, [55588, 38100]),
    (39811, 29, None, []), (33488, 19, None, []), (26878, 5, None, []),
]
oos = []
for pid, imp, stem, reps in oos_plan:
    t = stem + T if stem else None
    assert t is None or len(t) <= 60, (pid, len(t))
    oos.append({"id": pid, "imp12": imp, "title": t, "reps": reps, "block": oos_block(reps) if reps else None})
skipped = {"56161": "published 2026-09-29 (< 6 months) and out of stock -> no block",
           "56346": "JBL Stage3 627 (priority product) is out of stock and published 2026-10-17 (< 6 months) -> no block; replaced by 56556"}
os.makedirs("seo/blocks", exist_ok=True)
json.dump({"cat3080": cat3080, "hub": hub, "tag3025": tag3025, "dlink": dlink, "blog_sync": blog_sync, "products": products,
           "oos": oos, "skipped": skipped}, open("seo/blocks/2026-12-06.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(products), len(oos))
