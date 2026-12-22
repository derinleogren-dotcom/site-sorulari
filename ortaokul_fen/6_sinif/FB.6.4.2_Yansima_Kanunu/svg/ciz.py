import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
R = {}
def isin(p, c="#e53935", k=5, parlak=.28):
    d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in p)
    return yol(d, c=c, k=k * 3.4, op=parlak) + yol(d, c=c, k=k)
def bulanik(s, b=14):
    i = _i2(); return f'<filter id="{i}" x="-50%" y="-80%" width="200%" height="260%"><feGaussianBlur stdDeviation="{b}"/></filter><g filter="url(#{i})">{s}</g>'
_s = [0]
def _i2(): _s[0] += 1; return f"b{_s[0]}"
def koyult(h, f):
    h = h.lstrip("#"); return "#" + "".join(f"{max(0, min(255, int(int(h[i:i+2], 16) * f))):02x}" for i in (0, 2, 4))
def prizma(p, h, renk, k=3):
    """Taban köşeleri p (saat yönü önemsiz), yukarı doğru h yüksekliğinde kutu; hafif üstten bakış."""
    s = ""; cx = sum(a for a, b in p) / len(p); cy = sum(b for a, b in p) / len(p); yuz = []
    for i in range(len(p)):
        a, b = p[i], p[(i + 1) % len(p)]; mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        nx, ny = b[1] - a[1], a[0] - b[0]
        if nx * (mx - cx) + ny * (my - cy) < 0: nx, ny = -nx, -ny
        if ny > 0: yuz.append((my, a, b, nx))
    for my, a, b, nx in sorted(yuz): s += cokgen([a, b, (b[0], b[1] - h), (a[0], a[1] - h)], koyult(renk, .72 if nx > 0 else .86), K, k)
    return s + cokgen([(a, b - h) for a, b in p], renk, K, k)
