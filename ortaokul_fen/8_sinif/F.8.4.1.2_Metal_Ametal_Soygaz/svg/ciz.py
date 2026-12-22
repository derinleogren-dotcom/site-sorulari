import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *; from svciz import _id
R = {}
def gozluk(x, y, b=1, renk="#6fb58a"):
    return g(golge(0, 52, 130) + yol("M-128-8C-170-40-180 10-150 30M128-8C170-40 180 10 150 30", c="#3d4650", k=12) + yol("M-130-30Q-126-52-100-52H100Q126-52 130-30V12Q124 48 86 48H54Q24 48 12 22Q0 10-12 22Q-24 48-54 48H-86Q-124 48-130 12z", renk, k=4.5) + yol("M-112-26Q-108-36-96-36H-8V4Q-22 32-54 32H-84Q-108 32-112 8zM112-26Q108-36 96-36H8V4Q22 32 54 32H84Q108 32 112 8z", "#d9f0fa", k=3.5) + yol("M-96-20L-70-28M-98 0L-50-26M40-22L70-28M38 0L88-24", c="#fff", k=5), x, y, b)
def ors(x, y, b=1):
    """Tabla üstü y-150*b."""
    d, u = grad("#8f9ba5", "#5b6670"); return g(golge(0, 3, 120) + d + yol("M-150-150H128V-112Q80-96 62-84Q48-56 78-28L104-22V0H-104V-22L-78-28Q-48-56-62-84Q-84-92-108-98Q-190-104-226-136Q-190-140-150-140z", u, k=4.5) + cizgi(-140, -143, 120, -143, "#d5dce1", 5) + cizgi(-92, -10, 92, -10, "#3d4650", 3), x, y, b)
def cekic(x, y, b=1, don=0):
    """(x,y) başın vuran yüzünün ortası; baş dik, sap sağa uzanır."""
    d, u = grad("#aab4bc", "#6b7782", "x"); return g(yol("M10-84L300-76Q316-74 316-62Q316-50 300-50L10-56z", "#c98f5a", k=4) + yol("M60-76L280-70", c="#e8bd8f", k=4) + dik(250, -79, 62, 32, "#a8403a", 10, k=3.5) + d + yol("M-28 0V-30L-22-40V-98L-28-108V-128H28V-108L22-98V-40L28-30V0z", u, k=4.5) + cizgi(-14, -96, -14, -44, "#e8edf0", 5), x, y, b, don)
def yarimetal(x, y, b=1, don=0):
    return g(cokgen([(-62, 0), (-74, -30), (-40, -66), (4, -78), (52, -60), (74, -24), (58, 0)], "#55667c", k=4) + cokgen([(-40, -66), (4, -78), (-10, -36), (-52, -20)], "#93a7bd", k=2.5) + cokgen([(4, -78), (52, -60), (36, -26), (-10, -36)], "#b7c7d8", k=2.5) + cokgen([(-10, -36), (36, -26), (24, 0), (-26, 0)], "#6f839b", k=2.5) + cokgen([(52, -60), (74, -24), (36, -26)], "#7f93aa", k=2.5) + yol("M-34-56L-14-62M12-66L36-56M-4-28L16-24", c="#fff", k=5), x, y, b, don)
def kukurt(x, y, b=1):
    return g(yol("M-60 0C-82-16-72-44-52-50C-46-74-10-80 6-70C34-80 62-56 60-40C82-28 74-2 58 0z", "#ecdc83", k=4) + yol("M-44-34q12-12 26-4M4-52q16-6 26 6M-14-16q16 8 30-2M34-24q12 0 16 10", c="#b8a548", k=3) + "".join(el(a, q, 3.4, renk="#c9b75c", k=0) for a, q in ((-30, -54), (-52, -18), (18, -34), (44, -44), (-4, -30), (28, -10))), x, y, b)
