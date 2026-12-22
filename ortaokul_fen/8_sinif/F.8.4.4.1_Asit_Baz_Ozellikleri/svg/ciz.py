import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
R = {}
# P04 — yumurta kabuğu: sirke / su
KAB = [(-150, -30, 48, 10), (-84, -22, 40, 200), (-22, -30, 52, -14), (46, -24, 42, 170), (108, -32, 50, 24), (-116, -62, 36, 160), (66, -64, 38, -30), (-46, -66, 34, 20), (150, -26, 30, 190)]
def _kabuk(x, y, b, d): return g(yol(f"M{-b} {b*.25}C{-b*.7} {-b*.5} {b*.6} {-b*.6} {b} {b*.2}L{b*.55} {b*.05}L{b*.3} {b*.34}L{-b*.05} {b*.08}L{-b*.4} {b*.36}L{-b*.6} {b*.08}z", "#fdf3e6", "#8a7a68", 3) + yol(f"M{-b*.6} {-b*.06}Q0 {-b*.4} {b*.6} {-b*.1}", c="#fff", k=4), x, y, 1, d)
def _p04(sirke):
    W, H, y = 780, 700, 650; s = masa(W, H, 590, "#e3e7ea", "#dfe9ee"); ic = "".join(_kabuk(390 + a, y + b, c, d) for a, b, c, d in KAB)
    if sirke:
        r = random.Random(4)
        for a, b, c, d in KAB: ic += "".join(el(round(390 + a + r.uniform(-c, c)), round(y + b - r.uniform(2, 20)), round(r.uniform(3.5, 7), 1), renk="#fff", c="#5f97b8", k=1.8) for _ in range(9))
        ic += kabar(230, 350, 550, 560, 62, 7, (4, 10)) + kopuk(226, 554, 346, 5, 22, 4, (6, 10))
    return s + beher(390, y, 440, 560, .56, "#c6e2f0", True, ic)
R["P04"] = paneller([_p04(1), _p04(0)], 780, 700)
# P06 — iletkenlik devresi
def _p06(yanik):
    W, H, y = 800, 740, 690; s = masa(W, H, 610, "#4a5560", "#f3efe4")
    ic = "".join(dik(x - 11, y - 330, 22, 290, "#9aa6b0", 4) + cizgi(x - 4, y - 316, x - 4, y - 56, "#e3e9ed", 4) for x in (520, 640))
    s += beher(580, y, 290, 320, .62, "#c6e2f0", True, ic) + dik(420, y - 348, 320, 22, "#d3a070", 4) + "".join(dik(x - 11, y - 378, 22, 34, "#9aa6b0", 4) for x in (520, 640))
    s += ampul_yuva(215, 330, 62, yanik, 190) + dik(110, 330, 210, 280, "#c08a57", 4) + dik(96, 326, 238, 18, "#d3a070", 4) + pil_yuva(215, y - 4, 180, 74)
    s += kablo([(140, 306), (60, 306), (46, 480), (60, 620), (106, 640)], "#c62828") if 0 else ""
    def tel(d, c): return yol(d, c=K, k=12) + yol(d, c=c, k=7)
    s += tel(f"M322 {y-46}C400 {y-46} 372 560 372 470S330 310 292 306", "#c62828") + tel(f"M108 {y-46}C40 {y-46} 30 560 34 400C40 120 60 60 200 48S640 40 640 238", "#38444f")
    s += tel("M138 306C80 300 90 120 230 112S520 120 520 214", "#c62828") if 0 else tel("M138 306C74 292 60 100 220 84S520 100 520 238", "#c62828")
    return s + klips(520, y - 354, 0, "#c62828") + klips(640, y - 354, 0, "#38444f")
R["P06"] = paneller([_p06(0), _p06(1)], 800, 740)
# P12 — malzemeler (devre)
def _tel(x, y, c, o=1, don=0):
    d = "M-86 0C-150-60-80-130 0-100S120-10 40 10S-60-60 20-80S150-60 96 0"; return g(yol(d, c=K, k=12) + yol(d, c=c, k=7) + klips(-60, 92, -16, c).replace("translate(-60,92)", "translate(-58,98)") + klips(70, 98, 16, c), x, y, o, don)
