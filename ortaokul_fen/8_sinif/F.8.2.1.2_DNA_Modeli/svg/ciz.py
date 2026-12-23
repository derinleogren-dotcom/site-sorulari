import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *; from seker import *
from svciz import _id
R = {}
# Sağa dönen sarmal: x = A cos(a), yukarı çıktıkça a artar; sin(a) < 0 iken öndedir.
def dilim(x, y0, y1, A, a0, a1, B, faz, on, n=240):
    """Bir kenarın öndeki (on=True) ya da arkadaki parçalarını nokta listeleri olarak verir. y0 alt, y1 üst."""
    L, seg = [], []
    for i in range(n + 1):
        t = i / n; a = a0 + (a1 - a0) * t + faz; p = (x + A * math.cos(a), y0 + (y1 - y0) * t - B * math.sin(a))
        if (math.sin(a) < 0) == on: seg.append(p)
        elif seg: L.append(seg + [p]); seg = []
    if seg: L.append(seg)
    return [s for s in L if len(s) > 1]
def halat(d, k=22, renk="#c49355", koyu="#6d4722", acik="#e8c594"):
    return yol(d, c=koyu, k=k + 6) + yol(d, c=renk, k=k) + f'<path d="{d}" fill="none" stroke="{koyu}" stroke-width="{k*.8}" stroke-dasharray="3 13" opacity=".6"/><path d="{d}" fill="none" stroke="{acik}" stroke-width="{k*.4}" stroke-dasharray="7 9" stroke-dashoffset="-5" opacity=".8"/>'

# ---------- P02 halat merdiven
def zem02():
    W, H = 800, 900; s = duvar(W, H, "#e7eff0"); q = random.Random(2)
    for j in range(12):
        for i in range(-1, 7): s += dik(i * 136 + (68 if j % 2 else 0), 96 + j * 70, 130, 64, q.choice(["#e9dcd0", "#eee3d8", "#e4d5c8"]), 3, "#d3c0b0", 2)
    return s + dik(0, 0, W, 88, "#a97346", 0) + yol("M0 26q200-14 400 0t400-6M0 60q180 12 380-2t420 6", c="#7b4e2b", k=3, op=.6)
def bagla(x): return "".join(yol(f"M{x-20} {i}Q{x} {i+16} {x+20} {i}", c="#6d4722", k=14) + yol(f"M{x-20} {i}Q{x} {i+16} {x+20} {i}", c="#c49355", k=9) for i in (14, 32, 50))
def basamak(x1, x2, y):
    a, b = sorted((x1, x2)); return dik(round(a - 14), round(y - 11), round(b - a + 28), 22, "#d9a465", 9, k=3) + cizgi(a - 2, y - 4, b + 2, y - 4, "#f3d2a4", 4)
def p02a():
    s = zem02() + "".join(halat(f"M{x} 66V872") for x in (240, 560)) + bagla(240) + bagla(560)
    return s + "".join(basamak(240, 560, 140 + i * 63) + "".join(dik(x - 17, 140 + i * 63 - 8, 34, 16, "#a87843", 6, k=2.5) for x in (240, 560)) for i in range(12))
def p02b():
    x, A, y0, y1, a0, a1 = 400, 160, 872, 80, math.pi * .42 - 2 * math.pi * 2 , math.pi * 0.0; s = zem02(); B = 0; a0 = -4 * math.pi + .25
    s += halat("M240 66V84") + halat("M560 66V84") + bagla(240) + bagla(560)
    for f in (0, math.pi):
        for p in dilim(x, y0, y1, A, a0, a1, B, f, False): s += halat(egri(p[::4] + p[-1:]))
    for i in range(12):
        y = 140 + i * 63; a = a0 + (a1 - a0) * (y0 - y) / (y0 - y1); c = A * math.cos(a); s += basamak(x - abs(c), x + abs(c), y)
    for f in (0, math.pi):
        for p in dilim(x, y0, y1, A, a0, a1, B, f, True): s += halat(egri(p[::4] + p[-1:]))
    return s
R["P02"] = paneller([p02a(), p02b()], 800, 900)