def amp(x, y, r=52, p=2):
    """p: 2 parlak, 1 sönük, 0 yanmıyor. (x,y) = yuvanın tabanı."""
    cam, tel = [("#e9eff3", "#6b7782"), ("#f3e3a6", "#d08a2a"), ("#ffe34d", "#e06a00")][p]; cy = -r * 2.75; s = ""
    if p == 2: s += el(0, cy, r * 2.15, renk="#ffe34d", c="none", k=0, op=.25) + el(0, cy, r * 1.6, renk="#ffe34d", c="none", k=0, op=.4) + "".join(cizgi(round(r * 1.35 * math.cos(a)), round(cy + r * 1.35 * math.sin(a)), round(r * 1.75 * math.cos(a)), round(cy + r * 1.75 * math.sin(a)), "#f5a623", 7) for a in (math.radians(150 + i * 30) for i in range(9)))
    if p == 1: s += el(0, cy, r * 1.22, renk="#ffe9a0", c="none", k=0, op=.45)
    s += yol(f"M{-r*.42} {-r*1.5}C{-r*.45} {-r*1.95} {-r} {-r*2.1} {-r} {cy}A{r} {r} 0 1 1 {r} {cy}C{r} {-r*2.1} {r*.45} {-r*1.95} {r*.42} {-r*1.5}z", cam, k=4) + yol(f"M{-r*.2} {-r*1.5}L{-r*.34} {-r*2.6}l{r*.17} {r*.2}l{r*.17}-{r*.22}l{r*.17} {r*.22}l{r*.17}-{r*.2}L{r*.2} {-r*1.5}", c=tel, k=4) + yol(f"M{-r*.62} {-r*2.9}Q{-r*.55} {-r*3.3} {-r*.2} {-r*3.42}", c="#fff", k=6)
    s += dik(-r * .46, -r * 1.55, r * .92, r * .75, "#aab4bc", 4, k=3.5) + "".join(cizgi(-r * .46, -r * q, r * .46, -r * (q - .06), K, 2.2) for q in (1.36, 1.16, .96)) + yol(f"M{-r*1.3} 0V{-r*.3}Q{-r*1.3} {-r*.42} {-r*1.1} {-r*.42}H{-r*.7}V{-r*.8}H{r*.7}V{-r*.42}H{r*1.1}Q{r*1.3} {-r*.42} {r*1.3} {-r*.3}V0z", "#3d4650", k=4) + "".join(el(q * r * 1.08, -r * .22, 7, renk="#e7c56a", k=2.5) for q in (-1, 1))
    return g(golge(0, 3, r * 1.4) + s, x, y)
def pilyuva(x, y, w=190):
    """uçlar: (x∓w/2, y-34)"""
    a = w / 2; return golge(x, y + 3, a) + dik(x - a, y - 26, w, 26, "#3d4650", 5, k=4) + g(pil(0, 0, w - 44, 56), x - 4, y - 16) + dik(x - a, y - 66, 12, 60, "#6b7782", 3, k=3.5) + dik(x + a - 12, y - 66, 12, 60, "#6b7782", 3, k=3.5) + el(x - a + 6, y - 34, 6, renk="#e7c56a", k=2.5) + el(x + a - 6, y - 34, 6, renk="#e7c56a", k=2.5)
def tel(d, renk="#c62828", k=8): return yol(d, c=K, k=k + 5) + yol(d, c=renk, k=k)
def klips(x, y, don=0, renk="#c62828", b=1):
    """Çene ucu (0,0), gövde sola uzanır; kablo ucu (-104,0)."""
    return g(yol("M4-3L-40-15L-62-20V-2L-40-2L-30 1L-22-3L-14 1L-6-4z", "#c3ccd3", k=3) + yol("M4 5L-40 17L-62 22V4L-40 4L-30 1L-22 5L-14 1L-6 6z", "#aab4bc", k=3) + dik(-106, -15, 56, 32, renk, 9, k=3.5) + cizgi(-96, -6, -60, -6, "#fff", 4, op=.5), x, y, b, don)

