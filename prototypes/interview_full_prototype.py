# -*- coding: utf-8 -*-
"""第3周-5第三陣：面接での質問と応答6件の全数シート（管理梯子型）。全行口頭。
実行すると prototypes/catalog_interview.json を生成する。"""
import json, os

ACT = '面接での質問と応答'
TITLE = '面接での質問と応答（Interviewing & being interviewed）── 全数シート'
SCOPE = '全数（6件。口頭6）'
TYPE_ = '主張的（assertive）── 面接という構造化された場で答え、伝え、尋ねる。下位系＝情報授受系、梯子型＝管理梯子型（管理課題＝主導権の移行、A2〜B2+。第3周-5第三陣で確定）'
ESSENCE = '面接という構造化された場で、答え、自分を理解させ、話題を持ち出し、やがて尋ねる側に回る。梯子は主導権の移行 ── 依存的な応答から、話題の提起、そして質問の設計へ。'

ROWS = [
(597, '口頭', ["I worked in a restaurant for two years.", "Yes, I like working with people."],
 "面接で簡単な質問に答え、簡単な発言に応じる。",
 "",
 "謙遜の緩衝（「大したことはないのですが」）を答えの前に置きがち ── 英語の面接では、中身のない前置きに聞こえる。英語では答えが先に来て、説明はそのあとに続く。",
 "この行為の最初の段。訊かれたことに答えるだけで、話の主導権は面接者の側にある。面接で答える段は、一つ下の A1 に「自己に関する情報提供」（No.599）がある ── ゆっくり明瞭に尋ねてもらえることが条件で、話題は個人的な事柄。"),
(595, '口頭', ["Sorry, could you say that again? — Ah, you mean my job. I worked at a bookshop.", "I want to work here because I like your shop."],
 "時々明確化を求め、表現の助けを得ながら、面接で自分を理解させ、身近な話題の考え・情報を伝える。",
 "",
 "面接で聞き返すことを、減点になると考えて避けがち ── 聞き返し（「明確化・繰り返しの要求」）は使える力のうちで、黙って的を外すより、尋ねて確かめるほうが評価される。",
 "A2 の、訊かれたことに答える段（No.597）から、自分の言いたいことを分からせる段へ ── 伝える責任が自分の側に移り始める。時々聞き返せること、言い方を助けてもらえることが条件。"),
(592, '口頭', ["Can I ask about the training?", "There's one more thing I'd like to say."],
 "面接・相談で多少の主導権を取る（新しい話題の提起など）。ただしやりとりは面接者に大きく依存する。切り出しの型は Can I ask about ...? / There's one more thing ...。",
 "",
 "面接で自分から話題を出すことを、越権と感じて控えがち ── 英語の面接では評価の対象になる。「訊かれるまで待つ」構えから離れることが、この段の課題。",
 "A2+ の、言いたいことを分からせる段（No.595）から、自分で話題を持ち出す段へ ── 主導権を取る最初の段。ただし「やりとりは面接者に大きく依存する」という但し書きが付く。この但し書きがなくなるのは B2（No.589）。"),
(594, '口頭', ["How long have you lived here? — I see. And what do you like about the area?", "（質問票を見ながら）OK, next question: ..."],
 "準備した質問票で構造化された面接を行い、いくらか自発的な追加質問もする。",
 "",
 "質問票の質問を順に読み上げるだけになりがち ── それでは面接にならない。相手の答えを受けて追加の質問を一問はさめるかどうかが、面接を行う側の入口になる（追加の質問を組み立てる段は「明確化・繰り返しの要求」No.740）。",
 "No.592 と同じ級で、役割が替わる ── 答える側でなく、面接を行う側の最初の段。準備した質問票に沿って進め、自発的な追加質問はいくらか。"),
(589, '口頭', ["Let me tell you about a project I worked on last year.", "That connects to another point I'd like to make."],
 "面接で主導権を取り、面接者の助けや促しをほとんど受けずにアイディアを広げ、展開する。",
 "",
 "一問に一言で答える応答を続けがち ── この段では、一つの答えに例や理由を足して広げる。「簡潔こそ美徳」という日本語の応答の感覚と、いちばん隔たりが大きい段。",
 "B1 の No.592 に付いていた「面接者に大きく依存する」が、「面接者の助けや促しをほとんど受けずに」に替わる ── することは同じで、条件が外れて級が上がる。答える側の最後の段。あいだの B1+ には、面接や相談で求められた具体的な情報を伝える段がある（「問題・事情の説明」No.590）。"),
(588, '口頭', ["You said you changed jobs — what led to that?", "That's interesting. Could you give me an example?"],
 "準備した質問から自発的に離れ、興味深い回答を追いかけて掘り下げ、効果的で流暢な面接を行う。",
 "",
 "準備した質問を守り通すことを誠実さと感じがち ── この段では、準備した質問から離れることが技能になる。No.594 では「いくらか」だった追加質問が、面接の中心になる。",
 "この行為の最後の段で、面接を行う側。B1 の No.594 の準備した質問票から自発的に離れ、興味深い答えを追いかけて掘り下げる。あいだの B1+ には、準備した面接を行い、情報を確かめる段がある（「事実情報の授受」No.591）。答えを掘り下げて尋ねる段は、一つ上の C1 で「事実情報の授受」（No.489）に続く。"),
]

