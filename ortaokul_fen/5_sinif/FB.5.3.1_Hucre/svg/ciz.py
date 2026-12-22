import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from ortak_hucre import *
from ortak_hucre import _id
R = {}
# P17 mikroskop ve dört işaret
def p17():
    W, H = 1500, 860; s = masa(W, H, 770, "#dfe5e9", "#eef4ee"); m = 1.05; mx, my = 750, 800; q = lambda a, b: (mx + a * m, my + b * m)
    s += mikroskop(mx, my, m)
    a, b = q(-50, -696); s += isaret("yildiz", 470, 90, a - 14, b, 30)
    a, b = q(-50, -356); s += isaret("ucgen", 470, 330, a - 8, b, 30)
    a, b = q(-175, -297); s += isaret("daire", 420, 520, a, b, 28)
    a, b = q(-50, -108); s += isaret("kare", 470, 690, a - 20, b, 28)
    return W, H, s
R["P17"] = p17()
def yanak(x, y, rx, ry, t, renk="#bfd9ee", kenar="#5a88b5", cek="#2f5f9e", no=9, ben="#4f80b3"):
    r = random.Random(t); d = blob(x, y, rx, ry, no, t, .13); s = yol(d, renk, kenar, 3)
    s += kirp(d, nokta(x - rx, y - ry, x + rx, y + ry, 70, ben, (1.5, 4), t, .45) + nokta(x - rx, y - ry, x + rx, y + ry, 16, "#ffffff", (4, 9), t + 5, .35))
    nx, ny = x + r.uniform(-.12, .12) * rx, y + r.uniform(-.12, .12) * ry; return s + el(f1(nx), f1(ny), 27, 24, cek, "#1d3f70", 3) + el(f1(nx - 7), f1(ny - 6), 8, 5, "#fff", "none", 0, .3)
def p18():
    W, H, s = 1500, 860, siyah(1500, 860); C = [(560, 215, 125, 100), (870, 190, 135, 95), (440, 440, 110, 120), (755, 430, 145, 112), (1050, 410, 118, 125), (610, 670, 135, 98), (910, 665, 140, 105)]
    return W, H, s + alan(750, 430, 405, "".join(yanak(*c, i + 3) for i, c in enumerate(C)), "#f4f8fb")
R["P18"] = p18()
def p19():
    W, H = 1700, 850; s = siyah(W, H)
    s += alan(425, 425, 398, doku(20, 20, 830, 830, 235, 118, "#5f8c3e", "#e3f2cb", 11, ic_kloro(34, 15), 4), "#e3f2cb")
    s += alan(1275, 425, 398, doku(870, 20, 1680, 830, 330, 118, "#7d8893", "#f7f8f4", 11, ic_cek(20), 9), "#f7f8f4")
    return W, H, s