# ---------- P06 düz şekerleme modeli
def p06():
    W, H = 1760, 680; s = ust(W, H, "#bfe0dc", "#a3cbc6"); X = [150 + i * 162 for i in range(10)]; c = dict(k="#e04848", y="#4caf50", s="#f3c623", b="#fbfbf7")
    s += dik(50, 70, 1660, 540, "#fdfaf2", 10, "#cfc6b2", 3)   # altındaki kâğıt
    for x, (a, b) in zip(X, ["ky", "sb", "bs", "yk", "ky", "bs", "yk", "sb", "yk", "sb"]): s += kurdan(x, 150, x, 530, 12) + jelibon(x, 304, 36, c[a]) + jelibon(x, 376, 36, c[b])
    s += meyan(80, 175, 1680, 175, k=46) + meyan(80, 505, 1680, 505, k=46)
    return W, H, s + "".join(marsmelov(x, 175, 33, -4) + marsmelov(x, 505, 33, 5) for x in X)
R["P06"] = p06()

# ---------- P08 X ışını saçılma fotoğrafı
def p08():
    W, H = 1700, 940; cx, cy = 850, 470; F = _id(); F2 = _id(); C = _id(); s = ust(W, H, "#5d4a3c") + ahsap_ust(W, H, "#7b5c44", 5, 4)
    d, u = grad("#e6e6e4", "#6e6f70", "r", "#b4b5b5"); d = d.replace('cx=".36" cy=".32" r=".75"', 'cx=".5" cy=".5" r=".62"')
    s += f'<filter id="{F}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter><filter id="{F2}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="17"/></filter>'
    s += dik(cx - 420, cy - 420, 860, 860, "#000", 6, "none", 0, .3) + dik(cx - 430, cy - 430, 860, 860, "#f4f1e8", 5, k=3) + d + dik(cx - 396, cy - 396, 792, 792, u, c="#222", k=3) + f'<clipPath id="{C}"><rect x="{cx-394}" y="{cy-394}" width="788" height="788"/></clipPath><g clip-path="url(#{C})">'
    a = f'<g filter="url(#{F2})">' + el(cx, cy, 70, 62, "#3a3a3a", "none", 0, .55)
    for t in (1, -1):   # üst ve alttaki geniş koyu yaylar
        a += yol(f"M{cx-150} {cy-t*318}Q{cx} {cy-t*362} {cx+150} {cy-t*318}", c="#1d1d1d", k=54, op=.9)
        for t2 in (1, -1): a += cizgi(cx, cy, cx + t2 * 190, cy - t * 285, "#3f3f3f", 46, op=.33)
    a += '</g>' + f'<g filter="url(#{F})">'
    for n, w, o in [(1, 74, .8), (2, 84, .92), (3, 88, .9), (5, 80, .62)]:   # sarmal deseni: çapraz kollar üzerinde yatay lekeler
        for tx in (1, -1):
            for ty in (1, -1): x, y = cx + tx * n * 38, cy - ty * n * 56; a += yol(f"M{x-w/2} {y+ty*4}Q{x} {y-ty*5} {x+w/2} {y+ty*5}", c="#141414", k=25 - n, op=o)
    a += el(cx, cy, 34, renk="#efefed", c="#2a2a2a", k=7) + '</g>'; q = random.Random(6)
    s += a + "".join(el(q.randint(cx - 390, cx + 390), q.randint(cy - 390, cy + 390), q.choice([1.2, 1.8]), renk=q.choice(["#fff", "#222"]), c="none", k=0, op=.28) for _ in range(420)) + '</g>'
    s += lup(215, 330, 130, 24) + g(dik(-13, -230, 26, 400, "#e0b13e", 3) + cokgen([(-13, 170), (13, 170), (0, 222)], "#f0d9b5") + cokgen([(-5, 202), (5, 202), (0, 222)], "#333", k=1) + dik(-13, -258, 26, 34, "#d98c8c", 5) + dik(-14, -232, 28, 18, "#b9c2c9", 0, k=2), 1510, 500, 1, 16)
    return W, H, s
R["P08"] = p08()

