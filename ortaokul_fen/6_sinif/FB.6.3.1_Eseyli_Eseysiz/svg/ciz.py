import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
R = {}
def _bez(P, kapali=True):
    n = len(P); q = lambda i: P[i % n] if kapali else P[max(0, min(n - 1, i))]
    return [(q(i), tuple(q(i)[j] + (q(i+1)[j] - q(i-1)[j]) / 6 for j in (0, 1)), tuple(q(i+1)[j] - (q(i+2)[j] - q(i)[j]) / 6 for j in (0, 1)), q(i+1)) for i in range(n if kapali else n - 1)]
def eg(P, renk="none", c=K, k=3, op=1, kapali=True, ek=""):
    """Noktalardan geçen yumuşak eğri."""
    B = _bez(P, kapali); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return yol(d + ("z" if kapali else ""), renk, c, k, op, ek)
def ornek(P, adim=12, kapali=True):
    """Eğri boyunca (x, y, normal açısı) örnekleri."""
    L = []
    for a, b, c, d in _bez(P, kapali):
        m = max(1, round(math.dist(a, d) / adim))
        for i in range(m):
            t = i / m; u = 1 - t
            x, y = (u**3*a[j] + 3*u*u*t*b[j] + 3*u*t*t*c[j] + t**3*d[j] for j in (0, 1))
            dx, dy = (3*u*u*(b[j]-a[j]) + 6*u*t*(c[j]-b[j]) + 3*t*t*(d[j]-c[j]) for j in (0, 1)); L.append((x, y, math.atan2(dy, dx) - math.pi / 2))
    return L
def icinde(P, x, y):
    s = False; n = len(P)
    for i in range(n):
        (a, b), (c, d) = P[i], P[i - 1]
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a: s = not s
    return s
def benek(P, n, tohum=1, r=(2, 5), renk="#000", op=.2, pay=.9):
    """Kapalı şeklin içine rastgele tanecik."""
    q = random.Random(tohum); X = [a for a, b in P]; Y = [b for a, b in P]; cx, cy = sum(X) / len(X), sum(Y) / len(Y); s = ""
    I = [(cx + (a - cx) * pay, cy + (b - cy) * pay) for a, b in P]
    while n:
        x, y = q.uniform(min(X), max(X)), q.uniform(min(Y), max(Y))
        if icinde(I, x, y): s += el(round(x), round(y), round(q.uniform(*r), 1), renk=renk, c="none", k=0, op=op); n -= 1
    return s
def kirp(P, ic):
    i = _id2(); B = _bez(P); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return f'<clipPath id="{i}"><path d="{d}z"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
_m = [0]
def _id2(): _m[0] += 1; return f"k{_m[0]}"

# ---------------------------------------------------------------- P01 amip
def amip(P, cek, koful=(), tohum=1):
    s = eg([(a + 5, b + 8) for a, b in P], "#000", "none", 0, .1) + eg(P, "#a9cdb8", "#3f6b5a", 5)
    cx = sum(a for a, b in P) / len(P); cy = sum(b for a, b in P) / len(P)
    I = []
    for x, y, a in ornek(P, 26): I.append((x - 13 * math.cos(a), y - 13 * math.sin(a)))
    if not icinde(P, *I[0]): I = [(x + 13 * math.cos(a), y + 13 * math.sin(a)) for x, y, a in ornek(P, 26)]
    s += kirp(P, eg(I, "#c9e0bd", "none", 0, .95) + benek(I, 46, tohum, (1.5, 3.6), "#5e8a62", .55))
    for x, y, r in koful: s += el(x, y, r, renk="#eef8f6", c="#7fa99a", k=2.5) + el(x - r * .3, y - r * .3, r * .25, renk="#fff", c="none", k=0)
    for c in cek: s += c
    return s
def cekirdek(x, y, r=26):
    d, u = grad("#8a6aa8", "#4c3468", "r"); return d + el(x, y, r, r * .95, u, "#37254d", 3) + el(x + r * .15, y + r * .15, r * .3, renk="#2f1d42", c="none", k=0)
def alan(ic, W=440, H=440, r=206, zemin="#e4f1f7"):
    q = random.Random(len(ic)); su = "".join(yol(f"M{q.randint(20,400)} {q.randint(20,420)}q14-8 28 0", c="#b9d6e2", k=3) for _ in range(9))
    return dik(0, 0, W, H, "#cfe4ee", c="none", k=0) + mikroskop_alani(W / 2, H / 2, r, su + ic, zemin)
