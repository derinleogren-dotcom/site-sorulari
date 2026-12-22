"""Kodla çizilen (SVG) ders kitabı görselleri: nesne kitaplığı + PNG basıcı.
Her nesne SVG metni döndürür. Ayakta duran nesnelerde (x, y) = TABANIN ORTASI, ölçüler piksel.
Kullanım (<set>/svg/ciz_*.py içinde):
    import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
    R = {}
    R["P08"] = (1600, 800, masa(1600, 800, 640) + beher(500, 640, su=.6))
    R["P12"] = paneller([a, b, c], 520, 620)   # yan yana ince çerçeveli paneller
    bas(__file__, R)      # ../ham/P08.png ... yazar;  argüman verilirse yalnız onları: python3 svg/ciz_1.py P08
"""
import math, os, random, sys
K = "#2f3b4a"   # ortak çizgi rengi
_n = [0]
def _id():
    _n[0] += 1; return f"g{_n[0]}"
def g(s, x=0, y=0, olcek=1, don=0, op=1):
    """Grubu taşı/ölçekle/döndür."""
    return f'<g transform="translate({x},{y}) rotate({don}) scale({olcek})" opacity="{op}">{s}</g>'
def ayna(s, x):  # x ekseninde düşey aynala
    return f'<g transform="translate({2*x},0) scale(-1,1)">{s}</g>'
def grad(c1, c2, yon="y", orta=None):
    """(tanım, 'url(#id)') döndürür. yon: 'y' yukarıdan aşağı, 'x' soldan sağa, 'r' dairesel."""
    i = _id(); st = f'<stop offset="0" stop-color="{c1}"/>' + (f'<stop offset=".5" stop-color="{orta}"/>' if orta else "") + f'<stop offset="1" stop-color="{c2}"/>'
    if yon == "r": return f'<radialGradient id="{i}" cx=".36" cy=".32" r=".75">{st}</radialGradient>', f"url(#{i})"
    x2, y2 = (0, 1) if yon == "y" else (1, 0)
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>', f"url(#{i})"
def dik(x, y, w, h, renk="#fff", r=0, c=K, k=3, op=1, ek=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{renk}" stroke="{c}" stroke-width="{k}" opacity="{op}" {ek}/>'
def el(x, y, rx, ry=None, renk="#fff", c=K, k=3, op=1, ek=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx if ry is None else ry}" fill="{renk}" stroke="{c}" stroke-width="{k}" opacity="{op}" {ek}/>'
def yol(d, renk="none", c=K, k=3, op=1, ek=""):
    return f'<path d="{d}" fill="{renk}" stroke="{c}" stroke-width="{k}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}" {ek}/>'
def cizgi(x1, y1, x2, y2, c=K, k=3, kes="", op=1):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{k}" stroke-linecap="round" stroke-dasharray="{kes}" opacity="{op}"/>'
def cokgen(p, renk="#fff", c=K, k=3, op=1):
    return f'<polygon points="{" ".join(f"{a},{b}" for a, b in p)}" fill="{renk}" stroke="{c}" stroke-width="{k}" stroke-linejoin="round" opacity="{op}"/>'
def ok(x1, y1, x2, y2, c="#c62828", k=8, kes="", uc=None):
    u = uc or k * 3.2; a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - u * .8 * math.cos(a), y2 - u * .8 * math.sin(a)
    p = [(x2, y2), (x2 - u * math.cos(a - .42), y2 - u * math.sin(a - .42)), (x2 - u * math.cos(a + .42), y2 - u * math.sin(a + .42))]
    return cizgi(x1, y1, round(bx, 1), round(by, 1), c, k, kes).replace('stroke-linecap="round"', 'stroke-linecap="butt"') + cokgen([(round(a, 1), round(b, 1)) for a, b in p], c, c, 1)
def metin(x, y, t, boy=36, renk=K, kalin=True, hiza="middle"):
    """Çizime yazı KOYMAMAK esastır; yalnız sayı/harf işareti gerekirse."""
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{boy}" font-weight="{"bold" if kalin else "normal"}" fill="{renk}" text-anchor="{hiza}">{t}</text>'
def isaret(tur, x, y, hx=None, hy=None, b=22, renk="#3b4654"):
    """Kılavuz çizgili sembol: tur = yildiz | ucgen | daire | kare | besgen | arti. (hx,hy) gösterilen nokta."""
    s = ""
    if hx is not None: s += cizgi(x, y, hx, hy, "#fff", 7) + cizgi(x, y, hx, hy, renk, 3) + el(hx, hy, 6, renk=renk, c="#fff", k=2)
    if tur == "daire": s += el(x, y, b, renk=renk, c="#fff", k=4)
    elif tur == "kare": s += dik(x - b * .9, y - b * .9, b * 1.8, b * 1.8, renk, c="#fff", k=4)
    elif tur == "arti": s += yol(f"M{x-b} {y}H{x+b}M{x} {y-b}V{y+b}", c=renk, k=12)
    else:
        n = {"ucgen": 3, "besgen": 5}.get(tur, 5); p = []
        for i in range(n * 2 if tur == "yildiz" else n):
            a = -math.pi / 2 + i * (math.pi / 5 if tur == "yildiz" else 2 * math.pi / n); r = b * 1.2 * (.45 if tur == "yildiz" and i % 2 else 1)
            p.append((round(x + r * math.cos(a), 1), round(y + r * math.sin(a), 1)))
        s += cokgen(p, renk, "#fff", 4)
    return s
def golge(x, y, rx, op=.16): return el(x, y, rx, rx * .09, "#000", "none", 0, op)

# ---- zeminler
def duvar(W, H, renk="#eef3f6"): return dik(0, 0, W, H, renk, c="none", k=0)
def masa(W, H, y, renk="#c99a6b", arka="#eef3f6"):
    """Yandan masa: y çizgisinden aşağısı tabla. renk: ahşap #c99a6b, beyaz tezgâh #e3e7ea, koyu lab #4a5560."""
    d, u = grad(renk, renk); return duvar(W, H, arka) + dik(0, y, W, H - y, renk, c="none", k=0) + dik(0, y, W, 14, "#ffffff", c="none", k=0, op=.28) + cizgi(0, y, W, y, K, 3) + cizgi(0, y + 34, W, y + 34, "#000", 2, op=.15)
def gok(W, H, y, ust="#8ec9ee", alt="#e6f4fb", yer="#8cbf6a"):
    d, u = grad(ust, alt); return d + dik(0, 0, W, y, u, c="none", k=0) + dik(0, y, W, H - y, yer, c="none", k=0) + cizgi(0, y, W, y, K, 2, op=.5)
def gunes(x, y, r=60, isin=12):
    s = "".join(cizgi(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a), x + r * 1.6 * math.cos(a), y + r * 1.6 * math.sin(a), "#f5a623", 7) for a in (i * 2 * math.pi / isin for i in range(isin)))
    d, u = grad("#ffe88a", "#fbb829", "r"); return d + s + el(x, y, r, renk=u, c="#e39a12", k=3)