def _p12():
    W, H = 1800, 920; s = masa(W, H, 220, "#c9d6d2", "#eef1ec")
    s += etiketli_sise(140, 540, 140, 400, .72, SU, "#2f78b7", "damla") + etiketli_sise(330, 560, 128, 370, .72, "#d3e8ee", "#7d3f98", "uzum")
    for i, x in enumerate((560, 790, 1020)): s += beher(x, 535 + (i % 2) * 22, 190, 230, 0)
    s += mezur(1230, 550, 78, 400, 0) + ampul_yuva(1430, 540, 62, False, 190) + pil_yuva(1660, 545, 200, 82)
    s += _tel(170, 740, "#c62828", 1.05, 8) + _tel(470, 760, "#2f6db5", 1.05, -12) + _tel(770, 740, "#3d8b4a", 1.05, 5)
    for i in (0, 1): s += g(golge(0, 14, 0) + dik(-140, -11, 280, 22, "#9aa6b0", 5) + cizgi(-128, -4, 128, -4, "#eef3f6", 4), 1085, 700 + i * 70, 1, -12)
    return W, H, s + gozluk(1480, 760, 1.2, "#3d8b4a")
R["P12"] = _p12()
# P20 — çinko, üç tüp
def _p20():
    W, H, y = 1680, 840, 770; s = masa(W, H, 720, "#c99a6b", "#e7edf3") + dik(60, y - 4, 1560, 14, "#000", 6, "none", 0, .14)
    s += dik(70, 330, 34, y - 330, "#6f8794") + dik(1576, 330, 34, y - 330, "#6f8794") + dik(50, y - 28, 1580, 30, "#6f8794", 4)
    for i in range(3):
        x = 280 + 560 * i; ic = cinko(-34, -34, 26, 3 + i) + cinko(26, -30, 27, 5 + i) + cinko(-2, -64, 25, 8 + i) + cinko(46, -72, 24, 11 + i) + cinko(-48, -76, 23, 14 + i)
        if i == 0:
            r = random.Random(2); ic += "".join(el(round(r.uniform(-62, 62)), round(r.uniform(-110, -36)), round(r.uniform(4, 8), 1), renk="#fff", c="#5f97b8", k=2) for _ in range(34)) + kabar(-62, -335, 62, -100, 46, 5, (4, 11)) + kopuk(-60, 60, -346, 4, 12, 3, (5, 9))
        s += tup(x, y - 24, 158, 680, .52, "#c6e2f0", ic)
    return W, H, s + dik(56, 316, 1568, 38, "#8aa3b1", 6)
R["P20"] = _p20()
# P22 — X sıvısında mavi turnusol
def _p22():
    W, H, y = 1600, 860, 790; s = masa(W, H, 640, "#eceff1", "#c9dcd8")
    s += statif(190, 700, 620, 380, 560)
    s += beher(570, y, 440, 470, .55, "#c6e2f0") + serit(570, 190, 92, 570, MAV, KIR, .41)
    yb = y - 6 - 450 * .55; s += yol(f"M354 {yb+22:.0f}Q570 {yb+46:.0f} 786 {yb+22:.0f}", c="#fff", k=2, op=.6)
    # plastik cımbız
    s += yol("M556 70L540 200Q540 236 562 240V214L572 90z", "#f2a33a", k=3.5) + yol("M584 70L600 200Q600 236 578 240V214L568 90z", "#e08a2c", k=3.5) + dik(546, 56, 48, 44, "#e08a2c", 8) + dik(536, 116, 68, 44, "#6b7782", 6)
    s += g(dik(-260 + 6, -46 + 10, 520, 92, "#000", 3, "none", 0, .13) + dik(-260, -46, 520, 92, KIR, 3) + cizgi(-246, -34, 246, -34, "#fff", 4, op=.35), 1200, 735, 1, -5)
    return W, H, s
