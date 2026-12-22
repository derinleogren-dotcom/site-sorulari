import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *; from svciz import _id
R = {}
def egri(P):
    """Noktalardan geçen yumuşak eğri (Catmull-Rom -> bezier)."""
    d = f"M{P[0][0]} {P[0][1]}"
    for i in range(len(P) - 1):
        a, b, c, e = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        d += f"C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]} {c[1]}"
    return d
def ornek(P, adim):
    """Aynı eğri üzerinde eşit aralıklı (x, y, açı)."""
    T = []
    for i in range(len(P) - 1):
        a, b, c, e = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        b1 = (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6); c1 = (c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6)
        for j in range(40): t = j / 40; u = 1 - t; T.append(tuple(u**3 * b[k] + 3 * u * u * t * b1[k] + 3 * u * t * t * c1[k] + t**3 * c[k] for k in (0, 1)))
    T.append(P[-1]); o = []; kal = adim / 2
    for (x, y), (u, v) in zip(T, T[1:]):
        L = math.hypot(u - x, v - y)
        while kal <= L and L: o.append((x + (u - x) * kal / L, y + (v - y) * kal / L, math.degrees(math.atan2(v - y, u - x)))); kal += adim
        kal -= L
    return o
def okcuk(x, y, a=0, L=44, k=6, c="#26323d"): return g(ok(-L / 2, 0, L / 2, 0, c, k), x, y, 1, round(a, 1))

# ---------------- P12 kas dokusunda kılcal ağ
def p12():
    W, H = 1700, 900; i = _id(); q = random.Random(3); s = dik(0, 0, W, H, "#fdf1ea", c="none", k=0)
    s += f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="380" y1="0" x2="1320" y2="0"><stop offset="0" stop-color="#e04a40"/><stop offset=".5" stop-color="#9a55a0"/><stop offset="1" stop-color="#4d7fd0"/></linearGradient>'
    kn = [140, 295, 450, 605, 760]; ust = [-15] + kn + [915]; ara = []
    for j in range(6):
        y0, y1 = ust[j], ust[j + 1]; x = -70 - (j % 2) * 120; h = y1 - y0 - 52; cy = (y0 + y1) / 2
        while x < W:
            w = q.randint(225, 275); xa, xb = x, x + w
            if j in (2, 3): xa, xb = max(xa, 455), min(xb, 1245)
            if j in (2, 3) and x < 250: xa, xb = x, min(x + w, 250)
            if j in (2, 3) and x > 1300: xa, xb = max(x, 1450), x + w
            if j in (2, 3) and (xb < 260 or xa > 1440): y_, h_ = cy + (-22 if j == 2 else 22), h - 44
            else: y_, h_ = cy, h
            if xb - xa > 90:
                m = (xa + xb) / 2; s += dik(xa, y_ - h_ / 2, xb - xa, h_, "#f9cdc4", min(44, h_ / 2), "#b8665c", 3) + "".join(yol(f"M{xa+24} {y_-h_/2+t*h_/6:.0f}Q{m} {y_-h_/2+t*h_/6+5:.0f} {xb-24} {y_-h_/2+t*h_/6:.0f}", c="#dd9b90", k=2, op=.75) for t in range(1, 6)) + el(m + q.randint(-25, 25), y_ + q.randint(-8, 8), 24, 14, "#a4567e", "#6f3557", 2.5)
            ara.append((x + w + 26, j)); x += w + 52
    Y = [("M-20 450H300", 92), (egri([(280, 450), (350, 400), (410, 300), (470, 295)]), 44), (egri([(280, 450), (350, 500), (410, 600), (470, 605)]), 44), (egri([(280, 450), (380, 450), (480, 450)]), 40), (egri([(330, 410), (370, 270), (420, 150), (490, 140)]), 32), (egri([(330, 490), (370, 630), (420, 750), (490, 760)]), 32)]
    Y += [("M1400 450H1720", 92)] + [(egri([(1420, 450), (1350, 450 + t * 50), (1290, 450 + t * 150), (1230, 450 + t * 155)]), 44) for t in (-1, 1)] + [("M1430 450H1220", 40)] + [(egri([(1370, 450 + t * 40), (1330, 450 + t * 180), (1280, 450 + t * 300), (1210, 450 + t * 310)]), 32) for t in (-1, 1)]
    # yatay kılcallar: hafif dalgalı (gradyan için tam yatay olmasın)
    for y in kn: Y.append((f"M460 {y}" + "q40-7 80 0t80 0" * 5, 19))
    for x, j in ara:
        if 1 <= j <= 4 and 500 < x < 1200: Y.append((egri([(x - 6, ust[j]), (x + 5, (ust[j] + ust[j + 1]) / 2), (x - 4, ust[j + 1])]), 16))
    s += "".join(yol(d, c=K, k=k + 7) for d, k in Y) + "".join(yol(d, c=f"url(#{i})", k=k) for d, k in Y)
    s += "".join(okcuk(x, 450, 0, 80, 9) for x in (90, 220, 1500, 1620)) + "".join(okcuk(x, y, 0, 40, 4.5) for y, X in zip(kn, ((640, 1010), (560, 930), (690, 1060), (560, 930), (640, 1010))) for x in X)
    s += okcuk(384, 345, -58, 40, 5) + okcuk(384, 555, 58, 40, 5) + okcuk(1322, 360, 58, 40, 5) + okcuk(1322, 540, -58, 40, 5)
    return W, H, s + isaret("yildiz", 130, 270, 170, 412, 30) + isaret("ucgen", 860, 50, 800, 140, 30) + isaret("daire", 1580, 640, 1540, 488, 28) + isaret("kare", 1345, 868, 1190, 862, 28)