def isik_kutusu(cx, cy, dx, dy, L=120, W=70, h=48, on=False, renk="#3a4149"):
    n = math.hypot(dx, dy); ux, uy = dx / n, dy / n; vx, vy = -uy, ux * .72; m = math.hypot(vx, vy); vx, vy = vx / m, vy / m
    p = [(cx + a * L / 2 * ux + b * W / 2 * vx, cy + a * L / 2 * uy + b * W / 2 * vy) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    s = el(cx + 6, cy + 14, L * .62, W * .42, "#000", "none", 0, .2) + prizma(p, h, renk)
    for t in (-.25, -.05, .15): s += cizgi(cx + t * L * ux - .28 * W * vx, cy - h + t * L * uy - .28 * W * vy, cx + t * L * ux + .28 * W * vx, cy - h + t * L * uy + .28 * W * vy, "#6d7a86", 4)
    return s

# ---------------- P12
def p12(koyu):
    W, H = 860, 620; c = "#f4ead6" if not koyu else "#e2dccd"
    s = dik(0, 0, W, 300, "#e9e2cf", c="none", k=0)
    s += dik(500, 40, 300, 150, "#3f6b52", 4, "#8a5a36", 9) + dik(560, 180, 120, 9, "#c99a6b", 2, k=2)
    d, u = grad("#8ecdf2", "#e2f5ff"); s += d + dik(70, 24, 340, 206, u, 2, "#fff", 12) + dik(64, 18, 352, 218, "none", 2, K, 3)
    if not koyu: s += gunes(170, 88, 32, 12) + yol("M76 224V196Q150 160 230 192T404 180V224z", "#9ccc7a", "none", 0)
    s += cizgi(240, 26, 240, 228, "#fff", 9) + dik(20, 8, 440, 12, "#8a5a36", 6, k=2)
    def perde(x, w, n, r="#d98a4b"):
        t = f"M{x} 16H{x+w}V246" + "".join(f"q{-w/n/2} 14 {-w/n} 0" for _ in range(n)) + "z"
        return yol(t, r) + "".join(cizgi(x + w * i / n, 22, x + w * i / n, 244, "#9c5a28", 2.5, op=.6) for i in range(1, n))
    s += (perde(26, 62, 4) + perde(392, 62, 4)) if not koyu else (perde(26, 216, 9) + perde(238, 216, 9))
    s += cokgen([(40, 270), (820, 270), (900, 596), (-40, 596)], "#c99a6b") + dik(-10, 596, 900, 40, "#a87846")
    s += "".join(cizgi(430 + (x - 430) * .84, 274, x, 594, "#a87846", 2, op=.5) for x in range(-20, 900, 100))
    s += cokgen([(246, 340), (690, 340), (752, 572), (184, 572)], "#ffffff", "#8b98a4", 2.5)
    X, Y = 468, 352
    s += el(X + 10, Y + 4, 110, 9, "#000", "none", 0, .18) + dik(X - 92, Y - 104, 184, 104, "#5b6670", 3) + dik(X - 85, Y - 98, 170, 92, "#cfe4ee", 2, k=2)
    s += yol(f"M{X-60} {Y-20}L{X-10} {Y-86}M{X-34} {Y-20}L{X+16} {Y-86}", c="#fff", k=7, op=.8)
    s += dik(X - 104, Y - 16, 26, 24, "#d3a070", 3) + dik(X + 78, Y - 16, 26, 24, "#d3a070", 3)
    gx, gy = 272, 520; sx, sy = X + (gx - X) * .74, Y + (gy - Y) * .74
    if not koyu:
        s += cokgen([(82, 220), (398, 220), (820, 270), (900, 596), (-40, 596), (40, 270)], "#ffe98a", "none", 0, .42) + cokgen([(246, 340), (690, 340), (752, 572), (184, 572)], "#fffbe0", "#8b98a4", 2.5, .55)
        s += isik_kutusu(gx, gy, X - gx, Y - gy)
    else:
        s += dik(0, 0, W, H, "#0c1430", c="none", k=0, op=.66)
        ex, ey = 2 * X - gx + 10, gy + 8.6
        s += isin([(gx, gy), (X, Y), (ex, ey)], "#fff3a0", 6, .4) + el(X, Y, 9, renk="#fff", c="none", k=0, op=.9)
        s += isik_kutusu(gx, gy, X - gx, Y - gy, renk="#2b323a")
    return s
R["P12"] = paneller([p12(0), p12(1)], 860, 620)

# ---------------- P30
def p30(aci, zemin, taban):
    W, H = 860, 640; s = masa(W, H, 560, taban, zemin); x0, x1, y0, y1, ys = 70, 790, 90, 560, 350; cx = 430
    s += golge(cx, 563, 370) + dik(x0, y0, x1 - x0, y1 - y0, "#dfe6ec", c="none", k=0)
    r = random.Random(4)
    for _ in range(26):
        a, b, q = r.randint(120, 740), r.randint(125, 325), r.randint(40, 80); s += bulanik(el(a, b, q, q * .3, "#ffffff", "none", 0, .6))
    s += yol("M100 180q60-26 120 0t120 0t120 0M330 250q60-24 120 0t120 0t120 0M130 300q50-18 100 0t100 0M480 150q60-22 120 0t120 0", c="#fff", k=9, op=.8)
    d, u = grad("#6db9e6", "#2f86c4"); s += d + dik(x0 + 5, ys, x1 - x0 - 10, y1 - ys - 6, u, c="none", k=0, op=.85) + cizgi(x0 + 5, ys, x1 - 5, ys, "#1f5f8f", 5)
    s += yol("M75 554V536Q200 522 330 534T600 530T785 536V554z", "#e3cf9a", "#a98f55", 2) + "".join(el(a, 541, 12, 7, q, "#7b6b45", 2) for a, q in ((130, "#b9b2a4"), (205, "#d9d2c4"), (640, "#a49c8c"), (700, "#cfc7b6")))
    s += yol("M560 536q-16-40 0-76t-2-64M590 536q14-34 2-60t6-44M250 536q14-30 0-56t2-40", c="#3c8a55", k=7)
    s += dik(x0, y0, x1 - x0, y1 - y0, "none", 4, K, 6) + cizgi(x0 + 22, y0 + 30, x0 + 22, y1 - 40, "#fff", 8, op=.6)
    t = math.radians(aci); L = min((ys - 62) / math.cos(t), 405 / math.sin(t)); P = (cx - L * math.sin(t), ys - L * math.cos(t)); Q = (cx + L * math.sin(t), P[1])
    s += isin([P, (cx, ys), Q], "#e51c23", 5) + el(cx, ys, 12, 5, "#ff8a80", "none", 0)
    lz = dik(-86, -13, 86, 26, "#3a4149", 5) + dik(-10, -9, 12, 18, "#c62828", 2, k=2) + cizgi(-66, -4, -26, -4, "#7b8791", 4)
    return s + g(lz, P[0], P[1], 1, 90 - aci)
R["P30"] = paneller([p30(20, "#eef3f6", "#7b8791"), p30(76, "#eef3f6", "#7b8791")], 860, 640)

# ---------------- P31
def p31(top):
    W, H = 860, 620; a, b, c, e = 170, 100, 690, 470
    s = cokgen([(0, 0), (W, 0), (c, b), (a, b)], "#23264a", "#11142c") + cokgen([(0, H), (W, H), (c, e), (a, e)], "#4a3b52", "#11142c")
    s += cokgen([(0, 0), (a, b), (a, e), (0, H)], "#343a6b", "#11142c") + cokgen([(W, 0), (c, b), (c, e), (W, H)], "#343a6b", "#11142c") + dik(a, b, c - a, e - b, "#3f4680", c="#11142c")
    s += "".join(cizgi(a + (c - a) * i / 6, e, W * i / 6, H, "#2c2333", 2, op=.7) for i in range(1, 6)) + "".join(cizgi(a - (170 * t), e + 150 * t, c + 170 * t, e + 150 * t, "#2c2333", 2, op=.7) for t in (.25, .6))
    s += cizgi(430, 62, 430, 210 if top else 250, "#aab4bc", 5) + el(430, 60, 20, 6, "#6b7782")
    lx, ly = 96, 176
    def leke(x, y, yz, b=15):
        if yz == "sag": p = [(-b * .5, -b), (b * .5, -b * 1.5), (b * .5, b * .9), (-b * .5, b * 1.1)]
        elif yz == "sol": p = [(-b * .5, -b * 1.5), (b * .5, -b), (b * .5, b * 1.1), (-b * .5, b * .9)]
        elif yz == "yer": p = [(-b, -b * .4), (b, -b * .4), (b * 1.3, b * .4), (-b * 1.3, b * .4)]
        else: p = [(-b, -b), (b, -b), (b, b), (-b, b)]
        p = [(x + q, y + w) for q, w in p]
        return cokgen([(x + (q - x) * 1.45, y + (w - y) * 1.45) for q, w in p], "#ffe98a", "none", 0, .28) + cokgen(p, "#fff6c4", "#ffe07a", 2)
    if not top:
        X, Y = 430, 330; rx = 778; ry = Y - (rx - X) * (Y - ly) / (X - lx)
        s += leke(rx, ry, "sag", 50)
        n = lambda q: (q[0], q[1])
        s += cokgen([(lx + 20, ly), (lx + 14, ly + 22), (X - 58, Y + 6), (X + 50, Y - 8)], "#fff3a0", "none", 0, .34)
        s += cokgen([(X - 50, Y - 8), (X + 58, Y + 6), (rx - 18, ry + 48), (rx - 6, ry - 52)], "#fff3a0", "none", 0, .3)
        A = [(X - 130, Y + 30), (X + 100, Y + 30), (X + 140, Y - 30), (X - 90, Y - 30)]
        ayna_ = cokgen([(p, q + 12) for p, q in A], "#56616c") + cokgen(A, "#cfe4ee") + cokgen([(X - 60, Y + 10), (X + 34, Y + 10), (X + 56, Y - 14), (X - 38, Y - 14)], "#fffbe0", "none", 0, .95) + yol(f"M{X-106} {Y+20}l50-42M{X-86} {Y+20}l50-42", c="#fff", k=5, op=.8)
        s += "".join(cizgi(430, 250, p, q, "#aab4bc", 3) for p, q in A) + el(430, 250, 7, renk="#6b7782") + g(ayna_, 0, 0)
        s += cokgen([(X - 50, Y - 8), (X + 40, Y + 4), (rx - 18, ry + 48), (rx - 6, ry - 52)], "#fff3a0", "none", 0, .12)
    else:
        X, Y, r = 430, 310, 100
        for x, y, z, q in [(210, 150, "ark", 13), (280, 220, "ark", 12), (252, 330, "ark", 14), (330, 140, "ark", 11), (320, 430, "ark", 13), (520, 150, "ark", 13), (600, 200, "ark", 14), (570, 300, "ark", 11), (640, 350, "ark", 13), (560, 420, "ark", 14), (650, 130, "ark", 11), (215, 420, "ark", 12), (430, 440, "ark", 11), (640, 260, "ark", 11),
                           (735, 150, "sag", 15), (790, 230, "sag", 17), (740, 300, "sag", 15), (815, 360, "sag", 18), (760, 430, "sag", 16), (820, 120, "sag", 16), (120, 320, "sol", 15), (60, 280, "sol", 17), (110, 420, "sol", 16), (45, 420, "sol", 18), (140, 230, "sol", 13),
                           (250, 30, "yer", 15), (350, 72, "yer", 13), (530, 40, "yer", 15), (620, 78, "yer", 12), (680, 24, "yer", 16), (190, 74, "yer", 12), (230, 520, "yer", 16), (330, 570, "yer", 18), (430, 510, "yer", 15), (520, 580, "yer", 18), (600, 515, "yer", 16), (690, 570, "yer", 18), (150, 580, "yer", 17)]: s += leke(x, y, z, q)
        s += cokgen([(lx + 20, ly), (lx + 14, ly + 22), (X - 96, Y + 26), (X - 40, Y - 90)], "#fff3a0", "none", 0, .34)
        d, u = grad("#f4fafd", "#7f93a2", "r"); s += d + el(X, Y, r, renk=u); rr = random.Random(3)
        P = lambda la, lo: (round(X + r * math.cos(la) * math.sin(lo), 1), round(Y - r * math.sin(la), 1))
        for i in range(-5, 5):
            la0, la1 = math.radians(i * 18), math.radians(i * 18 + 18); n = max(3, round(12 * math.cos((la0 + la1) / 2)))
            for j in range(n):
                l0, l1 = -math.pi / 2 + math.pi * j / n, -math.pi / 2 + math.pi * (j + 1) / n
                s += cokgen([P(la0, l0), P(la0, l1), P(la1, l1), P(la1, l0)], rr.choice(["#ffffff", "#cfe4ee", "#a9c0cf", "#8ba3b4", "#e9f4fa", "#fff3b0"]), "#46535f", 1.8)
        s += el(X, Y, r, renk="none", k=4) + dik(X - 16, Y - r - 16, 32, 20, "#6b7782", 3)
    proj = yol("M-52-26H20L34-34V34L20 26H-52Q-62 0-52-26z", "#56616c") + cokgen([(34, -34), (44, -38), (44, 38), (34, 34)], "#fff3a0") + cizgi(-30, -14, -30, 14, "#8b98a4", 4) + cizgi(-16, -14, -16, 14, "#8b98a4", 4)
    return s + dik(16, 150, 14, 60, "#8b98a4", 3) + cizgi(28, 180, 62, 172, "#8b98a4", 10) + g(proj, 78, 172, 1, 24)
R["P31"] = paneller([p31(0), p31(1)], 860, 620)

# ---------------- P33
def aciolcer(cx, cy, r, renk="#8fd0f5", op=.42):
    s = f'<path d="M{cx-r} {cy}A{r} {r} 0 0 1 {cx+r} {cy}z" fill="{renk}" fill-opacity="{op}" stroke="{K}" stroke-width="3.5"/>' + yol(f"M{cx-r*.55} {cy}A{r*.55} {r*.55} 0 0 1 {cx+r*.55} {cy}", c="#3c6c8c", k=2)
    for i in range(0, 181, 5):
        a = math.radians(i); q = r * (.84 if i % 10 == 0 else .91); s += cizgi(round(cx + q * math.cos(a), 1), round(cy - q * math.sin(a), 1), round(cx + r * math.cos(a), 1), round(cy - r * math.sin(a), 1), K, 2.6 if i % 10 == 0 else 1.6)
    s += cizgi(cx, cy, cx, cy - r * .84, "#3c6c8c", 2, "8 7")
    return s
def p33(kay):
    W, H = 860, 600; r = random.Random(2)
    s = dik(0, 0, W, H, "#b98a5e", c="none", k=0) + "".join(yol(f"M0 {y}q215 {r.randint(-12,12)} 430 0t430 0", c="#9d7046", k=2, op=.6) for y in range(20, 600, 34))
    s += cokgen([(34, 26), (826, 26), (826, 576), (34, 576)], "#ffffff", "#8b98a4", 2.5)
    cx, cy = 340, 500; t = math.radians(42); L = 440 / math.cos(t)
    s += cizgi(cx - 440 * math.tan(t) * .72, cy - 440 * .72, cx, cy, "#e51c23", 7) + isin([(cx - 300, cy - 300 / math.tan(t)), (cx, cy), (cx + 300, cy - 300 / math.tan(t))], "#e51c23", 5)
    s += aciolcer(cx + kay, cy, 250)
    s += dik(cx - 190, cy, 380, 24, "#cfe4ee", 2) + dik(cx - 190, cy + 14, 380, 12, "#56616c", 2) + dik(cx - 214, cy + 4, 30, 40, "#d3a070", 3) + dik(cx + 184, cy + 4, 30, 40, "#d3a070", 3)
    s += el(cx, cy, 6, renk="#e51c23", c="#fff", k=2)
    m = cx + kay
    return s + yol(f"M{m-18} {cy}H{m+18}M{m} {cy-18}V{cy+16}", c=K, k=4) + el(m, cy, 11, renk="none", k=3)
R["P33"] = paneller([p33(0), p33(218)], 860, 600)

# ---------------- P34
def p34(toz):
    W, H = 860, 620; yb = 520
    d, u = grad("#141b2e", "#26304a"); s = d + dik(0, 0, W, yb, u, c="none", k=0) + dik(0, yb, W, H - yb, "#3b3140", c="none", k=0) + cizgi(0, yb, W, yb, "#0a0e18", 3)
    s += "".join(cizgi(x, yb, 430 + (x - 430) * 1.4, H, "#2a2230", 2) for x in range(-100, 1000, 110))
    s += dik(752, 0, 108, H - 40, "#d9dee6", c="#0a0e18") + dik(752, 0, 16, H - 40, "#aab2c0", c="none", k=0) + dik(740, H - 62, 120, 24, "#8b93a3")
    X, Y = 420, yb; A = (186, 214); m = (Y - A[1]) / (X - A[0]); WY = Y - (752 - X) * m
    if WY < 60: raise SystemExit(WY)
    if toz:
        r = random.Random(7)
        for _ in range(30): a, b, q = r.randint(120, 730), r.randint(60, 480), r.randint(50, 100); s += bulanik(el(a, b, q, q * .5, "#cfd8e6", "none", 0, .2))
        s += "".join(el(r.randint(60, 745), r.randint(30, 515), round(r.uniform(1.4, 3.6), 1), renk="#fff", c="none", k=0, op=round(r.uniform(.45, .95), 2)) for _ in range(420))
        s += isin([A, (X, Y), (752, WY)], "#ff3b3b", 5)
    s += dik(X - 105, Y - 8, 210, 16, "#cfe4ee", 3) + dik(X - 105, Y + 4, 210, 9, "#6b7782", 2) + el(X, Y - 6, 22, 8, "#ff5a5a", "none", 0, .4) + el(X, Y - 6, 9, 4.5, "#ff2a2a", "#ffc0c0", 1.5)
    s += el(752, WY, 14, 24, "#ff5a5a", "none", 0, .4) + el(752, WY, 6, 10, "#ff2a2a", "#ffc0c0", 1.5)
    s += dik(50, yb + 6, 150, 18, "#5d6b78", 5) + dik(96, 150, 12, yb - 142, "#aab4bc", 3) + dik(102, 176, 50, 10, "#8b98a4", 3) + dik(88, 168, 28, 26, "#6b7782", 4)
    lz = dik(-118, -16, 118, 32, "#8b98a4", 6) + dik(-12, -11, 14, 22, "#c62828", 2) + cizgi(-96, -5, -36, -5, "#e9edf0", 5) + dik(-82, -21, 26, 42, "#4a5560", 4)
    return s + g(lz, A[0], A[1], 1, math.degrees(math.atan(m)))
R["P34"] = paneller([p34(0), p34(1)], 860, 620)

# ---------------- P35
def p35(ogle):
    W, H = 860, 620; uf = 420
    d, u = grad("#8a9fd6", "#ffd9a0") if not ogle else grad("#5fb0ea", "#dff1fb"); s = d + dik(0, 0, W, uf, u, c="none", k=0)
    s += yol("M0 420V398Q120 360 250 402T520 380T860 396V420z", "#c98f5c" if not ogle else "#d8a870", "none", 0) + dik(0, uf, W, H - uf, "#e5c078" if ogle else "#dba965", c="none", k=0) + cizgi(0, uf, W, uf, K, 2, op=.4)
    s += yol("M0 560q140-30 300 0t300 0t260-10M60 600q160-22 330 0t380-6M420 470q130-16 240 0", c="#b98a4b", k=3, op=.6)
    T = (770, 178); M = [(170, 480), (300, 480), (430, 480)]; e = math.radians(22)
    sd = (0, -1) if ogle else (-math.cos(e), -math.sin(e)); gx, gy = (300, 74) if ogle else (62, 386)
    b = ""
    for x, y in M:
        q = 480 if ogle else (x - 62) / math.cos(e); b += isin([(x + sd[0] * q, y + sd[1] * q), (x, y), T], "#ffe45c", 6, .35)
    s += b + gunes(gx, gy, 46, 14)
    s += cokgen([(T[0] - 22, 540), (T[0] - 13, 210), (T[0] + 13, 210), (T[0] + 22, 540)], "#e9edf0") + "".join(cizgi(T[0] - 14 - i * 1.6, 260 + i * 56, T[0] + 14 + i * 1.6, 260 + i * 56, "#aab4bc", 3) for i in range(5)) + dik(T[0] - 50, 524, 100, 34, "#c6cfd6", 3)
    s += el(T[0], T[1], 66, renk="#fff3a0", c="none", k=0, op=.5) + dik(T[0] - 22, 140, 44, 72, "#ffd23c", 5) + dik(T[0] - 13, 150, 26, 52, "#fffbe0", 4, c="none", k=0) + dik(T[0] - 28, 128, 56, 16, "#6b7782", 4)
    for x, y in M:
        dx, dy = T[0] - x, T[1] - y; n = math.hypot(dx, dy); nx, ny = sd[0] + dx / n, sd[1] + dy / n; a = math.degrees(math.atan2(nx, -ny))
        s += el(x + 4, 566, 46, 6, "#000", "none", 0, .2) + dik(x - 6, y + 10, 12, 84, "#7b8791", 2) + dik(x - 26, 556, 52, 12, "#6b7782", 3)
        s += g(dik(-56, 6, 112, 9, "#5b6670", 2) + dik(-12, 13, 24, 12, "#5b6670", 3) + dik(-58, -5, 116, 11, "#d5edf8", 2), x, y, 1, round(a, 1))
    return s
R["P35"] = paneller([p35(0), p35(1)], 860, 620)

# ---------------- P51
def p51():
    W, H = 1760, 640; r = random.Random(5); s = dik(0, 0, W, H, "#6b4630", c="none", k=0)
    s += "".join(dik(0, y, W, 160, q, c="#4d3020", k=3) for y, q in ((-4, "#6b4630"), (156, "#744c34"), (316, "#684330"), (476, "#714a33")))
    s += "".join(yol(f"M{r.randint(-50,200)} {y}q{r.randint(200,340)} {r.randint(-14,14)} {r.randint(500,700)} 0t{r.randint(500,900)} 0", c="#4d3020", k=2, op=.6) for y in range(24, 640, 38))
    # ayna + takoz
    s += el(196, 442, 140, 22, "#000", "none", 0, .28) + prizma([(80, 400), (290, 400), (310, 450), (62, 450)], 34, "#d9a975") + dik(84, 196, 204, 196, "#4a5560", 4) + dik(92, 204, 188, 184, "#cfe4ee", 2, k=2) + yol("M118 356L206 226M156 356L244 226", c="#fff", k=11, op=.8) + yol("M84 392H288", c="#8a5a36", k=6)
    # kâğıt
    s += cokgen([(404, 212), (680, 212), (704, 478), (384, 478)], "#000", "none", 0, .25) + cokgen([(396, 202), (672, 202), (696, 468), (376, 468)], "#ffffff", "#8b98a4", 3)
    # açıölçer
    s += g(el(4, 8, 172, 12, "#000", "none", 0, .22) + aciolcer(0, 0, 172, "#bfe6fa", .62) + yol("M-14 0H14M0-14V8", k=3.5), 922, 430, 1, 0)
    def kalem(x, y, c, d, L=300):
        t = yol(f"M0 0L-13 40H13z", "#f0d2a4") + yol("M0 0L-5 15H5z", c, k=1.5) + dik(-13, 40, 26, L - 74, c, 1) + cizgi(-4, 44, -4, L - 38, "#fff", 4, op=.5) + dik(-13, L - 36, 26, 14, "#c9d2d9", 1) + dik(-12, L - 24, 24, 24, "#f2a7a0", 6)
        return g(t, x + 8, y + 9, 1, d, .0) + g(t, x, y, 1, d)
    s += kalem(1206, 178, "#d8322b", 8) + kalem(1300, 196, "#2f6fd0", -6, 290)
    # ışık kutusu
    p = [(1490, 300), (1690, 330), (1650, 440), (1440, 404)]
    s += el(1570, 430, 140, 30, "#000", "none", 0, .3) + prizma(p, 96, "#3a4149")
    s += "".join(cizgi(1520 + i * 26, 226 + i * 4, 1500 + i * 26, 278 + i * 4, "#76838f", 6) for i in range(5))
    # yarıklı yüz: sol ön yüz (1440,404)-(1650,440)
    s += cokgen([(1536, 332), (1546, 334), (1546, 412), (1536, 410)], "#0b0e12", "#aab4bc", 2.5) + el(1622, 388, 9, renk="#5a646e", k=2)
    s += yol("M1682 300q50 14 40 70t38 110", c="#1d232a", k=8)
    return W, H, s
R["P51"] = p51()

# ---------------- P54 (insansız sahne)
def p54():
    W, H = 1760, 720; y = 560; s = gok(W, H, y, "#7fc0ea", "#e3f3fb", "#86bb62") + bulut(270, 110, .9) + bulut(1220, 90, 1.1) + gunes(1650, 90, 46)
    s += agac(60, 570, 300) + "".join(agac(x, 562, 130, "#74ab5e") for x in (960, 1050, 1130))
    s += cokgen([(850, y), (W, y), (W, H), (850, H)], "#74b04f", "none", 0) + "".join(cokgen([(x, y), (x + 100, y), (x + 60, H), (x - 70, H)], "#82bd5a", "none", 0) for x in range(960, 1800, 210))
    s += cizgi(850, 676, W, 676, "#fff", 8) + yol(f"M1290 676L1330 582H{W}", c="#fff", k=6)
    # kale (yandan-önden) ve top
    s += "".join(cizgi(1420 + i * 26, 330, 1420 + i * 26 + 26, 596, "#fff", 2, op=.8) for i in range(11)) + "".join(cizgi(1420, 345 + i * 28, 1716, 345 + i * 28, "#fff", 2, op=.8) for i in range(9)) + yol("M1420 610V326H1716V610", c=K, k=20) + yol("M1420 610V326H1716V610", c="#fff", k=14)
    s += el(1376, 640, 26, renk="#fff") + cokgen([(1376, 628), (1387, 636), (1383, 649), (1369, 649), (1365, 636)], K, K, 1) + yol("M1376 628V615M1387 636L1400 631M1383 649L1391 661M1369 649L1361 661M1365 636L1352 631", k=2.5)
    # duvar
    s += cokgen([(700, 176), (748, 146), (838, 146), (838, 640), (790, 676), (700, 676)], "#a5523a") + dik(700, 176, 90, 500, "#c96b4c") + dik(690, 158, 108, 22, "#c9ced2", 3) + cokgen([(798, 158), (690, 158), (742, 128), (850, 128)], "#dfe4e7") + cokgen([(798, 158), (850, 128), (850, 150), (798, 180)], "#aab2b8")
    for i in range(18):
        yy = 180 + i * 27.6; s += cizgi(700, yy, 790, yy, "#f1d9cc", 3) + (cizgi(745, yy, 745, yy + 27, "#f1d9cc", 3) if i % 2 else cizgi(722, yy, 722, yy + 27, "#f1d9cc", 3) + cizgi(768, yy, 768, yy + 27, "#f1d9cc", 3)) + cizgi(790, yy, 838, yy - 32, "#d9a893", 2.5)
    # yatan uzun karton kutu: boyu duvar yüksekliğinde (500 px)
    s += golge(330, 662, 290) + cokgen([(66, 654), (566, 654), (606, 616), (106, 616)], "#000", "none", 0, .0)
    s += cokgen([(66, 580), (106, 548), (606, 548), (566, 580)], "#e0b483") + dik(66, 580, 500, 74, "#c99a6b") + cokgen([(566, 580), (606, 548), (606, 622), (566, 654)], "#7a5230") + cokgen([(573, 584), (600, 562), (600, 618), (573, 640)], "#5a3a20", "none", 0)
    s += cokgen([(566, 580), (606, 548), (650, 540), (612, 574)], "#d3a676") + cokgen([(566, 654), (606, 622), (644, 640), (604, 672)], "#d3a676") + cizgi(70, 616, 562, 616, "#b3834f", 3) + dik(250, 580, 60, 74, "#e6cf9c", c="#b99a5a", k=2) + cokgen([(250, 580), (290, 548), (350, 548), (310, 580)], "#efdcb0", "#b99a5a", 2)
    # iki özdeş düz ayna
    for x in (330, 480):
        s += el(x + 6, 706, 54, 6, "#000", "none", 0, .15)
        s += cokgen([(x - 56, 706), (x + 26, 706), (x + 56, 676), (x - 26, 676)], "#4a5560") + cokgen([(x - 44, 702), (x + 24, 702), (x + 45, 680), (x - 23, 680)], "#d5edf8", K, 2) + yol(f"M{x-18} {698}l22-14M{x} {698}l22-14", c="#fff", k=4)
    s += yol("M620 700l-5-20M628 700l0-26M636 700l7-18M210 704l-5-18M218 704l1-22M226 704l7-16M900 706l-5-18M908 706l1-22M916 706l7-16", c="#4d8a3a", k=4)
    return W, H, s
R["P54"] = p54()

# ---------------- P60
def p60(egik):
    W, H = 860, 640; yb = 566; A, B = (820, yb), (560, 70)   # sağ eğik duvar
    s = dik(0, 0, W, H, "#6d5a4e", c="none", k=0) + cokgen([(40, yb), (40, 200), (300, 70), (560, 70), (820, yb)], "#8b7565")
    s += "".join(cizgi(x, max(70, 200 - (x - 40) * .5) if x < 300 else (70 if x <= 560 else 70 + (x - 560) * (496 / 260)), x, yb, "#7a6556", 3) for x in range(100, 820, 66))
    s += cokgen([(0, 0), (W, 0), (W, yb), (820, yb), (560, 70), (300, 70), (40, 200), (40, yb), (0, yb)], "#54433a") + dik(0, yb, W, H - yb, "#a47a52") + "".join(cizgi(x, yb + 3, x + (x - 430) * .3, H, "#7d5a38", 3) for x in range(20, 860, 84))
    s += cizgi(300, 86, 560, 86, "#5b4030", 20) + cizgi(300, 86, 560, 86, "#8a6242", 14)
    # sandık
    s += dik(560, 470, 110, 96, "#7d5a38", 4) + dik(552, 452, 126, 26, "#8f6a45", 6) + dik(604, 466, 22, 26, "#c79a3c", 3)
    # pencere kepengi sol duvarda (yandan-içeriden)
    s += dik(56, 216, 132, 186, "#5b4030", 4) + dik(66, 226, 112, 166, "#a9744a", 2) + cizgi(122, 226, 122, 392, "#5b4030", 5) + "".join(cizgi(72, 246 + i * 20, 172, 246 + i * 20, "#7d5230", 4) for i in range(8))
    P = (146, 296)
    M = 74; X0 = 400; mm = (yb - 10 - P[1]) / (X0 - P[0]); t = 16 if egik else 0
    s += dik(0, 0, W, H, "#120d1c", c="none", k=0, op=.42)
    th = math.radians(t); d = (1 / math.hypot(1, mm), mm / math.hypot(1, mm))
    if not egik: H_ = (X0, yb - 10); u = (1, 0)
    else:
        sag = (X0 + M, yb - 8); u = (math.cos(th), math.sin(th))   # sağ ucu yerde, sol ucu yukarıda
        # P + a d = sag + b u
        det = d[0] * -u[1] + d[1] * u[0]; ex, ey = sag[0] - P[0], sag[1] - P[1]; a = (ex * -u[1] + ey * u[0]) / det; H_ = (P[0] + a * d[0], P[1] + a * d[1])
    n = (u[1], -u[0]); dn = d[0] * n[0] + d[1] * n[1]; rf = (d[0] - 2 * dn * n[0], d[1] - 2 * dn * n[1])
    wd = (B[0] - A[0], B[1] - A[1]); det = rf[0] * -wd[1] + rf[1] * wd[0]; ex, ey = A[0] - H_[0], A[1] - H_[1]; a = (ex * -wd[1] + ey * wd[0]) / det; S = (H_[0] + a * rf[0], H_[1] + a * rf[1])
    print("P60", egik, H_, S)
    s += isin([P, H_, S], "#ffe98a", 9, .3); r = random.Random(3)
    for a_, b_ in ((P, H_), (H_, S)):
        s += "".join(el(round(a_[0] + (b_[0] - a_[0]) * q + r.uniform(-10, 10), 1), round(a_[1] + (b_[1] - a_[1]) * q + r.uniform(-10, 10), 1), 2.4, renk="#fff", c="none", k=0, op=.9) for q in [r.random() for _ in range(22)])
    s += el(P[0], P[1], 13, renk="#fffbe0", c="#ffe07a", k=4)
    wa = math.degrees(math.atan2(wd[1], wd[0]))
    s += g(el(0, 0, 46, 20, "#ffe98a", "none", 0, .4) + el(0, 0, 30, 11, "#fffbe0", "#ffe07a", 3), S[0], S[1], 1, wa)
    ay = dik(-M, -2, 2 * M, 12, "#d5edf8", 3, k=3) + dik(-M, 7, 2 * M, 8, "#8b98a4", 2, k=2)
    if egik:
        c = (sag[0] - M * u[0], sag[1] - M * u[1]); lx = sag[0] - 2 * M * u[0]; ly = sag[1] - 2 * M * u[1]
        s += dik(lx + 4, ly + 20, 40, yb - ly - 20 + 4, "#d9a45f", 2) + g(ay, c[0], c[1], 1, t)
    else: s += g(ay, X0, yb - 10)
    s += el(H_[0], H_[1], 15, 6, "#fffbe0", "none", 0, .9)
    return s
R["P60"] = paneller([p60(0), p60(1)], 860, 640)
if __name__ == "__main__": bas(__file__, R)
