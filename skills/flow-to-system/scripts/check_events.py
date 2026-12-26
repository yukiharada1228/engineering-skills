#!/usr/bin/env python3
"""events.json を flow.json と照らして点検する。終了コード 1 = エラーあり。
使い方: python3 check_events.py events.json --flow flow.json"""
import argparse, json, re, sys

JARGON = ["イベント", "コマンド", "集約", "ポリシー", "ホットスポット", "リードモデル", "アクター", "ドメイン",
          "API", "テーブル", "データベース", "マスタ", "ステータス", "トリガー", "システム化", "要件"]
MAX_OPEN = 15


def needs_check(item, nodes):
    """元の作業に1つでも推測があれば要確認。"""
    return item.get("status") == "inferred" or any(nodes[i].get("status") != "confirmed" for i in item.get("from", []) if i in nodes)


def check(ev, flow):
    out = []
    err = lambda r, m: out.append(("error", r, m))
    warn = lambda r, m: out.append(("warn", r, m))
    only_terms = "steps" not in ev                       # 用語集だけの時
    for k in ("scenes", "aggregates", "steps", "policies", "hotspots", "skipped"):
        ev.setdefault(k, [])
    nodes = {n["id"]: n for n in flow["nodes"]}
    actors = {a["id"] for a in flow["actors"]}
    scenes = {s["id"] for s in ev["scenes"]}
    aggs = {a["id"] for a in ev["aggregates"]}
    steps = {s["id"]: s for s in ev["steps"]}
    every = ev["steps"] + ev["policies"] + ev["hotspots"]
    ids = [x["id"] for x in every]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        err("id重複", i)

    used = set()
    for x in ev["steps"] + ev["policies"]:
        if not x.get("from"):
            err("出どころなし", f"{x['id']} に元の作業（from）がない")
        for n in x.get("from", []):
            used.add(n)
            if n not in nodes:
                err("出どころ不明", f"{x['id']} の {n} は flow.json にない")
    for s in ev.get("skipped", []):
        used.add(s["node"])
        if not s.get("reason"):
            err("理由なし", f"{s['node']} を外した理由がない")
    for n in nodes.values():
        if n["id"] not in used and not only_terms:
            err("変換もれ", f"{n['id']}「{n['label']}」がどこにも入っていない")

    for s in ev["steps"]:
        if s.get("scene") not in scenes:
            err("シーン", f"{s['id']} の scene が不正")
        if s.get("actor") not in actors:
            err("担当者", f"{s['id']} の actor が flow.json にない")
        if s.get("aggregate") not in aggs:
            err("集約", f"{s['id']} の aggregate が不正")
        if not re.search(r"[ただ]$", s.get("event", "")):
            err("過去形でない", f"{s['id']}「{s.get('event')}」")
        if not s.get("command"):
            err("コマンドなし", s["id"])
        own = {nodes[n]["actor"] for n in s.get("from", []) if n in nodes}
        if own and s.get("actor") not in own:
            warn("担当者の違い", f"{s['id']} の担当が、元の作業と違う")
    for p in ev["policies"]:
        if p.get("by") not in ("rule", "human"):
            err("決め方", f"{p['id']} の by は rule か human")
        for k in ("after", "then"):
            if p.get(k) not in steps:
                err("つなぎ先なし", f"{p['id']} の {k} が不正")
    for a in ev["aggregates"]:
        if not any(s.get("aggregate") == a["id"] for s in ev["steps"]):
            warn("使われない集約", a["name"])

    qs = flow.get("questions", [])
    known = {q["question"] for q in qs}
    new = 0
    for h in ev["hotspots"]:
        if h.get("at") not in steps:
            err("場所なし", f"{h['id']} の at が不正")
        k = h.get("kind")
        if k == "ask":
            new += 1
            miss = [f for f in ("question", "ask", "why", "node", "priority") if not h.get(f)]
            if miss:
                err("質問の項目", f"{h['id']} に {'・'.join(miss)} がない")
            q = h.get("question", "")
            if h.get("node") and h["node"] not in nodes:
                err("つなぎ先なし", f"{h['id']} の node が不正")
            bad = [w for w in JARGON if w in q + h.get("ask", "")]
            if bad:
                err("専門用語", f"{h['id']} の質問に {'・'.join(bad)}")
            if q in known:
                err("質問の重複", f"{h['id']} は既に questions にある")
            if q.count("？") != 1:
                warn("1問1文でない", f"{h['id']}「{q}」")
        elif k == "covered":
            if h.get("covered_by") not in known:
                err("既存の質問なし", f"{h['id']} の covered_by が questions と一致しない")
        elif k not in ("decide", "later"):
            err("種類", f"{h['id']} の kind が不正")
    left = sum(not q.get("answer") for q in qs)
    if left + new > MAX_OPEN:
        err("質問が多い", f"未回答 {left} + 新規 {new} = {left + new}（{MAX_OPEN}まで）")
    terms = ev.get("terms", [])
    if not terms:
        warn("用語集なし", "terms がない")
    quotes = [x["evidence"] for k in ("nodes", "exceptions", "contradictions") for x in flow.get(k, []) if x.get("evidence")]
    asked = known | {h.get("question") for h in ev["hotspots"] if h.get("kind") == "ask"}
    names = [t["term"] for t in terms]
    for n in sorted({n for n in names if names.count(n) > 1}):
        err("用語の重複", n)
    for a in ev["aggregates"]:
        if terms and a["name"] not in names:
            err("用語もれ", f"まとまり「{a['name']}」が用語集にない")
    for t in terms:
        n, st, uses = t["term"], t.get("status"), t.get("uses", [])
        if st not in ("split", "check", "agreed"):
            err("用語の状態", f"「{n}」の status が不正")
        if st == "split" and len(uses) < 2:
            err("割れ方が不明", f"「{n}」の uses が2つない")
        if st == "split":
            forms = [n, *t.get("said_as", [])]
            for u in uses:
                if u.get("evidence") and not any(w in u["evidence"] for w in forms) and not t.get("answer_to"):
                    err("別の言葉", f"「{n}」の引用にその言葉がない。別の用語にする: {u['evidence']}")
        if st != "split" and not t.get("meaning"):
            err("意味なし", f"「{n}」の meaning がない")
        if st == "split" and t.get("meaning"):
            err("勝手な統一", f"「{n}」は意味が割れているのに meaning が書いてある")
        if st == "agreed" and not t.get("agreed_by"):
            err("合意の根拠なし", f"「{n}」を誰が確かめたか（agreed_by）がない")
        if t.get("code") and st != "agreed":
            err("コード名が早い", f"「{n}」は合意前なのに code がある")
        if t.get("question") and t["question"] not in asked:
            err("用語の質問", f"「{n}」の question が questions にない")
        if st == "split" and not t.get("question") and not t.get("note"):
            warn("割れたまま", f"「{n}」に質問も、分ける案もない")
        for i in t.get("from", []):
            if i not in nodes:
                err("出どころ不明", f"用語「{n}」の {i} は flow.json にない")
        for u in uses:
            if u.get("evidence") and not any(u["evidence"] in q for q in quotes):
                err("引用が不一致", f"用語「{n}」: {u['evidence']}")
        if not t.get("coined") and not any(w in q for q in quotes for w in [n, *t.get("said_as", [])]):
            err("現場の言葉でない", f"「{n}」は発言にない。こちらで付けた名前なら coined を付ける")
        for w in t.get("avoid", []):
            for s in ev["steps"]:
                if w in (s.get("command"), s.get("event")):
                    err("使わない言葉", f"{s['id']} が「{w}」を使っている（→「{n}」）")
            if any(w == a["name"] for a in ev["aggregates"]):
                err("使わない言葉", f"まとまりの名前が「{w}」")
    rule = [h for h in ev["hotspots"] if h.get("lens") == "rule"]
    if not rule and any(p.get("by") == "human" for p in ev["policies"]):
        warn("決まりを見ていない", "人の判断で進む所があるのに、決まりとの違いを見たホットスポットがない")
    for h in rule:
        if h.get("kind") == "ask" and "個別" not in h.get("ask", ""):
            warn("個別でない", f"{h['id']} は決まりの話なので、1人ずつ聞く")
        if any(w in h.get("question", "") for w in ("守", "省", "違反", "破")):
            warn("責める聞き方", f"{h['id']}「{h['question']}」")
    at = {h.get("at") for h in ev["hotspots"]}
    for s in ev["steps"]:
        if needs_check(s, nodes) and s["id"] not in at:
            warn("要確認に印なし", f"{s['id']}「{s['event']}」は推測を含むが、ホットスポットがない")
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("events"); p.add_argument("--flow", required=True)
    a = p.parse_args()
    res = check(json.load(open(a.events, encoding="utf-8")), json.load(open(a.flow, encoding="utf-8")))
    for r in sorted(res):
        print(f"[{r[0]}] {r[1]}: {r[2]}")
    n = sum(r[0] == "error" for r in res)
    print(f"エラー {n} / 注意 {len(res) - n}")
    sys.exit(bool(n))
