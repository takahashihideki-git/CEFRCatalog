# -*- coding: utf-8 -*-
"""第3周-5第三陣：伝言の授受7件の全数シート（管理梯子型）。
No.612（Using telecommunications・口頭）は判断(v)で採用 ── 篩266・ADOPT183。
実行すると prototypes/catalog_message.json を生成する。"""
import json, os

ACT = '伝言の授受'
TITLE = '伝言の授受（Taking & leaving messages）── 全数シート'
SCOPE = '全数（7件。口頭1＋書面6。No.612は判断(v)で採用）'
TYPE_ = '主張的（assertive）── 人から人へ、内容を損なわずに言葉を運ぶ。下位系＝情報授受系、梯子型＝管理梯子型（管理課題＝中継内容の複雑化、A1〜B2。第3周-5第三陣で確定）'
ESSENCE = '人から人へ、内容を損なわずに言葉を運ぶ。梯子は中継内容の複雑化と中継の完結性 ── 一行のメモから、電話の受領・確認・伝達のループ、複数の要点、そして複雑な用件へ。'

# 四欄は帳簿の記法・文体のまま、用語だけを言い直した（判断(dk)補）。howwell は畳んで空文字（帳簿の列は判断(dq)で落とした。このソースの組の位置だけ空文字で残る）。
ROWS = [
(662, '書面', ["Shopping. Back at 5 p.m.", "Gone to the bank. Back soon."],
 "家や職場で、出かけるときに、家族や同僚に宛てて書き置きを残す。行き先と戻る時刻を伝える。",
 "",
 "主語や動詞を省いた書き方が、ここでは正しい ── 完全な文で書かなければと考えて、名詞＋時刻で足りる伝言を書けなくなる。",
 "この行為の最初の段。行き先や戻る時刻を伝える簡単な伝言を残す。原文の例は \"Shopping: back at 5 p.m.\" で、文ではなく語の並び。伝言を残す段は、この行為ではこのあと B2 の No.653 まで無い。あいだの級のメモ・伝言を書く段は、同じ尺度の「事実情報の授受」にある（A2 の No.659、B1 の No.656）。"),
(612, '口頭', ["OK — your flight is late, and you'll arrive at ten. I'll tell them.", "（関係者へ電話）Ken called. His flight is late. He'll arrive at ten."],
 "電話や対面で受けた短い伝言を、その場で相手に確かめてから、電話で関係者に伝える（到着の遅れなど）。",
 "",
 "復唱確認（So your flight is ...?）を省くと、伝え間違えたときの責任は取り次いだ側が負う ── 確かめるのは失礼ではなく、取り次ぐ者の務め。人称の付け替え（I→he）でもつまずく。",
 "この行為の口頭の行は、これ一つ。No.662 とは別の尺度（電話などの通信）の段。簡単な伝言を理解し、細部を確かめ、電話で関係者に伝える ── 受ける・確かめる・伝えるの三つが、一つの記述文に入っている。"),
(658, '書面', ["（聞きながらメモ）Mr. Tanaka — meeting — 3 p.m. Could you say that again?", "Sorry, how do you spell the name?"],
 "家や職場で、不在の人に代わって伝言を受け、聞きながらメモに取る。聞き取れなければ、繰り返しや言い直しを頼める。",
 "",
 "聞き取れなかった箇所を、勘で埋めてしまう ── 空欄のままにして聞き返す（「明確化・繰り返しの要求」No.743・744）ことで、伝言が正確になる。",
 "書き取って受ける最初の行。繰り返しや言い直しを求められれば、短く簡単な伝言を受ける。伝言を受けること自体は、一つ下の A2 の No.612 が別の尺度で言う（理解し、確かめ、電話で伝える）。同じ尺度の一つ下の A2 は、短いメモや伝言を書く段（「事実情報の授受」No.659）。"),
(657, '書面', ["（電話を聞きながら）Order 415 — delivery Friday — call back before 12.", "Let me check: Friday morning, right?"],
 "職場で、不在の人に宛てた電話の伝言を受けてメモに取る。用件は複数あり、相手は書き取れるように、はっきり、こちらに合わせて言ってくれる。",
 "",
 "全文を書き取ろうとして追いつかなくなる ── 要点だけを短い語で書けばよく、日本語でメモを取るやり方がそのまま使える数少ない段。ただし固有名詞の綴りを書き損ねやすい。",
 "同じ尺度の A2+ の、短く簡単な伝言を受ける段（No.658）から。電話で、複数の要点を含む伝言を受ける。但し書きの向きが変わる ── 658 は自分が聞き返せること、この段は相手が明瞭に、配慮して口述してくれること。同じ尺度の同じ級に、身近な人へ簡単な情報のメモを書く段がある（「事実情報の授受」No.656）。"),
(654, '書面', ["Professor Lee's office called: tomorrow's class is moved to Room 302.", "Message from IT: the system will be down tonight, 10–11 p.m."],
 "家・職場・学校で、不在の人に宛てた日常的な用件の伝言を受け、メモに残す。書き出しは決まった形（... called: / Message from ...:）。",
 "",
 "場面が広がっても、書くことは同じ「誰から・何を・いつ」── 場面の語彙が足りなくても、この三つを押さえれば伝言になる。",
 "同じ尺度の B1 の、電話で複数の要点を受ける段（No.657）から。相手が配慮して口述してくれれば、という但し書きがなくなる。個人的・職業的・学術的な場面で起こりそうな、日常的な伝言を受ける。原文は、電話であることを言っていない。"),
(655, '書面', ["Ms. Ito called: have the parts arrived? Please call her back.", "Note: the customer says the amount on the bill is wrong. Details tomorrow."],
 "職場や窓口で、不在の担当者に宛てた問い合わせや不具合の連絡を受け、メモに残す。",
 "",
 "伝言の中身が、問い合わせや問題の説明になる段 ── 元の話し手が何をしたいのか（尋ねたい・困っている）が分かるように書くことが、ここでの正確さ。",
 "No.654 と同じ級。伝言の中身が、問い合わせと、問題の説明になる ── 元の話し手がした「問い合わせ」と「問題・事情の説明」を、伝言として書き取る。"),
(653, '書面', ["Let me check before I pass this on: you can come on the 12th, but you need the plan before then — correct?", "（伝言メモ）For Anna: the client accepts the new terms except point 3. Please call her before signing."],
 "職場や私用で、込み入った用件の伝言を受け、また自分から残す。分からない点は確かめ、詳しく言ってもらえる。",
 "",
 "複雑な伝言を、確かめないまま伝えてしまう ── 要点を整理し、自分の言葉でまとめ直して相手に確かめてから伝える。分かったことを確かめるために説明や明確化を求める段は、同じ級の「明確化・繰り返しの要求」（No.739）。",
 "この行為の最後の行で、この尺度のいちばん上の級。同じ尺度の B1+ の、日常的な伝言と、問い合わせ・問題の説明の伝言を受ける段（No.654・655）から。複雑な個人的・職業的な伝言を、受けることも残すこともする。B1+ でなくなっていた但し書きが戻る ── 必要なら明確化や詳述を求められれば、という、自分から求める形（No.658 と同じ向き）。伝言を残すことを言うのは、この行為では A1 の No.662 以来。"),
]

