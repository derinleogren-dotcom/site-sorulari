import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ek import *
R = {}
def ocakustu(W, H, y, renk="#56616c"):  # ocak yüzeyi ve düğmeli ön yüz
    return dik(0, y, W, H - y, "#dfe4e7", c="none", k=0) + cizgi(0, y, W, y, K, 3) + dik(0, y + 1, W, 34, renk, c="none", k=0, op=.55) + cizgi(0, y + 35, W, y + 35, K, 2.5)
def dugme(x, y): return el(x, y, 24, renk="#3b4654") + dik(x - 5, y - 25, 10, 27, "#e9edf0", 3, k=2)
# P22: az yağ / çok yağ
W, H = 1800, 780; T = 640; s = fayans(W, T, 110, "#eef3ea", "#cfdacb") + saat(790, 130, 74, "#3f8f83", 11, 20)
s += dik(1230, 70, 480, 22, "#a8744a", 3) + "".join(dik(1262 + i * 108, 8, 80, 62, c, 8) + dik(1258 + i * 108, 0, 88, 14, k, 3) for i, (c, k) in enumerate((("#e9d7b0", "#c0563f"), ("#d79b5c", "#3f7fb0"), ("#8c5a3a", "#c0563f"), ("#e6e0cf", "#3f7fb0"))))
s += ocakustu(W, H, T) + dugme(480, 722) + dugme(1000, 722)
sicak = "".join(el(x, -20, r, r * .9, "#fff6c4", "#c99a1e", 2) for x, r in ((-120, 6), (-70, 8), (-20, 6), (35, 8), (90, 6), (130, 7)))
yy = T - 74
s += gazocak(480, T, 260, 40) + tava(480, yy, 420, 150, .13, "#f4c93f", sicak, -1) + gazocak(1000, T, 260, 40) + tava(1000, yy, 420, 150, .9, "#f4c93f", "", 1)
s += yol("M300 392q-10 -18 0 -36t0 -36M480 392q-10 -18 0 -36t0 -36M660 392q-10 -18 0 -36t0 -36", c="#c9b98a", k=5, op=.55)
r = random.Random(3); pt = "".join(g(dik(-11, -78, 22, 150, r.choice(["#f7e08e", "#f3d572", "#fbe9a6"]), 3, k=2.5), 1500 + i * 21, 505 + r.randint(-14, 14), 1, r.randint(-24, 24)) for i in range(11))
s += golge(1605, T + 14, 150) + kirp(pt, 1440, 380, 330, 140) + yol(f"M1468 520L1496 {T+10}H1716L1744 520z", "#d9a860", k=4) + kirpyol("".join(yol(f"M1440 {540+j*24}" + "".join(f"q16 {-9 if (i+j)%2 else 9} 32 0" for i in range(10)), c="#a87838", k=4) for j in range(5)), f"M1468 520L1496 {T+10}H1716L1744 520z") + dik(1456, 508, 300, 22, "#c9924a", 10)
R["P22"] = (W, H, s)
# P26: su - zeytinyağı deneyi malzemeleri
W, H = 1880, 980; s = tezgah(W, H, 210, "#c79c70", "#e4ebe4") + damar(W, 230, 920, 10)
s += sise(170, 500, 190, 420, .74, "#a9d8f2", "#2f78b7") + sise(420, 500, 190, 420, .74, "#d9b32e", "#4f7a34") + mezur(640, 500, 80, 430, 0) + beher(870, 500, 220, 250, 0) + beher(1130, 500, 220, 250, 0)
s += isitici(1420, 500, 240, 110, .1, False) + isitici(1720, 500, 240, 110, .1, False)
s += tarti(310, 850, 400) + kronometre(740, 720, 104, "#c0563f") + g(termometre(0, 0, 420, .22, don=90), 1010, 680, 1.6) + g(termometre(0, 0, 420, .22, don=90), 1090, 800, 1.6)
R["P26"] = (W, H, s)
# P30: boş tava / dolu tencere
W, H = 1760, 860; T = 700; s = duvar(W, H, "#f3e3cf") + g(fayans(W, 420, 84, "#dfe9ee", "#c3d2da"), 0, T - 420) + dik(0, T - 432, W, 16, "#c79c70", k=2.5) + saat(885, 140, 84, "#c98a2c", 6, 32)
s += pencere(1240, 40, 330, 190, gok(330, 190, 130) + agac(80, 160, 110) + bulut(230, 60, .5)) + ocakustu(W, H, T) + dugme(470, 790) + dugme(1240, 790)
s += cizgi(90, 60, 520, 60, "#6b7782", 9) + "".join(cizgi(x, 60, x, 82, "#6b7782", 5) for x in (150, 280, 410)) + yol("M145 82H155V170C190 176 190 236 150 238S110 176 145 170z", "#c3ccd2") + yol("M275 82H285V160H310V236Q280 246 250 236V160H275z", "#c3ccd2") + "".join(cizgi(x, 172, x, 226, K, 4) for x in (265, 280, 295)) + yol("M405 82H415V160C440 190 436 240 410 240S380 190 405 160z", "#c79c70")
yy = T - 74
s += gazocak(470, T, 260, 40) + tava(470, yy, 430, 92, 0, yon=-1) + gazocak(1240, T, 260, 40) + tencere(1240, yy, 480, 340, .9)
s += "".join(yol(f"M{x} {yy-110}c-34 -34 26 -58 -4 -96s22 -56 6 -92", c="#8f9aa2", k=k, op=.6) for x, k in ((430, 9), (520, 6))) + "".join(yol(f"M{x} {yy-104}q-9 -13 0 -26t0 -26t0 -26", c="#e08a4a", k=4, op=.65) for x in (330, 380, 580, 630))
R["P30"] = (W, H, s)
# P70: kermes masası
W, H = 1860, 860; T = 470; s = gok(W, H, 330) + "".join(agac(x, 350, h) for x, h in ((90, 250), (640, 210), (1250, 230), (1790, 260))) + bulut(400, 110, .9) + bulut(1080, 90, .7)
ip = lambda x: 22 + 60 * abs(math.sin(x / W * 2 * math.pi)) ** .8
s += yol("M" + "L".join(f"{x} {ip(x):.0f}" for x in range(0, W + 1, 31)), c="#6b7782", k=5) + "".join(cokgen([(x, round(ip(x))), (x + 62, round(ip(x + 62))), (x + 31, round(ip(x + 31)) + 66)], ["#d4553f", "#f0b93a", "#4f9a6b", "#4f88c0"][i % 4], K, 2.5) for i, x in enumerate(range(16, W - 60, 92)))
s += dik(0, T, W, H - T, "#fbf6ea", c="none", k=0) + "".join(dik(x, T, 46, H - T, "#e58a7a", c="none", k=0, op=.35) for x in range(24, W, 92)) + cizgi(0, T, W, T, K, 3.5) + dik(0, H - 44, W, 44, "#000", c="none", k=0, op=.12) + cizgi(0, H - 44, W, H - 44, K, 2)
for i, n in enumerate((1, 2, 4)):
    x = 310 + i * 620; s += isitici(x, 600, 330, 84, .75) + tencere(x, 516, 270, 190, kesit=False)
    s += "".join(bardak(x + (j - (n - 1) / 2) * 128, 800, 108, 150, .03, "#bfe3f5") for j in range(n))
