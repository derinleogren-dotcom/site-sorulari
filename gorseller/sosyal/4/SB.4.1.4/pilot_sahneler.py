"""SB.4.1.4 görselleri (19.12.2026) — empati: sahne, balon, tablo, grafik, pano, telefon; bütün yazılar kodla.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]
"""
import sys, os, math
sys.path.insert(0, "/home/user/site-sorulari/gorseller/sosyal")
from sos_ortak import *  # noqa
from sos_ortak import parca, kaydet, balon, D, oran
from vektorkit.core import rect, circle, ellipse, path, line, poly, f
from vektorkit import Sahne, P
import vektorkit.core as _vc
def _sifir(fn):
    def g(*a, sw=None, extra="", **kw):
        if sw == 0: extra = (extra + ' stroke-opacity="0"').strip()
        return fn(*a, sw=sw, extra=extra, **kw)
    return g
rect, circle, ellipse, path, poly = _sifir(_vc.rect), _sifir(_vc.circle), _sifir(_vc.ellipse), _sifir(_vc.path), _sifir(_vc.poly)

KLASOR = os.path.dirname(os.path.abspath(__file__))
KOD = "SB.4.1.4"
FONT = "DejaVu Sans"
K = P["kontur"]
KAGIT = "#FFFDF6"
DUVAR = "#4A4F57"
ZEMIN_ODA = "#F6EEDF"

def balon(x, y, w, h, kuyruk_x, kuyruk_y, dolgu=None):
    d = dolgu or P["beyaz"]
    if kuyruk_x < x or kuyruk_x > x + w:  # yandan kuyruk
        sol = kuyruk_x < x; kx = x if sol else x + w
        cy = min(max(kuyruk_y, y + 45), y + h - 45)
        return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
                f'<polygon points="{f(kx)},{f(cy-22)} {f(kx)},{f(cy+22)} {f(kuyruk_x)},{f(kuyruk_y)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
                rect(kx - (1 if sol else 5), cy - 19, 6, 38, d, sw=0))
    cx = min(max(kuyruk_x, x + 60), x + w - 60)
    alt = kuyruk_y > y + h
    taban = y + h if alt else y
    return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
            f'<polygon points="{f(cx-24)},{f(taban)} {f(cx+24)},{f(taban)} {f(kuyruk_x)},{f(kuyruk_y)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
            rect(cx - 21, taban - (5 if alt else 1), 42, 6, d, sw=0))

# ---------------------------------------------------------------- yazı
def _esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def yazi(x, y, t, boy=40, renk=None, kalin=False, hiza="middle", italik=False):
    a = {"middle": "middle", "sol": "start", "sag": "end"}.get(hiza, hiza)
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(boy)}" fill="{renk or K}" '
            f'text-anchor="{a}" {"font-weight=\"bold\"" if kalin else ""} {"font-style=\"italic\"" if italik else ""}>{_esc(t)}</text>')

def sar(metin, w, boy):
    """Kelime kaydırma (DejaVu Sans ortalama harf genişliği ≈ 0.56·boy)."""
    n = max(4, int(w / (boy * 0.6)))
    satir, out = "", []
    for k in str(metin).split():
        if len(satir) + len(k) + (1 if satir else 0) <= n:
            satir = (satir + " " + k).strip()
        else:
            out.append(satir); satir = k
    if satir: out.append(satir)
    return out

def cok_satir(x, y, metin, w, boy=36, renk=None, kalin=False, hiza="middle", aralik=1.22):
    ls = sar(metin, w, boy)
    return "".join(yazi(x, y + i * boy * aralik, l, boy, renk, kalin, hiza) for i, l in enumerate(ls)), len(ls)

def balon_yazi(x, y, w, h, kx, ky, metin, boy=34, dolgu=None, kalin=False):
    ls = sar(metin, w - 40, boy)
    toplam = len(ls) * boy * 1.22
    y0 = y + (h - toplam) / 2 + boy * 0.85
    return balon(x, y, w, h, kx, ky, dolgu) + "".join(yazi(x + w / 2, y0 + i * boy * 1.22, l, boy, kalin=kalin) for i, l in enumerate(ls))

def baslik_serit(s, x, y, w, metin, renk=None, boy=44, h=70):
    s.ekle(rect(x, y, w, h, renk or P["lacivert"], rx=16, sw=0), yazi(x + w / 2, y + h / 2 + boy * 0.36, metin, boy, P["beyaz"], kalin=True))

# ---------------------------------------------------------------- işaretler
def harf(x, y, h, renk=None, r=30, boy=None):
    c = renk or P["kirmizi"]
    return (circle(x, y, r, P["beyaz"], sw=5, extra=f'style="stroke:{c}"') +
            yazi(x, y + (boy or r * 1.25) * 0.36, h, boy or r * 1.25, c, kalin=True))

def numara(x, y, n, renk=None, r=30):
    c = renk or P["lacivert"]
    return circle(x, y, r, c, sw=0) + yazi(x, y + r * 0.45, n, r * 1.25, P["beyaz"], kalin=True)

def yon_oku(x, y, r=58, tum=False):
    """Kuzey oku: kırmızı uç kuzey, üstte 'K'."""
    o = circle(x, y, r, P["beyaz"], sw=3)
    o += poly([(x, y - r * 0.82), (x + r * 0.2, y), (x - r * 0.2, y)], P["kirmizi"], sw=2)
    o += poly([(x, y + r * 0.82), (x + r * 0.2, y), (x - r * 0.2, y)], P["beyaz"], sw=2)
    o += poly([(x - r * 0.82, y), (x, y - r * 0.14), (x, y + r * 0.14)], P["acik_gri"], sw=2)
    o += poly([(x + r * 0.82, y), (x, y - r * 0.14), (x, y + r * 0.14)], P["acik_gri"], sw=2)
    o += yazi(x, y - r - 12, "K", 40, P["kirmizi"], kalin=True)
    if tum:
        o += yazi(x, y + r + 42, "G", 34, kalin=True) + yazi(x + r + 26, y + 12, "D", 34, kalin=True) + yazi(x - r - 26, y + 12, "B", 34, kalin=True)
    return o

def lejant(s, x, y, w, ogeler, baslik="Lejant", boy=32, satir=64, sw_ikon=78):
    """ogeler: [(ikon_fonksiyonu(x,y,w,h), 'ad'), ...]"""
    h = 70 + satir * len(ogeler) + 10
    s.ekle(rect(x, y, w, h, P["beyaz"], rx=14, sw=3))
    s.ekle(rect(x, y, w, 56, P["acik_sari"], rx=14, sw=3), rect(x + 2, y + 40, w - 4, 16, P["acik_sari"], sw=0))
    s.ekle(yazi(x + w / 2, y + 40, baslik, 32, kalin=True))
    for i, (fn, ad) in enumerate(ogeler):
        cy = y + 70 + satir * i + satir / 2 - 6
        s.ekle(fn(x + 18, cy - 22, sw_ikon - 18, 44))
        s.ekle(yazi(x + sw_ikon + 16, cy + boy * 0.36, ad, boy, hiza="sol"))
    return h

def etiket(x, y, metin, boy=38, dolgu=None, renk=None, kalin=True, pad=16):
    """Ortalanmış beyaz etiket kutusu: (x,y) merkez."""
    w = len(metin) * boy * 0.6 + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu or P["beyaz"], rx=10, sw=2.5) + yazi(x, y + boy * 0.36, metin, boy, renk, kalin)

def kagit(s, x, y, w, h, renk=KAGIT):
    s.ekle(rect(x + 8, y + 8, w, h, "#D9D4C7", rx=10, sw=0), rect(x, y, w, h, renk, rx=10, sw=3))


# ================================================================ SB.4.1.4 yardımcıları
os.environ.setdefault("VK_PNG_PALET", "0")   # brif: renk düşürme yok
B = 46            # temel yazı boyu (1600 birim genişlikte ≥ 43 → 2400 px'te ≥ 64 px)
from vektorkit.kutuphane import KUT as _KUT
import re as _re2

