import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
R = {}
# P05 — üç tüp, ahşap tüplük
def _p05():
    W, H, y = 1620, 860, 800; X = [270, 810, 1350]; s = masa(W, H, 770, "#e3e7ea", "#eaf1ee")
    s += dik(30, y + 2, 1560, 12, "#000", 6, "none", 0, .14) + dik(60, 240, 30, 560, "#c08a57") + dik(1530, 240, 30, 560, "#c08a57") + dik(40, y - 26, 1540, 28, "#c08a57", 4)
    tane = "".join(g(dik(-6, -6, 12, 12, "#fff", 2, "#9aa8b3", 1.8), a, b, 1, c) for a, b, c in ((-34, -44, 10), (-18, -30, 40), (0, -20, 5), (18, -30, 60), (34, -46, 20), (-10, -48, 70), (10, -50, 30), (24, -58, 15), (-26, -60, 50), (0, -66, 25), (-40, -66, 5), (40, -68, 45)))
    ic1 = yol("M-56-60Q-40-74 0-72T56-60A57 57 0 0 1-56-60z", "#eef3f6", "#9aa8b3", 2) + tane + pamuk(0, -118, 104, 62) + civi(0, -142, 330, 4, w=22)
    ic2 = dik(-57, -470, 114, 46, "#f0c93a", c="none", k=0, op=.92) + el(0, -470, 57, 10, "#f7dc6a", "#b8921c", 2) + yol("M-57-424q57 14 114 0", c="#b8921c", k=2) + civi(0, -10, 330, 4, w=22)
    ic3 = civi(0, -10, 330, 4, w=22)
    s += tup(X[0], y - 22, 122, 640, 0, ic=ic1) + tup(X[1], y - 22, 122, 640, .672, SU, ic2) + tup(X[2], y - 22, 122, 640, .27, SU, ic3)
    for i in (0, 1): s += tipa(X[i], y - 22 - 600, 116, 84)
    return W, H, s + dik(50, 236, 1520, 34, "#d3a070", 6) + yol("M90 252q200-8 420 2t500-4t480 4", c="#b07c49", k=2)
R["P05"] = _p05()
# P06 — yanan mum, yakın
def _p06():
    W, H = 1600, 900
    s = dik(0, 0, W, H, "#3d5063", c="none", k=0) + '<radialGradient id="isik"><stop offset="0" stop-color="#ffdf8a" stop-opacity=".85"/><stop offset=".45" stop-color="#ffdf8a" stop-opacity=".32"/><stop offset="1" stop-color="#ffdf8a" stop-opacity="0"/></radialGradient>' + el(800, 230, 720, 560, "url(#isik)", "none", 0) + dik(0, 730, W, 170, "#7d5436", c="none", k=0) + cizgi(0, 730, W, 730, K, 3)
    s += yol("M806 86C780 66 826 48 800 26S812 6 804-6", c="#cfd6db", k=9, op=.75) + yol("M820 78C846 58 812 40 836 14", c="#cfd6db", k=6, op=.55)
    s += golge(800, 842, 440, .3) + yol("M1160 742C1240 660 1370 690 1350 770C1336 830 1230 830 1140 790", "none", K, 34) + yol("M1160 742C1240 660 1370 690 1350 770C1336 830 1230 830 1140 790", "none", "#c79a3c", 26)
    s += yol("M390 730C420 810 560 846 800 846S1180 810 1210 730z", "#b98a2e") + el(800, 730, 410, 62, "#d9b25a") + el(800, 734, 330, 44, "#c39a3f", "#8f6a1f", 2) + yol("M470 716Q560 690 690 686", c="#fff3c4", k=6, op=.7)
    d2, u2 = grad("#e9dcc0", "#d9c8a4", "x", "#fffaf0"); s += d2 + yol("M668 330V726Q800 766 932 726V330z", u2, k=4)
    s += yol("M650 742C600 736 560 756 590 772C640 794 700 790 760 786C830 796 930 790 990 770C1020 752 980 736 944 742C940 720 900 724 880 736C820 752 740 752 700 736C684 722 656 724 650 742z", "#fbf4e2") + yol("M610 762Q660 774 720 770M880 774Q940 772 974 760", c="#d9c8a4", k=4)
    def damla(x, y0, y1, w): return yol(f"M{x-w} {y0}C{x-w*.6} {y0+40} {x-w*.7} {y1-60} {x-w*.9} {y1-24}A{w*.9} {w} 0 0 0 {x+w*.9} {y1-24}C{x+w*.7} {y1-60} {x+w*.6} {y0+40} {x+w} {y0}z", "#fffdf6", "#b9a67c", 3) + cizgi(x - w * .3, y0 + 30, x - w * .3, y1 - 34, "#ffffff", 5)
    s += damla(710, 336, 600, 17) + damla(765, 352, 470, 14) + damla(884, 340, 742, 18) + damla(838, 352, 540, 13)
    s += el(800, 330, 132, 34, "#fbf4e2", k=4) + el(800, 334, 104, 23, "#f1d489", "#c49a45", 3) + yol("M724 330Q760 318 800 320", c="#fff", k=6, op=.9)
    s += yol("M800 336C796 310 806 296 802 268", c="#22262b", k=10)
    d3, u3 = grad("#ffb52e", "#ff8a1f"); s += d3 + yol("M804 92C830 150 872 200 862 250C854 290 824 300 802 300S748 290 742 250C734 200 786 160 804 92z", u3, "#e07b1a", 3) + yol("M804 160C820 200 840 224 834 254C828 282 814 286 802 286S774 280 772 254C770 224 796 204 804 160z", "#ffef9c", "none", 0) + yol("M790 286q12-22 24 0q-12 10-24 0", "#5b8fe0", "none", 0, .7)
    s += yol("M801 296C799 284 804 276 802 262", c="#22262b", k=8)
    return W, H, s + kibrit_kutusu(240, 800, 1.1) + g(dik(0, -6, 170, 12, "#e4c08a", 2, k=2) + el(-4, 0, 13, 10, "#b9302a"), 330, 866, 1, -6)
