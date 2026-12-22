import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
from ortak import _kap, _koyu, _acik
R = {}
# ---- P17 bot tabanları
TB = "M260 40C345 38 398 105 396 210C394 300 362 350 356 420C352 480 372 520 370 590C368 670 320 706 258 706C196 706 152 668 150 592C148 520 166 480 162 418C156 340 122 300 124 208C126 100 178 42 260 40z"
def taban(tur):
    i = _id_(); d, u = grad("#6d6259", "#4e453e", "x"); s = d + f'<clipPath id="{i}"><path d="{TB}"/></clipPath>'
    s += g(yol(TB, "#000", "none", 0, .15), 12, 14)
    if tur == "L":  # yan dişler dışa taşar
        for k in range(9):
            y = 95 + k * 66; w = [118, 140, 142, 136, 118, 104, 106, 116, 104][k]
            s += dik(258 - w - 6, y, 2 * w + 12, 38, "#3b332d", 8)
    s += yol(TB, u if tur != "L" else "#3a322c", k=5)
    r = random.Random(3); c = f'<g clip-path="url(#{i})">'
    if tur == "K": c += yol("M190 110C160 170 160 250 185 320", c="#fff", k=16, op=.16) + yol("M190 520C182 560 186 610 205 645", c="#fff", k=14, op=.16)
    if tur == "M":
        for k in range(17):
            y = 90 + k * 36; bos = r.random() < .3; a = r.randint(-20, 30)
            c += yol(f"M{150+a} {y}q55 14 105 3" + ("" if bos else f"t{95-a} 6"), c="#3d352f", k=2, op=.55)
        c += el(230, 170, 60, 74, "#8a7d72", "none", 0, .35) + el(255, 610, 60, 50, "#8a7d72", "none", 0, .35)
    if tur == "L":
        def dis(p):
            o = [(a + 7, b + 10) for a, b in p]
            return cokgen(o, "#1f1a16", "none", 0) + cokgen(p, "#857668", "#231d19", 3.5) + cokgen([(p[0][0] + 6, p[0][1] + 5), (p[1][0] - 6, p[1][1] + 5), (p[1][0] - 9, p[1][1] + 12), (p[0][0] + 9, p[0][1] + 12)], "#b3a597", "none", 0)
        for k in range(9):
            y = 78 + k * 68; w = [92, 122, 128, 122, 104, 92, 95, 104, 88][k]
            if k == 4 or k == 3 and 0: 
                c += dis([(258 - 74, y), (258 + 74, y), (258 + 60, y + 34), (258 - 60, y + 34)]); continue
            c += dis([(258 - w, y), (258 - w + 46, y), (258 - w + 58, y + 40), (258 - w + 6, y + 40)]) + dis([(258 + w - 46, y), (258 + w, y), (258 + w - 6, y + 40), (258 + w - 58, y + 40)])
            if w > 100: c += dis([(258 - 38, y + 8), (258 + 38, y + 8), (258 + 22, y + 46), (258 - 22, y + 46)])
        c += ""
    return s + c + "</g>" + yol(TB, "none", k=5)
_say = [0]
def _id_(): _say[0] += 1; return f"q{_say[0]}"
R["P17"] = paneller([g(taban(t), 0, 10) for t in "KLM"], 520, 760)

# ---- P22 körling
def tas_ust(x, y, r=52):
    d, u = grad("#c3c9ce", "#7b848c", "r"); return el(x + 6, y + 9, r, renk="#000", c="none", k=0, op=.18) + d + el(x, y, r, renk=u, k=4) + el(x, y, r * .72, renk="#aeb6bc", k=2) + dik(x - r * .7, y - 11, r * 1.25, 22, "#e0b12e", 11) + el(x + r * .38, y, 15, renk="#e0b12e")
def supurge(x, y, don):
    return g(dik(-14, -330, 28, 330, "#f1f4f6", 12) + dik(-14, -330, 28, 70, "#2f3b4a", 10) + dik(-24, -14, 48, 26, "#4a5560", 6) + dik(-64, 8, 128, 34, "#c0392b", 8) + dik(-60, 40, 120, 14, "#f3e3b5", 4), x, y, .62, don)
def pist(tur):
    r = random.Random(5); H = 340; s = dik(0, 0, 1700, H, "#dcebf3", c="none", k=0) + dik(0, 0, 1700, 22, "#4f6f95", k=2) + dik(0, H - 22, 1700, 22, "#4f6f95", k=2)
    s += "".join(el(1480, 170, q, renk=c, c="#7c94a5", k=2, op=.55) for q, c in ((135, "#7fb0dc"), (92, "#f4f9fc"), (52, "#e79a92"), (18, "#f4f9fc")))
    s += cizgi(130, 22, 130, H - 22, "#c62828", 9)
    x = 700 if tur == 1 else 1370
    for _ in range(620):
        a, b = r.randint(150, 1690), r.randint(30, H - 34)
        if tur == 2 and 95 < b < 245: continue
        s += el(a, b, r.choice([4, 5, 6.5]), renk="#ffffff", c="#8fb0c4", k=1.6)
    if tur == 2:
        d, u = grad("#a9d9f2", "#d5f0fc", "y", "#f3fcff"); s += d + dik(135, 100, 1560, 140, u, c="#8cbcd6", k=2) + "".join(yol(f"M{q} 118l70 0M{q+30} 134l90 0M{q+260} 214l110 0", c="#fff", k=7) for q in range(180, 1600, 330))
    s += cizgi(150, 170, x - 60, 170, "#7d97a8", 3, "14 12") + tas_ust(x, 170)
    if tur == 2: s += supurge(870, 235, 118) + supurge(1010, 100, 74)
    return s
W, H, sv = paneller([pist(1), pist(2)], 1700, 340, ara=30, satir=2); R["P22"] = (W, H, sv)

