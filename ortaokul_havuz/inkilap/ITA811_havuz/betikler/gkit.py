"""gkit: İnkılap (ve diğer dersler) için vektör ders kitabı stili SVG yardımcıları.
Stil: beyaz zemin, #333 ince kontur, düz dolgu, Arial; viewBox genişliği 400 (sütun ~88 mm → 1 birim ≈ 0,22 mm;
font 15 ≈ 9,4 pt baskıda). Görselde yazı yalnız vektör katmanda."""
import html, math
ANA, KOYU, ACIK = "#9b1d3a", "#5e0f22", "#f8e8ec"
KONTUR, YAZI = "#333", "#1d2a33"
PAL = ["#f8e8ec", "#e7f0f8", "#eef6e6", "#fdf1e3", "#f1eafe", "#fff7d6"]
PAL_K = ["#9b1d3a", "#2f6496", "#4d7d2a", "#b0640f", "#6a3fb0", "#9a7b00"]
W = 400
FS = 15

def esc(s): return html.escape(str(s), quote=False)

def wrap(s, maxw, fs=FS):
    """Arial için kaba genişlik: 0.53*fs/karakter."""
    cw = 0.53 * fs; n = max(4, int(maxw / cw)); out = []; line = ""
    for wd in str(s).split():
        if len(line) + len(wd) + (1 if line else 0) <= n: line = (line + " " + wd).strip()
        else: out.append(line); line = wd
    if line: out.append(line)
    return out

def text(x, y, s, fs=FS, c=YAZI, b=False, a="middle", it=False):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" fill="{c}" text-anchor="{a}"'
            + (' font-weight="bold"' if b else '') + (' font-style="italic"' if it else '') + f'>{esc(s)}</text>')

def tlines(x, y, lines, fs=FS, c=YAZI, b=False, a="middle", lh=1.25):
    return "".join(text(x, y + i * fs * lh, l, fs, c, b, a) for i, l in enumerate(lines))

def box(x, y, w, h, fill=ACIK, stroke=ANA, rx=8, sw=1.6):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def tbox(x, y, w, s, fill=ACIK, stroke=ANA, fs=FS, b=False, pad=8, title=None, minh=0):
    """Metinli kutu; yükseklik metne göre. Döner (svg, h)."""
    lines = wrap(s, w - 2 * pad, fs) if s else []
    th = (fs * 1.3 if title else 0)
    h = max(minh, pad * 2 + th + len(lines) * fs * 1.25 - (fs * 0.25 if lines else 0))
    out = box(x, y, w, h, fill, stroke)
    yy = y + pad + fs * 0.85
    if title: out += text(x + w / 2, yy, title, fs, stroke, True); yy += th
    out += tlines(x + w / 2, yy, lines, fs, YAZI, b)
    return out, h

def arrow(x1, y1, x2, y2, c=KOYU, sw=2.2, head=9):
    ang = math.atan2(y2 - y1, x2 - x1)
    xb, yb = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    p1 = (xb + head * 0.55 * math.sin(ang), yb - head * 0.55 * math.cos(ang))
    p2 = (xb - head * 0.55 * math.sin(ang), yb + head * 0.55 * math.cos(ang))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{c}" stroke-width="{sw}"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>')

def svg(body, h, w=W):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:.0f}" font-family="Arial, Helvetica, sans-serif">'
            f'<rect width="{w}" height="{h:.0f}" fill="#fff"/>{body}</svg>')

def save(path, body, h, w=W):
    open(path, "w").write(svg(body, h, w)); return path

# ---- hazır kalıplar ----
def akis(items, title=None, fs=FS):
    """Dikey akış şeması: kutular ve oklar. items: metin listesi ('?' kutusu boş soru kutusu)."""
    y = 6; out = ""
    if title: out += text(W / 2, y + fs, title, fs + 1, KOYU, True); y += fs + 12
    for i, s in enumerate(items):
        q = s.strip() == "?"
        b, h = tbox(30, y, 340, "" if q else s, "#fff" if q else ACIK, ANA, fs, minh=36)
        if q: b = box(30, y, 340, 40, "#fff", ANA, sw=2.2).replace('/>', ' stroke-dasharray="6 4"/>') + text(200, y + 27, "?", 22, ANA, True); h = 40
        out += b; y += h
        if i < len(items) - 1: out += arrow(200, y + 2, 200, y + 20); y += 22
    return out, y + 6