R["P12"] = p12()

# ---------------- P78 balık yüzgeci, mikroskop alanı
def p78():
    W, H = 1600, 900; cx, cy, r = 800, 450, 428; q = random.Random(9); s = duvar(W, H, "#ffffff"); ic = ""
    for a in range(15): yy = 40 + a * 62; ic += yol(f"M340 {yy+(yy-450)*-.12:.0f}Q800 {yy} 1260 {yy+(yy-450)*.1:.0f}", c="#dcd6b4", k=16, op=.55)
    for _ in range(170):
        a, b = q.randint(380, 1220), q.randint(20, 880); ic += g(el(0, 0, q.randint(20, 30), q.randint(13, 18), "#f3efd6", "#c9c29a", 2, .9) + el(q.randint(-6, 6), 0, 5, 4, "#b9b07f", "none", 0), a, b, 1, q.randint(-25, 25))
    genis = [([(330, 470), (440, 455), (560, 450)], 150), ([(1060, 450), (1170, 462), (1290, 440)], 150)]
    dal = [([(540, 420), (590, 340), (650, 290)], 62), ([(540, 480), (600, 560), (650, 610)], 62), ([(1075, 420), (1020, 330), (960, 286)], 62), ([(1075, 480), (1010, 570), (960, 616)], 62)]
    kil = [[(560, 450), (680, 440), (800, 460), (930, 442), (1060, 450)], [(640, 300), (740, 330), (830, 300), (900, 310), (970, 292)], [(645, 285), (720, 210), (820, 180), (910, 215), (965, 285)], [(640, 600), (730, 570), (820, 600), (900, 580), (970, 610)], [(645, 615), (720, 700), (820, 730), (910, 690), (965, 615)],
           [(740, 330), (775, 390), (800, 460)], [(800, 460), (840, 530), (820, 600)], [(820, 180), (850, 240), (830, 300)], [(820, 600), (790, 660), (820, 730)]]
    c = "#f6cfc4"
    ic += "".join(yol(egri(P), c="#8f4a42", k=k + 7) for P, k in genis + dal) + "".join(yol(egri(P), c="#8f4a42", k=33) for P in kil) + "".join(yol(egri(P), c=c, k=k) for P, k in genis + dal) + "".join(yol(egri(P), c=c, k=26) for P in kil)
    hucre = lambda x, y, a, b=1: g(el(0, 0, 14 * b, 9.5 * b, "#e07a68", "#a43f35", 2) + el(0, 0, 4.5 * b, 3 * b, "#b9503f", "none", 0), round(x, 1), round(y, 1), 1, round(a, 1))
    for (P, k), n in zip(genis + dal, (5, 5, 2, 2, 2, 2)):
        for j in range(n):
            o = (j - (n - 1) / 2) * (k - 26) / max(n - 1, 1); z = 9 if j % 2 else -6
            for x, y, a in ornek(P, 35):
                t = math.radians(a + 90); ic += hucre(x + z * math.sin(t) + o * math.cos(t), y - z * math.cos(t) + o * math.sin(t), a + q.randint(-14, 14))
    ic += "".join(hucre(X, y, a) for X, y, a in ((568, 408, -50), (596, 424, -30), (608, 478, 25), (574, 492, 48), (586, 470, 10), (1040, 412, 40), (1022, 432, 25), (1016, 476, -20), (1044, 494, -45), (1052, 470, -10)))
    for j, P in enumerate(kil):
        L = ornek(P, 41); ic += "".join(hucre(x, y, a, .92) for x, y, a in (L if j < 5 else L[1:-1]))
    akis = lambda x, y, a, L=46: g(dik(-L / 2 - 10, -11, L + 20, 22, c, 11, c="none", k=0, op=.92) + ok(-L / 2, 0, L / 2, 0, "#26323d", 5.5), x, y, 1, a)
    ic += akis(470, 453, -3, 70) + akis(1155, 460, 2, 70) + akis(870, 452, -8, 40) + akis(772, 322, -14, 34) + akis(780, 190, -12, 34) + akis(770, 582, 12, 34) + akis(775, 720, 12, 34)
    return W, H, s + mikroskop_alani(cx, cy, r, ic, "#f8f4dc") + isaret("yildiz", 190, 250, 420, 410, 34) + isaret("daire", 1390, 130, 905, 212, 30) + isaret("ucgen", 1420, 640, 1185, 505, 34)
