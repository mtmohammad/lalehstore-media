import json
D='done 2026-12-27'
q=json.load(open('seo/queue.json'))
res={26857:'6 imp (12 m): no block (no gaming headset in stock); dealer word removed from title; link to out-of-stock Arctis 7P black unlinked',
24504:'151 imp: title «مشخصات … (مدل قدیمی)» + not-in-stock notice (no midrange in stock); content H1 → H2',
27275:'7 imp: no block (no headset in stock); dealer word removed from title',
26877:'2 imp: no block; dealer word removed from title; link to out-of-stock Arctis 9x unlinked',
26970:'0 imp: noindex,follow; dealer word removed from title',
24743:'156 imp: title «مشخصات … (مدل قدیمی)» + notice with JBL Club 194T; competitor link (bahramshop.ir) unlinked',
26838:'0 imp: noindex,follow; dealer word removed from title',
24777:'17 imp: no block (no midrange in stock); dealer word removed from title',
23785:'164 imp: title «مشخصات … (مدل قدیمی)» + notice with JBL A704, Infinity 2804A, Kenwood 804; links to out-of-stock 6185 and bahramshop.ir unlinked',
23799:'738 imp: title «مشخصات … (مدل قدیمی)» + notice with 3 four-channel amps; link to out-of-stock 4650 unlinked'}
n=0
for it in q['out_of_stock']:
    if it['id'] in res: it['status']=D; it['result']=res[it['id']]; n+=1
assert n==10
for p in q['products']:
    if p.get('id') in (57450,56732): p['status']=D
have={p.get('id') for p in q['products']}
if 57450 not in have: q['products'].append({'id':57450,'url':'https://lalehstore.com/infinity-reference-4032cfx/','name':'باند گرد اینفینیتی 4032CFX سری Reference','status':D})
for it in q['priority']:
    if it['task']=='products' and it['date']=='2026-12-13': it['progress']=it.get('progress','')+' | 2026-12-27: /infinity-reference-4032cfx/ (57450) done'; it['status']='done 2026-12-27'
    if it['task']=='products' and it['date']=='2026-12-12': it['progress']=it.get('progress','')+' | 2026-12-27: /carozeria-crx-6926/ (56732) done'; it['status']='done 2026-12-27'
    if it['task']=='review' and it['date']=='2026-12-27': it['status']='partial 2026-12-27: site 7-day position + top-45 page comparison in seo/log/2026-12-27.md; per-page list of position > 20 still to do'
    if it['task']=='blog-sync': it['progress']=it.get('progress','')+' | 2026-12-27: not run (time); 3086 text links /best-car-speaker/, /best-oval-car-speaker/, /jbl-vs-infinity/; #13 /jbl-infinity-original-speaker/ still to be linked from 3082/3080/hubs'
json.dump(q,open('seo/queue.json','w'),ensure_ascii=False,indent=1)
a=json.load(open('seo/category_audit.json'))
for c in a['categories']:
    if c['id']==3086: c.update({'class':'done','done':'2026-12-27','words_after':697,'version':'term form, unquoted attributes, one merged text'})
    if c['id'] in (3122,3131,3107): c['skip_2026-12-27']='0 products in stock (live check) → no text day until models are in stock'
json.dump(a,open('seo/category_audit.json','w'),ensure_ascii=False,indent=1)
print(sum(1 for i in q['out_of_stock'] if i.get('status')=='todo'), [ (p['id'],p['status']) for p in q['products'] if p.get('status')=='todo'])