A_tek = [(118,196),(92,150),(130,122),(176,142),(206,92),(250,104),(262,148),(318,140),(338,182),(300,212),(332,262),(298,300),(250,284),(226,330),(178,336),(168,288),(118,300),(92,262),(130,236)]
A_uz = [(66,214),(82,166),(128,172),(156,138),(200,150),(232,142),(262,120),(304,146),(346,150),(374,190),(362,232),(378,262),(332,288),(290,274),(250,290),(206,280),(170,302),(128,284),(82,284),(74,250)]
A_bog = [(48,212),(58,158),(104,162),(128,124),(172,140),(194,180),(214,206),(228,206),(248,176),(268,134),(314,142),(344,160),(384,178),(386,230),(394,268),(346,296),(306,288),(272,296),(246,264),(228,238),(214,238),(194,262),(164,300),(122,294),(82,304),(62,262)]
A_k1 = [(56,170),(76,122),(114,134),(146,104),(184,134),(176,172),(200,208),(168,240),(128,228),(96,252),(64,224)]
A_k2 = [(236,236),(262,202),(298,212),(330,186),(364,214),(360,254),(384,284),(346,316),(308,300),(276,330),(242,302),(254,268)]
damb = lambda: grad("#8a6aa8", "#4c3468", "r")
_d, _u = damb()
R["P01"] = paneller([
    alan(amip(A_bog, [cekirdek(126, 214, 23), cekirdek(318, 218, 23)], [(94, 252, 11), (348, 256, 11)], 3)),
    alan(amip(A_tek, [cekirdek(216, 212, 30)], [(150, 262, 14), (270, 178, 10)], 5)),
    alan(amip(A_k1, [cekirdek(124, 178, 21)], [(154, 206, 9)], 7) + amip(A_k2, [cekirdek(312, 258, 21)], [(340, 286, 9)], 9)),
    alan(amip(A_uz, [_d + eg([(146,214),(162,190),(190,194),(220,206),(250,194),(278,190),(294,214),(278,240),(250,234),(220,224),(190,234),(162,240)], _u, "#37254d", 3)], [(112, 252, 13), (330, 194, 10)], 11)),
], 440, 440)

# ---------------------------------------------------------------- P06 patates parçaları
def toprak(W, H, y, t):
    q = random.Random(t); d, u = grad("#7a5438", "#52361f"); s = dik(0, 0, W, H, "#e9f0e6", c="none", k=0) + d
    P = [(-20, y + 8)] + [(x, y + q.randint(-9, 9)) for x in range(20, W + 40, 46)] + [(W + 30, H + 30), (-20, H + 30)]
    s += yol("M" + "L".join(f"{a} {b}" for a, b in P) + "z", u, "#3d2716", 3)
    for _ in range(70):
        a, b = q.randint(0, W), q.randint(y + 20, H); s += el(a, b, q.randint(4, 13), q.randint(3, 8), q.choice(["#8d6647", "#472d19", "#69472e"]), "none", 0, .8)
    return s
def goz(x, y, don=0, b=1):
    return g(yol("M-30 6Q0-20 30 6Q0 18-30 6z", "#6d4a2a", "#4d321a", 2.5) + yol("M-36-8Q0-32 36-8", c="#6d4a2a", k=3) + yol("M-9 4C-14-16-12-34-4-44C6-36 10-14 8 4z", "#e9e0a9", "#7d8a3f", 2.5) + yol("M-4-44C-14-46-16-56-12-62C-4-58 0-52-4-44C-2-54 6-60 12-58C12-50 4-44-4-44z", "#a8c46a", "#5f7a33", 2) + yol("M10 5C12-8 20-18 28-18C28-8 20 2 16 6z", "#e9e0a9", "#7d8a3f", 2), x, y, b, don)