R["P22"] = _p22()
# P27 — uyarı işaretleri
def _isaret(ic):
    return dik(0, 0, 430, 470, "#e9ecee", c="none", k=0) + cokgen([(215, 25), (425, 235), (215, 445), (5, 235)], "#ffffff", "#ffffff", 4) + cokgen([(215, 48), (402, 235), (215, 422), (28, 235)], "#ffffff", "#d5202b", 22) + g(ic, 215, 235)
SY = "#161616"
def _asindirici():
    def t(): return yol("M-64-15H46A15 15 0 0 1 46 15H-64z", "#fff", SY, 7) + yol("M-58 2H44A11 11 0 0 0 44 12H-58z", SY, SY, 1) + yol("M-66-22V22", c=SY, k=9)
    dam = lambda x, y, b=1: g(yol("M0-15C7-4 10 1 10 7A10 10 0 0 1-10 7C-10 1-7-4 0-15z", SY, "none", 0), x, y, b)
    s = g(t(), -22, -92, .92, 157) + g(t(), 82, -80, .92, 157)
    s = f'<g transform="translate(-30,-84) rotate(-24) scale(-.95,.95)">{t()}</g>'.replace("scale(-.95,.95)", "scale(.95,.95)") + f'<g transform="translate(66,-100) rotate(-24) scale(.95,.95)">{t()}</g>'
    s += dam(-98, -34) + dam(-98, -2, .85) + dam(2, -48) + dam(2, -16, .85)
    # metal çubuk (sol) ve el (sağ) — aşınma çukurlu
    s += yol("M-150 34H-116L-110 48L-104 40L-96 54L-88 38L-80 34H-32V62H-150z", SY, "none", 0) + yol("M-112 22q-10-8-4-18M-84 22q10-8 4-18M-98 24v-10", c=SY, k=4)
    h = "M8 34C-4 30-20 40-34 44" ; s += yol("M150 30V66C110 64 96 78 62 78H-6C-20 78-20 64-6 64H34L-12 66C-28 66-28 50-12 50L-22 48C-34 44-28 32-16 34L-10 36L-4 46L4 38L10 50L18 36L26 30C46 20 60 16 84 22C110 30 120 30 150 30z", SY, "none", 0) + cizgi(-10, 57, 36, 57, "#fff", 3) + yol("M-12 22q-10-8-4-18M16 22q10-8 4-18", c=SY, k=4)
    return s
def _alev(): return yol("M6-128C22-84 78-62 74 4C92-10 90-30 86-46C120 0 112 84 40 96H-44C-112 80-112 6-74-36C-74-18-68-4-56 2C-62-56-6-78 6-128z", SY, "none", 0) + yol("M4 88C-34 86-44 52-22 24C-18 40-10 44-4 46C-10 20 8 4 12-14C22 14 50 34 40 62C36 78 22 88 4 88z", "#fff", "none", 0) + dik(-84, 104, 168, 14, SY, 0, "none", 0)
def _kuru():
    k = lambda d: g(dik(-104, -10, 208, 20, SY, 10, "none", 0) + "".join(el(a, b, 15, renk=SY, c="none", k=0) for a in (-106, 106) for b in (-11, 11)), 0, 66, 1, d)
    return k(22) + k(-22) + yol("M0-124C58-124 82-86 78-46C76-22 62-12 50-6C46 4 50 22 40 30H-40C-50 22-46 4-50-6C-62-12-76-22-78-46C-82-86-58-124 0-124z", SY, "#fff", 6) + el(-31, -48, 21, 20, "#fff", "none", 0) + el(31, -48, 21, 20, "#fff", "none", 0) + yol("M0-26L-11-4Q0-10 11-4z", "#fff", "none", 0) + "".join(cizgi(a, 10, a, 28, "#fff", 4) for a in (-24, -8, 8, 24))
