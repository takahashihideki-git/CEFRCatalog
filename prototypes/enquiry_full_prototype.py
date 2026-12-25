# -*- coding: utf-8 -*-
"""第3周-5第三陣：問い合わせ3件の全数シート（管理梯子型）。
実行すると prototypes/catalog_enquiry.json を生成する。"""
import json, os

ACT = '問い合わせ'
TITLE = '問い合わせ（Enquiries）── 全数シート'
SCOPE = '全数（3件。口頭1＋書面2）'
TYPE_ = '指示的（directive）── 持っていない情報・条件を、持っている相手に照会する。下位系＝依頼系、梯子型＝管理梯子型（管理課題＝要求の精密化、A2〜B2。第3周-5第三陣で確定）'
ESSENCE = '持っていない情報・条件を、持っている相手に照会する。梯子は要求の精密化 ── 在庫の有無の二値質問から、広告への開いた照会、複雑なサービスへの要件提示へ。'

ROWS = [
(706, '書面', ["Do you have this in blue?", "Is this size available?"],
 "商品・機能の有無について基本的な質問をする。型は Do you have ...? / Is ... available?。",
 "",
 "「〜はありますか」の直訳 Is there ...? でなく、在庫照会は Do you have ...? が標準 ── there is の文と have の文の使い分けの最初の実務。",
 "梯子の最初の段。問い合わせの最小の形 ── あるかないかで答えが返る質問。"),
(637, '書面', ["I am writing about the apartment in your advertisement. Could you tell me more about the heating and the monthly costs?", "Is the bike in the photo still for sale?"],
 "広告に文書で返信し、関心のある品目についてさらに情報を求める。型は I am writing about ...（何の広告か）＋ Could you tell me more about ...（知りたい点）。",
 "",
 "冒頭で何の広告かを明示するのが型 ── 相手は多数の広告を出していて、用件の特定が返事の速さを決める。",
 "あるかないかの質問（No.706）から、知りたい点の説明を求める照会へ。広告への返信という形で、書面の照会がこの行為に現れる ── 情報を求める基本の手紙そのものは、同じ尺度のB1で「事実情報の授受」（No.640）に現れている。"),
(528, '口頭', ["We need a two-year rental starting in April. What are the rules if we end it early?", "Does the rent include repairs?"],
 "賃貸契約など、より複雑なサービスについて要件を述べ、詳細な質問をする。",
 "",
 "要件を先に述べる（We need ...）ことで質問が絞れる ── 質問だけを重ねる照会は往復が嵩み、相手の提案も的を外す。",
 "情報を求めるだけでなく、自分の要件を出して、それに合うかを確かめる ── 条件を交渉する段（「取引（購入・注文）」No.695）の一歩手前。"),
]

ORDER = [706, 637, 528]

DISCUSSION = [
"【管理課題の梯子 ── 要求の精密化】 有無の二値（706）→開いた照会（637）→要件の照合（528）。3件と薄いが、求めるものの精密さが単調に上がる軸は明瞭で、管理梯子型で確定（仮判定どおり）。",
"【場面 ── 商取引の周縁】 在庫・広告・契約と、いずれも取引の手前の情報収集局面。取引（537「必要な情報をすべて得る」）との分業は、537が対面窓口での完遂、本行為が照会という行為型そのものを受け持つ点にある。",
"【往復・応答の点検 ── 片側往復】 問い合わせる側のみが学習者の役割で、受け手はサービス提供者役割（苦情・取引下段と同じ片側往復）。取引と異なり最上段の役割反転はない ── 照会への応対は取引691（サービス役）の帳簿に吸収される。",
"【口頭1・書面2 ── (o)判定＝非成立（B2未達型）】 Correspondence系列は637（B1+）止まりでB2帯に届かず、判定＝非成立（B2未達型）。口頭の上端528は取引・交渉の語彙圏に接する。",
"【点検総括・語彙裁定】 3件全てが依頼系の「情報の依頼」特化形で、依頼シート（物・行為の依頼）との分業が下位系内で立つ。語彙裁定（判断(s)）：available（706・A2行）＝記述文由来（availability of a product or feature）として保持。heating・advertisement（637行）は収録内で通過。質の主軸は叙述の正確さ ── 梯子は求めるものの精密さで上がる。行の宣言にあるのは 528 の1行（原文の detailed questions）。706 の宣言は言語運用の全般的範囲（原文の basic questions）、637 は行の宣言なし。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "706": ["basic"],
    "637": [],
    "528": ["more complex services"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "706": ["言語運用の全般的範囲"],
    "637": [],
    "528": ["叙述の正確さ"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "637": "広告に書面で返事をし、関心のある品目についてさらに情報を求める",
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
    json.dump(data, open(os.path.join(here, 'catalog_enquiry.json'), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == 3 and len(DISCUSSION) == 5
    print(f"catalog_enquiry.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}＋書面{sum(1 for r in rows if r['mode']=='書面')}）")
