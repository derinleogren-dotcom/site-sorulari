import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *; from svciz import _id
R = {}
# ---------------- P06 soluk borusu iç yüzeyi (gırtlak üstte)
def soluk(hasta):
    w, h = 760, 860; q = random.Random(7 + hasta); s = dik(0, 0, w, h, "#f3f9fc" if not hasta else "#f0f0ec", c="none", k=0) + dik(-5, -5, 300, h + 10, "#f7c9c0", c="none", k=0)
    for y in (90, 330, 570, 810): s += dik(34, y - 88, 104, 176, "#dbe6ee", 50, "#8fa5b5", 3.5) + "".join(el(q.randint(56, 116), y + q.randint(-66, 66), 8, 6, "#b9cbd8", "#8fa5b5", 1.5) for _ in range(9))
    s += yol("M196-10Q184 200 202 430T194 870", c=K, k=17) + yol("M196-10Q184 200 202 430T194 870", c="#e0524c", k=11) + yol("M232-10Q244 200 228 430T238 870", c=K, k=15) + yol("M232-10Q244 200 228 430T238 870", c="#5b8bd6", k=9)
    n = 15; H = h / n; sag = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]; bos = {2, 5, 6, 10, 13} if hasta else set()
    # mukus tabakası önce (tüyler içine uzansın)
    xm = 506
    if not hasta:
        s += yol(f"M{xm} -10V{h+10}H{xm+58}" + "".join(f"q{8 if j%2 else -8}-36 0-73" for j in range(12)) + f"V-10z", "#f4eeb4", "#cbbf6a", 3, .95)
    else:
        s += yol(f"M452 -10V{h+10}H604C640 800 588 760 612 700S656 610 616 540S574 470 610 400S662 300 620 230S580 140 612 80S600 10 606-10z", "#8a6a45", "#5a4026", 4) + yol("M480-10V870M540-10Q556 200 536 430T548 870", c="#a5835a", k=9, op=.6)
    for j in range(n):
        y = j * H
        if (j % 6) == 3: s += yol(f"M292 {y}H430Q452 {y+H/2} 430 {y+H}H292z", "#f3e3a6" if not hasta else "#c9ab74", K, 3) + "".join(el(q.randint(350, 424), y + q.randint(12, int(H) - 10), 8, 7, "#fdf7d2" if not hasta else "#8a6a45", "#b9a552", 1.5) for _ in range(8)) + el(318, y + H / 2, 13, 11, "#8c3d63", "none", 0); continue
        s += dik(292, y, 132, H, "#f0a39c" if not hasta else "#dc9c92", 5, k=3) + el(344 + (j % 3) * 9, y + H / 2, 19, 13, "#a4567e", "#6f3557", 2.5)
        for t in range(6):
            yy = y + 5 + t * (H - 10) / 5
            if not hasta: s += yol(f"M424 {yy:.0f}Q466 {yy:.0f} 512 {yy-10:.0f}", c=K, k=6.5) + yol(f"M424 {yy:.0f}Q466 {yy:.0f} 512 {yy-10:.0f}", c="#e98f86", k=3)
            elif j not in bos:
                L, dy = (q.randint(12, 26), q.randint(-4, 8)) if t % 3 else (q.randint(30, 40), q.randint(20, 36)); d = f"M424 {yy:.0f}q{L*.7:.0f} 0 {L} {dy}"; s += yol(d, c=K, k=6.5) + yol(d, c="#e98f86", k=3)
    s += cizgi(290, 0, 290, h, "#b56b62", 4)
    toz = lambda x, y, r, c: g(yol(f"M{-r} {-r*.4}L{-r*.2} {-r}L{r*.9} {-r*.6}L{r} {r*.4}L{r*.1} {r}L{-r*.8} {r*.6}z", c, K, 1.5), x, y, 1, q.randint(0, 90))
    if not hasta: s += "".join(toz(xm + 32 + q.randint(-12, 14), y, 9, "#6b625a") for y in (60, 170, 290, 372, 505, 610, 742, 815)) + "".join(ok(632, y, 632, y - 120, "#26323d", 10) for y in (190, 400, 610, 820))
    else: s += "".join(toz(q.randint(462, 594), q.randint(8, 850), q.randint(6, 13), "#1d1a18") for _ in range(85))
    return s