def zaman(items, title=None, fs=FS, yil_w=70):
    """Dikey zaman şeridi. items: (yıl, metin). Metin '?' olabilir."""
    y = 16; out = ""
    if title: out += text(W / 2, y + fs, title, fs + 1, KOYU, True); y += fs + 14
    x0 = yil_w + 14; rows = []
    for yil, s in items:
        lines = wrap(s, W - x0 - 26, fs); rows.append((yil, lines, y)); y += max(1, len(lines)) * fs * 1.25 + 20
    out += f'<line x1="{x0}" y1="{rows[0][2]-6}" x2="{x0}" y2="{y}" stroke="{KOYU}" stroke-width="3"/>'
    out += f'<polygon points="{x0-6},{y} {x0+6},{y} {x0},{y+12}" fill="{KOYU}"/>'
    for yil, lines, yy in rows:
        cy = yy + fs * 0.45
        out += f'<circle cx="{x0}" cy="{cy:.1f}" r="6" fill="{ANA}"/>'
        out += text(x0 - 14, yy + fs * 0.85, yil, fs, KOYU, True, "end")
        out += tlines(x0 + 16, yy + fs * 0.85, lines, fs, YAZI, False, "start")
    return out, y + 16

def kartlar(kart, fs=FS - 1, cols=1):
    """Konuşma balonlu öğrenci kartları. kart: (ad, metin, renk_idx). Basit vektör çocuk figürü."""
    out = ""; y = 6; cw = (W - 12) / cols; hs = []
    for i, (ad, s, *ci) in enumerate(kart):
        ci = ci[0] if ci else i
        col = i % cols; x = 6 + col * cw
        if col == 0 and i: y += max(hs); hs = []
        out += figur(x + 30, y + 8, ci)
        out += text(x + 30, y + 102, ad, fs, KOYU, True)
        bw = cw - 74; lines = wrap(s, bw - 18, fs); bh = len(lines) * fs * 1.25 + 16
        bx = x + 66
        out += f'<polygon points="{bx+1},{y+30} {bx-12},{y+38} {bx+1},{y+46}" fill="{PAL[ci%6]}" stroke="{PAL_K[ci%6]}" stroke-width="1.5"/>'
        out += f'<rect x="{bx}" y="{y+4}" width="{bw}" height="{bh:.1f}" rx="8" fill="{PAL[ci%6]}" stroke="{PAL_K[ci%6]}" stroke-width="1.5"/>'
        out += f'<line x1="{bx+0.8}" y1="{y+31.5}" x2="{bx+0.8}" y2="{y+44.5}" stroke="{PAL[ci%6]}" stroke-width="2.5"/>'
        out += tlines(bx + bw / 2, y + 4 + 8 + fs * 0.85, lines, fs)
        hs.append(max(116, bh + 18))
    y += max(hs)
    return out, y

SAC = ["#5a3a22", "#2b2b2b", "#8a5a2b", "#3d2a1a", "#6b4a2e", "#1f1f1f"]
GOM = ["#c94c4c", "#3f7cc4", "#4f9a5a", "#d08a2c", "#7d5cc4", "#c4a020"]
def figur(cx, y, i=0):
    """Normal oranlı sade öğrenci figürü (baş+omuz), 60x76."""
    s = SAC[i % 6]; g = GOM[i % 6]
    kiz = i % 2 == 1
    o = f'<path d="M{cx-26},{y+76} q0,-30 26,-30 q26,0 26,30 z" fill="{g}" stroke="{KONTUR}" stroke-width="1.2"/>'
    if kiz: o += f'<path d="M{cx-17},{y+40} q-4,-30 17,-34 q21,4 17,34 z" fill="{s}"/>'
    o += f'<circle cx="{cx}" cy="{y+24}" r="15" fill="#f2c9a0" stroke="{KONTUR}" stroke-width="1.2"/>'
    o += f'<path d="M{cx-15},{y+22} q2,-16 15,-16 q13,0 15,16 q-8,-8 -15,-8 q-7,0 -15,8 z" fill="{s}"/>'
    o += f'<circle cx="{cx-5}" cy="{y+25}" r="1.6" fill="#333"/><circle cx="{cx+5}" cy="{y+25}" r="1.6" fill="#333"/>'
    o += f'<path d="M{cx-5},{y+31} q5,4 10,0" stroke="#333" stroke-width="1.2" fill="none"/>'
    return o

