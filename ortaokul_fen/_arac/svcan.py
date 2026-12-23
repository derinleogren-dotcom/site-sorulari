"""svciz + gokcisim üstüne insan, bitki ve küçük yardımcılar. Ayakta duran nesnelerde (x, y) tabanın ortası.
Kullanım: import sys; sys.path.insert(0, ".../_arac"); from svcan import *"""
import sys, os, glob
_A = os.path.dirname(os.path.abspath(__file__)); _K = os.path.dirname(_A)
sys.path[:0] = [_A, glob.glob(_K + "/5_sinif/FB.5.1.1_*/svg")[0]]
import gokcisim, svciz
from svciz import *
from gokcisim import *
from gokcisim import kirp as kirpdaire
TEN = "#efc29b"
def al(kod, dosya="ciz.py"):
    """Başka kazanımın çizim betiğindeki parçaları (baskı yapmadan) ad alanı olarak getirir."""
    from types import SimpleNamespace as N
    p = glob.glob(f"{_K}/{kod[3]}_sinif/{kod}_*/svg/{dosya}")[0]; eski, yol_ = svciz.bas, list(sys.path); svciz.bas = lambda *a, **k: None
    sys.path.insert(0, os.path.dirname(p)); sakla = {m: sys.modules.pop(m, None) for m in ("parca", "ortak", "ortak_hucre")}
    n = {"__file__": p, "__name__": "alinan"}; src = open(p).read().replace("bas(__file__", "(lambda *a, **k: None)(__file__")
    try: exec(compile(src, p, "exec"), n)
    finally:
        svciz.bas = eski; sys.path[:] = yol_
        for m in sakla: sys.modules.pop(m, None)
    return N(**{k: v for k, v in n.items() if not k.startswith("__")})
def kn(p, renk, k, ek=4, c=K):
    """Dış çizgili kalın yol (kol, halat, boru)."""
    return yol(p, c=c, k=k + 2 * ek) + yol(p, c=renk, k=k)
def sem(tur, x, y, b=26, renk="#1f2933"): return isaret(tur, x, y, b=b, renk=renk)
def cocuk_ust(ust="#5b8fd0", sac="#5a3a22", kiz=False, kol="on", b=1, sapka=None):
    """Üstten bakış; yüz +x yönüne dönük. kol: on (iki el önde) | tek | yan | acik. sapka: renk (siperli)."""
    q = el(-6, 14, 72, 78, "#000", "none", 0, .13); L = []
    if kol == "on": L = [(-1, f"M-8 -56Q38 -60 92 -14"), (1, "M-8 56Q38 60 92 14")]
    elif kol == "tek": L = [(1, "M-8 56Q40 62 112 26"), (-1, "M-10 -58Q18 -70 34 -56")]
    elif kol == "acik": L = [(-1, "M-10 -52Q-14 -90 -6 -128"), (1, "M-10 52Q-14 90 -6 128")]
    else: L = [(-1, "M-10 -58Q18 -70 34 -56"), (1, "M-10 58Q18 70 34 56")]
    for t, p in L:
        q += kn(p, TEN, 19, 3); u = p.replace("Q", " ").replace("M", "").split(); q += el(float(u[-2]), float(u[-1]), 15, renk=TEN, k=3)
        a = [float(v) for v in u]; m = (a[0] * .3 + a[2] * .55 + a[4] * .15, a[1] * .3 + a[3] * .55 + a[5] * .15); q += kn(f"M{a[0]} {a[1]}L{m[0]:.0f} {m[1]:.0f}", ust, 29, 3)
    q += yol("M-42-60Q-8-74 20-50Q32 0 20 50Q-8 74-42 60Q-60 0-42-60z", ust, k=4)
    q += el(-6, -45, 9, 11, TEN) + el(-6, 45, 9, 11, TEN)
    if kiz: q += "".join(yol(f"M-40 {t*26}Q-84 {t*36}-88 {t*14}Q-70 {t*6}-50 {t*10}z", sac) for t in (-1, 1))
    q += yol("M34-12Q50 0 34 12z", TEN, k=3) + el(-8, 0, 46, 45, sac, k=4)
    if sapka: q += yol("M22-36Q74-34 76 0Q74 34 22 36z", sapka, k=4) + el(-8, 0, 47, 46, sapka, k=4) + yol("M-52-14Q-8-24 36-14M-52 14Q-8 24 36 14", c="#fff", k=3, op=.5) + el(-8, 0, 6, renk="#fff", k=2)
    else: q += yol("M-42-14Q-28 0-42 14M-28-30Q-8-14-8 0T-28 30M0-34Q14-18 14 0T0 34", c="#fff", k=2.5, op=.25)
    return g(q, 0, 0, b)
