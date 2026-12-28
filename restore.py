"""新スレッドでの復元ヘルパー。ローカルのdata/ から、または raw URL から主要データを読む。
使い方: from restore import load_all; D = load_all()  （ローカル実行）
raw URL版が要るときは BASE を使って個別に web_fetch する。"""
import json, os, re
BASE = "https://raw.githubusercontent.com/takahashihideki-git/CEFRCatalog/main"
def load_all(root="."):
    d = os.path.join(root, "data")
    def L(f): return json.load(open(os.path.join(d, f), encoding="utf-8"))
    return {
        "descriptors": L("descriptors_en_1224.json"),      # No(str)->{scheme,mode,activity,scale,level,en}
        "translations": L("working_translations_1224.json"),# No(str)->和訳
        "inventory":  L("inventory_183to22.json"),          # No(str)->行為名
        "phases":     L("act_phases.json"),                 # 一行為二相の正準記録（第2周-1）
        "cross_axes": L("cross_axes.json"),                 # 横断軸＋行為分類（下位系・梯子型、第2周-4）
        "templates":  L("ladder_templates.json"),           # 梯子型別テンプレート（様式総括、第3周-4・判断(u)）
        "act_type":   L("act_to_satype.json"),              # 行為名->4類型
        "verdicts":   L("sieve_verdicts_266.json"),         # No(str)->{verdict,reason,note}
        "partition":  L("block_partition_1224.json"),        # No(str)->{block, sub?} 四本柱＋横串の区分
        "prototypes": json.load(open(os.path.join(root,"prototypes","prototypes_4types.json"),encoding="utf-8")),
        "verifications": {f: json.load(open(os.path.join(root,"prototypes",f),encoding="utf-8"))
                          for f in ("verification_expressive.json","verification_assertive.json",
                                    "verification_directive.json","verification_phatic.json")},
    }
