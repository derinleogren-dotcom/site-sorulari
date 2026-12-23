import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/5_sinif/FB.5.3.1_Hucre/svg")
from ortak_hucre import *
R = {}
# ---- kalp, kalp kası, insan
def kalp(x, y, b=1):
    d, u = grad("#ef8a80", "#bb3a3a", "r"); d2, u2 = grad("#e25b52", "#a82a2c", "x"); d3, u3 = grad("#7fa9dc", "#3f6cab", "x"); s = d + d2 + d3
    # arkadaki damarlar
    s += yol("M-96-196H-54V-60H-96z", u3) + el(-75, -196, 21, 7, "#27497c") + yol("M-104 70H-62V150H-104z", u3) + el(-83, 150, 21, 7, "#27497c")
    s += yol("M120-128L168-146L176-112L122-88zM118-84L172-88L172-54L112-52z", u2) + el(172, -129, 7, 18, "#6e1719") + el(172, -71, 7, 17, "#6e1719")
    s += yol("M-38-60V-150C-38-214 78-226 84-150V-90H44V-140C42-166 6-164 6-138V-60z", u2) + "".join(yol(f"M{a}-{h}L{a+c}-{h+48}H{a+c+20}L{a+22}-{h-4}z", u2) + el(a + c + 10, -h - 48, 10, 4, "#6e1719", k=2) for a, h, c in [(-26, 186, -8), (6, 200, 0), (38, 194, 10)])
    # karıncıklar
    p = "M-118-46C-160 40-96 150 38 204C84 220 116 186 134 126C156 52 154-20 112-62C64-96-70-100-118-46z"
    s += yol(p, u, k=4)
    # kulakçıklar
    s += yol("M-62-92C-120-112-158-66-146-12C-138 28-104 44-88 18C-74-10-66-50-62-92z", "#d4675f", k=3.5) + yol("M84-88C120-104 156-84 148-46C142-18 118-8 104-22C92-36 86-60 84-88z", "#d4675f", k=3.5)
    # akciğer atardamarı
    s += yol("M-6-34C0-80 20-112 58-124L104-134L112-98L74-86C50-78 42-58 42-30C28-20 8-20-6-34z", u3, k=3.5) + el(108, -116, 8, 19, "#27497c")
    # koroner damarlar
    s += yol("M44-26C60 30 58 90 66 178M52 24C76 40 96 44 118 40M58 84C82 98 98 100 116 96M50 50C26 66 14 84 8 108", c="#7d1a1c", k=6) + yol("M30-22C42 34 40 90 48 170M36 30C10 40-14 44-40 74M40 104C16 116 0 128-12 146", c="#f1c24f", k=5) + yol("M-92 34C-66 50-52 70-46 104M-78 46C-92 62-94 74-90 92", c="#7d1a1c", k=5)
    s += yol("M-114 10C-116 40-108 66-94 88", c="#fff", k=8, op=.45); return g(s, x, y, b)
def insan(x, y, b=1):
    P = [(14, -484), (22, -468), (62, -456), (86, -430), (96, -380), (106, -310), (122, -236), (134, -192), (122, -172), (108, -196), (100, -236), (82, -305), (68, -372), (62, -400), (56, -340), (58, -290), (70, -240), (70, -170), (56, -110), (54, -70), (42, -26), (62, -8), (56, 0), (20, 0), (18, -26), (18, -70), (16, -120), (10, -180), (0, -226)]
    d = egri(P + [(-a, c) for a, c in P[-2::-1]]); s = golge(0, 4, 90)
    s += el(0, -522, 34, 42, "#cfd5da", "#7d8891", 4) + yol(d, "#cfd5da", "#7d8891", 4) + el(0, -522, 32, 40, "#cfd5da", "none", 0) + dik(-14, -492, 28, 24, "#cfd5da", c="none", k=0)
    def dam(renk, dx):
        o = ""
        for i in (1, -1):
            o += yol(f"M{dx} -410C{i*20} {-440+dx} {i*50+dx} {-438} {i*76+dx} {-414}C{i*88+dx} -350 {i*96+dx} -300 {i*113+dx} -222M{i*90+dx} -330Q{i*82+dx} -300 {i*98+dx} -262M{i*113+dx} -222L{i*124+dx} -186M{i*112+dx} -226L{i*113+dx} -186", c=renk, k=4)
            o += yol(f"M{dx} -262C{i*10+dx} -236 {i*34+dx} -230 {i*42+dx} -170C{i*46+dx} -120 {i*34+dx} -80 {i*30+dx} -14M{i*42+dx} -170Q{i*58+dx} -140 {i*46+dx} -92M{i*36+dx} -96Q{i*24+dx} -76 {i*24+dx} -40M{i*30+dx} -22L{i*46+dx} -8", c=renk, k=4)
            o += yol(f"M{dx} -330Q{i*24+dx} -326 {i*34+dx} -300M{dx} -300Q{i*22+dx} -290 {i*28+dx} -268M{dx} -440C{i*8+dx} -470 {i*8+dx} -500 {i*20+dx} -528", c=renk, k=3)
        return o + yol(f"M{dx} -440V-262", c=renk, k=6)
    return g(s + dam("#3f6cab", -4) + dam("#d63a2f", 4) + kalp(6, -392, .17), x, y, b)
def p01():
    W, H = 440, 620; a = kalp(208, 318, 1.12)
    b = kalp_hucre(26, 310, 390, 118, 118)
    c = insan(220, 590, 1.0)
    L, t, p = 96, 30, 36; n = "".join(kalp_hucre(-12 + i * L - 4, 95 + j * 2 * p * 1.0 + (i % 2) * p, L, t, p, 1) for i in range(5) for j in range(4))
    n = kirp(f"M14 34H426V{586}H14z", g("".join(kalp_hucre(8 + i * 82, 74 + j * 128 + (i % 2) * 64, 82, 50, 64) for i in range(5) for j in range(4)), 7, 8))
    return paneller([a, b, c, n], W, H)
R["P01"] = p01()
# ---- yaprak kesiti ve terliksi
def epidermis(x0, x1, y, h, w=86, t=1, renk="#f4f8ee", cek=False):
    q = random.Random(t); s = ""; x = x0
    while x < x1:
        v = w * q.uniform(.82, 1.18); s += yol(yk([(x + 1, y + q.uniform(-2, 2)), (x + v - 1, y + q.uniform(-2, 2)), (x + v - 1, y + h), (x + 1, y + h)], h * .3), renk, "#6d7f63", 3) + (el(f1(x + v * .5), y + h * .55, h * .17, renk="#8e63b5", c="#4b2a6b", k=1.5) if cek else ""); x += v
    return s