# ---- P24 bisiklet
def bisiklet():
    s = duvar(1700, 980, "#ffffff") + dik(0, 902, 1700, 78, "#e4e8eb", c="none", k=0) + cizgi(0, 902, 1700, 902, K, 3)
    A, B, P, S, H1, H2 = (480, 670), (1250, 670), (810, 710), (715, 330), (1130, 330), (1158, 415)
    for x, y in (A, B):
        s += "".join(cizgi(x + 14 * math.cos(a + .5 * (-1) ** i), y + 14 * math.sin(a + .5 * (-1) ** i), x + 196 * math.cos(a), y + 196 * math.sin(a), "#a3adb5", 2) for i, a in enumerate(k * math.pi / 14 for k in range(28)))
        s += el(x, y, 218, renk="none", c="#2b333c", k=28) + el(x, y, 198, renk="none", c="#c5ced5", k=12) + el(x, y, 204, renk="none", c=K, k=2) + el(x, y, 191, renk="none", c=K, k=2)
        s += "".join(cizgi(x + 226 * math.cos(a), y + 226 * math.sin(a), x + 233 * math.cos(a + .02), y + 233 * math.sin(a + .02), "#0f1418", 6) for a in (k * 2 * math.pi / 72 for k in range(72)))
    # arka krank + kadro
    s += cizgi(*P, 725, 632, K, 20) + cizgi(*P, 725, 632, "#8b98a4", 13) + dik(672, 618, 92, 20, "#2b333c", 4)
    def boru(a, b, k=22, c="#2f8f8a"): return cizgi(*a, *b, K, k + 6) + cizgi(*a, *b, c, k) + cizgi(a[0], a[1] - 3, b[0], b[1] - 3, "#fff", 4, op=.35)
    s += boru(A, P, 14) + boru(A, (728, 385), 12) + boru(P, (700, 270), 22) + boru((730, 400), (1138, 350), 22) + boru(P, (1155, 405), 26)
    s += boru((1120, 290), H2, 28) + yol(f"M1158 415C1176 480 1205 580 {B[0]} {B[1]}", c=K, k=24) + yol(f"M1158 415C1176 480 1205 580 {B[0]} {B[1]}", c="#3a4652", k=17)
    # sele, gidon
    s += cizgi(700, 280, 690, 235, "#aab4bc", 14) + yol("M590 214C600 192 650 196 700 204C750 210 790 206 806 218C800 236 740 232 700 246C660 262 596 256 590 214z", "#4b3a30")
    s += boru((1120, 290), (1108, 235), 14, "#8b98a4") + yol("M1108 236C1150 222 1190 222 1204 246C1210 268 1180 276 1150 274", c=K, k=20) + yol("M1108 236C1150 222 1190 222 1204 246C1210 268 1180 276 1150 274", c="#aab4bc", k=13) + _kap(1160, 274, 1090, 268, 18, "#4b3a30", K)
    # zincir ve dişliler
    r1, r2 = 66, 30; al = math.atan2(P[1] - A[1], P[0] - A[0]); D = math.hypot(P[0] - A[0], P[1] - A[1]); be = math.acos((r1 - r2) / D)
    def zincir(p, q): return cizgi(*p, *q, "#20262c", 12) + cizgi(*p, *q, "#c9a24a", 6, "2 13")
    s += el(*A, 24, renk="#8b98a4") + el(*P, 58, renk="#c5ced5", k=5) + "".join(el(P[0] + 34 * math.cos(a), P[1] + 34 * math.sin(a), 13, renk="#ffffff", k=2.5) for a in (k * 2 * math.pi / 5 for k in range(5)))
    for sg in (-1, 1):
        an = al + sg * (math.pi - be); 
        p = (P[0] + r1 * math.cos(al + sg * (math.pi - be) ), P[1] + r1 * math.sin(al + sg * (math.pi - be))); q = (A[0] + r2 * math.cos(an), A[1] + r2 * math.sin(an)); s += zincir(p, q)
    def yay_(C, r, a0, a1):
        d = "M" + "L".join(f"{C[0]+r*math.cos(a0+(a1-a0)*i/30):.1f} {C[1]+r*math.sin(a0+(a1-a0)*i/30):.1f}" for i in range(31)); return yol(d, c="#20262c", k=12) + yol(d, c="#c9a24a", k=6, ek='stroke-dasharray="2 13"')
    s += yay_(P, r1, al - (math.pi - be), al + (math.pi - be)) + yay_(A, r2, al + math.pi - be, al + math.pi + be)
    # ön krank ve pedal
    s += cizgi(*P, 895, 788, K, 24) + cizgi(*P, 895, 788, "#aab4bc", 16) + el(*P, 15, renk="#56616c") + dik(838, 778, 116, 24, "#2b333c", 5) + "".join(cokgen([(842 + i * 16, 779), (850 + i * 16, 767), (858 + i * 16, 779)], "#4a5560", K, 2) for i in range(7)) + el(895, 790, 7, renk="#c5ced5", k=2)
    # frenler (ön ve arka)
    for (cx, cy), a in ((B, math.radians(-110)), (A, math.radians(-49))):
        x, y = cx + 199 * math.cos(a), cy + 199 * math.sin(a); u, v = cx + 262 * math.cos(a), cy + 262 * math.sin(a)
        s += g(dik(-10, -58, 20, 60, "#8b98a4", 5) + dik(-36, -13, 72, 26, "#d2452f", 6) + "".join(cizgi(-22 + 15 * i, -11, -22 + 15 * i, 11, "#7c2014", 3) for i in range(4)), round(x, 1), round(y, 1), 1, round(math.degrees(a) + 90, 1))
    s += yol("M1186 256C1240 300 1230 400 1166 418", c=K, k=4)
    # park ayağı
    s += cizgi(660, 700, 610, 898, K, 16) + cizgi(660, 700, 610, 898, "#8b98a4", 9)
    s += isaret("yildiz", 858, 520, 826, 646, 32) + isaret("ucgen", 1430, 330, 1186, 480, 32) + isaret("daire", 250, 800, 455, 899, 28) + isaret("kare", 1010, 850, 938, 772, 30)
    return s
R["P24"] = (1700, 980, bisiklet())

# ---- P25 fren izleri
def yol_ust(iz):
    s = dik(0, 0, 520, 780, "#9cc182", c="none", k=0) + dik(90, 0, 340, 780, "#8e959b", c="none", k=0) + dik(104, 0, 6, 780, "#fff", c="none", k=0) + dik(410, 0, 6, 780, "#fff", c="none", k=0)
    s += "".join(el(a, b, 5, 3, "#6fa257", "none", 0) for a, b in ((30, 80), (60, 300), (25, 480), (55, 690), (470, 40), (495, 260), (460, 420), (490, 640)))
    y0 = 700; s += cizgi(116, y0, 404, y0, "#fff", 12, "28 20")
    ya = y0 - iz  # arka tekerin son yeri
    for x in (222, 298): s += dik(x - 11, ya, 22, iz, "#2b2f33", 3, "none", 0, .82) + "".join(cizgi(x - 5 + 5 * k, ya + 4, x - 5 + 5 * k, y0 - 4, "#6b7176", 1.5, op=.7) for k in range(3))
    return s + araba_ust(260, ya - 57 * 1.0, 190, "#d9443a", -90)
