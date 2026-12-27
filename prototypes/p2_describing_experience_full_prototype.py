#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2柱（産出・談話構築）第一号範型：Sustained monologue: describing experience 28件の全数シート。

CEFRカタログ7。設計判断は引き継ぎ書§2に追記予定の(y)系（4論点(a)〜(d)の裁定）に基づく：
- (a) 総括系17件は留置＝範型母集団115件
- (b) 篩なし／ジャンル×談話課題の二層／構築梯子型（第5梯子型）
- (c) 第一号＝本スケール。共通器10列＋DISCUSSION 5段落を維持、
      exponents＝最小充足テクスト、delta＝組み立ての複雑化の読み
- (d) シート＝スケール（mode一様）、モード間並行対（型式標本247/338）は二行保持＋相互参照

談話課題タグ（THREADS）は作業層 ── シートの正式列にしない（正準記録ファイルの形式は範型完成後に判定）。
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SCALE = "Sustained monologue: describing experience"
FAMILY = ["叙述族"]  # 判断(ad)：系＝族。p2_threads.jsonのscales[SCALE]["族"]と照合
ACT = "叙述・経験の語り（第2柱：Sustained monologue: describing experience）"

# レベル順→No昇順（表示順の正準）
ORDER = [260, 261, 258, 259, 254, 255, 256, 257,
         248, 249, 250, 251, 252, 253,
         240, 241, 242, 243, 244, 245, 246, 247,
         239, 237, 238, 235, 236, 234]

# 談話課題タグ（作業層・正準化前。二層設計(b)の実地検証用）
THREADS = {
    "自己提示":   [260, 258, 254, 256],
    "静的描写":   [259, 255, 249, 252, 240, 237, 235],
    "語り":       [257, 248, 250, 251, 241, 243, 244, 245, 246, 247],
    "感情・評価": [261, 253, 239, 242, 238],
    "統合":       [236, 234],
}

# 副タグ（作業層。¶2の交差記録を判断(aa)で機械可読へ遡及昇格 ── 正準は data/p2_threads.json）
SUBTAGS = {
    "語り":       [242],  # 感情・評価糸の242は語りと交差
    "感情・評価": [252],  # 静的描写糸の252は評価の芽と交差
}

# モード間並行対（(d)裁定2。相手は Creative writing。247/338=完全同文・型式標本）
MODE_PAIRS = {254: 342, 249: 339, 250: 340, 240: 335, 242: 336, 247: 338, 237: 331}

