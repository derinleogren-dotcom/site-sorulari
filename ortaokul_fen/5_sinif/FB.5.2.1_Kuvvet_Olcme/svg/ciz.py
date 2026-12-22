import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from parca import *
R = {}
# ---- P03: üç tel kalınlığı (4 / 9 / 17)
W, H = 1600, 860
s = duvar(W, H, "#e7eff4") + dik(0, 660, W, 200, "#b9c6cf", c="none", k=0) + cizgi(0, 660, W, 660, K, 3) + "".join(dik(60 + i * 250, 700, 210, 200, "#a5b4be", 6, "none", 0, .45) for i in range(6)) + ray(W, 40, "#5b6670")
for x, t, m in ((300, 4.2, "yildiz"), (800, 9, "daire"), (1300, 17, "ucgen")): s += asma(x + 6, 36, 1.5) + dina(x, 62, 540, .62, 230, t, "#dfe5e9", 9, p0=.62, sm=None, kc=1.2) + sem(m, x, 135, 24)
R["P03"] = (W, H, s)
# ---- P13
def pazar(w, h):
    s = duvar(w, h, "#e4eef2") + dik(0, h - 230, w, 230, "#b9cdd6", c="none", k=0)
    s += "".join(yol(f"M{i*78} 0h78v70q-39 34-78 0z", ("#4f97b8", "#ffffff")[i % 2], "#7f95a1", 2) for i in range(11))
    b = dik(20, h - 240, w - 40, 70, "#eaf6fb", 10, "#8fa7b3", 3) + "".join(yol(f"M{60+i*118} {h-226}q34-30 72 0l24-17v36l-24-17q-38 26-72-2z", ("#9fb6c4", "#c9a7a0")[i % 2], "#7f95a1", 2) for i in range(6)) + dik(20, h - 175, w - 40, 130, "#7fa9bb", 6, "#6b8b99", 3)
    return s + g(b, op=.5)
def tek(p, sm, ys): return pazar(780, 660) + ray(780, 40, "#6b5a4a") + asma(396, 36, 1.3) + dina(390, 58, 285, p, 170, 5, "#4f97b8", 11, p0=.3, ys=ys, kc=.9) + sem(sm, 90, 170, 42)
ys = [0, .05, .16, .21, .33, .45, .5, .64, .72, .86, .92, 1]
R["P13"] = paneller([tek(.3, "yildiz", None), tek(.68, "ucgen", ys)], 780, 660)
# ---- P16: yukarıdan
W, H = 1600, 900; r = random.Random(4); s = duvar(W, H, "#d9cdb8")
for j in range(10):
    for i in range(-1, 14):
        s += dik(i * 122 + (61 if j % 2 else 0) + 3, j * 92 + 3, 116, 86, r.choice(["#dfd4c0", "#d3c6ae", "#e4dac8", "#d8ccb6"]), 9, "#bdaf96", 2)
cx, cy = 800, 450
def cocuk(tisort, sac, pan, boy):
    """Yerel: sandık +x yönünde, halat y=0 boyunca. Baş geride."""
    ten = "#f0c39c"; q = el(-6, 16, 96, 74, "#000", "none", 0, .13)
    for t in (-1, 1): q += yol(f"M10 {t*26}Q50 {t*40} 92 {t*42}", c=K, k=35) + yol(f"M10 {t*26}Q50 {t*40} 92 {t*42}", c=pan, k=29) + g(yol("M-18-17H14Q40-16 40 0Q40 16 14 17H-18z", "#ffffff") + dik(-20, -17, 12, 34, "#8b98a4", 4, k=2), 104, t * 43)
    q += yol("M-46-58Q-8-74 22-48Q34 0 22 48Q-8 74-46 58Q-66 0-46-58z", tisort, k=4)
    for t, u in ((-1, 112), (1, 72)): q += yol(f"M-22 {t*56}Q30 {t*58} {u} {t*6}", c=K, k=27) + yol(f"M-22 {t*56}Q30 {t*58} {u} {t*6}", c=ten, k=21) + yol(f"M-24 {t*56}Q0 {t*59} 16 {t*52}", c=K, k=37) + yol(f"M-24 {t*56}Q0 {t*59} 16 {t*52}", c=tisort, k=31)
    q += "".join(yol(f"M{u-12}-14Q{u+12}-17 {u+14} 0Q{u+12} 17 {u-12} 14Q{u-20} 0 {u-12}-14z", ten) + yol(f"M{u-4}-12V12M{u+4}-12V12", c="#c98f66", k=2) for u in (116, 76))
    q += el(-10, -45, 9, 12, ten) + el(-10, 45, 9, 12, ten) + el(-14, 0, 47, 46, sac, k=4) + yol("M30-20Q40 0 30 20Q22 26 14 22Q24 0 14-22Q22-26 30-20z", ten, k=3)
    q += yol("M-48-14Q-34 0-48 14M-34-30Q-14-14-14 0T-34 30M-6-36Q8-18 8 0T-6 36", c="#fff", k=2.5, op=.25)
    return q + ("".join(yol(f"M-46 {t*26}Q-84 {t*34}-86 {t*14}Q-70 {t*6}-54 {t*10}z", sac) for t in (-1, 1)) if boy else "")