# ---------- P23 fermuar
def p23():
    W, H = 1760, 720; cy = 360; s = ust(W, H, "#eef0f2"); xs = 860; bz = 118
    ay = lambda x: 0 if x <= xs else ((x - xs) / 885) ** 1.25 * 205
    for t in (1, -1):
        P = [(x, cy + t * (ay(x) + 8)) for x in range(20, 1745, 40)]; Q = [(x, y + t * bz) for x, y in P][::-1]
        s += yol(egri([(x + 6, y + 12) for x, y in P]) + "L" + egri([(x + 6, y + 12) for x, y in Q])[1:] + "z", "#000", "none", 0, .12) + yol(egri(P) + "L" + egri(Q)[1:] + "z", "#3f72ad", K, 4)
        for o in (34, 96): s += f'<path d="{egri([(x, y + t * o) for x, y in P])}" fill="none" stroke="#d7e4f2" stroke-width="3" stroke-dasharray="13 9"/>'
    dis = lambda x, y, don: g(dik(-9, -7, 18, 40, "#c9d1d8", 6, k=2.6) + dik(-11, -11, 22, 17, "#dde3e8", 7, k=2.6) + cizgi(-4, 8, -4, 26, "#fff", 3, op=.8), round(x, 1), round(y, 1), 1, round(don, 1))
    for i in range(72):
        x = 40 + i * 23.6; t = 1 if i % 2 else -1
        if x > 1735 or xs - 40 < x < xs + 40: continue
        eg = math.degrees(math.atan2(ay(x + 5) - ay(x - 5), 10)) * t
        s += dis(x, cy + t * (ay(x) - (0 if x < xs else 6)), eg if t == 1 else 180 + eg)
    k = yol(f"M{xs-92} {cy-40}H{xs-10}L{xs+72} {cy-78}Q{xs+96} {cy-80} {xs+92} {cy-52}L{xs+66} {cy}L{xs+92} {cy+52}Q{xs+96} {cy+80} {xs+72} {cy+78}L{xs-10} {cy+40}H{xs-92}Q{xs-104} {cy} {xs-92} {cy-40}z", "#e2b63c", K, 4) + yol(f"M{xs-80} {cy-28}H{xs-10}L{xs+66} {cy-64}", c="#fff3c4", k=6, op=.9)
    k += dik(xs - 58, cy - 14, 70, 28, "#c1932a", 12) + dik(xs - 236, cy - 30, 190, 60, "#e2b63c", 28, k=4) + dik(xs - 214, cy - 13, 74, 26, "#3f72ad", 13, k=3) + cizgi(xs - 126, cy - 14, xs - 74, cy - 14, "#fff3c4", 6)
    return W, H, s + k
R["P23"] = p23()

# ---------- P43 kenar malzemeleri
def halka(): d = "M130 262C112 190 176 150 236 168C300 186 318 250 292 306C262 366 150 346 130 262z"; return yol(d, c="#000", k=16, op=.12, ek='transform="translate(5,11)"') + yol(d, c=K, k=21) + yol(d, c="#d9a13b", k=15) + yol("M140 240C136 194 184 168 232 180", c="#f6d58d", k=5)
def cubuk(): dg, u = grad("#f0cf9d", "#b67c43", "x", "#dba868"); return g(dik(-17, -226, 46, 468, "#000", 12, "none", 0, .13) + dg + dik(-22, -236, 44, 472, u, 6, k=4) + yol("M-8-200Q-3-60-9 60T-6 210M9-170Q5-40 10 40T7 180", c="#a06a37", k=2.5) + el(0, -234, 22, 8, "#f3dcb7"), 210, 262, 1, 20)
def paralar():
    q = random.Random(4); s = el(222, 432, 124, 28, "#000", "none", 0, .16)
    for i in range(10):
        x, y = 210 + q.randint(-7, 7), 408 - i * 25; s += yol(f"M{x-105} {y-14}V{y+8}A105 32 0 0 0 {x+105} {y+8}V{y-14}z", "#c9a13d" if i % 3 else "#b9c0c6") + "".join(cizgi(x + a, y + 2 + 26 * math.sqrt(1 - (a / 105) ** 2) - 8, x + a, y + 26 * math.sqrt(1 - (a / 105) ** 2) + 9, "#000", 1.6, op=.3) for a in range(-90, 91, 15)) + el(x, y - 14, 105, 32, "#ecc95f" if i % 3 else "#dfe4e8")
    return s + el(x, y - 14, 80, 22, "none", "#a8842c", 2.5) + yol(f"M{x-18} {y-14}l12-8 8 6 14-5-6 9 8 7-16-1-10 6-2-9z", "#f7dd8c", "#a8842c", 2)
