"""Gök cismi nesneleri (svciz üstüne). Kıyı çizgileri: Natural Earth 110m (kamu malı), kara.json."""
import sys, os, json, math, random
sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
import svciz
from svciz import *
_KARA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kara.json")))
def yid(): return svciz._id()
def yum(p, kapali=True, t=.17):
    """Noktalardan geçen yumuşak yol."""
    n = len(p); f = (lambda i: p[i % n]) if kapali else (lambda i: p[max(0, min(n - 1, i))]); d = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for i in range(n if kapali else n - 1):
        a, b, c, e = f(i - 1), f(i), f(i + 1), f(i + 2)
        d += f"C{b[0]+(c[0]-a[0])*t:.1f} {b[1]+(c[1]-a[1])*t:.1f} {c[0]-(e[0]-b[0])*t:.1f} {c[1]-(e[1]-b[1])*t:.1f} {c[0]:.1f} {c[1]:.1f}"
    return d + ("z" if kapali else "")
def leke(x, y, rx, ry, tohum=1, n=10, oyna=.22):
    q = random.Random(tohum); return yum([(x + rx * (1 + q.uniform(-oyna, oyna)) * math.cos(i * 2 * math.pi / n), y + ry * (1 + q.uniform(-oyna, oyna)) * math.sin(i * 2 * math.pi / n)) for i in range(n)])
def bulanik(s, b=6):
    i = yid(); return f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="{b}"/></filter><g filter="url(#{i})">{s}</g>'
def kirp(x, y, r, ic):
    i = yid(); return f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
def kirpyol(d, ic):
    i = yid(); return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
def kureg(a, b, c=None):
    return grad(a, c or b, "r", b)
def hacim(x, y, r, op=.32):
    """Küre kenar gölgesi (sağ alt)."""
    i = yid(); return f'<radialGradient id="{i}" cx=".38" cy=".34" r=".72"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a1626" stop-opacity="{op}"/></radialGradient>' + el(x, y, r, renk=f"url(#{i})", c="none", k=0)
def yarimgolge(x, y, r, aydin=.62, yon="sol", op=.8, b=None):
    """Işık yandan: çapın 'aydin' kadarı aydınlık; ötesi karanlık (terminatör elips yayı)."""
    k = 2 * aydin - 1; e = abs(k) * r; s = 1 if k > 0 else 0   # terminatör x = k*r (sol ışık)
    d = f"M{x} {y-r*1.1}A{r*1.1} {r*1.1} 0 0 1 {x} {y+r*1.1}A{max(e,.1)*1.1} {r*1.1} 0 0 {0 if k>0 else 1} {x} {y-r*1.1}z"
    s = kirp(x, y, r, bulanik(yol(d, "#070d18", "none", 0, op), b or r * .035)); return s if yon == "sol" else ayna(s, x)
# ---- küre üstüne izdüşüm
def izd(lon, lat, x, y, r, lon0, lat0):
    a, b, l0 = math.radians(lon - lon0), math.radians(lat), math.radians(lat0)
    X = math.cos(b) * math.sin(a); Y = math.cos(l0) * math.sin(b) - math.sin(l0) * math.cos(b) * math.cos(a); Z = math.sin(l0) * math.sin(b) + math.cos(l0) * math.cos(b) * math.cos(a)
    if Z < 0:
        m = math.hypot(X, Y) or 1; X, Y = X / m * 1.01, Y / m * 1.01
    return x + r * X, y - r * Y, Z
def _hal(P, x, y, r, lo, la):
    q = [izd(a, b, x, y, r, lo, la) for a, b in P]
    return "" if all(p[2] < 0 for p in q) else "M" + "L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in q) + "z"
def daire_k(lon, lat, d, n=36):
    o = []
    for i in range(n):
        t = 2 * math.pi * i / n; la, D = math.radians(lat), math.radians(d); b = math.asin(math.sin(la) * math.cos(D) + math.cos(la) * math.sin(D) * math.cos(t))
        o.append((lon + math.degrees(math.atan2(math.sin(t) * math.sin(D) * math.cos(la), math.cos(D) - math.sin(la) * math.sin(b))), math.degrees(b)))
    return o
