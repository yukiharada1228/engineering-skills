"""flow.json をUMLのアクティビティ図（PNG）にする。build_sheet.py から使う。

開始●・終了◎・角丸の作業・ひし形の分岐と合流・太い横棒（並行して進める）・[条件]・担当者のレーンで描く。
合流、並行、「作業から直接の条件分かれ」は flow.json に書かれていないので、ここで記号を補う。
座標は G ピクセルの格子。線は格子の上を、交差・重なり・曲がりが少ない道を探して引く。
"""
import heapq, os
from collections import defaultdict
from PIL import Image, ImageDraw, ImageFont

G = 12                       # 格子1つのピクセル数
COL, ROW, PAD, TOP = 22, 8, 3, 11
SIZE = {"action": (8, 2), "decision": (3, 2), "merge": (2, 1), "start": (1, 1), "end": (1, 1), "stop": (1, 1), "fork": (6, 0), "join": (6, 0)}
DIRS = {"D": (0, 1), "U": (0, -1), "R": (1, 0), "L": (-1, 0)}
INK, GRAY, NAVY = "#1F2A44", "#8C8C8C", "#1F3864"
MAX_PIXELS = 8_000_000       # 大きすぎる画像はスプレッドシートに取り込めないおそれがある
FONTS = [("/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc", "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc"),
         ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"),
         ("C:/Windows/Fonts/meiryo.ttc", "C:/Windows/Fonts/meiryob.ttc")]


def font(size, bold=False):
    for pair in FONTS:
        if os.path.exists(pair[bold]):
            return ImageFont.truetype(pair[bold], size)
    raise SystemExit("日本語のフォントが見つからない。draw_uml.py の FONTS に、この端末のフォントを足す")


def back_edges(ids, edges):
    out, state, back = defaultdict(list), {}, set()
    for k, e in enumerate(edges):
        out[e["from"]].append(k)

    def visit(i):
        state[i] = 1
        for k in sorted(out[i], key=lambda k: not edges[k]["main"]):
            t = edges[k]["to"]
            if state.get(t) == 1:
                back.add(k)
            elif t not in state:
                visit(t)
        state[i] = 2
    for i in ids:
        if i not in state:
            visit(i)
    return back