R["P25"] = paneller([yol_ust(v) for v in (270, 510, 70)], 520, 780)

# ---- P27 rampa deneyi
def duzenek(x0, n, tur):
    yt = 560; hk = n * 36; ren = ["#3f77b0", "#c0563f", "#5b9a4b", "#d9a441", "#7d5ba6", "#2f8f8a"]; s = ""
    ust = yt - hk - 0; x1, x2 = x0 + 110, x0 + 440
    # yol
    if tur == "hali":
        d = f"M{x2-6} {yt}"; r = random.Random(2)
        s += dik(x2, yt - 16, 400, 16, "#6f2437", k=2)
        for i in range(101): a = x2 + 400 * i / 100; s += cizgi(a, yt - 10, a + 7 * math.sin(i * .9), yt - r.randint(27, 33), r.choice(["#8a2f45", "#b8475f", "#cf6a7f"]), 6)
    else: s += dik(x2, yt - 14, 400, 14, "#bfe6f2", 2) + cizgi(x2 + 20, yt - 9, x2 + 380, yt - 9, "#fff", 3) + "".join(yol(f"M{x2+60+i*110} {yt-3}l14-9", c="#fff", k=4) for i in range(4))
    for i in range(n): s += kitap(x0 + 105 + (i * 7) % 12, yt - i * 36, 170, 36, ren[(i + (0 if n == 6 else 2)) % 6], -1)
    s += cokgen([(x1, ust - 10), (x2 + 12, yt - 14), (x2 + 12, yt - 2), (x1, ust + 8)], "#e2b478") 
    a = math.degrees(math.atan2(yt - 14 - ust + 10, x2 + 12 - x1)); f = 66
    s += g(araba(0, 0, 124, "#f2c21c", gl=False), x1 + f * math.cos(math.radians(a)), ust - 10 + f * math.sin(math.radians(a)), 1, round(a, 1))
    return s
def p27():
    s = masa(1800, 760, 540, "#c99a6b", "#eaf1ee") + "".join(dik(a, 60, 380, 200, "#fdfdf8", 6, "#a9b7ae", 4) for a in ()) 
    s += dik(0, 0, 1800, 300, "#dfeae6", c="none", k=0) + cizgi(0, 300, 1800, 300, "#a9b9b2", 3)
    s += g(duzenek(20, 6, "hali") + duzenek(920, 2, "cam"), 0, 0)
    # şerit metre
    s += dik(300, 672, 1240, 34, "#f6d64e", 3) + "".join(cizgi(312 + i * 12.2, 673, 312 + i * 12.2, 673 + (20 if i % 5 == 0 else 11), K, 2) for i in range(101)) + dik(1500, 630, 92, 88, "#d9443a", 16) + el(1546, 674, 26, renk="#f3f5f6") + dik(292, 668, 10, 44, "#aab4bc", 2, k=2)
    return s
R["P27"] = (1800, 610, g(p27(), 0, -150))

# ---- P29 dişliler
def disli(cx, cy, n, rp, faz, asin, renk, tohum=1, m=None):
    r = random.Random(tohum); m = m or 2 * rp / n; p = []
    for i in range(n):
        a = faz + i * 2 * math.pi / n; T = 2 * math.pi / n
        if asin: kis, inc, = r.uniform(.62, .95), r.uniform(.5, .75); 
        else: kis, inc = 1, 1
        ro, rr = rp + m * kis * .92, rp - m * 1.12
        q = [(-.30, rr), (-.25 * (inc + 1) / 2, rp - m * .3), (-.13 * inc, ro), (.13 * inc, ro), (.25 * (inc + 1) / 2, rp - m * .3), (.30, rr)]
        if asin and i % 3 == 0: q[3] = (.02, ro - m * .75); q.insert(3, (-.02, ro - m * .1)); q.insert(5, (.13, ro - m * .5))
        if asin and i % 5 == 1: q[2] = (-.2, ro - m * .8)
        p += [(round(cx + R_ * math.cos(a + t * T), 1), round(cy + R_ * math.sin(a + t * T), 1)) for t, R_ in q]
    return p
def disli_ciz(cx, cy, n, rp, faz, asin, renk, tohum=1):
    p = disli(cx, cy, n, rp, faz, asin, renk, tohum); d, u = grad(_acik(renk, .4), _koyu(renk, .8), "r", renk); s = d
    if not asin: s += cokgen(p, "none", "#a8730b", 21) + cokgen(p, "none", "#f6bf33", 16)
    s += cokgen(p, u, K, 3.5)
    if not asin: s += cokgen([(cx + (a - cx) * .97, cy + (b - cy) * .97) for a, b in p], "none", "#ffe48a", 4, .9)
    else:
        r = random.Random(tohum); s += "".join(yol(f"M{cx+rp*.7*math.cos(a):.0f} {cy+rp*.7*math.sin(a):.0f}l{r.randint(-14,14)} {r.randint(-14,14)}", c=_koyu(renk, .6), k=2.5) for a in (r.uniform(0, 6.28) for _ in range(16)))
    s += el(cx, cy, rp * .66, renk="none", c=_koyu(renk, .7), k=3) + "".join(el(cx + rp * .45 * math.cos(a), cy + rp * .45 * math.sin(a), rp * .13, renk="#39434d") for a in (k * math.pi / 3 + faz for k in range(6))) + el(cx, cy, rp * .2, renk="#5b6670") + el(cx, cy, rp * .1, renk="#c9d2d9", k=2)
    return s
