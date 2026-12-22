import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
from ortak import _koyu, _acik, _kap
R = {}
def agac_ust(x, y, r=60, renk="#4f9446", t=1):
    q = random.Random(t); n = 9; f = q.random(); p = [(x + r * math.cos(f + i * 2 * math.pi / n), y + r * math.sin(f + i * 2 * math.pi / n)) for i in range(n)]
    d = f"M{p[0][0]:.0f} {p[0][1]:.0f}" + "".join(f"A{r*.42:.0f} {r*.42:.0f} 0 0 1 {a:.0f} {b:.0f}" for a, b in p[1:] + p[:1])
    s = el(x + r * .16, y + r * .22, r * 1.1, renk="#000", c="none", k=0, op=.16) + yol(d + "z", renk, "#2f5f2c", 3)
    return s + "".join(yol(f"M{x+r*a:.0f} {y+r*b:.0f}q{r*.16:.0f} {-r*.2:.0f} {r*.34:.0f} 0", c=c, k=max(2, r * .06), op=.8) for a, b, c in ((-.6, -.3, "#8cc47c"), (-.1, -.55, "#8cc47c"), (.25, -.1, "#3a7434"), (-.35, .15, "#8cc47c"), (.05, .5, "#3a7434"), (-.65, .45, "#3a7434"), (.3, .35, "#3a7434")))
def spline(p, adim=14):  # Catmull-Rom; eşit aralıklı (x, y, açı)
    q = [p[0]] + p + [p[-1]]; o = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for k in range(60):
            t = k / 60; o.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    o.append(p[-1]); r = []; yolu = 0; son = 0
    for (x1, y1), (x2, y2) in zip(o, o[1:]):
        yolu += math.hypot(x2 - x1, y2 - y1)
        if yolu - son >= adim: r.append((x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)))); son = yolu
    return r, yolu
def noktalar(p): return "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b, _ in spline(p, 6)[0])

# ---- P02 gösterge paneli
def p02(pus):
    W, H = 880, 640; d, u = grad("#56616c", "#2b333c"); s = gok(W, 170, 130, "#a9d8f0", "#e8f5fb", "#9aa88f") + d + yol(f"M0 150Q440 70 880 150V640H0z", u, k=5) + yol("M0 172Q440 92 880 172", c="#8b98a4", k=4, op=.6)
    cx, cy, r = (270 if pus else 440), 350, 178
    s += el(cx, cy + 6, r + 22, renk="#1b2127", k=4) + el(cx, cy, r + 10, renk="#c5ced5", k=3) + el(cx, cy, r, renk="#f7f9fa", k=3)
    for i in range(41):
        a = math.radians(-225 + 270 * i / 40); q = r - 12; l = 34 if i % 5 == 0 else 18; s += cizgi(cx + q * math.cos(a), cy + q * math.sin(a), cx + (q - l) * math.cos(a), cy + (q - l) * math.sin(a), K, 6 if i % 5 == 0 else 3)
    s += cokgen([(cx - 9, cy + 34), (cx - 4, cy - r + 34), (cx + 4, cy - r + 34), (cx + 9, cy + 34)], "#d9322b", "#7c1717", 2.5) + el(cx, cy, 22, renk="#2b333c", k=3) + el(cx - 5, cy - 6, 6, renk="#8b98a4", c="none", k=0)
    if pus:
        x, y, r = 650, 360, 140; s += el(x, y + 6, r + 20, renk="#1b2127", k=4) + el(x, y, r + 9, renk="#c9a24a", k=3) + el(x, y, r, renk="#fdf8ea", k=3) + el(x, y, r - 22, renk="none", c="#8b7a4d", k=2)
        s += "".join(cizgi(x + (r - 6) * math.cos(a), y + (r - 6) * math.sin(a), x + (r - (22 if i % 9 == 0 else 14)) * math.cos(a), y + (r - (22 if i % 9 == 0 else 14)) * math.sin(a), K, 4 if i % 9 == 0 else 2) for i, a in enumerate(k * math.pi / 18 for k in range(36)))
        for n, R1, R2, c1, c2 in ((45, 72, 20, "#b9c6cf", "#e8edf0"), (0, 108, 24, "#6b7f95", "#dfe6ec")):
            for k in range(4):
                a = math.radians(n + 90 * k); t = (x + R1 * math.cos(a), y + R1 * math.sin(a)); s += "".join(cokgen([(x, y), (round(x + R2 * math.cos(a + z * math.pi / 4), 1), round(y + R2 * math.sin(a + z * math.pi / 4), 1)), (round(t[0], 1), round(t[1], 1))], c, K, 1.8) for z, c in ((-1, c1), (1, c2)))
        s += cokgen([(x - 13, y), (x, y - 114), (x + 13, y)], "#d9322b", K, 3) + cokgen([(x - 13, y), (x, y + 114), (x + 13, y)], "#ffffff", K, 3) + el(x, y, 11, renk="#c9a24a")
    # direksiyonun üst kenarı
    return s + yol("M150 660C190 560 690 560 730 660", c="#14191e", k=44) + yol("M150 656C190 552 690 552 730 656", c="#4a5560", k=6)
R["P02"] = paneller([p02(0), p02(1)], 880, 640)

