import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/5_sinif/FB.5.3.1_Hucre/svg")
from ortak_hucre import *
R = {}
AH = ("#f0cf9d", "#c08d50")
def p05():
    W, H = 580, 640
    # 1 kapı: menteşesi solda, bize doğru geniş açılmış
    a = duvar(W, H, "#dfe9ee") + dik(0, 500, W, 140, "#cfae84", c="none", k=0) + cizgi(0, 500, W, 500, K, 3) + "".join(cizgi(x, 500, x * 1.5 - 145, 640, "#a98558", 2.5, op=.6) for x in range(-60, 700, 90))
    a += dik(196, 66, 300, 434, "#a9774a", 3, k=4) + dik(218, 88, 256, 412, "#8fb7c9", 0, k=3) + cokgen([(218, 500), (474, 500), (474, 470), (218, 470)], "#b7936a", K, 2) + dik(300, 170, 110, 130, "#d6ecf5", 3, "#5f7f92", 3)
    a += yol("M474 500A262 74 0 0 1 218 574Q130 572 66 600", "none", "#c62828", 0) + yol("M474 502C470 560 330 600 70 604", c="#c62828", k=6, ek='stroke-dasharray="16 13"')
    d, u = grad(*AH, "x"); a += d + cokgen([(218, 88), (74, 40), (74, 604), (218, 500)], u, K, 5) + "".join(cokgen(p, "#d9ae74", "#8a5a30", 3.5) for p in ([(194, 122), (98, 96), (98, 290), (194, 280)], [(194, 318), (98, 336), (98, 540), (194, 460)])) + yol("M122 130Q132 200 120 270M160 140Q168 200 158 266M122 360Q132 430 120 510M162 348Q170 400 160 456", c="#b98a57", k=2.5)
    a += "".join(dik(208, y, 20, 46, "#b9c2c9", 4, k=3) + "".join(el(218, y + z, 3, renk=K, c="none", k=0) for z in (10, 23, 36)) for y in (124, 276, 420)) + el(92, 314, 11, 13, "#f0c94a", K, 3)
    # 2 taş duvar
    q = random.Random(5); b = duvar(W, H, "#dcead0") + dik(0, 540, W, 100, "#9cbd7c", c="none", k=0) + dik(150, 60, 440, 510, "#8f8a80", c=K, k=4); V = {}
    YY = [60, 150, 236, 330, 412, 492, 570]; s = ""
    for i in range(6):
        X = [150] + sorted(150 + 440 * (j + q.uniform(-.2, .2) + (.5 if i % 2 else 0)) / 4 for j in range(1, 4)) + [590]
        for x0, x1 in zip(X, X[1:]):
            y0, y1 = YY[i], YY[i + 1]; P = [(x0, y0), ((x0 + x1) / 2, y0 + (10 if i else 0) * (1 if i % 2 else -1)), (x1, y0), (x1 + (0 if x1 in (590,) else 10), (y0 + y1) / 2), (x1, y1), ((x0 + x1) / 2, y1 + (10 if i < 5 else 0) * (-1 if i % 2 else 1)), (x0, y1), (x0 + (0 if x0 == 150 else 10), (y0 + y1) / 2)]
            s += yol(yk(P, 9), q.choice(["#cfc8ba", "#bdb6a8", "#d8d2c6", "#b3ada2", "#c7bba5"]), "#4f4a42", 4) + yol(f"M{f1(x0+18)} {y0+20}Q{f1((x0+x1)/2)} {y0+13} {f1(x1-24)} {y0+20}", c="#fff", k=4, op=.5) + nokta(x0 + 16, y0 + 30, x1 - 12, y1 - 14, 7, "#6f695e", (1.5, 3), q.randint(0, 99), .7)
    b += s + ok(18, 320, 142, 320, "#c62828", 16)
    # 3 tahta disk + kauçuk yastık, hafif eğik
    c = masa(W, H, 550, "#b9c4cc", "#f5efe2") + golge(300, 602, 150, .2); d, u = grad("#f0cf9d", "#b98548", "x", "#e0b67c"); d2, u2 = grad("#6b7680", "#2e3840", "x", "#4d5963"); c += d + d2; px, py, an = 290, 592, 0
    for i in range(6):
        for (h, w, uu, e) in ((50, 236, u, "#f3d9b0"), (32, 224, u2, "#7d8993")):
            if i == 5 and h == 32: continue
            g_ = yol(f"M{-w/2} 0V{-h}H{w/2}V0A{w/2} 20 0 0 1 {-w/2} 0z", uu, k=4) + el(0, -h, w / 2, 20, e, K, 4) + (yol(f"M{-w*.3} {-h*.1}q{w*.25} 16 {w*.6} 0", c="#9a6a34", k=2, op=.7) if h == 50 else yol(f"M{-w*.36} {-h*.35}q{w*.3} 18 {w*.72} 0", c="#fff", k=3, op=.25))
            c += g(g_, f1(px), f1(py), 1, f1(an)); r = math.radians(an); px += h * math.sin(r); py -= h * math.cos(r)
            if h == 32: an += 2.6
    c += ok(60, 190, 190, 190, "#c62828", 16)
    return paneller([a, b, c], W, H)
