import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/7_sinif/FB.7.2.1_Fiziksel_Is/svg")
from ortak_fb72 import *; from svciz import _id
R = {}
# ---- P70 tahterevalli (spor salonu)
W, H = 1700, 900; y = 800
s = duvar(W, H, "#f3ead7") + dik(0, 560, W, 90, "#cfe0d2", c="none", k=0) + cizgi(0, 560, W, 560, "#a9bfae", 4) + "".join(dik(980 + i * 170, 60, 130, 220, "#cfe6f3", 4, "#8a6b4d", 6) + cizgi(1045 + i * 170, 60, 1045 + i * 170, 280, "#8a6b4d", 4) for i in range(4))
s += dik(0, 650, W, 250, "#dba86c", c="none", k=0) + cizgi(0, 650, W, 650, K, 3) + "".join(cizgi(x, 650, x + (x - 850) * .5, H, "#b98650", 3) for x in range(-200, W + 300, 130)) + "".join(cizgi(0, q, W, q, "#c4935c", 2) for q in (700, 780, 860))
px, py = 900, 640; Lk = 520; an = math.degrees(math.asin((y - 24 - py) / Lk))  # tahterevalli: sağ uç yerde
s += golge(px, y + 4, 150) + golge(px + 480, y + 4, 110) + cokgen([(px - 90, y), (px, py + 8), (px + 90, y)], "#4f86b8", k=5) + cizgi(px - 30, y - 60, px + 32, y - 60, "#fff", 5, op=.45)
s += g(dik(-Lk, -30, 2 * Lk, 30, "#d9483b", 6, k=5) + cizgi(-Lk + 14, -22, Lk - 14, -22, "#fff", 5, op=.5) + el(0, -15, 13, renk="#8b98a4"), px, py + 14, 1, an)
f = lambda d: (px + d * math.cos(math.radians(an)), py + 14 + d * math.sin(math.radians(an)))
bx, by = f(462); n = (30 + 34); s += plastik_kure(bx + n * math.sin(math.radians(an)), by - n * math.cos(math.radians(an)), 34, "#ffd95e", "#d9a01a")
ax, ay = f(-430); r = 92; ty = 210  # ağır top, taşıyıcı ayağın kıskacında
s += dik(60, y - 24, 250, 24, "#4a5560", 6, k=4) + golge(185, y + 4, 140) + dik(120, 66, 26, y - 88, "#8b98a4", 4, k=4) + dik(108, 84, 330, 22, "#6b7782", 5, k=4) + dik(98, 74, 58, 46, "#4a5560", 6) + yol(f"M146 270L300 106", c=K, k=14) + yol(f"M146 270L300 106", c="#8b98a4", k=8)
s += kure(ax, ty, r, "#6b7782", "#26323d") + dik(ax - 20, 100, 40, 24, "#4a5560", 5)
for t in (-1, 1): s += yol(f"M{ax} 116C{ax+t*80} 104 {ax+t*122} 150 {ax+t*r*.98:.0f} {ty+34}", c=K, k=20) + yol(f"M{ax} 116C{ax+t*80} 104 {ax+t*122} 150 {ax+t*r*.98:.0f} {ty+34}", c="#e0a51f", k=12)
R["P70"] = (W, H, s)
# ---- hız treni
def egri(keys, x):
    for (a, b), (c, d) in zip(keys, keys[1:]):
        if a <= x <= c: t = (x - a) / (c - a); return b + (d - b) * (1 - math.cos(math.pi * t)) / 2
    return keys[-1][1]
def vagon(x, y, b=1, renk="#2f78b7"):
    """Boş vagon, sağa bakar; ray üstü (x,y)."""
    v = lambda dx: g(yol("M-52-14V-58Q-52-66-44-66H-34V-40H-6V-62H4V-40H32V-52Q50-48 52-28V-14z", renk, k=4) + dik(-46, -28, 92, 7, "#ffd95e", 2, k=0) + el(-30, -9, 10, renk="#36424e") + el(30, -9, 10, renk="#36424e") + yol("M-28-42V-60M10-42V-60", c="#36424e", k=6), dx, 0)
    return g(v(0), x, y, b)
