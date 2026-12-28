#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2柱（産出・談話構築）第二号範型：Creative writing 24件の全数シート。

CEFRカタログ8。判断(y)の様式（共通器10列＋DISCUSSION 5段落・シート＝スケール・
モード間並行対の二行保持＋相互参照）を踏襲し、糸の切り方は本スレッドの裁定（判断(z)予定）に従う：
- 主タグ6（自己提示2／静的描写5／語り9／感情・評価1／批評3／統合4）の完全分割
- 「創作」は糸でなく副次元（虚構が7行を貫く）
- 技法行3件（333/328/326）は糸を立てず質フラグ＋既存糸に係留（(y)(b)フラグ方式の初適用）
- 感情・評価は1行でも糸として保持（並行対336↔242の糸保存のため）

談話課題タグ（THREADS）・副タグ（SUBTAGS）は作業層 ── シートの正式列にしない
（正準記録ファイルの形式＝保留②は本範型の帰納を材料に確定する）。
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SCALE = "Creative writing"
FAMILY = ["叙述族"]  # 判断(ad)：系＝族。p2_threads.jsonのscales[SCALE]["族"]と照合
ACT = "創作の文章（第2柱：Creative writing）"

# レベル順→No昇順（表示順の正準）
ORDER = [346, 347, 348,
         342, 343, 344, 345,
         339, 340, 341,
         335, 336, 337, 338,
         333, 334,
         331, 332,
         330,
         327, 328, 329,
         325, 326]

# 談話課題タグ（作業層。主タグ＝完全分割）
THREADS = {
    "自己提示":   [346, 342],
    "静的描写":   [347, 348, 339, 335, 331],
    "語り":       [343, 344, 345, 340, 341, 337, 338, 333, 330],
    "感情・評価": [336],
    "批評":       [334, 332, 329],
    "統合":       [327, 328, 325, 326],
}

# 副タグ（作業層。多対多 ── 主タグと直交）
SUBTAGS = {
    "虚構":       [346, 343, 345, 341, 337, 330, 327],  # Creative の実体＝糸でなく副次元
    "結束条件句": [344, 339, 336, 330],                  # 背骨に埋め込まれた結束の条件句列（333で独立行に昇格）
    "ジャンル":   [343, 344, 334, 332, 329, 330, 325],   # 日記・伝記・詩・レビュー・慣習・genre adopted
    "支援条件":   [345],                                 # 辞書・参照 ── 支え型条件句の書面初例
    "質フラグ":   [333, 328, 326],                       # (y)(b)フラグ方式：課題行でなく技法・資源行
}

# モード間並行対（書面側の実装。相手は Sustained monologue: describing experience。338/247=完全同文・型式標本）
MODE_PAIRS = {342: 254, 339: 249, 340: 250, 335: 240, 336: 242, 338: 247, 331: 237}

