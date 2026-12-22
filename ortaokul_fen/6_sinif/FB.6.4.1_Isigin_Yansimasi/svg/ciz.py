import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
R = {}; _c = [0]
def kirp(s, d):
    _c[0] += 1; i = f"kp{_c[0]}"; return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def dr(x, y, w, h): return f"M{x} {y}h{w}v{h}h{-w}z"
def seritler(sv, x, w, y0, y1, amp, adim=12, dolu=1.0, faz=0.0, boy=90):
    """sv'yi yatay şeritlere kesip dalga gibi kaydırır (bozuk yansıma). dolu<1: şeritler arasında su görünür."""
    s = ""; y = y0; i = 0
    while y < y1:
        dx = amp * math.sin(2 * math.pi * (y - y0) / boy + faz) + amp * .5 * math.sin(i * 2.4); s += g(kirp(sv, dr(x - 80, round(y, 1), w + 160, round(adim * dolu + (.6 if dolu >= 1 else 0), 1))), round(dx, 1)); y += adim; i += 1
    return s
# ---- P02 iki folyo
def folyo_p(burusuk):
    W, H = 800, 780; L, T, w, h = 170, 60, 460, 460; q = random.Random(8)
    s = duvar(W, H, "#e9dfc8") + "".join(cizgi(x, 0, x, H, "#ddd0b4", 3) for x in range(40, 800, 90)) + dik(L + 8, T + 10, w, h, "#000", 2, "none", 0, .16)
    if not burusuk:
        d, u = grad("#f4f8fa", "#aebac3", "x", "#d6dfe5"); s += d + dik(L, T, w, h, u, 2, k=3)
        yz = yol("M0-98C-34-150-92-150-84-104C-88-66-34-66 0-86C34-66 88-66 84-104C92-150 34-150 0-98z", "#d62f36", K, 3) + dik(-13, -112, 26, 26, "#b3222a", 7, k=3) + yol("M-40 90V150H40V90z", "#e8b48c", K, 3) + yol("M-120 220C-116 160-70 146-36 138Q0 168 36 138C70 146 116 160 120 220z", "#4d8fd0", K, 3)
        yz += yol("M-78-10C-78-96 78-96 78-10C78 62 40 100 0 100C-40 100-78 62-78-10z", "#f3c9a5", K, 3) + yol("M-84 6C-96-110 96-110 84 6C70-24 36-40 8-66C-20-40-66-30-84 6z", "#4a2f20", K, 3)
        yz += "".join(el(x, 14, 9, 11, K, "none", 0) + el(x - 3, 10, 3, renk="#fff", c="none", k=0) + yol(f"M{x-15}-8Q{x}-18 {x+15}-8", c="#4a2f20", k=4) for x in (-30, 30)) + yol("M-4 34Q3 42 9 33", c="#a4694a", k=3.5) + yol("M-26 58Q0 82 26 58z", "#c9505c", K, 3) + el(-50, 42, 13, 8, "#ef8f86", "none", 0, .6) + el(50, 42, 13, 8, "#ef8f86", "none", 0, .6)
        s += kirp(g(yz, 400, 300, .96, 0, .82), dr(L, T, w, h)) + yol(f"M{L} {T+h}L{L+190} {T}H{L+260}L{L+70} {T+h}zM{L+300} {T+h}L{L+w} {T+130}V{T+190}L{L+350} {T+h}z", "#ffffff", "none", 0, .26) + dik(L, T, w, h, "none", 2, k=4)
    else:
        n = 11; a = w / n; P = [[(round(L + i * a + (q.uniform(-14, 14) if 0 < i < n else q.uniform(-4, 4)), 1), round(T + j * a + (q.uniform(-14, 14) if 0 < j < n else q.uniform(-4, 4)), 1)) for i in range(n + 1)] for j in range(n + 1)]
        G = ["#ffffff", "#eef2f5", "#dbe2e7", "#c3ccd3", "#a9b4bd", "#8c98a2", "#74818c", "#d0d8de", "#b7c2ca"]
        for j in range(n):
            for i in range(n):
                p = P[j][i], P[j][i + 1], P[j + 1][i + 1], P[j + 1][i]; U = ((p[0], p[1], p[2]), (p[0], p[2], p[3])) if q.random() < .5 else ((p[0], p[1], p[3]), (p[1], p[2], p[3]))
                for t in U: s += cokgen(t, q.choice(G), "#7d8993", 1.3)
        s += cokgen([P[0][i] for i in range(n + 1)] + [P[j][n] for j in range(1, n + 1)] + [P[n][i] for i in range(n - 1, -1, -1)] + [P[j][0] for j in range(n - 1, 0, -1)], "none", K, 4)
    s += "".join(g(dik(-34, -13, 68, 26, "#f6e6a8", 2, "#c9b46a", 2, .92), x, y, 1, a) for x, y, a in ((L + 6, T + 6, -45), (L + w - 6, T + 6, 45), (L + 6, T + h - 6, 45), (L + w - 6, T + h - 6, -45)))
    # arkadan baş
    b = yol("M-200 300C-196 180-120 160-46 140V80H46V140C120 160 196 180 200 300z", "#4d8fd0", K, 4) + yol("M-46 84V146Q0 176 46 146V84z", "#e8b48c", K, 4) + el(-104, 6, 16, 24, "#f3c9a5", K, 4) + el(104, 6, 16, 24, "#f3c9a5", K, 4)
    b += yol("M-104 10C-116-140 116-140 104 10C100 80 50 108 0 108C-50 108-100 80-104 10z", "#4a2f20", K, 4) + "".join(yol(f"M{x*1.0}-88Q{x*2.4} -30 {x*.5} 20", c="#6b4631", k=4) for x in (-40, -24, 24, 40))
    b += yol("M-22-50C-66 20-52 160-8 236C8 200 40 220 44 190C64 120 58 20 22-50z", "#573826", K, 4) + yol("M-10-20Q-30 90 0 190M12-20Q28 90 20 180", c="#7a523a", k=4)
    b += g(yol("M0 12C-34-30-84-34-78 4C-84 44-34 46 0 20C34 46 84 44 78 4C84-34 34-30 0 12z", "#d62f36", K, 4) + dik(-14, -4, 28, 32, "#b3222a", 8, k=4), 0, -66)
    return s + g(b, 400, 560, .92)
