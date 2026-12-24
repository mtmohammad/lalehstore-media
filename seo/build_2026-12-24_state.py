import json
D='done 2026-12-24'
q=json.load(open('seo/queue.json'))
res={33372:'41 imp: title + not-in-stock notice; redirecting link unlinked',33131:'182 imp: title + notice; typed prices removed',32773:'3 imp: unchanged (no same type in stock)',32813:'238 imp: title + notice with 2 in-stock speakers',32316:'3 imp: unchanged',32171:'0 imp: noindex,follow',31075:'5 imp: unchanged',31054:'51 imp: title + notice; OOS link unlinked',27717:'9 imp: unchanged',27652:'2 imp: unchanged'}
for it in q['out_of_stock']:
    if it['id'] in res: it['status']=D; it['result']=res[it['id']]
have={p.get('id') for p in q['products']}
for i,s,n in [(57505,'jbl-origin-a9','مانیتور جی بی ال Origin A9'),(57464,'jbl-fuse-passive-dual-8-subwoofer','ساب جی بی ال FUSE')]:
    if i not in have: q['products'].append({'id':i,'url':f'https://lalehstore.com/{s}/','name':n,'status':D})
for it in q['priority']:
    if it['task']=='products' and it['date']=='2026-12-12': it['progress']=it.get('progress','')+' | 2026-12-24: /jbl-origin-a9/ (57505) and /jbl-fuse-passive-dual-8-subwoofer/ (57464) done; /carozeria-crx-6926/ pending'
    if it['task']=='keyword-pass' and it.get('id')==3080: it['status']=D; it['status_note']='merged into 3080 text day'
    if it['task']=='blog-sync': it['progress']+=' | 2026-12-24: #12 /jbl-vs-infinity/ linked from 3080 (text day) and 3082; #11 linked from 3080; hub tags still to link'
json.dump(q,open('seo/queue.json','w'),ensure_ascii=False,indent=1)
a=json.load(open('seo/category_audit.json'))
for c in a['categories']:
    if c['id']==3080: c.update({'class':'done','done':'2026-12-24','words_after':520,'version':'term form, unquoted attributes, one merged text'})
json.dump(a,open('seo/category_audit.json','w'),ensure_ascii=False,indent=1)
json.dump({'taken':'2026-12-24','note':'rollback: remove the ls-seo block and reverse the listed text replacements','items':[
{'id':57505,'rank_math_before':{'title':'خرید مانیتور اندروید جی بی ال A9 | JBL Origin A9 ۹ اینچ ۴/۶۴','description':'مشخصات و قیمت مانیتور اندروید جی بی ال A9 JBL Origin A9 با رم ۴، حافظه ۶۴ گیگ، کارپلی، اندروید اتو و DSP. قبل از خرید، قاب و سازگاری با خودرو را بررسی کنید.'},'content_sha_before':'2c54e1251e2123e8b3a8814573ed473d13dac86402d53f8142ea2fbbbee5e1ff','excerpt_replacements':[['12 ما ضمانت','12 ماه ضمانت'],['وای‌فای و بلوتوث ۵.۴ ، WIFI دوبانده','وای‌فای دوبانده و بلوتوث ۵.۴']],'media_57876_alt_before':''},
{'id':57464,'rank_math_before':{'title':'خرید ساب باکس جی بی ال JBL Fuse ا نمایندگی جی بی ال','description':'مشخصات، قیمت و راهنمای خرید ساب باکس جی بی ال JBL Fuse. طراحی 2 عدد ساب ووفر Dual 8 اینچ کم‌جا، آمپلی‌فایر خارجی لازم است.'},'content_sha_before':'431f18cc23e0de74fe6fa01f5525df7740674a90b51e979aa2589eb8ea84afe2'},
{'id':33372,'title_before':'کابل تبدیل USB به لایتنینگ پرودو مدل ALBR025 طول 0.25 | لاله استور','content_sha_before':'47a9647f2c97ba703c6551e91b131ea6188ac6a4cdc23b5d6e4b028b1da1e555','unlinked':'https://lalehstore.com/%d9%87%d8%af%d9%81%d9%88%d9%86-%d9%be%d8%b1%d9%88%d8%af%d9%88-1008/','replacements':[['شرکت های پیشگام و در زمینه','شرکت‌های پیشگام در زمینه']]},
{'id':33131,'title_before':'خرید و قیمت ردیاب خودرو لندر مدل LD-62R | نمايندگي لندر | لاله استور','content_sha_before':'fa50b3ca1e0923ff18cbab44d71db876f517c766660b2066275fbe33c4debaa5','replacements':[['در حال حاضر در بازار ایران حدود <strong>2 میلیون و 900 هزار تومان</strong> است. البته این قیمت ممکن است با توجه به شرایط بازار و فروشنده، کمی متغیر باشد.','به شرایط بازار و فروشنده بستگی دارد و متغیر است.'],['حدود <strong>150 هزار تومان</strong> است.','جداگانه پرداخت می‌شود.']]},
{'id':32813,'title_before':'مشخصات، قیمت و خرید اسپیکر بلوتوثی سامسونگ مدل Sound Tower MX-T70 | لاله استور','content_sha_before':'600bb97cd4ea7458201d757a3634f32b6cccc774b3aaf632ee65328fc37fd6a9','replacements':[['یک از اسپیکر های پر قدرت','یکی از اسپیکرهای پرقدرت']]},
{'id':31054,'title_before':'مشخصات، قیمت روز و خرید اندروید باکس مکسیدر مدل MX-AT3 JS3241 | لاله استور','content_sha_before':'99b433f3f1464e4a24db5c4cf1c19edbeece5945b1af93fd7a6d53a3e0389730','unlinked':'https://lalehstore.com/...mx-at3-js1621/','replacements':[['قوی ترین و پر کاربرد ترین','قوی‌ترین و پرکاربردترین'],['تلوزیون','تلویزیون'],['روز مره','روزمره'],['اینستا گرام','اینستاگرام']]},
{'id':32171,'title_before':'مشخصات، خرید و قیمت هدفون بی سیم پرودو مدل PD-X1008 | نمايندگي پرودو | لاله استور','robots_before':'index (no robots meta)'},
{'taxonomy':'product_cat','id':3082,'description_sha_before':'34eae51152293577ae9d0a159b360009146f4a573cd83f741b78f1b4796ecaa5','rollback':'remove the li linking /jbl-vs-infinity/'}]},open('seo/backup/2026-12-24/products.json','w'),ensure_ascii=False,indent=1)
print(sum(1 for x in q['out_of_stock'] if x.get('status')=='todo'))
