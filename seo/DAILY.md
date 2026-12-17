# Daily on-site SEO job for lalehstore.com (brands: JBL, Infinity, Kenwood, Carozeria)

Owner decision (Mohammad, 1405-08-25): apply changes directly on the live site, every day, and report.
Plan doc: https://claude.ai/artifact/KDhraNvUJExkb63JmJgAn6 (section «برنامه برندها»).
Queue: `seo/queue.json` (categories, in-stock brand products, out-of-stock products). Log: `seo/log/<YYYY-MM-DD>.md`.
Rollback for descriptions = remove the ls-seo block (the rest is never touched). Backups before every change: `seo/backup/<YYYY-MM-DD>/<type>-<id>.json` (old description, short description,
Rank Math title/description/robots). The repo is public: never commit nonces, cookies or credentials.

## Facts Mohammad gave (binding)
- Lalehstore is the dealer (نمایندگی) of **JBL, Infinity, Kenwood and Carozeria**. «نمایندگی <brand>» may be used
  in titles and text for these four brands only. Never write «نمایندگی» for Pioneer, Premier/Booster, Sony or
  any other brand; remove it from their titles when a page is touched. Do not add «رسمی» unless he says so.
- The store sells head units (رادیو پخش), speakers, components, subwoofers, amplifiers. It does NOT sell
  head-unit panels or spare parts: never target «پنل/قطعات ضبط» queries.
- Most out-of-stock products will not come back.
- (1405-09-14) Weak pages are taken out of the index with Rank Math noindex,follow, never redirected. Lalehstore still
  sells Bluetooth/home speakers, Part Electric, modems and BOYA mics: their categories are improved, never noindexed.
  High-traffic Pioneer pages (e.g. 6975, head units 4250/1950/1053) are never noindexed. Current plan: `seo/plan_2026-12-05.md`.
- Priority items may cover pages outside the four car-audio brands (speakers, mics, modems, Part Electric, other
  categories); apply them as their notes say, with the same write paths, backups and checks.
- No price figures typed anywhere (prices change); «قیمت روز» wording is fine. No invented specs, tests, reviews,
  customer quotes or statistics. Specs only from the product's own attributes or the manufacturer page.
  If they disagree, leave the number out.

## Before starting
1. `TZ=Asia/Tehran date`; `git pull`.
2. Built-in browser: new tab on `https://lalehstore.com/wp-admin/edit.php`. Login page → stop, notify Mohammad
   (log in to WordPress in the Claude app browser), do nothing else.
3. Nonce: `await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text()`.
4. Search Console MCP (`Google_Search_Console`, property `https://lalehstore.com/`) for the queries of each page
   you touch (last 90 days, `get_search_by_page_query`). Unavailable → continue without, say so in the log.

## Priority items (read first)
`queue.priority`: items whose `date` is today (or earlier and not done) are done FIRST and count toward the quota below.
Mark each `status: done <date>` (or why it was skipped) and mention it in the log and the report.
- Order (Mohammad 1405-09-14: goal = position 3–4 and high CTR for JBL + Infinity): JBL/Infinity items first, then the
  rest. Items with `"extra": true` are done only after the day's JBL/Infinity work is complete; if time runs short,
  leave them for the next day (do not change their date, they are simply still pending).
- Items with `"recurring": true` (blog-sync, clarion-watch) run on EVERY run and are never marked done; log what they did.
- Clarion: dealer for Android monitors, dash cams and rear-view cameras only (still drafts on 1405-09-14). The scheduled
  task's prompt does not list Clarion among the «نمایندگی» brands yet: write no «نمایندگی» for Clarion until it does.

## Daily quota (Mohammad 2026-12-10: QUALITY FIRST — less per day, done right; the plan may take longer)
Work in THIS order. Every page passes the «Quality gate» below before it counts as done; if time runs short, stop at the end of
a step and leave the rest pending (never rush, never skip the gate):
1. Priority items dated today or earlier (not `extra`): **at most 2**, JBL/Infinity first.
2. **1 category text** (pillar or complete, «Category content (pillar)»), with its keyword-map meta.
3. **2 in-stock brand products** from `queue.products`.
4. **10 out-of-stock products** from `queue.out_of_stock`.
5. Up to 2 `keyword-pass` items (meta only) whose category text is not scheduled in the next 7 days; otherwise they are merged
   into that category's text day (one write, one backup).
