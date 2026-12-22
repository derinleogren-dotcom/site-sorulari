import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *; from svciz import _id
R = {}
PEMBE, PK = "#f4b6b1", "#b9605f"
rnd = random.Random

# ---------- ortak parçalar
def boru(p, w, renk, c=K, k=3.5, op=1):
    """p: merkez noktaları, w: her noktadaki genişlik (sayı ya da liste)."""
    n = len(p); w = w if isinstance(w, list) else [w] * n; a, b = [], []
    for i, (x, y) in enumerate(p):
        x0, y0 = p[max(i-1, 0)]; x1, y1 = p[min(i+1, n-1)]; d = math.hypot(x1-x0, y1-y0) or 1
        nx, ny = -(y1-y0)/d, (x1-x0)/d; h = w[i]/2
        a.append((x+nx*h, y+ny*h)); b.append((x-nx*h, y-ny*h))
    f = lambda q: "L".join(f"{u:.1f} {v:.1f}" for u, v in q)
    return yol(f"M{f(a)}L{f(b[::-1])}z", renk, "none", 0, op) + yol("M"+f(a), c=c, k=k) + yol("M"+f(b), c=c, k=k)
def kalin(d, w, renk, c=K, k=3.5, uc="butt", ek=""):
    u = f'stroke-linecap="{uc}"'
    f = lambda q, r: f'<path d="{d}" fill="none" stroke="{r}" stroke-width="{q}" stroke-linejoin="round" {u} {ek}/>'
    return f(w+2*k, c) + f(w, renk)
def kirp(d, ic):
    i = _id(); return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
def balon(x, y, r, renk="#f29aa9", burus=False, don=0):
    if burus:
        s = yol(f"M-9 0C{-r*.9} {r*.35} {-r*.75} {r*1.1} {-r*.35} {r*1.55}Q{-r*.1} {r*1.45} 0 {r*1.75}Q{r*.2} {r*1.45} {r*.4} {r*1.55}C{r*.8} {r*1.0} {r*.8} {r*.4} 9 0z", renk, K, 3.5)
        s += yol(f"M-3 {r*.25}Q{-r*.3} {r*.7} {-r*.2} {r*1.3}M4 {r*.3}Q{r*.25} {r*.8} {r*.1} {r*1.4}M{r*.2} {r*.45}Q{r*.5} {r*.8} {r*.4} {r*1.25}", c="#c25a70", k=2.5)
    else:
        d, u = grad("#ffd3da", "#ec8296", "r", renk)
        s = d + yol(f"M-9 0C-12 {r*.15} {-r} {r*.3} {-r} {r*1.15}C{-r} {r*1.75} {-r*.55} {r*2.15} 0 {r*2.15}C{r*.55} {r*2.15} {r} {r*1.75} {r} {r*1.15}C{r} {r*.3} 12 {r*.15} 9 0z", u, K, 3.5) + yol(f"M{-r*.62} {r*1.2}Q{-r*.6} {r*.75} {-r*.3} {r*.58}", c="#fff", k=7, op=.75)
    return g(s + dik(-13, -9, 26, 13, "#4a5560", 4, k=2), x, y, 1, don)
def akc_model(x, y, zar=0, r=40, burus=False, delik=False, tapa="#8a5a4a", pipet="#5fb3d9", zrenk="#8fb8e8", topuz=True, cam="#dcecf5"):
    """Pet şişe modeli; (x,y) kesik ağzın ortası. zar>0 aşağı çekik."""
    G = "M-150 0V-290C-150 -370 -48 -365 -48 -430V-480H48V-430C48 -365 150 -370 150 -290V0z"
    s = yol(G, cam, "none", 0, .5)
    s += yol("M-150 -250Q0 -232 150 -250M-150 -200Q0 -182 150 -200", c="#b7cedb", k=3, op=.8)
    # lastik zar arkası
    zk = yol(f"M-150 -6C-110 {zar*.25} -60 {zar} 0 {zar}C60 {zar} 110 {zar*.25} 150 -6", c=K, k=12) + yol(f"M-150 -6C-110 {zar*.25} -60 {zar} 0 {zar}C60 {zar} 110 {zar*.25} 150 -6", c=zrenk, k=7)
    # pipet
    p1 = "M0 -640V-330"; kol = "M0 -345L-66 -262M0 -345L66 -262"
    ek = kalin(kol, 17, pipet, uc="round")
    s += ek + kalin(p1, 20, pipet) + kalin(kol, 17, pipet, K, 0, "round") + cizgi(-5, -632, -5, -340, "#fff", 4, op=.6) + el(0, -640, 11.5, 4, "#2f6f90", K, 3)
    s += balon(-68, -254, r, burus=burus, don=10) + balon(68, -254, r, burus=burus, don=-10)
    s += yol("M-58 -500H58L46 -420H-46z", tapa, K, 3.5, )  + yol("M-52 -482H52", c="#fff", k=3, op=.35)
    s += kalin("M0 -520V-498", 20, pipet, K, 3.5)
    s += yol(G.replace("z", "").replace("H48", "M48 -480"), c=K, k=4.5) + cizgi(-128, -270, -128, -50, "#fff", 9, op=.75)
    if delik: s += dik(143, -152, 14, 64, "#eaf1ec", c="none", k=0) + el(140, -120, 19, 32, "#ffffff", K, 5) + yol("M133 -144Q124 -120 133 -96", c="#8aa3b1", k=5)
    s += zk
    s += dik(-161, -30, 322, 30, zrenk, 9, k=3.5) + dik(-164, -23, 328, 11, "#c0563f", 5, k=2.5)
    if topuz: s += yol(f"M-13 {zar}C-6 {zar+10} -22 {zar+18} -20 {zar+32}A20 18 0 0 0 20 {zar+32}C22 {zar+18} 6 {zar+10} 13 {zar}z", zrenk, K, 3.5) + dik(-11, zar+5, 22, 8, "#c0563f", 3, k=2)
    return g(s, x, y)
def agac_bronş(x, y, a, L, w, n, t, renk="#e9d9cf", c=K, uc=None, ac=.5, kis=.76):
    """Dallanan boru: önce dış çizgiler, sonra içler. (dış, iç, uçlar)"""
    x2, y2 = x + L*math.cos(a), y + L*math.sin(a); e = t.uniform(-.14, .14)*L
    mx, my = (x+x2)/2 - math.sin(a)*e, (y+y2)/2 + math.cos(a)*e
    d = f"M{x:.1f} {y:.1f}Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}"
    o, i, u = yol(d, c=c, k=w+4.5), yol(d, c=renk, k=w), []
    if n == 0: return o, i, [(x2, y2, a)]
    for s in (-1, 1):
        q = agac_bronş(x2, y2, a + s*t.uniform(ac*.75, ac*1.15), L*t.uniform(kis*.9, kis*1.08), w*.68, n-1, t, renk, c, uc, ac, kis); o += q[0]; i += q[1]; u += q[2]
    return o, i, u
AKC = "M22 -150C44 -178 80 -160 104 -110C138 -48 160 40 166 112C168 148 140 150 110 130C80 112 46 110 22 132C4 144 -6 122 0 82C5 44 12 4 6 -40C2 -92 4 -130 22 -150z"
def akciger(x, y, b, yon=1, renk=PEMBE, ic="", k=3.5, ey=1, damar=True):
    d, u = grad("#fbd3cd", "#e99a96", "x"); s = d + yol(AKC, u, PK, k/b)
    if damar: s += yol("M10 -10C50 -5 100 10 146 40" if yon > 0 else "M10 -30C50 -10 90 40 128 128", c=PK, k=2.4, op=.8)
    return f'<g transform="translate({x},{y}) scale({yon*b},{b*ey})">{s+ic}</g>'