R["P02"] = paneller([folyo_p(False), folyo_p(True)], 800, 780)
# ---- P05 köprü ve su
def kopru():  # su çizgisi y=0, kemer merkezi (0,0) yarıçap 150
    t = random.Random(4); s = yol("M-300-20C-240-120-150-232 0-232S240-120 300-20V0H150A150 150 0 0 0-150 0H-300z", "#c3b49a", K, 4); 
    ic = ""
    for j in range(12):
        y = -20 * (j + 1)
        ic += cizgi(-300, y, 300, y, "#94866c", 2) + "".join(cizgi(x + (22 if j % 2 else 0), y, x + (22 if j % 2 else 0), y + 20, "#94866c", 2) for x in range(-300, 300, 44))
    s += kirp(ic, "M-300-20C-240-120-150-232 0-232S240-120 300-20V0H150A150 150 0 0 0-150 0H-300z")
    for i in range(15):
        a, b = math.pi * i / 15, math.pi * (i + 1) / 15; s += cokgen([(round(r_ * math.cos(v), 1), round(-r_ * math.sin(v), 1)) for r_, v in ((150, a), (150, b), (182, b), (182, a))], "#d9cdb4" if i % 2 else "#cdbfa3", K, 3)
    return s + yol("M-306-22C-244-132-152-246 0-246S244-132 306-22L292-14C236-112 148-226 0-226S-236-112-292-14z", "#a99a7e", K, 4)
def kiyi(): return yol("M-300 0V-60C-262-74-226-46-196 0zM300 0V-60C262-74 226-46 196 0z", "#8cbf6a", K, 3)
def su_p(tur):
    W, H = 560, 600; Y = 300; ust = g(kopru() + kiyi(), 280, Y); ters = f'<g transform="translate(0,{2*Y}) scale(1,-1)">{ust}</g>'
    d, u = grad("#bfe0f5", "#e8f5fc"); d2, u2 = grad("#dcecf5", "#a9cfe6"); s = d + dik(0, 0, W, Y, u, c="none", k=0) + bulut(90, 60, .5) + bulut(470, 82, .42)
    q = random.Random(9); su = "#7fb8d8"
    if tur == 2: s += d2 + dik(0, Y, W, H - Y, "#a5d2ea", c="none", k=0) + f'<g opacity=".8">{ters}</g>' + dik(0, Y, W, H - Y, "#5fa3cc", c="none", k=0, op=.16)
    if tur == 1:
        s += dik(0, Y, W, H - Y, "#92c5e0", c="none", k=0) + f'<g opacity=".78">{seritler(ters, 0, W, Y, H, 17, 15, .74, .4, 84)}</g>' + dik(0, Y, W, H - Y, "#5fa3cc", c="none", k=0, op=.14)
        for y in range(Y + 14, H, 30):
            for x in range(-40 + (y * 7) % 90, W, 150): s += yol(f"M{x} {y}q22-9 44 0t44 0", c="#ffffff", k=3, op=.75)
    if tur == 3:
        s += dik(0, Y, W, H - Y, "#6fa8c9", c="none", k=0)
        for j, y in enumerate(range(Y + 12, H + 20, 25)):
            b = 30 + j * 2; x = -30 - (j * 17) % 40; p = f"M{x} {y}"
            while x < W: p += f"q{b*.4:.0f} -{b*.7:.0f} {b:.0f} 0q{b*.4:.0f} {b*.2:.0f} {b*.8:.0f} 0"; x += b * 1.8
            s += yol(p, "none", "#2f6a90", 5) + yol(p, "none", "#a9d3e8", 2.5, .8, 'transform="translate(0,-5)"')
        for _ in range(58): x, y = q.randint(6, W - 20), q.randint(Y + 14, H - 10); s += yol(f"M{x} {y}q{q.randint(6,11)}-6 {q.randint(14,24)} 0", c="#ffffff", k=q.choice([3, 4, 5]), op=.9)
    s += ust + cizgi(0, Y, W, Y, K, 3)
    return s
R["P05"] = paneller([su_p(1), su_p(2), su_p(3)], 560, 600)
# ---- P10 mikroskop kesitleri
def lifli():
    W = 780; q = random.Random(21); s = dik(0, 0, W, 600, "#fafafa", c="none", k=0)
    f = lambda x: 236 + 74 * math.sin(x / 78 + .6) + 46 * math.sin(x / 31 + 2) + 20 * math.sin(x / 15)
    s += yol("M-10 620" + "".join(f"L{x} {f(x)+34:.0f}" for x in range(-10, 800, 10)) + "V620z", "#8f959a", "none", 0)
    L = []
    for _ in range(150):
        x = q.uniform(-60, 800); y0 = f(min(max(x, 0), 780)); y = y0 + 20 + (590 - y0) * q.random() ** 1.05; a = q.gauss(0, 34); b = q.uniform(130, 280); L.append((y, x, a, b))
    for y, x, a, b in sorted(L, reverse=True):   # derindekiler altta
        k = q.uniform(13, 23); t = q.choice(["#e2e5e7", "#d2d6d9", "#c2c7cb", "#eceeef"]); e = q.uniform(-34, 34); d = f"M{-b/2:.0f} 0Q{-b/4:.0f} {e:.0f} 0 0T{b/2:.0f} 0"
        s += g(yol(d, c="#4b5257", k=k + 4) + yol(d, c=t, k=k) + g(yol(d, c="#ffffff", k=k * .2, op=.75), 0, -k * .22), round(x), round(y), 1, round(a))
    for x in range(0, 800, 46):   # yüzeyden çıkan lifler
        a = q.uniform(-70, 70); b = q.uniform(60, 120); k = q.uniform(12, 18); d = f"M{-b/2:.0f} 0Q{-b/4:.0f} {q.uniform(-26,26):.0f} 0 0T{b/2:.0f} 0"
        s += g(yol(d, c="#4b5257", k=k + 4) + yol(d, c="#e6e8ea", k=k) + g(yol(d, c="#ffffff", k=k * .2, op=.75), 0, -k * .22), x, round(f(x) + 14), 1, round(a))
    return s
def duz():
    d, u = grad("#e3e6e8", "#c3c8cb"); return dik(0, 0, 780, 600, "#fafafa", c="none", k=0) + d + dik(-10, 236, 800, 380, u, c="none", k=0) + dik(-10, 236, 800, 9, "#f5f7f8", c="none", k=0) + cizgi(-10, 236, 800, 236, "#4b5257", 5)
R["P10"] = paneller([lifli(), duz()], 780, 600)
# ---- P16 dört eşya
def pencere(x, y, w, h, eg=0, op=1):  # yansıyan pencere (eğik paralelkenar)
    f = lambda u, v: (round(x + u * w + (1 - v) * eg, 1), round(y + v * h, 1)); k = max(5, w * .045)
    return f'<g opacity="{op}">' + cokgen([f(0, 0), f(1, 0), f(1, 1), f(0, 1)], "#dff2fd", "#ffffff", k * 1.5) + "".join(cizgi(*f(*a), *f(*b), "#ffffff", k) for a, b in (((.5, 0), (.5, 1)), ((0, .5), (1, .5)))) + cokgen([f(0, 0), f(1, 0), f(1, 1), f(0, 1)], "none", "#5d6b77", 2.5) + yol("M{} {}L{} {}M{} {}L{} {}".format(*f(.1, .4), *f(.36, .1), *f(.62, .9), *f(.9, .6)), c="#a9d6f2", k=k) + '</g>'
