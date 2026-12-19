# Blog articles for lalehstore.com (car audio pillar/cluster plan)

Plan + calendar (source of truth): Claude Docs doc **«پلن محتوای سیستم صوتی خودرو لاله استور»**
`https://claude.ai/artifact/BotMeumr88b9JZuPxJFjQy` (project id `57873fd4-affe-4e26-b9f9-7b192e298476`,
tab body node `ad2c9ce5-b34c`). Section «تقویم انتشار» = table of 32 articles: #, date, title, type
(پیلار / کلاستر / مستقل), pillar, main keyword, status dropdown (در صف / در حال نوشتن / منتشر شد / عقب افتاد).
Sections «ساختار پیلار و کلاستر» and «قواعد جلوگیری از جریمه تولید انبوه» are binding.

`blog-log.json` (this folder) = what was published: number, title, post id, URL, date, pillar, products linked,
images. Read it first; append after publishing. Pillar URLs are taken from here when writing clusters.

## Priority and Clarion rule (Mohammad, 1405-09-14) — required every run
- The calendar was re-ordered: JBL + Infinity articles first (rows 8–15), then Clarion (rows 16–18), then the rest;
  Pioneer/Kenwood head-unit and microphone articles moved to the end. Keep taking the lowest-numbered «در صف» row.
- Lalehstore is the dealer (نمایندگی) of Clarion ONLY for Android monitors, dash cams (دوربین ثبت وقایع) and rear-view
  cameras (دوربین دنده عقب). «نمایندگی کلاریون» may be written only about these three product types, never «رسمی».
- A Clarion row is SKIPPED (status stays «در صف», say why in the report) until at least one Clarion product of that
  row's type is PUBLISHED and IN STOCK on the site (they are drafts on 1405-09-14). Then take the next row.
- Every JBL/Infinity article links with the exact category keyword as anchor to its JBL/Infinity category
  (e.g. «ساب ووفر جی بی ال» → /car-subwoofer/sub-woofer-jbl/, «ساب ووفر اینفینیتی» → /car-subwoofer/sub-woofer-infinity/),
  and to the brand hub. The daily SEO job links the category back to the article (seo/DAILY.md, «Blog sync»).

## «بهترین …» articles (Mohammad, 1405-09-28)
In an article whose title/keyword is «بهترین …», Carozeria and Zenon are not presented as best picks (they are not among the best). In other articles they stay as before (head-unit-only, never amplifier speakers).

## Justified text — required in every article (Mohammad, 1405-08-09)
Every `<p>` and `<li>` of the body gets `style="text-align:justify;text-justify:inter-word"` so lines are flush on both
sides (headings, figures and table cells keep their own alignment). Check it on the 390 px screenshot.

## Tables (mobile) — required in every article (Mohammad, 1405-08-09)
Every `<table>` must be wrapped so it never overflows the phone screen, and its rows must line up:
- wrapper: `<div class="ls-table-scroll" style="overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;margin:0 0 1.5em">`
- table: `style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:0"`
- every th/td: `padding:8px 10px;text-align:center;vertical-align:middle;white-space:nowrap;border-bottom:1px solid #e3e3e3`
  (th also `background:#f4f4f4;font-weight:700`); first column of each row `text-align:right;white-space:normal;min-width:120px;max-width:170px` (long
  names wrap; Latin model names go on their own line as `فارسی<br><bdi dir="ltr" style="white-space:nowrap">KAC-PS804EX</bdi>` so they never break at «-»; extra notes like «کم عمق» go on a second line as `<br><small>`), so 3+ columns are visible on a phone.
- units go in the header («توان RMS (وات)», «مقاومت (اهم)»), cells hold only the number, so columns stay narrow.
- max 6 columns; before publishing, screenshot the live post at 390 px width (Playwright, is_mobile) and check
  the page has no horizontal overflow (`document.documentElement.scrollWidth == innerWidth`) and rows are aligned.

## Stock check before writing (Mohammad, 1405-09-12) — required every run
- Before writing ANY sentence about availability (in the new article, and before touching any existing post),
  re-check stock the same day: `GET /wp-json/wc/v3/products/<id>?_fields=stock_status` (logged-in tab) or Store API
  `is_in_stock`. Never copy availability from the plan doc, blog-log, an older article or a product description.
- Out-of-stock product published in the last 6 months (product `date`): don't mention it as unavailable at all;
  suggest its in-stock successor instead (e.g. Stage3 607C → Stage3 607CF).