# ---- P12 çekiçle dövme
def f():
    w, h, y = 580, 560, 500; L = []; yy = y - 1.25 * 150
    for i in range(3):
        s = masa(w, h, y, "#c99a6b", ["#eef3f6"][0]) + dik(0, 0, w, 90, "#dde6eb", c="none", k=0) + ors(330, y, 1.25); X = 260
        r = random.Random(4 + i)
        if i == 0:
            d, u = grad("#f2f5f7", "#a9b5be"); s += cekic(X + 10, yy - 13, .95, -8) + d + yol(f"M{X-118} {yy-4}Q{X-122} {yy-14} {X-100} {yy-15}Q{X} {yy-20} {X+100} {yy-15}Q{X+122} {yy-14} {X+118} {yy-4}Q{X+110} {yy} {X} {yy}T{X-118} {yy-4}z", u, k=4) + yol(f"M{X-96} {yy-11}Q{X} {yy-16} {X+80} {yy-11}", c="#fff", k=4)
        if i == 1:
            s += cekic(X + 10, yy - 16, .95, -8)
            for a, q, b_, d_ in ((-104, 0, .34, 10), (-62, 0, .46, -14), (-18, 0, .4, 24), (36, 0, .5, -8), (86, 0, .38, 18), (120, 0, .26, -20)): s += g(cokgen([(-52, 0), (-66, -40), (-14, -76), (40, -52), (62, 0)], "#55667c", k=7) + cokgen([(-14, -76), (40, -52), (4, -22), (-40, -26)], "#b7c7d8", k=5) + yol("M-26-44L4-60", c="#fff", k=9), X + a, yy + q, b_, d_)
            for a, q in ((-170, y), (-206, y + 22), (-40, y + 30), (250, y + 6), (286, y + 28), (-120, y + 34)): s += g(cokgen([(-20, 0), (-12, -24), (12, -30), (24, 0)], ["#55667c", "#93a7bd"][a % 4 == 0], k=3) + cizgi(-6, -18, 8, -22, "#fff", 4), X + a, q, 1, r.randint(-15, 15))
        if i == 2:
            s += cekic(X + 10, yy - 14, .95, -8) + yol(f"M{X-128} {yy}Q{X-90} {yy-12} {X-60} {yy-22}Q{X-20} {yy-30} {X+20} {yy-24}Q{X+70} {yy-20} {X+126} {yy}z", "#ecdc83", k=3.5) + "".join(el(X + r.gauss(0, 55), yy - abs(r.gauss(0, 8)) - 3, r.uniform(2, 4), renk=r.choice(["#d6c25c", "#f5eaa6"]), c="#a8963f", k=1) for _ in range(60)) + "".join(yol(f"M{X+a-u} {yy}Q{X+a-u} {yy-u} {X+a} {yy-u*1.1}Q{X+a+u} {yy-u} {X+a+u} {yy}z", "#e4d272", k=3) for a, u in ((-86, 13), (-52, 17), (56, 16), (92, 11), (74, 9)))
            s += "".join(el(X + a, q, r.uniform(2.5, 5), renk="#ecdc83", c="#a8963f", k=1.2) for a, q in [(r.randint(-230, 290), y + r.randint(6, 36)) for _ in range(34)])
        L.append(s)
    return paneller(L, w, h)
R["P12"] = f()