def kutu(asin):
    s = dik(0, 0, 820, 700, "#e9eef1", c="none", k=0) + dik(26, 26, 768, 648, "#5f7f98", 26, k=5) + dik(62, 62, 696, 576, "#2f3d49", 14, k=4) + "".join(el(a, b, 11, renk="#c9d2d9") + cizgi(a - 6, b - 4, a + 6, b + 4, K, 3) for a in (44, 776) for b in (44, 350, 656))
    n1, n2, r1 = 18, 12, 180; r2 = r1 * n2 / n1; A = (282, 330); an = math.radians(-14); B = (A[0] + (r1 + r2 + (0)) * math.cos(an), A[1] + (r1 + r2) * math.sin(an))
    s2 = disli_ciz(*A, n1, r1, an, asin, "#9aa7b1", 4) + disli_ciz(round(B[0], 1), round(B[1], 1), n2, r2, an + math.pi + math.pi / n2, asin, "#b0bac2", 9)
    C = (A[0] + r1 * math.cos(an), A[1] + r1 * math.sin(an))
    if asin:
        i = _id_(); s2 += f'<radialGradient id="{i}"><stop offset="0" stop-color="#ff5a2a" stop-opacity=".85"/><stop offset=".5" stop-color="#ff4a1a" stop-opacity=".4"/><stop offset="1" stop-color="#ff4a1a" stop-opacity="0"/></radialGradient><circle cx="{C[0]}" cy="{C[1]}" r="95" fill="url(#{i})"/>'
        r = random.Random(7); s2 += yol("M150 636Q260 596 400 600T660 636z", "#8f9aa3", K, 2)
        for _ in range(95):
            a = r.gauss(400, 115); b = 634 - max(0, 34 - abs(a - 400) * .13) * r.random(); a = min(730, max(90, a)); s2 += g(cokgen([(-9, 0), (-1, -5), (9, 1), (0, 4)], r.choice(["#dfe5e9", "#b7c1c9", "#cfd6db"]), K, 1.2), round(a), round(b), r.uniform(.7, 1.4), r.randint(0, 180))
    else:
        s2 += "".join(yol(f"M{a} {b}q9 14 0 19q-9-5 0-19z", "#f6bf33", "#a8730b", 2) for a, b in ((276, 538), (585, 418)))
    return s + s2
R["P29"] = paneller([kutu(True), kutu(False)], 820, 700)

# ---- P30 kamyonlar
def kamyon(x, y, tur):
    s = golge(x + 380, y + 3, 400) + dik(x + 20, y - 72, 740, 22, "#4a5560", 3)
    s += dik(x, y - 268, 510, 204, "#f1f3f4", 5, k=4) + "".join(cizgi(x + 34 + i * 34, y - 258, x + 34 + i * 34, y - 74, "#c4ccd2", 3) for i in range(14)) + dik(x, y - 92, 510, 14, "#e0a63a", k=2) + dik(x - 6, y - 92, 14, 24, "#d63a2f", 2, k=2)
    s += yol(f"M{x+528} {y-56}V{y-164}Q{x+528} {y-176} {x+542} {y-176}H{x+640}Q{x+662} {y-176} {x+676} {y-150}L{x+704} {y-104}Q{x+752} {y-98} {x+756} {y-82}V{y-44}H{x+528}z", "#3f77b0", k=4)
    s += yol(f"M{x+598} {y-162}H{x+640}Q{x+652} {y-162} {x+662} {y-144}L{x+686} {y-104}H{x+598}z", "#d9eef8") + yol(f"M{x+586} {y-168}V{y-50}M{x+536} {y-80}H{x+750}", c=_koyu("#3f77b0", .6), k=3) + dik(x + 598, y - 94, 26, 7, "#d9dfe3", 2, k=2) + yol(f"M{x+738} {y-86}h17v16h-17z", "#ffe89a", k=2) + dik(x + 726, y - 56, 40, 20, "#56616c", 4) + dik(x + 700, y - 142, 12, 34, "#2b333c", 4, k=2)
    for a in (96, 186, 660): s += teker(x + a, y - 38, 38)
    if tur == "L": s += yol(f"M{x+522} {y-176}V{y-262}C{x+560} {y-260} {x+610} {y-232} {x+646} {y-176}z", "#6fa0cf", k=4) + yol(f"M{x+534} {y-248}C{x+564} {y-242} {x+596} {y-220} {x+624} {y-186}", c="#fff", k=4, op=.6)
    if tur == "M":  # düz dik merdiven + bavullar
        s += dik(x + 528, y - 222, 82, 46, "#a35b3a", 7) + dik(x + 556, y - 232, 26, 12, "none", 4) + cizgi(x + 546, y - 220, x + 546, y - 178, "#6e3a22", 4) + cizgi(x + 592, y - 220, x + 592, y - 178, "#6e3a22", 4) + dik(x + 534, y - 270, 66, 40, "#4c8a5e", 7) + dik(x + 554, y - 279, 24, 11, "none", 4)
        s += dik(x + 618, y - 286, 9, 112, "#d9a441", 2, k=2.5) + dik(x + 640, y - 286, 9, 112, "#d9a441", 2, k=2.5) + "".join(dik(x + 616, y - 276 + i * 19, 36, 7, "#e8bd62", 2, k=2) for i in range(6)) + yol(f"M{x+526} {y-196}H{x+654}", c="#c62828", k=3)
    return s