def bulut(x, y, b=1, renk="#ffffff", c="#9fb4c2"):
    return g(yol("M-90 30a38 38 0 0 1 4-74a56 56 0 0 1 102-14a44 44 0 0 1 66 40a26 26 0 0 1 2 48z", renk, c, 3), x, y, b)
def yildizlar(W, H, n=60, tohum=1):
    r = random.Random(tohum); return "".join(el(r.randint(5, W - 5), r.randint(5, H - 5), r.choice([1.2, 1.6, 2.2, 3]), renk="#fff", c="none", k=0, op=r.choice([.5, .7, 1])) for _ in range(n))
def agac(x, y, h=260, renk="#5b9a4b"):
    s = h / 260; k = yol("M-14 0C-8-40-10-80-16-110H16C10-80 8-40 14 0z", "#8a6242")
    return g(k + el(0, -180, 78, 74, renk) + el(-46, -140, 48, 42, renk) + el(46, -142, 50, 44, renk) + el(0, -160, 62, 56, renk, "none", 0) + el(-20, -205, 30, 22, "#fff", "none", 0, .16), x, y, s)

# ---- cam gereçler
CAM = 'fill="#dcecf5" fill-opacity=".38"'
def _sivi(renk, op=.72): return dict(op=op)
def beher(x, y, w=180, h=220, su=.6, renk="#8fcdf0", cizgiler=True, ic=""):
    """su: 0-1 doluluk. ic: sıvının içine (camın arkasına) çizilecek SVG; mutlak koordinatlı."""
    L, T = x - w / 2, y - h; yb = y - 6 - (h - 20) * su; s = golge(x, y + 2, w * .56)
    s += f'<path d="M{L} {T+8}V{y-16}Q{L} {y} {L+16} {y}H{L+w-16}Q{L+w} {y} {L+w} {y-16}V{T+8}z" {CAM}/>'
    if su > 0: s += f'<path d="M{L+4} {yb}V{y-18}Q{L+4} {y-5} {L+18} {y-5}H{L+w-18}Q{L+w-4} {y-5} {L+w-4} {y-18}V{yb}z" fill="{renk}" opacity=".72"/>' + el(x, yb, w / 2 - 4, w * .05, renk, "#ffffff", 2, .95)
    s += ic
    s += f'<path d="M{L-10} {T}Q{L} {T+2} {L} {T+16}V{y-16}Q{L} {y} {L+16} {y}H{L+w-16}Q{L+w} {y} {L+w} {y-16}V{T+16}Q{L+w} {T+2} {L+w+6} {T}" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>' + el(x - 2, T, w / 2 + 8, w * .055, "none", K, 3)
    if cizgiler: s += "".join(cizgi(L + w - 14 - (22 if i % 2 else 36), y - 20 - (h - 60) * i / 7, L + w - 14, y - 20 - (h - 60) * i / 7, "#ffffff", 3, op=.9) for i in range(1, 7))
    return s + cizgi(L + 16, T + 30, L + 16, y - 34, "#fff", 7, op=.55)