# ---- P08 dönme dolap
def p08(kir):
    W, H = 600, 720; d, u = grad("#2f3f73", "#f2a77c", "y", "#7d6aa0"); s = d + dik(0, 0, W, 600, u, c="none", k=0) + yildizlar(W, 210, 26, 3) + yol("M0 600V540h50v-30h60v40h40v-60h20l20-26 20 26h20v70h200v-30h50v-34h70v54h50v90z", "#5b5480", "none", 0) + dik(0, 600, W, 120, "#5f7f5b", c="none", k=0) + cizgi(0, 600, W, 600, K, 2.5) + yol("M160 720L240 604H400L480 720z", "#cbb58e", "#8f7a55", 2.5)
    cx, cy, r = 320, 318, 212
    s += cizgi(cx, cy, cx - 130, 618, K, 24) + cizgi(cx, cy, cx + 130, 618, K, 24) + cizgi(cx, cy, cx - 130, 618, "#c5ced5", 16) + cizgi(cx, cy, cx + 130, 618, "#c5ced5", 16) + dik(cx - 170, 612, 340, 18, "#6b7782", 4)
    s += "".join(el(cx, cy, q, renk="none", c=c, k=k) for q, c, k in ((r, K, 13), (r, "#f2c94c", 7), (r - 34, K, 8), (r - 34, "#f2c94c", 4)))
    A = [math.pi / 2 + i * math.pi / 4 for i in range(8)]
    s += "".join(cizgi(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a), "#f2c94c", 5) for a in A) + "".join(el(cx + r * math.cos(a), cy + r * math.sin(a), 5, renk="#fff6c9", c="none", k=0) for a in (k * math.pi / 24 for k in range(48))) + el(cx, cy, 30, renk="#d98f3a", k=4) + el(cx, cy, 13, renk="#fff6c9")
    for i, a in enumerate(A):
        x, y = cx + r * math.cos(a), cy + r * math.sin(a); c = "#e0322b" if i == kir else "#ffffff"
        s += cizgi(x, y, x, y + 14, K, 6) + yol(f"M{x-34:.0f} {y+24:.0f}Q{x:.0f} {y-2:.0f} {x+34:.0f} {y+24:.0f}z", c, k=3.5) + dik(x - 27, y + 24, 54, 22, "#ffe9a8", 0, k=3) + cizgi(x, y + 24, x, y + 46, K, 3) + yol(f"M{x-32:.0f} {y+46:.0f}H{x+32:.0f}L{x+26:.0f} {y+70:.0f}Q{x:.0f} {y+78:.0f} {x-26:.0f} {y+70:.0f}z", c, k=3.5)
    # sokak lambası (sabit)
    return s + dik(48, 640, 44, 16, "#2b333c", 3) + dik(64, 330, 12, 312, "#3b4654", 2, k=2.5) + el(70, 296, 40, renk="#ffe89a", c="none", k=0, op=.4) + yol("M50 322L42 276H98L90 322z", "#fff2b8", k=3.5) + yol("M36 276L70 250L104 276z", "#3b4654", k=3.5)
R["P08"] = paneller([p08(0), p08(4), p08(0)], 600, 720)

# ---- P12 kavisli yol
def p12():
    W, H = 1700, 900; s = dik(0, 0, W, H, "#a5cc86", c="none", k=0) + yol("M0 0H760C700 120 560 260 380 300S120 330 0 400z", "#b9d99a", "none", 0) + yol("M1330 900C1360 700 1480 560 1700 520V900z", "#93bf74", "none", 0)
    s += yol("M250 200C330 110 520 90 640 160S760 330 640 380S330 420 260 350S190 260 250 200z", "#7cc4e6", "#4d8fb0", 4) + yol("M330 220q40-20 90 0M450 300q50-20 110 0M340 330q30-12 60 0", c="#fff", k=5, op=.8)
    s += g("".join(dik(0, i * 30, 250, 26, "#e6cf86" if i % 2 else "#d6ba66", 3, "#a88e45", 2) for i in range(8)), 1440, 100, 1, 8)
    yl = "M-20 720H880A360 360 0 0 0 1240 360V-20"
    s += yol(yl, c="#5d6a4f", k=150).replace('stroke-linecap="round"', 'stroke-linecap="butt"') + yol(yl, c="#8e959b", k=140) + yol(yl, c="#fff", k=120) + yol(yl, c="#8e959b", k=112) + yol(yl, c="#fff", k=6, ek='stroke-dasharray="36 28"')
    rr = 360 + 33; a45 = math.sqrt(.5)
    s += araba_ust(360, 753, 150) + araba_ust(880 + rr * a45, 360 + rr * a45, 150, don=-45) + araba_ust(1273, 170, 150, don=-90)
    for x, y, r, t in ((90, 110, 62, 1), (100, 560, 56, 2), (560, 540, 64, 3), (760, 520, 50, 4), (900, 180, 72, 5), (1040, 90, 52, 6), (820, 340, 44, 7), (180, 850, 46, 8), (700, 860, 50, 9), (1500, 500, 66, 10), (1620, 640, 58, 11), (1440, 780, 70, 12), (1080, 850, 48, 13), (1640, 420, 40, 14)): s += agac_ust(x, y, r, "#4f9446" if t % 3 else "#6aa552", t)
    return W, H, s + isaret("yildiz", 360, 605, b=36) + isaret("ucgen", 1050, 525, b=36) + isaret("daire", 1390, 170, b=32) 
R["P12"] = p12()

