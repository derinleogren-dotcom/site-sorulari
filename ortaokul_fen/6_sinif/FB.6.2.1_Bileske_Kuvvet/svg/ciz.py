import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
from ortak import _koyu, _acik, _kap
R = {}
# ---- P10 yay
def p10(L):
    s = masa(880, 520, 400, "#dfe5e9", "#f4efe4"); y = 285
    s += golge(330, 404, 330) + dik(30, 372, 560, 30, "#b98352", 3) + yol("M50 388q120-8 240 0t260 0", c="#8f5b30", k=2) + dik(40, 160, 80, 214, "#d3a070", 4, k=4) + yol("M58 190q20 60 0 160M84 180q-16 90 6 180M104 190q-8 60 0 150", c="#a87846", k=2.5) + "".join(el(80, b, 7, renk="#8b98a4") for b in (185, 350))
    x2 = 128 + L; s += dik(120, y - 46, 12, 92, "#6b7782", 3) + yayh(130, x2, y, 84, 10, 9) + dik(x2 - 2, y - 46, 12, 92, "#6b7782", 3)
    return s + itenel(x2 + 12, y + 20, -1, 1.35, "#4f7fb8", 500)
R["P10"] = paneller([p10(420), p10(210)], 880, 520)

# ---- P26 lastikli model (üstten)
def p26(sol, sag):
    s = dik(0, 0, 580, 520, "#e6c79c", c="none", k=0) + "".join(yol(f"M0 {40+i*62}C180 {22+i*62} 380 {64+i*62} 580 {36+i*62}", c="#cfa873", k=2.2) for i in range(9)) + dik(10, 10, 560, 500, "none", 8, "#b98352", 8)
    cx, cy = 290, 215
    def lastik(xb, xc, y):
        a, b = min(xb, xc), max(xb, xc); return dik(a - 9, y - 11, b - a + 18, 22, "none", 11, "#7c1717", 9) + dik(a - 9, y - 11, b - a + 18, 22, "none", 11, "#e0403a", 5)
    s += el(cx + 6, cy + 74, 78, 12, "#000", "none", 0, .15) + dik(cx - 72, cy - 66, 144, 132, "#3f86d0", 8, k=4) + dik(cx - 62, cy - 56, 124, 112, "#5b9ddf", 5, "none", 0) + yol(f"M{cx-50} {cy-46}H{cx+10}", c="#fff", k=6, op=.6)
    for n, yon in ((sol, -1), (sag, 1)):
        for y in ([cy] if n == 1 else [cy - 40, cy + 40] if n == 2 else []):
            xb, xc = cx + yon * 58, cx + yon * 236
            s += lastik(xb, xc, y) + el(xb, y, 8, renk="#aab4bc") + el(xc + 3, y + 5, 14, renk="#000", c="none", k=0, op=.2) + el(xc, y, 13, renk="#b7c1c9") + el(xc - 3, y - 3, 5, renk="#fff", c="none", k=0)
    return s + parmak(cx, cy - 4, -90, .95, "#6f9a5b", 200)
R["P26"] = paneller([p26(1, 1), p26(1, 2), p26(0, 2)], 580, 520)

# ---- P30 cam kapı
def p30():
    W, H = 1740, 700; s = duvar(W, H, "#f0ece2") + dik(0, 610, W, 90, "#c9b79c", c="none", k=0) + cizgi(0, 610, W, 610) + "".join(cizgi(a, 610, a + (a - 870) * .18, 700, "#a8967a", 2) for a in range(60, 1740, 180))
    s += dik(0, 0, W, 52, "#d9cfba", c="none", k=0) + cizgi(0, 52, W, 52) + dik(795, 36, 150, 34, "#6b7782", 4, k=4) + el(870, 606, 46, 8, "#56616c")
    s += dik(850, 70, 40, 534, "#bfe3ee", 3, k=4) + dik(850, 70, 40, 34, "#8b98a4", 3, k=4) + dik(850, 566, 40, 38, "#8b98a4", 3, k=4) + cizgi(862, 116, 862, 552, "#fff", 7, op=.85) + cizgi(880, 116, 880, 552, "#7fb6c9", 2.5)
    return W, H, s + itenel(848, 340, 1, 2.1, "#4f9d5b", 420) + itenel(892, 340, -1, 2.1, "#cf4540", 420)
R["P30"] = p30()

