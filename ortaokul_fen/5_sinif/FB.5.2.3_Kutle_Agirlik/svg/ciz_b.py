"""FB.5.2.3 Kütle ve ağırlık, ikinci grup: P23 P29"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
P_ = al("FB.5.2.1", "parca.py"); R = {}
def p23():
    W, H = 1500, 1160; X, Y, r, b = 750, 580, 285, .52; s = duvar(W, H, "#eaf2f8") + el(X, Y, r + 26, renk="#bfe0f5", c="none", k=0, op=.8) + dunya(X, Y, r, 25, 20, k=4)
    for a, u, p, sc, kz, m, e in ((0, "#e58a4c", "#3d4b66", "#5a3a22", 0, "yildiz", 0), (90, "#58a08c", "#6b4a3a", "#2f2620", 1, "ucgen", 0), (180, "#8f78c8", "#3f5a4a", "#8a5a2c", 0, "daire", 0), (270, "#d9566a", "#44546a", "#4a2f1d", 1, "kare", 1)):
        t = math.radians(a); D = lambda x, y: (X + x * math.cos(t) - (y - r) * math.sin(t), Y + x * math.sin(t) + (y - r) * math.cos(t))
        px, py = D(0, 3); s += g(kisi(u, p, sc, bool(kz), **({"sol": (-118, 6)} if e else {"sag": (118, 6)})).replace('opacity="0.16"', 'opacity="0"'), round(px, 1), round(py, 1), b, a)
        hx, hy = D((-1 if e else 1) * (42 + 118) * b, (-326 + 6) * b); L = 104
        if e: vx, vy = 0, 1
        else: n = math.hypot(X - hx, Y - hy); vx, vy = (X - hx) / n, (Y - hy) / n
        bx, by = hx + vx * L, hy + vy * L; s += cizgi(round(hx, 1), round(hy, 1), round(bx, 1), round(by, 1), K, 4.5) + kure(round(bx, 1), round(by, 1), 17, "#aab4bc", "#5b6670")
        mx, my = D(118 if e else -118, -130); s += el(round(mx), round(my), 42, renk="#fff", k=3) + sem(m, round(mx), round(my), 26)
    return W, H, s
R["P23"] = p23()
def cipura(x, y, b=1, don=0):
    d, u = grad("#e9eff3", "#9fb0bc", "y", "#cbd6dd"); g_ = "M-210 4C-170-70-60-104 60-84C130-70 176-34 206-10L292-66Q276 0 292 72L206 18C160 62 80 92-20 86C-110 82-176 50-210 4z"
    s = yol("M-90-74Q-40-138 60-116Q110-104 130-64Q20-96-90-74z", "#8fa1ae", k=4) + "".join(cizgi(-60 + i * 26, -80, -52 + i * 26, -112, "#5f717d", 2) for i in range(7)) + yol("M-20 82Q10 122 50 124L62 78zM100 66Q126 96 158 92L150 50z", "#8fa1ae", k=4) + d + yol(g_, u, k=5)
    s += kirpyol(g_, "".join(yol(f"M{-90+i*27+(13 if j%2 else 0)} {-66+j*25}q15 12 0 25", c="#8495a1", k=2.2, op=.8) for i in range(12) for j in range(6)) + yol("M-120-60Q-92 0-124 66", c=K, k=4) + yol("M-128-44Q-108-60-100-30Q-104-8-128-14z", "#6b7a86", "none", 0, .8) + cizgi(226, -30, 276, -50, "#7f909c", 3) + cizgi(226, 34, 276, 54, "#7f909c", 3) + cizgi(228, 0, 268, 0, "#7f909c", 3))
    return g(s + yol("M-92 14Q-56-8-30 14Q-52 36-92 26z", "#a9b8c2", k=3.5) + el(-158, -14, 15, renk="#f2d26a", k=3.5) + el(-158, -14, 7, renk=K, k=1) + yol("M-208 8Q-190 20-172 20", c=K, k=4), x, y, b, don)
def p29():
    w, h = 860, 800; fay = lambda c, e: duvar(w, h, c) + "".join(cizgi(x, 0, x, h, e, 3) for x in range(0, w, 108)) + "".join(cizgi(0, y, w, y, e, 3) for y in range(0, h, 108))
    tez = dik(0, 700, w, 100, "#aebfc8", c="none", k=0) + dik(0, 690, w, 22, "#dfe8ec", 0, k=4) + "".join(tas_(20 + i * 62, 736 + (i % 2) * 18, 30, 17, i, "#e6f4fb") for i in range(15))
    ag = lambda: P_.agirlik(0, -2, 104, 130)
    a = fay("#dfeef0", "#c4dadd") + tez + P_.terazi2(430, 692, 560, 262, 210, 156, 0, sol=cipura(-10, -44, .5), sag=ag())
    b = fay("#eaf0e2", "#d2ddc6") + dik(0, 0, w, 40, "#6b7782", 0, k=4) + dik(0, 716, w, 84, "#c98a5a", c="none", k=0) + dik(0, 706, w, 20, "#e0ab7c", 0, k=4)
    X = 430; b += kn(f"M{X} 36V56a18 18 0 1 1-18 18", "#8b98a4", 9, 4) + P_.dina(X, 70, 220, .55, 140, 7, "#4f97b8", 9)
    y0 = 80 + 330 + 74; b += yol(f"M{X-14} 482L{X-74} 566M{X-14} 482L{X+60} 566", c=K, k=8) + yol(f"M{X-14} 482L{X-74} 566M{X-14} 482L{X+60} 566", c="#c9a26a", k=4) + cipura(X - 12, 610, .62)
    return paneller([a, b + f"<!--Y-->"], w, h), X
def p29b():
    (W, H, s), X = p29(); return W, H, s
R["P29"] = p29b()
def astronot(x, y, b=1):
    """Zıplayan astronot, önden; ayak tabanı (x,y), boy ~440."""
    A, G_ = "#f4f7f9", "#c3ccd3"; q = dik(-84, -372, 168, 196, "#aeb8c0", 22, k=5) + dik(-70, -386, 44, 22, "#8b98a4", 6, k=4)
    for t in (-1, 1):
        q += yol(f"M{t*6}-190L{t*8}-26H{t*62}L{t*66}-190z", A, k=5) + yol(f"M{t*8}-104H{t*63}M{t*7}-92H{t*62}", c=G_, k=4) + yol(f"M{t*4}-34H{t*64}Q{t*82}-10 {t*78} 0H{t*4}z", "#6b7782", k=5)
        q += yol(f"M{t*54}-318Q{t*112}-318 {t*136}-396L{t*172}-384Q{t*156}-268 {t*62}-250z", A, k=5) + yol(f"M{t*118}-346L{t*158}-326", c=G_, k=4) + el(t * 156, -402, 24, 25, "#6b7782", k=5)
    q += yol("M-66-324Q0-348 66-324L70-176Q0-158-70-176z", A, k=5) + dik(-36, -286, 72, 48, "#dfe6eb", 6, k=4) + el(-18, -262, 7, renk="#d63a2f", k=2) + el(2, -262, 7, renk="#58a05a", k=2) + dik(14, -274, 14, 24, "#4a7fb5", 2, k=2) + yol("M-70-188Q0-170 70-188", c=G_, k=5)
    d, u = grad("#5b7fa3", "#1a2836"); q += el(0, -386, 62, 60, A, k=5) + d + yol("M-44-394Q-42-428 0-428Q42-428 44-394Q42-354 0-352Q-42-354-44-394z", u, k=4) + yol("M-30-398Q-26-416-8-418", c="#fff", k=6, op=.8)
    return g(q, x, y, b)
def p16():
    w, h, yer = 760, 860, 720; q = random.Random(6); iz = lambda y: cizgi(60, y, w - 60, y, "#fff", 9) + cizgi(60, y, w - 60, y, "#c62828", 5, "22 14")
    a = duvar(w, h, "#e6edf0") + dik(0, yer, w, h - yer, "#b9b4aa", c="none", k=0) + cizgi(0, yer, w, yer, K, 5) + "".join(cizgi(x, yer, x + (x - 380) * .5, h, "#9a958b", 3) for x in range(40, 760, 114))
    a += pencere(60, 60, 200, 250, g(gok(200, 250, 180) + agac(100, 220, 170), 60, 60), "#ffffff") + pencere(500, 60, 200, 250, g(gok(200, 250, 180) + agac(70, 224, 150) + agac(150, 230, 120), 500, 60), "#ffffff")
    a += golge(380, yer + 40, 110, .3) + iz(yer - 22) + astronot(380, yer - 22, 1.05)
    d, u = grad("#c9ced2", "#8b9196"); b = dik(0, 0, w, h, "#07090f", c="none", k=0) + yildizlar(w, 560, 70, 3) + d + yol(f"M0 {yer-60}Q160 {yer-130} 330 {yer-70}T{w} {yer-90}V{yer+4}H0z", "#7b8186", k=3) + dik(0, yer, w, h - yer, u, c="none", k=0) + cizgi(0, yer, w, yer, K, 5)
    b += "".join(el(x, y, r, r * .26, "#7d8388", "#5b6166", 3) + yol(f"M{x-r*.8:.0f} {y+r*.14:.0f}Q{x} {y+r*.34:.0f} {x+r*.8:.0f} {y+r*.14:.0f}", c="#e6eaed", k=3) for x, y, r in ((110, 800, 70), (650, 770, 56), (560, 832, 40), (250, 756, 26))) + dunya(650, 120, 46, 25, 20, k=3)
    b += golge(380, yer + 40, 90, .35) + iz(yer - 132) + astronot(380, yer - 132, 1.05)
    return paneller([a, b], w, h)
R["P16"] = p16()
bas(__file__, R)
