"""5.2 kuvvet kazanımlarının ortak parçaları (svciz üstüne)."""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
SARI, YESIL, KIRMIZI, MAVI = "#f2b705", "#2e9e4f", "#d8352a", "#2b6fc4"
def sem(tur, x, y, b=34, hx=None, hy=None, renk=None):
    r = renk or {"yildiz": SARI, "ucgen": YESIL, "daire": KIRMIZI, "kare": MAVI}[tur]
    s = isaret(tur, x, y, hx, hy, b, r)
    n = isaret(tur, x, y, None, None, b, r).replace('stroke="#fff"', f'stroke="{K}"')
    return s + n
def hy(x, y1, y2, w=70, n=9, k=7, c="#aeb9c2", ys=None, uc=16):
    """Üç boyutlu görünümlü sarmal yay; ys: sarım sınırlarının 0-1 oranları (düzensiz açılma için)."""
    a = w / 2; o = ys or [i / n for i in range(n + 1)]; Y = [y1 + uc + (y2 - y1 - 2 * uc) * t for t in o]; f = lambda v: round(v, 1)
    arka = on = ""
    for p, q in zip(Y, Y[1:]):
        m = (p + q) / 2; e = min(9, k * .55 + 2)
        on += f"M{f(x-a)} {f(p)}C{f(x-a*.5)} {f(p+(m-p)*.2+e)} {f(x+a*.5)} {f(m-(m-p)*.2+e)} {f(x+a)} {f(m)}"
        arka += f"M{f(x+a)} {f(m)}C{f(x+a*.5)} {f(m+(q-m)*.2-e*.4)} {f(x-a*.5)} {f(q-(q-m)*.2-e*.4)} {f(x-a)} {f(q)}"
    u = f"M{x} {y1}V{f(Y[0]-uc*.5)}Q{x} {f(Y[0])} {f(x-a)} {f(Y[0])}M{f(x-a)} {f(Y[-1])}Q{x} {f(Y[-1])} {x} {f(Y[-1]+uc*.5)}V{y2}"
    kk = min(5, 2.4 + k * .2)
    return yol(arka, c=K, k=k + kk) + yol(arka, c="#7d8993", k=k) + yol(u, c=K, k=k + kk) + yol(u, c=c, k=k) + yol(on, c=K, k=k + kk) + yol(on, c=c, k=k) + (yol(on, c="#fff", k=max(1.2, k * .22), op=.75) if k > 4 else "")
def kanca(x, y, b=1, c="#6b7782", k=11):
    d = f"M{x} {y}v{18*b}a{24*b} {24*b} 0 1 1 {-24*b} {24*b}"
    return yol(d, c=K, k=k * b + 5) + yol(d, c=c, k=k * b)
def dina(x, y, h=460, p=.45, w=130, tel=7, renk="#f1c40f", n=9, cizgi_n=0, p0=.45, ys=None, sm=None, don=0, govde="#f4f9fc", kc=1):
    """Önü kesik dinamometre. (x,y) üst halkanın tepesi; h tüp boyu; p göstergenin tüpteki oranı; p0 boş hâli."""
    T = 92; g0 = T + h * p; gb = T + h * p0; L = h * (1 - p0) + 34
    s = el(0, 24, 22, renk="none", k=13) + el(0, 24, 22, renk="none", c="#aab4bc", k=7)
    s += cizgi(0, g0, 0, g0 + L, K, 15) + cizgi(0, g0, 0, g0 + L, "#aab4bc", 9) + kanca(0, g0 + L - 4, kc)
    d, u = grad("#dbe6ec", "#ffffff", "x"); s += d + dik(-w / 2, T - 10, w, h + 10, u, 12, k=5)
    s += dik(-w / 2 + 10, T, 9, h - 14, "#fff", 4, c="none", k=0, op=.9)
    if cizgi_n: s += "".join(cizgi(w / 2 - (34 if i % 5 == 0 else 20), T + h * (p0 + (.95 - p0) * i / cizgi_n), w / 2 - 4, T + h * (p0 + (.95 - p0) * i / cizgi_n), K, 3) for i in range(cizgi_n + 1))
    s += cizgi(0, g0, 0, T + h - 4, K, 15) + cizgi(0, g0, 0, T + h - 4, "#aab4bc", 9)
    s += hy(0, T, g0, w * .5, n, tel, ys=ys) + dik(-w / 2 + 14, g0 - 6, w - 24, 14, "#d8352a", 4, k=3)
    s += dik(-w / 2 - 6, 46, w + 12, 54, renk, 8, k=5) + dik(-w / 2 + 6, 54, w - 12, 8, "#fff", 4, "none", 0, .4) + dik(-w / 2 - 4, T + h - 16, 0.1 + w / 2 - 12, 22, renk, 5, k=4) + dik(16, T + h - 16, w / 2 - 12, 22, renk, 5, k=4)
    if sm: s += sem(sm, 0, 73, 19)
    return g(s, x, y, 1, don)