def to_uml(flow, main_edges, notes):
    """flow.json の作業と線に、UMLで必要な記号（合流・並行・分岐）を補う。"""
    nodes = {n["id"]: {"id": n["id"], "type": n["type"], "actor": n["actor"], "label": n["label"],
                       "inf": n.get("status") == "inferred"} for n in flow["nodes"]}
    start = next(i for i, n in nodes.items() if n["type"] == "start")
    nodes = {start: nodes[start], **nodes}
    edges = [{"from": e["from"], "to": e["to"], "guard": e.get("condition", ""), "via": e.get("via", ""),
              "inf": e.get("status") == "inferred", "main": k in main_edges} for k, e in enumerate(flow["edges"])]

    def add(kind, near):
        i = f"_{kind}{len(nodes)}"
        nodes[i] = {"id": i, "type": kind, "actor": nodes[near]["actor"], "label": "", "inf": False}
        return i

    def link(a, b, guard="", main=True, inf=False):
        edges.append({"from": a, "to": b, "guard": guard, "via": "", "inf": inf, "main": main})

    for i in list(nodes):
        outs = [e for e in edges if e["from"] == i]
        if nodes[i]["type"] == "decision" or len(outs) < 2:
            continue
        cond, plain, src = [e for e in outs if e["guard"]], [e for e in outs if not e["guard"]], i
        if cond:
            d = add("decision", i); link(i, d); src = d
            notes.append(f"「{nodes[i]['label']}」の後に、分岐のひし形を補った（{'、'.join(e['guard'] for e in cond)}）。並行してする作業なら、条件を消す")
            for e in cond:
                e["from"] = d
        if len(plain) > 1:
            f = add("fork", i)
            link(src, f, "それ以外" if cond else "", any(e["main"] for e in plain) or not cond)
            notes.append(f"「{nodes[i]['label']}」の後を、並行して進める形で描いた（{'、'.join(nodes[e['to']]['label'] for e in plain)}）。どちらか一方なら、条件を書く")
            for e in plain:
                e["from"] = f
        elif plain and cond:
            plain[0]["from"], plain[0]["guard"] = src, "それ以外"

    back = back_edges(nodes, edges)                         # 並行した枝が全部そろう所は「合流」ではなく「待ち合わせ」
    nxt = defaultdict(set)
    for k, e in enumerate(edges):
        if k not in back:
            nxt[e["from"]].add(e["to"])

    def reach(i):
        seen, stack = set(), [i]
        while stack:
            j = stack.pop()
            if j not in seen:
                seen.add(j); stack += nxt[j]
        return seen
    forks = {i: [reach(e["to"]) for e in edges if e["from"] == i] for i in nodes if nodes[i]["type"] == "fork"}
    main_nodes = {v for e in edges if e["main"] for v in (e["from"], e["to"])}
    for i, n in nodes.items():                              # ◎は全部の流れを止める印なので、並行した枝の片方だけの終わりは⊗にする
        if n["type"] == "end" and i not in main_nodes and any(0 < sum(i in r for r in arms) < len(arms) for arms in forks.values()):
            n["type"] = "stop"
    for i in list(nodes):
        ins = [(k, e) for k, e in enumerate(edges) if e["to"] == i]
        if len(ins) < 2:
            continue
        kind = "merge"
        for f, arms in forks.items():
            owner = [[a for a, r in enumerate(arms) if e["from"] in r or e["from"] == f] for k, e in ins if k not in back]
            if len(owner) == len(ins) == len(arms) and sorted(o[0] for o in owner if len(o) == 1) == list(range(len(arms))):
                kind = "join"
        m = add(kind, i)
        for _, e in ins:
            e["to"] = m
        link(m, i, main=True, inf=all(e["inf"] for _, e in ins))
    return nodes, edges


def place(nodes, edges, lanes):
    """行は開始からの一番長い道のり、列は枝ごと。行が重ならない枝は同じ列を使う。"""
    back = back_edges(nodes, edges)
    out, pre = defaultdict(list), defaultdict(set)
    for k, e in enumerate(edges):
        if k not in back:
            out[e["from"]].append(e); pre[e["to"]].add(e["from"])
    branch, count = {}, [0]

    def visit(i, b):
        branch[i] = b
        go_on = True
        for e in sorted(out[i], key=lambda e: not e["main"]):
            e["first"] = go_on
            if e["to"] not in branch:
                if not go_on:
                    count[0] += 1
                visit(e["to"], b if go_on else count[0])
            go_on = False
    for i in nodes:
        if i not in branch:
            visit(i, count[0]); count[0] += 1
    row, rest = {}, list(nodes)
    while rest:
        i = next(i for i in rest if all(p in row for p in pre[i]))
        rest.remove(i)
        row[i] = max([row[p] for p in pre[i]], default=-1) + 1
    slot, x0, x = {}, {}, 1
    for a in lanes:
        spans = defaultdict(list)
        for i, n in nodes.items():
            if n["actor"] == a:
                spans[branch[i]].append(i)
        columns = []
        for b in sorted(spans):
            lo, hi = min(row[i] for i in spans[b]), max(row[i] for i in spans[b])
            s = next((s for s, c in enumerate(columns) if all(hi < p or lo > q for p, q in c)), len(columns))
            if s == len(columns):
                columns.append([])
            columns[s].append((lo, hi))
            slot.update({i: s for i in spans[b]})
        x0[a] = x
        x += len(columns) * COL + PAD * 2
    x0[None] = x
    for i, n in nodes.items():
        n["x"] = x0[n["actor"]] + PAD + COL // 2 + slot[i] * COL
        n["y"] = TOP + 3 + row[i] * ROW
        n["row"], n["slot"] = row[i], slot[i]
    return x0, TOP + 3 + max(row.values()) * ROW + 5