R["P70"] = (W, H, s)
# P71: parafine batan bilyeler
W, H = 1800, 860; s = tezgah(W, H, 560, "#6b7a86", "#e8e4da"); U, A = 130, 770; X0, X1 = 90, 1640
s += golge(890, A + 6, 830) + cokgen([(X0, U), (X0 + 70, U - 62), (X1 + 70, U - 62), (X1, U)], "#fffefa", K, 4) + cokgen([(X1, U), (X1 + 70, U - 62), (X1 + 70, A - 62), (X1, A)], "#e0dccd", K, 4) + dik(X0, U, X1 - X0, A - U, "#f6f2e4", 0, k=4)
s += yol("M150 700q120 -30 240 0M700 720q90 -18 170 4M1150 560q100 24 230 0M1240 690q120 -20 260 6M720 220q60 14 130 0", c="#e2dcc6", k=5)
for x, r, d, c, ko in ((307, 96, 650, "#d3dbe1", "#9aa8b2"), (865, 66, 400, "#79858f", "#3f4a54"), (1423, 48, 200, "#c08f80", "#80503f")):
    cy = d; w = r + 4; q = random.Random(r); L, Rr = [], []
    n = max(2, int((cy - U) / 45))
    for k_ in range(n + 1): yk = U + (cy - U) * k_ / n; L.append((x - w - q.randint(0, 5), round(yk))); Rr.append((x + w + q.randint(0, 5), round(yk)))
    dd = f"M{L[0][0]-16} {U}Q{L[0][0]} {U+4} {L[0][0]} {U+22}" + "".join(f"L{a} {b}" for a, b in L[1:]) + f"A{w+2} {w+2} 0 0 0 {Rr[-1][0]} {Rr[-1][1]}" + "".join(f"L{a} {b}" for a, b in Rr[-2:0:-1]) + f"L{Rr[0][0]} {U+22}Q{Rr[0][0]} {U+4} {Rr[0][0]+16} {U}z"
    s += yol(dd, "#d9e4e6", "#a59f8a", 3.5) + el(x, U - 26, w + 14, 15, "#c9d6d9", "#a59f8a", 3) + cizgi(x - w + 14, U + 30, x - w + 14, max(U + 34, cy - r), "#fff", 6, op=.7) + kure(x, cy, r, c, ko)
