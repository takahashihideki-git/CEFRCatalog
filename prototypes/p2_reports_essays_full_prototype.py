#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2柱（産出・談話構築）第四号範型：Reports and essays 18件の全数シート。

CEFRカタログ9・判断(ac)。論証族の書面スケール（束：書面論証＋報告＋出典管理＋構成）。裁定：
- 糸7本の完全分割（立論1／理由づけ1／比較考量1／論構造4＋報告5／出典統合2／構成4）
- 論証族4糸は口頭（putting a case）と共有＝糸はモードに先立つ（第二系での再現）
- 並行対は論証族に4組（356↔277・356↔303／359↔305／354↔299。判断(af)）、教示族に1組（364↔270）。354↔278・358↔280は梯子段差
- 351＝質フラグ（構成の技法行、C2本体行350のライダー ── Creative 325+326と同配置）
- 355の支援条件（推敲・修正の機会）＝支え型条件句が書面長文のC1に回帰（この尺度のいちばん上は C2）
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SCALE = "Reports and essays"
ACT = "報告と小論（第2柱：Reports and essays）"
FAMILY = ["論証族", "教示族"]  # 判断(ad)：束スケール＝複数族の糸を同時に使う。教示族の糸（報告／手順357／説明353）を持つ
SYSTEM = "論証族"

# レベル順→No昇順（表示順の正準）
ORDER = [366, 367, 364, 365, 361, 362, 363, 359, 360, 356, 357, 358, 353, 354, 355, 350, 351, 352]

# 談話課題タグ（正準は data/p2_threads.json、本表はbuild()内assertで照合）
THREADS = {
    "立論":     [367],
    "理由づけ": [362],
    "比較考量": [358],
    "論構造":   [359, 356, 354, 350],
    "報告":     [364, 365, 363],
    "手順":     [357],
    "説明":     [353],
    "出典統合": [360, 352],
    "構成":     [366, 361, 355, 351],
}
SUBTAGS = {
    "ジャンル":     [364, 365, 361, 355, 350],
    "結束条件句":   [366],
    "支援条件":     [355],
    "質フラグ":     [351],
    "比較考量":     [362],
    "静的描写":     [357],
}

# モード間並行対（書面側の実装。相手は putting a case。356/277＝同文級・型式標本）
MODE_PAIRS = {354: [299], 356: [277, 303], 359: [305]}  # written -> [orals]。判断(af)で論証族4対＝書面行が複数の口頭行を受けるn:1（356は討論277と講演303の両方の書面側）

