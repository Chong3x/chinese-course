"""复习课 2：读课文 + 常错词练习。python3 -I gen/gen_review2.py /home/claude/lessons"""
import csv, json, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen import esc, section, BASE_CSS, EXTRA_CSS, py_of
from content import LESSONS
import review1
from allwords import Z, Z1, GROUPS
OUT = sys.argv[1]
WEAK = [w for w, *_ in review1.WORDS]
PY = {w: py for w, py, *_ in review1.WORDS}
FILLS = {a: q for L in LESSONS for q, a in L['fill']}
ZZ = dict(Z); ZZ.update(Z1)
def sent(w): return ZZ[w][1] or FILLS[w]
WR = {r['character'] for r in csv.DictReader(open('/home/claude/hsk30repo/corpus/syllabus2025/syllabus2025_writing_chars.tsv'), delimiter='\t') if r['level'] == '1'}
BYID = {L['id']: L for L in LESSONS}
TEXTS = ['L6', 'L7', 'L4', 'L10']   # 常错词最多的几课

def hl(t):
    t = t.replace('{', '').replace('}', '')
    ws = sorted([w for w in WEAK if w in t], key=len, reverse=True)
    if not ws: return esc(t)
    pat = re.compile('|'.join(map(re.escape, ws)))
    out, pos = [], 0
    for m in pat.finditer(t):
        out.append(esc(t[pos:m.start()])); out.append(f'<span class="wk">{esc(m.group())}</span>'); pos = m.end()
    out.append(esc(t[pos:]))
    return ''.join(out)

CSS = """
.wk { color: #9A3412; font-weight: 700; }
.wlist { display: flex; flex-wrap: wrap; gap: 14px; }
.wpill { background: #FDFCF8; border-radius: 16px; padding: 10px 20px; margin: 0; font-size: 34px; font-weight: 700; color: #14304A; }
.wpill i { font-style: normal; font-size: 26px; color: #17698F; margin-left: 10px; }
.big3 { font-size: 40px; line-height: 1.6; margin: 0; }
"""

