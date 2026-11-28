"""生成模拟考试网页：python3 -I gen/gen_mock.py OUT_DIR
带拼音（按官方词表分词，词上注音），和 HSK 二级试卷一样。"""
import csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from mock1 import MOCK
from pypinyin import pinyin, Style

R = '/home/claude/hsk30repo/corpus/syllabus2025/'
WP = {}
for r in csv.DictReader(open(R + 'syllabus2025_words.tsv', encoding='utf-8'), delimiter='\t'):
    if int(r['level']) <= 2 and len(r['word']) > 1:
        WP.setdefault(r['word'], r['pinyin'])
WP.update({'有时候': 'yǒu shíhou', '一点儿': 'yìdiǎnr', '点儿': 'diǎnr', '哪儿': 'nǎr', '那个': 'nàge', '哪个': 'nǎge', '这个': 'zhège',
           '个子': 'gèzi', '家里': 'jiā li', '手里': 'shǒu li', '那里': 'nàli', '二十': 'èrshí', '画画': 'huà huà', '不太': 'bú tài',
           '还不错': 'hái búcuò', '好啊': 'hǎo a', '两年': 'liǎng nián', '一杯': 'yì bēi', '一本': 'yì běn', '一个': 'yí gè'})
MAXL = max(map(len, WP))
SINGLE = {'得': 'de', '着': 'zhe', '了': 'le', '过': 'guo', '的': 'de', '吗': 'ma', '吧': 'ba', '呢': 'ne', '啊': 'a', '地': 'de'}
TONE4 = set('àèìòùǜ')

def char_py(c):
    return pinyin(c, style=Style.TONE, heteronym=False)[0][0]

def tokens(s):
    """[[汉字, 拼音], ...]；括号里的拼音（书写题）原样保留"""
    out, i = [], 0
    while i < len(s):
        m = re.match(r'（[^）]*）', s[i:])
        if m:
            out.append([m.group(0), '']); i += len(m.group(0)); continue
        c = s[i]
        if not re.match(r'[一-鿿]', c):
            out.append([c, '']); i += 1; continue
        for l in range(min(MAXL, len(s) - i), 1, -1):
            w = s[i:i + l]
            if w in WP:
                out.append([w, WP[w]]); i += l; break
        else:
            out.append([c, SINGLE.get(c) or char_py(c)]); i += 1
    # 一、不 变调（单独出现时）
    for k, (w, p) in enumerate(out):
        if w in ('一', '不'):
            nxt = next((q for _, q in out[k + 1:] if q), '')
            first = re.match(r"[^aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]*[aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+", nxt)
            t4 = bool(first and set(first.group(0)) & TONE4)
            if w == '一' and nxt: out[k][1] = 'yí' if t4 else 'yì'
            if w == '不' and nxt: out[k][1] = 'bú' if t4 else 'bù'
    return out

def walk(o):
    if isinstance(o, dict):
        r = {}
        for k, v in o.items():
            if k in ('text', 'q') and isinstance(v, str):
                r[k] = v; r[k + '_t'] = tokens(v)
            elif k in ('opts', 'bank', 'replies') and isinstance(v, list):
                r[k] = v; r[k + '_t'] = [tokens(x) for x in v]
            elif k == 'word':
                r[k] = v; r['word_py'] = WP.get(v) or ' '.join(char_py(c) for c in v)
            else:
                r[k] = walk(v)
        return r
    if isinstance(o, list):
        return [walk(x) for x in o]
    return o

if __name__ == '__main__':
    OUT = sys.argv[1]
    data = walk(MOCK)
    HW = open('/home/claude/vendor/hw/package/dist/hanzi-writer.min.js', encoding='utf-8').read()
    strokes = {}
    for p in MOCK['parts']:
        for it in p['items']:
            if 'char' in it:
                strokes[it['char']] = json.load(open(f"/home/claude/vendor/hwd/package/{it['char']}.json", encoding='utf-8'))
    def js(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    tpl = open(os.path.join(os.path.dirname(__file__), 'mock_template.html'), encoding='utf-8').read()
    html = (tpl.replace('__TITLE__', MOCK['title']).replace('__HANZI_WRITER__', HW.replace('</script', '<\\/script'))
               .replace('__DATA__', js(data)).replace('__STROKES__', js(strokes)))
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, 'mock-1.html')
    open(p, 'w', encoding='utf-8').write(html)
    if '--dump' in sys.argv:
        for part in data['parts']:
            for it in part['items']:
                for k in ('text_t', 'q_t'):
                    if k in it: print(' '.join(f'{w}[{p}]' if p else w for w, p in it[k]))
                for k in ('opts_t',):
                    for o in it.get(k, []): print('  ', ' '.join(f'{w}[{p}]' for w, p in o))
            for k in ('bank_t', 'replies_t'):
                for o in part.get(k, []): print('  ', ' '.join(f'{w}[{p}]' if p else w for w, p in o))
    print(p, len(html))