def dunya(x, y, r, lon0=15, lat0=18, egim=0, bulut=True, atm=False, kenar=K, k=3, hac=.32, ek="", tohum=3):
    f = lambda P: _hal(P, x, y, r, lon0, lat0); d, u = kureg("#8fd0f5", "#4a9bdc", "#2a6db3"); s = d + el(x, y, r, renk=u, c="none", k=0)
    kara = "".join(f(P) for P in _KARA); ic = "".join(bulanik(yol(f(daire_k(a, b, w)), c, "none", 0, .85), r * .035) for a, b, w, c in [(12, 23, 15, "#e3c98c"), (-6, 22, 10, "#e3c98c"), (30, 24, 9, "#e3c98c"), (47, 24, 11, "#e3c98c"), (62, 38, 9, "#d9c489"), (90, 41, 12, "#d9c489"), (133, -25, 13, "#dcb878"), (-110, 36, 9, "#d4bb80"), (-69, -30, 7, "#d4bb80"), (20, -25, 7, "#d4bb80"), (18, 0, 11, "#4f9444"), (-62, -5, 14, "#4f9444"), (100, 62, 22, "#79a865")] if f(daire_k(a, b, w)))
    kar = "".join(yol(f(daire_k(a, b, w)), "#f7fbfd", "none", 0) for a, b, w in [(-41, 74, 13), (0, -90, 24), (95, 78, 7)] if f(daire_k(a, b, w)))
    s += yol(kara, "#86b964", "none", 0) + kirpyol(kara, ic + kar) + yol(kara, "none", "#4d7a44", max(1, r * .008))
    b0 = f(daire_k(0, 90, 11)); s += yol(b0, "#f7fbfd", "none", 0, .95) if b0 else ""
    if bulut:
        q = random.Random(tohum)
        for la, lo, w, kal in [(54, -32, 34, .05), (47, 42, 26, .045), (10, -30, 30, .05), (4, 60, 26, .05), (-32, -10, 38, .055), (-44, 50, 34, .05), (-55, -5, 44, .045), (31, -52, 18, .04), (-14, 80, 20, .04), (28, 78, 16, .035), (-12, 30, 14, .035)]:
            f1 = q.uniform(0, 6)
            for kat in range(3):   # ucu incelen bulut şeritleri
                W_, U, A = w * (1 - .28 * kat), [], []
                for i in range(11):
                    t = i / 10; m = la - kat * 3.6 + 2.4 * math.sin(t * 4.5 + f1); e = (kal * 34) * math.sin(math.pi * t) ** .7 * (1 - .3 * kat) * (1 + .28 * math.sin(t * 19 + f1 + kat)); lo_ = lon0 + lo + kat * 3.2 - W_ / 2 + W_ * t
                    U.append(izd(lo_, m + e, x, y, r, lon0, lat0)); A.append(izd(lo_, m - e * .55, x, y, r, lon0, lat0))
                if all(p[2] > .02 for p in U + A): s += yol(yum(U + A[::-1], t=.15), "#ffffff", "none", 0, .92 - .1 * kat)
        for la, lo in ((-24, -38), (38, -28)):  # döngü bulutu
            X, Y, Z = izd(lon0 + lo, la, x, y, r, lon0, lat0); s += yol(yum([(X + r * .016 * i * math.cos(i * .85) * .9, Y + r * .013 * i * math.sin(i * .85)) for i in range(1, 12)], False), c="#ffffff", k=r * .034, op=.9)
    s = kirp(x, y, r, s + ek + (hacim(x, y, r, hac) if hac else ""))
    if atm:
        i = yid(); s = f'<radialGradient id="{i}"><stop offset=".84" stop-color="#8fd4ff" stop-opacity=".95"/><stop offset="1" stop-color="#8fd4ff" stop-opacity="0"/></radialGradient>' + el(x, y, r * 1.13, renk=f"url(#{i})", c="none", k=0) + s + el(x, y, r, renk="none", c="#c4ebff", k=max(3, r * .025))
    else: s += el(x, y, r, renk="none", c=kenar, k=k)
    return g(g(s, -x, -y), x, y, 1, egim) if egim else s
def krt(x, y, r, dx, dy, cr, ic="#8d949b", ac="#d9dee2", koyu="#5d656d"):
    """Küre üstünde perspektifli krater; (dx,dy) birim konum, cr yarıçap (piksel). Işık sol üstten."""
    m = math.hypot(dx, dy); f = max(.3, math.sqrt(max(0, 1 - m * m))); a = math.degrees(math.atan2(dy, dx)); X, Y = x + r * dx, y + r * dy
    i = yid(); s = el(X + cr * .07, Y + cr * .09, cr * 1.13 * f, cr * 1.13, ac, "none", 0) if not a else g(el(0, 0, cr * 1.14 * f, cr * 1.14, ac, "none", 0), X + cr * .08, Y + cr * .1, 1, a)
    s += f'<clipPath id="{i}"><ellipse cx="0" cy="0" rx="{cr*f}" ry="{cr}" transform="translate({X},{Y}) rotate({a})"/></clipPath>' + f'<g clip-path="url(#{i})">' + el(X, Y, cr * 1.1, renk=koyu, c="none", k=0) + g(el(0, 0, cr * f, cr, ic, "none", 0), X + cr * .26, Y + cr * .3, 1, a) + '</g>'
    return s + g(el(0, 0, cr * f, cr, "none", K, max(1, min(2.2, cr * .07))), X, Y, 1, a)
