import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from parca import *
R = {}
MV = "#2b6fc4"
def krater(x, y, r): return el(x, y, r, r * .3, "#8f969d", "#6f767d", 3) + yol(f"M{x-r*.92} {y-r*.1}Q{x} {y-r*.42} {x+r*.92} {y-r*.1}", c="#d3d8dc", k=4)
def ayyer(W, H, y, tohum=2):
    r = random.Random(tohum); q = dik(0, 0, W, H, "#11161f", c="none", k=0) + yildizlar(W, int(y) - 30, 70, tohum)
    q += yol(f"M0 {y+18}" + "".join(f"Q{(i+.5)*W/5} {y+r.randint(-46,14)} {(i+1)*W/5} {y+r.randint(0,24)}" for i in range(5)) + f"V{H}H0z", "#b3b9bf", k=3)
    return q
def tas(x, y, b=1, renk="#8f9aa3", serit=False): # y: tepe (ipin bağlandığı yer)
    q = yol("M-78 70Q-92 34-58 12Q-20-10 30 2Q84 14 90 62Q92 112 48 128Q-6 140-50 126Q-74 112-78 70z", renk, k=4)
    if serit: q += yol("M-84 62Q-40 92 10 78T90 58L91 82Q50 104 6 104T-78 86z", "#ffffff", k=2.5)
    q += yol("M-50 34Q-30 14 6 16", c="#fff", k=7, op=.5) + yol("M-30 116Q10 122 40 110M52 34l14 12M-58 100l10 8", c="#6b767e", k=3)
    return g(q, x, y, b)