ORDER = [662, 612, 658, 657, 654, 655, 653]

DISCUSSION = [
"【管理課題の梯子 ── 中継内容の複雑化と中継の完結性】 一行のメモ（662）→口頭中継ループ（612）→書き取りの最小形（658）→複数要点（657）→文脈の拡大（654）→行為を運ぶ伝言（655）→複雑な用件の双方向（653）。梯子の実体は運ぶ内容の複雑さで、支え条件の脱落（657の口述配慮→654）が中段を刻む。",
"【三者行為 ── 唯一の非二者構造】 伝言は原話者→中継者→受領者の三者行為で、学習者の役割は中継者 ── 話し手でも聞き手でもなく、他人の言葉の運搬人である。ここから固有の技能（人称の付け替え、原話者の意図の保存、自分の解釈と原文の分離）が生じ、これは第4柱・仲介（mediation）の最小形がやり取りの帳簿に顔を出したものと読める ── カタログ横断の接続点。",
"【往復・応答の点検 ── (n)の病理は「確認の省略」】 受ける（658〜655）と残す（662・653）が揃い、653で双方向が完備する対称構造。中継における応答の作法は復唱確認（612・657・653）で、これを省く誤伝が(n)の病理のこの行為での現れ ── 相槌の欠落（会話維持）や無言実行（指示への応答）と同族の「受けの信号の省略」。",
"【口頭1・書面6 ── (o)判定＝非成立（Correspondence系列欠如型）】 書面はすべてNotes, messages and forms系で、電話口述の書き取りを含む混成帳簿。653はB2に達するが、その梯子は内容の複雑化でありレジスターの制度化段ではない。判定＝非成立（Correspondence系列欠如型）。口頭は612のみで、電話伝言という行為の原風景を帳簿につなぎ止める。",
"【No.612の採否判定（判断(v)）── 採用】 (r)で留置したUsing telecommunications 6件のうち612のみを単独で掛け直し、採用（篩266・ADOPT183）。理由：(a) 受領→確認→中継の行為核が一つの記述文で完結して読め、実例可能。(b) 本行為の既存6件は全て書面系で、行為の原風景（口頭の電話伝言）が帳簿に不在 ── この欠落を埋める唯一の記述文。(c) (r)の留置理由「チャネル条件を除けば既存記述文の再記述」が当てはまらない ── 中継ループ（confirm and pass on）は658（受ける）にも662（残す）にも書かれていない固有の核。残るUsing telecommunications 5件は留置のまま（対象外40件）。語彙裁定（判断(s)）：固有名詞（Ken・612行）はallowlist裁定。beforehand は実例の書き換えで回避、他フラグなし。質の主軸は叙述の正確さ ── 行の宣言にあるのは 655 の1行（原文の explaining problems を、質の尺度の段が同じ語で言う）で、ほかの行は枚の主軸として受ける。正書法は、聞いて書き取る 658 の宣言にある。主軸が受けているのは伝え、書き残す面。聞き返して確かめる面は方略の軸「聞き返し」が受ける（612・658・653 の宣言の先頭）。聞き取って受ける面は評価軸の外にある。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "662": ["simple message"],
    "612": ["simple message"],
    "658": ["short, simple message", "provided they can ask for repetition and reformulation"],
    "657": ["provided the caller dictates these clearly and sympathetically"],
    "654": ["routine messages"],
    "655": [],
    "653": ["provided they can ask for clarification or elaboration if necessary"],
}

# 行ごとの評価軸 ── No.（文字列）→ 評価軸（質の軸13本∪方略の軸11本）の名の列（判断(dl)(dp)）。順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。
QUALITY_AXES = {
    "662": ["言語運用の全般的範囲"],
    "612": ["聞き返し", "言語運用の全般的範囲"],
    "658": ["聞き返し", "言語運用の全般的範囲", "正書法"],
    "657": [],
    "654": ["語彙の範囲"],
    "655": ["叙述の正確さ"],
    "653": ["聞き返し"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "657": "複数の要点を含む電話の伝言を受ける（相手がはっきり、こちらに合わせて言ってくれるとき）",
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
                  "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED,
                  "rows": rows, "discussion": DISCUSSION}}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
    data = build(root)
    json.dump(data, open(os.path.join(here, 'catalog_message.json'), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == 7 and len(DISCUSSION) == 5
    print(f"catalog_message.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}＋書面{sum(1 for r in rows if r['mode']=='書面')}）")
