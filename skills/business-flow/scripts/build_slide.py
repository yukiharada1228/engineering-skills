#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["openpyxl==3.1.5", "pillow==11.3.0", "python-pptx==1.0.2"]
# ///
"""業務フローJSONから、図形を1つずつ動かせるアクティビティ図のスライド（pptx）を作る。

使い方: uv run build_slide.py flow.json -o out.pptx
配置は画像の図と同じ。矢印は箱の接続点につなぐ。Googleスライドに取り込んで使う。
"""
import argparse, json
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Emu, Pt
from build_sheet import main_path, numbers
from draw_uml import G, GRAY, INK, NAVY, SIZE, compose, corners, font

PX = 9525
FONT = "Noto Sans JP"


def rgb(c):
    return RGBColor.from_string(c.lstrip("#"))


def shape(sl, kind, x, y, w, h, fill=None, line=INK, width=1.2, name=""):
    s = sl.shapes.add_shape(kind, *(Emu(round(v * PX)) for v in (x, y, w, h)))
    style = s._element.find(qn("p:style"))
    if style is not None:
        s._element.remove(style)
    s.fill.solid() if fill else s.fill.background()
    if fill:
        s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line); s.line.width = Pt(width)
    else:
        s.line.fill.background()
    if name:
        s.name = name
    return s


def write(s, lines, size, color="#111111", bold=False, align=PP_ALIGN.CENTER, wrap=True):
    """lines は (文字, 大きさ, 色) か文字だけ。大きさは画像の図と同じピクセル数。"""
    t = s.text_frame
    t.margin_left = t.margin_right = t.margin_top = t.margin_bottom = 0
    t.word_wrap = wrap; t.vertical_anchor = MSO_ANCHOR.MIDDLE
    for k, l in enumerate(lines):
        l = l if isinstance(l, tuple) else (l, size, color)
        p = t.paragraphs[0] if k == 0 else t.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = l[0]
        r.font.size = Pt(round(l[1] * 0.75, 1)); r.font.color.rgb = rgb(l[2]); r.font.bold = bold; r.font.name = FONT
        r._r.get_or_add_rPr().append(parse_xml(f'<a:ea {nsdecls("a")} typeface="{FONT}"/>'))


def site(n, p):
    """線の端が、図形の何番の接続点にあたるか。横棒の途中など、点がない所は None。"""
    w, h = SIZE[n["type"]]
    k = {(0, -h): 0, (-w, 0): 1, (0, h): 2, (w, 0): 3}.get((p[0] - n["x"], p[1] - n["y"]))
    if n["type"] in ("fork", "join"):
        return None
    return k * 2 if k is not None and n["type"] in ("start", "end", "stop") else k


def connect(sl, path, color, a, b, name):
    """格子の道を、折れ線のコネクタ1本にする。a, b は (図形, 接続点)。"""
    c = [(x * G, y * G) for x, y in corners(path)]
    (sx, sy), (ex, ey) = c[0], c[-1]
    flat = c[1][1] == sy                                    # 横向きに出る
    bends = len(c) - 2
    along, across = (ex - sx, ey - sy) if flat else (ey - sy, ex - sx)
    kind = {0: "straightConnector1"}.get(bends, f"bentConnector{bends + 1}")
    if bends > 4 or (bends > 1 and not along) or (bends > 2 and not across):
        f = sl.shapes.build_freeform(*(round(v * PX) for v in c[0]))
        f.add_line_segments([(round(x * PX), round(y * PX)) for x, y in c[1:]], close=False)
        s = f.convert_to_shape(); s.fill.background()
        el = s._element
        a = b = (None, None)
    else:
        s = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, 0, 0, 0, 0)
        el = s._element
    style = el.find(qn("p:style"))
    if style is not None:
        el.remove(style)
    if el.tag == qn("p:cxnSp"):
        x = el.spPr.find(qn("a:xfrm"))
        for k in ("rot", "flipH", "flipV"):
            x.attrib.pop(k, None)
        w, h = abs(ex - sx), abs(ey - sy)
        if flat or bends == 0:
            fh, fv = ex < sx, ey < sy
        else:                                               # 縦向きに出る線は、横向きの形を90度回して使う
            x.set("rot", "5400000")
            w, h = h, w
            fh, fv = ey < sy, ex > sx
        if fh: x.set("flipH", "1")
        if fv: x.set("flipV", "1")
        cx, cy = (sx + ex) / 2, (sy + ey) / 2
        x.find(qn("a:off")).set("x", str(round((cx - w / 2) * PX))); x.find(qn("a:off")).set("y", str(round((cy - h / 2) * PX)))
        x.find(qn("a:ext")).set("cx", str(round(w * PX))); x.find(qn("a:ext")).set("cy", str(round(h * PX)))
        adj = []
        for k in range(1, bends):
            i = 0 if (k % 2 == 1) == flat else 1            # 奇数番目の曲がりは進む向き、偶数番目は横切る向きの位置
            base, total = ((sx, sy)[i], (ex - sx, ey - sy)[i])
            adj.append(round((c[k][i] - base) / total * 100000))
        geom = el.spPr.find(qn("a:prstGeom")); geom.set("prst", kind)
        av = geom.find(qn("a:avLst"))
        if av is None:
            av = parse_xml(f'<a:avLst {nsdecls("a")}/>'); geom.append(av)
        for k, v in enumerate(adj, 1):
            av.append(parse_xml(f'<a:gd {nsdecls("a")} name="adj{k}" fmla="val {v}"/>'))
        prop = el.find(qn("p:nvCxnSpPr")).find(qn("p:cNvCxnSpPr"))
        for tag, (t, k) in (("stCxn", a), ("endCxn", b)):
            if k is not None:
                prop.append(parse_xml(f'<a:{tag} {nsdecls("a")} id="{t.shape_id}" idx="{k}"/>'))
    s.line.color.rgb = rgb(color); s.line.width = Pt(1.2); s.name = name
    s.line._get_or_add_ln().append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="arrow" w="med" len="med"/>'))


