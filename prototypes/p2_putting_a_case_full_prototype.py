#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2柱（産出・談話構築）第三号範型：Sustained monologue: putting a case 13件の全数シート。

CEFRカタログ9・判断(ac)。論証族の口頭スケール。裁定：
- 糸4本（立論2／理由づけ3／比較考量2／論構造6）の完全分割 ── 叙述族糸の使用ゼロの初例
- 論証族4糸は書面（Reports and essays）と共有＝糸はモードに先立つ（第二系での再現）
- 並行対は277↔356のみ（同文級・論証族の型式標本）。278↔354は梯子段差（並行対でない）
- 副タグ「対話者」＝独話スケールに対話者が現れる両端（287支え／276資源）
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SCALE = "Sustained monologue: putting a case (e.g. in a debate)"
ACT = "論の提示（第2柱：Sustained monologue: putting a case）"
FAMILY = ["論証族"]  # 判断(ad)：系＝族。p2_threads.jsonのscales[SCALE]["族"]と照合
SYSTEM = "論証族"

# レベル順→No昇順（表示順の正準）
ORDER = [287, 286, 283, 284, 285, 281, 282, 278, 279, 280, 277, 275, 276]

# 談話課題タグ（正準は data/p2_threads.json、本表はbuild()内assertで照合）
THREADS = {
    "立論":     [287, 283],
    "理由づけ": [284, 285, 282],
    "比較考量": [286, 280],
    "論構造":   [281, 279, 278, 277, 275, 276],
}
SUBTAGS = {
    "対話者":     [287, 276],
    "感情・評価": [286],
}

# モード間並行対（口頭側の実装。相手は Reports and essays。277/356＝同文級・型式標本）
MODE_PAIRS = {277: 356}