6. Only if steps 1–5 are done AND passed the gate: `extra` priority items, then the recurring ones (blog-sync, clarion-watch).
D. Pending one-off items in `seo/2026-11-16/` (12 titles) on the first run that finds WordPress logged in.
Category texts come from the order in «Category content (pillar)»; `queue.categories` items (old template) are done as text
days in that order too. Content placement below the products is fine (Mohammad 2026-12-09).

### Quality gate (Mohammad 2026-12-10 — every touched page, binding)
After writing, re-read the SAVED page (live HTML + the stored description) from top to bottom, as a reader would, and fix
before moving on:
- **No duplicated sections**: one intro, one model list/table, one buying guide, one FAQ (no question asked twice, also not in
  other words), one related-links list. Count headings and questions; any repeat = merge.
- Every number matches the product's own attributes / manufacturer page; models listed are published and in stock; warranty text
  exactly as on the product pages; no typed prices; dealer word rule respected.
- Every link opens (200, not a redirect to an unrelated page, not noindex, not an out-of-stock product); anchors not repeated.
- Keywords natural (each form at most twice); Persian spacing/typos clean; the text reads as one piece, not two texts glued.
- Mobile 390 px: no page overflow; lists/tables readable.
Log the gate result per page («Quality gate: OK» or what was fixed). A page that cannot pass is restored from its backup and left
for the next run with the reason in the log.

### A. Category template (product_cat)
- Rank Math title ≤ 60: `خرید {نوع} {برند} اصل | نمایندگی {برند} در لاله استور` (shorten if needed; keep
  «{نوع} {برند}» at the start, e.g. «ساب ووفر جی بی ال»). Description ≤ 160 with the brand, type, گارانتی and
  «قیمت روز». Focus keyword = «{نوع} {برند}».
- Description (GET then PUT `/wp-json/wc/v3/products/categories/<id>` `{description}`): keep the existing text,
  add or replace one block between `<!-- ls-seo:start -->` and `<!-- ls-seo:end -->` containing:
  1. a 60–90 word opening paragraph (who it suits, with/without amp, sizes available, warranty name as on the
     product pages);
  2. a table of the IN-STOCK models only: model (Persian name + `<bdi dir="ltr">` code, linked), size, RMS (W),
     impedance (Ω), sensitivity (dB) from attributes; blog table styles from `blog/README.md`;
  3. «راهنمای انتخاب»: 2–3 links: the matching blog pillar (sub → /best-car-subwoofer/, amp → /best-car-amplifier/,
     component → /best-car-component/), the brand hub (see below), sibling brand categories (same brand, other type);
  4. FAQ (3–4): «{برند} ساخت کجاست» only if the answer is on an official page you opened or in the existing text,
     «گارانتی {برند} در لاله استور» (exact warranty text from product pages), «کدام مدل بدون آمپ…» (from the
     sensitivity/impedance rule in the component pillar). No invented facts.
- Brand hubs (link target «نمایندگی {برند}»): JBL → `/برچسب-محصولات/نمایندگی-جی-بی-ال-در-ایران/`,
  Kenwood → `/برچسب-محصولات/kenwood-agent/`, Infinity → `/برچسب-محصولات/نمایندگی-اینفینیتی-در-تهران/`,
  Carozeria → `/car-speaker/car-speaker-carozeria/` until a Carozeria hub exists. When a hub is touched, give it a
  links block to all four brand × type categories.

### B. In-stock product template
- Title ≤ 60: `{نام فارسی} {کد مدل} | مشخصات و قیمت روز` (+ « - نمایندگی {برند}» only if it fits).
  Description ≤ 160 with the main spec (RMS/size/ohm) and warranty. Focus keyword = the query with the most
  impressions for that page in Search Console, else «{نوع} {برند} {مدل}».
- Description (POST `/wp-json/wp/v2/product/<id>` `{content}`): add the ls-seo block at the END of the description
  (Mohammad 2026-12-10: NO spec table in product text — the specs live in the WooCommerce «مشخصات» tab and he does not want
  tables in car-audio product content). The block has: one «مناسب برای» paragraph derived from the attributes, and links: its
  category (anchor = category keyword), the blog pillar, 1–2 in-stock siblings. Keep the rest as is, and do not repeat what the
  old text already has (if it already has links or FAQ, add only what is missing, in place, minimally).
