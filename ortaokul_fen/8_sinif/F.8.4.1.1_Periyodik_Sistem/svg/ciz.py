import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *; from svciz import _id
R = {}
def gozluk(x, y, b=1, renk="#f0a35a"):
    return g(golge(0, 58, 130) + yol("M-128-8C-170-40-180 10-150 30M128-8C170-40 180 10 150 30", c="#3d4650", k=12) + yol("M-130-30Q-126-52-100-52H100Q126-52 130-30V12Q124 48 86 48H54Q24 48 12 22Q0 10-12 22Q-24 48-54 48H-86Q-124 48-130 12z", renk, k=4.5) + yol("M-112-26Q-108-36-96-36H-8V4Q-22 32-54 32H-84Q-108 32-112 8zM112-26Q108-36 96-36H8V4Q22 32 54 32H84Q108 32 112 8z", "#d9f0fa", k=3.5) + yol("M-96-20L-70-28M-98 0L-50-26M40-22L70-28M38 0L88-24", c="#fff", k=5), x, y, b)
def kristal(x, y, b=1, tohum=1, renk=("#5b5470", "#756d8c", "#464058")):
    r = random.Random(tohum); s = ""
    for i in range(9):
        a, q = (i % 5 - 2) * 24 + r.randint(-6, 6), -r.randint(0, 5) - (16 if i > 4 else 0); u = r.randint(16, 25); d = r.randint(-35, 35)
        s += g(cokgen([(-u*.6, 0), (-u*.8, -u*.6), (0, -u), (u*.8, -u*.5), (u*.6, 0)], renk[i % 3], "#262236", 2.5) + yol(f"M{-u*.6} 0L{-u*.1} {-u*.45}L0 {-u}M{-u*.1} {-u*.45}L{u*.8} {-u*.5}", c="#a49cc0", k=1.8), a, q, 1, d)
    return g(s, x, y, b)

# ---- P04 alkali metaller suda
def f():
    w, h, y = 570, 600, 500; L = []
    for i in range(3):
        s = masa(w, h, y, "#e3e7ea", "#e9f1f4") + "".join(cizgi(a, 0, a, y, "#dbe6ea", 3) for a in range(60, w, 120)) + "".join(cizgi(0, a, w, a, "#dbe6ea", 3) for a in range(70, y, 110))
        s += golge(285, y + 4, 240) + f'<rect x="65" y="270" width="440" height="230" rx="10" {CAM}/>' + dik(69, 344, 432, 152, "#d5edd9", 6, c="none", k=0, op=.95) + cizgi(69, 344, 501, 344, "#fff", 5) + cizgi(69, 347, 501, 347, "#7fb394", 2)
        r = random.Random(7 + i); X = (250, 340, 300)[i]
        if i == 0:
            s += yol(f"M{X-26} 346L{X-22} 324L{X+4} 318L{X+25} 326L{X+22} 350L{X-8} 354z", "#d5dce1", k=3.5) + yol(f"M{X-14} 332L{X+6} 327", c="#fff", k=4) + kabarcik(X - 34, 356, X + 34, 392, 7, 2, (3, 6), "#6fa586") + "".join(el(X + a, 340 - b, 4, renk="#fff", c="#6fa586", k=1.5) for a, b in ((-34, 2), (32, 4), (38, 14)))
        if i == 1:
            s += yol(f"M{X-190} 339q22-9 44 0t44 0t44 0", c="#7fb394", k=4) + "".join(cizgi(X - 46 - a, 318 - b, X - 92 - a, 318 - b, "#8fa3ae", 4) for a, b in ((0, 0), (10, 14), (4, -12)))
            s += "".join(el(X + a, b, q, q * .62, "#ffffff", "none", 0, .75) for a, b, q in ((-14, 282, 26), (12, 262, 32), (-20, 238, 28), (16, 218, 24))) + kure(X, 334, 23, "#c3ccd3", "#8b98a4") + kabarcik(X - 90, 356, X + 50, 425, 24, 5, (4, 9), "#6fa586") + "".join(el(X + a, 338 - b, 5, renk="#fff", c="#6fa586", k=1.5) for a, b in ((-36, 0), (-48, 4), (32, 2), (42, 8), (-60, 0)))
        if i == 2:
            s += el(X, 276, 86, 100, "#d7b6f2", "none", 0, .3) + yol(f"M{X} 160C{X+40} 210 {X+66} 250 {X+48} 306Q{X+34} 340 {X} 340Q{X-34} 340 {X-48} 306C{X-62} 262 {X-26} 236 {X} 160z", "#b07be0", "#8a55c0", 3, .92) + yol(f"M{X+2} 226C{X+22} 258 {X+30} 276 {X+22} 312Q{X+12} 332 {X} 332Q{X-16} 332 {X-22} 312C{X-28} 282 {X-6} 268 {X+2} 226z", "#ecd9fb", "none", 0)
            s += kure(X, 334, 23, "#c3ccd3", "#8b98a4")
            for _ in range(22):
                a = r.uniform(-2.9, -.25); q = r.uniform(80, 150); c, q2 = X + math.cos(a) * q, 300 + math.sin(a) * q * .95; s += cizgi(round(c), round(q2), round(c + math.cos(a) * 16), round(q2 + math.sin(a) * 16), r.choice(["#f5a623", "#ffd24a", "#b07be0"]), 4.5)
            s += kabarcik(X - 90, 356, X + 90, 440, 34, 9, (4, 11), "#6fa586") + "".join(yol(f"M{X+a} {b}q-6 11 0 16q7-3 0-16z", "#d5edd9", "#6fa586", 2) for a, b in ((-70, 306), (-88, 322), (70, 304), (90, 318)))
        s += dik(65, 270, 440, 230, "none", 10, k=4.5) + dik(57, 262, 456, 12, "#eaf3f8", 5, k=3.5) + cizgi(84, 292, 84, 470, "#fff", 8, op=.7)
        # koruyucu ekran (önde)
        s += f'<rect x="26" y="96" width="518" height="440" rx="8" fill="#bfe0ee" fill-opacity=".16" stroke="#5b7a8c" stroke-width="5"/>' + yol("M60 150L130 110M60 190L190 114", c="#fff", k=9, op=.75) + "".join(dik(a, 530, 90, 18, "#4a5560", 4, k=3.5) for a in (60, 420))
        L.append(s)
    return paneller(L, w, h)
