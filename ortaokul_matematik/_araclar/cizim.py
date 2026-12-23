"""Tablo, grafik, belge kartı, geometri ve model çizimleri (SVG). İnsanlı ya da ayrıntılı sahneler burada çizilmez (Gemini/ChatGPT)."""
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
def _adim(m, tam=False): 
    for e in range(-2, 7):
        for c in (1, 2, 2.5, 5):
            if m / (c * 10**e) <= 6 and not (tam and c * 10**e != int(c * 10**e)): return c * 10**e
def sutun(kat, seri, y="", x="", deger=True, adim=None):
    if not isinstance(seri, dict): seri = {"": seri}
    m = max(max(v) for v in seri.values()); ad = adim or _adim(m, all(z == int(z) for v in seri.values() for z in v)); ust = ad * math.ceil(m / ad - 1e-9); W, H = max(480, 90 + len(kat) * max(74, 40 * len(seri) + 26)), 330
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
def _ek(f, seri, n, i):
    """Değer etiketi: iki seri birbirine yakınsa alttaki noktanın etiketi noktanın altına yazılır."""
    y = f(seri[n][i]); return 24 if any(0 < y - f(v[i]) < 34 or (v[i] == seri[n][i] and list(seri).index(m) < list(seri).index(n)) for m, v in seri.items() if m != n) else -10
def cizgi(kat, seri, y="", x="", deger=False, adim=None, alt=0):
    if not isinstance(seri, dict): seri = {"": seri}
    m = max(max(v) for v in seri.values()); ad = adim or _adim(m - alt, all(z == int(z) for v in seri.values() for z in v)); ust = alt + ad * math.ceil((m - alt) / ad - 1e-9); W, H = max(480, 90 + len(kat) * 72), 330
    o, f = _eksen(ust, ad, y, x, W, H, alt); a = (W - 100) / len(kat); X = [80 + a * (i + .5) for i in range(len(kat))]
    for i, k in enumerate(kat): o += cz(X[i], 40, X[i], f(alt), "#e6eaf0") + yaz(X[i], f(alt) + 20, k, 15)
    for j, (n, v) in enumerate(seri.items()):
        r = RENK[j]; d = "7 4" if j else ""
        for i in range(len(v) - 1): o += cz(X[i], f(v[i]), X[i+1], f(v[i+1]), r, 2.6, d)
        for i, q in enumerate(v): o += (f'<circle cx="{X[i]:.1f}" cy="{f(q):.1f}" r="5" fill="{r}"/>' if not j else dik(X[i]-5, f(q)-5, 10, 10, r)) + (yaz(X[i], f(q) + _ek(f, seri, n, i), _bin(q), 15, w=700) if deger else "")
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
# ---- geometri ve modeller ----
ACIK = ["#cfe0ff", "#ffe3b0", "#c9ecd9", "#f8cfd7", "#dfd6f5", "#dfe4ea"]
def sayidogru(a, b, bol=1, nok=None, yazili=None, W=520):
    """a..b arası sayı doğrusu; her birim `bol` eş parçaya bölünür. nok: {ad: değer}; yazili: altına sayısı yazılacak değerler (verilmezse tam sayılar; liste ya da {değer: "yazı"})."""
    H = 110; X = lambda v: 40 + (W - 80) * (v - a) / (b - a); y = 62; o = cz(14, y, W - 14, y, C, 2)
    for x, s in ((14, 1), (W - 14, -1)): o += f'<path d="M{x} {y}l{9*s} -5v10Z" fill="{C}"/>'
    yz = yazili if isinstance(yazili, dict) else {v: _bin(v) for v in (yazili if yazili is not None else range(math.ceil(a), math.floor(b) + 1))}
    for i in range(round((b - a) * bol) + 1): v = a + i / bol; t = abs(v - round(v)) < 1e-9; o += cz(X(v), y - (10 if t else 6), X(v), y + (10 if t else 6), C, 2 if t else 1.3)
    for v, t in yz.items(): o += yaz(X(v), y + 32, t, 16)
    for n, v in (nok or {}).items(): o += f'<circle cx="{X(v):.1f}" cy="{y}" r="6.5" fill="{M}"/>' + yaz(X(v), y - 18, n, 17, K, w=700)
    return svg(W, H, o)
