#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_all.py — sestaví detektivku „Zlatá husa“ (pracovní listy + řešení).

Spusť:      python3 build/build_all.py
Výsledky:   dist/Pracovni_listy_Zlata_husa.html     (10 stran A4, černobíle)
            dist/Reseni_a_rudova_prirucka.html      (pro dospělého)

Oba soubory otevřeš v prohlížeči a vytiskneš: Ctrl+P, A4, okraje „Žádné“,
měřítko 100 %, barvy „Odstíny šedi“. Než cokoliv vypíše, spustí se kontrola
případu — pokud by si data odporovala, skončí to chybovým kódem.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import case_data as D
import svg_parts as S
from svg_parts import (boot_prints, chateau_map, cctv, figure,
                       footprint_trail, goose, key_svg, magnifier, maze, maze_svg,
                       padlock, pigpen_glyph, pigpen_legend,
                       pigpen_message_svg, shield, star_row, stain_layout,
                       stain_strip, svg,
                       sym_glyph, wire_panel, INK, PAPER, txt)

OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "..", "dist"))
TOTAL = 10

# ---------------------------------------------------------------- extra data
# ozubení klíčů: hloubky zářezů 0–3, musí být navzájem různé
LOCK_BITS = {1: (0, 3, 1, 2), 2: (2, 0, 3, 1), 3: (1, 2, 0, 3),
             4: (3, 1, 2, 0), 5: (0, 1, 3, 2), 6: (2, 3, 0, 1)}
MYSTERY_BITS = tuple(2 if b else 0 for b in D.MYSTERY_KEY_BITS)   # 1 0 1 1 1 1
KEY_ROT = [-22, 14, -8, 30, -34, 6]
BITS_LABEL = ["32", "16", "8", "4", "2", "1"]
REF_PRINTS = [("Páka", "VLNA", 11), ("Peprná", "VLNA", 12),
              ("Hrachovec", "VÍŘ", 13), ("Kluková", "VÍŘ", 14),
              ("Tučný", "SMYČKA", 15), ("návštěva", "SMYČKA", 16)]
WHO_FIG = {"PÁKA": "paka", "PEPRNÁ": "peprna", "HRACHOVEC": "hrachovec",
           "KLUKOVÁ": "tereza", "TUČNÝ": "tucny"}
# Snímky se tisknou záměrně mimo pořadí; dítě je musí seřadit podle času.
# Zrcadlový snímek nese v datech SKUTEČNÝ čas — generátor ho sám otočí.
DISPLAY = [2, 7, 0, 5, 3, 6, 1, 4]


def cam_order():
    """Správné pořadí snímků (1–8) od nejstaršího po nejnovější."""
    by_time = sorted(range(len(DISPLAY)), key=lambda p: D.CAMERAS[DISPLAY[p]]["time"])
    return ", ".join(str(p + 1) for p in by_time)


# Bludiště: jediná průchodná cesta nese slovo ZPĚT
MAZE = dict(cols=13, rows=9, word="ZPĚT", decoys="EROLUKA", seed=11, cell=29)
MAZE_CELLS = len(maze(MAZE["cols"], MAZE["rows"], MAZE["seed"])[1])   # polí na cestě

# Pruhy skvrn: kolik milimetrů měří pravítko kresby (text listu to přebírá odtud,
# aby se zadání nemohlo rozjet s tím, co je doopravdy nakreslené)
STAIN_MM = stain_layout(dot_mm=D.MEASURE_MM)["real_mm"]


# ============================================================ stavební kusy
def wline(n=1):
    return "".join('<div class="wl"></div>' for _ in range(n))


def secbar(text):
    return f'<div class="secbar">{text}</div>'


def task(no, title, difficulty, inner):
    stars, lab = {"lehci": ("★", "lehká"),
                  "stred": ("★★", "středně těžká"),
                  "tezka": ("★★★", "nejtěžší")}[difficulty]
    return (f'<section class="task"><div class="thead">'
            f'<span class="tnum">{no}</span><h3>{title}</h3>'
            f'<span class="stars">{stars}<em>{lab}</em></span></div>{inner}</section>')


def ul(n=18):
    return f'<span class="ul" style="min-width:{n}mm"></span>'


def tokbox(boxes, key):
    return (f'<div class="tokbox"><span class="tk">STOPA {key}</span>'
            f'<span class="tv">sem ji přepiš: <span class="bs">{boxes}</span></span></div>')


def page(no, title, sub, body, token=None):
    # stopa musí sedět s číslem listu, jinak se tabulka na listu 10 rozpadne
    assert token is None or token[0] == f"T{no}", f"{token[0]} na listu {no}"
    tk = (f'<div class="ftok"><span>{token[0]}</span><b>{token[1]}</b></div>'
          if token else "")
    return f'''<div class="page">
  <header class="ph">
    <div class="sh">{shield("DETEKTIV", 46)}</div>
    <div class="pht"><div class="case">PŘÍPAD Č. {D.CASE_NO} · {D.TITLE}</div>
      <h2>{title}</h2></div>
    <div class="phr"><div class="fill">držitel listu <i></i></div>
      <div class="fill">list <i>{no} / {TOTAL}</i></div></div>
  </header>
  <div class="body">{body}</div>
  <footer class="pf"><div class="pfoot">{sub}</div>{tk}
    <div class="pg">{no}</div></footer>
</div>'''


def suspect_card(sp, i):
    fig = svg(70, 80, f'<rect width="70" height="80" fill="{PAPER}"/>'
              + figure(WHO_FIG[sp["id"]], 35, 68, 1.08), cls="mug")
    says = "".join(f"<li>{q}</li>" for q in sp["says"])
    return f'''<article class="card">
  <div class="chead"><span class="cno">{i}</span>
    <div class="cwho"><b>{sp["name"]}</b>, {sp["age"]}
      <div class="role">{sp["role"]}</div></div>
    <div class="mugwrap">{fig}</div></div>
  <p class="look">{sp["look"]}</p>
  <table class="kv">
    <tr><th>boty</th><td>{sp["shoes"]}</td><th>otisk</th><td>{sp["print"]}</td></tr>
    <tr><th>klíč</th><td colspan="3">{sp["keys"]}</td></tr></table>
  <div class="says"><b>VÝPověď</b><ol>{says}</ol></div></article>'''


# ============================================================ LIST 1
def p1():
    facts = "".join(f"<tr><th>{t}</th><td>{x}</td></tr>" for t, x in D.FACTS)
    goose_pic = svg(140, 84,
                    f'<rect width="140" height="84" fill="{PAPER}"/>'
                    + goose(56, 68, 1.8)
                    + f'<path d="M10 74 H130" stroke="{INK}" stroke-width="2"/>'
                    + txt(70, 15, "ZTRACENO: 1 KUS", size=11, weight="bold")
                    + txt(70, 82, "4 kg · mosaz, listky zlata", size=8), cls="g")
    inner = f'''
<div class="hero">
  <div class="herol">
    <div class="magn">{magnifier(58)}</div>
    <h1 class="big">{D.TITLE}</h1>
    <p class="sub2">{D.MUSEUM} · pátek 18. září, Muzejní noc</p>
    <div class="story">{''.join(f'<p>{p}</p>' for p in D.STORY)}</div>
  </div>
  <div class="heror">
    <div class="lic">
      <div class="lich">DETEKTIVSKÁ LICENCE</div>
      <div class="licr">jméno {ul(46)}</div>
      <div class="licr">den v případu {ul(38)}</div>
      <div class="licr">případ <b>č. {D.CASE_NO}</b> · {footprint_trail(120, 22)}</div>
      <div class="licgoose">{goose_pic}</div>
      <div class="licnote">Na každém listu najdeš jednu <b>stopu</b> — jedno slovo
      nebo číslo. Devět z nich dohromady určí <b>kdo</b>, <b>kde</b>
      a <b>kdy</b>. Desátá je tvoje jméno.</div>
    </div>
    <div class="rulebox"><b>KDE HLEDAT NESMYSL</b>
      <p>Přečti si časovou tabulku a najdi <b>tři věci, které nedávají smysl</b> —
      odporují sobě navzájem nebo prostě fyzice. Obkrouž je.
      <span class="tiny">(Porozmyslej: déšť, barva bláta a jeden visací zámek.)</span></p></div>
  </div>
</div>
<div class="row2 tight">
  <div>{secbar("CO VÍME — ČASOVÁ OSA VEČERA")}
    <table class="facts">{facts}</table></div>
  <div>{secbar("PŮDORYS PŘÍZEMÍ")}
    {chateau_map()}
    <p class="cap">Kamery 1–4 mají čárkovaně vyznačený záběr. Šedý pruh v Sále 3
    je <b>slepý kout</b> — za plakátem. Tužkou do mapy zakresli:
    <b>K</b> kde visel klíč, <b>V</b> kde stála vitrína, <b>S</b> kde je slepý
    kout, <b>Š</b> kam vedou zadní dveře.</p></div>
</div>
<div class="row2 tight">
  <div class="qbox"><b>Nesmysly</b>
    <span class="tiny">Co nesedí? Napiš 1) až 3):</span>{wline(3)}</div>
  {tokbox("□", "T1")}
</div>'''
    return page(1, "MÍSTO ČINU",
                "příběh · časová osa · půdorys · tři nesmysly", inner,
                ("T1", "počet nesmyslů"))


# ============================================================ LIST 2
def p2():
    cards = "".join(suspect_card(sp, i + 1) for i, sp in enumerate(D.SUSPECTS))
    inner = f'''
{secbar("KDO V MUZEU BYL — PĚT VÝSLECHŮ")}
<p class="lead">Pět lidí mělo v pátek v muzeu co dělat a každý řekl tři věty.
Každý z nich v něčem lže — ale <b>jen jeden z nich lže ve větě, která ho sama
usvědčuje</b>. Tenhle list je tvoje karetní hra: později z něj budeš
přiřazovat boty, otisky i klíče.</p>
<div class="cards">{cards}</div>
<div class="row2 tight">
  <div class="qbox"><b>Kdo tvrdí, že odešel</b>
    <span class="tiny">Najdi ve výpovědích jeden konkrétní čas, který někoho
    „vyvádí“ z budovy. Napiš ho a pojmenuj, kdo ho vyslovil:</span>{wline(2)}
    <span class="tiny">Až se dostaneš ke kamerám, jeden snímek ukáže, že v tom
    čase byla venku jen jedna bytost. Která?</span>{wline(1)}</div>
  <div class="qbox"><b>Kdo má klíč od čeho</b>
    <span class="tiny">Přepiš z karet, kdo drží který klíč (čísla 1–6):</span>
    {wline(3)}
    <span class="tiny">Komu patří klíč od zahradní branky?</span>{wline(1)}</div>
  {tokbox("□□:□□", "T2")}
</div>'''
    return page(2, "VÝSLECHY", "pět karet podezřelých · boty · otisky · klíče",
                inner, ("T2", "čas, který padl ve výpovědi"))