# ---- P25 kaynak dikişleri (üstten)
def f():
    w, h = 850, 600; L = []
    for i in range(2):
        s = dik(0, 0, w, h, "#6d5a4b", c="none", k=0) + "".join(cizgi(0, a, w, a + 6, "#5c4a3d", 4) for a in range(60, h, 92)) + "".join(yol(f"M{a} {b}q50-8 110 0", c="#806b5a", k=3) for a, b in ((60, 30), (600, 40), (300, 575), (720, 560)))
        d, u = grad("#c9d2d9", "#a9b4bd", "x", "#dde4e8"); s += d + dik(40, 96, 560, 196, "#000", c="none", k=0, op=.18, ek='transform="translate(10,12)"') + dik(40, 306, 560, 196, "#000", c="none", k=0, op=.18, ek='transform="translate(10,12)"') + dik(40, 90, 560, 208, u, 3, k=4.5) + dik(40, 302, 560, 208, u, 3, k=4.5) + "".join(cizgi(60, a, 580, a, "#b7c2ca", 2.5, op=.8) for a in (120, 150, 185, 220, 390, 425, 460, 485)) + "".join(el(a, b, 11, renk="#6d5a4b", k=3.5) for a in (70, 570) for b in (116, 484))
        xs = 60; xe = 440; r = random.Random(8)
        if i == 0:
            dd, uu = grad("#8f9ba5", "#8f9ba5", "y", "#ffffff"); s += dik(xs - 12, 262, xe - xs + 26, 76, "#e3e9ed", 30, c="none", k=0, op=.8) + dd + dik(xs, 274, xe - xs, 52, uu, 24, k=4) + "".join(yol(f"M{a} 277Q{a+22} 300 {a} 323", c="#75818b", k=3) for a in range(xs + 16, xe - 12, 15)) + cizgi(xs + 24, 288, xe - 30, 288, "#fff", 6, op=.9)
        else:
            top = "".join(f"L{a} {274 + r.randint(-13, 9)}" for a in range(xs + 14, xe, 17)); alt = "".join(f"L{a} {328 + r.randint(-9, 14)}" for a in range(xe, xs, -17))
            s += dik(xs - 18, 246, xe - xs + 40, 108, "#7a5a3f", 40, c="none", k=0, op=.35) + yol(f"M{xs} 300{top}L{xe+12} 300{alt}z", "#3c2c24", k=4) + "".join(el(r.randint(xs + 14, xe - 8), r.randint(282, 320), q, q * .85, "#120c09", "#6b5140", 2) for q in [r.uniform(4, 9) for _ in range(34)]) + "".join(yol(f"M{r.randint(xs+10, xe-30)} {r.randint(276, 322)}q9-9 20 1l-6 9q-9-6-14-10z", "#6b4a34", "#241812", 2) for _ in range(16)) + "".join(el(r.randint(xs - 10, xe + 10), r.choice([r.randint(232, 262), r.randint(338, 368)]), r.uniform(2.5, 5), renk="#3c2c24", k=0) for _ in range(26))
        s += cizgi(xe + 10, 300, 600, 300, "#2f3b4a", 5)
        # hamlaç
        s += el(xe + 14, 300, 30, 24, "#8fd0ff", "none", 0, .5) + yol(f"M{xe+14} 300L{xe+44} 262L{xe+56} 274z", "#4aa3ff", "#2f78d0", 2) + yol(f"M{xe+18} 296L{xe+42} 268L{xe+50} 275z", "#e6f6ff", "none", 0)
        t = dik(-10, -19, 58, 38, "#d99a5a", 6, k=4) + dik(46, -24, 190, 48, "#30383f", 18, k=4.5) + "".join(cizgi(74 + a, -15, 74 + a, 15, "#5b6670", 5) for a in range(0, 130, 18)) + dik(100, -36, 46, 14, "#c0392b", 5, k=3)
        s2 = g(t, xe + 60, 264, 1, -42)
        ux, uy = xe + 60 + 236 * math.cos(math.radians(42)), 264 - 236 * math.sin(math.radians(42))
        if i == 0:
            hd = f"M{ux:.0f} {uy:.0f}C{ux+46:.0f} {uy-46:.0f} 640 24 690 30S760 60 744 96"; s += yol(hd, c=K, k=24) + yol(hd, c="#3f7fb5", k=16) + s2
            d3, u3 = grad("#7b8791", "#8f9ba5", "x", "#d5dce1"); s += dik(662, 200, 160, 380, "#000", 60, c="none", k=0, op=.2, ek='transform="translate(9,10)"') + d3 + yol("M660 570V224Q664 172 716 158H768Q820 172 824 224V570Q824 584 810 584H674Q660 584 660 570z", u3, k=5) + dik(722, 122, 40, 40, "#c9a13a", 4, k=4) + dik(704, 92, 76, 32, "#56616c", 8, k=4) + el(792, 134, 20, renk="#f7fafb", k=4) + cizgi(792, 134, 800, 124, "#c62828", 4) + cizgi(686, 236, 686, 540, "#fff", 10, op=.55) + cizgi(662, 300, 822, 300, K, 3) + cizgi(662, 320, 822, 320, K, 3)
        else:
            s += s2 + g(yol("M0 0q30-10 60 4", c="none", k=0), 0, 0)
            # tel fırça (gaz tüpü yok)
            s += g(dik(-60, -160, 60, 320, "#000", 10, c="none", k=0, op=.18, ek='transform="translate(8,10)"') + dik(-60, -160, 60, 320, "#c98f5a", 16, k=4.5) + "".join(cizgi(-52 + a, -40 + b, -52 + a, -26 + b, "#5b6670", 4) for a in range(4, 46, 10) for b in range(0, 180, 18)) + el(-30, -130, 9, renk="#6d5a4b", k=3.5), 760, 350, 1, 8)
        L.append(s)
    return paneller(L, w, h)
R["P25"] = f()