def kraterler(x, y, r, n, tohum=1, enb=.17, enk=.03, dis=.93, renk=("#8d949b", "#d9dee2", "#5d656d"), sabit=()):
    q = random.Random(tohum); L = list(sabit); say = 0
    while len(L) < n + len(sabit) and say < 6000:
        say += 1; t = q.uniform(0, 2 * math.pi); m = math.sqrt(q.random()) * dis; c = enk + (enb - enk) * q.random() ** 2.6
        if all(math.hypot(m * math.cos(t) - a, m * math.sin(t) - b) > (c + e) * 1.12 for a, b, e in L): L.append((m * math.cos(t), m * math.sin(t), c))
    return "".join(krt(x, y, r, a, b, c * r, *renk) for a, b, c in L)
def ay(x, y, r, n=26, tohum=4, kenar=K, k=3, hac=.34, sabit=((-.35, .42, .15), (.42, .3, .12), (.1, -.62, .11), (-.62, -.28, .1)), tepe=False, deniz=True):
    d, u = kureg("#eef0f1", "#c3c8cc", "#9da4aa"); s = d + el(x, y, r, renk=u, c="none", k=0)
    if deniz: s += bulanik("".join(yol(leke(x + r * a, y + r * b, r * w, r * h, t), "#8f979e", "none", 0, .75) for a, b, w, h, t in [(-.3, -.32, .34, .26, 1), (.18, -.2, .2, .2, 2), (.42, -.02, .22, .17, 3), (-.55, .1, .18, .3, 4), (.05, .22, .24, .13, 5)]), r * .02)
    s += kraterler(x, y, r, n, tohum, sabit=sabit)
    if tepe:
        for a, b, w in [(.05, .1, .17), (-.18, .72, .15), (.62, -.45, .13)]:
            X, Y, c = x + r * a, y + r * b, r * w; s += yol(f"M{X-c} {Y+c*.4}C{X-c*.6} {Y+c*.2} {X-c*.5} {Y-c*.6} {X-c*.15} {Y-c*.65}C{X+c*.2} {Y-c*.7} {X+c*.15} {Y-c*.25} {X+c*.45} {Y-c*.2}C{X+c*.7} {Y-c*.15} {X+c*.8} {Y+c*.3} {X+c} {Y+c*.4}Q{X} {Y+c*.65} {X-c} {Y+c*.4}z", "#eceeef", K, 2) + yol(f"M{X-c*.05} {Y-c*.63}C{X+c*.2} {Y-c*.6} {X+c*.15} {Y-c*.25} {X+c*.45} {Y-c*.2}C{X+c*.7} {Y-c*.15} {X+c*.8} {Y+c*.3} {X+c*.94} {Y+c*.4}Q{X+c*.5} {Y+c*.52} {X+c*.15} {Y+c*.5}C{X+c*.3} {Y} {X-c*.1} {Y-c*.2} {X-c*.05} {Y-c*.63}z", "#949ba2", "none", 0)
    return kirp(x, y, r, s + (hacim(x, y, r, hac) if hac else "")) + el(x, y, r, renk="none", c=kenar, k=k)
def merkur(x, y, r, n=48, tohum=11, kenar=K, k=3):
    d, u = kureg("#d8d0c6", "#aaa299", "#7d766f"); s = d + el(x, y, r, renk=u, c="none", k=0) + bulanik("".join(yol(leke(x + r * a, y + r * b, r * w, r * w * .7, t), "#8b847c", "none", 0, .5) for a, b, w, t in [(-.4, .3, .3, 1), (.3, -.4, .32, 2), (.45, .4, .24, 3)]), r * .04)
    return kirp(x, y, r, s + kraterler(x, y, r, n, tohum, .16, renk=("#8a837b", "#cfc7bd", "#5f5953")) + hacim(x, y, r)) + el(x, y, r, renk="none", c=kenar, k=k)