AK = "#3d9fd6"
def akim(d, k=4.5): return yol(d, c=AK, k=k)
def spir(x, y, b=1, yon=1): return f'<g transform="translate({x},{y}) scale({b*yon},{b})">' + akim("M34 -6C30 -30-4 -34-14 -14C-22 4-4 20 10 10C20 2 14 -10 4 -8") + '</g>'
def p30():
    H = 330; s = ""
    for i, t in enumerate("KLM"):
        c = dik(0, 0, 1720, H, "#e6f2f9", c="none", k=0) + dik(0, 284, 1720, 46, "#9aa2a9", c="none", k=0) + cizgi(0, 284, 1720, 284, K, 2) + cizgi(20, 316, 1720, 316, "#fff", 5, kes="60 40")
        c += g(kamyon(0, 0, t), 520, 300, .8)
        if t == "L":
            c += akim("M1680 134C1380 134 1180 146 1062 132C1010 106 980 68 890 66H120") + akim("M1680 98C1380 98 1180 104 1072 96C1010 78 970 42 880 42H170") + akim("M1680 62C1380 62 1180 66 1080 60C1010 48 960 20 870 20H230") + akim("M1680 190C1500 190 1300 186 1190 178")
        if t == "K":
            c += akim("M1680 134C1380 134 1120 134 965 132C940 130 944 104 962 104") + akim("M1680 98C1380 98 1130 98 990 98C950 98 930 88 938 70C946 50 960 60 952 72") + akim("M1680 62C1380 62 1120 66 985 50C900 26 850 70 790 48C740 30 700 62 640 46") + akim("M1680 190C1500 190 1300 186 1190 178")
            c += spir(1010, 118, .95) + spir(880, 48, .8, -1) + spir(760, 52, .7) + spir(450, 130, .8) + spir(400, 200, .8, -1) + akim("M600 40C520 56 470 40 400 70")
        if t == "M":
            c += akim("M1680 134C1380 134 1180 134 1070 134C1050 132 1056 112 1074 116") + akim("M1680 98C1380 98 1190 98 1090 96C1060 92 1062 70 1084 76") + akim("M1680 62C1380 62 1190 66 1070 46C1010 20 960 60 900 34C850 14 820 62 750 40") + akim("M1680 190C1500 190 1300 186 1190 178")
            c += spir(1108, 134, 1) + spir(1090, 40, .95, -1) + spir(985, 40, .95) + spir(870, 46, .95, -1) + spir(745, 50, .9) + spir(610, 44, .85, -1) + spir(450, 90, .95) + spir(420, 170, 1, -1) + spir(330, 130, .9) + spir(340, 230, .8)
        s += g(c, 0, i * H) + (cizgi(0, i * H, 1720, i * H, "#ffffff", 12) if i else "")
    return s
R["P30"] = (1720, 990, p30())

# ---- P31 silindirler
def p31():
    s = masa(1650, 900, 790, "#4a5560", "#e9eff2") + dik(0, 0, 1650, 120, "#d5e0e6", c="none", k=0)
    for i, (renk, f) in enumerate((("#8fd0f2", .665), (None, 1), ("#e39a1c", .09))):
        x = 275 + i * 550; w, T, B_ = 210, 90, 800; a = w / 2; r = 27; dp = B_ - 26; ys = 160
        s += golge(x, B_ + 4, 170) + dik(x - 150, B_ - 14, 300, 26, "#dfe9ef", 8, k=4) + f'<rect x="{x-a}" y="{T}" width="{w}" height="{B_-14-T}" {CAM}/>'
        if renk: s += dik(x - a + 4, ys, w - 8, dp - ys + 6, renk, c="none", k=0, op=.62 if i == 0 else .72) + el(x, ys, a - 4, 13, _acik(renk, .25), "#fff", 2.5)
        yb = dp - r if f == 1 else ys + r + 4 + (dp - ys - 2 * r) * f
        s += kure(x, round(yb, 1), r, "#aab4bc", "#56616c") + (el(x, dp + 2, 30, 4, "#000", "none", 0, .2) if f == 1 else "")
        s += yol(f"M{x-a} {T}V{B_-22}Q{x-a} {B_-14} {x-a+8} {B_-14}H{x+a-8}Q{x+a} {B_-14} {x+a} {B_-22}V{T}", k=4.5) + el(x, T, a, 14, "#f4fafc", K, 4, .8) + cizgi(x - a + 20, T + 46, x - a + 20, B_ - 60, "#fff", 9, op=.6)
        s += "".join(cizgi(x + a - (44 if j % 5 == 0 else 26), 170 + j * 29, x + a - 4, 170 + j * 29, K, 2.5) for j in range(21))
    return s
R["P31"] = (1650, 900, p31())