- Every image `alt` = product name (POST `/wp-json/wp/v2/media/<id>` `{alt_text}`), only if empty.
- JBL/Infinity products (1405-09-14): the ls-seo block also gets 2–3 FAQ (<h3> question + <p> answer; skip any question the
  old text already answers) built from that
  page's real GSC queries (≥ 5 impressions / 90 days), answered only from attributes or the manufacturer page.

### C. Out-of-stock policy
Always re-check `stock_status` right before writing (the product and every replacement). A product back in stock: remove its block.
**Products published in the last 6 months (product `date`) that are out of stock get NO block at all** (Mohammad 1405-09-12).
 (decided 1405-08-25: most will not return)
For each item first get its Search Console impressions for the last **12 months** (page filter equals URL):
1. **≥ 30 impressions in 12 months → keep indexed.** Title `مشخصات {نام} {کد} (مدل قدیمی) | لاله استور`, no
   «خرید/قیمت» in the title; add an ls-seo block at the top: «این مدل در حال حاضر موجود نیست.» + 1–3 in-stock
   replacements of the same type (brand first, then similar size/RMS) as linked cards (each re-checked in stock). Keep the spec content.
2. **1–29 impressions → keep indexed**, add only the replacement block (no title change).
3. **0 impressions in 12 months → noindex, follow** via Rank Math (`rank_math_robots: ["noindex","follow"]`).
   Page stays live (no delete, no redirect, no draft), drops out of the sitemap automatically. Reversible.
Never delete or redirect a product. Never change stock status, price or the product name.

## Keyword map (Mohammad approved 1405-09-18 / 2026-12-09 — binding)
`seo/keywords.json` (built by `seo/build_keywords.py`) lists, per category page, the approved keywords: `main` (one per page),
`sub` (خرید/قیمت/English-brand variants), `post`/`hub`/`product` (belong to an article, the dealer tag page or a product: link to it, do not target; `skip` = never use),
and for speaker AND component categories (component sizes added 2026-12-09) `size_keywords` (round sizes 4″/10 cm, 5″/13 cm, 6″/16 cm, 6.5″/16.5 cm in inch/اینچی/سانت/سانتی/سانتیمتر forms).
Blog keywords (Mohammad, 1405-09-25): `seo/blog_keywords.json` lists the keywords owned by each published article (`owned`) and
planned per blog calendar row (`upcoming`). The blog job reads it before writing and updates it after publishing. This job never
targets an `owned` keyword on a category or product page: it links to the owning article instead (blog-sync). New article-type
queries found in Search Console (بهترین / تفاوت / مشخصات / اصلی و تقلبی / بدون آمپلی …) are added to the matching `upcoming`
row (or `owned` post) with imp and pos, not used on categories. `build_keywords.py` does not touch this file.
Keywords go into Rank Math meta of categories (title, description, focus keywords). Category TEXT is handled by the
«Category content (pillar)» section below, only where the audit says it is missing, short, weak or incomplete.
- Rank Math title ≤ 60 starts with `main` and contains «خرید» (or «قیمت»); description ≤ 160 uses one «خرید …» and one «قیمت …» sub
  keyword naturally, plus the English brand once if it fits (e.g. «JBL»). Speaker and component categories: the description names the round
  sizes that have IN-STOCK models, both units once (e.g. «باند گرد 10، 13 و 16.5 سانت (4 تا 6.5 اینچ)»).
- Focus keywords (Rank Math, comma-separated, max 5): `main` first, then the subs/size forms with the most GSC impressions
  (else: the خرید, قیمت and English variants).
- `dealer_word_allowed: false` groups (Clarion, generic, mics) never get «نمایندگی».
- Carozeria component is excluded (Mohammad). Size keywords without brand → `/car-speaker/` (3077) for «باند …» and `/component/` (3127) for «کامپوننت …».
- `keyword-pass` priority items: pages already done before the map; update ONLY Rank Math title/description/focus per the rules
  above (no description/text change). Up to 2 per day, after the day's category, JBL/Infinity first; they do not reduce the
  product/out-of-stock quota.
- Phase 2 approved 2026-12-09. Tsco: NO «نمایندگی» (Mohammad). Brand antenna keywords (سیگنال، اسکای، سیماران) are used only if
  the store has a published product of that brand (check live); otherwise skip them.
