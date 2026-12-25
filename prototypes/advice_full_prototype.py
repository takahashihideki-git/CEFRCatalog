# -*- coding: utf-8 -*-
"""第3周-5第三陣：助言3件の全数シート。
判断(x)：帯の飛び（B1→C2）を「中段外部化・上端再浮上（中抜き型）」と判定し、
外部化型で確定（信頼度低フラグ解消）。全行口頭。
実行すると prototypes/catalog_advice.json を生成する。"""
import json, os

ACT = '助言'
TITLE = '助言（Advising）── 全数シート'
SCOPE = '全数（3件。口頭3）'
TYPE_ = '指示的（directive）── 相手の状況に行動の指針を差し出す。下位系＝協調調整系、梯子型＝外部化型（中抜き型：中段B1+〜C1は意見表明・提案へ外部化、C2で再浮上。判断(x)・第3周-5第三陣で確定）'
ESSENCE = '相手の状況に対して、経験・知識から行動の指針を差し出す。B1の「経験分野内の簡単な助言」の後、帯はC2まで飛ぶ ── 中段の助言実務は意見表明・提案へ外部化され、デリケートな案件の扱いとして上端に再浮上する。'

ROWS = [
(560, '口頭', ["If I were you, I'd take the earlier train.", "You should try the small shop first — it's faster."],
 "自分の経験分野内の簡単な事柄について助言を申し出る。型は You should ... / If I were you, I'd ...。",
 "",
 "should の直截さを恐れて助言自体を控えがちだが、経験分野内の should は世話であって越権ではない ── 強さの調整には maybe/perhaps の緩衝が使われる。",
 "梯子の最初の段。この行為の段は、このあとB1+〜C1には無い ── 理由つきの勧めは「意見・見解の表明」（No.514・462）に、行動の相談は「提案・誘い・計画の相談」（No.467）に記録されている。"),
(456, '口頭', ["Have you thought about how you'll tell your family? That part can be difficult.", "I hear you — and honestly, I'd wait a year. Here's why."],
 "デリケートな問題について気まずさなく助言・議論し、口語的な言及を理解し、意見の相違・批判に外交的に対処する。言うべきことは言い、同時に相手が断れる余地を残す。",
 "",
 "デリケートな案件の助言は「求められてから・仮定形で・相手が断れる余地を残して」── 察しの作法が例外的に役に立つ領域だが、英語ではその察しを言葉にしないと伝わらない。",
 "助言の段がふたたび現れる、その一つ目 ── 助言がまた記述文として立つのは、内容がデリケートになったとき。友人との話し合いの側。"),
(483, '口頭', ["Given the legal side, I'd recommend a step-by-step approach — I can walk you through the risks.", "This issue divides people, so let me lay out both options and their costs."],
 "必要な専門知識があれば、会議で複雑・デリケート・論争的な問題について助言・対処する。",
 "",
 "専門助言は断定でなく選択肢＋推奨＋根拠 ──「先生の言うとおりに」を期待する受け止め方から、判断材料を渡すのが助言だという考え方への切り替え。",
 "456と同じC2で、会議の側（456は友人との話し合いの側）。必要な専門知識があれば、という条件つき。"),
]

ORDER = [560, 456, 483]

DISCUSSION = [
"【帯の飛びの判定（判断(x)）── 中抜き型の外部化型で確定】 B1（560）の後、B1+〜C1にこの行為の記述文はなく、C2（456/483）で再浮上する（560と同じ尺度のB2+にあるNo.552は篩で除外＝R1、産出の側にNo.265）。この中抜きは欠測でなく外部化 ── 中段の助言実務（理由つきの勧め・選択肢の提示）は意見表明の根拠支持帯（514・462）と提案の比較帯（467）が担っており、助言が独立のcan-doとして再び立つのは「デリケートさの管理」という質的に別の課題が加わるC2のみ。従来の外部化型（上段消失：依頼・道案内）と異なる「中段外部化・上端再浮上」の新形態で、これをもって信頼度低フラグを解消する。",
"【場面 ── 経験分野から、友人のデリケート案件と会議の専門案件へ】 560は生活の中の世話（経験分野内という限定が越権を防ぐ）、456は友人間のデリケートな相談、483は会議での専門的助言。456/483は判断(r)で成立したInformal/Formal対で、C2の助言が私的・公的の両面で同時に立つ ── 対の存在自体が「デリケートさの管理」がレジスター横断の課題であることを示す。",
"【往復・応答の点検 ── 助言する側の片側行為】 3件とも助言を与える側で、求める側は問題・事情の説明（593「助言を求め」）に埋め込まれている ── 説明シートとの間で「求める→与える」が行為をまたいで完結する分業。456の「相違・批判への外交的対処」は同意・不同意488と同じ作法の助言文脈版。",
"【全行口頭 ── (o)判定＝書面系列なし】 書面の助言（推薦文・アドバイス記事）はやり取りの帳簿に独立の記述文を持たず、判定＝書面系列なし。",
"【点検総括・語彙裁定】 外部化型（中抜き型）で確定。中抜きの帳簿的意味は「行為の可視性はレベルに対して単調でない」── 行為は一度他の帳簿に潜り、条件が変わると再浮上する。この知見は仮判定行為の型判定一般に効く（帯の飛び＝即・低信頼ではない）。語彙裁定（判断(s)）：フラグなし。質の主軸は社会言語的適切さ ── 行の宣言にあるのは C2 の 456 の1行（原文の diplomatically）で、483 は行の宣言なし、B1 の 560 の宣言は言語運用の全般的範囲（原文の simple matters）。C2 の二段のうち、行の宣言があるのは 456 だけ。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "560": ["simple matters", "within their field of experience"],
    "456": ["without awkwardness"],
    "483": ["complex, delicate or contentious issues", "provided they have the necessary specialised knowledge"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "560": ["言語運用の全般的範囲"],
    "456": ["社会言語的適切さ"],
    "483": [],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "483": "複雑な、デリケートな、あるいは論争のある問題について助言し、対処する",
}


def build(root="."):
    desc = json.load(open(os.path.join(root, "data/descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(root, "data/working_translations_1224.json"), encoding="utf-8"))
    by_no = {r[0]: r for r in ROWS}
    rows = []
    for no in ORDER:
        _, mode, ex, scene, hw, l1, delta = by_no[no]
        d = desc[str(no)]
        rows.append({"mode": mode, "level": d["level"], "no": no, "en": d["en"], "jp": tr[str(no)],
                     "exponents": ex, "場面": scene, "l1": l1, "delta": delta})
    return {ACT: {"title": TITLE, "scope": SCOPE, "type": TYPE_, "essence": ESSENCE,
                  "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED, "rows": rows, "discussion": DISCUSSION}}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
    data = build(root)
    json.dump(data, open(os.path.join(here, 'catalog_advice.json'), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == 3 and len(DISCUSSION) == 5
    print(f"catalog_advice.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}）")
