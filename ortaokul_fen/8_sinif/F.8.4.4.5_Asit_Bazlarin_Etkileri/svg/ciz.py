import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ek import *
R = {}
SIRKE = "#efe9c4"
def kabarcik2(cx, cy, a, b, n, tohum):  # yumurta kabuğuna yapışmış kabarcıklar
    r = random.Random(tohum); s = ""
    for i in range(n):
        t = i * 2.39996; q = math.sqrt((i + .5) / n); s += el(round(cx + a * q * math.cos(t)), round(cy + b * q * math.sin(t)), round(r.uniform(4, 9), 1), renk="#ffffff", c="#7f9aa8", k=2, op=.95)
    return s
def kabuklu(x, y, a, b): return yumurta(x, y, a, b, "#efe2cf")
def yarim(x, y, a, b):  # yer yer çözülmüş kabuk
    D = oval(a, b); t = yol(D, "#f7dcae", "none", 0) + "".join(yol(p, "#f5ede0", "#b9a88f", 2.5) for p in (
        f"M{-a} {-b*.2}Q{-a*.4} {-b*.5} {-a*.1} {-b*.25}T{a*.3} {-b*.5}L{a*.4} {-b*1.1}H{-a}z", f"M{a*.1} {b*.1}Q{a*.5} {-b*.2} {a*1.1} {-b*.1}V{b*.6}Q{a*.6} {b*.7} {a*.5} {b*.4}T{a*.1} {b*.1}z", f"M{-a*1.1} {b*.3}Q{-a*.5} {b*.1} {-a*.4} {b*.45}T{a*.1} {b*.75}V{b*1.1}H{-a*1.1}z"))
    return g(kirpyol(t, D) + yol(D, k=3.5), x, y, 1, 90)
def ciplak(x, y, a, b, don=90, sari=.5):
    D = oval(a, b); d, u = grad("#fff5dc", "#f0bf78", "r", "#f8dba6"); d2, u2 = grad("#ffc64a", "#ee9a22", "r")
    return g(d + d2 + yol(D, u, "#9c6a2c", 4, .93) + el(a * .08, b * .18, a * sari, a * sari, u2, "#d98a1e", 2, .8) + yol(f"M{-a*.55} {b*.3}C{-a*.7} {-b*.2} {-a*.4} {-b*.6} {-a*.1} {-b*.75}", c="#fff", k=8, op=.85), x, y, 1, don)
def kopuk(x0, x1, y, r=13, tohum=1):
    q = random.Random(tohum); return "".join(el(round(x), y + j * 13 + q.randint(-4, 4), q.randint(r - 5, r), renk="#ffffff", c="#9aaab3", k=2) for j in (1, 0) for x in [x0 + (x1 - x0) * i / 17 for i in range(18)])