R["P05"] = p05()
KEM = ("#fffdf3", "#e2d3a8"); KK = "#7d6a42"
def kemik_kol(b=1):
    """Pazı kemiği: başı (0,0) merkezli top, aşağı uzanır; boy ~215."""
    d, u = grad(*KEM, "x"); return d + yol("M-26-16C-22-34 22-36 28-8C32 10 24 24 18 40C12 70 12 120 14 160C16 184 30 190 30 206C30 224 8 226 0 216C-8 226-30 224-30 206C-30 190-16 184-14 160C-12 120-12 70-20 44C-34 30-34 6-26-16z", u, KK, 4.5) + yol("M-6 60Q-4 110-6 160", c="#fff", k=6, op=.8) + yol("M-22 26Q0 40 20 28", c=KK, k=2.5, op=.6)
def omur(x, y, don=0, op=1):
    d, u = grad(*KEM); s = yol("M88-30C140-52 196-34 236 4C246 22 232 36 214 30C176 14 140 20 92 26z", u, KK, 5) + yol("M96-34C104-74 132-78 138-58C140-44 128-36 118-24M96 24C104 56 134 62 138 44C140 32 128 26 118 18", u, KK, 5)
    s += yol("M-110-58Q0-74 100-58Q88 0 100 58Q0 74-110 58Q-96 0-110-58z", u, KK, 5) + yol("M-92-44Q0-56 82-44M-92 46Q0 58 82 46", c=KK, k=2.5, op=.55) + nokta(-86, -34, 76, 38, 26, "#c9b884", (2, 4), 5, .7); return d + g(s, x, y, 1, don, op)
