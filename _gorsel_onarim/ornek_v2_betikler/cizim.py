"""Örnek setler için veri grafikleri (SVG) ve Gemini görseline numara/etiket bindirme."""
import os, html
F = 'font-family="Arial, Liberation Sans, sans-serif"'
def esc(s): return html.escape(str(s))
def svg(w, h, ic): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="#fff"/>{ic}</svg>'
def t(x, y, s, fs=30, a="middle", w="normal", c="#1d2a33"): return f'<text x="{x}" y="{y}" {F} font-size="{fs}" font-weight="{w}" fill="{c}" text-anchor="{a}">{esc(s)}</text>'

def bar(baslik, etiketler, seriler, yad, ymax, adim, renkler, W=1200, H=760, lejant=None, deger=True, ondalik=False):
    L, R, T, B = 150, 60, 110, 150; pw, ph = W-L-R, H-T-B
    o = [t(W/2, 60, baslik, 36, w="bold")]
    v = 0
    while v <= ymax + 1e-9:
        y = T + ph - v/ymax*ph
        o.append(f'<line x1="{L}" y1="{y:.0f}" x2="{W-R}" y2="{y:.0f}" stroke="#d6dde2" stroke-width="2"/>')
        o.append(t(L-16, y+10, (f"{v:g}".replace(".", ",")), 26, "end")); v += adim
    o.append(f'<text {F} font-size="28" fill="#1d2a33" text-anchor="middle" transform="translate(40,{T+ph/2}) rotate(-90)">{esc(yad)}</text>')
    n, k = len(etiketler), len(seriler); gw = pw/n; bw = gw*0.7/k
    for i, e in enumerate(etiketler):
        for j, s in enumerate(seriler):
            val = s[i]; x = L + i*gw + gw*0.15 + j*bw; h = val/ymax*ph; y = T+ph-h
            o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw-6:.0f}" height="{h:.0f}" fill="{renkler[j]}"/>')
            if deger: o.append(t(x+(bw-6)/2, y-12, (f"{val:g}".replace(".", ",")), 26, w="bold"))
        for r, satir in enumerate(e.split("\n")): o.append(t(L+i*gw+gw/2, T+ph+42+r*32, satir, 28))
    o.append(f'<line x1="{L}" y1="{T+ph}" x2="{W-R}" y2="{T+ph}" stroke="#1d2a33" stroke-width="3"/>')
    if lejant:
        x = W-R-380
        for j, ad in enumerate(lejant):
            o.append(f'<rect x="{x}" y="{95+j*40}" width="28" height="28" fill="{renkler[j]}"/>' + t(x+40, 118+j*40, ad, 28, "start"))
    return svg(W, H, "".join(o))

def cizgi(baslik, xler, seriler, adlar, renkler, yad, ymax, adim, W=1200, H=760, not_=None):
    L, R, T, B = 150, 70, 110, 120; pw, ph = W-L-R, H-T-B
    o = [t(W/2, 60, baslik, 36, w="bold")]
    v = 0
    while v <= ymax:
        y = T+ph-v/ymax*ph
        o.append(f'<line x1="{L}" y1="{y:.0f}" x2="{W-R}" y2="{y:.0f}" stroke="#d6dde2" stroke-width="2"/>' + t(L-16, y+10, v, 26, "end")); v += adim
    o.append(f'<text {F} font-size="28" fill="#1d2a33" text-anchor="middle" transform="translate(40,{T+ph/2}) rotate(-90)">{esc(yad)}</text>')
    X = lambda i: L + 40 + i*(pw-80)/(len(xler)-1)
    for i, x in enumerate(xler): o.append(t(X(i), T+ph+44, x, 28))
    for s, ad, r in zip(seriler, adlar, renkler):
        pts = " ".join(f"{X(i):.0f},{T+ph-v/ymax*ph:.0f}" for i, v in enumerate(s))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{r}" stroke-width="6"/>')
        for i, v in enumerate(s):
            cx, cy = X(i), T+ph-v/ymax*ph
            o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="10" fill="{r}"/>' + t(cx, cy-20, v, 26, w="bold", c=r))
    o.append(f'<line x1="{L}" y1="{T+ph}" x2="{W-R}" y2="{T+ph}" stroke="#1d2a33" stroke-width="3"/>')
    for j, (ad, r) in enumerate(zip(adlar, renkler)):
        o.append(f'<rect x="{L+30}" y="{T+10+j*42}" width="40" height="10" fill="{r}"/>' + t(L+82, T+26+j*42, ad, 28, "start"))
    if not_: o.append(t(W-R, H-20, not_, 24, "end", c="#5b6770"))
    return svg(W, H, "".join(o))