R["P19"] = p19()
def bezelye_paketi(x, y, b=1, don=0):
    r = random.Random(3); d = yk([(-150, -105), (150, -105), (158, 105), (-158, 105)], 16); ic = "".join(kure(f1(-132 + 26 * (i % 11) + r.uniform(-6, 6) + (13 if i // 11 % 2 else 0)), f1(-70 + 21 * (i // 11) + r.uniform(-5, 5)), 16, "#6fb843", "#4d9130") for i in range(77))
    s = el(8, 14, 165, 112, "#000", "none", 0, .14) + yol(d, "#dff0dc", k=3.5) + kirp(d, ic) + yol(d, "#e8f6f2", K, 3.5, .22)
    s += dik(-152, -118, 304, 26, "#3c8a3a", 3) + dik(-160, 90, 320, 26, "#3c8a3a", 3) + "".join(cizgi(-145 + i * 14, -114, -145 + i * 14, -97, "#fff", 2, op=.5) + cizgi(-150 + i * 14.4, 94, -150 + i * 14.4, 112, "#fff", 2, op=.5) for i in range(22))
    s += yol("M-118-70Q-104 0-122 62M-60-78Q-20-60 20-80M60 74Q90 40 128 60", c="#fff", k=8, op=.65); return g(s, x, y, b, don)
def seker(x, y, b=1, don=0):
    d, u = grad("#ffc06b", "#ec7d1f"); return d + g(el(4, 8, 42, 24, "#000", "none", 0, .12) + yol("M-46 2C-48-24-20-30 0-25C20-30 48-24 46 2C44 24 22 26 12 19C5 15-5 15-12 19C-22 26-44 24-46 2z", u, "#a34f10", 3) + el(-16, -14, 13, 5, "#fff", "none", 0, .7), x, y, b, don)
def balon(x, y, rx, ry, renk="#4a9be0", koyu="#1f67ab", don=0, dugum=True):
    d, u = grad("#c4e4fb", renk, "r"); s = el(6, ry * .16, rx, ry, "#000", "none", 0, .1) + (yol(f"M-9 {ry+15}L0 {ry-4}L9 {ry+15}Q0 {ry+20}-9 {ry+15}z", renk, koyu, 3) if dugum else "") + el(0, 0, rx, ry, u, koyu, 3.5) + yol(f"M{-rx*.62} {-ry*.25}Q{-rx*.55} {-ry*.62} {-rx*.2} {-ry*.74}", c="#fff", k=9, op=.8)
    return d + g(s, x, y, 1, don)
def erik(x, y, r=56):
    d, u = grad("#b98ad0", "#6b3286", "r"); return d + el(x + 6, y + 10, r, r * .92, "#000", "none", 0, .15) + el(x, y, r, r * .95, u, "#43185c", 3.5) + yol(f"M{x+r*.15} {y-r*.8}Q{x+r*.6} {y-r*.2} {x+r*.2} {y+r*.75}", c="#43185c", k=3, op=.7) + yol(f"M{x+r*.12} {y-r*.78}Q{x+r*.1} {y-r*1.1} {x+r*.36} {y-r*1.25}", c="#6b4a2a", k=6) + el(x - r * .4, y - r * .42, r * .2, r * .11, "#fff", "none", 0, .6)
def p20():
    W, H = 1600, 880; s = duvar(W, H, "#d8b184") + "".join(yol(f"M0 {y}Q{400} {y-14} 800 {y+4}T1600 {y-6}", c="#b98a57", k=2.5, op=.6) for y in range(60, 880, 92)) + "".join(yol(f"M{x} {y}q60-22 120 0t120 4", c="#b98a57", k=2, op=.4) for x, y in [(90, 110), (1300, 210), (1220, 800), (40, 700)])
    s += cokgen([(130, 800), (1130, 800), (1090, 860), (160, 860)], "#000", "none", 0, .13)
    A = [(230, 90), (1010, 90), (1120, 640), (120, 640)]; B = [(270, 124), (970, 124), (1064, 596), (176, 596)]
    s += yol(yk([(120, 640), (1120, 640), (1086, 812), (154, 812)], 10), "#4c9447") + yol("M160 700H1108M168 760H1098", c="#2f6a30", k=2, op=.35) + yol(yk(A, 14), "#6db45c", k=4)
    s += yol(yk(B, 16), "#3f7f3c") + cokgen([(270, 124), (970, 124), (980, 176), (262, 176)], "#4f9448", "none", 0) 
    d, u = grad("#e9f8f6", "#bfe6e6"); s += d + yol(yk([(262, 166), (978, 166), (1050, 584), (190, 584)], 20), u, "#7fb9bd", 3, .95)
    s += el(400, 215, 90, 14, "#fff", "none", 0, .7) + el(860, 545, 110, 13, "#fff", "none", 0, .6)
    s += balon(640, 375, 205, 150, don=-8, dugum=False) + yol("M842 392l30-4-4 24z", "#4a9be0", "#1f67ab", 3) + erik(345, 290, 62) + seker(885, 235, 1, 20) + seker(945, 480, 1.05, -35) + seker(330, 500, 1.05, 15) + seker(560, 205, .92, -12)
    # saydam örtü: ağız kenarından taşan kıvrımlar
    s += yol("M196 82Q300 66 420 84T640 74T860 86T1046 80L1010 172Q880 150 760 168T500 164T256 172z", "#f4fbff", "#8fb4c4", 2.5, .55) + yol("M100 634Q210 604 330 626T600 616T880 630T1146 626L1132 706Q1040 734 960 700T760 712T540 698T300 716T112 700z", "#f4fbff", "#8fb4c4", 2.5, .55)
    s += yol("M196 82L100 634L186 588L262 170zM1046 80L1146 626L1054 588L980 170z", "#f4fbff", "#8fb4c4", 2.5, .5) + yol("M330 640Q340 670 328 700M610 632Q600 668 616 694M890 640Q880 676 896 702M480 84Q474 120 486 150M800 88Q806 124 796 156", c="#fff", k=5, op=.9)
    return W, H, s + bezelye_paketi(1370, 470, 1.18, 12)
R["P20"] = p20()
def petek(x, y, r, a=46, tohum=2):
    q = random.Random(tohum); V = {}; s = dik(x - r, y - r, 2 * r, 2 * r, "#7a4a24", c="none", k=0); hx, hy = a * math.sqrt(3), a * 1.5
    def v(px, py):
        k = (round(px / 6), round(py / 6)); return V.setdefault(k, (f1(px + q.uniform(-6, 6)), f1(py + q.uniform(-6, 6))))
    for i in range(int(-r / hy) - 1, int(r / hy) + 2):
        for j in range(int(-r / hx) - 1, int(r / hx) + 2):
            cx, cy = x + (j + (i % 2) / 2) * hx, y + i * hy; P = [v(cx + a * math.cos(math.pi / 6 + t * math.pi / 3), cy + a * math.sin(math.pi / 6 + t * math.pi / 3)) for t in range(6)]
            I = [(cx + (p[0] - cx) * .8, cy + (p[1] - cy) * .8) for p in P]; s += yol(yk(I, 6), q.choice(["#f3e2bf", "#efdab2", "#f6e8ca"]), "#4f2d12", 2.5) + yol(yk([(cx + (p[0] - cx) * .66 + 3, cy + (p[1] - cy) * .66 + 3) for p in P], 5), "#fbf3de", "none", 0, .7)
    return s
def p21():
    W, H = 1700, 880; s = masa(W, H, 730, "#7d5130", "#ecdfc4") + "".join(yol(f"M0 {y}Q500 {y-12} 900 {y+5}T1700 {y-4}", c="#5a3518", k=2.5, op=.5) for y in (785, 830))
    s += alan(1270, 440, 385, petek(1270, 440, 385), "#f3e2bf") + el(1270, 440, 399, renk="none", c="#c29a45", k=9)
    # eski pirinç mikroskop: dikey boru, üç ayak
    d, u = grad("#f6e2a0", "#a87923", "x", "#d6a944"); m = golge(0, 4, 190, .3) + yol("M-150 0Q-150-26-120-28H120Q150-26 150 0z", u) + dik(-126, -330, 26, 304, u, 3) + dik(108, -120, 0, 0) + dik(-134, -350, 42, 26, u, 5)
    m += dik(-126, -262, 0, 0) + dik(-112, -520, 0, 0) + dik(-120, -500, 18, 160, u, 3) + yol("M-120-500Q-60-520 0-500V-476Q-60-494-102-476z", u) + dik(-96, -170, 180, 16, u, 3) + dik(-34, -178, 68, 8, "#dff0f6", 1, k=2) + el(-2, -96, 40, 14, "#e9f4f8", "#7a5718", 4) + cizgi(-2, -82, -2, -30, "#7a5718", 9)
    m += dik(-34, -560, 68, 300, u, 4) + dik(-42, -540, 84, 16, u, 3) + dik(-42, -390, 84, 16, u, 3) + dik(-42, -290, 84, 16, u, 3) + yol("M-22-260H22L12-196H-12z", u) + dik(-46, -604, 92, 46, u, 8) + el(0, -604, 30, 7, "#3a2a10") + yol("M-20-520V-400M-20-372V-300", c="#fff", k=6, op=.5) + el(-113, -410, 22, renk=u)
    s += d + g(m, 285, 790, 1.12)
    # gaz lambası
    d, u = grad("#e2b85a", "#8c6420", "x", "#c99a3c"); s += d + golge(620, 792, 110, .3) + el(620, 500, 150, 170, "#ffd86b", "none", 0, .3) + yol("M555 790Q545 772 570 768L596 726Q540 716 536 676Q536 640 580 634H660Q704 640 704 676Q700 716 644 726L670 768Q695 772 685 790z", u) + dik(588, 606, 64, 30, u, 5) + el(668, 621, 13, renk=u) + yol("M596 606C560 570 556 520 590 480V392H650V480C684 520 680 570 644 606z", "#eef7fa", K, 3.5, .65) + alev(620, 592, 92, False) + yol("M582 560Q566 525 594 488", c="#fff", k=6, op=.8)
    # şişe mantarı
    d, u = grad("#dcb27a", "#a97844", "x", "#c99a62"); s += d + golge(790, 802, 70, .3) + yol("M738 690L748 800Q790 816 832 800L842 690z", u) + el(790, 690, 52, 15, "#e6c596") + "".join(el(a, b, c, 3, "#7a4f27", "none", 0, .6) for a, b, c in [(762, 730, 8), (800, 752, 10), (775, 775, 7), (822, 722, 6), (790, 690, 9), (815, 786, 7)])
    return W, H, s
R["P21"] = p21()

# P22 kuşbakışı kasaba
def ev(x, y, w=70, h=46, cati="#c8674a", duvar_="#f3e6cf"):
    return el(x + 6, y + 3, w * .6, 8, "#000", "none", 0, .15) + dik(x - w / 2, y - h, w, h, duvar_, k=2.5) + yol(f"M{x-w*.6} {y-h}L{x-w*.36} {y-h-w*.42}H{x+w*.36}L{x+w*.6} {y-h}z", cati, k=2.5) + dik(x - 7, y - 24, 14, 24, "#8a5a36", k=2) + dik(x - w * .38, y - 34, 13, 13, "#a9d5ee", k=1.8) + dik(x + w * .2, y - 34, 13, 13, "#a9d5ee", k=1.8)
def araba(x, y, renk, yuk, yon=1):
    s = dik(-34, -34, 68, 20, renk, 3, k=2.5) + "".join(kure(a, -38, 9, yuk) for a in (-22, -7, 8, 22)) + "".join(el(a, -10, 11, renk="#8a5a36", k=2.5) + el(a, -10, 3, renk="#333", c="none", k=0) for a in (-20, 20)) + cizgi(34, -24, 58, -14, "#6b4a2a", 5)
    return g(s, x, y) if yon == 1 else g(ayna(s, 0), x, y)
def p22():
    W, H = 1700, 940; s = duvar(W, H, "#a9cf86"); cx, cy = 850, 480
    q = random.Random(5); s += "".join(el(q.randint(0, W), q.randint(0, H), q.randint(18, 60), q.randint(6, 16), "#94bd72", "none", 0, .6) for _ in range(60))
    s += yol(f"M{cx-60} 960L{cx-40} 640Q{cx} 560 {cx} 480", c="#d9c193", k=84)
    # taş sur
    s += el(cx, cy + 26, 742, 392, "none", "#6d747a", 62) + el(cx, cy, 742, 392, "none", K, 64) + el(cx, cy, 742, 392, "none", "#b4b9bd", 58)
    n = 96
    for i in range(n):
        a = 2 * math.pi * i / n; c, d_ = math.cos(a), math.sin(a); s += cizgi(f1(cx + 713 * c), f1(cy + 363 * d_), f1(cx + 771 * c), f1(cy + 421 * d_), "#7c858c", 3)
        b = a + math.pi / n; e = .5
        s += dik(f1(cx + 766 * math.cos(b) - 12), f1(cy + 416 * math.sin(b) - 16), 24, 20, "#cfd4d8", 3, k=2)
    s += el(cx, cy, 742, 392, "none", "#7c858c", 2.5) + el(cx, cy, 711, 361, "#c6df9f", K, 3)
    # surun açıklığı (yol geçer)
    s += yol("M752 960L772 800H908L932 960z", "#d9c193", "none", 0) + "".join(dik(x, 800, 44, 110, "#a7adb2", 4) + dik(x - 5, 790, 54, 20, "#cfd4d8", 3) + "".join(cizgi(x + 2, y, x + 42, y, "#7c858c", 2.5) for y in (836, 862, 888)) for x in (722, 914))
    # ince çit
    F = [(cx + 640 * math.cos(2 * math.pi * i / 110), cy + 300 * math.sin(2 * math.pi * i / 110)) for i in range(110)]; F = [p for p in F if not (abs(p[0] - cx) < 95 and p[1] > cy)]
    ust = [p for p in F if p[1] < cy]; alt = [p for p in F if p[1] >= cy]
    cit = lambda P: "".join(cizgi(f1(x), f1(y - 24), f1(x), f1(y + 4), "#8a5a36", 5) for x, y in P)
    s += el(cx, cy, 640, 300, "#d3e8b2", "none", 0) + yol(f"M{cx-40} 800L{cx-30} 640Q{cx} 560 {cx} 470", c="#e0cb9f", k=66) + yol("M860 560Q640 520 420 500M860 560Q1080 540 1290 520M880 470Q960 330 1130 320", c="#e0cb9f", k=26)
    L = lambda dy: egri([F[-1]] , False)
    i0 = next(i for i, p in enumerate(F) if p[0] < cx and p[1] > cy); Fs = F[i0:] + F[:i0]
    kork = lambda P: yol("M" + "L".join(f"{f1(x)} {f1(y-18)}" for x, y in P), c="#a9713f", k=5) + yol("M" + "L".join(f"{f1(x)} {f1(y-6)}" for x, y in P), c="#a9713f", k=4)
    s += cit(ust) + kork(ust)
    # evler
    s += ev(620, 300) + ev(700, 340, 62, 42, "#7f9bb8") + ev(480, 350, 66, 44, "#d99a4a") + ev(960, 640, 72, 46, "#7f9bb8") + ev(1060, 672, 64, 42) + ev(640, 660, 70, 46, "#d99a4a") + ev(540, 620, 62, 42) + ev(1010, 440, 62, 42, "#d99a4a") + agac(760, 250, 74) + agac(560, 470, 80) + agac(1180, 660, 78) + agac(720, 700, 70) + agac(1000, 300, 70) + agac(420, 610, 78)
    # belediye + yuvarlak saat kulesi
    s += el(870, 536, 150, 22, "#000", "none", 0, .13) + dik(735, 420, 250, 116, "#eadcf3", k=3.5) + yol("M720 420L750 372H970L1000 420z", "#7d5aa6", k=3.5) + "".join(dik(x, 446, 26, 40, "#a9d5ee", 12, k=2.5) for x in (752, 790, 906, 944)) + dik(822, 262, 76, 274, "#f4ebf9", k=3.5) + yol("M812 262L860 196L908 262z", "#7d5aa6", k=3.5) + cizgi(860, 196, 860, 168, K, 4) + el(860, 312, 31, renk="#fff", k=4) + cizgi(860, 312, 860, 292, K, 4) + cizgi(860, 312, 875, 318, K, 4) + yol("M838 536V500A22 22 0 0 1 882 500V536z", "#6b4a2a")
    # santral
    s += el(385, 506, 140, 18, "#000", "none", 0, .13) + dik(270, 426, 180, 78, "#f0b67f", k=3.5) + dik(450, 450, 60, 54, "#d99a62", k=3.5) + "".join(yol(f"M{x-15} 428L{x-11} {330}H{x+11}L{x+15} 428z", "#c56b45", k=3) + dik(x - 12, 344, 24, 14, "#f6efe6", 0, k=2) + el(x + 14, 306, 20, 13, "#d5dadd", "#9aa6b0", 2) + el(x + 36, 284, 26, 15, "#e1e5e8", "#9aa6b0", 2) for x in (300, 348, 396)) + "".join(dik(x, 448, 26, 30, "#ffe58a", 2, k=2.5) for x in (288, 330, 372, 414)) + yol("M476 456L462 482H476L468 500L494 472H480L488 456z", "#ffd43b", k=2)
    s += "".join(cizgi(x, y, x, y - 86, "#6b4a2a", 6) + cizgi(x - 18, y - 76, x + 18, y - 76, "#6b4a2a", 5) for x, y in [(545, 530), (665, 545)]) + yol("M508 456Q525 470 528 454M528 454Q590 482 648 469M562 454Q620 482 682 469M682 469Q715 482 736 440", c=K, k=2.5)
    # su kulesi + depo
    d, u = grad("#cfeafb", "#4f9fd6", "x"); t = d + el(1330, 566, 160, 20, "#000", "none", 0, .13) + "".join(cizgi(1270 + i * 40, 420, 1255 + i * 50, 560, "#66727d", 8) for i in range(4)) + cizgi(1262, 490, 1398, 490, "#66727d", 5) + yol("M1220 300H1440V400Q1330 452 1220 400z", u, k=4) + yol("M1210 304Q1330 226 1450 304z", "#3d83b8", k=4) + yol("M1330 330Q1356 366 1342 384Q1330 396 1318 384Q1304 366 1330 330z", "#fff", k=2.5) + dik(1318, 430, 24, 130, "#8fa3b1", k=3); s += g(t, 5, 70)
    # sera + güneş
    s += el(1120, 340, 118, 15, "#000", "none", 0, .13) + yol("M1015 330V248Q1120 172 1225 248V330z", "#dff5ee", k=4) + "".join(el(x, 312, 15, 17, "#4c9c3a", "#2c6a2b", 2) + el(x - 5, 306, 4, renk="#e23b30", c="none", k=0) + el(x + 6, 314, 4, renk="#f3a22b", c="none", k=0) for x in range(1036, 1220, 28)) + "".join(cizgi(x, 330, x, y, "#6aa396", 3) for x, y in [(1050, 226), (1085, 212), (1120, 210), (1155, 212), (1190, 226)]) + cizgi(1015, 268, 1225, 268, "#6aa396", 3) + yol("M1040 246Q1080 220 1110 216", c="#fff", k=7) + gunes(1240, 92, 40, 12) + "".join(cizgi(1215 - i * 34, 142 + i * 6, 1185 - i * 32, 184 + i * 2, "#f5a623", 5, "10 9") for i in range(3))
    s += cit(alt)
    s += kork([p for p in alt if p[0] < cx][::-1][::-1]) + kork([p for p in alt if p[0] > cx])
    # nöbetçi kapısı: bir araba girer, biri bariyerde durur
    s += dik(738, 688, 44, 84, "#e6c05a", 3) + yol("M728 690L760 662L792 690z", "#b0503c") + dik(748, 704, 24, 24, "#a9d5ee", 2, k=2.5) + dik(912, 700, 18, 72, "#e6c05a", 3) + cizgi(918, 716, 838, 740, K, 13) + cizgi(918, 716, 838, 740, "#fff", 9) + "".join(cizgi(f1(910 - i * 27), f1(718.5 + i * 8), f1(898 - i * 27), f1(722 + i * 8), "#d63a2f", 9) for i in range(3))
    s += araba(812, 690, "#7fb069", "#e8b04a") + araba(850, 850, "#c0563f", "#6b7280", -1)
    s += isaret("yildiz", 610, 850, 745, 745, 30) + isaret("ucgen", 735, 150, 832, 262, 30) + isaret("daire", 210, 300, 292, 390, 28) + isaret("kare", 1530, 500, 1438, 440, 28) + kalp_isaret(970, 175, 1060, 232, 28)
    return W, H, s
R["P22"] = p22()
def p24():
    W, H = 840, 640; d = egri([(110, 330), (150, 170), (300, 80), (480, 70), (660, 110), (760, 240), (750, 410), (650, 540), (460, 580), (260, 560), (140, 470)])
    def h(M):
        a, u = grad("#fdeee6", "#f6cfc0", "r"); return a + yol(d, u, "#b5563f", 8) + yol(d, "none", "#f3a58f", 3) + kirp(d, nokta(100, 60, 760, 590, 130, "#d98c74", (1.5, 3.5), 4, .5)) + cekirdek(430, 320, 78) + "".join(mito(x, y, 100, a) for x, y, a in M)
    A = [(255, 230, -30), (620, 390, 25), (330, 485, 10)]
    B = [(255, 230, -30), (620, 390, 25), (330, 485, 10), (380, 150, 5), (520, 160, -12), (640, 200, 40), (670, 295, 80), (205, 340, 80), (292, 402, 30), (460, 500, -8), (575, 490, -30), (560, 270, -40)]
    assert len(B) == 12; return paneller([h(A), h(B)], W, H)
R["P24"] = p24()
# P25 katmanlar
def kutu(x, y, w, h, dx, dy, on, ust, yan, c, k=4, op=1):
    return yol(yk([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], 12), on, c, k, op) + yol(f"M{x+6} {y}L{x+dx} {y-dy}H{x+w+dx-6}L{x+w} {y}z", ust, c, k, op) + yol(f"M{x+w} {y+4}L{x+w+dx} {y-dy+4}V{y+h-dy-6}L{x+w} {y+h-6}z", yan, c, k, op)
def p25():
    W, H = 890, 640
    def eksen(a, b): return cizgi(a, 350, b, 350, "#9aa6b0", 4, "4 12")
    # açık önlü kutu: dış kabuk
    def kabuk(x, y, w, h, dx, dy, kal, c1, c2, c3, c, op=1, k=4):
        s = kutu(x, y, w, h, dx, dy, c1, c2, c3, c, k, op); I = [(x + kal, y + kal), (x + w - kal, y + kal), (x + w - kal, y + h - kal), (x + kal, y + h - kal)]
        d = yk(I, 10); return s + yol(d, c3, c, k * .8, op) + kirp(d, yol(f"M{x+kal} {y+kal}l{dx*.7} {dy*.55}V{y+h-kal-dy*.5}H{x+w}V{y+h}H{x}z", "#000", "none", 0, .14) + yol(f"M{x+kal+dx*.7} {y+kal+dy*.55}H{x+w}V{y+h-kal-dy*.5}H{x+kal+dx*.7}z", "#fff", "none", 0, .3) + cizgi(x + kal, y + h - kal, x + kal + dx * .7, y + h - kal - dy * .5, c, 2.5, op=.6))
    a = eksen(30, 860) + golge(150, 575, 130) + golge(440, 575, 120) + golge(730, 575, 130)
    a += kabuk(30, 190, 210, 350, 52, 48, 26, "#6fb35a", "#93cf7c", "#3f8a3c", "#24592a", k=5)
    a += kabuk(340, 205, 188, 320, 46, 42, 7, "#f9e3b4", "#fdf1d2", "#f3d694", "#c48a2c", .8, 3)
    a += kutu(625, 215, 182, 310, 42, 38, "#e4f3dc", "#f1faec", "#cbe6c0", "#7da871", 3.5) + koful(712, 385, 60, 100) + cekirdek(664, 258, 30) + "".join(kloro(x, y, 50, d) for x, y, d in [(735, 244, 5), (785, 262, 80), (786, 350, 90), (642, 330, 85), (643, 420, 80), (787, 440, 85), (665, 495, 20), (725, 502, 0), (780, 493, -30)])
    a += isaret("yildiz", 135, 90, 145, 172, 30) + isaret("ucgen", 440, 90, 450, 182, 30)
    # 2. hücre: ince zar yumurtamsı, önü açık; jöle kütle
    b = eksen(90, 800) + golge(260, 575, 170) + golge(640, 575, 170)
    b += yol(egri([(100, 350), (140, 220), (260, 160), (390, 210), (430, 350), (395, 490), (265, 545), (135, 490)]), "#f9e3b4", "#c48a2c", 4, .85) + yol(egri([(122, 354), (158, 242), (266, 188), (376, 230), (412, 354), (380, 474), (268, 524), (154, 474)]), "#f3d694", "#c48a2c", 3, .9) + yol(egri([(172, 366), (200, 272), (290, 224), (380, 262), (408, 360), (378, 468), (284, 516), (200, 468)]), "#fdeecb", "none", 0, .9) + yol("M130 300Q150 220 230 188", c="#fff", k=9, op=.9)
    d, u = grad("#fdf0ea", "#f3cdbd", "r"); p = egri([(485, 350), (515, 225), (635, 165), (760, 215), (800, 345), (765, 480), (645, 540), (520, 485)])
    b += d + yol(p, u, "#c98a74", 3.5) + kirp(p, nokta(480, 160, 800, 540, 60, "#d98c74", (1.5, 3), 3, .5)) + cekirdek(640, 345, 62) + koful(560, 265, 24) + koful(735, 275, 21) + koful(725, 440, 26) + koful(565, 435, 20) + koful(640, 488, 18)
    b += isaret("ucgen", 265, 90, 272, 168, 30)
    return paneller([a, b], W, H, zemin="#fafcfd")
R["P25"] = p25()
def p27():
    W, H = 840, 560
    def h(acik):
        s = duvar(W, H, "#e8eef4") + dik(0, 500, W, 60, "#c9a27a", c="none", k=0) + cizgi(0, 500, W, 500, K, 3) + mikroskop(652, 530, .7, acik)
        ic = doku(0, 30, 530, 530, 190, 74, "#7a5a96", "#eadcf4", 7, ic_cek(13, "#7a3fa6"), 6) if acik else ""
        return s + alan(238, 258, 218, ic, "#fff" if acik else "#0a0c10")
    return paneller([h(False), h(True)], W, H)
R["P27"] = p27()

def p29():
    W, H = 1840, 620; s = duvar(W, H, "#ffffff"); X = [250, 700, 1140, 1580]; Y = 250
    s += "".join(golge(x, 470, 150, .1) for x in X)
    s += mito(X[0], Y, 370, -14) + kloro(X[1], Y, 390, 10)
    s += cekirdek(X[2], Y, 165) + "".join(el(f1(X[2] + 165 * a), f1(Y + 157 * b), 6, renk="#4b2a6b", c="#e6d4f3", k=2) for a, b in [(-.5, .2), (-.2, .55), (.1, -.62), (-.65, -.15), (-.1, -.3), (.55, -.42), (.68, .1), (-.42, .66), (.25, .78), (.4, -.1), (-.3, -.68)])
    s += koful(X[3], Y, 190, 165) + el(X[3], Y, 172, 148, "none", "#ffffff", 4, .6) + yol(f"M{X[3]-130} {Y+30}q40-20 80 0t80 0t80 0", c="#ffffff", k=5, op=.75) + yol(f"M{X[3]-90} {Y+75}q34-16 68 0t68 0", c="#ffffff", k=5, op=.6)
    return W, H, s + "".join(isaret(t, x, 545, b=34) for t, x in zip(("yildiz", "ucgen", "daire", "kare"), X))
R["P29"] = p29()
def p30():
    W, H = 1500, 860; m = 750; T, B = 90, 770
    d1, u1 = grad("#f4faea", "#e3f2d3"); s = duvar(W, H, "#fbfcfd") + d1
    s += yol(f"M{m} {T}H250Q212 {T} 212 {T+38}V{B-38}Q212 {B} 250 {B}H{m}", "#6fb35a", "#24592a", 5) + yol(f"M{m} {T+42}H270Q254 {T+42} 254 {T+58}V{B-58}Q254 {B-42} 270 {B-42}H{m}z", "#f3f1dc", "none", 0)
    sag = f"M{m} {T+42}C900 {T+20} 1090 {T+30} 1190 {T+130}C1290 {T+240} 1290 {T+430} 1200 {T+540}C1110 {B-60} 900 {B-16} {m} {B-42}"
    s += yol(sag + "z", "#f3f1dc", "none", 0) + kirp(sag + "z", nokta(m, 100, 1290, 760, 120, "#c9b98a", (2, 4), 5, .6)) + kirp(f"M254 {T+42}H{m}V{B-42}H254z", nokta(254, 130, m, 730, 110, "#c9b98a", (2, 4), 8, .6))
    s += yol(f"M{m} {T+42}H270Q254 {T+42} 254 {T+58}V{B-58}Q254 {B-42} 270 {B-42}H{m}", c="#c9762b", k=6) + yol(sag, c="#c9762b", k=6)
    d, u = grad("#d3edfb", "#6fb7e4", "r"); y0, y1 = 235, 610
    s += d + yol(f"M{m} {y0}C640 {y0-14} 470 {y0-30} 390 {y0+50}C330 {y0+120} 330 {y1-100} 400 {y1-20}C470 {y1+40} 640 {y1+20} {m} {y1+10}", u, "#3c82b3", 4, .92) + el(460, 300, 50, 14, "#fff", "none", 0, .75)
    s += "".join(kloro(x, y, 100, a) for x, y, a in [(340, 180, -8), (480, 172, 4), (620, 178, -4), (300, 330, 86), (298, 520, 95), (355, 668, 18), (500, 682, -5), (640, 676, 6)])
    s += "".join(koful(x, y, r) for x, y, r in [(900, 210, 30), (1080, 230, 36), (1190, 380, 28), (1140, 560, 34), (930, 660, 30), (1010, 440, 26)]) + mito(1010, 330, 105, 25) + mito(1050, 660, 105, -20)
    s += cekirdek(m, 425, 108) + cizgi(m, 24, m, H - 24, "#1f2933", 5, "18 14")
    s += isaret("yildiz", 90, 250, 230, 330, 32) + isaret("daire", 90, 640, 328, 668, 30) + isaret("ucgen", 935, 520, 828, 462, 32) + isaret("kare", 1390, 470, 1090, 490, 30)
    return W, H, s
R["P30"] = p30()
def p31():
    W, H, r = 1830, 620, 285; s = duvar(W, H, "#ffffff"); X = [305, 915, 1525]; y = 310; q = random.Random(11); C = []
    for a, b, i in [(-190, -170, 1), (-40, -205, 2), (120, -190, 3), (-235, -30, 4), (-85, -65, 5), (75, -55, 6), (215, -60, 7), (-165, 105, 8), (-5, 90, 9), (150, 85, 10), (-90, 220, 11), (75, 215, 12), (245, 195, 14)]:
        C.append(yanak(X[0] + a, y + b, 76, 68, i + 20, "#eec2c4", "#a8545f", "#6d3f8f", 8, "#c07880"))
    s += alan(X[0], y, r, "".join(C), "#fdf3f0")
    s += alan(X[1], y, r, doku(X[1] - 300, 0, X[1] + 300, 620, 160, 92, "#5f8c3e", "#e3f2cb", 10, ic_kloro(29, 12), 14), "#e3f2cb")
    s += alan(X[2], y, r, doku(X[2] - 300, 0, X[2] + 300, 620, 250, 92, "#8a7f6b", "#fbf9f2", 10, ic_cek(15), 21), "#fbf9f2")
    return W, H, s
R["P31"] = p31()
def p32():
    W, H = 1600, 860; s = duvar(W, H, "#e9ddcb") + "".join(yol(f"M0 {y}Q500 {y+10} 900 {y-6}T1600 {y+4}", c="#d3c1a5", k=3, op=.7) for y in range(50, 860, 90))
    s += el(770, 450, 640, 368, "#000", "none", 0, .1) + el(760, 430, 640, 368, "#e4f1f6", "#7f9fb0", 5, .9) + el(760, 430, 596, 332, "none", "#a9c4d1", 3) + yol("M200 330Q290 180 480 132", c="#fff", k=14, op=.85) + yol("M1210 640Q1130 700 1010 730", c="#fff", k=9, op=.8)
    d, u = grad("#ffffff", "#e6eee4", "r"); d2, u2 = grad("#ffd95c", "#f39a14", "r")
    s += d + yol(egri([(300, 420), (360, 280), (520, 250), (640, 190), (830, 215), (930, 300), (950, 430), (900, 560), (760, 610), (600, 660), (430, 610), (330, 540)]), u, "#a9bdb4", 3.5, .85) + yol(egri([(400, 430), (450, 320), (600, 290), (760, 300), (850, 420), (780, 530), (620, 570), (460, 530)]), "#fff", "#d3dfd6", 2, .5) + yol("M370 480Q380 560 460 590M860 300Q905 340 905 420", c="#fff", k=9, op=.95)
    s += d2 + el(628, 440, 134, 122, "#c9760c", "none", 0, .25) + el(622, 430, 130, 118, u2, "#c9760c", 4) + el(575, 380, 34, 17, "#fff", "none", 0, .75)
    # kabuk: yarım, içi beyaz
    d, u = grad("#f3d3b3", "#cf9566", "r"); s += d + g(el(12, 118, 140, 20, "#000", "none", 0, .12) + yol("M-140 0C-146 90-70 140 0 140C70 140 146 90 140 0L112 24L84-8L52 26L18-6L-16 22L-48-8L-82 24L-110-6z", u, "#7a4f2a", 4) + yol("M-140 0L-110-6L-82 24L-48-8L-16 22L18-6L52 26L84-8L112 24L140 0C120-40-120-40-140 0z", "#fdf6ec", "#7a4f2a", 3) + yol("M-104 60Q-80 102-40 118", c="#fff", k=9, op=.55) + nokta(-90, 40, 100, 110, 26, "#9d6236", (1.5, 3), 3, .5), 1130, 250, 1, 16)
    # soyulmuş ince zar
    s += yol(egri([(1000, 560), (1050, 500), (1130, 520), (1200, 480), (1262, 530), (1230, 600), (1170, 640), (1090, 625), (1030, 640)]), "#fffaf2", "#a99a86", 3, .88) + yol("M1040 560Q1100 540 1140 566T1230 540M1070 610Q1120 590 1180 612M1200 480Q1180 516 1262 530", c="#cbbda8", k=3)
    s += isaret("yildiz", 330, 120, 560, 420, 32) + isaret("ucgen", 270, 740, 440, 560, 32) + isaret("daire", 1440, 700, 1190, 590, 30) + isaret("kare", 1450, 170, 1190, 330, 30)
    return W, H, s
R["P32"] = p32()
def cubuk(x, y, don=0, b=46, renk="#c9608c"):
    return g("".join(dik(-b / 2, i * 7 - 10, b, 6, renk, 3, "#7a2850", 1.6) for i in range(3)), x, y, 1, don)
def p39():
    W, H = 1840, 860; s = duvar(W, H, "#f5f8fa") + golge(450, 780, 400, .16) + golge(1380, 780, 370, .16)
    # bitki: üstü açık kutu (kesit)
    A = [(150, 130), (770, 130), (850, 610), (70, 610)]
    s += yol(yk([(70, 590), (850, 590), (820, 770), (100, 770)], 26), "#4f9a45", "#24592a", 5) + yol("M105 660H815M112 712H808", c="#24592a", k=3, op=.3) + yol(yk(A, 40), "#7cc466", "#24592a", 5)
    B = [(190, 172), (730, 172), (798, 566), (122, 566)]; dB = yk(B, 34); s += yol(dB, "#3f8a3c", "#24592a", 4)
    C = [(196, 196), (724, 196), (788, 556), (132, 556)]; s += yol(yk(C, 32), "#eef7df", "#e0a93c", 6) + kirp(yk(C, 32), nokta(130, 190, 790, 560, 110, "#b9cf95", (2, 4), 3, .7) + el(480, 420, 230, 130, "#000", "none", 0, .08))
    s += koful(470, 380, 215, 128) + yol("M300 330Q340 280 420 268", c="#fff", k=12, op=.8) + el(268, 268, 62, 14, "#000", "none", 0, 0) + cekirdek(268, 262, 56)
    s += "".join(kloro(x, y, 78, a) for x, y, a in [(385, 226, 4), (490, 222, -4), (595, 228, 6), (198, 372, 100), (182, 470, 98), (290, 522, 10), (400, 530, 0), (620, 528, -8), (722, 340, 80), (735, 500, -50)]) + mito(676, 262, 88, 30) + mito(510, 530, 88, -4) + mito(738, 420, 80, 84)
    # hayvan: yarım küre çanak
    d, u = grad("#f9cdb9", "#d98f78", "r"); d2, u2 = grad("#fff3ea", "#f8d9c8", "r")
    s += d + yol("M1040 380C1030 620 1190 770 1390 770C1590 770 1740 620 1720 370z", u, "#a34f3a", 5) + yol("M1090 560Q1150 680 1270 726", c="#fff", k=11, op=.5) + d2 + yol(egri([(1040, 380), (1080, 240), (1220, 160), (1400, 140), (1580, 165), (1700, 260), (1722, 385), (1660, 510), (1500, 580), (1320, 585), (1130, 520)]), u2, "#a34f3a", 6) + kirp(egri([(1060, 380), (1100, 250), (1230, 180), (1400, 160), (1570, 185), (1680, 270), (1700, 385), (1640, 495), (1500, 560), (1320, 565), (1145, 505)]), nokta(1050, 150, 1710, 570, 130, "#e0a48c", (2, 4), 6, .6))
    s += cekirdek(1380, 360, 88) + "".join(koful(x, y, r) for x, y, r in [(1190, 300, 26), (1290, 220, 22), (1560, 240, 27), (1640, 380, 23), (1480, 510, 25), (1170, 440, 20)])
    s += mito(1240, 380, 96, 60) + mito(1430, 215, 92, -8) + mito(1590, 460, 98, -35) + mito(1320, 515, 96, 8) + cubuk(1530, 338, 20) + cubuk(1562, 366, 110)
    s += isaret("yildiz", 930, 90, 560, 330, 32) + isaret("daire", 940, 690, 530, 536, 30) + isaret("ucgen", 1080, 90, 1192, 290, 32) + isaret("kare", 1760, 640, 1604, 472, 30)
    return W, H, s
R["P39"] = p39()
def p40():
    W, H = 1500, 850; d, u = grad("#2a1f55", "#0a0d24", "r"); s = d + dik(0, 0, W, H, u, c="none", k=0) + yildizlar(W, H, 150, 6)
    i = _id(); s += f'<radialGradient id="{i}"><stop offset=".55" stop-color="#b58bff" stop-opacity=".5"/><stop offset="1" stop-color="#b58bff" stop-opacity="0"/></radialGradient>' + el(750, 425, 620, 425, f"url(#{i})", "none", 0)
    X = lambda a, b: [(750 + a * math.cos(t * math.pi / 3), 425 + b * math.sin(t * math.pi / 3)) for t in range(6)]
    d, u = grad("#a676ee", "#6a35bd"); s += d + yol(yk(X(490, 430), 34), u, "#e0ccff", 5) + yol(yk(X(468, 408), 30), "none", "#c9a6ff", 4, .7)
    s += "".join(cizgi(f1(750 + 482 * math.cos(a) * k1), f1(425 + 422 * math.sin(a) * k1), f1(750 + 482 * math.cos(a) * k2), f1(425 + 422 * math.sin(a) * k2), "#4d2391", 5, op=.0) for a, k1, k2 in [])
    d, u = grad("#ffd9ea", "#f29cc4", "r"); p = yk(X(420, 366), 30); s += d + yol(p, u, "#ffe08a", 7) + kirp(p, nokta(320, 60, 1180, 790, 150, "#d873a4", (2, 5), 4, .45) + yol("M470 200Q540 110 680 96", c="#fff", k=14, op=.5))
    s += cekirdek(620, 380, 84) + cekirdek(905, 480, 84)
    s += "".join(mito(x, y, 112, a) for x, y, a in [(610, 190, -20), (900, 200, 15), (1055, 360, 70), (450, 500, 60), (660, 660, 10), (860, 690, -15)])
    s += "".join(koful(x, y, r) for x, y, r in [(755, 160, 26), (760, 300, 24), (470, 340, 27), (760, 560, 28), (560, 570, 22), (985, 590, 26), (980, 280, 21)])
    return W, H, s
R["P40"] = p40()
def fasulye(x, y, b=1, don=0):
    d, u = grad("#8fce62", "#4b9139"); return d + g(yol("M-92-8C-60-34-30-14 0-22C34-32 64-14 92-14C98-10 96-4 90-2C64 14 34 6 2 12C-32 20-64 16-92-2z", u, "#2c6a2b", 3) + "".join(el(k, -4 + (k % 7) / 3, 13, 9, "#a6de7a", "#3f7f35", 1.6, .8) for k in (-60, -28, 4, 36, 64)) + yol("M92-14q10-2 12-12", c="#2c6a2b", k=4), x, y, b, don)
def fistik(x, y, b=1, don=0):
    d, u = grad("#f2ac5a", "#d27a26"); return d + g(yol("M-44 0C-46-24-18-28-4-16C8-28 46-28 46 0C46 26 10 28-4 16C-18 26-44 24-44 0z", u, "#8a4a14", 3) + yol("M-34-8Q-20-18-6-8M-34 6Q-20 14-6 7M8-8Q22-18 36-8M8 7Q22 16 36 6M-22-16V16M24-18V18", c="#a85c1c", k=2.2, op=.75), x, y, b, don)
def p41():
    W, H = 1860, 650; s = duvar(W, 800, "#f3efe2") + "".join(dik(x, 0, 6, 500, "#e6dfcb", c="none", k=0) for x in range(80, 1860, 160))
    # mantar pano: üç oklu dönüşüm simgesi
    s += dik(590, 148, 300, 128, "#d9b98a", 6, "#8a6242", 7) + g("".join(g(ok(-34, 20, 26, 20, "#3f8f45", 15, uc=34), 0, 0, 1, a) for a in (0, 120, 240)), 740, 212, .9)
    s += dik(60, 600, 1740, 34, "#c89a6a", 5, k=4) + dik(90, 634, 1680, 110, "#b18355", 0, k=3) + "".join(dik(x, 646, 520, 88, "#c79a6b", 6, k=2.5) for x in (110, 670, 1230)) + "".join(el(x, 690, 9, renk="#6b4a2a", k=2) for x in (370, 930, 1490)); y = 600
    # karton kutu
    s += golge(195, y, 110) + dik(100, y - 210, 190, 210, "#d3a26a", 3, k=4) + yol(f"M100 {y-210}L132 {y-246}H322L290 {y-210}z", "#e6bd8a", k=4) + yol(f"M290 {y-210}L322 {y-246}V{y-34}L290 {y}z", "#b98552", k=4) + dik(176, y - 210, 38, 210, "#e9cfa4", c="none", k=0, op=.7) + cizgi(196, y - 246 + 18, 212, y - 246 + 2, "#b98552", 3)
    # saydam poşet
    s += golge(450, y, 80) + yol(f"M378 {y-4}C366 {y-80} 388 {y-150} 384 {y-226}L410 {y-206}L452 {y-222}L492 {y-206}L518 {y-226}C514 {y-150} 536 {y-80} 524 {y-4}Q450 {y+4} 378 {y-4}z", "#e3f3fa", "#6f93a6", 3.5, .8) + yol(f"M410 {y-206}Q404 {y-262} 424 {y-268}Q440 {y-262} 436 {y-214}M468 {y-214}Q464 {y-262} 482 {y-268}Q500 {y-262} 492 {y-206}", c="#6f93a6", k=5) + yol(f"M404 {y-170}Q420 {y-90} 398 {y-30}M452 {y-190}Q440 {y-110} 462 {y-20}M500 {y-170}Q488 {y-100} 506 {y-40}", c="#fff", k=7, op=.95) + yol(f"M426 {y-150}Q432 {y-90} 424 {y-40}M482 {y-160}Q474 {y-90} 486 {y-30}", c="#a9c4d1", k=2.5)
    # jöle kavanozu
    s += kavanoz(650, y, 150, 190, .92, "#cdeee8", "#e9edf0", kabarcik(595, y - 120, 705, y - 22, 13, 3, (4, 9), "#8fcabf"))
    # mor pinpon topu
    d, u = grad("#d7b8ec", "#7d49ad", "r"); s += d + golge(800, y, 46) + el(800, y - 46, 46, renk=u, c="#4b2a6b") + yol(f"M757 {y-60}Q800 {y-36} 843 {y-60}", c="#4b2a6b", k=2, op=.5)
    # balon
    s += golge(975, y, 80) + balon(975, y - 128, 94, 112)
    # mavi boncuklar
    q = random.Random(8); P = [(x, 0) for x in range(0, 150, 21)] + [(x + 10, -15) for x in range(8, 130, 21)] + [(x, -30) for x in range(38, 118, 21)] + [(68, -44), (86, -44)]
    s += golge(1165, y, 88) + "".join(kure(1093 + a, y - 11 + b, 11, "#5aa9e6", "#2a72b8") + el(1095 + a, y - 11 + b, 3, renk="#1b4a78", c="none", k=0) for a, b in P)
    # yeşil fasulyeler
    s += golge(1380, y, 110) + g(fasulye(1360, y - 12, .95, 2) + fasulye(1460, y - 14, .9, -4) + fasulye(1410, y - 34, .95, 8) + fasulye(1395, y - 58, .85, -10), 125, 60, .9)
    # beş fıstık
    s += golge(1686, y, 120) + g("".join(fistik(x, yy, 1, a) for x, yy, a in [(1595, y - 24, 0), (1690, y - 24, 6), (1785, y - 24, -4), (1642, y - 66, -14), (1738, y - 66, 12)]), 78, 36, .94)
    return W, H, g(s, 0, -128)
R["P41"] = p41()
def p43():
    W, H = 760, 850; Z = 780
    def oda(): return duvar(W, H, "#eaf1ea") + dik(0, Z - 40, W, 110, "#d6b48a", c="none", k=0) + cizgi(0, Z - 40, W, Z - 40, K, 3) + "".join(cizgi(x, Z - 40, x * 1.4 - 150, H, "#b98a57", 2.5, op=.6) for x in range(-40, 900, 120)) 
    b = 61; k = oda() + dik(60, 90, 0, 0) + dik(56, 110, 190, 130, "#3f6b57", 4, "#8a6242", 8) + golge(400, Z, 130, .25)
    for i in range(12):
        y = Z - (i + 1) * b; k += dik(400 - 74, y, 148, b, "#c99a62", 3, k=3.5) + dik(400 - 64, y + 7, 128, b - 15, "#8a5f34", 4, k=2) + balon(400, y + b / 2 - 1, 58, 22, dugum=False) + dik(400 - 74, y + b - 8, 148, 8, "#dcb27a", 2, k=2)
    y = oda() + dik(56, 110, 190, 130, "#3f6b57", 4, "#8a6242", 8) + golge(380, Z + 30, 330, .22)
    Q = [(105, 750, 66, 32, 0), (245, 748, 70, 34, 0), (385, 750, 72, 32, 0), (525, 748, 70, 34, 0), (660, 752, 62, 30, 0), (170, 694, 64, 34, 6), (315, 690, 68, 35, -4), (455, 692, 66, 33, 4), (590, 696, 62, 33, -6), (160, 800, 66, 30, 0), (330, 806, 70, 30, 0), (505, 804, 68, 30, 0)]
    for a in (5, 6, 7, 8, 0, 1, 2, 3, 4, 9, 10, 11): y += balon(*Q[a][:4], don=Q[a][4], dugum=False) + (yol(f"M{Q[a][0]+Q[a][2]-3} {Q[a][1]}l15-7v14z", "#4a9be0", "#1f67ab", 2.5))
    return paneller([k, y], W, H)
R["P43"] = p43()
bas(__file__, R)
