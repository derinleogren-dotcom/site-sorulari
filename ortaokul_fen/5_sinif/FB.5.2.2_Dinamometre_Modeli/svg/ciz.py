import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from parca import *
R = {}
KAR = "#dcb98a"
def lastik(x, y1, y2, w=22, t=8, renk="#d8352a", dalga=0):
    """Kapalı lastik halka (iki kol)."""
    a = w / 2; m = (y1 + y2) / 2; b = a * .62
    d = f"M{x} {y1}C{x-a*1.3} {y1} {x-a} {y1+a*1.6} {x-b-dalga} {m}S{x-a*1.2} {y2} {x} {y2}S{x+b+dalga*.4} {m+a} {x+b+dalga} {m}S{x+a*1.3} {y1} {x} {y1}z"
    return yol(d, c=K, k=t + 4.5) + yol(d, c=renk, k=t) + yol(d, c="#fff", k=max(1.2, t * .2), op=.45)
def bant(x, y1, y2, w, renk="#ef8f2e"):
    """Önden görülen yassı lastik halka; genişlik = kalınlık."""
    d, u = grad("#ffb765", "#cf6f17", "x", renk); return d + dik(x - w / 2, y1, w, y2 - y1, u, min(w / 2, 12), k=3.5) + (cizgi(x - w * .28, y1 + 16, x - w * .28, y2 - 16, "#fff", max(1.5, w * .1), op=.5))
def mukavva(x, y, w, h, renk=KAR, don=0, dalga=True):
    q = dik(8, 9, w, h, "#000", 5, "none", 0, .15) + dik(0, 0, w, h, renk, 5, k=4) + dik(0, 0, w, 13, "#c79f6a", 3, k=2.5)
    q += "".join(cizgi(i, 2, i + 6, 11, "#8f6d3f", 2) for i in range(6, int(w) - 8, 13)) if dalga else ""
    r = random.Random(int(w + h)); q += "".join(cizgi(a, b, a + r.randint(18, 60), b, "#b48f5c", 2, op=.5) for a, b in ((r.randint(10, int(w) - 75), r.randint(30, int(h) - 14)) for _ in range(int(w * h / 13000))))
    return g(q, x, y, 1, don)
def serit(x, y, w, h, ys, boy=.62, don=0):
    """Beyaz ölçek şeridi; ys: çizgilerin yerel y değerleri."""
    return g(dik(0, 0, w, h, "#ffffff", 2, k=3) + "".join(cizgi(3, v, w * boy, v, K, 4) for v in ys), x, y, 1, don)
def atas(x, y, b=1, don=0, c="#6f8ba3"):
    d = "M22-10H88a12 12 0 0 1 0 24H8a17 17 0 0 1 0-34H104"
    return g(yol(d, c=K, k=9) + yol(d, c=c, k=5), x, y, b, don)
def bardakk(x, y, w=140, h=150, renk="#f1c40f", ic="", saydam=False, bant2=None):
    """Kâğıt/plastik bardak: (x,y) ağız ortası. ic ağızdan taşan cisim (yerel)."""
    a, b = w / 2, w * .37; q = el(0, 0, a, w * .09, "#d9d2c2" if not saydam else "#e6f2f8", k=3)
    p = f"M{-a} 0L{-b} {h}Q0 {h+w*.09} {b} {h}L{a} 0Q0 {w*.18} {-a} 0z"
    if saydam: q += f'<path d="{p}" {CAM}/>' + ic + yol(p, k=3.5) + cizgi(-a + 16, 26, -b + 12, h - 14, "#fff", 7, op=.7)
    else: q += ic + yol(p, renk, k=3.5) + (yol(f"M{-a+(a-b)*.35} {h*.35}Q0 {h*.35+w*.13} {a-(a-b)*.35} {h*.35}L{a-(a-b)*.6} {h*.6}Q0 {h*.6+w*.12} {-a+(a-b)*.6} {h*.6}z", bant2, k=2) if bant2 else "") + cizgi(-a + 15, 24, -b + 11, h - 14, "#fff", 6, op=.45)
    return g(q, x, y)
def ipler(x, y, bx, by, a, c="#5d6974", k=3): return cizgi(x, y, bx - a, by, c, k) + cizgi(x, y, bx + a, by, c, k)
def kova(x, y, w=130, h=120, renk="#5b9bd0", ic="", saydam=False, sap=70):
    """(x,y) kulpun tepesi; ağız y+sap."""
    a, b = w / 2, w * .37; q = yol(f"M{-a} {sap}C{-a} {sap*.2} {-14} 0 0 0S{a} {sap*.2} {a} {sap}", c=K, k=6) + yol(f"M{-a} {sap}C{-a} {sap*.2} {-14} 0 0 0S{a} {sap*.2} {a} {sap}", c="#aab4bc", k=2.5)
    p = f"M{-a} {sap}L{-b} {sap+h}Q0 {sap+h+w*.08} {b} {sap+h}L{a} {sap}Q0 {sap+w*.17} {-a} {sap}z"
    q += el(0, sap, a, w * .085, "#e6f2f8" if saydam else "#3c5d78", k=3) + (f'<path d="{p}" {CAM}/>' if saydam else "") + ic + yol(p, "none" if saydam else renk, k=4) + yol(f"M{-a-4} {sap}Q0 {sap+w*.18} {a+4} {sap}", c=K, k=9) + yol(f"M{-a-4} {sap}Q0 {sap+w*.18} {a+4} {sap}", c="#dfe6ea" if saydam else renk, k=4)
    return g(q + cizgi(-a + 17, sap + 30, -b + 14, sap + h - 12, "#fff", 6, op=.55), x, y)