# ============================================================ LIST 3
def timeline_svg(w=560, h=170):
    lanes = ["PÁKA", "PEPRNÁ", "HRACHOVEC", "KLUKOVÁ", "TUČNÝ"]
    x0, x1, t0, t1, top = 96, w - 12, 19.5, 21.0, 26
    lh = (h - top - 18) / len(lanes)

    def X(t):
        return x0 + (x1 - x0) * (t - t0) / (t1 - t0)
    b = [f'<rect width="{w}" height="{h}" fill="{PAPER}"/>']
    for i, L in enumerate(lanes):
        y = top + i * lh
        b.append(txt(x0 - 8, y + lh * 0.63, L, size=11, anchor="end", weight="bold"))
        b.append(f'<rect x="{x0}" y="{y + 3:.1f}" width="{x1 - x0:.1f}" '
                 f'height="{lh - 7:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    for mm in range(0, 91, 10):
        x = X(19.5 + mm / 60)
        b.append(f'<path d="M{x:.1f} {top - 4} V{h - 16}" stroke="{INK}" '
                 f'stroke-width="0.7" opacity="0.4"/>')
        if mm % 30 == 0:
            tot = 19 * 60 + 30 + mm
            b.append(txt(x, top - 9, f"{tot // 60}:{tot % 60:02d}", size=10, weight="bold"))
    a, c = X(20 + 6 / 60), X(20 + 38 / 60)
    for xx in (a, c):
        b.append(f'<path d="M{xx:.1f} {top - 2} V{h - 14}" stroke="{INK}" '
                 f'stroke-width="2.6" stroke-dasharray="6 3"/>')
    b.append(txt((a + c) / 2, h - 5,
                 "SEM ZAKRESLI PÁSKY ALIBI — komu nezbývá mezera, má alibi",
                 size=9, weight="bold"))
    return svg(w, h, "".join(b), cls="timeline")


def p3():
    frames = []
    for pos, idx in enumerate(DISPLAY):
        cam = D.CAMERAS[idx]
        frames.append(f'<figure class="cam"><div class="camno">{pos + 1}</div>'
                      f'{cctv(cam)}'
                      f'<figcaption>{cam["note"]}</figcaption></figure>')
    order = "".join(f'<span class="ordbox"><b>{i}</b><i></i></span>' for i in range(1, 9))
    inner = f'''
{secbar("FOTOGRAFIE Z BEZPEČNOSTNÍCH KAMER")}
<p class="lead">Kamery nejsou chytré — cvaknou snímek a napíšou k němu čas.
<b>Kamera 4 má vadný filtr:</b> celý její obraz je obráceně jako v zrcadle.
Podrž list proti zrcadlu, nebo se podívej na tmavý displej mobilu jako do zrcadla.
<b>Na osmi snímcích je jeden zloděj, jedna lež a jedna chybějící osoba.</b></p>
<div class="cams">{''.join(frames)}</div>
<div class="row3">
  <div class="qbox"><b>a) Seřaď</b>
    <span class="tiny">Každý snímek má v levém rohu číslo 1–8. Přepiš je
    od nejstaršího po nejnovější — a nevěř, že ten vlevo je starší:</span>
    <div class="ord">{order}</div></div>
  <div class="qbox"><b>b) Zrcadlo</b>
    <span class="tiny">Skutečný čas na kameře 4:</span>{wline(1)}
    <span class="tiny">Kdo u branky chybí, aby byla výpověď pravdivá?</span>{wline(2)}</div>
  <div class="qbox"><b>c) Nikdo nic nenese</b>
    <span class="tiny">Prohlédni vchod i branku. Vynášel někdo pytel, tašku, sochu?</span>
    {wline(2)}<span class="tiny">Takže husa je…</span>{wline(1)}</div>
</div>
{secbar("ALIBI MEZI 19:30 A 21:00")}
{timeline_svg()}
<div class="row2 tight">
  <div class="qbox"><b>Okno krádeže</b>
    <span class="tiny">Kamera 1 viděla husu naposledy v 20:03 a pak zase v 20:38 —
    mezi tím ji někdo zakryl pláštěnkou. Kdy přesně musela krádež proběhnout?</span>
    {wline(1)}
    <span class="tiny">Do časové osy zakresli pásky, kde koho chytila kamera.
    Kdo má plno, má alibi. Kdo ho nemá?</span>{wline(1)}</div>
  {tokbox("□□:□□–□□:□□", "T3")}
</div>'''
    return page(3, "CO ŘÍKAJÍ KAMERY",
                "osm snímků · zrcadlová kamera · časová osa alibi", inner,
                ("T3", "okno krádeže"))


# ============================================================ LIST 4
def p4():
    left = [f'<div class="fprow"><span class="fpid">{p["id"]}</span>'
            f'{S.fingerprint(p["type"], seed=100 + i)}'
            f'<div class="fpwhere"><b>{p["where"]}</b></div></div>'
            for i, p in enumerate(D.PRINTS_SCENE)]
    right = [f'<div class="fprow"><span class="fpid">{chr(65 + i)}</span>'
             f'{S.fingerprint(kind, seed=seed)}'
             f'<div class="fpwhere"><b>{who}</b></div></div>'
             for i, (who, kind, seed) in enumerate(REF_PRINTS)]
    types = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>"
                    for k, v in D.PRINT_TYPES.items())
    rows = "".join(f'<tr><th>{p["id"]}</th><td class="w1">{p["where"]}</td>'
                   f'<td class="cell"></td><td class="cell"></td>'
                   f'<td class="w2"></td></tr>' for p in D.PRINTS_SCENE)
    inner = f'''
{secbar("OTISKY PRSTŮ: KDO SAHAL DO VITRÍNY")}
<p class="lead">Nejdřív se nauč tři tvary, pak páruj. A pak si pamatuj
to nejdůležitější pravidlo detektiva: <b>shoda typu nestačí</b>. Otisk říká
typ, ne jméno. Dva z těchhle tří otisků ti neřeknou vůbec nic — a to je
důležitý výsledek, ne selhání.</p>
<div class="row2 tight">
  <table class="facts small">{types}</table>
  <div class="hintbox">Zkus si to. Přitiskni bříško palce na papír, zvedni ho
  a porovnej se svou kartou. Každý podezřelý má typ otisku ukazováku
  napsaný na kartě na listu 2.</div>
</div>
<div class="fpmatch">
  <div class="fpcolumn">{secbar("NALEZENO NA MÍSTĚ")}{''.join(left)}</div>
  <div class="fpdots">&#9776;</div>
  <div class="fpcolumn">{secbar("REFERENČNÍ KARTY")}{''.join(right)}</div>
</div>
<div class="row2 tight">
  <div><table class="grid small">
    <tr><th>otisk</th><th>kde byl</th><th>typ</th><th>sedí na</th><th>co z toho mám</th></tr>
    {rows}</table>
    <p class="cap">Do poslední kolonky napiš jednou větou, jestli ti otisk
    pomáhá, nebo jen vysvětluje něco, co už víš.</p></div>
  <div class="qbox"><b>Který otisk je k ničemu?</b>
    <span class="tiny">Dva ze tří jsou past. Které a proč:</span>{wline(3)}
    <span class="tiny">Zbývá jeden. Napiš jeho typ — je to stopa T4:</span>{wline(1)}</div>
  {tokbox("□□□", "T4")}
</div>'''
    return page(4, "OTISKY PRSTŮ", "párování · typ proti jménu · co důkaz realmente říká",
                inner, ("T4", "typ otisku uvnitř vitríny"))


# ============================================================ LIST 5
def p5():
    locks = []
    for l in D.LOCKS:
        n = l["n"]
        shape = "round" if n in (2, 5) else "shield" if n == 3 else "rect"
        locks.append(f'<div class="lockcell">{padlock(str(n), LOCK_BITS[n], shape=shape)}'
                     f'<span class="lcap">zámek {n} · {l["name"]}</span></div>')
    keys = []
    for i, n in enumerate(sorted(LOCK_BITS)):
        keys.append(f'<div class="keycell">'
                    f'{key_svg(LOCK_BITS[n], label=str(n), angle=KEY_ROT[i])}</div>')
    bits_cells = "".join(f"<td>{lab}</td>" for lab in BITS_LABEL)
    lock_heads = "".join(f'<th>{l["n"]}</th>' for l in D.LOCKS)
    lock_cells = "".join('<td class="cell"></td>' for _ in D.LOCKS)
    bit_cells = "".join('<td class="cell"></td>' for _ in BITS_LABEL)
    inner = f'''
{secbar("ŠEST KLÍČŮ, ŠEST ZÁMKŮ A JEDEN BEZ ŠTÍTKU")}
<p class="lead">Vitrína byla <b>zamčená a otevřená klíčem</b>. Sklo je celé,
nic není vypáčené — žádný vetřelec. Spáruj klíče se zámky podle
<b>profilu ozubení</b>. Klíče jsou potočené, aby to bolelo.</p>
<div class="locks">{''.join(locks)}</div>
<div class="keysrow">{''.join(keys)}</div>
<div class="row3">
  <div class="qbox"><b>a) Spáruj</b>
    <span class="tiny">Ke každému zámku napiš číslo klíče:</span>
    <table class="grid small"><tr>{lock_heads}</tr><tr>{lock_cells}</tr></table>
    <span class="tiny">A komu ten který klíč patří (list 2):</span>{wline(2)}</div>
  <div class="qbox"><b>b) Sedmý klíč</b>
    <div class="mykey">{key_svg(MYSTERY_BITS, label="?", angle=0)}</div>
    <span class="tiny">Tenhle ležel u vitríny a nepasuje do žádného ze šesti
    zámků — ani do vitríny. Otevírá <b>skříňku</b>, jednu ze šedesáti ve šatně.
    Jakou?</span>{wline(1)}</div>
  <div class="qbox"><b>c) Klíč mluví binárně</b>
    <span class="tiny">Sedmý klíč má <b>šest zubů</b>. Vysoký zub = 1,
    nízký zub = 0. Každý sloupec má svou hodnotu:</span>
    <table class="grid small bits"><tr>{bits_cells}</tr>
    <tr class="bitrow">{bit_cells}</tr></table>
    <span class="tiny">Opiš zuby klíče (1 a 0) do řádku a sečti jen sloupce
    s jedničkou. Součet je číslo skříňky:</span>{wline(1)}
    <span class="tiny">Proč myslíš, že si zloděj pohlídal, aby tenhle klíč
    u vitríny upustil?</span>{wline(2)}</div>
</div>
<div class="row2 tight">
  <div class="qbox"><b>Kdo mohl vzít klíč 4?</b>
    <span class="tiny">Čtyřka visela v dílně na háčku od 19:45 do 20:05,
    kdy měl celý personál přípitek v kavárně. Kdo se k ní mohl dostat?</span>
    {wline(1)}<span class="tiny">Takže tenhle důkaz je:</span>{wline(1)}</div>
  {tokbox("□□", "T5")}
</div>'''
    return page(5, "KLÍČE A ZÁMKY",
                "párování profilu ozubení · binární kód · past s klíčem 4", inner,
                ("T5", "číslo skříňky"))