R["P04"] = f()

# ---- P09 market rafı
def f():
    W, H = 1640, 920; s = duvar(W, H, "#edf1f3") + dik(0, 870, W, 50, "#b8c0c5", c="none", k=0) + golge(820, 880, 800)
    s += dik(30, 20, 1580, 856, "#f9fafb", 8, k=5); cw = 385; r = random.Random(2)
    def sut(x, y): return dik(x - 26, y - 92, 52, 92, "#ffffff", 3, k=3) + dik(x - 26, y - 46, 52, 46, "#4f9bd0", 2, k=2.5) + cokgen([(x - 26, y - 92), (x - 17, y - 112), (x + 17, y - 112), (x + 26, y - 92)], "#e3edf3", k=3) + dik(x - 17, y - 122, 34, 11, "#4f9bd0", 2, k=2.5) + yol(f"M{x-13} {y-64}q13-14 26 0q-4 10-13 10t-13-10z", "#f7f3ee", k=2)
    def yog(x, y): return yol(f"M{x-30} {y-62}L{x-23} {y}H{x+23}L{x+30} {y-62}z", "#ffffff", k=3) + yol(f"M{x-28.5} {y-48}L{x-25} {y-16}H{x+25}L{x+28.5} {y-48}z", "#8cc6a0", k=2) + dik(x - 34, y - 72, 68, 11, "#dfe7eb", 4, k=3)
    def tem(x, y, c): return yol(f"M{x-10} {y-92}C{x-12} {y-80} {x-27} {y-80} {x-27} {y-58}V{y-6}Q{x-27} {y} {x-21} {y}H{x+21}Q{x+27} {y} {x+27} {y-6}V{y-58}C{x+27} {y-80} {x+12} {y-80} {x+10} {y-92}z", c, k=3) + dik(x - 12, y - 114, 24, 22, "#f4f6f8", 3, k=3) + dik(x - 21, y - 50, 42, 32, "#ffffff", 3, k=2) + "".join(el(x + a, y + b, q, renk="#bfe3f5", c="#4f9bd0", k=1.8) for a, b, q in ((-7, -32, 8), (8, -38, 5), (7, -26, 4)))
    def bak(x, y, c, tane):
        q = random.Random(int(x + y)); return yol(f"M{x-40} {y-88}Q{x-46} {y-40} {x-38} {y-3}Q{x} {y+3} {x+38} {y-3}Q{x+46} {y-40} {x+40} {y-88}z", c, k=3) + yol(f"M{x-40} {y-88}L{x-36} {y-104}q9 6 18 0t18 0t18 0t18 0L{x+40} {y-88}z", "#f4efe2", k=2.5) + dik(x - 27, y - 74, 54, 54, "#fffaf0", 8, k=2) + "".join(el(x + q.randint(-19, 19), y - 47 + q.randint(-18, 18), 6, 4.4, tane, K, 1.3) for _ in range(13))
    def cay(x, y, c): return dik(x - 32, y - 84, 64, 84, c, 3, k=3) + cokgen([(x - 32, y - 84), (x - 24, y - 97), (x + 40, y - 97), (x + 32, y - 84)], "#f7e9d0", k=2.5) + cokgen([(x + 32, y - 84), (x + 40, y - 97), (x + 40, y - 13), (x + 32, y)], "#7a2f28", k=2.5) + el(x, y - 44, 23, renk="#fff6e2", k=2) + yaprak(x - 2, y - 28, 30, 24) + yaprak(x - 2, y - 28, 26, -30)
    for j in range(5):
        yb = 176 + j * 166; s += dik(44, yb, 1552, 20, "#c3ccd3", 2, k=3.5) + dik(44, yb + 20, 1552, 9, "#000", c="none", k=0, op=.08)
        for k in range(4):
            x0 = 48 + k * (cw + 8)
            for i in range(5 if k != 2 else 4):
                n = 5 if k != 2 else 4; x = x0 + 375 * (i + .5) / n - (4 if k == 3 else 0)
                if k == 0: s += sut(x, yb) if (i + j) % 2 == 0 else yog(x, yb)
                elif k == 1: s += tem(x, yb, ["#5bb5c9", "#f1b93a", "#7cc06a", "#e58a9b", "#8f86cf"][(i + 2 * j) % 5])
                elif k == 2: s += bak(x, yb, "#d99a5a" if (i + j) % 2 else "#8cae6a", "#f3e6cf" if (i + j) % 2 else "#a86a3a")
                else: s += cay(x, yb, "#b8463c")
    for k in range(5): s += dik(30 + k * cw + (k * 8 if k else 0), 20, 18, 856, "#7b8791", 3, k=3.5)
    return W, H, s + dik(24, 12, 1592, 24, "#5b6670", 5, k=4)