R["P06"] = paneller([soluk(0), soluk(1)], 760, 860)

# ---------------- P08 harita
def arac(tur, x, y, a, c="#d9483f"):
    if tur == "oto": s = dik(-42, -20, 84, 40, c, 13) + dik(-20, -16, 36, 32, "#cfe6f2", 6, k=2) + dik(-12, -16, 22, 32, c, 3, k=2) + el(40, -12, 3, 5, "#ffe88a", "none", 0) + el(40, 12, 3, 5, "#ffe88a", "none", 0)
    elif tur == "oto2": return arac("oto", x, y, a, c)
    elif tur == "bus": s = dik(-78, -25, 156, 50, c, 9) + dik(58, -20, 14, 40, "#cfe6f2", 3, k=2) + "".join(dik(-62 + i * 38, -13, 28, 26, "#fff", 4, k=2, op=.55) for i in range(3))
    else: s = dik(-86, -26, 118, 52, c, 4) + cizgi(-80, 0, 26, 0, K, 2, op=.4) + dik(38, -22, 44, 44, "#f4f6f7", 8) + dik(62, -18, 12, 36, "#cfe6f2", 3, k=2)
    k = {"oto": 42, "bus": 78}.get(tur, 86)
    duman = "".join(el(-k - 16 - i * 21, (-1) ** i * 6 + 6, 10 + i * 5, 8 + i * 4, "#8d9499", "none", 0, .75 - i * .14) for i in range(4))
    return g(duman + el(3, 7, k, 24, "#000", "none", 0, .15) + s, x, y, 1, a)
def ev(x, y, b=1):
    return g(golge(0, 3, 92) + dik(-72, -92, 144, 92, "#fbe3b5") + dik(38, -170, 20, 50, "#b5674a") + yol("M-94-88L0-164L94-88z", "#c9543f", K, 4) + dik(-18, -56, 36, 56, "#8a5a36", 3) + el(10, -27, 3, renk="#f2c230", k=1) + dik(-60, -70, 28, 28, "#cfe6f2", 2) + dik(32, -70, 28, 28, "#cfe6f2", 2) + yol("M-46-70v28M-60-56h28M46-70v28M32-56h28", k=2), x, y, b)
def okul(x, y, b=1):
    s = golge(0, 3, 170) + dik(-160, -110, 320, 110, "#f3d9a0", k=3.5) + dik(-168, -122, 336, 16, "#b5674a", 3) + dik(-50, -150, 100, 150, "#f7e6bd", k=3.5) + yol("M-64-148L0-196L64-148z", "#b5674a", K, 4) + el(0, -124, 17, renk="#fff") + yol("M0-124v-10M0-124h8", k=3) + dik(-22, -62, 44, 62, "#5b7fa5", 3) + cizgi(0, -62, 0, 0)
    s += "".join(dik(a, yy, 26, 30, "#cfe6f2", 2, k=2.5) for a in (-146, -108, 74, 116, -76 + 0) if abs(a + 13) > 52 for yy in (-94, -48))
    return g(s + cizgi(0, -196, 0, -250, K, 4) + yol("M2-250q16-8 30 0t26 0v24q-14 8-28 0t-28 0z", "#d9342b", K, 2.5), x, y, b)
def fabrika(x, y, b=1):
    s = golge(0, 3, 170) + "".join(yol(f"M{a} -110L{a+7} -250H{a+35}L{a+42} -110z", "#c98068") + dik(a + 8, -236, 28, 14, "#fff", k=2.5) for a in (-138, -76))
    s += yol("M-20-92L-20-140L40-96V-140L100-96V-140L160-96V0H-160V-110H-20z", "#a9b4bc", K, 4) + "".join(dik(a, -66, 32, 26, "#ffe9a3", 2, k=2.5) for a in (-140, -92, -4, 46, 98)) + dik(-44, -58, 34, 58, "#6b7782", 2)
    return g(s, x, y, b)