def kaydet16(s, klasor, kod):
    """sos_ortak.kaydet'in 1600 px PNG'li hâli (parçalar SVG'de göreli bağlantı)."""
    from sos_ortak import _PRC, _KLIP
    yol = os.path.join(klasor, kod); s.kaydet(yol, png_genislik=1600)
    t = open(yol + ".svg", encoding="utf-8").read()
    def bag(m):
        rel = os.path.relpath(os.path.realpath(os.path.join(_KUT, m.group(1))), os.path.realpath(klasor))
        im = f'<image xlink:href="{rel}" href="{rel}" width="{m.group(2)}" height="{m.group(3)}"/>'
        if m.group(4) in _KLIP: im = f'<g clip-path="url(#{_KLIP[m.group(4)]})">{im}</g>'
        return f'<g transform="{m.group(4)}" opacity="{m.group(5)}">{im}</g>'
    t = _PRC.sub(bag, t)
    if "xlink:href" in t and "xmlns:xlink" not in t[:600]: t = t.replace("<svg ", '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1)
    open(yol + ".svg", "w", encoding="utf-8").write(t)
    print("✓", kod)

GORSELLER = {}
def gorsel(fn):
    GORSELLER[fn.__name__] = fn
    return fn

def calistir(adlar=None):
    for ad, fn in sorted(GORSELLER.items()):
        if adlar and ad not in adlar: continue
        s = fn()
        if s is None: print("✓", f"{KOD}_{ad} (matplotlib)"); continue
        kaydet16(s, KLASOR, f"{KOD}_{ad}")

def arka(s, ad, W, H, op=0.4, x=0, y=0):
    panel(s, x, y, W, H, [rect(0, 0, W, H, "#FFFFFF", sw=0, extra=f'opacity="{op}"')], arka=ad)

def isim(x, y, t, boy=B):
    return etiket(x, y, t, boy, dolgu=P["acik_sari"])

def blok(x, y, w, metin, boy=B, renk=None, kalin=False, hiza="middle", aralik=1.22):
    """Kaydırılmış çok satır; (x,y) ilk satır taban çizgisi; hiza sol ise x sol kenar."""
    ls = sar(metin, w, boy)
    return "".join(yazi(x, y + i * boy * aralik, l, boy, renk, kalin, hiza) for i, l in enumerate(ls))

def kutu_yazi(x, y, w, h, metin, boy=B, dolgu=None, renk=None, kalin=False, rx=16, sw=3):
    ls = sar(metin, w - 30, boy)
    toplam = len(ls) * boy * 1.22
    y0 = y + (h - toplam) / 2 + boy * 0.85
    return rect(x, y, w, h, dolgu or P["beyaz"], rx=rx, sw=sw) + "".join(yazi(x + w / 2, y0 + i * boy * 1.22, l, boy, renk, kalin) for i, l in enumerate(ls))

def tablo(s, x, y, ws, satirlar, rh=96, boy=B, bas=None, bas_h=None, zebra="#F4F7FB", hizalar=None, hucre_renk=None):
    """satirlar[0] başlık. Hücre metni kaydırılır. hucre_renk: {(i,j): renk}."""
    bh = bas_h or rh
    yy = y
    for i, sat in enumerate(satirlar):
        h = bh if i == 0 else rh
        xx = x
        for j, (w, t) in enumerate(zip(ws, sat)):
            dol = (bas or P["lacivert"]) if i == 0 else ((hucre_renk or {}).get((i, j)) or (zebra if i % 2 == 0 else P["beyaz"]))
            s.ekle(rect(xx, yy, w, h, dol, sw=3))
            ls = sar(t, w - 24, boy)
            y0 = yy + (h - len(ls) * boy * 1.18) / 2 + boy * 0.84
            hz = (hizalar or ["middle"] * len(ws))[j] if i > 0 else "middle"
            tx = xx + w / 2 if hz == "middle" else xx + 18
            for k_, l in enumerate(ls):
                s.ekle(yazi(tx, y0 + k_ * boy * 1.18, l, boy, P["beyaz"] if i == 0 else None, kalin=(i == 0), hiza=hz))
            xx += w
        yy += h
    return yy

def telefon(s, x, y, w, h, baslik, mesajlar, boy=B):
    """mesajlar: (gönderen, metin, sag_mi). Gönderen adı kalın, balonun üstünde."""
    s.ekle(rect(x, y, w, h, "#2B2F36", rx=48, sw=3), rect(x + 22, y + 70, w - 44, h - 130, "#EAF2EA", rx=10, sw=0))
    s.ekle(rect(x + w / 2 - 60, y + 28, 120, 14, "#555B63", rx=7, sw=0), circle(x + w / 2, y + h - 32, 18, "#555B63", sw=0))
    s.ekle(rect(x + 22, y + 70, w - 44, 92, P["koyu_yesil"], sw=0), yazi(x + w / 2, y + 132, baslik, boy, P["beyaz"], kalin=True))
    yy = y + 190
    for (kim, metin, sag) in mesajlar:
        bw = w - 150
        ls = sar(metin, bw - 40, boy)
        bh = len(ls) * boy * 1.2 + (boy * 1.3 if kim else 0) + 34
        bx = x + w - 44 - bw if sag else x + 44
        s.ekle(rect(bx, yy, bw, bh, "#D9F2C6" if sag else P["beyaz"], rx=22, sw=2.5))
        ty = yy + boy * 1.05
        if kim:
            s.ekle(yazi(bx + 24, ty, kim, boy, P["mavi"] if not sag else P["koyu_yesil"], kalin=True, hiza="sol")); ty += boy * 1.3
        for l in ls:
            s.ekle(yazi(bx + 24, ty, l, boy, hiza="sol")); ty += boy * 1.2
        yy += bh + 26
    return yy

def pano(s, x, y, w, h):
    s.ekle(rect(x - 18, y - 18, w + 36, h + 36, P["kahve"], rx=10, sw=3), rect(x, y, w, h, "#D8A86A", sw=2))

def not_kagidi(x, y, w, h, metin, renk="#FFF4B8", boy=B, kalin=False, aci=0):
    g = rect(x + 6, y + 8, w, h, "#00000022", rx=6, sw=0) + kutu_yazi(x, y, w, h, metin, boy, dolgu=renk, kalin=kalin, rx=6, sw=2.5)
    g += circle(x + w / 2, y + 16, 12, P["kirmizi"], sw=2)
    return f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{g}</g>' if aci else g

def dusunce(x, y, w, h, kx, ky, metin, boy=B):
    """Düşünce balonu: bulut kenarlı oval + küçük daireler."""
    o = ellipse(x + w / 2, y + h / 2, w / 2, h / 2, P["beyaz"], sw=3)
    mx, my = x + w / 2, y + h
    for i, r in enumerate((22, 15, 10)):
        t = (i + 1) / 4
        o += circle(mx + (kx - mx) * t, my + (ky - my) * t + 10, r, P["beyaz"], sw=3)
    ls = sar(metin, w * 0.78, boy)
    y0 = y + (h - len(ls) * boy * 1.2) / 2 + boy * 0.85
    return o + "".join(yazi(x + w / 2, y0 + i * boy * 1.2, l, boy) for i, l in enumerate(ls))

# ---- piktogramlar (levha simgeleri)
def ikon_sandalye(cx, cy, r, renk="#FFFFFF"):
    k_ = r / 100
    o = circle(cx - 10 * k_, cy - 70 * k_, 16 * k_, renk, sw=0)
    o += f'<path d="M{f(cx-14*k_)},{f(cy-45*k_)} L{f(cx-8*k_)},{f(cy+10*k_)} L{f(cx+40*k_)},{f(cy+10*k_)} L{f(cx+58*k_)},{f(cy+55*k_)}" fill="none" stroke="{renk}" stroke-width="{f(16*k_)}" stroke-linecap="round" stroke-linejoin="round"/>'
    o += f'<path d="M{f(cx-11*k_)},{f(cy-20*k_)} L{f(cx+28*k_)},{f(cy-20*k_)}" stroke="{renk}" stroke-width="{f(14*k_)}" stroke-linecap="round"/>'
    o += f'<path d="M{f(cx-40*k_)},{f(cy-10*k_)} A{f(45*k_)},{f(45*k_)} 0 1 0 {f(cx+30*k_)},{f(cy+40*k_)}" fill="none" stroke="{renk}" stroke-width="{f(12*k_)}" stroke-linecap="round"/>'
    return o

def ikon_yasli(cx, cy, r, renk="#FFFFFF"):
    k_ = r / 100
    o = circle(cx, cy - 70 * k_, 16 * k_, renk, sw=0)
    o += f'<path d="M{f(cx)},{f(cy-50*k_)} Q{f(cx-14*k_)},{f(cy-20*k_)} {f(cx-6*k_)},{f(cy+15*k_)} L{f(cx-22*k_)},{f(cy+70*k_)} M{f(cx-6*k_)},{f(cy+15*k_)} L{f(cx+14*k_)},{f(cy+70*k_)} M{f(cx-4*k_)},{f(cy-30*k_)} L{f(cx+30*k_)},{f(cy-5*k_)}" fill="none" stroke="{renk}" stroke-width="{f(14*k_)}" stroke-linecap="round" stroke-linejoin="round"/>'
    o += f'<path d="M{f(cx+30*k_)},{f(cy-10*k_)} L{f(cx+38*k_)},{f(cy+70*k_)}" stroke="{renk}" stroke-width="{f(8*k_)}" stroke-linecap="round"/>'
    return o

def ikon_kulak(cx, cy, r, renk="#FFFFFF"):
    k_ = r / 100
    o = f'<path d="M{f(cx-25*k_)},{f(cy+5*k_)} Q{f(cx-30*k_)},{f(cy-60*k_)} {f(cx+10*k_)},{f(cy-60*k_)} Q{f(cx+45*k_)},{f(cy-55*k_)} {f(cx+35*k_)},{f(cy-10*k_)} Q{f(cx+28*k_)},{f(cy+15*k_)} {f(cx+10*k_)},{f(cy+30*k_)} Q{f(cx-5*k_)},{f(cy+55*k_)} {f(cx-20*k_)},{f(cy+55*k_)}" fill="none" stroke="{renk}" stroke-width="{f(13*k_)}" stroke-linecap="round"/>'
    o += f'<path d="M{f(cx-5*k_)},{f(cy-5*k_)} Q{f(cx-5*k_)},{f(cy-35*k_)} {f(cx+12*k_)},{f(cy-32*k_)}" fill="none" stroke="{renk}" stroke-width="{f(10*k_)}" stroke-linecap="round"/>'
    return o

def ikon_braille(cx, cy, r, renk="#FFFFFF"):
    k_ = r / 100; o = ""
    for i in range(2):
        for j in range(3):
            o += circle(cx - 22 * k_ + i * 44 * k_, cy - 45 * k_ + j * 45 * k_, 13 * k_, renk if (i, j) in ((0, 0), (0, 1), (1, 0), (1, 2)) else "none", sw=0 if (i, j) in ((0, 0), (0, 1), (1, 0), (1, 2)) else 3, extra=f'style="stroke:{renk}"')
    return o

def ikon_bebek(cx, cy, r, renk="#FFFFFF"):
    k_ = r / 100
    o = circle(cx - 30 * k_, cy - 65 * k_, 15 * k_, renk, sw=0)
    o += f'<path d="M{f(cx-30*k_)},{f(cy-45*k_)} L{f(cx-30*k_)},{f(cy+15*k_)} L{f(cx-45*k_)},{f(cy+70*k_)} M{f(cx-30*k_)},{f(cy+15*k_)} L{f(cx-15*k_)},{f(cy+70*k_)} M{f(cx-30*k_)},{f(cy-25*k_)} L{f(cx+5*k_)},{f(cy-5*k_)}" fill="none" stroke="{renk}" stroke-width="{f(13*k_)}" stroke-linecap="round"/>'
    o += f'<path d="M{f(cx+5*k_)},{f(cy-15*k_)} L{f(cx+55*k_)},{f(cy-15*k_)} Q{f(cx+60*k_)},{f(cy+30*k_)} {f(cx+15*k_)},{f(cy+30*k_)} Z" fill="{renk}"/>'
    o += circle(cx + 15 * k_, cy + 50 * k_, 10 * k_, renk, sw=0) + circle(cx + 45 * k_, cy + 50 * k_, 10 * k_, renk, sw=0)
    return o

def levha(cx, cy, r, ikon, zemin=None):
    return rect(cx - r, cy - r, 2 * r, 2 * r, zemin or P["mavi"], rx=r * 0.18, sw=3) + ikon(cx, cy + r * 0.05, r * 0.85)

# ---- sahne parçaları (kodla)
def kilavuz(x, y, w, h):
    """Kabartmalı sarı kılavuz yüzey şeridi (yatay)."""
    o = rect(x, y, w, h, "#F5C431", sw=2)
    for i in range(int(w / 28)):
        for j in range(max(1, int(h / 28))):
            o += circle(x + 14 + i * 28, y + 14 + j * 28, 6, "#E0A91C", sw=0)
    return o

def merdiven(x, y, n=5, bw=60, bh=34, renk="#C9CDD2"):
    """Sol alt köşe (x,y); sağa doğru yükselen basamaklar."""
    o = ""
    for i in range(n):
        o += rect(x + i * bw, y - (i + 1) * bh, (n - i) * bw, bh, renk, sw=2.5)
    return o

def rampa_kod(x, y, w, h, renk="#B9C0C8"):
    """Sağa yükselen rampa + korkuluk; sol alt (x,y)."""
    o = poly([(x, y), (x + w, y), (x + w, y - h)], renk, sw=3)
    o += line(x + 10, y - 60, x + w, y - h - 60, sw=6, color=P["koyu_gri"])
    for i in range(4):
        px = x + 30 + i * (w - 40) / 3
        o += line(px, y - (px - x) / w * h, px, y - (px - x) / w * h - 60, sw=5, color=P["koyu_gri"])
    return o

def bank_on(x, y, w=260):
    return rect(x, y - 70, w, 22, P["kahve"], rx=6, sw=2.5) + rect(x, y - 120, w, 18, P["kahve"], rx=6, sw=2.5) + rect(x + 20, y - 48, 16, 48, P["koyu_gri"], sw=2) + rect(x + w - 36, y - 48, 16, 48, P["koyu_gri"], sw=2)

def bisiklet_kod(x, y, s_=1, renk=None):
    r = 55 * s_; c = renk or P["kirmizi"]
    o = circle(x - 85 * s_, y - r, r, "none", sw=6) + circle(x + 85 * s_, y - r, r, "none", sw=6)
    o += f'<path d="M{f(x-85*s_)},{f(y-r)} L{f(x-20*s_)},{f(y-r-80*s_)} L{f(x+60*s_)},{f(y-r-80*s_)} L{f(x+85*s_)},{f(y-r)} M{f(x-20*s_)},{f(y-r-80*s_)} L{f(x)},{f(y-r)} L{f(x+60*s_)},{f(y-r-80*s_)} M{f(x-85*s_)},{f(y-r)} L{f(x)},{f(y-r)}" fill="none" stroke="{c}" stroke-width="{f(9*s_)}" stroke-linejoin="round"/>'
    o += rect(x - 45 * s_, y - r - 100 * s_, 50 * s_, 14 * s_, P["kontur"], rx=6, sw=0) + line(x + 60 * s_, y - r - 80 * s_, x + 50 * s_, y - r - 125 * s_, sw=7) + line(x + 30 * s_, y - r - 125 * s_, x + 75 * s_, y - r - 125 * s_, sw=7)
    return o

def araba_yan(x, y, w=420, renk=None):
    c = renk or P["mavi"]; h = w * 0.36
    o = path(f"M{f(x)},{f(y-40)} L{f(x)},{f(y-h*0.62)} L{f(x+w*0.2)},{f(y-h*0.66)} L{f(x+w*0.32)},{f(y-h)} L{f(x+w*0.72)},{f(y-h)} L{f(x+w*0.85)},{f(y-h*0.62)} L{f(x+w)},{f(y-h*0.55)} L{f(x+w)},{f(y-40)} Z", c, sw=3)
    o += rect(x + w * 0.36, y - h * 0.92, w * 0.15, h * 0.26, P["acik_mavi"], sw=2) + rect(x + w * 0.54, y - h * 0.92, w * 0.15, h * 0.26, P["acik_mavi"], sw=2)
    o += circle(x + w * 0.22, y - 40, 42, "#2B2F36", sw=3) + circle(x + w * 0.22, y - 40, 16, P["gri"], sw=0) + circle(x + w * 0.8, y - 40, 42, "#2B2F36", sw=3) + circle(x + w * 0.8, y - 40, 16, P["gri"], sw=0)
    return o

def poset(x, y, s_=1, renk="#F3F3F3"):
    return path(f"M{f(x-40*s_)},{f(y)} L{f(x-46*s_)},{f(y-90*s_)} L{f(x+46*s_)},{f(y-90*s_)} L{f(x+40*s_)},{f(y)} Z", renk, sw=2.5) + path(f"M{f(x-22*s_)},{f(y-90*s_)} Q{f(x)},{f(y-140*s_)} {f(x+22*s_)},{f(y-90*s_)}", "none", sw=4) + circle(x - 14 * s_, y - 92 * s_, 14 * s_, P["turuncu"], sw=1.5) + circle(x + 16 * s_, y - 95 * s_, 13 * s_, P["yesil"], sw=1.5)

def ev_cephe(x, y, w, h, renk="#F2D7A6", kat=3, pen=3):
    o = rect(x, y - h, w, h, renk, sw=3) + poly([(x - 20, y - h), (x + w / 2, y - h - 90), (x + w + 20, y - h)], "#C8644A", sw=3)
    for i in range(kat):
        for j in range(pen):
            o += rect(x + 30 + j * (w - 60) / pen, y - h + 30 + i * (h - 40) / kat, (w - 60) / pen - 30, (h - 40) / kat - 40, P["acik_mavi"], sw=2)
    return o

def yuz(cx, cy, r, tur):
    """Duygu yüzü: mutlu, uzgun, kizgin, sasirmis, endiseli."""
    renk = {"mutlu": "#FFD966", "uzgun": "#A9C9EC", "kizgin": "#F3A29A", "sasirmis": "#FFE9A8", "endiseli": "#D9C8F0"}[tur]
    o = circle(cx, cy, r, renk, sw=4)
    ex = r * 0.35; ey = cy - r * 0.18
    if tur == "sasirmis":
        o += circle(cx - ex, ey, r * 0.11, K, sw=0) + circle(cx + ex, ey, r * 0.11, K, sw=0) + ellipse(cx, cy + r * 0.42, r * 0.16, r * 0.2, K, sw=0)
        return o
    o += circle(cx - ex, ey, r * 0.08, K, sw=0) + circle(cx + ex, ey, r * 0.08, K, sw=0)
    if tur == "mutlu": o += f'<path d="M{f(cx-r*0.45)},{f(cy+r*0.2)} Q{f(cx)},{f(cy+r*0.7)} {f(cx+r*0.45)},{f(cy+r*0.2)}" fill="none" stroke="{K}" stroke-width="{f(r*0.08)}" stroke-linecap="round"/>'
    if tur in ("uzgun", "endiseli"): o += f'<path d="M{f(cx-r*0.4)},{f(cy+r*0.55)} Q{f(cx)},{f(cy+r*0.2)} {f(cx+r*0.4)},{f(cy+r*0.55)}" fill="none" stroke="{K}" stroke-width="{f(r*0.08)}" stroke-linecap="round"/>'
    if tur == "kizgin":
        o += f'<path d="M{f(cx-r*0.4)},{f(cy+r*0.5)} L{f(cx+r*0.4)},{f(cy+r*0.5)}" stroke="{K}" stroke-width="{f(r*0.08)}" stroke-linecap="round"/>'
        o += line(cx - r * 0.55, ey - r * 0.3, cx - r * 0.18, ey - r * 0.12, sw=r * 0.07) + line(cx + r * 0.55, ey - r * 0.3, cx + r * 0.18, ey - r * 0.12, sw=r * 0.07)
    if tur == "uzgun": o += ellipse(cx + ex, ey + r * 0.25, r * 0.06, r * 0.1, P["mavi"], sw=0)
    if tur == "endiseli": o += line(cx - r * 0.55, ey - r * 0.15, cx - r * 0.2, ey - r * 0.3, sw=r * 0.06) + line(cx + r * 0.55, ey - r * 0.15, cx + r * 0.2, ey - r * 0.3, sw=r * 0.06)
    return o

def mpl_bar(kod, baslik, adlar, degerler, ylabel, xlabel, ymax, renkler=None, adim=1, yatay=False, figsize=(8, 5.2)):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=figsize, dpi=200)
    rk = renkler or [P["mavi"], P["turuncu"], P["yesil"], P["mor"], P["kirmizi"]]
    if yatay:
        ax.barh(adlar, degerler, color=rk[:len(adlar)], edgecolor=K, linewidth=1.5, height=0.6)
        ax.set_xlim(0, ymax); ax.set_xticks(range(0, ymax + 1, adim)); ax.invert_yaxis()
        ax.set_xlabel(ylabel, fontsize=18, fontweight="bold"); ax.grid(axis="x", color="#D0D4DA", linewidth=1)
    else:
        ax.bar(adlar, degerler, color=rk[:len(adlar)], edgecolor=K, linewidth=1.5, width=0.6)
        ax.set_ylim(0, ymax); ax.set_yticks(range(0, ymax + 1, adim))
        ax.set_ylabel(ylabel, fontsize=18, fontweight="bold"); ax.grid(axis="y", color="#D0D4DA", linewidth=1)
        if xlabel: ax.set_xlabel(xlabel, fontsize=18, fontweight="bold")
    ax.set_title(baslik, fontsize=19, fontweight="bold", pad=14)
    ax.tick_params(labelsize=17); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(KLASOR, f"{KOD}_{kod}.png"), facecolor="white"); plt.close(fig)
    return None