R["P09"] = f()

# ---- P44 piyano
def f():
    n = 22; a = 78; W = n * a + 24; H = 760; d, u = grad("#3b2a22", "#1f1613"); s = d + dik(0, 0, W, H, "#6b4632", c="none", k=0) + dik(0, 0, W, 190, u, c="none", k=0) + cizgi(0, 176, W, 176, "#c9a13a", 6) + dik(0, 188, W, 26, "#8a2430", c="none", k=0) + yol("M0 60H1740M0 100H1740", c="#5a4336", k=3, op=.5)
    dd, uu = grad("#ffffff", "#e6e6e0"); s += dd; y0, y1 = 210, 690
    dv, uv = grad("#ffe88a", "#ffd23f"); s += dv
    for i in range(n):
        x = 12 + i * a; v = i % 7 == 0
        s += f'<path d="M{x} {y0}H{x+a}V{y1-10}Q{x+a} {y1} {x+a-10} {y1}H{x+10}Q{x} {y1} {x} {y1-10}z" fill="{uv if v else uu}" stroke="{K}" stroke-width="3"/>' + cizgi(x + 8, y1 - 16, x + 8, y1 - 200, "#fff", 5, op=.8)
        if v: s += el(x + a/2, y1 - 80, 29, 34, "#fff6c4", "none", 0, .75)
    dk, uk = grad("#4a4f56", "#14171b"); s += dk
    for i in range(n - 1):
        if i % 7 in (0, 1, 3, 4, 5): x = 12 + (i + 1) * a; s += dik(x - 24, y0, 48, 296, "#000", 5, c="none", k=0, op=.18, ek='transform="translate(7,6)"') + dik(x - 24, y0, 48, 296, uk, 5, k=3) + dik(x - 15, y0 + 4, 30, 262, "#5f666f", 4, c="none", k=0, op=.55)
    s += dik(0, y1 + 14, W, H - y1 - 14, "#4a2f22", c="none", k=0) + cizgi(0, y1 + 14, W, y1 + 14, K, 4) + dik(0, y1 + 18, W, 8, "#fff", c="none", k=0, op=.12)
    return W, H, s