def halat(x1, y1, x2, y2): return cizgi(x1, y1, x2, y2, K, 17) + cizgi(x1, y1, x2, y2, "#d9a75f", 11) + cizgi(x1, y1, x2, y2, "#9c6f33", 11, "3 13").replace('stroke-linecap="round"', 'stroke-linecap="butt"')
s += halat(330, cy, cx, cy) + halat(1270, cy, cx, cy) + halat(cx, 175, cx, cy) + halat(cx, 725, cx, cy)
s += dik(cx - 95 + 10, cy - 95 + 12, 190, 190, "#000", 6, "none", 0, .2) + dik(cx - 95, cy - 95, 190, 190, "#b98048", 5, k=5) + "".join(dik(cx - 88 + i * 44.5, cy - 88, 42, 176, ("#c98f55", "#bf8449")[i % 2], 2, "#7d5228", 2) for i in range(4)) + dik(cx - 95, cy - 95, 190, 28, "#a86f3a", 3, k=3) + dik(cx - 95, cy + 67, 190, 28, "#a86f3a", 3, k=3)
s += "".join(el(cx + a, cy + b, 5, renk="#5a636b", k=1.5) for a in (-80, -35, 35, 80) for b in (-81, 81)) + "".join(el(cx + a, cy + b, 15, renk="none", c=K, k=12) + el(cx + a, cy + b, 15, renk="none", c="#aab4bc", k=6) for a, b in ((-104, 0), (104, 0), (0, -104), (0, 104)))
hl = lambda: cizgi(-60, 0, 190, 0, K, 17) + cizgi(-60, 0, 190, 0, "#d9a75f", 11)
for x, y, d, t, sc, p, b in ((245, cy, 0, "#5b8fd0", "#5a3a22", "#44546a", 0), (1355, cy, 180, "#7a68b8", "#2f2620", "#8a6b4a", 1), (cx, 130, 90, "#e58a4c", "#7a4a24", "#3f6f6a", 1), (cx, 770, -90, "#58a08c", "#3a2a20", "#5b4a6a", 0)):
    s += g(cocuk(t, sc, p, b), x, y, 1.12, d)
