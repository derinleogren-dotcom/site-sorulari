import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *; from svciz import _id
R = {}
KIR, YES, MAV = "#e53935", "#35a24a", "#2563d9"
Y7 = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#5cc8f5", "#1e3fa8", "#8e24aa"]
def tara(renk="#7d8894", zemin="#d5dade", ara=16, k=4, aci=45):
    i = _id(); return (f'<pattern id="{i}" width="{ara}" height="{ara}" patternUnits="userSpaceOnUse" patternTransform="rotate({aci})"><rect width="{ara}" height="{ara}" fill="{zemin}"/><line x1="0" y1="0" x2="0" y2="{ara}" stroke="{renk}" stroke-width="{k}"/></pattern>', f"url(#{i})")
def cark(x, y, rx, ry=None, renk=Y7, don=0, k=3, c=K):
    ry = ry or rx; n = len(renk); s = ""
    f = lambda a: (round(x + rx * math.cos(a), 1), round(y + ry * math.sin(a), 1))
    for i, r in enumerate(renk):
        a, b = (math.radians(don - 90 + 360 * j / n) for j in (i, i + 1)); p, q = f(a), f(b)
        s += yol(f"M{x} {y}L{p[0]} {p[1]}A{rx} {ry} 0 0 1 {q[0]} {q[1]}z", r, c, k)
    return s
def yay_(x, y, rx, ry, a1, a2, c="#5b6b7a", k=6):
    a, b = math.radians(a1), math.radians(a2); return yol(f"M{x+rx*math.cos(a):.1f} {y+ry*math.sin(a):.1f}A{rx} {ry} 0 0 1 {x+rx*math.cos(b):.1f} {y+ry*math.sin(b):.1f}", c=c, k=k)
def beyazdisk(x, y, rx, ry=None):
    ry = ry or rx; d, u = grad("#ffffff", "#f1efe6", "r")
    return d + el(x, y, rx, ry, u) + "".join(yay_(x, y, rx * t, ry * t, a, a + 70, "#e3dfd0", 3) for t, a in ((.82, 200), (.62, 20), (.42, 250), (.72, 80)))
def fener(x, y, renk, don=0, acik=False, b=1, ters=False):
    """(x,y) = cam ağzının ortası, +x yönüne bakar."""
    s = dik(-212, -23, 158, 46, renk, 9) + yol("M-58-23L-30-37H-4V37H-30L-58 23z", renk) + dik(-210, 6, 154, 15, "#000", 6, "none", 0, .14)
    s += cizgi(-198, -13, -70, -13, "#fff", 6, op=.5) + "".join(cizgi(-196 + i * 11, -20, -196 + i * 11, 20, "#000", 3, op=.3) for i in range(5)) + dik(-122, -30, 36, 11, "#39434e", 4, k=2.5)
    s += dik(-12, -40, 13, 80, "#aab4bc", 4) + el(3, 0, 9, 35, "#fffbe0" if acik else "#7e8a95")
    return g(s, x, y, b, don)
def spot(x, y, aci, renk, kirik=False, b=1, acik=False, ry=15):
    """(x,y) asma noktası; aci=0 düz aşağı; cam ortası yerel (0,150)."""
    s = dik(-14, -14, 28, 30, "#4a5560", 4) + yol("M-52 74V28Q-52 16-40 16H40Q52 16 52 28V74", c=K, k=13) + yol("M-52 74V28Q-52 16-40 16H40Q52 16 52 28V74", c="#8b98a4", k=7)
    s += g(yol("M-30 34Q-34 24-22 22H22Q34 24 30 34L48 144H-48z", renk) + yol("M10 24H22Q34 24 30 34L48 144H20z", "#000", "none", 0, .14) + cizgi(-20, 36, -33, 130, "#fff", 6, op=.5) + "".join(cizgi(-20, 40 + i * 11, 20, 40 + i * 11, "#000", 4, op=.35) for i in range(3)) + dik(-54, 138, 108, 14, "#4a5560", 4) + el(0, 153, 48, ry, "#fffbe0" if acik else ("#aebac4" if not kirik else "#d7e0e6")) + (yol("M4 150L-4 140L-1 127M4 150L22 142L30 131M4 150L26 156L42 152M4 150L10 164L4 178M4 150L-14 160L-22 174M4 150L-18 148L-46 156M-9 144L-26 134M15 158L28 170", c="#1f2933", k=2.6) + cokgen([(4, 150), (-18, 148), (-13, 159)], "#39434e", K, 1.5) + cokgen([(4, 150), (17, 144), (20, 154)], "#39434e", K, 1.5) if kirik else ""), 0, 0, 1, aci) + el(-52, 74, 9, renk="#39434e") + el(52, 74, 9, renk="#39434e")
    return g(s, x, y, b)
def spotcam(x, y, aci, b=1, dx=0):
    a = math.radians(aci); px, py = dx, 153; return (x + b * (px * math.cos(a) - py * math.sin(a)), y + b * (px * math.sin(a) + py * math.cos(a)))
def spotaci(x, y, tx, ty): return math.degrees(math.atan2(-(tx - x), ty - y))
def kalem(x, y, L=300, don=0, renk="#f5b82e", w=26):
    """Kurşun kalem: uç (0,0), gövde +x."""
    h = w / 2; return g(yol(f"M0 0L{w*1.5} {-h}V{h}z", "#f3d9b0") + yol(f"M0 0L{w*.5} {-h*.34}V{h*.34}z", "#2b2f36") + dik(w * 1.5, -h, L - w * 2.9, w, renk) + dik(w * 1.5, h * .3, L - w * 2.9, h * .7, "#000", 0, "none", 0, .13) + cizgi(w * 1.7, -h * .35, L - w * 1.6, -h * .35, "#fff", 4, op=.55) + dik(L - w * 1.4, -h, w * .6, w, "#b8c2ca") + dik(L - w * .8, -h, w * .8, w, "#ee8f94", 5), x, y, 1, don)
def keceli(x, y, renk, don=0, L=330, kapak=True):
    """Keçeli kalem: (0,0) uç/kapak ucu, gövde +x."""
    s = dik(105, -20, L - 105, 40, "#f4f6f7", 6) + dik(L - 34, -20, 34, 40, renk, 6) + dik(130, -20, 60, 40, renk, 0) + dik(105, 6, L - 107, 12, "#000", 4, "none", 0, .1)
    s += (dik(0, -23, 112, 46, renk, 9) + dik(30, -31, 84, 11, renk, 4) + cizgi(12, -9, 98, -9, "#fff", 6, op=.5)) if kapak else (yol("M105-17L48-10V10L105 17z", "#d5dce1") + yol("M48-8L22-4Q6 0 22 4L48 8z", renk))
    return g(s, x, y, 1, don)
