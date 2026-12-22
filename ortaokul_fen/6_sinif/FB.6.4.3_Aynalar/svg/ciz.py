import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
R = {}
_s = [0]
def bulanik(s, b=14):
    _s[0] += 1; i = f"b{_s[0]}"; return f'<filter id="{i}" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="{b}"/></filter><g filter="url(#{i})">{s}</g>'
def kirp(ic, sekil):
    i = _id2(); return f'<clipPath id="{i}">{sekil}</clipPath><g clip-path="url(#{i})">{ic}</g>'
def _id2(): _s[0] += 1; return f"k{_s[0]}"
def canak(x, y, r, don=0, cukur=True, q=.34, D=.62, kenar=True, delik=0, sik=True):
    """Parlak çanak. Yerel eksen yukarı (0,-1): yansıtıcı yüzün baktığı yön; don ile döner. q: ağız elipsinin basıklığı, D: derinlik."""
    ry = r * q; h = r * D * math.sqrt(1 - q * q) * 1.33
    if cukur:
        d, u = grad("#8d9ba6", "#5d6b76", "x"); s = d + yol(f"M{-r} 0C{-r*.92} {h} {-r*.4} {h} 0 {h}S{r*.92} {h} {r} 0z", u, k=4) + yol(f"M{-r*.7} {h*.62}Q{-r*.3} {h*.9} {r*.1} {h*.9}", c="#c3ced6", k=6, op=.7)
        d, u = grad("#6f7f8b", "#ffffff", "x", "#c6d3dc"); s += d + el(0, 0, r, ry, u, k=4)
        for t, o in ((.8, .55), (.58, .6), (.34, .7)): s += el(0, ry * (1 - t) * .5, r * t, ry * t, "none", "#7b8b97", 2.5, o)
        s += yol(f"M{r*.42} {-ry*.62}Q{r*.8} {-ry*.3} {r*.82} {ry*.1}Q{r*.7} {ry*.3} {r*.5} {ry*.42}Q{r*.66} {-ry*.1} {r*.42} {-ry*.62}z", "#ffffff", "none", 0, .85)
        s += yol(f"M{-r*.9} {ry*.1}Q{-r*.55} {-ry*.95} {r*.1} {-ry*.92}", c="#4f5e69", k=7, op=.35)
        if delik: s += el(0, ry * .4, delik, delik * q * 1.1, "#1f2933", k=3)
        if kenar: s += el(0, 0, r, ry, "none", "#eef3f6", 9) + el(0, 0, r + 4, ry + 4, "none", K, 3)
    else:
        d, u = grad("#ffffff", "#73828e", "r", "#c6d3dc"); s = el(0, 0, r, ry, "#8b98a4", k=4) + d + f'<path d="M{-r} 0C{-r*.92} {-h} {-r*.4} {-h} 0 {-h}S{r*.92} {-h} {r} 0A{r} {ry} 0 0 1 {-r} 0z" fill="{u}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
        s += yol(f"M{-r*.86} {-h*.28}A{r*.9} {ry*.86} 0 0 0 {r*.86} {-h*.28}M{-r*.62} {-h*.66}A{r*.66} {ry*.6} 0 0 0 {r*.62} {-h*.66}", c="#7b8b97", k=2.5, op=.6)
        s += yol(f"M{-r*.62} {-h*.42}Q{-r*.42} {-h*.84} {-r*.08} {-h*.88}Q{-r*.3} {-h*.62} {-r*.4} {-h*.3}z", "#fff", "none", 0, .92)
        if kenar: s += f'<path d="M{-r} 0A{r} {ry} 0 0 0 {r} 0" fill="none" stroke="{K}" stroke-width="12"/><path d="M{-r} 0A{r} {ry} 0 0 0 {r} 0" fill="none" stroke="#eef3f6" stroke-width="6"/>'
    return g(s, x, y, 1, don)