R = {  # no -> (exponents, 場面, 組み立て, l1, delta)  列名は判断(dq)
366: (
 ["I like my town. It is small, but it is nice. There is a river, and in summer we swim there. Then we eat ice cream by the water. I love summer because we can swim every day."],
 "関心のある身近な主題について、and・because・then のような接続語で文をつないだ簡単なテキストを書く。",
 "接続語（and / because / then）の選択。単文を並べてからつなぐ、という順序。",
 "「〜て、〜て」を、すべて and でつないでしまう ── 英語では、順序は then、理由は because と、文と文の関係で接続語が替わる。「なぜなら〜だからです」の感覚で、Because の節だけを独立した文にしてしまう（×Because we can swim every day.）。",
 "構成の梯子の最初の段で、この尺度のいちばん下の級。関心のある身近な主題の簡単なテキストを、接続語（and / because / then）で文をつないで書く。日記や物語を書く側の同じ級にも、接続語を挙げる段がある（「創作の文章」No.344 ── and, but, because）。話す側の同じ級では、道順を教える段が順序の接続語を挙げる（「情報のまとまった提供」No.271）。質の尺度「一貫性・結束性」の A2 も、同じ接続語を挙げる（No.1308 ── and, but, because）。",
),
367: (
 ["I watched a film about a dog last night. I think it is a very good film. The story is simple, but I cried at the end. The music is beautiful too."],
 "個人的関心のある話題（生活様式・文化・物語など）について、基本的な日常語彙で印象や意見を書く。",
 "I think の枠と印象語（good / beautiful / simple）。感想と意見の書き分けはまだ求められない。",
 "「よかったです」の一語で終わり、何がどうよかったかが書かれない ── 英語では、何についての意見かを文にする（I think it is a very good film.）。",
 "意見を立てる梯子は、この尺度ではこの一段だけ。この尺度のいちばん下の級。個人的に関心のある話題について、印象と意見を、基本的な日常の語彙と表現で書く。話す側の同じ級の段には、相手が辛抱強く聞いてくれれば、という但し書きがある（「論の提示」No.287）── 書く側のこの段に、その但し書きはない。",
),
364: (
 ["Weekly Report — Sales Team / Date: 12 May / This week we visited four shops. Two shops ordered the new product. We could not visit Green Store because the manager was away. Next week: visit Green Store and send the new price list."],
 "日常的な事実情報を伝え、行動の理由を述べる、標準的な定型書式のごく簡単な報告を書く。",
 "決まった書式（見出し・日付・短い文の並び）の各項目に、中身を入れる。事実と理由を because でつなぐ。",
 "「〜しました。〜しました。」と同じ形の文が続くのを単調と感じて、言い換えたり、長い一文につないだりしてしまう ── 英語の定型の報告では、同じ形の短い文が並んでよい。",
 "報告の梯子の最初の段（同じ B1 に No.365 がある）。決まった書式（standard conventionalised format）のごく短い報告で、日常的な事実情報を伝え、したことの理由を述べる。項目と順序は書式が決めていて、書き手は各項目の中身を書く。話す側の同じ級に、身近な話題の事実情報を報告する段がある（「情報のまとまった提供」No.270 ── そちらは、事前に準備できれば、の但し書きつきで、書式のことは言わない）。",
),
365: (
 ["OUR SCHOOL GARDEN (poster) / [photo] What we grow: tomatoes, beans and flowers. / [photo] Who works there: Class 2B, every Friday. / Why it matters: we eat what we grow, and the garden makes our school beautiful."],
 "写真と短い文章ブロックを使って、短い報告やポスターで話題を提示する。",
 "テキストブロックの機能分担（What / Who / Why の見出し化）。写真との説明関係。",
 "見出しまで「私たちが育てているものは〜です」と文にしてしまう ── 英語の掲示では、見出しは句で止めてよい（What we grow:）。",
 "報告の梯子で、No.364 と同じ B1 の段。短い報告やポスターで、写真と、短い文章のまとまりを使って話題を示す。No.364 は書式に沿って書き、こちらは写真と短いまとまりに分けて見せる。どちらの原文も「ごく短い」「短い」と言い、長い文章を自分で組み立てることは求めていない。",
),
361: (
 ["My Favourite Season (essay) / Winter is my favourite season, and I have three reasons. First, I love snow — the town becomes quiet and white. Second, the food is best in winter: hot soup and mikan by the stove. Finally, winter has New Year, when my whole family meets. For these reasons, winter is special to me."],
 "関心のある話題について、短く簡単なエッセイを書く。",
 "エッセイの最小三部構成（主張→理由の本体→結び）。列挙標識（First / Second / Finally）。",
 "「起承転結」の運びで書き、主張が終わり近くまで出てこない ── 英語の短いエッセイでは、主張が最初の文に来る（Winter is my favourite season, and I have three reasons.）。段落の最初に、その段落で言うことを一文で置く形（topic sentence）が、日本語の作文の習慣にない。",
 "構成の梯子で、A2 の No.366 の次の段（あいだの A2+・B1 に構成の段はない）。文を接続語でつなぐことから、関心のある話題の、短く簡単なエッセイ（essay）へ。原文が言うのは「短く簡単なエッセイ」までで、組み立ての中身は言わない。例に置いたのは、主張・理由・結びの三つの部分と、First / Second / Finally の並べ方。",
),
362: (
 ["Should our school use tablets instead of books? Tablets are light, and students can find information fast. On the other hand, they are expensive, and some students play games in class. Books are cheap and easy on the eyes, but heavy. I think we should use both: books for reading, tablets for research, because each is good at a different job."],
 "個人的関心のある時事的な主題について、簡単な言葉で利点と欠点を並べ、意見を述べて正当化するテキストを書く。",
 "利欠点の対比標識（On the other hand / but）と、考量を受けた意見の正当化（I think ... because）。",
 "良い点だけを並べて結論に進んでしまう（「〜がいいと思います。理由は三つあります」）── この段の原文は、利点と欠点の両方を挙げることを言う。「〜と思います。」で文が終わり、理由が続かない ── 英語では理由が同じ文に入る（I think we should use both ... because each is good at a different job.）。",
 "理由を言う梯子は、この尺度ではこの一段だけ。個人的に関心のある時事的な主題について、簡単な言葉で、利点と欠点を挙げ、意見を述べ、その理由を言う。話す側では、近いことが三つの級の段に分かれている（「論の提示」── A2+ の No.286 が好き嫌いと簡単な直接の比較、B1 の No.284 が意見・計画・行動の理由、B1+ の No.282 が見解を正当化する簡単な理由）。利点と欠点を挙げることを名指しする段は、「論の提示」では B2 の No.280 が最初。",
),
363: (
 ["In the last three months, we received 42 customer messages about the new app. Most messages (31) are about login problems. Nine ask for a dark mode. In my view, we should fix the login first, because it stops people using the app at all."],
 "自分の専門の身近な事柄について、蓄積した事実情報をある程度自信をもって要約・報告し、意見を添える。",
 "数量の正確な要約（42 / 31 / Nine）と、要約→報告→意見の三段の連結。",
 "「〜と思われます」「〜と考えられます」で、事実と意見の境目が見えなくなる ── 英語では、ここからが意見だと示す語を置く（In my view, we should fix the login first）。",
 "報告の梯子で、B1 の二段（No.364・365）の次の段。書式や写真に沿った短い報告から、自分の分野の、日常的なことと日常的でないことの両方について、集まった事実情報を自分で要約し、報告し、意見を述べることへ。「ある程度自信をもって」（with some confidence）がつく。やりとりの側の同じ級に、ほぼ同じ文の段がある（「事実情報の授受」No.555 ── そちらは、同じ情報をやりとりし、確かめ、確認する）。要約することは、仲介の側にもある（「テキストをまとめて伝える（書面）」B1+ の No.843 ── テキストの情報と論点を書いて要約する）。そちらはテキストの中身を伝えるための要約で、こちらは自分の報告のための要約。",
),
359: (
 ["(essay) Should the city centre be car-free? Supporters point to cleaner air and safer streets, and the experience of other cities supports them. Opponents answer that shops depend on drivers — yet deliveries can be scheduled, and car parks can move to the edge. Of the three options — full closure, weekend closure, and a charge — the charge balances both sides best: traffic falls, but access remains. On balance, the arguments for action outweigh those against."],
 "ある見解への賛否の理由を挙げ、さまざまな選択肢の利点・欠点を説明しながら、論を展開するエッセイや報告を書く。",
 "賛否両論の展開（Supporters / Opponents ... yet）と選択肢の考量、結論の宣言（On balance）。",
 "賛成の材料だけを並べた意見文になる ── 日本語の意見文は「私は〜に賛成です。理由は…」で通るが、この段の原文は賛否の両方の理由を言う（Opponents answer that ... — yet ...）。「総合的に考えると」に当たる締めの語（On balance）が出てこず、比べたうえでの結論だということが文に表れない。",
 "論を組み立てる梯子の最初の段。論を展開するエッセイや報告で、ある見解への賛否の理由を挙げ、いくつかの選択肢の利点と欠点を説明する。話す側の同じ級に、準備した発表で同じ二つを述べる段（「聴衆への講演」No.305、ほぼ同じ文）と、選択肢の利点と欠点を挙げて見解を説明する段（「論の提示」No.280）がある。質の尺度「話題の展開」の B2 にも、選択肢の利点と欠点を評価する段がある（No.1285）。",
),
360: (
 ["The three reports agree on the facts but not the cause. The city survey shows rents rising fastest near the new line; the university study links this to shorter commutes; the newspaper's interviews add that landlords improved their buildings early. Read together, they suggest the line raised rents through expectation before it opened."],
 "複数の情報源からの情報と論点を統合する。",
 "情報源ごとの帰属の明示（the survey / the study / the interviews）と、統合の一文（Read together）。",
 "「〜と言われている」「〜とされる」と、出どころを言わない伝聞の形で書いてしまう ── 英語では出典が主語に立つ（The city survey shows ...）。「Aによれば〜。Bによれば〜。」と並べたところで終わり、合わせて何が言えるかの一文が出てこない（Read together, they suggest ...）。",
 "出典を束ねる梯子の最初の段。複数の情報源から、情報と論点をまとめ合わせる（synthesise）。原文はこの一句だけで、何のためにまとめるかは言わない。仲介の側の同じ級に、ほぼ同じ文の段がある（「テキストをまとめて伝える（口頭）」No.815 ── 複数の情報源の情報と論点をまとめ合わせ、別の言語で報告する）。",
),
356: (
 ["(report) This report argues that the fall in sales has one main cause: the January price change. Three findings support this, and the second is decisive. First, sales fell in all regions at once, ruling out local factors. Second — and this is the key point — the fall began in the same week as the new prices. Third, departing customers name the price in most exit surveys. Each finding alone could be chance; together they point one way."],
 "重要な点を適切に強調し、関連する裏づけの詳細を添えて、体系的に論を展開するエッセイや報告を書く。",
 "強調の設計（the second is decisive / this is the key point）と体系性（予告・配列・回収）。",
 "強調を「非常に」「きわめて」のような強めの語に頼り、very important を重ねてしまう ── 英語の報告では、どれが要の論点かを文で言う（Second — and this is the key point — ...）。",
 "論を組み立てる梯子で、B2 の No.359 の次の段。賛否の理由と選択肢の説明から、論の体系的な展開へ ── 重要な点を適切に強調し、関連する裏づけの詳細を添える。話す側の同じ級に、同じ言い方の段が二つある。「論の提示」No.277 は、この文から「エッセイや報告を書く」を除いた文。「聴衆への講演」No.303 は、発表について、重要な点の強調と詳細による裏づけという同じ二つの句を言う。質の尺度「話題の展開」の B2+ の段（No.1280）は、No.277 と同じ文。",
),
357: (
 ["How our bread reaches the shops: flour arrives at the factory at night and is tested for quality. The dough is then mixed and left to rise twice — once all together, and once shaped in tins. After baking, the loaves cool for exactly one hour; warm bread cannot be sliced cleanly. Finally, the vans load at five in the morning, following a route that puts the farthest shop first."],
 "複雑な過程の詳細な記述を書く。",
 "工程の順序標識（then / After / Finally）と受動態の運用（is tested / is mixed）。細部の理由の添え書き。",
 "日本語では主語を言わずに「粉を検査します」と書けるので、英語にするとき毎文 We を主語に立ててしまう ── 英語の工程の記述は、物を主語にした受動態が基調（The dough is then mixed）。",
 "手順を書く梯子は、この尺度ではこの一段だけ。複雑な過程（process）の詳細な記述。話す側では、近い段が一つ下の級にある（「情報のまとまった提供」B2 の No.267 ── 手順のやり方の、明快で詳細な記述）。",
),
358: (
 ["Three fixes have been proposed for the login problem. Rewriting the module is cleanest but takes a quarter. A quick patch ships this week but adds debt we must repay later. Buying a licensed component is fast and solid, yet then we depend on an outside company. Judged by user impact per week, the patch wins now — provided the rewrite is scheduled, not forgotten."],
 "問題に対する異なるアイディアや解決策を評価する。",
 "評価基準の明示（Judged by user impact per week）と選択肢ごとの利欠点の対。条件つき結論（provided ...）。",
 "「総合的に判断して」と書き、何を基準に比べたかが示されない ── 英語では基準を言ってから結論に入る（Judged by user impact per week, the patch wins now）。",
 "比べて選ぶ梯子は、この尺度ではこの一段だけ。ある問題に対する、いくつかの考えや解決策を評価する（evaluate）。B2 の No.359 では、選択肢の利点と欠点の説明は、論を展開するエッセイや報告の一部だった ── この段の原文は、評価することだけを言う。話す側で選択肢の利点と欠点を挙げる段は、一つ下の級にある（「論の提示」B2 の No.280）。",
),
353: (
 ["(from an exposition on urban water supply) Three issues deserve particular attention. The first is loss: nearly a third of treated water never reaches a tap, leaking from pipes laid before 1970. The second is pricing, which currently rewards high use. The third — and the least visible — is governance: responsibility is split across four agencies, so no one owns the problem."],
 "関連する重要な問題を強調しながら、複雑な主題の明快でよく構成された論説を書く。",
 "論点の階層化（Three issues ... The first / The second / The third）と強調の運用（the least visible）。",
 "論点を「第一に、第二に、第三に」と同じ重さで並べ、どれがとくに重要かが出ない ── 英語では、挿入句で一つだけを際立たせる（The third — and the least visible — is governance）。この挿入句の評言に当たる形が、日本語の論説文にない。",
 "説明する梯子は、この尺度ではこの一段だけ。複雑な主題の、明快でよく構成された論説（exposition）を書き、関連する重要な点を際立たせる（underlining the relevant salient issues）。集まった事実情報を要約して報告する段（B1+ の No.363）とは課題が違い、主題そのものを解き明かす文章。重要な点を際立たせることは、論を組み立てる梯子の B2+ の段（No.356 ── 重要な点の適切な強調）も言う。話す側の同じ級の説明の段は、よく似たものどうしの細かな違いを伝える（「情報のまとまった提供」No.263）。",
),
354: (
 ["(from an essay) The four-day week deserves serious study, not because workers want it — of course they do — but because the output evidence keeps surprising us. Trials in several countries found productivity held steady; one bank even reported fewer errors, presumably because tired staff make mistakes. There are subsidiary benefits too: lower commuting costs, easier childcare, and — less obviously — better retention, which saves rehiring costs that rarely appear in the headline numbers."],
 "補助的な論点・理由・適切な例を挙げて、見解をある程度の長さで展開し裏づける。",
 "主論点と補助論点の階層（There are subsidiary benefits too）、挿入句による譲歩と評言（— of course they do —）。",
 "譲歩を「たしかに〜だが、」と別の文で立ててから本論に戻る ── 英語では、挿入句で文の中に入れられる（not because workers want it — of course they do — but because ...）。",
 "論を組み立てる梯子で、B2+ の No.356 の次の段。体系的な展開と強調から、見解をある程度の長さで広げ、補助的な論点・理由・適切な例で裏づけることへ。話す側の同じ級に、同じ言い方を持つ段がある（「聴衆への講演」No.299 ── 複雑な主題の、よく構成された発表）。「論の提示」では、同じ言い方の段が二つ下の級にある（B2 の No.278。あいだに B2+ がある）。質の尺度「話題の展開」の C1 に、ほぼ同じ文がある（No.1279）。",
),
355: (
 ["(introduction) This report examines why the pilot scheme succeeded in one district and failed in the other, drawing on interviews with both teams. It argues that the difference lay not in funding but in timing. / (conclusion) The evidence reviewed here points to a simple rule: schemes succeed when training comes before the change, not after it. The report closes with three recommendations."],
 "話題が関心分野内で、推敲・修正の機会があれば、複雑な学術的・職業的話題の長めの報告・記事・論文にふさわしい序論と結論を書く。",
 "序論の機能定型（examines ... / It argues that ...）と結論の機能定型（The evidence reviewed here points to ...）。本体との呼応。",
 "「はじめに」で背景だけを述べ、主張は結論まで出てこない ── 英語の論文では、主張が序論の終わりに来る（It argues that ...）。「まとめ」で本体をもう一度繰り返す ── 英語の結論は、本体から言えることを一つにして示す（The evidence reviewed here points to a simple rule: ...）。",
 "構成の梯子で、B1+ の No.361 の次の段（あいだの B2・B2+ に構成の段はない）。短く簡単なエッセイから、複雑な学術的・職業的話題の、長めの報告・記事・論文にふさわしい序論と結論へ。話題が関心分野の中にあり、書き直しと推敲の機会があれば、という但し書きがつく ── この尺度で但し書きを持つのは、この段だけ。質の尺度「話題の展開」の C1 に、ほぼ同じことを言う段がある（No.1278 ── 長く複雑なテキストにふさわしい序論と結論）。",
),
350: (
 ["(from a review-essay) The proposal is elegant, and its elegance is the problem. By funding the library through a hotel tax, the council ties culture to tourism — a marriage that flatters both parties until the first bad season. The plan deserves support, but only with a floor: a guaranteed minimum from the general budget, so that the library's opening hours do not rise and fall with the price of a hotel room."],
 "主張を提示したり、提案や文学作品への批評的評価を述べたりする、明快でよどみない複雑な報告・記事・エッセイを書く。",
 "語の選びと文の運びを、ねらって使う（its elegance is the problem ── 褒めた語を、そのまま欠点の名にする）。論点から論点へ、途切れずに移る（smoothly flowing）。批評的評価は、対象が何と何をどう結びつけているかを言う。",
 "批評が「あらすじ＋感想」になる（「〜が印象的だった」「考えさせられた」）── 英語の批評的評価は、対象が何と何をどう結びつけているかを言う（the council ties culture to tourism）。",
 "論を組み立てる梯子の最後の段で、この尺度のいちばん上の級。明快で、よどみなく流れる（smoothly flowing）、複雑な報告・記事・エッセイで、主張を提示するか、提案や文学作品を批評的に評価する。C1 の No.354 は見解の裏づけ方を言い、この段は文章全体の流れを言って、批評的評価（critical appreciation）を加える。作品を評することは、「創作の文章」にレビューを書く段として B1+ から C1 まである（No.334・332・329）。",
),
351: (
 ["This essay makes three claims: that the policy is affordable, that it is popular, and — most importantly — that it is already working elsewhere.", "Two objections remain; I take the weaker first.", "To return to the three claims in order: the policy costs less than the current scheme, most residents support it, and two neighbouring towns already run it."],
 "読み手が重要な点を見つけやすい、適切で効果的な論理構造を与える。",
 "原文が言うのは、読み手が重要な点を見つけやすい論理構造を与えること。そのための型は四つある：主張を冒頭段落の末尾に置く／各段落の第一文を論点文にする／転換点に予告を置く／結論で論点を同じ順序で回収する。例の文は三つで、型と一対一には対応しない。一つ目は、冒頭で論点の数と順を予告する文（This essay makes three claims: ...）。二つ目は、転換点の予告（Two objections remain; I take the weaker first.）で、三つ目の型に当たる。三つ目は、結論での回収（To return to the three claims in order: ...）で、四つ目の型に当たる。",
 "「これから三つの点を述べる」「弱いほうから取り上げる」のような予告は、日本語の論述ではくどく感じられて省かれる ── 英語では書くのが規範（Two objections remain; I take the weaker first.）。",
 "構成の梯子の最後の段で、No.350 と同じ C2。C1 の No.355 の序論と結論から、文章全体の論理構造へ ── 読み手が重要な点を見つけやすい、適切で効果的な構造を与える。原文は文章の種類を言わない。",
),
352: (
 ["Some economists find little effect of the minimum wage on jobs; others report the opposite. One recent study argues the dispute is really about regions, not the wage itself. My own view is narrower than any of these: in high-cost cities the evidence supports increases, and the national debate obscures exactly this point."],
 "自分のアイディアや意見を出典のそれと明確に区別しながら、複雑な学術的・職業的話題についての複数の視点を提示する。",
 "誰の考えかを、文ごとに示す（Some ... others ... One recent study ... My own view）。出典の考えと自分の考えを、同じ文に混ぜない。",
 "「〜とされる」「〜と考えられている」で、誰の主張かを言わないまま進む ── 英語では、文ごとに主語で示す（Some economists find / One recent study argues）。出典の要約からそのまま自分の意見に入り、どこからが自分の考えかが見えない（「〜である。したがって〜」）── 英語では切り替えを語で示す（My own view is ...）。",
 "出典を束ねる梯子の最後の段（あいだの B2+・C1 に、この梯子の段はない）。B2 の No.360 の、情報と論点のまとめ合わせから、複雑な学術的・職業的話題について複数の視点を示し、自分の考えと意見を、出典のものとはっきり区別することへ。複数の情報源をまとめることは、仲介の側の同じ級にもある（「テキストをまとめて伝える（書面）」No.836 ── 異なる情報源の情報を要約し、論と説明を組み立て直す）。そちらは出典の中身をまとめて伝え、こちらは出典の考えと自分の考えを区別して示す。",
),
}