# ---- P21 dağ
def p21():
    W, H = 1700, 1000; s = gok(W, H, 860, "#8ec9ee", "#eaf6fb", "#93c572") + gunes(190, 150, 56) + bulut(560, 150, 1) + bulut(980, 90, .7) + bulut(1590, 260, .7)
    s += yol("M0 860L180 640L330 720L520 560L760 860zM1200 860L1540 420L1700 560V860z", "#b5cfdc", "#93b2c2", 2)
    s += yol("M250 880C420 800 520 700 660 620C800 540 900 500 1010 420C1110 350 1190 270 1290 236Q1400 214 1500 250C1580 340 1640 520 1720 600V1010H250z", "#7fb163", "#48743a", 5)
    s += yol("M1290 236Q1400 214 1500 250C1540 300 1570 360 1610 440C1500 420 1480 330 1400 330S1300 300 1210 300z", "#96c37a", "none", 0) + yol("M0 880C300 850 900 930 1700 880V1000H0z", "#93c572", "#5f8f4a", 3)
    P = [(262, 868), (820, 868), (560, 758), (1160, 770), (770, 640), (1400, 650), (980, 520), (1510, 520), (1160, 400), (1500, 380), (1310, 286), (1392, 250)]
    d = f"M{P[0][0]} {P[0][1]}"
    for i in range(1, len(P) - 1):
        (a, b), (c, e), (f, h) = P[i - 1], P[i], P[i + 1]; u = lambda p, q, m: (p[0] + (q[0] - p[0]) * m / math.hypot(q[0] - p[0], q[1] - p[1]), p[1] + (q[1] - p[1]) * m / math.hypot(q[0] - p[0], q[1] - p[1]))
        k1, k2 = u((c, e), (a, b), 34), u((c, e), (f, h), 34); d += f"L{k1[0]:.0f} {k1[1]:.0f}Q{c} {e} {k2[0]:.0f} {k2[1]:.0f}"
    d += f"L{P[-1][0]} {P[-1][1]}"
    s += yol(d, c="#5d3a20", k=24) + yol(d, c="#b98352", k=17)
    r = random.Random(3)
    for x, y, h in ((690, 725, 80), (930, 715, 74), (1290, 730, 84), (1560, 660, 86), (1500, 760, 92), (1060, 600, 66), (1250, 590, 66), (1630, 760, 96), (1330, 470, 56), (940, 860, 88), (1360, 850, 96), (500, 835, 64), (1130, 860, 80)): s += g(dik(-7, -14, 14, 16, "#8a5a36", k=2.5) + cokgen([(-34, -12), (0, -62), (34, -12)], "#2f7a48") + cokgen([(-28, -40), (0, -84), (28, -40)], "#38894f") + cokgen([(-20, -66), (0, -104), (20, -66)], "#449a5c"), x, y, h / 104)
    # teleferik hattı: istasyondan eve düz
    x1, y1, x2, y2 = 190, 690, 1350, 170
    s += dik(60, 730, 210, 150, "#e8d2a8", 3, k=4.5) + cokgen([(36, 734), (165, 650), (294, 734)], "#a83a3a", k=4.5) + dik(84, 780, 62, 60, "#cfe8f4", 3, k=3.5) + dik(180, 776, 60, 104, "#8a5a36", 3, k=3.5) + dik(182, 664, 16, 60, "#6b7782") + el(x1, y1 - 4, 24, renk="#d9a441", k=4)
    s += dik(1338, 150, 16, 100, "#6b7782") + el(x2, y2 - 4, 20, renk="#d9a441", k=4)
    s += dik(1392, 168, 130, 86, "#a9743f", 2, k=4.5) + "".join(cizgi(1394, 168 + i * 17, 1520, 168 + i * 17, "#7a4f28", 3) for i in range(1, 5)) + cokgen([(1372, 172), (1457, 104), (1542, 172)], "#7c3b2a", k=4.5) + dik(1408, 200, 32, 54, "#5d3a20", 2, k=3) + dik(1462, 194, 40, 32, "#ffe9a8", 2, k=3)
    s += cizgi(x1, y1 - 28, x2, y2 - 24, K, 5)
    t = .5; cx, cy = x1 + (x2 - x1) * t, y1 - 28 + (y2 - 24 - y1 + 28) * t
    s += el(cx, cy, 9, renk="#56616c") + cizgi(cx, cy, cx, cy + 34, K, 8) + dik(cx - 48, cy + 32, 96, 78, "#e0322b", 14, k=4.5) + dik(cx - 38, cy + 44, 34, 34, "#cfe8f4", 5, k=3) + dik(cx + 4, cy + 44, 34, 34, "#cfe8f4", 5, k=3)
    return W, H, s
R["P21"] = p21()

# ---- P37 buz pisti (üstten)
def patenci(x, y, don, c):
    s = el(4, 6, 40, 42, "#000", "none", 0, .15) + dik(-26, -24, 62, 9, "#8b98a4", 4, k=2) + dik(-26, 15, 62, 9, "#8b98a4", 4, k=2) + yol("M-22 -28H18Q32 -20 18 -11H-22zM-22 28H18Q32 20 18 11H-22z", "#3b4654", k=2.5)
    s += yol("M-14 -40C2 -52 22 -48 34 -40L30 -26C18 -30 6 -28 0 -24zM-14 40C2 52 22 48 34 40L30 26C18 30 6 28 0 24z", c, k=3) + el(35, -33, 8, renk=TEN, c=TENK, k=2) + el(35, 33, 8, renk=TEN, c=TENK, k=2) + yol("M-20 0C-22 -40-4 -46 6 -36C14 -20 14 20 6 36C-4 46-22 40-20 0z", c, k=3)
    s += yol("M16 -11Q30 0 16 11z", _koyu(c), k=2.5) + el(0, 0, 22, renk=_acik(c, .3), k=3.5) + "".join(yol(f"M-17 {q}Q0 {q*1.35} 17 {q}", c=_koyu(c), k=3.5) for q in (-9, 0, 9))
    return g(s, x, y, 1.3, don)