PW, PH = 430, 500
def zem(r1, r2): return dik(0, 0, PW, PH, r1, c="none", k=0) + yol(f"M{PW*.35} 0H{PW}V{PH*.55}z", r2, "none", 0, .5)
X, Y = 215, 235
h1 = zem("#d8e4d2", "#eef4ea") + el(X + 6, Y + 26, 188, 150, "#000", "none", 0, .15) + el(X, Y + 12, 186, 148, "#b98a4a", K, 4) + el(X, Y, 186, 148, "#d9ae68", K, 4)
for i in range(7):
    r1 = 174 - i * 25; n = max(8, int(r1 / 6.2)); h1 += el(X, Y, r1, r1 * .796, "none", "#a87838", 3)
    for j in range(n): a = 2 * math.pi * j / n + (i % 2) * math.pi / n; h1 += g(el(0, 0, 14.5, 7.5, "#e6c283" if j % 2 else "#cd9c55", "#94682c", 2), round(X + (r1 - 12) * math.cos(a), 1), round(Y + (r1 - 12) * .796 * math.sin(a), 1), 1, round(math.degrees(math.atan2(.796 * math.cos(a), -math.sin(a))) + 28))
h1 += el(X, Y, 13, 10, "#cd9c55", "#94682c", 3)
d, u = grad("#ffffff", "#8d9aa5", "x", "#cfd8de")
h2 = zem("#e6dccb", "#f5efe4") + yol("M66 398H390Q410 398 406 376L372 116Q370 100 352 100H94Q76 100 72 116L28 376Q24 398 44 398z", "#000", "none", 0, .16, 'transform="translate(6,12)"') + d + yol("M62 386H374Q398 386 394 364L360 110Q358 92 340 92H92Q74 92 70 110L38 364Q36 386 62 386z", "#8d9aa5", K, 4) + yol("M76 362H358Q372 362 370 348L340 122Q339 112 328 112H104Q93 112 91 122L62 348Q60 362 76 362z", u, "#5d6b77", 3)
h2 += kirp(pencere(128, 142, 150, 180, 26), "M76 362H358L340 112H91z") + yol("M60 372H376", c="#fff", k=5, op=.8)
h3 = zem("#d9d2dd", "#efeaf2") + el(X + 4, 360, 150, 26, "#000", "none", 0, .2) + yol("M26 216C30 330 120 372 215 372S400 330 404 216z", "#2f3439", K, 4) + yol("M60 268C84 322 130 344 170 352", c="#6d757c", k=7, op=.7) + el(X, 214, 190, 108, "#454c53", K, 4) + el(X, 216, 172, 94, "#2c4a60", "#1b2a36", 3)
h3 += kirp(pencere(142, 146, 128, 132, 18, .92), "M43 216A172 94 0 1 0 387 216A172 94 0 1 0 43 216z") + yol("M62 246A172 94 0 0 0 130 294", c="#9fc4da", k=4, op=.7) + "".join(el(x, y, 3, renk="#7a838a", c="none", k=0) for x, y in ((90, 330), (300, 346), (350, 300), (220, 358), (130, 300)))
h4 = zem("#cfdfe8", "#e8f1f6") + yol("M52 92C120 74 310 74 378 92C398 160 398 310 380 380C310 402 120 402 50 380C32 310 32 160 52 92z", "#000", "none", 0, .16, 'transform="translate(6,12)"')
MD = "M52 86C120 66 310 66 378 86C398 154 398 304 380 374C310 396 120 396 50 374C32 304 32 154 52 86z"; org = ""
for i in range(15):
    for j in range(19): x, y = 34 + i * 26, 66 + j * 18; org += yol(f"M{x} {y}C{x-3} {y+10} {x+4} {y+18} {x+13} {y+22}C{x+22} {y+18} {x+29} {y+10} {x+26} {y}C{x+22} {y+8} {x+16} {y+10} {x+13} {y+12}C{x+10} {y+10} {x+4} {y+8} {x} {y}z", "#c9635a" if (i // 3) % 2 else "#d98379", "#9c423b", 1.6)
h4 += yol(MD, "#b8534b", K, 4) + kirp(org, MD) + yol(MD, "none", K, 4) + "".join(yol(f"M{x} {y}q{a} {b} {a*2} {b*.4}", c="#d98379", k=4) for x, y, a, b in ((52, 86, -10, -14), (378, 86, 10, -14), (380, 374, 10, 14), (50, 374, -10, 14)))
R["P16"] = paneller([h + isaret(t, 48, 452, b=26) for h, t in ((h1, "yildiz"), (h2, "ucgen"), (h3, "daire"), (h4, "kare"))], PW, PH)
# ---- P23 toplar
def salon(tasli):
    W, H, Z = 860, 640, 480; r_ = 20; q = random.Random(5)
    s = dik(0, 0, W, Z + 30, "#eaf0ea", c="none", k=0) + dik(0, 0, W, 60, "#cfe0d2", c="none", k=0) + "".join(cizgi(x, 60, x, Z, "#dbe5dc", 4) for x in range(60, 860, 120))
    T = [(260 + i * 84, Z) for i in range(5)]; cik = [152, 96, 66, 42, 20] if tasli else [45] * 5; on = ""
    if tasli:
        s += dik(0, Z + 26, W, H, "#8f7f6c", c="none", k=0); on = ""
        yan = ""; RN = ["#a9aeb2", "#c2b8a6", "#9aa39b", "#b5a596", "#b9bfc4"]
        for x in list(range(-10, 230, 54)) + list(range(690, 900, 52)): yan += g(yol("M-34 0C-38-22-20-36 4-34C28-34 40-16 34 2C28 22-28 24-34 0z", q.choice(RN), K, 3.5), x, Z + 16 + q.randint(-8, 10), 1, q.randint(-20, 20))
        for x in range(10, 880, 62): yan += g(yol("M-34 0C-38-22-20-36 4-34C28-34 40-16 34 2C28 22-28 24-34 0z", q.choice(RN), K, 3.5), x, Z + 78 + q.randint(-10, 10), 1.1, q.randint(-20, 20))
        for x in range(-10, 880, 66): yan += g(yol("M-34 0C-38-22-20-36 4-34C28-34 40-16 34 2C28 22-28 24-34 0z", q.choice(RN), K, 3.5), x, Z + 134, 1.15, q.randint(-20, 20))
        s += yan
        for i, (x, y) in enumerate(T):   # taş yüzeyi, giriş ve çıkışın açıortayına dik
            n = math.radians((135 + cik[i]) / 2); RR = [36, 40, 37, 42, 36][i]; yy = y - [2, 14, -4, 10, 0][i]; T[i] = (x, yy); cx, cy = x - (RR + r_) * math.cos(n), yy + (RR + r_) * math.sin(n)
            p = []
            for k in range(28):
                a = 2 * math.pi * k / 28; fark = abs((a - n + math.pi) % (2 * math.pi) - math.pi); p.append((round(cx + (RR + (0 if fark < .5 else 5 * math.sin(3 * a + i) * min(1, (fark - .5) * 2))) * math.cos(a), 1), round(cy - (RR + (0 if fark < .5 else 5 * math.sin(3 * a + i) * min(1, (fark - .5) * 2))) * math.sin(a), 1)))
            s += cokgen(p, RN[i], K, 3.5) + el(round(cx - 8), round(cy - 12), 12, 7, "#fff", "none", 0, .3)
    else:
        yy = Z + r_; s += dik(0, yy, W, 34, "#d9a462", c="none", k=0) + cizgi(0, yy, W, yy, K, 4) + "".join(cizgi(x, yy, x, yy + 34, "#9c6b34", 3) for x in range(70, 860, 130)) + dik(0, yy + 34, W, 20, "#b07c40", c="none", k=0) + dik(0, yy + 54, W, 200, "#b5bbc0", c="none", k=0) + cizgi(0, yy + 34, W, yy + 34, "#9c6b34", 3) + cizgi(0, yy + 54, W, yy + 54, K, 3) + "".join(el(q.randint(0, W), q.randint(yy + 64, H), q.randint(3, 6), renk="#969da3", c="none", k=0) for _ in range(70))
    gir = 350
    for (x, y), a in zip(T, cik):
        s += cizgi(round(x - gir * math.cos(math.pi / 4)), round(y - gir * math.sin(math.pi / 4)), x, y, "#5b6b78", 5, "2 13"); b = 250 if not tasli else {152: 170, 96: 270, 66: 280, 42: 270, 20: 230}[a]; t = math.radians(a)
        s += cizgi(x, y, round(x + b * math.cos(t)), round(y - b * math.sin(t)), "#e0701c", 6, "2 14"); on += g(kure(0, 0, r_, "#f08a34", "#c9601a") + yol("M-19-4Q0 8 19-4M-5-19Q8 0-5 19", c="#8a3d0c", k=2), round(x + b * math.cos(t)), round(y - b * math.sin(t))) + el(x, y, r_, renk="#f08a34", c="#c9601a", k=2.5, op=.35)
    return s + on
R["P23"] = paneller([salon(True), salon(False)], 860, 640)
# ---- P30 vazo
VZ = "M-46-430H46C44-396 36-376 40-344C52-300 128-276 134-190C138-104 84-46 66 0H-66C-84-46-138-104-134-190C-128-276-52-300-40-344C-36-376-44-396-46-430z"
def lale(x, y, b, don=0, m="#2f63b5", ye="#3f8a6a"):
    return g(yol("M0 0C-6 34 4 60 0 96", c=ye, k=6) + yol("M0 62C-24 58-40 36-42 14C-20 22-4 40 0 62zM0 70C22 64 36 46 38 24C18 32 4 48 0 70z", ye, "#24573f", 2) + yol("M0 4C-26 2-30-26-22-52C-14-44-8-38-6-34C-4-46-2-54 0-60C2-54 4-46 6-34C8-38 14-44 22-52C30-26 26 2 0 4z", m, "#1b3f78", 2.5) + yol("M0-4C-8-14-8-28 0-42C8-28 8-14 0-4z", "#d9484a", "none", 0), x, y, b, don)
def vazo(sirli):
    W, H = 760, 720; X, A = 440, 600
    s = duvar(W, H, "#f1e7d6") + dik(-10, 60, 220, 400, "#fdfdfb", 3, k=4) + dik(0, 78, 190, 364, "#a9dcf5", 0, k=3) + bulut(80, 160, .45) + cizgi(92, 78, 92, 442, K, 15) + cizgi(92, 78, 92, 442, "#fdfdfb", 9) + cizgi(0, 250, 190, 250, K, 15) + cizgi(0, 250, 190, 250, "#fdfdfb", 9) + dik(-10, 456, 236, 22, "#fdfdfb", 3, k=4)
    s += dik(0, A, W, 34, "#b9824f", c="none", k=0) + cizgi(0, A, W, A, K, 3) + cizgi(0, A + 34, W, A + 34, K, 3) + dik(0, A + 36, W, 84, "#e2d5bf", c="none", k=0) + yol(f"M120 {A+36}V{A+90}H150L200 {A+36}zM620 {A+36}V{A+90}H650L700 {A+36}z", "#9c6b3e", K, 3) + golge(X, A + 3, 110)
    if sirli: d, u = grad("#ffffff", "#b9cbe0", "x", "#f4f9ff"); m, ye, m2 = "#1f55b8", "#2f9468", "#1f55b8"
    else: d, u = grad("#e9dfcf", "#d9ccb8", "x"); m, ye, m2 = "#8fa3c4", "#9db5a3", "#8fa3c4"
    ic = d + dik(-150, -440, 300, 450, u, c="none", k=0) + "".join(lale(x, y, b, a, m, ye) for x, y, b, a in ((0, -196, 1.15, 0), (-84, -186, .95, -12), (84, -186, .95, 12)))
    if not sirli: ic = ic.replace('"#d9484a"', '"#d9a7a0"').replace("#1b3f78", "#74879f").replace("#24573f", "#7f9886")
    ic += "".join(yol(f"M-150 {y}Q0 {y+22} 150 {y}", c=m2, k=k_) for y, k_ in ((-412, 7), (-352, 5), (-306, 9), (-290, 3), (-54, 9), (-38, 3), (-14, 7))) + "".join(el(x, -330 + abs(x) * -.02 + 4, 7, renk=m, c="none", k=0) for x in (-30, -10, 10, 30))
    s += g(kirp(ic, VZ) + yol(VZ, "none", K, 5) + el(0, -430, 46, 9, "#8a7a66" if not sirli else "#5d7390", K, 4), X, A)
    if sirli:
        fx = lambda u, v: (round(X - 62 + (u - .5) * (92 - 16 * abs(2 * v - 1)) - 20 * (1 - (2 * v - 1) ** 2) + 14, 1), round(A - 196 + (v - .5) * 150 + (u - .5) * -10, 1))
        cz = lambda P: "M" + "L".join(f"{a} {b}" for a, b in (fx(*p) for p in P)); kn = [(0, i / 12) for i in range(13)] + [(1, 1 - i / 12) for i in range(13)]
        yn = yol(cz(kn) + "z", "#cdeeff", "#6d86a3", 12) + yol(cz(kn) + "z", "#cdeeff", "#ffffff", 8) + yol(cz([(.5, i / 12) for i in range(13)]) + cz([(0, .5), (1, .5)]), c="#ffffff", k=8) + yol(cz([(.1, .4), (.36, .12)]) + cz([(.62, .9), (.9, .62)]), c="#8fcdf0", k=5)
        s += kirp(yn, f"M{X-130} {A-300}H{X+130}V{A-60}H{X-130}z") + yol(f"M{X-28} {A-404}C{X-24} {A-376} {X-28} {A-362} {X-24} {A-344}", c="#ffffff", k=11) + yol(f"M{X+112} {A-240}C{X+122} {A-190} {X+112} {A-140} {X+92} {A-100}", c="#ffffff", k=9, op=.9) + yol(f"M{X+22} {A-404}V{A-372}", c="#ffffff", k=5)
    return s
R["P30"] = paneller([vazo(False), vazo(True)], 760, 720)
# ---- P38 kuş ve cam cephe
def kus(b=1):  # sağa uçar
    s = yol("M-62 8L-112-6L-104 14L-116 30L-60 24z", "#6b4226", K, 3) + yol("M8-6C-10-60-54-92-96-96C-92-60-66-16-24 12z", "#7a4e2c", K, 3)
    s += yol("M-70 14C-50-16 0-26 40-20C56-40 88-36 92-10C94 10 74 22 60 24C30 46-40 46-70 14z", "#93623a", K, 3.5) + yol("M52 22C30 42-24 44-52 24C-20 26 20 20 52 22z", "#ecd3ae", "none", 0)
    s += yol("M90-14L116-6L90 4z", "#f0a030", K, 3) + el(72, -14, 5.5, renk="#1b1b1b", c="#fff", k=2)
    return g(s + yol("M22-8C20-66-6-108-50-128C-62-84-48-26-14 12C2 18 20 10 22-8z", "#6b4226", K, 3.5) + yol("M-40-108C-42-70-28-30-4 0M-20-90C-18-60-8-34 6-12", c="#4a2c17", k=3), 0, 0, b)
def bina(mat):
    W, H = 830, 700; s = duvar(W, H, "#dfe8ee") + dik(0, 620, W, 80, "#aab3ba", c="none", k=0) + cizgi(0, 620, W, 620, K, 3) + cizgi(0, 650, W, 650, "#8d98a1", 3)
    L, T, w, h = 300, 40, 560, 580; s += dik(L, T, w, h, "#55636f", 0, k=5) + dik(L - 14, T - 14, w + 40, 22, "#3f4b56", 0, k=4)
    d, u = grad("#5eb2ea", "#cfeafa"); sah = d + dik(L, T, w, h, u, c="none", k=0) + bulut(470, 150, 1.05) + bulut(720, 250, .85) + bulut(400, 330, .6) + dik(L, 560, w, 70, "#7fb861", c="none", k=0) + agac(640, 600, 330, "#4f9a45")
    ic = ""; cw, ch = 122, 118
    for i in range(4):
        for j in range(4):
            x, y = L + 20 + i * (cw + 14), T + 26 + j * (ch + 18); pn = dr(x, y, cw, ch)
            ic += (kirp(sah, pn) + yol(f"M{x+8} {y+ch-20}L{x+ch-34} {y+8}h18L{x+8} {y+ch-2}z", "#fff", "none", 0, .3)) if not mat else dik(x, y, cw, ch, "#f0f3f4", 0, "none", 0)
            ic += yol(pn, "none", K, 4)
    s += ic
    if not mat: s += g(kus(1.12), 150, 330) + "".join(cizgi(8, y, 8 + b, y, "#7d8f9c", 5) for y, b in ((296, 26), (326, 14), (356, 24)))
    else: s += g(f'<g transform="scale(-1,1)">{kus(1.12)}</g>', 142, 250, 1, 16) + yol("M286 400C262 420 236 410 222 372", c="#7d8f9c", k=5, ek='stroke-dasharray="14 11"')
    return s
R["P38"] = paneller([bina(False), bina(True)], 830, 700)
# ---- P40 gölet
def kaydirak():  # taban y=0
    s = "".join(cizgi(x, 0, x, -190, K, 13) + cizgi(x, 0, x, -190, "#5b86c4", 7) for x in (-120, -78)) + "".join(cizgi(-120, y, -78, y, "#5b86c4", 8) for y in range(-30, -170, -30))
    s += dik(-126, -170, 70, 12, "#f2c53d", 3) + yol("M-126-170V-218H-60V-170", c=K, k=11) + yol("M-126-170V-218H-60V-170", c="#f2c53d", k=6)
    return s + cizgi(20, 0, 20, -92, K, 12) + cizgi(20, 0, 20, -92, "#5b86c4", 6) + yol("M-62-176C-10-160 30-70 84-26C100-14 124-14 142-14V0H110C80 0 64-18 44-42C4-90-20-130-62-150z", "#e23b34", K, 4) + yol("M-56-166C-10-146 36-52 92-14", c="#ff8f86", k=5)
def cocuk(tas):
    """Sarı yağmurluklu, arkadan; taban (0,0)."""
    kol = lambda d: yol(d, c=K, k=40) + yol(d, c="#f6c927", k=32)
    s = golge(0, 0, 74, .22) + yol("M-46-6V-84H-6V-6zM46-6V-84H6V-6z", "#3d5a86", K, 4) + yol("M-52 0V-26H-4V0zM52 0V-26H4V0z", "#2f7d55", K, 4)
    s += kol("M-52-196C-72-160-78-130-80-104") + el(-81, -84, 15, 17, "#f3c9a5", K, 3.5)
    if tas: s += kol("M52-196C84-216 96-250 100-286") + el(102, -308, 16, 18, "#f3c9a5", K, 3.5) + yol("M80-326C78-348 98-358 114-352C132-346 132-324 118-318C102-314 84-314 80-326z", "#7d858c", K, 4) + yol("M92-340Q102-348 112-344", c="#c3cacf", k=4)
    else: s += kol("M52-196C72-160 78-130 80-104") + el(81, -84, 15, 17, "#f3c9a5", K, 3.5)
    s += yol("M-62-60C-66-130-64-190-42-216H42C64-190 66-130 62-60Q0-44-62-60z", "#f6c927", K, 4) + cizgi(0, -200, 0, -56, "#c99a10", 3) + yol("M-58-84Q0-70 58-84", c="#c99a10", k=3)
    return s + yol("M-56-262C-60-330 60-330 56-262C56-222 34-206 0-206S-56-222-56-262z", "#f6c927", K, 4) + yol("M0-312V-210M-40-226Q0-206 40-226", c="#c99a10", k=3)
def golet(ev):
    W, H = 560, 640; Y = 250; X = 210; s = gok(W, H, 180, "#a9d8f2", "#e8f5fc", "#8cbf6a") + agac(470, 200, 190, "#6fae5c") + agac(40, 196, 160, "#7ab868")
    ust = g(kaydirak(), X, Y - 8, .95); GO = f"M-10 {Y}H570V520C480 560 120 566-10 530z"
    s += dik(0, 180, W, 80, "#8cbf6a", c="none", k=0); yans = f'<g transform="translate(0,{2*Y-8}) scale(1,-1)">{g(kaydirak(), X, Y - 8, .95)}</g>'; ic = dik(-10, Y, 590, 330, "#8ecbe8", c="none", k=0); CX, CY = 236, 408
    if ev == 2: ic += f'<g opacity=".85">{yans}</g>' + dik(-10, Y, 590, 330, "#5fa3cc", c="none", k=0, op=.12)
    if ev == 3:
        ic += f'<g opacity=".8">{seritler(yans, 0, W, Y, 500, 6, 10, 1, .3, 62)}</g>' + dik(-10, Y, 590, 330, "#5fa3cc", c="none", k=0, op=.12)
        for a in (188, 236, 284): ic += el(CX, CY, a, a * .42, "none", "#ffffff", 3.5, .7) + el(CX, CY + 4, a, a * .42, "none", "#4f93ba", 2, .5)
    if ev == 1:
        q = random.Random(2)
        for _ in range(30): x, y = q.randint(70, 350), q.randint(Y + 12, 470); ic += el(x, y, q.randint(7, 17), q.randint(3, 6), "#e23b34", "none", 0, .75)
        for i, a in enumerate((34, 72, 116, 164, 216, 272)): ic += el(CX, CY + 7, a, a * .42, "none", "#3f82aa", 9 - i * .5, .85) + el(CX, CY, a, a * .42, "none", "#ffffff", 7 - i * .4, .95)
        ic += yol(f"M{CX-30} {CY+4}C{CX-26} {CY-40} {CX-50} {CY-60} {CX-58} {CY-74}C{CX-30} {CY-70} {CX-18} {CY-50} {CX-12} {CY-30}C{CX-10} {CY-70} {CX-6} {CY-100} {CX+4} {CY-122}C{CX+10} {CY-90} {CX+10} {CY-60} {CX+14} {CY-32}C{CX+22} {CY-54} {CX+36} {CY-70} {CX+60} {CY-78}C{CX+48} {CY-54} {CX+30} {CY-30} {CX+30} {CY+4}z", "#dff2fb", "#3f82aa", 4) + "".join(yol(f"M{CX+a} {CY+b-9}q9 12 0 17q-9-5 0-17z", "#dff2fb", "#3f82aa", 2.5) for a, b in ((-78, -92), (-34, -120), (28, -134), (80, -100), (-98, -50), (100, -56)))
    s += kirp(ic, GO) + yol(GO, "none", "#5a7f45", 6) + ust
    s += yol(f"M-10 530C120 566 480 560 570 520V660H-10z", "#7fb05e", "#5a7f45", 4) + "".join(yol(f"M{x} {y}l-5-16M{x} {y}l1-20M{x} {y}l7-15", c="#4f7a3a", k=3) for x, y in ((40, 590), (250, 610), (320, 584), (130, 586), (180, 624)))
    return s + g(cocuk(ev == 2), 436, 624, .92)
R["P40"] = paneller([golet(1), golet(2), golet(3)], 560, 640)
# ---- P51 malzemeler
W, H = 1800, 860
s = duvar(W, H, "#e6e2da") + dik(0, 250, W, H, "#5b3a26", c="none", k=0) + cizgi(0, 250, W, 250, K, 4) + "".join(cizgi(0, y, W, y, "#452a1a", 4) for y in (350, 480, 640)) + "".join(yol(f"M0 {y}C500 {y+12} 1100 {y-12} 1800 {y+4}", c="#6d4830", k=3) for y in (285, 315, 390, 430, 525, 575, 700, 760, 815))
d, u = grad("#eef3f6", "#7f8c98", "y", "#cfd8de"); d2, u2 = grad("#ffffff", "#b3bfc8", "x", "#dde5ea")
# rulo + iki kare folyo
s += el(250, 474, 200, 20, "#000", "none", 0, .3) + d + yol("M70 370H420V470H70A24 50 0 0 1 70 370z", u, K, 4) + el(420, 420, 24, 50, "#dfe6ea", K, 4) + el(420, 420, 13, 27, "#b98457", K, 3) + cizgi(80, 392, 410, 392, "#fff", 8, op=.8) + yol("M76 470H414L424 520H60z", "#cfd8de", K, 3.5) + cizgi(96, 486, 380, 486, "#fff", 4, op=.8)
for x in (56, 300): s += cokgen([(x + 26, 582), (x + 216, 582), (x + 222, 772), (x + 8, 772)], "#000", "none", 0, .3) + d2 + cokgen([(x + 20, 572), (x + 210, 572), (x + 216, 762), (x, 762)], u2, K, 4) + cokgen([(x + 60, 762), (x + 140, 572), (x + 172, 572), (x + 104, 762)], "#ffffff", "none", 0, .75)
# fener
f = yol("M-150-34H40V34H-150Q-166 34-166 0T-150-34z", "#23282d", "#0e1114", 4) + yol("M40-36L92-62H128V62H92L40 36z", "#31383f", "#0e1114", 4) + el(128, 0, 17, 62, "#c9d2d9", "#0e1114", 4) + el(130, 0, 10, 46, "#eef4f8", "#7b8791", 2) + "".join(cizgi(x, -30, x, 30, "#4a5560", 5) for x in range(-136, -40, 14)) + dik(-20, -44, 40, 14, "#d63a2f", 5) + cizgi(-140, -22, 30, -22, "#6b7782", 5)
s += el(716, 716, 160, 18, "#000", "none", 0, .3) + g(f, 726, 650)
# beyaz perde (arkada, ayakta)
s += cokgen([(790, 452), (1490, 452), (1520, 478), (800, 478)], "#000", "none", 0, .3) + dik(770, 70, 700, 384, "#ffffff", 3, k=4) + yol("M770 454L742 484H800L814 454zM1470 454L1498 484H1440L1426 454z", "#e3e7ea", K, 4) + cizgi(786, 86, 1454, 86, "#e3e9ed", 4)
# yarıklı siyah karton (ayaklı durur)
s += cokgen([(1000, 780), (1290, 780), (1316, 802), (1010, 802)], "#000", "none", 0, .3) + dik(980, 540, 300, 240, "#1f2429", 3, "#8d98a2", 4) + "".join(dik(x, 590, 13, 150, "#5b3a26", 2, "#8d98a2", 2.5) for x in (1064, 1124, 1184))
# sayısız, çizgisiz cetvel
s += g(dik(6, 10, 420, 60, "#000", 4, "none", 0, .3) + dik(0, 0, 420, 60, "#e8c56e", 5, k=4) + cizgi(8, 13, 412, 13, "#c79f45", 4) + el(394, 38, 9, renk="#5b3a26") + yol("M20 36Q120 28 220 36T370 34", c="#c79f45", k=2.5), 1352, 600, 1, 14)
R["P51"] = (W, H, s)
# ---- P57 köy sineması
W, H = 1700, 900; L, T, w, h = 210, 60, 1280, 520; C = W // 2
s = dik(0, 0, W, H, "#2b2430", c="none", k=0) + yol(f"M0 0L{L-60} 40V640L0 900zM{W} 0L{W-L+60} 40V640L{W} 900z", "#3a303f", "none", 0) + dik(L - 60, 0, w + 120, 640, "#463a4a", c="none", k=0) + "".join(dik(x, 0, 40, 640, "#7d2430", 0, "#5b1822", 3) for x in (L - 60, L - 40, W - L, W - L + 20)) + dik(L - 60, 620, w + 120, 60, "#5b3f2c", 0, k=3)
d, u = grad("#8fcdf2", "#e3f4fd")
film = d + dik(L, T, w, h, u, c="none", k=0) + yol(f"M{L} 290C{L+260} 250 {L+460} 306 {C} 280S{L+1100} 260 {L+w} 292V{T+h}H{L}z", "#7fb353", "none", 0)
def aycicek(x, y, b): return g(yol("M0 0C-4 60 6 110 0 190", c="#3f7a35", k=11) + yol("M0 90C-40 70-66 80-80 104C-50 120-20 116 0 90zM0 120C40 100 66 110 80 134C50 150 20 146 0 120z", "#4f9a45", "#2f6a2c", 3) + "".join(g(yol("M0-30C-13-50-11-74 0-86C11-74 13-50 0-30z", "#fccf2a", "#c98a10", 2.5), 0, 0, 1, a) for a in range(0, 360, 24)) + el(0, 0, 36, renk="#6b4226", c="#4a2c17", k=4) + "".join(el(round(r_ * math.cos(a)), round(r_ * math.sin(a)), 3, renk="#a8743f", c="none", k=0) for r_, a in [(24, i * .7) for i in range(9)] + [(12, i * 1.25) for i in range(5)]), x, y, b)
for y, b, n, o in ((318, .34, 17, 20), (366, .55, 11, 50), (446, .95, 7, 95)): film += "".join(aycicek(L + o + i * (w - 2 * o) / (n - 1), y + (i % 2) * 14 * b, b) for i in range(n))
s += kirp(film, dr(L, T, w // 2, h)); s += kirp(film + dik(C, T, w // 2, h, "#12151c", c="none", k=0, op=.84), dr(C, T, w // 2, h))
i1, i2 = "par1", "par2"
s += f'<radialGradient id="{i1}"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#fff"/><stop offset=".45" stop-color="#fffbe0" stop-opacity=".75"/><stop offset="1" stop-color="#fff6c9" stop-opacity="0"/></radialGradient>' + kirp(el(C + 300, T + 190, 185, renk=f"url(#{i1})", c="none", k=0) + yol(f"M{C+40} {T+h}L{C+190} {T}h34L{C+84} {T+h}zM{C+520} {T+h}L{C+640} {T+250}v44L{C+552} {T+h}z", "#ffffff", "none", 0, .07), dr(C, T, w // 2, h))
s += dik(L, T, w, h, "none", 0, "#120e14", 10) + cizgi(C, T, C, T + h, "#120e14", 6)
def koltuk(x, y, b, dolu=None):
    k_ = ""
    if dolu: sc, kz = dolu; k_ = yol("M-62 20C-60-22-30-34-16-38V-60H16V-38C30-34 60-22 62 20z", kz, "#0f0c12", 4) + yol("M-44-86C-48-146 48-146 44-86C42-54 22-44 0-44S-42-54-44-86z", sc, "#0f0c12", 4) + yol("M-26-122Q-6-134 14-126", c="#fff", k=5, op=.22)
    return g(k_ + yol("M-76 130V20C-76-6-60-14 0-14S76-6 76 20V130z", "#8f2a36", "#2a0d13", 5) + yol("M-56 124V28C-56 10-40 4 0 4", c="#c04c58", k=5, op=.7) + dik(-92, 58, 20, 74, "#3b2a22", 6, "#1a120e", 4), x, y, b)
sey = {(0, 2): ("#3a2a20", "#4a7a5b"), (0, 3): ("#8a5a34", "#4d6fa8"), (0, 5): ("#1f1a18", "#a8743f"), (0, 6): ("#5b3a26", "#6b5a86"), (0, 8): ("#7d7a78", "#4a6a7a")}
for r_, (y, b, n) in enumerate(((660, .82, 11), (800, 1.12, 9))): s += "".join(koltuk(round(W / 2 + (i - (n - 1) / 2) * 184 * b), y, b, sey.get((r_, i))) for i in range(n))
R["P57"] = (W, H, s)
# ---- P61 pipet modelleri
def pipet(x1, y1, x2, y2, c1, c2):
    return cizgi(x1, y1, x2, y2, K, 21) + cizgi(x1, y1, x2, y2, c1, 15) + cizgi(x1, y1, x2, y2, c2, 15, "7 26").replace('stroke-linecap="round"', 'stroke-linecap="butt"') + g(cizgi(x1, y1, x2, y2, "#ffffff", 3, op=.5), -3, -2)
def model(tumsek):
    W, H = 850, 560; Z = 440; s = masa(W, H, 330, "#c79a6b", "#e3edf2") + "".join(yol(f"M0 {y}C250 {y+8} 600 {y-8} {W} {y+3}", c="#b08355", k=2.5) for y in (375, 505, 540))
    KA = "#d9b380"; f = (lambda x: 0) if not tumsek else (lambda x: -21.25 * math.cos((x - 235) / 17)); tv = (lambda x: 0) if not tumsek else (lambda x: 1.25 * math.sin((x - 235) / 17))
    xs = range(110, 751, 4); ust = [(x, round(Z - 26 + f(x), 1)) for x in xs]; arka = [(x + 40, round(Z - 76 + f(x), 1)) for x in xs]
    s += cokgen([(110, Z + 40), (770, Z + 40), (820, Z + 14), (120, Z + 14)], "#000", "none", 0, .2)
    if tumsek:
        for i in range(len(ust) - 1): s += cokgen([ust[i], ust[i + 1], arka[i + 1], arka[i]], "#e6c899" if tv(xs[i]) > .15 else ("#b98d58" if tv(xs[i]) < -.15 else KA), "none", 0)
        s += yol("M" + "L".join(f"{a} {b}" for a, b in arka), c=K, k=3)
    else: s += cokgen([ust[0], ust[-1], arka[-1], arka[0]], "#e6c899", K, 4)
    s += cokgen(ust + [(750, Z + 26), (110, Z + 26)], KA, K, 4) + cokgen([ust[-1], arka[-1], (790, Z - 24), (750, Z + 26)], "#b98d58", K, 4) + "".join(cizgi(x, Z + 8, x + 26, Z + 8, "#b98d58", 3) for x in range(130, 730, 60))
    # ışın geometrisi: gelen yön 52° aşağı-sağa; çıkış yüzey eğiminden hesaplanır
    P = [220, 300, 380, 460, 540] if not tumsek else [235 + 17 * (2 * math.pi * i + math.asin(t / 1.25)) for i, t in enumerate((-1.15, -.488, -.2126, .035, .287))]; gd = (math.cos(math.radians(52)), math.sin(math.radians(52))); k1 = k2 = ""
    for i, x in enumerate(P):
        y = Z - 26 + f(x) - 25 * (0 if tumsek else 1); xx = x + (20 if not tumsek else 0); n = math.hypot(tv(x), 1); nx, ny = tv(x) / n, -1 / n; dt = gd[0] * nx + gd[1] * ny; o = (gd[0] - 2 * dt * nx, gd[1] - 2 * dt * ny); b1 = 300; b2 = 190
        k1 += pipet(round(xx - b1 * gd[0]), round(y - b1 * gd[1]), xx, y, "#e23b34", "#ff8f86"); k2 += pipet(xx, y, round(xx + b2 * o[0]), round(y + b2 * o[1]), "#2f6fd0", "#8fb8f2") + el(xx, y, 13, renk="#f7f3e6", k=3)
    return s + k1 + k2
R["P61"] = paneller([model(False), model(True)], 850, 560)
# ---- P63 buğulu ayna
W, H = 1600, 900; s = duvar(W, H, "#cfe3e6") + "".join(cizgi(x, 0, x, H, "#b7d0d4", 3) for x in range(50, 1600, 125)) + "".join(cizgi(0, y, W, y, "#b7d0d4", 3) for y in range(60, 900, 125))
L, T, w, h = 300, 40, 1000, 560; X = 800; S1, S2 = 238, 432
s += dik(L - 20, T - 12, w + 48, h + 38, "#000", 14, "none", 0, .13) + dik(L - 22, T - 22, w + 44, h + 44, "#a5784e", 14, k=5)
yan = dik(L, T, w, h, "#dfe9e4", c="none", k=0) + "".join(cizgi(x, T, x, T + h, "#c3d3cc", 3) for x in range(L + 60, L + w, 110)) + cizgi(L, 330, L + w, 330, "#c3d3cc", 3)
yan += cizgi(L + 660, 200, L + w, 200, "#9aa7b1", 12) + yol("M1010 190H1230V560H1010z", "#4caf57", K, 4) + "".join(cizgi(x, 190, x, 560, "#38913f", 5) for x in (1052, 1094, 1146, 1188)) + "".join(dik(1010, y, 220, 12, "#a5dba9", c="none", k=0) for y in (262, 402))
yuz = yol("M-124 20C-140-170 140-170 124 20C120 110 60 160 0 160S-120 110-124 20z", "#f3c9a5", K, 5) + el(-128, 26, 20, 32, "#f3c9a5", K, 5) + el(128, 26, 20, 32, "#f3c9a5", K, 5) + yol("M-130-6C-150-190 150-190 130-6C116-56 60-70 20-86C-20-66-100-62-130-6z", "#4a3323", K, 5)
yuz += "".join(el(x, 6, 27, 18, "#ffffff", K, 4) + el(x, 6, 13, renk="#5b3a22", c=K, k=3) + el(x - 4, 1, 4, renk="#fff", c="none", k=0) + yol(f"M{x-34}-30Q{x}-48 {x+34}-30", c="#4a3323", k=8) for x in (-54, 54)) + yol("M-6 14C-12 40-24 52-12 62Q2 70 14 60", c="#a4694a", k=5) + el(-76, 58, 20, 11, "#ef8f86", "none", 0, .5) + el(76, 58, 20, 11, "#ef8f86", "none", 0, .5)
yan += g(yuz, X - 60, 338, 1.06)
SER = f"M{L} {S1+8}C{L+200} {S1-12} {L+420} {S1+12} {L+640} {S1-4}S{L+900} {S1+10} {L+w} {S1}V{S2}C{L+820} {S2+14} {L+600} {S2-10} {L+380} {S2+6}S{L+120} {S2-10} {L} {S2+4}z"
q = random.Random(13); dg, ug = grad("#dde4e6", "#ccd5d8"); s += dg + dik(L, T, w, h, ug, c="none", k=0)
for _ in range(1500): s += el(q.randint(L + 5, L + w - 5), q.randint(T + 5, T + h - 5), q.choice([1.6, 2.2, 3, 3.8]), renk=q.choice(["#f7fafb", "#ffffff", "#bcc8cc"]), c="none", k=0, op=.85)
s += kirp(yan + yol(f"M{L+40} {S2+20}L{L+170} {S1-20}h50L{L+90} {S2+20}z", "#fff", "none", 0, .35), SER) + yol(SER, "none", "#aebcc1", 5) + "".join(yol(f"M{x} {S2+2}v{b}q0 9 5 9t5-9v-{b}", "#e9f2f5", "#aebcc1", 2) for x, b in ((372, 40), (560, 22), (1010, 34), (1190, 58)))
s += dik(L, T, w, h, "none", 4, k=5)
# lavabo ve arkadan baş
s += yol("M330 700H1270L1230 800C1200 860 1120 900 1080 910H520C480 900 400 860 370 800z", "#ffffff", K, 5) + el(800, 702, 470, 40, "#f4f8fa", K, 5) + el(800, 706, 400, 27, "#d5e0e5", "#aebcc4", 3) + yol("M1060 690V640C1060 610 1000 610 1000 640V656", c=K, k=30) + yol("M1060 690V640C1060 610 1000 610 1000 640V656", c="#c3ced6", k=22) + dik(1096, 652, 50, 20, "#c3ced6", 8, k=4) + dik(1040, 678, 40, 18, "#aeb9c1", 5, k=4)
b = yol("M-230 330C-226 200-140 170-54 150V90H54V150C140 170 226 200 230 330z", "#3f8fb0", K, 5) + yol("M-54 96V160Q0 186 54 160V96z", "#e8b48c", K, 5) + el(-122, 16, 19, 30, "#f3c9a5", K, 5) + el(122, 16, 19, 30, "#f3c9a5", K, 5) + yol("M-120 20C-136-160 136-160 120 20C116 90 64 120 0 118S-116 90-120 20z", "#4a3323", K, 5) + yol("M0-70C-40-60-70-20-74 30M0-70C40-60 70-20 74 30M0-70C-10-30-12 10-8 60M-50-96C-84-70-98-34-98 0M50-96C84-70 98-34 98 0", c="#6d4c36", k=5)
s += g(b, X - 60, 742, .98)
R["P63"] = (W, H, s)
bas(__file__, R)
