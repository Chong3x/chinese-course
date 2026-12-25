"""总复习（全词过关）上课幻灯片：python3 -I gen/gen_ra_deck.py /home/claude/lessons"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen import esc, section, BASE_CSS, EXTRA_CSS
from gen_review_deck import CSS as RCSS

OUT = sys.argv[1]
URL = 'chong3x.github.io/chinese-course/hsk2/review-all.html'
D = json.loads(open('/home/claude/practice/RA_practice.html', encoding='utf-8').read().split('const D = ', 1)[1].split(';\nconst KEY', 1)[0])
WORDS = D['words']
N = len(WORDS)
CSS = """
.brow { background: #FDFCF8; border-radius: 20px; padding: 14px 28px; display: grid; grid-template-columns: 120px 230px 1fr; align-items: center; gap: 22px; }
.brow .zh { font-size: 76px; font-weight: 700; margin: 0; text-align: center; }
.brow .pm { margin: 0; display: flex; flex-direction: column; gap: 2px; }
.brow .pm b { font-size: 34px; color: #17698F; }
.brow .pm span { font-size: 24px; color: #3D4F63; }
.brow .ex { margin: 0; display: flex; flex-direction: column; gap: 4px; }
.brow .ex b { font-size: 30px; color: #14304A; }
.brow .ex span { font-size: 34px; }
.brows { display: flex; flex-direction: column; gap: 14px; }
"""

def grid(ws, show_zao=True):
    return '\n'.join(
        f'<div class="kcard"><p class="zh">{esc(x["w"])}</p><div class="more fragment"><span class="py">{esc(x["py"])}</span>'
        + (f'<span class="ex">{esc("、".join(c for c, _ in x["zao"][:2]))}</span>' if show_zao else '') + '</div></div>'
        for x in ws)

def build():
    S = []
    S.append(('cover', section('cover', 'dark',
        f'<p class="eyebrow">总复习</p>\n<h1>全词过关</h1>\n<p class="lead">第 1–10 课全部 {N} 个词</p>\n'
        '<p class="hello">每个词都要认得、会读、会用！</p>',
        '开场 1 分钟。告诉她：今天不学新课，也不考试。我们把学过的词全部过一遍，读不出来的词一直练到会为止。')))
    steps = [('①', '大声读 · 15 分钟', '她用自己的设备打开练习网页，在 Meet 里共享屏幕，用“大声读”读常忘的 40 个词。'),
             ('②', '单字词 · 10 分钟', '学新版大纲里单独列出的字：但 右 名 啊 地 就 左 时 考。'),
             ('③', '网页怎么练 · 5 分钟', '讲清楚过关规则，让她当场练几题。以后每天在家练。'),
             ('④', '新课 · 30 分钟', 'HSK 3 第 1 课《新年的打算》：生词、造词、课文。')]
    cards = '\n'.join(f'<div class="step"><p class="k">{a}</p><p class="t">{esc(b)}</p><p class="d">{esc(c)}</p></div>' for a, b, c in steps)
    S.append(('plan', section('plan', 'alt',
        f'<p class="eyebrow">今天怎么上</p>\n<h2>先复习，再上新课</h2>\n<div class="steps4">\n{cards}\n</div>\n<p class="urlline">练习网页：{URL}</p>',
        '1 分钟。前 30 分钟用这套课件复习，后 30 分钟换到《HSK 3 · 第 1 课 · 新年的打算》课件。'
        '一定要让她在自己的设备上打开网页并共享屏幕：进度保存在她的浏览器里，回家可以接着练。'
        '新课 30 分钟讲不完的部分（语法练习、游戏），放到下节课开头。')))
    boxes = [('过关规则', '一个词连续答对 3 次才过关。常忘的词要连续对 4 次。答错一次，从 0 开始。'),
             ('大声读', '看汉字大声读，再说意思。老师说对不对，她自己点“读对了”或“读不出来”。'),
             ('每天汇报', '每天练 15 分钟，最后点“生成今日汇报”，把文字发给老师。')]
    cards = '\n'.join(f'<div class="box3"><p class="t">{esc(t)}</p><p class="d">{esc(d)}</p></div>' for t, d in boxes)
    S.append(('rules', section('rules', 'gold',
        f'<p class="eyebrow">怎么用练习网页</p>\n<h2>一直练，直到全部变绿</h2>\n<div class="boxes">\n{cards}\n</div>\n'
        '<p class="lead">已经过关的词也会时不时再考，答错了就要重新过关。</p>',
        '2 分钟。网页首页下面有全部词的格子：绿色是过关，红框是常忘。点一个词能看拼音、意思和造词。'
        '练习范围可以选“全部”、“常忘词”或者某一课。')))
    weak = [x for x in WORDS if x['weak']]
    for i in range(0, len(weak), 10):
        k = i // 10 + 1
        S.append((f'weak{k}', section(f'weak{k}', '',
            f'<p class="eyebrow">大声读 · 常忘的词（{"一二三四五"[k-1]}）</p>\n<h2>看汉字，大声读出来</h2>\n<div class="grid5 dense">\n{grid(weak[i:i+10])}\n</div>',
            '5 分钟。如果网页打不开，就用这几页：你指一个词，她 3 秒内读出来并说意思，再点击显示拼音和造词。'
            '读不出来的词记下来，下课前再问一次。')))
    B = [x for x in WORDS if x['b'] == 'B']
    from allwords import Z
    for i in range(0, len(B), 3):
        k = i // 3 + 1
        rows = '\n'.join(
            f'<div class="brow"><p class="zh">{esc(x["w"])}</p><p class="pm"><b>{esc(x["py"])}</b><span>{esc(x["ru"])}</span></p>'
            f'<p class="ex"><b>{esc("、".join(c for c, _ in x["zao"]))}</b><span class="fragment">{esc(x["s"].replace("___", x["w"]))}</span></p></div>'
            for x in B[i:i+3])
        S.append((f'b{k}', section(f'b{k}', 'alt',
            f'<p class="eyebrow">新版大纲单独列出的单字词（{"一二三"[k-1]}）</p>\n<h2>这些字，单独也要认得</h2>\n<div class="brows">\n{rows}\n</div>',
            '5 分钟。这些字她在“但是、左边、名字、时候、考试”里见过，新版大纲把单字也单独列出来了。'
            '重点讲“地”（慢慢地、高兴地：放在动词前面，读 de）和“名”（第一名）。每个字先读造词，再点击显示例句让她读。')))
    for b in D['buckets']:
        if b['id'] in ('B', 'W'): continue
        ws = [x for x in WORDS if x['b'] == b['id']]
        for i in range(0, len(ws), 10):
            sid = f'f{b["id"]}_{i // 10 + 1}'
            S.append((sid, section(sid, '',
                f'<p class="eyebrow">闪电认字（备用）· {esc(b["label"])}</p>\n<h2>3 秒读出来</h2>\n<div class="grid5 dense">\n{grid(ws[i:i+10])}\n</div>',
                '备用页：网页打不开，或者想全班一起快速过一遍的时候用。你指一个词，她 3 秒内读出来，再点击显示答案。')))
    S.append(('homework', section('homework', 'dark',
        f'<p class="eyebrow">复习作业</p>\n<h1>每天 15 分钟</h1>\n<p class="lead">打开练习网页，点“开始一直练”，做完发汇报</p>\n'
        f'<p class="hello">目标：一周内 {N}/{N} 全部过关！</p>',
        '1 分钟。这一页可以在复习部分结束时讲，然后换到新课课件。每天检查她发来的汇报：看“最常错”的词，下节课开头先问这些词。')))
    return S

def write():
    root = os.path.join(OUT, 'RA', 'project')
    os.makedirs(os.path.join(root, 'slides'), exist_ok=True)
    S = build()
    for sid, html in S:
        open(os.path.join(root, 'slides', sid + '.html'), 'w', encoding='utf-8').write(html)
    open(os.path.join(root, 'deck.css'), 'w', encoding='utf-8').write(BASE_CSS + EXTRA_CSS + RCSS + CSS)
    ids = [s for s, _ in S]
    idx = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-21T18:00:00Z"}, "lists": "css",
           "format": {"v": 1, "shared": ["project/deck.css"]},
           "title": "总复习 · 全词过关（第 1–10 课）", "cover": "cover", "order": ids,
           "sections": {"s1": {"description": "开场和方法", "start": "cover"},
                        "s2": {"description": "大声读：常忘的词", "start": "weak1"},
                        "s3": {"description": "单字词", "start": "b1"},
                        "s4": {"description": "备用：每课闪电认字", "start": next(s for s in ids if s.startswith('fL'))},
                        "s5": {"description": "作业", "start": "homework"}},
           "faces": {"noto-sans-sc": {"family": "Noto Sans SC", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&display=swap"},
                     "zcool-kuaile": {"family": "ZCOOL KuaiLe", "href": "https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&display=swap"}},
           "designSystems": []}
    open(os.path.join(root, 'deck.json'), 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False))
    print(len(ids), ids)

write()
