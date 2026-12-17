# 4. sınıf Türkçe YAZMA kazanımları (T.4.4.x) için kodla çizilen şema görselleri (PIL, yalnız PNG).
# defter, afiş/pano, kartlar, tablo, sütun grafik, mesaj, form, imza, kılavuz çizgili el yazısı, adım akışı, kavram haritası.
# Biçimleme: **kalın**, __kırmızı altı çizili__, [[sarı vurgu]], {{mavi kalın}}. Emoji desteklenir.
import os, re, math, random
from PIL import Image, ImageDraw, ImageFont

FD = '/usr/share/fonts/truetype/'
F_R = FD + 'dejavu/DejaVuSans.ttf'; F_B = FD + 'dejavu/DejaVuSans-Bold.ttf'
F_EL = FD + 'liberation/LiberationSerif-Italic.ttf'; F_ELB = FD + 'liberation/LiberationSerif-BoldItalic.ttf'
F_EM = FD + 'noto/NotoColorEmoji.ttf'
_fc = {}
def fnt(p, s):
    k = (p, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, int(s))
    return _fc[k]
_em = None
def _emoji_img(ch, size):
    global _em
    if _em is None: _em = ImageFont.truetype(F_EM, 109)
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((0, 0), ch, font=_em, embedded_color=True)
    bb = im.getbbox() or (0, 0, 1, 1); im = im.crop(bb)
    r = size / max(im.size); return im.resize((max(1, int(im.size[0] * r)), max(1, int(im.size[1] * r))), Image.LANCZOS)
EMO = re.compile('([\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2705\u274C]\uFE0F?)')

KOK = '/home/user/pf/gorseller/turkce/4'
INK = (25, 45, 110); GRI = (90, 90, 90); KIR = (200, 40, 40)

def kaydet(im, kod, ad):
    d = f'{KOK}/{kod}'; os.makedirs(d, exist_ok=True)
    p = f'{d}/{kod}_{ad}.png'
    im = im.convert('RGB')
    if im.size[0] > 1100:
        r = 1100 / im.size[0]; im = im.resize((1100, int(im.size[1] * r)), Image.LANCZOS)
    im.quantize(colors=128, method=Image.MEDIANCUT, dither=Image.NONE).save(p, optimize=True)
    return f'gorseller/turkce/4/{kod}/{kod}_{ad}.png'

# ---------- zengin metin ----------
_PAT = re.compile(r'(\*\*.+?\*\*|__.+?__|\[\[.+?\]\]|\{\{.+?\}\})')
def _parca(s):
    out = []
    for t in _PAT.split(s):
        if not t: continue
        if t.startswith('**'): out.append((t[2:-2], 'b'))
        elif t.startswith('__'): out.append((t[2:-2], 'u'))
        elif t.startswith('[['): out.append((t[2:-2], 'h'))
        elif t.startswith('{{'): out.append((t[2:-2], 'm'))
        else: out.append((t, 'n'))
    return out

def _f(st, size, el):
    return fnt((F_ELB if st in 'bm' else F_EL) if el else (F_B if st in 'bm' else F_R), size)

