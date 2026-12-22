import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
from svciz import _id
R = {}
MOR, TUR = "#8e4fb5", "#f08c2e"; R4 = ["#e04848", "#3f7fd0", "#4caf50", "#f3c623"]

# ---------- P14 soğan kökü hücreleri
def krom(x, y, b, don, x_mi=True, renk="#4a1470"):
    s = yol("M-13-20Q-2-3-12 20" if x_mi else "M0-20Q7 0-2 20", c=renk, k=9)
    if x_mi: s += yol("M13-20Q2-3 12 20", c=renk, k=9) + el(0, 0, 6, renk=renk, c="none", k=0)
    return g(s, x, y, b, don)
def doku(cx, cy, r, tohum, bolunen=False):
    q = random.Random(tohum); s = dik(cx - r, cy - r, 2 * r, 2 * r, "#e9c9e6", c="none", k=0); hh = 118; yy = cy - hh * 3.5; satir = 0
    while yy < cy + r:
        xs = cx - 85 - 170 * 3 + (0 if satir == 3 else q.uniform(-60, 60)); 
        while xs < cx + r:
            w = 170 if satir == 3 else q.uniform(140, 195); mx, my = xs + w / 2, yy + hh / 2; orta = satir == 3 and abs(mx - cx) < 5
            s += dik(round(xs + 3), round(yy + 3), round(w - 6), hh - 6, q.choice(["#f8e8f5", "#f5e0f1", "#fbeef8"]), 12, "#8d5b97", 4)
            if orta and bolunen:
                for i, (a, b2) in enumerate([(-48, -22), (-20, -30), (10, -20), (38, -28), (-36, 16), (-8, 14), (20, 22), (48, 12)]): s += krom(mx + a, my + b2, .92, [20, -35, 70, 10, 95, -10, 40, -60][i], i % 3 != 2)
            else:
                nx, ny = mx + (0 if orta else q.uniform(-22, 22)), my + q.uniform(-8, 8); n = q.uniform(29, 34)
                s += el(round(nx), round(ny), round(n), round(n * .95), "#c99bd3", "#7b3f92", 2.5) + "".join(el(round(nx + a), round(ny + b2), q.choice([1.6, 2, 2.6]), renk="#8a4aa3", c="none", k=0, op=.75) for a, b2 in serp(34, n * .84, 7, q.randint(1, 999)))
            xs += w
        yy += hh; satir += 1
    return s
def alan(t, b): return ust(800, 720, "#eef1f4") + el(410, 372, 336, renk="#000", c="none", k=0, op=.12) + mikroskop_alani(400, 360, 332, doku(400, 360, 332, t, b))
R["P14"] = paneller([alan(5, False), alan(11, True)], 800, 720)

# ---------- P32 iki tüp, beyaz tüplük, büyüteçle sınır
def p32(dna, buyuk):
    W, H = 780, 640; s = masa(W, H, 560, "#b9c6cf", "#e4eef3") + "".join(cizgi(0, y, W, y, "#c4d4dd", 2) for y in range(80, 560, 96)) + "".join(cizgi(x, 0, x, 560, "#c4d4dd", 2) for x in range(60, W, 120))
    s += dik(-10, 556, W + 20, 34, "#f7f9fa", 4) + dik(-10, 150, W + 20, 20, "#dfe6ea", 0, k=2)
    s += iki_kat(250, 552, 138, 490, "#ee7f96", dna=dna)
    s += dik(-10, 170, W + 20, 46, "#ffffff", 0) + cizgi(0, 204, W, 204, "#cfd8de", 3)
    c = _id(); mx, my, r = 575, 392, 138   # büyüteç
    s += cizgi(319, 312, mx - 74, my - 122, "#6b7782", 2.5, "9 7") + cizgi(319, 362, mx - 100, my + 104, "#6b7782", 2.5, "9 7")
    s += g(dik(-15, r + 4, 30, 150, "#2f5d7c", 12), mx, my, 1, -42) + el(mx, my, r, renk="#d3e9f6", c="none", k=0)
    s += f'<clipPath id="{c}"><circle cx="{mx}" cy="{my}" r="{r}"/></clipPath><g clip-path="url(#{c})">' + dik(mx - r, my + 14, 2 * r, r, "#ee7f96", c="none", k=0) + cizgi(mx - r, my + 14, mx + r, my + 14, "#fff", 4) + g(buyuk, mx, my + 10) + '</g>'
    return s + el(mx, my, r, renk="none", c="#4a5560", k=13) + yol(f"M{mx-r*.72} {my-r*.36}A{r*.8} {r*.8} 0 0 1 {mx-r*.24} {my-r*.76}", c="#fff", k=8, op=.85)