s += yol(f"M{X0} {U}H{X1}V{A}H{X0}z", k=4) + cizgi(X0 + 26, U + 40, X0 + 26, A - 60, "#fff", 12, op=.9)
R["P71"] = (W, H, s)
# P73: kamp mutfağında dört cam tencere
def camtencere(x, y, su, dolu):
    w, h = 330, 300; a = w / 2; yb = -14 - (h - 14) * su; D = f"M{-a} {-h}V-26Q{-a} 0 {-a+26} 0H{a-26}Q{a} 0 {a} -26V{-h}z"
    s = golge(0, 4, 190) + "".join(yol(f"M{q*a} {-h*.8}h{q*34}v54h{-q*34}", c=K, k=18) + yol(f"M{q*a} {-h*.8}h{q*34}v54h{-q*34}", c="#7a5a40", k=11) for q in (-1, 1)) + yol(D, "#e6f2f7", "none", 0, .82)
    s += kirpyol(dik(-a + 6, yb, w - 12, -yb - 8, "#8fcdf0", 16, c="none", k=0, op=.85), D) + el(0, yb, a - 7, 11, "#b9e1f6", "#fff", 3) + termometre(40, -16, 400, dolu, cizgiler=False)
    return g(s + yol(D, k=4.5) + el(0, -h, a, 14, "none", K, 4) + cizgi(-a + 24, -h + 34, -a + 24, -44, "#fff", 10, op=.75), x, y)
