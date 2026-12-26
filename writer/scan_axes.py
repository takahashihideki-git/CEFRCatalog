"""行ごとに、評価軸24本（質の軸13＋方略の軸11）の、同じ級と隣の級の段を並べる（段階2の読み用）。
使い方（リポジトリのルートで）： python3 scan_axes.py prototypes/catalog_p2_xxx.json
出るのは候補で、宣言ではない。置くのは、段が行と同じ語・同じ句で行の課題を言うとき（尺度の段が名指す）、
原文が質や手立てを言うとき（原文の語）、simple・basic・limited の類（範囲の指定。short・brief は量で入れない）、
行そのものが軸の源の段のとき（同じ段。別の No. が同じ文を持つときは「尺度の段が名指す」）。
"""
import json, re, sys
D = json.load(open('data/descriptors_en_1224.json'))
QA = json.load(open('data/howwell_axes_182to13.json'))['軸']
SA = json.load(open('data/strategy_axes_106to11.json'))['軸']
AX = {name: [str(n) for n in v['nos']] for name, v in list(QA.items()) + list(SA.items())}
LV = ['Pre-A1', 'A1', 'A2', 'A2+', 'B1', 'B1+', 'B2', 'B2+', 'C1', 'C2']
STOP = set('can a an the of to and or in on with for their they what is are about by at as that this it something someone one from be has have using use e g etc who which when most well some not but why than own very more if may'.split())
def stem(w):
    for suf in ('ingly', 'edly', 'ing', 'ed', 'es', 's', 'ly'):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[:-len(suf)]
    return w
toks = lambda t: {stem(w) for w in re.findall(r"[a-z]+", t.lower()) if w not in STOP and len(w) > 2}
b = json.load(open(sys.argv[1])); s = list(b.values())[0]
for r in s['rows']:
    d = D[str(r['no'])]; a = toks(d['en'])
    print(f"\n{r['no']} {d['level']} {d['en']}")
    for ax, nos in AX.items():
        low = min(LV.index(D[m]['level']) for m in nos)
        for m in nos:
            dm = D[m]
            if abs(LV.index(dm['level']) - LV.index(d['level'])) <= 1:
                sh = a & toks(dm['en'])
                if len(sh) >= 2:
                    note = '（軸の下端より下）' if LV.index(d['level']) < low else ''
                    print(f"    {ax}{note} No.{m} {dm['level']} {sorted(sh)}\n        {dm['en'][:200]}")