def mars(x, y, r, kenar=K, k=3, kanyon=True, n=9):
    d, u = kureg("#f0a067", "#d4703a", "#9c4520"); s = d + el(x, y, r, renk=u, c="none", k=0)
    s += bulanik("".join(yol(leke(x + r * a, y + r * b, r * w, r * h, t), "#9c4a26", "none", 0, .55) for a, b, w, h, t in [(-.4, .4, .4, .16, 1), (.4, .5, .38, .13, 2), (.35, -.35, .22, .16, 3), (-.55, -.3, .18, .14, 5)]), r * .025)
    if kanyon:   # eğik, geniş kanyon + yan kollar
        P = [(-.66, .02), (-.5, -.05), (-.34, -.02), (-.2, -.1), (-.02, -.06), (.14, -.12), (.34, -.07), (.52, -.09), (.68, -.02), (.5, .03), (.36, .02), (.2, .06), (.04, .03), (-.12, .08), (-.3, .05), (-.48, .07)]
        s += g(yol(yum([(r * a, r * b) for a, b in P], t=.13), "#6f2d14", K, max(1.5, r * .012)) + yol(yum([(r * a, r * (b + .035)) for a, b in P[1:8]], False), c="#b05a30", k=r * .025) + yol(f"M{-r*.2} {-r*.08}q{-r*.05} {-r*.09} {-r*.14} {-r*.12}M{r*.36} {0}q{r*.03} {r*.08} {r*.12} {r*.13}M{r*.14} {-r*.1}q{r*.02} {-r*.07} {r*.08} {-r*.1}", c="#6f2d14", k=r * .025), x + r * .08, y + r * .06, 1, 24)
    s += kraterler(x, y, r, n, 5, .11, .035, .85, ("#b85c30", "#f3b384", "#7a3417"), ((.32, -.42, .13), (-.5, .42, .1), (-.02, .62, .08), (-.55, -.32, .07)))
    s += yol(f"M{x-r*.5} {y-r*.8}Q{x-r*.3} {y-r*.74} {x-r*.12} {y-r*.82}T{x+r*.2} {y-r*.79}T{x+r*.5} {y-r*.84}L{x+r*.5} {y-r*1.1}H{x-r*.5}z", "#fbfdfe", "#d3c0b4", 1.5)
    return kirp(x, y, r, s + hacim(x, y, r)) + el(x, y, r, renk="none", c=kenar, k=k)
def _kusak(x, y, r, L, tohum=2, dal=.018, egri=.10):
    """L: (üst sınır -1..1, renk). Hafif kavisli, dalgalı kuşaklar."""
    q = random.Random(tohum); s = ""
    for t, c in L:
        f = q.uniform(0, 6); P = [(x + r * u, y + r * (t + egri * (1 - u * u) + dal * math.sin(u * 9 + f) + dal * .5 * math.sin(u * 21 + f))) for u in [i / 12 - 1.05 for i in range(26)]]
        s += yol(yum(P, False) + f"L{x+r*1.2:.1f} {y+r*1.2:.1f}H{x-r*1.2:.1f}z", c, "none", 0)
    return s
def jupiter(x, y, r, kenar=K, k=3, leke_=True):
    s = el(x, y, r, renk="#c9a982", c="none", k=0) + _kusak(x, y, r, [(-.86, "#e9d6b8"), (-.68, "#b98d66"), (-.56, "#f3e6cd"), (-.36, "#a8704a"), (-.2, "#f7ecd8"), (-.02, "#ead3ad"), (.1, "#b57b52"), (.27, "#f0e0c4"), (.42, "#c59a72"), (.52, "#ecdabd"), (.68, "#b48b69"), (.8, "#9b7a62")])
    s += "".join(yol(yum([(x + r * (a + .11 * i), y + r * (b + .014 * math.sin(i * 2 + a))) for i in range(6)], False), c=c, k=r * .016, op=.75) for a, b, c in [(-.8, -.28, "#7d4e32"), (.1, -.24, "#d8a67e"), (-.9, .2, "#d6a07a"), (-.3, .23, "#8a5638"), (-.5, .05, "#c9a578"), (.2, .06, "#c9a578"), (-.6, .58, "#c79d76"), (0, -.5, "#d9c09a")])
    if leke_: s += yol(leke(x + r * .36, y + r * .37, r * .27, r * .16, 3, 12, .05), "#f1dcc0", "none", 0) + el(x + r * .36, y + r * .37, r * .21, r * .12, "#cf4a2c", "#8c2f1b", max(1.5, r * .012)) + el(x + r * .355, y + r * .365, r * .12, r * .06, "#e2694a", "none", 0) + yol(f"M{x+r*.26} {y+r*.37}q{r*.09} {-r*.07} {r*.18} 0", c="#8c2f1b", k=r * .01)
    return kirp(x, y, r, s + hacim(x, y, r)) + el(x, y, r, renk="none", c=kenar, k=k)
def halka(x, y, L, bas=.32, egim=-14, on=True, kenar=K):
    """L: (iç yarıçap, dış yarıçap, renk). on: ön yarı mı arka mı."""
    R = max(b for _, b, _ in L); i = yid(); s = f'<clipPath id="{i}"><rect x="{-R*1.1}" y="{0 if on else -R*1.1}" width="{R*2.2}" height="{R*1.1}"/></clipPath><g clip-path="url(#{i})">'
    for a, b, c in L: s += f'<path fill-rule="evenodd" fill="{c}" stroke="{kenar}" stroke-width="1.6" d="M{-b} 0A{b} {b*bas} 0 1 0 {b} 0A{b} {b*bas} 0 1 0 {-b} 0zM{-a} 0A{a} {a*bas} 0 1 0 {a} 0A{a} {a*bas} 0 1 0 {-a} 0z"/>'
    return g(s + '</g>', x, y, 1, egim)
