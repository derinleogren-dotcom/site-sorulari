import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
from svciz import _id
R = {}
cos, sin, pi = math.cos, math.sin, math.pi
SIYAH = "#0b0f1a"

# ---------------- Ay diski
DENIZ = "M-62-58C-40-84 2-74 4-50C8-30-20-26-24-8C-28 8-60 6-66-14C-70-30-74-44-62-58zM22-62C40-74 66-52 60-34C54-20 30-20 20-34C12-46 12-54 22-62zM46-14C64-20 78-2 70 14C60 26 44 16 42 4C40-4 40-12 46-14zM-50 22C-34 12-14 20-14 36C-16 54-40 56-52 44C-60 36-58 28-50 22zM12 6C24 0 36 8 32 20C26 30 10 28 6 18C6 12 6 8 12 6z"
def ay(r, tur="parlak", ic="", kenar=True):
    """Merkezi (0,0) olan tam Ay diski. ic: diskle kırpılan ek çizim (r=100 birimi)."""
    a, b, m = dict(parlak=("#fffdf0", "#ece2c4", "#b9b3a2"), bakir=("#d98050", "#94401f", "#7a3319"))[tur]; c = _id(); d, u = grad(a, b, "r")
    k = "".join(el(x, y, q, q * .9, "none", m, 2.2, .7) for x, y, q in ((-20, 74, 9), (34, 56, 7), (66, 42, 6), (-78, 12, 6), (8, -84, 5), (56, 66, 5), (-46, 66, 5), (82, -20, 5)))
    s = d + f'<clipPath id="{c}"><circle r="100"/></clipPath><g clip-path="url(#{c})">' + el(0, 0, 101, renk=u, c="none", k=0) + yol(DENIZ, m, "none", 0, .62) + k + ic + '</g>'
    return g(s, 0, 0, r / 100)