def kisi(ust="#4f8fc0", alt="#3d4b66", sac="#5a3a22", kiz=False, sol=(-22, 150), sag=(22, 150), bakis=0, arka=False, etek=False, on="", b=1):
    """Ayakta önden/arkadan kişi, ayaklar (0,0), boy ~464. sol/sag: elin omuza göre yeri (izleyenin solu/sağı). bakis -1/0/1 yüzün yönü."""
    q = golge(0, 2, 62)
    for t in (-1, 1): q += kn(f"M{t*17}-196Q{t*22}-95 {t*18}-14", alt if not etek else TEN, 29, 3) + yol(f"M{t*5}-16H{t*29}Q{t*41}-2 {t*39} 0H{t*4}z", "#ffffff")
    if etek: q += yol("M-38-206L-58-96H58L38-206z", alt, k=3.5)
    def kol(t, h):
        x0, y0 = t * 42, -326; x1, y1 = x0 + h[0], y0 + h[1]; mx, my = (x0 + x1) / 2 + t * 12, (y0 + y1) / 2 + 8; P = f"M{x0} {y0}Q{mx:.0f} {my:.0f} {x1} {y1}"
        a, c = (x0 * .55 + mx * .4 + x1 * .05), (y0 * .55 + my * .4 + y1 * .05); return kn(P, TEN, 19, 3) + el(x1, y1, 13, renk=TEN, k=3) + kn(f"M{x0} {y0}L{a:.0f} {c:.0f}", ust, 27, 3)
    kollar = kol(-1, sol) + kol(1, sag); q += dik(-12, -372, 24, 34, TEN)
    if arka: q += kollar
    q += yol("M-12-352Q-40-348-52-326L-38-250L-38-192H38L38-250L52-326Q40-348 12-352Q0-338-12-352z", ust, k=3.5) + on + ("" if arka else kollar)
    if kiz: q += yol("M-36-420Q-62-380-46-330Q-30-344-28-380zM36-420Q62-380 46-330Q30-344 28-380z", sac)
    d = bakis * 11; q += (el(-35, -402, 7, 10, TEN) if bakis >= 0 else "") + (el(35, -402, 7, 10, TEN) if bakis <= 0 else "")
    q += yol("M-35-412Q-36-362 0-358Q36-362 35-412Q34-446 0-446Q-34-446-35-412z", sac if arka else TEN, k=3.5)
    if arka: return g(q + yol("M-38-396Q-46-460 0-464Q46-460 38-396Q30-374 0-372Q-30-374-38-396z", sac, k=3.5) + yol("M-20-440Q-26-410-16-384M6-446Q4-410 8-382", c="#fff", k=2.5, op=.25), 0, 0, b)
    q += yol("M-38-404Q-46-460 0-464Q46-460 38-404Q32-428 14-434Q-14-420-32-428Q-36-418-38-404z", sac, k=3.5)
    q += "".join(el(d + t * 13, -400, 3.6, 5, K, "none", 0) + yol(f"M{d+t*7}-412q{t*6}-5 {t*12}-1", c=sac, k=3) for t in (-1, 1)) + yol(f"M{d-1}-398q{4*(bakis or -1)} 9 {2*(bakis or 1)} 10M{d-9}-377q9 8 18 0", c="#a9654a", k=2.6)
    return g(q, 0, 0, b)
def ot(x, y, h=30, n=5, renk="#4f8f3f", t=1):
    q = random.Random(t); return "".join(yol(f"M{x+(i-n/2)*6:.0f} {y}q{q.uniform(-6,6):.0f}-{h*.6:.0f} {(i-n/2)*4+q.uniform(-4,4):.0f}-{h*q.uniform(.7,1.1):.0f}", c=renk, k=4) for i in range(n))
def cayir(W, y, H, renk="#8cbf6a", t=1, n=40):
    q = random.Random(t); return dik(0, y, W, H - y, renk, c="none", k=0) + "".join(ot(q.randint(0, W), q.randint(int(y) + 24, H + 10), q.randint(12, 26), 3, "#6ea650", i) for i in range(n))
def tas_(x, y, a, b_, t=1, r="#a9a49b"): return yol(leke(x, y, a, b_, t, 9, .16), r, k=3) + yol(f"M{x-a*.5:.0f} {y-b_*.35:.0f}q{a*.3:.0f} {-b_*.25:.0f} {a*.6:.0f} 0", c="#fff", k=4, op=.5)
def toprak(x0, y0, x1, y1, t=1, renk="#7a5438", n=None):
    """Toprak kesiti dikdörtgeni: koyu, taneli."""
    q = random.Random(t); n = n or int((x1 - x0) * (y1 - y0) / 1500); return dik(x0, y0, x1 - x0, y1 - y0, renk, c="none", k=0) + "".join(el(round(q.uniform(x0, x1)), round(q.uniform(y0 + 6, y1)), round(q.uniform(2, 7), 1), round(q.uniform(2, 5), 1), q.choice(["#5d3f2a", "#93694a", "#4c3322", "#a57c5a"]), "none", 0, .8) for _ in range(n))