R["P32"] = paneller([p32(pamuk(0, -22, 116, 74, 14, 4), pamuk(0, -26, 220, 120, 18, 7)), p32("", "")], 780, 640)

# ---------- P34 dağınık iplik / makara
def p34a():
    W, H = 780, 620; q = random.Random(23); p = [(70, 500)]; a = -.5
    hedef = [(150, 130), (330, 330), (190, 430), (300, 90), (520, 180), (420, 420), (240, 260), (560, 520), (690, 330), (480, 90), (650, 120), (560, 330), (330, 520), (110, 330), (400, 210), (700, 480), (440, 540), (620, 230), (250, 170), (90, 200), (350, 400), (720, 200), (500, 260), (200, 540), (640, 560)]
    p += [(x + q.uniform(-18, 18), y + q.uniform(-18, 18)) for x, y in hedef]
    d = egri(p); return ahsap_ust(W, H, "#dcb98f", 5, 2) + yol(d, c="#000", k=8, op=.12, ek='transform="translate(4,7)"') + yol(d, c="#8f1f22", k=8) + yol(d, c="#e0433f", k=5)
def p34b():
    W, H = 780, 620; s = ahsap_ust(W, H, "#dcb98f", 5, 2); x = 390
    s += el(x + 14, 508, 240, 34, "#000", "none", 0, .18)
    dl, ul = grad("#c98f57", "#a36b3a", "x", "#e8bd86")
    s += dl + yol(f"M{x-170} 150V178Q{x-170} 210 {x-96} 214H{x+96}Q{x+170} 210 {x+170} 178V150z", ul) + el(x, 150, 170, 40, "#edc695") + el(x, 150, 104, 23, "none", "#b9814c", 2) + el(x, 150, 34, 10, "#4e3420")
    s += yol(f"M{x-170} 478V498Q{x-168} 538 {x} 540Q{x+168} 538 {x+170} 498V478Q{x+150} 446 {x+96} 444H{x-96}Q{x-150} 446 {x-170} 478z", ul)
    dg, ug = grad("#b32b2b", "#a32525", "x", "#ec5a52"); s += dg + yol(f"M{x-112} 214C{x-160} 260 {x-160} 400 {x-112} 446Q{x} 474 {x+112} 446C{x+160} 400 {x+160} 260 {x+112} 214Q{x} 240 {x-112} 214z", ug)
    for i in range(30):
        t = i / 29; y = 217 + 226 * t; g2 = 112 + 36 * math.sin(math.pi * t) ** .8
        s += yol(f"M{x-g2:.1f} {y:.1f}Q{x} {y+27:.1f} {x+g2:.1f} {y+(3 if i%3 else -4):.1f}", c="#8f1f22", k=2, op=.85)
    d = f"M{x+140} 396C{x+200} 430 {x+230} 470 {x+196} 520S{x+120} 590 {x+250} 572"
    return s + yol(d, c="#8f1f22", k=8) + yol(d, c="#e0433f", k=5)
R["P34"] = paneller([p34a(), p34b()], 780, 620)

