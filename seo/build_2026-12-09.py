#!/usr/bin/env python3
"""Daily SEO run 2026-12-09 (oldest pending priority items first).
Output: seo/blocks/2026-12-09.json, applied from the logged-in wp-admin tab."""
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

# ======================= 2026-12-09 =======================
INFHUB = "/برچسب-محصولات/نمایندگی-اینفینیتی-در-تهران/"
SUBP, SPKP, COMPP = "/best-car-subwoofer/", "/best-car-speaker/", "/best-car-component/"
W_INF = "12 ماه ضمانت صوت ایران کیش"

sub_rows = [
    [model("ساب اینفینیتی", "Alpha 121W", "/infinity-alpha-121w/"), "12 اینچ", "250", "4", "90"],
    [model("ساب اینفینیتی", "Primus 1270", "/infinity-primus-1270/"), "12 اینچ", "300", "4", "91"],
    [model("ساب کم عمق اینفینیتی", "Reference 123WSL", "/infinity-reference-123wsl/"), "12 اینچ", "400", "2 / 4", "85"],
]
cat3113 = {
    "id": 3113, "url": S + "/car-subwoofer/sub-woofer-infinity/",
    "title": "ساب ووفر اینفینیتی اصل | نمایندگی اینفینیتی در لاله استور",
    "description": "ساب ووفر اینفینیتی (Infinity) اصل با 12 ماه ضمانت صوت ایران کیش؛ ساب 12 اینچ Alpha 121W، Primus 1270 و Reference 123WSL کم عمق با قیمت روز.",
    "focus": "ساب ووفر اینفینیتی,ساب اینفینیتی,قیمت ساب اینفینیتی",
    "block": block("\n".join([
        "<h2>مقایسه ساب ووفرهای اینفینیتی موجود</h2>",
        P + "هر سه ساب ووفر اینفینیتی موجود در لاله استور سایز 12 اینچ هستند و مثل هر ساب دیگری با آمپلی فایر و باکس کار می‌کنند. "
        "Alpha 121W با 250 وات RMS برای شروع سیستم صوتی مناسب است، Primus 1270 با 300 وات RMS و حساسیت 91 دسی بل با همان آمپ بیس بلندتری می‌دهد "
        "و Reference 123WSL با 400 وات RMS و عمق نصب 82.5 میلی متر برای جای کم ساخته شده است. همه با " + W_INF + " عرضه می‌شوند؛ لاله استور "
        + a(INFHUB, "نمایندگی اینفینیتی") + " است و قیمت روز هر مدل در صفحه همان محصول آمده است.</p>",
        table(CATHEAD, sub_rows),
        "<h3>راهنمای انتخاب</h3>",
        "<ul>"
        f"<li>{a(SUBP, 'بهترین ساب ووفر ماشین')}: انتخاب سایز، توان و امپدانس ساب</li>"
        f"<li>{a(INFHUB, 'نمایندگی اینفینیتی')}: همه محصولات اینفینیتی در لاله استور</li>"
        f"<li>محصولات هم‌برند: {a('/car-speaker/infinity-car-speakers/', 'باند اینفینیتی')}، {a('/component/infinity-component/', 'کامپوننت اینفینیتی')} و {a('/amplifier/amplifier-infinity/', 'آمپلی فایر اینفینیتی')}</li>"
        "</ul>",
        "<h3>سؤالات بیشتر درباره ساب اینفینیتی</h3>",
        "<p><strong>گارانتی ساب اینفینیتی در لاله استور چیست؟</strong><br>هر سه مدل با " + W_INF + " عرضه می‌شوند.</p>",
        "<p><strong>پرتوان‌ترین ساب اینفینیتی کدام است؟</strong><br>Reference 123WSL با 400 وات RMS و 1200 وات حداکثر توان؛ مقاومت آن 2 یا 4 اهم است.</p>",
        "<p><strong>ساب اینفینیتی چند اینچ است؟</strong><br>همه مدل‌های موجود 12 اینچ هستند: Alpha 121W، Primus 1270 و Reference 123WSL (کم عمق).</p>",
    ])),
}

def faq(items):
    out = ["<h2>سؤالات متداول</h2>"]
    for q, ans in items:
        out += [f"<h3>{q}</h3>", f"<p>{ans}</p>"]
    return out