# ---- P35 test malzemeleri
def f():
    W, H = 1830, 800; s = duvar(W, H, "#e8eee4") + dik(0, 200, W, 600, "#fafbfb", c="none", k=0) + cizgi(0, 200, W, 200) + dik(0, 758, W, 42, "#ccd5da", k=3)
    s += pilyuva(170, 400, 230) + amp(440, 400, 62, 0)
    s += tel("M70 560C160 490 260 640 350 560S500 520 540 580", "#3f7fb5") + "".join(dik(a, b, 30, 12, "#c3ccd3", 3, k=2.5) for a, b in ((50, 554), (528, 574)))
    s += tel("M60 660C120 600 220 720 300 640", "#c62828") + dik(38, 656, 30, 12, "#c3ccd3", 3, k=2.5) + klips(384, 588, -38) .replace("NONE", "") + tel("M160 730C260 690 330 750 440 690", "#30383f") + dik(136, 726, 30, 12, "#c3ccd3", 3, k=2.5) + klips(540, 662, -16, "#30383f")
    # örs, çekiç, gözlük, eldiven
    s += ors(930, 400, 1.15) + g(cekic(0, 0, 1.05, 90), 700, 520) if 0 else ors(900, 390, 1.1)
    s += golge(880, 560, 180) + cekic(730, 512, 1.05, 0) if 0 else g(golge(170, 12, 190) + cekic(0, 0, 1.05, 0), 690, 552)
    s += gozluk(800, 676, .95)
    eld = yol("M-40 110V20C-54 4-78-18-84-38Q-84-56-68-54C-54-48-44-32-34-22C-38-56-44-86-40-104Q-32-120-22-104L-10-46C-10-80-12-108-4-122Q8-132 16-118L16-46C20-76 24-100 32-110Q46-116 48-100L42-38C48-60 56-76 64-82Q78-84 76-68C72-34 62 0 52 26V110z", "#e7b23c", k=4.5) + dik(-46, 96, 104, 30, "#b8463c", 5, k=4) + yol("M-20 6Q8 18 36 2", c="#a87a1c", k=3)
    s += g(eld, 1062, 640, .74, 14) + g(eld, 1130, 646, .74, 32)
    # dört örnek
    def kap(x, y): return golge(x, y + 34, 130) + el(x, y, 128, 44, "#dcecf5", k=4) + yol(f"M{x-128} {y}Q{x-120} {y+40} {x} {y+44}T{x+128} {y}", "#cfe3ec", k=4) + el(x, y, 128, 40, "#eef6fa", k=3.5) + el(x, y + 2, 104, 29, "#e3eff5", "#a9c0cc", 2)
    P = [(1370, 330), (1670, 330), (1370, 580), (1670, 580)]
    s += "".join(kap(*p) for p in P)
    s += g(dik(-78, -17, 156, 34, "#8d9498", 16, k=4) + el(66, 0, 11, 16, "#a3aaad", k=3) + yol("M-56-4H36", c="#a9b0b3", k=4), 1370, 318, 1, -7)
    d, u = grad("#e9eef1", "#8f9ba5", "x", "#ffffff"); s += d + g(cokgen([(-84, 12), (62, 12), (84, -14), (-62, -14)], u, k=4) + cokgen([(-84, 12), (62, 12), (62, 20), (-84, 20)], "#8b98a4", k=3) + yol("M-50 2L10-8", c="#fff", k=5), 1670, 318)
    s += yarimetal(1370, 604, .86) + kukurt(1670, 604, .9)
    return W, H - 90, g(s, 0, -90)
R["P35"] = f()

# ---- P37 üç örnek devrede
def orn_devre(w, h, y, ornek, p, zem):
    ys = 220; s = zem
    s += tel(f"M{58} {y-34}C20 {y-60} 24 {ys+90} 34 {ys+30}Q40 {ys} 70 {ys}", "#c62828") + tel(f"M{w-68} {y-14}C{w-14} {y-40} {w-20} {ys+90} {w-32} {ys+30}Q{w-38} {ys} {w-70} {ys}", "#30383f") + tel(f"M248 {y-34}C290 {y-30} 310 {y+14} {w-204} {y-13}", "#3f7fb5")
    s += pilyuva(154, y, 200) + amp(w - 142, y, 56, p) + ornek
    return s + klips(172, ys, 0) + ayna(klips(172, ys, 0, "#30383f"), w / 2)
def f():
    w, h, y = 580, 640, 560; L = []
    d, u = grad("#f0a07a", "#b8562f", orta="#e07d4f")
    O = [d + dik(152, 194, 276, 52, u, 4, k=4) + yol("M200 206H330M352 206H384", c="#ffe1d0", k=6), yarimetal(290, 266, 1.75), kukurt(290, 268, 1.8)]
    for o, p in zip(O, (2, 1, 0)): L.append(orn_devre(w, h, y, o, p, masa(w, h, y, "#d8b48a", "#e9eff5")))
    return paneller(L, w, h)
R["P37"] = f()