def alveol_kume(x, y, r, n=9, don=0, renk="#f7bdb8", ag=False, tohum=1):
    s = ""; t = rnd(tohum); P = [(0, r*2.3)]+[(r*1.25*math.cos(a), r*2.3+r*1.25*math.sin(a)) for a in [-2.9, -2.1, -1.0, -.2, .5, 1.25, 1.95, 2.7]][:n-1]
    P = P[1:] + P[:1]
    for i, (a, b) in enumerate(P):
        d, u = grad("#ffe1dc", "#ee9b96", "r", renk); s += d + el(round(a, 1), round(b, 1), r*.72, renk=u, c=PK, k=3)
        if ag:
            q = r*.66; s += g(yol(f"M{-q} {-q*.2}C{-q*.4} {-q*.6} {q*.1} {q*.3} {q} {-q*.15}M{-q*.3} {-q}C{-q*.1} {-q*.4} {-q*.5} {q*.3} {-q*.1} {q}", c="#c62f35", k=4.2) + yol(f"M{-q*.85} {q*.5}C{-q*.3} {q*.1} {q*.2} {q*.8} {q*.8} {q*.55}M{q*.35} {-q*.95}C{q*.7} {-q*.3} {q*.2} {q*.2} {q*.5} {q*.85}", c="#3f64b5", k=4.2), a, b, 1, t.randint(-40, 40))
    return g(s, x, y, 1, don)
def eritrosit(x, y, b=13, don=0, renk="#d9383a", c="#8e1c22"): return g(el(0, 0, b, b*.72, renk, c, 2) + el(0, 0, b*.45, b*.28, "#000", "none", 0, .16), x, y, 1, don)

# ---------- P01
W, H = 1600, 880
s = duvar(W, H, "#f1f5f8") + dik(0, 790, W, 90, "#dfe5e9", c="none", k=0) + cizgi(0, 790, W, 790, K, 3)
s += statif(1190, 800, 720, 340, 592, -1) + akc_model(800, 690, 0, 46)
s += dik(735, 194, 130, 24, "#6b7782", 6) + dik(860, 198, 60, 16, "#8b98a4", 3)
s += isaret("yildiz", 520, 100, 792, 100, 30) + isaret("kare", 420, 420, 652, 420, 30) + isaret("daire", 430, 760, 690, 686, 30) + isaret("ucgen", 1080, 560, 885, 510, 30)
R["P01"] = (W, H, s)

# ---------- P03
def hava_k():
    o = i = ""; c1, c2 = "#8d5a50", "#f8ecdf"
    ANA = [("M-40 -42Q0 -42 34 -34", 19), ("M34 -34C62 -40 70 -80 72 -112", 12), ("M34 -34C60 -10 72 40 100 108", 13), ("M44 -22C40 20 34 60 30 104", 9), ("M58 -6C90 0 118 18 134 50", 9), ("M66 -70C84 -78 96 -84 104 -92", 7), ("M56 -48C84 -50 104 -40 122 -22", 8), ("M70 -84C60 -110 46 -120 40 -132", 7), ("M42 20C62 40 66 70 62 98", 7), ("M84 54C76 74 78 90 80 106", 6), ("M92 84C112 86 126 98 140 118", 7), ("M72 14C100 40 116 60 128 88", 7), ("M42 0C24 6 18 14 16 34", 6), ("M37 48C24 60 20 76 18 100", 6)]
    for d, w in ANA: o += yol(d, c=c1, k=w+4); i += yol(d, c=c2, k=w)
    t = rnd(11)
    for x, y, a, w in ((72, -112, -1.5, 6), (104, -92, -.6, 5), (122, -22, .3, 5), (134, 50, 1.0, 5), (100, 108, 1.4, 6), (30, 104, 1.6, 5), (40, -132, -2.2, 5), (62, 98, 1.5, 4), (80, 106, 1.5, 4), (140, 118, .9, 4), (128, 88, .8, 4), (16, 34, 2.2, 4), (18, 100, 1.9, 4), (64, -58, 2.9, 4), (112, -36, -.9, 4), (112, 18, -.4, 4), (48, 40, 2.6, 4), (94, 34, .1, 4)):
        q = agac_bronş(x, y, a, 13, w, 2, t, c2, c1, ac=.6, kis=.8); o += q[0]; i += q[1]
    k = 'M-40 -60H30V-20H-40z'
    return kirp(AKC, o) + yol(ANA[0][0], c=c1, k=23) + kirp(AKC, i) + yol(ANA[0][0], c=c2, k=19)
K_ = g(akciger(0, 0, 1.52, 1, ic=hava_k(), damar=False, k=5), 100, 262)
def girtlak(halka=True):
    KK, KC = "#e6eef0", "#7d97a3"
    s = "".join(dik(140, 452+i*32, 140, 22, KK, 10, c=KC, k=3.5) for i in range(3)); s = dik(148, 420, 124, 110, "#f3c3bd", c=PK, k=3) + s if halka else ""
    # kapak
    d, u = grad("#fbeccb", "#e8c98d", "x")
    s = d + yol("M210 215C196 200 150 150 152 95C154 48 185 22 212 22C240 22 268 50 268 95C270 150 224 200 210 215z", u, K, 3.5) + yol("M210 40V190M210 80Q190 76 178 88M210 80Q232 76 242 88M210 120Q190 114 178 124M210 120Q232 114 242 124", c="#b08d4c", k=3) + s
    # kalkan
    s += yol("M92 150C98 140 112 142 116 156L122 196C150 190 188 196 210 226C232 196 270 190 298 196L304 156C308 142 322 140 328 150C336 220 332 300 306 372C270 398 236 404 210 404C184 404 150 398 114 372C88 300 84 220 92 150z", KK, K, 4)
    s += yol("M122 196C126 260 130 310 142 356M298 196C294 260 290 310 278 356", c=KC, k=3)
    s += yol("M124 404Q210 440 296 404L290 446Q210 474 130 446z", KK, K, 4)
    # pencere
    s += el(210, 300, 60, 62, "#7e2f35", K, 4) + kirp("M150 300a60 62 0 1 0 120 0a60 62 0 1 0-120 0z", yol("M140 226H196C204 262 204 300 190 372H140z", "#fdf4ea", "#b98d7e", 4) + yol("M280 226H224C216 262 216 300 230 372H280z", "#fdf4ea", "#b98d7e", 4) + yol("M178 250Q184 300 174 350M242 250Q236 300 246 350", c="#dcb6a6", k=4)) + el(210, 300, 60, 62, "none", K, 4)
    return s
def kume_p():
    s = kalin("M210 -10C206 40 214 80 210 120", 34, "#f6d9cd", PK, 4)
    s += yol("M176 -10C168 50 170 110 120 150", c="#3f64b5", k=9) + yol("M244 -10C252 50 250 110 300 150", c="#c62f35", k=9)
    r = 62; P = [(110, 190), (310, 190), (210, 165), (70, 295), (350, 295), (150, 285), (270, 285), (110, 400), (310, 400), (210, 385), (210, 465)]
    t = rnd(4)
    for x, y in P:
        d, u = grad("#ffe6e1", "#ee9b96", "r", "#f7bdb8"); s += d + el(x, y, r, renk=u, c=PK, k=3.5); q = r*.94
        s += g(yol(f"M{-q} {-q*.2}C{-q*.4} {-q*.7} {q*.1} {q*.3} {q} {-q*.15}M{-q*.3} {-q*.95}C{-q*.1} {-q*.4} {-q*.6} {q*.3} {-q*.1} {q}M{-q*.2} {q*.1}Q{q*.2} {q*.5} {q*.1} {q}", c="#c62f35", k=4.5) + yol(f"M{-q*.85} {q*.5}C{-q*.3} {q*.1} {q*.2} {q*.8} {q*.8} {q*.55}M{q*.35} {-q*.93}C{q*.7} {-q*.3} {q*.2} {q*.2} {q*.5} {q*.85}M{-q*.8} {-q*.6}Q{-q*.1} {-q*.5} {q*.5} {-q*.5}", c="#3f64b5", k=4.5), x, y, 1, t.randint(-50, 50))
    return s