def p11():
    W, H = 580, 640
    d, u = grad("#fbf4dc", "#dcc995", "r"); ust = "M-20 660V330C-10 150 140 50 300 50C460 50 600 150 610 330V660z"; a = duvar(W, H, "#eef2f5") + d + yol(ust, u, KK, 6) + kirp(ust, nokta(0, 60, W, H, 120, "#c4ae74", (1.5, 4), 4, .5) + yol("M70 330Q90 190 210 122", c="#fff", k=16, op=.6))
    q = random.Random(12); P = [(300, 50)]; y = 50; i = 0
    while y < 640:
        y += q.uniform(11, 19); w = q.uniform(20, 38) * (1 if i % 2 else -1); P.append((300 + 14 * math.sin(y / 90) + w, y)); P.append((300 + 14 * math.sin(y / 90) + w * .55, y + 9)); y += 9; i += 1
    z = "M" + "L".join(f"{f1(p)} {f1(r)}" for p, r in P); a += kirp(ust, yol(z, c="#b89c5c", k=11, op=.55) + yol(z, c="#5a4722", k=4.5))
    b = duvar(W, H, "#eaf3ee"); cx, cy = 300, 330; d, u = grad(*KEM, "r")
    b += el(cx, cy, 226, renk="none", c="#9fb9ab", k=4, ek='stroke-dasharray="4 13"')
    b += d + yol("M262 300C200 250 120 236 46 262C30 268 32 284 48 284C120 280 180 300 236 340z", u, KK, 5) + yol("M282 294C258 276 226 280 206 300C172 330 130 340 96 336C84 336 82 350 92 356C120 420 160 500 214 566C226 580 240 572 240 556C242 480 250 410 280 372C294 352 298 312 282 294z", u, KK, 5) + yol("M108 350C150 352 200 340 236 318M214 540C214 470 222 410 244 372", c=KK, k=3, op=.5) + yol("M296 280C270 300 268 356 294 380", "#cfe3ee", "#5f8396", 6)
    b += "".join(g(kemik_kol(), cx + 14, cy, 1.02, t, .45) for t in (72, 144, 216, 288))
    b += g(kemik_kol(), cx + 14, cy, 1.02, 0)
    c = duvar(W, H, "#f3eef6"); d, u = grad("#bfdcec", "#7fb0cc"); c += golge(280, 590, 190, .12) + g(omur(0, 0), 230, 480, 1.18)
    c += g(omur(0, 0), 255, 210, 1.18, 11, .6) + d + yol("M106 402C96 380 96 316 106 294Q230 276 344 294C354 316 354 380 344 402Q230 420 106 402z", u, "#4b7f9c", 5) + yol("M124 322Q230 306 326 322", c="#fff", k=8, op=.7) + g(omur(0, 0), 230, 216, 1.18)
    return paneller([a, b, c], W, H)
R["P11"] = p11()
def p15():
    W, H, r = 1830, 620, 285; X = [305, 915, 1525]; y = 310; s = duvar(W, H, "#ffffff"); q = random.Random(3)
    a = ""; yy = -330; i = 0
    while yy < 330:
        h = q.uniform(58, 72); d, u = grad("#f8c4c6", "#ea9298"); a += d + dik(-340, f1(yy), 680, f1(h - 6), u, 6, "#a8454f", 3) + "".join(dik(-340 + j * 17 + (i % 3) * 5, f1(yy + 2), 7, f1(h - 10), "#c4596a", c="none", k=0, op=.75) for j in range(41)) + "".join(el(f1(nx), f1(yy + (9 if q.random() < .5 else h - 15)), 21, 6.5, "#6a3f92", "#3f2563", 2) for nx in (q.uniform(-260, -130), q.uniform(-60, 60), q.uniform(130, 260))); yy += h; i += 1
    s += alan(X[0], y, r, g(a, X[0], y, 1, -14), "#fdf0ee")
    b = ""; L, w = 268, 64; d, u = grad("#f9cdd0", "#ee9ea6")
    for i in range(-7, 8):
        for j in range(-2, 3):
            cx, cy = (j + (.5 if i % 2 else 0)) * L, i * w * .56; b += g(yol(f"M{-L*.52} 0C{-L*.3} {-6} {-L*.2} {-w*.5} 0 {-w*.5}C{L*.2} {-w*.5} {L*.3} {-6} {L*.52} 0C{L*.3} 6 {L*.2} {w*.5} 0 {w*.5}C{-L*.2} {w*.5} {-L*.3} 6 {-L*.52} 0z", u, "#a8454f", 3) + el(0, 0, 27, 9, "#6a3f92", "#3f2563", 2) + el(7, 0, 4, 3, "#3f2563", "none", 0), f1(cx + q.uniform(-8, 8)), f1(cy))
    s += alan(X[1], y, r, d + g(b, X[1], y, 1, -12), "#fdf0ee")
    L, t, p = 150, 62, 66; c = "".join(kalp_hucre(-470 + i * L, -420 + j * 2 * p + (i % 2) * p, L, t, p) for i in range(7) for j in range(7))
    s += alan(X[2], y, r, g(c, X[2], y, 1, -12), "#fdf0ee")
    return W, H, s
