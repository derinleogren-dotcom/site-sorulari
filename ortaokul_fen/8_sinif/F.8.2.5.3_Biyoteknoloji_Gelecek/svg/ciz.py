import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def P10():
    w, h = 820, 780; L = []
    for k in range(2):
        r = random.Random(5); s = tezgah(w, h, 480, "#dfe6ea", ["#cfe0e6", "#cfe0e6"][k], 46, "#c4ced4"); x, y, bw, bh = 410, 700, 480, 600; su = ["#9c7a4e", "#d5e6d8"][k]
        ic = ""; P = []
        if k == 0:
            ic += "".join(yol(f"M{x-200+i*30} {260+ (i*97)%380}q40 {-20+i*4} 90 6", c="#7d5f3a", k=9, op=.3) for i in range(11))
        n1, n2 = ((22, 46), (4, 6))[k]
        while len(P) < n1 + n2:
            p = (r.uniform(x - 210, x + 210), r.uniform(290 if k else 235, y - 24))
            if all(math.hypot(p[0] - a, p[1] - b) > (30 if not k else 60) for a, b in P): P.append(p)
        for i, (a, b) in enumerate(P):
            if i < n1: q = r.uniform(9, 17); ic += el(round(a), round(b), round(q), round(q * .82), "#1f1a16", "#0d0b09", 2) + el(round(a - q * .35), round(b - q * .35), 3.5, 2.5, "#d9cfbf", "none", 0, .8)
            else: ic += cokgen([(a - 6, b + 2), (a - 2, b - 5), (a + 6, b - 3), (a + 5, b + 4)], "#8a8f92", "#565c60", 1.5)
        s += beher(x, y, bw, bh, .84, su, False, ic); yz = y - 6 - (bh - 20) * .84
        if k:
            # file torba + su mercimeği
            s += "".join(yol(f"M{x-150+i*26} {yz+44}q{r.randint(-10,10)} 34 {r.randint(-6,10)} 74", c="#e9f3e2", k=2.6) + yol(f"M{x-150+i*26} {yz+44}q{r.randint(-10,10)} 34 {r.randint(-6,10)} 74", c="#7da05e", k=1.6) for i in range(12))
            T = f"M{x-186} {yz-14}Q{x-190} {yz+58} {x-120} {yz+66}H{x+120}Q{x+190} {yz+58} {x+186} {yz-14}Q{x} {yz-52} {x-186} {yz-14}z"; s += yol(T, "#ffffff", K, 3, .55)
            Q = [(x - 158 + i * 35 + r.randint(-6, 6), yz + jj * 23 - 10 + r.randint(-4, 4) - (8 if 2 < i < 8 else 0)) for jj in range(3) for i in range(10)]
            for i, (a, b) in enumerate(Q):
                f = "".join(g(el(15, 0, 16, 11, "#5fae4a", "#2f6a35", 2.2) + yol("M4-4Q14-8 24-4", c="#fff", k=2.5, op=.45) + (el(17, 2, 4.5, 3.5, "#1f1a16", "none", 0) + el(9, 4, 2.6, 2, "#1f1a16", "none", 0) if (i + v) % 2 == 0 else ""), 0, 0, 1, v * 120 + i * 25) for v in range(3)); s += g(f, a, b, .92)
            i_ = "fil"; s += f'<clipPath id="{i_}"><path d="{T}"/></clipPath><g clip-path="url(#{i_})">' + "".join(cizgi(x - 260 + j * 24, yz - 60, x - 180 + j * 24, yz + 80, "#5b6770", 1.8, op=.75) + cizgi(x - 180 + j * 24, yz - 60, x - 260 + j * 24, yz + 80, "#5b6770", 1.8, op=.75) for j in range(20)) + "</g>" + yol(T, "none", "#5b6770", 4)
        L.append(s)
    return paneller(L, w, h)
