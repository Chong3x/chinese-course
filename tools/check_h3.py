import sys, re, io, contextlib
sys.argv=['x','3']
with contextlib.redirect_stdout(io.StringIO()):
    import check_level as CL
from content_h3 import H3, Z3
NAMES=['阿依达','小明','王老师','HSK']
known=set()
for L in H3:
    lw={w[0] for w in L['words']}
    texts=[s for _,s in L['text']]+[x for g in L['gram'] for x in g['ex']+[p for pr in g['prac'] for p in pr]]+L['warm']+[a for qq in L['q'] for a in qq]+[s for s,_ in L['fix']]+[a for _,a in L['fix']]+[a for _,a in L['order']]+L['speak']
    for w in lw: texts += [Z3[w][1].replace('___',w)] + Z3[w][0]
    for t in texts:
        t=re.sub(r'[{}]','',t)
        for n in NAMES: t=t.replace(n,'')
        bad=[x for x in CL.seg(t) if CL.WV.get(x,99)>=3 and x not in lw and x not in known]
        badc=[c for c in re.findall(r'[一-鿿]',t) if CL.C.get(c,99)>3]
        if bad or badc: print(L['id'], t, bad, badc)
    known|=lw
    miss=[w for w in lw if w not in Z3]; print('missing Z3', miss)