- Next phases (lists built with Mohammad first, then added here): phase 2 Part Electric, power protectors, Bluetooth speakers,
  desktop antenna, outdoor antenna; phase 3 every other category.

## Category content (pillar) — Mohammad 2026-12-09 (binding)
Audit: `seo/category_audit.json` (141 categories, 2026-12-09): `none` < 20 words, `short` 20–299, `weak` ≥ 300 but < 3 internal
links or < 2 headings, `review` ≥ 300 with links + headings. Re-measure the live description before writing (it may have changed).
- `none` / `short` / `weak` → write a strong pillar text for that category. `review` → read it fully, keep what is correct, and
  COMPLETE what is missing (keywords of the map, in-stock table, links, FAQ, outdated/out-of-stock models removed from lists).
- Content quota: **1 category text per day** (step 2 of «Daily quota»). Order: phase-1 groups of `seo/keywords.json`
  (JBL/Infinity → Kenwood/Carozeria → generic main categories 3077, 3110, 3059, 3127, 3134, 3098 → the rest of phase 1), then
  phase 2 once approved, then phase 3 (all other categories, by 90-day GSC impressions, highest first). Empty categories
  (0 published products) are skipped.
- Competitiveness: before writing, WebSearch the `main` keyword (standard mode) and open the top 3 Iranian shop/category
  results with WebFetch: note their length, headings and the questions they answer. Our text covers at least the same
  topics and is not shorter than their median (cap 1,500 words). If search/fetch is unavailable, use the length targets below.
- Length: brand categories 500–900 words; main/generic categories (3077, 3110, 3059, 3127, 3134, 3098, 4958, 6895, 4491) 900–1,500.
- **ONE merged text (Mohammad 2026-12-10, replaces the old «append the block, keep the old text byte-for-byte» rule):** when the
  category already has text (old text and/or an earlier ls-seo block), back up the FULL description, then write ONE text that
  keeps every correct fact, link and question of the old text, drops what is duplicated, wrong or outdated, and follows the
  structure below. The whole description becomes `<!-- ls-seo:start -->…<!-- ls-seo:end -->`. Images, embeds or scripts in the old
  text are kept (moved into the merged text). Log what was kept, merged and dropped from the old text.
  Done on 2026-12-10 for 3130 (JBL component) and 3113 (Infinity sub), which had two intros/lists/FAQs after the morning run.
- Structure:
  1. H2 = `main`; 60–90 word intro using the «خرید …» and «قیمت …» variants once each (no prices typed).
  2. «راهنمای خرید {دسته}»: H3 sections on what matters for this type (size, RMS/peak, impedance, sensitivity, channels, mounting,
     compatibility — only facts from attributes, manufacturer pages opened that day, or the blog pillar). Speaker categories:
     H3 «باند گرد» with one line per in-stock size «باند {inch} اینچ ({cm} سانت)» + H3 «باند بیضی». Component categories:
     H3 «سایز کامپوننت» with one line per in-stock size «کامپوننت {inch} اینچ ({cm} سانت)» linked to those models.
  3. Table of IN-STOCK models (linked, spec columns that exist), same table styles as `blog/README.md`, wrapper overflow:auto.
  4. Internal links (pillar hub): the matching blog pillar + 1–3 related articles from `blog/blog-log.json`, parent category,
     sibling categories (same brand other type / same type other brand), brand hub (4 dealer brands only), 3–6 in-stock products.
     Anchors = the target's keyword, each anchor text used once.
  5. FAQ 3–5 (H3 + p) from that category's real GSC queries (≥ 5 impressions / 90 days) and the competitors' questions,
     answered only from verified facts.
  Natural language; each keyword form at most twice on the page; never a bare keyword list. Dealer rule unchanged.
- Write path + safety: term form save, then re-read and compare (see «Write paths»). If HTML structure is stripped that day,
  restore the old text at once and retry with a REST-safe version: paragraphs separated by blank lines (wpautop), H2/H3 as
  `<strong>` lines, links as `<a>`, no table (list the models as linked lines). Log which version was used.
- Mobile check at 390 px: page not wider than the viewport, tables scroll inside their wrapper. Text below the products is fine
  (Mohammad 2026-12-09); the theme setting is never changed by the job.
- Backup the full old description to `seo/backup/<date>/term-<id>.json` before writing. Log words before → after.