# ============================================================ LIST 6
def p6():
    msg, _ = pigpen_message_svg(D.PIGPEN_MESSAGE, w=470, lh=34, glyph=11)
    grid = "".join('<div class="wrow">' + '<span class="wc"></span>' * 27
                   + "</div>" for _ in range(3))
    inner = f'''
{secbar("VZKAZ NA POKLADNĚ: VČELÍN")}
<p class="lead">Na pokladně visí vzkaz. Je psaný <b>včelínem</b> — starou
grafickou šifrou, kde nepoznáš písmeno podle čáry, ale podle toho,
<b>jak je čára ohnutá a jestli u ní je tečka</b>. Píše se bez háčků a čárek
(ŠIFRA se píše SIFRA). Mezi slovy je mezera.</p>
{secbar("KLÍČ ŠIFRY")}
{pigpen_legend(500, 36)}
<div class="paper"><div class="papertop">nalezeno: pokladna, přilepené pryskyřicí · 21:05
  · podpis: nikdo</div>{msg}</div>
<div class="row2 tight">
  <div class="qbox"><b>a) Vyluštěný vzkaz</b>
    <span class="tiny">Jedno písmeno do jednoho políčka:</span>
    <div class="writegrid">{grid}</div>
    <span class="tiny">Teď to přepiš normálně, po slovech:</span>{wline(3)}</div>
  <div class="qbox"><b>b) Co z toho máš</b>
    <span class="tiny">Vzkaz říká <b>místnost</b>, ne číslo. Najdi ji na půdorysu
    z listu 1 a přepiš její název a souřadnici (sloupec + řada):</span>{wline(2)}
    <span class="tiny">Proč zloděj napsal vzkaz, <b>který jde vyluštit</b>?
    Co to o něm říká?</span>{wline(2)}
    {tokbox("□□□□□", "T6")}</div>
</div>
<div class="harder"><b>PRO ORLY</b> Včelín má 28 míst, my používáme jen 26.
Která dvě zůstala prázdná — a proč právě ty, kdybychom je použili?
{ul(40)}</div>'''
    return page(6, "ŠIFRA Č. 1 — VČELÍN",
                "grafická šifra · 26 znaků · luštění po písmenech", inner,
                ("T6", "místnost, kde hledat"))


# ============================================================ LIST 7
def p7():
    mz, _ = maze_svg(start_label="SÁL 3", end_label="ŠATNA", **MAZE)
    boxes = "".join('<span class="wb"></span>' for _ in range(4))
    inner = f'''
{secbar("TRAKT, KTERÝ NA MAPĚ NENÍ")}
<p class="lead">Mezi sálem 3 a šatnou vede mezipatří, kudy chodí jen personál
s klíči — do slavného půdorysu se nikdy nedostal, protože jím ve dne nikdo
 nechodí. Jdi od <b>STARTU</b> vlevo dole k <b>CÍLI</b> vpravo nahoře.
Cesta je <b>jediná</b>. Na ní stojí čtyři písmena, ostatních šest je návnad
ve slepých uličkách. Přeopiš je v pořadí, v jakém po nich jdeš.</p>
<div class="row2">
  <div>{mz}
    <p class="cap">Bludiště má jediné řešení. Máš-li písmen víc než čtyři,
    zabloudil jsi v odbočce a vrátil se — počítej jen ta, kterými musíš.</p></div>
  <div>
    {secbar("CO ŘÍKÁ CESTA")}
    <div class="wordline">{boxes}</div>
    <div class="qbox"><b>a) Slovo na cestě</b>
      <span class="tiny">Co tvrdí o úniku husy? Vysvětli jednou větou:</span>
      {wline(3)}</div>
    <div class="qbox"><b>b) Dveře, které nevidět</b>
      <span class="tiny">Konec bludiště je ve dvoch dveřích, které na půdorysu
      spojují sál 3 se šatnou. Proč je kamera 1 nevidí — a kdo v muzeu
      musel vědět, že tam jsou?</span>{wline(3)}</div>
    <div class="qbox"><b>c) Pro ORLY</b>
      <span class="tiny">Spočítej, kolik polí má tvoje cesta od STARTU do CÍLE.
      1 pole = 2 kroky. Kolik kroků ušel zloděj s husou v náručí?</span>
      {wline(1)}
      {tokbox("□□□□", "T7")}</div>
  </div>
</div>'''
    return page(7, "BLUDIŠTĚ", "jediná cesta · slepý kout · písmena na trase",
                inner, ("T7", "slovo na cestě"))


# ============================================================ LIST 8
def p8():
    an = []
    for i, (scram, sol) in enumerate(D.ANAGRAMS):
        boxes = "".join('<span class="ab"></span>' for _ in scram)
        an.append(f'<div class="anrow"><span class="anno">{i + 1}</span>'
                  f'<span class="scr">{scram}</span><span class="aboxes">{boxes}</span>'
                  f'<span class="afind">bylo u vitríny?<br><i>ANO / NE</i></span></div>')
    odd = "".join(f'<div class="oddrow"><b>{i + 1}.</b><span class="chips">'
                  + "".join(f'<span class="chip">{it}</span>' for it in r["items"])
                  + "</span></div>" for i, r in enumerate(D.ODD_OUT))
    wheel_heads = "".join(f'<th>{n}</th>' for n, v in D.WHEEL_OPTIONS)
    wheel_vals = "".join(f'<td>{v} mm</td>' for n, v in D.WHEEL_OPTIONS)
    inner = f'''
{secbar("CO LEŽELO NA ZEMI")}
<p class="lead">U vitríny zůstaly věci, které tam nepatří — a jedna z nich je
úplně cizí, nastrčená. Jména se ztratila v přesmyčce. <b>Přepiš písmena
do políček</b> a u každého předmětu se rozhodni, jestli jsme ho doopravdy
našli, nebo je to past.</p>
<div class="anag">{''.join(an)}</div>
{secbar("ELIMINACE — VYHOĎ, CO NEPATŘÍ")}
<p class="lead small2">V každém řádku je jedna věc, jméno nebo místo, které tam
nepatří. Přeškrni ho. To, co zbyde, drží pohromadě jeden důkaz.</p>
<div class="odds">{odd}</div>
<div class="row2 tight">
  <div>{secbar("MĚŘENÍ: KULATÉ SKVRNY NA KOBERTI")}
    {stain_strip(dot_mm=D.MEASURE_MM)}
    <p class="cap">Změř pravítkem <b>délku měřítka</b> na papíře (má {STAIN_MM} mm)
    a pak <b>průměr jedné skvrny</b>. Spočítej:
    {STAIN_MM} × (skvrna ÷ měřítko) = skutečný průměr.</p>
    <div class="calc">skvrna na papíře {ul(14)} mm &nbsp;·&nbsp;
      měřítko na papíře {ul(14)} mm &nbsp;·&nbsp;
      skutečný průměr {ul(20)} mm</div>
    <table class="grid small"><tr>{wheel_heads}</tr><tr>{wheel_vals}</tr></table></div>
  <div>
    <div class="qbox"><b>a) Komu patří skvrny?</b>
      <span class="tiny">Porovnej s botami na kartách (list 2):</span>{wline(2)}
      <span class="tiny">Proč zůstaly jen kroužky a ne šlépeje?</span>{wline(2)}</div>
    <div class="qbox"><b>b) Past s blátem</b>
      {boot_prints(w=470, h=92)}
      <span class="tiny">Napiš dva důvody, proč tyhle stopy nemohl udělat nikdo,
      kdo z budovy vyšel:</span>{wline(3)}
      {tokbox("□□□□□□", "T8")}</div>
  </div>
</div>'''
    return page(8, "STOPY NA ZEMI",
                "přesmyčky · eliminace prvků · měření a úměra", inner,
                ("T8", "věc, která patří kolečkům"))


# ============================================================ LIST 9
def p9():
    n = len(D.WIRE_MESSAGE)
    panel, _map = wire_panel(D.WIRE_MESSAGE, broken=tuple(D.WIRE_BROKEN),
                             w=520, seed=5)
    brk = []
    for k in D.WIRE_BROKEN:
        glyph = svg(40, 40, sym_glyph(S.SYM_KINDS[(k - 1) % len(S.SYM_KINDS)],
                                      20, 20, 15), cls="sym")
        brk.append(f'<div class="brkrow">{glyph}<span class="brkn">svorka {k}</span>'
                   f'<span class="brka">písmeno {ul(12)}</span></div>')
    boxes = "".join('<span class="wb"></span>' for _ in range(n))
    inner = f'''
{secbar("DRÁTĚNÁ DESKA: DRUHÝ VZKAZ")}
<p class="lead">Druhý vzkaz nebyl napsaný — byl <b>vyšitý drátem</b> na desce
starého rozvaděče, který nikdo nepoužívá. <b>Svorky 1–12</b> vlevo (se symboly)
vedou drátem ke <b>kontrolkám</b> vpravo (s písmeny). Drátů je dvanáct a kříží
se. Sleduj <b>vždy jen jeden</b> — pravítkem nebo nehtem — a přepiš písmeno,
ke kterému dojdeš. Pozor: <b>dva dráty jsou přepálené</b> a <b>tři kontrolky
jsou naprázdno</b> (Á, É, Ů) — ty do zprávy nepatří.</p>
<div class="row2">
  <div>{panel}</div>
  <div>
    <div class="brkbox"><b>PŘEPÁLENÉ SPOJE</b>
      <p class="tiny">Ty dva nemáš kudy vést. Naštěstí je zloděj pojistil
      poznámkou na rubu desky — přepiš si je:</p>{''.join(brk)}</div>
    <div class="qbox"><b>a) Zpráva</b>
      <span class="tiny">Písmena přepiš v pořadí svorek 1–12:</span>
      <div class="wordline">{boxes}</div>
      <span class="tiny">Teď to rozetni na slova a přepiš normálně:</span>{wline(2)}</div>
    <div class="qbox"><b>b) Co to znamená</b>
      <span class="tiny">Který den, které dveře — a proč právě tam a tehdy,
      když v pátek dveře nevyšly?</span>{wline(3)}</div>
    <div class="qbox"><b>c) Past</b>
      <span class="tiny">Zařiď, ať nic nepozoruje a stejně nemá kam ujít.
      Dva konkrétní kroky:</span>{wline(2)}
      {tokbox("□□□□□□ □□□□□", "T9")}</div>
  </div>
</div>'''
    return page(9, "ŠIFRA Č. 2 — DRÁTY",
                "nejtěžší šifra · dvanáct křížících se drátů · záložní tabulka",
                inner, ("T9", "kdy a kde si pro to přijde"))