def direk(x0, x1, y, h, w=44, t=2, b=20):
    q = random.Random(t); s = ""; x = x0
    while x < x1:
        v = w * q.uniform(.9, 1.1); s += yol(yk([(x + 1.5, y), (x + v - 1.5, y), (x + v - 1.5, y + h), (x + 1.5, y + h)], v * .45), "#cfe8a8", "#4c7d35", 3)
        s += "".join(kloro(f1(x + v * (.3 if i % 2 else .7)), f1(y + h * (i + .7) / (int(h / (b * .72)) + .4)), b, q.randint(60, 120), False) for i in range(int(h / (b * .72)))); x += v
    return s
def demet(x, y, r, t=3, dolgu="#f3d9b0", tek=False):
    q = random.Random(t); s = el(x, y, r, renk="#c9dba6", c="#4c7d35", k=4); n = int(r / 13)
    a = r * .19
    for i in range(-5, 6):
        for j in range(-5, 6):
            px, py = x + (j + (i % 2) / 2) * a * 1.95, y + i * a * 1.7
            if math.hypot(px - x, py - y) < r - a * 1.05: rr = a * .93; s += el(f1(px), f1(py), rr, renk=dolgu if (tek or py < y + r * .2) else "#cfe3f1", c="#8a4f2a" if (tek or py < y + r * .2) else "#3f6f93", k=5) + el(f1(px), f1(py), rr * .5, renk="#fffaf0", c="none", k=0, op=.9)
    return s
def terliksi(x, y, b=1, don=0, zemin="#dcebd2"):
    f = lambda t, k=1: (240 * math.cos(t) * k, (88 + 14 * math.cos(t)) * math.sin(t) * (k if k == 1 else 1 + (k - 1) * 2.4) - 12 * math.cos(2 * t))
    n = 90; T = [2 * math.pi * i / n for i in range(n)]; s = "".join(yol(f"M{f1(f(t)[0])} {f1(f(t)[1])}Q{f1(f(t,1.05)[0]+6)} {f1(f(t,1.05)[1])} {f1(f(t+.03,1.09)[0])} {f1(f(t+.03,1.09)[1])}", c="#5d7f4f", k=2.5) for t in T)
    o = egri([f(t) for t in T[::3]]); d, u = grad("#eef7e4", zemin, "r"); s += d + yol(o, u, "#4b6d3e", 5) + kirp(o, nokta(-230, -90, 230, 90, 90, "#8fae7e", (1.5, 3.5), 4, .6))
    s += yol("M96-104C70-70 30-40-8-6C-30 12-34 26-22 32C-4 36 30 8 60-22C92-50 120-70 136-92z", "#c2d9b2", "#4b6d3e", 3)
    s += cekirdek(-88, 12, 40) + el(-38, 48, 13, 12, "#8e63b5", "#4b2a6b", 2.5) + "".join(el(a, c, r, renk="#c99a4e", c="#8a6228", k=2.5, op=.85) for a, c, r in [(70, 34, 17), (126, 16, 14), (-160, -26, 14), (14, 64, 12)])
    for a, c in ((178, 6), (-182, 24)): s += "".join(cizgi(f1(a + 9 * math.cos(z)), f1(c + 9 * math.sin(z)), f1(a + 23 * math.cos(z)), f1(c + 23 * math.sin(z)), "#6fb7e4", 4) for z in (i * math.pi / 3 for i in range(6))) + el(a, c, 11, renk="#d3edfb", c="#3c82b3", k=2.5)
    return g(s, x, y, b, don)
def yesil_yuvar(x, y, r, t):
    q = random.Random(t); return yol(blob(x, y, r, r * .9, 9, t, .08), "#cfe8a8", "#4c7d35", 3) + "".join(kloro(f1(x + r * .62 * math.cos(a)), f1(y + r * .56 * math.sin(a)), r * .44, q.randint(0, 180), False) for a in (i * 1.05 + t for i in range(6)))
def p10():
    W, H, r = 1830, 620, 285; X = [305, 915, 1525]; y = 310; s = duvar(W, H, "#f6f8fa")
    s += alan(X[0], y, r, doku(X[0] - 300, 14, X[0] + 300, 620, 170, 100, "#9a8a6a", "#fbf6e6", 7, ic_cek(13, kenar=False), 5, .1), "#fbf6e6")
    a, b = X[1] - 290, X[1] + 290; k = epidermis(a, b, 78, 44, 84, 3) + yol(f"M{a} 74H{b}", c="#d8c27a", k=6) + direk(a, b, 126, 150, 46, 5, 23)
    for i, (px, py, rr) in enumerate([(668, 330, 40), (752, 312, 34), (1075, 312, 36), (1158, 334, 40), (690, 420, 38), (772, 398, 36), (1060, 404, 38), (1146, 424, 38), (742, 482, 34), (830, 480, 34), (930, 488, 32), (1030, 482, 34), (1106, 494, 30)]): k += yesil_yuvar(px, py, rr, i)
    k += demet(914, 372, 88) + epidermis(a, b, 520, 40, 84, 8) + yol(f"M{a} 564H{b}", c="#d8c27a", k=5)
    s += alan(X[1], y, r, k, "#f7faf0") + alan(X[2], y, r, terliksi(X[2], y, .92, -24), "#f5f8f4")
    return W, H, s
R["P10"] = p10()
def akcaagac(x, y, b=1, don=0, renk="#5fae4b"):
    P = [(0, 0), (22, -34), (104, 6), (100, -34), (172, -62), (140, -118), (212, -196), (174, -196), (180, -236), (120, -212), (104, -240), (66, -172), (86, -300), (56, -286), (40, -330), (0, -390)]
    Q = P + [(-a, c) for a, c in P[-2:0:-1]]; d, u = grad("#7ccb5c", "#4a9540")
    s = yol("M0-4Q10 60 34 118", c="#7a5a2c", k=12) + yol("M0-4Q10 60 34 118", c="#b98f4a", k=6) + d + yol(yk(Q, 7), u, "#2c6a2b", 4)
    s += kirp(yk(Q, 7), yol("M0-2V-360M0-10L168-84M0-10L-168-84M0-24L190-202M0-24L-190-202M56-34L88-28M-56-34L-88-28M84-98L128-92M-84-98L-128-92M96-114L108-170M-96-114L-108-170M130-150L172-160M-130-150L-172-160M0-150L48-196M0-150L-48-196M0-220L52-270M0-220L-52-270M0-290L28-318M0-290L-28-318", c="#cdeaa8", k=4))
    return d + g(s, x, y, b, don)