def saturn(x, y, r, dis=2.15, bas=.3, egim=-14, kenar=K, k=3):
    L = [(r * 1.22, r * 1.45, "#cdb98f"), (r * 1.45, r * (dis * .8), "#f4e5bf"), (r * dis * .84, r * dis, "#dccaa0")]
    s = el(x, y, r, renk="#f1dfae", c="none", k=0) + _kusak(x, y, r, [(-.7, "#e3cb93"), (-.5, "#f8ebc6"), (-.3, "#e8d29c"), (-.08, "#faf0d2"), (.14, "#e6ce98"), (.32, "#f3e2b4"), (.52, "#d8bf87"), (.72, "#c9ae78")], 5, .008, .14)
    s = kirp(x, y, r, s + hacim(x, y, r)) + el(x, y, r, renk="none", c=kenar, k=k); s = g(g(s, -x, -y), x, y, 1, egim)
    return halka(x, y, L, bas, egim, False) + s + kirp(x, y, r, g(f'<path d="M{-r*1.5} 0A{r*1.5} {r*1.5*bas} 0 0 0 {r*1.5} 0" fill="none" stroke="#6b5630" stroke-width="{r*.1}" opacity=".35"/>', x, y - r * .02, 1, egim)) + halka(x, y, L, bas, egim, True)
def venus(x, y, r, kenar=K, k=3):
    d, u = kureg("#fdf3d3", "#ecd08e", "#c39a55"); s = d + el(x, y, r, renk=u, c="none", k=0)
    s += bulanik("".join(yol(yum([(x + r * (-1 + .25 * i), y + r * (b + .16 * (1 - (i / 4 - 1) ** 2) * (1 if b > 0 else .4) + .03 * math.sin(i + b * 9))) for i in range(9)], False), c=c, k=r * w, op=.6) for b, c, w in [(-.7, "#fff7de", .09), (-.42, "#dfb970", .06), (-.15, "#fff3cf", .11), (.15, "#d9b066", .07), (.4, "#fbeab9", .08), (.62, "#cfa35a", .06)]), r * .022)
    return kirp(x, y, r, s + hacim(x, y, r)) + el(x, y, r, renk="none", c=kenar, k=k)
def buzdev(x, y, r, renk="mavi", halk=True, dis=1.75, bas=.3, egim=-18, kenar=K, k=3):
    a, b, c = ("#79a9f0", "#3a66c9", "#22408f") if renk == "mavi" else ("#e2f7f5", "#a9dedd", "#6fb0b4"); d, u = kureg(a, b, c); s = d + el(x, y, r, renk=u, c="none", k=0)
    s += bulanik("".join(yol(f"M{x-r} {y+r*t}Q{x} {y+r*(t+.2)} {x+r} {y+r*t}", c=("#6d9be8" if renk == "mavi" else "#d2f0ee"), k=r * .08, op=.6) for t in (-.5, -.05, .4)), r * .02)
    if renk == "mavi": s += el(x + r * .3, y + r * .34, r * .2, r * .1, "#27459a", "none", 0) + yol(f"M{x-r*.6} {y-r*.18}q{r*.2} {r*.05} {r*.42} {r*.04}M{x-r*.3} {y-r*.52}q{r*.2} {r*.05} {r*.5} {r*.02}", c="#eaf3ff", k=r * .03)
    s = kirp(x, y, r, s + hacim(x, y, r)) + el(x, y, r, renk="none", c=kenar, k=k); L = [(r * (dis - .09), r * dis, "#e8eef2" if renk != "mavi" else "#d5dce6")]
    return halka(x, y, L, bas, egim, False) + s + halka(x, y, L, bas, egim, True) if halk else s
