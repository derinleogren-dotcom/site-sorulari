"""FB.5.1.1 Güneş, ikinci grup: P01 P11 P15 P18 P21 P23 P35 P38 P44"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def p01():
    W, H = 1800, 900; s = gok(W, H, 640) + cayir(W, 640, H) + bulut(1050, 130, 1.1) + bulut(1580, 200, .8) + "".join(agac(x, 650, h) for x, h in ((1130, 230), (1290, 270), (1470, 220), (1660, 280)))
    s += gunes(210, 150, 82)
    s += teleskop(720, 830, 1.35, egim=34)
    # göz merceğinden çıkan ışık ve perde
    s += f'<polygon points="962,618 1262,560 1262,800" fill="#fff2a8" opacity=".55"/>'
    s += cizgi(1290, 850, 1290, 500, "#6b7782", 16) + yol("M1220 856L1290 800L1360 856", c=K, k=14) + yol("M1220 856L1290 800L1360 856", c="#8b98a4", k=8)
    s += dik(1180, 470, 250, 340, "#ffffff", 4, k=6) + el(1305, 650, 88, renk="#ffe9a0", c="#e0a63a", k=3) + el(1275, 622, 11, 9, "#7a5a2a", "none", 0) + el(1335, 660, 14, 10, "#7a5a2a", "none", 0) + el(1296, 700, 8, 7, "#7a5a2a", "none", 0)
    s += isaret("kare", 400, 90, 282, 132, b=30) + isaret("daire", 300, 470, 452, 270, b=30) + isaret("yildiz", 1010, 470, 935, 590, b=32) + isaret("ucgen", 1560, 440, 1420, 520, b=32)
    return W, H, s
R["P01"] = p01()
def p11():
    w, h = 430, 520; L = []; cx, cy = 215, 290
    bg = [("#dfe9ea", "#eef3f4"), ("#e9e4d6", "#f4f0e4"), ("#e4e6ef", "#f0f1f7"), ("#e6ecdf", "#f1f5ec")]
    def z(i): return duvar(w, h, bg[i][1]) + dik(0, 400, w, 120, bg[i][0], c="none", k=0) + cizgi(0, 400, w, 400, K, 2, op=.4) + golge(cx, 452, 160)
    e = "M215 150C150 104 62 130 58 262C54 372 130 456 190 452Q215 444 240 452C300 456 376 372 372 262C368 130 280 104 215 150z"
    a = yol(e, "#d63a2f", k=5) + g(yol(e, "#fdf3d2", "#e9d79c", 3), 215 * .07, 280 * .07, .93) + yol("M215 160Q200 120 222 84", c=K, k=13) + yol("M215 160Q200 120 222 84", c="#7a5535", k=8)
    a += yol("M215 190C158 220 158 350 215 392C272 350 272 220 215 190z", "none", "#c9b878", 3) + "".join(g(yol("M0-34C18-18 18 16 0 30C-18 16-18-18 0-34z", "#5a3418", K, 3), 215 + t * 25, 292, 1, t * 14) for t in (-1, 1))
    b = yol("M215 128C300 146 372 200 372 296C372 390 300 450 215 450C130 450 58 390 58 296C58 200 130 146 215 128z", "#c98a35", k=5) + yol("M200 134Q196 96 178 70M215 130V60M228 134Q236 96 252 74", c="#a97a35", k=7) + yol("M190 448q-8 20-22 26M215 450v28M240 448q8 20 20 24", c="#c9b48a", k=4)
    for i in range(7):
        t = 1 - i * .135 - .05; b += el(215, 300, 150 * t, 143 * t, ("#fff6da", "#f3e2a6")[i % 2], "#c2a552", 3.5)
    c = ""; y = 446
    for i in range(7):
        hh = 46 if i % 2 == 0 else 24; r = "#e9b96a" if i % 2 == 0 else "#fff6ea"; c += dik(66, y - hh, 298, hh, r, 3, K, 3); 
        if i % 2 == 0:
            q = random.Random(i); c += "".join(el(q.randint(78, 352), q.randint(y - hh + 8, y - 8), q.uniform(2, 5), renk="#c98f3f", c="none", k=0, op=.7) for _ in range(28))
        y -= hh
    c += yol(f"M58 {y}V{y-24}Q58 {y-40} 80 {y-40}H350Q372 {y-40} 372 {y-24}V{y}Q360 {y+26} 344 {y+6}Q320 {y+34} 296 {y+4}Q270 {y+24} 250 {y+4}Q220 {y+36} 190 {y+4}Q160 {y+22} 140 {y+4}Q110 {y+32} 90 {y+4}Q70 {y+22} 58 {y}z", "#7a4426", k=4) + el(215, y - 58, 22, renk="#d63a2f", k=3.5) + yol(f"M215 {y-78}q6-26 26-32", c="#4f7f3f", k=5)
    e = "M44 402C36 240 110 170 215 170C320 170 394 240 386 402Q384 450 340 452H90Q46 450 44 402z"; q = random.Random(7)
    d = yol(e, "#a8642c", k=5) + g(yol(e, "#f7e6c2", "#d9b980", 3), 215 * .08, 320 * .08, .92)
    for _ in range(70):
        X, Y = q.randint(74, 356), q.randint(206, 430)
        if ((X - 215) / 158) ** 2 + ((Y - 340) / 150) ** 2 < 1 or Y > 340: d += el(X, Y, round(q.uniform(3, 9), 1), round(q.uniform(2, 6), 1), "#dfc38c", "#c9a968", 1.5)
    for i, (m, o) in enumerate(zip(("yildiz", "ucgen", "daire", "kare"), (a, b, c, d))): L.append(z(i) + o + sem(m, 50, 50, 27))
    return paneller(L, w, h)
R["P11"] = p11()
def p15():
    w, h = 430, 470; cx, cy = 215, 270; r1, r2, r3 = 64, 102, 138
    B, T, S = ("#ffffff", "#f1efe8", "#c9c5b8"), ("#ffc07a", "#f08a2c", "#b85c12"), ("#fff0a0", "#f7cf3a", "#c79a12")
    def top_(r, c): d, u = grad(c[0], c[2], "r", c[1]); return d + el(cx, cy, r, renk=u, k=4)
    def iz(r, t): q = random.Random(t); return "".join(yol(f"M{cx+q.uniform(-.6,.4)*r:.0f} {cy+q.uniform(-.5,.6)*r:.0f}q12-8 26 2", c="#000", k=3, op=.12) for _ in range(6))
    def zem(i): return masa(w, h, 360, ["#c99a6b", "#8fb0b8", "#b9c2a0", "#c2a0a8"][i], ["#f4ead9", "#e6eff1", "#f0f3e6", "#f5ebee"][i])
    def sar(r, c, dis):  # yarısı açılmış hamur örtüsü: top sol yarısı kaplı, kenarı kıvrık
        d, u = grad(c[0], c[2], "r", c[1]); e = f"M{cx+14} {cy-r-13}C{cx-r-40} {cy-r-14} {cx-r-34} {cy+r+16} {cx+18} {cy+r+13}C{cx-6} {cy+r*.6} {cx+44} {cy+r*.35} {cx+16} {cy}C{cx-10} {cy-r*.3} {cx+44} {cy-r*.6} {cx+14} {cy-r-13}z"
        k_ = f"M{cx+14} {cy-r-13}C{cx+44} {cy-r*.6} {cx-10} {cy-r*.3} {cx+16} {cy}C{cx+44} {cy+r*.35} {cx-6} {cy+r*.6} {cx+18} {cy+r+13}"
        return d + yol(e, u, k=4) + yol(k_, c=K, k=17) + yol(k_, c=c[0], k=10)
    def yaprak_(c, r):  # masada kalan hamur parçası
        return yol(leke(330, 408 - (102 - min(r, 102)) , 58, 20, 5, 9, .2), c[1], k=3.5) + yol("M296 402q30-10 60 0", c="#fff", k=4, op=.5)
    y = 372
    k = golge(cx, cy + r2 + 22, 120) + top_(r2, T) + iz(r2, 3) + sar(r2, S, 0) + yaprak_(S, 102)
    st = golge(cx, cy + r1 + 10, 70) + top_(r1, B) + iz(r1, 1)
    d3, u3 = grad(S[0], S[2], "r", S[1]); a1, a2 = math.radians(-78), math.radians(28)
    def dil(r, c): return f'<path d="M{cx} {cy}L{cx+r*math.cos(a1):.1f} {cy+r*math.sin(a1):.1f}A{r} {r} 0 0 1 {cx+r*math.cos(a2):.1f} {cy+r*math.sin(a2):.1f}z" fill="{c}" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>'
    da = golge(cx, cy + r3 + 6, 130) + d3 + el(cx, cy, r3, renk=u3, k=4) + dil(r3, S[1]) + dil(r2, T[1]) + dil(r1, B[1]) + yol(f"M{cx+r3*math.cos(a1):.0f} {cy+r3*math.sin(a1):.0f}L{cx} {cy}L{cx+r3*math.cos(a2):.0f} {cy+r3*math.sin(a2):.0f}", c=K, k=6)
    uc = golge(cx, cy + r1 + 22, 80) + top_(r1, B) + iz(r1, 2) + sar(r1, T, 0) + g(yaprak_(T, 102), 0, -46)
    return paneller([zem(i) + g(o, 0, dy) + sem(m, 48, 48, 27) for i, (m, o, dy) in enumerate((("kare", k, 22), ("yildiz", st, 72), ("daire", da, 0), ("ucgen", uc, 60)))], w, h)
R["P15"] = p15()
def p18():
    W, H = 1800, 860; s = gok(W, H, 620, "#8fc6ea", "#eef6fa", "#9cc977") + yol("M0 620Q300 590 700 612T1300 604T1800 616V640H0z", "#b7d3c4", "none", 0) + cayir(W, 626, H, "#8cbf6a", 4, 60) + bulut(820, 150, 1.2) + bulut(1120, 260, .7)
    # uzak havaalanı
    s += "".join(dik(1360 + i * 38, 604 - (i * 7 % 13), 24, 18 + (i * 7 % 13), "#e9e2d6", 1, "#8a949c", 1.5) + yol(f"M{1356+i*38} {604-(i*7%13)}l16-9 16 9z", "#c98a74", "#8a949c", 1.5) for i in range(8)) + dik(1690, 576, 7, 46, "#dfe5ea", 0, "#8a949c", 1.5) + dik(1682, 562, 23, 15, "#a9c3d2", 2, "#8a949c", 1.5) + cizgi(1340, 626, 1760, 626, "#9aa6a0", 5)
    ucak = lambda c1, c2: yol("M-120 2C-108-20-70-24-40-24H84C112-24 126-8 128 2C122 16 90 22 60 22H-60C-92 22-116 16-120 2z", c1, k=3.5)
    # yolcu uçağı (boy 248)
    u = yol("M40-22L96-86H116L100-22z", "#c2473a", k=3) + yol("M88 0L128-30H142L118 4z", "#cfd8de", k=3) + ucak("#f7fafc", 0) + yol("M-118 6Q-60 16 60 14H124Q100 22 60 22H-60Q-108 20-118 6z", "#4a7fb5", "none", 0) + "".join(dik(-70 + i * 15, -11, 8, 9, "#5f8fb5", 3, "none", 0) for i in range(11)) + yol("M-112-4L-92-15H-80V-5z", "#2f4a63", K, 2) + yol("M-22 8L48 74H70L38 8z", "#dfe6eb", k=3) + g(dik(-22, -9, 40, 18, "#aab4bc", 8, k=2.5), 10, 50)
    s += g(u, 1500, 330) 
    # uçak biçimli oyuncak uçurtma (boy 248), ipli
    v = yol("M4 10Q40 180-60 330", c="#6b7782", k=3) + yol("M58-18L108-84L128-18z", "#f28a2c", k=3.5) + ucak("#ffd84d", 0) + yol("M-28-20L20-104H60L38-20zM-28 16L20 96H60L38 16z", "#e5533d", k=3.5) + yol("M-118 2H126M-40-22V20M50-22V20", c="#8a5a12", k=3) + yol("M10-60H46M10 56H46", c="#fff", k=5, op=.7) + kn("M126 2q30-20 50 4t50-2t46 6", "#4fa0d0", 5, 2) + "".join(yol(f"M{x-11} {y-9}L{x+11} {y+9}V{y-9}L{x-11} {y+9}z", c, k=2) for x, y, c in ((166, -2, "#e5533d"), (214, 8, "#ffd84d"), (258, 4, "#58a05a")))
    s += g(v, 360, 330)
    # ipin ucu: makara çayırda
    s += golge(300, 676, 40) + dik(278, 646, 44, 26, "#d63a2f", 5) + dik(270, 640, 10, 38, "#8a5a36", 3) + dik(320, 640, 10, 38, "#8a5a36", 3)
    s += isaret("ucgen", 180, 200, 300, 295, b=30) + isaret("yildiz", 1660, 190, 1560, 290, b=32)
    return W, H, s
R["P18"] = p18()
def p21():
    w, h = 440, 520; L = []
    a = duvar(w, h, "#d8c3a0") + "".join(cizgi(x, 0, x, h, "#c4ab84", 3) for x in range(30, 440, 74)) + dik(0, 440, w, 30, "#7a5230", 0, k=4) + dik(0, 470, w, 60, "#c4a878", c="none", k=0) + golge(220, 442, 150)
    a += yol("M92 128L330 108L352 420L112 440z", "#6f3a24", k=5) + yol("M330 108L372 128L392 424L352 420z", "#efe2c0", k=4) + "".join(yol(f"M{338+i*7} {113+i*3}L{360+i*6} {420+i}", c="#b9a272", k=1.8) for i in range(5)) + yol("M92 128L130 125L150 437L112 440z", "#55291a", k=4) + yol("M150 150L314 136L332 400L168 414z", "none", "#d1a24a", 4)
    a += g(el(0, 0, 62, renk="#b98d4c", c="#7d5a28", k=3) + "".join(cizgi(74 * math.cos(t), 74 * math.sin(t), 90 * math.cos(t), 90 * math.sin(t), "#b98d4c", 6) for t in (i * .628 for i in range(10))), 240, 262, .8, -4) + yol("M170 170l24 40-12 30M310 330l-20 24 14 26", c="#4a2416", k=2.5) + "".join(el(x, y, r_, r_ * .5, "#e6dcc8", "none", 0, .55) for x, y, r_ in ((190, 134, 60), (290, 122, 40), (250, 420, 60))) + yol("M20 20Q90 60 40 130M20 60Q60 60 80 20", c="#fff", k=2, op=.7)
    b = duvar(w, h, "#3b4856") + pencere(26, 26, 150, 170, gok(180, 230, 170, "#8ec9ee", "#e6f4fb") + yol("M50 172A52 52 0 0 1 154 172z", "#f4f7f9", k=3) + yol("M92 122L112 170H124L108 118z", "#4a5560", k=2) + dik(48, 170, 108, 40, "#dfe5ea", 0, k=3), "#8b98a4")
    b += dik(196, 40, 226, 236, "#10151b", 8, k=6) + gunes_kure(309, 158, 86, ((-.35, .2, .1), (.3, -.2, .08), (.1, .42, .06), (-.1, -.38, .05), (.48, .24, .05)), False, True) + el(409, 262, 5, renk="#5fe07a", c="none", k=0)
    b += yol("M0 360L40 312H400L440 360V520H0z", "#8b98a4", k=4) + yol("M0 360H440V400H0z", "#6b7782", k=3) + dik(70, 322, 180, 26, "#2f3b4a", 5, k=3) + "".join(dik(78 + i * 17, 327, 12, 6, "#c6cfd6", 1, "none", 0) + dik(78 + i * 17, 337, 12, 6, "#c6cfd6", 1, "none", 0) for i in range(10)) + el(300, 334, 22, 11, "#dfe5ea", K, 3) + "".join(el(60 + i * 44, 380, 9, renk=c, k=2.5) for i, c in enumerate(("#d63a2f", "#f1c40f", "#58a05a", "#4a7fb5", "#d63a2f", "#58a05a", "#f1c40f", "#c6cfd6")))
    c = duvar(w, h, "#dfe9ee") + dik(20, -20, 400, 600, "#f4f8fa", 26, k=5) + cizgi(20, 60, 420, 60, K, 4) + dik(46, 90, 16, 200, "#aab4bc", 7, k=3) + yol("M108 108L388 118L380 452L100 440z", "#fffdf6", k=3)
    c += g("".join(yol(f"M{88*math.cos(t):.0f} {88*math.sin(t):.0f}L{(130+(i%2)*14)*math.cos(t):.0f} {(130+(i%2)*14)*math.sin(t):.0f}", c="#f28a1d", k=8) for i, t in enumerate(j * .5236 + .1 for j in range(12))) + yol(leke(0, 0, 76, 74, 4, 12, .05), "#ffd32e", "#e8a012", 7) + "".join(yol(f"M-60 {y}L60 {y-26}", c="#ffb81e", k=6, op=.6) for y in range(-30, 60, 18)) + el(-26, -14, 8, 11, K, K, 1) + el(26, -14, 8, 11, K, K, 1) + yol("M-36 18Q0 58 36 18", c="#d63a2f", k=7) + el(-46, 14, 11, 8, "#f28a8a", "none", 0, .8) + el(46, 14, 11, 8, "#f28a8a", "none", 0, .8), 246, 262, .92)
    c += yol("M120 418q14-30 26 0M150 420q14-34 28 0M330 432q12-30 24 0", c="#58a05a", k=6) + el(248, 116, 17, renk="#d63a2f", k=3) + el(243, 111, 5, renk="#fff", c="none", k=0, op=.7)
    d = duvar(w, h, "#b7a08c") + dik(0, 410, w, 110, "#7d5a45", c="none", k=0) + dik(0, 396, w, 18, "#e8dcc8", 0, k=3) + dik(78, 50, 284, 260, "#4a3524", 3, k=5) + dik(98, 70, 244, 220, "#d9d4c8", 0, k=3) + dik(116, 88, 208, 184, "#1d1d1d", 0, k=2) + el(220, 180, 74, renk="#d8d8d8", c="none", k=0) + hacim(220, 180, 74, .55) + "".join(el(x, y, a_, a_ * .7, "#444", "none", 0) for x, y, a_ in ((190, 170, 9), (246, 196, 7), (230, 150, 5)))
    d += yol("M200 4L220 50L240 4", c="#3b2a1c", k=3) + kn("M70 366Q220 440 370 366", "#a8323a", 12, 3) + "".join(dik(x - 7, 350, 14, 120, "#d9b25a", 3) + el(x, 344, 13, renk="#e8c878", k=3) + el(x, 472, 34, 10, "#b98d3a", K, 3) for x in (70, 370))
    return paneller([o + el(50, 50, 38, renk="#fff", k=3, op=.92) + sem(m, 50, 50, 24) for m, o in (("yildiz", a), ("ucgen", b), ("daire", c), ("kare", d))], w, h)
R["P21"] = p21()
def p23():
    w, h = 440, 470; L = []
    for bi, (r, n) in enumerate(((54, 2), (18, 2), (54, 5), (36, 3))):
        s = gok(w, h, 262, "#9fd0ee", "#eaf5fa", "#4f9fc4") + "".join(yol(f"M{x} {y}q14-8 28 0t28 0", c="#fff", k=3, op=.5) for x, y in ((30, 296), (200, 284), (330, 300), (90, 420), (250, 440), (370, 415), (30, 385)))
        X = [122 + i * 62 for i in range(5)]; Y = 326
        for x in X: s += dik(x - 9, Y - 6, 18, 130, "#8a6242", 2, k=3)
        s += dik(8, Y, 440, 24, "#c99a6b", 2, k=3.5) + "".join(cizgi(x, Y + 3, x, Y + 21, "#8a5a36", 2) for x in range(30, 440, 24)) + "".join(dik(x - 7, Y - 34, 14, 34, "#8a6242", 3, k=3) + dik(x - 9, Y - 40, 18, 8, "#f4f7f9", 2, k=2) for x in X)
        kx = 54; s += "".join(cizgi(kx, Y - 78, kx + t * 28, Y, K, 6) for t in (-1, 1)) + cizgi(kx, Y - 78, kx, Y, K, 6) + dik(kx - 28, Y - 116, 48, 36, "#2f3b4a", 6) + dik(kx + 20, Y - 109, 16, 22, "#6b7782", 3) + dik(kx - 14, Y - 126, 18, 10, "#2f3b4a", 2)
        x = X[n - 1]; d, u = grad("#ff9a8a", "#a81e18", "r", "#e03a2e"); s += d + el(x, Y - r - 1, r, renk=u, k=3.5) + (yol(f"M{x-r*.9:.0f} {Y-r*1.3:.0f}Q{x} {Y-r*.7:.0f} {x+r*.9:.0f} {Y-r*1.3:.0f}M{x} {Y-2*r+1:.0f}Q{x+r*.5:.0f} {Y-r:.0f} {x} {Y-3}", c="#fff", k=max(2, r * .07), op=.75))
        L.append(s)
    return paneller(L, w, h)
R["P23"] = p23()
def p35():
    W, H = 1700, 900; q = random.Random(5); d, u = grad("#ffb62e", "#f28a12"); s = d + dik(0, 0, W, H, u, c="none", k=0)
    for j in range(-1, 24):
        for i in range(-1, 34):
            x, y = i * 53 + (26 if j % 2 else 0) + q.uniform(-10, 10), j * 41 + q.uniform(-8, 8); s += yol(leke(round(x), round(y), 27, 21, i * 31 + j, 7, .2), q.choice(["#ffcf55", "#ffc23f", "#ffd96b", "#ffb833"]), "#e07a0c", 3, .8)
    cx, cy = 700, 450; r = 72; w = 4 * r  # leke eni = 8r, Dünya çapı 2r
    s += yol(leke(cx, cy, w, 250, 21, 16, .07), "#b85f14", "#e0800f", 5)
    for i in range(110):
        a = i * 2 * math.pi / 110; x, y = math.cos(a), math.sin(a); s += yol(f"M{cx+x*w*.46:.0f} {cy+y*250*.46:.0f}Q{cx+x*w*.7-y*14:.0f} {cy+y*175+x*14:.0f} {cx+x*w*.92:.0f} {cy+y*250*.92:.0f}", c=q.choice(["#7a3608", "#e08a2a", "#94480e"]), k=6, op=.8)
    s += bulanik(yol(leke(cx, cy, w * .55, 142, 33, 13, .1), "#1a0a04", "none", 0), 7) + yol(leke(cx, cy, w * .5, 128, 33, 13, .1), "#120603", "none", 0)
    return W, H, s + dunya(1260, 450, r, 20, 20, k=4)
R["P35"] = p35()
def p38():
    W, H = 1800, 760; s = duvar(W, H, "#3a322e") + "".join(dik(i * 150 + (75 if j % 2 else 0) - 80, j * 70, 146, 66, ("#443a35", "#4a403a", "#3f3631")[(i + j) % 3], 4, "#2c2521", 2) for i in range(14) for j in range(8)) + dik(0, 560, W, 200, "#5a4a3e", c="none", k=0) + cizgi(0, 560, W, 560, "#231c18", 4)
    s += "".join(cizgi(a, 60, a, 60 + b, "#8b98a4", 12) + dik(a - 34, 60 + b, 68, 34, "#5b6670", 4) for a, b in ((1480, 120), (1600, 150))) + dik(1420, 50, 270, 16, "#6b4a30", 3)
    d, u = grad("#ffcf4a", "#d9480f", "r"); s += d + dik(20, 380, 190, 210, "#6a4a3e", 6, k=5) + yol("M44 420H190V520H44z", "#1f1512", k=4) + "".join(yol(f"M{60+i*30} 520q-14-40 8-{60+i*13%30}q24 34 10 {60+i*13%30}z", u, "none", 0) for i in range(4))
    y = 330; s += "".join(yol(f"M{x-60} 640L{x-24} {y+44}H{x+24}L{x+60} 640z", "#4a5560", k=5) + golge(x, 644, 90, .4) for x in (560, 1290))
    i = yid(); X0, X1 = 230, 1660; f = lambda x: (x - X0) / (X1 - X0)
    st = [(230, "#ffe45c"), (300, "#fff8c4"), (560, "#fff3a0"), (610, "#8e1d10"), (760, "#8e1d10"), (810, "#fff3a0"), (1060, "#ffe45c"), (1180, "#d9480f"), (1290, "#4a3a36"), (1370, "#343a40"), (1660, "#2f353b")]
    s += bulanik(dik(230, y - 26, 350, 92, "#ffd84d", 40, "none", 0, .75) + dik(800, y - 26, 300, 92, "#ffd84d", 40, "none", 0, .75), 20) + f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{X0}" y1="0" x2="{X1}" y2="0">' + "".join(f'<stop offset="{f(x):.3f}" stop-color="{c}"/>' for x, c in st) + '</linearGradient>'
    s += dik(X0, y, X1 - X0, 44, f"url(#{i})", 6, k=4) + cizgi(1360, y + 10, 1640, y + 10, "#8b98a4", 4, op=.7)
    # kıskaç
    s += kn("M1640 320Q1700 300 1800 250", "#6b7782", 20) + kn("M1640 385Q1700 400 1800 440", "#6b7782", 20) + dik(1590, 306, 60, 20, "#8b98a4", 5) + dik(1590, 378, 60, 20, "#8b98a4", 5)
    for m, x in (("yildiz", 400), ("ucgen", 685), ("daire", 930), ("kare", 1480)): s += cizgi(x, 200, x, y - 4, "#fff", 4) + el(x, 170, 44, renk="#fff", k=4) + sem(m, x, 170, 27)
    return W, H, s
R["P38"] = p38()
def p44():
    W, H = 1700, 1000; vx, vy = 560, 610; s = gok(W, H, vy, "#5d6fa3", "#f6c9a0", "#76806f") + dik(0, vy - 1, W, 4, "#4a5560", c="none", k=0)
    q = random.Random(4); X = 0
    s += "".join(dik(x, vy - h_, 60, h_, "#6a7090", 0, "none", 0) for x, h_ in ((420, 40), (480, 58), (545, 34), (610, 52), (665, 36)))
    # sol binalar (derinlikli) ve yol
    s += cokgen([(0, 60), (400, 500), (400, vy + 22), (0, 880)], "#8d86a0", K, 3) + "".join(cokgen([(x0, vy - (vy - y0) * (1 - x0 / 560)), (x1, vy - (vy - y0) * (1 - x1 / 560)), (x1, vy - (vy - y1) * (1 - x1 / 560)), (x0, vy - (vy - y1) * (1 - x0 / 560))], "#c9c4d6", K, 2) for x0, x1 in ((30, 100), (145, 200), (238, 280), (312, 344), (368, 390)) for y0, y1 in ((170, 300), (400, 530)))
    s += cokgen([(vx - 6, vy), (vx + 6, vy), (1180, H), (-420, H)], "#565c66", K, 3) + cokgen([(vx + 6, vy), (vx + 26, vy), (2300, H), (1180, H)], "#b9b4a8", K, 3) + cokgen([(vx + 6, vy), (vx + 9, vy), (1240, H), (1180, H)], "#dcd7ca", K, 2)
    for i in range(1, 8): t = 1 / i; s += cokgen([(vx - 3 + (380 - vx) * t, vy + 390 * t), (vx + 3 + (420 - vx) * t, vy + 390 * t), (vx + (402 - vx) * t * .8, vy + 390 * t * .8), (vx + (386 - vx) * t * .8, vy + 390 * t * .8)], "#f0ead8", "none", 0)
    s += "".join(cizgi(vx + (1180 - vx) * t + 0, vy + 390 * t, vx + (2300 - vx) * t, vy + 390 * t, "#8f8a7e", 3) for t in (.95, .7, .5, .36, .27, .2, .14, .1, .07))
    def lam(x, yb, h): 
        b = h / 900; return g(golge(0, 2, 90, .25) + yol("M-46 0Q-44-40-22-54V-90H22V-54Q44-40 46 0z", "#2f3b4a", k=5) + dik(-11, -720, 22, 636, "#3b4856", 2, k=5) + dik(-20, -500, 40, 18, "#2f3b4a", 5) + dik(-24, -734, 48, 18, "#2f3b4a", 5) + yol("M-40-734L-62-850H62L40-734z", "#e8eef2", k=6) + yol("M-22-740L-34-846M22-740L34-846", c=K, k=4) + yol("M-78-850Q0-930 78-850z", "#2f3b4a", k=5) + el(0, -896, 11, renk="#2f3b4a", k=4), x, yb, b)
    # taban x = vx+(1400-vx)*t ; yükseklik ∝ t ; uzaklık eşit artar: t=1/(1+k*i)
    L = [1 / (1 + .62 * i) for i in range(6)]
    for t in reversed(L): s += lam(round(vx + (1430 - vx) * t), round(vy + 350 * t), 920 * t)
    return W, H, s
R["P44"] = p44()
def p52():
    w, h = 860, 780; yer = 640; E = 20; t = math.radians(E)
    def panel(boy, ust, sac, kiz, tohum):
        s = gok(w, h, yer - 60, "#8ec9ee", "#eaf5fb") + cayir(w, yer - 60, h, "#8cbf6a", tohum, 40) + bulut(620, 90, .8) + agac(790, yer - 40, 200) + gunes(84, 96, 50)
        X, Y = 300, 372; kx, ky = math.cos(t), math.sin(t)   # iğne deliği; ışık E derece eğimle iner
        s += kisi(ust, "#3d4b66", sac, kiz, sol=(136, 82), sag=(114, 105), bakis=1, b=1.08).join([f'<g transform="translate(196,{yer + 60})">', '</g>'])
        H, D = 116, 46; r = boy * .072
        ic = cokgen([(0, -H / 2), (boy, -H / 2), (boy + D, -H / 2 - D * .5), (D, -H / 2 - D * .5)], "#d9ad74", k=4)          # üst yüz
        ic += dik(0, -H / 2, boy, H, "#4a3a2e", k=4) + cokgen([(boy - 40, -H / 2 + 20), (boy, -H / 2), (boy, H / 2), (boy - 40, H / 2 - 20)], "#fdfdfb", k=3)
        ic += cokgen([(0, -H / 2), (32, -H / 2 + 16), (32, H / 2 - 16), (0, H / 2)], "#a87b48", k=3) + cokgen([(boy, -H / 2), (boy + D, -H / 2 - D * .5), (boy + D, H / 2 - D * .5), (boy, H / 2)], "#c0935c", k=4)
        ic += cokgen([(16, 0), (boy - 20, -r), (boy - 20, r)], "#ffe98a", "none", 0, .85) + el(boy - 20, 0, max(4, r * .42), r, "#ffd21f", "#e09a12", 2.5) + dik(0, -H / 2, boy, H, "none", k=5)
        ic += el(16, 0, 4, 7, "#fff7c8", "#e09a12", 2)
        s += cizgi(round(X - 262 * kx), round(Y - 262 * ky), X + 14, Y + 5, "#f5a623", 7, "20 12") + g(ic, X, Y, 1, E)
        return s
    return paneller([panel(150, "#e0683c", "#5a3a22", False, 3), panel(450, "#4f9d8a", "#2f2620", True, 5)], w, h)
R["P52"] = p52()
bas(__file__, R)