# ---- P32 ev kesiti
def p32():
    s = gok(1720, 1080, 1010) + bulut(150, 150, .8) + bulut(1590, 110, .7) + agac(80, 1012, 330) + agac(1650, 1012, 280)
    s += cokgen([(120, 262), (860, 30), (1600, 262)], "#c0563f", k=5) + cokgen([(300, 236), (860, 66), (1420, 236)], "#f0dcc0") + dik(180, 250, 1360, 762, "#e9d8bd", k=6)
    odalar = [(206, 276, 640, 330, "#cfe6ee"), (872, 276, 642, 330, "#ece1f2"), (206, 640, 640, 346, "#f7ecd2"), (872, 640, 642, 346, "#e2eedd")]
    for x, y, w, h, c in odalar: s += dik(x, y, w, h, c, k=4)
    # banyo
    s += "".join(cizgi(206 + i * 58, 276, 206 + i * 58, 526, "#a9ccd9", 1.6) for i in range(1, 12)) + "".join(cizgi(206, 276 + i * 50, 846, 276 + i * 50, "#a9ccd9", 1.6) for i in range(1, 5))
    s += cokgen([(206, 524), (846, 524), (846, 604), (206, 604)], "#9fb9c6", k=2.5) + "".join(cizgi(526 + (i - 6) * 58, 524, 526 + (i - 6) * 78, 604, "#e8f3f8", 2.5) for i in range(1, 12) if 206 < 526 + (i - 6) * 78 < 846) + cizgi(206, 556, 846, 556, "#e8f3f8", 2.5)
    s += yol("M236 414H560Q556 520 516 534H280Q240 520 236 414z", "#ffffff", k=4) + dik(224, 400, 348, 20, "#f4f8fa", 10, k=4) + yol("M290 534v14h-16v-14M520 534v14h-16v-14", "#c5ced5") + yol("M250 400V312Q250 296 268 296H288V310", c="#8b98a4", k=8) + yol("M270 310h40l10 16h-60z", "#c5ced5") + dik(690, 300, 104, 100, "#eaf6fb", 8, k=4) + yol("M706 380l50-60M730 386l44-52", c="#fff", k=5) + yol("M676 430H808Q800 474 742 474T676 430z", "#fff", k=4) + dik(728, 472, 28, 56, "#fff")
    s += yol("M300 574C316 556 380 562 430 558C500 552 590 554 626 570C650 584 600 596 530 594C450 600 280 600 300 574z", "#6fc0ea", "#3d8fbd", 3, .85) + yol("M340 574q50-10 110-7M500 582q50 4 90-6M420 586h40", c="#fff", k=5) + el(270, 588, 14, 5, "#6fc0ea", "#3d8fbd", 2) + el(668, 584, 17, 6, "#6fc0ea", "#3d8fbd", 2)
    # yatak odası
    s += cokgen([(872, 540), (1514, 540), (1514, 604), (872, 604)], "#c99a6b", k=2.5)
    s += dik(900, 470, 16, 126, "#8a5a36") + dik(900, 516, 244, 50, "#a9743f", 4) + dik(916, 484, 228, 40, "#fff", 12) + dik(990, 480, 158, 56, "#7d9fd0", 10) + dik(922, 466, 62, 32, "#fff", 12) + dik(1130, 500, 14, 96, "#8a5a36") + dik(900, 552, 12, 44, "#8a5a36")
    s += dik(940, 310, 110, 90, "#bfe3f5", 4, k=4) + cizgi(995, 310, 995, 400) + cizgi(940, 355, 1050, 355)
    X, Y = 1230, 350; s += dik(X, Y, 230, 244, "#b98352", 4, k=4) + dik(X - 10, Y - 12, 250, 16, "#cf9a66", 3) 
    s += dik(X + 14, Y + 16, 202, 58, "#cf9a66", 3) + el(X + 115, Y + 45, 8, renk="#5b6670") + dik(X + 14, Y + 176, 202, 58, "#cf9a66", 3) + el(X + 115, Y + 205, 8, renk="#5b6670")
    s += dik(X + 14, Y + 86, 202, 78, "#3b2a1e", 2) + dik(X + 18, Y + 142, 22, 14, "#e9cfa6", 1, k=2) + dik(X + 190, Y + 142, 22, 14, "#e9cfa6", 1, k=2)
    # çarpık açılmış çekmece: yanlardaki çıplak tahta raylar
    s += cokgen([(X + 34, Y + 104), (X + 198, Y + 96), (X + 176, Y + 128), (X - 26, Y + 142)], "#f0dcb8") + cokgen([(X + 198, Y + 96), (X + 206, Y + 150), (X + 182, Y + 184), (X + 176, Y + 128)], "#d9b884") + cokgen([(X + 200, Y + 112), (X + 203, Y + 124), (X + 181, Y + 158), (X + 179, Y + 146)], "#fff3da", K, 2)
    s += cokgen([(X - 30, Y + 142), (X + 178, Y + 126), (X + 184, Y + 184), (X - 24, Y + 200)], "#cf9a66", k=4) + el(X + 77, Y + 163, 9, renk="#5b6670")
    # kapı
    s += cokgen([(206, 936), (846, 936), (846, 984), (206, 984)], "#c7a988", k=2.5) + dik(430, 676, 206, 268, "#8a5a36", 3, k=4) + dik(446, 692, 174, 252, "#c98a55", k=3) + "".join(dik(a, b, 60, 86, "#d99c67", 3) for a in (464, 542) for b in (710, 836)) + el(602, 826, 9, renk="#d9b13b")
    for yy in (712, 878): s += yol(f"M432 {yy+36}q8 30 2 46M448 {yy+36}q-2 22 4 34", c="#a8481c", k=5, op=.75) + dik(418, yy, 24, 42, "#b3541e", 3) + dik(442, yy, 26, 42, "#c0662c", 3) + dik(436, yy - 6, 12, 54, "#8c3a12", 4) + "".join(el(a, b, 3.2, renk="#5f260b", c="none", k=0) for a in (426, 459) for b in (yy + 10, yy + 31)) + "".join(el(a, yy + b, 4, renk="#e08a45", c="none", k=0) for a, b in ((452, 20), (424, 21), (442, 6)))
    s += dik(690, 760, 116, 184, "#6f97ab", 5, k=4) + cizgi(690, 850, 806, 850) + el(792, 830, 5, renk="#fff") + el(792, 870, 5, renk="#fff") + dik(250, 720, 120, 90, "#bfe3f5", 4, k=4) + cizgi(310, 720, 310, 810)
    # merdiven
    s += cokgen([(872, 940), (1514, 940), (1514, 984), (872, 984)], "#c7a988", k=2.5)
    n = 7; bx, by, gw, hh = 930, 976, 66, 47
    for i in range(n):
        a, b = bx + i * gw, by - (i + 1) * hh; s += dik(a, b, 1510 - a, hh, "#b87c49", k=3) + yol(f"M{a+14} {b+30}q80-8 150 0", c="#8f5b30", k=2, op=.6)
    for i in range(n):
        a, b = bx + i * gw, by - (i + 1) * hh; s += yol(f"M{a+gw+8} {b}H{a+2}Q{a-12} {b+1} {a-11} {b+8}Q{a-9} {b+14} {a+2} {b+14}H{a+gw+8}z", "#e8b57f") + yol(f"M{a-5} {b+6}H{a+36}", c="#fffdf3", k=6) + yol(f"M{a+44} {b+6}h8", c="#fffdf3", k=5)
    s += dik(180, 1000, 1360, 14, "#8b98a4") 
    s += isaret("yildiz", 450, 480, 455, 572, 30) + isaret("ucgen", 340, 850, 430, 897, 30) + isaret("daire", 1000, 760, 1069, 841, 27) + isaret("kare", 1150, 420, 1212, 512, 27)
    return s
R["P32"] = (1720, 1080, p32())