tel43 = "M70 470C40 380 150 372 190 312S130 178 214 138S338 128 352 48"
R["P43"] = paneller([ust(420, 520, "#eef2f5") + cubuk(), ust(420, 520, "#f6efe6") + yol(tel43, c="#000", k=26, op=.1, ek='transform="translate(6,12)"') + tuylu(tel43, "#a678c9", "#5e3a80", 24), ust(420, 520, "#eaf3ec") + halka(), ust(420, 520, "#f1eef6") + paralar()], 420, 520)

# ---------- P44 yapboz parçaları
def parca(x, y, renk, sag=None, sol=None, w=300, h=230, don=0, gol=True):
    """sag: çıkıntı, sol: girinti; 'u' üçgen, 'd' yuvarlak. (x,y) sol üst köşe."""
    m = h / 2; cik = {"u": f"V{m-52}L{w+84} {m}L{w} {m+52}", "d": f"V{m-24}C{w+16} {m-24} {w+18} {m-30} {w+20} {m-34}A46 46 0 1 1 {w+20} {m+34}C{w+18} {m+30} {w+16} {m+24} {w} {m+24}"}.get(sag, "")
    gir = {"u": f"V{m+52}L84 {m}L0 {m-52}", "d": f"V{m+24}C16 {m+24} 18 {m+30} 20 {m+34}A46 46 0 1 0 20 {m-34}C18 {m-30} 16 {m-24} 0 {m-24}"}.get(sol, "")
    d = f"M14 0H{w-14}Q{w} 0 {w} 14{cik}V{h-14}Q{w} {h} {w-14} {h}H14Q0 {h} 0 {h-14}{gir}V14Q0 0 14 0z"
    return g((yol(d, "#000", "none", 0, .14, 'transform="translate(7,13)"') if gol else "") + yol(d, renk, K, 4) + yol(f"M20 14H{w-24}", c="#fff", k=7, op=.55), x, y, 1, don)
def p44():
    W, H = 1560, 660; s = ust(W, H, "#f0ede6"); a, m, y, sa = "#e04848", "#3f7fd0", "#4caf50", "#f3c623"
    s += parca(360, 54, m, None, "u") + parca(60, 54, a, "u") + parca(1200, 54, sa, None, "d") + parca(900, 54, y, "d")
    return W, H, s + parca(806, 378, sa, None, "d") + parca(452, 378, a, "u") 
R["P44"] = p44()

# ---------- P51 şekerlemeler
def damla(x, y, r, renk="#8e4fb5"):
    return el(x + 3, y + 6, r, renk="#000", c="none", k=0, op=.14) + yol(f"M{x-r} {y+r*.55}Q{x-r*.85} {y-r} {x} {y-r}T{x+r} {y+r*.55}Q{x} {y+r*1.15} {x-r} {y+r*.55}z", renk) + "".join(el(round(x + a, 1), round(y + b, 1), 1.8, renk="#fff", c="none", k=0, op=.85) for a, b in serp(8, r * .7, r * .4, int(x * 3 + y)))
