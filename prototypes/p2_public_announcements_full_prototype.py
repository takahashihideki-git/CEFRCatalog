#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第2柱（産出・談話構築）第七号範型：Public announcements 4件の全数シート。

CEFRカタログ11・判断(ag)。裁定：
- 族宣言なし（空）── 書面第2柱に対応物を持たず並行対が一件もない初のスケール。
  族の存在理由がモード間接続の器である以上、対のないスケールは無所属でよい。
- 糸1本（告知4行）・厳密単調 ── 最小の構築梯子
- 質フラグ0件（291のstress/intonationは課題持ちの本体行＝271/366と同処理）
- これで第2柱範型7スケール＝範型母集団115件の全数シート化が完了
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

SCALE = "Public announcements"
ACT = "公共アナウンス（第2柱：Public announcements）"
FAMILY = []  # 判断(ag)：並行対を持たないスケールは族宣言なし
SYSTEM = None

ORDER = [294, 293, 292, 291]

THREADS = {
    "告知": [294, 293, 292, 291],
}
SUBTAGS = {
    "支援条件":   [294],
    "流暢さ明記": [292, 291],
}

MODE_PAIRS = {}

R = {  # no -> (exponents, 場面, 組み立て, l1, delta)  列名は判断(dq)
294: (
 ["The store will close at eight o'clock. Thank you.",
  "The next train leaves from Track 3 at ten fifteen. Track 3, ten fifteen."],
 "店や駅や学校のような場で、前もって練習しておいた、決まった内容のごく短いアナウンスをする（例では、閉店の時刻、次の電車の番線と時刻）。",
 "原文が言うのは、ごく短く、練習してあること（very short, rehearsed）、内容が、予測できる、覚えたものであること（predictable, learnt content）、集中して聞く用意のある相手に通じること。例に置いたのは、用件を一文で言って Thank you. で終える形と、番線と時刻をそのまま繰り返す形（Track 3, ten fifteen.）。",
 "「本日はご利用いただきまして、まことにありがとうございます。〜でございます」と、用件の前後に挨拶と礼の文を置く日本語のアナウンスの形のまま、英語でも文を重ねる ── 例は、用件の一文と Thank you. だけ。",
 "告知の梯子の最初の段で、この尺度のいちばん下の級（Pre-A1・A1 に段はない）。予測できる、覚えた内容の、ごく短い練習済みのアナウンスを、集中して聞く用意のある相手に通じるように言う。通じるかどうかを聞き手の構えで言うことは、質の尺度「音韻」の A2 の段にもある（No.1199 ── 聞き手が聞き取ろうと努めれば通じる）。練習することは、方略の尺度「事前の準備」の A2 の段が言う（No.376）。同じ A2 に、短い、練習した発表をする段がある（「聴衆への講演」No.312）。同じ A2 で、相手の側の条件を但し書きに持つ段が、ほかの尺度に二つある（「論の提示」No.287 ── 相手が辛抱強ければ、「聴衆への講演」No.313 ── 繰り返しを頼めて、答えの言い方を助けてもらえれば）。聞く側の同じ A2 に、短く明瞭で簡単なアナウンスの要点をつかむ段がある（「告知と指示を聞く」No.61）。聞く側は、A1 にもアナウンスを聞く段を持つ（「告知と指示を聞く」No.66）。",
),
293: (
 ["Attention, please. Today's meeting will start at three o'clock, not two. The room is the same, Room 5. Thank you.",
  "May I have your attention? The bus for the station leaves in ten minutes from the main gate. Please do not be late."],
 "職場や学校のような自分の持ち場で、その日の予定や変更について、前もって練習した短いアナウンスをする（例では、会議の開始時刻の変更、駅行きのバスの出発）。",
 "原文が言うのは、短く、練習してあること（short, rehearsed）、話題が自分の分野の日常的な出来事であること、強勢やイントネーションに問題があってもはっきり通じること（despite possible problems with stress and intonation … clearly intelligible）。例に置いたのは、呼びかけ（Attention, please.／May I have your attention?）で始め、用件を一文ずつ言い、変わった点を前の内容と並べて言う形（at three o'clock, not two）。",
 "「会議は三時からとなりました」と、新しい時刻だけを言う日本語の形のまま、変わる前の時刻を言わない ── 例は、前の時刻と並べて言う（at three o'clock, not two）。",
 "告知の梯子で、A2 の No.294 の次の段（あいだの A2+ に段はない）。No.294 から、原文で四つが変わる ──「ごく短い」が「短い」に、「予測できる、覚えた内容」が「自分の分野の日常的な出来事に関わる話題」に、「集中して聞く用意のある相手に通じる」が「はっきり通じる」になり、強勢やイントネーションに問題があっても、という句が加わる。「練習済みの」（rehearsed）は変わらない。質の尺度「音韻」の B1 の二つの段が、強勢とイントネーションに難があっても通じることを、同じ語で言う（No.1207・1191）。「聴衆への講演」の A2+ に、同じ句の段がある（No.310 ── 日常生活に関わる話題についての、短い、練習した発表）。「聴衆への講演」で「練習した」を言う段は A2+ までで、この尺度は B1 まで言う。聞く側の同じ B1 に、空港や駅や乗り物の公共アナウンスを聞く段がある（「告知と指示を聞く」No.58）。",
),
292: (
 ["Ladies and gentlemen, a small change to today's programme. The two o'clock talk will move to the main hall — that is the big room on your left. Everything else stays the same. If you have any questions, the staff at the desk will help you."],
 "会場や施設のような場で、予定の変更のような、その場で起きたことについてアナウンスをする（例では、講演の部屋の変更）。原文が言う話題は、たいていの一般的な話題。",
 "原文が言うのは、受け手に負担や不便をかけない程度の明瞭さ・流暢さ・自発性（with a degree of clarity, fluency and spontaneity which causes no strain or inconvenience to the recipient）。例に置いたのは、呼びかけ（Ladies and gentlemen）、変更の用件、短い文での言い足し（that is the big room on your left）、聞き手が次にすることを言う結び（the staff at the desk will help you）の順。",
 "",
 "告知の梯子で、B1 の No.293 の次の段（あいだの B1+ に段はない）。No.293 にあった「短い、練習済みの」がなくなり、「自発性」（spontaneity）が入る。話題は、自分の分野の日常的な出来事から、たいていの一般的な話題へ。強勢やイントネーションに問題があっても、という句はなくなり、受け手に負担や不便をかけない程度の明瞭さ・流暢さ・自発性で、という限定になる。質の尺度「流暢さ」の B2 に、同じ句の段がある（No.1327 ── どちらの側にも負担をかけない程度の流暢さと自発性）。「聴衆への講演」の同じ級の段も同じ句を持つ（No.306 ── 続けての質問に答える段。そちらは、話す側と聴衆のどちらにも負担をかけない、と言い、こちらは受け手だけを言う）。「たいていの一般的な話題」（most general topics）は、質の尺度「語彙の範囲」の B2 の段と同じ句（No.1158）。発音の明瞭さは、質の尺度「音韻」の B2 の段が言う（No.1190）。聞く側の同じ B2 に、具体的・抽象的な話題のアナウンスを聞く段がある（「告知と指示を聞く」No.54）。",
),
291: (
 ["This is the LAST call for flight two five one to Sapporo. Passengers Sato and Ito, please come to Gate 4 IMMEDIATELY. The gate closes in FIVE minutes — five, not fifteen.",
  "Welcome to the hall. Please note: today's concert has NO interval, so we ask you to take your seats NOW. Doors close in two minutes."],
 "空港の搭乗口や会場のような場で、急ぎの用件や大事な注意を、どこが大事かが声の調子で分かるようにアナウンスする（例では、最終の搭乗案内、休憩のない公演の着席の案内）。",
 "原文が言うのは、流暢に、ほとんど苦もなく（fluently, almost effortlessly）、強勢とイントネーションを使って、意味の細かな違いを正確に伝えること（using stress and intonation to convey finer shades of meaning precisely）。例に置いたのは、大事な語を強く言う形（LAST／IMMEDIATELY／NO／NOW ── 例の大文字は強勢の位置）と、聞き違えやすい二つの数を、強勢で言い分ける形（FIVE minutes — five, not fifteen）。",
 "「五分です。十五分ではありません」と、文を足して違いを言う日本語の形のまま、同じ調子で二つの文を言う ── 例は、一語を強く言って言い分ける（FIVE minutes — five, not fifteen）。",
 "告知の梯子で、B2 の No.292 の次の段（あいだの B2+ に段はない）。この尺度のいちばん上の級（C2 に段はない）。受け手に負担をかけない程度の明瞭さ・流暢さ・自発性から、流暢に、ほとんど苦もなく、強勢とイントネーションで意味の細かな違いを正確に伝えることへ。強勢とイントネーションは、B1 の No.293 では、問題があっても通じる、という句の中にあり、この段では、意味を伝える手立てとして言われる。「流暢に、ほとんど苦もなく」は、質の尺度「流暢さ」の C1 の段と同じ句（No.1324）。強勢とイントネーションで言いたいことを正確に表すことは、質の尺度「音韻」の C1 の段が言い（No.1205）、「意味の細かな違いを伝える」という同じ句は、その C2 の段にある（No.1203）。「意味の細かな違いを正確に伝える」は、質の尺度「叙述の正確さ」の C2 の段とも同じ句（No.1311 ── そちらは、限定の言い方を使って伝える）。聞く側の同じ C1 に、聞き取りにくい公共アナウンスから情報を拾う段がある（「告知と指示を聞く」No.52）。",
),
}