R["P06"] = _p06()
# P09 — sirke + karbonat
def _p09(son):
    s = masa(780, 800, 700, "#4a5560", "#e9eef2"); y = 760; my = y - 400 - 8
    if not son: return s + erlen(390, y, 340, 400, .38, SU, "", 96) + balon_sonuk(390, my, 34, toz=True, o=1.5)
    ic = kabar(-135, -90, 135, -20, 34, 4, (5, 12)) + kopuk(-112, 112, -96, 26, 64, 2, (9, 18)) + kopuk(-76, 76, -122, 40, 46, 5, (9, 18)) + kopuk(-46, 46, -160, 40, 22, 7, (8, 15))
    return s + erlen(390, y, 340, 400, .38, "#dcecf2", ic, 96) + balon_sisik(390, my, 124, 52)
R["P09"] = paneller([_p09(0), _p09(1)], 780, 800)
# P25 — kireç suyu
def _p25(son):
    W, H, y = 780, 760, 720; s = masa(W, H, 660, "#c99a6b", "#b4d0dc") + golge(390, y + 3, 330)
    s += dik(90, 330, 26, 390, "#c08a57") + dik(664, 330, 26, 390, "#c08a57") + dik(70, y - 24, 640, 26, "#c08a57", 4)
    s += tup(200, y - 22, 80, 440, 0) + tup(580, y - 22, 80, 440, 0)
    ic = yol("M396 640L418 130L560-20", c=K, k=26) + yol("M396 640L418 130L560-20", c="#f2a33a", k=19) + yol("M392 600L412 150", c="#ffe0ac", k=4) + "".join(yol(f"M{406} {190-i*13}h22", c="#b06a12", k=3) for i in range(4))
    t = tup(390, y - 22, 140, 540, .62, "#cfe8f4" if not son else "#fbfcfb")
    if son: ic += yol(f"M323 365V{y-92}A67 67 0 0 0 457 {y-92}V365z", "#f7f9f8", "none", 0, .8) + kabarcik(366, 385, 440, 640, 15, 3, (6, 12), "#8fa3ae") + kopuk(338, 442, 364, 8, 12, 2, (6, 11))
    return s + t + ic + cizgi(330, 190, 330, 600, "#fff", 7, op=.6) + dik(80, 322, 620, 32, "#d3a070", 6)
