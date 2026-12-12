# Sosyal Bilgiler havuzu için ortak araçlar: soru kurucu + vektör ders kitabı stilinde SVG şablonları.
# Ölçü: 1000 birim ≈ sütun eni (~80 mm); yazı ≥ 31 birim (≈7 pt). Görselde yazı vektör katmandır (GS4).
import json, os, html
from PIL import ImageFont

FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT = 'font-family="Arial, Liberation Sans, sans-serif"'
K = "#333333"            # kontur
ANA = "#e07a12"; KOYU = "#93500c"; ACIK = "#fdf1e3"   # Sosyal ders renkleri (A düzeni)
PAL = ["#2e86ab", "#6aa84f", "#c0504d", "#8e6bbf", "#e0a526", "#3d9a8b"]
TEN = ["#f3cfae", "#e8b98f", "#d9a27a"]
SAC = ["#4a3020", "#2b2b2b", "#7a4a26", "#a0632e"]
_f = {}


def W(t, s, b=False):
    k = (b, int(s))
    if k not in _f:
        _f[k] = ImageFont.truetype(FB if b else FR, int(s))
    return _f[k].getlength(t) * 1.03


def sar(t, s, maxw, b=False):
    """Metni maxw genişliğe sığacak satırlara böl."""
    out = []
    for par in t.split("\n"):
        cur = ""
        for w in par.split():
            n = (cur + " " + w).strip()
            if W(n, s, b) <= maxw:
                cur = n
            else:
                if cur:
                    out.append(cur)
                cur = w
        out.append(cur)
    return out


def esc(t):
    return html.escape(t, quote=False)


def txt(x, y, t, s=34, b=False, renk=K, anc="start", maxw=None):
    if maxw:
        while s > 31 and W(t, s, b) > maxw:
            s -= 1
        if W(t, s, b) > maxw + 2:
            print("⚠ sığmadı:", t, s)
    return f'<text x="{x:.0f}" y="{y:.0f}" {FONT} font-size="{s}" font-weight="{"bold" if b else "normal"}" fill="{renk}" text-anchor="{anc}">{esc(t)}</text>'


def paragraf(x, y, t, s, maxw, b=False, renk=K, anc="start", ara=1.25):
    """Çok satırlı metin; (svg, son_y) döner."""
    sv = ""
    for ln in sar(t, s, maxw, b):
        sv += txt(x, y, ln, s, b, renk, anc)
        y += s * ara
    return sv, y


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h:.0f}" width="{w}" height="{h:.0f}"><rect width="{w}" height="{h:.0f}" fill="#fff"/>{body}</svg>')


def kutu(x, y, w, h, dolgu="#fff", cizgi=K, r=14, k=3):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r}" fill="{dolgu}" stroke="{cizgi}" stroke-width="{k}"/>'


def ok(x1, y1, x2, y2, renk=K, k=4):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 16
    p1 = (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45))
    p2 = (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))
    return (f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{renk}" stroke-width="{k}"/>'
            f'<polygon points="{x2:.0f},{y2:.0f} {p1[0]:.0f},{p1[1]:.0f} {p2[0]:.0f},{p2[1]:.0f}" fill="{renk}"/>')


