"""Bezelye nesneleri: çiçek, bakla (düz / boğumlu / açık), tohum, saksılı bitki."""
from ortak import *
from svciz import _id
YES, YES_K = "#6ab04c", "#2f6b34"
RENK = dict(mor=("#a45bc9", "#c98be4", "#7a3aa0", "#5b2a78"), beyaz=("#ffffff", "#fbfbf4", "#e6e9e2", "#8b958c"))
BAK = dict(yesil=("#58b947", "#2f7a2f", "#a5e08a"), sari=("#f4cf35", "#a87f12", "#fff0a0"))
TOH = dict(yesil=("#5fbf45", "#2f7a2f"), sari=("#f8d33a", "#a87f12"))
def cicek(x, y, b=1, renk="mor", don=0):
    """Kelebek biçimli bezelye çiçeği; (x,y) çanağın sapa bağlandığı yer, çiçek yukarı açılır."""
    a, ac, ko, ci = RENK[renk]
    s = yol("M0-34C-20-60-74-52-80-98C-84-138-34-156 0-128C34-156 84-138 80-98C74-52 20-60 0-34z", a, ci, 3.2) + yol("M0-126V-60M-20-72C-40-78-58-92-62-112M20-72C40-78 58-92 62-112M-10-80C-20-96-26-112-26-128M10-80C20-96 26-112 26-128", c=ci, k=1.8, op=.45)
    s += yol("M-3-36C-34-40-46-66-30-88C-14-96 0-78-2-50z", ac if renk == "beyaz" else ko, ci, 2.8) + yol("M3-36C34-40 46-66 30-88C14-96 0-78 2-50z", ac if renk == "beyaz" else ko, ci, 2.8) + yol("M0-30C-16-40-15-62 0-72C15-62 16-40 0-30z", "#f1e6f7" if renk == "mor" else "#f3f4e4", ci, 2.5)
    s += yol("M0 0C-14-6-20-18-17-38L-9-26L-4-42L2-27L9-41L11-26L18-36C20-18 14-6 0 0z", YES, YES_K, 2.6)
    return g(s, round(x, 1), round(y, 1), b, don)
def bakla(x, y, L=150, renk="yesil", bogum=False, don=0, n=6):
    """(x,y) sap ucu; bakla yerel +y yönünde uzanır (don=0: aşağı sarkar)."""
    a, k, ac = BAK[renk]; w = L * .125; T = L * .13; U = []; r = []
    N = 60
    for i in range(N + 1):
        t = i / N; z = math.sin(math.pi * min(1, t * 1.02 + .02)) ** (.5 if t < .5 else .62)
        if bogum: z *= .56 + .44 * abs(math.sin(math.pi * n * t)) ** .75
        e = L * .06 * math.sin(math.pi * t); U.append((-w * z + e, T + (L - T) * t)); r.append((w * z + e, T + (L - T) * t))
    d = egri(U[::2] + [(L * .02, L * 1.05)] + r[::-2]) + "z"; q = _id(); s = f'<clipPath id="{q}"><path d="{d}"/></clipPath>' + yol(d, a, k, max(2.4, L * .011)) + f'<g clip-path="url(#{q})">'
    for i in range(n):
        t = (i + .5) / n; e = L * .06 * math.sin(math.pi * t); rr = w * (.62 if 0 < i < n - 1 else .44); s += el(round(e, 1), round(T + (L - T) * t, 1), round(rr, 1), round(min(rr * 1.05, (L - T) / n * .43), 1), ac, "none", 0, .55 if bogum else .32)
    s += "</g>"
    s += yol(egri([(-w * .55 + L * .06 * math.sin(math.pi * t), T + (L - T) * t) for t in (.2, .35, .5, .65)]), c="#fff", k=max(2, L * .018), op=.55) if not bogum else "".join(yol(f"M{-w*.5+L*.06*math.sin(math.pi*(i+.5)/n):.1f} {T+(L-T)*(i+.3)/n:.1f}q{-w*.12:.1f} {L*.02:.1f} 0 {L*.045:.1f}", c="#fff", k=max(2, L * .016), op=.6) for i in range(1, n - 1))
    s += yol(f"M0 0V{T}", c=YES_K, k=L * .035) + yol(f"M0 {T*.55}C{-w*.9} {T*.7} {-w} {T*1.2} {-w*.75} {T*1.75}L{-w*.2} {T*1.25}L{w*.1} {T*1.8}L{w*.35} {T*1.25}L{w*.85} {T*1.7}C{w} {T*1.1} {w*.9} {T*.7} 0 {T*.55}z", YES, YES_K, max(2, L * .009))
    return g(s, round(x, 1), round(y, 1), 1, don)