R["P25"] = paneller([_p25(0), _p25(1)], 780, 760)
# P36 — malzemeler (hafif üstten)
def _p36():
    W, H = 1800, 900; s = masa(W, H, 250, "#dfe5e6", "#c9dbe3")
    s += golge(330, 565, 260) + tupluk(330, 560, 4, 115, 200)
    for i in range(4): s += tup(330 + (i - 1.5) * 115, 545, 66, 350, 0)
    s += tupluk_on(330, 560, 4, 115, 200)
    s += beher(790, 560, 250, 300, .66, SU) + etiketli_sise(1080, 555, 124, 350, .7, "#f0c93a", "#4f7d3a", "zeytin")
    s += beher(1370, 545, 170, 200, .6, SU) + yigin(1545, 548, 130, 34, "#ffffff", "#a9b6c0", 22, 3, True)
    for i in range(4): s += civi(330 + i * 78, 835, 235, -34, w=17)
    s += tabak(870, 735, 330, "#7fb0c4", yigin(870, 752, 200, 56, "#ffffff", "#b5c0c9", 34, 5, True))
    s += golge(1225, 780, 90) + pamuk(1225, 730, 210, 120, 3)
    s += tipa(1450, 790, 74, 66) + tipa(1560, 730, 74, 66) + tipa(1660, 800, 74, 66)
    return W, H, s
R["P36"] = _p36()
# P38 — kibrit
def _kap(ic): return dik(0, 0, 580, 620, "#eef4f7", c="none", k=0) + golge(290, 545, 230) + tabak(290, 470, 500, "#f7f9fa", ic, .24)
def _p38a(): return _kap(g(dik(-150, -9, 300, 18, "#e6c48f", 2) + cizgi(-140, -2, 140, -3, "#c79c5f", 2) + yol("M118-10C140-26 178-20 178 0S140 26 118 10z", "#cf3027") + el(150, -7, 10, 4, "#f08a80", "none", 0), 290, 465, 1, -14))
def _p38b():
    s = _kap("") + "".join(el(388, 200, a, a, "#ffe58a", "none", 0, .16) for a in (90, 125, 160))
    s += yol("M398 78C376 58 416 40 392 14", c="#aeb8bf", k=8, op=.8)
    s += g(dik(-150, -9, 285, 18, "#e6c48f", 2) + yol("M70-9H135V9H78q-16-8-8-18z", "#3a302b", "none", 0) + el(146, 0, 24, 14, "#2c2523"), 262, 318, 1, -32)
    s += yol("M392 92C420 150 452 184 444 232C436 272 408 280 388 278S336 262 338 222C340 178 384 156 392 92z", "#ff9d28", "#e07b1a", 3, .92) + yol("M394 160C408 196 424 214 418 240C412 262 400 264 390 264S364 254 364 232C366 208 390 198 394 160z", "#ffef9c", "none", 0, .9)
    return s + yol("M-10 470L150 372L166 384L20 500z", "#aab4bc") + yol("M-10 430L142 366L156 350L-10 396z", "#c9d2d9")
def _p38c():
    c = yol("M170 480C220 440 250 470 290 446S360 400 400 424", c="#0f0d0c", k=17) + yol("M170 480C220 440 250 470 290 446S360 400 400 424", c="#3a3431", k=11) + yol("M200 462q30-14 46-4M300 440q30-22 60-24", c="#6b625d", k=3) + "".join(cizgi(a, b - 7, a + 5, b + 6, "#0f0d0c", 3) for a, b in ((225, 458), (270, 457), (318, 430), (356, 416)))
    return _kap(c + yigin(375, 492, 110, 24, "#b9bec2", "#7f878d", 30, 4, kon="#7f878d") + "".join(el(a, b, r, r * .6, "#8d949a", "none", 0) for a, b, r in ((300, 494, 5), (440, 480, 4), (280, 482, 3), (455, 468, 3))))