def pat(kabuk, yuz, t, gozler=""):
    m = sum(a for a, b in yuz) / len(yuz); yuz = [(round(m + (a - m) * 1.045, 1), b) for a, b in yuz]
    d1, u1 = grad("#c79a62", "#96683a"); d2, u2 = grad("#fbeeb4", "#ecd37f")
    q = random.Random(t); s = d1 + d2 + el(sum(a for a, b in yuz) / len(yuz), max(b for a, b in yuz) + 2, 150, 16, "#000", "none", 0, .28) + eg(kabuk, u1, K, 4)
    s += kirp(kabuk, "".join(yol(f"M{q.randint(60,350)} {q.randint(110,260)}q{q.randint(8,16)}-4 {q.randint(18,30)} 1", c="#7c552e", k=2, op=.6) for _ in range(16)) + benek(kabuk, 30, t, (1.5, 3), "#6d4a2a", .5))
    s += eg(yuz, u2, K, 4) + kirp(yuz, eg([(sum(a for a, b in yuz) / len(yuz) + (a - sum(a for a, b in yuz) / len(yuz)) * .84, sum(b for a, b in yuz) / len(yuz) + (b - sum(b for a, b in yuz) / len(yuz)) * .8) for a, b in yuz], "none", "#dcbf66", 3, .8) + benek(yuz, 16, t, (3, 7), "#fff", .45))
    return s + gozler
def pan(i, ic): return toprak(430, 450, 285, i) + ic
P6 = [
    pan(1, pat([(62,300),(58,230),(92,165),(160,128),(240,122),(320,150),(366,212),(372,296),(220,322)], [(62,298),(110,268),(220,258),(330,266),(372,296),(330,346),(215,364),(104,348)], 1, goz(148, 190, -14, 1.1) + goz(290, 196, 12, 1.1))),
    pan(2, (lambda d, u, d2, u2: d + d2 + el(218, 350, 150, 16, "#000", "none", 0, .28) + eg([(70,290),(74,222),(120,160),(205,136),(296,148),(356,206),(364,290),(330,344),(214,360),(108,346)], u, K, 4)
        + yol("M74 236C140 214 176 170 206 138M206 142C240 188 300 206 358 226M150 206C190 250 252 256 300 200M150 206C140 260 132 306 122 348M300 200C306 256 310 300 318 346", c="#d3b154", k=3) + yol("M108 206C128 180 150 164 178 156", c="#fff", k=9, op=.8) + benek([(90,240),(200,170),(340,240),(320,330),(110,330)], 18, 2, (2, 5), "#fff", .5))(*grad("#fdf3c2", "#e8cd77"), "", "")),
    pan(3, pat([(58,290),(74,206),(140,146),(222,124),(302,144),(358,206),(370,280),(240,316)], [(58,290),(140,276),(230,290),(320,272),(370,280),(346,330),(236,362),(110,342)], 3, goz(224, 200, 4, 1.2))),
    pan(4, pat([(60,302),(62,238),(110,160),(184,132),(268,126),(334,164),(368,226),(370,300),(214,326)], [(60,300),(116,280),(214,262),(316,276),(370,300),(318,350),(208,362),(112,350)], 4, yol("M116 196C142 164 182 150 214 148", c="#fff", k=9, op=.3)))]
R["P06"] = paneller(P6, 430, 450)

# ---------------------------------------------------------------- P22 terliksi hayvan / maya
def terliksi():
    yari = [(80,262),(92,204),(146,168),(220,158),(292,168),(332,200),(356,234)]
    P = yari + [(712 - x, y) for x, y in yari[::-1][1:]] + [(712 - x, 524 - y) for x, y in yari[1:-1]] + [(356, 290)] + [(x, 524 - y) for x, y in yari[1:-1][::-1]]
    s = ""
    for x, y, a in ornek(P, 9): s += cizgi(round(x, 1), round(y, 1), round(x + 17 * math.cos(a + .25), 1), round(y + 17 * math.sin(a + .25), 1), "#7d8f5a", 2.5)
    d, u = grad("#eaf0c4", "#c2d08c"); s += d + eg(P, u, "#5d7038", 5)
    s += kirp(P, benek(P, 110, 4, (1.5, 3.5), "#7f9450", .5))
    def yarim():
        t = eg([(158,232),(186,206),(236,204),(272,226),(268,262),(226,280),(180,270)], "#8fa7c9", "#3f5a80", 3) + el(286, 274, 11, renk="#46608a", c="#2c4266", k=2)
        t += "".join(cizgi(116 + 9 * math.cos(i * math.pi / 4), 258 + 9 * math.sin(i * math.pi / 4), 116 + 25 * math.cos(i * math.pi / 4), 258 + 25 * math.sin(i * math.pi / 4), "#7fa3b5", 4) for i in range(8)) + el(116, 258, 12, renk="#eef9fd", c="#6d93a7", k=2.5)
        t += el(212, 316, 13, renk="#d9a45c", c="#8a6230", k=2) + el(160, 306, 10, renk="#d9a45c", c="#8a6230", k=2) + el(262, 326, 9, renk="#d9a45c", c="#8a6230", k=2)
        return t + yol("M220 344C236 326 262 304 280 306", c="#5d7038", k=4)
    return s + yarim() + g(yarim(), 276, 0)