# ---------- düz vektör çocuk / yetişkin figürü (ders kitabı stili, normal oran)
def kisi(cx, cy, s=1.0, kiz=False, giysi=PAL[0], ten=0, sac=0, yetiskin=False, gozluk=False):
    """cx,cy: baş merkezi. s=1 → baş yarıçapı 30, gövde ~ 95 yüksek."""
    r = 30 * s; T = TEN[ten % 3]; S = SAC[sac % 4]
    bw = (78 if yetiskin else 70) * s; bh = (105 if yetiskin else 92) * s
    g = ""
    # gövde
    g += f'<path d="M{cx-bw/2:.0f},{cy+r+bh:.0f} L{cx-bw/2:.0f},{cy+r+22*s:.0f} Q{cx-bw/2:.0f},{cy+r+6*s:.0f} {cx-bw/2+18*s:.0f},{cy+r+4*s:.0f} L{cx+bw/2-18*s:.0f},{cy+r+4*s:.0f} Q{cx+bw/2:.0f},{cy+r+6*s:.0f} {cx+bw/2:.0f},{cy+r+22*s:.0f} L{cx+bw/2:.0f},{cy+r+bh:.0f} Z" fill="{giysi}" stroke="{K}" stroke-width="2.5"/>'
    # boyun
    g += f'<rect x="{cx-7*s:.0f}" y="{cy+r-6*s:.0f}" width="{14*s:.0f}" height="{12*s:.0f}" fill="{T}" stroke="{K}" stroke-width="2"/>'
    # uzun saç arkası (kız)
    if kiz:
        g += f'<path d="M{cx-r-3*s:.0f},{cy:.0f} Q{cx-r-6*s:.0f},{cy+r+18*s:.0f} {cx-r+8*s:.0f},{cy+r+14*s:.0f} L{cx+r-8*s:.0f},{cy+r+14*s:.0f} Q{cx+r+6*s:.0f},{cy+r+18*s:.0f} {cx+r+3*s:.0f},{cy:.0f} Z" fill="{S}" stroke="{K}" stroke-width="2"/>'
    # baş
    g += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="{T}" stroke="{K}" stroke-width="2.5"/>'
    # saç üstü
    g += f'<path d="M{cx-r:.0f},{cy-2*s:.0f} Q{cx-r:.0f},{cy-r-4*s:.0f} {cx:.0f},{cy-r-3*s:.0f} Q{cx+r:.0f},{cy-r-4*s:.0f} {cx+r:.0f},{cy-2*s:.0f} Q{cx+r*0.4:.0f},{cy-r*0.55:.0f} {cx-r*0.2:.0f},{cy-r*0.5:.0f} Q{cx-r*0.7:.0f},{cy-r*0.4:.0f} {cx-r:.0f},{cy-2*s:.0f} Z" fill="{S}" stroke="{K}" stroke-width="2"/>'
    # yüz
    g += f'<circle cx="{cx-10*s:.0f}" cy="{cy+2*s:.0f}" r="{3*s:.1f}" fill="{K}"/><circle cx="{cx+10*s:.0f}" cy="{cy+2*s:.0f}" r="{3*s:.1f}" fill="{K}"/>'
    g += f'<path d="M{cx-9*s:.0f},{cy+13*s:.0f} Q{cx:.0f},{cy+20*s:.0f} {cx+9*s:.0f},{cy+13*s:.0f}" fill="none" stroke="{K}" stroke-width="2.2"/>'
    if gozluk:
        g += f'<circle cx="{cx-10*s:.0f}" cy="{cy+2*s:.0f}" r="{8*s:.0f}" fill="none" stroke="{K}" stroke-width="2"/><circle cx="{cx+10*s:.0f}" cy="{cy+2*s:.0f}" r="{8*s:.0f}" fill="none" stroke="{K}" stroke-width="2"/>'
    return g


# ---------- şablonlar (hepsi (svg_metni) döndürür, genişlik 1000)
def balonlar(kisiler, sutun=1, s=33):
    """kisiler: [(ad, metin, dict(kiz=..,giysi=..)), ...] konuşma balonları. sutun=1 alt alta, 2 ikili."""
    body = ""; y = 10
    if sutun == 1:
        for i, (ad, m, o) in enumerate(kisiler):
            o = o or {}
            lines = sar(m, s, 700)
            h = max(150, 40 + len(lines) * s * 1.25 + 20)
            body += kisi(80, y + 45, 1.0, **o)
            body += txt(100, y + 205, ad, 32, True, KOYU, "middle", 205)
            bx = 175
            body += kutu(bx, y, 815, h, "#fff", K, 22, 3)
            body += f'<polygon points="{bx+2},{y+38} {bx-26},{y+52} {bx+2},{y+64}" fill="#fff" stroke="{K}" stroke-width="3"/><rect x="{bx}" y="{y+40}" width="6" height="22" fill="#fff"/>'
            ty = y + 48
            for ln in lines:
                body += txt(bx + 28, ty, ln, s); ty += s * 1.25
            y += max(h, 215) + 18
        return svg(1000, y, body)
    # iki sütun: figür üstte, balon altta
    cw = 490; maxh = 0; cells = []
    for ad, m, o in kisiler:
        lines = sar(m, s, cw - 50)
        cells.append((ad, lines, o or {}))
        maxh = max(maxh, 40 + len(lines) * s * 1.25 + 10)
    for i, (ad, lines, o) in enumerate(cells):
        col = i % 2; row = i // 2
        x = col * (cw + 20); yy = 10 + row * (maxh + 230)
        body += kisi(x + 80, yy + 45, 1.0, **o) + txt(x + 150, yy + 60, ad, 34, True, KOYU)
        by = yy + 175
        body += kutu(x, by, cw, maxh, "#fff", K, 22, 3)
        body += f'<polygon points="{x+60},{by+2} {x+80},{by-26} {x+100},{by+2}" fill="#fff" stroke="{K}" stroke-width="3"/><rect x="{x+62}" y="{by-2}" width="36" height="7" fill="#fff"/>'
        ty = by + 46
        for ln in lines:
            body += txt(x + 25, ty, ln, s); ty += s * 1.25
    rows = (len(cells) + 1) // 2
    return svg(1000, 10 + rows * (maxh + 230) - 30, body)