def izgara(sat, sut, boya=None, kare=34, yazi=None):
    """sat x sut birim kare; boya: {(satır, sütun): renk no} ya da [(satır, sütun)…]; yazi: {(satır, sütun): metin}. Sayma 1'den başlar, 1. satır üsttedir."""
    b = boya if isinstance(boya, dict) else {k: 0 for k in boya or []}; o = ""
    for i in range(1, sat + 1):
        for j in range(1, sut + 1):
            o += dik(12 + (j-1)*kare, 12 + (i-1)*kare, kare, kare, RENK[b[i, j]] if (i, j) in b else "#fff", "#7f8ea3", sw=1.1)
            if yazi and (i, j) in yazi: o += yaz(12 + (j-.5)*kare, 18 + (i-.5)*kare, yazi[i, j], min(17, kare*.5), "#fff" if (i, j) in b else C, w=700)
    return svg(24 + sut*kare, 24 + sat*kare, o)
def kesir(modeller, tur="serit"):
    """modeller: [(ad, parça, boyalı), …]; tur "serit" ya da "daire". Boyalı sayısı parçadan çoksa ikinci bütün de çizilir."""
    o = ""; y = 14
    if tur == "serit":
        for k, (ad, p, b) in enumerate(modeller):
            n = max(1, math.ceil(b / p)); x0 = 30 + max(en(m[0], 17) for m in modeller); g = (520 - x0 - 20 * n) / n
            o += yaz(14, y + 27, ad, 17, a="start", w=700)
            for t in range(n):
                for i in range(p): o += dik(x0 + t * (g + 20) + i * g / p, y, g / p, 40, RENK[k % 6] if t * p + i < b else "#fff", "#46566b", sw=1.4)
            y += 58
        return svg(530, y, o)
    x = 20
    for k, (ad, p, b) in enumerate(modeller):
        n = max(1, math.ceil(b / p)); x1 = x
        for t in range(n):
            cx, cy, r = x + 62, 76, 60; q = lambda i: (cx + r * math.sin(2*math.pi*i/p), cy - r * math.cos(2*math.pi*i/p))
            for i in range(p):
                (a1, b1), (a2, b2) = q(i), q(i + 1); d = RENK[k % 6] if t * p + i < b else "#fff"
                o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{d}" stroke="#46566b" stroke-width="1.4"/>' if p == 1 else f'<path d="M{cx} {cy}L{a1:.1f} {b1:.1f}A{r} {r} 0 {int(p<2)} 1 {a2:.1f} {b2:.1f}Z" fill="{d}" stroke="#46566b" stroke-width="1.4"/>'
            x += 136
        o += yaz((x1 + x - 12) / 2, 162, ad, 17, w=700); x += 14
    return svg(x, 176, o)
def yatay(kat, v, ad="", deger=True, adim=None):
    """Yatay sütun grafiği."""
    m = max(v); a = adim or _adim(m, all(z == int(z) for z in v)); u = a * math.ceil(m / a - 1e-9); L = 24 + max(en(k, 15) for k in kat); W = 520; H = 60 + 40 * len(kat); X = lambda z: L + (W - L - 40) * z / u; o = ""; t = 0
    while t <= u + 1e-9: o += cz(X(t), 10, X(t), H - 46, C if t == 0 else "#d5dbe3") + yaz(X(t), H - 28, _bin(round(t, 6)), 15); t += a
    for i, (k, z) in enumerate(zip(kat, v)): o += dik(L, 18 + 40*i, X(z) - L, 26, RENK[i % 6]) + yaz(L - 8, 37 + 40*i, k, 15, a="end") + (yaz(X(z) + 6, 37 + 40*i, _bin(z), 15, a="start", w=700) if deger else "")
    return svg(W, H, o + yaz((L + W - 40) / 2, H - 6, ad, 15, K, w=700))