R["P10"] = P10()
def algsise(x, y, kapak, boru):
    w, h = 170, 330; P = f"M{x-34} {y-h}V{y-h+34}C{x-34} {y-h+74} {x-85} {y-h+70} {x-85} {y-h+124}V{y-18}Q{x-85} {y} {x-67} {y}H{x+67}Q{x+85} {y} {x+85} {y-18}V{y-h+124}C{x+85} {y-h+70} {x+34} {y-h+74} {x+34} {y-h+34}V{y-h}z"; yz = y - 196
    s = golge(x, y + 3, 96) + yol(P, "#eef7f4", k=0, c="none") + yol(f"M{x-81} {yz}V{y-20}Q{x-81} {y-5} {x-65} {y-5}H{x+65}Q{x+81} {y-5} {x+81} {y-20}V{yz}z", "#a5dc6a", "none", 0) + el(x, yz, 81, 10, "#bfe88d", "#fff", 2.5) + kabarcik(x - 70, yz + 20, x + 70, y - 14, 0)
    r = random.Random(int(x)); s += "".join(el(x + r.uniform(-72, 72), y - r.uniform(14, 180), 3.2, 2.4, "#6fae3a", "none", 0, .7) for _ in range(34))
    if boru: s += yol(f"M{x+12} {y-h-6}V{y-30}", c="#7b98a8", k=11) + yol(f"M{x+12} {y-h-6}V{y-30}", c="#f2f9fc", k=6) + dik(x + 1, y - 40, 22, 26, "#b9c4cb", 5, k=2.5) + "".join(el(x + 12 + a, y - b, q, renk="#f6fff0", c="#6b9a3e", k=1.8) for a, b, q in ((-20, 60, 7), (22, 86, 8), (-26, 110, 6), (26, 132, 7), (-14, 152, 8), (30, 168, 5), (-30, 176, 6)))
    s += yol(P, "none", k=4.5) + cizgi(x - 62, y - h + 140, x - 62, y - 30, "#fff", 9, op=.6) + dik(x - 42, y - h - 26, 84, 42, kapak, 6, k=3.5) + "".join(cizgi(x - 28 + i * 14, y - h - 18, x - 28 + i * 14, y - h + 8, "#000", 2.5, op=.25) for i in range(5)) + (el(x + 12, y - h - 26, 8, 4, "#2b3036", "none", 0) if boru else "")
    return s
def pompa(x, y): return golge(x, y + 2, 56) + yol(f"M{x-52} {y}V{y-34}Q{x-48} {y-62} {x-18} {y-62}H{x+22}Q{x+52} {y-60} {x+52} {y-30}V{y}z", "#fbfcfd", k=3.5) + "".join(cizgi(x - 26 + i * 13, y - 44, x - 26 + i * 13, y - 24, "#8b98a4", 4) for i in range(4)) + dik(x + 50, y - 32, 14, 12, "#8b98a4", 2, k=2.5) + el(x + 36, y - 12, 4, renk="#5fa653", k=1.5)
def hortum(p): return yol(p, c="#7b98a8", k=11) + yol(p, c="#f2f9fc", k=6)
def P18():
    W, H = 1800, 900; s = dik(0, 0, W, H, "#f3ecd8", c="none", k=0) + dik(0, 600, W, 300, "#e9edf0", c="none", k=0) + cizgi(0, 600, W, 600, K, 3) + pencere(70, 50, 1060, 430)
    s += dik(0, 850, W, 50, "#c3ccd2", k=3) + isikdemeti([(90, 70), (1110, 70), (1290, 850), (20, 850)], .3)
    s += f'<linearGradient id="kr" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#141a2c" stop-opacity="0"/><stop offset=".55" stop-color="#141a2c" stop-opacity=".72"/><stop offset="1" stop-color="#141a2c" stop-opacity=".84"/></linearGradient>'
    X = (190, 610, 1010, 1600); Y = 800
    kz, ys = "#d8362c", "#3f9e46"
    s += dik(1210, 0, W - 1210, H, "url(#kr)", 0, "none", 0)
    for i, x in enumerate(X):
        b = i != 2
        if b:
            xp = x + (158 if i < 3 else 186); q = pompa(xp, Y) + hortum(f"M{xp+64} {Y-26}C{xp+110} {Y-40} {xp+80} {Y-230} {xp+20} {Y-330}S{x+16} {Y-470} {x+12} {Y-350}")
            s += q if i < 3 else ayna(q, x + 12)
        s += algsise(x, Y, kz if i in (0, 2) else ys, b)
    s += dik(1430, 330, 370, 520, "#141a2c", 0, "none", 0, .0) + dik(1210, 0, W - 1210, H, "url(#kr)", 0, "none", 0, .34)
    return W, H, s