R["P15"] = p15()
def makara(b=1):
    """Tabanı (0,0), boy 96."""
    d, u = grad("#f3d6a6", "#b9874c", "x", "#e2b983"); s = d + yol("M-76-16V-3A76 13 0 0 0 76-3V-16z", u, k=4) + el(0, -16, 76, 13, "#ecca97", K, 3.5) + yol("M-46-84C-34-66-34-34-46-16A46 9 0 0 0 46-16C34-34 34-66 46-84z", u, k=3.5) + yol("M-76-94V-80A76 13 0 0 0 76-80V-94z", u, k=4) + el(0, -94, 76, 13, "#f3dcb4", K, 4) + el(0, -94, 13, 4, "#5d3b1c", "none", 0) + yol("M-22-62Q-18-46-22-28M10-62Q14-46 10-26", c="#a87846", k=2.5); return s
def p23():
    W, H = 1500, 860; zem = masa(W, H, 720, "#c08a57", "#e9f1ee"); s = golge(690, 804, 260, .25)
    d, u = grad("#e6c08a", "#a87846"); s += d + dik(440, 762, 480, 44, u, 8, k=4) + yol("M470 786q100-14 200 0t220 0", c="#8a5a30", k=2.5, op=.6); q = random.Random(2)
    px, py, an = 660, 762, 0; D = []
    B = 1.0
    for i in range(6):
        D.append((px, py, an, "m")); r = math.radians(an); px += 94 * math.sin(r); py -= 94 * math.cos(r)
        if i < 5: h = 30; D.append((px, py, an, "s")); an += 3.6; r = math.radians(an); px += h * math.sin(r); py -= h * math.cos(r)
    for a, b, an_, t in D:
        if t == "m": s += g(makara(), f1(a), f1(b), 1, f1(an_))
        else:   # sünger: sağda ezik, sola kalın
            d, u = grad("#ffe36b", "#efb92e"); o = "M-88 4C-100-10-100-30-90-40L70-26C84-22 92-12 86 0C80 12 30 14 0 14C-30 14-80 14-88 4z"
            s += d + g(yol(o, u, "#9a6d10", 4) + kirp(o, "".join(el(f1(q.uniform(-86, 80)), f1(q.uniform(-34, 12)), f1(q.uniform(2.5, 5.5)), f1(q.uniform(2, 3.5)), "#b98a18", "none", 0, .75) for _ in range(34))), f1(a), f1(b), 1, f1(an_))
    # ipin ucu ve düğüm
    s += yol(f"M{f1(px)} {f1(py)}q14-26 20-44", c="#7a2f2f", k=11) + yol(f"M{f1(px)} {f1(py)}q14-26 20-44", c="#d9534a", k=6) + el(px + 21, py - 48, 13, 11, "#d9534a", "#7a2f2f", 3) + yol(f"M{f1(px+24)} {f1(py-56)}q10-22-4-36M{f1(px+30)} {f1(py-54)}q22-10 26-28", c="#d9534a", k=5)
    return W, H, zem + g(s, 60, 72, .905)
R["P23"] = p23()

def uzuv(x1, y1, w1, x2, y2, w2, sis=1.12, renk=AH, ic=""):
    """İki eklem arasında torna ahşap parça."""
    L = math.hypot(x2 - x1, y2 - y1); don = math.degrees(math.atan2(x1 - x2, y2 - y1)); a, b = w1 / 2, w2 / 2; m = a * sis; d, u = grad(renk[0], renk[1], "x", "#e2b983")
    return d + g(yol(f"M{-a*.8} 6Q{-a} 8 {-a} 20C{-m} {L*.3} {-b*1.15} {L*.7} {-b} {L-16}Q{-b} {L-5} {-b*.75} {L-5}H{b*.75}Q{b} {L-5} {b} {L-16}C{b*1.15} {L*.7} {m} {L*.3} {a} 20Q{a} 8 {a*.8} 6z", u, k=4) + yol(f"M{-a*.35} {L*.18}Q{-a*.5} {L*.45} {-b*.3} {L*.8}M{a*.35} {L*.24}Q{a*.45} {L*.5} {b*.25} {L*.72}", c="#b07a40", k=2.2, op=.7), x1, y1, 1, don)