R["P78"] = p78()

# ---------------- P17 hortumlar
def hortum(tur):
    w, h = 560, 500; s = dik(0, 0, w, h, "#eef1f3", c="none", k=0) + dik(0, 0, w, 120, "#d5e2e8", c="none", k=0) + cizgi(0, 120, w, 120, "#9aa6b0", 3); y = 285; a, b, m = 45, 515, 235
    if tur == 0:
        R1, d = 88, 52; t = R1 - d; g1, u = grad("#e9bd7a", "#a96f2d", "y", "#d99f52"); s += g1 + golge((a + b) / 2, y + R1 + 6, 240)
        s += yol(f"M{a+26} {y-R1}H{b}V{y+R1}H{a+26}A26 {R1} 0 0 1 {a+26} {y-R1}z", u, K, 4)
        s += yol(f"M{m} {y-R1}Q{m-24} {y-40} {m} {y}T{m} {y+R1}H{b}V{y-R1}z", "#efc78c", K, 3.5)
        q = random.Random(1); s += "".join(el(q.randint(m + 14, b - 10), y + sgn * q.randint(t + 8, R1 - 8), 3, 2, "#b67c38", "none", 0) for sgn in (-1, 1) for _ in range(30))
        s += yol(f"M{m+4} {y-t}H{b}V{y+t}H{m+4}Q{m-8} {y} {m+4} {y-t}z", "#6d4318", K, 3) + dik(m + 10, y - t + 8, b - m - 14, 12, "#9a6630", 3, c="none", k=0) + cizgi(a + 40, y - 54, m - 30, y - 54, "#fff", 10, op=.5)
    elif tur == 1:
        R1, d = 84, 9; s += golge((a + b) / 2, y + R1 + 6, 240)
        s += yol(f"M{a+30} {y-R1}Q{a+110} {y-R1+12} {m} {y-R1}Q{(m+b)/2} {y-R1-6} {b} {y-R1+2}V{y+R1}H{a+30}A30 {R1} 0 0 1 {a+30} {y-R1}z", "#cfe3ee", K, 4)
        s += yol(f"M{m} {y-R1}Q{m-22} {y-40} {m} {y}T{m} {y+R1}H{b}V{y-R1+2}Q{(m+b)/2} {y-R1-6} {m} {y-R1}z", "#eaf6fb", K, 3) + yol(f"M{m} {y-R1+d}Q{(m+b)/2} {y-R1+d-6} {b} {y-R1+d+2}M{m} {y+R1-d}H{b}", c="#5f8aa0", k=2.5)
        for x in (m + 20, m + 104, m + 188):   # kapakçık çiftleri, hepsi sağa açılır
            for sg in (-1, 1): s += yol(f"M{x} {y+sg*(R1-d)}C{x+34} {y+sg*54} {x+52} {y+sg*36} {x+62} {y+sg*9}C{x+74} {y+sg*32} {x+70} {y+sg*56} {x+58} {y+sg*(R1-d)}z", "#9cc7da", K, 3) + yol(f"M{x+20} {y+sg*62}Q{x+48} {y+sg*42} {x+58} {y+sg*22}", c="#fff", k=4, op=.8)
        s += yol(f"M{a+50} {y-50}Q{a+110} {y-40} {m-34} {y-50}", c="#fff", k=10, op=.8) + yol(f"M{a+70} {y+36}q40 10 80 0", c="#9dbccb", k=3)
    else:
        s += golge((a + b) / 2, y + 16, 240, .1) + dik(a, y - 7, b - a, 14, "#dff0f8", 7, "#6d8797", 2) + cizgi(a + 8, y - 2, b - 80, y - 2, "#fff", 3)
        ic = dik(-90, -26, 190, 52, "#dff0f8", c="none", k=0) + yol("M-90-26H-20M-90 26H-20", c="#6d8797", k=3) + yol("M-20-26Q-34 0-20 26H100V-26z", "#f7fcff", "#6d8797", 2.5) + yol("M-20-22H100M-20 22H100", c="#6d8797", k=1.6) + cizgi(-80, -12, -40, -12, "#fff", 6)
        i = _id(); s += lup(430, y, 78, 38) + f'<clipPath id="{i}"><circle r="74"/></clipPath><g transform="translate(430,{y})"><g clip-path="url(#{i})">' + el(0, 0, 76, renk="#f1f7fa", c="none", k=0) + ic + '</g></g>' + el(430, y, 78, renk="none", c="#4a5560", k=9)
    return s