def p37(son):
    W, H, cx, cy, r = 840, 720, 420, 360, 312; q = random.Random(2); s = dik(0, 0, W, H, "#cbb58e", c="none", k=0) + el(cx + 6, cy + 8, r + 24, renk="#000", c="none", k=0, op=.15) + el(cx, cy, r + 24, renk="#e0574f", k=4) + el(cx, cy, r + 8, renk="#ffffff", k=3) + el(cx, cy, r, renk="#dcf0f9", c="#8cbcd6", k=3)
    s += "".join(yol(f"M{cx+a} {cy+b}q{c} {-c*.3:.0f} {c*2} 0", c="#fff", k=4) for a, b, c in ((-170, -90, 50), (30, -150, 60), (-60, 40, 70), (90, 90, 45), (-180, 120, 40), (60, -30, 40)))
    R_ = 238; L, D = cx - R_, cx + R_
    if son: s += "".join(yol(f"M{L} {cy}A{R_} {R_} 0 0 {f} {D} {cy}", c=c, k=9, ek='stroke-dasharray="1 0"') for f, c in ((1, "#2f9d5b"), (0, "#7d4fb0")))
    s += el(L, cy, 20, renk="#e0322b", k=3.5) + el(D, cy, 20, renk="#ffd21f", k=3.5)
    if son: return s + patenci(D - 2, cy - 88, 82, "#3fae68") + patenci(D - 2, cy + 88, -82, "#8f62c4")
    return s + patenci(L + 2, cy - 88, -82, "#3fae68") + patenci(L + 2, cy + 88, 82, "#8f62c4")
R["P37"] = paneller([p37(0), p37(1)], 840, 720)

# ---- P44 tırtıl
def tirtil(x, y, bas):  # merkez (x,y), çubuğun sağ yanında; bas: -1 başı yukarı, 1 aşağı. boy 150
    s = ""
    for i in range(7):
        yy = 62 - i * 20; s += cizgi(-8, yy, -26, yy + 4, "#8a5a1e", 6)
    for i in range(7): yy = 62 - i * 20; s += el(4 + (3 if i % 2 else 0), yy, 23 if i else 18, 15, "#8cc63f" if i % 2 else "#a5d65a", "#3f6b1e", 3.5) + el(14, yy - 2, 4, renk="#f2c21c", c="#3f6b1e", k=1.5)
    s += yol("M10 -76Q16 -98 30 -98M2 -78Q-2 -100 8 -106", c="#3f6b1e", k=4) + el(30, -98, 5, renk="#d9443a", k=2) + el(9, -107, 5, renk="#d9443a", k=2) + el(6, -66, 25, 21, "#7ab332", "#3f6b1e", 3.5) + el(17, -72, 7, 8, "#fff", k=2) + el(19, -73, 3.5, renk=K, c="none", k=0) + yol("M14 -56q8 4 14-2", c="#3f6b1e", k=3)
    return f'<g transform="translate({x},{y}) scale(1,{-bas})">{s}</g>'
def p44(t):
    W, H = 520, 800; s = gok(W, H, 610, "#cdeaf6", "#f3fafc", "#a5cc86") + bulut(110, 120, .6) + "".join(yol(f"M{a} 640C{a-6} 600 {a-16} 590 {a-22} 570M{a} 640C{a+2} 600 {a+4} 580 {a+4} 556M{a} 640C{a+6} 604 {a+16} 596 {a+26} 580", c="#5b9a4b", k=5) for a in (60, 150, 390, 470))
    s += yol("M-10 690C80 660 180 700 260 676S440 664 530 690V810H-10z", "#8a6242", "#5d3a20", 4) + "".join(el(a, b, c, c * .6, "#6e4a30", "#4d3320", 2) for a, b, c in ((60, 740, 12), (150, 770, 16), (330, 750, 11), (430, 730, 14), (480, 780, 12), (240, 785, 10)))
    x = 250; ust, alt = 90, 690; s += yol(f"M{x-15} {alt+22}V{ust}Q{x} {ust-12} {x+15} {ust}V{alt+22}z", "#c99a6b", k=4.5) + yol(f"M{x-5} {ust+20}q8 120-2 240t4 300M{x+6} {ust+60}q-6 90 0 170", c="#8f5b30", k=2.5) + yol(f"M{x-46} {alt+10}Q{x} {alt-14} {x+46} {alt+10}Q{x+60} {alt+30} {x} {alt+34}T{x-46} {alt+10}z", "#8a6242", "#5d3a20", 3)
    or_ = (ust + alt) / 2; s += yol(f"M{x-14} {or_}C{x-60} {or_-44} {x-92} {or_-26} {x-80} {or_}S{x-50} {or_+30} {x-14} {or_}zM{x-16} {or_+2}L{x-64} {or_+62}L{x-44} {or_+60}L{x-34} {or_+74}L{x-8} {or_+6}z", "#e0322b", "#7c1717", 3) + dik(x - 19, or_ - 11, 38, 22, "#e0322b", 5, "#7c1717", 3)
    return s + {1: tirtil(x + 40, alt - 76, -1), 2: tirtil(x + 40, ust + 80, -1), 3: tirtil(x + 40, or_, 1)}[t]
R["P44"] = paneller([p44(1), p44(2), p44(3)], 520, 800)

# ---- P48 raylar (üstten)
def lok(x, y, don, b=1):
    s = dik(-52, -20, 110, 48, "#000", 8, "none", 0, .18) + dik(-56, -25, 44, 50, "#2f78b7", 5, k=3.5) + dik(-50, -19, 32, 38, "#6fa9d9", 4, k=2) + dik(-12, -18, 62, 36, "#d9443a", 10, k=3.5) + cizgi(-6, -8, 40, -8, "#fff", 4, op=.5) + el(34, 0, 9, renk="#3b4654") + el(8, 0, 6, renk="#f2c21c", k=2.5) + yol("M50 -18Q66 0 50 18z", "#3b4654", k=3)
    return g(s, x, y, b, don)
def rayyol(f, L, n=None):
    """f(s, o): yay uzunluğu s'de, dışa o kadar ötelenmiş nokta."""
    n = n or int(L / 27); s = ""
    for i in range(n + 1): a, b = f(L * i / n, -30), f(L * i / n, 30); s += cizgi(*a, *b, "#4d3320", 14) + cizgi(*a, *b, "#a9743f", 9)
    for o in (-17, 17): d = "M" + "L".join("%.1f %.1f" % f(L * i / 120, o) for i in range(121)); s += yol(d, c=K, k=10) + yol(d, c="#c5ced5", k=5)
    return s