def makas(x, y, don=0, b=1, renk="#e0562f", aci=16):
    s = ""
    for t in (1, -1):
        h = yol("M-14-13Q60-20 215 4L-6 13z", "#d5dde3") + cizgi(10, -3, 170, 1, "#fff", 4) + yol("M0-12C-50-16-70-2-96 14L-86 32C-60 14-30 14 0 12z", renk) + f'<g transform="rotate(-18 -140 40)">' + el(-140, 40, 62, 42, renk) + el(-140, 40, 40, 23, "ZEMIN") + '</g>'
        s += f'<g transform="rotate({-aci*t}) scale(1,{t})">{h}</g>'
    return g(s + el(0, 0, 11, renk="#8b98a4"), x, y, b, don)

# ---- P02 topaç
def topac(yuz, ry):
    d, u = grad("#e0a96d", "#a86c39", "x", "#d3965a")
    s = d + yol("M-200-250C-195-150-70-95-16-42L-7 0H7L16-42C70-95 195-150 200-250z", u) + yol("M-178-190C-120-160 120-160 178-190M-128-134C-80-112 80-112 128-134M-70-88C-40-76 40-76 70-88", c="#7d4a22", k=4) + yol("M-11-22L-5 6Q0 12 5 6L11-22z", "#aab4bc")
    s += yol(f"M-200-250V-272A200 {ry} 0 0 0 200-272V-250A200 {ry} 0 0 1-200-250z", "#b97b45")
    s += yuz(0, -272, 200, ry)
    return s + dik(-13, -340, 26, 66, "#c98b52", 6) + el(0, -340, 17, 9, "#e0a96d") + el(0, -273, 17, 6, "none", "#7d4a22", 2)
def p02(i):
    W, H = 800, 620; z = dik(0, 0, W, 300, "#dfeaf0" , c="none", k=0) + dik(0, 300, W, 320, "#d9c3a5", c="none", k=0) + cizgi(0, 300, W, 300, K, 2) + "".join(cizgi(400 + (j - 4) * 90, 300, 400 + (j - 4) * 210, 620, "#b89b76", 2) for j in range(9))
    if i == 1:
        return z + el(400, 556, 150, 22, "#000", "none", 0, .2) + g(topac(lambda x, y, a, b: beyazdisk(x, y, a, b), 92), 400, 550) + yay_(400, 278, 262, 135, 120, 215, k=8) + yay_(400, 278, 262, 135, -50, 40, k=8)
    a = 47.5; return z + el(420, 505, 250, 26, "#000", "none", 0, .2) + g(topac(lambda x, y, a, b: cark(x, y, a, b, k=2.5, don=20), 112), 185, 490, 1, a)
R["P02"] = paneller([p02(1), p02(2)], 800, 620)

# ---- P05
def p05():
    W, H = 1700, 820; hc, hu = tara("#c9d3e6", "#5a668a", 22, 3, 30); dc, du = tara("#77818c", "#cfd5da", 18, 5)
    s = dik(0, 0, W, H, "#2a3352", c="none", k=0) + cokgen([(0, 740), (1290, 740), (1700, 820), (0, 820)], "#1f263f", "none", 0)
    s += cokgen([(1290, 60), (1700, 0), (1700, 820), (1290, 740)], "#e9ecef") + cokgen([(1290, 708), (1700, 780), (1700, 820), (1290, 740)], "#b9c1c9", k=2)
    s += dik(70, 60, 26, 760, "#8a5f3c") + "".join(yol(f"M96 {y+160}L210 {y+116}", c="#6b4527", k=10) + dik(70, y + 90, 420, 24, "#a9744a", 4) for y in (160, 385, 610))
    hx, hy, ax, ay = 1500, 410, 62, 118; F = [(480, 150, KIR), (480, 385, YES), (480, 610, MAV)]
    bm = hc
    for (x, y, r) in F[:2]:
        t = math.atan2(hy - y, hx - x); nx, ny = -math.sin(t) * 42, math.cos(t) * 42
        bm += cokgen([(x + nx, y + ny), (x - nx, y - ny), (hx - 6, hy - ay), (hx - 6, hy + ay)], hu, "#e8eefb", 3, .62)
    s += bm + dc + el(hx, hy, ax, ay, du, K, 4)
    for i, (x, y, r) in enumerate(F):
        t = math.degrees(math.atan2(hy - y, hx - x)); yy = y - 150 * math.tan(math.radians(t)); s += dik(x - 178, yy, 56, y + 90 - yy, "#59636e", 4) + fener(x, y, r, t, i < 2, 1.25)
    return W, H, s
R["P05"] = p05()

# ---- P09
def p09():
    W, H = 1800, 700; s = dik(0, 0, W, H, "#c89c6e", c="none", k=0) + "".join(cizgi(0, y, W, y, "#a67c50", 3) for y in (140, 300, 455, 610)) + "".join(yol(f"M{x} {y}q80-16 170 0t190 4", c="#b58a5c", k=3) for x, y in ((60, 70), (700, 220), (1330, 60), (260, 380), (1100, 540), (30, 660), (1400, 390)))
    for i in range(3):
        x, y, r = 300 + 600 * i, 370, 262; s += el(x + 10, y + 14, r + 3, renk="#000", c="none", k=0, op=.2) + el(x, y, r + 8, renk="#cdb389") + cark(x, y, r, don=(0, 33, 0)[i])
        px, py = x, y
        if i == 1: px, py = x + 192, y - 62
        if i == 2:
            a1, a2 = math.radians(-90 + 360 * 4 / 7 - 1.5), math.radians(-90 + 360 + 1.5); rr = r + 16
            s += yol(f"M{x} {y}L{x+rr*math.cos(a1):.1f} {y+rr*math.sin(a1):.1f}A{rr} {rr} 0 0 1 {x+rr*math.cos(a2):.1f} {y+rr*math.sin(a2):.1f}z", "#17191d", "#000", 3) + yol(f"M{x-215} {y-60}Q{x-170} {y-160} {x-80} {y-205}", c="#4a4f57", k=5)
        s += el(px, py, 21, 17, "#3c2f22") + cizgi(px + 4, py + 6, px + 62, py - 100, "#000", 26, op=.16)
        s += g(yol("M-15 0V-168L0-212L15-168V0A15 9 0 0 1-15 0z", "#f5b82e") + yol("M-15-168L0-212L15-168Q8-176 0-168Q-8-176-15-168z", "#f3d9b0") + yol("M-5-197L0-212L5-197z", "#2b2f36") + cizgi(-5, -10, -5, -158, "#fff", 4, op=.55) + cizgi(6, -4, 6, -166, "#b9801a", 3), px, py, .84, 24)
    return W, H, s