# ---- P44 yelkenli araba ve pervaneler
def pervane(x, y, b, yon, acik):
    """Masada duran vantilatör; yon=1 sağa üfler."""
    rx, ry, cy = 62, 128, -285; s = golge(0, 3, 95) + yol("M-85 0Q-80 -26-30 -32H30Q80 -26 85 0z", "#e9edf0", k=4) + dik(-11, cy + 60, 22, -cy - 90, "#c5ced5", 3, k=3.5) + "".join(el(-34 + i * 24, -13, 7, 5, "#8b98a4", k=2) for i in range(3)) + el(56, -13, 7, 6, "#43c465" if acik else "#8b2e2a", k=2)
    s += dik(-104, cy - 38, 92, 76, "#dfe5e9", 30, k=4) + "".join(cizgi(-88 + i * 12, cy - 18, -88 + i * 12, cy + 18, "#8b98a4", 4) for i in range(4))
    s += el(0, cy, rx, ry, "#f7fbfd", K, 4)
    if acik:
        s += el(0, cy, rx * .88, ry * .88, "#9cc3dc", "none", 0, .6) + "".join(yol(f"M{rx*.8*math.cos(a)*q:.1f} {cy+ry*.8*math.sin(a)*q:.1f}A{rx*.8*q:.1f} {ry*.8*q:.1f} 0 0 1 {rx*.8*q*math.cos(a+1.1):.1f} {cy+ry*.8*q*math.sin(a+1.1):.1f}", c=c, k=6, op=.75) for q, c in ((1, "#5b93b8"), (.72, "#ffffff"), (.48, "#5b93b8")) for a in (0, 2.1, 4.2))
    else:
        for k in range(3):
            a = -90 + k * 120; s += f'<g transform="translate(0,{cy}) scale({rx/ry},1) rotate({a})">' + yol("M8 -10C40 -52 96 -48 108 -14C112 10 60 16 8 10z", "#5b93b8", K, 4) + "</g>"
    s += "".join(el(0, cy, rx * q, ry * q, "none", "#6b7782", 2, .8) for q in (.33, .66)) + "".join(cizgi(0, cy, rx * math.cos(a), cy + ry * math.sin(a), "#6b7782", 2, op=.8) for a in (i * math.pi / 6 for i in range(12))) + el(0, cy, rx, ry, "none", K, 6) + el(0, cy, 14, 24, "#d9443a")
    ss = ""
    for yy, c in ((-70, "#e0403a"), (0, "#f2a71b"), (70, "#e0403a")):
        px = rx * math.sqrt(1 - (yy / ry) ** 2) * .9
        if acik: d = f"M{px:.0f} {cy+yy}q30-16 60 0t60 0t44-2"
        else: d = f"M{px:.0f} {cy+yy}q8 4 9 22l-2 {46 if yy else 50}"
        ss += yol(d, c=K, k=12) + yol(d, c=c, k=8)
    return f'<g transform="translate({x},{y}) scale({yon*b},{b})">{s}{ss}</g>'
def p44():
    W, H, y = 1840, 640, 540; s = masa(W, H, y, "#c99a6b", "#e8eef4") 
    s += pervane(205, y, 1.0, 1, True) + pervane(650, y, 1.0, 1, True) + pervane(1640, y, 1.22, -1, False)
    x = 1130; s += golge(x, y + 3, 170) + dik(x - 8, 110, 14, 350, "#a9743f", 3) + yol(f"M{x+6} 124C{x+40} 190 {x+44} 330 {x+6} 414L{x+126} 414C{x+120} 300 {x+80} 190 {x+6} 124z", "#ffffff", k=4) + yol(f"M{x-10} 124L{x-10} 414L{x-120} 414C{x-104} 300 {x-66} 200 {x-10} 124z", "#ffffff", k=4) + yol(f"M{x-74} 260H{x-14}M{x+42} 260H{x+94}M{x-104} 340H{x-14}M{x+38} 340H{x+112}", c="#b9c6cf", k=2.5) + yol(f"M{x-1} 110V84l40 13z", "#d9443a", k=3)
    s += yol(f"M{x-150} 452H{x+150}L{x+134} 500H{x-134}z", "#d9a441", k=4) + cizgi(x - 140, 468, x + 142, 468, "#fff", 4, op=.5) + teker(x - 84, y - 34, 34) + teker(x + 84, y - 34, 34)
    s += cokgen([(x + 104, y), (x + 178, y), (x + 178, y - 20), (x + 122, y - 46)], "#8a5a36", k=4) + cokgen([(x - 104, y), (x - 178, y), (x - 178, y - 20), (x - 122, y - 46)], "#8a5a36", k=4)
    return W, H, s
R["P44"] = p44()