def burun():
    d, u = grad("#fbdcc4", "#f3c3a4", "x")
    s = d + yol("M430 -10H150C146 40 140 70 122 108C100 160 60 220 34 268C16 300 26 330 60 338C90 344 112 340 124 350C130 372 112 392 118 420C128 440 122 470 110 530H430z", u, K, 4)
    # boşluk
    s += yol("M98 336C92 310 84 296 98 262C120 212 150 140 182 92C206 60 280 48 340 66C392 84 404 150 402 220C400 300 404 330 396 352C340 366 240 352 170 356C140 358 104 356 98 336z", "#e98f8b", "#a84c4c", 4)
    s += yol("M112 326C108 306 104 296 114 270C134 220 160 156 190 108C214 80 280 66 332 82C376 98 388 150 386 220C384 290 388 320 382 338C330 350 240 338 172 342C140 344 116 342 112 326z", "#7b2f36", "none", 0)
    for q in ("M196 128C250 96 320 104 372 140C380 156 366 166 350 160C300 146 260 150 226 162C196 166 184 146 196 128z", "M160 204C230 172 320 180 376 206C388 224 370 238 350 232C290 218 240 226 196 240C160 246 144 222 160 204z", "M150 284C220 252 320 258 374 278C390 296 372 312 350 308C290 300 240 304 190 316C150 320 134 300 150 284z"):
        s += yol(q, "#f7b3ad", "#a84c4c", 3.5)
    s += yol("M214 140Q280 116 346 142M184 214Q270 190 350 212M176 292Q270 270 350 286", c="#fff", k=5, op=.55)
    # burun deliği girişi + kıllar
    s += yol("M62 336C70 312 92 300 116 306L120 346z", "#7b2f36", "#a84c4c", 3)
    s += "".join(yol(f"M{64+i*8} {337+i*.9:.0f}q{5+i%3*2}-{12+i%2*6} {2+i%2*7}-{25+i%3*5}", c="#2a1c18", k=2.6) for i in range(8)) + "".join(yol(f"M{100+i*4} {288-i*12}q14 2 22 {10-i}", c="#2a1c18", k=2.4) for i in range(4))
    s += yol("M170 372Q290 364 430 372M170 372C160 384 166 400 184 402Q300 396 430 402", "none", "#a84c4c", 3)
    return s
L_, M_, N_ = girtlak(), kume_p(), burun()
R["P03"] = paneller([K_, g(L_, 0, 6, .96), g(M_, 0, -2, .98), N_], 420, 520, zemin="#fbfcfd")

# ---------- P06
W, H = 1700, 860
def Udamar(cx, cy, r, w, sol, sag, dis=230, yy=-70):
    a = f"M{cx-r-dis} {cy+yy}C{cx-r-dis*.35} {cy+yy} {cx-r} {cy+yy+20} {cx-r} {cy+40}A{r} {r-30} 0 0 0 {cx} {cy+r+10}"; b = f"M{cx} {cy+r+10}A{r} {r-30} 0 0 0 {cx+r} {cy+40}C{cx+r} {cy+yy+20} {cx+r+dis*.35} {cy+yy} {cx+r+dis} {cy+yy}"
    f = lambda d, k, c: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{k}"/>'
    return f(a, w+9, "#5e1c24") + f(b, w+9, "#5e1c24") + f(a, w, sol) + f(b, w, sag)
cx, cy, r = 850, 350, 270
d, u = grad("#fff2ee", "#f3b3ac", "r", "#fbdad3")
s = duvar(W, H, "#f3f8f6")
s += Udamar(cx, cy, r+58, 84, "#7a2745", "#e5343a", 330, -40)
s += kalin(f"M{cx} -10V130", 96, "#fbe6df", PK, 9)
s += d + el(cx, cy, r, renk=u, c=PK, k=12) + dik(cx-48, 60, 96, 60, "#fbe6df", c="none", k=0) + yol(f"M{cx-48} 100Q{cx-44} 120 {cx-66} 136M{cx+48} 100Q{cx+44} 120 {cx+66} 136", c="none", k=0)
s += yol(f"M{cx-190} {cy-60}A200 200 0 0 1 {cx-110} {cy-160}", c="#fff", k=14, op=.8)
R3 = r+58
for i, a in enumerate((176, 156, 135, 113, 97, 78, 58, 38, 18)):
    b = math.radians(a); X, Y = cx+R3*math.cos(b), cy+40+(R3-30)*math.sin(b); s += eritrosit(round(X), round(Y), 21, a+90 if i % 2 else a+60, "#9c3350" if a > 90 else "#ff6a63", "#4a1226" if a > 90 else "#a3151c")
for X, c1, c2 in ((cx-R3-240, "#9c3350", "#4a1226"), (cx-R3-120, "#9c3350", "#4a1226"), (cx+R3+110, "#ff6a63", "#a3151c"), (cx+R3+235, "#ff6a63", "#a3151c")): s += eritrosit(X, cy-38+(6 if X % 2 else -6), 21, 20, c1, c2)
s += ok(200, 415, 345, 415, "#26313c", 17) + ok(1355, 415, 1500, 415, "#26313c", 17)
s += isaret("yildiz", 215, 130, 215, 300, 32) + isaret("ucgen", 1485, 130, 1485, 300, 32)
R["P06"] = (W, H, s)

# ---------- P08  (ahşap askı düzeni)
W, H = 1500, 880
s = masa(W, H, 780, "#e9ecee", "#eaf1ec")
for x in (430, 1010): s += golge(x+30, 792, 95) + dik(x-40, 768, 140, 24, "#b9824f", 4) + dik(x+12, 170, 36, 600, "#cf9a66", 3) + yol(f"M{x+22} 200q8 150 0 260t4 280", c="#a87846", k=2)
s += akc_model(750, 660, 0, 46, delik=True, tapa="#4a5560", pipet="#f0a63a", zrenk="#f2d98b", cam="#d5ebe6")
s += dik(410, 168, 690, 34, "#d9a874", 5) + dik(686, 160, 128, 50, "#a87446", 5) + dik(693, 166, 114, 38, "#4a5560", 4) + kalin("M750 140V170", 20, "#f0a63a", K, 3.5)
R["P08"] = (W, H, s)