R["P09"] = p09()

# ---- P11 CD
def p11(i):
    W, H = 840, 640; s = dik(0, 0, W, H, "#2c3042", c="none", k=0) + cokgen([(640, 40), (840, 0), (840, 640), (640, 545)], "#e4e8ec")
    s += dik(0, 545, W, 95, "#6d5442", c="none", k=0) + cizgi(0, 545, W, 545, K, 3) + cokgen([(640, 40), (840, 0), (840, 600), (640, 545)], "#e4e8ec")
    cx, cy = 150, 380; lx, ly = 400, 500; t = math.degrees(math.atan2(cy + 25 - ly, cx - lx))
    s += golge(150, 566, 95, .3) + yol(f"M96 568L112 540H190L206 568z", "#59636e") + dik(140, 478, 22, 66, "#59636e", 3)
    b = "#ffffff" if i == 1 else KIR
    s += cokgen([(lx - 12, ly - 38), (lx + 8, ly + 34), (cx + 20, cy + 122), (cx + 20, cy - 118)], b, "none", 0, .45 if i == 1 else .6)
    dd, du = grad("#f7f9fb", "#aeb9c3", "x", "#d9e0e6")
    s += dd + el(cx - 7, cy, 74, 132, "#7f8b96") + el(cx, cy, 74, 132, du) + el(cx, cy, 58, 104, "none", "#ffffff", 2) + el(cx, cy, 42, 76, "none", "#98a4af", 2) + el(cx, cy, 22, 40, "#e9eef2") + el(cx, cy, 10, 18, "#2c3042")
    sx = 742; r = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#2f6fe0", "#8e24aa"]
    kay = cx + 30, cy - 45
    if i == 1:
        for j, c in enumerate(r):
            y1, y2 = 90 + 46 * j, 90 + 46 * (j + 1); s += cokgen([kay, (sx - 70, y1 + 12 - 6), (sx - 70, y2 + 12 - 6)], c, "none", 0, .5) + cokgen([(sx - 70, y1 + 12), (sx + 68, y1 - 14), (sx + 68, y2 - 14), (sx - 70, y2 + 12)], c, "none", 0)
        s += cokgen([(sx - 70, 102), (sx + 68, 76), (sx + 68, 352), (sx - 70, 378)], "none", K, 3)
        b = "#ffffff"
    else:
        s += cokgen([kay, (sx - 34, 180), (sx - 34, 288)], KIR, "none", 0, .5) + el(sx, 232, 48, 70, KIR); b = KIR
    s += dik(lx + 70, ly + 32, 90, 36, "#59636e", 4) + golge(lx + 115, 570, 90, .3) + fener(lx, ly, "#f4f6f8" if i == 1 else KIR, t, True, 1.0)
    return s
R["P11"] = paneller([p11(1), p11(2)], 840, 640)

# ---- P12 ip
def p12():
    W, H = 1800, 700; s = dik(0, 0, W, H, "#cfe0e6", c="none", k=0); y0, h = 350, 62; X = 760; i = _id()
    n = 7
    for j, c in enumerate(Y7):
        ys = y0 - 48 + 16 * j; ye = 60 + 580 * j / 6; m = (ys + ye) / 2; sg = 1 if j % 2 else -1
        d = f"M{X-60} {ys}C{X+140} {ys} {X+230} {ye+(ys-ye)*.15-14*sg:.0f} {X+430} {ye:.0f}S{X+700} {ye+26*sg:.0f} {X+980} {ye-8*sg:.0f}"
        s += yol(d, c=K, k=30) + yol(d, c=c, k=24) + yol(d, c="#ffffff", k=22, op=.28, ek='stroke-dasharray="3 17"').replace('stroke-linecap="round"', 'stroke-linecap="butt"')
        ex, ey = X + 980, ye - 8 * sg; s += "".join(yol(f"M{ex} {ey+t*3:.0f}q18 {t*2} 34 {t*8}", c=c, k=5) for t in (-2, -1, 0, 1, 2))
    p = f"M70 {y0-h}H{X-60}C{X} {y0-h} {X+30} {y0-52} {X+52} {y0-40}Q{X+10} {y0} {X+52} {y0+40}C{X+30} {y0+52} {X} {y0+h} {X-60} {y0+h}H70Q40 {y0} 70 {y0-h}z"
    dd, du = grad("#ffffff", "#d9dde0", "y", "#ffffff")
    s += golge(400, y0 + 90, 380, .1) + dd + yol(p, du, k=5) + f'<clipPath id="{i}"><path d="{p}"/></clipPath><g clip-path="url(#{i})">' + "".join(yol(f"M{x} {y0+h+4}C{x+20} {y0+20} {x+56} {y0-14} {x+84} {y0-h-4}", c="#7f8b96", k=4) + yol(f"M{x+30} {y0+h}C{x+48} {y0+24} {x+78} {y0-8} {x+104} {y0-h}", c="#c9d0d5", k=3) for x in range(-40, 860, 58)) + '</g>'
    s += dik(96, y0 - h - 12, 40, 2 * h + 24, "#8b98a4", 8) + dik(X - 92, y0 - h - 10, 34, 2 * h + 20, "#8b98a4", 8) + cizgi(108, y0 - 50, 108, y0 + 50, "#fff", 6, op=.5) + cizgi(X - 82, y0 - 50, X - 82, y0 + 50, "#fff", 6, op=.5)
    return W, H, s
R["P12"] = p12()