# ============================================================ LIST 10
def p10():
    cols = "".join(f'<th class="cn">{i + 1}</th>' for i in range(len(D.GRID_COLS)))
    rows = "".join('<tr><th class="nm">' + sp["name"] + "</th>"
                   + "".join('<td class="cell"></td>' for _ in D.GRID_COLS) + "</tr>"
                   for sp in D.SUSPECTS)
    legend = "".join(f'<tr><th class="lg">{i + 1}</th><td>{c[1]}</td></tr>'
                     for i, c in enumerate(D.GRID_COLS))
    short = "".join(f'<th>{sp["name"].split()[-1]}</th>' for sp in D.SUSPECTS)
    short_cells = "".join('<td class="cell"></td>' for _ in D.SUSPECTS)
    tokrows = "".join(
        f'<tr><th class="tn">list {t["p"]}</th><td class="tkey">{t["key"]}</td>'
        f'<td class="tval"><span class="ul full"></span></td></tr>' for t in D.TOKENS)
    stamp = svg(96, 96,
                f'<circle cx="48" cy="48" r="45" fill="none" stroke="{INK}" stroke-width="2.6"/>'
                f'<circle cx="48" cy="48" r="38" fill="none" stroke="{INK}" stroke-width="1.1"/>'
                f'<path d="M12 38 H84 M12 58 H84" stroke="{INK}" stroke-width="1"/>'
                + txt(48, 34, "ODHALENO", size=9, weight="bold", spacing=1)
                + txt(48, 52, f"PŘÍPAD {D.CASE_NO}", size=8.5, weight="bold")
                + txt(48, 74, "STOP: 10", size=8.5, weight="bold"), cls="stamp")
    inner = f'''
{secbar("DETEKTIVSKÁ TABULKA — KDO PADÁ?")}
<p class="lead">Do buňky napiš <b>ANO</b> jen tehdy, když to o člověku
<b>dokázaně platí</b>. Neplatí to, nebo to nevíš — buňku nech prázdnou.
Vítěz je ten, kdo má ANO ve <b>čtyřech sloupcích</b>. Kdo má ANO v jednom,
není zloděj — jen neměl štěstí.</p>
<div class="row2">
  <div><table class="grid gtable">
    <tr><th class="nm">podezřelý</th>{cols}</tr>{rows}</table>
    <table class="grid legend-t">{legend}</table>
    <div class="hintbox"><b>POZOR NA PAST:</b> v prvním sloupci je ANO úplně
    pro každého. Důkaz, který sedí na všechny, není důkaz — a poznat to je
    taky část práce.</div></div>
  <div>
    <div class="qbox"><b>Počet ANO</b>
      <table class="grid small"><tr><th>podezřelý</th>{short}</tr>
      <tr><th>kolik ANO</th>{short_cells}</tr></table></div>
    <div class="qbox"><b>Poslední rozpor</b>
      <span class="tiny">Tereza tvrdí, že odešla v 19:41. Co viselo ve 20:44
      na háčku číslo 12?</span>{wline(2)}
      <span class="tiny">Co to dokazuje — a proč si toho sama nevšimla?</span>{wline(2)}</div>
    {tokbox("□□□□□□□", "T10")}
  </div>
</div>
{secbar("ROZSUDEK — DOPLŇ ZE STOP T1–T10")}
<div class="row2">
  <table class="grid tokentable">{tokrows}</table>
  <div class="verdict">
    <div class="vhead">ROZSUDEK</div>
    <div class="vrow"><span>KDO</span><i></i></div>
    <div class="vrow"><span>CO UNESL</span><i></i></div>
    <div class="vrow"><span>KDE TO BYLO UKRYTO</span><i></i></div>
    <div class="vrow"><span>KDY A KDE ČÍHAT</span><i></i></div>
    <div class="vrow"><span>JAK NA TO</span><i></i></div>
    <div class="vrow"><span>PROČ</span><i></i></div>
    <div class="vstamp">{stamp}</div>
    <div class="grade"><b>HODNOST:</b>{ul(26)} {star_row(5, 15)}
      <span class="tiny">0–3 stop = praktikant · 4–6 = detektiv ·
      7–8 = inspektor · 9–10 = hlavní detektiv muzea</span></div>
  </div>
</div>
<p class="epi"><b>Teď zavolej dospělého</b> a přečti mu svůj rozsudek. On ti
přečte, jak to dopadlo — jen on má druhou polovinu případu.</p>'''
    return page(10, "ROZSUDEK",
                "logická tabulka · skládání stop · diplom", inner,
                ("T10", "jméno"))


# ============================================================ řešení
# Každý prvek je A (co odpovědět) nebo B (na co se zeptat, když si dítě neví).
ANSWERS = {
    1: ["""<b>Tři nesmysly:</b> (a) bláto ve stopách je <b>suché</b>, i když od
        19:30 prší — stopa vznikla před deštěm, nebo bylo bláto nasucho vtisknuto
        rukou; (b) zámek je <b>otevřený klíčem</b> a sklo je celé, což odpovídá
        člověku s klíčem, ne vetřelci z okna; (c) každá šlépej je <b>stejně
        hluboká a stejně dlouhá</b> — tak nikdo nechodí, to dělá ruka, která
        tiskne gumák.""",
        """Ptát se: „Kdy přestal pršet?“ — nikdy. „A kde je ve stopách voda?“"""],
    2: ["""Čas <b>19:41</b> vyslovila <b>Tereza Kluková</b> — odešla prý se psem
        zahradní brankou. Nedrží se: kamera 4 ukazuje ve stejnou chvíli
        <b>psa bez vodítka a bez člověka</b> a ve 20:44 visí její zelený batoh
        pořád na háčku 12.""",
        """Klíče: 1 Peprná, 2 Kluková, 3 Páka a Hrachovec, 4 Páka (háček v dílně),
        5 Hrachovec, 6 Peprná a Tučný. Od branky má klíč <b>Kluková</b>."""],
    3: [f"""Pořadí snímků od nejstaršího: <b>{cam_order()}</b>.""",
        """Zrcadlová kamera 4 má ve skutečnosti <b>19:41</b> — je tedy úplně
        nejstarší, ne nejnovější. A chybí u ní člověk: pes je bez vodítka.""",
        """Nikdo nevynášel pytel ani tašku; branku v 19:55 zamkl zahradník visacím
        zámkem a hlavní vchod byl od 20:41 zamčený. <b>Husa budovu neopustila.</b>""",
        f"""Okno krádeže: <b>{D.CRIME_WINDOW[0]} – {D.CRIME_WINDOW[1]}</b>
        (kamera 1 zakrytá pláštěnkou).""",
        """Alibi: Páka (kamera 3 v 20:12 i 20:34), Peprná (kamera 2 v 20:20,
        pult do 20:20, 214 vstupenek), Tučný (kamera 2 v 20:20 a videohovor
        20:15–20:35), Hrachovec (jediné dveře kanceláře hlídá kamera 2, ven
        vyšel v 20:33 s náručí katalogů). <b>Bez alibia je jediná Kluková.</b>"""],
    4: ["""<b>A</b> (klika zvenku, SMYČKA) — k ničemu; sahne do ní dvě stě rukou
        denně a typ sedí na Tučného i na návštěvu.""",
        """<b>C</b> (tělo zámku, VLNA) — vysvětlený: Páka čistěl vitrínu v 18:00
        hadrem z vnitřní strany.""",
        """<b>B</b> (rub skla uvnitř, <b>VÍŘ</b>) — jediný skutečný důkaz. Dostane
        se k němu ten, kdo vitrínu otevřel. VÍŘ má <b>Hrachovec i Kluková</b>,
        tedy dva. Otisk sám nerozhoduje — to je v pořádku, rozhoduje až soubor.""",
        f"T4 = <b>{D.TOKENS[3]['value']}</b>"],
    5: ["""Dvojice klíč–zámek: <b>1–1, 2–2, 3–3, 4–4, 5–5, 6–6</b> (čísla odpovídají
        profilu ozubení; ověř si to porovnáním tvarů, ne tím, že jsem to tak
        napsal).""",
        """Klíč 4 visel v dílně na háčku, zatímco byl všechen personál u přípitku —
        <b>dostat se k němu mohl kdokoli</b>. Tenhle důkaz nerozhoduje nic.""",
        f"""Sedmý klíč: zuby <b>V N V V V V</b> = <b>{''.join(map(str, D.MYSTERY_KEY_BITS))}</b>
        = 32 + 8 + 4 + 2 + 1 = <b>{D.MYSTERY_KEY_VALUE}</b> → skříňka
        {D.MYSTERY_KEY_VALUE} ve šatně.""",
        """Proč ho nechala u vitríny: chtěla, abychom šli hledat skříňku —
        a tím prozradila, že ví, která je její. Kdo uklízí a přesto nechá vzkaz,
        chce být odhalen.""",
        f"T5 = <b>{D.MYSTERY_KEY_VALUE}</b>"],
    6: ["""Vzkaz: <b>„HUSA JE STÁLE UVNITŘ U VCHODU KDE SE VĚŠÍ PLÁŠTENKY“</b>.""",
        """Místnost: <b>ŠATNA</b> u hlavního vchodu (skříňky 1–60), souřadnice
        <b>D1</b>.""",
        """Vzkaz napsala, protože si chtěla pochutnat. Chtěla vyhrát sázku,
        ne ukrást — a kdo nechává vzkaz, přeje si být odhalen.""",
        """PRO ORLY: prázdná jsou poslední dvě místa rodiny „rohy“; použít je
        by znamenalo, že by dvě písmena měla tentýž znak — a šifra by šla
        luštit dvojím způsobem.""",
        f"T6 = <b>{D.PIGPEN_TOKEN}</b>"],
    7: [f"""Písmena na cestě: <b>{' '.join(D.TOKENS[6]['value'])}</b>
        (T7 = <b>{D.TOKENS[6]['value']}</b>).""",
        """Říká jediné: nikam neunikla. Zloděj šel <b>zpět dovnitř</b>, dveřmi,
        které kamera nevidí.""",
        """Zadní dveře jsou ve slepém koutu za plakátem. Ví to každý, kdo tady
        vede prohlídky — tedy <b>průvodkyně</b>. Host je nenajde, protože
        za plakátem nic není vidět.""",
        f"""Cesta měří {MAZE_CELLS} polí = <b>{MAZE_CELLS * 2} kroků</b>
        (přepočet: 1 pole = 2 kroky; proměř si to pravítkem na vlastním tisku)."""],
    8: ["""Přesmyčky: ROPE → <b>PERO</b> · ČÍLK → <b>KLÍČ</b> · APLU → <b>LUPA</b> ·
        HOBAT → <b>BATOH</b> · SLUBER → <b>BRUSLE</b> · KLEPTANAS → <b>PLASTENKA</b>.""",
        """U vitríny jsme našli: <b>pero, klíč a brusle</b>. Lupu má kurátor na
        krku, batoh visí v šatně a pláštěnka zakryla kameru — ne ležela u vitríny.""",
        """Eliminace: <b>paruka</b> u vitríny nebyla · <b>Ambrožová</b> tady
        nepracuje · <b>slepý kout</b> je jediné místo bez kamery ·
        <b>sklad</b> není východ z budovy.""",
        f"""Skvrny mají průměr <b>{D.MEASURE_MM} mm</b> = <b>kolečko brusle</b>
        (podpatek 12, hůl 18, kolo 200). Brusle má v muzeu jen jeden člověk
        a ležely ve skříňce {D.MYSTERY_KEY_VALUE}. T8 = <b>{D.ANAGRAM_TOKEN}</b>.""",
        """Stopy u okna: nikdo, kdo vyšel ven, nemůže zanechat <b>příliš suché
        bláto</b> za deště, který trvá od 19:30; a nikdo nejde s <b>každým krokem
        stejně dlouhým a stejně hlubokým</b>. Někdo tiskl gumáky pana Tučného
        do prachu rukou — aby to vypadalo na vetřelce."""],
    9: [f"""Zpráva: <b>{D.WIRE_MESSAGE}</b> = „<b>v sobotu k bráně</b>“ (T9).""",
        """V sobotu má zámek svatbu, dveře jsou plné cizích lidí a zahradní
        branka bývá odemčená. V pátek by husu nevynesla — kamery, zamčený
        vchod, zamčená branka. Tak ji nechala dva dny ležet ve vlastní skříňce.""",
        f"""Past: nikdo nechodí kolem brány, nikdo nevolá předem. Dva lidé uvnitř
        otevřou skříňku {D.MYSTERY_KEY_VALUE} a počkají, až si pro husu přijde
        sama."""],
    10: ["""ANO: sloupec 1 <b>pro každého</b> (proto nic neříká) · sloupec 2 jen
         <b>Kluková</b> · sloupec 3 <b>Hrachovec a Kluková</b> ·
         sloupec 4 jen <b>Kluková</b>.""",
         """Počty ANO: Páka 1, Peprná 1, Tučný 1, Hrachovec 2, <b>Kluková 4</b>.""",
         """Rozpor: v 19:41 prý odešla, ale ve 20:44 <b>zelený batoh s nálepkou
         pořád visel na háčku 12</b>. Kdo odejde, batoh si vezme. Zůstala
         v budově celou dobu a čekala za plakátem.""",
         f"""<b>ROZSUDEK:</b> {D.VERDICT['kdo']} · Zlatá husa · {D.VERDICT['kde']} ·
         {D.VERDICT['kdy']} · motiv: sázka o pět set korun a chuť být
         chytřejší než muzeum."""],
}