# ---------- P37 boncuk kolyeler
KOL = ["r b b g y r g g b y r r b g y y", "y g r r b y b g r g y b b r g y", "g g y b r b y r r y g b g r b y"]
def kolye(L):
    W, H = 560, 560; RR = dict(zip("rbgy", R4)); a, d, cy = 205, 330, 90; yo = []
    f = lambda t: (280 - a * math.cos(t), cy + d * math.sin(t) ** .82)
    N = 2000; pts = [f(math.pi * i / N) for i in range(N + 1)]; u = [0]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]): u.append(u[-1] + math.hypot(x2 - x1, y2 - y1))
    s = ust(W, H, "#f3f5f7", "#cfd8de") ; T = u[-1]; ad = T / 16.6; b = []
    for i in range(16):
        h = T / 2 + (i - 7.5) * ad; j = next(k for k, v in enumerate(u) if v >= h); b.append(pts[j])
    dd = egri([(75, 38)] + [f(math.pi * i / 24) for i in range(25)] + [(485, 38)]); s += yol(dd, c="#000", k=5, op=.13, ek='transform="translate(5,9)"') + yol(dd, c="#7d6a55", k=5)
    s += el(75, 34, 11, renk="none", c="#b08d2e", k=6) + el(485, 34, 11, renk="none", c="#b08d2e", k=6)
    s += "".join(el(round(x + 5), round(y + 9), 25, renk="#000", c="none", k=0, op=.14) for x, y in b)
    return s + "".join(boncuk(x, y, 25, RR[c], False) for (x, y), c in zip(b, L.split()))
R["P37"] = paneller([kolye(k) for k in KOL], 560, 500)

# ---------- P44 yün benzetmesi
def y44a():
    s = ust(420, 520, "#f7efe2"); d = "M20 452C110 456 172 420 168 350C166 296 96 250 98 172C100 98 152 62 210 62S320 98 322 172C324 250 254 296 252 350C248 420 310 456 400 452"
    return s + yol(d, c="#000", k=52, op=.1, ek='transform="translate(6,12)"') + yun(d, k=50)
def ilmek(x, y, b): return yol(f"M{x} {y+b}Q{x-b*.62} {y+b*.62} {x-b*.62} {y-b*.1}Q{x-b*.1} {y+b*.1} {x} {y+b}zM{x} {y+b}Q{x+b*.62} {y+b*.62} {x+b*.62} {y-b*.1}Q{x+b*.1} {y+b*.1} {x} {y+b}z", "#3f86c9", "#1f4f80", 1.8)
def y44b():
    s = ust(420, 520, "#efe6f0"); x0, w = 85, 250; s += dik(x0 + 9, 52, w, 430, "#000", c="none", k=0, op=.12) + dik(x0, 42, w, 432, "#2f6fae", 6, "#1f4f80", 4)
    for j in range(20):
        yy = 48 + j * 21
        if not 168 <= yy <= 330: s += "".join(ilmek(x0 + 13 + i * 22.4, yy, 20) for i in range(11))
    s += dik(x0, 182, w, 166, "#24588c", 0, "#1f4f80", 3)
    for cx in (x0 + 48, x0 + 125, x0 + 202):   # iki kollu burgu: kabartma desen
        c = _id(); s += f'<clipPath id="{c}"><rect x="{x0}" y="183" width="{w}" height="164"/></clipPath><g clip-path="url(#{c})">'
        yy = [170 + i * 6 for i in range(33)]; f = lambda y, t: cx + t * 17 * math.sin((y - 183) / 164 * 2 * math.pi)
        for y0 in range(4):
            a, b = 183 + (y0 - .5) * 82 / 1, 183 + (y0 + .5) * 82
        for t in (1, -1): d = egri([(f(y, t), y) for y in yy]); s += yol(d, c="#1f4f80", k=27) + yol(d, c="#4b93d6", k=22) + yol(d, c="#8cbfec", k=6, op=.8)
        ust_ = [(f(y, 1), y) for y in range(238, 293, 6)]; d = egri(ust_); s += f'<path d="{d}" fill="none" stroke="#1f4f80" stroke-width="27"/><path d="{d}" fill="none" stroke="#4b93d6" stroke-width="22"/>' + yol(d, c="#8cbfec", k=6, op=.8) + '</g>'
        s += cizgi(cx + 38, 190, cx + 38, 340, "#5a9ddb", 5, "7 7") if cx < x0 + 200 else ""
    for i in range(14):
        x = x0 + 10 + i * 17.7
        for y, z in ((42, -30), (474, 30)): s += yol(f"M{x} {y}q-3 {z/2} 1 {z}", c="#1f4f80", k=8) + yol(f"M{x} {y}q-3 {z/2} 1 {z}", c="#3f86c9", k=5)
    return s