def kartlar(L, renk=None, W=520):
    """Yan yana sayı/ifade kartları: ["3/4", …] ya da [("I", "3/4"), …] (etiket kartın altına yazılır)."""
    n = len(L); g = (W - 20 - 14 * (n - 1)) / n; e = isinstance(L[0], (tuple, list)); o = ""; b = min(24, *(g / max(1, len(_duz(z[1] if e else z))) / .6 for z in L))
    for i, z in enumerate(L):
        x = 10 + i * (g + 14); o += dik(x, 10, g, 64, ACIK[(renk or 0) % 6 if renk is not None else i % 6], "#46566b", 10, 1.4) + yaz(x + g/2, 50, z[1] if e else z, b, w=700)
        if e: o += yaz(x + g/2, 98, z[0], 17, K, w=700)
    return svg(W, 110 if e else 84, o)
def sekil(W, H, P):
    """Serbest geometri çizimi. P sıralı komut listesi (y aşağı doğru artar):
    ("cokgen", [(x, y)…], renk no ya da None, [köşe adları])  ("cizgi", x1, y1, x2, y2, kesikli=0/1)  ("ok", x1, y1, x2, y2)
    ("cember", cx, cy, r, renk no ya da None)  ("dilim", cx, cy, r, başlangıç°, bitiş°, renk no)  (açılar sağdan başlar, saat yönünün tersine artar)
    ("aci", (köşe), (kol1), (kol2), "yazı")  ("dik", (köşe), (kol1), (kol2))  ("olcu", x1, y1, x2, y2, "6 cm", uzaklık)  ("nokta", x, y, "ad")  ("yazi", x, y, "metin", boyut)"""
    o = ""; h = math.hypot
    pol = lambda c, r, t: (c[0] + r * math.cos(math.radians(t)), c[1] - r * math.sin(math.radians(t)))
    for k, *a in P:
        if k == "cokgen":
            N = a[0]; mx, my = sum(p[0] for p in N) / len(N), sum(p[1] for p in N) / len(N)
            o += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in N)}" fill="{ACIK[a[1]] if len(a) > 1 and a[1] is not None else "none"}" stroke="{C}" stroke-width="2" stroke-linejoin="round"/>'
            for (x, y), n in zip(N, a[2] if len(a) > 2 else []): d = h(x - mx, y - my) or 1; o += yaz(x + 17 * (x - mx) / d, y + 6 + 17 * (y - my) / d, n, 17, w=700)
        elif k == "cizgi": o += cz(*a[:4], C, 2, "6 5" if len(a) > 4 and a[4] else "")
        elif k == "ok": x1, y1, x2, y2 = a; t = math.degrees(math.atan2(y2 - y1, x2 - x1)); o += cz(x1, y1, x2, y2, C, 2) + f'<path transform="translate({x2:.1f} {y2:.1f}) rotate({t:.1f})" d="M2 0l-12 -6v12Z" fill="{C}"/>'
        elif k == "cember": o += f'<circle cx="{a[0]}" cy="{a[1]}" r="{a[2]}" fill="{ACIK[a[3]] if len(a) > 3 and a[3] is not None else "none"}" stroke="{C}" stroke-width="2"/>'
        elif k == "dilim": c = a[:2]; (x1, y1), (x2, y2) = pol(c, a[2], a[3]), pol(c, a[2], a[4]); o += f'<path d="M{c[0]} {c[1]}L{x1:.1f} {y1:.1f}A{a[2]} {a[2]} 0 {int((a[4]-a[3]) % 360 > 180)} 0 {x2:.1f} {y2:.1f}Z" fill="{ACIK[a[5]]}" stroke="{C}" stroke-width="1.8"/>'
        elif k in ("aci", "dik"):
            c, p, q = a[:3]; t1, t2 = (math.degrees(math.atan2(c[1] - z[1], z[0] - c[0])) % 360 for z in (p, q))
            if (t2 - t1) % 360 > 180: t1, t2 = t2, t1
            f = (t2 - t1) % 360
            if k == "dik": u, v = pol(c, 15, t1), pol(c, 15, t2); o += f'<path d="M{u[0]:.1f} {u[1]:.1f}L{u[0]+v[0]-c[0]:.1f} {u[1]+v[1]-c[1]:.1f}L{v[0]:.1f} {v[1]:.1f}" fill="none" stroke="{M}" stroke-width="2"/>'
            else: r = 26; u, v = pol(c, r, t1), pol(c, r, t2); m = pol(c, r + 20 + (10 if f < 50 else 0), t1 + f/2); o += f'<path d="M{u[0]:.1f} {u[1]:.1f}A{r} {r} 0 0 0 {v[0]:.1f} {v[1]:.1f}" fill="none" stroke="{M}" stroke-width="2.2"/>' + yaz(m[0], m[1] + 6, a[3], 16, K, w=700)
        elif k == "olcu": x1, y1, x2, y2, s = a[:5]; u = a[5] if len(a) > 5 else 16; d = h(x2 - x1, y2 - y1); o += yaz((x1 + x2)/2 + u * (y2 - y1)/d, (y1 + y2)/2 + 6 - u * (x2 - x1)/d, s, 17, w=700)
        elif k == "nokta": o += f'<circle cx="{a[0]}" cy="{a[1]}" r="4.5" fill="{K}"/>' + yaz(a[0] + 9, a[1] - 9, a[2], 17, w=700, a="start")
        elif k == "yazi": o += yaz(a[0], a[1], a[2], a[3] if len(a) > 3 else 17, w=700)
        else: raise ValueError(k)
    return svg(W, H, o)