def route(nodes, edges, x0, height):
    """線を1本ずつ、曲がり・交差が少ない道で引く。重なりは他に道がない時だけ許す。"""
    solid, near, walls = set(), set(), set(x0.values())
    for n in nodes.values():
        w, h = SIZE[n["type"]]
        for dx in range(-w - 1, w + 2):
            for dy in range(-h - 1, h + 2):
                (solid if abs(dx) <= w and abs(dy) <= h else near).add((n["x"] + dx, n["y"] + dy))
    lineh, linev, taken = set(), set(), defaultdict(int)
    right = x0[None]

    def ports(n, out, e):
        t, (w, h) = n["type"], SIZE[n["type"]]
        main = e.get("first", False) if out else e["main"]
        side = {"D": (0, h), "U": (0, -h), "R": (w, 0), "L": (-w, 0)}
        if t in ("fork", "join") and (t == "fork") == out:
            same = [f for f in edges if f["from" if out else "to"] == n["id"]]
            other = "to" if out else "from"
            same.sort(key=lambda f: nodes[f[other]]["x"])
            k = next(k for k, f in enumerate(same) if f is e)
            dx = round(-4 + 8 * k / max(1, len(same) - 1))
            cost = {"D" if out else "U": 0}
            side = {"D": (dx, 0), "U": (dx, 0)}
        elif t in ("fork", "join", "start"):
            cost = {"D" if out else "U": 0}
        elif t == "decision":
            cost = {"D": 0 if main else 10, "L": 6 if main else 0, "R": 6 if main else 0} if out else {"U": 0}
        elif t == "merge":
            cost = {"D": 0} if out else {"U": 0 if main else 8, "L": 4 if main else 0, "R": 4 if main else 0}
        else:
            cost = {"D": 0, "L": 4, "R": 4} if out else {"U": 0, "L": 4, "R": 4}
        for d, c in cost.items():
            p = (n["x"] + side[d][0], n["y"] + side[d][1])
            yield d, p, (p[0] + DIRS[d][0], p[1] + DIRS[d][1]), c + 60 * taken[p]

    def cell(p, horizontal, turning):
        c = 0
        if p in near:
            c += 2
        if not horizontal and p[0] in walls:
            c += 3
        if p in (lineh if horizontal else linev):
            c += 60
        elif p in (linev if horizontal else lineh):
            c += 60 if turning else 12
        return c

    flip = {"D": "U", "U": "D", "L": "R", "R": "L"}
    dist = lambda e: abs(nodes[e["from"]]["x"] - nodes[e["to"]]["x"]) * 2 + abs(nodes[e["from"]]["y"] - nodes[e["to"]]["y"])
    crowded = 0
    for e in sorted(edges, key=lambda e: (not (e["main"] or e.get("first")), dist(e))):
        heap, best, prev, goal = [], {}, {}, {}
        for d, p, q, c in ports(nodes[e["to"]], False, e):
            goal[(q, flip[d])] = (c, p)
        gx, gy = nodes[e["to"]]["x"], nodes[e["to"]]["y"]
        guess = lambda p: max(0, abs(p[0] - gx) + abs(p[1] - gy) - 12)
        for d, p, q, c in ports(nodes[e["from"]], True, e):
            if q not in solid:
                c += cell(q, d in "LR", False)
                best[(q, d)] = c; prev[(q, d)] = p
                heapq.heappush(heap, (c + guess(q), c, q, d, ""))
        done = None
        while heap:
            _, c, p, d, end = heapq.heappop(heap)
            if end:
                done = (p, d, end); break
            if c > best[(p, d)]:
                continue
            for d2 in DIRS:
                if d2 == flip[d]:
                    continue
                turn = 0 if d2 == d else 7 + (60 if p in lineh or p in linev else 0)
                if (p, d2) in goal:
                    g, _ = goal[(p, d2)]
                    heapq.heappush(heap, (c + turn + g, c + turn + g, p, d, d2))
                q = (p[0] + DIRS[d2][0], p[1] + DIRS[d2][1])
                if q in solid or not (1 <= q[0] < right) or not (TOP <= q[1] < height):
                    continue
                n = c + 1 + turn + cell(q, d2 in "LR", False)
                if n < best.get((q, d2), 1e9):
                    best[(q, d2)] = n; prev[(q, d2)] = (p, d)
                    heapq.heappush(heap, (n + guess(q), n, q, d2, ""))
        if done is None:
            raise SystemExit(f"線を引けない: {nodes[e['from']]['label']} → {nodes[e['to']]['label']}")
        p, d, d2 = done
        path, state = [goal[(p, d2)][1]], (p, d)
        while state in prev:
            path.append(state[0]); state = prev[state]
        path.append(state); path.reverse()
        for k, (a, b) in enumerate(zip(path, path[1:])):
            used = lineh if a[1] == b[1] else linev
            crowded += b in used
            used.add(a); used.add(b)
        taken[path[0]] += 1; taken[path[-1]] += 1
        e["path"] = path
    return crowded