R["P18"] = P18()
def P23():
    W, H = 1840, 800; s = tezgah(W, H, 440, "#b99468", "#e4f1ea", 50, damar=True) + "".join(dik(20 + i * 262, -20, 236, 360, "#f3fafb", 2, "#a3bfae", 4) for i in range(7)) + yol("M-10 340H1850", c="#a3bfae", k=10)
    for i in range(4):
        x = W * (i + .5) / 4 - 62; kir = i in (1, 3); kuru = i == 2; r = random.Random(30 + i)
        ic = "" if not kir else "".join(g(cokgen([(-9, 2), (-3, -6), (8, -4), (9, 4), (0, 7)], r.choice(["#c3ccd3", "#9aa6b0", "#e3e9ed"]), "#4a5560", 1.8), 82 * q * math.cos(t), 21 * q * math.sin(t) + 2, r.uniform(.8, 1.25), r.randint(0, 180)) for _ in range(24) for t, q in [(r.uniform(0, 6.3), r.uniform(.25, 1) ** .5)])
        s += saksi2(x, 690, 230, 176, kuru=kuru, ic=ic)
        rk, dm, sp = ("#58a84e", "#2f6a35", "#7ab86a") if i == 0 else ("#d8342b", "#8a1a18", "#b9574a")
        s += fasulye(x, 516, 260, 3, 98, rk, sap=sp, damar=dm, sark=(38 if kuru else 0), tohum=5)
        if not kuru: s += sulamakabi(x + 196, 690, .78, 1).replace("NONE", "") if False else ayna(sulamakabi(x + 186, 690, .66), x + 186)
    return W, H, s
R["P23"] = P23()
def P28():
    w, h = 600, 440; C = dict(m="#2f74d0", s="#f7cf2e", k="#dd362d", y="#43a047", p="#8e35b5"); D = ["mskymmskys", "mskympskys", "mskymmskys"]; L = []
    for i in range(3):
        s = dik(0, 0, w, h, ["#eceff1", "#eceff1", "#eceff1"][i], c="none", k=0); N = []
        for j in range(10): t = math.pi * (1 - (j + .5) / 10) ; N.append((300 + 238 * math.cos(math.pi - (j + .5) * math.pi / 10), 120 + 238 * math.sin((j + .5) * math.pi / 10) * 1.05))
        s += yol("M" + "L".join(f"{a:.0f} {b:.0f}" for a, b in [(62, 40)] + N + [(538, 40)]), c="#15181c", k=6) + el(62, 38, 8, renk="#15181c", c="none", k=0) + el(538, 38, 8, renk="#15181c", c="none", k=0)
        for (a, b), z in zip(N, D[i]): s += el(a + 5, b + 7, 35, renk="#000", c="none", k=0, op=.15) + el(a, b, 35, renk=C[z], k=3.5) + el(a - 11, b - 12, 10, 7, "#fff", "none", 0, .7)
        if i == 2: s += el(305, 206, 35, renk="#000", c="none", k=0, op=.15) + el(300, 199, 35, renk=C["p"], k=3.5) + el(289, 187, 10, 7, "#fff", "none", 0, .7) + g(sil([("M0-170C-26-150-36-80-34 4", 9), ("M0-170C26-150 36-80 34 4", 9), ("M0-172V-146", 15)], "#c3ccd3", 2.5), 300, 196, 1, 0)
        L.append(s)
    return paneller(L, w, h)
