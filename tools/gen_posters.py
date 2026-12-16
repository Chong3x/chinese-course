"""手机海报：每课课文（拼音版 + 汉字版）和认字特训词表。
python3 -I gen/gen_posters.py OUT_HTML_DIR  → 再用 /tmp/pt/shot.js 截图成 PNG"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts_py import toks, L1, LESSONS
from site_map import lesson_nav
from review1 import GROUPS

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
e = lambda s: html.escape(str(s))
ZK = '/home/claude/vendor/fonts/zk/package'
FONTS = open(ZK + '/index.css', encoding='utf-8').read().replace('url(./files/', f'url(file://{ZK}/files/')

CSS = FONTS + """
@font-face{font-family:'Noto Sans SC';font-weight:400;src:local('Noto Sans CJK SC'),local('NotoSansCJKsc-Regular')}
@font-face{font-family:'Noto Sans SC';font-weight:700;src:local('Noto Sans CJK SC Bold'),local('NotoSansCJKsc-Bold')}
*{box-sizing:border-box} html,body{margin:0}
body{width:1080px;background:#F7F5EE;color:#14304A;font-family:'Noto Sans SC',sans-serif}
.top{background:#14304A;color:#F7F5EE;padding:56px 64px 48px;position:relative;overflow:hidden}
.top:after{content:'';position:absolute;right:-90px;top:-90px;width:300px;height:300px;border-radius:50%;background:#2FA4D8;opacity:.25}
.k{color:#F2C14E;font-size:30px;font-weight:700;letter-spacing:2px;margin:0}
h1{font-family:'ZCOOL KuaiLe','Noto Sans SC',sans-serif;font-weight:400;font-size:92px;margin:10px 0 6px;line-height:1.1}
.tagline{display:inline-block;margin-top:16px;font-size:30px;font-weight:700;border-radius:14px;padding:8px 22px}
.t-py{background:#2FA4D8;color:#0B2236}.t-hz{background:#F2C14E;color:#14304A}
.body{padding:40px 48px 24px;display:flex;flex-direction:column;gap:18px}
.line{background:#FDFCF8;border-radius:24px;padding:22px 28px;display:flex;gap:20px;align-items:flex-start;box-shadow:0 2px 0 #E4E0D4}
.spk{flex:none;font-size:26px;font-weight:700;color:#F7F5EE;background:#17698F;border-radius:12px;padding:6px 0;width:118px;text-align:center;margin-top:6px}
.spk.b{background:#9A3412}
.say{font-size:44px;line-height:1.55;margin:0;flex:1}
.py .say{line-height:2.25}
ruby{ruby-position:over}.rb{display:inline-block;margin:0 2px} rt{font-size:21px;color:#17698F;font-weight:400;letter-spacing:0}
.nw{color:#17698F;font-weight:700}
.py .nw{color:#14304A;background:linear-gradient(transparent 62%,#FBE3A0 62%)}
.hz .nw{background:linear-gradient(transparent 62%,#CFE6F1 62%);color:#14304A}
.foot{margin:12px 48px 56px;background:#FDFCF8;border:4px dashed #14304A;border-radius:28px;padding:28px 34px}
.foot .h{font-family:'ZCOOL KuaiLe','Noto Sans SC',sans-serif;font-size:46px;margin:0 0 14px;color:#9A3412}
.boxes{display:flex;gap:22px;flex-wrap:wrap}
.box{font-size:32px;font-weight:700;display:flex;align-items:center;gap:12px}
.box i{display:inline-block;width:46px;height:46px;border:4px solid #14304A;border-radius:10px}
.foot p{font-size:28px;color:#3D4F63;margin:16px 0 0;line-height:1.5}
.sig{text-align:center;font-size:24px;color:#8A97A3;margin:0 0 40px}
/* 词表 */
.grp{margin:0 48px 26px;background:#FDFCF8;border-radius:28px;padding:22px 28px 10px}
.grp .gh{font-family:'ZCOOL KuaiLe','Noto Sans SC',sans-serif;font-size:44px;margin:0 0 10px;color:#17698F}
.wrow{display:grid;grid-template-columns:200px 220px 1fr;align-items:center;gap:18px;padding:12px 4px;border-top:2px dashed #E2E8EC}
.wrow .w{font-size:56px;font-weight:700;margin:0}
.wrow .p{font-size:32px;color:#17698F;font-weight:700;margin:0}
.wrow .m{font-size:26px;color:#3D4F63;margin:0;line-height:1.35}
.test .wrow{grid-template-columns:200px 1fr 1fr}
.test .blank{height:46px;border-bottom:3px solid #9AA9B5}
"""

def page(body):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'

def ruby_line(text, words, with_py):
    out = []
    for w, p in toks(text):
        cls = ' class="nw"' if w in words else ''
        if with_py and not p and w in '，。！？、：；”' and out and out[-1].endswith('</ruby></span>'):
            out[-1] = out[-1][:-7] + e(w) + '</span>'; continue
        if p and with_py:
            out.append(f'<span class="rb"><ruby{cls}>{e(w)}<rt>{e(p)}</rt></ruby></span>')
        elif cls:
            out.append(f'<span{cls}>{e(w)}</span>')
        else:
            out.append(e(w))
    return ''.join(out)

def label(L):
    nav = lesson_nav(L['id'], L['title'])
    return '水平测试课' if nav['level'] == 'start' else f"HSK {nav['lv']} · 第 {nav['no']} 课"

def lesson_poster(L, with_py):
    words = {w for w, *_ in L['words']}
    speakers = []
    for s, _ in L['text']:
        if s not in speakers: speakers.append(s)
    narrative = len(speakers) == 1
    lines = ''
    for s, t in L['text']:
        spk = '' if narrative else f'<span class="spk{" b" if speakers.index(s) % 2 else ""}">{e(s)}</span>'
        lines += f'<div class="line">{spk}<p class="say">{ruby_line(t, words, with_py)}</p></div>'
    tag = '<span class="tagline t-py">拼音版 · 先跟着拼音读</span>' if with_py else '<span class="tagline t-hz">汉字版 · 不看拼音，挑战一下！</span>'
    tip = ('读熟了以后，换汉字版再读。蓝底的是这一课的生词。' if with_py else
           '读不出来的字先想 3 秒，再看拼音版。黄色是这一课的生词。')
    return page(f'''<div class="top"><p class="k">{e(label(L))} · {e(L['title'])}</p><h1>{e(L['text_title'])}</h1>{tag}</div>
<div class="body {'py' if with_py else 'hz'}">{lines}</div>
<div class="foot"><p class="h">朗读打卡 🎤</p><div class="boxes"><span class="box"><i></i>第一遍</span><span class="box"><i></i>第二遍</span><span class="box"><i></i>第三遍</span></div>
<p>每读完一遍打一个勾。读第三遍的时候录音，发给老师！<br>{e(tip)}</p></div>
<p class="sig">我的中文课 · HSK 4 加油！</p>'''.replace('蓝底', '黄底' if with_py else '蓝底').replace('黄色是', '蓝底的是'))

def words_poster(test, groups, part):
    grps = ''
    for name, sub, items in groups:
        rows = ''
        for w, py, en, ru, h, ex in items:
            if test:
                rows += f'<div class="wrow"><p class="w">{e(w)}</p><div class="blank"></div><div class="blank"></div></div>'
            else:
                rows += f'<div class="wrow"><p class="w">{e(w)}</p><p class="p">{e(py)}</p><p class="m">{e(ex)}<br>{e(en)} / {e(ru)}</p></div>'
        grps += f'<div class="grp"><p class="gh">{e(name)} · {e(sub)}</p>{rows}</div>'
    tag = ('<span class="tagline t-hz">自测版 · 写出拼音和意思</span>' if test else '<span class="tagline t-py">学习版 · 看字、读拼音、记意思</span>')
    tip = ('先用学习版学，再拿这一张考自己：遮住学习版，写出拼音和意思。写错的词，明天再考一次。' if test else
           '每天花 5 分钟：先看汉字，自己读出来，再看拼音对一对。')
    return page(f'''<div class="top"><p class="k">认字特训 1 · 第 5–6 课 · {part}</p><h1>40 个词，一定认得！</h1>{tag}</div>
<div class="body" style="padding:36px 0 0"></div>{'<div class="test">' if test else '<div>'}{grps}</div>
<div class="foot"><p class="h">每天打卡 ✅</p><div class="boxes">{''.join(f'<span class="box"><i></i>{d}</span>' for d in ['周一','周二','周三','周四','周五','周六','周日'])}</div>
<p>{e(tip)}</p></div><p class="sig">我的中文课 · HSK 4 加油！</p>''')

jobs = []
for L in [L1] + LESSONS[:7]:
    nav = lesson_nav(L['id'], L['title'])
    base = '00_水平测试课' if nav['level'] == 'start' else f"HSK2_{nav['no']:02d}"
    name = f"{base}_{L['title'].replace('，', '').replace('？', '').replace('！', '')}"
    for with_py, tag in ((True, '拼音版'), (False, '汉字版')):
        f = os.path.join(OUT, f'{name}_{tag}.html')
        open(f, 'w', encoding='utf-8').write(lesson_poster(L, with_py)); jobs.append(f)
for gi, (groups, part) in enumerate(((GROUPS[:2], '上（1–18）'), (GROUPS[2:], '下（19–40）')), 1):
    for test, tag in ((False, '学习版'), (True, '自测版')):
        f = os.path.join(OUT, f'认字特训1_{gi}{"上下"[gi-1]}_{tag}.html')
        open(f, 'w', encoding='utf-8').write(words_poster(test, groups, part)); jobs.append(f)
json.dump(jobs, open(os.path.join(OUT, 'jobs.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(jobs))

# ---- 每课词单 ----
def vocab_poster(L, test):
    rows = ''
    for k, (w, py, en, ru) in enumerate(L['words'], 1):
        if test:
            rows += f'<div class="wrow"><p class="w"><span class="no">{k}</span>{e(w)}</p><div class="blank"></div><div class="blank"></div></div>'
        else:
            rows += f'<div class="wrow"><p class="w"><span class="no">{k}</span>{e(w)}</p><p class="p">{e(py)}</p><p class="m">{e(en)}<br>{e(ru)}</p></div>'
    tag = ('<span class="tagline t-hz">自测版 · 写出拼音和意思</span>' if test else '<span class="tagline t-py">学习版 · 看字、读拼音、记意思</span>')
    tip = ('先用学习版学，再拿这一张考自己：写出拼音和意思，拍照发给老师。写错的词，明天再考一次。' if test else
           '每天花 5 分钟：先遮住拼音和意思，看汉字自己读出来，再对一对。')
    extra = '<style>.wrow .w{display:flex;align-items:center;gap:14px}.no{font-size:22px;font-weight:700;color:#8A97A3;width:34px;text-align:right}.vocab .wrow{grid-template-columns:260px 250px 1fr}.vocab.test .wrow{grid-template-columns:260px 1fr 1fr}</style>'
    return page(f'''{extra}<div class="top"><p class="k">{e(label(L))} · 生词表 · {len(L['words'])} 个词</p><h1>{e(L['title'])}</h1>{tag}</div>
<div style="height:36px"></div><div class="vocab{' test' if test else ''}"><div class="grp">{rows}</div></div>
<div class="foot"><p class="h">每天打卡 ✅</p><div class="boxes">{''.join(f'<span class="box"><i></i>{d}</span>' for d in ['周一','周二','周三','周四','周五','周六','周日'])}</div>
<p>{e(tip)}</p></div><p class="sig">我的中文课 · HSK 4 加油！</p>''')

vjobs = []
for L in [L1] + LESSONS[:7]:
    nav = lesson_nav(L['id'], L['title'])
    base = '00_水平测试课' if nav['level'] == 'start' else f"HSK2_{nav['no']:02d}"
    name = f"{base}_{L['title'].replace('，', '').replace('？', '').replace('！', '')}"
    for test, tag in ((False, '词单_学习版'), (True, '词单_自测版')):
        f = os.path.join(OUT, f'{name}_{tag}.html')
        open(f, 'w', encoding='utf-8').write(vocab_poster(L, test)); vjobs.append(f)
json.dump(vjobs, open(os.path.join(OUT, 'vjobs.json'), 'w', encoding='utf-8'), ensure_ascii=False)