DISCUSSION = [
 # ¶1 背骨
 "この4件は、最小の構築梯子である ── 単糸・四段・厳密単調。段名列はCEFR原文語彙に係留する：予測可能な学習済み内容 predictable, learnt content（294）→ 分野の日常的な出来事・韻律の許容つき clearly intelligible despite possible problems（293）→ 一般的な話題・受け手の無負担 no strain or inconvenience（292）→ 意味の陰影の韻律的精度 finer shades of meaning precisely（291）。組み立ての複雑化はここでは内容の構成でなく送達の精度に宿る ── 内容の自由度（固定→分野内→一般）と韻律の精度が同じ梯子の上で同時に上がっていく。受け手は全段で基準の側にいる（集中する用意のある受け手→明瞭に理解可能→受け手の無負担→陰影まで届く）── 教示族が受け手基準を文言に持たなかったのと対照的に、告知は受け手の受信状態そのものが達成の定義であることを、行の文言が最初から最後まで言い続ける。",
 # ¶2 糸
 "糸は告知の1本のみ（固有糸）、族宣言は空である（正準：data/p2_threads.json）。空でよい根拠（判断(ag)）：族は判断(ad)でモード間並行対の器として立てられた語彙であり、本スケールは書面第2柱に対応物を一件も持たない ── 並行対ゼロのスケールに族を割り当てる必要はなく、無所属が帳簿の実態をそのまま写す。副タグは2種：支援条件（294 の、集中して聞く用意のある相手に通じる、という句。294→293→292 で、聞き手の側を言う句は、集中して聞く用意のある相手に通じる → はっきり通じる → 受け手に負担や不便をかけない、と変わる。同じ三段で、練習済みであること、内容の範囲、強勢とイントネーションの句も変わるので、条件が一つずつ外れていく形ではない）、流暢さ明記（292/291）。",
 # ¶3 mode
 "modeは全行「口頭」で一様。並行対を一件も持たない初のスケールである ── 告知の書面形（掲示・通知・案内文）は現実には存在するが、CEFR は、それを書くことを言う段を、第2柱にも第1柱にも置いていない。いちばん近いのは、第1柱・伝言の授受（Notes, messages and forms）の書き置きの段（662）だが、特定の相手に宛てた伝言で、不特定多数への告知ではない。掲示（notices）は、読む側の段（140・141・146）に出る。口頭の告知と口頭の伝言中継（No.612・電話伝言、判断(v)）の境界も、同じところに走る ── 告知は不特定多数への一方向の送達、伝言は特定の受領者への三者中継であり、行の移動はない。",
 # ¶4 L1注意（日本語の元の形を添えられる項目だけ。カタログ60第6便で l1 に合わせて書き直した）
 "L1注意は、日本語の元の形を添えられる項目だけにした。挨拶と礼の文を用件の前後に重ねること（294 ──「本日はご利用いただきまして…〜でございます」）、変更の告知で新しい内容だけを言うこと（293 ──「三時からとなりました」）、違いを、文を足して言うこと（291 ──「五分です。十五分ではありません」）。292 は `l1` が空である。数や場所の繰り返し方、呼びかけ・用件・念押しの順、短い文での言い足しは、例から取った言い方の形なので `組み立て` に置いた。日本語話者は英語のアナウンスを聞いた経験は多いが、言う側の決まった言い方を使う機会が少ない、という読みと、日本語の調子のまま大事な語を平らに言う、という読みは、日本語の形を示せないので、`l1` には置いていない。",
 # ¶5 シート主軸と行の宣言（カタログ60第6便で宣言に合わせて書き直した）
 "シート主軸は音韻と流暢さの二本。音韻は4行のすべてで行の宣言に入る ── 原文が、どのくらい通じるかを段ごとに言う（294 集中して聞く用意のある相手に通じる、293 強勢やイントネーションに問題があってもはっきり通じる、292 明瞭さ、291 強勢とイントネーションで意味の細かな違いを伝える）。質の尺度「音韻」の同じ級の段が、同じ語か同じ中身で言う（No.1199、No.1207・1191、No.1190、No.1205）。音韻を主軸に持つ枚は、掃いた29枚でこの枚だけ。流暢さは B2 と C1 の2行（292・291）で、どちらも質の尺度「流暢さ」の同じ級の段と同じ句を持つ（No.1327・1324）。A2 と B1 の2行（294・293）は、練習済みであること（rehearsed）を言い、事前の準備を宣言している。B2 で rehearsed がなくなり、自発性（spontaneity）が入る ── 練習して言う段から、その場で言う段へ、という上がり方が、この尺度の中に書かれている。行の宣言は4行のすべてにあり、音韻4行、流暢さ2行、事前の準備2行、言語運用の全般的範囲1行（294）、語彙の範囲1行（292）、叙述の正確さ1行（291）。最上段（291）は C1 で、この尺度に C2 の段はない。291 の原文は、流暢さの C1 の段の句（fluently, almost effortlessly）と、質の尺度が C2 に置いている句（convey finer shades of meaning precisely ── 叙述の正確さの No.1311、音韻の No.1203）でできている。それでも「アナウンスをする」という行為を言うので、質だけを言う行ではない。副タグ「質フラグ」は、話す側の五つの尺度で0件だが、質の尺度と同じ文や同じ句を持つ段は、話す側にもある（叙述・経験の語りの 248・241・236、この枚の 292・291）。呼びかけや結びの言い方は、原文が言わないので、社会言語的適切さは置いていない。",
]


# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "294": ["very short, rehearsed", "predictable, learnt content", "who are prepared to concentrate"],
    "293": ["short, rehearsed", "in their field", "despite possible problems with stress and intonation"],
    "292": ["most general topics", "with a degree of clarity, fluency and spontaneity"],
    "291": ["almost effortlessly"],
}


# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。理由は data/eval_axis_grounds.json が行ごと・軸ごとに持つ。
# 行の宣言なしの行はないので、「評価軸の未適用」の器は置かない。
QUALITY_AXES = {
    "294": ["音韻", "事前の準備", "言語運用の全般的範囲"],
    "293": ["音韻", "事前の準備"],
    "292": ["音韻", "流暢さ", "語彙の範囲"],
    "291": ["音韻", "叙述の正確さ", "流暢さ"],
}


def build(root="."):
    desc = json.load(open(os.path.join(ROOT, "data", "descriptors_en_1224.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(ROOT, "data", "working_translations_1224.json"), encoding="utf-8"))
    members = {int(no) for no, d in desc.items() if d.get("scale") == SCALE}
    assert members == set(ORDER), f"全数性不一致: {members ^ set(ORDER)}"
    assert len(ORDER) == 4
    tagged = [n for v in THREADS.values() for n in v]
    assert sorted(tagged) == sorted(ORDER), "主タグが完全分割でない"
    assert all(n in set(ORDER) for v in SUBTAGS.values() for n in v), "副タグに帳簿外のNo"
    th = json.load(open(os.path.join(ROOT, "data", "p2_threads.json"), encoding="utf-8"))["scales"][SCALE]
    assert th["族"] == FAMILY, "FAMILYがp2_threads.jsonの族宣言と不一致"
    assert {k: sorted(v) for k, v in THREADS.items()} == {k: sorted(v) for k, v in th["主タグ"].items()}, "THREADSがp2_threads.jsonと不一致"
    assert {k: sorted(v) for k, v in SUBTAGS.items()} == {k: sorted(v) for k, v in th["副タグ"].items()}, "SUBTAGSがp2_threads.jsonと不一致"
    mp = json.load(open(os.path.join(ROOT, "data", "mode_pairs.json"), encoding="utf-8"))
    for s in mp["systems"]:
        assert not any(p["oral"] in set(ORDER) or p["written"] in set(ORDER) for p in s["pairs"]), "並行対ゼロのはずのスケールが対に登場"
    # 糸の厳密単調
    order_lv = ["Pre-A1", "A1", "A2", "A2+", "B1", "B1+", "B2", "B2+", "C1", "C2"]
    for t, ns in THREADS.items():
        lv = [order_lv.index(desc[str(n)]["level"]) for n in ns]
        assert all(lv[i] < lv[i + 1] for i in range(len(lv) - 1)), f"糸が厳密単調でない: {t}"
    rows = []
    for no in ORDER:
        d = desc[str(no)]
        ex, scene, hw, l1, delta = R[no]
        rows.append({
            "mode": "口頭", "level": d["level"], "no": no,
            "en": d["en"], "jp": tr[str(no)],
            "exponents": ex, "場面": scene, "組み立て": hw, "l1": l1, "delta": delta,
        })
    sheet = {
        "title": "公共アナウンス（Public announcements）── 第2柱第七号範型・全数シート",
        "scope": "全数（4件。口頭4 ── mode一様、(d)裁定1）",
        "type": "第2柱（産出・談話構築）。梯子型＝構築梯子型（第5型・判断(ab)）。単糸4行の最小構成・族宣言なし（並行対を持たない初のスケール、判断(ag)）",
        "essence": "不特定多数へ、一方向に、確実に届ける。梯子は内容の構成でなく送達の精度に宿り（固定内容→分野内→一般の話題→韻律による陰影）、受け手の受信状態が全段で達成の定義になる。書面対応物ゼロ＝族無所属。",
        "原文の限定句": ORIGINAL_LIMITS, "評価軸": QUALITY_AXES, "rows": rows,
        "discussion": DISCUSSION,
    }
    return {ACT: sheet}


if __name__ == "__main__":
    out = build()
    path = os.path.join(HERE, "catalog_p2_public_announcements.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    sheet = out[ACT]
    from collections import Counter
    print(f"生成OK: {path}")
    print(f"行数: {len(sheet['rows'])} / DISCUSSION: {len(sheet['discussion'])}段落")
    print("レベル分布:", dict(Counter(r["level"] for r in sheet["rows"])))