def tas(x, y, b=1, renk="#9aa5ad", don=0): return g(yol("M-60 0Q-74-34-46-60Q-10-88 34-70Q72-48 62-8Q50 14 0 12Q-46 14-60 0z", renk, k=3.5 / b) + yol("M-38-44Q-8-68 26-54", c="#fff", k=6, op=.5) + yol("M-20 2Q20-6 44-22", c="#707c85", k=3, op=.6), x, y, b, don)
def ceviz(x, y, r=26): return el(x, y, r, r * .92, "#b98249") + yol(f"M{x} {y-r*.9}Q{x+r*.25} {y} {x} {y+r*.9}M{x-r*.7} {y-r*.3}q{r*.3} {r*.2} {r*.1} {r*.7}M{x-r*.4} {y-r*.6}q{r*.2} {r*.3} {r*.05} {r*.6}M{x+r*.4} {y-r*.65}q{r*.1} {r*.4}{r*.1} {r*.6}M{x+r*.75} {y-r*.2}q-{r*.1} {r*.3}-{r*.3} {r*.6}", c="#7d5228", k=2.2)
def findik(x, y, r=17): return yol(f"M{x-r} {y-r*.1}Q{x-r} {y+r} {x} {y+r*1.15}Q{x+r} {y+r} {x+r} {y-r*.1}z", "#b5703a", k=2.5) + yol(f"M{x-r} {y}Q{x-r} {y-r} {x} {y-r*1.1}Q{x+r} {y-r} {x+r} {y}Q{x} {y+r*.35} {x-r} {y}z", "#dcb581", k=2.5)
def cimdik(x, y): return yol(f"M{x-6} {y}V{y+20}", c="none", k=0) + el(x, y, 13, renk="#e2574c", k=3) + el(x - 4, y - 4, 4, renk="#fff", c="none", k=0, op=.8)
# ---- P01
W, H = 1600, 880; s = duvar(W, H, "#dfe9ee") + "".join(cizgi(0, 110 * i, W, 110 * i, "#c5d3db", 2) + "".join(cizgi(u * 200 + (100 if i % 2 else 0), 110 * i, u * 200 + (100 if i % 2 else 0), 110 * i + 110, "#c5d3db", 2) for u in range(9)) for i in range(9))
s += civi(800, 22, 13) + yol("M800 24L740 70M800 24L860 70", c="#7d5228", k=5) + mukavva(510, 62, 580, 790)
yy = [28 + i * 42 for i in range(10)]
s += serit(885, 300, 96, 434, yy) + cimdik(740, 116) + lastik(740, 116, 420, 48, 15) + atas(738, 432, 1.35) + ipler(740, 446, 740, 610, 84) + bardakk(740, 610, 170, 170, saydam=True, ic="".join(bilye(a, b, 25, c) for a, b, c in ((-30, 145, "#4aa3df"), (24, 147, "#58b368"), (-2, 102, "#e08a2c"))))
s += sem("yildiz", 330, 250, 50, 723, 260, "#2b6fc4") + sem("ucgen", 330, 440, 50, 734, 432, "#2b6fc4") + sem("daire", 1270, 440, 50, 950, 440, "#2b6fc4") + sem("kare", 330, 700, 50, 676, 700, "#2b6fc4")
R["P01"] = (W, H, s)
# ---- P03: üst sıra çekilirken, alt sıra bırakınca; ilk boy 170
L0 = 170; T = 66
def mandal(x, y, h): return cizgi(x, y + 88, x, h, K, 8) + cizgi(x, y + 88, x, h, "#f4ead2", 4) + yol(f"M{x-21} {y-16}L{x-13} {y+90}H{x+13}L{x+21} {y-16}Q{x} {y-30} {x-21} {y-16}z", "#d9a75f", k=3.5) + cizgi(x, y - 20, x, y + 88, "#7d5228", 3) + dik(x - 20, y + 26, 40, 12, "#aab4bc", 3, k=2.5)
def malzeme(m, cek):
    w, h = 400, 470; x = 200; y1 = T; z = ["#eef4f7", "#f6f2e8"][cek]
    q = duvar(w, h, z) + dik(0, 0, w, 34, "#a97b4f", c="none", k=0) + cizgi(0, 34, w, 34, K, 3)
    L = {"kil": 262, "yay": 262 if cek else L0, "ip": L0, "naylon": 262}[m]; y2 = y1 + L
    q += cizgi(18, T + L0, w - 18, T + L0, "#5f7d92", 4, "13 11")
    if m == "kil": q += yol(f"M{x-23} {y1-14}Q{x-26} {y1+60} {x-15} {y1+110}Q{x-11} {y1+190} {x-14} {y2-6}Q{x} {y2+8} {x+13} {y2-6}Q{x+10} {y1+190} {x+16} {y1+110}Q{x+25} {y1+60} {x+23} {y1-14}Q{x} {y1-24} {x-23} {y1-14}z", "#5fae55", k=3.5) + cizgi(x - 9, y1 + 12, x - 5, y1 + 120, "#fff", 5, op=.45)
    if m == "yay": q += hy(x, y1, y2, 58, 11, 7)
    if m == "ip": q += cizgi(x, y1 - 6, x, y2, K, 19) + cizgi(x, y1 - 6, x, y2, "#ffffff", 14) + "".join(cizgi(x - 6, v, x + 6, v + 8, "#9aa6b0", 2.5) for v in range(y1, int(y2) - 6, 13))
    if m == "naylon":
        d = f"M{x-28} {y1-12}Q{x-20} {y1+70} {x-19} {y1+140}L{x-24 if not cek else x-18} {y2}H{x+18}L{x+19} {y1+140}Q{x+20} {y1+70} {x+28} {y1-12}z" if cek else f"M{x-28} {y1-12}Q{x-18} {y1+60} {x-25} {y1+100}Q{x-14} {y1+140} {x-24} {y1+190}Q{x-15} {y1+225} {x-24} {y2}L{x-4} {y2-7}L{x+16} {y2+2}Q{x+25} {y1+220} {x+15} {y1+185}Q{x+27} {y1+140} {x+17} {y1+100}Q{x+18} {y1+60} {x+28} {y1-12}z"
        q += yol(d, "#cfe6f4", "#5c7f97", 3.5, .85) + yol(f"M{x-12} {y1+20}V{y2-20}", c="#fff", k=5, op=.8) + (yol("".join(f"M{x-20} {y1+30+i*34}q12 14 20 4t18 6" for i in range(7)), c="#7fa5bb", k=2.5) if not cek else yol(f"M{x+8} {y1+30}V{y2-20}", c="#9cc0d4", k=2.5))
    q += civi(x, y1 - 2, 12)
    return q + (mandal(x, y2 + 4, h) if cek else "")