def dumanli(P, c="#8d9499", tohum=1, k=1):
    """P: (x, y, r, opaklık) yumakları."""
    q = random.Random(tohum); return "".join(el(x + q.randint(-6, 6), y + q.randint(-6, 6), r * k, r * .8 * k, c, "none", 0, o) + el(x - r * .25, y - r * .25, r * .55, r * .42, "#c4cace", "none", 0, o * .7) for x, y, r, o in P)
def p08():
    W, H = 1700, 960; q = random.Random(12); s = dik(0, 0, W, H, "#cfe3b4", c="none", k=0)
    A, B = (150, 650), (1500, 112); aci = math.degrees(math.atan2(B[1] - A[1], B[0] - A[0])); r = math.radians(aci); nx, ny = -math.sin(r), math.cos(r)
    # park
    s += yol("M470 930C360 880 560 760 720 660S1020 530 1180 500S1650 440 1670 580S1660 900 1540 930S640 960 470 930z", "#9fce7f", "#6fa457", 4) + yol("M1120 800C1080 740 1180 690 1290 700S1450 740 1420 800S1160 850 1120 800z", "#9ad4ee", "#5a9cbd", 4) + yol("M1180 770q30-10 60 0M1300 745q30-10 60 0", c="#fff", k=5, op=.8)
    # ana yol
    yolc = lambda k, c, o=0, kes="", i=-160, j=1800: cizgi(A[0] + i * math.cos(r) + nx * o, A[1] + i * math.sin(r) + ny * o, A[0] + j * math.cos(r) + nx * o, A[1] + j * math.sin(r) + ny * o, c, k, kes)
    s += yolc(222, K) + yolc(214, "#d8d3c8") + yolc(158, "#5f6a73") + yolc(5, "#ffffff", 0, "34 26") + yolc(3, "#fff", 74) + yolc(3, "#fff", -74)
    yer = lambda t, o: (A[0] + t * math.cos(r) + nx * o, A[1] + t * math.sin(r) + ny * o)
    for t, o, tur, c, ters in ((330, 38, "oto", "#d9483f", 0), (560, 38, "bus", "#f2b632", 0), (800, 38, "oto", "#4c7fb0", 0), (1040, 38, "kam", "#7f9f6a", 0), (1255, 38, "oto", "#f4f6f7", 0), (250, -38, "kam", "#c98068", 1), (520, -38, "oto", "#8a6fb0", 1), (730, -38, "oto", "#5aa39a", 1), (950, -38, "bus", "#d9483f", 1), (1200, -38, "oto", "#e08a2c", 1)):
        x, y = yer(t, o); s += arac(tur, round(x), round(y), aci + 180 * ters, c)
    # park yolu + ağaçlar
    P2 = "M240 890C420 930 560 880 700 800S900 660 1010 610S1220 620 1330 590S1500 520 1545 410"
    s += yol(P2, c="#b89b6a", k=46) + yol(P2, c="#f3e5c3", k=38)
    for x, y, h, c in ((960, 585, 100, "#4f9a43"), (1180, 560, 105, "#6cae55"), (780, 690, 105, "#6cae55"), (600, 775, 115, "#5b9a4b"), (1390, 560, 95, "#4f9a43"), (1620, 610, 130, "#6cae55"), (1500, 710, 160, "#5b9a4b"), (900, 830, 140, "#5b9a4b"), (1030, 780, 125, "#4f9a43"), (1625, 780, 150, "#4f9a43"), (760, 925, 125, "#6cae55"), (980, 930, 135, "#6cae55"), (1200, 935, 120, "#5b9a4b"), (1330, 925, 130, "#4f9a43"), (1490, 915, 145, "#5b9a4b")): s += golge(x, y, h * .3) + agac(x, y, h, c)
    s += "".join(el(q.randint(1150, 1560), q.randint(860, 920), 5, renk=q.choice(["#f2b632", "#e2574c", "#fff"]), k=1.2) for _ in range(12))
    # fabrika
    s += dumanli([(455, 95, 24, .85), (480, 65, 30, .8), (520, 45, 36, .75), (570, 36, 38, .65), (630, 34, 40, .5), (392, 90, 22, .85), (412, 60, 28, .8), (446, 32, 32, .7), (700, 46, 40, .35)], "#6f777d") + fabrika(510, 352, 1.0)
    s += "".join(agac(x, y, h) for x, y, h in ((60, 300, 130), (290, 330, 120), (200, 220, 105), (780, 262, 120), (900, 200, 120), (1040, 150, 110))) + ev(150, 440, .85)
    # okul ve ev
    s += okul(1545, 408, .88) + ev(118, 938, 1.0)
    # yürüyüş çizgileri
    a0, b0 = yer(70, 92), yer(1362, 92)
    s += cizgi(a0[0], a0[1], b0[0], b0[1], "#fff", 17, "34 22") + cizgi(a0[0], a0[1], b0[0], b0[1], "#f07d12", 10, "34 22") + yol(P2, c="#fff", k=17, ek='stroke-dasharray="34 22"') + yol(P2, c="#1f5fc4", k=10, ek='stroke-dasharray="34 22"')
    return W, H, s + el(a0[0], a0[1], 23, renk="#f07d12", c="#fff", k=5) + el(240, 890, 23, renk="#1f5fc4", c="#fff", k=5)
