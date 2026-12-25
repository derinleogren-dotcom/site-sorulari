"""FB.6.3.7 İç salgı bezleri, ikinci grup: P08"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def iso(x, y, z=0): return (x - y) * .866, (x + y) * .5 - z   # yer düzlemi -> ekran
def yuz(P, r, k=4): return cokgen([(round(a, 1), round(b, 1)) for a, b in P], r, k=k)
def ev(x, y, cati, hedef):
    a, h, m = 120, 96, 60; p = lambda u, v, z=0: iso(x + u, y + v, z); W_ = ("#fff3d0", "#ead7a8") if hedef else ("#e2ddd2", "#c4bdb0"); cam = "#ffd84a" if hedef else "#39434f"
    s = yuz([p(-14, -14), p(a + 40, -14), p(a + 40, a + 40), p(-14, a + 40)], "#8cc46e", 3) + yuz([p(0, a), p(a, a), p(a, a, h), p(0, a, h)], W_[0]) + yuz([p(a, 0), p(a, a), p(a, a, h), p(a, 0, h)], W_[1])
    s += yuz([p(a, a, h), p(a, 0, h), p(a, a / 2, h + m)], W_[1]) + yuz([p(-8, a + 10, h - 8), p(a + 10, a + 10, h - 8), p(a + 10, a / 2, h + m + 4), p(-8, a / 2, h + m + 4)], cati)
    pen = lambda u: yuz([p(u, a, 34), p(u + 26, a, 34), p(u + 26, a, 66), p(u, a, 66)], cam, 3)
    s += pen(12) + pen(82) + yuz([p(48, a, 0), p(72, a, 0), p(72, a, 54), p(48, a, 54)], "#8a5a36", 3) + yuz([p(a, 74, 34), p(a, 44, 34), p(a, 44, 66), p(a, 74, 66)], cam, 3)
    if hedef: s += "".join(yol(leke(*p(u, a + 2, 50), 34, 32, i, 10, .06), "#ffe98a", "none", 0, .3) for i, u in enumerate((25, 95)))
    return s
def kutu(x, y, hedef):
    X, Y = iso(x, y); s = dik(X - 4, Y - 44, 8, 46, "#8a6242", 1, k=3)
    return s + (el(X, Y - 62, 27, renk="#f28a2c", c=K, k=4.5) + el(X, Y - 62, 13, renk="#7a3a0c", c=K, k=3) if hedef else dik(X - 24, Y - 84, 48, 40, "#9aa4ad", 3, k=4.5) + dik(X - 13, Y - 71, 26, 9, "#39434f", 1, k=2.5))
def paket(X, Y, r=13): return el(X + 3, Y + r * .8, r, r * .4, "#5b1414", "none", 0, .35) + el(X, Y, r, renk="#f28a2c", k=3) + el(X - r * .3, Y - r * .35, r * .3, r * .22, "#ffd9b0", "none", 0)
def p08():
    W, H = 1840, 1200; s = dik(0, 0, W, H, "#cfe7bd", c="none", k=0); ic = yuz([iso(-60, -60), iso(1340, -60), iso(1340, 1060), iso(-60, 1060)], "#b5dba0", 5)
    # kapalı kırmızı yol halkası (dikdörtgen, köşeleri yuvarlak): x 260..980, y 260..800
    def halka(x0, y0, x1, y1, r):
        P = []
        for cx, cy, a0 in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)): P += [(cx + r * math.cos(math.radians(a0 + j * 9)), cy + r * math.sin(math.radians(a0 + j * 9))) for j in range(11)]
        return P
    d = lambda P: "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in (iso(*p) for p in P)) + "z"
    ic += yol(d(halka(230, 250, 990, 810, 110)), "#d9443a", K, 6) + yol(d(halka(330, 350, 890, 710, 50)), "#b5dba0", K, 6)
    orta = halka(280, 300, 940, 760, 80); L = [math.dist(orta[i], orta[(i + 1) % len(orta)]) for i in range(len(orta))]; T = sum(L); pk = []
    for j in range(30):
        t = T * j / 30; i = 0
        while t > L[i]: t -= L[i]; i += 1
        a, b = orta[i], orta[(i + 1) % len(orta)]; f = t / L[i]; pk.append(iso(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
    ic += "".join(paket(X, Y) for X, Y in pk)
    # evler: arka dıştan öne; hedef ev sağ üst (x büyük, y küçük)
    E = [(330, 60, "#c0563f", 0), (560, 60, "#8b6f5a", 0), (800, 60, "#2f7fd0", 1), (1150, 350, "#6b7a5a", 0), (1150, 640, "#a8563f", 0), (560, 470, "#7a6a8a", 0)]
    for x, y, c, h_ in sorted(E, key=lambda e: e[0] + e[1]):
        ic += ev(x, y, c, h_)
        if x == 1150: ic += kutu(x - 40, y + 60, h_)
        elif (x, y) == (560, 470): ic += kutu(x + 150, y + 178, h_)
        else: ic += kutu(x + 150, y + 166, h_)
        if h_:   # bahçe fıskiyesi
            X, Y = iso(x + 215, y + 60); ic += yuz([iso(x + 160, y - 14), iso(x + 270, y - 14), iso(x + 270, y + 130), iso(x + 160, y + 130)], "#8cc46e", 3) + el(X, Y, 48, 25, "#b9b4a8", K, 4) + el(X, Y - 3, 37, 18, "#7fc4e8", K, 3) + dik(X - 5, Y - 36, 10, 34, "#b9b4a8", 1, k=3) + "".join(yol(f"M{X:.0f} {Y-36:.0f}Q{X+a*.6:.0f} {Y-84+abs(a)*.4:.0f} {X+a} {Y-6:.0f}", c="#5fb0da", k=5) + yol(f"M{X:.0f} {Y-36:.0f}Q{X+a*.6:.0f} {Y-84+abs(a)*.4:.0f} {X+a} {Y-6:.0f}", c="#dff3fb", k=2) for a in (-30, -16, 16, 30)) + kutu(x + 150, y + 166, h_)
    # atölye + rampa
    x, y, a, h = 20, 800, 170, 120; p = lambda u, v, z=0: iso(x + u, y + v, z)
    ic += yuz([p(0, a), p(a, a), p(a, a, h), p(0, a, h)], "#e6c79a") + yuz([p(a, 0), p(a, a), p(a, a, h), p(a, 0, h)], "#cfa870") + yuz([p(-8, -8, h), p(a + 8, -8, h), p(a + 8, a + 8, h), p(-8, a + 8, h)], "#7d8790") + "".join(yuz([p(20 + i * 50, 20, h), p(48 + i * 50, 20, h), p(48 + i * 50, 48, h), p(20 + i * 50, 48, h)], "#a9c9da", 2.5) for i in range(3)) + yuz([p(a, 130, 0), p(a, 40, 0), p(a, 40, 84), p(a, 130, 84)], "#5b3b20") + yuz([p(20, a, 40), p(70, a, 40), p(70, a, 84), p(20, a, 84)], "#ffd84a", 3) + yuz([p(96, a, 40), p(146, a, 40), p(146, a, 84), p(96, a, 84)], "#ffd84a", 3)
    ic += yuz([p(a, 118, 22), p(a, 52, 22), p(a + 118, 6, 0), p(a + 150, 60, 0)], "#c4ccd3") + "".join(paket(*p(u, v, z)) for u, v, z in ((a + 8, 84, 34), (a + 48, 68, 24), (a + 90, 50, 14)))
    s += g(ic, 790, 80, .9); return W, H, s
R["P08"] = p08()
bas(__file__, R)