# ---- P45 argon ve mum
def f():
    W, H = 1760, 760; y = 620; s = masa(W, H, y, "#b98455", "#eef0e4") + dik(60, 40, 560, 260, "#3f6b56", 4, k=5, c="#8a5a36") + yol("M100 250q60-8 120 0", c="#5b8a72", k=5)
    # gaz tüpü + hortum
    d, u = grad("#7b8791", "#8f9ba5", "x", "#d9e0e4"); s += golge(230, y + 3, 110) + d + yol(f"M140 {y-10}V270Q144 216 200 202H260Q316 216 320 270V{y-10}Q320 {y} 308 {y}H152Q140 {y} 140 {y-10}z", u, k=5) + dik(212, 160, 36, 44, "#c9a13a", 4, k=4) + dik(190, 126, 80, 34, "#56616c", 9, k=4) + dik(246, 172, 40, 18, "#c9a13a", 3, k=3.5) + cizgi(168, 280, 168, y - 50, "#fff", 12, op=.55) + cizgi(142, 340, 318, 340, K, 3) + cizgi(142, 362, 318, 362, K, 3)
    ho = f"M284 181C400 170 420 330 400 440S440 {y+6} 520 {y-4}S560 520 620 540"; s += yol(ho, c=K, k=21) + yol(ho, c="#c96f4a", k=14) + yol(ho, c="#eeb79c", k=3, op=.8)
    # kavanozlar (ağzı yukarı, boş)
    for x in (770, 1010): s += golge(x, y + 3, 110) + dik(x - 96, 230, 192, 388, "#dcecf5", 20, c="none", k=0, op=.5) + yol(f"M{x-96} 236V{y-22}Q{x-96} {y} {x-74} {y}H{x+74}Q{x+96} {y} {x+96} {y-22}V236", k=5) + el(x, 236, 104, 16, "#f3f8fa", k=4.5) + el(x, 236, 88, 10, "#d3e3eb", k=2.5) + cizgi(x - 72, 280, x - 72, y - 60, "#fff", 12, op=.8) + cizgi(x + 72, 300, x + 72, 400, "#fff", 6, op=.7)
    # mumlar
    for x in (1210, 1400): s += golge(x, y + 3, 90) + yol(f"M{x-84} {y-20}Q{x-60} {y} {x-36} {y}H{x+36}Q{x+60} {y} {x+84} {y-20}z", "#f4f7f9", k=4) + el(x, y - 20, 84, 9, "#ffffff", k=3.5) + mum(x, y - 18, 58, 130, False)
    # kibrit, gözlük
    s += golge(1610, y + 3, 90) + dik(1540, y - 50, 140, 50, "#4f8fb8", 3, k=4) + dik(1540, y - 14, 140, 14, "#5b4034", 2, k=3) + el(1610, y - 32, 26, 11, "#f1b93a", k=2.5) + "".join(g(dik(0, -4, 96, 8, "#f0d9b5", 2, k=2.5) + el(98, 0, 10, 7, "#a8323a", k=2.5), a, b, 1, c) for a, b, c in ((1490, y + 52, 6), (1500, y + 88, -5), (1590, y + 100, 10)))
    s += gozluk(1010, y + 76, .95, "#f0a35a")
    return W, H, s
R["P45"] = f()

# ---- P71 grafit uç
def f():
    w, h, y = 820, 620, 530; L = []
    s = masa(w, h, y, "#e3e7ea", "#f4efe4"); ys = 190
    s += tel(f"M150 {y-34}C60 {y-40} 60 {ys+60} 110 {ys+16}Q130 {ys} 170 {ys}", "#c62828") + tel(f"M{w-150} {y-14}C{w-60} {y-20} {w-60} {ys+60} {w-110} {ys+16}Q{w-130} {ys} {w-170} {ys}", "#30383f") + tel(f"M362 {y-34}C410 {y-20} 440 {y+16} 512 {y-14}", "#3f7fb5")
    s += pilyuva(258, y, 220) + amp(590, y, 68, 2)
    s += dik(254, ys - 9, 312, 19, "#4a4f55", 7, k=3.5) + cizgi(290, ys - 4, 530, ys - 4, "#9aa1a8", 4) + klips(272, ys, 0) + ayna(klips(272, ys, 0, "#30383f"), 410)
    L.append(s)
    s = masa(w, h, y, "#e3e7ea", "#f4efe4"); d, u = grad("#c9d2d9", "#7b8791"); T = 370
    s += golge(330, y + 4, 280) + d + dik(80, T, 500, y - T, u, 5, k=5) + cizgi(94, T + 10, 566, T + 10, "#fff", 6, op=.8) + yol("M140 440H300M420 480H540", c="#6b7782", k=3)
    r = random.Random(3)
    s += "".join(el(r.gauss(320, 95), T - abs(r.gauss(0, 5)) - 2, r.uniform(1.6, 3.6), renk="#5b6066", c="none", k=0) for _ in range(110))
    for a, l, q, b in ((106, 74, -3, 11), (196, 46, 14, 13), (262, 60, -9, 14), (340, 34, 24, 14), (388, 66, 4, 11), (478, 52, -14, 15)): s += g(cokgen([(0, -9), (l, -9), (l + 6, -2), (l - 2, 3), (l + 3, 9), (4, 9), (-3, 2), (3, -3)], "#4a4f55", k=3.2) + cizgi(8, -4, l - 6, -4, "#9aa1a8", 3.5), a, T - b, 1, q)
    s += golge(690, y + 40, 130) + g(cekic(0, 0, 1.15, 0), 0, 0) .replace("translate(0,0) rotate(0) scale(1)", f"translate(640,{y}) rotate(-62) scale(1)", 1) if 0 else golge(675, y + 4, 60) + g(dik(-15, -330, 30, 260, "#c98f5a", 9, k=4) + dik(-18, -340, 36, 100, "#a8403a", 12, k=4) + cizgi(-6, -230, -6, -100, "#e8bd8f", 4) + yol("M-74 0V-58H-52L-44-66H40L50-54H72V-6H50L40 4H-44L-52-2z", "#8b98a4", k=4.5) + cizgi(-60, -46, 40, -46, "#d5dce1", 6), 675, y - 4)
    L.append(s)
    return paneller(L, w, h)
