"""FB.5.3.x için hücre/organel/mikroskop çizimleri."""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
from svciz import _id
def f1(v): return round(v, 1)
def egri(P, kapali=True, s=1):
    """Noktalardan geçen yumuşak yol (Catmull-Rom)."""
    n = len(P); d = f"M{f1(P[0][0])} {f1(P[0][1])}"
    for i in range(n if kapali else n - 1):
        a = P[(i - 1) % n] if kapali or i else P[0]; b = P[i]; c = P[(i + 1) % n]; e = P[(i + 2) % n] if kapali or i + 2 < n else P[-1]
        d += f"C{f1(b[0]+(c[0]-a[0])*s/6)} {f1(b[1]+(c[1]-a[1])*s/6)} {f1(c[0]-(e[0]-b[0])*s/6)} {f1(c[1]-(e[1]-b[1])*s/6)} {f1(c[0])} {f1(c[1])}"
    return d + ("Z" if kapali else "")
def blob(x, y, rx, ry, n=10, tohum=1, oyna=.1):
    r = random.Random(tohum); return egri([(x + rx * (1 + r.uniform(-oyna, oyna)) * math.cos(2 * math.pi * i / n), y + ry * (1 + r.uniform(-oyna, oyna)) * math.sin(2 * math.pi * i / n)) for i in range(n)])
def yk(P, r=20):
    """Köşeleri yuvarlak çokgen yolu."""
    d = ""; n = len(P)
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]
        def u(p, q):
            L = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; k = min(r, L / 2) / L; return p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k
        s, e = u(b, a), u(b, c); d += f"{'L' if d else 'M'}{f1(s[0])} {f1(s[1])}Q{f1(b[0])} {f1(b[1])} {f1(e[0])} {f1(e[1])}"
    return d + "Z"
def kirp(d, ic):
    c = _id(); return f'<clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">{ic}</g>'
def nokta(x0, y0, x1, y1, n, renk, r=(1.5, 3.5), tohum=1, op=.5):
    q = random.Random(tohum); return "".join(el(f1(q.uniform(x0, x1)), f1(q.uniform(y0, y1)), f1(q.uniform(*r)), renk=renk, c="none", k=0, op=op) for _ in range(n))
def cekirdek(x, y, r=60, renk="#8e63b5", acik="#cdb2e4", koyu="#6a4292"):
    d, u = grad(acik, renk, "r"); return d + el(x, y, r, r * .95, u, koyu, max(3, r * .06)) + el(x, y, r * .88, r * .83, "none", "#fff", 2, .35) + "".join(el(f1(x + r * .95 * math.cos(a)), f1(y + r * .9 * math.sin(a)), r * .05, renk="#f0e4fa", c="none", k=0, op=.9) for a in (i * .7 for i in range(9))) + el(x + r * .2, y + r * .16, r * .3, renk=koyu, c="none", k=0, op=.9) + el(x - r * .35, y - r * .4, r * .2, r * .12, "#fff", "none", 0, .55)
def mito(x, y, b=100, don=0, renk="#f0913a"):
    """Fasulye biçimli, içi kıvrımlı; b boy."""
    s = b / 100; d, u = grad("#f9b25f", renk)
    q = yol("M-48 2C-50-24-22-32 0-27C22-32 50-24 48 2C46 24 24 28 14 22C5 17-5 17-14 22C-24 28-46 24-48 2z", u, "#a34f10", 3.2)
    q += yol("M-41 2C-42-18-20-25 0-20C20-25 42-18 41 2C39 18 24 21 16 16C6 11-6 11-16 16C-24 21-39 18-41 2z", "#ffdca6", "#c96a1c", 2)
    q += yol("M-38-4C-30 2-30 12-26 12C-22 12-24-14-19-14C-14-14-16 8-11 8C-6 8-8-15-3-15C2-15 0 6 5 6C10 6 8-15 13-15C18-15 15 10 20 10C25 10 23-13 28-13C33-13 30 4 37 0", c="#c4570f", k=4)
    return d + g(q, x, y, s, don)
def kloro(x, y, b=90, don=0, grana=True):
    s = b / 100; d, u = grad("#8fd162", "#4c9c3a"); q = el(0, 0, 50, 29, u, "#2c6a2b", 3.2)
    if grana:
        q += el(0, 0, 43, 22, "#b7e08d", "#4c9c3a", 1.8) + yol("M-28 1H28M-14-7H14M-14 9H14", c="#3c8433", k=2)
        for i, (gx, n) in enumerate([(-28, 3), (-10, 5), (10, 5), (28, 3)]): q += "".join(dik(gx - 6.5, -n * 2.7 + j * 5.4 , 13, 4.6, "#2f8033", 2.3, "#1f5a26", 1) for j in range(n))
    else: q += el(-12, -10, 18, 6, "#fff", "none", 0, .3)
    return d + g(q, x, y, s, don)
