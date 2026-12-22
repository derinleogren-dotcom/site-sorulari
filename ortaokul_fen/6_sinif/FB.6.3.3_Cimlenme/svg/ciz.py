import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
R = {}
def _bez(P, kapali=True):
    n = len(P); q = lambda i: P[i % n] if kapali else P[max(0, min(n - 1, i))]
    return [(q(i), tuple(q(i)[j] + (q(i+1)[j] - q(i-1)[j]) / 6 for j in (0, 1)), tuple(q(i+1)[j] - (q(i+2)[j] - q(i)[j]) / 6 for j in (0, 1)), q(i+1)) for i in range(n if kapali else n - 1)]
def eg(P, renk="none", c=K, k=3, op=1, kapali=True, ek=""):
    """Noktalardan geçen yumuşak eğri."""
    B = _bez(P, kapali); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return yol(d + ("z" if kapali else ""), renk, c, k, op, ek)
def ornek(P, adim=12, kapali=True):
    """Eğri boyunca (x, y, normal açısı) örnekleri."""
    L = []
    for a, b, c, d in _bez(P, kapali):
        m = max(1, round(math.dist(a, d) / adim))
        for i in range(m):
            t = i / m; u = 1 - t
            x, y = (u**3*a[j] + 3*u*u*t*b[j] + 3*u*t*t*c[j] + t**3*d[j] for j in (0, 1))
            dx, dy = (3*u*u*(b[j]-a[j]) + 6*u*t*(c[j]-b[j]) + 3*t*t*(d[j]-c[j]) for j in (0, 1)); L.append((x, y, math.atan2(dy, dx) - math.pi / 2))
    return L
def icinde(P, x, y):
    s = False; n = len(P)
    for i in range(n):
        (a, b), (c, d) = P[i], P[i - 1]
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a: s = not s
    return s
def benek(P, n, tohum=1, r=(2, 5), renk="#000", op=.2, pay=.9):
    """Kapalı şeklin içine rastgele tanecik."""
    q = random.Random(tohum); X = [a for a, b in P]; Y = [b for a, b in P]; cx, cy = sum(X) / len(X), sum(Y) / len(Y); s = ""
    I = [(cx + (a - cx) * pay, cy + (b - cy) * pay) for a, b in P]
    while n:
        x, y = q.uniform(min(X), max(X)), q.uniform(min(Y), max(Y))
        if icinde(I, x, y): s += el(round(x), round(y), round(q.uniform(*r), 1), renk=renk, c="none", k=0, op=op); n -= 1
    return s
def kirp(P, ic):
    i = _id2(); B = _bez(P); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return f'<clipPath id="{i}"><path d="{d}z"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
_m = [0]
def _id2(): _m[0] += 1; return f"k{_m[0]}"

def pamuk(x, y, w, h, t=1, renk="#ffffff", golg="#d5dfe5", c="#9fb0bb"):
    """Yandan pamuk yığını: (x,y) taban ortası."""
    q = random.Random(t); n = max(5, round(w / 46)); a = w / 2
    P = [(x - a, y - 2), (x - a - 4, y - h * .55)] + [(x - a + w * (i + .5) / n, y - h * (1 + q.uniform(-.09, .09)) - (7 if i % 2 else 0)) for i in range(n)] + [(x + a + 4, y - h * .55), (x + a, y - 2)]
    s = eg(P, renk, c, 3)
    return s + "".join(yol(f"M{q.uniform(x-a*.9, x+a*.75):.0f} {y-q.uniform(h*.15, h*.7):.0f}q{q.randint(8,18)}-{q.randint(8,14)} {q.randint(24,40)} 0", c=golg, k=3) for _ in range(int(w / 26)))
def damla(x, y, b=1, renk="#8fcdf0"): return g(yol("M0-14C7-4 11 2 11 8A11 11 0 0 1-11 8C-11 2-7-4 0-14z", renk, "#4d8fb8", 2) + el(-4, 7, 2.5, 4, "#fff", "none", 0, .9), x, y, b)
def kokcuk(P, k=9):
    """Beyaz kök: noktalardan geçen, ucu ince."""
    return eg(P, c="#a08a5c", k=k + 4, kapali=False) + eg(P, c="#fffbee", k=k, kapali=False)

# ---------------------------------------------------------------- P03 barbunya
W, H = 1600, 860
Y0 = [(20,-318),(-110,-318),(-232,-232),(-290,-50),(-250,160),(-130,290),(20,318),(132,262),(152,150),(98,46),(94,-54),(146,-150),(132,-262)]
def yarim(x, y, yon, ic):
    P = [(a * yon, b) for a, b in Y0]; d, u = grad("#fffaea", "#ecd9ab", "r"); m = -70 * yon
    ks = [(m + (a - m) * 1.075, b * 1.065) for a, b in P]
    s = eg([(a + 10, b + 20) for a, b in ks], "#000", "none", 0, .16) + eg(ks, "#a5563c", "#5a2817", 4) + d + eg(P, u, "#9b8450", 4)
    s += eg([(m + (a - m) * .86, b * .86) for a, b in P], "none", "#dcc78f", 4, .7) + yol(f"M{-230*yon} -100C{-216*yon} -180 {-170*yon} -236 {-110*yon} -262", c="#fff", k=14, op=.9)
    return g(s + ic, x, y)
s = duvar(W, H, "#e9f0f2") + dik(40, 40, W - 80, H - 80, "#f8fafa", 30, c="#c4d0d5")
em = eg([(132,30),(112,-30),(84,-76),(40,-104),(4,-98),(-2,-70),(28,-50),(58,-20),(84,26),(104,74),(126,92),(140,70)], "#f3f0b8", "#7f8a3c", 4)
em += g(yol("M0 0C-34-14-50-54-34-104C-4-84 10-40 0 0z", "#d9e69a", "#7f8a3c", 3.5) + yol("M-4-10C-16-40-24-66-30-88M-12-40L-32-52M-18-62L-34-74", c="#7f8a3c", k=2.5), 18, -78, 1.15, -52) + g(yol("M0 0C-34-14-50-54-34-104C-4-84 10-40 0 0z", "#e8efb4", "#7f8a3c", 3.5) + yol("M-4-10C-16-40-24-66-30-88M-12-40L-32-52M-18-62L-34-74", c="#7f8a3c", k=2.5), 34, -88, 1.1, -10)
s += yarim(480, 430, 1, g(em, 4, 0, .84))
# soyulmuş kabuk: sağ yarımın dış kenarından kıvrılan parça
s += yarim(1050, 430, -1, "")
s += yol("M1318 300C1372 330 1416 402 1410 480C1404 560 1350 640 1268 700C1300 640 1312 560 1322 500C1332 430 1330 360 1318 300z", "#bb6a4c", "#5a2817", 4) + yol("M1346 350C1376 400 1382 480 1358 560C1346 600 1326 634 1306 660", c="#e0a184", k=5, op=.8) + "".join(el(a, b, 6, 10, "#7d3320", "none", 0, .8) for a, b in ((1384, 440), (1368, 520), (1386, 484), (1344, 590), (1362, 400)))
s += isaret("yildiz", 760, 105, 566, 420, 34) + isaret("ucgen", 1130, 780, 1070, 560, 34) + isaret("daire", 1500, 250, 1392, 450, 32)
R["P03"] = (W, H, s)