def caydanlik(x, y, b=1, renk="#2b323a"):  # taban ortası
    s = yol("M46-28C74-34 72-66 96-74L88-84C58-80 62-54 44-54z", renk) + yol("M-56-22C-62-62-44-84 0-84S62-62 56-22Q54 0 40 0H-40Q-54 0-56-22z", renk) + yol("M-34-82Q0-98 34-82z", "#46525d") + el(0, -98, 8, renk="#8a5a36") + yol("M-44-74C-50-150 50-150 44-74", c=K, k=10) + yol("M-44-74C-50-150 50-150 44-74", c="#6b7782", k=5)
    return g(s + yol("M-42-26Q-46-56-28-68", c="#fff", k=6, op=.45), x, y, b)

# ---------------- P15
def p15(cukur):
    W, H = 860, 640; yb = 440; s = gok(W, H, yb, "#7cc3ee", "#e5f4fb", "#8fc26a")
    s += yol("M0 440V380Q90 300 200 370T420 340T640 372T860 320V440z", "#7fa9a0", "#5f877f", 2) + yol("M150 346l28-20 34 20-20 4-14-6-14 8z", "#fff", "none", 0) + cizgi(0, yb, W, yb, K, 2, op=.5)
    s += bulut(700, 90, .8) + gunes(96, 92, 50) + "".join(yol(f"M{x} {y}l-5-16M{x+7} {y}l1-20M{x+14} {y}l7-14", c="#5b8a42", k=3) + (el(x + 8, y - 22, 5, renk=c, c="none", k=0) if c else "") for x, y, c in ((60, 600, "#fff"), (140, 520, ""), (330, 612, "#ffd84a"), (430, 500, ""), (700, 606, "#fff"), (810, 520, "#ffd84a"), (790, 620, ""), (240, 480, "#fff")))
    cx, cy = 575, 372
    s += golge(cx + 20, 592, 170) + yol(f"M{cx+30} {cy+60}L{cx-50} 590M{cx+40} {cy+60}L{cx+140} 590M{cx+40} {cy+60}L{cx+44} 580", c=K, k=17) + yol(f"M{cx+30} {cy+60}L{cx-50} 590M{cx+40} {cy+60}L{cx+140} 590M{cx+40} {cy+60}L{cx+44} 580", c="#8b6a4a", k=10)
    kx, ky = 398, 276   # çaydanlık tabanı
    s += golge(214, 592, 80) + yol("M214 590V96H398V150", c=K, k=15) + yol("M214 590V96H398V150", c="#6b7782", k=8) + yol("M154 594L214 556L274 594", c=K, k=13) + yol("M154 594L214 556L274 594", c="#6b7782", k=7)
    s += canak(cx, cy, 205, -55, cukur, .36, .62) if cukur else canak(cx - 20, cy - 10, 205, -55, False, .36, .5)
    s += caydanlik(kx, ky, .92)
    if cukur: s += buhar(kx + 112, ky - 100, 80, 2, 26, "#ffffff") + buhar(kx + 112, ky - 100, 80, 2, 26, "#c5d2da") + buhar(kx + 4, ky - 140, 76, 3, 30, "#ffffff")
    else: s += "".join(yol(f"M{kx+a} {ky+b}q-7 10 0 15q7-5 0-15z", "#9fd8f7", "#2f78b7", 1.6) for a, b in ((-28, -46), (-6, -30), (18, -54), (32, -28), (-36, -22), (6, -62)))
    return s
R["P15"] = paneller([p15(1), p15(0)], 860, 640)