DISCUSSION = [
 # ¶1 背骨
 "この18件の梯子は、書面の構築梯子の外枠を Creative writing と共有しながら、中身を叙述から論証へ差し替える。段名列はCEFR原文語彙に係留する：接続 connectors（366）→ 定型書式 conventionalised format（364）→ 器 essays（361）→ 展開 develops an argument（359）→ 統合 synthesise（360）→ 体系化と強調 systematically / highlighting（356）→ 構成の設計 introduction and conclusion（355）→ 読者のための論理構造 logical structure / reader（351）・視点の区別 distinguishing（352）・よどみない一体化 smoothly flowing（350）。書面の背骨は二層をなす：接続に始まり読者適合に終わる外枠は系に依存せず（Creative と共有）、その中身（叙述の結束／論証の体系化）が系ごとに差し替わる ── 構築梯子型の背骨定義（判断(ab)）は「系非依存の外枠＋系依存の中身」へ精緻化を要する（ladder_templates追随、判断(ac)）。",
 # ¶2 糸
 "スケール内部には糸7本が走る（正準：data/p2_threads.json）。論証族4糸（立論367／理由づけ362／比較考量358／論構造359→356→354→350）は口頭 putting a case と共有 ── 糸はモードに先立つ（判断(z)の発見が第二の族で再現）。ただし書面側は各糸が萎縮し（立論1行・理由づけ1行・比較考量1行）、口頭で三行に分かれた課題が一行に折り畳まれる（362＝286比較＋284理由＋282見解の正当化）── Creative の感情・評価糸（口頭5行→書面1行）と同じ束スケールの萎縮。残る5本のうち3本は**教示族**の糸で、その口頭側は Sustained monologue: giving information（判断(ad)(ae)）── 報告（364→365→363。定型書式→紙面設計→自前の要約）、手順（357。複雑な過程の詳細記述 ── 口頭267との類似度0.661が全比較中の最高値で、判断(ae)で報告糸から再タグ）、説明（353。論説＝expositions であって報告ではない、同じく判断(ae)で再タグ）。本スケールは論証族と教示族を同時に宣言する束スケールである。スケール固有糸は2本：出典統合（360→352。統合→自他の区別）、構成（366→361→355→351。接続語→器→序論結論→論理構造）。叙述族糸の使用ゼロは口頭側と同じ（357の過程記述が静的描写と接するが報告に留置・副タグで交差記録）。束の構造：Creative＝書面叙述＋創作＋批評、本スケール＝書面論証＋報告＋出典管理＋構成。ライダー行の再現：351（質フラグ＝構成の技法行）が本体行350に付随する ── Creative の C1=327+328・C2=325+326 と同配置。説明糸（353論説）は論構造糸の装置（強調）に合流する ── 教示族と論証族の上端収斂（判断(ac)(vii)の所見は再タグ後も維持される）。",
 # ¶3 mode
 "modeは全行「書面」で一様。並行対は論証族に4組（356↔277・356↔303／359↔305／354↔299、mode_pairs登録）、教示族に1組（364↔270）。叙述族の同レベル7対と対照的に、論証族では書面が上の級に置かれる段差が2件（354 C1↔278 B2の同文級＝二級上／358 B2+↔280 B2の同課題＝一級上）── 読み（仮）：推敲可能な媒体では肉づけ・考量に読み手の密度要求が加わり、同じ操作の格が上がる。367（A2）が口頭287の条件句「相手の辛抱強さ」を持たないことも mode差の解法を示す ── 書面は急かさない媒体そのものである。柱間の境界が二箇所で立つ：363の要約・360の統合は仲介（第4柱）と接する（自分の論のための統合 vs 他者の理解のための仲介、の分業）。350の批評的評価は Creative writing の批評糸（334→332→329）と合流 ── 単独構築の作品評という書面上端で、叙述族と論証族の糸が再結合する。",
 # ¶4 L1
 "L1注意は三段の質的転換をなす ── 五例目（授受・第一号・第二号・第三号・本シート）。下段（〜B1）＝統語・接続：and/because/then の選択・because節の独立禁止。中段（B1+〜B2）＝談話・パラグラフ：topic sentence 先行・反対側の論を自分の文章で立ててから返す・出典を主語にする（「〜と言われている」の主語なし伝聞の禁止）。上段（B2+〜C2）＝修辞・帳簿：強調を構成そのもので行う（語気が使えない媒体の帰結）・挿入句による譲歩の畳み込み・序論＝予告／結論＝回収の機能定型（「まとめ」で本体を繰り返さない）・自他の視点の区画（My own view の明示 ── 日本語アカデミック作文でも課題だが、英語は帰属明示の規範が一段強い）。定型書式への充填（364）・利欠点の対比標識（362。On the other hand / but）・数量を文で要約すること（363）は、L1注意ではなく `組み立て` の要素として持つ ── どれも日本語の元の形から来るつまずきではなく、その段の文章の組み立てそのものである。",
 # ¶5 横串
 "効く how well 軸の主軸は話題の展開と一貫性・結束性 ── 書面論証では一貫性・結束性が上端で行そのものになる（351＝読み手のための論理構造）。横串溶解の三例目（234口頭叙述＝流暢さ・一貫性へ／325書面叙述＝文体へ／351書面論証＝結束性・構成へ）であり、C2の smoothly flowing（350）は流暢さの書面版。叙述の正確さ（事実の報告の 364・363、工程の記述の 357、出典との区別の 352）も効く。社会言語的適切さは読者適合・レジスターとして355/350に潜在する（応酬の適切さではない）。質フラグ1件（351）── 第2柱の質フラグは全て書面側に現れている（Creative 3件＋本シート1件、口頭2スケールは0件）：技法・資源が行として析出するのは推敲可能な媒体の側、という規則性の候補（次の書面スケールで検証）。",
]


# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "366": ["simple texts", "familiar subjects", "linking sentences with connectors"],
    "367": ["topics of personal interest", "using basic everyday vocabulary and expressions"],
    "364": ["very brief reports", "in a standard conventionalised format", "routine factual information"],
    "365": ["a short report or poster", "short blocks of text"],
    "361": ["short, simple essays", "topics of interest"],
    "362": ["a topical subject of personal interest", "using simple language"],
    "363": ["within their field", "with some confidence"],
    "359": [],
    "360": [],
    "356": [],
    "357": [],
    "358": [],
    "353": [],
    "354": ["at some length"],
    "355": ["provided the topic is within their field of interest and there are opportunities for redrafting and revision"],
    "350": [],
    "351": [],
    "352": [],
}


# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。理由は data/eval_axis_grounds.json が行ごと・軸ごとに持つ。
QUALITY_AXES = {
    "366": ["一貫性・結束性", "言語運用の全般的範囲"],
    "367": ["社会言語的適切さ", "語彙の範囲"],
    "364": ["話題の展開", "叙述の正確さ"],
    "365": [],
    "361": ["言語運用の全般的範囲"],
    "362": ["話題の展開", "言語運用の全般的範囲"],
    "363": ["叙述の正確さ"],
    "359": ["話題の展開"],
    "360": [],
    "356": ["話題の展開"],
    "357": ["叙述の正確さ", "話題の展開"],
    "358": ["話題の展開"],
    "353": ["一貫性・結束性", "話題の展開"],
    "354": ["話題の展開"],
    "355": ["話題の展開"],
    "350": ["一貫性・結束性"],
    "351": ["一貫性・結束性"],
    "352": ["叙述の正確さ"],
}

