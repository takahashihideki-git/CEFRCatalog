#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第3柱（受容）第一号範型：Understanding as a member of a live audience 18件の全数シート。

CEFRカタログ32で初版（判断(bp)）、CEFRカタログ34で『受容の課題』（判断(br)）に従って掛け直し（判断(bs)）。
- シート＝スケール（mode一様＝「聞く」）。章＝スケール（11章＝受容10＋対話者の理解）
- 列10は不変。第3柱での読み替え：
    exponents … 一要素＝二行以上。話し手のラベル（Guide / Presenter / Lecturer / Speaker）に続けて聞こえる言葉、最後に You: （分かったしるし）。
                 しるしは丸括弧の行動描写＝自分のための理解（次にすること・一言の反応・確かめの問い）。
                 他者へ伝える形（要約して渡す・ノートを取る）は第4柱（仲介）の段なので使わない。
                 例文は l1 の欄を演じるように作る（欄→例文の順。例文から欄を起こさない）。
    出会うもの … 「聞くもの」＝話の種類と、その作り（記述文の条件句＝入力の側の手加減を含む）
    分かること … 「分かること」＝求められる層（『受容の課題』の七層）と、その段でその層を求めることの意味
    l1        … 「日本語話者の落とし穴」＝その段の層で日本語話者が外す形。判定は執筆要綱・規律6-1受容版の五条件（源の領域が指せる／層に見合い条件を打ち消さない／例文を消しても成り立つ／本書の前提なしで読める／『受容の課題』§5に書かれた要因に拠る＝判断(bt)）。カタログ34第二便で §5 に拠らない6欄（47・44・45・41・39・35）を空欄に戻した
    delta     … 前の段から。柱間の対（聴衆への講演）と柱内の対（読む側）は散文で先に記録（判断(ai)③）
- **四欄（出会うもの・分かること・l1・delta ── 列名は判断(dq)）は書物の本文として書く**（読者語彙。帳簿語＝受容・条件の弧・区分名は出さない）。範型章はこの四欄を無改変で転写する ── 第1部・第2部の「帳簿は圧縮句、書物で書き直す」二段構えを第3部では取らない（判断(bs)）
- 梯子＝条件の解除の一本（CONDITION、完全分割、語彙はスケールごと）。深さ＝七層（DEPTH、完全分割、語彙は七層で固定＝正準は『受容の課題』§2）。糸は立てない
- 質フラグ相当：なし（受容に技法・資源行はない）
- 語彙裁定（判断(s)）：例文は入力（話し手の言葉）と、しるしのうち英語で書いた部分を照合対象とする。日本語で書いたしるし（行動）は照合外。
  allowlist：president（A2・原文語）、empirical（B2+・学術語）、faffing・upshot・kernel・latency・reordering（C2・原文が要求する口語・術語）。No.49の Rathaus は固有名（チェッカーの照合外）で、欄〔一語への固執〕を演じる
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SCALE = "Understanding as a member of a live audience"
ACT = "聴衆として聞く（第3柱：Understanding as a member of a live audience）"
MODE = "聞く"

# 『受容の課題』§2 の七層（正準の語彙。DEPTH のキーはこの集合に含まれなければならない）
SEVEN_LAYERS = ["形", "命題", "筋", "要点", "全体", "含意", "立場"]

# レベル順→No昇順（表示順の正準）
ORDER = [49, 47, 48, 46, 43, 44, 45, 41, 42, 38, 39, 40, 36, 37, 35, 32, 33, 34]

# 条件（入力の側の手加減。行ごとに一つ、完全分割。語彙はスケールごと）
CONDITION = {
    "予測できる場で、図を添えて、ゆっくり":        [49, 47, 48, 46],      # 間・繰り返し・視覚のサポート・予測できる状況
    "明快な標準語": [43, 44, 45, 41, 42, 38],  # はっきり発音された標準語か馴染みのある地域の方言やアクセント、構成の明確さ
    "標準語":      [39, 37],              # 標準語か馴染みのある地域の方言やアクセント（速さ・構成の但し書きは消える）
    "込み入った講演と討論":    [40, 36, 35],          # 入力の側の但し書きが消える
    "逆境":        [32, 33, 34],          # 口語・地域的用法・術語／非明示／冗談 ── 条件が逆向きに付く
}

# 条件の区分が、『受容の課題』§4「手加減はどの層のコストを下げるか」の表のどの行を
# 実現しているか（判断(dd)、矢印 設計文書→帳簿）。値は§4の表の行名から選ぶ ──
# tools/trace_check.py が表を読んで enum として照合し、下げる層も§4から導く。
# 区分名は帳簿の名（読者には出ない。章では見取り図と段の「読むもの」が引き受ける）で、
# 手加減はその区分が実際に何を支えているか。**名と手加減が食い違う区分は、名が
# 載せ物・物・内容を取っている** ── 判断(cj)根拠(b)が散文で書いていた矢印をデータにした。
CONDITION_SUPPORT = {
    "予測できる場で、図を添えて、ゆっくり":     ["絵・写真・図", "ゆっくり・明瞭・間・繰り返し（聞く）", "予測できる状況・型"],
    "明快な標準語": ["明示された構成・標識", "標準語か馴染みのある地域の方言やアクセント（聞く）"],
    "標準語":    ["標準語か馴染みのある地域の方言やアクセント（聞く）"],
    "込み入った講演と討論":   ["条件なし"],
    "逆境":     ["逆境"],
}