def maya():
    P = [(214,330),(224,262),(272,216),(344,200),(414,214),(462,262),(476,330),(456,394),(404,436),(340,448),(274,432),(230,390)]
    T = [(410,222),(394,186),(404,146),(438,122),(478,126),(502,158),(500,198),(472,224),(444,236),(426,238)]
    d, u = grad("#fff2cf", "#e6c78a", "r"); s = d + eg(T, u, "#8a6535", 5) + eg(P, u, "#8a6535", 6) + yol("M416 219Q430 236 452 243", c="#f3dcae", k=9) + yol("M414 229Q428 244 446 250", c="#8a6535", k=3, op=.55)
    s += eg([(x + (345 - x) * .07, y + (325 - y) * .07) for x, y in P], "none", "#fff", 4, .7)
    s += el(308, 344, 58, 52, "#dff0f3", "#7fa9b3", 3) + el(290, 326, 14, 10, "#fff", "none", 0, .9)
    dd, uu = grad("#9a7ab5", "#5a3d78", "r"); s += dd + el(402, 298, 30, 28, uu, "#3e2858", 3) + el(408, 303, 9, renk="#37224f", c="none", k=0)
    return s + benek(P, 34, 6, (2, 5), "#a97f3e", .5, .85) + benek(T, 9, 3, (2, 4), "#a97f3e", .5, .8) + el(258, 270, 18, 9, "#d98c5a", "#8a5530", 2) + el(394, 392, 18, 9, "#d98c5a", "#8a5530", 2)
def alan2(ic, bg, ze): return dik(0, 0, 780, 600, bg, c="none", k=0) + mikroskop_alani(390, 300, 288, ic, ze)
R["P22"] = paneller([alan2(g(terliksi(), 390 - 356 * .84, 300 - 262 * .84, .84), "#d9e8ee", "#eef7f8"), alan2(g(maya(), 390 - 352 * 1.12, 300 - 292 * 1.12, 1.12) + g(yol("M0 0", c="none"), 0, 0), "#efe6d8", "#fffaf0")], 780, 600)

# ---------------------------------------------------------------- P51 dört canlının üremesi
def hidra(x, y, h, b=1, tohum=1, renk="#7fb65a", koyu="#3f6f2f", kol=None, w=34, don=0):
    """(x,y) taban diski; yukarı doğru gövde."""
    s = ""; kol = kol or [(-96,-70,-120,-20),(-70,-110,-96,-150),(-28,-120,-40,-176),(20,-118,34,-178),(66,-106,96,-146),(98,-66,122,-14)]
    for a, c, e, f in kol:
        t = f"M{a*.12:.0f} {-h}C{a*.5:.0f} {-h+c*.55:.0f} {a:.0f} {-h+c:.0f} {e:.0f} {-h+f:.0f}"; s += yol(t, c=koyu, k=13) + yol(t, c=renk, k=8)
    d, u = grad("#a8d480", renk, "x"); G = [(-w*.95,0),(-w*.5,-14),(-w*.42,-h*.3),(-w*.62,-h*.62),(-w*.6,-h*.9),(-w*.42,-h-10),(0,-h-20),(w*.42,-h-10),(w*.6,-h*.9),(w*.62,-h*.62),(w*.42,-h*.3),(w*.5,-14),(w*.95,0),(0,5)]
    s += d + eg(G, u, koyu, 3.5) + yol(f"M{-w*.22} {-h*.88}C{-w*.3} {-h*.6} {-w*.05} {-h*.4} {-w*.1} -26", c="#d6efba", k=5, op=.8) + el(0, -h - 16, w * .22, 4, koyu, "none", 0)
    return g(s, x, y, b, don)