def p17():
    W, H = 1760, 860; s = duvar(W, H, "#fdfcf6"); cx, cy, r = 1290, 430, 400
    s += akcaagac(400, 590, 1.38, -6) + dik(470, 330, 64, 64, "none", 6, "#1f2933", 5) + cizgi(534, 330, 1150, 56, "#1f2933", 4) + cizgi(534, 394, 1100, 776, "#1f2933", 4)
    a, b = cx - 410, cx + 410; k = epidermis(a, b, 120, 66, 120, 3) + direk(a, b, 192, 210, 58, 5, 30) + direk(a - 20, b, 408, 210, 58, 9, 30) + epidermis(a, b, 624, 66, 120, 12)
    k += el(cx, 406, 176, renk="#fbfdf4", c="none", k=0) + demet(cx, 406, 160, 3, tek=True) + yol(f"M{a} 116H{b}M{a} 695H{b}", c="#d8c27a", k=7)
    return W, H, s + alan(cx, cy, r, k, "#f1f7fb")
R["P17"] = p17()
def p19():
    W, H = 1500, 850; s = duvar(W, H, "#f7f3ea") + dik(0, 640, W, 210, "#e3cfae", c="none", k=0) + cizgi(0, 640, W, 640, K, 3); rr = 16.5; B = []
    def icte(px, py):
        a, c = px / 235, -py / 252 - .05; return (a * a + c * c - 1) ** 3 - a * a * c * c * c < 0
    for i in range(-24, 24):
        for j in range(-20, 21):
            px, py = (j + (i % 2) / 2) * rr * 1.92, i * rr * 1.66
            if icte(px, py) or (-362 < py < -180 and (abs(px + 42) < 33 or abs(px - 50) < 33)): B.append((px, py))
    m = max(z[1] for z in B); B = [z for z in B if z[1] < m - 40]
    d, u = grad("#8cc6f5", "#2f7fc9", "r"); s += golge(650, 746, 150, .2) + el(650, 735, 120, 16, "#000", "none", 0, .18) + d
    alt = max(b[1] for b in B); s += "".join(el(f1(650 + a), f1(742 - rr - alt + c), rr, renk=u, c="#1c5792", k=2.5) + el(f1(643 + a), f1(735 - rr - alt + c), 5, 3.5, "#fff", "none", 0, .7) for a, c in sorted(B, key=lambda z: z[1]))
    s += golge(1130, 744, 120) + yol("M1010 742L1034 560H1246L1262 742z", "#fffdf6", k=4) + yol("M1246 560L1290 700L1262 742z", "#d9d3c2", k=4)
    return W, H, s
R["P19"] = p19()
# ---- iç içe bebekler
def bebek(h, bol="tam"):
    """Taban (0,0). bol: tam | alt | ust (üst yarı, ağzı yere bakar)."""
    s = h / 400; p = "M-78 0C-104-50-108-130-92-196C-84-228-66-240-62-262C-76-292-74-352-44-380C-20-400 20-400 44-380C74-352 76-292 62-262C66-240 84-228 92-196C108-130 104-50 78 0Q0 16-78 0z"
    d, u = grad("#f08a76", "#c8432f", "x", "#e0604a"); c1, c2 = _k(p, "M-200-420H200V-190H-200z"), _k(p, "M-200-190H200V20H-200z")
    ust = kirp("M-200-420H200V-190Q0-172-200-190z", yol(p, "#f3c54b", k=5) + el(0, -318, 46, 50, "#fdeccf", k=4) + yol("M-46-326Q-20-372 0-372Q20-372 46-326Q20-350 0-352Q-20-350-46-326z", "#8a5a36", "none", 0) + cicek(0, -222, 24) + yol("M-92-196Q0-176 92-196", c=K, k=5))
    alt = kirp("M-200-190Q0-172 200-190V20H-200z", d + yol(p, u, k=5) + cicek(0, -92, 48) + cicek(-62, -140, 18) + cicek(62, -140, 18) + yol("M-70-34Q-40-54-26-30M70-34Q40-54 26-30", c="#2f7a45", k=7) + yol("M-92-196Q0-176 92-196", c=K, k=5) + yol("M-80-150Q-92-90-76-34", c="#fff", k=8, op=.4))
    return g({"tam": alt + ust, "alt": el(0, -190, 95, 17, "#7a4a24", k=4) + "@" + alt, "ust": g(ust, 0, 184)}[bol], 0, 0, s) if bol != "alt" else (g(el(0, -192, 95, 20, "#8a5a36", k=4), 0, 0, s), g(alt, 0, 0, s))
def kapak(h):
    """Yan yatmış, içi boş üst yarı; ağzı solda, sol kenarı x=0."""
    s = h / 400; ic = bebek(400, "ust"); return g(g(ic + el(0, -8, 91, 24, "#8a5a36", k=5) + el(0, -5, 78, 17, "#5f3a1c", "none", 0), 26, -90, 1, 99), 0, 0, s)
def _k(*a): return ""
def cicek(x, y, r):
    return "".join(el(0, -r * .62, r * .3, r * .42, "#fff6e6", "#8a2f3a", 2.2, ek=f'transform="translate({x},{y}) rotate({i*72})"') for i in range(5)) + el(x, y, r * .28, renk="#f3a22b", c="#8a5a10", k=2.2)
def p23():
    W, H = 1880, 580; s = duvar(W, H, "#ffffff"); y = 535; h = [576 / 1.4 ** i for i in range(4, -1, -1)]; x = 22
    w = h[0] * .54; s += golge(x + w / 2, y, w * .5) + g(bebek(h[0]), x + w / 2, y); x += w + 26
    for i in range(1, 5):
        w = h[i] * .53; a, b = bebek(h[i], "alt"); s += golge(x + w / 2, y, w * .48) + g(a, x + w / 2, y) + g(bebek(h[i - 1]), x + w / 2, y - h[i] * .035) + g(b, x + w / 2, y); x += w + 5
        s += golge(x + w / 2, y, w * .5) + g(kapak(h[i]), x, y); x += h[i] * .56 + 20
    print("bebek genişlik", x); return W, H, s