def kalem(x, y, L=330, renk="#e0b13e", don=0): return g(dik(4, 0, L, 22, "#000", 4, "none", 0, .15) + dik(0, -11, L - 50, 22, renk, 2) + cizgi(4, -3, L - 54, -3, "#fff", 3, op=.5) + cokgen([(L - 50, -11), (L - 50, 11), (L, 0)], "#f0d9b5") + cokgen([(L - 16, -3.6), (L - 16, 3.6), (L, 0)], "#333", k=1) + dik(-34, -11, 24, 22, "#d98c8c", 5) + dik(-14, -12, 18, 24, "#b9c2c9", 0, k=2), x, y, 1, don)
def p51():
    W, H = 1800, 860; s = ahsap_ust(W, H, "#e3cba6", 5, 21); q = random.Random(2)
    s += g(dik(8, 12, 420, 300, "#000", 2, "none", 0, .13) + dik(0, 0, 420, 300, "#ffffff", 2, "#9aa6b0", 2.5), 1330, 60, 1, 5) + kalem(1390, 270, 320, "#4f9bd0", -24)
    s += meyan(70, 78, 860, 64, k=38) + meyan(80, 146, 880, 136, k=38)
    s += kase_ust(190, 390, 145, "#b7d6ea", "".join(marsmelov(190 + a, 390 + b, 21, q.randint(-70, 70)) for a, b in serp(17, 98, 46, 3))) + kase_ust(1115, 190, 145, "#f7efd9", "".join(damla(1115 + a, 190 + b, 21) for a, b in serp(17, 98, 46, 8)))
    s += kurdan_kutu(1350, 520, 270, 190, "#4f8f6f", -7, 5) + kurdan(1330, 760, 1540, 800, 9) + kurdan(1470, 770, 1690, 752, 9)
    for (x, y, c), t in zip([(520, 390, "#e04848"), (815, 482, "#4caf50"), (450, 690, "#f3c623"), (1080, 660, "#f08c2e")], (1, 2, 3, 4)): s += kase_ayi(x, y, 142, c, "#ffffff", 11, t, .84)
    return W, H, s
R["P51"] = p51()

# ---------- P55 güneş kremi deneyi malzemeleri
def petri_egik(x, y, w=230, tohum=1):
    a, e, h = w / 2, w * .17, 30; q = random.Random(tohum); s = golge(x, y + e * .75, a * 1.05)
    s += yol(f"M{x-a} {y-h}V{y}A{a} {e} 0 0 0 {x+a} {y}V{y-h}z", "#e4f0f6", K, 3.5) + yol(f"M{x-a+4} {y-12}V{y}A{a-4} {e-3} 0 0 0 {x+a-4} {y}V{y-12}z", "#ecd9a4", "none", 0) + el(x, y - 12, a - 4, e - 3, "#f6ecc9", "#c9b27a", 2)
    s += "".join(el(round(x + u), round(y - 12 + v), q.randint(4, 7), 2.8, "#fffaf0", "#cdb98a", 1.2) for u, v in serp(34, a * .84, 13, tohum, .32)) + el(x, y - h, a, e, "#ffffff", K, 3.5, .28) + el(x, y - h, a, e, "none", K, 3.5)
    return s + yol(f"M{x-a*.82} {y-h+e*.38}A{a*.95} {e*.92} 0 0 1 {x-a*.3} {y-h-e*.8}", c="#fff", k=5, op=.9)
def uv_lamba(x, y):
    d, u = grad("#a66bff", "#a66bff"); s = golge(x, y + 3, 130) + yol(f"M{x-105} {y}Q{x-100} {y-34} {x} {y-36}T{x+105} {y}z", "#4a5560") + yol(f"M{x-10} {y-34}L{x-80} {y-230}L{x+50} {y-400}", c=K, k=22) + yol(f"M{x-10} {y-34}L{x-80} {y-230}L{x+50} {y-400}", c="#9aa7b2", k=15) + el(x - 80, y - 230, 17, renk="#4a5560")
    s += cokgen([(x + 10, y - 322), (x + 330, y - 322), (x + 390, y - 190), (x - 50, y - 190)], "#b58cf5", "none", 0, .25)
    return s + yol(f"M{x+30} {y-420}H{x+310}Q{x+330} {y-420} {x+336} {y-400}L{x+352} {y-338}H{x-12}L{x+4} {y-400}Q{x+10} {y-420} {x+30} {y-420}z", "#5b6670", K, 4) + dik(x + 6, y - 340, 328, 30, "#e2ccff", 14, "#6b3fb0", 4) + dik(x + 6, y - 340, 24, 30, "#c6cfd6", 4) + dik(x + 310, y - 340, 24, 30, "#c6cfd6", 4) + cizgi(x + 44, y - 330, x + 296, y - 330, "#ffffff", 6) + cizgi(x + 34, y - 402, x + 300, y - 402, "#fff", 6, op=.4)
