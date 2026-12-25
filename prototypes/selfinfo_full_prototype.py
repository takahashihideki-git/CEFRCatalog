# -*- coding: utf-8 -*-
"""第3周-5第三陣：自己に関する情報提供5件の全数シート（外部化型）。
実行すると prototypes/catalog_selfinfo.json を生成する。"""
import json, os

ACT = '自己に関する情報提供'
TITLE = '自己に関する情報提供（Giving personal information）── 全数シート'
SCOPE = '全数（5件。口頭2＋書面3）'
TYPE_ = '主張的（assertive）── 自分が何者かを伝える。下位系＝情報授受系、梯子型＝外部化型（消失点A2。外部化先＝事実情報の授受・情報管理相と面接。第3周-5第三陣で確定）'
ESSENCE = '自分が何者かを伝える。Pre-A1〜A2で出尽くす起点行為 ── 名前・国籍・職業の粒から自己紹介の型まで。深化は事実情報の授受（情報管理相）と面接へ外部化される。'

ROWS = [
(650, '書面', ["My name is Ken. I am from Japan.", "I like music.（辞書を引きながら）"],
 "辞書を参照しながら、基本的な個人情報を短い句・文で伝える。",
 "",
 "ローマ字の姓名順（Ken Sato か Sato Ken か）が、書くたびに揺れやすい ── 順が揺れると、相手の側では二人の人物になる。",
 "この行為の最初の段。辞書を引きながら、短い句や文で書く。"),
(687, '書面', ["Single / Japan / Student（メニューから選択）", "I am an engineer.（翻訳ツールを参照して）"],
 "メニューから選ぶか、オンライン翻訳ツールを参照できれば、自分についての短く簡単な情報をオンラインに投稿する。",
 "",
 "職業・属性を和製英語（salaryman 等）で書いてしまう ── プロフィール欄の選択肢には、通じる英語がすでに並んでいる。",
 "No.650 と同じ級。辞書を引きながら書く形に対し、プロフィール欄の選択肢と翻訳ツールを使って書く形。"),
(599, '口頭', ["My name is Ken Sato. K-E-N.", "I live in Tokyo. I am a student."],
 "個人的な事柄について、非常にゆっくり・明瞭・直接的・非慣用的に尋ねられれば、面接で簡単で直接的な質問に答える。答えは短い決まった形（My name is ... / I live in ...）。",
 "",
 "日本語の名前は、言うだけでは相手に伝わりにくい ── 綴りを言い添えないと、名乗りが完結しない（綴りを尋ねる側の段は「明確化・繰り返しの要求」No.746）。",
 "この行為の口頭の最初の行で、面接で答える段。相手が非常にゆっくり明瞭に、直接的な言い方で尋ねてくれることが条件。面接の尺度の一つ上の A2 は「面接での質問と応答」No.597。自分の名前や年齢を口頭で言い尋ねる段そのものは、一つ下の Pre-A1 で「事実情報の授受」にある（No.579・584）。"),
(571, '口頭', ["Where are you from? — I'm from Osaka. And you?", "What do you do? — I work in a bookshop."],
 "個人情報を尋ね、提供する。",
 "",
 "訊かれて答えるだけで終わりがち ── 英語では、答えたあとに尋ね返す（And you?）ところまでが一つの応答になる。答えるだけが続くと、尋問のような空気になる。",
 "A1 の面接で答える段（No.599）に付いていた条件（ゆっくり明瞭に尋ねてもらえること）がなくなり、自分からも尋ねる。自分と他人のことを尋ねあう段は、一つ下の A1 で「事実情報の授受」（No.575）にあり、原文はほとんど重なる ── こちらは対象を個人情報に絞った段。"),
(643, '書面', ["Hello, my name is Ken Sato. I am 30 and I work at a small company in Tokyo.", "I like cooking and tennis. Nice to meet you!"],
 "自己紹介する短いメール・手紙などで、日常的な性質の個人情報を伝える。例の構成は、名乗り・属性・趣味・結び。",
 "",
 "日本語の自己紹介の謙遜の決まり文句（「つまらない者ですが」）を、そのまま英語にしてしまう ── 英語の自己紹介は、事実を前向きに並べるのが礼儀になる。",
 "この行為の書面の最後の行。Pre-A1 の短い句や文（No.650）が、自己紹介の決まった形の文章にまとまる。自己紹介は、一つ上の A2+ で「事実情報の授受」（No.679）にも現れる ── オンラインで自己紹介し、質問に答えるやりとり。"),
]