def corners(path):
    keep = [path[0]] + [b for a, b, c in zip(path, path[1:], path[2:]) if (b[0] - a[0], b[1] - a[1]) != (c[0] - b[0], c[1] - b[1])]
    return keep + [path[-1]]


def labels(nodes, edges, no, x0, bottom, notes):
    """線の条件や分岐の問いを、箱・線・ほかの文字に重ならない所へ置く。"""
    f, right = font(12), x0[None]
    boxes = [(n["x"] * G - SIZE[n["type"]][0] * G, n["y"] * G - SIZE[n["type"]][1] * G,
              n["x"] * G + SIZE[n["type"]][0] * G, n["y"] * G + SIZE[n["type"]][1] * G) for n in nodes.values()]
    for e in edges:
        c = corners(e["path"])
        boxes += [(min(a[0], b[0]) * G - 1, min(a[1], b[1]) * G - 1, max(a[0], b[0]) * G + 1, max(a[1], b[1]) * G + 1) for a, b in zip(c, c[1:])]
    out = []

    def put(text, color, spots, width=999):
        lines = wrap(text, f, width)
        if len(lines) > 1 and text.endswith("（推測）"):
            lines = wrap(text[:-4], f, width) + ["（推測）"]
        w, h = max(f.getlength(s) for s in lines), 7 * len(lines)
        best = None
        for rank, (x, y, side) in enumerate(spots):          # x,y は文字の中央の高さ。side は x が左端(1)・中央(0)・右端(-1)
            l = x if side == 1 else x - w if side == -1 else x - w / 2
            b = (l - 2, y - h, l + w + 2, y + h)
            if b[0] < G or b[2] > right * G or b[1] < TOP * G or b[3] > bottom * G:
                continue
            hit = sum(b[0] < q[2] and q[0] < b[2] and b[1] < q[3] and q[1] < b[3] for q in boxes)
            score = hit * 100 + rank + 40 * any(b[0] < v * G < b[2] for v in x0.values())
            if best is None or score < best[0]:
                best = (score, l, y, b)
        if best is None:
            notes.append(f"置く場所がない文字: {text}"); return
        if best[0] >= 100:
            notes.append(f"線や箱に重なった文字: {text}")
        boxes.append(best[3])
        for k, s in enumerate(lines):
            out.append((best[1], best[2] + (k - (len(lines) - 1) / 2) * 14, s, color))

    for n in nodes.values():
        if n["type"] in ("start", "end", "stop"):
            x, y = n["x"] * G, n["y"] * G
            put(f"{no[n['id']]}. {n['label']}" + ("（推測）" if n["inf"] else ""), "#333333",
                [(x + 19, y, 1), (x - 19, y, -1), (x + 8, y + 24, 1), (x, y + 24, 0), (x - 8, y + 24, -1)], 132)

    def along(path):
        for a, b in list(zip(path, path[1:]))[:30]:
            x, y = b[0] * G, b[1] * G
            if a[1] == b[1]:
                s = 1 if b[0] > a[0] else -1
                yield from ((x, y - 10, s), (x, y + 10, s), (x, y - 10, 0), (x, y + 10, 0))
            else:
                yield from ((x + 7, y, 1), (x - 7, y, -1))
    for e in edges:
        if e["guard"]:
            put(f"[{e['guard']}]", "#7A4B00", along(e["path"]))
    for n in nodes.values():
        if n["type"] == "decision" and n["label"]:
            x, y = n["x"] * G, n["y"] * G
            put(n["label"], "#333333", [(x + dx * s, y + dy, s) for dy in (-15, 15, -25, 25) for dx in (22, 30, 40) for s in (1, -1)], 126)
    for e in edges:
        if e["via"]:
            put(e["via"], "#555555", along(e["path"]))
    return out


