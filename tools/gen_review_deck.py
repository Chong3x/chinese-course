"""认字特训 1 的上课幻灯片：python3 -I gen/gen_review_deck.py /home/claude/lessons"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen import esc, section, BASE_CSS, EXTRA_CSS
from review1 import GROUPS, PAIRS, RADICALS, WORDS, R1

OUT = sys.argv[1]
URL = 'chong3x.github.io/chinese-course/hsk2/review-1.html'

CSS = """
/* 认字特训 */
.steps4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; }
.step { background: #FDFCF8; border-radius: 24px; padding: 30px 28px; display: flex; flex-direction: column; gap: 12px; }
.step .k { font-family: 'ZCOOL KuaiLe', 'Noto Sans SC', Arial, sans-serif; font-size: 64px; color: #17698F; margin: 0; }
.step .t { font-size: 36px; font-weight: 700; margin: 0; }
.step .d { font-size: 26px; color: #3D4F63; line-height: 1.45; margin: 0; }
.kcard { background: #FDFCF8; border-radius: 20px; padding: 16px 14px 18px; display: flex; flex-direction: column; align-items: center; gap: 6px; }
.kcard .zh { font-size: 60px; font-weight: 700; margin: 0; line-height: 1.15; }
.kcard .more { margin: 0; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.kcard .py { font-size: 28px; color: #17698F; font-weight: 700; }
.kcard .ex { font-size: 26px; color: #14304A; }
.kcard .hint { font-size: 24px; color: #3D4F63; text-align: center; line-height: 1.3; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; }
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.rcard { background: #FDFCF8; border-radius: 22px; padding: 22px 28px; display: flex; flex-direction: row; align-items: center; gap: 26px; }
.rcard .r { font-size: 84px; font-weight: 700; color: #9A3412; margin: 0; width: 110px; text-align: center; }
.rcard .m { margin: 0; display: flex; flex-direction: column; gap: 6px; }
.rcard .m b { font-size: 32px; }
.rcard .m span { font-size: 40px; letter-spacing: 6px; }
.pcard { background: #FDFCF8; border-radius: 22px; padding: 18px 10px; display: flex; flex-direction: row; justify-content: space-around; align-items: flex-start; }
.pcard .one { margin: 0; display: flex; flex-direction: column; align-items: center; gap: 2px; }
.pcard .one b { font-size: 76px; line-height: 1.1; }
.pcard .one i { font-style: normal; font-size: 28px; color: #17698F; font-weight: 700; }
.pcard .vs { font-size: 30px; color: #9A3412; font-weight: 700; margin: 30px 0 0; }
.fcard { background: #FDFCF8; border-radius: 16px; padding: 10px 6px; display: flex; flex-direction: column; align-items: center; gap: 2px; }
.fcard .zh { font-size: 50px; font-weight: 700; margin: 0; }
.fcard .py { font-size: 26px; color: #17698F; font-weight: 700; margin: 0; }
.grid5.dense { gap: 14px; }
.zcard { background: #FDFCF8; border-radius: 20px; padding: 18px 10px; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.zcard .q { font-size: 56px; font-weight: 700; margin: 0; }
.zcard .q u { text-decoration: none; color: #9AA9B5; }
.zcard .a { font-size: 28px; color: #17698F; font-weight: 700; margin: 0; }
.story { background: #FDFCF8; border-radius: 24px; padding: 28px 44px; display: flex; flex-direction: column; gap: 10px; }
.story p { font-size: 40px; line-height: 1.55; margin: 0; }
.boxes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.box3 { background: #FDFCF8; border: 3px solid #14304A; border-radius: 24px; padding: 26px 28px; display: flex; flex-direction: column; gap: 10px; }
.box3 .t { font-family: 'ZCOOL KuaiLe', 'Noto Sans SC', Arial, sans-serif; font-size: 44px; color: #17698F; margin: 0; }
.box3 .d { font-size: 28px; line-height: 1.45; color: #3D4F63; margin: 0; }
.urlline { font-size: 32px; font-weight: 700; color: #14304A; margin: 0; }
"""

def build():
    S = []
    S.append(('cover', section('cover', 'dark',
        '<p class="eyebrow">认字特训 1 · 第 5–6 课</p>\n<h1>这些字，我们一定能记住！</h1>\n'
        '<p class="lead">40 个常见的词 · 看字、拆字、组词、读句子</p>\n<p class="hello">你会说，也会听，现在让眼睛也认识它们！</p>',
        '开场 1 分钟。这 40 个词是她在第 5、6 课上反复认不出来的。先跟她说清楚：这些词她都会说、都听得懂，'
        '今天只练一件事：看到汉字就能想起来。不要说"你总忘"，说"我们把这些字变成老朋友"。')))
    steps = [('1', '看字', '先看汉字，不看拼音'), ('2', '说拼音', '3 秒内读出来'),
             ('3', '说意思', '用哈萨克语、俄语、英语都行'), ('4', '组个词', '说一个词或一句话')]
    cards = '\n'.join(f'<div class="step"><p class="k">{k}</p><p class="t">{esc(t)}</p><p class="d">{esc(d)}</p></div>' for k, t, d in steps)
    S.append(('method', section('method', 'alt',
        f'<p class="eyebrow">怎么练</p>\n<h2>认字四步</h2>\n<div class="steps4">\n{cards}\n</div>\n'
        '<p class="goal">认不出来？先看偏旁，再听老师的小窍门</p>',
        '1 分钟。后面每一页都按这四步来。她卡住时不要马上告诉答案：先等 3 秒，再提示偏旁或记忆窍门，最后才说拼音。'
        '自己想起来的字比别人告诉的记得牢。')))
    for gi, (name, sub, items) in enumerate(GROUPS, 1):
        grid = 'grid5' if len(items) > 8 or len(items) == 5 else 'grid4'
        cards = '\n'.join(
            f'<div class="kcard"><p class="zh">{esc(w)}</p><p class="more fragment"><span class="py">{esc(py)}</span>'
            f'<span class="ex">{esc(ex)}</span><span class="hint">{esc(h)}</span></p></div>'
            for w, py, en, ru, h, ex in items)
        means = '；'.join(f'{w}：{en} / {ru}' for w, py, en, ru, h, ex in items)
        sid = f'g{gi}'
        S.append((sid, section(sid, '' if gi % 2 else 'alt',
            f'<p class="eyebrow">第 {gi} 组 · {esc(sub)}</p>\n<h2>{esc(name)}</h2>\n<div class="{grid}">\n{cards}\n</div>',
            f'5 分钟。按"认字四步"一个一个来。她说出来以后再点击，看拼音、搭配和记忆窍门，让她用搭配说一句话。'
            f'认对的词在纸上打勾，认错的写在一张小纸条上，下课前再考一次。意思：{means}')))
    cards = '\n'.join(f'<div class="rcard"><p class="r">{esc(r)}</p><p class="m"><b>{esc(m)}</b><span>{esc(ex)}</span></p></div>' for r, m, ex in RADICALS)
    S.append(('radicals', section('radicals', 'alt',
        f'<p class="eyebrow">字的秘密</p>\n<h2>看偏旁，猜意思</h2>\n<div class="grid3">\n{cards}\n</div>\n'
        '<p class="goal">偏旁告诉你：这个字和什么有关系</p>',
        '4 分钟。一个偏旁一个偏旁讲：讠是说话（词、课、记都和说话有关），亻是人，扌是手，宀是房子，辶是走路，门就是门。'
        '然后反过来问她：哪个字有"手"？哪个字和"走路"有关系？让她自己在前面几页里找。')))
    cards = '\n'.join(f'<div class="pcard"><p class="one"><b>{esc(a)}</b><i class="fragment">{esc(pa)}</i></p><p class="vs">vs</p>'
                      f'<p class="one"><b>{esc(b)}</b><i class="fragment">{esc(pb)}</i></p></div>' for a, pa, b, pb in PAIRS)
    S.append(('pairs', section('pairs', '',
        f'<p class="eyebrow">像不像？</p>\n<h2>长得像，但不一样</h2>\n<div class="grid4">\n{cards}\n</div>',
        '4 分钟。她认错很多是因为这些字长得像。每一对让她先说哪里不一样，再读出来，点击看拼音。'
        '重点：住（亻，人住的地方）和 往（彳，往前走）；着 和 看；已 和 己；问（门 + 口）和 间（门 + 日）；玩（王）和 完（宀）读音一样。')))
    rnd = random.Random('R1')
    mixed = WORDS[:]
    rnd.shuffle(mixed)
    for i in range(2):
        chunk = mixed[i*20:(i+1)*20]
        cards = '\n'.join(f'<div class="fcard"><p class="zh">{esc(w)}</p><p class="py fragment">{esc(py)}</p></div>' for w, py, en, ru in chunk)
        sid = f'flash{i+1}'
        S.append((sid, section(sid, '' if i == 0 else 'alt',
            f'<p class="eyebrow">闪电认字（{"上下"[i]}）</p>\n<h2>看汉字，3 秒说出来</h2>\n<div class="grid5 dense">\n{cards}\n</div>',
            '5 分钟。顺序全部打乱了。你随便指一个，她 3 秒内读出来、说出意思。3 秒说不出来就跳过，最后再回来。'
            '也可以反过来玩：你说一个词，她说它在第几行第几个。')))
    combos = [('已', '经', 'yǐjīng'), ('时', '候', 'shíhou'), ('准', '备', 'zhǔnbèi'), ('知', '道', 'zhīdào'), ('记', '得', 'jìde'),
              ('星', '期', 'xīngqī'), ('手', '机', 'shǒujī'), ('电', '影', 'diànyǐng'), ('商', '场', 'shāngchǎng'), ('医', '生', 'yīshēng')]
    cards = '\n'.join(f'<div class="zcard"><p class="q">{esc(a)}<u>＿</u></p><p class="a fragment">{esc(a+b)} {esc(py)}</p></div>' for a, b, py in combos)
    S.append(('combo', section('combo', '',
        f'<p class="eyebrow">组词游戏</p>\n<h2>后面是哪个字？</h2>\n<div class="grid5">\n{cards}\n</div>\n'
        '<p class="goal">说出整个词，再在纸上写出第二个字</p>',
        '4 分钟。她说出整个词以后，让她在纸上写第二个字，举到摄像头前，再点击看答案。写不出来没关系，能认出来就过关。')))
    lines = '\n'.join(f'<p>{esc(re.sub(r"[{}]", "", t))}</p>' for _, t in R1['text'])
    S.append(('story', section('story', 'alt',
        f'<p class="eyebrow">读一读 · 没有拼音</p>\n<h2>我的星期六</h2>\n<div class="story">\n{lines}\n</div>',
        '5 分钟。这篇短文用了今天的 30 多个词，没有拼音。让她自己读，读不出来的字先等 3 秒，再提示偏旁或第一个声母。'
        '读完问：阿依达在哪儿写字？（在房间里）她的汉字写完了吗？（已经写完了）她们在哪儿见？（在商场前面）')))
    boxes = [('盒子 1', '不认识的词。每天看一次。'), ('盒子 2', '认对 1 次的词。两天看一次。'), ('盒子 3', '连着认对 3 次的词。一周看一次。')]
    cards = '\n'.join(f'<div class="box3"><p class="t">{esc(t)}</p><p class="d">{esc(d)}</p></div>' for t, d in boxes)
    S.append(('plan', section('plan', 'gold',
        f'<p class="eyebrow">每天 5 分钟</p>\n<h2>三个盒子记忆法</h2>\n<div class="boxes">\n{cards}\n</div>\n'
        f'<p class="lead">认对了，往右移一个盒子；认错了，回到盒子 1。</p>\n<p class="urlline">练习网站：{URL}</p>',
        '2 分钟。这是"间隔复习"：认得的词慢慢少看，认不得的词多看。可以用小纸片做词卡，一面汉字、一面拼音和意思，放在三个信封里。'
        '网站上的"认字特训 1"练习也是这个原理：每个词连着对 3 次才算掌握，没掌握的词会一直出现。让她每天做完把报告发到群里。')))
    return S

def write():
    root = os.path.join(OUT, 'R1', 'project')
    os.makedirs(os.path.join(root, 'slides'), exist_ok=True)
    S = build()
    for sid, html in S:
        open(os.path.join(root, 'slides', sid + '.html'), 'w', encoding='utf-8').write(html)
    open(os.path.join(root, 'deck.css'), 'w', encoding='utf-8').write(BASE_CSS + EXTRA_CSS + CSS)
    idx = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-11T10:00:00Z"}, "lists": "css",
           "format": {"v": 1, "shared": ["project/deck.css"]},
           "title": "认字特训 1 · 第 5–6 课常忘的 40 个词", "cover": "cover", "order": [s for s, _ in S],
           "sections": {"s1": {"description": "开场和方法", "start": "cover"},
                        "s2": {"description": "五组词：看字、拼音、搭配、记忆窍门", "start": "g1"},
                        "s3": {"description": "偏旁和像不像", "start": "radicals"},
                        "s4": {"description": "游戏：闪电认字、组词、读短文", "start": "flash1"},
                        "s5": {"description": "每天 5 分钟复习法", "start": "plan"}},
           "faces": {"noto-sans-sc": {"family": "Noto Sans SC", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&display=swap"},
                     "zcool-kuaile": {"family": "ZCOOL KuaiLe", "href": "https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&display=swap"}},
           "designSystems": []}
    open(os.path.join(root, 'deck.json'), 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False))
    print([s for s, _ in S])

if __name__ == "__main__":
    write()