R = {  # no -> (exponents, 場面, 組み立て, l1, delta)  列名は判断(dq)
260: (
 ["My name is Ken. I am ten years old. This is my father and my mother.",
  "I am from Japan. I like dogs."],
 "新しいクラスの初日のような場で、前もって用意しておいた言い方で、自分の名前・年齢・家族を言う。",
 "簡単な語と決まった言い方をそのまま使う（My name is Ken. I am ten years old.）。事前に準備できれば、という但し書きが原文にある。",
 "「10歳です」と主語を言わない日本語の形のまま、動詞や名詞から始める（×Ten years old.）── 英語では主語と be動詞を毎回言う（I am ten years old.）。",
 "自分を述べる梯子の最初の段で、この尺度のいちばん下の級。簡単な語と決まった言い方を使って、自分のこと（名前・年齢・家族など）を言う。事前に準備できれば、という但し書きがつく。同じ但し書きは、この尺度では A1 の No.259 にあり、ほかの尺度では A1 の二つの段にある（「情報のまとまった提供」No.272 ── 物の名と形・色を示す、「一緒に考える」No.955 ── 考えを述べて相手に尋ねる）。やりとりの側の同じ Pre-A1 には、自分のことを書いて伝える段がある（「自己に関する情報提供」No.650・687）。同じ Pre-A1 に、気持ちを言う梯子の最初の段（No.261）がある。",
),
261: (
 ["I am happy!", "I am tired."],
 "教室や家で、いまの気分を、表情や身振りを添えて一言で言う。",
 "happy・tired のような簡単な形容詞を、I am に続けて言う（I am happy!）。身振りを添えること（accompanied by body language）が原文にある。",
 "",
 "気持ちを言う梯子の最初の段。happy・tired のような簡単な形容詞に身振りを添えて、いまの気分を言う。この梯子の次の段は A2+ の No.253 で、あいだの A1・A2 に段はない。やりとりの側では、気分を言う段は A2 にある（「感情の表出」No.447 ── ごく基本的な決まり文句で気分を言う。Pre-A1 と A2 のあいだに A1 がある）。",
),
258: (
 ["I am Ken. I am a student. I live in a small town. I play tennis after school."],
 "初めて会った人に、自分のこと、ふだんしていること、住んでいる所を言う。",
 "原文は文の形を言わない。例に置いたのは、短い文を一つずつ並べる形（I am a student. I live in a small town.）── be動詞の文と、一般動詞の現在形の文。",
 "「学生です」のまま、a を落とす（×I am student）── 日本語には冠詞に当たる語がない。",
 "自分を述べる梯子で、Pre-A1 の No.260 の次の段。名前・年齢・家族から、自分のこと・していること・住んでいる所へ。No.260 にあった「事前に準備できれば」の但し書きは、この段にはない（同じ A1 の No.259 にはある）。同じ A1 に、ほぼ同じ題材の段が二つある ── 書く側の「創作の文章」No.346（自分と想像上の人物について、住んでいる所としていることを書く）と、やりとりの側の「事実情報の授受」No.575（自分と他の人について、住んでいる所などを尋ね、答える）。",
),
259: (
 ["I get up at seven. I eat breakfast with my family. I go to school by bus. In the evening, I watch TV and do my homework."],
 "授業の発表のような場で、前もって用意して、自分の一日の過ごし方を言う。",
 "簡単な文を一つずつ続ける（a series of simple sentences）。例に置いたのは、時を言う句（at seven / In the evening）を添えた現在形の文。事前に準備できれば、という但し書きが原文にある。",
 "「起きて、食べて、行って」と続ける日本語の形のまま、and で全部つないだ一文にする ── 英語では文を切って並べる（I get up at seven. I eat breakfast with my family.）。「7時に」「夕方に」の「に」が、英語では at seven / in the evening に分かれる。",
 "描く梯子の最初の段。日常生活の簡単な事柄を、簡単な語と基本的な句を使って、一連の簡単な文で言う。事前に準備できれば、という但し書きがつく（Pre-A1 の No.260 と同じ句）。同じ A1 の No.258（自分を述べる梯子）は、文の形も準備も言わない。様子を言う点は、「情報のまとまった提供」の同じ A1 の段（No.272 ── 物の名と形・色を示す。同じ但し書きを持つ）と近い。",
),
254: (
 ["There are four people in my family: my father, my mother, my sister and me. We live in a small flat near the station. I finished school two years ago, and now I work at a hotel."],
 "知り合ったばかりの人に、家族、住まい、学歴、いまの（または直近の）仕事のことを話す。",
 "例に置いたのは、There are で家族の人数を言う形と、済んだこと（finished）といまのこと（work）を過去形と現在形で言い分ける形。",
 "「家族は四人です」のまま、My family is four people と言う ── 英語では There are four people in my family と言う。「実家」「就職する」に当たる一語を探して止まる ── 英語では work at a hotel のような平易な句で言う。",
 "自分を述べる梯子で、A1 の No.258 の次の段（同じ A2 に No.256 がある）。自分のこと・住んでいる所から、家族・生活の状況・学歴・現在または直近の仕事へ、述べる題材が広がる。書く側の同じ級に、同じ題材を並べる段がある（「創作の文章」No.342 ── 一連の簡単な句と文で書く）。",
),
255: (
 ["My friend Sato is tall and very kind. He always helps me.",
  "Our town is quiet. It has a big park and an old bridge. I like walking there.",
  "I have a small blue bike. It is old, but I like it very much."],
 "友人、自分の町、持ち物について、どんな人・どんな所・どんな物かを、簡単な言葉で話す。",
 "原文が言うのは「簡単な言葉で」（in simple terms）まで。例に置いたのは、形容詞で様子を言う文（My friend Sato is tall and very kind.）と、has / I have で、あるものを言う文（It has a big park and an old bridge.）。",
 "初めて話に出す「大きな公園」に the をつける（×It has the big park）── 日本語には冠詞に当たる語がなく、a と the の使い分けが、人・場所・物を述べるときに一度に出てくる。",
 "描く梯子で、A1 の No.259 の次の段。日常生活の事柄から、人・場所・持ち物へ。「簡単な言葉で」（in simple terms）という限定がつく。質の尺度「言語運用の全般的範囲」の A2 の段が、同じ三つ（人・場所・持ち物）を並べる（No.1147）。",
),
256: (
 ["I am good at cooking. I make dinner every day, and my curry is famous in my family. But I am not good at sports — I can't run fast."],
 "自己紹介の続きのような場で、得意なことと、あまり得意でないこと（スポーツ・ゲーム・技能・科目など）を話す。",
 "例に置いたのは、be good at に動名詞を続ける形（I am good at cooking.）と、can't での言い換え（I can't run fast.）。",
 "「苦手」に当たる語を探して weak と言う ── 英語では not good at と言う（I am not good at sports）。「大したことないですが」という前置きを訳して入れる ── 英語で自分のことを述べるときには、この前置きは使わない。",
 "自分を述べる梯子の最後の段（同じ A2 に No.254 がある。A2+ から上に、この梯子の段はない）。得意なことと、あまり得意でないことを言う。No.254 は自分の境遇を述べ、こちらは自分にできること・できないことを述べる。",
),
257: (
 ["This weekend I am going to visit my grandmother. On Saturday we are going to make lunch together. On Sunday I am going to watch a movie with my friends."],
 "友人や同僚に、今度の週末や休みに何をするつもりかを、手短に話す。",
 "例に置いたのは、be going to で予定を言う形と、曜日を文の頭に置いて順に言う形（On Saturday … On Sunday …）。原文は「手短に」（briefly）と言う。",
 "「〜するつもりです」を、文ごとに I think I will と訳す ── 英語では、決めてある予定は be going to で言う（This weekend I am going to visit my grandmother.）。",
 "語る梯子の最初の段。週末や休暇に何をするつもりかを、手短に述べる。この梯子は、これからの予定を言う段から始まる ── 過去の出来事を語る段は A2+ から（No.248・250・251）。",
),
248: (
 ["Last Sunday we went to the sea. First, we swam for an hour. Then we had lunch on the beach. After that, we played volleyball. Finally, we watched the sun go down. It was a great day."],
 "友人に、先週の日曜に海へ行った話のような出来事を、したことを一つずつ挙げて話す。",
 "原文が言うのは、簡単な項目の列挙として語ること（in a simple list of points）。例に置いたのは、First / Then / After that / Finally で一つずつ区切り、過去形でそろえる形。",
 "「〜して、〜して、〜して」と続ける日本語の形のまま、and でつないだ一文にする ── 英語では First / Then / Finally で区切って並べる。",
 "語る梯子で、A2 の No.257 の次の段（同じ A2+ に No.250・251 がある）。物語を語ること、または何かを述べることを、簡単な項目の列挙として行う。質の尺度「話題の展開」の A2+ に、同じ文がある（No.1291）。質の尺度「一貫性・結束性」の A2+ の段も同じ句を持ち、そちらは、ごく頻繁に使うつなぎの言葉で簡単な文をつなぐことを言う（No.1307）。この尺度で、文や項目の並べ方を言う段は三つ ── A1 の No.259（一連の簡単な文）、この段（簡単な項目の列挙）、B1 の No.241（点の連なり）。",
),
249: (
 ["I work in a small office near my house. The people there are friendly, and we often eat lunch together. Next to our building there is a park. When it is sunny, I read there after lunch."],
 "知人に、自分の職場や通っている学校のような身の回りについて、そこにいる人、場所、仕事や勉強のことを話す。",
 "例に置いたのは、場所を言う句（near my house / Next to our building）と、when で習慣を添える文（When it is sunny, I read there after lunch.）。",
 "「近くに公園がある」のまま、公園を主語にして言おうとして止まる ── 英語では there is で言う（Next to our building there is a park.）。「職場の人」に当たる一語を探して止まる ── The people there で足りる。",
 "描く梯子で、A2 の No.255 の次の段（同じ A2+ に No.252 がある）。人・場所・持ち物から、身の回りの日常的な事柄（人、場所、仕事や学習の経験）へ。書く側の同じ級に、同じ文に「つながった文で」（in linked sentences）がついた段がある（「創作の文章」No.339）。",
),
250: (
 ["We had a festival at our school last week. Many families came. We sang songs, played games and sold food. Everyone had a good time."],
 "友人に、先週の学校の祭りのような出来事や活動について、短く話す。",
 "原文が言うのは、短く基本的に述べること（short, basic descriptions）。例に置いたのは、過去形の短い文を並べ、したことを and で続ける形（We sang songs, played games and sold food.）。",
 "",
 "語る梯子の A2+ の三つの段の一つ（ほかは No.248・251）。出来事や活動を、短く基本的に述べる。No.248 は語り方（項目の列挙）を言い、こちらは題材（出来事・活動）と、短く基本的であることを言う。書く側の同じ級に、近い文の段がある（「創作の文章」No.340 ── 出来事、過去の活動、個人的な経験を、ごく短く基本的に書く）。",
),
251: (
 ["I usually run in the morning before work — it wakes me up. Last year I ran in a small race for the first time. Next spring I want to try a longer one, so I am training three times a week."],
 "知人に、ランニングのような自分の続けていることについて、ふだんの習慣、これまでにしたこと、これからの計画を話す。",
 "原文が言うのは題材（計画と取り決め、習慣と日課、過去の活動、個人的な経験）。例に置いたのは、習慣を現在形、済んだことを過去形、これからのことを want to で言い、usually / Last year / Next spring で切り替えを示す形。",
 "",
 "語る梯子の A2+ の三つの段の一つ（ほかは No.248・250）。計画と取り決め、習慣と日課、過去の活動、個人的な経験を述べる。A2 の No.257 は予定だけ、No.250 は出来事と活動だけで、こちらは、これからのこと・ふだんのこと・済んだことを題材に並べる。「過去の活動と個人的な経験」は、書く側の同じ級の段と同じ句（「創作の文章」No.340）。",
),
252: (
 ["My new phone is bigger than my old one, and it is much faster. But the old one was easier to use, and the battery was better. I still keep it in my desk."],
 "友人に、新しい電話と前の電話のような二つの物や持ち物について、短く述べて比べる。",
 "原文が言うのは、簡単な描写の言葉を使うこと（simple descriptive language）と、手短に述べること（brief statements）。例に置いたのは、比較級（bigger than / easier）と、名詞を one で受ける形（my old one）。",
 "「古いのより新しいのが大きい」の順のまま言おうとして、比べる二つが逆になる ── 英語では、大きいほうを先に言う（My new phone is bigger than my old one）。「〜のほうが」をすべて more で言う（×more big）── 短い形容詞は -er（bigger）。",
 "描く梯子の A2+ の二つの段の一つ（もう一つは No.249）。物や持ち物について、簡単な描写の言葉で手短に述べ、比べる。この尺度で、比べることを言うのはこの段だけ。同じ A2+ で比べることを言う段は、ほかに二つある ── 「論の提示」No.286（なぜ一方を好むかを、簡単で直接的な比較で説明する）と、やりとりの側の「意見・見解の表明」No.473（簡単な言葉で、物や人を比べる）。選択肢を比べる段は B1+ にある（「提案・誘い・計画の相談」No.467、「問題・事情の説明」No.511）。",
),
253: (
 ["I like this cafe because the coffee is good and the music is quiet. I can read here for hours. But I don't like the chairs — they are hard, and my back hurts after an hour."],
 "友人に、行きつけのカフェのような身近なものについて、どこが好きでどこが嫌いかを説明する。",
 "例に置いたのは、好き・嫌いに because で理由を一つ続ける形（I like this cafe because the coffee is good and the music is quiet.）。",
 "「好きです」が対象を言わずに成り立つ日本語の形のまま、I like. で止まる ── 英語では好きなものを言う（I like this cafe）。「なんとなく」で理由を止める ── 英語では because で理由を一つ言う。",
 "気持ちを言う梯子で、Pre-A1 の No.261 の次の段（あいだの A1・A2 に、この梯子の段はない）。気分を一言で言うことから、あるものの何が好きか・嫌いかを説明することへ。「論の提示」の同じ級に、最初の句が同じ文の段がある（No.286 ── そこに、なぜ一方を好むかと、比較が加わる）。やりとりの側では、好き嫌いを言う段はもっと下の級にある（「意見・見解の表明」の A1 の No.480、A2 の No.448）── そちらは好き嫌いを言い、こちらは何が好きか・嫌いかを説明する。",
),
240: (
 ["I have played the guitar for five years. I practice at night, after everyone goes to bed, so I play quietly. My guitar was cheap, but it has a warm, soft sound. For me, playing is not about being good — it is the easiest way to forget a busy day."],
 "知人に、五年続けているギターのような、関心のある分野の身近な主題について話す。",
 "原文が言うのは、率直に述べること（straightforward descriptions）と、主題が関心分野のさまざまな身近なものであること。例に置いたのは、現在完了と for で続いていることを言い（I have played the guitar for five years.）、so / but で文をつなぎ、最後に自分にとっての意味を一言添える形。",
 "「5年やっています」のまま、現在形で言う（×I play the guitar for five years）── 英語では現在完了で言う（I have played the guitar for five years.）。「下手ですが」という前置きを訳して入れる ── 英語の趣味の説明では、この前置きは使わない。",
 "描く梯子で、A2+ の二つの段（No.249・252）の次の段。身の回りの日常的な事柄から、関心分野のさまざまな身近な主題へ。A2 の No.255 と A2+ の No.252 にあった「簡単な」（simple）という限定がなく、「率直な」（straightforward）記述になる。書く側の同じ級に、ほぼ同じ文の段があり、そちらには「詳細な」（detailed）がつく（「創作の文章」No.335）。この梯子の次の段は B2 の No.237 で、あいだの B1+ に段はない。",
),
241: (
 ["Let me tell you about my trip last autumn. First, we took an early train to the mountains. Then we walked for about three hours to a small lake. We had lunch there, and the water was so clear that we could see the fish. On the way back, it started to rain, so we ran to a little shop and drank hot tea. Finally, we caught the last bus home, wet but happy."],
 "友人や同僚に、去年の秋の旅行のような出来事を、起きた順に、止まらずに話す。",
 "原文が言うのは、点の連なりとして語ること（as a sequence of points）と、かなり流暢に（reasonably fluently）語ること。例に置いたのは、何の話かを先に言い（Let me tell you about my trip last autumn.）、First / Then / On the way back / Finally で順に進め、so … that と so で出来事をつなぐ形。",
 "",
 "語る梯子で、A2+ の三つの段（No.248・250・251）の次の段（同じ B1 に、語る梯子の段がほかに五つある ── No.243・244・245・246・247）。率直な物語や記述を、点の連なりとして、かなり流暢に語る。No.248 の「簡単な項目の列挙」が、「点の連なり」になる。質の尺度「話題の展開」の B1 に、同じ文がある（No.1290）。「流暢に」と原文が言うのは、この尺度ではこの段だけ。",
),
242: (
 ["Last month I gave my first presentation at work. Before it, I was really nervous — my hands were shaking, and I could not remember my first line. But when people started to nod, I felt calmer. In the end, my boss said it was clear and well prepared. I felt proud, and most of all, I felt glad that I did not run away from it."],
 "友人に、職場での初めての発表のような経験を、そのときの気持ちや反応を交えて、詳しく話す。",
 "原文が言うのは、詳しく語ること（detailed accounts）と、気持ちと反応を述べること。例に置いたのは、出来事の文と、そのときの気持ちの文を交互に置く形（my hands were shaking … I felt calmer … I felt proud）。気持ちの語を使い分ける（nervous / calmer / proud / glad）。",
 "",
 "気持ちを言う梯子で、A2+ の No.253 の次の段。好き嫌いの説明から、経験を詳しく語り、そのときの気持ちと反応を述べることへ。書く側の同じ級に、ほぼ同じ文の段があり、そちらには「詳しく」がなく、「簡単な、つながった文章で」がつく（「創作の文章」No.336）。やりとりの側の同じ級には、経験・気持ち・出来事をある程度詳しく書く段がある（「感情の表出」No.639 ── 手紙、No.678 ── オンラインの投稿）。",
),
243: (
 ["Something strange happened on my way home yesterday. The bus stopped very suddenly, and some bags fell from the seats. A car had turned into our street without looking. Nobody was hurt, but we had to wait for the police for almost an hour. I finally got home at nine, two hours late."],
 "家族や同僚に、帰り道にバスが急停止したような、予測できない出来事の詳細を話す。",
 "例に置いたのは、起きたことを順に過去形で述べ、その前に起きていたことを過去完了で言う形（A car had turned into our street without looking.）。",
 "「大変でした」とまとめて、何が起きたかを言わずに終える ── 英語では、何がどの順で起きたかを言う（The bus stopped very suddenly, and some bags fell from the seats.）。",
 "語る梯子の B1 の六つの段の一つ。事故のような予測できない出来事の詳細を語る。原文の「予測できない」（unpredictable）は、出来事にかかる語。同じ語は、質の尺度「言語運用の全般的範囲」の B1+ にある（No.1143 ── 予測できない状況を述べるのに十分な言葉の幅）。",
),
244: (
 ["The film is about an old man who travels across the country to find his brother. On the way, he meets people who slowly change him — a young driver, a singer, a boy with a dog. I expected a sad ending, but the last scene is full of hope. I almost cried, and I thought about the film for days."],
 "友人に、最近見た映画や読んだ本の筋を話し、自分がどう感じたかを言う。",
 "例に置いたのは、筋を現在形で語り（The film is about … he meets …）、関係詞で人物を短く説明し（an old man who travels across the country）、自分の反応は過去形で言う形（I almost cried）。",
 "",
 "語る梯子の B1 の六つの段の一つ。本や映画の筋を語り、自分の反応を述べる。自分の経験ではなく、読んだもの・見たものの筋を語る段は、この尺度でこの段だけ。書く側には、B1+ に、映画や本の簡単な評を書く段がある（「創作の文章」No.334）。",
),
245: (
 ["My dream is to open a small bakery in my hometown. I want to get up early, bake bread, and talk with my customers every morning. It will not be easy — I need money and experience. But I am saving now, and I hope I can start in five years."],
 "友人に、故郷で小さなパン屋を開くというような、自分の夢・希望・野心を話す。",
 "例に置いたのは、My dream is to / I want to で望みを言い、It will not be easy と難しさを添え、I hope で結ぶ形。",
 "「いつか〜できたらいいなと思います」の形のまま、仮定の言い方で言う ── 英語では My dream is to / I want to と言い切る（My dream is to open a small bakery in my hometown.）。",
 "語る梯子の B1 の六つの段の一つ。夢・希望・野心を述べる。これからのことを言う段は、A2 の No.257（週末や休暇の予定）、A2+ の No.251（計画と取り決め）に続いて三つめ。",
),
246: (
 ["Imagine one morning nobody in your city can speak. People write notes and draw pictures. The trains still run, the shops still open, but everything is slow and quiet. At first it feels strange, even a little scary. Then something interesting happens: people start to look at each other — really look — for the first time."],
 "友人や授業の聞き手に、ある朝、町の誰も話せなくなったらというような想像上の出来事、または実際の出来事を話す。",
 "例に置いたのは、Imagine で想像の話だと先に言い、そのあとは現在形でそのまま述べる形（People write notes and draw pictures.）。",
 "「〜としたら、〜としたら」と文ごとに仮定を言う日本語の形のまま、どの文にも if をつける ── 英語では、Imagine と一度言えば、あとはそのまま述べる。",
 "語る梯子の B1 の六つの段の一つ。現実の、または想像上の出来事を述べる。書く側の同じ級に、同じ句（real or imagined）を持つ段がある（「創作の文章」No.337 ── 出来事や最近の旅を、現実のものでも想像上のものでも書く）。",
),
247: (
 ["Once there was a young fisherman who lived by the sea. Every day he caught just enough fish for his family. One evening he found a gold bottle in his net, and a voice inside said, 'You have one wish.' The fisherman thought for a long time. Then he smiled and said, 'I wish for tomorrow to be like today.'"],
 "子どもや友人に、漁師と金の瓶の話のような物語を語って聞かせる。",
 "例に置いたのは、Once there was で始め、登場人物の言葉をそのまま入れ（a voice inside said, 'You have one wish.'）、結末の一言で終える形。",
 "「〜ということが分かりました」と、結末の意味を説明して終える日本語の作文の形のまま、最後に説明を足す ── 英語の物語では、結末の一言で終え（'I wish for tomorrow to be like today.'）、意味は聞き手に任せる。",
 "語る梯子の B1 の六つの段の一つで、この梯子の最後の級（B1+ から上に、この梯子の段はない）。物語を語る。原文は題材も条件も言わない。書く側の同じ級に、同じ文の段がある（「創作の文章」No.338）。",
),
239: (
 ["Finishing the race made me really happy — but not because of my time. In the middle of it, I almost stopped. My legs hurt, and I could not see the end. When I finally crossed the line, I understood something: I am stronger than I thought. That is why this race means so much to me."],
 "友人に、完走したレースのような自分の経験について、どう感じたかをはっきり言い、なぜそう感じたかを説明する。",
 "例に置いたのは、気持ちを言ったあとに、理由を別の文で述べ、That is why で気持ちに戻る形。not because of で、理由でないものを先に除く。",
 "「感動しました」で止めて、何がなぜそう感じさせたかを言わない ── 英語では because / That is why で理由を言う（That is why this race means so much to me.）。",
 "気持ちを言う梯子で、B1 の No.242 の次の段。気持ちと反応を述べることから、経験したことについての気持ちをはっきり言い、その気持ちの理由を説明することへ。この尺度の B1+ の段は、この一つだけ。",
),
237: (
 ["Photography is my hobby, and what interests me most is how light changes a city. In the early morning, the streets look soft and almost private, and long shadows give ordinary buildings real character. By noon, the same corner can look flat and crowded. That is why I keep returning to one place: the subject never changes, but the picture never repeats itself."],
 "知人や聞き手に、趣味の写真のような関心分野に関わる主題について、明快に、詳しく話す。",
 "原文が言うのは、明快で詳細であること（clear, detailed）と、主題が関心分野に関わる幅広いものであること。「詳細」は長さのことではない ── 例に置いたのは、一つの見方（光が街の見え方を変える）を先に言い、細部をその見方に沿って並べる形。様子を言う形容詞を使い分ける（soft / flat / crowded）。",
 "",
 "描く梯子で、B1 の No.240 の次の段（あいだの B1+ に、この梯子の段はない）。関心分野のさまざまな身近な主題についての率直な記述から、関心分野に関わる幅広い主題についての、明快で詳細な記述へ。書く側の同じ級に、ほぼ同じ文の段がある（「創作の文章」No.331 ── そちらは「さまざまな主題」）。質の尺度「話題の展開」の B2 に、明快な記述や語りを、詳細と例で裏づけて展開する段がある（No.1283）。",
),
238: (
 ["Moving abroad at twenty-five changed the direction of my life. At the time, it simply felt like an adventure. Looking back, it was the year I learned to live with uncertainty. Small daily battles — opening a bank account, making my first phone call in English — taught me more about myself than any success has. That year did not just give me memories; it gave me a way of facing the unknown."],
 "友人や聞き手に、二十五歳での海外移住のような出来事や経験が、自分にとってどんな意味を持つかを、詳しく話す。",
 "例に置いたのは、当時の見方（At the time）といまの見方（Looking back）を並べ、その経験から得たものを言う形（taught me … / it gave me …）。",
 "「いい経験になりました」とまとめて終える ── 英語では、何を学び、何を得たかを言う（it gave me a way of facing the unknown）。",
 "気持ちを言う梯子の最後の段で、B1+ の No.239 の次の段。気持ちの理由の説明から、出来事や経験の個人的な意味を、詳しく述べることへ。「出来事や経験の個人的な意味」は、やりとりの側の同じ級の二つの段と同じ句（「感情の表出」No.431 ── 会話、No.630 ── 手紙）。そちらは感情の度合いを伝えることと並べて言い、こちらには「詳しく」（in detail）がつく。",
),
235: (
 ["The slow decline of local shopping streets is usually blamed on online stores, but the reality is more complicated. Rents rise while the population ages; the owners' children move away and choose other careers; and the customers who say they love the old shops quietly buy elsewhere. Any one of these pressures might be survivable. Together, they form a silent weight that empties one shop after another."],
 "講演や議論の場で、商店街の衰退のような複雑な主題について、明快に、詳しく話す。",
 "例に置いたのは、ふつうの見方を先に示して退け（is usually blamed on online stores, but the reality is more complicated）、要因を一つずつ並べ、最後にまとめて言い直す形（Together, they form …）。",
 "",
 "描く梯子の最後の段で、B2 の No.237 の次の段（あいだの B2+ に、この梯子の段はない）。主題が、関心分野の身近なもの（B1 の No.240）、関心分野に関わる幅広いもの（No.237）から、複雑なものになる。「明快で詳細な」は No.237 と同じ。複雑な対象を詳しく述べる点は、「情報のまとまった提供」の同じ C1 の段（No.263 ── よく似たもののあいだの区別を明確に伝える）と近い。同じ C1 に、記述と語りを一つの段で言う No.236 がある。",
),
236: (
 ["Let me describe how our town changed after the factory closed — in three stages. First, the economic stage: jobs disappeared, and young families moved away. Second, the social stage: the summer festival lost its volunteers, and the school lost a whole class. But there is a third stage, which visitors rarely notice: empty buildings slowly turned into studios and cafes, and newcomers arrived with unfamiliar ideas. So the closing of the factory was an ending — but it was also, unexpectedly, a beginning."],
 "講演やまとまった話の場で、工場の閉鎖のあとの町の変化のような主題について、下位のテーマを組み込み、特定の点を展開し、ふさわしい結論で締めくくる。",
 "原文が言うのは、下位のテーマを組み込むこと、特定の点を展開すること、ふさわしい結論で締めくくること。例に置いたのは、話の区切りを先に言い（in three stages）、First / Second / a third stage で区切りを示し、So で結論を言う形。",
 "",
 "四本の梯子のどれか一本の段ではなく、記述と語りを一つの段で言う（elaborate descriptions and narratives）。入念な記述や語りをし、下位のテーマを組み込み、特定の点を展開し、ふさわしい結論で締めくくる。質の尺度「話題の展開」の C1 に、ほぼ同じ文がある（No.1277）。同じ C1 に、描く梯子の最後の段（No.235）がある。",
),
234: (
 ["My grandmother's kitchen was a small country with its own laws. Time moved differently there: it was measured not in minutes but in the colour of onions in the pan. She never opened a recipe book; she read the food the way sailors read the sky. And when the lid finally came off, the steam carried the whole history of our family into the room."],
 "朗読会やスピーチのような場で、祖母の台所の思い出のような題材について、明快に、よどみなく、入念に、しばしば聞き手の印象に残るように述べる。",
 "原文が言うのは、明快で、よどみなく、入念で、しばしば印象に残ること。「印象に残る」（memorable）は飾りのことではない ── 例に置いたのは、一つの見立て（台所を一つの国に見立てる）を最後まで通す形。",
 "",
 "この尺度のいちばん上の級で、C1 の No.236 の次の段。四本の梯子のどれか一本の段ではない。明快で、よどみなく、入念で、しばしば印象に残る記述をする。原文は題材を言わず、述べ方の質だけを言う。「明快で、よどみなく」（clear, smoothly flowing）は、同じ C2 の書く側の二つの段と同じ句（「創作の文章」No.325、「報告と小論」No.350）で、質の尺度「一貫性・結束性」では C1 の段にある（No.1297）。",
),
}

