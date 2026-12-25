# -*- coding: utf-8 -*-
"""第3周-3：挨拶・別れ・安否（9件）の全数範型（様式昇格）。

既存範型（prototypes_4types.json）の著述フィールドを継承し、全数シート様式へ昇格：jp を作業訳に正準化
（構築時取得）、第2周以降の点検軸（(n)往復・応答／(o)書面フォーマル一段／
判断(s)語彙裁定）を DISCUSSION に適用。旧範型は歴史的サンプルとして凍結。

単一情報源の設計：en / jp は data から構築時取得。
実行すると prototypes/catalog_greeting.json を生成する。
"""
import json, os

TITLE = '挨拶・別れ・安否（Greeting, Leave-taking & Phatic exchange）── 全数シート'
SCOPE = '全数（9件。口頭6＋書面3）'
TYPE_ = '交話・儀礼（phatic）── 接触の確認そのものを目的とする定型の履行。下位系＝定型履行系（第一分類層）、出自類型＝交話・儀礼、梯子型＝定型履行型（型の履行で完結、難所は横＝レジスター・テンポへ）'
ESSENCE = '出会いと別れの区切りに定型表現を交わし、相手との社会的接触を開き・保ち・閉じる。内容の正しさより、型の適切さとテンポが行為の成否を決める。'

