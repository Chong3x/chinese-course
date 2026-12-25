import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import LESSONS, DICT
from content_h3 import H3
LESSONS = LESSONS + H3
from allwords import Z, zao_py

OUT = sys.argv[1] if len(sys.argv) > 1 else ''  # e.g. /home/claude/lessons

# official pinyin lookup for review words
E = {}
for l in open('/home/claude/hsk30repo/corpus/syllabus2025/syllabus2025_entries.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if p[0] != 'index':
        E.setdefault(p[4], []).append((int(p[1]) if p[1].isdigit() else 9, p[5]))
PY_FIX = {'要一个': 'yào yí gè', '一个': 'yí gè', '很好': 'hěn hǎo', '很长': 'hěn cháng', '不是': 'bú shì', '不去': 'bú qù', '三间': 'sān jiān', '说汉语': 'shuō Hànyǔ', '我会': 'wǒ huì', '我家': 'wǒ jiā', '她的': 'tā de', '男的': 'nán de', '女的': 'nǚ de', '这个': 'zhège', '去过': 'qùguo', '上边': 'shàngbian', '下边': 'xiàbian', '我们': 'wǒmen'}
def py_of(w):
    if w in PY_FIX: return PY_FIX[w]
    if w in E: return sorted(E[w])[0][1]
    out, i = [], 0
    while i < len(w):
        for l in range(len(w) - i, 0, -1):
            if w[i:i+l] in E:
                out.append(sorted(E[w[i:i+l]])[0][1]); i += l; break
        else:
            raise KeyError(w)
    return ' '.join(out)

BASE_CSS = open('/home/claude/deck/project/deck.css', encoding='utf-8').read()
EXTRA_CSS = """
/* 游戏与新课 */
.nzgrid { display: grid; grid-template-columns: repeat(7, 1fr); gap: 18px; }
.nzcard { background: #FDFCF8; border-radius: 20px; padding: 14px 8px 16px; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.nzcard .zh { font-size: 96px; font-weight: 700; margin: 0; line-height: 1.15; color: #14304A; }
.nzcard .py { font-size: 30px; color: #17698F; font-weight: 700; margin: 0; text-align: center; }
.nzcard .ru { font-size: 24px; color: #3D4F63; margin: 0; text-align: center; line-height: 1.25; }
.cgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; align-items: start; }
.ccard { background: #FDFCF8; border-radius: 22px; padding: 20px 24px 22px; display: flex; flex-direction: column; gap: 12px; }
.ccard .cw { font-size: 44px; font-weight: 700; margin: 0; }
.ccard .cm { font-size: 24px; color: #3D4F63; margin: -8px 0 2px; }
.ccard .cw i { font-style: normal; font-size: 26px; color: #17698F; font-weight: 700; margin-left: 6px; }
.crow { display: flex; flex-direction: row; gap: 14px; align-items: flex-start; border-top: 2px solid #E3EAEF; padding-top: 10px; }
.crow .cc { font-size: 52px; font-weight: 700; color: #9A3412; margin: 0; width: 64px; text-align: center; line-height: 1.1; flex: none; }
.crow .cl { display: flex; flex-direction: column; gap: 4px; flex: 1; }
.crow .cz { font-size: 24px; margin: 0; line-height: 1.35; color: #3D4F63; }
.crow .cz b { font-size: 30px; color: #14304A; }
.crow .cz i { font-style: normal; color: #17698F; font-weight: 700; }
.crow .cz.none { color: #6B7B8A; }
.zcard { gap: 4px; padding: 16px 10px; }
.zcard .zz { font-size: 30px; font-weight: 700; color: #17698F; margin: 0; text-align: center; }
.goal { font-size: 30px; font-weight: 700; color: #14304A; background: #F2C14E; border-radius: 16px; padding: 12px 28px; margin: 0; align-self: flex-start; }
.wcard .mean { font-size: 26px; font-weight: 700; color: #17698F; margin: 0; text-align: center; }
.row .tag2 { font-size: 26px; font-weight: 700; color: #F7F5EE; background: #9A3412; border-radius: 10px; padding: 4px 14px; margin: 0; }
.headrow { display: flex; align-items: center; gap: 48px; }
.rows.tight { gap: 12px; }
.rows.tight .row { padding: 12px 28px; }
.vcard { background: #FDFCF8; border-radius: 20px; padding: 22px 14px; display: flex; flex-direction: column; align-items: center; gap: 6px; }
.vcard .zh { font-size: 52px; font-weight: 700; margin: 0; }
.vcard .py { font-size: 28px; color: #17698F; font-weight: 700; margin: 0; }
.vcard .en { font-size: 24px; color: #3D4F63; margin: 0; text-align: center; }
.vcard .ru { font-size: 24px; color: #3D4F63; margin: 0; text-align: center; }
.rule-ru { font-size: 26px; color: #3D4F63; margin: -12px 0 0; line-height: 1.4; max-width: 1500px; }
.rule { font-size: 30px; font-weight: 700; color: #14304A; background: #F2C14E; border-radius: 16px; padding: 12px 28px; margin: 0; align-self: flex-start; }
.exs { display: flex; flex-direction: column; gap: 12px; }
.exs .ex { font-size: 40px; line-height: 1.5; margin: 0; padding-left: 28px; border-left: 8px solid #2FA4D8; }
.dialog { display: flex; flex-direction: column; gap: 10px; background: #FDFCF8; border-radius: 24px; padding: 32px 40px; }
.dialog .line { display: flex; gap: 20px; align-items: baseline; }
.dialog .spk { font-size: 26px; font-weight: 700; color: #F7F5EE; background: #17698F; border-radius: 10px; padding: 2px 0; width: 120px; text-align: center; flex: none; margin: 0; }
.dialog .say { font-size: 32px; line-height: 1.5; margin: 0; flex: 1; }
.dialog.big { padding: 22px 40px; gap: 6px; }
.dialog.big .say { font-size: 33px; }
.dialog .para { font-size: 34px; line-height: 1.6; margin: 0; }
.dialog.big .para { font-size: 36px; }
/* 默写 */
.dict { display: grid; grid-template-columns: 1.25fr 1fr; gap: 28px; }
.dcol { background: #FDFCF8; border-radius: 24px; padding: 22px 30px; display: flex; flex-direction: column; gap: 10px; }
.dcol .dh { font-size: 28px; font-weight: 700; color: #F7F5EE; background: #17698F; border-radius: 12px; padding: 6px 18px; margin: 0 0 4px; align-self: flex-start; }
.dcol.pyc .dh { background: #9A3412; }
.drow { display: flex; align-items: center; gap: 18px; min-height: 76px; border-bottom: 2px dashed #D9E2E8; }
.drow:last-child { border-bottom: none; }
.drow .n { font-size: 28px; font-weight: 700; color: #F7F5EE; background: #14304A; border-radius: 50%; width: 46px; height: 46px; display: flex; align-items: center; justify-content: center; margin: 0; flex: none; }
.drow .a { margin: 0; display: flex; align-items: baseline; gap: 16px; }
.drow .a b { font-size: 46px; }
.drow .a i { font-style: normal; font-size: 26px; color: #17698F; font-weight: 700; }
.dcol.pyc .drow .a b { font-size: 38px; color: #9A3412; }
.dcol.pyc .drow .a i { color: #3D4F63; font-size: 28px; }
"""

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def render(s, pinyin, words):
    def rep(m):
        w = m.group(1)
        if pinyin:
            py = words.get(w) or {'得': 'de', '着': 'zhe', '过': 'guo'}.get(w) or py_of(w)
            return f'<span class="nw">{esc(w)}</span><span class="nwpy">{esc(py)}</span>'
        return esc(w)
    out = []
    pos = 0
    for m in re.finditer(r'\{([^}]+)\}', s):
        out.append(esc(s[pos:m.start()]))
        out.append(rep(m))
        pos = m.end()
    out.append(esc(s[pos:]))
    return ''.join(out)

def section(sid, cls, body, notes):
    c = f' class="{cls}"' if cls else ''
    return f'<section id="{sid}"{c}>\n{body}\n<aside>{esc(notes)}</aside>\n</section>\n'

def dict_slide(key, D):
    hz = '\n'.join(f'<div class="drow"><p class="n">{k+1}</p><p class="a fragment"><b>{esc(w)}</b><i>{esc(py_of(w))}</i></p></div>' for k, w in enumerate(D['hz']))
    py = '\n'.join(f'<div class="drow"><p class="n">{k+1}</p><p class="a fragment"><b>{esc(py_of(w))}</b><i>{esc(w)}</i></p></div>' for k, w in enumerate(D['py']))
    words = '、'.join(D['hz']) + '；拼音：' + '、'.join(D['py'])
    return ('dictation', section('dictation', 'alt',
        f'<p class="eyebrow">默写 · {esc(D["from"])}</p>\n<h2>听写：老师说，你写在纸上</h2>\n'
        f'<div class="dict">\n<div class="dcol"><p class="dh">写汉字</p>\n{hz}\n</div>\n<div class="dcol pyc"><p class="dh">写拼音（带声调）</p>\n{py}\n</div>\n</div>',
        f'6 分钟。每个词你读两遍，她写在纸上（不看屏幕上的答案）。写完 10 个，让她把纸举到摄像头前，你再一个一个点击显示答案，她自己用红笔改。'
        f'左边只用 HSK 1–2 要求会写的字，所以要写汉字；右边的字还不要求会写，只写拼音和声调。错的词放进今天的作业里。'
        f'这次的词：{words}'))

def build(L):
    words = {w: py for w, py, en, ru in L['words']}
    n = L['num']
    S = []  # (id, html)
    # 1 cover
    S.append(('cover', section('cover', 'dark',
        f'<p class="eyebrow">{L.get("label", f"第 {n} 课")}</p>\n<h1>{esc(L["title"])}</h1>\n'
        f'<p class="lead">话题：{esc(L["topic"])}</p>\n<p class="hello">今天学 {len(L['words'])} 个新词，认识它们的汉字！</p>',
        f'开场 1 分钟。本课 {len(L['words'])} 个生词全部来自 2025 年官方 HSK 考试大纲二级词表，话题“{L["topic"]}”。'
        '她的弱项是认汉字：今天每个环节都先看汉字、后看拼音，拼音一律点击才出现。')))
    # 2 warm
    qs = '\n'.join(f'<p class="q fragment">{esc(q)}</p>' for q in L['warm'])
    S.append(('warm', section('warm', 'alt',
        f'<p class="eyebrow">热身 · 聊一聊</p>\n<h2>热身：聊一聊</h2>\n<div class="qs">\n{qs}\n</div>\n'
        '<p class="tip">先听，再看。听不懂可以说：“请再说一遍。”</p>',
        '5 分钟。先口头问，她答不出来再点击显示文字。问题里已经用了今天的一些生词，她能听懂就说明这些词她会说，今天重点练认字。')))
    # 3 review
    cards = '\n'.join(f'<div class="wcard"><p class="zh">{esc(w)}</p><p class="mean fragment">{esc(py_of(w))}</p></div>' for w in L['review'])
    S.append(('review', section('review', '',
        f'<p class="eyebrow">复习 · {esc(L["review_title"])}</p>\n<h2>还认识这些字吗？</h2>\n<div class="grid5">\n{cards}\n</div>\n'
        '<p class="goal">看汉字，说拼音和意思</p>',
        '4 分钟。随便指一个词，她看汉字读出来、说出意思，再点击显示拼音。读不出来的词记下来，这节课结束前再问一次。')))
    # 3b 默写
    # 默写页已按老师要求去掉
    # 4-5 new words
    NS = (len(L['words']) + 9) // 10
    # 本课新字（按字上课）
    if L.get('newchars'):
        nc = L['newchars']
        cards = '\n'.join(f'<div class="nzcard"><p class="zh">{esc(c)}</p><div class="fragment"><p class="py">{esc(p_)}</p><p class="ru">{esc(r)}</p></div></div>' for c, p_, r in nc)
        S.append(('chars', section('chars', 'dark',
            f'<p class="eyebrow">本课新字 · {len(nc)} 个</p>\n<h2>今天要认的新字</h2>\n<div class="nzgrid">\n{cards}\n</div>',
            '3 分钟。先一个一个指着字，问她认不认识、像什么；再点击显示拼音和意思。'
            '这些是这一课所有词里真正新的字，别的字她在一、二级都学过。下面学生词时，每个词都由这些字组成。')))
    for i in range(NS):
        chunk = L['words'][i*10:(i+1)*10]
        cards = '\n'.join(
            f'<div class="vcard"><p class="zh">{esc(w)}</p><p class="py">{esc(py)}</p><p class="en">{esc(en)}</p><p class="ru">{esc(ru)}</p></div>'
            for w, py, en, ru in chunk)
        sid = f'new{i+1}'
        S.append((sid, section(sid, '',
            f'<p class="eyebrow">生词 {i*10+1}–{i*10+len(chunk)}</p>\n<h2>生词（{"一二三四"[i]}）</h2>\n<div class="grid5">\n{cards}\n</div>',
            '5 分钟。每个词：你读两遍，她跟读两遍，再用这个词说一句话。'
            '读完这一页，用手遮住拼音（或者让她闭眼睛再睁开），指着汉字让她再读一遍。俄文释义请你课前核对。')))
    # 5a 拆字造词（HSK 3 起）：每个字单独拆开，再组双字词
    chai = None
    try:
        from content_h3 import CHAI, HINT
        if all(w in CHAI for w, *_ in L['words']): chai = CHAI
    except ImportError:
        pass
    if chai:
        PER = 3
        ws = L['words']
        for i in range(0, len(ws), PER):
            cards = []
            for w, py, en, ru, *_ in ws[i:i+PER]:
                rows = []
                for c, items in chai[w].items():
                    if items:
                        lst = ''.join(f'<p class="cz"><b>{esc(x)}</b> <i>{esc(p_)}</i> <span>{esc(r)}</span></p>' for x, p_, r in items)
                        rows.append(f'<div class="crow"><p class="cc">{esc(c)}</p><div class="cl fragment">{lst}</div></div>')
                    else:
                        h = HINT.get(c)
                        tip = (f'<p class="cz none"><b>{esc(h[0])}</b> {esc(h[1])}</p><p class="cz none">{esc(h[2])}</p>' if h
                               else f'<p class="cz none">这个字先记住“{esc(w)}”就行</p>')
                        rows.append(f'<div class="crow"><p class="cc">{esc(c)}</p><div class="cl fragment">{tip}</div></div>')
                if not rows:
                    prev = next((x for x, *_ in ws if x != w and w in x), '')
                    rows.append(f'<div class="crow"><p class="cc">{esc(w)}</p><div class="cl"><p class="cz none">前面学过：{esc(prev)}{"的“" + esc(w) + "”" if prev else ""}，单独用也是一个词</p></div></div>')
                cards.append(f'<div class="ccard"><p class="cw">{esc(w)} <i>{esc(py)}</i></p><p class="cm">{esc(ru)}</p>{"".join(rows)}</div>')
            k = i // PER + 1
            sid = f'chai{k}'
            S.append((sid, section(sid, 'alt',
                f'<p class="eyebrow">拆字造词 {i+1}–{min(i+PER, len(ws))}</p>\n<h2>这个字，还能用在哪儿？</h2>\n<div class="cgrid">\n' + '\n'.join(cards) + '\n</div>',
                '每个词 2–3 分钟。指着一个字，先问她：“这个字你在哪个词里见过？”她说出一个就夸一下。'
                '然后点击显示，一起读，说说意思。前面已经拆过的字不再重复。没有别的常用词的字，给的是偏旁小窍门。')))
    # 5b 造词（每个生词）
    if not chai and all(w in Z for w, *_ in L['words']):
        for i in range(NS):
            chunk = L['words'][i*10:(i+1)*10]
            cards = '\n'.join(
                f'<div class="vcard zcard"><p class="zh">{esc(w)}</p>' + ''.join(f'<p class="zz fragment">{esc(c)}</p>' for c in Z[w][0][:3]) + '</div>'
                for w, *_ in chunk)
            sid = f'zao{i+1}'
            S.append((sid, section(sid, 'alt',
                f'<p class="eyebrow">造词 {i*10+1}–{i*10+len(chunk)}</p>\n<h2>用这个词，还能说什么？</h2>\n<div class="grid5">\n{cards}\n</div>',
                '5 分钟。指着一个词，先让她自己说出能想到的词语或搭配（说出一个就夸一下），再点击显示参考造词，让她读一遍。'
                '参考：' + '；'.join(f"{w}：{'、'.join(Z[w][0])}" for w, *_ in chunk))))
    # 6-7 grammar
    for i, g in enumerate(L['gram']):
        exs = '\n'.join(f'<p class="ex">{render(e, True, words)}</p>' for e in g['ex'])
        rows = '\n'.join(f'<div class="row"><p class="n">{k+1}</p><p class="prompt">{esc(p)}</p><p class="ans fragment">{esc(a)}</p></div>'
                         for k, (p, a) in enumerate(g['prac']))
        sid = f'gram{i+1}'
        S.append((sid, section(sid, 'alt',
            f'<p class="eyebrow">语法 {i+1}</p>\n<h2>{esc(g["title"])}</h2>\n<p class="rule">{esc(g["rule"])}</p>\n'
            + (f'<p class="rule-ru">{esc(g["rule_ru"])}</p>\n' if g.get('rule_ru') else '') +
            f'<div class="exs">\n{exs}\n</div>\n<div class="rows">\n{rows}\n</div>',
            '6 分钟。先读例句，她跟读；再让她回答下面两个问题，答完点击显示参考答案。'
            '最后让她自己用这个句型说两句关于自己的话。')))
    # 8 text with pinyin, 9 text hanzi only + questions
    narrative = len(set(s for s, _ in L['text'])) == 1
    def dialog(pinyin, big):
        if narrative:
            inner = '\n'.join(f'<p class="para">{render(t, pinyin, words)}</p>' for _, t in L['text'])
        else:
            inner = '\n'.join(f'<div class="line"><p class="spk">{esc(s)}</p><p class="say">{render(t, pinyin, words)}</p></div>' for s, t in L['text'])
        return f'<div class="dialog{" big" if big else ""}">\n{inner}\n</div>'
    S.append(('text1', section('text1', '',
        f'<p class="eyebrow">课文 · 拼音版</p>\n<h2>{esc(L["text_title"])}</h2>\n{dialog(True, False)}',
        '5 分钟。你先读一遍，她跟读一遍。生词后面有拼音。读完以后翻到下一页，不看拼音再读一遍。')))
    qrow = '\n'.join(f'<p class="qchip fragment">{esc(q)}</p>' for q, a in L['q'])
    ans = '；'.join(f'{q} {a}' for q, a in L['q'])
    S.append(('text2', section('text2', 'alt',
        f'<p class="eyebrow">课文 · 汉字版（挑战）</p>\n<h2>不看拼音，再读一遍！</h2>\n{dialog(False, True)}\n<div class="qrow">\n{qrow}\n</div>',
        f'5 分钟。这一页没有拼音，这是她最需要练的。读不出来的字先等 3 秒，再提示拼音的第一个声母。读完点击显示问题。答案：{ans}')))
    # 10-11 recognition game
    rnd = random.Random(L['id'])
    mixed = L['words'][:]
    rnd.shuffle(mixed)
    for i in range(NS):
        chunk = mixed[i*10:(i+1)*10]
        cards = '\n'.join(f'<div class="wcard"><p class="zh">{esc(w)}</p><p class="mean fragment">{esc(py)} · {esc(en)}</p></div>' for w, py, en, ru in chunk)
        sid = f'rec{i+1}'
        S.append((sid, section(sid, '',
            f'<p class="eyebrow">游戏 1 · 闪电认字（{("上下" if NS == 2 else "上中下")[i]}）</p>\n<h2>看汉字，3 秒说出拼音和意思</h2>\n<div class="grid5">\n{cards}\n</div>\n'
            f'<p class="goal">过关：{len(chunk)} 个词都在 3 秒内说对</p>',
            '4 分钟。词的顺序已经打乱。玩法一：你指一个，她 3 秒内读出来，再点击显示答案。'
            '玩法二（听音找字）：你说一个词，她说出它在第几个。答错的词这一关最后再来一次。')))
    # 12 fill：每个生词一道题，每页最多 6 题，词库打乱且不和答案同位置
    fills = {a: q for q, a in L['fill']}
    if all(w in Z for w, *_ in L['words']):
        items = [((Z[w][1] or fills[w]), w) for w, *_ in L['words']]
    else:
        items = list(L['fill'])
    rnd_f = random.Random(L['id'] + '-fill')
    rnd_f.shuffle(items)
    nf = (len(items) + 5) // 6
    split = bool(L.get('fill_split')) and nf > 1
    n_class = max(1, nf // 2)
    HWF = []
    q_, r_ = divmod(len(items), nf)
    cuts = [0]
    for j in range(nf):
        cuts.append(cuts[-1] + q_ + (1 if j < r_ else 0))
    for j in range(nf):
        part = items[cuts[j]:cuts[j+1]]
        answers = [a for _, a in part]
        words_b = answers[:]
        for _ in range(500):
            rnd_f.shuffle(words_b)
            if all(w != a for w, a in zip(words_b, answers)):
                break
        bank = ''.join(f'<p class="chip">{esc(w)}</p>' for w in words_b)
        rows = '\n'.join(f'<div class="row"><p class="n">{k+1}</p><p class="prompt">{esc(p.replace("___", "______"))}</p><p class="ans fragment">{esc(a)}</p></div>'
                         for k, (p, a) in enumerate(part))
        if split and j >= n_class:
            h = j - n_class
            sid = f'hwfill{h + 1}'
            HWF.append((sid, section(sid, '',
                f'<p class="eyebrow">作业 · 选词填空（{"一二三四五"[h]}）</p>\n<div class="headrow"><h2>回家做：选词填空</h2><div class="chips">{bank}</div></div>\n<div class="rows tight hwfill">\n{rows}\n</div>',
                '作业页。她回家把答案写在本子上（写整句），下节课开头一起对答案：你点击显示答案，她自己改。')))
            continue
        sid = 'fill' if nf == 1 else f'fill{j+1}'
        tag = '' if nf == 1 else f'（{"一二三四五"[j]}）'
        S.append((sid, section(sid, '',
            f'<p class="eyebrow">游戏 2 · 选词填空{tag}</p>\n<div class="headrow"><h2>选词填空</h2><div class="chips">{bank}</div></div>\n<div class="rows tight">\n{rows}\n</div>',
            '4 分钟。她说出答案后，把整句读一遍，再点击显示答案。整句读出来比只说一个词记得牢。'
            + ('剩下的题在 PPT 最后，留作作业。' if split else '每个生词都有一道题。'))))
    # 13 order
    rows = '\n'.join(f'<div class="row"><p class="n">{k+1}</p><div class="chips">{"".join(f"<p class=\"chip\">{esc(c)}</p>" for c in chips)}</div><p class="ans fragment">{esc(a)}</p></div>'
                     for k, (chips, a) in enumerate(L['order']))
    S.append(('order', section('order', 'alt',
        f'<p class="eyebrow">游戏 3 · 排一排</p>\n<h2>排一排，变成一句话</h2>\n<div class="rows">\n{rows}\n</div>\n<p class="goal">过关：在 Meet 聊天框里打出正确的句子</p>',
        '3 分钟。让她把句子打在 Meet 聊天框里，练汉字输入。打对了再点击显示答案。')))
    # 14 fix
    rows = '\n'.join(f'<div class="row"><p class="tag2">错句</p><p class="prompt">{esc(w)}</p><p class="ans fragment">{esc(r)}</p></div>'
                     for w, r in L['fix'])
    S.append(('fix', section('fix', '',
        f'<p class="eyebrow">游戏 4 · 找错误</p>\n<h2>找错误：哪里不对？</h2>\n<div class="rows">\n{rows}\n</div>',
        f'3 分钟。让她先说错在哪儿、说出正确的句子，再点击显示答案。错在哪里：{L["fix_note"]}')))
    # 15 speak
    frames = '\n'.join(f'<p class="frame">{esc(f)}</p>' for f in L['speak'])
    S.append(('speak', section('speak', 'alt',
        f'<p class="eyebrow">说一说</p>\n<h2>{esc(L["speak_title"])}</h2>\n<div class="frames">\n{frames}\n</div>',
        '4 分钟。让她用这些句子说自己的情况。第一遍不打断，说完只纠正 1–2 个最重要的错误，再让她重说一遍。')))
    # 16 homework
    tags = ['写一写', '读一读', '认一认']
    cards = '\n'.join(f'<div class="hwcard"><p class="tag">{t}</p><p class="body">{esc(b)}</p></div>' for t, b in zip(tags, L['hw']))
    S.append(('homework', section('homework', 'gold',
        f'<p class="eyebrow">作业 · 三选一</p>\n<h2>今天的作业</h2>\n<div class="hw">\n{cards}\n</div>\n' + (f'<p class="lead"><b>必做：</b>PPT 最后 {len(HWF)} 页的选词填空（{sum(r.count(chr(34) + "row" + chr(34)) for _, r in HWF)} 题），写整句，下节课一起对答案。</p>\n' if HWF else '') + f'<p class="lead">{esc(re.sub(r'（[^）]*月[^）]*日[^）]*）', '', L["next"]))}</p>',
        '1 分钟。作业量要小。“认一认”最适合她：每天花 5 分钟看汉字说拼音，两周后认字会明显进步。'
        '下课前回到“复习”和“闪电认字”里答错的词，再问一遍。')))
    S.extend(HWF)
    return S

def write_deck(L):
    root = os.path.join(OUT, L['id'], 'project')
    os.makedirs(os.path.join(root, 'slides'), exist_ok=True)
    S = build(L)
    for sid, html in S:
        open(os.path.join(root, 'slides', sid + '.html'), 'w', encoding='utf-8').write(html)
    open(os.path.join(root, 'deck.css'), 'w', encoding='utf-8').write(BASE_CSS + EXTRA_CSS)
    idx = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-11-15T15:00:00Z"}, "lists": "css",
           "format": {"v": 1, "shared": ["project/deck.css"]},
           "title": f"{L.get('label', '第 ' + str(L['num']) + ' 课')} · {L['title']}", "cover": "cover", "order": [s for s, _ in S],
           "sections": {"s1": {"description": "开场：热身和复习", "start": "cover"},
                        "s2": {"description": f"生词：{len(L['words'])} 个 HSK{3 if L['id'].startswith('H3') else 2} 官方词 + 造词", "start": "new1"},
                        "s3": {"description": "语法：两个句型", "start": "gram1"},
                        "s4": {"description": "课文：拼音版和汉字版", "start": "text1"},
                        "s5": {"description": "练习游戏：认字、填空、排词、改错", "start": "rec1"},
                        "s6": {"description": "说一说和作业", "start": "speak"},
                        **({"s7": {"description": "作业：选词填空（下节课对答案）", "start": "hwfill1"}} if any(sid == 'hwfill1' for sid, _ in S) else {})},
           "faces": {"noto-sans-sc": {"family": "Noto Sans SC", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&display=swap"},
                     "zcool-kuaile": {"family": "ZCOOL KuaiLe", "href": "https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&display=swap"}},
           "designSystems": []}
    open(os.path.join(root, 'deck.json'), 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False))
    return [s for s, _ in S]

if __name__ == '__main__':
    for L in LESSONS:
        print(L['id'], write_deck(L))