def tup(x, y, w=46, h=230, su=.4, renk="#8fcdf0", ic="", don=0):
    """Deney tüpü; (x,y) yuvarlak dibin en altı. ic: tüpe göre yerel koordinat (dip 0,0; yukarısı eksi)."""
    r = w / 2; yb = -(h - 10) * su; q = r - 3; c = _id()
    s = f'<path d="M{-r} {-h}V{-r}A{r} {r} 0 0 0 {r} {-r}V{-h}z" {CAM}/><clipPath id="{c}"><path d="M{-q} {-h}V{-r}A{q} {q} 0 0 0 {q} {-r}V{-h}z"/></clipPath>'
    if su > 0: s += f'<g clip-path="url(#{c})">' + dik(-q, yb, 2 * q, -yb, renk, c="none", k=0, op=.8) + el(0, yb, q, q * .2, renk, "#fff", 1.5) + '</g>'
    s += ic + f'<path d="M{-r} {-h}V{-r}A{r} {r} 0 0 0 {r} {-r}V{-h}" fill="none" stroke="{K}" stroke-width="3.5"/>' + dik(-r - 5, -h - 7, w + 10, 9, "#eaf3f8", 4) + cizgi(-r + 9, -h + 22, -r + 9, -r - 4, "#fff", 5, op=.6)
    return g(s, x, y, 1, don)
def tupluk(x, y, n=3, ara=90, h=120, renk="#c08a57", on=""):
    """Ahşap tüplük: önce çağır, tüpleri (x+(i-(n-1)/2)*ara, y-16) tabanına koy, sonra tupluk_on() ekle."""
    w = n * ara + 30; return golge(x, y + 3, w * .52) + dik(x - w / 2, y - h, 16, h, renk) + dik(x + w / 2 - 16, y - h, 16, h, renk) + dik(x - w / 2 - 10, y - 16, w + 20, 16, renk, 3)
def tupluk_on(x, y, n=3, ara=90, h=120, renk="#d3a070"):
    w = n * ara + 30; return dik(x - w / 2 - 4, y - h - 4, w + 8, 24, renk, 4)
def erlen(x, y, w=190, h=230, su=.4, renk="#8fcdf0", ic="", bogaz=54):  # ic yerel (taban 0,0)
    b = bogaz / 2; L = w / 2; t = -h * .68; f = lambda yy: b + (L - 8 - b) * (1 - (-yy) / (h * .68)) if yy > t else b
    yb = -h * .68 * su; s = golge(0, 2, L * 1.05) + f'<path d="M{-b} {-h}V{t}L{-L} -18Q{-L-2} 0 {-L+18} 0H{L-18}Q{L+2} 0 {L} -18L{b} {t}V{-h}z" {CAM}/>'
    if su > 0: s += f'<path d="M{-f(yb)+3} {yb}L{-L+5} -18Q{-L+4} -5 {-L+20} -5H{L-20}Q{L-4} -5 {L-5} -18L{f(yb)-3} {yb}z" fill="{renk}" opacity=".75"/>' + el(0, yb, f(yb) - 3, f(yb) * .1, renk, "#fff", 2)
    s += ic + f'<path d="M{-b} {-h}V{t}L{-L} -18Q{-L-2} 0 {-L+18} 0H{L-18}Q{L+2} 0 {L} -18L{b} {t}V{-h}" fill="none" stroke="{K}" stroke-width="4"/>' + dik(-b - 6, -h - 8, bogaz + 12, 10, "#eaf3f8", 5)
    return g(s, x, y)