def build():
    S = []
    S.append(('cover', section('cover', 'dark',
        '<p class="eyebrow">复习课</p>\n<h1>读课文 · 练常错的词</h1>\n<p class="lead">第 6、7、4、10 课的课文 · 常错的 40 个词</p>\n'
        '<p class="hello">读出来，用起来，就不会忘！</p>',
        '开场 1 分钟。今天不学新课：先读四篇以前学过的课文，再做三个练习。红色的词是她以前常读错、常忘的词。')))
    steps = [('①', '读课文 · 25 分钟', '四篇课文，每篇先大声读，再说红色词的拼音和意思。'),
             ('②', '读句子 · 10 分钟', '12 个常错词，放在新句子里读。'),
             ('③', '选词填空 · 12 分钟', '18 个常错词，每页 6 个。'),
             ('④', '看拼音写汉字 · 10 分钟', '10 个常错词，写在纸上或者打在聊天框里。')]
    cards = '\n'.join(f'<div class="step"><p class="k">{a}</p><p class="t">{esc(b)}</p><p class="d">{esc(c)}</p></div>' for a, b, c in steps)
    S.append(('plan', section('plan', 'alt',
        f'<p class="eyebrow">今天怎么上</p>\n<h2>今天做什么？</h2>\n<div class="steps4">\n{cards}\n</div>\n'
        '<p class="lead">红色的词 = 以前常错的词。40 个常错词，今天每个都会练到。</p>',
        '1 分钟。时间是参考，读课文最重要，可以多花时间；后面的练习做不完，留作作业。')))
    # 读课文
    for k, lid in enumerate(TEXTS, 1):
        L = BYID[lid]
        narrative = len(set(s for s, _ in L['text'])) == 1
        if narrative:
            inner = '\n'.join(f'<p class="para">{hl(t)}</p>' for _, t in L['text'])
        else:
            inner = '\n'.join(f'<div class="line"><p class="spk">{esc(s)}</p><p class="say">{hl(t)}</p></div>' for s, t in L['text'])
        S.append((f't{k}', section(f't{k}', '',
            f'<p class="eyebrow">读课文 {k} · 第 {L["num"]} 课</p>\n<h2>{esc(L["text_title"])}</h2>\n<div class="dialog big">\n{inner}\n</div>',
            '4 分钟。没有拼音，让她自己大声读。红色的词读错了，先等 3 秒让她自己想，再提示声母。读完翻到下一页检查红色的词。')))
        txt = ''.join(t for _, t in L['text']).replace('{', '').replace('}', '')
        ws = [w for w in WEAK if w in txt]
        pills = '\n'.join(f'<p class="wpill">{esc(w)}<i class="fragment">{esc(PY[w])}</i></p>' for w in ws)
        qrow = '\n'.join(f'<p class="qchip fragment">{esc(q)}</p>' for q, a in L['q'])
        ans = '；'.join(f'{q} {a}' for q, a in L['q'])
        S.append((f'c{k}', section(f'c{k}', 'alt',
            f'<p class="eyebrow">读课文 {k} · 检查</p>\n<h2>这些红色的词，你会读吗？</h2>\n<div class="wlist">\n{pills}\n</div>\n<div class="qrow">\n{qrow}\n</div>',
            f'2 分钟。指着每个词，她先读、说意思，再点击显示拼音。最后问课文问题。答案：{ans}')))
    # 分组：写字 10 个、读句子 12 个、填空 18 个
    rnd = random.Random('review2')
    writable = [w for w in WEAK if all(c in WR for c in w)]
    write = (writable + [w for w in ['问', '做', '都', '课', '听'] if w not in writable])[:10]
    rnd.shuffle(write)
    rest = [w for w in WEAK if w not in write]
    def conflict(a, b): return any(a in g and b in g for g in GROUPS)
    for _ in range(2000):
        rnd.shuffle(rest)
        fill = rest[:18]
        pages = [fill[i:i+6] for i in range(0, 18, 6)]
        if all(not conflict(a, b) for p in pages for a in p for b in p if a != b): break
    read = rest[18:]
    # 读句子
    for j in range(0, len(read), 6):
        part = read[j:j+6]
        rows = '\n'.join(f'<div class="row"><p class="n">{n+1}</p><p class="prompt">{hl(sent(w).replace("___", w))}</p><p class="ans fragment">{esc(PY[w])}</p></div>' for n, w in enumerate(part))
        sid = f'r{j // 6 + 1}'
        S.append((sid, section(sid, '',
            f'<p class="eyebrow">读句子（{"一二"[j // 6]}）</p>\n<h2>大声读，说说红色的词是什么意思</h2>\n<div class="rows tight">\n{rows}\n</div>',
            '5 分钟。她读整句，读完说红色词的意思（可以用俄语或哈萨克语）。点击显示红色词的拼音。')))
    # 选词填空（词库打乱，不和答案同位置）
    for j, part in enumerate(pages):
        bank = part[:]
        for _ in range(500):
            rnd.shuffle(bank)
            if all(a != b for a, b in zip(bank, part)): break
        chips = ''.join(f'<p class="chip">{esc(w)}</p>' for w in bank)
        rows = '\n'.join(f'<div class="row"><p class="n">{n+1}</p><p class="prompt">{esc(sent(w).replace("___", "______"))}</p><p class="ans fragment">{esc(w)}</p></div>' for n, w in enumerate(part))
        sid = f'f{j + 1}'
        S.append((sid, section(sid, 'alt' if j % 2 else '',
            f'<p class="eyebrow">选词填空（{"一二三"[j]}）</p>\n<div class="headrow"><h2>选词填空</h2><div class="chips">{chips}</div></div>\n<div class="rows tight">\n{rows}\n</div>',
            '4 分钟。她说出答案，再把整句读一遍，然后点击显示答案。')))
    # 看拼音写汉字
    for j in range(0, 10, 5):
        part = write[j:j+5]
        rows = '\n'.join(f'<div class="row"><p class="n">{n+1}</p><p class="prompt">{esc(PY[w])}</p><p class="ans fragment">{esc(w)}</p></div>' for n, w in enumerate(part))
        sid = f'w{j // 5 + 1}'
        S.append((sid, section(sid, 'gold' if j == 0 else '',
            f'<p class="eyebrow">看拼音写汉字（{"一二"[j // 5]}）</p>\n<h2>写在纸上，或者打在聊天框里</h2>\n<div class="rows">\n{rows}\n</div>',
            '5 分钟。最好让她写在纸上，拿给摄像头看；也可以在 Meet 聊天框里打出来。写完点击显示答案。写错的字让她再写三遍。')))
    S.append(('homework', section('homework', 'dark',
        '<p class="eyebrow">作业</p>\n<h1>每天 15 分钟</h1>\n<p class="lead">1 把今天的四篇课文每天读一遍　2 在网页上练“全词过关”，做完发汇报</p>\n'
        '<p class="hello">红色的词，下节课还要问！</p>',
        '1 分钟。下节课开头，把今天读错、写错的词再问一遍。')))
    return S, write, read, pages

def write_deck():
    root = os.path.join(OUT, 'RV2', 'project')
    os.makedirs(os.path.join(root, 'slides'), exist_ok=True)
    S, write, read, pages = build()
    for sid, h in S:
        open(os.path.join(root, 'slides', sid + '.html'), 'w', encoding='utf-8').write(h)
    from gen_review_deck import CSS as RCSS
    open(os.path.join(root, 'deck.css'), 'w', encoding='utf-8').write(BASE_CSS + EXTRA_CSS + RCSS + CSS)
    ids = [s for s, _ in S]
    idx = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-25T16:00:00Z"}, "lists": "css",
           "format": {"v": 1, "shared": ["project/deck.css"]},
           "title": "复习课 · 读课文和常错词练习", "cover": "cover", "order": ids,
           "sections": {"s1": {"description": "开场", "start": "cover"},
                        "s2": {"description": "读四篇课文", "start": "t1"},
                        "s3": {"description": "读句子", "start": "r1"},
                        "s4": {"description": "选词填空", "start": "f1"},
                        "s5": {"description": "看拼音写汉字和作业", "start": "w1"}},
           "faces": {"noto-sans-sc": {"family": "Noto Sans SC", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&display=swap"},
                     "zcool-kuaile": {"family": "ZCOOL KuaiLe", "href": "https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&display=swap"}},
           "designSystems": []}
    open(os.path.join(root, 'deck.json'), 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False))
    print(ids); print('write', write); print('read', read); print('fill', pages)

write_deck()