# 落とし穴の欄が『受容の課題』§5のどの節の要因に拠っているか（判断(dg)、矢印 設計文書→帳簿）。
# 現行仕様・第3部§2の三行方式の②＝毎便書かれて申し送りと一緒に捨てられていた宣言を、
# データとして残す。キーは No.（文字列）、値は §5.1〜§5.6。欄のある行だけを持ち、
# 空欄の行は持たない。tools/trace_check.py の検査Dが§5の節見出しを読んで照合する。
L1_SOURCE = {
    "49": "§5.6",
    "48": "§5.2",
    "46": "§5.2",
    "43": "§5.3",
    "42": "§5.3",
    "38": "§5.3",
    "40": "§5.5",
    "37": "§5.5",
    "32": "§5.2",
    "33": "§5.5",
}

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)、矢印 原典→帳簿／書物）。
# 規律5と CLAUDE.md 観点⑥の指差し（段ごとに原文の限定句を列挙し、見出し・場面・段の
# 位置のいずれかに残っているかを確かめる）を、毎便捨てずにデータで残す。キーは No.
# （文字列）、値は en の部分文字列の列。限定句のない行は空リストを持つ（欄の有無では
# なく全行が対象）。tools/trace_check.py の検査Eが部分文字列であることを照合する ──
# en が変われば落ちる。標語・見出しが原文より狭くなる事故（No.547「飲み物を、一言で」
# ＝*food and drink* の脱落）に対応する。句が残っているかの判定は人が読む。
ORIGINAL_LIMITS = {
    "49": ["in outline", "very simple", "a predictable situation", "provided the delivery is very slow and clear and that there are long pauses from time to time"],
    "47": ["very simple, well-structured", "provided it is illustrated with slides, concrete examples or diagrams, it is delivered slowly and clearly with repetition, and the topic is familiar"],
    "48": ["the outline of", "simple", "a predictable situation"],
    "46": ["the general outline of", "a familiar or predictable topic", "where the message is expressed slowly and clearly in simple language and there is visual support"],
    "43": ["in outline", "straightforward short", "familiar topics", "provided these are delivered in clearly articulated standard language or a familiar variety"],
    "44": ["straightforward", "with visual support", "within their field"],
    "45": ["the main points of", "straightforward", "provided the delivery is clear and relatively slow"],
    "41": ["within their own field", "provided the subject matter is familiar and the presentation straightforward and clearly structured"],
    "42": ["standard lectures on familiar subjects", "provided these are delivered in clearly articulated standard language or a familiar variety"],
    "38": ["clearly articulated", "provided the topic is reasonably familiar"],
    "39": ["provided the lecture or talk is delivered in standard language or a familiar variety"],
    "40": [],
    "36": ["the essentials of", "propositionally and linguistically complex"],
    "37": ["topics that are of current interest or that relate to their specialised field", "provided the talk is delivered in standard language or a familiar variety"],
    "35": ["most", "with relative ease"],
    "32": ["employing colloquialism, regional usage or unfamiliar terminology"],
    "33": ["when links or implications are not made explicit"],
    "34": [],
}

# 区分名の判定（判断(di)、機構は判断(de)）── 二問の答えと判定をデータで残す。
# キーは区分名なので、**改名すると判定が外れて検査Fが落ちる**（判定の入力が変わったら
# 判定は無効、という機構の核。指紋を持たせる必要がない）。値は三つのキー ──
# Q1＝前の段を知らない読者が読んで何が分かるか、Q2＝原文のどこにあるか、判定。
# 判定は「体験／構造の語り／言い足りない／事実の誤り」の四つ（判断(de)）。
# 立てたのは検品係なので、二人目の判定者は Hideki（判断(de)④の形）。
NAME_VERDICT = {
    "予測できる場で、図を添えて、ゆっくり": {"Q1": "見学や実演のような先の読める場で、図を添えてゆっくり話される席", "Q2": "*a predictable situation like a guided tour*（49）・*illustrated with slides, concrete examples or diagrams*（47）", "判定": "体験"},
    "明快な標準語": {"Q1": "はっきりした標準語の講演", "Q2": "*clearly articulated standard language or a familiar variety*（43・42）", "判定": "体験"},
    "標準語": {"Q1": "標準語でさえあればよい講演", "Q2": "*standard language or a familiar variety*（39・37）", "判定": "体験"},
    "込み入った講演と討論": {"Q1": "中身の濃い講演・討論の席（視点と事実がからまっている）", "Q2": "*propositionally and linguistically complex*（36）・*lectures, discussions and debates*（35）", "判定": "体験"},
    "逆境": {"Q1": "口語・方言・術語が混じり、含みが明示されない話に出会うこと", "Q2": "*employing colloquialism, regional usage or unfamiliar terminology*（32）", "判定": "体験"},
}