def tren(W, H, keys, zemin_y, ray, direk_c, fon, fren=None):
    s = fon; P = [(x, egri(keys, x)) for x in range(-20, W + 21, 10)]
    for x in range(40, W, 92):
        yy = egri(keys, x); z = zemin_y(x)
        if z - yy > 44: s += cizgi(x, yy, x, z + 8, direk_c, 9)
        x2 = x + 92; y2, z2 = egri(keys, x2), zemin_y(x2); m = max(yy, y2); z = min(z, z2)
        if z - m > 70 and x2 < W:
            n_ = max(1, int((z - m) / 120))
            for q in range(n_): a, b = m + 18 + (z - m - 18) * q / n_, m + 18 + (z - m - 18) * (q + 1) / n_; s += cizgi(x, a, x2, b, direk_c, 3.5) + cizgi(x2, a, x, b, direk_c, 3.5) + cizgi(x, a, x2, a, direk_c, 5)
    d = "M" + "L".join(f"{a} {b:.1f}" for a, b in P); d2 = "M" + "L".join(f"{a} {b+20:.1f}" for a, b in P)
    s += yol(d2, c=K, k=13) + yol(d2, c="#f1ede2", k=8) + "".join(cizgi(x, egri(keys, x), x, egri(keys, x) + 20, K, 5) for x in range(0, W, 30)) + yol(d, c=K, k=15) + yol(d, c=ray, k=9)
    if fren: s += dik(fren[0], egri(keys, fren[0]) - 7, fren[1] - fren[0], 34, "#3a4148", 4) + "".join(cizgi(x, egri(keys, x) - 2, x + 10, egri(keys, x) + 22, "#8b98a4", 4) for x in range(fren[0] + 14, fren[1] - 12, 24))
    return s
