import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ek import *
R = {}
# P23: üç beher, önlerinde pH kâğıtları
W, H = 1740, 820; RK = ["#d8302b", "#e4572a", "#ee7f2b", "#f4a52c", "#f6cd36", "#d9d53c", "#8fc643", "#3fa24a", "#2f9a86", "#2d86b4", "#3164b5", "#3f47a6", "#4b3796", "#542a80"]
s = tezgah(W, H, 400, "#e8ecef", "#d6e5df")
s += dik(310, 46, 1120, 92, "#fffdf6", 8) + "".join(dik(334 + i * 77, 60, 70, 38, c, 3, k=2) for i, c in enumerate(RK))
for i, c in enumerate(("#d8342c", "#3fa24a", "#46369a")):
    x = 290 + i * 580
    s += beher(x, 590, 290, 330, .62, "#cfe6f1")
    s += el(x + 6, 700, 170, 14, "#000", "none", 0, .13) + g(dik(-165, -24, 330, 48, "#fbf6e4", 4) + dik(20, -22.5, 143.5, 45, c, 3, k=0, c="none") + dik(-165, -24, 330, 48, "none", 4), x, 690, 1, -2)
s += yat(damlalik(200), 580, 640, 1, -24, .8) + gozluk(1160, 655, 210)
R["P23"] = (W, H, s)
# P26: taze ve kesilmiş süt
def sutbardak(x, y, kesik):
    w, h = 210, 330; a = w / 2; b = a * .82; yb = -h * .8; e = b + (a - b) * .8
    D = f"M{-e+5} {yb}L{-b+5} -12H{b-5}L{e-5} {yb}z"; s = golge(0, 4, 125) + yol(f"M{-a} {-h}L{-b} 0H{b}L{a} {-h}z", "#dcecf5", "none", 0, .5)
    if not kesik: s += yol(D, "#ffffff", "#c9d2d8", 2) + el(0, yb, e - 5, 13, "#ffffff", "#c9d2d8", 2.5)
    else:
        r = random.Random(4); t = yol(D, "#f0eecb", "none", 0)
        for i in range(17):  # serumda yüzen küçük pıhtılar
            x0, y0, q = r.uniform(-b + 14, b - 14), r.uniform(yb + 135, -24), r.uniform(8, 17); t += yol(f"M{x0-q:.0f} {y0:.0f}q{q*.2:.0f}-{q*.8:.0f} {q:.0f}-{q*.6:.0f}t{q:.0f} {q*.5:.0f}q0 {q*.7:.0f}-{q:.0f} {q*.6:.0f}t-{q:.0f}-{q*.5:.0f}z", "#fffef8", "#d3cda6", 2)
        t += yol(f"M{-a} {yb-20}V{yb+96}q18 26 38 4t34 14t36 -16t34 18t32 -12t40 6V{yb-20}z", "#fffdf3", "#d3cda6", 3)
        t += "".join(yol(f"M{r.uniform(-e+8, e-34):.0f} {yb+r.uniform(22, 88):.0f}q8 9 17 1t14 -3", c="#d3cda6", k=2.5) for _ in range(15))
        s += kirpyol(t, D) + yol(f"M{-e+5} {yb+6}q6 -22 24 -13q12 -18 32 -5q14 -15 32 -2q16 -14 32 0q18 -12 30 3q22 -9 {2*e-160:.0f} 17q-{e-5:.0f} 22 -{2*e-10:.0f} 0z", "#fff9e2", "#c9bf90", 3)
    return g(s + yol(f"M{-a} {-h}L{-b} 0H{b}L{a} {-h}", k=4.5) + el(0, -h, a, 14, "none", K, 3.5) + cizgi(-a + 20, -h + 30, -a + 26, -h * .5, "#fff", 8, op=.8), x, y)
