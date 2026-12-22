import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from parca import *
R = {}
# ---- P05 yumurta düşürme
def deneme(kapli):
    W, H, Z = 800, 720, 580
    s = duvar(W, H, "#e9eef7") + dik(0, Z - 30, W, 170, "#a9b3bb", c="none", k=0) + cizgi(0, Z - 30, W, Z - 30, K, 3) + cizgi(0, 660, W, 660, "#8d98a1", 3) + "".join(cizgi(x, Z - 30, x + (x - 400) * .35, H, "#8d98a1", 3) for x in (60, 230, 400, 570, 740))
    # ahşap direk + kıskaç
    s += golge(150, Z + 16, 120) + dik(50, Z - 8, 200, 24, "#a5673a", 6, k=4) + dik(134, 60, 32, Z - 68, "#d3a070", 3, k=4) + "".join(cizgi(142, y, 154, y + 40, "#a87846", 2.5) for y in range(90, 520, 80))
    s += dik(120, 104, 60, 44, "#4a5560", 6) + dik(170, 116, 210, 20, "#8b98a4", 4) + dik(370, 98, 44, 56, "#4a5560", 6, k=4)
    s += yol("M386 150C330 160 322 214 346 246M398 150C454 160 462 214 438 246", c=K, k=16) + yol("M386 150C330 160 322 214 346 246M398 150C454 160 462 214 438 246", c="#d9583c", k=9)
    s += "".join(cizgi(x, 290, x, 400 if i % 2 else 370, "#9db1c2", 5, "16 12") for i, x in enumerate((352, 392, 432)))
    if not kapli: return s + kirik_yumurta(440, Z + 28, 1.15)
    X, Y = 440, Z - 66; s += golge(X, Z + 50, 130, .22)
    d, u = grad("#4b8fc9", "#2c659c", "x")
    s += d + yol(f"M{X-128} {Y-22}C{X-132} {Y+74} {X-70} {Y+114} {X} {Y+114}C{X+70} {Y+114} {X+132} {Y+74} {X+128} {Y-22}z", u, K, 4)
    s += yol(f"M{X-106} {Y-22}C{X-110} {Y+60} {X-56} {Y+92} {X} {Y+92}C{X+56} {Y+92} {X+110} {Y+60} {X+106} {Y-22}z", "#ffffff", "#b8c4cd", 3)
    q = random.Random(3)
    s += yumurta(X, Y, 1.15, 0) + "".join(el(X + a, Y + b, r_, renk="#ffffff", c="#c3ced6", k=2) for a, b, r_ in ((-88, -12, 21), (88, -12, 21), (-80, 24, 20), (80, 24, 20), (-58, 54, 20), (58, 54, 20), (-24, 72, 19), (22, 72, 19), (-66, -28, 16), (66, -28, 16)))
    s += yol(f"M{X-128} {Y-16}C{X-92} {Y+8} {X-60} {Y+18} {X} {Y+18}C{X+60} {Y+18} {X+92} {Y+8} {X+128} {Y-16}L{X+128} {Y+8}C{X+92} {Y+34} {X+60} {Y+44} {X} {Y+44}C{X-60} {Y+44} {X-92} {Y+34} {X-128} {Y+8}z", "#f2d27a", "#a8842f", 3, .93)
    return s
R["P05"] = paneller([deneme(False), deneme(True)], 800, 720)
# ---- P29 dört mutfak
W, H = 430, 580
def tuz(L, Rr, y, alt):  # kap içindeki tuz yığını
    q = random.Random(4); return yol(f"M{L} {y+8}Q{(L+Rr)/2} {y-20} {Rr} {y+8}V{alt-14}Q{Rr} {alt} {Rr-14} {alt}H{L+14}Q{L} {alt} {L} {alt-14}z", "#ffffff", "#c3ced6", 2.5) + "".join(el(q.randint(L + 10, Rr - 10), q.randint(y + 14, alt - 10), 2.2, renk="#c9d3da", c="none", k=0) for _ in range(int((Rr - L) * .5)))
