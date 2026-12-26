import json
D='done 2026-12-26'
q=json.load(open('seo/queue.json'))
res={26818:'2 imp (12 m): unchanged (no gaming headset in stock)',26789:'16 imp: unchanged (no gaming headset in stock)',27197:'0 imp: noindex,follow',
27787:'76 imp: title «مشخصات … (مدل قدیمی)» + not-in-stock notice; wrong jbl.com QUANTUM200 link unlinked',28101:'3 imp: no block (no headset in stock); link to out-of-stock Quantum 600 unlinked',
28049:'1 imp: unchanged (no gaming headset in stock)',24040:'19 imp: replacement block (2 in-stock Porodo SoundTec speakers)',27830:'1 imp: replacement block',
28010:'3 imp: replacement block',26922:'41 imp: title «مشخصات … (مدل قدیمی)» (dealer word removed) + notice; link to out-of-stock Arctis 7 White unlinked'}
n=0
for it in q['out_of_stock']:
    if it['id'] in res: it['status']=D; it['result']=res[it['id']]; n+=1
assert n==10
have={p.get('id') for p in q['products']}
for i,s,nm in [(57463,'jbl-basspro-nano','ساب اکتیو زیر صندلی جی بی ال BassPro Nano'),(57452,'jbl-club-64sq','باند گرد جی بی ال Club 64SQ')]:
    if i not in have: q['products'].append({'id':i,'url':f'https://lalehstore.com/{s}/','name':nm,'status':D})
    else:
        for p in q['products']:
            if p.get('id')==i: p['status']=D
for it in q['priority']:
    if it['task']=='products' and it['date']=='2026-12-13': it['progress']=it.get('progress','')+' | 2026-12-26: /jbl-basspro-nano/ (57463) and /jbl-club-64sq/ (57452) done; /infinity-reference-4032cfx/ (57450) pending'
    if it['task']=='blog-sync': it['progress']=it.get('progress','')+' | 2026-12-26: no new article since 12-23; 3087 text links /best-car-speaker/, /best-oval-car-speaker/, /premier-vs-kenwood-jbl-amplifier/'
json.dump(q,open('seo/queue.json','w'),ensure_ascii=False,indent=1)
a=json.load(open('seo/category_audit.json'))
for c in a['categories']:
    if c['id']==3087: c.update({'class':'done','done':'2026-12-26','words_after':553,'version':'term form, unquoted attributes, one merged text'})
json.dump(a,open('seo/category_audit.json','w'),ensure_ascii=False,indent=1)
print(sum(1 for i in q['out_of_stock'] if i.get('status')=='todo'))
