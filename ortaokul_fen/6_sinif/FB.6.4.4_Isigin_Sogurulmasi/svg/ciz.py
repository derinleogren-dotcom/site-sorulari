import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
R = {}
_s = [0]
def _no(): _s[0] += 1; return f"k{_s[0]}"
def bulanik(s, b=14):
    i = _no(); return f'<filter id="{i}" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="{b}"/></filter><g filter="url(#{i})">{s}</g>'
def kirp(ic, sekil): i = _no(); return f'<clipPath id="{i}">{sekil}</clipPath><g clip-path="url(#{i})">{ic}</g>'
def tarama(x, y, w, h, ara=18, c="#5b6670", k=3):
    return kirp("".join(cizgi(x + i, y + h, x + i + h, y, c, k) for i in range(-int(h), int(w) + 1, ara)), f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>')
def koyult(h, f):
    h = h.lstrip("#"); return "#" + "".join(f"{max(0, min(255, int(int(h[i:i+2], 16) * f))):02x}" for i in (0, 2, 4))
def lamba(x, y, hx, hy, don, yanik=True, renk="#d9583c", yon=1):
    """Masa lambası: taban (x,y), başlık ağzının ortası (hx,hy), başlık don yönüne bakar (0 = sağa, 90 = aşağı)."""
    a = math.radians(don); bx, by = hx - 104 * math.cos(a), hy - 104 * math.sin(a); ox, oy = x - 40 * yon, (y + by) / 2 + 24
    kol = "".join(yol(f"M{x} {y-16}L{ox:.0f} {oy:.0f}L{bx:.0f} {by:.0f}", c=c, k=k) for c, k in ((K, 17), ("#aab4bc", 10)))
    bas_ = (el(4, 0, 22, 34, "#ffe36b" if yanik else "#eef4f8", "#e39a12", 2)) + yol("M-100-16H-74C-50-20-30-44 0-62V62C-30 44-50 20-74 16H-100z", renk, k=4) + el(0, 0, 13, 62, "#fff3b0" if yanik else "#e9edf0", k=3) + yol("M-66-14C-46-20-30-34-12-46", c="#fff", k=6, op=.6)
    return golge(x, y + 2, 76) + dik(x - 68, y - 18, 136, 18, "#4a5560", 9) + kol + el(ox, oy, 12, renk="#4a5560") + g(bas_, hx, hy, 1, don) + el(bx, by, 9, renk="#4a5560")
def kar_doku(W, y0, y1, n, tohum=2):
    r = random.Random(tohum); return "".join(yol(f"M{r.randint(0,W)} {r.randint(y0,y1)}q{r.randint(8,18)} {r.randint(-8,-3)} {r.randint(22,40)} 0", c="#cfe0ec", k=3) for _ in range(n)) + "".join(el(r.randint(0, W), r.randint(y0, y1), 2.5, renk="#c2d6e4", c="none", k=0) for _ in range(n))

# ---------------- P02
def p02():
    W, H = 1760, 700; ys = 210; s = gok(W, H, ys, "#8ac8ee", "#eaf6fc", "#f4f9fd") + yol("M0 210V150L120 90 230 160 360 70 520 170 640 210z", "#b9cfde", "#8fa9ba", 2) + yol("M76 112L120 90 164 118 140 116 122 128 104 112zM318 92L360 70 402 98 378 98 358 110 340 96z", "#fff", "none", 0)
    s += "".join(cokgen([(x, 210), (x + 26, 130), (x + 52, 210)], "#5c8f74") + cokgen([(x + 14, 166), (x + 26, 130), (x + 38, 166), (x + 26, 158)], "#fff", "none", 0) for x in (1130, 1190, 640))
    s += gunes(1640, 74, 44)
    w, k = 270, 30; D = {(293): 268, (880): 134, (1467): 0}   # kumaş ÜSTÜNÜN kar yüzünden derinliği
    yol_ = f"M0 {ys}"
    for x, d in D.items(): dd = d + k + (4 if d == 0 else 0); yol_ += f"H{x-w/2-4}V{ys+dd}H{x+w/2+4}V{ys}"
    s += dik(0, ys, W, H, "#dff0fa", c="none", k=0) if False else ""
    d_, u = grad("#ffffff", "#dfecf5"); arka = "".join(dik(x - w / 2 - 4, ys, w + 8, d + k, "#c3d9e8", c="none", k=0) for x, d in D.items())
    s += arka + d_ + yol(yol_ + f"H{W}V640H0z", u, k=4)
    r = random.Random(4); dolu = [(x - w / 2 - 50, x + w / 2 + 16, ys + d + k) for x, d in D.items()]
    for _ in range(170):
        a, b = r.randint(10, W - 50), r.randint(ys + 24, 600)
        if any(p < a < q and b < t + 18 for p, q, t in dolu): continue
        s += yol(f"M{a} {b}q12-7 26 0", c="#c4d9e7", k=3) if r.random() < .6 else el(a, b, 2.5, renk="#b7cfdf", c="none", k=0)
    s += yol("M0 620Q300 606 600 622T1200 618T1760 620V700H0z", "#9b7655", k=3) + "".join(el(r.randint(0, W), r.randint(640, 690), r.randint(5, 12), 5, "#7d5d42", "none", 0) for _ in range(40))
    for (x, d), t in zip(D.items(), ("yildiz", "ucgen", "daire")):
        y = ys + d; s += dik(x - w / 2, y, w, k, "#d6d2c8", 5, k=4) + tarama(x - w / 2 + 3, y + 3, w - 6, k - 6, 16) + dik(x - w / 2, y, w, k, "none", 5, k=4) + isaret(t, x, 126, b=34)
    return W, H, s
R["P02"] = p02()

# ---------------- P04
def kutu_teneke(x, y, w=140, h=200, renk="#2a2e33", b=1):
    a = w / 2; ry = w * .1; par = "#7b838b" if renk != "#ffffff" else "#dfe6ec"; f = "#59616a" if renk != "#ffffff" else "#ffffff"
    s = golge(0, 2, a * 1.1) + dik(-9, -h - 176, 18, 190, "#f7fbfd", 9) + dik(-4, -h - 166, 8, 172, "#dfe6ea", 4, c="none", k=0)
    s += f'<path d="M{-a} {-h}V-10A{a} {ry} 0 0 0 {a} -10V{-h}z" fill="{renk}" stroke="{K}" stroke-width="4"/>' + dik(-a + 14, -h + 30, 14, h - 54, f, 7, c="none", k=0, op=.7) + dik(a - 24, -h + 24, 18, h - 44, par, 6, c="none", k=0, op=.45)
    s += "".join(f'<path d="M{-a} {yy}A{a} {ry} 0 0 0 {a} {yy}" fill="none" stroke="{par}" stroke-width="3"/>' for yy in (-h + 22, -24))
    return g(s + el(0, -h, a, ry, "#b9c2c9", k=4) + el(0, -h, a * .82, ry * .72, "#d6dde2", k=2) + el(0, -h, 15, 6, "#4a5560", k=2) + dik(-9, -h - 60, 18, 60, "#f7fbfd", 0, c="none", k=0) + cizgi(-9, -h - 60, -9, -h, K, 3) + cizgi(9, -h - 60, 9, -h, K, 3) + dik(-4, -h - 60, 8, 58, "#dfe6ea", c="none", k=0), x, y, b)
def p04():
    W, H = 1700, 680; y = 520; s = masa(W, H, y, "#d9b98c", "#e8eef0"); w = 146
    hx = 330; s += bulanik(cokgen([(hx, 320), (hx, 440), (W, 640), (W, 60)], "#ffe98a", "none", 0, .5), 10) if False else cokgen([(hx, 322), (hx, 440), (900, 520), (1700, 520), (1700, 110)], "#ffe98a", "none", 0, .3)
    s += lamba(150, y, hx, 380, 0) + kutu_teneke(hx + w + w / 2, y, w, 210) + kutu_teneke(hx + 6 * w + w / 2, y, w, 210, "#ffffff")
    s += dik(0, y + 1, W, 54, "#d9b98c", c="none", k=0, op=0) + cetvel(80, 572, 1540, 60, 50, "#f6dc92")
    return W, H, s
R["P04"] = p04()

# ---------------- P07
def ari(x, y, b=1, yon=1): return g(el(-4, -11, 10, 7, "#e6f4fb", "#7b8b97", 1.5, .9) + el(6, -11, 10, 7, "#e6f4fb", "#7b8b97", 1.5, .9) + el(0, 0, 14, 9, "#f7c531", k=2) + cizgi(-4, -8, -4, 8, K, 3.5) + cizgi(4, -8, 4, 8, K, 3.5) + el(14, -1, 5.5, renk=K, k=1), x, y, b) if yon == 1 else ayna(ari(x, y, b), x)
def kovan(x, y, renk):
    c = "#8f99a1" if renk == "#ffffff" else "#6d767e"; s = golge(x, y + 2, 150) + "".join(dik(a, y - 46, 20, 46, "#a9774a", 2) for a in (x - 116, x + 96))
    s += dik(x - 130, y - 58, 260, 18, renk, 2) + dik(x - 120, y - 160, 240, 104, renk, 2, k=4) + dik(x - 120, y - 250, 240, 92, renk, 2, k=4) + dik(x - 140, y - 278, 280, 30, renk, 5, k=4)
    s += "".join(cizgi(x - 112, yy, x + 112, yy, c, 2, op=.7) for yy in (y - 126, y - 222)) + dik(x - 26, y - 214, 52, 14, c, 7, k=2) + dik(x - 26, y - 128, 52, 14, c, 7, k=2) + dik(x - 56, y - 76, 112, 16, "#15181c", 6, c=c, k=3) + cizgi(x - 126, y - 270, x + 126, y - 270, "#fff", 4, op=.5)
    return s
def p07(t):
    W, H = 580, 600; yb = 330; s = gok(W, H, yb, "#7fc6f0", "#e4f4fc", "#86bd5f") + yol("M0 330Q140 286 290 322T580 300V330z", "#a4cf86", "#6f9f56", 2) + gunes(72, 70, 44)
    if t != 1: s += bulut(440, 96, .7)
    r = random.Random(t); X, Y = 330, 540
    if t == 1:
        s += yol("M66 520C92 420 84 330 78 240H146C142 330 146 420 176 520z", "#8a6242", k=4) + yol("M100 500C112 420 108 350 106 300", c="#6d4a30", k=4)
        s += cokgen([(120, 520), (180, 455), (560, 455), (575, 575), (150, 580)], "#3f6b3a", "none", 0, .0) + el(340, 520, 236, 62, "#33502f", "none", 0, .45)
    fl = [(40, 380), (200, 380), (520, 380), (90, 470), (40, 560), (180, 572), (510, 575), (545, 470), (130, 410), (460, 400)]
    s += "".join(yol(f"M{a} {b}v-20", c="#4f8a3b", k=4) + "".join(el(a + 7 * math.cos(q), b - 24 + 7 * math.sin(q), 5, renk=c, c="none", k=0) for q in (0, 1.26, 2.5, 3.77, 5)) + el(a, b - 24, 4, renk="#f2a22c", c="none", k=0) for (a, b), c in zip(fl, ("#fff", "#f49ac1", "#fff", "#c39be8", "#f49ac1", "#fff", "#c39be8", "#fff", "#f49ac1", "#fff")))
    s += kovan(X, Y, "#ffffff" if t < 3 else "#26292e")
    if t == 1:
        s += f'<path d="M{X-140} {Y-278}h280v30h-20v190h10v18h-14v40h-20v-40h-192v40h-20v-40h-14v-18h10v-190h-20z" fill="#5b6b78" opacity=".27"/>'
        c = "#4d8f43"; s += "".join(el(a, b, q, q * .8, c, k=4) for a, b, q in ((110, 190, 90), (430, 140, 120), (290, 160, 110), (220, 80, 110), (360, 60, 120), (520, 90, 90))) + "".join(el(a, b, q, q * .8, c, "none", 0) for a, b, q in ((112, 186, 78), (290, 142, 100), (420, 120, 110), (246, 84, 96), (370, 60, 106), (510, 92, 78), (190, 150, 70))) + "".join(el(a, b, 34, 20, "#74b563", "none", 0, .7) for a, b in ((200, 60), (330, 40), (460, 80), (110, 176), (300, 136)))
        s += "".join(yol(f"M{a} {b}q14 12 28 0q14 12 28 0", c="#33682f", k=3) for a, b in ((84, 222), (240, 200), (380, 190), (190, 124), (400, 40), (480, 126)))
    return s + ari(X - 130, Y - 96, 1.15) + ari(X + 150, Y - 120, 1.15, -1) + ari(X + 96, Y - 30, 1.05, -1) + ari(X - 60, Y - 22, 1.0)
R["P07"] = paneller([p07(1), p07(2), p07(3)], 580, 600)

# ---------------- P09
def kaya(x, y, renk, w=300, h=74):
    a = w / 2; ac = koyult(renk, 1.12) if renk == "#f3efe6" else "#5d646c"
    return golge(x, y + 2, a * 1.05, .22) + yol(f"M{x-a} {y-12}L{x-a*.94} {y-h*.62}L{x-a*.72} {y-h}H{x+a*.66}L{x+a*.95} {y-h*.66}L{x+a} {y-10}L{x+a*.8} {y}H{x-a*.86}z", renk, k=4) + yol(f"M{x-a*.94} {y-h*.62}L{x-a*.6} {y-h*.68}L{x-a*.1} {y-h*.6}L{x+a*.5} {y-h*.7}L{x+a*.95} {y-h*.66}M{x-a*.6} {y-h*.68}L{x-a*.66} {y-8}M{x+a*.34} {y-h*.66}L{x+a*.42} {y-6}", c="#8f949a" if renk != "#f3efe6" else "#b3aa97", k=2.5)
def p09():
    W, H = 1800, 760; s = gok(W, H, 330, "#8accf0", "#fdf0d8", "#c9a877") + gunes(110, 96, 56)
    s += yol("M0 330V250L160 180 300 260 470 150 640 270 800 210 960 330z", "#b7a5a0", "#8d7c78", 2) + yol("M0 372Q300 330 640 352T1240 338T1800 344V760H0z", "#cfae7e", k=3) + yol("M0 560Q400 520 900 548T1800 540V760H0z", "#bd9866", "#9d7a4c", 2)
    # kaya saçağı (3. sütun: 1125)
    s += yol("M930 480L952 330 900 236 1010 168 1200 146 1340 176 1392 250 1366 360 1384 480z", "#a08c7c", k=4)
    s += yol("M966 480L984 344Q1010 286 1120 280T1306 330L1330 480z", "#8a7c70", k=3)
    s += yol("M900 236L1010 168 1200 146 1340 176 1392 250 1330 300 1120 276 990 306z", "#b7a392", k=4) + yol("M1010 168L1040 226 1016 290M1200 146L1186 214 1210 276M1340 176L1318 236", c="#806e60", k=3)
    s += yol("M936 480L966 420H1330L1420 480L1500 516Q1200 536 960 516z", "#4a3f36", "none", 0, .55)
    # toprak yığını ve yuva (4. sütun: 1575)
    s += yol("M1420 482Q1440 330 1560 306T1740 392Q1780 430 1790 482z", "#a9794b", k=4) + yol("M1466 420q16-34 40-50M1680 360q30 20 40 50M1700 450q20-6 34 0", c="#875c35", k=4) + el(1585, 424, 86, 56, "#7a5230", k=4) + el(1588, 430, 72, 46, "#1c1410", "none", 0) + yol("M1512 470q70 26 146 0l14 12H1500z", "#c08d5b", k=2) + "".join(yol(f"M{x} {y}l-8-24M{x+8} {y}l2-30M{x+16} {y}l10-22", c="#6f8a45", k=4) for x, y in ((1530, 312), (1650, 322), (1444, 408)))
    s += kaya(225, 480, "#2b2f35") + kaya(675, 480, "#f3efe6") + kaya(1130, 480, "#2b2f35").replace(K, "#0d0f12")
    s += yol("M966 480L984 344Q1010 286 1120 280T1306 330L1330 480z", "#14100d", "none", 0, .22)
    for x, y, t in ((225, 340, "yildiz"), (675, 340, "ucgen"), (1130, 96, "daire"), (1585, 250, "kare")): s += isaret(t, x, y, b=30)
    # kertenkele: üstten-yandan, ön planda
    X, Y = 830, 650; bac = lambda d: yol(d, c=K, k=19) + yol(d, c="#7da35a", k=12)
    s += el(X, Y + 34, 250, 16, "#000", "none", 0, .16) + bac("M900 640L940 600 972 604M880 662L914 704 950 700M740 636L716 594 680 592M730 662L690 700 656 692")
    par = lambda a, b, y: "".join(yol(f"M{a} {b}l{14*q} {p}", c=K, k=4) for q, p in ((1, -7), (1, 1), (1, 8))) if y > 0 else "".join(yol(f"M{a} {b}l-14 {p}", c=K, k=4) for p in (-7, 1, 8))
    s += par(972, 604, 1) + par(950, 700, 1) + par(680, 592, -1) + par(656, 692, -1)
    s += yol("M1040 640C1060 620 1048 602 1018 606C990 610 970 622 940 626C880 612 780 610 720 632C640 662 560 690 500 664C470 650 470 626 492 622C470 610 444 634 454 662C474 712 580 716 660 692C720 676 760 676 800 680C860 686 920 678 948 662C980 664 1020 662 1040 640z", "#8db765", k=4)
    s += "".join(el(a, b, 9, 6, "#5f8443", "none", 0) for a, b in ((760, 640), (800, 634), (840, 634), (880, 640), (780, 660), (820, 660), (860, 660), (710, 652), (670, 668), (620, 682), (570, 688))) + yol("M740 672Q820 684 930 666", c="#cfe0a6", k=6) + el(1012, 622, 6, renk="#1c1410", c="#fff", k=2) + yol("M1040 641Q1016 650 996 646", c=K, k=3)
    s += "".join(el(a, b, q, q * .55, "#a68354", "#86673d", 2) for a, b, q in ((120, 640, 22), (300, 710, 16), (1180, 690, 24), (1400, 620, 18), (1660, 690, 26), (400, 600, 13)))
    return W, H, s
R["P09"] = p09()

# ---------------- izometrik yardımcılar (P11, P41)
class Iz:
    def __init__(s, ox, oy, b, ky=.5): s.ox, s.oy, s.b, s.ky = ox, oy, b, ky
    def p(s, x, y, z=0): return (round(s.ox + (x - y) * s.b * .87, 1), round(s.oy + (x + y) * s.b * s.ky - z * s.b * .92, 1))
    def yer(s, x, y, w, d, renk, z=0, c=K, k=2.5, op=1): return cokgen([s.p(x, y, z), s.p(x + w, y, z), s.p(x + w, y + d, z), s.p(x, y + d, z)], renk, c, k, op)
    def kutu(s, x, y, w, d, h, cati, duvar, z=0, pencere=0, k=3):
        a = cokgen([s.p(x, y + d, z), s.p(x + w, y + d, z), s.p(x + w, y + d, z + h), s.p(x, y + d, z + h)], duvar, K, k) + cokgen([s.p(x + w, y, z), s.p(x + w, y + d, z), s.p(x + w, y + d, z + h), s.p(x + w, y, z + h)], koyult(duvar, .82), K, k)
        kat = max(1, round(h / .95))
        if pencere:
            for j in range(kat):
                z0 = z + (j + .3) * h / kat; z1 = z0 + h / kat * .45
                n = max(1, round(w / .95))
                for i in range(n): u0 = x + (i + .28) * w / n; u1 = u0 + .44 * w / n; a += cokgen([s.p(u0, y + d, z0), s.p(u1, y + d, z0), s.p(u1, y + d, z1), s.p(u0, y + d, z1)], "#a9d3ea", K, 1.6)
                n = max(1, round(d / .95))
                for i in range(n): u0 = y + (i + .28) * d / n; u1 = u0 + .44 * d / n; a += cokgen([s.p(x + w, u0, z0), s.p(x + w, u1, z0), s.p(x + w, u1, z1), s.p(x + w, u0, z1)], "#86b6cf", K, 1.6)
        return a + s.yer(x, y, w, d, cati, z + h, k=k)
    def duzcati(s, x, y, w, d, h, cati, duvar):
        t = .14; return s.kutu(x, y, w, d, h, koyult(cati, 1.0), duvar, pencere=1) + s.yer(x + t, y + t, w - 2 * t, d - 2 * t, koyult(cati, .97 if cati == "#ffffff" else .93), h, c=koyult(cati, .7), k=2) + s.kutu(x + w * .55, y + d * .25, .35, .35, .22, "#b9c2c9", "#c6cfd6", z=h, k=2)
    def besik(s, x, y, w, d, h, hc, cati, duvar):
        """Beşik çatılı ev, mahya x yönünde."""
        o = .12; a = s.kutu(x, y, w, d, h, duvar, duvar, pencere=1); m = y + d / 2
        a += cokgen([s.p(x + w, y, h), s.p(x + w, y + d, h), s.p(x + w, m, h + hc)], koyult(duvar, .82), K, 3)
        a += cokgen([s.p(x - o, y - o, h - .05), s.p(x + w + o, y - o, h - .05), s.p(x + w + o, m, h + hc), s.p(x - o, m, h + hc)], koyult(cati, .8), K, 3)
        a += cokgen([s.p(x - o, y + d + o, h - .08), s.p(x + w + o, y + d + o, h - .08), s.p(x + w + o, m, h + hc), s.p(x - o, m, h + hc)], cati, K, 3)
        for i in range(1, 5):
            t = i / 5; yy = m + (d / 2 + o) * t; zz = h + hc - (hc + .08) * t; P, Q = s.p(x - o, yy, zz), s.p(x + w + o, yy, zz); a += cizgi(*P, *Q, koyult(cati, .72), 2)
        return a
def iz_agac(I, x, y, b=1):
    X, Y = I.p(x, y); gx, gy = I.p(x + .5, y + .12); return el(gx, gy, 46 * b, 22 * b, "#2f4a2a", "none", 0, .4) + agac(X, Y, 128 * b, "#5b9a4b")
def p11(t):
    W, H = 860, 700; s = dik(0, 0, W, H, "#dcecf2" , c="none", k=0); I = Iz(430, 128, 76)
    s += gunes(74, 74, 42) + I.yer(-.25, -.25, 7.5, 7.5, "#a9c48f", c="#7d9a64") + cokgen([I.p(-.25, 7.25), I.p(7.25, 7.25), I.p(7.25, 7.25, -.25), I.p(-.25, 7.25, -.25)], "#8d7355") + cokgen([I.p(7.25, -.25), I.p(7.25, 7.25), I.p(7.25, 7.25, -.25), I.p(7.25, -.25, -.25)], "#75603f")
    z = "#2f3338" if t == 1 else "#f2e6cd"; s += I.yer(0, 0, 7, 7, z)
    if t == 1:
        r = random.Random(3); s += "".join(el(*I.p(r.uniform(.2, 6.8), r.uniform(.2, 6.8)), 2.4, 1.4, "#565c63", "none", 0) for _ in range(240))
    else: s += "".join(cizgi(*I.p(i * .7, 0), *I.p(i * .7, 7), "#d8c8a8", 2) + cizgi(*I.p(0, i * .7), *I.p(7, i * .7), "#d8c8a8", 2) for i in range(1, 10))
    c = "#4b5259" if t == 1 else "#ffffff"; dv = ("#e3b98f", "#d9c9a3", "#c9d0c0", "#dba692")
    bina = [(0, 2.45, 2.45, 1.8, 2.1, 1.5, 0), (2.45, 0, 2.1, 1.8, 1.5, 1.5, 1), (5.05, 2.45, 1.8, 2.1, 1.0, 1.0, 2), (2.45, 5.05, 2.1, 1.8, 1.0, 1.0, 3)]
    N = [(.1 + 2.3, I.duzcati(.15, 2.45, 1.75, 2.1, 1.5, c, dv[0])), (2.4, I.duzcati(2.45, .15, 2.1, 1.75, 1.5, c, dv[1])), (9.2, I.duzcati(5.1, 2.45, 1.75, 2.1, 1.0, c, dv[2])), (9.1, I.duzcati(2.45, 5.1, 2.1, 1.75, 1.0, c, dv[3]))]
    if t == 2: N += [(x + y, iz_agac(I, x, y, 1)) for x, y in ((1.0, 1.0), (5.9, 1.2), (1.2, 5.9), (6.1, 6.1), (5.0, 1.75), (1.75, 5.0))]
    return s + "".join(q for _, q in sorted(N, key=lambda a: a[0]))
R["P11"] = paneller([p11(1), p11(2)], 860, 700)

# ---------------- P16
def boru(x, y, renk):
    c1, c2 = ("#5a6068", "#17191c") if renk == "k" else ("#ffffff", "#d3dbe1"); d, u = grad(c1, c2, "x")
    return d + f'<path d="M{x-32} {y-170}V{y}A32 12 0 0 0 {x+32} {y}V{y-170}z" fill="{u}" stroke="{K}" stroke-width="4"/>' + el(x, y - 170, 38, 14, "#2b2f35" if renk == "k" else "#f4f7f9", k=4) + el(x, y - 170, 25, 8, "#0c0d0f" if renk == "k" else "#8b98a4", k=2)
def p16():
    W, H = 1760, 760; s = gok(W, H, 760, "#7fc3ee", "#e9f5fc") + gunes(1650, 84, 48) + bulut(180, 80, .8)
    s += dik(170, 630, 1420, 140, "#e6c79c") + "".join(dik(x, 672, 130, 100, "#8fc3de", 3, "#fff", 9) + dik(x - 5, 667, 140, 110, "none", 3, k=2.5) for x in (320, 640, 980, 1300))
    P = [(250, 130), (1510, 130), (1700, 630), (60, 630)]
    kiremit = dik(0, 100, W, 560, "#c0603f", c="none", k=0) + "".join("".join(yol(f"M{x+(16 if j%2 else 0)} {130+j*26}q16 22 32 0", c="#8d3f26", k=3) for x in range(40, 1720, 32)) for j in range(20))
    pt = " ".join(f"{a},{b}" for a, b in P); cl = f'<polygon points="{pt}"/>'
    s += kirp(kiremit, cl)
    ob = [(400, 370, "k"), (640, 520, "b"), (890, 350, "t"), (1130, 530, "k"), (1380, 380, "b")]
    # kar: eriyen halkalar delik olarak
    hal = "".join(f"M{x-a} {y}A{a} {b} 0 1 0 {x+a} {y}A{a} {b} 0 1 0 {x-a} {y}z" for x, y, t in ob if t != "b" for a, b in ((122, 74) if t == "k" else (150, 86),))
    kd = "M250 130H1510L1700 630" + "".join(f"q-20.5 {[34, 20, 40, 26][i%4]} -41 0" for i in range(40)) + "zM0 0z"
    d, u = grad("#ffffff", "#e4eff7"); s += d + f'<path d="{kd}{hal}" fill="{u}" fill-rule="evenodd" stroke="{K}" stroke-width="3.5"/>'
    r = random.Random(5)
    for _ in range(120):
        a, b = r.randint(130, 1620), r.randint(150, 615)
        if a < 250 - (b - 130) * .38 + 20 or a > 1510 + (b - 130) * .38 - 60 or any(abs(a + 12 - x) < 176 and abs(b - y) < 100 for x, y, t in ob): continue
        s += yol(f"M{a} {b}q12-7 26 0", c="#c4d9e7", k=3)
    for x, y, t in ob:
        if t == "t": s += el(x, y + 22, 92, 16, "#000", "none", 0, .3) + yol(f"M{x-88} {y+16}C{x-96} {y-34} {x-60} {y-74} {x-14} {y-76}C{x+44} {y-80} {x+92} {y-36} {x+86} {y+14}Q{x+50} {y+30} {x} {y+28}T{x-88} {y+16}z", "#4b5259", k=4) + yol(f"M{x-58} {y-24}Q{x-40} {y-54} {x-8} {y-58}", c="#8b949c", k=7) + yol(f"M{x+20} {y-66}L{x+34} {y-24}L{x+16} {y+10}", c="#2b2f35", k=3)
        else:
            s += (el(x, y + 6, 46, 14, "#000", "none", 0, .3) if t == "k" else "") + boru(x, y, t)
            if t == "b": s += yol(f"M{x-66} {y+14}Q{x-46} {y-16} {x-28} {y-2}Q{x} {y+12} {x+28} {y-2}Q{x+46} {y-16} {x+66} {y+14}z", "#ffffff", "#a9c2d3", 2.5) + dik(x - 60, y + 11, 120, 6, "#fdfeff", c="none", k=0)
    return W, H, s
R["P16"] = p16()

# ---------------- P21
def sandalye(x, y, b=1):
    a = "#c98d52"; s = golge(0, 3, 70, .2) + dik(-44, -190, 12, 190, a) + dik(32, -190, 12, 190, a) + dik(-36, -182, 72, 22, a, 3) + dik(-36, -146, 72, 16, a, 3) + cokgen([(-46, -98), (46, -98), (62, -72), (-62, -72)], "#dba468") + dik(-62, -72, 124, 13, a, 2) + dik(-58, -60, 13, 72, a) + dik(45, -60, 13, 72, a) + cizgi(-46, -22, 46, -22, K, 9) + cizgi(-46, -22, 46, -22, a, 4)
    return g(s, x, y, b)
def p21():
    n, w, H = 3, 590, 740; W = n * w; s = dik(0, 0, W, 460, "#f0e4cf", c="none", k=0) + dik(0, 460, W, H - 460, "#b98d62", c="none", k=0) + "".join(cizgi(0, y, W, y, "#99704a", 3) for y in (500, 552, 616, 690)) + "".join(cizgi(885 + (x - 885) * .8, 460, x, H, "#99704a", 2.5, op=.7) for x in range(-200, 2000, 150)) + dik(-5, 440, W + 10, 22, "#fbf6ea")
    for i in range(3):
        x0 = i * w + 145; ww, hh = 300, 330; y0 = 48; cl = f'<rect x="{x0}" y="{y0}" width="{ww}" height="{hh}"/>'
        d, u = grad("#86c9f0", "#e6f5fc"); dis = d + dik(x0, y0, ww, hh, u, c="none", k=0) + dik(x0, y0 + 250, ww, 100, "#93c56f", c="none", k=0) + gunes(x0 + 52, y0 + 50, 26) + agac(x0 + 170, y0 + 300, 230)
        if i == 0: s += kirp(dis, cl) + yol(f"M{x0+30} {y0+290}L{x0+110} {y0+190}M{x0+60} {y0+300}L{x0+120} {y0+226}", c="#fff", k=8, op=.6)
        elif i == 1:
            r = random.Random(2); s += kirp(bulanik(dis, 17) + dik(x0, y0, ww, hh, "#f4fafc", c="none", k=0, op=.5) + "".join(el(r.randint(x0, x0 + ww), r.randint(y0, y0 + hh), 1.8, renk="#fff", c="none", k=0, op=.8) for _ in range(500)), cl)
        else: s += dik(x0, y0, ww, hh, "#23262a", c="none", k=0) + yol(f"M{x0+10} {y0+12}H{x0+ww-10}V{y0+hh-12}H{x0+10}z", c="#3b4046", k=3) + "".join(g(dik(-22, -9, 44, 18, "#d8c48f", 2, k=2), a, b, 1, q) for a, b, q in ((x0 + 22, y0 + 20, -40), (x0 + ww - 22, y0 + 20, 40), (x0 + 22, y0 + hh - 20, 40), (x0 + ww - 22, y0 + hh - 20, -40)))
        if i < 2: s += cizgi(x0 + ww / 2, y0, x0 + ww / 2, y0 + hh, K, 15) + cizgi(x0 + ww / 2, y0, x0 + ww / 2, y0 + hh, "#fff", 9)
        s += dik(x0 - 8, y0 - 8, ww + 16, hh + 16, "none", 3, K, 22) + dik(x0 - 8, y0 - 8, ww + 16, hh + 16, "none", 3, "#ffffff", 15) + dik(x0 - 34, y0 + hh + 10, ww + 68, 20, "#ffffff", 4)
        L = [(x0 + 30, 520), (x0 + ww - 20, 520), (x0 + ww + 50, 700), (x0 + 60, 700)]
        if i == 0: s += cokgen(L, "#fff2a8", "#ffe98a", 3, .92) + cizgi((L[0][0] + L[1][0]) / 2, 520, (L[2][0] + L[3][0]) / 2, 700, "#c79f70", 11)
        elif i == 1: s += bulanik(cokgen(L, "#fff2a8", "none", 0, .5), 16)
        s += sandalye(x0 - 34, 640, 1.08)
    s += "".join(cizgi(w * i, 0, w * i, 440, "#d9c9ab", 5) for i in (1, 2))
    return W, H, s
R["P21"] = p21()

# ---------------- P24
def kav(x, y, renk, b=1):
    """Kâğıda sarılı su dolu kavanoz + kapaktan geçen boş ölçekli termometre."""
    c = "#24272b" if renk == "k" else "#ffffff"; s = golge(0, 2, 84) + f'<rect x="-75" y="-200" width="150" height="200" rx="18" {CAM}/>' + dik(-71, -166, 142, 160, "#8fcdf0", 14, c="none", k=0, op=.75) + el(0, -166, 71, 7, "#b9e0f6", "#fff", 2) + dik(-5, -196, 10, 60, "#f7fbfd", 0, k=2)
    s += dik(-75, -200, 150, 200, "none", 18, k=4) + dik(-78, -142, 156, 134, c, 8, k=4) + cizgi(44, -138, 44, -12, "#59616a" if renk == "k" else "#c3ccd3", 3) + dik(-64, -126, 10, 100, "#fff" if renk == "k" else "#e6ecf0", 5, c="none", k=0, op=.35 if renk == "k" else 1)
    s += dik(-64, -224, 128, 28, "#b9c2c9", 5) + dik(-8, -330, 16, 108, "#f7fbfd", 8) + dik(-3, -320, 6, 96, "#dfe6ea", 3, c="none", k=0)
    return g(s, x, y, b)
def p24(t):
    W, H = 590, 680; yb = 590; s = masa(W, H, yb, ["#c99a6b", "#8fa7b3", "#d3c7a4"][t - 1], "#eef2f4"); lx, ly = 295, 150; xs, xb = 135, 455
    G = lambda p, op: cokgen(p, "#ffe36b", "none", 0, op)
    if t < 3: s += G([(lx - 40, ly), (lx + 40, ly), (W, yb - 40), (W, yb), (0, yb), (0, yb - 40)], .42)
    else: s += G([(lx - 40, ly), (lx + 40, ly), (345, 200), (345, yb), (0, yb), (0, yb - 40)], .42) + cokgen([(361, 236), (590, 420), (590, yb), (361, yb)], "#6b7782", "none", 0, .28)
    s += cizgi(lx, 0, lx, 60, K, 7) + el(lx, ly + 6, 30, 26, "#ffe36b", "#e39a12", 3) + yol(f"M{lx-22} 56H{lx+22}V74C{lx+34} 96 {lx+70} 116 {lx+84} {ly}H{lx-84}C{lx-70} 116 {lx-34} 96 {lx-22} 74z", ["#3f8a7a", "#3f6fa8", "#8a5a9c"][t - 1], k=4) + yol(f"M{lx-56} {ly-14}Q{lx-40} 106 {lx-20} 92", c="#fff", k=6, op=.6)
    s += kav(xs, yb, "k") + kav(xb, yb, "b", .5 if t == 2 else 1)
    if t == 3: s += dik(300, yb - 14, 106, 14, "#8a5a36", 3) + dik(344, 196, 18, yb - 200, "#a9774a", 2, k=4) + cizgi(352, 210, 352, yb - 24, "#7d5230", 2.5)
    return s
R["P24"] = paneller([p24(1), p24(2), p24(3)], 590, 680)

# ---------------- P25
def kayisi(x, y, kuru, r):
    if not kuru:
        d, u = grad("#ffc766", "#f0922c", "r"); return el(x + 4, y + 7, 58, 55, "#000", "none", 0, .2) + d + el(x, y, 58, 55, u, "#b9621a", 4) + el(x, y, 49, 46, "none", "#ffdc9a", 4) + el(x, y + 3, 24, 28, "#d9761f", "#b9621a", 2.5) + el(x + 3, y + 8, 15, 18, "#eb9440", "none", 0) + yol(f"M{x-42} {y-12}Q{x-34} {y-36} {x-10} {y-42}", c="#fff", k=7, op=.85)
    n = 11; p = [(x + (31 + r.uniform(-6, 5)) * math.cos(i * 2 * math.pi / n), y + (25 + r.uniform(-6, 4)) * math.sin(i * 2 * math.pi / n)) for i in range(n)]
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q = m(p[-1], p[0]); D = f"M{q[0]:.0f} {q[1]:.0f}" + "".join(f"Q{a[0]:.0f} {a[1]:.0f} {m(a, p[(i+1)%n])[0]:.0f} {m(a, p[(i+1)%n])[1]:.0f}" for i, a in enumerate(p)) + "z"
    s = el(x + 2, y + 4, 34, 27, "#000", "none", 0, .18) + yol(D, "#c06a22", "#7d3f10", 4) + el(x, y + 1, 12, 9, "#96490f", "none", 0)
    for i in range(7): a = i * 2 * math.pi / 7 + r.uniform(-.2, .2); s += yol(f"M{x+13*math.cos(a):.0f} {y+10*math.sin(a):.0f}q{r.randint(-4,4)} {r.randint(-4,4)} {13*math.cos(a+.25):.0f} {10*math.sin(a+.25):.0f}", c="#7d3f10", k=2.6)
    return s
def p25():
    W, H = 1740, 800; r = random.Random(11); s = dik(0, 0, W, H, "#dcc3a2", c="none", k=0) + "".join(cizgi(x, 0, x, H, "#c4a986", 4) for x in range(0, W, 145)) + "".join(cizgi(0, y, W, y, "#c4a986", 4) for y in range(60, H, 145))
    for i, t in ((0, "yildiz"), (1, "daire")):
        cx = 435 + 870 * i; w = 660; x0, y0 = cx - w / 2, 100
        s += dik(x0 + 10, y0 + 14, w, w, "#000", 10, c="none", k=0, op=.2) + dik(x0, y0, w, w, "#c99a5b", 10, k=5)
        for j in range(0, 660, 22): c = "#e2bd80" if j // 22 % 2 else "#b98746"; s += "".join(dik(a, b, p, q, c, 3, "#94692f", 1.5) for a, b, p, q in ((x0 + j, y0 + 4, 21, 32), (x0 + j, y0 + w - 36, 21, 32), (x0 + 4, y0 + j, 32, 21), (x0 + w - 36, y0 + j, 32, 21)))
        s += dik(x0 + 40, y0 + 40, w - 80, w - 80, "#e6e3dc", 4, k=4) + tarama(x0 + 42, y0 + 42, w - 84, w - 84, 22, "#c0bdb5", 3)
        for a in range(3):
            for b in range(4): s += kayisi(x0 + 40 + 72.5 + b * 145, y0 + 40 + 97 + a * 193, i == 0, r)
        s += isaret(t, cx, 50, b=32)
    return W, H, s
R["P25"] = p25()

# ---------------- P29
def p29():
    W, H = 1560, 800; dx, dy = 130, -70; s = masa(W, H, 690, "#b7c4a2", "#f3f1ea"); A, B, yu, yt = 380, 1060, 470, 690   # kutu ön kesiti
    kt, ki = "#c99a6b", "#b3834f"
    th = math.radians(70); L = 400; ucx, ucy = A + L * math.cos(th), yu - L * math.sin(th)
    s += el(760, 700, 440, 18, "#000", "none", 0, .15)
    # kapak: iç yüzü folyo
    lid = [(A, yu), (ucx, ucy), (ucx + dx, ucy + dy), (A + dx, yu + dy)]
    fol = lambda t, v: (A + (ucx - A) * t + dx * v, yu + (ucy - yu) * t + dy * v)
    d, u = grad("#f7fbfd", "#a9b7c1", "x", "#dfe8ed"); s += cokgen([(a - 13, b - 4) for a, b in lid], kt, K, 4) + d + cokgen(lid, u, K, 4)
    s += "".join(yol("M" + "L".join(f"{fol(t, v)[0]:.0f} {fol(t, v)[1]:.0f}" for t, v in q), c=c, k=k_) for q, c, k_ in (([(.1, .2), (.2, .5), (.14, .8)], "#8fa1ae", 3), ([(.5, .75), (.62, .9)], "#8fa1ae", 3), ([(.86, .15), (.94, .4), (.9, .7)], "#8fa1ae", 3), ([(.4, .12), (.48, .3)], "#fff", 6), ([(.72, .7), (.8, .9)], "#fff", 6), ([(.2, .85), (.32, .92)], "#fff", 6)))
    # kutunun içi: arka duvar, sağ duvar, taban
    s += cokgen([(A, yu), (A + dx, yu + dy), (A + dx, yt - 24 + dy), (A, yt - 24)], ki) + cokgen([(A + dx, yu + dy), (B + dx, yu + dy), (B + dx, yt - 24 + dy), (A + dx, yt - 24 + dy)], "#d9b184") + cokgen([(A + 14, yt - 26), (B - 14, yt - 26), (B + dx - 14, yt - 26 + dy), (A + dx, yt - 26 + dy)], "#1f2226")
    s += cokgen([(B, yu), (B + dx, yu + dy), (B + dx, yt + dy), (B, yt)], ki) + yol(f"M{A} {yu}V{yt}H{B}V{yu}H{B-16}V{yt-22}H{A+16}V{yu}z", kt, k=4) + yol(f"M{A+24} {yt-11}" + "q8-9 16 0t16 0" * 20, c="#94692f", k=2.5)
    # ekmek ve peynir
    ex, ey = 716, yt - 56; s += el(ex + 4, ey + 20, 122, 16, "#000", "none", 0, .5) + yol(f"M{ex-116} {ey+4}Q{ex-124} {ey-16} {ex-90} {ey-28}L{ex+96} {ey-34}Q{ex+130} {ey-28} {ex+118} {ey+2}V{ey+12}Q{ex+110} {ey+24} {ex} {ey+24}T{ex-116} {ey+14}z", "#c07c38", k=4) + yol(f"M{ex-104} {ey-4}Q{ex-104} {ey-20} {ex-78} {ey-24}L{ex+88} {ey-28}Q{ex+114} {ey-22} {ex+104} {ey-4}Q{ex} {ey+10} {ex-104} {ey-4}z", "#f0cf96", "none", 0) + cokgen([(ex - 66, ey - 8), (ex - 36, ey - 34), (ex + 76, ey - 36), (ex + 62, ey - 8)], "#ffd84a") + cokgen([(ex - 66, ey - 8), (ex + 62, ey - 8), (ex + 60, ey + 4), (ex - 64, ey + 4)], "#f2b92c") + el(ex - 10, ey - 24, 10, 4, "#f2b92c", "none", 0) + el(ex + 36, ey - 18, 8, 3.5, "#f2b92c", "none", 0)
    # ışık: kapağa gelir, düzgün yansıma ile tabana iner
    nx, ny = math.sin(th), math.cos(th); ix, iy = -.8, .6; q = ix * nx + iy * ny; rx, ry = ix - 2 * q * nx, iy - 2 * q * ny
    for t in (.42, .6, .78):
        px, py = fol(t, .5); l = (py + 4 - 0) / .6 if False else 470; hy = yt - 60; m = (hy - py) / ry
        s += cizgi(px - ix * l, py - iy * l, px, py, "#f5a800", 9) .replace('stroke-linecap="round"', "") + cizgi(px - ix * l, py - iy * l, px, py, "#ffd23c", 5)
        c = px - ix * l * .45, py - iy * l * .45; s += ok(c[0] - ix * 6, c[1] - iy * 6, c[0] + ix * 24, c[1] + iy * 24, "#f5a800", 7, uc=30)
        s += ok(px, py, px + rx * m, py + ry * m, "#f5a800", 8, uc=30)
    # şeffaf örtü
    film = [(A + 4, yu), (B, yu), (B + dx, yu + dy), (A + dx, yu + dy)]
    s += cokgen(film, "#bfe6fa", "#4f8fb3", 4, .42) + cokgen(film, "none", "#4f8fb3", 4) + yol(f"M{B-150} {yu-8}l84-46M{B-96} {yu-8}l84-46M{A+250} {yu-10}l60-34", c="#fff", k=7, op=.9)
    # destek çubuğu
    c1, c2 = (720, yu + 2), fol(.62, 0); s += cizgi(*c1, *c2, K, 17) + cizgi(*c1, *c2, "#e0a860", 11)
    s += isaret("yildiz", 250, 150, *fol(.9, .3), b=32) + isaret("kare", 960, 250, 636, yu + (636 - 720) * (yu + 2 - c2[1]) / (720 - c2[0]) + 2, b=32)
    s += isaret("ucgen", 1390, 330, B + 40, yu - 34, b=32) + isaret("daire", 1390, 620, 985, yt - 56, b=32)
    return W, H, s
R["P29"] = p29()

# ---------------- P33
def p33():
    W, H = 1760, 720; s = gok(W, H, 330, "#86c9f0", "#e6f5fb", "#90c46c") + gunes(130, 100, 56) + bulut(620, 90, .8) + bulut(1420, 120, 1)
    s += "".join(agac(x, 338, h, c) for x, h, c in ((360, 170, "#74ab5e"), (1130, 150, "#7fb368"), (1650, 200, "#74ab5e"))) + dik(0, 560, W, 160, "#d9c9a8", c="none", k=0) + cizgi(0, 560, W, 560, "#a8956c", 3)
    s += "".join(yol(f"M{x} {y}l-6-18M{x+8} {y}l1-22M{x+16} {y}l8-16", c="#5f9444", k=3.5) for x, y in ((60, 420), (260, 380), (1700, 430), (900, 372), (1500, 380), (40, 540), (1710, 545)))
    x0, x1, xm = 110, 1650, 880; kb, ky = "#24272b", "#ffffff"
    s += el(xm, 672, 800, 18, "#000", "none", 0, .22)
    for a, b, c in ((x0 + 50, xm, kb), (xm, x1 - 50, ky)):  # arkalık
        s += "".join(dik(a, y, b - a, 28, c, 0, k=4) for y in (206, 250, 294)) + "".join(cizgi(a + 14, y + 8, b - 14, y + 8, "#6d757d" if c == kb else "#dfe6ea", 4) for y in (206, 250, 294))
    s += "".join(dik(x, 196, 18, 176, "#7b8791", 5) for x in (x0 + 110, xm - 9, x1 - 128))
    s += "".join(yol(f"M{x} 500V664M{x-30} 668H{x+30}", c=K, k=24) + yol(f"M{x} 500V664M{x-30} 668H{x+30}", c="#7b8791", k=15) for x in (x0 + 90, xm, x1 - 90))
    s += cokgen([(x0 + 50, 356), (xm, 356), (xm, 476), (x0, 476)], kb, K, 4) + cokgen([(xm, 356), (x1 - 50, 356), (x1, 476), (xm, 476)], ky, K, 4) + dik(x0, 476, xm - x0, 28, "#17191c", k=4) + dik(xm, 476, x1 - xm, 28, "#dfe6ea", k=4)
    s += yol("M190 372H600M170 392H380", c="#5f676f", k=5) + yol("M1300 372H1560M1440 386H1580", c="#e3eaee", k=5)
    # su: aynı uzaklıkta; siyahta neredeyse kurumuş
    s += yol("M640 428q8-14 26-14t30 12q4 12-20 14t-36-12z", "#8fcdf0", "#d9f0fb", 2.5) + yol("M656 422q10-5 20-3", c="#fff", k=4)
    s += yol("M916 424C920 384 1000 378 1060 386S1150 398 1148 426S1090 464 1024 460S912 458 916 424z", "#8fcdf0", "#3f86b0", 3.5) + yol("M950 412Q980 396 1030 398M1080 444q26-2 40-14", c="#fff", k=7)
    # kedi: beyaz bölümde uzanmış
    c, k_ = "#9aa3ab", "#717b84"; cx = 0
    s += el(1392, 452, 212, 13, "#000", "none", 0, .16)
    kuy = "M1212 432C1180 440 1176 470 1206 494C1216 520 1204 540 1190 548"; s += yol(kuy, c=K, k=28) + yol(kuy, c=c, k=20)
    s += yol("M1200 446C1184 396 1218 356 1276 352C1330 348 1380 362 1440 362C1486 360 1508 384 1504 420C1502 442 1488 454 1466 454H1226Q1206 456 1200 446z", c, k=4)
    s += yol("M1290 454C1272 420 1250 402 1222 402", c=K, k=3.5) + yol("M1292 454q-30-22 6-26h50q22 4 20 14t-16 12z", c, k=4) + yol("M1280 356l8 26M1312 354l6 28M1344 356l4 28M1376 360l2 24", c=k_, k=7)
    s += yol("M1450 430C1480 426 1530 434 1562 436Q1580 440 1576 450Q1572 458 1556 457H1462z", c, k=4) + yol("M1566 440v14M1556 440v14", c=K, k=2.5)
    s += yol("M1452 340L1450 292 1486 316Q1506 310 1526 316L1562 292 1560 342C1572 384 1546 414 1506 414S1440 384 1452 340z", c, k=4) + cokgen([(1459, 306), (1478, 319), (1460, 330)], "#e8b4b8", "none", 0) + cokgen([(1554, 306), (1535, 319), (1553, 330)], "#e8b4b8", "none", 0) + yol("M1506 316v20M1492 318v14M1520 318v14", c=k_, k=5)
    s += yol("M1474 362q11 10 22 0M1518 362q11 10 22 0", c=K, k=4) + cokgen([(1500, 376), (1514, 376), (1507, 384)], "#d98a94", K, 1.5) + yol("M1507 384q-8 10-16 3M1507 384q8 10 16 3", c=K, k=3) + yol("M1470 382l-34-5M1470 390l-32 5M1544 382l34-5M1544 390l32 5", c="#4a5560", k=2)
    return W, H, s
R["P33"] = p33()

# ---------------- P36
def p36():
    W, H = 1700, 900; s = gok(W, H, 700, "#79c2ee", "#e6f5fc", "#94c36e") + gunes(850, 92, 56) + bulut(120, 130, .8) + bulut(1590, 150, .9) + yol("M0 700V600Q120 540 260 610T560 600H1200Q1400 540 1700 620V700z", "#a7cd8a", "#7ea75f", 2)
    s += agac(90, 750, 260) + dik(200, 330, 1300, 440, "#f3dcb4", k=4) + dik(176, 306, 1348, 34, "#c9b08a", 3, k=4) + cizgi(200, 548, 1500, 548, "#d3b684", 6)
    r = random.Random(3); s += "".join(yol(f"M{r.randint(230,1420)} {r.randint(360,740)}h{r.randint(18,40)}", c="#dcc296", k=4) for _ in range(26))
    def pen(x, y): return dik(x - 40, y - 4, 38, 124, "#5f8f7a", 2) + dik(x + 112, y - 4, 38, 124, "#5f8f7a", 2) + dik(x, y, 110, 116, "#a9d6ec", 2, "#fff", 9) + dik(x - 5, y - 5, 120, 126, "none", 2, k=3) + cizgi(x + 55, y, x + 55, y + 116, "#fff", 8) + dik(x - 14, y + 120, 138, 13, "#fff", 2)
    s += pen(290, 385) + pen(560, 385) + pen(1030, 385) + pen(1310, 385) + pen(290, 600) + pen(1310, 600)
    s += dik(500, 596, 104, 176, "#8a5a36", 3, k=4) + dik(514, 612, 76, 66, "#a9744a", 2) + dik(514, 692, 76, 66, "#a9744a", 2) + el(592, 690, 5, renk="#f2c224")
    for x, c, bx in ((425, "k", 790), (1275, "b", 910)):
        c1, c2 = ("#5a6068", "#17191c") if c == "k" else ("#ffffff", "#d6dee4"); yn = 1 if c == "k" else -1
        s += "".join(dik(a, 236, 13, 72, "#6b7782") for a in (x - 104, x - 8, x + 91)) + cizgi(x - 98, 296, x + 98, 250, "#6b7782", 5) + cizgi(x - 98, 250, x + 98, 296, "#6b7782", 5) + dik(x - 118, 226, 236, 14, "#8b98a4", 2)
        d, u = grad(c1, c2, "x"); s += d + f'<path d="M{x-105} 74V216A105 14 0 0 0 {x+105} 216V74z" fill="{u}" stroke="{K}" stroke-width="4"/>' + "".join(f'<path d="M{x-105} {y}A105 14 0 0 0 {x+105} {y}" fill="none" stroke="{"#6d757d" if c == "k" else "#aab6bf"}" stroke-width="4"/>' for y in (108, 146, 184)) + el(x, 74, 105, 16, "#33383e" if c == "k" else "#ffffff", k=4) + el(x, 70, 34, 7, "#4a5056" if c == "k" else "#e3eaee", k=2.5) + dik(x - 82, 104, 13, 96, "#fff", 6, c="none", k=0, op=.35 if c == "k" else 1)
        q = f"M{x+yn*98} 206H{x+yn*140}V286H{bx}V640"; s += yol(q, c=K, k=19) + yol(q, c="#aab4bc", k=12) + "".join(dik(bx - 14, yy, 28, 10, "#6b7782", 2, k=2) for yy in (380, 480, 580))
        s += yol(f"M{bx} 634V652H{bx+0}", c=K, k=22) + yol(f"M{bx-16} 640H{bx+16}V662Q{bx+16} 672 {bx+10} 672V690H{bx-10}V672Q{bx-16} 672 {bx-16} 662z", "#d9b25a", k=3.5) + dik(bx - 24, 624, 48, 12, "#c79a3c", 5)
    s += dik(730, 712, 240, 60, "#c6cfd6", 0, k=4) + dik(712, 700, 276, 20, "#e9edf0", 5, k=4) + dik(750, 772, 26, 56, "#b9a58a") + dik(924, 772, 26, 56, "#b9a58a") + el(850, 832, 170, 12, "#000", "none", 0, .16)
    s += dik(0, 772, W, 0, "none") + "".join(fide(x, 850, 84, 3, yb=34, tohum=x) for x in (1080, 1170, 1260, 1350, 1440)) + yol("M1040 856Q1260 838 1500 856T1040 856z", "#8a6242") + "".join(yol(f"M{x} 850l-6-18M{x+8} 850l1-22M{x+16} 850l8-16", c="#5f9444", k=3.5) for x in (240, 420, 640, 1580, 60))
    return W, H, s
R["P36"] = p36()

# ---------------- P39
def buz3(x, y, b):
    d_ = b * .34; s = el(x + b * .15, y + 3, b * .72, b * .13, "#000", "none", 0, .18)
    s += cokgen([(x + b / 2, y), (x + b / 2 + d_, y - d_ * .7), (x + b / 2 + d_, y - b - d_ * .7), (x + b / 2, y - b)], "#a9d9f0", "#5f9dbf", 3.5) + cokgen([(x - b / 2, y - b), (x + b / 2, y - b), (x + b / 2 + d_, y - b - d_ * .7), (x - b / 2 + d_, y - b - d_ * .7)], "#effaff", "#5f9dbf", 3.5) + dik(x - b / 2, y - b, b, b, "#cfecfa", 3, "#5f9dbf", 3.5, .95)
    return s + yol(f"M{x-b*.34} {y-b*.3}L{x-b*.02} {y-b*.78}M{x-b*.14} {y-b*.18}L{x+b*.14} {y-b*.6}", c="#fff", k=b * .07) + el(x + b * .26, y - b * .24, b * .05, renk="#fff", c="none", k=0) + el(x + b * .3, y - b * .42, b * .03, renk="#fff", c="none", k=0)
def p39():
    W, H = 1720, 760; yt = 400; s = dik(0, 0, W, yt, "#e3ece6", c="none", k=0) + dik(0, yt, W, 270, "#cfa06c", k=3) + dik(0, 670, W, 90, "#a87846", k=3) + "".join(cizgi(0, y, W, y, "#b98a56", 2.5, op=.7) for y in (450, 510, 580))
    s += dik(980, 50, 560, 230, "#4f7d63", 4, "#9c6d42", 12) + dik(1180, 278, 130, 10, "#c99a6b", 2, k=2)
    kar = lambda x, c: cokgen([(x - 150, 482), (x + 150, 482), (x + 190, 626), (x - 190, 626)], "#000", "none", 0, .15) + cokgen([(x - 154, 474), (x + 146, 474), (x + 184, 616), (x - 192, 616)], c, K, 4)
    X1, X2 = 640, 1400; hx, hy = 446, 236; don = 58; a = math.radians(don); u = (-math.sin(a) * 60, math.cos(a) * 60)
    A, B = (hx - u[0], hy - u[1]), (hx + u[0], hy + u[1])
    s += kar(X2, "#ffffff")
    isk = cokgen([B, A, (X1 + 322, 636), (X1 - 220, 636)], "#ffe36b", "none", 0, .4)
    s += isk + kar(X1, "#24272b") + kirp(isk, f'<polygon points="{X1-154},474 {X1+146},474 {X1+184},616 {X1-192},616" opacity="1"/>').replace('opacity="0.4"', 'opacity="0.13"') + cizgi(*B, X1 - 220, 636, "#c98a00", 3) + cizgi(*A, X1 + 322, 636, "#c98a00", 3)
    s += buz3(X1 - 16, 572, 132) + buz3(X2 - 8, 560, 76)
    s += lamba(190, 560, hx, hy, don, True, "#3f8a7a")
    x, y = 1040, 540; s += el(x + 8, y + 62, 72, 12, "#000", "none", 0, .2) + dik(x - 12, y - 88, 24, 24, "#8b98a4", 3) + g(dik(-9, -82, 18, 18, "#8b98a4", 3), x, y, 1, 40) + dik(x - 18, y - 100, 36, 15, "#d9583c", 5) + el(x, y, 68, renk="#c6cfd6", k=4) + el(x, y, 54, renk="#ffffff", k=3) + yol(f"M{x-38} {y-16}A42 42 0 0 1 {x-10} {y-40}", c="#dfe6ea", k=6)
    return W, H, s
R["P39"] = p39()

# ---------------- P41
def p41():
    W, H = 1700, 1000; s = dik(0, 0, W, H, "#cfe0b4", c="none", k=0); I = Iz(800, 132, 92)
    s += I.yer(-.6, -.6, 10.4, 9.2, "#b9b6ad", c="#8f8c84") + I.yer(-.2, -.2, 9.6, 7.0, "#dfd6c2", c="#a89f88")   # sokak ve ada
    s += cizgi(*I.p(-.4, 7.7), *I.p(9.6, 7.7), "#f4f1e8", 5, "26 20")
    s += I.yer(2.5, 2.4, 4.3, 2.3, "#26292d")
    r = random.Random(2); s += "".join(el(*I.p(r.uniform(2.6, 6.7), r.uniform(2.5, 4.6)), 2.4, 1.4, "#4b5157", "none", 0) for _ in range(110))
    s += "".join(cizgi(*I.p(2.75 + i * .63, 2.45), *I.p(2.75 + i * .63, 3.2), "#f4f4f0", 4) + cizgi(*I.p(2.75 + i * .63, 3.9), *I.p(2.75 + i * .63, 4.65), "#f4f4f0", 4) for i in range(7))
    s += I.yer(-.2, 7.0 - .15, 9.6, .5, "#9c7349", c="#6f4f30")   # çıplak toprak şerit
    s += "".join(el(*I.p(r.uniform(0, 9.2), r.uniform(6.95, 7.25)), r.randint(3, 7), 3, "#7d5a36", "none", 0) for _ in range(60))
    N = []
    ev = ["#f0d6a8", "#e8b9a0", "#cfd9c6", "#f3e3c0", "#d9c3d6", "#bcd3df"]
    for i, x in enumerate((.3, 2.5, 4.7, 6.9)): N.append((x + .3, I.besik(x, .15, 1.45, 1.35, .95, .62, "#5a3825", ev[i])))
    N += [(20, I.besik(7.4, 2.5, 1.4, 1.35, .95, .62, "#5a3825", ev[4])), (21, I.besik(7.4, 4.75, 1.4, 1.35, .95, .62, "#5a3825", ev[5]))]
    # okul: solda, düz koyu gri çatı
    x, y = .1, 5.0; ok_ = I.kutu(.1, 2.5, 1.7, 3.9, 1.6, "#4b5259", "#e8cf8f", pencere=1) + I.yer(.22, 2.62, 1.46, 3.66, "#434950", 1.6, c="#2b2f35", k=2)
    dr = [I.p(1.8, 4.1), I.p(1.8, 4.7), I.p(1.8, 4.7, .72), I.p(1.8, 4.1, .72)]; ok_ += cokgen(dr, "#8a4a34", K, 2.5) + cizgi(*I.p(1.8, 4.4), *I.p(1.8, 4.4, .72), K, 2)
    bx, by = I.p(.35, 2.8, 1.6); ok_ += cizgi(bx, by, bx, by - 84, K, 6) + yol(f"M{bx} {by-82}q22-10 40 0t34 0v34q-18 8-34 0t-40 0z", "#d8322b", k=2.5)
    N.append((9, ok_))
    # durak: sağ altta, siyah metal çatı, bir bank
    z = 1.05; px, py = 5.2, 5.75; d = ""
    d += "".join(cizgi(*I.p(a, b), *I.p(a, b, z), K, 9) + cizgi(*I.p(a, b), *I.p(a, b, z), "#8b98a4", 5) for a, b in ((px + .1, py + .1), (px + 1.7, py + .1)))
    d += cokgen([I.p(px + .1, py + .1, .15), I.p(px + 1.7, py + .1, .15), I.p(px + 1.7, py + .1, .9), I.p(px + .1, py + .1, .9)], "#bfe0ee", "#5b6670", 3, .75)
    d += I.kutu(px + .4, py + .3, 1.0, .25, .08, "#d09a5c", "#a9774a", z=.24, k=2.5) + "".join(cizgi(*I.p(a, py + .5), *I.p(a, py + .5, .24), K, 5) for a in (px + .5, px + 1.3))
    d += "".join(cizgi(*I.p(a, b), *I.p(a, b, z), K, 9) + cizgi(*I.p(a, b), *I.p(a, b, z), "#8b98a4", 5) for a, b in ((px + .1, py + .85), (px + 1.7, py + .85))) + I.kutu(px, py, 1.8, .95, .1, "#1d2023", "#3b4046", z=z)
    N.append((40, d))
    s += "".join(q for _, q in sorted(N, key=lambda a: a[0]))
    return W, H, s
R["P41"] = p41()

# ---------------- P43
def kaplumbaga(x, y, b=1, don=0):
    c = "#7fa873"; s = golge(0, 6, 110, .25) + yol("M-92-20L-124-6-90-4z", c, k=3) + yol("M-66-22C-96-14-104 6-86 10S-46-2-40-18z", c, k=3.5) + yol("M84-34C104-58 146-62 156-40C162-24 140-14 116-16L84-14z", c, k=4) + el(138, -42, 4.5, renk=K) + yol("M156-32q-12 6-22 2", c=K, k=2.5)
    s += yol("M-96-14C-92-66-40-92 8-90S96-58 100-20Q40-2-20-4T-96-14z", "#8a6a3f", k=4) + yol("M-58-14L-44-52-10-62 30-58 58-34 52-10M-44-52L-60-66M-10-62L-6-90M30-58L46-80M58-34L88-46M-10-62L-14-6M30-58L22-6", c="#5d4526", k=3.5) + yol("M-96-14Q40 10 100-20", c="#e0cf9a", k=6) + yol("M-96-10Q40 14 100-16", c=K, k=3)
    return g(s + yol("M44-16C60 6 96 24 118 14S90-10 72-20z", c, k=3.5) + "".join(el(a, q, 4, 3, "#5d8453", "none", 0) for a, q in ((80, 2), (94, 10), (112, -38), (120, -26), (-78, -4))), x, y, b, don)
def p43(t):
    W, H = 860, 660; c, ck, cn = ("#f7efd9", "#dccfa9", "#fbf5e6") if t == 1 else ("#565b61", "#3a3e43", "#6a7076")
    s = gok(W, H, 300, "#7cc6f0", "#e8f6fc", "#4aa3cf") + gunes(100, 86, 48) + bulut(560, 80, .8) + dik(0, 270, W, 200, "#3f9ccb", c="none", k=0) + cizgi(0, 270, W, 270, "#2b6f94", 2.5) + "".join(yol(f"M{x} {y}q14-8 28 0t28 0", c="#cfeaf6", k=3) for x, y in ((520, 292), (660, 306), (760, 286), (640, 330), (770, 346), (420, 286), (300, 282)))
    ust = "M-10 262Q120 262 260 300T560 384T720 428Q800 446 870 452"
    s += yol(f"M640 408Q720 392 870 398V660H640z", "#3f9ccb", "none", 0) + yol(ust + "V670H-10z", c, k=4) + yol("M596 396Q640 380 700 392T870 386V470Q780 462 700 432T596 396z", "#4fb0d9", "none", 0, .85) + yol("M600 398Q650 384 704 396T870 390", c="#fff", k=8)
    r = random.Random(7); f = lambda x: 262 + max(0, x) ** 1.25 * .0415
    for _ in range(420):
        x, y = r.randint(4, 856), r.randint(270, 652)
        if y > f(x) + 14: s += el(x, y, round(r.uniform(1.6, 3.4), 1), renk=ck if r.random() < .75 else cn, c="none", k=0)
    s += yol("M-10 520Q200 506 440 528T870 520", c=ck, k=3, op=.8) + yol("M-10 600Q240 590 480 606T870 598", c=ck, k=3, op=.8)
    # yuva: 10 yumurta (4+3+2+1)
    nx, ny = 300, 560; nk = "#c9b98c" if t == 1 else "#2b2e32"; s += yol(f"M{nx-40} {ny-166}C{nx-46} {ny-120} {nx-150} {ny-90} {nx-150} {ny+4}S{nx-70} {ny+66} {nx} {ny+66}S{nx+150} {ny+66} {nx+150} {ny+4}S{nx+44} {ny-120} {nx+38} {ny-150}z", nk, k=3.5, op=.85)
    d, u = grad("#ffffff", "#dcdcd6", "r"); s += d + "".join(el(nx + (i - (n - 1) / 2) * 52, ny + 26 - j * 44, 25, renk=u, k=3) for j, n in enumerate((4, 3, 2, 1)) for i in range(n))
    return s + kaplumbaga(478, 352, .92, 14)
R["P43"] = paneller([p43(1), p43(2)], 860, 660)

# ---------------- P44
def p44():
    W, H = 1800, 660; s = dik(0, 0, W, H, "#d9a868", c="none", k=0); r = random.Random(4)
    for j, y in enumerate(range(0, 660, 110)): s += dik(-5, y, W + 10, 110, ("#dcae70", "#d3a263")[j % 2], c="#a87846", k=4) + "".join(yol(f"M{r.randint(0,1500)} {y+r.randint(20,90)}q{r.randint(80,140)} {r.randint(-10,10)} {r.randint(200,320)} 0", c="#bd8a4d", k=2.5) for _ in range(5))
    cy = 370; ren = ["#ffffff", "#ccd2d7", "#6a7178", "#1f2226"]; q = 178
    gol = cokgen([(1396, 60), (1754, 60), (1778, 634), (1420, 634)], "#1c1408", "none", 0, .36)
    for i in range(4):
        x = 225 + 450 * i; c = ren[i]; kn = koyult(c, .85) if i < 3 else "#3b4046"
        s += (el(x + 8, cy + 12, q, renk="#000", c="none", k=0, op=.22) if i < 3 else "") + el(x, cy, q, renk=c, k=4) + el(x, cy, q * .7, renk=c, c=kn if i < 3 else "#4b5157", k=5) + yol(f"M{x-q*.84} {cy-q*.3}A{q*.88} {q*.88} 0 0 1 {x-q*.3} {cy-q*.84}", c="#fff", k=8, op=.8 if i < 3 else .25)
        a = 74; D, A, S = "#6b3d1e", "#8a5230", "#3f210d"
        if i == 0: s += dik(x - a, cy - a, 2 * a, 2 * a, D, 20, S, 4)
        elif i == 1: s += yol(f"M{x-a+6} {cy-a+34}Q{x-a+8} {cy-a+4} {x-a+40} {cy-a+6}L{x+30} {cy-a+2}Q{x+a} {cy-a+2} {x+a} {cy-20}Q{x+a+4} {cy+20} {x+a+16} {cy+40}Q{x+a+30} {cy+84} {x+40} {cy+84}Q{x+10} {cy+82} {x-10} {cy+92}Q{x-60} {cy+104} {x-a-12} {cy+78}Q{x-a-32} {cy+50} {x-a} {cy+20}z", D, S, 4)
        elif i == 2: s += yol(f"M{x-104} {cy-10}C{x-122} {cy-62} {x-66} {cy-92} {x-24} {cy-80}S{x+60} {cy-100} {x+92} {cy-58}S{x+110} {cy+10} {x+112} {cy+36}S{x+60} {cy+104} {x+14} {cy+92}S{x-62} {cy+106} {x-94} {cy+66}S{x-92} {cy+22} {x-104} {cy-10}z", D, S, 4) + yol(f"M{x-74} {cy-22}Q{x-64} {cy-56} {x-26} {cy-56}M{x+40} {cy+64}Q{x+76} {cy+52} {x+82} {cy+20}M{x-30} {cy+14}Q{x} {cy-6} {x+30} {cy+8}", c="#a86c44", k=8)
        else: s += dik(x - a, cy - a, 2 * a, 2 * a, D, 0, S, 4)
        if i in (0, 3): s += "".join(dik(x - a + 10 + u * 46, cy - a + 10 + v * 46, 36, 36, A, 5 if i == 0 else 1, S, 2.5) + cizgi(x - a + 16 + u * 46, cy - a + 16 + v * 46, x - a + 38 + u * 46, cy - a + 16 + v * 46, "#b57a50", 3) for u in range(3) for v in range(3))
        if i == 1: s += "".join(yol(f"M{x-a+22+u*44} {cy-a+20+v*42}h28q4 0 3 5l-3 20q-1 5-7 4l-20-2q-5-1-4-6z", A, S, 2, .8) for u in range(3) for v in range(2)) + yol(f"M{x-52} {cy+60}Q{x-20} {cy+72} {x+10} {cy+58}", c="#a86c44", k=7)
    s += gol
    s += dik(1392, 14, 366, 122, "#c99a6b", 3, k=4) + dik(1392, 62, 366, 26, "#e6cf9c", c="#b99a5a", k=2) + cizgi(1392, 75, 1758, 75, "#8a5a36", 3) + yol("M1392 14L1410 24H1740L1758 14", c="#a87846", k=2)
    return W, H, s
R["P44"] = p44()

# ---------------- P45
def bidon(x, y, renk, w=104, h=150):
    c1, c2, ck = ("#5a6068", "#17191c", "#6d757d") if renk == "k" else ("#ffffff", "#d6dee4", "#9aa7b1"); a = w / 2; d, u = grad(c1, c2, "x")
    return golge(x, y + 2, a) + d + f'<path d="M{x-a} {y-h}V{y-8}A{a} 9 0 0 0 {x+a} {y-8}V{y-h}z" fill="{u}" stroke="{K}" stroke-width="4"/>' + "".join(f'<path d="M{x-a} {yy}A{a} 9 0 0 0 {x+a} {yy}" fill="none" stroke="{ck}" stroke-width="4"/>' for yy in (y - h * .68, y - h * .36)) + el(x, y - h, a, 10, "#33383e" if renk == "k" else "#ffffff", k=4) + el(x + 22, y - h - 3, 11, 5, "#c6cfd6", k=2.5)
def p45(t):
    W, H = 590, 680; yb = 560; d, u = grad("#a9d8f2", "#eef8fc"); s = d + dik(0, 0, W, yb, u, c="none", k=0) + dik(0, yb, W, H - yb, "#8fbf69", c="none", k=0) + cizgi(0, yb, W, yb, "#5f8a44", 3)
    x0, x1, ye = 56, 552, 226; cat = f"M{x0} {yb}V{ye}L{(x0+x1)/2:.0f} 96L{x1} {ye}V{yb}z"
    s += yol(cat, "#e3f5ee", "none", 0, .75) + dik(x0, yb - 14, x1 - x0, 30, "#b98d62", c=K, k=3)
    m = .466; T = []; renk = "b" if t == 2 else "k"; xs = (252, 366, 480)
    for x in xs: s += bidon(x, yb - 16, renk)
    if t == 3:
        px, pt = 134, 226
        s += cokgen([(px + 20, pt), (x1 - 4, pt + (x1 - px - 24) * m), (x1 - 4, yb - 14), (px + 20, yb - 14)], "#33414d", "none", 0, .3) + dik(px - 22, yb - 28, 66, 14, "#7d5230", 2) + dik(px, pt, 22, yb - 14 - pt, "#a9774a", 2, k=4) + cizgi(px + 11, pt + 14, px + 11, yb - 36, "#7d5230", 2.5)
        uc = [(px - 2, y) for y in (268, 344, 420)]
    else: uc = [(x - 34, yb - 16 - 150 - 8) for x in xs]
    if t < 3: uc = [(xs[0] - 54, 470)] + [(x - 30, 384) for x in xs[1:]]
    # fideler
    s += dik(80, yb - 6, 448, 30, "#8a5a36", 4) + el(304, yb - 5, 218, 5, "#4d3526", "none", 0) + "".join(fide(104 + i * 50, yb - 4, 46, 2, yb=20, tohum=i) for i in range(9))
    s += yol(f"M{x0} {ye}H{x1}M{(x0+x1)/2:.0f} 96V{ye}M{x0+165} {ye}V{yb-20}M{x0+331} {ye}V{yb-20}M{x0+124} 161V{ye}M{x1-124} 161V{ye}", c="#7f9aa6", k=5, op=.75) + yol(cat, c=K, k=13) + yol(cat, c="#f4f9fb", k=7)
    for a, b in uc: l = min(a - 8, 420); s += ok(a - l, b - l * m, a, b, "#f5a800", 9, uc=32)
    return s
R["P45"] = paneller([p45(1), p45(2), p45(3)], 590, 680)
if __name__ == "__main__": bas(__file__, R)