def tavuk(renk="#a8683c", koyu="#7a4526", horoz=False):
    s = ""
    if horoz:
        for i, (a, b_, c, e, r) in enumerate([(-150,-190,-176,-90,"#24564a"),(-130,-216,-168,-140,"#2f6f5d"),(-112,-232,-152,-176,"#1d463c"),(-92,-236,-130,-206,"#3a8069")]):
            s += yol(f"M-56-92C{a*.7:.0f} {b_*.9:.0f} {a} {b_} {c} {e}C{a*.86:.0f} {b_*.72:.0f} {a*.6:.0f} {b_*.62:.0f} -50-78z", r, "#16332b", 2.5)
    for lx in (-6, 26): s += yol(f"M{lx}-52L{lx+4} -6M{lx+4} -8L{lx+24} 0M{lx+4} -8L{lx+8} 2M{lx+4} -8L{lx-10} 0", c="#8a5a16", k=9) + yol(f"M{lx}-52L{lx+4} -6M{lx+4} -8L{lx+24} 0M{lx+4} -8L{lx+8} 2M{lx+4} -8L{lx-10} 0", c="#eeb03c", k=5)
    ku = [(-72,-92),(-86,-120),(-66,-122)] if horoz else [(-74,-92),(-104,-142),(-66,-134)]
    dy = -26 if horoz else 0
    G = [(50,-190+dy),(74,-184+dy),(82,-160+dy),(86,-124),(82,-88),(54,-54),(5,-42),(-42,-56)] + ku + [(-30,-110),(4,-112),(28,-136+dy*.5),(34,-168+dy)]
    d, u = grad(renk, koyu); s += d + eg(G, u, K, 3.5)
    if horoz: s += eg([(48,-206),(76,-200),(84,-160),(82,-118),(56,-100),(26,-104),(12,-112),(28,-146),(34,-186)], "#e3a13b", "#9a6416", 2.5) + yol("M44-180L36-124M56-184L54-118M68-180L70-124", c="#9a6416", k=2.5)
    s += eg([(-52,-98),(-10,-104),(34,-92),(22,-66),(-14,-58),(-44,-72)], koyu if not horoz else "#7b2f22", K, 2.5) + yol("M-34-84Q-24-74-12-84Q-2-74 10-84M-22-72Q-12-64 0-72", c="#fff", k=2.5, op=.55)
    if not horoz: s += "".join(yol(f"M{a} {b_}q6 7 12 0", c=koyu, k=2.5) for a, b_ in ((56,-140),(62,-124),(48,-120),(58,-106),(44,-102),(62,-90)))
    if horoz: s += yol("M38-212C26-226 34-244 44-230C44-250 58-252 58-232C62-248 76-246 74-228C84-236 90-222 78-206Q56-218 38-212z", "#d23b2e", "#8e1f16", 2.5) + yol("M78-178C90-172 88-150 78-150C68-152 70-170 74-178z", "#d23b2e", "#8e1f16", 2.5)
    else: s += yol("M44-190C38-200 46-208 52-198C54-210 64-208 64-197C72-204 78-196 72-186z", "#d23b2e", "#8e1f16", 2.5) + yol("M76-160C84-156 82-142 75-144C69-146 71-156 73-160z", "#d23b2e", "#8e1f16", 2)
    return s + yol(f"M80 {-180+dy}L102 {-168+dy}L80 {-162+dy}z", "#f0b440", "#8a5a16", 2.5) + el(64, -174 + dy, 5.5, renk="#fff", k=2) + el(65.5, -174 + dy, 2.8, renk="#111", c="none", k=0)
def civciv(renk, koyu):
    return yol("M-6-14L-8 0M-8-2l8 2M8-14L8 0M8-2l8 2", c="#c97b1c", k=4) + eg([(-30,-34),(-18,-44),(2,-44),(8,-60),(26,-66),(38,-52),(34,-36),(26,-20),(4,-10),(-18,-16)], renk, K, 3) + eg([(-16,-34),(4,-36),(12,-26),(-4,-20)], koyu, "none", 0, .7) + yol("M37-52L50-47L37-43z", "#f08c2a", "#8a5a16", 2) + el(28, -53, 3, renk="#111", c="none", k=0)
def aloe(x, y, b=1, tohum=1, n=9):
    s = ""; q = random.Random(tohum); L = [(-78,.62),(76,.62),(-58,.8),(56,.82),(-38,.95),(37,.93),(-18,1.02),(19,1.06),(0,.98)][-n:]
    for i, (a, l) in enumerate(L):
        l *= 190; e = a * .35; t = yol(f"M-15 0C-20 {-l*.4} -8 {-l*.8} {e*.4} {-l}C10 {-l*.75} 20 {-l*.4} 15 0z", ["#6fa96a", "#82bb78"][i % 2], "#2f5c3a", 3) + yol(f"M-3-8C-6 {-l*.4} -1 {-l*.7} {e*.36} {-l*.9}", c="#c3e3ae", k=4, op=.75)
        t += "".join(cizgi(-16 + j * 1.9, -l * (.18 + j * .13), -21 + j * 2, -l * (.21 + j * .13), "#2f5c3a", 2) + cizgi(16 - j * 1.7, -l * (.18 + j * .13), 21 - j * 1.9, -l * (.21 + j * .13), "#2f5c3a", 2) for j in range(5)); s += g(t, 0, 0, 1, a)
    return g(s, x, y, b)