def tohum(x, y, r, renk):
    a, k = TOH[renk]; d, u = grad("#ffffff", a, "r", a); return d + el(round(x, 1), round(y, 1), r, renk=a, c=k, k=2.6) + el(round(x, 1), round(y, 1), r - 1, renk=u, c="none", k=0, op=.55) + el(round(x + r * .35, 1), round(y + r * .4, 1), r * .16, r * .09, k, "none", 0, .6)
def acik_bakla(x, y, L, dizi, don=0, r=None):
    """Dikişinden açılmış yeşil bakla; dizi: 'S' sarı, 'Y' yeşil tohumlar, soldan sağa. (x,y) merkez."""
    n = len(dizi); a, k, ac = BAK["yesil"]; w = L * .13; ar = min(L * .84 / n, w * 1.25); r = r or ar / 2 * .97; h = L / 2
    s = yol(f"M{-h} 8C{-h*.8} {-w*1.25} {h*.75} {-w*1.3} {h} 8C{h*.75} {w*1.35} {-h*.8} {w*1.3} {-h} 8z", "#000", "none", 0, .13)
    s += yol(f"M{-h} 0C{-h*.8} {-w*1.35} {h*.75} {-w*1.4} {h} 0C{h*.7} {-w*.35} {-h*.7} {-w*.35} {-h} 0z", a, k, 4) + yol(f"M{-h} 0C{-h*.8} {w*1.35} {h*.75} {w*1.4} {h} 0C{h*.7} {w*.35} {-h*.7} {w*.35} {-h} 0z", a, k, 4)
    s += yol(f"M{-h+6} 0C{-h*.76} {-w*1.12} {h*.72} {-w*1.16} {h-6} 0C{h*.72} {w*1.16} {-h*.76} {w*1.12} {-h+6} 0z", "#c4e8a2", k, 3) + yol(f"M{-h+10} 0H{h-10}", c="#8cc46a", k=4)
    for i, c in enumerate(dizi):
        px = (i - (n - 1) / 2) * ar; s += el(px + 3, 7, r, renk="#4d7d33", c="none", k=0, op=.35) + tohum(px, 0, r, "sari" if c == "S" else "yesil")
    s += yol(f"M{-h} 0q-22-2-44 8", c=YES_K, k=12) + yol(f"M{-h} 0q-22-2-44 8", c=YES, k=7) + yol(f"M{-h-8} 0C{-h+8} {-20} {-h+26} {-22} {-h+44} {-16}L{-h+24} -6L{-h+48} 0L{-h+24} 7L{-h+44} 17C{-h+26} 22 {-h+8} 20 {-h-8} 0z", YES, YES_K, 3) + yol(f"M{h} 0q12-2 22-10", c=k, k=5)
    return g(s, x, y, 1, don)
