"""FB.6.1.1 Gezegenler"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gokcisim import *
R = {}
# ---- P01 planetaryum kubbesi
def p01():
    w, h, r = 440, 470, 100; L = []
    for i, c in enumerate((mars, saturn, jupiter, lambda x, y, r: merkur(x, y, r, 60))):
        d, u = grad("#31437a", "#0d1430", "r"); s = d + dik(0, 0, w, h, u, c="none", k=0) + "".join(el(220, 470, 90 * j, 100 * j, "none", "#5b6da6", 2, .35) for j in range(1, 6)) + "".join(yol(f"M220 -40Q{220+a*.55} 160 {220+a} 470", c="#5b6da6", k=2, op=.35) for a in (-420, -250, -110, 0, 110, 250, 420)) + yildizlar(w, 400, 40, i + 3)
        s += c(220, 205, r) + yol("M0 432Q220 398 440 432V470H0z", "#0a0f20", "#223058", 3) + "".join(yol(f"M{18+62*j} 470V446Q{18+62*j} 432 {40+62*j} 432Q{62+62*j} 432 {62+62*j} 446V470z", "#2a1a2e", "#51405a", 2) for j in range(7))
        L.append(s)
    return paneller(L, w, h)
R["P01"] = p01()
# ---- P08 sondalar
def sonda(x, y, b=1):
    """(x,y) ayakların tabanı."""
    s = "".join(ayna(a, 0) if j else a for j, a in enumerate([yol("M-44-70L-104-8M-30-60L-74-34", c=K, k=11) + yol("M-44-70L-104-8M-30-60L-74-34", c="#c3ccd3", k=6) + dik(-124, -10, 40, 10, "#6b7782", 4)] * 2)) + cizgi(-24, -56, -34, -12, K, 9) + cizgi(24, -56, 34, -12, K, 9)
    d, u = grad("#f6d978", "#b98528", "x", "#e3b24a"); s += d + yol("M-66-62H66L54-142H-54z", u, k=3.5) + cizgi(-60, -102, 60, -102, "#8a6420", 2.5) + dik(-24, -96, 48, 24, "#4a5560", 4) + el(0, -122, 11, renk="#8ec9ee") + yol("M-54-142Q0-196 54-142z", "#e6ebef", k=3.5)
    return g(s + cizgi(28, -160, 50, -204, K, 4) + el(51, -207, 6, renk="#d64545", k=2) + yol("M-52-176Q-26-154-8-186Q-34-206-52-176z", "#f4f7f9") + cizgi(-27, -178, -40, -200, K, 3), x, y, b)
def parasut(x, y, w=360, h=150):
    a = w / 2; n = 6; s = "".join(cizgi(x - a + w * i / n, y, x, y + 200, "#e8edf1", 3) + cizgi(x - a + w * i / n, y, x, y + 200, K, 1.4) for i in range(n + 1)); T = lambda t: x - a + w * t
    for i in range(n):
        x1, x2 = T(i / n), T((i + 1) / n); s += yol(f"M{x1} {y}C{x1} {y-h*.7} {x+(x1-x)*.35} {y-h} {x} {y-h}C{x+(x2-x)*.35} {y-h} {x2} {y-h*.7} {x2} {y}Q{(x1+x2)/2} {y+16} {x1} {y}z", "#e2574c" if i % 2 else "#fbfaf5", k=3)
    return s
def p08():
    w, h = 800, 780; d, u = grad("#c98a5e", "#f0cfa4"); q = random.Random(3)
    s = d + dik(0, 0, w, 430, u, c="none", k=0) + yol("M0 420L90 350L170 392L280 320L370 396L520 352L640 404L720 366L800 398V470H0z", "#b0653a") + yol("M0 440Q200 416 400 436T800 430V780H0z", "#c9753f") + "".join(yol(f"M{a} {b}q90-10 200 0t160 0", c="#a85c2e", k=3, op=.6) for a, b in ((30, 500), (460, 490), (160, 690), (500, 740)))
    s += yerkrater(655, 690, 104, 30, "#a85c2e", "#e3a06c", "#7a3d1a", "#b86a38", dis="#8f4a22")
    # serilmiş paraşüt (sondanın arkasında, yerde)
    s += el(600, 548, 190, 20, "#000", "none", 0, .16) + "".join(yol(f"M{a} 548Q{430+a*.1} 560 420 600", c="#f3ead6", k=2.5) for a in (440, 490, 540, 600)) + yol("M430 546Q450 508 500 514Q530 486 580 506Q640 480 680 512Q750 506 784 548Q700 566 610 554Q520 568 430 546z", "#fbfaf5") + yol("M500 514Q486 536 520 557Q556 560 566 553Q548 524 580 506Q530 486 500 514zM640 494Q624 526 650 554L710 558Q684 530 680 512Q664 496 640 494z", "#e2574c", k=2.5)
    for a, b, r_ in ((70, 540, 22), (150, 720, 34), (400, 740, 20), (520, 640, 16), (60, 660, 16), (760, 620, 14), (470, 710, 12)): s += golge(a + 4, b + r_ * .6, r_ * 1.2) + asteroid(a, b, r_, int(a), ("#d98f5e", "#a8623a", "#6f3a1c"), .7, 0, k=2.5)
    s += golge(270, 652, 190, .22) + sonda(270, 650, 1.45)
    z = dik(0, 0, w, h, "#f3e3c4", c="none", k=0)
    for t, c in ((52, "#e6cda3"), (130, "#f7ecd6"), (215, "#d9b588"), (300, "#efdcb8"), (385, "#cfa679"), (470, "#dcb98c"), (545, "#ac7c53"), (625, "#8a5d3c"), (705, "#6a452c")):
        f = q.uniform(0, 6); z += yol(yum([(-20 + 60 * i, t + 11 * math.sin(i * .9 + f) + 5 * math.sin(i * 2.1 + f)) for i in range(15)], False) + "V800H-20z", c, "none", 0)
    z += bulanik("".join(el(a, b, c, e, k_, "none", 0, .55) for a, b, c, e, k_ in ((120, 160, 150, 22, "#fffaf0"), (690, 330, 170, 24, "#fffaf0"), (120, 480, 190, 26, "#f3dfbd"), (680, 560, 190, 26, "#e0bd92"), (250, 690, 260, 30, "#573722"))), 14)
    z += parasut(400, 210, 400, 170) + sonda(400, 640, 1.45) + bulanik("".join(el(a, b, c, e, "#f7e8cf", "none", 0, .5) for a, b, c, e in ((190, 660, 200, 22), (640, 686, 190, 20))), 12)
    return paneller([s, z], w, h)
from gokcisim import _kusak
R["P08"] = p08()
# ---- P11 yer şekilleri
def cam(x, y, b=1): return g(yol("M-6 0V-26H6V0z", "#7a5535", K, 2) + yol("M-40-18L0-70L40-18z", "#3f7f45", K, 2.5) + yol("M-32-46L0-96L32-46z", "#4a9150", K, 2.5) + yol("M-22-76L0-118L22-76z", "#57a35c", K, 2.5), x, y, b)
def p11():
    w, h = 450, 500; sk = lambda a="#8ec9ee", b="#e6f4fb": (lambda d, u: d + dik(0, 0, w, 220, u, c="none", k=0))(*grad(a, b)); L = []; q = random.Random(7)
    # yanardağ
    s = sk() + bulut(80, 60, .5) + yol("M0 210Q110 180 230 206T450 196V500H0z", "#93b877") + yol("M18 392C110 330 150 220 186 116Q225 104 264 116C300 220 344 330 432 392Q330 440 225 440T18 392z", "#a08672", k=3.5) + yol("M264 116C300 220 344 330 432 392Q350 428 262 438C300 330 262 220 236 122z", "#7f6755", "none", 0)
    s += yol("M196 122C186 200 150 260 128 330Q112 372 84 398Q120 420 150 402Q172 350 186 300Q196 330 190 372Q206 396 226 378Q222 300 214 240Q220 180 222 124zM250 122C262 190 282 240 306 290Q330 340 330 376Q352 390 366 372Q360 320 326 262Q290 190 262 118z", "#3b3331", K, 2.5) + yol("M190 160Q160 260 118 380M212 150Q208 260 206 366M268 160Q310 270 346 362", c="#6b5d58", k=3)
    s += el(225, 116, 39, 11, "#2b2220", K, 3) + yol("M187 117Q206 128 225 127T263 117", c="#c9ab93", k=4); L.append(s + "".join(cam(a, b, c) for a, b, c in ((40, 450, .8), (104, 476, .9), (330, 474, .9), (408, 456, .8), (220, 486, .75))))
    # meteor çukuru
    s = sk("#9ed0ee", "#f2ecd9") + yol("M0 176Q225 166 450 176V500H0z", "#e3c48e") + bulanik("".join(el(a, b, c, 10, "#cfa96c", "none", 0, .5) for a, b, c in ((70, 230, 90), (380, 222, 90), (90, 460, 120), (380, 440, 100))), 7)
    s += yerkrater(225, 318, 158, 78, "#b98d55", "#f3dcae", "#7d5a30", "#cda269", 3, .85, dis="#b08850") + yol("M96 330Q140 352 176 376M352 334Q310 356 280 378M170 262Q190 300 206 338M286 262Q272 296 258 336", c="#94683a", k=2.5, op=.6)
    for i in range(34):
        t, m = q.uniform(0, 6.28), q.uniform(1.3, 1.62); X, Y = 225 + 158 * m * math.cos(t), 318 + 78 * m * 1.12 * math.sin(t)
        if 14 < X < 436 and 205 < Y < 486: s += asteroid(round(X), round(Y), round(q.uniform(5, 13)), i, ("#7f7168", "#584c45", "#332b27"), .75, 0, k=1.8)
    L.append(s)
    # kanyon
    s = sk() + bulut(330, 60, .45) + dik(0, 170, w, 330, "#d98f56", c="none", k=0) + cizgi(0, 170, w, 170)
    dis = [(236, 170), (300, 214), (180, 262), (300, 330), (150, 410), (210, 500)]; sag = [(258, 170), (346, 210), (262, 268), (412, 338), (326, 420), (440, 500)]
    B_ = lambda a, b: yum(a, False) + "L" + yum(b[::-1], False)[1:] + "z"; kar = lambda t: ([(a + (c - a) * t, b + (d_ - b) * t) for (a, b), (c, d_) in zip(dis, sag)], [(c + (a - c) * t, d_ + (b - d_) * t) for (a, b), (c, d_) in zip(dis, sag)])
    for t, c in ((0, "#a8552b"), (.07, "#e8b684"), (.14, "#b8663a"), (.21, "#f0c697"), (.28, "#8f4522"), (.34, "#6a3218")): a, b = kar(t); s += yol(B_(a, b), c, K if t in (0, .34) else "#7d3f1e", 3 if t == 0 else 1.5)
    a, b = kar(.42); s += yol(B_(a, b), "#4f9fcf", "#2f6f9e", 2) + "".join(yol(f"M{a_} {b_}q22-6 44 0", c="#c4752f" if 0 else "#b86f3c", k=3) for a_, b_ in ((30, 220), (90, 300), (30, 380), (60, 460), (390, 230), (380, 270), (100, 200)))
    L.append(s)
    # kumul
    s = sk("#8cc8ee", "#f6efdc") + dik(0, 180, w, 320, "#f0d08e", c="none", k=0) + yol("M0 188Q60 160 120 186T250 182T390 178T450 186V210H0z", "#e6bf74")
    def hilal(x, y, b): return g(yol("M-150 40C-130-50-50-82 0-82C50-82 130-50 150 40C110 12 60-6 0-6S-110 12-150 40z", "#f9e2ab", K, 3 / b) + yol("M-150 40C-110-10-60-34 0-34S110-10 150 40C110 12 60-6 0-6S-110 12-150 40z", "#c58f45", K, 2.4 / b) + yol("M-96-26Q-50-64 0-66M-60-10Q-30-22 0-22M30-20Q62-16 90 0", c="#dcb468", k=3), x, y, b)
    s += hilal(110, 236, .42) + hilal(330, 232, .46) + hilal(224, 296, .62) + hilal(68, 340, .5) + hilal(392, 336, .52) + hilal(225, 420, 1.05) + "".join(yol(f"M{a} {b}q30-9 60 0t60 0", c="#d9b065", k=2.5) for a, b in ((10, 440), (330, 460), (160, 484), (20, 484))); L.append(s)
    return paneller(L, w, h)
R["P11"] = p11()
# ---- P14 pullar
def pul(w, h, ic, t):
    i = yid(); n, m = 12, 14; p = "".join(f'<circle cx="{20+(w-40)*j/n}" cy="{y}" r="9"/>' for j in range(n + 1) for y in (20, h - 20)) + "".join(f'<circle cx="{x}" cy="{20+(h-40)*j/m}" r="9"/>' for j in range(1, m) for x in (20, w - 20))
    s = f'<mask id="{i}"><rect x="20" y="20" width="{w-40}" height="{h-40}" fill="#fff"/><g fill="#000">{p}</g></mask>'
    return bulanik(f'<rect x="26" y="28" width="{w-40}" height="{h-40}" fill="#000" opacity=".35"/>', 5) + s + f'<g mask="url(#{i})"><rect x="20" y="20" width="{w-40}" height="{h-40}" fill="#fffdf7"/></g>' + f'<g transform="translate(48,48)"><clipPath id="{i}c"><rect width="{w-96}" height="{h-96}"/></clipPath><g clip-path="url(#{i}c)">{uzay(w-96, h-96, t, 46)}{ic}</g><rect width="{w-96}" height="{h-96}" fill="none" stroke="{K}" stroke-width="2.5"/></g>'
def p14():
    w, h = 450, 500; r = 110; cx, cy = 177, 202
    A = [dunya(cx - 24, cy + 18, r, 20, 15) + ay(cx + 116, cy - 116, 25, 7, 3, k=2, sabit=((-.3, .3, .2),)), merkur(cx, cy, r, 60), jupiter(cx - 24, cy + 30, r) + "".join(el(a, b, e, renk=c, k=2) + el(a - e * .3, b - e * .3, e * .3, renk="#fff", c="none", k=0, op=.5) for a, b, e, c in ((116, 62, 13, "#e8c65a"), (178, 72, 11, "#cfd8de"), (240, 86, 16, "#a89a8c"), (300, 104, 15, "#7f7a78"))), venus(cx, cy, r)]
    z = dik(0, 0, 4 * w, h, "#8a6a4e", c="none", k=0); s = dik(0, 0, 4 * w, h, "#dfe6da", c="none", k=0) + "".join(cizgi(0, 50 * i, 4 * w, 50 * i, "#d0d9ca", 2) for i in range(1, 10))
    return 4 * w, h, s + "".join(g(pul(w, h, a, i + 2), w * i, 0) for i, a in enumerate(A))
R["P14"] = p14()
# ---- P18 harita
def p18():
    W, H = 1800, 640; s = uzay(W, H, 5, 90, "#0c1430", "#131f42"); cy = 330; sx = -520
    yor = lambda r: el(sx, cy, r, renk="none", c="#8fa6d8", k=3.5, op=.9)
    s += gunes_dilim(sx, cy, 700);
    r1, rk1, rk2, r2 = 960, 1190, 1560, 1900; s += yor(r1) + yor(r2)
    a = math.radians(-6); s += mars(sx + r1 * math.cos(a), cy + r1 * math.sin(a), 40, k=2.5, n=5)
    q = random.Random(12); K_ = []; gemi = (sx + 1375, cy + 6)
    s += f'<circle cx="{sx}" cy="{cy}" r="{(rk1+rk2)/2}" fill="none" stroke="#8a94a8" stroke-width="{rk2-rk1}" opacity=".10"/>'
    for i in range(6000):
        t, m, c = q.uniform(-.31, .31), q.uniform(rk1, rk2), 4 + 19 * q.random() ** 3; X, Y = sx + m * math.cos(t), cy + m * math.sin(t)
        if len(K_) >= 300 or not -15 < Y < H + 15: continue
        if abs(X - gemi[0]) < 112 + c and -62 - c < Y - gemi[1] < 62 + c or (X > gemi[0] and abs(Y - gemi[1]) < 20 + c): continue
        if all(math.hypot(X - x_, Y - y_) > c + e + 2 for x_, y_, e in K_): K_.append((X, Y, c)); s += asteroid(round(X, 1), round(Y, 1), c, i % 40, bas=.78, kn=3 if c > 13 else 0, don=q.randint(0, 180), k=1.6)
    a = math.radians(5.2); s += jupiter(sx + r2 * math.cos(a), cy + r2 * math.sin(a), 128)
    X, Y = gemi; s += ok(X + 62, Y, X + 440, Y, "#ffffff", 5, uc=26)
    s += g(yol("M-46-13L-70-32H-40L-14-14zM-46 13L-70 32H-40L-14 14z", "#d64545", K, 2.5) + yol("M-52-15H14Q46-13 60 0Q46 13 14 15H-52z", "#ffffff", K, 3) + dik(-62, -10, 11, 20, "#6b7782", 2, k=2.5) + el(20, 0, 8, renk="#8ec9ee", k=2.5) + cizgi(-30, -14, -30, 14, "#aab4bc", 3) + yol("M-64-6L-86 0L-64 6z", "#ffb52e", "none", 0), X, Y)
    s += isaret("yildiz", X - 6, Y - 68 + 14 - 2, b=22, renk="#ffd21f").replace("", "") if False else isaret("yildiz", X + 4, Y - 44, b=23, renk="#ffd21f")
    return W, H, s
R["P18"] = p18()
# ---- P41 pencereler: iç çap 380
def p41():
    w, h, D = 450, 470, 380; L = []
    for j, o in enumerate((.10, .40, .02, .25)):
        d, u = grad("#e9eef2", "#aebac3"); r = D * o / 2; X, Y = 225, 235; s = d + dik(0, 0, w, h, u, c="none", k=0) + cizgi(0, 14, w, 14, "#8b98a4", 2) + cizgi(0, h - 14, w, h - 14, "#8b98a4", 2) + el(X, Y, 218, renk="#7f8d99", k=4) + el(X, Y, 204, renk="#cfd8de", k=2) + "".join(el(X + 204 * math.cos(a), Y + 204 * math.sin(a), 6.5, renk="#5d6b77", k=2) for a in [i * math.pi / 8 for i in range(16)])
        i = yid(); ic = el(X, Y, 200, renk="#05070d", c="none", k=0) + g(yildizlar(800, 800, 90, j + 11), 25, 35, .5) + el(X, Y, max(r * 1.5, 14), renk="#05070d", c="none", k=0) + f'<radialGradient id="{i}"><stop offset=".5" stop-color="#ffe9a0" stop-opacity=".85"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>' + el(X, Y, max(r * 1.45, 15), renk=f"url(#{i})", c="none", k=0) + (lambda d2, u2: d2 + el(X, Y, r, renk=u2, c="none", k=0))(*grad("#ffffff", "#ffe58a", "r", "#fffbe6"))
        L.append(s + kirp(X, Y, D / 2, ic) + el(X, Y, D / 2, renk="none", k=5) + yol(f"M{X-158} {Y-52}A168 168 0 0 1 {X-88} {Y-142}", c="#9fc4e0", k=7, op=.45))
    return paneller(L, w, h)
R["P41"] = p41()
# ---- P44
def p44():
    w, h = 440, 460; L = [uzay(w, h, 3, 60) + asteroid(76, 82, 34, 8, kn=3, k=2.5) + asteroid(352, 74, 48, 15, kn=4, don=30, k=2.5) + asteroid(388, 214, 24, 4, kn=2, k=2) + asteroid(60, 398, 40, 9, kn=3, don=-20, k=2.5) + asteroid(366, 402, 30, 6, kn=3, don=50, k=2.5) + asteroid(40, 236, 16, 11, kn=1, k=2) + asteroid(212, 246, 128, 23, bas=.66, kn=9, don=-16)]
    L.append(uzay(w, h, 9, 40) + gunes_kure(220, 230, 156, ((-.3, .24, .07), (.3, -.2, .06)), n=32, alevboy=.9))
    L.append(uzay(w, h, 4, 50) + dunya(430, 420, 246, -20, 25, atm=True) + ay(136, 140, 84, 20, 6))
    L.append(uzay(w, h, 6, 60) + buzdev(220, 230, 112, "yesil", True, 1.78, .3, -20))
    return paneller(L, w, h)
R["P44"] = p44()
# ---- P51
def kesit(x, y, r, L, a1=.42, a2=.906, k=2.5):
    f = lambda f_, s, o: f"M{x} {y-r*o}A{r*o*f_} {r*o} 0 0 {s} {x} {y+r*o}z"
    return "".join(yol(f(a1, 0, o), c1, K if k_ else "none", k if k_ else 0) + yol(f(a2, 1, o), c2, K if k_ else "none", k if k_ else 0) for o, c1, c2, k_ in L)
def p51():
    w, h, r = 830, 720, 232; X, Y = 415, 365; s = uzay(w, h, 7, 60)
    dag = ""
    for a, b in ((-72, 1.1), (-50, 1.5), (-33, 1.1), (-12, 1.6), (9, 1.2), (29, 1.6), (49, 1.15), (69, 1.4)):
        t = math.radians(180 + a); dag += g(yol("M-36 10L-16 -16L-8 -10L6 -36L36 10z", "#b98558", K, 2) + yol("M6-36L36 10H16L6-8z", "#6d4527", "none", 0) + yol("M-3 -20L6 -36L15.5 -21L9 -17L4 -22z", "#fbfdfe", K, 1.2), X + (r - 1) * math.cos(t), Y + (r - 1) * math.sin(t), b, 270 + a)
    d, u = kureg("#d9a877", "#b27d50", "#7a4f2e"); s += dag + d + el(X, Y, r, renk=u, k=4) + kirp(X, Y, r, bulanik("".join(yol(leke(X + r * a, Y + r * b, r * c, r * e, t), "#8a5c38", "none", 0, .6) for a, b, c, e, t in ((-.7, -.2, .2, .16, 1), (-.55, .45, .24, .14, 2), (-.4, -.7, .26, .1, 3))), 6) + kraterler(X, Y, r, 12, 4, .09, .03, .9, ("#93623b", "#e3b98c", "#5f3c20")) + "".join(g(yol("M-30 12L-10-18L0-8L10-24L32 12z", "#c08c61", K, 2.2) + yol("M10-24L32 12H16L6-6z", "#7a4f2e", "none", 0), X + a, Y + b, c) for a, b, c in ((-176, -30, 1), (-150, 60, 1.1), (-142, -110, .9), (-130, 130, .9), (-190, 28, .7))) + hacim(X, Y, r))
    s += kesit(X, Y, r, [(1, "#6d4527", "#8a5a36", 1), (.93, "#c8571f", "#e06f2c", 1), (.62, "#e08a24", "#f7a73a", 1), (.33, "#9fabb5", "#dbe3e9", 1)])
    z = uzay(w, h, 12, 60); hl = [(r * 1.42, r * 1.58, "#d9c9a4")]
    z += halka(X, Y, hl, .2, -10, False) + jupiter(X, Y, r, k=4, leke_=False)
    n = 14; G = lambda a, b, t: "#" + "".join(f"{round(int(a[i:i+2],16)+(int(b[i:i+2],16)-int(a[i:i+2],16))*t):02x}" for i in (1, 3, 5))
    z += kesit(X, Y, r, [(1 - .78 * i / n, G("#ecd7b4", "#7d4426", i / (n - 1)), G("#faeccf", "#97552f", i / (n - 1)), 1 if i == 0 else 0) for i in range(n)] + [(.17, "#3a221a", "#553224", 1)]) + halka(X, Y, hl, .2, -10, True)
    return paneller([s, z], w, h)
R["P51"] = p51()
# ---- P53 laboratuvar
def p53():
    W, H = 1700, 820; s = duvar(W, H, "#e4edf0") + "".join(dik(60 + 420 * i, 30, 380, 170, "#c9d8de", 6) + cizgi(250 + 420 * i, 34, 250 + 420 * i, 196, "#8b98a4", 2.5) + dik(232 + 420 * i, 104, 8, 30, "#6b7782", 3, k=2) + dik(260 + 420 * i, 104, 8, 30, "#6b7782", 3, k=2) for i in range(4)) + dik(0, 270, W, 550, "#56626d", c="none", k=0) + cizgi(0, 270, W, 270) + dik(0, 772, W, 48, "#3b4650", c="none", k=0) + cizgi(0, 772, W, 772) + bulanik(el(700, 420, 700, 70, "#7a8792", "none", 0, .5), 30)
    # tepsi (eğik bakış)
    s += cokgen([(150, 590), (1090, 590), (1010, 612), (230, 612)], "#000", "none", 0, .2) + cokgen([(250, 330), (990, 330), (1090, 560), (150, 560)], "#e2574c") + cokgen([(150, 560), (1090, 560), (1080, 604), (160, 604)], "#b83b32") + cokgen([(272, 346), (968, 346), (1054, 540), (186, 540)], "#8f2b24") + cokgen([(268, 362), (972, 362), (1050, 538), (190, 538)], "#fdfcf8", "#cfc9bb", 2.5)
    q = random.Random(2); s += "".join(el(q.randint(290, 950), q.randint(374, 524), 2.2, 1.4, "#d9d3c4", "none", 0) for _ in range(130)) + yol("M330 400Q560 380 760 396M400 500Q640 482 880 498", c="#ece7da", k=5)
    # bilyeler
    for x, r in ((330, 24), (520, 40), (740, 60)): s += golge(x + r * .2, 716, r * 1.1, .3) + kure(x, 716 - r, r, "#aab4bc", "#5b6670")
    # dik cetvel + ayak: 1 m
    s += golge(1240, 604, 120, .3) + yol("M1130 602L1150 574H1330L1350 602z", "#4a5560") + dik(1296, 60, 12, 516, "#aab4bc", 3) + dik(1200, 44, 56, 540, "#ecc988", 3, k=3.5) + "".join(cizgi(1200, 56 + 5.2 * i, 1200 + (30 if i % 10 == 0 else 20 if i % 5 == 0 else 11), 56 + 5.2 * i, K, 2 if i % 5 == 0 else 1.1) for i in range(101)) + dik(1192, 180, 122, 20, "#4a5560", 4) + dik(1192, 440, 122, 20, "#4a5560", 4)
    # küçük plastik cetvel, spatula
    s += g(dik(6, 10, 420, 60, "#000", 6, "none", 0, .25) + dik(0, 0, 420, 60, "#bfe3f2", 6, op=.95) + "".join(cizgi(14 + 392 * i / 40, 0, 14 + 392 * i / 40, 28 if i % 10 == 0 else 20 if i % 5 == 0 else 13, K, 2) for i in range(41)) + el(396, 44, 7, renk="#56626d", k=2), 930, 680, 1, -4)
    s += g(dik(6, 12, 170, 30, "#000", 12, "none", 0, .25) + dik(0, 0, 170, 32, "#3d7ab8", 14) + el(20, 16, 6, renk="#56626d", k=2) + dik(168, 8, 60, 16, "#c6cfd6", 2) + yol("M226 4L250-14H350V46H250L226 28z", "#e3eaee") + cizgi(258, -4, 340, -4, "#fff", 4), 1390, 470, .85, 58)
    return W, H, s
R["P53"] = p53()
# ---- P58
def koyun(x, y, b=1):
    s = golge(0, 2, 90) + "".join(dik(a, -44, 13, 44, "#4a4340", 3) for a in (-52, -28, 24, 46)) + yol("M-84-88C-96-116-66-136-46-124C-36-146-2-146 8-128C28-146 62-134 62-114C88-112 90-78 70-70C66-46 36-40 22-52C8-36-22-36-32-50C-50-38-78-46-76-66C-88-68-90-80-84-88z", "#fbfaf5", K, 3.5) + yol("M-56-96q10-12 20 0M-20-108q12-12 22 0M16-92q10-12 22 0M-30-74q10-10 20 0M36-74q8-8 16 0", c="#cfc9bb", k=3.5)
    s += yol("M66-104Q92-112 100-86Q112-56 104-36Q96-22 84-32Q68-60 62-84z", "#4a4340", K, 3) + yol("M70-98Q52-104 46-90Q58-80 72-86z", "#4a4340", K, 2.5) + el(90, -76, 4, 5, "#fff", "none", 0) + el(91, -75, 2, renk="#000", c="none", k=0) + yol("M58-112C60-128 92-126 88-104C78-96 62-98 58-112z", "#fbfaf5", K, 3); return g(s, x, y, b)
def gezgin(x, y, b=1):
    s = golge(0, 2, 170) + yol("M-110-34L-60-74H70L116-34M0-74V-34", c=K, k=13) + yol("M-110-34L-60-74H70L116-34M0-74V-34", c="#aab4bc", k=7) + dik(-104, -118, 196, 46, "#e6ebef", 6, k=3.5) + dik(-92, -104, 60, 20, "#c79a3c", 3, k=2.5) + yol("M-120-122L-96-144H72L96-122z", "#2f4f86") + "".join(cizgi(-84 + 34 * i, -142, -92 + 38 * i, -124, "#8fb0e0", 2) for i in range(5)) + dik(52, -206, 12, 66, "#aab4bc", 2, k=2.5) + dik(28, -236, 60, 34, "#f4f7f9", 6) + el(74, -219, 11, renk="#1f2933", k=2.5) + el(74, -219, 4, renk="#8ec9ee", c="none", k=0) + cizgi(-70, -144, -86, -214, K, 5) + yol("M-116-222Q-86-196-58-226Q-86-240-116-222z", "#f4f7f9") + yol("M92-98L150-112L172-70", c=K, k=12) + yol("M92-98L150-112L172-70", c="#aab4bc", k=6) + dik(160, -72, 24, 20, "#6b7782", 3)
    for a in (-112, 0, 116): s += el(a, -32, 32, renk="#3b4654", k=4) + el(a, -32, 18, renk="#aab4bc", k=2.5) + "".join(cizgi(a + 23 * math.cos(t), -32 + 23 * math.sin(t), a + 30 * math.cos(t), -32 + 30 * math.sin(t), "#8b98a4", 4) for t in [i * math.pi / 5 for i in range(10)]) + el(a, -32, 5, renk=K, k=0)
    return g(s, x, y, b)
def p58():
    w, h = 850, 660; q = random.Random(5); s = gok(w, h, 330, yer="#9ccc74") + bulut(180, 90, 1) + bulut(520, 70, .75) + bulut(750, 130, .6) + yol("M0 330Q120 250 270 312T560 292T850 316V340H0z", "#7fb163") + yol("M330 372Q470 344 640 356T850 364V470Q700 486 560 462T330 372z", "#63b1e2", "#2f6f9e", 3) + yol("M480 384q30-9 60 0M620 404q36-9 72 0M700 440q26-8 52 0M560 420q22-7 44 0", c="#d5effc", k=4)
    s += agac(110, 420, 270) + agac(262, 372, 150) + agac(800, 352, 110) + agac(720, 344, 90) + agac(640, 340, 80) + koyun(400, 600, 1.35)
    s += "".join(yol(f"M{a} {b}q-4-16-10-22M{a} {b}q1-18 0-26M{a} {b}q5-13 12-18", c="#5f9a45", k=3.5) for a, b in [(q.randint(10, 840), q.randint(500, 650)) for _ in range(40)] if not 250 < a < 560) + "".join(el(a, b, 6, renk="#fff", c="none", k=0) + el(a, b, 2.6, renk="#f2c14a", c="none", k=0) for a, b in ((70, 520), (180, 590), (640, 560), (760, 610), (700, 520), (120, 630), (590, 636)))
    d, u = grad("#dba58a", "#f6dcc6"); z = d + dik(0, 0, w, 360, u, c="none", k=0) + el(660, 100, 24, renk="#fffaf0", c="#f3d9b4", k=4) + bulanik("".join(el(a, b, c, 14, "#e8b99c", "none", 0, .7) for a, b, c in ((200, 120, 220), (620, 210, 240), (120, 260, 200))), 12) + yol("M0 330L110 262L190 300L300 226H380L430 292L560 270L650 306L760 250L850 300V380H0z", "#b8693f") + yol("M0 350Q220 326 430 346T850 342V660H0z", "#c9713c")
    z += "".join(yol(f"M{a} {b}q90-12 190 0t170 0", c="#a5562a", k=3, op=.6) for a, b in ((20, 420), (420, 400), (200, 520), (470, 620), (0, 610)))
    for i, (a, b, r_) in enumerate(((90, 440, 40), (250, 400, 22), (760, 430, 44), (640, 390, 20), (120, 590, 52), (330, 625, 24), (770, 590, 46), (630, 640, 20), (28, 520, 18), (480, 384, 14))): 
        z += golge(a + 5, b + r_ * .62, r_ * 1.15, .2) + asteroid(a, b, r_, i + 2, ("#d98f5e", "#a8623a", "#6f3a1c"), .7, 0, k=3)
        if r_ > 35: z += yol(f"M{a-r_*.72} {b-r_*.18}Q{a-r_*.6} {b-r_*.62} {a-r_*.1} {b-r_*.66}Q{a+r_*.42} {b-r_*.64} {a+r_*.6} {b-r_*.28}Q{a+r_*.34} {b-r_*.34} {a+r_*.2} {b-r_*.16}Q{a} {b-r_*.36} {a-r_*.22} {b-r_*.14}Q{a-r_*.44} {b-r_*.3} {a-r_*.72} {b-r_*.18}z", "#f7fbfd", "#b9cbd6", 2)
    return paneller([s, z + gezgin(430, 560, 1.25)], w, h)
R["P58"] = p58()
# ---- P60 raf
def p60():
    W, H = 1500, 1000; s = duvar(W, H, "#dfe6ea") + dik(60, 24, 1380, 952, "#a8713f", 8, k=4) + dik(96, 56, 1308, 890, "#6f4a2b", 4); raf = (330, 636, 924)
    s += "".join(dik(96, a, 1308, h, "#7d5533", c="none", k=0) for a, h in ((56, 274), (352, 284), (658, 266))) + "".join(dik(96, a, 1308, 24, "#000", c="none", k=0, op=.18) for a in (56, 352, 658)) + "".join(dik(88, y, 1324, 24, "#c08a57", 3) for y in raf) + "".join(yol(f"M{a} {b}q80-8 170 0t170 2", c="#96693c", k=2) for a, b in ((160, 343), (700, 341), (1080, 344), (260, 649), (880, 648), (180, 937), (760, 936), (1030, 938)))
    ayak = lambda x, y, r: golge(x, y + 1, 62, .3) + dik(x - 56, y - 16, 112, 16, "#d3a070", 4) + yol(f"M{x-20} {y-16}Q{x-12} {y-32} {x-34} {y-52}Q{x} {y-34} {x+34} {y-52}Q{x+12} {y-32} {x+20} {y-16}z", "#d3a070")
    Y = 330; r = 78; s += "".join(ayak(x, Y, r) for x in (300, 700, 1140)) + merkur(300, Y - 34 - r, r, 50) + mars(700, Y - 34 - r, r) + saturn(1140, Y - 34 - r, 74, 2.35, .24, -8)
    Y = 636; s += ayak(480, Y, 100) + ayak(1010, Y, 80) + jupiter(480, Y - 34 - 104, 104) + buzdev(1010, Y - 34 - 84, 84, "mavi", True, 1.6, .22, -12)
    Y = 924; s += golge(360, Y + 1, 140, .3) + golge(740, Y + 1, 120, .3) + asteroid(360, Y - 82, 132, 8, kn=8, bas=.62) + asteroid(740, Y - 72, 104, 15, kn=6, bas=.64)
    # kum tabağı + çukur + taş
    s += golge(1140, Y + 1, 190, .3) + yol(f"M950 {Y-54}Q975 {Y} 1050 {Y}H1230Q1305 {Y} 1330 {Y-54}z", "#5b8fb8") + el(1140, Y - 54, 190, 40, "#7fb0d4", K, 3.5) + el(1140, Y - 52, 174, 33, "#ecd6a0", "#b99c63", 2.5) + yerkrater(1140, Y - 52, 78, 17, "#cda96a", "#f8ebc4", "#8f6d38", "#dcbc80", 2.5, .8, dis="#c9a969") + asteroid(1142, Y - 62, 27, 4, ("#6b625d", "#403936", "#211d1b"), .78, 3, k=2.5)
    return W, H, s
R["P60"] = p60()
# ---- P63
def p63():
    w, h = 850, 640; q = random.Random(21); s = dik(0, 0, w, 120, "#0a0d14", c="none", k=0) + yildizlar(w, 90, 26, 4) + yol("M0 112Q200 98 420 108T850 104V640H0z", "#b4babf"); L = []
    for _ in range(4000):
        if len(L) >= 42: break
        t = q.random(); y = 140 + 470 * t; b = .35 + t * .95; rx = (20 + 88 * q.random() ** 2) * b; x = q.uniform(rx + 8, w - rx - 8)
        if y - rx * .5 < 122 or y + rx * .55 > h - 8: continue
        if all(math.hypot(x - a, (y - c) * 2) > (rx + e) * (1.14 if len(L) % 5 else .8) for a, c, e in L): L.append((x, y, rx))
    L.sort(key=lambda a: a[1]); print("P63 krater sayısı:", len(L))
    s += "".join(yerkrater(round(x), round(y), round(r, 1), round(r * (.34 + .16 * y / h), 1), k=2, kab=.8) for x, y, r in L)
    z = gok(w, h, 120, yer="#a5cc80") + bulut(150, 54, .55) + bulut(470, 44, .65) + bulut(720, 60, .5) + yol("M0 122Q90 74 200 112T420 96T640 112T850 88V160H0z", "#7ba36a") + yol("M480 170Q600 120 720 160T850 150V230Q700 214 600 224T480 170z", "#b59a68", "#8a7348", 2) + bulanik("".join(el(a, b, c, e, k_, "none", 0, .6) for a, b, c, e, k_ in ((180, 240, 200, 30, "#8dbb69"), (700, 470, 170, 60, "#c4ae7a"), (560, 600, 260, 34, "#8dbb69"), (90, 560, 120, 50, "#c0dc9c"))), 13)
    z += yol("M610 118Q560 150 620 186T640 260Q560 300 640 366T720 480Q700 560 780 640H850Q770 560 786 480T700 350Q640 300 696 262T660 186Q610 150 632 118z", "#5fb0e4", "#2f6f9e", 3) + yol("M640 214q10 14 14 30M676 372q24 26 44 60M752 520q4 40 26 80", c="#d5effc", k=4)
    z += bulanik(el(320, 392, 176, 92, "#c8dda2", "none", 0) + el(320, 396, 142, 66, "#78a85c", "none", 0) + el(332, 408, 124, 54, "#93bd70", "none", 0), 9) + yol("M150 372Q190 306 300 300M352 300Q450 308 484 362M162 430Q210 480 300 486M372 482Q450 470 482 424", c="#6a8f4e", k=4, op=.65) + yol(leke(326, 414, 72, 28, 5, 12, .08), "#5fb0e4", "#2f6f9e", 3) + yol("M296 410q16-6 32 0M330 422q16-5 32 0", c="#d5effc", k=3.5)
    A = [(60, 214, .5), (100, 226, .55), (146, 210, .5), (190, 226, .55), (236, 214, .5), (80, 252, .62), (130, 262, .66), (182, 256, .62), (232, 252, .6), (290, 232, .5), (40, 280, .7), (770, 300, .7), (816, 320, .76), (796, 356, .8), (186, 398, .7), (236, 366, .55), (440, 392, .62), (420, 452, .75), (250, 470, .75), (560, 560, 1), (616, 590, 1.1), (520, 610, 1.1), (60, 590, 1.1), (120, 616, 1.15)]
    z += "".join(cam(a, b, c) for a, b, c in sorted(A, key=lambda t: t[1]))
    return paneller([s, z], w, h)
R["P63"] = p63()
bas(__file__, R)