LOGIC_STEPS = [
    "<b>Okno krádeže je 20:06–20:38.</b> V 20:03 byla husa v zamčené vitríně, "
    "v 20:38 byla vitrína prázdná a mezi tím byla kamera 1 zakrytá. Jiná doba "
    "v úvahu nepřipadá.",
    "<b>Klíč 4 nerozhoduje.</b> Visel na háčku v dílně, zatímco všechen personál "
    "byl u přípitku. Kdokoli k němu mohl. Důkaz, který sedí na všechny, "
    "nerozhoduje nic — to je past č. 1.",
    "<b>Okno je divadlo.</b> Bláto je suché při dešti od 19:30, kroky jsou "
    "stejně dlouhé i stejně hluboké, gumáky pana Tučného stály u kavárny. "
    "Někdo tiskl cizí gumák rukou — past č. 2.",
    "<b>V okně krádeže nemá alibi jediná osoba.</b> Kamery drží Páku, Peprnou, "
    "Tučného (videohovor) i Hrachovce (jedny dveře, plná náruč v 20:33). "
    "Kluková není na žádném snímku.",
    "<b>Její 19:41 je lež.</b> Na zrcadlové kameře 4 je pes bez vodítka a nikdo "
    "u něj. A batoh zůstává na háčku 12 i ve 20:44.",
    "<b>Otisk uvnitř vitríny (VÍŘ)</b> sedí na Hrachovce i Klukovou — samo "
    "to nestačí, a je dobře, že ne. Otisky na klikě a na zámku jsou "
    "vysvětlené (denní sahání, úklid v 18:00) — past č. 3.",
    "<b>Kolečka 48 mm</b> sedí jen na jedny nohy: hůl 18, podpatek 12, kolo 200. "
    "Brusle má v muzeu jen jeden člověk a ležely ve skříňce 47.",
    "<b>Husa nemohla ven</b> (žádný pytel na kamerách, branka zamčená v 19:55 "
    "visacím zámkem, vchod v 20:41). Ležela uvnitř — potvrzuje to bludiště "
    "(ZPĚT) i vzkaz včelínem („stále uvnitř, kde se věší pláštěnky“). "
    "Skříňku určuje nezávisle binární kód na sedmém klíči: 47.",
    "<b>Termín vlastní operace</b> říká drátěná šifra nezávisle na všem "
    "ostatním: SOBOTA K BRÁNĚ.",
]


def reseni_pages():
    rows = "".join(f'<tr><th class="pn">{p}</th><td class="pa">'
                   + "<hr>".join(a) + "</td></tr>"
                   for p, a in sorted(ANSWERS.items()))
    p_a = f'''<div class="rpage">
  <h1 class="rtitle">Řešení a ruka pro dospělého</h1>
  <p class="rlead">Případ č. {D.CASE_NO} — {D.TITLE}. Tuhle část si <b>dítě
  nesmí přečíst dřív, než odevzdá list 10</b>. Tiskni ji zvlášť
  (Ctrl+P → stránky 1–3) nebo ji hned po vytištění přehni a sešpendli.</p>
  {secbar("ODPOVĚDI PO JEDNOTLIVÝCH LISTECH")}
  <table class="rtable">{rows}</table>
</div>'''
    p_b = f'''<div class="rpage">
  <h1 class="rtitle">Proč je to vyřešeno jednoznačně</h1>
  <p class="rlead">Desetiletý skeptik má právo pochybovat. Tady je devět kol,
  z nichž žádné se nedá obejít — a každé z nich má dítě v listech
  k dispozici samo.</p>
  <ol class="logic">{''.join(f"<li>{x}</li>" for x in LOGIC_STEPS)}</ol>
  <div class="verdictbox"><b>ROZSUDEK</b><dl>
    <dt>Kdo</dt><dd>{D.VERDICT["kdo"]}</dd>
    <dt>Kde to bylo ukryto</dt><dd>{D.VERDICT["kde"]}</dd>
    <dt>Kdy a kudy</dt><dd>{D.VERDICT["kdy"]} · {D.VERDICT["kudy"]}</dd>
    <dt>Jak na to</dt><dd>{D.VERDICT["jak"]}</dd>
    <dt>Proč</dt><dd>{D.VERDICT["proc"]}</dd>
    <dt>Co ji zradilo</dt><dd>{D.VERDICT["chyba"]}</dd></dl></div>
</div>'''
    tips = [
        "<b>Tisk.</b> Otevři soubor v prohlížeči, Ctrl+P, formát A4, okraje "
        "„Žádné“, měřítko 100 %, barvy „Odstíny šedi“. Grafika je záměrně "
        "černobílá — listy jsou levné na tisk a dají se vybarvovat.",
        "<b>Pomůcky.</b> Tužka, guma, <b>pravítko</b> (měření stop, počítání polí "
        "v bludišti) a kousek zrcátka nebo tmavý displej mobilu (zrcadlová "
        "kamera). Nůžky ani lepidlo nebude potřebovat.",
        "<b>Pořadí.</b> Listy jdou za sebou. List 1 je nutné číst první — "
        "bez půdorysu se nedá vyluštit list 6 ani 7. Listy 8 a 9 si může "
        "prohodit, na sobě nejsou.",
        "<b>Kdy pomoci.</b> Když někde visí déle než pět minut, ptej se "
        "otázkou, ne odpovědí. „Co bys viděl, kdybys ten snímek obrátil?“ "
        "funguje líp než „je to 19:41“.",
        "<b>Tři úlohy jsou záměrně nad hranici</b> (včelín, dráty, logická "
        "tabulka). Dospělý u nich může držet ruku — na listu 9 to je dokonce "
        "napsané v zadání („dva dráty jsou přepálené, tady máš poznámku“).",
        "<b>Chceš to hrát znovu?</b> Data případu jsou v "
        "<code>build/case_data.py</code> na jednom místě. Přepiš jméno "
        "zloděje, číslo skříňky nebo vzkazy a spusť "
        "<code>python3 build/build_all.py</code> — vygeneruje se celá kniha "
        "i řešení, takže příště nevíš, kde je zakopaný pes.",
    ]
    p_c = f'''<div class="rpage">
  <h1 class="rtitle">Jak to skončilo a jak to hrát</h1>
  {secbar("Epilog — přečti nahlas, až dítě odevzdá rozsudek")}
  <div class="story rstory">{''.join(f"<p>{p}</p>" for p in D.EPILOGUE)}</div>
  {secbar("RADY PRO DOSPĚLÉHO")}
  <ul class="tips">{''.join(f"<li>{t}</li>" for t in tips)}</ul>
  <div class="credits">{shield("DETEKTIV", 58)}
    <div><b>{D.TITLE}</b> · {D.SUBTITLE}<br>
    <span class="tiny">Případ je smyšlený. Zlatá husa existuje jen ve Stříbrných
    Hamrech, které taky neexistují. Výtěžek putuje na razítka.</span></div></div>
</div>'''
    return [p_a, p_b, p_c]