R["P17"] = paneller([hortum(0), hortum(1), hortum(2)], 560, 500)

# ---------------- P35 dolaşım modeli
def p35():
    W, H = 1700, 950; q = random.Random(5); s = duvar(W, H, "#e9efe6") + dik(0, 860, W, 90, "#c08c5c", c="none", k=0) + cizgi(0, 860, W, 860) + dik(0, 860, W, 12, "#fff", c="none", k=0, op=.3)
    s += golge(850, 902, 620) + dik(400, 862, 130, 34, "#7b8791", 5) + dik(1170, 862, 130, 34, "#7b8791", 5) + dik(300, 22, 1100, 850, "#fdfdfb", 16, k=4)
    bu, bk = "#f3b3ab", "#8f4a42"
    kal = [egri([(770, 440), (640, 400), (480, 380), (420, 300), (430, 190), (520, 170)]), egri([(1180, 170), (1270, 190), (1280, 300), (1220, 380), (1060, 400), (930, 440)]), egri([(930, 520), (1060, 560), (1220, 575), (1285, 640), (1270, 735), (1180, 750)]), egri([(520, 750), (430, 735), (415, 640), (480, 575), (640, 560), (770, 520)])]
    s += "".join(yol(d, c=K, k=43) for d in kal) + "".join(yol(d, c="#eaf4f8", k=36) for d in kal) + "".join(yol(d, c=bu, k=25) for d in kal)
    ak = "M690 62C740 70 800 150 818 232Q822 282 770 280C700 292 600 290 552 280Q520 274 524 226C534 140 620 52 690 62z"
    for t in (0, 1):
        L = yol(ak, "#f6a9bb", K, 4) + "".join(el(a, b, q.randint(5, 10), q.randint(4, 7), "#e58ba1", "#c96d86", 1.5) for a, b in ((q.randint(560, 780), q.randint(130, 262)) for _ in range(46)) if 650 - (b - 110) * .7 < a < 720 + (b - 110) * .5)
        s += L if not t else ayna(L, 850)
    s += dik(520, 640, 660, 200, "#f4cf4a", 26, k=4) + "".join(el(q.randint(540, 1160), q.randint(656, 826), q.randint(5, 12), q.randint(4, 8), "#e2b52c", "#bd9219", 1.5) for _ in range(95))
    ince = [f"M510 {170+t*6}C560 {170+t*26} 640 {170+t*26} 700 {172+t*26}S800 {176+t*22} 850 {176+t*22}S1000 {172+t*26} 1060 {172+t*26}S1140 {170+t*26} 1190 {170+t*6}" for t in (-1, 0, 1, 2)] + [f"M510 {750+t*6}C560 {740+t*30} 600 {740+t*30} 660 {740+t*30}" + "q30-10 60 0t60 0" * 3 + f"C1110 {740+t*30} 1130 {740+t*30} 1190 {750+t*6}" for t in (-2, -1, 0, 1, 2)]
    s += "".join(yol(d, c=bk, k=11) for d in ince) + "".join(yol(d, c=bu, k=6) for d in ince)
    for x, y in ((520, 170), (1180, 170), (1180, 750), (520, 750)): s += dik(x - 13, y - 27, 26, 54, "#8b98a4", 4)
    gr, u = grad("#ef7e73", "#b92f2a", "r", "#d9483f"); s += gr + el(858, 492, 128, 92, "#000", "none", 0, .12)
    for x, y, d in ((752, 430, 18), (948, 430, -18), (948, 530, 18), (752, 530, -18)): s += g(dik(-26, -28, 52, 56, "#c43a33", 6), x, y, 1, d)
    s += el(850, 480, 128, 92, u, K, 4) + yol("M776 440Q800 408 846 404", c="#fff", k=13, op=.55) + yol("M850 389V571", c="#8f1f1b", k=3, op=.5)
    O = [(600, 392, 187), (424, 262, -84), (1272, 250, 84), (1110, 393, 170), (1110, 566, 6), (1283, 660, 90), (418, 650, -90), (600, 565, -4)]
    s += "".join(okcuk(x, y, a, 58, 8) for x, y, a in O)
    return W, H, s + isaret("yildiz", 1530, 480, 920, 480, 32) + isaret("ucgen", 170, 90, 650, 120, 32) + isaret("daire", 1540, 780, 1150, 818, 30) + isaret("kare", 160, 830, 626, 770, 30)