# ---- P18 tablet + büyüteç
def p18():
    W, H = 1700, 900; s = dik(0, 0, W, H, "#dcb98c", c="none", k=0) + "".join(yol(f"M0 {y}Q420 {y-22} 860 {y}T1700 {y-6}", c="#c79f6e", k=3) for y in range(60, 900, 105))
    s += dik(136, 86, 1190, 760, "#000", 50, "none", 0, .18) + dik(120, 66, 1190, 760, "#39434e", 50, k=5) + dik(180, 122, 1070, 648, "#ffffff", 8) + el(150, 446, 9, renk="#1f2933") + cizgi(1308, 200, 1308, 270, "#1f2933", 8)
    x, y, r = 850, 446, 285; i = _id()
    lens = dik(x - r, y - r, 2 * r, 2 * r, "#f2f4f6", c="none", k=0); w, h, a = 27, 84, 8
    for sut in range(-9, 9):
        for sat in range(-4, 4):
            q = [KIR, "#2fb84a", "#2b62f0"][sut % 3]; gx = x + sut * (w + a) + (sut // 3) * 14 + 22; gy = y + sat * (h + 20) + 10; lens += dik(round(gx, 1), gy, w, h, q, 5, "none", 0)
    d = 45; hx = x + r * math.cos(math.radians(d)); hy = y + r * math.sin(math.radians(d))
    s += g(dik(6, -26, 400, 52, "#000", 22, "none", 0, .18), hx + 10, hy + 22, 1, 31) + g(dik(0, -20, 50, 40, "#aab4bc", 4) + dik(44, -30, 380, 60, "#8a4f2e", 26, k=4) + cizgi(75, -13, 390, -13, "#fff", 7, op=.35), hx, hy, 1, 31)
    s += el(x + 12, y + 18, r + 10, renk="none", c="#000", k=24, op=.14) + f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{i})">{lens}</g>' + el(x, y, r, renk="none", c=K, k=30) + el(x, y, r, renk="none", c="#aab4bc", k=20) + yay_(x, y, r - 28, r - 28, 195, 245, "#ffffff", 9)
    return W, H, s
R["P18"] = p18()

# ---- P19 optik
def p19():
    W, H = 1850, 820; m = 700; s = dik(0, 0, W, H, "#1f2740", c="none", k=0) + dik(0, m, W, H - m, "#4a5570", c="none", k=0) + dik(0, m, W, 12, "#fff", c="none", k=0, op=.2)
    cy = 350; A, B = (534, 368), (640, cy)
    t = math.radians(30); lx, ly = A[0] - 270 * math.cos(t), A[1] + 270 * math.sin(t)
    # ayaklar
    s += dik(1010, 575, 20, 116, "#7b8791", 3) + dik(945, 684, 150, 20, "#59636e", 5) + dik(584, 440, 20, 250, "#7b8791", 3) + dik(524, 684, 140, 20, "#59636e", 5) + dik(520, 428, 150, 16, "#59636e", 4) + dik(205, 540, 18, 150, "#7b8791", 3) + dik(144, 684, 140, 20, "#59636e", 5)
    s += cokgen([(1600, 110), (1760, 70), (1760, 700), (1600, 640)], "#a9b2c0") + dik(1672, 660, 20, 40, "#7b8791") + dik(1610, 690, 150, 18, "#59636e", 5)
    F = (1680, cy); lens = 1020; hh = 175
    pr = cokgen([(594, 262), (694, 430), (494, 430)], "#cfe6f4", "#eaf5fb", 5, .55)
    s += pr
    r = ["#ff3b30", "#ff9500", "#ffe100", "#35c94a", "#45c6ff", "#3557ff", "#b14cff"]
    for j, c in enumerate(r):
        y1 = cy - 4 + (j - 3) * 3.2; y2 = cy + (j - 3) * hh / 3.5
        s += cokgen([A, (B[0] + (j - 3) * 2, y1 - 1.8), (B[0] + (j - 3) * 2, y1 + 1.8)], c, "none", 0, .8)
        s += cokgen([(B[0] + (j - 3) * 2, y1 - 1.6), (B[0] + (j - 3) * 2, y1 + 1.6), (lens, y2 + 13), (lens, y2 - 13)], c, "none", 0) + cokgen([(lens, y2 - 13), (lens, y2 + 13), (F[0], F[1] + 3), (F[0], F[1] - 3)], c, "none", 0)
    s += cokgen([(lx + 4, ly - 9), (lx + 13, ly + 6), (A[0] + 4, A[1] + 4), (A[0] - 1, A[1] - 6)], "#ffffff", "none", 0)
    s += f'<path d="M{lens} {cy-222}C{lens+66} {cy-110} {lens+66} {cy+110} {lens} {cy+222}C{lens-66} {cy+110} {lens-66} {cy-110} {lens} {cy-222}z" fill="#d6ecf8" fill-opacity=".3" stroke="#eaf5fb" stroke-width="5"/>' + yol(f"M{lens-28} {cy-130}Q{lens-42} {cy-60} {lens-43} {cy}", c="#fff", k=6, op=.7) + dik(lens - 24, cy + 214, 48, 20, "#59636e", 4)
    s += el(F[0], F[1], 34, 38, "#fff", "none", 0, .35) + el(F[0], F[1], 17, 20, "#ffffff", "none", 0) + fener(lx, ly, "#eef1f4", -30, True, .95)
    return W, H, s
R["P19"] = p19()