R["P03"] = paneller([malzeme(m, c) for c in (1, 0) for m in ("kil", "yay", "ip", "naylon")], 400, 470, satir=2)
# ---- P06: ilk çizgi 220, aralık 28, araba konunca 6. çizgi
def araba(x, y): return g(yol("M-52 0V-22Q-50-32-34-34L-22-56Q-18-62-8-62H18Q28-62 32-54L40-34Q54-32 54-20V0z", "#c98f55", k=3.5) + yol("M-20-36L-12-53H2V-36zM10-36V-53H18L27-36z", "#f7e8cf", k=2.5) + el(-28, 0, 14, renk="#7d4f2a") + el(30, 0, 14, renk="#7d4f2a") + el(-28, 0, 5, renk="#e8c79a", k=2) + el(30, 0, 5, renk="#e8c79a", k=2), x, y)
def p06(dolu):
    w, h = 780, 680; q = duvar(w, h, "#f3e6d6") + "".join(dik(i * 60, 0, 28, h, "#efdcc6", 0, "none", 0) for i in range(14)) + mukavva(150, 34, 480, 560) + civi(170, 56, 7) + civi(610, 56, 7) + civi(170, 574, 7) + civi(610, 574, 7)
    x = 330; y1 = 84; y = 220 + (140 if dolu else 0)
    q += serit(430, 192, 84, 308, [28 + i * 28 for i in range(10)]) + lastik(x, y1, y, 40 if not dolu else 25, 15 if not dolu else 7.5, "#2f78c4") + civi(x, y1, 11)
    q += ipler(x, y + 4, x, y + 92, 62) + dik(x - 34, y - 5, 136, 10, "#ecd2a0", 2, k=2.5) + el(x + 106, y, 11, 8, "#c23b2e", k=2.5)
    return q + bardakk(x, y + 92, 128, 112, "#f1c40f", araba(0, 26) if dolu else "")
R["P06"] = paneller([p06(0), p06(1)], 780, 680)
# ---- P11: paralaks. çizgi aralığı 32; gösterge x=270, şerit sağ kenarı x=130
def goz(x, y, a):
    q = yol("M-54-4Q-30-46 40-34Q30 28-22 30Q-46 22-54-4z", "#ffffff", k=4) + yol("M-51-6Q-30-20-32 6Q-34 24-28 27Q-46 20-51-6z", "#8a5a36", k=3) + yol("M-52-4Q-42-8-43 5Q-44 14-46 12Q-51 4-52-4z", "#1f2933", "none", 0) + el(-42, -4, 3, renk="#fff", c="none", k=0)
    q += yol("M-58-6Q-34-56 46-42", c=K, k=9) + yol("M-55-8L-72-18M-44-24L-60-38M-28-35L-40-52", c=K, k=5) + yol("M-22 32Q18 34 42 14", c=K, k=4) + yol("M-46-72Q-4-100 56-74", c="#5a3a22", k=13)
    return g(q, x, y, 1, a)
def p11(n):
    w, h = 530, 640; py = 340; gx = 270; sx = 130; ex = 430; q = masa(w, h, 575, "#c99a6b" , "#eaf2ef"); e = 32 * 2 * n / (gx - sx)
    q += dik(30, 556, 330, 22, "#a97b4f", 4, k=3.5) + dik(38, 60, 20, 498, "#c08a57", 3, k=3.5) + dik(38, 50, 262, 20, "#c08a57", 3, k=3.5) + serit(66, 118, sx - 66, 440, [py - 118 + i * 32 for i in range(-6, 7)], .66)
    q = q.replace("PLACE", ""); q += hy(gx, 70, py - 6, 52, 10, 6) + cizgi(gx, py, gx, py + 44, K, 5) + agirlik(gx, py + 142, 74, 96)
    q += yol(f"M{gx-34} {py}L{gx-10} {py-9}H{gx+36}V{py+9}H{gx-10}z", "#d8352a", k=3)
    ey = py - e * (ex - gx); hit = py + 64 * n
    q += cizgi(ex - 54, round(ey + e * 54, 1), sx, hit, "#1f5fa8", 5, "13 10") + el(sx - 8, hit, 8, renk="#1f5fa8", c="#fff", k=2.5)
    return q + goz(ex, ey, round(-math.degrees(math.atan(e)), 1))