products = [
    {"id": 56555, "title": "باند بیضی اینفینیتی Primus 693M | مشخصات و قیمت روز",
     "description": "باند بیضی اینفینیتی پریموس Primus 693M سایز 6×9 سه راهه با 60 وات RMS، 3 اهم و حساسیت 93dB؛ 12 ماه ضمانت صوت ایران کیش. قیمت روز، نمایندگی اینفینیتی.",
     "focus": "باند اینفینیتی پریموس,باند بیضی اینفینیتی Primus 693M,infinity primus 693m",
     "block": block("\n".join([
         spec("مشخصات باند بیضی اینفینیتی Primus 693M", [["سایز", "6×9 اینچ"], ["نوع", "کواکسیال 3Way"], ["توان RMS", "60W"], ["حداکثر توان", "180W"], ["مقاومت", "3ohm"],
                                                          ["حساسیت", "93dB"], ["پاسخ فرکانسی", "50Hz – 20000Hz"], ["ضمانت", W_INF]]),
         P + "حساسیت 93 دسی بل و مقاومت 3 اهم یعنی Primus 693M با خروجی خود رادیو پخش صدای بلندی می‌دهد و برای طاقچه عقب بدون آمپ مناسب است. "
         "مدل‌های دیگر را در دسته " + a("/car-speaker/infinity-car-speakers/", "باند اینفینیتی") + " و راهنما را در " + a(SPKP, "بهترین باند ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/infinity-kappa-693m/", "باند بیضی اینفینیتی Kappa 693M") + "، " + a("/infinity-reference-9633ix/", "باند بیضی اینفینیتی Reference 9633ix") + ".</p>",
         *faq([("باند اینفینیتی پریموس 693M چند وات است؟", "60 وات RMS و 180 وات حداکثر توان، در مقاومت 3 اهم."),
               ("باند اینفینیتی پریموس 693M چند راهه است؟", "کواکسیال سه راهه (3Way) در سایز بیضی 6×9 اینچ با پاسخ فرکانسی 50 تا 20000 هرتز.")]),
     ]))},
    {"id": 13783, "title": "کامپوننت جی بی ال 609 GTO609C | مشخصات و قیمت روز",
     "description": "کامپوننت جی بی ال 609 (GTO609C) سایز 16 سانت 2Way با 90 وات RMS، 3 اهم و حساسیت 92dB؛ 12 ماه ضمانت صوت ایران کیش. قیمت روز، نمایندگی جی بی ال.",
     "focus": "کامپوننت جی بی ال 609,jbl gto609c,کامپوننت جی بی ال",
     "block": block("\n".join([
         spec("مشخصات کامپوننت جی بی ال 609", [["سایز", "16 سانت (6 اینچ)"], ["نوع", "کامپوننت 2Way"], ["توان RMS", "90W"], ["حداکثر توان", "270W"], ["مقاومت", "3ohm"],
                                               ["حساسیت", "92dB"], ["پاسخ فرکانسی", "53Hz – 21000Hz"], ["ضمانت", W_INF]]),
         P + "با 90 وات RMS و مقاومت 3 اهم، کامپوننت جی بی ال 609 با آمپلی فایر 4 کانال یا 2 کانال بهترین نتیجه را می‌دهد و حساسیت 92 دسی بل آن با رادیو پخش هم صدای کافی دارد. "
         "مدل‌های دیگر را در دسته " + a("/component/jbl-component/", "کامپوننت جی بی ال") + " و راهنما را در " + a(COMPP, "بهترین کامپوننت ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/jbl-club-64c/", "کامپوننت جی بی ال Club 64C") + "، " + a("/jbl-stage3-607cf/", "کامپوننت جی بی ال Stage3 607CF") + ".</p>",
         *faq([("کامپوننت جی بی ال 609 چند وات RMS است؟", "90 وات RMS و 270 وات حداکثر توان، در مقاومت 3 اهم."),
               ("کامپوننت جی بی ال 609 بدون آمپ کار می‌کند؟", "حساسیت 92 دسی بل و مقاومت 3 اهم اجازه اتصال به رادیو پخش را می‌دهد، ولی توان 90 وات RMS آن فقط با آمپلی فایر کامل استفاده می‌شود.")]),
     ]))},
    {"id": 56485, "title": "باند جی بی ال Club 6520 | مشخصات و قیمت روز",
     "description": "باند جی بی ال JBL Club 6520 سایز 16 سانت 2Way با 50 وات RMS، 3 اهم و حساسیت 92dB؛ 12 ماه ضمانت صوت ایران کیش. قیمت روز، نمایندگی جی بی ال.",
     "focus": "jbl club 6520,باند جی بی ال Club 6520,باند جی بی ال کلاب 6520",
     "block": block("\n".join([
         spec("مشخصات باند جی بی ال Club 6520", [["سایز", "16 سانت (6.5 اینچ)"], ["نوع", "کواکسیال 2Way"], ["توان RMS", "50W"], ["حداکثر توان", "150W"], ["مقاومت", "3ohm"],
                                                 ["حساسیت", "92dB"], ["پاسخ فرکانسی", "55Hz – 20000Hz"], ["ضمانت", W_INF]]),
         P + "حساسیت 92 دسی بل و مقاومت 3 اهم یعنی Club 6520 با خروجی رادیو پخش صدای بلندتری از باند 4 اهم معمولی می‌دهد؛ برای جایگزینی باند درب بدون آمپ مناسب است. "
         "مدل‌های دیگر را در دسته " + a("/car-speaker/jbl-car-speaker/", "باند جی بی ال") + " و راهنما را در " + a(SPKP, "بهترین باند ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/jbl-stage1-621f/", "باند جی بی ال Stage1 621F") + "، " + a("/jbl-stadium-62f/", "باند جی بی ال Stadium 62F") + ".</p>",
     ]))},
    {"id": 56740, "title": "باند گرد کاروزریا CRX-616 | مشخصات و قیمت روز",
     "description": "باند گرد کاروزریا CRX-616 سایز 16 سانت 3Way با 70 وات RMS، 360 وات حداکثر، 4 اهم و حساسیت 89dB؛ 12 ماه گارانتی. قیمت روز در لاله استور.",
     "focus": "باند کاروزریا 616,باند گرد کاروزریا CRX-616,بلندگو کاروزریا 616",
     "block": block("\n".join([
         spec("مشخصات باند کاروزریا CRX-616", [["سایز", "16 سانت (6.5 اینچ)"], ["نوع", "کواکسیال 3Way"], ["توان RMS", "70W"], ["حداکثر توان", "360W"], ["مقاومت", "4ohm"],
                                               ["حساسیت", "89dB"], ["پاسخ فرکانسی", "60Hz – 20000Hz"], ["ضمانت", "12 ماه گارانتی"]]),
         P + "CRX-616 با مقاومت 4 اهم مستقیم به رادیو پخش وصل می‌شود و برای جای باند 16 سانت درب‌ها مناسب است. "
         "مدل‌های دیگر را در دسته " + a("/car-speaker/car-speaker-carozeria/", "باند کاروزریا") + " و راهنما را در " + a(SPKP, "بهترین باند ماشین") + " ببینید.</p>",
         P + "مدل‌های مشابه موجود: " + a("/carozeria-crx-626/", "باند گرد کاروزریا CRX-626") + "، " + a("/carozeria-crx-505/", "باند گرد کاروزریا CRX-505") + ".</p>",
     ]))},
]
for p in products:
    assert len(p["title"]) <= 60 and len(p["description"]) <= 160, (p["id"], len(p["title"]), len(p["description"]))
