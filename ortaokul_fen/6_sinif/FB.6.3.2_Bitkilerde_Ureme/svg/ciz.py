import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
R = {}
def _bez(P, kapali=True):
    n = len(P); q = lambda i: P[i % n] if kapali else P[max(0, min(n - 1, i))]
    return [(q(i), tuple(q(i)[j] + (q(i+1)[j] - q(i-1)[j]) / 6 for j in (0, 1)), tuple(q(i+1)[j] - (q(i+2)[j] - q(i)[j]) / 6 for j in (0, 1)), q(i+1)) for i in range(n if kapali else n - 1)]
def eg(P, renk="none", c=K, k=3, op=1, kapali=True, ek=""):
    """Noktalardan geçen yumuşak eğri."""
    B = _bez(P, kapali); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return yol(d + ("z" if kapali else ""), renk, c, k, op, ek)
def ornek(P, adim=12, kapali=True):
    """Eğri boyunca (x, y, normal açısı) örnekleri."""
    L = []
    for a, b, c, d in _bez(P, kapali):
        m = max(1, round(math.dist(a, d) / adim))
        for i in range(m):
            t = i / m; u = 1 - t
            x, y = (u**3*a[j] + 3*u*u*t*b[j] + 3*u*t*t*c[j] + t**3*d[j] for j in (0, 1))
            dx, dy = (3*u*u*(b[j]-a[j]) + 6*u*t*(c[j]-b[j]) + 3*t*t*(d[j]-c[j]) for j in (0, 1)); L.append((x, y, math.atan2(dy, dx) - math.pi / 2))
    return L
def icinde(P, x, y):
    s = False; n = len(P)
    for i in range(n):
        (a, b), (c, d) = P[i], P[i - 1]
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a: s = not s
    return s
def benek(P, n, tohum=1, r=(2, 5), renk="#000", op=.2, pay=.9):
    """Kapalı şeklin içine rastgele tanecik."""
    q = random.Random(tohum); X = [a for a, b in P]; Y = [b for a, b in P]; cx, cy = sum(X) / len(X), sum(Y) / len(Y); s = ""
    I = [(cx + (a - cx) * pay, cy + (b - cy) * pay) for a, b in P]
    while n:
        x, y = q.uniform(min(X), max(X)), q.uniform(min(Y), max(Y))
        if icinde(I, x, y): s += el(round(x), round(y), round(q.uniform(*r), 1), renk=renk, c="none", k=0, op=op); n -= 1
    return s
def kirp(P, ic):
    i = _id2(); B = _bez(P); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return f'<clipPath id="{i}"><path d="{d}z"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
_m = [0]
def _id2(): _m[0] += 1; return f"k{_m[0]}"