def y44c():
    p = []; n = 7
    for i in range(n):
        y = 60 + i * 66; xs = [50, 130, 210, 290, 370]; xs = xs if i % 2 == 0 else xs[::-1]
        p += [(x, y + (16 if (k + i) % 2 else -16)) for k, x in enumerate(xs)]
    d = egri([(14, 34)] + p + [(404, 496)]); return ust(420, 520, "#e8f1ea") + yol(d, c="#000", k=13, op=.1, ek='transform="translate(4,8)"') + yun(d, k=12)
def y44d():
    x, y, r = 210, 250, 165; c = _id(); dd, u = grad("#6fb0ea", "#2b68a5", "r", "#3f86c9"); s = ust(420, 520, "#fbf3d9") + el(x + 10, y + r + 4, r * .9, 24, "#000", "none", 0, .16)
    kuy = "M300 370C350 420 330 470 250 462S120 440 60 480"
    s += yun(kuy, k=12) + dd + el(x, y, r, renk=u, c="none", k=0) + f'<clipPath id="{c}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{c})">'
    def demet(don, kay, n, op=1):
        t = ""
        for i in range(n):
            a = kay + i * 15; t += yol(f"M-190 {a}Q0 {a-70} 190 {a}", c="#1f4f80", k=15) + yol(f"M-190 {a}Q0 {a-70} 190 {a}", c="#3f86c9", k=11) + yol(f"M-190 {a-2}Q0 {a-72} 190 {a-2}", c="#8cbfec", k=3, op=.8)
        return g(t, x, y, 1, don)
    s += demet(-35, -150, 25) + demet(50, 60, 10) + demet(15, -120, 7) + demet(-75, 92, 8) + '</g>'
    return s + el(x, y, r, renk="none", c="#1f4f80", k=5)
R["P44"] = paneller([y44a(), y44b(), y44c(), y44d()], 420, 520)

# ---------- P51 çilekten DNA malzemeleri
def tabak(x, y, w): return golge(x, y + 6, w * .55) + el(x, y - 10, w / 2, w * .17, "#ffffff", K, 3.5) + el(x, y - 13, w * .36, w * .1, "#edf2f5", "#a9b8c2", 2)
def poset(x, y, w=170, h=210):
    s = golge(x, y + 2, w * .5) + yol(f"M{x-w/2} {y-h}L{x-w/2-8} {y-14}Q{x-w/2-8} {y} {x-w/2+8} {y}H{x+w/2-8}Q{x+w/2+8} {y} {x+w/2+8} {y-14}L{x+w/2} {y-h}z", "#e2f1f8", K, 3.5, .85)
    s += dik(x - w / 2 - 2, y - h - 4, w + 4, 20, "#5aa7d6", 3) + cizgi(x - w / 2 + 6, y - h + 6, x + w / 2 - 6, y - h + 6, "#fff", 3)
    return s + yol(f"M{x-w*.36} {y-h*.8}Q{x-w*.3} {y-h*.4} {x-w*.4} {y-h*.12}M{x+w*.3} {y-h*.82}Q{x+w*.16} {y-h*.6} {x+w*.34} {y-h*.3}M{x-w*.1} {y-h*.7}Q{x-w*.02} {y-h*.5} {x-w*.12} {y-h*.26}", c="#fff", k=6, op=.9)