R["P71"] = f()

# ---- P70 yol benzetmesi
def ustaraba(x, y, renk, b=1, don=0):
    return g(dik(-21, -42, 42, 84, "#000", 12, c="none", k=0, op=.18, ek='transform="translate(5,6)"') + "".join(dik(a, q, 8, 18, "#23282d", 3, k=1.5) for a in (-25, 17) for q in (-30, 14)) + dik(-21, -42, 42, 84, renk, 12, k=3) + yol("M-16-14Q0-24 16-14L13 0H-13z", "#cfeaf7", k=2) + yol("M-13 20H13L15 30Q0 35-15 30z", "#cfeaf7", k=2) + dik(-13, 1, 26, 18, renk, 3, k=1.5) + el(-13, -38, 5, 3.4, "#fff6c4", k=1.5) + el(13, -38, 5, 3.4, "#fff6c4", k=1.5), x, y, b, don)
def ev(x, y, w=80, d="#f6e3c0", c="#c0563f"):
    h = w * .6; return golge(x, y + 2, w * .55) + dik(x - w/2, y - h, w, h, d) + cokgen([(x - w*.6, y - h), (x, y - h - w*.42), (x + w*.6, y - h)], c) + dik(x - w*.1, y - h*.62, w*.2, h*.62, "#8a5a36", k=2) + dik(x - w*.4, y - h*.72, w*.2, w*.18, "#bfe3f5", k=2) + dik(x + w*.2, y - h*.72, w*.2, w*.18, "#bfe3f5", k=2)
def f():
    w, h = 570, 760; L = []; rk = ["#d9483b", "#4f8fd0", "#f1b93a", "#ffffff", "#5fa653", "#8f86cf", "#e8853a", "#48b0b8"]
    def kasaba(y): return "".join(ev(a, y + b, 82, d, c) for a, b, d, c in ((66, 0, "#f6e3c0", "#c0563f"), (176, 0, "#dfe9f2", "#7a5c9a"), (286, 0, "#f2d5c4", "#8a5a36"), (396, 0, "#e2edcf", "#c0563f"), (506, 0, "#f6e3c0", "#4f7fae")))
    for i, rw in enumerate((348, 66, 150)):
        s = dik(0, 0, w, h, "#a5cc80", c="none", k=0) + "".join(yol(f"M{a} {b}q-5-14-9-19M{a} {b}q0-15 2-22M{a} {b}q5-12 10-17", c="#74a552", k=3) for a, b in ((40, 250), (530, 300), (60, 520), (520, 560), (34, 400), (545, 440)))
        X = w / 2; s += dik(X - rw/2, 90, rw, 600, "#5b6670", c="none", k=0) + cizgi(X - rw/2, 90, X - rw/2, 690, K, 4) + cizgi(X + rw/2, 90, X + rw/2, 690, K, 4)
        if i == 0:
            s += "".join(cizgi(X - rw/2 + 58 * k, 124, X - rw/2 + 58 * k, 660, "#fff", 4, "26 20") for k in range(1, 6)) + cizgi(X - rw/2 + 9, 90, X - rw/2 + 9, 690, "#f1c40f", 4) + cizgi(X + rw/2 - 9, 90, X + rw/2 - 9, 690, "#f1c40f", 4)
            for k in range(6):
                for q in range(4): s += ustaraba(X - rw/2 + 29 + 58 * k, 190 + q * 134 + (k * 53) % 70, rk[(k * 3 + q * 5) % 8], .86)
        elif i == 1:
            s += "".join(ustaraba(X, a, c, .86) for a, c in ((290, rk[1]), (400, rk[0]), (510, rk[2]))) + "".join(agac(a, b, 110) for a, b in ((110, 330), (460, 390), (130, 560), (440, 590)))
        else:
            s += cizgi(X, 124, X, 660, "#fff", 4, "26 20") + ustaraba(X - 36, 560, rk[1], .86) + ustaraba(X + 36, 580, rk[0], .86) + agac(90, 560, 110) + agac(490, 330, 110)
            r = random.Random(6); s += el(X, 420, 168, 74, "#000", "none", 0, .2)
            for a, b, q in ((-120, 440, 44), (-44, 456, 54), (46, 452, 58), (124, 438, 42), (-86, 392, 48), (0, 392, 62), (84, 390, 50), (-40, 340, 40), (40, 338, 44), (4, 300, 32)):
                p = [(X + a + q * math.cos(t) * r.uniform(.84, 1.12), b + q * .82 * math.sin(t) * r.uniform(.86, 1.1)) for t in (k * math.pi / 4 + .2 for k in range(8))]; p = [(round(m), round(n)) for m, n in p]
                s += cokgen(p, r.choice(["#a39a8e", "#b5ab9d", "#948b80"]), k=4) + yol(f"M{X+a-q*.5:.0f} {b-q*.3:.0f}L{X+a-q*.05:.0f} {b-q*.45:.0f}L{X+a+q*.4:.0f} {b-q*.2:.0f}M{X+a-q*.05:.0f} {b-q*.45:.0f}L{X+a+q*.05:.0f} {b+q*.15:.0f}", c="#6f675d", k=3)
        L.append(s + kasaba(112) + kasaba(740))
    return paneller(L, w, h)
