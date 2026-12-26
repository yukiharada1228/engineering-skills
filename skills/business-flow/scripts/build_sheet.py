#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["openpyxl==3.1.5", "pillow==11.3.0"]
# ///
"""業務フローJSONから、アクティビティ図つきのスプレッドシート（xlsx）を作る。

使い方: uv run build_sheet.py flow.json -o out.xlsx
1枚目に、例外までつないだUMLのアクティビティ図を画像で貼る（描くのは draw_uml.py）。
同じ画像を out.png にも書く。図は画像なので、直す時は flow.json を直して作り直す。
"""
import argparse, json, os
from openpyxl import Workbook
from openpyxl.drawing.image import Image
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.properties import PageSetupProperties
from draw_uml import draw

FONT = "Arial"
NAVY = "1F3864"


def fill(c):
    return PatternFill("solid", fgColor=c)


def main_path(flow):
    """本筋の作業と線。"main": true の線、なければ nodes で先に書かれた行き先へ進む。"""
    nodes, edges = flow["nodes"], flow["edges"]
    pos = {n["id"]: k for k, n in enumerate(nodes)}
    path, on = [next(n["id"] for n in nodes if n["type"] == "start")], set()
    while True:
        c = [k for k, e in enumerate(edges) if e["from"] == path[-1] and e["to"] not in path]
        if not c:
            return path, on
        k = min(c, key=lambda k: (not edges[k].get("main"), pos[edges[k]["to"]]))
        path.append(edges[k]["to"]); on.add(k)


def numbers(flow, path):
    """本筋から順に番号を振り、残りは開始からの近さの順に続ける。"""
    order, queue = list(path), list(path)
    while queue:
        i = queue.pop(0)
        for e in flow["edges"]:
            if e["from"] == i and e["to"] not in order:
                order.append(e["to"]); queue.insert(0, e["to"])
    order += [n["id"] for n in flow["nodes"] if n["id"] not in order]
    return {i: k for k, i in enumerate(order, 1)}


def diagram(wb, flow, png):
    """図を画像で描き、1枚目のシートに貼る。"""
    path, on = main_path(flow)
    no = numbers(flow, path)
    width, height, notes = draw(flow, no, on, png)
    ws = wb.active; ws.title = "アクティビティ図"
    ws.sheet_view.showGridLines = False
    im = Image(png); im.width, im.height = width, height
    ws.add_image(im, "A1")
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    by = {n["id"]: n for n in flow["nodes"]}
    if by[path[-1]]["type"] != "end":
        notes.append(f"本筋が終了まで届いていない（{by[path[-1]]['label']} で止まる）")
    return no, notes


def table(ws, title, head, widths, data):
    ws["A1"] = title
    ws["A1"].font = Font(name=FONT, size=14, bold=True)
    thin = Side(style="thin", color="D9D9D9")
    for c, (h, w) in enumerate(zip(head, widths), 1):
        x = ws.cell(3, c, h)
        x.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
        x.fill = fill(NAVY)
        x.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[L(c)].width = w
    for r, vals in enumerate(data, 4):
        for c, v in enumerate(vals, 1):
            x = ws.cell(r, c, v)
            if isinstance(v, str) and v[:1] in "=+-@":     # 発言の文字を数式として動かさない
                x.data_type = "s"; x.quotePrefix = True
            x.font = Font(name=FONT, size=10)
            x.alignment = Alignment(vertical="top", wrap_text=True)
            x.border = Border(bottom=thin)
        n = max([1] + [1 + int(len(str(v)) * 1.9 // w) for v, w in zip(vals, widths) if v])
        ws.row_dimensions[r].height = 14 * n + 6
    ws.freeze_panes = "A4"
    ws.sheet_view.showGridLines = False


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("flow"); p.add_argument("-o", "--out", required=True)
    a = p.parse_args()
    flow = json.load(open(a.flow, encoding="utf-8"))
    wb = Workbook()
    png = os.path.splitext(a.out)[0] + ".png"
    no, notes = diagram(wb, flow, png)
    name = {x["id"]: x["name"] for x in flow["actors"]}
    st = lambda x: "確認済み" if x.get("status") == "confirmed" else "推測"
    ref = lambda x: no.get(x.get("node"), "")
    ns = sorted((n for n in flow["nodes"] if n["type"] in ("action", "decision")), key=lambda n: no[n["id"]])
    table(wb.create_sheet("作業一覧"), "作業一覧",
          ["番号", "担当", "作業", "使う物", "できる物", "道具・システム", "時間・頻度", "困りごと", "確度", "根拠になった発言"],
          [6, 14, 26, 20, 20, 20, 16, 26, 10, 44],
          [[no[n["id"]], name[n["actor"]], n["label"], n.get("input", ""), n.get("output", ""), n.get("system", ""),
            n.get("time", ""), n.get("pain", ""), st(n), n.get("evidence", "")] for n in ns])
    table(wb.create_sheet("例外と判断基準"), "例外と判断基準",
          ["種類", "番号", "場面・判断", "動き・基準", "確度", "根拠になった発言"], [10, 6, 34, 44, 10, 44],
          [["判断", no[n["id"]], n["label"], n.get("criteria") or "未確認", st(n), n.get("evidence", "")] for n in ns if n["type"] == "decision"]
          + [["例外", ref(x), x["situation"], x.get("handling") or "未確認", st(x), x.get("evidence", "")] for x in flow.get("exceptions", [])]
          + [["食い違い", ref(x), x["summary"], "未確認", "要確認", x.get("evidence", "")] for x in flow.get("contradictions", [])])
    qs = sorted((q for q in flow.get("questions", []) if not q.get("answer")), key=lambda q: q.get("priority", 99))
    table(wb.create_sheet("未確認リスト"), "未確認リスト（上から順に聞く）",
          ["順番", "番号", "そのまま読む質問", "聞く相手", "聞く理由", "回答"], [6, 6, 56, 18, 44, 44],
          [[k, ref(q), q["question"], q.get("ask", ""), q.get("why", ""), q.get("answer", "")] for k, q in enumerate(qs, 1)])
    done = [q for q in flow.get("questions", []) if q.get("answer")]
    if done:
        table(wb.create_sheet("回答済み"), "回答済みの質問", ["番号", "質問", "答えた人", "回答"], [6, 56, 18, 60],
              [[ref(q), q["question"], q.get("ask", ""), q["answer"]] for q in done])
    wb.save(a.out)
    print(f"作成: {a.out}（作業 {len(ns)} / 質問 {len(qs)}）")
    print(f"図の画像: {png}")
    for x in notes:
        print(f"注意: {x}")


if __name__ == "__main__":
    main()