def yumusak(cx, cy, R0, renk, op, kalin=5):
    """Geniş yay kenarlı gölge: kenarı hafif yumuşak daire."""
    i = _id(); return f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{R0}"><stop offset="{1-kalin/R0*2:.4f}" stop-color="{renk}" stop-opacity="{op}"/><stop offset="1" stop-color="{renk}" stop-opacity="0"/></radialGradient>' + el(cx, cy, R0, renk=f"url(#{i})", c="none", k=0)
def hilal(r, kal, yon=1):
    """Evre: uçları çapın iki ucunda. kal: parlak kısmın en geniş yeri / r (1 = yarım ay). yon=1 sağ taraf aydınlık."""
    t = 1 - kal; ic = f"A{100*t} 100 0 0 0 0 -100z" if t > 0 else "L0 -100z"; i = _id()
    s = f'<clipPath id="{i}"><path d="M0 -100A100 100 0 0 1 0 100{ic}"/></clipPath><g clip-path="url(#{i})">{ay(100)}</g>'
    return g(s if yon == 1 else f'<g transform="scale(-1,1)">{s}</g>', 0, 0, r / 100)

# ---------------- P02 sahil kasabası, parçalı Güneş tutulması
def uzak(f):  # eş iki dairede örtülen alan oranı f -> merkez uzaklığı / r
    a, b = 0, 2
    for _ in range(50):
        m = (a + b) / 2; A = (2 * math.acos(m / 2) - m / 2 * math.sqrt(4 - m * m)) / pi
        a, b = (m, b) if A > f else (a, m)
    return a
def kasaba(w, h):
    y = 402; s = dik(0, y, w, h - y, "#4d9fc4", c="none", k=0) + "".join(yol(f"M{x} {yy}q12-8 24 0t24 0", c="#bfe3f0", k=3) for x, yy in ((20, 455), (150, 470), (300, 450), (385, 475)))
    for x, b, yk, c, ct in ((0, 62, 62, "#f7efe0", "#c9583f"), (56, 58, 86, "#f3dcc0", "#b94a35"), (112, 70, 58, "#ffffff", "#cf6a45"), (180, 54, 78, "#e8eef0", "#c9583f"), (232, 72, 54, "#f7e6c8", "#b94a35")):
        s += dik(x, y - yk, b, yk + 12, c, k=2.5) + cokgen([(x - 5, y - yk), (x + b / 2, y - yk - 28), (x + b + 5, y - yk)], ct, k=2.5) + "".join(dik(x + b * t - 6, y - yk + 14 + j * 26, 12, 15, "#6f93a8", 1, k=2) for t in (.3, .7) for j in range(2 if yk > 70 else 1))
    s += dik(0, y + 8, 318, 14, "#b9a88c", k=2.5) + yol(f"M318 {y+24}C334 {y-8} 420 {y-10} {w+10} {y+2}V{y+36}H318z", "#8c8074", k=2.5)
    s += yol(f"M360 {y-2}L368 {y-126}H400L408 {y-2}z", "#ffffff") + "".join(cokgen([(368 - q * 8 / 124, y - 126 + q), (400 + q * 8 / 124, y - 126 + q), (400 + (q + 26) * 8 / 124, y - 100 + q), (368 - (q + 26) * 8 / 124, y - 100 + q)], "#d5442f", K, 2) for q in (14, 66)) + dik(362, y - 134, 44, 9, "#4a5560", 2, k=2) + dik(371, y - 158, 26, 24, "#ffe89a", 2, k=2.5) + yol(f"M367 {y-158}Q384 {y-184} 401 {y-158}z", "#d5442f", k=2.5)
    return s
def gkare(f, yon):
    w, h = 450, 490; d, u = grad("#a9d6ef", "#e8f5fb"); s = d + dik(0, 0, w, h, u, c="none", k=0) + kasaba(w, h); r = 92; x, y = 225, 128; c = _id()
    d, u = grad("#ffef9e", "#fbb829", "r"); s += el(x, y, r + 20, renk="#fff3b0", c="none", k=0, op=.45) + d + el(x, y, r, renk=u, c="#d98f12", k=3)
    if f: s += f'<clipPath id="{c}"><circle cx="{x}" cy="{y}" r="{r+1.5}"/></clipPath><g clip-path="url(#{c})">' + el(x + yon * uzak(f) * r, y, r, renk="#1c2430", c="none", k=0) + '</g>'
    return s
R["P02"] = paneller([gkare(.1, 1), gkare(.5, 1), gkare(1 / 3, -1), gkare(0, 1)], 450, 490)

# ---------------- P10 saat kulesi ve kızıl Ay
W, H = 1600, 820
d, u = grad("#0a1024", "#27345c"); q = random.Random(6)
s = d + dik(0, 0, W, H, u, c="none", k=0) + "".join(el(q.randint(10, W - 10), q.randint(10, 480), q.choice([1.5, 2, 2.6]), renk="#fff", c="none", k=0, op=.8) for _ in range(26))
s += el(1080, 300, 246, renk="#c2603a", c="none", k=0, op=.13) + el(1080, 300, 206, renk="#0f1732", c="none", k=0) + g(ay(205, "bakir"), 1080, 300)
s += yol("M0 640Q260 520 560 620T1080 610T1600 560V820H0z", "#18213d", "none", 0) + yol("M0 720Q300 640 700 706T1600 668V820H0z", "#0c1122", "none", 0)
tk = "#070a14"
s += yol("M300 760V330H288V312H300V300H472V312H484V330H472V760z", tk, "none", 0) + yol("M284 300H488L470 276H302zM314 276V196H458V276zM300 196H472L386 60zM383 66V24H389V66z", tk, "none", 0) + yol("M274 760V700H498V760z", tk, "none", 0)
s += "".join(yol(f"M{x} 270V226A15 15 0 0 1 {x+30} 226V270z", "#1c2748", "none", 0) for x in (324, 371, 418)) + yol("M380 226q-10 26-10 32h32q0-6-10-32z", tk, "none", 0)
s += el(386, 396, 60, renk="#e9dcae", c="#2b3458", k=6) + "".join(cizgi(386 + 50 * cos(i * pi / 6), 396 + 50 * sin(i * pi / 6), 386 + (38 if i % 3 == 0 else 43) * cos(i * pi / 6), 396 + (38 if i % 3 == 0 else 43) * sin(i * pi / 6), "#2a2a33", 5) for i in range(12)) + cizgi(386, 396, 364, 376, "#2a2a33", 7) + cizgi(386, 396, 386, 354, "#2a2a33", 5) + el(386, 396, 6, renk="#2a2a33", c="none", k=0)
s += "".join(yol(f"M{x} {y+46}V{y+12}A13 13 0 0 1 {x+26} {y+12}V{y+46}z", "#2b3866", "none", 0) for x, y in ((373, 500), (373, 590))) + "".join(cizgi(300, y, 472, y, "#1a2342", 4) for y in (478, 570, 662)) + yol("M362 760V716A24 24 0 0 1 410 716V760z", "#1c2748", "none", 0)
for x, h in ((60, 150), (150, 110), (560, 120), (640, 90), (1420, 150), (1520, 190)): yb = 760; s += yol(f"M{x-7} {yb}V{yb-h*.5}h14V{yb}z", tk, "none", 0) + yol(f"M{x-h*.24} {yb-h*.25}Q{x-h*.16} {yb-h*.9} {x} {yb-h}Q{x+h*.16} {yb-h*.9} {x+h*.24} {yb-h*.25}Q{x} {yb-h*.12} {x-h*.24} {yb-h*.25}z", tk, "none", 0)
R["P10"] = (W, H, s)

# ---------------- P15 Ay tutulması aşamaları (karışık)
def kare(w, h, ic, x=None, y=None): return dik(0, 0, w, h, SIYAH, c="none", k=0) + g(ic, w / 2 if x is None else x, h / 2 if y is None else y)
G = 270  # Dünya gölgesinin yarıçapı (Ay = 100)
def tutulma(r, sinir, aci=180, renk="#20232e", op=.93):
    """sinir: gölge kenarının Ay merkezine göre yeri (aci doğrultusunda, aci tarafı karanlık)."""
    a = math.radians(aci); D = G - sinir; return ay(r, ic=yumusak(round(D * cos(a), 1), round(-D * sin(a), 1), G, renk, op, 5))
R["P15"] = paneller([kare(450, 450, tutulma(182, 6)), kare(450, 450, ay(182)), kare(450, 450, ay(182, "bakir")), kare(450, 450, tutulma(182, -63))], 450, 450)

# ---------------- P19 uzay istasyonu penceresi
AF = [(-6,35),(3,37),(10,37),(11,34),(15,32),(20,31),(20,32.5),(25,31.8),(32,31),(34,28),(37,21),(39,16),(43,12),(51,12),(49,6),(42,-2),(39,-6),(40,-14),(35,-20),(35,-25),(32,-29),(27,-34),(19,-35),(17,-30),(14,-22),(12,-16),(13,-9),(9,-1),(9,4),(4,6),(-4,5),(-8,4.5),(-13,8),(-17,14),(-17,21),(-13,28),(-10,31)]
AV = [(-9,37),(-6,36.3),(-1,37),(0,39.5),(3,42),(7,43.5),(10,43.8),(12.5,41.8),(16,38),(16,40),(18.5,40),(14,42.5),(12.5,45),(15,44.5),(19,42),(20,39.5),(22.5,36.7),(24,38),(23,40.5),(26.5,40.6),(29,41),(28,44),(31,46.3),(35,45),(38,47),(41,43),(41,41.3),(35,42),(30,41),(26.5,39),(28,36.8),(31,36.5),(36,36.5),(35,33),(34.3,31.2),(35,28),(39,21),(43,14),(45,12.8),(52,16),(59,22),(56,25.5),(51,24.5),(48,30),(56,27),(61,25),(67,24.5),(73,18),(77,8),(80,15),(88,22),(95,17),(103,12),(110,20),(110,35),(115,50),(125,62),(125,72),(100,76),(70,72),(60,69),(45,67),(40,66),(33,67),(41,67.5),(30,70),(20,70),(12,66),(5,61),(7,58),(11,59),(13,56),(16,57),(18,60),(22,64),(25,65),(21,61),(29,60),(23,58),(21,55),(14,54),(10,57),(8,55),(4,52),(-1,49),(-5,48),(-1,45),(-2,43.5),(-9,43)]
ADA = [[(-5,50),(1,51),(0,53),(-2,56),(-4,58.5),(-6,56),(-3,54),(-5,52)], [(-10,52),(-6,52),(-6,55),(-9,54)], [(49,-12),(50,-16),(47,-25),(44,-24),(44,-17)], [(-24,65),(-14,64.5),(-16,66.5),(-22,66.5)], [(-45,60),(-22,70),(-20,80),(-60,82),(-52,66)], [(-35,-6),(-39,-18),(-48,-28),(-60,-35),(-70,-10),(-60,8),(-50,0),(-44,-3)], [(12.5,38),(15.5,38),(15,36.8)], [(8.3,41),(9.6,40.5),(9.5,39.2),(8.5,39)], [(24,35.4),(26,35.2),(25,34.9)], [(32.5,35.2),(34.2,35.5),(33.5,34.7)]]
def iz(lon, lat, r, l0=22, f0=20):
    a, f, f1 = math.radians(lon - l0), math.radians(lat), math.radians(f0); x, y = cos(f) * sin(a), cos(f1) * sin(f) - sin(f1) * cos(f) * cos(a)
    if sin(f1) * sin(f) + cos(f1) * cos(f) * cos(a) < 0: n = math.hypot(x, y); x, y = x / n * 1.02, y / n * 1.02
    return r * x, -r * y
def kara(p, r, **k):  # köşeleri yumuşatılmış kıyı
    q = [iz(a, b, r, **k) for a, b in p]; n = len(q); m = [((q[i][0] + q[(i + 1) % n][0]) / 2, (q[i][1] + q[(i + 1) % n][1]) / 2) for i in range(n)]
    return f"M{m[-1][0]:.1f} {m[-1][1]:.1f}" + "".join(f"Q{q[i][0]:.1f} {q[i][1]:.1f} {m[i][0]:.1f} {m[i][1]:.1f}" for i in range(n)) + "z"
def dunya(r, bulut=True, **kw):
    c = _id(); d, u = grad("#6cc0ec", "#1f66ab", "r", "#3a92d2"); s = d + f'<clipPath id="{c}"><circle r="{r}"/></clipPath>' + el(0, 0, r, renk=u, c="none", k=0) + f'<g clip-path="url(#{c})">'
    s += "".join(yol(kara(p, r, **kw), "#74ae5c", "#3f7a41", 2) for p in [AF, AV] + ADA)
    s += yol(kara([(-15,28),(-8,33),(8,34),(20,29),(31,29),(36,19),(30,13),(10,14),(-8,14),(-15,18)], r, **kw), "#e3c68a", "none", 0, .95) + yol(kara([(36,30),(46,30),(54,22),(50,17),(44,14),(40,20)], r, **kw), "#e3c68a", "none", 0, .95) + yol(kara([(16,-18),(24,-20),(24,-28),(18,-28)], r, **kw), "#d9c288", "none", 0, .8) + yol(kara([(10,4),(18,5),(28,3),(27,-6),(14,-5)], r, **kw), "#4f9348", "none", 0, .7) + yol(kara([(50,45),(54,45),(53,40),(54,37),(50,37.5),(49,41)], r, **kw), "#3a92d2", "#3f7a41", 1.5)
    if bulut:
        for P0 in ([(-40,42),(-25,50),(-10,47)], [(-45,5),(-25,10),(-8,1)], [(-35,-22),(-15,-30),(5,-27)], [(48,-30),(65,-24),(80,-28)], [(55,4),(68,8),(80,3)], [(5,60),(18,66),(36,58)], [(-10,-45),(20,-50),(50,-46)], [(15,-2),(25,2),(34,-3)], [(70,42),(80,48),(95,45)]):
            a, b, e = (iz(x, y, r, **kw) for x, y in P0); L = math.hypot(e[0] - a[0], e[1] - a[1]); aci = math.degrees(math.atan2(e[1] - a[1], e[0] - a[0])); u = L / 100; yk = 1 if (b[1] - (a[1] + e[1]) / 2) < 0 else -1
            s += f'<g transform="translate({(a[0]+e[0])/2:.0f},{(a[1]+e[1])/2:.0f}) rotate({aci:.0f}) scale({u:.2f},{u*yk:.2f})">' + yol("M-62 10C-44-14-14-22 10-16C34-12 54-2 64 12C44 4 26 2 10 6C-6 0-34 0-62 10zM-30 18C-14 8 8 10 26 16C40 18 46 22 52 28C34 26 18 28 2 24C-8 20-20 18-30 18zM-8-26C10-34 32-28 44-18C28-22 8-22-8-26z", "#ffffff", "none", 0, .92) + '</g>'
    i = _id(); return s + f'<radialGradient id="{i}" cx=".42" cy=".4" r=".62"><stop offset=".6" stop-color="#0b2a55" stop-opacity="0"/><stop offset="1" stop-color="#0b2a55" stop-opacity=".38"/></radialGradient>' + el(0, 0, r, renk=f"url(#{i})", c="none", k=0) + '</g>'
W, H = 1600, 900; r = 372
s = dik(0, 0, W, H, "#c8d0d6", c="none", k=0) + "".join(cizgi(x, 0, x, H, "#a9b4bc", 4) for x in (70, 1530)) + "".join(cizgi(0, y, W, y, "#a9b4bc", 4) for y in (450,))
s += dik(110, 14, 1380, 872, "#aab4bc", 150, k=5) + dik(150, 42, 1300, 816, "#5b6670", 128, k=5); c = _id()
s += f'<clipPath id="{c}"><rect x="168" y="58" width="1264" height="784" rx="116"/></clipPath><g clip-path="url(#{c})">' + dik(0, 0, W, H, "#070a14", c="none", k=0) + yildizlar(W, H, 70, 4) + el(800, 450, r + 12, renk="#8fd0ff", c="none", k=0, op=.28) + g(dunya(r), 800, 450)
lx, ly = iz(33, 36.5, r); i = _id(); s += f'<radialGradient id="{i}"><stop offset=".45" stop-color="#0c0f16" stop-opacity=".95"/><stop offset="1" stop-color="#0c0f16" stop-opacity="0"/></radialGradient>' + el(800 + lx, 450 + ly, 26, 25, f"url(#{i})", "none", 0)
s += cokgen([(168, 58), (420, 58), (168, 420)], "#fff", "none", 0, .06) + '</g>' + dik(168, 58, 1264, 784, "none", 116, k=5)
s += "".join(el(x, y, 13, renk="#dfe5e9") + cizgi(x - 6, y - 6, x + 6, y + 6, K, 3) for x, y in ((400, 28), (800, 28), (1200, 28), (400, 872), (800, 872), (1200, 872), (130, 300), (130, 600), (1470, 300), (1470, 600)))
R["P19"] = (W, H, s)

# ---------------- P36 hilal evresi ile parçalı tutulma
def kare2(w, h, ic): return dik(0, 0, w, h, SIYAH, c="none", k=0) + g(ic, w / 2, h / 2)
R["P36"] = paneller([kare2(790, 520, hilal(222, .3, 1)), kare2(790, 520, tutulma(222, 8, 140, "#3a2f2a", .8))], 790, 520, 20)

# ---------------- P54 bahçe masasında araçlar
W, H = 1720, 720; ty = 540
s = gok(W, H, 330, yer="#9ccc7c") + bulut(1330, 95, 1.0) + bulut(330, 70, .8) + yol("M0 330Q300 268 700 316T1720 292V336H0z", "#7fb36a", "none", 0)
s += dik(0, 300, W, 8, "#f7f1e4", k=2.5) + dik(0, 350, W, 8, "#f7f1e4", k=2.5) + "".join(yol(f"M{x} 385V288L{x+13} 272L{x+26} 288V385z", "#fffaf0", k=2.5) for x in range(12, W, 62)) + agac(862, 440, 420)
s += dik(0, ty, W, H - ty, "#c99a6b", c="none", k=0) + "".join(dik(0, y, W, h, c, k=2.5) for y, h, c in ((ty, 58, "#cf9f6b"), (ty + 58, 60, "#c4925e"), (ty + 118, 70, "#cf9f6b"))) + "".join(yol(f"M{x} {y}q80-8 170 2t150-2", c="#a87846", k=2.5) for x, y in ((60, 575), (520, 625), (900, 570), (1300, 640), (200, 690), (1050, 695), (640, 560)))
# 1: havalandırmalı kutuda termometre
x, y = 215, 596; s += golge(x, y + 4, 145) + dik(x - 118, y - 26, 236, 24, "#e4e8ea", 3) + dik(x - 118, y - 330, 236, 306, "#ffffff", 4, k=4) + cokgen([(x - 142, y - 326), (x - 118, y - 372), (x + 118, y - 372), (x + 142, y - 326)], "#e9edf0", k=4)
s += dik(x - 60, y - 306, 120, 262, "#c9d3da", 3) + "".join(cokgen([(xx, yy), (xx + 40, yy), (xx + 40, yy + 12), (xx, yy + 17)], "#dfe5e9", K, 2) for xx in (x - 110, x + 70) for yy in range(y - 304, y - 50, 29)) + termometre(x, y - 52, 246, .55)
# 2: ışık ölçer
x, y = 645, 600; s += golge(x, y + 3, 120) + dik(x - 78, y - 250, 156, 250, "#3f4d5a", 18, k=4) + dik(x - 58, y - 232, 116, 82, "#c5d8c4", 6) + cizgi(x - 46, y - 222, x - 10, y - 222, "#fff", 5, op=.6) + "".join(el(x + dx, y - 116, 15, renk=c) for dx, c in ((-42, "#e8574a"), (0, "#e9edf0"), (42, "#e9edf0"))) + dik(x - 54, y - 82, 108, 50, "#52626f", 8, k=2.5) + "".join(cizgi(x - 40, y - 70 + j * 13, x + 40, y - 70 + j * 13, "#6b7a87", 4) for j in range(3))
s += dik(x - 30, y - 276, 60, 28, "#2b3640", 6) + el(x, y - 282, 52, 12, "#2b3640") + yol(f"M{x-42} {y-284}A42 40 0 0 1 {x+42} {y-284}z", "#fdfdfb", k=3.5) + yol(f"M{x-28} {y-296}A30 28 0 0 1 {x-8} {y-315}", c="#dfe5e9", k=5)
# 3: kronometre
x, y = 1075, 500; s += golge(x, 604, 100) + dik(x - 15, y - 160, 30, 48, "#aab4bc", 4) + dik(x - 27, y - 184, 54, 30, "#8b98a4", 7) + g(dik(-11, -148, 22, 42, "#aab4bc", 3) + dik(-19, -160, 38, 20, "#8b98a4", 5), x, y, 1, 38) + el(x, y - 12, 116, renk="#d9dfe3", k=4) + el(x, y - 12, 94, renk="#ffffff", k=3)
s += "".join(cizgi(round(x + 86 * cos(i * pi / 30), 1), round(y - 12 + 86 * sin(i * pi / 30), 1), round(x + (68 if i % 5 == 0 else 78) * cos(i * pi / 30), 1), round(y - 12 + (68 if i % 5 == 0 else 78) * sin(i * pi / 30), 1), K, 4 if i % 5 == 0 else 2) for i in range(60)) + cizgi(x, y + 8, x, y - 78, "#d5342c", 5) + el(x, y - 12, 9, renk="#d5342c")
# 4: defter ve kalem
x, y = 1505, 610; s += cokgen([(x - 178, y + 22), (x - 140, y - 100), (x + 140, y - 100), (x + 178, y + 22)], "#000", "none", 0, .15) + cokgen([(x - 180, y + 12), (x - 142, y - 112), (x + 142, y - 112), (x + 180, y + 12)], "#3f7fd6", k=4) + cokgen([(x - 168, y + 2), (x - 134, y - 106), (x - 2, y - 106), (x - 2, y + 2)], "#ffffff", k=2.5) + cokgen([(x + 168, y + 2), (x + 134, y - 106), (x + 2, y - 106), (x + 2, y + 2)], "#ffffff", k=2.5)
def nk(u, v, z): t = v; sol, sag = (x - 168 + 34 * t, x - 2) if z < 0 else (x + 2, x + 168 - 34 * t); return sol + (sag - sol) * u, y + 2 - 108 * t
for z in (-1, 1):
    for v in (.1, .24, .38, .52, .66, .8, .92): a, b = nk(.08, v, z), nk(.92, v, z); s += cizgi(round(a[0]), round(a[1]), round(b[0]), round(b[1]), "#5b7fa8", 2.5)
    for uu in (.08, .36, .64, .92): a, b = nk(uu, .1, z), nk(uu, .92, z); s += cizgi(round(a[0]), round(a[1]), round(b[0]), round(b[1]), "#5b7fa8", 2.5)
s += cizgi(x, y + 4, x, y - 108, K, 5) + g(dik(-120, -8, 200, 16, "#f3c33a", 2, k=2.5) + cizgi(-118, 0, 78, 0, "#c9981e", 2) + cokgen([(80, -8), (110, 0), (80, 8)], "#f1d9b0", k=2.5) + cokgen([(100, -3), (110, 0), (100, 3)], K, k=1) + dik(-134, -8, 16, 16, "#e58a9a", 3, k=2.5), x - 10, y + 52, 1, -6)
R["P54"] = (W, H, s)

# ---------------- P56 uzaydan Dünya, iğneler ve kızıl Ay
W, H = 1740, 760; ex, ey, er = 690, 380, 300
s = dik(0, 0, W, H, "#0a0f20", c="none", k=0) + yildizlar(W, H, 80, 12)
c = _id(); s += el(ex, ey, er + 9, renk="#8fd0ff", c="none", k=0, op=.22) + g(dunya(er, l0=28, f0=12), ex, ey) + f'<path d="M{ex} {ey-er}A{er} {er} 0 0 1 {ex} {ey+er}z" fill="#050a1c" opacity=".84"/>' + el(ex, ey, er, renk="none", c="#0b1226", k=3)
s += "".join(ok(60, y, 330, y, "#ffd23a", 15, uc=46) for y in (190, 380, 570))
s += el(1530, ey, 88, renk="#c2603a", c="none", k=0, op=.12) + g(ay(75, "bakir"), 1530, ey)
def igne(tur, x, y, renk): return cizgi(x, y, x + 16, y - 48, "#fff", 9) + cizgi(x, y, x + 16, y - 48, "#7b8791", 5) + el(x, y, 5, renk="#fff", c=K, k=2) + isaret(tur, x + 18, y - 60, b=26, renk=renk)
s += igne("yildiz", ex - 150, ey + 30, "#e02b20") + igne("ucgen", ex - 95, ey + 245, "#2465e0") + igne("daire", ex + 140, ey + 30, "#f5c518") + igne("kare", ex + 95, ey - 185, "#2fa84f")
R["P56"] = (W, H, s)

# ---------------- P63 albüm: evreler ve tutulmalar (2x2)
def kose(tur, w, h, ic): return kare2(w, h, ic) + isaret(tur, 62, 62, b=30, renk="#f3c33a")
R["P63"] = paneller([kose("yildiz", 780, 420, hilal(178, 1, 1)), kose("ucgen", 780, 420, ay(178, "bakir")), kose("daire", 780, 420, hilal(178, .3, -1)), kose("kare", 780, 420, tutulma(178, -42, 270, "#3a2f2a", .8))], 780, 420, 18, satir=2)

bas(__file__, R)
