# -*- coding: utf-8 -*-
"""第3周-5第三陣：経験・出来事の叙述1件の全数シート（外部化型の純粋形＝第2柱への窓口）。
実行すると prototypes/catalog_experience.json を生成する。"""

ACT = '経験・出来事の叙述'
OUT = 'catalog_experience.json'
TITLE = '経験・出来事の叙述（Describing experience in interaction）── 全数シート'
SCOPE = '全数（1件。書面1）'
TYPE_ = '主張的（assertive）── 起きたこと・したことを語る。下位系＝叙述系、梯子型＝外部化型（外部化先＝第2柱・産出-談話構築の語り糸（正準：data/p2_threads.json）。設計判断(i)・(aa)。第3周-5第三陣で確定）'
ESSENCE = '起きたこと・したことを相手に語る。やり取りの帳簿にはオンライン投稿の1件のみが立ち、叙述の本体は第2柱・産出-談話構築の語り糸（口頭10行＋書面9行）にある ── この行為はその窓口。'

ROWS = [
(680, '書面', ["Went hiking with friends today — beautiful weather, great views!", "Tried a new ramen place. Loved the noodles."],
 "日常の事柄・社交活動・気持ちについて、簡単な重要事項を添えた短い記述的なオンライン投稿をする。出来事に、評価か気持ちの一言を添える形。",
 "",
 "SNSの短い投稿では主語を省くのが正しい用法 ── 完全な文で書こうとして、かえって硬くなる。気持ちの表現を絵文字に任せるやり方は「感情の表出」（No.678）と地続き。",
 "この行為の段はこの一行。同じ尺度のすぐ上の段（No.678・676）は、経験や出来事の投稿を「感情の表出」の段として数えている。長い語りの段は、やりとりの外にある ── 書く語りは「創作の文章」、話す語りは「叙述・経験の語り」。"),
]

ORDER = [680]

DISCUSSION = [
"【外部化型の純粋形 ── 帳簿一行の窓口行為】 この行為に採った記述文は680のみで、消失点は起点と同時（A2+）。同じ尺度のB1・B1+の投稿の段（678・676）と手紙の段（639）は経験・出来事の記述を含むが、感情の表出に割り当てている。叙述の梯子（過去の語り・経験の構造化・物語）はまるごと第2柱・産出-談話構築の語り糸（describing experience＋Creative writing、正準：data/p2_threads.json）へ外部化されており、本行為は「やり取りの中で叙述が顔を出す最小の窓」── 設計判断(i)（産出との境界）の帳簿上の証拠。",
"【場面 ── オンライン投稿という半対話】 独話（叙述）でありながら読み手の反応を予定する投稿という場面が、産出とやり取りの境界に立つ ── 680がやり取り側に篩われたのは、投稿が返信・リアクションの連鎖（Online conversationスケール）に埋め込まれているため。",
"【往復・応答の点検 ── 反応は他行為の帳簿へ】 投稿への返信・共感は会話の開始・維持（オンライン相）と感情の表出（678）の帳簿が受け持ち、本行為は発信側のみ ── 窓口行為ゆえの片側性。",
"【書面1行 ── (o)判定＝非成立（Correspondence系列欠如型）】 Correspondence系列で経験を述べる記述文（639・636）は感情の表出に割り当てており、この行為の行としては持たない。判定＝非成立（Correspondence系列欠如型）。",
"【点検総括・語彙裁定】 外部化型で確定（仮判定どおり）。第2柱の範型2枚の完成を受け、窓口の参照は語り糸へ張り替え済み（判断(aa)・CEFRカタログ8）── 680（書面投稿）の近接はCreative writingの語り糸、口頭はその並行対であり、糸がモードに先立つ構造がそのまま参照に写る。語彙裁定（判断(s)）：ramen・noodles（680・A2+行）＝食物対象スロット（(s)-1）として保持（hiking は収録内で通過）。質の主軸は話題の展開 ── 出来事を短く述べて評価か気持ちの一言を添える、という記述の最小の形。行の宣言は言語運用の全般的範囲（原文の simple key details）で、話題の展開は枚の主軸として受ける。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "680": ["short descriptive", "with simple key details"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "680": ["言語運用の全般的範囲"],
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