def koful(x, y, rx, ry=None, d0=None):
    ry = ry or rx; d, u = grad("#d3edfb", "#6fb7e4", "r"); p = d0 or blob(x, y, rx, ry, 10, int(rx), .035)
    return d + yol(p, u, "#3c82b3", 3.2, .92) + el(x - rx * .42, y - ry * .5, rx * .22, ry * .1, "#fff", "none", 0, .75)
def doku(x0, y0, x1, y1, cw, ch, duvar="#5d8f45", ic="#dff0c8", k=8, icerik=None, tohum=1, oyna=.16, kose=14):
    """Tuğla gibi bitişik duvarlı hücreler. icerik(x, y, w, h, r) hücre içini çizer. Ortak kenarlar tutarlı."""
    r = random.Random(tohum); s = dik(x0, y0, x1 - x0, y1 - y0, duvar, c="none", k=0); n = int((y1 - y0) / ch) + 1
    F = [(y0 + i * ch, r.uniform(0, 6), r.uniform(.6, 1.2)) for i in range(n + 1)]
    fy = lambda i, x: F[i][0] + ch * .07 * math.sin(x / cw * F[i][2] + F[i][1])
    for i in range(n):
        X = [x0 - cw * (.5 if i % 2 else .05) + j * cw + r.uniform(-oyna, oyna) * cw for j in range(int((x1 - x0) / cw) + 3)]; E = [r.uniform(-.07, .07) * cw for _ in X]
        for j in range(len(X) - 1):
            a, b = X[j], X[j + 1]; P = [(a + k / 2 + E[j], fy(i, a) + k / 2), ((a + b) / 2, fy(i, (a + b) / 2) + k / 2), (b - k / 2 + E[j + 1], fy(i, b) + k / 2), (b - k / 2 - E[j + 1], fy(i + 1, b) - k / 2), ((a + b) / 2, fy(i + 1, (a + b) / 2) - k / 2), (a + k / 2 - E[j], fy(i + 1, a) - k / 2)]
            s += yol(yk(P, kose), ic, "#ffffff", 2) + yol(yk(P, kose), "none", K, 1.4, .55)
            if icerik: s += icerik((a + b) / 2, F[i][0] + ch / 2, b - a - k, ch - k, r)
    return s
def ic_kloro(b=30, n=12):
    def f(x, y, w, h, r):
        s = ""; m = n
        for i in range(m):   # kenar boyunca
            t = (i + r.uniform(-.2, .2)) / m * 2 * (w + h); a, c = w / 2 - b * .62, h / 2 - b * .5; per = t % (2 * (w + h))
            if per < w: px, py, d = -a + per / w * 2 * a, -c, 0
            elif per < w + h: px, py, d = a, -c + (per - w) / h * 2 * c, 90
            elif per < 2 * w + h: px, py, d = a - (per - w - h) / w * 2 * a, c, 0
            else: px, py, d = -a, c - (per - 2 * w - h) / h * 2 * c, 90
            z = r.choice([1, 1, .82, .6]); s += kloro(f1(x + px * (z if abs(px) < a - 1 else 1)), f1(y + py * z), b * r.uniform(.85, 1.1), d + r.randint(-38, 38), False)
        return s
    return f
def ic_cek(rr=15, renk="#7a4aa3", kenar=True, ic=None):
    def f(x, y, w, h, r):
        px = x + (w / 2 - rr * 2.1) * r.choice([-1, 1]) if kenar else x + r.uniform(-.15, .15) * w; py = y + r.uniform(-.2, .25) * h * (.8 if kenar else .5)
        return el(f1(px), f1(py), rr, rr * .9, renk, "#4b2a6b", 2) + el(f1(px + rr * .2), f1(py), rr * .3, renk="#4b2a6b", c="none", k=0)
    return f
def siyah(W, H): return duvar(W, H, "#0e1217")
def alan(x, y, r, ic, zemin="#fbf7ea"):
    i = _id(); d = f'<radialGradient id="{i}"><stop offset=".72" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".17"/></radialGradient>'
    return mikroskop_alani(x, y, r, ic + d + el(x, y, r, renk=f"url(#{i})", c="none", k=0), zemin)