def _cevre():
    s = yol("M-86 60C-78 10-82-30-78-60C-90-78-112-84-126-86C-108-94-92-88-80-78C-84-100-90-112-98-124C-82-116-72-100-66-84C-60-104-48-112-34-118C-44-102-50-86-52-68C-36-80-22-80-6-76C-26-70-44-58-50-42C-48-6-50 24-40 60z", SY, "none", 0)
    s += yol("M-150 62C-110 52-60 58-20 62S20 70 34 84C10 96-60 92-92 84S-140 72-150 62z", SY, "none", 0)
    return s + g(yol("M-70 0C-40-40 24-38 52-6L86-32C80-12 80 12 86 32L52 6C24 38-40 40-70 0z", SY, "#fff", 5) + yol("M-52-12l12 12M-40-12l-12 12", c="#fff", k=4) + yol("M-22-20Q-12 0-22 20", c="#fff", k=4) + yol("M4-24L10-6M22-20L26-6M6 24L12 8", c="#fff", k=3), 48, 34, .8, 14)
R["P27"] = paneller([_isaret(a) for a in (g(_asindirici(), 0, 2, .9), _alev(), _kuru(), _cevre())], 430, 470, 14)
# P31 — fayansta damla testi (üstten)
def _p31():
    W, H = 1700, 840; s = dik(0, 0, W, H, "#5d7480", c="none", k=0) + "".join(cizgi(0, y, W, y, "#546a75", 3) for y in range(70, H, 110))
    s += dik(76, 52, 1560, 590, "#000", 22, "none", 0, .2) + dik(66, 38, 1560, 590, "#fbfcfd", 22, k=4) + dik(90, 62, 1512, 542, "none", 14, "#cfd8de", 4) + yol("M130 190L250 100M150 240L330 106", c="#e6edf1", k=10)
    for x, r1, damp in ((425, KIR, MAV), (1275, MAV, None)):
        s += dik(x - 292, 268, 600, 150, "#000", 5, "none", 0, .12) + dik(x - 300, 258, 600, 150, r1, 5)
        s += yol(f"M{x-104} 330C{x-110} 286 {x-60} 268 {x} 270S{x+112} 290 {x+106} 336S{x+50} 398 {x-6} 396S{x-98} 376 {x-104} 330z", damp or "#4672c6", "none", 0)
        s += el(x, 333, 58, 44, "#ffffff", "#ffffff", 3, .22) + yol(f"M{x-38} 322Q{x-30} 302 {x-6} 298", c="#fff", k=7, op=.95) + yol(f"M{x-44} 356Q{x} 388 {x+44} 354", c="#22365c", k=4, op=.35)
    return W, H, s + golge(860, 768, 300, .2) + g(damlalik(0, 0, 300, 90), 560, 740, 2.1)
R["P31"] = _p31()
# P36 — sirkede magnezyum
def _p36(son):
    W, H, y = 780, 720, 670; s = masa(W, H, 610, "#8fa9b5", "#f4f1ea"); d, u = grad("#c3ccd3", "#9aa6b0", "x", "#fbfdfe")
    def bant(y0, y1, gen, pur, ren, r):  # yassı metal şerit: yumuşak kıvrımlı, düz kesik uçlu
        n = 60; L_, R_, O = [], [], []
        for i in range(n + 1):
            q = y1 + (y0 - y1) * i / n; m = 392 + (636 - q) * .05 + 26 * math.sin((636 - q) / 74); w = gen * (.8 + .2 * math.cos((636 - q) / 60))
            L_.append((round(m - w - r.uniform(-pur, pur * .3), 1), round(q, 1))); R_.append((round(m + w + r.uniform(-pur, pur * .3), 1), round(q, 1))); O.append((m, q, w))
        s = cokgen(L_ + R_[::-1], ren, K, 3.5)
        if pur: return s + "".join(el(round(m + r.uniform(-w, w) * .7, 1), round(q, 1), round(r.uniform(2, 4.5), 1), renk=r.choice(["#5f6b76", "#b5bec5", "#4a5560"]), c="none", k=0) for m, q, w in O[2:-2])
        return s + "".join(yol("M" + "L".join(f"{m+w*f:.1f} {q:.1f}" for m, q, w in O[2:-2]), c=c, k=k) for f, c, k in ((-.45, "#ffffff", 11), (.6, "#a3aeb7", 6)))
    if not son: ic = bant(92, 636, 30, 0, "#ccd5db", random.Random(1)) + "".join(el(p, q, 5, renk="#fff", c="#5f97b8", k=2) for p, q in ((352, 600), (442, 574), (450, 520), (356, 500), (370, 420), (446, 440)))
    else: ic = bant(468, 636, 15, 5, "#848f98", random.Random(5)) + kabar(330, 440, 470, 625, 34, 6, (4, 8)) + kabar(300, 356, 490, 520, 44, 8, (5, 11)) + kopuk(250, 530, 352, 4, 16, 2, (6, 10))
    return s + beher(390, y, 400, 560, .58, "#c6e2f0", True, ic)