R["P38"] = paneller([_p38a(), _p38b(), _p38c()], 580, 620)
# P42 — zincir
def _p42(pas):
    W, H = 800, 640; r = random.Random(8); s = dik(0, 0, W, H, "#dfe8ea", c="none", k=0) + dik(0, 540, W, 100, "#b9b3a6", c="none", k=0) + cizgi(0, 540, W, 540, K, 2, op=.5) + "".join(el(r.randint(0, W), r.randint(552, 632), r.randint(3, 8), 3, "#a29b8c", "none", 0) for _ in range(30))
    cx, cy, Rr = 270, 280, 172; p = 2 * math.pi * Rr / 20; t = 20; pts = []
    for i in range(t):
        for f, rr in ((-.28, Rr - 26), (-.1, Rr + 14), (.1, Rr + 14), (.28, Rr - 26)): a = (i + .5 + f) * 2 * math.pi / t; pts.append((round(cx + rr * math.cos(a), 1), round(cy + rr * math.sin(a), 1)))
    s += cokgen(pts, "#c3cbd1") + el(cx, cy, 112, renk="#dfe8ea") + "".join(yol(f"M{cx+34*math.cos(a+.3):.0f} {cy+34*math.sin(a+.3):.0f}L{cx+116*math.cos(a+.12):.0f} {cy+116*math.sin(a+.12):.0f}L{cx+116*math.cos(a-.12):.0f} {cy+116*math.sin(a-.12):.0f}L{cx+34*math.cos(a-.3):.0f} {cy+34*math.sin(a-.3):.0f}z", "#c3cbd1") for a in (i * 2 * math.pi / 5 for i in range(5))) + el(cx, cy, 44, renk="#9aa6b0") + el(cx, cy, 18, renk="#5f6b76")
    P = [(cx + p * i, cy - Rr) for i in range(11, 0, -1)] + [(cx + Rr * math.cos(-math.pi / 2 - i * math.pi / 10), cy + Rr * math.sin(-math.pi / 2 - i * math.pi / 10)) for i in range(11)] + [(cx + p * i, cy + Rr) for i in range(1, 12)]
    def pla(a, b, q, c, ek=""):
        an = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); e = q * .62
        return g(yol(f"M0 {-q}C{p*.3} {-q} {p*.3} {-e} {p*.5} {-e}S{p*.7} {-q} {p} {-q}A{q} {q} 0 0 1 {p} {q}C{p*.7} {q} {p*.7} {e} {p*.5} {e}S{p*.3} {q} 0 {q}A{q} {q} 0 0 1 0 {-q}z", c, k=3) + ek, round(a[0], 1), round(a[1], 1), 1, round(an, 1))
    ic_, dis, pim = ("#4b555e", "#6b7782", "#aeb9c1") if not pas else ("#8a451e", "#b9602a", "#d98a48")
    for i in range(0, len(P) - 1, 2): s += pla(P[i], P[i + 1], 18, ic_)
    for i in range(1, len(P) - 1, 2):
        ek = yol(f"M4 14Q{p*.25:.0f} 15 {p*.5:.0f} 9T{p-4:.0f} 13", c="#eef6fa", k=5, op=.9) if not pas else "".join(el(round(r.uniform(-14, p + 14), 1), round(r.uniform(-13, 13), 1), round(r.uniform(3, 7), 1), round(r.uniform(2.5, 5), 1), r.choice(["#e0924c", "#8f4417", "#d2752f", "#a9521f", "#eaa766"]), "none", 0) for _ in range(16))
        s += pla(P[i], P[i + 1], 24, dis, ek)
    s += "".join(el(round(a, 1), round(b, 1), 9, renk=pim, k=2.5) for a, b in P)
    if pas: s += "".join(el(round(a + r.uniform(-18, 18), 1), round(b + r.uniform(-24, 24), 1), round(r.uniform(3, 6), 1), renk=r.choice(["#d2752f", "#8f4417"]), c="#7a3a18", k=1) for a, b in P for _ in range(2)) + yigin(300, 596, 300, 24, "#c2682a", "#8f4417", 46, 3, renk2="#e0924c", kon="#8f4417") + yigin(600, 606, 220, 18, "#c2682a", "#8f4417", 34, 5, renk2="#e0924c", kon="#8f4417") + "".join(el(r.randint(120, 760), r.randint(566, 626), r.uniform(2, 5), 2.5, "#a9521f", "none", 0) for _ in range(40)) + "".join(el(r.randint(180, 740), r.randint(486, 556), 3, renk="#b9602a", c="none", k=0) for _ in range(12))
    return s
R["P42"] = paneller([_p42(0), _p42(1)], 800, 640)
bas(__file__, R)