W, H = 1800, 880; keys = [(-60, 420), (290, 150), (790, 700), (1190, 380), (1530, 660), (1840, 660)]; zy = lambda x: 780
fon = gok(W, H, 780, "#94d0f1", "#eef8fc", "#86bf68") + bulut(700, 130, 1) + bulut(1520, 170, .8)
fon += g("".join(cizgi(0, 0, 150 * math.cos(a), 150 * math.sin(a), "#c98fb0", 5) + el(150 * math.cos(a), 150 * math.sin(a), 15, renk=["#f7c1a0", "#f3dd8f", "#b9dcc0"][i % 3], c="#a98a99", k=3) for i, a in enumerate(math.pi * j / 6 for j in range(12))) + el(0, 0, 150, renk="none", c="#c98fb0", k=6) + el(0, 0, 16, renk="#c98fb0") , 1540, 480, .9, op=.75) + yol("M1540 480L1480 780M1540 480L1600 780", c="#c98fb0", k=8, op=.75) + "".join(agac(x, 782, h) for x, h in ((600, 120), (1700, 150), (1300, 110)))
s = tren(W, H, keys, zy, "#d9483b", "#8b98a4", fon) + vagon(258, 146, 1.15)
s += isaret("yildiz", 450, 70, 334, egri(keys, 334), 27) + isaret("ucgen", 690, 330, 540, egri(keys, 540), 26) + isaret("daire", 900, 560, 790, 700, 25) + isaret("kare", 1190, 240, 1190, 380, 26)
R["P05"] = (W, H, s)
W, H = 1800, 900; keys = [(-80, 330), (270, 130), (680, 790), (1060, 400), (1360, 620), (1540, 690), (1840, 690)]
keys = [(-80, 330), (270, 130), (680, 780), (1050, 390), (1330, 650), (1500, 560), (1505, 560)]
# kare sığ vadi; ray küçük bir çıkışla platforma iner
keys = [(-80, 330), (270, 130), (680, 790), (1030, 400), (1320, 660), (1470, 620), (1840, 620)]
def zy(x): return 690 + (150 * (1 + math.cos((x - 680) * math.pi / 330)) / 2 if abs(x - 680) < 330 else 0)
zem_ = "M-10 910V690" + "".join(f"L{x} {zy(x):.0f}" for x in range(0, W + 20, 20)) + f"V910z"
fon = duvar(W, H, "#fbe3c8") + dik(0, 0, W, 330, "#f9d3ae", c="none", k=0, op=.6) + el(1560, 210, 80, renk="#fff1c9", c="#f0c98a", k=4) + yol("M0 690L0 520Q200 430 420 540T900 520T1400 500T1800 540V700z", "#d9b7b0", "none", 0) + bulut(900, 130, .9, "#fff6ea", "#e0bd9c") + bulut(1230, 230, .6, "#fff6ea", "#e0bd9c") + yol(zem_, "#a5bd74", "#5c7a3c", 4)
fon += "".join(agac(x, zy(x) + 2, h, "#6f9a5a") for x, h in ((60, 0.1),)) + dik(1470, 636, 340, 58, "#c9b8a0", 0, k=4) + "".join(cizgi(1470 + i * 56, 636, 1470 + i * 56, 694, "#9a876c", 3) for i in range(1, 6))
s = tren(W, H, keys, zy, "#3f7fbf", "#a8865c", fon, (1540, 1730)) + vagon(240, 127, 1.15, "#d9483b")
def baklava(x, y, hx, hy, b=27): return isaret("daire", x, y, hx, hy, 4) + cokgen([(x, y - b * 1.25), (x + b, y), (x, y + b * 1.25), (x - b, y)], "#3b4654", "#fff", 4)
s += isaret("yildiz", 430, 58, 312, egri(keys, 312), 27) + isaret("ucgen", 680, 590, 680, 790, 26) + isaret("daire", 1030, 260, 1030, 400, 25) + isaret("kare", 1320, 500, 1320, 660, 25) + baklava(1635, 470, 1635, 612)
R["P44"] = (W, H, s)
# ---- P11 sarkaç
def sarkac(a):
    w, h, px, py, L, r = 560, 600, 200, 78, 400, 44; q = math.radians(a); pt = lambda t: (px + L * math.sin(math.radians(t)), py + L * math.cos(math.radians(t)))
    s = duvar(w, h, "#eaf1ec") + dik(0, 570, w, 30, "#c99a6b", c="none", k=0) + cizgi(0, 570, w, 570, K, 3) + dik(0, 40, w, 26, "#8a5a36", 0, k=4) + cizgi(0, 48, w, 48, "#fff", 4, op=.35)
    s += cizgi(px, py, px, 556, "#5b6975", 4, "14 10") + yol(f"M{pt(-27)[0]:.0f} {pt(-27)[1]:.0f}A{L} {L} 0 0 0 {pt(52)[0]:.0f} {pt(52)[1]:.0f}", c="#8296a5", k=5, ek='stroke-dasharray="1 13"')
    x, y = pt(a); return s + cizgi(px, py, x, y, "#6b4a32", 5) + yol(f"M{px} 64v6a9 9 0 1 1-9 9", c="#4a5560", k=6) + el(px, py + 2, 5, renk=K) + g(dik(-9, -r - 12, 18, 16, "#8b98a4", 3), x, y, 1, -a) + kure(x, y, r, "#8b98a4", "#36424e")
R["P11"] = paneller([sarkac(50), sarkac(32), sarkac(13)], 560, 600)
# ---- P21 yaylı kutu
def palyaco(b=1, ezik=1):
    """(0,0) boyun altı; yukarı doğru."""
    s = "".join(el(t * 62, -92 + q * 24, 27 - abs(q) * 3, renk="#f08a24", k=3.5) for t in (-1, 1) for q in (-1, 0, 1)) + el(0, -84, 62, 66, "#ffe6cf", k=4)
    s += yol("M-46-128Q0-106 46-128L10-214Q0-222-10-214z", "#4f86b8", k=4) + el(0, -222, 15, renk="#ffd95e") + "".join(el(x, y, 7, renk="#ffd95e", k=2) for x, y in ((-14, -140), (14, -158), (-3, -184)))
    s += "".join(yol(f"M{t*24-13} -96Q{t*24} -118 {t*24+13} -96Q{t*24} -86 {t*24-13} -96z", "#fff", k=2.5) + el(t * 24, -98, 5, renk=K, k=0) for t in (-1, 1)) + yol("M-34-62Q0-20 34-62Q0-46-34-62z", "#d9483b", k=3) + el(0, -76, 14, renk="#e53935") + el(-4, -81, 4, renk="#fff", k=0)
    return g(s + yol("M-74 4Q-66-26-50-14Q-40-34-25-18Q-12-36 0-18Q12-36 25-18Q40-34 50-14Q66-26 74 4Q56 20 44 8Q30 24 16 10Q0 26-16 10Q-30 24-44 8Q-56 20-74 4z", "#8fd0c0", k=4), 0, 0, b)