# ================================================================ GÖRSELLER
@gorsel
def P01():
    """Sınıf panosu: empati adımları, 3. adım soru işaretli (soru 'boşluğa ne gelir' diyor)."""
    s = Sahne(1600, 1050)
    arka(s, "ap_sinif", 1600, 1050, 0.5)
    pano(s, 450, 40, 1110, 640)
    baslik_serit(s, 480, 64, 1050, "Kendimi Onun Yerine Koyuyorum", P["mor"], boy=50, h=84)
    notlar = [("1. adım", "Onu dikkatle dinlerim.", "#FFF4B8"), ("2. adım", "Ne hissettiğini düşünürüm.", "#CFE8FF"), ("3. adım", "", "#FFD9D2")]
    for i, (b, m, r_) in enumerate(notlar):
        x = 490 + i * 355
        s.ekle(rect(x + 6, y_ := 190, 320, 440, "#9C7A4C", rx=6, sw=0), rect(x, 182, 320, 440, r_, rx=6, sw=2.5), circle(x + 160, 200, 13, P["kirmizi"], sw=2))
        s.ekle(yazi(x + 160, 275, b, 50, P["lacivert"], kalin=True))
        if m: s.ekle(blok(x + 160, 370, 280, m, 48))
        else: s.ekle(yazi(x + 160, 480, "?", 170, P["kirmizi"], kalin=True))
    s.ekle(parca("ece_on_gosteren", 230, 1030, yukseklik=600), isim(230, 1005, "Ece"))
    s.ekle(parca("kerem_on_duz", 1080, 1040, yukseklik=330), isim(1080, 1012, "Kerem"))
    s.ekle(parca("ayse_on_duz", 1330, 1040, yukseklik=330), isim(1330, 1012, "Ayşe"))
    return s

def sokak_zemin(s, W=1600, kal_y=520, yol_y=800, H=1000):
    s.ekle(rect(0, 0, W, kal_y, "#DDEEFA", sw=0), rect(0, kal_y, W, yol_y - kal_y, "#E3DED4", sw=0))
    for i in range(0, W, 120): s.ekle(line(i, kal_y, i, yol_y, sw=1.5, color="#CFC8BB"))
    s.ekle(rect(0, yol_y - 12, W, 24, "#B9B2A5", sw=2), rect(0, yol_y + 12, W, H - yol_y - 12, "#8E959E", sw=0))
    for i in range(40, W, 260): s.ekle(rect(i, yol_y + (H - yol_y) / 2 + 10, 150, 16, P["beyaz"], sw=0))

@gorsel
def P02():
    """Sokak: 1 kılavuz yüzey (dede yürüyor), 2 kaldırım rampası, 3 sesli trafik ışığı, 4 bank."""
    s = Sahne(1600, 1000)
    sokak_zemin(s)
    s.ekle(parca("apartman", 380, 522, yukseklik=430), parca("mustakil_ev", 1000, 522, yukseklik=320))
    s.ekle(circle(1380, 330, 110, P["yesil"], sw=3), rect(1365, 420, 30, 102, P["kahve"], sw=2))
    s.ekle(kilavuz(0, 610, 1170, 56))
    s.ekle(bank_on(640, 600, 250))
    # kaldırım rampası
    s.ekle(poly([(1360, 788), (1560, 788), (1590, 812), (1330, 812)], "#C7CCD2", sw=2.5))
    s.ekle(poly([(1380, 700), (1540, 700), (1560, 788), (1360, 788)], "#D3D8DD", sw=2.5))
    for i in range(6): s.ekle(line(1390 + i * 28, 712, 1376 + i * 32, 780, sw=4, color="#A9B0B8"))
    s.ekle(rect(1534, 540, 12, 160, P["gri"], sw=2), levha(1540, 510, 40, ikon_sandalye))
    # trafik ışığı + ses kutusu
    s.ekle(parca("trafik_isigi", 1250, 640, yukseklik=520))
    s.ekle(rect(1268, 480, 70, 80, P["sari"], rx=10, sw=3), ikon_kulak(1303, 520, 30, K) if False else "",
           f'<path d="M1285,505 L1298,505 L1315,490 L1315,550 L1298,535 L1285,535 Z" fill="{K}"/>',
           f'<path d="M1322,505 Q1332,520 1322,535" fill="none" stroke="{K}" stroke-width="4"/>')
    s.ekle(parca("dede_beyaz_baston", 300, 662, yukseklik=430))
    s.ekle(parca("ece_yan_yuruyen", 1050, 700, yukseklik=300, ayna=True))
    for (x, y, n) in ((120, 638, "1"), (1460, 650, "2"), (1350, 440, "3"), (765, 440, "4")):
        s.ekle(numara(x, y, n, r=40))
    return s

def otobus_koltuk(x, y, renk=P["mavi"]):
    """Sağa bakan koltuk: sırt solda; taban sol alt (x,y)."""
    return rect(x, y - 380, 50, 300, renk, rx=18, sw=3) + rect(x, y - 140, 210, 60, renk, rx=14, sw=3) + rect(x + 70, y - 80, 30, 80, P["koyu_gri"], sw=2)

