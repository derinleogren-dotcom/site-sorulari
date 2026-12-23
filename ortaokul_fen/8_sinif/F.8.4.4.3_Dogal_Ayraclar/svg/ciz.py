import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
from svciz import _id
R = {}
# P12 — iki salata kâsesi (üstten)
def _salata(x, y, rr, limon):
    r = random.Random(9); i = _id(); s = el(x + 12, y + 16, rr, renk="#000", c="none", k=0, op=.16) + el(x, y, rr, renk="#fdfefe", k=5) + el(x, y, rr * .86, renk="#e8edf0", c="#a9b8c2", k=3)
    s += f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{rr*.83:.0f}"/></clipPath><g clip-path="url(#{i})">' + el(x, y, rr * .84, renk="#4b2160", c="none", k=0)
    for _ in range(330):
        a, q = r.uniform(0, 6.28), math.sqrt(r.random()) * rr * .82; px, py = x + q * math.cos(a), y + q * math.sin(a); t = r.uniform(0, 6.28); L = r.uniform(34, 70)
        pembe = limon and math.hypot((px - x - 14) / 1.15, py - y + 10) < rr * (.52 + .1 * math.sin(5 * a)); mor = (["#7a3594", "#6a2c84", "#8c45a6", "#5b2473"], "#35134a"); pem = (["#f0508c", "#e8437a", "#f7709f", "#dd3568"], "#9c1f4c")
        C, k = pem if pembe else mor; e = px + L * math.cos(t), py + L * math.sin(t); b = r.uniform(-24, 24); m = (px + e[0]) / 2 - b * math.sin(t), (py + e[1]) / 2 + b * math.cos(t)
        dd = f"M{px:.0f} {py:.0f}Q{m[0]:.0f} {m[1]:.0f} {e[0]:.0f} {e[1]:.0f}"; w = r.uniform(9, 14); s += yol(dd, c=k, k=w + 4) + yol(dd, c=r.choice(C), k=w) + yol(dd, c="#f6e3f3", k=2, op=.75)
    return s + "</g>" + el(x, y, rr * .84, renk="none", c="#8d9aa5", k=3) + yol(f"M{x-rr*.8:.0f} {y-rr*.46:.0f}A{rr*.93:.0f} {rr*.93:.0f} 0 0 1 {x-rr*.36:.0f} {y-rr*.86:.0f}", c="#fff", k=9)
def _p12():
    W, H = 1800, 860; s = dik(0, 0, W, H, "#cfa06f", c="none", k=0) + "".join(cizgi(0, y, W, y, "#a87846", 3) for y in range(143, H, 143)) + "".join(yol(f"M{x} {y}q180 {d} 360 0t380 0", c="#b98650", k=3, op=.7) for x, y, d in ((60, 70, 14), (900, 60, -12), (300, 215, 16), (1100, 220, -14), (0, 360, -12), (820, 350, 14), (260, 500, 12), (1050, 505, 12), (40, 645, 14), (900, 640, -14), (420, 790, -12), (1160, 780, 10)))
    s += dik(60, 40, 780, 780, "#8fb7a5", 18, "#5d8573", 3) + dik(84, 64, 732, 732, "none", 12, "#d3e6dd", 4) + dik(960, 40, 780, 780, "#8fb7a5", 18, "#5d8573", 3) + dik(984, 64, 732, 732, "none", 12, "#d3e6dd", 4)
    s += _salata(450, 430, 330, False) + _salata(1320, 410, 330, True)
    # sıkılmış yarım limon, damlalar
    s += "".join(g(yol("M0-15C7-4 11 2 11 8A11 11 0 0 1-11 8C-11 2-7-4 0-15z", "#fdf6c4", "#a8903a", 2, .92), a, b, 1.15, 135) for a, b in ((1420, 520), (1462, 568), (1372, 470)))
    return W, H, s + g(golge(6, 74, 90, .25) + limon_yarim(0, 0, 100, -48), 1560, 660)
R["P12"] = _p12()
# P30 — kara üzüm suyu
def _uzum(x, y, b=1):
    P = [(-54, -96), (-18, -104), (20, -102), (56, -92), (-38, -66), (0, -70), (38, -64), (-20, -36), (20, -36), (0, -8)]
    return g(golge(0, 16, 60) + yol("M0-112Q-4-140 14-160", c="#6b4a2a", k=9) + yol("M10-140C40-176 90-160 96-128C70-112 36-116 10-140z", "#6bae4d", "#35683a", 3) + "".join(el(a, c, 23, renk="#3a1d52", c="#1d0d2b", k=3) + el(a - 7, c - 8, 5, renk="#a88bc4", c="none", k=0) for a, c in P), x, y, b)
def _p30(i):
    W, H = 600, 700; s = masa(W, H, 520, "#f4f5f6", "#dce8e0"); c = ["#3b1a4d", "#d8232f", "#1f6a6b"][i]; x = 230
    s += bardak(x, 610, 260, 350, .7, c, "", .8).replace('opacity=".75"', 'opacity=".96"') + el(x, 610 - 12 - 326 * .7, 118, 13, ["#5a2f70", "#ee5a5f", "#3f9293"][i], "#fff", 2)
    s += damlalik(x, 190, 180) + (g(yol("M0-12C6-3 9 2 9 7A9 9 0 0 1-9 7C-9 2-6-3 0-12z", ["#5a2f70", "#fbe88a", "#eef4f7"][i], K, 2), x, 214, 1.3) if i else "")
    if i == 0: s += _uzum(490, 610, .95)
    if i == 1: s += golge(490, 640, 80) + limon_yarim(490, 560, 80, 0)
    if i == 2: s += golge(490, 626, 84) + dik(420, 440, 130, 180, "#f28a3a", 4, k=4) + yol("M550 440L574 424V600L550 620z", "#c96a22", k=4) + yol("M420 440L444 424H574L550 440z", "#f7b27a", k=4) + dik(434, 470, 102, 70, "#fdf6ea", 6, k=2.5) + yigin(485, 526, 76, 30, "#ffffff", "#b9c4cc", 20, 2) + yigin(490, 662, 130, 30, "#ffffff", "#b9c4cc", 26, 3)
    return s
R["P30"] = paneller([_p30(i) for i in range(3)], 600, 700)
# P47 — beş bardak, rafta karışık malzemeler
def _asindirici_isareti(x, y):
    t = yol("M-24-4H14A4 4 0 0 1 14 5H-24z", "#161616", "none", 0); m = "".join(yol(f"M{a} {b}c4 6 5 8 5 10a5 5 0 0 1-10 0c0-2 1-4 5-10z", "#161616", "none", 0) for a, b in ((-28, -14), (-28, 2), (9, -14), (10, 0)))
    s = dik(-42, 18, 38, 12, "#161616", 0, "none", 0) + yol("M-36 17l5 9l5-6l5 6l5-9z", "#fff", "none", 0) + yol("M46 12V28C30 28 22 34 12 34H0V26C8 26 10 20 22 14z", "#161616", "none", 0) + yol("M5 24l5 6l5-9z", "#fff", "none", 0) + g(t, -4, -30, 1, -24) + g(t, 34, -30, 1, -24) + m
    return cokgen([(x, y - 92), (x + 84, y), (x, y + 92), (x - 84, y)], "#fff", "#d5202b", 9) + g(s, x, y, .95)
def _p47():
    W, H, y = 1800, 960, 890; s = masa(W, H, 800, "#4a5560", "#eef0ea"); r = 398
    s += yol("M290 430V500L230 430zM1510 430V500L1570 430z", "#a87846", k=3) + dik(150, 400, 1500, 30, "#c08a57", 4)
    # raf sırası: sabun, su, lavabo açıcı, limon, sirke (bardak sırasıyla eşleşmez)
    s += yol(f"M210 {r-14}C206 {r-86} 236 {r-100} 270 {r-100}H410C446 {r-100} 472 {r-84} 468 {r-14}Q468 {r} 450 {r}H228Q210 {r} 210 {r-14}z", "#f0b7c3", k=4) + yol(f"M262 {r-66}Q340 {r-82} 418 {r-66}Q424 {r-36} 408 {r-32}H274Q256 {r-36} 262 {r-66}z", "#f7d3da", "#c98593", 3) + yol(f"M228 {r-66}Q238 {r-88} 268 {r-89}", c="#fff", k=7)
    s += bardak(640, r, 150, 210, .72, SU)
    d, u = grad("#f4f6f7", "#c3ccd3", "x", "#ffffff"); s += d + dik(806, r - 240, 188, 240, u, 16, k=4) + dik(820, r - 290, 160, 54, "#c0392f", 8, k=4) + "".join(cizgi(x, r - 280, x, r - 246, "#8f1f24", 3) for x in range(838, 970, 14)) + _asindirici_isareti(900, r - 120)
    s += tam_limon(1120, r - 56, 62, -6) + limon_kesit(1262, r - 62, 60, None, 8)
    s += g(sise(0, 0, 126, 320, .7, "#d9e6df", "#7d3f98", "#dcecf5", "#f6f2e6") + "".join(el(a, b - 118, 11, renk="#7d3f98", c="#4b2260", k=2) for a, b in ((-20, -10), (0, -13), (20, -10), (-10, 5), (10, 5), (0, 21))) + yol("M0-142q-4-12 8-17q18 1 15 12z", "#5fa653", "#35683a", 2), 1470, r)
    C = [("#e8304f", "#f2627a"), ("#f58fb4", "#fab4cd"), ("#7b3fa0", "#9a64ba"), ("#1f9aa0", "#54b9bd"), ("#b9cf2e", "#d0e060")]
    for i, (a, b) in enumerate(C):
        x = 180 + 360 * i; q = 12 + 276 * .58
        s += bardak(x, y, 236, 300, .58, a, "", .74).replace('opacity=".75"', 'opacity=".93"') + el(x, round(y - q), round(118 * (.74 + .26 * q / 300) - 4), 13, b, "#fff", 2)
    return W, H, s
R["P47"] = _p47()
# P61 — üç saklama koşulu
def _kav(x, y, kapak=True):
    return kavanoz(x, y, 230, 310, .8, "#6a2c84", "#d9a441" if kapak else None).replace('opacity=".75"', 'opacity=".95"') + el(x, y - 208, 111, 11, "#8c4fa6", "#fff", 2)
def _sinek(x, y, b=1, d=0): return g(g(el(0, 0, 13, 6, "#dfeaf0", "#6b7782", 1.8, .9), -11, -7, 1, 30) + g(el(0, 0, 13, 6, "#dfeaf0", "#6b7782", 1.8, .9), 11, -7, 1, -30) + el(0, 2, 6, 11, "#7a5a2a", K, 2) + cizgi(-6, 2, 6, 2, K, 1.8) + cizgi(-5, 7, 5, 7, K, 1.8) + el(0, -11, 5.5, renk="#a8322a", k=2) + yol("M-6 4l-8 6M6 4l8 6", c=K, k=1.6), x, y, b, d)
def _p61a():
    W, H = 600, 720; s = dik(0, 0, W, H, "#f3e7cf", c="none", k=0) + dik(50, 30, 500, 500, "#a9d8f2", 4, k=4) + gunes(430, 150, 56) + bulut(180, 150, .8)
    s += yol("M52 440Q170 380 300 430T548 410V528H52z", "#8cbf6a", "#5d8f45", 2) + dik(50, 30, 500, 500, "none", 4, "#ffffff", 26) + dik(36, 16, 528, 528, "none", 4, k=3) + dik(64, 44, 472, 472, "none", 2, k=2.5) + dik(286, 44, 22, 472, "#ffffff", 0, k=2.5)
    s += dik(0, 540, W, 44, "#fbfcfd", 4, k=4) + dik(20, 584, 560, 22, "#d9dfe3", 0, k=3) + "".join(yol(f"M{20+i*110} 640h50M{75+i*110} 685h50", c="#e0cfae", k=5) for i in range(6))
    s += cokgen([(384, 178), (424, 206), (440, 562), (100, 562)], "#fff3a6", "none", 0, .5) + yol("M0 0H110C96 150 60 260 0 330z", "#7fb0c4", k=3) + yol("M34 0C30 120 20 220 0 280M74 0C70 110 48 210 24 270", c="#5a8ea3", k=3) + golge(240, 566, 150, .2) + _kav(250, 562)
    return s
def _p61b():
    W, H = 600, 720; s = dik(0, 0, W, H, "#c9d2d9", c="none", k=0) + dik(20, -20, 560, 780, "#e9eef1", 26, k=5) + dik(60, 24, 480, 720, "#f6fbfe", 14, k=4) + dik(60, 24, 480, 60, "#dbeefa", 14, k=3) + el(300, 58, 60, 16, "#fffbe0", "#b9c4cc", 3)
    s += dik(66, 560, 468, 20, "#b9e0f2", 3, k=3) + dik(66, 196, 468, 16, "#b9e0f2", 3, k=3) + dik(96, 116, 110, 80, "#f3d27a", 6, k=3) + yol("M96 140h110", c="#c79a3c", k=3) + "".join(el(x, 162, 21, 26, "#fdf3e6", K, 2.5) for x in (330, 376, 422, 468)) + dik(300, 172, 200, 24, "#c9d2d9", 5, k=3)
    s += yol("M66 590H534V716H66z", "#e6f4fb", k=3) + el(150, 680, 40, 32, "#e0483c", K, 3) + yol("M206 712C220 630 330 630 344 712z", "#7dbb55", "#35683a", 3) + yol("M232 696Q276 650 318 696M275 710V654", c="#35683a", k=3) + yol("M380 700L500 650L508 668L396 712z", "#f08a3a", k=3) + dik(66, 590, 468, 126, "#cfeaf7", 4, k=3, op=.35) + dik(240, 600, 120, 14, "#8fb7ca", 6, k=2.5)
    return s + sise(470, 560, 84, 260, .82, "#fdfefe", "#2f78b7") + _kav(240, 560) + "".join(yol(f"M{a} {b}v26M{a-11} {b+6}l22 14M{a+11} {b+6}l-22 14", c="#7fbfe0", k=3.5) for a, b in ((92, 250), (390, 246), (396, 420), (96, 430)))
def _p61c():
    W, H = 600, 720; s = dik(0, 0, W, H, "#e3ddcf", c="none", k=0) + dik(0, 660, W, 60, "#a87846", k=3) + dik(0, 640, W, 24, "#f7f3ea", k=3)
    s += dik(60, 446, 480, 22, "#f4f6f7", 6, k=4)
    for i in range(7): s += dik(66 + i * 68, 468, 58, 168, "#fbfcfd", 14, k=4) + cizgi(82 + i * 68, 488, 82 + i * 68, 616, "#d3dbe0", 6)
    s += dik(56, 484, 488, 16, "#e9edf0", 6, k=3) + dik(56, 604, 488, 16, "#e9edf0", 6, k=3) + dik(80, 636, 24, 24, "#8b98a4", 2, k=3) + dik(496, 636, 24, 24, "#8b98a4", 2, k=3) + dik(544, 484, 30, 18, "#c79a3c", 4, k=3) + el(578, 493, 12, 20, "#d63a2f", K, 3)
    s += "".join(yol(f"M{x} 424q-16-24 0-48t0-48t0-48", c="#ec9a6a", k=7, op=.75) for x in (106, 148, 462, 508))
    return s + _kav(300, 445, False) + "".join(_sinek(*a) for a in ((220, 86, 1.6, -20), (330, 60, 1.7, 25), (410, 112, 1.5, 60), (290, 122, 1.5, -50), (470, 196, 1.5, 10), (130, 180, 1.5, 35)))
R["P61"] = paneller([_p61a(), _p61b(), _p61c()], 600, 720)
bas(__file__, R)