def kutu(acik):
    w, h, y, cx, B, Hk = 800, 760, 680, 400, 340, 300; t = y - Hk; s = masa(w, h, y, "#e3e7ea", "#fdf3dd") + "".join(el(60 + i * 97, 70 + (i * 131) % 420, 9, renk=["#f3c9c0", "#c5dfe8", "#dfe3a8"][i % 3], k=0) for i in range(8))
    s += golge(cx, y + 3, B * .56)
    if acik: s += yol(f"M{cx+B/2} {t}L{cx+B/2+112} {t-150}l16 12L{cx+B/2+14} {t+10}z", "#c23c31", k=4) + el(cx + B / 2 + 4, t + 6, 9, renk="#8b98a4")
    s += dik(cx - B / 2, t, B, Hk, "#d9483b", 8, k=5) + "".join(cokgen([(cx + a, y - 14), (cx + a + 13, y - 26), (cx + a + 26, y - 14), (cx + a + 13, y - 3)], "#ffd95e", k=2) for a in range(-160, 140, 42))
    s += dik(cx - 125, t + 14, 250, Hk - 50, "#f7efe0", 6, k=4)
    p = y - 38  # pencere tabanı
    if acik: s += dik(cx - 122, t - 6, 244, 24, "#5a2b26", 3, k=3) + yay(cx, t - 106, p, 116, 9, 12) + g(palyaco(1.0), cx, t - 116)
    else: s += "".join(yol(f"M{cx-52} {p-12-i*9.5:.1f}L{cx+52} {p-7-i*9.5:.1f}", c=K, k=10) + yol(f"M{cx-52} {p-12-i*9.5:.1f}L{cx+52} {p-7-i*9.5:.1f}", c="#8b98a4", k=5.5) for i in range(9)) + g(palyaco(.66), cx, p - 106, 1) + dik(cx - B / 2 - 8, t - 22, B + 16, 26, "#c23c31", 6, k=4) + cizgi(cx - B / 2 + 8, t - 13, cx + B / 2 - 8, t - 13, "#fff", 4, op=.4) + el(cx + B / 2 - 4, t + 4, 9, renk="#8b98a4") + dik(cx - B / 2 - 16, t - 8, 14, 30, "#8b98a4", 4)
    if acik: s += "".join(cizgi(cx + a, t - b, cx + a, t - b - L, "#6d8ea3", 7) for a, b, L in ((-128, 90, 90), (-160, 60, 70), (128, 130, 80), (-108, 230, 60), (112, 250, 60)))
    return s
