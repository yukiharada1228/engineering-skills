#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["openpyxl==3.1.5"]
# ///
"""events.json から社内用のシート（xlsx）を作る。
使い方: uv run build_events.py events.json --flow flow.json -o out.xlsx"""
import argparse, json, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from check_events import check, needs_check

ROWS = [("担当", "FFF2A8"), ("見る情報", "C6E0B4"), ("すること（コマンド）", "9DC3E6"), ("まとまり（集約）", "FFE699"),
        ("起きたこと（イベント）", "F8B26A"), ("次の動き（ポリシー）", "D9C3E8"), ("未解決（ホットスポット）", "F4A6B7")]
KIND = {"ask": "新しい質問", "covered": "前からある質問（未回答）", "decide": "社内で決める", "later": "次回以降"}
BY = {"rule": "決まり", "human": "人が判断"}
thin = Side(style="thin", color="FFFFFF")


def put(ws, r, c, v, color=None, bold=False, size=10, fg="222222", wrap=True):
    x = ws.cell(r, c, v)
    x.font = Font(name="Arial", size=size, bold=bold, color=fg)
    x.alignment = Alignment(wrap_text=wrap, vertical="center" if color else "top")
    if color:
        x.fill = PatternFill("solid", fgColor=color)
        x.border = Border(thin, thin, thin, thin)
    return x