# ---------------------------------------------------------------- P08 üç kavanoz mutfakta
def nohut(x, y, r=13): return el(x, y, r, r * .93, "#e3bd74", "#8a6530", 2.5) + yol(f"M{x-r*.5} {y-r*.2}Q{x} {y+r*.4} {x+r*.3} {y-r*.5}", c="#b48b47", k=2)
def nkav(x, y): return kavanoz(x, y, 150, 190, 0, kapak="#d8a13a", ic=pamuk(x, y - 5, 126, 48, 2) + "".join(nohut(x + a, y - 60 + b) for a, b in ((-44, 4), (-15, -2), (15, -2), (44, 4), (-30, 16), (0, 18), (30, 16))) + damla(x - 52, y - 24, .5) + damla(x + 52, y - 22, .5))
W, H = 1800, 860
s = duvar(W, H, "#f7efe0") + "".join(cizgi(x, 0, x, 770, "#ebdfc8", 3) for x in range(0, W, 120)) + "".join(cizgi(0, y, W, y, "#ebdfc8", 3) for y in range(50, 770, 120)) + dik(0, 770, W, 90, "#c9a27a", c="none", k=0) + cizgi(0, 770, W, 770, K, 3)
d, u = grad("#cfeafa", "#8fc4e8")
s += golge(370, 800, 270) + dik(230, 40, 370, 760, "#eef2f5", 18, k=5) + d + dik(256, 66, 318, 706, u, 8) + el(415, 66, 120, 14, "#fff", "none", 0, .9) + yol("M330 68L262 420H568L500 68z", "#fff", "none", 0, .28)
s += "".join(dik(258, y, 314, 12, "#f4fbff", 3, c="#6fa9c9") for y in (300, 560)) + dik(272, 640, 286, 122, "#dff2fb", 8, c="#6fa9c9", op=.8) + dik(380, 654, 70, 14, "#6fa9c9", 6, c="none")
s += yol("M230 46L70 84V816L230 794z", "#e2e8ec", k=5) + yol("M218 80L92 110V780L218 760z", "#f7fafb", k=3) + "".join(yol(f"M214 {y}L96 {y+26}v58L214 {y+58}z", "#cfe3ee", k=3) for y in (240, 470, 650)) + sise(150, 512, 46, 120, .7, "#f3f3ee", "#5aa469") + el(330, 286, 26, 22, "#e56b4c") + el(500, 288, 22, 20, "#f0b440") + dik(300, 246 - 8, 0, 0)
s += nkav(415, 560) + "".join(yol(f"M{a} {b}v26M{a-11} {b+6}l22 14M{a+11} {b+6}l-22 14", c="#ffffff", k=3.5) for a, b in ((292, 400), (536, 384), (300, 470), (540, 470), (420, 330)))
# raf
s += dik(740, 470, 420, 26, "#a8744a", 4, k=4) + yol("M790 496V560Q790 566 796 560L836 498M1110 496V560Q1110 566 1104 560L1064 498", "#8a5a36", K, 3) + nkav(950, 470) + sise(800, 470, 60, 150, .8, "#e0b13e", "#5a3a22") + dik(1060, 390, 74, 80, "#6f9fb8", 6) + dik(1052, 376, 90, 18, "#4f7f99", 5)
s += dik(740, 600, 420, 170, "#d8c2a0", 4, k=4) + cizgi(950, 600, 950, 770, K, 3) + el(930, 684, 7, renk="#8a5a36") + el(970, 684, 7, renk="#8a5a36") + dik(726, 584, 448, 20, "#8d99a3", 4)
# radyatör
s += dik(1300, 66, 380, 250, "#cfe8f6", 6, c="#fff", k=16) + dik(1300, 66, 380, 250, "none", 6, k=3) + cizgi(1490, 66, 1490, 316, "#fff", 12) if False else ""
s += golge(1500, 802, 200) + "".join(dik(1316 + i * 46, 470, 40, 310, "#f7f7f4", 16, k=4) + cizgi(1328 + i * 46, 500, 1328 + i * 46, 750, "#d8dcdc", 6) for i in range(8)) + dik(1300, 510, 400, 18, "#e8eaea", 6) + dik(1300, 720, 400, 18, "#e8eaea", 6) + dik(1690, 724, 50, 14, "#aab4bc", 3) + dik(1676, 500, 34, 38, "#d9583c", 6) + dik(1302, 456, 396, 18, "#eceeed", 6)
s += nkav(1500, 456) + "".join(yol(f"M{x} 446q-15-24 0-48t0-48", c="#e8763a", k=7, op=.8) for x in (1336, 1376, 1624, 1664)) + "".join(yol(f"M{x} 640q-13-22 0-44t0-44", c="#e8763a", k=6, op=.7) for x in (1258, 1284))
R["P08"] = (W, H, s)

# ---------------------------------------------------------------- P12 eğimli tarla
W, H = 1800, 860
bugday = lambda x, y, a=0, b=1, renk="#dcae5c": g(el(0, 0, 21, 12, renk, "#7d5820", 3) + yol("M-14-1Q0 5 15-1", c="#7d5820", k=2.5), x, y, b, a)
yu = lambda x: 330 + 210 * (1 / (1 + math.exp(-(x - 720) / 130)))
d, u = grad("#a9d8f2", "#eaf6fb"); d2, u2 = grad("#8f6239", "#74492a")
yuz = [(x, round(yu(x) + 5 * math.sin(x / 31))) for x in range(-20, W + 40, 20)]
su_y = 476; bx = next(x for x, y in yuz if y > su_y)
s = d + dik(0, 0, W, H, u, c="none", k=0) + gunes(905, 104, 58) + bulut(330, 100, .9) + bulut(1480, 110, .9)
s += d2 + yol("M" + "L".join(f"{x} {y}" for x, y in yuz) + f"L{W+20} {H+20}L-20 {H+20}z", u2, "#3d2716", 4)
# suya doymuş bölge
i = _id2(); s += f'<clipPath id="{i}"><path d="M{"L".join(f"{x} {y}" for x, y in yuz)}L{W+20} {H+20}L-20 {H+20}z"/></clipPath><g clip-path="url(#{i})">' + yol(f"M{bx-30} 440C{bx-20} 560 {bx+70} 720 {bx+60} 880H{W+20}V440z", "#3b2a20", "none", 0) + yol(f"M{bx-30} 440C{bx-20} 560 {bx+70} 720 {bx+60} 880", c="#3b2a20", k=6) + yol(f"M{bx-30} 440H{W}V880H{bx+60}C{bx+70} 720 {bx-20} 560 {bx-30} 440z", "#2f5570", "none", 0, .38)
q = random.Random(8); T = []
def bos(x, y, r, L): return all(math.hypot(x - a, y - b) > r + c + 5 for a, b, c in L)
tohS = [90 + i * 108 for i in range(6)]; tohG = [bx + 130 + i * 118 for i in range(7)]
yas = [(x, yu(x) + 62, 34) for x in tohS] + [(x, yu(x) + 46, 34) for x in tohG]
for _ in range(1500):
    x, y, r = q.randint(0, W), q.randint(340, H), q.randint(9, 25)
    if y < yu(x) + r + 12 or not bos(x, y, r, T + yas) or any(abs(x - a) < 16 and y < yu(a) + 62 for a in tohS): continue
    T.append((x, y, r)); kuru = x < bx - 10 + max(0, y - 480) * .22
    P = [(x + r * q.uniform(.75, 1.15) * math.cos(j * math.pi / 4), y + r * .8 * q.uniform(.75, 1.15) * math.sin(j * math.pi / 4)) for j in range(8)]
    s += eg(P, q.choice(["#a87646", "#b5844f", "#99693d"]) if kuru else q.choice(["#4a3527", "#533c2c"]), "#5a3820" if kuru else "#2a1c14", 2.5)