R["P21"] = paneller([kutu(0), kutu(1)], 800, 760)
# ---- P23 malzemeler (üstten)
W, H = 1700, 900
ayak = dik(-90, 240, 180, 60, "#4a5560", 8, k=4) + dik(-8, -300, 16, 545, "#aab4bc", 4) + dik(-20, -240, 40, 40, "#4a5560", 5) + dik(16, -230, 210, 18, "#8b98a4", 5) + dik(196, -240, 30, 38, "#6b7782", 6)
su_kabi = yol("M58-30C120-40 120 44 58 32", c=K, k=20) + yol("M58-30C120-40 120 44 58 32", c="#f4f7f9", k=12) + el(0, 0, 74, renk="#f4f7f9", k=4) + el(0, 0, 60, renk="#8fcdf0", c="#5d93b5", k=3) + yol("M-36-20A42 42 0 0 1 6-42M-20 18Q0 8 24 18", c="#fff", k=5, op=.9)
R["P23"] = yerlesik([koy(ayak, 200, 410, 0, 1.15), koy(ip_yumagi(82, "#e76f51"), 640, 200), *[koy(celik_kure(0, 0, 56), x, y) for x, y in ((600, 480), (760, 430), (740, 600))], koy(olcek(0, 0, 800, 54, 60, "#fbf3dc", "#7fb48c"), 1030, 850), koy(aciolcer(190), 1410, 260, 6), koy(krono(92, "#7d5ba6"), 1290, 660, -8), koy(su_kabi, 1530, 640, 20, 1.15), koy(cizgi(0, 0, 1, 0, "#d9b184", 1), 5, 5)], W, H, ust(W, H, "ahsap"))
# ---- P24 rampalar
def rampa(n):
    w, h, y, b = 600, 590, 470, 66; s = masa(w, h, y, "#8fa9a0", "#f6f1e6") + dik(0, 0, w, 54, "#e6dcc6", c="none", k=0) + dik(0, 540, w, 50, "#000", c="none", k=0, op=.12)
    s += kitaplar(79, y, n, 124, b, ("#cf5b4a", "#3f7fbf", "#d9a03a")); L = 400; x2 = 440; q = math.atan2(n * b, x2 - 141); an = math.degrees(q)  # tahta, üstteki kitabın köşesine dayanır
    x1, y1 = x2 - L * math.cos(q), y - L * math.sin(q)
    s += golge(x2 - 40, y + 2, 80) + g(dik(0, -16, L, 16, "#e6c08c", 3, k=4) + cizgi(8, -10, L - 8, -10, "#b98a58", 2) + g(lab_araba(150, "#4f9a6b"), 86, -17), x1, y1, 1, an)
    return s + golge(530, y + 2, 34) + yol(f"M520 {y}V{y-250}Q531 {y-262} 542 {y-250}V{y}z", "#fff", k=4) + "".join(dik(521.5, y - 246 + i * 41, 19, 20, "#d9483b", c="none", k=0) for i in range(6)) + dik(505, y - 12, 52, 12, "#4a5560", 3)