def kavram(merkez, dallar, kisi_o=None, alt=None):
    """Zihin haritası: merkez kutu/figür + 2–6 dal [(başlık, alt satır)]."""
    import math
    n = len(dallar); H = 620 if n > 4 else 560
    cx, cy = 500, H / 2
    body = ""
    pos = {2: [(0, cy), (660, cy)], 3: [(0, 40), (660, 40), (330, H - 120)],
           4: [(0, 40), (660, 40), (0, H - 150), (660, H - 150)],
           5: [(0, 30), (660, 30), (0, cy - 55), (660, cy - 55), (330, H - 110)],
           6: [(0, 30), (660, 30), (0, cy - 55), (660, cy - 55), (0, H - 130), (660, H - 130)]}[n]
    bw, bh = 340, 110
    for (x, y) in pos:
        body += f'<line x1="{cx}" y1="{cy}" x2="{x+bw/2}" y2="{y+bh/2}" stroke="{K}" stroke-width="3"/>'
    for (x, y), (b1, b2) in zip(pos, dallar):
        body += kutu(x, y, bw, bh, ACIK if b2 is None else "#fff", ANA, 14, 4)
        if b2:
            body += txt(x + bw / 2, y + 47, b1, 36, True, KOYU, "middle", bw - 24) + txt(x + bw / 2, y + 90, b2, 33, False, K, "middle", bw - 24)
        else:
            body += txt(x + bw / 2, y + 68, b1, 36, True, KOYU, "middle", bw - 24)
    if kisi_o is not None:
        body += f'<circle cx="{cx}" cy="{cy-10}" r="88" fill="{ACIK}" stroke="{ANA}" stroke-width="5"/>' + kisi(cx, cy - 30, 1.15, **kisi_o)
        bw2 = max(190, W(merkez, 34, True) + 36)
        body += kutu(cx - bw2 / 2, cy + 70, bw2, 52, "#fff", ANA, 10, 4) + txt(cx, cy + 108, merkez, 34, True, KOYU, "middle", bw2 - 16)
    else:
        lines = sar(merkez, 36, 230, True)
        hh = 40 + len(lines) * 44
        body += kutu(cx - 135, cy - hh / 2, 270, hh, ANA, ANA, 18, 3)
        yy = cy - hh / 2 + 52
        for ln in lines:
            body += txt(cx, yy, ln, 36, True, "#fff", "middle"); yy += 44
    return svg(1000, H, body)


def zaman(olaylar, baslik=None):
    """Dikey zaman şeridi: [(tarih, olay, alt)]"""
    body = ""; y = 10
    if baslik:
        body += txt(500, 42, baslik, 38, True, KOYU, "middle", 980); y = 65
    y0 = y
    for t, o, a in olaylar:
        lines = sar(o, 34, 760)
        h = 60 + len(lines) * 42 + (44 if a else 0)
        body += f'<circle cx="45" cy="{y+h/2}" r="18" fill="{ANA}" stroke="{K}" stroke-width="3"/><line x1="63" y1="{y+h/2}" x2="100" y2="{y+h/2}" stroke="{K}" stroke-width="3"/>'
        body += kutu(100, y, 890, h, "#fff", ANA, 14, 3)
        body += txt(125, y + 48, t, 37, True, KOYU, maxw=840)
        yy = y + 92
        for ln in lines:
            body += txt(125, yy, ln, 34); yy += 42
        if a:
            body += txt(125, yy, a, 34, True, KOYU, maxw=840)
        y += h + 22
    body = f'<line x1="45" y1="{y0}" x2="45" y2="{y-10}" stroke="{K}" stroke-width="6"/><polygon points="28,{y-14} 45,{y+16} 62,{y-14}" fill="{K}"/>' + body
    return svg(1000, y + 22, body)