def sabun(x, y, w=104, h=230, renk="#f4d35e"):
    a = w / 2; return golge(x, y + 2, a) + yol(f"M{x-a} {y-h*.62}Q{x-a} {y-h*.78} {x-22} {y-h*.82}H{x+22}Q{x+a} {y-h*.78} {x+a} {y-h*.62}L{x+a-5} {y-10}Q{x+a-6} {y} {x+a-18} {y}H{x-a+18}Q{x-a+6} {y} {x-a+5} {y-10}z", "#eaf6e6", K, 3.5, .9) + yol(f"M{x-a+4} {y-h*.58}H{x+a-4}L{x+a-9} {y-9}Q{x+a-10} {y-4} {x+a-20} {y-4}H{x-a+20}Q{x-a+10} {y-4} {x-a+9} {y-9}z", "#c9ebb4", "none", 0) + dik(x - 24, y - h * .9, 48, 24, "#4c9a52", 4) + yol(f"M{x-13} {y-h*.9}L{x-7} {y-h}H{x+7}L{x+13} {y-h*.9}z", "#4c9a52") + dik(x - a + 12, y - h * .48, w - 24, 66, "#ffffff", 10, k=2.5) + el(x - 14, y - h * .48 + 38, 15, renk="#bfe3f7", k=2) + el(x + 14, y - h * .48 + 25, 11, renk="#bfe3f7", k=2) + el(x + 13, y - h * .48 + 48, 7, renk="#bfe3f7", k=2) + cizgi(x - a + 14, y - h * .6, x - a + 17, y - h * .52, "#fff", 6, op=.7)
def tuz(x, y, w=170):
    q = random.Random(4); T = y - 62; ic = yol(f"M{x-w*.44} {T+4}Q{x-w*.2} {T-46} {x} {T-48}T{x+w*.44} {T+4}Q{x} {T+26} {x-w*.44} {T+4}z", "#ffffff", "#9fb0bb", 2.5) + "".join(el(x + q.randint(-50, 50), T - 8 + q.randint(-22, 14), 1.8, renk="#9fb0bb", c="none", k=0) for _ in range(34))
    kas = g(yol("M-6-112Q-9-20-4 0H4Q9-20 6-112z", "#c3ccd3") + el(0, -118, 10, 12, "#c3ccd3"), x + 26, T - 14, 1, 42)
    return kase(x, y, w, 62, "#6fa8cf", ic + kas)
def huni_kagit(x, y):  # yan yatmış plastik huni, içinde süzgeç kâğıdı
    s = golge(x, y + 4, 120); h = yol("M-92-98L42-26V26L-92 98z", "#a7d8cf", K, 3.5) + yol("M42-14H128L138 14H42z", "#a7d8cf", K, 3.5) + yol("M-60-70L20-20", c="#fff", k=6, op=.7) + el(-92, 0, 30, 98, "#8fc7bd", K, 3.5)
    k = yol("M-90-86Q-128-60-122 0T-90 86Q-64 60-64 0T-90-86z", "#fffaf0", K, 3) + "".join(yol(f"M{-100+a} {-60+20*i}L-70 {-5+2*i}", c="#c9bfa8", k=2) for i, a in enumerate([4, -4, -8, -9, -8, -4, 4])) + el(-70, 0, 6, 16, "#e8dfc9", "#c9bfa8", 2)
    return s + g(h + k, x, y - 78, 1, 15)
def buzlu_sise(x, y, w=210, renk="#cfd9e2", su=None, tohum=2):
    T = y - 84; q = random.Random(tohum); ic = el(x, T, w * .46, w * .11, "#cfeaf8", "none", 0)
    ic += "".join(buz(x + a, T + b - 6, 40, d) for a, b, d in [(-68, -8, 12), (-34, -16, 40), (34, -16, 20), (70, -8, 55)]) + alkol(x, T + 26, 84, 196) + "".join(buz(x + a, T + b, 42, d) for a, b, d in [(-52, 8, 30), (-14, 16, 8), (26, 14, 48), (60, 8, 15)])
    return kase(x, y, w, 84, renk, ic)
