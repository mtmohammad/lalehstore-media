# 2026-12-19: in-stock JBL products 57451 (Stage1 52F) and 56344 (Stage1 621F): minimal corrections + ls-seo block (template B).
# Input: seo/backup/2026-12-19/product-<id>.json (exact live content). Output: seo/blocks/2026-12-19-product-<id>.json {content, excerpt}.
import json, hashlib
S = 'https://lalehstore.com/'
ZW = '\u200c'
def fix_zw(s): return s.replace(ZW + ' ', ZW)
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
out = {}
# 57451 Stage1 52F
d = json.load(open('seo/backup/2026-12-19/product-57451.json'))
c, e = fix_zw(d['content']), fix_zw(d['excerpt'])
c = rep(c, '<a href="https://lalehstore.com/car-speaker/">بلندگوهای جی بی ال</a>', '<a href="https://lalehstore.com/car-speaker/jbl-car-speaker/">باند جی بی ال</a>')
c = rep(c, 'است،<a href', 'است، <a href')
c += ('\n<!-- ls-seo:start -->\n<p style="text-align: justify;">برای مقایسه باندهای گرد و بیضی و انتخاب بین نصب با آمپلی فایر یا بدون آن، راهنمای '
      f'<a href="{S}best-car-speaker/">بهترین باند ماشین</a> را بخوانید.</p>\n<!-- ls-seo:end -->')
out[57451] = {'content': c, 'excerpt': e}
# 56344 Stage1 621F
d = json.load(open('seo/backup/2026-12-19/product-56344.json'))
c, e = fix_zw(d['content']), fix_zw(d['excerpt'])
for a, b, n in [('خودرو های', 'خودروهای', 1), ('خودرو ها', 'خودروها', 2), ('بلندگو های', 'بلندگوهای', 1)]:
    c = rep(c, a, b, n)
c = rep(c, '<a href="https://lalehstore.com/jbl-stage3-627/">باند جی بی ال Stage3 627</a> هم با امپدانس 3 اهم از همان رادیو پخش صدای بلندتری می‌گیرد.',
        '<a href="https://lalehstore.com/jbl-club-6520/">باند جی بی ال Club 6520</a> هم با امپدانس 3 اهم و حساسیت 92 دسی‌بل از همان رادیو پخش صدای بلندتری می‌گیرد.')
c = rep(c, '<a href="https://lalehstore.com/car-speaker/jbl-car-speaker/">بلندگو جی بی ال</a>', '<a href="https://lalehstore.com/car-speaker/jbl-car-speaker/">باند جی بی ال</a>')
c += ('\n<!-- ls-seo:start -->\n<p style="text-align: justify;">برای مقایسه Stage1 621F با باندهای گرد و بیضی دیگر و انتخاب بین نصب با آمپلی فایر یا بدون آن، راهنمای '
      f'<a href="{S}best-car-speaker/">بهترین باند ماشین</a> را بخوانید.</p>\n<!-- ls-seo:end -->')
out[56344] = {'content': c, 'excerpt': e}
for k, v in out.items():
    js = json.dumps(v, ensure_ascii=False)
    open(f'seo/blocks/2026-12-19-product-{k}.json', 'w', encoding='utf-8').write(js)
    print(k, hashlib.sha256(v['content'].encode()).hexdigest(), hashlib.sha256(v['excerpt'].encode()).hexdigest(), ZW + ' ' in v['content'])