def hali(t):
    a, b, c = (("#c9796b", "#f1d9b0", "#8f4438"), ("#7fa8a0", "#f3ead0", "#3f6e66"), ("#c9a75e", "#f7efd8", "#8a6a2c"))[t]
    s = dik(0, 0, 620, 560, "#d8bf98", c="none", k=0) + dik(24, 28, 572, 504, a, 4, k=4) + dik(42, 46, 536, 468, "none", 2, b, 6) + dik(56, 60, 508, 440, "none", 2, c, 3)
    return s + "".join(cizgi(30 + i * 14, 28 + (0 if u else 504), 30 + i * 14, 16 + (0 if u else 528), b, 4) for i in range(41) for u in (0, 1))
def p48():
    c = hali(0) + rayyol(lambda s, o: (310 + (172 + o) * math.cos(s / 172 + math.pi / 2), 280 + (172 + o) * math.sin(s / 172 + math.pi / 2)), 2 * math.pi * 172, 36) + lok(310, 452, 0)
    d = hali(1) + rayyol(lambda s, o: (75 + s, 280 + o), 470) + lok(140, 280, 0)
    r = 105; d1 = 250
    def u(s, o):
        if s <= d1: return 95 + s, 280 - r - o
        if s <= d1 + math.pi * r: a = -math.pi / 2 + (s - d1) / r; return 95 + d1 + (r + o) * math.cos(a), 280 + (r + o) * math.sin(a)
        return 95 + d1 - (s - d1 - math.pi * r), 280 + r + o
    e = hali(2) + rayyol(u, 2 * d1 + math.pi * r) + lok(160, 280 - r, 0)
    return paneller([c, d, e], 620, 560)
R["P48"] = p48()

# ---- P51 izler
def ayakkabi(x, y, don, yan): return g(yol("M-20 0C-22 -9-10 -10-4 -7C4 -9 20 -11 24 0C20 11 4 9-4 7C-10 10-22 9-20 0z", "#7c3f6a", "#4d2340", 2) + cizgi(-7, -7, -7, 7, "#f0dcea", 2.5) + cizgi(8, -6, 8, 6, "#f0dcea", 2) + cizgi(14, -6, 14, 6, "#f0dcea", 2), x, y, .95, don)
def pati(x, y, don): return g(yol("M-10 0C-10 -9 2 -11 4 -5Q6 0 4 5C2 11-10 9-10 0z", "#5d3a20", "none", 0) + "".join(el(a, b, 4.6, 3.4, "#5d3a20", "none", 0) for a, b in ((3, -12), (12, -5), (12, 5), (3, 12))), x, y, 1, don)
def p51():
    W, H = 1720, 860; r = random.Random(5); s = dik(0, 0, W, H, "#b9d99a", c="none", k=0) + "".join(yol(f"M{a} {b}l-4-10M{a} {b}l5-9", c="#8fb873", k=2.5) for a, b in ((r.randint(20, 1700), r.randint(20, 840)) for _ in range(120)))
    s += dik(0, 0, W, 56, "#d5cdbd", k=3) + "".join(cizgi(a, 0, a, 56, "#a99c84", 2) for a in range(60, W, 90))
    T1, T2, C = (600, 270), (950, 640), (1260, 270)
    P = [(300, 460), (400, 330), (470, 170), (610, 130), (740, 210), (760, 380), (790, 560), (830, 740), (960, 790), (1090, 730), (1110, 560), (1080, 380), (1100, 200), (1230, 120), (1400, 150), (1460, 290), (1450, 400)]
    iz, L1 = spline(P, 27)
    for i, (x, y, a) in enumerate(iz): q = 9 if i % 2 else -9; b = math.radians(a + 90); s += pati(round(x + q * math.cos(b), 1), round(y + q * math.sin(b), 1), round(a, 1))
    x0, x1 = 310, 1400; n = 24
    for i in range(n + 1): s += ayakkabi(round(x0 + (x1 - x0) * i / n), 470 + (11 if i % 2 else -11), 0, 1)
    s += agac_ust(*T1, 92, "#4f9446", 3) + agac_ust(*T2, 98, "#5b9a4b", 6)
    s += el(C[0], C[1], 120, 84, "#8a6242", k=4) + "".join(el(C[0] + 120 * math.cos(t), C[1] + 84 * math.sin(t), 11, 9, "#d5cdbd", k=2.5) for t in (k * math.pi / 14 for k in range(28)))
    for i in range(17):
        a, b = C[0] + r.randint(-80, 80), C[1] + r.randint(-48, 48); c = ["#e0574f", "#f2c21c", "#ffffff", "#c46fc0"][i % 4]; s += el(a - 9, b + 9, 11, 6, "#4f9446", "none", 0) + "".join(el(a + 8 * math.cos(t), b + 8 * math.sin(t), 6, renk=c, c=_koyu(c), k=1.5) for t in (k * 2 * math.pi / 5 for k in range(5))) + el(a, b, 5, renk="#d98f12", k=1.5)
    # kulübe (üstten hafif önden)
    s += dik(100, 404, 180, 168, "#000", 4, "none", 0, .15) + dik(92, 380, 180, 170, "#ffffff", 3, k=4.5) + cokgen([(76, 372), (150, 330), (290, 330), (290, 460), (76, 460)], "none", "none", 0) + dik(74, 360, 208, 58, "#d9d2c4", 3, k=4) + dik(74, 412, 208, 56, "#c3baa8", 3, k=4) + "".join(cizgi(74 + i * 26, 362, 74 + i * 26, 466, "#a49a86", 2) for i in range(1, 8)) + dik(70, 406, 216, 12, "#f4f0e6", 4, k=3.5) + yol("M150 550V512A32 32 0 0 1 214 512V550z", "#3b2f28", k=4) + "".join(cizgi(94, 486 + i * 22, 148, 486 + i * 22, "#c5ced5", 2) + cizgi(216, 486 + i * 22, 270, 486 + i * 22, "#c5ced5", 2) for i in range(3))
    # top
    d, u = grad("#ffffff", "#c9d2d9", "r"); X, Y = 1480, 470; s += golge(X + 6, Y + 44, 50) + d + el(X, Y, 48, renk=u, k=4) + yol(f"M{X-46} {Y-12}Q{X} {Y-40} {X+46} {Y-12}M{X-46} {Y+12}Q{X} {Y+40} {X+46} {Y+12}", c="#d9322b", k=11) + el(X, Y, 48, renk="none", k=4) + yol(f"M{X-26} {Y-22}q8-12 20-14", c="#fff", k=6)
    return W, H, s