def p51():
    W, H = 1800, 740; s = masa(W, H, 235, "#e9edf0", "#c9dde4")
    s += poset(560, 400, 230, 300) + sabun(800, 396, 130, 310) + mezur(985, 400, 74, 360, .55) + tupluk(1240, 400, 3, 88, 200, "#7fa8c0") + tup(1240, 384, 62, 330, 0) + tupluk_on(1240, 400, 3, 88, 200, "#9cc0d4")
    s += tabak(230, 650, 390) + cilek(135, 630, 1.2, -14) + cilek(322, 630, 1.2, 14) + cilek(230, 664, 1.3, 3)
    s += tuz(640, 680, 250) + g(huni_kagit(0, 0), 960, 668, 1.12) + g(buzlu_sise(0, 0, 280), 1570, 540, 1.25)
    return W, H, s + golge(1370, 694, 200, .1) + yol("M1180 664L1580 700", c=K, k=15) + yol("M1180 664L1580 700", c="#dcb27c", k=11)
R["P51"] = p51()

# ---------- P55 üç alkol sıcaklığı
def p55(i):
    W, H = 580, 600; zem = "#c99a6b"; s = masa(W, H, 500, zem, "#edf3ea")
    dna = [pamuk(0, -40, 118, 120, 26, 5), pamuk(0, -20, 96, 46, 9, 6), "".join(yol(e, c=c, k=k) for c, k in (("#7e9db3", 5), ("#ffffff", 3)) for e in ("M-34-8q14-14 26-2t22-8", "M6-22q10 8 20-4t14 2", "M-14-26q8 6 14-3"))][i]
    s += dik(60, 178, 14, 372, "#a77747") + dik(246, 178, 14, 372, "#a77747") + dik(40, 546, 240, 22, "#b98652", 4) + iki_kat(160, 545, 112, 440, "#f1dd8c", dna=dna, oran=.42) + dik(48, 196, 224, 30, "#d3a070", 4)
    if i == 0: s += buzlu_sise(430, 566, 250)
    elif i == 1: s += golge(430, 568, 60) + alkol(430, 564, 108, 252)
    else:
        T = 482; s += kase(430, 566, 250, 84, "#cfd9e2", el(430, T, 114, 27, "#8fcdf0", "none", 0) + alkol(430, T + 26, 84, 196) + yol(f"M{430-114} {T}A114 27 0 0 0 {430+114} {T}Q500 {T+8} 472 {T+6}Q430 {T+20} 388 {T+6}Q350 {T+8} 316 {T}z", "#8fcdf0", "none", 0, .92)) + buhar(345, 440, 86, 2, 30, "#93a9b7") + buhar(515, 440, 86, 2, 30, "#93a9b7")
    return s
R["P55"] = paneller([p55(0), p55(1), p55(2)], 580, 600)

# ---------- P52 model malzemeleri (üstten)
def tel_yigin(x, y, renk, koyu, tohum, n=9, b=300, don=0):
    q = random.Random(tohum); s = ""
    for i in range(n):
        o = (i - n / 2) * 15; e = q.uniform(-14, 14); s += g(tuylu(f"M{-b/2+q.uniform(-14,14):.0f} {e:.0f}Q{q.uniform(-40,40):.0f} {q.uniform(-20,20):.0f} {b/2+q.uniform(-14,14):.0f} {-e:.0f}", renk, koyu, 14), x, y + o, 1, q.uniform(-7, 7))
    return g(s, 0, 0) if not don else f'<g transform="rotate({don} {x} {y})">{s}</g>'
