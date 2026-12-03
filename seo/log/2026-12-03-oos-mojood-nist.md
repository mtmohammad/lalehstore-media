# 2026-12-03 (1405-09-12) — «موجود نیست» cleanup (asked by Mohammad)

Rule: re-check stock before writing; old / out-of-stock products show only «موجود نیست».

## Products (POST /wp/v2/product/<id> content; stock_status re-checked right before each write)
- 56487 Club 64C — **instock** → whole ls-seo «این مدل در حال حاضر موجود نیست» block removed
  (it listed /jbl-stage1-62cf/, /کامپوننت-جی-بی-ال-609/, /infinity-alpha-650c/).
- 36 outofstock products → replacement box replaced by `<p style="font-weight:700">موجود نیست</p>` inside the ls-seo markers.
  Removed replacement links (for undo), id: hrefs
  56349: /jbl-stage3-607cf/, /jbl-club-64c/ · 53436: /boya-mini-2-02/, /میکروفون-یقه-ای-بویا-مدل-by-v10-v2/ ·
  52590, 52058: /محافظ-ولتاژ-و-جریان-تکفاز-63-آمپر-jiuji/ · 52380: /boya-mini-2-02/, /میکروفون-یقه-ای-بویا-مدل-by-v20-v2-0/ ·
  49239: by-v10-v2, by-v20-v2-0 · 48410: omic-u, /boya-mini-2-02/ · 48260: 3 پارت الکتریک protectors ·
  46233, 43483, 23738, 21724: aura-studio-5 + 2 soundtec speakers · 21862: aura-studio-5 · 41930: omic-u, by-v10-v2 ·
  29629, 29530, 19511, 19476, 15448, 15038, 11796, 11793, 11782, 11765, 11670, 11563: /pioneer-deh-s720dab/ ·
  20419: /jbl-a1500hi/, /jbl-stage-122/, /infinity-reference-123wsl/ · 18156: 1676ex, crx-616, stage1-621f ·
  16915: stage-122, alpha-121w, gx1200 · 16840, 15168, 14707, 13158: primus-693m, crx-6926, crx-6960 ·
  14119: 6704, ps804ex, کنوود 8400 · 13365, 11955: پایونیر 7002, 6704, ps804ex
  Titles «(مدل قدیمی)» and noindex settings were not touched.

## Blog posts
- 57368 pillar کامپوننت: «مدل‌هایی که فعلاً موجود نیستند» → «Stage3 607C: موجود نیست.» + Club 64C/64CSQ now in stock (linked, + link to post 58202).
- 57303: Premier PRG-11000 (13365, outofstock) → «موجود نیست.» / table `<small>موجود نیست</small>`.
- 57254: mono amp (none in stock) → «آمپ مونو؛ موجود نیست.» and «آمپ مونو: موجود نیست.»

## Revision (same day, Mohammad's follow-up)
- Rule now: out-of-stock products published in the last 6 months → no block at all; older out-of-stock products →
  the original block («این مدل در حال حاضر موجود نیست.» + «مدل‌های موجود هم‌رده» linked list). Stock re-checked first.
- 56349 Stage3 607C (published 2026-10-17, outofstock) → ls-seo block removed entirely.
- 56487 Club 64C (instock) → no block (unchanged from the first pass).
- 35 older outofstock products → original block restored byte-for-byte; all 32 replacement products re-checked: published + instock.
- Pillar 57368: the 607C line removed; section now «کامپوننت‌های Club و Stage3 جی بی ال» with Club 64C/64CSQ and
  Stage3 607CF (instock, 50 W RMS, 3 Ω, 92 dB, depth 48.5 mm from its product page) linked.
- 57303 (Premier) and 57254 (mono amp) wording restored to the original text.
