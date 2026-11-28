"""模拟考试 1 的上课幻灯片：python3 -I gen/gen_mock_deck.py /home/claude/lessons"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import gen
from gen import esc, section, dict_slide, BASE_CSS, EXTRA_CSS
from content import DICT
from mock1 import MOCK

OUT = sys.argv[1]
URL = 'chong3x.github.io/chinese-course/hsk2/mock-1.html'

CSS = """
.agenda { display: flex; flex-direction: column; gap: 16px; }
.agenda .it { display: flex; align-items: center; gap: 28px; background: #FDFCF8; border-radius: 20px; padding: 16px 32px; }
.agenda .t { font-family: 'ZCOOL KuaiLe', 'Noto Sans SC', sans-serif; font-size: 40px; color: #17698F; width: 150px; margin: 0; }
.agenda .w { font-size: 40px; font-weight: 700; margin: 0; flex: 1; }
.agenda .d { font-size: 28px; color: #3D4F63; margin: 0; }
table.fmt { width: 100%; border-collapse: separate; border-spacing: 0; font-size: 28px; background: #FDFCF8; border-radius: 20px; overflow: hidden; }
table.fmt th, table.fmt td { padding: 7px 22px; border-bottom: 2px solid #D9E2E8; text-align: left; }
table.fmt th { background: #14304A; color: #F7F5EE; font-size: 28px; }
table.fmt td.sec { font-weight: 700; color: #17698F; }
table.fmt td.num { text-align: center; font-weight: 700; }
table.fmt tr.tot td { background: #F2C14E; font-weight: 700; }
.url { font-size: 40px; font-weight: 700; background: #FDFCF8; border: 4px dashed #17698F; border-radius: 20px; padding: 18px 30px; margin: 0; color: #17698F; }
.rules { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.rules p { font-size: 32px; line-height: 1.4; margin: 0; background: #FDFCF8; border-radius: 18px; padding: 16px 24px; }
.tips { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.tipc { background: #FDFCF8; border-radius: 22px; padding: 22px 28px; display: flex; flex-direction: column; gap: 8px; }
.tipc .h { font-size: 30px; font-weight: 700; color: #F7F5EE; background: #17698F; border-radius: 10px; padding: 4px 16px; margin: 0; align-self: flex-start; }
.tipc .b { font-size: 30px; line-height: 1.45; margin: 0; }
"""

def script_notes():
    out = []
    n = 1
    for P in MOCK['parts']:
        if P['sec'] != 'listen':
            n += len(P['items']); continue
        for it in P['items']:
            out.append(f"{n}. " + ' '.join(('问：' if w == 'Q' else ('男：' if w == 'M' else '女：')) + t for w, t in it['audio']))
            n += 1
    return '　'.join(out)

def build():
    S = []
    S.append(('cover', section('cover', 'dark',
        '<p class="eyebrow">模拟考试 1 · 11 月 30 日（周一）</p>\n<h1>HSK 2 模拟考试</h1>\n'
        '<p class="lead">复习第 1–4 课 · 新版 HSK 二级题型</p>\n<p class="hello">今天看看你学得怎么样！</p>',
        '开场 1 分钟。告诉她今天不学新课：先默写，然后做一套模拟考，最后一起看错题。'
        '轻松一点说：这不是真的考试，是看看哪里还要多练。')))
    items = [('默写', '听写 10 个词', '6 分钟'), ('看一看', '新版 HSK 二级考什么', '3 分钟'),
             ('考试', '模拟考 42 题', '35 分钟'), ('讲评', '一起看错题', '12 分钟'), ('作业', '下节课：我的学校', '2 分钟')]
    rows = '\n'.join(f'<div class="it"><p class="t">{i+1}</p><p class="w">{esc(a)} · {esc(b)}</p><p class="d">{esc(c)}</p></div>' for i, (a, b, c) in enumerate(items))
    S.append(('plan', section('plan', 'alt',
        f'<p class="eyebrow">今天的安排</p>\n<h2>今天做什么？</h2>\n<div class="agenda">\n{rows}\n</div>',
        '30 秒。时间只是参考：考试如果做得慢，讲评可以少一点，下节课开头再讲。')))
    S.append(dict_slide('M1', DICT['M1']))
    fmt = [('听力', '一', '听句子，选图片', '5', '5'), ('', '二', '听对话，选图片', '10', '5'), ('', '三', '听对话，选答案', '10', '5'),
           ('阅读', '一', '读句子，选图片', '5', '5'), ('', '二', '选词填空', '5', '5'), ('', '三', '问句和回答配对', '10', '5'), ('', '四', '读短文，选答案', '5', '3'),
           ('书写', '一', '选部件，组成汉字', '5', '4'), ('', '二', '看拼音，写汉字', '5', '5')]
    trs = '\n'.join(f'<tr><td class="sec">{a}</td><td>{b}</td><td>{esc(c)}</td><td class="num">{d}</td><td class="num">{e}</td></tr>' for a, b, c, d, e in fmt)
    S.append(('format', section('format', '',
        '<p class="eyebrow">新版 HSK 二级（2026 年起）</p>\n<h2>HSK 二级考什么？</h2>\n'
        f'<table class="fmt"><tr><th>部分</th><th></th><th>题型</th><th>真考</th><th>今天</th></tr>\n{trs}\n'
        '<tr class="tot"><td>一共</td><td></td><td>真考约 60 分钟 · 今天约 35 分钟</td><td class="num">60</td><td class="num">42</td></tr></table>',
        '3 分钟。按汉考国际 2025 年 12 月发布的《新版 HSK（1–6 级）考试结构与样题示例》：二级听力 25 题、阅读 25 题、书写 10 题，约 60 分钟。'
        '和旧版不一样：新版二级开始有书写（选部件、看拼音写汉字），所以我们每节课都要默写。今天是半套卷，题型和真考一样。'
        '试卷上还有拼音，但三级开始就没有了，所以现在就要练认字。')))
    rules = ['① 打开网址，选“中文”或你喜欢的语言', '② 戴耳机：听力每题读两遍，最多播放 2 次', '③ 不查词典，不问老师，摄像头开着',
             '④ 不会的题也选一个，最后点“交卷”', '⑤ 书写题在方框里用鼠标或手指写', '⑥ 交卷后点“复制报告”，发到 Meet 聊天框']
    S.append(('rules', section('rules', 'alt',
        f'<p class="eyebrow">开始考试</p>\n<h2>打开这个网址，开始吧！</h2>\n<p class="url">{URL}</p>\n'
        '<div class="rules">\n' + '\n'.join(f'<p>{esc(r)}</p>' for r in rules) + '\n</div>',
        f'35 分钟。把网址贴到 Meet 聊天框里（https://{URL}），让她在自己的电脑上打开。你停止共享屏幕，看着她的摄像头。'
        '如果她的电脑没有中文语音（点播放没有声音），就请她告诉你题号，你来读下面的听力原文，每题读两遍，题和题之间停 10 秒。'
        f'听力原文：{script_notes()}')))
    fixes = [('我家很近离学校。', '我家离学校很近。'), ('公交车快要来。', '公交车快要来了。'), ('我不去过中国。', '我没去过中国。'),
             ('她跑很快。', '她跑得很快。'), ('他穿着了一件白色的衣服。', '他穿着一件白色的衣服。'), ('咖啡比奶茶很贵。', '咖啡比奶茶贵。')]
    rows = '\n'.join(f'<div class="row"><p class="tag2">错句</p><p class="prompt">{esc(w)}</p><p class="ans fragment">{esc(r)}</p></div>' for w, r in fixes)
    S.append(('review1', section('review1', '',
        f'<p class="eyebrow">讲评 1 · 四课的语法</p>\n<h2>这些句子哪里不对？</h2>\n<div class="rows tight">\n{rows}\n</div>',
        '6 分钟。先看她的报告：错题多的部分先讲。这一页是第 1–4 课最重要的 6 个语法点：离、快要……了、没……过、得、着、比。'
        '让她先说哪里不对，再点击显示正确的句子。她在考试里错了哪个语法，就让她用这个语法再说两句。')))
    tips = [('听力', '先看选项和图片，再听。听到“男的”“女的”要特别注意。'), ('阅读 二', '先看空的前面和后面：“离”在两个地方中间，“得”在动词后面。'),
            ('阅读 三', '先找最容易的配对，剩下的就简单了。'), ('书写', '每天写 5 个字，写的时候说出拼音。部件也要认：氵 亻 口 女 讠……')]
    cards = '\n'.join(f'<div class="tipc"><p class="h">{esc(h)}</p><p class="b">{esc(b)}</p></div>' for h, b in tips)
    S.append(('review2', section('review2', 'alt',
        f'<p class="eyebrow">讲评 2 · 考试小方法</p>\n<h2>下次怎么考得更好？</h2>\n<div class="tips">\n{cards}\n</div>',
        '4 分钟。和她一起打开网站上的“看答案和讲解”，一题一题看错题。听力错题可以再点“再做一次”时重点听。'
        '最后问她：“哪个部分最难？”记下来，下节课热身时再练。')))
    hw = [('再做一次', '在网站上再做一次模拟考，争取 80 分以上。分数发到群里。'),
          ('写错题', '把错题里不认识的词写在词卡上，每个词写 3 次，说出拼音。'),
          ('预习', '打开网站第 5 课“我的学校”，先听一听 20 个新词。')]
    cards = '\n'.join(f'<div class="hwcard"><p class="tag">{esc(t)}</p><p class="body">{esc(b)}</p></div>' for t, b in hw)
    S.append(('homework', section('homework', 'gold',
        f'<p class="eyebrow">作业</p>\n<h2>这周的作业</h2>\n<div class="hw">\n{cards}\n</div>\n<p class="lead">下节课：第 5 课 我的学校（12 月 2 日 周三）</p>',
        '1 分钟。表扬她做得好的部分。模拟考的分数会保存在她的设备上，网站上“HSK 2”页也能看到。')))
    return S

def write():
    root = os.path.join(OUT, 'M1', 'project')
    os.makedirs(os.path.join(root, 'slides'), exist_ok=True)
    S = build()
    for sid, html in S:
        open(os.path.join(root, 'slides', sid + '.html'), 'w', encoding='utf-8').write(html)
    open(os.path.join(root, 'deck.css'), 'w', encoding='utf-8').write(BASE_CSS + EXTRA_CSS + CSS)
    idx = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-11-28T08:00:00Z"}, "lists": "css",
           "format": {"v": 1, "shared": ["project/deck.css"]},
           "title": "模拟考试 1 · HSK 2 第 1–4 课", "cover": "cover", "order": [s for s, _ in S],
           "sections": {"s1": {"description": "开场和默写", "start": "cover"},
                        "s2": {"description": "考试说明和模拟考", "start": "format"},
                        "s3": {"description": "讲评和作业", "start": "review1"}},
           "faces": {"noto-sans-sc": {"family": "Noto Sans SC", "href": "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&display=swap"},
                     "zcool-kuaile": {"family": "ZCOOL KuaiLe", "href": "https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&display=swap"}},
           "designSystems": []}
    open(os.path.join(root, 'deck.json'), 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False))
    print([s for s, _ in S])

write()
