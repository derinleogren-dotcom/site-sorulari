import sys, os; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
from svciz import _id
R = {}
def serp(n, r, ara, tohum=1, oran=1):
    q = random.Random(tohum); L = []; a = ara
    for t in range(60000):
        if len(L) == n: break
        if t % 1500 == 1499: a *= .97
        u = q.uniform(0, 2 * math.pi); m = r * math.sqrt(q.random()); x, y = m * math.cos(u), m * math.sin(u)
        if all((x - i) ** 2 + (y - j) ** 2 > a * a for i, j in L): L.append((x, y))
    return [(x, y * oran) for x, y in L]
# ---------- P06 alyuvarlar
def yuvarlak(x, y, r): d, u = grad("#f6b9b0", "#e0645c", "r", "#ee8d84"); d = d.replace('cx=".36" cy=".32" r=".75"', 'cx=".5" cy=".5" r=".55"'); return d + el(round(x), round(y), r, round(r * .97), u, "#a8322f", 3.5) + el(round(x), round(y), round(r * .42), round(r * .4), "#fbdcd6", "none", 0, .85) + yol(f"M{x-r*.72:.0f} {y-r*.2:.0f}A{r*.78} {r*.78} 0 0 1 {x-r*.15:.0f} {y-r*.74:.0f}", c="#fff", k=4, op=.6)
def orak(x, y, b, don): return g(yol("M-68 24C-46-52 46-54 69 22C40 6-32 2-68 24z", "#e5746b", "#a8322f", 3.2) + yol("M-40-10C-20-26 18-28 38-13", c="#fbd0c9", k=5, op=.9), round(x), round(y), b, don)
def gor(hasta):
    W, H, r = 820, 740, 340; q = random.Random(4); zem = "#fdf3e6"
    if not hasta: ic = "".join(yuvarlak(410 + a, 370 + b, q.randint(48, 52)) for a, b in serp(20, 284, 118, 3))
    else:
        P = serp(20, 278, 122, 21); Y = {3, 8, 12, 17}; ic = "".join(yuvarlak(410 + a, 370 + b, 49) if i in Y else orak(410 + a, 370 + b, q.uniform(.92, 1.08), (i * 67 + 20) % 360) for i, (a, b) in enumerate(P))
    return duvar(W, H, "#e9edf0") + el(420, 384, r + 4, renk="#000", c="none", k=0, op=.13) + mikroskop_alani(410, 370, r, ic, zem)
R["P06"] = paneller([gor(False), gor(True)], 820, 740)

# ---------- P48 bardak-boncuk modeli malzemeleri
def karton(x, y, w=210, h=250):
    a, b = w / 2, w * .36; d, u = grad("#ffffff", "#d5dce0", "x", "#f6f8f9")
    s = golge(x, y + 4, a * .95) + d + yol(f"M{x-a} {y-h}L{x-b} {y-8}A{b} 16 0 0 0 {x+b} {y-8}L{x+a} {y-h}z", u, K, 4) + yol(f"M{x-a+13} {y-h*.62}L{x-a+22} {y-h*.4}A{a-20} 20 0 0 0 {x+a-22} {y-h*.4}L{x+a-13} {y-h*.62}A{a-13} 20 0 0 1 {x-a+13} {y-h*.62}z", "#f0b45a", K, 2.5)
    return s + el(x, y - h, a, 26, "#ffffff", K, 4) + el(x, y - h + 2, a - 13, 18, "#cbd4d9", "#8b98a4", 2.5)
def bon(x, y, r, renk): return el(round(x), round(y), r, renk=renk, k=2.6) + el(round(x + r * .1), round(y - r * .5), r * .3, r * .15, "#1f2933", "none", 0, .6) + el(round(x - r * .42), round(y - r * .1), r * .2, r * .3, "#fff", "none", 0, .75)
def kase_b(x, y, w, renk, bonc, t):
    a, e, T = w / 2, w * .15, y - 100; P = sorted(serp(26, a * .74, 36, t, .34), key=lambda p: p[1]); s = golge(x, y + 3, a * .75) + el(x, T, a, e, renk, K, 4) + el(x, T + 4, a * .91, e * .8, "#000", "none", 0, .14)
    s += "".join(bon(x + p, T - 4 + r_, 21, bonc) for p, r_ in P) + yol(f"M{x-a} {T}A{a} {e} 0 0 0 {x+a} {T}C{x+a} {y-34} {x+a*.6} {y} {x+a*.42} {y}H{x-a*.42}C{x-a*.6} {y} {x-a} {y-34} {x-a} {T}z", renk, K, 4)
    return s + yol(f"M{x-a*.84} {T+e+16}Q{x-a*.76} {y-32} {x-a*.5} {y-14}", c="#fff", k=7, op=.65)