def oglena():
    # boyuna bölünme: ön uçtan (üst) ikiye ayrılmış, arka uçta birleşik, iki eş yarım
    sag = [(220,310),(228,240),(252,150),(284,96),(314,92),(338,130),(342,196),(326,262),(292,330),(248,384)]
    P = sag + [(220,404)] + [(440 - x, y) for x, y in sag[1:][::-1]]
    d, u = grad("#a9d77e", "#5f9f47"); s = "".join(yol(f"M{a} 96C{a+f*20} 60 {a-f*24} 44 {a+f*8} 14", c="#4d7f38", k=4) for a, f in ((306, 1), (134, -1)))
    s += d + eg(P, u, "#35622a", 5) + yol("M196 352Q218 366 244 350", c="#d3efb4", k=4, op=.5)
    for f in (0, 1):
        T = lambda x: 440 - x if f else x
        for x, y, r in ((288,146,40),(314,206,-20),(268,222,60),(300,254,20),(258,284,-40),(276,316,30),(246,344,20)): s += g(el(0, 0, 17, 9, "#2f7a35", "#1f5426", 2), T(x), y, 1, -r if f else r)
        dd, uu = grad("#c9b2dc", "#7f5fa3", "r"); s += dd + el(T(284), 184, 17, renk=uu, c="#4a3268", k=2.5) + el(T(302), 116, 7, renk="#e2452f", c="#8e1f16", k=2)
    return s
W, H = 440, 460
hv = duvar(W, H, "#d6ecf3") + yol("M330 470C300 380 352 300 318 200C300 130 330 70 318-10", c="#3d7a4c", k=16) + yol("M330 470C300 380 352 300 318 200C300 130 330 70 318-10", c="#5fa267", k=9)
hv = duvar(W, H, "#d6ecf3") + kabarcik(20, 40, 420, 380, 12, 3, (4, 9), "#8fbccc") + dik(0, 400, W, 60, "#b7a07a", c="none", k=0) + benek([(0,404),(440,404),(440,460),(0,460)], 60, 2, (3, 9), "#8c754f", .7, 1)
hv += g(hidra(0, 0, 100, 1, 2, w=30, kol=[(-54,-40,-70,-8),(-34,-62,-46,-88),(0,-66,-4,-98),(34,-60,46,-84),(56,-34,70,-6)]), 212, 306, .84, 52) + hidra(190, 404, 250, .9, 1, w=54)
cf = gok(W, H, 250, "#bfe0f0", "#eef7f4", "#a8cb7c") + "".join(dik(a, 176, 26, 92, "#d9b98b", 4, k=2.5) for a in range(6, 440, 52)) + dik(0, 204, W, 14, "#c9a675", 3, k=2.5)
cf += g(tavuk(), 100, 372, .88) + ayna(g(tavuk("#c2552f", "#7f2f1c", True), 284, 372, .88), 284) + golge(100, 436, 34) + golge(214, 440, 34) + golge(330, 436, 34) + g(civciv("#f7d44c", "#dba92c"), 96, 436, 1) + g(civciv("#8a5a36", "#5e3a20"), 210, 440, 1) + ayna(g(civciv("#4a4f57", "#2a2e34"), 330, 436, 1), 330)
al = masa(W, H, 392, "#c99a6b", "#f4ecdf") + dik(280, 40, 130, 170, "#dff0f8", 4, c="#b59b74", k=8) + cizgi(345, 40, 345, 210, "#b59b74", 6)
al += aloe(220, 288, 1.05, 1, 7) + aloe(112, 290, .46, 3, 5) + aloe(330, 290, .46, 5, 5) + saksi(220, 430, 320, 150, "#7f9fb5", False)
R["P51"] = paneller([hv, cf, al, duvar(W, H, "#eaf3f4") + benek([(0,0),(440,0),(440,460),(0,460)], 24, 5, (3, 7), "#9cc3c9", .5, 1) + g(oglena(), 0, 14)], W, H)
bas(__file__, R)