def leke_g(x, y, a, tohum=1): return yol(leke(x, y, a, a * .78, tohum, 11, .16), "#c96a1a", "none", 0, .85) + yol(leke(x, y, a * .6, a * .45, tohum + 5, 9, .18), "#4a2008", "none", 0)
def gunes_kure(x, y, r, lekeler=((-.3, .2, .08), (.28, -.18, .06)), alev_=True, hale=True, kenar="#c25a10", k=3, tohum=7, n=34, alevboy=1):
    q = random.Random(tohum); s = ""
    if hale:
        i = yid(); s += f'<radialGradient id="{i}"><stop offset=".62" stop-color="#ffb12e" stop-opacity=".75"/><stop offset="1" stop-color="#ffb12e" stop-opacity="0"/></radialGradient>' + el(x, y, r * 1.5, renk=f"url(#{i})", c="none", k=0)
    if alev_:
        for i in range(n):
            a = i * 360 / n + q.uniform(-3, 3); h = r * q.uniform(.1, .24) * alevboy; w = r * q.uniform(.07, .12) * (.5 + alevboy / 2); e = q.choice([-1, 1]) * w
            s += g(yol(f"M{-w} {r*.05}C{-w} {-h*.4} {e*.2} {-h*.5} {e} {-h}C{e*1.1+w*.5} {-h*.5} {w} {-h*.3} {w} {r*.05}z", q.choice(["#ff9a1f", "#ffb52e", "#f77f12"]), "#d9650d", 1.5), x + r * .985 * math.sin(math.radians(a)), y - r * .985 * math.cos(math.radians(a)), 1, a)
        for a, z in ((48, .8), (205, .6), (318, .5)): s += g(yol(f"M{-r*.13} 0C{-r*.16} {-r*.24} {r*.16} {-r*.24} {r*.13} 0", c="#f77f12", k=r * .035) + yol(f"M{-r*.13} 0C{-r*.16} {-r*.24} {r*.16} {-r*.24} {r*.13} 0", c="#ffd15c", k=r * .015), x + r * .985 * math.sin(math.radians(a)), y - r * .985 * math.cos(math.radians(a)), z, a)
    d, u = kureg("#ffef9a", "#ffbe35", "#f08a16"); ic = d + el(x, y, r, renk=u, c="none", k=0)
    for _ in range(46):
        t, m = q.uniform(0, 6.28), math.sqrt(q.random()) * .92; X, Y, w = x + r * m * math.cos(t), y + r * m * math.sin(t), r * q.uniform(.05, .12)
        ic += yol(f"M{X-w:.1f} {Y:.1f}q{w*.5:.1f} {-w*.6:.1f} {w:.1f} 0t{w:.1f} 0", c=q.choice(["#f59a1c", "#ffe27a", "#f7a728"]), k=r * .014, op=.7)
    ic += "".join(leke_g(x + a * r, y + b * r, c * r, i + 1) for i, (a, b, c) in enumerate(lekeler))
    return s + kirp(x, y, r, ic) + el(x, y, r, renk="none", c=kenar, k=k)
def gunes_dilim(x, y, r):
    d, u = grad("#ffdf6b", "#f59a1c", "r"); i = yid(); return f'<radialGradient id="{i}"><stop offset=".7" stop-color="#ffb12e" stop-opacity=".8"/><stop offset="1" stop-color="#ffb12e" stop-opacity="0"/></radialGradient>' + el(x, y, r * 1.25, renk=f"url(#{i})", c="none", k=0) + d + el(x, y, r, renk=u, c="#e07b12", k=3)
def asteroid(x, y, r, tohum=1, renk=("#b9b2aa", "#8b847d", "#59534e"), bas=.72, kn=6, don=0, k=3):
    q = random.Random(tohum); n = 11; P = [(r * (1 + q.uniform(-.2, .16)) * math.cos(i * 6.283 / n), r * bas * (1 + q.uniform(-.24, .18)) * math.sin(i * 6.283 / n)) for i in range(n)]; p = yum(P, t=.12); d, u = grad(renk[0], renk[2], "r", renk[1])
    ic = yol(leke(r * .35, r * bas * .55, r * .7, r * bas * .35, tohum + 3), renk[2], "none", 0, .45); L = []
    for _ in range(200):
        t, m, c = q.uniform(0, 6.28), math.sqrt(q.random()) * .72, q.uniform(.06, .17)
        if len(L) < kn and all(math.hypot(m * math.cos(t) - a, m * math.sin(t) * bas - b) > c + e + .05 for a, b, e in L): L.append((m * math.cos(t), m * math.sin(t) * bas, c))
    ic += "".join(krt(0, 0, r, a, b, c * r, "#7d766f", renk[0], "#47423e") for a, b, c in L)
    return g(d + yol(p, u, "none", 0) + kirpyol(p, ic) + yol(p, k=k), x, y, 1, don)
def uzay(W, H, tohum=1, n=70, a="#101a35", b="#1c2b52"):
    d, u = grad(a, b); return d + dik(0, 0, W, H, u, c="none", k=0) + yildizlar(W, H, n, tohum)