R["P08"] = p08()

# ---------------- P11 davlumbaz filtresi (üstten)
def filtre(kirli):
    w, h = 800, 600; q = random.Random(5); s = dik(0, 0, w, h, "#e9ecee", c="none", k=0) + "".join(cizgi(q.randint(0, 700), y, q.randint(500, 800), y + 6, "#d3d9dd", 3, op=.7) for y in range(20, 600, 42)); i = _id()
    x0, y0, fw, fh = 70, 62, 660, 470; s += dik(x0 + 10, y0 + 14, fw, fh, "#000", 22, c="none", k=0, op=.18)
    dg, u = grad("#dfe5e9", "#8f9ba4", "x", "#c3ccd2") if not kirli else grad("#8c6a48", "#4a3220", "x", "#6e4e31"); s += dg + dik(x0, y0, fw, fh, u, 22, k=4) + f'<clipPath id="{i}"><rect x="{x0+38}" y="{y0+38}" width="{fw-76}" height="{fh-76}" rx="8"/></clipPath>'
    s += f'<g clip-path="url(#{i})">' + dik(x0, y0, fw, fh, "#9aa6ae" if not kirli else "#5a3d25", c="none", k=0)
    bx, by = 33, 24; j = 0
    for r_ in range(int(fh / by) + 2):
        for c_ in range(int(fw / bx) + 2):
            x, y = x0 + 20 + c_ * bx + (bx / 2 if r_ % 2 else 0), y0 + 26 + r_ * by; a, b = bx * .40, by * .72
            dolu = kirli and q.random() < .9; c = "#f7f8f8" if not kirli else ("#3b2614" if dolu else "#d8cdbd")
            if kirli and dolu and q.random() < .45: continue
            s += cokgen([(round(x), round(y - b)), (round(x + a), round(y)), (round(x), round(y + b)), (round(x - a), round(y))], c, "#5f6b74" if not kirli else "#2e1c0e", 2)
    if kirli:
        s += "".join(yol(f"M{x} {y}c{a*.5}-{b} {a}-{b*.4} {a} {b*.2}S{a*.3} {b*1.2} -{a*.2} {b}S-{a*.7} {b*.4} 0 0z", c, "none", 0, o) for x, y, a, b, c, o in ((190, 180, 190, 90, "#4a2f18", .9), (420, 260, 210, 100, "#553619", .88), (260, 380, 180, 80, "#4a2f18", .9), (560, 150, 120, 70, "#553619", .85), (590, 400, 110, 70, "#432a15", .9), (130, 300, 100, 60, "#5e3d1f", .85)))
        s += "".join(yol(f"M{x} {y}q{a*.4}-14 {a} 0", c="#a57a4c", k=6, op=.55) for x, y, a in ((220, 200, 90), (460, 280, 110), (300, 400, 80), (600, 420, 60)))
    s += "</g>" + dik(x0 + 38, y0 + 38, fw - 76, fh - 76, "none", 8, k=3) + dik(x0 + 14, y0 + 14, fw - 28, fh - 28, "none", 14, c="#fff" if not kirli else "#a57a4c", k=3, op=.7)
    s += yol(f"M340 {y0+fh-24}Q400 {y0+fh-48} 460 {y0+fh-24}", c=K, k=13) + yol(f"M340 {y0+fh-24}Q400 {y0+fh-48} 460 {y0+fh-24}", c="#d3dade" if not kirli else "#7a583a", k=7)
    if not kirli: s += yol("M110 150L200 72M120 240L300 76", c="#fff", k=14, op=.45) + "".join(yol("M0-24Q3-3 24 0Q3 3 0 24Q-3 3-24 0Q-3-3 0-24z", "#fff", "none", 0).join(("", "")) and g(yol("M0-24Q3-3 24 0Q3 3 0 24Q-3 3-24 0Q-3-3 0-24z", "#ffffff", "#9fb2bd", 2), a, b, z) for a, b, z in ((690, 96, 1.3), (640, 140, .7)))
    else: s += "".join(yol(f"M{x} {y0+fh-6}q-3 {d*.6} -10 {d}a11 11 0 1 0 22 0q-6-{d*.4} -4-{d}z", "#3f2814", K, 2.5) for x, d in ((190, 30), (570, 38), (640, 18))) + yol("M96 90l4 60M706 300l-3 90", c="#3f2814", k=10, op=.7)
    return s