# 落とし穴の源の出どころ（判断(di)）── 「記録」＝判断の記録と『受容の課題』§5本文から
# 機械で復元したもの、「引き直し」＝検品係が欄の文面から§5へ引いたもので独立の再判定を
# 受けていた ── **カタログ51で Hideki の再判定を受け、39件すべて判定どおりと裁定**
# （§5.2〔訳読の転移〕と§5.6〔聞く側固有〕の境の10件を示した。残り29件は欄の文面が要因を
# そのまま名指していて迷いがない）。出どころは「どこから来たか」なので裁定の状態は混ぜない。
# 検査Gが enum と欄との一致を見る。
L1_SOURCE_ORIGIN = {
    "49": "引き直し",
    "48": "引き直し",
    "46": "引き直し",
    "43": "引き直し",
    "42": "引き直し",
    "38": "引き直し",
    "40": "引き直し",
    "37": "引き直し",
    "32": "引き直し",
    "33": "引き直し",
}
# 深さ＝七層（行ごとに一つ、完全分割。『受容の課題』§6.1 の再割付）
DEPTH = {
    "形":   [],
    "命題": [],
    "筋":   [49, 47, 48, 46, 43, 44, 41, 38],
    "要点": [45, 42, 39, 36],
    "全体": [35, 32],
    "含意": [33, 34],
    "立場": [40, 37],
}