R["P70"] = f()

# ---- P43 ampuller
def f():
    w, h, y = 860, 560, 480; L = []
    for i in (0, 1):
        s = masa(w, h, y, "#eceff1", "#dfe8ee") + golge(400, y + 5, 300)
        r = 150; gl = f"M{-62} 0C{-66} -66 {-r} -96 {-r} -210A{r} {r} 0 1 1 {r} -210C{r} -96 66 -66 62 0z"
        q = yol(gl, "#f3f8fb" if i == 0 else "#d9dee1", "none", 0)
        if i:
            c = _id(); e = _id(); q += f'<radialGradient id="{e}" gradientUnits="userSpaceOnUse" cx="0" cy="-200" r="170"><stop offset="0" stop-color="#6d7276" stop-opacity=".25"/><stop offset=".55" stop-color="#4a4e52" stop-opacity=".5"/><stop offset="1" stop-color="#16181a" stop-opacity=".92"/></radialGradient><clipPath id="{c}"><path d="{gl}"/></clipPath><g clip-path="url(#{c})">' + dik(-160, -370, 320, 380, f"url(#{e})", c="none", k=0) + "</g>"
        tc = "#5b6670" if i == 0 else "#20262b"
        q += yol("M-22 20V-60Q-22-76-12-80H12Q22-76 22-60V20z", "#dcecf5", k=3.5) + yol("M-12-70L-72-214M12-70L72-214M0-80V-170", c=tc, k=5) + el(0, -174, 5, renk=tc, k=1)
        if i == 0: q += yol("M-72-214" + "".join("q3-22 9-11q5 16 0 17q-6-1 3-6" for _ in range(12)), c="#2f3b4a", k=4.2)
        else: q += yol("M-72-214" + "".join("q3-22 9-11q5 16 0 17q-6-1 3-6" for _ in range(4)) + "q10 14 6 34", c="#0d1013", k=4.6) + yol("M72-214" + "".join("q-3-22-9-11q-5 16 0 17q6-1-3-6" for _ in range(4)) + "q-10 16-4 38", c="#0d1013", k=4.6)
        q += yol(gl, k=5) + yol("M-118-250Q-104-318-44-334", c="#fff", k=11, op=.85) + yol("M112-160Q120-190 118-214", c="#fff", k=7, op=.6)
        q += dik(-62, -8, 124, 98, "#b4bec5", 6, k=4.5) + "".join(yol(f"M-66 {a}Q0 {a+12} 66 {a-5}", c="#5b6670", k=5) for a in (14, 36, 58, 80)) + yol("M-52 90H52L26 116H-26z", "#30383f", k=4) + dik(-15, 114, 30, 14, "#c3ccd3", 5, k=3.5) + cizgi(-44, 4, -44, 80, "#fff", 7, op=.6)
        # yatık: cam solda, duy sağda masaya değiyor
        an = 105.5; s += g(q, 0, 0, 1, -90 + 15.5) if 0 else f'<g transform="translate(510,{y-106}) rotate({-90+17}) scale(1.2)">' + q + "</g>"
        L.append(s)
    return paneller(L, w, h)
R["P43"] = f()
if __name__ == "__main__": bas(__file__, R)