# ---------- P12
W, H = 1700, 860
T1, T2, TB = 640, 930, 634
s = masa(W, H, 650, "#4f6470", "#edf2ee")
s += golge(785, 654, 300) + dik(470, 440, 20, 210, "#c08a57") + dik(1080, 440, 20, 210, "#c08a57") + dik(456, 632, 658, 20, "#c08a57", 3)
def ince_boru(d, w, renk): return kalin(d, w, renk, K, 3, "round")
def ktup(x, ic): return tup(x, TB, 118, 400, .62, "#dceaf0", ic)
kb = lambda t: kabarcik(-34, -235, 38, -40, 13, t, (5, 9), "#7fa3b8")
s += ktup(T1, ince_boru("M-6 -500V-34", 16, "#39444f") + kb(3)) + ktup(T2, ince_boru("M-6 -455V-34", 16, "#f08a8a") + yol("M-10 -390V-40", c="#fff", k=4, op=.6) + kb(8))
s += dik(452, 420, 666, 34, "#d3a070", 5)
# hortum + pompa
s += ince_boru(f"M{T1-6} 230V150C{T1-6} 60 {T1-90} 50 {T1-170} 110C420 160 420 420 400 560C396 596 380 604 340 606", 16, "#39444f")
d, u = grad("#e87a5a", "#b03f2a", "y"); s += golge(210, 652, 140) + d + dik(300, 588, 50, 36, "#aab4bc", 5) + yol("M306 584C270 540 150 536 100 570C70 590 70 632 100 646C150 662 270 660 306 628z", u, K, 4) + dik(56, 592, 30, 32, "#aab4bc", 5) + yol("M124 578Q180 554 250 566", c="#fff", k=9, op=.5) + yol("M150 640Q200 648 260 640", c="#7c2415", k=3)
# pipet dirseği ve ağız
s += "".join(cizgi(T2-15, 196+i*9, T2+3, 196+i*9, "#b04a4a", 2) for i in range(1))
s += ince_boru(f"M{T2-6} 240V196Q{T2-6} 176 {T2+16} 177L1330 190", 16, "#f08a8a") + yol(f"M{T2-14} 214h16M{T2-14} 204h16M{T2-13} 194h17M{T2-8} 184l12 9M{T2+4} 172l6 14M{T2+16} 170v15M{T2+27} 170v15", c="#b04a4a", k=2.5)
d, u = grad("#f6cfae", "#e9b48d", "x")
yuz = "M1420 -10C1414 14 1412 26 1402 42C1386 74 1360 98 1344 122C1338 138 1352 148 1378 150C1384 158 1366 164 1346 176C1326 184 1322 190 1326 196C1332 204 1350 208 1372 212C1384 220 1376 232 1374 250C1372 286 1396 308 1440 312C1490 314 1530 300 1560 296C1566 360 1556 420 1520 470L1710 560V-10z"
s += d + yol("M1500 440C1440 470 1390 520 1370 652H1710V470z", "#f4f7f9", K, 4) + yol(yuz, u, K, 4) + yol("M1518 440C1560 500 1640 520 1710 510V600C1620 600 1520 560 1490 470z", "#ffffff", K, 4)
s += yol("M1326 192Q1356 188 1386 194", c="#a65f45", k=3) + yol("M1354 146Q1376 130 1392 142", c="#b87a57", k=3.5) + yol("M1440 170Q1452 196 1440 218", c="#c98f6c", k=3) + el(1470, 170, 44, 34, "#ee9a80", "none", 0, .35)
s += yol("M1432 58Q1458 78 1486 62M1440 66l-8 9M1456 72l-3 11M1472 70l4 10", c=K, k=4.5) + yol("M1424 18Q1456 -2 1500 12", c="#4a3022", k=9)
s += yol("M1530 -10C1560 40 1580 60 1582 120C1600 130 1610 90 1630 80L1710 60V-10z", "#4a3022", K, 4) + yol("M1600 100C1630 66 1676 84 1670 134C1664 176 1630 196 1610 180C1600 160 1592 130 1600 100zM1622 112Q1654 100 1648 140Q1636 156 1626 160", "#f0bf99", K, 3.5)
# kronometre
s += golge(1225, 654, 70) + dik(1211, 498, 28, 22, "#8b98a4", 4) + dik(1203, 486, 44, 16, "#c0563f", 5) + el(1225, 586, 68, renk="#f2c14e", k=4) + el(1225, 586, 54, renk="#fff", k=3) + "".join(cizgi(1225+48*math.cos(a*math.pi/6), 586+48*math.sin(a*math.pi/6), 1225+(40 if a % 3 else 34)*math.cos(a*math.pi/6), 586+(40 if a % 3 else 34)*math.sin(a*math.pi/6), K, 3) for a in range(12)) + cizgi(1225, 586, 1225, 550, "#c62828", 5) + el(1225, 586, 5, renk=K)
R["P12"] = (W, H, s)

# ---------- P16
W, H = 1650, 900
s = duvar(W, H, "#eef5fa")
def soluk_borusu():
    KK, KC = "#dceaf0", "#6f93a5"
    D = ("M252 640C246 700 190 730 130 800", "M268 640C274 700 330 730 390 800")
    b = "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>' for w, c in ((82, PK), (73, "#f0aaa3")) for d in D)
    for sg in (-1, 1): b += "".join(g(dik(-42, -11, 84, 22, KK, 10, c=KC, k=3.5), 260+sg*dx, yy, 1, -sg*don) for dx, yy, don in ((66, 742, 46), (102, 772, 49)))
    b += dik(212, 260, 96, 410, "#f0aaa3", 10, c=PK, k=4) + dik(214, 630, 92, 52, "#f0aaa3", c="none", k=0)
    b += "".join(dik(204, 284+i*40, 112, 22, KK, 10, c=KC, k=3.5) for i in range(1, 9))
    return b + g(girtlak(False), 110, 14, .72)
s += soluk_borusu()
# büyütme çerçevesi
s += dik(270, 440, 56, 80, "#ffffff", 4, c="#26313c", k=4, op=.35) + dik(270, 440, 56, 80, "none", 4, c="#26313c", k=5) + cizgi(326, 440, 610, 40, "#26313c", 3, "12 10") + cizgi(326, 520, 610, 860, "#26313c", 3, "12 10")
bx, by, bw, bh = 610, 40, 980, 820
ic = dik(bx, by, bw, bh, "#f4fafe", c="none", k=0) + dik(bx, by, 120, bh, "#f1b9ae", c="none", k=0)
ic += "".join(yol(f"M{bx} {by+70+i*165}q50 -22 100 0", c="#d98d83", k=5) for i in range(5)) + "".join(dik(bx+20, by+40+i*205, 74, 130, "#cfe3ec", 26, c="#6f93a5", k=4) for i in range(4))
t = rnd(2)
for i in range(11):   # hücreler
    y = by-20+i*80; ic += yol(f"M{bx+120} {y}H{bx+300}Q{bx+322} {y+40} {bx+300} {y+80}H{bx+120}Q{bx+112} {y+40} {bx+120} {y}z", "#f8cfc6" if i % 2 else "#fbdcd4", PK, 3.5) + el(bx+175+t.randint(-14, 20), y+40, 24, 18, "#b98ab5", "#7a5480", 3)
ic += dik(bx+505, by, 170, bh, "#f7eaa0", c="none", k=0, op=.92) + yol(f"M{bx+505} {by}"+"".join(f"q{-12 if i%2 else 12} 41 0 82" for i in range(10)), c="#c9b24a", k=4) + yol(f"M{bx+675} {by}"+"".join(f"q{16 if i%2 else -12} 41 0 82" for i in range(10)), c="#c9b24a", k=4)
for i in range(44):   # tüyler (yukarı doğru hafif eğik)
    y = by+16+i*19; ic += yol(f"M{bx+311} {y}C{bx+390} {y+4} {bx+450} {y-4} {bx+t.randint(512, 526)} {y-28}", c="#a84f58", k=5)
for i in range(17):
    x, y = bx+t.randint(545, 645), by+30+i*47+t.randint(-8, 8); q = t.randint(9, 17); ic += cokgen([(round(x+q*t.uniform(.7, 1.15)*math.cos(a)), round(y+q*t.uniform(.7, 1.15)*math.sin(a))) for a in [k*math.pi/3.5 for k in range(7)]], t.choice(["#3a3a3a", "#5a4634", "#4b5358"]), "#1f1f1f", 2)
for i in range(5): ic += ok(bx+770, by+150+i*158, bx+770, by+40+i*158, "#26313c", 15)
s += kirp(f"M{bx} {by}h{bw}v{bh}h-{bw}z", ic) + dik(bx, by, bw, bh, "none", 6, c="#26313c", k=5)
R["P16"] = (W, H, s)

# ---------- P19
def gogus(gen, egim, kub, dy, ab, bey):
    """gen: göğüs yarı genişliği, egim: kaburga sarkması, kub: kubbe yüksekliği, dy: diyafram tabanı"""
    cx = 400; s = ""
    for i in range(13): s += dik(cx-24, 30+i*46, 48, 36, "#e9dcc0", 9, c="#8f7b52", k=3) + yol(f"M{cx-24} {46+i*46}l-18 8l18 8M{cx+24} {46+i*46}l18 8l-18 8", "#e9dcc0", "#8f7b52", 3)
    n = 8; ust, alt = "", ""
    for i in range(n):
        y = 78+i*52; w = gen*(.44+.56*math.sin(min(1, (i+1.4)/6.2)*math.pi/2)); e = egim*(.5+i*.09)
        for sg in (-1, 1):
            d = f"M{cx+sg*22} {y}C{cx+sg*w*.5} {y-34} {cx+sg*w*.98} {y-10+e*.5} {cx+sg*w} {y+34+e}"
            ust += yol(d, c="#8f7b52", k=22) + yol(d, c="#f3e8cd", k=16)
            f = f"M{cx+sg*w} {y+34+e}C{cx+sg*w*.98} {y+66+e} {cx+sg*w*.8} {y+74+e} {cx+sg*w*.66} {y+70+e*.9}"
            alt += yol(f, c="#8f7b52", k=22) + yol(f, c="#f3e8cd", k=16)
    s += ust
    s += akciger(cx+34, bey, ab, 1) + akciger(cx-34, bey, ab, -1)
    s += kalin(f"M{cx} -10V{bey-ab*60}", 34, "#dceaf0", "#6f93a5", 4) + "".join(cizgi(cx-15, 14+i*20, cx+15, 14+i*20, "#6f93a5", 4) for i in range(int((bey-ab*60)/20)-1)) + yol(f"M{cx} {bey-ab*62}L{cx-46} {bey-ab*36}M{cx} {bey-ab*62}L{cx+46} {bey-ab*36}", c="#6f93a5", k=30) + yol(f"M{cx} {bey-ab*66}V{bey-ab*62}L{cx-46} {bey-ab*36}M{cx} {bey-ab*62}L{cx+46} {bey-ab*36}", c="#dceaf0", k=22)
    s += alt
    w = gen*.97
    D = f"M{cx-w} {dy}C{cx-w*.86} {dy-kub*1.15} {cx-w*.36} {dy-kub*.9} {cx} {dy-kub*.86}C{cx+w*.36} {dy-kub*.9} {cx+w*.86} {dy-kub*1.15} {cx+w} {dy}"
    s += yol(D, c="#5e2419", k=36) + yol(D, c="#a9503c", k=28) + yol(D, c="#cf8068", k=5, op=.9).replace("<path", '<path transform="translate(0,-6)"')
    return s