R = {  # no -> (exponents, 出会うもの=聞くもの, 分かること, l1=落とし穴, delta=前の段から)
49: (
 ["Guide: This is the old town. … Very old. … Here is the Rathaus. … It is very old, too. … Now we go to the river.\nYou: （聞き慣れない名に引っかかっても、間のあいだに「次は川」と待ち受け、ついて行く。）",
  "Guide: We start at half past ten. … Half past ten. … We finish at one. … We meet here at one.\nYou: （集合は一時、と時計を見て確かめる。）"],
 "ガイドツアーのように、何が語られるか予測できる場面での説明。案内役は非常にゆっくり、はっきり、ところどころ長い間を置いて話す。言葉はごく簡単で、一つの文が一つのことを言う。",
 "筋 ── 何の話で、次に何をするか。文と文のつながりを拾い、「旧市街の話をして、いま川へ向かう」という流れが分かればよい。文のなかの一語一語の確実な理解は求められていない。",
 "聞き取れなかった一語に固執してしまうあまり、ゆっくりと間を置いて話してもらうことでできたせっかくの時間を、次の言葉を予測するために使うことができない。",
 "聞く側の梯子の起点。入力の側が全部の手加減をしている（速さ・明瞭さ・間・状況の予測可能性）。語る側では「聴衆への講演」の章のNo.314（ごく短い準備済みテキストの送達）がA1の同じ場面に立つ ── 向こうは原稿を読み上げ、こちらは間を頼りにその筋を受け取る。",
),
47: (
 ["Presenter: Today, my topic is my school. [slide: a photo] This is my school. It is in Nagoya. [slide: a map] It is near the station. Near the station. We have three hundred students. Three hundred.\nYou: （「今日の話題は学校」の一文で枠を取り、写真と地図で場所、繰り返しで人数の三百を受け取る。）"],
 "授業や集まりでの、ごく簡単でよく構成された発表や実演。話題は身近で、スライド・具体例・図が添えられ、話し手はゆっくり明瞭に、要所を繰り返しながら進める。",
 "筋 ── 話題が何で、それがどう進むか（学校の話→場所→人数）。よく構成された発表では、話題の宣言と項目の順序がそのまま筋になる。",
 "",
 "ガイドツアーの筋（No.49）から、発表を「追う」へ。間と繰り返しに加えて視覚的なサポートが入り、話し手の側の構成（よく構成された）が初めて条件に書かれる。語る側では「聴衆への講演」の章のNo.312（身近な主題の短い練習済み発表）が同じA2に立ち、この行はその聞き手の側である。",
),
48: (
 ["Guide: This is where the President lives. The house is white. It has one hundred rooms. Now look at the garden. It is very big.\nYou: （白い家・百の部屋・大きな庭、と言われた順に受け取り、庭へ目を移す。）",
  "Guide: This bridge is very old. It is from 1900. Cars cannot go here. Only people.\nYou: （車は通れないと分かり、歩いて渡る。）"],
 "ガイドツアーのような予測できる状況で案内役が与える、簡単な情報。No.49と同じ場面だが、非常にゆっくり・長い間の但し書きはなく、普通の案内の速さで続く。",
 "筋 ── 目の前のものについて何が言われ、次に何が続くか。情報は簡単で、状況が次を予測させる。",
 "一文を日本語の語順に組み替え終えてから次へ進む聞き方のため、間が置かれなくなると、組み替えているあいだに次の文が過ぎ、どの一言がどれの説明だったかの並びを失う。",
 "No.49と同じ場面で、条件が一つ減る ── 非常にゆっくり・長い間の但し書きが落ち、「予測できる状況」だけが残る。層は筋のまま。",
),
46: (
 ["Presenter: Good morning. I will show you how to use this app. [slide] First, open the app. Second, choose your language. [slide: three flags] Third, touch Start. That’s all. Any questions?\nYou: （配布資料は手順の確認にだけ使い、話し手の First・Second・Third について行って Start を押す。）"],
 "身近で予測できる話題の実演や発表。簡単な言葉で、ゆっくり明瞭に進み、スライドや配布資料が手元にある。No.47にあった繰り返しはない。",
 "筋 ── 実演が何をするためのもので、手順がどう並ぶか。手順の列挙が筋の骨になり、配布資料がそれを支える。",
 "聞くことより、英文を読んで日本語にすることに親しんできたため、手元に配布資料があると注意がそちらへ寄り、資料を読み進めているあいだに音声が先へ行って、話し手がいまどの手順にいるかを見失う。",
 "発表を「追う」（No.47）から「概略を追う」へ。繰り返しのサポートが落ち、視覚的なサポート（スライド・配布資料）と簡単な言葉で補う。",
),
43: (
 ["Speaker: Our town should make a simple recycling guide. Why? We have three problems. First, people don’t separate plastic and paper. Second, the bins are too small. Third, nobody knows the rules. So, a guide. Thank you.\nYou: （冒頭の一文を話の結論として受け取り、三つの問題をその理由と聞く。）"],
 "身近な話題についての、率直な短い講演。話し手ははっきり発音された標準語か、馴染みのある地域の方言やアクセントで話す。ゆっくりの但し書きはもうない。",
 "筋 ── 話し手が何を言いたくて、それをどう支えているか。短い講演の骨組み（言いたいこと一つと理由三つ）が拾えればよい。",
 "話は経緯があって結論に至る、という順で待つため、最初に言われた言いたいことを前置きとして聞き、そのあとの三つの問題を結論へ向かう経緯として聞きながら、最後に来るはずの結論を待ち続けて、骨組みを取り損ねる。",
 "ここで条件の種類が変わる。No.46までは速さとサポート（ゆっくり・間・視覚）が条件だったが、この段から先は言葉の種類（標準語か、馴染みのある地域の方言やアクセント）と話の構成が条件になり、速さの但し書きは、同じ級の一人語り（No.45）の「比較的ゆっくり」を残して戻らない。語る側の「聴衆への講演」の章のNo.308（身近な話題の準備済み発表）がB1の対で、向こうが「たいてい難なく追える程度に明確に」話すことの、聞き手の側のCan-Do記述文がこの行である。",
),
44: (
 ["Presenter: This is our new printer. [slide] It prints both sides. That means, two pages on one sheet. [slide] And it is fast: thirty pages a minute. Let me show you. … See? Thirty pages.\nYou: （「両面」の言い換えを同じことの説明と受け取り、一分三十枚の数を資料で確かめる。）"],
 "自分の専門の話題や製品についての、会議発表や実演。スライドや配布資料があり、専門の語には説明が添えられる。",
 "筋 ── 製品の何がどう説明されているか。添えられる説明を、その語の説明として受け取りながら進む。",
 "",
 "No.43と同級で、場面が仕事の会議へ移る。身近な話題の代わりに「自分の専門」が条件になり、視覚的なサポートが戻る。分野の知識が言葉のサポートの代わりをする段。",
),
45: (
 ["Guide: On your left, you can see the market. It is open every day except Monday. The best time is the morning, before ten. In the afternoon, many shops close. The fish is very good here.\nYou: （月曜は休み、朝十時前が良い、と途中に差し挟まれた但し書きを要点として拾い、翌朝の予定に入れる。）"],
 "ガイドツアーのような率直な一人語り。話し手は明瞭に、比較的ゆっくり話す。",
 "要点 ── 語られたことのうち、自分が必要とするのは何か。筋を追うのではなく、使える情報（休みの日・良い時間）を描写から選り分ける。",
 "",
 "ガイドツアーの三段目（No.49→48→45）。筋から要点へ層が一つ上がり、条件は「明瞭で比較的ゆっくり」まで緩む。",
),
41: (
 ["Lecturer: Today’s lecture has three parts: what a market is, how prices change, and some problems. A market is a place where people buy and sell. Prices come from people buying and selling. Now, how do prices change? When many people want one thing, …\nYou: （三部構成を聞き取り、締めの一言がなくても「さて、どう変わるか」の宣言で第二部に入ったと気づいて追う。）"],
 "自分の専門の講義や講演。主題は身近で、提示は平明、構成は明確に示される。",
 "筋 ── 講義がいくつの部からなり、いまどの部にいるか。構成の明確さが、速さや言葉の種類のサポートの代わりになる。",
 "",
 "率直な短い講演（No.43）から、自分の専門の講義へ。分野の知識（No.44）と構成の明確さ（No.47）が、速さのサポートの代わりに条件として残る。語る側では「聴衆への講演」の章のNo.307（類似点と相違点を概説する準備済み発表）が同級に立つ。",
),
42: (
 ["Lecturer: The main point is this: cities need more trees. Now, some details. In Tokyo, for example, trees lower the temperature by two degrees. In Osaka, the number is similar. But the main point stays the same: more trees, cooler cities.\nYou: （主張は「木を増やせ」、東京と大阪の数字はその裏づけ、と分けて聞く。）"],
 "身近な主題の標準的な講義。はっきり発音された標準語か、馴染みのある地域の方言やアクセントで話される。",
 "要点 ── 何が主で何が従か。主要なアイディアと、それを裏づける詳細を区別する。",
 "具体例を積み重ねることがそのまま主張になる、という日本語の話の型で待つため、例が主張を支える側に置かれていても、例の一つ一つを主張と同格の「言いたいこと」として並べて受け取り、主と従の区別が立たない。",
 "No.41と同級で、層が筋から要点へ。区別の最初の形は主旨と裏づけで、以後No.39（主題と余談）へ続き、No.40（見解と事実）は立場の層へ出る。読む側では「知るために読む」の章のNo.156（明示された論証文の主要な結論を見分ける）が同じB1+に立ち、同じ区別を文字で行う。",
),
38: (
 ["Lecturer: Some people say remote work lowers productivity. The data say otherwise. If we compare 2019 and 2023, output per worker rose. Granted, some teams struggled. But overall, the effect was positive, and the reason is simple: fewer interruptions.\nYou: （「確かに苦労したチームもあった」は認めた部分、主張は「全体では効果あり」、と論の向きを追う。）"],
 "明快に話された講義。話題はある程度身近。構成の明確さの但し書きはない。",
 "筋 ── 複雑な論の筋道。反論の提示、データ、相手の言い分をいったん認める一言、結論、理由、という折れ曲がりを見失わない。",
 "相手の言い分をいったん認める一言が、「確かに〜ではあるが」のように譲歩と分かる形で始まらず、主張と同じ言い切りの形で置かれる言い方に慣れていないため、認めた一言を話し手自身の立場と受け取り、そのあと戻ってくる主張とのあいだで論の向きを見失う。",
 "区別（No.42）の上に、論の筋道の複雑さが乗る。条件は明快さだけで、構成の明確さ（No.41）の但し書きは落ちる ── 構成が明快でなくても筋を追う。語る側の「聴衆への講演」の章のNo.305（賛否の理由と選択肢の利点・欠点を挙げる発表）がB2の対で、向こうが組み立てる論を、こちらは折れ目ごとに追う。",
),
39: (
 ["Lecturer: Our topic is water use in cities. By the way, I grew up in a town with no running water until I was ten. Anyway. Water use has doubled since 1980, and the main reason is not population but lifestyle.\nYou: （思い出話を余談と聞き分け、一言で本題に戻ったところを逃さない。）"],
 "講義や講演。標準語か、馴染みのある地域の方言やアクセントで話される。明快さの但し書きはない。",
 "要点 ── 何が主題で、何が脇道か。話し手が本筋から離れたことと、戻ったことを、話の流れのなかで見分ける。",
 "",
 "区別の第二の形。No.42の主旨と裏づけの区別が、主題と余談の区別へ広がる。条件は言葉の種類だけになる。",
),
40: (
 ["Speaker: Last year the city spent twelve million on the new stadium. Attendance was up fifteen per cent. Now, I’d argue the money would have been better spent on schools. That’s my view, of course.\nYou: （支出額と来場者数は事実、「学校に使うべきだった」は話し手の見解、と分けて聞く。）"],
 "講演のなかで、話し手自身の見解と、報告される事実が混じる。条件の但し書きはない。",
 "立場 ── どれが話し手の見解で、どれが事実の報告か。言われたことの中身ではなく、話し手がそれをどういう資格で言っているかを聞き分ける。",
 "「〜と思われる」「〜と考えられる」が日本語では個人の見解ではなく客観的な書き方として使われるため、話し手が自分の見解だと一人称で断って述べる言い方を、事実の控えめな言い方として聞き、見解の印と受け取らない。",
 "区別の第三の形だが、層が変わる。主旨と裏づけ（No.42）、主題と余談（No.39）は話の構造の区別で、ここでは話し手の立場を見る。読む側では「知るために読む」の章のNo.152（事実の提供と説得の文章を見分ける）が同じB2に立つ。",
),
36: (
 ["Lecturer: The framework rests on three assumptions, each of which has been contested in the recent literature. I will set out the first two briefly and spend most of the time on the third, since that is where the empirical evidence is weakest.\nYou: （三つの前提のうち第三が本題、と要点をつかみ、第三の部分で集中して聞く。）"],
 "学術的・職業的な講義・講演・報告。内容も言葉も複雑で、条件の但し書きはない。",
 "要点 ── 複雑な提示のなかで、本題がどこにあるか。No.45の要点が率直な一人語りから拾うものだったのに対し、ここでは込み入った構成から本題の所在をつかむ。",
 "",
 "条件が消え、入力の複雑さが行の主語になる。語る側では「聴衆への講演」の章のNo.303（重要な点を強調し詳細で裏づけた体系的な発表）がB2+の対で、向こうの「強調」をこちらは「要点」として受け取る。",
),
37: (
 ["Speaker: My position on the new tax is simple: it will hurt small shops more than large ones, and the government knows this. I’m not saying the tax is wrong in principle. I’m saying the timing is wrong.\nYou: （原則には反対していない、という言葉を前置きでなく言葉どおりに受け取り、時期への反対として見解の輪郭をつかむ。）"],
 "時事的な話題、または自分の専門分野に関わる話題について、話し手が見解を表明する講演。標準語か、馴染みのある地域の方言やアクセントで話される。",
 "立場 ── 見解の中身。No.40が見解と事実を分けるところまでだったのに対し、ここでは話し手が何に反対し、何には反対しないか、その輪郭まで理解する。",
 "日本語の「〜はよいと思うのですが」が本心の反対を薄める前置きとして使われるため、原則には反対しないと明言した部分を建前と聞き、話し手の見解を実際より広い反対として受け取る。",
 "見解を事実と区別する（No.40）段から、見解そのものを理解する段へ。",
),
35: (
 ["Speaker A: —so if we accept the premise, then the conclusion follows, doesn’t it?\nSpeaker B: Not necessarily. You’re assuming the sample is representative.\nSpeaker A: Fair point, but—\nYou: （講演のあとの討論で、言葉の途中で切り返されても発言の替わり目を追い、前提への反論が出た瞬間に論点が移ったと分かる。）"],
 "たいていの講義・討議・討論。条件の但し書きはなく、話し手は一人とは限らない。",
 "全体 ── 講義でも討論でも、言われたことの大半が、労力をかけずに頭に入り、話の全体像がつかめる。追うこと自体に力が要らない。",
 "",
 "労力の消滅。追う（No.38）が、講義だけでなく討議・討論まで広がり、「比較的容易に」が付く。語る側の「聴衆への講演」の章のNo.302（不規則な発言をほとんど苦もなく処理する）が同じC1に立ち、向こうの「苦もなく」とこちらの「容易に」が対になる。",
),
32: (
 ["Lecturer: Right, so the kernel’s got this scheduler, yeah, and it’s basically faffing about with priorities—sorry, that’s a Britishism—it’s reordering tasks, and the upshot is latency drops.\nYou: （知らない言い回しで止まらず、言い直しと前後から見当をつけて、話の全体を手放さない。）"],
 "専門的な講義やプレゼンテーション。話し手は口語の言い回し、地域的な用法、聞き手に馴染みのない術語を、言い換えずに使う。",
 "全体 ── 知らない語や言い回しが混じっても、話の全体像を手放さない。語の穴を前後から埋めながら進む。",
 "一語ずつ意味を確定してから先へ進む訳読の習慣のため、知らない術語や口語の言い回しに出会うたびにそこで止まり、前後から見当をつけて先へ進むことができず、言われたことの全体が組み上がらない。",
 "但し書きの列の終わり。No.35で但し書きが消えたあと、C2では但し書きの形が「〜であれば」から「〜であっても」に変わる ── 口語・地域的用法・術語を使っていても、という理解を妨げる側の条件の下で追える。語る側では「聴衆への講演」の章のNo.297（話題に馴染みのない聞き手に複雑な話題を提示する）が対で、向こうは聞き手の不慣れを引き受け、こちらは話し手の癖を引き受ける。",
),
33: (
 ["Presenter: The first design was solid—if a little heavy in places. What you see today is the second one.\nYou: （前の設計は褒められていない、重さが問題だった、と言われていないことを補う。）"],
 "講演のなかで、話し手が文と文のつながりや、言いたいことの含みを、言葉にしない。",
 "含意 ── 言われていないことを、言われたことから適切に補う。ここまでの段が言われたことの理解だったのに対し、言外へ出る。",
 "肯定の言葉に軽い但し書きを添えるだけで批判を含ませる言い方を、但し書きつきの褒め言葉として聞いてしまい、含まれた批判を取り損ねる。",
 "追う（No.32）から推論へ。言われたことの理解が、言われていないことの理解へ進む。読む側では「知るために読む」の章のNo.147（複雑な報告や記事の細かい点と含意）が同じC2に立つ。",
),
34: (
 ["Presenter: Our budget this year is, as you can see, generous. [slide: a tiny number] I’ll pause for applause.\nYou: （皮肉の冗談に、場の笑いと同じ瞬間に笑う。）"],
 "プレゼンテーションのなかで、話し手が冗談を言い、何かをほのめかす。",
 "含意 ── 字義ではなく、なぜそう言ったか。冗談の落ちと、ほのめかしの指す先をつかむ。",
 "",
 "推論（No.33）の最上段。含意の理解が、冗談の意図の理解まで届く。聴衆の側の梯子はここで終わり、「分かる」の形は最後まで崩れない ── 語る側の最上段（No.297・298）が聞き手の側から書かれているのに対して、聞く側の最上段は話し手の側の癖と意図で書かれている。",
),
}