R["P24"] = paneller([rampa(1), rampa(2), rampa(3)], 600, 590)
# ---- P34 U ray
W, H = 1700, 860; y = 770; s = masa(W, H, y, "#c99a6b", "#e7eef3") + "".join(cizgi(x, 0, x, y, "#dbe5eb", 3) for x in range(85, W, 170))
s += olcek(1062, y, 700, 58, 50)
U = "M330 130C340 480 470 690 700 690S1060 480 1070 130"
for x in (318, 1156): s += golge(x, y + 2, 90) + dik(x - 80, y - 20, 160, 20, "#4a5560", 5) + dik(x - 8, 44 if x < 700 else 100, 16, y - (62 if x < 700 else 118), "#aab4bc", 3)
s += dik(1070, 250, 80, 12, "#6b7782", 3) + dik(1140, 238, 32, 36, "#4a5560", 5) + dik(304, 238, 40, 36, "#4a5560", 5) + dik(676, 694, 48, 76, "#6b7782", 4) + yol(U, c=K, k=24) + yol(U, c="#7fa3bd", k=16) + yol(U, c="#e4eff6", k=5)
bx, by, r = 384, 178, 40; s += kure(bx, by, r, "#e08a4a", "#9c4a1c")
s += dik(300, 60, 104, 16, "#6b7782", 4) + dik(302, 50, 32, 36, "#4a5560", 5) + dik(374, 72, 20, 44, "#6b7782", 3)
for t in (-1, 1): d = f"M384 112C{384+t*40} 108 {384+t*58} 130 {384+t*(36 if t<0 else 42)} {by+(4 if t<0 else 20)}"; s += yol(d, c=K, k=13) + yol(d, c="#e0a51f", k=7)
s += kamera_yan(1500, y, 1.35, -1, 210)
R["P34"] = (W, H, s)
# ---- P42 malzemeler (hafif yukarıdan, ayaktakiler dik)
W, H = 1700, 900; s = egik(W, H, 330, "#e6eaed", "#cfdde2")
s += statif(270, 560, 500, 170, 400) + olcek(700, 560, 520, 44, 50, "#fbf3dc", "#d9483b") + telefon_ayakli(1130, 570, 1.45, 1, "#7d5ba6")
s += koy(ip_yumagi(74, "#8fd0c0"), 180, 725) + koy(g(yol("M0-62v-10a14 14 0 1 1 14 14", c="#4a5560", k=7) + dik(-10, -66, 20, 14, "#8b98a4", 3)) + celik_kure(0, 0, 60), 630, 740) + koy(makas(1.05, "#f0932b"), 950, 730, 62) + koy(bant(74, "#3f7fbf"), 1440, 720, 6)
R["P42"] = (W, H, s)
# ---- P47 malzemeler
W, H = 1700, 920
kizil = yol("M-120-52H70Q96-52 96-30V8Q96 22 76 22H10L-4 60Q-10 74 6 78L-4 150Q-6 164-20 162L-84 150Q-98 146-94 132L-66 22H-104Q-128 22-128 0V-34Q-128-52-120-52z", "#f0b429", k=4) + yol("M96-34H116V8H96z", "#36424e") + yol("M-70 24L-94 134Q-96 146-84 150L-52 156L-18 24z", "#36424e", k=3) + yol("M4 30Q22 36 14 58L0 60", c="#d9483b", k=9) + dik(-112, -40, 74, 46, "#cfe0c2", 5) + "".join(dik(-102 + i * 20, -20, 13, 6, "#33413a", 1, "none", 0) for i in range(3)) + cizgi(-20, -40, 80, -40, "#fff", 5, op=.6)
R["P47"] = yerlesik([koy(tahta(1060, 180, "#e2b680"), 580, 130), koy(cam(480, 180), 290, 370), koy(hali(480, 180, "#4f7f6b"), 290 + 540, 370), koy(zimpara(480, 180, 520), 290, 600), koy(g(kitaplar(0, 0, 4, 280, 54).split("/>", 1)[1]), 830, 728), koy(lab_araba(250, "#d9483b"), 1330, 190), koy(krono(90, "#4f9a6b", True), 1560, 420, 6), koy(cetvel_c(1300, 62, 100), 690, 830), koy(kizil, 1290, 440, 0, 1.15)], W, H, ust(W, H, "mavi"))
# ---- P53 düşey boru
W, H = 1700, 900; y = 810; s = masa(W, H, y, "#55616c", "#f1ece2") + dik(980, 0, 720, 420, "#e6dfd0", c="none", k=0, op=.0)
s += "".join(dik(70 + i * 118, 120, 100, 200, c_, 4) + dik(82 + i * 118, 150, 76, 30, "#fbf6e8", 3, k=2) for i, c_ in enumerate(())) 
px = 760; t = 660; ust_ = 80; s += olcek(px + 150, y, y - ust_ + 20, 62, 50, "#fbf3dc", "#7fb48c")
s += golge(470, y + 2, 170) + dik(330, y - 26, 300, 26, "#36424e", 6, k=4) + dik(456, 50, 24, y - 74, "#aab4bc", 4, k=4)
for yy in (190, 560): s += dik(468, yy - 9, px - 60 - 468, 18, "#8b98a4", 3) + dik(446, yy - 24, 44, 48, "#4a5560", 6)
L = 170; s += dik(px - 6, t - L, 12, L + 90, "#c9d2d9", 3) + yay(px, t - L, t, 84, 8, 9) + dik(px - 48, t - L - 14, 96, 14, "#4a5560", 4) + plastik_kure(px, t - L - 14 - 44, 44, "#ff9a7a", "#c94a2c")
s += cam_boru(px, t, t - ust_, 112) + dik(px - 68, t - 2, 136, 22, "#d9483b", 5, k=4) + dik(px - 6, t + 20, 12, 62, "#c9d2d9", 2) + dik(px - 48, t + 80, 96, 22, "#f1c40f", 10, k=4)
for yy in (190, 560): s += dik(px - 66, yy - 17, 132, 34, "none", 6, k=5) + dik(px - 78, yy - 20, 22, 40, "#6b7782", 5)
# yandan telefon + sehpa, ekran sağda, kamera boruya bakar
s += g(golge(0, 2, 110) + cizgi(0, -260, -90, 0, "#4a5560", 13) + cizgi(0, -260, 90, 0, "#4a5560", 13) + cizgi(0, -260, 0, -12, "#6b7782", 11) + dik(-13, -330, 26, 80, "#6b7782", 5) + el(0, -262, 18, renk="#8b98a4") + g(dik(-190, -118, 210, 118, "#36424e", 16, k=4) + dik(-178, -106, 186, 94, "#4a5a68", 9, k=2) + el(-150, -78, 15, renk="#1f2933", c="#8b98a4", k=4) + el(-150, -44, 11, renk="#1f2933", c="#8b98a4", k=4) + el(-118, -82, 5, renk="#ffe9a8", k=1) + dik(20, -112, 9, 106, "#bfe0f2", 3, k=2), 84, -326) + dik(-30, -338, 60, 20, "#4a5560", 5), 1390, y, 1.15)
R["P53"] = (W, H, s)
# ---- P72 müze saatleri
def kadran(x, y, r, orta=True):
    s = el(x, y, r, renk="#d2a63c", k=5) + el(x, y, r * .9, renk="#fbf6e8", k=3)
    for i in range(12): a = i * math.pi / 6; s += cizgi(x + r * .7 * math.sin(a), y - r * .7 * math.cos(a), x + r * .83 * math.sin(a), y - r * .83 * math.cos(a), K, 7 if i % 3 == 0 else 4)
    return s