def kartlar(kartlar_, sutun=2, numara=True, s=33, baslik=None, figur=False):
    """Görev/bilgi kartları: [(başlık, metin, opsiyon dict)]; numaralı."""
    cw = (1000 - (sutun - 1) * 20) / sutun
    body = ""; y = 0
    if baslik:
        body += kutu(0, 0, 1000, 70, ANA, ANA, 12, 0) + txt(500, 48, baslik, 38, True, "#fff", "middle", 960); y = 90
    rows = [kartlar_[i:i + sutun] for i in range(0, len(kartlar_), sutun)]
    n = 0
    for row in rows:
        hs = []
        for b, m, o in row:
            off = 155 if figur else 0
            hs.append(off + 70 + len(sar(m, s, cw - 50 - (0 if not figur else 0))) * s * 1.28 + 20)
        h = max(hs)
        for j, (b, m, o) in enumerate(row):
            n += 1; x = j * (cw + 20)
            body += kutu(x, y, cw, h, "#fff", K, 14, 3)
            body += f'<rect x="{x+3}" y="{y+3}" width="{cw-6}" height="58" rx="11" fill="{ACIK}"/>'
            tx = x + 20
            if numara:
                body += f'<circle cx="{x+36}" cy="{y+32}" r="22" fill="{ANA}" stroke="{K}" stroke-width="2"/>' + txt(x + 36, y + 44, str(n), 32, True, "#fff", "middle")
                tx = x + 70
            body += txt(tx, y + 45, b, 35, True, KOYU, maxw=cw - (tx - x) - 15)
            yy = y + 105
            if figur and o:
                body += kisi(x + cw / 2, y + 110, 0.8, **o); yy = y + 260
            for ln in sar(m, s, cw - 45):
                body += txt(x + 22, yy, ln, s); yy += s * 1.28
        y += h + 20
    return svg(1000, y - 20, body)


def sutun_grafik(baslik, etiketler, degerler, eksen="Öğrenci sayısı", ymax=None, adim=None, renk=ANA, deger_yaz=False):
    n = len(etiketler); ymax = ymax or (max(degerler) + (adim or 2)); adim = adim or 2
    L, R, T, B = 150, 980, 80, 560
    body = txt(500, 45, baslik, 36, True, KOYU, "middle", 980)
    v = 0
    while v <= ymax:
        yy = B - (B - T) * v / ymax
        body += f'<line x1="{L}" y1="{yy:.0f}" x2="{R}" y2="{yy:.0f}" stroke="#d0d0d0" stroke-width="2"/>' + txt(L - 15, yy + 11, str(v), 32, False, K, "end")
        v += adim
    bw = (R - L) / n
    for i, (e, d) in enumerate(zip(etiketler, degerler)):
        x = L + i * bw + bw * 0.2; hh = (B - T) * d / ymax
        body += f'<rect x="{x:.0f}" y="{B-hh:.0f}" width="{bw*0.6:.0f}" height="{hh:.0f}" fill="{renk}" stroke="{K}" stroke-width="2.5"/>'
        if deger_yaz:
            body += txt(x + bw * 0.3, B - hh - 10, str(d), 32, True, KOYU, "middle")
        parts = sar(e, 32, bw - 10)
        yy = B + 42
        for p in parts:
            body += txt(L + i * bw + bw / 2, yy, p, 32, False, K, "middle"); yy += 38
    body += f'<line x1="{L}" y1="{T-10}" x2="{L}" y2="{B}" stroke="{K}" stroke-width="3"/><line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{K}" stroke-width="3"/>'
    body += f'<text x="40" y="{(T+B)/2:.0f}" {FONT} font-size="32" fill="{K}" text-anchor="middle" transform="rotate(-90 40 {(T+B)/2:.0f})">{esc(eksen)}</text>'
    return svg(1000, B + 42 + 38 * max(len(sar(e, 32, bw - 10)) for e in etiketler), body)