DISCUSSION = [
    # 1 梯子
    "聞く側の梯子は、学習者が何をするかではなく、入力の側が何を手加減するかに宿る。本スケール18行の条件句を並べると一本の列になる ── 支え（非常にゆっくり・間・繰り返し・視覚・予測できる状況：No.49/47/48/46）→ 明快な標準語か馴染みのある地域の方言やアクセント（No.43/44/45/41/42/38）→ 標準語か馴染みのある地域の方言やアクセントだけ（No.39/37）→ 但し書きの消滅（No.40/36/35）→ 逆境（口語・地域的用法・術語／非明示／冗談：No.32/33/34）。深さは『受容の課題』の七層で引く ── 筋（49/47/48/46/43/44/41/38の8段）・要点（45/42/39/36の4段）・全体（35/32）・含意（33/34）・立場（40/37）。層は級に対して単調でない：筋はA1からB2まで八段にわたり、要点はB1からB2+に散り、立場（B2・B2+）は含意（C2）より先に現れる。段を決めるのは条件、層は段の中身 ── 第1部の管理課題、第2部の組み立ての複雑化に続く、第三の梯子の宿り方。形（層1）と命題（層2）の段がないのは、講義・講演という場面が最初から文の連なりを前提にしているためで、同じ聞く側でも告知と指示には層2が立つ。",
    # 2 語る側との対
    "本スケールは「聴衆への講演」（Addressing audiences、第2柱、18行）の裏面である。同級の対が八つ立つ ── 49↔314（A1・ごく短い準備済みテキスト）、47↔312（A2・短い練習済み発表）、43↔308（B1・準備済みの率直な発表）、41↔307（B1+・自分の専門の身近な話題の、構成の明確な講義／類似点と相違点を概説する準備済み発表）、38↔305（B2・賛否と利点欠点の論）、36↔303（B2+・強調と裏づけ）、35↔302（C1・苦もなく）、32↔297（C2・馴染みのない聞き手／馴染みのない用法）。向こうの段が「聞き手にとって明確に」「聞き手が追えるように」と聞き手を基準に書かれ、こちらの段が「話し手がゆっくり明瞭なら」と話し手を基準に書かれる ── 同じ場面を両側から書いた対で、柱間対（判断(ai)の種類）に当たる。向こうの質問を受ける梯子（313→298）にはこちらに対応する段がなく、聞き手が質問する側はやりとり（明確化・繰り返しの要求）の帳簿にある。この八つは参照台帳（crossrefs.json）の柱間対として収載されている（判断(bu)）。",
    # 3 読む側との対
    "同じ層の理解は読む側「知るために読む」にも同級で立つ ── 42↔156（B1+・要点：主旨と裏づけ／主要な結論）、40↔152（B2・立場：見解と事実）、33↔147（C2・含意）。聞く↔読むの対は文言を共有せず（原文の類似度では拾えない）、層と課題の一致で読む。条件の列は聞くと読むで形が違う ── 読む側の手加減は速さや明瞭さでなく、読み返す時間（No.159、B1）・辞書（No.150、B2+）・紙面の作りで、聞く側の「ゆっくり・間」に当たるサポートが文字では最初から与えられている。聞く側では言葉の種類（標準語か馴染みのある地域の方言やアクセント）の但し書きがB2+（No.37）まで残り、話し手の側の手加減が外れきるのはC1（No.35）である。読む側では言葉の簡単さの但し書きがB1で外れ、代わりに読み手が自分で取る手加減（読み返し・辞書）がB2+まで残る。",
    # 4 落とし穴の転換
    "日本語話者の落とし穴は、日本語の何をそのまま英語の話に当てて聞いてしまうかで見ると三種類に分かれ、梯子の上下で割合が入れ替わる。一つは聞き方そのもの ── 一語に固執する（No.49）、一文を日本語の語順に組み替えてから次へ進む（48）、手元の文字に注意が寄る（46）、知らない語で止まって全体像を手放す（32）。二つめは話の型 ── 結論を最後に置く型で待って冒頭の主張を前置きと聞く（43）、例の列挙から主張を組み立てようとして主と従の区別が立たない（42）、相手の言い分をいったん認めてから戻る主張との間で向きを見失う（38）。三つめは話し手の立場と含み ── 自分の見解だと一人称で断る言い方を控えめな事実と聞く（40）、明言を建前と聞く（37）、褒め言葉の形の批判（33）。聞き方の穴はサポートのある下の段に、型の穴は言葉の種類と構成が条件になる段に、立場と含みの穴は但し書きが減る上の段に多いが、境目は級ではない。やりとりする言葉や語る・書き上げる言葉の章のように上の級で穴が消えるのではなく、穴の種類が聞き方から型へ、型から含みへと移っていく。\n\n穴のない段は八つあり、理由は三つに分かれる。難しさが入力の複雑さそのものにあって、日本語話者だけが外す形のない段（36）。何が冗談かという前提の差で外すが、その差は日本語からの持ち込みとして指せない段（34）。そして、日本語話者に固有の持ち込みの形が確かめられない段（47・44・45・41・39・35）── 構成された発表を追う、添えられる説明を受け取る、一人語りから必要となる情報を拾う、部の替わり目に気づく、余談を聞き分ける、討論を追う、のどれにも、日本語の構えが特に邪魔をする形は見当たらない。穴のない段が上の級に集まらず、A2からC2まで散っていることも、穴が級とともに消えるのではないことの現れである。",
    # 5 何がこの梯子を測るか
    "語る側の梯子を測る質の軸（一貫性・流暢さ・正確さ）は、聞く側には直接当たらない ── 聞き手は何も産出せず、「分かる」の形は最後まで崩れない。この梯子を測るものさしは二つで、どちらも入力の側にある。一つは条件 ── どれだけの手加減の下で、という但し書きの数と向き。もう一つは層 ── 分かることが、筋か、要点か、全体像か、含意か、立場か。段を上がるとは、但し書きが減りながら、求められる層が上がることだが、二つは一対一でなく、同じ層（筋）がサポートつきのA1から明快な講義のB2まで八段にわたる。だからこの章では、ある段が自分にできるかどうかを、「どんな話なら」と「どこまで分かれば」の二つで確かめる。上端が「含意」で閉じるのは、言われていないことを補うには言われたことの全体が組み上がっていなければならず、その全体が複雑な入力に対して求められる段でしか記述文は含意を書かないからで、ここが聞く側の梯子の尽きる場所である。",
]