def pasta(baslik, dilimler, renkler, W=1200, H=700):
    import math
    o = [t(W/2, 60, baslik, 36, w="bold")]
    cx, cy, r = 360, 390, 270; top = sum(v for _, v in dilimler); a = -math.pi/2
    for (ad, v), c in zip(dilimler, renkler):
        b = a + 2*math.pi*v/top
        x1, y1, x2, y2 = cx+r*math.cos(a), cy+r*math.sin(a), cx+r*math.cos(b), cy+r*math.sin(b)
        o.append(f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {1 if b-a>math.pi else 0} 1 {x2:.1f},{y2:.1f} Z" fill="{c}" stroke="#fff" stroke-width="5"/>')
        m = (a+b)/2; o.append(t(cx+r*0.62*math.cos(m), cy+r*0.62*math.sin(m)+14, v, 44, w="bold", c="#fff")); a = b
    for j, ((ad, v), c) in enumerate(zip(dilimler, renkler)):
        o.append(f'<rect x="700" y="{230+j*80}" width="44" height="44" fill="{c}"/>' + t(764, 264+j*80, ad, 32, "start"))
    return svg(W, H, "".join(o))

def cizelge(baslik, gunler, saatler, bloklar, lejant, W=1200, H=800):
    """bloklar: (gün_i, saat_i, renk, yarim) yarim: None|'sol'|'sag'"""
    L, T = 190, 140; cw, ch = (W-L-40)/len(gunler), (H-T-170)/len(saatler)
    o = [t(W/2, 60, baslik, 36, w="bold")]
    for i, g in enumerate(gunler): o.append(t(L+i*cw+cw/2, T-20, g, 30, w="bold"))
    for j, s in enumerate(saatler): o.append(t(L-20, T+j*ch+ch/2+10, s, 28, "end"))
    for i in range(len(gunler)):
        for j in range(len(saatler)):
            o.append(f'<rect x="{L+i*cw:.0f}" y="{T+j*ch:.0f}" width="{cw:.0f}" height="{ch:.0f}" fill="#f6f8f9" stroke="#c9d2d8" stroke-width="2"/>')
    for gi, si, c, y in bloklar:
        x, w = L+gi*cw+8, cw-16
        if y == "sol": w = w/2-4
        if y == "sag": x, w = x+w/2+4, w/2-4
        o.append(f'<rect x="{x:.0f}" y="{T+si*ch+8:.0f}" width="{w:.0f}" height="{ch-16:.0f}" rx="10" fill="{c}"/>')
    for k, (ad, c) in enumerate(lejant):
        x = 30 + (k % 3)*390; y = H-120 + (k//3)*52
        o.append(f'<rect x="{x}" y="{y}" width="36" height="36" rx="6" fill="{c}"/>' + t(x+50, y+28, ad, 28, "start"))
    return svg(W, H, "".join(o))

def tablo(baslik, basliklar, satirlar, genis, W=1300, renk="#5e0f22"):
    rh = 84; T = 100; H = T + rh*(len(satirlar)+1) + 30; o = [t(W/2, 60, baslik, 36, w="bold")]
    x0 = (W-sum(genis))/2
    def satir(y, hucreler, bas):
        x = x0; r = []
        for h, g in zip(hucreler, genis):
            r.append(f'<rect x="{x}" y="{y}" width="{g}" height="{rh}" fill="{renk if bas else "#fff"}" stroke="#9aa6ae" stroke-width="2"/>')
            r.append(t(x+g/2, y+rh/2+12, h, 34, w="bold" if bas else "normal", c="#fff" if bas else "#1d2a33")); x += g
        return "".join(r)
    o.append(satir(T, basliklar, True))
    for i, s in enumerate(satirlar): o.append(satir(T+rh*(i+1), s, False))
    return svg(W, H, "".join(o))

def seritt(baslik, olaylar, W=1300, H=800, renk="#9b1d3a"):
    o = [t(W/2, 60, baslik, 36, w="bold")]; y = 420; n = len(olaylar); x0, x1 = 135, W-135
    o.append(f'<line x1="{x0-40}" y1="{y}" x2="{x1+40}" y2="{y}" stroke="{renk}" stroke-width="8"/>')
    for i, (tarih, metin) in enumerate(olaylar):
        x = x0 + i*(x1-x0)/(n-1); ust = i % 2 == 0; yy = y-60 if ust else y+60
        o.append(f'<circle cx="{x:.0f}" cy="{y}" r="16" fill="{renk}"/><line x1="{x:.0f}" y1="{y}" x2="{x:.0f}" y2="{yy}" stroke="{renk}" stroke-width="3"/>')
        by = yy-230 if ust else yy
        o.append(f'<rect x="{x-118:.0f}" y="{by}" width="236" height="230" rx="12" fill="#f8e8ec" stroke="{renk}" stroke-width="3"/>')
        o.append(t(x, by+46, tarih, 32, w="bold", c=renk))
        for r, sat in enumerate(metin.split("\n")): o.append(t(x, by+96+r*40, sat, 27))
    return svg(W, H, "".join(o))

def bindir(png_yol, svg_dosya, W, H, etiketler, bekleyen_kod=None):
    """Gemini PNG'si üstüne etiket. etiketler: (x, y, metin). PNG yoksa yer tutucu."""
    rel = os.path.relpath(png_yol, os.path.dirname(svg_dosya)) if png_yol and os.path.exists(png_yol) else None
    o = []
    if rel: o.append(f'<image x="0" y="0" width="{W}" height="{H}" href="{rel}" xlink:href="{rel}" preserveAspectRatio="xMidYMid slice"/>')
    else:
        o.append(f'<rect x="6" y="6" width="{W-12}" height="{H-12}" fill="#f2f4f5" stroke="#9aa6ae" stroke-width="4" stroke-dasharray="18 12"/>')
        o.append(t(W/2, H/2-10, "Gemini görseli bekleniyor", 44, w="bold", c="#5b6770") + t(W/2, H/2+50, bekleyen_kod or "", 34, c="#5b6770"))
    for x, y, m in etiketler:
        w = 30 + 22*len(str(m))
        o.append(f'<rect x="{x-w/2:.0f}" y="{y-34}" width="{w:.0f}" height="52" rx="26" fill="#fff" stroke="#1d2a33" stroke-width="3"/>' + t(x, y+4, m, 32, w="bold"))
    open(svg_dosya, "w").write(svg(W, H, "".join(o)))
