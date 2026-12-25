"""FB.5.1.2 Ay, ikinci grup: P01 P07 P15 P18 P19 P37 P38 P39"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
A = al("FB.5.1.2"); ayyuzu = A.ayyuzu; R = {}
def p01():
    w, h = 800, 440; L = []; TAB = "M-190 6C-196-58-130-78-70-66C-10-54 30-44 80-62C140-82 196-56 196 0C196 58 140 82 80 62C30 46-10 54-70 66C-130 78-184 64-190 6z"
    def zemin(c, n, ks, t):
        q = random.Random(t); return dik(0, 0, w, h, c, c="none", k=0) + bulanik("".join(el(q.randint(0, w), q.randint(0, h), q.randint(60, 150), q.randint(16, 34), q.choice(ks), "none", 0, .5) for _ in range(12)), 14) + "".join(el(q.randint(0, w), q.randint(0, h), round(q.uniform(1, 3.4), 1), renk=q.choice(ks), c="none", k=0, op=.9) for _ in range(n))
    def ay_iz():
        s = zemin("#b4babf", 420, ["#8d949b", "#d3d8dc", "#787f86"], 3) + "".join(tas_(x, y, a, a * .7, i, "#9aa1a7") for i, (x, y, a) in enumerate(((90, 90, 20), (690, 80, 14), (720, 350, 24), (140, 370, 12))))
        ic = "".join(dik(-190 + i * 32, -90, 17, 180, "#6b7279", 3, "none", 0) + cizgi(-172 + i * 32, -90, -172 + i * 32, 90, "#dfe3e6", 4) for i in range(13))
        return s + g(yol(TAB, "#e3e7ea", "none", 0, 1, 'transform="translate(-5,-6) scale(1.05)"') + yol(TAB, "#8f969d", "#565e66", 4) + kirpyol(TAB, ic) + yol(TAB, "none", "#565e66", 5), 400, 225, 1.25, -12)
    def kum(sil):
        s = zemin("#e8cc8e", 520, ["#c9a55f", "#f6e2b4", "#b8924c"], 5)
        ic = "".join(yol(f"M{-200+i*26}-90l22 45-22 45 22 45-22 45", c="#a57c3a", k=9) + yol(f"M{-192+i*26}-90l22 45-22 45 22 45-22 45", c="#f4dfae", k=3) for i in range(17)) + el(-120, 0, 30, 34, "#c39a52", "#a57c3a", 5) + el(116, 0, 36, 30, "#c39a52", "#a57c3a", 5)
        iz = yol(TAB, "#f8e8c0", "none", 0, 1, 'transform="translate(-5,-6) scale(1.05)"') + yol(TAB, "#cfa862", "#8f6a2c", 4) + kirpyol(TAB, ic) + yol(TAB, "none", "#8f6a2c", 5)
        if not sil: return s + g(iz, 400, 225, 1.25, -12)
        s += bulanik(g(yol(TAB, "#cfa862", "none", 0, .75), 400, 225, 1.2, -12), 15) + "".join(yol(f"M-20 {y}q60-26 130-4t140 2t150-8t150 4t150-6t140 6", c=c, k=k_, op=.8) for y, c, k_ in [(40 + i * 58, "#c9a55f", 6) for i in range(8)] + [(33 + i * 58, "#fbeecb", 5) for i in range(8)])
        q = random.Random(8); return s + "".join(el(q.gauss(400, 170), q.gauss(225, 70), q.uniform(1.5, 4), renk=q.choice(["#f6e2b4", "#b8924c"]), c="none", k=0) for _ in range(260))
    W, H, s = paneller([ay_iz(), ay_iz(), kum(0), kum(1)], w, h, 110, satir=2)
    return W, H, s + "".join(ok(816, y, 904, y, "#6b7782", 14) for y in (224, 224 + 550))
R["P01"] = p01()
def ayzemin(W, y, H, t=1, n=90): return dik(0, 0, W, H, "#0a0d14", c="none", k=0) + yildizlar(W, y, 60, t) + ayyuzu(W, y, H, t, n)
def p07():
    W, H = 1850, 800; s = ayzemin(W, 470, H, 3, 160)
    s += yerkrater(230, 600, 150, 46)
    s += yol("M640 474C700 520 560 560 600 610C640 670 560 720 470 800H730C770 720 800 670 760 610C720 560 790 520 700 474z", "#58b0e4", "#2f6f9e", 4) + yol("M650 520q26-8 50 0M640 600q30-10 60 0t50 0M620 680q40-12 80 0M570 750q40-10 90 0", c="#e3f5fd", k=5)
    s += yol("M880 560L950 430L1000 390L1040 310L1100 280L1150 340L1200 370L1250 460L1330 560Q1100 590 880 560z", "#9aa1a7", k=4) + yol("M1040 310L1070 400L1030 470L1060 555M1100 280L1140 420L1200 480L1210 558M950 430L980 500L960 556", c="#6b7279", k=3) + yol("M1100 280L1150 340L1200 370L1250 460L1330 560L1210 566L1200 480L1140 420z", "#6f767d", "none", 0, .6)
    s += bulut(1520, 200, 1.9, "#f4f8fa") + "".join(yol(f"M{1390+i*52+(j%2)*24} {290+j*56}q-9 16 0 22q9-6 0-22z", "#58b0e4", "#2f6f9e", 2) for i in range(5) for j in range(3)) 
    s += isaret("yildiz", 230, 420, 230, 552, b=32) + isaret("daire", 520, 420, 640, 560, b=32) + isaret("ucgen", 900, 280, 1010, 380, b=32) + isaret("kare", 1290, 110, 1385, 190, b=32)
    # kamera ve klaket
    s += g(golge(0, 2, 90) + "".join(cizgi(0, -200, x, 0, K, 14) + cizgi(0, -200, x, 0, "#6b7782", 8) for x in (-80, 6, 84)) + dik(-70, -300, 150, 96, "#3b4856", 10, k=4) + dik(-120, -284, 52, 60, "#2f3b4a", 5, k=4) + el(-120, -254, 14, 34, "#8fb9d6", K, 4) + el(-24, -334, 38, renk="#56616c", k=4) + el(54, -334, 38, renk="#56616c", k=4) + el(-24, -334, 10, renk="#c6cfd6") + el(54, -334, 10, renk="#c6cfd6"), 1690, 780)
    s += g(dik(-90, -110, 180, 110, "#2f3b4a", 4, k=4) + g(dik(0, -30, 180, 26, "#f4f7f9", 2, k=3) + "".join(cokgen([(8 + i * 46, -30), (30 + i * 46, -30), (18 + i * 46, -4), (-4 + i * 46, -4)], "#2f3b4a", "none", 0) for i in range(4)), -90, -106, 1, -14) + "".join(cizgi(-70, y, 70, y, "#aab4bc", 3) for y in (-78, -50, -24)), 1450, 770)
    return W, H, s
R["P07"] = p07()
def p15():
    w, h = 800, 760; L = []
    def arac(ay_):
        s = "".join(kn(f"M{t*70}-40L{t*(130 if ay_ else 96)} {70 if ay_ else 30}", "#aab4bc", 10) + dik(t * (130 if ay_ else 96) - 26, 66 if ay_ else 26, 52, 12, "#d9b25a", 4) for t in (-1, 1))
        d, u = grad("#ffe08a", "#c98f2a", "x", "#f1c04a"); s += d + yol("M-100-110H100L112-20H-112z", u, k=4) + "".join(yol(f"M{x}-108l10 40-12 46", c="#a9731c", k=2.5) for x in (-60, -20, 30, 70)) + yol("M-70-110L-44-190H44L70-110z", "#e9eef2", k=4) + el(0, -148, 22, renk="#5fa3d0", k=4) + cizgi(56, -160, 96, -178, K, 5) + yol("M80-196q30 0 34 34z", "#c6cfd6", k=3.5)
        return s + yol("M-26-20H26L40 24H-40z", "#56616c", k=4)
    for par in (1, 0):
        s = ayzemin(w, 600, h, 5, 80) + yerkrater(140, 690, 86, 22) + yerkrater(640, 660, 60, 15) + yerkrater(430, 726, 40, 10); X, Y = 400, 470
        if par:
            s += "".join(cizgi(X + a, 226, X + b, Y - 186, "#dfe5ea", 2.5) for a, b in ((-236, -30), (-120, -14), (0, 0), (120, 14), (236, 30)))
            p = "M160 230C160 20 640 20 640 230Q600 202 560 230Q520 202 480 230Q440 202 400 230Q360 202 320 230Q280 202 240 230Q200 202 160 230z"
            s += yol(p, "#f7fafc", k=5) + kirpyol(p, yol("M400 40C250 60 230 140 240 240H320C320 140 350 70 400 40zM400 40C550 60 570 140 560 240H480C480 140 450 70 400 40z", "#d63a2f", "#8a1f18", 3) + yol("M400 40C170 50 150 140 160 240M400 40C630 50 650 140 640 240M400 40V232", c="#8a1f18", k=3)) + yol(p, k=5)
        else: s += bulanik(yol("M360 490C330 580 380 640 400 690C420 640 470 580 440 490z", "#ffb52e", "none", 0, .7), 12) + yol("M364 494C344 560 384 610 400 660C416 610 456 560 436 494z", "#ff8a1f", "none", 0) + yol("M378 494C368 540 390 580 400 610C410 580 432 540 422 494z", "#fff2a8", "none", 0)
        L.append(s + g(arac(not par), X, Y))
    return paneller(L, w, h)
R["P15"] = p15()
def p18():
    W, H = 1900, 820; Y = 650; d, u = grad("#141d38", "#2c3a5e"); s = d + dik(0, 0, W, Y, u, c="none", k=0) + yol(f"M0 {Y}V520Q200 440 420 510T900 500T1400 516T1900 490V{Y}z", "#1b2a3a", "none", 0) + dik(0, Y - 40, W, 50, "#2f4a35", c="none", k=0) + dik(0, Y, W, H - Y, "#3a4048", c="none", k=0) + cizgi(0, Y, W, Y, "#1a1f26", 4) + "".join(dik(40 + i * 250, 735, 130, 12, "#c9cdb8", 2, "none", 0) for i in range(8))
    hal = lambda x, y, r, c: (lambda i: f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity=".75"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' + el(x, y, r, renk=f"url(#{i})", c="none", k=0))(yid())
    # sokak lambası
    s += hal(220, 250, 210, "#ffe07a") + dik(110, 190, 14, 460, "#4a5560", 3, "#0d1118", 3) + kn("M117 200Q117 160 200 168", "#4a5560", 10, 3, "#0d1118") + yol("M176 190H264L286 230H154z", "#4a5560", "#0d1118", 4) + yol("M160 230H280Q276 268 220 270Q164 268 160 230z", "#fff3b0", "#c79a12", 3)
    # araba (sağ kenar) + ışık konisi
    s += f'<polygon points="1690,560 900,470 900,650 1690,590" fill="#fff2a8" opacity=".34"/>'
    # bisiklet, arkası sağda
    bx = 760; s += "".join(el(x, 578, 70, renk="none", c="#0d1118", k=13) + el(x, 578, 70, renk="none", c="#7b8791", k=5) + "".join(cizgi(x, 578, round(x + 66 * math.cos(a * .524)), round(578 + 66 * math.sin(a * .524)), "#8b98a4", 1.6) for a in range(12)) + el(x, 578, 8, renk="#c6cfd6") for x in (bx - 105, bx + 95))
    s += kn(f"M{bx+95} 578L{bx-10} 582L{bx+45} 470H{bx-70}L{bx-10} 582M{bx+95} 578L{bx+45} 470L{bx+38} 446M{bx-105} 578L{bx-66} 446", "#c94f4a", 9, 3, "#0d1118") + yol(f"M{bx+8} 440H{bx+66}Q{bx+72} 424 {bx+54} 424H{bx+20}z", "#2f3b4a", "#8b98a4", 2.5) + kn(f"M{bx-66} 446Q{bx-70} 424 {bx-100} 424Q{bx-126} 428 {bx-120} 446", "#aab4bc", 6, 3, "#0d1118") + el(bx - 10, 582, 17, renk="#8b98a4", k=3) + cizgi(bx - 10, 582, bx + 12, 616, "#aab4bc", 6)
    s += cizgi(bx + 95, 505, bx + 140, 508, "#8b98a4", 7) + hal(bx + 150, 508, 74, "#ff8a7a") + el(bx + 150, 508, 17, renk="#ff4a3a", c="#fff", k=4)
    # ateş böceği (otların içinde)
    fx = 1190; s += "".join(ot(fx + dx, 652, h_, 5, "#4d7a48", dx) for dx, h_ in ((-70, 60), (-36, 74), (0, 58), (40, 76), (78, 54)))
    s += hal(fx + 24, 540, 64, "#d8ff6a") + g(el(0, 0, 26, 12, "#3b2f2a", "#0d1118", 2.5) + el(-26, 0, 11, 10, "#c2553a", "#0d1118", 2.5) + el(24, 2, 15, 11, "#e6ff6a", "#8aa82a", 2.5) + yol("M-6-10Q10-44 40-34Q30-12 6-8z", "#cfe0ea", "#8b98a4", 2, .8) + yol("M-34-4q-14-12-22-8M-34 2q-14-2-20 6", c="#0d1118", k=2.5), fx, 538)
    # mum feneri, taş duvar üstünde
    mx = 1470; s += "".join(dik(mx - 110 + (i * 74) - (37 if j % 2 else 0), 560 + j * 30, 72, 29, ("#6b7078", "#7a8088", "#5f656d")[(i + j) % 3], 6, "#2a2f36", 2) for j in range(3) for i in range(3 + j % 2)) + hal(mx, 470, 150, "#ffc45a")
    s += dik(mx - 50, 546, 100, 14, "#4a5560", 3, "#0d1118", 3) + dik(mx - 42, 420, 84, 126, "#ffe9b0", 2, "#0d1118", 4, .55) + dik(mx - 15, 490, 30, 56, "#fbf4e2", 2, "#8a7a5a", 2) + alev(mx, 488, 48, False) + yol(f"M{mx-52} 420L{mx-18} 384H{mx+18}L{mx+52} 420z", "#4a5560", "#0d1118", 3) + el(mx, 370, 16, renk="none", c="#8b98a4", k=5) + cizgi(mx - 42, 484, mx + 42, 484, "#0d1118", 2, op=.4)
    s += yol("M1690 650V520Q1700 494 1760 490L1810 420H1910V650z", "#3f6fa8", "#0d1118", 5) + yol("M1784 490L1822 434H1910V490z", "#8fb0c9", "#0d1118", 4) + el(1700, 574, 18, 26, "#fffbe0", "#c79a12", 4) + el(1830, 650, 56, renk="#1a1f26", c="#0d1118", k=5) + el(1830, 650, 26, renk="#aab4bc") + hal(1700, 574, 80, "#fff2a8")
    for m, x, y in (("yildiz", 220, 90), ("ucgen", bx + 150, 330), ("daire", fx, 400), ("kare", mx, 280)): s += el(x, y, 40, renk="#fff", k=3) + sem(m, x, y, 25)
    return W, H, s
R["P18"] = p18()
def p19():
    w, h = 430, 480; L = []; Y = 372
    def zem(i): return duvar(w, h, "#2c3947") + yol("M215-40L20 372H410z", "#fff7d6", "none", 0, .13) + golge(215, 470, 150, .3) + yol("M70 392H360L380 470H50z", "#aab4bc", k=4) + dik(58, 372, 314, 24, "#d3dae0", 4, k=4)
    a = golge(215, 372, 130, .3) + yol("M84 366L70 300L96 190L170 130L280 122L352 190L364 300L344 366Q214 376 84 366z", "#d9c49a", k=5) + yol("M344 366L364 300L352 190L326 210L334 300L318 368z", "#b89f70", "none", 0, .8)
    a += g(yol("M0 96C-64 70-72-30 0-108C72-30 64 70 0 96z", "#b08a50", "#7a5a2a", 4) + yol("M0 122V-100M0 66L-40 34M0 66L40 34M0 26L-48-10M0 26L48-10M0-16L-40-46M0-16L40-46M0-54L-22-72M0-54L22-72", c="#7a5a2a", k=4), 208, 250, .98, 16)
    b = golge(215, 372, 120, .3); d, u = grad("#d8dde0", "#8f999f", "r"); e = "M215 122C320 122 352 230 346 290C338 350 280 372 212 372C140 372 92 344 86 286C82 220 112 122 215 122z"
    b += d + yol(e, u, k=5) + kirpyol(e, yol("M86 330C60 200 110 120 190 116C160 170 190 200 150 230C176 270 130 290 150 330C140 360 110 370 86 330z", "#6f9e4a", "#4f7a34", 3) + "".join(el(random.Random(i).randint(90, 165), random.Random(i + 50).randint(135, 345), 7, 5, "#8dbb60", "none", 0) for i in range(34))) + yol(e, k=5) + yol("M250 156Q306 180 314 240", c="#fff", k=11, op=.6)
    c = golge(215, 372, 130, .3); P = [(80, 366), (66, 290), (110, 210), (134, 150), (212, 120), (262, 140), (330, 172), (366, 262), (340, 364)]; c += cokgen(P, "#5b636b", k=5) + cokgen([(212, 120), (262, 140), (330, 172), (366, 262), (340, 364), (270, 300), (250, 210)], "#424a52", K, 3) + cokgen([(66, 290), (110, 210), (134, 150), (212, 120), (250, 210), (170, 240)], "#747d86", K, 3)
    q = random.Random(9); G = []
    while len(G) < 34:
        x, y, r = q.uniform(92, 335), q.uniform(150, 350), q.uniform(5, 13)
        if (abs(x - 215) / 150 + max(0, 240 - y) / 130) < .92 and all(math.hypot(x - m, y - n) > r + o + 5 for m, n, o in G): G.append((x, y, r))
    c += "".join(el(round(x), round(y), round(r, 1), round(r * .85, 1), "#262c33", "#9aa3ab", 2.5) for x, y, r in G)
    e = "M76 366C56 300 84 200 140 160C200 120 290 130 338 190C376 240 372 320 350 366Q214 378 76 366z"; s4 = golge(215, 372, 130, .3) + yol(e, "#e8e0cc", k=5) + yol("M350 366C372 320 376 240 338 190C340 260 340 320 318 368z", "#c9bd9f", "none", 0, .8)
    tarak = g("".join(yol(f"M0 30L{math.sin(math.radians(t))*46:.0f} {30-math.cos(math.radians(t))*66:.0f}", c="#a9643f", k=3.5) for t in range(-60, 61, 20)), 0, 0); ta = yol("M0 34C-30 28-56-4-44-26Q-30-46 0-46Q30-46 44-26C56-4 30 28 0 34zM-14 36H14L10 24H-10z", "#e9a57f", "#8a4a2a", 3.5) + tarak
    sal = yol("M-40 20C-46-20-10-46 18-34C44-22 40 16 12 20C-8 22-14 2 2-4C14-8 18 4 10 8", "#d9b98a", "#7a5a34", 4) + yol("M-40 20C-30 34 0 34 12 20", "#c9a26a", "#7a5a34", 4)
    s4 += g(ta, 152, 236, 1.02, -14) + g(sal, 262, 214, .95, 20) + g(ta, 272, 316, .82, 24) + g(sal, 146, 326, .68, -30) + g(ta, 210, 160, .4, 60)
    return paneller([zem(i) + o for i, o in enumerate((a, b, c, s4))], w, h)
R["P19"] = p19()
def domates(x, y, h, t=1):
    s = kn(f"M{x} {y}Q{x-8} {y-h/2} {x} {y-h}", "#5f9a45", 6, 2)
    for i in range(5):
        yy = y - h * (.22 + i * .17)
        for k_ in (-1, 1): s += yaprak(x, yy, 52 - i * 4, k_ * (62 - i * 5), "#5fae4b") + yaprak(x + k_ * 22, yy - 9, 34 - i * 3, k_ * 100, "#6fbb58")
    return s + "".join(el(x + a, y - h * b, 13, renk=c, k=3) + el(x + a - 4, y - h * b - 4, 3, renk="#fff", c="none", k=0) for a, b, c in ((-20, .3, "#d63a2f"), (22, .46, "#e5533d"), (-18, .62, "#f28a2c")))
def p37():
    W, H = 1800, 880; Y = 640; s = ayzemin(W, 560, H, 8, 150) + yerkrater(140, 640, 90, 22) + yerkrater(1640, 610, 70, 16) + yerkrater(1500, 840, 110, 26) + yerkrater(260, 830, 80, 18)
    cx, r = 760, 470; yb = 740; d = f"M{cx-r} {yb}V{yb-130}A{r} {r} 0 0 1 {cx+r} {yb-130}V{yb}z"; r2 = r - 30; di = f"M{cx-r2} {yb}V{yb-130}A{r2} {r2} 0 0 1 {cx+r2} {yb-130}V{yb}z"
    s += golge(cx, yb + 6, r) + yol(d, "#cfe6f2", k=6, op=.5) + yol(d, k=6) + yol(di, "#e9f6fb", K, 4)
    s += kirpyol(di, dik(cx - r2, yb - 40, 2 * r2, 60, "#c6cfd6", c="none", k=0) + cizgi(cx - r2, yb - 40, cx + r2, yb - 40, K, 3))
    for x0 in (cx - 170, cx + 60): s += "".join(domates(x0 + a, yb - 88, 190, a) for a in (0, 86, 172)) + yol(f"M{x0-46} {yb-92}H{x0+218}L{x0+206} {yb-28}H{x0-34}z", "#9a6a43", k=4) + yol(f"M{x0-40} {yb-92}Q{x0+86} {yb-112} {x0+212} {yb-92}z", "#5d4433", k=3)
    # hava tankı (sol), hortum içeri üflüyor
    s += kn(f"M{cx-330} {yb-262}V{yb-300}H{cx-250}", "#aab4bc", 9, 3) + "".join(yol(f"M{cx-240} {yb-300+t*16}q18-9 34 0t34 0", c="#7fb3d3", k=4) for t in (-1, 0, 1)) + dik(cx - 366, yb - 250, 72, 214, "#eef3f6", 30, k=4.5) + dik(cx - 366, yb - 180, 72, 34, "#5fa3d0", 0, k=3) + dik(cx - 344, yb - 268, 28, 20, "#6b7782", 4)
    # su deposu + hortum
    s += dik(cx + 312, yb - 220, 92, 184, "#4d9fd6", 12, k=4.5) + g(yol("M0-24C12-6 18 2 18 12A18 18 0 0 1-18 12C-18 2-12-6 0-24z", "#fff", "#2f6f9e", 3), cx + 358, yb - 128) + cizgi(cx + 326, yb - 196, cx + 326, yb - 62, "#fff", 6, op=.6) + kn(f"M{cx+312} {yb-190}Q{cx+290} {yb-190} {cx+290} {yb-130}", "#3f7f45", 8, 3) + "".join(yol(f"M{cx+290-i*7} {yb-122+i*9}q-7 12 0 16q7-4 0-16z", "#58b0e4", "#2f6f9e", 1.5) for i in range(3))
    # ısıtıcı
    s += dik(cx - 268, yb - 112, 60, 76, "#e9edf0", 8, k=4) + "".join(cizgi(cx - 256, yb - 98 + i * 15, cx - 220, yb - 98 + i * 15, "#ff5a2a", 7) for i in range(4)) + "".join(yol(f"M{cx-256+i*18} {yb-124}q-8-12 0-22t0-22", c="#f28a2c", k=4) for i in range(3))
    # hava kilidi
    s += yol(f"M{cx+r-14} {yb}V{yb-150}Q{cx+r+44} {yb-190} {cx+r+104} {yb-150}V{yb}z", "#aab4bc", k=5) + dik(cx + r + 26, yb - 132, 56, 128, "#6b7782", 10, k=4) + el(cx + r + 54, yb - 96, 16, renk="#cfe6f2", k=3) + el(cx + r + 72, yb - 56, 5, renk="#fff")
    s += yol(f"M{cx-330} {yb-300}A{r2-60} {r2-60} 0 0 1 {cx-120} {yb-500}", c="#fff", k=14, op=.85)
    # dışarıdaki kuru bitki
    x, y = 1560, 760; s += saksi(x, y, 130, 100) + kn(f"M{x} {y-100}Q{x-4} {y-170} {x+36} {y-190}Q{x+80} {y-196} {x+92} {y-130}", "#8a6238", 7, 2) + "".join(g(yol("M0 0C16 8 18 34 4 52C-8 36-10 12 0 0z", "#a9793f", "#6b4a22", 2.5) + yol("M0 4Q6 26 4 46", c="#6b4a22", k=1.8), x + a, y - b, .95, c) for a, b, c in ((14, 178, 34), (40, 190, 12), (60, 192, -14), (80, 176, 20), (92, 140, -6), (4, 146, 60))) + g(yol("M0 0C16 8 18 34 4 52C-8 36-10 12 0 0z", "#8a6238", "#6b4a22", 2.5), x + 96, y - 12, .9, 74)
    return W, H, s
R["P37"] = p37()
def p38():
    w, h, r = 800, 760, 330; X, Y = 400, 380; L = []
    for uzak in (0, 1):
        d, u = kureg("#e6e8ea", "#b7bcc1", "#d3d7da"); s = dik(0, 0, w, h, "#0a0d14", c="none", k=0) + d + el(X, Y, r, renk=u, c="none", k=0); q = random.Random(11 + uzak)
        if not uzak:
            M = [(-.42, -.42, .3, .25), (-.52, -.05, .27, .34), (.1, -.5, .24, .19), (.32, -.22, .22, .2), (.62, -.16, .13, .16), (-.2, .22, .2, .15), (-.52, .36, .15, .14), (.5, .08, .16, .13), (-.1, -.3, .24, .12)]
            ic = "".join(yol(leke(X + a * r, Y + b * r, c * r, e * r, i + 3, 12, .13), "#7b838b", "none", 0) for i, (a, b, c, e) in enumerate(M)) + "".join(yol(leke(X + a * r, Y + b * r, c * r * .6, e * r * .6, i + 30, 10, .2), "#6b737b", "none", 0, .6) for i, (a, b, c, e) in enumerate(M))
            ic += "".join(cizgi(X + 30 + 26 * math.cos(t), Y + 225 + 26 * math.sin(t), X + 30 + L_ * math.cos(t), Y + 225 + L_ * math.sin(t), "#f7f9fa", 5, op=.75) for t, L_ in ((i * .45, q.randint(70, 180)) for i in range(14))) + krt(X, Y, r, .09, .68, .07 * r, "#aab0b6", "#ffffff", "#6b737b")
            ic += "".join(krt(X, Y, r, a, b, c * r) for a, b, c in ((.3, .5, .05), (.5, .5, .035), (-.25, .62, .04), (.62, .34, .04), (.2, .28, .03), (-.05, .08, .03), (.8, .1, .03), (-.3, -.1, .025), (.42, .72, .03), (-.12, .84, .03)))
        else:
            ic = "".join(yol(leke(X + a * r, Y + b * r, c * r, e * r, i, 10, .15), "#7b838b", "none", 0) for i, (a, b, c, e) in enumerate(((-.3, -.55, .1, .06), (.46, .4, .08, .05)))); G = [(-.3, -.55, .11), (.46, .4, .1)]
            for lim, n in ((.12, 14), (.075, 40), (.045, 110), (.024, 190)):
                for _ in range(n * 6):
                    t, m = q.uniform(0, 6.283), math.sqrt(q.random()) * .95; a, b, c = m * math.cos(t), m * math.sin(t), lim * q.uniform(.75, 1.2)
                    if n > 0 and all(math.hypot(a - x, b - y) > c + z for x, y, z in G) and m + c < 1: G.append((a, b, c)); n -= 1
            ic += "".join(krt(X, Y, r, a, b, c * r) for a, b, c in G[2:])
        L.append(s + kirpdaire(X, Y, r, ic + hacim(X, Y, r, .3)) + el(X, Y, r, renk="none", c="#2f3b4a", k=3))
    return paneller(L, w, h)
R["P38"] = p38()
def p39():
    W, H = 1600, 880; s = ayzemin(W, 620, H, 12, 160) + yerkrater(240, 720, 130, 32) + yerkrater(1390, 690, 90, 20) + yerkrater(1260, 830, 70, 18); x = 560
    d, u = grad("#ffa94a", "#e0701a", "x", "#f58a2a")
    s += golge(x, 784, 60, .4) + dik(x - 9, 130, 18, 654, "#dfe5ea", 4, k=4) + cizgi(x - 3, 140, x - 3, 776, "#fff", 4)
    s += d + yol(f"M{x+9} 176H{x+560}C{x+556} 280 {x+568} 380 {x+556} 520C{x+500} 536 {x+470} 508 {x+410} 520S{x+300} 538 {x+240} 520S{x+100} 506 {x+9} 520z", u, k=5) + "".join(yol(f"M{x+a} 210Q{x+a+b} 350 {x+a} 510", c="#b9560f", k=5, op=.55) for a, b in ((110, 18), (210, -14), (330, 16), (440, -18), (520, 8))) + "".join(yol(f"M{x+a+14} 214Q{x+a+b+14} 350 {x+a+14} 506", c="#ffd29a", k=5, op=.6) for a, b in ((110, 18), (210, -14), (330, 16), (440, -18)))
    s += yol(f"M{x+9} 150H{x+560}V190H{x+9}z", "#f58a2a", k=4) + cizgi(x + 14, 186, x + 556, 186, "#b9560f", 3, "10 8")
    s += dik(x - 14, 152, 640, 15, "#dfe5ea", 7, k=4) + cizgi(x + 4, 157, x + 616, 157, "#fff", 4) + "".join(dik(x + a, 146, 34, 27, "#f58a2a", 5, k=3) for a in (90, 240, 390, 520)) + dik(x - 18, 140, 36, 40, "#8b98a4", 6, k=4) + el(x, 126, 13, renk="#c6cfd6", k=4)
    tab = yol("M-44 2C-46-14-30-19-16-15C0-11 8-11 20-15C36-19 46-12 46 0C46 14 34 19 20 15C8 11 0 11-16 15C-32 19-43 16-44 2z", "#8a9198", "#565e66", 3) + "".join(cizgi(-34 + i * 11, -12, -34 + i * 11, 12, "#d3d8dc", 3) for i in range(7))
    s += "".join(g(tab, a, b, c, d_) for a, b, c, d_ in ((420, 760, .95, -20), (470, 830, 1.05, 10), (650, 836, 1.05, -8), (720, 760, .9, 24), (830, 812, 1, 4), (930, 760, .85, -12), (340, 822, 1, -30)))
    return W, H, s
R["P39"] = p39()
bas(__file__, R)
