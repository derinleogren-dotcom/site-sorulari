import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
PR = ("#d9b04a", "#f6de94", "#a67c1f")
def kilit(x, y, acik=True, tur=0, renk=PR, b=1):
    """(x,y) gövde ortası; çubuk y-150 hizasında."""
    d, u = grad(renk[1], renk[2], "x", renk[0]); kol = lambda p: yol(p, c=K, k=25) + yol(p, c="#c3ccd3", k=18) + yol(p, c="#fff", k=4, op=.5)
    s = ''
    s += g(kol("M-34-40V-108C-34-164 34-164 34-108V-64"), 0, -26 if acik else 0) if not acik else kol("M-34-40V-132C-34-188 34-188 34-132V-92")
    if tur in (0, 1): govde = dik(-62, -52, 124, 124, u, 16 if tur == 0 else 2, k=4)
    elif tur == 2: govde = d + el(0, 12, 68, 66, u, k=4)
    elif tur == 3: govde = yol("M-62-52H62V20Q56 60 0 84Q-56 60-62 20z", u, k=4)
    elif tur == 4: govde = yol("M-40-52H40L72 10L40 74H-40L-72 10z", u, k=4)
    else: govde = dik(-72, -52, 144, 96, u, 40, k=4)
    s += d + govde + yol("M-46-34V44" if tur < 2 else "M-40-30V24", c="#fff", k=7, op=.45)
    c = "#2b2118"
    s += {0: el(0, 0, 13, renk=c, c="none", k=0) + cokgen([(-7, 4), (7, 4), (12, 42), (-12, 42)], c, "none", 0), 1: dik(-6, -18, 12, 54, c, 2, "none", 0) + dik(-18, 2, 36, 12, c, 2, "none", 0), 2: el(0, 10, 18, renk=c, c="none", k=0) + dik(-26, 6, 52, 9, c, 2, "none", 0), 3: cokgen([(0, -18), (18, 14), (0, 46), (-18, 14)], c, "none", 0), 4: dik(-20, 0, 40, 14, c, 7, "none", 0) + dik(-5, 0, 10, 36, c, 2, "none", 0), 5: yol("M-16-14H16L6 6L16 26H-16L-6 6z", c, "none", 0)}[tur]
    return g(s, x, y, b)
def anahtar(x, y, b=1, don=0):
    """(x,y) dişli uç; gövde aşağı."""
    d, u = grad("#f6de94", "#a67c1f", "x", "#d9b04a")
    return g(d + yol("M-8 0L8 0V96H-8z", u) + dik(-15, 92, 30, 12, "#c79a3c", 3) + el(0, 142, 42, 40, u, k=3.5) + el(0, 146, 20, 18, "#fff", k=3), x, y, b, don)
def P17():
    w, h = 880, 510
    def panel(L, i):
        s = dik(0, 0, w, h, ["#e8f0f3", "#f3eee3"][i], c="none", k=0) + dik(-10, 76, w + 20, 26, "#8b98a4", 4, k=4) + cizgi(0, 84, w, 84, "#fff", 5, op=.55) + dik(24, 40, 22, 98, "#5b6770", 4) + dik(w - 46, 40, 22, 98, "#5b6770", 4)
        for j, (ac, tur, rk) in enumerate(L): x = 112 + j * 164; s += kilit(x, 268 if ac else 236, ac, tur, rk)
        return s
    ay = panel([(True, 0, PR)] * 5, 0) + anahtar(112, 290, .96)
    fk = panel([(False, 1, ("#6f9fc4", "#c3dcee", "#3d6a90")), (False, 2, ("#c9604a", "#f0a896", "#8a3423")), (True, 0, PR), (False, 3, ("#6aa765", "#b9dbb3", "#3c7038")), (False, 5, ("#9a86bd", "#d5c9ea", "#5f4c86"))], 1) + anahtar(112 + 2 * 164, 290, .96)
    return paneller([ay, fk], w, h)