def mezur(x, y, w=64, h=300, su=.5, renk="#8fcdf0"):
    s = golge(x, y + 2, w) + dik(x - w * .85, y - 14, w * 1.7, 14, "#dfe9ef", 4) + f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h-14}" {CAM}/>'
    yb = y - 16 - (h - 40) * su; s += dik(x - w / 2 + 3, yb, w - 6, y - 16 - yb, renk, c="none", k=0, op=.75) + el(x, yb, w / 2 - 3, 5, renk, "#fff", 2)
    s += yol(f"M{x-w/2} {y-h}V{y-14}H{x+w/2}V{y-h}", k=3.5) + yol(f"M{x-w/2} {y-h}q-10-6-12-12H{x+w/2}V{y-h}", "#eaf3f8")
    return s + "".join(cizgi(x + w / 2 - (26 if i % 5 == 0 else 14), y - 24 - (h - 50) * i / 20, x + w / 2 - 3, y - 24 - (h - 50) * i / 20, K, 2) for i in range(21))
def petri(x, y, r=90, renk="#f3e2b0", ic=""):  # üstten
    return el(x + 5, y + 8, r, renk="#000", c="none", k=0, op=.14) + el(x, y, r, renk="#e9f2f7", k=4) + el(x, y, r * .9, renk=renk, c="#a9b8c2", k=2) + ic + yol(f"M{x-r*.7} {y-r*.42}A{r*.82} {r*.82} 0 0 1 {x-r*.2} {y-r*.8}", c="#fff", k=6, op=.8)
def bardak(x, y, w=130, h=190, su=.7, renk="#8fcdf0", ic="", dar=.82):
    """Düz su bardağı (altı biraz dar)."""
    a, b = w / 2, w / 2 * dar; e = lambda t: b + (a - b) * t; yb = -12 - (h - 24) * su
    s = golge(0, 2, w * .55) + f'<path d="M{-a} {-h}L{-b} 0H{b}L{a} {-h}z" {CAM}/>'
    if su > 0: s += f'<path d="M{-e(-yb/h)+4} {yb}L{-b+4} -10H{b-4}L{e(-yb/h)-4} {yb}z" fill="{renk}" opacity=".75"/>' + el(0, yb, e(-yb / h) - 4, w * .055, renk, "#fff", 2)
    s += ic + yol(f"M{-a} {-h}L{-b} 0H{b}L{a} {-h}", k=4) + el(0, -h, a, w * .06, "none", K, 3) + cizgi(-a + 16, -h + 24, -b + 12, -24, "#fff", 6, op=.6)
    return g(s, x, y)
def kavanoz(x, y, w=170, h=230, su=.6, renk="#8fcdf0", kapak="#c0563f", ic=""):
    L = x - w / 2; T = y - h; yb = y - 8 - (h - 60) * su
    s = golge(x, y + 2, w * .55) + f'<rect x="{L}" y="{T+30}" width="{w}" height="{h-30}" rx="22" {CAM}/>'
    if su > 0: s += f'<path d="M{L+4} {yb}V{y-24}Q{L+4} {y-5} {L+24} {y-5}H{L+w-24}Q{L+w-4} {y-5} {L+w-4} {y-24}V{yb}z" fill="{renk}" opacity=".75"/>' + el(x, yb, w / 2 - 4, 7, renk, "#fff", 2)
    s += ic + dik(L, T + 30, w, h - 30, "none", 22, k=4) + cizgi(L + 18, T + 62, L + 18, y - 40, "#fff", 7, op=.6)
    return s + (dik(L + 12, T, w - 24, 34, kapak, 6) + cizgi(L + 22, T + 22, L + w - 22, T + 22, "#000", 2, op=.25) if kapak else el(x, T + 30, w / 2 - 12, 8, "#eaf3f8"))
def sise(x, y, w=90, h=250, su=.7, renk="#8fcdf0", kapak="#2f78b7", cam="#dcecf5", etiket=None):
    a = w / 2; b = w * .19; om = h * .28; p = f"M{-b} {-h}V{-h+om*.4}C{-b} {-h+om*.75} {-a} {-h+om*.7} {-a} {-h+om+14}V-12Q{-a} 0 {-a+12} 0H{a-12}Q{a} 0 {a} -12V{-h+om+14}C{a} {-h+om*.7} {b} {-h+om*.75} {b} {-h+om*.4}V{-h}z"
    i = _id(); s = golge(0, 2, w * .6) + f'<path d="{p}" fill="{cam}" fill-opacity=".5"/><clipPath id="{i}"><path d="{p}"/></clipPath>'
    if su > 0: s += f'<g clip-path="url(#{i})">' + dik(-a, -h * su, w, h * su, renk, c="none", k=0, op=.75) + cizgi(-a, -h * su, a, -h * su, "#fff", 3) + '</g>'
    if etiket: s += dik(-a, -h * .5, w, h * .26, etiket, c=K, k=2)
    return g(s + yol(p, k=3.5) + cizgi(-a + 13, -h + om + 26, -a + 13, -26, "#fff", 6, op=.6) + (dik(-b - 5, -h - 16, 2 * b + 10, 22, kapak, 4) if kapak else ""), x, y)