# ---- P22 çark yapımı
def p22():
    w, h = 440, 540; Z = ["#e6f0e4", "#fdf0dc", "#e3ecf5", "#f3e6ee"]; k = lambda i, t: dik(0, 0, w, h, Z[i], c="none", k=0) + isaret(t, 50, 52, b=30)
    a = k(0, "daire") + dik(0, 440, w, 100, "#c8d8c2", c="none", k=0) + golge(220, 492, 90) + g(kalem(0, 0, 250), 220, 490, 1, -90) + beyazdisk(220, 330, 170, 58) + dik(207, 240, 26, 88, "#f5b82e") + dik(207, 240, 26, 14, "#b8c2ca") + dik(207, 220, 26, 22, "#ee8f94", 5) + el(220, 330, 15, 6, "none", "#8d7a4a", 3) + yay_(220, 330, 200, 92, 115, 200, k=7) + yay_(220, 330, 200, 92, -60, 30, k=7)
    b = k(1, "yildiz") + yol("M62 118L392 106L402 446L48 456z", "#000", "none", 0, .1, 'transform="translate(8,10)"') + yol("M62 118L392 106L402 446L48 456z", "#fbfaf6") + el(222, 282, 140, renk="#ffffff", c="#8b98a4", k=3, ek='stroke-dasharray="11 9"')
    a0 = 45; pt = lambda q, r=140: (222 + r * math.cos(math.radians(q)), 282 + r * math.sin(math.radians(q))); p = [pt(q) for q in (138, 98)]
    # kesilmiş yay (sağ üst taraf açık), makas kesim ucunda
    b += yol(f"M{p[0][0]:.1f} {p[0][1]:.1f}A140 140 0 0 0 {p[1][0]:.1f} {p[1][1]:.1f}", c="#6d5a3c", k=9) + yol(f"M48 456L{p[0][0]:.1f} {p[0][1]:.1f}", c="#6d5a3c", k=9)
    b += g(makas(0, 0, 0, .72, aci=13).replace("ZEMIN", "#fbfaf6"), p[1][0], p[1][1], 1, -12)
    c = k(2, "kare") + el(228, 310, 172, renk="#000", c="none", k=0, op=.14) + el(220, 298, 174, renk="#cdb389") + cark(220, 298, 168) + el(220, 298, 17, 14, "#3c2f22") + g(yol("M-14 0V-190H14V0A14 8 0 0 1-14 0z", "#f5b82e") + cizgi(-4, -8, -4, -184, "#fff", 4, op=.55) + dik(-14, -206, 28, 18, "#b8c2ca") + dik(-14, -230, 28, 26, "#ee8f94", 6), 220, 298, 1, 28)
    kk = Y7[:4] + ["#ffffff"] * 3
    d = k(3, "ucgen") + el(218, 302, 174, renk="#000", c="none", k=0, op=.14) + el(210, 292, 174, renk="#cdb389") + cark(210, 292, 168, renk=kk) + keceli(206, 396, Y7[3], 32, 225, False)
    return paneller([a, b, c, d], w, h)
R["P22"] = p22()

# ---- P24 pencere
def p24(i):
    W, H = 840, 640; ic, zem = ("#f6eedd", "#d2a877") if i == 1 else ("#75788a", "#5b5360")
    s = dik(0, 0, W, H, ic, c="none", k=0) + dik(0, 540, W, 100, zem, c="none", k=0) + cizgi(0, 540, W, 540, K, 3) + dik(210, 518, W, 22, "#ffffff" if i == 1 else "#8e90a0", k=2)
    d, u = grad("#7cc3ee", "#dff1fb"); s += d + dik(0, 0, 150, 440, u, c="none", k=0) + dik(0, 440, 150, 200, "#86b765", c="none", k=0) + gunes(64, 78, 36)
    s += dik(150, -5, 56, 85, "#c98d6b") + dik(150, 372, 56, 280, "#c98d6b") + "".join(cizgi(150, y, 206, y, "#a56e4f", 3) for y in list(range(400, 640, 28)) + [24, 52]) + dik(166, 80, 14, 292, "#d7eefa", c="#5d8aa5", k=3, op=.8) + dik(160, 78, 26, 14, "#fff") + dik(160, 360, 26, 14, "#fff")
    s += dik(150, 370, 250, 22, "#fbfaf6" if i == 1 else "#a3a5b3", 4) + yol("M206 440L330 392", c="#8a5f3c" , k=12)
    bx, by = 340, 370
    kagit = cokgen([(500, 566), (790, 566), (825, 618), (525, 618)], "#ffffff" if i == 1 else "#b9bbc8")
    if i == 1:
        s += cokgen([(90, 116), (112, 86), (bx + 54, 232), (bx - 58, 252)], "#fff3a8", "none", 0, .75)
    s += kagit + bardak(bx, by, 124, 168, .82)
    if i == 1:
        P = [(bx + 54, 250), (bx + 46, 342)]; r = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#2f6fe0", "#8e24aa"]
        for j, c in enumerate(r):
            a = lambda q: (P[0][0] + (P[1][0] - P[0][0]) * q, P[0][1] + (P[1][1] - P[0][1]) * q); q0, q1 = 1 - j / 6, 1 - (j + 1) / 6
            x0, x1 = 575 + j * 28, 575 + (j + 1) * 28
            s += cokgen([a(q0), a(q1), (x1 + 6, 592), (x0 + 6, 592)], c, "none", 0, .2) + cokgen([(x0, 576), (x1, 576), (x1 + 14, 608), (x0 + 14, 608)], c, "none", 0)
    else:
        s += dik(196, 40, 130, 14, "#8a5f3c", 6) + el(330, 47, 13, renk="#8a5f3c") + yol("M206 54H292C286 160 300 260 290 366H210C216 260 204 160 206 54z", "#2d2546") + "".join(yol(f"M{x} 58C{x-6} 160 {x+7} 260 {x+1} 362", c="#191430" if j % 2 else "#4a3f6d", k=5) for j, x in enumerate((222, 238, 254, 270)))
    return s
R["P24"] = paneller([p24(1), p24(2)], 840, 640)

# ---- P27 ipli çark
def p27(i):
    W, H = 580, 520; s = dik(0, 0, W, H, "#e4eef4", c="none", k=0); x, y = 290, 262; rx, ry = 150, 196
    def ip(x1, x2, sap):
        a = f"M{x1} {y-9}C{(x1+x2)/2} {y-15} {(x1+x2)/2} {y-3} {x2} {y}M{x1} {y+9}C{(x1+x2)/2} {y+15} {(x1+x2)/2} {y+3} {x2} {y}"
        if i == 2: 
            n = 6; L = (x2 - x1) / n; a = f"M{x1} {y}" + "".join(f"q{L/2} -13 {L} 0" for _ in range(n)) + f"M{x1} {y}" + "".join(f"q{L/2} 13 {L} 0" for _ in range(n))
        return yol(a, c="#7a4b2a", k=5) + (dik(sap - 17, y - 48, 34, 96, "#c98b52", 15) + cizgi(sap - 6, y - 32, sap - 6, y + 32, "#fff", 5, op=.45))
    s += ip(x + 60, 520, 535)
    s += el(x + 9, y, rx + 2, ry + 2, "#b59a6d") + (beyazdisk(x, y, rx, ry) if i == 2 else cark(x, y, rx, ry))
    s += el(x, y - 14, 7, 9, "#3c2f22", k=2) + el(x, y + 14, 7, 9, "#3c2f22", k=2)
    if i == 2: s += yol(f"M{x} {y-14}Q{x-22} {y-10} {x-34} {y}M{x} {y+14}Q{x-22} {y+10} {x-34} {y}", c="#7a4b2a", k=5) + ip(x - 34, 60, 45)
    else: s += yol(f"M{x} {y-14}C{x-100} {y-16} 160 {y-6} 60 {y}M{x} {y+14}C{x-100} {y+16} 160 {y+6} 60 {y}", c="#7a4b2a", k=5) + ip(60, 60, 45)
    if i == 2: s += yay_(x, y, rx + 34, ry + 34, 285, 335, k=8) + yay_(x, y, rx + 34, ry + 34, 105, 155, k=8) + yay_(x, y, rx + 58, ry + 44, 292, 328, k=6) + yay_(x, y, rx + 58, ry + 44, 112, 148, k=6)
    return s
