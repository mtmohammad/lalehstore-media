import json
q=json.load(open('seo/queue.json')); D='done 2026-12-23'
oos={34055:('1 imp','unchanged (no same-type in stock)'),33876:('2 imp','unchanged'),33629:('0 imp','noindex,follow'),33814:('8 imp','unchanged'),33671:('4 imp','unchanged'),33718:('6 imp','unchanged'),33747:('61 imp','title + not-in-stock notice (no replacement in stock)'),33550:('3 imp','unchanged'),33652:('1 imp','unchanged'),33585:('5 imp','unchanged')}
for it in q['out_of_stock']:
    if it['id'] in oos: it['status']=D; it['result']=' / '.join(oos[it['id']])
ids={p.get('id') for p in q['products']}
for p in q['products']:
    if p.get('id') in (56348,57453): p['status']=D
if 57453 not in ids: q['products'].append({'id':57453,'url':'https://lalehstore.com/jbl-stage3-607cf/','name':'کامپوننت جی بی ال 607CF','status':D})
for it in q['priority']:
    if it['task']=='keyword-pass' and it.get('id')==3082: it['status']=D; it['status_note']='merged into 3082 text day'
    if it['task']=='products' and it['date']=='2026-12-11': it['progress']+=' 2026-12-23: /jbl-stage1-62cf/ (56348) done; /carozeria-crx-6946/ (56733) pending'
    if it['task']=='products' and it['date']=='2026-12-12': it['progress']=it.get('progress','')+'2026-12-23: /jbl-stage3-607cf/ (57453) done; others pending'
    if it['task']=='blog-sync': it['progress']+=' | 2026-12-23: #11 /best-oval-car-speaker/ linked from 3082 (text day); 3080 (next text day) and hubs still to link'
json.dump(q,open('seo/queue.json','w'),ensure_ascii=False,indent=1)
a=json.load(open('seo/category_audit.json'))
for c in a['categories']:
    if c['id']==3082: c.update({'class':'done','done':'2026-12-23','words_after':611,'version':'term form, unquoted attributes, one merged text'})
json.dump(a,open('seo/category_audit.json','w'),ensure_ascii=False,indent=1)
json.dump({'taken':'2026-12-23','items':[
 {'id':33629,'rank_math_robots':None,'note':'before: index (no robots meta); rollback: remove noindex','title':'شارژر فست type-c پرودو مدل FWCH004 | فروشگاه لاله استور'},
 {'id':33747,'title_before_live':'پاور بانک 30000 میلی آمپر پرودو مدل 3094 | فروشگاه لاله استور','old_content_sha256':'c910941a8991aec2515138bd8edc6749207a8d35426093c65b19d4b29c82f715','rollback':'remove the ls-seo block at the top of content; remove the custom Rank Math title'}]},open('seo/backup/2026-12-23/out-of-stock.json','w'),ensure_ascii=False,indent=1)