# ---- P39 kaydıraklar
def kaydirak(x, tur):
    y = 790; T = 300; s = golge(x + 330, y + 6, 340)
    s += "".join(cizgi(x + a, T - 90, x + a, y, K, 20) + cizgi(x + a, T - 90, x + a, y, "#d9a441", 13) for a in (20, 130)) + "".join(cizgi(x + 20, T + 60 + i * 72, x + 130, T + 60 + i * 72, K, 16) + cizgi(x + 20, T + 60 + i * 72, x + 130, T + 60 + i * 72, "#e8bd62", 9) for i in range(6))
    s += dik(x, T, 160, 20, "#c98a55", 4) + cizgi(x + 14, T - 62, x + 136, T - 62, K, 16) + cizgi(x + 14, T - 62, x + 136, T - 62, "#d9a441", 9)
    s += cizgi(x + 430, 560, x + 430, y, K, 20) + cizgi(x + 430, 560, x + 430, y, "#d9a441", 13)
    f = lambda k: f"M{x+150} {T-k}L{x+560} {y-92-k}Q{x+594} {y-62-k} {x+690} {y-62-k}"
    govde = lambda a, b: f"M{x+150} {T-a}L{x+560} {y-92-a}Q{x+594} {y-62-a} {x+690} {y-62-a}V{y-62-b}Q{x+580} {y-62-b} {x+546} {y-92-b+8}L{x+150} {T-b+6}z"
    d, u = grad("#f6fbfd", "#9fb3c0", "y", "#cfdde5")
    if tur == "metal":
        s += d + yol(govde(44, -14), u, k=4) + yol(govde(14, -14), "#b7c9d4", k=3) + yol(f(30), c="#ffffff", k=12) + "".join(yol(f"M{x+a} {T-44+(a-150)*1.034+8:.0f}l16 34", c="#fff", k=9, op=.95) for a in (200, 226, 330, 420, 446)) + yol(f"M{x+610} {y-98}h50", c="#fff", k=8)
        cx, cy = x + 285, 414; s += yol(f"M{cx} {cy-30}Q{cx+4} {cy-4} {cx+30} {cy}Q{cx+4} {cy+4} {cx} {cy+30}Q{cx-4} {cy+4} {cx-30} {cy}Q{cx-4} {cy-4} {cx} {cy-30}z", "#fff", "#8fb0c4", 2)
    else:
        i = _id_(); s += f'<clipPath id="{i}"><path d="{govde(44, -14)}"/></clipPath>' + yol(govde(44, -14), "#a9a59d", k=4) + yol(govde(14, -14), "#8f8b83", k=3)
        r = random.Random(4); t = ""
        for _ in range(330):
            u_ = r.random(); a = x + 150 + 540 * u_; b = (T + (a - x - 150) * 1.034 if a < x + 560 else y - 62) + r.uniform(-46, 14); t += el(round(a), round(b), r.choice([1.6, 2, 2.4, 3, 6]), renk=r.choice(["#e0c48b", "#d2b06c", "#77736b", "#e0c48b"]), c="none" if r.random() < .6 else "#6b675f", k=1.2)
        s += f'<g clip-path="url(#{i})">{t}</g>'
        for q in range(26):
            a = x + 160 + q * 20.5; b = T - 44 + (a - x - 150) * 1.034 if a < x + 560 else y - 62 - 44 + (0 if a > x + 610 else -8); s += yol(f"M{a-9:.0f} {b+4:.0f}q9-{r.randint(9,15)} 18 {8 if a<x+560 else 0}z", "#b5b1a8" if q % 3 else "#d9bd84", K, 2)
    return s
def p39():
    s = gok(1720, 900, 640) + gunes(860, 110, 48) + bulut(420, 100, .8) + bulut(1330, 90, .9) + agac(80, 645, 250) + agac(1650, 650, 270) + agac(850, 645, 190)
    s += yol("M40 800C300 730 1400 730 1690 800C1700 870 60 880 40 800z", "#e9cf9a", "#c9a968", 3) + kaydirak(110, "metal") + kaydirak(950, "beton")
    return s + isaret("yildiz", 470, 270, b=40) + isaret("daire", 1310, 270, b=36)
R["P39"] = (1720, 900, p39())

# ---- P41 masa üstü (üstten)
def p41():
    s = dik(0, 0, 1720, 900, "#d9b58a", c="none", k=0) + "".join(yol(f"M0 {60+i*92}C400 {40+i*92} 900 {84+i*92} 1720 {54+i*92}", c="#c49a69", k=2.5) for i in range(10))
    r = random.Random(8)
    gl = lambda x, y, w, h, don: g(dik(-w / 2 + 8, -h / 2 + 12, w, h, "#000", 6, "none", 0, .16), x, y, 1, don)
    # zımpara
    z = dik(-190, -145, 380, 290, "#a8652f", 3, k=4) + "".join(el(r.randint(-184, 184), r.randint(-139, 139), r.choice([2, 3, 4.5]), renk=r.choice(["#6e3a14", "#d79a5c", "#8a4d1e", "#f0c48e"]), c="none", k=0) for _ in range(900)) + yol("M190 145L110 145Q150 130 146 96Q176 104 190 72z", "#ecd9b8", k=3)
    s += gl(250, 220, 380, 290, -5) + g(z, 250, 220, 1, -5)
    # folyo
    d, u = grad("#f8fbfc", "#a9b6bf", "x", "#d6dee3"); fo = d + yol("M-200 -140L-90 -146L40 -138L200 -144L196 -20L202 142L60 138L-80 144L-198 138L-204 20z", u, k=3.5)
    for _ in range(26):
        a, b = r.randint(-170, 150), r.randint(-120, 110); fo += yol(f"M{a} {b}l{r.randint(12,46)} {r.randint(-28,28)}l{r.randint(-20,24)} {r.randint(8,24)}", c=r.choice(["#ffffff", "#8d9ba5", "#ffffff"]), k=r.choice([2, 3, 5]), op=.8)
    s += gl(800, 225, 400, 285, 3) + g(fo, 800, 225, 1, 3)
    # keçe
    ke = dik(-180, -140, 360, 280, "#3f8f7c", 10, k=4) + "".join(yol(f"M{a} {b}q{r.randint(-9,9)} {r.randint(-9,9)} {r.randint(-14,14)} {r.randint(-10,10)}", c=r.choice(["#2f7263", "#62ad9b", "#7cc2b1"]), k=1.8) for a, b in ((r.randint(-165, 160), r.randint(-125, 125)) for _ in range(420)))
    ke += "".join(yol(f"M{-178+i*15} -140l{r.randint(-5,5)} -9M{-178+i*15} 140l{r.randint(-5,5)} 9", c="#2f7263", k=2) for i in range(25))
    s += gl(1400, 225, 360, 280, -3) + g(ke, 1400, 225, 1, -3)
    # takoz (üstten/hafif eğik) + kanca
    s += f'<g transform="translate(-60,-125) scale(1.2)">' + golge(330, 770, 170) + dik(170, 560, 290, 150, "#d9a570", 5, k=4) + dik(170, 706, 290, 62, "#b98352", 5, k=4) + "".join(yol(f"M184 {586+i*30}q70-14 140 0t120-2", c="#b07c48", k=2.5) for i in range(4)) + yol("M180 730q90-10 180 0t90 0M180 750q60-6 130 0", c="#946234", k=2.5) + el(466, 736, 7, 13, "#8b98a4") + yol("M470 736H496a17 17 0 1 1-17 17", c=K, k=13) + yol("M470 736H496a17 17 0 1 1-17 17", c="#aab4bc", k=7) + "</g>"
    # dinamometre (boş kadran: rakamsız)
    s += g(dino(0, 0, 330, 0, 1, "#d9443a", 64, 30), 610, 690, 1.4, -4)
    # bant
    s += el(1452, 672, 122, 118, "#000", "none", 0, .15) + el(1440, 660, 120, renk="#f0dca0", k=4) + "".join(el(1440, 660, q, renk="none", c="#d3b86c", k=1.6) for q in (112, 104, 96, 88)) + el(1440, 660, 80, renk="#c08a57", k=3) + el(1440, 660, 68, renk="#d9b58a", k=3) + yol("M1440 780H1580l-6-8 8-8-8-9 7-10H1530", "#f3e3b0", K, 3)
    return s