W, H = 1880, 800; T = 560; s = gok(W, H, 430, "#b9d9ea", "#f7efdc", "#86a868")
s += yol("M0 430L240 230L420 380L700 170L1010 400L1290 210L1560 390L1760 260L1880 340V430z", "#a9bfc0", "none", 0, .8)
s += "".join(g(dik(-9, -30, 18, 40, "#7a5a40", k=2.5) + cokgen([(0, -230), (62, -120), (-62, -120)], "#5d8a5a", K, 2.5) + cokgen([(0, -180), (78, -72), (-78, -72)], "#5d8a5a", K, 2.5) + cokgen([(0, -130), (92, -22), (-92, -22)], "#5d8a5a", K, 2.5), x, 440, b) for x, b in ((474, .8), (1410, .8)))
s += cokgen([(845, 470), (940, 250), (1035, 470)], "#e08a4a", K, 3.5) + cokgen([(918, 470), (940, 300), (970, 470)], "#7a4526", K, 3)
s += dik(0, T, W, H - T, "#c08a57", c="none", k=0) + cizgi(0, T, W, T, K, 3.5) + "".join(cizgi(0, y, W, y, "#7a5230", 3, op=.6) for y in (626, 700)) + damar(W, 565, 790, 7)
s += "".join(camtencere(235 + i * 470, 740, su, d) for i, (su, d) in enumerate(((.25, .14), (.25, .76), (.75, .14), (.75, .76))))
R["P73"] = (W, H, s)
# P74: okul bahçesinde kum-su deneyi
def tepsi(x, y, w=360):
    a = w / 2; u = [(-a, -64), (a, -64), (a + 34, 46), (-a - 34, 46)]; i = [(-a + 22, -52), (a - 22, -52), (a - 2, 28), (-a + 2, 28)]
    return g(el(8, 58, a + 40, 20, "#000", "none", 0, .16) + cokgen([(-a - 34, 46), (a + 34, 46), (a + 26, 66), (-a - 26, 66)], "#c9d1d6", K, 4) + cokgen(u, "#ffffff", K, 4) + cokgen(i, "#e6ebee", K, 3) + cokgen([(-a + 22, -52), (a - 22, -52), (a - 34, -30), (-a + 34, -30)], "#cdd5da", "none", 0) + cizgi(-a - 12, 36, -a + 90, 36, "#fff", 5), x, y)
W, H = 1880, 1000; T = 330; s = gok(W, H, 270) + gunes(1700, 90, 60) + bulut(360, 80, .8) + dik(640, 70, 520, 200, "#f0d9b0", k=3) + dik(620, 44, 560, 32, "#c0563f", k=3) + "".join(dik(670 + i * 80, 110, 50, 66, "#bfe0ef", 2, k=2.5) for i in range(6)) + dik(870, 200, 60, 70, "#8a5a36", 2, k=2.5) + agac(150, 300, 250) + agac(1360, 300, 210)
s += dik(0, T, W, H - T, "#d9b27e", c="none", k=0) + cizgi(0, T, W, T, K, 3.5) + "".join(cizgi(0, y, W, y, "#8a6238", 3, op=.55) for y in (440, 580, 750)) + damar(W, 340, 930, 10) + dik(0, H - 46, W, 46, "#000", c="none", k=0, op=.2) + cizgi(0, H - 46, W, H - 46, K, 2.5)
s += tepsi(260, 480) + tepsi(740, 480)
kum = yol("M-104 -196C-70 -262 60 -270 104 -196z", "#e3c07a", k=3.5) + "".join(el(random.Random(i).randint(-76, 76), -200 - random.Random(i + 90).randint(2, 34), 2.6, renk="#b08a48", c="none", k=0) for i in range(40))
s += g(golge(0, 4, 130) + kum + yol("M-116 -200L-104 -10Q-104 0-92 0H92Q104 0 104 -10L116 -200Q78 -178 40 -192T-40 -190T-116 -200z", "#b98a5c", k=4) + yol("M-92 -150Q-70 -80-84 -20M70 -160Q56 -90 82 -30M-20 -140Q0 -90-14 -40", c="#8d6239", k=3), 1180, 560) + surahi(1520, 560, 200, 290, .7)
s += tarti(280, 890, 400)
s += g(termometre(0, 0, 330, .5, don=90, cizgiler=False), 560, 750, 1.4) + g(termometre(0, 0, 330, .5, don=90, cizgiler=False), 575, 860, 1.4) + kronometre(1180, 790, 96, "#4f88c0") + yat(defter(240, 290, kapak="#c0563f"), 1500, 790, 1.12, -8, .66, 140) + yat(kalem(230), 1770, 800, 1.05, -66, .8)
R["P74"] = (W, H, s)
bas(__file__, R)