def top_(x, y, r): return kure(x, y, r, "#dcae72", "#a9713a").replace("#ffffff", "#fbe6c4")
def p32():
    W, H = 1500, 860; s = duvar(W, H, "#e6edf2") + dik(0, 730, W, 130, "#d9c3a1", c="none", k=0) + cizgi(0, 730, W, 730, K, 3)
    # arkada boş resim kâğıdı ve kalemlik (duruşu açıklayan atölye)
    s += dik(150, 150, 330, 420, "#ffffff", 3, k=3.5) + dik(130, 566, 370, 22, "#b98a57", 3, k=3.5) + cizgi(200, 588, 160, 760, "#8a5a36", 13) + cizgi(430, 588, 470, 760, "#8a5a36", 13) + cizgi(315, 150, 315, 100, "#8a5a36", 13)
    s += "".join(g(dik(-7, -190, 14, 150, c, 2, k=3) + cokgen([(-7, -190), (7, -190), (0, -216)], "#f3dcb4", K, 3), x, 760, 1, a) for x, a, c in [(1180, -9, "#d9534a"), (1206, -2, "#3f8fd0"), (1232, 5, "#5cab4c"), (1256, 11, "#f0b429")]) + golge(1218, 792, 90) + yol("M1140 670H1296L1284 790H1152z", "#7fa3b8", k=4) + el(1218, 670, 78, 12, "#4f7085", K, 4) + yol("M1160 690L1168 772", c="#fff", k=8, op=.5)
    s += golge(770, 800, 200, .25); d, u = grad("#e6c08a", "#a87846", "x"); s += d + yol("M600 772H940V790Q940 804 900 804H640Q600 804 600 790z", u, k=4) + el(770, 772, 170, 22, "#ecd0a2", K, 4)
    s += cizgi(770, 770, 770, 470, K, 13) + cizgi(770, 770, 770, 470, "#b9c2c9", 7)
    L = {"om1": (676, 246), "om2": (864, 246), "k1": (732, 488), "k2": (812, 488)}
    # kollar: soldaki aşağıda düz, sağdaki dirsekten bükülü yukarı
    s += uzuv(676, 254, 46, 632, 376, 38) + uzuv(630, 390, 38, 604, 510, 28) + top_(631, 384, 21) + g(yol("M-14 0C-20 26-18 52-6 66C4 72 14 60 16 40L15 0zM16 14Q28 22 24 42L15 36z", "#e2b983", k=4), 602, 520, 1, 10) + top_(603, 516, 13)
    s += uzuv(864, 254, 46, 944, 356, 38) + uzuv(952, 358, 38, 1010, 246, 28) + top_(948, 364, 21) + g(yol("M-14 0C-20 26-18 52-6 66C4 72 14 60 16 40L15 0zM16 14Q28 22 24 42L15 36z", "#e2b983", k=4), 1014, 236, 1, 205) + top_(1013, 240, 13)
    # bacaklar: soldaki düz, sağdaki dizden bükülü ve öne kaldırılmış
    ayak = yol("M-20-8C-24 14-28 26-20 32H60C66 18 44 8 20-8z", "#e2b983", k=4)
    s += uzuv(732, 496, 62, 726, 622, 46) + uzuv(726, 640, 46, 724, 738, 32) + top_(726, 632, 24) + g(ayna(ayak, 0), 726, 752, .9) + top_(724, 744, 14)
    s += uzuv(812, 496, 62, 912, 570, 46) + uzuv(922, 586, 46, 896, 694, 32) + top_(920, 576, 24) + g(ayak, 894, 712, .9, 12) + top_(895, 702, 14)
    s += top_(732, 488, 28) + top_(812, 488, 28)
    # gövde TEK PARÇA
    d, u = grad("#f6dab0", "#bb8649", "x", "#e6bf8b"); s += d + yol("M700 212C730 200 810 200 840 212C864 222 862 268 850 306C838 344 834 366 842 402C850 438 846 468 820 480C790 490 750 490 722 480C694 468 692 438 700 402C706 366 702 344 690 306C678 268 676 222 700 212z", u, k=5) + yol("M728 240Q716 320 734 400T728 462M764 226Q756 330 768 420M806 234Q818 310 802 392T812 456", c="#b07a40", k=2.6, op=.7) + yol("M712 236Q700 262 706 296", c="#fff", k=9, op=.5)
    s += top_(676, 246, 26) + top_(864, 246, 26) + dik(757, 176, 26, 32, "#d9ae74", 4, k=4) + top_(770, 184, 18)
    d, u = grad("#fae3bf", "#bb8649", "r"); s += d + yol("M770 44C816 44 830 84 824 118C818 152 794 176 770 176C746 176 722 152 716 118C710 84 724 44 770 44z", u, k=5) + yol("M744 72Q730 110 746 146M790 64Q806 108 790 152", c="#b07a40", k=2.4, op=.55) + el(746, 82, 12, 20, "#fff", "none", 0, .5)
    return W, H, s
