# Builds seo/keywords.json: the keyword map approved by Mohammad (1405-09-18 / 2026-12-09).
# GSC numbers: property https://lalehstore.com/, 2026-09-07 .. 2026-12-06 (90 days). None = no impressions.
# Row: [keyword, impressions, position, role]; role: main | sub | size | post (article) | hub (dealer tag page)
import json, pathlib

BRANDS = {"jbl": ("جی بی ال", "jbl"), "infinity": ("اینفینیتی", "infinity"),
          "kenwood": ("کنوود", "kenwood"), "carozeria": ("کاروزریا", "carozeria")}
# round speaker sizes: inch <-> cm (Mohammad: 4/10, 5/13, 6/16, 6.5/16.5)
SIZES = [("4", "10"), ("5", "13"), ("6", "16"), ("6.5", "16.5")]


def size_forms(inch, cm, suffix=""):
    s = (" " + suffix) if suffix else ""
    return [f"باند {inch} اینچ{s}", f"باند {inch} اینچی{s}", f"باند {cm} سانت{s}",
            f"باند {cm} سانتی{s}", f"باند {cm} سانتیمتر{s}"]


def size_rows(brand_fa=None):
    rows = []
    for inch, cm in SIZES:
        forms = size_forms(inch, cm, brand_fa or "")
        if not brand_fa:
            forms += [f"خرید باند {cm} سانت", f"قیمت باند {cm} سانت"]
        rows.append({"size": f"{inch} اینچ / {cm} سانت", "forms": forms})
    return rows


def g(name, page_id, url, status, note, rows, sizes=None, nlb=True):
    d = {"group": name, "page_id": page_id, "url": url, "status": status, "note": note,
         "dealer_word_allowed": nlb,
         "keywords": [{"kw": r[0], "imp": r[1] if len(r) > 1 else None,
                       "pos": r[2] if len(r) > 2 else None, "role": r[3] if len(r) > 3 else "sub"} for r in rows]}
    if sizes:
        d["size_keywords"] = sizes
    return d


