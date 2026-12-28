#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2柱（産出・談話構築）第六号範型：Addressing audiences 18件の全数シート。

CEFRカタログ11・判断(af)(ag)。裁定：
- 並行対3件採用（305↔359／303↔356／299↔354、いずれも同レベル・同文級）── 論証族4対へ
- 305/303/299は論証族・論構造糸（糸保存の不変条件による強制）
- 段差の読み直し：軸はoral/writtenでなく準備・推敲可能性（即応口頭＜準備済み口頭≈推敲書面）
- 303↔277＝口頭×口頭のスケール再掲重複対（第2柱初。mode_pairsに載せず二行保持＋相互参照）
- 講演族は立てない（判断(ag)）：本スケール＝論証族宣言＋固有糸2本（講述・質疑応答）の初の口頭束スケール
- 質疑応答7行は副タグでなく独立の糸（A2〜C2のほぼ全段でプレゼン行と並走＝複数梯子の形式的証拠）
- 質フラグ0件 ── 口頭4スケール目もゼロ
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SCALE = "Addressing audiences"
ACT = "聴衆への講演（第2柱：Addressing audiences）"
FAMILY = ["論証族"]  # 判断(ag)：講演族は立てない。論証族宣言＋固有糸（講述・質疑応答）
SYSTEM = "論証族"

# レベル順→No昇順（表示順の正準）
ORDER = [314, 312, 313, 310, 311, 308, 309, 307, 305, 306, 303, 304, 299, 300, 301, 302, 297, 298]

# 談話課題糸（正準は data/p2_threads.json、本表はbuild()内assertで照合）
THREADS = {
    "講述":     [314, 312, 308, 297],
    "質疑応答": [313, 311, 309, 306, 304, 302, 298],
    "理由づけ": [310],
    "比較考量": [307, 301],
    "論構造":   [305, 303, 299, 300],
}
SUBTAGS = {
    "儀礼定型":   [314],
    "支援条件":   [313],
    "比較考量":   [305],
    "流暢さ明記": [306, 304, 302],
}

# モード間並行対（口頭側の実装。相手は Reports and essays、判断(af)）
MODE_PAIRS = {305: 359, 303: 356, 299: 354}