def mikroskop(x, y, b=1, lamba=True, govde="#4d6b8c", metal="#c9d3da", pirinc=False):
    """Yandan okul mikroskobu; (x,y) tabanın ortası, boy ~700. Mercek ekseni x=-50. Yerel noktalar: göz (-50,-692), objektif (-50,-352), tabla (-120,-300), lamba (-50,-120)."""
    if pirinc: govde, metal = "#b98a33", "#e6c877"
    d, u = grad("#ffffff", metal, "x", metal); d2, u2 = grad(govde, "#26364a" if not pirinc else "#7a5718", "x"); s = d + d2 + golge(0, 4, 215)
    s += yol("M-190 0V-22Q-190-46-160-48H130Q190-46 196-14V0z", u2) + cizgi(-176, -34, 150, -34, "#fff", 4, op=.3)
    # gövde kolu
    s += yol("M70-46C80-120 92-190 90-262H150C162-330 168-430 132-520C108-574 50-600-14-600V-540C36-540 66-514 80-472C98-410 96-350 88-300V-46z" .replace("H150", "H158"), u2) + yol("M88-46H158C166-120 162-190 158-270H88z", u2) + yol("M118-300C132-390 122-460 100-505", c="#fff", k=6, op=.25)
    # ışık
    if lamba: s += cokgen([(-84, -128), (-16, -128), (-36, -290), (-64, -290)], "#ffe98a", "none", 0, .75) + el(-50, -128, 74, 52, "#ffe36b", "none", 0, .35)
    s += dik(-96, -86, 92, 40, u, 5) + yol("M-88-86V-104A38 30 0 0 1-12-104V-86z", "#ffd94a" if lamba else "#8f989f") + el(-62, -110, 10, 6, "#fff", "none", 0, .7)
    # tabla
    s += dik(-78, -288, 56, 26, u, 3) + dik(-200, -304, 296, 18, "#33414f", 4) + dik(96, -312, 24, 34, "#33414f", 3)
    s += dik(-130, -312, 166, 8, "#d9eef8", 1, "#2f5f7d", 2) + dik(-72, -315, 44, 4, "#b98cc9", 1, "none", 0)
    s += yol("M-160-304V-318Q-158-324-150-322L-104-314", c="#8b98a4", k=6) + yol("M66-304V-318Q64-324 56-322L10-314", c="#8b98a4", k=6)
    # döner başlık ve objektifler
    s += g(dik(-13, 0, 26, 58, u, 3) + dik(-9, 58, 18, 12, "#8b98a4", 2) + dik(-13, 16, 26, 7, "#d6a62c", 0, k=1.5), 0, -420, 1, -42)
    s += dik(-67, -426, 34, 62, u, 3) + dik(-60, -364, 20, 14, "#8b98a4", 2) + cizgi(-66, -404, -34, -404, "#2b8a4b", 7) + yol("M-100-440Q-50-462 0-440L-8-420Q-50-406-92-420z", "#8b98a4")
    # tüp ve oküler
    s += dik(-80, -640, 60, 196, u, 5) + dik(-88, -604, 76, 18, govde, 3) + dik(-74, -690, 48, 52, "#33414f", 5) + dik(-80, -700, 60, 14, "#26323d", 5) + el(-50, -700, 22, 5, "#9ed0ea", K, 2)
    # ayar düğmeleri
    s += el(124, -214, 34, renk=u, k=4) + el(124, -214, 18, renk="#33414f") + el(120, -134, 21, renk=u) + "".join(cizgi(f1(124 + 26 * math.cos(a)), f1(-214 + 26 * math.sin(a)), f1(124 + 33 * math.cos(a)), f1(-214 + 33 * math.sin(a)), K, 2) for a in (i * math.pi / 8 for i in range(16)))
    return g(s, x, y, b)
def kalp_isaret(x, y, hx=None, hy=None, b=24, renk="#3b4654"):
    s = isaret("daire", x, y, hx, hy, 4, renk) if hx is not None else ""
    return s + g(yol("M0 26C-14 12-30 2-30-12C-30-28-8-32 0-16C8-32 30-28 30-12C30 2 14 12 0 26z", renk, "#fff", 4), x, y, b / 24)
def kalp_hucre(x, y, L=150, t=34, p=42, b=1, cek=True):
    """Dallı kalp kası hücresi: sol uç (x,y); sağda iki kol y±(p-t/4)'te biter."""
    q = t / 4; c = p - q; d, u = grad("#f7b0a8", "#e2776f"); f = lambda v: f1(v * L)
    o = f"M0 {-t/2}H{f(.42)}C{f(.62)} {-t/2} {f(.62)} {-c-q} {f(.84)} {-c-q}H{L}V{-c+q}H{f(.88)}C{f(.76)} {-c+q} {f(.72)} {-t*.1} {f(.66)} 0C{f(.72)} {t*.1} {f(.76)} {c-q} {f(.88)} {c-q}H{L}V{c+q}H{f(.84)}C{f(.62)} {c+q} {f(.62)} {t/2} {f(.42)} {t/2}H0Z"
    s = d + yol(o, u, "#8f2f33", 3 / b if b < 1 else 3) + kirp(o, "".join(cizgi(f1(L * i / 26), -p - t, f1(L * i / 26), p + t, "#b04a4c", L / 95, op=.55) for i in range(1, 26))) + yol(o, "none", "#8f2f33", 3)
    s += cizgi(L, -c - q, L, -c + q, "#5d1a20", L / 32) + cizgi(L, c - q, L, c + q, "#5d1a20", L / 32)
    if cek: s += el(f(.24), 0, L * .085, t * .24, "#7a4aa3", "#3f2563", 2.5) + el(f(.255), 0, t * .07, renk="#3f2563", c="none", k=0)
    return g(s, x, y, b)