R["P19"] = paneller([gogus(330, -6, 46, 590, 1.62, 290), gogus(258, 44, 176, 600, 1.12, 236)], 800, 660, zemin="#f7f9fb")

# ---------- P21
def uzum():
    s = ""; SP = "#8a7a3a"; SC = "#5c5122"
    dal = [((390, 40), (386, 300), (392, 560), 17)]
    o, i, Q = "", "", []
    A = [(110, -1, 250, 70), (150, 1, 250, 60), (235, -1, 215, 74), (275, 1, 215, 60), (365, -1, 165, 74), (400, 1, 165, 70), (480, -1, 100, 60), (505, 1, 100, 56)]
    ana = "M390 -10C384 160 398 330 390 600"; o += yol(ana, c=SC, k=20); i += yol(ana, c=SP, k=14)
    for y, sg, L, dus in A:
        x2, y2 = 390+sg*L, y+dus; d = f"M390 {y}Q{390+sg*L*.55} {y+4} {x2} {y2}"; o += yol(d, c=SC, k=12); i += yol(d, c=SP, k=7); Q.append((x2+sg*12, y2+24))
        if L > 120:
            for f, ek in ((.52, 58), (.74, -44)):
                X = 390+sg*L*f; Y = y+dus*f*f+2; X2, Y2 = X+sg*16, Y+ek; d = f"M{X} {Y}L{X2} {Y2}"; o += yol(d, c=SC, k=9); i += yol(d, c=SP, k=5); Q.append((X2+sg*4, Y2+(22 if ek > 0 else -20)))
    Q += [(392, 622)]
    G = ""
    for x, y in Q:
        d, u = grad("#e6f3a6", "#7fae3a", "r", "#b4d664"); G += d + el(round(x), round(y), 38, 40, u, "#4f7a24", 3.5) + el(round(x-13), round(y-15), 9, 6, "#fff", "none", 0, .75)
    yp = yol("M400 22C470 -20 560 -30 640 20C690 30 700 60 740 74C690 80 690 120 640 118C610 160 560 120 520 110C470 100 430 70 400 22z", "#6fae4d", "#35683a", 3.5) + yol("M404 24Q540 40 738 74M500 36Q560 0 620 14M540 46Q580 90 630 114", c="#35683a", k=2.5)
    return yp + o + i + G
def brons_uc():
    s = ""
    S = "M400 -10C396 60 404 100 400 150"; D = [("M400 140C380 210 260 200 215 262", 24), ("M400 140C420 210 540 200 590 250", 24), ("M400 140C404 250 392 300 400 372", 22), ("M215 258C180 290 140 300 128 340", 16), ("M215 258C250 300 262 350 258 420", 16), ("M590 246C630 280 660 280 676 324", 16), ("M590 246C560 300 548 350 552 420", 16)]
    b, ic = PK, "#f8d9cf"
    s += yol(S, c=b, k=48) + "".join(yol(d, c=b, k=w+9) for d, w in D) + yol(S, c=ic, k=39) + "".join(yol(d, c=ic, k=w) for d, w in D)
    for x, y, r, dn in ((128, 322, 38, 16), (258, 400, 38, 6), (400, 352, 40, 0), (552, 400, 38, -6), (676, 306, 38, -16)): s += alveol_kume(x, y, r, 9, dn, tohum=x)
    return dik(0, 0, 800, 690, "#fdf6f3", c="none", k=0) + g(s, -22, 0, 1.05)
R["P21"] = paneller([uzum() + isaret("yildiz", 60, 560, 208, 466, 30) + isaret("ucgen", 735, 435, 540, 454, 30), brons_uc()], 800, 690, zemin="#fbfdf6")

# ---------- P22
W, H = 1600, 900
s = duvar(W, H, "#eef3f7")
d, u = grad("#f9ddc8", "#f0c4a6", "r"); s += d + yol("M800 24C1080 18 1330 150 1340 440C1346 700 1110 880 800 880C490 880 254 700 260 440C270 150 520 18 800 24z", u, "#c48a68", 5)
for sg in (-1, 1):   # kaslar + damarlar
    m = lambda q: f'<g transform="translate(800,0) scale({sg},1)">{q}</g>'
    s += m(yol("M250 170C340 180 440 260 450 360C420 390 340 330 280 270C240 230 220 180 250 170z", "#d98a80", "#a05650", 3.5) + yol("M270 200Q360 250 420 340M300 200Q380 240 436 330", c="#b8665d", k=3) + yol("M150 640C260 560 420 560 450 600C440 720 320 820 170 830C120 780 110 690 150 640z", "#d98a80", "#a05650", 3.5) + yol("M180 690Q290 610 420 612M180 740Q300 660 420 650M190 790Q300 730 390 700", c="#b8665d", k=3) + el(300, 400, 44, renk="#d8353a", c="#7c1a1f", k=5) + el(300, 400, 28, renk="#8f2026", c="none", k=0) + el(376, 440, 52, 38, "#4468b8", "#223c7a", 5) + el(376, 440, 34, 23, "#2b4788", "none", 0))
# omur
s += yol("M650 690C640 610 720 590 800 590C880 590 960 610 950 690C1010 690 1050 710 1040 740C1010 760 960 750 930 770C880 790 850 800 822 860H778C750 800 720 790 670 770C640 750 590 760 560 740C550 710 590 690 650 690z", "#efe3c6", "#8f7b52", 5) + el(800, 742, 50, 34, "#fbf4dc", "#8f7b52", 4) + el(800, 742, 34, 21, "#f5dc8c", "#b99a3e", 3) + el(800, 648, 88, 36, "#e3d3ab", "none", 0, .7)
# yemek borusu
s += yol("M640 500C640 452 690 440 728 420C760 388 840 388 872 420C910 440 960 452 960 500C960 556 890 580 800 580C710 580 640 556 640 500z", "#ee9f9b", "#a84c4c", 5) + yol("M676 500C680 474 726 458 750 436C776 416 824 416 850 436C874 458 920 474 924 500C920 536 870 552 800 552C730 552 680 536 676 500z", "#c96a69", "#a84c4c", 3)
d, u = grad("#c99257", "#7d4d23", "r", "#a56c39"); s += d + el(800, 484, 84, 60, u, "#4f2f14", 4) + "".join(el(x, y, 5, renk="#5e3917", c="none", k=0) for x, y in ((770, 485), (812, 512), (845, 490), (795, 528), (750, 505)))
# soluk borusu
tx, ty, r1 = 800, 250, 150
def yay_(r, a, b, l=1): p = lambda q: (tx+r*math.cos(math.radians(q)), ty+r*math.sin(math.radians(q))); (x1, y1), (x2, y2) = p(a), p(b); return f"M{x1:.0f} {y1:.0f}A{r} {r} 0 {l} 1 {x2:.0f} {y2:.0f}"
s += yol("M690 352C740 396 770 390 800 392C830 392 860 390 910 352L890 330H710z", "#f4a9a4", "#a84c4c", 4)
s += el(tx, ty, 138, 136, "#f6c3bd", "#a84c4c", 4) + el(tx, ty-2, 112, 112, "#dff1fb", "#a84c4c", 4)
s += yol(yay_(r1, 132, 48), c="#3f6f8c", k=50) + yol(yay_(r1, 132, 48), c="#a9d5ec", k=42) + yol(yay_(r1+7, 190, 300, 0), c="#fff", k=7, op=.7)
s += yol("M716 366Q800 402 884 366", c="#c96a69", k=5)
s += isaret("yildiz", 1330, 70, 944, 214, 32) + isaret("ucgen", 200, 640, 662, 512, 32)
R["P22"] = (W, H, s)