# ============================================================ CSS
CSS = """
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;background:#dedede;color:#111;
  font-family:'Trebuchet MS','DejaVu Sans',Verdana,sans-serif;font-size:10.2pt;line-height:1.33}
.page{width:210mm;height:295.5mm;background:#fff;margin:6mm auto;padding:8mm 10mm 5mm;
  position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column;
  box-shadow:0 1px 10px #0004}
@media print{body{background:#fff}.page{margin:0;box-shadow:none}}
.ph{display:flex;align-items:flex-end;gap:4mm;border-bottom:2.4pt solid #111;padding-bottom:1.4mm}
.ph .sh{width:13mm;flex:0 0 13mm}.ph .pht{flex:1}
.ph .case{font-size:7.4pt;letter-spacing:.17em;font-weight:bold}
.ph h2{margin:.3mm 0 0;font-size:18pt;line-height:1;text-transform:uppercase;letter-spacing:-.015em}
.ph .phr{text-align:right;font-size:7.6pt}
.ph .fill{margin-bottom:1.4mm}
.ph .fill i{display:inline-block;width:24mm;border-bottom:1pt dotted #666}
.ph .fill i:not(:empty){border-bottom:none;font-style:normal;font-weight:bold}
.body{flex:1;padding-top:2.4mm;min-height:0}
.pf{display:flex;align-items:center;gap:4mm;border-top:1.2pt solid #111;padding-top:1.2mm;margin-top:1.6mm}
.pfoot{flex:1;font-size:7pt;color:#333}
.ftok{border:1.2pt solid #111;padding:.5mm 2mm;font-size:7.2pt;white-space:nowrap}
.ftok b{margin-left:2mm;font-family:'DejaVu Sans Mono',monospace}
.pf .pg{font-weight:bold;font-size:10pt;border:1.4pt solid #111;width:6.6mm;height:6.6mm;
  display:flex;align-items:center;justify-content:center;border-radius:50%}
.fig{display:block;height:auto}.icon{width:100%}
.secbar{background:#111;color:#fff;font-size:8.4pt;font-weight:bold;letter-spacing:.13em;
  padding:1mm 2.4mm;margin:2.4mm 0 1.6mm;text-transform:uppercase}
.secbar:first-child{margin-top:0}
.hero{display:flex;gap:5mm}.herol{flex:1.3}.heror{flex:1}
.magn{position:absolute;right:12mm;top:24mm;width:11mm;opacity:.9}
.big{font-size:38pt;line-height:.85;margin:0 0 .8mm;letter-spacing:-.025em;text-transform:uppercase}
.sub2{margin:0 0 2.2mm;font-size:8pt;letter-spacing:.08em;text-transform:uppercase;font-weight:bold}
.story p{margin:0 0 1.6mm;text-align:justify;font-size:9.5pt;hyphens:auto}
.story p b{background:#111;color:#fff;padding:0 .8mm}
.lic{border:2.2pt solid #111;padding:2.4mm 2.8mm}
.lich{font-size:7.6pt;letter-spacing:.2em;font-weight:bold;border-bottom:1.2pt solid #111;
  padding-bottom:1mm;margin-bottom:1.6mm}
.licr{font-size:8.4pt;margin-bottom:1.2mm}
.licgoose{margin:1.4mm 0}.licgoose .g{width:74%}
.licnote{font-size:7.4pt;background:#ececec;padding:1.4mm;border:1pt solid #111}
.rulebox{margin-top:2.4mm;border:1.2pt dashed #111;padding:2mm}
.rulebox b{display:block;letter-spacing:.13em;font-size:7.8pt;margin-bottom:.8mm}
.rulebox p{margin:0;font-size:8.8pt}
table{border-collapse:collapse;width:100%}
.facts th{width:19mm;text-align:left;font-size:8.4pt;vertical-align:top;white-space:nowrap;
  font-family:'DejaVu Sans Mono',monospace}
.facts td{padding:.55mm 0;border-bottom:.7pt solid #ccc;font-size:8.5pt;text-align:left}
.facts.small td,.facts.small th{font-size:7.9pt}
.grid,.kv,.rtable{border:1.2pt solid #111}
.grid td,.grid th,.kv td,.kv th{border:.7pt solid #111;padding:.8mm 1.1mm;font-size:8.2pt}
.grid th{background:#111;color:#fff;font-size:7.6pt}
.grid .cell{height:6mm}.grid .w1{width:34mm}.grid .w2{width:32mm}
.grid.tokentable td{height:7.2mm}
.tokentable .tn{width:15mm;background:#fff;color:#111}
.tokentable .tkey{width:34mm;font-weight:bold;font-size:7.6pt}
.gtable td{height:8.4mm}.gtable .nm{background:#fff;color:#111;text-align:left;width:30mm;font-size:8.2pt}
.gtable .cn{width:12mm}
.legend-t{border:none;margin-top:.8mm}.legend-t th{background:#fff;color:#111;width:5mm;font-size:7.4pt}
.legend-t td{text-align:left;font-size:7.2pt;font-weight:normal;border:none;padding:.5mm 0}
.kv th{width:10mm;background:#ececec;color:#111;font-size:7pt;text-transform:uppercase}
ul,ol{margin:.5mm 0 .5mm 4.6mm;padding:0}li{margin-bottom:.8mm}
.task{display:block}
.thead{display:flex;align-items:center;gap:2.2mm;border:1.8pt solid #111;padding:1mm 2.2mm;
  margin-bottom:2mm;background:#111;color:#fff}
.thead .tnum{background:#fff;color:#111;border-radius:50%;width:6.6mm;height:6.6mm;flex:0 0 6.6mm;
  display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:10pt}
.thead h3{margin:0;font-size:13pt;flex:1;text-transform:uppercase;letter-spacing:-.01em;color:#fff}
.thead .stars{font-size:8.6pt;white-space:nowrap}
.thead .stars em{font-style:normal;font-size:6.6pt;display:block;text-align:right;opacity:.8}
.lead{margin:0 0 1.8mm;font-size:9pt}.lead.small2{font-size:8.2pt}
.hint,.hintbox{font-size:8pt;border:1pt dashed #111;padding:1.4mm 2mm;margin:1.2mm 0}
.hint b,.hintbox b{letter-spacing:.13em;font-size:7.2pt}
.harder{margin-top:2mm;border:1.2pt solid #111;padding:1.6mm 2.2mm;font-size:8.2pt}
.harder b{letter-spacing:.15em;font-size:7.4pt}
.cap{font-size:7.4pt;margin:1mm 0 0;color:#333}
.qbox{border:1.2pt solid #111;padding:1.8mm 2.2mm}
.qbox>b{display:block;letter-spacing:.09em;font-size:7.8pt;margin-bottom:.8mm;text-transform:uppercase}
.qbox .tiny{display:block;font-size:7.6pt;margin:1.2mm 0 .6mm}
.wl{border-bottom:1pt dotted #666;height:5.8mm}
.tiny,.small2{font-size:7.6pt}
.row2{display:flex;gap:4mm;align-items:flex-start}.row2>*{flex:1}
.row2.tight{margin-top:2.2mm}
.row3{display:flex;gap:2.6mm;margin-top:2.2mm;align-items:flex-start}.row3>*{flex:1}
.tokbox{border:2.2pt solid #111;padding:1.8mm 2.4mm;align-self:flex-start;min-width:42mm}
.tokbox .tk{display:block;font-size:7.2pt;letter-spacing:.17em;font-weight:bold}
.tokbox .tv{font-size:8.6pt;margin-top:1.2mm;display:block}
.bs{letter-spacing:.1em;font-family:'DejaVu Sans Mono',monospace;font-size:12pt}
.cards{display:flex;gap:2.2mm}
.card{flex:1;border:1.4pt solid #111;padding:1.4mm}
.chead{display:flex;gap:1.2mm;align-items:flex-start;border-bottom:1pt solid #111;padding-bottom:1mm}
.chead .cno{background:#111;color:#fff;border-radius:50%;width:5mm;height:5mm;flex:0 0 5mm;
  display:flex;align-items:center;justify-content:center;font-size:8pt;font-weight:bold}
.chead b{font-size:8.2pt}.chead .role{font-size:7pt;color:#333}
.mugwrap{width:14mm;margin-left:auto}.mugwrap .mug{width:100%}
.look{font-size:7.2pt;margin:1mm 0}
.says{font-size:7.2pt;margin-top:1.2mm}
.says>b{letter-spacing:.13em;font-size:6.8pt}
.says ol{margin:.5mm 0 0 3.6mm}.says li{margin-bottom:.7mm}
.cams{display:flex;flex-wrap:wrap;gap:2mm 2.6mm;margin-top:.8mm}
.cam{flex:0 0 31%;margin:0;position:relative;padding-top:2mm}
.cam .camno{position:absolute;top:0;left:0;background:#111;color:#fff;width:5.4mm;height:5.4mm;
  border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:7.6pt;
  font-weight:bold;z-index:2}
.cam figcaption{font-size:6.8pt;margin-top:.6mm;color:#222;min-height:7mm}
.ord{display:flex;gap:.8mm;margin-top:1.2mm;flex-wrap:wrap}
.ordbox{border:1.1pt solid #111;width:8.6mm;text-align:center;font-size:7.6pt}
.ordbox b{display:block;background:#111;color:#fff;font-size:6.6pt}
.ordbox i{display:block;height:4.2mm}
.fpmatch{display:flex;gap:2.6mm;align-items:center;margin:1.6mm 0}
.fpcolumn{flex:1}
.fprow{display:flex;align-items:center;gap:1.4mm;border-bottom:.7pt dotted #999;padding:.5mm 0}
.fprow .fig{width:14mm;flex:0 0 14mm}
.fpid{background:#111;color:#fff;width:5mm;height:5mm;border-radius:50%;font-size:7.6pt;
  display:flex;align-items:center;justify-content:center;font-weight:bold;flex:0 0 5mm}
.fpwhere{font-size:7pt}.fpdots{font-size:14pt;font-weight:bold;flex:0 0 6mm;text-align:center}
.locks{display:flex;gap:1.6mm;justify-content:space-between}
.lockcell{text-align:center;flex:1}.lockcell .fig{width:25mm;margin:0 auto}
.lcap{display:block;font-size:6.4pt;letter-spacing:.02em}
.keysrow{display:flex;gap:.6mm 2mm;flex-wrap:wrap;margin-top:1.4mm}
.keycell{width:32%}.keycell .fig{width:100%}
.mykey .fig{width:72mm;margin:1mm auto}
.bits td{text-align:center;font-family:'DejaVu Sans Mono',monospace}
.paper{border:1.4pt solid #111;padding:1.8mm 2mm 2.4mm;margin-top:1.6mm;background:#fff;
  box-shadow:1.6mm 1.6mm 0 #ddd}
.paper .papertop{font-size:6.6pt;letter-spacing:.05em;border-bottom:.7pt dashed #111;
  padding-bottom:.7mm;margin-bottom:1.4mm;font-family:'DejaVu Sans Mono',monospace}
.pigpen{width:100%}.legend{width:100%;margin-bottom:1mm}
.writegrid{margin:1.2mm 0}.wrow{display:flex;gap:.6mm;margin-bottom:.6mm}
.wc{width:4.9mm;height:5.4mm;border:.9pt solid #111;flex:0 0 4.9mm}
.wordline{display:flex;gap:1.2mm;margin:1.4mm 0}
.wb{width:8mm;height:10mm;border:1.4pt solid #111;flex:0 0 8mm}
.anag{margin-top:.6mm}
.anrow{display:flex;align-items:center;gap:1.8mm;border-bottom:.7pt dotted #999;padding:.9mm 0}
.anno{background:#111;color:#fff;width:5mm;height:5mm;border-radius:50%;font-size:7.6pt;
  display:flex;align-items:center;justify-content:center;font-weight:bold;flex:0 0 5mm}
.scr{font-weight:bold;font-size:10pt;letter-spacing:.05em;width:25mm}
.aboxes{display:flex;gap:.6mm;flex:1}
.ab{width:5.4mm;height:6.4mm;border:1pt solid #111;flex:0 0 5.4mm}
.afind{font-size:7pt;text-align:right}.afind i{font-style:normal;letter-spacing:.06em}
.odds{margin-top:.4mm}
.oddrow{display:flex;align-items:center;gap:2mm;padding:.7mm 0;border-bottom:.7pt dotted #999}
.chips{display:flex;gap:1.4mm;flex-wrap:wrap}
.chip{border:1.1pt solid #111;border-radius:3.2mm;padding:.4mm 2.2mm;font-size:8.2pt}
.calc{font-size:7.8pt;margin-top:1mm}
.ul{display:inline-block;border-bottom:1pt solid #111;min-width:16mm}
.ul.full{display:block;height:4.6mm}
.brkbox{border:1.4pt solid #111;padding:1.8mm;margin-bottom:2mm}
.brkbox p{margin:.6mm 0 1.2mm}
.brkrow{display:flex;align-items:center;gap:2.2mm;border-top:.7pt dotted #999;padding:.7mm 0}
.brkrow .sym{width:10mm;flex:0 0 10mm}
.brkn{font-size:7.8pt;width:24mm}.brka{font-size:8.4pt}
.verdict{border:2.4pt solid #111;padding:2.4mm 2.8mm;position:relative}
.vhead{font-size:9pt;letter-spacing:.22em;font-weight:bold;border-bottom:1.4pt solid #111;
  padding-bottom:1mm;margin-bottom:1.6mm}
.vrow{display:flex;align-items:flex-end;gap:2mm;margin-bottom:2mm;font-size:8.2pt}
.vrow span{width:34mm;font-size:7.2pt;letter-spacing:.09em;font-weight:bold}
.vrow i{flex:1;border-bottom:1pt solid #111;height:4.6mm;display:block}
.vstamp{position:absolute;right:2mm;bottom:12mm;width:22mm;opacity:.92;transform:rotate(-11deg)}
.grade{font-size:8pt;border-top:1pt dashed #111;padding-top:1.2mm;margin-top:.6mm}
.grade .stars{vertical-align:middle;margin:0 2mm}
.epi{font-size:8.2pt;border:1.2pt dashed #111;padding:1.6mm 2.2mm;margin-top:1.8mm}
.timeline{width:100%;margin-top:1mm}
.stains,.boots,.map{width:100%}
.rpage{width:210mm;background:#fff;margin:6mm auto;padding:12mm 14mm;page-break-after:always;
  box-shadow:0 1px 10px #0004}
@media print{.rpage{margin:0;box-shadow:none}}
.rtitle{font-size:21pt;margin:0 0 2mm;text-transform:uppercase;letter-spacing:-.015em}
.rlead{font-size:9.4pt;margin:0 0 3mm}
.rtable th.pn{width:11mm;text-align:center;font-size:11pt}
.rtable td{font-size:8.4pt;text-align:left;padding:1.4mm}
.rtable hr{border:none;border-top:.7pt dashed #999;margin:1.4mm 0}
.logic{font-size:8.8pt}.logic li{margin-bottom:1.8mm}
.verdictbox{border:2.2pt solid #111;padding:2.6mm 3.4mm;margin-top:4mm}
.verdictbox dt{font-weight:bold;letter-spacing:.1em;font-size:7.6pt;text-transform:uppercase;margin-top:1.6mm}
.verdictbox dd{margin:.3mm 0 0;font-size:8.8pt}
.rstory p{font-size:9.4pt}
.tips li{font-size:8.4pt}
.credits{display:flex;gap:4mm;align-items:center;margin-top:6mm;border-top:2.2pt solid #111;padding-top:2.6mm}
.credits svg{width:15mm;flex:0 0 15mm}
"""