def makara(x, y, b=1, don=0):
    return g(el(6, 60, 58, 14, "#000", "none", 0, .15) + dik(-28, -42, 56, 92, "#d9a86c", 2) + cizgi(-14, -30, -14, 44, "#fff", 5, op=.4) + yol("M-54 50V60Q0 82 54 60V50Q0 70-54 50z", "#c68f52") + el(0, 48, 54, 13, "#e3b67d") + dik(-28, -30, 56, 76, "#d9a86c", 0, c="none", k=0) + cizgi(-28, -40, -28, 50) + cizgi(28, -40, 28, 50) + yol("M-54-54V-42Q0-22 54-42V-54z", "#c68f52") + el(0, -54, 54, 15, "#e9c08a") + el(0, -54, 15, 5, "#5b3d22"), x, y, b, don)
def p52():
    W, H = 1800, 800; s = ahsap_ust(W, H, "#d6ad80", 6, 7) + el(250, 190, 190, 90, "#000", "none", 0, .08) + tel_yigin(245, 175, "#ffffff", "#a4b0ba", 3, don=-14) + tel_yigin(260, 520, "#9a6238", "#5f3a1e", 8, don=12)
    s += kase_ust(620, 185, 128, "#e8eef2", "".join(boncuk(620 + a, 185 + b, 20, MOR) for a, b in serp(20, 86, 40, 2)))
    q = random.Random(5); s += kase_ust(930, 185, 128, "#e8eef2", "".join(besgen(930 + a, 185 + b, 23, TUR, q.uniform(0, 6)) for a, b in serp(17, 84, 43, 9)))
    for i, c in enumerate(R4):
        x, y = 570 + i * 245, 480; q = random.Random(30 + i); s += kase_ust(x, y, 108, "#fdf8ec", "".join(pipet_parca(x + a, y + b, 52, c, q.randint(0, 180), 19) for a, b in serp(12, 62, 32, 20 + i)))
    s += rulo_bant(1240, 180, 88, "#efe2b8", -6) + makas(1580, 215, 1.25, 38)
    for i, (x, y, d) in enumerate([(570, 695, 0), (735, 705, 0), (905, 692, 0), (1070, 706, 0), (1235, 692, 0)]): s += makara(x, y, 1.05, d)
    return W, H, s + makara(1560, 560, 1.15) + makara(1690, 670, 1.15) 
R["P52"] = p52()

