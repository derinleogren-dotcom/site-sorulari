"""FB.6.1.1 Gezegenler ve gök cisimleri, ikinci grup: P23 P27 P31 P34 P56 P65"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def gg(W, H, a, b, orta=None): d, u = grad(a, b, orta=orta); return d + dik(0, 0, W, H, u, c="none", k=0)
def dag(W, y, h, renk, t=1, n=7, k=0, H=None):
    q = random.Random(t); a = [(i * W / n, y - q.uniform(.35, 1) * h) for i in range(n + 1)]; return yol(f"M0 {H or y+400}L" + "L".join(f"{x:.0f} {v:.0f}" for x, v in a) + f"L{W} {H or y+400}z", renk, K if k else "none", k)
def iz_(x1, y1, x2, y2, k=20):  # iki ucu incelen ışık izi
    a = math.degrees(math.atan2(y2 - y1, x2 - x1)); L = math.hypot(x2 - x1, y2 - y1); p = lambda m: f"M0 0Q{L*.5:.0f} {-m} {L:.0f} 0Q{L*.5:.0f} {m} 0 0z"
    return g(bulanik(yol(p(k * 1.9), "#ff9a3c", "none", 0, .75), 7) + yol(p(k), "#ffd27a", "none", 0) + yol(p(k * .55), "#ffffff", "none", 0), x1, y1, 1, a)
def cam_(x, y, h, renk="#16223a"): return yol(f"M{x} {y-h}L{x+h*.26:.0f} {y-h*.55:.0f}H{x+h*.12:.0f}L{x+h*.34:.0f} {y-h*.12:.0f}H{x+h*.04:.0f}V{y}H{x-h*.04:.0f}V{y-h*.12:.0f}H{x-h*.34:.0f}L{x-h*.12:.0f} {y-h*.55:.0f}H{x-h*.26:.0f}z", renk, "none", 0)
def p23():
    W, H = 1760, 980; s = gg(W, H, "#0a1230", "#3a4a7c") + yildizlar(W, 560, 130, 6) + iz_(560, 90, 1090, 300, 26)
    s += dag(W, 640, 190, "#33426b", 3, 9) + dag(W, 690, 130, "#283658", 8, 12) + yol("M0 720Q400 660 900 700T1760 680V980H0z", "#1f2f45", "none", 0) + yol("M1180 700Q1100 740 1240 780T1140 880", c="#4b6590", k=16, op=.7) + "".join(cam_(x, y, h) for x, y, h in ((980, 760, 60), (1040, 780, 74), (1330, 760, 66), (1400, 790, 80), (1600, 770, 90), (1680, 800, 100)))
    s += yol("M0 790Q260 700 620 780T1100 980H0z", "#16243a", "#0d1626", 4)
    s += yol("M90 900L230 700L390 900z", "#e08a3c", "#1a1410", 5) + yol("M230 700L262 900H390z", "#c46f28", "#1a1410", 4) + yol("M170 900Q222 800 238 760L262 900z", "#ffd98a", "#1a1410", 4)
    s += g("".join(cizgi(0, -118, x, 60, "#8b98a4", 9) + cizgi(0, -118, x, 60, "#2f3b4a", 2) for x in (-58, 0, 58)) + g(dik(-110, -24, 210, 48, "#d9dee2", 6, k=4) + dik(100, -30, 26, 60, "#5f6b77", 4, k=4) + dik(-146, -14, 38, 28, "#5f6b77", 3, k=4), 0, -130, 1, -38), 830, 860)
    s += kisi("#4f8fc0", "#39455e", "#3a2a1e", arka=True, b=.62).join(['<g transform="translate(500,900)">', '</g>']) + kisi("#c9504b", "#4a3b5c", "#5a3a22", kiz=True, arka=True, sag=(70, -70), b=.56).join(['<g transform="translate(600,914)">', '</g>'])
    return W, H, s
R["P23"] = p23()
def kaya(x, y, a, b, t, r="#a4583a"): return yol(leke(x, y, a, b, t, 7, .24), r, "#5b2c1c", 3) + yol(f"M{x-a*.55:.0f} {y-b*.3:.0f}l{a*.5:.0f} {-b*.35:.0f}l{a*.45:.0f} {b*.25:.0f}", c="#e0a07c", k=4, op=.8)
def patates(x, y, r, t, don=0): return asteroid(x, y, r, t, ("#c3beb8", "#98918a", "#6d665f"), .7, 4, don, 2.5)
def tkr(x, y, r):  # keşif aracı tekerleği
    return el(x + 6, y + r * .9, r * 1.05, r * .2, "#4c2417", "none", 0, .4) + "".join(g(dik(-9, -r - 7, 18, 16, "#7d8790", 3, k=2.5), x, y, 1, a) for a in range(0, 360, 20)) + el(x, y, r, renk="#9aa4ad", k=5) + el(x, y, r * .78, renk="#c9d0d6", k=4) + "".join(yol(f"M{x} {y}Q{x+r*.5*math.cos(t+.5):.0f} {y+r*.5*math.sin(t+.5):.0f} {x+r*.76*math.cos(t):.0f} {y+r*.76*math.sin(t):.0f}", c="#5f6b77", k=6) for t in (i * math.pi / 3 for i in range(6))) + el(x, y, r * .2, renk="#5f6b77", k=4)
def p27():
    W, H = 1760, 960; q = random.Random(12); s = gg(W, H, "#c99a7c", "#f0d3b4", "#dcb193") + bulanik(el(1440, 420, 86, renk="#fff6e0", c="none", k=0, op=.6), 12) + el(1440, 420, 25, renk="#fffdf4", c="none", k=0)
    s += patates(470, 170, 44, 3, 20) + patates(1010, 100, 25, 8, -30)
    s += dag(W, 560, 130, "#c4805c", 5, 8) + yol("M0 540Q240 440 480 520T980 520T1440 500T1760 540V960H0z", "#b3623f", "#7a3a24", 3) + yol("M0 600Q600 560 1100 600T1760 590V960H0z", "#c26a43", "none", 0)
    s += el(1270, 690, 210, 50, "#d98a60", "#7a3a24", 4) + el(1270, 698, 176, 36, "#8a4329", "none", 0) + yol("M1110 700Q1270 750 1430 700Q1270 728 1110 700z", "#d08058", "none", 0)
    for i in range(70):
        y = 610 + (i / 70) ** 1.6 * 330; b = .3 + (y - 610) / 330; x = q.randint(0, W)
        if 1040 < x < 1500 and y < 770: continue
        s += kaya(x, y, 34 * b * q.uniform(.6, 1.3), 22 * b * q.uniform(.7, 1.2), i)
    # aracın ön gövdesi ve tekerleği (direk kamerasından)
    s += yol("M0 740L360 772L430 840L410 960H0z", "#e3e7ea", k=5) + yol("M0 776L320 804L356 960H0z", "#c4ccd3", k=4) + dik(50, 836, 190, 84, "#d9a441", 6, k=4) + yol("M66 852h158M66 872h158M66 892h158", c="#8a5a1f", k=4) + kn("M396 880L560 846", "#9aa4ad", 16, 4) + tkr(590, 852, 88)
    return W, H, s
R["P27"] = p27()
def p31():
    W, H = 1760, 960; q = random.Random(5); s = gg(W, H, "#e0a99a", "#f7d9c2") + patates(560, 150, 46, 3, 20) + patates(960, 110, 27, 8, -30)
    s += dag(W, 520, 170, "#c98263", 9, 8) + yol("M0 500Q400 440 900 490T1760 470V960H0z", "#c8643c", "#7a3a24", 3)
    s += el(320, 700, 250, 84, "#e08c60", "#7a3a24", 5) + el(320, 714, 204, 58, "#8a4329", "none", 0) + yol("M122 716Q320 806 518 716Q320 764 122 716z", "#d98a60", "none", 0)
    # nehir + ağaçlar (sağda)
    s += yol("M1330 486Q1290 560 1400 630T1270 800T1400 960H1760Q1560 860 1610 760T1500 600T1420 482z", "#4aa9df", "#1f6f9f", 5) + "".join(yol(f"M{x} {y}q24-12 48 0t48 0", c="#d8f0fb", k=5) for x, y in ((1420, 640), (1390, 760), (1450, 860), (1380, 560), (1520, 920)))
    s += agac(1240, 610, 170) + agac(1610, 600, 200, "#4f9047") + agac(1180, 860, 250, "#4f9047") + agac(1690, 830, 260)
    # iniş aracı
    X, Y = 800, 760; s += el(X, Y + 6, 200, 26, "#5b2c1c", "none", 0, .4) + "".join(kn(f"M{X+a*70} {Y-120}L{X+a*b_} {Y+c}", "#9aa4ad", 11, 3.5) + el(X + a * b_, Y + c + 4, 30, 10, "#7d8790", K, 3.5) for a, b_, c in ((-1, 110, -26), (1, 110, -26), (-1, 170, 0), (1, 170, 0)))
    s += yol(f"M{X-28} {Y-84}H{X+28}L{X+42} {Y-40}H{X-42}z", "#5f6b77", k=4) + yol(f"M{X-120} {Y-176}H{X+120}L{X+100} {Y-84}H{X-100}z", "#d9a441", k=5) + dik(X - 84, Y - 250, 168, 74, "#e6eaed", 10, k=5) + "".join(dik(X + t * 214 - 84, Y - 178, 168, 26, "#2f5fa8", 3, k=4) + "".join(cizgi(X + t * 214 - 84 + i * 34, Y - 178, X + t * 214 - 84 + i * 34, Y - 152, "#a9c6ee", 2.5) for i in range(1, 5)) for t in (-1, 1)) + cizgi(X, Y - 250, X, Y - 296, K, 6) + yol(f"M{X-46} {Y-330}Q{X} {Y-270} {X+46} {Y-330}z", "#fff", k=4)
    s += "".join(kaya(x, y, a, b, i) for i, (x, y, a, b) in enumerate(((620, 880, 44, 26), (90, 880, 60, 34), (980, 900, 50, 28), (1090, 560, 26, 16), (250, 560, 24, 14), (420, 900, 24, 16))))
    return W, H, s
R["P31"] = p31()
AR = ("#b08a68", "#8a6244", "#573a26")
def p34():
    w, h = 440, 440; L = []
    a = gg(w, h, "#1b2a5a", "#7f9fd0", "#3d568f") + yildizlar(w, 130, 12, 3) + yol("M0 400Q80 372 170 398T330 390T440 404V440H0z", "#2f4a45", "none", 0)
    a += g(bulanik(yol("M20-62Q-190-40-330 0Q-190 40 20 62z", "#ff8a2a", "none", 0, .8), 9) + yol("M16-52Q-150-30-280-6Q-190-6-150 6Q-220 14-250 24Q-120 36 16 52z", "#ffb347", "#d9601a", 3) + yol("M10-34Q-90-18-170 0Q-90 16 10 34z", "#fff0a8", "none", 0) + el(10, 0, 56, renk="#ffd27a", c="none", k=0, op=.6) + asteroid(14, 0, 42, 4, ("#ffb56b", "#c4622a", "#6d2f14"), .8, 4, 0, 3), 290, 220, 1, 35); L.append(a)
    q = random.Random(9); b = uzay(w, h, 5, 40); P = [(70, 70, 34), (190, 50, 22), (330, 80, 44), (410, 190, 26), (60, 200, 26), (90, 340, 46), (210, 390, 28), (330, 370, 38), (400, 300, 20), (330, 190, 14), (130, 270, 13), (250, 120, 12), (20, 280, 12), (270, 420, 10), (140, 140, 15)]
    b += "".join(asteroid(x, y, r, i + 2, ("#b9bec4", "#8b9199", "#585e66"), .75, 3 if r < 20 else 5, q.randint(0, 90), 2.5) for i, (x, y, r) in enumerate(P)) + asteroid(218, 232, 60, 4, AR, .8, 6, 0, 3); L.append(b)
    c = gg(w, h, "#a9d8f2", "#e6f5fb") + yol("M0 150Q120 110 240 146T440 130V440H0z", "#a9cf8a", "none", 0) + dik(0, 170, w, 270, "#8cbf6a", c="none", k=0) + "".join(ot(q.randint(0, w), q.randint(190, 440), 18, 3, "#5f9e48", i) for i in range(46)) + bulut(110, 60, .6)
    c += el(220, 300, 178, 84, "#b98a5c", "#6d4a2c", 4) + el(220, 306, 146, 62, "#8a6242", "none", 0) + yol("M76 312Q220 402 364 312Q220 366 76 312z", "#c79a6c", "none", 0) + "".join(el(x, y, a_, a_ * .6, "#a57a50", "#6d4a2c", 2) for x, y, a_ in ((60, 260, 9), (386, 256, 8), (400, 340, 10), (48, 350, 8), (300, 226, 7))) + el(222, 340, 34, 8, "#3a2618", "none", 0, .5) + asteroid(220, 324, 25, 4, ("#6d6058", "#463c36", "#26201c"), .8, 2, 0, 3); L.append(c)
    e = uzay(w, h, 11, 50) + dunya(470, 560, 330, 20, 10, k=3) + asteroid(150, 140, 50, 4, AR, .8, 6, 0, 3); L.append(e)
    return paneller(L, w, h)
R["P34"] = p34()
def ev_(x, y, b, gece): 
    return g(dik(0, -90, 150, 90, "#5b6385" if gece else "#f1e3c8", k=4) + yol("M-16-88L75-150L166-88z", "#5a3a4a" if gece else "#c0563f", k=4) + dik(58, -52, 32, 52, "#3a2f3a" if gece else "#8a5a36", k=3) + "".join(dik(t, -64, 28, 28, "#ffd66b" if gece else "#bfe0f0", k=3) for t in (16, 106)), x, y, b)
def p56():
    w, h = 860, 760; L = []
    for gc in (1, 0):
        q = random.Random(3); s = gg(w, h, "#0c1534", "#46568c") + yildizlar(w, 300, 60, 5) if gc else gg(w, h, "#8ec9ee", "#eaf6fb") + bulut(200, 90, .9) + bulut(640, 130, .7)
        s += yol("M0 380Q180 270 380 350T860 310V760H0z", "#2a3b5c" if gc else "#8fbb7e", k=3) + dik(0, 440, w, 320, "#2f4d45" if gc else "#96c873", c="none", k=0) + cizgi(0, 440, w, 440, K, 2)
        s += "".join(ot(q.randint(0, w), q.randint(480, h), 18, 3, "#24403a" if gc else "#69a650", i) for i in range(70)) + ev_(60, 452, .95, gc) + ev_(260, 440, .8, gc) + ev_(660, 448, .95, gc)
        if gc: s += g(bulanik(yol("M20-30Q-200-16-420 0Q-200 16 20 30z", "#ff9a3c", "none", 0, .75), 7) + yol("M12-18Q-180-8-380 0Q-180 8 12 18z", "#ffe09a", "none", 0) + el(8, 0, 34, renk="#ffcf6b", c="none", k=0, op=.6) + el(8, 0, 21, renk="#fffbe0", c="none", k=0), 520, 250, 1, 34)
        else:
            s += el(520, 610, 236, 78, "#b98a5c", "#6d4a2c", 5) + "".join(yol(leke(520 + 226 * math.cos(t), 610 + 72 * math.sin(t), 26, 14, i, 7, .2), "#a57a50", "#6d4a2c", 2.5) for i, t in enumerate(k_ * math.pi / 9 for k_ in range(18))) + el(520, 616, 192, 54, "#7a5438", "none", 0) + yol("M330 620Q520 706 710 620Q520 672 330 620z", "#c79a6c", "none", 0) + el(524, 652, 56, 11, "#2f2015", "none", 0, .5) + yol(leke(520, 632, 46, 30, 3, 10, .08), "#2f2b2c", "#121011", 3) + yol("M490 622Q508 606 540 610", c="#8f8a8c", k=5, op=.8)
            s += kisi("#c98a3c", "#4a3b2c", "#8b8f94", b=.6, bakis=1).join(['<g transform="translate(110,690)">', '</g>']) + kisi("#5b8f6a", "#5a4a6a", "#3a2a1e", kiz=True, etek=True, b=.58, bakis=1).join(['<g transform="translate(204,706)">', '</g>'])
        L.append(s)
    return paneller(L, w, h)
R["P56"] = p56()
def p65():
    W, H = 1700, 980; q = random.Random(6); s = uzay(W, H, 8, 130) + jupiter(1430, 190, 62, k=2.5)
    for i, (x, y, r) in enumerate(((180, 170, 70), (420, 90, 34), (620, 250, 46), (880, 110, 58), (1120, 260, 30), (1130, 90, 18), (300, 330, 26), (780, 330, 18), (1300, 380, 40), (1600, 370, 54), (60, 370, 20), (520, 370, 14), (1010, 200, 14), (1620, 90, 22))): s += asteroid(x, y, r, i + 3, bas=q.uniform(.6, .85), kn=3 if r < 25 else 6, don=q.randint(0, 180), k=2.5)
    d, u = grad("#c4beb7", "#6a635c"); s += d + yol(yum([(-60, 760), (90, 610), (330, 560), (520, 590), (760, 540), (1040, 560), (1290, 600), (1520, 660), (1690, 800), (1720, 1060), (-60, 1060)]), u, K, 5)
    s += "".join(el(x, y, a, a * .36, "#8b847d", "#59534e", 3) + yol(f"M{x-a*.8:.0f} {y+a*.05:.0f}Q{x} {y+a*.5:.0f} {x+a*.8:.0f} {y+a*.05:.0f}Q{x} {y+a*.22:.0f} {x-a*.8:.0f} {y+a*.05:.0f}z", "#d9d4cd", "none", 0) for x, y, a in ((220, 700, 90), (460, 830, 120), (1180, 700, 80), (1400, 820, 110), (1040, 900, 90), (150, 900, 70), (620, 660, 44), (1560, 930, 50), (760, 940, 40)))
    # robot
    X, Y = 830, 730; s += el(X, Y + 4, 190, 20, "#3a342f", "none", 0, .45) + dik(X - 150, Y - 62, 260, 62, "#4a5560", 31, k=5) + "".join(el(X - 118 + i * 49, Y - 31, 19, renk="#aab4bc", k=4) for i in range(5)) + dik(X - 128, Y - 150, 210, 90, "#e0a030", 10, k=5) + dik(X - 108, Y - 132, 74, 48, "#2f4a66", 6, k=4) + yol(f"M{X-128} {Y-82}H{X+82}", c="#8a5a1f", k=5)
    s += dik(X - 70, Y - 196, 12, 48, "#7d8790", k=3) + dik(X - 104, Y - 236, 82, 44, "#dfe5e9", 10, k=4) + el(X - 78, Y - 214, 12, renk="#3fa0d8", k=3) + el(X - 46, Y - 214, 12, renk="#3fa0d8", k=3)
    s += dik(X + 6, Y - 192, 70, 42, "#c4ccd3", 4, k=4) + "".join(tas_(X + 20 + i * 20, Y - 196 - (i % 2) * 8, 12, 9, i, "#8b847d") for i in range(3)) + kn(f"M{X+72} {Y-120}L{X+168} {Y-170}L{X+206} {Y-96}", "#c4ccd3", 16, 4) + el(X + 168, Y - 170, 14, renk="#5f6b77", k=4) + dik(X + 184, Y - 100, 44, 44, "#5f6b77", 5, k=4) + yol(f"M{X+192} {Y-56}H{X+220}L{X+206} {Y+22}z", "#aab4bc", k=4) + yol(f"M{X+194} {Y-44}L{X+218} {Y-36}M{X+197} {Y-28}L{X+216} {Y-20}M{X+200} {Y-10}L{X+212} {Y-4}", c=K, k=3)
    s += "".join(tas_(X + a, Y + b, r, r * .7, i, "#a49d95") for i, (a, b, r) in enumerate(((176, 20, 13), (240, 18, 15), (256, -6, 7), (164, -8, 6), (216, 34, 9))))
    return W, H, s
R["P65"] = p65()
bas(__file__, R)