def build(flow, out):
    path, on = main_path(flow)
    no = numbers(flow, path)
    c = compose(flow, no, on)
    nodes, x0, bottom = c["nodes"], c["x0"], c["bottom"]
    pr = Presentation()
    pr.slide_width, pr.slide_height = Emu(c["W"] * PX), Emu(c["H"] * PX)
    sl = pr.slides.add_slide(pr.slide_layouts[6])

    def label(x, y, w, h, s, size, color="#111111", bold=False, align=PP_ALIGN.LEFT, name=""):
        t = sl.shapes.add_textbox(*(Emu(round(v * PX)) for v in (x, y, w, h)))
        write(t, [s], size, color, bold, align, wrap=False)
        t.name = name or s
    label(G, 12, c["W"] - 2 * G, 28, c["title"], 20, bold=True, name="題名")
    label(G, 46, c["W"] - 2 * G, 20, c["legend"], 13, "#444444", name="凡例")
    who = {a["id"]: a["name"] for a in flow["actors"]}
    for a, b in zip(c["lanes"], c["lanes"][1:] + [None]):
        l, w, t = x0[a] * G, (x0[b] - x0[a]) * G, 7 * G
        shape(sl, MSO_SHAPE.RECTANGLE, l, t, w, bottom * G - t, None, "#999999", 0.75, f"レーン枠: {who[a]}")
        write(shape(sl, MSO_SHAPE.RECTANGLE, l, t, w, 34, NAVY, "#999999", 0.75, f"担当者: {who[a]}"), [who[a]], 15, "#FFFFFF", True)
    made = {}
    for i, n in nodes.items():
        x, y, t = n["x"] * G, n["y"] * G, n["type"]
        w, h = (v * G for v in SIZE[t])
        paint = "#E6E6E6" if n["inf"] else "#DCEAF7"
        name = f"{no[i]}. {n['label']}" if n["label"] else {"merge": "合流", "decision": "分岐", "fork": "並行の始まり", "join": "待ち合わせ"}[t]
        if t == "action":
            s = shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, x - w, y - h, 2 * w, 2 * h, paint, name=name)
            s.adjustments[0] = 0.33
            size = next((z for z in (13, 12, 11) if font(z).getlength(name) <= 2 * w - 20), 11)
            write(s, [name] + ([("（推測）", 11, "#555555")] if n["inf"] else []), size)
        elif t in ("decision", "merge"):
            s = shape(sl, MSO_SHAPE.DIAMOND, x - w, y - h, 2 * w, 2 * h, paint if n["label"] else "#FFFFFF", name=name)
            if n["label"]:
                write(s, [str(no[i])], 12, wrap=False)
        elif t in ("fork", "join"):
            s = shape(sl, MSO_SHAPE.RECTANGLE, x - w, y - 3, 2 * w, 6, INK, None, name=name)
        elif t == "end":                                     # 二重丸は、2つの丸をグループにする
            g = sl.shapes.add_group_shape(); g.name = name
            class In: shapes = g.shapes
            s = shape(In, MSO_SHAPE.OVAL, x - 12, y - 12, 24, 24, "#FFFFFF", "#111111", name="終了の外の丸")
            shape(In, MSO_SHAPE.OVAL, x - 7, y - 7, 14, 14, "#111111", None, name="終了の中の丸")
        else:
            s = shape(sl, MSO_SHAPE.OVAL if t == "start" else MSO_SHAPE.FLOWCHART_SUMMING_JUNCTION, x - 12, y - 12, 24, 24,
                      "#111111" if t == "start" else "#FFFFFF", "#111111", name=name)
        made[i] = s
    for e in sorted(c["edges"], key=lambda e: not e["inf"]):
        a, b = nodes[e["from"]], nodes[e["to"]]
        connect(sl, e["path"], GRAY if e["inf"] else INK, (made[a["id"]], site(a, e["path"][0])), (made[b["id"]], site(b, e["path"][-1])),
                f"線: {made[a['id']].name} → {made[b['id']].name}")
    f = font(12)
    for x, y, s, color in c["texts"]:
        label(x, y - 8, f.getlength(s) + 6, 16, s, 12, color)
    pr.save(out)
    return c, len(sl.shapes)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("flow"); p.add_argument("-o", "--out", required=True)
    a = p.parse_args()
    c, n = build(json.load(open(a.flow, encoding="utf-8")), a.out)
    print(f"作成: {a.out}（図形 {n} 個）")
    for x in c["notes"]:
        print(f"注意: {x}")


if __name__ == "__main__":
    main()
