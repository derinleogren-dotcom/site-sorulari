"""Kodla çizilen ders kitabı sahneleri için araçlar. Her işlev SVG parçası döndürür; ölçü birimi sahne pikselidir (genişlik 1400).
CIZ sözlüğü: kod -> (genişlik, yükseklik, gövde). Basmak için: python3 bas.py c78a [KOD ...]"""
import math, random
O = "#3c4752"; CIZ = {}; _n = [0]


def f_(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def _s(f, s, w, ek=""): return f'fill="{f}" stroke="{s}" stroke-width="{w}" {ek}'
def p(d, f="none", w=3, s=O, ek=""): return f'<path d="{d}" {_s(f, s, w, ek)}/>'
def r(x, y, w, h, f, rx=0, k=3, s=O, ek=""): return f'<rect x="{f_(x)}" y="{f_(y)}" width="{f_(w)}" height="{f_(h)}" rx="{rx}" {_s(f, s, k, ek)}/>'
def c(x, y, R, f, k=3, s=O, ek=""): return f'<circle cx="{f_(x)}" cy="{f_(y)}" r="{f_(R)}" {_s(f, s, k, ek)}/>'
def e(x, y, a, b, f, k=3, s=O, ek=""): return f'<ellipse cx="{f_(x)}" cy="{f_(y)}" rx="{f_(a)}" ry="{f_(b)}" {_s(f, s, k, ek)}/>'
def l(x1, y1, x2, y2, s=O, k=3): return f'<path d="M{f_(x1)} {f_(y1)}L{f_(x2)} {f_(y2)}" stroke="{s}" stroke-width="{k}" fill="none"/>'
def pg(pts, f, k=3, s=O): return p("M" + "L".join(f"{f_(a)} {f_(b)}" for a, b in pts) + "Z", f, k, s)
def g(b, x=0, y=0, k=1, a=0, ky=None): return f'<g transform="translate({f_(x)} {f_(y)}) rotate({a}) scale({k} {ky or k})">{b}</g>'
def J(*a): return "".join(a)
def dalga(x0, x1, y, h, f, n=6, alt=2000, k=3):            # üstü dalgalı dolgu (tepe, deniz, kar)
    b = (x1 - x0) / n
    return p(f"M{x0} {y}" + "".join(f"q{b/2:.1f} {-h if i % 2 == 0 else h} {b:.1f} 0" for i in range(n)) + f"V{alt}H{x0}Z", f, k)


def kirp(b, w, h, rx=0):
    _n[0] += 1; i = f"k{_n[0]}"
    return f'<clipPath id="{i}"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath><g clip-path="url(#{i})">{b}</g>'


def paneller(govdeler, w, h, sut=None, ara=24, serit=80, ken=10, rx=4):
    """Eşit paneller; her birinin altında etiket için boş beyaz şerit. (genişlik, yükseklik, gövde) döndürür."""
    sut = sut or len(govdeler); o = ""
    for i, b in enumerate(govdeler):
        x = ken + i % sut * (w + ara); y = ken + i // sut * (h + serit)
        o += g(kirp(b, w, h, rx) + r(0, 0, w, h, "none", rx, 3), x, y)
    sat = -(-len(govdeler) // sut)
    return 2 * ken + sut * w + (sut - 1) * ara, ken + sat * (h + serit) + (0 if serit else ken), o


# --- doğa ---
def bulut(x, y, k=1, f="#ffffff"): return g(p("M20 60a28 28 0 0 1 6-55a42 42 0 0 1 78-8a34 34 0 0 1 52 22a22 22 0 0 1-4 41Z", f), x, y, k)
def gunes(x, y, R=40, f="#f7cf52"): return J(*[l(x + math.cos(a) * R * 1.25, y + math.sin(a) * R * 1.25, x + math.cos(a) * R * 1.6, y + math.sin(a) * R * 1.6, "#e0a92e", 5) for a in [i * math.pi / 6 for i in range(12)]], c(x, y, R, f))
def agac(x, y, k=1, f="#6fae5c", g2="#8b6242", tur=0):
    """x,y gövdenin toprağa bastığı yer. tur 0 yuvarlak, 1 servi, 2 bulut taç, 3 çam"""
    t = p("M-11 0C-8-30-9-60-7-90H7C9-60 8-30 11 0Z", g2)
    if tur == 0: b = c(0, -130, 62, f) + p("M26-172a50 50 0 0 1 20 68", "none", 3)
    elif tur == 1: b = p("M0-270C46-190 40-60 0-50C-40-60-46-190 0-270Z", f) + p("M-10-190q8 30 0 60M12-160q-6 24 0 50", "none", 2.5)
    elif tur == 2: b = p("M-70-90a38 38 0 0 1-8-72a44 44 0 0 1 52-50a48 48 0 0 1 80 12a40 40 0 0 1 16 74a34 34 0 0 1-34 36Z", f) + p("M-26-206a34 34 0 0 1 34 22M52-184a34 34 0 0 1 22 26M-72-112a30 30 0 0 0 26 14", "none", 3)
    else: b = pg([(0, -240), (44, -165), (24, -165), (58, -105), (30, -105), (70, -40), (-70, -40), (-30, -105), (-58, -105), (-24, -165), (-44, -165)], f)
    return g(t + b, x, y, k)
def palmiye(x, y, k=1, f="#5f9d55"):
    y_ = "".join(g(p("M0 0C24-30 70-34 104 6C72-10 40-4 0 0Z", f), 0, 0, 1, a) for a in (-150, -115, -75, -35, 5, 180))
    return g(p("M-9 0C-2-60-8-120 2-180H14C8-120 12-60 13 0Z", "#a87b4f") + J(*[l(-6, -y0, 12, -y0 - 5, O, 2) for y0 in range(24, 170, 24)]) + g(y_, 8, -182) + J(c(0, -170, 8, "#b5652f", 2), c(17, -168, 8, "#b5652f", 2)), x, y, k)
def ot(x, y, k=1, f="#5f9d55"): return g(p("M-12 0Q-14-16-20-24M-4 0Q-4-20-2-32M4 0Q8-16 16-26", "none", 4, f), x, y, k)
def tas(x, y, a=20, b=12, f="#b9bdc0"): return p(f"M{x-a} {y}Q{x-a*.9} {y-b*1.5} {x-a*.1} {y-b*1.6}Q{x+a} {y-b*1.4} {x+a} {y}Z", f, 2.5)
def basak(x, y, k=1, a=0, f="#e3b341"):
    return g(l(0, 0, 0, -60, "#c4932e", 4) + J(*[g(e(9, 0, 5, 11, f, 2, "#8a6420"), 0, -58 - i * 13, 1, 24) + g(e(-9, 0, 5, 11, f, 2, "#8a6420"), 0, -58 - i * 13, 1, -24) for i in range(5)]) + e(0, -126, 5, 11, f, 2, "#8a6420") + p("M0-134v-26M-8-126l-9-24M8-126l9-24", "none", 2, "#c4932e"), x, y, k, a)
def tarla(x0, x1, y0, y1, k=.6, tohum=1, f="#e3b341", zemin="#d9a93c", adim=30):
    R = random.Random(tohum); o = r(x0 - 5, y0, x1 - x0 + 10, y1 - y0 + 400, zemin, 0, 3); y = y0 + 50
    while y < y1 + 90:
        o += J(*[basak(x + R.uniform(-6, 6), y + R.uniform(-5, 5), k, R.uniform(-7, 7), f) for x in range(int(x0), int(x1) + adim, adim)]); y += 38
    return o
def dag(x, y, w, h, f="#a3b1b8", kar=True):
    o = pg([(x - w / 2, y), (x - w * .2, y - h * .62), (x - w * .13, y - h * .58), (x, y - h), (x + w * .16, y - h * .6), (x + w * .23, y - h * .64), (x + w / 2, y)], f)
    if kar: o += pg([(x, y - h), (x + w * .106, y - h * .735), (x + w * .05, y - h * .68), (x + w * .015, y - h * .76), (x - w * .04, y - h * .69), (x - w * .083, y - h * .735)], "#ffffff")
    return o
def yagmur(x0, x1, y0, y1, n=40, t=3, f="#5b93bd"):
    R = random.Random(t); return J(*[p(f"M{a:.0f} {b:.0f}l-7 24", "none", 3.5, f) for a, b in [(R.uniform(x0, x1), R.uniform(y0, y1)) for _ in range(n)]])


# --- yapı ---
def pencere(x, y, w, h, f="#bfe0ee", s="#ffffff"): return r(x - 5, y - 5, w + 10, h + 10, s, 2) + r(x, y, w, h, f, 0, 2.5) + l(x + w / 2, y, x + w / 2, y + h, O, 2.5) + l(x, y + h / 2, x + w, y + h / 2, O, 2.5)
def kapi(x, y, w, h, f="#9a6a43", acik=False):
    if acik: return r(x, y, w, h, "#5b4637") + pg([(x, y), (x - w * .42, y + h * .07), (x - w * .42, y + h * 1.05), (x, y + h)], f) + c(x - w * .34, y + h * .57, 4, "#e6c15a", 2)
    return r(x, y, w, h, f) + r(x + w * .16, y + h * .1, w * .68, h * .33, "none", 2, 2) + r(x + w * .16, y + h * .53, w * .68, h * .36, "none", 2, 2) + c(x + w * .84, y + h * .5, 4, "#e6c15a", 2)
def cati(x, y, w, h, f="#c9573f", tas_=18):
    o = pg([(x - tas_, y), (x + w * .16, y - h), (x + w * .84, y - h), (x + w + tas_, y)], f)
    return o + J(*[l(x - tas_ + h * 0 + (w * .16 + tas_) * t, y - h * t, x + w + tas_ - (w * .16 + tas_) * t, y - h * t, "#8f3a2a", 2) for t in (.33, .66)])
def ucgen_cati(x, y, w, h, f="#c9573f", t=16): return pg([(x - t, y), (x + w / 2, y - h), (x + w + t, y)], f)
def taslar(x, y, w, h, t=1, f="#a99c86", n=9):
    R = random.Random(t); return J(*[r(x + R.uniform(.04, .82) * w, y + R.uniform(.05, .88) * h, R.uniform(.08, .14) * w, 11, "none", 4, 2, f) for _ in range(n)])
def ev(x, y, w=150, h=100, duvar="#f4e6cb", ct="#c9573f", kp="#9a6a43", tas_=False, pn=2, ck=.55):
    """x,y sol alt köşe."""
    o = r(x, y - h, w, h, duvar) + (taslar(x, y - h, w, h, int(x)) if tas_ else "") + cati(x, y - h, w, h * ck, ct)
    o += kapi(x + w * .4, y - h * .62, w * .2, h * .62, kp)
    if pn: o += pencere(x + w * .1, y - h * .7, w * .16, h * .3)
    if pn > 1: o += pencere(x + w * .74, y - h * .7, w * .16, h * .3)
    return o
def kemer(x, y, w, h, f="#8d7f6b", k=3): return p(f"M{x} {y}V{y-h+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y-h+w/2}V{y}Z", f, k)
def kubbe(x, y, a, b=None, f="#8fa9b8", alem=True): b = b or a; return p(f"M{x-a} {y}A{a} {b} 0 0 1 {x+a} {y}Z", f) + p(f"M{x} {y-b}Q{x-a*.45} {y-b*.6} {x-a*.42} {y}M{x} {y-b}Q{x+a*.45} {y-b*.6} {x+a*.42} {y}", "none", 2) + (l(x, y - b, x, y - b - a * .28, "#c79a35", 4) if alem else "")
def minare(x, y, h, w=16, f="#ece2cd"): return r(x - w / 2, y - h, w, h, f) + r(x - w * .85, y - h * .72, w * 1.7, 8, f, 1, 2.5) + pg([(x - w * .62, y - h), (x, y - h - w * 2.6), (x + w * .62, y - h)], "#8fa9b8")


# --- eşya ---
def masa(x, y, w, f="#c08b57", kal=26, alt=400, ayak=True): return (r(x + 26, y + kal, 24, alt, "#a87547") + r(x + w - 50, y + kal, 24, alt, "#a87547") if ayak else "") + r(x, y, w, kal, f, 4)
def buhar(x, y, k=1, s="#9fb0ba"): return g(p("M-22 0q-10-14 0-28t0-28M2-6q-10-14 0-28t0-28M26 0q-10-14 0-28t0-28", "none", 4, s), x, y, k)
def kase(x, y, k=1, ic="#efb53f", f="#ffffff", sr=None): return g(p("M-80 0C-76 52-44 70 0 70S76 52 80 0Z", f) + (p("M-74 22Q0 42 74 22", "none", 5, sr) if sr else "") + e(0, 0, 80, 17, f) + e(0, 1, 68, 12, ic, 2) + r(-28, 68, 56, 10, f, 3), x, y, k)
def bardak(x, y, w=60, h=110, sivi="#ffffff", dolu=.8): return p(f"M{x-w/2} {y-h}L{x-w*.38} {y}H{x+w*.38}L{x+w/2} {y-h}", "#eef6fa") + p(f"M{x-w/2+w*.12*(1-dolu)+2} {y-h*dolu}L{x-w*.38+2} {y-3}H{x+w*.38-2}L{x+w/2-w*.12*(1-dolu)-2} {y-h*dolu}Z", sivi, 1.5) + e(x, y - h, w / 2, w * .09, "none")
def cay(x, y, k=1): return g(e(0, 0, 44, 9, "#ffffff") + p("M-19-70C-24-48-10-40-10-26C-10-12-20-10-18-3H18C20-10 10-12 10-26C10-40 24-48 19-70Z", "#eef6fa") + p("M-20-60C-22-46-9-40-9-26C-9-12-18-10-16-5H16C18-10 9-12 9-26C9-40 22-46 20-60Z", "#b5482a", 1.5), x, y, k)
def caydanlik(x, y, k=1, f="#b9c4cb"):
    """çift katlı çaydanlık"""
    a = p("M-62 0C-76-40-60-80-40-88H40C60-80 76-40 62 0Z", f) + p("M60-30C92-34 86-74 108-82L114-72C100-60 108-22 62-10Z", f) + p("M-60-72C-108-74-108-14-66-14", "none", 9, O)
    b = p("M-40-92C-50-120-38-146-26-152H26C38-146 50-120 40-92Z", "#d9e1e6") + p("M38-112C60-114 58-138 74-144L79-136C70-126 74-104 40-100Z", "#d9e1e6") + p("M-38-140C-72-142-72-100-42-100", "none", 7, O) + p("M-28-152Q0-172 28-152Z", "#d9e1e6") + c(0, -168, 7, "#3c4752")
    return g(a + b, x, y, k)
def ekmek(x, y, k=1, f="#d99a4e", ic="#f0c98a"): return g(p("M-110 0C-128-30-104-74-60-80C-20-92 30-92 66-78C108-70 126-28 110 0Z", f) + J(*[p(f"M{a}-76q22 14 16 44", ic, 2.5) for a in (-62, -22, 18, 56)]), x, y, k)
def kutu(x, y, w, h, f="#cfa06a", yan=0): return r(x, y - h, w, h, f, 2) + r(x + w * .43, y - h, w * .14, h * .32, "#e9d3ab", 0, 2) + l(x, y - h * .82, x + w * .43, y - h * .82, O, 1.8) + l(x + w * .57, y - h * .82, x + w, y - h * .82, O, 1.8)
def kitaplar(x, y, w, h, t=1, yatik=True):
    R = random.Random(t); R_ = ["#c9573f", "#4f86a8", "#e3b341", "#6fae5c", "#8a6fa8", "#2f7f86", "#d98a5b", "#b8c4ca"]; o = ""; a = x; s = None
    while a < x + w - 14:
        g_ = min(R.uniform(16, 30), x + w - a); hh = h * R.uniform(.72, .96); f = R.choice([q for q in R_ if q != s]); s = f
        o += r(a, y - hh, g_, hh, f, 2, 2.5) + l(a + 4, y - hh * .8, a + g_ - 4, y - hh * .8, "#ffffff", 2.5) + l(a + 4, y - hh * .22, a + g_ - 4, y - hh * .22, "#ffffff", 2.5); a += g_
    return o
def raf(x, y, w, h, n=3, t=1, f="#b17f4d", dolu=True):
    """x,y sol üst"""
    b = h / n; o = r(x, y, w, h, f, 3) + r(x + 12, y + 10, w - 24, h - 20, "#8c623a", 0, 2.5)
    for i in range(n):
        yb = y + b * (i + 1) - (10 if i == n - 1 else 5)
        o += (kitaplar(x + 14, yb, w - 28, b - 22, t * 10 + i) if dolu else "") + r(x + 6, yb, w - 12, 10, f, 0, 2.5)
    return o
def saksi(x, y, k=1, f="#d9604a"): return g(p("M-30-38H30L22 0H-22Z", "#c67a4b") + p("M0-38C-6-60-24-70-40-68M0-38C0-66 2-80 0-92M0-38C6-60 24-70 40-64", "none", 4, "#5f9d55") + c(-40, -70, 11, f, 2.5) + c(0, -94, 12, f, 2.5) + c(40, -66, 11, f, 2.5), x, y, k)
def tel(x, y, k=1, ekran="#dff0f7", a=0): return g(r(-50, -100, 100, 200, "#2f3a44", 16) + r(-42, -84, 84, 164, ekran, 5, 2) + c(0, 90, 0.1, O), x, y, k, a)
def tabak(x, y, a=70, b=18, f="#ffffff"): return e(x, y, a, b, f) + e(x, y - 1, a * .7, b * .62, "none", 2, "#b3bec5")
def para(x, y, k=1): return g(e(0, 5, 20, 9, "#c08f25", 2.5) + e(0, 0, 20, 9, "#f0c64a", 2.5), x, y, k)
def lamba(x, y, k=1, f="#2f7f86"): return g(e(0, 0, 46, 9, f) + p("M0-4L-26-92L34-150", "none", 7, O) + c(-26, -92, 8, f) + g(p("M-16-14L-46 38H46L16-14Z", f) + e(0, 38, 46, 9, "#fdeeb0"), 40, -148, 1, -28), x, y, k)
def testi(x, y, k=1, f="#c67a4b"): return g(p("M-18-120C-22-96-54-84-54-46C-54-14-32 0 0 0S54-14 54-46C54-84 22-96 18-120Z", f) + e(0, -120, 22, 6, f) + p("M18-112C56-116 60-78 46-66", "none", 8, f), x, y, k)
def saat_(x, y, R, f="#fff"): return c(x, y, R, f)