def yerkrater(x, y, rx, ry, ic="#8d949b", ac="#dfe3e6", koyu="#565e66", taban="#a9b0b6", k=2.5, kab=1, dis="#9aa1a7"):
    """Eğik bakışla zemindeki çanak; ışık sol üstten. Kabarık kenar + iç gölge."""
    i, j = yid(), yid(); t = rx * .16 * kab; s = f'<clipPath id="{j}"><ellipse cx="{x}" cy="{y}" rx="{rx+t}" ry="{ry+t*.62}"/></clipPath>'
    s += el(x + t * .25, y + t * .35, rx + t * 1.25, ry + t * .75, dis, "none", 0, .55) + el(x, y, rx + t, ry + t * .62, ac, "none", 0) + f'<g clip-path="url(#{j})">' + el(x - rx * .1, y - ry * .16, rx + t * .75, ry + t * .55, "#fff", "none", 0, .25) + yol(f"M{x+rx*.2} {y+ry+t*2}Q{x+rx*.95} {y+ry*.95} {x+rx+t*2} {y-ry*.2}V{y+ry+t*2}z", ic, "none", 0, .7) + '</g>'
    s += f'<clipPath id="{i}"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/></clipPath><g clip-path="url(#{i})">' + el(x, y, rx, ry, koyu, "none", 0) + el(x + rx * .17, y + ry * .3, rx * 1.02, ry * 1.02, ic, "none", 0) + el(x + rx * .08, y + ry * .36, rx * .62, ry * .52, taban, "none", 0) + '</g>'
    return s + el(x, y, rx, ry, "none", K, k)
def yay_ok(cx, cy, rx, ry, a1, a2, c="#d32f2f", k=9, uc=None, kes=""):
    """Elips yayı üstünde ok (derece; 0 sağ, 90 AŞAĞI). a2 ucunda baş."""
    u = uc or k * 3; f = lambda a: (cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))); s = 1 if a2 > a1 else -1
    U = f(a2); b = a2
    while math.hypot(f(b)[0] - U[0], f(b)[1] - U[1]) < u * .85: b -= s * .5
    n = 40; P = [f(a1 + (b - a1) * i / n) for i in range(n + 1)]; B = P[-1]; a = math.atan2(U[1] - B[1], U[0] - B[0]); w = u * .48
    return f'<path d="M' + "L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in P) + f'" fill="none" stroke="{c}" stroke-width="{k}" stroke-dasharray="{kes}"/>' + cokgen([U, (B[0] - w * math.sin(a), B[1] + w * math.cos(a)), (B[0] + w * math.sin(a), B[1] - w * math.cos(a))], c, c, 1)
def makas(x, y, b=1, don=0, renk="#d64545"):
    s = "".join(ayna(a, 0) if j else a for j, a in enumerate([yol("M6 10L-22-150Q-20-168-10-150L16 4z", "#cfd8de") + yol("M10 6C34 30 20 60 34 72", c=K, k=20) + yol("M10 6C34 30 20 60 34 72", c=renk, k=14) + el(44, 108, 30, 42, "none", K, 20) + el(44, 108, 30, 42, "none", renk, 14)] * 2))
    return g(s + el(0, 2, 7, renk="#8b98a4"), x, y, b, don)
def teleskop(x, y, b=1, on="acik", goz=False, egim=35, mercek_uz=0):
    """(x,y) ayakların ortası. Ön açıklık sol üstte. on: acik | tam | yirtik | yarim; goz: göz merceğinde küçük filtre."""
    d, u = grad("#ffffff", "#b9c4cd", "y", "#eef2f5"); s = golge(0, 2, 150)
    s += yol("M-6-250L-120 0h16L10-240zM6-250L120 0h-16L-10-240z", "#6b7782") + yol("M-6-250L2 14h12L8-250z", "#8b98a4") + cizgi(-62, -110, 62, -110, "#56616c", 6) + dik(-24, -285, 48, 46, "#4a5560", 8) + el(0, -262, 9, renk="#aab4bc")
    q = dik(150, -26, 46, 52, "#8b98a4", 4) + dik(192, -17, 46, 34, "#4a5560", 5) + dik(234, -22, 16, 44, "#2f3b4a", 4) + el(173, 34, 11, renk="#4a5560")
    if goz: q += dik(246, -25, 20, 50, "#dfe5ea", 5) + cizgi(256, -18, 256, 18, "#9aa6b0", 3)
    q += d + yol("M-150-58H150Q160 0 150 58H-150z", u, k=3.5) + dik(60, -59, 16, 118, "#4a7fb5", 0) + dik(-28, -64, 56, 128, "#4a5560", 6)
    q += yol("M-235-76H-140Q-120 0-140 76H-235z", u, k=3.5) + dik(-160, -70, 10, 140, "#4a7fb5", 0, k=0, c="none") + el(-235, 0, 34, 76, "#2f3b4a", K, 3.5)
    dm, um = grad("#d8f1ff", "#5f9fd0", "r"); q += dm + el(-233, 0, 27, 64, um, "#1f2933", 2.5) + yol("M-247-34Q-254-8-248 16", c="#fff", k=6, op=.9)
    if on != "acik":
        dg, ug = grad("#f7f9fb", "#98a5b0", "x", "#cfd7de"); tam = dg + dik(-243, -82, 22, 164, "#aeb9c2", 4) + el(-243, 0, 38, 82, ug, K, 4) + el(-243, 0, 30, 70, "none", "#8a98a4", 2) + yol("M-258-44Q-266-10-260 20", c="#fff", k=6)
        if on == "tam": q += tam
        elif on == "yirtik":
            q += tam + yol("M-250-62L-238-48L-246-34L-232-20L-241-6L-229 6L-226-2L-234-16L-224-30L-236-44L-230-56z", "#27333f", K, 2) + el(-255, 27, 8, 13, "#27333f", K, 2) + el(-232, 45, 7, 11, "#27333f", K, 2)
        elif on == "yarim":
            i = yid(); q += g(f'<clipPath id="{i}"><rect x="-60" y="4" width="120" height="110"/></clipPath><g clip-path="url(#{i})">{g(tam,243,0)}</g>' + yol("M-38 4H25", c=K, k=4), -243, 6, 1, -13)
    return g(s + g(q, 0, -290, 1, egim), x, y, b)