R["P35"] = p35()

# ---------------- P23 dolaşım şeması, çocuk silueti
def p23():
    W, H = 1700, 1040; X = 850; s = duvar(W, H, "#ffffff") + dik(330, 20, 1040, 1000, "#f1f6f8", 40, c="none", k=0)
    sil = "#d9dee2"; ko = "#aab4bc"
    L = [(f"M{X} 175V260", 66), (f"M{X-88} 292L{X-205} 440L{X-300} 560", 58), (f"M{X+88} 292L{X+205} 440L{X+300} 560", 58), (f"M{X-48} 640L{X-66} 800L{X-78} 950", 78), (f"M{X+48} 640L{X+66} 800L{X+78} 950", 78)]
    gov = f"M{X-112} 268Q{X} 236 {X+112} 268L{X+104} 470Q{X+100} 560 {X+100} 650H{X-100}Q{X-100} 560 {X-104} 470z"
    s += "".join(yol(d, c=ko, k=k + 8) for d, k in L) + yol(gov, ko, ko, 8) + el(X, 118, 82, 92, sil, ko, 4)
    for t in (-1, 1): s += el(X + t * 318, 584, 32, 34, sil, ko, 4) + g(yol("M-34 8Q-38-24-14-30H18Q34-26 36 8z", "#c2cad0", ko, 4), X + t * 84, 1000, 1.15)
    s += "".join(yol(d, c=sil, k=k) for d, k in L) + yol(gov, sil, "none", 0) + el(X, 118, 80, 90, sil, "none", 0)
    # giysi: tişört, şort, saç
    s += "".join(yol(f"M{X+t*92} 290L{X+t*165} 384", c=ko, k=74) + yol(f"M{X+t*92} 290L{X+t*165} 384", c="#e8ecee", k=67) for t in (-1, 1)) + yol(gov, "#e8ecee", "none", 0) + yol(f"M{X-40} 254Q{X} 292 {X+40} 254", sil, ko, 3)
    s += yol(f"M{X-102} 590H{X+102}L{X+116} 770H{X+18}L{X} 672L{X-18} 770H{X-116}z", "#cfd8de", ko, 4) + yol(f"M{X-80} 120C{X-96} 20 {X-30} 8 {X} 10S{X+96} 20 {X+80} 120C{X+70} 84 {X+40} 70 {X} 74S{X-70} 84 {X-80} 120z", "#b9c2c9", ko, 3)
    ak = f"M{X-28} 300C{X-62} 288 {X-96} 340 {X-100} 420Q{X-102} 468 {X-78} 466Q{X-48} 458 {X-30} 440C{X-22} 400 {X-24} 340 {X-28} 300z"
    s += yol(ak, "#f6a9b4", K, 3) + ayna(yol(ak, "#f6a9b4", K, 3), X)
    kir, mav = "#d9342b", "#3a6fc4"; D = []
    D += [(mav, f"M{X-18} 385V270C{X-18} 220 {X-24} 200 {X-30} 160M{X-24} 200Q{X-44} 150 {X-52} 110M{X-26} 180Q{X-16} 130 {X-22} 80", 9), (kir, f"M{X+12} 350V270C{X+12} 220 {X+14} 200 {X+20} 160M{X+16} 200Q{X+44} 150 {X+50} 110M{X+18} 180Q{X+8} 130 {X+12} 80", 9)]
    for t in (-1, 1):
        D += [(mav, f"M{X-18} 292Q{X+t*60} 268 {X+t*98} 308L{X+t*196} 438L{X+t*298} 566M{X+t*196} 438L{X+t*250} 540", 8), (kir, f"M{X+12} 282Q{X+t*70} 246 {X+t*116} 294L{X+t*216} 424L{X+t*318} 556M{X+t*216} 424L{X+t*290} 556", 8)]
        D += [(mav, f"M{X-14} 620Q{X-10+t*22} 650 {X+t*38} 700L{X+t*56} 800L{X+t*66} 966M{X+t*56} 800Q{X+t*44} 860 {X+t*50} 940", 9), (kir, f"M{X+14} 620Q{X+10+t*30} 650 {X+t*62} 700L{X+t*80} 800L{X+t*92} 966M{X+t*80} 800Q{X+t*96} 850 {X+t*84} 930", 9)]
        D += [(kir, f"M{X+14} 530Q{X+t*50} 520 {X+t*70} 550M{X+14} 570Q{X+t*40} 575 {X+t*62} 596", 6), (mav, f"M{X-14} 546Q{X+t*46} 540 {X+t*72} 568M{X-14} 590Q{X+t*36} 596 {X+t*54} 614", 6)]
        D += [(mav, f"M{X+4} 350Q{X+t*30} 340 {X+t*58} 356M{X+t*44} 350L{X+t*66} 336", 7), (kir, f"M{X+16} 372Q{X+t*36} 376 {X+t*66} 392M{X+t*48} 382L{X+t*70} 412", 7)]
    D += [(mav, f"M{X-14} 420V622", 12), (kir, f"M{X+14} 340Q{X+10} 312 {X+32} 316Q{X+46} 330 {X+20} 470L{X+14} 622", 12)]
    s += "".join(yol(d, c="#ffffff", k=k + 4) for c, d, k in D) + "".join(yol(d, c=c, k=k) for c, d, k in D)
    kal = f"M{X-28} 372C{X-34} 340 {X+4} 336 {X+14} 354C{X+34} 336 {X+70} 356 {X+62} 396C{X+56} 430 {X+40} 452 {X+28} 460C{X+4} 452 {X-26} 416 {X-28} 372z"
    s += yol(kal, "#d9342b", K, 3.5) + yol(f"M{X+14} 356Q{X+2} 400 {X+26} 456", c="#8f1f1b", k=3) + yol(f"M{X-16} 374q0-14 12-16", c="#fff", k=5, op=.7)
    return W, H, s + isaret("yildiz", 1500, 330, X + 44, 400, 32) + isaret("ucgen", 200, 640, X - 74, 440, 32) + isaret("daire", 1480, 850, X + 87, 890, 30) + isaret("kare", 200, 290, X - 146, 372, 30)
R["P23"] = p23()
bas(__file__, R)
