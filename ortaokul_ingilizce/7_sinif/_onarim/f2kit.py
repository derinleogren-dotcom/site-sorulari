"""2. aşama (faz2) veri taşıyan görsel kiti · İngilizce 7.
Her şablon çözüm için gereken veriyi (metin, sayı, saat, tablo, etiket) görselin içine basar.
Sahne/kişi/nesne parçaları ingkit kütüphanesinden gelir; metin PIL ile gerçek yazı olarak eklenir (gk.Tuval).
Kullanım: from f2kit import *;  sohbet(yol, "Class 7-B", [("Ali","sol","Hi!"), ...])
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gk import Tuval, font, _sar, KOYU
import gk
K = gk.K
from ingkit import P, rect, circle, ellipse, line, path, f, kirp
from PIL import ImageDraw, Image

W = 1600
RENK = {"mor": "#7C3AED", "mor_acik": "#F1EAFE", "mavi": P["mavi"], "mavi_acik": "#E3EEF9", "yesil": P["yesil"],
        "yesil_acik": "#E4F2DE", "turuncu": P["turuncu"], "turuncu_acik": "#FDEBD8", "kirmizi": P["kirmizi"],
        "kirmizi_acik": "#F9E0DE", "sari": P["sari"], "sari_acik": "#FFF4CC", "gri": P["acik_gri"], "lacivert": P["lacivert"],
        "koyu": "#1D2A33"}
SERIT = [P["mavi"], P["turuncu"], P["yesil"], P["mor"], P["kirmizi"], P["sari"], "#3BA3A3", "#C2569B"]

_olc = ImageDraw.Draw(Image.new("RGB", (10, 10)))


def olc(metin, boy, kalin=False, italik=False):
    return _olc.textlength(metin, font=font(boy, kalin, italik))


def satir_say(metin, boy, gen, kalin=False, italik=False):
    return len(_sar(_olc, metin, font(boy, kalin, italik), gen))


def yukseklik(metin, boy, gen, kalin=False, italik=False, aralik=1.3):
    return satir_say(metin, boy, gen, kalin, italik) * boy * aralik


def avatar(ad, cx, cy, boy):
    """Kişi adı (ali, zeynep, anne, ogrt_k ...) ya da nesne/hayvan parçası → yuvarlak portre/ikon."""
    if ad is None: return ""
    from vektorkit.kutuphane import dizin
    if ad in dizin() and not (ad + "_on_duz") in dizin():
        return K.ikon(ad)(cx, cy, boy)
    try:
        return K.ikon(ad + "_on_duz")(cx, cy, boy)
    except Exception:
        return K.ikon(ad)(cx, cy, boy)


def nesne_ikon(ad, cx, cy, boy, cerceve=None):
    o = ""
    if cerceve: o += circle(cx, cy, boy * 0.62, cerceve, sw=2.5)
    return o + K.ikon(ad)(cx, cy, boy)


def _kaydet(c, yol):
    return c.kaydet(yol)


class Yazi:
    """Metin kuyruğu: SVG çizildikten sonra basılır."""
    def __init__(self): self.l = []
    def __call__(self, *a, **k): self.l.append((a, k))
    def bas(self, c):
        for a, k in self.l: c.yaz(*a, **k)


def ciz(yol, H, svg, yazi):
    c = Tuval(W, int(H), cikti_gen=W)
    c.ekle(svg); c.ciz(); yazi.bas(c); return c.kaydet(yol)


def baslik_bandi(svg, Y, x, y, w, h, metin, renk, yazi_renk="#FFFFFF", boy=40, ikon=None, rx=18):
    svg.append(rect(x, y, w, h, renk, rx=rx, sw=3))
    ox = 0
    if ikon:
        svg.append(avatar(ikon, x + h * 0.62, y + h / 2, h * 0.78)); ox = h * 1.15
    Y(x + 24 + ox, y, w - 48 - ox, h, metin, boy=boy, kalin=True, renk=_rgb(yazi_renk), dikey="orta")


def _rgb(h):
    if isinstance(h, tuple): return h
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ------------------------------------------------------------------ 1. sohbet ekranı
def sohbet(yol, baslik, mesajlar, avatar_ad=None, alt_bilgi=None, boy=36, renk=None, saatler=True, grup=False):
    """mesajlar: [(ad, 'sol'|'sag', metin, (saat))]. metin '____' içerebilir. grup=True: sol balonlarda ad yazılır."""
    renk = renk or P["yesil"]
    x0, gen = 70, W - 140
    bw = gen * 0.66
    pad = 22
    svg, Y = [], Yazi()
    y = 150
    kutular = []
    for m in mesajlar:
        ad, yan, metin = m[0], m[1], m[2]
        saat = m[3] if len(m) > 3 else None
        tw = min(bw - 2 * pad, max(olc(s, boy) for s in metin.split("\n")) + 4) if metin else 200
        tw = max(tw, olc(ad, boy * 0.72, True) + 10 if (grup and yan == "sol") else 120)
        if saat: tw = max(tw, 140)
        h = yukseklik(metin, boy, tw) + 2 * pad + (boy * 0.95 if grup and yan == "sol" else 0) + (boy * 0.6 if saat else 0)
        kutular.append((ad, yan, metin, saat, tw, h, y)); y += h + 26
    H = y + (90 if alt_bilgi else 50)
    svg.append(rect(20, 20, W - 40, H - 40, "#EEF2EA", rx=34, sw=4))
    svg.append(rect(20, 20, W - 40, 110, renk, rx=34, sw=4))
    svg.append(rect(24, 90, W - 48, 40, renk, sw=0.01))
    if avatar_ad: svg.append(avatar(avatar_ad, 110, 75, 80))
    Y(170 if avatar_ad else 60, 30, W - 400, 90, baslik, boy=40, kalin=True, renk=(255, 255, 255), dikey="orta")
    if grup: Y(W - 380, 30, 330, 90, "group chat", boy=28, italik=True, renk=(255, 255, 255), dikey="orta", hiza="sag")
    for ad, yan, metin, saat, tw, h, yy in kutular:
        w = tw + 2 * pad
        if yan == "sol":
            x = x0 + 120
            svg.append(kisi_ikon(ad, x0 + 50, yy + 46, 76) if m_av(ad) else "")
            svg.append(rect(x, yy, w, h, "#FFFFFF", rx=22, sw=2.5))
        else:
            x = x0 + gen - w
            svg.append(rect(x, yy, w, h, "#D3ECC9", rx=22, sw=2.5))
        ty = yy + pad
        if grup and yan == "sol":
            Y(x + pad, ty, tw, boy, ad, boy=boy * 0.72, kalin=True, renk=_rgb(P["koyu_turuncu"])); ty += boy * 0.95
        Y(x + pad, ty, tw, h, metin, boy=boy)
        if saat:
            Y(x + pad, yy + h - pad - boy * 0.55, tw, boy * 0.6, saat, boy=boy * 0.5, hiza="sag", renk=(110, 118, 128))
    if alt_bilgi:
        svg.append(rect(x0, H - 110, gen, 56, "#FFFFFF", rx=28, sw=2))
        Y(x0 + 30, H - 110, gen - 60, 56, alt_bilgi, boy=26, italik=True, renk=(120, 120, 120), dikey="orta")
    return ciz(yol, H, svg, Y)


_KISILER = None
def m_av(ad):
    global _KISILER
    if not isinstance(ad, str): return False
    if _KISILER is None:
        from vektorkit.kutuphane import dizin
        _KISILER = set(k[:-7] for k in dizin() if k.endswith("_on_duz"))
    return ad.lower() in _KISILER or AVATAR_ESLE.get(ad) is not None


AVATAR_ESLE = {"Mum": "anne", "Mom": "anne", "Dad": "baba", "Grandpa": "dede", "Grandma": "nine",
               "Mr Kaya": "ogrt_e", "Mrs Aydın": "ogrt_k", "Ms Demir": "ogrt_k", "Mr Arslan": "ogrt_e"}


def kisi_ikon(ad, cx, cy, boy):
    a = AVATAR_ESLE.get(ad, ad.lower() if isinstance(ad, str) else ad)
    return avatar(a, cx, cy, boy)


# override avatar for chat to use AVATAR_ESLE
def _sol_av(ad, cx, cy, boy):
    return kisi_ikon(ad, cx, cy, boy)


# ------------------------------------------------------------------ 2. e-posta / mektup / blog
def eposta(yol, kimden, kime, konu, govde, avatar_ad=None, boy=34, renk=None, tur="e-mail", imza=None):
    renk = renk or P["mavi"]
    gen = W - 200
    hg = yukseklik(govde, boy, gen - 40)
    H = 330 + hg + (80 if imza else 30) + 40
    svg, Y = [], Yazi()
    svg.append(rect(20, 20, W - 40, H - 40, "#FFFFFF", rx=26, sw=4))
    svg.append(rect(20, 20, W - 40, 80, renk, rx=26, sw=4)); svg.append(rect(24, 70, W - 48, 30, renk, sw=0.01))
    for i, c in enumerate(["#FF6B5E", "#FFC23D", "#3DC86B"]): svg.append(circle(70 + i * 44, 60, 13, c, sw=1.5))
    Y(220, 22, W - 440, 76, "New Message" if tur == "e-mail" else tur, boy=32, kalin=True, renk=(255, 255, 255), dikey="orta", hiza="orta")
    ax = 100
    if avatar_ad:
        svg.append(kisi_ikon(avatar_ad, 150, 185, 110)); ax = 230
    for i, (et, v) in enumerate([("From:", kimden), ("To:", kime), ("Subject:", konu)]):
        yy = 122 + i * 56
        Y(ax, yy, 160, 50, et, boy=30, kalin=True, renk=(94, 102, 112), dikey="orta")
        Y(ax + 160, yy, W - ax - 260, 50, v, boy=30, kalin=(et == "Subject:"), dikey="orta")
    svg.append(line(80, 300, W - 80, 300, sw=2, color=P["acik_gri"]))
    Y(100, 325, gen - 40, hg + 10, govde, boy=boy)
    if imza: Y(100, 325 + hg + 10, gen - 40, 60, imza, boy=boy, italik=True)
    return ciz(yol, H, svg, Y)


def belge(yol, baslik, govde, ust=None, renk=None, boy=34, avatar_ad=None, ikonlar=(), kagit="#FFFDF5", cizgili=False, alt=None):
    """Günlük, blog yazısı, dergi sayfası, not: başlık + gövde metni (+ küçük ikonlar)."""
    renk = renk or P["turuncu"]
    gen = W - 260
    ik = 190 if ikonlar else 0
    hg = yukseklik(govde, boy, gen - ik)
    H = 200 + hg + (60 if ust else 0) + (70 if alt else 0) + 50
    svg, Y = [], Yazi()
    svg.append(rect(30, 30, W - 60, H - 60, kagit, rx=20, sw=4))
    svg.append(rect(30, 30, 22, H - 60, renk, sw=0.01))
    yy = 70
    if ust:
        Y(110, yy, W - 260, 50, ust, boy=28, italik=True, renk=(110, 110, 110)); yy += 60
    ax = 110
    if avatar_ad:
        svg.append(kisi_ikon(avatar_ad, 150, yy + 45, 90)); ax = 220
    Y(ax, yy, W - ax - 120, 90, baslik, boy=46, kalin=True, renk=_rgb(renk if renk != P["sari"] else P["koyu_turuncu"]), dikey="orta")
    yy += 110
    svg.append(line(110, yy - 12, W - 110, yy - 12, sw=3, color=renk))
    if cizgili:
        n = int(hg / (boy * 1.3)) + 1
        for i in range(n): svg.append(line(110, yy + (i + 1) * boy * 1.3 + 4, W - 110 - ik, yy + (i + 1) * boy * 1.3 + 4, sw=1.2, color=P["acik_mavi"]))
    Y(120, yy, gen - ik, hg + 10, govde, boy=boy)
    for i, a in enumerate(ikonlar):
        svg.append(circle(W - 200, yy + 80 + i * 170, 72, "#FFFFFF", sw=2.5))
        svg.append(K.ikon(a)(W - 200, yy + 80 + i * 170, 100))
    if alt: Y(110, H - 120, W - 220, 50, alt, boy=28, italik=True, renk=(110, 110, 110), hiza="sag")
    H2 = max(H, yy + 80 + len(ikonlar) * 170 + 30) if ikonlar else H
    if H2 > H:
        svg[0] = rect(30, 30, W - 60, H2 - 60, kagit, rx=20, sw=4); svg[1] = rect(30, 30, 22, H2 - 60, renk, sw=0.01)
    return ciz(yol, H2, svg, Y)


# ------------------------------------------------------------------ 3. tablo
def tablo(yol, baslik, basliklar, satirlar, avatarlar=None, renk=None, boy=32, ilk_gen=None, not_=None, ikon_baslik=None):
    """satirlar: hücre listeleri. Hücre 'Y'/'N' ya da '✓'/'✗' → işaret. avatarlar: ilk sütuna portre (ad ya da None)."""
    renk = renk or P["mor"]
    n = len(basliklar)
    x0, gen = 50, W - 100
    ilk = ilk_gen or (gen * (0.30 if n > 3 else 0.36))
    cw = (gen - ilk) / max(1, n - 1)
    hb = max(80, max(yukseklik(b, boy * 0.9, (cw if i else ilk) - 24, True) for i, b in enumerate(basliklar)) + 24)
    rh = []
    for r in satirlar:
        h = max(yukseklik(str(c), boy, (cw if i else ilk - (100 if avatarlar else 0)) - 28) for i, c in enumerate(r)) + 30
        rh.append(max(h, 104 if avatarlar else 72))
    top = 110 if baslik else 20
    H = top + hb + sum(rh) + (80 if not_ else 0) + 40
    svg, Y = [], Yazi()
    if baslik: baslik_bandi(svg, Y, x0, 20, gen, 76, baslik, renk, boy=36, ikon=ikon_baslik)
    y = top
    svg.append(rect(x0, y, gen, hb + sum(rh), "#FFFFFF", rx=14, sw=3))
    svg.append(rect(x0, y, gen, hb, _acik(renk), rx=14, sw=3))
    xs = [x0, x0 + ilk] + [x0 + ilk + cw * i for i in range(1, n)]
    for i, b in enumerate(basliklar):
        Y(xs[i] + 12, y, (xs[i + 1] - xs[i]) - 24, hb, b, boy=boy * 0.9, kalin=True, hiza="orta", dikey="orta")
    yy = y + hb
    for ri, r in enumerate(satirlar):
        if ri % 2 == 1: svg.append(rect(x0 + 2, yy, gen - 4, rh[ri], "#F7F7FA", sw=0.01))
        svg.append(line(x0, yy, x0 + gen, yy, sw=2))
        for i, c in enumerate(r):
            cx0, cx1 = xs[i], xs[i + 1]
            c = str(c)
            if i == 0 and avatarlar and avatarlar[ri]:
                svg.append(kisi_ikon(avatarlar[ri], cx0 + 56, yy + rh[ri] / 2, 80))
                Y(cx0 + 110, yy, cx1 - cx0 - 120, rh[ri], c, boy=boy, kalin=True, dikey="orta")
            elif c in ("Y", "N", "✓", "✗"):
                svg.append(K.isaret((cx0 + cx1) / 2, yy + rh[ri] / 2, min(28, rh[ri] * 0.3), "tik" if c in ("Y", "✓") else "carpi"))
            else:
                Y(cx0 + 14, yy, cx1 - cx0 - 28, rh[ri], c, boy=boy, kalin=(i == 0), hiza="sol" if i == 0 else "orta", dikey="orta")
        yy += rh[ri]
    for x in xs[1:-1]: svg.append(line(x, y, x, yy, sw=2))
    svg.append(rect(x0, y, gen, hb + sum(rh), "none", rx=14, sw=3))
    if not_: Y(x0, yy + 16, gen, 60, not_, boy=28, italik=True, renk=(90, 90, 90))
    return ciz(yol, H, svg, Y)


def _acik(h):
    r, g, b = _rgb(h)
    return "#%02x%02x%02x" % tuple(int(c + (255 - c) * 0.78) for c in (r, g, b))


# ------------------------------------------------------------------ 4. grafikler
def cubuk(yol, baslik, etiketler, degerler, birim="", avatarlar=None, ikonlar=None, renkler=None, ymax=None, adim=None,
          yatay_etiket=None, deger_yaz=True, H=900, boy=30):
    svg, Y = [], Yazi()
    baslik_bandi(svg, Y, 50, 20, W - 100, 76, baslik, P["mavi"], boy=36)
    n = len(etiketler)
    ymax = ymax or (max(degerler) * 1.15)
    adim = adim or _adim(ymax)
    ymax = math.ceil(ymax / adim) * adim
    gx0, gx1 = 180, W - 80
    alt_pay = 150 if (avatarlar or ikonlar) else 90
    gy0, gy1 = 150, H - alt_pay - 20
    svg.append(rect(30, 110, W - 60, H - 130, "#FFFFFF", rx=16, sw=2))
    v = 0
    while v <= ymax + 1e-9:
        yy = gy1 - (gy1 - gy0) * v / ymax
        svg.append(line(gx0, yy, gx1, yy, sw=1.2, color=P["acik_gri"]))
        Y(60, yy - 20, gx0 - 80, 40, _sayi(v), boy=26, hiza="sag", dikey="orta")
        v += adim
    if birim: Y(40, 112, 300, 34, birim, boy=24, italik=True, renk=(90, 90, 90))
    svg.append(line(gx0, gy0 - 10, gx0, gy1, sw=3)); svg.append(line(gx0, gy1, gx1, gy1, sw=3))
    cw = (gx1 - gx0) / n
    for i, (e, d) in enumerate(zip(etiketler, degerler)):
        bx = gx0 + cw * i + cw * 0.22; bw = cw * 0.56
        h = (gy1 - gy0) * d / ymax
        rk = (renkler[i] if renkler else SERIT[i % len(SERIT)])
        svg.append(rect(bx, gy1 - h, bw, h, rk, rx=6, sw=2.5))
        if deger_yaz: Y(bx - 20, gy1 - h - 44, bw + 40, 40, _sayi(d), boy=28, kalin=True, hiza="orta")
        cx = gx0 + cw * (i + 0.5)
        if avatarlar: svg.append(kisi_ikon(avatarlar[i], cx, gy1 + 56, 74)); ly = gy1 + 96
        elif ikonlar: svg.append(K.ikon(ikonlar[i])(cx, gy1 + 56, 74)); ly = gy1 + 96
        else: ly = gy1 + 12
        Y(cx - cw / 2, ly, cw, 60, e, boy=boy if olc(e, boy, True) < cw - 8 else boy * 0.8, kalin=True, hiza="orta")
    return ciz(yol, H, svg, Y)


def _adim(m):
    for a in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000):
        if m / a <= 7: return a
    return 10000


def _sayi(v):
    return str(int(v)) if abs(v - int(v)) < 1e-9 else ("%g" % v)


def pasta(yol, baslik, etiketler, degerler, birim="%", ikonlar=None, H=820, alt=None):
    svg, Y = [], Yazi()
    baslik_bandi(svg, Y, 50, 20, W - 100, 76, baslik, P["turuncu"], boy=36)
    svg.append(rect(30, 110, W - 60, H - 130, "#FFFFFF", rx=16, sw=2))
    cx, cy, r = 430, 110 + (H - 130) / 2, min(300, (H - 190) / 2)
    top = sum(degerler); a0 = -math.pi / 2
    for i, d in enumerate(degerler):
        a1 = a0 + 2 * math.pi * d / top
        big = 1 if a1 - a0 > math.pi else 0
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0); x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        svg.append(f'<path d="M{f(cx)},{f(cy)} L{f(x0)},{f(y0)} A{f(r)},{f(r)} 0 {big} 1 {f(x1)},{f(y1)} Z" fill="{SERIT[i % 8]}" stroke="{P["kontur"]}" stroke-width="3"/>')
        am = (a0 + a1) / 2
        Y(cx + r * 0.62 * math.cos(am) - 60, cy + r * 0.62 * math.sin(am) - 24, 120, 48, f"{_sayi(d)}{birim}", boy=30, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
        a0 = a1
    ly = 170; lh = min(96, (H - 240) / len(etiketler))
    for i, e in enumerate(etiketler):
        svg.append(rect(860, ly + i * lh + lh * 0.2, 50, lh * 0.6, SERIT[i % 8], rx=8, sw=2))
        xo = 930
        if ikonlar: svg.append(K.ikon(ikonlar[i])(960, ly + i * lh + lh / 2, lh * 0.8)); xo = 1010
        Y(xo, ly + i * lh, W - xo - 70, lh, f"{e}", boy=32, dikey="orta")
    if alt: Y(70, H - 70, W - 140, 40, alt, boy=26, italik=True, renk=(90, 90, 90))
    return ciz(yol, H, svg, Y)


def cizgi(yol, baslik, xler, seriler, birim="", ymax=None, adim=None, H=900):
    """seriler: [(ad, [degerler])]"""
    svg, Y = [], Yazi()
    baslik_bandi(svg, Y, 50, 20, W - 100, 76, baslik, P["yesil"], boy=36)
    svg.append(rect(30, 110, W - 60, H - 130, "#FFFFFF", rx=16, sw=2))
    ymax = ymax or max(max(s[1]) for s in seriler) * 1.15
    adim = adim or _adim(ymax); ymax = math.ceil(ymax / adim) * adim
    gx0, gx1, gy0, gy1 = 180, W - 110, 170 + (60 if len(seriler) > 1 else 0), H - 110
    v = 0
    while v <= ymax + 1e-9:
        yy = gy1 - (gy1 - gy0) * v / ymax
        svg.append(line(gx0, yy, gx1, yy, sw=1.2, color=P["acik_gri"]))
        Y(60, yy - 20, gx0 - 80, 40, _sayi(v), boy=26, hiza="sag", dikey="orta"); v += adim
    if birim: Y(60, gy0 - 52, 400, 36, birim, boy=24, italik=True, renk=(90, 90, 90))
    svg.append(line(gx0, gy0 - 10, gx0, gy1, sw=3)); svg.append(line(gx0, gy1, gx1, gy1, sw=3))
    n = len(xler); dx = (gx1 - gx0) / (n - 1 if n > 1 else 1)
    for i, x in enumerate(xler):
        Y(gx0 + i * dx - 90, gy1 + 14, 180, 50, x, boy=28, kalin=True, hiza="orta")
    for si, (ad, ds) in enumerate(seriler):
        rk = SERIT[si % 8]
        pts = [(gx0 + i * dx, gy1 - (gy1 - gy0) * d / ymax) for i, d in enumerate(ds)]
        svg.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="7" stroke-linejoin="round"/>' % (" ".join(f"{f(a)},{f(b)}" for a, b in pts), rk))
        for (a, b), d in zip(pts, ds):
            svg.append(circle(a, b, 11, rk, sw=2.5))
            Y(a - 60, b - 54 if si % 2 == 0 else b + 16, 120, 40, _sayi(d), boy=26, kalin=True, hiza="orta", renk=_rgb(rk))
        if len(seriler) > 1:
            lx = gx0 + 20 + si * 380
            svg.append(rect(lx, 130, 46, 26, rk, rx=6, sw=2)); Y(lx + 60, 120, 300, 46, ad, boy=28, dikey="orta")
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 5. afiş / duyuru / pano
def afis(yol, baslik, satirlar, alt_baslik=None, ikonlar=(), renk=None, alt=None, boy=34, ana_ikon=None):
    """satirlar: düz metin ya da (etiket, değer) ikilileri."""
    renk = renk or P["kirmizi"]
    gen = W - 200
    ik = 300 if ana_ikon else 0
    hs = []
    for s in satirlar:
        if isinstance(s, tuple): hs.append(max(yukseklik(s[1], boy, gen - ik - 330), boy * 1.3) + 18)
        else: hs.append(yukseklik(s, boy, gen - ik - 60) + 18)
    y_bas = 175 + (70 if alt_baslik else 0)
    y_son = y_bas + sum(hs) + (100 if ikonlar else 0)
    if ana_ikon: y_son = max(y_son, y_bas + 310)
    H = y_son + (110 if alt else 0) + 60
    svg, Y = [], Yazi()
    svg.append(rect(30, 30, W - 60, H - 60, "#FFFFFF", rx=26, sw=5))
    svg.append(rect(30, 30, W - 60, 120, renk, rx=26, sw=5)); svg.append(rect(35, 110, W - 70, 40, renk, sw=0.01))
    Y(70, 30, W - 140, 120, baslik, boy=54, kalin=True, renk=(255, 255, 255), hiza="orta", dikey="orta")
    yy = 175
    if alt_baslik:
        Y(100, yy, W - 200, 60, alt_baslik, boy=36, italik=True, kalin=True, renk=_rgb(renk), hiza="orta"); yy += 70
    if ana_ikon:
        svg.append(circle(W - 100 - ik / 2, yy + 150, 135, _acik(renk), sw=3))
        svg.append(K.ikon(ana_ikon)(W - 100 - ik / 2, yy + 150, 190))
    for s, h in zip(satirlar, hs):
        if isinstance(s, tuple):
            svg.append(rect(100, yy + 4, 300, h - 12, _acik(renk), rx=10, sw=0.01))
            Y(116, yy + 4, 280, h - 12, s[0], boy=boy * 0.9, kalin=True, dikey="orta")
            Y(430, yy + 4, gen - ik - 330, h - 12, s[1], boy=boy, dikey="orta")
        else:
            svg.append(circle(116, yy + boy * 0.65, 9, renk, sw=0.01))
            Y(140, yy, gen - ik - 60, h, s, boy=boy)
        yy += h
    if ikonlar:
        n = len(ikonlar); sx = (W - 200) / n
        for i, a in enumerate(ikonlar): svg.append(K.ikon(a)(100 + sx * (i + 0.5), yy + 50, 86))
        yy += 100
    if alt:
        svg.append(rect(80, H - 150, W - 160, 76, _acik(renk), rx=14, sw=0.01))
        Y(100, H - 150, W - 200, 76, alt, boy=30, kalin=True, hiza="orta", dikey="orta")
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 6. TV rehberi / program çizelgesi
def rehber(yol, baslik, satirlar, alt_baslik=None, renk=None, boy=32, kanal_ikon="televizyon"):
    """satirlar: [(saat, program, tür)] — tür kısa bir etiket (cartoon, news ...)."""
    renk = renk or P["lacivert"]
    rh = 78
    H = 140 + (60 if alt_baslik else 0) + rh * len(satirlar) + 60
    svg, Y = [], Yazi()
    svg.append(rect(30, 30, W - 60, H - 60, "#1F2A44", rx=26, sw=4))
    svg.append(K.ikon(kanal_ikon)(120, 92, 90))
    Y(190, 40, W - 300, 100, baslik, boy=48, kalin=True, renk=(255, 255, 255), dikey="orta")
    yy = 150
    if alt_baslik:
        Y(190, yy - 14, W - 300, 50, alt_baslik, boy=30, italik=True, renk=(255, 214, 102)); yy += 56
    for i, (s, p, t) in enumerate(satirlar):
        svg.append(rect(70, yy + 6, W - 140, rh - 12, "#FFFFFF" if i % 2 == 0 else "#E8EEF9", rx=12, sw=0.01))
        svg.append(rect(70, yy + 6, 190, rh - 12, P["sari"], rx=12, sw=0.01))
        Y(80, yy + 6, 170, rh - 12, s, boy=boy, kalin=True, hiza="orta", dikey="orta")
        Y(290, yy + 6, W - 720, rh - 12, p, boy=boy, kalin=True, dikey="orta")
        if t:
            svg.append(rect(W - 420, yy + 16, 330, rh - 32, _acik(SERIT[hash(t) % 8]), rx=20, sw=1.5))
            Y(W - 410, yy + 16, 310, rh - 32, t, boy=boy * 0.8, italik=True, hiza="orta", dikey="orta")
        yy += rh
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 7. zaman çizelgesi
def zaman(yol, baslik, olaylar, avatar_ad=None, renk=None, boy=29, ikonlar=None):
    """olaylar: [(yıl, metin)]; yatay çizgi üstünde dönüşümlü üst/alt kutular."""
    renk = renk or P["mor"]
    n = len(olaylar)
    sx = (W - 160) / n
    kw = min(sx * 1.85, 520) - 20
    hk = max(yukseklik(m, boy, kw - 30) for _, m in olaylar) + 30 + (80 if ikonlar else 0)
    H = 120 + 2 * hk + 180
    svg, Y = [], Yazi()
    baslik_bandi(svg, Y, 50, 20, W - 100, 80, baslik, renk, boy=38, ikon=avatar_ad)
    ly = 120 + hk + 90
    svg.append(rect(60, ly - 9, W - 120, 18, _acik(renk), rx=9, sw=2))
    for i, (yil, m) in enumerate(olaylar):
        cx = 80 + sx * (i + 0.5)
        ust = i % 2 == 0
        svg.append(circle(cx, ly, 40, renk, sw=3))
        Y(cx - 70, ly - 22, 140, 44, str(yil), boy=26 if len(str(yil)) <= 4 else 20, kalin=True, renk=(255, 255, 255), hiza="orta", dikey="orta")
        kx = min(max(cx - kw / 2, 40), W - 40 - kw)
        ky = ly - 60 - hk if ust else ly + 60
        svg.append(line(cx, ly - 40 if ust else ly + 40, cx, ky + hk if ust else ky, sw=2.5))
        svg.append(rect(kx, ky, kw, hk, "#FFFFFF", rx=16, sw=2.5))
        ty = ky + 15
        if ikonlar and ikonlar[i]:
            svg.append(K.ikon(ikonlar[i])(kx + kw / 2, ky + 48, 70)); ty += 80
        Y(kx + 15, ty, kw - 30, hk - 30, m, boy=boy, hiza="orta")
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 8. bilgi kartları (profil / hayvan dosyası)
def kartlar(yol, kartlar_, sutun=None, boy=28, renkler=None, baslik=None, ikon_boy=150):
    """kartlar_: [dict(ad=..., ikon=kisi_ya_da_nesne, satirlar=[(etiket, deger)] ya da [metin])]"""
    n = len(kartlar_); sutun = sutun or min(n, 4 if n >= 4 else n)
    satir = math.ceil(n / sutun)
    cw = (W - 60) / sutun
    def kh(k):
        h = 0
        for s in k["satirlar"]:
            if isinstance(s, tuple): h += max(yukseklik(s[1], boy, cw - 60 - 0.38 * (cw - 60)), boy * 1.3) + 8
            else: h += yukseklik(s, boy, cw - 60) + 8
        return h
    ch = ikon_boy + 110 + max(kh(k) for k in kartlar_) + 30
    top = 110 if baslik else 20
    H = top + satir * (ch + 20) + 20
    svg, Y = [], Yazi()
    if baslik: baslik_bandi(svg, Y, 40, 20, W - 80, 76, baslik, P["yesil"], boy=36)
    for i, k in enumerate(kartlar_):
        r, c = divmod(i, sutun)
        x, y = 30 + c * cw + 10, top + r * (ch + 20)
        rk = (renkler[i] if renkler else SERIT[i % 8])
        svg.append(rect(x, y, cw - 20, ch, "#FFFFFF", rx=20, sw=3))
        svg.append(rect(x, y, cw - 20, ikon_boy + 40, _acik(rk), rx=20, sw=3))
        ik = k.get("ikon")
        if ik:
            if m_av(ik) or ik in AVATAR_ESLE.values(): svg.append(kisi_ikon(ik, x + (cw - 20) / 2, y + 20 + ikon_boy / 2, ikon_boy))
            else: svg.append(K.ikon(ik)(x + (cw - 20) / 2, y + 20 + ikon_boy / 2, ikon_boy))
        svg.append(rect(x, y + ikon_boy + 40, cw - 20, 64, rk, sw=2))
        Y(x + 10, y + ikon_boy + 40, cw - 40, 64, k["ad"], boy=34, kalin=True, renk=(255, 255, 255), hiza="orta", dikey="orta")
        yy = y + ikon_boy + 118
        for s in k["satirlar"]:
            if isinstance(s, tuple):
                lw = 0.38 * (cw - 60)
                h = max(yukseklik(s[1], boy, cw - 60 - lw), boy * 1.3)
                Y(x + 20, yy, lw, h, s[0], boy=boy * 0.9, kalin=True, renk=(94, 102, 112))
                Y(x + 20 + lw, yy, cw - 60 - lw, h, s[1], boy=boy)
            else:
                h = yukseklik(s, boy, cw - 60); Y(x + 20, yy, cw - 60, h, s, boy=boy)
            yy += h + 8
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 9. sahne + konuşma balonları
def sahne(yol, kisiler, balonlar=(), arka=None, H=1000, nesneler=(), boy=32, etiketler=()):
    """kisiler: [(parca_adi, x, alt_y, yukseklik, ayna)]; balonlar: [(x, y, w, metin, tx, ty)] (h otomatik);
    nesneler: [(ad, x, y, h, capa)]; etiketler: [(x, y, w, h, metin, renk)] — isim/numara etiketleri."""
    svg, Y = [], Yazi()
    if arka:
        try:
            from ingkit import arka as _ark
            svg.append(_ark(arka, W, H))
        except Exception:
            svg.append(rect(0, 0, W, H, "#EAF4FB", sw=0.01))
    else:
        svg.append(rect(0, 0, W, H, "#EAF4FB", sw=0.01)); svg.append(rect(0, H * 0.86, W, H * 0.14, P["cimen"], sw=0.01))
    for (ad, x, y, h, capa) in nesneler: svg.append(K.nesne(ad, x, y, h=h, capa=capa))
    for k in kisiler:
        ad, x, y, h = k[:4]; ay = k[4] if len(k) > 4 else False
        svg.append(K.parca(ad, x, y, yukseklik=h, ayna=ay))
    for (x, y, w, metin, tx, ty) in balonlar:
        h = yukseklik(metin, boy, w - 50) + 40
        svg.append(K.konusma_balonu(x, y, w, h, tx, ty))
        Y(x + 25, y + 20, w - 50, h - 40, metin, boy=boy, hiza="orta", dikey="orta")
    for (x, y, w, h, metin, rk) in etiketler:
        svg.append(rect(x, y, w, h, rk or "#FFFFFF", rx=h / 2, sw=2.5))
        Y(x + 8, y, w - 16, h, metin, boy=min(30, h * 0.6), kalin=True, hiza="orta", dikey="orta")
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 10. haftalık plan / takvim
def plan(yol, baslik, sutunlar, satir_basliklari, hucreler=None, renk=None, boy=28, ikonlar=None, alt=None, ikon_boy=70):
    """hucreler[r][c]: metin ya da '' ; ikonlar[r][c]: parça adı ya da None"""
    renk = renk or P["yesil"]
    n, m = len(sutunlar), len(satir_basliklari)
    hucreler = hucreler or [[""] * n for _ in range(m)]
    x0, gen = 40, W - 80; ilk = 230; cw = (gen - ilk) / n
    hs = [yukseklik(c, boy, cw - 20) for r in hucreler for c in r if c]
    rh = max(110 if ikonlar else 80, (max(hs) if hs else 0) + (90 if ikonlar else 24))
    ah = (yukseklik(alt, 26, gen) + 20) if alt else 0
    H = 110 + 70 + rh * m + 40 + ah
    svg, Y = [], Yazi()
    baslik_bandi(svg, Y, x0, 20, gen, 76, baslik, renk, boy=36)
    y = 110
    svg.append(rect(x0, y, gen, 70 + rh * m, "#FFFFFF", rx=12, sw=3)); svg.append(rect(x0, y, gen, 70, _acik(renk), rx=12, sw=3))
    for i, s in enumerate(sutunlar):
        Y(x0 + ilk + cw * i, y, cw, 70, s, boy=28, kalin=True, hiza="orta", dikey="orta")
        svg.append(line(x0 + ilk + cw * i, y, x0 + ilk + cw * i, y + 70 + rh * m, sw=2))
    for r, sb in enumerate(satir_basliklari):
        yy = y + 70 + rh * r
        svg.append(line(x0, yy, x0 + gen, yy, sw=2))
        Y(x0 + 12, yy, ilk - 24, rh, sb, boy=28, kalin=True, dikey="orta")
        for c in range(n):
            cx = x0 + ilk + cw * c
            ik = ikonlar[r][c] if ikonlar else None
            if ik: svg.append(K.ikon(ik)(cx + cw / 2, yy + (46 if hucreler[r][c] else rh / 2), ikon_boy))
            if hucreler[r][c]:
                Y(cx + 10, yy + (88 if ik else 6), cw - 20, rh - (92 if ik else 12), hucreler[r][c], boy=boy, hiza="orta", dikey="orta" if not ik else "ust")
    if alt: Y(x0, y + 70 + rh * m + 14, gen, ah, alt, boy=26, italik=True, renk=(80, 80, 80))
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 11. Venn
def venn(yol, baslik, sol_ad, sag_ad, sol, ortak, sag, sol_av=None, sag_av=None, boy=36, H=820):
    svg, Y = [], Yazi()
    baslik_bandi(svg, Y, 50, 20, W - 100, 76, baslik, P["mor"], boy=36)
    cy = 120 + (H - 120) / 2 + 20; r = (H - 220) / 2
    svg.append(ellipse(560, cy, 430, r, "#BFDCEF", sw=3, extra='fill-opacity="0.8"'))
    svg.append(ellipse(1040, cy, 430, r, "#FBE38E", sw=3, extra='fill-opacity="0.7"'))
    svg.append(f'<ellipse cx="560" cy="{f(cy)}" rx="430" ry="{f(r)}" fill="none" stroke="{P["kontur"]}" stroke-width="3"/>')
    for x, ad, av in ((300, sol_ad, sol_av), (1300, sag_ad, sag_av)):
        if av: svg.append(kisi_ikon(av, x - 120, 160, 80))
        Y(x - 70, 125, 300, 70, ad, boy=34, kalin=True, dikey="orta")
    for x0, ls in ((190, sol), (650, ortak), (1110, sag)):
        Y(x0, cy - r * 0.6, 300, r * 1.2, "\n".join(ls), boy=boy, hiza="orta", dikey="orta", aralik=1.6)
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 12. numaralı resim panelleri (I-IV)
def paneller(yol, icerikler, sutun=2, etiketler=None, alt_yazilar=None, H=None, boy=28, arka="#EAF4FB"):
    """icerikler: her panel için fn(x, y, w, h) -> svg ; etiketler: ['I','II',...] ; alt_yazilar: panel altına metin."""
    n = len(icerikler); satir = math.ceil(n / sutun)
    pw = (W - 40 - 20 * (sutun - 1)) / sutun
    ah = 0
    if alt_yazilar: ah = max(yukseklik(t, boy, pw - 30) for t in alt_yazilar) + 20
    ph = (H or (satir * 470)) / satir - 20
    H = int(satir * (ph + ah + 20) + 20)
    svg, Y = [], Yazi()
    for i, fn in enumerate(icerikler):
        r, c = divmod(i, sutun)
        x, y = 20 + c * (pw + 20), 20 + r * (ph + ah + 20)
        svg.append(rect(x, y, pw, ph + ah, "#FFFFFF", rx=18, sw=3))
        svg.append(kirp(f"pn{i}_{abs(hash(yol)) % 9999}", x + 3, y + 3, pw - 6, ph - 6, rect(x, y, pw, ph, arka, sw=0.01) + fn(x, y, pw, ph)))
        if etiketler:
            svg.append(circle(x + 42, y + 42, 30, P["sari"], sw=2.5))
            Y(x + 12, y + 12, 60, 60, etiketler[i], boy=28, kalin=True, hiza="orta", dikey="orta")
        if alt_yazilar:
            svg.append(line(x, y + ph, x + pw, y + ph, sw=2))
            Y(x + 15, y + ph + 10, pw - 30, ah - 15, alt_yazilar[i], boy=boy, hiza="orta")
    return ciz(yol, H, svg, Y)


# ------------------------------------------------------------------ 13. resim ızgarası (A–D / E–H)
def izgara(yol, ikonlar, etiketler, sutun=4, alt_yazilar=None, arka="#F3F8EC", boy_oran=0.62):
    n = len(ikonlar); satir = math.ceil(n / sutun)
    fns = [(lambda ad: (lambda x, y, w, h: K.ikon(ad)(x + w / 2, y + h / 2 + 18, min(w, h) * boy_oran)))(a) for a in ikonlar]
    return paneller(yol, fns, sutun=sutun, etiketler=etiketler, alt_yazilar=alt_yazilar, H=satir * 400, arka=arka)
