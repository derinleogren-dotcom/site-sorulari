"""FB.6.3.4 Hayvanlarda üreme, ikinci grup: P01 P05 P25 P29 P33 P41"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
Z = al("FB.6.3.4"); eg = Z.eg; R = {}
def dut(x, y, l, don=0):  # büyük dut yaprağı, dibi (x,y)
    P = [(0, 0), (-l * .3, -l * .04), (-l * .43, -l * .28), (-l * .38, -l * .56), (-l * .2, -l * .8), (0, -l), (l * .2, -l * .8), (l * .38, -l * .56), (l * .43, -l * .28), (l * .3, -l * .04)]
    s = eg(P, "#6cb45e", "#2f6b2a", 5) + yol(f"M0 {l*.18:.0f}V{-l*.92:.0f}" + "".join(f"M0 {-l*f:.0f}Q{t*l*.16:.0f} {-l*(f+.06):.0f} {t*l*.3:.0f} {-l*(f+.2):.0f}" for f in (.1, .3, .5) for t in (-1, 1)), c="#3f8a3a", k=4)
    return g(s, x, y, 1, don)
def ipekt(P, k, renk="#f7f3e6"):  # boğumlu beyaz tırtıl; P: noktalar
    B = Z._bez(P, False)
    q = []
    for a, b, c, d in B:
        for t in range(12):
            t /= 12; u = 1 - t; q.append(tuple(u**3 * a[i] + 3 * u * u * t * b[i] + 3 * u * t * t * c[i] + t**3 * d[i] for i in (0, 1)))
    n = 11; s = ""
    for i in range(n): x, y = q[int(i * (len(q) - 1) / (n - 1))]; s += el(round(x), round(y), k * (.8 if i in (0, n - 1) else 1), renk=renk, c="#8a8264", k=3.5)
    return s, q[-1]
def guve(x, y, b=1, don=0):
    s = "".join(f'<g transform="scale({t},1)">' + yol("M10-20C60-96 170-110 190-70C196-30 150 6 90 16C60 22 24 14 10 6z", "#f7f1e0", "#8a7d5c", 4) + yol("M20 0C60 10 120 20 128 50C120 84 60 76 16 40z", "#efe6cd", "#8a7d5c", 4) + yol("M40-40Q100-70 160-62M50-20Q110-30 160-30M60-2Q100-2 130-6", c="#c9bb94", k=3) + "".join(yol(f"M{10+i*7} {-70-i*9}l{8} {10}m-8-10l12 2", c="#6d5f40", k=2.5) for i in range(7)) + yol("M8-62Q34-120 66-134", c="#6d5f40", k=4) + '</g>' for t in (-1, 1))
    q = random.Random(2); return g(s + el(0, 30, 27, 58, "#fbf6e8", "#8a7d5c", 4) + "".join(yol(f"M-24 {y}Q0 {y+10} 24 {y}", c="#d9cca8", k=3.5) for y in (10, 28, 46, 64)) + el(0, -22, 32, 34, "#fffbf0", "#8a7d5c", 4) + "".join(yol(f"M{q.randint(-26,26)} {q.randint(-46,2)}q{q.randint(-5,5)} 8 {q.randint(-4,4)} 13", c="#cfc19a", k=2.5) for _ in range(26)) + el(0, -64, 20, 17, "#fffbf0", "#8a7d5c", 4) + "".join(el(t * 13, -66, 6, renk="#222", c="none", k=0) for t in (-1, 1)), x, y, b, don)
def pupa(x, y, b=1, don=0, renk=("#c98a4c", "#6b3f1c")): d, u = grad(renk[0], renk[1], "r"); return g(d + eg([(0, -84), (-30, -70), (-38, -30), (-34, 20), (-18, 62), (0, 88), (18, 62), (34, 20), (38, -30), (30, -70)], u, "#3a200e", 4) + "".join(yol(f"M{-34+i*4} {14+i*17}Q0 {26+i*17} {34-i*4} {14+i*17}", c="#3a200e", k=3) for i in range(4)) + yol("M-30-60Q-6-20-20 12M30-60Q6-20 20 12", c="#3a200e", k=3), x, y, b, don)
def p01():
    w, h = 460, 460; ZE = "#eef4e6"; z = lambda c=ZE: duvar(w, h, c)
    a = z("#f0ece0") + kn("M-10 90Q140 70 250 96T470 70", "#8a6242", 20, 4) + yp_(60, 90, 90, 62, 150, "#6cb45e") + yp_(400, 76, 90, 62, 200, "#6cb45e") + "".join(yol(f"M{x} 92Q{x+a*.4:.0f} 130 {230+a} 170", c="#d9d3bd", k=3) for x, a in ((160, -60), (200, -30), (250, 10), (300, 50), (330, 80)))
    d, u = grad("#ffffff", "#ddd5bd", "r"); q = random.Random(5); a += d + el(230, 266, 116, 152, u, "#9a906e", 5) + "".join(yol(f"M{q.randint(140,300)} {q.randint(150,380)}q{q.randint(-20,20)} {q.randint(10,30)} {q.randint(10,40)} {q.randint(20,50)}", c="#cfc6a8", k=2.5) for _ in range(34)) + el(230, 270, 72, 110, "#5b4a34", "#9a906e", 5) + pupa(230, 272, 1.06)
    b = z() + dut(230, 440, 420, 6); L = []; q = random.Random(9)
    for _ in range(900):
        x, y = q.uniform(150, 310), q.uniform(180, 330)
        if ((x - 230) / 80) ** 2 + ((y - 254) / 74) ** 2 < 1 and all(math.dist((x, y), p) > 29 for p in L): L.append((x, y))
        if len(L) == 20: break
    b += "".join(el(round(x), round(y), 13.5, renk="#f7ecb0", c="#9a8a4a", k=3) + el(round(x) - 4, round(y) - 4, 4, 3, "#fff", "none", 0) for x, y in L)
    c = z() + dut(230, 450, 230, -88) + dut(230, 450, 230, 88) + guve(230, 236, 1.06)
    e = z() + g(yol("M0 0C-130-10-190-130-160-240C-140-330-60-400 0-440C30-420 60-400 86-372Q52-352 66-318Q34-300 52-262Q26-240 50-206Q38-176 74-166Q84-130 124-132C110-60 60-4 0 0z", "#6cb45e", "#2f6b2a", 5) + yol("M0 70V-400M0-60Q-60-90-110-160M0-160Q-60-190-120-270M0-260Q-40-290-80-350M0-60Q50-80 80-110", c="#3f8a3a", k=4), 180, 440)
    sg, (X, Y) = ipekt([(420, 420), (400, 340), (350, 300), (300, 268), (262, 226), (258, 190)], 34); e += "".join(cizgi(x, y, x - 16, y + 12, "#8a8264", 7) for x, y in ((374, 350), (346, 326), (316, 304), (280, 272))) + sg + el(X - 6, Y - 12, 24, 22, "#e6dcc0", "#6d5f40", 4) + el(X - 14, Y - 18, 5, renk="#222", c="none", k=0) + yol(f"M{X-28} {Y-10}l-10 6l10 4", c="#6d5f40", k=4) + yol("M424 424q16 6 12 24", c="#8a8264", k=7)
    return paneller([a, b, c, e], w, h)
R["P01"] = p01()
def yavrukur(x, y, b=1, don=0): return g(Z.yavru(1, 26), x, y, b, don)
def p05():
    w, h = 860, 640; L = []
    for i in (0, 1):
        q = random.Random(4); s = gok(w, h, 330, "#bfe0f0", "#f7f1da", "#c9b27a") + gunes(760, 90, 44, 12) + yol("M0 330Q200 296 420 322T860 306V340H0z", "#b8c07a", "none", 0) + yol("M0 330H860V640H0z", "#a07a52", K, 4)
        s += yol("M60 330Q120 540 430 556Q740 540 800 330z", "#c9a878", "#6b4a2c", 5) + "".join(yol("M" + "L".join(f"{x+k_*f*24+q.randint(-6,6)} {y+k_*d_*13+q.randint(-6,6)}" for k_ in range(4)), c="#6b4a2c", k=4) for x, y, f, d_ in ((90, 346, 1, 2), (140, 350, 1, 2), (190, 346, 1, 2.6), (770, 346, -1, 2), (720, 350, -1, 2), (670, 346, -1, 2.6), (120, 400, 1, 1.6), (740, 400, -1, 1.6))) + "".join(yol(f"M{x} 334l{a} {b}l{a} {-b+6}", c="#6b4a2c", k=4) for x, a, b in ((30, 14, 40), (820, -14, 40), (10, 10, 90)))
        s += yol("M176 440Q260 548 430 552Q600 548 684 440z", "#7fc0e4", "#3f7ba0", 4) + yol("M200 440H660", c="#d8f0fb", k=5) + "".join(yol(f"M{x} 330q-6-40-26-60M{x} 330q0-46 10-70M{x} 330q10-30 30-44", c="#9a8f4a", k=5) for x in (24, 836))
        if i == 0:
            for x, y, d_ in ((270, 468, 4), (390, 462, -6), (510, 470, 8), (330, 508, -4), (450, 506, 6), (560, 500, -8)): s += g(Z.iribas(.54) + "".join(yol(f"M4 {4+j*3}q{8+j*2} {8+j*3} {5+j*5} {17+j*2}m-4-7l8 1", c="#d9534a", k=3) for j in range(3)) + "".join(yol(f"M4 {-6-j*3}q{8+j*2} {-7-j*3} {5+j*5} {-15-j*2}m-4 7l8-1", c="#d9534a", k=3) for j in range(3)), x, y, 1, d_)
        else: s += yavrukur(330, 496, .52, 70) + yavrukur(500, 500, .52, -64) + yavrukur(148, 398, .56, 46) + yavrukur(712, 398, .56, -46)
        L.append(s)
    return paneller(L, w, h)
R["P05"] = p05()
def kbg(w, h, sg_, r): return el(w - 52, h - 50, 40, renk="#ffffff", c=K, k=3) + sem(sg_, w - 52, h - 50, 26)
def kumyuva(w, h, z, X, Y, n=13, t=5):
    q = random.Random(t); s = gok(w, h, z - 60, "#8ec9ee", "#e6f4fb", "#4fa3d0") + "".join(yol(f"M{x} {z-30+(x%3)*7}q14-7 28 0t28 0", c="#cfeaf7", k=3) for x in range(10, w, 110)) + yol(f"M0 {z}Q{w*.3:.0f} {z-20} {w*.6:.0f} {z-4}T{w} {z-14}V{h}H0z", "#ecd8a8", "#b99a5c", 4) + "".join(el(q.randint(0, w), q.randint(z + 12, h), q.uniform(1.5, 4), renk=q.choice(["#cfb47c", "#fff3d0", "#b99a5c"]), c="none", k=0) for _ in range(int(w * (h - z) / 900)))
    s += yol(f"M{X-44} {z-8}Q{X-40} {Y-50} {X-96} {Y-20}Q{X-130} {Y+70} {X} {Y+84}Q{X+130} {Y+70} {X+96} {Y-20}Q{X+40} {Y-50} {X+44} {z-8}z", "#c9a868", "#8a6a34", 4) + yol(f"M{X-70} {z-6}Q{X} {z-40} {X+70} {z-6}Q{X} {z+18} {X-70} {z-6}z", "#e0c88f", "#b99a5c", 3)
    for i in range(n):
        r_, c = divmod(i, 5); s += el(X - 80 + c * 40 + (r_ % 2) * 20 - (0 if c < 4 or r_ % 2 == 0 else 200), Y + 58 - r_ * 33, 20, renk="#fffdf8", c="#8a8474", k=3) if not (r_ % 2 and c == 4) else ""
    return s
def p25():
    w, h = 820, 560
    a = dik(0, 0, w, h, "#a9d8ea", c="none", k=0) + yol("M0 40Q200 26 400 42T820 36V560H0z", "#6fb7d6", "#4d8fb8", 3) + "".join(kn(f"M{x} 570Q{x+t*30} {380} {x-t*10} {y}", "#4f9440", 7, 2.2) + "".join(yp_(x + t * 10 * f, y + (560 - y) * f, 60, 18, s_ * 60, "#6cb45e", damar=False) for f in (.15, .35, .55, .75) for s_ in (-1, 1)) for x, t, y in ((80, 1, 150), (170, -1, 230), (650, 1, 170), (740, -1, 110))) + yol("M0 520Q200 496 420 522T820 510V560H0z", "#8a6f4c", "#5b4428", 3) + g(Z.yumurtalar(1.55, False, 20, 3), 410, 270)
    b = gok(w, h, 700, "#bfe3f5", "#eef8ee") + "".join(yp_(x, y, 120, 70, d_, c) for x, y, d_, c in ((120, 120, 30, "#6cb45e"), (200, 80, -40, "#5fa653"), (700, 130, -30, "#6cb45e"), (620, 60, 40, "#5fa653"), (90, 300, 100, "#5fa653"), (740, 320, -100, "#6cb45e"), (300, 60, 20, "#6cb45e"), (520, 50, -10, "#5fa653")))
    b += yol("M350 560Q372 480 330 420Q220 330 90 210L120 180Q290 300 380 380Q430 410 470 380Q560 280 700 150L732 178Q600 320 510 430Q470 490 490 560z", "#8a6242", K, 5); q = random.Random(3)
    b += el(420, 330, 196, 82, "#6b4a2c", K, 5) + el(420, 312, 150, 50, "#4a3220", "none", 0) + "".join(g(el(0, 0, 40, 30, "#8fcbe0", "#3f6f86", 4) + "".join(el(q.randint(-28, 28), q.randint(-20, 20), q.uniform(2, 4), renk="#5b4634", c="none", k=0) for _ in range(12)) + el(-12, -12, 9, 5, "#fff", "none", 0, .7), x, y, 1, d_) for x, y, d_ in ((350, 304, -20), (430, 290, 14), (494, 308, -10), (420, 330, 6)))
    b += yol("M226 326Q240 424 420 430T614 326Q600 366 420 372T226 326z", "#a87a4c", K, 4) + "".join(yol(f"M{420+190*math.cos(t):.0f} {334+74*math.sin(t):.0f}q{q.randint(-60,60)} {q.randint(-6,22)} {q.randint(-90,90)} {q.randint(-10,26)}", c=q.choice(["#d9b27c", "#6b4a2c", "#8fa04c", "#c79a6c"]), k=5) for t in (j * math.pi / 34 for j in range(1, 34)))
    c = kumyuva(w, h, 250, 410, 400, 14)
    d = dik(0, 0, w, h, "#dfeec9", c="none", k=0) + yol("M-20-20H700Q800 160 700 330Q560 520 300 500Q80 480-20 380z", "#9fc7a0", "#4a7a58", 6) + yol("M-20 200Q360 180 740 170M160 196Q240 100 330-10M300 190Q400 90 520 0M450 184Q560 110 650 60M200 194Q300 320 340 490M340 190Q470 300 540 420M500 184Q600 240 700 300", c="#dfeed6", k=9)
    L = []; q = random.Random(12)
    for _ in range(2000):
        x, y = q.uniform(330, 520), q.uniform(200, 330)
        if ((x - 425) / 95) ** 2 + ((y - 268) / 66) ** 2 < 1 and all(math.hypot((x - p[0]), (y - p[1]) * .72) > 26 for p in L): L.append((x, y))
        if len(L) == 22: break
    d += "".join(el(round(x), round(y), 11, 17, "#f7d24c", "#a07a12", 3) + "".join(cizgi(round(x) + t * 5, round(y) - 11, round(x) + t * 5, round(y) + 11, "#a07a12", 1.8) for t in (-1, 0, 1)) for x, y in sorted(L, key=lambda p: p[1]))
    return paneller([a + kbg(w, h, "yildiz", 0), b + kbg(w, h, "ucgen", 0), c + kbg(w, h, "daire", 0), d + kbg(w, h, "kare", 0)], w, h, satir=2)
R["P25"] = p25()
def cekirge(x, y, b=1, kanat=True):
    G, k_ = "#7fb84a", "#35521c"; s = kn("M-10-46L-30-10L-46 0", G, 8, 2.8, k_) + kn("M50-46L70-12L86 0", G, 8, 2.8, k_)
    s += eg([(110, -84), (132, -70), (126, -44), (70, -34), (-40, -30), (-130, -34), (-166, -44), (-130, -58), (-40, -72), (60, -82)], G, k_, 4) + "".join(yol(f"M{x_} -68Q{x_-8}-50 {x_} -33", c=k_, k=3) for x_ in (-120, -92, -64, -36, -8))
    if kanat: s += yol("M62-84Q-60-108-196-62Q-206-52-190-46Q-60-56 56-58z", "#a9d06a", k_, 4) + yol("M50-76Q-60-92-186-56M50-68Q-60-76-180-52M-20-88V-62M-80-84V-58M-130-74V-54", c="#5b7f2c", k=2.5)
    s += yol("M44-88Q84-104 112-82Q104-44 60-40Q34-58 44-88z", "#8fc75a", k_, 4) + eg([(104, -96), (134, -108), (156, -86), (152, -50), (132, -34), (110, -50)], "#8fc75a", k_, 4) + el(134, -86, 11, 14, "#5b3b16", k_, 3) + el(131, -91, 3.5, 4.5, "#fff", "none", 0) + yol("M146-104Q200-150 262-150M140-106Q180-164 236-182", c=k_, k=4) + yol("M150-46l-10 10", c=k_, k=4)
    return g(s + yol("M10-40Q-50-140-112-150Q-120-140-108-130Q-60-90-8-34z", "#8fc75a", k_, 4) + "".join(yol(f"M{-20-i*18} {-62-i*18}l-14 2", c=k_, k=2.5) for i in range(4)) + kn("M-112-142L-150 0L-190 2", G, 9, 2.8, k_) + "".join(cizgi(-118 - i * 8, -118 + i * 28, -130 - i * 8, -116 + i * 28, k_, 2.5) for i in range(4)), x, y, b)
def kelebek(x, y, b=1, don=0, A=("#f28a2c", "#f7c52c"), k_="#2b1a10"):
    beyaz = A[0] == "#ffffff"; s = "".join(f'<g transform="scale({t},1)">' + yol("M10-10C40-110 150-160 196-120C216-80 170-20 90 0C50 8 20 4 10-10z", A[0], k_, 5) + yol("M12 6C60 0 140 20 140 70C130 120 70 130 40 90C20 60 10 30 12 6z", A[1], k_, 5) + (yol("M150-136Q200-124 196-96Q176-110 150-136z", "#4a4a4a", "none", 0) + el(110, -70, 11, renk="#4a4a4a", c="none", k=0) if beyaz else "".join(el(a, c, r, renk=co, c=k_, k=3) for a, c, r, co in ((150, -100, 17, "#3f86d0"), (110, -70, 12, "#fff"), (100, 70, 15, "#d9443a"))) + yol("M20-14Q90-50 176-120M20-8Q90-20 160-50M20 16Q70 40 100 100", c=k_, k=3)) + yol("M4-60Q20-110 50-126", c=k_, k=4) + el(52, -128, 6, renk=k_, c="none", k=0) + '</g>' for t in (-1, 1)); return g(s + el(0, 16, 11, 62, "#4a3426", k_, 3) + el(0, -40, 13, 22, "#4a3426", k_, 3) + el(0, -62, 12, renk="#4a3426", c=k_, k=3), x, y, b, don)
def tirt(x, y, b=1, n=11, renk=("#8fc75a", "#5fa043"), cizgili=True):
    s = ""; 
    for i in range(n): X = -150 + i * 28; Y = -26 - 14 * math.sin(i * .75) * (1 if 1 < i < n - 1 else .3); s += "".join(cizgi(X + t, Y + 14, X + t, Y + 30, "#35642a", 6) for t in (-5, 5) if i in (1, 4, 5, 6, 7, 9)) + el(X, round(Y), 22, 24, renk[0], "#35642a", 3.5) + (yol(f"M{X-6} {Y-21:.0f}Q{X-1} {Y:.0f} {X-6} {Y+21:.0f}M{X+7} {Y-21:.0f}Q{X+12} {Y:.0f} {X+7} {Y+21:.0f}", c="#2f4a1c", k=4) if cizgili else yol(f"M{X-12} {Y-6:.0f}h20", c="#f0e38a", k=4))
    X, Y = -150 + n * 28, -30; return g(s + el(X, Y, 22, 23, "#e0a03c", "#5b3b16", 3.5) + el(X + 9, Y - 5, 5, renk="#222", c="none", k=0) + yol(f"M{X+4} {Y-20}q6-14 16-16M{X-4} {Y-21}q0-14 8-20", c="#5b3b16", k=3.5), x, y, b)
def p29():
    W, H = 1700, 1000; s = duvar(W, H, "#fbfaf3") + "".join(dik(20, y, W - 40, 460, c, 14, "#b9c4a8", 3) for y, c in ((24, "#eef5e2"), (516, "#f7f0e0"))) + cizgi(20, 500, W - 20, 500, "#7b8791", 4)
    s += "".join(golge(x, y, r) + kn(f"M{x-r} {y+6}H{x+r}", "#8a6242", 9, 3) for x, y, r in ((330, 366, 170), (1230, 400, 330), (330, 850, 230)))
    s += cekirge(330, 366, .72, False) + cekirge(1230, 400, 1.42) + tirt(320, 846, 1.12) + kelebek(1240, 760, 1.35, 8)
    return W, H, s + "".join(ok(620, y, 830, y, "#5b6b52", 14) for y in (260, 750))
R["P29"] = p29()
def caretta(b=1, don=0, yavru=False, kol=0):
    """Yandan yüzen deniz kaplumbağası, sola bakar; kabuk ~300."""
    KA, KB, D = ("#b5653a", "#d98f5a", "#5b2c14") if not yavru else ("#6b5a4c", "#8a7663", "#33281f"); TN, TD = ("#e6c08a", "#8a5f2c") if not yavru else ("#8a7a68", "#4a3d30")
    s = yol("M150 10Q196 30 214 66Q176 70 132 40z", TN, D, 4.5) + yol("M96 50Q110 100 84 124Q66 96 60 50z", TN, D, 4.5)
    s += yol("M-140-6Q-170-50-214-52Q-262-44-262-12Q-258 12-232 14Q-190 26-140 26z", TN, D, 4.5) + yol("M-262-10l-12 8l14 8M-256 4Q-236 6-222-2", c=D, k=4) + el(-232, -26, 8, 9, "#222", "none", 0) + el(-235, -29, 2.6, 3, "#fff", "none", 0) + "".join(el(a, c, 9, 6, TD, "none", 0, .6) for a, c in ((-196, -32), (-176, -10), (-206, -10)))
    s += yol("M-150 24Q-60 70 60 62Q140 56 172 20Q0 46-150 24z", "#f3dfae", D, 4.5) + yol("M-156 26C-150-70-60-116 20-108C110-100 160-40 176 22Q20 52-156 26z", KA, D, 5) + yol("M-104-40L-60-84L10-90L20-30L-50-22zM10-90L84-74L104-20L20-30zM84-74L140-28L104-20zM-104-40L-50-22L-60 32M-140-8L-104-40M20-30V38M104-20L110 32", KB, D, 4)
    s += g(yol("M0 0Q-60 30-104 104Q-108 130-86 128Q-20 90 40 14z", TN, D, 4.5) + "".join(el(-30 - i * 18, 40 + i * 24, 13, 8, TD, "none", 0, .6) for i in range(3)), -80, 26, 1, kol)
    return g(s, 0, 0, b, don)
def cust(x, y, b=1, don=0):  # kumda yürüyen yavru, üstten; başı -y
    s = "".join(yol(f"M{t*20}-22Q{t*56}-50 {t*78}-26Q{t*60}-14 {t*26}-2z", "#5b4c40", "#2b2019", 3) + yol(f"M{t*18} 26Q{t*38} 34 {t*42} 54Q{t*24} 52 {t*8} 38z", "#5b4c40", "#2b2019", 3) for t in (-1, 1)) + el(0, -48, 15, 18, "#6b5a4c", "#2b2019", 3) + "".join(el(t * 8, -54, 3.5, renk="#111", c="none", k=0) for t in (-1, 1)); return g(s + yol("M0-40C-34-36-42 0-24 34Q0 58 24 34C42 0 34-36 0-40z", "#7d6a58", "#2b2019", 3.5) + yol("M0-36V46M-28-10L-10-16L-10 18L-26 22M28-10L10-16L10 18L26 22M-10-16L0-24L10-16M-10 18L0 28L10 18", c="#2b2019", k=2.5), x, y, b, don)
def p33():
    w, h = 460, 560; su_ = lambda a="#7fcbe6", b="#1f6f9f": (lambda d, u: d + dik(0, 0, w, h, u, c="none", k=0) + "".join(yol(f"M{x} 0L{x-90} {h}H{x-20}L{x+40} 0z", "#fff", "none", 0, .1) for x in (150, 300, 440)))(*grad(a, b)); q = random.Random(4)
    a = dik(0, 0, w, h, "#ecd8a8", c="none", k=0) + yol("M0 0H460V120Q380 96 300 126T140 120T0 140z", "#4fa3d0", "none", 0) + yol("M0 140Q70 104 140 120T300 126T460 120V146Q380 122 300 152T140 146T0 166z", "#fff", "none", 0, .9) + "".join(el(q.randint(0, w), q.randint(170, h), q.uniform(1.5, 4), renk=q.choice(["#cfb47c", "#fff3d0", "#b99a5c"]), c="none", k=0) for _ in range(260))
    for x, y, d_ in ((110, 236, 8), (300, 220, -6), (210, 330, 4), (380, 350, -10), (90, 440, 12), (290, 470, -4)): a += "".join(yol(f"M{x-14+t*28} {y+62+i*20}l{(-1)**i*7} 8", c="#b99a5c", k=4) for i in range(4) for t in (0, 1)) + cust(x, y, .82, d_)
    b = su_() + g(caretta(.86, -8), 256, 270) + "".join(el(x, y, r, renk="none", c="#fff", k=2.5, op=.7) for x, y, r in ((60, 190, 7), (44, 160, 5), (70, 140, 4))) + yol("M0 530Q120 500 240 524T460 512V560H0z", "#d9c48a", "none", 0)
    c = kumyuva(w, h, 200, 230, 380, 14)
    yos = lambda x, y, b_: g("".join(yol(f"M0 0Q{a_*.5:.0f} {c_*.6:.0f} {a_} {c_}", c="#8a7a2c", k=6) + "".join(yp_(a_ * f, c_ * f, 30, 13, d_, "#b8a03c", "#6b5a1c", False) for f, d_ in ((.4, 40), (.7, -40), (1, 0))) + el(a_ * .55, c_ * .55, 7, renk="#d9c25a", c="#6b5a1c", k=2) for a_, c_ in ((-90, 20), (-50, 60), (0, 80), (54, 56), (96, 14), (-20, -20), (40, -24))), x, y, b_)
    e = su_("#a9e0f0", "#3f94bf") + yos(120, 90, 1) + yos(340, 70, 1.05) + yos(400, 400, .8) + g(caretta(.46, 6), 236, 300) + yos(80, 430, .8) + "".join(yol(f"M{x} 14q18-8 36 0t36 0", c="#fff", k=4, op=.8) for x in (20, 180, 330))
    return paneller([a, b, c, e], w, h)
R["P33"] = p33()
def p41():
    W, H = 1840, 1040; s = gok(W, H, 760, "#bfe3f5", "#f3f9ec", "#8cbf6a") + dik(0, 470, W, 300, "#d9c0a0", c="none", k=0) + "".join(dik(x, 460, 78, 300, "#e6cfae", 3, "#a8875c", 3) for x in range(-10, W, 86)) + toprak(0, 850, W, H, 3, "#7a5438") + yol("M0 850Q300 834 700 850T1840 846V870H0z", "#8cbf6a", "none", 0) + "".join(ot(x, 862, 26, 4, "#5f9e48", x) for x in range(10, W, 58))
    # lahana
    X, Y = 460, 850; 
    s += "".join(g(yol("M0 0C-90-40-150-170-110-270C-80-330 70-340 110-270C150-170 90-40 0 0z", c, "#3f6b4a", 5) + yol("M0-6V-290M0-90L-70-170M0-90L70-170M0-170L-64-240M0-170L64-240", c="#dfeed6", k=6), X, Y, b_, d_) for d_, b_, c in ((-74, 1.12, "#8fb98a"), (74, 1.12, "#8fb98a"), (-42, 1.16, "#9fc79a"), (42, 1.16, "#9fc79a")))
    s += el(X, Y - 150, 140, 136, "#c3dfb0", "#3f6b4a", 5) + yol(f"M{X-10} {Y-20}Q{X-60} {Y-170} {X-10} {Y-280}M{X+110} {Y-90}Q{X+20} {Y-160} {X-10} {Y-280}M{X-120} {Y-100}Q{X-70} {Y-200} {X-10} {Y-280}", c="#7fa87a", k=5)
    # ısırılmış delikler, tırtıllar (sağ yaprak)
    s += "".join(yol(leke(x, y, a, b, i, 9, .18), "#6f9a86", "#3f6b4a", 4) for i, (x, y, a, b) in enumerate(((700, 640, 32, 24), (760, 730, 28, 22), (650, 720, 20, 16)))) + g(tirt(0, 0, .5, 11, cizgili=False), 690, 700, 1, 28) + g(tirt(0, 0, .46, 11, cizgili=False), 742, 800, 1, 10)
    # kıvrılmış sol yaprağın alt yüzünde yumurtalar
    s += yol("M250 700Q130 640 70 700Q60 790 150 830Q250 820 250 700z", "#c9dfb8", "#3f6b4a", 5) + yol("M240 716Q160 720 84 730M190 720l-30 70M150 724l-26-46", c="#8fb08a", k=5) + "".join(el(134 + (i % 5) * 15 + (i // 5 % 2) * 7, 744 + i // 5 * 20, 6, 10, "#f7d24c", "#a07a12", 2.5) for i in range(15))
    # çalı + dal + pupa
    s += "".join(el(x, y, a, b, c, "#2f6b2a", 4) for x, y, a, b, c in ((980, 780, 110, 84, "#5b9a4b"), (1150, 790, 110, 76, "#4f9440"), (1070, 730, 110, 90, "#6cb45e"))) + kn("M1070 700Q1080 560 1040 430M1062 560Q1130 500 1220 480", "#8a6242", 12, 3) + yol("M1180 488V508", c="#5b4a2a", k=5) + pupa(1180, 584, .86, 0, ("#a8b06a", "#6b5a2c"))
    # çiçekler + kelebek
    for x, h_ in ((1400, 250), (1490, 330), (1590, 270), (1690, 340), (1770, 230)): s += kn(f"M{x} 860V{860-h_}", "#6fa84e", 8, 2.5) + yp_(x, 800, 80, 28, 60, "#5fa653") + yp_(x, 780, 80, 28, -60, "#5fa653") + cic(x, 860 - h_, 58, "#9a5bc4", 9, "#f2c53d", w=.4)
    s += g(kelebek(0, 0, .82, 0, ("#ffffff", "#f7f7ee")), 1560, 400, 1, -28) + yol("M1534 352Q1500 380 1500 440T1490 524", c="#2b1a10", k=5)
    return W, H, s + isaret("yildiz", 70, 540, 150, 756, b=34, renk="#3b4654") + isaret("ucgen", 860, 480, 716, 694, b=34, renk="#3b4654") + isaret("daire", 1300, 340, 1190, 566, b=32, renk="#3b4654") + isaret("kare", 1770, 200, 1640, 380, b=32, renk="#3b4654")
R["P41"] = p41()
bas(__file__, R)