R = {  # no -> (exponents, 場面, 組み立て, l1, delta)  列名は判断(dq)
314: (
 ["Good evening, everyone. This is Mr Sato. He is our new teacher. He is from Osaka. Welcome, Mr Sato!", "Please stand up and take your glass. Today is a big day for Ken and Aya. To Ken and Aya!"],
 "式や集まりの始めに、用意したごく短い原稿を使って、練習してきた一言を述べる（新しい先生を紹介する、乾杯の音頭を取る）。",
 "決まった言い方をそのまま使う。原稿を用意し、読み上げてよい ── その場で作ることは求められない。",
 "「僭越ながら」「つたない挨拶ですが」と自分を下げる前置きを、そのまま訳して入れる ── 英語の紹介は、事実から入る（This is Mr Sato. He is our new teacher.）。乾杯は To Ken and Aya! の一句で足りる。",
 "発表の梯子の最初の段で、この尺度のいちばん下の級。ごく短い準備済みの原稿を使い、練習した一言を述べる（人を改まって紹介する、乾杯の音頭を取る）。人を紹介することは、やりとりの側の同じ級にもある（「挨拶・別れ・安否」No.451 ── 紹介をし、基本の挨拶を使う）。そちらは相手と交わす挨拶、こちらは聴衆の前で原稿を使って述べる一言。",
),
312: (
 ["Today I will talk about my town. It is small, but it has a big park and a long river. In summer, we have a festival by the river. Many people come. I like my town very much. Thank you for listening."],
 "授業や集まりで、自分の町のような身近な主題について、練習してきた短い発表をする。",
 "基本の文を並べる（It is small, but it has a big park and a long river.）。主題は身近なものに限られ、練習してあることが前提になる。",
 "「小さいけれど公園があって、夏には祭りがあって」と一文に続ける ── 英語では短い文に切る（In summer, we have a festival by the river. Many people come.）。「以上です」を That's all. と訳して終える ── 発表の締めには決まった言い方がある（Thank you for listening.）。",
 "発表の梯子で、A1 の No.314 の次の段。練習した一言から、身近な主題についての発表へ。発表は短く、練習済みで、基本的なものに限られる（short, rehearsed, basic）。同じ A2 に、質問を受ける梯子の最初の段（No.313）がある。",
),
313: (
 ["Sorry, could you say that again, please? ... Ah, my favourite place. My favourite place is the park. Yes, the park near my house.", "One more time, please. ... The festival? It is in August. Au-gust. Yes."],
 "発表のあと、聞き手からの単純な質問に答える。聞き取れなければ繰り返してもらい、答え方に助けを借りることができる。",
 "繰り返しを頼む決まった言い方（Sorry, could you say that again, please?）。質問の語を自分で繰り返して確かめてから、答える（The festival? It is in August.）。",
 "「えっと」と言う間に、英語では Ah / Well を置く。「はい」とだけ答える日本語の形のまま Yes で終える ── 一語でも中身を足す（Yes, the park near my house.）。",
 "質問を受ける梯子の最初の段。発表のあとの、単純な追加の質問に答える。但し書きが二つつく ── 繰り返しを頼めること、答えの言い方に助けがあること。繰り返しを頼む言い方そのものは、やりとりの側の段にある（「明確化・繰り返しの要求」No.743 ── 分からないとき、ごく簡単に繰り返しを頼む。A2+）。答えの言い方への助けという但し書きは、改まった話し合いで意見を言う段にもある（「意見・見解の表明」No.501。A2+）。同じ A2 に、発表の梯子の No.312 がある。",
),
310: (
 ["I want to study in Australia next year. I have two reasons. First, I can use English every day. Second, my uncle lives there, so I can ask for help. That is my plan."],
 "授業や集まりで、来年の留学の計画のような日常の話題について、練習してきた短い発表をし、意見・計画・行動の理由を手短に添える。",
 "理由の数を先に言い、一つずつ挙げる（I have two reasons. First ... Second ...）。理由は一文ずつでよい。",
 "「なぜなら〜だし、〜だから」と一文に続けて、どれが何の理由か分からなくなる ── 英語では First / Second で一つずつ文にする（First, I can use English every day. Second, my uncle lives there, so I can ask for help.）。",
 "理由を言う梯子の段（この尺度では、この梯子はこの一段だけ）。日常の話題についての短い練習済みの発表に、意見・計画・行動の理由と説明を手短に添える。発表の梯子の A2 の No.312 と比べると、主題が「身近な」から「日常生活に関わる」になり、理由と説明が加わる。後半と同じ言い方が、「論の提示」の B1 にある（No.284 ── 意見・計画・行動について、理由と説明を手短に述べる）。同じ A2+ に、質問を受ける梯子の No.311 がある。",
),
311: (
 ["Good question. The trip was three days. ... Yes, we went by train. ... The hotel? It was small, but very clean."],
 "発表のあと、聞き手からの少数の単純な質問に、助けを借りずに答える。",
 "質問を受けたときの決まった言い方（Good question.）と、短い答え（Yes, we went by train.）。「限られた数の」は、答えられる質問の数に上限があるという意味で、数を管理する技能のことではない。",
 "「そうですね…」を Yes, ... と訳して答え始める ── Yes は、質問への「はい」という答えに聞こえる。答えを考える間は、Good question. で作れる。",
 "質問を受ける梯子で、A2 の No.313 の次の段。No.313 の二つの但し書き（繰り返しを頼めること、答えの言い方への助け）がなくなり、自力で答える。残る限定は、質問の数（a limited number of）と、質問が単純であること（straightforward）。同じ A2+ に、理由を言う梯子の No.310 がある。",
),
308: (
 ["Today I will explain our plan for the school festival. There are three points: the place, the food, and the money. First, the place. We will use Room 12, because it is near the entrance. Second, the food. We will sell curry and rice; one plate will be three hundred yen. Third, the money. We need about twenty thousand yen, and the club will pay half. That is the plan. Thank you."],
 "授業や職場で、文化祭の計画のような自分の分野の身近な話題について、準備した発表をし、要点をほぼ正確に説明する。",
 "要点の数を先に言い、番号をつけて順に述べる（There are three points: the place, the food, and the money. First, the place.）。聞き手がたいてい難なく追える明確さと、要点の説明がほぼ正確であること（with reasonable precision）が求められる。",
 "「いろいろあるんですけど」から話し始める ── 英語では、要点の数を先に言う（There are three points.）。",
 "発表の梯子で、A2 の No.312 の次の段（あいだの A2+ に、この梯子の段はない）。短い練習済みの発表から、自分の分野の身近な話題についての、準備した発表へ。求められることが二つ加わる ── 聞き手がたいてい難なく追えること、要点がほぼ正確に説明されること。前者と同じ句は、「論の提示」の B1+ の段（No.281）と、質の尺度「話題の展開」の B1+ の段（No.1288）にある。後者と同じ句は、「情報のまとまった提供」の B1+ の段（No.268）と、質の尺度「叙述の正確さ」の B1+ の段（No.1317）にある。どちらも、この尺度では B1 で求められる。この梯子の次の段は C2 の No.297 で、あいだの B1+ から C1 に段はない ── そのあいだの発表の段は、比べて選ぶ梯子と論を組み立てる梯子にある。同じ B1 に、質問を受ける梯子の No.309 がある。",
),
309: (
 ["Could you speak a little more slowly, please? ... I see. The cost is about fifty thousand yen for one term. That includes the books."],
 "発表のあと、聞き手からの質問に答える。質問が速くて聞き取れないときは、繰り返しを頼む。",
 "速い質問を、ゆっくり言い直してもらう言い方（Could you speak a little more slowly, please?）。聞き取ってから答える（I see. The cost is about fifty thousand yen for one term.）。",
 "「もう一度お願いします」と、繰り返しだけを頼む ── 質問が速くて聞き取れないときは、英語では速さのほうを言う（Could you speak a little more slowly, please?）。",
 "質問を受ける梯子で、A2+ の No.311 の次の段。質問の数と単純さの限定がなくなる。残るのは、質問が速く言われたときは繰り返しを頼まなければならないことがある、という但し書き。繰り返しを頼む言い方は、やりとりの側の段にある（「明確化・繰り返しの要求」No.743。A2+）。相手の言い方が速ければ繰り返しを頼むことがある、という同じ句の但し書きは、準備した面接をする段にもある（「事実情報の授受」No.591。B1+）。同じ B1 に、発表の梯子の No.308 がある。",
),
307: (
 ["The two phones look similar, and the price is almost the same. The difference is the battery and the camera. Model A works for two days without charging, but the camera is simple. Model B has a very good camera, but you must charge it every night. If you travel a lot, Model A is better; if you take many photos, choose Model B."],
 "職場や授業で、二つの製品（や国・地域、計画）の似ている点と違う点を、準備した発表でまとめて述べる。",
 "比べる言い方（similar ... The difference is ... A ..., but B ...）と、条件で使い分ける言い方（If you travel a lot, Model A is better）。",
 "「AもBもいいんですけど」と二つを並べて終える ── 英語では、何が違うかを名詞で先に言う（The difference is the battery and the camera.）。",
 "比べて選ぶ梯子の、この尺度での最初の段。自分の分野の身近な話題についての準備した発表で、似ている点と違う点（製品、国や地域、計画のあいだの）をまとめて述べる。同じ B1+ で選択肢を比べることを言う段が、やりとりの側にある（「提案・誘い・計画の相談」No.467、「問題・事情の説明」No.511）。「論の提示」の比べて選ぶ梯子は、A2+ の No.286 と B2 の No.280 の二段で、B1+ に段がない。この尺度の B1+ には、質問を受ける梯子の段がない。",
),
305: (
 ["Should our office move to a four-day week? Let me give the arguments on both sides. In favour: people rest better, sick days go down, and good workers stay longer. Against: customers cannot reach us on Fridays, and some projects will move more slowly. Each option has a price. A four-day week costs us speed; a five-day week costs us people. My own view is that people are harder to replace than speed."],
 "会議や授業で、週四日勤務に移るべきかのような論点について、賛成と反対の理由、選択肢の利点と欠点を挙げる、準備した明快な発表をする。",
 "賛成の理由と反対の理由を、同じ形で並べる（In favour: ... Against: ...）。選択肢ごとに、利点と欠点を言い切る（A four-day week costs us speed; a five-day week costs us people.）。",
 "「賛否両論あるかと思いますが」と言って、判断を聞き手に預ける ── 英語の発表では、両方の理由を自分で挙げ、そのあとに自分の見解を一文で言う（My own view is that people are harder to replace than speed.）。",
 "論を組み立てる梯子の、この尺度での最初の段。準備した明快な発表で、ある見解への賛成と反対の理由を挙げ、いくつかの選択肢の利点と欠点を挙げる。書く側の同じ級に、同じ二つの句を持つ段がある（「報告と小論」No.359）。「論の提示」の同じ級の段は、あとのほうの句を持つ（No.280 ── 選択肢の利点と欠点を挙げて見解を説明する）。質の尺度「話題の展開」の B2 にも、同じ句がある（No.1285）。同じ B2 に、質問を受ける梯子の No.306 がある。",
),
306: (
 ["Yes — three questions, one by one. First, the cost: about two million yen in the first year. Second, the schedule: we start in April and finish before the summer. And your third point, about the staff — that is the hardest one. We will need two more people, and I will come back to that in a moment."],
 "発表のあと、聞き手から続けて出る質問を、自分にも聞き手にも負担にならない流暢さで、次々に受ける。",
 "質問が複数あるときは、順番を言って一つずつ答える（three questions, one by one. First, the cost ...）。すぐに答えられない点は、あとで戻ると言う（I will come back to that in a moment.）。",
 "「後ほど」と言ったまま戻らない ── 英語では、あとで戻ることを言葉にして、実際に戻る（I will come back to that in a moment.）。",
 "質問を受ける梯子で、B1 の No.309 の次の段（あいだの B1+ に、この梯子の段はない）。繰り返しを頼むことがある、という但し書きがなくなり、一連の質問を、ある程度の流暢さと自発性をもって受ける。目安は、自分にも聴衆にも負担にならないこと。「ある程度の流暢さと自発性をもって」（with a degree of fluency and spontaneity）は、質の尺度「流暢さ」の B2 の段と同じ句（No.1327。そちらも、どちらの側にも負担をかけないことを言う）。「公共アナウンス」の同じ級の段も、近い句を持つ（No.292 ── 受け手に負担をかけない、ある程度の明瞭さ・流暢さ・自発性）。同じ B2 に、論を組み立てる梯子の No.305 がある。",
),
303: (
 ["My talk has three parts, and I will give you the main point now, at the start: we should keep the city library open in the evening. Part one shows who actually uses it — the key figure is this: six out of ten visits happen after six o'clock. Remember that number, six out of ten. Part two answers the main objection, the cost. Part three shows what we lose if we close early. Let me start with part one."],
 "会議や公開の場で、図書館の夜間開館のような主題について、重要な点を際立たせ、関連する詳細で裏づけながら、筋道立てて展開する発表をする。",
 "話の構成を先に言う（My talk has three parts）。主張を始めに言う（we should keep the city library open in the evening）。重要な点を名指しして、繰り返す（the key figure is this ... Remember that number, six out of ten.）。",
 "「以上のことから、〜と考えます」と、主張を最後に置く日本語の発表の順のまま、主張を最後まで言わない ── 英語では、主張を始めに言う（I will give you the main point now, at the start）。",
 "論を組み立てる梯子で、B2 の No.305 の次の段。賛否と利点・欠点を挙げる発表から、体系的に展開し、重要な点を際立たせ、関連する詳細で裏づける発表へ。「重要な点を際立たせる」「関連する詳細で裏づける」は、三つの段と同じ句 ── 「論の提示」の同じ級の段（No.277）、書く側の同じ級の段（「報告と小論」No.356）、質の尺度「話題の展開」の B2+ の段（No.1280）。No.277 と No.1280 は同じ文で、No.356 はそれに「エッセイや報告を書く」が頭につく。こちらは「論を展開する」の代わりに、「体系的に展開された発表をする」と言う。同じ B2+ に、質問を受ける梯子の No.304 がある。",
),
304: (
 ["That is a very interesting point — let me leave my slides for a moment. You said your team tried this and it failed after two months. May I ask what happened in the second month? ... Right. So the problem was not the tool, it was the training. That actually connects to my second section — let me pick it up from there, because your case is a better example than mine."],
 "発表の途中で、聞き手が出した興味深い点を取り上げるために、準備した原稿から離れ、その点を掘り下げてから本筋に戻る。",
 "原稿から離れると言う（let me leave my slides for a moment）。聞き手の発言を引いて、問い返す（You said ... May I ask what happened in the second month?）。本筋につなぐ（That actually connects to my second section）。",
 "「話がそれてすみませんが」と詫びてから原稿を離れる ── 英語では、離れることと戻ることを、そのまま言う（let me leave my slides for a moment ... let me pick it up from there）。",
 "質問を受ける梯子で、B2 の No.306 の次の段。質問に答えることから、準備した原稿を自発的に離れ、聴衆が出した興味深い点を追うことへ。しばしば、目立った流暢さと表現の楽さを示す、と原文は添える。「面接での質問と応答」の同じ級に、同じ組み立ての句を持つ段がある（No.588 ── 準備した質問から自発的に離れ、興味深い答えを追って掘り下げる）。「しばしば、目立った流暢さと表現の楽さを示す」は、質の尺度「流暢さ」の B2+ の段と同じ句（No.1325）。同じ B2+ に、論を組み立てる梯子の No.303 がある。",
),
299: (
 ["Why do local shopping streets decline? The easy answer is online stores, and my talk will argue that the easy answer is wrong. My main claim has three supports. First, the timing does not fit: most streets here began losing shops years before online shopping grew. Second, rents: when the owner's family gives up the shop, the rent for the next tenant nearly doubles — I will show the figures for two streets. Third, and this is the subsidiary point people miss: the customers who say they love the old shops buy elsewhere; loyalty in words is not loyalty in money. Each of these supports has its own evidence, and I will take them in turn."],
 "講演や研究発表で、商店街の衰退の原因のような複雑な主題について、見解を、補助的な論点・理由・例である程度の長さに広げて裏づける、よく構成された発表をする。",
 "主張を先に言い、それを支える論点の数を示す（My main claim has three supports）。支える論点ごとに根拠を置く。補助的な論点は、そうと断って入れる（this is the subsidiary point people miss）。",
 "「余談ですが」と断って、補助的な論点を入れる ── 英語では、補助的な論点は脱線ではなく、主張を支える一つとして示す（Third, and this is the subsidiary point people miss: ...）。",
 "論を組み立てる梯子で、B2+ の No.303 の次の段（同じ C1 に No.300 がある）。複雑な主題について、明快でよく構成された発表をし、見解を、補助的な論点・理由・適切な例で、ある程度の長さで広げて裏づける。後半は、書く側の同じ級の段の全文と同じ（「報告と小論」No.354）。質の尺度「話題の展開」の C1 にも、同じ句の段がある（No.1279）。「論の提示」では、近い言い方の段が B2 にある（No.278。B2 と C1 のあいだに B2+ がある）。",
),
300: (
 ["Before I begin, let me give you the map of this talk, because it is a long one. Part one describes the problem and why it matters. Part two clears the ground: I will take the two most common answers and show why each fails. Part three builds my own proposal on what remains. If you keep one sentence from each part, the whole argument will stand by itself at the end — and I will return to this map twice, so you always know where we are."],
 "長めの講演で、聞き手が考えの順序を追い、論の全体を理解できるように、話の構成を示しながら進める。",
 "話の構成を始めに示す（let me give you the map of this talk）。各部が何をするかを言う（Part one describes ... Part two clears the ground ... Part three builds ...）。途中で、いまどこにいるかを示す（so you always know where we are）。",
 "「話は変わりますが」とだけ言って、次の部に移る ── 英語では、次の部が何をするかを言う（Part two clears the ground: I will take the two most common answers and show why each fails.）。",
 "論を組み立てる梯子の最後の段で、No.299 と同じ C1。No.299 は、見解を論点・理由・例で広げて裏づけることを言い、こちらは、長めの発表を適切に構成して、聴衆が考えの順序を追い、論の全体を理解するのを助けることを言う。書く側では、構成が読み手を助けることを言う段が C2 にある（「報告と小論」No.351 ── 読み手が重要な点を見つけるのを助ける、適切で効果的な論理構造）。同じ C1 に、比べて選ぶ梯子の No.301 と、質問を受ける梯子の No.302 がある。",
),
301: (
 ["What happens if we do nothing? Suppose rents keep rising at the current rate: within ten years, only chain stores can pay, and the street loses the very character that draws people. Now suppose instead we cap the rents. The first effect is good — the old shops stay — but the second is not: owners stop repairing the buildings, and the street decays in a different way. So let me put a third option on the table and weigh it against both: the city buys the worst three buildings and rents them below market. It is the most expensive path today, and, if my projection is right, the cheapest one in twenty years."],
 "講演で、商店街の家賃への対策のような複雑な主題を示しながら、仮の場合を立て、いくつかの案や論を比べて評価する。",
 "仮定を立てる言い方（Suppose ... Now suppose instead ...）。複数の案を比べる（weigh it against both）。推測には、そうと分かる印をつける（if my projection is right）。",
 "「〜だったりすると」と、仮定かどうかがはっきりしない言い方のまま話を進める ── 英語では Suppose / What happens if で、仮定だと示す（Suppose rents keep rising at the current rate: ...）。",
 "比べて選ぶ梯子の最後の段で、B1+ の No.307 の次の段（あいだの B2・B2+ に、この梯子の段はない）。似ている点と違う点をまとめることから、複雑な主題を示す中で、推測や仮説を立て、代わりの案や論を比べて評価することへ。「代わりの案を評価する」「仮説を立てる」という言い方は、やりとりの側の B2 の段にある（「意見・見解の表明」No.460）。選択肢を比べることを言う段は、やりとりの側の B1+ にもある（「提案・誘い・計画の相談」No.467）。「論の提示」の比べて選ぶ梯子は B2 の No.280 までで、C1 に段がない。",
),
302: (
 ["(A voice from the floor: 'That is not what the report says!') — Fair point, and thank you for reading it. The report does say that, on page ten. Read one page further, though, and it also gives the numbers for last year — and those numbers are exactly where my argument starts. So we agree on the source; we differ on which page matters. Let me show you why page eleven wins."],
 "発表の途中で、聞き手から不意に差しはさまれる発言に、その場で、ほとんど苦もなく応じる。",
 "発言を受け止める（Fair point）。正しい部分を認めてから、返す（The report does say that, on page ten. Read one page further, though ...）。どこで意見が分かれるかを言い直す（we agree on the source; we differ on which page matters）。",
 "差しはさまれた発言に、「すみません」「失礼しました」と詫びて応じる ── Fair point. は相手の言い分を認める言い方で、詫びではない。",
 "質問を受ける梯子で、B2+ の No.304 の次の段。聴衆の出した点を追うことから、不意に差しはさまれる発言をうまく扱うことへ ── 自発的に、ほとんど苦もなく応じる。「自発的に、ほとんど苦もなく」は、質の尺度「流暢さ」の C1 の段と同じ句（No.1324）。同じ C1 に、論を組み立てる梯子の No.299・300 と、比べて選ぶ梯子の No.301 がある。",
),
297: (
 ["You are all here because your electricity bill went up, not because you care about grid engineering — so let me start from the bill, and I promise the engineering will explain itself on the way. ... I can see that this diagram is one step too many; let me put it differently. Think of the grid as a road system at rush hour ... Good — I see that landed. Now, you remember the bill we started from? Here is the same story told in yen: the traffic jam is what you are paying for."],
 "一般向けの説明会のような場で、その話題に馴染みのない聴衆に、電気料金と送電網のような複雑な話題を、聴衆の必要に合わせて話を組み替えながら、自信をもって明快に示す。",
 "聴衆の関心から話を始める（let me start from the bill）。伝わっていないと見たら、別の言い方に替える（let me put it differently）。伝わったことを確かめ、始めの話に戻る（you remember the bill we started from?）。",
 "「先ほども申し上げたとおり」と、同じ説明を繰り返す ── 英語では、別の言い方に替えると言う（let me put it differently）。",
 "発表の梯子の最後の段で、B1 の No.308 の次の段（あいだの B1+ から C1 に、この梯子の段はない）。この尺度のいちばん上の級。自分の分野の身近な話題についての準備した発表から、その話題に馴染みのない聴衆に、複雑な話題を、自信をもって明快に示すことへ。聴衆の必要に合わせて、話を柔軟に構成し、調整する（structuring and adapting the talk flexibly to meet the audience’s needs）。同じ C2 に、質問を受ける梯子の最後の段（No.298）がある。",
),
298: (
 ["('Is it true that you were paid by the developer to say this?') — I will answer the question, and then the question behind it. Yes, the developer funds this study; the funding is on the first slide, and the data is public, so you can check every number without trusting me. The question behind yours is whether the money chose my conclusion. It did not — and you do not have to take my word for it: the same result appears in the city's own survey, run by people who oppose this project. If it is wrong, it is wrong twice, independently."],
 "発表のあとの質疑で、難しい質問や、敵意のある質問（「開発業者から金をもらって言っているのか」）を受けて、応じる。",
 "質問と、その背後にある問いを分けて答える（I will answer the question, and then the question behind it.）。聞き手が自分で確かめられる根拠を示す（the data is public, so you can check every number without trusting me）。独立した裏づけを挙げる（the same result appears in the city's own survey）。",
 "「誤解を招いたとすれば申し訳ありません」と、詫びから入る ── 英語では、非を認めたと受け取られうる。問われたことに、事実で答える（Yes, the developer funds this study; the funding is on the first slide.）。",
 "質問を受ける梯子の最後の段で、C1 の No.302 の次の段。不意の発言を扱うことから、難しい質問、さらには敵意のある質問を扱うことへ。原文はこの一句だけ。改まった話し合いの側の同じ級に、「敵意のある質問」（hostile questioning）という同じ語を持つ段がある（「意見・見解の表明」No.484 ── 敵意のある質問に自信をもって対処し、発言を続け、反論に外交的に応じる）。同じ C2 に、発表の梯子の No.297 がある。",
),
}