R["P11"] = paneller([p11(1), p11(0), p11(-1)], 530, 640)
# ---- P14
W, H = 1600, 900; s = duvar(W, H, "#e8e4f0") + dik(0, 800, W, 100, "#b98f6a", c="none", k=0) + cizgi(0, 800, W, 800, K, 3) + dik(0, 780, W, 20, "#ffffff", 0, k=2)
s += dik(1100, 160, 310, 260, "#ffffff", 4, k=4) + dik(1120, 180, 270, 220, "#a9d3ea", 0, k=2.5) + yol("M1120 340Q1180 270 1240 330T1390 300V400H1120z", "#7fb077", k=2.5) + el(1330, 230, 26, renk="#ffe07a", k=2.5)
kit = [("#4f8fc0", 46, 190), ("#e2574c", 34, 160), ("#f1c40f", 52, 176), ("#58a08c", 40, 200), ("#7a68b8", 36, 170), ("#e08a2c", 48, 186)]; bx = 150
for c, w_, h_ in kit * 2: s += (dik(bx, 236 - h_ * .66, w_, h_ * .66, c, 3) + dik(bx + 7, 236 - h_ * .66 + 18, w_ - 14, 26, "#fff", 2, "none", 0, .6)) if bx < 520 else ""; bx += w_ + 3
s += dik(130, 236, 900, 34, "#a97b4f", 4, k=4) + dik(130, 240, 900, 7, "#fff", 2, "none", 0, .25) + yol("M190 270V340L270 270zM520 270V340L600 270z", "#8a6242", k=3.5)
x = 760; s += mukavva(x - 120, 270, 330, 330) + civi(x - 100, 290, 6) + civi(x + 192, 290, 6) + serit(x + 112, 300, 74, 262, [60 + i * 21 for i in range(10)])
yp = 366; s += lastik(x, 298, yp, 36, 13, "#c0563f") + civi(x, 296, 10) + yol(f"M{x-40} {yp}L{x-30} {yp-4}H{x+136}L{x+150} {yp}L{x+136} {yp+4}H{x-30}z", "#e8cf9a", k=2.5)
# tabure
s += golge(x, 802, 190) + "".join(cizgi(x + t * 110, 672, x + t * 150, 798, K, 24) + cizgi(x + t * 110, 672, x + t * 150, 798, "#c08a57", 17) for t in (-1, 1)) + cizgi(x - 128, 742, x + 128, 742, K, 16) + cizgi(x - 128, 742, x + 128, 742, "#b37c49", 10) + dik(x - 170, 646, 340, 32, "#d3a070", 14, k=4)
by = 492; s += "".join(yol(f"M{x} {yp+4}C{x+t*150} {yp-2+30} {x+t*20} {by-30} {x+t*92} {by+2}", c=K, k=6) + yol(f"M{x} {yp+4}C{x+t*150} {yp-2+30} {x+t*20} {by-30} {x+t*92} {by+2}", c="#f4ead2", k=3) for t in (-1, 1))
s += bardakk(x, by, 190, 145, "#ffffff", tas(0, 34, 1.15), bant2="#8fc3b0")
R["P14"] = (W, H, g(s, -110 * 1.2, -92 * 1.2, 1.2))
# ---- P16: yol boyunca yay
def yaylı(P, a, n, k=6, c="#aeb9c2"):
    """P: yol noktaları (çoklu çizgi); a: yarıçap, n: sarım."""
    uz = [math.dist(p, q) for p, q in zip(P, P[1:])]; TOP = sum(uz)
    def konum(t):
        d = t * TOP
        for (p, q), u in zip(zip(P, P[1:]), uz):
            if d <= u or q is P[-1]: f = d / u; return p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, (q[0] - p[0]) / u, (q[1] - p[1]) / u
            d -= u
    N = n * 24; on = []; arka = []; b = 5
    pts = []
    for i in range(N + 1):
        t = i / N; f = 2 * math.pi * n * t; X, Y, tx, ty = konum(t); u = a * math.cos(f) * -1; v = b * math.sin(f); pts.append((round(X - ty * u + tx * v, 1), round(Y + tx * u + ty * v, 1), math.sin(f)))
    s = ""
    for on_ in (0, 1):
        seg = ""; ac = False
        for (x1, y1, z1), (x2, y2, z2) in zip(pts, pts[1:]):
            if ((z1 + z2) > 0) == bool(on_): seg += (f"M{x1} {y1}" if not ac else "") + f"L{x2} {y2}"; ac = True
            else: ac = False
        s += yol(seg, c=K, k=k + 3.5) + yol(seg, c=c if on_ else "#7d8993", k=k)
    return s
def elma(x, y): return g(yol("M0-66Q-20-80-44-70Q-72-54-62-14Q-52 26-24 24Q0 16 24 24Q52 26 62-14Q72-54 44-70Q20-80 0-66z", "#d8352a", k=3.5) + yol("M0-64Q-2-84 8-96", c="#6b4426", k=6) + yol("M6-82Q24-104 44-92Q30-74 6-82z", "#5fa653", k=2.5) + yol("M-44-44Q-46-20-36-4", c="#fff", k=8, op=.55), x, y)
def torba(x, y): return cizgi(x, y - 150, x, y - 96, K, 5) + elma(x, y - 6) + yol(f"M{x} {y-104}C{x-34} {y-84} {x-92} {y-80} {x-88} {y-20}Q{x-80} {y+34} {x} {y+34}Q{x+80} {y+34} {x+88} {y-20}C{x+92} {y-80} {x+34} {y-84} {x} {y-104}z", "#dff0f8", "#5c7f97", 3.5, .28) + yol(f"M{x-68} {y-40}Q{x-72} {y-6} {x-54} {y+14}", c="#fff", k=6, op=.8) + el(x, y - 102, 11, 7, "#e2574c", k=2.5)
def kapak(don):
    q = dik(-88, 0, 176, 480, "#b98a55", 5, k=4) + dik(-70, 18, 140, 444, "#e3c497", 3, k=3) + serit(-64, 60, 44, 380, [30 + i * 25 for i in range(14)], .6)
    return g(q, 390, 60, 1, don)