R["P23"] = p23()
def balik(x, y, b=1):
    d, u = grad("#ffc25e", "#f07a1c"); s = d
    s += yol("M108-8C150-70 214-92 236-76C222-40 210-22 208 2C216 34 226 58 214 86C180 84 140 44 108 14z", "#ffab4a", "#a9490c", 4) + yol("M126-6Q170-40 214-62M130 2H198M126 10Q166 40 202 66", c="#c95f12", k=3)
    s += yol("M-40-70C-10-128 60-128 92-96C84-78 82-62 86-44z", "#ffab4a", "#a9490c", 4) + yol("M-14-78Q10-104 34-112M16-74Q34-94 58-106M46-66Q58-82 78-94", c="#c95f12", k=3) + yol("M30 62C40 92 62 108 88 104C84 84 80 66 78 44z", "#ffab4a", "#a9490c", 4) + yol("M-30 70C-28 100-10 118 12 118C12 98 10 84 8 68z", "#ffab4a", "#a9490c", 4)
    g0 = "M-168 6C-150-50-84-82-20-78C50-74 100-40 126-4C106 44 48 78-20 78C-86 78-146 52-168 6z"; s += yol(g0, u, "#a9490c", 5)
    s += kirp(g0, "".join(yol(f"M{-50+i*28+(j%2)*14} {-70+j*20}q16 10 0 22", c="#d9650f", k=2.5, op=.75) for i in range(7) for j in range(7)) + el(-40, 74, 110, 26, "#ffe7b8", "none", 0, .6))
    s += yol("M-70-58C-46-30-46 28-74 60", c="#a9490c", k=5) + yol("M-82-46C-62-22-62 22-84 48", c="#d9650f", k=3) + yol("M-34 10C-14 2 16 14 26 40C4 50-24 40-34 10z", "#ffd08a", "#a9490c", 3.5) + yol("M-26 16Q-4 18 14 38M-24 22Q-10 28 0 40", c="#c95f12", k=2.5)
    s += el(-118, -16, 17, renk="#fff", k=4) + el(-120, -16, 9, renk="#111", c="none", k=0) + el(-124, -20, 3, renk="#fff", c="none", k=0) + yol("M-166 8Q-150 20-138 14", c="#a9490c", k=4.5); return g(s, x, y, b)
def p24():
    W, H = 820, 700; a = siyah(W, H) + alan(410, 350, 330, el(180, 180, 40, 26, "#b7d6c6", "none", 0, .0) + terliksi(395, 370, 1.12, -14) + el(545, 200, 20, 16, "#8a9b3a", "#4f5c1a", 3) + el(516, 226, 8, renk="#8a9b3a", c="#4f5c1a", k=2) , "#e7f2f4")
    b = duvar(W, H, "#f4efe4") + dik(0, 590, W, 110, "#c99a6b", c="none", k=0) + cizgi(0, 590, W, 590, K, 3) + golge(410, 648, 200, .2)
    k = "M250 120C70 210 60 560 250 640H570C760 560 750 210 570 120z"; ic = "M126 262H694C740 420 700 560 566 628H254C120 560 80 420 126 262z"
    b += yol(k, "#e6f3f8", "none", 0, .8) + yol(ic, "#a5d8ee", "none", 0, .85) + el(410, 262, 284, 22, "#c5e8f5", "#fff", 3) + kirp(ic, "".join(el(150 + i * 26, 632 - (i % 3) * 5, 17, 11, ["#d8c7a5", "#b9a88a", "#e8dcc2"][i % 3], "#7d6f55", 2) for i in range(21))) + balik(410, 440, 1.18) + kabarcik(196, 300, 226, 420, 5, 3, (5, 11), "#5aa3c4") + yol(k, "none", K, 5) + el(410, 120, 162, 18, "#eef7fa", K, 4, .7) + yol("M150 300C116 390 130 500 190 560", c="#fff", k=13, op=.75)
    return paneller([a, b], W, H)
R["P24"] = p24()
# ---- karanfil
def karanfil(x, y, h, kirmizi=False):
    """(x,y) sap dibi."""
    s = yol(f"M{x} {y}C{x-8} {y-h*.35} {x+10} {y-h*.7} {x} {y-h}", c="#35683a", k=17) + yol(f"M{x} {y}C{x-8} {y-h*.35} {x+10} {y-h*.7} {x} {y-h}", c="#6fae5a", k=10); t = y - h
    for yy, i in ((.50, 1), (.62, -1), (.78, 1)): Y = y - h * yy; s += yol(f"M{x+2} {Y}C{x+i*50} {Y-14} {x+i*84} {Y-60} {x+i*92} {Y-104}C{x+i*60} {Y-66} {x+i*30} {Y-34} {x+2} {Y-26}z", "#7bb865", "#35683a", 3) + el(x, Y - 6, 11, 8, "#6fae5a", "#35683a", 2.5)
    c = t - 40
    def tac(a, r, w, i):
        n = 5; e = []
        for j in range(n + 1):
            u = -w / 2 + w * j / n; z = r * (1 - .07 * abs(2 * j / n - 1)); e.append((z * math.sin(u), -z * math.cos(u)))
            if j < n: v = u + w / n / 2; e.append((z * .91 * math.sin(v), -z * .91 * math.cos(v)))
        ed = "M" + "L".join(f"{f1(a_)} {f1(b_)}" for a_, b_ in e); o = "M0 0L" + ed[1:] + "Z"
        ln = "".join(f"M{f1(.5*r*math.sin(k))} {f1(-.5*r*math.cos(k))}L{f1(.86*r*math.sin(k))} {f1(-.86*r*math.cos(k))}" for k in (-w * .28, 0, w * .28))
        z = yol(o, "#ffffff" if i % 2 else "#f4f6f8", "#c3ccd3", 2) + yol(ln, c="#e0564c" if kirmizi else "#dbe1e5", k=2)
        return g(z + yol(ed, c="#d8362f" if kirmizi else "#8e9ba6", k=5 if kirmizi else 2.8), x, c, 1, a)
    for r, n, w, o in ((205, 7, .62, -92), (182, 7, .6, -76), (152, 6, .62, -62), (118, 5, .66, -44), (84, 3, .8, -24)): s += "".join(tac(o + i * (-2 * o) / (n - 1), r, w, i) for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)))
    s += yol(f"M{x-34} {t-66}L{x-22} {t-52}L{x-12} {t-68}L{x} {t-52}L{x+12} {t-68}L{x+22} {t-52}L{x+34} {t-66}C{x+36} {t-20} {x+20} {t+8} {x} {t+10}C{x-20} {t+8} {x-36} {t-20} {x-34} {t-66}z", "#6fae5a", "#35683a", 4)
    return s
def p37():
    W, H = 800, 850
    def h(su, kr): return duvar(W, H, "#eaf2f7") + dik(0, 700, W, 150, "#f7f8f9", c="none", k=0) + cizgi(0, 700, W, 700, K, 3) + bardak(400, 790, 210, 300, su, "#e2464a", g(karanfil(0, -24, 500, kr), 0, 0), .8)
    return paneller([h(.74, False), h(.64, True)], W, H)
R["P37"] = p37()

# ---- sardunya
def sard_yaprak(x, y, r, don, renk, koyu, sarkik=False):
    n = 9; P = []
    for i in range(n * 2 + 1):
        a = math.radians(-150 + 300 * i / (n * 2)); z = r * (1 if i % 2 else .88); P.append((z * math.sin(a), -z * math.cos(a) * .86 - r * .25))
    return g(yol(egri([(0, 0)] + P, s=.8), renk, koyu, 3) + "".join(cizgi(0, 0, f1(r * .72 * math.sin(math.radians(k))), f1(-r * .62 * math.cos(math.radians(k)) - r * .2), koyu, 2, op=.7) for k in (-100, -55, 0, 55, 100)) + yol(f"M{-r*.55} {-r*.3}Q0 {-r*.95} {r*.55} {-r*.3}", c=koyu, k=5, op=.22), x, y, 1, don)
