"""Bu kazanım kümesinin ortak ek nesneleri (üstten görünüş, tüylü tel, yün, kâse vb.)."""
import sys, math, random
sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
from svciz import _id
def egri(p, kapali=False):
    """Noktalardan geçen yumuşak eğri (Catmull-Rom) -> path d."""
    n = len(p); d = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for i in range(n if kapali else n - 1):
        a = p[(i - 1) % n] if kapali or i else p[0]; b, c = p[i], p[(i + 1) % n]; e = p[(i + 2) % n] if kapali or i + 2 < n else p[-1]
        d += f"C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}"
    return d
def ahsap_ust(W, H, renk="#d9b48a", tahta=5, tohum=1):
    """Üstten ahşap masa: tahta aralıkları ve damarlar."""
    r = random.Random(tohum); s = dik(0, 0, W, H, renk, c="none", k=0); b = H / tahta
    for i in range(tahta):
        if i % 2: s += dik(0, i * b, W, b, "#000", c="none", k=0, op=.035)
        for _ in range(4):
            y = i * b + r.uniform(.15, .85) * b; x = r.uniform(0, W * .8); w = r.uniform(180, 520); s += yol(f"M{x:.0f} {y:.0f}q{w/4:.0f} {r.uniform(-9,9):.0f} {w/2:.0f} 0t{w/2:.0f} 0", c="#8a5f38", k=2, op=.28)
        if i: s += cizgi(0, i * b, W, i * b, "#8a5f38", 2.5, op=.45)
    return s