def yaz(im, d, x, y, s, size=26, renk=(30, 30, 30), maxw=800, sat=None, el=False, hiza='sol'):
    """Sarmalı yazar; son y'yi döndürür. '<br>' satır kırar."""
    sat = sat or int(size * 1.45)
    if '<br>' in s:
        for parca in s.split('<br>'): y = yaz(im, d, x, y, parca, size, renk, maxw, sat, el, hiza)
        return y
    toks = []
    for t, st in _parca(s):
        for w in re.split(r'( )', t):
            if not w: continue
            for p in EMO.split(w):
                if p: toks.append((p, st))
    satirlar = []; cur = []; w = 0
    for t, st in toks:
        lw = size * 1.15 if EMO.fullmatch(t) else d.textlength(t, font=_f(st, size, el))
        if t != ' ' and w + lw > maxw and cur:
            while cur and cur[-1][0] == ' ': w -= cur[-1][2]; cur.pop()
            satirlar.append((cur, w)); cur = []; w = 0
        if t == ' ' and not cur: continue
        cur.append((t, st, lw)); w += lw
    while cur and cur[-1][0] == ' ': w -= cur[-1][2]; cur.pop()
    if cur: satirlar.append((cur, w))
    for cur, tw in satirlar:
        xx = x if hiza == 'sol' else x + (maxw - tw) / 2
        for t, st, lw in cur:
            if EMO.fullmatch(t):
                e = _emoji_img(t[0], int(size * 1.1)); im.paste(e, (int(xx), int(y - size * 0.05)), e)
            else:
                f = _f(st, size, el)
                if st == 'h' and t.strip(): d.rectangle([xx - 2, y - 2, xx + lw + 2, y + size * 1.2], fill=(255, 236, 120))
                c = renk if st in 'nbh' else (KIR if st == 'u' else (30, 90, 200))
                d.text((xx, y), t, font=f, fill=c)
                if st == 'u' and t.strip(): d.line([xx, y + size * 1.22, xx + lw, y + size * 1.22], fill=KIR, width=3)
            xx += lw
        y += sat
    return y

_dm = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def _yuk(s, size, maxw, sat=None, el=False):
    im = Image.new('RGB', (10, 10)); return yaz(im, ImageDraw.Draw(im), 0, 0, s, size, maxw=maxw, sat=sat, el=el)

def rr(d, b, r=18, fill=None, outline=(60, 60, 60), w=3):
    d.rounded_rectangle(b, r, fill=fill, outline=outline, width=w)

def _duz(s): return re.sub(r'\*\*|__|\[\[|\]\]|\{\{|\}\}', '', s)

# ---------- 1. defter sayfası ----------
def defter(kod, ad, satirlar, baslik=None, tarih=None, imza=None, W=1000, size=28, numara=False, el=True, ust=None, alt_not=None):
    """satirlar: paragraf listesi (her biri sarmalanır). numara=True -> (1), (2) ... paragraf başına."""
    sat = int(size * 1.6); pad = 110; mw = W - pad - 60
    h = 60 + (sat if baslik else 0) + (sat if tarih else 0) + (sat if ust else 0)
    for i, p in enumerate(satirlar):
        h += _yuk(('**(%d)** ' % (i + 1) if numara else '') + p, size, mw, sat, el)
    h += (sat * 1.3 if imza else 0) + (sat if alt_not else 0) + 40
    im = Image.new('RGB', (W, int(h)), (252, 252, 247)); d = ImageDraw.Draw(im)
    y0 = 50
    for yy in range(y0 + int(size * 1.25), int(h), sat): d.line([0, yy, W, yy], fill=(175, 205, 235), width=2)
    d.line([pad - 25, 0, pad - 25, h], fill=(230, 120, 120), width=3)
    y = y0
    if ust: yaz(im, d, pad, y, ust, size - 3, GRI, mw, sat, False); y += sat
    if tarih: yaz(im, d, W - 60 - d.textlength(_duz(tarih), font=fnt(F_EL, size)), y, tarih, size, INK, mw, sat, el); y += sat
    if baslik:
        tw = d.textlength(_duz(baslik), font=fnt(F_ELB if el else F_B, size + 2))
        yaz(im, d, pad + (mw - tw) / 2, y, '**' + baslik + '**' if '**' not in baslik and '__' not in baslik else baslik, size + 2, INK, mw + 10, sat, el); y += sat
    for i, p in enumerate(satirlar):
        y = yaz(im, d, pad, y, ('**(%d)** ' % (i + 1) if numara else '') + p, size, INK, mw, sat, el)
    if imza:
        y += sat * 0.15; f = fnt(F_ELB, size + 2); d.text((W - 80 - d.textlength(imza, font=f), y), imza, font=f, fill=INK); y += sat
    if alt_not: yaz(im, d, pad, y, alt_not, size - 4, GRI, mw, sat, False)
    d.rectangle([0, 0, W - 1, h - 1], outline=(150, 150, 150), width=2)
    return kaydet(im, kod, ad)