R["P36"] = paneller([_p36(0), _p36(1)], 780, 720)
# P40 — dört Petri kabı (üstten)
def _p40(k, m, a, zem="#eceff1"):
    s = dik(0, 0, 420, 500, "#e3e8eb", c="none", k=0) + petri(210, 250, 192, "#cfe6f1", yol("M80 330Q210 400 340 330M100 160Q140 110 200 96", c="#fff", k=5, op=.6))
    return s + g(serit(0, -110, 66, 220, k), 150, 250, 1, -5 + a) + g(serit(0, -110, 66, 220, m), 270, 250, 1, 6 - a) + yol("M60 268Q120 292 210 280T360 270", c="#fff", k=4, op=.4)
R["P40"] = paneller([_p40(KIR, KIR, 0), _p40(MAV, MAV, 3), _p40(KIR, MAV, -3), _p40(KIR, KIR, 5)], 420, 500)
# P45 — mermer deneyi malzemeleri
def _p45():
    W, H = 1800, 920; s = masa(W, H, 200, "#e6e2da", "#a9c4cf")
    s += beher(170, 520, 210, 260, 0) + beher(420, 520, 210, 260, 0) + etiketli_sise(660, 520, 140, 400, .7, "#d3e8ee", "#7d3f98", "uzum") + etiketli_sise(850, 530, 140, 390, .7, SU, "#2f78b7", "damla") + mezur(1050, 530, 84, 420, 0)
    s += g(golge(0, 4, 230) + yol("M-230 0L-206-96H206L230 0z", "#38444f") + yol("M-206-96L-170-160H170L206-96z", "#c6cfd6") + dik(-80, -72, 160, 46, "#a9c2ae", 6) + el(130, -48, 13, renk="#8b98a4"), 1440, 510, 1.15)
    s += tabak(300, 730, 420, "#5f9a86", "".join(mermer(a, b, 38, i + 2) for i, (a, b) in enumerate(((210, 716), (290, 704), (372, 712), (250, 748), (335, 752), (408, 742)))), .24)
    # maşa
    s += g(yol("M0 0C60-46 200-40 330-12L334-2C210-20 80-14 14 8z", "#f2a33a") + yol("M0 14C60 60 200 54 330 20L334 10C210 34 80 28 14 6z", "#e08a2c") + el(6, 7, 14, renk="#e08a2c"), 610, 740, 1.05, -8)
    # kâğıt havlu yığını
    s += golge(1190, 822, 170) + "".join(yol(f"M{1040+(i%2)*4} {800-i*14}L{1100+(i%2)*4} {700-i*14}H{1350+(i%2)*4}L{1300+(i%2)*4} {800-i*14}z", "#ffffff", "#8d9aa5", 2.5) for i in range(6)) + yol("M1090 706Q1200 690 1310 704", c="#d7dfe5", k=3, op=.8)
    return W, H, s + gozluk(1570, 760, 1.05, "#c0563f")
R["P45"] = _p45()
# P47 — cam şişe / delinen metal kutu
def _raf(): 
    s = dik(0, 0, 780, 760, "#d8d2c4", c="none", k=0) + "".join(cizgi(x, 0, x, 610, "#c8c1b1", 3) for x in range(60, 780, 130)); return s + dik(0, 600, 780, 70, "#b98650", k=3) + yol("M0 626q200 10 400 0t380 4M0 648q160-8 380 0t400-2", c="#9a6b3b", k=3, op=.6) + dik(0, 670, 780, 90, "#8f8a7c", c="none", k=0) + dik(0, 670, 780, 22, "#000", c="none", k=0, op=.18)
