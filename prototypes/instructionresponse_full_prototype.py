# -*- coding: utf-8 -*-
"""第3周-5第三陣：指示への応答1件の全数シート（外部化型＝(n)軸「受け側」の行為化）。
実行すると prototypes/catalog_instructionresponse.json を生成する。"""

ACT = '指示への応答'
OUT = 'catalog_instructionresponse.json'
TITLE = '指示への応答（Responding to instructions）── 全数シート'
SCOPE = '全数（1件。書面1）'
TYPE_ = '指示的（directive）── 受け側の行為化（応諾＝commissive寄りの応答）。指示を受け、応じ、確かめる。下位系＝協調調整系、梯子型＝外部化型（外部化先＝明確化・提案・取引のオンライン協働梯子。第3周-5第三陣で確定）'
ESSENCE = '与えられた指示に応じ、受領を伝え、次の一手を確かめる。帳簿はオンライン協働の1件 ── 往復・応答軸（判断(n)）の「受け側」が行為として独立した最小形。'

ROWS = [
(707, '書面', ["OK, I will do the first part.", "Done! What should I do next?"],
 "協力的な相手の助けを得て、簡単な指示に応じ、簡単な質問をして、オンラインで共有課題を達成する。応じ方は、受けたと伝え（OK / Done）、次にすることを尋ねる形。",
 "",
 "指示を黙って実行すると、相手には「受けたのか不明」── その場で返す OK / Got it が、受けたことを相手に知らせる。話すときの相槌（「会話の開始・維持」）に当たる、書くやりとりの合図。",
 "この行為の段はこの一行 ── 指示を受ける側の言葉の、最小の形。同じ尺度のすぐ上の段（No.704・702・699）は、指示に応じることを、確かめながら応じる段として「明確化・繰り返しの要求」に数えている。指示を与える側の言葉は「道案内の依頼と提供」（No.517）・「依頼・要求」・「取引（購入・注文）」にある。"),
]

ORDER = [707]

DISCUSSION = [
"【外部化型 ── 上段はオンライン協働梯子へ】 帳簿はA2の1件のみ。同じGoal-oriented onlineスケールの上段（700取引・697提案・699/702明確化）は3行為に分属しており、指示への応答の深化は「明確化を求めつつ応じる」「提案で返す」として他行為の梯子に吸収される ── スケール一本が行為4つに割れて配架された、篩の分解能を示す配置。",
"【(n)軸の行為化 ── 同意・不同意と同族】 往復・応答軸（判断(n)）の受け側がまるごと行為になったもので、応諾のスタンスを管理する同意・不同意の作業版 ── あちらが立場の応諾、こちらが行動の応諾。",
"【往復・応答の点検 ── 受けの信号が行為核】 受領確認（OK/Done）と次手の質問が核で、確認の省略（伝言）・相槌の欠落（会話維持）と同じ(n)の病理がここでは無言実行として現れる。",
"【書面1行 ── (o)判定＝非成立（Correspondence系列欠如型）】 Correspondence系列を持たず、判定＝非成立（Correspondence系列欠如型）。",
"【点検総括・語彙裁定】 外部化型で確定（仮判定どおり）。支え条件（協力的な相手）つきの起点行為で、脱落後の姿は協働梯子の各行為に引き継がれる。語彙裁定（判断(s)）：フラグなし。質の主軸は言語運用の全般的範囲 ── 受けたと伝え（OK / Done）、次にすることを尋ねる、決まった言い方を持っていることが、この段の中身。二番目は流暢さ（短いやりとりの中で、その場で返す）。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "707": ["simple instructions", "simple questions", "with the help of a supportive interlocutor"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "707": ["言語運用の全般的範囲"],
}


def build(root="."):
    import json, os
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
                  "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "rows": rows, "discussion": DISCUSSION}}

if __name__ == "__main__":
    import json, os
    here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
    data = build(root)
    json.dump(data, open(os.path.join(here, OUT), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == len(ROWS) and len(DISCUSSION) == 5
    print(f"{OUT} 生成OK: {len(rows)}行")
