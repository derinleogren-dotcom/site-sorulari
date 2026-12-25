"""FB.5.2.4 Sürtünme, ikinci grup: P18 P23 P28 P43"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def p18():
    W, H = 1700, 900; s = duvar(W, H, "#f3efe4") + "".join(dik(x, 0, 70, 760, "#eee8d8", c="none", k=0) for x in range(0, W, 140)) + dik(0, 740, W, 24, "#fff", 0, k=3) + dik(0, 762, W, 140, "#c99a6b", c="none", k=0) + cizgi(0, 762, W, 762, K, 3) + "".join(cizgi(0, y, W, y, "#a87c4c", 2) for y in (800, 846))
    X = (330, 850, 1370); s += cizgi(90, 130, 1610, 130, K, 5, "20 16")
    s += golge(X[0], 790, 130, .1) + golge(X[1], 790, 60, .12) + golge(X[2], 790, 60, .22)
    # açık kâğıt
    x, y = X[0], 210; s += yol(f"M{x-190} {y+30}Q{x-90} {y+2} {x} {y+20}T{x+150} {y+14}L{x+200} {y-26}Q{x+110} {y-10} {x+20} {y-22}T{x-130} {y-14}z", "#ffffff", k=4.5) + "".join(yol(f"M{x-168+a} {y+24-b}Q{x-70+a} {y-4-b} {x+20+a} {y+14-b}T{x+146+a} {y+10-b}", c="#9fc3dc", k=2.5) for a, b in ((12, 9), (26, 19), (40, 29)))
    # iki kez katlanmış
    x, y = X[1], 440; s += cokgen([(x - 80, y + 26), (x + 56, y + 36), (x + 92, y - 18), (x - 42, y - 30)], "#ffffff", K, 4.5) + yol(f"M{x-80} {y+26}v14L{x+56} {y+52}L{x+92} {y-2}V{y-18}L{x+56} {y+36}z", "#d5dee4", k=4) + yol(f"M{x-78} {y+31}L{x+57} {y+42}L{x+92} {y-12}M{x-78} {y+36}L{x+57} {y+47}L{x+92} {y-7}", c=K, k=2) + "".join(yol(f"M{x-62+a} {y+14-b}L{x+58+a} {y+24-b}", c="#9fc3dc", k=2.5) for a, b in ((8, 10), (18, 24)))
    # buruşuk top
    x, y = X[2], 690; q = random.Random(6); P = [(x + 62 * q.uniform(.86, 1.08) * math.cos(i * .524), y + 60 * q.uniform(.86, 1.08) * math.sin(i * .524)) for i in range(12)]; P = [(round(a), round(b)) for a, b in P]; ic = [(x - 20, y - 18), (x + 18, y - 24), (x + 26, y + 14), (x - 8, y + 24), (x - 30, y + 6)]
    s += cokgen(P, "#ffffff", K, 4.5) + cokgen([P[1], P[2], P[3], ic[3], ic[2]], "#d5dee4", K, 2.5) + cokgen([P[8], P[9], ic[1], ic[0]], "#e9eef2", K, 2.5) + "".join(cizgi(*P[i], *ic[j], K, 2.5) for i, j in ((0, 2), (4, 3), (5, 4), (6, 4), (7, 0), (10, 1), (11, 2))) + cokgen(ic, "#f4f7f9", K, 2.5) + cizgi(*ic[0], *ic[2], K, 2.2) + yol(f"M{x-44} {y-10}l18 6M{x+4} {y+38}l16-6", c="#9fc3dc", k=2.5)
    return W, H, s + "".join(el(x, 838, 44, renk="#fff", k=3) + sem(m, x, 838, 27) for x, m in zip(X, ("yildiz", "ucgen", "daire")))
R["P18"] = p18()
def p23():
    w, h = 580, 660; L = []; X, Y, r = 290, 250, 212
    for i, (kz, puruz) in enumerate((("#efe9dc", 1), ("#fbfcfd", 0), ("#e6dcc4", 2))):
        q = random.Random(20 + i); s = dik(0, 0, w, h, ("#8a6a4c", "#5f7f8a", "#7a8a5c")[i], c="none", k=0) + dik(36, 24, w - 72, h - 60, "#000", 3, "none", 0, .15) + dik(28, 14, w - 56, h - 60, kz, 3, k=3.5)
        ic = el(X, Y, r, renk=kz, c="none", k=0)
        if puruz:
            st = 26 if puruz == 1 else 40
            for yy in range(int(Y - r - 20), int(Y + r + 20), int(st * .7)):
                for xx in range(int(X - r - 20), int(X + r + 20), st):
                    a, b = xx + q.uniform(-8, 8), yy + q.uniform(-7, 7); rr = st * q.uniform(.3, .46); ic += yol(leke(round(a), round(b), rr, rr * .72, q.randint(1, 999), 7, .2), "#f7f2e6" if puruz == 1 else "#f3ead2", "#c9bfa8" if puruz == 1 else "#8f7f5c", 1.6 if puruz == 1 else 3)
        else: ic += yol(f"M{X-150} {Y-120}Q{X-40} {Y-170} {X+70} {Y-160}", c="#dfe9f0", k=16) + yol(f"M{X-60} {Y+150}Q{X+60} {Y+160} {X+150} {Y+90}", c="#e6eef3", k=12)
        # çizgi: sol alttan sağ üste
        n, kal, op, renk = ((900, 30, .75, "#5c5f63"), (130, 9, .35, "#9a9ea3"), (2300, 46, .95, "#17191c"))[i]
        ax, ay_, bx, by = X - 190, Y + 74, X + 190, Y - 74; L_ = math.hypot(bx - ax, by - ay_); nx, ny = -(by - ay_) / L_, (bx - ax) / L_
        if i != 1: ic += cizgi(ax, ay_, bx, by, renk, kal * 1.5, op=.55 if i == 0 else .92).replace('round"', 'butt"', 1)
        else: ic += cizgi(ax, ay_, bx, by, "#aeb3b8", 12, op=.55)
        for _ in range(n):
            t, u = q.random(), q.gauss(0, kal * .5); a, b = ax + (bx - ax) * t + nx * u, ay_ + (by - ay_) * t + ny * u; ic += el(round(a, 1), round(b, 1), round(q.uniform(1.2, 4.2 if i == 2 else 3), 1), renk=renk, c="none", k=0, op=op)
        if i == 0:
            for _ in range(70): t, u = q.random(), q.uniform(-20, 20); ic += el(round(ax + (bx - ax) * t + nx * u), round(ay_ + (by - ay_) * t + ny * u), round(q.uniform(3, 7), 1), round(q.uniform(2, 5), 1), "#f7f2e6", "none", 0)
        s += g(dik(-20, r + 6, 40, 200, "#7a4a2a", 16, k=5), X, Y, 1, -52) + kirpdaire(X, Y, r, ic) + el(X, Y, r, renk="none", c=K, k=22) + el(X, Y, r, renk="none", c="#aab4bc", k=13) + yol(f"M{X-150} {Y-110}A186 186 0 0 1 {X-60} {Y-176}", c="#fff", k=10, op=.8)
        s += g(dik(6, 8, 250, 26, "#000", 8, "none", 0, .2) + dik(0, 0, 250, 26, "#2a2c30", 7, k=3) + cizgi(10, 7, 236, 7, "#6b7076", 4) + el(249, 13, 5, 12, "#4a4d52", K, 2), 60, 552, 1, -5)
        L.append(s)
    return paneller(L, w, h)
R["P23"] = p23()
def p28():
    w, h = 860, 720; L = []
    for sis in (0, 1):
        d, u = grad("#a9dcf2", "#3f93c4"); s = d + dik(0, 0, w, h, u, c="none", k=0) + "".join(cokgen([(x, -5), (x + 60, -5), (x - 60, h), (x - 190, h)], "#fff", "none", 0, .1) for x in (250, 480, 720)) + yol(f"M0 640Q200 610 430 636T{w} 622V{h}H0z", "#dcc48e", k=3) + "".join(kn(f"M{x} 690Q{x-26} 630 {x} 590T{x-6} 510", "#4f9a5a", 9, 2.5) for x in (60, 92, 800)) + kabarcik(560, 60, 800, 300, 8, 4)
        X, Y = 420, 350
        if not sis:
            b = "M-250 6C-230-44-160-74-60-74C60-76 150-40 210-16L286-62Q276 0 288 66L210 22C150 52 60 78-60 76C-160 76-226 52-250 6z"; f = yol("M60-62Q86-120 140-112Q150-70 130-42z", "#e0a02c", k=4) + yol("M80 60Q100 104 146 98Q150 66 134 42z", "#e0a02c", k=4) + yol(b, "#f6cf62", k=5)
            f += kirpyol(b, yol("M-260 30Q-100 26 60 40T300 30V100H-260z", "#fffaf0", "none", 0) + "".join(el(x, y, a, a * .7, "#a9741c", "none", 0, .8) for x, y, a in ((-60, -50, 18), (0, -38, 22), (70, -44, 16), (130, -22, 13), (-110, -46, 13), (30, -8, 10), (-30, -10, 9)))) + "".join(yol(f"M{x} {y}l20-5-18-5", "#fffaf0", "#7a5a1a", 2) for x, y in [(a, b_) for a in range(-90, 170, 44) for b_ in (-52, -22, 12, 44) if abs(b_) < 60 - abs(a) * .1]) + yol(b, k=5) + yol("M-30 6Q30-24 56 16Q30 46-24 32z", "#e0a02c", k=4) + yol("M-10 12L36 2M-8 22L40 20", c="#8f5f12", k=2.5)
            f += el(-164, -26, 25, renk="#fff", k=4) + el(-168, -26, 13, renk=K, k=1) + el(-173, -32, 4.5, renk="#fff", c="none", k=0) + yol("M-250 6Q-232 0-226 8Q-232 18-248 16", "#e58a6a", k=3.5)
        else:
            f = yol("M190-30L276-76Q262-6 276 58L190 28z", "#e0a02c", k=4) + yol("M40-222Q70-276 112-262Q116-232 96-200z", "#e0a02c", k=4); n = 34
            for i in range(n): a = i * 2 * math.pi / n; f += cokgen([(round(228 * math.cos(a - .05)), round(220 * math.sin(a - .05))), (round(276 * math.cos(a)), round(266 * math.sin(a))), (round(228 * math.cos(a + .05)), round(220 * math.sin(a + .05)))], "#fffaf0", K, 3)
            b = "M-234 0C-234-140-130-230 0-230C130-230 234-140 234 0C234 140 130 230 0 230C-130 230-234 140-234 0z"; f += yol(b, "#f6cf62", k=5) + kirpyol(b, yol("M-250 40Q-100 0 40 26T260 20V240H-250z", "#fffaf0", "none", 0) + "".join(el(x, y, a, a * .75, "#a9741c", "none", 0, .8) for x, y, a in ((-40, -170, 24), (50, -150, 32), (120, -90, 24), (-110, -130, 18), (20, -90, 20), (150, -30, 16), (70, -44, 15)))) + "".join(yol(f"M{x-6} {y}L{x} {y-22}L{x+6} {y}z", "#fffaf0", K, 2.2) for x, y in [(a + (24 if k_ % 2 else 0), b_) for k_, b_ in enumerate(range(-150, 200, 50)) for a in range(-160, 190, 52) if a * a + b_ * b_ < 190 ** 2 and not (a < -90 and -90 < b_ < 40)]) + yol(b, k=5)
            f += yol("M40 10Q96-16 116 18Q96 46 44 34z", "#e0a02c", k=4) + el(-150, -52, 34, renk="#fff", k=4) + el(-156, -52, 18, renk=K, k=1) + el(-163, -60, 6, renk="#fff", c="none", k=0) + yol("M-240 10Q-222-6-204 6Q-212 24-234 24z", "#e58a6a", k=3.5) + yol("M-190 20Q-172 26-166 14", c=K, k=3)
        L.append(s + g(f, X, Y))
    return paneller(L, w, h)
R["P28"] = p28()
def p43():
    w, h = 860, 760; L = []
    for son in (0, 1):
        s = duvar(w, h, "#e9efe6") + dik(0, 0, w, 210, "#e9efe6", c="none", k=0) + "".join(cizgi(x, 0, x, 196, "#d3dfcf", 10) for x in range(30, w, 70)) + dik(0, 192, w, 20, "#fff", 0, k=3) + dik(0, 212, w, h, "#d29a5c", c="none", k=0)
        for j in range(8):
            y0, y1 = 212 + j * 40 + j * j * 4, 212 + (j + 1) * 40 + (j + 1) ** 2 * 4; s += cizgi(0, y0, w, y0, "#9c6a34", 2.5) + "".join(cizgi((x - 430) * (1 + y0 / 500) + 430, y0, (x - 430) * (1 + y1 / 500) + 430, y1, "#9c6a34", 2.5) for x in range(-200 + (90 if j % 2 else 0), 1100, 180))
        s += "".join(cokgen([(a, 230), (a + 60, 230), (a - 40, 740), (a - 150, 740)], "#fff", "none", 0, .16) for a in (300, 640))  # parlama
        s += dik(610, 40, 190, 190, "#7d9bb0", 14, k=4) + dik(590, 150, 230, 90, "#8fb0c6", 18, k=4) + dik(606, 236, 18, 26, "#6b4a30", 2) + dik(786, 236, 18, 26, "#6b4a30", 2)
        des = lambda m: m
        if not son:
            e = "M150 366C210 330 260 372 320 340C380 310 430 372 500 336C560 310 620 350 690 330L770 560C700 590 640 540 570 584C500 620 440 556 370 604C300 640 230 590 120 626z"
            s += g(yol(e, "#000", "none", 0, .18), 10, 18) + yol(e, "#b8433f", k=5) + kirpyol(e, yol(e, "none", "#f0d59a", 46) + yol(e, "none", "#b8433f", 22) + yol("M250 440Q330 400 410 450T640 440L670 510Q560 490 480 530T270 540z", "#33608a", "#f0d59a", 7) + "".join(yol(p, c="#6f1f1d", k=16, op=.45) + g(yol(p, c="#fff", k=9, op=.3), -14, 0) for p in ("M320 336Q300 470 372 606", "M500 332Q476 460 572 588", "M414 340Q400 470 470 580", "M612 332Q600 440 660 566"))) + yol(e, k=5)
            s += "".join(yol(f"M{x} {y}l-20 6", c="#f0d59a", k=5) for x, y in [(148 - i * 3.0, 376 + i * 25) for i in range(10)])
            # kıvrık köşe: altı düz
            k_ = "M770 560C730 576 700 562 660 562C664 520 690 486 742 476z"; s += yol(k_, "#d9c7a8", k=4.5) + yol("M684 548Q700 512 738 496", c="#c2ad88", k=3) 
            # terlik
            s += g(yol("M-86 10Q-96-26-50-32Q0-34 40-26Q90-20 88 6Q84 30 30 30Q-74 36-86 10z", "#3f5f86", k=4.5) + yol("M-10-32Q20-58 60-32Q88-14 82 14Q50 34 14 28Q-14 0-10-32z", "#5b82b5", k=4.5), 190, 696, 1, -14)
        else:
            e = "M176 340L684 340L772 612L88 612z"; s += g(yol(e, "#000", "none", 0, .18), 6, 14) + yol("M180 344L688 344L782 626L78 626z", "#3d4348", K, 4)
            s += yol(e, "#b8433f", k=5) + yol("M206 360L656 360L728 590L132 590z", "none", "#f0d59a", 13) + yol("M290 410L574 410L618 540L244 540z", "#33608a", "#f0d59a", 8) + yol("M432 424L520 475L432 526L344 475z", "#f0d59a", K, 3) + "".join(yol(f"M{176-i*8.8} {344+i*27}l-20 4M{684+i*8.8} {344+i*27}l20 4", c="#f0d59a", k=5) for i in range(10))
            # kaldırılmış köşe altında pütürlü ağ
            n_ = "M584 612L782 626L738 480Q664 520 584 612z"; s += yol(n_, "#3d4348", K, 5) + kirpyol(n_, "".join(cizgi(560 + i * 24, 460, 520 + i * 24, 640, "#6b7782", 5) for i in range(14)) + "".join(cizgi(560, 480 + i * 24, 800, 490 + i * 24, "#6b7782", 5) for i in range(8)) + "".join(el(552 + i * 24 - j * 5, 484 + j * 24 + i, 8, 7, "#aab4bc", K, 2) for i in range(12) for j in range(7))) + yol(n_, k=5)
            s += yol("M584 612Q610 520 590 470Q660 452 738 480Q664 520 584 612z", "#d9c7a8", k=5) + yol("M604 572Q626 520 616 482", c="#c2ad88", k=3)
        L.append(s)
    return paneller(L, w, h)
R["P43"] = p43()
bas(__file__, R)
