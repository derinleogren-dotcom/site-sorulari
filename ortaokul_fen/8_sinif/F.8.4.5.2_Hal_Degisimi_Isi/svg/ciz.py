import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ek import *
R = {}
# P19: cezve ve tencere kaynıyor (kesit)
W, H = 1760, 860; T = 690; s = duvar(W, H, "#dfe9e2") + g(fayans(W, 300, 100, "#fbf3e6", "#e6d3b6"), 0, T - 300) + dik(0, T - 312, W, 16, "#a8744a", k=2.5)
s += dik(140, 210, 560, 22, "#a8744a", 3) + "".join(g(yol("M-44 0Q-54 -76-40 -84H40Q54 -76 44 0z", c, k=3.5) + yol("M44 -66C78 -66 74 -20 47 -20", c=K, k=13) + yol("M44 -66C78 -66 74 -20 47 -20", c=c, k=7), 210 + i * 130, 210) for i, c in enumerate(("#d4553f", "#f0b93a", "#4f88c0", "#4f9a6b")))
s += dik(0, T, W, H - T, "#4a5560", c="none", k=0) + cizgi(0, T, W, T, K, 4) + dik(0, T + 6, W, 12, "#fff", c="none", k=0, op=.2) + "".join(el(x, 785, 26, renk="#e9edf0", k=4) + dik(x - 5, 758, 10, 28, "#c0563f", 3, k=2) for x in (470, 1200))
yy = T - 74; s += gazocak(470, T, 230, 42) + gazocak(1200, T, 230, 42)
D = "M-92 -170C-70 -140-112 -90-118 -34Q-120 0-96 0H96Q120 0 118 -34C112 -90 70 -140 92 -170L104 -190H-104z"; I = "M-78 -172C-58 -138-100 -88-106 -34Q-107 -12-92 -12H92Q107 -12 106 -34C100 -88 58 -138 78 -172L86 -190H-86z"
d, u = grad("#b0673a", "#a35a30", "x", "#e0a070")
cz = yol("M92 -166L330 -236", c=K, k=30) + yol("M92 -166L330 -236", c="#7a4f30", k=22) + d + yol(D, u, k=4) + yol(I, "#f6ece0", k=3) + kirpyol(dik(-120, -66, 240, 60, "#9fd3f2", c="none", k=0, op=.9) + yol("M-120 -66q14 -14 28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0", "#9fd3f2", "#ffffff", 4) + kabarcik(-88, -56, 88, -20, 16, 2, (5, 9), "#4a90b8"), I) + yol(I, k=3)
s += g(cz, 470, yy) + buhar(470, yy - 200, 110, 3, 46, "#a9b8c2")
ic = yol("M-240 -274" + "q15 -16 30 0t30 0" * 8 + "V30H-240z", "#9fd3f2", "#ffffff", 4) + kabarcik(-215, -262, 215, -28, 58, 5, (6, 14), "#4a90b8")
s += tencere(1200, yy, 480, 330, .82, ic, renk="#ccd5db") + buhar(1200, yy - 345, 150, 5, 74, "#a9b8c2")
R["P19"] = (W, H, s)
# P26: buz - naftalin malzemeleri
W, H = 1860, 940; s = tezgah(W, H, 190, "#5d6b76", "#e9e4d6", koyu="#000")
s += tarti(260, 470, 400) + isitici(700, 470, 270, 110, .1, False) + isitici(1040, 470, 270, 110, .1, False) + beher(1390, 470, 200, 240, 0) + beher(1670, 470, 200, 240, 0)
bz = "".join(kup(a, b, 42, dn) for a, b, dn in ((248, 676, 8), (330, 670, -10), (410, 678, 12), (290, 640, -6), (372, 636, 6), (330, 606, 14)))
nf = "".join(kure(a, b, 27, "#fbfaf4", "#d3cfc0") for a, b in ((708, 690), (762, 682), (818, 684), (872, 692), (734, 648), (790, 642), (846, 650), (766, 606), (820, 608)))
s += tas(330, 850, g(bz, 0, 44), 165) + tas(790, 850, g(nf, 0, 34), 165) + kronometre(1120, 730, 100, "#e2a32c") + g(termometre(0, 0, 360, .3, don=90), 1320, 670, 1.35) + g(termometre(0, 0, 360, .3, don=90), 1300, 800, 1.35)
R["P26"] = (W, H, s)
# P70: buzlu ve buzsuz portakal suyu
W, H = 1700, 860; T = 640; s = duvar(W, H, "#fdebc9") + "".join(dik(i * 170, 0, 85, 110, "#e8803a", c="none", k=0) + dik(i * 170 + 85, 0, 85, 110, "#fff7ea", c="none", k=0) + "".join(yol(f"M{i*170+j*85} 108a42.5 42.5 0 0 0 85 0z", ("#e8803a", "#fff7ea")[j], K, 3) for j in (0, 1)) for i in range(10)) + cizgi(0, 108, W, 108, K, 3)
s += dik(0, T, W, H - T, "#3f8f83", c="none", k=0) + dik(0, T, W, 60, "#f4efe4", k=4) + "".join(cizgi(x, T + 62, x, H, "#2f6f66", 4) for x in range(60, W, 120))
def portakal(x, y, r): return kure(x, y, r, "#f59a2c", "#d9741a") + el(x + r * .1, y - r * .72, 6, 4, "#5d8a3a", "none", 0)
s += portakal(766, 616, 52) + portakal(866, 622, 46) + portakal(816, 540, 48) 
def icecek(x, y, buzlu, dolu):
    w, h = 320, 480; a, b = w / 2, 128; yb = -h * .8; e = b + (a - b) * .8; D = f"M{-e+6} {yb}L{-b+6} -16H{b-6}L{e-6} {yb}z"
    d, u = grad("#fbb23c", "#f39a1f"); q = random.Random(7); t = d + yol(D, u, "none", 0) + "".join(el(q.randint(-120, 120), q.randint(int(yb) + 30, -30), q.uniform(3, 8), q.uniform(2, 4), "#ffd27a", "none", 0, .7) for _ in range(46))
    s = golge(0, 4, 170) + yol(f"M{-a} {-h}L{-b} 0H{b}L{a} {-h}z", "#dcecf5", "none", 0, .5) + t + el(0, yb, e - 6, 17, "#fcc45e", "#fff", 3)
    s += termometre(64, -30, 560, dolu, cizgiler=False)
    if buzlu: s += "".join(g(dik(-37, -37, 74, 74, "#e3f4fc", 20, "#5f9dc0", 3.5, .93) + yol("M-22 -8Q-20 -22-6 -24M-14 14L14 -12", c="#fff", k=6), X, Y, 1, dn) for X, Y, dn in ((-98, yb + 14, 12), (-14, yb + 8, -16), (112, yb + 20, 20), (-58, yb + 82, -8), (6, yb + 92, 24)))
    return g(s + yol(f"M{-a} {-h}L{-b} 0H{b}L{a} {-h}", k=5) + el(0, -h, a, 19, "none", K, 4) + cizgi(-a + 26, -h + 40, -b + 22, -50, "#fff", 11, op=.65), x, y)