# ---------------- P16
def p16(tip):
    W, H = 580, 640; cx, cy, r = 290, 288, 238; s = masa(W, H, 560, "#5c6f86", "#f3e9dc") + golge(cx, 604, 170)
    s += yol(f"M{cx-120} 604Q{cx-110} 578 {cx-20} 572V516H{cx+20}V572Q{cx+110} 578 {cx+120} 604z", "#aab4bc") + el(cx, cy, r + 20, renk="#c6cfd6", k=4) + el(cx, cy, r + 6, renk="#7b8791", k=3)
    d, u = grad("#5f707d", "#eaf2f6", "y", "#b4c5d0"); ic = d + el(cx, cy, r, renk=u, c="none", k=0)
    ic += el(cx, cy + 18, r * .84, r * .82, "#ffffff", "none", 0, .13) + el(cx, cy + 32, r * .62, r * .6, "#ffffff", "none", 0, .14) + el(cx, cy + 42, r * .38, r * .36, "#ffffff", "none", 0, .16)
    def m(b, ters):  # yaklaşık 200 birim boyunda, ortası (0,0)
        q = yol("M-54 100Q-52 84-30 84H30Q52 84 54 100z", "#c79a3c") + yol("M50 92q26-4 24-20t-22-6", c="#c79a3c", k=6) + dik(-21, -36, 42, 122, "#fbf0d2", 4) + yol("M-21-30q4 34 11 34t8-36z", "#fff", K, 1.5) + cizgi(0, -36, 0, -50, "#3a3a3a", 4) + el(0, -62, 46, 50, "#ffe36b", "none", 0, .35) + alev(0, -42, 62, False)
        return g(q, cx, cy, b, 180 if ters else 0)
    ic += {1: g(m(.46, 1), 0, 0), 2: m(2.05, 0), 3: m(1.16, 1)}[tip]
    s += kirp(ic, f'<circle cx="{cx}" cy="{cy}" r="{r}"/>') + el(cx, cy, r, renk="none", k=4) + yol(f"M{cx-r*.9} {cy-r*.12}A{r*.9} {r*.9} 0 0 1 {cx-r*.35} {cy-r*.83}", c="#3f4e59", k=9, op=.35) + yol(f"M{cx+r*.9} {cy+r*.12}A{r*.9} {r*.9} 0 0 1 {cx+r*.35} {cy+r*.83}", c="#fff", k=9, op=.8)
    return s
R["P16"] = paneller([p16(1), p16(2), p16(3)], 580, 640)

# ---------------- P29
def p29():
    W, H = 1800, 620; cy = 305; s = dik(0, 0, W, H, "#b8c0c7", c="none", k=0)
    s += "".join(yol(d, c="#a2abb3", k=k_, op=.6) for d, k_ in (("M-20 90Q400 30 760 110T1820 60", 9), ("M-20 540Q300 600 700 545T1400 580T1820 520", 11), ("M200 -10Q260 200 180 400T240 640", 7), ("M1560 -10Q1500 260 1590 420T1550 640", 8)))
    s += yol("M-20 98Q400 38 760 118T1820 68M-20 549Q300 609 700 554T1400 589T1820 529", c="#d3dae0", k=6, op=.8)
    s += cizgi(30, cy, 1770, cy, "#66727d", 3, "14 12")
    for x in (120, 306): s += el(x + 4, cy + 60, 86, 10, "#000", "none", 0, .16) + pil(x, cy + 46, 156, 92)
    # gövde
    s += el(660, cy + 116, 200, 14, "#000", "none", 0, .18)
    d, u = grad("#ef7a5a", "#a8331e", "y", "#d94f33"); s += d + yol(f"M450 {cy-78}H770L850 {cy-108}V{cy+108}L770 {cy+78}H450A26 78 0 0 1 450 {cy-78}z", u, k=4)
    s += "".join(yol(f"M{x} {cy-78}A26 78 0 0 0 {x} {cy+78}", c="#7d2413", k=5, op=.6) for x in (490, 516, 542, 730)) + el(850, cy, 36, 108, "#7d2413", k=4) + el(854, cy, 28, 90, "#3a1a12", "none", 0)
    s += dik(590, cy - 64, 92, 34, "#3b4654", 16) + dik(634, cy - 58, 40, 22, "#e9edf0", 10, k=2) + cizgi(470, cy - 60, 770, cy - 60, "#fff", 6, op=.45)
    # ampul (duy solda)
    s += g(ampul(0, 0, 40, False), 950, cy, 1, 90)
    # reflektör: ağzı sağa
    s += el(1300, cy + 208, 130, 13, "#000", "none", 0, .18) + canak(1305, cy, 192, 90, True, .42, .72, True, 34)
    # cam
    s += el(1622, cy + 206, 78, 11, "#000", "none", 0, .16) + el(1614, cy, 78, 192, "#8fb4c6", k=3) + el(1626, cy, 78, 192, "#e6f5fc", k=4, op=.93) + el(1626, cy, 64, 172, "none", "#9fbccb", 3) + yol(f"M1590 {cy+70}L1640 {cy-110}M1622 {cy+90}L1664 {cy-60}", c="#fff", k=10)
    return W, H, s
