#!/usr/bin/env python3
"""業務フローJSONの抜け・矛盾を機械的に点検し、質問の種を出す。

使い方: python3 check_flow.py flow.json [--transcript a.txt b.txt ...]
終了コード: 0=エラーなし / 1=エラーあり（図にする前に直す）
"""
import argparse, json, re, sys

VAGUE = ["たまに", "だいたい", "大体", "適宜", "普通は", "場合による", "いろいろ", "色々", "基本的に",
         "なんとか", "何とか", "うまく", "ケースバイケース", "臨機応変", "経験で", "見れば分か", "見ればわか",
         "その都度", "いい感じ", "ときどき", "時々", "いつも通り"]
REVIEW = ["承認", "確認", "チェック", "審査", "検査", "点検", "レビュー"]


def norm(s):
    return re.sub(r"[\s、。，．,.「」『』…・]", "", s or "")


def check(flow, transcript=""):
    out = []

    def add(level, rule, node, msg, ask=""):
        out.append({"level": level, "rule": rule, "node": node, "message": msg, "question_seed": ask})

    nodes, edges = flow.get("nodes", []), flow.get("edges", [])
    actors = {a["id"]: a["name"] for a in flow.get("actors", [])}
    ids = [n["id"] for n in nodes]
    by = {n["id"]: n for n in nodes}
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        add("error", "id重複", i, "同じidの作業が複数ある")
    good = []
    for e in edges:
        if e.get("from") not in by or e.get("to") not in by:
            add("error", "つなぎ先なし", e.get("from"), f"{e.get('from')}→{e.get('to')} の片方が存在しない")
        else:
            good.append(e)
    outs, ins = {i: [] for i in by}, {i: [] for i in by}
    for e in good:
        outs[e["from"]].append(e)
        ins[e["to"]].append(e)

    starts = [n["id"] for n in nodes if n.get("type") == "start"]
    if len(starts) != 1:
        add("error", "開始", None, f"開始が{len(starts)}個ある（1個にする）", "この仕事は、何が起きたら始まりますか？")
    if not any(n.get("type") == "end" for n in nodes):
        add("error", "終了なし", None, "終了がない", "どうなったら、この仕事は終わりですか？")
    seen, stack = set(), list(starts)
    while stack:
        i = stack.pop()
        if i not in seen:
            seen.add(i)
            stack += [e["to"] for e in outs[i]]

    text = norm(transcript)
    for n in nodes:
        i, t, label = n["id"], n.get("type"), n.get("label", "")
        if t not in ("start", "action", "decision", "end"):
            add("error", "種類", i, f"type が不正: {t}")
        elif actors.get(n.get("actor")) == "担当者不明":
            add("warn", "担当者不明", i, f"「{label}」を誰がするか不明", f"「{label}」は、どなたがされていますか？")
        if n.get("actor") not in actors:
            add("error", "担当者なし", i, f"「{label}」の担当者が決まっていない", f"「{label}」は、どなたがされていますか？")
        if starts and i not in seen:
            add("error", "たどり着けない", i, f"「{label}」に開始からつながらない", f"「{label}」は、何の後にしますか？")
        if t != "end" and not outs[i]:
            add("error", "行き止まり", i, f"「{label}」の次がない", f"「{label}」が終わったら、次は何が起きますか？")
        if n.get("status") not in ("confirmed", "inferred"):
            add("error", "確度なし", i, "status は confirmed か inferred")
        ev = n.get("evidence", "")
        if n.get("status") == "confirmed" and not ev:
            add("error", "根拠なし", i, f"「{label}」は確認済みなのに発言の引用がない")
        if ev and text and norm(ev) not in text:
            add("error", "引用が不一致", i, f"引用が文字起こしに見つからない: {ev[:40]}")
        if n.get("status") == "inferred":
            add("warn", "推測", i, f"「{label}」はAIの推測", f"直近の1件では、「{label}」のあたりは実際どう進みましたか？")
        if t == "decision":
            if len(outs[i]) < 2:
                add("error", "分岐が1つ", i, f"「{label}」の行き先が{len(outs[i])}つ", f"「{label}」で、そうでない場合はどうなりますか？")
            for e in outs[i]:
                if not e.get("condition"):
                    add("error", "条件なし", i, f"「{label}」→「{by[e['to']].get('label')}」に条件がない")
            if len(outs[i]) > 3:
                add("warn", "分岐が多い", i, f"「{label}」の行き先が{len(outs[i])}つある。図で線が重なるので、2段の分岐に分ける")
            if not n.get("criteria"):
                add("warn", "判断基準が不明", i, f"「{label}」の基準がない", f"直近の「{label}」では、何を見て決めましたか？")
        cond = [e for e in outs[i] if e.get("condition")]
        if t in ("start", "action") and len(outs[i]) > 1:
            if cond:
                add("warn", "分岐が抜けている", i, f"「{label}」から条件つきで分かれている。間に decision を置く（同時にする作業なら条件を消す）")
            else:
                add("warn", "並行の確認", i, f"「{label}」の後は、並行して進める形で描かれる（{'、'.join(by[e['to']].get('label', '') for e in outs[i])}）",
                    f"「{label}」の後は、両方をされますか？それとも、どちらか一方ですか？")
        if t == "action":
            if any(w in label for w in REVIEW) and not any(by[e["to"]].get("type") == "decision" for e in outs[i]):
                add("warn", "差し戻しなし", i, f"「{label}」の後にNGの場合がない", f"「{label}」で、そのまま通せなかった回はありましたか？その時どうしましたか？")
            miss = [k for k, f in (("使う物", "input"), ("できる物", "output"), ("道具・システム", "system")) if not n.get(f)]
            if miss:
                add("info", "項目の空き", i, f"「{label}」の{'・'.join(miss)}が不明", f"「{label}」のとき、何を開いて（見て）、何を残しますか？")
    for e in good:
        a, b = by[e["from"]], by[e["to"]]
        if a.get("actor") != b.get("actor") and a.get("type") != "start" and b.get("type") != "end" and not e.get("via"):
            add("info", "渡し方が不明", a["id"], f"「{a.get('label')}」→「{b.get('label')}」の渡し方が不明",
                f"「{a.get('label')}」の後、{actors.get(b.get('actor'), '次の方')}はどうやって気づきますか？")

        if e.get("status") == "inferred":
            add("info", "つながりが推測", a["id"], f"「{a.get('label')}」→「{b.get('label')}」のつながりは推測")
    ex = flow.get("exceptions", [])
    for x in ex:
        if not x.get("handling"):
            add("warn", "例外の対応が不明", x.get("node"), f"「{x.get('situation')}」のときの動きが不明", f"直近で「{x.get('situation')}」だった時、どうされましたか？")
        if x.get("evidence") and text and norm(x["evidence"]) not in text:
            add("error", "引用が不一致", x.get("node"), f"例外の引用が文字起こしに見つからない: {x['evidence'][:40]}")
    joined = " ".join(x.get("situation", "") for x in ex)
    for name, words, q in (
        ("担当者の不在", ["不在", "休み", "いない", "退職", "出張"], "担当の方がお休みだった時は、どうなりましたか？"),
        ("急ぎ", ["急ぎ", "緊急", "至急", "間に合わ", "期限", "締め"], "急ぎや、締め切りに間に合わなかった回はありましたか？"),
        ("間違い・やり直し", ["間違", "ミス", "不備", "差し戻", "やり直", "漏れ", "紛失"], "直近でやり直しになったのは、どんな時でしたか？")):
        if not any(w in joined for w in words):
            add("warn", "例外の聞き漏れ", None, f"「{name}」の話がまだ出ていない", q)
    for c in flow.get("contradictions", []):
        add("warn", "食い違い", c.get("node"), c.get("summary", ""), c.get("question", ""))
    for k, ln in enumerate(transcript.splitlines(), 1):     # 引用しなかった発言も拾う
        hit = [w for w in VAGUE if w in ln]
        if hit:
            add("info", "あいまいな言葉", None, f"{k}行目「{'・'.join(hit)}」: {ln.strip()[:60]}")
    order = {"error": 0, "warn": 1, "info": 2}
    return sorted(out, key=lambda r: order[r["level"]])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("flow")
    p.add_argument("--transcript", nargs="*", default=[])
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    flow = json.load(open(a.flow, encoding="utf-8"))
    res = check(flow, "\n".join(open(t, encoding="utf-8").read() for t in a.transcript))
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for r in res:
            print(f"[{r['level']}] {r['rule']} ({r['node'] or '全体'}) {r['message']}")
            if r["question_seed"]:
                print(f"    質問の種: {r['question_seed']}")
        n = {k: sum(r["level"] == k for r in res) for k in ("error", "warn", "info")}
        print(f"\nエラー {n['error']} / 注意 {n['warn']} / 参考 {n['info']}")
    sys.exit(1 if any(r["level"] == "error" for r in res) else 0)


if __name__ == "__main__":
    main()