def p16(eg):
    w, h = 780, 690; q = duvar(w, h, "#e6eee4") + dik(0, 0, w, 26, "#8a6242", c="none", k=0) + cizgi(0, 26, w, 26, K, 3); A = 29
    f = lambda u, v: (390 + u * math.cos(math.radians(A)) - v * math.sin(math.radians(A)), 60 + u * math.sin(math.radians(A)) + v * math.cos(math.radians(A)))
    q += kapak(A if eg else 0) + civi(390, 60 - 8, 12)
    if not eg:
        P = [(414, 92), (414, 332)]; q += yaylı(P, 24, 11, 6) + cizgi(414, 78, 414, 92, K, 8) + cizgi(414, 332, 414, 470, K, 5) + dik(374, 332, 66, 24, "#d9a066", 6, k=3.5) + torba(414, 570)
    else:
        q += civi(*[round(v) for v in f(101, 400)], 12)   # kutuyu eğik tutan çivi
        # yay düşey iner, sağ kenara (yerel u=70) dayanınca kenar boyunca kıvrılır
        a0 = f(8, 34); r = 46; v = 34 + (r - 8) / math.tan(math.radians(A)); b0 = f(r, v); L = 176 - math.dist(a0, b0); c0 = f(r, v + L); P = [a0, b0, c0]
        q += cizgi(f(8, 20)[0], f(8, 20)[1], *a0, K, 8) + yaylı(P, 24, 11, 6)
        m = f(48, v + L + 12); q += g(dik(-34, -12, 58, 24, "#d9a066", 6, k=3.5), *m, 1, A)
        e = f(90, v + L + 14); q += cizgi(m[0] + 10, m[1] + 6, e[0], e[1], K, 5) + cizgi(e[0], e[1], e[0], 470, K, 5) + torba(e[0], 570)
        # kapağın yükseltilmiş sağ kenarı ipin altında kalır
    return q
R["P16"] = paneller([p16(1), p16(0)], 780, 690)
# ---- P19
def bez(x, y): return g(yol("M-22-6Q-34-26-44-34Q0-46 44-34Q34-26 22-6Q112 34 116 128Q112 190 0 190Q-112 190-116 128Q-112 34-22-6z", "#9a6b43", k=4) + yol("M-26-4Q0 8 26-4", c="#f0dcae", k=9) + yol("M-20 18Q-60 60-70 130M4 20Q-4 90 2 160M26 18Q66 70 70 128", c="#75502f", k=3, op=.75) + yol("M-84 90Q-96 120-84 150", c="#fff", k=7, op=.25), x, y)
def p19(t): return duvar(530, 660, "#f1f4e8") + dik(0, 0, 530, 40, "#c08a57", c="none", k=0) + cizgi(0, 40, 530, 40, K, 3) + bant(265, 74, 392, t) + el(265, 80, max(t * .9, 20), 13, "#8b98a4", k=3.5) + yol(f"M{265-t/2-8} 400Q265 {376} {265+t/2+8} 400", c="#5d6974", k=8) + bez(265, 430)
R["P19"] = paneller([p19(9), p19(28), p19(56)], 530, 660)
# ---- P21
def parmak(x, y): return g(yol("M-46-260L-40-60Q-38-4 0 0Q38-4 40-60L52-260z", "#efc29b", k=4) + yol("M-24-52Q-24-14 0-12Q24-14 24-52Q0-66-24-52z", "#fbe3d3", k=3) + yol("M-34-112Q0-100 34-112M-32-124Q0-114 34-124M-40-214Q0-204 44-214", c="#c98f66", k=3) + yol("M34-80L42-250", c="#d9a57c", k=7, op=.6), x, y)
def p21(b):
    w, h = 780, 700; q = masa(w, h, 620, "#7fa3b8", "#f7f3e6"); x = 370; T = 330; yr = 610 - (240 if not b else 120); tp = yr - 235
    q += golge(x + 20, 624, 120) + dik(x - 96, 604, 192, 18, "#5b6670", 5, k=3.5) + serit(x + 62, T, 54, 274, [])
    q += dik(x - 13, tp, 26, yr - tp - 8, "#d9a75f", 3, k=3.5) + yol(f"M{x-3} {tp+30}V{yr-30}", c="#a87846", k=2)
    q += f'<rect x="{x-60}" y="{T}" width="120" height="274" {CAM}/>' + hy(x, yr + 6, 604, 76, 9, 6) + dik(x - 48, yr - 10, 96, 18, "#d8352a", 7, k=3.5)
    q += yol(f"M{x-60} {T}V604H{x+60}V{T}", k=4.5) + el(x, T, 60, 10, "none", k=3.5) + cizgi(x - 44, T + 26, x - 44, 580, "#fff", 8, op=.75)
    q += dik(x - 54, tp - 20, 108, 22, "#8a5a36", 9, k=4) + cizgi(x - 40, tp - 13, x + 30, tp - 13, "#fff", 4, op=.4)
    return q + (parmak(x, tp - 19) if b else "")
R["P21"] = paneller([p21(0), p21(1)], 780, 700)
# ---- P24
W, H = 1600, 860; s = masa(W, H, 770, "#4a5560", "#edf1e2") + golge(800, 772, 450, .12)
s += dik(330, 736, 940, 34, "#c08a57", 5, k=4) + dik(370, 60, 36, 678, "#d3a070", 4, k=4) + dik(1190, 60, 36, 678, "#d3a070", 4, k=4) + dik(330, 36, 940, 36, "#c08a57", 5, k=4) + "".join(yol(f"M{350+i*230} 54q60-8 110 0t90 0", c="#8f6238", k=2.5) for i in range(4))
s += serit(910, 72, 110, 664, [40 + i * 31 for i in range(19)], .55) + civi(965, 92, 7) + civi(965, 716, 7)
nut = "".join(findik(a, b, 23) for a, b in ((-46, 172), (0, 178), (46, 172), (-24, 134), (24, 134)))
s += asma(626, 72, 1) + hy(620, 90, 420, 96, 11, 9) + kova(620, 412, 200, 140, "#5b9bd0", nut, True, 80)
R["P24"] = (W, H, s)
# ---- P27
def scanta(x, y, b):
    q = yol("M-124-20Q-140-250-104-306Q-70-346 0-346Q70-346 104-306Q140-250 124-20Q122 0 100 0H-100Q-122 0-124-20z", "#7a5aa6", k=4) + yol("M-124-120Q-160-110-154-20Q-148-2-122-8z", "#5d4284") + yol("M124-120Q160-110 154-20Q148-2 122-8z", "#5d4284") + yol("M-104-196Q-100-300 0-302Q100-300 104-196", c="#f7a73c", k=6) + dik(-88, -160, 176, 132, "#684a94", 20, k=4) + yol("M-74-122H74", c="#f7a73c", k=6) + dik(60, -128, 12, 30, "#d8dfe4", 4, k=2) + yol("M-96-290Q-112-250-110-210", c="#fff", k=9, op=.4) + yol("M-60-210H60V-244H-60z", "#e9e1f3", k=3)
    return g(yol("M-42-334Q-40-374 0-376Q40-374 42-334", c=K, k=19) + yol("M-42-334Q-40-374 0-376Q40-374 42-334", c="#5d4284", k=12) + q, x, y, b)