hava = [(x, y) for x, y in ((q.randint(10, bx - 20), q.randint(380, H - 10)) for _ in range(900)) if y > yu(x) + 26 and bos(x, y, 8, T + yas)]
for x, y in hava[:150]: s += el(x, y, q.randint(6, 9), q.randint(4, 7), "#fdf6e8", "#6b4526", 1.5)
s += '</g>'
d3, u3 = grad("#8fcdee", "#5ba0cc"); s += d3 + yol(f"M{bx-4} {su_y}H{W+20}V600" + "L" + "L".join(f"{x} {y}" for x, y in yuz[::-1] if x >= bx - 4) + "z", u3, "#3c7ba5", 3, .82) + "".join(yol(f"M{x} {su_y+q.randint(14,40)}q18-8 36 0t36 0", c="#fff", k=3, op=.75) for x in range(int(bx) + 60, W - 60, 150)) + cizgi(bx, su_y, W, su_y, "#e4f5fd", 4)
for j, x in enumerate(tohS):
    y = yu(x) + 62; h = (128, 116, 134, 120, 112, 118)[j]
    s += "".join(kokcuk([(x + a * .2, y + 6), (x + a * .7, y + 30), (x + a, y + b)], 4) for a, b in ((-26, 58), (2, 74), (28, 56)))
    s += yol(f"M{x} {y-6}V{y-62}", c="#6f9a45", k=11) + yol(f"M{x} {y-6}V{y-62}", c="#cfe3a0", k=6)
    for a, l in ((-1, .8), (1, 1), (-.25, 1.15)): s += yol(f"M{x-4} {y-52}C{x+a*6:.0f} {y-62-h*l*.5:.0f} {x+a*16:.0f} {y-62-h*l*.8:.0f} {x+a*44:.0f} {y-62-h*l:.0f}C{x+a*28+6:.0f} {y-62-h*l*.7:.0f} {x+a*14+6:.0f} {y-62-h*l*.4:.0f} {x+5} {y-52}z", "#79b84f", "#35683a", 2.5)
    s += bugday(x, y, -20 + j * 9)
for j, x in enumerate(tohG):
    cur = j in (1, 4, 6); y = yu(x) + 46; s += bugday(round(x), round(y), (8, -14, 20, -6, 12, -18, 4)[j], 1.34, "#8a7a55" if cur else "#e6c582")
    if cur: s += "".join(el(round(x) + a, round(y) + b, r, renk="#46523c", c="none", k=0, op=.85) for a, b, r in ((-12, -4, 5), (4, 5, 6), (14, -3, 4))) + "".join(yol(f"M{x+a:.0f} {y-14:.0f}q{a//3}-10 {a//2}-16", c="#b9bfae", k=2) for a in (-14, -4, 8, 16))
R["P12"] = (W, H, s)

# ---------------------------------------------------------------- P22 kapaklı/kapaksız
def mercimek(x, y, b=1): return g(el(0, 0, 21, 13, "#b98a4a", "#6b4820", 2.5) + el(-4, -3, 9, 4, "#dcb576", "none", 0, .9), x, y, b)
YER = [(-206,-8),(-140,-40),(-128,22),(-66,-8),(-60,54),(-24,-58),(8,18),(52,-34),(72,60),(110,8),(158,-42),(196,14),(142,46),(-6,-18+0)]
def kap(yas):
    q = random.Random(5); s = duvar(780, 600, "#fdf3d9") + yol("M430-10H790V230z" if yas else "M-10-10H420L-10 260z", "#fff4b8", "none", 0, .0)
    s += gunes(690, 84, 44) + dik(0, 250, 780, 350, "#d9ad7c", c="none", k=0) + cizgi(0, 250, 780, 250, K, 3) + "".join(yol(f"M0 {y}q200 {r} 390 0t390 0", c="#bd8f5c", k=3, op=.55) for y, r in ((300, 8), (560, -8)))
    cx, cy = 390, 390; rx, ry = 300, 118
    s += el(cx + 8, cy + 74, rx, ry * .82, "#000", "none", 0, .2) + yol(f"M{cx-rx} {cy}V{cy+44}A{rx} {ry} 0 0 0 {cx+rx} {cy+44}V{cy}z", "#dcecf5", K, 4, .9) + el(cx, cy, rx, ry, "#e9f3f8", K, 4)
    n = 26; k = .93 if yas else .8
    P = [(cx + rx * k * (1 + (q.uniform(-.015, .02) if yas else q.uniform(-.075, .06))) * math.cos(i * 2 * math.pi / n), cy + 6 + ry * k * (1 + (q.uniform(-.02, .02) if yas else q.uniform(-.1, .08))) * math.sin(i * 2 * math.pi / n)) for i in range(n)]
    s += eg([(a, b + 14) for a, b in P], "#9fb6c4" if yas else "#b9a988", "none", 0, .8) + eg(P, "#d6e9f3" if yas else "#f3ead2", "#7f9fb2" if yas else "#b5a278", 4)
    if yas: s += benek(P, 26, 3, (4, 9), "#ffffff", .9, .86) + "".join(yol(f"M{q.randint(150,560)} {q.randint(330,460)}q24-10 52 0", c="#fff", k=5, op=.9) for _ in range(9)) + el(cx - 150, cy + 58, 66, 14, "#a9d4ea", "none", 0, .8) + el(cx + 160, cy - 56, 60, 12, "#a9d4ea", "none", 0, .8)
    else:
        s += "".join(yol(f"M{x} {y}l{q.randint(18,30)} {q.randint(-14,10)}l{q.randint(12,24)} {q.randint(4,18)}l{q.randint(12,26)} {q.randint(-12,6)}", c="#c9b68c", k=3) for x, y in ((210, 360), (340, 318), (470, 440), (300, 450), (520, 340), (400, 400), (190, 410)))
        for a in (-160, -110, -20, 30, 150): t = math.radians(a); X, Y = cx + rx * k * math.cos(t), cy + 6 + ry * k * math.sin(t); s += g(yol("M-34 6C-24-20 20-26 34-4C20-12-10-10-34 6z", "#fbf5e4", "#b5a278", 3), round(X), round(Y), 1, a + 90)
    for j, (a, b) in enumerate(sorted(YER[:12], key=lambda t: t[1])):
        x, y = cx + a, cy + b
        if yas and j not in (3, 9):
            f = 1 if j % 2 else -1; s += kokcuk([(x + f * 14, y + 4), (x + f * 32, y + 6), (x + f * 40, y + 20)], 5) + yol(f"M{x} {y-6}C{x-f*4} {y-34} {x+f*2} {y-44} {x-f*8} {y-58}", c="#4d7f38", k=8) + yol(f"M{x} {y-6}C{x-f*4} {y-34} {x+f*2} {y-44} {x-f*8} {y-58}", c="#a9d37f", k=4) + yaprak(x - f * 8, y - 56, 24, 46, "#79b84f") + yaprak(x - f * 8, y - 56, 24, -46, "#79b84f")
        elif not yas and j == 5: s += kokcuk([(x + 14, y + 4), (x + 28, y + 5), (x + 34, y + 13)], 5)
        s += mercimek(x, y)
    if yas:
        s += yol(f"M{cx-rx-8} {cy-4}C{cx-rx-4} {cy-150} {cx-150} {cy-206} {cx} {cy-206}C{cx+150} {cy-206} {cx+rx+4} {cy-150} {cx+rx+8} {cy-4}A{rx+8} {ry+4} 0 0 1 {cx-rx-8} {cy-4}z", "#d3ebf7", K, 4, 1, 'fill-opacity=".34"') + yol(f"M{cx-rx-8} {cy-4}A{rx+8} {ry+4} 0 0 0 {cx+rx+8} {cy-4}", c="#fff", k=5, op=.9) + el(cx, cy - 222, 30, 20, "#dcecf5", K, 4) + yol(f"M{cx-250} {cy-90}C{cx-226} {cy-140} {cx-190} {cy-164} {cx-140} {cy-180}", c="#fff", k=11, op=.9)
        for a, b, c in ((-190,-120,.8),(-120,-160,.7),(-60,-172,.9),(10,-176,.75),(74,-166,.95),(134,-148,.7),(190,-118,.9),(232,-78,.75),(-232,-70,.7),(-150,-112,.6),(120,-104,.65),(-30,-134,.6),(44,-128,.6)): s += damla(cx + a, cy + b, c)
    else: s += yol(f"M{cx-rx} {cy}A{rx} {ry} 0 0 0 {cx+rx} {cy}", c="#fff", k=4, op=.8)
    return s
