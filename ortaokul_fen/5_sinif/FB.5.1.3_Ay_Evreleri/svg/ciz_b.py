"""FB.5.1.3 Ay evreleri, ikinci grup: P09 P16 P20 P22 P30 P47 P49"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def isikli(x, y, r, aci, koyu="#39414f"):
    """Aydınlık yarısı 'aci' yönüne (0 sağ, 90 aşağı) bakan top."""
    return el(x, y, r, renk=koyu, k=4) + g(f'<path d="M0 {-r}A{r} {r} 0 0 1 0 {r}z" fill="#fffdf0"/>', x, y, 1, aci) + el(x, y, r, renk="none", k=4)
def karanlik(w, h, renk="#2b3350", c="#38415f", a=90): return dik(0, 0, w, h, renk, c="none", k=0) + "".join(cizgi(x, 0, x, h, c, 2) for x in range(0, w, a)) + "".join(cizgi(0, y, w, y, c, 2) for y in range(0, h, a))
def lamba_ust(x, y, don=0, b=1):  # üstten masa lambası, ışığı +x yönüne
    return g(el(-34, 0, 34, renk="#4a5560", k=4) + dik(-34, -8, 40, 16, "#8b98a4", 3) + yol("M0-22L42-44V44L0 22z", "#d9443a", k=4) + yol("M42-40Q58 0 42 40z", "#fff3b0", "#c79a12", 3), x, y, b, don)
def koni(x, y, uz, a1, a2, op=.3): return f'<polygon points="{x},{y-a1} {x+uz},{y-a2} {x+uz},{y+a2} {x},{y+a1}" fill="#fff2a8" opacity="{op}"/>'
def p09():
    w, h, X, Y, r = 800, 680, 430, 340, 210
    zem = karanlik(w, h) 
    bas_ = g(cocuk_ust("#58a08c", "#5a3a22", kol="yan"), X, Y, .95, -90)
    a = zem + koni(125, Y, 700, 40, 330, .26) + el(X, Y, r, renk="none", c="#fff", k=4, ek='stroke-dasharray="14 12"') + bas_
    t = math.radians(-40); a += isikli(X + r * math.cos(t), Y + r * math.sin(t), 44, 180) + lamba_ust(82, Y) + yay_ok(X, Y, r + 74, r + 74, -30, -78, "#ffb52e", 11)
    b = zem + f'<polygon points="{X-60},{Y+190} {X-170},{Y-340} {X+430},{Y-340} {X+30},{Y+215}" fill="#fff2a8" opacity="0"/>'
    b = zem + el(X - 20, Y, 292, renk="none", c="#fff", k=4, ek='stroke-dasharray="14 12"'); lx, ly = X - 20 + 292 * math.cos(math.radians(150)), Y + 292 * math.sin(math.radians(150)); tx, ty = X + 130, Y; an = math.degrees(math.atan2(ty - ly, tx - lx))
    b += g(koni(0, 0, 700, 30, 300, .26), lx, ly, 1, an) + bas_ + isikli(tx, ty, 44, an + 180) + lamba_ust(round(lx), round(ly), an) + yay_ok(X - 20, Y, 330, 330, 158, 205, "#ffb52e", 11)
    return paneller([a, b], w, h)
R["P09"] = p09()
def ev(x, y, w, h, cati, duv, yanan, n=2, t=1):
    s = dik(x, y - h, w, h, duv, c="#10162a", k=4) + yol(f"M{x-16} {y-h}L{x+w/2} {y-h-70}L{x+w+16} {y-h}z", cati, "#10162a", 4) + dik(x + w * .72, y - h - 66, 20, 44, cati, 0, "#10162a", 3); L = [(x + w * (.18 + .4 * (i % n)), y - h + 26 + 62 * (i // n)) for i in range(n * (2 if h >= 128 else 1))]
    return s + "".join(dik(a, b, 34, 38, "#ffd96a" if i in yanan else "#1a2238", 2, "#10162a", 3) + cizgi(a + 17, b, a + 17, b + 38, "#10162a", 2) for i, (a, b) in enumerate(L))
def p16():
    w, h = 580, 640; L = []; G = [((0, 1, 2, 3), (0, 1, 3), (1, 2)), ((0, 2), (1, 3), (1,)), ((2,), (), ())]
    for i, (mx, my) in enumerate(((130, 110), (290, 235), (470, 292))):
        d, u = grad("#111a36", "#33446f"); s = d + dik(0, 0, w, h, u, c="none", k=0) + yildizlar(w, 400, 44, 4); a = G[i]
        s += isikli(mx, my, 52, 0, "#232c48").replace(f'stroke="{K}"', 'stroke="#3d4866"') + kirpdaire(mx, my, 50, "".join(el(mx + x, my + y, r_, renk="#d9d3b8", c="none", k=0) for x, y, r_ in ((18, -16, 8), (28, 12, 11), (12, 26, 5))))
        s += ev(20, 560, 160, 130, "#6d3f3a", "#7d6f78", a[0]) + ev(212, 560, 150, 100, "#46506e", "#8a7a6a", a[1]) + ev(400, 560, 160, 116, "#5d4a3a", "#6d7488", a[2]) + dik(0, 560, w, 80, "#2a3140", c="none", k=0) + cizgi(0, 560, w, 560, "#10162a", 4) + g(agac(0, 0, 130, "#2f5a3f"), 380, 566)
        L.append(s + "".join(dik(20 + j * 150, 604, 80, 9, "#8b94a0", 2, "none", 0) for j in range(4)))
    return paneller(L, w, h)
R["P16"] = p16()
def p20():
    W, H = 1560, 1000; X, Y, r = 840, 500, 350; q = random.Random(3)
    s = dik(0, 0, W, H, "#c79a68", c="none", k=0) + "".join(cizgi(0, y, W, y, "#a87c4c", 2.5) for y in range(0, H, 62)) + "".join(cizgi(x, y, x, y + 62, "#a87c4c", 2.5) for y in range(0, H, 62) for x in (q.randint(60, W) for _ in range(5)))
    s += f'<polygon points="60,250 1560,60 1560,940 60,750" fill="#fffbe0" opacity=".3"/>' + dik(0, 0, 44, H, "#e9dfcb", 0, k=4) + dik(4, 240, 44, 520, "#dff3fb", 0, k=5) + "".join(cizgi(4, y, 48, y, K, 5) for y in (370, 500, 630)) + dik(0, 226, 62, 16, "#fff", 2) + dik(0, 758, 62, 16, "#fff", 2)
    s += el(X, Y, r, renk="none", c="#fff", k=8, op=.9) + golge(X, Y + 60, 90) + el(X, Y, 66, renk="#8a5a36", k=4) + g(cocuk_ust("#e58a4c", "#2f2620", kol="yan"), X, Y, 1.15, 0)
    for i in range(8):
        t = math.radians(i * 45); x, y = round(X + r * math.cos(t)), round(Y + r * math.sin(t)); s += el(x + 6, y + 9, 60, renk="#000", c="none", k=0, op=.18) + isikli(x, y, 56, 180, "#17191d")
    return W, H, s
R["P20"] = p20()
def p22():
    w, h = 860, 720; L = []; by = 262  # baş merkezi
    for yuk in (0, 1):
        s = dik(0, 0, w, h, "#28304a", c="none", k=0) + dik(0, 620, w, 100, "#3a3346", c="none", k=0) + cizgi(0, 620, w, 620, "#141a2c", 4); x = 440; ly = by; bx, bj = 690, (by if not yuk else 96)
        # lamba
        lam = golge(110, 654, 70, .4) + yol("M58 654Q64 630 104 628H116Q156 630 162 654z", "#6b7782", k=4) + dik(104, ly + 34, 12, 596 - ly, "#aab4bc", 2)
        isin = ""
        for y2 in ((by - 130, by - 96, by + 96, by + 130) if not yuk else (bj - 30, bj, bj + 30)):
            X2 = 850 if not yuk else bx - 40; isin += cizgi(150, ly, X2, y2 if not yuk else bj + (y2 - bj), "#ffd84d", 4)
        if not yuk: isin += "".join(cizgi(150, ly, x - 48, y, "#ffd84d", 4) for y in (by - 26, by, by + 26)) + f'<polygon points="{x},{by-50} {x},{by+50} 860,{by+86} 860,{by-86}" fill="#0d1120" opacity=".6"/>'
        s += isin + lam + ampul(110, ly + 96, 48)
        el_ = (bx - 482 - 38 + 0, (bj + 46) - (654 - 326 * .98)) 
        s += g(kisi("#5b8fd0", "#3d4b66", "#4a2f1d", sol=(-14, 150), sag=(bx - x - 42 - 8, bj + 50 - (654 - 326)), bakis=1), x, 654)
        s += (el(bx, bj, 46, renk="#161b2b", c="#4a5474", k=4) if not yuk else isikli(bx, bj, 46, 180 - math.degrees(math.atan2(ly - bj, bx - 110)) , "#39414f"))
        L.append(s)
    return paneller(L, w, h)
R["P22"] = p22()
def pelerin(renk, sac, kiz=False, kol="on"): return cocuk_ust(renk, sac, kiz, kol) .replace("", "")
def pel(renk, koyu): return yol("M10-66Q-60-96-112-62Q-130 0-112 62Q-60 96 10 66Q-10 0 10-66z", renk, k=4) + yol("M-4-48Q-60-60-104-40M-14 0H-116M-4 48Q-60 60-104 40", c=koyu, k=4, op=.6)
def p30():
    W, H = 1800, 700; Y = 350; s = dik(0, 0, W, H, "#241c2c", c="none", k=0) + "".join(cizgi(0, y, W, y, "#382c42", 3) for y in range(0, H, 56)); X1, X2, X3 = 210, 850, 1330
    s += koni(X1 + 190, Y, 1410, 26, 260, .24) + el(X2, Y, X3 + 100 - X2, 0, "none", "none", 0)
    r = X3 - X2; i = yid(); s += f'<clipPath id="{i}"><rect width="{W}" height="{H}"/></clipPath><g clip-path="url(#{i})">' + el(X2, Y, r, renk="none", c="#fff", k=4, ek='stroke-dasharray="16 13"') + '</g>'
    s += g(pel("#f2c53d", "#a87d14") + cocuk_ust("#f2c53d", "#5a3a22"), X1, Y, 1.25) + dik(X1 + 96, Y - 17, 84, 34, "#4a5560", 6, k=4) + yol(f"M{X1+178} {Y-20}L{X1+206} {Y-36}V{Y+36}L{X1+178} {Y+20}z", "#8b98a4", k=4) + el(X1 + 206, Y, 9, 34, "#fff6c4", "#c79a12", 3)
    s += g(pel("#3f7fd0", "#1f4a86") + cocuk_ust("#3f7fd0", "#2f2620", kol="yan"), X2, Y, 1.25)
    s += g(pel("#9aa1a9", "#5a626b") + cocuk_ust("#9aa1a9", "#8a5a2c", True), X3 + 150, Y, 1.25, 180) + isikli(X3, Y, 76, 180, "#4a5064") + yol(f"M{X3-52} {Y-26}q8-20 26-28", c="#fff", k=6, op=0)
    return W, H, s
R["P30"] = p30()
def p47():
    W, H = 1640, 1000; X, Y = 820, 560; s = dik(0, 0, W, H, "#232b40", c="none", k=0) + "".join(yol(p, c="#3b4560", k=5) for p in (f"M200 0V{H}M{W-200} 0V{H}", f"M200 200H{W-200}M200 {H-40}H{W-200}")) + el(X, Y, 250, renk="none", c="#3b4560", k=5)
    s += koni(150, 640, 1500, 30, 420, .22).replace("640", "640") if False else koni(170, Y, 1480, 36, 470, .2)
    s += dik(20, Y - 46, 110, 92, "#4a5560", 10, k=5) + yol(f"M126 {Y-34}L176 {Y-56}V{Y+56}L126 {Y+34}z", "#8b98a4", k=5) + el(176, Y, 14, 54, "#fff6c4", "#c79a12", 4)
    s += isikli(X, Y, 112, 180, "#3a4154")
    d = 400
    for x, y, a, u, sc, kz, m, (mx, my) in ((X - d * .9, Y + d * .435, -26, "#e58a4c", "#5a3a22", 0, "yildiz", (X - d * .9 - 40, Y + d * .435 + 150)), (X, Y - d - 10, 90, "#58a08c", "#7a4a24", 1, "ucgen", (X - 150, Y - d - 10)), (X + d, Y, 180, "#8f78c8", "#2f2620", 0, "kare", (X + d, Y - 150))):
        s += g(cocuk_ust(u, sc, bool(kz), "yan"), x, y, 1.25, a) + el(mx, my, 48, renk="#fff", k=3) + sem(m, mx, my, 30)
    return W, H, s
R["P47"] = p47()
def p49():
    w, h = 820, 640; L = []
    for bul in (1, 0):
        d, u = grad("#0f1830", "#2c3d66"); s = d + dik(0, 0, w, h, u, c="none", k=0)
        if bul:
            s += dik(0, 0, w, 470, "#39435a", c="none", k=0); q = random.Random(2)
            for r_ in range(4):
                for i in range(6): s += g(bulut(0, 0, 1, ["#5b667d", "#4d586e", "#6a758b", "#566178"][(i + r_) % 4], "#323b50"), -20 + i * 170 + (85 if r_ % 2 else 0), 60 + r_ * 100, 1.25 + q.uniform(-.1, .2))
        else: s += yildizlar(w, 470, 210, 7) + "".join(yol(f"M{x} {y-9}L{x+2} {y-2}L{x+9} {y}L{x+2} {y+2}L{x} {y+9}L{x-2} {y+2}L{x-9} {y}L{x-2} {y-2}z", "#fff", "none", 0) for x, y in ((120, 90), (340, 60), (520, 170), (700, 100), (240, 230), (640, 290), (440, 330)))
        s += yol("M0 480Q200 440 420 470T820 450V640H0z", "#1c2a2c", "#0d1420", 4) + dik(0, 540, w, 100, "#4a4a56", c="none", k=0) + cizgi(0, 540, w, 540, "#0d1420", 4) + "".join(cizgi(x, 540, (x - 410) * 1.5 + 410, 640, "#383843", 2.5) for x in range(-200, 1100, 70)) + "".join(cizgi(0, y, w, y, "#383843", 2.5) for y in (562, 592))
        s += ev(30, 544, 130, 74, "#6d3f3a", "#7d6f78", (0,)).replace("h-70", "h-70") + ev(660, 544, 130, 74, "#46506e", "#8a7a6a", (1,))
        s += el(410, 590, 118, 28, "#6b7078", "#0d1420", 4) + el(410, 582, 94, 20, "#3f5f7f", "#0d1420", 3) + dik(396, 520, 28, 66, "#8b9098", 4, "#0d1420", 4) + el(410, 520, 40, 11, "#8b9098", "#0d1420", 4)
        L.append(s)
    return paneller(L, w, h)
R["P49"] = p49()
bas(__file__, R)