R = {  # no -> (exponents, 場面, 組み立て, l1, delta)  列名は判断(dq)
346: (
 ["My name is Aki. I live in Osaka. I am a student.",
  "This is Tom. Tom is my cat. He can talk. He likes TV."],
 "自己紹介のカードやノートのような場に、自分のこと（名前、住んでいる所、していること）を書く。想像上の人物（例では、話す猫）のことも、同じように書く。",
 "原文が言うのは、簡単な句と文で書くこと（simple phrases and sentences）。例に置いたのは、be動詞の文と一般動詞の現在形の文を一つずつ並べる形（I live in Osaka. I am a student.）。想像上の人物のことも、同じ形の文で書いている（Tom is my cat. He can talk.）。",
 "「大阪に住んでいます」「学生です」と主語を言わない日本語の形のまま、主語や be動詞を落とす（×Live in Osaka. ×I student.）── 英語では I と am を毎回書く。",
 "自分を述べる梯子の最初の段で、この尺度のいちばん下の級（Pre-A1 に段はない）。自分と想像上の人物について、住んでいる所としていることを、簡単な句と文で書く。想像を言う語を持つ段は、この尺度に五つあり（この段、A2 の No.343、B1 の No.337、B2+ の No.330、C1 の No.327）、この段がその最初。同じ A1 に、ほぼ同じ題材の段が二つある ── 話す側の「叙述・経験の語り」No.258（自分のこと、していること、住んでいる所を述べる）と、やりとりの側の「事実情報の授受」No.575（自分と他の人について、住んでいる所、知っている人、持っている物をたずね、答える）。想像上の人物を言うのは、この段だけ。",
),
347: (
 ["My room is small. There is a bed and a desk. The wall is blue. I like my room."],
 "自分の部屋を紹介する短い文章を書く。原文が言う題材は、部屋の様子。",
 "原文が言うのは「ごく簡単な言葉で」（in very simple language）まで。例に置いたのは、There is で部屋にある物を言う文（There is a bed and a desk.）と、形容詞で大きさや色を言う文（My room is small. The wall is blue.）。",
 "「部屋にはベッドがあります」の「部屋は」をそのまま主語にして、be動詞でつなぐ（×My room is a bed）── 英語では There is で言う。「ベッドと机がある」のまま、a を落とす（×There is bed and desk）── 日本語には冠詞に当たる語がない。",
 "描く梯子の最初の段（同じ A1 に No.348 がある）。部屋の様子を、ごく簡単な言葉で書く。話す側の描く梯子の最初の段は、同じ A1 で、日常生活の事柄を述べる（「叙述・経験の語り」No.259）── そちらは、事前に準備できれば、という但し書きを持ち、こちらは持たない。",
),
348: (
 ["This is my bag. It is red. It is big.",
  "My cup is small and white. It is old, but I like it."],
 "持ち物を紹介するカードのような場に、かばんやカップのような身の回りの物の、色や大きさを書く。",
 "原文が言うのは、簡単な語と句を使うこと（simple words/signs and phrases）。例に置いたのは、It is のあとに色・大きさ・古さを言う形（It is red. It is big.）と、but で二つのことをつなぐ文（It is old, but I like it.）。",
 "「古いけど、好きです」と、好きなものを言わずに済ませる日本語の形のまま、it を落とす（×It is old, but I like.）── 英語では like のあとに it を書く。",
 "描く梯子の A1 の二つの段の一つ（もう一つは No.347）。日常の物について、色や大きさのようなことを、簡単な語と句で書く。No.347 は部屋という場所を、こちらは一つひとつの物を題材にする。同じ A1 に、物の名と形・色を言う段がある（「情報のまとまった提供」No.272 ── 人に見せながら言う段で、事前に準備できれば、という但し書きがつく）。この梯子の次の段は A2+ の No.339 で、あいだの A2 に段はない。",
),
342: (
 ["There are three people in my family: my mother, my father and me. We live in a flat near a big park. I finished junior high school last year. Now I study at a high school in the city."],
 "自己紹介の文章やプロフィールの欄のような場に、家族、住まい、学歴、いまの（または直近の）仕事や学業のことを書く。",
 "原文が言うのは、一連の簡単な句と文で書くこと（a series of simple phrases and sentences）。例に置いたのは、There are で家族の人数を言う形と、済んだこと（finished）といまのこと（study）を過去形と現在形で書き分ける形。",
 "「家族は三人です」のまま、My family is three people と書く ── 英語では There are three people in my family と書く。「進学する」に当たる一語を探して止まる ── study at a high school のような平易な句で足りる。",
 "自分を述べる梯子で、A1 の No.346 の次の段。この梯子の最後の級（A2+ から上に、この梯子の段はない）。自分と想像上の人物の、住んでいる所としていることから、家族・生活の状況・学歴・現在または直近の仕事へ、題材が広がる。句と文に「一連の」（a series of）がつく。話す側の同じ級に、同じ題材を並べる段がある（「叙述・経験の語り」No.254 ── そちらは文の形を言わない）。",
),
343: (
 ["Mia Storm is a singer. She was born on a small island. She loved the sea and old songs. At ten, she made her first song. Now she sings all over the world.",
  "Rain, rain on my window, / soft and slow. / The cat sleeps, the tea is hot, / and I don't want to go."],
 "想像上の人物（例では、歌手）の短い伝記を書く。人について、短い詩を書く。",
 "原文が言うのは、短く簡単であること（short, simple）。例に置いたのは、伝記では、過去形で生い立ちを書き（was born / loved / made）、Now で現在形に切り替える形。詩では、短い句を並べ、同じ語を繰り返す形（Rain, rain）。",
 "",
 "語る梯子の A2 の三つの段の一つ（ほかは No.344・345）。この梯子は、この級から始まる。想像上の人物の短く簡単な伝記と、人についての簡単な詩を書く。詩を書くことを言う段は、この尺度でこの段だけ。想像を言う語は、A1 の No.346（想像上の人物）に続いて二度目。読む側の同じ A2 に、人の生涯についての簡単な記述を読む段がある（「楽しみに読む」No.200）。簡単な詩を読む段は B1+ にある（「楽しみに読む」No.194）。",
),
344: (
 ["Saturday. I went to the pool with Emi. The water was cold, but we swam for an hour. After that, we ate ice cream because we were very hungry. It was a good day."],
 "日記に、その日にしたこと、一緒にいた人、行った所を書く。",
 "原文が言うのは、基本的で具体的な語彙と、and・but・because のような簡単な接続語でつないだ簡単な句と文（simple connectives like “and”, “but” and “because”）。例に置いたのは、曜日の一語で始め（Saturday.）、過去形の文を but / After that / because でつなぐ形。曜日だけで始めるのは、日記の書き方。",
 "「プールに行って、泳いで、アイスを食べた」と「〜て」で続ける日本語の形のまま、and で全部つなぐ ── 例は but と because を使い分ける。「おなかがすいていたから。」と理由だけを一文にする日本語の形のまま、Because we were very hungry. を独立の文にする ── 英語では、because の節は前の文につなぐ。",
 "語る梯子の A2 の三つの段の一つ（ほかは No.343・345）。日記に、活動（日課、外出、スポーツ、趣味など）・人・場所を書く。基本的で具体的な語彙と、and・but・because のような簡単な接続語でつないだ簡単な句と文で、という限定がつく。接続語を名指す段は、この尺度でここが最初で、このあと、文のつなぎ方を言う段が級を上がりながら続く ── A2+ の No.339（つながった文）、B1 の No.336（つながった文章）、B2+ の No.330（考えどうしの関係を示す）。同じ A2 に、同じ接続語を挙げる段が二つある ── 質の尺度「一貫性・結束性」の No.1308（and, but, because）と、「報告と小論」No.366（and, because, then）。",
),
345: (
 ["One day, a small dog found an old key in the park. He took it home. 'What does it open?' he thought. That night, he heard a sound at the door..."],
 "辞書や教科書の動詞の表を引きながら、物語の書き出しを書く。または、途中まである物語の続きを書く。",
 "原文が言うのは、辞書と参考資料（教科書の動詞の時制の表など）を引けること、という但し書き。例に置いたのは、One day で始め、過去形で進め（found / took / heard）、登場人物の考えを引用符で入れ（'What does it open?' he thought.）、続きがあるところで止める形。",
 "",
 "語る梯子の A2 の三つの段の一つ（ほかは No.343・344）。物語の書き出しを書く、または物語の続きを書く。辞書と参考資料を引ければ、という但し書きがつく。但し書き（provided）を持つ段は、この尺度でこの段だけ。辞書を引くことを言う但し書きは、やりとりの側の書く段の、もっと下の級にもある（「自己に関する情報提供」Pre-A1 の No.650、「意見・見解の表明」A1 の No.647）。書く側のほかの尺度で但し書きを持つ段は C1 にある（「報告と小論」No.355 ── 話題が関心分野の中にあり、書き直しと推敲の機会があれば）。同じ梯子の A2+ の No.341 は、但し書きなしで、簡単な物語を語る。",
),
339: (
 ["I work in a small bakery near the station. The shop opens at seven, so my day starts early. My boss is strict but kind, and the smell of bread makes every morning better."],
 "職場や学校のような、身の回りのことを紹介する文章を書く。原文が挙げる題材は、人、場所、仕事や学習の経験。",
 "原文が言うのは、つながった文で書くこと（in linked sentences）。例に置いたのは、so / but / and で文と文、語と語をつなぎ、一つの話題（職場）で通す形。",
 "「7時に開くので、朝が早い」の「ので」を so と覚え、理由の側に so を置く（×So the shop opens at seven, my day starts early.）── so は結果の側に、because は理由の側に置く。",
 "描く梯子で、A1 の二つの段（No.347・348）の次の段（あいだの A2 に、この梯子の段はない）。部屋や物から、身の回りの日常的な事柄（人、場所、仕事や学習の経験）へ。「つながった文で」（in linked sentences）という限定がつく。話す側の同じ級に、この限定のない同じ文の段がある（「叙述・経験の語り」No.249）。質の尺度「一貫性・結束性」の A2+ の段が、ごく頻繁に使うつなぎの言葉で簡単な文をつなぐことを言う（No.1307）。",
),
340: (
 ["Last Sunday, I climbed a mountain with my club. The weather was perfect. I was tired but happy. I want to go again."],
 "SNS の投稿や短い報告のような場に、週末にしたことや、あった出来事を、ごく短く書く。",
 "原文が言うのは、ごく短く基本的に書くこと（very short, basic descriptions）。例に置いたのは、時を言う句（Last Sunday）で始め、過去形の短い文を並べ、気持ちの一文と、これからの望みの一文で終える形（I was tired but happy. I want to go again.）。",
 "「疲れたけど楽しかった。」と主語を言わない日本語の形のまま、主語を落とす（×Tired but happy. ×Was fun.）── 英語では I was と書く。",
 "語る梯子の A2+ の二つの段の一つ（もう一つは No.341）。出来事、過去の活動、個人的な経験を、ごく短く基本的に書く。A2 の三つの段は書くものの種類（伝記と詩、日記、物語の書き出し）を言い、この段は題材を言う。話す側の同じ級に、近い文の段がある（「叙述・経験の語り」No.250 ── 出来事や活動を、短く基本的に述べる）。「過去の活動と個人的な経験」は、話す側の同じ級のもう一つの段と同じ句（「叙述・経験の語り」No.251）。",
),
341: (
 ["In 2100, people live under the sea. My house is a big glass ball. Fish swim past my window every morning. I go to school by small boat. One day, I want to see the sky."],
 "簡単な物語を書く。原文が例に挙げるのは、休暇の出来事と、遠い未来の生活。例に置いたのは、2100年の、海の中の暮らし。",
 "原文が言うのは、簡単な物語であること（a simple story）。例に置いたのは、年を言って場面を置き（In 2100）、現在形でその世界の暮らしを書き（Fish swim past my window every morning.）、want to で望みを言って終える形。未来の話でも、will を使わずに現在形で書いている。",
 "",
 "語る梯子の A2+ の二つの段の一つ（もう一つは No.340）。簡単な物語を語る。原文の例は、休暇の出来事と、遠い未来の生活 ── 現実にあったことと、想像したことが、同じ例の中に並ぶ。A2 の No.345 は、物語の書き出しか続きを書く段で、辞書を引ければ、という但し書きがつく。この段は物語を語ると言い、但し書きがない。同じ A2+ に、「物語を語る」（tell a story）という同じ句の段がある ── 話す側の「叙述・経験の語り」No.248 と、質の尺度「話題の展開」の No.1291（どちらも、簡単な項目の列挙として、がつく同じ文）。",
),
335: (
 ["I grow vegetables on my balcony. Tomatoes are the easiest: they only need sun, water and a little care every day. This year I am also trying carrots, which grow slowly and quietly under the ground. Watching my small garden change every week gives me something the supermarket can never sell."],
 "ブログや趣味の紹介文のような場に、自分の関心のあること（例では、ベランダの野菜づくり）を、細かいところまで書く。",
 "原文が言うのは、率直で詳細であること（straightforward, detailed）と、主題が関心分野のさまざまな身近なものであること。「詳細」は長さのことではない ── 例に置いたのは、何がどのくらい要るか（sun, water and a little care every day）のような細部を書き、関係詞で説明を足す形（carrots, which grow slowly and quietly under the ground）。",
 "「野菜づくりが好きです。楽しいです。」と気持ちの語を並べる日本語の形のまま、I like it. It is fun. と続ける ── 例は、何をどう育てているかを書いて、好きであることを伝える。",
 "描く梯子で、A2+ の No.339 の次の段。身の回りの日常的な事柄から、関心分野のさまざまな身近な主題へ。「つながった文で」という限定に代わって、「率直で詳細な」（straightforward, detailed）記述になる。話す側の同じ級に、ほぼ同じ文の段があり、そちらには「詳細な」がつかない（「叙述・経験の語り」No.240）。質の尺度「話題の展開」の B1 に、率直な語りや記述を、点の連なりとして述べる段がある（No.1290）。この梯子の次の段は B2 の No.331 で、あいだの B1+ に段はない。",
),
336: (
 ["Last spring, I spent two weeks helping on a farm in Nagano. At first, I was nervous, because I had never worked outside before. The mornings were cold and my hands hurt, but slowly I started to enjoy the quiet work. When the family thanked me on the last day, I almost cried. I came home tired, and a little lighter."],
 "体験記や手紙のような場に、自分の経験（例では、農家での二週間の手伝い）を、そのときの気持ちと一緒に書く。",
 "原文が言うのは、簡単な、つながった文章で書くこと（in simple, connected text）と、気持ちと反応を述べること。例に置いたのは、起きた順に出来事を書き、At first / but slowly / When … で、そのときどきの気持ちを添える形（I was nervous … I started to enjoy … I almost cried）。",
 "「楽しかったです」「いい経験になりました」と最後に一言でまとめる日本語の作文の形のまま、It was a good experience. で締める ── 例は、場面ごとに、そのときの気持ちを書く。",
 "気持ちを言う梯子の、この尺度でただ一つの段。経験を語り、そのときの気持ちと反応を、簡単な、つながった文章で書く。話す側では、気持ちを言う段が五つの級にある（「叙述・経験の語り」の Pre-A1 の No.261、A2+ の No.253、B1 の No.242、B1+ の No.239、B2 の No.238）── 書く側のこの尺度には、B1 のこの段しかない。話す側の同じ級の No.242 は、ほぼ同じ文で、「詳しく」（detailed）がつき、「簡単な、つながった文章で」がつかない。文のつなぎ方を言う段としては、A2+ の No.339（つながった文）に続く。質の尺度「一貫性・結束性」の B1 に、短い要素をつないで、つながった点の連なりにする段がある（No.1304）。やりとりの側の同じ級に、経験・気持ち・出来事を書く段がある（「感情の表出」No.639 ── 手紙、No.678 ── オンラインの投稿）。",
),
337: (
 ["Last month, I finally took the night train to the north — a trip I had planned for years. I slept badly, woke up at five, and watched the sea appear in the grey morning light. The old town smelled of apples and rain. I walked all day, ate too much at the market, and decided to miss my last train home."],
 "旅行記のような場に、出来事や最近の旅のことを書く。現実にあったことでも、想像したことでもよい。",
 "原文は文の形を言わない。例に置いたのは、過去形の短い動詞の句を続け（I slept badly, woke up at five, and watched the sea appear …）、匂いや光の細部を書き（smelled of apples and rain）、ダッシュで説明を足す形。気持ちを言う語を使わず、したことを並べている。",
 "",
 "語る梯子の B1 の二つの段の一つ（もう一つは No.338）。出来事や最近の旅を、現実のものでも想像上のものでも書く（real or imagined）。A2+ の No.340 にあった「ごく短く基本的に」という限定がない。想像を言う語は、A1 の No.346、A2 の No.343 に続く。話す側の同じ級に、同じ句を持つ段がある（「叙述・経験の語り」No.246 ── 現実の、または想像上の出来事を述べる）。読む側の同じ級に、旅の日記を読む段がある（「楽しみに読む」No.196）。",
),
338: (
 ["The last bus left at eleven, and Kana missed it by one minute. She stood in the empty street, angry at herself, when an old taxi stopped in front of her. 'No money,' she said. The driver smiled. 'Then pay me with a story.' She got in, and by the time they reached her street, she had told him about the day she almost became a singer. The driver did not take her money. 'Good story,' he said. 'Finish it some day.'"],
 "一つの物語を、始めから終わりまで書く。",
 "原文は題材も文の形も言わない。例に置いたのは、出来事の起こり・変わり目・結びの順に進め、登場人物の言葉を引用符で入れ（'No money,' she said.）、前に起きたことを過去完了で言う形（she had told him about the day …）。地の文は過去形、登場人物の言葉は現在形。",
 "「〜ということが分かりました」と、結末の意味を説明して終える日本語の作文の形のまま、最後に説明を足す ── 英語の物語では、結末の一言で終え（'Finish it some day.'）、意味は読み手に任せる。",
 "語る梯子の B1 の二つの段の一つ（もう一つは No.337）。物語を書く。原文は題材も条件も言わない（A2+ の No.341 は「簡単な」物語）。話す側の同じ級に、同じ文の段がある（「叙述・経験の語り」No.247）。この梯子の次の段は B1+ の No.333（時間の順序を示す）、その次は B2+ の No.330 で、B2 に段はない。",
),
333: (
 ["At first, nobody noticed the small hotel by the sea. Then, one summer, a travel blog wrote about its breakfast. Within a month, the quiet street was full of visitors. Meanwhile, the owner kept baking bread as before. In the end, it was not the crowds that changed the hotel, but the hotel that changed the street."],
 "物語の文章を書くときに、いつ何が起きたかの順が読み手に分かるように書く。",
 "原文が言うのは、時間の順序をはっきり示すこと（clearly signal chronological sequence）。例に置いたのは、At first / Then / Within a month / Meanwhile / In the end を文の頭に置く形 ── Meanwhile は同じ時に起きていたことを、In the end は結末を示す。",
 "「そして」「それから」を文ごとに置く日本語の形のまま、And then を繰り返す ── 例は、At first / Then / Within a month / Meanwhile / In the end を使い分ける。",
 "語る梯子で、B1 の二つの段（No.337・338）の次の段。物語の文章の中で、時間の順序をはっきり示す。題材ではなく、物語の文章の中ですることを一つ言う段。質の尺度「話題の展開」の B1+ に、同じ文がある（No.1287）。A2 の No.344 から続く、文のつなぎ方を言う段（接続語、つながった文、つながった文章）のあとに来る。この梯子の次の段は B2+ の No.330 で、そこでは、時間の順序に代わって、考えどうしの関係を示すことが言われる。あいだの B2 に段はない。",
),
334: (
 ["'Night Bus' is a small film about a long trip home. The story is simple, but the two main actors are excellent, and the ending stayed with me for days. Some parts are slow. Still, I recommend it — especially if you like quiet films about ordinary people."],
 "レビューのサイトや SNS のような場に、見た映画、読んだ本、テレビ番組の短い評を書く。",
 "原文が言うのは、簡単な評であること（a simple review）と、限られた範囲の言葉で書くこと（using a limited range of language）。例に置いたのは、どんな作品かの一文、良い点（the two main actors are excellent）、気になる点（Some parts are slow.）、勧める一言（I recommend it）の順。",
 "「〜と思われる」「〜と言える」と書き手を出さない日本語の評の形のまま、It is thought that … と書く ── 例は、自分を主語にして勧める（I recommend it）。",
 "作品を評する梯子の最初の段。映画・本・テレビ番組の簡単な評を、限られた範囲の言葉で書く。評を書く段は、話す側の尺度にはない ── 話す側には、B1 に、本や映画の筋を語って自分の反応を述べる段がある（「叙述・経験の語り」No.244）。同じ B1+ に、音楽や映画のような話題について考えを述べる段が二つある（「意見・見解の表明」No.635 ── 手紙に書く、No.464 ── 話す）── そちらは考えを相手に伝え、こちらは評という一つの文章にまとめる。質の尺度「言語運用の全般的範囲」の B1+ の段も、音楽や映画のような話題について考えを述べられることを言う（No.1143）。読む側の同じ級に、映画や本についての記事を読む段がある（「楽しみに読む」No.193）。",
),
331: (
 ["What makes second-hand bookshops different is not the price but the order — or the lack of it. A new bookshop tells you what is important now; a second-hand shop tells you what people once refused to throw away. Between a cookbook from the sixties and somebody's old dictionary, you find books that no computer would ever have chosen for you. That accident is the whole point."],
 "エッセイや特集記事のような場に、関心分野に関わる主題（例では、古書店）について、明快に、詳しく書く。",
 "原文が言うのは、明快で詳細であること（clear, detailed）と、主題が関心分野に関わるさまざまなものであること。例に置いたのは、二つのもの（新刊の書店と古書店）を比べ、一つの見方（値段ではなく並び方が違う）を先に言って、細部をそれに沿って並べる形。セミコロンで二つの文を対にする（A new bookshop tells you …; a second-hand shop tells you …）。",
 "",
 "描く梯子で、B1 の No.335 の次の段（あいだの B1+ に、この梯子の段はない）。この梯子の最後の級。「率直で詳細な」記述が「明快で詳細な」（clear, detailed）記述になり、主題が「関心分野のさまざまな身近な主題」から「関心分野に関わるさまざまな主題」になる（「身近な」が外れる）。話す側の同じ級に、ほぼ同じ文の段がある（「叙述・経験の語り」No.237 ── そちらは「幅広い主題」）。質の尺度「話題の展開」の B2 に、明快な記述や語りを、詳細と例で裏づけて展開する段がある（No.1283）。質の尺度「言語運用の全般的範囲」の B2 の段は、明快な記述ができるだけの言葉の範囲を言う（No.1142）。",
),
332: (
 ["'The Glass Season' is sold as a love story, but it works better as a portrait of a town that is slowly losing its young people. The direction is patient, sometimes too patient: several scenes explain what the previous scene has already shown. Yet the final image — a school gate opening for nobody — says more about the film's real subject than any of its dialogue. Imperfect, but honest, and worth your two hours."],
 "雑誌やブログの評の欄のような場に、映画・本・演劇の評を書く。",
 "原文は文の形を言わない。例に置いたのは、作品がどう売られているかと、自分がどう見たかを対にして始め（is sold as a love story, but it works better as …）、良くない点を場面で示し（several scenes explain what the previous scene has already shown）、Yet で良い点に移り、短い評価で終える形（Imperfect, but honest）。",
 "「面白かった」「泣けた」と、受けた感じを書いて評にする日本語の形のまま、It was interesting. I cried. と書く ── 例は、どの場面がなぜそうなのかを書く。",
 "作品を評する梯子で、B1+ の No.334 の次の段。映画・本・演劇の評を書く。No.334 にあった「簡単な」と「限られた範囲の言葉で」の二つがなくなり、題材のテレビ番組が演劇に替わる。原文は、評の中身も長さも言わない。この梯子の次の段は C1 の No.329 で、あいだの B2+ に段はない。",
),
330: (
 ["The invitation arrived on a Tuesday, which was strange in itself: nobody sends paper invitations any more. Stranger still, it was addressed to my grandfather, who had died the year before. I went, of course — partly out of curiosity, partly because the house was one our family had once owned. What I found there explained not only the letter, but also why my grandfather had never spoken about his brother."],
 "現実の、または想像上の出来事や経験を、決まった書き方のある種類の文章（例では、謎から始まる推理もの）として書く。",
 "原文が言うのは、考えどうしの関係を示した、明快なつながった文章で書くこと（marking the relationship between ideas in clear connected text）と、その種類の文章の決まりに従うこと（following established conventions of the genre concerned）。例に置いたのは、which / not only … but also / partly … partly で関係を示す形と、説明より先に謎を置く始め方。",
 "日本語の作文で習う起承転結の順のまま、説明から始めて、変わった出来事をあとに置く ── 例は、変わった出来事（紙の招待状、亡くなった祖父あて）を最初に置く。",
 "語る梯子で、B1+ の No.333 の次の段（あいだの B2 に、この梯子の段はない）。この梯子の最後の級。現実の、または想像上の出来事や経験を、明快に、詳しく書く。考えどうしの関係を示した明快なつながった文章で、その種類の文章の決まりに従って、という限定がつく。質の尺度「一貫性・結束性」の B2+ に、同じ句の段がある（No.1299 ── さまざまなつなぎの表現で、考えどうしの関係をはっきり示す）。その種類の文章の決まりに従うことは、質の尺度「話題の展開」の B2 の段（No.1282）と C1 の段（No.1276）が言う。「現実の、または想像上の」は、B1 の No.337 と同じ向きの句。",
),
327: (
 ["You asked me what the island is like in winter, so let me be honest with you: it is not beautiful in the way the summer photos promise. The boats run twice a week, when the sea allows it. Most shops close by four, and the only cafe keeps a single table by the stove — mine, by now. And yet I have never worked better. The silence here is not empty; it is attentive, like a room that listens. If you come in February, bring warm boots and low expectations. The island will quietly exceed both."],
 "読み手を思い描いて、記述や、想像で書く文章を書く。例に置いたのは、島の冬の様子をたずねてきた相手に宛てた、手紙の形の随筆。",
 "原文が言うのは、明快で、詳細で、よく構成され、展開されていること（clear, detailed, well-structured and developed）と、文体が、自信があり、その人らしく、自然で、想定した読み手にふさわしいこと（in an assured, personal, natural style appropriate to the reader in mind）。「自信がある」（assured）は、強く言い切ることではない ── 例に置いたのは、読み手の問いから始め（You asked me …）、言いにくいことを取り消さずに言い（it is not beautiful in the way the summer photos promise）、And yet で向きを変え、対の句で終える形。",
 "「です・ます」か「だ・である」かを選べば文体が決まる日本語の感覚のまま、丁寧な語を足して読み手に合わせようとする ── 例は、何を先に言い、どこまで言うかで、読み手に合わせている。",
 "どれか一本の梯子の段ではなく、記述と、想像で書く文章（imaginative texts）を、一つの段で言う。明快で、詳細で、よく構成され、展開された文章を、自信があり、その人らしく、自然で、想定した読み手にふさわしい文体で書く。文体を言う段は、この尺度でここが最初。「明快で、よく構成された」（clear … well-structured）は、質の尺度「一貫性・結束性」の C1 の段と同じ語（No.1297）。読み手に合わせて文体を変えることは、質の尺度「柔軟さ」の C1 の段が言う（No.1250）。話す側の同じ級の段は、下位のテーマの組み込みと結論を言い、聞き手を言わない（「叙述・経験の語り」No.236）。同じ C1 に、慣用句とユーモアを言う No.328 と、作品を評する梯子の No.329 がある。",
),
328: (
 ["Our town's yearly marathon is, to put it kindly, a work in progress. Last year the lead runner took a wrong turn and finished the 10-kilometre course — twice. The organisers have promised that this year, the arrows will be bigger than the excuses."],
 "記述や、想像で書く文章の中に、慣用の言い回しと笑いを入れる。例に置いたのは、町のマラソン大会を紹介する文章。",
 "原文が言うのは、慣用句とユーモアを取り込むことと、ユーモアの使い方がいつも適切とは限らないこと（though use of the latter is not always appropriate）。例に置いたのは、慣用の言い回し（to put it kindly / a work in progress）と、大げさに言って落とす一文（the arrows will be bigger than the excuses）。",
 "同じ音の語を重ねる駄洒落を、そのまま英語に訳して入れる ── 訳すと音が替わり、掛けことばでなくなる。",
 "どれか一本の梯子の段ではない。慣用句とユーモアを取り込む。ユーモアの使い方はいつも適切とは限らない、という断りが原文にある。原文は、題材も、何に取り込むかも言わない ── 同じ C1 の No.327（記述と、想像で書く文章）と並べて読む段。C2 の No.326 では、この断りがなくなり、適切に、文章の効果を高めるために使う、になる。慣用句を使いこなすことは、質の尺度「語彙の範囲」の C1 の段が言う（No.1155 ── 言葉遊びもある程度できる）。冗談を言う使い方は、質の尺度「社会言語的適切さ」の C1 の段が言う（No.1231）。",
),
329: (
 ["The new production of 'The Cherry Orchard' makes one bold decision and then spends three hours apologising for it. Setting the play in a failing seaside hotel is genuinely illuminating: Chekhov's orchard was always less about trees than about the stories a family tells itself about its own past. Yet having found this insight, the director does not trust it — every metaphor is underlined, every silence is filled with music. The cast deserves better; so, frankly, does Chekhov."],
 "演劇・映画・コンサートのような催しや、文学作品について、詳しい批評を書く。例に置いたのは、新しい演出の舞台の評。",
 "原文が言うのは、詳細で批評的であること（a detailed critical review）。「批評的」（critical）は、否定することではない ── 例に置いたのは、作品が何をしようとしたかを自分の言葉で言い（less about trees than about the stories a family tells itself）、それに照らして、うまくいった点といかなかった点を、根拠とともに書く形（Yet having found this insight, the director does not trust it）。",
 "「〜が惜しい」「〜という気もする」とぼかす日本語の評の形のまま、It is a little regrettable that … と書く ── 例は、根拠を示して言い切る（the director does not trust it）。",
 "作品を評する梯子で、B2 の No.332 の次の段（あいだの B2+ に、この梯子の段はない）。この梯子の最後の級。文化的な催し（演劇、映画、コンサートなど）や文学作品の、詳細で批評的な評を書く。No.332 から、「詳細で批評的な」が加わり、題材に催しと文学作品が入る。文学作品を批評的に評価することを言う段が、C2 にある（「報告と小論」No.350）。",
),
325: (
 ["My father repaired watches, which is another way of saying that he argued with time for a living. Customers brought him their stopped afternoons and broken anniversaries, and he returned them ticking. I grew up believing that everything could be fixed if you found a table quiet enough. It took me thirty years and one unfixable spring to learn what he had always known: the point was never to defeat time, only to keep it company."],
 "文章の種類を自分で選び、それにふさわしい文体で、物語や経験の記述を書く。例に置いたのは、父を回想する随筆。",
 "原文が言うのは、明快で、よどみなく、読み手を引き込むこと（clear, smoothly flowing and engaging）と、選んだ種類の文章にふさわしい文体で書くこと（in a style appropriate to the genre adopted）。「引き込む」（engaging）は、飾りのことではない ── 例に置いたのは、一つの見立て（時計を直すことは、時間と言い合うこと）を最後まで通す形。文章の種類は、与えられるものではなく、書き手が選ぶもの（adopted）として書かれている。",
 "",
 "この尺度のいちばん上の級で、C1 の No.327 の次の段。どれか一本の梯子の段ではない。明快で、よどみなく、読み手を引き込む物語と経験の記述を、選んだ種類の文章にふさわしい文体で書く。No.327 の「想定した読み手にふさわしい文体」が、「選んだ種類の文章にふさわしい文体」になる。「明快で、よどみなく」（clear, smoothly flowing）は、同じ C2 の二つの段と同じ句（話す側の「叙述・経験の語り」No.234、「報告と小論」No.350）で、質の尺度「一貫性・結束性」では C1 の段にある（No.1297）。その種類の文章の決まりを使って読み手を引きつけることは、質の尺度「話題の展開」の C2 の段が言う（No.1275）。読む側の同じ級に、文体の細かな違いを読み分ける段がある（「楽しみに読む」No.188）。同じ C2 に、慣用句とユーモアを言う No.326 がある。",
),
326: (
 ["He was a careful man. He measured twice and cut once; he read contracts to the very end, including his own marriage's; and when the doctor told him to slow down, he asked for the request in writing. So it surprised everyone that he left his money to the town's only jazz band — a group that had never once finished a song at the speed it started."],
 "文章の効果を高めるために、慣用の言い回しと笑いを使う。例に置いたのは、几帳面な人物を描く短い文章。",
 "原文が言うのは、慣用句とユーモアを、適切に、文章の効果を高めるために使うこと（appropriately to enhance the impact of the text）。例に置いたのは、慣用の言い回しで人物を描き（He measured twice and cut once）、几帳面さの描写を重ねたあとに、それと逆の結末を置く形。",
 "",
 "どれか一本の梯子の段ではない。慣用句とユーモアを、適切に、文章の効果を高めるために使う。C1 の No.328 の「取り込む」が「使って効果を高める」になり、ユーモアがいつも適切とは限らない、という断りがなくなる。原文は題材を言わない ── 同じ C2 の No.325（物語と経験の記述）と並べて読む段。慣用句を使いこなすことは、質の尺度「語彙の範囲」の C2 の段が言う（No.1152）。質の尺度「社会言語的適切さ」の C2 の段も、慣用句を、言外の含みまで心得て使いこなすことを言う（No.1225）。",
),
}