N = None
GROUPS = [
 g("ساب ووفر جی بی ال", 3118, "/car-subwoofer/sub-woofer-jbl/", "done", "Keyword pass needed: خرید/قیمت/jbl into title, meta, focus.", [
  ["ساب ووفر جی بی ال", 2, 18.5, "main"], ["ساب جی بی ال", 3, 20], ["خرید ساب ووفر جی بی ال"], ["خرید ساب جی بی ال"],
  ["قیمت ساب ووفر جی بی ال"], ["قیمت ساب جی بی ال"], ["ساب jbl"], ["ساب ووفر jbl"], ["بهترین ساب جی بی ال", 28, 7.0, "post"]]),
 g("باند و بلندگو جی بی ال", 3082, "/car-speaker/jbl-car-speaker/", "done", "Position 32. Add round/oval sections with size sub-headings.", [
  ["باند جی بی ال", 48, 32.1, "main"], ["خرید باند جی بی ال", 9, 6.2], ["قیمت باند جی بی ال"], ["بلندگو جی بی ال"],
  ["باند گرد جی بی ال"], ["باند بیضی جی بی ال"], ["خرید باند گرد جی بی ال"], ["خرید باند بیضی جی بی ال"],
  ["قیمت باند گرد جی بی ال"], ["قیمت باند بیضی جی بی ال"], ["باند jbl"], ["باند گرد jbl"], ["باند بیضی jbl"],
  ["نمایندگی باند جی بی ال", 44, 5.5, "hub"]], size_rows("جی بی ال")),
 g("کامپوننت جی بی ال", 3130, "/component/jbl-component/", "queue", "", [
  ["کامپوننت جی بی ال", 5, 8.4, "main"], ["قیمت کامپوننت جی بی ال", 3, 9.7], ["خرید کامپوننت جی بی ال"], ["کامپوننت jbl"],
  ["کامپوننت jbl stage 3", 1, 9]]),
 g("آمپ جی بی ال", 3067, "/amplifier/amplifier-jbl/", "queue", "", [
  ["آمپ جی بی ال", N, N, "main"], ["آمپلی فایر جی بی ال"], ["امپ 4 کانال جی بی ال"], ["آمپلی جی بی ال چهار کانال", 1, 9],
  ["قیمت آمپلی جی بی ال 4 کانال", 1, 23], ["خرید امپ جی بی ال"], ["امپ jbl"]]),
 g("ساب ووفر اینفینیتی", 3113, "/car-subwoofer/sub-woofer-infinity/", "partial", "Meta done 12-09; page block pending.", [
  ["ساب ووفر اینفینیتی", 3, 8.7, "main"], ["ساب اینفینیتی", 24, 10.1], ["قیمت ساب اینفینیتی", 12, 9.2], ["خرید ساب اینفینیتی"],
  ["خرید ساب ووفر اینفینیتی"], ["ساب infinity"]]),
 g("باند و بلندگو اینفینیتی", 3080, "/car-speaker/infinity-car-speakers/", "done", "«باند اینفینیتی» has no impressions.", [
  ["باند اینفینیتی", N, N, "main"], ["قیمت باند اینفینیتی", 2, 4.5], ["خرید باند اینفینیتی"], ["باند گرد اینفینیتی"],
  ["باند بیضی اینفینیتی"], ["خرید باند گرد اینفینیتی"], ["خرید باند بیضی اینفینیتی"], ["باند infinity"],
  ["باند اینفینیتی قدیمی", 10, 8.5]], size_rows("اینفینیتی")),
 g("کامپوننت اینفینیتی", 3128, "/component/infinity-component/", "queue", "", [
  ["کامپوننت اینفینیتی", 1, 10, "main"], ["قیمت کامپوننت اینفینیتی"], ["خرید کامپوننت اینفینیتی"], ["کامپوننت infinity"]]),
 g("آمپ اینفینیتی", 3062, "/amplifier/amplifier-infinity/", "queue", "", [
  ["آمپ اینفینیتی", 13, 9.4, "main"], ["خرید امپ اینفینیتی"], ["امپ 4 کانال اینفینیتی"], ["آمپلی فایر اینفینیتی"], ["امپ infinity"]]),
 g("باند کنوود", 3087, "/car-speaker/kenwood-car-speaker/", "done", "Position 18.", [
  ["باند کنوود", 61, 18.1, "main"], ["کنوود باند", 2, 18], ["انواع باند کنوود", 2, 13.5], ["قیمت باند کنوود"], ["خرید باند کنوود"],
  ["باند گرد کنوود"], ["باند بیضی کنوود"], ["باند kenwood"]], size_rows("کنوود")),
 g("ساب ووفر کنوود", 3122, "/car-subwoofer/sub-woofer-kenwood/", "queue", "", [
  ["ساب کنوود", N, N, "main"], ["ساب ووفر کنوود"], ["قیمت ساب کنوود"], ["خرید ساب کنوود"]]),
 g("کامپوننت کنوود", 3131, "/component/kenwood-component/", "queue", "", [
  ["کامپوننت کنوود", 1, 5, "main"], ["قیمت کامپوننت کنوود"], ["خرید کامپوننت کنوود"]]),
 g("آمپ کنوود", 3072, "/amplifier/kenwood-amplifier/", "queue", "", [
  ["آمپ کنوود", N, N, "main"], ["امپ 4 کانال کنوود"], ["امپ 2 کانال کنوود"], ["آمپلی فایر کنوود"], ["خرید امپ کنوود"]]),
 g("پخش کنوود", 3107, "/car-cd-player/kenwood-headunit/", "queue", "", [
  ["ضبط کنوود", 3, 14, "main"], ["انواع ضبط کنوود", 12, 13], ["پخش کنوود"], ["قیمت ضبط کنوود"],
  ["نمایندگی ضبط کنوود", 23, 3.1, "hub"]]),
 g("باند کاروزریا", 3086, "/car-speaker/car-speaker-carozeria/", "done", "Best brand category (position 6–8).", [
  ["باند کاروزریا", 633, 6.8, "main"], ["قیمت باند کاروزریا", 38, 7.1], ["باند گرد کاروزریا", 28, 8.1], ["بلندگو کاروزریا", 22, 7.2],
  ["باند بیضی کاروزریا", 13, 6.8], ["باند خربزه ای کاروزریا", 12, 6.6], ["خرید باند کاروزریا"]], size_rows("کاروزریا")),
 g("آمپ، بدون برند", 3059, "/amplifier/", "new", "", [
  ["آمپلی فایر ماشین", N, N, "main"], ["امپ 4 کانال"], ["امپ 2 کانال"], ["آمپ ماشین", 3, 3.3], ["آمپلی فایر", 2, 59.5],
  ["خرید امپ ماشین"], ["قیمت آمپلی فایر ماشین"], ["بهترین آمپلی فایر 4 کانال", 14, 7.1, "post"],
  ["بهترین آمپلی فایر 6 کانال", 11, 8.7, "post"]], nlb=False),
 g("ساب ووفر، بدون برند", 3110, "/car-subwoofer/", "new", "", [
  ["ساب ووفر ماشین", 2, 7, "main"], ["خرید ساب ووفر"], ["قیمت ساب ووفر"], ["بهترین ساب ووفر", 55, 5.1, "post"]], nlb=False),
 g("باند و بلندگو، بدون برند", 3077, "/car-speaker/", "new", "Size keywords without brand point here.", [
  ["باند ماشین", N, N, "main"], ["بلندگو خودرو"], ["باند گرد"], ["باند بیضی"], ["خرید باند ماشین"], ["قیمت باند ماشین"]],
  size_rows(None), nlb=False),
 g("کامپوننت، بدون برند", 3127, "/component/", "new", "", [
  ["کامپوننت", 13, 11.1, "main"], ["خرید کامپوننت"], ["قیمت کامپوننت"], ["بهترین کامپوننت", 8, 8.1, "post"]], nlb=False),
 g("مانیتور ماشین و مانیتور اندروید", 3134, "/car-monitor/", "new", "", [
  ["مانیتور اندروید", N, N, "main"], ["مانیتور ماشین"], ["مانیتور خودرو"], ["مانیتور اندروید ماشین"], ["مانیتور اندروید خودرو"],
  ["خرید مانیتور اندروید"], ["قیمت مانیتور اندروید"]], nlb=False),
 g("مانیتور اندروید کلاریون", 7312, "/car-monitor/clarion-car-monitor/", "new", "No «نمایندگی» for Clarion.", [
  ["مانیتور اندروید کلاریون", N, N, "main"], ["مانیتور کلاریون"], ["خرید مانیتور اندروید کلاریون"], ["قیمت مانیتور کلاریون"],
  ["مانیتور clarion"]], nlb=False),
 g("مانیتور اندروید جی بی ال", 7315, "/car-monitor/jbl-car-monitor/", "new", "", [
  ["مانیتور جی بی ال", 6, 6.5, "main"], ["مانیتور jbl", 8, 4.6], ["مانیتور اندروید jbl", 2, 9.5], ["مانیتور اندروید جی بی ال"],
  ["قیمت مانیتور جی بی ال"]]),
 g("دوربین ثبت وقایع", 7269, "/dash-camera/", "new", "", [
  ["دوربین ثبت وقایع", N, N, "main"], ["دوربین ثبت وقایع خودرو"], ["دش کم"], ["خرید دوربین ثبت وقایع"], ["قیمت دوربین ثبت وقایع"]],
  nlb=False),
 g("دوربین ثبت وقایع کلاریون", 7313, "/dash-camera/clarion-dash-camera/", "new", "No «نمایندگی» for Clarion.", [
  ["دوربین ثبت وقایع کلاریون", N, N, "main"], ["دش کم کلاریون"], ["قیمت دوربین ثبت وقایع کلاریون"]], nlb=False),
 g("دوربین دنده عقب", 7316, "/car-monitor/car-monitor-camera/", "new", "", [
  ["دوربین دنده عقب", N, N, "main"], ["دوربین دنده عقب خودرو"], ["خرید دوربین دنده عقب"], ["قیمت دوربین دنده عقب"],
  ["دوربین دنده عقب کلاریون"]], nlb=False),
 g("میکروفون یقه‌ای و بویا", 6915, "/collar-microphone/boya-collar-microphones/", "queue",
   "Also parent /collar-microphone/ (6637) and the lavalier article. Buy queries at position 30–80.", [
  ["میکروفون یقه ای", N, N, "main"], ["خرید میکروفون یقه ای", 14, 59.1], ["قیمت میکروفون یقه ای"], ["میکروفون یقه ای بویا", 10, 50.4],
  ["میکروفون بویا", 10, 38.8], ["خرید میکروفون بویا", 2, 31.5], ["قیمت میکروفون بویا", 3, 44], ["میکروفون boya", 2, 80],
  ["میکروفون تولید محتوا", 115, 13.9], ["میکروفون برای تولید محتوا", 644, 15.8], ["خرید میکروفون برای تولید محتوا", 131, 7.7],
  ["بهترین میکروفون یقه ای برای تولید محتوا", 773, 6.4, "post"], ["بهترین میکروفون یقه ای", 237, 68.2, "post"]], nlb=False),
]

out = {"approved": "2026-12-09 (Mohammad; Carozeria component excluded)",
       "gsc_range": "2026-09-07..2026-12-06", "sizes": SIZES, "groups": GROUPS}
p = pathlib.Path(__file__).with_name("keywords.json")
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(p, len(GROUPS), sum(len(x["keywords"]) for x in GROUPS),
      sum(len(s["forms"]) for x in GROUPS for s in x.get("size_keywords", [])))