R["P32"] = p32()
def silindir(x1, y1, x2, y2, oran=.58, w=34):
    L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); d, u = grad("#8b98a4", "#3b4650"); d2, u2 = grad("#ffffff", "#9aa6b0")
    return d + d2 + g(dik(L * oran - 6, -w * .24, L * (1 - oran), w * .48, u2, 2, k=3.5) + dik(6, -w / 2, L * oran, w, u, 6, k=4) + dik(L * oran - 6, -w * .6, 18, w * 1.2, "#56616c", 3, k=3.5) + cizgi(20, -w * .22, L * oran - 20, -w * .22, "#fff", 4, op=.5) + el(0, 0, w * .5, renk="#6b7782", k=4) + el(L, 0, w * .45, renk="#6b7782", k=4) + el(0, 0, 5, renk=K, c="none", k=0) + el(L, 0, 5, renk=K, c="none", k=0), x1, y1, 1, a)
def kiris(p, w, renk=("#ffd84d", "#e0a012")):
    """Nokta listesinden kalın düz çelik kol; p: (x,y,genişlik)."""
    ust, alt = [], []
    for i, (x, y, g0) in enumerate(p):
        a, b = p[max(0, i - 1)], p[min(len(p) - 1, i + 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]); nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L; ust.append((x + nx * g0 / 2, y + ny * g0 / 2)); alt.append((x - nx * g0 / 2, y - ny * g0 / 2))
    d, u = grad(*renk); return d + yol(yk(ust + alt[::-1], 16), u, k=5)