def merdane(x, y, b=1): return g(golge(0, 2, 170) + dik(-215, -44, 70, 26, "#c0563f", 12, k=3.5) + dik(145, -44, 70, 26, "#c0563f", 12, k=3.5) + dik(-150, -62, 300, 62, "#e0b67c", 16, k=4) + yol("M-120-42q70-10 130 0t110-2M-110-20q90 8 220-2", c="#b98649", k=2.5) + cizgi(-130, -52, 120, -52, "#fff", 5, op=.45), x, y, b)
# ---- P01
h = 600; w = 420
def zem(t, sm): return duvar(w, h, t) + sem(sm, 58, 58, 34, renk=MV)
a1 = zem("#ffffff", "yildiz") + dik(0, 520, w, 80, "#e3e7ea", c="none", k=0) + cizgi(0, 520, w, 520, K, 3) + g(terazi2(0, 0, 560, 205, 270, 98), 210, 522, .66)
a2 = duvar(w, h, "#ffffff") + ray(w, 26 + 4, "#5b6670") + asma(214, 26, 1.1) + dina(210, 44, 325, .32, 116, 6, "#e08a2c", 10, 14, .32, kc=.95) + sem("ucgen", 58, 92, 34, renk=MV)
a3 = zem("#ffffff", "daire") + dik(0, 520, w, 80, "#e3e7ea", c="none", k=0) + cizgi(0, 520, w, 520, K, 3) + mezur(210, 522, 120, 440, .5)
sp = "".join(f"{'M' if i == 0 else 'L'}{round(200+(40+i*.34)*math.cos(i*math.pi/36),1)} {round(290+(40+i*.34)*math.sin(i*math.pi/36),1)}" for i in range(0, 325))
def mez():
    N = 324; rr = 40 + N * .34; q = el(208, 300, rr + 14, renk="#000", c="none", k=0, op=.13)
    q += yol(f"M200 {290+rr}C290 {290+rr} 330 470 372 516", c=K, k=42).replace('stroke-linecap="round"', 'stroke-linecap="butt"') + yol(f"M200 {290+rr}C290 {290+rr} 330 470 372 516", c="#f6d32f", k=35).replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    q += el(200, 290, rr + 10, renk="#f6d32f", k=4) + yol(sp, c="#a8860f", k=3.5) + el(200, 290, 40, renk="#ffffff", k=4)
    r = rr + 10; q += "".join(cizgi(200 + r * math.cos(t), 290 + r * math.sin(t), 200 + (r - 15) * math.cos(t), 290 + (r - 15) * math.sin(t), K, 2.5) for t in (i * math.pi / 30 for i in range(60)))
    P = [(200, 290 + rr), (290, 290 + rr), (330, 470), (372, 516)]; b = lambda t, k: sum(c * p[k] for c, p in zip(((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3), P))
    for i in range(3, 20):
        t = i / 20; x, y = b(t, 0), b(t, 1); dx, dy = b(t + .01, 0) - x, b(t + .01, 1) - y; u = math.hypot(dx, dy); nx, ny = -dy / u, dx / u; L = 18 if i % 5 == 0 else 10
        q += cizgi(x + nx * 18, y + ny * 18, x + nx * (18 - L), y + ny * (18 - L), K, 2.5)
    return q + g(dik(-6, -23, 16, 46, "#aab4bc", 3, k=3.5), 372, 516, 1, 50)
R["P01"] = paneller([a1, a2, a3, zem("#ffffff", "kare") + mez()], w, h)
# ---- P04: doğal boy 130, uzama 45 / 270
def p04(u):
    w, h = 780, 760; x = 420; q = dik(0, 0, w, h, "#e6e9eb", c="none", k=0) + golge(360, 722, 260) + dik(110, 690, 520, 32, "#a97b4f", 6, k=4) + dik(150, 50, 34, 642, "#c08a57", 4, k=4) + dik(130, 40, 350, 34, "#c08a57", 5, k=4) + yol("M184 170L290 74H250L184 134z", "#a97b4f", k=3.5) + asma(x + 5, 74, 1.1)
    L = 130 + u; return q + hy(x, 100, 100 + L, 78, 11, 8) + cizgi(x, 98 + L, x, 124 + L, K, 5) + tas(x, 118 + L, .98, serit=True) + yol(f"M{x-34} {130+L}Q{x} {106+L} {x+36} {128+L}", c="#7d5228", k=6)
R["P04"] = paneller([p04(45), p04(270)], 780, 760)
# ---- P07
W, H = 1700, 880; s = masa(W, H, 790, "#c99a6b", "#eef0f8")
top = el(0, -66, 66, 66, "#4a8fd4", k=4) + yol("M-44-90Q-30-118 0-120", c="#fff", k=9, op=.6) + yol("M-36-34Q0-14 40-38", c="#2f6aa8", k=4, op=.6)
yl = "M-118-16C-60-2 60-2 112-18C150-34 118-58 70-54C10-50-70-50-92-60C-122-78-70-98-20-90C40-84 100-88 88-108C70-130 0-116-50-124"
yilan = yol(yl, c=K, k=37) + yol(yl, c="#4a8fd4", k=29) + g(yol(yl, c="#a9cdf0", k=6, op=.75), 0, -6)
s += g(terazi2(0, 0, 640, 440, 330, 170, 0, g(top, 0, 0), yilan), 720, 792) + merdane(1440, 792, 1.02)
R["P07"] = (W, H, s)
# ---- P10
W, H = 1600, 860; s = masa(W, H, 770, "#4a5560", "#e9f0e6")
r = random.Random(8); P = [(-150, -46, 62), (-78, -40, 66), (0, -44, 70), (82, -40, 66), (150, -48, 60), (-122, -120, 66), (-44, -124, 72), (44, -122, 74), (120, -122, 64), (-84, -196, 62), (0, -204, 72), (80, -194, 60), (-28, -266, 54), (36, -262, 52)]
pam = "".join(el(a, b, c + 3, renk=K, c="none", k=0) for a, b, c in P) + "".join(el(a, b, c - 1, renk="#ffffff", c="none", k=0) for a, b, c in P) + "".join(yol(f"M{a-c*.5} {b+c*.3}Q{a-c*.1} {b+c*.75} {a+c*.5} {b+c*.35}", c="#c3ced6", k=5) + yol(f"M{a-c*.2} {b-c*.3}q{c*.3}-{c*.25} {c*.5} {c*.1}", c="#dbe3e8", k=4) for a, b, c in P)
kup = cokgen([(-34, -58), (-16, -76), (52, -76), (34, -58)], "#77828c", k=3.5) + cokgen([(34, -58), (52, -76), (52, -14), (34, 4)], "#2b343d", k=3.5) + dik(-34, -58, 68, 62, "#48535e", 0, k=3.5) + cizgi(-24, -48, -24, -10, "#fff", 6, op=.55)
s += g(terazi3(0, 0, 330, 0, pam, kup, "#b0563f", 165), 800, 772, 1.2)
R["P10"] = (W, H, s)
# ---- P19: doğal boy 110, uzama 45 / 180
def p19(k):
    w, h = 780, 760; x = 390; q = duvar(w, h, "#f8fafb") + "".join(dik(i * 130, 60 + j * 130, 126, 126, "#ffffff", 3, "#e1e8ec", 2) for i in range(6) for j in range(6)) + ray(w, 52, "#5b6670") + asma(x + 6, 50, 1.3)
    L = 110 + (45 if k else 180); y = 78 + L; q += hy(x, 78, y, 84, 11, 8) + cizgi(x, y - 2, x, y + 44, K, 6)
    if k:
        rr = random.Random(3); t = y + 44; q += cokgen([(x - 190, t + 30), (x - 150, t), (x + 210, t), (x + 170, t + 30)], "#ffffff", k=4) + cokgen([(x + 170, t + 30), (x + 210, t), (x + 210, t + 250), (x + 170, t + 290)], "#d9e0e5", k=4) + dik(x - 190, t + 30, 360, 260, "#f3f6f8", 3, k=4)
        q += "".join(el(rr.randint(x - 176, x + 156), rr.randint(int(t) + 44, int(t) + 276), rr.randint(5, 9), renk="#ffffff", c="#cfd8de", k=2) for _ in range(120)) + yol(f"M{x-10} {t+14}Q{x} {t-14} {x+10} {t+14}", c=K, k=6)
    else: q += yol(f"M{x-10} {y+48}Q{x} {y+22} {x+10} {y+48}", c=K, k=7) + kure(x, y + 104, 58, "#a4afb8", "#56616c")
    return q
R["P19"] = paneller([p19(1), p19(0)], 780, 760)
# ---- P21
def tren():
    q = dik(-104, -40, 196, 24, "#8a5a36", 4, k=3.5) + dik(-104, -118, 76, 80, "#d8352a", 6, k=3.5) + dik(-112, -132, 92, 18, "#f1c40f", 5, k=3.5) + dik(-88, -104, 44, 34, "#dff0f8", 4, k=3) + dik(-30, -92, 112, 54, "#4aa05a", 20, k=3.5) + dik(38, -128, 24, 38, "#f1c40f", 4, k=3.5) + dik(32, -136, 36, 13, "#e08a2c", 4, k=3) + el(2, -94, 14, 11, "#e08a2c", k=3) + yol("M92-18L118 0H70z", "#e08a2c", k=3)
    return g(q + "".join(el(a, -15 - (b - 15), b, renk="#4f8fc0", k=3.5) + el(a, -15 - (b - 15), 5, renk="#fff", k=2.5) for a, b in ((-70, 22), (-6, 16), (42, 16))), 0, 0, .92)
def ordek(b=1.2):
    return g(yol("M-96-62Q-118-92-100-104Q-78-86-46-88Q-8-92 8-108Q-14-160 28-180Q74-194 92-152Q98-126 78-106Q104-78 94-42Q80-2 10 0Q-74 2-96-62z", "#ffd43b", k=3.5) + yol("M88-150Q124-160 134-144Q122-128 90-130z", "#ef7d22", k=3.5) + yol("M92-142Q112-146 130-144", c=K, k=2.5) + el(60, -154, 6.5, 8, K, "none", 0) + el(62, -157, 2.4, renk="#fff", c="none", k=0) + yol("M-44-62Q-4-78 40-58Q22-18-22-22Q-46-30-44-62z", "#f5b921", k=3.5) + yol("M-20-32Q8-34 24-50", c="#c98f10", k=3) + yol("M28-166Q40-176 52-174", c="#fff", k=6, op=.7), -6, 0, b)
def bly(n): return "".join(bilye((i - (n - 1) / 2) * 66, -26, 28, "#4aa3df") for i in range(n))
def p21(ic, n, z): return masa(812, 660, 580, z, "#f3f5ea") + g(terazi3(0, 0, 262, 0, g(ic, 0, 0), bly(n), "#4f7f6a" if 1 else "", 140), 406, 582, .95)
R["P21"] = paneller([p21(g(tren(), 0, 0), 3, "#c99a6b"), p21(ordek(1.02), 2, "#c99a6b")], 812, 660)
# ---- P25
def bot(): return yol("M-62-158Q-20-170 30-160L34-92Q44-70 84-60Q118-50 116-14H-60Q-70-60-62-158z", "#9a5f35", k=4) + yol("M-64-16H118V0H6V-6H-10V0H-64z", "#4a3020", k=3.5) + dik(-68, -170, 104, 24, "#7d4a26", 8, k=3.5) + "".join(yol(f"M8 {-136+i*20}L44 {-142+i*22+i*4}", c="#f0dcae", k=5) + el(10, -136 + i * 20, 4, renk="#f0dcae", k=2) for i in range(4)) + yol("M-50-60Q-30-46-28-18M62-62Q72-40 66-18", c="#6b3f20", k=3) + yol("M-50-134L-52-80", c="#fff", k=7, op=.3)
AG = g(agirlik(0, 0, 78, 104), -34, 0) + g(agirlik(0, 0, 50, 64), 44, 0)
def p25(ay):
    w, h = 812, 720; T = g(terazi2(0, 0, 440, 240, 230, 112, 0, g(bot(), -12, 0, .92), AG), 406, 612)
    if not ay:
        q = duvar(w, h, "#f4ead6") + dik(66, 40, 680, 420, "#ffffff", 5, k=4) + dik(88, 62, 636, 376, "#a9d8f0", 0, k=3) + dik(88, 340, 636, 98, "#8cbf6a", 0, k=2.5) + agac(190, 372, 270) + agac(640, 380, 290, "#4f8f45") + bulut(400, 130, .75) + dik(398, 62, 16, 376, "#ffffff", 0, k=3) + dik(50, 456, 712, 22, "#e3d3b4", 4, k=3.5)
        return q + dik(0, 610, w, 110, "#c08a57", c="none", k=0) + dik(0, 610, w, 30, "#d8a872", 0, k=3.5) + dik(330, 654, 152, 50, "#a97346", 5, k=3) + el(406, 679, 9, renk="#8b98a4", k=3) + T
    q = ayyer(w, h, 470) + krater(120, 540, 60) + krater(700, 530, 74) + krater(60, 690, 70) + krater(750, 680, 60)
    q += '<path d="M24 690V330A382 300 0 0 1 788 330V690z" fill="#bfe3f5" fill-opacity=".13"/>' + yol("M24 700V330A382 300 0 0 1 788 330V700", c="#d9eef8", k=7) + "".join(yol(f"M{a} {b}Q{c} {d} {e} {f}", c="#d9eef8", k=2.5, op=.5) for a, b, c, d, e, f in ((406, 30, 200, 120, 190, 700), (406, 30, 612, 120, 622, 700), (24, 330, 406, 390, 788, 330))) + yol("M70 330Q90 160 220 90", c="#fff", k=9, op=.5)
    return q + dik(150, 610, 512, 84, "#7b8791", 8, k=4) + dik(136, 604, 540, 22, "#aab4bc", 5, k=4) + "".join(el(176 + i * 154, 660, 7, renk="#dfe5e9", k=2.5) for i in range(4)) + T
R["P25"] = paneller([p25(0), p25(1)], 812, 720)
# ---- P27
def p27(d):
    w, h = 812, 700; q = masa(w, h, 620, "#e3e7ea", "#e5eef5")
    pey = cokgen([(-88, -44), (78, -82), (96, -44)], "#ffe27a", k=4) + cokgen([(-88, -44), (96, -44), (96, 0), (-88, 0)], "#f7c93a", k=4) + el(-30, -22, 14, 11, "#e0a91e", k=3) + el(24, -14, 10, 8, "#e0a91e", k=3) + el(66, -26, 13, 11, "#e0a91e", k=3) + el(44, -60, 12, 6, "#e9b92c", k=2.5)
    sak = yol("M-44 34Q-52 62-26 62Q-16 80 4 68Q30 78 36 56Q50 40 30 32z", "#f285b0", k=4) + yol("M-28 48Q-14 42 2 48", c="#fff", k=5, op=.7) + yol("M-8 62Q4 54 14 60", c="#c4517f", k=3)
    return q + g(terazi2(0, 0, 500, 260, 230, 122, 0 if d else -11, pey if d else "", AG if d else "", "#8b98a4", sak), 406, 622)
R["P27"] = paneller([p27(0), p27(1)], 812, 700)
# ---- P31: uzama 6 / 90 / 180
def p31(su, u):
    w, h = 530, 780; x = 265; q = duvar(w, h, "#fbf3e4") + dik(0, 0, w, 44, "#a97b4f", c="none", k=0) + cizgi(0, 44, w, 44, K, 3) + asma(x + 5, 42, 1.2)
    y = 72 + 116 + u; q += hy(x, 72, y, 74, 11, 8); b = y + 400
    return q + sise(x, b, 150, 330, su, "#7cc4ee", "#3f9e54").replace('rx="90', 'rx="90', 1).replace(f'<ellipse cx="0" cy="2"', '<ellipse opacity="0" cx="0" cy="2"', 1) + yol(f"M{x-30} {b-318}V{b-352}Q{x-30} {y+20} {x} {y-2}Q{x+30} {y+20} {x+30} {b-352}V{b-318}", c=K, k=5) + yol(f"M{x-30} {b-318}H{x+30}", c=K, k=7)
R["P31"] = paneller([p31(0, 6), p31(.42, 90), p31(.84, 180)], 530, 780)
# ---- P37
W, H = 1700, 880; s = ayyer(W, H, 470, 5) + krater(180, 560, 90) + krater(560, 540, 70) + krater(1010, 560, 100) + krater(1500, 545, 90) + krater(1290, 600, 60)
s += '<path d="M40 880V420A810 390 0 0 1 1660 420V880z" fill="#bfe3f5" fill-opacity=".12"/>' + yol("M40 880V420A810 390 0 0 1 1660 420V880", c="#d9eef8", k=9) + "".join(yol(d, c="#d9eef8", k=3, op=.45) for d in ("M850 30Q470 130 460 880", "M850 30Q1230 130 1240 880", "M40 420Q850 500 1660 420")) + yol("M96 420Q120 210 420 96", c="#fff", k=12, op=.45)
s += dik(90, 740, 1520, 34, "#c6cfd6", 6, k=4) + dik(130, 774, 1440, 106, "#7b8791", 0, k=4) + "".join(dik(160 + i * 352, 792, 324, 74, "#8f9ba5", 6, k=3) + dik(290 + i * 352, 806, 64, 12, "#dfe5e9", 5, k=2.5) for i in range(4))
s += g(terazi2(0, 0, 470, 210, 260, 100), 390, 742)
kx = 660; s += dik(kx, 640, 330, 100, "#a97b4f", 4, k=4) + "".join(g(agirlik(0, 0, a, b), c, 726) for a, b, c in ((78, 150, kx + 58), (62, 124, kx + 134), (50, 104, kx + 198), (38, 88, kx + 250), (28, 76, kx + 292))) + dik(kx, 676, 330, 64, "#c08a57", 4, k=4) + yol(f"M{kx+20} 704q70-10 140 0t150-2", c="#8f6238", k=2.5)
s += g(dina(0, 0, 300, .32, 100, 6, "#e2574c", 10, 14, .32, kc=.8), 1270, 202) + dik(1258, 188, 170, 14, "#8b98a4", 4, k=3.5) + dik(1412, 188, 18, 554, "#8b98a4", 4, k=3.5) + dik(1360, 720, 120, 22, "#4a5560", 5, k=3.5) + yol("M1270 202v8", c=K, k=8)
s += g(yol("M1384 716A44 20 0 1 0 1472 716A44 20 0 1 0 1384 716M1390 706A42 20 0 1 0 1470 708M1468 724Q1490 744 1500 730", c=K, k=11) + yol("M1384 716A44 20 0 1 0 1472 716A44 20 0 1 0 1384 716M1390 706A42 20 0 1 0 1470 708M1468 724Q1490 744 1500 730", c="#f0dcae", k=6), 105, 0)
s += yol("M1062 740Q1040 700 1066 672Q1086 634 1130 640Q1176 632 1192 672Q1212 706 1194 740z", "#4a4f57", k=4) + el(1100, 680, 13, 9, "#353a41", k=2.5) + el(1150, 704, 16, 11, "#353a41", k=2.5) + el(1148, 662, 8, 6, "#353a41", k=2) + el(1088, 716, 9, 7, "#353a41", k=2) + yol("M1074 676Q1090 652 1116 652", c="#fff", k=5, op=.35)
R["P37"] = (W, H, s)
# ---- P40: doğal 110, uzama 180 / 60
def port(x, y, r=42): return kure(x, y, r, "#f79a2b", "#e47a10") + el(x + 6, y - r * .72, 6, 4, "#4a7a2f", k=2) + "".join(el(x + a, y + b, 1.8, renk="#c9660a", c="none", k=0) for a, b in ((-16, 12), (4, 20), (18, 4), (12, 26), (-4, 2)))
def file(x, y, ic):
    d = f"M{x} {y}C{x-20} {y+36} {x-92} {y+46} {x-92} {y+124}Q{x-86} {y+196} {x} {y+196}Q{x+86} {y+196} {x+92} {y+124}C{x+92} {y+46} {x+20} {y+36} {x} {y}z"; i = _id()
    return ic + f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">' + "".join(cizgi(x - 260 + j * 24, y, x - 260 + j * 24 + 200, y + 200, "#3b6fb0", 2.5) + cizgi(x + 260 - j * 24, y, x + 260 - j * 24 - 200, y + 200, "#3b6fb0", 2.5) for j in range(20)) + '</g>' + yol(d, c="#2b558c", k=4)
from svciz import _id
def uc(x, y): return port(x - 42, y + 146) + port(x + 42, y + 146) + port(x, y + 78)
def p40(ay):
    w, h = 812, 780; q = (ayyer(w, h, 600, 3) + krater(110, 690, 56) + krater(740, 660, 50) + krater(420, 742, 60)) if ay else gok(w, h, 660) + yol("M480 664Q620 560 812 600V664z", "#7db35c", k=3) + agac(720, 640, 200) + bulut(430, 150, .7) + dik(0, 660, w, 120, "#8cbf6a", c="none", k=0)
    q += dik(60, 40, 26, 620 if not ay else 640, "#8b98a4", 3, k=4) + dik(40, 34, 640, 30, "#5b6670", 5, k=4) + dik(30, 654 if not ay else 672, 110, 18, "#5b6670", 5, k=3.5)
    for x, u in ((260, 180), (520, 60)):
        L = 110 + (0 if ay else u); q += asma(x + 5, 62, 1.1) + hy(x, 88, 88 + L, 74, 10, 7)
        if ay: q += kanca(x, 86 + L, .55)
        elif x == 260: q += cizgi(x, 86 + L, x, 100 + L, K, 5) + file(x, 98 + L, uc(x, 98 + L))
        else: q += cizgi(x, 86 + L, x, 122 + L, K, 5) + port(x, 158 + L)
    if ay: q += golge(275, 736, 110) + file(275, 540, uc(275, 540)) + golge(545, 734, 50) + port(545, 694)
    return q
R["P40"] = paneller([p40(0), p40(1)], 812, 780)
# ---- P42: boya kalemi posteri
def cayd(): return yol("M66-54Q108-60 116-108L132-102Q134-34 72-22z", "#e2574c", k=5) + yol("M-66-92C-128-108-128-20-62-28", c=K, k=20) + yol("M-66-92C-128-108-128-20-62-28", c="#e2574c", k=11) + yol("M-74-60Q-70-118 0-120Q70-118 74-60Q74-6 40 0H-40Q-74-6-74-60z", "#e2574c", k=5) + yol("M-46-114Q0-148 46-114z", "#f1c40f", k=5) + el(0, -138, 11, renk="#f1c40f", k=5) + "".join(el(a, -58, 12, renk="#fff", k=3) for a in (-36, 0, 36))
BL = "".join(dik(a - 33, b - 46, 62, 46, "#9aa9b5", 4, k=5) for a, b in ((-36, 0), (36, 0), (0, -48)))
def tarama(w, h, y0, y1, c, tohum, k=5, op=.35):
    r = random.Random(tohum); return "".join(yol(f"M{x} {y0+r.randint(0,14)}L{x-(y1-y0)*.35+r.randint(-12,12)} {y1-r.randint(0,10)}", c=c, k=k, op=op) for x in range(0, w + int((y1 - y0) * .4), 13))
def p42(ay):
    w, h = 812, 760; yer = 590
    if ay: q = dik(0, 0, w, h, "#2c3550", c="none", k=0) + tarama(w, h, 0, yer, "#4a5680", 3) + "".join(isaret("yildiz", a, b, b=c, renk="#ffe36b").replace('stroke="#fff"', 'stroke="#c99a1c"') for a, b, c in ((80, 90, 16), (220, 60, 12), (620, 70, 15), (740, 170, 13), (330, 130, 12), (760, 380, 14))) + el(700, 80 + 20, 0) + yol(f"M0 {yer}Q200 {yer-34} 420 {yer-6}T812 {yer-16}V760H0z", "#c4c9ce", k=5) + tarama(w, h, yer + 14, h, "#9aa1a8", 5) + krater(120, 670, 60) + krater(690, 690, 70) + krater(420, 725, 46)
    else: q = dik(0, 0, w, h, "#cfeafb", c="none", k=0) + tarama(w, h, 0, yer, "#9fd0ef", 4) + gunes(96, 92, 50, 10) + bulut(620, 86, .75) + yol(f"M0 {yer}Q200 {yer-34} 420 {yer-6}T812 {yer-16}V760H0z", "#8fcf6a", k=5) + tarama(w, h, yer + 14, h, "#5fa84a", 6) + "".join(yol(f"M{a} 740V700", c="#3c8a46", k=5) + "".join(el(a + 13 * math.cos(t), 690 + 13 * math.sin(t), 9, renk=c, k=2.5) for t in (i * math.pi * .4 for i in range(5))) + el(a, 690, 7, renk="#ffe36b", k=2.5) for a, c in ((70, "#ef6fa0"), (180, "#ffffff"), (650, "#ef6fa0"), (756, "#b07ae0")))
    return q + g(terazi2(0, 0, 440, 250, 200, 118, 13 if ay else 0, g(cayd(), 0, 0, .95), BL, "#e0a63a"), 406, 680)
a, b, s = paneller([p42(0), p42(1)], 812, 760)
R["P42"] = (a, b, '<filter id="kalem" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter>' + dik(0, 0, a, b, "#fffdf6", c="none", k=0) + f'<g filter="url(#kalem)">{s}</g>')
bas(__file__, R)