def tac(l, w, c1, c2, cc, uc=.0, damar=5, x=0, y=0, don=0, orta=.55):
    """Taç yaprak: dip (0,0), uç (0,-l)."""
    d, u = grad(c1, c2); a = w / 2
    p = f"M0 0C{-a*.5:.0f} {-l*.12:.0f} {-a*1.1:.0f} {-l*(orta-.2):.0f} {-a:.0f} {-l*orta:.0f}C{-a*.9:.0f} {-l*.85:.0f} {-a*.35:.0f} {-l*.95:.0f} 0 {-l}C{a*.35:.0f} {-l*.95:.0f} {a*.9:.0f} {-l*.85:.0f} {a:.0f} {-l*orta:.0f}C{a*1.1:.0f} {-l*(orta-.2):.0f} {a*.5:.0f} {-l*.12:.0f} 0 0z"
    s = d + yol(p, u, cc, 4) + yol(f"M0 {-l*.06:.0f}V{-l*.9:.0f}", c=cc, k=3, op=.55)
    for i in range(1, damar // 2 + 1):
        t = a * .36 * i
        for f in (-1, 1): s += yol(f"M{f*3} {-l*.12:.0f}C{f*t*1.2:.0f} {-l*.35:.0f} {f*t*1.3:.0f} {-l*.6:.0f} {f*t*.6:.0f} {-l*(.88-.06*i):.0f}", c=cc, k=2, op=.4)
    return g(s, x, y, 1, don)
def bascik(x, y, don=0, b=1, renk="#f2c230", koyu="#a8780f", l=62):
    s = el(-9, 0, 12, l / 2, renk, koyu, 3) + el(9, 0, 12, l / 2, renk, koyu, 3) + cizgi(0, -l * .4, 0, l * .4, koyu, 2.5)
    q = random.Random(int(x + y)); s += "".join(el(q.randint(-17, 17), q.randint(-int(l * .42), int(l * .42)), 2.2, renk="#fff2b0", c="none", k=0) for _ in range(14))
    return g(s, x, y, b, don)

# ---------------------------------------------------------------- P01 çiçek kesiti
W, H = 1500, 940; cx = 750
s = duvar(W, H, "#f3f7f1")
s += yol(f"M{cx-17} 940C{cx-14} 900 {cx-20} 860 {cx-26} 820H{cx+26}C{cx+20} 860 {cx+14} 900 {cx+17} 940z", "#78ab5c", "#35683a", 4)
pk = ("#f4a3c2", "#fbdbe6", "#b1527c")
s += tac(640, 250, *pk, x=cx, y=745)
s += tac(640, 250, *pk, x=cx - 14, y=750, don=-37) + tac(640, 250, *pk, x=cx + 14, y=750, don=37)
s += tac(560, 210, "#ee8fb3", "#f9cfde", "#b1527c", x=cx - 30, y=764, don=-66) + tac(560, 210, "#ee8fb3", "#f9cfde", "#b1527c", x=cx + 30, y=764, don=66)
for f in (-1, 1):
    s += g(yol("M0 0C-34 -40 -40 -130 0 -200C36 -130 34 -40 0 0z", "#6da552", "#35683a", 4) + yol("M0-14V-178", c="#35683a", k=2.5), cx + f * 26, 792, 1, f * 96)
s += yol(f"M{cx-70} 762Q{cx-64} 812 {cx-26} 824H{cx+26}Q{cx+64} 812 {cx+70} 762Q{cx} 786 {cx-70} 762z", "#8fc06f", "#35683a", 4)
sf = [(-292, 330, -26), (-158, 262, -13), (158, 262, 13), (292, 330, 26)]
for dx, y, a in sf:
    f = 1 if dx > 0 else -1; d = f"M{cx+f*52} 770C{cx+f*66} 620 {cx+dx*.72:.0f} 470 {cx+dx} {y+26}"
    s += yol(d, c="#9a8c6a", k=13) + yol(d, c="#fffdf3", k=7) + bascik(cx + dx, y, a, 1.25)
s += yol(f"M{cx-13} 610C{cx-9} 500 {cx-9} 380 {cx-14} 272H{cx+14}C{cx+9} 380 {cx+9} 500 {cx+13} 610z", "#b9d98f", "#35683a", 4)
s += eg([(cx-58, 262), (cx-44, 238), (cx, 232), (cx+44, 238), (cx+58, 262), (cx+28, 282), (cx, 286), (cx-28, 282)], "#d7dc78", "#35683a", 4) + "".join(el(cx + x, 252 + y, 4, renk="#f4f7c4", c="#8c9440", k=1.5) for x, y in ((-34, 0), (-18, -6), (0, 2), (18, -6), (34, 0), (-8, 14), (12, 14)))
s += yol(f"M{cx-15} 604C{cx-70} 628 {cx-78} 730 {cx-44} 782Q{cx} 800 {cx+44} 782C{cx+78} 730 {cx+70} 628 {cx+15} 604z", "#7fb65a", "#35683a", 5)
s += yol(f"M{cx} 636C{cx-46} 652 {cx-50} 726 {cx-28} 764Q{cx} 774 {cx+28} 764C{cx+50} 726 {cx+46} 652 {cx} 636z", "#d9edbd", "#5b8f45", 3) + cizgi(cx, 640, cx, 770, "#5b8f45", 5)
for i, y in enumerate((668, 702, 738)):
    for f in (-1, 1): s += cizgi(cx, y, cx + f * 12, y, "#5b8f45", 3) + el(cx + f * 22, y, 12, 14, "#ffffff", "#7c9a62", 3)
s += isaret("yildiz", 1330, 150, cx + 292 + 6, 318, 34) + isaret("ucgen", 170, 130, cx - 36, 256, 34) + isaret("daire", 1420, 420, cx + 420, 520, 30) + isaret("kare", 230, 868, cx - 150, 810, 32)
R["P01"] = (1680, H, duvar(1680, H, "#f3f7f1") + g(s, 90))

# ---------------------------------------------------------------- P08 kiraz
W8, H8 = 500, 620
def dal():
    s = duvar(W8, H8, "#e3f1f8")
    s += yol("M-10 630C30 480 14 330 44 190C54 130 40 60 60-10H104C92 80 100 140 88 200C66 330 84 480 60 630z", "#8d6546", K, 4) + "".join(yol(f"M{a} {b}q14-6 26 2", c="#5e4028", k=3) for a, b in ((30, 420), (44, 260), (62, 90), (28, 540), (52, 330)))
    return s + eg([(66,420),(98,404),(114,424),(98,446),(68,450)], "#7a5539", K, 3) + g(yaprak(0, 0, 150, 0, "#6fae58"), 88, 150, 1, 62)
sap = lambda d: yol(d, c="#35683a", k=15) + yol(d, c="#8fbf62", k=9)
def cicek(asama):
    """(0,0) sapın çiçeğe girdiği yer; yukarı doğru, kesit."""
    b = 1 if asama == 1 else 1.4; s = ""
    if asama == 1:
        for a, l in ((0, 190), (-42, 196), (42, 196), (-78, 176), (78, 176)): s += tac(l, 140, "#ffffff", "#f7e9ef", "#b58a9b", x=0, y=-62, don=a, damar=3, orta=.62)
        F = [(-112,-196,-22),(-70,-232,-12),(-30,-246,-4),(34,-246,5),(72,-230,12),(112,-194,22)]; fc, bc = "#fffdf3", ("#f2c230", "#a8780f")
    else:
        s += tac(170, 120, "#fbf4ee", "#e8d8cf", "#a58a83", x=-20, y=-66, don=-72, damar=3, orta=.62) + tac(150, 100, "#fbf4ee", "#e8d8cf", "#a58a83", x=24, y=-66, don=98, damar=3, orta=.62)
        F = [(-128,-150,-60),(-92,-196,-34),(-46,-214,20),(50,-212,-20),(98,-188,40),(130,-140,70)]; fc, bc = "#c9a878", ("#9a6b38", "#5e3d1c")
    for x, y, a in F:
        d = f"M{x*.36:.0f} -64C{x*.5:.0f} -110 {x*.86:.0f} {y*.7:.0f} {x} {y}"; s += yol(d, c="#8c7a56", k=7) + yol(d, c=fc, k=3.5) + bascik(x, y, a, .5 if asama == 1 else .4, *bc)
    for f in (-1, 1): s += g(yol("M0 0C-14-16-16-50 0-74C16-50 14-16 0 0z", "#6da552" if asama == 1 else "#a3a05a", "#35683a", 3), f * 40, -56, 1, f * (112 if asama == 1 else 138))
    # çanak (kesit) ve yumurtalık
    s += yol("M-10 4C-44-6-56-40-50-74L-38-70C-40-44-26-22 0-20C26-22 40-44 38-70L50-74C56-40 44-6 10 4z", "#8fbf62", "#35683a", 3.5)
    r = 27 * b; oy = -22 - r * 1.12
    s += yol(f"M-6 {oy-r*.9}C-4 {-150} -5 -170 -7 -200H7C5 -170 4 -150 6 {oy-r*.9}z", "#b9d98f" if asama == 1 else "#c2b070", "#35683a", 3) + el(0, -203, 17, 9, "#d7dc78" if asama == 1 else "#a8925a", "#35683a", 3)
    s += eg([(0,oy-r*1.15),(-r*.8,oy-r*.7),(-r,oy+r*.2),(-r*.6,oy+r*.95),(0,oy+r*1.15),(r*.6,oy+r*.95),(r,oy+r*.2),(r*.8,oy-r*.7)], "#6fae4e", "#35683a", 4) + el(0, oy + 1, r * .62, r * .74, "#d9edbd", "#5b8f45", 2.5)
    s += cizgi(0, oy + r * .7, 0, oy + r * .3, "#5b8f45", 3) + (el(0, oy + 2, 8, 10, "#ffffff", "#7c9a62", 2.5) if asama == 1 else el(0, oy + 2, 14, 19, "#e6cf9a", "#8a6535", 3))
    return s
p1 = dal() + sap("M92 424C170 420 262 470 286 352") + g(cicek(1), 288, 350, 1.12)
p2 = dal() + sap("M92 424C170 420 262 470 286 352") + g(cicek(2), 288, 350, 1.12) + g(tac(120, 88, "#fbf4ee", "#eadbd2", "#a58a83", damar=3, orta=.62), 380, 560, 1, 100) + g(tac(110, 84, "#fbf4ee", "#eadbd2", "#a58a83", damar=3, orta=.62), 180, 590, 1, 60) + g(tac(104, 80, "#fbf4ee", "#eadbd2", "#a58a83", damar=3, orta=.62), 410, 470, 1, 24)
d1, u1 = grad("#e23b3f", "#a5161f", "r"); d2, u2 = grad("#f58a7c", "#d8483f", "r"); d3, u3 = grad("#e2bd86", "#b1814a", "r")
ki = [(300,254),(236,238),(178,276),(160,354),(188,438),(250,488),(300,496),(350,488),(412,438),(440,354),(422,276),(364,238)]
kii = [(300+(a-300)*.86, 366+(b-366)*.86) for a, b in ki]
p3 = dal() + sap("M92 424C150 380 150 96 236 96C300 98 304 180 300 256") + d1 + d2 + d3 + eg(ki, u1, "#6e0f16", 5) + eg(kii, u2, "#b52a2c", 3)
p3 += "".join(yol(f"M{300+70*math.cos(a):.0f} {372+78*math.sin(a):.0f}L{300+106*math.cos(a):.0f} {372+104*math.sin(a):.0f}", c="#fbb4a4", k=3, op=.8) for a in [i * math.pi / 9 + .1 for i in range(18)])
p3 += eg([(300,302),(258,322),(242,372),(262,424),(300,442),(338,424),(358,372),(342,322)], u3, "#6b4522", 5) + yol("M272 340C262 366 264 396 282 418M322 326C338 356 338 392 322 418", c="#8a6035", k=3, op=.7) + yol("M180 330C184 300 200 280 222 268", c="#fff", k=8, op=.65)
R["P08"] = paneller([p1, p2, p3], W8, H8)

# ---------------------------------------------------------------- P23 domates ve havuç
W, H = 1600, 720
s = duvar(W, H, "#dfe7ea") + "".join(cizgi(x, 0, x, H, "#cbd6da", 4) for x in range(80, W, 240)) + "".join(cizgi(0, y, W, y, "#cbd6da", 4) for y in range(120, H, 240))
s += dik(38, 48, W - 64, H - 74, "#000", 44, c="none", k=0, op=.14) + dik(28, 32, W - 56, H - 68, "#d9ab74", 44, k=5) + dik(46, 50, W - 92, H - 104, "none", 34, c="#c08d55", k=3)
q = random.Random(2)
for y in range(90, H - 70, 44): s += yol(f"M70 {y}q{q.randint(200,500)} {q.randint(-20,20)} 740 0t720 {q.randint(-8,8)}", c="#c08d55", k=3, op=.55)
def domates_kesit(x, y, r):
    d, u = grad("#f0584a", "#cf2a24", "r"); s = d + el(x + 10, y + 16, r * 1.02, r, "#000", "none", 0, .2) + eg([(x + r * (1 + .025 * math.cos(5 * a)) * math.cos(a), y + r * (.97 + .025 * math.cos(5 * a)) * math.sin(a)) for a in [i * math.pi / 12 for i in range(24)]], "#c9221d", "#6e1512", 5) + el(x, y, r * .93, r * .9, u, "none", 0)
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5; f = lambda rr, da: (x + r * rr * math.cos(a + da), y + r * rr * .97 * math.sin(a + da))
        P = [f(.26, -.3), f(.52, -.5), f(.76, -.42), f(.8, 0), f(.76, .42), f(.52, .5), f(.26, .3), f(.22, 0)]; s += eg(P, "#b9581f", "#a02a18", 3) + eg([f(.3, -.2), f(.54, -.4), f(.72, -.34), f(.75, 0), f(.72, .34), f(.54, .4), f(.3, .2)], "#e08a35", "none", 0, .8)
        for rr, da in ((.4, -.26), (.4, .26), (.56, -.34), (.56, .02), (.56, .36), (.7, -.2), (.7, .2)):
            X, Y = f(rr, da); s += g(yol("M0-15C9-6 10 8 0 13C-10 8-9-6 0-15z", "#f8e9b8", "#a87c32", 2.5), round(X), round(Y), r / 210, math.degrees(a + da) - 90)
    return s + el(x, y, r * .2, r * .19, "#f59a84", "none", 0) + yol(f"M{x-r*.8} {y-r*.36}A{r*.88} {r*.88} 0 0 1 {x-r*.36} {y-r*.8}", c="#fff", k=8, op=.5)
s += domates_kesit(420, 356, 226)
# arkada öteki yarım: kabuk tarafı
dd, uu = grad("#f4685a", "#bf211d", "r")
def havuc(y, t):
    d, u = grad("#f59a3c", "#e0701c"); s = d
    P = [(860,y),(872,y-50),(910,y-72),(1000,y-70),(1140,y-56),(1290,y-36),(1420,y-14),(1478,y+2),(1420,y+14),(1290,y+36),(1140,y+56),(1000,y+70),(910,y+72),(872,y+50)]
    s += eg([(a + 8, b + 14) for a, b in P], "#000", "none", 0, .18) + eg(P, "#d9651a", "#8a3d0c", 5) + eg([(1165 + (a - 1165) * .97, y + (b - y) * .86) for a, b in P], u, "none", 0)
    s += eg([(880,y),(892,y-20),(1000,y-24),(1200,y-16),(1380,y-5),(1440,y+1),(1380,y+6),(1200,y+17),(1000,y+24),(892,y+20)], "#fbc277", "#e58a32", 3)
    s += "".join(cizgi(x, y - 26 + (x - 900) * .016, x + 8, y - 44 + (x - 900) * .045, "#e58a32", 2, op=.8) + cizgi(x, y + 26 - (x - 900) * .016, x + 8, y + 44 - (x - 900) * .045, "#e58a32", 2, op=.8) for x in range(920, 1340, 34))
    for a, l in ((-34, 62), (-12, 84), (10, 78), (30, 58)): s += g(yol(f"M0 6C-7 {-l*.4} -6 {-l*.8} -2 {-l}H4C7 {-l*.8} 7 {-l*.4} 0 6z", "#6fae58", "#35683a", 3), 868, y + a * .3, 1, -90 + a)
    return s
s += havuc(244, 1) + havuc(468, 2)
R["P23"] = (W, H, s)

# ---------------------------------------------------------------- P33 elmalar
W3, H3 = 500, 700
def elma(P, x, y, sx, sap_x=0):
    d, u = grad("#f27563", "#c22a2a", "r"); q = random.Random(3); P = [(a * sx, b * sx) for a, b in P]
    s = golge(0, 119 * sx, 100 * sx, .22) + yol(f"M{sap_x} {-104*sx:.0f}C{sap_x+4} {-130*sx:.0f} {sap_x+8} {-150*sx:.0f} {sap_x+20} {-168*sx:.0f}", c="#4d3421", k=11) + yol(f"M{sap_x} {-104*sx:.0f}C{sap_x+4} {-130*sx:.0f} {sap_x+8} {-150*sx:.0f} {sap_x+20} {-168*sx:.0f}", c="#8d6546", k=6)
    s += d + eg(P, u, "#6e1512", 4) + kirp(P, "".join(yol(f"M{sap_x+i*8} {-100*sx:.0f}C{i*34*sx:.0f} {-60*sx:.0f} {i*36*sx:.0f} {40*sx:.0f} {i*14*sx:.0f} {120*sx:.0f}", c="#f9b36b", k=3, op=.45) for i in (-3, -2, -1, 0, 1, 2, 3))) + yol(f"M{sap_x-34*sx:.0f} {-100*sx:.0f}Q{sap_x} {-74*sx:.0f} {sap_x+34*sx:.0f} {-100*sx:.0f}", c="#6e1512", k=4)
    s += g(yaprak(0, 0, 70 * sx, 0, "#6fae58"), sap_x + 8, -140 * sx, 1, 68) + yol(f"M{(P[3][0]+18*sx):.0f} {-34*sx:.0f}C{(P[3][0]+18*sx):.0f} {-58*sx:.0f} {(P[3][0]+28*sx):.0f} {-72*sx:.0f} {(P[3][0]+42*sx):.0f} {-78*sx:.0f}", c="#fff", k=9, op=.6)
    return g(s, x, y)
def elma_kesit(P, x, y, sx, cek, ox=0):
    P = [(a * sx, b * sx) for a, b in P]; d, u = grad("#fffbe8", "#f3e4ad", "r"); mx = sum(a for a, b in P) / len(P)
    s = eg([(a + 6, b + 10) for a, b in P], "#000", "none", 0, .15) + d + eg(P, "#c9302c", "#6e1512", 4) + eg([(mx + (a - mx) * .94, b * .94) for a, b in P], u, "none", 0)
    s += el(ox, 0, 74 * sx, 74 * sx, "none", "#c9d08c", 3, .9, 'stroke-dasharray="3 9"')
    for i, n in enumerate(cek):
        a = -90 + i * 72; t = yol("M0-14C-22-26-22-54 0-68C22-54 22-26 0-14z", "#e7d294", "#a58a45", 3)
        for j in range(n): t += g(yol("M0-15C9-6 9 7 0 12C-9 7-9-6 0-15z", "#5a3218", "#2d170a", 2) + yol("M-3-6Q-5 0-2 5", c="#a87446", k=2), (0 if n == 1 else (-9 if j == 0 else 9)), -40, .95 if n == 1 else .82, 0 if n == 1 else (-8 if j == 0 else 8))
        s += g(t, ox, 0, sx, a + 90)
    return g(s, x, y)
yv = [(0,-96),(-40,-108),(-88,-92),(-118,-40),(-110,34),(-76,96),(-30,122),(0,112),(30,122),(76,96),(110,34),(118,-40),(88,-92),(40,-108)]
eg1 = [(6,-88),(-30,-100),(-66,-78),(-80,-30),(-70,34),(-48,84),(-12,112),(10,106),(40,122),(86,98),(118,34),(122,-44),(92,-96),(44,-108)]
eg2 = [(0,-94),(-36,-106),(-80,-88),(-102,-38),(-94,34),(-64,92),(-24,118),(4,110),(34,122),(80,96),(114,34),(120,-42),(90,-94),(42,-108)]
yk = [(118*math.cos(a), 116*math.sin(a)) for a in [i*math.pi/6 for i in range(12)]]
def yass(k): return [((a if a > 0 else a * k), b * (1 if a > -40 else (.9 + .1 * k))) for a, b in yk]
def tab(ic, z): return dik(0, 0, W3, H3, z, c="none", k=0) + dik(0, 330, W3, 370, "#d3a070", c="none", k=0) + cizgi(0, 330, W3, 330, K, 3) + "".join(yol(f"M0 {y}q120 {r} 250 0t250 0", c="#b98552", k=3, op=.6) for y, r in ((380, 8), (450, -10), (520, 8), (590, -8), (660, 10))) + ic
R["P33"] = paneller([
    tab(elma(yv, 250, 204, 1.12) + elma_kesit(yk, 250, 532, 1.27, [2, 2, 2, 1, 2]), "#e8f1f4"),
    tab(elma(eg1, 244, 244, .86, 4) + elma_kesit(yass(.58), 232, 532, 1.0, [0, 1, 1, 0, 0], 26), "#e8f1f4"),
    tab(elma(eg2, 246, 224, 1.02) + elma_kesit(yass(.84), 246, 532, 1.14, [1, 1, 1, 1, 1], 8), "#e8f1f4")], W3, H3)

# ---------------------------------------------------------------- P42 zambak üstten
W, H = 1500, 900; x0, y0 = 750, 455
s = duvar(W, H, "#dcebe6")
ro = ("#f7a24a", "#e5701f", "#9a430c")
for i in range(3): s += tac(430, 200, *ro, x=x0, y=y0, don=60 + 120 * i, orta=.5)
for i in range(3):
    a = 120 * i; s += tac(430, 232, "#fbb45e", "#ec7d27", "#9a430c", x=x0, y=y0, don=a, orta=.5)
q = random.Random(4)
for i in range(6):
    a = math.radians(60 * i - 90)
    for _ in range(9): r = q.uniform(90, 210); t = a + q.uniform(-.24, .24); s += el(round(x0 + r * math.cos(t)), round(y0 + r * math.sin(t)), 5, 4, "#8a3208", "none", 0, .75)
s += el(x0, y0, 62, 62, "#a8bf57", "none", 0, .55)
for i in range(6):
    a = 30 + 60 * i; s += g(yol("M-5 0C-5-60-4-120-3-168H3C4-120 5-60 5 0z", "#dfe7a4", "#7c8a3a", 3) + g(dik(-52, -15, 104, 30, "#7b3f1c", 15, c="#41200c", k=4) + yol("M-42 0H42", c="#41200c", k=3) + yol("M-40-8H34", c="#b06a3a", k=4), 0, -182), x0, y0, 1, a)
s += "".join(g(el(0, -26, 22, 27, "#7c4a78", "#3e1f3d", 4) + yol("M0-8V-42", c="#3e1f3d", k=3) + el(-7, -32, 4, 7, "#c79ac3", "none", 0, .9), x0, y0, 1, a) for a in (0, 120, 240)) + el(x0, y0, 9, renk="#3e1f3d", c="none", k=0)
def nok(aci, r): t = math.radians(aci - 90); return round(x0 + r * math.cos(t)), round(y0 + r * math.sin(t))
b1 = nok(90, 182); b2 = nok(240, 330)
s += isaret("yildiz", 170, 130, x0 - 18, y0 - 26, 36) + isaret("ucgen", 1340, 170, b1[0] + 4, b1[1] - 26, 36) + isaret("daire", 130, 640, *b2, 32)
R["P42"] = (1620, H, duvar(1620, H, "#dcebe6") + g(s, 60))

# ---------------------------------------------------------------- P51 parçalanmış lale
W, H = 1700, 700; S = W // 4
s = dik(0, 0, W, H, "#b98d62", c="none", k=0) + "".join(cizgi(0, y, W, y + 6, "#a0764d", 4) for y in range(50, H, 90)) + dik(26, 30, W - 40, H - 48, "#000", 4, c="none", k=0, op=.15) + dik(18, 18, W - 36, H - 44, "#fdfdfb", 4, c="#c9ccc8")
# 1 dişi organ + sap
m = S / 2 + 8
s += yol(f"M{m+6} 640C{m+14} 560 {m-12} 480 {m+3} 400", c="#35683a", k=32) + yol(f"M{m+6} 640C{m+14} 560 {m-12} 480 {m+3} 400", c="#8fbf62", k=24) + yol(f"M{m} 630C{m+8} 560 {m-18} 480 {m-4} 410", c="#c6e2a2", k=5)
d, u = grad("#a9d077", "#6fa54c", "x")
s += d + eg([(m-26,410),(m-46,340),(m-44,250),(m-26,170),(m-20,142),(m+20,142),(m+26,170),(m+44,250),(m+46,340),(m+26,410),(m,420)], u, "#35683a", 5) + yol(f"M{m-16} 400C{m-24} 320 {m-20} 230 {m-9} 160M{m+16} 400C{m+24} 320 {m+20} 230 {m+9} 160", c="#35683a", k=3, op=.6)
s += "".join(g(eg([(0,0),(-26,-14),(-34,-40),(-12,-58),(0,-46),(12,-58),(34,-40),(26,-14)], "#f0e39a", "#8c7a30", 4) + yol("M0-6V-44", c="#8c7a30", k=3), m + dx, 142 + dy, .86, a) for dx, dy, a in ((-16, 0, -58), (16, 0, 58), (0, -2, 0)))
# 2 altı erkek organ
for i in range(6):
    x = S + 62 + i * 60; y = 356 + (18 if i % 2 else -14); a = (-4, -2, -1, 1, 2, 4)[i]
    t = yol("M-7 190C-9 120-6 40-3-30H3C6 40 9 120 7 190z", "#e9e2b4", "#8a7f4a", 3) + dik(-17, -190, 34, 168, "#4a3350", 16, c="#24162a", k=4) + cizgi(0, -178, 0, -34, "#24162a", 3)
    q = random.Random(i); t += "".join(el(q.randint(-19, 19), q.randint(-196, -40), q.choice([2.5, 3.5]), renk="#e0b43a", c="none", k=0) for _ in range(34)); s += g(t, x, y, 1, a)
# 3 altı taç yaprak
for i in range(6):
    x = 2 * S + 84 + (i % 3) * 132; y = 326 if i < 3 else 636; s += g(tac(268, 134, "#e8483f", "#c22a2a", "#7a1512", orta=.55) + yol("M-6-6C-16-30-14-44 0-60C14-44 16-30 6-6z", "#3f2a35", "none", 0, .85), x, y, 1, (-4, 2, 5, 4, -2, 3)[i])
# 4 polen + büyüteç
x4, y4 = 3 * S + 212, 250; i4 = _id2()
def yigin(b, n, r, t):
    q = random.Random(t); s = el(0, 8, 74 * b, 20 * b, "#000", "none", 0, .12)
    for _ in range(n):
        a = max(-62 * b, min(62 * b, q.gauss(0, 27 * b))); h = max(0, 44 * b - abs(a) * .62); s += el(round(a), round(4 - q.uniform(0, h)), r, r * .84, q.choice(["#d9a21e", "#e8b936", "#c48d14"]), "#8a610c", 1.6)
    return s
s += g(dik(-20, 0, 40, 200, "#8a5a36", 16, k=5) + cizgi(-8, 20, -8, 180, "#c08a5c", 5) + dik(-14, -22, 28, 34, "#aab4bc", 3, k=4), x4 + 92, y4 + 130, 1, -28)
s += el(x4, y4, 156, renk="#eaf5fa", k=18, c="#4a5560") + f'<clipPath id="{i4}"><circle cx="{x4}" cy="{y4}" r="147"/></clipPath><g clip-path="url(#{i4})">' + g(yigin(1.35, 330, 8, 3), x4, y4 + 40) + '</g>' + yol(f"M{x4-112} {y4-56}A124 124 0 0 1 {x4-40} {y4-118}", c="#fff", k=12, op=.9)
R["P51"] = (W, H, s)

# ---------------------------------------------------------------- P56 zinya döngüsü
W, H = 1600, 930; cx, cy, rx, ry, rr = 800, 478, 500, 305, 158
s = duvar(W, H, "#f6f2e6"); C = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in (-90, -18, 54, 126, 198)]
def kivrik(a, b):
    P = [(cx + rx * math.cos(math.radians(t)), cy + ry * math.sin(math.radians(t))) for t in [a + (b - a) * i / 60 for i in range(61)]]
    A = min(range(5), key=lambda i: math.dist(C[i], P[0])); B = min(range(5), key=lambda i: math.dist(C[i], P[-1]))
    Q = [p for p in P if math.dist(p, C[A]) > rr + 22 and math.dist(p, C[B]) > rr + 24]
    return yol("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in Q[:-4]), c="#5b6b52", k=11) + ok(*[round(v, 1) for v in Q[-6]], *[round(v, 1) for v in Q[-1]], "#5b6b52", 11)
for i in range(5): s += kivrik(-90 + 72 * i, -18 + 72 * i)
def daire_ic(k, ic, z):
    x, y = C[k]; j = _id2(); return f'<clipPath id="{j}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{rr}"/></clipPath><g clip-path="url(#{j})">' + dik(x - rr, y - rr, 2 * rr, 2 * rr, z, c="none", k=0) + g(ic, round(x), round(y)) + '</g>' + el(round(x), round(y), rr, renk="none", c="#5b6b52", k=6)
toprk = lambda y: eg([(-200, y), (-60, y - 6), (60, y + 4), (200, y - 2), (200, 220), (-200, 220)], "#8a6242", "#4d3421", 3) + benek([(-150, y + 8), (150, y + 8), (150, 150), (-150, 150)], 34, 5, (2, 5), "#4d3421", .6, 1)
tohum_z = lambda x, y, a, b=1: g(yol("M-11-24Q0-18 11-24C15-6 11 14 3 27Q0 30-3 27C-11 14-15-6-11-24z", "#b08a55", "#5e4322", 3) + yol("M-3-16Q-6 2-2 16M4-14Q6 2 3 16", c="#7c5c30", k=2), x, y, b, a)
yz = lambda x, y, b, a: g(yol("M0 0C22-14 26-60 0-96C-26-60-22-14 0 0z", "#6fae58", "#35683a", 3) + yol("M0-4V-84M0-28Q10-40 14-56M0-28Q-10-40-14-56", c="#35683a", k=2), x, y, b, a)
def zinya(x, y, b, kuru=False):
    t = ""; R3 = (("#c49a6c", "#a07a4e", "#6b4a2a") if kuru else None)
    for n, l, c1, c2, k in ((13, 74, "#ef6fa3", "#d94484", 0), (12, 58, "#f58fb8", "#e35a94", 14), (10, 42, "#f9aecb", "#ec77a6", 5)):
        if kuru: c1, c2 = R3[0], R3[1]
        for i in range(n): t += tac(l, 30 if not kuru else 18, c1, c2, "#96265a" if not kuru else R3[2], don=i * 360 / n + k, damar=0, orta=.68)
    return g(t + el(0, 0, 20, 18, "#8a4a24", "#5e2f12", 3) + "".join(el(round(15 * math.cos(i * .9)), round(13 * math.sin(i * .9)), 5, renk="#f5c93a", c="#a8780f", k=1.5) for i in range(7)), x, y, b)
s += daire_ic(0, eg([(-118, 60), (-60, -52), (70, -60), (124, 40), (40, 96), (-60, 100)], "#fffdf6", "#b7b09c", 3) + "".join(tohum_z(a, b, c, 1.15) for a, b, c in ((-66, 34, 30), (-30, -14, -20), (4, 46, 80), (30, -8, 15), (66, 36, -40), (-26, 72, 110), (62, -28, 60))), "#d9c39c")
s += daire_ic(1, toprk(78) + yol("M0 84Q6 20 0-50", c="#35683a", k=15) + yol("M0 84Q6 20 0-50", c="#8fbf62", k=9) + yz(2, 34, .9, 66) + yz(2, 34, .9, -66) + yz(2, -8, .8, 54) + yz(2, -8, .8, -54) + yz(0, -46, .62, 18) + yz(0, -46, .62, -22), "#d9edf5")
s += daire_ic(2, toprk(112) + yol("M0 118Q8 60 0-10", c="#35683a", k=15) + yol("M0 118Q8 60 0-10", c="#8fbf62", k=9) + yz(3, 84, .95, 62) + yz(3, 84, .95, -62) + yz(3, 52, .6, 58) + yz(3, 52, .6, -58) + zinya(0, -48, 1.12), "#d9edf5")
x, y = C[3]; s += el(round(x), round(y), rr, renk="#fffefa", c="#5b6b52", k=6, ek='stroke-dasharray="22 16"')
bas_ = yol("M-6 150C-2 100-10 70-4 38", c="#5e4322", k=15) + yol("M-6 150C-2 100-10 70-4 38", c="#a8844f", k=9) + g(yz(0, 0, .8, 0).replace("#6fae58", "#b3a062").replace("#35683a", "#6b5a2a"), -6, 116, 1, -78)
for i in range(11): bas_ += tac(96 + (i % 3) * 8, 26, "#c49a6c", "#a07a4e", "#6b4a2a", x=-2, y=14, don=-80 + i * 16, damar=0, orta=.66)
bas_ += "".join(tohum_z(round(-2 + 44 * math.sin(math.radians(a))), round(10 - 44 * math.cos(math.radians(a))), a, .95) for a in (-72, -48, -24, 0, 24, 48, 72)) + yol("M-58 18C-56 46-30 60-4 60C24 60 50 46 54 18C30 4-34 4-58 18z", "#8f8448", "#4d3f1c", 4) + "".join(yol(f"M{a} {b_}q9 12 18 0", c="#4d3f1c", k=2.5) for a, b_ in ((-46, 22), (-26, 24), (-6, 24), (14, 24), (32, 22), (-34, 36), (-14, 38), (6, 38), (24, 36)))
bas_ += tohum_z(80, 96, 30, .9) + tohum_z(98, 60, -30, .9)
s += daire_ic(4, bas_, "#f0e3c4")
R["P56"] = (1660, H, duvar(1660, H, "#f6f2e6") + g(s, 30))
bas(__file__, R)