R["P17"] = P17()
def kav(cx, y, tur):
    """Deniz suyu + kum + petrol. tur: 0 kalın, 1 ince, 2 birkaç damla."""
    w, h = 260, 330; L = cx - w / 2; r = random.Random(3 + tur); yz = y - 178
    s = golge(cx, y + 3, 150) + dik(L, y - h + 34, w, h - 34, "#eef6fa", 24, "none", 0) + yol(f"M{L+4} {yz}V{y-24}Q{L+4} {y-5} {L+26} {y-5}H{L+w-26}Q{L+w-4} {y-5} {L+w-4} {y-24}V{yz}z", "#9fd6e8", "none", 0) + yol(f"M{L+4} {y-52}Q{cx-60} {y-72} {cx} {y-54}T{L+w-4} {y-58}V{y-24}Q{L+w-4} {y-5} {L+w-26} {y-5}H{L+26}Q{L+4} {y-5} {L+4} {y-24}z", "#e6cf97", "#b79b5c", 2) + "".join(el(L + r.uniform(16, w - 16), y - r.uniform(12, 44), 2.6, 2, "#b08f4f", "none", 0) for _ in range(26))
    if tur < 2:
        t = [56, 22][tur]; s += yol(f"M{L+4} {yz-t}V{yz}Q{cx-60} {yz+8} {cx} {yz}T{L+w-4} {yz}V{yz-t}z", "#1f1a18", "#0d0b0a", 2) + el(cx, yz - t, w / 2 - 4, 11, "#3a312c", "#6b5c52", 2) + yol(f"M{L+40} {yz-t-1}q50-8 90-3", c="#a99a8c", k=4)
    else: s += el(cx, yz, w / 2 - 4, 11, "#b9e4f1", "#fff", 2.5) + "".join(el(cx + a, yz + b, q, q * .42, "#1f1a18", "#0d0b0a", 1.5) for a, b, q in ((-78, 1, 11), (-20, -4, 7), (34, 4, 13), (84, -1, 8)))
    s += dik(L, y - h + 34, w, h - 34, "none", 24, k=4.5) + el(cx, y - h + 34, w / 2 - 16, 13, "#f4fafc") + yol(f"M{cx-w/2+16} {y-h+34}v-22a{w/2-16} 13 0 0 1 {w-32} 0v22", "none", k=4) + el(cx, y - h + 12, w / 2 - 16, 13, "none", k=3.5)
    return s + cizgi(L + 22, y - h + 70, L + 22, y - 40, "#fff", 9, op=.65)
def P49():
    W, H = 1700, 1000; L = "".join
    s = dik(0, 0, W, H, "#e3ecf0", c="none", k=0) + dik(0, 400, W, 34, "#c99a6b", k=3) + dik(0, 434, W, 76, "#d3dfe5", c="none", k=0) + dik(0, 510, W, H, "#dfe8ec", c="none", k=0) + dik(0, 930, W, 70, "#c99a6b", k=3)
    for i in range(3): cx = W * (i + .5) / 3; s += kav(cx, 398, 0) + kav(cx, 928, i)
    # gündüz-gece döngüsü: zaman geçti
    for cx in (W / 3, W * 2 / 3): s += g(gunes(-62, 0, 24) + yol("M62-30A32 32 0 1 0 90 22A27 27 0 0 1 62-30z", "#f3e6a8", k=3) + ok(-16, 0, 30, 0, K, 7) , cx, 476)
    s += petri3(W / 3, 896, 96, 30, 14, ic=koloniler(96, 30, 10, 4, r=(4, 6), basik=.55)) + damlalik(W * 2 / 3 + 92, 912, 1.02, -88)
    return W, H, s