R["P29"] = p29()

# ---------------- P30
_ren = ["#e8a33d", "#6fb7e8", "#e87a9a", "#8bc26a", "#b58ad6", "#f2d13f", "#d9694a", "#5fb8a8", "#c9955f", "#9aa6b0", "#f0a6b8", "#7f9be0"]
def oyuncak(i, x, y, b=1, yuz=False):
    c = _ren[i]; t = i % 6; s = ""
    if t == 0: s += el(-14, -56, 8, renk=c) + el(14, -56, 8, renk=c)                       # ayı
    elif t == 1: s += el(-8, -66, 6, 17, c) + el(8, -66, 6, 17, c)                          # tavşan
    elif t == 2: s += cokgen([(-20, -46), (-17, -66), (-4, -56)], c) + cokgen([(20, -46), (17, -66), (4, -56)], c)  # kedi
    elif t == 3: s += el(-10, -58, 8, renk=c) + el(10, -58, 8, renk=c)                      # kurbağa
    elif t == 4: s += el(-22, -42, 13, 15, c) + el(22, -42, 13, 15, c)                      # fil
    s += yol("M-19 0C-26-26-12-34 0-34S26-26 19 0z", c) + el(0, -42, 19, 17, c)
    if t == 5: s += yol("M-4-58q4-14 10-8", c=K, k=3) 
    if yuz:
        s += el(-7, -45, 2.6, renk=K, k=0) + el(7, -45, 2.6, renk=K, k=0) + el(0, -13, 10, 10, "#fff", "none", 0, .55)
        s += (yol("M-8-38L0-30L8-38z", "#f08a24", K, 2) if t == 5 else yol("M0-40Q-4-22 5-22", c=c, k=7) if t == 4 else yol("M-6-36Q0-31 6-36", c=K, k=2.4))
    else: s += (el(0, -9, 7, renk="#fff", k=2) if t == 1 else yol("M0-6q16 6 20-10", c=K, k=4) if t in (2, 4) else el(0, -8, 5, renk=c, k=2)) 
    return g(s, x, y, b)