# ---------- P28
def durum(zar, r, bur):
    s = duvar(800, 850, "#fbfcfd")
    x, y = 400, 670
    s += dik(x-15, y+zar+34, 30, 850-y-zar, "#cf9a66", 6) + cizgi(x-6, y+zar+60, x-6, 850, "#fff", 4, op=.4)
    s += dik(486, 150, 330, 20, "#8b98a4", 4) + akc_model(x, y, zar, r, bur, tapa="#7a4b7c", pipet="#69b77a", zrenk="#e8b04a", topuz=True)
    s += dik(330, 142, 140, 38, "#6b7782", 8) + dik(462, 148, 40, 26, "#4a5560", 5)
    ky = y+zar   # kıskaç
    s += dik(x-26, ky+18, 52, 30, "#6b7782", 7)
    return s
R["P28"] = paneller([durum(-105, 30, True), durum(85, 57, False)], 800, 850)

# ---------- P31
def koruk(ac, hava):
    d, u = grad("#e9d8c0", "#d9c1a0"); s = d + dik(0, 0, 800, 560, "#f7efe4", c="none", k=0) + dik(0, 494, 800, 66, "#a9876a", c="none", k=0) + cizgi(0, 494, 800, 494, K, 3) + golge(440, 520, 270, .2)
    hx, hy = 236, 250; A = math.radians(ac); L = 330
    P = lambda r, a: (hx+r*math.cos(a), hy+r*math.sin(a))
    n = 9
    # deri: yelpaze kıvrımlar
    pts = [P(L, -A+2*A*i/n) for i in range(n+1)]; dd = f"M{hx} {hy}L{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        m = P(L+ (34 if ac > 10 else 12), -A+2*A*(i+.5)/n); dd += f"Q{m[0]:.1f} {m[1]:.1f} {pts[i+1][0]:.1f} {pts[i+1][1]:.1f}"
    s += yol(dd+"z", "#9c5a33", "#4f2a14", 4)
    for i in range(n):
        q0, q1 = P(60, -A+2*A*i/n), pts[i]; m0, m1 = P(60, -A+2*A*(i+.5)/n), P(L+(16 if ac > 10 else 5), -A+2*A*(i+.5)/n)
        if i: s += cizgi(*[round(v, 1) for v in q0+q1], "#5e3218", 4 if ac > 10 else 2)
        s += cizgi(*[round(v, 1) for v in m0+m1], "#c98556", 6 if ac > 10 else 1.5)
    for sg in (-1, 1):
        q = yol(f"M-6 {-8}L40 -13H{L+14}Q{L+30} -13 {L+44} -10H{L+190}Q{L+212} -8 {L+212} 1Q{L+212} 11 {L+190} 12H{L+44}Q{L+30} 14 {L+14} 14H40L-6 8z", "#d3a070", K, 3.5) + yol(f"M50 -3H{L-20}M80 5H{L+170}", c="#a87846", k=2) + "".join(el(x, 0, 4.5, renk="#d9b84a", k=2) for x in range(60, L, 45))
        s += g(q, hx, hy+sg*(6 if ac > 10 else 14), 1, sg*ac)
    s += yol(f"M{hx+46} {hy-34}H{hx-6}L{hx-150} {hy-13}V{hy+13}L{hx-6} {hy+34}H{hx+46}Q{hx+58} {hy} {hx+46} {hy-34}z", "#aab4bc", K, 4) + yol(f"M{hx-140} {hy-6}L{hx-4} {hy-20}", c="#fff", k=6, op=.7) + cizgi(hx-4, hy-32, hx-4, hy+32, K, 3) + "".join(el(hx+24, hy+e, 5, renk="#5b6670", k=2) for e in (-20, 0, 20))
    if hava: s += "".join(yol(f"M{hx-166} {hy+e}q-16 {-9+e*.2} -32 {e*.35}t-{30} {e*.35}", c="#5a9cc4", k=6) for e in (-18, 0, 18))
    return s
R["P31"] = paneller([koruk(23, False), koruk(3, True)], 800, 560)

# ---------- P33
def Uyol(cx, yb, yc, r, n=40):
    return [(cx-r, yb-(yb-yc)*i/20) for i in range(20)] + [(cx-r*math.cos(math.pi*i/n), yc-r*math.sin(math.pi*i/n)) for i in range(n+1)] + [(cx+r, yc+(yb-yc)*i/20) for i in range(1, 21)]
def hortum(tur):
    s = duvar(800, 640, "#f3f6f8"); p = Uyol(300, 600, 290, 150); w = 104
    f = lambda q: "M"+"L".join(f"{a:.1f} {b:.1f}" for a, b in q); d = f(p)
    if tur == 1:
        s += kalin(d, w, "#9aa5ae", K, 4) + f'<path d="{d}" fill="none" stroke="#6b7782" stroke-width="{w+12}" stroke-dasharray="12 16"/>' + f'<path d="{d}" fill="none" stroke="#c9d1d7" stroke-width="{w+8}" stroke-dasharray="6 22" stroke-dashoffset="-3"/>'
        hal = el(640, 175, 92, renk="#8b98a4", k=5) + el(640, 175, 74, renk="#fff", k=4) + "".join(yol(f"M{640+(83)*math.cos(a)-3:.0f} {175+83*math.sin(a)-3:.0f}l6 6", c="#e3e8eb", k=4) for a in [i*.63 for i in range(10)])
        s += el(152, 600, 0) 
    else:
        L = len(p); ws = []
        for i, (x, y) in enumerate(p):
            a = (i-20)/40 if 20 <= i <= 60 else 0; t = abs(i-40); ws.append(w if t > 17 else 14+(w-14)*(math.sin((t/17)*math.pi/2)**1.6))
        s += boru(p, ws, "#d5edf5", "#4f8296", 5, .85) + yol("M300 132V148", c="#4f8296", k=9)
        s += yol("M300 146L262 196M300 146L338 196M296 140Q250 150 226 178M304 140Q350 150 374 178M300 140L300 176", c="#4f8296", k=3.5) + yol("M122 580V300M424 580V330M126 270Q134 236 158 206", c="#fff", k=9, op=.85)
        hal = yol("M532 175C532 160 556 158 580 162Q640 168 700 162C724 158 748 160 748 175C748 190 724 192 700 188Q640 182 580 188C556 192 532 190 532 175z", "#a9d5e4", "#4f8296", 5) + yol("M550 175Q640 172 730 175", c="#4f8296", k=4)
    s += cizgi(330, 128, 520, 130 if tur == 1 else 150, "#26313c", 3, "10 8") + dik(290, 78 if tur == 1 else 98, 20, 124 if tur == 1 else 80, "none", 6, c="#26313c", k=3, ek='stroke-dasharray="8 6"')
    return s + el(640, 175, 128, renk="#ffffff", c="#8b98a4", k=4) + hal
R["P33"] = paneller([hortum(1), hortum(2)], 800, 640)