R["P27"] = paneller([p27(1), p27(2), p27(3)], 580, 520)

# ---- P29 kukla sahnesi
def p29(i):
    W, H = 580, 600; f = 430; s = dik(0, 0, W, H, "#2a2f45", c="none", k=0) + cokgen([(60, f), (520, f), (580, 600), (0, 600)], "#7b5a43") + "".join(cizgi(290 + (j - 3) * 66, f, 290 + (j - 3) * 86, 600, "#5e4331", 2) for j in range(7))
    s += dik(0, 40, W, 16, "#59636e", 4)
    X = [120, 290, 460]; cy = 515; T = {1: X, 2: [290] * 3, 3: [170, 170, 460]}[i]; sc = .72; D, u = "", ""
    for t in sorted(set(T)): D += el(t, cy, 68, 32, "#c9ced4", "#eef1f4", 3)
    s += D
    for x, t in zip(X, T):
        a = spotaci(x, 62, t, cy); p, q = spotcam(x, 62, a, sc, -46), spotcam(x, 62, a, sc, 46)
        s += cizgi(*p, t - 68, cy, "#f4f1dc", 3) + cizgi(*q, t + 68, cy, "#f4f1dc", 3)
    for x, t, r in zip(X, T, (KIR, YES, MAV)): s += spot(x, 62, spotaci(x, 62, t, cy), r, False, sc, True)
    for m in (0, 1):
        p = yol("M0 0H46C40 150 54 300 26 460Q34 540 30 600H0z", "#7a2436") + yol("M16 0C12 200 22 380 10 600M32 0C28 160 38 300 20 460", c="#511524", k=4); s += p if m == 0 else ayna(p, W / 2)
    return s + dik(0, -4, W, 34, "#7a2436") + "".join(yol(f"M{x} 28q36 26 72 0", "#8e2c40") for x in range(2, 578, 72))
R["P29"] = paneller([p29(1), p29(2), p29(3)], 580, 600)