def akrep(x, y, r):
    s = ""
    for a, L, k_ in ((-52, .42, 9), (58, .66, 6)): s += g(yol(f"M0 {r*.1}V{-r*L*.55}m0 0q{-r*.08} {-r*.07} 0 {-r*.16}q{r*.08} {r*.09} 0 {r*.16}M0 {-r*L*.55-r*.16}V{-r*L}", c=K, k=k_), x, y, 1, a)
    return s + el(x, y, r * .06, renk="#8f6a1f")
def saat1():
    w, h, cx = 760, 860, 380; s = duvar(w, h, "#7f98a3") + dik(0, 0, w, 30, "#6c8590", c="none", k=0) + "".join(cizgi(x, 30, x, h, "#758f9a", 10) for x in range(40, w, 90)) + dik(0, 806, w, 54, "#8a5a36", c="none", k=0) + cizgi(0, 806, w, 806, K, 3)
    A, B = "#8a4f2c", "#a9683d"
    s += yol(f"M{cx-190} 90Q{cx-120} 88 {cx-90} 46Q{cx} 0 {cx+90} 46Q{cx+120} 88 {cx+190} 90V120H{cx-190}z", A, k=5) + el(cx, 62, 17, renk="#d2a63c") + dik(cx - 170, 116, 340, 690, B, 6, k=5) + dik(cx - 186, 780, 372, 30, A, 4, k=5) + cizgi(cx - 156, 130, cx - 156, 770, "#fff", 5, op=.25)
    s += dik(cx - 126, 408, 252, 356, "#3b2519", 4, k=5)  # açık alt bölme
    s += disli(cx - 62, 446, 50, 16, "#c9a24a", don=6) + disli(cx + 26, 452, 38, 12, "#e0bd62") + disli(cx + 84, 432, 27, 10, "#b98f35", don=12)
    s += "".join(el(cx + 26 + 14 * t, yy, 5, 9, "none", "#e6d9b0", 4) for t in (-1, 1) for yy in range(462, (610 if t < 0 else 560), 15)) + yol(f"M{cx+40} 560q8 14 0 26", c="#e6d9b0", k=4)
    d, u = grad("#e9cf86", "#a87c24", "x"); s += d + yol(f"M{cx+12} 606v8", c="#e6d9b0", k=6) + dik(cx - 26, 612, 76, 112, u, 10, k=4) + dik(cx - 32, 606, 88, 16, "#d2a63c", 5) + dik(cx - 32, 716, 88, 14, "#d2a63c", 5) + cizgi(cx - 12, 632, cx - 12, 704, "#fff", 7, op=.55)
    s += yol(f"M{cx+126} 408L{cx+262} 432V800L{cx+126} 764z", A, k=5) + yol(f"M{cx+146} 440L{cx+242} 458V766L{cx+146} 738z", "#cfe3ea", k=3, op=.85) + el(cx + 252, 610, 6, renk="#d2a63c")
    return s + kadran(cx, 262, 132) + akrep(cx, 262, 132)