s += sem("yildiz", 230, 250, 44) + sem("daire", 1370, 250, 44) + sem("ucgen", 590, 125, 44) + sem("kare", 590, 780, 44)
R["P16"] = (W, H, s)
# ---- P26: 4 satır x 3 sütun
W, H = 1620, 1000; s = duvar(W, H, "#ffffff"); X = [430, 860, 1290]; hh = 246; BOY = 86
def kis(x, y): return dik(x - 60, y, 120, 13, "#5b6670", 3) + dik(x - 21, y + 8, 42, 24, "#8b98a4", 4) + el(x, y + 20, 5, renk="#fff", k=2)
def yuk(x, y): return yol(f"M{x} {y-3}v10", c=K, k=6) + g(agirlik(0, 0, 58, 56), x, y + 60)
for j, (m, zemin) in enumerate(zip(("yildiz", "ucgen", "daire", "kare"), ("#f3f7fa", "#ffffff") * 2)):
    y = 8 + j * hh; s += dik(8, y, W - 16, hh, zemin, 0, "#9aa6b0", 3) + sem(m, 115, y + hh / 2, 42); u = y + 42
    s += cizgi(230, u + BOY, W - 40, u + BOY, "#7f97a8", 2.5, "10 9")
    for i, x0 in enumerate(X):
        x = x0 + 25; f = i == 1
        if m == "yildiz":
            L = BOY if i == 0 else 124; a, b = (17, 17) if i == 0 else (15, 11)
            q = yol(f"M{x-a} {u}C{x-a} {u+L*.4} {x-b} {u+L*.4} {x-b} {u+L*.6}V{u+L}H{x+b}V{u+L*.6}C{x+b} {u+L*.4} {x+a} {u+L*.4} {x+a} {u}z", "#a4adb5") + cizgi(x - b + 7, u + L * .66, x - b + 7, u + L - 8, "#fff", 3, op=.7)
        elif m == "ucgen": L = 124 if f else BOY; q = hy(x, u, u + L, 46, 8, 5)
        elif m == "daire": L = BOY; q = dik(x - 9, u, 18, L, "#a9713f", 5) + yol(f"M{x-3} {u+38}q4 30 0 {L-46}M{x+4} {u+34}v{L-44}", c="#7d5228", k=1.8)
        else:
            L = BOY; z = f"l6-9 6 8 6-10 6 9 6-8 4 6"; q = yol(f"M{x-17} {u}V{u+36}{z}V{u}z", "#fff3cf") if i else dik(x - 17, u, 34, L, "#fff3cf")
            if i == 1: q += yol(f"M{x-17} {u+52}{z}V{u+L}H{x-17}z", "#fff3cf")
            if i == 2: q += g(yol(f"M-17 0{z}V34H-17z", "#fff3cf"), x + 74, u + 128, 1, 78)
        s += q + kis(x, u - 14) + (yuk(x, u + L) if f else "")
R["P26"] = (W, H + 0, s)
# ---- P28: trambolin
def sporcu(x, y, sac, ust, kiz):
    ten = "#efc29b"; q = ""
    for t in (-1, 1):
        q += yol(f"M{t*17}-190Q{t*24}-95 {t*19}-14", c=K, k=35) + yol(f"M{t*17}-190Q{t*24}-95 {t*19}-14", c="#3d4b66", k=29) + yol(f"M{t*6}-16H{t*30}Q{t*42}-2 {t*40} 0H{t*5}z", "#ffffff")
        q += yol(f"M{t*42}-330Q{t*64}-260 {t*58}-186", c=K, k=25) + yol(f"M{t*42}-330Q{t*64}-260 {t*58}-186", c=ten, k=19) + yol(f"M{t*49}-192Q{t*48}-164 {t*55}-158Q{t*66}-160 {t*66}-190z", ten, k=3) + yol(f"M{t*41}-330Q{t*52}-306 {t*56}-284", c=K, k=33) + yol(f"M{t*41}-330Q{t*52}-306 {t*56}-284", c=ust, k=27)
    q += dik(-12, -372, 24, 34, ten) + yol("M-12-352Q-40-348-52-326L-38-250L-38-176H38L38-250L52-326Q40-348 12-352Q0-338-12-352z", ust, k=3.5) + yol("M-37-200H37", c="#fff", k=7)
    if kiz: q += yol("M34-420Q66-400 52-340Q38-352 30-388z", sac)
    q += el(-35, -402, 7, 10, ten) + el(35, -402, 7, 10, ten) + yol("M-35-412Q-36-362 0-358Q36-362 35-412Q34-446 0-446Q-34-446-35-412z", ten, k=3.5)
    q += yol("M-38-404Q-46-460 0-464Q46-460 38-404Q32-428 14-434Q-14-420-32-428Q-36-418-38-404z", sac, k=3.5)
    q += "".join(el(t * 13, -400, 3.6, 5, K, "none", 0) + yol(f"M{t*7}-412q{t*6}-5 {t*12}-1", c=sac, k=3) for t in (-1, 1)) + yol("M-1-398q-4 9 2 10M-9-377q9 8 18 0", c="#a9654a", k=2.6)
    return g(q, x, y)
