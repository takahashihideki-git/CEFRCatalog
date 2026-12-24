# -*- coding: utf-8 -*-
"""第3周-5第三陣：問題・事情の説明8件の全数シート（管理梯子型）。全行口頭。
実行すると prototypes/catalog_problemexplain.json を生成する。"""
import json, os

ACT = '問題・事情の説明'
TITLE = '問題・事情の説明（Explaining problems & circumstances）── 全数シート'
SCOPE = '全数（8件。口頭8）'
TYPE_ = '主張的（assertive）── 何が起きているか、なぜ問題かを伝わる形で述べる。下位系＝叙述系、梯子型＝管理梯子型（管理課題＝説明の精密さ、A1〜B2。第3周-5第三陣で確定）'
ESSENCE = '何が起きているか、なぜ問題なのかを相手に伝わる形で説明する。梯子は説明の精密さ ── 身振り込みの一点表示から、症状の記述、理由の明示、譲歩を導く説明へ。'

ROWS = [
(600, '口頭', ["My head hurts.", "It hurts here.（押さえて） — Does that hurt? — Yes, a little."],
 "医療従事者に問題の性質を簡単な言葉で述べ、「そこは痛みますか」等の簡単な質問に答える（身振りの補強つき）。",
 "",
 "症状語彙の不足で受診をためらいがちだが、この段のCEFRの要求は正しい病名でなく「部位を指して hurts」── それで医療は動く。",
 "説明の梯子の最初の段。説明は一点（どこが・痛い）から始まる。自分から述べるのと、簡単な質問に答えるのとの両方。身振りに頼らざるをえない。"),
(598, '口頭', ["My stomach hurts.", "I feel sick.（お腹を押さえて）"],
 "医療従事者に問題の性質を簡単な言葉で示す（身振り・ボディランゲージ併用可）。",
 "",
 "痛みの言い分け（hurt/ache/sick）は日本語の「痛い・気持ち悪い」と一対一に対応しない ── 語単位で訳そうとすると詰まり、枠ごと（My X hurts / I feel sick）なら出る。",
 "身振りは「頼らざるをえない」（600）から「使うこともある」へ緩む。「取引（購入・注文）」の No.545 の後半に、ほぼ同じ文言がある。"),
(596, '口頭', ["I have a cold. I've had a cough since Monday.", "I think I have the flu."],
 "風邪やインフルエンザのようなごく基本的な症状・不調を医師に説明する。",
 "",
 "「いつから」が抜けると診断情報は半減する ── since Monday / for three days は説明の必須成分。",
 "一点の表示から、複数症状＋経過という記述へ。"),
(593, '口頭', ["I've had a headache for three days. Should I take anything?", "Is it serious?"],
 "医療サービス利用時に症状を簡単に説明して助言を求め、日常語での答えを理解する。",
 "",
 "説明して黙って診てもらう型から、Should I ...? まで進む「質問する患者」への切替 ── 説明は助言を引き出すための土台になる（助言をする側の段は、同じ級の「助言」No.560）。",
 "説明が目的（助言の獲得）と結合する。答えが日常語ではっきり与えられれば、という条件つき。"),
(590, '口頭', ["The pain started after I fell. It's worse when I walk.", "It's a sharp pain. It comes and goes."],
 "面接・相談で求められる具体的な情報（医師への症状説明など）を提供する ── 痛みなら性質・条件・経過。ただし正確さは限られる。",
 "",
 "痛みの性質は擬態語（ズキズキ・シクシク）の直訳では出ない ── 英語では記述の軸（鋭さ sharp／持続 comes and goes／条件 when I walk）で言うのが普通。",
 "説明の中身が聞き手の要求水準で測られ始める。「正確さは限られる」の但し書きが、上の段への余白を測る。"),
(465, '口頭', ["The problem is that we don't have enough time.", "It's a problem because the deadline is next week."],
 "なぜ問題なのかを説明する（友人との議論）。理由の目印は because / The problem is that ...。",
 "",
 "「問題です」で止めて「なぜ」を言語化しない癖 ── 問題性は共有知識ではなく、明示して初めて共有される。",
 "対象が症状（身体）から事態（状況）へ一般化し、「なぜ」が説明の核心になる。No.511 の前半が同じ文言。"),
(511, '口頭', ["The problem is the cost. We could rent instead — it's cheaper, but slower.", "If we do it this way, we can save time."],
 "協働作業で、なぜ問題かを説明し、次に何をするか話し合い、選択肢を比較・対照する。",
 "",
 "問題の指摘だけで代案を出さないと非難に響く ── 説明と提案の接続が協働の作法（提案の側は「提案・誘い・計画の相談」No.467・508）。",
 "No.465 の説明が協働の文脈に埋め込まれ、提案・比較と束になる ── No.465 の文言をそのまま含み、その先へ伸びる。"),
(529, '口頭', ["The washing machine broke again a week after the repair. I think a replacement is fair.", "I understand the policy, but this is the third time."],
 "生じた問題を説明し、サービス提供者／客が譲歩すべきことを明確にする。事実の説明と要求は分け、事実を積んでから要求へつなぐ。",
 "",
 "事実を説明するところに感情を混ぜると、苦情が感情的に強く出る側へ振れる ── 説明の正確さがそのまま交渉力になる。",
 "梯子の到達点で、説明は交渉の道具になる ── 「苦情・クレーム」の交渉の段（No.526・527）の隣で、譲歩の要求を支える説明。"),
]