def _p47a():
    d, u = grad("#8a4a1f", "#6b3515", "x", "#b9692e"); p = "M350 130V210C350 250 230 250 230 330V570Q230 602 262 602H518Q550 602 550 570V330C550 250 430 250 430 210V130z"
    s = _raf() + golge(390, 606, 190) + d + yol(p, u, k=5, op=.95) + yol("M236 400Q390 424 544 400V570Q544 596 518 596H262Q236 596 236 570z", "#4f260e", "none", 0, .5) + yol("M262 340V560", c="#f0b98a", k=13, op=.7) + yol("M288 318Q300 286 330 272", c="#f0b98a", k=9, op=.6) + dik(338, 116, 104, 24, "#8a4a1f", 8, k=4)
    return s + yol("M362 116L370 78H410L418 116z", "#a8622f", k=4) + yol("M330 60Q330 34 390 34T450 60Q450 82 390 82T330 60z", "#c07a42", k=4) + yol("M350 56Q360 46 390 46", c="#f7d9bd", k=6)
def _p47b():
    r = random.Random(12); d, u = grad("#a3adb5", "#7f8a93", "x", "#dfe6ea"); s = _raf()
    s += yol("M150 616C140 600 220 598 390 600S650 600 640 618C632 640 540 632 470 640S400 662 330 648S158 640 150 616z", "#4c3015", "none", 0, .75) + yol("M300 640C304 690 292 720 306 738A9 9 0 0 0 322 730C318 700 326 670 326 644z", "#4c3015", "none", 0, .75) + yol("M470 634C474 660 468 680 478 692A7 7 0 0 0 490 684C486 668 492 650 492 632z", "#4c3015", "none", 0, .75)
    s += d + yol("M240 230V604H540V230Q540 214 524 214H256Q240 214 240 230z", u, k=5) + '<clipPath id="kutu"><rect x="242" y="216" width="296" height="386"/></clipPath>' + yol("M240 230L262 190H518L540 230z", "#c3ccd3", k=4) + dik(424, 152, 64, 40, "#8b98a4", 5, k=4) + yol("M290 196C290 150 380 150 380 196", c=K, k=16) + yol("M290 196C290 150 380 150 380 196", c="#aab4bc", k=9) + cizgi(262, 250, 262, 580, "#fff", 7, op=.6)
    lek = lambda x, y, b, c="#a9521f": yol("M" + "L".join(f"{x+b*r.uniform(.7,1.25)*math.cos(a):.0f} {y+b*r.uniform(.6,1.1)*math.sin(a):.0f}" for a in (i * 2 * math.pi / 13 for i in range(13))) + "z", c, "#7a3a18", 2)
    s += '<g clip-path="url(#kutu)">'
    for x, y, b in ((300, 280, 34), (480, 330, 44), (330, 420, 40), (300, 540, 54), (430, 556, 60), (506, 490, 32), (392, 498, 26)): s += lek(x, y, b) + lek(x + 4, y + 2, b * .6, "#cf7a35") + "".join(el(round(x + r.uniform(-b, b)), round(y + r.uniform(-b, b) * .8), r.uniform(2, 5), renk=r.choice(["#7a3a18", "#d98a48"]), c="none", k=0) for _ in range(10))
    s += yol("M260 575h270", c="#7a3a18", k=8, op=.5)
    for x, y, b in ((292, 548, 14), (330, 566, 9), (412, 552, 16), (456, 572, 10), (486, 548, 8), (376, 578, 8)): s += lek(x, y, b, "#17120e")
    s += '</g>'
    for x, y in ((292, 560), (412, 566), (456, 580)): s += yol(f"M{x-6} {y}Q{x-9} 590 {x-5} 616H{x+7}Q{x+4} 590 {x+6} {y}z", "#6d4a20", "none", 0, .85)
    return s + yol("M240 604H540", c=K, k=5)
