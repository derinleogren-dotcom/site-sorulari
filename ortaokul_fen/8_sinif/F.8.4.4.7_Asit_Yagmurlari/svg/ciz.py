import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def P18():
    w, h = 580, 800; L = []
    for k in range(3):
        s = pencere(30, 34, 520, 520, sag=True) + ""; s = dik(0, 0, w, h, "#e3ddf0", c="none", k=0) + s + dik(0, 590, w, 210, "#e9e2d4", c="none", k=0) + cizgi(0, 590, w, 590) + dik(0, 750, w, 50, "#b9ad97", k=3) + isikdemeti([(300, 50), (530, 50), (470, 750), (110, 750)], .25)
        s += sulamakabi(478, 640, .72, 1).replace("NONE", "") if False else ayna(sulamakabi(486, 650, .62), 486)
        s += saksi2(270, 716, 210, 160, "#c96f4a")
        lek = yol("M-34-20q10-14 20-4M34-20q-10-14-20-4", c="none", k=0)
        if k == 0: s += fasulye(270, 558, 470, 5, 104, "#3f9242", damar="#1f5a2b", tohum=3)
        elif k == 1:
            kenar = yol("M0-106C-14-84-52-68-52-34", c="#e8d648", k=17) + yol("M0-106C10-88 34-78 45-58", c="#e8d648", k=13)
            s += fasulye(270, 558, 390, 4, 100, "#55a34c", damar="#2f6a35", tohum=3, ek=kenar)
        else:
            lk = "".join(el(a, b, c, c * .75, "#8a5a2b", "#5f3a18", 1.2) for a, b, c in ((-22, -22, 8), (22, -40, 10), (-14, -62, 8), (12, -76, 6), (28, -14, 6))) + yol("M0-106C-14-84-52-68-52-34M0-106C14-84 52-68 52-34", c="#a8742e", k=9)
            s += fasulye(270, 558, 190, 2, 62, "#dccb52", sap="#a9a84a", damar="#7a6a24", sark=30, tohum=6, ek=lk, sk=8)
        L.append(s)
    return paneller(L, w, h)
R["P18"] = P18()
def tebesir(x, y, don=0):
    d, u = grad("#ffffff", "#d3d8dc"); return g(el(0, 15, 62, 7, "#000", "none", 0, .14) + d + yol("M-56-13H56V13H-56z", u) + el(-56, 0, 6, 13, "#fbfbf9") + el(56, 0, 6, 13, "#e3e7ea"), x, y, 1, don)
def P36():
    W, H = 1510, 860; s = tezgah(W, H, 190, "#e7ebee", "#d8cfe3", 50, "#cbd2d7")
    for i in range(4): s += beher(130 + i * 176, 420, 150, 184, 0)
    for i in range(6): s += tebesir(110 + i * 146, 560 + (i % 2) * 6, [0, -3, 2, 0, 3, -2][i])
    s += sise(860, 440, 124, 300, .8, "#fdf8e4", "#c0392b", etiket="#ffffff") + surahi(1060, 470, 180, 250, .7) + mezur(1340, 450, 74, 330, 0)
    s += pH(230, 710, 1.05) + terazi(640, 780, 270, 86) + gozluk(1130, 720, 1.2) + ""
    return W, H, s
R["P36"] = kirpy(P36(), 70, 860)
def bugday(x, y, d, b=1): return g(yol("M0-15C10-9 10 8 0 15C-10 8-10-9 0-15z", "#dda94e", "#7a5520", 2) + cizgi(0, -11, 0, 11, "#7a5520", 1.8) + yol("M-4-6q-2 6 0 10", c="#fff3cf", k=2), x, y, b, d)
def P41():
    W, H = 1800, 860; s = tezgah(W, H, 150, "#dfe7e4", "#f2e2c8", 50, "#c5cfca")
    for i in range(5): s += petri3(185 + i * 357, 262, 158, 62, 28, agar="#f4fafc")
    # pamuk pedleri
    s += golge(140, 690, 100) + "".join(el(140 + (i % 2) * 3, 676 - i * 22, 92, 34, "#ffffff" if i % 2 == 0 else "#f6f8f9", "#a9b8c2", 2.5) for i in range(8)) + "".join(el(140 + a, 522 + b, 5, 2.5, "#dfe6ea", "none", 0) for a, b in ((-40, -4), (-10, 8), (24, -6), (50, 6), (0, -12)))
    r = random.Random(2)
    s += kagittorba(380, 660, 160, 180, "#cfa673", dolgu="#dda94e", ic="".join(bugday(r.randint(-54, 54), -186 - r.randint(0, 14), r.randint(0, 180), .9) for _ in range(12)))
    s += "".join(bugday(x, y, d, 1.15) for x, y, d in ((300, 700, 30), (340, 726, 80), (392, 704, 140), (440, 730, 20), (478, 700, 100), (505, 726, 60), (360, 760, 10), (424, 768, 75)))
    s += sise(620, 690, 120, 290, .8, "#fdf8e4", "#4a5560", etiket="#ffffff") + surahi(830, 690, 180, 250, .7, "#8fcdf0") + mezur(1040, 690, 70, 300, 0) + damlalik(1150, 690, 1.15)
    s += pH(1360, 560, 1.0) + bantrulo(1660, 590, 84, "#ecdcae") + kalem(1420, 730, 1.35, -6, "#2f3b4a") + dik(0, 0, 0, 0)
    return W, H, s