def prizma(a, b, c, ea="", eb="", ec="", birim=False, olcek=None, renk=0):
    """Dikdörtgenler prizması/küp: a en (ön yüz), b derinlik, c yükseklik; e* kenar yazıları; birim=True ise birimküplere bölünür."""
    k = olcek or min(300 / (a + b * .5), 210 / (c + b * .5)); d = b * k * .5 * .85; x, y = max(50, 22 + en(ec, 17) * 1.1), 20 + d; w, h = a * k, c * k; o = ""
    o += f'<polygon points="{x},{y} {x+d:.1f},{y-d:.1f} {x+w+d:.1f},{y-d:.1f} {x+w:.1f},{y}" fill="#eef4ff" stroke="{C}" stroke-width="2"/><polygon points="{x+w:.1f},{y} {x+w+d:.1f},{y-d:.1f} {x+w+d:.1f},{y+h-d:.1f} {x+w:.1f},{y+h:.1f}" fill="#b5c6e8" stroke="{C}" stroke-width="2"/>' + dik(x, y, w, h, ACIK[renk], C, sw=2)
    if birim:
        for i in range(1, a): o += cz(x+i*k, y, x+i*k, y+h, C, 1.1) + cz(x+i*k, y, x+i*k+d, y-d, C, 1.1)
        for i in range(1, c): o += cz(x, y+i*k, x+w, y+i*k, C, 1.1) + cz(x+w, y+i*k, x+w+d, y+i*k-d, C, 1.1)
        for i in range(1, b): e = d*i/b; o += cz(x+e, y-e, x+w+e, y-e, C, 1.1) + cz(x+w+e, y-e, x+w+e, y+h-e, C, 1.1)
    if ea: o += yaz(x + w/2, y + h + 24, ea, 17, w=700)
    if ec: o += yaz(x - 8, y + h/2 + 6, ec, 17, a="end", w=700)
    if eb: o += yaz(x + w + d/2 + 10, y + h - d/2 + 18, eb, 17, a="start", w=700)
    return svg(x + w + d + 80, y + h + 36, o)
def kupler(yuk, k=34, renk="mavi"):
    """Eş küplerden yapı. yuk: satırlar arkadan öne, sütunlar soldan sağa sütun yükseklikleri; ön yüz sol alttan, sağ yüz sağ alttan görünür."""
    ust, on, yan = {"mavi": ("#dbe7ff", "#7ea6f5", "#a9c1f7"), "sari": ("#fff3c9", "#f7c948", "#fbe08a"), "yesil": ("#d8f1e3", "#6cc296", "#a3dcbd"), "kahve": ("#eadfd6", "#b08968", "#cbb09a")}[renk]
    R, S, mx = len(yuk), len(yuk[0]), max(map(max, yuk)); c, s = k * .866, k * .5; x0, y0 = 14 + (R - 1) * c + c, 14 + mx * k
    P = lambda i, j, z: (x0 + (j - i) * c, y0 + (i + j) * s - z * k); o = ""
    def yuz(n, f): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in n)}" fill="{f}" stroke="{C}" stroke-width="1.6" stroke-linejoin="round"/>'
    for i in range(R):
        for j in range(S):
            for z in range(yuk[i][j]):
                o += yuz([P(i+1, j, z), P(i+1, j+1, z), P(i+1, j+1, z+1), P(i+1, j, z+1)], on) + yuz([P(i+1, j+1, z), P(i, j+1, z), P(i, j+1, z+1), P(i+1, j+1, z+1)], yan) + yuz([P(i, j, z+1), P(i, j+1, z+1), P(i+1, j+1, z+1), P(i+1, j, z+1)], ust)
    return svg(28 + (R + S) * c, 28 + mx * k + (R + S) * s, o)