def wrap(text, f, width):
    lines = [""]
    for ch in text:
        if f.getlength(lines[-1] + ch) > width and ch not in "、。）？」":
            lines.append("")
        lines[-1] += ch
    return lines


def compose(flow, no, main_edges):
    """図の配置を決める。画像（draw）とスライド（build_slide.py）で同じものを使う。"""
    notes = []
    nodes, edges = to_uml(flow, main_edges, notes)
    lanes = [a["id"] for a in flow["actors"] if any(n["actor"] == a["id"] for n in nodes.values())]
    x0, bottom = place(nodes, edges, lanes)
    crowded = route(nodes, edges, x0, bottom)
    if crowded:
        notes.append(f"線が重なっている所がある（{crowded}マス）")
    texts = labels(nodes, edges, no, x0, bottom, notes)
    legend = "● 開始　◎ 終了　角丸 = 作業　ひし形 = 分岐・合流　[ ] = 進む条件　灰色 = 推測（未確認）"
    if any(n["type"] in ("fork", "join") for n in nodes.values()):
        legend = legend.replace("　[ ]", "　太い横棒 = 並行して進める　[ ]")
    if any(n["type"] == "stop" for n in nodes.values()):
        legend = legend.replace("◎ 終了", "◎ 終了　⊗ その流れだけ終わる")
    title = flow["title"] + "（アクティビティ図）"
    W = int(max((x0[None] + 1) * G, font(20, True).getlength(title) + 2 * G, font(13).getlength(legend) + 2 * G))
    return {"nodes": nodes, "edges": edges, "lanes": lanes, "x0": x0, "bottom": bottom, "texts": texts, "notes": notes,
            "legend": legend, "title": title, "W": W, "H": (bottom + 1) * G}