ORDER = [650, 687, 599, 571, 643]

DISCUSSION = [
"【消失点A2 ── 起点行為の外部化】 全5件がPre-A1〜A2に収まり、A2で梯子が閉じる外部化型。B1以上の「自己を語る」は、事実情報の授受・情報管理相（背景説明・詳細度の調整）、面接（595以降の自己呈示）、経験・出来事の叙述（第2柱）へ外部化される ── 自己情報は英語学習の入口で型として完成し、以後は各行為の素材になる。",
"【場面 ── 書面はプロフィール、口頭は面接と社交】 書面（650/687/643）は自己紹介文・プロフィール欄という「書式」の系列、口頭（599/571）は面接と社交の応答。Pre-A1の二件がともに道具の支え（辞書・メニュー・翻訳ツール）を明記する点は、CEFR2020が補助ツールを正規の足場として認める設計の最初の現れ。",
"【往復・応答の点検 ── And you? が対称往復の最小形】 571が尋ね・提供の両側を一つの記述文に持ち、返しの一言（And you?）が往復を閉じる ── 授受シートの質問応答相の自己情報版。599は受ける側のみで、面接シート597へ続く前段。",
"【口頭2・書面3 ── (o)判定＝非成立（B2未達型）】 Correspondence系列は650（Pre-A1）・643（A2）でB2帯に届かず、判定＝非成立（B2未達型）。書面上端643の「型への到達」が本行為の完成形で、以後の書面自己呈示は応募・出願（641）と業務書簡（授受640）の領分。",
"【点検総括・語彙裁定】 外部化型で確定（仮判定どおり）。質の軸の主軸は叙述の正確さ（650・687・599・571 の宣言の先頭）で、643 の宣言は言語運用の全般的範囲（原文の short）と社会言語的適切さ（自己紹介の手紙）。質の軸とは別に、方略（道具の使用＝650/687）が効く。語彙裁定（判断(s)）：single（687・Pre-A1行）＝記述文由来（relationship status のメニュー選択肢）、固有名詞（Japan・K-E-N ほか）＝allowlist裁定。engineer は収録内で通過。",
]

# 原文（en）の限定句 ── 条件句・様態句・範囲句（判断(dh)補、矢印 原典→帳簿／書物）。
# 規律5（判断(au)、No.547の事故）と観点⑥の指差しをデータで残す。キーは No.（文字列）、
# 値は en の部分文字列の列。限定句のない行は空リスト。検査Eが語境界で留めて照合する。
ORIGINAL_LIMITS = {
    "650": ["basic personal information", "short phrases and sentences", "with reference to a dictionary"],
    "687": ["short simple statements", "provided they can select them from a menu and/or refer to an online translation tool"],
    "599": ["simple direct questions", "put very slowly and clearly in direct, non-idiomatic language"],
    "571": [],
    "643": ["of a routine nature", "short"],
}

# 行ごとの評価軸（判断(dl)(dp)）── No.（文字列）→ 評価軸（質の軸13本＝data/howwell_axes_182to13.json ∪ 方略の軸11本＝data/strategy_axes_106to11.json の「軸」）の名の列。
# 順は理由の種類の並び（同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有。判断(ds)補）。howwell は畳んだので、軸の名はここだけが持つ。
QUALITY_AXES = {
    "650": ["叙述の正確さ", "言語運用の全般的範囲"],
    "687": ["叙述の正確さ", "言語運用の全般的範囲"],
    "599": ["叙述の正確さ", "言語運用の全般的範囲"],
    "571": ["叙述の正確さ"],
    "643": ["言語運用の全般的範囲", "社会言語的適切さ"],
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
    json.dump(data, open(os.path.join(here, 'catalog_selfinfo.json'), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = data[ACT]["rows"]
    assert len(rows) == 5 and len(DISCUSSION) == 5
    print(f"catalog_selfinfo.json 生成OK: {len(rows)}行（口頭{sum(1 for r in rows if r['mode']=='口頭')}＋書面{sum(1 for r in rows if r['mode']=='書面')}）")