def ust(W, H, renk="#f1f4f6", nokta=None, tohum=3):  # düz üstten masa
    r = random.Random(tohum); s = dik(0, 0, W, H, renk, c="none", k=0)
    if nokta: s += "".join(el(r.randint(0, W), r.randint(0, H), r.uniform(1, 2.6), renk=nokta, c="none", k=0, op=.5) for _ in range(W * H // 9000))
    return s
def serp(n, r, ara, tohum=1, oran=1):
    """Çember (elips) içine birbirine çok yaklaşmayan n nokta."""
    q = random.Random(tohum); L = []; a = ara
    for t in range(40000):
        if len(L) == n: break
        if t % 800 == 799: a *= .95
        u = q.uniform(0, 2 * math.pi); m = r * math.sqrt(q.random()); x, y = m * math.cos(u), m * math.sin(u)
        if all((x - i) ** 2 + (y - j) ** 2 > a * a for i, j in L): L.append((x, y))
    return [(x, y * oran) for x, y in L]
def kase_ust(x, y, r, renk="#eaf0f4", ic="", icr=None):
    return el(x + 7, y + 12, r, renk="#000", c="none", k=0, op=.16) + el(x, y, r, renk=renk, k=4) + el(x, y, r * .86, renk=icr or renk, c=K, k=2) + el(x, y, r * .86, renk="#000", c="none", k=0, op=.07) + ic + yol(f"M{x-r*.8:.0f} {y-r*.45:.0f}A{r*.93} {r*.93} 0 0 1 {x-r*.35:.0f} {y-r*.85:.0f}", c="#fff", k=5, op=.8)
def kase(x, y, w, h, renk="#dfe9f2", ic="", cam=False):
    """Hafif üstten kâse: (x,y) taban ortası; ic ağzın üstüne çizilir (ön duvar içeriği örter)."""
    a = w / 2; e = w * .13; T = y - h; f = .45 if cam else 1
    s = golge(x, y + 2, a * .8) + el(x, T, a, e, renk, K, 3.5, 1) + el(x, T, a * .92, e * .84, "#000", "none", 0, .08) + ic
    s += f'<path d="M{x-a} {T}A{a} {e} 0 0 0 {x+a} {T}C{x+a} {y-h*.35} {x+a*.6} {y} {x+a*.45} {y}H{x-a*.45}C{x-a*.6} {y} {x-a} {y-h*.35} {x-a} {T}z" fill="{renk}" fill-opacity="{f}" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>'
    return s + yol(f"M{x-a*.82} {T+e+h*.12}Q{x-a*.74} {y-h*.3} {x-a*.5} {y-h*.12}", c="#fff", k=6, op=.65)
def boncuk(x, y, r, renk, delik=True, c=K):
    return el(round(x, 1), round(y, 1), r, renk=renk, c=c, k=2.5) + (el(round(x + r * .12, 1), round(y + r * .15, 1), r * .27, renk="#2b2b3a", c="none", k=0, op=.55) if delik else "") + el(round(x - r * .38, 1), round(y - r * .4, 1), r * .24, r * .18, "#fff", "none", 0, .85)
def besgen(x, y, r, renk="#f08c2e", don=0, delik=True):
    p = [(round(x + r * math.cos(-math.pi / 2 + don + i * 2 * math.pi / 5), 1), round(y + r * math.sin(-math.pi / 2 + don + i * 2 * math.pi / 5), 1)) for i in range(5)]
    return cokgen(p, renk, K, 2.5) + (el(round(x, 1), round(y + r * .08, 1), r * .24, renk="#5b3410", c="none", k=0, op=.6) if delik else "") + el(round(x - r * .32, 1), round(y - r * .32, 1), r * .2, r * .14, "#fff", "none", 0, .8)
def tuylu(d, renk="#ffffff", koyu="#a9b4bd", k=15):
    """Tüylü tel (şönil)."""
    return f'<path d="{d}" fill="none" stroke="{koyu}" stroke-width="{k+7}" stroke-dasharray="2.2 3.6"/>' + yol(d, c=koyu, k=k + 2) + yol(d, c=renk, k=k - 1) + f'<path d="{d}" fill="none" stroke="{koyu}" stroke-width="{k-2}" stroke-dasharray="1.6 6.5" opacity=".55"/>'
def yun(d, renk="#3f86c9", k=16, koyu="#1f4f80", acik="#8cbfec"):
    """Bükümlü yün iplik."""
    return yol(d, c=koyu, k=k + 5) + yol(d, c=renk, k=k) + f'<path d="{d}" fill="none" stroke="{koyu}" stroke-width="{k*.72}" stroke-dasharray="{k*.13:.1f} {k*.55:.1f}" opacity=".5"/>' + f'<path d="{d}" fill="none" stroke="{acik}" stroke-width="{k*.36}" stroke-dasharray="{k*.3:.1f} {k*.38:.1f}" stroke-dashoffset="{k*.35:.1f}" opacity=".75"/>'
def pipet_parca(x, y, b, renk, don=0, k=20):
    return g(dik(-b / 2, -k / 2, b, k, renk, 5, k=2.5) + el(b / 2 - 2, 0, 5, k / 2, "#fff", K, 2, .9) + cizgi(-b / 2 + 7, -k * .22, b / 2 - 12, -k * .22, "#fff", 3, op=.65), round(x, 1), round(y, 1), 1, round(don))
def cilek(x, y, b=1, don=0):
    d, u = grad("#f4574a", "#c71f2d", "r", "#e2323a")
    t = "".join(yol(f"M{a} {c}q3 5 0 8q-4-3 0-8z", "#ffe08a", "#8d1a22", 1) for a, c in [(-30, -78), (-8, -72), (16, -76), (36, -72), (-38, -56), (-18, -50), (5, -48), (28, -50), (-24, -30), (-2, -24), (18, -30), (-8, -8)])
    return g(d + yol("M0 8C-26 0-58-40-54-78C-50-102-20-104 0-94C20-104 50-102 54-78C58-40 26 0 0 8z", u) + t + yol("M-44-74C-44-88-30-92-20-92", c="#fff", k=5, op=.6) + yol("M0-96C-12-84-30-82-42-88C-32-98-22-102-12-102C-20-108-26-114-26-120C-14-120-6-112 0-104C6-114 16-120 28-120C26-112 20-106 12-102C24-102 34-98 44-88C30-80 12-84 0-96z", "#5fa653", "#2f5f33", 3) + yol("M0-102Q2-116 10-126", c="#2f5f33", k=7), x, y, b, don)
def pamuk(x, y, w, h, n=16, tohum=1, op=1):
    """Beyaz, bulutumsu iplik yığını (DNA)."""
    q = random.Random(tohum); s = ""
    for i in range(n):
        a, b = q.uniform(-.38, .38) * w, q.uniform(-.34, .34) * h; s += el(round(x + a), round(y + b), round(w * q.uniform(.12, .2)), round(h * q.uniform(.16, .28)), "#ffffff", "none", 0, .8 * op)
    for i in range(int(n * 1.5)):
        a, b = q.uniform(-.42, .1) * w, q.uniform(-.42, .42) * h; p = [(x + a, y + b)]
        for _ in range(4): p.append((min(x + w * .48, p[-1][0] + q.uniform(.04, .17) * w), max(y - h * .5, min(y + h * .5, p[-1][1] + q.uniform(-.28, .28) * h))))
        s += yol(egri(p), c="#7e9db3" if i % 2 else "#ffffff", k=2.2 if i % 2 else 5, op=.85 * op)
    return s
def iki_kat(x, y, w, h, alt, ust="#d3e9f6", oran=.44, ust_oran=.82, dna="", bosluk=False):
    """Altta renkli karışım, üstte alkol bulunan büyük tüp. dna: sınır (0,0) olacak biçimde SVG."""
    r = w / 2; q = r - 4; c = _id(); s1 = -h * oran; s2 = -h * ust_oran
    s = f'<path d="M{-r} {-h}V{-r}A{r} {r} 0 0 0 {r} {-r}V{-h}z" {CAM}/><clipPath id="{c}"><path d="M{-q} {-h}V{-r}A{q} {q} 0 0 0 {q} {-r}V{-h}z"/></clipPath><g clip-path="url(#{c})">'
    s += dik(-q, s2, 2 * q, s1 - s2, ust, c="none", k=0, op=.95) + dik(-q, s1, 2 * q, -s1, alt, c="none", k=0) + el(0, s1, q, q * .16, alt, "#ffffff", 2) + el(0, s1, q, q * .16, "#fff", "none", 0, .18) + el(0, s2, q, q * .16, "#eaf6fc", "#8fb3c9", 2) + g(dna, 0, s1) + '</g>'
    return g(s + yol(f"M{-r} {-h}V{-r}A{r} {r} 0 0 0 {r} {-r}V{-h}", k=4.5) + dik(-r - 8, -h - 8, w + 16, 14, "#eaf3f8", 6, k=3.5) + cizgi(-r + 17, -h + 30, -r + 17, -r, "#fff", 8, op=.55), x, y)
def alkol(x, y, w=110, h=230, renk="#2f78b7"):
    """Etiketinde yalnız damla simgesi bulunan cam alkol şişesi."""
    return sise(x, y, w, h, .66, "#d6ecf8", renk, etiket="#ffffff") + yol(f"M{x} {y-h*.47}c{w*.1} {h*.07} {w*.13} {h*.09} {w*.13} {h*.125}a{w*.13} {w*.13} 0 0 1-{w*.26} 0c0-{h*.035} {w*.03}-{h*.055} {w*.13}-{h*.125}z", renk, K, 2)
def rulo_bant(x, y, r, renk="#e9d9a8", don=0):
    return g(el(6, 10, r, renk="#000", c="none", k=0, op=.16) + yol(f"M{r*.55} {r*.8}L{r*1.75} {r*.98}l{-r*.1} {r*.14}l{r*.05} {r*.18}L{r*.05} {r}", renk, K, 3, .95) + el(0, 0, r, renk=renk, k=4) + "".join(el(0, 0, r * t, renk="none", c="#a98f55", k=1.5, op=.7) for t in (.92, .84, .76)) + el(0, 0, r * .66, renk="#7aa6c8", k=3) + el(0, 0, r * .52, renk="#f7f3ea", k=3), x, y, 1, don)
def makas(x, y, b=1, don=0, renk="#d64545"):
    s = ""
    for t in (1, -1):
        s += g(yol("M-9 6L-7-150Q-4-172 4-176L12-150L10 6z", "#cdd6dd", K, 3) + yol("M4-168L4 0", c="#fff", k=3) + yol("M-9 0Q-14 40-34 62A34 40 0 1 0 20 88Q22 50 10 0z", renk, K, 3.5) + el(-12, 98, 17, 23, "#d9b48a", K, 3), 0, 0, 1, 13) if t == 1 else ayna(g(yol("M-9 6L-7-150Q-4-172 4-176L12-150L10 6z", "#e3e9ed", K, 3) + yol("M-9 0Q-14 40-34 62A34 40 0 1 0 20 88Q22 50 10 0z", renk, K, 3.5) + el(-12, 98, 17, 23, "#d9b48a", K, 3), 0, 0, 1, 13), 0)
    return g(s + el(0, 0, 7, renk="#5b6670"), x, y, b, don)