R["P28"] = P28()
def P46():
    W, H = 1800, 720; s = dik(0, 0, W, H, "#0e1217", c="none", k=0) + el(900, 380, 1100, 420, "#181f27", "none", 0)
    s += '<radialGradient id="p1"><stop offset="0" stop-color="#7dff8a" stop-opacity=".42"/><stop offset="1" stop-color="#3bff5a" stop-opacity="0"/></radialGradient><radialGradient id="p2"><stop offset="0" stop-color="#d9ffd6" stop-opacity="1"/><stop offset=".35" stop-color="#4dff62" stop-opacity=".9"/><stop offset="1" stop-color="#1fff43" stop-opacity="0"/></radialGradient>'
    for i in range(3):
        x = W * (i + .5) / 3 - 62; y = 370; r = 210; q = random.Random(9); P = []
        if i == 2: s += el(x, y, 300, renk="url(#p1)", c="none", k=0)
        s += el(x, y, r, renk="#aebcc4", c="#e9f2f7", k=5) + el(x, y, r * .91, renk="#9d9678", c="#6f7a80", k=2.5)
        while len(P) < 12:
            t, u = q.uniform(0, 6.3), q.uniform(0, 1) ** .5; p = (x + 158 * u * math.cos(t), y + 158 * u * math.sin(t))
            if all(math.hypot(p[0] - a, p[1] - b) > 66 for a, b in P): P.append(p)
        for a, b in P:
            if i == 1: s += el(a, b, 32, renk="url(#p1)", c="none", k=0)
            if i == 2: s += el(a, b, 52, renk="url(#p2)", c="none", k=0)
            s += el(a, b, 15, renk=["#f3e8c8", "#b4d69a", "#e4ffdc"][i], c=["#a89a70", "#6fa35c", "#28d948"][i], k=2.5)
        s += yol(f"M{x-160} {y-104}A192 192 0 0 1 {x-52} {y-184}", c="#fff", k=9, op=.55)
        vx, vy = x + 262, 560; s += dik(vx - 34, vy - 124, 68, 124, "#dcecf5", 12, "#e9f2f7", 3.5, .35) + dik(vx - 30, vy - 88, 60, 84, "#8fcdf0", 9, "none", 0, .85) + el(vx, vy - 88, 30, 6, "#c4e6f8", "none", 0) + dik(vx - 26, vy - 158, 52, 36, "#5b6b78", 5, "#e9f2f7", 3) + cizgi(vx - 22, vy - 110, vx - 22, vy - 18, "#fff", 5, op=.7)
    return W, H, s
R["P46"] = P46()
def pirincfide(x, y, h, t):
    r = random.Random(t); s = ""
    for dx, k in ((-30, .8), (28, .84), (-13, 1.0), (14, .95)): s += yol(f"M{x-4} {y}Q{x+dx*.2-4} {y-h*k*.6} {x+dx} {y-h*k}Q{x+dx*.35+5} {y-h*k*.5} {x+4} {y}z", r.choice(["#6cbb4f", "#5aa845", "#7cc75e"]), "#2f6a35", 2)
    return s
def P50():
    W, H = 1840, 860; s = dik(0, 0, W, H, "#f3ecd8", c="none", k=0) + pencere(80, 40, 1090, 360)
    s += dik(0, 700, W, 160, "#e0d3ba", c="none", k=0) + cizgi(0, 700, W, 700, K, 2, op=.4)
    s += dik(60, 590, 46, 250, "#a87b52") + dik(1734, 590, 46, 250, "#a87b52") + dik(900, 590, 46, 250, "#a87b52") + dik(0, 500, W, 80, "#cfa172", k=3) + dik(0, 578, W, 34, "#a87b52", k=3) + isikdemeti([(100, 60), (1150, 60), (1320, 700), (10, 700)], .27)
    s += '<linearGradient id="krp" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#141a2c" stop-opacity="0"/><stop offset=".5" stop-color="#141a2c" stop-opacity=".7"/><stop offset="1" stop-color="#141a2c" stop-opacity=".82"/></linearGradient>' + dik(1240, 0, 600, H, "url(#krp)", 0, "none", 0)
    X = (220, 620, 1020, 1620)
    for i, x in enumerate(X):
        rk, ky, ac = (("#3f7fd0", "#2a5a9a", "#7fb0ea") if i in (0, 3) else ("#ef8a2b", "#b85f12", "#f9b878")); tuz = i in (1, 3); a = 170
        s += golge(x, 566, 186) + cokgen([(x - a + 20, 462), (x + a - 20, 462), (x + a, 508), (x - a, 508)], "#4b3425" if not tuz else "#7a614c", k=3.5)
        r = random.Random(i)
        if tuz: s += "".join(yol(f"M{x+u-26} {v}q8-9 20-5t18-1q14 2 12 8q-14 7-28 3t-22-5z", "#fdfdfb", "#c9cfd3", 1.6) for u, v in ((-122, 474), (-60, 468), (8, 473), (76, 469), (126, 478), (-136, 496), (-84, 492), (-20, 496), (44, 491), (104, 497))) + "".join(el(x + r.uniform(-150, 150), r.uniform(466, 503), 3, 2, "#fff", "#c9cfd3", 1) for _ in range(40))
        else: s += "".join(el(x + r.uniform(-148, 148), r.uniform(466, 503), 3.5, 2.2, r.choice(["#2f2018", "#6d4f3a", "#8fb6cc"]), "none", 0) for _ in range(50))
        for u in range(2):
            for v in range(6): s += pirincfide(x + (-122 + v * 49) * (1 if u else .94), 480 + u * 20, 104, i * 12 + u * 6 + v)
        s += dik(x - a - 6, 502, 2 * a + 12, 16, ac, 5) + yol(f"M{x-a} 518H{x+a}L{x+a-12} 566H{x-a+12}z", rk, k=3.5) + "".join(cizgi(x - 120 + j * 60, 528, x - 118 + j * 59, 556, ky, 4) for j in range(5))
    s += dik(1240, 0, 600, H, "url(#krp)", 0, "none", 0, .34)
    return W, H, s + sulamakabi(560, 822, 1.05)