R["P47"] = paneller([_p47a(), _p47b()], 780, 760)
# P49 — çinko + asit, balon
def _p49(son):
    W, H, y = 780, 820, 770; s = masa(W, H, 690, "#d3a673", "#e2ebee"); my = y - 390 - 8
    P = [(-74, -28), (-24, -24), (30, -28), (82, -26), (-50, -58), (4, -60), (56, -58)]
    ic = "".join(cinko(a, b + (8 if son else 0), 15 if son else 29, i + 3) for i, (a, b) in enumerate(P if not son else [(a, -14 - (0 if b > -40 else 16)) for a, b in P]))
    if not son: ic += "".join(el(a, b, 5, renk="#fff", c="#5f97b8", k=2) for a, b in ((-84, -58), (-20, -84), (40, -90), (92, -60), (8, -96)))
    else: ic += kabar(-110, -60, 110, -16, 26, 2, (4, 8)) + kabar(-104, -134, 104, -40, 50, 6, (5, 11)) + kopuk(-96, 96, -140, 4, 16, 3, (6, 10))
    s += erlen(390, y, 380, 390, .54, "#c6e2f0", ic, 86)
    # seçilen balon: 1'de boş, sarkık; 2'de şişkin (farklı renk, P09'dan ayrı)
    return s + (balon_sisik(390, my, 138, 47, "#e0413c") if son else balon_sonuk(390, my, 34, "#e0413c", False, -1, 1.35))
R["P49"] = paneller([_p49(0), _p49(1)], 780, 820)
# P53 — devrilmiş etiketsiz şişe
def _p53():
    W, H = 1800, 960; s = masa(W, H, 190, "#5f7683", "#e9ede6")
    s += yol("M470 452C520 420 660 450 760 440S1000 470 1010 560S900 700 760 720S640 800 480 780S190 790 150 690S220 540 300 540S430 500 470 452z", "#cfe6f1", "#e9f6fc", 5, .72) + yol("M250 660C300 600 420 590 520 610M640 700C740 690 840 640 880 590M560 520Q640 500 700 510", c="#ffffff", k=8, op=.75)
    s += g(sise(0, 0, 170, 400, 0, SU, None).split("/>", 1)[1], 110, 370, 1, 101)
    s += golge(690, 396, 40) + g(dik(-26, -22, 52, 44, "#2f78b7", 6) + cizgi(-14, -22, -14, 22, "#1f4f7a", 3) + cizgi(0, -22, 0, 22, "#1f4f7a", 3) + cizgi(14, -22, 14, 22, "#1f4f7a", 3), 690, 370, 1, 24)
    s += rulo(1130, 420, 170, 270)
    # kova
    d, u = grad("#d8584a", "#b9402f", "x", "#ef8a7c"); s += golge(1560, 512, 170) + yol("M1410 270C1420 90 1700 90 1710 270", c=K, k=12) + yol("M1410 270C1420 90 1700 90 1710 270", c="#c3ccd3", k=6) + d + yol("M1400 262L1440 500Q1560 530 1680 500L1720 262z", u, k=4) + el(1560, 262, 160, 38, "#f2b1a8", k=4) + el(1560, 270, 142, 28, "#bfe0f2", "#6fa9c9", 3) + yol("M1470 268Q1520 256 1570 262", c="#fff", k=6)
    s += eldiven(1130, 850, .86, -12, "#7fb58a") + eldiven(1300, 860, .86, 6, "#7fb58a", True)
    s += gozluk(1585, 610, .95, "#e0a03a")
    # turnusol kutusu
    s += golge(1620, 884, 130) + yol("M1500 780H1740V880H1500z", "#f7f3e6", k=4) + yol("M1500 780L1520 740H1760L1740 780z", "#e6dfc8", k=4) + yol("M1740 780L1760 740V842L1740 880z", "#d3c9a8", k=4) + "".join(dik(1530 + i * 27, 700 + (i % 2) * 8, 20, 64, KIR if i < 4 else MAV, 2, k=2.5) for i in range(8)) + yol("M1500 780L1510 760H1750L1740 780z", "#e6dfc8", k=3) + dik(1520, 808, 90, 42, KIR, 4, k=2.5) + dik(1630, 808, 90, 42, MAV, 4, k=2.5)
    return W, H, s + golge(960, 872, 0) + g(damlalik(0, 0, 210, 82), 590, 890, 1.6)
R["P53"] = _p53()
bas(__file__, R)