R["P41"] = (1720, 900, p41())

# ---- P42 su altı araçları
def su_zemin(t):
    d, u = grad("#7cc6e6", "#1f6f9f"); r = random.Random(t); s = d + dik(0, 0, 840, 620, u, c="none", k=0) + "".join(cokgen([(a, 0), (a + 60, 0), (a - 60, 620), (a - 190, 620)], "#fff", "none", 0, .07) for a in (180, 420, 700))
    s += yol("M0 560C120 530 240 580 400 556S700 530 840 562V620H0z", "#c9b27c", "#9c8650", 3) + "".join(el(r.randint(20, 820), r.randint(580, 612), r.randint(6, 16), r.randint(4, 8), "#a08a58", "#7d6a3d", 2) for _ in range(9))
    for x in ((60, 90, 770) if t == 1 else (90, 740, 775)): s += yol(f"M{x} 572C{x-24} 530 {x+22} 500 {x-4} 450C{x+30} 500 {x-2} 530 {x+14} 572z", "#3f8f5c", "#22593a", 2.5)
    return s
def pervane(x, y):  # sola bakan arka uç
    return dik(x - 34, y - 9, 40, 18, "#6b7782", 3) + yol(f"M{x-34} {y-6}C{x-66} {y-20} {x-62} {y-78} {x-44} {y-84}C{x-24} {y-78} {x-22} {y-30} {x-26} {y-6}z", "#d9a441") + yol(f"M{x-34} {y+6}C{x-66} {y+20} {x-62} {y+78} {x-44} {y+84}C{x-24} {y+78} {x-22} {y+30} {x-26} {y+6}z", "#d9a441") + el(x - 34, y, 11, 15, "#56616c")
RB = "#f0b429"
def robK():
    s = su_zemin(1) + pervane(190, 290)
    s += dik(180, 180, 480, 220, RB, 3, k=5) + dik(180, 180, 480, 26, _acik(RB, .4), 0, k=2.5) + cizgi(420, 206, 420, 400) + dik(214, 236, 170, 120, "#e09a1a", 3) + "".join(cizgi(230, 256 + i * 20, 368, 256 + i * 20, _koyu(RB, .5), 5) for i in range(5))
    pp = [(200 + i * 40, b) for i in range(12) for b in (193, 386)] + [(194, 226 + i * 36) for i in range(5)] + [(646, 226 + i * 36) for i in range(5)]
    s += "".join(el(a + 1.5, b + 2, 7.5, renk=_koyu(RB, .5), c="none", k=0) + el(a, b, 7, renk="#fbe0a0", k=2) for a, b in pp)
    s += el(540, 290, 54, renk="#56616c", k=4) + el(540, 290, 40, renk="#a7dcf2") + yol("M512 280A30 30 0 0 1 534 260", c="#fff", k=6)
    def kol(p, uc):
        q = "M" + "L".join(f"{a} {b}" for a, b in p); t = yol(q, c=K, k=20) + yol(q, c="#8b98a4", k=13) + "".join(el(a, b, 13, renk="#56616c") for a, b in p[:-1]); a, b = p[-1]
        if uc == "kam": t += dik(a - 14, b - 24, 62, 48, "#3b4654", 5) + dik(a + 46, b - 16, 16, 32, "#a7dcf2", 3)
        if uc == "kiskac": t += yol(f"M{a} {b}q34-34 60-10l-20 8M{a} {b}q34 34 60 10l-20-8", c=K, k=11) + yol(f"M{a} {b}q34-34 60-10l-20 8M{a} {b}q34 34 60 10l-20-8", c="#aab4bc", k=5)
        return t
    s += kol([(664, 230), (720, 150), (756, 176)], "kam") + kol([(664, 350), (724, 420), (752, 384)], "kiskac") + kol([(330, 176), (300, 104), (360, 74)], "kam") + kol([(560, 404), (600, 474), (662, 480)], "kiskac")
    s += "".join(yol(d, c=K, k=11) + yol(d, c=c, k=6) for d, c in (("M470 180C470 90 560 90 556 150S640 170 636 100", "#c62828"), ("M420 180C400 120 460 60 500 96", "#2b7a4b"), ("M240 400C220 470 300 480 296 440S380 440 400 492", "#c62828"), ("M460 400C450 460 520 450 500 506", "#3f3f46")))
    return s
def robL():
    d, u = grad("#ffd978", "#d98f12", "y", RB); s = su_zemin(2) + pervane(190, 290)
    s += yol("M200 262L150 196H214L290 224z", "#e09a1a", k=4) + yol("M200 318L150 384H214L290 356z", "#e09a1a", k=4)
    s += d + yol("M184 268C230 214 300 200 380 200H560C640 200 716 236 716 290C716 344 640 380 560 380H380C300 380 230 366 184 312Q176 290 184 268z", u, k=5) + yol("M290 226C350 214 500 214 580 222", c="#fff", k=11, op=.75)
    s += yol("M610 208C680 222 716 252 716 290C716 328 680 358 610 372Q640 290 610 208z", "#a7dcf2", k=4) + yol("M652 238Q686 256 694 280", c="#fff", k=7) + cizgi(300, 206, 300, 374, _koyu(RB, .6), 2.5)
    return s
R["P42"] = paneller([robK(), robL()], 840, 620)
if __name__ == "__main__": bas(__file__, R)