# ---- P48 oyuncak tren
def tren(x, y):  # sol uç x, uzunluk 372; ön kanca ucu x+372
    s = golge(x + 175, y + 2, 180)
    for i in range(2):
        a = x + i * 112; s += dik(a, y - 92, 98, 66, "#f2c21c", 5, k=4) + cizgi(a + 8, y - 80, a + 90, y - 80, "#fff", 5, op=.6) + "".join(cizgi(a + 26 + 24 * k, y - 70, a + 26 + 24 * k, y - 32, "#c9970c", 3) for k in range(3)) + cizgi(a + 98, y - 40, a + 112, y - 40, K, 9) + teker(a + 24, y - 17, 17, "#d9a570") + teker(a + 74, y - 17, 17, "#d9a570")
    a = x + 224; s += dik(a + 46, y - 86, 80, 58, "#d9443a", 14, k=4) + dik(a, y - 132, 58, 106, "#d9443a", 5, k=4) + dik(a - 8, y - 144, 74, 16, "#8f2a24", 5, k=3.5) + dik(a + 13, y - 118, 32, 34, "#d9eef8", 4) + yol(f"M{a+84} {y-86}V{y-112}l-8-18h34l-8 18V{y-86}", "#3b4654", k=3.5) + dik(a, y - 36, 128, 14, "#8f2a24", 3) + el(a + 122, y - 60, 8, 12, "#ffe89a")
    return s + teker(a + 26, y - 21, 21, "#d9a570") + teker(a + 72, y - 17, 17, "#d9a570") + teker(a + 106, y - 17, 17, "#d9a570")
def ray(y, W): return "".join(dik(8 + i * 40, y + 8, 22, 14, "#8a5a36", 2, k=2) for i in range(19)) + dik(-5, y, W + 10, 10, "#aab4bc", 0, k=2.5)
def p48(t):
    W, y = 720, 372; s = duvar(W, 500, "#dff0f8") + bulut(130, 110, .6) + bulut(540, 90, .5) + yol("M-60 390C60 250 180 230 300 330C400 230 540 220 780 380z", "#a9cf95", "#6f9a5b", 3) + dik(0, y + 14, W, 120, "#b9d3a5", c="none", k=0) + ray(y, W) + tren(180, y)
    if t == 1: s += parmak(178, y - 62, 0, .86, "#7d5ba6", 60)
    if t == 2: s += cizgi(532, y - 29, 558, y - 29, K, 8) + el(572, y - 29, 15, 26, "none", K, 10) + el(572, y - 29, 15, 26, "none", "#aab4bc", 5) + yumruk(586, y - 28, 1, .85, "#7d5ba6", 60)
    if t == 3: s += ters(parmak(0, 0, 0, .86, "#7d5ba6", 60), 0).replace("translate(0,0)", f"translate({180+224+130+2},{y-60})", 1)
    return s
R["P48"] = paneller([g(p48(t), 0, -20) for t in (1, 2, 3)], 720, 470)

# ---- P56 sıra üstü malzemeler
def p56():
    W, H = 1740, 860; s = dik(0, 0, W, H, "#cfd8d3", c="none", k=0) + dik(24, 24, W - 48, H - 48, "#f3efe6", 26, "#a99c84", 6)
    # kareli kâğıt
    k = dik(8, 10, 400, 500, "#000", 0, "none", 0, .12) + dik(0, 0, 400, 500, "#ffffff", k=3) + "".join(cizgi(i * 25, 0, i * 25, 500, "#9cc4e4", 1.6) for i in range(1, 16)) + "".join(cizgi(0, i * 25, 400, i * 25, "#9cc4e4", 1.6) for i in range(1, 20))
    s += g(k, 90, 130, 1, -4)
    s += g(dino(0, 0, 420, 0, 1, "#2f8f8a", 62, 36, True), 600, 160, 1.2, 2) + g(dino(0, 0, 420, 0, 1, "#2f8f8a", 62, 36, True), 600, 300, 1.2, -1)
    s += el(1496, 236, 62, renk="none", c="#000", k=16, op=.12) + el(1490, 228, 62, renk="none", c=K, k=20) + el(1490, 228, 62, renk="none", c="#c3ccd3", k=13) + yol("M1444 196A56 56 0 0 1 1480 170", c="#fff", k=5)
    for i, y in enumerate((420, 480, 540)): d = f"M640 {y}c90-34 170 30 260 0s170 26 250 0"; s += yol(d, c="#7a4a2a", k=9) + yol(d, c="#e2b783", k=5, ek='stroke-dasharray="9 5"')
    def kalem(x, y, c, don): return g(dik(4, 8, 330, 26, "#000", 4, "none", 0, .12) + dik(0, 0, 30, 28, "#e79aa8", 6) + dik(28, 0, 22, 28, "#c3ccd3") + dik(50, 0, 250, 28, c) + cizgi(54, 9, 298, 9, "#fff", 5, op=.45) + cokgen([(300, 0), (352, 14), (300, 28)], "#f0d3a4") + cokgen([(336, 9.7), (352, 14), (336, 18.3)], c), x, y, 1, don)
    s += kalem(1260, 420, "#d63a2f", 6) + kalem(1270, 520, "#2f6fc4", -5)
    s += g(dik(6, 9, 960, 72, "#000", 4, "none", 0, .12) + cetvel(0, 0, 960, 72, 60, "#f3d27a"), 610, 670, 1, 1)
    return W, H, s
R["P56"] = p56()
if __name__ == "__main__": bas(__file__, R)
