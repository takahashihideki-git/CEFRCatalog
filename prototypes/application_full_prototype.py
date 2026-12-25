# -*- coding: utf-8 -*-
"""第3周-5第三陣：応募・出願1件の全数シート（外部化型＝書面フォーマル一段の行為化）。
実行すると prototypes/catalog_application.json を生成する。"""

ACT = '応募・出願'
OUT = 'catalog_application.json'
TITLE = '応募・出願（Applying in writing）── 全数シート'
SCOPE = '全数（1件。書面1）'
TYPE_ = '指示的（directive）── 地位・機会を求めて制度に自分を差し出す。下位系＝依頼系、梯子型＝外部化型（外部化先＝面接と、書面の制度化段（苦情・クレーム No.628。同じ型の段に事実情報の授受 No.633・感謝・詫び・祝意 No.632）。第3周-5第三陣で確定）'
ESSENCE = '求人・入学などの機会を求めて、制度の型に従い自分を差し出す。帳簿は基本の応募書簡1件 ── 判断(o)が捉えた「書面フォーマルの制度化」が、独立の行為として立った姿。'

ROWS = [
(641, '書面', ["Dear Sir or Madam, I am writing to apply for the part-time job on your website. I have two years of experience in a cafe. I am available at weekends. Yours faithfully, Ken Sato", "Please find my CV attached."],
 "限られた裏づけ情報を添えて、基本的な応募の手紙を書く。型は頭語・用件の宣言（I am writing to apply for ...）・裏づけ・結語。",
 "",
 "Dear Sir or Madam ↔ Yours faithfully の対応など、内容より先に手紙の型が評価される ── 型の誤りは内容以前に応募者の信頼を損なう。",
 "この行為の段はこの一行 ── 公式の手紙の型に従うこと自体が、行為の中身になっている。応募の手紙は、同じ尺度のB2+で、照会・依頼・苦情の手紙と並ぶ公式の通信文として「苦情・クレーム」（No.628）に現れる。志望動機を広げて述べるのは「面接での質問と応答」（No.589）。"),
]

ORDER = [641]

DISCUSSION = [
"【外部化型 ── 一段で完成する制度行為】 帳簿はB1の1件のみ。応募の深化（志望動機の展開・条件交渉）は面接シート（口頭）と書面の制度化段（苦情628が応募の手紙を名指し。同じ型の段に授受633・感謝詫び632）へ外部化され、行為としての応募は「型の履行」で完成する。",
"【(o)との関係 ── 制度化段の行為化】 判断(o)の制度化段（632/633/628）は諸行為の書面上端にB2で現れるが、応募はB1で立つ ── 制度化段が「運用の成熟」（how well軸）であるのに対し、応募は制度型の再生産そのものが行為核であり、型を写せば行為が成立するため一段早い。(o)現象と行為の関係を測る基準点として全数シート群に置く。",
"【往復・応答の点検 ── 片側行為】 応募する側のみで、受け側（審査・返答）は取引691（サービス役）の領分。",
"【書面1行 ── (o)判定＝非成立（B2未達型）】 Correspondence系列はB1の本行のみでB2帯に届かず、形式上は非成立（B2未達型）。ただし②のとおり、本行為は(o)現象そのものの行為化であり、「B2未達」は制度化の不在でなく早期完成を意味する ── 判定区分の但し書きとして記録。",
"【点検総括・語彙裁定】 外部化型で確定（仮判定どおり）。横串は社会言語（書簡の制度的丁寧さ）。語彙裁定（判断(s)）：madam（641・B1行）＝応募書簡の制度定型（Dear Sir or Madam）の構成語として保持 ── 苦情638と同裁定。CV は収録内で通過。質の主軸は社会言語的適切さ ── 公式の手紙の丁寧さの慣習（頭語と結語の対応）に従うことが、この段の中身。行の宣言の先頭は話題の展開（応募の手紙という文章の種類の、決まった構成）で、次に言語運用の全般的範囲（原文の basic・limited）、社会言語的適切さは三番目。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "641": ["basic", "with limited supporting details"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "641": ["話題の展開", "言語運用の全般的範囲", "社会言語的適切さ"],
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
