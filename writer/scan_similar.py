"""行ごとに、原典1,224件の全部から、語の重なる段を探す（素材票§5-B の突き合わせ用）。
使い方（リポジトリのルートで）： python3 scan_similar.py prototypes/catalog_p2_xxx.json
- 語は語幹で当てる（depart / departing を同じ語と数える）。語尾の違いを別の語と数えると落ちる。
- 同じ尺度の段は除く（枚の中の重なりは別に読む）。
- 出た段は、級を原典で引いて読む。「一つ上」「一つ下」と書く前に、両端の級を並べる。
"""
import json, re, sys, glob
D = json.load(open('data/descriptors_en_1224.json'))
sheet = {}
for f in glob.glob('prototypes/catalog_*.json'):
    b = json.load(open(f)); k = list(b)[0]
    for r in b[k]['rows']:
        sheet[str(r['no'])] = re.sub(r'（第\d柱：.*?）$', '', k)
STOP = set('can a an the of to and or in on with for their they what is are about by at as that this it something someone one from be has have using use e g etc who which when most well some not but why than own very more if may them these those its'.split())
def stem(w):
    for suf in ('ingly', 'edly', 'ing', 'ed', 'es', 's', 'ly'):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[:-len(suf)]
    return w
def toks(t):
    return [stem(w) for w in re.findall(r"[a-z]+", t.lower()) if w not in STOP and len(w) > 2]
def grams(t):
    w = toks(t); return set(zip(w, w[1:])) | set(zip(w, w[1:], w[2:]))
b = json.load(open(sys.argv[1])); s = list(b.values())[0]
scale = D[str(s['rows'][0]['no'])]['scale']
COMMON = set(sys.argv[2:])          # その枚でどの行にも出る語（presentation など）を、語幹で渡すと除ける
for r in s['rows']:
    n = str(r['no']); a = set(toks(r['en'])) - COMMON; g = grams(r['en']); res = []
    for m, d in D.items():
        if m == n or d['scale'] == scale: continue
        shared_words = a & (set(toks(d['en'])) - COMMON)
        shared_grams = g & grams(d['en'])
        if len(shared_grams) >= 2 or len(shared_words) >= 3:
            res.append((len(shared_grams), len(shared_words), m, sorted(shared_words)))
    print(f"\n{n} {r['level']} {r['en']}")
    for c1, c2, m, w in sorted(res, reverse=True)[:8]:
        print(f"    並び{c1} 語{c2} No.{m} {D[m]['level']} {D[m]['scale'][:28]} ／ {sheet.get(m, '（帳簿に行なし）')} {w}\n        {D[m]['en'][:200]}")