def okulkuresi(x, y, r, lon0=20, egim=18, bulut=False, etiket=None, isik=None, boy=1.45, renk="#a8713f"):
    """Ayaklı yerküre; (x,y) ayak tabanının ortası, küre merkezi (x, y-r*boy). etiket: ekvatorda kırmızı yuvarlak etiketin boylamı."""
    Y = y - r * boy; ek = ""
    if etiket is not None:
        P = [izd(a, b, x, Y, r, lon0, 0) for a, b in daire_k(etiket, 0, 8)]; ek = yol("M" + "L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in P) + "z", "#ff2a1f", "#fff", max(3, r * .02))
    k = dunya(x, Y, r, lon0, 0, 0, bulut, hac=.24, ek=ek); R = r * 1.11; s = golge(x, y + 3, r * .75)
    s += yol(f"M{x-r*.6} {y}Q{x-r*.55} {y-r*.13} {x-r*.12} {y-r*.16}L{x-r*.07} {Y+R}H{x+r*.07}L{x+r*.12} {y-r*.16}Q{x+r*.55} {y-r*.13} {x+r*.6} {y}z", renk)
    m = yol(f"M{x} {Y-R}A{R} {R} 0 0 1 {x} {Y+R}", c=K, k=r * .1) + yol(f"M{x} {Y-R}A{R} {R} 0 0 1 {x} {Y+R}", c="#d9b25a", k=r * .06) + dik(x - r * .05, Y - R - r * .05, r * .1, r * .14, "#d9b25a", 3, k=2.5) + dik(x - r * .05, Y + R - r * .09, r * .1, r * .14, "#d9b25a", 3, k=2.5)
    s += g(g(m + k, -x, -Y), x, Y, 1, egim)
    return s + (yarimgolge(x, Y, r, .5, isik, .42, r * .16) if isik else "")
def lamba(x, y, h=200, r=50, yanik=True, taban="#4a5560"):
    """Başlıksız masa lambası; ampul merkezi yaklaşık (x, y-h)."""
    b = y - h + r * 1.95; return golge(x, y + 3, r * 1.6) + yol(f"M{x-r*1.4} {y}Q{x-r*1.3} {y-22} {x-14} {y-24}H{x+14}Q{x+r*1.3} {y-22} {x+r*1.4} {y}z", taban) + dik(x - 7, b, 14, y - 22 - b, "#8b98a4", 2) + dik(x - r * .55, b - 6, r * 1.1, 22, taban, 4) + ampul(x, b, r, yanik)
def defter(x, y, w=230, h=170, renk="#3f9a86", don=0):  # üstten/eğik kapalı defter
    return g(dik(8, 12, w, h, "#000", 6, "none", 0, .16) + dik(4, 6, w, h, "#ffffff", 6) + dik(0, 0, w, h, renk, 6) + dik(0, 0, 30, h, "#000", 6, "none", 0, .15) + dik(w * .3, h * .22, w * .5, h * .2, "#fff", 3, k=2), x, y, 1, don)
def kalem(x, y, b=200, don=0, renk="#e8b93c"):  # yatay, ucu sağda
    return g(dik(4, 8, b + 20, 16, "#000", 6, "none", 0, .14) + dik(0, 0, 18, 18, "#e58a8a", 4) + dik(18, 0, 14, 18, "#c6cfd6", 0) + dik(32, 0, b - 32, 18, renk) + cizgi(34, 6, b - 2, 6, "#fff", 3, op=.5) + yol(f"M{b} 0L{b+34} 9L{b} 18z", "#f3e2c0") + yol(f"M{b+23} 6L{b+34} 9L{b+23} 12z", K, K, 1), x, y, 1, don)
