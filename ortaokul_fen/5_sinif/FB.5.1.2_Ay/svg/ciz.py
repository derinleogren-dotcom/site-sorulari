"""FB.5.1.2 Ay: P03 P17 P34 P35 P44"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gokcisim import *
R = {}
AYZ = ("#b9bfc4", "#a2a9af")
def ayyuzu(W, y, H, tohum=1, n=60, c="#b4babf"):
    q = random.Random(tohum); return yol(f"M0 {y+6}Q{W*.15} {y-6} {W*.35} {y+4}T{W*.7} {y}T{W} {y+5}V{H}H0z", c, K, 3) + "".join(el(q.randint(0, W), round(y + 14 + (H - y - 16) * q.random()), round(q.uniform(1.5, 4.5), 1), renk="#868d94", c="none", k=0, op=.7) for _ in range(n))
def p03():
    w, h = 800, 700; tas = lambda x, y, r: asteroid(x, y, r, 3, ("#b59f8c", "#87725f", "#574537"), .85, 5)
    # Dünya: üstte uzay, altta mavi hava katmanı
    i = yid(); s = f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1a35"/><stop offset=".16" stop-color="#23407a"/><stop offset=".3" stop-color="#6bb3e4"/><stop offset="1" stop-color="#cfeaf8"/></linearGradient>' + dik(0, 0, w, h, f"url(#{i})", c="none", k=0) + yildizlar(w, 80, 22, 4)
    s += bulut(640, 470, .8) + bulut(120, 520, .55)
    s += yol("M0 596Q200 586 400 594T800 590V700H0z", "#8fc26a", K, 3) + dik(0, 668, w, 40, "#a9784c", c="none", k=0) + cizgi(0, 668, w, 668, "#7d5533", 3)
    q = random.Random(5); s += "".join(yol(f"M{a} {b}q-3-10-7-14M{a} {b}q1-12 0-18M{a} {b}q4-9 8-12", c="#5f9a45", k=3) for a, b in [(q.randint(10, 790), q.randint(618, 655)) for _ in range(24)])
    a = math.degrees(math.atan2(1, 1.25)); X, Y = 330, 240     # taş; yol sol üstten sağ alta
    iz = yol("M20 -40C-80 -44 -230 -16 -330 0C-230 16 -80 44 20 40C46 30 46 -30 20 -40z", "#ff8a1f", "none", 0, .92) + yol("M16 -28C-60 -30 -150 -10 -230 0C-150 10 -60 30 16 28C36 20 36 -20 16 -28z", "#ffd24a", "none", 0) + yol("M12 -17C-30 -18 -90 -6 -130 0C-90 6 -30 18 12 17z", "#fff6cf", "none", 0)
    s += g(bulanik(yol("M34 -56C-90 -60 -240 -22 -350 0C-240 22 -90 60 34 56C70 40 70 -40 34 -56z", "#ffb44d", "none", 0, .6), 12) + iz, X, Y, 1, a) + tas(X, Y, 30)
    for t, r in ((90, 13), (140, 8.5), (182, 5.5), (214, 3.5), (240, 2.2)):
        px, py = X + t * math.cos(math.radians(a)), Y + t * math.sin(math.radians(a)); s += el(px, py, r * 2, renk="#ffb44d", c="none", k=0, op=.45) + el(px, py, r, renk="#ffe27a", c="#e06a10", k=1.5)
    for u, v in ((60, -46), (100, -34), (128, 26), (74, 44), (160, -18), (190, 16)):
        px, py = X + u * math.cos(math.radians(a)) - v * math.sin(math.radians(a)), Y + u * math.sin(math.radians(a)) + v * math.cos(math.radians(a)); s += el(px, py, 3.2, renk="#ff9a2e", c="none", k=0)
    # Ay
    z = dik(0, 0, w, h, "#0a0d14", c="none", k=0) + ayyuzu(w, 560, h, 2, 90)
    z += yerkrater(150, 632, 92, 26) + yerkrater(385, 600, 46, 12) + yerkrater(560, 656, 62, 18) 
    z += tas(655, 500, 30)
    z = z.replace("", "")
    return paneller([s, z], w, h)
R["P03"] = p03()
def kaide(x, y, w=190): return golge(x, y + 3, w * .6) + dik(x - w / 2, y - 26, w, 26, "#b9824f", 5) + yol(f"M{x-34} {y-26}Q{x-18} {y-50} {x-56} {y-76}Q{x} {y-50} {x+56} {y-76}Q{x+18} {y-50} {x+34} {y-26}z", "#cf9a63") + cizgi(x - w / 2 + 12, y - 9, x + w / 2 - 12, y - 9, "#8f6035", 2)
def p17():
    w, h, r = 460, 470, 146; X, Y = 230, 222; q = random.Random(3); L = []; zem = dik(0, 0, w, h, "#fbfcfd", c="none", k=0) + dik(0, 410, w, 60, "#e9edf0", c="none", k=0)
    par = lambda: yol(f"M{X-88} {Y-62}Q{X-70} {Y-96} {X-34} {Y-108}", c="#fff", k=9, op=.55)   # hamur parlaması
    L.append(dunya(X, Y, r, 20, 12))
    L.append(ay(X, Y, r, 18, 8, sabit=((-.38, .38, .2), (.44, .2, .15), (.08, -.58, .15), (-.55, -.25, .12)), tepe=True, deniz=True))
    L.append(gunes_kure(X, Y, r * .999, ((-.34, .14, .09), (.3, -.24, .07), (.18, .46, .06)), True, False, n=26, alevboy=1.15, kenar=K))
    hr = [(r * 1.12, r * 1.5, "#d9b67c")]; k = el(X, Y, r, renk="#ecdcb4", c="none", k=0) + _kusak(X, Y, r, [(-.72, "#cfa873"), (-.48, "#f3e6c6"), (-.2, "#c99d66"), (.02, "#f0dfb8"), (.26, "#d3ab76"), (.48, "#f3e6c6"), (.7, "#bf9560")], 4, .012)
    L.append(halka(X, Y, hr, .26, -10, False) + kirp(X, Y, r, k + hacim(X, Y, r)) + el(X, Y, r, renk="none") + halka(X, Y, hr, .26, -10, True))
    return paneller([zem + kaide(X, 440) + a + par() for a in L], w, h, 0, k=0)
from gokcisim import _kusak
R["P17"] = p17()
def cam(x, y, b=1): return g(yol("M-6 0V-26H6V0z", "#7a5535", K, 2) + yol("M-40-18L0-70L40-18z", "#3f7f45", K, 2.5) + yol("M-32-46L0-96L32-46z", "#4a9150", K, 2.5) + yol("M-22-76L0-118L22-76z", "#57a35c", K, 2.5), x, y, b)
def p34():
    w, h = 800, 700; q = random.Random(4)
    s = dik(0, 0, w, 130, "#0a0d14", c="none", k=0) + yol("M0 122L70 96L140 116L230 88L330 118L450 102L560 120L660 94L740 114L800 104V160H0z", "#8f969d") + ayyuzu(w, 130, h, 6, 170, "#b4babf")
    s += bulanik("".join(el(a, b, c, d, "#9aa1a7", "none", 0, .5) for a, b, c, d in ((120, 250, 150, 26), (680, 230, 160, 24), (640, 610, 200, 34), (90, 560, 130, 26))), 12)
    s += yerkrater(400, 390, 262, 128, "#8a9198", "#dde0e3", "#474e56", "#a4abb1", 3.5, .55) + yol("M196 340Q250 420 340 470M604 340Q560 430 470 476M300 282Q330 350 370 392M500 282Q480 350 440 394", c="#6d757d", k=3, op=.55)
    # keskin kenar: iç tarafa sivri kırıklar
    s += "".join(yerkrater(a, b, c, d, k=2) for a, b, c, d in ((110, 210, 44, 15), (690, 196, 36, 11), (300, 176, 26, 7), (84, 420, 40, 19), (722, 470, 46, 22), (180, 600, 62, 32), (420, 625, 34, 18), (610, 632, 52, 28), (560, 170, 18, 5)))
    # Dünya: aşınmış, bitkili, göllü
    d, u = grad("#8ec9ee", "#e3f3fb"); z = d + dik(0, 0, w, 140, u, c="none", k=0) + bulut(150, 62, .62) + bulut(560, 48, .75) + bulut(750, 80, .4) + yol("M0 128Q90 92 190 120T400 108T610 122T800 102V160H0z", "#7ba36a") + dik(0, 138, w, h, "#97c677", c="none", k=0) + yol("M0 138Q300 128 800 140", c=K, k=2, op=.5)
    z += bulanik("".join(el(a, b, c, d_, k_, "none", 0, .6) for a, b, c, d_, k_ in ((120, 230, 150, 30, "#83b566"), (660, 240, 170, 30, "#aed68c"), (620, 640, 210, 40, "#83b566"), (110, 620, 170, 40, "#aed68c"))), 12)
    # alçak, yuvarlak, yer yer eksik kenar (yalnız yumuşak tonlar)
    z += bulanik(el(400, 392, 312, 168, "#b9d99a", "none", 0) + el(400, 392, 262, 130, "#6fa257", "none", 0) + el(414, 410, 236, 112, "#84b768", "none", 0) + yol("M600 480Q690 470 760 540L640 600Q600 540 540 510z", "#97c677", "none", 0) + yol("M110 330Q150 300 200 330L190 380Q140 380 110 330z", "#97c677", "none", 0), 13)
    z += yol("M150 372Q170 300 268 262M330 240Q420 222 520 246M600 282Q668 328 662 392M160 440Q190 500 270 530M340 548Q420 562 500 548", c="#5d8a48", k=4, op=.55)
    z += yol("M546 452Q610 476 640 520T760 600T800 640L800 672Q740 640 700 606T610 548Q580 500 530 476z", "#69b4e4", "#2f6f9e", 2.5) + yol(leke(406, 424, 156, 62, 5, 12, .08), "#5fb0e4", "#2f6f9e", 3) + yol("M320 410q30-9 60 0M420 440q34-9 70 0M370 462q22-6 44 0M590 510q16 10 28 26", c="#d5effc", k=4)
    for a, b, c in ((216, 316, .8), (262, 292, .75), (560, 296, .78), (606, 330, .85), (182, 420, .95), (230, 470, 1), (640, 420, .95), (300, 536, 1.1), (420, 556, 1.1), (90, 300, .7), (720, 280, .7), (60, 520, 1.1), (126, 580, 1.2), (560, 640, 1.2), (700, 500, 1)): z += cam(a, b, c)
    z += agac(480, 606, 100) + agac(240, 640, 120) + agac(350, 296, 66)
    z += "".join(yol(f"M{a} {b}q-3-12-8-16M{a} {b}q1-14 0-20M{a} {b}q4-10 9-14", c="#5f9a45", k=3) for a, b in [(q.randint(10, 790), q.randint(570, 690)) for _ in range(22)] if a < 560)
    return paneller([s, z], w, h)
R["P34"] = p34()
def su_isitici(x, y, b=1):
    d, u = grad("#dfe6eb", "#9fadb8", "x", "#f7fafc"); return g(golge(0, 3, 120) + yol("M66-196C140-206 150-60 74-46", c=K, k=26) + yol("M66-196C140-206 150-60 74-46", c="#3b4654", k=20) + yol("M-66-190L-120-214L-122-196L-76-140z", "#cfd8de") + d + yol("M-66-206H62L88-24H-92z", u, k=3.5) + dik(-104, -26, 206, 26, "#3b4654", 6) + yol("M-68-206Q-2-250 64-206z", "#3b4654") + dik(-14, -246, 26, 16, "#d64545", 5) + cizgi(-48, -186, -66, -48, "#fff", 9, op=.8), x, y, b)
def kronometre(x, y, r=70):
    s = g(dik(-9, -r - 26, 18, 26, "#8b98a4", 3) + dik(-16, -r - 38, 32, 16, "#4a5560", 5), x, y) + g(dik(-8, -r - 20, 16, 20, "#8b98a4", 3), x, y, 1, 42) + el(x, y, r, renk="#4a5560") + el(x, y, r * .82, renk="#fdfefe")
    for i in range(60):
        a = i * math.pi / 30; e = .66 if i % 5 == 0 else .73; s += cizgi(x + r * e * math.cos(a), y + r * e * math.sin(a), x + r * .77 * math.cos(a), y + r * .77 * math.sin(a), K, 3 if i % 5 == 0 else 1.4)
    return s + cizgi(x, y + r * .14, x, y - r * .6, "#d63a2f", 4) + el(x, y, 6, renk=K)
def balonlu(x, y):
    """Rulo hâlinde kabarcıklı naylon; ucu masaya açılmış."""
    s = golge(x + 70, y + 3, 250) + yol(f"M{x+20} {y-4}Q{x+190} {y-10} {x+330} {y-2}L{x+300} {y+34}Q{x+160} {y+26} {x-30} {y+30}z", "#d4ebf7", K, 2.5) + "".join(el(x + 40 + 34 * i + 9 * (j % 2) - 14 * j, y + 6 + 13 * j, 12, 5, "#f4fbff", "#7fa9c0", 1.6) for j in range(2) for i in range(8))
    s += dik(x - 100, y - 150, 200, 154, "#cfe7f4", 0, "none", 0) + f'<path d="M{x-100} {y-150}h200v154h-200" fill="#cfe7f4" stroke="{K}" stroke-width="3"/>'
    s += "".join(el(x - 78 + 27 * i + (13 if j % 2 else 0), y - 133 + 24 * j, 10.5, renk="#f1faff", c="#7fa9c0", k=1.8) for j in range(6) for i in range(7) if not (j % 2 and i == 6))
    return s
def rulo(x, y):
    r = 92; s = golge(x + 130, y + 3, 270) + yol(f"M{x} {y-6}H{x+350}l-26 30H{x-20}z", "#cfe7f4", K, 2.5) + "".join(el(x + 60 + 31 * i, y + 8, 11, 5, "#f6fcff", "#7fa9c0", 1.6) for i in range(9))
    s += yol(f"M{x} {y-2*r}H{x+170}A34 {r} 0 0 1 {x+170} {y}H{x}z", "#cfe7f4") + "".join(el(x + 34 + 27 * i + (13 if j % 2 else 0), y - 2 * r + 20 + 25 * j, 10.5, renk="#f1faff", c="#7fa9c0", k=1.8) for j in range(7) for i in range(6 - (j % 2)))
    s += el(x, y - r, 34, r, "#e6f4fb") + el(x, y - r, 25, r * .74, "none", "#7fa9c0", 3) + el(x, y - r, 17, r * .5, "none", "#7fa9c0", 3) + el(x, y - r, 10, r * .28, "#8a6a4a")
    return s
def olcukabi(x, y, b=1):
    return g(golge(0, 3, 90) + yol("M74-150C150-160 150-40 66-40", c=K, k=20) + yol("M74-150C150-160 150-40 66-40", c="#cfe6f2", k=13) + f'<path d="M-84-172L-100-184H84L70-8Q68 0 60 0H-60Q-68 0-70-8z" {CAM} stroke="{K}" stroke-width="4" stroke-linejoin="round"/>' + el(-6, -184, 90, 11, "#eef6fa", K, 3) + cizgi(-66, -150, -56, -24, "#fff", 8, op=.8), x, y, b)
def p35():
    W, H, y = 1800, 760, 560; s = duvar(W, H, "#dfeaf0") + "".join(cizgi(0, 110 * i, W, 110 * i, "#c9d8e0", 2) for i in range(1, 6)) + "".join(cizgi(150 * i, 0, 150 * i, y, "#c9d8e0", 2) for i in range(1, 12))
    s += dik(0, y, W, H - y, "#f3f5f6", c="none", k=0) + cizgi(0, y, W, y, K, 3) + dik(0, 720, W, 40, "#cfd6da", c="none", k=0) + cizgi(0, 720, W, 720, "#8b98a4", 2)
    s += su_isitici(205, 610, 1.35) + buhar(42, 300, 64, 2, 22)
    s += kavanoz(515, 610, 210, 300, 0, kapak="#5b8fb8") + kavanoz(750, 610, 210, 300, 0, kapak="#5b8fb8")
    s += g(termometre(0, 0, 330, .28), 400, 692, 1.25, 85) + g(termometre(0, 0, 330, .28), 900, 694, 1.25, 85)
    s += rulo(930, 600) + olcukabi(1400, 610, 1.15) + kronometre(1640, 520, 92).replace("", "") + golge(1640, 616, 80)
    return W, 660, g(s, 0, -100)
R["P35"] = p35()
def p44():
    w, h, r = 800, 660, 268; X, Y = 400, 330; z = dik(0, 0, w, h, "#0d1220", c="none", k=0)
    i = yid(); a = z + f'<radialGradient id="{i}"><stop offset=".84" stop-color="#8fd4ff" stop-opacity=".95"/><stop offset="1" stop-color="#8fd4ff" stop-opacity="0"/></radialGradient>' + el(X, Y, r * 1.13, renk=f"url(#{i})", c="none", k=0) + bulanik(yol(f"M{X+60} 0Q{X+150} {Y} {X+60} {h}H{w+60}V0z", "#0d1220", "none", 0, .8), 26)
    a += dunya(X, Y, r, lon0=20, lat0=15, hac=.15, kenar="#4d7fa8", k=2) + yarimgolge(X, Y, r, .667, op=.86) + yol(f"M{X} {Y-r}A{r} {r} 0 0 0 {X} {Y+r}", c="#d7f3ff", k=7, op=.8)
    b = z + ay(X, Y, r, 44, 21, hac=.12, k=2, kenar="#5d656d") + yarimgolge(X, Y, r, .667, op=.88)
    return paneller([a, b], w, h)
R["P44"] = p44()
bas(__file__, R)