def p39():
    W, H = 1700, 880; s = duvar(W, H, "#eaf4f8") + dik(0, 740, W, 140, "#dcc7a2", c="none", k=0) + cizgi(0, 740, W, 740, K, 3) + golge(520, 804, 370, .2); A, J = (650, 512), (1010, 172)
    # palet
    s += dik(190, 662, 640, 140, "#3b444d", 70, k=5) + "".join(dik(222 + i * 41, z, 28, 13, "#5d6872", 3, k=2.5) for i in range(14) for z in (656, 795)) + dik(226, 690, 568, 84, "#5b6670", 42, k=4) + "".join(el(x, 732, r, renk="#e8b01c" if r > 30 else "#aab4bc", k=4) + el(x, 732, r * .35, renk="#3b444d", k=3) for x, r in [(268, 36), (352, 22), (420, 22), (488, 22), (556, 22), (624, 22), (752, 36)])
    # gövde + kabin
    s += dik(420, 624, 190, 42, "#4a5560", 6, k=4) + yol("M170 470Q170 446 194 446H470V628H196Q170 628 170 600z", "#f3b91f", k=5) + yol("M470 440H700Q716 440 716 458V628H470z", "#ffd03a", k=5) + "".join(cizgi(204, y, 330, y, "#a87a08", 8) for y in (492, 518, 544, 570)) + dik(210, 396, 40, 52, "#56616c", 6, k=4) + yol("M196 610H440", c="#a87a08", k=5, op=.5)
    s += yol("M400 446V214Q400 190 424 190H560Q584 190 592 210L640 330V446z", "#ffd03a", k=5) + yol("M426 424V228Q426 216 438 216H508V424z", "#bfe3f2", k=4) + yol("M526 216H556Q566 216 570 226L614 336V424H526z", "#bfe3f2", k=4) + yol("M442 300L490 236M442 340L498 262M546 300L560 250", c="#fff", k=8, op=.85) + dik(388, 176, 214, 20, "#e0a012", 8, k=4) + el(496, 170, 18, 12, "#f2872c", K, 3.5)
    # ikinci kol parçası, kepçe (kalkık)
    s += kiris([(940, 118, 30), (1010, 172, 84), (1300, 392, 44)], 0) + el(1010, 172, 1, renk="none", c="none", k=0)
    s += silindir(1050, 128, 1322, 330, .55, 28) + yol("M1290 380L1340 318L1404 350", c=K, k=22) + yol("M1290 380L1340 318L1404 350", c="#8b98a4", k=14)
    d, u = grad("#ffd84d", "#d9980e"); s += d + yol("M1284 372L1410 330Q1500 344 1530 420L1556 372L1572 446Q1530 566 1420 560Q1310 540 1284 372z", u, k=5) + yol("M1410 330Q1500 344 1530 420Q1470 400 1410 330z", "#8a5f08", k=4) + "".join(cokgen([(1536 + i * 5, 374 + i * 20), (1586 + i * 2, 362 + i * 24), (1548 + i * 6, 396 + i * 20)], "#c3ccd3", K, 3) for i in range(4)) + yol("M1316 440Q1340 520 1420 532", c="#a87a08", k=5, op=.7)
    # birinci kol parçası: düz çelik
    s += kiris([(650, 512, 84), (1010, 172, 72)], 0) + yol("M684 500L984 216", c="#fff", k=7, op=.45) + silindir(716, 588, 880, 344, .56, 44)
    s += el(650, 512, 32, renk="#8b98a4", k=5) + el(650, 512, 11, renk=K, c="none", k=0) + el(1010, 172, 38, renk="#c3ccd3", k=5) + el(1010, 172, 15, renk="#5b6670", k=4) + el(1300, 392, 18, renk="#c3ccd3", k=4)
    s += isaret("yildiz", 720, 130, 810, 358, 34, "#15191e") + isaret("ucgen", 1130, 60, 1026, 160, 34, "#15191e") + isaret("daire", 960, 600, 774, 500, 32, "#15191e")
    return W, H, s