R["P51"] = p51()

# ---- P56 okul bahçesi masası
def p56():
    W, H = 1740, 900; s = gok(W, 330, 200, "#a9d8f0", "#eef8fc", "#8fb873") + dik(330, 40, 1080, 170, "#e8b98a", k=4) + dik(310, 26, 1120, 24, "#a83a3a", 3, k=3.5) + "".join(dik(380 + i * 110, 74, 70, 62, "#cfe8f4", 2, k=3) for i in range(9) if i != 4) + dik(806, 90, 96, 120, "#8a5a36", 3, k=3.5) + agac(170, 214, 170) + agac(1580, 214, 180)
    s += dik(0, 210, W, H - 210, "#c3c8cb", c="none", k=0) + cizgi(0, 210, W, 210) + "".join(cizgi(870 + (a - 870) * .55, 210, a + (a - 870) * 1.1, 900, "#a9b0b5", 2) for a in range(-700, 2500, 220)) + cizgi(0, 270, W, 270, "#a9b0b5", 2)
    s += cokgen([(130, 350), (1610, 350), (1720, 800), (20, 800)], "#d3a070", k=5) + dik(20, 800, 1700, 44, "#b98352", 3, k=5) + dik(70, 844, 60, 60, "#8f6238", k=4) + dik(1610, 844, 60, 60, "#8f6238", k=4) + "".join(yol(f"M{122-i*22} {430+i*92}C500 {416+i*92} 1100 {446+i*92} {1616+i*22} {428+i*92}", c="#b07c48", k=2.5) for i in range(4))
    # kurmalı araba + anahtar
    x, y = 400, 540; s += araba(x, y, 330, "#3f86d0") + cizgi(x - 164, y - 58, x - 206, y - 58, K, 12) + cizgi(x - 164, y - 58, x - 206, y - 58, "#d9b13b", 6) + yol(f"M{x-206} {y-58}C{x-214} {y-104} {x-262} {y-104} {x-246} {y-68}Q{x-238} {y-58} {x-246} {y-48}C{x-262} {y-12} {x-214} {y-12} {x-206} {y-58}z", "#d9b13b", k=4)
    # kronometre
    x, y = 850, 486; s += golge(x, y + 98, 90) + dik(x - 13, y - 116, 26, 32, "#8b98a4", 4) + dik(x - 24, y - 128, 48, 18, "#c5ced5", 5) + g(dik(-9, -110, 18, 22, "#8b98a4", 3), x, y, 1, 42) + el(x, y, 94, renk="#d9443a", k=4.5) + el(x, y, 76, renk="#fff", k=3.5) + "".join(cizgi(x + 70 * math.sin(a), y - 70 * math.cos(a), x + (54 if i % 5 == 0 else 62) * math.sin(a), y - (54 if i % 5 == 0 else 62) * math.cos(a), K, 4 if i % 5 == 0 else 2) for i, a in enumerate(k * math.pi / 30 for k in range(60))) + cizgi(x, y + 14, x, y - 52, "#d9443a", 5) + el(x, y, 7, renk=K, k=0)
    # pusula
    x, y = 1290, 500; s += golge(x + 4, y + 62, 118) + yol(f"M{x-112} {y}V{y+22}A112 62 0 0 0 {x+112} {y+22}V{y}z", "#b98a2c", k=4.5) + el(x, y, 112, 62, "#d9b13b", k=4.5) + el(x, y, 92, 49, "#fdf8ea", k=3) + "".join(cizgi(x + 86 * math.cos(a), y + 45 * math.sin(a), x + 74 * math.cos(a), y + 38 * math.sin(a), K, 3) for a in (k * math.pi / 8 for k in range(16))) + cokgen([(x - 14, y - 9), (x + 58, y - 26), (x + 14, y + 9)], "#d9322b", K, 2.5) + cokgen([(x + 14, y + 9), (x - 58, y + 26), (x - 14, y - 9)], "#c5d3de", K, 2.5) + el(x, y, 6, renk="#56616c", k=2)
    # şerit metre: bir bölümü açık
    s += dik(404, 706, 620, 36, "#f6d64e", 3) + "".join(cizgi(416 + i * 12, 707, 416 + i * 12, 707 + (22 if i % 5 == 0 else 13), K, 2.2) for i in range(50)) + dik(1010, 700, 12, 48, "#8b98a4", 2) + golge(330, 748, 100) + dik(240, 580, 176, 168, "#2f8f8a", 34, k=5) + el(326, 662, 56, renk="#e9f3f2", k=4) + el(326, 662, 22, renk="#c5ced5") + dik(396, 700, 24, 48, "#26716d", 4)
    # bant rulosu
    x, y = 1210, 690; s += golge(x, y + 56, 110) + yol(f"M{x-104} {y}V{y+34}A104 44 0 0 0 {x+104} {y+34}V{y}z", "#c94f86", k=4.5) + el(x, y, 104, 44, "#e87aa9", k=4.5) + el(x, y, 62, 25, "#e8d2a8", k=4) + el(x, y + 6, 54, 18, "#b07c48", k=2.5) + yol(f"M{x+100} {y+10}L{x+168} {y+52}l-6 12 4 12-10 8L{x+90} {y+56}z", "#e87aa9", k=3.5)
    # tebeşir
    s += golge(1530, 706, 86) + g(dik(-76, -17, 144, 34, "#ffffff", 6, k=4) + el(68, 0, 9, 17, "#e3e8eb", k=3.5) + cizgi(-64, 9, 50, 9, "#c5ced5", 4), 1530, 682, 1, -8)
    return W, H, s
