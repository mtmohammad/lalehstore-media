import json
D='done 2026-12-29'
q=json.load(open('seo/queue.json'))
res={23943:'18 imp (12 m): replacement block (JBL A704, Infinity 2804A, Kenwood 804); dealer word removed from title; link to out-of-stock MBA 8001 unlinked; empty img alt filled',
25838:'12 imp: no block (no speaker case in stock); title kept (JBL); link to out-of-stock PartyBox 1000 unlinked',
26342:'0 imp: noindex,follow; dealer word removed from title; link to out-of-stock Arctis 1 wireless unlinked; empty img alt filled',
26395:'15 imp: no block (no headset in stock); dealer word removed from title',
26430:'36 imp: title «مشخصات … (مدل قدیمی)» + not-in-stock notice (no headset in stock); dealer word removed',
26524:'0 imp: noindex,follow; dealer word removed; link to out-of-stock PS5 standard unlinked; content H1 → H2',
26039:'0 imp: noindex,follow; dealer word removed; links to out-of-stock Flip 6 and Select 2 unlinked',
26235:'3 imp: no block; dealer word removed; 3 empty img alts filled',
26320:'0 imp: noindex,follow; dealer word removed; empty img alt filled',
26205:'4 imp: no block; dealer word removed; link to out-of-stock Arctis Prime unlinked'}
n=0
for it in q['out_of_stock']:
    if it['id'] in res: it['status']=D; it['result']=res[it['id']]; n+=1
assert n==10
for p in q['products']:
    if p.get('id') in (56739,56733): p['status']=D
for it in q['priority']:
    if it['task']=='products' and it['date']=='2026-12-09': it['progress']=it.get('progress','')+' | 2026-12-29: /carozeria-crx-6986/ (56739) done; 21346 pending'
    if it['task']=='products' and it['date']=='2026-12-11': it['progress']=it.get('progress','')+' | 2026-12-29: /carozeria-crx-6946/ (56733) done'; it['status']=D
    if it['task']=='pioneer-crosslink': it['progress']=it.get('progress','')+' | 2026-12-29: 7750 (11563) and 4750 (19476) done. Next: 6986, 2050'
    if it['task']=='faq-backfill': it['progress']=it.get('progress','')+' | 2026-12-29: 56420, 56611, 56612, 56610 checked (oldest first): every GSC query ≥5 imp already answered by their 4 FAQ + comparison sections → no new FAQ; 56610/56611 got one line linking /infinity-primus-1270-vs-reference-123wsl/. Next: 56419, 56418, 56421, 56422'
    if it['task']=='blog-sync': it['progress']=it.get('progress','')+' | 2026-12-29: 3077 text links #13 /jbl-infinity-original-speaker/ and #14 /speaker-without-amplifier/ (plus #7, #11, #12, #9); 3082/3080/hubs for #13/#14 still pending (extra step not reached)'
json.dump(q,open('seo/queue.json','w'),ensure_ascii=False,indent=1)
a=json.load(open('seo/category_audit.json'))
for c in a['categories']:
    if c['id']==3077: c.update({'class':'done','done':'2026-12-29','words_after':1245,'version':'term form, unquoted attributes, one merged text'})
json.dump(a,open('seo/category_audit.json','w'),ensure_ascii=False,indent=1)
print(sum(1 for i in q['out_of_stock'] if i.get('status')=='todo'), [ (p['id']) for p in q['products'] if p.get('status')=='todo'])
