import json
D='done 2026-12-31'
q=json.load(open('queue.json'))
res={25396:'30 imp (12 m): title «مشخصات … (مدل قدیمی)» + not-in-stock notice (no console in stock); dealer word removed; links to out-of-stock Series S and controller unlinked; empty img alt filled',
24987:'0 imp: noindex,follow; dealer word removed; odd search-URL link unlinked; content H1 → H2; 4 empty img alts filled',
24999:'10 imp: no block (no headset in stock); dealer word removed; content H1 → H2; empty img alt filled',
25468:'9 imp: no block (no headset in stock); title dealer word spelled «نمایندگی جی بی ال» (was Arabic ي), «مدل» dropped',
25696:'178 imp: title «مشخصات اسپیکر سونی SRS-XP700 (مدل قدیمی)» + block Nakamichi CONCERT 620 / 820; link to out-of-stock XP500 unlinked',
25405:'4 imp: no block (no controller in stock); dealer word removed',
25545:'21 imp: no block (no controller in stock); dealer word removed; content H1 → H2',
24624:'18 imp: block Avax MX-350 / JBL Club 194T; dealer word removed; links to bahramshop.ir and out-of-stock Powerbass L-3H unlinked',
25037:'9 imp: no block (no headset in stock); dealer word removed; content H1 → H2',
25237:'11 imp: no block (no headset in stock); dealer word removed; link to out-of-stock Arctis 1 unlinked'}
n=0
for it in q['out_of_stock']:
    if it['id'] in res: it['status']=D; it['result']=res[it['id']]; n+=1
assert n==10
for p in q['products']:
    if p.get('id') in (11859,56486): p['status']=D
for c in q['categories']:
    if c['id']==3127: c['status']=D
    if c['id']==3059 and c['status']=='todo': c['status']='done 2026-12-17 (text per category_audit; queue status corrected 2026-12-31)'
for it in q['priority']:
    if it['task']=='products' and it['date']=='2026-12-10': it['progress']=it.get('progress','')+' | 2026-12-31: /آمپلی-فایر-کنوود-8400/ (11859) done'; it['status']=D
    if it['task']=='pioneer-crosslink': it['progress']=it.get('progress','')+' | 2026-12-31: 6990 (14707, speaker: one line to JBL/Infinity speaker categories) and 2950 (11793, head unit section + JBL Club 64SQ / Infinity Kappa 693M) done. Next: 9650bt (last)'
    if it['task']=='faq-backfill': it['progress']=it.get('progress','')+' | 2026-12-31: 56617, 56556, 56553, 56618 checked: GSC queries ≥5 imp are model names or «آمپ اینفینیتی» (14), already answered by their FAQ (چند وات / چند کانال) → no new FAQ; 56556 link to out-of-stock 607C → Stage1 62CF; spacing fixes. Next: 56555, 56485, 13783 (now out of stock → skip), 56740…'
    if it['task']=='blog-sync': it['progress']=it.get('progress','')+' | 2026-12-31: 3127 text links #5 /best-car-component/ and #6 /jbl-club-64c-vs-64csq/ (+ #3 /best-car-amplifier/); other blocks not updated (extra step not reached)'
json.dump(q,open('queue.json','w'),ensure_ascii=False,indent=1)
a=json.load(open('category_audit.json'))
for c in a['categories']:
    if c['id']==3127: c.update({'class':'done','done':'2026-12-31','words_after':1018,'version':'term form, unquoted attributes, one merged text; byte-exact read-back'})
json.dump(a,open('category_audit.json','w'),ensure_ascii=False,indent=1)
print(sum(1 for i in q['out_of_stock'] if i.get('status')=='todo'), [p['id'] for p in q['products'] if p.get('status')=='todo'], [c['id'] for c in q['categories'] if c['status']=='todo'][:6])