## Write paths (learned 2026-12-03 — binding)
- (2026-12-10, TESTED on empty cat 7240, restored) Term saves: REST `wp/v2/product_cat` keeps only a/strong (core `wp_filter_kses`).
  The wp-admin term form keeps h2/h3/p/table/div, BUT every QUOTED attribute value is broken (`href="x"` → `href="//x&quot;"`, style
  removed): the form data is slashed one time too many before kses. WORKAROUND (binding until Mohammad fixes the cause): write the
  term-form description with UNQUOTED attribute values and no spaces inside a value — `<a href=https://lalehstore.com/x/>`,
  `<a href=https://www.jbl.com/X.html rel=noopener target=_blank>`, `<div style=overflow:auto>`; kses re-quotes them correctly.
  Use only attributes whose value has no space/quote/`>`; table styling without spaces in values (or none). Always re-read and
  compare with the expected normalised HTML (attribute values quoted); restore at once on any difference.
  Category texts saved REST-safe on 2026-12-10 (3130, 3113, tag 3036) get upgraded to real H2/H3 + table with this method.
  WARNING for Mohammad: until the cause is fixed, clicking «به‌روزرسانی» on a category/tag edit screen in wp-admin breaks every link
  in its description.
- Product description: POST `/wp-json/wp/v2/product/<id>` `{content}` (keeps HTML byte-exact). Do NOT use PUT
  `/wc/v3/products/<id>` for descriptions: it runs kses and strips <script>/iframe embeds (e.g. Aparat videos).
- Category description: the wp-admin term form (GET `term.php?taxonomy=product_cat&tag_ID=<id>`, take `#edittag` FormData,
  replace `description`, delete `rank_math_term_metabox_nonce`, POST to `edit-tags.php`). The REST term save strips
  table/h2/p. Rank Math term meta: `rankmath/v1/updateMeta` with `objectType: "term"`.
- (2026-12-09) With the login active that day (user laleh_admin_store), the term form save ran kses on SLASHED data: every href became
  `"//host/...""`, styles/table/h2/p stripped — for the old text too. REST `wp/v2/product_cat` also strips table/h2/p. So after EVERY term
  save re-read the description and compare it with old+block; if it differs, restore the old text at once (REST `wp/v2/product_cat/<id>`
  `{description: old}` keeps a/strong byte-exact except attribute order) and skip the block. Product content writes were byte-exact.
- Table wrapper: `overflow:auto` (kses removes `overflow-x`); the theme clips the page, so without it wide tables are cut.
- Elementor pages (product/post meta `_elementor_edit_mode` = `builder`, visible in wc/v3 `meta_data`) do NOT render
  post_content: an ls-seo block written there is invisible. Check this meta first; for such pages change only Rank Math meta
  and list them in the report (found 2026-12-05: 12597 post 6975, 36106 Flip 6, 23738).
- Long browser loops: run them in the background and store results on `window`, then poll (tool timeout 45 s).

- (2026-12-17) WoodMart term meta `category_extra_description_text` («توضیحات اضافه دسته», printed as `.wd-term-desc` under the products) counts as
  part of the category text: check it before writing (term form field). The amplifier categories 3059/3062/3067/3072 had one; Mohammad approved merging
  it into the description and emptying the field (done 2026-12-17, one term-form save). STANDING RULE (Mohammad 2026-12-17): on the text day of
  ANY category or tag that has this extra text, merge it into the ONE description text (keep every correct fact, link, question and image; drop
  duplicates) and empty `category_extra_description_text` in the same term-form save; back up both fields first and compare both after the save. `<img>` attributes come back in kses (alphabetical) order:
  write them in that order. Attribute values with spaces (alt, style) are impossible with the unquoted workaround: alt = model code, styles split
  into single-value properties (padding-top…, flex-basis/grow/shrink).
- (2026-12-17) GSC page impressions for Persian URLs: filter `page contains` with the percent-encoded slug or a Latin part (model code);
  Persian text in the filter and `get_search_by_page_query` return «no data».