def p43():
    W, H = 800, 860
    def ortak():
        s = duvar(W, H, "#efe6d6") + dik(150, 24, 500, 470, "#bfe3f5", 4, "#ffffff", 22) + dik(138, 12, 524, 494, "none", 6, K, 3) + bulut(290, 140, .8) + bulut(530, 220, .6) + cizgi(400, 30, 400, 490, "#ffffff", 16) + cizgi(391, 34, 391, 484, K, 2) + cizgi(409, 34, 409, 484, K, 2)
        return s + dik(0, 780, W, 80, "#d3a877", c="none", k=0) + cizgi(0, 780, W, 780, K, 3)
    pot = "M236 508H564L532 812H268z"; ic = "M262 520H538L510 794H290z"; q = random.Random(2)
    def kok(renk, k, hasta):
        s = ""
        for i, (a, b) in enumerate([(-110, 150), (-76, 215), (-40, 245), (0, 250), (38, 240), (74, 220), (108, 150)]):
            if hasta: b *= .62; a *= .72
            X, Y = 400 + a, 535 + b; s += yol(f"M400 530C{400+a*.2} {560} {X-a*.25+(12 if i%2 else -12)} {535+b*.6} {X} {Y}", c="#6b5238" if not hasta else "#3a2413", k=k + 3) + yol(f"M400 530C{400+a*.2} {560} {X-a*.25+(12 if i%2 else -12)} {535+b*.6} {X} {Y}", c=renk, k=k)
            for j in ((.45, 1), (.62, -1), (.8, 1)) if not hasta else ((.6, 1),):
                xx, yy = 400 + a * j[0], 535 + b * j[0]; s += yol(f"M{f1(xx)} {f1(yy)}q{j[1]*12} 6 {j[1]*22} 26", c=renk, k=max(2, k * .5))
        return s
    def bitki(yap, sap, renk, koyu):
        s = ""
        for (x, y, r, d, bx, by) in yap: s += yol(f"M{bx} {by}Q{(bx+x)/2} {min(by, y)-8 if not d or abs(d) < 100 else min(by,y)-26} {x} {y}", c=K, k=10) + yol(f"M{bx} {by}Q{(bx+x)/2} {min(by, y)-8 if not d or abs(d) < 100 else min(by,y)-26} {x} {y}", c=sap, k=6)
        return s + "".join(sard_yaprak(x, y, r, d, renk, koyu) for x, y, r, d, _, _ in yap)
    a = ortak() + golge(400, 842, 210) + el(400, 794, 226, 15, "#9c5236", K, 4) + yol(pot, "#c96f4a", k=5) + yol(ic, "#8a6242", K, 3) + kirp(ic, "".join(el(f1(q.uniform(262, 538)), f1(q.uniform(524, 796)), f1(q.uniform(5, 13)), f1(q.uniform(4, 9)), q.choice(["#75502f", "#9c7350", "#6a4729"]), "none", 0) for _ in range(170)) + kok("#fdf8ea", 9, False)) + dik(222, 494, 356, 34, "#d9805a", 6, k=5)
    a += yol("M400 535C396 440 404 330 400 200", c=K, k=22) + yol("M400 535C396 440 404 330 400 200", c="#6fa04e", k=16)
    a += bitki([(255, 420, 66, -62, 400, 470), (548, 416, 66, 62, 400, 466), (262, 305, 66, -52, 400, 370), (540, 300, 66, 52, 400, 366), (300, 200, 60, -36, 400, 280), (502, 196, 60, 38, 400, 276), (400, 165, 60, 0, 400, 220)], "#6fa04e", "#5cab4c", "#2f6a30") + yol("M174 794Q400 830 626 794L598 838Q400 852 202 838z", "#d9805a", k=4) + yol("M196 806L214 832", c="#fff", k=6, op=.4)
    b = ortak() + golge(400, 842, 210) + el(400, 794, 226, 15, "#8cc8e8", K, 4) + yol(pot, "#c96f4a", k=5) + yol(ic, "#4a3626", K, 3) + kirp(ic, "".join(el(f1(q.uniform(262, 538)), f1(q.uniform(524, 796)), f1(q.uniform(7, 15)), f1(q.uniform(4, 8)), q.choice(["#3b2a1d", "#574030", "#3f5a6b"]), "none", 0, .8) for _ in range(120)) + dik(250, 515, 300, 290, "#5a93b8", c="none", k=0, op=.35) + kok("#7a4a24", 5, True) + "".join(yol(f"M{x} {y}c-9 14-9 22 0 22s9-8 0-22z", "#a9daf2", "#4b86a8", 2) for x, y in [(300, 600), (500, 640), (330, 720), (470, 740), (400, 770), (515, 560), (290, 660)]))
    b += dik(222, 494, 356, 34, "#d9805a", 6, k=5) + yol("M400 535C392 450 420 360 404 250", c=K, k=20) + yol("M400 535C392 450 420 360 404 250", c="#b3a94c", k=14)
    b += bitki([(268, 452, 60, -128, 398, 440), (540, 440, 60, 130, 400, 430), (270, 330, 62, -132, 412, 360), (548, 322, 62, 130, 412, 350), (330, 235, 56, -128, 404, 262), (478, 238, 56, 128, 404, 258)], "#b3a94c", "#ecd24a", "#a08416")
    b += yol("M232 498Q400 470 568 498Q400 520 232 498z", "#8cc8e8", "#3c82b3", 3, .9) + el(330, 496, 40, 4, "#fff", "none", 0, .7) + cizgi(192, 796, 262, 802, "#fff", 4) + cizgi(540, 802, 604, 796, "#fff", 4) + yol("M174 794Q400 830 626 794L598 838Q400 852 202 838z", "#d9805a", k=4) + yol("M196 806L214 832", c="#fff", k=6, op=.4)
    return paneller([a, b], W, H)
R["P43"] = p43()
def elma(x, y, r=18):
    d, u = grad("#ff8d7a", "#c92a22", "r"); return d + el(x, y, r, r * .95, u, "#7d1a1c", 2.5) + yol(f"M{x} {y-r*.8}q2-8 6-11", c="#5d3b1c", k=3)