R = [
(453,
 '口頭',
 ["Yes. / No.", "Thank you. / No thank you.", "Excuse me. / Sorry.", "Please."],
 "人とのどんなやりとりにも使う、いちばん短い決まり文句を、合う場面で口にする。",
 "",
 "No thank you を「いいえ、結構です」の丁寧な断りとして使えず、単に No と言って冷たく響くことがある。また Sorry と Excuse me の使い分け（謝罪／呼びかけ・断り）が日本語の「すみません」に一括されるため混同しやすい。",
 "この行為の最初の段で、尺度（会話）のいちばん下の級。挨拶そのものではなく、やりとりのどこにでも入る短い決まり文句（Yes / No / Excuse me / Please / Thank you / Sorry）を理解し、使う。"),
(455,
 '口頭',
 ["Hello. / Hi.", "I'm Kenji.", "Goodbye. / Bye.", "See you."],
 "初対面や店・受付で、挨拶し名乗り、別れを告げる。会話を始め、終える言い方。",
 "",
 "別れ際の See you. や Bye. を言わずに立ち去る、あるいは Goodbye だけで済ませて素っ気なくなる。日本語の「じゃあ」「どうも」に当たる、軽く別れを告げる言い方が少ない。",
 "No.453 と同じ級。決まり文句に加えて、挨拶し、名乗り、別れを告げる。挨拶と別れが、一つの段に対で書かれる。"),
(451,
 '口頭',
 ["Good morning. / Good afternoon.", "This is my friend, Aya.", "Nice to meet you.", "Have a nice day!"],
 "他者を紹介し、時間帯に応じた挨拶と、別れ際の一言を添える。",
 "",
 "Nice to meet you.（初対面）と Nice to see you.（再会）の別を知らず、再会でも meet を使ってしまう。Have a nice day! のような別れ際の「気遣いの一言」を添える習慣が乏しく、挨拶が短く切れる。",
 "Pre-A1 の挨拶・名乗り・別れ（No.455）に、人を紹介することが加わる。原文が言うのは、紹介と、基本的な挨拶・別れの表現まで。例に置いたのは、時間帯で分かれる挨拶（Good morning / Good afternoon）と、別れ際の一言（Have a nice day!）。"),
(452,
 '口頭',
 ["How are you? — Fine, thanks. And you?", "How's it going?", "That's great! / Oh, I'm sorry to hear that."],
 "相手の近況・体調を尋ね、返ってきた知らせに感情で応じる。",
 "",
 "How are you? を「本当に体調を訊く質問」と受け取り、長々と実際の状態を答えてしまう。英語では儀礼的な往復（Fine, thanks. And you?）が基本で、中身より往復のテンポが大事。この、挨拶としての問いという性質が、日本語話者に最も伝わりにくい。",
 "No.451 と同じ級。自分から言う挨拶に対して、相手の調子を尋ね、返ってきた知らせに反応する ── 相手の答えを受けて返すことが入る。"),
(444,
 '口頭',
 ["Good evening, Mr. Tanaka.", "Excuse me, sir. / Excuse me, madam.", "How do you do?（改まった初対面）"],
 "目上や公的な相手に、丁寧なスタイルで挨拶し呼びかける。",
 "",
 "英語の呼びかけには sir/madam や Mr./Ms.＋姓があるが、日本語の「〜さん」を万能に使う感覚で first name を使い、目上に馴れ馴れしく響く。逆に過度に Mr. を連発して不自然になることも。相手との距離に応じた呼称の選び分けは、日本語の感覚のままでは身につきにくい。",
 "A1 の基本的な挨拶（No.451）から、簡単で日常的な、丁寧な形へ。挨拶に、呼びかけ（address）が加わる。"),
(438,
 '口頭',
 ["Hi, I don't think we've met — I'm Kenji.", "It was really nice talking to you.", "Thanks so much for having me. / Let's keep in touch."],
 "パーティや職場で、自ら関係を開き、会話を交わし、良い印象で閉じる一連。",
 "",
 "関係を自分から「開く」定型（I don't think we've met）や、良い印象で「閉じる」定型（It was nice talking to you / keep in touch）の言い方が少なく、挨拶が入口だけで終わりがち。日本語では別れの挨拶の決まり文句が多いのに、英語の同じ働きの言い方は、別に覚えていないと出てこない。",
 "この行為の口頭の最後の行。A2 の丁寧な挨拶と呼びかけ（No.444）から、社交的な接触をつくる段へ。原文が例に挙げるのは、挨拶と別れ、紹介、感謝。例に置いたのは、自分から関係を始め、会話を交わし、終えるまでの一続き。同じ尺度の同じ級に、感謝を言う段がある（「感謝・詫び・祝意」No.441）。"),
(686,
 '書面',
 ["Happy birthday! 🎉", "Good luck! 😊", "Congrats!"],
 "SNSやチャットで、定型句＋絵文字の短い挨拶を投稿する。",
 "",
 "日本語のオンライン儀礼（「おめでとう🎊」）の感覚は近いが、英語の Congrats! / Happy belated birthday!（遅れた誕生日祝い）のような口語省略形を知らず、硬い Congratulations に留まる。絵文字の使用も控えめすぎることがある。",
 "この行為の書面の最初の行で、尺度（オンラインの会話と議論）のいちばん下の級。基本的な決まった言い方に絵文字を添えて、簡単な挨拶を投稿する。"),
(648,
 '書面',
 ["Dear Aya, Greetings from Kyoto! The temples are beautiful. See you soon, Kenji", "Hi Mom, Having a great time here. Weather is lovely. Love, Kenji"],
 "旅先などから、近況の一言を添えた短いはがきを書く。",
 "",
 "はがき・手紙の結びの語（Love, / Best, / See you soon,）の言い方が少なく、日本語の「それでは」を直訳して不自然になる。宛名の Dear が、日本語の「親愛なる」より軽く日常的であることも掴みにくい。",
 "No.686 とは別の尺度（手紙）の段で、級は一つ上。短く簡単なはがきを書く。原文が言うのはそこまで。例に置いたのは、宛名（Dear ...）・本文・結び（Love, / See you soon,）の並び。"),
(682,
 '書面',
 ["Congratulations on your new job! So happy for you.", "Long time no see! How have you been?", "Shall we meet around 7? — Sounds good, see you then!"],
 "オンラインで、祝い・近況・約束の確認まで含む社交的なやりとりをする。",
 "",
 "Long time no see! のような口語定型や、約束確認の Sounds good, see you then! のテンポある応答が出てこず、事務的な確認に終始しがち。日本語のオンラインのやりとりで間に挟む一言は、英語では別の口語の決まり文句になる。",
 "この行為の書面の最後の行。同じ尺度の Pre-A1 の、決まった言い方と絵文字の挨拶（No.686）から、オンラインでの基本的な社交のやりとりへ ── 特別な機会のカードへの簡単なメッセージ、近況の共有、会う約束を決め確かめる。投稿に反応し、コメントに応じる段は、あいだの A1 にある（「感謝・詫び・祝意」No.685）。手紙の尺度の同じ級に、カードに短い文を書く段（「感謝・詫び・祝意」No.646）と、約束を確かめ変える短い通知の段（「提案・誘い・計画の相談」No.645）がある。"),
]

