"""FB.5.1.3 Ay'ın evreleri: P34 P35 P45 P46 P48"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gokcisim import *
R = {}
def evre(x, y, r, a, yon="sag"):
    """a: aydınlık oranı; yon: aydınlık kenar (büyürken sağ)."""
    return ay(x, y, r, 9, 5, hac=0, k=2) + (yarimgolge(x, y, r, a, "sol" if yon == "sol" else "sag", .9, 1.2) if a < 1 else "")
def p34():
    w, h = 580, 560; T = lambda c, m: dik(0, 0, w, h, c, c="none", k=0) + dik(0, 440, w, 120, m, c="none", k=0) + cizgi(0, 440, w, 440) + cizgi(0, 466, w, 466, "#000", 2, op=.12)
    # K: masada ayakta duran afiş
    a = T("#eaf1f5", "#c99a6b") + golge(290, 494, 280) + yol("M60 160L18 492H34L74 190z", "#a9854f") + yol("M520 160L562 492H546L506 190z", "#a9854f") + dik(24, 110, 532, 372, "#cfa66c", 5) + dik(38, 124, 504, 344, "#27365c", 3)
    for i, (f, yn) in enumerate([(.0, "sag"), (.22, "sag"), (.5, "sag"), (.78, "sag"), (1, "sag"), (.78, "sol"), (.5, "sol"), (.22, "sol")]):
        x = 74 + i * 61.8; a += dik(x - 28, 262, 56, 68, "#f4f1e6", 3, k=2) + dik(x - 25, 265, 50, 62, "#131b30", 2, "none", 0) + evre(x, 296, 21, max(f, .0001), yn)
    a += yildizlar(1, 1, 0) + "".join(el(b, c, 3, renk="#ffe28a", c="none", k=0) for b, c in ((80, 170), (160, 210), (250, 160), (340, 205), (430, 165), (505, 215), (110, 400), (210, 430), (320, 390), (420, 425), (500, 385))) + dik(190, 180 - 38, 200, 12, "#fff", 6, "none", 0, .0)
    # L: hareketli düzenek
    b = T("#f5efe3", "#dfe5e8") + golge(290, 508, 290) + dik(20, 470, 540, 34, "#b9824f", 4) + cizgi(32, 486, 548, 486, "#8f6035", 2) + lamba(92, 470, 168, 36)
    b += el(330, 470, 96, 11, "#d9a56c") + okulkuresi(330, 466, 62, 20, 16, boy=1.42, isik="sol")
    b += dik(330, 442, 186, 12, "#e8d2a0", 6) + el(330, 448, 10, renk="#c0563f") + dik(498, 356, 9, 96, "#e8d2a0", 3) + el(502, 322, 40, renk="#ffffff") + yarimgolge(502, 322, 40, .5, "sol", .72, 2) + el(502, 322, 40, renk="none")
    # M: duvar takvimi (masanın üstündeki panoda)
    c = T("#eef3ea", "#a8713f") + golge(290, 494, 230) + yol("M150 440L120 492H140L176 440z", "#6b7782") + yol("M430 440L460 492H440L404 440z", "#6b7782") + dik(86, 56, 408, 408, "#ffffff", 6) + dik(86, 56, 408, 78, "#c0563f", 6) + "".join(el(120 + 34 * i, 56, 7, 15, "none", "#56616c", 5) for i in range(11))
    c += "".join(dik(104 + 53.5 * i, 150 + 58 * j, 51, 55, "#fbfcfd" if i < 5 else "#fbeeea", 2, "#9aa6b0", 2) for j in range(5) for i in range(7))
    for (i, j, f, yn) in ((2, 0, .22, "sag"), (4, 1, .5, "sag"), (3, 2, 1, "sag"), (5, 3, .5, "sol")): c += evre(104 + 53.5 * i + 25.5, 150 + 58 * j + 27.5, 20, f, yn)
    return paneller([a, b, c], w, h)
R["P34"] = p34()
def tabak(x, y, r=218):
    d, u = kureg("#3f62ad", "#274683", "#1a315f"); return d + el(x + 8, y + 14, r, renk="#000", c="none", k=0, op=.2) + el(x, y, r, renk="#2d4f93", k=4) + el(x, y, r * .97, renk="none", c="#6f8fcf", k=3) + el(x, y, r * .74, renk=u, c="#1a315f", k=3) + yol(f"M{x-r*.78} {y-r*.36}A{r*.86} {r*.86} 0 0 1 {x-r*.3} {y-r*.8}", c="#a9c0ec", k=8, op=.75)
def p35():
    W, H, y = 1650, 690, 276; q = random.Random(4); s = dik(0, 0, W, H, "#f3e7d3", c="none", k=0) + "".join(dik(0, 60 * i, W, 26, "#e9d6b6", c="none", k=0, op=.7) for i in range(12)) + "".join(dik(60 * i, 0, 26, H, "#e3cba4", c="none", k=0, op=.4) for i in range(28))
    X = (275, 825, 1375); s += "".join(tabak(a, y) for a in X)
    d, u = kureg("#ffe09a", "#e9ad4c", "#c07f2a"); s += d + el(X[0], y, 142, renk=u, k=4) + "".join(yol(f"M{X[0]+a} {y+b}q30-14 60 0", c="#a86a20", k=6, op=.75) for a, b in ((-90, -52), (-20, -84), (34, -40), (-60, 10), (12, 28), (-100, 58), (-24, 84), (52, 74)))
    s += "".join(el(X[0] + m * math.cos(t), y + m * math.sin(t), 5, 3.4, "#fdf3d8", "#a87a35", 1.4) for t, m in [(q.uniform(0, 6.28), 122 * math.sqrt(q.random())) for _ in range(38)]) + yol(f"M{X[0]-112} {y-52}A124 124 0 0 1 {X[0]-48} {y-112}", c="#fff3cc", k=8, op=.8)
    # muz: ince hilal (içbükey yanı solda; aydınlık kenar sağda)
    x = X[1]; m = f"M{x-34} {y-148}C{x+70} {y-130} {x+112} {y-50} {x+100} {y+22}C{x+88} {y+92} {x+20} {y+142} {x-58} {y+146}C{x+2} {y+110} {x+44} {y+62} {x+46} {y+6}C{x+48} {y-52} {x+18} {y-100} {x-34} {y-148}z"
    s += yol(m, "#000", "none", 0, .2, 'transform="translate(8,12)"') + yol(m, "#ffd73e", K, 4) + yol(f"M{x-10} {y-134}C{x+72} {y-104} {x+92} {y-40} {x+80} {y+18}C{x+68} {y+80} {x+16} {y+122} {x-34} {y+138}", c="#d9a514", k=5) + yol(f"M{x+22} {y-92}C{x+56} {y-52} {x+62} {y+10} {x+42} {y+58}", c="#fff2a6", k=6, op=.9)
    s += yol(f"M{x-34} {y-148}l-16-14l12-10l18 18z", "#8a6a2c") + yol(f"M{x-58} {y+146}l-14 4l2-12z", "#5b4427") + "".join(yol(f"M{x+a} {y+b}l{c} {d_}", c="#8a6a2c", k=4) for a, b, c, d_ in ((66, -30, 2, 10), (72, 24, -2, 9), (48, 74, -5, 7)))
    # yarım portakal dilimi: kesik kenar solda, yuvarlak sağda
    x = X[2] - 62; r = 142; s += yol(f"M{x+8} {y-r+12}A{r} {r} 0 0 1 {x+8} {y+r+12}z", "#000", "none", 0, .2) + yol(f"M{x} {y-r}A{r} {r} 0 0 1 {x} {y+r}z", "#f58a1f", K, 4) + yol(f"M{x} {y-r+10}A{r-10} {r-10} 0 0 1 {x} {y+r-10}z", "#fff1d6", "none", 0)
    for i in range(5):
        a, b = math.radians(-90 + 36 * i + 3), math.radians(-90 + 36 * i + 33); R1 = r - 20; c = math.radians(-90 + 36 * i + 18); px, py = x + 12 * math.cos(c) + 3, y + 12 * math.sin(c)
        s += yol(f"M{px:.1f} {py:.1f}L{x+4+R1*math.cos(a):.1f} {y+R1*math.sin(a):.1f}A{R1} {R1} 0 0 1 {x+4+R1*math.cos(b):.1f} {y+R1*math.sin(b):.1f}z", "#ffa733", "#e27a12", 2.5) + "".join(cizgi(x + 4 + t * math.cos(c + e), y + t * math.sin(c + e), x + 4 + (t + 16) * math.cos(c + e), y + (t + 16) * math.sin(c + e), "#ffd28a", 4) for t, e in ((50, 0), (78, -.12), (84, .13), (100, .0)))
    s += "".join(isaret(t, a, 604, b=44, renk="#d32f2f") for t, a in zip(("yildiz", "ucgen", "daire"), X))
    return W, H, s
R["P35"] = p35()
def p45():
    W, H = 1750, 820; y = 270; s = duvar(W, H, "#e8edf4") + dik(0, y, W, H - y, "#b98a5a", c="none", k=0) + cizgi(0, y, W, y) + "".join(yol(f"M0 {y+a}H{W}", c="#96693c", k=2.5, op=.7) for a in (70, 160, 280, 420)) + "".join(yol(f"M{a} {b}q70-9 150 0t150 3", c="#a37545", k=2) for a, b in ((60, 380), (520, 330), (900, 500), (1250, 390), (300, 640), (1400, 760), (740, 760)))
    s += dik(0, 0, W, 30, "#d3dbe6", c="none", k=0) + dik(120, 0, 420, 170, "#bfe0f2", 0, "#ffffff", 14) + cizgi(330, 0, 330, 164, "#fff", 10)
    s += lamba(210, 500, 300, 62, False) + yol("M286 490Q420 520 380 420T520 330", c=K, k=6)
    s += okulkuresi(1040, 500, 118, 30, 20, boy=1.42)
    dk, uk = kureg("#ffffff", "#eef1f4", "#a9b6c1"); q = random.Random(3); s += golge(620, 512, 90) + dk + el(620, 424, 88, renk=uk, k=3.5) + "".join(el(round(620 + m * math.cos(t)), round(424 + m * math.sin(t)), 5, renk="none", c="#cdd6dd", k=1.6) for t, m in [(q.uniform(0, 6.28), 80 * math.sqrt(q.random())) for _ in range(46)])
    # siyah kâğıt rulosu
    s += g(dik(6, 20, 400, 86, "#000", 30, "none", 0, .18) + yol("M20 96L-6 130L330 134L372 96z", "#3a3f46") + dik(0, 0, 400, 96, "#23262b", 0) + cizgi(8, 18, 392, 18, "#59606a", 7) + el(400, 48, 22, 48, "#3a3f46") + yol("M400 14A15 34 0 1 1 392 80M400 28A9 21 0 1 1 396 66", c="#8b98a4", k=3), 1270, 396, 1, -5)
    s += defter(110, 590, 250, 170, "#4b7fc0", -7) + kalem(400, 690, 210, -14) + g(makas(0, 0, 1.05), 860, 640, 1, 74)
    s += g(dik(6, 14, 560, 16, "#000", 8, "none", 0, .16) + dik(0, 0, 560, 16, "#ecd09c", 8) + cizgi(16, 5, 540, 5, "#fff", 3, op=.6), 1110, 726, 1, -6)
    return W, H, s
R["P45"] = p45()
def p46():
    W, H, y = 1700, 740, 600; s = masa(W, H, 660, "#dfe5e8", "#f4ecdd") + golge(850, 664, 800)
    s += dik(110, y, 1480, 56, "#c49a63", 5) + yol("M118 " + str(y + 28) + "l12-12 12 12 12-12 12 12" + "l12-12 12 12" * 60, c="#9b7443", k=2.5).replace("\n", "") if False else dik(110, y, 1480, 56, "#c49a63", 5) + yol("M116 632" + "l12-14 12 14" * 61, c="#9b7443", k=2.5) + cizgi(110, 612, 1590, 612, "#9b7443", 2)
    s += golge(850, 664, 0)
    i = yid(); s += f'<radialGradient id="{i}"><stop offset="0" stop-color="#ffe88a" stop-opacity=".75"/><stop offset="1" stop-color="#ffe88a" stop-opacity="0"/></radialGradient>' + el(330, 300, 330, renk=f"url(#{i})", c="none", k=0)
    s += dik(296, 440, 68, 160, "#d9b98a", 3) + cizgi(312, 446, 312, 594, "#b08a55", 2) + cizgi(346, 446, 346, 594, "#b08a55", 2) + dik(284, 424, 92, 24, "#4a5560", 5) + ampul(330, 428, 66, True) + "".join(cizgi(330 + 150 * math.cos(a), 300 + 150 * math.sin(a), 330 + 190 * math.cos(a), 300 + 190 * math.sin(a), "#f5a623", 8) for a in (-1.9, -1.4, -.9, -.45, 0, .42, 2.75, 3.14, 3.6, 4.0))
    s += okulkuresi(870, y, 136, 20, 18, boy=1.4, isik="sol")
    # karton direk + bol yapıştırıcı + top
    s += dik(1264, 390, 72, 212, "#d9b98a", 3) + cizgi(1282, 396, 1282, 590, "#b08a55", 2) + cizgi(1318, 396, 1318, 590, "#b08a55", 2)
    yp = lambda a, b, r, t: yol(f"M{a-r*1.5} {b}Q{a-r*1.6} {b-r*.35} {a-r*1.05} {b-r*.42}Q{a-r*.95} {b-r*.8} {a-r*.6} {b-r*.72}Q{a} {b-r*t} {a+r*.55} {b-r*.76}Q{a+r*.98} {b-r*.84} {a+r*1.05} {b-r*.4}Q{a+r*1.6} {b-r*.4} {a+r*1.5} {b}z", "#fdf6dc", "#b9a878", 3.5) + yol(f"M{a-r*.95} {b-r*.3}q{r*.2} {-r*.18} {r*.5} {-r*.14}M{a+r*.3} {b-r*.46}q{r*.3} {-r*.06} {r*.45} {r*.12}", c="#fff", k=7)
    s += yp(1300, y + 1, 80, .95); r = 96; Y = 300
    s += el(1300, Y, r, renk="#fbfcfd", k=4) + yarimgolge(1300, Y, r, .5, "sol", .72, 4) + el(1300, Y, r, renk="none", k=4) + yp(1300, 412, 46, .9) + yol("M1236 408q-4 40 6 52q10-6 8-50M1346 408q0 26 8 34q8-8 4-34", "#fdf6dc", "#b9a878", 3)
    return W, H, s
R["P46"] = p46()
def p48():
    w, h, r = 560, 520, 116; L = []; Y = 215; X = 412
    for i, dx in enumerate((-.81, -1.62, -2.24)):
        z = dik(0, 0, w, h, "#dfeae4", c="none", k=0) + "".join(cizgi(0, 65 * j, w, 65 * j, "#cbdcd3", 2) for j in range(1, 8)) + "".join(cizgi(70 * j, 0, 70 * j, h, "#cbdcd3", 2) for j in range(1, 8))
        z += el(X + 5, Y + 9, r, renk="#000", c="none", k=0, op=.15) + el(X, Y, r, renk="#ffd93b", k=3.5) + yol(f"M{X+r*.35} {Y-r*.72}Q{X+r*.74} {Y-r*.4} {X+r*.78} {Y}", c="#fff3b0", k=8, op=.9)
        a = X + dx * r; z += yol(f"M{a-17} {Y+r-14}V{Y+r+118}Q{a} {Y+r+134} {a+27} {Y+r+118}V{Y+r-14}z", "#000", "none", 0, .13) + dik(a - 22, Y + r - 20, 44, 146, "#f7f3e6", 6) + cizgi(a - 22, Y + r + 88, a + 22, Y + r + 88, "#c9bfa0", 2.5, "7 6")
        z += el(a + 5, Y + 9, r, renk="#000", c="none", k=0, op=.2) + el(a, Y, r, renk="#23262b", k=3.5) + yol(f"M{a-r*.76} {Y-r*.3}Q{a-r*.62} {Y-r*.66} {a-r*.24} {Y-r*.8}", c="#6b727b", k=7, op=.8)
        L.append(z)
    return paneller(L, w, h)
R["P48"] = p48()
bas(__file__, R)