R["P44"] = f()

# ---- P46 gaz tüpleri
def f():
    W, H = 1740, 700; s = duvar(W, H, "#2b323b") + "".join(cizgi(0, b, W, b, "#242a32", 4) for b in range(70, 560, 70)) + "".join(cizgi(a + (87 if (b // 70) % 2 else 0), b, a + (87 if (b // 70) % 2 else 0), b + 70, "#242a32", 4) for b in range(0, 560, 70) for a in range(0, W, 174))
    s += dik(0, 560, W, 24, "#8a6242", k=3.5) + dik(0, 584, W, 116, "#6b4a32", c="none", k=0)
    for i, (c, ac) in enumerate((("#ffb9a0", "#ffe9df"), ("#ff4a1c", "#ffb08a"), ("#a98cf0", "#e9defd"))):
        x = W * (2 * i + 1) / 6; y = 200
        s += yol(f"M{x-222} {y}H{x-250}V60H{x-60}M{x+222} {y}H{x+250}V60H{x+60}", c="#11151a", k=11) + yol(f"M{x-222} {y}H{x-250}V60H{x-60}M{x+222} {y}H{x+250}V60H{x+60}", c="#c0392b", k=5) + dik(x - 72, 30, 144, 62, "#56616c", 6, k=4) + el(x + 44, 61, 9, renk="#5fd06a", k=2.5) + dik(x - 50, 50, 60, 22, "#3a434c", 3, k=2.5)
        for q, o in ((150, .07), (116, .10), (84, .16), (60, .26)): s += cizgi(x - 180, y, x + 180, y, c, q, op=o)
        s += dik(x - 206, y - 23, 412, 46, "#e8f3f8", 22, k=0, c="none", op=.25) + cizgi(x - 176, y, x + 176, y, c, 32) + cizgi(x - 172, y, x + 172, y, ac, 13) + dik(x - 206, y - 23, 412, 46, "none", 22, c="#dfe9ef", k=4) + "".join(dik(x + b * 208 - 17, y - 27, 34, 54, "#aab4bc", 5, k=3.5) for b in (-1, 1)) + "".join(dik(x + b * 120 - 9, y - 32, 18, 64, "#6b7782", 4, k=3) for b in (-1, 1))
        # kavanoz (duru gaz)
        s += golge(x, 562, 86) + dik(x - 74, 366, 148, 194, "#cfe3ec", 20, c="none", k=0, op=.28) + dik(x - 74, 366, 148, 194, "none", 20, c="#dfe9ef", k=4.5) + dik(x - 62, 332, 124, 36, "#8b98a4", 6, k=4) + cizgi(x - 50, 356, x + 50, 356, "#5b6670", 3) + cizgi(x - 52, 396, x - 52, 530, "#fff", 9, op=.6) + cizgi(x + 54, 410, x + 54, 470, "#fff", 5, op=.4)
    return W, H, s
R["P46"] = f()

# ---- P51 gösteri malzemeleri
def f():
    W, H = 1840, 900; s = duvar(W, H, "#e6edf0") + dik(0, 400, W, 500, "#d9dee1", c="none", k=0) + cizgi(0, 400, W, 400) + dik(0, 860, W, 40, "#9aa6ae", k=3)
    # çeker ocak
    s += dik(20, 20, 420, 420, "#c3ccd3", 6, k=4.5) + dik(48, 84, 364, 330, "#eef4f6", 3, k=4) + "".join(cizgi(48, a, 412, a, "#d3dde2", 3) for a in (170, 260)) + dik(48, 84, 364, 120, "#bfe0ee", 2, k=4, op=.75) + yol("M80 180L140 100M110 188L176 100", c="#fff", k=7, op=.8) + dik(170, 190, 120, 12, "#6b7782", 4, k=3) + "".join(cizgi(120 + a, 52, 150 + a, 52, "#6b7782", 6) for a in range(0, 210, 44))
    # önlük (askıda)
    s += cizgi(1500, 34, 1810, 34, "#7b8791", 10) + yol("M1655 40V22a13 13 0 1 1 13 13", c="#56616c", k=6)
    s += yol("M1612 74C1630 58 1680 58 1698 74L1760 100L1808 290L1764 304L1734 200L1742 386H1568L1576 200L1546 304L1502 290L1550 100z", "#ffffff", k=4.5) + yol("M1655 392V150L1612 74M1655 150L1698 74M1612 74L1600 130L1655 178L1710 130L1698 74", c="#8fa3ae", k=3.5) + "".join(el(1668, a, 5, renk="#dfe7eb", k=2) for a in (210, 260, 310)) + yol("M1590 270H1636V328H1590zM1682 270H1728V328H1682z", c="#8fa3ae", k=3)
    # koruyucu ekran
    s += golge(690, 484, 220) + f'<rect x="486" y="40" width="410" height="430" rx="10" fill="#bfe0ee" fill-opacity=".45" stroke="#5b7a8c" stroke-width="7"/>' + yol("M530 130L610 66M530 180L680 62", c="#fff", k=11, op=.85) + "".join(dik(a, 462, 110, 22, "#4a5560", 5, k=4) for a in (520, 752))
    # cam kap (su)
    s += golge(330, 666, 280) + dik(70, 480, 520, 180, "#dcecf5", 10, c="none", k=0, op=.6) + dik(75, 566, 510, 90, "#8fcdf0", 7, c="none", k=0, op=.85) + cizgi(75, 566, 585, 566, "#fff", 5) + dik(70, 480, 520, 180, "none", 10, k=5) + dik(60, 470, 540, 14, "#eaf3f8", 6, k=4) + cizgi(94, 506, 94, 636, "#fff", 9, op=.7)
    # yağ altında metaller
    for i, x in enumerate((970, 1120, 1270)):
        ic = "".join(cokgen([(x + a - 15, 474 + b), (x + a - 11, 454 + b), (x + a + 8, 450 + b), (x + a + 16, 462 + b), (x + a + 10, 476 + b)], "#ced6dc", k=2.5) + cizgi(x + a - 7, 459 + b, x + a + 5, 456 + b, "#fff", 3) for a, b in (((-24, 0), (18, 2), (-2, -22)), ((-20, 2), (22, 0), (4, -23)), ((-26, 1), (14, 0), (-6, -21)))[i])
        s += kavanoz(x, 486, 126, 176, .7, "#f3e6a2", ["#6d8fb0", "#6d8fb0", "#6d8fb0"][i], ic)
    # belirteç şişesi + damlalık
    s += golge(1420, 490, 62) + yol("M1396 330V350C1396 366 1372 368 1372 392V476Q1372 486 1384 486H1456Q1468 486 1468 476V392C1468 368 1444 366 1444 350V330z", "#9b6a3c", k=4.5) + dik(1382, 400, 76, 56, "#f7f3ea", 3, k=3) + dik(1390, 308, 60, 26, "#30383f", 4, k=4) + yol("M1408 308Q1402 262 1420 252Q1438 262 1432 308z", "#d9606a", k=4) + cizgi(1386, 392, 1386, 470, "#fff", 5, op=.4)
    # gözlük, maşa, neşter, süzgeç kâğıdı, kronometre
    s += gozluk(850, 610, 1.05)
    s += g(golge(260, 26, 250) + yol("M0 0C60-22 150-30 250-14C340 0 420 6 520 0M0 0C60 22 150 30 250 14C340-0 420-6 520 8", c=K, k=17) + yol("M0 0C60-22 150-30 250-14C340 0 420 6 520 0M0 0C60 22 150 30 250 14C340-0 420-6 520 8", c="#aab4bc", k=10) + el(0, 0, 14, renk="#6b7782", k=3.5), 90, 780, 1, -3)
    s += golge(800, 806, 150) + cokgen([(690, 720), (910, 720), (944, 800), (660, 800)], "#ffffff", k=4) + cokgen([(660, 800), (944, 800), (944, 812), (660, 812)], "#d5dce1", k=3.5) + g(dik(0, -9, 118, 18, "#aab4bc", 7, k=3.5) + yol("M118-9H140Q176-8 196 9H118z", "#eef3f6", k=3) + "".join(cizgi(a, -5, a, 5, K, 2) for a in range(16, 90, 12)), 704, 764, 1, -4)
    s += el(1150, 712, 128, 58, "#000", "none", 0, .12, 'transform="translate(6,12)"') + el(1140, 712, 128, 58, "#fbfaf4", k=3.5) + el(1156, 702, 128, 58, "#ffffff", k=3.5) + yol("M1030 698L1282 706M1172 645L1140 759", c="#b9c4c8", k=3) + g(yol("M0 0L74-92Q112-70 122-24z", "#fffef8", k=3.5) + yol("M0 0L96-70M0 0L112-46", c="#c5ced1", k=2.5), 1240, 800, 1, 6)
    s += el(1500, 716, 92, 78, "#000", "none", 0, .13) + dik(1482, 584, 26, 26, "#8b98a4", 4, k=4) + g(dik(-9, -112, 18, 22, "#8b98a4", 3, k=3.5), 1495, 696, 1, 42) + el(1495, 696, 90, renk="#d9483b", k=5) + el(1495, 696, 70, renk="#ffffff", k=4) + "".join(cizgi(1495 + 58 * math.sin(a), 696 - 58 * math.cos(a), 1495 + 66 * math.sin(a), 696 - 66 * math.cos(a), K, 3.5) for a in (i * math.pi / 6 for i in range(12))) + cizgi(1495, 696, 1495, 648, K, 5) + el(1495, 696, 7, renk="#d9483b", k=2.5)
    return W, H, s
R["P51"] = f()

# ---- P59 klor, brom, iyot
def f():
    W, H = 1650, 780; s = masa(W, H, 640, "#e3e7ea", "#dbe7ec") + "".join(cizgi(0, a, W, a, "#cddce2", 3) for a in range(80, 640, 110)) + "".join(cizgi(a, 0, a, 640, "#cddce2", 3) for a in range(60, W, 150))
    # 1 klor
    x = 275; d, u = grad("#e3eda0", "#c9da5c"); s += golge(x, 644, 120) + d + dik(x - 100, 130, 200, 508, u, 16, c="none", k=0, op=.88) + yol(f"M{x-70} 220q40-26 70 0t66 0M{x-74} 360q40-26 70 0t66 0M{x-66} 500q40-26 70 0t66 0", c="#eef5c0", k=8, op=.7) + dik(x - 100, 126, 200, 514, "none", 16, k=5) + dik(x - 118, 116, 236, 16, "#eaf3f8", 5, k=4) + dik(x - 126, 98, 252, 20, "#cfe0e8", 6, k=4) + cizgi(x - 78, 160, x - 78, 600, "#fff", 11, op=.7)
    # 2 brom ampulü
    x = 825; p = f"M{x-17} 190V300C{x-22} 326 {x-86} 334 {x-86} 388V560Q{x-86} 612 {x} 612Q{x+86} 612 {x+86} 560V388C{x+86} 334 {x+22} 326 {x+17} 300V190Q{x} 168 {x-17} 190z"; c = _id(); d, u = grad("#e9b27a", "#cf7434")
    s += golge(x, 644, 130) + dik(x - 116, 600, 232, 40, "#b57b49", 6, k=4.5) + d + f'<clipPath id="{c}"><path d="{p}"/></clipPath>' + yol(p, "#e4f0f5", "none", 0, .8) + f'<g clip-path="url(#{c})">' + dik(x - 90, 312, 180, 200, u, c="none", k=0, op=.85) + yol(f"M{x-70} 420q34-22 60 0t60 0M{x-66} 462q34-22 60 0t60 0", c="#f0c79c", k=6, op=.6) + dik(x - 90, 486, 180, 140, "#7a1f12", c="none", k=0) + el(x, 486, 86, 10, "#9c3320", "#c46a50", 2.5) + "</g>" + yol(p, k=5) + cizgi(x - 66, 400, x - 66, 566, "#fff", 9, op=.6) + dik(x - 116, 596, 232, 20, "#c98f5a", 5, k=4.5)
    # 3 iyot
    x = 1375; d, u = grad("#f1e8f7", "#d4b6e6"); s += golge(x, 644, 130) + d + dik(x - 112, 366, 224, 270, u, 30, c="none", k=0, op=.9) + yol(f"M{x-66} 470q32-22 60 0t60 0M{x-58} 530q32-22 60 0t60 0", c="#c79fe0", k=7, op=.6) + kristal(x, 628, 1.45, 3) + yol(f"M{x-52} 330V346C{x-56} 366 {x-112} 362 {x-112} 402V606Q{x-112} 638 {x-80} 638H{x+80}Q{x+112} 638 {x+112} 606V402C{x+112} 362 {x+56} 366 {x+52} 346V330", k=5) + yol(f"M{x-62} 332H{x+62}M{x-40} 330L{x-46} 296H{x+46}L{x+40} 330z", "#cfe0e8", k=4.5) + el(x, 276, 36, 22, "#cfe0e8", k=4.5) + cizgi(x - 86, 420, x - 86, 570, "#fff", 10, op=.75)
    # ekran
    s += f'<rect x="40" y="44" width="1570" height="650" rx="10" fill="#bfe0ee" fill-opacity=".12" stroke="#5b7a8c" stroke-width="6"/>' + yol("M90 130L170 70M1460 120L1540 66M1460 170L1580 90", c="#fff", k=11, op=.7) + "".join(dik(a, 686, 170, 22, "#4a5560", 5, k=4) for a in (130, 1350))
    return W, H, s
R["P59"] = f()

# ---- P61 periyodik tabloya benzeyen apartman
def f():
    n, a, b = 18, 94, 112; W = n * a + 80; H = 920; x0, y0 = 40, 70; s = gok(W, H, 862, yer="#a9b2b7") + bulut(620, 110, .9) + bulut(1180, 150, .7) + gunes(890, 100, 42) + bulut(820, 330, .5)
    rk = ["#e2574c", "#f08a3c", "#f1b93a", "#d9d04a", "#a6c94f", "#6fb553", "#3f9a5f", "#3aa39a", "#48b8cf", "#4f95d6", "#4668b8", "#6a5bc0", "#9360bf", "#c062b8", "#e0709c", "#a86f4a", "#7d8a94", "#c9a13a"]
    dolu = [[0, 17], [0, 1] + list(range(12, 18)), [0, 1] + list(range(12, 18))] + [list(range(18))] * 4
    for j, L in enumerate(dolu):
        y = y0 + j * b
        for i in L:
            x = x0 + i * a; s += dik(x, y, a, b, "#f7efe0", k=3) + dik(x + 20, y + 16, a - 40, 58, "#bfe3f5", 2, k=2.5) + cizgi(x + a/2, y + 16, x + a/2, y + 74, K, 2.5) + yol(f"M{x+24} {y+38}L{x+40} {y+20}", c="#fff", k=4) + dik(x + 8, y + 62, a - 16, 38, rk[i], 3, k=3) + "".join(cizgi(q, y + 69, q, y + 94, "#fff", 3, op=.55) for q in range(int(x) + 20, int(x + a) - 12, 13)) + dik(x + 5, y + 57, a - 10, 8, "#fffdf8", 2, k=2.5)
    # çatı/teras kenarları
    for i0, i1, j in ((0, 1, 0), (17, 18, 0), (1, 2, 1), (12, 17, 1), (2, 12, 3)):
        s += dik(x0 + i0 * a - (6 if i0 in (0,) else 0), y0 + j * b - 14, (i1 - i0) * a + 6 * ((i0 == 0) + (i1 == 18)), 15, "#a8553f", 2, k=3)
    # teras/avlu bitkileri
    s += "".join(saksi(q, y0 + 3 * b - 14, 54, 46) + fide(q, y0 + 3 * b - 56, 74, 2, yb=30, tohum=int(q)) for q in (290, 470, 650, 830, 1010, 1110))
    return W, H, s + agac(34, 864, 0.1)
R["P61"] = f()

# ---- P42 halojen + sodyum
def f():
    w, h, y = 560, 680, 600; L = []
    for i, (c1, c2, ko) in enumerate((("#e6efa6", "#ccdc62", "#f1f6cc"), ("#efb880", "#cf7c3a", "#f7d9b8"), ("#d9bfea", "#a877cc", "#ecdff5"))):
        s = masa(w, h, y, "#5c6a75", "#eef2f3") + dik(30, 24, 500, y - 24, "#f8fafb", 4, k=4, c="#a9b6be") + "".join(cizgi(32, a, 528, a, "#dde6ea", 3) for a in range(110, y, 90)) + dik(18, 10, 524, 22, "#aab4bc", 4, k=3.5) + dik(110, y - 14, 340, 16, "#b9a07a", 4, k=4) + golge(280, y - 12, 140)
        X, T, B, a = 280, 150, y - 16, 125; d, u = grad(c1, c2); s += d + dik(X - a, T, 2 * a, B - T, u, 18, c="none", k=0, op=.85) + yol(f"M{X-90} {T+90}q44-26 86 0t86 0M{X-86} {T+310}q44-26 86 0t86 0", c=ko, k=9, op=.6)
        # beyaz toz: duvarlarda ve dipte
        r = random.Random(5 + i); s += "".join(el(X + sg * (a - abs(r.gauss(0, 13)) - 6), r.randint(T + 50, B - 20), r.uniform(2.5, 6.5), renk="#ffffff", c="#b9c2c9", k=1) for sg in (-1, 1) for _ in range(62)) + yol(f"M{X-a+4} {B-20}Q{X-70} {B-38} {X-20} {B-22}T{X+a-4} {B-24}V{B-14}Q{X+a-6} {B-3} {X+a-18} {B-3}H{X-a+18}Q{X-a+6} {B-3} {X-a+4} {B-14}z", "#ffffff", "#b9c2c9", 2.5)
        if i == 2: s += kristal(X, B - 6, 1.05, 4)
        # kaşık + yanan sodyum
        s += el(X, 372, 92, 92, "#ffd24a", "none", 0, .28) + el(X, 372, 62, 62, "#ffe88a", "none", 0, .5)
        s += cizgi(X + 34, 60, X + 34, 392, K, 11) + cizgi(X + 34, 60, X + 34, 392, "#8b98a4", 6) + yol(f"M{X+34} 62Q{X+34} 40 {X+58} 40", c=K, k=11) + yol(f"M{X+34} 62Q{X+34} 40 {X+58} 40", c="#8b98a4", k=6)
        s += yol(f"M{X-12} 288C{X+8} 322 {X+30} 340 {X+22} 382Q{X} 398 {X-28} 382C{X-40} 346 {X-18} 326 {X-12} 288z", "#ff9d2e", "none", 0) + yol(f"M{X-6} 322C{X+8} 344 {X+14} 356 {X+10} 384H{X-18}C{X-26} 360 {X-10} 346 {X-6} 322z", "#fff3b8", "none", 0) + el(X - 4, 388, 24, 11, "#ffcf6b", k=3) + yol(f"M{X-42} 388H{X+36}Q{X+34} 424 {X-3} 424T{X-42} 388z", "#7b8791", k=4)
        s += yol(f"M{X-a} {T}V{B-18}Q{X-a} {B} {X-a+18} {B}H{X+a-18}Q{X+a} {B} {X+a} {B-18}V{T}", k=5) + dik(X - a - 14, T - 8, 2 * a + 28, 14, "#eaf3f8", 5, k=4) + dik(X - a - 8, T - 24, 2 * a + 16, 17, "#cfd8dd", 5, k=4) + dik(X + 22, T - 34, 24, 14, "#4a5560", 3, k=3) + cizgi(X - a + 22, T + 34, X - a + 22, B - 70, "#fff", 9, op=.6)
        L.append(s)
    return paneller(L, w, h)
R["P42"] = f()
if __name__ == "__main__": bas(__file__, R)