def kavram(merkez, dallar, fs=FS - 1, merkez_q=False):
    """Merkez kutu + üstte ve altta dallar (2-6). '?' boş kutu. Yükseklik metne göre."""
    n = len(dallar); ust = dallar[: (n + 1) // 2]; alt = dallar[(n + 1) // 2:]
    bw = 160 if max(len(ust), len(alt)) <= 2 else 124
    def xs(k): return [W / 2] if k == 1 else [6 + bw / 2 + i * ((W - 12 - bw) / (k - 1)) for i in range(k)]
    def kutular(row, y):
        out = []; hmax = 0
        for x, s in zip(xs(len(row)), row):
            b, h = tbox(x - bw / 2, y, bw, "" if s == "?" else s, "#fff" if s == "?" else PAL[1], PAL_K[1], fs, minh=44)
            if s == "?": b += text(x, y + 29, "?", 22, ANA, True)
            out.append((x, b, h)); hmax = max(hmax, h)
        return out, hmax
    U, hu = kutular(ust, 6)
    cy = 6 + hu + 34
    mb, mh = tbox(W / 2 - 80, cy, 160, "" if merkez_q else merkez, "#fff" if merkez_q else ACIK, ANA, fs + 1, True, minh=48)
    if merkez_q: mb += text(W / 2, cy + 32, "?", 24, ANA, True)
    ay = cy + mh + 34
    A, ha = kutular(alt, ay)
    out = ""
    for x, b, h in U: out += f'<line x1="{W/2}" y1="{cy+mh/2}" x2="{x}" y2="{6+h/2}" stroke="{KOYU}" stroke-width="1.8"/>'
    for x, b, h in A: out += f'<line x1="{W/2}" y1="{cy+mh/2}" x2="{x}" y2="{ay+h/2}" stroke="{KOYU}" stroke-width="1.8"/>'
    out += "".join(b for _, b, _ in U + A) + mb
    return out, ay + ha + 8

def tablo_svg(baslik, satirlar, colw=None, fs=FS - 1, title=None):
    """Görsel tablo (şema olarak). satirlar: liste listesi."""
    n = len(baslik); colw = colw or [(W - 12) / n] * n; out = ""; y = 6
    if title: out += text(W / 2, y + fs, title, fs + 1, KOYU, True); y += fs + 10
    def row(cells, yy, head):
        ls = [wrap(c, cw - 12, fs) for c, cw in zip(cells, colw)]
        h = max(len(l) for l in ls) * fs * 1.25 + 12; x = 6; o = ""
        for l, cw in zip(ls, colw):
            o += f'<rect x="{x:.1f}" y="{yy:.1f}" width="{cw:.1f}" height="{h:.1f}" fill="{ANA if head else "#fff"}" stroke="{KOYU}" stroke-width="1.2"/>'
            o += tlines(x + cw / 2, yy + 6 + fs * 0.85, l, fs, "#fff" if head else YAZI, head)
            x += cw
        return o, h
    o, h = row(baslik, y, True); out += o; y += h
    for r in satirlar: o, h = row(r, y, False); out += o; y += h
    return out, y + 6

def venn(sol_baslik, sag_baslik, sol, orta, sag, fs=FS - 1.5):
    """İki kümeli şema: sol / ortak / sağ metin listeleri ('?' boş kutu)."""
    out = (f'<ellipse cx="140" cy="140" rx="132" ry="118" fill="{PAL[1]}" fill-opacity=".85" stroke="{PAL_K[1]}" stroke-width="1.8"/>'
           f'<ellipse cx="260" cy="140" rx="132" ry="118" fill="{PAL[3]}" fill-opacity=".6" stroke="{PAL_K[3]}" stroke-width="1.8"/>')
    out += text(110, 14, sol_baslik, fs + 1, PAL_K[1], True) + text(290, 14, sag_baslik, fs + 1, PAL_K[3], True)
    def blok(cx, items, w):
        o = ""; ls = [wrap(s, w, fs) for s in items]; tot = sum(len(l) for l in ls) * fs * 1.25 + (len(ls) - 1) * 8
        y = 146 - tot / 2 + fs * 0.85
        for s, l in zip(items, ls):
            if s == "?":
                o += box(cx - 34, y - fs, 68, fs * 1.6, "#fff", ANA, 6, 1.8) + text(cx, y + 3, "?", fs + 4, ANA, True); y += fs * 1.6 + 8; continue
            o += tlines(cx, y, l, fs); y += len(l) * fs * 1.25 + 8
        return o
    out = f'<g transform="translate(0,14)">{out[:out.index("<text")]}</g>' + out[out.index("<text"):]
    out += f'<g transform="translate(0,14)">{blok(78, sol, 110)}{blok(200, orta, 92)}{blok(322, sag, 110)}</g>'
    return out, 290

def pasta(baslik, dilimler, cx=100, cy=118, r=82, fs=FS - 2):
    """Daire grafik. dilimler: (ad, yüzde, renk_idx). Döner (svg, w, h) için 200 geniş blok."""
    o = text(cx, 18, baslik, fs + 1, KOYU, True); a0 = -90
    for ad, p, ci in dilimler:
        a1 = a0 + p * 3.6; L = 1 if p > 50 else 0
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        o += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {L} 1 {x1:.1f},{y1:.1f} z" fill="{PAL[ci%6]}" stroke="{PAL_K[ci%6]}" stroke-width="1.4"/>'
        am = math.radians((a0 + a1) / 2); tx, ty = cx + r * .55 * math.cos(am), cy + r * .55 * math.sin(am)
        o += text(tx, ty + 5, f"%{p}", fs + 1, YAZI, True); a0 = a1
    y = cy + r + 22
    for ad, p, ci in dilimler:
        o += f'<rect x="{cx-80}" y="{y-11}" width="13" height="13" fill="{PAL[ci%6]}" stroke="{PAL_K[ci%6]}"/>' + text(cx - 62, y, ad, fs, YAZI, False, "start"); y += fs + 7
    return o, y

def numarali(baslik, maddeler, fs=FS - 1, renk=1):
    """Başlık kutusu + numaralı bilgi kartları (öğrenci notu / hata bulma)."""
    o, h = tbox(60, 6, 280, baslik, PAL[renk], PAL_K[renk], fs + 1, True, minh=34)
    y = 6 + h + 10
    for i, m in enumerate(maddeler, 1):
        lines = wrap(m, 300, fs); hh = len(lines) * fs * 1.25 + 12
        o += box(46, y, 348, hh, "#fff", KONTUR, 6, 1.2)
        o += f'<circle cx="24" cy="{y + hh/2:.1f}" r="14" fill="{ANA}"/>' + text(24, y + hh / 2 + 5, str(i), fs, "#fff", True)
        o += tlines(56, y + 6 + fs * 0.85, lines, fs, YAZI, False, "start"); y += hh + 7
    return o, y + 4

def olay_kartlari(kartlar, fs=FS - 1):
    """Roma rakamlı olay kartları, 2 sütun (sıralama soruları)."""
    o = ""; cw = 188; y0 = 6; hs = []
    rows = [kartlar[i:i + 2] for i in range(0, len(kartlar), 2)]; y = y0; k = 0
    R = ["I", "II", "III", "IV", "V", "VI"]
    for row in rows:
        hmax = max(len(wrap(s, cw - 50, fs)) for s in row) * fs * 1.25 + 16
        for j, s in enumerate(row):
            x = 6 + j * (cw + 12)
            o += box(x, y, cw, hmax, PAL[k % 6], PAL_K[k % 6], 8, 1.5)
            o += text(x + 20, y + hmax / 2 + 6, R[k], fs + 2, PAL_K[k % 6], True)
            o += tlines(x + 36 + (cw - 40) / 2, y + 8 + fs * 0.85 + (hmax - 16 - len(wrap(s, cw - 50, fs)) * fs * 1.25) / 2, wrap(s, cw - 50, fs), fs)
            k += 1
        y += hmax + 10
    return o, y

def agac(yargilar, fs=FS - 1):
    """K12 dallanmış ağaç: üstte numaralı 3 yargı, altta D/Y ağacı ve 1–8 çıkışları."""
    o = ""; y = 6
    for i, s in enumerate(yargilar, 1):
        lines = wrap(s, 340, fs); hh = len(lines) * fs * 1.25 + 10
        o += box(6, y, 388, hh, PAL[i % 6], PAL_K[i % 6], 6, 1.2) + text(24, y + hh / 2 + 5, f"Y{i}", fs, PAL_K[i % 6], True)
        o += tlines(44, y + 5 + fs * 0.85, lines, fs, YAZI, False, "start"); y += hh + 6
    top = y + 8; H = 232; x = [30, 130, 230, 330]
    def node(cx, cy, s): return (f'<rect x="{cx-20}" y="{cy-13}" width="40" height="26" rx="6" fill="#fff" stroke="{KOYU}" stroke-width="1.5"/>' + text(cx, cy + 5, s, fs, KOYU, True))
    ys = lambda lvl, k: top + (k + 0.5) * H / (2 ** lvl)
    edges = ""; nodes = ""
    for lvl in range(3):
        for k in range(2 ** lvl):
            cx, cy = x[lvl], ys(lvl, k); nodes += node(cx, cy, f"Y{lvl+1}")
            for d, (lab, kk) in enumerate((("D", 2 * k), ("Y", 2 * k + 1))):
                nx, ny = x[lvl + 1], ys(lvl + 1, kk)
                edges += f'<path d="M{cx+20},{cy} L{(cx+nx)/2},{cy} L{(cx+nx)/2},{ny} L{nx-20 if lvl<2 else nx-16},{ny}" fill="none" stroke="#666" stroke-width="1.3"/>'
                edges += text((cx + nx) / 2 + 9, ny - 4, lab, fs - 2, ANA, True)
    for k in range(8):
        cy = ys(3, k); nodes += f'<circle cx="{x[3]}" cy="{cy:.1f}" r="12" fill="{ANA}"/>' + text(x[3], cy + 5, str(k + 1), fs - 1, "#fff", True)
    return o + edges + nodes, top + H + 6

def eslestir(sol, sag, sol_bas="Kavram", sag_bas="Açıklama", fs=14, solw=186):
    """İki sütunlu karışık eşleştirme şeması. sol: [(I, metin)], sag: [(a, metin)]."""
    o = text(6 + solw / 2, 20, sol_bas, 16, KOYU, True) + text(196 + (W - 202) / 2, 20, sag_bas, 16, KOYU, True); y = 32
    for (k, kv), (h_, av) in zip(sol, sag):
        bx, bh = tbox(196, y, W - 202, f"{h_}) {av}", PAL[3], PAL_K[3], fs, minh=44)
        ls = wrap(f"{k}. {kv}", solw - 16, fs + 1); bh = max(bh, len(ls) * (fs + 1) * 1.25 + 16)
        bx = tbox(196, y, W - 202, f"{h_}) {av}", PAL[3], PAL_K[3], fs, minh=bh)[0]
        o += box(6, y, solw, bh, PAL[1], PAL_K[1]) + tlines(6 + solw / 2, y + bh / 2 - (len(ls) - 1) * (fs + 1) * 0.62 + 5, ls, fs + 1, YAZI, True) + bx
        y += bh + 10
    return o, y + 2