def tkav(x, y, w, h, kapak=None):
    L = x - w // 2; s = golge(x, y + 3, w * .6) + f'<rect x="{L}" y="{y-h}" width="{w}" height="{h}" rx="16" {CAM}/>' + tuz(L + 6, L + w - 6, y - int(h * .62), y - 6) + dik(L, y - h, w, h, "none", 16, k=4) + cizgi(L + 16, y - h + 26, L + 16, y - 26, "#fff", 6, op=.8)
    return s + (dik(L + 4, y - h - 26, w - 8, 32, kapak, 6, k=4) if kapak else el(x, y - h + 2, w // 2 - 3, 9, "#eef6fa", K, 4))
a1 = duvar(W, H, "#f6e6cf") + "".join(cizgi(0, y, W, y, "#e6d0b0", 3) for y in range(50, 420, 74)) + "".join(cizgi(x + (30 if (y // 74) % 2 else 0), y, x + (30 if (y // 74) % 2 else 0), y + 74, "#e6d0b0", 3) for y in range(-24, 380, 74) for x in range(20, 430, 86)) + dik(0, 430, W, 150, "#b9764a", c="none", k=0) + cizgi(0, 430, W, 430, K, 3)
a1 += dik(14, 408, 266, 26, "#4a5560", 6, k=4) + dik(14, 434, 266, 146, "#d5dce1", 0, k=4) + "".join(el(x, 470, 13, renk="#4a5560") for x in (60, 147, 234)) + dik(40, 506, 214, 60, "#6b7782", 8)
a1 += "".join(alev(x, 410, 40) for x in (88, 118, 148, 178, 208)) + dik(56, 362, 184, 8, "#2f3b4a", 3, k=2) + dik(70, 252, 156, 110, "#c94f45", 12, k=4) + dik(52, 280, 20, 22, "#4a5560", 5) + dik(224, 280, 20, 22, "#4a5560", 5) + el(148, 252, 78, 13, "#f0b0a8", K, 4) + cizgi(88, 280, 88, 340, "#fff", 8, op=.45)
a1 += buhar(120, 236, 170, 3, 46, "#a9b8c2") + buhar(300, 260, 150, 2, 50, "#a9b8c2") + tkav(350, 432, 116, 150)
a2 = duvar(W, H, "#dfe9ee") + dik(20, 16, 390, 548, "#a5784e", 6, k=5) + dik(42, 38, 346, 504, "#5e4a3a", 0, k=3) + dik(42, 262, 346, 16, "#8a6242", 0, k=3) + dik(42, 446, 346, 16, "#8a6242", 0, k=3)
a2 += dik(80, 120, 60, 142, "#7b9a6a", 6) + dik(150, 100, 52, 162, "#c9a26a", 6) + dik(216, 146, 74, 116, "#8b7aa0", 8) + dik(300, 128, 56, 134, "#b56b58", 6)
d, u = grad("#7d4a26", "#4a2811", "x"); a2 += golge(215, 448, 80, .3) + d + dik(142, 318, 146, 128, u, 22, k=4) + dik(152, 288, 126, 36, "#2f2018", 7, k=4) + "".join(cizgi(x, 294, x, 318, "#5b4334", 3) for x in range(166, 272, 14)) + cizgi(160, 344, 160, 420, "#d9a679", 7, op=.6)
a2 += dik(80, 484, 110, 58, "#8f7b66", 4) + dik(214, 476, 130, 66, "#7a8b95", 4)
a2 += f'<rect x="42" y="38" width="346" height="504" fill="#e8c79a" fill-opacity=".3"/>' + dik(42, 38, 346, 504, "none", 0, k=5) + dik(74, 70, 282, 440, "none", 4, "#a5784e", 4, .8) + dik(352, 250, 14, 70, "#c9d2d9", 6, k=3)
a3 = duvar(W, H, "#f3ecdf") + dik(34, 24, 362, 420, "#fdfdfb", 4, k=4) + dik(54, 44, 322, 380, "#8ecdf2", 0, k=3) + yol("M54 380C120 340 180 362 230 350S330 330 376 356V424H54z", "#86bd6a", "none", 0) + gunes(300, 118, 46)
a3 += cizgi(215, 44, 215, 424, K, 16) + cizgi(215, 44, 215, 424, "#fdfdfb", 10) + cizgi(54, 226, 376, 226, K, 16) + cizgi(54, 226, 376, 226, "#fdfdfb", 10)
a3 += dik(0, 470, W, 110, "#e9dcc6", c="none", k=0) + dik(10, 444, 410, 30, "#ffffff", 4, k=4) + "".join(cokgen([(268 + a, 160), (290 + a, 164), (160 + b, 448), (110 + b, 448)], "#ffe88a", "none", 0, .42) for a, b in ((-30, -40), (0, 30), (26, 104))) + tkav(176, 446, 128, 168, "#d9583c")
a4 = duvar(W, H, "#dbeee9") + "".join(cizgi(x, 0, x, 380, "#c3ded7", 3) for x in range(40, 430, 70)) + "".join(cizgi(0, y, W, y, "#c3ded7", 3) for y in range(40, 380, 70))
a4 += dik(0, 380, W, 200, "#d9dfe3", c="none", k=0) + cizgi(0, 380, W, 380, K, 3) + cizgi(0, 420, W, 420, "#aeb9c1", 3)
a4 += yol("M196 380V206C196 130 82 130 82 206V226", c=K, k=30) + yol("M196 380V206C196 130 82 130 82 206V226", c="#c3ced6", k=22) + dik(176, 340, 40, 40, "#9aa7b1", 5) + dik(66, 222, 32, 16, "#9aa7b1", 4)
a4 += yol("M6 392H206L190 520Q188 536 172 536H40Q24 536 22 520z", "#aeb9c1", K, 4) + yol("M6 392H206L203 412H9z", "#e3e9ed", K, 3) + yol("M20 470H196L190 518Q188 532 172 532H40Q24 532 22 518z", "#8fcdf0", "none", 0, .85) + yol("M82 238V470", c="#8fcdf0", k=11) + yol("M58 470Q82 456 106 470", c="#fff", k=4)
dm = lambda x, y, b=1: g(yol("M0-16C7-5 11 1 11 8A11 11 0 0 1-11 8C-11 1-7-5 0-16z", "#7cc4ee", "#2f78b7", 2.5) + el(-4, 7, 3, renk="#fff", c="none", k=0), x, y, b)
a4 += golge(316, 512, 100) + yol("M236 508L228 326L250 312L268 326L288 310L308 326L328 310L348 326L368 311L388 326L406 316L400 508Q318 522 236 508z", "#d9b482", K, 4) + yol("M240 326Q318 262 394 326Q318 346 240 326z", "#ffffff", "#c3ced6", 3) + yol("M228 326L250 334L268 326L288 338L308 328L328 338L348 328L368 337L388 328L406 316", "#d9b482", K, 3.5) + yol("M232 330L250 336L268 328L288 340L308 330L328 340L348 330L368 339L388 330L403 324L398 420H236z", "#d9b482", "none", 0) + yol("M262 350L270 506M368 350L362 506", c="#b08a56", k=3)
a4 += yol("M236 508C232 470 262 462 276 476C296 452 324 474 340 462C364 458 396 470 400 508Q318 522 236 508z", "#a87f4e", "none", 0, .75) + "".join(dm(x, y, b) for x, y, b in ((262, 380, 1), (330, 366, .9), (380, 392, 1.1), (300, 418, 1.1), (350, 434, .95), (256, 444, .9), (222, 556, 1.1), (300, 548, 1.2), (390, 552, 1.1), (134, 262, .9), (40, 270, .8)))
R["P29"] = paneller([a1, a2, a3, a4], W, H)
# ---- P56 jöle beyinler
W, H = 1700, 820; M = 560
def jole(x, y, b): return beyin_yan(x, y, b, "#f7a3b8", "#d86f8b", sap=False) + g(yol("M-70-10C-60-40-20-56 10-52", c="#fff", k=9, op=.45), x, y, b)
s = masa(W, H, M, "#4a5560", "#dfe8e2") + dik(0, 90, W, 10, "#b9c9bf", c="none", k=0) + "".join(dik(x, 0, 150, 90, "#cfdcd3", 0, "#b9c9bf", 4) for x in range(20, 1700, 210))
for k_, (X, su) in enumerate(((425, True), (1275, False))):
    A, T, w = 690, 210, 420; L = X - w / 2; e = 34
    s += golge(X, A + 22, 250, .3)
    s += f'<path d="M{L} {T}V{A}A{w/2} {e} 0 0 0 {L+w} {A}V{T}z" {CAM}/>' + el(X, A - 6, w / 2 - 8, e - 6, "#e3eef4" if not su else "#7fc0e6", "#a9bdc9", 3)
    if su: s += f'<path d="M{L+5} {T}V{A-4}A{w/2-5} {e} 0 0 0 {L+w-5} {A-4}V{T}z" fill="#9ad6f3" opacity=".78"/>' + jole(X, 446, 1.25) + kabarcik(L + 30, 280, L + 90, 640, 4, 2) + kabarcik(L + 330, 260, L + 390, 620, 4, 5)
    else: s += el(X, A - 8, 130, 13, "#000", "none", 0, .13) + jole(X, A - 86, 1.25)
    s += yol(f"M{L} {T}V{A}A{w/2} {e} 0 0 0 {L+w} {A}V{T}", k=5) + cizgi(L + 26, T + 60, L + 26, A - 30, "#fff", 11, op=.7) + cizgi(L + 46, T + 60, L + 46, T + 150, "#fff", 6, op=.6)
    s += yol(f"M{L-14} {T-50}V{T+10}A{w/2+14} {e} 0 0 0 {L+w+14} {T+10}V{T-50}z", "#3f9a8a", K, 5) + el(X, T - 50, w / 2 + 14, e, "#57b5a4", K, 5) + el(X, T - 50, w / 2 - 20, e - 9, "none", "#2f7a6c", 3) + "".join(cizgi(X + (w / 2 + 14) * math.sin(math.radians(a)), T - 40 + e * math.cos(math.radians(a)), X + (w / 2 + 14) * math.sin(math.radians(a)), T + 4 + e * math.cos(math.radians(a)), "#2f7a6c", 4) for a in range(-80, 81, 10))
X, Y = 850, 420
s += golge(850, 772, 130, .25) + el(850, 744, 130, 34, "#f7fafc", K, 4) + el(850, 740, 92, 21, "#e3ebf0", "#aab4bc", 2) + jole(850, 690, .72)
s += golge(X, Y + 146, 80, .3) + dik(X - 13, Y - 96, 26, 34, "#9aa7b1", 4, k=4) + dik(X - 24, Y - 114, 48, 24, "#d9583c", 6, k=4) + g(dik(-10, -112, 20, 26, "#9aa7b1", 3), X, Y + 36, 1, 40) + el(X, Y + 36, 104, renk="#d5dce1", k=5) + el(X, Y + 36, 84, renk="#ffffff", k=3)
s += "".join(cizgi(X + r1 * math.sin(math.radians(a)), Y + 36 - r1 * math.cos(math.radians(a)), X + 78 * math.sin(math.radians(a)), Y + 36 - 78 * math.cos(math.radians(a)), K, 5 if a % 90 == 0 else 3) for a in range(0, 360, 30) for r1 in ((60 if a % 90 == 0 else 68),)) + cizgi(X, Y + 50, X, Y - 26, "#d63a2f", 5) + el(X, Y + 36, 8, renk=K)
R["P56"] = (W, H, s)
bas(__file__, R)