assert len(cat3113["title"]) <= 60 and len(cat3113["description"]) <= 160, (len(cat3113["title"]), len(cat3113["description"]))

# Pioneer cross-link (head units): appended inside the existing ls-seo block
HU = ('<h3>باند و ساب مناسب برای این پخش</h3>' + P + 'برای این پخش، باند و ساب جی بی ال و اینفینیتی را ببینید: '
      + a('/car-speaker/jbl-car-speaker/', 'باند جی بی ال') + '، ' + a('/car-speaker/infinity-car-speakers/', 'باند اینفینیتی') + '، '
      + a('/component/jbl-component/', 'کامپوننت جی بی ال') + '، ' + a('/component/infinity-component/', 'کامپوننت اینفینیتی') + '، '
      + a('/car-subwoofer/sub-woofer-jbl/', 'ساب ووفر جی بی ال') + ' و ' + a('/car-subwoofer/sub-woofer-infinity/', 'ساب ووفر اینفینیتی') + '. '
      'باندهای بیضی ' + a('/infinity-kappa-693m/', 'اینفینیتی Kappa 693M') + ' و ' + a('/infinity-reference-9633ix/', 'اینفینیتی Reference 9633ix')
      + ' با حساسیت 94 دسی بل و مقاومت 3 اهم، با توان خود رادیو پخش هم صدای بلندی می‌دهند.</p>')
pioneer = [{"id": 15448, "insert": HU}, {"id": 11782, "insert": HU}]

modems = [
    {"id": 7022, "url": S + "/modem/tp-link-modem/", "title": "مودم تی پی لینک | قیمت روز مودم TP-Link ADSL و VDSL",
     "description": "مودم تی پی لینک (TP-Link) اصل؛ مودم VDSL و ADSL مثل TD-W9960 با 36 ماه ضمانت آیهان گستر و قیمت روز در لاله استور.",
     "focus": "مودم تی پی لینک,قیمت مودم تی پی لینک,مودم tp-link"},
    {"id": 7021, "url": S + "/modem/", "title": "خرید مودم | قیمت روز مودم VDSL و ADSL در لاله استور",
     "description": "خرید مودم VDSL و ADSL اصل تی پی لینک و دی لینک با قیمت روز و 36 ماه ضمانت؛ مقایسه مشخصات مودم‌های موجود در لاله استور.",
     "focus": "خرید مودم,قیمت مودم,مودم vdsl"},
]
for m in modems:
    assert len(m["title"]) <= 60 and len(m["description"]) <= 160, (m["id"], len(m["title"]), len(m["description"]))