# ---- P31 gece sokağı
def p31():
    W, H = 1800, 860; g0 = 700; d, u = grad("#141a36", "#2c3763"); s = d + dik(0, 0, W, H, u, c="none", k=0) + yildizlar(W, 230, 45, 4)
    for x, w, h, c in ((0, 250, 420, "#1d2545"), (250, 210, 330, "#232c50"), (460, 270, 470, "#1d2545"), (730, 180, 360, "#232c50"), (910, 290, 440, "#1b2342"), (1200, 240, 350, "#232c50"), (1440, 360, 460, "#1d2545")):
        s += dik(x, g0 - h, w, h, c, c="#0f1430", k=3) + "".join(dik(x + 28 + a * 66, g0 - h + 36 + b * 86, 34, 48, "#10162f", 2, "#0c1128", 2) for a in range(int((w - 30) // 66)) for b in range(int((h - 60) // 86)))
    s += dik(0, g0, W, 44, "#5d6478", c=K) + dik(0, g0 + 44, W, H, "#343a4c", c="none", k=0) + "".join(dik(x, g0 + 100, 110, 12, "#8d93a5", c="none", k=0) for x in range(40, 1800, 230))
    def hale(x, y, r, c, n=5): return "".join(el(x, y, r * (1 - q / n), renk=c, c="none", k=0, op=.10) for q in range(n))
    # sokak lambası
    x = 225; s += cokgen([(x + 52, 232), (x + 98, 232), (x + 210, g0 + 6), (x - 60, g0 + 6)], "#ffffff", "none", 0, .28) + hale(x + 75, 232, 120, "#ffffff") + el(x + 75, g0 + 14, 140, 18, "#fff", "none", 0, .35)
    s += dik(x - 9, 200, 18, g0 - 180, "#7b8791") + dik(x - 22, g0 - 20, 44, 40, "#59636e", 4) + yol(f"M{x} 204Q{x} 178 {x+70} 184", c=K, k=20) + yol(f"M{x} 204Q{x} 178 {x+70} 184", c="#7b8791", k=13) + yol(f"M{x+36} 214Q{x+44} 178 {x+75} 178Q{x+108} 178 {x+114} 214z", "#59636e") + yol(f"M{x+42} 215Q{x+75} 252 {x+108} 215z", "#ffffff")
    # trafik ışığı
    x = 675; s += hale(x, 312, 130, "#ff3b30") + dik(x - 9, 520, 18, g0 - 500, "#7b8791") + dik(x - 60, 250, 120, 284, "#262d38", 18, k=4, c="#8b98a4") + el(x, 312, 37, renk="#ff3b30", c="#ffb3ad") + el(x - 11, 300, 9, 7, "#fff", "none", 0, .7) + el(x, 392, 37, renk="#4a4636", c="#59606b") + el(x, 472, 37, renk="#2f4238", c="#59606b") + "".join(yol(f"M{x-44} {y-14}Q{x} {y-66} {x+44} {y-14}", c="#59606b", k=7) for y in (312, 392, 472)) + dik(x - 34, g0 - 4, 68, 24, "#59636e", 4)
    # haç
    x = 1125; y = 372; s += dik(x - 9, 460, 18, g0 - 440, "#7b8791") + dik(x - 34, g0 - 4, 68, 24, "#59636e", 4) + hale(x, y, 190, "#2ee56b")
    p = lambda a, b: f"M{x-a} {y-b}H{x+a}V{y-a}H{x+b}V{y+a}H{x+a}V{y+b}H{x-a}V{y+a}H{x-b}V{y-a}H{x-a}z"
    s += yol(p(44, 120), "#0f5a2c", "#d6f7e0", 4) + yol(p(30, 106), "#2ee56b", "none", 0) + yol(p(12, 88), "none", "#d8ffe4", 5)
    # ambulans
    x = 1560; b = g0 + 22; s += hale(x + 30, b - 262, 140, "#2f7bff") + el(x, b + 34, 205, 16, "#000", "none", 0, .35)
    s += yol(f"M{x-190} {b}V{b-225}Q{x-190} {b-240} {x-174} {b-240}H{x+62}Q{x+80} {b-240} {x+92} {b-222}L{x+136} {b-140}L{x+178} {b-118}Q{x+194} {b-110} {x+194} {b-90}V{b}z", "#e8ecf1", k=4) + yol(f"M{x+42} {b-206}H{x+68}Q{x+78} {b-206} {x+84} {b-196}L{x+112} {b-140}H{x+42}z", "#5d7389") + dik(x - 188, b - 104, 380, 26, "#c0563f", c="none", k=0) + cizgi(x + 26, b - 236, x + 26, b, K, 3) + cizgi(x - 76, b - 236, x - 76, b, K, 2)
    s += yol(f"M{x-150} {b-172}h20v-20h22v20h20v22h-20v20h-22v-20h-20z", "#c0563f", k=2) + dik(x + 168, b - 74, 24, 24, "#aeb6bf", 5) + dik(x - 196, b - 22, 394, 20, "#59636e", 6) + cizgi(x + 40, b - 118, x + 60, b - 118, K, 5)
    for wx in (x - 112, x + 112): s += el(wx, b - 2, 42, renk="#1f2530") + el(wx, b - 2, 20, renk="#aab4bc")
    s += dik(x + 2, b - 252, 58, 12, "#59636e", 3) + yol(f"M{x+8} {b-252}V{b-268}Q{x+8} {b-286} {x+31} {b-286}Q{x+54} {b-286} {x+54} {b-268}V{b-252}z", "#2f7bff", "#cfe0ff") + cizgi(x + 20, b - 272, x + 20, b - 258, "#fff", 5, op=.8)
    for t, X in (("yildiz", 225), ("ucgen", 675), ("daire", 1125), ("kare", 1575)): s += isaret(t, X, 82, b=36, renk="#ffd54a")
    return W, H, s
R["P31"] = p31()

# ---- P32 döner platform (üstten)
def p32(i):
    W, H = 800, 680; r = random.Random(7); s = dik(0, 0, W, H, "#9cc77c", c="none", k=0) + "".join(yol(f"M{r.randint(0,800)} {r.randint(0,680)}q5-14 10 0q5-14 10 0", c="#7fae60", k=3) for _ in range(70))
    s += el(400, 340, 322, renk="#d8b98a", c="#a98a5c") + "".join(el(400 + r.uniform(262, 308) * math.cos(a), 340 + r.uniform(262, 308) * math.sin(a), 3, renk="#b7966a", c="none", k=0) for a in [r.uniform(0, 6.28) for _ in range(90)])
    for bx, by, br in ((60, 70, 62), (742, 622, 66), (735, 60, 50)): s += el(bx + 6, by + 8, br, renk="#000", c="none", k=0, op=.15) + "".join(el(bx + br * .5 * math.cos(a), by + br * .5 * math.sin(a), br * .55, renk="#5b9a4b", c="#3f7434", k=3) for a in (0, 1.26, 2.5, 3.8, 5)) + el(bx, by, br * .6, renk="#6bab59", c="none", k=0)
    x, y, q = 400, 340, 240; s += el(x + 8, y + 12, q + 8, renk="#000", c="none", k=0, op=.22) + el(x, y, q + 10, renk="#8b98a4", k=4)
    if i == 1:
        s += cark(x, y, q, renk=[KIR, YES, MAV] * 2, k=4)
        for j in range(6):
            a = math.radians(-60 + 60 * j); s += cizgi(x + 34 * math.cos(a), y + 34 * math.sin(a), x + 222 * math.cos(a), y + 222 * math.sin(a), K, 16) + cizgi(x + 34 * math.cos(a), y + 34 * math.sin(a), x + 222 * math.cos(a), y + 222 * math.sin(a), "#f0c33c", 9) + el(x + 222 * math.cos(a), y + 222 * math.sin(a), 13, renk="#f0c33c")
    else:
        s += beyazdisk(x, y, q) + "".join(yay_(x, y, q + t, q + t, a, a + 48, "#5b6b7a", 8) for t, a in ((34, 20), (34, 140), (34, 260), (58, 28), (58, 148), (58, 268)))
    return s + el(x, y, 36, renk="#59636e") + el(x, y, 20, renk="#aab4bc")
R["P32"] = paneller([p32(1), p32(2)], 800, 680)

# ---- P36 perde + tavan
def p36():
    W, H = 1700, 900; dc, du = tara("#77818c", "#cfd5da", 18, 5); s = dc + dik(0, 0, W, H, "#33393a", c="none", k=0) + dik(0, 780, W, 120, "#4d4a45", c="none", k=0) + cizgi(0, 780, W, 780, K, 3)
    s += cokgen([(0, 0), (W, 0), (W, 70), (0, 150)], "#8d9596") + cizgi(0, 150, W, 70, K, 3)
    s += dik(660, 250, 420, 250, "#2c5a49", 6, "#8a5f3c", 14, .45) + dik(700, 508, 330, 12, "#8a5f3c", 3, op=.6)
    # perde
    s += cizgi(1450, 640, 1370, 840, "#8b98a4", 12) + cizgi(1450, 640, 1540, 840, "#8b98a4", 12) + cizgi(1450, 640, 1450, 850, "#8b98a4", 12) + cokgen([(1290, 215), (1610, 175), (1610, 700), (1290, 640)], "#f2f4f5", k=5) + yol("M1280 217L1620 172", c="#59636e", k=18)
    # ayak
    sx = 480; s += dik(sx - 10, 210, 20, 620, "#8b98a4") + yol(f"M{sx-120} 850L{sx} 790L{sx+120} 850", c=K, k=22) + yol(f"M{sx-120} 850L{sx} 790L{sx+120} 850", c="#59636e", k=15)
    hx, hy, ax, ay = 1440, 432, 88, 112
    F = [(760, 300, KIR), (760, 500, YES)]
    for x, y, c in F:
        t = math.atan2(hy - y, hx - x); nx, ny = -math.sin(t) * 40, math.cos(t) * 40
        s += cokgen([(x + nx, y + ny), (x - nx, y - ny), (hx, hy - ay), (hx, hy + ay)], "#fff", "none", 0, .07) + cizgi(x - nx, y - ny, hx, hy - ay, "#f4f1dc", 3) + cizgi(x + nx, y + ny, hx, hy + ay, "#f4f1dc", 3)
    bx, by, tx, ty = 265, 520, 205, 82; t = math.atan2(ty - by, tx - bx); nx, ny = -math.sin(t) * 40, math.cos(t) * 40
    s += cokgen([(bx + nx, by + ny), (bx - nx, by - ny), (tx - 120, ty), (tx + 120, ty)], "#fff", "none", 0, .07) + cizgi(bx - nx, by - ny, tx - 120, ty, "#f4f1dc", 3) + cizgi(bx + nx, by + ny, tx + 120, ty, "#f4f1dc", 3)
    s += el(tx, ty, 120, 42, du, K, 4) + el(hx, hy, ax, ay, du, K, 4)
    for x, y, c in F:
        t = math.degrees(math.atan2(hy - y, hx - x)); yy = y - 150 * math.tan(math.radians(t)); s += dik(sx, yy - 9, 110, 18, "#59636e", 4) + fener(x, y, c, t, True, 1.15) + dik(sx - 20, yy - 24, 40, 48, "#39434e", 6)
    s += dik(290, 661, 190, 18, "#59636e", 4) + dik(sx - 20, 646, 40, 48, "#39434e", 6) + fener(bx, by, MAV, math.degrees(math.atan2(ty - by, tx - bx)), True, 1.15)
    return W, H, s
R["P36"] = p36()

# ---- P38 malzemeler üstten
def p38():
    W, H = 1700, 880; z = "#dfe6ea"; s = dik(0, 0, W, H, z, c="none", k=0) + dik(40, 40, 1620, 800, "#86b7a4", 26, k=4) + "".join(cizgi(x, 60, x, 820, "#9cc7b6", 2) for x in range(120, 1660, 80)) + "".join(cizgi(60, y, 1640, y, "#9cc7b6", 2) for y in range(120, 840, 80))
    x, y, r = 370, 440, 285; s += el(x + 10, y + 14, r, renk="#000", c="none", k=0, op=.18) + el(x, y, r, renk="#fdfdfb", k=4) + "".join(cizgi(x, y, round(x + r * math.cos(a)), round(y + r * math.sin(a)), "#8b98a4", 4) for a in (math.pi / 3 * j - math.pi / 2 for j in range(6))) + el(x, y, 5, renk="#6b7782", c="none", k=0)
    for j, c in enumerate((KIR, YES, MAV)): s += g(dik(4, -10, 324, 40, "#000", 10, "none", 0, .15), 740, 150 + 82 * j) + keceli(740, 150 + 82 * j, c)
    s += kalem(740, 440, 380, 0)
    s += makas(960, 660, 6, 1.15).replace("ZEMIN", "#86b7a4")
    d = "M1250 690C1290 560 1370 560 1390 650S1330 780 1290 720S1400 560 1470 610S1520 760 1610 690"; s += yol(d, c="#7d5a34", k=15) + yol(d, c="#e2c08a", k=9) + yol(d, c="#a97f4b", k=9, ek='stroke-dasharray="2 12"').replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    x, y = 1400, 320; s += el(x + 9, y + 13, 166, renk="#000", c="none", k=0, op=.18) + dik(x - 20, y - 206, 40, 50, "#8b98a4", 5) + dik(x - 34, y - 224, 68, 28, "#59636e", 7) + g(dik(-15, -198, 30, 34, "#59636e", 6), x, y, 1, 42) + el(x, y, 166, renk="#aab4bc", k=4) + el(x, y, 138, renk="#ffffff") + "".join(cizgi(x + 126 * math.cos(a), y + 126 * math.sin(a), x + (104 if j % 5 == 0 else 116) * math.cos(a), y + (104 if j % 5 == 0 else 116) * math.sin(a), K, 5 if j % 5 == 0 else 2) for j, a in ((j, j * math.pi / 30) for j in range(60))) + cizgi(x, y + 24, x, y - 96, "#d63a2f", 6) + el(x, y, 11, renk="#39434e")
    return W, H, s
R["P38"] = p38()

# ---- P42 sahne
def p42():
    W, H = 1800, 860; s = dik(0, 0, W, H, "#e9e4da", c="none", k=0) + "".join(yol(f"M{x} 90C{x-8} 300 {x+10} 480 {x} 640", c="#cfc7b8", k=4) for x in range(150, 1700, 62))
    s += cokgen([(110, 640), (1690, 640), (1800, 790), (0, 790)], "#c08a57") + "".join(cizgi(900 + (j - 7) * 112, 640, 900 + (j - 7) * 130, 790, "#9c6b3f", 3) for j in range(15)) + dik(0, 790, W, 70, "#7d5232") + cizgi(0, 812, W, 812, "#5e3b22", 3)
    for m in (0, 1):
        p = yol("M0 0H118C106 230 130 430 84 790H0z", "#4b3f78") + "".join(yol(f"M{x} 60C{x-10} 300 {x+12} 520 {x-12} 786", c="#352b5a", k=5) for x in (24, 52, 82)); s += p if m == 0 else ayna(p, W / 2)
    s += dik(0, 0, W, 44, "#352b5a") + dik(0, 74, W, 22, "#59636e", 5) + "".join(cizgi(x, 44, x, 74, "#59636e", 9) for x in (90, 360, 720, 1080, 1440, 1710))
    for i, c in enumerate((KIR, YES, MAV, KIR, YES)): s += spot(180 + 360 * i, 106, 0, c, i > 2, 1.5, ry=27)
    x, y = 900, 735; a = "#a5673a"
    s += golge(x, y + 4, 120, .2) + dik(x - 78, y - 330, 15, 330, a, 4) + dik(x + 63, y - 330, 15, 330, a, 4) + dik(x - 68, y - 322, 136, 40, "#c98b52", 8) + dik(x - 66, y - 262, 132, 28, "#c98b52", 6) + dik(x - 66, y - 214, 132, 28, "#c98b52", 6)
    s += dik(x - 98, y - 122, 15, 136, a, 4) + dik(x + 83, y - 122, 15, 136, a, 4) + dik(x - 90, y - 62, 180, 10, a, 3) + yol(f"M{x-80} {y-160}H{x+80}L{x+106} {y-126}H{x-106}z", "#d79c62") + dik(x - 106, y - 126, 212, 18, "#c98b52", 4)
    return W, H, s
R["P42"] = p42()
bas(__file__, R)