ORDER = [597, 595, 592, 594, 589, 588]

DISCUSSION = [
"【管理課題の梯子 ── 主導権の移行】 応答のみ（597）→伝達責任（595）→話題提起（592）→台本つきの役割反転（594）→自走（589）→設計（588）。梯子の実体は主導権の所在で、支え条件の脱落が二系統で刻む ── 答える側（592「大きく依存」→589）と尋ねる側（594「質問票」→588）。いずれも562/557型の条件緩和。",
"【場面固定型の管理梯子 ── 場が行為を定義する】 就職面接・診察相談・調査面接を貫く「面接」という場面固定の行為で、レベルを刻むのは場のフォーマルさでなく主導権の精度 ── 授受シート②が指摘した「フォーマルさの梯子ではなく精度の梯子」の面接版。No.591（照合・確認、授受帳簿B1+）は判断(k)付随の裁定どおり授受に留置、相互参照。",
"【往復・応答の点検 ── 二役が同一行為の中で梯子を上る】 答える側（597/595/592/589）と行う側（594/588）が一つの行為に同居し、梯子の途中（B1）で役割が反転する ── 四役完備（依頼）とも最上段反転（取引・明確化）とも異なる「梯子内反転」。面接という場が問う側・問われる側の双方を学習者の役割として持つためで、往復類型の第四の形。",
"【全行口頭 ── (o)判定＝書面系列なし】 書面の応募は応募・出願（641）へ、書面の照会は問い合わせ（637）へ分属し、本行為の帳簿は口頭のみ。判定＝書面系列なし。",
"【点検総括・語彙裁定】 梯子型＝管理梯子型で確定。質の軸の主軸は発言権（592 の宣言、589 の二番目）と流暢さ（588 の宣言の先頭、595 の二番目 ── 595 の先頭は、但し書きを受ける聞き返し）。594 の宣言は柔軟さ（準備した質問から離れる追い質問）。588の「深掘り」は明確化740（暗黙の発掘）・授受489（質問の設計）と最上段で合流し、B2+〜C1帯に「問いの設計」という行為横断の技能圏があることを示す。語彙裁定（判断(s)）：フラグなし（part-time・app は実例の書き換えで回避）。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "597": ["simple questions", "simple statements"],
    "595": ["familiar topics", "provided they can ask for clarification occasionally, and are given some help to express what they want to"],
    "592": ["some initiative", "but is very dependent on the interviewer in the interaction"],
    "594": ["prepared questionnaire", "with some spontaneous follow-up questions"],
    "589": ["with little help or prodding from an interviewer"],
    "588": [],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "597": ["言語運用の全般的範囲"],
    "595": ["聞き返し", "流暢さ"],
    "592": ["発言権"],
    "594": ["柔軟さ"],
    "589": ["話題の展開", "発言権"],
    "588": ["流暢さ", "柔軟さ"],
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
                  "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "rows": rows, "discussion": DISCUSSION}}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
    data = build(root)
    json.dump(data, open(os.path.join(here, 'catalog_interview.json'), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == 6 and len(DISCUSSION) == 5
    print(f"catalog_interview.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}）")
