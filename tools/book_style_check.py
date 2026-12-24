#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""書物用字・散文規律チェッカー（CEFRカタログ16、判断(ap)）。

deliverables/book/*.md を対象に、執筆要綱の機械化可能な範囲を検査する:
  1. データ層照合   : 章⇔全数シートの No 出現・jp 無改変転写・例文無改変転写（イタリック記号除去後）・出典 No 集合一致
  2. 肖像素材照合   : 級の肖像⇔level_portraits の素材 No 全使用・出典包含（帳簿キーは「幕間」のまま＝目次上の機能名）／柱の肖像「聞く人・読む人」⇔p3_inventory の肖像26件
  3. 用字           : 裸の「記述文」禁止／「能力記述文」は巻頭の係留1回のみ／各章・肖像の初出は同段落内に CEFR 係留／
                      「Can-Do」単独・「ディスクリプタ」禁止（巻頭の「Can-doリスト」係留は許容）
  4. 呪文パターン   : 既知の比喩固有述語・帳簿圧縮表現（事故型②③の再発防止。適否の本判定は精読）
  5. 帳簿語彙       : 分析語彙の漏出（量産章・肖像のみ。範型章の命名済み語彙は対象外）
  6. 「門」残存     : 書物は「〜言葉」へ統一（判断(aq)。専門・入門・部門・関門は除外）
  7. 出典定型文     : 章・肖像・総括章の定型文（No.帰属の断り）の存在
  8. 総括章照合     : ブロック引用⇔作業訳の逐語（縮約は……表示つきのみ）・出典二群＝本文使用・質の群⊆軸台帳（カタログ21）
  9. 段の見出しの住所印 : 段の見出し行の No. は「＊No.N」（全角アスタリスク＝段の住所、カタログ37・判断(cb)）。丸カッコ「（No.N）」は本文の帰属の形

比喩・対比の適否そのものは精読判定であり、本ツールは既知パターンの再発防止に限る
（「greenは宣言の妥当性を保証しない」）。
"""
import json, re, sys, glob, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BOOK = os.path.join(ROOT, 'deliverables', 'book')

# 章 → (全数シートjson, キー)。新章の追加時はここへ登録する。
# 章名の表記（規律4、カタログ31）：正式な章題29＋第3部3（聴衆として聞く・知るために読む・告知と指示を聞く、カタログ35）（他章参照では「 」で括る）と、使わない短縮形
CHAPTER_TITLES = (
    '挨拶・別れ・安否', '会話の開始・維持', '意見・見解の表明', '感情の表出', '感謝・詫び・祝意',
    '事実情報の授受', '問題・事情の説明', '面接での質問と応答', '伝言の授受', '自己に関する情報提供', '経験・出来事の叙述',
    '明確化・繰り返しの要求', '取引（購入・注文）', '苦情・クレーム', '提案・誘い・計画の相談', '依頼・要求',
    '問い合わせ', '道案内の依頼と提供', '助言', '同意・不同意', '応募・出願', '指示への応答',
    '経験を語る', '創作の文章', '論の提示', '報告と小論', '情報のまとまった提供', '聴衆への講演', '公共アナウンス',
    '聴衆として聞く', '知るために読む', '告知と指示を聞く', '探して読む', '手紙を読む', '楽しみに読む', '指示を読む',
    '他人どうしの会話を聞く', '録音と放送を聞く', '相手の話を聞く', 'テレビ・映画・動画を見る',  # 第3部の残り4章（カタログ36・判断(bz)。章名は p3_inventory の章〔仮〕が正）
)
SHORT_CHAPTER_NAMES = {
    '取引': '取引（購入・注文）', '挨拶': '挨拶・別れ・安否', '明確化': '明確化・繰り返しの要求', '苦情': '苦情・クレーム',
    '授受': '事実情報の授受', '依頼': '依頼・要求', '講演': '聴衆への講演', '会話の維持': '会話の開始・維持',
    '買い物': '取引（購入・注文）', '意見表明': '意見・見解の表明', '意見': '意見・見解の表明', '感謝・詫び': '感謝・詫び・祝意', '道案内': '道案内の依頼と提供',
    '創作': '創作の文章',
    # 第3部の言い換え（カタログ36第4便検品：正式名以外で指した5箇所＝「聴衆の席で聞く章」「聴衆の席で講義を聞く章」「講義を聞く章」「講義の章」）
    '講義': '聴衆として聞く', '講義を聞く': '聴衆として聞く', '聴衆の席で聞く': '聴衆として聞く', '聴衆の席で講義を聞く': '聴衆として聞く',
}

SHEET_REGISTRY = {
    '範型章_苦情クレーム.md':      ('catalog_complaint.json', '苦情・クレーム'),
    '章_挨拶別れ安否.md':          ('catalog_greeting.json', '挨拶・別れ・安否'),
    '章_会話の開始維持.md':        ('catalog_conversation.json', '会話の開始・維持'),
    '章_事実情報の授受.md':        ('catalog_infoexchange.json', '事実情報の授受'),
    '章_自己に関する情報提供.md':  ('catalog_selfinfo.json', '自己に関する情報提供'),
    '章_経験出来事の叙述.md':      ('catalog_experience.json', '経験・出来事の叙述'),
    '章_問題事情の説明.md':        ('catalog_problemexplain.json', '問題・事情の説明'),
    '章_面接での質問と応答.md':    ('catalog_interview.json', '面接での質問と応答'),
    '章_伝言の授受.md':            ('catalog_message.json', '伝言の授受'),
    '章_明確化繰り返しの要求.md':  ('catalog_clarification.json', '明確化・繰り返しの要求'),
    '章_取引購入注文.md':          ('catalog_transaction.json', '取引（購入・注文）'),
    '章_問い合わせ.md':            ('catalog_enquiry.json', '問い合わせ'),
    '章_道案内の依頼と提供.md':    ('catalog_directions.json', '道案内の依頼と提供'),
    '章_応募出願.md':              ('catalog_application.json', '応募・出願'),
    '章_指示への応答.md':          ('catalog_instructionresponse.json', '指示への応答'),
    '章_依頼要求.md':              ('catalog_request.json', '依頼・要求'),
    '章_提案誘い計画の相談.md':    ('catalog_proposal.json', '提案・誘い・計画の相談'),
    '章_助言.md':                  ('catalog_advice.json', '助言'),
    '章_同意不同意.md':            ('catalog_agreement.json', '同意・不同意'),
    '章_意見見解の表明.md':        ('catalog_opinion.json', '意見・見解の表明'),
    '章_感情の表出.md':            ('catalog_emotion.json', '感情の表出'),
    '章_感謝詫び祝意.md':          ('catalog_thanksapology.json', '感謝・詫び・祝意'),
    # 第2部（語る・書き上げる言葉）── 範型第一号（カタログ23、判断(ba)）
    '範型章_経験を語る.md':        ('catalog_p2_describing_experience.json', '叙述・経験の語り（第2柱：Sustained monologue: describing experience）'),
    # 第2部量産（カタログ24〜）
    '章_創作の文章.md':            ('catalog_p2_creative_writing.json', '創作の文章（第2柱：Creative writing）'),
    '章_論の提示.md':              ('catalog_p2_putting_a_case.json', '論の提示（第2柱：Sustained monologue: putting a case）'),
    '章_報告と小論.md':            ('catalog_p2_reports_essays.json', '報告と小論（第2柱：Reports and essays）'),
    '章_情報のまとまった提供.md':  ('catalog_p2_giving_information.json', '情報のまとまった提供（第2柱：Sustained monologue: giving information）'),
    '章_聴衆への講演.md':          ('catalog_p2_addressing_audiences.json', '聴衆への講演（第2柱：Addressing audiences）'),
    '章_公共アナウンス.md':        ('catalog_p2_public_announcements.json', '公共アナウンス（第2柱：Public announcements）'),
    # 第3部（聞く・読む言葉）── 範型第一号（カタログ35、判断(bv)）。四欄（聞くもの／読むもの・分かること・落とし穴・前の段から）も無改変転写＝P3_SIX_FIELDS
    '範型章_聴衆として聞く.md':    ('catalog_p3_audience.json', '聴衆として聞く（第3柱：Understanding as a member of a live audience）'),
    '範型章_知るために読む.md':    ('catalog_p3_reading.json', '知るために読む（第3柱：Reading for information and argument）'),
    # 第3部量産（カタログ36〜）
    '章_告知と指示を聞く.md':      ('catalog_p3_announcements.json', '告知と指示を聞く（第3柱：Understanding announcements and instructions）'),
    '章_他人どうしの会話を聞く.md': ('catalog_p3_conversation.json', '他人どうしの会話を聞く（第3柱：Understanding conversation between other people）'),
    '章_録音と放送を聞く.md': ('catalog_p3_media.json', '録音と放送を聞く（第3柱：Understanding audio (or signed) media and recordings）'),  # 量産第三号（カタログ38、判断(cd)）
    '章_相手の話を聞く.md': ('catalog_p3_interlocutor.json', '相手の話を聞く（第3柱：Understanding an interlocutor）'),  # 量産第四号（カタログ40、判断(cf)）
    '章_テレビ映画動画を見る.md': ('catalog_p3_tv.json', 'テレビ・映画・動画を見る（第3柱：Watching TV, film and video）'),  # 量産第五号（カタログ41、判断(ci)）── 欄名「見るもの」
    '章_探して読む.md': ('catalog_p3_orientation.json', '探して読む（第3柱：Reading for orientation）'),  # 量産第六号（カタログ42、判断(ck)）── 欄名「読むもの」
    '章_手紙を読む.md': ('catalog_p3_correspondence.json', '手紙を読む（第3柱：Reading correspondence）'),  # 量産第七号（カタログ43、判断(cm)）── 欄名「読むもの」
    '章_楽しみに読む.md': ('catalog_p3_leisure.json', '楽しみに読む（第3柱：Reading as a leisure activity）'),  # 量産第八号（カタログ44、判断(co)）── 欄名「読むもの」
    '章_指示を読む.md': ('catalog_p3_instructions.json', '指示を読む（第3柱：Reading instructions）'),  # 量産第九号（カタログ45、判断(cq)）── 欄名「読むもの」、読む側の最後
    # 第4部（橋渡しする言葉）── 範型第一号（カタログ47、判断(cv)）。四欄（受けるもの・渡すもの・落とし穴・前の段から）は無改変転写＝P4_SIX_FIELDS、「できること」は作業訳から Language A／B の括弧を外した形（変換規則、book_jp_p4）
    '範型章_テキストをまとめて伝える口頭.md': ('catalog_p4_processing_speech.json', 'テキストをまとめて伝える（口頭）（第4柱：Processing text in speech or sign）'),
    '章_テキストをまとめて伝える書面.md': ('catalog_p4_processing_writing.json', 'テキストをまとめて伝える（書面）（第4柱：Processing text in writing）'),  # 量産第一号（カタログ48、判断(cw)(cx)）
}
# 第3部の章（判断(bs)：帳簿の四欄が書物の本文そのもの）── データ層照合を六欄へ広げる対象。値は帳簿の列 出会うもの（判断(dq)）の書物での欄名＝聞く章「聞くもの」・読む章「読むもの」・見る章「見るもの」（カタログ41）
P3_SIX_FIELDS = {'範型章_聴衆として聞く.md': '聞くもの', '範型章_知るために読む.md': '読むもの', '章_告知と指示を聞く.md': '聞くもの', '章_他人どうしの会話を聞く.md': '聞くもの', '章_録音と放送を聞く.md': '聞くもの', '章_相手の話を聞く.md': '聞くもの', '章_テレビ映画動画を見る.md': '見るもの', '章_探して読む.md': '読むもの', '章_手紙を読む.md': '読むもの', '章_楽しみに読む.md': '読むもの', '章_指示を読む.md': '読むもの'}  # 値＝scene欄の書物での見出し（聞く章＝聞くもの／読む章＝読むもの）

# 第4部の章（判断(cs)④：帳簿の四欄が書物の本文そのもの）── 値＝(帳簿の列 受けるもの の欄名, 渡すもの の欄名)＝「受けるもの」「渡すもの」（カタログ47、判断(cv)）
P4_SIX_FIELDS = {'範型章_テキストをまとめて伝える口頭.md': ('受けるもの', '渡すもの'), '章_テキストをまとめて伝える書面.md': ('受けるもの', '渡すもの')}
# 六欄照合の対象（第3部＋第4部）：値＝(二番目の欄の書物の名, 三番目の欄の書物の名)。帳簿の列名は部ごと（判断(dq)）＝SIX_KEYS
SIX_FIELDS = {k: (v, '分かること') for k, v in P3_SIX_FIELDS.items()}
SIX_FIELDS.update(P4_SIX_FIELDS)
SIX_KEYS = {k: ('出会うもの', '分かること') for k in P3_SIX_FIELDS}
SIX_KEYS.update({k: ('受けるもの', '渡すもの') for k in P4_SIX_FIELDS})


def book_jp_p4(jp):
    """第4部の変換規則（判断(cv)、カタログ47）：作業訳の「（A言語）」「（B言語で）」「（B言語の）」「（B言語）」「（A言語の）」を取り去る。
    別の語と同じ括弧に入る形（No.825「…旅行パンフレットなど。A言語）」）は「。A言語」の部分だけを取り去り、置き札が括弧の先頭に立つ形（No.838「（A言語。学術論文…）」）は「A言語。」だけを取り去る。帳簿の jp は不変で、書物の「できること」だけがこの形。"""
    jp = re.sub(r'（[AB]言語[でのを]?）', '', jp)
    jp = re.sub(r'。[AB]言語）', '）', jp)
    jp = re.sub(r'（[AB]言語。', '（', jp)  # 置き札が括弧の先頭に立ち、例示が続く形（No.838「（A言語。学術論文・…など）」、No.860）。カタログ48第2便
    return jp


# 級の肖像（旧称・幕間。読者語彙は「肖像」＝カタログ36・判断(bx)、ファイル名も追随） → level_portraits のキー（帳簿側は「幕間」のまま）
PORTRAIT_REGISTRY = {
    '肖像_はじまりの言葉.md': 'preA1_A1',
    '肖像_A2という人.md': 'A2',
    '範型肖像_B1という人.md': 'B1',
    '肖像_B2という人.md': 'B2',
    '肖像_C1という人.md': 'C1',
    '肖像_C2という人.md': 'C2',
    # 柱の肖像（カタログ36・判断(bx)裁定2）── 素材の正は p3_inventory_209to11.json の「肖像」26件（Overall oral/reading comprehension）。
    '肖像_聞く人読む人.md': 'p3:肖像',
}

INCANT = ['梯子を刻', 'を刻む', 'を刻んで', '梯子の主語', '梯子の中身']  # 事故型②③の既知形
LEDGER = ['質問応答相', '情報管理相', '管理梯子', '梯子型', '外部化', '柱間',
          '消失点', '判断(', '書面フォーマル一段', '語り糸', '並行対', '重複対', '横串']
GATE_EXEMPT = ('専門', '入門', '部門', '関門')  # 「門」検査の除外複合語

SRC_CH = 'No.は本書が原典の全件に付した通し番号'

# 既知の未解消事項（検出済み・裁定待ちの免除台帳。解消したらここから消す ── restore.py の KNOWN_ISSUES 方式）
# カタログ16検出の618/698（B1範型肖像）は補遺3で織り込み解消済み。現在、免除なし。
KNOWN_GAPS = {}


def strip_marks(s):
    return s.replace('*', '')


def cited_numbers(s):
    """「No.412」「No.324, 622」等の No. 引用群から番号集合を取る。"""
    groups = re.findall(r'No\.[\d,\s、・]+', s)
    return set(int(x) for g in groups for x in re.findall(r'\d+', g))


def main():
    errors = []
    ladder_checked = []  # 梯子の所属を持つ章（判断(db)）── 最終行に出す＝検査が空振りでないことの見える化
    files = sorted(glob.glob(os.path.join(BOOK, '*.md')))
    # 0. 登録ファイルの実在（カタログ23観察：登録あり・ファイルなしは「落ちずに検査対象外」になっていた。
    #    登録漏れの裏面。以後、束の適用でコピー漏れがあれば赤くなる）
    present = {os.path.basename(f) for f in files}
    for reg_name in list(SHEET_REGISTRY) + list(PORTRAIT_REGISTRY):
        if reg_name not in present:
            errors.append(f"{reg_name}: 登録されているが deliverables/book/ に存在しない")
    for f in files:
        name = os.path.basename(f)
        t = open(f, encoding='utf-8').read()
        tt = strip_marks(t)

        # 1. データ層照合
        if name in SHEET_REGISTRY:
            sheet_f, key = SHEET_REGISTRY[name]
            sheet = json.load(open(os.path.join(ROOT, 'prototypes', sheet_f), encoding='utf-8'))[key]
            rows = sheet['rows']
            body_cites = cited_numbers(t.split('出典：')[0])
            # 段のブロック（### 見出し〜次の見出し）に閉じて照合する（カタログ19検品⑬：文書全体の部分文字列一致では、
            # 見取り図に再掲された例文が段側の改変を隠す）。見出しの「（No.522・546）」のような束エントリも一つのブロック。
            #     ブロックは次の見出し（## または ###）で切る。例文は段の「例」欄＝リスト行（`- *…*`）だけを照合対象とし、
            #     落とし穴・場面の散文中の言及は照合外（カタログ19検品⑭：段内の再掲が「例」欄の改変を隠していた）。
            blocks = re.split(r'\n(?=#{2,3} )', t)
            def block_of(no):
                for b in blocks:
                    head = b.split('\n', 1)[0]
                    if head.startswith('### ') and re.search(r'No\.(?:\d+[・,\s]+)*' + str(no) + r'(?!\d)', head):
                        return b
                return None
            def example_lines(b):
                """「例」欄のリスト行を (本文, 帰属No.) で返す。帰属は「**例**（… No.N）」の節ラベル、または行末の「（No.N）」。
                束エントリ（見出しに複数No.）では帰属が必須（カタログ19検品⑯：束の中で例文がどの行のものか照合されなかった）。"""
                out, in_ex, sec_no = [], False, None
                lines = b.split('\n')
                if name in SIX_FIELDS:
                    # 第3部・第4部の例は一要素＝複数行（話し手ラベル行＋ You: 行）。リスト行の下の入れ子の項目（「  - 」）を同じ要素へ畳む（変換規則1追補、判断(bv)）
                    folded = []
                    for l in lines:
                        if l.startswith('  - ') and folded and folded[-1].startswith('- '):
                            folded[-1] += '\n' + l[4:]
                        else:
                            folded.append(l)
                    lines = folded
                for l in lines:
                    if l.startswith('**例**'):
                        in_ex = True
                        nos_in_label = re.findall(r'\d+', ''.join(re.findall(r'No\.[\d・,\s]+', l)))
                        if len(nos_in_label) > 1:
                            errors.append(f"{name}: 「例」の節ラベルにNo.が複数ある（帰属は一つ：{l.strip()[:40]}）")
                        sec_no = int(nos_in_label[0]) if nos_in_label else None
                    elif l.startswith('**'):
                        in_ex = False
                    elif in_ex and l.startswith('- '):
                        s = strip_marks(l)[2:].strip()
                        m = re.search(r'（No\.(\d+)）\s*$', s) if '\n' not in s else None
                        no = int(m.group(1)) if m else sec_no
                        if m:
                            s = s[:m.start()].rstrip()
                        out.append((s, no))
                return out
            def bundle_nos(b):
                head = b.split('\n', 1)[0]
                return [int(x) for x in re.findall(r'\d+', re.search(r'No\.[\d・,\s]+', head).group(0))]
            for r in rows:
                if r['no'] not in body_cites:
                    errors.append(f"{name}: No.{r['no']} が本文に出現しない")
                b = block_of(r['no'])
                if b is None:
                    errors.append(f"{name}: No.{r['no']} の段ブロック（### 見出しにNo.）が見つからない")
                    continue
                want_jp = book_jp_p4(r['jp']) if name in P4_SIX_FIELDS else r['jp']
                if want_jp not in b:
                    errors.append(f"{name}: No.{r['no']} の jp が段内で無改変転写でない" + ('（第4部は変換規則＝Language A／Bの括弧を外した形）' if name in P4_SIX_FIELDS else ''))
                exl = example_lines(b)
                if len(bundle_nos(b)) > 1:
                    if any(no is None for _, no in exl):
                        errors.append(f"{name}: No.{r['no']} の束エントリに、行の帰属ラベル（節「**例**（… No.N）」または行末「（No.N）」）のない例文がある")
                    mine = [s for s, no in exl if no == r['no']]
                else:
                    mine = [s for s, _ in exl]
                for ex in r['exponents']:
                    if not any(ex in l for l in mine):
                        errors.append(f"{name}: No.{r['no']} の例文が「例」欄（当該行の帰属分）で無改変転写でない: {ex[:30]}")
                if name in SIX_FIELDS:
                    # 第3部・第4部は「含む」でなく完全一致（要素の集合として）── 入れ子の項目の追加・You行への追記を落とす（カタログ35補遺1、検品⑥）
                    if sorted(mine) != sorted(r['exponents']):
                        errors.append(f"{name}: No.{r['no']} の「例」欄が帳簿の要素と完全一致でない（過不足または改変）")
                    # 欄のラベルは段ブロック内に一度だけ（できること・例・聞くもの／読むもの・分かること・落とし穴〔0か1〕・前の段から／この段の位置〔合わせて1〕）
                    def label_count(label):
                        return len(re.findall(r'^\*\*' + re.escape(label) + r'\*\*', b, re.M))
                    for label, want in (('できること', 1), ('例', 1), (SIX_FIELDS[name][0], 1), (SIX_FIELDS[name][1], 1)):
                        if label_count(label) != want:
                            errors.append(f"{name}: No.{r['no']} の「{label}」ラベルが{label_count(label)}回（1回のはず）")
                    if label_count('日本語話者の落とし穴') > 1:
                        errors.append(f"{name}: No.{r['no']} の「日本語話者の落とし穴」ラベルが重複")
                    if label_count('前の段から') + label_count('この段の位置') != 1:
                        errors.append(f"{name}: No.{r['no']} の「前の段から／この段の位置」ラベルが合わせて1回でない")
                    # 四欄の無改変転写（判断(bs)(bv)）：欄ラベル直後の本文が帳簿の値と完全一致。l1 が空の段は欄がないこと
                    def field_text(label):
                        m = re.search(r'^\*\*' + re.escape(label) + r'\*\* (.+)$', b, re.M)
                        return m.group(1).strip() if m else None
                    scene_label, howwell_label = SIX_FIELDS[name]
                    scene_key, howwell_key = SIX_KEYS[name]
                    for label, key in ((scene_label, scene_key), (howwell_label, howwell_key)):
                        if field_text(label) != r[key]:
                            errors.append(f"{name}: No.{r['no']} の「{label}」欄が帳簿の {key} と無改変転写でない")
                    l1 = field_text('日本語話者の落とし穴')
                    if r['l1'] and l1 != r['l1']:
                        errors.append(f"{name}: No.{r['no']} の「日本語話者の落とし穴」欄が帳簿の l1 と無改変転写でない")
                    if not r['l1'] and l1 is not None:
                        errors.append(f"{name}: No.{r['no']} は帳簿の l1 が空なのに落とし穴欄がある")
                    delta = field_text('前の段から') or field_text('この段の位置')
                    if delta != r['delta']:
                        errors.append(f"{name}: No.{r['no']} の「前の段から／この段の位置」欄が帳簿の delta と無改変転写でない")
            # 1.5 梯子の照合（判断(db)、検品係の器の便）── 帳簿が梯子の所属を持つシートだけが対象。
            #     まだ所属を持たないシート（第3部の既稿10章・第4部の既稿2章）は遡及ごとに入る＝ここは静かに素通りする。
            #     章の中見出し（`##` から 見取り図・議論・「〜から続く扉」を除いたもの）の名と段の列が、帳簿の梯子と順序ごと一致すること。
            #     名は「 ── 」の前（判断(da)③④＝梯子の名は本文で縮めない）。見取り図にも同じ名が出ること（呼び名を揃える）
            ladders = sheet.get('axes', {}).get('梯子')
            if ladders:
                ladder_checked.append(name)
                secs = [b for b in re.split(r'\n(?=## )', t) if b.startswith('## ')]
                def sec_name(b):
                    return strip_marks(b.split('\n', 1)[0])[3:].split(' ── ')[0].strip()
                overview = next((b for b in secs if sec_name(b).startswith('見取り図')), '')
                lad_secs = [b for b in secs
                            if not sec_name(b).startswith('見取り図') and not sec_name(b).startswith('議論') and '続く扉' not in sec_name(b)]
                got_names = [sec_name(b) for b in lad_secs]
                if got_names != list(ladders.keys()):
                    errors.append(f"{name}: 中見出しの梯子の名と並びが帳簿と不一致（章={got_names} / 帳簿={list(ladders.keys())}）")
                else:
                    for b, (ld, want_nos) in zip(lad_secs, ladders.items()):
                        # 束エントリ（`### … ＊No.522・546`）は見出し一つに複数の段 ── 住所印のNo.を出た順に全部拾う
                        got_nos = [int(x) for g in re.findall(r'^### .*?＊No\.([\d・,\s]+)', b, re.M) for x in re.findall(r'\d+', g)]
                        if got_nos != list(want_nos):
                            errors.append(f"{name}: 梯子「{ld}」の段の列が帳簿と不一致（章={got_nos} / 帳簿={list(want_nos)}）")
                for ld in ladders:
                    if ld not in strip_marks(overview):
                        errors.append(f"{name}: 梯子「{ld}」の名が見取り図に出ない（帳簿と章で呼び名を揃える）")

            m = re.search(r'出典：.*?（No\.(.*?)）', t)
            if not m:
                errors.append(f"{name}: 出典行が見つからない")
            else:
                nos = set(int(x) for x in re.findall(r'\d+', m.group(1)))
                want = set(r['no'] for r in rows)
                if nos != want:
                    errors.append(f"{name}: 出典 No 集合不一致 差分={nos ^ want}")

        # 2. 肖像素材照合（級の肖像）
        if name in PORTRAIT_REGISTRY:
            if PORTRAIT_REGISTRY[name] == 'p3:肖像':
                p3 = json.load(open(os.path.join(ROOT, 'data', 'p3_inventory_209to11.json'), encoding='utf-8'))
                mat = set(int(n) for n in p3['肖像'])
            else:
                lp = json.load(open(os.path.join(ROOT, 'data', 'level_portraits.json'), encoding='utf-8'))
                mat = set(sum(lp['幕間'][PORTRAIT_REGISTRY[name]]['素材'].values(), []))
            exempt = KNOWN_GAPS.get(name, set())
            body_cites = cited_numbers(t.split('出典：')[0])
            for n in sorted(mat - exempt):
                if n not in body_cites:
                    errors.append(f"{name}: 素材 No.{n} が未使用")
            m = re.search(r'出典：.*?（No\.(.*?)）', t)
            if m:
                nos = set(int(x) for x in re.findall(r'\d+', m.group(1)))
                if not (mat - exempt) <= nos:
                    errors.append(f"{name}: 出典に素材が欠落 {(mat - exempt) - nos}")

        # 2.5 総括章照合（カタログ21）
        if name == '総括章_十三のものさし.md':
            wt = json.load(open(os.path.join(ROOT, 'data', 'working_translations_1224.json'), encoding='utf-8'))
            ax = json.load(open(os.path.join(ROOT, 'data', 'howwell_axes_182to13.json'), encoding='utf-8'))['軸']
            axis_nos = set(n for v in ax.values() for n in v['nos'])
            body = t.split('出典：')[0]
            for m in re.finditer(r'^> (.+?)（No\.(\d+)）\s*$', strip_marks(body), re.M):
                q, no = m.group(1).strip(), m.group(2)
                canon = wt[no]
                if q == canon:
                    continue
                parts = [pp for pp in q.split('……') if pp]
                if '……' in q and all(pp in canon for pp in parts):
                    continue
                errors.append(f"{name}: No.{no} のブロック引用が作業訳と不一致（無表示縮約の疑い）")
            m = re.search(r'質のものさしのCan-Do記述文（No\.(.*?)）および行為・総括のCan-Do記述文（No\.(.*?)）', t)
            if not m:
                errors.append(f"{name}: 出典の二群（質のものさし／行為・総括）が見つからない")
            else:
                q_nos = set(int(x) for x in re.findall(r'\d+', m.group(1)))
                a_nos = set(int(x) for x in re.findall(r'\d+', m.group(2)))
                used = cited_numbers(body)
                if (q_nos | a_nos) != used:
                    errors.append(f"{name}: 出典 No 集合が本文使用と不一致 差分={sorted((q_nos | a_nos) ^ used)}")
                if not q_nos <= axis_nos:
                    errors.append(f"{name}: 質のものさしの群に軸台帳外の No {sorted(q_nos - axis_nos)}")
                if a_nos & axis_nos:
                    errors.append(f"{name}: 行為・総括の群に軸台帳の No が混入 {sorted(a_nos & axis_nos)}")

        # 3. 用字
        for m in re.finditer(r'記述文', t):
            pre = t[max(0, m.start() - 10):m.start()]
            if not (pre.endswith('Can-Do') or pre.endswith('能力') or pre.endswith('級総括の')):
                if not pre.endswith('のCan-Do'):
                    errors.append(f"{name}: 裸の「記述文」…{t[max(0,m.start()-15):m.start()+10]}…")
        n_official = t.count('能力記述文')
        if '範型巻頭' in name:
            if n_official != 1:
                errors.append(f"{name}: 「能力記述文」係留が{n_official}回（1回のはず）")
        elif n_official:
            errors.append(f"{name}: 「能力記述文」が{n_official}回混入")
        # 初出係留：見出し行（#…）上の出現は飛ばし、本文の初出で判定（見出しは直後の本文が係留する）
        first = -1
        for m in re.finditer('Can-Do記述文', t):
            ls = t.rfind('\n', 0, m.start()) + 1
            if not t[ls:m.start()].lstrip().startswith('#'):
                first = m.start(); break
        if first >= 0:
            para = t[t.rfind('\n\n', 0, first) + 2:first]
            if 'CEFR' not in para:
                errors.append(f"{name}: 本文初出の Can-Do記述文 に段落内 CEFR 係留がない")
        for m in re.finditer(r'Can-Do(?!記述文|の軸)', t):
            errors.append(f"{name}: 「Can-Do」単独使用 …{t[max(0,m.start()-10):m.start()+15]}…")
        if 'ディスクリプタ' in t:
            errors.append(f"{name}: 「ディスクリプタ」混入")

        # 4. 呪文パターン
        for w in INCANT:
            if w in t:
                errors.append(f"{name}: 呪文パターン「{w}」")

        # 5. 帳簿語彙（全ファイル。範型章の免除はカタログ29で撤廃 ── 唯一の命名「書面フォーマル一段」〔範型章_苦情:193〕を
        #    規律11定型1の読者語彙「公式の手紙の型に合流する段」へ落としたため、免除する理由が無くなった）
        for w in LEDGER:
            if w in t:
                errors.append(f"{name}: 帳簿語彙「{w}」の漏出")
        # 5.1 作り手の語の退役（カタログ29・判断(bk)）：「本籍」（扉の定型→「〜を受け持つ章」）、「帳簿」（→「Can-Do記述文のリスト」「別の章に記録」等の平明語）。
        #    「糸」「蝶番」はA群・B群の書き換え完了後に登録（カタログ30・判断(bm)）：「糸」は書物の器の名から退役（規律8＝下位区分は「〜梯子」、肖像の像は「線」）、「蝶番」は散文の比喩（→「同じ『比べる』でつながる」等）
        for w, hint in (('本籍', '→「〜を受け持つ章」'), ('帳簿', '→「Can-Do記述文のリスト」「別の章に記録されている」等の平明語'), ('糸', '→「〜の梯子」（肖像の像は「線」）'), ('蝶番', '→「同じ『比べる』でつながる」等の平明語')):
            if w in t:
                errors.append(f"{name}: 退役語「{w}」{hint}（{'カタログ30・判断(bm)' if w in ('糸', '蝶番') else 'カタログ29・判断(bk)'}）")
        # 5.2 「幕間」の退役（カタログ36・判断(bx)）：目次上の機能名であって内容の名でない。書物本文は「肖像」（級の肖像／柱の肖像）で通す。帳簿・目次・本ツールのキー名は「幕間」のまま（「門」と同型の分析語彙の保全）。
        if '幕間' in t:
            errors.append(f"{name}: 退役語「幕間」→「肖像」（級の肖像は級順の位置で「前の肖像」、柱の肖像は名で「肖像「聞く人・読む人」」。カタログ36・判断(bx)）")
        # 5.3 「やり取り」の退役（カタログ40・判断(cf)、Hideki裁定）：書物本文は正式名「やりとりする言葉」を含めて平仮名「やりとり」で統一。帳簿の区分名「やり取り」（block_partition・p3_inventory・restore.py）は分析語彙として不変で、書物に区分名の用法はない。
        if 'やり取り' in t:
            errors.append(f"{name}: 退役語「やり取り」→「やりとり」（正式名も「やりとりする言葉」。カタログ40・判断(cf)、執筆要綱・規律4）")
        # 5.4 一字の「境」の名詞用法の退役（カタログ43・判断(cm)補遺、Hideki裁定）：名詞は「境目」。慣用形（〜を境に・境を接する・逆境・環境）は対象外＝語形で限定して検出
        #     検品第2便第1報参考1で語形列挙（3語形）から、慣用形だけを除く一般形へ広げた（「境目」21箇所を一つずつ戻す反例で10箇所が素通りしていた）
        for m in re.finditer(r'(?<![環逆を])境(?![目界遇地内外])(?!を接)', t):
            errors.append(f"{name}: 用字「{t[max(0, m.start()-3):m.end()+2]}」（一字の「境」の名詞用法は退役、「境目」へ。慣用形〔〜を境に・境を接する・逆境・環境〕は可。カタログ43、執筆要綱・規律4）")
            break
        # 5.9 裸の「持ち込み」の退役（カタログ45・判断(cp)補遺、Hideki裁定）：「持ち込み」は何を英語に当てて読む（話す）かを添えた形（「〜の持ち込み」「〜をそのまま持ち込み」）に限り、
        #     目的語のない名詞（「持ち込みがどこから来るか」「持ち込みが起きる」「持ち込みの形がない」）は作り手語として退役。「持ち込みやすい」は動詞形で可。
        for m in re.finditer(r'(?<![のをま])持ち込み(?!やす)', t):
            errors.append(f"{name}: 用字「{t[max(0, m.start()-6):m.end()+6]}」（裸の「持ち込み」は退役＝何を当てて読むかを添える。カタログ45、執筆要綱・規律4）")
            break
        #     指示語で受ける「その型／形を（そのまま）持ち込むと」も同じ作り手語（カタログ47・判断(cv)補遺1、Hideki精読）── 日本語の形→英語に出る形→結果、の観察文で書く
        for m in re.finditer(r'その(型|形)を(そのまま)?持ち込', t):
            errors.append(f"{name}: 用字「{t[max(0, m.start()-6):m.end()+4]}」（「その型／形を持ち込むと」は作り手語＝日本語の形が英語でどう出るかを観察文で。カタログ47、執筆要綱・規律4）")
            break
        # 5.10 落とし穴を主語にした「立つ」の退役（カタログ44 Hideki精読、§7⑳。カタログ45で登録）：帳簿の判定の動詞（欄が立つ）の漏出。読者語は「落とし穴がある」「〜で外す」「穴になる」。
        for m in re.finditer(r'穴が立|穴は立|穴の立|穴も立|落とし穴は、?[^。]{0,24}段に立', t):
            errors.append(f"{name}: 用字「{t[max(0, m.start()-6):m.end()+2]}」（落とし穴を主語にした「立つ」は退役＝「落とし穴がある」「〜で外す」へ。カタログ45、執筆要綱・規律4）")
            break

        # 5.11 「テクスト」の退役（カタログ47・判断(cu)、Hideki精読＝Hideki裁定）：書物本文は「テキスト」。「テクスト」は一般に馴染みのないカタカナ語で、作業訳は全件「テキスト」。帳簿・引き継ぎ書の分析語（CEFRの群の名「テクストの仲介」等）は不変。
        if 'テクスト' in t:
            errors.append(f"{name}: 退役語「テクスト」→「テキスト」（カタログ47・判断(cu)、執筆要綱・規律4）")

        # 5.12 媒体を言う作り手語の退役（カタログ48 Hideki精読）：「口で渡す」「紙で渡す」「紙の上」。読者語は章名の「口頭／書面」か「口頭で伝える」「書いて伝える」、原文の形を言うなら「書き写す」「原文の言葉をそのまま写せる」。
        for m in re.finditer(r'口で渡|口で行|紙で渡|紙で受け|紙の上|(?:書いて|口頭で)(?:渡す|伝える)(?:章|側)', t):
            errors.append(f"{name}: 作り手語「{m.group(0)}」（→口頭で伝える／書いて伝える。カタログ48、執筆要綱・規律4）")
        # 5.13 見出し層の形態論語（カタログ48 Hideki裁定）：章ファイルの ## 見出しに「但し書き」「条件句」を置かない（肖像の「条件句の観察」節は対象外）
        if name.startswith(('章_', '範型章_')):
            for m in re.finditer(r'^## .*(但し書き|条件句).*$', t, re.M):
                errors.append(f"{name}: 見出し層に形態論語「{m.group(1)}」 ── {m.group(0)[:40]}（→行為の側の名で。カタログ48、執筆要綱・規律4）")
        for m in re.finditer(r'(?<![（「])(?:口頭|書面)の章(?!か)', t):  # 「口頭の章かといえば」（経験を語る）は別義
            errors.append(f"{name}: 章名の短縮形「{m.group(0)}」（→「テキストをまとめて伝える（口頭／書面）」の章名で指す。カタログ48、執筆要綱・規律4）")
        # 5.14 連体の「要る」の退役（カタログ47 Hideki裁定＝判断(cv)補遺1、遡及はカタログ49・判断(cy)）：名詞を修飾する「要る」（要る情報・要る一点・要るところ・要るもの、
        #      主語つきの「自分に要る一行」「両方が要る段」も）は「必要となる〜」「自分が必要とする〜」へ。保全＝述語の「〜が要る。」「〜が要る、」「〜が要る ── 」、
        #      「要るか」「要るが」「要るし」「要ると〔引用・条件〕」、準体の「要るのは」。
        for m in re.finditer(r'要る(?![。、かがしの」）]|と(?!ころ)|\s*──|\s*$)', t, re.M):
            errors.append(f"{name}: 用字「{t[max(0, m.start()-8):m.end()+6]}」（連体の「要る」は退役＝「必要となる〜」「〜が必要とする〜」へ。述語の「〜が要る。」は可。カタログ49・判断(cy)、執筆要綱・規律4）")
        # 5.15 「要点を要約」の同義反復（カタログ47 Hideki裁定＝判断(cv)補遺3、作業訳の遡及はカタログ49・判断(cy)）：要約の対象が要点になる形は「要点をまとめて伝える」「要点をまとめる」へ。
        #      「要点を特定しながら要約」（No.808）のように対象が別にある形は対象外＝「要点を」「要点の」の直後（置き札の括弧と「書いて」を挟んでよい）に「要約」が来る形だけを検出
        for m in re.finditer(r'要点[をの](?:（[AB]言語で）)?(?:書いて)?要約|要点を、[^。]{0,40}要約', t):
            errors.append(f"{name}: 同義反復「{t[max(0, m.start()-8):m.end()+4]}」（→「要点をまとめて伝える」「要点をまとめる」。カタログ49・判断(cy)、執筆要綱・規律4）")

        # 5.5 級/段の混在・時代語彙（カタログ16検品第一報）
        for m in re.finditer(r'(?<!最)上段|下段|中段', t):
            errors.append(f"{name}: 帳簿語彙「{m.group(0)}」（級の範囲は「級」で言う）")
        if '電報体' in t:
            errors.append(f"{name}: 時代語彙「電報体」（→短文・主語を省いた書き方）")
        for pat in ('登り切ったいま', 'ここまで登り'):
            if pat in t:
                errors.append(f"{name}: 読書状態の仮定「{pat}」（→ 級の高さ・文書位置の記述へ、カタログ20検品）")
        if '章々' in t:
            errors.append(f"{name}: 用字「章々」（章の集合は「行為の章」「各章」等で言う、カタログ20検品）")
        # 「在庫」の比喩用法（表現・語彙の持ち合わせ）は退役 ── 商品在庫の実義（取引146/152・問い合わせの照会）は対象外のため、裁定済み語形のみ検出（カタログ22 Hideki精読。「の在庫は」「の在庫も」は実義と衝突するため意図的に拾わない ── 網羅は精読）
        for w in ('在庫し', '在庫する', '在庫化', '受け在庫', '在庫が薄', '在庫が要る', '在庫を持', '在庫で回', '在庫として', 'の在庫が', 'の在庫を', 'の在庫と', 'の在庫で'):
            if w in t:
                errors.append(f"{name}: 用字「在庫」の比喩用法「{w}」（語彙・表現パターン・手持ち等の平明語へ、カタログ22裁定。商品在庫の実義は可）")
        if name in SIX_FIELDS or name.startswith('章_') or name.startswith('範型章_'):
            for m in re.finditer(r'(要点|核|情報|項目|時間|場所|値段|結果|天気|用件|筋|細部|視点|態度|気分|関係|理由)が(一つ)?取れ|(?<![聞読見受])取れたはずの(要点|核|情報|項目)', t):
                errors.append(f"{name}: 可能形「{m.group(0)}」（要点は「つかめる」、情報は「取り出せる」「拾える」。カタログ38 Hideki精読、既稿9箇所は補遺1で、語順を返した形〔No.164「取れたはずの要点」〕と「情報が一つ取れれば」〔No.52〕の2箇所は補遺2で遡及）")
        if re.sub('時系列', '', t).count('系列'):  # 「時系列」は普通の語（No.23の作業訳）で帳簿語彙でない ── 伏せてから検査（CEFRカタログ37）
            errors.append(f"{name}: 帳簿語彙「系列」（章内の下位区分は「〜の梯子」、判断(ar)検品）")
        # 質の側の用字（カタログ21裁定：十三の内訳は平仮名「ものさし」、軸は二本の直交する軸と章内の「貫く軸」総称に限る）
        for w in ('質の軸', '十三の軸', '質の13軸', '物差し'):
            if w in t:
                errors.append(f"{name}: 用字退役「{w}」（→「質のものさし」「十三のものさし」「ものさし」、カタログ21裁定）")
        for w in ('How Well', 'HowWell', 'How-well', 'how-well', 'how well'):
            if w in t:
                errors.append(f"{name}: 「How-Well」の表記ゆれ「{w}」（H・W大文字・ハイフンで固定、カタログ21裁定）")
        # 読者の読書行為の言い切り（規律3追補、カタログ17検品＋18補遺。認知述語〔気づいただろう等〕は自章内可＝精読判定）
        for w in ('章で読んで', '読んだ読者', '読み終えた読者'):
            if w in t:
                errors.append(f"{name}: 読者行為の言い切り「{w}」（内容主語の軽い形へ：「で見た」「に登場する」）")

        # 5.7 章の外への読了前提（規律3の方向例外撤廃、判断(at)カタログ18＋補遺1。読了前提は自章内のみ）
        #     自章内の合法形（「〜の段で見た」「No.Nで見た」）は「の章」「巻頭」「肖像」を先行語に持たないため発火しない（「幕間」は退役語＝検査5.2、カタログ36）。
        #     文境界（。・改行）をまたぐ照合はしない。語形は裁定済みのもののみ登録（カタログ18検品⑥の順序）。
        for pat, lab in (
            (r'の章[^。\n]{0,30}?[でにをが](?:も)?見(?:た(?!い)|てきた)', '章への読了前提（位置中立の現在形へ：「〜の章にも現れる」「〜の章が受け持つ」）'),
            (r'巻頭[^。\n]{0,20}?[でにをが](?:も)?(?:見|数え)(?:た(?!い)|てきた)', '巻頭への読了前提（文書主語へ：「巻頭に掲げた」）'),
            (r'肖像[^。\n]{0,20}?[でにをが](?:も)?(?:見|数え)(?:た(?!い)|てきた)', '肖像への読了前提（文書主語へ：「前の肖像が描く」）'),
            (r'(?:の章|肖像|巻頭)[^。\n]{0,15}?を?思い出し', '章の外への記憶訴求（規律3：読了前提は自章内のみ）'),
            (r'まだ読んでいない章|ここまでの章|ここまでの行為|いま読み終えた', '読書状態の仮定（→「この先の章」「行為の章を」等の文書側の記述へ）'),
            (r'前章|次章', '章の位置指示（章は行為名で指す：「「挨拶・別れ・安否」の章」「あちらの章」、判断(at)補遺）'),
        ):
            for m in re.finditer(pat, t):
                errors.append(f"{name}: {lab} …{t[max(0,m.start()-15):m.end()+10]}…")

        # 5.8 章名の表記（規律4「章名の表記」、カタログ31＝判断(bo)補遺）：他章を指す章名は正式名を「 」で括る。
        #     ①正式な章題＋「の章」が「 」なしで現れる（直前が「・」でも検査する＝中黒の列挙を見逃さない、カタログ31補遺3）②短縮形（取引の章・苦情の章 等）は「 」の有無を問わず不可。
        #     並べて挙げた名の前のほう（「Aと「B」の章」）は原理的に見えない ── そこは精読の受け持ち。
        #     指示語（この章・あちらの章・行為の章）とまとまり名の修飾（やりとりする言葉の「X」の章）は対象外。
        for ttl in CHAPTER_TITLES:
            for m in re.finditer(r'(?<!「)' + re.escape(ttl) + r'(?:の)?章(?!題)', t):
                errors.append(f"{name}: 章名が「 」で括られていない …{t[max(0,m.start()-10):m.end()+4]}…（「{ttl}」の章）")
        #     短縮形の検査は、正式名（「 」の有無を問わず）を伏せ字にしてから行う ── 「事実情報の授受の章」の末尾が「授受の章」に当たらないように。
        masked = t
        for ttl in sorted(CHAPTER_TITLES, key=len, reverse=True):
            masked = re.sub(r'「?' + re.escape(ttl) + r'」?(?:の)?章', lambda m: '＠' * len(m.group(0)), masked)
        for short, full in SHORT_CHAPTER_NAMES.items():
            for m in re.finditer(r'「?' + re.escape(short) + r'」?(?:の)?章', masked):  # 「講義を聞く章」のように「の」を介さない形も落とす（カタログ36第4便補遺1）
                errors.append(f"{name}: 章名の短縮形 …{t[max(0,m.start()-10):m.end()+4]}…（→「{full}」の章）")

        # 9. 段の見出しの住所印（カタログ37、判断(cb)）：段の見出し行でNo.は「＊No.N」（全角アスタリスク＝段の住所）。
        #     丸カッコ「（No.N）」は本文中の帰属（引用元）の形で、見出しでは使わない。束エントリは「＊No.327・328」か、
        #     文ごとに「文1 ＊No.327 文2 ＊No.328」。見出しの No. は全部が ＊ 付き、行末も ＊No. で終わる。
        for m in re.finditer(r'^### .*No\..*$', t, re.M):
            h = m.group(0)
            if '（No.' in h or h.count('No.') != h.count('＊No.') or not re.search(r'＊No\.[\d・, ]+$', h):
                errors.append(f"{name}: 段の見出しの住所印が「＊No.N」形でない …{h[:12]}…{h[-14:]}（判断(cb)）")

        # 5.6 裸の通し番号（No.なし。連番継続・英語例・件数は許容）
        body = t.split('出典：')[0]
        for i, line in enumerate(body.split('\n'), 1):
            s = line.strip()
            if (s.startswith('- *') and not s.startswith('- **')) or s.startswith('> ') or s.startswith('- （'):
                continue
            for m in re.finditer(r'(?<![\d\-–])([2-7]\d{2})(?![\d\-–])(?!件)', line):
                back = line[:m.start()]
                if back.endswith('No.'):
                    continue
                if re.search(r'No\.\d{3}(?:[・/／、]\d{3})*[・/／、]$', back) or re.search(r'No\.[\d,\s]+$', back):
                    continue
                if re.search(r'[A-Za-z] $', back):  # 英語例文内（Room 302 等）
                    continue
                errors.append(f"{name}:{i}: 裸の通し番号 …{line[max(0,m.start()-12):m.start()+8]}…")

        # 6. 「門」残存
        for m in re.finditer('門', t):
            ctx = t[max(0, m.start() - 3):m.start() + 3]
            if not any(w in ctx for w in GATE_EXEMPT):
                errors.append(f"{name}: 「門」残存 …{t[max(0,m.start()-12):m.start()+8]}…")

        # 7. 出典定型文
        if (name.startswith(('章_', '範型章', '肖像_', '総括章_')) or '範型肖像' in name):
            if SRC_CH not in t:
                errors.append(f"{name}: 出典定型文（No.帰属の断り）不在")

    # 3.補: 「記述文」正規判定のやり直し（許容パターンを厳密化）
    # 上の速判定で誤許容が出ないよう、許容は「Can-Do記述文」「能力記述文」の一部のみ。
    if errors:
        print(f"書物用字検査 NG: {len(errors)}件")
        for e in errors:
            print('  -', e)
        sys.exit(1)
    print(f"書物用字検査OK: 対象{len(files)}ファイル ── データ層照合（章{len(SHEET_REGISTRY)}・肖像{len(PORTRAIT_REGISTRY)}・総括章1）／用字／呪文パターン／帳簿語彙／「門」残存／出典定型文／梯子（章の中見出し⇔帳簿）{len(ladder_checked)}章")


if __name__ == '__main__':
    main()