R["P11"] = paneller([filtre(0), filtre(1)], 800, 600)

# ---------------- P13 pamuklu tüpler
def gosteri(sig):
    w, h = 820, 560; q = random.Random(3); s = masa(w, h, 440, "#8fa7a3", "#f3f1e9"); y = 230; x1, x2 = 190, 580
    for x in (260, 510): s += golge(x, 482, 60) + dik(x - 52, 466, 104, 16, "#4a5560", 4) + dik(x - 6, y + 40, 12, 190, "#aab4bc", 2)
    # hortum ve puar
    hr = f"M{x2+34} {y}C{x2+90} {y} {x2+92} {y+80} {x2+94} {y+130}"
    s += golge(690, 484, 84) + yol(hr, c=K, k=25) + yol(hr, c="#59646e", k=18) + yol("M690 340C640 344 622 384 626 424C630 466 654 482 690 482S750 466 754 424C758 384 740 344 690 340z", "#c4473c", K, 4) + dik(664, 322, 40, 30, "#8b98a4", 5) + yol("M648 420q-2-34 22-50", c="#fff", k=9, op=.5) + yol("M640 440q50 14 100 0", c="#8f2c24", k=3)
    pam = lambda c, d: "".join(el(385 + a, y + b, 34, 27, c, d, 3) for a, b in ((-56, -14), (-58, 16), (-18, -20), (-20, 22), (22, -18), (24, 20), (58, -12), (56, 16))) + el(385, y, 74, 34, c, "none", 0) + "".join(yol(f"M{385+a} {y+b}q12-10 24 0t20 2", c=d, k=2.5, op=.7) for a, b in ((-66, -6), (-20, -8), (24, 6), (-40, 18), (8, -24)))
    s += dik(x1, y - 46, x2 - x1, 92, "#dcecf5", 0, c="none", k=0, op=.6)
    if sig: s += "".join(yol(f"M{x1+10} {y+d}q30-14 56 0t60-2", c="#9aa1a5", k=6, op=.5) for d in (-14, 4, 20))
    s += pam("#ffffff", "#aeb9c1") if not sig else pam("#c99b52", "#8a6227") + "".join(el(q.randint(320, 445), y + q.randint(-28, 30), q.randint(8, 15), q.randint(6, 10), "#96682a", "none", 0, .6) for _ in range(16))
    s += yol(f"M{x1} {y-46}H{x2}M{x1} {y+46}H{x2}", k=4) + el(x1, y, 12, 46, "#eaf4f9" if not sig else "#59646e", K, 4, .9) + yol(f"M{x1+30} {y-30}H{x2-30}", c="#fff", k=8, op=.8)
    s += yol(f"M{x2-6} {y-50}H{x2+16}L{x2+40} {y-16}V{y+16}L{x2+16} {y+50}H{x2-6}z", "#59646e", K, 4)
    if sig:
        s += yol(f"M{x1+8} {y-50}H{x1-14}L{x1-36} {y-18}V{y+18}L{x1-14} {y+50}H{x1+8}z", "#59646e", K, 4)
        s += dik(x1 - 74, y - 13, 44, 26, "#e0a050", 2) + dik(x1 - 146, y - 13, 72, 26, "#ffffff", 2) + dik(x1 - 158, y - 13, 15, 26, "#f0592a", 4) + dik(x1 - 172, y - 12, 16, 24, "#8d9499", 6)
        s += yol(f"M{x1-164} {y-22}q-16-34 2-66t-4-68", c="#aab2b7", k=7, op=.8) + yol(f"M{x1-150} {y-24}q12-26-2-50t6-50", c="#c0c7cb", k=5, op=.8)
    for x in (260, 510): s += yol(f"M{x-13} {y-58}H{x+13}V{y+58}H{x-13}z", "none", K, 11) + yol(f"M{x-13} {y-58}H{x+13}V{y+58}H{x-13}z", "none", "#8b98a4", 5)
    return s
