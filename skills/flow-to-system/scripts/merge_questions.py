#!/usr/bin/env python3
"""新しい質問を flow.json の questions に足し、別のファイルに書く。
使い方: python3 merge_questions.py events.json --flow flow.json -o flow_4.json"""
import argparse, json, os, sys
from check_events import check

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("events"); p.add_argument("--flow", required=True); p.add_argument("-o", required=True)
a = p.parse_args()
if os.path.exists(a.o):
    sys.exit(f"{a.o} は既にある。別の名前にする")
ev, flow = (json.load(open(f, encoding="utf-8")) for f in (a.events, a.flow))
if any(r[0] == "error" for r in check(ev, flow)):
    sys.exit("エラーが残っている。先に check_events.py で直す")
done = [q for q in flow["questions"] if q.get("answer")]
todo = sorted((q for q in flow["questions"] if not q.get("answer")), key=lambda q: q["priority"])
for h in sorted((h for h in ev["hotspots"] if h["kind"] == "ask"), key=lambda h: h["priority"]):
    todo.insert(h["priority"] - 1, {"node": h["node"], "priority": 0, "question": h["question"],
                                    "ask": h["ask"], "why": h["why"], "answer": ""})
for k, q in enumerate(todo, 1):
    q["priority"] = k
flow["questions"] = done + todo
with open(a.o, "w", encoding="utf-8") as f:
    json.dump(flow, f, ensure_ascii=False, indent=1)
print(f"{a.o}: 未回答 {len(todo)}問")
