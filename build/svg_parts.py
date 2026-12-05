# -*- coding: utf-8 -*-
"""Generatory grafiky — černobílý linkový styl „pracovní list k tisku“.

Každá funkce vrací řetězec <svg>…</svg>. Souřadnice jsou ve vlastních
jednotkách (viewBox), takže se grafika při tisku vyhladí a měřítko uvnitř
jednoho SVG zůstává zachované (důležité u měřítka stop).
"""
import math
import random
from collections import deque

INK = "#111111"
PAPER = "#ffffff"
SANS = "'Trebuchet MS','DejaVu Sans',Verdana,sans-serif"
MONO = "'DejaVu Sans Mono','Courier New',monospace"


def esc(t):
    return (str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def _r(v):
    return round(v, 1)


def svg(w, h, body, cls="fig"):
    return (f'<svg class="fig {cls}" viewBox="0 0 {_r(w)} {_r(h)}" width="100%" '
            f'preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">'
            f'{body}</svg>')


def _g(stroke=INK, sw=2, fill="none", cap="round", join="round", dash=None, op=None):
    a = f'fill="{fill}" stroke="{stroke}" stroke-width="{_r(sw)}" '
    a += f'stroke-linecap="{cap}" stroke-linejoin="{join}"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if op is not None:
        a += f' opacity="{op}"'
    return a


def path(d, **kw):
    return f'<path d="{d}" {_g(**kw)}/>'


def txt(x, y, s, size=11, anchor="middle", weight="normal", family=SANS, spacing=None, op=None):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    o = f' opacity="{op}"' if op is not None else ""
    return (f'<text x="{_r(x)}" y="{_r(y)}" font-family="{family}" font-size="{_r(size)}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{INK}"{sp}{o}>{esc(s)}</text>')


# ============================================================ ikony a látka
def shield(label="DETEKTIV", size=64):
    s = size
    star = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = s * 0.19 if k % 2 == 0 else s * 0.082
        star.append(f"{_r(s*0.5 + rr*math.cos(ang))},{_r(s*0.53 + rr*math.sin(ang))}")
    body = (
        f'<path d="M{s*0.5} {s*0.04} L{s*0.95} {s*0.2} V{s*0.55} '
        f'C{s*0.95} {s*0.80} {s*0.75} {s*0.92} {s*0.5} {s*0.97} '
        f'C{s*0.25} {s*0.92} {s*0.05} {s*0.80} {s*0.05} {s*0.55} V{s*0.2} Z" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="{s*0.035}"/>'
        f'<polygon points="{" ".join(star)}" fill="{INK}"/>'
        + txt(s * 0.5, s * 0.88, label, size=s * 0.15, weight="bold"))
    return svg(s, s, body, cls="icon")


def magnifier(size=64, sw=5):
    s = size
    body = (f'<circle cx="{s*0.42}" cy="{s*0.40}" r="{s*0.30}" {_g(sw=sw)}/>'
            f'<path d="M{s*0.64} {s*0.62} L{s*0.92} {s*0.90}" {_g(sw=sw*1.5)}/>'
            f'<path d="M{s*0.31} {s*0.32} q{s*0.05} -{s*0.08} {s*0.15} -{s*0.07}" {_g(sw=sw*0.5)}/>')
    return svg(s, s, body, cls="icon")


def padlock_icon(size=48):
    s = size
    body = (f'<path d="M{s*0.28} {s*0.46} V{s*0.32} a{s*0.22} {s*0.22} 0 0 1 {s*0.44} 0 V{s*0.46}" '
            f'{_g(sw=s*0.10)}/>'
            f'<rect x="{s*0.13}" y="{s*0.44}" width="{s*0.74}" height="{s*0.5}" rx="{s*0.09}" '
            f'fill="{PAPER}" stroke="{INK}" stroke-width="{s*0.06}"/>'
            f'<circle cx="{s*0.5}" cy="{s*0.63}" r="{s*0.085}" fill="{INK}"/>'
            f'<rect x="{s*0.46}" y="{s*0.65}" width="{s*0.08}" height="{s*0.16}" fill="{INK}"/>')
    return svg(s, s, body, cls="icon")


def key_icon(size=48):
    s = size
    body = (f'<circle cx="{s*0.24}" cy="{s*0.28}" r="{s*0.16}" {_g(sw=s*0.075)}/>'
            f'<circle cx="{s*0.24}" cy="{s*0.28}" r="{s*0.05}" {_g(sw=s*0.05)}/>'
            f'<path d="M{s*0.36} {s*0.40} L{s*0.92} {s*0.94} M{s*0.70} {s*0.72} l{s*0.10} -{s*0.10} '
            f'M{s*0.80} {s*0.82} l{s*0.10} -{s*0.10}" {_g(sw=s*0.075)}/>')
    return svg(s, s, body, cls="icon")


def footprint_trail(w=300, h=34, seed=3):
    rnd = random.Random(seed)
    b = [f'<path d="M8 {h*0.7} Q {w*0.35} {h*0.15} {w*0.5} {h*0.6} T {w-8} {h*0.35}" '
         f'{_g(sw=1.1, dash="4 5")}/>']
    for i in range(7):
        x = 12 + i * (w - 24) / 6
        y = h * (0.55 + 0.25 * math.sin(i * 1.1))
        d = rnd.choice([-1, 1]) * 5
        b.append(f'<ellipse cx="{_r(x)}" cy="{_r(y+d*0.2)}" rx="4.2" ry="7" '
                 f'transform="rotate({d} {_r(x)} {_r(y)})" fill="{INK}"/>')
    return svg(w, h, "".join(b), cls="trail")


def star_row(n=5, size=17):
    b = []
    for i in range(n):
        cx, cy = size / 2 + i * (size + 7), size / 2
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            rr = size * 0.47 if k % 2 == 0 else size * 0.2
            pts.append(f"{_r(cx+rr*math.cos(ang))},{_r(cy+rr*math.sin(ang))}")
        b.append(f'<polygon points="{" ".join(pts)}" {_g(sw=1.4)}/>')
    return svg(n * (size + 7), size, "".join(b), cls="stars")


def answer_boxes(n, w=26, h=30, gap=5):
    b = [f'<rect x="{i*(w+gap)}" y="0" width="{w}" height="{h}" rx="3" fill="{PAPER}" '
         f'stroke="{INK}" stroke-width="1.8"/>' for i in range(n)]
    return svg(n * (w + gap) - gap, h, "".join(b), cls="boxes")


# ============================================================ postavy (siluety)
def figure(kind, x=0, y=0, s=1.0):
    f = f'fill="{INK}"'
    g = [f'<g transform="translate({_r(x)},{_r(y)}) scale({_r(s)})">']
    if kind == "pes":
        g.append(f'<path d="M6 26 q-4 -8 3 -11 q2 -8 9 -8 q7 0 8 6 q6 1 12 1 q6 0 8 4 l4 -8 l2 1 '
                 f'l-3 9 q3 3 3 7 l-4 12 h-3 l2 -10 h-20 l1 10 h-3 l-1 -11 q-6 0 -10 -3 q-5 2 -8 1 z" {f}/>')
        g.append("</g>")
        return "".join(g)
    g.append(f'<circle cx="0" cy="-42" r="8.5" {f}/>')
    g.append(f'<path d="M-9 -33 q9 -4 18 0 l4 22 q-13 4 -26 0 z" {f}/>')
    g.append(f'<path d="M-7 -11 l-2 22 h5 l3 -18 l3 18 h5 l-2 -22 z" {f}/>')
    if kind == "paka":
        g.append(f'<rect x="12" y="-24" width="9" height="21" rx="3" {f}/>')
        g.append('<path d="M-4 -37 q4 2.4 8 0" stroke="#fff" stroke-width="1.5" fill="none"/>')
    elif kind == "peprna":
        g.append(f'<circle cx="0" cy="-53" r="4.2" {f}/>')
        g.append(f'<rect x="11" y="-23" width="8" height="12" rx="1.5" {f}/>')
    elif kind == "hrachovec":
        g.append(f'<rect x="-27" y="-42" width="16" height="28" rx="1.5" {f}/>')
        g.append(f'<path d="M13 -33 L16 11" stroke="{INK}" stroke-width="2.6" fill="none"/>')
    elif kind == "tereza":
        g.append(f'<rect x="-20" y="-33" width="11" height="19" rx="4" {f}/>')
        g.append(f'<circle cx="-8" cy="15" r="3.6" {f}/><circle cx="7" cy="15" r="3.6" {f}/>')
    elif kind == "tucny":
        g.append(f'<ellipse cx="0" cy="-19" rx="14" ry="13" {f}/>')
        g.append(f'<path d="M15 -34 l5 -13" stroke="{INK}" stroke-width="2.4" fill="none"/>')
    elif kind == "zadem":
        g.append(f'<path d="M10 -30 q13 4 12 20 q-1 12 -13 10 z" {f}/>')
    g.append("</g>")
    return "".join(g)


def goose(x=0, y=0, s=1.0, filled=False):
    a = f'fill="{INK}"' if filled else f'fill="{PAPER}" stroke="{INK}" stroke-width="1.8"'
    d = ("M0 0 q-14 -2 -16 -14 q-1 -12 10 -15 q4 -12 14 -11 q8 1 8 8 q0 6 -6 7 "
         "q10 3 12 12 q3 15 -12 16 q-6 1 -10 -3 z M22 -33 l11 3 l-11 3 z "
         "M-4 0 l-2 8 h6 l1 -8 M8 0 l1 8 h6 l-2 -8 M-22 -12 l-10 -5 l9 9 z")
    return f'<path d="{d}" {a} transform="translate({_r(x)},{_r(y)}) scale({_r(s)})"/>'


# ============================================================ otisky prstů
def fingerprint(kind, w=78, h=96, seed=1, ridges=11):
    """VLNA | SMYČKA | VÍŘ — proceduralní, uvnitř oválného pole."""
    rnd = random.Random(seed)
    cx, cy, rx, ry = w / 2, h / 2, w * 0.42, h * 0.44
    cid = f"fp{seed}{kind}"
    parts = [f'<clipPath id="{cid}"><ellipse cx="{_r(cx)}" cy="{_r(cy)}" rx="{_r(rx)}" '
             f'ry="{_r(ry)}"/></clipPath>', f'<g clip-path="url(#{cid})">']

    def line(pts, sw=1.15):
        d = "M" + " L".join(f"{_r(a)} {_r(b)}" for a, b in pts)
        return f'<path d="{d}" {_g(sw=sw)}/>'

    if kind == "VLNA":
        for i in range(ridges):
            base = cy - ry * 0.8 + i * (ry * 1.7 / ridges)
            pts = []
            for k in range(25):
                x = cx - rx + 2 * rx * k / 24
                y = base - (ry * 0.45) * math.exp(-((x - cx) / (rx * 0.42)) ** 2)
                pts.append((x, y + rnd.uniform(-0.5, 0.5)))
            parts.append(line(pts))
    elif kind == "SMYČKA":
        for i in range(ridges):
            k = i / ridges
            y0 = cy + ry * 0.9 - i * (ry * 1.55 / ridges)
            reach = rx * (0.32 + 0.68 * (1 - k))
            pts = [(cx - rx * 1.1, y0 + 7)]
            for j in range(23):
                t = j / 22
                ang = math.pi * (1 - t)
                x = cx - reach * math.cos(ang)
                y = y0 - (ry * 1.05) * (math.sin(ang) ** 1.4) * (0.35 + 0.65 * k)
                pts.append((x, y + rnd.uniform(-0.4, 0.4)))
            pts.append((cx + rx * 1.1, y0 + 9))
            parts.append(line(pts))
    else:                                        # VÍŘ
        for i in range(1, ridges):
            rr = i * (min(rx, ry) * 0.95 / ridges)
            parts.append(f'<ellipse cx="{_r(cx + rnd.uniform(-1, 1))}" cy="{_r(cy + rnd.uniform(-1, 1))}" '
                         f'rx="{_r(rr)}" ry="{_r(rr * 1.2)}" '
                         f'transform="rotate({rnd.uniform(-9,9)} {_r(cx)} {_r(cy)})" '
                         f'fill="none" stroke="{INK}" stroke-width="1.15"/>')
        sp = [(cx + (0.9 + j * 0.16) * math.cos(j * 0.42) * 1.1,
               cy + (0.9 + j * 0.16) * math.sin(j * 0.42) * 1.3) for j in range(70)]
        parts.append(line(sp))
    for _ in range(3):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(rx * 0.3, rx * 0.85)
        parts.append(f'<circle cx="{_r(cx + rr*math.cos(a))}" cy="{_r(cy + rr*1.1*math.sin(a))}" '
                     f'r="1.2" fill="{INK}"/>')
    parts.append("</g>")
    parts.append(f'<ellipse cx="{_r(cx)}" cy="{_r(cy)}" rx="{_r(rx)}" ry="{_r(ry)}" {_g(sw=1.8)}/>')
    return svg(w, h, "".join(parts), cls="fp")


# ============================================================ klíče a zámky
def _bit_depths(bit, x0, x1, ytop, unit):
    """Schůdkový profil dolní hrany ozubení (společný pro zámek i klíč)."""
    n = len(bit)
    seg = (x1 - x0) / n
    d = f"M{x0} {ytop}"
    for i, h in enumerate(bit):
        xa, xb = x0 + i * seg, x0 + (i + 1) * seg
        y = ytop + h * unit
        d += f" L{xa} {y} L{xb} {y}"
    return d, x1


def padlock(num, bit, shape="rect", w=104, h=136):
    """Visací zámek; silhouette dírky = profil zubů daného klíče."""
    bw, bh = w * 0.84, w * 0.68
    bx, by = (w - bw) / 2, h - bh - 2
    b = [f'<path d="M{bx+bw*0.18} {by+2} v-{bh*0.30} a{bw*0.32} {bw*0.32} 0 0 1 {bw*0.64} 0 '
         f'v{bh*0.30}" {_g(sw=w*0.075)}/>']
    if shape == "round":
        b.append(f'<circle cx="{w/2}" cy="{by+bh*0.5}" r="{bw*0.53}" fill="{PAPER}" '
                 f'stroke="{INK}" stroke-width="2.6"/>')
    elif shape == "shield":
        b.append(f'<path d="M{bx} {by} h{bw} v{bh*0.6} q0 {bh*0.42} -{bw/2} {bh*0.54} '
                 f'q-{bw/2} -{bh*0.12} -{bw/2} -{bh*0.54} Z" fill="{PAPER}" stroke="{INK}" '
                 f'stroke-width="2.6"/>')
    else:
        b.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bw*0.12}" '
                 f'fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>')
    cy = by + bh * 0.5
    hole_x0, hole_x1 = w * 0.34, bx + bw - 4
    unit = w * 0.030
    steps, xe = _bit_depths(bit, hole_x0, hole_x1, cy - unit * 1.2, unit)
    d = f"M{hole_x0} {cy - unit*4.2} L{xe} {cy - unit*4.2} " + steps.split("M", 1)[1].lstrip() \
        .replace(f"M{hole_x0} {cy - unit*1.2}", f"L{hole_x0} {cy - unit*1.2}") + " Z"
    b.append(f'<circle cx="{w*0.30}" cy="{cy - unit*2.0}" r="{w*0.085}" fill="{PAPER}" '
             f'stroke="{INK}" stroke-width="2"/>')
    b.append(f'<path d="{d}" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
    b.append(txt(w * 0.5, by - bh * 0.40, num, size=w * 0.36, weight="bold"))
    return svg(w, h, "".join(b), cls="pad")


def key_svg(bit, label="", angle=0, w=126, h=70, teeth=True):
    """Klíč s kulatou hlavou; ozubené břit = stejný profil jako v zámku."""
    cy = h / 2
    bow = 24
    x0, x1 = bow + 15, w - 12
    unit = 2.6
    inner = [f'<circle cx="{bow}" cy="{cy}" r="16" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
             f'<circle cx="{bow}" cy="{cy}" r="6.5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
    ytop = cy - 4
    if teeth:
        steps, xe = _bit_depths(bit, x0 + 8, x1 - 6, ytop + 8, unit)
        inner.append(f'<path d="M{x0} {ytop} H{x1} V{ytop+8} H{xe}" {_g(sw=2.2)}/>')
        inner.append(f'<path d="{steps}" {_g(sw=2.2)}/>')
    else:
        inner.append(f'<path d="M{x0} {ytop} H{x1} V{ytop+8} H{x0}" {_g(sw=2.2)}/>')
    inner.append(f'<path d="M{x0} {ytop} V{ytop+8}" {_g(sw=2.2)}/>')
    if label:
        inner.append(txt(bow, cy + 4.5, label, size=12.5, weight="bold"))
    rot = f"rotate({angle} {w/2} {h/2})" if angle else ""
    return svg(w, h, f'<g transform="{rot}">{"".join(inner)}</g>', cls="key")


# ============================================================ bludiště
def maze(cols, rows, seed=7):
    rnd = random.Random(seed)
    walls = {(c, r): {"N": True, "S": True, "E": True, "W": True}
             for c in range(cols) for r in range(rows)}
    seen = {(0, 0)}
    stack = [(0, 0)]
    while stack:
        c, r = stack[-1]
        nbrs = []
        for dc, dr, a, bb in ((1, 0, "E", "W"), (-1, 0, "W", "E"), (0, 1, "S", "N"), (0, -1, "N", "S")):
            nc, nr = c + dc, r + dr
            if 0 <= nc < cols and 0 <= nr < rows and (nc, nr) not in seen:
                nbrs.append((nc, nr, a, bb))
        if not nbrs:
            stack.pop()
            continue
        nc, nr, a, bb = rnd.choice(nbrs)
        walls[(c, r)][a] = False
        walls[(nc, nr)][bb] = False
        seen.add((nc, nr))
        stack.append((nc, nr))
    prev = {(0, 0): None}
    q = deque([(0, 0)])
    while q:
        cur = q.popleft()
        if cur == (cols - 1, rows - 1):
            break
        for dc, dr, a in ((1, 0, "E"), (-1, 0, "W"), (0, 1, "S"), (0, -1, "N")):
            nc, nr = cur[0] + dc, cur[1] + dr
            if 0 <= nc < cols and 0 <= nr < rows and (nc, nr) not in prev and not walls[cur][a]:
                prev[(nc, nr)] = cur
                q.append((nc, nr))
    pc, cur = [], (cols - 1, rows - 1)
    while cur is not None:
        pc.append(cur)
        cur = prev[cur]
    pc.reverse()
    return walls, pc


def maze_svg(cols, rows, word, decoys, seed=7, cell=30,
             start_label="SÁL 3", end_label="ŠATNA"):
    walls, pc = maze(cols, rows, seed)
    W, H = cols * cell, rows * cell
    seg = []
    for (c, r), wl in walls.items():
        x, y = c * cell, r * cell
        if wl["N"]:
            seg.append(f"M{x} {y} h{cell}")
        if wl["W"]:
            seg.append(f"M{x} {y} v{cell}")
        if c == cols - 1 and wl["E"]:
            seg.append(f"M{x+cell} {y} v{cell}")
        if r == rows - 1 and wl["S"]:
            seg.append(f"M{x} {y+cell} h{cell}")
    body = (f'<rect x="0" y="0" width="{W}" height="{H}" fill="{PAPER}"/>'
            f'<path d="{" ".join(seg)}" fill="none" stroke="{INK}" stroke-width="2.4" '
            f'stroke-linecap="square"/>'
            f'<rect x="0" y="0" width="{W}" height="{H}" {_g(sw=4)}/>'
            f'<rect x="0" y="{H-cell}" width="{cell}" height="{cell}" fill="{INK}" opacity="0.14"/>'
            f'<rect x="{W-cell}" y="0" width="{cell}" height="{cell}" fill="{INK}" opacity="0.14"/>')
    idx = [int(len(pc) * (i + 1) / (len(word) + 1)) for i in range(len(word))]
    placed, on_path = {}, set()
    for i, ci in enumerate(idx):
        if ci < len(pc):
            placed[pc[ci]] = word[i]
            on_path.add(pc[ci])
    free = [(c, r) for c in range(cols) for r in range(rows)
            if (c, r) not in on_path]
    rnd = random.Random(seed * 3 + 1)
    rnd.shuffle(free)
    for i, cl in enumerate(free[:len(decoys)]):
        placed[cl] = decoys[i]
    for (c, r), L in placed.items():
        x, y = c * cell + cell / 2, r * cell + cell / 2
        body += (f'<circle cx="{_r(x)}" cy="{_r(y)}" r="{_r(cell*0.38)}" fill="{PAPER}" '
                 f'stroke="{INK}" stroke-width="1.6"/>' + txt(x, y + cell * 0.16, L,
                                                              size=cell * 0.46, weight="bold"))
    body += (txt(cell / 2, H - cell - 5, "START", size=cell * 0.40, weight="bold") +
             txt(W - cell / 2, cell + cell * 0.48, "CÍL", size=cell * 0.40, weight="bold") +
             txt(cell * 1.2, H - cell - 5, f"← {start_label}", size=cell * 0.38, anchor="start") +
             txt(W - cell * 1.2, cell + cell * 0.92, f"{end_label} →", size=cell * 0.38, anchor="end"))
    got = [placed[pc[i]] for i in idx if i < len(pc) and pc[i] in placed]
    return svg(W, H + 4, body, cls="maze"), got


# ============================================================ včelín
# rodiny: G = mřížka 2x2 (4 znaky), Gd = s tečkou, X = kosý kříž (4 výseky),
#         Xd = s tečkou, P = rovný kříž (4 rohy), Pd = s tečkou, C = 4 rohy
# Celkem 4*6 + 4 = 28 volných míst, používáme prvních 26.
def pigpen_slots():
    slots = []
    letters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    i = 0
    for fam in ("G", "Gd"):
        for pos in range(4):
            slots.append((letters[i], fam, pos)); i += 1
    for fam in ("X", "Xd"):
        for pos in range(4):
            slots.append((letters[i], fam, pos)); i += 1
    for fam in ("P", "Pd"):
        for pos in range(4):
            slots.append((letters[i], fam, pos)); i += 1
    for pos in range(4):
        if i >= 26:
            break
        slots.append((letters[i], "C", pos)); i += 1
    return slots


PIGPEN = {L: (fam, pos) for L, fam, pos in pigpen_slots()}
# pozice 0..3: 0 = N/levý horní, 1 = V/pravý horní, 2 = J/levý dolní, 3 = D/pravý dolní
DIR = [(0, -1), (1, 0), (0, 1), (-1, 0)]          # pro X, P, C: N, V, J, Z
DIAG = [(-1, -1), (1, -1), (-1, 1), (1, 1)]       # pro G: SZ? sjednoteno níže


def pigpen_glyph(letter, cx, cy, s=13, sw=1.8):
    if letter == " ":
        return ""
    fam, pos = PIGPEN[letter]
    seg = []
    dot = None
    if fam in ("G", "Gd"):
        # pozice: 0=NW 1=NE 2=SW 3=SE ; znak = dvě hrany hledící ke středu mřížky
        dx, dy = [(-1, -1), (1, -1), (-1, 1), (1, 1)][pos]
        vx, hy = cx, cy                           # dvě středové čáry mřížky
        # svislá úsečka ve středové lince, sahající do řádku písmene
        y0, y1 = (cy - s, cy) if dy < 0 else (cy, cy + s)
        seg.append(f"M{vx} {_r(y0)} V{_r(y1)}")
        x0, x1 = (cx - s, cx) if dx < 0 else (cx, cx + s)
        seg.append(f"M{_r(x0)} {_r(hy)} H{_r(x1)}")
        dot = (cx + dx * s * 0.5, cy + dy * s * 0.5)
    elif fam in ("X", "Xd"):
        # kosý kříž: výsek = dvě poloupříčky svírající úhel u středu
        a, bb = [(-1, -1), (1, -1), (1, 1), (-1, 1)][pos]
        k = s * 0.95
        seg = [f"M{_r(cx + a*k)} {_r(cy + bb*k)} L{cx} {cy} L{_r(cx - a*k)} {_r(cy + bb*k)}"]
        dot = (cx + a * s * 0.72, cy + bb * s * 0.55)
    elif fam in ("P", "Pd"):
        # rovný kříž: roh = dvě poloupříčky (svislá + vodorovná) u středu
        a, bb = [(-1, -1), (1, -1), (1, 1), (-1, 1)][pos]
        k = s * 0.95
        seg = [f"M{cx} {_r(cy + bb*k)} V{cy} H{_r(cx + a*k)}"]
        dot = (cx + a * s * 0.55, cy + bb * s * 0.55)
    else:                                          # C — samostatné rohy
        a, bb = [(-1, -1), (1, -1), (1, 1), (-1, 1)][pos]
        k = s * 0.8
        seg = [f"M{_r(cx + a*k)} {_r(cy - bb*k)} V{_r(cy + bb*k)}" if a != 0 else "",
               f"M{_r(cx - a*k)} {_r(cy + bb*k)} H{_r(cx + a*k)}"]
        dot = (cx + a * s * 0.55, cy + bb * s * 0.5)
    out = "".join(f'<path d="{d}" {_g(sw=sw)}/>' for d in seg if d)
    if fam.endswith("d") and dot:
        out += f'<circle cx="{_r(dot[0])}" cy="{_r(dot[1])}" r="1.6" fill="{INK}"/>'
    return out


def pigpen_legend(w=500, cell=38):
    slots = pigpen_slots()
    ncol = 13
    nrow = 2
    b = [f'<rect x="0" y="0" width="{w}" height="{nrow*cell+6}" fill="{PAPER}" '
         f'stroke="{INK}" stroke-width="1.8"/>']
    for i, (L, fam, pos) in enumerate(slots):
        c, r = i % ncol, i // ncol
        cx = (w / ncol) * (c + 0.5)
        cy = cell * 0.44 + r * cell
        b.append(pigpen_glyph(L, cx, cy, s=10.5))
        b.append(txt(cx, cy + cell * 0.52, L, size=13, weight="bold"))
    return svg(w, nrow * cell + 6, "".join(b), cls="legend")


def pigpen_message_svg(message, w=470, lh=36, glyph=11.5):
    per_line = max(1, int((w - 20) / (glyph * 2.3)))
    lines, cur = [], ""
    for wd in message.split():
        for ch in wd:
            if len(cur) >= per_line:
                lines.append(cur)
                cur = ""
            cur += ch
        cur += " "
    if cur.strip():
        lines.append(cur.strip())
    b, y = [], lh * 0.62
    for line in lines:
        line = line.rstrip()
        total = len(line) * glyph * 2.3
        x = max(10, (w - total) / 2 + glyph)
        for ch in line:
            if ch != " ":
                b.append(pigpen_glyph(ch, x, y, s=glyph))
            x += glyph * 2.3
        y += lh
    return svg(w, y + 4, "".join(b), cls="pigpen"), len(lines)


# ============================================================ drátěná šifra
SYM_KINDS = ["kruh", "trojuhelnik", "ctverecek", "vlnovka", "hvezda", "klice",
             "oko", "sipka", "blesk", "spirala", "kriz", "pulks",
             "mespicek", "pavouk", "pulkctverecek"]


def sym_glyph(kind, cx, cy, s=14):
    a = _g(sw=1.9)
    k = s
    if kind == "kruh":
        return f'<circle cx="{cx}" cy="{cy}" r="{_r(k*0.62)}" {a}/>'
    if kind == "ctverecek":
        return f'<rect x="{_r(cx-k*0.55)}" y="{_r(cy-k*0.55)}" width="{_r(k*1.1)}" height="{_r(k*1.1)}" {a}/>'
    if kind == "trojuhelnik":
        return (f'<path d="M{cx} {_r(cy-k*0.72)} L{_r(cx+k*0.68)} {_r(cy+k*0.55)} '
                f'L{_r(cx-k*0.68)} {_r(cy+k*0.55)} Z" {a}/>')
    if kind == "kriz":
        return f'<path d="M{_r(cx-k*0.62)} {cy} h{_r(k*1.24)} M{cx} {_r(cy-k*0.62)} v{_r(k*1.24)}" {a}/>'
    if kind == "pulks":
        return f'<path d="M{_r(cx-k*0.62)} {cy} a{_r(k*0.62)} {_r(k*0.62)} 0 0 1 {_r(k*1.24)} 0" {a}/>'
    if kind == "vlnovka":
        return (f'<path d="M{_r(cx-k*0.75)} {cy} q{_r(k*0.36)} {_r(-k*0.62)} {_r(k*0.74)} 0 '
                f'q{_r(k*0.36)} {_r(k*0.62)} {_r(k*0.74)} 0" {a}/>')
    if kind == "hvezda":
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rr = k * 0.74 if i % 2 == 0 else k * 0.31
            pts.append(f"{_r(cx+rr*math.cos(ang))},{_r(cy+rr*math.sin(ang))}")
        return f'<polygon points="{" ".join(pts)}" {a}/>'
    if kind == "sipka":
        return (f'<path d="M{_r(cx-k*0.62)} {_r(cy+k*0.52)} L{cx} {_r(cy-k*0.62)} '
                f'L{_r(cx+k*0.62)} {_r(cy+k*0.52)} M{_r(cx-k*0.3)} {cy} h{_r(k*0.6)}" {a}/>')
    if kind == "klice":
        return (f'<circle cx="{_r(cx-k*0.36)}" cy="{cy}" r="{_r(k*0.3)}" {a}/>'
                f'<path d="M{_r(cx-k*0.06)} {cy} H{_r(cx+k*0.72)} M{_r(cx+k*0.46)} {cy} '
                f'v{_r(k*0.36)} M{_r(cx+k*0.7)} {cy} v{_r(k*0.3)}" {a}/>')
    if kind == "blesk":
        return (f'<path d="M{_r(cx+k*0.22)} {_r(cy-k*0.72)} L{_r(cx-k*0.36)} {_r(cy+k*0.1)} '
                f'L{_r(cx+k*0.06)} {_r(cy+k*0.1)} L{_r(cx-k*0.22)} {_r(cy+k*0.76)}" {a}/>')
    if kind == "oko":
        return (f'<path d="M{_r(cx-k*0.75)} {cy} q{_r(k*0.75)} {_r(-k*0.62)} {_r(k*1.5)} 0 '
                f'q{_r(-k*0.75)} {_r(k*0.62)} {_r(-k*1.5)} 0" {a}/>'
                f'<circle cx="{cx}" cy="{cy}" r="{_r(k*0.19)}" fill="{INK}"/>')
    if kind == "spirala":
        pts = [f"{_r(cx+(0.6+j*0.24)*math.cos(j*0.55))},{_r(cy+(0.6+j*0.24)*math.sin(j*0.55))}"
               for j in range(26)]
        return f'<path d="M{" L".join(pts)}" {a}/>'
    if kind == "pulkctverecek":
        return (f'<path d="M{_r(cx-k*0.58)} {_r(cy-k*0.58)} h{_r(k*1.16)} v{_r(k*1.16)} '
                f'h-{_r(k*1.16)} Z M{_r(cx-k*0.58)} {_r(cy-k*0.58)} v{_r(k*1.16)} h{_r(k*0.58)}" {a}/>')
    if kind == "pavouk":
        out = f'<circle cx="{cx}" cy="{cy}" r="{_r(k*0.26)}" {a}/>'
        for i in range(6):
            ang = i * math.pi / 3
            out += (f'<path d="M{cx} {cy} L{_r(cx+k*0.72*math.cos(ang))} '
                    f'{_r(cy+k*0.72*math.sin(ang))}" {_g(sw=1.5)}/> ')
        return out
    if kind == "mespicek":
        return (f'<path d="M{_r(cx+k*0.3)} {_r(cy-k*0.62)} a{_r(k*0.62)} {_r(k*0.62)} 0 1 0 0 '
                f'{_r(k*1.24)} a{_r(k*0.44)} {_r(k*0.44)} 0 1 1 0 {_r(-k*1.24)} Z" {a}/>')
    return ""


def wire_panel(message, broken=(), w=520, seed=5, extra=3):
    """Svorky se symboly (1–12) ↔ kontrolky s písmeny.

    `broken` jsou ČÍSLA SVOREK od 1, u kterých je drát přepálený.
    Vrací mapování svorka→písmeno, aby šlo luštění strojově ověřit.
    """
    rnd = random.Random(seed)
    letters = list(message)
    n = len(letters)
    # kontrolky vpravo: písmena zprávy + návnady, vizuálně promíchaná
    lamp_letters = letters + ["Á", "É", "Ů"][:extra]
    lamp_letters = lamp_letters[:]
    rnd.shuffle(lamp_letters)
    # svorka i MUSÍ vést na kontrolku s i-tým písmenem ( jinak se šifra nedá luštit )
    by_letter = {}
    for j, L in enumerate(lamp_letters):
        by_letter.setdefault(L, []).append(j)
    assign, mapping = {}, {}
    for i, L in enumerate(letters):
        j = by_letter[L].pop(0)
        assign[i] = j
        mapping[i] = L
    assert len(mapping) == n
    top, bot = 26, 24
    ch = max(n, len(lamp_letters)) * 38
    Hh = top + ch + bot
    b = [f'<rect x="6" y="6" width="{w-12}" height="{Hh-12}" rx="7" fill="{PAPER}" '
         f'stroke="{INK}" stroke-width="2"/>',
         txt(66, 20, "SVORKA", size=10.5, weight="bold", spacing=1.5),
         txt(w - 66, 20, "KONTROLKA", size=10.5, weight="bold", spacing=1.5)]
    ly = {i: top + (i + 0.5) * ch / n for i in range(n)}
    ry = {j: top + (j + 0.5) * ch / len(lamp_letters) for j in range(len(lamp_letters))}
    # svislá kolmice každého drátu musí zůstat uvnitř mezi svorkami a kontrolkami,
    # jinak by se drát vracel přes sloupec se symboly (a nebylo by jasné, kde začíná)
    lo, hi = 132.0, w - 132.0
    midxs = [lo + (hi - lo) * i / max(1, n - 1) for i in range(n)]
    rnd.shuffle(midxs)
    broken0 = {b - 1 for b in broken}
    for i in range(n):
        j = assign[i]
        y1, y2, mx = ly[i], ry[j], midxs[i]
        if i in broken0:
            my = (y1 + y2) / 2
            d = f"M104 {_r(y1)} H{_r(mx)} V{_r(my-10)} M{_r(mx)} {_r(my+10)} V{_r(y2)} H{_r(w-104)}"
            b.append(f'<path d="{d}" {_g(sw=1.8, dash="7 4")}/>')
            b.append(f'<path d="M{_r(mx-7)} {_r(my-4)} l14 -7 M{_r(mx-7)} {_r(my+4)} l14 7" '
                     f'{_g(sw=1.7)}/>')
        else:
            b.append(f'<path d="M104 {_r(y1)} H{_r(mx)} V{_r(y2)} H{_r(w-104)}" {_g(sw=1.9)}/>')
    for i in range(n):
        y = ly[i]
        b.append(f'<rect x="94" y="{_r(y-4.5)}" width="10" height="9" fill="{INK}"/>')
        b.append(f'<circle cx="66" cy="{_r(y)}" r="17" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        b.append(sym_glyph(SYM_KINDS[i % len(SYM_KINDS)], 66, y, s=15))
        b.append(txt(32, y + 4.5, str(i + 1), size=13, weight="bold"))
    for j, L in enumerate(lamp_letters):
        y = ry[j]
        b.append(f'<rect x="{_r(w-104)}" y="{_r(y-4.5)}" width="10" height="9" fill="{INK}"/>')
        b.append(f'<circle cx="{_r(w-66)}" cy="{_r(y)}" r="17" fill="{PAPER}" stroke="{INK}" '
                 f'stroke-width="2"/>')
        b.append(txt(w - 66, y + 5.5, L, size=16, weight="bold"))
    return svg(w, Hh, "".join(b), cls="wire"), mapping


# ============================================================ kamera (CCTV)
def _scanlines(w, h, n=15):
    return "".join(f'<path d="M0 {_r(h*i/n)} H{w}" stroke="{INK}" stroke-width="0.5" opacity="0.16"/>'
                   for i in range(1, n))


def cctv(cam, w=252, h=170):
    scene, when, mirror = cam["scene"], cam["time"], cam.get("mirror", False)
    floor = h * 0.76
    inner = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{PAPER}"/>',
             f'<path d="M0 {_r(floor)} H{w}" {_g(sw=1.8)}/>']
    if scene in ("vitrina_plna", "vitrina_prazdna"):
        vx, vy, vw, vh = w * 0.44, h * 0.28, w * 0.28, h * 0.46
        inner.append(f'<rect x="{_r(vx)}" y="{_r(vy)}" width="{_r(vw)}" height="{_r(vh)}" '
                     f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        inner.append(f'<rect x="{_r(vx-5)}" y="{_r(vy+vh)}" width="{_r(vw+10)}" height="9" fill="{INK}"/>')
        if scene == "vitrina_plna":
            inner.append(goose(vx + vw * 0.48, vy + vh * 0.82, 0.95))
            inner.append(f'<rect x="{_r(vx+vw+10)}" y="{_r(vy+vh*0.28)}" width="8" '
                         f'height="{_r(vh*0.44)}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
            inner.append(f'<path d="M{_r(vx+vw)} {_r(vy+vh*0.5)} h10" {_g(sw=2)}/>')
        else:
            inner.append(f'<path d="M{_r(vx+vw)} {_r(vy+vh*0.10)} l28 -6 v{_r(vh*0.62)} l-28 5" '
                         f'{_g(sw=2)}/>')
            inner.append(f'<path d="M{_r(vx+vw*0.22)} {_r(vy+vh-5)} q{_r(vw*0.5)} -11 '
                         f'{_r(vw*0.56)} 0" {_g(sw=1.4)}/>')
            inner.append(f'<path d="M{_r(vx+vw*0.1)} {_r(floor+8)} q10 -8 22 -2" {_g(sw=1.3, dash="3 3")}/>')
        px, py, pw2, ph2 = w * 0.055, h * 0.20, w * 0.20, h * 0.52
        inner.append(f'<rect x="{_r(px)}" y="{_r(py)}" width="{_r(pw2)}" height="{_r(ph2)}" '
                     f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        inner.append(f'<path d="M{_r(px)} {_r(py)} l{_r(pw2)} {_r(ph2)} M{_r(px+pw2)} {_r(py)} '
                     f'l-{_r(pw2)} {_r(ph2)}" {_g(sw=0.7, op=0.45)}/>')
        inner.append(txt(px + pw2 / 2, py + ph2 + 12, "PLAKÁT", size=8.5, weight="bold"))
    elif scene == "satna":
        for i in range(5):
            x = w * (0.13 + i * 0.185)
            inner.append(f'<path d="M{_r(x)} {_r(h*0.28)} v9 q0 5 5 5" {_g(sw=1.9)}/>')
            inner.append(txt(x, h * 0.25, str(8 + i), size=8.5))
        x = w * (0.13 + 4 * 0.185)
        inner.append(f'<rect x="{_r(x-10)}" y="{_r(h*0.44)}" width="21" height="27" rx="7" fill="{INK}"/>')
        inner.append(f'<path d="M{_r(x-10)} {_r(h*0.48)} l-6 -7 M{_r(x+11)} {_r(h*0.48)} l6 -7" '
                     f'{_g(sw=1.7)}/>')
        inner.append(txt(x, h * 0.90, "háček 12", size=9, weight="bold"))
    elif scene == "pes":
        gx = w * 0.60
        inner.append(f'<path d="M{_r(gx)} {_r(h*0.16)} V{_r(floor)} M{_r(w*0.95)} {_r(h*0.16)} '
                     f'V{_r(floor)} M{_r(gx)} {_r(h*0.26)} H{_r(w*0.95)}" {_g(sw=2.3)}/>')
        for i in range(5):
            x = gx + (w * 0.95 - gx) * (i + 0.5) / 5
            inner.append(f'<path d="M{_r(x)} {_r(h*0.26)} V{_r(floor-3)}" {_g(sw=1.4)}/>')
        inner.append(figure("pes", w * 0.24, floor - 3, 1.1))
        inner.append(txt(w * 0.78, h * 0.14, "BRANKA", size=8.5, weight="bold"))
        inner.append(f'<path d="M{_r(gx)} {_r(h*0.55)} a5 5 0 0 0 0 8" {_g(sw=2.4)}/>')
    else:
        who = {"paka": ("paka", 0.52), "peprna_tucny": ("peprna", 0.36), "hrachovec": ("hrachovec", 0.54)}
        who2 = {"peprna_tucny": ("tucny", 0.62)}
        k, xp = who[scene]
        inner.append(figure(k, w * xp, floor, 1.3))
        if scene in who2:
            k2, xp2 = who2[scene]
            inner.append(figure(k2, w * xp2, floor, 1.3))
        inner.append(f'<path d="M{_r(w*0.06)} {_r(h*0.18)} V{_r(floor)} '
                     f'M{_r(w*0.82)} {_r(h*0.18)} V{_r(floor)} M{_r(w*0.82)} {_r(h*0.18)} '
                     f'H{_r(w*0.98)}" {_g(sw=2)}/>')
        if scene == "paka":
            # pult pokladny: postava se kreslí PŘED pultem, tedy je vidět jen
            # od pasu výš — stojí za ním, ne na něm
            cx0, cw2 = w * 0.06, w * 0.26
            top = floor - h * 0.17
            inner.append(figure("peprna", cx0 + cw2 * 0.5, top + 4, 0.95))
            inner.append(f'<rect x="{_r(cx0)}" y="{_r(top)}" width="{_r(cw2)}" '
                         f'height="{_r(h * 0.17)}" fill="{PAPER}" stroke="{INK}" '
                         f'stroke-width="2"/>')
            inner.append(txt(cx0 + cw2 / 2, top + h * 0.115, "PULT", size=8, weight="bold"))
    inner.append(_scanlines(w, h))
    stamp = (f'<rect x="{_r(w-100)}" y="6" width="94" height="21" fill="{PAPER}" stroke="{INK}" '
             f'stroke-width="1.4"/>' + txt(w - 53, 22, when, size=14.5, weight="bold", family=MONO))
    lab = txt(9, 21, f"KAM {cam['n']} · {cam['room']}", size=9, anchor="start", weight="bold")
    body = "".join(inner) + lab + stamp
    if mirror:
        body = f'<g transform="translate({w},0) scale(-1,1)">{body}</g>'
    frame = (f'<rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>')
    return svg(w, h, body + frame, cls="cctv")


# ============================================================ mapa zámku
def map_geom(w=560, h=372):
    """Geometrie půdorysu JAKO DATA.

    Kreslí ji chateau_map() a zároveň ji kontroluje build_all.py — aby se nemohlo
    stát, že mapa ukazuje něco jiného, než na čem stojí obvinění. Úhly kamer jsou
    ve stupních, 0° je východ, klesá se po směru hodinových ručiček (y roste dolů).
    """
    gx0, gy0 = 42, 30
    cw, chh = (w - 62) / 6, (h - 66) / 5
    R = {}

    def room(col, row, cspan, rspan, name, sub=""):
        R[name] = dict(x=gx0 + col * cw, y=gy0 + row * chh, w=cw * cspan,
                       h=chh * rspan, sub=sub)

    room(0, 0, 1.5, 1, "POKLADNA", "hlavní vchod")
    room(1.5, 0, 1.5, 1, "KAVÁRNA", "stánek U Tučných")
    room(3, 0, 1.75, 1, "ŠATNA", "skříňky 1–60")
    room(4.75, 0, 1.25, 1, "KANCELÁŘ", "Hrachovec")
    room(0, 1, 6, 0.8, "CHODBA", "")
    room(0, 1.8, 1.4, 1.65, "SÁL 1", "radiátor")
    room(1.4, 1.8, 1.3, 1.65, "SÁL 2", "katalogy")
    room(2.7, 1.8, 2.2, 1.65, "SÁL 3", "")
    room(4.9, 1.8, 1.1, 1.65, "DÍLNA", "háček s klíči")
    room(0, 3.45, 1.7, 1.55, "KOTELNA", "")
    room(1.7, 3.45, 1.5, 1.55, "SKLAD", "")
    room(3.2, 3.45, 1.7, 1.55, "ZAHRADA")
    room(4.9, 3.45, 1.1, 1.55, "SKLEP", "")

    s3, satna, chodba, zahrada = R["SÁL 3"], R["ŠATNA"], R["CHODBA"], R["ZAHRADA"]
    # vitrína nízko ve sále, aby název místnosti zůstal čitelný
    vit = dict(x=s3["x"] + s3["w"] * 0.28, y=s3["y"] + s3["h"] * 0.56, w=30, h=20)
    vit["cx"], vit["cy"] = vit["x"] + vit["w"] / 2, vit["y"] + vit["h"] / 2
    # plakát u severní zdi a ZA ním slepý kout, v němž jsou i zadní dveře
    plaque = dict(x=s3["x"] + s3["w"] - cw * 0.70, y=s3["y"] + 4, w=cw * 0.16,
                  h=s3["h"] * 0.58)
    blind = dict(x=plaque["x"] + plaque["w"], y=s3["y"] + 4,
                 w=s3["w"] - (plaque["x"] - s3["x"]) - plaque["w"], h=plaque["h"])
    blind["cx"], blind["cy"] = blind["x"] + blind["w"] / 2, blind["y"] + blind["h"] / 2
    # zadní chodba: slepý kout -> skrz chodbu -> zadní stěna šatny
    # (dveře musí zůstat uvnitř slepého koutu i uvnitř šatny)
    dx = min(max(blind["cx"], satna["x"] + 8), satna["x"] + satna["w"] - 8)
    passage = dict(x=dx, y_top=satna["y"] + satna["h"], y_bot=s3["y"] + 4)
    # dveře: každá místnost musí mít východ a každé dveře musí sedět PŘÍMO NA ZDI
    # dvou místností (nebo na vnější zdi budovy — tam jen hlavní vchod a branka).
    # At = zlomek délky stěny, v níž dveře sedí.
    doors = []

    def door(room, side, at, kind="door", w=24):
        r = R[room]
        if side in "ns":
            d = dict(x=r["x"] + r["w"] * at, w=w, o="h")
            d["y"] = r["y"] if side == "n" else r["y"] + r["h"]
        else:
            d = dict(y=r["y"] + r["h"] * at, w=w, o="v")
            d["x"] = r["x"] if side == "w" else r["x"] + r["w"]
        d.update(kind=kind, room=room, side=side)
        doors.append(d)

    door("POKLADNA", "w", 0.62)                       # hlavní vchod = zámek 1
    door("POKLADNA", "s", 0.80)                       # a jedny dveře vedou do chodby
    door("KAVÁRNA", "s", 0.50)
    door("ŠATNA", "s", 0.35)                          # jedny do chodby, dvířka do mezipatří má zvlášť
    door("KANCELÁŘ", "s", 0.50)                       # jedny jediné, a ty hlídá kamera 2
    for sale, at in (("SÁL 1", 0.55), ("SÁL 2", 0.50), ("SÁL 3", 0.35), ("DÍLNA", 0.50)):
        door(sale, "n", at)                           # každá hala má JEDNY dveře, a to do chodby
    door("KOTELNA", "n", 0.50)
    door("SKLAD", "n", 0.45)
    door("SKLEP", "n", 0.50)
    door("ZAHRADA", "s", 0.25, kind="gate", w=28)     # branka = zámek 2, hlídá ji kamera 4

    # kamery: každá je v rohové míse místnosti `inroom` a vidí jen do ní
    cams = [
        dict(n=1, inroom="SÁL 3", x=s3["x"] + 9, y=s3["y"] + s3["h"] * 0.18,
             a0=38, spread=74, r=108),
        dict(n=2, inroom="CHODBA", x=gx0 + 3 * cw, y=chodba["y"] + chodba["h"] * 0.5,
             a0=0, spread=132, r=230),
        dict(n=3, inroom="POKLADNA", x=gx0 + 9, y=gy0 + 7, a0=48, spread=82, r=104),
        # kamera 4 sedí v severním rohu zahrady a hledí k brance — aby u ní fakticky
        # byla (viz fakt 19:41, že u branky prošel jen pes)
        dict(n=4, inroom="ZAHRADA", x=zahrada["x"] + zahrada["w"] - 10,
             y=zahrada["y"] + 10, a0=139, spread=95, r=172),
    ]
    return dict(R=R, gx0=gx0, gy0=gy0, cw=cw, chh=chh, w=w, h=h, vit=vit,
                plaque=plaque, blind=blind, passage=passage, cams=cams, doors=doors,
                okno=dict(x=gx0 + 3.55 * cw, y=s3["y"] + s3["h"], w=cw * 0.85))


def _in_wedge(cam, px, py):
    """Vidí kamera bod? Musí být do dálky i do úhlu záběru."""
    dx, dy = px - cam["x"], py - cam["y"]
    if (dx * dx + dy * dy) ** 0.5 > cam["r"]:
        return False
    ang = math.degrees(math.atan2(dy, dx))
    d = (ang - cam["a0"] + 540) % 360 - 180       # odchylka od osy záběru
    return abs(d) <= cam["spread"] / 2


def sees(G, cam, px, py):
    """Vidí kamera bod? Musí být uvnitř záběru A uvnitř místnosti, v níž kamera
    sedí — zeď je zeď a to je celý smysl slepého koutu."""
    r = G["R"][cam["inroom"]]
    if not (r["x"] <= px <= r["x"] + r["w"] and r["y"] <= py <= r["y"] + r["h"]):
        return False
    return _in_wedge(cam, px, py)


def room_coord(G, name):
    """Souřadnice místnosti ve smyslu legendy mapy (sloupec A–F + řada 1–5)."""
    r = G["R"][name]
    cx = (r["x"] + r["w"] / 2 - G["gx0"]) / G["cw"]
    cy = (r["y"] + r["h"] / 2 - G["gy0"]) / G["chh"]
    return "ABCDEF"[min(5, int(cx))] + str(min(5, int(cy) + 1))


def _arc(cx, cy, rad, a_from, a_to, n=14):
    """Čtvrtkruh jako lomená čára — žádná hádanka kolem sweep flagu SVG."""
    step = (a_to - a_from) / n
    pts = [(cx + rad * math.cos(math.radians(a_from + step * i)),
            cy + rad * math.sin(math.radians(a_from + step * i))) for i in range(n + 1)]
    return "M" + " L".join(f"{_r(px)} {_r(py)}" for px, py in pts)


def chateau_map(w=560, h=372):
    G = map_geom(w, h)
    gx0, gy0, cw, chh, R = G["gx0"], G["gy0"], G["cw"], G["chh"], G["R"]
    b = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{PAPER}"/>']
    for i in range(7):
        b.append(f'<path d="M{_r(gx0+i*cw)} {gy0} V{_r(gy0+5*chh)}" stroke="{INK}" '
                 f'stroke-width="0.5" opacity="0.22"/>')
    for i in range(6):
        b.append(f'<path d="M{gx0} {_r(gy0+i*chh)} H{_r(gx0+6*cw)}" stroke="{INK}" '
                 f'stroke-width="0.5" opacity="0.22"/>')
    for i, L in enumerate("ABCDEF"):
        b.append(txt(gx0 + cw * (i + 0.5), gy0 - 9, L, size=13, weight="bold"))
    for i in range(5):
        b.append(txt(gx0 - 15, gy0 + chh * (i + 0.62), str(i + 1), size=13, weight="bold"))
    # 1) místnosti
    for name, r in R.items():
        b.append(f'<rect x="{_r(r["x"])}" y="{_r(r["y"])}" width="{_r(r["w"])}" '
                 f'height="{_r(r["h"])}" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>')
    # 2) záběry kamer, oříznuté po místnosti, ve které kamera sedí
    for cam in G["cams"]:
        rr, room = cam["r"], R[cam["inroom"]]
        a1 = math.radians(cam["a0"] - cam["spread"] / 2)
        a2 = math.radians(cam["a0"] + cam["spread"] / 2)
        wedge = (f'<path d="M{_r(cam["x"])} {_r(cam["y"])} '
                 f'L{_r(cam["x"]+rr*math.cos(a1))} {_r(cam["y"]+rr*math.sin(a1))} '
                 f'A{rr} {rr} 0 0 1 {_r(cam["x"]+rr*math.cos(a2))} {_r(cam["y"]+rr*math.sin(a2))} Z" '
                 f'fill="{INK}" opacity="0.10" stroke="{INK}" stroke-width="0.8" '
                 f'stroke-dasharray="3 3"/>')
        b.append(f'<clipPath id="mapclip{cam["n"]}"><rect x="{_r(room["x"])}" '
                 f'y="{_r(room["y"])}" width="{_r(room["w"])}" '
                 f'height="{_r(room["h"])}"/></clipPath>')
        b.append(f'<g clip-path="url(#mapclip{cam["n"]})">{wedge}</g>')
    # 3) inventář: plakát, slepý kout, vitrína, okno
    pl, bl = G["plaque"], G["blind"]
    b.append(f'<rect x="{_r(bl["x"])}" y="{_r(bl["y"])}" width="{_r(bl["w"])}" '
             f'height="{_r(bl["h"])}" fill="{INK}" opacity="0.10"/>')
    b.append(f'<rect x="{_r(pl["x"])}" y="{_r(pl["y"])}" width="{_r(pl["w"])}" '
             f'height="{_r(pl["h"])}" fill="{INK}" opacity="0.85"/>')
    b.append(txt(bl["x"] + bl["w"] / 2, bl["y"] + bl["h"] * 0.42, "SLEPÝ", size=8, weight="bold"))
    b.append(txt(bl["x"] + bl["w"] / 2, bl["y"] + bl["h"] * 0.42 + 10, "KOUT", size=8, weight="bold"))
    b.append(txt(pl["x"] + pl["w"] / 2, pl["y"] + pl["h"] + 10, "PLAKÁT", size=7, weight="bold"))
    v = G["vit"]
    s3 = R["SÁL 3"]
    b.append(f'<rect x="{_r(v["x"])}" y="{_r(v["y"])}" width="{_r(v["w"])}" '
             f'height="{_r(v["h"])}" fill="{INK}"/>')
    b.append(goose(v["x"] + v["w"] * 0.5, v["y"] - 1, 0.42))
    b.append(txt(v["cx"], v["y"] + v["h"] + 12, "VITRÍNA 3", size=9, weight="bold"))
    b.append(txt(s3["x"] + s3["w"] / 2, s3["y"] + 16, "SÁL 3", size=11.5, weight="bold"))
    ok = G["okno"]
    b.append(f'<path d="M{_r(ok["x"])} {_r(ok["y"])} h{_r(ok["w"])}" stroke="{INK}" stroke-width="6"/>')
    b.append(txt(ok["x"] + ok["w"] / 2, ok["y"] + 13, "OKNO", size=9, weight="bold"))
    # 3b) dveře: ve zdi je vyříznutá mezera, list ukazuje, kterým směrem se otevírá
    for d in G["doors"]:
        hw, ww = d["w"] / 2, d["w"]
        iy = 1 if d["side"] == "n" else -1        # směr DO místnosti (severná zeď je nad ní)
        ix = 1 if d["side"] == "w" else -1
        if d["o"] == "h":
            x0, x1, yy = d["x"] - hw, d["x"] + hw, d["y"]
            out = [f'<rect x="{_r(x0 - 1.8)}" y="{_r(yy - 3.4)}" '
                   f'width="{_r(ww + 3.6)}" height="6.8" fill="{PAPER}"/>']
            posts = [f'<circle cx="{_r(e)}" cy="{_r(yy)}" r="1.7" fill="{INK}"/>'
                     for e in (x0, x1)]
            if d["kind"] == "gate":               # branka = dvě křídla, otevírá se ven
                o = -iy
                out.append(f'<path d="M{_r(x0)} {_r(yy)} V{_r(yy + o * ww * 0.45)} '
                           f'M{_r(x1)} {_r(yy)} V{_r(yy + o * ww * 0.45)}" stroke="{INK}" '
                           f'stroke-width="1.9" stroke-linecap="round"/>')
            else:
                out.append(f'<path d="M{_r(x0)} {_r(yy)} V{_r(yy + iy * ww)}" '
                           f'stroke="{INK}" stroke-width="1.9" stroke-linecap="round"/>')
                out.append(f'<path d="{_arc(x0, yy, ww, 90 if iy > 0 else -90, 0)}" '
                           f'{_g(sw=0.9, op=0.7)}/>')
        else:
            y0, y1, xx = d["y"] - hw, d["y"] + hw, d["x"]
            out = [f'<rect x="{_r(xx - 3.4)}" y="{_r(y0 - 1.8)}" width="6.8" '
                   f'height="{_r(ww + 3.6)}" fill="{PAPER}"/>']
            posts = [f'<circle cx="{_r(xx)}" cy="{_r(e)}" r="1.7" fill="{INK}"/>'
                     for e in (y0, y1)]
            if d["kind"] == "gate":
                o = -ix
                out.append(f'<path d="M{_r(xx)} {_r(y0)} H{_r(xx + o * ww * 0.45)} '
                           f'M{_r(xx)} {_r(y1)} H{_r(xx + o * ww * 0.45)}" stroke="{INK}" '
                           f'stroke-width="1.9" stroke-linecap="round"/>')
            else:
                out.append(f'<path d="M{_r(xx)} {_r(y0)} H{_r(xx + ix * ww)}" '
                           f'stroke="{INK}" stroke-width="1.9" stroke-linecap="round"/>')
                out.append(f'<path d="{_arc(xx, y0, ww, 0 if ix > 0 else 180, 90)}" '
                           f'{_g(sw=0.9, op=0.7)}/>')
        b.append("".join(out + posts))
        if d["kind"] == "gate":
            # popisek DOvnitř (křídla se otevírají ven, tam by si liboval)
            gy = d["y"] + (-10 if d["side"] == "s" else 14) if d["o"] == "h" else d["y"]
            gx = d["x"] if d["o"] == "h" else d["x"] + (-14 if d["side"] == "e" else 14)
            b.append(txt(gx, gy, "BRANKA", size=8, weight="bold"))
    # 4) mezipatří: dvířka ze slepého koutu vedou ZA ZDÍ chodby do podlahy
    #    šatny. Chodbou se neprochází, proto kameře 2 nikdo nezavadí.
    p = G["passage"]
    ch = R["CHODBA"]
    b.append(f'<path d="M{_r(p["x"]-5)} {_r(p["y_top"])} V{_r(p["y_bot"])} '
             f'M{_r(p["x"]+5)} {_r(p["y_top"])} V{_r(p["y_bot"])}" {_g(sw=1.2, dash="5 4")}/>')
    # dvířka jsou jen dvoje — jedny ve slepém koutu, druhé v podlaze šatny
    for yy in (p["y_top"], p["y_bot"]):
        b.append(f'<path d="M{_r(p["x"]-11)} {_r(yy)} h22" stroke="{INK}" '
                 f'stroke-width="3.4" stroke-linecap="round"/>')
    b.append(txt(p["x"] - 11, ch["y"] + ch["h"] * 0.42, "mezipatří", size=8, anchor="end"))
    b.append(txt(p["x"] - 11, ch["y"] + ch["h"] * 0.42 + 9, "za zdí chodby", size=8, anchor="end"))
    # 5) ostatní popisky + kamery navrch, ať nepřekáží názvům
    for name, r in R.items():
        if name == "SÁL 3":
            continue
        b.append(txt(r["x"] + r["w"] / 2, r["y"] + r["h"] / 2, name, size=11.5, weight="bold"))
        if r["sub"]:
            b.append(txt(r["x"] + r["w"] / 2, r["y"] + r["h"] / 2 + 13, r["sub"], size=9))
    for cam in G["cams"]:
        b.append(f'<circle cx="{_r(cam["x"])}" cy="{_r(cam["y"])}" r="8.5" fill="{PAPER}" '
                 f'stroke="{INK}" stroke-width="2"/>')
        b.append(txt(cam["x"], cam["y"] + 3.6, str(cam["n"]), size=10.5, weight="bold"))
    b.append(txt(w - 4, h - 5, "Souřadnice: sloupec A–F + řada 1–5, např. D3 = Sál 3",
                 size=9, anchor="end"))
    return svg(w, h, "".join(b), cls="map")


# ============================================================ stopy a měřítko
def stain_layout(real_mm=420, dot_mm=48, w=560, n=7):
    """Rozvržení pruhu skvrn. Pravítko i skvrny vzešly z JEDNÉHO měřítka —
    dítě změří skvrnu pravítkem na papíře a stejnou délku najde na pravítku."""
    scale = (w - 64) / real_mm
    rr = dot_mm * scale / 2
    step = 2 * rr + max(16, rr * 0.45)
    return dict(scale=scale, rr=rr, step=step, n=n, real_mm=real_mm, w=w,
                xs=[32 + rr + i * step for i in range(n)], span=real_mm * scale)


def stain_strip(real_mm=420, dot_mm=48, w=560, h=175, n=7):
    """Dva pruhy kulatých skvrn + pravítko ve STEJNÉM měřítku."""
    L = stain_layout(real_mm, dot_mm, w, n)
    rr, xs = L["rr"], L["xs"]
    y1, y2, my = 74, 140, 26
    b = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{PAPER}"/>']
    # pravítko nahoře: co je na papíře, to platí i pro skvrny
    b.append(f'<path d="M32 {_r(my)} H{_r(32 + L["span"])}" {_g(sw=2)}/>')
    for mm in range(0, int(real_mm) + 1, 10):
        x = 32 + mm * L["scale"]
        b.append(f'<path d="M{_r(x)} {_r(my)} v{11 if mm % 50 == 0 else 6}" {_g(sw=1.5)}/>')
        if mm % 50 == 0:
            b.append(txt(x, my - 9, str(mm), size=9))
    b.append(txt(32 + L["span"] + 13, my + 4, "mm", size=10, weight="bold", anchor="start"))
    b.append(txt(32, y1 - rr - 4, "pruh 1", size=9, anchor="start"))
    b.append(txt(32, y2 - rr - 4, "pruh 2", size=9, anchor="start"))
    for x in xs:
        for yy in (y1, y2):
            b.append(f'<circle cx="{_r(x)}" cy="{_r(yy)}" r="{_r(rr)}" fill="{PAPER}" '
                     f'stroke="{INK}" stroke-width="1.9"/>')
            b.append(f'<circle cx="{_r(x)}" cy="{_r(yy)}" r="{_r(rr * 0.42)}" '
                     f'fill="{INK}" opacity="0.22"/>')
    for yy in (y1, y2):
        b.append(f'<path d="M{_r(xs[0])} {_r(yy)} H{_r(xs[-1])}" '
                 f'{_g(sw=0.8, dash="2 5", op=0.5)}/>')
    return svg(w, h, "".join(b), cls="stains")


def boot_prints(w=560, h=104, n=4):
    """Nastrčené šlépeje: stejně daleko, stejně hluboké = nikdo tak nechodí."""
    b = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{PAPER}"/>']
    xs = [56 + i * (w - 120) / (n - 1) for i in range(n)]
    for i, x in enumerate(xs):
        b.append(f'<path d="M{_r(x)} {_r(h*0.70)} q-12 -4 -11 -18 q1 -15 11 -16 q12 1 12 17 '
                 f'q0 14 -12 17 z" fill="{INK}" opacity="0.82"/>')
        b.append(f'<ellipse cx="{_r(x-1)}" cy="{_r(h*0.29)}" rx="9.5" ry="6.5" fill="{INK}" '
                 f'opacity="0.82"/>')
        if i < n - 1:
            b.append(f'<path d="M{_r(x+17)} {_r(h*0.48)} H{_r(xs[i+1]-19)}" '
                     f'{_g(sw=1.1, dash="4 4")}/>')
            b.append(txt((x + xs[i + 1]) / 2, h * 0.43, "stejný krok", size=9))
    b.append(txt(w / 2, h - 3, "Každá stopa je stejně hluboká a každý krok stejně dlouhý.",
                 size=10))
    return svg(w, h, "".join(b), cls="boots")
