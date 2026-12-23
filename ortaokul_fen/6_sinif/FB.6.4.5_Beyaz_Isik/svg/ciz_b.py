"""FB.6.4.5 Beyaz ışık, ikinci grup: P34 P40"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}; _n = [0]
GK = ["#e5342b", "#f28a1e", "#f7d51d", "#3fae49", "#2f6fd0", "#4a3fa8", "#8a3fb0"]
def bulanik(s, b=14): _n[0] += 1; i = f"q{_n[0]}"; return f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{b}"/></filter><g filter="url(#{i})">{s}</g>'
def kirp(ic, sekil): _n[0] += 1; i = f"q{_n[0]}"; return f'<clipPath id="{i}">{sekil}</clipPath><g clip-path="url(#{i})">{ic}</g>'
def uyuyan_kedi(x, y, b=1):
    c, k2 = "#8b939b", "#5f676f"; s = golge(0, 4, 200) + yol("M-190-10C-214-120-90-176 20-168C150-160 206-90 190-20Q180 6 0 6Q-176 8-190-10z", c, k=5) + "".join(yol(p, c=k2, k=9) for p in ("M-20-164Q-6-130-16-104", "M40-164Q56-128 44-100", "M100-146Q112-116 98-90"))
    s += kn("M176-40C196 0 120 6 40-2C-20-8-60-10-84-20", c, 32, 5) + yol("M46-2l6-24M90 2l4-26", c=k2, k=7)
    s += yol("M-170-104L-182-160L-138-136zM-84-128L-54-172L-44-112z", c, k=5) + yol("M-196-66C-196-120-150-140-112-140S-36-116-36-66S-70-10-116-10S-196-20-196-66z", c, k=5) + yol("M-160-34Q-116-14-74-34Q-86-14-116-13T-160-34z", "#e8ecef", "none", 0)
    return g(s + yol("M-168-70Q-152-56-136-70M-96-70Q-80-56-64-70", c=K, k=5) + yol("M-126-50H-106L-116-40z", "#d9868a", k=3) + yol("M-116-40Q-126-26-138-34M-116-40Q-106-26-94-34", c=K, k=3.5) + yol("M-160-46L-214-54M-160-38L-212-34M-72-46L-20-54M-72-38L-22-34", c=k2, k=2.5) + yol("M-112-134V-112M-130-132L-126-114M-94-132L-98-114", c=k2, k=7), x, y, b)
def boncuk(x, y, r):  # renksiz, çok yüzlü cam boncuk
    P = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(-90, 270, 45)]; Q = [(x + r * .52 * math.cos(math.radians(a)), y + r * .52 * math.sin(math.radians(a))) for a in range(-67, 293, 45)]; t = ["#ffffff", "#dfe9ef", "#c3d3dd", "#eef4f7"]; s = cokgen(P, "#e6eef3", K, 5)
    for i in range(8): j = (i + 1) % 8; s += cokgen([P[i], P[j], Q[i]], t[i % 4], "#7f95a3", 2) + cokgen([P[j], Q[i], Q[j]], t[(i + 2) % 4], "#7f95a3", 2)
    return s + cokgen(Q, "#f7fbfd", "#7f95a3", 2.5) + cokgen(P, "none", K, 5) + yol(f"M{x-r*.22:.0f} {y-r*.26:.0f}l{r*.24:.0f} {-r*.1:.0f}", c="#fff", k=6)
def p34():
    W, H = 1760, 1140; s = dik(0, 0, W, H, "#e3e5e8", c="none", k=0)   # karşıdaki düz açık gri duvar (sağ)
    s += cokgen([(0, 0), (560, 110), (560, 790), (0, 960)], "#cfd4da", k=5) + cokgen([(0, 960), (560, 790), (W, 790), (W, H), (0, H)], "#c49a6c", k=5) + "".join(cizgi(560 + i * 170, 790, 560 + i * 170 + (i - 3) * 130, H, "#b0875a", 3) for i in range(0, 8)) + dik(560, 772, W, 20, "#f5f6f7", 0, k=4) + cokgen([(0, 936), (560, 770), (560, 790), (0, 960)], "#f5f6f7", k=4)
    # sol duvarda pencere (perspektif)
    s += cokgen([(60, 128), (480, 180), (480, 636), (60, 736)], "#ffffff", k=6); d, u = grad("#7cc3ee", "#dff1fb"); cam = "M86 160L456 204V614L86 700z"; s += d + yol(cam, u, K, 5) + kirp(gunes(166, 268, 48) + yol("M80 640Q240 560 460 590V720H80z", "#8cbf6a", "#5b8a42", 3) + agac(400, 610, 130), f'<path d="{cam}"/>') + yol("M270 182V658M86 430L456 409", c=K, k=17) + yol("M270 182V658M86 430L456 409", c="#fff", k=10) + cokgen([(40, 738), (500, 630), (524, 648), (40, 768)], "#f5f6f7", k=5)
    bx, by, r = 640, 436, 62
    s += yol(f"M196 296L{bx-r+8} {by-26}V{by+26}L176 330z", "#fff3a8", "#e8c93a", 2, .72)   # tek güneş ışığı demeti
    s += yol(f"M{bx} 0V{by-r-14}", c="#59636e", k=5) + dik(bx - 60, 0, 120, 16, "#8a5a36", 2) + el(bx, by - r - 8, 11, renk="none", c="#8b98a4", k=6) + boncuk(bx, by, r)
    for i, (x, y, a) in enumerate(((930, 210, -14), (1180, 150, 6), (1450, 220, 16), (980, 520, 10), (1260, 430, -8), (1530, 560, -14))):
        ic = "".join(dik(-74 + j * 21.2, -60, 22, 120, c, 0, "none", 0) for j, c in enumerate(GK)); s += g(bulanik(el(0, 0, 80, 44, "#fff", "none", 0, .8), 9) + kirp(ic, '<ellipse cx="0" cy="0" rx="74" ry="38"/>'), x, y, 1.1, a)
    s += el(1080, 990, 470, 104, "#3f7f96", K, 5) + el(1080, 990, 410, 84, "none", "#d9e6ea", 6) + uyuyan_kedi(1090, 1010, 1.05)
    return W, H, s
R["P34"] = p34()
def kopuk(x, y, r, gece):
    k = f'<circle cx="{x}" cy="{y}" r="{r}"/>'
    if not gece:
        d, u = grad("#ffffff", "#bfe3f5", "r"); s = d + el(x, y, r, renk=u, c="none", k=0, op=.35)
        bant = [("#f27fb8", -.7), ("#f7d84a", -.38), ("#5fcf7a", -.06), ("#4a9fe8", .26), ("#f27fb8", .56), ("#f7d84a", .84)]
        ic = "".join(yol(f"M{x-r} {y+t*r:.0f}C{x-r*.4:.0f} {y+(t-.5)*r:.0f} {x+r*.2:.0f} {y+(t+.45)*r:.0f} {x+r} {y+(t-.12)*r:.0f}", c=c, k=r * .2, op=.72) for c, t in bant)
        return s + kirp(bulanik(ic, 7), k) + el(x, y, r, renk="none", c="#5f8fb0", k=5) + yol(f"M{x-r*.72:.0f} {y-r*.3:.0f}Q{x-r*.56:.0f} {y-r*.66:.0f} {x-r*.2:.0f} {y-r*.76:.0f}", c="#fff", k=13, op=.95) + el(x + r * .5, y + r * .56, r * .11, r * .07, "#fff", "none", 0, .9)
    ic = "".join(yol(leke(x + a * r, y + c * r, b_ * r, e * r, i, 11, .2), "#2fe04a", "none", 0, .8) for i, (a, c, b_, e) in enumerate(((-.45, -.5, .3, .16), (.36, -.2, .34, .15), (-.3, .2, .4, .13), (.4, .5, .26, .14), (-.36, .66, .2, .1))))
    return el(x, y, r, renk="#041007", c="none", k=0, op=.82) + kirp(bulanik(ic, 8), k) + el(x, y, r, renk="none", c="#2fbf45", k=5) + yol(f"M{x-r*.72:.0f} {y-r*.3:.0f}Q{x-r*.56:.0f} {y-r*.66:.0f} {x-r*.2:.0f} {y-r*.76:.0f}", c="#8dff9a", k=10, op=.9)
def p40(gece):
    w, h = 900, 900; yb = 560; s = gok(w, h, yb, *(("#7cc3ee", "#e2f2fb") if not gece else ("#202020", "#404040")), "#8cbf6a") + "".join(dik(x, 400, 46, 170, "#f3ead9", 3, k=4) + yol(f"M{x} 402L{x+23} 372L{x+46} 402z", "#f3ead9", k=4) for x in range(8, 900, 64)) + dik(0, 440, w, 22, "#f3ead9", 0, k=4) + dik(0, 510, w, 22, "#f3ead9", 0, k=4)
    s += agac(90, 580, 430, "#5b9a4b") + "".join(cic(x, y, 17, c, 6) for x, y, c in ((60, 700, "#d9443a"), (170, 800, "#f2a0c0"), (560, 850, "#d9443a"), (700, 760, "#f2a0c0"), (840, 840, "#8b6fb0"))) + cayir(w, 600, h, "#8cbf6a", 3, 26).replace("<rect", '<rect opacity="0"', 1)
    s += golge(300, 852, 110) + g(kisi("#f2c53d", "#4a5fa0", "#5a3a22", kiz=True, sag=(62, -40), bakis=1, b=1.36), 300, 848)
    s += yol("M446 350L470 292", c=K, k=13) + yol("M446 350L470 292", c="#f28ab0", k=6) + el(482, 266, 20, 27, "none", K, 11) + el(482, 266, 20, 27, "none", "#f28ab0", 5) + el(442, 350, 18, renk=TEN, k=4)
    X, Y, r = 672, 290, 158
    if not gece: return s + gunes(700, 60, 34) + kopuk(X, Y, r, 0)
    # tek yeşil fener: sahnenin yalnız yeşil bileşeni kalır, gök karanlıktır
    _n[0] += 1; f = f"q{_n[0]}"; m = "0 .05 0 0 0 .04 .6 .04 0 -.08 0 .09 0 0 0 0 0 0 1 0"
    s = f'<filter id="{f}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter><g filter="url(#{f})">{s}</g>'
    s = s + bulanik(el(690, 720, 190, 150, "#35e85a", "none", 0, .5), 45) + dik(640, 662, 100, 128, "#0d2a16", 10, "#041007", 5) + dik(654, 676, 72, 100, "#7dff8e", 6, "#041007", 4) + el(690, 726, 20, 32, "#eaffea", "none", 0) + yol("M650 662Q690 590 730 662", c="#041007", k=8) + dik(630, 786, 120, 18, "#0d2a16", 4, "#041007", 4)
    return s + kopuk(X, Y, r, 1)
R["P40"] = paneller([p40(0), p40(1)], 900, 900)
bas(__file__, R)