# ---------- 2. afiş / pano / duyuru ----------
def afis(kod, ad, baslik, satirlar, renk=(200, 70, 60), zemin=(252, 249, 240), W=1000, size=28, alt=None, cerceve=(205, 165, 115), hiza='sol'):
    mw = W - 200; sat = int(size * 1.45)
    bh = _yuk('**' + baslik + '**', 34, W - 180)
    h = 150 + bh + sum(_yuk(p, size, mw, sat) + 8 for p in satirlar) + (sat + 10 if alt else 0)
    im = Image.new('RGB', (W, int(h)), (238, 232, 220)); d = ImageDraw.Draw(im)
    rr(d, [40, 25, W - 40, h - 25], 20, cerceve, (120, 90, 60))
    d.rectangle([70, 50, W - 70, h - 50], fill=zemin, outline=(120, 120, 120), width=2)
    d.rectangle([70, 50, W - 70, 75 + bh], fill=renk)
    yaz(im, d, 90, 64, '**' + baslik + '**', 34, (255, 255, 255), W - 180, hiza='orta')
    y = 100 + bh
    for p in satirlar: y = yaz(im, d, 100, y, p, size, (40, 40, 40), mw, sat, hiza=hiza) + 8
    if alt:
        f = fnt(F_B, size - 2); d.text((W - 100 - d.textlength(alt, font=f), y + 2), alt, font=f, fill=(70, 70, 70))
    return kaydet(im, kod, ad)

# ---------- 3. kartlar ----------
def kartlar(kod, ad, kart, sutun=2, etiket='sayi', baslik=None, W=1000, size=26, renkler=None, kh=None, alt=None, hiza='sol'):
    """kart: metin listesi. etiket: 'sayi', 'harf', None ya da liste."""
    gap = 24; cw = (W - 60 - gap * (sutun - 1)) / sutun
    def lab(i): return (str(i + 1) if etiket == 'sayi' else 'ABCDEFGHIJ'[i] if etiket == 'harf' else (etiket[i] if etiket else None))
    def mw(i): return cw - (92 if lab(i) else 44)
    hs = [_yuk(k, size, mw(i)) + 34 for i, k in enumerate(kart)]
    satir = math.ceil(len(kart) / sutun)
    rh = [max(kh or 0, max(hs[r * sutun:(r + 1) * sutun]), 74) for r in range(satir)]
    top = 25 + (_yuk('**' + baslik + '**', 28, W - 60) + 10 if baslik else 0)
    h = top + sum(rh) + gap * satir + (_yuk(alt, size - 2, W - 80) + 10 if alt else 0) + 5
    im = Image.new('RGB', (W, int(h)), (255, 255, 255)); d = ImageDraw.Draw(im)
    pal = renkler or [(232, 243, 252), (253, 240, 228), (236, 248, 236), (250, 236, 245), (245, 245, 225), (236, 236, 250)]
    if baslik: yaz(im, d, 30, 20, '**' + baslik + '**', 28, (40, 40, 40), W - 60, hiza='orta')
    y = top
    for r in range(satir):
        for c in range(sutun):
            i = r * sutun + c
            if i >= len(kart): break
            x = 30 + c * (cw + gap); L = lab(i)
            rr(d, [x, y, x + cw, y + rh[r]], 16, pal[i % len(pal)], (90, 90, 90))
            if L:
                d.ellipse([x + 14, y + 14, x + 62, y + 62], fill=(255, 255, 255), outline=(60, 60, 60), width=3)
                f = fnt(F_B, 24 if len(L) < 3 else 15); d.text((x + 38 - d.textlength(L, font=f) / 2, y + 23 if len(L) < 3 else y + 28), L, font=f, fill=(30, 30, 30))
            yaz(im, d, x + (76 if L else 22), y + 20, kart[i], size, (30, 30, 30), mw(i), hiza=hiza)
        y += rh[r] + gap
    if alt: yaz(im, d, 40, y, alt, size - 2, (60, 60, 60), W - 80)
    return kaydet(im, kod, ad)