def huni(x, y, w=130, h=150, ic=""):  # (x,y) borunun ucu
    a = w / 2; return g(f'<path d="M{-a} {-h}L-9 {-h*.45}V-8L9 0V{-h*.45}L{a} {-h}z" {CAM} stroke="{K}" stroke-width="3.5"/>' + ic + el(0, -h, a, 9, "#eef6fa"), x, y)
def termometre(x, y, h=300, dolu=.5, renk="#d63a2f", don=0, cizgiler=True):
    """(x,y) haznenin en altı."""
    s = dik(-9, -h, 18, h - 14, "#f7fbfd", 9, k=3) + dik(-3, -14 - (h - 50) * dolu, 6, (h - 50) * dolu, renk, c="none", k=0) + el(0, -13, 13, 14, renk, K, 3) + el(-4, -17, 3, 4, "#fff", "none", 0, .7)
    if cizgiler: s += "".join(cizgi(9, -34 - (h - 70) * i / 20, 9 - (9 if i % 5 == 0 else 5), -34 - (h - 70) * i / 20, K, 1.6) for i in range(21))
    return g(s, x, y, 1, don)

# ---- ısıtma, tutma, ölçme
def alev(x, y, h=80, mavi=True):
    a, b = ("#3f8fe0", "#c9ecff") if mavi else ("#f28a1d", "#ffe27a"); w = h * .36
    return g(yol(f"M0 {-h}C{w*.5} {-h*.6} {w} {-h*.45} {w*.8} {-h*.2}Q{w*.5} 0 0 0Q{-w*.5} 0 {-w*.8} {-h*.2}C{-w} {-h*.45} {-w*.4} {-h*.6} 0 {-h}z", a, "none", 0, .9) + yol(f"M0 {-h*.6}C{w*.3} {-h*.35} {w*.45} {-h*.2} {w*.3} {-h*.08}Q0 0 {-w*.3} {-h*.08}C{-w*.45} {-h*.2} {-w*.3} {-h*.35} 0 {-h*.6}z", b, "none", 0), x, y)
def ispirto(x, y, yanik=True, b=1):
    return g(golge(0, 2, 60) + yol("M-52-6Q-58-62-18-66V-78H18V-66Q58-62 52-6Q50 0 42 0H-42Q-50 0-52-6z", "#dcecf5") + yol("M-49-10Q-52-36-44-44H44Q52-36 49-10Q48-4 42-4H-42Q-48-4-49-10z", "#a7c7ee", "none", 0, .9) + dik(-20, -88, 40, 12, "#8b98a4", 3) + dik(-5, -98, 10, 12, "#f3ead6", 2, k=2) + (alev(0, -94, 70) if yanik else ""), x, y, b)
def sacayak(x, y, w=200, h=170, tel=True):
    a = w / 2; return cizgi(x - a * .8, y - h, x - a, y, "#56616c", 9) + cizgi(x + a * .8, y - h, x + a, y, "#56616c", 9) + cizgi(x, y - h, x + a * .1, y - 14, "#7b8791", 7) + dik(x - a * .92, y - h - 8, a * 1.84, 10, "#56616c", 3) + (dik(x - a * .86, y - h - 16, a * 1.72, 8, "#b9c2c9", 2, k=2) if tel else "")
def isitici(x, y, w=230, h=70, dugme=.5, acik=True):  # elektrikli ocak; tabla üstü y-h
    a = w / 2; an = -2.3 + dugme * 4.6; return golge(x, y + 2, a) + dik(x - a, y - h + 16, w, h - 16, "#e9edf0", 9) + dik(x - a * .86, y - h, w * .86, 17, "#d9583c" if acik else "#5b6670", 4) + el(x, y - (h - 16) / 2, 17, renk="#4a5560") + cizgi(x, y - (h - 16) / 2, x + 13 * math.sin(an), y - (h - 16) / 2 - 13 * math.cos(an), "#fff", 4) + el(x + a * .72, y - (h - 16) / 2, 6, renk="#e53935" if acik else "#8a949c", k=2)
