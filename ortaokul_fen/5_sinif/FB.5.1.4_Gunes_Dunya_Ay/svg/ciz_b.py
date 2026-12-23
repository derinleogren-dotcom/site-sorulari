"""FB.5.1.4 Güneş, Dünya, Ay; ikinci grup: P01 P15 P20 P43"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def iz(cx, cy, r, bos=(), c="#6b5c48", adim=30, b=1, sag=14, ters=-1):
    """Saat yönünün tersine (ters=-1) daire boyunca ayak izleri; bos: (başlangıç, bitiş) dereceleri çizilmez."""
    n = max(8, round(2 * math.pi * r / adim)); s = ""
    for i in range(n):
        a = i * 360 / n
        if any(u <= a <= v for u, v in bos): continue
        t = math.radians(a); R_ = r + (sag if i % 2 else -sag) * b; x, y = cx + R_ * math.cos(t), cy + R_ * math.sin(t)
        s += g(el(3, 0, 11, 6.5, c, "none", 0) + el(-13, 0, 6, 5.5, c, "none", 0), round(x, 1), round(y, 1), b, a + 90 * ters)
    return s
def sapkali(m, renk, ust, don, sr="#fff"):
    return cocuk_ust(ust, "#5a3a22", kol="yan") + el(-6, 0, 62, renk="#f7f1e2", k=4) + el(-6, 0, 50, renk="none", c="#c9b88f", k=3) + g(sem(m, 0, 0, 34, renk).replace('stroke="#fff"', f'stroke="{K}"'), -6, 0, 1, -don)
def p01():
    W, H = 1640, 1140; X, Y, r1, r2 = 760, 590, 430, 158; q = random.Random(5)
    s = dik(0, 0, W, H, "#e9e4da", c="none", k=0) + "".join(el(q.randint(0, W), q.randint(0, H), q.randint(40, 120), q.randint(20, 60), "#fbf9f4", "none", 0, .5) for _ in range(60)) + "".join(el(q.randint(0, W), q.randint(0, H), q.uniform(1, 3), renk="#b9b0a0", c="none", k=0) for _ in range(500))
    a = -32; bx, by = X + r1 * math.cos(math.radians(a)), Y + r1 * math.sin(math.radians(a)); ay = 40; cx, cy = bx + r2 * math.cos(math.radians(ay)), by + r2 * math.sin(math.radians(ay))
    s += iz(X, Y, r1, bos=((328 - 8, 328 + 8),), c="#7a6547") + iz(bx, by, r2, bos=((ay - 17, ay + 17),), c="#5f7387", adim=25, b=.72, sag=11)
    s += g(sapkali("yildiz", "#f2b92c", "#e0a04a", -90), X, Y, .86, -90) + g(sapkali("ucgen", "#3f7fd0", "#6fa0c8", a - 90), bx, by, .78, a - 90) + g(sapkali("daire", "#8b949d", "#a9b0b8", ay - 90), cx, cy, .7, ay - 90)
    return W, H, s
R["P01"] = p01()
def p15():
    W, H = 1500, 1060; X, Y, r, r2 = 660, 530, 390, 128; q = random.Random(3)
    s = dik(0, 0, W, H, "#9ccb7c", c="none", k=0) + "".join(ot(q.randint(0, W), q.randint(20, H), 14, 3, "#79b05a", i) for i in range(160)) + "".join(el(x, y, r_ * 1.1, renk="#000", c="none", k=0, op=.12) + yol(leke(x, y, r_, r_, i, 12, .09), "#4f9047", "#2f5f2c", 4) + yol(leke(x - r_ * .2, y - r_ * .2, r_ * .55, r_ * .5, i + 9, 10, .1), "#6fb062", "none", 0) for i, (x, y, r_) in enumerate(((90, 100, 90), (90, 960, 95), (1400, 90, 96), (1410, 980, 90))))
    s += el(X, Y, r + 78, renk="#e4d6b8", k=4) + el(X, Y, r - 78, renk="#b9d99a", k=4) + "".join(cizgi(X + (r - 76) * math.cos(t), Y + (r - 76) * math.sin(t), X + (r + 76) * math.cos(t), Y + (r + 76) * math.sin(t), "#cbb88f", 2) for t in (i * math.pi / 24 for i in range(48)))
    # fıskiye
    s += el(X, Y, 172, renk="#b9b4a8", k=5) + el(X, Y, 142, renk="#6fbbe4", k=4) + el(X, Y, 104, renk="none", c="#fff", k=3, op=.7) + el(X, Y, 122, renk="none", c="#fff", k=3, op=.45) + el(X, Y, 62, renk="#c9c4b8", k=4) + el(X, Y, 44, renk="#8fd0f0", k=3) + "".join(yol(f"M{X} {Y}Q{X+46*math.cos(t):.0f} {Y+46*math.sin(t):.0f} {X+92*math.cos(t+.1):.0f} {Y+92*math.sin(t+.1):.0f}", c="#fff", k=7, op=.9) + el(X + 96 * math.cos(t + .1), Y + 96 * math.sin(t + .1), 7, renk="#fff", c="#5aa0c8", k=1.5) for t in (i * math.pi / 5 for i in range(10))) + el(X, Y, 12, renk="#e9f6fb", k=3)
    # adam sağda, yukarı yürüyor (saat yönünün tersi)
    ax, ay_ = X + r, Y; s += yay_ok(X, Y, r, r, -24, -100, "#1f5fc0", 18, 58)
    s += el(ax, ay_, r2, renk="none", c="#fff", k=3, ek='stroke-dasharray="9 9"')
    s += g(cocuk_ust("#e58a4c", "#4a3426", kol="yan"), ax, ay_, .92, -90)
    # köpek: çemberin sağ-altında; saat yönünde ilerler (yukarıdan: sağdan aşağıya)
    kopek = "".join(kn(f"M{x} {t*14}L{x+12} {t*30}", "#9a6236", 11, 3) for x in (-32, 22) for t in (-1, 1)) + kn("M-48 0Q-72-14-84 4", "#9a6236", 9, 3) + yol("M-50-20Q0-30 38-18Q50 0 38 18Q0 30-50 20Q-62 0-50-20z", "#a86c3c", k=3.5) + yol("M36-20Q62-26 78-9Q84 0 78 9Q62 26 36 20Q28 0 36-20z", "#b97a46", k=3.5) + yol("M44-18Q34-38 50-40Q60-34 56-20zM44 18Q34 38 50 40Q60 34 56 20z", "#7a4a26", k=3) + el(80, 0, 6, renk="#2b1d14", k=1) + yol("M-8-26V26", c="#d63a2f", k=0)
    t = 60; kx, ky = ax + r2 * math.cos(math.radians(t)), ay_ + r2 * math.sin(math.radians(t)); s += yay_ok(ax, ay_, r2, r2, t + 62, t + 185, "#d32f2f", 13, 44) + g(kopek, kx, ky, .78, t + 90)
    return W, H, s
R["P15"] = p15()
def p20():
    w, h, r = 820, 860, 290; L = []; X, Y = 410, 440
    for sol in (1, 0):
        q = random.Random(4 + sol); s = dik(0, 0, w, h, "#a9d38a", c="none", k=0) + "".join(ot(q.randint(0, w), q.randint(20, h), 13, 3, "#86ba68", i) for i in range(90)) + el(X, Y, r, renk="none", c="#fff", k=5, ek='stroke-dasharray="13 13"')
        s += el(X + 8, Y + 12, 104, renk="#000", c="none", k=0, op=.13) + yol(leke(X, Y, 104, 104, 7, 14, .08), "#4f9047", "#2f5f2c", 5) + yol(leke(X - 16, Y - 16, 68, 64, 9, 12, .1), "#68ab5a", "none", 0) + yol(leke(X - 26, Y - 28, 34, 30, 3, 10, .1), "#85c274", "none", 0) + el(X, Y, 11, renk="#8a6242", k=3)
        for a in (0, -90, 180, 90):
            x, y = X + r * math.cos(math.radians(a)), Y + r * math.sin(math.radians(a)); s += g(cocuk_ust("#5b8fd0", "#5a3a22", kol="yan", sapka="#e5533d"), x, y, 1.02, a + 180 if sol else 0)
        L.append(s + el(62, 62, 44, renk="#fff", k=3) + sem("yildiz" if sol else "ucgen", 62, 62, 28))
    return paneller(L, w, h)
R["P20"] = p20()
def p43():
    w, h = 860, 700; hal = duvar(w, h, "#e9e2d2") + dik(0, 560, w, 140, "#b9c4c9", c="none", k=0) + dik(0, 545, w, 16, "#8a9aa3", 0, k=3) + "".join(cizgi(x, 560, (x - 430) * 1.35 + 430, 700, "#9aa8b0", 2.5) for x in range(-100, 1000, 110))
    a = hal + dik(98, 76, 676, 400, "#000", 4, "none", 0, .12) + dik(90, 66, 676, 400, "#1f2a4d", 4, k=5) + yildizlar(660, 390, 36, 3).replace('cx="', 'transform="translate(96,70)" cx="')
    a += gunes_dilim(300, 266, 150) + dunya(560, 266, 34, 20, 15, bulut=False) + ay(676, 266, 10, 4, k=2, deniz=False) + "".join(el(x, y, 9, renk="#d63a2f", k=2.5) for x, y in ((108, 84), (748, 84), (108, 448), (748, 448)))
    b = hal + golge(430, 664, 300, .2) + "".join(dik(x, 560, 26, 110, "#8a6242", 3, k=4) for x in (120, 714)) + dik(70, 526, 720, 38, "#c99a6b", 5, k=5); r = 58
    b += golge(330, 528, 110) + yol("M230 526Q236 496 300 492H360Q424 496 430 526z", "#4a5560", k=4) + dik(322, 250, 16, 246, "#c9a23a", 2, k=3.5) + dik(300, 398, 60, 30, "#d9b25a", 6, k=4)
    b += ampul(330, 292, r, True).replace("", "") if False else el(330, 206, r * 1.7, renk="#ffe36b", c="none", k=0, op=.35) + dik(312, 252, 36, 34, "#aab4bc", 4, k=3) + el(330, 206, r, renk="#ffe36b", k=4) + yol("M318 262L308 206l11 10 11-10 11 10 11-10-10 56", c="#c77d1a", k=3)
    # ana kol: mavi top; ikinci kol mavi topun altından
    b += kn("M356 413H600V330", "#c9a23a", 11, 3) + dik(582, 344, 36, 24, "#d9b25a", 5, k=3.5) + kn("M600 356H716V268", "#c9a23a", 9, 3)
    d1, u1 = grad("#a9d2ff", "#1f5fb0", "r", "#3f86d8"); d2, u2 = grad("#ffffff", "#7d868f", "r", "#b4bcc4"); b += d1 + d2 + el(600, 272, r, renk=u1, k=4) + el(716, 210, r, renk=u2, k=4)
    b += yay_ok(330, 440, 150, 34, 165, 40, "#d32f2f", 9, 30) + yay_ok(640, 392, 110, 22, 160, 30, "#d32f2f", 8, 26)
    return paneller([a + el(48, 44, 36, renk="#fff", k=3) + sem("yildiz", 48, 44, 23), b + el(48, 44, 36, renk="#fff", k=3) + sem("ucgen", 48, 44, 23)], w, h)
R["P43"] = p43()
bas(__file__, R)