# 行ごとの評価軸（判断(dl)(dp)(dt)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 第3部の枚は評価軸の主軸を立てない。段を測るのは CONDITION（条件）と DEPTH（深さ）で、行に固有の理由があるときにだけ宣言する（判断(dt)）。
# 行の宣言のない行は空の列だけにする ──「評価軸の未適用」の器は第3部では置かない（restore.py が落とす。判断(dt)補遺1）。
# 理由は data/eval_axis_grounds.json が行ごと・軸ごとに持つ。
QUALITY_AXES = {
    "49": [],
    "47": [],
    "48": [],
    "46": [],
    "43": [],
    "44": [],
    "45": [],
    "41": [],
    "42": ["手がかりからの推測"],
    "38": ["手がかりからの推測"],
    "39": ["手がかりからの推測"],
    "40": [],
    "36": [],
    "37": [],
    "35": [],
    "32": ["社会言語的適切さ"],
    "33": ["手がかりからの推測"],
    "34": ["社会言語的適切さ"],
}


def build(root="."):
    desc = json.load(open(os.path.join(ROOT, "data", "descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(ROOT, "data", "working_translations_1224.json"), encoding="utf-8"))
    members = {int(no) for no, d in desc.items() if d.get("scale") == SCALE}
    assert members == set(ORDER), f"全数性不一致: {members ^ set(ORDER)}"
    assert len(ORDER) == 18
    for name, m in (("CONDITION", CONDITION), ("DEPTH", DEPTH)):
        tagged = [n for v in m.values() for n in v]
        assert sorted(tagged) == sorted(ORDER), f"{name}が完全分割でない"
    # 深さの語彙は七層で固定（『受容の課題』§6.1）
    assert list(DEPTH.keys()) == SEVEN_LAYERS, "DEPTHの語彙が七層でない"
    # 条件の列は級に対して単調（列の順に級が下がらない）
    order_lv = ["Pre-A1", "A1", "A2", "A2+", "B1", "B1+", "B2", "B2+", "C1", "C2"]
    arc = ["予測できる場で、図を添えて、ゆっくり", "明快な標準語", "標準語", "込み入った講演と討論", "逆境"]
    prev_min = -1
    for c in arc:
        lv = sorted(order_lv.index(desc[str(n)]["level"]) for n in CONDITION[c])
        assert lv[0] >= prev_min, f"条件の列が級順でない: {c}"  # 各区分の最下段が前の区分の最下段より下に来ない
        prev_min = lv[0]
    rows = []
    for no in ORDER:
        d = desc[str(no)]
        ex, scene, hw, l1, delta = R[no]
        rows.append({
            "mode": MODE, "level": d["level"], "no": no,
            "en": d["en"], "jp": tr[str(no)],
            "exponents": ex, "出会うもの": scene, "分かること": hw, "l1": l1, "delta": delta,
        })
    sheet = {
        "title": "聴衆として聞く（Understanding as a member of a live audience）── 第3柱第一号範型・全数シート",
        "scope": "全数（18件。聞く18 ── mode一様）",
        "type": "第3柱（受容）。梯子＝条件の解除の一本（予測できる場で、図を添えて、ゆっくり→明快な標準語→標準語→込み入った講演と討論→逆境）、深さ＝七層（『受容の課題』§2）は段の属性。糸は立てない。四欄（出会うもの〔書物の欄は「聞くもの」〕・分かること・l1・delta）は書物の本文そのもの（判断(bs)）。",
        "essence": "聞き手は最後まで「分かる」の形で書かれ、段を区切るのは入力の側の手加減である。支えから逆境までの条件の列が背骨、筋から含意までの層が段の中身。語る側（聴衆への講演）とは同級の対が八つ立ち、読む側（知るために読む）とは要点・立場・含意の段で同級に並ぶ。",
        "条件の手加減": CONDITION_SUPPORT,
        "落とし穴の源": L1_SOURCE,
        "原文の限定句": ORIGINAL_LIMITS,
        "区分名の判定": NAME_VERDICT,
        "落とし穴の源の出どころ": L1_SOURCE_ORIGIN,
        "評価軸": QUALITY_AXES,
        "axes": {"条件": CONDITION, "深さ": DEPTH},
        "rows": rows,
        "discussion": DISCUSSION,
    }
    return {ACT: sheet}


if __name__ == "__main__":
    out = build()
    path = os.path.join(HERE, "catalog_p3_audience.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sheet = out[ACT]
    from collections import Counter
    print(f"生成OK: {path}")
    print(f"行数: {len(sheet['rows'])} / DISCUSSION: {len(sheet['discussion'])}段落")
    print("レベル分布:", dict(Counter(r["level"] for r in sheet["rows"])))
    print("落とし穴欄:", sum(1 for r in sheet["rows"] if r["l1"]), "/ 空欄:", [r["no"] for r in sheet["rows"] if not r["l1"]])
