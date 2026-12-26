import json,re,glob
D=json.load(open('data/descriptors_en_1224.json'))
LV=["Pre-A1","A1","A2","A2+","B1","B1+","B2","B2+","C1","C2"]
short=lambda k: re.sub(r'（第\d柱：.*?）$','',k)
def load(fn,scale):
    b=json.load(open(fn)); K=list(b)[0]; s=b[K]
    TH=json.load(open('data/p2_threads.json'))['scales'][scale]
    thread={n:k for k,v in TH['主タグ'].items() for n in v}
    sheet={}; prose={}
    for f in glob.glob('prototypes/catalog_*.json'):
        bb=json.load(open(f)); k=list(bb)[0]
        for r in bb[k]['rows']:
            sheet[str(r['no'])]=k
            prose[str(r['no'])]={kk:v for kk,v in r.items() if kk in('delta','l1','場面','組み立て','出会うもの','分かること','受けるもの','渡すもの')}
    return K,s,TH,thread,sheet,prose
def outside(s,S,extra=None):
    where={}
    def scan(txt,label):
        for m in re.finditer(r'(?<![0-9])(?<![0-9]\.)(\d{3,4})(?![0-9]|\.\d|%|円|年)',txt):
            n=m.group(1)
            if n in D and n not in S and int(n)>=200: where.setdefault(n,[]).append(label) if label not in where.get(n,[]) else None
    for r in s['rows']:
        for f in ('場面','組み立て','l1','delta'): scan(r[f],f"{r['no']} の `{f}`")
    for i,d in enumerate(s['discussion']): scan(d,'DISCUSSION'+'①②③④⑤'[i])
    for x in ('type','essence','scope','title'): scan(s[x],f'`{x}`')
    nbook=len(where)
    for n,l in (extra or {}).items(): where.setdefault(n,[]).append(l)
    return where,nbook
def incoming(S,sheet,prose):
    inc=[]
    for n,p in prose.items():
        if n in S: continue
        for f,v in p.items():
            for x in S:
                m=re.search(r'(?<![0-9])(?<![0-9]\.)'+x+r'(?![0-9])',str(v))
                if m:
                    i=m.start(); inc.append((short(sheet[n]),n,f,x,str(v)[max(0,i-60):i+50]))
    return sorted(set(inc))