R["P22"] = paneller([kap(1), kap(0)], 780, 600)

# ---------------------------------------------------------------- P27 dört derinlik
W, H = 1600, 900; Yz = 282
bez = lambda x, y, r=24: el(x, y, r, r * .97, "#cfd98a", "#5e7330", 3.5) + el(x - r * .3, y - r * .35, r * .3, r * .2, "#fff", "none", 0, .7) + el(x + r * .4, y + r * .45, 5, 3.5, "#5e4322", "none", 0)
s = gok(W, H, Yz, "#a9d8f2", "#eef8fc", "#7d5535") + bulut(560, 90, .8) + bulut(1370, 110, 1)
q = random.Random(4); us = [(-20, Yz + 4)] + [(x, Yz + q.randint(-5, 5)) for x in range(20, W + 40, 44)]
al = [(x, Yz + 74 + q.randint(-7, 7)) for x in range(-20, W + 60, 60)]
dd, uu = grad("#80552f", "#5b3a20"); s += dd + yol("M" + "L".join(f"{a} {b}" for a, b in us) + f"L{W+20} {H+20}L-20 {H+20}z", uu, "#4d3421", 4)
s += yol("M" + "L".join(f"{a} {b}" for a, b in us) + "L" + "L".join(f"{a} {b}" for a, b in al[::-1]) + "z", "#dcc29a", "#b0925f", 2) + "".join(yol(f"M{x} {Yz+4}l{q.randint(-8,8)} 18l{q.randint(-10,10)} 16l{q.randint(-8,8)} 14", c="#a08252", k=3) for x in range(24, W, 58) if min(abs(x - c) for c in (200, 600, 1000)) > 30)
TT = [(200, Yz + 34, 60), (600, Yz + 170, 60), (1000, Yz + 330, 60), (1400, Yz + 540, 60)]; L = []
for _ in range(900):
    x, y, r = q.randint(0, W), q.randint(Yz + 95, H), q.randint(5, 16)
    if all(math.hypot(x - a, y - b) > r + c for a, b, c in L + TT) and not any(abs(x - a) < r + 22 and y < b for a, b, c in TT): L.append((x, y, r + 5)); s += el(x, y, r, r * .72, q.choice(["#94683e", "#4d3019", "#a87b4d", "#6e4727"]), "none", 0, .75)
s += bez(200, Yz + 34)
def kokler(x, y, l): return kokcuk([(x + 4, y + 18), (x + 8, y + l * .5), (x + 2, y + l)], 7) + "".join(kokcuk([(x + 6, y + l * t), (x + f * 22, y + l * t + 10), (x + f * 38, y + l * t + 26)], 3) for t, f in ((.4, -1), (.55, 1), (.72, -1)))
def surgun(x, y1, y2, c1, c2, k=9): return eg([(x, y1), (x - 5, y1 + (y2 - y1) * .33), (x + 5, y1 + (y2 - y1) * .66), (x, y2)], c=c1, k=k + 5, kapali=False) + eg([(x, y1), (x - 5, y1 + (y2 - y1) * .33), (x + 5, y1 + (y2 - y1) * .66), (x, y2)], c=c2, k=k, kapali=False)
y = Yz + 170; s += kokler(600, y, 120) + surgun(600, y - 16, Yz - 190, "#35683a", "#8fc763", 10)
for yy, bb in ((-60, 74), (-112, 66), (-158, 54)): s += yaprak(600, Yz + yy, bb, 62, "#6fb352") + yaprak(600, Yz + yy, bb, -62, "#6fb352")
s += yaprak(600, Yz - 186, 40, 14, "#8fc763") + yaprak(600, Yz - 186, 36, -24, "#8fc763") + bez(600, y, 23)
y = Yz + 330; s += kokler(1000, y, 104) + surgun(1000, y - 16, Yz - 12, "#9a9a58", "#f0efc0", 6) + g(yaprak(0, 0, 26, 30, "#dfe6a0") + yaprak(0, 0, 24, -34, "#dfe6a0"), 1000, Yz - 10) + bez(1000, y, 22)
y = Yz + 540; s += kokler(1400, y - 12, 74) + surgun(1400, y - 10, Yz + 196, "#9a9a58", "#f4f1cc", 5) + g(yaprak(0, 0, 22, 24, "#e9e8b4") + yaprak(0, 0, 20, -30, "#e9e8b4"), 1400, Yz + 198)
s += eg([(1377, y - 3), (1385, y - 14), (1396, y - 8), (1408, y - 15), (1422, y - 5), (1418, y + 9), (1404, y + 6), (1390, y + 11)], "#a89a5e", "#5e5226", 3.5) + yol(f"M1385 {y-4}q10 6 14-2t16 2M1392 {y+4}q8-5 20-1", c="#5e5226", k=2)
R["P27"] = (W, H, s)