DISCUSSION = [
 # ¶1 背骨＝構築梯子（仮・第5梯子型）
 "この28件の梯子は、管理課題（第1柱の管理梯子型）にも型の履行（定型履行型）にも宿らない。宿っているのは**談話の組み立ての複雑化**である：準備した定型句・孤立句（Pre-A1）→ 単文の連なり（A1）→ 話題領域の拡張（A2）→ 列挙 list of points（A2+・248）→ 点の連なり sequence of points（B1・241）→ 出来事＋感情の二重線と理由づけ（B1〜B1+・242/239）→ 意味づけ personal significance（B2・238）→ 下位テーマ統合と結論の締め（C1・236）→ 聞き手の記憶に残る効果（C2・234）。各段はCEFRの原文語彙（list / sequence / detailed / significance / integrating sub-themes / memorable）がそのまま段名になる。これを**構築梯子型**として第5の梯子型に立てる ── 本範型の承認と第二号（Creative writing）での再現を経て、ladder_templates 第三層への追記をもって本採用（判断(ab)・CEFRカタログ8）。deltaの読みは「組み立ての複雑化」、背骨はこの段名列、型固有必須項目は（i）段名のCEFR原文語彙への係留（ii）談話課題糸の記録（iii）モード間並行対の記録、型式標本は247（語りの自立）と238（意味づけ）。",
 # ¶2 糸の構造（二層設計の実地）
 "スケール内部には談話課題の糸が4本＋統合が走る（作業タグ、正準化は課題層ファイル新設時）：**自己提示**（260→258→254→256。第1柱「自己に関する情報提供」と地続きの下段専用糸）、**静的描写**（259→255→249→252→240→237→235。対象の幅→比較→観点の一貫→複雑さ、と解像度が上がる）、**語り**（257→248→250→251→241→243→244→245→246→247。未来の予定に始まり、過去・習慣・不測の出来事・作品の再話・想像を経て、247「物語る」で素材から自立する）、**感情・評価**（261→253→239→242→238。気持ちの表出→好悪の説明→理由→意味づけ。第1柱「感情の表出」（叙述解像度）および「意見・見解の表明」評価相（253↔480/448）との柱間接続点）、**統合**（236→234。B2以降、糸の区別は観点の下に薄れ、C1で下位テーマ統合として合流する）。糸は多対多で交差する（242は語り×感情、252は描写×評価の芽）── 第1柱の「比較の三つ巴蝶番」と同型の現象がスケール内でも起きており、二層（ジャンル×談話課題）の設計を支持する。",
 # ¶3 mode
 "mode は全行「口頭」（Sustained monologue）で一様 ── シート＝スケール（mode一様）の裁定どおり。書面側の対は Creative writing にあり、**モード間並行対7組**（254↔342・249↔339・250↔340・240↔335・242↔336・247↔338・237↔331、いずれも同一レベル）を確認、うち**247/338「Can narrate a story.」は完全同文＝型式標本**。対はスケール再掲重複対（第1柱466/512型）の第2柱・モード間版として二行保持＋相互参照で扱う。口頭固有の課題は**時間拘束**：推敲できない一方向の時間の中で結束を保つ（241の fluently が本スケール唯一の流暢さ明記であることが内部証拠）。書面側は同じ課題を推敲可能性と明示結束（Creative writing 333 の chronological signalling）で解く ── mode の差は課題の差でなく解法の差、というのが並行対の読みである。なお第1柱の窓口 No.680（書面・オンライン投稿）は本スケール（口頭）でなく叙述**課題**を指すと読むのが正確で、課題層の正準化時に参照の張り替えを検討する。",
 # ¶4 L1注意（日本語の元の形を添えられる項目だけ。カタログ60第2便で l1 に合わせて書き直した）
 "L1注意は、級が上がるにつれて、指す形の大きさが変わる。**下段（〜A2）＝文の形**：主語と be動詞（260）、冠詞（258・255）、「〜て」の連鎖を一文に写すこと（259）、「家族は四人です」「苦手」「〜するつもり」のような日本語の言い方の直訳（254・256・257）。**中段（A2+〜B1）＝文のつなぎ方と言い切り方**：「〜して、〜して」の連鎖を First / Then で区切ること（248）、「近くに〜がある」と比べる順（249・252）、「5年やっています」の現在完了（240）、「いつか〜できたら」「〜としたら」の仮定の形（245・246）、「なんとなく」「大変でした」で止めること（253・243）、結末を説明で締めること（247）。**上段（B1+〜B2）＝まとめの決まり文句**：「感動しました」「いい経験になりました」で止め、理由や得たものを言わないこと（239・238）。日本語の元の形を添えられない項目は `l1` に置いていない ── 10行（261・250・251・241・242・244・237・235・236・234）は `l1` が空で、C1・C2 の3行はすべて空である。相槌を待ちながら進める語り、感情や意味を聞き手の推測に任せる語り、といった日本語の語り方の性質についての読みは、日本語の形を示せないので、`l1` から外した。",
 # ¶5 シート主軸と行の宣言（カタログ60第2便で宣言に合わせて書き直した）
 "シート主軸は話題の展開と言語運用の全般的範囲の二本。A2+ から上は話題の展開が受ける ── 原典の質の尺度「話題の展開」が、この尺度の三つの段と同じ文で書かれている（248＝No.1291、241＝No.1290、236 と No.1277 はほぼ同じ文）。総括尺度は、B1・B2・C1 で、主題の幅を言う段（240・237・235）の句と、その級の話題の展開の段の句を、一つの文にしている（No.230・229・227）。A2 までは言語運用の全般的範囲が受ける ── 話題の展開の尺度は A2+ から始まり、それより下の段は、何について述べられるか（自分、人、場所、持ち物）と、使える言葉の幅（簡単な語、決まった言い方）で書かれている。話題の展開を主軸に持つ枚は、この枚のほかに六枚ある（第2部の創作の文章・論の提示・報告と小論・聴衆への講演、第1部の意見・見解の表明・経験・出来事の叙述）。行の宣言は28行のうち18行で、言語運用の全般的範囲11行、話題の展開6行、一貫性・結束性3行（248・241・234）、流暢さ1行（241）、叙述の正確さ1行（239）、足りない言葉の補い1行（261）。社会言語的適切さを宣言する行はない。気持ちを述べる段のうち 242・238 は、原文が詳しさを言う（242 の detailed accounts、238 の in detail）が、それを同じ語・同じ句で言う尺度の段がないので、行の宣言がない ── 242（B1）には、詳しく述べることを言う段が、同じ級にも隣の級にもない。238（B2）は、話題の展開の No.1283 と重なるのが detail の一語だけで、述べる対象（出来事や経験の個人的な意味）も、No.1283 の言う記述や語りと違う。同じ B2 の 237 は、No.1283 と clear・description・detail の三語を共有するので宣言できる。最上段（234）は、原文が題材を言わず、述べ方の質だけを言う（clear, smoothly flowing, elaborate, memorable）。それでも「記述をする」という行為を言うので、質だけを言う行ではない。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "260": ["using simple words/signs and formulaic expressions", "provided they can prepare in advance"],
    "261": ["using simple adjectives", "accompanied by body language"],
    "258": [],
    "259": ["simple aspects", "in a series of simple sentences", "using simple words/signs and basic phrases", "provided they can prepare in advance"],
    "254": [],
    "255": ["in simple terms"],
    "256": [],
    "257": ["briefly"],
    "248": ["in a simple list of points"],
    "249": ["everyday aspects"],
    "250": ["short, basic descriptions"],
    "251": [],
    "252": ["simple descriptive language", "brief statements"],
    "253": [],
    "240": ["straightforward", "familiar subjects", "within their field of interest"],
    "241": ["reasonably fluently", "straightforward", "as a sequence of points"],
    "242": [],
    "243": [],
    "244": [],
    "245": [],
    "246": [],
    "247": [],
    "239": [],
    "237": ["related to their field of interest"],
    "238": ["in detail"],
    "235": [],
    "236": [],
    "234": ["often memorable"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。理由は data/eval_axis_grounds.json が行ごと・軸ごとに持つ。
QUALITY_AXES = {
    "260": ["言語運用の全般的範囲"],
    "261": ["足りない言葉の補い", "言語運用の全般的範囲"],
    "258": ["言語運用の全般的範囲"],
    "259": ["言語運用の全般的範囲"],
    "254": [],
    "255": ["言語運用の全般的範囲"],
    "256": [],
    "257": ["言語運用の全般的範囲"],
    "248": ["話題の展開", "一貫性・結束性"],
    "249": [],
    "250": ["言語運用の全般的範囲"],
    "251": ["言語運用の全般的範囲"],
    "252": ["言語運用の全般的範囲"],
    "253": [],
    "240": ["話題の展開"],
    "241": ["流暢さ", "話題の展開", "一貫性・結束性"],
    "242": [],
    "243": ["言語運用の全般的範囲"],
    "244": [],
    "245": [],
    "246": [],
    "247": [],
    "239": ["叙述の正確さ"],
    "237": ["話題の展開", "言語運用の全般的範囲"],
    "238": [],
    "235": ["話題の展開"],
    "236": ["話題の展開"],
    "234": ["一貫性・結束性"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）
QAX_UNAPPLIED = {
    "254": "家族、生活の状況、学歴、現在または直近の仕事を述べる",
    "256": "得意なことと、あまり得意でないことを言う",
    "249": "身の回りの日常的な事柄（人、場所、仕事や学習の経験）を述べる",
    "253": "あるものの何が好きか・嫌いかを説明する",
    "242": "経験を詳しく語り、そのときの気持ちと反応を述べる",
    "244": "本や映画の筋を語り、自分の反応を述べる",
    "245": "夢・希望・野心を述べる",
    "246": "現実の、または想像上の出来事を述べる",
    "247": "物語を語る",
    "238": "出来事や経験の個人的な意味を、詳しく述べる",
}


def build(root="."):
    desc = json.load(open(os.path.join(ROOT, "data", "descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(ROOT, "data", "working_translations_1224.json"), encoding="utf-8"))
    # 全数性：スケール所属集合＝ORDER集合（スケール所属集合での内部健全性確認。帳簿正準はdata/p2_inventory_132to7.json、正式照合はrestore.py ── 判断(ah)）
    members = {int(no) for no, d in desc.items() if d.get("scale") == SCALE}
    assert members == set(ORDER), f"全数性不一致: {members ^ set(ORDER)}"
    assert len(ORDER) == 28
    # 糸タグの完全分割（作業層の自己検証）
    tagged = [n for v in THREADS.values() for n in v]
    assert sorted(tagged) == sorted(ORDER), "糸タグが完全分割でない"
    # 糸の正準照合（判断(aa)：jsonが正準、pyはassertで追随 ── mode_pairs方式）
    th = json.load(open(os.path.join(ROOT, "data", "p2_threads.json"), encoding="utf-8"))["scales"][SCALE]
    assert th["族"] == FAMILY, "FAMILYがp2_threads.jsonの族宣言と不一致"
    assert {k: sorted(v) for k, v in THREADS.items()} == {k: sorted(v) for k, v in th["主タグ"].items()}, "THREADSがp2_threads.jsonと不一致"
    assert {k: sorted(v) for k, v in SUBTAGS.items()} == {k: sorted(v) for k, v in th["副タグ"].items()}, "SUBTAGSがp2_threads.jsonと不一致"
    rows = []
    for no in ORDER:
        d = desc[str(no)]
        ex, scene, hw, l1, delta = R[no]
        # 書く側の同じ級の段（MODE_PAIRS）は、delta の文の中に書いてある。帳簿の語を機械で足さない（判断(dr)）。
        if no in MODE_PAIRS:
            assert f"No.{MODE_PAIRS[no]}" in delta, f"書く側の段 No.{MODE_PAIRS[no]} が delta にない: {no}"
        rows.append({
            "mode": "口頭", "level": d["level"], "no": no,
            "en": d["en"], "jp": tr[str(no)],
            "exponents": ex, "場面": scene, "組み立て": hw, "l1": l1, "delta": delta,
        })
    sheet = {
        "title": "叙述・経験の語り（Sustained monologue: describing experience）── 第2柱第一号範型・全数シート",
        "scope": "全数（28件。口頭28 ── mode一様、(d)裁定1）",
        "type": "第2柱（産出・談話構築）。梯子型＝構築梯子型（第5型。仮設＝CEFRカタログ7、本採用＝判断(ab)・CEFRカタログ8）。談話課題糸＝自己提示／静的描写／語り／感情・評価／統合（作業層）",
        "essence": "一人で、時間軸と観点をもった談話を組み立てて、経験・出来事・対象を聞き手に手渡す。梯子は組み立ての複雑化（定型句→列挙→点の連なり→意味づけ→統合→効果）に宿る。第1柱の窓口はNo.680（経験・出来事の叙述）。",
        "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED, "rows": rows,
        "discussion": DISCUSSION,
    }
    return {ACT: sheet}

if __name__ == "__main__":
    out = build()
    path = os.path.join(HERE, "catalog_p2_describing_experience.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sheet = out[ACT]
    from collections import Counter
    print(f"生成OK: {path}")
    print(f"行数: {len(sheet['rows'])} / DISCUSSION: {len(sheet['discussion'])}段落")
    print("レベル分布:", dict(Counter(r["level"] for r in sheet["rows"])))