## Page health checklist (Mohammad 2026-12-09 — EVERY page the job touches, binding)
(Mohammad 2026-12-17: «ضمانت و ویژگی رو کار نداشته باش» — do not check or report warranty texts or product attribute values any more.)
Mohammad: «هر صفحه رو که بررسی می‌کنه و می‌خواد موارد دیگه رو انجام بده، این موارد و موارد مشابه رو در اون صفحه بررسی و رفع کنه».
Trigger: an outside SEO audit of `/speaker/jbl-speaker/` (2026-12-09) found these; check them, and anything similar, on every
category, tag and product page before finishing it.
**The plan does NOT change** (Mohammad 2026-12-09: «اولویت‌ها مثل قبل باشه، برنامه‌ریزی رو تغییر نده»): no new queue or priority
items, no reordering, no extra pages opened for this. The checklist runs only on the page that the normal queue brings up that day,
as part of that page's work. Fix what the allowed write paths can fix (backup first, re-read after);
everything else goes to the log section «نیاز به تصمیم محمد» with page, problem and exact proposed fix, and into the report.
1. **0-price / out-of-stock products in listings.** On a category/tag page, list every product shown with «0 تومان», no price or
   «ناموجود» (all pages of the listing) in the log. Do NOT process them out of turn: they get the «Out-of-stock policy» when the
   normal queue reaches them; a link to them inside the page's own text is swapped per item 5. Price, stock,
   hiding out-of-stock items from catalog (WooCommerce setting) → never changed by the job: list them for Mohammad.
2. **Filter values (color and other attributes).** Read the layered-nav filters of the page. Flag duplicates and bad values: same
   colour in two languages or cases (BLACK / مشکی, green / سبز), model names inside the value (clip 4 مشکی, شارژ 4 ارتشی,
   اکستریم چریکی), values from another product type (کیف colours on a speaker page), meaningless values (صاف), empty terms.
   Attribute terms are shared by variations: the job does NOT rename, merge or delete terms. Write one mapping table per attribute
   (old term → proposed Persian standard value, products/variations using it) to `seo/attribute_cleanup.json` (append, keep
   existing entries) and report it once per attribute.
3. **Related / most-viewed / sidebar widgets.** (2026-12-13, Mohammad: shop sidebar «پر بازدید ترین ها» replaced by «پیشنهادهای ویژه» = on-sale, hide free; category/tag/shop pages now have an H1 via WoodMart «عنوان فروشگاه» + scoped Custom CSS — see seo/log/2026-12-13.md; do not report «no H1» for these pages any more.) If a «پربازدید», «محصولات مرتبط» or similar block shows products unrelated to the
   page (other type or brand), out-of-stock or 0-price items: theme/widget settings are not changed by the job — log it with the
   widget name and what it shows.
4. **Existing text quality (description, short description, H1, Rank Math title/description).** Outside the ls-seo block too:
   - typos and spacing errors (e.g. «حرفه ایی» → «حرفه‌ای», «مشخصاتT», stray Latin letters, doubled words, «می باشد» chains);
   - wrong or generic technical claims (e.g. consumer PartyBox/Bluetooth speakers described as concert/stadium gear, colour counts
     or specs that disagree with the product attributes/manufacturer page): correct from verified facts, else remove the sentence;
   - typed prices or price ranges («از … تا … تومان») and outdated years → replace with «قیمت روز» wording;
   - contradictions with live data (models listed as available that are out of stock, discontinued models presented as new).
   Fix these in place with minimal edits (backup the full old text first). Product and tag texts are never rewritten wholesale;
   CATEGORY texts on their text day are merged into one text per «Category content (pillar)». Log every change as «قبل → بعد». Category descriptions: compare after save against the
   corrected old text + block (same restore rule as «Write paths»).
5. **Similar checks:** missing/duplicate H1, empty image alt texts, broken internal links (404) in the text (point them to a live
   equivalent or unlink), links to out-of-stock products inside text blocks (swap for an in-stock sibling), noindex pages linked
   from the text, title/description length limits.
The log gets a «Page health» line per touched page (fixed / for Mohammad / clean).

## After the quota
- Check every touched URL live: 200, new `<title>`, no `noindex` unless intended, table renders at 390 px.
- Update `queue.json` statuses, write `seo/log/<date>.md` (what changed, old → new title, ids), commit + push.
- Every Saturday also: compare last 7 days vs previous 7 days for the touched pages (GSC) in the log.
- Notify Mohammad only with a short Persian summary (counts + anything that needs him); silence is not allowed
  when WordPress was logged out.

## Drafts (checked 2026-11-16)
Old out-of-stock drafts already 301 to successor products: never publish them. New drafts are Mohammad's; publish only if he asks per product.