R["P41"] = kirpy(P41(), 60, 860)
def P43():
    W, H = 1840, 900; s = gok(W, H, 740, "#a9d4ee", "#e9f4fa", "#9cbf78") + bulut(250, 110, .9) + bulut(1010, 84, .7)
    s += dik(0, 780, W, 120, "#b9b1a0", c="none", k=0) + cizgi(0, 780, W, 780, K, 2, op=.5)
    # bant altlığı (kömür)
    r = random.Random(3)
    s += yol("M-10 780C30 720 60 690 110 682C160 690 200 730 226 780z", "#2b2e33") + "".join(cokgen([(a - 9, b + 6), (a - 3, b - 8), (a + 9, b - 4), (a + 8, b + 7)], r.choice(["#3c4148", "#1c1e22", "#50565e"]), "#0f1012", 1.5) for a, b in ((30, 756), (60, 726), (92, 704), (120, 700), (150, 722), (110, 742), (72, 762), (150, 762), (190, 764), (112, 768)))
    a0, b0, a1, b1 = 120, 676, 440, 430
    s += "".join(cizgi(a0 + (a1 - a0) * t, b0 + (b1 - b0) * t + 14, a0 + (a1 - a0) * t, 780, "#5b6770", 10) for t in (.35, .68, .97)) + cizgi(a0, b0, a1, b1, K, 34) + cizgi(a0, b0, a1, b1, "#6b7782", 27) + "".join(el(a0 + (a1 - a0) * t, b0 + (b1 - b0) * t, 7, renk="#dfe5e9", k=2) for t in (.05, .2, .35, .5, .65, .8, .95))
    for i in range(20):
        t = .03 + i * .047; x, y = a0 + (a1 - a0) * t - 10, b0 + (b1 - b0) * t - 22; s += cokgen([(x - 13, y + 8), (x - 7, y - 10), (x + 8, y - 12), (x + 14, y + 2), (x + 5, y + 11)], ["#2b2e33", "#3c4148", "#1c1e22"][i % 3], "#0f1012", 2)
    # kazan binası
    d, u = grad("#d8a285", "#b9775a", "x", "#c98a6c"); s += d + dik(410, 330, 330, 450, u, 0, k=4) + dik(396, 306, 358, 30, "#7b8791", 3, k=4) + dik(440, 250, 120, 58, "#aab4bc", 2, k=3.5) + dik(596, 270, 100, 38, "#aab4bc", 2, k=3.5) + "".join(dik(610 + (i % 2) * 58, 400 + (i // 2) * 74, 38, 50, "#cfe6f2", 2) for i in range(6)) + dik(404, 384, 60, 74, "#4a5560", 3) + cizgi(410, 380, 590, 380, "#000", 2, op=0)
    s += dik(450, 560, 130, 220, "#6b7782", 6, k=4) + dik(468, 640, 94, 92, "#2b1a14", 8, k=3.5) + "".join(alev(x, 728, q, False) for x, q in ((488, 58), (515, 78), (542, 60)))
    # kanal: kazandan kuleye (alttan giriş)
    s += dik(736, 630, 150, 74, "#8b98a4", 0, k=4) + dik(748, 622, 16, 90, "#aab4bc", 2) + ok(772, 667, 850, 667, "#3c4148", 10)
    # arıtma kulesi (kesit)
    x0, x1, y0, y1 = 880, 1160, 190, 700
    s += "".join(cizgi(x, 690, x, 780, "#5b6770", 13) for x in (900, 1140)) + yol(f"M{x0} {y1-60}V{y0+50}Q{x0} {y0} {x0+60} {y0-10}H{x1-60}Q{x1} {y0} {x1} {y0+50}V{y1-60}L1064 740H976z", "#cfd8df", k=5)
    s += f'<linearGradient id="gz" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#f4f8fa"/><stop offset=".45" stop-color="#d9dfe3"/><stop offset="1" stop-color="#7d868e"/></linearGradient>' + yol(f"M{x0+18} {y1-68}V{y0+54}Q{x0+18} {y0+18} {x0+64} {y0+10}H{x1-64}Q{x1-18} {y0+18} {x1-18} {y0+54}V{y1-68}L1054 728H986z", "url(#gz)", k=3)
    for x, y, b in ((930, 640, 1.0), (1010, 610, 1.15), (1096, 634, 1.0), (960, 548, .85), (1060, 530, .85), (1020, 468, .6), (930, 470, .55), (1104, 478, .55)): s += g(yol("M-34 14C-52 10-48-16-26-16C-20-38 14-38 20-18C42-20 48 10 28 14z", "#6b747c", "#4a5259", 2.5), x, y, b, 0, .82)
    s += dik(862, 284, 280, 20, "#5a9bb8", 6) + dik(862, 284, 20, 330, "#5a9bb8", 5).replace("NONE", "") * 0
    for x in (940, 1020, 1100):
        s += cokgen([(x - 9, 304), (x + 9, 304), (x + 18, 326), (x - 18, 326)], "#4a5560") + cokgen([(x - 14, 328), (x + 14, 328), (x + 48, 520), (x - 48, 520)], "#ffffff", "none", 0, .5) + "".join(cizgi(x + v * 14, 336 + j * 34 + (v % 2) * 12, x + v * 18.5, 354 + j * 34 + (v % 2) * 12, "#ffffff", 5) + el(x + v * 17, 362 + j * 34 + (v % 2) * 12, 3.6, 4.6, "#fff", "#9fb0bb", 1.2) for v in (-1.6, -.6, .4, 1.4) for j in range(5))
    # kireçli su tankı ve borusu
    s += yol("M824 420V294H870", c=K, k=20) + yol("M824 420V294H872", c="#5a9bb8", k=13) + dik(778, 410, 88, 130, "#f3f7f9", 10, k=4) + dik(784, 450, 76, 84, "#ffffff", 6, "#c3cdd4", 2) + "".join(cizgi(q, 540, q, 622, "#5b6770", 8) for q in (792, 852)) + dik(784, 444, 76, 8, "#e3eaee", 3, "#c3cdd4", 1.5)
    # temiz gaz kanalı ve baca
    s += yol("M1090 196V150Q1090 120 1120 120H1300Q1330 120 1330 150V330H1442", c=K, k=58).replace('stroke-linecap="round"', 'stroke-linecap="butt"') + yol("M1090 200V150Q1090 120 1120 120H1300Q1330 120 1330 150V330H1442", c="#aab4bc", k=50).replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    s += yol("M1424 780L1448 170H1552L1576 780z", "#e4e0d8", k=4.5) + yol("M1446.500 210H1553.500L1557 290H1443.400z", "#cf4d3f", k=3) + yol("M1439 400H1561L1564.300 480H1436z", "#cf4d3f", k=3) + dik(1440, 156, 120, 18, "#8b98a4", 4, k=3.5)
    s += yol("M1484 154C1466 116 1486 96 1478 70C1470 44 1492 30 1510 40C1524 20 1560 24 1562 46C1590 44 1600 72 1574 80C1560 84 1552 74 1540 86C1520 104 1532 128 1518 154z", "#ffffff", "#a9b8c2", 3, .94) + yol("M1602 60q22-14 40 0q18-4 20 12q-20 12-40 6q-20 2-20-18z", "#fff", "#a9b8c2", 2.5, .85)
    # beyaz toz bandı ve yığın
    s += cizgi(1000, 806, 1330, 806, K, 32) + cizgi(1000, 806, 1330, 806, "#6b7782", 25) + "".join(el(1010 + i * 51, 806, 7, renk="#dfe5e9", k=2) for i in range(7)) + yol("M976 740H1064V764H976z", "#8b98a4", k=3) + "".join(el(1020 + a, 772 + b, 4, 3, "#fff", "#a9b8c2", 1.2) for a, b in ((-20, 0), (-4, 6), (12, 0), (24, 6), (0, -4)))
    s += "".join(yol(f"M{1000+i*46} 790q22-26 46 0z", "#ffffff", "#a9b8c2", 2.5) for i in range(7)) + yol("M1300 872C1350 812 1380 760 1420 752C1450 746 1470 764 1492 786C1530 812 1560 850 1590 872z", "#ffffff", "#8b98a4", 3.5) + yol("M1360 840q30-30 56-50M1440 780q30 20 50 50M1400 850q20-14 30-30", c="#cfd8de", k=4) + "".join(el(x, y, 4, 3, "#dfe6ea", "none", 0) for x, y in ((1420, 800), (1460, 840), (1390, 860), (1510, 850), (1440, 820)))
    return W, H, s + agac(1700, 790, 190) + agac(1790, 800, 150, "#6aa65a")
R["P43"] = P43()
if __name__ == "__main__": bas(__file__, R)