def defter(x, y):
    def P(u, v): return round(x + u * 430 + v * -70, 1), round(y + v * 210, 1)   # eğik düzlem
    s = cokgen([(a + 10, b + 16) for a, b in (P(0, 0), P(1, 0), P(1, 1), P(0, 1))], "#000", "none", 0, .15) + cokgen([P(-.02, -.03), P(1.02, -.03), P(1.02, 1.05), P(-.02, 1.05)], "#3f7f8c", K, 4) + cokgen([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], "#fffdf5", K, 2.5)
    s += "".join(cizgi(*P(.05, v), *P(.95, v), "#9cc4e0", 2.5) for v in [.16 + i * .1 for i in range(8)]) + cizgi(*P(.14, .02), *P(.14, .98), "#e58a86", 2.5)
    for i in range(12): a, b = P(.04 + i * .083, -.01); s += yol(f"M{a} {b+12}q-8-26 4-28t4 22", c=K, k=4)
    kal = dik(6, 10, 330, 20, "#000", 4, "none", 0, .13) + dik(0, -12, 280, 24, "#d8443f", 2) + cizgi(6, -4, 276, -4, "#fff", 3, op=.5) + cokgen([(280, -12), (280, 12), (332, 0)], "#f0d9b5") + cokgen([(316, -4), (316, 4), (332, 0)], "#333", k=1) + dik(-32, -12, 22, 24, "#e8b0b0", 5) + dik(-13, -13, 17, 26, "#b9c2c9", 0, k=2)
    return s + g(kal, x + 110, y + 150, 1, -14)
def bez(x, y):
    s = yol(f"M{x-190} {y-6}L{x-120} {y-96}Q{x} {y-112} {x+150} {y-100}L{x+196} {y-4}Q{x+100} {y+20} {x} {y+8}T{x-190} {y-6}z", "#000", "none", 0, .13, 'transform="translate(8,12)"')
    s += yol(f"M{x-190} {y-6}L{x-120} {y-96}Q{x} {y-112} {x+150} {y-100}L{x+196} {y-4}Q{x+100} {y+20} {x} {y+8}T{x-190} {y-6}z", "#7fb58a", K, 4) + yol(f"M{x-168} {y-34}L{x-104} {y-112}Q{x+10} {y-128} {x+140} {y-114}L{x+182} {y-32}Q{x+90} {y-10} {x} {y-22}T{x-168} {y-34}z", "#97c9a1", K, 4)
    return s + yol(f"M{x-140} {y-40}L{x-88} {y-104}Q{x+10} {y-116} {x+124} {y-105}L{x+156} {y-40}Q{x+80} {y-24} {x} {y-35}T{x-140} {y-40}z", c="#f3faf4", k=4) + yol(f"M{x-40} {y-98}Q{x-20} {y-70} {x-46} {y-46}M{x+70} {y-100}Q{x+60} {y-70} {x+84} {y-44}", c="#5f9a6c", k=4, op=.7)
def p48():
    W, H = 1800, 860; d, u = grad("#e7c696", "#d3a873"); s = duvar(W, H, "#dbe6ee") + d + dik(0, 230, W, H - 230, u, c="none", k=0) + cizgi(0, 230, W, 230, K, 4) + "".join(yol(f"M{60+i*241%700} {290+i*58}q{260} {(-1)**i*12} 520 0t560 0", c="#a87846", k=2.5, op=.35) for i in range(10))
    s += karton(300, 450) + karton(560, 450) + kase_b(980, 430, 330, "#fbf7ee", "#9ad4f5", 3) + kase_b(1420, 430, 330, "#fbf7ee", "#4d565f", 6)
    return W, H, s + g(bez(0, 0), 370, 750, 1.35) + defter(1010, 560)
R["P48"] = p48()
if __name__ == "__main__": bas(__file__, R)