W, H = 1700, 900; s = duvar(W, H, "#eaf1f0") + "".join(dik(40 + i * 345, 60, 285, 190, "#cfe6f2", 6, "#a9bcc6", 4) + cizgi(182 + i * 345, 60, 182 + i * 345, 250, "#a9bcc6", 4) for i in range(5)) + dik(0, 560, W, 60, "#8fb3a9", c="none", k=0) + dik(0, 700, W, 200, "#d8b487", c="none", k=0) + cizgi(0, 700, W, 700, K, 3) + "".join(cizgi(0, 700 + i * 50, W, 700 + i * 50, "#b98f5f", 2, op=.6) for i in range(1, 4))
for x, sg, m, sc, us, kz in ((290, 100, "yildiz", "#5a3a22", "#4f8fc0", 1), (850, 192, "ucgen", "#2f2620", "#c87aa0", 0), (1410, 38, "daire", "#8a5a2c", "#5fa07a", 1)):
    fy = 560; zy = 780; a = 235; s += golge(x, zy, 250)
    for t in (-1, 1): s += cizgi(x + t * a * .92, fy, x + t * a * 1.0, zy, K, 21) + cizgi(x + t * a * .92, fy, x + t * a * 1.0, zy, "#7b8791", 14) + cizgi(x + t * a * .45, fy - 14, x + t * a * .5, zy - 26, "#8b98a4", 10)
    s += el(x, fy, a, 20, "#c4d2da", K, 4)
    c = f"M{x-a+14} {fy}C{x-a*.55} {fy+sg*.45} {x-95} {fy+sg} {x-45} {fy+sg}H{x+45}C{x+95} {fy+sg} {x+a*.55} {fy+sg*.45} {x+a-14} {fy}"
    s += sporcu(x, fy + sg, sc, us, kz) + yol(c + "z", "#37506b", k=4, op=.55) + yol(c, c=K, k=11) + yol(c, c="#4d7196", k=6)
    s += dik(x - a - 12, fy - 11, 2 * a + 24, 22, "#e2574c", 11, k=4) + dik(x - a, fy - 6, 2 * a, 5, "#fff", 3, "none", 0, .4) + sem(m, x, 838, 36)
R["P28"] = (W, H, s)
# ---- P30: üstten kamyon
def kamyon(x, y):
    q = dik(-150, -72, 330, 150, "#000", 16, "none", 0, .14)
    q += "".join(dik(a, b, 62, 24, "#333d47", 7) for a in (-140, -66, 92) for b in (-86, 62))
    q += dik(-172, -72, 226, 144, "#f2c230", 10, k=4) + dik(-154, -54, 190, 108, "#d9a71c", 6) + "".join(cizgi(-154 + 38 * i, -54, -154 + 38 * i, 54, "#a87f12", 3) for i in range(1, 5))
    q += dik(62, -66, 118, 132, "#f7d253", 18, k=4) + yol("M118-54Q146-50 148 0Q146 50 118 54L108 44V-44z", "#a9d6ec") + dik(70, -50, 28, 100, "#e9bb2c", 6, k=2.5) + dik(180, -54, 14, 108, "#5b6670", 5) + el(176, -44, 7, 11, "#fff8d6", k=2) + el(176, 44, 7, 11, "#fff8d6", k=2)
    return g(q + el(198, 0, 10, renk="none", k=7), x, y)
def ipk(x1, y1, x2, y2): return cizgi(x1, y1, x2, y2, K, 9) + cizgi(x1, y1, x2, y2, "#f4ead2", 5)
def pan30(zemin, sm, egri):
    w, h = 1600, 440; q = duvar(w, h, zemin) + "".join(cizgi(0, i * 88 + 40, w, i * 88 + 46, "#000", 2, op=.07) for i in range(5)) + kamyon(250, 230 if not egri else 300) + sem(sm, 70, 66, 38)
    y = 230 if not egri else 300
    q += ok(130 if False else 200, y - 135, 390, y - 135, "#26323d", 9)
    if not egri:
        # halka sağda (1500), kanca solda
        q += ipk(458, y, 748, y) + dina(1420, y, 420, .55, 120, 6, "#4f97b8", 10, 12, .35, don=90, kc=.8) + ipk(1400, y, 1610, y)
    return q