def p30(tum):
    W, H = 860, 640; s = dik(0, 0, W, 400, "#f6ead7" , c="none", k=0) + "".join(dik(x, 0, 60, 400, "#f1dfc4", c="none", k=0) for x in range(20, 860, 120))
    s += dik(0, 396, W, 190, "#b9824f") + "".join(cizgi(0, y, W, y, "#9c6a3c", 2, op=.6) for y in (430, 478, 534)) + dik(0, 586, W, 60, "#8f6036")
    cx = 430
    if not tum:
        cy = 330; s += golge(cx, 452, 70) + dik(cx - 50, 438, 100, 14, "#5b6670", 5) + dik(cx - 6, 384, 12, 56, "#8b98a4", 3) + dik(cx - 52, cy - 62, 104, 124, "#5b6670", 5)
        ic = dik(cx - 44, cy - 54, 88, 108, "#dcecf5", c="none", k=0) + dik(cx - 44, cy + 26, 88, 30, "#c99a6b", c="none", k=0) + oyuncak(5, cx - 21, cy + 42, .84, True) + oyuncak(6, cx + 21, cy + 42, .84, True)
        s += kirp(ic, f'<rect x="{cx-44}" y="{cy-54}" width="88" height="108"/>') + dik(cx - 44, cy - 54, 88, 108, "none", 2) + yol(f"M{cx-34} {cy-26}l20-22", c="#fff", k=5)
    else:
        cy, r = 214, 194; s += golge(cx, 456, 130) + yol(f"M{cx-110} 454Q{cx-90} 436 {cx-14} 432V396H{cx+14}V432Q{cx+90} 436 {cx+110} 454z", "#5b6670") + el(cx, cy, r + 14, renk="#5b6670", k=4) + el(cx, cy, r + 4, renk="#c6cfd6", k=2)
        d, u = grad("#ffffff", "#8fa9b8", "r", "#dcecf5"); ic = d + el(cx, cy, r, renk=u, c="none", k=0) + yol(f"M{cx-200} {cy+44}Q{cx} {cy+92} {cx+200} {cy+44}V{cy+200}H{cx-200}z", "#c99a6b", "#8f6036", 2, .85)
        for i in range(12):
            t = (i - 5.5) / 5.5; x = cx + 163 * math.sin(t * 1.15) / math.sin(1.15); b = .5 * (1 - .28 * t * t); ic += g(oyuncak(i, 0, 0, b, True), x, cy + 84 - 26 * t * t, 1, -11 * t)
        s += kirp(ic, f'<circle cx="{cx}" cy="{cy}" r="{r}"/>')
        s += kirp(bulanik(el(cx, cy, r - 2, renk="none", c="#34434f", k=40), 13), f'<circle cx="{cx}" cy="{cy}" r="{r}"/>') + el(cx, cy, r, renk="none", k=3)
        s += yol(f"M{cx-140} {cy-60}Q{cx-110} {cy-130} {cx-40} {cy-150}Q{cx-86} {cy-112} {cx-104} {cy-50}Q{cx-122} {cy-40} {cx-140} {cy-60}z", "#fff", "none", 0, .92) + el(cx - 96, cy - 26, 10, 14, "#fff", "none", 0, .8)
    for i in range(12): s += golge(76 + i * 64.4, 562, 26) + oyuncak(i, 76 + i * 64.4, 560, 1.16)
    return s
R["P30"] = paneller([p30(0), p30(1)], 860, 640)

# ---------------- P31
def p31(tip):
    W, H = 590, 560; r = random.Random(8); s = dik(0, 0, W, H, "#6d7480", c="none", k=0)
    for _ in range(46): a, b = r.randint(0, W), r.randint(0, 470); s += yol(f"M{a} {b}q{r.randint(8,26)} {r.randint(-8,8)} {r.randint(28,54)} {r.randint(-4,4)}", c=r.choice(["#5f6672", "#7b828e"]), k=3, op=.6)
    s += yol("M430 0l-14 40 18 30-10 34M0 250l34 10 14 26", c="#4d535e", k=2.5) + dik(0, 480, W, 80, "#555b52", c="none", k=0) + cizgi(0, 480, W, 480, "#3a3f3a", 3) + "".join(yol(f"M{x} {500+x%37}q30-10 60 0", c="#444a42", k=3) for x in range(10, 590, 90))
    s += "".join(yol(f"M{x} 482l-6-22M{x+7} 482l2-28M{x+14} 482l9-18", c="#4c6b48", k=4) for x in (40, 470, 540))
    # tuğla: 120 px
    s += dik(44, 60, 136, 58, "#5a606b", 3, c="#4d535e", k=2) + dik(52, 68, 120, 42, "#a8452f", 2) + yol("M62 80h22M98 96h30M140 78h18", c="#82301f", k=3)
    x, y = 330, 270
    if tip == 1: s += bulanik(el(x, y, 90, renk="#fff0b0", c="none", k=0), 5) + el(x, y, 84, renk="#fff3c0", c="none", k=0, op=.6)
    elif tip == 2: s += bulanik(el(x, y, 34, renk="#fff6c8", c="none", k=0), 13) + "".join(cizgi(x + 20 * math.cos(a), y + 20 * math.sin(a), x + q * math.cos(a), y + q * math.sin(a), "#fffbe0", 3, op=.85) for a, q in ((i * math.pi / 6, 52 if i % 2 else 36) for i in range(12))) + el(x, y, 13, renk="#ffffff", c="#fff6c8", k=3)
    else: s += bulanik(el(x - 20, y - 10, 300, 236, "#fff0b0", "none", 0, .2), 22)
    return s