R = {48973: ("/میکروفون-یقه-ای-بویا-مدل-by-v20-v2-0/", "میکروفون یقه ای بویا BY-V20 V2.0"),
     48524: ("/میکروفون-یقه-ای-بویا-مدل-by-v10-v2/", "میکروفون یقه ای بویا BY-V10 V2.0"),
     55669: ("/boya-mini-2-02/", "میکروفون بویا Mini 2-02"),
     55588: ("/harman-kardon-aura-studio-5-speaker/", "اسپیکر هارمن کاردن Aura Studio 5"),
     38100: ("/اسپیکر-بلوتوثی-قابل-حمل-ساندتک-پرودو-مدل-soundtec-soul/", "اسپیکر بلوتوثی پرودو SoundTec Soul"),
     47163: ("/محافظ-برق-یخچال-2-خانه-پارت-الکتریک-1-8-متری/", "محافظ برق یخچال 2 خانه پارت الکتریک"),
     47373: ("/محافظ-4-خانه-ارت-دار-پارت-الکتریک-1-8-متری/", "محافظ 4 خانه ارت دار پارت الکتریک"),
     51641: ("/محافظ-ولتاژ-و-جریان-تکفاز-63-آمپر-jiuji/", "محافظ ولتاژ و جریان تکفاز 63 آمپر jiuji"),
     48325: ("/محافظ-کولر-گازی-16-آمپر-پارت-الکتریک/", "محافظ کولر گازی 16 آمپر پارت الکتریک"),
     57462: ("/jbl-club-194t/", "تیوتر جی بی ال Club 194T")}


def oos_block(reps):
    lis = "".join(f'<li><a href="{S}{R[r][0]}">{R[r][1]}</a></li>' for r in reps)
    return block('<div style="border:1px solid #e3e3e3;border-radius:10px;padding:12px 16px;margin:0 0 1.5em;background:#fafafa">'
                 '<p style="margin:0 0 6px;font-weight:700">این مدل در حال حاضر موجود نیست.</p>'
                 '<p style="margin:0 0 6px">مدل‌های موجود هم‌رده:</p>'
                 f'<ul style="margin:0">{lis}</ul></div>')


T = " (مدل قدیمی) | لاله استور"
MIC = [48973, 48524, 55669]
oos_plan = [
    (47360, 3, None, [47163, 47373]),
    (46484, 7, None, []), (46456, 29, None, []),
    (50914, 12, None, []), (39823, 6, None, []), (39622, 3, None, []),
    (53539, 20, None, MIC),
    (53499, 31, "مشخصات میکروفون بویا BOYALINK 3-02", MIC),
    (49096, 37, "مشخصات محافظ ولتاژ 30A پارت الکتریک", [51641, 48325]),
    (48225, 47, "مشخصات خازن ام بی آکوستیک MBA-9300", []),
    (48217, 35, "مشخصات خازن ام بی آکوستیک MBA-6700", []),
    (45155, 4, None, [55588, 38100]),
    (43031, 0, None, []),
    (42995, 198, "مشخصات تیوتر پایونیر TS-S20", [57462]),
    (42822, 51, "مشخصات میکروفون بویا BY-M1 Pro II", MIC),
    (42186, 13, None, MIC), (42157, 2, None, MIC),
    (42122, 30, "مشخصات دسته PS5 صورتی DualSense", []),
    (42109, 32, "مشخصات دسته PS5 قرمز متالیک", []),
    (42065, 218, "مشخصات دسته PS5 خاکستری ارتشی", []),
    (42024, 2, None, []), (42013, 8, None, []), (41999, 14, None, []), (41977, 4, None, []),
]
oos = []
for pid, imp, stem, reps in oos_plan:
    t = stem + T if stem else None
    assert t is None or len(t) <= 60, (pid, len(t))
    oos.append({"id": pid, "imp12": imp, "title": t, "reps": reps, "noindex": imp == 0,
                "block": oos_block(reps) if reps else None})
skipped = {"56151": "TP-Link LS1008G published 2026-09-29 (< 6 months) -> no block"}
os.makedirs("seo/blocks", exist_ok=True)
json.dump({"cat3113": cat3113, "products": products, "pioneer": pioneer, "modems": modems, "oos": oos, "skipped": skipped},
          open("seo/blocks/2026-12-09.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(products), len(oos))