@gorsel
def P03():
    """Otobüs içi: öncelikli koltuk levhası; Kerem öncelikli koltukta, nine poşetlerle ayakta, boş koltuk yok."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EEF1F4", sw=0), rect(0, 860, 1600, 140, "#9AA3AD", sw=0), rect(0, 0, 1600, 60, "#C9D1DA", sw=0))
    for i in range(4): s.ekle(rect(40 + i * 330, 110, 280, 260, "#BFE0F5", rx=16, sw=4))
    s.ekle(rect(1360, 60, 26, 800, P["sari"], sw=2), rect(0, 70, 1600, 16, P["sari"], sw=2))
    for i in range(5): s.ekle(line(160 + i * 300, 86, 160 + i * 300, 150, sw=4), circle(160 + i * 300, 170, 20, "none", sw=6))
    kisiler = [("anne_yan_oturan", P["mavi"]), ("dede_yan_oturan", P["mavi"]), ("kerem_yan_oturan", P["turuncu"]), ("baba_yan_oturan", P["mavi"])]
    for i, (pa, rk_) in enumerate(kisiler):
        x = 30 + i * 330
        s.ekle(otobus_koltuk(x, 860, rk_))
        h = 420 if pa.startswith("kerem") else 560
        s.ekle(parca(pa, x + 110, 862, yukseklik=h))
        s.ekle(rect(x - 6, 720, 222, 66, rk_, rx=14, sw=3), rect(x, 480, 50, 260, rk_, rx=18, sw=3), rect(x - 6, 786, 160, 74, "#6E7883", sw=3))
    # öncelikli koltuk levhası (Kerem'in koltuğunun üstünde)
    lx = 640; s.ekle(rect(lx, 95, 430, 340, P["beyaz"], rx=16, sw=5, extra=f'style="stroke:{P["koyu_turuncu"]}"'))
    s.ekle(rect(lx, 95, 430, 80, P["koyu_turuncu"], rx=16, sw=0), rect(lx, 150, 430, 25, P["koyu_turuncu"], sw=0))
    s.ekle(yazi(lx + 215, 152, "Öncelikli koltuk", 46, P["beyaz"], kalin=True))
    for j, ik in enumerate((ikon_yasli, ikon_sandalye, ikon_bebek)):
        s.ekle(levha(lx + 105 + j * 110, 240, 45, ik))
    s.ekle(blok(lx + 215, 342, 400, "İhtiyacı olana yer verin.", 44))
    s.ekle(parca("nine_on_duz", 1480, 860, yukseklik=560), poset(1425, 860, 1.0), poset(1545, 860, 1.0, "#FFE7C7"))
    return s

@gorsel
def P04():
    return mpl_bar("P04", "Yeni bir sınıfa ilk gün gitsem ne hissederim?", ["Utanırım", "Yalnız\nhissederim", "Endişe-\nlenirim", "Rahat\nolurum"], [8, 7, 6, 4],
                   "Öğrenci sayısı", "", 10, renkler=[P["mor"], P["mavi"], P["turuncu"], P["yesil"]], adim=1)

@gorsel
def P05():
    """Türkçeyi yeni öğrenen öğrenci için üç öneri (Kerem'inki dışlayıcı)."""
    s = Sahne(1600, 1100)
    arka(s, "ap_sinif", 1600, 1100, 0.55)
    veri = [("ece_on_duz", "Ece", "Onunla resimler ve el işaretleriyle anlaşabiliriz."),
            ("kerem_on_duz", "Kerem", "Türkçe bilmiyor, oyunlarımıza almayalım."),
            ("yusuf_on_duz", "Yusuf", "Ona sınıftaki eşyaların adlarını öğretebiliriz.")]
    for i, (pa, ad, m) in enumerate(veri):
        cx = 270 + i * 530
        s.ekle(parca(pa, cx, 1080, yukseklik=470), isim(cx, 1055, ad))
        s.ekle(balon_yazi(cx - 245, 40, 490, 420, cx, 600, m, 46))
    return s

def apt_giris(w, h, kapi_x=None):
    o = rect(0, 0, w, h, "#F3E3C6", sw=0) + rect(0, h - 70, w, 70, "#CFC8BB", sw=0)
    kx = kapi_x if kapi_x is not None else w - 200
    o += rect(kx, h - 330 - 150, 150, 330, P["kahve"], rx=6, sw=3) + circle(kx + 125, h - 330, 9, P["sari"], sw=1.5)
    return o

def panel_harf(s, x, y, h_):
    s.ekle(circle(x + 50, y + 50, 40, P["lacivert"], sw=3), yazi(x + 50, y + 68, h_, 50, P["beyaz"], kalin=True))

@gorsel
def P06():
    """Karışık dört kare (K: merdivende taşıyor, L: nineyi görüyor, M: teşekkür, N: yardım teklif ediyor). Doğru: L-N-K-M."""
    s = Sahne(1600, 1140)
    W_, H_ = 770, 545
    poz = [(20, 20), (810, 20), (20, 585), (810, 585)]
    # K
    st = "".join(rect(200 + i * 85, H_ - 70 - (i + 1) * 50, W_ - 200 - i * 85, 50, "#C9CDD2", sw=2.5) for i in range(6))
    k_ = [rect(0, 0, W_, H_, "#F3E3C6", sw=0), rect(0, H_ - 70, W_, 70, "#CFC8BB", sw=0), st,
          parca("nine_yan_yuruyen", 170, H_ - 70, yukseklik=330),
          parca("kerem_yan_yuruyen", 520, H_ - 70 - 4 * 50, yukseklik=280), poset(575, H_ - 70 - 4 * 50 - 95, 0.8)]
    # L
    l_ = [apt_giris(W_, H_, 560), merdiven(420, H_ - 70, 3, 50, 30), parca("nine_on_duz", 470, H_ - 100, yukseklik=360),
          poset(395, H_ - 70, 0.9), poset(560, H_ - 70, 0.9, "#FFE7C7"), parca("kerem_yan_yuruyen", 140, H_ - 60, yukseklik=280)]
    # M
    m_ = [apt_giris(W_, H_, 420), parca("nine_on_duz", 500, H_ - 60, yukseklik=360), poset(620, H_ - 66, 0.8), poset(690, H_ - 66, 0.8, "#FFE7C7"),
          parca("kerem_on_el_sallayan", 200, H_ - 60, yukseklik=280),
          balon_yazi(330, 20, 420, 140, 470, 180, "Çok teşekkür ederim!", 46)]
    # N
    n_ = [apt_giris(W_, H_, 600), merdiven(470, H_ - 70, 3, 50, 30), parca("nine_yan_duz", 470, H_ - 70, yukseklik=360, ayna=True),
          poset(390, H_ - 70, 0.9), parca("kerem_yan_duz", 210, H_ - 60, yukseklik=280),
          balon_yazi(140, 20, 470, 150, 225, 215, "Yardım edebilir miyim?", 46)]
    for (x, y), (h_, ic) in zip(poz, [("K", k_), ("L", l_), ("M", m_), ("N", n_)]):
        panel(s, x, y, W_, H_, ic)
        panel_harf(s, x, y, h_)
    return s

def merdiven_ust(x, y, w, h, n=5):
    o = rect(x, y, w, h, "#D5D9DE", sw=3)
    for i in range(1, n): o += line(x, y + i * h / n, x + w, y + i * h / n, sw=3)
    return o

def rampa_ust(x, y, w, h):
    return rect(x, y, w, h, "#E9ECEF", sw=3) + ok(x + w / 2, y + h - 12, x + w / 2, y + 14, P["koyu_gri"], 7, 26)

def bariyer(x, y, w, h=34):
    o = rect(x, y, w, h, P["beyaz"], sw=3)
    for i in range(int(w / 40)):
        o += poly([(x + i * 40, y + h), (x + i * 40 + 20, y + h), (x + i * 40 + 40, y), (x + i * 40 + 20, y)], P["kirmizi"], sw=0)
    return o + rect(x, y, w, h, "none", sw=3)

def s_agac(x, y, w, h):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2
    return circle(cx, cy, r, P["yesil"], sw=2.5) + circle(cx - r * 0.28, cy - r * 0.28, r * 0.38, P["cimen"], sw=1.5)

@gorsel
def P07():
    """Okul krokisi: A merdiven, B rampa ama onarım bariyeri, C rampa açık. Servis durağı altta."""
    s = Sahne(1600, 1080)
    kagit(s, 20, 20, 1560, 1040)
    s.ekle(rect(60, 60, 1060, 960, "#E6F1D8", rx=8, sw=4))
    s.ekle(rect(110, 100, 960, 380, "#F2D7A6", sw=6), yazi(590, 310, "Okul binası", 54, kalin=True))
    for xk, hrf in ((260, "A"), (590, "B"), (920, "C")):
        s.ekle(rect(xk - 70, 470, 140, 20, "#8A5A35", sw=2), etiket(xk, 420, f"{hrf} kapısı", 46))
    s.ekle(merdiven_ust(190, 490, 140, 170))
    s.ekle(rampa_ust(520, 490, 140, 230), bariyer(500, 560, 180))
    s.ekle(rampa_ust(850, 490, 140, 230))
    s.ekle(rect(110, 760, 960, 70, "#EAD9B8", rx=35, sw=0))
    for xk in (260, 590, 920): s.ekle(rect(xk - 35, 660 if xk == 260 else 720, 70, 100 if xk == 260 else 40, "#EAD9B8", sw=0))
    s.ekle(rect(110, 880, 380, 110, "#FFFFFF", rx=14, sw=3), yazi(300, 952, "Servis durağı", 46, kalin=True))
    s.ekle(rect(260, 830, 70, 50, "#EAD9B8", sw=0))
    for (x, y) in ((640, 900), (800, 920), (960, 900)): s.ekle(s_agac(x - 50, y - 50, 100, 100))
    lx, ly, lw = 1150, 80, 400
    s.ekle(rect(lx, ly, lw, 560, P["beyaz"], rx=14, sw=3), rect(lx, ly, lw, 80, P["acik_sari"], rx=14, sw=3), yazi(lx + lw / 2, ly + 56, "Lejant", 46, kalin=True))
    s.ekle(merdiven_ust(lx + 25, ly + 115, 100, 90, 4), yazi(lx + 145, ly + 175, "Merdiven", 46, hiza="sol"))
    s.ekle(rampa_ust(lx + 25, ly + 240, 100, 110), yazi(lx + 145, ly + 310, "Rampa", 46, hiza="sol"))
    s.ekle(bariyer(lx + 20, ly + 410, 110), yazi(lx + 145, ly + 422, "Onarım", 46, hiza="sol"), yazi(lx + 145, ly + 478, "var, kapalı", 46, hiza="sol"))
    s.ekle(parca("yusuf_yan_tekerlekli_sandalye", 1360, 1010, yukseklik=330))
    return s

@gorsel
def P08():
    """Ayşe'nin Ece'ye mesajları: bacağı alçıda, dersten geri kalmaktan korkuyor."""
    s = Sahne(1600, 1150)
    arka(s, "ap_salon", 1600, 1150, 0.45)
    s.ekle(parca("ece_on_duz", 330, 1120, yukseklik=640), isim(330, 1095, "Ece"))
    telefon(s, 760, 30, 780, 1090, "Ayşe", [
        (None, "Ece, bacağım kırıldı. Alçıya aldılar.", False),
        (None, "Üç hafta okula gelemeyeceğim.", False),
        (None, "Derslerden geri kalacağım diye çok korkuyorum.", False),
        (None, "Çok geçmiş olsun Ayşe!", True)])
    return s

@gorsel
def P09():
    """Ece'nin tablosu: 3. satırdaki davranış yanlış."""
    s = Sahne(1600, 960)
    baslik_serit(s, 40, 20, 1520, "Kime nasıl yardım ederiz?", P["mor"], boy=50, h=84)
    tablo(s, 40, 130, [90, 500, 930], [["", "Kime?", "Nasıl yardım ederiz?"],
          ["1", "Görme engelli komşumuza", "Yolu tarif ederken “iki adım sağında” gibi açık sözler kullanırız."],
          ["2", "İşitme engelli arkadaşımıza", "Yüzümüzü ona dönüp yavaş ve açık konuşuruz."],
          ["3", "Tekerlekli sandalyeli Yusuf’a", "Bisikletlerimizi rampanın önüne park ederiz."],
          ["4", "Yaşlı komşumuza", "Ağır poşetlerini taşımayı teklif ederiz."]], rh=180, bas_h=100, boy=46, bas=P["lacivert"], hizalar=["middle", "middle", "sol"])
    return s

@gorsel
def P10():
    """Kerem'in günlüğü: Ayşe takımlara seçilmedi; Kerem geçen yıl aynısını yaşamıştı."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EFE6D6", sw=0))
    s.ekle(rect(70, 30, 1180, 940, "#FFFDF6", rx=10, sw=3), rect(70, 30, 1180, 110, "#CFE0F2", rx=10, sw=3))
    s.ekle(yazi(660, 104, "Kerem’in Günlüğü · 12 Ekim, Salı", 48, P["lacivert"], kalin=True))
    for i in range(8): s.ekle(line(100, 230 + i * 92, 1220, 230 + i * 92, sw=2, color="#A9C4E2"))
    s.ekle(line(170, 140, 170, 970, sw=3, color="#E59A9A"))
    metin = ["Bugün beden eğitiminde takım seçtik.", "Ayşe’yi kimse seçmedi, en sona kaldı.", "Ayşe yere baktı, hiç konuşmadı.",
             "Geçen yıl ben de en sona kalmıştım.", "O gün kendimi çok kötü hissetmiştim.", "Yarın takımları ben seçeceğim.", "İlk olarak Ayşe’yi seçeceğim."]
    for i, l in enumerate(metin): s.ekle(yazi(195, 218 + i * 92, l, 48, "#2A3B66", hiza="sol"))
    s.ekle(parca("kerem_on_duz", 1430, 980, yukseklik=560), isim(1430, 955, "Kerem"))
    s.ekle(parca("futbol_topu", 1430, 330, yukseklik=150))
    return s

def kart(s, x, y, w, h, baslik, renk, ic):
    s.ekle(rect(x + 8, y + 10, w, h, "#CCCCCC", rx=18, sw=0), rect(x, y, w, h, P["beyaz"], rx=18, sw=3), rect(x, y, w, 80, renk, rx=18, sw=3), rect(x + 2, y + 60, w - 4, 20, renk, sw=0))
    s.ekle(yazi(x + w / 2, y + 58, baslik, 46, P["beyaz"], kalin=True))
    s.ekle(*ic)

@gorsel
def P11():
    """Üç kişi (1 görme engelli dede, 2 tekerlekli sandalyeli Yusuf, 3 Türkçe bilmeyen turist) ve üç düzenleme (a rampa, b resimli yön levhası, c kılavuz yüzey)."""
    s = Sahne(1600, 1180)
    xs = [30, 560, 1090]; w = 480
    kart(s, xs[0], 20, w, 520, "1. Hasan Dede", P["lacivert"], [parca("dede_beyaz_baston", xs[0] + 240, 520, yukseklik=410), etiket(xs[0] + 240, 470, "Görme engelli", 46)])
    kart(s, xs[1], 20, w, 520, "2. Yusuf", P["lacivert"], [parca("yusuf_yan_tekerlekli_sandalye", xs[1] + 240, 520, yukseklik=400)])
    kart(s, xs[2], 20, w, 520, "3. Turist", P["lacivert"], [parca("baba_yan_duz", xs[2] + 110, 520, yukseklik=400), parca("bavul_seti", xs[2] + 330, 520, yukseklik=170),
         balon_yazi(xs[2] + 170, 110, 290, 160, xs[2] + 130, 300, "Museum? Where?", 44)])
    s.ekle(rect(30, 570, 1540, 6, P["gri"], sw=0))
    kart(s, xs[0], 610, w, 550, "a) Rampa", P["koyu_turuncu"], [rect(xs[0] + 20, 700, w - 40, 440, "#F6EEDF", sw=0), rect(xs[0] + 300, 760, 160, 260, P["kahve"], sw=3),
         merdiven(xs[0] + 300, 1130, 3, 0, 0) if False else "", rect(xs[0] + 280, 1020, 200, 30, "#C9CDD2", sw=2.5), rampa_kod(xs[0] + 40, 1130, 260, 90), rect(xs[0] + 280, 1040, 200, 90, "#C9CDD2", sw=2.5)])
    # b) resimli yön levhası
    lv = [rect(xs[1] + 20, 700, w - 40, 440, "#E7F1E0", sw=0), rect(xs[1] + 230, 880, 20, 260, P["gri"], sw=2)]
    lv += [rect(xs[1] + 60, 740, 360, 120, P["lacivert"], rx=12, sw=3), ok(xs[1] + 280, 800, xs[1] + 400, 800, P["beyaz"], 12, 34)]
    lv += [poly([(xs[1] + 90, 790), (xs[1] + 170, 755), (xs[1] + 250, 790)], P["beyaz"], sw=0)] + [rect(xs[1] + 100 + i * 34, 795, 16, 45, P["beyaz"], sw=0) for i in range(5)]
    lv += [rect(xs[1] + 60, 900, 360, 120, P["koyu_yesil"], rx=12, sw=3), ok(xs[1] + 180, 960, xs[1] + 80, 960, P["beyaz"], 12, 34), levha(xs[1] + 320, 960, 45, ikon_yasli, P["koyu_yesil"])]
    lv[-1] = ""
    lv += [circle(xs[1] + 310, 960, 36, P["beyaz"], sw=0), line(xs[1] + 310, 935, xs[1] + 310, 985, sw=8, color=P["koyu_yesil"]), line(xs[1] + 285, 960, xs[1] + 335, 960, sw=8, color=P["koyu_yesil"])]
    kart(s, xs[1], 610, w, 550, "b) Resimli levha", P["koyu_turuncu"], lv)
    kart(s, xs[2], 610, w, 550, "c) Kılavuz yüzey", P["koyu_turuncu"], [rect(xs[2] + 20, 700, w - 40, 440, "#E3DED4", sw=0), kilavuz(xs[2] + 20, 860, w - 40, 112),
         kilavuz(xs[2] + 184, 700, 112, 160)])
    return s

@gorsel
def P12():
    """Okulda yapılan düzenlemeler: görme engelliler için olanlar yapılmamış."""
    s = Sahne(1600, 1080)
    baslik_serit(s, 40, 20, 1520, "Okulumuzda kimler için ne yapıldı?", P["koyu_yesil"], boy=50, h=84)
    x0, y0 = 40, 130; ws = [470, 700, 350]; rh = 140
    for j, (w, t) in enumerate(zip(ws, ["Kimler için?", "Düzenleme", "Yapıldı mı?"])):
        xx = x0 + sum(ws[:j]); s.ekle(rect(xx, y0, w, 100, P["lacivert"], sw=3), yazi(xx + w / 2, y0 + 66, t, 46, P["beyaz"], kalin=True))
    gruplar = [("Tekerlekli sandalye kullananlar", [("Girişe rampa", "v"), ("Geniş sınıf kapısı", "v")]),
               ("Görme engelliler", [("Koridora kılavuz yüzey", "x"), ("Kabartma yazılı kapı tabelası", "x")]),
               ("Boyu kısa öğrenciler", [("Alçak lavabo", "v"), ("Basamaklı tabure", "v")])]
    y = y0 + 100
    for gi, (g, sat) in enumerate(gruplar):
        dol = "#F4F7FB" if gi % 2 == 0 else P["beyaz"]
        s.ekle(kutu_yazi(x0, y, ws[0], rh * 2, g, 46, dolgu=dol, kalin=True, rx=0))
        for k_, (d, v) in enumerate(sat):
            yy = y + k_ * rh
            s.ekle(kutu_yazi(x0 + ws[0], yy, ws[1], rh, d, 46, dolgu=dol, rx=0), rect(x0 + ws[0] + ws[1], yy, ws[2], rh, dol, sw=3))
            cx = x0 + ws[0] + ws[1] + ws[2] / 2
            s.ekle(tik(cx, yy + rh / 2, 0.8) if v == "v" else carpi(cx, yy + rh / 2, 0.8))
        y += rh * 2
    return s

@gorsel
def P13():
    """Kütüphane rafı: en üstte masal kitapları, en altta sözlükler; yanında 1. sınıf öğrencisi ve Yusuf."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#F6EEDF", sw=0), rect(0, 960, 1600, 120, "#D9B98C", sw=0))
    x0, w = 120, 760; ust = [80, 300, 520, 740]; rh = 210
    s.ekle(rect(x0 - 30, 50, w + 60, 920, P["kahve"], rx=8, sw=3))
    adlar = ["Masal kitapları", "Ansiklopediler", "Dergiler", "Sözlükler"]
    renk = [P["kirmizi"], P["sari"], P["mavi"], P["yesil"], P["mor"], P["turuncu"]]
    for i, y in enumerate(ust):
        s.ekle(rect(x0, y, w, rh - 20, "#7A4E2E", sw=2))
        n = 20 if i != 2 else 12
        for k_ in range(n):
            bw = (w - 20) / n
            hh = 150 if i != 2 else 110
            s.ekle(rect(x0 + 10 + k_ * bw, y + rh - 20 - hh, bw - 4, hh, renk[(k_ + i) % 6], sw=1.5))
        s.ekle(rect(x0 - 30, y + rh - 20, w + 60, 22, P["kahve"], sw=2))
        s.ekle(etiket(x0 + w / 2, y + 40, f"{i+1}. raf: {adlar[i]}", 46, dolgu=P["beyaz"]))
    s.ekle(parca("kerem_yan_yukari", 1000, 975, yukseklik=430, ayna=True), isim(1000, 1040, "1. sınıf öğrencisi"))
    s.ekle(parca("yusuf_yan_tekerlekli_sandalye", 1400, 975, yukseklik=420, ayna=True), isim(1420, 1040, "Yusuf"))
    s.ekle(rect(990, 80, 560, 300, P["beyaz"], rx=16, sw=3), rect(990, 80, 560, 80, P["lacivert"], rx=16, sw=3), rect(992, 140, 556, 20, P["lacivert"], sw=0))
    s.ekle(yazi(1270, 138, "Bu ay ödünç alınan", 44, P["beyaz"], kalin=True))
    for i, (a, n) in enumerate((("Masal kitabı", "86"), ("Ansiklopedi", "9"), ("Sözlük", "5"))):
        s.ekle(yazi(1020, 220 + i * 60, a, 44, hiza="sol"), yazi(1520, 220 + i * 60, n, 44, kalin=True, hiza="sag"))
    return s