R["P31"] = paneller([p31(1), p31(2), p31(3)], 590, 560)

# ---------------- P35
def zemin35(W, H, a, b, yy=360): return dik(0, 0, W, yy, a, c="none", k=0) + dik(0, yy, W, H - yy, b, c="none", k=0) + cizgi(0, yy, W, yy, K, 2, op=.4)
def oyuk(x, y, rx, ry):
    d, u = grad("#5c6b77", "#ffffff", "y", "#b9c7d1"); s = d + el(x, y, rx, ry, u, k=4)
    for t, o in ((.8, .5), (.58, .55), (.36, .6)): s += el(x, y + ry * (1 - t) * .3, rx * t, ry * t, "none", "#6f7f8b", 2.5, o)
    s += yol(f"M{x-rx*.6} {y+ry*.5}Q{x} {y+ry*1.05} {x+rx*.6} {y+ry*.5}Q{x} {y+ry*.8} {x-rx*.6} {y+ry*.5}z", "#fff", "none", 0, .95) + yol(f"M{x-rx*.8} {y-ry*.3}Q{x-rx*.5} {y-ry*.86} {x+rx*.1} {y-ry*.88}", c="#3f4e59", k=8, op=.4)
    return s + el(x, y, rx, ry, "none", "#eef3f6", 9) + el(x, y, rx + 5, ry + 5, "none", K, 3)
W5, H5 = 430, 500
a = zemin35(W5, H5, "#f7ecd9", "#d9a974", 400) + yol("M222 214C214 130 236 70 282 26Q300 14 310 26T296 56C262 92 250 140 254 214z", "#aebbc5", k=4) + yol("M236 200C230 140 250 90 288 44", c="#fff", k=5, op=.9) + el(302, 32, 6, renk="#f7ecd9") + golge(238, 402, 120) + yol("M116 292Q130 404 238 408T360 292z", "#8d9ba6", k=4) + oyuk(238, 288, 122, 104)
d, u = grad("#ffffff", "#5c6b77", "r", "#b9c7d1")
b = zemin35(W5, H5, "#e2ecef", "#7f98a3", 390) + golge(225, 414, 130, .25) + d + el(225, 266, 148, renk=u, k=4) + yol("M118 226Q132 150 208 136Q160 176 150 236Q132 252 118 226z", "#fff", "none", 0, .95) + yol("M96 320Q225 376 354 318", c="#4f5e69", k=5, op=.35) + yol("M250 396Q330 380 356 300", c="#eaf2f6", k=7, op=.8)
d, u = grad("#f4f9fc", "#8fa1ae", "x", "#c6d3dc")
c = zemin35(W5, H5, "#ece7f3", "#a59abb", 330) + cokgen([(104, 398), (170, 418), (392, 110), (330, 94)], "#000", "none", 0, .18) + d + cokgen([(74, 374), (142, 392), (372, 84), (306, 66)], u, k=4) + cokgen([(74, 374), (142, 392), (142, 406), (74, 388)], "#6f7f8b") + cokgen([(142, 392), (372, 84), (372, 98), (142, 406)], "#8d9ba6") + yol("M140 350L306 126M168 356L280 206", c="#fff", k=8, op=.95)
e = zemin35(W5, H5, "#e6f1e4", "#8fb08a", 390) + golge(230, 420, 150, .25) + yol("M196 92C330 74 402 160 398 262S312 424 196 414z", "#8d9ba6", k=4) + yol("M330 140Q372 200 362 290", c="#dfe8ee", k=9, op=.8) + oyuk(196, 252, 138, 162)
R["P35"] = paneller([q + isaret(t, 44, 456, b=24) for q, t in ((a, "yildiz"), (b, "ucgen"), (c, "daire"), (e, "kare"))], W5, H5)