R["P13"] = paneller([gosteri(0), gosteri(1)], 820, 560)

# ---------------- P31 vadi
def cam_(x, y, h, c="#3f7d4a", e=-7):
    s = dik(-6, -h * .2, 12, h * .2, "#8a6242", k=2.5) + "".join(yol(f"M{-h*a} {-h*b}Q0 {-h*b+9} {h*a} {-h*b}L0 {-h*(b+.42)}z", c, K, 3) for a, b in ((.27, .14), (.22, .34), (.16, .54)))
    return f'<g transform="translate({x},{y}) skewX({e})">{s}</g>'
def egik(x, y, h, c="#6cae55", e=-20):
    """Rüzgârda sağa eğilmiş yapraklı ağaç."""
    s = h / 200; return g(yol("M-9 0C-6-50-2-80 18-112L30-108C16-76 12-40 13 0z", "#8a6242") + yol("M-30-96C-52-132-20-172 20-172C60-196 120-176 138-150C168-150 176-120 146-112C150-94 110-88 90-94C70-78 20-76 6-86C-8-80-26-84-30-96z", c, K, 3.5) + yol("M10-146q40-20 84-8M30-118q44-14 92-10", c="#fff", k=5, op=.3) + yol("M160-160l34 4M170-134l30 2", c="#6f8f5f", k=4), x, y, s)
def arsa(x, y, tur, w=250):
    s = yol(f"M{x-w*.42} {y-46}H{x+w*.5}L{x+w*.42} {y+46}H{x-w*.52}z", "#dcc08f", K, 3.5) + yol(f"M{x-w*.42} {y-46}H{x+w*.5}L{x+w*.42} {y+46}H{x-w*.52}z", "none", "#fff", 3, .9, 'stroke-dasharray="14 12"')
    return s + "".join(dik(a - 4, b - 30, 8, 32, "#a9713f", 2, k=2.5) for a, b in ((x - w * .42, y - 46), (x + w * .5, y - 46), (x + w * .42, y + 46), (x - w * .52, y + 46))) + isaret(tur, x - 2, y, b=36)