DISCUSSION = [
"【この行為に「上級」は無い ── 定型履行型の本質】 苦情がA2からC1まで長い梯子を持つのに対し、挨拶・別れ・安否はPre-A1からA2+に完全に収まり、B1以上に記述文が一つも無い。これは欠落ではなく、交話的（phatic）行為の本質である。挨拶に高度な熟達は存在しない ── C2話者も \"Hi, how are you?\" と言う。判断(p)の統一原理で言えば、この行為は管理課題を行為内に保持しない＝型の履行で完結する定型履行型であり、レベル梯子は立たず、難所は横（レジスター・テンポ＝how well系）へ移る。カタログは「レベルを上る」構造ではなく、「初級の型を、いかに場に合わせて選ぶか」という水平の広がりを持つ。",
"【難しさは「レベル」ではなく「レジスターとテンポ」にある】 日本語話者にとって易しいかというと逆で、難所がレベル軸と直交する二つの次元に潜む。第一はレジスター（親しさ・改まりの選択）。sir/madam、Mr.＋姓、first name、ニックネームの使い分けは、日本語の「〜さん」一括感覚では捌けず、相手との距離を英語の呼称体系で測り直す必要がある。第二はテンポ。How are you? — Fine, thanks. And you? の往復は、中身ではなく「間髪入れず型を返す」ことに意味がある。この二つは文法でも語彙でもなく、how well の軸でいえば社会言語的適切さに属する（質の尺度のこの軸はA1から始まるので、Pre-A1の3行〔453・455・686〕の質の軸には立てていない）── 縦横分業（判断(p)）の定型履行型版である。",
"【How are you? は質問ではない ── phatic の核心的誤解】 日本語話者が最もつまずくのは、儀礼的な問いを情報要求と受け取ることである。How are you? に実際の体調を長々答える、How's it going? に詰まる ── これは英語力ではなく、phatic communion（意味の交換ではなく接触の確認そのものが目的の発話）という概念が母語で意識されないために起こる。この行為を教えるとき、「中身より往復」「型は型として回す」という phatic の性質そのものを明示的に伝えることが、どの実例よりも効く。",
"【往復・応答の点検：型の往復そのものが行為である ── 開始は言えるが、維持と終了が言えない】 テンプレート要件（判断(n)）の点検結果：この行為では、する側／受ける側の対が定型ペアそのもの（How are you? — Fine, thanks. And you? は往復軸の最小完結形）であり、受け在庫（That's great! / Oh, I'm sorry to hear that.＝No.452）も記述文レベルで明記される ── 往復軸の教科書的な行為である。日本語話者の在庫は入口（Hello, Nice to meet you）に偏り、関係を「閉じる」定型（It was nice talking to you / Let's keep in touch / Have a nice day）の層が決定的に薄い。日本語では別れの挨拶がむしろ厚い（「それでは失礼します」）のに英語で出てこないのは、機能が同じでも表現が一対一で写らず、英語側の閉じる定型を別個の語彙として持っていないためである。カタログでは開始・維持・終了を三点セットで示し、とりわけ終了の定型を厚くする。",
"【点検総括と語彙裁定】 書面フォーマル一段（判断(o)）は非適用 ── 書面系列は648（A1）・682（A2）で消え、Correspondence がB2帯まで伸びない。精緻化条件「Correspondence系列がB2帯まで伸びる行為でのみ現れる」の不成立側と整合し、これで条件は3値で判別的に働く（伸びる→現れる：感謝詫び632・授受633・苦情628／伸びない→現れない：挨拶・意見表明）。語彙裁定（判断(s)の枠内、CEFRカタログ4）：greetings（648・A1行）＝絵葉書定型 Greetings from X! の不可分の一部として保持／madam（444・A2行）＝呼びかけ定型 Excuse me, madam の一部として保持（苦情638の Dear Sir or Madam と同語・同理由）。固有名詞（Kenji/Aya/Kyoto/Tanaka）は実例の登場人物として正当。oh/goodbye/congratulations/congrats はCEFR-J未収録の間投詞・定型として allowlist 裁定済み（判断(s)-2）。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "453": ["basic, formulaic expressions"],
    "455": ["in a simple way"],
    "451": ["basic greeting and leave-taking expressions"],
    "452": [],
    "444": ["simple, everyday, polite forms"],
    "438": [],
    "686": ["simple online greetings", "using basic formulaic expressions and emoticons"],
    "648": ["short, simple"],
    "682": ["basic social communication"],
}


# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "453": ["言語運用の全般的範囲", "流暢さ"],
    "455": ["言語運用の全般的範囲"],
    "451": ["社会言語的適切さ"],
    "452": [],
    "444": ["社会言語的適切さ"],
    "438": ["社会言語的適切さ"],
    "686": ["言語運用の全般的範囲"],
    "648": ["言語運用の全般的範囲"],
    "682": ["社会言語的適切さ", "言語運用の全般的範囲"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "452": "人の調子を尋ね、知らせに反応する",
}


def build(root="."):
    desc = json.load(open(os.path.join(root, "data/descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(root, "data/working_translations_1224.json"), encoding="utf-8"))
    rows = []
    for no, mode, ex, scene, hw, l1, delta in R:
        d = desc[str(no)]
        rows.append({"mode": mode, "level": d["level"], "no": no, "en": d["en"],
                     "jp": tr[str(no)], "exponents": ex, "場面": scene,
                     "l1": l1, "delta": delta})
    return {'挨拶・別れ・安否': {"title": TITLE, "scope": SCOPE, "type": TYPE_,
                      "essence": ESSENCE, "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED, "rows": rows, "discussion": DISCUSSION}}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    data = build(root)
    out = os.path.join(here, 'catalog_greeting.json')
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    rows = data['挨拶・別れ・安否']["rows"]
    assert len(rows) == 9, f"行数不一致: {len(rows)}"
    assert len(DISCUSSION) == 5, "DISCUSSION段落数不一致"
    print(f"catalog_greeting.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}＋書面{sum(1 for r in rows if r['mode']=='書面')}）")