def kok(x, y, h=120, n=6, w=70, t=1, renk="#f3e6cc", c="#a98f62", k=5):
    q = random.Random(t); s = ""
    for i in range(n):
        a = (i - (n - 1) / 2) / max(1, (n - 1) / 2); L = h * (1 - .35 * abs(a)) * q.uniform(.85, 1.05); X = x + a * w
        p = f"M{x} {y}C{x+a*w*.2:.0f} {y+L*.35:.0f} {X+q.uniform(-10,10):.0f} {y+L*.5:.0f} {X+q.uniform(-8,8):.0f} {y+L:.0f}"; s += kn(p, renk, k * (1 - .3 * abs(a)), 1.6, c)
        for f in (.45, .7): s += yol(f"M{x+a*w*f*f+a*4:.0f} {y+L*f:.0f}q{q.choice([-1,1])*14} 8 {q.choice([-1,1])*20} 22", c=c, k=2.2)
    return s
def pencere(x, y, w, h, ic="", c="#ffffff"): 
    i = yid(); return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})">{ic}</g>' + dik(x, y, w, h, "none", 4, K, 20) + dik(x, y, w, h, "none", 4, c, 13)
def kose(W, H, bol=.68, duvar_="#f3ead9", yer="#d8b48a"): return duvar(W, H, duvar_) + dik(0, H * bol, W, H * (1 - bol), yer, c="none", k=0) + cizgi(0, H * bol, W, H * bol, K, 3)
def tutel(x, y, don=0, b=1, renk="#5b8fd0", kol=170):
    """Parmak uçları (x,y)'de birleşen tutan el; kol +x yönüne (don derece) uzanır."""
    s = kn(f"M120 6L{120+kol} 6", renk, 62, 4) + kn("M96 6L132 6", TEN, 44, 3.5) + yol("M52-20Q84-36 112-20V32Q84 44 54 32Q42 6 52-20z", TEN, k=3.5)
    s += "".join(kn(f"M{70+i*5} {-14+i*9}Q{34+i*7} {-26+i*13} {18+i*13} {4+i*8}", TEN, 15, 2.8) for i in (2, 1)) + kn("M66-14Q34-32 4-3", TEN, 16, 2.8) + kn("M74 30Q38 36 6 6", TEN, 16, 2.8)
    return g(s, x, y, b, don)
def yp_(x, y, l, w, don=0, c="#5fa653", k="#2f6b2a", damar=True, dis=0):
    """Yaprak: dibi (x,y), ucu yukarı; dis>0 ise dişli kenar."""
    if dis:
        P = []
        for t in (-1, 1):
            L = [(t * w / 2 * math.sin(math.pi * (i / dis) ** .8) * (1 if j else .84), -l * (i + (0 if j else .25)) / dis) for i in range(dis) for j in (1, 0)]
            P += L if t < 0 else [(0, -l)] + L[::-1]
        p = "M" + "L".join(f"{a:.1f} {b_:.1f}" for a, b_ in P) + "z"
    else: p = f"M0 0C{-w*.7:.0f} {-l*.25:.0f} {-w*.55:.0f} {-l*.75:.0f} 0 {-l}C{w*.55:.0f} {-l*.75:.0f} {w*.7:.0f} {-l*.25:.0f} 0 0z"
    s = yol(p, c, k, max(2, min(4, l / 28)))
    if damar: s += yol(f"M0 0V{-l*.9:.0f}" + "".join(f"M0 {-l*f:.0f}L{t*w*.3:.0f} {-l*(f+.16):.0f}" for f in (.2, .4, .6) for t in (-1, 1)), c=k, k=max(1.5, l / 60), op=.55)
    return g(s, x, y, 1, don)
def cic(x, y, r, renk="#d9443a", n=6, orta="#f2c53d", kenar=None, don=0, c=K, ic=.3, w=.62):
    """Önden çiçek; n taç yaprak. kenar: yaprak ucundaki ikinci renk."""
    s = ""
    for i in range(n):
        p = lambda q: f"M0 0C{-r*w*q:.0f} {-r*.35*q:.0f} {-r*w*.8*q:.0f} {-r*q:.0f} 0 {-r*q:.0f}C{r*w*.8*q:.0f} {-r*q:.0f} {r*w*q:.0f} {-r*.35*q:.0f} 0 0z"
        s += g(yol(p(1), kenar or renk, c, max(2, r / 18)) + (yol(p(.8), renk, "none", 0) if kenar else "") + yol(f"M0 {-r*.25:.0f}V{-r*.7:.0f}", c="#000", k=max(1, r / 30), op=.2), 0, 0, 1, i * 360 / n)
    return g(s + (el(0, 0, r * ic, renk=orta, c=c, k=max(2, r / 20)) if orta else ""), x, y, 1, don)
