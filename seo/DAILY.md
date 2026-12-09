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

## Daily quota (in this order; stop early rather than rush)
A. **1 category** from `queue.categories` (status todo).
B. **4 in-stock brand products** from `queue.products`.
C. **25 out-of-stock products** from `queue.out_of_stock`.
D. Pending one-off items in `seo/2026-11-16/` (12 titles) on the first run that finds WordPress logged in.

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
- Description (PUT `/wp-json/wc/v3/products/<id>` `{description}`): add the ls-seo block at the TOP: a spec table
  from the product attributes (only attributes that exist), one «مناسب برای» sentence derived from the specs, and
  links: its category (anchor = category keyword), the blog pillar, 1–2 in-stock siblings. Keep the rest as is.
- Every image `alt` = product name (POST `/wp-json/wp/v2/media/<id>` `{alt_text}`), only if empty.
- JBL/Infinity products (1405-09-14): the ls-seo block also gets 2–3 FAQ (<h3> question + <p> answer) built from that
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
`sub` (خرید/قیمت/English-brand variants), `post`/`hub` (belong to an article or the dealer tag page: link to it, do not target),
and for speaker categories `size_keywords` (round sizes 4″/10 cm, 5″/13 cm, 6″/16 cm, 6.5″/16.5 cm in inch/اینچی/سانت/سانتی/سانتیمتر forms).
When a category in the map is touched (new template or keyword pass):
- Rank Math title starts with `main`, and contains «خرید» (or «قیمت»); description ≤ 160 uses one «خرید …» and one «قیمت …» sub
  keyword naturally, plus the English brand once if it fits (e.g. «JBL»). Focus keywords: `main` first, then up to 4 subs with
  the most GSC impressions (else: خرید, قیمت, English variant).
- The ls-seo block: H2 = `main`; opening paragraph uses the خرید and قیمت variants once each; speaker categories get two H3 sections
  «باند گرد {برند}» and «باند بیضی {برند}», and under round one line per size that has IN-STOCK models, written as
  «باند {inch} اینچ ({cm} سانت)» linked to those models. Sizes without in-stock models are not mentioned. No keyword stuffing:
  each form at most once on the page; never a list of bare keywords.
- `dealer_word_allowed: false` groups (Clarion, generic, mics) never get «نمایندگی».
- Carozeria component is excluded (Mohammad). Size keywords without brand → `/car-speaker/` (3077).
- `keyword-pass` priority items: pages already done before the map; update Rank Math title/description/focus per the rules above and
  add the round/oval + size sections inside the existing ls-seo block (same term-save safety check). Up to 2 per day, after the
  day's category, JBL/Infinity first; they do not reduce the product/out-of-stock quota.
- Next phases (lists built with Mohammad first, then added here): phase 2 Part Electric, power protectors, Bluetooth speakers,
  desktop antenna, outdoor antenna; phase 3 every other category.

## Write paths (learned 2026-12-03 — binding)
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

## After the quota
- Check every touched URL live: 200, new `<title>`, no `noindex` unless intended, table renders at 390 px.
- Update `queue.json` statuses, write `seo/log/<date>.md` (what changed, old → new title, ids), commit + push.
- Every Saturday also: compare last 7 days vs previous 7 days for the touched pages (GSC) in the log.
- Notify Mohammad only with a short Persian summary (counts + anything that needs him); silence is not allowed
  when WordPress was logged out.

## Drafts (checked 2026-11-16)
Old out-of-stock drafts already 301 to successor products: never publish them. New drafts are Mohammad's; publish only if he asks per product.