# ---------- P60 öğrenci modeli
def p60():
    W, H = 1840, 800; s = ahsap_ust(W, H, "#e0c39d", 5, 12); x0, L, cy, A, per = 70, 1190, 400, 135, 690
    fa = lambda x: 2 * math.pi * (x - x0) / per + .55; Y = lambda x, t: cy + t * A * math.cos(fa(x))
    s += el(660, 560, 600, 20, "#000", "none", 0, .08); n = 27; q = random.Random(3); cift = [q.choice([(0, 1), (1, 0), (2, 3), (3, 2)]) for _ in range(n)]
    def ray(t, on_mu):   # sağa dönen sarmal: önde kalan dilimler sol üstten sağ alta iner
        o, seg = "", []
        for i in range(0, L + 1, 7):
            x = x0 + i; oy = (t * math.sin(fa(x)) < 0) == on_mu
            if oy: seg.append((x, Y(x, t)))
            if (not oy or i + 7 > L) and len(seg) > 1: o += tuylu(egri(seg[::2] + seg[-1:]), "#ffffff", "#9aa7b2", 14)
            if not oy: seg = []
        return o
    s += ray(1, False) + ray(-1, False); on = ""
    X = [x0 + 28 + i * (L - 50) / (n - 1) for i in range(n)]
    for x, (a, b) in zip(X, cift):
        y1, y2 = Y(x, 1), Y(x, -1); m = (y1 + y2) / 2
        if abs(y1 - y2) > 44: s += dik(round(x - 8), round(min(y1, m)), 16, round(abs(y1 - m)), R4[a], 2, k=2) + dik(round(x - 8), round(min(y2, m)), 16, round(abs(y2 - m)), R4[b], 2, k=2)
    ad = (L - 50) / (n - 1) / 2; ark, on = "", ray(1, True) + ray(-1, True)
    for t in (1, -1):
        for i, x in enumerate(X):
            if t * math.sin(fa(x)) < 0: on += besgen(x, Y(x, t), 15, TUR)
            else: ark += besgen(x, Y(x, t), 15, TUR)
            if i < n - 1:
                if t * math.sin(fa(x + ad)) < 0: on += boncuk(x + ad, Y(x + ad, t), 11, MOR)
                else: ark += boncuk(x + ad, Y(x + ad, t), 11, MOR)
    s += ark + on
    a, b = X[11] - 20, X[16] + 20; ust_ = [(x, min(Y(x, 1), Y(x, -1)) - 24) for x in [a + (b - a) * i / 10 for i in range(11)]]; alt_ = [(x, max(Y(x, 1), Y(x, -1)) + 24) for x, _ in ust_][::-1]
    d = egri(ust_) + "L" + egri(alt_)[1:] + "z"; s += yol(d, "#d42f2f", "#8d1a1a", 4, .5)   # yarı saydam kırmızı bant
    s += "".join(yol(egri([(x, y1), (x + 5, (y1 + y2) / 2), (x, y2)]), c="#8d1a1a", k=3, op=.8) for (x, y1), (_, y2) in list(zip(ust_, alt_[::-1]))[2:-1:3])
    # sıkı sarılmış X yapı
    kx, ky = 1530, 400; ey = Y(x0 + L, 1); ey2 = Y(x0 + L, -1)
    s += tuylu(egri([(x0 + L, ey), (1320, ey + (380 - ey) * .5), (1400, 372), (1500, 390)]), "#ffffff", "#9aa7b2", 14) + tuylu(egri([(x0 + L, ey2), (1320, ey2 + (430 - ey2) * .5), (1400, 432), (1500, 410)]), "#ffffff", "#9aa7b2", 14)
    s += "".join(pipet_parca(x, 402 + dy, h, R4[c], 90, 15) for x, h, c, dy in [(1305, 50, 0, 0), (1345, 50, 2, 0), (1385, 48, 1, 0)])
    s += el(kx + 12, ky + 312, 230, 22, "#000", "none", 0, .16)
    KX = lambda u, t: (kx + t * 158 * math.copysign(abs(u) ** 1.35, u), ky + 262 * u)
    for t in (1, -1):
        N = 31; d = egri([KX(-1 + i / 10, t) for i in range(21)]); s += yol(d, c=K, k=118) + yol(d, c="#aeb9c2", k=112)
        for i in range(N):
            u = -1.13 + 2.26 * i / (N - 1); x, y = KX(u, t); (xa, ya), (xb, yb) = KX(u - .03, t), KX(u + .03, t); don = math.degrees(math.atan2(yb - ya, xb - xa)) - 90; w = 57 if abs(u) < 1.02 else 50 if abs(u) < 1.09 else 38; c, e = [(0, 1), (2, 3), (1, 0), (3, 2)][(i + (t > 0)) % 4]
            h = yol(f"M{-w} -5Q0 17 {w} -5", c="#8996a1", k=18) + yol(f"M{-w} -5Q0 17 {w} -5", c="#ffffff", k=14) + f'<path d="M{-w} -5Q0 17 {w} -5" fill="none" stroke="#9aa7b2" stroke-width="13" stroke-dasharray="1.5 5" opacity=".6"/>'
            h += yol("M-30 3Q-15 6 0 6", c=K, k=13) + yol("M-29 3Q-15 6 0 6", c=R4[c], k=9) + yol("M1 6Q15 6 30 3", c=K, k=13) + yol("M1 6Q15 6 29 3", c=R4[e], k=9)
            h += besgen(-w * .74, -1, 10, TUR, 0, False) + boncuk(w * .74, -1, 8, MOR, False) if i % 2 else boncuk(-w * .74, -1, 8, MOR, False) + besgen(w * .74, -1, 10, TUR, 0, False)
            s += g(h, round(x, 1), round(y, 1), 1, round(don, 1))
    return W, H, s
R["P60"] = p60()
if __name__ == "__main__": bas(__file__, R)