def p27(n):
    w, h = 530, 720; x = 265; q = duvar(w, h, "#eef3ee") + dik(0, 0, w, 40, "#5b6670", c="none", k=0) + cizgi(0, 40, w, 40, K, 3) + cizgi(0, 250, w, 250, "#4d7a99", 4, "15 12")
    if n == 1: q += lastik(x, 80, 243, 46, 15)
    if n == 2: q += scanta(x, 702, .74) + lastik(x, 80, 424, 26, 6)
    if n == 3:
        q += lastik(x, 80, 352, 54, 14, "#c9473d", 9); r = random.Random(5)
        for t in (-1, 1):
            for v in (124, 151, 172, 203, 226, 262, 281, 312):
                v += r.randint(-7, 7); u = r.uniform(5, 13); q += yol(f"M{x+t*34} {v-3}l{-t*u} {r.randint(1, 6)}l{t*u} {r.randint(1, 5)}z", "#4a1712", "#4a1712", 1.6)
    return q + civi(x, 78, 13)
R["P27"] = paneller([p27(1), p27(2), p27(3)], 530, 720)
# ---- P29
def p29(d):
    w, h = 780, 700; x = 380; y1 = 74; y = 404 if d else 300; q = duvar(w, h, "#e3edf4") + dik(0, 0, w, 34, "#a97b4f", c="none", k=0) + cizgi(0, 34, w, 34, K, 3)
    a = "".join(tas(u, v, b, c) for u, v, b, c in ((-52, 112, .62, "#8f9aa3"), (48, 108, .66, "#a9a294"), (0, 92, .7, "#9aa5ad"))) if d else "".join(ceviz(u, v, 27) for u, v in ((-38, 88), (36, 88), (0, 76)))
    ip = f"M{x+6} {y1+4}L{x+4} {y+2}" if d else f"M{x+6} {y1+4}C{x+150} {y1+60} {x+170} {y+20} {x+4} {y+2}"
    q += kova(x, y - 4, 190, 140, "#e08a2c", a, False, 86) + lastik(x - 14, y1, y, 36 if d else 42, 8 if d else 12, "#4aa05a")
    if d: ip = f"M{x+22} {y1+4}L{x+22} {y+4}"
    q += yol(ip, c=K, k=10) + yol(ip, c="#fff", k=6) + yol(ip, c="#a9b4bc", k=6, ek='stroke-dasharray="2 9"').replace('stroke-linecap="round"', '')
    q += yol(f"M{x} 34V{y1-22}", c=K, k=10) + yol(f"M{x-26} {y1-16}V{y1-2}Q{x-26} {y1+10} {x-14} {y1+10}H{x+18}Q{x+30} {y1+10} {x+30} {y1-2}V{y1-16}M{x-26} {y1-18}H{x+2}", c=K, k=10) + yol(f"M{x-26} {y1-16}V{y1-2}Q{x-26} {y1+10} {x-14} {y1+10}H{x+18}Q{x+30} {y1+10} {x+30} {y1-2}V{y1-16}", c="#8b98a4", k=5)
    return q + dik(x - 24, y - 8, 56, 16, "#8b98a4", 7, k=3.5)
R["P29"] = paneller([p29(0), p29(1)], 780, 700)
# ---- P32: şerit yayla birlikte iner
def limon(x, y, b=1, don=0): return g(yol("M-58 0Q-48-40 0-42Q46-40 56-8Q72-6 70 4Q68 14 54 12Q42 42 0 42Q-46 40-58 0z", "#f6d32f", k=3.5) + yol("M-34-18Q-16-32 6-30", c="#fff", k=7, op=.65) + "".join(el(a, c, 2, renk="#d1a90e", c="none", k=0) for a, c in ((-20, 12), (8, 20), (24, -4), (-2, -6), (30, 16))), x, y, b, don)
def file(x, y, dolu):
    if not dolu: d = f"M{x} {y}C{x-14} {y+34} {x-34} {y+60} {x-26} {y+118}Q{x} {y+136} {x+26} {y+118}C{x+34} {y+60} {x+14} {y+34} {x} {y}z"; w = 26; h = 122
    else: d = f"M{x} {y}C{x-26} {y+34} {x-96} {y+44} {x-94} {y+112}Q{x-84} {y+172} {x} {y+172}Q{x+84} {y+172} {x+94} {y+112}C{x+96} {y+44} {x+26} {y+34} {x} {y}z"; w = 94; h = 172
    i = _id(); q = f'<clipPath id="{i}"><path d="{d}"/></clipPath>' + (limon(x - 32, y + 112, .92, 24) + limon(x + 36, y + 122, .92, -20) if dolu else "")
    n = 16 if dolu else 11; return q + f'<g clip-path="url(#{i})">' + "".join(cizgi(x - 150 + j * 20, y, x - 150 + j * 20 + h * .8, y + h, "#2e8b57", 2.6) + cizgi(x + 150 - j * 20, y, x + 150 - j * 20 - h * .8, y + h, "#2e8b57", 2.6) for j in range(n)) + '</g>' + yol(d, c="#1f6b40", k=4)
