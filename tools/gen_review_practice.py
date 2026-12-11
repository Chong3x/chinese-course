"""认字特训的练习页：python3 -I gen/gen_review_practice.py /home/claude/practice"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from review1 import R1
from i18n import PRACTICE, LANGS, TITLES
OUT = sys.argv[1]
D = os.path.dirname(__file__)
TPL = open(os.path.join(D, 'practice_template.html'), encoding='utf-8').read()
HW = open('/home/claude/vendor/hw/package/dist/hanzi-writer.min.js', encoding='utf-8').read()
L = R1
strokes = {c: json.load(open(f'/home/claude/vendor/hwd/package/{c}.json', encoding='utf-8')) for c, _, _ in L['write']}
data = {'id': L['id'], 'title': L['title'], 'sub': '认字特训 · HSK 2 · 第 5–6 课常忘的 40 个词',
        'words': [list(x) for x in L['words']], 'text_title': L['text_title'],
        'text': [list(x) for x in L['text']], 'narrative': True,
        'q': [list(x) for x in L['q']], 'fill': [list(x) for x in L['fill']], 'fill_bank': L['fill_bank'],
        'order': [[list(c), a] for c, a in L['order']], 'fix': [list(x) for x in L['fix']],
        'write': [{'c': c, 'py': py, 'word': w} for c, py, w in L['write']],
        'tr': TITLES.get('R1', {}),
        'plans': {str(d): ['pX', m] for d, m in {0: ['cards', 'recog'], 1: ['recog', 'listen'], 2: ['cards', 'read'], 3: ['recog', 'write'], 4: ['listen', 'recog'], 5: ['cards', 'hw'], 6: ['recog', 'read']}.items()},
        'nav': {"id": "R1", "level": "hsk2", "lv": 2, "no": 0, "title": L['title'], "lesson": "hsk2/index.html", "practice": "hsk2/review-1.html"}}
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
html = (TPL.replace('__TITLE__', '认字特训 1 · 课后练习').replace('__HANZI_WRITER__', HW.replace('</script', '<\\/script'))
        .replace('__DATA__', js(data)).replace('__I18N__', js(PRACTICE)).replace('__LANGS__', js(LANGS))
        .replace('__STROKES__', js(strokes)).replace('__AUDIO__', js({})))
os.makedirs(OUT, exist_ok=True)
p = os.path.join(OUT, 'R1_practice.html'); open(p, 'w', encoding='utf-8').write(html); print(p, len(html))