# ---------------- P51
def p51():
    W, H = 1760, 720; r = random.Random(6); s = dik(0, 0, W, H, "#cfe0e6", c="none", k=0) + cokgen([(90, 130), (1670, 130), (1800, 668), (-40, 668)], "#ecd0a2") + dik(-10, 668, 1800, 60, "#cfa870")
    s += "".join(yol(f"M{880+(x-880)*.88} 134L{x} 666", c="#d9b884", k=2.5, op=.8) for x in range(-20, 1800, 118))
    q, ro, y = .42, 158, 262
    for x, t in ((330, 0), (880, 1), (1430, 2)):
        s += el(x + 16, 464, 116, 16, "#000", "none", 0, .18) + dik(x - 90, 446, 180, 20, "#4a5560", 8) + dik(x - 7, 416, 14, 34, "#6b7782", 2)
        if t == 0:
            d, u = grad("#ffffff", "#a9c0cf", "x", "#dcecf5"); s += el(x + 13, y, ro * q, ro, "#5b6670", k=4) + dik(x, y - ro, 13, 5, "#5b6670", k=2) + d + el(x, y, ro * q, ro, u, k=4) + el(x, y, ro * q - 6, ro - 8, "none", "#fff", 5) + yol(f"M{x-26} {y+66}L{x+18} {y-84}M{x-2} {y+84}L{x+34} {y-40}", c="#fff", k=9)
        elif t == 1: s += canak(x, y, ro, -90, True, q, .62)
        else: s += canak(x + 14, y, ro, -90, False, q, .62)
    # ördek
    dx, dy = 560, 610; s += el(dx + 6, dy + 2, 96, 13, "#000", "none", 0, .18)
    s += yol(f"M{dx-92} {dy-62}Q{dx-60} {dy-66} {dx-34} {dy-58}C{dx-10} {dy-52} {dx+4} {dy-66} {dx+4} {dy-86}C{dx-16} {dy-150} {dx+88} {dy-160} {dx+84} {dy-96}C{dx+82} {dy-74} {dx+70} {dy-66} {dx+72} {dy-52}C{dx+96} {dy-10} {dx+40} {dy} {dx} {dy}H{dx-20}C{dx-80} {dy} {dx-94} {dy-30} {dx-92} {dy-62}z", "#ffd83d", k=4)
    s += yol(f"M{dx+82} {dy-112}Q{dx+112} {dy-114} {dx+116} {dy-102}Q{dx+104} {dy-88} {dx+80} {dy-92}z", "#f08a24") + el(dx + 52, dy - 112, 6, renk=K) + el(dx + 54, dy - 114, 2, renk="#fff", c="none", k=0) + yol(f"M{dx-56} {dy-42}Q{dx-20} {dy-60} {dx+12} {dy-40}Q{dx-4} {dy-14} {dx-36} {dy-18}Q{dx-54} {dy-24} {dx-56} {dy-42}z", "#f2c224")
    s += cokgen([(850, 590), (1500, 556), (1508, 612), (856, 648)], "#000", "none", 0, .15) + cetvel(846, 580, 650, 58, 25, "#f3d27a", -3)
    return W, H, s
R["P51"] = p51()