@gorsel
def P14():
    """Okul bahçesi: Kerem ve Ece top oynuyor; Yusuf tekerlekli sandalyede kenarda, düşüncesi balonda."""
    s = Sahne(1600, 1000)
    arka(s, "ap_okul_bahce", 1600, 1000, 0.35)
    s.ekle(parca("yusuf_yan_tekerlekli_sandalye", 230, 960, yukseklik=430), isim(230, 975, "Yusuf"))
    s.ekle(dusunce(30, 60, 560, 300, 250, 520, "Ben de oynamak isterdim.", 48))
    s.ekle(parca("kerem_yan_kosan", 820, 960, yukseklik=420), isim(820, 975, "Kerem"))
    s.ekle(parca("top_oyuncak", 1060, 700, yukseklik=110))
    s.ekle(parca("ece_on_ziplayan", 1340, 960, yukseklik=470), isim(1340, 975, "Ece"))
    return s

def agac_yan(x, y, h=420):
    return rect(x - 22, y - h * 0.45, 44, h * 0.45, P["kahve"], sw=3) + circle(x, y - h * 0.65, h * 0.33, P["yesil"], sw=3) + circle(x - 60, y - h * 0.7, h * 0.18, P["cimen"], sw=2)

@gorsel
def P15():
    """Üç olay: 1 Ece'nin uçurtması ağaca takıldı, 2 Kerem'e doğum günü hediyesi, 3 Yusuf'un kulesi topla yıkıldı."""
    s = Sahne(1600, 760)
    W_, H_ = 510, 600
    for i, x in enumerate((20, 545, 1070)):
        if i == 0:
            ic = [rect(0, 0, W_, H_, "#DDEEFA", sw=0), rect(0, H_ - 80, W_, 80, P["cimen"], sw=0), agac_yan(330, H_ - 80, 460),
                  parca("ucurtma", 350, 200, yukseklik=150, capa="merkez"), parca("ece_on_uzgun", 150, H_ - 40, yukseklik=360)]
        elif i == 1:
            ic = [rect(0, 0, W_, H_, "#FBE9D5", sw=0), rect(0, H_ - 80, W_, 80, "#D9B98C", sw=0), parca("balonlar", 400, 280, yukseklik=250),
                  parca("kerem_on_mutlu", 170, H_ - 40, yukseklik=360), parca("hediye_kutusu", 380, H_ - 50, yukseklik=150)]
        else:
            ic = [rect(0, 0, W_, H_, "#EAF2EA", sw=0), rect(0, H_ - 80, W_, 80, "#D9B98C", sw=0), parca("yusuf_on_uzgun", 130, H_ - 40, yukseklik=360),
                  parca("lego", 330, H_ - 45, yukseklik=90), parca("lego", 420, H_ - 45, yukseklik=70, aci=40), parca("top_oyuncak", 270, H_ - 70, yukseklik=80)]
        panel(s, x, 20, W_, H_, ic)
        s.ekle(numara(x + 48, 68, str(i + 1), r=36))
    for i, (x, t) in enumerate(((20, "Uçurtması ağaçta"), (545, "Hediye aldı"), (1070, "Top kuleyi yıktı"))):
        s.ekle(yazi(x + W_ / 2, 690, t, 44, kalin=True))
    return s

@gorsel
def P16():
    """Kuşbakışı kaldırım krokisi: kılavuz yüzey evden fırına. K bisiklet ve M araba yüzeyin üstünde; L bank ve N ağaç yanında."""
    s = Sahne(1600, 1000)
    kagit(s, 20, 20, 1560, 960)
    s.ekle(rect(60, 60, 1480, 200, "#F2D7A6", sw=3), rect(60, 60, 420, 200, "#E9A27A", sw=3), yazi(270, 175, "Dedenin evi", 46, kalin=True),
           rect(1160, 60, 380, 200, "#F7D08A", sw=3), yazi(1350, 175, "Fırın", 46, kalin=True))
    s.ekle(rect(60, 260, 1480, 420, "#E3DED4", sw=3), rect(60, 680, 1480, 220, "#9AA3AD", sw=3))
    for i in range(80, 1540, 240): s.ekle(rect(i, 780, 130, 16, P["beyaz"], sw=0))
    s.ekle(kilavuz(240, 260, 60, 220), kilavuz(240, 420, 1060, 60), kilavuz(1240, 260, 60, 160))
    # K bisiklet (üstten) yüzeyde
    bx = 520; s.ekle(ellipse(bx - 70, 450, 50, 12, "#2B2F36", sw=2), ellipse(bx + 70, 450, 50, 12, "#2B2F36", sw=2), line(bx - 70, 450, bx + 70, 450, sw=8, color=P["kirmizi"]), line(bx + 40, 420, bx + 40, 480, sw=8))
    # L bank yüzeyin üstünde değil, yanında
    s.ekle(rect(660, 300, 220, 60, P["kahve"], rx=6, sw=3))
    # M araba yüzeyin üstünde
    s.ekle(rect(930, 380, 260, 140, P["mavi"], rx=40, sw=3), rect(990, 395, 70, 110, P["acik_mavi"], rx=12, sw=2), rect(1100, 395, 50, 110, P["acik_mavi"], rx=12, sw=2))
    # N ağaç yanda
    s.ekle(circle(1400, 580, 70, P["yesil"], sw=3), circle(1380, 560, 28, P["cimen"], sw=2))
    for (x, y, h_) in ((520, 450, "K"), (770, 330, "L"), (1060, 450, "M"), (1400, 580, "N")):
        s.ekle(harf(x, y, h_, r=40, boy=50))
    s.ekle(rect(80, 560, 440, 100, P["beyaz"], rx=12, sw=3), kilavuz(100, 590, 90, 40), yazi(210, 627, "Kılavuz yüzey", 46, hiza="sol"))
    return s

@gorsel
def P17():
    """Panoda karışık dört kart (P, R, S, T); doğru sıra R-T-P-S."""
    s = Sahne(1600, 1000)
    arka(s, "ap_sinif", 1600, 1000, 0.5)
    pano(s, 40, 40, 1520, 600)
    kartlar = [("P", "Yanına gidip kendimi tanıtırım.", "#FFF4B8", -2), ("R", "Yalnız oturduğunu fark ederim.", "#CFE8FF", 2),
               ("S", "Teneffüste onu oyuna çağırırım.", "#FFD9D2", -1), ("T", "Yalnız olmak nasıl bir duygu, düşünürüm.", "#DDF2CF", 2)]
    for i, (h_, m, r_, a) in enumerate(kartlar):
        x = 70 + i * 375
        g = rect(x, 80, 340, 520, r_, rx=8, sw=2.5) + circle(x + 170, 98, 13, P["kirmizi"], sw=2) + circle(x + 170, 175, 46, P["lacivert"], sw=0) + yazi(x + 170, 194, h_, 54, P["beyaz"], kalin=True) + blok(x + 170, 300, 300, m, 46)
        s.ekle(f'<g transform="rotate({a} {x+170} 340)">{g}</g>')
    s.ekle(parca("ece_on_gosteren", 300, 990, yukseklik=330), isim(300, 965, "Ece"))
    s.ekle(parca("ayse_on_duz", 1250, 990, yukseklik=320), isim(1250, 965, "Ayşe"))
    return s

def kulaklik(cx, cy, r):
    return (f'<path d="M{f(cx-r)},{f(cy+r*0.2)} A{f(r)},{f(r)} 0 0 1 {f(cx+r)},{f(cy+r*0.2)}" fill="none" stroke="{K}" stroke-width="{f(r*0.18)}"/>' +
            rect(cx - r * 1.15, cy, r * 0.45, r * 0.7, P["kirmizi"], rx=8, sw=2.5) + rect(cx + r * 0.7, cy, r * 0.45, r * 0.7, P["kirmizi"], rx=8, sw=2.5))

