#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""preview.py — vykreslí vybrané grafiky do PNG, ať se na ne dá podívat.

Spusť:  python3 build/preview.py        (vypíše cesty k PNG)
Grafiky se routují stejným kódem jako skutečné listy, tedy je vidět přesně to,
co se vytiskne. Pouze pro kontrolu — listy se tisknou z HTML.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import case_data as D
import svg_parts as S
from svg_parts import (boot_prints, chateau_map, cctv, key_svg, maze_svg,
                       padlock, pigpen_legend, pigpen_message_svg, stain_strip,
                       wire_panel)
import build_all as B

OUTD = "/tmp/preview"
os.makedirs(OUTD, exist_ok=True)


def standalone(s, scale=4):
    """fig SVG (width=100%) -> samostatný dokument o velikosti viewBoxu*scale px."""
    if not s.startswith("<svg"):
        s = s[s.index("<svg"):]
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    w, h = float(vb.group(1)), float(vb.group(2))
    s = s.replace('width="100%"', f'width="{w * scale:.0f}" height="{h * scale:.0f}"', 1)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + s


def render(name, markup):
    p = os.path.join(OUTD, name + ".svg")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(markup)
    png = os.path.join(OUTD, name + ".png")
    subprocess.run(["magick", p, "-background", "white", "-flatten", png],
                   check=True, stderr=subprocess.DEVNULL)
    return png


def main():
    panel, _ = wire_panel(D.WIRE_MESSAGE, broken=tuple(D.WIRE_BROKEN), w=520, seed=5)
    msg, _ = pigpen_message_svg(D.PIGPEN_MESSAGE, w=470, lh=34, glyph=11)
    mz, _ = maze_svg(start_label="SÁL 3", end_label="ŠATNA", **B.MAZE)
    items = {
        "mapa": chateau_map(),
        "vcelin_klic": pigpen_legend(500, 36),
        "vcelin_vzkaz": msg,
        "bludiste": mz,
        "draty": panel,
        "zamek4": padlock("4", B.LOCK_BITS[4], shape="rect"),
        "zamek3": padlock("3", B.LOCK_BITS[3], shape="shield"),
        "zamek2": padlock("2", B.LOCK_BITS[2], shape="round"),
        "skvrny": stain_strip(dot_mm=D.MEASURE_MM),
        "blato": boot_prints(w=560, h=104),
    }
    for i, cam in enumerate(D.CAMERAS):
        items[f"kamera{cam['n']}_{i}"] = cctv(cam)
    for kind in ("VLNA", "SMYČKA", "VÍŘ"):
        items[f"otisk_{kind}"] = S.fingerprint(kind, seed=104)
    for who, key in B.WHO_FIG.items():
        items[f"posta_{key}"] = (f'<svg xmlns="http://www.w3.org/2000/svg" width="60mm" '
                                 f'height="30mm" viewBox="0 0 220 110">'
                                 f'<rect width="220" height="110" fill="#fff"/>'
                                 + S.figure(key, 40, 100, 1.6)
                                 + S.figure("pes", 150, 100, 1.6) + "</svg>")

    made = []
    for name, markup in items.items():
        sc = 3 if name in ("bludiste", "draty", "mapa") else 4
        made.append(render(name, standalone(markup, sc)))
    sheet = os.path.join(OUTD, "_kontakt.png")
    subprocess.run(["magick", "montage", "-background", "#eeeeee", "-tile", "4x",
                    "-geometry", "+6+6", "-label", "%t", *made, sheet],
                   check=True, stderr=subprocess.DEVNULL)
    print(sheet)
    for p in made:
        print(p)


if __name__ == "__main__":
    main()