R["P39"] = p39()
def p54():
    W, H = 1750, 920; s = duvar(W, H, "#cbb08a") + dik(34, 40, W - 60, H - 66, "#000", 22, "none", 0, .16) + dik(26, 26, W - 52, H - 52, "#3f8f6b", 20, "#1f5a40", 6) + dik(56, 56, W - 112, H - 112, "none", 4, "#a9dcc4", 3, .8) + "".join(cizgi(x, 56, x, H - 56, "#a9dcc4", 1.8, op=.45) for x in range(56 + 63, W - 60, 63)) + "".join(cizgi(56, y, W - 56, y, "#a9dcc4", 1.8, op=.45) for y in range(56 + 62, H - 60, 62))
    def yarim(x, y, r):   # içi görünen yarım plastik top
        d, u = grad("#c9503f", "#f0a294", "r"); return d + el(x + 10, y + 16, r, renk="#000", c="none", k=0, op=.2) + el(x, y, r, renk="#f2b3a8", k=4) + el(x, y, r * .88, renk=u, c="#8a2f22", k=3) + yol(f"M{x-r*.62} {y+r*.3}A{r*.7} {r*.7} 0 0 0 {x+r*.3} {y+r*.62}", c="#fff", k=9, op=.55)
    s += yarim(210, 220, 118) + yarim(470, 220, 118) + el(746, 262, 80, renk="#000", c="none", k=0, op=.18) + kure(738, 246, 82, "#e8c23c", "#b98a12")
    s += "".join(g(dik(6, 10, 60, 400, "#000", 30, "none", 0, .16) + dik(0, 0, 60, 400, "#efd3a2", 30, "#8a5a30", 4) + yol("M22 50Q16 200 24 350M40 70Q46 190 38 330", c="#c99f63", k=2.5), 930 + i * 96, 92, 1, a) for i, a in enumerate((2, -2, 1, -1)))
    d, u = grad("#fff2b0", "#c99a1e", "r"); s += d + "".join(g(yol("M-9 0L-15 118L-4 128L2 0z", "#d9b03a", k=3) + yol("M9 0L19 112L8 124L0 0z", "#efcb5c", k=3) + el(0, 0, 40, renk=u, k=4) + el(-12, -12, 10, 7, "#fff", "none", 0, .7), x, 150, 1, a) for x, a in ((1420, 12), (1590, -14)))
    q = random.Random(4); s += dik(118, 508, 330, 300, "#000", 8, "none", 0, .17) + cokgen([(104, 490), (434, 490), (450, 512), (450, 804), (120, 804), (104, 782)], "#d9a320", K, 4) + dik(104, 490, 330, 292, "#ffe06a", 6, k=4) + "".join(el(q.randint(118, 420), q.randint(504, 768), q.randint(4, 11), q.randint(3, 8), "#d9a320", "none", 0, .75) for _ in range(75))
    # yapıştırıcı şişesi (yatık)
    d, u = grad("#ffffff", "#c9d6de"); s += d + g(el(10, 30, 210, 66, "#000", "none", 0, .15) + dik(-200, -62, 300, 124, u, 26, k=4) + yol("M100-40L142-20V20L100 40z", u, k=4) + yol("M142-18L214-7V7L142 18z", "#e8622c", k=4) + dik(-150, -62, 190, 124, "#3f8fd0", 0, k=3.5) + el(-55, 0, 44, renk="#ffffff", k=3) + yol("M-55-24C-40-4-34 4-38 14Q-55 32-72 14C-76 4-70-4-55-24z", "#cfe3f1", "#3f6f93", 3) + cizgi(-180, -40, 80, -40, "#fff", 8, op=.7), 740, 660, 1, -14)
    # iki boş kibrit kutusu: çekmecesi açık, içi boş
    def kibrit(x, y, don, c): return g(dik(8, 14, 330, 160, "#000", 5, "none", 0, .17) + dik(150, 10, 180, 140, "#e9d9bd", 3, k=4) + dik(166, 26, 148, 108, "#cdb78f", 2, k=3) + yol("M166 26L186 44H314M186 44V134", c="#9a8258", k=3) + dik(0, 0, 230, 160, c, 4, k=4) + dik(0, 0, 230, 20, "#6b4a3a", 3, k=3) + dik(0, 140, 230, 20, "#6b4a3a", 3, k=3) + dik(26, 40, 178, 80, "#fff3d6", 4, k=2.5) + el(115, 80, 28, renk=c, k=2.5), x, y, 1, don)
    s += kibrit(1000, 620, -5, "#c9503f") + kibrit(1372, 590, 5, "#c9503f")
    return W, H, s
R["P54"] = p54()
bas(__file__, R)