@gorsel
def P18():
    """Kütüphane afişi (sesli, kabartma, büyük harfli, resimli kitaplar) + yalnız merdivenli giriş."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#EDE3D2", sw=0), rect(0, 940, 1600, 140, "#C9CDD2", sw=0))
    s.ekle(rect(40, 30, 960, 900, P["beyaz"], rx=18, sw=4), rect(40, 30, 960, 160, P["lacivert"], rx=18, sw=4), rect(44, 150, 952, 40, P["lacivert"], sw=0))
    s.ekle(yazi(520, 100, "Belediye Kütüphanesi", 52, P["beyaz"], kalin=True), yazi(520, 165, "Herkes İçin Kitap", 46, P["acik_sari"], kalin=True))
    satir = [(kulaklik, "Sesli kitaplar (kulaklıkla)"), ("braille", "Kabartma yazılı kitaplar"), ("buyutec", "Büyük harfli kitaplar"), ("kitap_acik", "Resimli kitap köşesi")]
    for i, (ik, t) in enumerate(satir):
        y = 280 + i * 165
        s.ekle(circle(150, y + 20, 62, P["acik_sari"], sw=3))
        if ik == "braille": s.ekle(ikon_braille(150, y + 25, 70, K))
        elif callable(ik): s.ekle(ik(150, y + 10, 45))
        else: s.ekle(parca(ik, 150, y + 20, yukseklik=80, capa="merkez"))
        s.ekle(yazi(240, y + 38, t, 48, hiza="sol"))
    # giriş: yalnız merdiven
    s.ekle(rect(1060, 180, 340, 760, "#D6C2A3", sw=3), rect(1180, 420, 180, 330, P["kahve"], sw=3))
    s.ekle(merdiven(1020, 940, 4, 40, 48))
    s.ekle(parca("yusuf_yan_tekerlekli_sandalye", 1455, 1040, yukseklik=330, ayna=True), isim(1455, 1040, "Yusuf"))
    return s

@gorsel
def P19():
    """Engelli bireye yardım: Kerem'in sözü onun duygularını göz ardı ediyor."""
    s = Sahne(1600, 1200)
    arka(s, "ap_sinif", 1600, 1200, 0.55)
    veri = [("ece_on_duz", "Ece", "Yardımdan önce isteyip istemediğini sorarız."),
            ("kerem_on_duz", "Kerem", "Onun bütün işlerini biz yaparız."),
            ("ayse_on_duz", "Ayşe", "Kendi yapabildiği işlere fırsat veririz."),
            ("yusuf_on_duz", "Yusuf", "Yanındakine değil, doğrudan ona konuşuruz.")]
    for i, (pa, ad, m) in enumerate(veri):
        kx = 110 + (i % 2) * 800; cy = 560 + (i // 2) * 590
        s.ekle(parca(pa, kx, cy, yukseklik=420), isim(kx, cy + 2, ad))
        s.ekle(balon_yazi(kx + 115, cy - 525, 565, 245, kx + 55, cy - 360, m, 46))
    return s

@gorsel
def P20():
    return mpl_bar("P20", "Kaldırımlarda gördüğümüz sorunlar",
                   ["Kaldırıma park\nedilmiş araç", "Kılavuz yüzeyde\nbırakılmış eşya", "Rampası olmayan\nkaldırım", "Kırık kaldırım\ntaşı"],
                   [12, 8, 6, 4], "Kaç kez gördük?", "", 14, adim=2, yatay=True, figsize=(8, 5.4))

BRAILLE = {"A": (1,), "D": (1, 4, 5), "E": (1, 5), "İ": (2, 4), "K": (1, 3), "L": (1, 2, 3), "M": (1, 3, 4), "S": (2, 3, 4)}
def braille_hucre(x, y, noktalar, r=16, ara=48, renk=None):
    o = ""
    for n in range(1, 7):
        cx = x + (0 if n <= 3 else ara); cy = y + ((n - 1) % 3) * ara
        o += circle(cx, cy, r, (renk or K) if n in noktalar else P["beyaz"], sw=2.5)
    return o

@gorsel
def P21():
    """Kabartma (Braille) alfabesi anahtarı + 'KALE' yazılı kart."""
    s = Sahne(1600, 1080)
    s.ekle(rect(30, 30, 1540, 560, P["beyaz"], rx=18, sw=3), rect(30, 30, 1540, 90, P["lacivert"], rx=18, sw=3), rect(32, 100, 1536, 20, P["lacivert"], sw=0))
    s.ekle(yazi(800, 92, "Kabartma alfabesinden bir bölüm", 48, P["beyaz"], kalin=True))
    for i, h_ in enumerate(["A", "D", "E", "İ", "K", "L", "M", "S"]):
        x = 110 + (i % 4) * 380; y = 170 + (i // 4) * 215
        s.ekle(rect(x - 40, y - 35, 300, 190, "#F4F7FB", rx=14, sw=2.5), braille_hucre(x, y, BRAILLE[h_]))
        s.ekle(yazi(x + 170, y + 80, h_, 72, P["kirmizi"], kalin=True))
    s.ekle(rect(60, 640, 1060, 400, "#FFF4D6", rx=14, sw=3), yazi(590, 710, "Ece’nin Deniz’e hazırladığı kart", 46, kalin=True))
    for i, h_ in enumerate("KALE"):
        s.ekle(braille_hucre(170 + i * 240, 800, BRAILLE[h_], r=24, ara=70))
    s.ekle(parca("ece_on_gosteren", 1360, 1060, yukseklik=440, ayna=True), isim(1360, 1040, "Ece"))
    return s

@gorsel
def P22():
    """Ece'nin afişi: 2. madde ('şurada, orada' diye tarif) görme engelli birine uygun değil."""
    s = Sahne(1600, 1050)
    arka(s, "ap_sinif", 1600, 1050, 0.55)
    s.ekle(rect(330, 30, 1240, 990, P["beyaz"], rx=18, sw=4), rect(330, 30, 1240, 170, P["mor"], rx=18, sw=4), rect(334, 160, 1232, 40, P["mor"], sw=0))
    s.ekle(yazi(950, 100, "Görme engelli arkadaşımıza", 50, P["beyaz"], kalin=True), yazi(950, 165, "nasıl yardım ederiz?", 50, P["beyaz"], kalin=True))
    maddeler = ["Yanına gelince adımı söylerim.", "Yolu “şurada, orada” diye tarif ederim.", "Kolumu tutması için ona uzatırım.", "Yanından ayrılırken haber veririm."]
    for i, m in enumerate(maddeler):
        y = 250 + i * 190
        s.ekle(numara(410, y + 60, str(i + 1), r=42), blok(480, y + 50, 1040, m, 48, hiza="sol"))
        if i < 3: s.ekle(line(380, y + 160, 1530, y + 160, sw=2, color=P["acik_gri"]))
    s.ekle(parca("ece_on_gosteren", 170, 1030, yukseklik=520), isim(170, 1010, "Ece"))
    return s

@gorsel
def P23():
    """Komşu kartları: Fatma Nine (82, dizleri ağrıyor, 4. kat, asansör yok), Hasan Dede, Selma Hanım."""
    s = Sahne(1600, 940)
    veri = [("Fatma Nine", "nine_on_duz", ["82 yaşında", "Dizleri ağrıyor", "4. katta oturuyor", "Apartmanda asansör yok"], P["mor"]),
            ("Hasan Dede", "dede_beyaz_baston", ["70 yaşında", "Görme engelli", "Radyo dinlemeyi sever", "Her sabah fırına gider"], P["lacivert"]),
            ("Selma Hanım", "anne_on_duz", ["35 yaşında", "Bebeği 2 aylık", "Evden çalışıyor", "Öğlen biraz uyuyor"], P["koyu_yesil"])]
    for i, (ad, pa, mad, r_) in enumerate(veri):
        x = 25 + i * 525; w = 500
        kart(s, x, 20, w, 900, ad, r_, [rect(x + 20, 100, w - 40, 330, "#F4F7FB", sw=0), parca(pa, x + w / 2, 430, yukseklik=320)])
        y = 500
        for m in mad:
            ls = sar(m, w - 80, 44)
            s.ekle(circle(x + 36, y - 14, 9, r_, sw=0))
            for l in ls:
                s.ekle(yazi(x + 58, y, l, 44, hiza="sol")); y += 54
            y += 22
    return s

@gorsel
def P24():
    """Teneffüste sınıf: Ayşe (yeni) yalnız oturuyor, düşüncesi balonda; diğerleri kendi aralarında."""
    s = Sahne(1600, 1000)
    arka(s, "ap_sinif", 1600, 1000, 0.45)
    s.ekle(rect(30, 40, 560, 230, P["koyu_yesil"], rx=6, sw=6, extra=f'style="stroke:{P["kahve"]}"'), yazi(310, 140, "Hoş geldin", 52, P["beyaz"], kalin=True), yazi(310, 210, "Ayşe!", 52, P["beyaz"], kalin=True))
    s.ekle(parca("ayse_yan_oturan", 330, 980, yukseklik=430), isim(300, 975, "Ayşe"))
    s.ekle(dusunce(420, 300, 520, 260, 380, 560, "Kimseyi tanımıyorum.", 48))
    s.ekle(parca("ece_yan_duz", 1080, 980, yukseklik=470), isim(1080, 975, "Ece"))
    s.ekle(parca("kerem_on_duz", 1290, 980, yukseklik=470), isim(1290, 975, "Kerem"))
    s.ekle(parca("yusuf_yan_duz", 1490, 980, yukseklik=470, ayna=True), isim(1490, 975, "Yusuf"))
    return s

def park_panel(sonra):
    W_, H_ = 770, 760
    o = [rect(0, 0, W_, H_, "#DDEEFA", sw=0), rect(0, 300, W_, H_ - 300, P["cimen"], sw=0)]
    o += [rect(0, 250, W_, 50, "#8E7A5E", sw=0)] + [rect(20 + i * 50, 200, 14, 100, "#8E7A5E", sw=0) for i in range(16)]
    o += [rect(270, 230, 230, 70, P["cimen"], sw=0), rect(250, 180, 20, 120, P["kahve"], sw=2), rect(500, 180, 20, 120, P["kahve"], sw=2)]
    o += [rect(280, 300, 210, 100, "#C9CDD2", sw=2.5)] + [line(280, 300 + i * 25, 490, 300 + i * 25, sw=2.5) for i in range(1, 4)]
    o += [rect(600, 470, 30, 130, P["gri"], sw=2.5), rect(580, 460, 70, 24, P["gri"], sw=2.5)]
    o += [rect(70, 420, 16, 170, P["kahve"], sw=2), rect(240, 420, 16, 170, P["kahve"], sw=2), rect(60, 410, 206, 18, P["kahve"], sw=2), line(140, 428, 140, 520, sw=3), line(190, 428, 190, 520, sw=3), rect(125, 520, 80, 16, P["kirmizi"], sw=2)]
    if sonra:
        o += [poly([(490, 300), (490, 400), (720, 400)], "#B9C0C8", sw=2.5)]
        o += [rect(690, 540, 24, 60, P["gri"], sw=2.5), rect(675, 532, 54, 18, P["gri"], sw=2.5)]
        o += [kilavuz(360, 400, 56, 360)]
    return o

@gorsel
def P25():
    """Park önce/sonra: sonrasında rampa, alçak çeşme, kılavuz yüzey eklenmiş; salıncak, merdiven ve çeşme duruyor."""
    s = Sahne(1600, 900)
    W_, H_ = 770, 760
    for i, (x, b) in enumerate(((20, "Önce"), (810, "Sonra"))):
        panel(s, x, 120, W_, H_, park_panel(i == 1))
        s.ekle(rect(x, 20, W_, 86, [P["koyu_gri"], P["koyu_yesil"]][i], rx=14, sw=0), yazi(x + W_ / 2, 80, b, 52, P["beyaz"], kalin=True))
    for x in (20, 810):
        s.ekle(line(x + 385, 120 + 150, x + 385, 120 + 300, sw=3), etiket(x + 385, 120 + 120, "Merdiven", 44), etiket(x + (615 if x == 20 else 560), 120 + 650, "Çeşme", 44), etiket(x + 160, 120 + 650, "Salıncak", 44))
    s.ekle(line(810 + 640, 120 + 150, 810 + 640, 120 + 360, sw=3), etiket(810 + 640, 120 + 120, "Rampa", 44))
    s.ekle(line(810 + 702, 120 + 600, 810 + 702, 120 + 700, sw=3), etiket(810 + 600, 120 + 725, "Alçak çeşme", 44))
    s.ekle(etiket(810 + 245, 120 + 725, "Kılavuz yüzey", 44))
    return s

@gorsel
def P26():
    """Aile grubu: nine telefondaki yazıların küçük olduğunu, okuyamadığını yazıyor."""
    s = Sahne(1600, 1150)
    arka(s, "ap_salon", 1600, 1150, 0.45)
    s.ekle(parca("nine_yan_oturan", 330, 1120, yukseklik=620), isim(300, 1100, "Nine"))
    s.ekle(parca("akilli_telefon", 480, 735, yukseklik=100, capa="merkez"))
    telefon(s, 760, 30, 780, 1090, "Aile grubu", [
        ("Anne", "Akşam size geliyoruz.", False),
        ("Nine", "Torunlarım, telefondaki yazılar çok küçük.", False),
        ("Nine", "Gözlüğümle bile mesajları okuyamıyorum.", False)])
    return s

@gorsel
def P27():
    """Kerem'in çalışma kâğıdı: hepsine D demiş; 2. ifade yanlış olmalıydı."""
    s = Sahne(1600, 1000)
    kagit(s, 20, 20, 1560, 960)
    s.ekle(yazi(60, 110, "Doğru mu, yanlış mı?", 54, P["lacivert"], kalin=True, hiza="sol"), yazi(1540, 110, "Ad: Kerem", 48, "#2A3B66", hiza="sag"))
    x0, y0 = 50, 170; ws = [90, 1080, 165, 165]
    sat = ["Engelli bireyler de oyun oynamak ister.", "Bütün yaşlılar aynı şeylerden hoşlanır.", "Farklı dil konuşan biri de duygularını anlatabilir.", "Herkesin ihtiyaçları farklı olabilir."]
    yy = tablo(s, x0, y0, ws, [["", "İfade", "D", "Y"]] + [[str(i + 1), m, "", ""] for i, m in enumerate(sat)], rh=170, bas_h=96, boy=46, hizalar=["middle", "sol", "middle", "middle"])
    for i in range(4):
        cy = y0 + 96 + i * 170 + 85
        s.ekle(tik(x0 + ws[0] + ws[1] + ws[2] / 2, cy, 0.8, "#2A3B66"))
    return s

@gorsel
def P28():
    """Yusuf'un bir haftası: kaldırımda araç olan günler geç kalmış; hava belirleyici değil."""
    s = Sahne(1600, 1000)
    baslik_serit(s, 40, 20, 1520, "Yusuf’un okul yolu: Bir hafta", P["lacivert"], boy=50, h=84)
    s.ekle(rect(40, 120, 1520, 80, "#FFF4D6", rx=12, sw=3), yazi(800, 175, "Dersler saat 08.30’da başlıyor.", 46, kalin=True))
    tablo(s, 40, 230, [330, 470, 340, 380], [["Gün", "Kaldırımda park etmiş araç", "Hava", "Okula varış"],
          ["Pazartesi", "Var", "Güneşli", "08.40"], ["Salı", "Yok", "Yağmurlu", "08.20"], ["Çarşamba", "Var", "Yağmurlu", "08.45"],
          ["Perşembe", "Yok", "Güneşli", "08.15"], ["Cuma", "Var", "Güneşli", "08.40"]], rh=120, bas_h=130, boy=46)
    return s

@gorsel
def P29():
    """Yusuf'un davetiyesi: Kerem'in fıstık alerjisi için pastada fıstık yok."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#FBE9D5", sw=0))
    s.ekle(rect(250, 40, 1100, 1000, P["beyaz"], rx=24, sw=4), rect(250, 40, 1100, 150, P["koyu_turuncu"], rx=24, sw=4), rect(254, 150, 1092, 40, P["koyu_turuncu"], sw=0))
    s.ekle(yazi(800, 140, "Doğum Günü Davetiyesi", 58, P["beyaz"], kalin=True))
    s.ekle(yazi(300, 270, "Sevgili arkadaşlarım, 9. yaş günüme", 48, hiza="sol"), yazi(300, 330, "sizi de bekliyorum!", 48, hiza="sol"))
    for i, (a, b) in enumerate((("Gün:", "14 Kasım Cumartesi"), ("Saat:", "15.00"), ("Yer:", "Yusuf’un evi"))):
        s.ekle(yazi(300, 430 + i * 70, a, 48, P["koyu_turuncu"], kalin=True, hiza="sol"), yazi(450, 430 + i * 70, b, 48, hiza="sol"))
    s.ekle(rect(290, 650, 1020, 300, "#FFF4B8", rx=14, sw=3), yazi(320, 715, "Not:", 48, P["koyu_turuncu"], kalin=True, hiza="sol"))
    s.ekle(yazi(320, 785, "Kerem, pastada fıstık olmayacak,", 48, hiza="sol"), yazi(320, 845, "rahatça yiyebilirsin!", 48, hiza="sol"))
    s.ekle(yazi(320, 915, "Ece ve Ayşe, oyunlarınızı getirin.", 48, hiza="sol"))
    s.ekle(yazi(1310, 1010, "Yusuf", 50, P["mavi"], kalin=True, hiza="sag", italik=True))
    s.ekle(parca("balonlar", 125, 600, yukseklik=400), parca("hediye_kutusu", 1475, 1040, yukseklik=200), parca("kek", 1475, 780, yukseklik=180))
    return s

def insan_ikon(cx, cy, r, renk):
    return circle(cx, cy - r * 0.55, r * 0.45, renk, sw=2.5) + path(f"M{f(cx-r*0.85)},{f(cy+r*1.1)} Q{f(cx-r*0.85)},{f(cy+0.05*r)} {f(cx)},{f(cy+0.05*r)} Q{f(cx+r*0.85)},{f(cy+0.05*r)} {f(cx+r*0.85)},{f(cy+r*1.1)} Z", renk, sw=2.5)

@gorsel
def P30():
    """Resimli grafik: yaşlı komşuların yardım istediği işler; 1 simge = 2 komşu. Telefon: 3 simge."""
    s = Sahne(1600, 1080)
    baslik_serit(s, 30, 20, 1540, "Yaşlı komşularımız hangi işte yardım istiyor?", P["mor"], boy=48, h=84)
    satir = [("Alışverişi taşımak", 5), ("Telefon kullanmak", 3), ("İlaç saatini hatırlamak", 2), ("Sohbet etmek", 4)]
    for i, (a, n) in enumerate(satir):
        y = 130 + i * 190
        s.ekle(rect(30, y, 1540, 170, "#F4F7FB" if i % 2 == 0 else P["beyaz"], sw=3), line(690, y, 690, y + 170, sw=3))
        s.ekle(blok(60, y + 75, 620, a, 46, hiza="sol") if len(a) <= 22 else blok(60, y + 70, 600, a, 46, hiza="sol"))
        for j in range(n): s.ekle(insan_ikon(780 + j * 165, y + 70, 52, P["turuncu"]))
    s.ekle(rect(30, 920, 1540, 130, "#FFF4D6", rx=14, sw=3), insan_ikon(170, 970, 42, P["turuncu"]), yazi(260, 1005, "= 2 komşu", 52, kalin=True, hiza="sol"))
    return s

@gorsel
def P31():
    """Gezi yerleri tablosu: yalnız Bilim Müzesi'nde rampa, asansör ve düz yol var."""
    s = Sahne(1600, 960)
    baslik_serit(s, 40, 20, 1520, "4-A Sınıfı Gezi Yeri Seçimi", P["koyu_yesil"], boy=50, h=84)
    ws = [400, 330, 380, 410]
    satirlar = [["Gezi yeri", "Girişte rampa", "Katlar arası asansör", "Yürüme yolu"],
                ["Bilim Müzesi", "", "", "Düz ve geniş"], ["Tarihî Kale", "", "", "Taş merdivenli"], ["Orman Parkı", "", "", "Dik toprak yokuş"]]
    tablo(s, 40, 130, ws, satirlar, rh=170, bas_h=140, boy=46)
    durum = [("v", "v"), ("x", "x"), ("x", "x")]
    for i, (a, b) in enumerate(durum):
        cy = 130 + 140 + i * 170 + 85
        for j, v in enumerate((a, b)):
            cx = 40 + sum(ws[:j + 1]) + ws[j + 1] / 2
            s.ekle(tik(cx, cy, 0.8) if v == "v" else carpi(cx, cy, 0.8))
    s.ekle(etiket(800, 870, "Sınıfta tekerlekli sandalye kullanan bir öğrenci var.", 44, dolgu=P["acik_sari"]))
    return s

@gorsel
def P32():
    """Okul gazetesi haberi: Farkındalık Günü."""
    s = Sahne(1600, 1080)
    s.ekle(rect(30, 20, 1540, 1040, "#FBFAF5", rx=6, sw=3), rect(30, 20, 1540, 110, P["koyu_gri"], rx=6, sw=3))
    s.ekle(yazi(70, 95, "Okulumuzun Sesi", 54, P["beyaz"], kalin=True, hiza="sol"), yazi(1530, 95, "Kasım 2026", 46, P["beyaz"], hiza="sag"))
    s.ekle(yazi(800, 215, "4. Sınıflardan Farkındalık Günü", 60, P["kirmizi"], kalin=True), line(60, 250, 1540, 250, sw=3))
    metin = ["Dün 4. sınıflar farklı bir gün yaşadı.", "Öğrenciler gözleri bağlı olarak", "sınıfta yürüdü. Kulaklık takarak ders", "dinledi. Tek elle ayakkabı bağlamaya", "çalıştı. Etkinlik sonunda Ece şöyle", "dedi: “Bazı işler ne kadar zormuş!", "Şimdi daha iyi anlıyorum.”"]
    for i, l in enumerate(metin): s.ekle(yazi(70, 330 + i * 64, l, 48, hiza="sol"))
    s.ekle(cerceve_foto(1040, 300, 480, 470, parca("ece_yan_egilmis", 1200, 760, yukseklik=400) + parca("kerem_on_duz", 1420, 760, yukseklik=400)))
    s.ekle(blok(1280, 840, 500, "Tek elle ayakkabı bağlama", 44))
    s.ekle(line(60, 790, 1000, 790, sw=2, color=P["gri"]), yazi(70, 870, "Etkinliği öğretmenimiz Selin Hanım", 46, P["koyu_gri"], hiza="sol"), yazi(70, 930, "hazırladı.", 46, P["koyu_gri"], hiza="sol"))
    return s

@gorsel
def P33():
    """Market kasası: nine paralarını yavaş sayıyor; arkadaki adam 'Çabuk olun!' diyor; Kerem annesiyle sırada."""
    s = Sahne(1600, 1000)
    arka(s, "ap_market", 1600, 1000, 0.45)
    s.ekle(rect(1230, 640, 370, 360, "#C9A57A", sw=3), rect(1210, 620, 410, 30, "#A8835A", sw=3))
    s.ekle(parca("market_kasasi", 1450, 625, yukseklik=200))
    for i in range(5): s.ekle(circle(1260 + i * 30, 610, 14, P["sari"], sw=2))
    s.ekle(parca("esnaf_yan_duz", 1520, 980, yukseklik=560, ayna=True) if False else "")
    s.ekle(parca("nine_yan_duz", 1110, 980, yukseklik=560), isim(1110, 975, "Nine"))
    s.ekle(parca("kerem_yan_duz", 850, 980, yukseklik=400), isim(850, 975, "Kerem"))
    s.ekle(parca("anne_on_duz", 610, 980, yukseklik=580), isim(610, 975, "Anne"))
    s.ekle(parca("baba_yan_duz", 300, 980, yukseklik=600), isim(300, 975, "Müşteri"))
    s.ekle(balon_yazi(30, 20, 560, 190, 320, 380, "Çabuk olun, acelem var!", 48))
    return s

@gorsel
def P34():
    """Alışveriş merkezinde dört levha: 1 tekerlekli sandalye, 2 yaşlı, 3 işitme (kulak), 4 kabartma yazı."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EEF1F4", sw=0), rect(0, 760, 1600, 240, "#C9CDD2", sw=0))
    for i, ik in enumerate((ikon_sandalye, ikon_yasli, ikon_kulak, ikon_braille)):
        cx = 210 + i * 395
        s.ekle(rect(cx - 150, 340, 300, 420, "#D6DCE3", sw=3), levha(cx, 190, 130, ik), numara(cx, 400, str(i + 1), r=46))
    s.ekle(parca("ece_arka", 620, 990, yukseklik=380), parca("ayse_arka", 990, 990, yukseklik=380))
    return s

# ---------------------------------------------------------------- OYSS görselleri
@gorsel
def P35():
    """Kütüphane girişi yalnız merdivenli; Yusuf kitabını iade etmek istiyor."""
    s = Sahne(1600, 1000)
    sokak_zemin(s, kal_y=760, yol_y=900, H=1000)
    s.ekle(rect(560, 120, 900, 640, "#E9D8BC", sw=3), poly([(530, 120), (1010, 20), (1490, 120)], "#B5654A", sw=3))
    s.ekle(rect(760, 160, 500, 90, P["lacivert"], rx=10, sw=3), yazi(1010, 222, "KÜTÜPHANE", 54, P["beyaz"], kalin=True))
    for x in (610, 1300): s.ekle(rect(x, 300, 110, 150, P["acik_mavi"], sw=3))
    s.ekle(rect(910, 330, 200, 250, P["kahve"], sw=3), circle(1085, 460, 9, P["sari"], sw=1.5))
    for i in range(6): s.ekle(rect(830 + i * 0, 760 - (i + 1) * 30, 360 - i * 0, 30, "#C9CDD2", sw=2.5)) if False else None
    for i in range(6): s.ekle(rect(850 - (5 - i) * 0, 580 + i * 30, 320 + i * 0, 30, "#C9CDD2", sw=2.5))
    s.ekle(parca("yusuf_yan_tekerlekli_sandalye", 450, 900, yukseklik=400), isim(450, 920, "Yusuf"))
    s.ekle(parca("kitap_acik", 520, 640, yukseklik=70, capa="merkez") if False else "")
    s.ekle(balon_yazi(30, 60, 500, 220, 420, 500, "Kitabımı nasıl iade edeceğim?", 48))
    return s

@gorsel
def P36():
    """Kaldırım: Hasan Dede kılavuz yüzeyde; önünde yüzeyin üstüne bırakılmış bisiklet ve saksı; Ece yanında."""
    s = Sahne(1600, 1000)
    sokak_zemin(s)
    s.ekle(ev_cephe(60, 520, 420, 360, "#F2D7A6"), ev_cephe(560, 520, 400, 300, "#E9A27A", kat=2), ev_cephe(1040, 520, 480, 380, "#C9D7F0"))
    s.ekle(kilavuz(0, 610, 1600, 56))
    s.ekle(parca("dede_beyaz_baston", 330, 662, yukseklik=430))
    s.ekle(bisiklet_kod(820, 650, 1.1, P["mavi"]))
    s.ekle(parca("saksi_bitki", 1160, 655, yukseklik=170))
    s.ekle(parca("ece_on_duz", 1400, 760, yukseklik=380), isim(1400, 760, "Ece"))
    return s

@gorsel
def P37():
    """Kerem'in sınıf grubuna mesajı: kolu alçıda, sağ elini kullanamıyor; çantası sorun."""
    s = Sahne(1600, 1150)
    arka(s, "ap_yatak_oda", 1600, 1150, 0.45)
    s.ekle(parca("kerem_on_duz", 330, 1120, yukseklik=620), isim(330, 1095, "Kerem"))
    telefon(s, 760, 30, 780, 1090, "4-A Sınıf Grubu", [
        ("Kerem", "Kolum kırıldı, bir ay alçıda kalacak.", False),
        ("Kerem", "Sağ elimi kullanamıyorum.", False),
        ("Kerem", "Yarın çantamı nasıl taşıyacağım, bilmiyorum.", False)])
    return s

@gorsel
def P38():
    return mpl_bar("P38", "İlk hafta beni en çok ne sevindirdi?", ["Oyuna\nçağrılmak", "Adımın\nhatırlanması", "Okulun\ngezdirilmesi", "Hediye\nalmak"],
                   [10, 7, 5, 3], "Öğrenci sayısı", "", 12, renkler=[P["yesil"], P["mavi"], P["turuncu"], P["mor"]], adim=2)

@gorsel
def P39():
    """Fatma Nine'nin haftası: zorlandığı işler."""
    s = Sahne(1600, 1000)
    baslik_serit(s, 40, 20, 1520, "Fatma Nine’nin bu haftası", P["mor"], boy=50, h=84)
    tablo(s, 40, 130, [300, 620, 600], [["Gün", "Ne yapacak?", "Ne zorluyor?"],
          ["Pazartesi", "Pazardan alışveriş yapacak.", "Poşetler çok ağır."],
          ["Çarşamba", "Otobüsle doktora gidecek.", "Otobüs basamakları yüksek."],
          ["Cuma", "Faturayı telefondan ödeyecek.", "Telefonu iyi kullanamıyor."],
          ["Pazar", "Torunlarını bekleyecek.", "Hiçbir şey zorlamıyor."]], rh=180, bas_h=100, boy=46, hizalar=["middle", "sol", "sol"])
    return s

@gorsel
def P40():
    """Okul bahçesi: Kerem ve Ece Yusuf'un oyuna katılması üzerine konuşuyor."""
    s = Sahne(1600, 1050)
    arka(s, "ap_okul_bahce", 1600, 1050, 0.45)
    s.ekle(parca("kerem_on_duz", 250, 1030, yukseklik=470), isim(250, 1010, "Kerem"))
    s.ekle(parca("yusuf_yan_tekerlekli_sandalye", 800, 1030, yukseklik=430), isim(800, 1010, "Yusuf"))
    s.ekle(parca("futbol_topu", 1080, 1000, yukseklik=110))
    s.ekle(parca("ece_on_gosteren", 1350, 1030, yukseklik=500, ayna=True), isim(1350, 1010, "Ece"))
    s.ekle(balon_yazi(30, 40, 680, 240, 260, 520, "Yusuf top oynayamaz, hakem olsun.", 48))
    s.ekle(balon_yazi(890, 40, 680, 240, 1340, 490, "Ona soralım, oyunu birlikte değiştirelim.", 48))
    return s

def tepsi_dusmus(x, y):
    o = rect(x - 90, y - 16, 180, 16, P["gri"], rx=6, sw=2.5, extra=f'transform="rotate(-12 {x} {y})"')
    o += ellipse(x + 130, y - 10, 50, 16, P["beyaz"], sw=2.5) + ellipse(x - 150, y - 6, 40, 12, P["beyaz"], sw=2.5)
    o += ellipse(x + 40, y - 4, 70, 14, "#F0B96B", sw=0, extra='opacity="0.8"') + circle(x + 210, y - 14, 14, P["kirmizi"], sw=2)
    return o

@gorsel
def P41():
    """Yemekhane: 1 Ayşe'nin tepsisi düştü, iki çocuk gülüyor; 2 Ayşe üzgün; 3 Ece yardım ediyor."""
    s = Sahne(1600, 760)
    W_, H_ = 510, 620
    def zemin(): return [rect(0, 0, W_, H_, "#F6EFE3", sw=0), rect(0, H_ - 120, W_, 120, "#D8CFC0", sw=0), rect(30, 110, W_ - 60, 30, P["ahsap"], sw=2)]
    ic1 = zemin() + [tepsi_dusmus(230, H_ - 40), parca("ayse_yan_egilmis", 130, H_ - 50, yukseklik=330), parca("kerem_on_mutlu", 330, H_ - 70, yukseklik=300), parca("yusuf_on_ziplayan", 440, H_ - 70, yukseklik=300) if False else parca("yusuf_on_mutlu", 440, H_ - 70, yukseklik=300)]
    ic2 = zemin() + [tepsi_dusmus(300, H_ - 40), parca("ayse_on_uzgun", 200, H_ - 50, yukseklik=380)]
    ic3 = zemin() + [tepsi_dusmus(280, H_ - 40), parca("ayse_yan_egilmis", 150, H_ - 50, yukseklik=330), parca("ece_yan_egilmis", 410, H_ - 50, yukseklik=330, ayna=True)]
    for i, (x, ic) in enumerate(((20, ic1), (545, ic2), (1070, ic3))):
        panel(s, x, 20, W_, H_, ic); s.ekle(numara(x + 48, 68, str(i + 1), r=36))
    for x, t in ((20, "Tepsi düştü"), (545, "Ayşe"), (1070, "Ece geldi")):
        s.ekle(yazi(x + W_ / 2, 710, t, 46, kalin=True))
    return s

def kesik_yol(pts, renk=None, k=8):
    d = "M" + " L".join(f"{f(a)},{f(b)}" for a, b in pts)
    return f'<path d="{d}" fill="none" stroke="{renk or P["kirmizi"]}" stroke-width="{k}" stroke-dasharray="20 14" stroke-linecap="round" stroke-linejoin="round"/>'

def sinif_plan(s, x, y, w, h, genis, baslik, renk):
    s.ekle(rect(x, y, w, 80, renk, rx=14, sw=0), yazi(x + w / 2, y + 58, baslik, 48, P["beyaz"], kalin=True))
    y += 100
    s.ekle(rect(x, y, w, h, ZEMIN_ODA, sw=10, extra=f'style="stroke:{DUVAR}"'), rect(x + 200, y + 8, w - 400, 30, P["koyu_yesil"], sw=2))
    s.ekle(rect(x + w - 10, y + h - 160, 20, 120, ZEMIN_ODA, sw=0))
    if genis:
        cols = [x + 30, x + 180, x + 440, x + 590]
    else:
        cols = [x + 40, x + 195, x + 350, x + 505]
    for c in cols:
        for r_ in range(3):
            s.ekle(rect(c, y + 120 + r_ * 150, 140, 60, P["ahsap"], rx=4, sw=2.5))
    if genis:
        s.ekle(kesik_yol([(x + w - 30, y + h - 100), (x + w / 2, y + h - 100), (x + w / 2, y + 70)], P["kirmizi"], 9), ok(x + w / 2, y + 110, x + w / 2, y + 55, P["kirmizi"], 9, 34))
    else:
        s.ekle(kesik_yol([(x + w - 30, y + h - 100), (x + 330, y + h - 100), (x + 330, y + 440)], P["kirmizi"], 9), carpi(x + 330, y + 420, 0.6))
    s.ekle(circle(x + w - 60, y + h - 100, 30, P["mavi"], sw=3))

@gorsel
def P42():
    """İki sınıf düzeni: 1. düzende sıralar sık, Yusuf'un yolu kapalı; 2. düzende ortada geniş koridor."""
    s = Sahne(1600, 1000)
    sinif_plan(s, 20, 20, 760, 660, False, "1. düzen", P["koyu_gri"])
    sinif_plan(s, 820, 20, 760, 660, True, "2. düzen", P["koyu_yesil"])
    s.ekle(rect(20, 820, 1560, 160, P["beyaz"], rx=14, sw=3))
    s.ekle(rect(50, 870, 120, 50, P["ahsap"], rx=4, sw=2.5), yazi(185, 912, "Sıra", 46, hiza="sol"))
    s.ekle(circle(380, 895, 30, P["mavi"], sw=3), yazi(425, 912, "Yusuf", 46, hiza="sol"))
    s.ekle(kesik_yol([(620, 895), (720, 895)], P["kirmizi"], 9), yazi(740, 912, "Yusuf’un yolu", 46, hiza="sol"))
    s.ekle(rect(1150, 880, 150, 30, P["koyu_yesil"], sw=2), yazi(1320, 912, "Tahta", 46, hiza="sol"))
    return s

@gorsel
def P43():
    """'Herkes İçin Park' afişi: rampa, gölgeli bank, kabartmalı tabela; dördüncü kutu boş (?)."""
    s = Sahne(1600, 1050)
    s.ekle(rect(20, 20, 1560, 1010, "#FFFDF6", rx=20, sw=4), rect(20, 20, 1560, 140, P["koyu_yesil"], rx=20, sw=4), rect(24, 120, 1552, 40, P["koyu_yesil"], sw=0))
    s.ekle(yazi(800, 110, "Belediyemizden: Herkes İçin Park", 58, P["beyaz"], kalin=True))
    kutular = [(ikon_sandalye, "Girişe rampa", P["mavi"]), (ikon_yasli, "Gölgeli dinlenme bankı", P["mor"]),
               (ikon_braille, "Kabartma yazılı tabela", P["lacivert"]), (None, "?", P["gri"])]
    for i, (ik, t, r_) in enumerate(kutular):
        x = 60 + (i % 2) * 760; y = 200 + (i // 2) * 410
        s.ekle(rect(x, y, 720, 380, P["beyaz"], rx=16, sw=3))
        if ik:
            s.ekle(levha(x + 160, y + 190, 110, ik, r_), blok(x + 470, y + 170, 400, t, 48, kalin=True))
        else:
            s.ekle(rect(x, y, 720, 380, "#F2F2F2", rx=16, sw=3, extra='stroke-dasharray="18 12"'), yazi(x + 360, y + 250, "?", 170, P["kirmizi"], kalin=True))
    return s

@gorsel
def P44():
    """Görme engelli kuzen Deniz'in anlattıkları (annesinin yazıya döktüğü sesli mesaj)."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#E7EEF5", sw=0))
    s.ekle(rect(40, 30, 1120, 1020, "#FFFDF6", rx=12, sw=3), rect(40, 30, 1120, 110, "#CFE0F2", rx=12, sw=3))
    s.ekle(yazi(600, 103, "Deniz’in sesli mesajı (yazıya döküldü)", 46, P["lacivert"], kalin=True))
    satir = ["Sevgili Ece,", "Okula giderken kaldırımdaki sarı yolu", "bastonumla izliyorum. Bazen yolun", "üstüne motosiklet park ediliyor,", "bastonum çarpıyor, yolumu kaybediyorum.",
             "Okulda kitaplarımı kabartma yazıyla", "okuyorum. Teneffüste arkadaşlarım", "bana yol tarif ederken “şurada” diyor,", "neresi olduğunu anlamıyorum.", "Sevgiler, Deniz"]
    for i, l in enumerate(satir): s.ekle(yazi(80, 215 + i * 82, l, 46, "#2A3B66", hiza="sol", kalin=(i in (0, 9))))
    s.ekle(parca("ece_on_duz", 1380, 1050, yukseklik=560), isim(1380, 1030, "Ece"))
    s.ekle(parca("akilli_telefon", 1380, 300, yukseklik=220, capa="merkez"))
    return s