def statif(x, y, h=420, kol=140, ky=300, yon=1):
    """Destek çubuğu; kıskaç ucu (x+yon*kol, y-ky)."""
    e = x + yon * kol; return golge(x + yon * 30, y + 2, 95) + dik(min(x - yon * 25, x + yon * 125), y - 18, 150, 18, "#4a5560", 5) + dik(x - 6, y - h, 12, h - 18, "#aab4bc", 3) + dik(min(x, e), y - ky - 5, kol, 10, "#8b98a4", 3) + dik(x - 13, y - ky - 13, 26, 26, "#4a5560", 4) + dik(e - 14, y - ky - 16, 28, 32, "#6b7782", 6)
def terazi(x, y, w=230, h=62, goster=""):  # elektronik; tepsi üstü y-h
    a = w / 2; return golge(x, y + 2, a) + yol(f"M{x-a} {y}L{x-a*.88} {y-h+14}H{x+a*.88}L{x+a} {y}z", "#e9edf0") + dik(x - a * .8, y - h, w * .8, 14, "#c6cfd6", 5) + dik(x - 48, y - h * .58, 96, 27, "#26323d", 4) + (metin(x, y - h * .58 + 21, goster, 21, "#8ef0b0") if goster else "")
def esitkol(x, y, h=300, kol=210, egim=0, sol="", sag="", renk="#c79a3c"):
    """Eşit kollu terazi. egim>0: SAĞ kefe aşağı (derece). sol/sag: kefeye konacak SVG (kefe tabanı 0,0)."""
    a = math.radians(egim); s = golge(x, y + 3, 110) + yol(f"M{x-90} {y}Q{x-80} {y-24} {x-14} {y-28}H{x+14}Q{x+80} {y-24} {x+90} {y}z", renk) + dik(x - 9, y - h, 18, h - 26, renk, 3)
    for yon, ic in ((-1, sol), (1, sag)):
        ex, ey = x + yon * kol * math.cos(a), y - h + yon * kol * math.sin(a); py = ey + 150
        s += cizgi(ex, ey, ex - 72, py, K, 2.5) + cizgi(ex, ey, ex + 72, py, K, 2.5) + g(ic, ex, py) + yol(f"M{ex-82} {py}Q{ex} {py+44} {ex+82} {py}z", "#d9b25a")
    return s + g(dik(-kol - 8, -8, 2 * kol + 16, 16, renk, 7), x, y - h, 1, egim) + el(x, y - h, 14, renk="#8f6a1f")
def yay(x, y1, y2, w=44, n=9, k=5, c="#7b8791"):
    """Düşey sarmal yay (y1 üst, y2 alt)."""
    h = (y2 - y1 - 24) / n; d = f"M{x} {y1}V{y1+12}"
    for i in range(n): d += f"C{x+w*.75} {y1+12+h*(i+.05)} {x+w*.75} {y1+12+h*(i+.45)} {x} {y1+12+h*(i+.5)}S{x-w*.75} {y1+12+h*(i+.95)} {x} {y1+12+h*(i+1)}"
    return yol(d + f"V{y2}", c=K, k=k + 3) + yol(d + f"V{y2}", c=c, k=k)
def dinamometre(x, y, h=300, uzama=.35, w=54, renk="#f1c40f", don=0):
    """(x,y) üst halka; gövde camdan, çengel uzama ile iner. Döndürülünce yatay kullanılır."""
    u = 40 + (h - 130) * uzama; s = el(0, 12, 12, renk="none", k=5) + cizgi(0, h - 40, 0, 26 + h - 66 + u, "#7b8791", 7)
    s += dik(-w / 2, 26, w, h - 66, "#f4f9fc", 8, k=4) + yay(0, 28, 60 + u, w * .62, 8, 3) + dik(-w / 2 + 5, 60 + u, w - 10, 8, "#d63a2f", 2, k=2) + "".join(cizgi(w / 2 - (20 if i % 5 == 0 else 11), 70 + (h - 130) * i / 20, w / 2 - 3, 70 + (h - 130) * i / 20, K, 2) for i in range(21))
    yy = h - 40 + u; return g(s + dik(-w / 2 - 3, 22, w + 6, 16, renk, 4) + yol(f"M0 {yy}v10a13 13 0 1 1-13 13", c="#56616c", k=6), x, y, 1, don)
def mum(x, y, w=34, h=100, yanik=True, renk="#fbf4e2"):
    return golge(x, y + 2, w) + dik(x - w / 2, y - h, w, h, renk, 4) + yol(f"M{x-w/2+4} {y-h+2}q3 26 8 26t6-22", "#fff", "none", 0, .8) + cizgi(x, y - h, x, y - h - 14, "#3a3a3a", 4) + (alev(x, y - h - 6, 58, False) if yanik else "")