# ---------- P35
def halka(n, r, f): return "".join(f(i, 2*math.pi*i/n, r) for i in range(n))
def dalga(cx, cy, r, e, n, renk, c, k):
    p = [(cx+(r+e*math.cos(n*a))*math.cos(a), cy+(r+e*math.cos(n*a))*math.sin(a)) for a in [i*2*math.pi/240 for i in range(240)]]
    return yol("M"+"L".join(f"{a:.1f} {b:.1f}" for a, b in p)+"z", renk, c, k)
C0 = 270
def alan1():
    s = el(C0, C0, 226, renk="#f6cfc6", c="#a84c4c", k=4) + el(C0, C0, 150, renk="#f3b0a6", c="#a84c4c", k=3)
    a1, a2 = math.radians(128), math.radians(52); q = 190
    yy = f"M{C0+q*math.cos(a1):.0f} {C0+q*math.sin(a1):.0f}A{q} {q} 0 1 1 {C0+q*math.cos(a2):.0f} {C0+q*math.sin(a2):.0f}"
    s += yol(yy, c="#3f6f8c", k=50) + yol(yy, c="#b5dcef", k=42) + halka(26, q, lambda i, a, r: "" if math.radians(48) < a < math.radians(132) else el(round(C0+r*math.cos(a)), round(C0+r*math.sin(a)), 6, 5, "#5f97b5", "none", 0))
    s += yol(f"M160 442Q{C0} 500 380 442", c="#d5776f", k=16)
    s += halka(54, 128, lambda i, a, r: cizgi(round(C0+150*math.cos(a), 1), round(C0+150*math.sin(a), 1), round(C0+126*math.cos(a), 1), round(C0+126*math.sin(a), 1), "#a84c4c", 2) + el(round(C0+140*math.cos(a+.058), 1), round(C0+140*math.sin(a+.058), 1), 4, renk="#7a3a66", c="none", k=0))
    s += el(C0, C0, 126, renk="#ffffff", c="#a84c4c", k=3)
    return s + halka(110, 0, lambda i, a, r: cizgi(round(C0+125*math.cos(a), 1), round(C0+125*math.sin(a), 1), round(C0+105*math.cos(a+.05), 1), round(C0+105*math.sin(a+.05), 1), "#8a3b46", 2.4))
def alan2():
    s = "".join(yol(f"M{x} {y}q40 -26 80 0t80 0", c="#efd9d3", k=5) for x, y in ((40, 90), (330, 80), (30, 450), (320, 470), (20, 260), (420, 280)))
    s += el(C0, C0, 122, renk="#ea9d98", c="#a84c4c", k=4) + "".join(el(C0, C0, r, renk="none", c="#c96a69", k=3, op=.7) for r in (112, 101))
    s += halka(16, 107, lambda i, a, r: g(el(0, 0, 13, 4, "#8a3b5a", "none", 0), round(C0+r*math.cos(a)), round(C0+r*math.sin(a)), 1, math.degrees(a)+90))
    return s + dalga(C0, C0, 78, 7, 9, "#f9cfc8", "#a84c4c", 3) + dalga(C0, C0, 62, 7, 9, "#ffffff", "#a84c4c", 3)
def alan3():
    s = ""
    for i in range(9):
        a = 2*math.pi*i/9+.2; x, y = C0+182*math.cos(a), C0+182*math.sin(a)
        s += g(el(0, 0, 50, 34, "#fbd0cb", "#b3262e", 5) + eritrosit(-19, 4, 15, 20) + eritrosit(18, -6, 15, -35), round(x), round(y), 1, math.degrees(a)+90)
    s += el(C0, C0, 142, renk="#f7b8ae", c="none", k=0) + el(C0, C0, 134, renk="#ffffff", c=PK, k=3) + el(C0, C0, 143, renk="none", c=PK, k=3)
    return s + halka(9, 0, lambda i, a, r: g(el(0, 0, 15, 6, "#8a5a9a", "#5e3a6c", 2), round(C0+138*math.cos(a)), round(C0+138*math.sin(a)), 1, math.degrees(a)+90) + cizgi(round(C0+133*math.cos(a+.35)), round(C0+133*math.sin(a+.35)), round(C0+144*math.cos(a+.35)), round(C0+144*math.sin(a+.35)), PK, 3))
R["P35"] = (1700, 550, "".join(g(mikroskop_alani(C0, C0, 258, f(), "#fdfaf0"), 15+i*565, 5) for i, f in enumerate((alan1, alan2, alan3))))

# ---------- P46
W, H = 1700, 830
s = duvar(W, H, "#fdf4ee")
for x, y, r in ((240, 180, 190), (1480, 190, 200), (120, 560, 170), (1610, 590, 170)): s += el(x, y, r, renk="#fbe3dc", c="#ecc2b9", k=5)
cx, cy, r = 850, 330, 300
yy = lambda q: f"M{cx-q*1.0:.0f} {cy-60}C{cx-q} {cy+q*.62} {cx-q*.6} {cy+q} {cx} {cy+q}S{cx+q} {cy+q*.62} {cx+q} {cy-60}"
Q = r+76
yy2 = f"M{cx-Q} -30V{cy-60}"+yy(Q)[len(f"M{cx-Q*1.0:.0f} {cy-60}"):]+"V-30"
s += yol(yy2, c="#a3262c", k=132) + yol(yy2, c="#f2a3a0", k=122)
s += kalin(f"M{cx} -10V80", 110, "#f7cfc6", PK, 9) + el(cx, cy, r+8, renk="#f3aba0", c=PK, k=4) + el(cx, cy, r-8, renk="#f4fbff", c=PK, k=4) + dik(cx-50, 0, 100, 70, "#f4fbff", c="none", k=0) + yol(f"M{cx-52} 0V52M{cx+52} 0V52", c=PK, k=5)
for i in range(13):
    a = math.radians(-60+i*25); s += g(el(0, 0, 26, 7, "#a76f9c", "#6c3f66", 2), round(cx+r*math.cos(a)), round(cy+r*math.sin(a)), 1, math.degrees(a)+90)
for a in (168, 146, 90, 34, 12, 190, -10): b = math.radians(a); s += eritrosit(round(cx+(Q+22)*math.cos(b)), round(cy+(Q+14)*math.sin(b)), 32, a+90)
def top(x, y, tur): d, u = grad("#ffd9a3", "#ef7d13", "r", "#f9a23c") if tur == "o" else grad("#eef1f3", "#6f7b85", "r", "#a9b3bb"); return d + el(round(x), round(y), 19, renk=u, c="#9b4a05" if tur == "o" else "#3f4a53", k=3)
def gecis(a, tur):
    b = math.radians(a); c, q = math.cos(b), math.sin(b); r1, r2 = (r-118, r+66) if tur == "o" else (r+72, r-112)
    X = lambda t: (cx+t*c, cy+t*q); sg = 1 if r2 > r1 else -1
    return ok(*X(r1+sg*28), *X(r2-sg*26), "#26313c", 7, uc=26) + top(*X(r1), tur) + top(*X(r2), tur)
for a in (152, 131, 110): s += gecis(a, "o")
for a in (70, 49, 28): s += gecis(a, "g")
for x, y in ((720, 260), (660, 330), (770, 370), (790, 200)): s += top(x, y, "o")
for x, y in ((960, 250), (1010, 330)): s += top(x, y, "g")
a = math.radians(152); s += isaret("yildiz", 170, 330, cx+(r-118)*math.cos(a)-18, cy+(r-118)*math.sin(a), 32) ; a = math.radians(28); s += isaret("ucgen", 1540, 330, cx+(r-112)*math.cos(a)+18, cy+(r-112)*math.sin(a), 32)
R["P46"] = (W, H, s)