def elma_yaprak(x, y, b, don=0):
    d, u = grad("#83cc62", "#4a9540"); o = []
    for i in range(33):
        t = i / 32; w = 78 * math.sin(math.pi * t ** .8) ** .8 if 0 < t < 1 else 0; o.append((w + (5 if i % 2 else 0) * (0 < i < 32), -300 * t))
    P = o + [(-a, c) for a, c in o[-2:0:-1]]; s = yol("M0 0Q-4 50 10 96", c=K, k=13) + yol("M0 0Q-4 50 10 96", c="#8fae5a", k=8) + d + yol(yk(P, 3), u, "#2c6a2b", 4) + yol("M0 0V-288" + "".join(f"M0 {-h}Q{i*34} {-h-14} {i*w} {-h-44}" for h, w in [(28, 58), (72, 70), (118, 68), (164, 56), (208, 38)] for i in (1, -1)), c="#d6efb4", k=4)
    return d + g(s, x, y, b, don)
def p52():
    W, H = 440, 620; q = random.Random(4)
    a = dik(0, 0, W, 440, "#dff0f8", c="none", k=0) + dik(0, 440, W, 180, "#a97c50", c="none", k=0) + dik(0, 432, W, 22, "#8cbf6a", c="none", k=0) + cizgi(0, 432, W, 432, "#4c7d35", 3) + "".join(el(q.randint(0, W), q.randint(470, 612), q.randint(3, 8), q.randint(3, 6), "#8d6540", "none", 0) for _ in range(40))
    KK = [("M220 430C214 480 226 530 218 590", 13), ("M210 440C180 470 130 480 80 540", 11), ("M230 440C262 470 310 480 360 542", 11), ("M204 450C190 500 160 540 150 594", 8), ("M236 450C250 500 286 540 296 592", 8), ("M120 498C100 500 70 498 40 512", 5), ("M322 500C350 500 380 500 404 516", 5)]
    a += "".join(yol(p, c=K, k=k + 4) for p, k in KK) + "".join(yol(p, c="#e6c28e", k=k) for p, k in KK)
    a += yol("M186 446C202 400 200 340 196 280L130 210H176L212 250L220 170L236 250L274 206H316L246 290C242 340 242 400 256 446z", "#8a6242", k=4) + yol("M214 430C218 380 216 340 214 300M230 420V350", c="#5d3b1c", k=3)
    for z, (x, y, rx, ry) in enumerate([(120, 200, 92, 74), (322, 198, 92, 74), (160, 120, 92, 74), (284, 118, 92, 74), (222, 84, 92, 66), (222, 178, 104, 82)]): a += yol(blob(x, y, rx, ry, 13, z + 3, .06), "#5b9a4b" if z < 5 else "#6bab58", "#2f6a30", 3.5 if z < 5 else 0)
    a += "".join(yaprak(q.randint(60, 380), q.randint(70, 250), 24, q.randint(0, 360), "#86c56c") for _ in range(26)) + "".join(elma(x, y) for x, y in [(90, 190), (150, 110), (222, 70), (300, 120), (360, 200), (190, 190), (262, 178), (130, 240), (310, 246), (222, 134)])
    b = elma_yaprak(205, 470, 1.32, 10)
    def yh(x, y, w, h, r):
        s = "".join(kloro(f1(x + (w / 2 - 17) * i), f1(y + h * j), 30, 90 + r.randint(-14, 14), False) for i in (1, -1) for j in (-.3, 0, .3)) + "".join(kloro(f1(x + w * j), f1(y + (h / 2 - 14) * i), 30, r.randint(-14, 14), False) for i in (1, -1) for j in (-.18, .18))
        return s + koful(x, y, w * .24, h * .22) + el(f1(x + w * .1), f1(y + h * .24), 9, renk="#8e63b5", c="#4b2a6b", k=2)
    c = doku(-10, -20, W + 10, H + 10, 134, 108, "#4f9a45", "#e0f2c6", 9, yh, 4, .05)
    n = yol(yk([(30, 130), (410, 124), (414, 488), (26, 494)], 34), "#6fb35a", "#24592a", 5) + yol(yk([(54, 154), (386, 148), (390, 464), (50, 470)], 24), "#e0f2c6", "#c9762b", 4) + koful(222, 306, 96, 76) + cekirdek(292, 408, 34) + "".join(kloro(x, y, 74, z) for x, y, z in [(110, 190, -10), (200, 182, 4), (292, 184, 0), (350, 240, 84), (354, 330, 92), (92, 270, 86), (90, 356, 95), (120, 432, 14), (205, 434, -4), (352, 420, 60)])
    w, h, s = paneller([a, b, c, n], W, H)
    for i in range(3): x = 4 + (i + 1) * W + i * 16 + 8; s += el(x, 580, 42, renk="#ffffff", c=K, k=3) + g(cizgi(12, 12, 27, 27, "#8a5a36", 9) + el(-4, -4, 19, renk="#d3edfb", c="#4a5560", k=5) + yol("M-15-7A13 13 0 0 1-6-16", c="#fff", k=3), x, 580)
    return w, h, s
R["P52"] = p52()

def kase(x, y, r, tur, t):
    """Üstten kâse; 40 boncuk."""
    q = random.Random(t); s = el(x + 8, y + 14, r, renk="#000", c="none", k=0, op=.16) + el(x, y, r, renk="#fbfbf8", k=4) + el(x, y, r * .87, renk="#e7ebed", c="#9aa6b0", k=2.5); P = []; m = r * .15; n = 0
    # 40 konum: halkalar 1+6+12+21
    for k, (adet, yr) in enumerate([(1, 0), (6, .21), (12, .42), (21, .64)]):
        for i in range(adet): a = 2 * math.pi * i / adet + k * .5; P.append((x + r * yr * math.cos(a) * 1.08, y + r * yr * math.sin(a) * 1.08))
    assert len(P) == 40
    if tur == "top": d, u = grad("#ff9a8e", "#c92a22", "r"); s += d + "".join(el(f1(a), f1(b), m * .62, renk=u, c="#7d1a1c", k=2.2) + el(f1(a), f1(b), m * .16, renk="#5d1012", c="none", k=0) for a, b in P)
    elif tur == "kup": s += "".join(g(dik(-m * .55, -m * .55, m * 1.1, m * 1.1, "#62b34e", 3, "#24592a", 2.2) + yol(f"M{-m*.55} {-m*.55}l{m*.25} {m*.25}H{m*.55}M{-m*.3} {-m*.3}V{m*.55}", c="#a6de8a", k=2) + el(m * .12, m * .12, m * .15, renk="#1f4d22", c="none", k=0), f1(a), f1(b), 1, q.randint(0, 80)) for a, b in P)
    else: s += "".join(g(cokgen([(f1(m * .8 * (1 if i % 2 == 0 else .48) * math.sin(i * math.pi / 5)), f1(-m * .8 * (1 if i % 2 == 0 else .48) * math.cos(i * math.pi / 5))) for i in range(10)], "#ffd53d", "#a87a08", 2.2) + el(0, 0, m * .15, renk="#8a6208", c="none", k=0), f1(a), f1(b), 1, q.randint(0, 72)) for a, b in P)
    return s + yol(f"M{x-r*.9} {y-r*.25}A{r*.93} {r*.93} 0 0 1 {x-r*.25} {y-r*.9}", c="#fff", k=6, op=.9)