ORDER = [600, 598, 596, 593, 590, 465, 511, 529]

DISCUSSION = [
"【管理課題の梯子 ── 説明の精密さ、一点からなぜへ】 一点表示（600）→自発表示（598）→複数症状＋経過（596）→助言要求と結合（593）→性質の記述（590）→理由の明示（465）→提案との束（511）→譲歩を導く説明（529）。梯子の実体は説明の精密さで、下段は語彙と構文（症状枠・期間）、中段から談話（理由標識・束）へ重心が移る。",
"【場面 ── 医療が下段の訓練場、B1+で議論・協働へ一般化】 A1〜B1+の主戦場は医療窓口（Interviewingスケール由来）で、身振り併用（600/598）という支えが下段を支える。B1+で対象が事態一般（465/511）へ開き、B2で取引の紛争（529）に届く ── 説明という営みが、身体から状況へ、私事から交渉へと領分を広げる。",
"【往復・応答の点検 ── 説明は応答として始まり、自発化する】 起点600は医師の質問に答える形（Does that hurt? — Yes）で、する側と受ける側が最初から往復に埋まっている。受け手は医療者・サービス提供者役割で片側往復だが、(n)の病理はここでは「言い足りない」に現れる ── 遠慮による情報の出し渋りが誤診・不利な裁定に直結する。",
"【全行口頭 ── (o)判定＝書面系列なし】 書面の問題説明は655（伝言の授受＝問題を説明する伝言）と苦情の書面系列（628帯）に吸収されており、本行為の帳簿は口頭のみ。判定＝書面系列なし（会話維持と同区分）。",
"【点検総括・語彙裁定】 スケール再掲対2件（545/598・465/511、いずれも二行保持・相互参照 ── 511は465の完全包含＋拡張という新しい形の対で、場面横断性に加えて「束への埋め込み」を示す）。梯子型＝管理梯子型で確定。語彙裁定（判断(s)）：flu（596・A2+行）＝記述文由来（such as a cold or the flu）、cough（596・A2+行）＝症状スロット（(s)-1）として保持。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "600": ["in simple language", "simple questions", "even though they have to rely on gestures and body language to reinforce the message"],
    "598": ["in simple language", "perhaps using gestures and body language"],
    "596": ["very basic symptoms and ailments"],
    "593": ["in a simple way", "provided this is given clearly in everyday language"],
    "590": ["concrete information", "but with limited precision"],
    "465": [],
    "511": [],
    "529": [],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は効きの順で、先頭がその段の主役。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "600": ["語彙の範囲", "足りない言葉の補い", "言語運用の全般的範囲"],
    "598": ["語彙の範囲", "足りない言葉の補い", "語彙の使いこなし"],
    "596": ["叙述の正確さ", "語彙の範囲"],
    "593": ["叙述の正確さ", "一貫性・結束性"],
    "590": ["叙述の正確さ", "語彙の範囲"],
    "465": ["叙述の正確さ", "一貫性・結束性"],
    "511": ["話題の展開", "叙述の正確さ"],
    "529": ["叙述の正確さ", "社会言語的適切さ"],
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
                     "exponents": ex, "scene": scene, "howwell": hw, "l1": l1, "delta": delta})
    return {ACT: {"title": TITLE, "scope": SCOPE, "type": TYPE_, "essence": ESSENCE,
                  "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "rows": rows, "discussion": DISCUSSION}}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
    data = build(root)
    json.dump(data, open(os.path.join(here, 'catalog_problemexplain.json'), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == 8 and len(DISCUSSION) == 5
    print(f"catalog_problemexplain.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}）")