def yap(x, y, s, b=1, renk="#6fb454", tohum_=1):
    """Bezelye bileşik yaprağı: s=+1 sağa, -1 sola; iki çift yaprakçık ve sülük."""
    def o(px, py, L, d): return g(yol(f"M0 0C{L*.5:.0f} {-L*.22:.0f} {L*.46:.0f} {-L*.82:.0f} 0 {-L}C{-L*.46:.0f} {-L*.82:.0f} {-L*.5:.0f} {-L*.22:.0f} 0 0z", renk, YES_K, 2.4) + yol(f"M0-4V{-L*.8:.0f}M0 {-L*.3:.0f}L{L*.2:.0f} {-L*.48:.0f}M0 {-L*.3:.0f}L{-L*.2:.0f} {-L*.48:.0f}M0 {-L*.55:.0f}L{L*.16:.0f} {-L*.7:.0f}M0 {-L*.55:.0f}L{-L*.16:.0f} {-L*.7:.0f}", c=YES_K, k=1.4, op=.65), px, py, 1, d)
    t = yol("M0 0Q40-10 72-34", c=YES_K, k=5) + yol("M72-34C96-52 104-78 88-84S70-66 84-62S112-78 112-96", c=YES_K, k=2.6) + o(30, -8, 42, 14) + o(34, -8, 40, 128) + o(64, -28, 38, 4) + o(70, -30, 36, 108) + yol("M0 2C16 6 26 0 28-10C16-12 4-8 0 2zM0 2C-10-6-12-16-8-24C2-18 4-8 0 2z", renk, YES_K, 2)
    return g(t if s > 0 else f'<g transform="scale(-1,1)">{t}</g>', round(x, 1), round(y, 1), b)
def bitki(h=420, cic=None, bak=None, bogum=False, uc=False, dugum=None, yb=1, cb=.42, bL=110, cubuk=False, tohum_=1, bs=None, sap_uc=True, tepe=True):
    """Saksısız bitki, taban (0,0). cic: 'mor'/'beyaz'; bak: 'yesil'/'sari'; uc: çiçekler tepede toplu. bs: bakla sayısı."""
    n = dugum or max(3, round(h / 78)); X = lambda t: 9 * math.sin(t * 9 + tohum_); P = [(X(i / 20) * min(1, i / 4), -h * i / 20) for i in range(21)]; s = ""
    if cubuk: s += cizgi(-13, 0, -13, -h - 26, K, 11) + cizgi(-13, 0, -13, -h - 26, "#dcb56f", 6.5) + "".join(cizgi(-17, -h * t, -9, -h * t, "#8a6238", 2.5) for t in (.2, .42, .64, .86))
    s += yol(egri(P), c=YES_K, k=11 * yb ** .5) + yol(egri(P), c="#7cc05f", k=6.5 * yb ** .5); on = ""; N = []
    for i in range(n):
        t = (i + .75) / (n + .15); x, y = X(t) * min(1, t * 5), -h * t; sd = 1 if i % 2 else -1; N.append((x, y, sd)); s += yap(x, y, sd, yb * (1.05 - .3 * t))
    s += yap(P[-1][0], P[-1][1] + 4, 1 if n % 2 else -1, yb * .55) + yap(P[-1][0], P[-1][1] + 4, -1 if n % 2 else 1, yb * .5) if sap_uc else ""
    nb = bs if bs is not None else (n // 2 if cic else n - 1) if bak else 0
    ofs = 1 if nb and nb < n else 0
    for i, (x, y, sd) in enumerate(N):
        if ofs <= i < nb + ofs: on += yol(f"M{x:.0f} {y:.0f}q{-sd*16*yb:.0f} {-12*yb:.0f} {-sd*26*yb:.0f} {2*yb:.0f}", c=YES_K, k=5) + bakla(x - sd * 26 * yb, y + 2 * yb, bL, bak, bogum, sd * 10, 5)
        elif cic and not uc and (not nb or i >= ofs) and (tepe or i < n - 1): on += yol(f"M{x:.0f} {y:.0f}q{-sd*14*yb:.0f} {-4*yb:.0f} {-sd*30*yb:.0f} {-20*yb:.0f}", c=YES_K, k=5) + cicek(x - sd * 30 * yb, y - 18 * yb, cb, cic, -sd * 32)
    if cic and uc: x, y = P[-1]; on += "".join(cicek(x + a, y + c, cb, cic, d) for a, c, d in ((-14, -6, -66), (14, -6, 66), (-8, -16, -26), (9, -16, 28), (0, 2, 0)))
    elif cic and tepe: on += cicek(P[-1][0], P[-1][1] + 2, cb, cic, -8)
    return s + on
def saksili(x, y, h, b=1, sw=150, sh=120, srenk="#c96f4a", **k):
    """Saksılı bitki; (x,y) saksının tabanı; b bitki+saksı ölçeği."""
    return g(saksi(0, 0, sw, sh, srenk) + g(bitki(h, **k), 0, -sh - 3), x, y, b)