# ---- süreç ve etiket modelleri ----
def olay(son, L, etk, ilk=0, sag=""):
    """L: [(ad, [anlar])], etk: {değer: yazı}"""
    X = lambda v: 96 + 396 * (v - ilk) / (son - ilk); o = ""; n = len(L); H = 50 + 46 * n
    for v, t in etk.items(): o += cz(X(v), 14, X(v), H - 34, "#cfd8e3", 1.1, "4 4") + yaz(X(v), H - 14, t, 14)
    for j, (ad, P) in enumerate(L):
        y = 32 + 46 * j; o += cz(88, y, 500, y, C, 1.6) + yaz(80, y + 5, ad, 15, a="end", w=700)
        for v in P: o += (f'<circle cx="{X(v):.1f}" cy="{y}" r="7" fill="{M}"/>', dik(X(v) - 6, y - 6, 12, 12, "#d9465f"), f'<path d="M{X(v):.1f} {y-8}l8 14h-16Z" fill="#15936b"/>')[j]
    return svg(520, H, o + (yaz(505, H - 14, sag, 14, a="end") if sag else ""))
def bant(L, kes=None, W=520):
    """L: [(ad, uzunluk, yazı)]; kes: parça uzunluğu (kesik çizgi)."""
    m = max(z[1] for z in L); x0 = 18 + max(en(z[0], 16) for z in L); g = W - x0 - 20; o = ""
    for i, (ad, u, t) in enumerate(L):
        y = 34 + 62 * i; w = g * u / m; o += yaz(8, y + 20, ad, 16, a="start", w=700) + dik(x0, y, w, 28, ACIK[i % 6], "#46566b", 4, 1.5) + yaz(x0 + w/2, y - 7, t, 15, w=700)
        if kes:
            q = kes
            while q < u - 1e-9: o += cz(x0 + g*q/m, y - 3, x0 + g*q/m, y + 31, C, 1.6, "4 3"); q += kes
    return svg(W, 24 + 62 * len(L), o)
def ekran(L, renk="#a7f3a0"):
    """Dijital göstergeler: [(ad, yazı)]"""
    n = len(L); g = min(200, (508 - 14*(n-1)) / n); o = ""; b = min(30, *((g - 34) / max(1, len(t)) / .6 for _, t in L))
    for i, (ad, t) in enumerate(L):
        x = 6 + i * (g + 14); o += dik(x, 6, g, 84, "#5b6b7a", "#33414e", 14, 2) + dik(x + 10, 20, g - 20, 56, "#1f2a33", rx=6) + yaz(x + g/2, 57, t, b, renk, w=700) + yaz(x + g/2, 112, ad, 16, K, w=700)
    W = 12 + n*g + 14*(n-1); q = max(0, (420 - W) / 2); return svg(W + 2*q, 124, f'<g transform="translate({q:.0f} 0)">{o}</g>')
def etiket(L):
    """Fiyat/ürün etiketleri: [(ad, yazı)]"""
    n = len(L); g = (508 - 12*(n-1)) / n; o = ""; b = min(20, *((g - 40) / max(1, len(t)) / .57 for _, t in L))
    for i, (ad, t) in enumerate(L):
        x = 6 + i*(g + 12); o += f'<path d="M{x} 34L{x+18} 10H{x+g}V58H{x+18}Z" fill="{ACIK[(i+1) % 6]}" stroke="#46566b" stroke-width="1.6"/><circle cx="{x+18}" cy="34" r="4" fill="#fff" stroke="#46566b"/>' + yaz(x + g/2 + 10, 41, t, b, w=700) + yaz(x + g/2 + 6, 82, ad, 16, K, w=700)
    return svg(520, 94, o)