w, h = 850, 640
sis = "M-72 0Q-80 0-80 -14V-190C-80 -245-40 -262-36 -318V-346H36V-318C40 -262 80 -245 80 -190V-14Q80 0 72 0z"
p1 = tezgah(w, h, 430, "#c9d6dc", "#e9dcc6") + dik(500, 20, 330, 412, "#f4f7f9", 16, k=4) + cizgi(500, 160, 830, 160, K, 4) + dik(524, 60, 14, 76, "#8b98a4", 6) + dik(524, 190, 14, 130, "#8b98a4", 6) + cizgi(810, 40, 810, 140, "#fff", 8)
p1 += g(golge(0, 4, 92) + yol(sis, "#dcecf5", k=4) + kirpyol(dik(-90, -170, 180, 170, "#fff", c="none", k=0) + cizgi(-90, -170, 90, -170, "#c9d2d8", 3), sis) + yol(sis, k=4) + dik(-42, -352, 84, 18, "#eaf3f8", 6) + cizgi(-60, -180, -60, -30, "#d6e2e9", 9), 190, 560) + el(262, 586, 40, 15, "#4a90c2", K, 3) + el(262, 581, 40, 15, "#6fb1dd", K, 3) + sutbardak(450, 570, 0)
p2 = tezgah(w, h, 430, "#c9d6dc", "#e9dcc6") + pencere(470, 60, 310, 290, gok(310, 290, 215, "#7cc3ef", "#e9f7fd") + gunes(205, 88, 46) + agac(66, 270, 170)) + cokgen([(470, 432), (770, 432), (640, 594), (250, 594)], "#fff2b0", "none", 0, .55) + sutbardak(330, 570, 1)
R["P26"] = paneller([p1, p2], w, h)
# P39: oto tamirhanesi tezgâhı
W, H = 1740, 860; s = tezgah(W, H, 520, "#b98556", "#c3cdd3") + damar(W, 530, 810, 8)
s += dik(60, 36, 1620, 190, "#dfe4e7", 6, k=3) + "".join(el(90 + i * 45, 58 + j * 36, 3.5, renk="#9aa6ae", c="none", k=0) for i in range(35) for j in range(5))
def anahtar(x, y, L, don=0): return g(yol(f"M-11 0V{L}C-34 {L+8}-34 {L+46}-12 {L+58}V{L+32}H12V{L+58}C34 {L+46} 34 {L+8} 11 {L}V0C34 -8 34 -46 12 -58V-32H-12V-58C-34 -46-34 -8-11 0z", "#8c98a2"), x, y, .72, don)
s += "".join(anahtar(200 + i * 95, 96, 95 - i * 14) for i in range(4)) + "".join(g(dik(-13, 0, 26, 62, c, 7) + dik(-5, 62, 10, 70, "#aab4bc", 2), x, 66) for x, c in ((700, "#d4553f"), (770, "#e8a22b"), (840, "#3f7fb0")))
s += g(yol("M-9 0L-15 130H15L9 0z", "#a8744a") + yol("M-54 -26H36Q58 -24 66 6Q44 -8 20 2H-54z", "#6b7782"), 1010, 88) + g(el(0, 0, 66, renk="#3b4654", k=4) + el(0, 0, 40, renk="#aab4bc", k=3) + "".join(el(24 * math.cos(a), 24 * math.sin(a), 5, renk="#5b6670", k=1.5) for a in (i * 1.2566 for i in range(5))) + el(0, 0, 10, renk="#5b6670", k=2), 1580, 130) + yol("M1180 70V130C1180 210 1290 210 1290 130V96C1290 60 1350 60 1350 96V200", c=K, k=15) + yol("M1180 70V130C1180 210 1290 210 1290 130V96C1290 60 1350 60 1350 96V200", c="#c0392b", k=9)
aku = golge(20, 4, 215) + dik(-190, -250, 380, 250, "#2f3b46", 8, k=4) + cokgen([(190, -8), (238, -44), (238, -288), (190, -250)], "#1f2830", K, 4) + cokgen([(-190, -250), (-142, -292), (238, -292), (190, -250)], "#465360", K, 4) + "".join(el(-90 + i * 52, -272, 17, 7, "#8b98a4", K, 2.5) for i in range(5))
aku += dik(-160, -312, 40, 44, "#aab4bc", 5) + dik(-168, -326, 56, 20, "#d4553f", 5) + dik(166, -312, 40, 44, "#aab4bc", 5) + dik(158, -326, 56, 20, "#1f2830", 5) + dik(-160, -210, 320, 170, "#f3d77a", 8) + tehlike(0, -125, 76, korozif()) + "".join(cizgi(-178 + i * 356, -230, -178 + i * 356, -20, "#5b6670", 4) for i in (0, 1))
s += g(aku, 270, 700)
kop = lambda x, y, r: el(x, y, r, renk="#ffffff", c="#5f9dc0", k=3) + el(x - r * .35, y - r * .35, r * .22, renk="#cfe9f6", c="none", k=0)
sam = golge(0, 4, 112) + yol("M-100 -14Q-100 0-84 0H84Q100 0 100 -14V-240C100 -300 46 -300 42 -330H-42C-46 -300-100 -300-100 -240z", "#e07b39", k=4) + dik(-46, -372, 92, 46, "#fdfdfd", 6) + dik(-22, -396, 44, 28, "#fdfdfd", 5) + dik(-100, -226, 200, 170, "#fff7e8", 4) + "".join(kop(a, b, r) for a, b, r in ((-44, -112, 24), (0, -104, 30), (46, -114, 24), (-24, -148, 24), (24, -152, 26), (0, -186, 15), (54, -176, 9), (-58, -168, 8))) + cizgi(-80, -262, -80, -238, "#fff", 8, op=.7)
s += g(sam, 870, 700)
bid = golge(0, 4, 160) + yol("M-140 -18Q-140 0-120 0H120Q140 0 140 -18V-230Q140 -262 104 -270L20 -300H-60Q-140 -290-140 -230z", "#e6f2f8", k=4) + yol("M-134 -190V-18Q-134 -6-120 -6H120Q134 -6 134 -18V-190z", "#aedbf2", "none", 0, .9) + cizgi(-134, -190, 134, -190, "#fff", 4) + dik(-58, -334, 76, 40, "#2f78b7", 6) + yol("M44 -232Q100 -240 104 -190T96 -110Q60 -100 56 -150T44 -232z", "#c3cdd3", k=4) + dik(-118, -172, 146, 140, "#ffffff", 6) + damla(-45, -98, 92, "#5fb4e6", K, 3) + cizgi(-122, -226, -122, -206, "#fff", 8)
s += g(bid, 1450, 700) + phmetre(585, 705, 1.05)
R["P39"] = (W, H, s)
# P51: limon suyu deneyi
W, H = 1900, 1000; s = tezgah(W, H, 250, "#eef1f3", "#c8dbe6")
s += piset(150, 480, 300) + mezur(330, 480, 72, 370, 0) + g(sise(0, 0, 130, 300, .72, "#f5e58a", "#4f9a4b", etiket="#fffdf0") + limon(0, -112, 24), 520, 480) + limon(625, 462, 34) + limon(690, 474, 30, 24) + surahi(860, 480, 190, 290, .75)
s += "".join(beher(1130 + i * 164, 480 , 140, 175, 0) for i in range(5))
s += phmetre(170, 740, 1.5) + yat(damlalik(230), 610, 720, 1.1, -20, .8) + yat(defter(250, 300), 960, 730, 1.15, 8, .66, 150) + yat(kalem(230), 1230, 760, 1.1, -62, .75) + gozluk(1570, 760, 380)
R["P51"] = (W, H, s)
bas(__file__, R)