R = {  # no -> (exponents, 場面, 組み立て, l1, delta)  列名は判断(dq)
287: (
 ["I think soccer is the best sport. It is fun, and everyone can play it.", "School should start later. We are very tired in the morning. Sorry... please wait... I mean, sleep is important for students."],
 "授業や集まりで意見を求められ、聞き手が言い終わるまで待ってくれるなかで、自分の意見を簡単な言葉でひとまとまり述べる。",
 "I think で始める文と、理由の一文。言いよどんで言い直してよい ── 原文は、相手が辛抱強く待ってくれることを条件にしている。",
 "「〜と思うんですけど…」のように、意見を文の終わりでぼかす ── 英語では I think が文の頭に来て、何を思うかが先に出る（I think soccer is the best sport.）。",
 "意見を立てる梯子の最初の段で、この尺度のいちばん下の級。自分の意見を、簡単な言葉で述べる。相手が辛抱強ければ、という但し書きがつく ── この尺度で但し書きを持つのは、この段だけ。やりとりの側の同じ級に、意見を言う段がある（「意見・見解の表明」No.479 ── 限られた形で意見を述べる。そちらは話し合いの中で、こちらは一人でひとまとまり述べる）。書く側の同じ級の段（「報告と小論」No.367）には、この但し書きがない。",
),
286: (
 ["I like the sea better than the mountains. The sea is more fun. You can swim, and the beach is beautiful.", "I prefer trains to buses. Trains are faster, and you can read a book."],
 "友人や同級生に、二つのもの（海と山、電車とバス）のどちらが好きか、なぜそちらを選ぶかを話して聞かせる。",
 "比較級（better / more fun / faster）で二つを比べ、比べた結果をそのまま理由にする。",
 "「〜のほうが好き」を more good と言ってしまう（better）。「海のほうが好きです」と、比べる相手を言わない日本語の形のまま、than 以下を落とす（I like the sea better than the mountains.）。",
 "比べて選ぶ梯子の最初の段。何が好きで何が嫌いか、なぜ一方を他方より好むかを、簡単で直接的な比較で説明する。「叙述・経験の語り」の同じ級に、最初の句と同じ文の段がある（No.253 ── あるものの何が好きか嫌いかを説明する）。こちらは、そこに「なぜ一方を好むか」と比較が加わる。やりとりの側の同じ級にも、物や人を比べる段がある（「意見・見解の表明」No.473）。",
),
283: (
 ["I think working part-time is good for students. You can learn about work and money, and you can meet many people."],
 "授業や職場の雑談で、アルバイトや学校や買い物のような日常の主題について、自分の意見を簡単な表現で述べる。",
 "簡単な表現での意見の言い切り。主題が身近な範囲で安定していること。",
 "「あまりよくないかなと思います」のように、評価をぼかして言う ── 英語では good / not good / useful をそのまま言う（I think working part-time is good for students.）。",
 "意見を立てる梯子の最後の段で、A2 の No.287 の次の段（あいだの A2+ に、この梯子の段はない）。相手が辛抱強ければ、という但し書きがなくなり、主題が日常生活に関わること全般に広がる。表現は簡単なまま（using simple expressions）。同じ B1 に、理由を言う梯子の二段（No.284・285）がある。",
),
284: (
 ["I want to change my job because I need more time with my family.", "We chose this hotel because it is near the station and not expensive."],
 "転職や宿選びのような自分の意見・計画・行動について、なぜそうするのかを、聞き手に手短に説明する。",
 "because で理由をつなぐ。理由は一文で足りる ── 原文は「手短に」（briefly）と言う。",
 "「〜なので、〜します」と理由を先に言う日本語の順のまま、Because の節だけを独立した文にしてしまう（×Because we were hungry.）── 英語では主張が先で、because が同じ文の中で続く（I want to change my job because I need more time with my family.）。",
 "理由を言う梯子の最初の段（同じ B1 に No.285 がある）。意見・計画・行動について、理由と説明を手短に述べる。準備した発表の側では、同じ言い方が A2+ の段にある（「聴衆への講演」No.310 ── 短い練習済みの発表で、意見・計画・行動の理由と説明を手短に述べる）。やりとりの側の同じ級にも、手短な理由と説明を添える段がある（「意見・見解の表明」No.514）。",
),
285: (
 ["I think she did the right thing. She told the truth, and that was not easy.", "I don't agree with his decision, because he didn't ask the team first."],
 "友人や同僚がしたこと（本当のことを話した、相談せずに決めた）について、賛成か反対かを言い、その理由を挙げる。",
 "賛否の言い切り（right / don't agree）と正当化の一文。評価と理由の接続。",
 "「どうなんでしょうね」「ちょっと…」と賛否をぼかす言い方のまま、評価の語を出さない ── 英語では right / fair / don't agree を言ってから理由を続ける（I don't agree with his decision, because he didn't ask the team first.）。",
 "理由を言う梯子で、No.284 と同じ B1 の段。No.284 は自分の意見・計画・行動の理由を言い、こちらは、誰かがしたことに賛成か反対かを述べて、その意見を正当化する理由を挙げる。「正当化する」（justify）という語は、この梯子ではこの段と B1+ の No.282 にある。",
),
281: (
 ["Cars in the city center are a problem. First, the air is bad. Also, the streets are not safe for children. So I think we need fewer cars and more buses. Buses can carry many people, and they are cheaper for everyone."],
 "授業の発表や話し合いで、街の車の問題のような身近な問題について、聞き手がたいてい難なく追える程度に、まとまった論を述べる。",
 "論点を一つずつ文にして、First / Also / So で順に並べる。聞き手が追えるかどうかが、できたかどうかの目安になる。",
 "「〜で、〜で、〜だから」と一文につなげてしまう ── 英語では論点ごとに文を切り、まとめの一文を最後に置く（So I think we need fewer cars and more buses.）。",
 "論を組み立てる梯子の最初の段。聞き手がたいてい難なく追える程度に、論を展開する（well enough to be followed without difficulty most of the time）。聞き手が追えることを言うのは、この尺度ではこの段だけ。準備した発表の側では、同じ句が B1 の段にある（「聴衆への講演」No.308）。質の尺度「話題の展開」の B1+ に、同じ文がある（No.1288）。同じ B1+ に、理由を言う梯子の No.282 がある。",
),
282: (
 ["School uniforms are a good idea for three reasons. First, they are easy in the morning. Second, they are cheaper than buying many clothes. And they make the class feel like one team."],
 "制服の是非のような身近な話題について、自分の見解が正しいと言える理由を、聞き手に簡単に挙げる。",
 "原文が言うのは、見解を正当化する簡単な理由を挙げること。例に置いたのは、理由の数を先に言い（for three reasons）、First / Second / And で一つずつ挙げる形。",
 "「理由は三つあります」と数を先に言うのを、日本語ではくどいと感じて省く ── 英語では、数を先に言うと、聞き手が理由の切れ目を追いやすい（School uniforms are a good idea for three reasons.）。",
 "理由を言う梯子の最後の段で、B1 の二段（No.284・285）の次の段。身近な話題についての見解を、簡単な理由で正当化する。No.284 は意見・計画・行動の理由、No.285 は誰かがしたことへの賛否の理由で、こちらは見解（viewpoint）の理由。理由は「簡単な」（simple）もの、話題は「身近な」（familiar）ものに限られる。書く側の同じ級には、利点と欠点を挙げて意見の理由を言う段がある（「報告と小論」No.362）。",
),
278: (
 ["Remote work helps both workers and companies. Workers save two hours a day — a friend of mine used that time to finish a nursing course. Companies save money on offices. Of course, some meetings need a room, but that is a small part of the week."],
 "会議や討論で、在宅勤務の是非のような主題について、自分の見解を、補助的な論点と実例である程度の長さに広げて述べる。",
 "主な論点（Remote work helps both workers and companies）の下に、補助的な論点と実例を置く。反対の材料を自分から出して、返す（Of course ..., but ...）。",
 "「私は〜に賛成です。理由は…」と、自分の側の論点だけを並べる日本語の意見の述べ方のまま、反対の材料に触れない ── 英語では、反対の材料を自分から出して返す形が使える（Of course, some meetings need a room, but that is a small part of the week.）。",
 "論を組み立てる梯子で、B1+ の No.281 の次の段（同じ B2 に No.279 がある）。聞き手が追える展開から、明確な論へ ── 見解を、補助的な論点と適切な例で、ある程度の長さで広げて裏づける。同じ言い方の段は、書く側では C1 にあり（「報告と小論」No.354。B2 と C1 のあいだに B2+ がある）、準備した発表の側でも C1 にある（「聴衆への講演」No.299）。質の尺度「話題の展開」の B2 に、同じ文がある（No.1284）。",
),
279: (
 ["If we want fewer cars in the center, we need better public transport. Better transport needs money. That money can come from a small charge on cars entering the city. So the charge is not against drivers — it pays for their alternative."],
 "討論や説明の場で、街の交通の問題のような主題について、前提から結論まで、筋道の通った論をつなげて述べる。",
 "各文が前の文を受ける（Better transport needs money. That money can come from ...）。前提と帰結を If / So でつなぐ。",
 "「それ」「これ」で前の文を受ける日本語の形のまま it / that だけで受け、何を指すかが分からなくなる ── 英語では名詞を繰り返して受ける（Better transport needs money. That money ...）。",
 "論を組み立てる梯子で、No.278 と同じ B2 の段。No.278 は見解を補助的な論点と例で広げ、こちらは、理由づけられた論を鎖のようにつなぐ（a chain of reasoned argument）。原文はこの一句だけ。",
),
280: (
 ["How should our town deal with tourists? Building a big parking area is quick, but it destroys the park. Limiting buses protects the streets; on the other hand, shops lose customers. A day ticket seems best: visitors still come, and the money helps the town."],
 "町の観光客対策のような時事的な問題について、いくつかの選択肢の利点と欠点を挙げながら、自分の見解を聞き手に説明する。",
 "選択肢ごとの利欠点の対（but / on the other hand）と、考量の末の結論（seems best）。",
 "「日帰り券がいいと思います」と結論だけを言い、ほかの選択肢に触れない ── この段の原文は、いくつかの選択肢の利点と欠点を挙げることを言う（Building a big parking area is quick, but it destroys the park.）。",
 "比べて選ぶ梯子の最後の段で、A2+ の No.286 の次の段（あいだの B1・B1+ に、この梯子の段はない）。二つのものの直接の比較から、時事的な問題についての見解を、いくつかの選択肢の利点と欠点を挙げて説明することへ。書く側の同じ級の段は、同じ句を持ち、賛否の理由と一緒にそれを求める（「報告と小論」No.359）。選択肢を評価することだけを言う段は、書く側の B2+ にある（「報告と小論」No.358）。準備した発表の側の同じ級にも、賛否の理由と利点・欠点を述べる段がある（「聴衆への講演」No.305）。質の尺度「話題の展開」の B2 にも、同じ句がある（No.1285）。",
),
277: (
 ["Let me make three points, and the second is the key one. First, our sales fell in every region — this is not a local problem. Second, and most importantly, the fall started exactly when we changed the price. Third, the customers who left mention the price in their reviews. So the price change is the most likely cause."],
 "会議で、売上が落ちた原因のような主題について、重要な点を際立たせ、関連する詳細で裏づけながら、論を体系的に述べる。",
 "論点の数と、どれが要かを先に言う（Let me make three points, and the second is the key one）。論点を順に述べ、最後に結論でまとめる（So the price change is the most likely cause.）。",
 "「本当に大事なんです」と、文末や繰り返しで強める日本語の形のまま、声の強さで強調しようとする ── 英語では、どれが要の論点かを言葉で言う（Second, and most importantly, ...）。",
 "論を組み立てる梯子で、B2 の二段（No.278・279）の次の段。論を体系的に展開し、重要な点を適切に強調し、関連する詳細で裏づける。書く側の同じ級に、この文に「エッセイや報告を書く」が頭についた段がある（「報告と小論」No.356）。準備した発表の側の同じ級の段は、重要な点の強調と詳細による裏づけという同じ二つの句を持つ（「聴衆への講演」No.303）。質の尺度「話題の展開」の B2+ も同じ文（No.1280）。",
),
275: (
 ["The question is not whether we regulate AI, but at which layer. Regulate the model itself, and you freeze today's technology into law. Regulate the use — medical, legal, financial — and the rules stay meaningful as models change. That is precisely why use-based regulation, and only use-based regulation, can last."],
 "討論や政策の議論で、AI の規制のような複雑な問題について、論点を精密に言い表し、強調を効果的に使って、自分の主張を立てる。",
 "何が論点かを、言い直して示す（The question is not whether ..., but at which layer）。強調の語を、要の一点に使う（precisely / and only ...）。",
 "「賛成か反対か」という、与えられた問いの形のまま答える ── 英語の議論では、問いそのものを言い直す形が使える（The question is not whether we regulate AI, but at which layer.）。",
 "論を組み立てる梯子で、B2+ の No.277 の次の段（同じ C1 に No.276 がある）。この尺度のいちばん上の級。体系的な展開と強調から、複雑な問題について主張を立てること（argue a case）へ ── 論点を精密に言い表し（formulating points precisely）、強調を効果的に使う。",
),
276: (
 ["I understand the board's concern: a four-day week sounds like less work. But look at what actually happened in two large trials — output stayed level while sick days fell. Our own pilot team finished the quarter early. If the worry is customer coverage, we can stagger the days off. On every point the board has raised, the evidence points the same way — which is why I recommend we extend the pilot, not end it."],
 "取締役会のような場で、週四日勤務の試行を続けるかどうかのような主題について、相手の懸念を踏まえ、例で裏づけ、結論で締めくくりながら、論を体系的に述べる。",
 "相手の懸念を、自分の言葉で先に言う（I understand the board's concern: ... / If the worry is ...）。例で裏づけ、最後に結論を言う（which is why I recommend ...）。",
 "「ご検討いただければ幸いです」と、判断を相手に預けて締める日本語の形のまま終える ── 英語では、自分が何を勧めるかを言って締める（which is why I recommend we extend the pilot, not end it）。",
 "論を組み立てる梯子の最後の段で、No.275 と同じ C1。B2+ の No.277 の言い方（論を体系的に展開し、重要な点を際立たせる）に、三つが加わる ── よく構成された言葉で（in well-structured language）、相手の視点を考慮に入れ（taking into account the interlocutor’s perspective）、適切に締めくくる（concluding appropriately）。相手（interlocutor）の語を持つのは、この尺度では A2 の No.287 とこの段だけで、No.287 では相手の辛抱強さが条件になり、こちらでは相手の視点が論の材料になる。質の尺度「一貫性・結束性」の C1 に、「よく構成された言葉」という同じ句がある（No.1297）。",
),
}