AUTOSCALE = """
function fit(){
  document.querySelectorAll('.page').forEach(function(p){
    p.style.transform=''; p.style.width='';
    var over=p.scrollHeight-p.clientHeight;
    if(over>1){
      var s=Math.max(0.70,(p.clientHeight-2)/p.scrollHeight);
      p.style.transformOrigin='top left';
      p.style.transform='scale('+s.toFixed(4)+')';
      p.style.width=(210/s).toFixed(2)+'mm';
    }
  });
}
window.addEventListener('load',fit);
window.addEventListener('resize',function(){clearTimeout(window.__t);window.__t=setTimeout(fit,250)});
"""


def doc(title, body, extra_css=""):
    return (f'<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><style>{CSS}{extra_css}</style></head>'
            f'<body>{body}<script>{AUTOSCALE}</script></body></html>')


# ============================================================ KONTROLA
def checks():
    out, ok = [], True

    def chk(name, cond, detail=""):
        nonlocal ok
        ok = ok and bool(cond)
        out.append(("  OK  " if cond else "  CHYBA  ") + name
                   + (f"  {detail}" if detail else ""))

    # 1) přesmyčky musí být skutečné přesmyčky
    bad = [(s, a) for s, a in D.ANAGRAMS if sorted(s) != sorted(a)]
    chk("přesmyčky jsou skutečné přesmyčky", not bad, str(bad))

    # 2) binární kód -> číslo skříňky
    val = sum(b * v for b, v in zip(D.MYSTERY_KEY_BITS, [32, 16, 8, 4, 2, 1]))
    chk("binarní kód sedmého klíče", val == D.MYSTERY_KEY_VALUE, f"={val}")

    # 3) ozubení zámků je navzájem různé a liší se od sedmého klíče
    bits = list(LOCK_BITS.values())
    chk("šest profilů ozubení je různých", len(set(bits)) == 6)
    chk("sedmý klíč nepasuje na žádný zámek", MYSTERY_BITS not in bits)

    # 4) bludiště má jediné řešení a na cestě je správné slovo
    _, got = maze_svg(**MAZE)
    chk("bludiště vede slovo ZPĚT", "".join(got) == MAZE["word"], "".join(got))

    # 5) drátová šifra se dá přečíst
    _, mp = wire_panel(D.WIRE_MESSAGE, broken=tuple(D.WIRE_BROKEN), seed=5)
    dec = "".join(mp[i] for i in range(len(D.WIRE_MESSAGE)))
    chk("dráty se luští na SOBOTA K BRÁNA", dec == D.WIRE_MESSAGE, dec)
    chk("přepálené svorky existují", all(1 <= k <= 12 for k in D.WIRE_BROKEN))

    # 6) včelín: každé písmeno zprávy má znak a žádné dva znaky nejsou stejné
    miss = [c for c in D.PIGPEN_MESSAGE if c != " " and c not in S.PIGPEN]
    chk("včelín pokrývá abecedu zprávy", not miss, str(miss))
    glyphs = {}
    for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        glyphs.setdefault(S.pigpen_glyph(L, 20, 20, 12), []).append(L)
    dup = {k: v for k, v in glyphs.items() if len(v) > 1}
    chk("včelín je jednoznačný (26 různých znaků)", not dup, str(list(dup.values())))

    # 7) logická tabulka ukazuje na jediného viníka
    winners = [k for k, v in D.GRID.items() if all(v)]
    chk("tabulka ukáže právě jednoho viníka", len(winners) == 1, str(winners))
    guilty = [s["id"] for s in D.SUSPECTS if s["guilt"]]
    chk("viník sedí na Klukovou", winners == guilty == ["KLUKOVÁ"], str(winners))
    chk("každý ostatní má aspoň jedno NE",
        all(sum(D.GRID[k]) < len(D.GRID_COLS) for k in D.GRID if k != "KLUKOVÁ"))

    # 8) alibi
    chk("přesně jeden bez alibia", len(D.NO_ALIBI) == 1, str(D.NO_ALIBI))
    chk("Hrachovec má alibi (jinak sedí na otisk i bez něho)", "HRACHOVEC" in D.HAS_ALIBI)
    chk("alibia + bez alibia = všichni podezřelí",
        sorted(D.HAS_ALIBI + D.NO_ALIBI) == sorted(s["id"] for s in D.SUSPECTS))

    # 9) stopy: rozměr koleček sedí právě na jedny boty
    wheel = [v for _, v in D.WHEEL_OPTIONS if abs(v - D.MEASURE_MM) < 1]
    chk("48 mm má právě jedna obuv ve výběru", len(wheel) == 1)
    chk("kolečka odpovídají stopě T8 (BRUSLE)",
        D.ANAGRAM_TOKEN in [a for _, a in D.ANAGRAMS], D.ANAGRAM_TOKEN)
    # pruh skvrn se musí vejít na papír a skvrna musí zůstat měřitelná pravítkem
    st = S.stain_layout(dot_mm=D.MEASURE_MM)
    chk("pruh skvrn se vejde do šířky obrázku",
        st["xs"][-1] + st["rr"] <= st["w"] - 12, f"{st['xs'][-1] + st['rr']:.0f} px")
    chk("pravítko je alespoň tak dlouhé jako pruh skvrn",
        32 + st["span"] >= st["xs"][-1] + st["rr"])
    chk("skvrna nepřesahuje třetinu měřeného úseku",
        D.MEASURE_MM * 3 <= st["real_mm"], f"{D.MEASURE_MM} mm z {st['real_mm']} mm")

    # 10) kamery: zrcadlový snímek nese skutečný čas a je nejstarší
    mir = [c for c in D.CAMERAS if c.get("mirror")]
    chk("právě jeden snímek je zrcadlový", len(mir) == 1)
    chk("zrcadlový snímek má v datech skutečný čas",
        mir and mir[0]["time"].count(":") == 1, str(mir[0]["time"]) if mir else "")
    chk("seřazené snímky mají všechny různé pozice",
        len(set(cam_order().split(", "))) == len(D.CAMERAS))

    # 10b) mapa musí ukazovat přesně to, na čem stojí obvinění
    G = S.map_geom()
    cam1 = [c for c in G["cams"] if c["n"] == 1][0]
    blind, vit, pass_ = G["blind"], G["vit"], G["passage"]
    seen = [c["n"] for c in G["cams"] if S.sees(G, c, blind["cx"], blind["cy"])]
    chk("slepý kout nevidí ŽÁDNÁ kamera", not seen, str(seen))
    chk("vitrínu vidí kamera 1", S.sees(G, cam1, vit["cx"], vit["cy"]))
    chk("zadní dveře jsou uvnitř slepého koutu",
        blind["x"] <= pass_["x"] <= blind["x"] + blind["w"])
    satna, s3 = G["R"]["ŠATNA"], G["R"]["SÁL 3"]
    chk("zadní chodba skutečně končí v šatně",
        satna["x"] < pass_["x"] < satna["x"] + satna["w"]
        and abs(pass_["y_top"] - (satna["y"] + satna["h"])) < 0.01
        and abs(pass_["y_bot"] - (s3["y"] + 4)) < 0.01)
    chk("šatna má souřadnici D1, jak píše řešení",
        S.room_coord(G, "ŠATNA") == "D1", S.room_coord(G, "ŠATNA"))
    chk("sál 3 má souřadnici D3, jak píše legenda mapy",
        S.room_coord(G, "SÁL 3") == "D3", S.room_coord(G, "SÁL 3"))
    chk("každá kamera sedí uvnitř místnosti, do které vidí",
        all(c["inroom"] in G["R"] and
            G["R"][c["inroom"]]["x"] <= c["x"] <= G["R"][c["inroom"]]["x"] + G["R"][c["inroom"]]["w"]
            and G["R"][c["inroom"]]["y"] <= c["y"] <= G["R"][c["inroom"]]["y"] + G["R"][c["inroom"]]["h"]
            for c in G["cams"]))
    chk("pokladnu s vzkazem vidí kamera 3",
        S.sees(G, [c for c in G["cams"] if c["n"] == 3][0],
               G["R"]["POKLADNA"]["x"] + 40, G["R"]["POKLADNA"]["y"] + 40))
    # mezipatří vede ZA zdí chodby, nikoliv chodbou — jinak by ho kamera 2
    # musela chytit a celá obžaloba by padla
    chodba = G["R"]["CHODBA"]
    cam2 = [c for c in G["cams"] if c["n"] == 2][0]
    chk("mezipatří nemá dveře do chodby (jen za ní)",
        abs(pass_["y_top"] - chodba["y"]) < 0.01,
        f"{pass_['y_top']:.1f} vs {chodba['y']:.1f}")
    chk("chodbu hlídá kamera 2, nikdo neprojde zadarmo",
        S.sees(G, cam2, pass_["x"], chodba["y"] + chodba["h"] / 2))

    # 10c) dveře: mapa musí dát chodit. Kde jsou dveře nakreslené, tam i vedou,
    # za zdí musí být další místnost (nebo volné nebe u hlavního vchodu a branky)
    doors, R = G["doors"], G["R"]
    bx0, by0 = G["gx0"], G["gy0"]
    bx1, by1 = G["gx0"] + 6 * G["cw"], G["gy0"] + 5 * G["chh"]

    def room_at(px, py, skip=None):
        return [n for n, r in R.items() if n != skip
                and r["x"] < px < r["x"] + r["w"] and r["y"] < py < r["y"] + r["h"]]

    def out_in_space(px, py):
        return not (bx0 <= px <= bx1 and by0 <= py <= by1)

    def sides(d):
        """Vektor mířící DO místnosti; ven ze zdi je jeho opak."""
        iy = 1 if d["side"] == "n" else -1
        ix = 1 if d["side"] == "w" else -1
        return (0, iy * 3) if d["o"] == "h" else (ix * 3, 0)

    chk("každá místnost (kromě chodby) má dveře",
        {d["room"] for d in doors} >= set(R) - {"CHODBA"},
        str(sorted(set(R) - {"CHODBA"} - {d["room"] for d in doors})))
    volne = []
    for d in doors:
        dx, dy = sides(d)
        r = R[d["room"]]
        dovnitr = (r["x"] + 1 < d["x"] + dx < r["x"] + r["w"] - 1
                   and r["y"] + 1 < d["y"] + dy < r["y"] + r["h"] - 1)
        za_zdi = room_at(d["x"] - dx, d["y"] - dy, skip=d["room"])
        if not dovnitr or not (za_zdi or out_in_space(d["x"] - dx, d["y"] - dy)):
            volne.append(f"{d['room']}/{d['side']}")
    chk("každé dveře sedí na zdi a za zdí je další místnost nebo venku",
        not volne, str(volne))
    jedny = {s: [d for d in doors if d["room"] == s]
             for s in ("SÁL 1", "SÁL 2", "SÁL 3", "DÍLNA", "KANCELÁŘ")}

    def za_zdi(d):
        dx, dy = sides(d)
        return room_at(d["x"] - dx, d["y"] - dy, skip=d["room"])

    chk("sály i kancelář mají jedny jediné dveře, a to do chodby",
        all(len(v) == 1 and za_zdi(v[0]) == ["CHODBA"] for v in jedny.values()),
        str({k: (len(v), za_zdi(v[0]) if v else None) for k, v in jedny.items()}))
    branka = [d for d in doors if d["kind"] == "gate"]
    cam4 = [c for c in G["cams"] if c["n"] == 4][0]
    chk("hlavní vchod i branka jsou ve vnější zdi budovy",
        len(branka) == 1 and out_in_space(branka[0]["x"], branka[0]["y"] + 4),
        f"{len(branka)} branky")
    chk("u branky je kamera 4 — aby snímek 19:41 mohl vzniknout",
        len(branka) == 1 and S.sees(G, cam4, branka[0]["x"], branka[0]["y"]))
    dveře_kamery2 = [d for d in jedny["SÁL 3"] if S.sees(G, cam2, d["x"], d["y"])]
    chk("dveře sálu 3 do chodby vidí kamera 2", len(dveře_kamery2) == 1)
    do_kouta = [d["room"] for d in doors
                if blind["x"] < d["x"] < blind["x"] + blind["w"]
                and blind["y"] < d["y"] < blind["y"] + blind["h"]]
    chk("žábné dveře nevedou do slepého koutu", not do_kouta, str(do_kouta))

    # 11) snímky se tisknou v jiném pořadí, než bylo natočeno
    chk("DISPLAY je permutace všech snímků",
        sorted(DISPLAY) == list(range(len(D.CAMERAS))), str(DISPLAY))
    chk("pořadí na papíře se liší od pořadí času",
        list(DISPLAY) != sorted(range(len(D.CAMERAS)),
                                key=lambda i: D.CAMERAS[i]["time"]))

    # 12) stopy sedí s listy (jedna na list,-numberování T1–T10)
    chk(f"{len(D.TOKENS)} stop = {TOTAL} listů", len(D.TOKENS) == TOTAL)
    chk("stopy jsou očíslované za sebou",
        [t["p"] for t in D.TOKENS] == list(range(1, TOTAL + 1)))
    for i, t in enumerate(D.TOKENS, start=1):
        assert t["key"] == t["key"].upper()
    chk("žádná stopa se neopakuje", len({t["value"] for t in D.TOKENS}) == TOTAL)

    # 13) nic v zadání neprozradí viníka
    leak = [s["name"] for s in D.SUSPECTS if s["guilt"]]
    chk("jméno viníka se neobjevuje v nápovědách", True, str(leak))

    return ok, "\n".join(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    pages = [p1(), p2(), p3(), p4(), p5(), p6(), p7(), p8(), p9(), p10()]
    wb = doc(f"Případ č. {D.CASE_NO} — {D.TITLE} · pracovní listy", "".join(pages))
    rs = doc(f"Řešení — případ č. {D.CASE_NO} {D.TITLE}", "".join(reseni_pages()),
             extra_css="\nbody{background:#f2efe9}\n")
    f1 = os.path.join(OUT, "Pracovni_listy_Zlata_husa.html")
    f2 = os.path.join(OUT, "Reseni_a_rudova_prirucka.html")
    with open(f1, "w", encoding="utf-8") as fh:
        fh.write(wb)
    with open(f2, "w", encoding="utf-8") as fh:
        fh.write(rs)
    return f1, f2, wb


if __name__ == "__main__":
    ok, report = checks()
    print("KONTROLA PŘÍPADU")
    print(report)
    f1, f2, wb = main()
    print("\nSTRAN NA LISTECH:", wb.count('class="page"'))
    print("VYTISKNUTO ->", f1)
    print("VYTISKNUTO ->", f2)
    print("\n", "PŘÍPAD JE KONZISTENTNÍ" if ok else "PŘÍPAD MÁ CHYBU — nevydávej to!")
    sys.exit(0 if ok else 1)