DISCUSSION = [
 # ¶1 背骨
 "この18件は、第2柱で初めての口頭の束スケールである ── 判断(y)(d)「口頭＝課題純粋／書面＝課題の束」はここで初の反例を得るが、帳簿は壊れない：束は書面の専売でなく、聴衆が実在する場（講演）の性質から生じる、と読み替えればよく、判断(ad)「族は糸の属性でありスケールは複数族を宣言できる」がそのまま口頭側でも働く。背骨は三重に走る。第一に講述の器：練習済みの一句 rehearsed statement（314）→ 基本的な発表 basic presentation（312）→ 難なく追える発表 followed without difficulty / reasonable precision（308）→（中抜き）→ 聴衆の必要への柔軟な適合 adapting to the audience's needs（297）。第二にその中身として入る論証：理由 reasons（310）→ 類似と相違 similarities and differences（307）→ 賛否と利欠点 in support of or against / advantages and disadvantages（305）→ 体系と強調 systematically / highlighting（303）→ 階層と裏づけ subsidiary points, reasons and relevant examples（299）・全体論証の追跡保証 overall argumentation（300）・仮説の考量 speculate or hypothesise（301）。第三に質疑：助けを借りた応答（313）から敵対的質問の処理 hostile questioning（298）まで。受け手基準は本スケールで最も早く現れる ── followed without difficulty は論証族281ではB1+だが、ここではB1（308）の行に立ち、C2（297）では audience's needs が構成の判定基準そのものになる。聴衆の実在が、受け手基準を梯子の全域に浸透させる。",
 # ¶2 糸
 "糸は5本、完全分割（正準：data/p2_threads.json）：講述（314→312→308→297）／質疑応答（313→311→309→306→304→302→298）／理由づけ（310）／比較考量（307→301）／論構造（305→303→299→300）。論証族3糸を宣言し、講述・質疑応答は固有糸 ── 講演族は立てない（判断(ag)：残余と告知の梯子は文言を共有せず、族の存在理由＝モード間接続の器を持たないため）。質疑応答は副タグでは収まらない ── A2からC2まで、ほぼ全段でプレゼン行と並走しており（A2: 312/313、A2+: 310/311、B1: 308/309、B2: 305/306、B2+: 303/304、C1: 299-301/302、C2: 297/298）、判断(ae)の形式基準「二糸が並ぶ＝複数梯子の証拠」がスケール全域で成立する。putting a case の対話者副タグ（両端2行＝条件と資源）とは別種で、ここでは対話者の処理そのものが各行の課題である。講述糸はB1→C2の中抜き ── 中段の発表の中身が論証族3糸へ外部化され、C2で送達の質という固有課題が再浮上する。行為の中抜き型（判断(x)・助言）の糸版であり、可視性がレベルに対して単調でないことは糸のレベルでも起きる。論構造のC1二行（299＝中身の階層／300＝追跡保証のメタ談話）は糸内の同段分化で、厳密単調の唯一の例外。副タグ4種：儀礼定型（314＝第1柱・挨拶との交差）、支援条件（313の二重の支え）、比較考量（305の交差）、流暢さ明記（306/304/302）。",
 # ¶3 mode
 "modeは全行「口頭」で一様。並行対は3件 ── 305↔359（B2）・303↔356（B2+）・299↔354（C1）、いずれも同文級で、論証族は4対になる（判断(af)。カタログ10申し送りのpendingはここで解消）。書面側はいずれもReports and essaysの論構造糸で、糸保存の不変条件が305/303/299の論構造帰属を強制した。356は277（討論）と303（講演）の二つの口頭行を受け、354は299と同段の対をなしつつ278（討論B2）の段差先でもある ── 一つの書面行が二役を務めるこの形が、段差の読み直し（判断(af)）の核心である：非対称の軸はoral/writtenでなく準備・推敲可能性であり、即応の討論だけが下に置かれ、準備済みの講演は推敲可能な小論と同段で対をなす（即応口頭＜準備済み口頭≈推敲書面。「書面は急かさない媒体」は「準備・推敲の時間がある」へ一般化）。303↔277（類似度0.786・ともにB2+）は第2柱初の口頭×口頭スケール再掲重複対 ── 第1柱466/512型の第2柱版で、mode_pairsには載せず二行保持＋相互参照で処理する。第1柱境界は行の移動なしに六箇所：313/309↔明確化・繰り返しの要求743（繰り返しを頼む言い方）、309↔事実情報の授受591（速ければ繰り返しを頼む、という同じ句）、304↔面接での質問と応答588（準備したものから離れて興味深い点を追う、という同じ句）、301↔提案・誘い・計画の相談467（選択肢の比較）、298↔意見・見解の表明484（hostile questioning が同じ語）、314↔挨拶・別れ・安否451（人を紹介する）。",
 # ¶4 L1
 "L1注意の三段転換は七例目 ── ただし本スケールでは、日本語の発表文化そのものが転移源になる。下段（〜B1）＝定型・統語：自己卑下の開頭（「僭越ながら」「つたない発表ですが」）を訳出しない・締めの定型を持つ・一文一情報で切る・数の事前宣言。中段（B1+〜B2+）＝談話：要点と結論の先出し（両論併記で終えない）・差分の軸の名詞化・保留の明示。上段（C1〜C2）＝修辞・開示の再配置：仮定を仮定だと示す・割り込みと敵意を謝罪で受けない ── 「誤解を招いたとすれば」型の緩衝は過失の承認として読まれる。論証族（強調の設計）と共有する転換に、聴衆対応固有の転換（謝罪先行の禁止・承認と謝罪の峻別 ── Fair point. は謝罪ではない）が重なる点が本スケールの署名で、第1柱・感謝詫びの「すみません問題」（負債承認の一原理）が、講演の場では敵意への応答戦略の水準で再来する。聞き返しの定型で時間を作ること（313）・複数の質問に番号をつけて順に答えること（306）・強調を予告と名指しと復唱で行うこと（303）・攻撃を人格から命題へ移し替えること（298）は、L1注意ではなく `組み立て` の要素として持つ。",
 # ¶5 横串
 "効く how well 軸は帯で交代する：講述・論構造帯の主軸は話題の展開（308・305・303・299 が、質の尺度の段と同じ句を持ち、301 は B2+ の段 No.1281 と同じ語 present・complex・argument を持つ）、質疑糸では流暢さが主軸に立つ ── fluency / spontaneity / effortlessly が行の文言に直接入り（306/304/302、副タグ・流暢さ明記）、質の尺度「流暢さ」の同じ級の段と同じ句である。A1 の 314 は発表の段だが、流暢さの尺度が、一つ下の Pre-A1 の段（No.1333）で同じ語 very short・rehearsed を使っており、流暢さを宣言している。一貫性・結束性（設計図・地図・階層のメタ談話）は、C1 の 299・300 の行の宣言にある。教示族が全行で流暢さを明示しなかった（言い直しが許される営み）のと正反対の配置で、質疑は言い直しの時間がない一対多の即応の場だから、と読みが対になる。社会言語的適切さは質疑上段（302/298）で、対立管理の作法として効く ── ただし行の宣言には置いていない（段と重なる語がない）。質フラグは0件 ── 306/304/302のhow well語彙はいずれも課題持ちの本体行の基準記述であり、課題を持たない技法行（333型）は本スケールに存在しない。これで口頭4スケールすべて0件（Public announcementsを合わせ5スケール）となり、「質フラグは全て書面側」の規則性は第2柱の全スケールで確定する（判断(ac)(x)の反証テスト完了）。最後に、本スケールはC2まで届くが上端は横串に溶けない ── 297も298も課題（聴衆適合・敵意処理）を保持したままC2に立つ。溶解の三例（234/325/351）がいずれもC2到達スケールで起きたことから「C2到達＝溶解」と読みたくなるが、本スケールが反例となり、C2到達は溶解の必要条件であって十分条件ではない ── 判断(o)（B2到達は必要条件であって十分条件ではない）と同じ精緻化が、横串溶解にも要ることが分かる。",
]


# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "314": ["very short prepared text", "rehearsed"],
    "312": ["short, rehearsed, basic", "a familiar subject"],
    "313": ["straightforward follow-up questions", "if they can ask for repetition and if some help with the formulation of their reply is possible"],
    "310": ["short, rehearsed", "briefly"],
    "311": ["a limited number of straightforward follow-up questions"],
    "308": ["prepared straightforward", "within their field", "most of the time", "with reasonable precision"],
    "309": ["but may have to ask for repetition if the delivery is rapid"],
    "307": ["prepared", "within their field"],
    "305": ["clear, prepared"],
    "306": ["with a degree of fluency and spontaneity"],
    "303": [],
    "304": ["often showing remarkable fluency and ease of expression"],
    "299": ["at some length"],
    "300": [],
    "301": [],
    "302": ["almost effortlessly"],
    "297": [],
    "298": [],
}


# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。理由は data/eval_axis_grounds.json が行ごと・軸ごとに持つ。
QUALITY_AXES = {
    "314": ["流暢さ"],
    "312": ["事前の準備", "言語運用の全般的範囲"],
    "313": ["聞き返し"],
    "310": ["事前の準備"],
    "311": [],
    "308": ["事前の準備", "話題の展開", "叙述の正確さ"],
    "309": ["聞き返し"],
    "307": ["事前の準備"],
    "305": ["事前の準備", "話題の展開"],
    "306": ["流暢さ"],
    "303": ["話題の展開"],
    "304": ["流暢さ"],
    "299": ["一貫性・結束性", "話題の展開"],
    "300": ["一貫性・結束性"],
    "301": ["話題の展開"],
    "302": ["流暢さ"],
    "297": ["柔軟さ"],
    "298": [],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "311": "限られた数の、単純な追加の質問に対応する",
    "298": "難しい質問や、敵意のある質問さえも扱う",
}


