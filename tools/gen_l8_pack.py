"""第 8 课（生日快乐）海报：课文拼音版 / 汉字版 / 纯拼音版、词单、会写的字（笔顺）。
python3 -I gen/gen_l8_pack.py OUT_HTML_DIR"""
import json, os, sys
OUT = sys.argv[1]
sys.argv = [sys.argv[0], '/tmp/_posters_all']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_posters as P
from texts_py import toks, LESSONS

LID = os.environ.get('LID', 'L9')
L = next(x for x in LESSONS if x['id'] == LID)
from site_map import lesson_nav
_nav = lesson_nav(L['id'], L['title'])
os.makedirs(OUT, exist_ok=True)
e = P.e
name = f"HSK2_{_nav['no']:02d}_{L['title'].replace('，', '').replace('？', '').replace('！', '')}"
jobs = []

def save(fn, html):
    f = os.path.join(OUT, fn); open(f, 'w', encoding='utf-8').write(html); jobs.append(f)

save(f'{name}_课文_拼音版.html', P.lesson_poster(L, True))
save(f'{name}_课文_汉字版.html', P.lesson_poster(L, False))

# 纯拼音版：只有拼音，没有汉字
NOPUNCT = set('，。！？、：；“”')
def py_line(text, words):
    out, start = [], True
    PUN = {'，': ', ', '。': '. ', '！': '! ', '？': '? ', '：': ': ', '、': ', ', '“': '“', '”': '” '}
    for w, p in toks(text):
        if not p:
            out.append(e(PUN.get(w, w)))
            if w in '。！？': start = True
            continue
        if start:
            p = p[:1].upper() + p[1:]; start = False
        out.append(('<b class="nwp">' if w in words else '') + e(p) + ('</b>' if w in words else '') + ' ')
    s = ''.join(out)
    for x in ',.!?': s = s.replace(' ' + x, x)
    return s

words = {w for w, *_ in L['words']}
speakers = []
for s, _ in L['text']:
    if s not in speakers: speakers.append(s)
lines = ''
for s, t in L['text']:
    lines += f'<div class="line"><span class="spk{" b" if speakers.index(s) % 2 else ""}">{e(s)}</span><p class="say pyonly">{py_line(t, words)}</p></div>'
extra = '<style>.pyonly{font-size:38px;line-height:1.6;font-family:"Noto Sans SC",sans-serif}.nwp{color:#17698F}.t-po{background:#BFE3CB;color:#14304A}</style>'
save(f'{name}_课文_纯拼音版.html', P.page(f'''{extra}<div class="top"><p class="k">{e(P.label(L))} · {e(L['title'])}</p><h1>{e(L['text_title'])}</h1><span class="tagline t-po">纯拼音版 · 听写和朗读用</span></div>
<div class="body">{lines}</div>
<div class="foot"><p class="h">挑战 ✍️</p><div class="boxes"><span class="box"><i></i>读一遍</span><span class="box"><i></i>写出汉字</span><span class="box"><i></i>对照汉字版改</span></div>
<p>看拼音，把整篇课文用汉字写在本子上，写完对照汉字版自己改，拍照发给老师！蓝色的是这一课的生词。</p></div>
<p class="sig">我的中文课 · HSK 4 加油！</p>'''))

save(f'{name}_词单_学习版.html', P.vocab_poster(L, False))
save(f'{name}_词单_自测版.html', P.vocab_poster(L, True))

# 会写的字：笔顺 + 田字格
def svg_char(strokes, upto, size, grid=True, ghost=False):
    g = ''
    if grid:
        g = (f'<rect x="2" y="2" width="{size-4}" height="{size-4}" fill="#FFFDF7" stroke="#C9B9A6" stroke-width="3"/>'
             f'<line x1="0" y1="{size/2}" x2="{size}" y2="{size/2}" stroke="#E6D9C9" stroke-width="2" stroke-dasharray="8 6"/>'
             f'<line x1="{size/2}" y1="0" x2="{size/2}" y2="{size}" stroke="#E6D9C9" stroke-width="2" stroke-dasharray="8 6"/>')
    paths = ''
    for i, d in enumerate(strokes):
        if upto is None:
            col = '#D6DEE4' if ghost else None
        elif i < upto - 1:
            col = '#14304A'
        elif i == upto - 1:
            col = '#C2410C'
        else:
            col = '#E3E8EC'
        if col is None: continue
        paths += f'<path d="{d}" fill="{col}"/>'
    sc = size / 1024 * 0.86
    off = size * 0.07
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">{g}'
            f'<g transform="translate({off},{off}) scale({sc},{-sc}) translate(0,-900)">{paths}</g></svg>')

rows = ''
for c, py, w in L['write']:
    st = json.load(open(f'/home/claude/vendor/hwd/package/{c}.json', encoding='utf-8'))['strokes']
    steps = ''.join(f'<div class="stp">{svg_char(st, k, 96)}<span>{k}</span></div>' for k in range(1, len(st) + 1))
    practice = svg_char(st, None, 150, ghost=True) * 2 + svg_char([], None, 150) * 3
    rows += f'''<div class="wc"><div class="wh"><div class="big">{svg_char(st, len(st) + 1, 170)}</div>
<div class="wi"><p class="c">{e(c)} <span>{e(py)}</span></p><p class="ww">{e(w)} · {len(st)} 笔</p></div></div>
<div class="steps">{steps}</div><div class="prac">{practice}</div></div>'''
extra = '''<style>.wc{margin:0 48px 26px;background:#FDFCF8;border-radius:28px;padding:24px 28px}
.wh{display:flex;gap:26px;align-items:center}.wi .c{font-size:60px;font-weight:700;margin:0}.wi .c span{font-size:40px;color:#17698F;margin-left:10px}
.wi .ww{font-size:30px;color:#3D4F63;margin:6px 0 0}.steps{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 14px}
.stp{display:flex;flex-direction:column;align-items:center;gap:2px}.stp span{font-size:20px;color:#8A97A3;font-weight:700}
.prac{display:flex;gap:10px;flex-wrap:wrap}</style>'''
save(f'{name}_会写的字.html', P.page(f'''{extra}<div class="top"><p class="k">{e(P.label(L))} · 会写的字 · {len(L['write'])} 个</p><h1>{e(L['title'])}</h1><span class="tagline t-hz">看笔顺，一笔一笔写</span></div>
<div style="height:36px"></div>{rows}
<div class="foot"><p class="h">写字打卡 ✍️</p><div class="boxes"><span class="box"><i></i>每个字写 5 遍</span><span class="box"><i></i>边写边说拼音</span><span class="box"><i></i>拍照发给老师</span></div>
<p>橙色的是这一笔，按数字顺序写。前两个格子是描红，后面三个格子自己写。也可以写在作业本上。</p></div>
<p class="sig">我的中文课 · HSK 4 加油！</p>'''))

json.dump(jobs, open(os.path.join(OUT, 'jobs.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(jobs))