def krem(x, y):
    s = golge(x, y + 2, 66) + yol(f"M{x-70} {y-300}H{x+70}L{x+46} {y-52}H{x-46}z", "#ffd166", K, 4) + dik(x - 74, y - 312, 148, 24, "#f2b134", 3, k=3.5) + "".join(cizgi(x - 62 + i * 14, y - 308, x - 62 + i * 14, y - 292, "#a87514", 2) for i in range(10)) + dik(x - 44, y - 54, 88, 54, "#ffffff", 7, k=4) + "".join(cizgi(x - 32 + i * 13, y - 44, x - 32 + i * 13, y - 10, "#c2ccd3", 3) for i in range(6))
    return s + g(gunes(0, 0, 60, 12), x, y - 190, .52) + cizgi(x - 52, y - 274, x - 36, y - 80, "#fff", 8, op=.6)
def film(x, y):
    a, r = 150, 46; s = golge(x, y + 4, 170) + yol(f"M{x-a+20} {y-r*2+4}H{x+a-20}L{x+a+20} {y+18}H{x-a+60}z", "#dff0f8", "#8fb3c9", 2.5, .7) + yol(f"M{x-a} {y-2*r}H{x+a}A22 {r} 0 0 1 {x+a} {y}H{x-a}A22 {r} 0 0 1 {x-a} {y-2*r}z", "#cfe7f3", K, 4, .95) + yol(f"M{x-a+20} {y-2*r+18}H{x+a-10}M{x-a+20} {y-2*r+32}H{x+20}", c="#fff", k=6) 
    return s + el(x - a, y - r, 22, r, "#e9f4fa", K, 4) + el(x - a, y - r, 12, 25, "#c08a57", K, 3) + el(x - a, y - r, 7, 16, "#6d4c2c", "none", 0)
def saat(x, y):
    s = golge(x, y + 2, 78) + dik(x - 13, y - 194, 26, 26, "#8b98a4", 4) + cizgi(x + 54, y - 160, x + 70, y - 178, K, 13) + cizgi(x - 38, y - 10, x - 52, y, K, 11) + cizgi(x + 38, y - 10, x + 52, y, K, 11) + el(x, y - 86, 82, renk="#e5633f", k=4) + el(x, y - 86, 64, renk="#ffffff", k=3)
    return s + "".join(cizgi(x + 48 * math.cos(i * math.pi / 6), y - 86 + 48 * math.sin(i * math.pi / 6), x + 58 * math.cos(i * math.pi / 6), y - 86 + 58 * math.sin(i * math.pi / 6), K, 4 if i % 3 == 0 else 2.5) for i in range(12)) + cizgi(x, y - 86, x + 24, y - 122, "#c62828", 5) + el(x, y - 86, 6, renk=K)
def gozluk(x, y):
    l = "M-14-34Q-20-46-60-46T-132-34Q-138 30-88 34T-14-34z"; s = golge(x, y + 34, 140) + yol(f"M{x-130} {y-26}Q{x-150} {y-86} {x-92} {y-92}M{x+130} {y-26}Q{x+150} {y-86} {x+92} {y-92}", c=K, k=12)
    return s + yol(f"M{x-20} {y-26}Q{x} {y-44} {x+20} {y-26}", c=K, k=11) + g(yol(l, "#f0a13a", K, 8, .9) + cizgi(-104, -22, -76, 14, "#fff", 8, op=.6), x, y) + ayna(g(yol(l, "#f0a13a", K, 8, .9) + cizgi(-36, -22, -64, 14, "#fff", 8, op=.6), x, y), x)
