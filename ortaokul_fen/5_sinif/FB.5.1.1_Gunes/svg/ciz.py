"""FB.5.1.1 Güneş: P05 P14 P29 P36 P41 P43 P49"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gokcisim import *
R = {}
# ---------------- P05: kapalı dört özdeş kap
def p05():
    w, h, yy = 430, 560, 470; X = w / 2; L = []
    q = random.Random(4); tas = ""
    for (a, b, r, t) in [(-74, -46, 44, 1), (4, -42, 44, 2), (80, -46, 42, 3), (-42, -112, 46, 4), (44, -114, 46, 6), (2, -174, 42, 7)]: tas += asteroid(X + a, yy + b, r, t, ("#c08c61", "#94623c", "#6a4327"), .8, 0)
    dk, uk = grad("#ecd6a8", "#d4b47a"); kp = f"M{X-126} {yy-24}V{yy-190}C{X-60} {yy-205} {X+20} {yy-120} {X+126} {yy-96}V{yy-24}Q{X+126} {yy-5} {X+106} {yy-5}H{X-106}Q{X-126} {yy-5} {X-126} {yy-24}z"
    kum = dk + yol(kp, uk, "#a98a52", 2) + "".join(el(round(X + a), round(yy + b), q.uniform(1.2, 2.6), renk="#a98a52", c="none", k=0, op=.7) for a, b in [(q.uniform(-118, 118), q.uniform(-182, -10)) for _ in range(330)] if b > -182 + max(0, a + 70) * .5)
    i = yid(); gaz = f'<radialGradient id="{i}" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#ffe06a"/><stop offset="1" stop-color="#ff9c22"/></radialGradient>'
    gaz += bulanik(dik(X - 150, yy - 330, 300, 340, "#ffae2e", 60, "none", 0, .55), 22) + dik(X - 127, yy - 303, 254, 299, f"url(#{i})", 20, "none", 0, .93)
    gaz += kirpyol(f"M{X-127} {yy-303}h254v299h-254z", bulanik("".join(yol(f"M{X-130} {yy-t}q60-36 130 0t130 0", c=c, k=18, op=.55) for t, c in ((60, "#fff2a8"), (130, "#ff8f1c"), (190, "#fff2a8"), (255, "#ff9c22"))), 11))
    for ic, su in ((tas, 0), ("", .5), (gaz, 0), (kum, 0)):
        L.append(dik(0, 0, w, h, "#4c5661", c="none", k=0) + dik(0, 0, w, 60, "#38414b", c="none", k=0) + dik(0, yy, w, h - yy, "#78838d", c="none", k=0) + cizgi(0, yy, w, yy, K, 3) + dik(0, yy + 26, w, 64, "#5d6872", c="none", k=0) + kavanoz(X, yy, 262, 360, su, "#5db4ea", "#aab4bc", ic).replace(f'fill="none" stroke="{K}" stroke-width="4"', f'fill="none" stroke="#e6eef3" stroke-width="5"'))
    return paneller(L, w, h)
R["P05"] = p05()
# ---------------- P14
def p14():
    L = []
    for o, gz in (("acik", True), ("tam", False), ("yirtik", False), ("yarim", False)):
        d, u = grad("#a9d8f4", "#e8f5fb"); s = d + dik(0, 0, 440, 560, u, c="none", k=0) + gunes(46, 44, 40, 14) + yol("M0 500Q120 482 240 494T440 488V560H0z", "#a5cf83", "#6f9a55", 2)
        L.append(s + teleskop(222, 520, .82, o, gz))
    return paneller(L, 440, 560)
R["P14"] = p14()
# ---------------- P29
def motor(x, y, b=1, don=0, tel=True):
    """Mil yukarı; (x,y) taban ortası, mil ucu y-140*b."""
    return g(dik(-6, -140, 12, 50, "#cfd8de", 2) + dik(-50, -96, 100, 80, "#9aa6b0", 10) + "".join(cizgi(-34 + 17 * i, -84, -34 + 17 * i, -30, "#6b7782", 4) for i in range(5)) + dik(-18, -104, 36, 12, "#6b7782", 3) + dik(-60, -18, 120, 18, "#6b7782", 4) + (yol("M50-40q30 0 30 24", c="#c62828", k=4) + yol("M50-52q42 0 42 36", c="#1f4e9c", k=4) if tel else ""), x, y, b, don)
def top(x, y, r): return gunes_kure(x, y, r, (), False, False, kenar=K)
def p29():
    w, h = 580, 620; a0 = lambda c: dik(0, 0, w, h, c, c="none", k=0)
    # K: masanın çevresinde
    k_ = a0("#eaf1f5") + dik(0, 520, w, 100, "#d6dde2", c="none", k=0); k0 = k_; k_ = el(270, 575, 160, 22, "#000", "none", 0, .13) + yol("M246 470L226 575H314L294 470z", "#a87846") + el(270, 452, 168, 60, "#a87846") + el(270, 438, 168, 60, "#d3a070") + el(270, 434, 120, 40, "none", "#b98552", 2)
    k_ += motor(270, 446, 1.05) + dik(258, 288, 24, 24, "#4a5560", 4) + dik(280, 293, 212, 13, "#aab4bc", 4) + cizgi(488, 300, 488, 400, "#aab4bc", 9) + top(488, 432, 56)
    k_ += yay_ok(270, 446, 236, 108, 38, 178, k=11, uc=38) + yay_ok(270, 446, 236, 108, 182, 322, k=11, uc=38); k_ = k0 + g(g(k_, -290, -600), 294, 606, 1.09)
    # L: yerinde dönme
    l_ = a0("#f6efe2") + dik(0, 556, w, 64, "#c99a6b", c="none", k=0) + cizgi(0, 556, w, 556, K, 3) + golge(150, 558, 110) + dik(60, 536, 190, 20, "#4a5560", 5) + dik(108, 60, 20, 478, "#aab4bc", 3) + dik(108, 60, 232, 20, "#aab4bc", 3) + yol("M128 130L180 80", c=K, k=14) + yol("M128 130L180 80", c="#8b98a4", k=8)
    l_ += motor(330, 80, .95, 180) + top(330, 416, 112) + dik(322, 212, 16, 100, "#cfd8de", 2) + dik(312, 298, 36, 12, "#6b7782", 3)
    l_ += yay_ok(330, 262, 78, 24, -60, 240, k=11, uc=34) + dik(323, 214, 14, 34, "#cfd8de", c="none", k=0) + cizgi(322, 214, 322, 250) + cizgi(338, 214, 338, 250)
    # M: makara
    m_ = a0("#eaf0ea") + dik(0, 556, w, 64, "#dfe5e8", c="none", k=0) + cizgi(0, 556, w, 556, K, 3) + dik(150, 0, 330, 34, "#a87846") + yol("M250 110V486", c="#5b4632", k=5) + yol("M250 104A50 50 0 0 1 350 104V330", c="#5b4632", k=5) + el(300, 104, 50, renk="#c79a3c") + el(300, 104, 34, renk="#e2bd6a") + dik(290, 34, 20, 78, "#6b7782", 4) + el(300, 104, 8, renk="#4a5560")
    m_ += golge(140, 558, 120) + yol("M112 442q0-30-34-30t-40-30", c="#c62828", k=5) + yol("M130 442q0-44-46-44t-34-26", c="#1f4e9c", k=5) + g(motor(0, 0, 1.15, tel=False), 40 + 60, 498, 1, 90) + el(250, 498, 26, renk="#c79a3c") + el(250, 498, 9, renk="#4a5560") + dik(60, 548, 180, 8, "#6b7782", 2)
    m_ += yol("M350 330v14", c=K, k=7) + top(350, 408, 64) + ok(478, 390, 478, 250, "#d32f2f", 11, uc=36) + ok(478, 380, 478, 540, "#d32f2f", 11, uc=36)
    return paneller([k_, l_, m_], w, h)
R["P29"] = p29()
# ---------------- P36 ve P41: kesit
def kesit(x, y, r, L, a1=.42, a2=.906):
    """Dilimi çıkarılmış küre: L = [(oran, sol yüz rengi, sağ yüz rengi)] dıştan içe. İki yarım elips yüz."""
    y_ = lambda f, s, o: f"M{x} {y-r*o}A{r*o*f} {r*o} 0 0 {s} {x} {y+r*o}z"; s = ""
    for o, c1, c2 in L: s += yol(y_(a1, 0, o), c1, K, 2.5) + yol(y_(a2, 1, o), c2, K, 2.5)
    return s
def p36():
    w, h, r = 800, 700, 292; X, Y = 400, 350
    d = uzay(w, h, 3, 60) + dunya(X, Y, r, lon0=62, lat0=12, egim=0, k=4, hac=.25) + kesit(X, Y, r, [(1, "#6d4527", "#8a5a36"), (.95, "#b8451f", "#d1592b"), (.6, "#e07a1c", "#f59a2e"), (.3, "#f3d36a", "#ffef9f")])
    gs = uzay(w, h, 8, 60) + gunes_kure(X, Y, r, ((-.72, -.12, .075), (-.6, .36, .06)), True, True, n=44, alevboy=.55, k=4) + kesit(X, Y, r, [(1, "#e8761a", "#f58d22"), (.7, "#f7a72c", "#ffbf45"), (.36, "#ffe58a", "#fffbe0")])
    return paneller([d, gs], w, h)
R["P36"] = p36()
def p41():
    W, H = 1600, 860; X, Y, r = 800, 372, 300; s = duvar(W, H, "#e4eee4") + dik(0, 700, W, 160, "#c99a6b", c="none", k=0) + cizgi(0, 700, W, 700, K, 3) + cizgi(0, 738, W, 738, "#000", 2, op=.15)
    # sınıf: tahta, kitaplar, kalemlik
    s += dik(40, 90, 380, 270, "#3f6b57", 6, "#a87846", 16) + dik(70, 352, 320, 16, "#a87846", 3) + dik(110, 344, 46, 10, "#fff", 3, k=2) + dik(1210, 80, 340, 300, "#d9b98a", 6, "#a87846", 14) + dik(1245, 120, 120, 90, "#fff", 2, k=2) + dik(1390, 110, 120, 150, "#dcecf5", 2, k=2) + dik(1255, 240, 110, 100, "#f6dfe0", 2, k=2)
    s += "".join(el(a, b, 7, renk="#d63a2f", k=2) for a, b in ((1305, 126), (1450, 118), (1310, 246)))
    s += golge(190, 704, 130) + dik(80, 660, 230, 40, "#3d7ab8", 5) + dik(96, 622, 206, 38, "#d2684a", 5) + dik(84, 588, 214, 34, "#e8b93c", 5) + "".join(cizgi(100, b, 100, b + 24, "#fff", 4, op=.6) for b in (668, 628, 593))
    s += golge(1400, 704, 80) + g(dik(-6, -190, 12, 110, "#e8b93c", 2) + yol("M-6-190L0-212L6-190z", "#f3e2c0"), 1385, 700, 1, -9) + g(dik(-6, -190, 12, 110, "#3d7ab8", 2) + yol("M-6-190L0-212L6-190z", "#f3e2c0"), 1418, 700, 1, 8) + dik(1350, 590, 100, 110, "#7fb5a0", 8)
    # ayak
    s += golge(X, 742, 250) + dik(X - 210, 716, 420, 44, "#a8713f", 8) + yol(f"M{X-210} 728H{X+210}", c="#7f5229", k=2) + yol(f"M{X-90} 716Q{X-40} 690 {X-34} 650H{X+34}Q{X+40} 690 {X+90} 716z", "#b98552") + yol(f"M{X-120} 630Q{X} 700 {X+120} 630L{X+110} 660Q{X} 716 {X-110} 660z", "#a8713f")
    d, u = kureg("#ffe873", "#f7cb2f", "#d9a017"); q = random.Random(9); g_ = lambda n, rr, c: "".join(el(round(X + m * math.cos(t)), round(Y + m * math.sin(t)), round(q.uniform(2.5, 7), 1), round(q.uniform(2, 5), 1), c, "none", 0, .6) for t, m in [(q.uniform(0, 6.28), rr * math.sqrt(q.random())) for _ in range(n)])
    s += d + el(X, Y, r, renk=u, k=4) + kirp(X, Y, r, g_(420, r, "#c9950f") + hacim(X, Y, r, .22))
    kd = [(-.72, -.36, .1, 2), (-.42, -.62, .075, 5), (-.62, .22, .115, 3), (-.36, .66, .085, 7)]
    s += "".join(yol(leke(X + r * a, Y + r * b, r * c, r * c * .85, t, 9, .16), "#4a2f1d", "#2b1a0f", 3) + yol(leke(X + r * a, Y + r * b, r * c * .72, r * c * .6, t, 9, .16), "none", "#8a6242", 2, ek='stroke-dasharray="7 6"') for a, b, c, t in kd)
    L = [(1, "#e6b820", "#f7d048"), (.68, "#dd741d", "#f28f33"), (.34, "#e2dccd", "#fffdf5")]; kes = kesit(X, Y, r, L, .2, .93)
    s += kes
    for o, c, n in ((1, "#c9950f", 230), (.68, "#b9560f", 130), (.34, "#cfc7b4", 40)):
        i = yid(); ic = o * .0 + {1: .7, .68: .36, .34: 0}[o]; P = ""
        for _ in range(n):
            t, m = q.uniform(-1.5, 1.5), q.uniform(ic + .03, o - .03); P += el(round(X + r * m * .93 * math.cos(t)), round(Y + r * m * math.sin(t)), round(q.uniform(2.5, 6), 1), round(q.uniform(2.5, 6), 1), c, "none", 0, .6)
        s += P
    return W, H, s
R["P41"] = p41()
# ---------------- P43 bahçe
def sandalye(x, y, b=1):
    return g(yol("M-34-60L-40 0M34-60L40 0M-22-60L-24-10M22-60L24-10", c=K, k=9) + yol("M-34-60L-40 0M34-60L40 0M-22-60L-24-10M22-60L24-10", c="#8b98a4", k=5) + yol("M-36-66H36L30-52H-30z", "#2f78b7") + yol("M-30-68V-100M30-68V-100", c=K, k=7) + dik(-36, -146, 72, 52, "#3f8fd0", 8), x, y, b)
def p43():
    W, H = 1800, 860; s = gok(W, H, 560, yer="#9ccc74") + bulut(760, 120, .9) + bulut(1330, 90, .7)
    s += yol("M0 560Q200 500 420 545T900 530T1400 540T1800 520V560z", "#86b96a", "none", 0)
    # okul binası
    s += dik(1130, 330, 300, 232, "#f0d9a8") + yol("M1110 332L1280 250L1450 332z", "#c0563f") + "".join(dik(1160 + 66 * i, 370, 44, 56, "#a9d3ea", 3) for i in range(4)) + "".join(dik(1160 + 66 * i, 460, 44, 56, "#a9d3ea", 3) for i in (0, 1, 3)) + dik(1288, 462, 52, 100, "#8a5a36", 3)
    s += gunes(150, 120, 78, 16)
    s += el(1560, 742, 250, 40, "#000", "none", 0, .22) + agac(1600, 730, 520)
    s += "".join(sandalye(1400 + 96 * i, 752, .95) for i in range(4))
    s += teleskop(560, 760, 1.35, "acik", egim=33)
    # masa + filtre
    s += golge(985, 764, 130) + dik(887, 640, 18, 122, "#8a5a36", 2) + dik(1065, 640, 18, 122, "#8a5a36", 2) + dik(855, 618, 260, 24, "#c08a57", 4)
    dg, ug = grad("#f7f9fb", "#98a5b0", "x", "#cfd7de"); s += dg + g(dik(-111, -28, 222, 30, "#aeb9c2", 5) + el(0, -28, 111, 34, ug, K, 4) + el(0, -28, 94, 26, "none", "#8a98a4", 2) + yol("M-66-38Q-30-50 14-50", c="#fff", k=6), 985, 616)
    # yere devrilmiş ekran
    s += g(el(1160, 812, 180, 20, "#000", "none", 0, .15) + yol("M1000 806L1062 752H1262L1230 806z", "#ffffff", K, 5) + yol("M1016 799L1068 759H1248L1221 799z", "none", "#c9d2d9", 2) + yol("M1246 779H1330M1330 779L1372 756M1330 779L1378 779M1330 779L1366 806", c=K, k=11) + yol("M1246 779H1330M1330 779L1372 756M1330 779L1378 779M1330 779L1366 806", c="#8b98a4", k=6), 60, 26)
    r = random.Random(3); s += "".join(yol(f"M{a} {b}q-3-12-8-16M{a} {b}q1-14 0-20M{a} {b}q4-10 9-14", c="#6fa550", k=3) for a, b in [(r.randint(20, 1780), r.randint(600, 850)) for _ in range(34)] if not (330 < a < 1140 and b < 780) and not (980 < a < 1400 and b > 740))
    return W, H, s
R["P43"] = p43()
# ---------------- P49 üstten masa
def p49():
    W, H = 1700, 820; q = random.Random(2); s = dik(0, 0, W, H, "#dcb88c", c="none", k=0) + "".join(cizgi(0, 164 * i, W, 164 * i, "#b88f5f", 3) for i in range(1, 5)) + "".join(yol(f"M{q.randint(0,1500)} {q.randint(10,810)}q80-10 170 0t160 4", c="#c7a072", k=2) for _ in range(34))
    G = lambda d, x=8, y=12: yol(d, "#000", "none", 0, .16, f'transform="translate({x},{y})"')
    # köpük yarım küreler: biri kesik yüzü yukarı, öteki kubbesi yukarı
    nok = lambda x, y, r, n, c: "".join(el(round(x + m * math.cos(t)), round(y + m * math.sin(t)), q.uniform(5, 9), renk="none", c=c, k=1.6, op=.8) for t, m in [(q.uniform(0, 6.28), r * math.sqrt(q.random())) for _ in range(n)])
    s += el(228, 236, 158, renk="#000", c="none", k=0, op=.16) + el(218, 222, 158, renk="#e3e8ec", k=4) + el(218, 222, 148, renk="#fbfcfd", c="#b9c4cd", k=2) + nok(218, 222, 138, 90, "#cfd8de")
    dk, uk = kureg("#ffffff", "#f1f4f6", "#aab7c2")   # yan yatmış yarım: kubbe solda, kesik yüz sağa bakar
    s += dk + el(575, 262, 150, 146, "#000", "none", 0, .16) + g(yol("M40-156A156 156 0 0 0 40 156z", uk, K, 4) + nok(-30, 0, 66, 34, "#c3ced6") + yol("M-92-60Q-70-108-24-128", c="#fff", k=11) + el(40, 0, 62, 156, "#fbfcfd", K, 4) + el(40, 0, 54, 146, "none", "#b9c4cd", 2) + "".join(el(round(40 + 48 * m * math.cos(t)), round(136 * m * math.sin(t)), 4, 7, "none", "#cfd8de", 1.6) for t, m in [(q.uniform(0, 6.28), math.sqrt(q.random())) for _ in range(46)]), 575, 228, 1, 14)
    # hamurlar
    def hamur(x, y, c, k, a, don, b=1.22):
        return g(dik(-112 + 8, -72 + 14, 224, 148, "#000", 26, "none", 0, .16) + yol("M-104-66Q0-80 100-68Q116-60 112 0T102 68Q0 80-98 70Q-116 60-112 0T-104-66z", c) + yol("M-104 40Q0 60 106 38Q108 62 102 68Q0 80-98 70Q-110 62-104 40z", k, "none", 0, .6) + yol("M-84-46Q-20-58 50-52", c=a, k=9, op=.8) + cizgi(-44, -56, -44, 44, k, 3, op=.7) + cizgi(34, -58, 34, 46, k, 3, op=.7), x, y, b, don)
    s += hamur(930, 165, "#ffd93b", "#d6a910", "#fff3a8", -6) + hamur(1060, 390, "#f58d2b", "#c4630f", "#ffc88a", 9)
    # keçe
    s += g(dik(10, 14, 300, 240, "#000", 4, "none", 0, .2) + dik(0, 0, 300, 240, "#23262b", 4) + dik(10, 10, 280, 220, "none", 2, "#474c54", 2, ek='stroke-dasharray="3 7"') + yol("M300 240L252 240Q270 214 300 200z", "#4a4f57"), 1300, 70, 1, 5)
    # karton taban (ortası delik)
    s += g(dik(10, 14, 380, 270, "#000", 6, "none", 0, .16) + dik(0, 0, 380, 270, "#c49a63", 6) + "".join(cizgi(8, 18 * i, 372, 18 * i, "#ad834e", 1.5, op=.6) for i in range(1, 15)) + el(190, 135, 22, renk="#5b4128", k=4) + yol("M172 128Q178 116 190 114", c="#2f1f10", k=4), 90, 460, 1, -3)
    # çubuk, makas, boncuk dünya
    s += g(dik(6, 14, 640, 18, "#000", 9, "none", 0, .16) + dik(0, 0, 640, 18, "#ecd09c", 9) + cizgi(20, 6, 610, 6, "#fff", 3, op=.6) + yol("M90 12q60-5 130 0M320 12q60-4 160 0", c="#b9935a", k=2), 560, 690, 1, -7)
    s += g(makas(0, 0, 1.25, 0).replace("", ""), 1450, 610, 1, 62) + el(727, 556, 24, 22, "#000", "none", 0, .18) + dunya(720, 545, 26, 20, 15, bulut=False, k=3)
    return W, H, s
R["P49"] = p49()
bas(__file__, R)