R["P56"] = p56()

# ---- P59 dönel kavşak
def van_ust(x, y, don, L=170):
    s = "".join(dik(a, b, 30, 12, "#2b333c", 4, k=2) for a in (-68, 42) for b in (-48, 36)) + yol("M-92 -34Q-92 -42-84 -42H58C84 -42 94 -30 94 0C94 30 84 42 58 42H-84Q-92 42-92 34z", "#ffffff", k=4) + yol("M46 -34Q66 -20 66 0T46 34L30 30Q36 0 30 -30z", "#7fb9d6", k=3) + dik(-80, -30, 92, 60, "#eef2f4", 4, "#aab4bc", 2.5) + "".join(cizgi(-62 + i * 20, -26, -62 + i * 20, 26, "#c5ced5", 3) for i in range(4)) + yol("M82 -34l9 14M82 34l9-14", c="#f2c21c", k=6) + yol("M36 -42l-4-12h11l5 12zM36 42l-4 12h11l5-12z", "#ffffff", k=2.5) + dik(-95, -34, 6, 14, "#d9322b", 1, k=1.5) + dik(-95, 20, 6, 14, "#d9322b", 1, k=1.5)
    return el(x + 5, y + 8, L * .52, L * .27, "#000", "none", 0, .15) + g(s, x, y, L / 188, don)
def p59(k):
    W, H, x, y = 860, 780, 430, 390; s = dik(0, 0, W, H, "#a5cc86", c="none", k=0); a = "#8e959b"
    s += dik(x - 88, -10, 176, H + 20, a, c="#f1f1ec", k=7) + dik(-10, y - 88, W + 20, 176, a, c="#f1f1ec", k=7) + el(x, y, 290, renk=a, c="#f1f1ec", k=7) + dik(x - 84, -10, 168, H + 20, a, c="none", k=0) + dik(-10, y - 84, W + 20, 168, a, c="none", k=0)
    s += "".join(cizgi(*p, "#fff", 6, "26 20") for p in ((x, 0, x, 84), (x, H, x, H - 84), (0, y, 124, y), (W, y, W - 124, y))) + el(x, y, 214, renk="none", c="#fff", k=4, ek='stroke-dasharray="24 22"')
    s += el(x, y, 146, renk="#d5cdbd", k=4) + el(x, y, 130, renk="#7fb163", k=3) + "".join(el(x + 104 * math.cos(t), y + 104 * math.sin(t), 13, renk=c, c=_koyu(c), k=2) for t, c in ((i * math.pi / 8, ["#e0574f", "#f2c21c"][i % 2]) for i in range(16))) + el(x, y, 74, renk="#d9dfe3", k=4) + el(x, y, 60, renk="#7cc4e6", k=3) + el(x, y, 42, renk="none", c="#fff", k=3) + "".join(yol(f"M{x} {y}Q{x+34*math.cos(t+.4):.0f} {y+34*math.sin(t+.4):.0f} {x+48*math.cos(t):.0f} {y+48*math.sin(t):.0f}", c="#fff", k=4) for t in (i * math.pi / 4 for i in range(8))) + el(x, y, 15, renk="#c5ced5", k=3)
    for a_, b_, r, t in ((70, 80, 58, 1), (200, 50, 38, 2), (790, 90, 62, 3), (670, 44, 34, 4), (74, 700, 60, 5), (190, 736, 34, 6), (780, 690, 56, 7), (660, 740, 36, 8), (54, 220, 34, 9), (810, 230, 32, 10), (50, 560, 34, 11), (812, 560, 34, 12)): s += agac_ust(a_, b_, r, "#4f9446" if t % 2 else "#6aa552", t)
    return s + (van_ust(x, y + 218, 0) if k == 1 else van_ust(x, y - 218, 180))
R["P59"] = paneller([p59(1), p59(2)], 860, 780)