def kutu_ust(x, y, w, h):
    return dik(x + 8, y + 12, w, h, "#000", 14, "none", 0, .13) + dik(x, y, w, h, "#e3f2f8", 16, "#5f8396", 4, .9) + dik(x + w * .06, y + h * .08, w * .88, h * .84, "#f2f9fc", 10, "#8fb0c0", 2.5, .95) + yol(f"M{x+w*.12} {y+h*.42}L{x+w*.32} {y+h*.14}M{x+w*.12} {y+h*.62}L{x+w*.46} {y+h*.14}", c="#fff", k=8) + dik(x + w * .4, y + h - 5, w * .2, 12, "#5a93b8", 4, k=2.5) + dik(x + w * .4, y - 7, w * .2, 12, "#5a93b8", 4, k=2.5)
def poset(x, y, don):
    return g(dik(5, 8, 120, 150, "#000", 6, "none", 0, .12) + dik(0, 0, 120, 150, "#eff7fa", 6, "#7f9fb0", 3, .85) + dik(0, 10, 120, 12, "#e2483d", 2, "#8a1f1a", 2) + yol("M16 50L52 36M16 78L88 44M22 130Q60 118 100 134", c="#fff", k=6) + yol("M12 140Q60 128 108 142", c="#a9c4d1", k=2), x, y, 1, don)
def p54():
    W, H = 1780, 920; s = duvar(W, H, "#d6ab78") + "".join(cizgi(0, y, W, y, "#a97c4c", 3, op=.6) for y in (230, 460, 690)) + "".join(yol(f"M{x} {y}q80-22 170 0t170 2", c="#b5854f", k=2.5, op=.55) for x, y in [(60, 60), (900, 110), (1350, 330), (500, 400), (30, 560), (1200, 640), (760, 800), (200, 850)])
    s += kase(230, 235, 200, "top", 1) + kase(690, 235, 200, "kup", 2) + kase(1150, 235, 200, "yildiz", 3)
    s += "".join(poset(x, y, d) for x, y, d in [(1410, 50, -6), (1580, 40, 5), (1400, 240, 4), (1580, 245, -5)])
    s += "".join(kutu_ust(x, 545, 290, 230) for x in (50, 385, 720)) + kutu_ust(1080, 480, 640, 390)
    return W, H, s
R["P54"] = p54()
def amip(x, y, b=1):
    d, u = grad("#f1f6ea", "#bcd3b4", "r"); o = egri([(-250, 30), (-210, -70), (-120, -110), (-60, -190), (0, -200), (10, -130), (70, -120), (150, -150), (240, -160), (262, -120), (200, -88), (150, -60), (132, -14), (160, 30), (230, 44), (268, 78), (240, 112), (150, 112), (80, 120), (50, 190), (-10, 214), (-50, 160), (-120, 150), (-190, 190), (-236, 170), (-206, 110)])
    s = d + yol(o, u, "#4f7354", 6) + kirp(o, nokta(-240, -190, 250, 200, 170, "#7d9f7b", (2, 5), 6, .55)) + yol(o, "none", "#ffffff", 2, .0)
    s += cekirdek(-70, 10, 50) + el(-160, 40, 24, renk="#d3edfb", c="#3c82b3", k=3) + el(30, -50, 20, renk="#c99a4e", c="#8a6228", k=3, op=.9) + el(20, 90, 24, renk="#c99a4e", c="#8a6228", k=3, op=.9) + el(-90, -80, 15, renk="#c99a4e", c="#8a6228", k=3, op=.9)
    return g(s + el(222, -22, 27, 23, "#7ea63a", "#3f5c1a", 4) + el(214, -28, 8, 5, "#c5de8d", "none", 0), x, y, b)
def papatya(x, y, b=1):
    s = "".join(el(0, 0, 128, 27, "#ffffff" if i % 2 else "#eef2f5", "#8e9ba6", 3, ek=f'transform="rotate({a}) translate(165 0)"') for i, a in enumerate(range(0, 360, 18)))
    d, u = grad("#ffdf5a", "#e9a51d", "r"); return g(f'<g transform="scale(1 .42)">{s}</g>' + d + el(0, -6, 92, 44, u, "#a87208", 4) + nokta(-74, -34, 74, 24, 70, "#b87a0c", (2.5, 4.5), 3, .75), x, y, b)
def ari(x, y, b=1):
    q = random.Random(7); d, u = grad("#f7c54a", "#d98d1c"); s = d
    k = lambda P, c="#2a2320", w=9: yol(P, c=c, k=w)
    s += k("M-40 62L-74 104L-66 150") + k("M0 70L-8 118L18 158") + k("M46 62L92 98L98 148") + "".join(el(a, c, 11, 6, "#2a2320", "none", 0) for a, c in [(-62, 152), (24, 160), (104, 150)]) + el(84, 116, 17, 25, "#f2a62b", "#8a5a10", 3)
    ab = "M44-30C110-62 196-44 226 22C236 52 214 66 188 60C132 62 76 58 48 36z"; s += yol(ab, u, "#2a2320", 5) + kirp(ab, "".join(yol(f"M{a} -80Q{a+34} 0 {a-8} 90", c="#2a2320", k=17) for a in (92, 132, 170, 206)) + yol("M80-34Q140-52 190-16", c="#fff", k=9, op=.4))
    th = blob(0, 4, 70, 64, 12, 3, .04); s += yol(th, "#c98a2a", "#5d3b12", 4) + "".join(cizgi(f1(z * 60 * math.cos(a)), f1(4 + z * 56 * math.sin(a)), f1((z * 60 + 16) * math.cos(a + .2)), f1(4 + (z * 56 + 16) * math.sin(a + .2)), c, 3) for z, n, c in [(1, 44, "#8a5a1c"), (.72, 34, "#f0c469"), (.42, 20, "#8a5a1c")] for a in (2 * math.pi * i / n for i in range(n)))
    s += yol("M-128-10C-128-54-74-58-58-24C-48 4-58 44-88 48C-116 48-130 24-128-10z", "#4a3a26", "#1f1812", 4) + el(-102, -8, 19, 30, "#17120e", "#000", 2) + el(-108, -20, 6, 9, "#fff", "none", 0, .75) + k("M-96-46C-104-84-130-92-150-84", w=6) + k("M-80-46C-78-90-104-114-128-112", w=6) + k("M-106 44Q-118 64-112 84", w=6)
    kn = lambda p, v: yol(p, "#dff1fa", "#5f7f92", 3.5, .78) + yol(v, c="#5f7f92", k=2.2, op=.8)
    s += kn("M26-44C60-110 140-160 186-138C200-112 120-46 40-34z", "M30-42Q100-90 178-134M70-66Q110-64 146-86") + kn("M-4-50C-10-140 62-226 128-220C154-190 96-84 16-40z", "M2-48Q50-140 122-212M30-100Q70-96 112-130M44-124L60-186M20-80Q12-130 40-180")
    return g(s, x, y, b)