def ampul(x, y, r=46, yanik=True, duy=True):
    """(x,y) duyun alt ucu."""
    c = "#ffe36b" if yanik else "#eef4f8"; hal = el(0, -r * 1.95, r * 1.9, renk="#ffe36b", c="none", k=0, op=.28) if yanik else ""
    s = hal + yol(f"M{-r*.42} {-r*.75}C{-r*.45} {-r*1.15} {-r} {-r*1.3} {-r} {-r*1.95}A{r} {r} 0 1 1 {r} {-r*1.95}C{r} {-r*1.3} {r*.45} {-r*1.15} {r*.42} {-r*.75}z", c) + yol(f"M{-r*.2} {-r*.8}L{-r*.3} {-r*1.7}l{r*.15} {r*.18}l{r*.15}-{r*.2}l{r*.15} {r*.2}l{r*.15}-{r*.18}L{r*.2} {-r*.8}", c="#c77700" if yanik else "#6b7782", k=3)
    return g(s + dik(-r * .44, -r * .8, r * .88, r * .62, "#aab4bc", 4) + cizgi(-r * .44, -r * .6, r * .44, -r * .55, K, 2) + cizgi(-r * .44, -r * .4, r * .44, -r * .35, K, 2) + (dik(-r * .22, -r * .2, r * .44, r * .2, "#4a5560", 3)), x, y)
def pil(x, y, w=150, h=52, yon=1):  # yatay, + ucu sağda (yon=1)
    s = dik(-w / 2, -h, w * .7, h, "#3b4654", 6) + dik(w * .2, -h, w * .3, h, "#e08a2c", 6) + dik(w / 2, -h * .68, 10, h * .36, "#aab4bc", 2); return g(s, x, y) if yon == 1 else ayna(g(s, x, y), x)
def kablo(p, renk="#c62828", k=7):
    """p: nokta listesi; yumuşak eğri."""
    d = f"M{p[0][0]} {p[0][1]}"
    for (a, b), (c, e) in zip(p, p[1:]): m = (a + c) / 2; d += f"C{m} {b} {m} {e} {c} {e}"
    return yol(d, c=K, k=k + 4) + yol(d, c=renk, k=k)
def lup(x, y, r=70, don=0, ic=""): return g(dik(-12, r + 4, 24, r * 1.5, "#8a5a36", 10) + el(0, 0, r, renk="#e3f1f8", k=9, c="#4a5560") + ic + yol(f"M{-r*.6} {-r*.3}A{r*.7} {r*.7} 0 0 1 {-r*.1} {-r*.66}", c="#fff", k=7), x, y, 1, don)
def mikroskop_alani(x, y, r=200, ic="", zemin="#fbf7ea"):
    i = _id(); return f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{i})">' + el(x, y, r, renk=zemin, c="none", k=0) + ic + '</g>' + el(x, y, r, renk="none", c="#1f2933", k=12)
def cetvel(x, y, w=500, h=54, bol=20, renk="#f3d27a", don=0, sayi=False):  # (x,y) sol üst
    return g(dik(0, 0, w, h, renk, 4) + "".join(cizgi(14 + (w - 28) * i / bol, 0, 14 + (w - 28) * i / bol, h * (.5 if i % 5 == 0 else .3), K, 2) for i in range(bol + 1)) + ("".join(metin(14 + (w - 28) * i / bol, h * .88, i, 17) for i in range(0, bol + 1, 5)) if sayi else ""), x, y, 1, don)
def kure(x, y, r=60, renk="#c9d2d9", koyu=None):
    d, u = grad("#ffffff", koyu or renk, "r", renk); return d + el(x, y, r, renk=u)
def takoz(x, y, w=140, h=90, renk="#d3a070"):
    return golge(x, y + 2, w * .55) + dik(x - w / 2, y - h, w, h, renk, 3) + yol(f"M{x-w*.4} {y-h*.3}q{w*.2}-10 {w*.4} 0t{w*.38}-2M{x-w*.42} {y-h*.62}q{w*.25} 10 {w*.45} 0t{w*.36} 4", c="#a87846", k=2)
def saksi(x, y, w=130, h=110, renk="#c96f4a", toprak=True):
    a = w / 2; return golge(x, y + 2, a * .9) + yol(f"M{x-a*.86} {y-h+20}L{x-a*.62} {y}H{x+a*.62}L{x+a*.86} {y-h+20}z", renk) + (el(x, y - h, a * .88, 9, "#5d4433", "none", 0) if toprak else "") + dik(x - a, y - h, w, 24, renk, 4)
