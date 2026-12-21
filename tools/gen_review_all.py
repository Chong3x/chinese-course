"""全词过关页：python3 -I gen/gen_review_all.py /home/claude/practice"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import LESSONS
from content_l1 import L1
import review1
from allwords import Z, Z1, EXTRA, EXTRA_RU, pool, zao_py
OUT = sys.argv[1]
D = os.path.dirname(__file__)
ZZ = dict(Z); ZZ.update(Z1)
fills = {}
for L in [L1] + LESSONS:
    for q, a in L['fill']: fills.setdefault(a, q)
weak = {w for w, *_ in review1.WORDS}
buckets, seen, words = [], set(), []
def add(bid, label, items):
    ws = [x for x in items if x[0] not in seen]
    if not ws: return
    buckets.append({'id': bid, 'label': label})
    names = [x[0] for x in ws]
    for w, py, en, ru in ws:
        seen.add(w)
        zao, s = ZZ[w]
        words.append({'w': w, 'py': py, 'en': en, 'ru': ru, 'b': bid, 'bl': label, 'weak': w in weak,
                      'zao': [[c, zao_py(c)] for c in zao], 's': s or fills.get(w), 'pool': pool(w, names)})
for L in [L1] + LESSONS:
    add(L['id'], f"第 {L['num']} 课 · {L['title']}", [tuple(x[:4]) for x in L['words']])
add('B', '补充：10 个单字词', [(w, py, en, EXTRA_RU[w]) for w, py, en in EXTRA['words']])
add('W', '⭐ 常忘的一级词', [tuple(x[:4]) for x in review1.WORDS])
data = {'title': '全词过关', 'sub': f'总复习 · 第 1–10 课全部生词 · {len(words)} 个', 'buckets': buckets, 'words': words}
tpl = open(os.path.join(D, 'ra_template.html'), encoding='utf-8').read()
css = open(os.path.join(D, 'ra_css.html'), encoding='utf-8').read()
js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
html = tpl.replace('__TITLE__', '全词过关 · 第 1–10 课全部生词').replace('__CSS__', css).replace('__DATA__', js)
os.makedirs(OUT, exist_ok=True)
p = os.path.join(OUT, 'RA_practice.html'); open(p, 'w', encoding='utf-8').write(html)
print(p, len(words), [(b['id'], sum(1 for x in words if x['b'] == b['id'])) for b in buckets], 'weak', sum(x['weak'] for x in words))
missing = [x['w'] for x in words if not x['s']]
print('no sentence:', missing)