def kav(x, y, ic, w=400, h=500, su=.8, renk=SIRKE): return kavanoz(x, y, w, h, su, renk, None, ic)
# P02
w, h = 560, 660; zem = tezgah(w, h, 470, "#c99a6b", "#e7eee3"); cx = 280; yy = 590; alt = yy - 100
yuzey = yy - 8 - (500 - 60) * .8
a = zem + kav(cx, yy, kabuklu(cx, alt, 92, 126) + kabarcik2(cx, alt, 120, 86, 62, 1) + kabarcik(170, 270, 390, 380, 16, 3, (4, 8), "#8fa3ad"))
b = zem + kav(cx, yy, yarim(cx, alt, 92, 126) + kabarcik2(cx, alt, 118, 84, 24, 2) + kabarcik(160, 280, 400, 390, 14, 5, (3, 7), "#8fa3ad") + kopuk(98, 462, int(yuzey) - 2, 15, 2))
c = zem + kav(cx, yy, ciplak(cx, yy - 122, 112, 150))
R["P02"] = paneller([a, b, c], w, h)
# P10: cam şişe ve metal kutu, depo rafı
w, h = 820, 640
raf = lambda: duvar(w, h, "#d9dfe0") + "".join(cizgi(0, 90 + i * 120, w, 90 + i * 120, "#c5cdcf", 3) for i in range(5)) + dik(0, 540, w, 44, "#b98556", k=3.5) + dik(0, 584, w, 60, "#8f9ba1", c="none", k=0) + cizgi(0, 584, w, 584, K, 3) + damar(w, 546, 580, 2)
S = "M-130 -16Q-130 0-112 0H112Q130 0 130 -16V-200C130 -270 48 -286 44 -330V-372H-44V-330C-48 -286-130 -270-130 -200z"
p1 = raf() + g(golge(0, 3, 145) + yol(S, "#dcecf5", k=4) + kirpyol(dik(-140, -190, 280, 190, "#bfe0ef", c="none", k=0) + cizgi(-140, -190, 140, -190, "#fff", 4), S) + yol(S, k=5) + dik(-54, -382, 108, 18, "#eaf3f8", 7) + yol("M-34 -382L-28 -402H28L34 -382z", "#e3f1f8") + el(0, -430, 58, 32, "#e3f1f8", K, 4) + cizgi(-104, -190, -104, -34, "#fff", 12, op=.8)
    + yol("M-50 -444Q0 -478 50 -444Q36 -452 24 -446T-4 -450T-30 -445T-50 -444z", "#b7a88c", "#94866c", 2) + "".join(el(random.Random(i).randint(-46, 46), -444 + random.Random(i + 50).randint(-4, 14), 2.2, renk="#94866c", c="none", k=0) for i in range(22)) + yol("M-126 -214C-118 -262-70 -282-54 -318L-46 -314C-60 -276-108 -256-118 -212z", "#b7a88c", "none", 0, .6), 410, 540)
d, u = grad("#98a3aa", "#8a959c", "x", "#dde3e6"); q = random.Random(8)
pas = "".join(yol(f"M{X-r} {Y}q{r*.2}-{r} {r}-{r*.8}t{r} {r*.7}q0 {r*.8}-{r} {r*.7}t-{r}-{r*.6}z", cc, "none", 0, .85) for X, Y, r, cc in ((92, -62, 58, "#b5672f"), (96, -58, 38, "#8c4520"), (-108, -22, 34, "#b5672f"), (-60, -300, 26, "#c0793f"), (20, -20, 30, "#a85c2a"), (-90, -190, 18, "#c0793f"), (130, -240, 26, "#b5672f"), (40, -170, 14, "#b5672f")))
pas += "".join(el(q.randint(-138, 138), q.randint(-318, -14), q.uniform(2.5, 7), renk="#5b4a3e", c="none", k=0, op=.6) for _ in range(75))
KT = "M-145 -340V-10Q0 26 145 -10V-340z"
p2 = raf() + g(golge(0, 10, 165) + d + yol(KT, u, k=4) + kirpyol(pas, KT) + yol("M-145 -300Q0 -268 145 -300M-145 -36Q0 -2 145 -36", c="#5b6670", k=3) + yol(KT, k=4.5) + el(0, -340, 145, 30, "#c9d1d6", K, 4.5) + el(0, -340, 122, 22, "#aab5bc", K, 3)
    + yol("M80 -70L92 -80L106 -72L110 -58L98 -48L84 -54z", "#141a20", "#5a2c12", 4) + yol("M92 -50C94 -36 90 -22 96 -4L106 -4C108 -24 104 -36 104 -51z", "#a9d8ea", "#5f9dc0", 2) + damla(120, -20, 24, "#a9d8ea") + el(112, 12, 66, 10, "#a9d8ea", "#5f9dc0", 3) + damla(150, 62, 26, "#a9d8ea") + damla(150, 24, 18, "#a9d8ea"), 410, 530)