# ---------------------------------------------------------------- P36 zımparalanan tohum
def zemin36(t): return duvar(780, 580, "#dfeef0") + pamuk(390, 640, 900, 220, t, "#fbfdfe", "#c9dbe4", "#94aab6") + "".join(el(x, y, 44, 9, "#bfe0f0", "none", 0, .9) for x, y in ((120, 490), (640, 500), (330, 545), (520, 556))) + "".join(damla(x, y, b) for x, y, b in ((80, 460, .8), (700, 462, .9), (590, 530, .7), (200, 540, .8)))
da, ua = grad("#b98a5c", "#6b4526", "r"); db, ub = grad("#8d6239", "#3f2716", "r")
s = zemin36(1) + el(392, 440, 160, 20, "#000", "none", 0, .16) + da + el(390, 288, 168, 160, ua, "#3f2716", 5)
s += yol("M262 220Q300 170 356 152", c="#fff", k=13, op=.4) + yol("M452 196C484 222 500 262 494 306C490 330 482 346 470 356C478 316 476 250 452 196z", "#f3e2b6", "#3f2716", 4) + yol("M424 196l34 26M428 226l40 22M432 258l40 14M430 290l42 6M430 322l38-6M424 350l34-16", c="#e9cfa2", k=4) + kokcuk([(484, 262), (540, 250), (598, 288), (620, 360), (606, 424)], 24)
s2 = zemin36(6) + el(392, 440, 92, 15, "#000", "none", 0, .2) + db + el(390, 350, 92, 89, ub, "#22140a", 5) + el(356, 306, 26, 16, "#fff", "none", 0, .85, 'transform="rotate(-35 356 306)"') + yol("M322 380Q340 414 376 424", c="#c9955c", k=5, op=.7) + damla(424, 280, 1.5) + damla(384, 268, 1.05) + damla(456, 330, 1.2) + damla(426, 340, .9) + damla(340, 344, 1.1)
R["P36"] = paneller([s, s2], 780, 580)

# ---------------------------------------------------------------- P39 dört bakla
BK = [(-150,0),(-134,-62),(-72,-102),(10,-112),(90,-100),(142,-54),(152,10),(122,70),(62,90),(-6,80),(-76,94),(-132,62)]
def bakla(b, renk, koyu, don=0, ek="", c="#5a4326", yas=.75):
    P = [(x * b, y * b * yas) for x, y in BK]; d, u = grad(renk, koyu, "r"); return P, d + eg(P, u, c, 5) + kirp(P, ek)
gobek = lambda b: g(yol("M-34 0C-30-13 30-13 34 0C28 9-28 9-34 0z", "#2f2219", "#1d140d", 2) + yol("M-22-3H20", c="#7d6a55", k=2.5), 0, 0, b)
def z39(t, z): return duvar(430, 460, z) + pamuk(215, 520, 560, 220, t, "#fbfdfe", "#c9dbe4", "#94aab6") + el(90, 428, 40, 8, "#bfe0f0", "none", 0, .9) + el(330, 440, 46, 8, "#bfe0f0", "none", 0, .9) + damla(46, 380, .8) + damla(388, 384, .8)
Z = "#eef0e4"
PK, k1 = bakla(.68, "#c9a873", "#8d6c40", yas=.58)
PK = [(-106,4),(-98,-16),(-80,-28),(-60,-31),(-40,-42),(-14,-42),(8,-48),(34,-44),(56,-42),(78,-30),(98,-20),(106,2),(94,20),(74,24),(52,33),(26,28),(0,34),(-30,28),(-56,34),(-82,26)]
d, u = grad("#c9a873", "#8d6c40"); k1 = d + eg(PK, u, "#5a4326", 4.5) + "".join(yol(p, c="#6e5230", k=3.5) for p in ("M-84-14Q-60-24-46-6T-10-14", "M-70 14Q-44 2-24 12T20 6", "M10-28Q26-10 48-18T86-16", "M36 8Q56-2 82 6", "M-30-34Q-24-20-6-18", "M-88 4Q-74-4-62 2")) + g(gobek(.6), 74, 2, 1, 70)
PL, l1 = bakla(1.02, "#e9e3b0", "#b4b16c"); parl = yol("M-112-20C-104-52-76-66-46-66", c="#fff", k=10, op=.75)
catlak = "M-6-76L6-50L-10-30L8-6L-4 16L6 34"
R["P39"] = paneller([
    z39(1, Z) + el(215, 330, 106, 12, "#000", "none", 0, .16) + g(k1, 215, 300),
    z39(2, Z) + el(215, 332, 146, 14, "#000", "none", 0, .16) + g(l1 + parl + g(gobek(1), 112, 8, 1, 78), 215, 260),
    z39(3, Z) + el(215, 332, 146, 14, "#000", "none", 0, .16) + g(kokcuk([(104, 40), (128, 84), (118, 128), (94, 158)], 19) + l1 + parl + yol("M120-46C92-24 84 14 98 58C112 62 122 56 128 44C114 16 114-16 134-32z", "#fbf6dc", "#5a4326", 4) + kokcuk([(108, 30), (124, 62), (126, 96)], 19), 215, 260),
    z39(4, Z) + el(215, 332, 146, 14, "#000", "none", 0, .16) + g(l1 + parl + g(gobek(1), 112, 8, 1, 78) + yol("M-30-74L-14-46L-32-22L-10 2L-24 28L-10 52L-8 26L8 2L-14-22L2-46L-20-76z", "#fbf6dc", "#5a4326", 3.5), 215, 260)], 430, 460)

# ---------------------------------------------------------------- P44 kutular
fas = lambda x, y, a=0, b=1, renk="#8f3f33": g(eg([(-26,-4),(-16,-16),(0,-14),(16,-17),(27,-4),(20,10),(4,8),(-8,8),(-22,11)], renk, "#4a1c15", 3) + yol("M-14-8Q-6-12 4-9", c="#fff", k=3, op=.6), x, y, b, a)
def tabak44(x, y):
    s = el(x, y + 20, 196, 44, "#000", "none", 0, .22) + yol(f"M{x-190} {y-14}V{y+6}A190 56 0 0 0 {x+190} {y+6}V{y-14}z", "#dcecf5", K, 3.5) + el(x, y - 14, 190, 56, "#e9f3f8", K, 3.5) + eg([(x + 172 * math.cos(i * math.pi / 9) * (1 + .02 * (i % 2)), y - 14 + 47 * math.sin(i * math.pi / 9) * (1 + .06 * (i % 2))) for i in range(18)], "#fdfefe", "#a9bcc7", 2.5)
    for i in range(10):
        X = x - 136 + (i % 5) * 64 + (0 if i < 5 else 6); Y = y - 38 if i < 5 else y + 6; f = 1
        if i != 7: s += kokcuk([(X + 12, Y + 2), (X + 31, Y - 3), (X + 38, Y + 9), (X + 33, Y + 22)], 7)
        s += fas(X, Y, -6 if i % 2 else 5, .8)
    return s