# ---- P64 kasaba planı
def p64():
    W, H = 1720, 1000; s = dik(0, 0, W, H, "#c3dda8", c="none", k=0); 
    kisa = [(300, 780), (420, 690), (600, 610), (900, 490), (1180, 395), (1350, 350), (1566, 345)]
    orta = [(300, 780), (325, 640), (262, 490), (240, 320), (320, 170), (520, 110), (800, 100), (1100, 100), (1290, 125), (1378, 200), (1400, 300), (1480, 342), (1566, 345)]
    uzun = [(300, 780), (330, 850), (430, 905), (640, 930), (860, 925), (1120, 935), (1380, 930), (1570, 890), (1650, 760), (1590, 640), (1430, 590), (1400, 510), (1510, 440), (1566, 345)]
    s += yol("M400 230Q420 190 500 190H1040Q1110 190 1090 250L1060 330Q1040 370 980 390L520 540Q400 570 390 480z", "#93c572", "#5f8f4a", 4)
    s += yol("M620 810C580 720 740 690 900 690S1160 650 1290 670S1520 720 1520 790S1360 875 1200 865S680 885 620 810z", "#7cc4e6", "#4d8fb0", 5) + yol("M760 740q50-18 110 0M980 700q60-20 130 0M1180 780q50-16 110 0M860 810q50-14 100 0", c="#fff", k=5, op=.85)
    def yl(p): d = noktalar(p); return yol(d, c="#6f7469", k=68), yol(d, c="#a4abb0", k=60)
    def ort(p): return yol(noktalar(p), c="#fff", k=5, ek='stroke-dasharray="26 22"')
    s += yol("M150 800H300", c="#6f7469", k=68) + "".join(yl(p)[0] for p in (uzun, orta, kisa)) + yol("M150 800H300", c="#a4abb0", k=60) + "".join(yl(p)[1] for p in (uzun, orta, kisa)) + "".join(ort(p) for p in (uzun, orta, kisa))
    # park
    for x, y, r, t in ((470, 270, 40, 1), (590, 240, 34, 2), (960, 250, 40, 3), (840, 330, 34, 4), (480, 430, 42, 5), (620, 420, 32, 6), (1040, 220, 28, 7)): s += agac_ust(x, y, r, "#4f9446" if t % 2 else "#6aa552", t)
    s += yol("M680 200C700 280 620 330 560 340S470 350 440 350M680 290C760 300 780 260 900 210", c="#e8d2a8", k=13) + el(715, 370, 42, 26, "#7cc4e6", "#4d8fb0", 3.5) + "".join(g(dik(-26, -8, 52, 16, "#a9743f", 3, k=2.5) + cizgi(-24, 0, 24, 0, "#7a4f28", 2), a, b, 1, c) for a, b, c in ((760, 230, 0), (560, 300, -20)))
    for x, y, r, t in ((90, 90, 54, 11), (90, 470, 44, 12), (70, 940, 46, 13), (500, 780, 36, 14), (1180, 510, 40, 15), (1650, 540, 44, 16), (1250, 230, 38, 17), (700, 655, 32, 18), (1320, 740, 0.01, 19), (100, 260, 36, 20)): s += agac_ust(x, y, r, "#5b9a4b", t) if r > 1 else ""
    # devrilen ağaç
    s += golge(905, 520, 100) + g(yol("M-120 -13C-60 -18 0 -12 70 -8V10C0 14-60 18-120 14Q-128 0-120 -13z", "#8a5a36", k=4) + yol("M-120 -10l-24-18M-122 0l-30-2M-120 10l-22 20M-110 -14l-10-24", c="#5d3a20", k=7) + yol("M-90 -4q50-6 130 0M-80 6q40 4 100 0", c="#5d3a20", k=2.5), 890, 500, .95, 62) + agac_ust(950, 590, 58, "#4f9446", 21)
    # itfaiye binası
    s += dik(60, 636, 206, 130, "#f3e3c8", 3, k=5) + cokgen([(40, 642), (163, 556), (286, 642)], "#d9322b", k=5) + dik(82, 672, 74, 94, "#c5ced5", 2, k=3.5) + "".join(cizgi(84, 690 + i * 19, 154, 690 + i * 19, "#8b98a4", 3) for i in range(4)) + dik(178, 680, 60, 40, "#cfe8f4", 2, k=3.5) + el(163, 610, 17, renk="#ffe89a", k=3.5) + dik(216, 540, 34, 70, "#f3e3c8", k=4) + cokgen([(210, 542), (233, 514), (256, 542)], "#d9322b", k=4)
    # okul
    X, Y = 1500, 130; s += dik(X - 60, Y + 20, 250, 150, "#fbf3df", 3, k=5) + cokgen([(X - 84, Y + 26), (X - 44, Y - 40), (X + 174, Y - 40), (X + 214, Y + 26)], "#2f6fc4", k=5) + dik(X + 40, Y - 16, 52, 60, "#fbf3df", k=4) + cokgen([(X + 32, Y - 14), (X + 66, Y - 52), (X + 100, Y - 14)], "#2f6fc4", k=4) + el(X + 66, Y + 14, 15, renk="#fff", k=3) + cizgi(X + 66, Y + 14, X + 66, Y + 4) + cizgi(X + 66, Y + 14, X + 73, Y + 16) + dik(X + 44, Y + 104, 44, 66, "#8a5a36", 2, k=3.5) + "".join(dik(X + a, Y + b, 38, 32, "#cfe8f4", 2, k=3) for a in (-44, 110, ) for b in (56, 108)) + cizgi(X + 176, Y - 40, X + 176, Y - 100, K, 5) + yol(f"M{X+176} {Y-100}h-44v26h44z", "#d9322b", k=3)
    # itfaiye aracı (yandan), binanın önünde
    x, y = 178, 832; s += golge(x, y + 3, 130) + dik(x - 124, y - 76, 158, 60, "#d9322b", 5, k=4.5) + yol(f"M{x+38} {y-16}V{y-88}H{x+94}Q{x+104} {y-88} {x+110} {y-74}L{x+122} {y-46}V{y-16}z", "#d9322b", k=4.5) + yol(f"M{x+54} {y-78}H{x+90}L{x+104} {y-48}H{x+54}z", "#cfe8f4", k=3) + dik(x - 118, y - 38, 146, 9, "#fff", k=1.5) + dik(x + 60, y - 100, 26, 13, "#3f86d0", 4) + dik(x - 128, y - 96, 170, 14, "#c5ced5", 2, k=3) + "".join(cizgi(x - 116 + i * 17, y - 95, x - 116 + i * 17, y - 83, K, 3) for i in range(10)) + dik(x + 112, y - 34, 12, 12, "#ffe89a", 2, k=2) + "".join(teker(x + a, y - 18, 20) for a in (-86, -36, 78))
    return W, H, s
R["P64"] = p64()
if __name__ == "__main__": bas(__file__, R)