def p31():
    W, H = 1800, 860; dg, u = grad("#a9d7f0", "#eef7fa"); s = dg + dik(0, 0, W, H, u, c="none", k=0)
    s += yol("M-10 330C120 200 220 190 330 280S560 420 700 440S1150 460 1300 400S1560 190 1700 200T1810 250V870H-10z", "#a9c7a0", "#7d9f76", 3) + yol("M-10 420C140 330 240 340 380 440S700 520 900 520S1300 520 1450 450S1700 320 1810 340V870H-10z", "#94bf7c", "#6d9a58", 3)
    s += bulut(1560, 90, .75) + yol("M-10 560Q400 520 900 545T1810 530V870H-10z", "#86b967", "#5f8f45", 3)
    s += yol("M1810 640C1500 610 1350 625 1180 640S700 640 560 660S200 640-10 665V700C200 676 400 690 570 694S1000 676 1190 676S1500 650 1810 684z", "#8fcdf0", "#5a9cbd", 3)
    # duman: soldan sağa, giderek incelen
    q = random.Random(6)
    for i in range(62):
        t = i / 61; x = 570 + 900 * t; y = 200 - 30 * math.sin(t * 2.2) + 150 * t ** 1.3; rr = 34 + 62 * t; o = .62 * (1 - t) ** .9 + .07
        s += el(round(x), round(y + q.randint(-18, 18) * (1 + t)), round(rr), round(rr * .72), "#7a8288", "none", 0, round(o * .8, 2)) + el(round(x - 8), round(y - 14 + q.randint(-12, 12)), round(rr * .6), round(rr * .42), "#b3babf", "none", 0, round(o * .6, 2))
    s += g(yol("M-6-96C0-130 20-140 70-150L96-120C50-116 34-100 34-90z", "#7a8288", "none", 0, .8), 470, 330) + g(yol("M-6-96C0-130 20-140 70-150L96-120C50-116 34-100 34-90z", "#7a8288", "none", 0, .8), 555, 330)
    # fabrika
    s += golge(560, 604, 180) + "".join(yol(f"M{a} 470L{a+9} 236H{a+45}L{a+54} 470z", "#c98068") + dik(a + 7, 256, 40, 18, "#fff", k=2.5) + dik(a + 5, 300, 44, 18, "#fff", k=2.5) for a in (456, 540)) + yol("M610 500V438L668 484V438L726 484V604H410V464H610z", "#a9b4bc", K, 4) + "".join(dik(a, 510, 36, 30, "#ffe9a3", 2, k=2.5) for a in (428, 480, 610, 664)) + dik(546, 530, 42, 74, "#6b7782", 2)
    # çam ormanı (solda) ve sağa eğilmiş ağaçlar
    for x, y, h, c in ((40, 520, 210, "#4c8f56"), (130, 505, 230, "#3f7d4a"), (225, 515, 215, "#4c8f56"), (315, 530, 190, "#3f7d4a"), (85, 570, 220, "#3a7344"), (180, 572, 230, "#4c8f56"), (275, 580, 200, "#3a7344")): s += cam_(x, y, h, c, -9)
    s += "".join(egik(x, y, h, c) for x, y, h, c in ((800, 590, 150, "#6cae55"), (985, 596, 185, "#5b9a4b"), (1185, 584, 160, "#6cae55"), (1390, 590, 190, "#5b9a4b"), (1560, 570, 165, "#6cae55"), (1680, 584, 180, "#5b9a4b")))
    s += arsa(215, 765, "daire") + arsa(840, 765, "yildiz") + arsa(1240, 765, "ucgen") + egik(1560, 800, 170, "#5b9a4b") + egik(490, 810, 150, "#6cae55")
    return W, H, s + "".join(yol(f"M{x} {y}q6-22 10-26M{x+8} {y}q8-16 16-18", c="#5f8f45", k=4) for x, y in ((60, 850), (400, 850), (640, 780), (1040, 830), (1460, 750), (1730, 830), (1000, 730)))
R["P31"] = p31()
bas(__file__, R)