def draw(flow, no, main_edges, out_png):
    """図を out_png に書き、(幅, 高さ, 注意) を返す。幅と高さは等倍のピクセル数。"""
    c = compose(flow, no, main_edges)
    nodes, edges, lanes, x0, bottom, texts, notes, legend, title, W, H = c.values()
    final = min(2.0, (MAX_PIXELS / (W * H)) ** 0.5)
    S = final * 2                                            # 倍の大きさで描いてから縮め、斜めの線をなめらかにする
    im = Image.new("RGB", (round(W * S), round(H * S)), "white")
    d = ImageDraw.Draw(im)
    fonts = {}

    def text(x, y, s, size=13, color="#111111", bold=False, anchor="mm", halo=False):
        f = fonts.setdefault((size, bold), font(round(size * S), bold))
        d.text((x * S, y * S), s, font=f, fill=color, anchor=anchor, stroke_width=round(2 * S) if halo else 0, stroke_fill="white")
    px = lambda *p: [(x * S, y * S) for x, y in p]
    lw = round(1.6 * S)
    text(G, 26, title, 20, bold=True, anchor="lm")
    text(G, 56, legend, 13, "#444444", anchor="lm")
    name = {a["id"]: a["name"] for a in flow["actors"]}
    for a, b in zip(lanes, lanes[1:] + [None]):
        l, r, t = x0[a] * G, x0[b] * G, (TOP - 4) * G
        d.rectangle(px((l, t), (r, t + 34)), fill=NAVY)
        d.rectangle(px((l, t), (r, bottom * G)), outline="#999999", width=round(S))
        size = 15
        while size > 9 and font(size, True).getlength(name[a]) > r - l - 12:
            size -= 1
        text((l + r) / 2, t + 17, name[a], size, "white", True)
    for e in sorted(edges, key=lambda e: not e["inf"]):      # 確認済みの線を上に描く
        c = [(x * G, y * G) for x, y in corners(e["path"])]
        color = GRAY if e["inf"] else INK
        if nodes[e["to"]]["type"] in ("fork", "join"):        # 矢印の先を横棒の上の辺に合わせる
            c[-1] = (c[-1][0], c[-1][1] - 3)
        d.line(px(*c), fill=color, width=lw, joint="curve")
        (ax, ay), (bx, by) = c[-2], c[-1]
        ux, uy = (bx > ax) - (bx < ax), (by > ay) - (by < ay)
        d.line(px((bx - ux * 8 - uy * 4.5, by - uy * 8 - ux * 4.5), (bx, by), (bx - ux * 8 + uy * 4.5, by - uy * 8 + ux * 4.5)), fill=color, width=lw, joint="curve")
    for i, n in nodes.items():
        x, y, t = n["x"] * G, n["y"] * G, n["type"]
        w, h = (v * G for v in SIZE[t])
        paint = "#E6E6E6" if n["inf"] else "#DCEAF7"
        if t == "action":
            d.rounded_rectangle(px((x - w, y - h), (x + w, y + h)), radius=16 * S, fill=paint, outline=INK, width=lw)
            size = next((z for z in (13, 12, 11) if len(wrap(f"{no[i]}. {n['label']}", font(z), 2 * w - 16)) == 1), 13)
            while True:
                lines = wrap(f"{no[i]}. {n['label']}", font(size), 2 * w - 16)
                if n["inf"]:
                    lines.append("（推測）")
                if len(lines) * (size + 2) <= 2 * h or size == 8:
                    break
                size -= 1
            for k, s in enumerate(lines):
                mark = n["inf"] and k == len(lines) - 1
                text(x, y + (k - (len(lines) - 1) / 2) * (size + 2), s, min(size, 11) if mark else size, "#555555" if mark else "#111111")
        elif t in ("decision", "merge"):
            d.polygon(px((x, y - h), (x + w, y), (x, y + h), (x - w, y)), fill=paint if n["label"] else "white")
            d.line(px((x, y - h), (x + w, y), (x, y + h), (x - w, y), (x, y - h), (x + w, y)), fill=INK, width=lw, joint="curve")
            if n["label"]:
                text(x, y, str(no[i]), 12)
        elif t in ("fork", "join"):
            d.rectangle(px((x - w, y - 3), (x + w, y + 3)), fill=INK)
        else:
            d.ellipse(px((x - 12, y - 12), (x + 12, y + 12)), fill="#111111" if t == "start" else "white", outline="#111111", width=lw)
            if t == "end":
                d.ellipse(px((x - 7, y - 7), (x + 7, y + 7)), fill="#111111")
            if t == "stop":
                k = 12 * 0.7071
                for q in (-k, k):
                    d.line(px((x - q, y - k), (x + q, y + k)), fill="#111111", width=lw)
    for x, y, s, color in texts:
        text(x, y, s, 12, color, anchor="lm", halo=True)
    im.resize((round(W * final), round(H * final)), Image.LANCZOS).save(out_png)
    return W, H, notes