def yaprak(x, y, b=60, don=0, renk="#5fa653"):  # (x,y) sapın dibi, yukarı doğru
    return g(yol(f"M0 0C{b*.55} {-b*.25} {b*.45} {-b*.8} 0 {-b}C{-b*.45} {-b*.8} {-b*.55} {-b*.25} 0 0z", renk, "#35683a", 2.5) + yol(f"M0 0V{-b*.82}M0 {-b*.3}L{b*.2} {-b*.46}M0 {-b*.3}L{-b*.2} {-b*.46}M0 {-b*.52}L{b*.17} {-b*.66}M0 {-b*.52}L{-b*.17} {-b*.66}", c="#35683a", k=1.8), x, y, 1, don)
def fide(x, y, h=150, cift=3, renk="#5fa653", yb=46, tohum=1):
    r = random.Random(tohum); s = yol(f"M{x} {y}Q{x+r.uniform(-8,8):.0f} {y-h/2} {x} {y-h}", c="#35683a", k=8) + yol(f"M{x} {y}Q{x} {y-h/2} {x} {y-h}", c=renk, k=4)
    for i in range(cift):
        yy = y - h * (i + 1) / (cift + .4); s += yaprak(x, yy, yb * (1.1 - .12 * i), 62 + r.randint(-9, 9), renk) + yaprak(x, yy - 6, yb * (1.1 - .12 * i), -62 + r.randint(-9, 9), renk)
    return s + yaprak(x, y - h + 4, yb * .75, r.randint(-14, 14), renk)
def buz(x, y, b=46, don=0): return g(dik(-b / 2, -b / 2, b, b, "#d8f0fb", 7, c="#6fa9c9", k=3) + yol(f"M{-b*.3} {b*.1}L{b*.05} {-b*.3}M{-b*.1} {b*.25}L{b*.12} {b*.02}", c="#fff", k=4), x, y, 1, don)
def kabarcik(x0, y0, x1, y1, n=14, tohum=1, r=(3, 8), c="#ffffff"):
    q = random.Random(tohum); return "".join(el(round(q.uniform(x0, x1)), round(q.uniform(y0, y1)), round(q.uniform(*r), 1), renk="#fff", c=c, k=1.5, op=.75) for _ in range(n))
def buhar(x, y, h=90, n=3, ara=34, c="#b8c6d0"):
    return "".join(yol(f"M{x+(i-(n-1)/2)*ara} {y}q-16-{h*.25} 0-{h*.5}t0-{h*.5}", c=c, k=6, op=.75) for i in range(n))

# ---- birleştirme ve baskı
def paneller(L, w, h, ara=16, zemin=None, satir=1, k=3):
    """L: her biri kendi (0,0)-(w,h) alanında çizilmiş SVG'ler. (W, H, svg) döndürür."""
    n = math.ceil(len(L) / satir); s = ""
    for i, a in enumerate(L):
        x, y = 4 + (i % n) * (w + ara), 4 + (i // n) * (h + ara); c = _id()
        s += f'<g transform="translate({x},{y})"><clipPath id="{c}"><rect width="{w}" height="{h}"/></clipPath><g clip-path="url(#{c})">' + dik(0, 0, w, h, zemin or "#ffffff", c="none", k=0) + a + f'</g><rect width="{w}" height="{h}" fill="none" stroke="#9aa6b0" stroke-width="{k}"/></g>'
    return n * w + (n - 1) * ara + 8, satir * h + (satir - 1) * ara + 8, s
_JS = """const {chromium}=require('playwright');let s='';process.stdin.on('data',d=>s+=d).on('end',async()=>{
const b=await chromium.launch(),p=await b.newPage();for(const j of JSON.parse(s)){await p.setViewportSize({width:j.W,height:j.H});await p.setContent(j.h);await p.screenshot({path:j.p})}await b.close()})"""
def bas(dosya, R):
    import json, subprocess
    sec = sys.argv[1:] or list(R); cik = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(dosya))), "ham"); os.makedirs(cik, exist_ok=True)
    J = [dict(W=int(R[a][0]), H=int(R[a][1]), p=os.path.join(cik, a + ".png"), h=f'<body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{R[a][0]}" height="{R[a][1]}" viewBox="0 0 {R[a][0]} {R[a][1]}">{R[a][2]}</svg>') for a in sec]
    subprocess.run(["node", "-e", _JS], input=json.dumps(J), text=True, check=True); print("basıldı:", *sec)