# ---------- 4. tablo ----------
def tablo(kod, ad, bas, satirlar, baslik=None, W=1000, size=25, gen=None, bas_renk=(70, 110, 170), alt=None):
    n = len(bas); gen = gen or [1] * n; tg = sum(gen); cw = [(W - 60) * g / tg for g in gen]
    def rh(row, b=False): return max(_yuk(('**%s**' % c) if b else str(c), size, cw[j] - 24) for j, c in enumerate(row)) + 18
    H = [rh(bas, True)] + [rh(r) for r in satirlar]
    top = 22 + (_yuk('**' + baslik + '**', 28, W - 60) + 8 if baslik else 0)
    h = top + sum(H) + 25 + (_yuk(alt, size - 2, W - 80) + 10 if alt else 0)
    im = Image.new('RGB', (W, int(h)), (255, 255, 255)); d = ImageDraw.Draw(im)
    if baslik: yaz(im, d, 30, 18, '**' + baslik + '**', 28, (40, 40, 40), W - 60, hiza='orta')
    y = top
    for i, row in enumerate([bas] + satirlar):
        x = 30
        for j, c in enumerate(row):
            fill = bas_renk if i == 0 else ((246, 248, 252) if i % 2 else (255, 255, 255))
            d.rectangle([x, y, x + cw[j], y + H[i]], fill=fill, outline=(120, 120, 120), width=2)
            yaz(im, d, x + 12, y + 10, ('**%s**' % c) if i == 0 else str(c), size, (255, 255, 255) if i == 0 else (30, 30, 30), cw[j] - 24)
            x += cw[j]
        y += H[i]
    if alt: yaz(im, d, 40, y + 12, alt, size - 2, (60, 60, 60), W - 80)
    return kaydet(im, kod, ad)