# ---------- P48
def ses(acik):
    s = dik(0, 0, 800, 640, "#f3b1a6", c="none", k=0); cx, cy = 400, 335
    s += "".join(yol(f"M{x} {y}q50 -24 100 0t90 -6", c="#e2958a", k=5) for x, y in ((10, 90), (600, 80), (10, 330), (640, 340), (30, 560), (600, 570)))
    s += el(cx, cy, 292, 272, "#cfe0e6", "#5f8496", 6) + el(cx, cy, 252, 234, "#ee9f97", "#a84c4c", 5)
    ic = f"M{cx-236} {cy}a236 218 0 1 0 472 0a236 218 0 1 0-472 0z"
    q = el(cx, cy, 236, 218, "#f5b9b0", "none", 0)
    if acik: gl = f"M{cx} {cy-170}C{cx-24} {cy-60} {cx-92} {cy+90} {cx-118} {cy+168}Q{cx} {cy+206} {cx+118} {cy+168}C{cx+92} {cy+90} {cx+24} {cy-60} {cx} {cy-170}z"
    else: gl = f"M{cx} {cy-172}C{cx-9} {cy-60} {cx-9} {cy+80} {cx} {cy+172}C{cx+9} {cy+80} {cx+9} {cy-60} {cx} {cy-172}z"
    q += yol(gl, "#3a1218", "#6b2a30", 4)
    if acik: q += "".join(yol(f"M{cx-50-i*16} {cy+60+i*34}Q{cx} {cy+84+i*36} {cx+50+i*16} {cy+60+i*34}", c="#6e3038", k=6, op=.8) for i in range(3))
    for sg in (-1, 1):
        X = lambda v: cx+sg*v
        if acik: v = f"M{X(3)} {cy-176}C{X(24)} {cy-60} {X(92)} {cy+90} {X(118)} {cy+168}Q{X(142)} {cy+176} {X(160)} {cy+152}C{X(140)} {cy+60} {X(74)} {cy-80} {X(3)} {cy-176}z"
        else: v = f"M{X(3)} {cy-176}C{X(9)} {cy-60} {X(9)} {cy+80} {X(3)} {cy+174}Q{X(36)} {cy+180} {X(48)} {cy+150}C{X(62)} {cy+50} {X(56)} {cy-80} {X(3)} {cy-176}z"
        q += yol(v, "#fdf6ea", "#b98d7e", 4)
        q += yol(f"M{X(30)} {cy-172}C{X(130)} {cy-110} {X(190)} {cy+10} {X(190)} {cy+100}", c="#d98078", k=9)
        ax = 150 if acik else 58; q += el(X(ax), cy+176, 40, 26, "#f8d3c8", "#a84c4c", 4)
    s += kirp(ic, q) + el(cx, cy, 236, 218, "none", "#a84c4c", 4)
    s += yol(f"M{cx-190} {cy-206}C{cx-170} {cy-300} {cx-60} {cy-322} {cx} {cy-322}C{cx+60} {cy-322} {cx+170} {cy-300} {cx+190} {cy-206}C{cx+110} {cy-236} {cx+60} {cy-186} {cx} {cy-180}C{cx-60} {cy-186} {cx-110} {cy-236} {cx-190} {cy-206}z", "#f7d9b8", "#a87446", 5) + yol(f"M{cx-140} {cy-246}Q{cx} {cy-300} {cx+140} {cy-246}", c="#fff", k=8, op=.6)
    if not acik:
        for sg in (-1, 1):
            for v in (24, 42): s += yol(f"M{cx+sg*v} {cy-92+v*.4}"+"".join(f"q{sg*(9 if i%2 else -9)} 13 0 26" for i in range(7 if v < 30 else 6)), c="#26313c", k=4)
    return s
R["P48"] = paneller([ses(True), ses(False)], 800, 640)

# ---------- P78
def cam(jel):
    s = dik(0, 0, 800, 520, "#c99a6b", c="none", k=0); t = rnd(9)
    for i in range(4): s += cizgi(0, 130*i, 800, 130*i, "#8a6242", 4) + "".join(yol(f"M{a} {130*i+b}q120 {c_} 260 0t{220} -4", c="#b17f50", k=3) for a, b, c_ in ((20, 34, 14), (330, 70, -14), (90, 100, 10)))
    s += dik(92, 142, 640, 250, "#000", 8, c="none", k=0, op=.2) + dik(80, 130, 640, 250, "#e4f1f6", 8, c="#5f8496", k=5, op=.93) + dik(90, 140, 620, 230, "none", 5, c="#ffffff", k=3, op=.8)
    s += yol("M110 330L260 150M140 350L310 150", c="#fff", k=9, op=.6)
    if jel:
        d, u = grad("#fdfbe2", "#cfe6bd"); s += d + yol("M112 180C130 148 220 160 300 154S520 146 620 156C690 160 700 200 692 250C700 310 690 350 630 354C540 362 420 350 320 358C220 362 130 366 112 330C96 290 108 230 112 180z", u, "#93b383", 4, .8) + yol("M150 196Q200 176 300 178M340 176Q360 174 376 175M560 336Q640 334 664 300", c="#fff", k=10, op=.95)
    P = []
    while len(P) < (40 if jel else 5):
        x, y = t.randint(138, 664), t.randint(182, 330)
        if all(math.hypot(x-a, y-b) > (34 if jel else 110) for a, b in P): P.append((x, y))
    for x, y in P: q = t.uniform(5, 8); s += cokgen([(round(x+q*t.uniform(.7, 1.2)*math.cos(k), 1), round(y+q*t.uniform(.7, 1.2)*math.sin(k), 1)) for k in (0, 1, 2, 3.1, 4.2, 5.3)], "#3c332c", "#1f1a16", 1.5)
    return s
R["P78"] = paneller([cam(False), cam(True)], 800, 520)

# ---------- P80
def siringa(px, r):
    """px: piston ön yüzü"""
    s = duvar(900, 440, "#f8fafb"); y = 215; x0, x1 = 205, 640
    s += f'<rect x="{x0}" y="{y-105}" width="{x1-x0}" height="210" rx="16" {CAM}/>'
    s += golge(430, 366, 330, .13)
    # piston
    s += dik(px+40, y-26, 262, 52, "#e3e9ed", 3, k=4) + cizgi(px+44, y, px+296, y, "#aab4bc", 4) + dik(px+300, y-78, 24, 156, "#e3e9ed", 8, k=4)
    s += dik(px, y-101, 42, 202, "#4a5560", 9, k=4) + cizgi(px+13, y-96, px+13, y+96, "#8b98a4", 4) + cizgi(px+28, y-96, px+28, y+96, "#8b98a4", 4)
    # balon
    bx = 350 if r > 60 else 300; by = y+101-r*.93
    d, u = grad("#c6e4ff", "#2f7fd0", "r", "#69b0ee"); s += d + yol(f"M{bx-r*1.08} {by}l-20 -14q-5 14 0 28z", "#4a94dc", K, 3) + el(bx, by, r*1.1, r*.93, u, K, 3.5) + yol(f"M{bx-r*.6} {by-r*.3}Q{bx-r*.4} {by-r*.62} {bx-r*.05} {by-r*.66}", c="#fff", k=7, op=.8)
    # gövde
    s += yol(f"M{x1} {y-105}H{x0+18}Q{x0} {y-105} {x0} {y-86}V{y-26}L{x0-14} {y-18}H{x0-66}V{y+18}H{x0-14}L{x0} {y+26}V{y+86}Q{x0} {y+105} {x0+18} {y+105}H{x1}", c=K, k=5) + dik(x1-4, y-140, 20, 280, "#dcecf5", 7, k=4) + cizgi(x0+30, y-84, x1-26, y-84, "#fff", 9, op=.8)
    # parmak ucu
    d, u = grad("#f8d3b4", "#e6ac84"); s += d + yol(f"M-10 {y-50}C40 {y-58} 92 {y-54} 118 {y-42}C142 {y-30} 143 {y+30} 118 {y+42}C92 {y+54} 40 {y+60} -10 {y+54}z", u, K, 4) + yol(f"M70 {y-54}C96 {y-54} 124 {y-44} 131 {y-26}C112 {y-30} 86 {y-34} 70 {y-38}Q64 {y-46} 70 {y-54}z", "#fbe6da", "#b87a57", 3) + yol(f"M34 {y-52}q-7 14 -2 26M22 {y-52}q-7 14 -2 24M30 {y+30}q-5 12 0 24", c="#c98f6c", k=3)
    return s
R["P80"] = paneller([siringa(392, 46), siringa(560, 84)], 900, 440)
if __name__ == "__main__": bas(__file__, R)