R["P10"] = paneller([p1, p2], w, h)
# P51: asit-metal deneyi malzemeleri
W, H = 1860, 980; s = tezgah(W, H, 230, "#eceff1", "#cfe0d2")
tx = 330; s += tupluk(tx, 470, 6, 88, 150) + "".join(tup(tx + (i - 2.5) * 88, 454, 56, 290, 0) for i in range(6)) + tupluk_on(tx, 470, 6, 88, 150)
s += g(sise(0, 0, 190, 350, .66, "#dbe9a8", "#3b4654") + dik(-95, -196, 190, 150, "#fffdf6", c=K, k=3) + tehlike(0, -121, 68, korozif()), 830, 480) + mezur(1060, 480, 52, 330, 0) + kronometre(1290, 390, 88)
s += eldiven(1545, 490, 1.05, "#7cc0dd", -6, "#4f97b8") + ayna(eldiven(1700, 490, 1.05, "#7cc0dd", -6, "#4f97b8"), 1700)
def serit(x, y, r1, r2, don, egri=0):
    d, u = grad(r1, r1, "x", r2); D = "M-120 -24H120V24H-120z" if not egri else "M-120 -24C-60 -40 -20 -4 40 -20S100 -30 120 -20V28C100 18 60 24 40 28S-60 8-120 24z"
    return g(el(6, 32, 122, 10, "#000", "none", 0, .15) + d + yol(D, u, k=3.5) + cizgi(-104, -10, -40, -10, "#fff", 4, op=.8), x, y, 1.3, don)
s += serit(220, 620, "#d9e0e5", "#ffffff", -8) + serit(265, 745, "#8a959d", "#b4bec5", -8) + serit(310, 870, "#b8683a", "#e39a68", -8)
s += g(yol("M-170 -6C-90 -34 40 -30 170 -3L176 2L170 4C60 -8-60 -10-158 2z", "#c3ccd2") + yol("M-170 6C-90 34 40 30 170 7L176 2L170 0C60 14-60 14-158 2z", "#e1e7eb") + el(-164, 0, 12, 11, "#aab5bc"), 760, 770, 1.35, -16) + gozluk(1420, 760, 480, "#6bb38a")
R["P51"] = (W, H, s)
# P59
w, h = 600, 640; zem = tezgah(w, h, 460, "#dfe5e8", "#f0e4d3")
a = zem + kav(300, 575, kabuklu(300, 480, 88, 122) + kabarcik2(300, 480, 116, 82, 62, 4) + kabarcik(180, 230, 420, 380, 20, 7, (4, 8), "#8fa3ad"), 390, 480)
b = zem + kav(300, 575, ciplak(300, 458, 106, 142), 390, 480)
def burusuk(x, y):
    D = "M-86 6C-92 -20-70 -34-54 -40C-36 -56-22 -42-4 -50C18 -60 32 -46 50 -42C72 -38 90 -22 86 2C92 22 70 30 58 40C36 52 22 40 2 46C-20 54-34 42-54 38C-74 34-88 24-86 6z"
    d, u = grad("#fbe6bd", "#dfa65c", "r"); return g(d + yol(D, u, "#9c6a2c", 4) + el(4, 0, 34, 28, "#e8961f", "none", 0, .6) + yol("M-66 -14Q-46 -2-58 18M-34 -38Q-22 -20-34 0T-28 32M10 -44Q2 -30 14 -20M38 -36Q52 -14 38 2T46 32M66 -16Q56 0 66 16M-8 40Q-2 26-12 14", c="#a8702c", k=3.5) + yol("M-52 -28Q-40 -36-30 -30", c="#fff", k=5, op=.8), x, y)
tuz = lambda x, y: kirpyol(kristal(x - 122, y - 30, x + 122, y - 8, 12, 5, 12), f"M{x-118} {y-70}V{y-24}Q{x-118} {y-6} {x-98} {y-6}H{x+98}Q{x+118} {y-6} {x+118} {y-24}V{y-70}z")
c = zem + kav(153, 575, ciplak(153, 470, 92, 112), 268, 430, .8, "#b5dcf0") + kav(447, 575, burusuk(447, 500), 268, 430, .8, "#b5dcf0") + tuz(447, 575)
R["P59"] = paneller([a, b, c], w, h)
bas(__file__, R)