# ---------------- P57 (çocuk çizilmedi)
def p57():
    W, H = 1700, 760; yb = 520; d, u = grad("#66b6ec", "#e6f5fc"); s = d + dik(0, 0, W, yb, u, c="none", k=0) + bulut(1420, 120, 1.1) + bulut(560, 80, .7) + gunes(150, 130, 74)
    r = random.Random(9); x = -10
    while x < W:
        w, h = r.randint(90, 150), r.randint(90, 210); s += dik(x, 430 - h, w, h + 40, r.choice(["#c9b6a4", "#b8c2cb", "#d6c5a8", "#bfa9a0"]), c="#8b98a4", k=2) + "".join(dik(x + 16 + i * 32, 446 - h + j * 40, 15, 20, "#8fa3b2", c="none", k=0) for i in range((w - 20) // 32) for j in range(max(1, h // 46))); x += w + r.randint(0, 24)
    s += dik(0, 420, W, 100, "#e9dcc4") + dik(0, 408, W, 20, "#cdbb9b") + "".join(cizgi(x, 430, x, 520, "#cdbb9b", 3) for x in range(80, 1700, 170))
    s += dik(0, yb, W, H - yb, "#c98f6b") + "".join(cizgi(850 + (x - 850) * .8, yb, x, H, "#ab7250", 3) for x in range(-200, 1950, 130)) + "".join(cizgi(0, y, W, y, "#ab7250", 3) for y in (560, 616, 688))
    s += saksi(1540, 690, 130, 110) + fide(1540, 582, 190, 4, tohum=3)
    cx, cy, ro = 940, 372, 268
    s += golge(cx + 60, 706, 250, .2) + "".join(yol(f"M{cx+60} {cy+90}L{a} 700M{cx+60} {cy+90}L{b} 704M{cx+60} {cy+90}L{c} 668", c=q, k=k_) for a, b, c in ((850, 1180, 1010),) for q, k_ in ((K, 20), ("#6b7782", 12)))
    s += canak(cx, cy, ro, -68, True, .36, .6)
    # odak: çanak ekseni üzerinde koyu levha
    a_ = math.radians(22); ux, uy = -math.cos(a_), -math.sin(a_); fx, fy = cx + ux * 330, cy + uy * 330
    px, py = 500, 706
    s += yol(f"M{px} {py}V{fy+4}H{fx-8}", c=K, k=16) + yol(f"M{px} {py}V{fy+4}H{fx-8}", c="#8b98a4", k=9) + dik(px - 70, py - 12, 140, 18, "#5b6670", 5)
    s += g(dik(-62, -9, 124, 18, "#2b2f36", 3) + cizgi(-54, 5, 54, 5, "#59616b", 3), fx, fy, 1, -68)
    qx, qy = fx - ux * 10, fy - uy * 10
    s += bulanik(el(qx, qy, 40, renk="#fff3a0", c="none", k=0), 12) + "".join(cizgi(qx + 16 * math.cos(t), qy + 16 * math.sin(t), qx + l * math.cos(t), qy + l * math.sin(t), "#fffbe0", 4) for t, l in ((i * math.pi / 5, 52 if i % 2 else 36) for i in range(10))) + el(qx, qy, 15, renk="#fff", c="#ffe36b", k=4)
    # tuğla ve tencere: çanağın alt kenarının dibinde
    tx, ty = 726, 716; s += golge(tx, ty + 3, 100, .25) + dik(tx - 86, ty - 40, 172, 40, "#b5532f") + cizgi(tx - 74, ty - 14, tx + 74, ty - 14, "#8a3a1f", 3)
    s += yol(f"M{tx-68} {ty-116}V{ty-54}Q{tx-68} {ty-40} {tx-52} {ty-40}H{tx+52}Q{tx+68} {ty-40} {tx+68} {ty-54}V{ty-116}z", "#3f6fa8", k=4) + yol(f"M{tx-68} {ty-98}h-22v18h22M{tx+68} {ty-98}h22v18h-22", c=K, k=6) + yol(f"M{tx-74} {ty-116}Q{tx} {ty-146} {tx+74} {ty-116}z", "#5d8cc4", k=4) + el(tx, ty - 138, 10, 8, "#2b323a") + cizgi(tx - 50, ty - 102, tx - 50, ty - 58, "#fff", 7, op=.55)
    return W, H, s
R["P57"] = p57()
if __name__ == "__main__": bas(__file__, R)