R["P50"] = P50()
def etuv(x, y, renk):
    s = golge(x, y + 3, 165) + dik(x - 150, y - 370, 300, 370, "#eef1f3", 12, k=4) + dik(x - 150, y - 370, 300, 62, renk, 12, k=4) + dik(x - 122, y - 354, 96, 30, "#26323d", 4) + "".join(el(x + 30 + i * 40, y - 339, 12, renk="#f4f6f8", k=2.5) for i in range(3))
    s += dik(x - 126, y - 292, 252, 262, "#c9d2d9", 8, k=3) + dik(x - 106, y - 272, 212, 222, "#dbeaf2", 4, k=3) + "".join(cizgi(x - 104, y - q, x + 104, y - q, "#7b8791", 4) for q in (200, 130)) + cokgen([(x - 80, y - 268), (x - 30, y - 268), (x - 90, y - 60), (x - 104, y - 60), (x - 104, y - 190)], "#fff", "none", 0, .5)
    return s + dik(x + 110, y - 200, 13, 80, "#5b6770", 5, k=2.5) + dik(x - 130, y - 6, 36, 12, "#4a5560", 3) + dik(x + 94, y - 6, 36, 12, "#4a5560", 3)
def P51():
    W, H = 1860, 780; s = tezgah(W, H, 220, "#e6eaec", "#cddbe6", 48, "#c9d0d5")
    for i in range(6): s += kavanoz(100 + (i % 3) * 160, 420 + (i // 3) * 270, 136, 196, 0, kapak="#7b8791")
    r = random.Random(4)
    for i in range(17):
        x = 640 + r.uniform(-82, 82); y = 350 + r.uniform(-44, 40); s += g(cokgen([(-26, -15), (18, -20), (28, 8), (-14, 18)], r.choice(["#ffffff", "#d7ecf6", "#f7fbfd", "#c4e0ee"]), "#7b98a8", 2.5, .92) + cizgi(-10, -8, 10, 2, "#fff", 3), x, y, r.uniform(.8, 1.1), r.randint(0, 180))
    s += terazi(660, 690, 250, 84) + sise(890, 470, 120, 260, .72, "#ece3a2", "#4a5560") + damlalik(775, 706, .95, 80) 
    s += termometre(1045, 700, 400, .4) + sise(1136, 500, 126, 300, .85, "#b9e2f6", "#3f8fe0", etiket="#ffffff") + etuv(1375, 640, "#8fa3b3") + etuv(1700, 640, "#8fa3b3")
    return W, H, s
R["P51"] = kirpy(P51(), 70, 780)
def P61():
    w, h = 600, 720; L = []
    for k in range(3):
        r = random.Random(6); s = dik(0, 0, w, 150, "#cfe6f3", c="none", k=0) + yol(f"M0 150V104Q90 70 180 104T360 96T600 100V150z", "#a6cf87", "none", 0) + dik(0, 640, w, 80, "#8cbf6a", c="none", k=0) + cizgi(0, 640, w, 640, K, 2)
        s += dik(30, 130, 540, 540, "#4a3323", 0, k=5)
        for _ in range(170): s += el(round(r.uniform(42, 558)), round(r.uniform(190, 660)), round(r.uniform(3, 9), 1), round(r.uniform(2, 6), 1), r.choice(["#6d4f3a", "#35241a", "#80644f", "#5b7a3a", "#a8703a"]), "none", 0)
        s += "".join(yaprak(a, b, q, d, c) for a, b, q, d, c in ((90, 250, 46, 70, "#8a7a35"), (520, 270, 44, -60, "#9c6a2e"), (300, 640, 46, 80, "#7f8a3c"), (80, 600, 40, 40, "#9c6a2e"), (510, 610, 42, 110, "#8a7a35")))
        s += yol("M32 186Q120 164 210 184T400 178T568 184V132H32z", "#dbeaf2", "none", 0) + yol("M32 186Q120 164 210 184T400 178T568 184", c="#2f2018", k=4)
        for y in (230, 330, 430, 530, 630): s += dik(10, y - 60, 28, 78, "#b98d5c", 2) + dik(562, y - 60, 28, 78, "#b98d5c", 2)
        s += dik(8, 648, 584, 30, "#a87b52", 3) + dik(6, 104, 588, 30, "#b98d5c", 3) + dik(16, 130, 26, 520, "#a87b52", 2) + dik(558, 130, 26, 520, "#a87b52", 2)
        # biyoplastik bardak
        B = "M108 300L128 520Q190 536 252 520L272 300z"; iz = f"bio{k}"
        if k == 0: s += yol(B, "#fbfaf2", k=4) + el(190, 300, 82, 16, "#e9e6d8", k=4) + yol("M118 340Q190 360 262 340M122 366Q190 386 258 366", c="#c9c4b0", k=3) + cizgi(134, 390, 142, 500, "#d9d5c4", 8)
        elif k == 1:
            s += yol("M114 372L132 356L146 378L160 344L176 372L190 352L204 392L196 420L214 436L206 470L226 486L222 524Q170 532 128 520z", "#f4f0de", k=3.5) + yol("M150 378L158 420L146 446L160 482M182 380L176 412L188 440M206 470L186 484L190 510", c="#5b4a35", k=3)
            s += "".join(yol(p, "#4a3323", K, 2.5) for p in ("M132 408q14-10 20 4t-8 18q-16 0-12-22z", "M166 446q16-6 20 8t-14 16q-14-6-6-24z", "M140 484q12-6 16 6t-12 12q-12-6-4-18z")) + cokgen([(240, 420), (256, 412), (254, 440)], "#f4f0de", k=2.5) + cokgen([(246, 480), (262, 474), (258, 498), (244, 496)], "#f4f0de", k=2.5)
        else: s += "".join(cokgen([(x + a * b, y + c * b) for a, c in q], "#f4f0de", k=2.5) for x, y, b, q in ((140, 500, 1, [(-10, -6), (6, -10), (11, 5), (-4, 9)]), (186, 512, .9, [(-12, 0), (0, -9), (12, 3), (2, 9)]), (230, 492, .8, [(-8, -8), (8, -5), (5, 8), (-9, 5)]), (166, 460, .7, [(-9, -4), (7, -8), (9, 6)]), (214, 444, .6, [(-9, -4), (7, -8), (9, 6), (-5, 8)])))
        s += yol("M328 300L348 520Q410 536 472 520L492 300z", "#cfe6f2", k=4, op=.93) + el(410, 300, 82, 16, "#e9f5fb", k=4) + yol("M333 340Q410 360 487 340M336 366Q410 386 484 366", c="#7b98a8", k=3) + cizgi(354, 392, 362, 500, "#fff", 11, op=.9) + cizgi(456, 392, 450, 480, "#fff", 6, op=.7)
        s += solucan(110, 590, .8, 10) + solucan(420, 596, .85, -16, "M-50 0C-34 22-8 24 0 4S30-22 50-6") + solucan(300, 236, .7, 24) + ("" if k == 0 else solucan(296, 420, .7, 80))
        L.append(s)
    return paneller(L, w, h)
R["P61"] = P61()
if __name__ == "__main__": bas(__file__, R)