def ray(W, y, renk="#8a6242"): return dik(-5, y - 26, W + 10, 26, renk, 0, k=4) + dik(0, y - 22, W, 6, "#fff", 0, "none", 0, .25)
def asma(x, y, b=1): return yol(f"M{x} {y}v{10*b}a{13*b} {13*b} 0 1 1 {-13*b} {13*b}", c=K, k=9 * b) + yol(f"M{x} {y}v{10*b}a{13*b} {13*b} 0 1 1 {-13*b} {13*b}", c="#8b98a4", k=4.5 * b)
def civi(x, y, r=11): return el(x + 2, y + 4, r, renk="#000", c="none", k=0, op=.18) + el(x, y, r, renk="#8b98a4", k=3) + el(x - r * .3, y - r * .3, r * .3, renk="#fff", c="none", k=0, op=.8)
def bilye(x, y, r=20, renk="#4aa3df"):
    return kure(x, y, r, renk) + yol(f"M{x-r*.5} {y+r*.35}Q{x} {y-r*.5} {x+r*.55} {y-r*.1}Q{x+r*.1} {y+r*.55} {x-r*.5} {y+r*.35}z", "#fff", "none", 0, .45)
def agirlik(x, y, w=70, h=90, renk="#d9b25a"):
    d, u = grad("#f4dfa0", "#b8872f", "x", renk); return d + dik(x - w * .16, y - h - 2, w * .32, h * .24, u, 3) + el(x, y - h - 4, w * .24, h * .1, u) + dik(x - w / 2, y - h * .78, w, h * .78, u, 6) + dik(x - w / 2 + 8, y - h * .68, 7, h * .52, "#fff", 3, "none", 0, .55)
def terazi2(x, y, h=420, kol=300, ip=190, pw=110, egim=0, sol="", sag="", renk="#c79a3c", alt=""):
    """Asılı kefeli eşit kollu terazi. egim>0: sağ aşağı. sol/sag kefe tabanı (0,0). alt: sol kefenin altına yapışan."""
    a = math.radians(egim); d, u = grad("#fff3c4", renk, "x", renk); s = golge(x, y + 4, kol * .55) + yol(f"M{x-130} {y}Q{x-120} {y-30} {x-22} {y-36}H{x+22}Q{x+120} {y-30} {x+130} {y}z", renk, k=4) + d + dik(x - 12, y - h, 24, h - 32, u, 4, k=4)
    for yon, ic in ((-1, sol), (1, sag)):
        ex, ey = x + yon * kol * math.cos(a), y - h + yon * kol * math.sin(a); py = ey + ip
        s += el(ex, ey + 8, 8, renk="none", k=4) + cizgi(ex, ey + 14, ex, py, "#7b8791", 2.5, op=.7) if False else ""
        s += cizgi(ex, ey + 10, ex - pw + 8, py, "#5d6974", 3.5) + cizgi(ex, ey + 10, ex + pw - 8, py, "#5d6974", 3.5) + g(ic, ex, py)
        s += (g(alt, ex, py) if yon < 0 else "") + yol(f"M{ex-pw} {py}Q{ex-pw*.6} {py+38} {ex} {py+38}T{ex+pw} {py}z", "#e2c06a", k=4) + yol(f"M{ex-pw*.75} {py+9}Q{ex-pw*.4} {py+26} {ex-10} {py+27}", c="#fff", k=5, op=.6)
    ib = g(yol("M-5 0L0 92L5 0z", "#d8352a", k=2), x, y - h, 1, egim)
    return s + yol(f"M{x-46} {y-h+88}Q{x} {y-h+108} {x+46} {y-h+88}L{x+40} {y-h+74}Q{x} {y-h+90} {x-40} {y-h+74}z", "#fff", k=3) + cizgi(x, y - h + 84, x, y - h + 98, K, 3) + ib + g(yol(f"M{-kol-12} -7Q{-kol*.5} -20 0 -22Q{kol*.5} -20 {kol+12} -7V7Q{kol*.5} 12 0 14Q{-kol*.5} 12 {-kol-12} 7z", renk, k=4), x, y - h, 1, egim) + el(x, y - h, 17, renk="#8f6a1f", k=4)
def terazi3(x, y, kol=250, egim=0, sol="", sag="", renk="#3f7fa8", pw=125):
    """Kefeleri kolun üstünde duran okul terazisi (kefeler düz kalır)."""
    a = math.radians(egim); h = 170; s = golge(x, y + 4, kol * .95) + yol(f"M{x-kol*.75} {y}Q{x-kol*.72} {y-46} {x-kol*.4} {y-52}H{x-34}L{x-22} {y-h-6}H{x+22}L{x+34} {y-52}H{x+kol*.4}Q{x+kol*.72} {y-46} {x+kol*.75} {y}z", renk, k=4)
    s += yol(f"M{x-kol*.62} {y-34}H{x-50}", c="#fff", k=6, op=.35)
    for yon, ic in ((-1, sol), (1, sag)):
        ex, ey = x + yon * kol * math.cos(a), y - h + yon * kol * math.sin(a); py = ey - 74
        s += dik(ex - 7, py + 16, 14, 90, "#aab4bc", 3) + yol(f"M{ex-46} {py+34}L{ex} {py+20}L{ex+46} {py+34}", c=K, k=9) + g(ic, ex, py) + yol(f"M{ex-pw} {py-4}Q{ex-pw*.9} {py+24} {ex-pw*.5} {py+24}H{ex+pw*.5}Q{ex+pw*.9} {py+24} {ex+pw} {py-4}z", "#d5dde3", k=4) + cizgi(ex - pw * .8, py + 6, ex + pw * .1, py + 6, "#fff", 5, op=.8)
    return s + g(dik(-kol - 16, -13, 2 * kol + 32, 26, "#e9edf0", 10, k=4), x, y - h, 1, egim) + el(x, y - h, 18, renk="#f1c40f", k=4) + el(x, y - 92, 22, renk="#fff", k=3) + g(cizgi(0, 8, 0, -16, "#d8352a", 4), x, y - 92, 1, egim * 2)