def p58():
    W, H = 820, 700; a = duvar(W, H, "#e9edf0") + alan(410, 350, 332, amip(404, 352, 1.08), "#eef6fa")
    d, u = grad("#bfe3f4", "#e9f5e3"); b = d + dik(0, 0, W, H, u, c="none", k=0) + el(120, 180, 90, 60, "#cfe8b8", "none", 0, .6) + el(700, 130, 110, 70, "#cfe8b8", "none", 0, .6) + el(690, 640, 200, 90, "#a9d088", "none", 0, .6) + el(90, 660, 190, 90, "#a9d088", "none", 0, .6)
    b += yol("M410 560C402 620 420 670 412 710", c="#35683a", k=20) + yol("M410 560C402 620 420 670 412 710", c="#7bb865", k=13) + g(yaprak(0, 0, 130, 66, "#6fae5a") + yaprak(0, 10, 120, -70, "#6fae5a"), 412, 690) + papatya(410, 520, 1.25) + ari(390, 318, 1.24)
    return paneller([a, b], W, H)
R["P58"] = p58()
def p60():
    W, H = 1700, 900; q = random.Random(9); s = dik(0, 0, W, 330, "#e2f1f8", c="none", k=0) + dik(0, 330, W, H - 330, "#9a6d45", c="none", k=0) + "".join(el(q.randint(0, W), q.randint(350, H), q.randint(4, 15), q.randint(3, 9), q.choice(["#7d5534", "#b3855a", "#87603c"]), "none", 0, .7) for _ in range(150)) + yol("M0 330Q200 318 420 330T850 328T1300 332T1700 328", c="#6b4a2a", k=6)
    # yapraklar
    def tuy(x, y, b, don):
        k = yol("M0 0Q6-110 0-250", c="#3b7a35", k=7)
        for h in range(70, 250, 26):
            for i in (1, -1):
                L = (270 - h) * .42; k += yol(f"M2-{h}L{f1(i*L)} {f1(-h-L*.62)}", c="#3b7a35", k=4.5) + "".join(yol(f"M{f1(i*L*t)} {f1(-h-L*.62*t)}l{f1(i*L*.3)}-3M{f1(i*L*t)} {f1(-h-L*.62*t)}l{f1(i*L*.04)} {f1(-L*.3)}", c="#5cab4c", k=5) for t in (.45, .72, 1))
        return g(k + yol("M0-250l-12-22M0-250v-28M0-250l12-22", c="#5cab4c", k=5), x, y, b, don)
    s += tuy(300, 340, 1.12, -40) + tuy(360, 340, 1.12, 40) + tuy(315, 336, 1.14, -19) + tuy(348, 336, 1.14, 20) + tuy(330, 330, 1.12, 0)
    d, u = grad("#ffa04a", "#d9640f", "x", "#f58220"); kk = "M250 348C262 322 398 322 412 348C424 440 392 610 356 730C346 770 340 810 334 850C326 810 318 770 306 730C270 610 238 440 250 348z"
    s += d + "".join(yol(p, c="#e9b37a", k=4) for p in ("M262 480q-50 10-74 44", "M404 450q46 14 66 40", "M288 640q-46 14-60 46", "M376 610q50 8 72 44", "M318 780q-30 12-38 34")) + yol(kk, u, "#9a430a", 5) + "".join(yol(p, c="#a84c0c", k=3.5, op=.7) for p in ("M252 420q26 12 54 6", "M408 390q-28 14-60 6", "M262 520q22 10 46 4", "M396 500q-26 12-52 6", "M280 600q18 8 34 4", "M376 590q-20 8-40 4", "M300 690q12 6 24 2", "M360 670q-14 8-28 4")) + yol("M284 372Q276 470 300 580", c="#fff", k=10, op=.4) + el(330, 340, 62, 12, "#4f8f45", "#2c6a2b", 3)
    # kesilen yer + dilim
    s += yol("M242 440Q331 466 420 440M246 478Q331 504 415 478", c="#fff", k=4, ek='stroke-dasharray="12 9"') + cizgi(424, 442, 742, 268, "#ffffff", 4, "4 12") + cizgi(420, 478, 742, 692, "#ffffff", 4, "4 12")
    X, Y = 960, 480; s += el(X + 12, Y + 20, 312, 300, "#000", "none", 0, .2) + yol(blob(X, Y, 308, 300, 16, 4, .015), "#c9580c", "#8a3c08", 5) + yol(blob(X, Y, 292, 284, 16, 5, .015), "#f58220", "none", 0)
    s += "".join(cizgi(f1(X + 176 * math.cos(a)), f1(Y + 172 * math.sin(a)), f1(X + (222 + 40 * (i % 2)) * math.cos(a)), f1(Y + (216 + 40 * (i % 2)) * math.sin(a)), "#d9640f", 4, op=.7) for i, a in enumerate(2 * math.pi * j / 48 for j in range(48)))
    s += yol(blob(X, Y, 160, 155, 14, 9, .03), "#ffd477", "#c9820f", 6) + "".join(yol(f"M{f1(X+30*math.cos(a))} {f1(Y+30*math.sin(a))}L{f1(X+142*math.cos(a+.06))} {f1(Y+137*math.sin(a+.06))}", c="#e0a22c", k=7) for a in (2 * math.pi * j / 18 for j in range(18))) + yol(blob(X, Y, 34, 32, 9, 2, .08), "#ffe9b0", "#c9820f", 3)
    # büyüteç: dış halka üzerinde
    s += el(1172, 330, 34, renk="none", c="#1f2933", k=5) + cizgi(1186, 299, 1290, 135, "#1f2933", 4) + cizgi(1190, 359, 1290, 475, "#1f2933", 4)
    s += g(dik(-20, 218, 40, 230, "#8a5a36", 14, k=4), 1445, 305, 1, -18) + alan(1445, 305, 218, doku(1220, 80, 1670, 530, 92, 72, "#c9580c", "#ffb468", 7, lambda x, y, w, h, r: el(f1(x + r.uniform(-.2, .2) * w), f1(y + r.uniform(-.15, .15) * h), 9, 8, "#8e63b5", "#4b2a6b", 2) + "".join(el(f1(x + r.uniform(-.38, .38) * w), f1(y + r.uniform(-.34, .34) * h), 4.5, 3, "#e8701a", "none", 0) for _ in range(6)), 3, .08), "#ffb468") + el(1445, 305, 224, renk="none", c="#4a5560", k=16)
    return W, H, s
R["P60"] = p60()
bas(__file__, R)
