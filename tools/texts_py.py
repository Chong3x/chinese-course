import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_mock
from content import LESSONS
from content_l1 import L1
NAMES = {'阿依达': 'Āyīdá', '小明': 'Xiǎo Míng', '丽娜': 'Lìnà', '阿拉木图': 'Ālāmùtú', '哈萨克斯坦': 'Hāsàkèsītǎn', '哈萨克斯坦人': 'Hāsàkèsītǎn rén'}
FIX = {}
for L in [L1] + LESSONS:
    for w, py, *_ in L['words']:
        if len(w) > 1: gen_mock.WP[w] = py
gen_mock.WP.update(NAMES)
gen_mock.WP.update({'玩儿': 'wánr', '王老师': 'Wáng lǎoshī', '李医生': 'Lǐ yīshēng'})
gen_mock.SINGLE['教'] = 'jiāo'
gen_mock.MAXL = max(map(len, gen_mock.WP))
def toks(s):
    return gen_mock.tokens(re.sub(r'[{}]', '', s))
if __name__ == '__main__':
    for L in [L1] + LESSONS[:7]:
        print('==', L['id'], L['text_title'])
        for spk, t in L['text']:
            print('  ', ' '.join(f'{w}[{p}]' if p else w for w, p in toks(t)))