def lines(text, width):
    return sum(max(1, -(-len(t) // width)) for t in str(text or "").split("\n"))


def table(wb, name, heads, widths, rows):
    ws = wb.create_sheet(name)
    for c, (h, w) in enumerate(zip(heads, widths), 1):
        put(ws, 1, c, h, "1F3864", True, fg="FFFFFF")
        ws.column_dimensions[L(c)].width = w
    for r, row in enumerate(rows, 2):
        for c, v in enumerate(row, 1):
            put(ws, r, c, v)
        ws.row_dimensions[r].height = 6 + 14 * max(lines(v, w / 2) for v, w in zip(row, widths))
    ws.freeze_panes = "A2"
    page(ws)


def page(ws):
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation, ws.page_setup.paperSize = "landscape", 8
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def glossary(wb, ev):
    state = {"split": "意味が割れている", "check": "要確認", "agreed": "合意済み"}
    rank = ["split", "check", "agreed"]
    if ev.get("terms"):
        table(wb, "用語集", ["用語", "状態", "意味", "人や場面による使い方（発言）", "使わない言葉", "確かめる質問", "メモ", "コードでの名前"],
              [20, 16, 36, 56, 18, 44, 40, 16],
              [[t["term"] + ("\n（こちらで付けた名前）" if t.get("coined") else ""), state[t["status"]], t.get("meaning") or "未決定",
                "\n".join(f"{u['who']}: {u['means']}" + (f"「{u['evidence'].strip('「」')}」" if u.get("evidence") else "") for u in t.get("uses", [])),
                "、".join(t.get("avoid", [])), "" if t["status"] == "agreed" else t.get("question") or "質問なし", t.get("note", ""), t.get("code", "")]
               for t in sorted(ev["terms"], key=lambda t: rank.index(t["status"]))])


def guessed_order(s, flow):
    """この作業へ入ってくる線が推測なら、起きる順番も推測。"""
    own = set(s["from"])
    return any(e.get("status") == "inferred" and e["to"] in own and e["from"] not in own for e in flow["edges"])


def build(ev, flow, out):
    nodes = {n["id"]: n for n in flow["nodes"]}
    actor = {a["id"]: a["name"] for a in flow["actors"]}
    agg = {a["id"]: a["name"] for a in ev["aggregates"]}
    step = {s["id"]: s for s in ev["steps"]}
    wb = Workbook()
    ws = wb.active
    ws.title = "下書き"
    ws.column_dimensions["A"].width = 16
    put(ws, 1, 1, f"{ev['title']}：設計の下書き【社内用】", bold=True, size=14, wrap=False)
    put(ws, 2, 1, "今の業務を写したもので、作るシステムの設計ではありません。「要確認」は中身が推測を含む所、「順番は推測」は前とのつながりが推測の所です。", wrap=False)
    r = 4
    for sc in ev["scenes"]:
        ss = [s for s in ev["steps"] if s["scene"] == sc["id"]]
        put(ws, r, 1, sc["name"], bold=True, size=12, wrap=False)
        r += 1
        cells = []
        for s in ss:
            pol = [f"{p['if']}\n→ {step[p['then']]['event']}（{BY[p['by']]}）" for p in ev["policies"] if p["after"] == s["id"]]
            hot = [f"{h['id']} {h['summary']}" for h in ev["hotspots"] if h["at"] == s["id"]]
            cells.append([actor[s["actor"]], s.get("read", ""), s["command"], agg[s["aggregate"]],
                          s["event"] + ("\n（要確認）" if needs_check(s, nodes) else "") + ("\n（順番は推測）" if guessed_order(s, flow) else ""),
                          "\n".join(pol), "\n".join(hot)])
        for k, (name, color) in enumerate(ROWS):
            put(ws, r + k, 1, name, "EDEDED", True, 9)
            for c, col in enumerate(cells, 2):
                ws.column_dimensions[L(c)].width = 21
                if col[k]:
                    put(ws, r + k, c, col[k], color, k == 4)
            ws.row_dimensions[r + k].height = 10 + 14 * max(lines(c[k], 9.5) for c in cells)
        r += len(ROWS) + 1
    ws.freeze_panes = "B4"
    page(ws)
    glossary(wb, ev)

    order = {"ask": 0, "covered": 1, "decide": 2, "later": 3}
    table(wb, "未解決", ["番号", "扱い", "場所", "何が決まっていないか", "お客さんへの質問", "聞く相手"], [7, 20, 26, 48, 56, 22],
          [[h["id"], KIND[h["kind"]], step[h["at"]]["event"], h["summary"], h.get("question") or h.get("covered_by", ""),
            h.get("ask") or next((q["ask"] for q in flow["questions"] if q["question"] == h.get("covered_by")), "")]
           for h in sorted(ev["hotspots"], key=lambda h: order[h["kind"]])])
    table(wb, "まとまり", ["名前（候補）", "何を表すか", "今はどこに残っているか", "起きること"], [20, 40, 44, 60],
          [[a["name"], a["means"], a.get("now", ""), " / ".join(s["event"] for s in ev["steps"] if s["aggregate"] == a["id"])]
           for a in ev["aggregates"]])
    rows = []
    for x in ev["steps"] + ev["policies"]:
        name = x.get("event") or f"{x['if']} → {step[x['then']]['event']}"
        for n in x["from"]:
            rows.append([name, "要確認" if needs_check(x, nodes) else "発言あり", nodes[n]["label"], nodes[n].get("evidence", "")])
    rows += [["（入れていない）", "", nodes[s["node"]]["label"], s["reason"]] for s in ev.get("skipped", [])]
    table(wb, "発言との対応", ["下書き", "確度", "元の作業", "発言（入れていない時は理由）"], [44, 11, 28, 80], rows)
    wb.save(out)
    n = sum(needs_check(s, nodes) for s in ev["steps"])
    print(f"{out}: イベント {len(ev['steps'])}（中身が要確認 {n}、順番が推測 {sum(guessed_order(s, flow) for s in ev['steps'])}）/ ポリシー {len(ev['policies'])} / 未解決 {len(ev['hotspots'])}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("events"); p.add_argument("--flow", required=True); p.add_argument("-o", required=True)
    a = p.parse_args()
    ev, flow = (json.load(open(f, encoding="utf-8")) for f in (a.events, a.flow))
    if any(r[0] == "error" for r in check(ev, flow)):
        sys.exit("エラーが残っている。先に check_events.py で直す")
    if ev["steps"]:
        build(ev, flow, a.o)
    else:
        wb = Workbook()
        glossary(wb, ev)
        wb.remove(wb.worksheets[0])
        wb.save(a.o)
        print(f"{a.o}: 用語 {len(ev['terms'])}")