# 行の宣言なしの行（判断(ds)・同補2。器のキーの名は「評価軸の未適用」のまま）── その行に固有の理由で置ける軸がない行。枚の主軸が受ける。No.（文字列）→ 問われていること（原文の語で一文）。
QAX_UNAPPLIED = {
    "365": "写真と短い文章のまとまりを使って、短い報告やポスターで話題を提示する",
    "360": "複数の情報源から、情報と論点をまとめ合わせる",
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
    canon = {}
    for pp in sys_rec["pairs"]:
        canon.setdefault(pp["written"], []).append(pp["oral"])
    canon = {k: sorted(v) for k, v in canon.items()}
    assert MODE_PAIRS == canon, "並行対がmode_pairs.json（論証族）と不一致"
    rows = []
    for no in ORDER:
        d = desc[str(no)]
        ex, scene, hw, l1, delta = R[no]
        # 話す側の同じ級の段（MODE_PAIRS）は、delta の文の中に書いてある。帳簿の語を機械で足さない（判断(dr)）。
        for o in MODE_PAIRS.get(no, []):
            assert f"No.{o}" in delta, f"話す側の段 No.{o} が delta にない: {no}"
        rows.append({
            "mode": "書面", "level": d["level"], "no": no,
            "en": d["en"], "jp": tr[str(no)],
            "exponents": ex, "場面": scene, "組み立て": hw, "l1": l1, "delta": delta,
        })
    sheet = {
        "title": "報告と小論（Reports and essays）── 第2柱第四号範型・全数シート",
        "scope": "全数（18件。書面18 ── mode一様、(d)裁定1）",
        "type": "第2柱（産出・談話構築）。梯子型＝構築梯子型（第5型・本採用＝判断(ab)。論証族での再現＝判断(ac)・CEFRカタログ9）。談話課題糸＝立論／理由づけ／比較考量／論構造（論証族4糸、口頭putting a caseと共有）＋報告／出典統合／構成（スケール固有）＋副タグ（ジャンル・結束条件句・支援条件・質フラグ・比較考量・静的描写）",
        "essence": "一人で、不在の読者に向けて、論・報告・小論を書き上げる。梯子は組み立ての複雑化（接続→書式→器→展開→統合→体系化→構成設計→読者のための論理構造）に宿り、書面背骨の外枠（接続に始まり読者適合に終わる）はCreative writingと共有される。並行対の口頭側はputting a case（型式標本356/277）。",
        "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "評価軸の未適用": QAX_UNAPPLIED, "rows": rows,
        "discussion": DISCUSSION,
    }
    return {ACT: sheet}


if __name__ == "__main__":
    out = build()
    path = os.path.join(HERE, "catalog_p2_reports_essays.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sheet = out[ACT]
    from collections import Counter
    print(f"生成OK: {path}")
    print(f"行数: {len(sheet['rows'])} / DISCUSSION: {len(sheet['discussion'])}段落")
    print("レベル分布:", dict(Counter(r["level"] for r in sheet["rows"])))