def p55():
    W, H = 1840, 860; s = masa(W, H, 330, "#f0f2f4", "#d6dfd3") + uv_lamba(200, 500) + krem(720, 480) + saat(930, 470) + film(1230, 450) + gozluk(1620, 440)
    for i in range(6): s += petri_egik(520 + (i % 3) * 400 + (180 if i >= 3 else 0), 610 + 165 * (i // 3), 330, i + 3)
    return W, H, s
R["P55"] = p55()

# ---------- P56 deniz fenerinde döner merdiven
def p56():
    W, H = 1700, 1000; dg, u = grad("#8ec9ee", "#eaf6fb"); s = dg + dik(0, 0, W, 700, u, c="none", k=0) + bulut(230, 180, 1.2) + bulut(1450, 260, 1.4) + bulut(1200, 90, .7) + dik(0, 700, W, 300, "#3f8fc0", c="none", k=0)
    q = random.Random(9); s += "".join(yol(f"M{q.randint(0,1650)} {q.randint(720,900)}q20-10 40 0t40 0", c="#bfe1f2", k=4, op=.7) for _ in range(26))
    s += yol("M330 1000Q380 880 520 890Q700 850 850 880Q1050 850 1180 900Q1320 890 1370 1000z", "#8f8a80", K, 4) + yol("M420 960q60-40 130-30M1130 940q90-10 130 40", c="#6d685f", k=4)
    T, D = 180, 940; f = lambda y, t: 850 + t * (250 + 62 * (y - T) / (D - T))   # kule dış duvarı
    s += cokgen([(f(T, -1), T), (f(T, 1), T), (f(D, 1), D), (f(D, -1), D)], "#e8dcc6", K, 5)
    for i in range(8):
        y = T + i * 95
        for j in range(-1, 8):
            x = f(y, -1) + j * 90 + (45 if i % 2 else 0) + 30
            if x > f(y, -1) + 20 and x + 80 < f(y, 1) - 20: s += dik(round(x), y + 6, 82, 83, "#efe5d2", 4, "#d6c6a9", 2)
    for t in (1, -1):
        for i in range(8):
            a, b = T + i * 95, T + (i + 1) * 95; s += cokgen([(f(a, t), a), (f(a, t) - t * 44, a), (f(b, t) - t * 44, b), (f(b, t), b)], "#d64545" if i % 2 == 0 else "#ffffff", K, 3.5)
    s += dik(560, T - 26, 580, 30, "#4a5560", 4) + dik(690, 74, 320, 82, "#fff1a8", 4, k=4) + "".join(cizgi(690 + i * 64, 74, 690 + i * 64, 156, K, 4) for i in range(1, 5)) + yol("M650 76Q770 60 850 14Q930 60 1050 76z", "#d64545", K, 4) + el(850, 116, 27, renk="#ffd23f")
    # iki korkuluk + basamaklar (sağa dönen, hafif üstten bakış)
    x, y0, y1, A, B, a0, a1 = 850, 900, 226, 196, 0, math.pi * .12, math.pi * 4.12; rk = lambda p: yol(egri(p[::3] + p[-1:]), c=K, k=25) + yol(egri(p[::3] + p[-1:]), c="#3f7f8c", k=18) + yol(egri(p[::3] + p[-1:]), c="#9fd0d8", k=5, op=.8)
    s += el(x, 912, 236, 30, "#000", "none", 0, .15)
    for h in (0, math.pi):
        for p in dilim(x, y0, y1, A, a0, a1, B, h, False): s += rk(p)
    N = 21
    for i in range(N):   # eşit aralıklı düz basamaklar, uçları iki korkulukta
        t = (i + .5) / N; a = a0 + (a1 - a0) * t; y = y0 + (y1 - y0) * t; c = max(12, abs(A * math.cos(a)))
        s += yol(f"M{x-c:.0f} {y:.0f}L{x-c+10:.0f} {y-9:.0f}H{x+c-10:.0f}L{x+c:.0f} {y:.0f}z", "#f0cf9d", K, 2.5) + dik(round(x - c), round(y), round(2 * c), 10, "#b9824c", 2, k=2.5)
    for h in (0, math.pi):
        for p in dilim(x, y0, y1, A, a0, a1, B, h, True): s += rk(p)
    return W, H, s
R["P56"] = p56()
if __name__ == "__main__": bas(__file__, R)