- Older out-of-stock products: name them as before (e.g. «این مدل در حال حاضر در لاله استور موجود نیست») and point to in-stock alternatives.
- If a product an earlier post calls unavailable is back in stock, fix that line in the same run (and link it).

## Search Console drives the angle (Mohammad, 1405-08-25)
Before writing, pull the row's keyword family from Search Console (MCP `Google_Search_Console`, property
`https://lalehstore.com/`, last 28 days, dimensions query,page, filter query contains the main term):
- use the real query wording that has impressions (e.g. «مشخصات … قدیمی», «… ساخت کجاست», «تفاوت … v2 و v3»)
  in H2s and FAQ; the strongest site patterns are «مشخصات», «ساخت کجاست», «قدیمی», «تفاوت».
- if a product or category page already ranks 4-15 for the main keyword, the article must link to it with that
  query as anchor and must not target the same transactional intent.
- record in review.md: top 5 queries (impressions, position) for the family, and which page currently gets them.
- SEO plan + quick wins: `seo/2026-11-16/` and the doc «برنامه سئو لاله استور بر اساس سرچ کنسول».

## Keyword map shared with the SEO task (Mohammad, 1405-09-25) — required every run
Mohammad: keywords must be in the task, used in new articles when needed, and consistent with the daily SEO task.
- Before writing, read `seo/blog_keywords.json` (blog keywords: `owned` = keywords that belong to published posts,
  `upcoming` = keywords per calendar row) and `seo/keywords.json` (the SEO task's approved category keywords).
- Use the row's `upcoming` entry: focus keyword = calendar main keyword, up to 4 secondary keywords in Rank Math
  (comma separated) and their exact wording in an H2/H3 or FAQ, only where the article really answers them.
- Never target a keyword listed under another post in `owned` (cannibalization): link to that post instead.
  Never target `sub` (خرید/قیمت) or `skip` keywords of `seo/keywords.json`, nor a query whose `page` is a product page.
- Category link anchors = the category `main` keyword from `seo/keywords.json` (e.g. «ساب ووفر جی بی ال»، «باند جی بی ال»،
  «کامپوننت جی بی ال»، «آمپ جی بی ال»، «آمپ اینفینیتی»، «آمپ کنوود»).
- After publishing: move the row from `upcoming` to `owned` in `seo/blog_keywords.json` (owner URL, post id, main, secondary
  used) and commit. Add new Search Console queries you found for the family (imp, pos). Existing posts are NOT edited for
  keywords unless Mohammad asks.

## One run = ONE article (never two)
1. Pick the lowest-numbered row whose status is «در صف» or «عقب افتاد» (skip a row only if its rule says so,
   e.g. #31/#32 need verified car-size data — then take the next row and say so in the report).
   If a cluster's pillar is not published yet, publish the pillar first (it is earlier in the calendar).
2. Research (also do «QUALITY-CHECKLIST.md» section 1: cannibalization, source tiers, ≥ 3 information gains)
   - Site data (no login needed): `https://lalehstore.com/wp-json/wc/store/v1/products?search=<q>&per_page=50`
     (name, permalink, price in Toman, is_in_stock, images, attributes). Category pages under
     `/car-speaker/ /component/ /car-subwoofer/ /amplifier/ /car-cd-player/` and brand sub-categories.
   - Existing site posts: `https://lalehstore.com/wp-json/wp/v2/posts?per_page=100&_fields=id,title,link`
     (avoid duplicate intent; link to related ones).
   - Specs: manufacturer pages (www2.jvckenwood.com, kenwood-electronics.co.uk, jbl.com, infinitysystems.com,
     pioneer press/spec pages) via WebFetch, plus the product attributes on the site. A number that is not
     confirmed is not written.
   - Competitors: Google top results for the main keyword (built-in browser, `hl=fa&gl=ir`), note what they
     cover and what they miss.
3. Write (Persian, Iranian buyer's words):
   - Pillar 2,500–3,500 words; cluster/مستقل 1,200–2,000 words.
   - Title from the calendar (may be tightened). Focus keyword in title, slug-friendly, first 100 words,
     one H2, meta description ≤ 160 chars. Year «۱۴۰۵» only in pillar titles.
   - First paragraph: the direct answer in 40–60 words.
   - H2/H3 sections, short paragraphs, one comparison table where comparing, «سؤالات متداول» 4–6 Q/A at the end.
   - Links: pillar ↔ cluster (anchor = pillar keyword), 1–2 sibling clusters, the matching category page
     (anchor = category keyword), 2–5 PUBLISHED in-stock products. Never link a draft or out-of-stock product.
   - Conventions: 3Way/2Way (first mention «سه راهه (3Way)»), «ساب ووفر» and «یقه ای» without ZWNJ,
     minimal ZWNJ (only «می‌» and «‌ها»), warranty text exactly as on the product page, NO fixed prices anywhere
     (no Toman figures, no price column, no «قیمت امروز», no «ارزان ترین/هم قیمت» claims; say «قیمت روز را در صفحه محصول ببینید»), no «نمایندگی رسمی» claims (update 1405-08-25: Lalehstore IS the dealer of JBL, Infinity, Kenwood and Carozeria, so «نمایندگی <brand>» is allowed for these four only, never for Pioneer or others, never «رسمی»), Carozeria/Zenon are not amplifier speakers.
   - No invented tests, installs, customer quotes, reviews or statistics.
4. Images (all original, from the site's own high-quality product photos; never stock, never upscaled, never
   low-res): `tools/blog/sysgfx.py` (Playwright → WebP).
   - featured: `article_cover(title, kicker, [cut names], ac)` 1200×675
   - in text (2–4): `system_banner(...)` (how the products sit in the car — only technically compatible
     combinations), `compare_banner(...)`, `product_banner(...)`.
   - cutouts: download the product's main image (≥ 700 px) and cut it with `tools/blog/prodimg.py` (`cut()`),
     save as `<CUT_DIR>/<name>.png`. Brand colours are in sysgfx `BRAND`.
   - Edge check (Mohammad, 1405-09-18): before rendering, zoom every cutout's edge (crop ~200 px, enlarge 3x, open with
     Read). Many site photos have stair-stepped (jagged) transparent edges from a bad background removal, and `cut()`
     copies them. If the edge is jagged: round products (subwoofers, round speakers, tweeters) → `round_cut()` in
     prodimg.py (smooth ellipse from the alpha bbox); other shapes → another photo of the same product from its gallery.
     Never publish a cutout with a jagged edge. Zoom the rendered graphics too.
   - Open every rendered image with Read and fix overlaps, cut-off text, reversed mixed text.
   - Save the WebPs in `blog/<NN>-<slug>/` (NN = calendar number) and commit them.
4b. Quality gate (Mohammad, 1405-08-21): run `blog/QUALITY-CHECKLIST.md` sections 2–8 on the final draft
   (writing rules, Persian AI-slop scan, on-page SEO, GEO, schema notes, fact-check re-opening every source, score /100).
   Publish only with score ≥ 85 and zero P0; fill the template of section 9 and commit it as `blog/<NN>-<slug>/review.md`.
   The checklist is adapted from claude-blog (AgriciDaniel, MIT). Never install or run that repo's scripts or its
   image generator. If the checklist and this README disagree, this README wins.
5. Publish through the built-in browser (WordPress is logged in there; no passwords, no API keys):
   - open a new tab on `https://lalehstore.com/wp-admin/edit.php`; if it shows the login form, stop and report.
   - nonce: `await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text()`
   - upload each image: base64 the WebP in the container, send it to the page in chunks
     (`window.__b = ''` then `window.__b += '<≤60 KB chunk>'` per call), then
     `fetch('/wp-json/wp/v2/media', {method:'POST', headers:{'X-WP-Nonce':n,'Content-Disposition':'attachment; filename="<name>.webp"','Content-Type':'image/webp'}, body: Uint8Array.from(atob(window.__b), c => c.charCodeAt(0))})`
     then POST `/wp-json/wp/v2/media/<id>` with `{alt_text, title}`.
   - post: POST `/wp-json/wp/v2/posts` `{title, slug, content, excerpt, status:'publish', categories:[1543], featured_media}`.
     Content = plain HTML (h2/h3/p/ul/table/img), images as
     `<figure class="wp-block-image size-full"><img src="…" alt="…" width=… height=… class="wp-image-<id>"/></figure>`.
   - Rank Math: POST `/wp-json/rankmath/v1/updateMeta` `{objectType:'post', objectID:<id>, meta:{rank_math_title, rank_math_description, rank_math_focus_keyword}}`.
   - If it is a cluster: append its link to the pillar post's «مقالات مرتبط» list (GET the pillar, add one `<li>`, POST it back).
   - Open the live URL and check it renders (images load, no broken links).
6. Log: append to `blog-log.json`, commit + push; set the calendar row's status to «منتشر شد» (or «عقب افتاد» with
   the reason as a doc comment on that row).