# ---------- 5. sütun grafiği ----------
def sutun(kod, ad, etiket, deger, baslik, yb='', W=1000, H=620, renk=(80, 140, 210), ymax=None, adim=None):
    im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    yaz(im, d, 30, 20, '**' + baslik + '**', 28, (40, 40, 40), W - 60, hiza='orta')
    x0, y0, x1, y1 = 120, H - 100, W - 40, 100
    ymax = ymax or max(deger); adim = adim or max(1, ymax // 5)
    for v in range(0, ymax + 1, adim):
        yy = y0 - (y0 - y1) * v / ymax
        d.line([x0, yy, x1, yy], fill=(225, 225, 225), width=2); f = fnt(F_R, 22)
        d.text((x0 - 15 - d.textlength(str(v), font=f), yy - 13), str(v), font=f, fill=(60, 60, 60))
    d.line([x0, y0, x1, y0], fill=(40, 40, 40), width=3); d.line([x0, y0, x0, y1 - 10], fill=(40, 40, 40), width=3)
    n = len(deger); bw = (x1 - x0) / n
    for i, v in enumerate(deger):
        bx = x0 + i * bw + bw * 0.2; by = y0 - (y0 - y1) * v / ymax
        c = renk[i] if isinstance(renk, list) else renk
        d.rectangle([bx, by, bx + bw * 0.6, y0], fill=c, outline=(40, 40, 40), width=2)
        yaz(im, d, x0 + i * bw, y0 + 12, etiket[i], 22, (30, 30, 30), bw, hiza='orta')
    if yb:
        t = Image.new('RGBA', (500, 40), (0, 0, 0, 0)); td = ImageDraw.Draw(t); td.text((0, 5), yb, font=fnt(F_R, 22), fill=(60, 60, 60))
        t = t.crop(t.getbbox()).rotate(90, expand=True); im.paste(t, (22, int((y0 + y1) / 2 - t.size[1] / 2)), t)
    return kaydet(im, kod, ad)

# ---------- 6. mesajlaşma ----------
def mesaj(kod, ad, kisi, balonlar, W=800, size=25):
    """balonlar: [(taraf 'sol'|'sag', metin)]"""
    mw = W * 0.6
    tws = [min(mw, _dm.textlength(_duz(t), font=fnt(F_R, size)) + 4) for _, t in balonlar]
    hs = [_yuk(t, size, tw) + 26 for (_, t), tw in zip(balonlar, tws)]
    h = 150 + sum(hs) + 18 * len(balonlar) + 50
    im = Image.new('RGB', (W, int(h)), (232, 242, 250)); d = ImageDraw.Draw(im)
    rr(d, [30, 20, W - 30, h - 20], 40, (40, 44, 52), (40, 44, 52))
    d.rectangle([55, 60, W - 55, h - 50], fill=(236, 229, 221))
    d.rectangle([55, 60, W - 55, 120], fill=(20, 90, 80))
    d.ellipse([70, 75, 100, 105], fill=(220, 230, 230)); d.text((115, 74), kisi, font=fnt(F_B, 26), fill=(255, 255, 255))
    y = 140
    for (taraf, t), hh, tw in zip(balonlar, hs, tws):
        bw = tw + 34
        x = 75 if taraf == 'sol' else W - 75 - bw
        rr(d, [x, y, x + bw, y + hh], 14, (255, 255, 255) if taraf == 'sol' else (215, 245, 200), (150, 150, 150), 2)
        yaz(im, d, x + 17, y + 13, t, size, (30, 30, 30), tw + 2)
        y += hh + 18
    return kaydet(im, kod, ad)

# ---------- 7. form ----------
def form(kod, ad, baslik, alanlar, aciklama=None, kutular=None, imza=None, W=1000, size=25, renk=(60, 110, 170), alt=None, lw=330):
    """alanlar: [(etiket, değer)] değer '' boş; kutular: [(metin, işaretli)]; imza: (etiket, imza_metni|None)"""
    rowh = 66
    h = 150 + (_yuk(aciklama, size - 2, W - 140) + 20 if aciklama else 0) + len(alanlar) * rowh + (len(kutular) * 56 + 20 if kutular else 0) + (130 if imza else 0) + (_yuk(alt, size - 3, W - 140) + 10 if alt else 0) + 20
    im = Image.new('RGB', (W, int(h)), (240, 244, 248)); d = ImageDraw.Draw(im)
    rr(d, [30, 20, W - 30, h - 20], 16, (255, 255, 255), (90, 90, 90))
    d.rectangle([32, 22, W - 32, 98], fill=renk)
    yaz(im, d, 50, 40, '**' + baslik + '**', 30, (255, 255, 255), W - 100, hiza='orta')
    y = 120
    if aciklama: y = yaz(im, d, 70, y, aciklama, size - 2, (70, 70, 70), W - 140) + 10
    for et, de in alanlar:
        yaz(im, d, 70, y + 16, '**' + et + '**', size - 1, (40, 40, 40), lw - 20)
        d.rectangle([70 + lw, y + 6, W - 70, y + rowh - 8], fill=(250, 250, 250), outline=(140, 140, 140), width=2)
        if de: yaz(im, d, 85 + lw, y + 16, de, size, INK, W - 160 - lw, el=False)
        y += rowh
    if kutular:
        y += 10
        for t, isa in kutular:
            d.rectangle([75, y + 6, 107, y + 38], fill=(255, 255, 255), outline=(60, 60, 60), width=3)
            if isa: d.line([(81, y + 22), (90, y + 32), (103, y + 10)], fill=(30, 130, 60), width=5)
            yaz(im, d, 125, y + 8, t, size, (40, 40, 40), W - 220); y += 56
    if imza:
        et, im_t = imza; y += 12
        yaz(im, d, W - 430, y, '**' + et + '**', size, (40, 40, 40), 360)
        d.rectangle([W - 430, y + 40, W - 70, y + 108], outline=(120, 120, 120), width=2)
        if im_t: imza_ciz(d, W - 405, y + 44, im_t, 34)
        y += 120
    if alt: yaz(im, d, 70, y, alt, size - 3, (90, 90, 90), W - 140)
    return kaydet(im, kod, ad)

# ---------- 8. imzalar ----------
def imza_ciz(d, x, y, metin, boy=44, kuyruk=True, seed=1, renk=INK):
    f = fnt(F_ELB, boy); d.text((x, y), metin, font=f, fill=renk)
    tw = d.textlength(metin, font=f); R = random.Random(seed)
    if kuyruk:
        pts = [(x + tw * (0.05 + 1.05 * i / 29), y + boy * 1.12 + math.sin(i / 29 * math.pi * 1.6 + R.random() * 0.5) * boy * 0.16) for i in range(30)]
        d.line(pts, fill=renk, width=3)
    return tw

def imzalar(kod, ad, ogeler, sutun=2, W=1000, baslik=None, ch=190):
    """ogeler: [(etiket, imza_metni|None, dict(kuyruk, boy, yazi, renk))]"""
    gap = 24; cw = (W - 60 - gap * (sutun - 1)) / sutun
    satir = math.ceil(len(ogeler) / sutun); top = 22 + (60 if baslik else 0)
    h = top + satir * (ch + gap) + 6
    im = Image.new('RGB', (W, int(h)), (255, 255, 255)); d = ImageDraw.Draw(im)
    if baslik: yaz(im, d, 30, 20, '**' + baslik + '**', 28, (40, 40, 40), W - 60, hiza='orta')
    for i, (et, m, o) in enumerate(ogeler):
        r, c = divmod(i, sutun); x = 30 + c * (cw + gap); y = top + r * (ch + gap)
        rr(d, [x, y, x + cw, y + ch], 14, (250, 250, 245), (120, 120, 120), 2)
        if et:
            d.ellipse([x + 12, y + 12, x + 56, y + 56], fill=(255, 255, 255), outline=(60, 60, 60), width=3)
            f = fnt(F_B, 22); d.text((x + 34 - d.textlength(et, font=f) / 2, y + 21), et, font=f, fill=(30, 30, 30))
        if m: imza_ciz(d, x + 75, y + 45, m, o.get('boy', 46), kuyruk=o.get('kuyruk', True), seed=i, renk=o.get('renk', INK))
        if o.get('yazi'): yaz(im, d, x + 20, y + ch - 48, o['yazi'], 22, (70, 70, 70), cw - 40)
    return kaydet(im, kod, ad)

# ---------- 9. kılavuz çizgili el yazısı ----------
def kilavuz(kod, ad, satirlar, W=1000, boy=44, baslik=None, etiket=None):
    """satirlar: düz metin ya da [(kelime, dict(olcek, dy, bosluk, renk))]. etiket: satır başına (1),(2).."""
    sh = int(boy * 2.4); top = 25 + (60 if baslik else 0)
    h = top + sh * len(satirlar) + 20
    im = Image.new('RGB', (W, int(h)), (255, 255, 252)); d = ImageDraw.Draw(im)
    if baslik: yaz(im, d, 30, 18, '**' + baslik + '**', 28, (40, 40, 40), W - 60, hiza='orta')
    f0 = fnt(F_R, boy)
    for i, s in enumerate(satirlar):
        yb = top + i * sh + int(boy * 1.55)
        xh = boy * 0.53; asc = boy * 0.73
        for yy, c, w in [(yb - asc, (205, 215, 235), 2), (yb - xh, (165, 190, 225), 2), (yb, (70, 110, 180), 3), (yb + boy * 0.23, (205, 215, 235), 2)]:
            d.line([40, yy, W - 40, yy], fill=c, width=w)
        if etiket:
            d.text((45, yb - boy * 0.6), etiket[i], font=fnt(F_B, 24), fill=(120, 40, 40))
        if isinstance(s, str): s = [(w, {}) for w in s.split(' ')]
        x = 110 + (s[0][1].get('girinti', 0) if s else 0)
        for w, o in s:
            sc = o.get('olcek', 1); f = fnt(F_R, boy * sc)
            a = f.getmetrics()[0]
            d.text((x, yb - a + o.get('dy', 0)), w, font=f, fill=o.get('renk', INK))
            x += d.textlength(w, font=f) + d.textlength(' ', font=f0) * o.get('bosluk', 1)
    return kaydet(im, kod, ad)

# ---------- 10. adım akışı ----------
def adimlar(kod, ad, adim, baslik=None, sutun=None, W=1000, size=24, ok=True, numara=True, ikon=None):
    n = len(adim); sutun = sutun or min(n, 4); gap = 40
    cw = (W - 60 - gap * (sutun - 1)) / sutun; mw = cw - 26
    hs = [_yuk(a, size, mw) + 20 + (54 if numara else 0) + (54 if ikon else 0) for a in adim]; satir = math.ceil(n / sutun)
    rh = [max(hs[r * sutun:(r + 1) * sutun]) for r in range(satir)]
    top = 22 + (_yuk('**' + baslik + '**', 28, W - 60) + 8 if baslik else 0); h = top + sum(rh) + gap * satir - 15
    im = Image.new('RGB', (W, int(h)), (255, 255, 255)); d = ImageDraw.Draw(im)
    if baslik: yaz(im, d, 30, 18, '**' + baslik + '**', 28, (40, 40, 40), W - 60, hiza='orta')
    y = top
    for r in range(satir):
        for c in range(sutun):
            i = r * sutun + c
            if i >= n: break
            x = 30 + c * (cw + gap)
            rr(d, [x, y, x + cw, y + rh[r]], 14, (240, 247, 255), (80, 110, 160), 3)
            yy = y + 12
            if numara:
                lab = numara[i] if isinstance(numara, (list, tuple)) else str(i + 1)
                d.ellipse([x + cw / 2 - 22, yy, x + cw / 2 + 22, yy + 44], fill=(80, 110, 160))
                f = fnt(F_B, 22 if len(lab) < 3 else 15); d.text((x + cw / 2 - d.textlength(lab, font=f) / 2, yy + 9), lab, font=f, fill=(255, 255, 255))
                yy += 54
            if ikon and ikon[i]:
                e = _emoji_img(ikon[i], 46); im.paste(e, (int(x + cw / 2 - e.size[0] / 2), int(yy)), e); yy += 54
            yaz(im, d, x + 13, yy, adim[i], size, (30, 30, 30), mw, hiza='orta')
            if ok and c < sutun - 1 and i < n - 1:
                ay = y + rh[r] / 2; d.polygon([(x + cw + 8, ay - 12), (x + cw + 32, ay), (x + cw + 8, ay + 12)], fill=(80, 110, 160))
        y += rh[r] + gap
    return kaydet(im, kod, ad)

# ---------- 11. kavram haritası ----------
def harita(kod, ad, merkez, dallar, W=1000, H=620, size=23):
    im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    cx, cy = W / 2, H / 2; n = len(dallar); pos = []
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        pos.append((cx + math.cos(a) * W * 0.33, cy + math.sin(a) * H * 0.36))
    for (x, y) in pos: d.line([cx, cy, x, y], fill=(150, 150, 150), width=3)
    rr(d, [cx - 150, cy - 48, cx + 150, cy + 48], 40, (255, 240, 200), (180, 130, 40), 4)
    hh = _yuk('**' + merkez + '**', size + 2, 280); yaz(im, d, cx - 140, cy - hh / 2 + 4, '**' + merkez + '**', size + 2, (40, 40, 40), 280, hiza='orta')
    for (x, y), t in zip(pos, dallar):
        hh = _yuk(t, size, 250)
        rr(d, [x - 140, y - max(40, hh / 2 + 12), x + 140, y + max(40, hh / 2 + 12)], 16, (232, 243, 252), (80, 110, 160), 3)
        yaz(im, d, x - 125, y - hh / 2 + 4, t, size, (30, 30, 30), 250, hiza='orta')
    return kaydet(im, kod, ad)