def alt30():
    y = 300; w, h = 1600, 440; q = duvar(w, h, "#dfe9ea") + "".join(cizgi(0, i * 88 + 40, w, i * 88 + 46, "#000", 2, op=.07) for i in range(5)) + kamyon(250, y) + sem("ucgen", 70, 66, 38) + ok(200, y - 135, 390, y - 135, "#26323d", 9)
    s, b, T = 250, 116, 86; g0 = T + s * .5; a = math.radians(45); f = lambda u, v: (u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a))
    # yerel eksen: tüp aşağı doğru; 45 derece döndürülünce ağız sol-alta bakar
    ax, ay = f(b / 2 - 20, T + s); X, Y = 905 - ax, y - ay   # çubuk ağzın alt kenarında bükülür
    G = el(0, 24, 22, renk="none", k=13) + el(0, 24, 22, renk="none", c="#aab4bc", k=7); d, u = grad("#dbe6ec", "#ffffff", "x")
    G += d + dik(-b / 2, T - 10, b, s + 10, u, 12, k=5) + "".join(cizgi(-b / 2 + 4, T + s * (.3 + .62 * i / 12), -b / 2 + (32 if i % 5 == 0 else 20), T + s * (.3 + .62 * i / 12), K, 3) for i in range(13))
    cub = f"M4 {g0}Q10 {T+s*.8} {b/2-20} {T+s}"
    G += yol(cub, c=K, k=15) + yol(cub, c="#aab4bc", k=9)
    G += g(hy(0, T, g0, b * .5, 9, 6), 0, 0) + g(dik(-b / 2 + 12, g0 - 6, b - 22, 14, "#d8352a", 4, k=3), 0, 0)
    G += dik(-b / 2 - 6, 42, b + 12, 50, "#4f97b8", 8, k=5) + dik(-b / 2 - 4, T + s - 16, b / 2 - 12, 22, "#4f97b8", 5, k=4) + dik(b / 2 - 10, T + s - 16, 14, 22, "#4f97b8", 5, k=4)
    q += ipk(458, y, 720, y)
    ka = f"M905 {y}H760a22 22 0 1 0-22 22"; dd = f"M905 {y}H770a22 22 0 1 0-22 22"
    q += yol(dd, c=K, k=15) + yol(dd, c="#aab4bc", k=9)
    hx, hy_ = f(0, 6); q += ipk(X + hx, Y + hy_, X + hx + 260, Y + hy_ - 260) + g(G, X, Y, 1, 45)
    # sürtünme yeri: gövde kenarında küçük çizikler
    return q
R["P30"] = paneller([pan30("#e6dcc8", "yildiz", False), alt30()], 1600, 440, satir=2)
# ---- P33
W, H = 1500, 844; s = duvar(W, H, "#ffffff") + ray(W, 34, "#8a6242") + asma(758, 30, 1.6)
s += dina(750, 58, 435, .48, 250, 9, "#e08a2c", 9, 20, .3, kc=1.5)
s += sem("yildiz", 330, 230, 48, 692, 230) + sem("ucgen", 1180, 359, 48, 850, 359) + sem("daire", 1180, 540, 48, 862, 540) + sem("kare", 330, 752, 48, 716, 752)
R["P33"] = (W, H, s)
# ---- P38
W, H = 1760, 800; s = duvar(W, H, "#eef0e6") + dik(0, 0, 800, H, "#e3e9ee", c="none", k=0) + ray(780, 40, "#5b6670")
for x, t, m, c in ((140, 16, "yildiz", 0), (390, 4, "ucgen", 0), (640, 9, "daire", 0)): s += asma(x + 5, 36, 1.3) + dina(x, 58, 480, .6, 170, t, "#7fae8e", 9, p0=.6, kc=1.1) + sem(m, x, 131, 22)
s += dik(785, 0, 26, H, "#c9a57c", 0, k=3) + dik(811, 700, W - 811, 100, "#c99a6b", c="none", k=0) + cizgi(811, 700, W, 700, K, 4) + cizgi(811, 730, W, 730, "#000", 2, op=.15)
def canta(x, y):
    q = golge(0, 2, 130) + yol("M-46-330Q-46-372 0-372Q46-372 46-330", c=K, k=20) + yol("M-46-330Q-46-372 0-372Q46-372 46-330", c="#38597f", k=13)
    q += yol("M-124-20Q-140-250-104-306Q-70-346 0-346Q70-346 104-306Q140-250 124-20Q122 0 100 0H-100Q-122 0-124-20z", "#4a7bb0", k=4) + yol("M-124-120Q-160-110-154-20Q-148-2-122-8z", "#38597f") + yol("M124-120Q160-110 154-20Q148-2 122-8z", "#38597f")
    q += yol("M-104-196Q-100-300 0-302Q100-300 104-196", c="#f1c40f", k=6) + dik(-88, -160, 176, 132, "#3d6a9b", 20, k=4) + yol("M-74-122H74", c="#f1c40f", k=6) + dik(60, -128, 12, 30, "#d8dfe4", 4, k=2) + yol("M-96-290Q-112-250-110-210", c="#fff", k=9, op=.4) + dik(-52, -250, 104, 40, "#e5edf3", 8, k=3)
    return g(q, x, y)
