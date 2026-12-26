import json,glob,re
D=json.load(open('data/descriptors_en_1224.json'))
QA=json.load(open('data/howwell_axes_182to13.json'))['軸']
SA=json.load(open('data/strategy_axes_106to11.json'))
SAx=SA['軸'] if '軸' in SA else SA
AX={}
for name,v in list(QA.items())+list(SAx.items()):
    if isinstance(v,dict) and ('nos' in v): AX[name]=[str(n) for n in v['nos']]
LV=['Pre-A1','A1','A2','A2+','B1','B1+','B2','B2+','C1','C2']
STOP=set('can a an the of to in on and or with for their they them is are be as that which what it this by from at e g etc such some any other others own not but if when where who how into about up out more most very well enough have has do does'.split())
def toks(s):
    w=re.findall(r"[a-z]+",s.lower().replace('’',"'"))
    out=[]
    for x in w:
        if x in STOP or len(x)<3: continue
        for suf in ('ing','ed','es','s','ly'):
            if x.endswith(suf) and len(x)-len(suf)>=4: x=x[:-len(suf)];break
        out.append(x)
    return out
def ngram_share(a,b):
    A=a.lower().split();B=' '+re.sub(r'\s+',' ',b.lower())+' '
    best=0
    for i in range(len(A)):
        for j in range(i+1,len(A)+1):
            if ' '+' '.join(A[i:j])+' ' in B: best=max(best,j-i)
            else: break
    return best
def load():
    P=[]
    for f in sorted(glob.glob('prototypes/catalog_*.json')):
        b=json.load(open(f));k=list(b)[0];s=b[k]
        if '評価軸' not in s: continue
        for r in s['rows']:
            ax=s['評価軸'][str(r['no'])]
            P.append((k,r,ax))
    return P
if __name__=='__main__':
    P=load(); print(len(P),sum(len(p[2]) for p in P))
    from collections import Counter
    print(Counter(a for p in P for a in p[2]))
    print({k:len(v) for k,v in AX.items()})
