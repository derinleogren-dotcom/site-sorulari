"""Veri tablosu, veri grafiği ve belge kartı çizimleri (SVG). Sahne görselleri burada çizilmez (Gemini/ChatGPT)."""
import re, math, html
K, M, A, Z, C = "#1e3a8a", "#2563eb", "#a9c1f7", "#e8efff", "#1f2a33"
RENK = ["#2563eb", "#f59e0b", "#15936b", "#d9465f", "#7c5cc4", "#5b6b7a"]
F = 'font-family="Inter, Source Sans 3, Arial, sans-serif"'
def _duz(s): return re.sub(r"<[^>]+>", "", str(s))
def _ic(s):
    o = ""
    for p in re.split(r"(<sup>.*?</sup>)", str(s)):
        m = re.match(r"<sup>(.*?)</sup>", p)
        o += f'<tspan dy="-7" font-size="70%">{html.escape(m[1])}</tspan><tspan dy="7">\u200b</tspan>' if m else html.escape(re.sub(r"<[^>]+>", "", p))
    return o
def en(s, b): return len(_duz(s)) * b * .56
def yaz(x, y, s, b=17, r=C, a="middle", w=500): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{b}" fill="{r}" text-anchor="{a}" font-weight="{w}">{_ic(s)}</text>'
def dik(x, y, w, h, f, s="none", rx=0, sw=1.2): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" stroke="{s}" stroke-width="{sw}" rx="{rx}"/>'
def cz(x1, y1, x2, y2, r="#cfd8e3", w=1.2, d=""): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{r}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"
def svg(w, h, g): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" {F}>{dik(0,0,w,h,"#fff")}{g}</svg>'
def sar(s, gen, b):
    L, c = [], ""
    for k in str(s).split(" "):
        if c and en(c + " " + k, b) > gen: L.append(c); c = k
        else: c = (c + " " + k).strip()
    return L + [c]
def tablo(bas, sat, ust=None):
    n = len(bas); g = [max(max(en(x, 17) for x in _duz(bas[i]).split(" ") or [""]), max([en(r[i], 17) for r in sat] + [0]), min(en(bas[i], 17), 130)) + 26 for i in range(n)]
    T = sum(g); W = max(420, T); g = [x * W / T for x in g]; o = ""; y = 8
    if ust: o += yaz(W/2 + 8, 28, ust, 18, K, w=700); y = 42
    hb = [sar(b, g[i] - 14, 17) for i, b in enumerate(bas)]; h = 16 + 20 * max(map(len, hb)); x = 8
    for i in range(n):
        o += dik(x, y, g[i], h, M, "#fff")
        for j, l in enumerate(hb[i]): o += yaz(x + g[i]/2, y + h/2 + 6 + (j - (len(hb[i])-1)/2) * 20, l, 17, "#fff", w=700)
        x += g[i]
    y += h
    for k, r in enumerate(sat):
        x = 8
        for i in range(n):
            o += dik(x, y, g[i], 34, "#fff" if k % 2 else Z, "#b8c8ea") + yaz(x + g[i]/2, y + 23, r[i], 17, w=700 if i == 0 else 500); x += g[i]
        y += 34
    return svg(W + 16, y + 8, o)
def _bin(v): 
    s = f"{v:g}" if v == int(v) else f"{v}".replace(".", ",")
    return re.sub(r"(?<=\d)(?=(\d{3})+$)", " ", s) if len(s) > 4 and "," not in s else s
def _eksen(ust, adim, y_ad, x_ad, W, H, alt=0):
    o = ""; f = lambda v: 40 + (H - 95) * (1 - (v - alt) / (ust - alt)); v = alt
    while v <= ust + 1e-9: o += cz(66, f(v), W - 16, f(v), C if v == alt else "#d5dbe3", 1.6 if v == alt else 1) + yaz(58, f(v) + 5, _bin(round(v, 6)), 15, a="end"); v += adim
    o += cz(66, 32, 66, f(alt), C, 1.6)
    return o + yaz(20, 22, y_ad, 15, K, "start", 700) + (yaz(W/2 + 25, H - 8, x_ad, 15, K, w=700) if x_ad else ""), f
def _adim(m): 
    for e in range(-2, 7):
        for c in (1, 2, 2.5, 5):
            if m / (c * 10**e) <= 6: return c * 10**e
def sutun(kat, seri, y="", x="", deger=True, adim=None):
    if not isinstance(seri, dict): seri = {"": seri}
    m = max(max(v) for v in seri.values()); ad = adim or _adim(m); ust = ad * math.ceil(m / ad - 1e-9); W, H = max(480, 90 + len(kat) * max(74, 40 * len(seri) + 26)), 330
    o, f = _eksen(ust, ad, y, x, W, H); a = (W - 90) / len(kat); b = min(46, (a - 18) / len(seri))
    for i, k in enumerate(kat):
        c = 72 + a * (i + .5)
        for j, (n, v) in enumerate(seri.items()):
            xx = c + (j - len(seri)/2) * b; r = [M, A, "#f59e0b"][j] if len(seri) > 1 else M
            o += dik(xx, f(v[i]), b - 3, f(0) - f(v[i]), r) + (yaz(xx + b/2 - 1, f(v[i]) - 5, _bin(v[i]), 15, w=700) if deger else "")
        for q, l in enumerate(sar(k, a - 4, 15)): o += yaz(c, f(0) + 20 + 16 * q, l, 15)
    if len(seri) > 1:
        xx = W - 20 - sum(en(n, 14) + 34 for n in seri)
        for j, n in enumerate(seri): o += dik(xx, 8, 14, 14, [M, A, "#f59e0b"][j]) + yaz(xx + 19, 20, n, 14, a="start"); xx += en(n, 14) + 34
    return svg(W, H, o)