s += icecek(425, 672, True, .22) + icecek(1275, 672, False, .74)
R["P70"] = (W, H, s)
# P73: yalıtımlı kutuda 4 küp
W, H = 1560, 880; s = duvar(W, H, "#b9cdd6") + cizgi(0, 90, W, 90, K, 3) + dik(0, 0, W, 90, "#e4ebe4", c="none", k=0)
s += el(790, 790, 640, 60, "#000", "none", 0, .16)
s += cokgen([(170, 520), (1390, 520), (1330, 820), (230, 820)], "#dfe5e8", K, 4.5) + "".join(yol(f"M{190+i*4} {600+i*70}H{1370-i*4}", c="#c3cdd3", k=4) for i in range(3))
s += cokgen([(280, 70), (1280, 70), (1410, 540), (150, 540)], "#ffffff", K, 5) + cokgen([(350, 120), (1210, 120), (1310, 480), (250, 480)], "#c3d0d7", K, 4)
s += cokgen([(350, 120), (1210, 120), (1150, 210), (410, 210)], "#d3dde2", K, 3) + cokgen([(350, 120), (410, 210), (330, 480), (250, 480)], "#c1ced5", K, 3) + cokgen([(1210, 120), (1150, 210), (1230, 480), (1310, 480)], "#c1ced5", K, 3) + cokgen([(410, 210), (1150, 210), (1230, 480), (330, 480)], "#eef3f5", K, 3)
s += "".join(el(x + 18, y + 44, 74, 15, "#000", "none", 0, .13) + kup(x, y, 66) for x, y in ((560, 262), (960, 262), (520, 396), (1010, 396)))
R["P73"] = (W, H, s)
# P74: üç beher kırık buz, kapalı ısıtıcılar
W, H = 1880, 960; s = tezgah(W, H, 200, "#eef1f3", "#d3dcea")
def buzbeher(x, y, su, th):
    w, h = 220, 280; yb = y - 8 - (h - 20) * su; return beher(x, y, w, h, 0, ic=kirpyol(parca(x - 104, yb, x + 104, y - 6, 27, tohum=th, tumsek=16), f"M{x-105} {y-h}V{y-18}Q{x-105} {y-5} {x-91} {y-5}H{x+91}Q{x+105} {y-5} {x+105} {y-18}V{y-h}z"))
s += buzbeher(170, 500, .25, 1) + buzbeher(450, 500, .5, 2) + buzbeher(730, 500, .75, 3) + "".join(isitici(1060 + i * 285, 500, 245, 105, .02, False) for i in range(3))
s += tarti(300, 850, 430) + kronometre(740, 740, 100, "#b05a8c") + g(cubuk(420), 1390, 660, 1.6, -5) + g(termometre(0, 0, 440, .12, don=90, cizgiler=False), 1010, 810, 1.7)
R["P74"] = (W, H, s)
bas(__file__, R)
