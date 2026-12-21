import csv, re, sys
sys.path.insert(0,'/home/claude/gen')
from content import LESSONS
R='/home/claude/hsk30repo/corpus/syllabus2025/'
C={r['character']:int(r['level']) for r in csv.DictReader(open(R+'syllabus2025_chars.tsv'),delimiter='\t')}
WV={}
for r in csv.DictReader(open(R+'syllabus2025_words.tsv'),delimiter='\t'):
    WV[r['word']]=min(WV.get(r['word'],99),int(r['level']))
NAMES=['北京','李丽','阿依达','小明','丽娜','王','李','阿拉木图','哈萨克斯坦','哈萨克','李丽','王大明']
MAXLEN=max(map(len,WV))
def strings(L):
    out=[]
    def add(x):
        if isinstance(x,str): out.append(x)
        elif isinstance(x,(list,tuple)):
            for y in x: add(y)
        elif isinstance(x,dict):
            for k,v in x.items():
                if k not in ('words','write','id','date','en','ru'): add(v)
    for k in ('warm','gram','text','q','fill','fill_bank','order','fix','speak','text_title','title'):
        add(L[k])
    return out
def seg(s):
    s=re.sub(r'[{}]','',s); res=[]; i=0
    for n in sorted(NAMES,key=len,reverse=True): s=s.replace(n,'＊')
    while i<len(s):
        if not re.match(r'[一-鿿]',s[i]): i+=1; continue
        for l in range(min(MAXLEN,len(s)-i),0,-1):
            w=s[i:i+l]
            if l==1 or w in WV: res.append(w); i+=l; break
    return res
lim=int(sys.argv[1]) if len(sys.argv)>1 else 2
for L in LESSONS:
    bad=set(); hiw=set()
    for s in strings(L):
        t=s
        for n in NAMES: t=t.replace(n,'')
        for ch in re.findall(r'[一-鿿]',t):
            if C.get(ch,99)>lim: bad.add(ch)
        for w in seg(s):
            if WV.get(w,99)>lim: hiw.add(f"{w}:{WV.get(w,'?')}")
    print(L['id'],'chars>',lim,sorted(bad),'| words>',lim,sorted(hiw))
