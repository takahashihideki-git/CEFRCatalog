# -*- coding: utf-8 -*-
"""第3周-5第三陣：同意・不同意3件の全数シート。
判断(w)：外部化型（仮）から管理梯子型へ昇格。全行口頭。
実行すると prototypes/catalog_agreement.json を生成する。"""
import json, os

ACT = '同意・不同意'
TITLE = '同意・不同意（Agreeing & disagreeing）── 全数シート'
SCOPE = '全数（3件。口頭3）'
TYPE_ = '指示的（directive）── 相手の発話・依頼への応諾のスタンスを表明し、管理する。下位系＝協調調整系、梯子型＝管理梯子型（管理課題＝応諾の管理、A2+〜C1。判断(w)・第3周-5第三陣で外部化型から昇格）'
ESSENCE = '相手の発話・依頼への応諾のスタンスを表明し、管理する。梯子は応諾の管理 ── 裸の賛否から、留保・条件つきの同意へ、そして外交的な不同意へ。'

ROWS = [
(476, '口頭', ["I agree. / I don't agree.", "Me too. / I don't think so."],
 "他者に賛成・反対する。型は I agree. / I don't agree.。",
 "",
 "緩衝を添えない I don't agree. は日本語感覚では強すぎるが、この段のCEFRはまず「言える」ことを求める ── 緩衝はこの先の段の課題であって、言わない理由にならない。",
 "梯子の最初の段。賛成か反対かを、二つに一つで言う。意見を述べる段（「意見・見解の表明」No.479）と隣り合うが、こちらは自分の考えを述べるのでなく、相手の発言に応える。"),
(428, '口頭', ["I can lend it to you, but I need it back by Friday.", "I'd like to help, but I'm not sure — can I think about it until tomorrow?"],
 "留保やためらいを示し、依頼への同意や許可に条件をつけ、自分の立場への理解を求める。",
 "",
 "「いいですよ」の反射的な即諾から、条件を言語化した同意へ ── 無条件の yes は英語では文字どおり無条件になる。断らずに守る技術がこの段。",
 "賛成か反対か（No.476）のあいだに、留保と条件が入る ── 応じるかどうかだけでなく、どう応じるかを調整するようになる。賛否を丁寧に述べる段は、あいだのB1で「意見・見解の表明」（No.471）に記録されている。この段が扱うのは意見への賛否でなく、依頼や許可への同意（頼む側は「依頼・要求」）。"),
(488, '口頭', ["I see the point of this plan, but I have some concerns about the schedule.", "With respect, I'd take a different view on that point."],
 "会議で批判や反対を外交的に表明する。",
 "",
 "全否定に聞こえない反対の組み立て ── 受け（I see ...）＋限定（on that point）。「意見・見解の表明」で対立を扱うときと同じ作法が、相手に応える側でも求められる。",
 "梯子の最後の段。条件つきの同意（No.428）から、反対そのものを外交的に述べる段へ。C2で反対や批判を外交的に扱う段は、「助言」（No.456）と「意見・見解の表明」（No.484）に記録されている。"),
]

ORDER = [476, 428, 488]

DISCUSSION = [
"【昇格判定（判断(w)）── 管理梯子型へ】 仮判定は外部化型（意見表明への外部化）だったが、判断(r)の488追加で帯がA2+〜C1に立ち、3段の中身が一貫して応諾スタンスの管理の精緻化 ── 裸の賛否（476）→留保・条件（428）→外交的緩衝（488）── である以上、管理課題（応諾の管理）を持つ管理梯子型と判定する。3件は管理梯子型の最小構成。",
"【意見表明との分業 ── 立てる行為と受ける行為】 意見・見解の表明＝自分の立場を立て、維持し、防衛する。同意・不同意＝相手の発話・依頼への応諾を管理する。428が意見でなく依頼・許可への同意を扱うことがこの分業の証拠で、応諾の管理は命題への賛否（討議）と資源の貸し借り（生活）を貫く独立の軸である ── 外部化ではなく隣接。",
"【往復・応答の点検 ── 本行為自体が「受けの行為」】 同意・不同意は常に相手の先行発話への応答であり、(n)軸の「受け側」がまるごと行為化したもの（指示への応答と同族）。488の「受けてから返す」は、受けの信号（I see ...）を不同意の内部に組み込む ── 相槌（会話維持）が対立局面で構造化された姿。",
"【全行口頭 ── (o)判定＝書面系列なし】 書面の同意は取引705（規約への同意）・オンライン協働の帳簿に吸収され、本行為の帳簿は口頭のみ。判定＝書面系列なし。",
"【点検総括・語彙裁定】 昇格により管理梯子型10・外部化型7（帳簿はladder_templates／cross_axesに反映済み）。A2+以前の空白は、下段の賛否が Yes/Me too という応答在庫（会話維持・感情の帳簿）で足りるためと読める。語彙裁定（判断(s)）：フラグなし。質の主軸は社会言語的適切さ ── 行の宣言にあるのは 488 の1行（反対を外交的に組み立てること）で、476（賛否を言う）と 428（留保と条件を添えた応じ方）は行の宣言なし。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "476": [],
    "428": [],
    "488": ["diplomatically"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "476": [],
    "428": [],
    "488": ["社会言語的適切さ"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "476": "他人に賛成し、反対する",
    "428": "留保やためらいを示し、同意や許可に条件をつけ、自分の立場への理解を求める",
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
    json.dump(data, open(os.path.join(here, 'catalog_agreement.json'), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == 3 and len(DISCUSSION) == 5
    print(f"catalog_agreement.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}）")