oosl=[x for x in q['out_of_stock'] if x.get('status')=='todo']
print('oos left',len(oosl))
log='''# SEO log 2026-12-23 (Wednesday, 2 Dey 1405) — day's work COMPLETED
Scheduled firing 12:42 Tehran found WordPress logged OUT: nothing changed, Mohammad notified. He replied «ادامه» in the same session; login OK, run done.
seo/2026-11-16: already APPLIED. Search Console: available. Backups: seo/backup/2026-12-23/. No SEO log exists for 12-20 … 12-22.

## 1. Priority
- No separate priority item beyond the two products below (they advance the 12-11 and 12-12 product sets) and keyword-pass 3082 (merged into the text).

## 2. Category text: 3082 باند جی بی ال
- Competitor check: WebSearch returned only marketplace/product lists, no Iranian category article → length target 500–900.
- Before: old HTML-stripped text + earlier ls-seo block (two intros, two model lists, two guides, two FAQs; «بدون آمپ» asked twice; link to out-of-stock 627).
- After: ONE text, 611 words: H2 + intro, guide (5 H3, size lines), table of 12 in-stock models, related links, 4 FAQ. No WoodMart extra text.
- Kept: series descriptions, 16 cm door / 6×9 rear advice, per-pair price, component vs coaxial, genuine/warranty, JBL official link, sibling and brand links.
- Merged: the two «بدون آمپ» questions; oval list and oval FAQ. Dropped: duplicate intro/lists/FAQ, link and mentions of 627, «مشاوره آمپ» duplicate paragraph.
- 527F RMS shown as «-» (site attribute and JBL sheet disagree).
- Write: term form, unquoted; read-back byte-exact (no &quot;).
- Rank Math: «باند جی بی ال اصل | نمایندگی جی بی ال در لاله استور» → «باند جی بی ال | خرید و قیمت روز باند JBL از نمایندگی»; description rewritten with round sizes + oval;
  focus «باند جی بی ال,بلندگو جی بی ال» → «باند جی بی ال,خرید باند جی بی ال,قیمت باند جی بی ال,بلندگو جی بی ال,باند jbl» (GSC 90 d: only 2 queries, 1 imp each).
- Quality gate: OK — 200, index, new title, 1 H1, 21 internal links 200 + index, no repeated question, 390 px: page 375, table 487 scrolls in 345.
- Page health: listing shows 1 out-of-stock product (/jbl-stage3-627/) → for Mohammad; filters price/brand only.

## 3. Products
- 56348 /jbl-stage1-62cf/: «خرید کامپوننت جی بی ال 62CF | مشخصات JBL Stage1 62CF» → «کامپوننت جی بی ال 62CF | مشخصات و قیمت روز»; block with pillar /best-car-component/.
  Quality gate: OK after fix. Page health: fixed (see corrections).
- 57453 /jbl-stage3-607cf/: «کامپوننت جی بی ال 607CF | قیمت و مشخصات Stage3» → «کامپوننت جی بی ال 607CF | مشخصات و قیمت روز»; block with pillar. Quality gate: OK after fix.
  Page health: fixed (out-of-stock link). The old text has a spec table (existing content, left as is).

## Text corrections (قبل → بعد)
- 62CF: 22× ZWNJ + space joined; «بلندگو های» → «بلندگوهای»; «تیوتر ها» → «تیوترها»; «آداپتور های» → «آداپتورهای»; «آزار دهنده» → «آزاردهنده»; «رو به‌روی» → «روبه‌روی».
- 62CF: link «باند Stage3 627» (out of stock) → «باند جی بی ال Club 6520»; section «مقایسه با Stage3 607C» (out of stock) → in-stock 607CF;
  sentence «… سیم پک آمپلی فایر را ببینید» (no link) removed.
- 607CF: link to out-of-stock 607C unlinked (comparison text kept).

## 4. Out of stock (10; stock checked live; 12-month GSC page impressions)
- noindex,follow: 33629 (0).
- ≥30: 33747 (61) → «مشخصات پاور بانک پرودو 3094 (مدل قدیمی) | لاله استور» + «موجود نیست» line (no power bank in stock).
- 1–29, no same-type in stock → unchanged: 34055 (1), 33876 (2), 33814 (8), 33671 (4), 33718 (6), 33550 (3), 33652 (1), 33585 (5).

## 5–6. Keyword pass / recurring
- 3080 stays merged into its text day (next). blog-sync: new article /best-oval-car-speaker/ linked from 3082; 3080 and hubs next run. clarion-watch and extra items not run.

## نیاز به تصمیم محمد
1. دسته باند جی بی ال هنوز محصول ناموجود 627 را در فهرست نشان می‌دهد (مخفی‌کردن ناموجودها تنظیم ووکامرس است).
2. شارژر و پاور بانک و کابل شارژ پرودو: هیچ محصول موجودی در این دسته‌ها نیست.
'''
log+=f"\n## Queue left\nOut of stock: {len(oosl)} todo (≈ {-(-len(oosl)//10)} days at 10/day). Next category text: 3080 (Infinity speaker).\n"
open('seo/log/2026-12-23.md','w').write(log)