def cizgi(kat, seri, y="", x="", deger=False, adim=None, alt=0):
    if not isinstance(seri, dict): seri = {"": seri}
    m = max(max(v) for v in seri.values()); ad = adim or _adim(m - alt); ust = alt + ad * math.ceil((m - alt) / ad - 1e-9); W, H = max(480, 90 + len(kat) * 72), 330
    o, f = _eksen(ust, ad, y, x, W, H, alt); a = (W - 100) / len(kat); X = [80 + a * (i + .5) for i in range(len(kat))]
    for i, k in enumerate(kat): o += cz(X[i], 40, X[i], f(alt), "#e6eaf0") + yaz(X[i], f(alt) + 20, k, 15)
    for j, (n, v) in enumerate(seri.items()):
        r = RENK[j]; d = "7 4" if j else ""
        for i in range(len(v) - 1): o += cz(X[i], f(v[i]), X[i+1], f(v[i+1]), r, 2.6, d)
        for i, q in enumerate(v): o += (f'<circle cx="{X[i]:.1f}" cy="{f(q):.1f}" r="5" fill="{r}"/>' if not j else dik(X[i]-5, f(q)-5, 10, 10, r)) + (yaz(X[i], f(q) - 10, _bin(q), 15, w=700) if deger else "")
    if len(seri) > 1:
        xx = W - 20 - sum(en(n, 14) + 40 for n in seri)
        for j, n in enumerate(seri): o += cz(xx, 15, xx + 20, 15, RENK[j], 3, "7 4" if j else "") + yaz(xx + 25, 20, n, 14, a="start"); xx += en(n, 14) + 40
    return svg(W, H, o)
def daire(v, yazi=None, ust=None):
    """v: {ad: değer}; yazi: {ad: dilime yazılacak metin} (verilmezse boş)."""
    T = sum(v.values()); o = ""; a = -90; cx, cy, r = 160, 165, 125
    if ust: o += yaz(250, 22, ust, 17, K, w=700)
    for i, (n, q) in enumerate(v.items()):
        d = 360 * q / T; p = lambda t, k=r: (cx + k * math.cos(math.radians(t)), cy + 10 + k * math.sin(math.radians(t))); (x1, y1), (x2, y2) = p(a), p(a + d); c = RENK[i % 6]
        o += f'<path d="M{cx} {cy+10}L{x1:.2f} {y1:.2f}A{r} {r} 0 {int(d>180)} 1 {x2:.2f} {y2:.2f}Z" fill="{c}" fill-opacity=".82" stroke="#fff" stroke-width="2.5"/>'
        t = (yazi or {}).get(n)
        if t: xm, ym = p(a + d/2, r * .64); o += yaz(xm, ym + 6, t, 17, "#fff", w=700)
        yy = 175 + (i - (len(v)-1)/2) * 34; o += dik(320, yy - 14, 18, 18, c) + yaz(346, yy + 1, n, 17, a="start"); a += d
    return svg(max(500, 370 + max(en(n, 17) for n in v)), 320, o)
def nokta(P, x="", y="", ux=None, uy=None, ax=1, ay=1):
    ux = ux or max(p[1] for p in P) + 1; uy = uy or max(p[2] for p in P) + 1; W, H = 500, 340
    X = lambda v: 60 + (W - 90) * v / ux; Y = lambda v: 40 + (H - 90) * (1 - v / uy); o = ""
    i = 0
    while i <= ux + 1e-9: o += cz(X(i), 40, X(i), Y(0), C if i == 0 else "#d5dbe3") + yaz(X(i), Y(0) + 20, _bin(i), 15); i += ax
    i = 0
    while i <= uy + 1e-9: o += cz(60, Y(i), W - 30, Y(i), C if i == 0 else "#d5dbe3") + (yaz(52, Y(i) + 5, _bin(i), 15, a="end") if i else ""); i += ay
    for n, a, b in P: o += f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="6" fill="{K}"/>' + yaz(X(a) + 11, Y(b) - 8, n, 17, w=700, a="start")
    return svg(W, H, o + yaz(16, 22, y, 15, K, "start", 700) + yaz(W/2, H - 8, x, 15, K, w=700))
def belge(bas, sat, no=False):
    """Fiş, ilan, duyuru, not, çözüm kartı. Satır (a, b) ise iki yana yazılır; düz metin sarılır."""
    W = 470; o = ""; y = 70
    for i, s in enumerate(sat, 1):
        if isinstance(s, (tuple, list)):
            o += yaz(28, y + 18, s[0], 17, a="start") + yaz(W - 28, y + 18, s[1], 17, a="end", w=700) + cz(28, y + 28, W - 28, y + 28, "#d5dbe3", 1, "3 3"); y += 36
        else:
            sol = 28
            if no: o += f'<circle cx="38" cy="{y+12}" r="12" fill="{M}"/>' + yaz(38, y + 18, i, 15, "#fff", w=700); sol = 60
            for l in sar(s, W - 28 - sol, 17): o += yaz(sol, y + 18, l, 17, a="start"); y += 24
            y += 10
    return svg(W, y + 12, dik(6, 6, W - 12, y, "#fbfcff", "#8aa5e6", 10, 1.6) + dik(6, 6, W - 12, 46, Z, "#8aa5e6", 10, 1.6) + yaz(W/2, 36, bas, 19, K, w=700) + o)