def kutu(tur):
    s = masa(540, 560, 440, "#b9c4c9", "#e8edf0"); ic = {1: "#c7a576", 2: "#4a3b2c", 3: "#8a4a3c"}[tur]
    s += golge(270, 506, 250) + dik(28, 170, 484, 334, "#b98a5a", 3, k=4) + dik(50, 190, 440, 296, ic, 2, k=3) + dik(50, 440, 440, 46, "#000", c="none", k=0, op=.14)
    s += dik(16, 146, 508, 44, "#c99a68", 4, k=4) + cizgi(24, 176, 516, 176, "#8d6640", 3)
    if tur == 1: s += dik(240, 140, 60, 56, "#e8edf0", c="none", k=0) + cizgi(240, 146, 240, 190, K, 4) + cizgi(300, 146, 300, 190, K, 4) + yol("M224-6H316L300 190H240z", "#fff3a0", "none", 0, .6) + yol("M242 190H298L440 486H100z", "#fff3a0", "none", 0, .55)
    if tur == 3: s += dik(110, 140, 320, 56, "#e8edf0", c="none", k=0) + yol("M100-6H440L430 146H110z", "#fff3a0", "none", 0, .5) + dik(106, 146, 328, 44, "#ef6a63", 3, k=4) + cizgi(120, 160, 300, 160, "#ffb3ae", 5) + yol("M112 190H428L486 486H54z", "#ff5a4a", "none", 0, .42)
    s += tabak44(270, 430)
    if tur == 2: s += dik(50, 190, 440, 296, "#1b1712", c="none", k=0, op=.3)
    if tur == 3: s += dik(52, 192, 436, 292, "#e53935", c="none", k=0, op=.14)
    return s
R["P44"] = paneller([kutu(1), kutu(2), kutu(3)], 540, 560)

# ---------------------------------------------------------------- P50 tepsi, ısıtıcı, pencere
W, H = 1800, 900
s = duvar(W, H, "#e9e4d6") + dik(0, 400, W, 500, "#c08a5c", c="none", k=0) + cizgi(0, 400, W, 400, K, 3) + "".join(yol(f"M0 {y}q450 {r} 900 0t900 0", c="#a87146", k=3, op=.5) for y, r in ((440, 8), (520, -8), (780, 10), (850, -6)))
# pencere (açık) ve kar
s += dik(1210, 24, 440, 330, "#bcd9ea", 4, c="#fff", k=20) + dik(1200, 14, 460, 350, "none", 4, k=3) + dik(1220, 34, 420, 310, "#a9cbe0", 2, k=3) + yol("M1220 290Q1320 250 1430 284T1640 270V344H1220z", "#f7fbfd", "#9fb9c8", 2)
q = random.Random(5); s += "".join(el(q.randint(1230, 1630), q.randint(44, 270), q.choice([4, 5, 7]), renk="#fff", c="none", k=0) for _ in range(34))
s += yol("M1650 14L1772 -20V400L1650 364z", "#f7f9fa", K, 4) + yol("M1668 34L1752 12V368L1668 346z", "#cfe6f2", K, 3) + dik(1186, 350, 490, 28, "#fff", 4, k=4) + yol("M1200 352C1210 326 1260 334 1290 326C1330 314 1370 336 1420 326C1470 316 1500 334 1540 328C1590 318 1640 330 1662 352z", "#fdfeff", "#9fb9c8", 3)
# tepsi (yukarıdan eğik)
A, B, C_, D = (430, 470), (1530, 470), (1660, 770), (300, 770)
s += cokgen([(300, 812), (1660, 812), (1690, 840), (330, 840)], "#000", "none", 0, .2) + cokgen([D, C_, (1648, 836), (312, 836)], "#6f8f7c", K, 4) + cokgen([A, B, C_, D], "#8fb09c", K, 4)
def nk(u, v):
    y = 488 + v * 258; t = (y - 470) / 300; a, b = 430 - 130 * t + 26, 1530 + 130 * t - 26; return round(a + (b - a) * u), round(y)
s += cokgen([nk(0, 0), nk(1, 0), nk(1, 1), nk(0, 1)], "#4f3421", K, 3)
for _ in range(330): x, y = nk(q.random(), q.uniform(.02, .98)); s += el(x, y, q.randint(3, 9), q.randint(2, 6), q.choice(["#6b4a30", "#3a2516", "#7d583a"]), "none", 0, .8)
s += cokgen([(nk(.488, 0)[0], 476), (nk(.512, 0)[0], 476), (nk(.513, 1)[0], 764), (nk(.487, 1)[0], 764)], "#d9b07c", K, 3.5)
def filiz(x, y, b, renk="#79b84f"): return g(yol("M0 0C-3-20 3-36 0-52", c="#35683a", k=9) + yol("M0 0C-3-20 3-36 0-52", c="#a9d37f", k=5) + yol("M0-50C-10-74-40-74-42-58C-40-42-14-40 0-50z", renk, "#35683a", 3) + yol("M0-50C10-74 40-74 42-58C40-42 14-40 0-50z", renk, "#35683a", 3), x, y, b)
for v in range(3):
    for h_ in range(4):
        u, vv = .075 + h_ * .115, .24 + v * .3; x, y = nk(u, vv); b = .92 + v * .12
        if (v, h_) not in ((0, 2), (2, 1)): s += filiz(x, y - 4, b)
        s += el(x, y, 13 * b, 11 * b, "#9c5a36", "#4d2814", 3)
        x, y = nk(.58 + h_ * .115, vv); s += (filiz(x, y - 4, b, "#8fc763") if (v, h_) == (1, 0) else "") + g(yol("M-30 0C-22-20 14-20 30-2C16 16-20 18-30 0z", "#f5ecd0", "#8d7a4a", 3.5) + yol("M-20 0C-14-11 10-11 20-1C10 8-12 10-20 0z", c="#c9b887", k=2.5), x, y, b, (v * 37 + h_ * 23) % 50 - 25)
# ısıtıcı
s += golge(150, 806, 130) + dik(56, 780, 60, 22, "#4a5560", 5) + dik(190, 780, 60, 22, "#4a5560", 5) + dik(34, 430, 236, 352, "#e4e8ea", 26, k=5) + dik(60, 458, 184, 232, "#4b2a1c", 12, k=4)
for i in range(5): s += dik(74, 478 + i * 42, 156, 18, "#ff8a2b", 9, c="#c94a12", k=3) + cizgi(86, 485 + i * 42, 218, 485 + i * 42, "#ffd98a", 5)
s += "".join(cizgi(x, 460, x, 688, "#c3cacf", 4) for x in range(82, 240, 24)) + el(110, 736, 17, renk="#4a5560") + cizgi(110, 736, 119, 725, "#fff", 4) + el(180, 736, 8, renk="#ff5a2b")
s += "".join(g(yol("M0 0q24-20 48 0t48 0t48 0", c="#ee7a35", k=9) + yol("M136-15l24 14l-24 16", c="#ee7a35", k=9), 288, y, 1, 14) for y in (366, 428, 490))
s += "".join(yol(f"M{x} 384q-20 16 0 34t0 34", c="#4f9fd0", k=8, op=.9) + yol(f"M{x-13} 440l13 15l13-15", c="#4f9fd0", k=8, op=.9) for x in (1270, 1370, 1470, 1570))
R["P50"] = (W, H, s)