def cuval(x, y):
    q = golge(0, 3, 190) + "".join(el(a, b, 36, 28, c, k=3.5) + "".join(el(a + u, b + v, 2.6, renk="#8a6a35", c="none", k=0) for u, v in ((-12, -6), (8, -10), (14, 8), (-4, 9))) for a, b, c in ((-70, -424, "#d2a55c"), (0, -440, "#c99b52"), (68, -424, "#d6ab63"), (-34, -408, "#dcb36e"), (36, -404, "#cfa158")))
    q += yol("M-128-396Q-110-372-120-344Q-186-240-176-70Q-172 0-110 0H110Q172 0 176-70Q186-240 120-344Q110-372 128-396Q60-376 0-378T-128-396z", "#cfae7d", k=4) + yol("M-118-346Q0-318 118-346", c="#8f6d3f", k=5)
    q += "".join(yol(f"M{-150+i*50}-{300 - abs(i-3)*8}Q{-168+i*56}-150 {-146+i*49}-22", c="#b08c58", k=2.5, op=.8) for i in range(7)) + "".join(yol(f"M-{170-(i>2)*(i-2)*9}-{50+i*52}Q0-{28+i*52} {170-(i>2)*(i-2)*9}-{50+i*52}", c="#b08c58", k=2.5, op=.8) for i in range(5))
    return g(q, x, y)
def kalemtiras(x, y, b=1): return g(golge(0, 1, 26) + yol("M-24 0V-30L-15-24H15L24-30V0L15-6H-15z", "#e2574c") + yol("M-20-25L18-20L14-9L-18-6z", "#d8dfe4", k=2) + el(0, -15, 3.4, renk="#5b6670", k=1.5), x, y, b)
s += canta(985, 700) + cuval(1365, 700) + kalemtiras(1665, 700, 1.15)
R["P38"] = (W, H, s)
# ---- P42: buzdolabı yandan
W, H = 1600, 820; s = duvar(W, H, "#f3ead9") + "".join(dik(i * 100, j * 100, 98, 98, "#f8f1e4", 4, "#e4d7bf", 2) for i in range(16) for j in range(6)) + dik(0, 740, W, 80, "#b98f6a", c="none", k=0) + cizgi(0, 740, W, 740, K, 3)
d, u = grad("#eef3f6", "#cfd9df", "x"); s += golge(240, 744, 270) + d + dik(-10, 40, 420, 690, u, 10, k=4) + dik(20, 728, 60, 16, "#4a5560", 3) + dik(330, 728, 60, 16, "#4a5560", 3) + dik(410, 40, 12, 690, "#7b8791", 0, k=2) + dik(422, 34, 78, 500, "#ffffff", 14, k=4) + dik(422, 546, 78, 186, "#ffffff", 14, k=4) + cizgi(436, 56, 436, 515, "#dde6eb", 8) + yol("M500 330h22v150h-22", c=K, k=17) + yol("M500 330h22v150h-22", c="#aab4bc", k=10)
s += dik(980, 560, 620, 34, "#8a5a36", 4) + dik(1000, 594, 600, 146, "#d9b98c", 4) + "".join(dik(1020 + i * 195, 610, 180, 114, "#e6cba4", 6) + el(1110 + i * 195, 640, 8, renk="#8b98a4") for i in range(3)) + saksi(1420, 560, 110, 90, "#7fae8e") + fide(1420, 474, 120, 3)
def miknatis(y, h, k, renk): return dik(500, y - h / 2, k, h, renk, 7, k=4) + dik(506, y - h / 2 + 6, 6, h - 12, "#fff", 3, "none", 0, .5) + el(500 + k + 13, y, 13, renk="none", k=9) + el(500 + k + 13, y, 13, renk="none", c="#c6cfd6", k=4)
yy = 246
s += miknatis(120 - 0, 122, 40, "#4a5fa0") + miknatis(yy, 58, 30, "#c0563f")
s += ipk(1172, yy, 1610, yy) + dina(1190, yy, 420, .5, 120, 6, "#f1c40f", 10, 14, .32, don=90, kc=.72) 
s += sem("ucgen", 640, 110, 40) + sem("yildiz", 636, 330, 40)
R["P42"] = (W, H, s)
bas(__file__, R)