def daire_grafik(baslik, etiketler, degerler, renkler=None):
    import math
    renkler = renkler or PAL
    tot = sum(degerler); cx, cy, r = 260, 330, 220
    body = txt(500, 45, baslik, 36, True, KOYU, "middle", 980)
    a = -math.pi / 2
    for i, d in enumerate(degerler):
        b = a + 2 * math.pi * d / tot
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a); x2, y2 = cx + r * math.cos(b), cy + r * math.sin(b)
        big = 1 if b - a > math.pi else 0
        body += f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f} Z" fill="{renkler[i%len(renkler)]}" stroke="#fff" stroke-width="4"/>'
        a = b
    y = 150
    for i, (e, d) in enumerate(zip(etiketler, degerler)):
        body += f'<rect x="540" y="{y-30}" width="36" height="36" fill="{renkler[i%len(renkler)]}" stroke="{K}" stroke-width="2"/>' + txt(595, y, f"{e}", 33, False, K, maxw=400)
        y += 62
    return svg(1000, max(580, y), body)


def akis(kutular, yon="yatay"):
    """Basamaklı akış: [(başlık, metin)] okla bağlı."""
    n = len(kutular); body = ""
    if yon == "yatay":
        w = (1000 - (n - 1) * 50) / n; hs = [70 + len(sar(m, 32, w - 30)) * 40 for _, m in kutular]; h = max(hs) + 20
        for i, (b, m) in enumerate(kutular):
            x = i * (w + 50)
            body += kutu(x, 0, w, h, "#fff", ANA, 14, 4) + f'<rect x="{x+3}" y="3" width="{w-6}" height="56" rx="11" fill="{ACIK}"/>' + txt(x + w / 2, 43, b, 34, True, KOYU, "middle", w - 20)
            yy = 100
            for ln in sar(m, 32, w - 30):
                body += txt(x + w / 2, yy, ln, 32, False, K, "middle"); yy += 40
            if i < n - 1:
                body += ok(x + w + 5, h / 2, x + w + 45, h / 2)
        return svg(1000, h + 5, body)
    y = 0
    for i, (b, m) in enumerate(kutular):
        lines = sar(m, 33, 900); h = 70 + len(lines) * 42
        body += kutu(0, y, 1000, h, "#fff", ANA, 14, 4) + txt(25, y + 46, b, 35, True, KOYU, maxw=950)
        yy = y + 90
        for ln in lines:
            body += txt(25, yy, ln, 33); yy += 42
        y += h
        if i < n - 1:
            body += ok(500, y + 5, 500, y + 45); y += 50
    return svg(1000, y + 5, body)


def karsilastir(sol, sag, s=33):
    """İki renkli karşılaştırma kutusu: (başlık, [maddeler])"""
    body = ""; hs = []
    for b, mad in (sol, sag):
        hs.append(90 + sum(len(sar("• " + m, s, 430)) for m in mad) * s * 1.3 + 15 * len(mad))
    h = max(hs)
    for i, ((b, mad), r) in enumerate(zip((sol, sag), (PAL[0], PAL[1]))):
        x = i * 510
        body += kutu(x, 0, 490, h, "#fff", r, 16, 4) + f'<rect x="{x}" y="0" width="490" height="70" rx="16" fill="{r}"/><rect x="{x}" y="50" width="490" height="20" fill="{r}"/>' + txt(x + 245, 48, b, 35, True, "#fff", "middle", 460)
        yy = 115
        for m in mad:
            for j, ln in enumerate(sar("• " + m, s, 430)):
                body += txt(x + 25 + (0 if j == 0 else 18), yy, ln, s); yy += s * 1.3
            yy += 15
    return svg(1000, h + 3, body)


def tablo_svg(baslik, satirlar, genis=None, s=32, ust=None):
    """Görsel olarak basılan tablo (örn. pano/çizelge)."""
    n = len(baslik); genis = genis or [1000 / n] * n
    body = ""; y = 0
    if ust:
        body += txt(500, 40, ust, 36, True, KOYU, "middle", 980); y = 60
    rows = [baslik] + satirlar
    for ri, row in enumerate(rows):
        cells = [sar(c, s, g - 24, ri == 0) for c, g in zip(row, genis)]
        h = max(len(c) for c in cells) * s * 1.25 + 28
        x = 0
        for ci, (c, g) in enumerate(zip(cells, genis)):
            fill = ANA if ri == 0 else (ACIK if ri % 2 == 0 else "#fff")
            body += f'<rect x="{x:.0f}" y="{y:.0f}" width="{g:.0f}" height="{h:.0f}" fill="{fill}" stroke="{K}" stroke-width="2"/>'
            yy = y + 14 + s
            for ln in c:
                body += txt(x + g / 2, yy, ln, s, ri == 0, "#fff" if ri == 0 else K, "middle"); yy += s * 1.25
            x += g
        y += h
    return svg(1000, y + 2, body)