# ---------------------------------------------------------------- P51 ayçiçeği tohumlu üç kavanoz
def ayc(x, y, a=0, b=1): return g(yol("M0-27C13-14 17 10 6 22Q0 27-6 22C-17 10-13-14 0-27z", "#3b3a40", "#17161a", 2.5) + yol("M-6 14C-9 0-6-12-1-20M5 15C9 2 7-10 2-20M0 18V-6", c="#e9e6dc", k=2.6), x, y, b, a)
def kav51(x, y, filizli, islak):
    s = golge(x, y + 3, 200) + dik(x - 196, y - 300, 392, 300, "#dcecf5", 30, c="none", k=0, op=.45) + pamuk(x, y - 6, 340, 150, 3, "#dfeef6" if islak else "#ffffff", "#b3cfdf" if islak else "#dcdcd4", "#7f9fb2" if islak else "#b9b9ae")
    if islak: s += "".join(el(x + a, y + b, 36, 8, "#9fcfe8", "none", 0, .8) for a, b in ((-110, -30), (20, -22), (120, -34))) + "".join(damla(x + a, y + b, .75) for a, b in ((-160, -40), (-60, -26), (76, -30), (164, -46)))
    else: s += "".join(yol(f"M{x+a} {y+b}q-6-18 6-26M{x+a} {y+b}q8-12 18-14", c="#c9c9be", k=2.5) for a, b in ((-150, -146), (-80, -152), (-10, -148), (66, -154), (140, -146)))
    for i in range(10):
        X = x - 144 + (i % 5) * 66; Y = y - 128 if i < 5 else y - 62; a = (64, 74, 58, 70, 62, 72, 60, 76, 64, 70)[i]
        if filizli and i != 6: s += kokcuk([(X + 16, Y - 6), (X + 32, Y - 14), (X + 42, Y - 2), (X + 36, Y + 20)], 7)
        s += ayc(X, Y, a, .88)
    return s + dik(x - 196, y - 300, 392, 300, "none", 30, k=5) + dik(x - 176, y - 326, 352, 30, "#dcecf5", 8, k=4, op=.9) + cizgi(x - 174, y - 262, x - 174, y - 50, "#fff", 8, op=.75)
def raf51(): return duvar(540, 620, "#fbeedd") + dik(0, 500, 540, 34, "#b98457", 0, k=4) + dik(0, 534, 540, 86, "#f0dcc0", c="none", k=0) + yol("M70 536V590L120 538M470 536V590L420 538", "#8a5a36", K, 3) + "".join(yol(f"M{x} 150q-16-24 0-48t0-48", c="#ee9a4a", k=7, op=.75) for x in (50, 490)) + yol("M0 620", c="none")
m = duvar(540, 620, "#e3f0f7") + dik(0, 560, 540, 60, "#c3ccd2", c="none", k=0) + cizgi(0, 560, 540, 560, K, 3) + golge(270, 580, 230)
m += "".join(buz(a, b, 44, c) for a, b, c in ((46, 378, 8), (494, 380, -8), (54, 424, -6), (487, 426, 9), (66, 466, 10), (474, 468, -6))) + kav51(270, 512, 0, 1)
m += "".join(buz(a, b, 56, c) for a, b, c in ((96, 504, 8), (142, 520, -14), (206, 508, 10), (270, 522, -6), (334, 508, 14), (398, 520, -10), (444, 504, 6), (150, 546, 20), (240, 552, -18), (320, 552, 12), (396, 548, -14)))
m += f'<path d="M10 350C14 470 60 570 130 576H410C480 570 526 470 530 350" fill="#cfe6f2" fill-opacity=".28" stroke="{K}" stroke-width="5"/>' + yol("M34 390C42 450 58 490 82 524", c="#fff", k=8, op=.8)
R["P51"] = paneller([raf51() + kav51(270, 500, 1, 1), raf51() + kav51(270, 500, 0, 0), m], 540, 620)

# ---------------------------------------------------------------- P53 laboratuvar masası
W, H = 1800, 780; T = 590
s = masa(W, H, T, "#5a6672", "#eaf1ea") + "".join(dik(x, 40, 250, 26, "#d7e2d8", 3, c="none", k=0) for x in ())
arpa = lambda x, y, a, b=1: g(yol("M-22 0C-12-12 12-11 24 0C12 11-12 12-22 0z", "#e0bb6c", "#8a6428", 2.5) + yol("M-14 0H16", c="#8a6428", k=2), x, y, b, a)
q = random.Random(3)
def kase(x, y):
    t = golge(x, y + 3, 120); G = []
    for r_ in range(7):
        n = 9 - r_; G += [arpa(x - (n - 1) * 13 + i * 26, y - 118 - r_ * 10, q.randint(-50, 50), .95) for i in range(n)]
    return t + "".join(G) + yol(f"M{x-140} {y-120}C{x-130} {y-40} {x-80} {y} {x-46} {y}H{x+46}C{x+80} {y} {x+130} {y-40} {x+140} {y-120}z", "#6fa3b8", K, 4) + yol(f"M{x-122} {y-92}C{x-108} {y-44} {x-84} {y-24} {x-60} {y-16}", c="#c4e0ea", k=8, op=.8) + dik(x - 148, y - 128, 296, 16, "#86b8cb", 7, k=4)
def camkap(x, y): return golge(x, y + 2, 100) + dik(x - 96, y - 74, 192, 74, "#dcecf5", 12, k=4, op=.8) + dik(x - 108, y - 92, 216, 22, "#cfe4ef", 8, k=4) + el(x, y - 100, 18, 9, "#cfe4ef", K, 4) + cizgi(x - 78, y - 58, x - 78, y - 16, "#fff", 7) + cizgi(x + 72, y - 54, x + 72, y - 30, "#fff", 5)
# lamba
s += golge(150, T + 3, 90) + yol(f"M70 {T}Q72 {T-28} 150 {T-30}Q228 {T-28} 230 {T}z", "#d9583c", K, 4) + yol(f"M150 {T-30}L96 {T-230}L210 {T-370}", c=K, k=18) + yol(f"M150 {T-30}L96 {T-230}L210 {T-370}", c="#aab4bc", k=11) + el(96, T - 230, 14, renk="#4a5560") + g(el(0, 70, 40, 30, "#f7f3dd", K, 3) + yol("M-28-34H28L78 66H-78z", "#d9583c", K, 4) + dik(-20, -58, 40, 26, "#4a5560", 5) + yol("M-20-20L-46 46", c="#f4a68f", k=8), 232, T - 366, 1, -28)
s += kase(480, T) + camkap(752, T) + camkap(752, T - 118 + 8) if False else kase(500, T)
s += camkap(800, T) + camkap(1050, T)
s += mezur(1262, T, 76, 350, .5)
# kapaklı kutu
s += g(golge(1340, T + 3, 130) + dik(1226, T - 170, 228, 170, "#c99a68", 3, k=4) + dik(1212, T - 206, 256, 46, "#d9ae7c", 4, k=4) + cizgi(1216, T - 172, 1464, T - 172, "#8d6640", 2.5) + dik(1300, T - 116, 80, 46, "#f0dcc0", 3, k=2.5), 1530 - 1340 * 1.2, T - T * 1.2, 1.2)
# pamuk rulosu (tezgâhın önünde) ve termometre
s += el(420, 722, 170, 14, "#000", "none", 0, .2) + yol("M300 632H520C548 632 556 658 556 678C556 700 548 724 520 724H300z", "#ffffff", "#8fa0ab", 4) + "".join(yol(f"M{a} {b}q14-8 30 0", c="#cfdbe2", k=3) for a, b in ((360, 654), (430, 668), (480, 650), (390, 696), (460, 706), (505, 690))) + el(300, 678, 34, 46, "#f4f8fa", "#8fa0ab", 4) + eg([(300,678),(306,668),(314,680),(302,696),(286,684),(290,658),(310,650)], c="#b3c2cb", k=3.5, kapali=False)
s += g(el(130, 34, 170, 8, "#000", "none", 0, .2) + dik(-40, -28, 190, 56, "#f4f6f7", 14, k=4) + dik(-22, -16, 96, 32, "#b9cfb0", 4, k=3) + el(102, 0, 9, renk="#d9583c") + el(128, 0, 9, renk="#6fa3b8") + dik(150, -7, 160, 14, "#c3ccd2", 5, k=3) + yol("M310-7Q328 0 310 7z", "#c3ccd2", K, 3), 960, 682, 1.15)
R["P53"] = (W, H, s)