def saat2():
    w, h, cx, cy = 760, 860, 400, 420; s = duvar(w, h, "#a8897f") + "".join(cizgi(x, 0, x, 730, "#9e7f75", 10) for x in range(30, w, 90)) + dik(0, 730, w, 130, "#efe8da", c="none", k=0) + cizgi(0, 730, w, 730, K, 3) + dik(0, 782, w, 78, "#d9cfbc", c="none", k=0)
    s += golge(cx, 734, 230) + yol(f"M{cx-170} 690L{cx-196} 734H{cx-150}L{cx-126} 700zM{cx+170} 690L{cx+196} 734H{cx+150}L{cx+126} 700z", "#b98f35", k=4) + yol(f"M{cx-56} 154C{cx-60} 84 {cx+60} 84 {cx+56} 154", c=K, k=20) + yol(f"M{cx-56} 154C{cx-60} 84 {cx+60} 84 {cx+56} 154", c="#d2a63c", k=12)
    s += yol(f"M{cx-250} {cy-196}Q{cx-340} {cy} {cx-250} {cy+196}Q{cx-206} {cy} {cx-250} {cy-196}z", "#c9a24a", k=5) + yol(f"M{cx-262} {cy-130}Q{cx-306} {cy} {cx-262} {cy+130}", c="#fff", k=5, op=.5) + dik(cx - 262, cy - 60, 30, 16, "#8f6a1f", 3) + dik(cx - 262, cy + 44, 30, 16, "#8f6a1f", 3)  # açık arka kapak
    s += el(cx, cy, 286, renk="#d2a63c", k=6) + el(cx, cy, 262, renk="#4a3527", k=4) + yol(f"M{cx-250} {cy-70}Q{cx} {cy-130} {cx+250} {cy-70}V{cy-40}Q{cx} {cy-100} {cx-250} {cy-40}z", "#b9a06a", k=3, op=.8)
    s += disli(cx + 70, cy - 128, 82, 20, "#e0bd62", don=5) + disli(cx + 158, cy - 20, 60, 16, "#c9a24a") + disli(cx - 58, cy - 176, 48, 12, "#b98f35", don=10) + disli(cx + 150, cy + 100, 62, 16, "#e0bd62", don=8)
    x, y, R0 = cx - 70, cy + 60, 142; s += el(x, y, R0, renk="#e9dfc8", k=5) + el(x, y, R0 - 9, renk="#6a5340", k=3)
    P = []; T = 7.2 * 2 * math.pi  # sıkı kurulmuş sarmal: merkeze yakın sarımlar sık
    for i in range(500): t = T * i / 499; q = 20 + 88 * (t / T); P.append(f"{x+q*math.cos(t):.1f} {y+q*math.sin(t):.1f}")
    q1 = "M" + "L".join(P); x2, y2 = map(float, P[-1].split()); q1 += f"Q{x+100} {y+88} {x+112} {y+66}"
    s += yol(q1, c="#1f2933", k=9.5) + yol(q1, c="#a9c3d6", k=5.5) + el(x, y, 21, renk="#d2a63c", k=4) + dik(x - 8, y - 8, 16, 16, "#6b4a22", 2) + el(x + 114, y + 62, 8, renk="#d2a63c")
    return s
R["P72"] = paneller([saat1(), saat2()], 760, 860)
bas(__file__, R)