# ---------- soru kurucu
KAL = {"öncüllü": "T01", "görselli": "T02", "grafikli": "T03", "tablo": "T03"}


def Q(kok, secenekler, cevap, zorluk, tip, kalip, uyaran="metin", gorsel=None, bilesen="a",
      ilke="", sonuc="", celd=None, tablo=None, kok_tipi="olumlu", baglam=True, beceri="KB2.4 çözümleme",
      cizim=None, tur=None, sinif="Sınıf1", sur=1, sutun=None):
    q = dict(zorluk=zorluk, uyaran=uyaran, uyaranlar=[], baglam=baglam, kok_tipi=kok_tipi, kalip=kalip,
             kok=kok, secenekler=secenekler, cevap=cevap, ilke=ilke, veri="", sonuc=sonuc,
             celdiriciler=celd or {}, surum=sur, tip=tip, soru_sinifi=sinif, aktarim="🟡",
             surec_bileseni=bilesen, beceri=beceri)
    q["tur"] = tur or ("T01" if "öncüllü" in kalip else "T03" if uyaran in ("grafik", "tablo") else "T02" if gorsel else "Sözel")
    if gorsel:
        q["gorsel"] = gorsel
        q["ek_uyaran"] = ["gorsel"]
        q["cizim"] = cizim or {"tur": uyaran, "tarif": "", "kaynak": "kod (svg)", "sizdirma": "yok"}
    if tablo:
        q["tablo"] = tablo
    if sutun:
        q["secenek_sutun"] = sutun
    return q


def set_yaz(klasor, meta, sorular, svgler):
    os.makedirs(klasor + "/gorseller", exist_ok=True)
    for ad, s in svgler.items():
        open(f"{klasor}/gorseller/{ad}.svg", "w").write(s)
    for i, q in enumerate(sorular, 1):
        q["no"] = i
        q["ogrenme_ciktisi"] = meta["oc"]
    d = dict(kademe="ortaokul", ders="Sosyal Bilgiler", ders_kod="sosyal", sinif=meta["sinif"], program="maarif",
             baslik=meta["baslik"], sinav_profili=meta.get("profil", "okul"), surum_notu=meta.get("not", ""), sorular=sorular)
    if meta.get("set_no"):
        d["set_no"] = meta["set_no"]
    if meta.get("baglam_seti"):
        d["baglam_seti"] = meta["baglam_seti"]
    json.dump(d, open(klasor + "/sorular.json", "w"), ensure_ascii=False, indent=1)
    return d


def ozet(sorular):
    from collections import Counter
    n = len(sorular)
    g = sum(1 for q in sorular if q.get("gorsel"))
    print(f"{n} soru · görselli {g} (%{100*g//n}) · harf {dict(Counter(q['cevap'] for q in sorular))} · zorluk {dict(Counter(q['zorluk'] for q in sorular))} · tip {dict(Counter(q['tip'] for q in sorular))} · kalıp {dict(Counter(q['kalip'] for q in sorular))}")
    from collections import Counter as C2
    dup = [t for t, n in C2(q["tip"] for q in sorular).items() if n > 1]
    if dup: print("⚠ aynı alt tip birden çok:", dup)
    seq = "".join(q["cevap"] for q in sorular)
    for i in range(len(seq) - 2):
        if seq[i] == seq[i + 1] == seq[i + 2]:
            print("⚠ aynı harf 3 kez üst üste:", i + 1)
    for q in sorular:
        L = [len(" ".join(s).split()) if isinstance(s, list) else len(s.split()) for s in q["secenekler"]]
        if "uzun" in q["kalip"]:
            ci = "ABCD".index(q["cevap"])
            if L[ci] == max(L) and L.count(max(L)) == 1:
                print("⚠ doğru şık en uzun:", q.get("no"), L)
