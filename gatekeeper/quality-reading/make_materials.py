"""品質の読み（gatekeeper/quality-reading.md）の材料をスクラッチへ書き出す。
使い方: python3 -I gatekeeper/quality-reading/make_materials.py <出力ディレクトリ> [外の読者に渡す枚の名 ...]
出力: axes.md（評価軸24本と源の段）／sheets.md（評価軸を宣言した枚の原文）／current.md（主軸・理由・行ごとの軸と理由の種類）／jargon_sample.md（指定した枚の四欄）
裁定の本文（ruling_*.md）は引き継ぎ書§2 から手で切り出す（sed -n '/^### (記号)/,/^### /p'）"""
import json, glob, os, sys
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); T=sys.argv[1]; os.makedirs(T, exist_ok=True)
D=json.load(open(R+"/data/descriptors_en_1224.json",encoding="utf-8")); D=D.get("descriptors",D)
W=json.load(open(R+"/data/working_translations_1224.json",encoding="utf-8")); W=W.get("translations",W)
LV=["Pre-A1","A1","A2","A2+","B1","B1+","B2","B2+","C1","C2"]
AX=json.load(open(R+"/data/howwell_axes_182to13.json",encoding="utf-8")); SA=json.load(open(R+"/data/strategy_axes_106to11.json",encoding="utf-8"))
# axes reference
out=["# 評価軸24本（質の軸13本＋方略の軸11本）と、その源の尺度の段","","各軸は CEFR 増補版2020の尺度から立てたもの。段は級順。",""]
for fam,src in (("質の軸",AX),("方略の軸",SA)):
    for a,v in src["軸"].items():
        out.append(f"## {a}（{fam}／尺度：{'・'.join(v['scales'])}）")
        for n in sorted((str(x) for x in v["nos"]),key=lambda n:(LV.index(D[n]["level"]),int(n))):
            out.append(f"- No.{n} {D[n]['level']}: {D[n]['en']}")
        out.append("")
open(T+"/axes.md","w",encoding="utf-8").write("\n".join(out))
# sheets
sheets=[]; cur=[]
for f in sorted(glob.glob(R+"/prototypes/catalog_*.json")):
    for act,b in json.load(open(f,encoding="utf-8")).items():
        if not isinstance(b,dict) or "評価軸" not in b: continue
        sheets.append((act,b))
o=["# 23枚の帳簿（行為ごとの記述文の集まり）","","各枚は、一つのコミュニケーション行為に属する CEFR の記述文を級順に並べたもの。",""]
for act,b in sheets:
    o.append(f"## {act}（{len(b['rows'])}行）")
    for r in sorted(b["rows"],key=lambda r:(LV.index(r["level"]),r["no"])):
        o.append(f"- No.{r['no']} {r['level']} {r['mode']}: {r['en']}")
    o.append("")
open(T+"/sheets.md","w",encoding="utf-8").write("\n".join(o))
# current main axes + reasons + row declarations
M=AX["シート主軸"]["宣言"]; G=json.load(open(R+"/data/eval_axis_grounds.json",encoding="utf-8"))["rows"]
c=["# いまの裁定：シート主軸とその理由、行ごとの評価軸と理由の種類（判断(ds)補）",""]
for act,b in sheets:
    m=M[act]; c.append(f"## {act}"); c.append(f"- 主軸：{'・'.join(m['主軸'])}")
    for a,t in m.get("理由",{}).items(): c.append(f"  - 理由（{a}）：{t}")
    if m.get("交代"): c.append(f"- 交代：{m['交代']}")
    if m.get("note"): c.append(f"- note：{m['note']}")
    for r in sorted(b["rows"],key=lambda r:(LV.index(r["level"]),r["no"])):
        n=str(r["no"]); gs=G[n]
        decl="未適用：「"+b.get("評価軸の未適用",{}).get(n,"")+"」" if not gs else "／".join(f"{g['軸']}〔{g['種類']}：{g['手がかり']}〕" for g in gs)
        c.append(f"  - No.{n} {r['level']}: {decl}")
    c.append("")
open(T+"/current.md","w",encoding="utf-8").write("\n".join(c))
# jargon sample: 3 swept sheets' four fields
pick=set(sys.argv[2:])
j=["# 帳簿の行の散文（3枚）","","各行は、CEFR の記述文（原文・訳）に、場面・組み立て・日本語話者の落とし穴（l1）・前の段からの変化（delta）を書き添えたもの。",""]
for act,b in sheets:
    if act not in pick: continue
    j.append(f"## {act}")
    for r in sorted(b["rows"],key=lambda r:(LV.index(r["level"]),r["no"])):
        j.append(f"### No.{r['no']} {r['level']} {r['mode']}")
        j.append(f"- 原文：{r['en']}"); j.append(f"- 訳：{r['jp']}")
        for k in ("場面","組み立て","l1","delta"):
            if r.get(k): j.append(f"- {k}：{r[k]}")
    j.append("")
open(T+"/jargon_sample.md","w",encoding="utf-8").write("\n".join(j))
print(len(sheets))