R["P49"] = P49()
def P51():
    W, H = 1760, 960; s = tezgah(W, H, 220, "#c08d5e", "#e9efe6", 50, damar=True); r = random.Random(12)
    def kap(x, y, t):
        a, b, h = 132, 104, 236; q = random.Random(t); P = f"M{x-a} {y-h}L{x-b} {y-8}Q{x-b} {y} {x-b+10} {y}H{x+b-10}Q{x+b} {y} {x+b} {y-8}L{x+a} {y-h}z"; T = y - h + 40
        s = golge(x, y + 3, 124) + yol(P, "#e8f2f6", k=4) + yol(f"M{x-a+13} {T}L{x-b+7} {y-12}Q{x-b+7} {y-6} {x-b+16} {y-6}H{x+b-16}Q{x+b-7} {y-6} {x+b-7} {y-12}L{x+a-13} {T}z", "#4b3425", "none", 0) + el(x, T, a - 13, 24, "#5d4230", "#2f2018", 2)
        s += "".join(el(x + q.uniform(-90, 90), T + q.uniform(34, 176), q.uniform(3, 7), q.uniform(2, 5), q.choice(["#6d4f3a", "#38261a", "#80644f"]), "none", 0) for _ in range(40))
        for i in range(3): dx = (-52, 4, 58)[i]; hh = 84 + q.randint(-6, 12); s += nohut(x + dx, T + (-4, 6, -2)[i], hh, q.randint(0, 99))
        for _ in range(9):  # kuru artık
            u, v, d = q.uniform(-94, 94), q.uniform(-13, 16), q.randint(0, 180)
            s += g(cizgi(-17, 0, 17, 0, "#6b4a1d", 7) + cizgi(-17, 0, 17, 0, "#d3a552", 4), x + u, T + v, 1, d // 4 - 20) if q.random() < .55 else g(el(0, 0, 13, 6, "#c98f3c", "#6b4a1d", 2) + cizgi(-10, 0, 10, 0, "#6b4a1d", 1.4), x + u, T + v, 1, d)
        s += solucan(x - 36, y - 118 + q.randint(-8, 8), .82, q.randint(-30, 30)) + solucan(x + 40, y - 62 + q.randint(-8, 8), .8, q.randint(140, 200), "M-50 0C-34 22-8 24 0 4S30-22 50-6")
        return s + yol(P, "none", k=4) + el(x, y - h, a, 22, "none", k=3.5) + cizgi(x - a + 26, y - h + 60, x - b + 22, y - 30, "#fff", 8, op=.55)
    for a in range(2):
        for b in range(3): s += kap(190 + b * 310 + a * 26, 500 + a * 370, a * 3 + b + 1)
    s += mezur(1130, 540, 84, 380, .55) + terazi(1440, 480, 300, 92) + cetvel(1120, 830, 580, 58, 30, don=-3)
    def eldiven(x, y, don):
        P = [("M-44 20L-58-46", 25), ("M-20 0L-28-88", 27), ("M8 0L10-96", 27), ("M34 6L46-78", 25), ("M44 50L88 6", 27), "M-56 10H46L56 60L46 128H-50z"]
        return g(sil(P, "#7fc4dc", 3) + yol("M-50 108H47", c="#3d7f97", k=3) + dik(-54, 118, 104, 20, "#5fa9c4", 6) + yol("M-20 6V40M10 6V40M34 8l-4 30", c="#3d7f97", k=2.5), x, y, .95, don)
    return W, H, s + eldiven(1290, 650, -14) + ayna(eldiven(1530, 650, -14), 1530)
def nohut(x, y, h, t):
    r = random.Random(t); s = yol(f"M{x} {y}q{r.randint(-6,6)}-{h/2} 0-{h}", c="#35683a", k=6) + yol(f"M{x} {y}q0-{h/2} 0-{h}", c="#6fb45e", k=3)
    for i in range(4):
        yy = y - h * (.34 + .2 * i); v = 1 if i % 2 else -1; L = 46 - i * 4; a = math.radians(-32); ux, uy = v * math.cos(a), math.sin(a)
        s += cizgi(x, yy, x + ux * L, yy + uy * L, "#35683a", 2.5) + "".join(g(el(0, 0, 8, 4.8, "#6fb45e", "#35683a", 1.5), x + ux * q + e * 5 * uy, yy + uy * q - e * v * 7 * abs(ux), 1, -32 * v + e * v * 40) for q in (14, 27, 40) for e in (-1, 1)) + el(x + ux * (L + 6), yy + uy * (L + 6), 7, 5, "#6fb45e", "#35683a", 1.5)
    return s + el(x, y - h - 4, 6, 9, "#6fb45e", "#35683a", 1.5)
R["P51"] = kirpy(P51(), 110, 960)
def piremini(x, y, don, b=1): return g(yol("M-12-3C-10-13 8-14 14-2C16 6 10 13 0 13C-10 13-14 6-12-3z", "#f4e7cf", "#6d5b45", 1.8) + yol("M10 10l9 10", c="#6d5b45", k=1.8) + yol("M-8-8q-10-10-18-8M-8-8q-8-14-16-18", c="#6d5b45", k=1.8) + el(-7, -3, 2.6, renk="#23262b", c="none", k=0) + el(2, 3, 3.5, renk="#c98f3c", c="none", k=0), x, y, b, don)
def supiresi(b=1):
    s = yol("M96 78C126 100 140 128 150 168", c="#8a7355", k=6)
    s += yol("M-70-96C-20-120 50-104 84-46C112 6 104 70 96 80C60 118-10 118-44 74C-66 46-74 24-84-4C-104-6-122-26-120-52C-116-84-96-92-70-96z", "#f6ead2", "#6d5b45", 4, .95) + yol("M-52-70C0-96 50-70 68-30C86 14 82 48 74 62C44 92 0 88-20 56C-36 30-44 10-52-14", "#fbf4e4", "#c9b48f", 3)
    s += yol("M-88-14C-60-24-44-6-40 20C-32 60 6 84 40 70C64 56 60 24 40 14", c="#b9893f", k=17) + yol("M-88-14C-60-24-44-6-40 20C-32 60 6 84 40 70C64 56 60 24 40 14", c="#8fa34a", k=9)
    s += "".join(el(x, y, 13, 12, "#cfd9a0", "#7d8a48", 2.5) for x, y in ((46, -34), (64, -10), (36, -8), (66, 18))) + el(14, -66, 17, 13, "#e2453c", "#8f150f", 3) + yol("M8-70q6-5 12-1", c="#fff", k=3)
    s += "".join(yol(f"M{-34+i*13} {4+i*13}q-14 6-18 20", c="#8a7355", k=3) for i in range(5))
    s += el(-88, -56, 15, renk="#23262b", c="#0d0f12", k=2) + el(-93, -61, 4.5, renk="#fff", c="none", k=0) + yol("M-116-34q-10 10-14 20", c="#6d5b45", k=4)
    for p in ("M-70-92C-96-130-108-150-140-164", "M-70-92C-66-130-76-160-90-184"): s += yol(p, c="#6d5b45", k=8) + yol(p, c="#f6ead2", k=4)
    s += "".join(yol(p, c="#6d5b45", k=2.4) for p in ("M-140-164l-34-4M-140-164l-30-20M-140-164l-16-32M-118-146l-32 6M-90-184l-26-22M-90-184l-6-32M-90-184l16-28M-80-160l26-14",)) + cizgi(-40, -92, 40, -84, "#fff", 5, op=.0)
    return g(s, 0, 0, b)
def P62():
    W, H = 1800, 860; s = tezgah(W, H, 330, "#46535e", "#d5e3e4", 46); r = random.Random(4)
    for k in range(5):
        x = 130 + k * 212; y = 520; q = []
        while len(q) < 9:
            p = (r.uniform(-62, 62), r.uniform(-128, -22))
            if all(math.hypot(p[0] - a, p[1] - b) > 32 for a, b in q): q.append(p)
        s += beher(x, y, 184, 230, .72, "#a9ddee", False, "".join(piremini(x + a, y + b, r.randint(-40, 200), .92) for a, b in q))
    # büyütülmüş görünüş
    bx, by, br = 1510, 268, 236; s += cizgi(1025, 428, bx - 170, by - 164, "#f4f7f8", 5) + cizgi(1025, 452, bx - 150, by + 183, "#f4f7f8", 5) + cizgi(1025, 428, bx - 170, by - 164, K, 2) + cizgi(1025, 452, bx - 150, by + 183, K, 2) + el(1022, 440, 24, renk="none", c="#c62828", k=5)
    s += el(bx, by, br, renk="#d3eef6", k=9) + g(supiresi(1.02), bx + 14, by + 22) + yol(f"M{bx-190} {by-90}A212 212 0 0 1 {bx-120} {by-172}", c="#fff", k=10, op=.8)
    # yağlı sıvı (damlalıklı şişe), bakteri kültürü, büyüteç, kronometre, defter
    s += golge(130, 762, 66) + dik(72, 636, 116, 124, "#b5742e", 14, k=4) + dik(77, 676, 106, 80, "#6b3d14", 10, "none", 0) + dik(98, 606, 64, 32, "#b5742e", 4, k=3.5) + dik(90, 584, 80, 28, "#2f3b4a", 5) + yol("M112 584C104 556 106 530 130 530S156 556 148 584z", "#c0392b") + cizgi(88, 660, 88, 742, "#fff", 7, op=.45)
    s += erlen(370, 760, 180, 206, .6, "#e6dfa9", ic="".join(el(a, b, 4, 3, "#c9bd72", "none", 0) for a, b in ((-40, -20), (-10, -36), (24, -22), (46, -14), (6, -60), (-26, -56), (20, -74), (-56, -12))))
    s += g(lup(0, 0, 72), 620, 630, 1, -48) + kronometre(910, 700, 72) + defter(1090, 600, 260, 180, "#5b8f6a", -4) + kalem(1240, 812, .9, -4, "#c0392b").replace("NONE", "")
    return W, H, s
R["P62"] = P62()
if __name__ == "__main__": bas(__file__, R)