if __name__ == "__main__":
    D = load_all()
    assert len(D["descriptors"])==1224
    assert len(D["translations"])==1224
    assert set(D["descriptors"])==set(D["translations"]), "No不一致"
    assert sum(1 for v in D["verdicts"].values() if v["verdict"]=="ADOPT")==183
    assert len(D["verdicts"])==266
    assert len(set(D["inventory"].values()))==22
    assert len(D["prototypes"])==4
    from collections import Counter
    assert dict(Counter(p["block"] for p in D["partition"].values())) == {
        "やり取り":306,"仲介":251,"受容":197,"how well":182,"産出・談話構築":132,"方略":104,"複言語":52}, "区分分割の不一致"
    # 全範型照合（引き継ぎ書§7・範型検証パッチ）
    KNOWN_ISSUES = set()        # §7(b)は第2周-1（授受↔Q&A統合）で解決済み。新規の借用が出たらここへ
    PROTO_ACT = {"苦情クレーム":"苦情・クレーム","挨拶別れ安否":"挨拶・別れ・安否",
                 "事実質問応答":"事実情報の授受","意見表明":"意見・見解の表明"}
    VERIF_ACT = {"感謝詫び祝意":"感謝・詫び・祝意","感情の表出":"感情の表出",
                 "事実情報の授受":"事実情報の授受","依頼・要求":"依頼・要求","会話の開始・維持":"会話の開始・維持"}
    def check_rows(rows, act, jp_is_tr, exempt=False):
        for r in rows:
            no = str(r["no"])
            if exempt and r["no"] in KNOWN_ISSUES:
                print(f"  警告: No.{no} は既知の借用問題（§7(b)・第2周で解決予定）── 照合を免除")
                continue
            assert r["en"] == D["descriptors"][no]["en"], f"原文不一致 No.{no}"
            assert r["level"] == D["descriptors"][no]["level"], f"レベル不一致 No.{no}"
            assert D["inventory"].get(no) == act, f"行為所属不一致 No.{no}"
            if jp_is_tr:
                assert r["jp"] == D["translations"][no], f"訳不一致 No.{no}"
    for name, proto in D["prototypes"].items():
        check_rows(proto["rows"], PROTO_ACT[name], jp_is_tr=False, exempt=True)   # 4範型のjpは手書きグロス（訳と別物）。642/643の借用免除は4範型内に限る（検証範型の642は授受の正当な行）
    n_verif_acts = 0
    for vf, V in D["verifications"].items():
        for name, proto in V.items():
            check_rows(proto["rows"], VERIF_ACT[name], jp_is_tr=True)  # 検証範型①〜⑤は作成時にjp==訳をassert済み
            n_verif_acts += 1
    assert n_verif_acts == 5, "検証範型の行為数不一致"
    # 帳簿の行の列名（判断(dq)、カタログ59第4便で scene・howwell を改名、第1部は howwell を落とした）──
    # 部 → (部の名, 二番目の欄, 三番目の欄)。全数シート43枚の全行で、列の集合と並びが部の定めと一致すること
    # （旧名が戻る・第1部に列が戻る・部をまたいで名が混ざるのを落とす）。部ごとの欄の検査より先に見る
    import glob as _glob0
    _ROW_FIELDS = {"p1": ("第1部", "場面"), "p2": ("第2部", "場面", "組み立て"),
                   "p3": ("第3部", "出会うもの", "分かること"), "p4": ("第4部", "受けるもの", "渡すもの")}
    _part_of = lambda _fn: next((_p for _p in ("p2", "p3", "p4") if os.path.basename(_fn).startswith(f"catalog_{_p}_")), "p1")
    _col_rows = {}
    for _fn in sorted(_glob0.glob(os.path.join("prototypes", "catalog_*.json"))):
        _part = _part_of(_fn)
        _cols = ["mode", "level", "no", "en", "jp", "exponents"] + list(_ROW_FIELDS[_part][1:]) + ["l1", "delta"]
        for _act0, _body0 in json.load(open(_fn, encoding="utf-8")).items():
            for _r in _body0["rows"]:
                assert list(_r) == _cols, f"帳簿の列: 部の列名と不一致 {_act0} No.{_r['no']} {list(_r)}／定め{_cols}"
                _col_rows[_part] = _col_rows.get(_part, 0) + 1
    assert sum(_col_rows.values()) == 544, f"帳簿の列: 照合した行が544でない {_col_rows}"
    # 器の記述（ladder_templates.json 第一層「行の列」、カタログ59第4便補遺1）は、この定めの写し ── ずれたら落とす
    _lt_cols = json.load(open(os.path.join("data", "ladder_templates.json"), encoding="utf-8"))["第一層（共通器・柱横断）"]["行の列"]
    for _p, _pillar in (("p1", "第1柱"), ("p2", "第2柱"), ("p3", "第3柱"), ("p4", "第4柱")):
        assert _lt_cols[_pillar] == ["mode", "level", "no", "en", "jp", "exponents"] + list(_ROW_FIELDS[_p][1:]) + ["l1", "delta"], f"帳簿の列: ladder_templates の行の列が restore.py の定めと不一致 {_pillar}"
    assert all(_c in _lt_cols[_pl] for _pl in ("第1柱", "第2柱", "第3柱", "第4柱") for _c in _lt_cols["共通"]), "帳簿の列: ladder_templates の共通の列が各柱の列に含まれない"
    col_msg = (" / 帳簿の列名" + "・".join(f"{_ROW_FIELDS[_p][0]}{_col_rows.get(_p, 0)}行＝{'・'.join(_ROW_FIELDS[_p][1:])}" for _p in ("p1", "p2", "p3", "p4"))
               + "（部の定めと列の集合・並びが一致、旧名 scene・howwell なし、ladder_templates の行の列と一致〔判断(dq)〕）")
    # 第3周の全数シート（catalog_*.json）── 登録表で照合（第3周-1: 意見／第3周-2: 苦情）
    CATALOGS = {
        "catalog_opinion.json":       ("意見・見解の表明", 31, "意見31"),
        "catalog_complaint.json":     ("苦情・クレーム",    9, "苦情9"),
        "catalog_greeting.json":      ("挨拶・別れ・安否",  9, "挨拶9"),
        "catalog_thanksapology.json": ("感謝・詫び・祝意",  6, "感謝詫び6"),
        "catalog_request.json":       ("依頼・要求",        6, "依頼6"),
        "catalog_infoexchange.json":  ("事実情報の授受",   31, "授受31"),
        "catalog_conversation.json":  ("会話の開始・維持",  5, "会話維持5"),
        "catalog_emotion.json":       ("感情の表出",        8, "感情8"),
        "catalog_clarification.json": ("明確化・繰り返しの要求", 17, "明確化17"),
        "catalog_transaction.json":   ("取引（購入・注文）", 12, "取引12"),
        "catalog_problemexplain.json":("問題・事情の説明",    8, "問題説明8"),
        "catalog_proposal.json":      ("提案・誘い・計画の相談", 8, "提案8"),
        "catalog_interview.json":     ("面接での質問と応答",  6, "面接6"),
        "catalog_message.json":       ("伝言の授受",          7, "伝言7"),
        "catalog_selfinfo.json":      ("自己に関する情報提供", 5, "自己情報5"),
        "catalog_enquiry.json":       ("問い合わせ",          3, "問い合わせ3"),
        "catalog_directions.json":    ("道案内の依頼と提供",  3, "道案内3"),
        "catalog_advice.json":        ("助言",                3, "助言3"),
        "catalog_agreement.json":     ("同意・不同意",        3, "同意不同意3"),
        "catalog_experience.json":    ("経験・出来事の叙述",  1, "経験叙述1"),
        "catalog_application.json":   ("応募・出願",          1, "応募1"),
        "catalog_instructionresponse.json": ("指示への応答",  1, "指示応答1"),
    }
    cat_done = []
    cat_type = {}   # 行為 → 帳簿の type（管理課題・外部化先の持ち主。cross_axes には置かない＝カタログ56）
    for fn, (act, n_rows, tag) in CATALOGS.items():
        cat_path = os.path.join("prototypes", fn)
        if not os.path.exists(cat_path):
            continue
        C = json.load(open(cat_path, encoding="utf-8"))[act]
        cat_type[act] = C["type"]
        seen = set()
        for r in C["rows"]:
            no = str(r["no"])
            assert r["en"] == D["descriptors"][no]["en"], f"catalog原文不一致 No.{no}"
            assert r["level"] == D["descriptors"][no]["level"], f"catalogレベル不一致 No.{no}"
            assert r["jp"] == D["translations"][no], f"catalog訳不一致 No.{no}"
            assert D["inventory"].get(no) == act, f"catalog行為所属不一致 No.{no}"
            seen.add(no)
        assert len(C["rows"]) == n_rows and len(seen) == n_rows, f"catalog件数不一致 {fn}"
        assert seen == {n for n, a in D["inventory"].items() if a == act}, f"catalog全数性不一致 {fn}"
        assert len(C["discussion"]) == 5, f"catalog DISCUSSION段落数不一致 {fn}"
        cat_done.append(tag)
    cat_msg = (" / 全数シート" + "・".join(cat_done) + "照合") if cat_done else ""
    PHASE_SIZES = {"事実情報の授受": 31, "明確化・繰り返しの要求": 17, "意見・見解の表明": 31}
    for act, expected in PHASE_SIZES.items():
        parts = [set(v) for v in D["phases"][act].values() if isinstance(v, list)]
        union = set().union(*parts)
        members = {int(n) for n, a in D["inventory"].items() if a == act}
        assert sum(len(p) for p in parts) == len(union) == expected and union == members, f"二相分割の不一致 {act}"
    cx = D["cross_axes"]["行為分類"]
    assert set(cx.keys()) == set(D["inventory"].values()), "行為分類とインベントリの不一致"
    for act, c in cx.items():
        assert c["出自類型"] == D["act_type"][act], f"出自類型の不一致 {act}"
        assert c["梯子型"] in {"管理梯子型","定型履行型","外部化型","二相接続型"}, f"梯子型の不正値 {act}"
    assert sum(1 for c in cx.values() if c["判定状態"]=="検証済") == 22, "検証済件数の不一致"
    assert {a for a,c in cx.items() if c["梯子型"]=="二相接続型"} == set(D["phases"].keys()), "二相接続型とact_phasesの不一致"
    assert len({c["下位系"] for c in cx.values()}) == 12, "下位系数の不一致"
    # 梯子型別テンプレート（第3周-4・判断(u)）── cross_axes・帳簿との整合
    lt = D["templates"]
    lt_p1 = lt["第三層（型別差分）"]["第1柱（発語内行為）"]
    assert set(lt_p1.keys()) == set(D["cross_axes"]["横断軸"]["縦横分業"]["梯子型の値"]), "テンプレートと梯子型の値の不一致"
    for t, body in lt_p1.items():
        expected_acts = {a for a, c in cx.items() if c["梯子型"] == t}
        assert set(body["適用行為"]) == expected_acts, f"テンプレート適用行為の不一致 {t}"
    for axis in lt["運用注記"]["横断軸参照"]:
        assert axis in D["cross_axes"]["横断軸"], f"テンプレートが参照する横断軸が不在 {axis}"
    ext_acts = set(lt_p1["外部化型"]["適用行為"])
    # 管理課題・外部化先の中身は帳簿の type が持つ（Hideki 裁定、カタログ56）── cross_axes に同じ文言を置くと、
    # 帳簿を直したときに追随が漏れる（第3周-5第三陣で6枚ずれ、5か月見つからなかった）。ここでは
    # ①cross_axes に二次コピーが戻っていないこと ②帳簿の type に項目があること を見る
    assert not [a for a, c in cx.items() if "管理課題" in c or "外部化先" in c], "cross_axes: 管理課題・外部化先は帳簿の type が持つ（二次コピーを置かない）"
    assert all("外部化" in cat_type.get(a, "") for a in ext_acts), f"外部化型の帳簿の type に外部化の記述がない {[a for a in ext_acts if '外部化' not in cat_type.get(a, '')]}"
    mgmt_acts = set(lt_p1["管理梯子型"]["適用行為"])
    assert all("管理課題" in cat_type.get(a, "") for a in mgmt_acts), f"管理梯子型の帳簿の type に管理課題の記述がない {[a for a in mgmt_acts if '管理課題' not in cat_type.get(a, '')]}"
    assert set(D["cross_axes"]["横断軸"]["書面フォーマル一段"]["再現"].keys()) == {"632", "633", "628"}, "書面フォーマル一段の再現記録の不一致"
    # 第2柱インベントリ（判断(ah)、CEFRカタログ12）── 132件の完全分割（範型115＋留置17）を正とする
    P2INV = json.load(open(os.path.join("data", "p2_inventory_132to7.json"), encoding="utf-8"))
    p2_block = {n for n, v in D["partition"].items() if v["block"] == "産出・談話構築"}
    inv_h, inv_r = P2INV["範型"], P2INV["留置"]
    assert len(inv_h) == 115 and len(inv_r) == 17, "p2インベントリ件数不一致"
    assert set(inv_h.keys()) | set(inv_r.keys()) == p2_block and not set(inv_h) & set(inv_r), "p2インベントリが区分分割132件の完全分割でない"
    for n, sc in inv_h.items():
        assert D["descriptors"][n]["scale"] == sc, f"p2インベントリ範型のスケール不整合 No.{n}"
    ov_counts = {}
    for n, row in inv_r.items():
        assert D["descriptors"][n]["scale"] == row["scale"], f"p2インベントリ留置のスケール不整合 No.{n}"
        assert D["descriptors"][n]["level"] == row["level"], f"p2インベントリ留置のレベル不整合 No.{n}"
        assert row["note"], f"p2インベントリ留置に行別noteの欠落 No.{n}"
        ov_counts[row["scale"]] = ov_counts.get(row["scale"], 0) + 1
    assert ov_counts == {"Overall oral production": 8, "Overall written production": 9}, "p2留置のスケール構成不一致"
    # 第2柱シート（一号=CEFRカタログ7、二号=CEFRカタログ8、三号四号=CEFRカタログ9・論証族、五号=CEFRカタログ10・教示族）── 全数性は帳簿（p2_inventory）で照合
    P2_SHEETS = [
        ("Sustained monologue: describing experience", "catalog_p2_describing_experience.json", "口頭", 28),
        ("Creative writing", "catalog_p2_creative_writing.json", "書面", 24),
        ("Sustained monologue: putting a case (e.g. in a debate)", "catalog_p2_putting_a_case.json", "口頭", 13),
        ("Reports and essays", "catalog_p2_reports_essays.json", "書面", 18),
        ("Sustained monologue: giving information", "catalog_p2_giving_information.json", "口頭", 10),
        ("Addressing audiences", "catalog_p2_addressing_audiences.json", "口頭", 18),
        ("Public announcements", "catalog_p2_public_announcements.json", "口頭", 4),
    ]
    p2_rows_by_scale = {}
    for p2_scale, p2_fn, p2_mode, p2_n in P2_SHEETS:
        P2 = list(json.load(open(os.path.join("prototypes", p2_fn), encoding="utf-8")).values())[0]
        p2_seen = set()
        for r in P2["rows"]:
            no = str(r["no"])
            assert r["en"] == D["descriptors"][no]["en"], f"p2原文不一致 No.{no}"
            assert r["level"] == D["descriptors"][no]["level"], f"p2レベル不一致 No.{no}"
            assert r["jp"] == D["translations"][no], f"p2訳不一致 No.{no}"
            assert r["mode"] == p2_mode, f"p2 modeが{p2_mode}でない No.{no}"
            assert D["descriptors"][no]["scale"] == p2_scale, f"p2スケール所属不一致 No.{no}"
            p2_seen.add(no)
        p2_members = {n for n, sc in inv_h.items() if sc == p2_scale}
        assert p2_seen == p2_members and len(P2["rows"]) == p2_n, f"p2全数性不一致（帳簿照合） {p2_scale}"
        assert len(P2["discussion"]) == 5, f"p2 DISCUSSION段落数不一致 {p2_scale}"
        p2_rows_by_scale[p2_scale] = p2_seen
    p2_mode_by_scale = {sc: md for sc, _fn, md, _n in P2_SHEETS}
    # 第3柱インベントリ（判断(bq)、CEFRカタログ32）── 受容197＋対話者の理解12＝209件の完全分割（範型183＋肖像26）を正とする。区分分割は不変
    P3INV = json.load(open(os.path.join("data", "p3_inventory_209to11.json"), encoding="utf-8"))
    p3_block = {n for n, v in D["partition"].items() if v["block"] == "受容"}
    p3_il = {n for n, d in D["descriptors"].items() if d["scale"] == "Understanding an interlocutor"}
    assert len(p3_il) == 12 and all(D["partition"][n]["block"] == "やり取り" and n not in D["verdicts"] for n in p3_il), "対話者の理解12件がやり取りの篩対象外でない"
    p3_h, p3_s = P3INV["範型"], P3INV["肖像"]
    assert len(p3_h) == 183 and len(p3_s) == 26, "p3インベントリ件数不一致"
    assert set(p3_h) | set(p3_s) == p3_block | p3_il and not set(p3_h) & set(p3_s), "p3インベントリが209件（受容197＋対話者12）の完全分割でない"
    assert P3INV["完全分割"] == {"範型": 183, "肖像": 26, "計": 209, "内訳": {"受容": 197, "対話者の理解（やり取り留置）": 12}}, "p3完全分割の記録不一致"
    for n, sc in p3_h.items():
        assert D["descriptors"][n]["scale"] == sc, f"p3インベントリ範型のスケール不整合 No.{n}"
    assert set(p3_h.values()) == set(P3INV["章〔仮〕"]), "p3章〔仮〕がスケール集合と不一致"
    for sc, rec in P3INV["章〔仮〕"].items():
        assert rec["件数"] == sum(1 for v in p3_h.values() if v == sc), f"p3章〔仮〕の件数不一致 {sc}"
    p3_sc_counts = {}
    for n, row in p3_s.items():
        assert D["descriptors"][n]["scale"] == row["scale"], f"p3肖像のスケール不整合 No.{n}"
        assert D["descriptors"][n]["level"] == row["level"], f"p3肖像のレベル不整合 No.{n}"
        assert row["note"], f"p3肖像に行別noteの欠落 No.{n}"
        p3_sc_counts[row["scale"]] = p3_sc_counts.get(row["scale"], 0) + 1
    assert p3_sc_counts == {"Overall oral comprehension": 16, "Overall reading comprehension": 10}, "p3肖像のスケール構成不一致"
    p3_x = P3INV["相互参照"]["行"]
    p3_r3 = {n for n, v in D["verdicts"].items() if v["verdict"] == "DROP" and v["reason"] == "R3"}
    assert set(p3_x) == p3_r3 and P3INV["相互参照"]["件数"] == len(p3_r3) == 29, "p3相互参照がR3 DROP 29件と不一致"
    # 相互参照は帳簿の「判定の手順」どおりに再計算して照合する（写し欄・閾値・最近傍・同級をすべて機械で確かめる）
    import re as _re, difflib as _difflib
    _proc = P3INV["相互参照"]["判定の手順"]
    _norm_re = _re.compile(_proc["正規化"])
    _norm = lambda t: _norm_re.sub(" ", t.lower()).strip()
    _th_same, _th_near = _proc["閾値"]["同文"], _proc["閾値"]["近接"]
    assert _th_same > _th_near, "p3相互参照: 閾値の大小が逆"
    _pool = sorted(set(p3_h) | set(p3_s), key=int)
    for n, row in p3_x.items():
        assert D["descriptors"][n]["scale"] == row["scale"] and D["descriptors"][n]["level"] == row["level"], f"p3相互参照の所属不整合 No.{n}"
        _src = _norm(D["descriptors"][n]["en"])
        _sims = {r: _difflib.SequenceMatcher(None, _src, _norm(D["descriptors"][r]["en"])).ratio() for r in _pool}
        _best = max(_pool, key=lambda r: _sims[r])  # 同値はNo昇順で先の行
        assert str(row["to"]) == _best, f"p3相互参照のtoが最近傍でない No.{n}（帳簿{row['to']}／再計算{_best}）"
        assert row["similarity"] == round(_sims[_best], 2), f"p3相互参照の類似度が再計算と不一致 No.{n}"
        _kind = "同文" if row["similarity"] >= _th_same else ("近接" if row["similarity"] >= _th_near else "近い行なし")
        assert row["kind"] == _kind, f"p3相互参照のkindが閾値と不整合 No.{n}（帳簿{row['kind']}／判定{_kind}）"
        assert row["to_scale"] == D["descriptors"][_best]["scale"] and row["to_level"] == D["descriptors"][_best]["level"], f"p3相互参照のto_scale/to_levelが原典と不一致 No.{n}"
        assert row["同級"] == (row["level"] == row["to_level"]), f"p3相互参照の同級欄が不整合 No.{n}"
    # 第3柱シート（一号=CEFRカタログ32）── 全数性は帳簿（p3_inventory）で照合
    P3_SHEETS = [
        ("Understanding as a member of a live audience", "catalog_p3_audience.json", "聞く", 18),
        ("Reading for information and argument", "catalog_p3_reading.json", "読む", 26),
        ("Understanding announcements and instructions", "catalog_p3_announcements.json", "聞く", 16),  # 量産第一号（CEFRカタログ36、判断(by)）
        ("Understanding conversation between other people", "catalog_p3_conversation.json", "聞く", 14),  # 量産第二号（CEFRカタログ37、判断(ca)）
        ("Understanding audio (or signed) media and recordings", "catalog_p3_media.json", "聞く", 13),  # 量産第三号（CEFRカタログ38、判断(cc)）
        ("Understanding an interlocutor", "catalog_p3_interlocutor.json", "聞く", 12),  # 量産第四号（CEFRカタログ39、判断(ce)）── 区分は「やり取り」（対話者の理解＝篩対象外、判断(bq)）
        ("Watching TV, film and video", "catalog_p3_tv.json", "見る", 14),  # 量産第五号（CEFRカタログ41、判断(ch)）── 第3部で mode「見る」はこのスケールだけ（視聴覚理解）
        ("Reading for orientation", "catalog_p3_orientation.json", "読む", 20),  # 量産第六号（CEFRカタログ42、判断(cj)）── 読む側の二枚目。C級なし＝上端B2+、深さは形・命題・要点のみ
        ("Reading correspondence", "catalog_p3_correspondence.json", "読む", 18),  # 量産第七号（CEFRカタログ43、判断(cl)）── 読む側の三枚目。Pre-A1〜C2、深さは全体が過半（11／18）、筋なし
        ("Reading as a leisure activity", "catalog_p3_leisure.json", "読む", 18),  # 量産第八号（CEFRカタログ44、判断(cn)）── 読む側の四枚目。A1〜C2（Pre-A1なし＝読む側で本シートだけ）、深さは筋4・要点3・全体8・含意3〔C1・C2の全段＝味わう〕、知っている言葉・一つの項目・立場なし
        ("Reading instructions", "catalog_p3_instructions.json", "読む", 14),  # 量産第九号（CEFRカタログ45、判断(cp)）── 読む側の五枚目＝最後。Pre-A1〜C1（C2なし）、深さは命題5・筋5・全体4＝三つの線（命令・手順・説明書）と一致、形・要点・含意・立場なし（読む側で要点の段を持たないのは本シートだけ）
    ]
    p3_rows_by_scale, p3_mode_by_scale, p3_layer_of = {}, {}, {}  # 対の台帳（判断(bu)）の照合に使う
    for p3_scale, p3_fn, p3_mode, p3_n in P3_SHEETS:
        P3 = list(json.load(open(os.path.join("prototypes", p3_fn), encoding="utf-8")).values())[0]
        p3_seen = set()
        for r in P3["rows"]:
            no = str(r["no"])
            assert r["en"] == D["descriptors"][no]["en"], f"p3原文不一致 No.{no}"
            assert r["level"] == D["descriptors"][no]["level"], f"p3レベル不一致 No.{no}"
            assert r["jp"] == D["translations"][no], f"p3訳不一致 No.{no}"
            assert r["mode"] == p3_mode, f"p3 modeが{p3_mode}でない No.{no}"
            assert D["descriptors"][no]["scale"] == p3_scale, f"p3スケール所属不一致 No.{no}"
            assert D["partition"][no]["block"] == ("やり取り" if p3_scale == "Understanding an interlocutor" else "受容"), f"p3区分不一致 No.{no}"
            p3_seen.add(no)
        p3_members = {n for n, sc in p3_h.items() if sc == p3_scale}
        assert p3_seen == p3_members and len(P3["rows"]) == p3_n, f"p3全数性不一致（帳簿照合） {p3_scale}"
        assert len(P3["discussion"]) == 5, f"p3 DISCUSSION段落数不一致 {p3_scale}"
        for _axname, _ax in P3["axes"].items():
            _tag = sorted(n for v in _ax.values() for n in v)
            assert _tag == sorted(r["no"] for r in P3["rows"]), f"p3 {_axname}が完全分割でない"
        # 深さの語彙は『受容の課題』§2の七層で固定（判断(br)(bs)、CEFRカタログ34）── 条件の語彙はスケールごと
        P3_SEVEN = ["形", "命題", "筋", "要点", "全体", "含意", "立場"]
        assert list(P3["axes"]["深さ"].keys()) == P3_SEVEN, f"p3 深さの語彙が七層でない {p3_scale}"
        # 条件の区分は級順（判断(bp)。各区分の最低級が前の区分の最低級以上。CEFRカタログ37補遺1で常設化）
        _lv_order = ["Pre-A1", "A1", "A2", "A2+", "B1", "B1+", "B2", "B2+", "C1", "C2"]
        _prev_min = -1
        for _c, _nos in P3["axes"]["条件"].items():
            assert _nos, f"p3 条件の区分が空 {p3_scale}: {_c}"  # 空区分は min() の ValueError でなく名指しで落とす（カタログ38補遺1）
            _mn = min(_lv_order.index(D["descriptors"][str(_n)]["level"]) for _n in _nos)
            assert _mn >= _prev_min, f"p3 条件の区分が級順でない {p3_scale}: {_c}"
            _prev_min = _mn
        # 梯子＝章の中見出しの単位（判断(db)）── 持つシートだけが対象。完全分割は上の軸の共通ゲートが見る。
        # 各梯子は空でなく、中は級順（章の段の並びがこの列。名と段の列が中見出しと一致することは book_style_check.py が見る）
        if "梯子" in P3["axes"]:
            for _ld, _nos in P3["axes"]["梯子"].items():
                assert _nos, f"p3 梯子が空 {p3_scale}: {_ld}"
                _lv = [_lv_order.index(D["descriptors"][str(_n)]["level"]) for _n in _nos]
                assert _lv == sorted(_lv), f"p3 梯子の中が級順でない {p3_scale}: {_ld}"
        if p3_scale == "Reading for orientation":  # 量産第六号（判断(cj)）：探し読みはC級の段を持たず（上端B2+）、深さは形・命題・要点だけで閉じる（筋・全体・含意・立場は空）
            assert not {D["descriptors"][str(r["no"])]["level"] for r in P3["rows"]} & {"C1", "C2"}, "p3 探して読むにC級の段がある"
            assert all(not P3["axes"]["深さ"][_l] for _l in ("筋", "全体", "含意", "立場")), "p3 探して読むの深さが形・命題・要点の外に出ている"
            assert set(P3["axes"]["深さ"]["形"]) == {145, 141} and set(P3["axes"]["深さ"]["要点"]) == {137, 135, 133, 134, 131, 129}, "p3 探して読むの知っている言葉・要点の段が帳簿と不一致（判断(da)：131は要点＝見きわめる梯子の三段が揃う）"
            # 梯子の所属（判断(db)）── 名と並びは章の中見出し、所属は集合で照合（等数・級順を保つ交換を落とす）
            assert list(P3["axes"]["梯子"].keys()) == ["標識と掲示の梯子", "探し出す梯子", "主な点をつかむ梯子", "見きわめる梯子", "いくつもの情報源にあたる梯子"], "p3 探して読むの梯子の名と並びが章の中見出しと不一致"
            assert set(P3["axes"]["梯子"]["標識と掲示の梯子"]) == {145, 141, 140} and set(P3["axes"]["梯子"]["探し出す梯子"]) == {146, 142, 143, 144, 138, 139, 136, 132, 130, 128}, "p3 探して読むの標識と掲示・探し出すの段が帳簿と不一致"
            assert set(P3["axes"]["梯子"]["主な点をつかむ梯子"]) == {137, 135, 133} and set(P3["axes"]["梯子"]["見きわめる梯子"]) == {134, 131, 129} and P3["axes"]["梯子"]["いくつもの情報源にあたる梯子"] == [127], "p3 探して読むの主な点をつかむ・見きわめる・いくつもの情報源にあたるの段が帳簿と不一致"
        if p3_scale == "Reading correspondence":  # 量産第七号（判断(cl)）：手紙は全部読む＝全体の段が過半（11／18、第3柱11枚で本シートだけ ── 「楽しみに読む」は判断(cn)の付録A修正で8／18）、筋の段なし、要点は主題が広がる二段（113・111）だけ
            assert len(P3["axes"]["深さ"]["全体"]) == 11 and len(P3["axes"]["深さ"]["全体"]) * 2 > len(P3["rows"]), "p3 手紙を読むの全体の段が11段（過半）でない"
            assert not P3["axes"]["深さ"]["筋"], "p3 手紙を読むに筋の段がある"
            assert set(P3["axes"]["深さ"]["要点"]) == {113, 111}, "p3 手紙を読むの要点の段が113・111でない"
        if p3_scale == "Reading as a leisure activity":  # 量産第八号（判断(cn)）：Pre-A1なし（読む側で本シートだけ）、含意＝C1・C2の全段（189・190・188＝appreciate を持つ三段）、筋の四段は物語の線・要点の三段は記事と記述の線、知っている言葉・一つの項目・立場なし
            assert "Pre-A1" not in {D["descriptors"][str(r["no"])]["level"] for r in P3["rows"]}, "p3 楽しみに読むにPre-A1の段がある"
            assert set(P3["axes"]["深さ"]["含意"]) == {r["no"] for r in P3["rows"] if r["level"] in ("C1", "C2")} == {189, 190, 188}, "p3 楽しみに読むの含意の段がC1・C2の全段（189・190・188）でない"
            assert all("appreciat" in D["descriptors"][str(_n)]["en"] for _n in P3["axes"]["深さ"]["含意"]), "p3 楽しみに読むの含意の段に appreciate のない行がある"
            assert set(P3["axes"]["深さ"]["筋"]) == {205, 201, 198, 197} and set(P3["axes"]["深さ"]["要点"]) == {203, 199, 193}, "p3 楽しみに読むの筋・要点の段が帳簿と不一致"
            assert all(not P3["axes"]["深さ"][_l] for _l in ("形", "命題", "立場")), "p3 楽しみに読むの深さに知っている言葉・一つの項目・立場の段がある"
        if p3_scale == "Reading instructions":  # 量産第九号（判断(cp)）：C2なし、深さは三層（命題＝命令の線5・筋＝手順の線5・全体＝説明書の線4）、形・要点・含意・立場なし、読み返しの但し書きはB2・C1の二段（175・174）
            assert "C2" not in {D["descriptors"][str(r["no"])]["level"] for r in P3["rows"]}, "p3 指示を読むにC2の段がある"
            assert all(not P3["axes"]["深さ"][_l] for _l in ("形", "要点", "含意", "立場")), "p3 指示を読むの深さに知っている言葉・要点・含意・立場の段がある"
            assert set(P3["axes"]["深さ"]["命題"]) == {187, 182, 183, 184, 180} and set(P3["axes"]["深さ"]["筋"]) == {186, 185, 181, 178, 176} and set(P3["axes"]["深さ"]["全体"]) == {177, 179, 175, 174}, "p3 指示を読むの三つの線（一つの項目・筋・全体）が帳簿と不一致"
            assert {r["no"] for r in P3["rows"] if "reread" in r["en"]} == {175, 174}, "p3 指示を読むの読み返しの段が175・174でない"
        p3_rows_by_scale[p3_scale], p3_mode_by_scale[p3_scale] = p3_seen, p3_mode
        for _layer, _nos in P3["axes"]["深さ"].items():
            for _n in _nos:
                p3_layer_of[str(_n)] = _layer
        # 四欄（出会うもの・分かること・l1・delta ── 列名は判断(dq)）は書物の本文（判断(bs)）── 帳簿語を出さない。l1は空欄可（欄ごと省く段）
        for r in P3["rows"]:
            for _f in ("出会うもの", "分かること", "delta"):
                assert r[_f], f"p3 {_f}が空 No.{r['no']}"
            for _w in ("条件の弧", "受容", "逆境", "帳簿", "シート", "スケール", "柱", "命題"):  # 「命題」は層名＝読者語は「一つの項目」（CEFRカタログ38）
                for _f in ("出会うもの", "分かること", "l1", "delta"):
                    assert _w not in r[_f], f"p3 四欄に帳簿語「{_w}」 No.{r['no']} {_f}"
            # 「分かること」の頭の層名は読者の言葉で置く ── 形→「知っている言葉」・命題→「一つの項目」（CEFRカタログ38 Hideki精読。筋・要点・全体・含意・立場は範型章の議論1で導入済みの平語）
            assert not r["分かること"].startswith(("形 ──", "命題 ──")), f"p3 分かることの頭に裸の層名 No.{r['no']}"
            assert "変種" not in r["jp"] and "変種" not in r["出会うもの"], f"p3 読者語彙「変種」残置 No.{r['no']}"
    # 第4柱インベントリ（判断(cs)、CEFRカタログ46）── 仲介251件の完全分割（範型242＝18スケール＋肖像9＝Overall mediation）を正とする。区分分割は不変、仲介方略38件は区分「方略」で入らない
    P4INV = json.load(open(os.path.join("data", "p4_inventory_251to18.json"), encoding="utf-8"))
    p4_block = {n for n, v in D["partition"].items() if v["block"] == "仲介"}
    p4_h, p4_s = P4INV["範型"], P4INV["肖像"]
    assert len(p4_h) == 242 and len(p4_s) == 9, "p4インベントリ件数不一致"
    assert set(p4_h) | set(p4_s) == p4_block and not set(p4_h) & set(p4_s), "p4インベントリが仲介251件の完全分割でない"
    assert P4INV["完全分割"] == {"範型": 242, "肖像": 9, "計": 251, "内訳": {"仲介": 251}}, "p4完全分割の記録不一致"
    for n, sc in p4_h.items():
        assert D["descriptors"][n]["scale"] == sc, f"p4インベントリ範型のスケール不整合 No.{n}"
    assert set(p4_h.values()) == set(P4INV["章〔仮〕"]) and len(P4INV["章〔仮〕"]) == 18, "p4章〔仮〕がスケール集合（18）と不一致"
    for sc, rec in P4INV["章〔仮〕"].items():
        assert rec["件数"] == sum(1 for v in p4_h.values() if v == sc), f"p4章〔仮〕の件数不一致 {sc}"
        assert rec["mode"] in ("口頭", "書面"), f"p4章〔仮〕のmode語彙外 {sc}"
    for n, row in p4_s.items():
        assert D["descriptors"][n]["scale"] == row["scale"] == "Overall mediation", f"p4肖像のスケール不整合 No.{n}"
        assert D["descriptors"][n]["level"] == row["level"], f"p4肖像のレベル不整合 No.{n}"
        assert row["note"], f"p4肖像に行別noteの欠落 No.{n}"
    # 第4柱シート（一号＝CEFRカタログ46、判断(cs)）── 全数性は帳簿（p4_inventory）で照合。器は第3柱と同じ（条件×深さ＝七層、四欄は書物本文）、例は You (to …): の行を持つ
    P4_SHEETS = [
        ("Processing text in speech or sign", "catalog_p4_processing_speech.json", "口頭", 28),  # 第一号範型（CEFRカタログ46、判断(cs)）── 深さは命題2・筋1・要点13・全体8・立場2・含意2（形なし）、条件八区分
        ("Collaborating to construct meaning", "catalog_p4_collaborating_meaning.json", "口頭", 18),  # 第二号範型（CEFRカタログ46、判断(ct)）── 概念の仲介。軸は条件（三区分、A2+で尽きる）×役割（七区分）、深さなし
        ("Processing text in writing", "catalog_p4_processing_writing.json", "書面", 17),  # 量産第一号（CEFRカタログ48、判断(cw)）── 深さは形2・命題3・要点4・全体6・含意1・立場1（筋なし）、条件七区分。書き写す段（形）は書面だけ
    ]
    p4_rows_by_scale, p4_mode_by_scale, p4_layer_of = {}, {}, {}
    for p4_scale, p4_fn, p4_mode, p4_n in P4_SHEETS:
        P4 = list(json.load(open(os.path.join("prototypes", p4_fn), encoding="utf-8")).values())[0]
        p4_seen = set()
        for r in P4["rows"]:
            no = str(r["no"])
            assert r["en"] == D["descriptors"][no]["en"], f"p4原文不一致 No.{no}"
            assert r["level"] == D["descriptors"][no]["level"], f"p4レベル不一致 No.{no}"
            assert r["jp"] == D["translations"][no], f"p4訳不一致 No.{no}"
            assert r["mode"] == p4_mode, f"p4 modeが{p4_mode}でない No.{no}"
            assert D["descriptors"][no]["scale"] == p4_scale, f"p4スケール所属不一致 No.{no}"
            assert D["partition"][no]["block"] == "仲介", f"p4区分不一致 No.{no}"
            assert r["exponents"] and all("\nYou (to " in e for e in r["exponents"]), f"p4 例に You (to …): の行がない No.{no}"
            p4_seen.add(no)
        p4_members = {n for n, sc in p4_h.items() if sc == p4_scale}
        assert p4_seen == p4_members and len(P4["rows"]) == p4_n, f"p4全数性不一致（帳簿照合） {p4_scale}"
        assert len(P4["discussion"]) == 5, f"p4 DISCUSSION段落数不一致 {p4_scale}"
        for _axname, _ax in P4["axes"].items():
            _tag = sorted(n for v in _ax.values() for n in v)
            assert _tag == sorted(r["no"] for r in P4["rows"]), f"p4 {_axname}が完全分割でない"
        assert set(P4["axes"].keys()) in ({"条件", "深さ"}, {"条件", "役割"}), f"p4 軸の構成が条件×深さ／条件×役割でない {p4_scale}"  # テクストの仲介＝深さ（七層）、概念・コミュニケーションの仲介＝役割（判断(ct)）
        if "深さ" in P4["axes"]:
            assert list(P4["axes"]["深さ"].keys()) == ["形", "命題", "筋", "要点", "全体", "含意", "立場"], f"p4 深さの語彙が七層でない {p4_scale}"
        _lv_order4 = ["Pre-A1", "A1", "A2", "A2+", "B1", "B1+", "B2", "B2+", "C1", "C2"]
        _prev_min4 = -1
        for _axn in ("条件", "役割"):  # 条件の区分も役割の区分も級順（判断(cs)(ct)）
            if _axn not in P4["axes"]:
                continue
            _prev_min4 = -1
            for _c, _nos in P4["axes"][_axn].items():
                assert _nos, f"p4 {_axn}の区分が空 {p4_scale}: {_c}"
                _mn = min(_lv_order4.index(D["descriptors"][str(_n)]["level"]) for _n in _nos)
                assert _mn >= _prev_min4, f"p4 {_axn}の区分が級順でない {p4_scale}: {_c}"
                _prev_min4 = _mn
        if p4_scale == "Processing text in speech or sign":  # 第一号（判断(cs)）：知っている言葉の層なし、筋は820だけ、立場は818・812、含意は810・806
            assert not P4["axes"]["深さ"]["形"], "p4 テキストをまとめて伝える（口頭）に知っている言葉の段がある"
            assert set(P4["axes"]["深さ"]["筋"]) == {820} and set(P4["axes"]["深さ"]["立場"]) == {818, 812} and set(P4["axes"]["深さ"]["含意"]) == {810, 806}, "p4 テキストをまとめて伝える（口頭）の筋・立場・含意の段が帳簿と不一致"
            assert set(P4["axes"]["深さ"]["要点"]) == {832, 829, 831, 824, 825, 826, 827, 828, 821, 822, 823, 817, 819} and set(P4["axes"]["深さ"]["全体"]) == {815, 816, 813, 814, 807, 808, 809, 811} and set(P4["axes"]["深さ"]["命題"]) == {833, 830}, "p4 テキストをまとめて伝える（口頭）の命題・要点・全体の段が帳簿と不一致"  # 集合で照合（件数だけでは等数・級順を保つ交換を落とせない＝カタログ46検品）
        if p4_scale == "Processing text in writing":  # 量産第一号（判断(cw)）：書き写す段＝形{851,849}、筋なし、含意{835}、立場{841}、要点4・全体6を集合で照合
            assert set(P4["axes"]["深さ"]["形"]) == {851, 849} and not P4["axes"]["深さ"]["筋"], "p4 テキストをまとめて伝える（書面）の形・筋の段が帳簿と不一致"
            assert set(P4["axes"]["深さ"]["命題"]) == {850, 847, 846} and set(P4["axes"]["深さ"]["含意"]) == {835} and set(P4["axes"]["深さ"]["立場"]) == {841}, "p4 テキストをまとめて伝える（書面）の命題・含意・立場の段が帳簿と不一致"
            assert set(P4["axes"]["深さ"]["要点"]) == {848, 844, 842, 839} and set(P4["axes"]["深さ"]["全体"]) == {845, 843, 840, 837, 838, 836}, "p4 テキストをまとめて伝える（書面）の要点・全体の段が帳簿と不一致"
            assert list(P4["axes"]["条件"].keys()) == ["支え", "身近な主題と簡単な言葉", "率直で短い素材", "関心のある主題", "関心分野", "条件なし", "用語を確かめられれば"] and set(P4["axes"]["条件"]["用語を確かめられれば"]) == {837}, "p4 テキストをまとめて伝える（書面）の条件の列が帳簿と不一致"
        if p4_scale == "Collaborating to construct meaning":  # 第二号（判断(ct)）：条件は三区分でA2+で尽きる、役割七区分、結ぶ＝C2の938だけ
            assert list(P4["axes"]["条件"].keys()) == ["準備できれば", "簡単な言葉で", "条件なし"] and len(P4["axes"]["条件"]["条件なし"]) == 15, "p4 一緒に考えるの条件が三区分（条件なし15）でない"
            assert list(P4["axes"]["役割"].keys()) == ["出す", "示す", "確かめる", "尋ねる", "整理する", "発展させ量る", "結ぶ"] and set(P4["axes"]["役割"]["結ぶ"]) == {938}, "p4 一緒に考えるの役割の列が帳簿と不一致"
            assert set(P4["axes"]["役割"]["出す"]) == {955, 954} and set(P4["axes"]["役割"]["示す"]) == {953} and set(P4["axes"]["役割"]["整理する"]) == {948, 949, 942, 944, 939} and set(P4["axes"]["役割"]["発展させ量る"]) == {945, 947, 943, 940, 941} and set(P4["axes"]["役割"]["尋ねる"]) == {950, 946} and set(P4["axes"]["役割"]["確かめる"]) == {952, 951}, "p4 一緒に考えるの役割の所属が帳簿と不一致"  # 等数・級順を保つ交換（939⇄940など）を集合で落とす（カタログ46検品）
        p4_rows_by_scale[p4_scale], p4_mode_by_scale[p4_scale] = p4_seen, p4_mode
        for _layer, _nos in P4["axes"].get("深さ", {}).items():
            for _n in _nos:
                p4_layer_of[str(_n)] = _layer
        for r in P4["rows"]:
            for _f in ("受けるもの", "渡すもの", "delta"):  # 列名は判断(dq)
                assert r[_f], f"p4 {_f}が空 No.{r['no']}"
            for _w in ("条件の弧", "受容", "仲介", "逆境", "帳簿", "シート", "スケール", "柱", "命題"):
                for _f in ("受けるもの", "渡すもの", "l1", "delta"):
                    assert _w not in r[_f], f"p4 四欄に帳簿語「{_w}」 No.{r['no']} {_f}"
            assert not r["渡すもの"].startswith(("形 ──", "命題 ──")), f"p4 渡すものの頭に裸の層名 No.{r['no']}"
    # 糸の正準記録（判断(aa)、CEFRカタログ8。判断(ad)で語彙二層を族糸へ再編）を先に読む
    TH = json.load(open(os.path.join("data", "p2_threads.json"), encoding="utf-8"))
    # モード間並行対（判断(y)裁定d-2。判断(ac)で系構造化、判断(ad)で系＝族へ、判断(bu)で四柱化＝系に柱属性）
    #   ── 第2柱の系（族）：両No実在・レベル一致・完全同文はen一致。スケールは所属から導出し、族宣言と口頭／書面の別を照合
    #   ── 第3柱の系（受容）：両No実在・レベル一致・聞く側／読む側の配置・深さ区分（七層）の一致・relation＝課題一致。族・糸は持たない
    MP = json.load(open(os.path.join("data", "mode_pairs.json"), encoding="utf-8"))
    assert [s.get("柱") for s in MP["systems"]] == ["第2柱", "第2柱", "第2柱", "第3柱"], "並行対の柱構成不一致（判断(bu)）"
    MP_P2 = [s for s in MP["systems"] if s["柱"] == "第2柱"]
    MP_P3 = [s for s in MP["systems"] if s["柱"] == "第3柱"]
    assert [s["族"] for s in MP_P2] == ["叙述族", "論証族", "教示族"], "並行対の族構成不一致"
    assert [len(s["pairs"]) for s in MP_P2] == [7, 4, 1], "並行対件数不一致"
    assert all(s["族"] in TH["族糸"] for s in MP_P2), "mode_pairsの族がp2_threadsの族糸に未登録"
    assert all("族" not in s and "段差" not in s for s in MP_P3), "第3柱の系が族・段差を持つ（判断(bu)：族・糸なし、段差は実例が出た便で）"
    assert [s["系"] for s in MP_P3] == ["受容"] and [len(s["pairs"]) for s in MP_P3] == [9], "第3柱の系の構成不一致（受容9対＝判断(bu)3＋判断(cp)6）"
    mp_p3_pairs = []
    for s in MP_P3:
        for p in s["pairs"]:
            o, w = str(p["oral"]), str(p["written"])
            do, dw = D["descriptors"][o], D["descriptors"][w]
            assert do["level"] == dw["level"] == p["level"], f"第3柱の対レベル不一致 {o}/{w}"
            assert p["relation"] == "課題一致", f"第3柱の対のrelation語彙外 {o}/{w}"
            so, sw = do["scale"], dw["scale"]
            assert o in p3_rows_by_scale.get(so, set()) and w in p3_rows_by_scale.get(sw, set()), f"第3柱の対がシートに不在 {o}/{w}"
            assert p3_mode_by_scale[so] == "聞く" and p3_mode_by_scale[sw] == "読む", f"第3柱の対の媒体配置不正（oral＝聞く・written＝読む） {o}/{w}"
            assert p["層"] == p3_layer_of[o] == p3_layer_of[w], f"第3柱の対の層がシートの深さ区分と不一致 {o}/{w}（{p['層']}／{p3_layer_of[o]}／{p3_layer_of[w]}）"
            mp_p3_pairs.append(p)
    assert {(p["oral"], p["written"]) for p in mp_p3_pairs} == {(42, 156), (40, 152), (33, 147), (59, 181), (56, 177), (55, 175), (53, 174), (80, 144), (65, 142)}, "第3柱の対の帳簿不一致（判断(bu)3＋判断(cp)6＝告知と指示を聞く↔指示を読む4・聞く側↔探して読む2）"
    # relation 語彙は柱を問わず meta「relation語彙」の四種、課題一致（文言を共有しない対）は similarity 欄を持つ（判断(bu)補遺1）
    for s in MP["systems"]:
        for p in s["pairs"]:
            assert p["relation"] in ("完全同文", "同文級", "類似", "課題一致"), f"並行対のrelation語彙外 {p['oral']}/{p['written']}: {p['relation']}"
            if p["relation"] == "課題一致":
                assert isinstance(p.get("similarity"), float) and p["similarity"] < 0.70, f"課題一致の対に閾値未満のsimilarityがない {p['oral']}/{p['written']}"
    assert {(p["oral"], p["written"]) for s in MP["systems"] for p in s["pairs"] if p["relation"] == "課題一致"} == {(270, 364), (42, 156), (40, 152), (33, 147), (59, 181), (56, 177), (55, 175), (53, 174), (80, 144), (65, 142)}, "課題一致の対の集合不一致（教示族1＋受容9）"
    mp_all_pairs = []
    for s in MP_P2:
        fam = s["族"]
        for p in s["pairs"]:
            o, w = str(p["oral"]), str(p["written"])
            do, dw = D["descriptors"][o], D["descriptors"][w]
            assert do["level"] == dw["level"] == p["level"], f"並行対レベル不一致 {o}/{w}"
            if p["relation"] == "完全同文":
                assert do["en"] == dw["en"], f"完全同文が同文でない {o}/{w}"
            # 両側が第2柱シートの行として実在し、口頭側は口頭シート・書面側は書面シートに属する（判断(aa)の不変条件を族横断で維持）
            so, sw = do["scale"], dw["scale"]
            assert o in p2_rows_by_scale.get(so, set()), f"並行対の口頭側がシートに不在 {o}"
            assert w in p2_rows_by_scale.get(sw, set()), f"並行対の書面側がシートに不在 {w}"
            assert p2_mode_by_scale[so] == "口頭" and p2_mode_by_scale[sw] == "書面", f"並行対のモード配置不正 {o}/{w}"
            # 両側のスケールが当該族を宣言していること（束スケールが複数族に属することを許す ── 判断(ad)）
            assert fam in TH["scales"][so]["族"] and fam in TH["scales"][sw]["族"], f"並行対の族宣言不一致 {o}/{w}（{fam}）"
            mp_all_pairs.append((fam, so, sw, p))
    sys_narr = next(s for s in MP_P2 if s["族"] == "叙述族")
    assert any(p["oral"] == 247 and p["written"] == 338 and p["relation"] == "完全同文" for p in sys_narr["pairs"]), "型式標本247/338の欠落"
    sys_arg = next(s for s in MP_P2 if s["族"] == "論証族")
    assert any(p["oral"] == 277 and p["written"] == 356 for p in sys_arg["pairs"]), "論証族型式標本277/356の欠落"
    assert {(p["oral"], p["written"]) for p in sys_arg["pairs"]} == {(277, 356), (305, 359), (303, 356), (299, 354)}, "論証族の並行対帳簿不一致（判断(af)）"
    # 段差（並行対でない同文級・同課題のレベル非対称、判断(ac)）── 両No実在・レベル記載一致・非同レベル
    for g in sys_arg.get("段差", []):
        o, w = str(g["oral"]), str(g["written"])
        assert D["descriptors"][o]["level"] == g["oral_level"] and D["descriptors"][w]["level"] == g["written_level"], f"段差レベル記載不一致 {o}/{w}"
        assert g["oral_level"] != g["written_level"], f"段差が同レベル（並行対とすべき） {o}/{w}"
    assert {(g["oral"], g["written"]) for g in sys_arg["段差"]} == {(278, 354), (280, 358)}, "論証族の段差帳簿不一致"
    sys_ins = next(s for s in MP_P2 if s["族"] == "教示族")
    for g in sys_ins.get("段差", []):
        o, w = str(g["oral"]), str(g["written"])
        assert D["descriptors"][o]["level"] == g["oral_level"] and D["descriptors"][w]["level"] == g["written_level"], f"段差レベル記載不一致 {o}/{w}"
        assert g["oral_level"] != g["written_level"], f"段差が同レベル（並行対とすべき） {o}/{w}"
    assert {(g["oral"], g["written"]) for g in sys_ins["段差"]} == {(267, 357)}, "教示族の段差帳簿不一致"
    # 固有糸の規則（meta「固有糸の規則」の機械化、判断(ad)(ag)）──
    #   ①固有糸名は全スケールで一意（同名の糸が二スケールに現れるなら族糸でなければならない）
    #   ②固有糸名は族糸名と衝突しない ③族宣言が空のスケールは並行対を持たない
    _own_names = [t for ts in TH["固有糸"].values() for t in ts]
    assert len(_own_names) == len(set(_own_names)), "固有糸名がスケール間で重複（族糸化が必要）"
    _fam_names = {t for ts in TH["族糸"].values() for t in ts}
    assert not (set(_own_names) & _fam_names), "固有糸名が族糸名と衝突"
    _paired_scales = {D["descriptors"][str(p["oral"])]["scale"] for _f, _so, _sw, p in mp_all_pairs} | {D["descriptors"][str(p["written"])]["scale"] for _f, _so, _sw, p in mp_all_pairs}
    for sc, rec in TH["scales"].items():
        if not rec["族"]:
            assert sc not in _paired_scales, f"族宣言が空なのに並行対を持つ {sc}"
    # 糸の正準記録 ── 主タグ完全分割／語彙正準（宣言した族の族糸∪固有糸）／副タグ実在／並行対の糸保存
    for sc, rec in TH["scales"].items():
        assert all(f in TH["族糸"] for f in rec["族"]), f"未登録の族を宣言 {sc}"
        allowed = set(TH["固有糸"].get(sc, []))
        for f in rec["族"]:
            allowed |= set(TH["族糸"][f])
        assert set(rec["主タグ"].keys()) <= allowed, f"糸語彙が正準（宣言族の族糸∪固有糸）を逸脱 {sc}"
        tagged = [str(n) for v in rec["主タグ"].values() for n in v]
        assert sorted(tagged) == sorted(p2_rows_by_scale[sc]), f"主タグが完全分割でない {sc}"
        for vs in rec["副タグ"].values():
            assert all(str(n) in p2_rows_by_scale[sc] for n in vs), f"副タグに帳簿外No {sc}"
    # 構築梯子型（第三層・第2柱、判断(ab)）── 適用スケール＝p2_threadsの登録スケール
    KO = lt["第三層（型別差分）"]["第2柱（産出・談話構築）"]["構築梯子型"]
    assert set(KO["適用スケール"]) == set(TH["scales"].keys()), "構築梯子型の適用スケールとp2_threadsの不一致"
    def _main_tag(sc, no):
        for t, ns in TH["scales"][sc]["主タグ"].items():
            if no in ns:
                return t
    for fam, so, sw, p in mp_all_pairs:
        to = _main_tag(so, p["oral"])
        tw = _main_tag(sw, p["written"])
        assert to is not None and to == tw, f"並行対の糸不一致 {p['oral']}/{p['written']}: {to}/{tw}"
        # 保存された糸は当該族の族糸であること（判断(ad)：糸保存＝族の内部で成り立つ写像）
        assert to in TH["族糸"][fam], f"並行対の糸が族外 {p['oral']}/{p['written']}: {to} ∉ {fam}"
    # 参照台帳（判断(ai)、CEFRカタログ12）── 設計条件①所有排他・②正準向き・③散文同期を機械検証
    CRF = json.load(open(os.path.join("data", "crossrefs.json"), encoding="utf-8"))
    assert set(CRF["edges"].keys()) == set(CRF["meta"]["kind定義"].keys()), "crossrefs: kind語彙がmeta定義と不一致"
    _cited = lambda no, text: re.search(r"(?<!\d)" + re.escape(no) + r"(?!\d)", text) is not None  # 桁境界つき（4桁Noの部分文字列誤ヒット防止）
    # 全数シートの行散文・DISCUSSION索引（本ブロック内で自己完結に再読）
    import glob as _glob
    _prose, _disc, _sheet_of, _act_keys = {}, {}, {}, set()
    _fields = {}  # No.→四欄ごとの文（掃いた枚の行為間参照はエッジの欄で照合する。判断(dm)補）
    _qax, _rows_of, _hw_of, _qax_un = {}, {}, {}, {}
    _part_of_act = {}  # 枚→部（第3部の枚では `評価軸の未適用` を置かない＝判断(dt)補遺1 の照合に使う）
    for _fn in _glob.glob(os.path.join("prototypes", "catalog_*.json")):
        _J = json.load(open(_fn, encoding="utf-8"))
        _act, _body = next(iter(_J.items()))
        _act_keys.add(_act)
        _part = _part_of(_fn)
        _part_of_act[_act] = _part
        _disc[_act] = " ".join(_body.get("discussion", []))
        for _r in _body["rows"]:
            _no = str(_r["no"])
            _sheet_of[_no] = _act
            _prose[_no] = " ".join(str(_r.get(_k, "") or "") for _k in ("delta", "l1") + _ROW_FIELDS[_part][1:])
            _fields[_no] = {_k: str(_r.get(_k, "") or "") for _k in ("delta", "l1") + _ROW_FIELDS[_part][1:]}
        _rows_of[_act] = {str(_r["no"]) for _r in _body["rows"]}
        # 移送照合（_QAX_PROSE）の読み先。第1部の howwell は判断(dq)で列ごと落としたので、読めるのは第2部の 組み立て だけ
        _hw_of[_act] = {str(_r["no"]): str(_r.get("組み立て", "") or "") for _r in _body["rows"]}
        # 欄の名は `評価軸`（判断(dp)、カタログ59で `質の軸` から改名）。退役したキーが戻ると半端な状態になるので落とす
        assert "質の軸" not in _body, f"評価軸: 退役したキー `質の軸` が残っている {_act}"
        if "評価軸" in _body:
            _qax[_act] = _body["評価軸"]
        # 未適用の行（判断(ds)）：`評価軸` の空の列と、`評価軸の未適用`（No.の文字列→一文）の一対一。
        # 未適用の行がない帳簿はキーを持たない（空の dict を置かない ── 半端な状態を作らない）
        if "評価軸の未適用" in _body:
            assert "評価軸" in _body, f"評価軸: 未適用の一文があるのに宣言の欄がない {_act}"
            assert isinstance(_body["評価軸の未適用"], dict) and _body["評価軸の未適用"], f"評価軸: 未適用の欄が空 {_act}"
            _qax_un[_act] = _body["評価軸の未適用"]
    # ── 掃き出しの登録表（判断(dk)(dl)(dm)）。参照台帳のブロックと軸台帳のブロックの両方が引くので手前に置く
    _QAX_SHEETS = {"苦情・クレーム", "明確化・繰り返しの要求", "会話の開始・維持", "問題・事情の説明", "依頼・要求", "感謝・詫び・祝意", "助言", "応募・出願", "経験・出来事の叙述", "指示への応答", "問い合わせ", "同意・不同意", "道案内の依頼と提供", "事実情報の授受", "自己に関する情報提供", "面接での質問と応答", "意見・見解の表明", "取引（購入・注文）", "挨拶・別れ・安否", "感情の表出", "提案・誘い・計画の相談", "伝言の授受", "情報のまとまった提供（第2柱：Sustained monologue: giving information）", "報告と小論（第2柱：Reports and essays）", "論の提示（第2柱：Sustained monologue: putting a case）", "聴衆への講演（第2柱：Addressing audiences）", "叙述・経験の語り（第2柱：Sustained monologue: describing experience）", "創作の文章（第2柱：Creative writing）", "公共アナウンス（第2柱：Public announcements）", "聴衆として聞く（第3柱：Understanding as a member of a live audience）", "テキストをまとめて伝える（口頭）（第4柱：Processing text in speech or sign）"}  # `評価軸` を宣言した枚（第2部はカタログ59第6便の情報のまとまった提供から、第3部・第4部はカタログ62第2便の試走の二枚から＝判断(dt)）
    _QAX_PROSE = set()  # うち「掃く前」の枚（宣言が `howwell` の軸部と一致することを照合する）。苦情・クレームはカタログ53第1便で掃いた
    _SWEPT = _QAX_SHEETS - _QAX_PROSE  # 掃いた枚 ── 四欄に帳簿作業の語を要求しない（判断(dm)）
    # ①所有排他：既存帳簿の所有エッジ（並行対・段差・書面フォーマル一段）と無向集合で非交差
    _owned = {frozenset((str(p["oral"]), str(p["written"]))) for _f, _so, _sw, p in mp_all_pairs}
    _owned |= {frozenset((str(p["oral"]), str(p["written"]))) for p in mp_p3_pairs}
    for _sys in MP["systems"]:
        for _g in _sys.get("段差", []):
            _owned.add(frozenset((str(_g["oral"]), str(_g["written"]))))
    for _x in ("632", "633"):
        for _y in ("633", "628"):
            if _x != _y:
                _owned.add(frozenset((_x, _y)))
    _owned.add(frozenset(("632", "628")))
    _sym_kinds = ("スケール再掲重複対", "口頭スケール再掲対", "受容内スケール再掲対", "柱間対", "族間対", "行為内対", "留置対")
    _seen_edges = set()
    for _kind in _sym_kinds:
        for _e in CRF["edges"][_kind]:
            _a, _b = str(_e["a"]), str(_e["b"])
            assert int(_a) < int(_b), f"crossrefs: 正準向き違反（a<bでない） {_kind} {_a}/{_b}"
            _fs = frozenset((_a, _b))
            assert _fs not in _owned, f"crossrefs: 既存帳簿所有エッジの重複登載 {_kind} {_a}/{_b}"
            assert _fs not in _seen_edges, f"crossrefs: 台帳内のエッジ重複 {_a}/{_b}"
            _seen_edges.add(_fs)
            if _kind == "留置対":
                assert _a in inv_r and _b in inv_r, f"crossrefs: 留置対のNoが留置帳簿外 {_a}/{_b}"
                assert _cited(_b, inv_r[_a]["note"]) or _cited(_a, inv_r[_b]["note"]), f"crossrefs: 留置対の散文証拠なし {_a}/{_b}"
            else:
                assert _a in _prose and _b in _prose, f"crossrefs: エッジのNoがシート外 {_kind} {_a}/{_b}"
                _ev = _cited(_b, _prose[_a]) or _cited(_a, _prose[_b]) or (
                    _cited(_a, _disc[_sheet_of[_a]]) and _cited(_b, _disc[_sheet_of[_a]])) or (
                    _cited(_a, _disc[_sheet_of[_b]]) and _cited(_b, _disc[_sheet_of[_b]]))
                assert _ev, f"crossrefs: 散文証拠なし（設計条件③） {_kind} {_a}/{_b}"
            if _kind == "行為内対":
                assert _sheet_of[_a] == _sheet_of[_b], f"crossrefs: 行為内対が同一シートでない {_a}/{_b}"
                assert _e.get("axis") in ("口頭書面", "Informal-Formal"), f"crossrefs: 行為内対のaxis語彙外 {_a}/{_b}"
            elif _kind != "留置対":
                assert _sheet_of[_a] != _sheet_of[_b] or _kind == "スケール再掲重複対", f"crossrefs: {_kind}が同一シート内 {_a}/{_b}"
            if _kind == "柱間対":
                # 柱をまたぐ同レベル再掲（判断(ai)。判断(bu)で第2柱↔第3柱へ拡張）── 記載レベルが両側の正準レベルと一致すること
                assert D["descriptors"][_a]["level"] == D["descriptors"][_b]["level"] == _e["level"], f"crossrefs: 柱間対のレベル不一致 {_a}/{_b}"
            if _kind == "受容内スケール再掲対":
                # 第3柱内の同文再掲（判断(ce)、CEFRカタログ39）── 両側が第3柱シートの行で、同じ媒体（聞く×聞く／読む×読む）、レベル一致、similarity≥同文閾値0.9
                assert _a in p3_layer_of and _b in p3_layer_of, f"crossrefs: 受容内スケール再掲対が第3柱シート外 {_a}/{_b}"
                assert p3_mode_by_scale[D["descriptors"][_a]["scale"]] == p3_mode_by_scale[D["descriptors"][_b]["scale"]], f"crossrefs: 受容内スケール再掲対の媒体不一致 {_a}/{_b}"
                assert D["descriptors"][_a]["level"] == D["descriptors"][_b]["level"] == _e["level"], f"crossrefs: 受容内スケール再掲対のレベル不一致 {_a}/{_b}"
                assert _e["similarity"] >= 0.9, f"crossrefs: 受容内スケール再掲対が同文閾値未満 {_a}/{_b}"
    assert len(CRF["edges"]["柱間対"]) == 22, "crossrefs: 柱間対の件数不一致（第1柱↔第2柱3＋第2柱↔第3柱15＋第1柱↔第3柱4。判断(by)(cp)）"
    assert {(e["a"], e["b"]) for e in CRF["edges"]["柱間対"]} >= {(121, 648), (117, 642), (115, 639), (200, 343), (196, 337), (193, 334), (188, 325)}, "crossrefs: 判断(cp)の読む↔書くの鏡像7対が柱間対にない"
    assert {(e["a"], e["b"]) for e in CRF["edges"]["受容内スケール再掲対"]} == {(64, 421)}, "crossrefs: 受容内スケール再掲対の帳簿不一致（判断(ce)＝64/421の一件）"
    # 有向kind：行為間参照 ── from実在・field語彙・to実在・③fromの当該散文に「相互参照」
    # （掃いた枚は「相手の名の引用」へ替わる＝判断(dm)。件数は出力の最終行に出す ── 登録漏れは落ちずに数が増えないだけ）
    _xref_swept = 0
    def _sheet_name(_k):
        return re.sub(r"（第\d柱：[^）]*）$", "", _k)
    assert len({_sheet_name(_k) for _k in _act_keys}) == len(_act_keys), "crossrefs: 枚の名（キーから柱と尺度名を除いた名）が一意でない"
    for _e in CRF["edges"]["行為間参照"]:
        _f = str(_e["from"])
        assert _f in _prose, f"crossrefs: 行為間参照のfromがシート外 {_f}"
        assert _e["field"] in ("delta", "l1"), f"crossrefs: 行為間参照のfield語彙外 {_f}"
        assert _e["to_acts"] or _e["to_nos"] or _e.get("to_pillar"), f"crossrefs: 行為間参照のto空 {_f}"
        for _ta in _e["to_acts"]:
            assert _ta in _act_keys, f"crossrefs: 行為間参照のto_actsが正準行為名でない {_f}→{_ta}"
        for _tn in _e["to_nos"]:
            assert str(_tn) in D["descriptors"], f"crossrefs: 行為間参照のto_nosが原典外 {_f}→{_tn}"
        assert _e.get("to_pillar") in (None, "仲介"), f"crossrefs: 行為間参照のto_pillar語彙外 {_f}"
        if _sheet_of[_f] in _SWEPT:
            # 掃いた枚では、帳簿作業の語「相互参照」ではなく**相手の名の引用**を証拠にする（判断(dm)、Hideki 裁定）。
            # 判断(dm)補（カタログ58第7便、Hideki 裁定）：見るのは**エッジの field の欄**で、to_acts があれば
            # その**すべての正式名が鉤括弧つき**（「名」）で入っていること ── 相手の名がふつうの語でもある
            # （助言・問い合わせ）と、地の文や別の欄で通ってしまい、エッジの欄から参照が消えても落ちなかった。
            # 書物の「章名は正式名を「 」で括る」（規律4）と同じ形で、読者に相手が行為の名だと見える。
            # to_acts の無いエッジだけは、従来どおり to_nos の No.・to_pillar の柱名を同じ欄で見る
            # 第2〜4部の枚は、キーの末尾の「（第N柱：尺度の英語名）」を除いた**帳簿の枚の名**で見る
            # （判断(dr)⑤＝第2部の枚は帳簿の枚の名で呼び、尺度の英語名を四欄に置かない。カタログ59第7便の
            # 申し送り§4、検品係）。第1部の枚はキーが枚の名そのものなので変わらない。キーの全文では通らない
            _fx = _fields[_f][_e["field"]]
            if _e["to_acts"]:
                _ev_x = all(f"「{_sheet_name(_ta)}」" in _fx for _ta in _e["to_acts"])
            else:
                _ev_x = any(_cited(str(_tn), _fx) for _tn in _e["to_nos"]) or (
                    bool(_e.get("to_pillar")) and _e["to_pillar"] in _fx)
            assert _ev_x, f"crossrefs: 行為間参照の散文証拠なし（掃いた枚はエッジの欄に相手の正式名〔第2〜4部は枚の名〕を「」つきで見る。判断(dm)補・(dr)⑤） {_f}"
            _xref_swept += 1
        else:
            assert "相互参照" in _prose[_f], f"crossrefs: 行為間参照の散文証拠なし（設計条件③） {_f}"
    assert len(CRF["edges"]["行為間参照"]) == 27, "crossrefs: 行為間参照の件数不一致"
    # 検出裁定：ADOPTは対応エッジ実在・DROPはエッジ不在・語彙
    for _pk, _v in CRF["検出裁定"].items():
        _a, _b = _pk.split("-")
        assert _v["verdict"] in ("ADOPT", "DROP"), f"crossrefs: 裁定語彙外 {_pk}"
        if _v["verdict"] == "ADOPT":
            assert frozenset((_a, _b)) in _seen_edges, f"crossrefs: ADOPT裁定にエッジ不在 {_pk}"
        else:
            assert frozenset((_a, _b)) not in _seen_edges, f"crossrefs: DROP裁定なのにエッジ実在 {_pk}"
    # ladder_templates第二層のスケール再掲重複対 ── 正準はcrossrefs（判断(ai)追随）。標本の対は台帳エッジ⊆であること
    _dup_edges = {frozenset((str(_e["a"]), str(_e["b"]))) for _e in CRF["edges"]["スケール再掲重複対"]}
    _dup_sec = lt["第二層（柱別の必須点検）"]["第1柱（発語内行為）"]["スケール再掲重複対"]
    assert "crossrefs.json" in _dup_sec.get("正準", ""), "ladder_templates: 重複対の正準指し先がcrossrefsでない"
    for _sp in _dup_sec["型式標本"].values():
        _m = re.match(r"(\d{3})/(\d{3})", _sp)
        assert _m and frozenset(_m.groups()) in _dup_edges, f"ladder_templates: 型式標本が台帳外 {_sp}"
    # 軸台帳（判断(aj)、CEFRカタログ12）── 182件の13軸完全分割＋シート主軸（宣言は散文証拠つき）
    AX = json.load(open(os.path.join("data", "howwell_axes_182to13.json"), encoding="utf-8"))
    _hw_block = {n for n, v in D["partition"].items() if v["block"] == "how well"}
    _ax_nos, _sc_owner = set(), {}
    for _a, _rec in AX["軸"].items():
        for _n in _rec["nos"]:
            assert str(_n) not in _ax_nos, f"軸台帳: No重複 {_n}"
            _ax_nos.add(str(_n))
            assert D["descriptors"][str(_n)]["scale"] in _rec["scales"], f"軸台帳: スケール写像不整合 No.{_n}"
        for _sc in _rec["scales"]:
            assert _sc not in _sc_owner, f"軸台帳: スケールが二軸に所属 {_sc}"
            _sc_owner[_sc] = _a
    assert _ax_nos == _hw_block, "軸台帳: how well区分182件の完全分割でない"
    assert len(AX["軸"]) == 13 and len(_sc_owner) == 15, "軸台帳: 13軸15スケールの構成不一致"
    assert len(AX["軸"]["音韻"]["scales"]) == 3, "軸台帳: 音韻の3スケール束ね不一致"
    _decl, _undecl = AX["シート主軸"]["宣言"], AX["シート主軸"]["未宣言"]
    assert set(_decl.keys()) | set(_undecl) == _act_keys and not set(_decl.keys()) & set(_undecl), f"軸台帳: シート主軸が全{len(_act_keys)}シートの完全分割でない"
    _sheet_blob = {}
    for _no, _p in _prose.items():
        _sheet_blob.setdefault(_sheet_of[_no], []).append(_p)
    for _act2 in _act_keys:
        _sheet_blob[_act2] = _disc.get(_act2, "") + " " + " ".join(_sheet_blob.get(_act2, []))
    # 方略の軸の台帳（判断(dp)、CEFRカタログ59）── 評価軸のもう一族。方略の区分104件から Turntaking 10件を除き、
    # Asking for clarification 12件を足した106件を11軸へ完全分割する（一軸＝一尺度）
    SA = json.load(open(os.path.join("data", "strategy_axes_106to11.json"), encoding="utf-8"))
    _lv_rank = {_l: _i for _i, _l in enumerate(["Pre-A1", "A1", "A2", "A2+", "B1", "B1+", "B2", "B2+", "C1", "C2"])}
    _st_part = {n for n, v in D["partition"].items() if v["block"] == "方略"}
    _st_turn = {n for n in _st_part if D["descriptors"][n]["scale"] == "Turntaking"}
    _st_clar = {n for n, v in D["descriptors"].items() if v["scale"] == "Asking for clarification"}
    _st_src = (_st_part - _st_turn) | _st_clar
    _st_nos, _st_sc_owner = set(), {}
    for _a, _rec in SA["軸"].items():
        for _n in _rec["nos"]:
            assert str(_n) not in _st_nos, f"方略の軸台帳: No重複 {_n}"
            _st_nos.add(str(_n))
            assert D["descriptors"][str(_n)]["scale"] in _rec["scales"], f"方略の軸台帳: 尺度写像不整合 {_a} No.{_n}"
        for _sc in _rec["scales"]:
            assert _sc not in _st_sc_owner and _sc not in _sc_owner, f"方略の軸台帳: 尺度が二軸に所属 {_sc}"
            _st_sc_owner[_sc] = _a
        _lvs = [D["descriptors"][str(_n)]["level"] for _n in _rec["nos"]]
        assert (_rec["下端"], _rec["上端"]) == (min(_lvs, key=_lv_rank.get), max(_lvs, key=_lv_rank.get)), (
            f"方略の軸台帳: 下端・上端が nos の級と不一致 {_a} 台帳{_rec['下端']}〜{_rec['上端']}"
            f"／nos{min(_lvs, key=_lv_rank.get)}〜{max(_lvs, key=_lv_rank.get)}")
        assert str(_rec.get("登り", "")).strip(), f"方略の軸台帳: 登りが空 {_a}"
        # 登りの文末「…に段はない。」は、下端から上で段のない級の列と一致する（meta「登りの書き方」、カタログ59第1便補遺1）
        _gap = [_l for _l in _lv_rank if _lv_rank[_l] >= _lv_rank[_rec["下端"]] and _l not in set(_lvs)]
        _m = re.search(r"([^。]*)に段はない。$", _rec["登り"])
        _said = re.findall(r"Pre-A1|A1|A2\+|A2|B1\+|B1|B2\+|B2|C1|C2", _m.group(1)) if _m else []
        assert _gap == _said, f"方略の軸台帳: 登りの「段はない」が段のない級と不一致 {_a} 段のない級{_gap}／登り{_said}"
    assert _st_nos == _st_src, f"方略の軸台帳: 106件（方略−Turntaking＋Asking for clarification）の完全分割でない 過不足{sorted(_st_nos ^ _st_src, key=int)}"
    assert len(_st_src) == 106 and len(SA["軸"]) == 11 and len(_st_sc_owner) == 11, "方略の軸台帳: 11軸11尺度106件の構成不一致"
    assert not set(SA["軸"]) & set(AX["軸"]), f"評価軸: 軸の名が二族で重複 {set(SA['軸']) & set(AX['軸'])}"
    # 寄せた尺度：Turntaking の方略の側10件は質の軸「発言権」へ寄せる（182件の分割には足さない）。同じ文の相手は原文一致
    _tt = SA["寄せた尺度"]["Turntaking"]
    assert {str(_n) for _n in _tt["nos"]} == _st_turn, "方略の軸台帳: 寄せた尺度 Turntaking の nos が方略の区分の Turntaking と不一致"
    assert _tt["寄せ先"] in AX["軸"], f"方略の軸台帳: 寄せ先が質の軸にない {_tt['寄せ先']}"
    _tt_host = {str(_n) for _n in AX["軸"][_tt["寄せ先"]]["nos"]}
    assert set(_tt["同じ文の相手"]) == _st_turn, "方略の軸台帳: 同じ文の相手のキーが Turntaking 10件と不一致"
    for _k, _m in _tt["同じ文の相手"].items():
        _same = {_h for _h in _tt_host if D["descriptors"][_h]["en"] == D["descriptors"][_k]["en"]}
        if _m is None:
            assert not _same, f"方略の軸台帳: 同じ文の相手が null なのに同文がある No.{_k}→{_same}"
        else:
            assert str(_m) in _same, f"方略の軸台帳: 同じ文の相手が原文一致でない No.{_k}→{_m}"
    _st_same = sum(1 for _m in _tt["同じ文の相手"].values() if _m is not None)
    # 帳簿の行でもある軸：軸の源の記述文が帳簿の行でもある（区分分割・行為の所属は変えない）
    for _a, _rec in SA["帳簿の行でもある軸"].items():
        _bn = {str(_n) for _n in _rec["nos"]}
        assert _a in SA["軸"] and _bn == {str(_n) for _n in SA["軸"][_a]["nos"]}, f"方略の軸台帳: 帳簿の行でもある軸の nos が軸の nos と不一致 {_a}"
        assert _bn <= _rows_of.get(_rec["行為"], set()), f"方略の軸台帳: 帳簿の行でもある軸の nos が行為の行でない {_a}→{_rec['行為']}"
    sa_msg = (f" / 方略の軸台帳11軸106件（方略の区分104−Turntaking10＋Asking for clarification12の完全分割・一軸一尺度・"
              f"下端と上端＝nosの級・登りの「段はない」＝段のない級・軸の名は二族で一意・Turntaking10は「{_tt['寄せ先']}」へ寄せる〔同文{_st_same}・一語違い{10 - _st_same}〕・"
              f"帳簿の行でもある軸{len(SA['帳簿の行でもある軸'])}〔判断(dp)〕）")
    # 評価軸＝質の軸13本∪方略の軸11本（判断(dp)）── 行の宣言とシート主軸は一つの欄で両方から選ぶ
    EVAL = {**AX["軸"], **SA["軸"]}
    # 評価軸の段の下端（判断(dn)の入力）── 二族の台帳の nos を原典のレベルで引く
    _axis_low = {_an: min((D["descriptors"][str(_n)]["level"] for _n in _av["nos"] if str(_n) in D["descriptors"]),
                          key=lambda _l: _lv_rank[_l]) for _an, _av in EVAL.items()}
    # 行ごとの評価軸の宣言（判断(dl)(dp)、判断(aj)の「案イ」の昇格）── 移行中の登録表。
    # 登録漏れは落ちずに検査対象外になるだけなので、枚数と行数を出力の最終行に出す（判断(db)と同型）
    # 登録表（_QAX_SHEETS・_QAX_PROSE・_SWEPT）は参照台帳のブロックの手前で定義している
    assert set(_qax) == _QAX_SHEETS, f"評価軸: 宣言のあるシートと登録表の不一致 {set(_qax) ^ _QAX_SHEETS}"
    _qax_un_n = 0
    _qax_p3 = 0
    for _act2, _rec2 in _qax.items():
        assert set(_rec2) == _rows_of[_act2], f"評価軸: 宣言がシートの全行でない {_act2}"
        # 第3部の枚では、行の宣言のない行は空の列だけにする（一文は書かない。証跡は条件の区分と深さの層の
        # 完全分割が持つ）── キーがあれば落とす（判断(dt)補遺1、Hideki 裁定）
        _p3_sheet = _part_of_act[_act2] == "p3"
        if _p3_sheet:
            assert _act2 not in _qax_un, (
                f"評価軸: 第3部の枚に `評価軸の未適用` のキーがある（空の列だけにする。判断(dt)補遺1） {_act2}")
            _qax_p3 += 1
        else:
            assert set(_qax_un.get(_act2, {})) == {_n for _n, _v in _rec2.items() if _v == []}, (
                f"評価軸: 未適用の一文のキーと空の列の行が不一致（判断(ds)） {_act2}")
        for _n2, _axs in sorted(_rec2.items()):
            # 判断(ds)：宣言が一本以上あるか、列が空で未適用の一文があるか、のどちらか一方だけ
            # （第3部の枚は空の列だけ＝判断(dt)補遺1）
            _un = _qax_un.get(_act2, {})
            assert isinstance(_axs, list), f"評価軸: 宣言が列でない {_act2} No.{_n2}"
            if not _axs:
                if not _p3_sheet:
                    assert isinstance(_un.get(_n2), str) and _un[_n2].strip(), (
                        f"評価軸: 宣言が空で未適用の一文もない（判断(ds)） {_act2} No.{_n2}")
                    for _a2 in EVAL:
                        assert _a2 not in _un[_n2], f"評価軸: 未適用の一文に軸の名（判断(ds)） {_act2} No.{_n2}:{_a2}"
                _qax_un_n += 1
                continue
            assert len(set(_axs)) == len(_axs), f"評価軸: 軸の重複 {_act2} No.{_n2}"
            for _a2 in _axs:
                assert _a2 in EVAL, f"評価軸: 語彙外（質の軸13∪方略の軸11） {_act2} No.{_n2}:{_a2}"
                # ⑥宣言した軸は、その段の級に段を持っていること（判断(dn)）── 台帳の nos の下端より
                # 下の級には立てない。下端は揃っていない（質の軸＝柔軟さ・発言権・語彙の使いこなしがA2、
                # 話題の展開がA2+／方略の軸＝Pre-A1〜B1、判断(dp)）
                assert _lv_rank[_axis_low[_a2]] <= _lv_rank[D["descriptors"][_n2]["level"]], (
                    f"評価軸: 軸の下端より下の級に立つ宣言 {_act2} No.{_n2}"
                    f"（{D['descriptors'][_n2]['level']}）:{_a2}＝下端{_axis_low[_a2]}")
    # 掃く前の枚では、宣言が `howwell` 欄の軸部からの移送であることを照合する（出現順も見る）。
    # 掃いた枚はこの表から外す ── 軸名が散文から消えるので照合できなくなる。表から外すのは便の中の明示の行為で、枚数は出力に出る
    assert _QAX_PROSE <= set(_qax), f"評価軸: 移送照合の登録表が宣言のない枚を含む {_QAX_PROSE - set(_qax)}"
    for _act2 in sorted(_QAX_PROSE):
        for _n2, _axs in sorted(_qax[_act2].items()):
            _head = _hw_of[_act2][_n2].split("：")[0].split(":")[0]
            _found, _pos = [], {}
            for _a2 in EVAL:
                _i = _head.find(_a2)
                if _i >= 0:
                    _pos[_a2] = _i
            _found = sorted(_pos, key=lambda _k: _pos[_k])
            assert _found == _axs, f"評価軸: 宣言が howwell の軸部と不一致 {_act2} No.{_n2} 宣言{_axs}／欄{_found}"
    qax_msg = (f" / 評価軸{len(_qax)}枚{sum(len(v) for v in _qax.values())}行（うち行の宣言なし{_qax_un_n}行）"
               f"（評価軸語彙＝質の軸13∪方略の軸11・全行網羅・宣言か未適用の一文のどちらか一方〔判断(ds)〕・主軸の整合・軸の下端と級の整合〔判断(dn)〕・掃く前{len(_QAX_PROSE)}枚はhowwellの軸部と一致"
               f"・第3部{_qax_p3}枚は空の列だけで `評価軸の未適用` を持たない〔判断(dt)補遺1〕）") if _qax else ""
    # 宣言の理由の台帳（判断(ds)補、カタログ59第9便）── 掃いた枚の全行について、No.→[{軸, 種類, 手がかり}]。
    # 台帳の軸の並び＝帳簿の `評価軸`（集合も順も）。種類は五つの語彙で、順はこの並び（同じ種類が続くのは可）。
    # 台帳ができるまで（23枚の反映の便より前）は待機：そのあいだは主軸の照合を旧来の「行の宣言に現れる」で続け、
    # 主軸の `理由` が一つでも置かれていたら落とす（台帳と主軸の理由は同じ便で入る ── 片方だけの半端な状態を作らない）
    _GROUND_KINDS = ["同じ段", "原文の語", "尺度の段が名指す", "範囲の指定", "課題に固有"]
    _RANGE_AXES = {"言語運用の全般的範囲", "語彙の範囲"}
    _gr_path = os.path.join("data", "eval_axis_grounds.json")
    _gr_on = os.path.exists(_gr_path)
    _swept_rows = {_n for _act2 in _SWEPT for _n in _rows_of[_act2]}
    if _gr_on:
        GR = json.load(open(_gr_path, encoding="utf-8"))
        assert isinstance(GR.get("rows"), dict), "理由の台帳: rows がない"
        assert set(GR["rows"]) == _swept_rows, (
            f"理由の台帳: 行の集合が掃いた枚の全行と不一致（判断(ds)補） 過不足{sorted(set(GR['rows']) ^ _swept_rows, key=int)}")
        _gr_kind_n = {_k: 0 for _k in _GROUND_KINDS}
        for _act2 in sorted(_SWEPT):
            for _n2 in sorted(_rows_of[_act2], key=int):
                _gs = GR["rows"][_n2]
                assert isinstance(_gs, list), f"理由の台帳: 行が列でない {_act2} No.{_n2}"
                _ga = [_g.get("軸") if isinstance(_g, dict) else None for _g in _gs]
                assert _ga == _qax[_act2][_n2], (
                    f"理由の台帳: 軸の並びが帳簿の評価軸と不一致（判断(ds)補） {_act2} No.{_n2} 台帳{_ga}／帳簿{_qax[_act2][_n2]}")
                _prev = -1
                for _g in _gs:
                    assert set(_g) == {"軸", "種類", "手がかり"}, f"理由の台帳: 項目のキーが軸・種類・手がかりでない {_act2} No.{_n2}:{sorted(_g)}"
                    assert _g["種類"] in _GROUND_KINDS, f"理由の台帳: 種類が五つの語彙の外 {_act2} No.{_n2}:{_g['軸']}＝{_g['種類']}"
                    _ki = _GROUND_KINDS.index(_g["種類"])
                    assert _ki >= _prev, (
                        f"理由の台帳: 順が「同じ段→原文の語→尺度の段が名指す→範囲の指定→課題に固有」でない（判断(ds)補） {_act2} No.{_n2}:{_g['軸']}＝{_g['種類']}")
                    _prev = _ki
                    if _g["種類"] == "同じ段":
                        assert int(_n2) in {int(_x) for _x in EVAL[_g["軸"]]["nos"]}, (
                            f"理由の台帳: 「同じ段」なのに行がその軸の台帳の nos にない {_act2} No.{_n2}:{_g['軸']}")
                    if _g["種類"] == "範囲の指定":
                        assert _g["軸"] in _RANGE_AXES, (
                            f"理由の台帳: 「範囲の指定」は言語運用の全般的範囲か語彙の範囲だけ {_act2} No.{_n2}:{_g['軸']}")
                    assert isinstance(_g["手がかり"], str) and _g["手がかり"].strip(), f"理由の台帳: 手がかりが空 {_act2} No.{_n2}:{_g['軸']}"
                    _gr_kind_n[_g["種類"]] += 1
        gr_msg = (f" / 理由の台帳{len(GR['rows'])}行{sum(_gr_kind_n.values())}件（"
                  + "・".join(f"{_k}{_v}" for _k, _v in _gr_kind_n.items())
                  + "。行の集合＝掃いた枚の全行・軸の並び＝帳簿の評価軸・五種類の順・同じ段は軸のnos・範囲の指定は範囲の二軸・手がかり非空〔判断(ds)補〕／掃いた枚の主軸はそれぞれ理由の一文）")
    else:
        gr_msg = " / 理由の台帳：未作成（照合は待機。掃いた枚の主軸は行の宣言に現れることで見る〔判断(ds)補の器、23枚の反映の便で入る〕）"
    for _act2, _rec in _decl.items():
        assert _rec["主軸"], f"軸台帳: 主軸が空 {_act2}"
        _row_axes = {_a for _axs in _qax.get(_act2, {}).values() for _a in _axs}
        for _a in _rec["主軸"]:
            assert _a in EVAL, f"軸台帳: 主軸が評価軸の語彙外（質の軸13∪方略の軸11） {_act2}:{_a}"
            if _act2 in _qax:
                if not _gr_on:
                    # 待機中：宣言済みシートでは、主軸の証拠は行の宣言（＝データ）で見る（判断(dl)）
                    assert _a in _row_axes, f"軸台帳: 主軸が行の評価軸の宣言に現れない {_act2}:{_a}"
            else:
                assert _a in _sheet_blob[_act2], f"軸台帳: 主軸の散文証拠なし {_act2}:{_a}"
        # シート主軸は枚についての書物の判断（判断(ds)補）── 掃いた枚では主軸ごとに理由の一文。行の宣言に現れなくてよい
        if _gr_on and _act2 in _SWEPT:
            _why = _rec.get("理由")
            assert isinstance(_why, dict) and set(_why) == set(_rec["主軸"]), (
                f"軸台帳: 主軸の理由のキーが主軸と不一致（判断(ds)補） {_act2} 主軸{_rec['主軸']}／理由{sorted(_why) if isinstance(_why, dict) else _why}")
            for _a, _t in _why.items():
                assert isinstance(_t, str) and _t.strip(), f"軸台帳: 主軸の理由が空 {_act2}:{_a}"
        elif not _gr_on:
            assert "理由" not in _rec, f"軸台帳: 理由の台帳がないのに主軸の理由がある（同じ便で入れる。判断(ds)補） {_act2}"
    # 出自類型の表示訳（判断(ak)）── 写像のkey集合＝行為分類の出自類型語彙
    _disp = D["cross_axes"]["出自類型の表示訳"]["写像"]
    assert set(_disp.keys()) == {c["出自類型"] for c in D["cross_axes"]["行為分類"].values()}, "表示訳: 出自類型語彙と不一致"
    assert len(set(_disp.values())) == 4, "表示訳: 4門の重複"
    # レベル・ポートレート素材台帳（判断(al)）── 幕間6本×素材63件の完全分割＝導出集合と一致
    LP = json.load(open(os.path.join("data", "level_portraits.json"), encoding="utf-8"))
    _lp_src = {}
    for _n, _v in D["partition"].items():
        if _v["block"] == "やり取り" and _n not in D["verdicts"] and D["descriptors"][_n]["scale"].startswith("Overall"):
            _lp_src[_n] = "柱1総括"
    for _n in P2INV["留置"]:
        _lp_src[_n] = "柱2総括"
    for _n, _v in D["verdicts"].items():
        if _v["verdict"] == "DROP" and _v["reason"] == "R1":
            _lp_src[_n] = "R1質"
    assert len(_lp_src) == 63, f"幕間台帳: 導出素材が63件でない ({len(_lp_src)})"
    _fold = LP["meta"]["畳み込み規則"]["写像"]
    _lp_seen = {}
    for _ik, _rec in LP["幕間"].items():
        assert set(_rec["levels"]) == {_L for _L, _v in _fold.items() if _v == _ik}, f"幕間台帳: levels欄が畳み込み写像と不整合 {_ik}"
        for _cat, _nos in _rec["素材"].items():
            for _n in _nos:
                _n = str(_n)
                assert _n not in _lp_seen, f"幕間台帳: No重複割り付け {_n}"
                _lp_seen[_n] = (_ik, _cat)
                assert _lp_src.get(_n) == _cat, f"幕間台帳: 素材区分不整合 No.{_n} ({_cat}≠{_lp_src.get(_n)})"
                assert _fold[D["descriptors"][_n]["level"]] == _ik, f"幕間台帳: 級の畳み込み不整合 No.{_n}"
    assert set(_lp_seen) == set(_lp_src), "幕間台帳: 素材63件の完全分割でない"
    assert list(LP["幕間"].keys()) == LP["meta"]["幕間順序"] and len(LP["幕間"]) == 6, "幕間台帳: 幕間6本の順序不一致"
    print("復元検証OK: descriptors1224 / translations1224 / 篩266・ADOPT183 / 行為22 / 二相31+17+31 / 分類22・下位系12 / テンプレート4型整合 / 範型4照合 / 検証範型5照合 / 区分分割7" + cat_msg + " / 第2柱インベントリ132＝範型115＋留置17（Overall口頭8書面9・レベル・ポートレート素材・行別note、区分分割と完全分割一致〔判断(ah)〕）/ 第2柱範型7枚＝範型母集団115件完（一号28口頭・二号24書面・三号13口頭・四号18書面・五号10口頭・六号18口頭・七号4口頭、帳簿全数・mode一様）/ 並行対4系21＝第2柱3族12（叙述族7・型式標本247-338／論証族4・型式標本277-356＋判断(af)の305-359/303-356/299-354／教示族1・270-364、両側実在・モード配置・族宣言・糸保存・段差3帳簿＝軸は準備・推敲可能性〔判断(af)〕）＋第3柱の系「受容」9（42-156・40-152・33-147〔判断(bu)〕＋59-181・56-177・55-175・53-174・80-144・65-142〔判断(cp)〕、課題一致・聞く↔読む配置・深さ区分一致、柱属性）/ 糸正準7スケール（完全分割・語彙正準＝宣言族の族糸∪固有糸、族糸3族〔叙述5・論証4・教示3〕・族無所属1〔告知、判断(ag)〕・固有糸規則照合）/ テンプレート三層（第1柱4型＋構築梯子型・適用スケール一致）/ 参照台帳8種66エッジ（重複対4・口頭再掲1・受容内再掲1〔64-421、判断(ce)〕・柱間22〔第1↔第2柱3＋第2↔第3柱15＋第1↔第3柱4、レベル照合〕・族間1・行為内5・留置4・行為間参照27〔うち掃いた枚からの" + str(_xref_swept) + "本はエッジの欄の鉤括弧つき正式名〔第2〜4部の枚は枚の名〕で照合＝判断(dm)補・(dr)⑤〕、所有排他・正準向き・散文同期・検出裁定37〔判断(ai)(bu)(by)(ce)(cp)〕）/ 軸台帳13軸182件（完全分割・音韻3スケール束ね・15スケール一意所属・シート主軸＝宣言" + str(len(_decl)) + "〔散文証拠つき。評価軸を宣言した枚は行の宣言で照合＝判断(dl)〕＋未宣言" + str(len(_undecl)) + "＝43完全分割〔判断(aj)、第3柱の11枚は未宣言のまま＝判断(dt)。第4柱は量産が進むたびに宣言へ移る〕）" + sa_msg + qax_msg + gr_msg + col_msg + "/ 第3柱インベントリ209＝範型183＋肖像26（受容197＋対話者の理解12、区分分割不変、肖像は行別note、相互参照＝R3 DROP 29件〔帳簿の手順で再計算照合：同文9・近接6・近い行なし14〕〔判断(bq)〕）/ 第3柱シート11枚（一号18聞く・二号26読む・量産一号＝告知と指示16聞く・量産二号＝他人どうしの会話14聞く・量産三号＝録音と放送13聞く・量産四号＝相手の話12聞く〔区分はやり取り〕・量産五号＝テレビ・映画・動画14見る・量産六号＝探して読む20読む〔C級なし・深さは形と命題と要点のみ・梯子5本〕・量産七号＝手紙を読む18読む〔全体が過半・筋なし・要点は113と111〕・量産八号＝楽しみに読む18読む〔Pre-A1なし・含意はC1とC2の全段＝味わう三段・筋4は物語の線・要点3は記事と記述の線〕・量産九号＝指示を読む14読む〔C2なし・深さは三つの線＝一つの項目5・筋5・全体4、要点なし〕、帳簿全数・mode一様・条件と深さ（持つシートは梯子も）の完全分割・条件の区分は級順・梯子の中は級順・深さ＝七層・四欄の帳簿語なし・分かることの頭は読者語〔カタログ32・34・36・37・38・39・41・42・43・44・45、梯子は判断(db)〕）/ 第4柱インベントリ251＝範型242＋肖像9（18スケール、肖像＝Overall mediation、区分分割不変〔判断(cs)〕）/ 第4柱シート3枚（一号＝テキストをまとめて伝える（口頭）28口頭〔条件八区分・深さ＝命題2・筋1・要点13・全体8・立場2・含意2、形なし〕・二号＝一緒に考える18口頭〔概念の仲介、条件三区分×役割七区分、深さなし〕・量産一号＝テキストをまとめて伝える（書面）17書面〔条件七区分・深さ＝形2・命題3・要点4・全体6・含意1・立場1、筋なし＝書き写す段は書面だけ〕、例は You (to …): の行、帳簿全数・mode一様・軸の完全分割・区分は級順・深さは七層・四欄の帳簿語なし〔カタログ46・48〕）/ 出自類型の表示訳4門（述べる・働きかける・表す・つなぐ＝語彙一致〔判断(ak)〕）/ 幕間台帳6本63件（柱1総括18＋柱2総括17＋R1質28の完全分割・素材区分整合・プラス級畳み込み〔判断(al)〕）")