from svciz import _id
def p32(d):
    w, h = 780, 720; x = 350; q = duvar(w, h, "#f5e9ee") + dik(166, 34, 460, 652, "#000", 8, "none", 0, .13) + dik(154, 26, 460, 652, "#f0b63c", 8, k=4) + dik(174, 46, 420, 612, "#dcb98a", 5, k=3) + yol("M154 118H174M154 586H174M594 118H614M594 586H614", c=K, k=3)
    y = 196 if not d else 322; q += hy(x, 74, y, 58, 10, 7) + civi(x, 72, 12) + cizgi(x, y, x, y + 122, K, 6) + file(x, y + 118, d)
    q += yol(f"M{x} {y+2}L{x+142} {y+18}", c="#5d6974", k=4) + el(x, y + 2, 8, renk="#aab4bc", k=3)
    q += serit(x + 108, y + 14, 78, 250, [24 + i * 27 for i in range(9)]) + el(x + 147, y + 24, 5, renk="#5d6974", k=2) + yol(f"M{x+108} {y+92}L{x+72} {y+78}H{x-26}V{y+106}H{x+72}z", "#d8352a", k=3.5)
    return q
R["P32"] = paneller([p32(0), p32(1)], 780, 720)
# ---- P33: üstte çekmece, altta modeller
def model33(n):
    w, h = 812, 640; x = 370; q = duvar(w, h, "#eaf1f6" ) + mukavva(226, 74, 360, 400)
    q += (yol("M386 84C330 10 460 0 420 84", c=K, k=14) + yol("M386 84C330 10 460 0 420 84", c="#e08a2c", k=8) + el(386, 92, 9, renk="#5b6670") + el(420, 92, 9, renk="#5b6670")) if n == 2 else (yol("M406 84V40", c=K, k=0))
    q += serit(466, 176, 82, 270, [26 + i * 24 for i in range(10)]) + lastik(x, 120, 236, 42, 13, "#8e5bb0") + civi(x, 118, 11) + atas(x - 8, 246, 1.05)
    if n == 1: q += ipler(x, 256, x, 484, 68) + bardakk(x, 484, 140, 128, "#ffffff", bant2="#e2574c")
    else: d = f"M{x} 256V506C{x} 520 {x+44} 520 {x+44} 556Q{x+42} 598 {x} 598Q{x-40} 596 {x-42} 558"; q += yol(d, c=K, k=16) + yol(d, c="#8b98a4", k=10) + yol(f"M{x-9} 300h18M{x-9} 312h18M{x-9} 324h18", c=K, k=5)
    return q