DISCUSSION = [
 # ¶1 背骨＝構築梯子（書面版）
 "この24件の梯子も、管理課題（第1柱）でなく談話の組み立ての複雑化に宿る ── 構築梯子型（第5型）が第二のスケールでも成立した（この再現を根拠に判断(ab)で本採用）。書面の背骨をCEFR原文語彙に係留すると：simple phrases and sentences（A1）→ a series of（A2・342）→ simple connectives \"and, but, because\"（A2・344）→ linked sentences（A2+・339）→ simple connected text（B1・336）→ clearly signal chronological sequence（B1+・333）→ clear, detailed（B2・331）→ marking the relationship between ideas ＋ conventions of the genre（B2+・330）→ well-structured ＋ style appropriate to the reader（C1・327）→ smoothly flowing, engaging ＋ style appropriate to the genre adopted ＋ exploit ... to enhance the impact（C2・325/326）。口頭の背骨（列挙→点の連なり→意味づけ→統合→記憶に残る効果）と型は同じだが段の中身が違う：書面梯子は「意味づけ significance」の段を持たず、代わりに結束の明示化→ジャンル慣習→読者適合という社会的次元が入る。目の前の聞き手の記憶を意味づけで稼ぐ口頭に対し、不在の読者への伝達を慣習と構成で保証する書面 ── (y)(d)の「modeの差は解法の差」が、背骨の段名の差として記述文列に刻まれている。もう一つ、この尺度に固有の並びがある。文のつなぎ方を言う句が、級を上がりながら続く：and・but・because のような簡単な接続語 simple connectives（A2・344）→ つながった文 linked sentences（A2+・339）→ 簡単な、つながった文章 simple, connected text（B1・336）→ 考えどうしの関係を示した、明快なつながった文章 marking the relationship between ideas in clear connected text（B2+・330）。この四つは、原典の質の尺度「一貫性・結束性」の同じ級の段と、同じ語で書かれている（No.1308・1307・1304・1299）。あいだの B1+ には、物語の文章の中で時間の順序をはっきり示すことだけを言う段（333）があり、これは質の尺度「話題の展開」の B1+ の段（No.1287）と同じ文である。限定の句として段に添えられていたものが、B1+ で一つの段になる ── 第1柱の条件句二型（支え型・負荷型）のどちらでもない形である。",
 # ¶2 糸の構造（主タグ完全分割＋副タグ）
 "糸は主タグ6本の完全分割＋多対多の副タグで切った（本スレッド裁定）：自己提示（346→342。下段専用、第1柱「自己に関する情報提供」と地続き）、静的描写（347/348→339→335→331。属性の言明→接続→詳細→幅と観点）、語り（343/344/345→340/341→337/338→333→330。ジャンルの芽→自立→物語る→順序の明示→慣習）、感情・評価（336のみ）、批評（334→332→329。書面固有）、統合（327/328→325/326）。裁定の含意は三つ。第一に「創作」は糸でなく副次元 ── 虚構は346（imaginary people）→343（伝記・詩）→345→341（未来の生活）→337/330（real or imagined/imaginary）→327（imaginative texts）と7行を貫いて寄生し、独立の梯子を持たない。Creative writing の Creative は課題ではなく、叙述・描写の各糸に A1 から寄生し C1 で文体（personal style）へ結晶する次元である。第二に技法行3件（333/328/326）は糸を立てず質フラグで係留 ──(y)(b)フラグ方式の初適用。第三に感情・評価は1行でも糸として保持 ── 並行対336↔242の糸保存のためで、口頭5行梯子が書面で1行に縮約され統合へ吸収される非対称自体が所見である。そして並行対7組はすべて糸を保存した（342↔254自己提示・339↔249/335↔240/331↔237静的描写・340↔250/338↔247語り・336↔242感情評価）── 糸はモードに先立ち、並行対は糸保存写像である。これは糸の正準化（保留②）の「主タグ完全分割＋副タグ」形式を第二スケールで支持する強い材料になる。",
 # ¶3 mode
 "mode は全行「書面」で一様 ── シート＝スケール裁定どおり。口頭側の対は Sustained monologue: describing experience にあり、並行対7組を本シートの書面側 delta に実装した（型式標本338/247「Can narrate a story.」完全同文）。条件句の書面観察が二つ：345 の但し書き（辞書と参考資料を引ければ）は、この尺度でただ一つの但し書きで、書いている最中に引けることを言う。口頭の describing experience の但し書き（260・259 ── 事前に準備できれば）とは、級も（Pre-A1・A1 と A2）、中身も違う。辞書の但し書きは、第1柱の書面の、もっと下の級にもある（650・Pre-A1、647・A1）。第2柱の書面で但し書きを持つ段は、345 と、Reports and essays の 355（C1 ── 話題が関心分野の中にあり、書き直しと推敲の機会があれば）の二つ。334→332 では、simple と using a limited range of language の二つが落ち、題材も一つ替わる（TV programme → play）── 限定が外れて級が上がる形だが、外れるのは一つではない。批評糸（334→332→329）は口頭対応物を持たない書面固有糸で、(y)(d)が課題別シート再編を退けた根拠「口頭対応物のない糸が宙に浮く」の実物 ── スケール＝シートの器の中でなら、この糸は自然に living space を持つ。第1柱との相互参照は一本：批評糸の起点 334（B1+）↔ 意見・見解の表明の同じ B1+ の二段（635＝手紙、464＝口頭。音楽や映画のような話題について考えを述べる）── 同じ級で、考えを相手に伝える段と、評という一つの文章にまとめる段、という分業。677（B1）は級が違い、作品を言わない。329（C1）と 670（C1）は級が同じだが、670 は議論の中の相手の論点を扱う段で、作品を言わない。文学作品を批評的に評価することは、Reports and essays の 350（C2）が言う。330・325 が言う、その種類の文章の決まりは、質の尺度では話題の展開の段が言う（No.1282・1276・1275）。社会言語的適切さの段が言うのは、場の改まり方に合わせることで、文章の種類を言わない。",
 # ¶4 L1注意（日本語の元の形を添えられる項目だけ。カタログ60第4便で l1 に合わせて書き直した）
 "L1注意は、級が上がるにつれて、指す形の大きさが変わる。**下段（A1〜A2）＝文の形**：主語と be動詞（346）、「〜がある」の文と冠詞（347）、言わずに済ませる目的語（348）、「家族は三人です」「進学する」のような日本語の言い方の直訳（342）、「〜て」の連鎖と、理由だけを言う一文（344）。**中段（A2+〜B1+）＝文のつなぎ方と締め方**：「〜ので」と so の向き（339）、主語のない締めの一文（340）、気持ちの語を並べること（335）、「楽しかったです」の一言で締めること（336）、結末を説明で締めること（338）、「そして」を文ごとに置くこと（333）、書き手を出さない「〜と思われる」（334）。**上段（B2〜C1）＝文章の組み立てと言い切り方**：受けた感じだけを書く評（332）、起承転結の順（330）、「です・ます」か「だ・である」かで文体が決まるという感覚（327）、駄洒落の直訳（328）、「〜が惜しい」とぼかす評（329）。日本語の元の形を添えられない項目は `l1` に置いていない ── 7行（343・345・341・337・331・325・326）は `l1` が空で、C2 の2行はどちらも空である。原文の語の読み（「詳細」は長さのことではない、「自信がある」は強く言い切ることではない、「批評的」は否定することではない、「引き込む」は飾りのことではない）は `組み立て` に移した。筋を明かさない評の習慣、言語ごとの笑いの作り方の違い、といった書き方の性質についての読みは、日本語の形を示せないので、`l1` から外した。",
 # ¶5 シート主軸と行の宣言（カタログ60第4便で宣言に合わせて書き直した）
 "シート主軸は一貫性・結束性と話題の展開の二本。一貫性・結束性は、A2 から C2 まで、級をまたいで行の宣言に入る ── 原典の質の尺度「一貫性・結束性」が、この尺度の四つの段と、同じ級に、同じ語で段を持つ（344 と No.1308 の接続語、339 と No.1307 の文をつなぐこと、336 と No.1304 のつながった、330 と No.1299 の考えどうしの関係）。C1・C2 の二段（327・325）は、C1 の No.1297 と同じ語を持つ（clear, well-structured／clear, smoothly flowing）。総括尺度（Overall written production）も、A2 と B1 で、この尺度の句と一貫性・結束性の句を、一つの文にしている（No.321・320）。話題の展開は A2+ から上を受ける ── 333 は質の尺度「話題の展開」の No.1287 と同じ文で、341・335・331 は、同じ級の段（No.1291・1290・1283）と同じ語を持つ。338 も、同じ B1 の No.1290 と同じ語幹を持つ（narrate と narrative）。話題の展開の尺度は A2+ から始まるので、A1・A2 の7行には置けない。そこでは、使える言葉の範囲を限る句（簡単な句と文、ごく簡単な言葉）が、言語運用の全般的範囲として行の宣言に入る。行の宣言は24行のうち20行で、言語運用の全般的範囲11行、話題の展開8行、一貫性・結束性6行、語彙の範囲4行（348・344・328・326）、社会言語的適切さ2行（328・326）、柔軟さ1行（327）。話題の展開を主軸に持つ枚は、この枚のほかに六枚ある（第2部の叙述・経験の語り・論の提示・報告と小論・聴衆への講演、第1部の意見・見解の表明・経験・出来事の叙述）。一貫性・結束性を主軸に持つ枚は、この枚と報告と小論の二枚。質の尺度と同じ文の段は、この枚では 333 の一つで、叙述・経験の語りには三つある（248・241・236）。慣用句とユーモアを言う二段（328・326）は、題材も文章の種類も言わず、使う言葉の種類と、その使い方の適切さだけを言う。受けるのは語彙の範囲と社会言語的適切さ ── 慣用句を使いこなすことは語彙の範囲の段（No.1155・1152）と社会言語的適切さの段（No.1225）が、冗談を言う使い方は社会言語的適切さの段（No.1231）が言う。柔軟さの尺度には、慣用句もユーモアも出てこない。「詳細な」（detailed）は五つの段にある（335・331・330・327・329）が、叙述の正確さでは受けていない ── 叙述の正確さの段が言う詳しさは、伝える情報の詳しさ（No.1315）で、この尺度の詳しさは記述や評の細部である。作品を評する梯子は、最初の段（334）だけが言葉の範囲を言い、B2 と C1 の段（332・329）は行の宣言がない ── 評を書くことを言う段が、質の尺度にない。この二段は、主軸の話題の展開が受ける（評は、その種類の文章の決まりに沿って展開する文章である）。評を書くことを同じ語で言う段は、仲介の活動の尺度にある（Analysis and criticism of creative texts の C1 の No.910、Expressing a personal response to creative texts の B2 の No.890）。正書法（綴りと句読法）は書く側だけの尺度だが、この尺度の24段には一度も出てこない。最上段（325）は、明快で、よどみなく、という一貫性・結束性の語と、読み手を引き込む、選んだ種類の文章にふさわしい文体、という話題の展開の C2 の段（No.1275）の中身を、一つの文で言う。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "346": ["simple phrases and sentences"],
    "347": ["in very simple language"],
    "348": ["simple words/signs and phrases", "certain everyday objects"],
    "342": ["a series of simple phrases and sentences"],
    "343": ["short, simple", "simple poems"],
    "344": ["using basic, concrete vocabulary and simple phrases and sentences with simple connectives"],
    "345": ["provided they can consult a dictionary and references"],
    "339": ["everyday aspects", "in linked sentences"],
    "340": ["very short, basic descriptions"],
    "341": ["a simple story"],
    "335": ["straightforward, detailed", "familiar subjects", "within their field of interest"],
    "336": ["in simple, connected text"],
    "337": [],
    "338": [],
    "333": [],
    "334": ["a simple review", "using a limited range of language"],
    "331": ["related to their field of interest"],
    "332": [],
    "330": ["following established conventions of the genre concerned"],
    "327": ["appropriate to the reader in mind"],
    "328": ["though use of the latter is not always appropriate"],
    "329": [],
    "325": ["in a style appropriate to the genre adopted"],
    "326": ["appropriately"],
}


# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。理由は data/eval_axis_grounds.json が行ごと・軸ごとに持つ。
QUALITY_AXES = {
    "346": ["言語運用の全般的範囲"],
    "347": ["言語運用の全般的範囲"],
    "348": ["言語運用の全般的範囲", "語彙の範囲"],
    "342": ["言語運用の全般的範囲"],
    "343": ["言語運用の全般的範囲"],
    "344": ["一貫性・結束性", "言語運用の全般的範囲", "語彙の範囲"],
    "345": [],
    "339": ["一貫性・結束性", "言語運用の全般的範囲"],
    "340": ["言語運用の全般的範囲"],
    "341": ["話題の展開"],
    "335": ["話題の展開"],
    "336": ["一貫性・結束性", "言語運用の全般的範囲"],
    "337": [],
    "338": ["話題の展開"],
    "333": ["話題の展開"],
    "334": ["言語運用の全般的範囲"],
    "331": ["話題の展開", "言語運用の全般的範囲"],
    "332": [],
    "330": ["一貫性・結束性", "話題の展開"],
    "327": ["一貫性・結束性", "話題の展開", "柔軟さ"],
    "328": ["社会言語的適切さ", "語彙の範囲"],
    "329": [],
    "325": ["一貫性・結束性", "話題の展開"],
    "326": ["語彙の範囲", "社会言語的適切さ"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）
QAX_UNAPPLIED = {
    "345": "物語の書き出しを書く、または物語の続きを書く",
    "337": "出来事や最近の旅を、現実のものでも想像上のものでも書く",
    "332": "映画・本・演劇の評を書く",
    "329": "文化的な催しや文学作品の、詳細で批評的な評を書く",
}


def build(root="."):
    desc = json.load(open(os.path.join(ROOT, "data", "descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(ROOT, "data", "working_translations_1224.json"), encoding="utf-8"))
    # 全数性：スケール所属集合＝ORDER集合（スケール所属集合での内部健全性確認。帳簿正準はdata/p2_inventory_132to7.json、正式照合はrestore.py ── 判断(ah)）
    members = {int(no) for no, d in desc.items() if d.get("scale") == SCALE}
    assert members == set(ORDER), f"全数性不一致: {members ^ set(ORDER)}"
    assert len(ORDER) == 24
    # 糸タグの完全分割（作業層の自己検証）＋副タグの実在
    tagged = [n for v in THREADS.values() for n in v]
    assert sorted(tagged) == sorted(ORDER), "主タグが完全分割でない"
    assert all(n in set(ORDER) for v in SUBTAGS.values() for n in v), "副タグに帳簿外のNo"
    # 糸の正準照合（判断(aa)：jsonが正準、pyはassertで追随 ── mode_pairs方式）
    th = json.load(open(os.path.join(ROOT, "data", "p2_threads.json"), encoding="utf-8"))["scales"][SCALE]
    assert th["族"] == FAMILY, "FAMILYがp2_threads.jsonの族宣言と不一致"
    assert {k: sorted(v) for k, v in THREADS.items()} == {k: sorted(v) for k, v in th["主タグ"].items()}, "THREADSがp2_threads.jsonと不一致"
    assert {k: sorted(v) for k, v in SUBTAGS.items()} == {k: sorted(v) for k, v in th["副タグ"].items()}, "SUBTAGSがp2_threads.jsonと不一致"
    # 並行対：書面側キーは本シート所属、相手は口頭スケール（正準は data/mode_pairs.json。
    # 判断(ac)で系構造化、判断(ad)で系＝族へ ── 本シートは叙述族のpairsと照合する）
    mp = json.load(open(os.path.join(ROOT, "data", "mode_pairs.json"), encoding="utf-8"))
    sys_rec = next(s for s in mp["systems"] if s["族"] == "叙述族")
    canon = {p["written"]: p["oral"] for p in sys_rec["pairs"]}
    assert MODE_PAIRS == canon, "並行対がmode_pairs.json（叙述族）と不一致"
    rows = []
    for no in ORDER:
        d = desc[str(no)]
        ex, scene, hw, l1, delta = R[no]
        # 話す側の同じ級の段（MODE_PAIRS）は、delta の文の中に書いてある。帳簿の語を機械で足さない（判断(dr)）。
        if no in MODE_PAIRS:
            assert f"No.{MODE_PAIRS[no]}" in delta, f"話す側の段 No.{MODE_PAIRS[no]} が delta にない: {no}"
        rows.append({
            "mode": "書面", "level": d["level"], "no": no,
            "en": d["en"], "jp": tr[str(no)],
            "exponents": ex, "場面": scene, "組み立て": hw, "l1": l1, "delta": delta,
        })
    sheet = {
        "title": "創作の文章（Creative writing）── 第2柱第二号範型・全数シート",
        "scope": "全数（24件。書面24 ── mode一様、(d)裁定1）",
        "type": "第2柱（産出・談話構築）。梯子型＝構築梯子型（第5型。本採用＝判断(ab)・CEFRカタログ8）。談話課題糸＝自己提示／静的描写／語り／感情・評価／批評／統合（作業層）＋副タグ（虚構・結束条件句・ジャンル・支援条件・質フラグ）",
        "essence": "一人で、不在の読者に向けて、記述・物語・レビューを書き上げる。梯子は組み立ての複雑化（接続→結束の明示→ジャンル慣習→読者適合→効果）に宿り、「創作」は糸でなく全糸を貫く副次元である。並行対の口頭側は describing experience（型式標本338/247）。",
        "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED, "rows": rows,
        "discussion": DISCUSSION,
    }
    return {ACT: sheet}

if __name__ == "__main__":
    out = build()
    path = os.path.join(HERE, "catalog_p2_creative_writing.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sheet = out[ACT]
    from collections import Counter
    print(f"生成OK: {path}")
    print(f"行数: {len(sheet['rows'])} / DISCUSSION: {len(sheet['discussion'])}段落")
    print("レベル分布:", dict(Counter(r["level"] for r in sheet["rows"])))