DISCUSSION = [
 # ¶1 背骨
 "この13件の梯子は、叙述・創作に続く第三の系（論証）で、構築梯子型の背骨を再現する ── ただし時間軸でなく論理軸の上で。段名列はCEFR原文語彙に係留する：意見の直言 simple terms（287）→ 直接比較 direct comparisons（286）→ 理由 reasons and explanations（284）→ 見解を正当化する簡単な理由 simple reasons to justify a viewpoint（282）→ 追跡可能性 followed without difficulty（281）→ 連鎖 chain of reasoned argument（279）→ 体系化と強調 systematically / highlighting（277）→ 精密化・強調の運用・相手視点・締め括り precisely / emphasis / interlocutor's perspective / concluding appropriately（275/276）。特筆すべきは受け手基準の早期出現である：叙述族で聞き手が判定基準に入るのは上端の memorable（C2・234）だが、この尺度では followed without difficulty（B1+・281）で入り、準備した発表の側では B1 に同じ句がある（「聴衆への講演」No.308） ── 論証は最初から聞き手の追跡を人質に取る営みであり、組み立ての複雑化が受け手の負荷管理と不可分になる。",
 # ¶2 糸
 "スケール内部には糸4本が走る（正準：data/p2_threads.json）：立論（287→283。意見の直言、条件句の脱落＝744→742型の論証族再現）、理由づけ（284→285→282。意見・計画・行動の理由→他者の行動への賛否の正当化→見解を正当化する簡単な理由）、比較考量（286→280。直接比較→選択肢群の利欠点考量）、論構造（281→279→278→277→275→276。追跡可能性→連鎖→肉づけ→体系化→精密化→相手視点と締め括り）。叙述族5糸（自己提示・静的描写・語り・感情・評価・統合）の使用はゼロ ── 全数シート第三号にして初の事例であり、当時「共通糸」と呼ばれていた語彙が実は叙述族の糸だったことを露呈させた（語彙二層の族への再編は判断(ad)で確定、本スケールは論証族を宣言する）。論証族4糸は書面（Reports and essays）と共有され、糸はモードに先立つという判断(z)の発見が第二の族で再現する。交差は2件：286の好悪・選好は感情・評価（叙述族の糸）および第1柱・意見表明の評価相（480/448）と地続き（副タグ）── 好悪→比較→考量という論証への入口。比較の蝶番は第1柱の三つ巴（提案467・意見473・問題説明511)に286/280が加わり五者連関となる。",
 # ¶3 mode
 "modeは全行「口頭」（Sustained monologue）で一様。書面側の対はReports and essaysにあり、並行対は277↔356の一組のみ（同文級 ── develops an argument systematically with appropriate highlighting of significant points and relevant supporting detail が完全共通。論証族の型式標本、mode_pairs登録）。叙述族（同レベル7対）との対照が著しい：論証族では同文級・同課題が書面で上の級に置かれる段差事例が2件ある（278 B2→354 C1の同文級＝二級上／280 B2→358 B2+の同課題＝一級上）── 読み（仮）：叙述の並行対は課題が純粋な帯に立つが、論証の肉づけ・考量は推敲可能な媒体でこそ読み手の密度要求の分だけ格が上がる。また287の条件句「相手の辛抱強さ」は書面側A2（367）に対応物を持たない ── 書面は急かさない媒体そのものであり、mode差（解法の差）が条件句の消え方に現れる。第1柱との分業は批評糸の前例（判断(z)）と同型：意見・見解の表明＝応酬の中で立場を立て維持する（対立管理相）／本スケール＝聴衆の前で論をひとりで組み立てる。下段（287/283/284/285）の課題が第1柱と重なって見えるのはこの分業の帳簿上の現れで、行の移動はしない（判断(ac)）。",
 # ¶4 L1
 "L1注意は三段の質的転換をなす ── 授受・第一号・第二号・（本シート）で四例目、柱・モード・系を超えた日本語話者の一般構造。下段（〜B1）＝統語・定型：I think の文頭枠（語尾濁しの直訳禁止）・because節の独立文化禁止（主張が先で、because が同じ文の中で続く ── 日本語の「〜なので、〜します」の順を持ち込まない）・比較級の直用。中段（B1+〜B2）＝談話：論点ごとに文を切る（「〜で、〜で、〜だから」と一文につなげない）・理由の数の事前宣言（for three reasons）・譲歩してから返す（Of course X, but Y）・連鎖を指示語と名詞句反復で綴る。上段（B2+〜C1）＝修辞・開示の再配置：強調を語気でなく設計で行う（most importantly の明示宣言 ── 文末詠嘆・繰り返しによる強調を持ち込まない）・論点の定式化し直し（not whether X but Y）・締め括りを委任型（ご検討ください）でなく推奨型（I recommend）で行為に着地させる。相手の懸念を自分の言葉で先に言うこと（276。I understand the board's concern）は、L1注意ではなく `組み立て` の要素として持つ。",
 # ¶5 横串
 "効く how well 軸の主軸は話題の展開 ── 281・278・277 が質の尺度の段と同じ文で、行の宣言は6行にある（281・278・279・280・277・276）。一貫性・結束性は、276 の行の宣言にある（well-structured language）。論証族固有の効き方が二つ：命題の精密さ（275 precisely ── 叙述の正確さの論証版）と、B2+以降の強調の設計（highlighting／emphasis ── 構成そのものが強調装置になる）。社会言語的適切さは応酬（第1柱）ほど前景化しない ── 対立はあるが相手がその場で返してこない。行の宣言にあるのは、意見を簡単な形で述べる 287・283 の2行。上端の横串溶解は叙述族（234が流暢さ・一貫性へ溶ける）より弱く、275/276はなお行為核（argue a case）を保つ ── 論証は最上段まで「何をするか」が残る系である。質フラグ該当行は0件（第一号と同じ。技法・資源行は書面束側〔351〕に現れる）。対話者の両端出現（287支え→276資源）は往復・応答(n)の第2柱版ではない ── 応酬でなく、独話の内部に畳み込まれた対話者である。",
]


# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "287": ["in simple terms", "provided interlocutors are patient"],
    "286": ["simple, direct comparisons"],
    "283": ["relating to everyday life", "using simple expressions"],
    "284": ["briefly"],
    "285": [],
    "281": ["well enough to be followed without difficulty most of the time"],
    "282": ["simple reasons", "a familiar topic"],
    "278": ["at some length"],
    "279": [],
    "280": [],
    "277": [],
    "275": [],
    "276": [],
}


# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。理由は data/eval_axis_grounds.json が行ごと・軸ごとに持つ。
QUALITY_AXES = {
    "287": ["社会言語的適切さ", "言語運用の全般的範囲"],
    "286": ["言語運用の全般的範囲"],
    "283": ["社会言語的適切さ", "言語運用の全般的範囲"],
    "284": [],
    "285": [],
    "281": ["話題の展開"],
    "282": ["言語運用の全般的範囲"],
    "278": ["話題の展開"],
    "279": ["話題の展開"],
    "280": ["話題の展開"],
    "277": ["話題の展開"],
    "275": ["叙述の正確さ", "言語運用の全般的範囲"],
    "276": ["一貫性・結束性", "話題の展開"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "284": "意見・計画・行動について、理由と説明を手短に述べる",
    "285": "誰かがしたことに賛成か否かを説明し、その意見を正当化する理由を挙げる",
}


def build(root="."):
    desc = json.load(open(os.path.join(ROOT, "data", "descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(ROOT, "data", "working_translations_1224.json"), encoding="utf-8"))
    members = {int(no) for no, d in desc.items() if d.get("scale") == SCALE}
    assert members == set(ORDER), f"全数性不一致: {members ^ set(ORDER)}"
    assert len(ORDER) == 13
    tagged = [n for v in THREADS.values() for n in v]
    assert sorted(tagged) == sorted(ORDER), "主タグが完全分割でない"
    assert all(n in set(ORDER) for v in SUBTAGS.values() for n in v), "副タグに帳簿外のNo"
    th = json.load(open(os.path.join(ROOT, "data", "p2_threads.json"), encoding="utf-8"))["scales"][SCALE]
    assert th["族"] == FAMILY, "FAMILYがp2_threads.jsonの族宣言と不一致"
    assert {k: sorted(v) for k, v in THREADS.items()} == {k: sorted(v) for k, v in th["主タグ"].items()}, "THREADSがp2_threads.jsonと不一致"
    assert {k: sorted(v) for k, v in SUBTAGS.items()} == {k: sorted(v) for k, v in th["副タグ"].items()}, "SUBTAGSがp2_threads.jsonと不一致"
    mp = json.load(open(os.path.join(ROOT, "data", "mode_pairs.json"), encoding="utf-8"))
    sys_rec = next(s for s in mp["systems"] if s["族"] == SYSTEM)
    canon = {p["oral"]: p["written"] for p in sys_rec["pairs"] if p["oral"] in set(ORDER)}  # 論証族4対のうち自スケール分（判断(af)）
    assert MODE_PAIRS == canon, "並行対がmode_pairs.json（論証族）と不一致"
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
        "title": "論の提示（Sustained monologue: putting a case）── 第2柱第三号範型・全数シート",
        "scope": "全数（13件。口頭13 ── mode一様、(d)裁定1）",
        "type": "第2柱（産出・談話構築）。梯子型＝構築梯子型（第5型・本採用＝判断(ab)。論証族での再現＝判断(ac)・CEFRカタログ9）。談話課題糸＝立論／理由づけ／比較考量／論構造（論証族4糸、書面Reports and essaysと共有）＋副タグ（対話者・感情・評価）",
        "essence": "一人で、聴衆の前に、主張とその裏づけを組み立てて立てる。梯子は組み立ての複雑化（直言→比較→理由→追跡可能な展開→連鎖→体系化・強調→精密化・相手視点・締め括り）に宿り、聞き手が追えること（followed）が、B1+ で課題に入る。並行対の書面側はReports and essays（型式標本277/356）。",
        "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED, "rows": rows,
        "discussion": DISCUSSION,
    }
    return {ACT: sheet}


if __name__ == "__main__":
    out = build()
    path = os.path.join(HERE, "catalog_p2_putting_a_case.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sheet = out[ACT]
    from collections import Counter
    print(f"生成OK: {path}")
    print(f"行数: {len(sheet['rows'])} / DISCUSSION: {len(sheet['discussion'])}段落")
    print("レベル分布:", dict(Counter(r["level"] for r in sheet["rows"])))