def build(root="."):
    desc = json.load(open(os.path.join(ROOT, "data", "descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(ROOT, "data", "working_translations_1224.json"), encoding="utf-8"))
    members = {int(no) for no, d in desc.items() if d.get("scale") == SCALE}
    assert members == set(ORDER), f"全数性不一致: {members ^ set(ORDER)}"
    assert len(ORDER) == 18
    tagged = [n for v in THREADS.values() for n in v]
    assert sorted(tagged) == sorted(ORDER), "主タグが完全分割でない"
    assert all(n in set(ORDER) for v in SUBTAGS.values() for n in v), "副タグに帳簿外のNo"
    th = json.load(open(os.path.join(ROOT, "data", "p2_threads.json"), encoding="utf-8"))["scales"][SCALE]
    assert th["族"] == FAMILY, "FAMILYがp2_threads.jsonの族宣言と不一致"
    assert {k: sorted(v) for k, v in THREADS.items()} == {k: sorted(v) for k, v in th["主タグ"].items()}, "THREADSがp2_threads.jsonと不一致"
    assert {k: sorted(v) for k, v in SUBTAGS.items()} == {k: sorted(v) for k, v in th["副タグ"].items()}, "SUBTAGSがp2_threads.jsonと不一致"
    mp = json.load(open(os.path.join(ROOT, "data", "mode_pairs.json"), encoding="utf-8"))
    sys_rec = next(s for s in mp["systems"] if s["族"] == SYSTEM)
    canon = {p["oral"]: p["written"] for p in sys_rec["pairs"] if p["oral"] in set(ORDER)}
    assert MODE_PAIRS == canon, "並行対がmode_pairs.json（論証族・本スケール分）と不一致"
    # 糸の単調性：論構造（C1同段二行＝299/300）のみ弱単調、他は厳密単調（判断(af)(ag)）
    order_lv = ["Pre-A1", "A1", "A2", "A2+", "B1", "B1+", "B2", "B2+", "C1", "C2"]
    for t, ns in THREADS.items():
        lv = [order_lv.index(desc[str(n)]["level"]) for n in ns]
        if t == "論構造":
            assert all(lv[i] <= lv[i + 1] for i in range(len(lv) - 1)), f"糸が単調でない: {t}"
        else:
            assert all(lv[i] < lv[i + 1] for i in range(len(lv) - 1)), f"糸が厳密単調でない: {t}"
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
        "title": "聴衆への講演（Addressing audiences）── 第2柱第六号範型・全数シート",
        "scope": "全数（18件。口頭18 ── mode一様、(d)裁定1）",
        "type": "第2柱（産出・談話構築）。梯子型＝構築梯子型（第5型・判断(ab)）。初の口頭束スケール：論証族宣言（理由づけ／比較考量／論構造）＋固有糸2本（講述・質疑応答）── 講演族は立てない（判断(ag)）",
        "essence": "聴衆の前で、準備の上に立って話す。器（講述）はB1で中抜きし中身は論証族へ外部化されてC2の聴衆適合で再浮上、質疑応答はA2の支えからC2の敵意処理まで七段の固有糸として並走する。並行対3件（305/359・303/356・299/354）が論証族を4対にし、段差の軸を準備・推敲可能性へ読み直させた（判断(af)）。質フラグ0件 ── 口頭側の反証テスト最終回を通過。",
        "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED, "rows": rows,
        "discussion": DISCUSSION,
    }
    return {ACT: sheet}


if __name__ == "__main__":
    out = build()
    path = os.path.join(HERE, "catalog_p2_addressing_audiences.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sheet = out[ACT]
    from collections import Counter
    print(f"生成OK: {path}")
    print(f"行数: {len(sheet['rows'])} / DISCUSSION: {len(sheet['discussion'])}段落")
    print("レベル分布:", dict(Counter(r["level"] for r in sheet["rows"])))