# ---------------------------------------------------------------- P62 defter çizimleri
def fasb(b, renk="#efe3c4", koyu="#d3bd8c", don=0, c="#7d6236"):
    d, u = grad(renk, koyu); return g(d + eg([(-56,2),(-48,-24),(-20,-39),(14,-40),(46,-27),(58,0),(48,25),(26,27),(4,16),(-18,25),(-42,27)], u, c, 4) + yol("M-40-14Q-30-27-12-29", c="#fff", k=6, op=.8) + yol("M-9 19Q4 11 16 20", c="#7d3a22", k=5), 0, 0, b, don)
def sayfa(ic):
    s = dik(0, 0, 430, 600, "#d8cdbb", c="none", k=0) + dik(24, 40, 390, 552, "#000", 6, c="none", k=0, op=.16) + dik(16, 32, 390, 552, "#fffdf5", 6, c="#b9b09c") + "".join(cizgi(20, y, 402, y, "#dfe9ee", 2) for y in range(96, 580, 34)) + cizgi(54, 34, 54, 582, "#efb9b4", 2)
    s += "".join(el(40 + i * 38, 54, 7, renk="#d8cdbb", c="#8a8272", k=2) + yol(f"M{40+i*38} 54C{32+i*38} 30 {32+i*38} 16 {42+i*38} 16C{52+i*38} 16 {50+i*38} 36 {44+i*38} 50", c="#7b8791", k=4) for i in range(10))
    # kavanoz: ıslak kâğıt duvara yaslı
    s += dik(84, 214, 268, 340, "#e3f1f8", 26, c="none", k=0) + dik(94, 236, 248, 262, "#fbfaf2", 6, c="#cfc9b4", k=2.5) + "".join(yol(f"M{a} {b}q18-7 36 0", c="#cfe0e8", k=3) for a, b in ((110, 270), (290, 262), (112, 350), (296, 372), (120, 430), (280, 446), (292, 316), (108, 392)))
    s += f'<path d="M87 496H349V528Q349 551 326 551H110Q87 551 87 528z" fill="#8fcdf0" opacity=".7"/>' + cizgi(87, 496, 349, 496, "#fff", 3)
    return s + ic + dik(84, 214, 268, 340, "none", 26, k=5) + el(218, 214, 118, 10, "none", K, 4) + cizgi(102, 250, 102, 480, "#fff", 7, op=.8)
kk = lambda P, k: kokcuk(P, k)
fx, fy = 218, 322
f1 = g(fasb(.92), fx, fy)
f2 = kk([(fx + 6, fy + 10), (fx + 10, fy + 34), (fx + 4, fy + 58)], 10) + g(fasb(.98), fx, fy)
yan = lambda X, Y0_, Y1, n: "".join(kk([(X, Y0_ + (Y1 - Y0_) * (i + .5) / n), (X + f * 20, Y0_ + (Y1 - Y0_) * (i + .5) / n + 8), (X + f * 40, Y0_ + (Y1 - Y0_) * (i + .5) / n + 26)], 4) for i in range(n) for f in ((-1,) if i % 2 else (1,)))
f3 = yan(fx + 8, fy + 50, fy + 140, 5) + kk([(fx + 6, fy + 10), (fx + 14, fy + 60), (fx + 4, fy + 110), (fx + 8, fy + 160)], 10)
f3 += eg([(fx + 8, fy + 14), (fx + 34, fy - 26), (fx + 28, fy - 64), (fx + 2, fy - 66), (fx - 6, fy - 40)], c="#8f9a4a", k=15, kapali=False) + eg([(fx + 8, fy + 14), (fx + 34, fy - 26), (fx + 28, fy - 64), (fx + 2, fy - 66), (fx - 6, fy - 40)], c="#e6ebb4", k=9, kapali=False) + g(fasb(.98), fx - 8, fy)
f4 = "".join(kk([(fx + 4, y), (fx + f * 34, y + 10), (fx + f * 74, y + 34)], 4) for y, f in ((372, 1), (384, -1), (408, 1), (422, -1), (446, 1), (456, -1))) + kk([(fx + 4, fy + 10), (fx + 12, fy + 70), (fx + 0, fy + 130), (fx + 8, fy + 190)], 11)
f4 += eg([(fx + 4, fy + 14), (fx + 8, fy - 50), (fx - 2, fy - 120), (fx + 2, 146)], c="#35683a", k=17, kapali=False) + eg([(fx + 4, fy + 14), (fx + 8, fy - 50), (fx - 2, fy - 120), (fx + 2, 146)], c="#9ccc6c", k=11, kapali=False)
yp = lambda f: g(yol("M0 0C10-34 50-56 116-34C104 14 50 34 0 0z", "#6fb352", "#35683a", 4) + yol("M4-2C40-14 74-24 104-30M30-10L42-34M30-10L50 8M58-19L70-40M58-19L80-2", c="#35683a", k=2.5), 0, 0, 1)
f4 += g(yp(1), fx + 2, 150, .98) + ayna(g(yp(1), fx + 2, 150, .98), fx + 2) + g(yaprak(0, 0, 26, 10, "#9ccc6c") + yaprak(0, 0, 24, -20, "#9ccc6c"), fx + 2, 146)
bz = lambda: eg([(-26,-6),(-14,-16),(2,-10),(16,-14),(24,0),(12,10),(-4,6),(-18,10)], "#c9ab74", "#6b5128", 3.5) + yol("M-16-4Q-4 2 14-4M-10 4Q0 0 8 4", c="#6b5128", k=2)
f4 += g(bz(), fx - 20, 300, 1, -28) + g(bz(), fx + 32, 296, 1, 24)
R["P62"] = paneller([sayfa(f1), sayfa(f2), sayfa(f3), sayfa(f4)], 430, 600)
bas(__file__, R)