a, b, m33 = paneller([model33(1), model33(2)], 812, 640)
cek = dik(0, 0, a, 270, "#8a5a36", c="none", k=0) + dik(0, 0, a, 34, "#b07a48", 0, k=4) + dik(60, 62, a - 120, 180, "#c08a57", 8, k=4) + dik(90, 88, a - 180, 128, "#cc9a66", 5, k=3) + "".join(yol(f"M{120+i*242} {112+j*36}q60-10 110 0t100 2", c="#9c6a3c", k=2.5, op=.7) for i in range(6) for j in range(3))
cek += el(a / 2, 120, 34, 22, "#d9b25a", k=4) + el(a / 2, 160, 44, 42, "none", K, 17) + el(a / 2, 160, 44, 42, "none", "#e2c06a", 9) + el(a / 2, 120, 12, 9, "#f4dfa0", k=3)
R["P33"] = (a, b + 286, dik(0, 0, a, b + 286, "#fff", c="none", k=0) + cek + g(m33, 0, 286))
# ---- P35
W, H = 1600, 880; s = duvar(W, H, "#dce8dd") + dik(0, 770, W, 110, "#a97b4f", c="none", k=0) + cizgi(0, 770, W, 770, K, 3) + dik(0, 742, W, 28, "#f6f8f4", 0, k=2.5)
s += dik(110, 130, 300, 230, "#fff", 4, k=4) + dik(130, 150, 260, 190, "#f7d9a8", 0, k=2.5) + yol("M130 300Q200 240 260 290T390 270V340H130z", "#c98f55", k=2.5) + golge(1370, 772, 90) + saksi(1370, 770, 170, 140, "#4f8fc0") + fide(1370, 636, 220, 4, yb=70)
x = 700; q = mukavva(0, 0, 230, 480) + "".join(cizgi(24, v, 130 if i % 2 else 110, v, K, 6) for i, v in enumerate((44, 56, 66, 138, 150, 232, 330, 342, 352, 364, 440)))
s += g(q, 1000, 100, 1, 24) + civi(1080, 162, 10)
s += lastik(x, 84, 262, 52, 16, "#d9822b") + civi(x, 82, 14)
s += golge(x, 772, 230) + dik(x - 200, 600, 400, 170, "#c9955c", 4, k=4) + "".join(dik(x - 200, 600 + i * 57, 400, 56, ("#d0a068", "#c39058")[i % 2], 2, k=3) + el(x - 180, 628 + i * 57, 4, renk=K) + el(x + 180, 628 + i * 57, 4, renk=K) for i in range(3))
# kupa: tabanı kutuda, ip gevşek
ky = 600; d, u = grad("#7fb6d9", "#3f7fa8", "x"); s += d + yol(f"M{x+92} {ky-150}C{x+178} {ky-160} {x+178} {ky-40} {x+90} {ky-46}", c=K, k=32) + yol(f"M{x+92} {ky-150}C{x+178} {ky-160} {x+178} {ky-40} {x+90} {ky-46}", c="#5b9bd0", k=23) + dik(x - 100, ky - 200, 200, 198, u, 16, k=4) + el(x, ky - 198, 98, 15, "#e8f2f7", k=4) + "".join(el(x - 50 + i * 50, ky - 90 + (i % 2) * 26, 15, renk="#ffffff", c="none", k=0, op=.85) for i in range(3)) + cizgi(x - 80, ky - 168, x - 80, ky - 30, "#fff", 9, op=.5)
ip = f"M{x} 268C{x-110} 300 {x+20} 350 {x+110} 330C{x+190} 320 {x+190} 420 {x+146} {ky-150}"; s += yol(ip, c=K, k=8) + yol(ip, c="#f4ead2", k=4) + el(x, 266, 10, 8, "#f4ead2", k=3) + el(x + 146, ky - 142, 14, 9, "#f4ead2", k=3)
R["P35"] = (W, H, s)
# ---- P41
W, H = 1700, 900; s = duvar(W, H, "#efe6d6") + "".join(cizgi(0, i * 150, W, i * 150 + 6, "#dccfb8", 3) for i in range(1, 6))
sh = lambda t: g(t.replace("GOLGE", ""), 0, 0)
# süt kutusu (yatık, üstten)
s += dik(80, 86, 250, 430, "#000", 6, "none", 0, .13) + yol("M68 160L100 70H282L314 160z", "#d7e6ef", k=4) + dik(100, 40, 182, 34, "#ffffff", 4, k=4) + dik(68, 160, 246, 344, "#ffffff", 4, k=4) + yol("M68 330Q130 290 190 330T314 320V504H68z", "#5b9bd0", k=3) + yol("M160 200Q190 176 220 200L228 250Q190 280 152 250z", "#ffffff", k=3.5) + yol("M168 222q12-14 20 4t24-4", c="#5b9bd0", k=5) + el(190, 116, 26, renk="#e2574c", k=3.5) + el(190, 116, 15, renk="#ef8a80", k=2)
s += g(hy(0, 0, 230, 54, 13, 6), 660, 92, 1, 74)
for a_, b_, c_, r_ in ((560, 330, "#e2574c", -12), (770, 380, "#4aa05a", 20)): s += g(el(4, 7, 92, 64, "none", "#000", 17, .12) + el(0, 0, 92, 64, "none", K, 23) + el(0, 0, 92, 64, "none", c_, 17) + yol("M-70-40Q-30-66 20-62", c="#fff", k=4, op=.55), a_, b_, 1, r_)
# yoğurt kabı üstten
yog = dik(-88, 8, 190, 200, "#000", 20, "none", 0, .0) + yol("M-104 0L-74 196Q0 222 74 196L104 0Q0 40-104 0z", "#ffffff", k=4.5) + yol("M-95 62Q0 100 95 62L82 146Q0 176-82 146z", "#f3a9bb", k=3) + yol("M0 90C-34 78-40 112 0 146C40 112 34 78 0 90z", "#d8352a", k=3) + yol("M0 92L-18 80M0 92L18 80M0 92V74", c="#3c8a46", k=6) + el(0, 0, 108, 34, "#ffffff", k=4.5) + el(0, 1, 92, 25, "#dfe8ed", k=3) + cizgi(-78, 50, -62, 176, "#fff", 8, op=.9)
s += g(g(el(14, 110, 104, 110, "#000", "none", 0, .1), 0, 0) + yog, 1010, 90, 1, 24)
# ip
ip = "M1190 120C1290 60 1380 120 1330 190S1180 230 1230 280S1420 260 1410 180S1300 60 1470 90S1540 220 1480 270"
s += yol(ip, c=K, k=13) + yol(ip, c="#d9a75f", k=8) + yol(ip, c="#a87846", k=8, ek='stroke-dasharray="3 12"').replace('stroke-linecap="round"', '')
s += g(dik(5, 8, 380, 54, "#000", 27, "none", 0, .13) + dik(0, 0, 380, 54, "#e8cf9a", 27, k=4) + yol("M40 18q80-8 140 2t150-4M60 36q90 8 150-2t120 4", c="#c9a864", k=2.5), 440, 560, 1, -9)
s += atas(1010, 430, 1.55, -20)
s += g(dik(6, 9, 420, 62, "#000", 20, "none", 0, .13) + dik(140, 0, 280, 58, "#f4f6f8", 12, k=4) + dik(0, -3, 176, 64, "#3a6ea5", 14, k=4) + dik(20, -9, 124, 13, "#2d5684", 5, k=3) + dik(404, 6, 22, 46, "#3a6ea5", 5, k=3.5) + dik(220, 0, 60, 58, "#3a6ea5", 0, k=3) + cizgi(16, 16, 160, 16, "#fff", 5, op=.4), 130, 700, 1, 7)
# bilye torbası: tam 10
tx, ty = 1330, 640; s += g(yol("M-26-196Q-54-230-70-232Q0-256 70-232Q54-230 26-196Q190-150 210 10Q214 190 0 196Q-214 190-210 10Q-190-150-26-196z", "#dff0f8", "#5c7f97", 4.5, .8) + "".join(bilye(a, b + 28, 43, "#4aa3df") for a, b in ((-138, 88), (-46, 110), (46, 110), (138, 88), (-96, 6), (0, 20), (96, 6), (-56, -78), (44, -72), (0, -156 + 4)[:2])[:10]) + yol("M-30-194Q0-180 30-194", c="#e2574c", k=13) + yol("M-168-60Q-186 0-180 70", c="#fff", k=9, op=.9), tx, ty)
R["P41"] = (W, H, s)
# ---- P45
def p45(t, L):
    w, h = 780, 740; x = 390; q = masa(w, h, 700, "#8fa3b0", "#f2ece2") + ray(w, 54, "#5b6670") + asma(x + 5, 50, 1.2) + el(x, 78, 11, renk="none", k=6)
    return q + hy(x, 86, 86 + L, 92, 9, t) + kova(x, 78 + L, 170, 116, "#e2574c", "".join(bilye(a, b, 25, "#4aa3df") for a, b in ((-28, 160), (28, 160), (-29, 110), (29, 110))), True, 76)
R["P45"] = paneller([p45(5, 390), p45(15, 215)], 780, 740)
bas(__file__, R)
