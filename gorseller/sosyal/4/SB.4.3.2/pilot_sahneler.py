"""SB.4.3.2 pilot görselleri (19.12.2026) — kroki, lejant, harfli noktalar, yön oku; yazılar kodla.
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
KOD = "SB.4.3.2"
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

# ---------------------------------------------------------------- kuşbakışı semboller (x,y,w,h kutusu içine)
def s_yatak(x, y, w, h, renk=None):
    yat = h >= w  # yastık üstte; yatay ise solda
    o = rect(x, y, w, h, renk or P["acik_mavi"], rx=8)
    if yat:
        o += rect(x + w * 0.12, y + h * 0.05, w * 0.76, h * 0.2, P["beyaz"], rx=8, sw=2)
        o += line(x + 4, y + h * 0.36, x + w - 4, y + h * 0.36, sw=2.5)
    else:
        o += rect(x + w * 0.05, y + h * 0.12, w * 0.2, h * 0.76, P["beyaz"], rx=8, sw=2)
        o += line(x + w * 0.36, y + 4, x + w * 0.36, y + h - 4, sw=2.5)
    return o

def s_masa(x, y, w, h, renk=None):
    return rect(x, y, w, h, renk or P["ahsap"], rx=4) + rect(x + 8, y + 8, w - 16, h - 16, "none", rx=3, sw=1.5)

def s_sandalye(x, y, w, h, renk=None, arka="alt"):
    o = rect(x, y, w, h, renk or P["turuncu"], rx=5, sw=2.5)
    t = max(5, min(w, h) * 0.22)
    if arka == "alt": o += rect(x, y + h - t, w, t, P["kahve"], rx=3, sw=2)
    elif arka == "ust": o += rect(x, y, w, t, P["kahve"], rx=3, sw=2)
    elif arka == "sol": o += rect(x, y, t, h, P["kahve"], rx=3, sw=2)
    else: o += rect(x + w - t, y, t, h, P["kahve"], rx=3, sw=2)
    return o

def s_dolap(x, y, w, h):
    o = rect(x, y, w, h, P["acik_kahve"], rx=3)
    if w >= h:
        o += line(x + w / 2, y + 4, x + w / 2, y + h - 4, sw=2) + circle(x + w / 2 - 9, y + h * 0.6, 3.5, K, sw=0) + circle(x + w / 2 + 9, y + h * 0.6, 3.5, K, sw=0)
    else:
        o += line(x + 4, y + h / 2, x + w - 4, y + h / 2, sw=2) + circle(x + w * 0.6, y + h / 2 - 9, 3.5, K, sw=0) + circle(x + w * 0.6, y + h / 2 + 9, 3.5, K, sw=0)
    return o

def s_kitaplik(x, y, w, h):
    o = rect(x, y, w, h, P["kahve"], rx=3)
    renk = [P["kirmizi"], P["sari"], P["mavi"], P["yesil"], P["mor"]]
    if w >= h:
        n = max(3, int(w / 18))
        for i in range(n):
            o += rect(x + 5 + i * (w - 10) / n, y + 6, (w - 10) / n - 3, h - 12, renk[i % 5], sw=1)
    else:
        n = max(3, int(h / 18))
        for i in range(n):
            o += rect(x + 6, y + 5 + i * (h - 10) / n, w - 12, (h - 10) / n - 3, renk[i % 5], sw=1)
    return o

def s_hali(x, y, w, h, renk="#E8A2A0"):
    return rect(x, y, w, h, renk, rx=10, sw=2.5) + rect(x + 10, y + 10, w - 20, h - 20, "none", rx=6, sw=2, extra='stroke-dasharray="8 6"')

def s_bitki(x, y, w, h):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2
    o = circle(cx, cy, r, P["acik_kahve"], sw=2.5)
    for a in range(0, 360, 60):
        px, py = cx + r * 0.5 * math.cos(math.radians(a)), cy + r * 0.5 * math.sin(math.radians(a))
        o += ellipse(px, py, r * 0.42, r * 0.24, P["yesil"], sw=1.5, extra=f'transform="rotate({a} {f(px)} {f(py)})"')
    return o + circle(cx, cy, r * 0.22, P["koyu_yesil"], sw=1.5)

def s_koltuk(x, y, w, h, renk=None, acik="alt"):
    r = renk or P["mavi"]
    t = min(w, h) * 0.28
    o = rect(x, y, w, h, r, rx=10)
    if acik == "alt": o += rect(x + t, y + t, w - 2 * t, h - t - 4, P["acik_mavi"], rx=6, sw=2)
    elif acik == "ust": o += rect(x + t, y + 4, w - 2 * t, h - t - 4, P["acik_mavi"], rx=6, sw=2)
    elif acik == "sag": o += rect(x + t, y + t, w - t - 4, h - 2 * t, P["acik_mavi"], rx=6, sw=2)
    else: o += rect(x + 4, y + t, w - t - 4, h - 2 * t, P["acik_mavi"], rx=6, sw=2)
    return o

def s_sehpa(x, y, w, h):
    return rect(x, y, w, h, P["ahsap"], rx=min(w, h) / 3)

def s_tv(x, y, w, h):
    return rect(x, y, w, h, P["acik_kahve"], rx=3) + rect(x + w * 0.1, y + h * 0.25, w * 0.8, h * 0.5, "#2B2F36", rx=2, sw=1.5)

def s_buzdolabi(x, y, w, h):
    return rect(x, y, w, h, "#EEF3F7", rx=4) + line(x + 4, y + h * 0.7, x + w - 4, y + h * 0.7, sw=2) + rect(x + w * 0.3, y + h * 0.78, w * 0.4, h * 0.08, P["gri"], rx=3, sw=1)

def s_ocak(x, y, w, h):
    o = rect(x, y, w, h, P["acik_gri"], rx=4)
    r = min(w, h) * 0.17
    for i in (0.3, 0.7):
        for j in (0.3, 0.7):
            o += circle(x + w * i, y + h * j, r, "#2B2F36", sw=1.5)
    return o

def s_lavabo(x, y, w, h):
    return rect(x, y, w, h, P["beyaz"], rx=6) + ellipse(x + w / 2, y + h / 2, w * 0.32, h * 0.3, P["acik_mavi"], sw=2) + circle(x + w / 2, y + h * 0.18, 4, K, sw=0)

def s_tezgah(x, y, w, h):
    return rect(x, y, w, h, "#D7D2C8", rx=3) + line(x + 6, y + h * 0.5, x + w - 6, y + h * 0.5, sw=1.2, color=P["gri"])

def s_kuvet(x, y, w, h):
    return rect(x, y, w, h, P["beyaz"], rx=18) + rect(x + 10, y + 10, w - 20, h - 20, P["acik_mavi"], rx=14, sw=2)

def s_klozet(x, y, w, h):
    return rect(x + w * 0.15, y, w * 0.7, h * 0.3, P["beyaz"], rx=4, sw=2.5) + ellipse(x + w / 2, y + h * 0.65, w * 0.4, h * 0.35, P["beyaz"], sw=2.5)

def s_yemek_masasi(x, y, w, h):
    o = ""
    for (sx, sy) in ((0.25, -0.22), (0.75, -0.22), (0.25, 1.02), (0.75, 1.02)):
        o += rect(x + w * sx - 14, y + h * sy, 28, h * 0.2, P["turuncu"], rx=4, sw=2)
    return o + rect(x, y, w, h, P["ahsap"], rx=8)

def s_tahta(x, y, w, h):
    return rect(x, y, w, h, P["koyu_yesil"], rx=3) + rect(x + 5, y + h - 8, w - 10, 5, P["acik_gri"], sw=0)

def s_sira(x, y, w, h):
    return rect(x, y, w, h, P["ahsap"], rx=4) + line(x + w / 2, y + 4, x + w / 2, y + h - 4, sw=1.5, color=P["kahve"])

def s_ogretmen_masasi(x, y, w, h):
    return rect(x, y, w, h, P["kahve"], rx=4) + rect(x + w * 0.15, y + h * 0.25, w * 0.3, h * 0.45, P["beyaz"], sw=1.5)

def s_agac(x, y, w, h):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2
    return circle(cx, cy, r, P["yesil"], sw=2.5) + circle(cx - r * 0.28, cy - r * 0.28, r * 0.38, P["cimen"], sw=1.5)

def s_bank(x, y, w, h):
    o = rect(x, y, w, h, P["kahve"], rx=3)
    if w >= h:
        for i in range(1, 3): o += line(x + 3, y + h * i / 3, x + w - 3, y + h * i / 3, sw=2, color=P["acik_kahve"])
    else:
        for i in range(1, 3): o += line(x + w * i / 3, y + 3, x + w * i / 3, y + h - 3, sw=2, color=P["acik_kahve"])
    return o

def s_cop(x, y, w, h):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2
    return circle(cx, cy, r, P["koyu_gri"], sw=2.5) + circle(cx, cy, r * 0.55, P["gri"], sw=1.5)

def s_kaydirak(x, y, w, h):
    o = rect(x + w * 0.3, y, w * 0.4, h * 0.28, P["sari"], sw=2.5)
    for i in range(3): o += line(x + w * 0.3, y + h * 0.07 * (i + 1), x + w * 0.7, y + h * 0.07 * (i + 1), sw=2)
    return o + path(f"M{f(x+w*0.25)},{f(y+h*0.28)} L{f(x+w*0.75)},{f(y+h*0.28)} L{f(x+w*0.85)},{f(y+h)} L{f(x+w*0.15)},{f(y+h)} Z", P["kirmizi"], sw=2.5)

def s_salincak(x, y, w, h):
    o = rect(x, y + h * 0.4, w, h * 0.2, P["mavi"], sw=2.5)
    for i in (0.3, 0.7): o += rect(x + w * i - w * 0.09, y + h * 0.1, w * 0.18, h * 0.8, P["sari"], rx=3, sw=2)
    return o

def s_havuz(x, y, w, h):
    return ellipse(x + w / 2, y + h / 2, w / 2, h / 2, P["deniz"]) + ellipse(x + w / 2, y + h / 2, w * 0.34, h * 0.3, P["acik_mavi"], sw=0)

def s_kum(x, y, w, h):
    o = rect(x, y, w, h, P["kum"], rx=8)
    for i in range(6):
        o += circle(x + w * (0.15 + 0.14 * i), y + h * (0.35 if i % 2 else 0.65), 3, P["acik_kahve"], sw=0)
    return o

def s_cesme(x, y, w, h):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2
    return circle(cx, cy, r, P["acik_gri"], sw=2.5) + circle(cx, cy, r * 0.6, P["deniz"], sw=1.5) + circle(cx, cy, r * 0.18, P["beyaz"], sw=1)

def s_spor(x, y, w, h):
    o = rect(x, y, w, h, P["koyu_turuncu"]) + rect(x + 10, y + 10, w - 20, h - 20, "none", sw=3, extra='style="stroke:#FFFFFF"')
    if w >= h:
        o += line(x + w / 2, y + 10, x + w / 2, y + h - 10, sw=3, color="#FFFFFF") + circle(x + w / 2, y + h / 2, min(w, h) * 0.16, "none", sw=3, extra='style="stroke:#FFFFFF"')
    else:
        o += line(x + 10, y + h / 2, x + w - 10, y + h / 2, sw=3, color="#FFFFFF") + circle(x + w / 2, y + h / 2, min(w, h) * 0.16, "none", sw=3, extra='style="stroke:#FFFFFF"')
    return o

def s_bayrak(x, y, w, h):
    return circle(x + w * 0.25, y + h * 0.8, min(w, h) * 0.16, P["gri"], sw=2) + line(x + w * 0.25, y + h * 0.8, x + w * 0.25, y + h * 0.1, sw=3) + rect(x + w * 0.25, y + h * 0.1, w * 0.6, h * 0.4, "#E30A17", sw=2)

def s_araba(x, y, w, h, renk=None):
    yat = w >= h
    o = rect(x, y, w, h, renk or P["mavi"], rx=min(w, h) * 0.3)
    if yat: o += rect(x + w * 0.6, y + h * 0.15, w * 0.18, h * 0.7, P["acik_mavi"], rx=4, sw=1.5)
    else: o += rect(x + w * 0.15, y + h * 0.22, w * 0.7, h * 0.18, P["acik_mavi"], rx=4, sw=1.5)
    return o

def s_kantin(x, y, w, h):
    o = rect(x, y, w, h, "#FBE2C5", rx=4)
    n = 6
    for i in range(n): o += rect(x + i * w / n, y, w / n, h * 0.35, P["kirmizi"] if i % 2 == 0 else P["beyaz"], sw=1.5)
    return o + rect(x + w * 0.1, y + h * 0.55, w * 0.8, h * 0.25, P["kahve"], rx=3, sw=2)

def s_bina(x, y, w, h, renk="#F2D7A6", cati=True):
    o = rect(x, y, w, h, renk, rx=4)
    if cati:
        m = min(w, h) * 0.5
        if w >= h:
            o += line(x, y, x + m, y + h / 2, sw=2) + line(x, y + h, x + m, y + h / 2, sw=2) + line(x + w, y, x + w - m, y + h / 2, sw=2) + line(x + w, y + h, x + w - m, y + h / 2, sw=2) + line(x + m, y + h / 2, x + w - m, y + h / 2, sw=2)
        else:
            o += line(x, y, x + w / 2, y + m, sw=2) + line(x + w, y, x + w / 2, y + m, sw=2) + line(x, y + h, x + w / 2, y + h - m, sw=2) + line(x + w, y + h, x + w / 2, y + h - m, sw=2) + line(x + w / 2, y + m, x + w / 2, y + h - m, sw=2)
    return o

def s_ev(x, y, w, h):
    return s_bina(x, y, w, h, "#E9A27A")

def s_yaya(x, y, w, h, yatay=True):
    o = ""
    n = 5
    if yatay:  # çizgiler dikey dizilir (yatay yolda)
        for i in range(n): o += rect(x + i * w / n + 3, y, w / n - 6, h, P["beyaz"], sw=0)
    else:
        for i in range(n): o += rect(x, y + i * h / n + 3, w, h / n - 6, P["beyaz"], sw=0)
    return o

def s_durak(x, y, w, h):
    return rect(x, y, w, h, P["sari"], rx=4) + rect(x + 4, y + h * 0.55, w - 8, h * 0.3, P["kahve"], rx=2, sw=1.5)

# lejant ikonları: lejantta küçük kutuya oturan sürümler
def L(fn, w=None, h=None, **kw):
    def g(x, y, W, H):
        ww, hh = (w or W), (h or H)
        return fn(x + (W - ww) / 2, y + (H - hh) / 2, ww, hh, **kw)
    return g

def L_pencere(x, y, W, H):
    return rect(x, y + H / 2 - 6, W, 12, P["acik_mavi"], sw=2) + line(x, y + H / 2, x + W, y + H / 2, sw=1.5)
def L_kapi(x, y, W, H):
    return path(f"M{f(x+10)},{f(y+H)} L{f(x+10)},{f(y+H-42)} A42,42 0 0 1 {f(x+52)},{f(y+H)}", "none", sw=2.5, extra='stroke-dasharray="6 5"') + line(x + 10, y + H, x + 10, y + H - 42, sw=4)

# ---------------------------------------------------------------- oda (duvar + kapı + pencere)
def oda(s, x, y, w, h, kapilar=(), pencereler=(), zemin=ZEMIN_ODA, kalin=12):
    """kapilar/pencereler: (duvar 'u','d','l','r', başlangıç oranı, uzunluk px[, kapı açılış 'ic'])."""
    s.ekle(rect(x, y, w, h, zemin, sw=0))
    s.ekle(rect(x, y, w, h, "none", sw=kalin, extra=f'style="stroke:{DUVAR}"'))
    for (d, o, L_, *_r) in pencereler:
        if d in "ud":
            yy = y if d == "u" else y + h
            xx = x + o * w
            s.ekle(rect(xx, yy - 8, L_, 16, P["acik_mavi"], sw=2), line(xx, yy, xx + L_, yy, sw=2))
        else:
            xx = x if d == "l" else x + w
            yy = y + o * h
            s.ekle(rect(xx - 8, yy, 16, L_, P["acik_mavi"], sw=2), line(xx, yy, xx, yy + L_, sw=2))
    for (d, o, L_, *_r) in kapilar:
        if d in "ud":
            yy = y if d == "u" else y + h
            xx = x + o * w
            s.ekle(rect(xx, yy - kalin / 2 - 1, L_, kalin + 2, zemin, sw=0))
            sg = 1 if d == "u" else -1
            s.ekle(line(xx, yy, xx, yy + sg * L_, sw=4),
                   path(f"M{f(xx)},{f(yy + sg*L_)} A{f(L_)},{f(L_)} 0 0 {0 if d=='u' else 1} {f(xx+L_)},{f(yy)}", "none", sw=2.5, extra='stroke-dasharray="7 6"'))
        else:
            xx = x if d == "l" else x + w
            yy = y + o * h
            s.ekle(rect(xx - kalin / 2 - 1, yy, kalin + 2, L_, zemin, sw=0))
            sg = 1 if d == "l" else -1
            s.ekle(line(xx, yy, xx + sg * L_, yy, sw=4),
                   path(f"M{f(xx + sg*L_)},{f(yy)} A{f(L_)},{f(L_)} 0 0 {1 if d=='l' else 0} {f(xx)},{f(yy+L_)}", "none", sw=2.5, extra='stroke-dasharray="7 6"'))

def yol(x, y, w, h, renk="#C9CDD2", orta=True):
    o = rect(x, y, w, h, renk, sw=0)
    if orta:
        if w >= h: o += line(x + 10, y + h / 2, x + w - 10, y + h / 2, sw=4, color=P["beyaz"], extra='stroke-dasharray="26 22"')
        else: o += line(x + w / 2, y + 10, x + w / 2, y + h - 10, sw=4, color=P["beyaz"], extra='stroke-dasharray="26 22"')
    return o

def patika(x, y, w, h):
    return rect(x, y, w, h, "#EAD9B8", rx=min(w, h) / 2, sw=0)

def kesik_yol(pts, renk=None, k=8):
    d = "M" + " L".join(f"{f(a)},{f(b)}" for a, b in pts)
    return f'<path d="{d}" fill="none" stroke="{renk or P["kirmizi"]}" stroke-width="{k}" stroke-dasharray="20 14" stroke-linecap="round" stroke-linejoin="round"/>'

def ok_yol(pts, renk=None, k=8):
    o = kesik_yol(pts, renk, k)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    return o + ok(x1 + (x2 - x1) * 0.6, y1 + (y2 - y1) * 0.6, x2, y2, renk or P["kirmizi"], k, 34)

GORSELLER = {}
def gorsel(fn):
    GORSELLER[fn.__name__] = fn
    return fn

def calistir(adlar=None):
    for ad, fn in sorted(GORSELLER.items()):
        if adlar and ad not in adlar: continue
        s = fn()
        if s is None: print("✓", f"{KOD}_{ad} (matplotlib)"); continue
        kaydet(s, KLASOR, f"{KOD}_{ad}")

# ================================================================ GÖRSELLER
LEJ_ODA = {
    "Yatak": L(s_yatak, 64, 40), "Masa": L(s_masa, 60, 36), "Sandalye": L(s_sandalye, 34, 34), "Dolap": L(s_dolap, 58, 34),
    "Kitaplık": L(s_kitaplik, 60, 26), "Halı": L(s_hali, 60, 40), "Bitki": L(s_bitki, 40, 40), "Pencere": L_pencere, "Kapı": L_kapi,
    "Koltuk": L(s_koltuk, 62, 40), "Sehpa": L(s_sehpa, 50, 32), "Televizyon": L(s_tv, 62, 22), "Buzdolabı": L(s_buzdolabi, 40, 42),
    "Ocak": L(s_ocak, 44, 44), "Küvet": L(s_kuvet, 64, 38), "Lavabo": L(s_lavabo, 44, 36), "Klozet": L(s_klozet, 34, 44),
    "Tezgâh": L(s_tezgah, 62, 30), "Tahta": L(s_tahta, 64, 16), "Öğretmen masası": L(s_ogretmen_masasi, 60, 34), "Sıra": L(s_sira, 60, 30),
    "Ağaç": L(s_agac, 42, 42), "Bank": L(s_bank, 60, 22), "Çöp kutusu": L(s_cop, 32, 32), "Kaydırak": L(s_kaydirak, 34, 44),
    "Salıncak": L(s_salincak, 60, 40), "Havuz": L(s_havuz, 62, 38), "Kum havuzu": L(s_kum, 60, 36), "Çeşme": L(s_cesme, 40, 40),
    "Basketbol sahası": L(s_spor, 64, 40), "Bayrak direği": L(s_bayrak, 50, 44), "Kantin": L(s_kantin, 60, 40), "Durak": L(s_durak, 50, 30),
    "Yemek masası": L(s_yemek_masasi, 50, 26),
}
def lej(adlar): return [(LEJ_ODA[a], a) for a in adlar]

@gorsel
def P01():
    """Ece'nin odası: lejantlı kroki, harfler L-M-N-P eşyaların üstünde."""
    s = Sahne(1600, 1060)
    kagit(s, 30, 30, 1050, 1000)
    baslik_serit(s, 60, 50, 990, "Ece’nin Odası", P["mor"])
    x0, y0, w, h = 100, 170, 910, 800
    oda(s, x0, y0, w, h, kapilar=[("d", 0.42, 130)], pencereler=[("u", 0.42, 270)])
    s.ekle(s_yatak(130, 200, 220, 400), s_hali(420, 470, 300, 220), s_masa(480, 190, 270, 110),
           s_sandalye(585, 312, 62, 56, arka="alt"), s_kitaplik(945, 210, 50, 330), s_dolap(820, 820, 175, 135),
           s_bitki(125, 870, 85, 85))
    s.ekle(harf(240, 400, "N"), harf(615, 245, "L"), harf(970, 375, "P", r=28), harf(907, 888, "M"))
    lejant(s, 1110, 60, 460, lej(["Yatak", "Masa", "Sandalye", "Dolap", "Kitaplık", "Halı", "Bitki", "Pencere", "Kapı"]), satir=96, boy=38)
    return s

@gorsel
def P02():
    """Okul bahçesi: yön oku, lejant; kantin basketbol sahasının tam kuzeyinde."""
    s = Sahne(1600, 1060)
    s.ekle(rect(30, 30, 1100, 1000, "#E6F1D8", rx=8, sw=10, extra=f'style="stroke:{DUVAR}"'))
    s.ekle(rect(240, 1020, 180, 22, "#E6F1D8", sw=0), line(240, 1036, 240, 1000, sw=6), line(420, 1036, 420, 1000, sw=6))
    s.ekle(s_bina(80, 80, 500, 280, "#F2D7A6"), etiket(330, 222, "Okul binası", 42))
    s.ekle(patika(300, 360, 60, 660), patika(330, 640, 600, 56))
    s.ekle(s_bayrak(380, 390, 100, 120))
    s.ekle(s_kantin(790, 110, 220, 150))
    s.ekle(s_spor(700, 560, 400, 400))
    for yy in (470, 610, 750, 890): s.ekle(s_agac(70, yy, 100, 100))
    s.ekle(s_bank(185, 560, 40, 130), s_bank(185, 820, 40, 130))
    s.ekle(s_agac(620, 90, 90, 90), s_cop(1050, 300, 44, 44))
    s.ekle(yon_oku(1260, 150, 70))
    lejant(s, 1160, 290, 420, [(LEJ_ODA["Kantin"], "Kantin"), (LEJ_ODA["Basketbol sahası"], "Basket sahası"), (LEJ_ODA["Ağaç"], "Ağaç"), (LEJ_ODA["Bank"], "Bank"),
                               (LEJ_ODA["Bayrak direği"], "Bayrak direği"), (LEJ_ODA["Çöp kutusu"], "Çöp kutusu"), (L(patika, 60, 22), "Yürüme yolu")], satir=92, boy=34)
    s.ekle(etiket(560, 985, "Bahçe kapısı", 32))
    return s

@gorsel
def P03():
    """Sınıf krokisi: tahta üstte, pencereler sağ duvarda; harfli sıralar."""
    s = Sahne(1600, 1060)
    kagit(s, 30, 30, 1060, 1000)
    baslik_serit(s, 60, 50, 1000, "4-B Sınıfı", P["mavi"])
    x0, y0, w, h = 100, 170, 920, 810
    oda(s, x0, y0, w, h, kapilar=[("l", 0.83, 120)], pencereler=[("r", 0.12, 150), ("r", 0.45, 150), ("r", 0.75, 130)])
    s.ekle(s_tahta(380, 182, 360, 26), s_ogretmen_masasi(140, 230, 190, 95), s_sandalye(210, 200, 50, 26, arka="ust"))
    harfler = {(0, 0): "L", (1, 0): "M", (2, 0): "P", (2, 2): "N"}
    for i in range(3):
        for j in range(3):
            x = 265 + i * 250; y = 400 + j * 190
            s.ekle(s_sira(x, y, 190, 70), s_sandalye(x + 22, y + 78, 52, 46), s_sandalye(x + 116, y + 78, 52, 46))
            if (i, j) in harfler: s.ekle(harf(x + 95, y + 35, harfler[(i, j)]))
    lejant(s, 1120, 120, 450, lej(["Tahta", "Öğretmen masası", "Sıra", "Sandalye", "Pencere", "Kapı"]), satir=100, boy=36)
    return s

def bardak_on(x, y, w, h):  # taban orta (x,y)
    return (path(f"M{f(x-w/2)},{f(y-h)} L{f(x-w*0.4)},{f(y)} L{f(x+w*0.4)},{f(y)} L{f(x+w/2)},{f(y-h)} Z", "#E8F4FB", sw=3) +
            path(f"M{f(x-w*0.46)},{f(y-h*0.6)} L{f(x-w*0.4)},{f(y)} L{f(x+w*0.4)},{f(y)} L{f(x+w*0.46)},{f(y-h*0.6)} Z", P["acik_mavi"], sw=2))
def kitaplar_on(x, y, w, hh=34):
    o = ""
    for i, c in enumerate([P["kirmizi"], P["yesil"], P["mavi"]]):
        o += rect(x - w / 2 + i * 6, y - hh * (i + 1), w - i * 12, hh, c, rx=4, sw=3)
    return o
def top_on(x, y, r):
    return circle(x, y - r, r, P["turuncu"], sw=3) + path(f"M{f(x-r)},{f(y-r)} Q{f(x)},{f(y-r*0.45)} {f(x+r)},{f(y-r)}", "none", sw=3) + path(f"M{f(x)},{f(y-2*r)} Q{f(x-r*0.5)},{f(y-r)} {f(x)},{f(y)}", "none", sw=3)

@gorsel
def P04():
    """Önden görünüş + dört yukarıdan çizim denemesi (doğru: 3)."""
    s = Sahne(1600, 1150)
    s.ekle(rect(30, 20, 1540, 430, "#F3F6FA", rx=16, sw=3))
    s.ekle(yazi(800, 80, "Masanın önden görünüşü", 44, kalin=True))
    s.ekle(rect(330, 330, 940, 30, P["ahsap"], rx=6), rect(360, 360, 26, 80, P["kahve"]), rect(1214, 360, 26, 80, P["kahve"]))
    s.ekle(bardak_on(530, 330, 110, 150), kitaplar_on(800, 330, 260), top_on(1080, 330, 85))
    def ust(px, py, tur):
        o = rect(px + 30, py + 90, 680, 260, P["ahsap"], rx=12)
        b = lambda cx: circle(cx, py + 220, 52, "#E8F4FB", sw=3) + circle(cx, py + 220, 36, P["acik_mavi"], sw=2)
        kt = lambda cx: rect(cx - 120, py + 175, 240, 90, P["mavi"], rx=4, sw=3)
        tp = lambda cx: circle(cx, py + 220, 78, P["turuncu"], sw=3) + path(f"M{f(cx-78)},{f(py+220)} Q{f(cx)},{f(py+250)} {f(cx+78)},{f(py+220)}", "none", sw=3)
        xs = (px + 150, px + 370, px + 590)
        if tur == "ters": o += tp(xs[0]) + kt(xs[1]) + b(xs[2])
        elif tur == "kare_bardak": o += path(f"M{f(xs[0]-50)},{f(py+150)} L{f(xs[0]-40)},{f(py+290)} L{f(xs[0]+40)},{f(py+290)} L{f(xs[0]+50)},{f(py+150)} Z", "#E8F4FB", sw=3) + kt(xs[1]) + tp(xs[2])
        elif tur == "dogru": o += b(xs[0]) + kt(xs[1]) + tp(xs[2])
        else:
            o += b(xs[0]) + "".join(rect(xs[1] - 120 + i * 6, py + 260 - 40 * (i + 1), 240 - i * 12, 40, c, rx=4, sw=3) for i, c in enumerate([P["kirmizi"], P["yesil"], P["mavi"]])) + tp(xs[2])
        return o
    poz = [(30, 470), (830, 470), (30, 800), (830, 800)]
    turler = ["ters", "kare_bardak", "dogru", "yigin"]
    for n, ((px, py), t) in enumerate(zip(poz, turler), 1):
        s.ekle(rect(px, py, 740, 320, P["beyaz"], rx=14, sw=3), ust(px, py - 40, t))
        s.ekle(rect(px + 20, py + 15, 190, 50, P["lacivert"], rx=10, sw=0), yazi(px + 115, py + 52, f"{n}. çizim", 34, P["beyaz"], kalin=True))
    return s

def koltuk_on(x, y, w, h, renk=None):  # taban sol (x,y)
    r = renk or P["mavi"]
    return (rect(x, y - h, w, h * 0.55, r, rx=16, sw=3) + rect(x - 18, y - h * 0.62, 40, h * 0.62, r, rx=10, sw=3) + rect(x + w - 22, y - h * 0.62, 40, h * 0.62, r, rx=10, sw=3) +
            rect(x + 20, y - h * 0.48, w - 40, h * 0.38, P["acik_mavi"], rx=10, sw=3) + rect(x + 10, y - 12, 18, 12, P["kahve"], sw=2) + rect(x + w - 28, y - 12, 18, 12, P["kahve"], sw=2))
def tv_unite_on(x, y, w, h):
    return (rect(x, y - h * 0.35, w, h * 0.35, P["acik_kahve"], rx=6, sw=3) + line(x + w / 2, y - h * 0.35, x + w / 2, y, sw=2) +
            rect(x + w * 0.15, y - h, w * 0.7, h * 0.58, "#2B2F36", rx=6, sw=3) + rect(x + w * 0.45, y - h * 0.42, w * 0.1, h * 0.07, P["koyu_gri"], sw=2))
def bitki_on(x, y, h):
    o = path(f"M{f(x-h*0.18)},{f(y-h*0.35)} L{f(x-h*0.13)},{f(y)} L{f(x+h*0.13)},{f(y)} L{f(x+h*0.18)},{f(y-h*0.35)} Z", P["koyu_turuncu"], sw=3)
    for a in (-60, -30, 0, 30, 60):
        px, py = x + math.sin(math.radians(a)) * h * 0.32, y - h * 0.35 - math.cos(math.radians(a)) * h * 0.4
        o += ellipse(px, py, h * 0.09, h * 0.26, P["yesil"], sw=2.5, extra=f'transform="rotate({a} {f(px)} {f(py)})"')
    return o
def sehpa_on(x, y, w, h):
    return rect(x, y - h, w, 18, P["ahsap"], rx=4, sw=3) + rect(x + 12, y - h + 18, 14, h - 18, P["kahve"], sw=2) + rect(x + w - 26, y - h + 18, 14, h - 18, P["kahve"], sw=2)
def pencere_on(x, y, w, h):
    return rect(x, y, w, h, "#CFE8F7", rx=4, sw=4) + line(x + w / 2, y, x + w / 2, y + h, sw=4) + line(x, y + h / 2, x + w, y + h / 2, sw=3)
def oda_on(s, x, y, w, h, zemin_y, duvar="#F6E7C9", taban="#D9B98C"):
    s.ekle(rect(x, y, w, zemin_y - y, duvar, sw=0), rect(x, zemin_y, w, y + h - zemin_y, taban, sw=0), line(x, zemin_y, x + w, zemin_y, sw=3), rect(x, y, w, h, "none", rx=0, sw=3))

@gorsel
def P05():
    """Salonun önden görünüşü (üst) ve krokisi (alt); harfli semboller."""
    s = Sahne(1600, 1200)
    oda_on(s, 30, 20, 1540, 500, 400)
    s.ekle(yazi(60, 80, "Önden görünüş", 40, kalin=True, hiza="sol"))
    s.ekle(pencere_on(650, 90, 300, 210))
    s.ekle(poly([(560, 430), (1040, 430), (1120, 500), (480, 500)], "#F1C9A0", sw=2.5))
    s.ekle(koltuk_on(150, 405, 380, 220), tv_unite_on(1000, 405, 330, 230), bitki_on(1450, 405, 240), sehpa_on(620, 480, 300, 80))
    s.ekle(rect(30, 540, 1540, 640, KAGIT, rx=10, sw=3), yazi(60, 600, "Kroki", 40, kalin=True, hiza="sol"))
    x0, y0, w, h = 380, 580, 840, 560
    oda(s, x0, y0, w, h, kapilar=[("d", 0.45, 120)], pencereler=[("u", 0.37, 200)])
    s.ekle(s_koltuk(420, 600, 270, 110, acik="alt"), s_tv(860, 600, 250, 60), s_bitki(1120, 598, 90, 90), s_hali(600, 780, 320, 190, "#F1C9A0"), s_sehpa(650, 820, 220, 110))
    s.ekle(harf(555, 650, "L"), harf(760, 875, "M"), harf(985, 630, "N"), harf(1165, 643, "P", r=28))
    return s

@gorsel
def P06():
    """Ev krokisi: beş bölüm harfli, lejantlı (banyo = P)."""
    s = Sahne(1600, 1080)
    kagit(s, 30, 30, 1130, 1020)
    baslik_serit(s, 60, 50, 1070, "Kerem’lerin Evi", P["koyu_yesil"])
    X, Y, W, H = 80, 160, 1030, 850
    s.ekle(rect(X, Y, W, H, ZEMIN_ODA, sw=0))
    s.ekle(rect(X, Y, W, H, "none", sw=14, extra=f'style="stroke:{DUVAR}"'))
    # bölümler
    def bol(x, y, w, h, kap=(), pen=()):
        oda(s, x, y, w, h, kapilar=kap, pencereler=pen, kalin=10)
    bol(X, Y, 560, 380, kap=[("d", 0.6, 110)], pen=[("u", 0.2, 220), ("l", 0.3, 140)])              # L salon
    bol(X + 560, Y, 470, 380, kap=[("d", 0.15, 100)], pen=[("u", 0.4, 180)])                      # M mutfak
    s.ekle(rect(X, Y + 380, W, 120, "#EFE6D6", sw=0))                                                 # hol
    bol(X, Y + 500, 380, 350, kap=[("u", 0.55, 100)], pen=[("l", 0.3, 140)])                         # N çocuk
    bol(X + 380, Y + 500, 260, 350, kap=[("u", 0.2, 90)], pen=[("d", 0.35, 90)])                     # P banyo
    bol(X + 640, Y + 500, 390, 350, kap=[("u", 0.1, 100)], pen=[("r", 0.3, 140), ("d", 0.4, 150)])   # R yatak
    s.ekle(rect(X + W - 8, Y + 395, 14, 100, "#EFE6D6", sw=0), line(X + W, Y + 395, X + W - 95, Y + 395, sw=4))
    s.ekle(ok(X + W + 35, Y + 465, X + W - 90, Y + 465, P["kirmizi"], 7, 26), yazi(X + W - 110, Y + 430, "Giriş", 34, P["kirmizi"], kalin=True))
    # salon
    s.ekle(s_koltuk(X + 30, Y + 30, 90, 260, acik="sag"), s_sehpa(X + 200, Y + 130, 140, 90), s_tv(X + 450, Y + 100, 60, 160))
    # mutfak
    s.ekle(s_buzdolabi(X + 940, Y + 25, 70, 80), s_tezgah(X + 600, Y + 25, 330, 70), s_ocak(X + 700, Y + 28, 70, 64), s_lavabo(X + 820, Y + 30, 70, 60), s_yemek_masasi(X + 700, Y + 210, 200, 90))
    # çocuk odası
    s.ekle(s_yatak(X + 30, Y + 560, 130, 250), s_masa(X + 220, Y + 760, 130, 70), s_sandalye(X + 260, Y + 712, 46, 42, arka="ust"))
    # banyo
    s.ekle(s_kuvet(X + 400, Y + 650, 100, 180), s_lavabo(X + 545, Y + 600, 70, 60), s_klozet(X + 560, Y + 740, 54, 80))
    # yatak odası
    s.ekle(s_yatak(X + 760, Y + 600, 230, 230), s_dolap(X + 660, Y + 720, 70, 120))
    for (x, y, hh) in ((X + 280, Y + 90, "L"), (X + 820, Y + 160, "M"), (X + 300, Y + 650, "N"), (X + 590, Y + 700, "P"), (X + 875, Y + 560, "R")):
        s.ekle(harf(x, y, hh))
    lejant(s, 1185, 40, 400, lej(["Yatak", "Koltuk", "Televizyon", "Buzdolabı", "Ocak", "Küvet", "Lavabo", "Klozet", "Dolap", "Kapı"]), satir=94, boy=34)
    return s


@gorsel
def P07():
    """Park: yön oku, patikalar, harfli yerler (havuzdan doğuya: N salıncak; erken doğu sapağı: P çeşme)."""
    s = Sahne(1600, 1060)
    s.ekle(rect(30, 30, 1120, 1000, "#E3F0D4", rx=10, sw=8, extra='style="stroke:#6B8F5A"'))
    s.ekle(rect(560, 1022, 120, 16, "#E3F0D4", sw=0))
    s.ekle(patika(590, 520, 60, 515), patika(620, 445, 430, 50), patika(190, 445, 400, 50), patika(590, 150, 60, 300), patika(620, 795, 380, 50))
    s.ekle(s_havuz(480, 390, 280, 160))
    s.ekle(s_kaydirak(565, 60, 110, 120), s_salincak(1000, 390, 120, 150), s_kum(70, 400, 150, 130), s_cesme(990, 775, 90, 90))
    for (x, y) in ((90, 90), (230, 160), (330, 70), (860, 80), (980, 200), (90, 640), (250, 760), (110, 880), (850, 600), (1040, 940), (300, 600)):
        s.ekle(s_agac(x, y, 90, 90))
    s.ekle(s_bank(700, 300, 120, 36), s_bank(420, 640, 36, 120), s_bank(720, 900, 36, 110), s_bank(360, 300, 120, 36))
    s.ekle(s_cop(470, 900, 40, 40), s_cop(860, 300, 40, 40))
    s.ekle(harf(145, 465, "L"), harf(705, 115, "M"), harf(1060, 465, "N"), harf(1112, 820, "P"))
    s.ekle(etiket(620, 985, "Giriş", 36))
    s.ekle(yon_oku(1300, 150, 70))
    lejant(s, 1170, 290, 410, lej(["Havuz", "Kaydırak", "Salıncak", "Kum havuzu", "Çeşme", "Ağaç", "Bank", "Çöp kutusu"]), satir=86, boy=34)
    return s

def sokak_izgara(s, X0, Y0, X1, Y1, yatay, dikey, gen=80):
    s.ekle(rect(X0, Y0, X1 - X0, Y1 - Y0, "#EDE7D6", rx=8, sw=3))
    for y in yatay: s.ekle(yol(X0, y, X1 - X0, gen))
    for x in dikey: s.ekle(yol(x, Y0, gen, Y1 - Y0))
    for y in yatay:
        for x in dikey: s.ekle(rect(x, y, gen, gen, "#C9CDD2", sw=0))

def bina_etiketli(s, x, y, w, h, ad, renk, boy=34):
    s.ekle(s_bina(x, y, w, h, renk), etiket(x + w / 2, y + h / 2, ad, boy))

@gorsel
def P08():
    """Mahalle: Kerem'in evden okula yolu kesik çizgi; sırasıyla Fırın, Eczane, Market."""
    s = Sahne(1600, 1060)
    sokak_izgara(s, 30, 30, 1570, 1030, [330, 700], [520, 1040])
    bina_etiketli(s, 90, 90, 330, 200, "Kerem’in evi", "#E9A27A")
    bina_etiketli(s, 620, 120, 190, 180, "Fırın", "#F7D08A")
    bina_etiketli(s, 830, 120, 190, 180, "Eczane", "#BFE3C6")
    bina_etiketli(s, 1240, 80, 300, 220, "Kütüphane", "#C9D7F0")
    bina_etiketli(s, 1140, 430, 300, 230, "Market", "#F6C2B8")
    bina_etiketli(s, 80, 430, 360, 230, "Muhtarlık", "#E2D3F0")
    s.ekle(rect(620, 430, 380, 230, "#CFE8B8", rx=10, sw=3), etiket(810, 545, "Park", 34))
    for (x, y) in ((660, 460), (920, 600), (660, 600)): s.ekle(s_agac(x, y, 60, 60))
    bina_etiketli(s, 1140, 800, 380, 210, "Okul", "#F2D7A6", 40)
    bina_etiketli(s, 120, 800, 300, 200, "Sağlık ocağı", "#F0D0D8")
    bina_etiketli(s, 620, 800, 330, 200, "Spor salonu", "#D6E4EA")
    for y in (90, 170, 250): s.ekle(s_agac(1150, y, 50, 50))
    s.ekle(ok_yol([(255, 290), (255, 370), (1080, 370), (1080, 740), (1330, 740), (1330, 790)], P["kirmizi"], 9))
    return s

def yatak_on(x, y, w, h):  # yatak duvara dayalı, ayak ucundan görünüş; taban sol (x,y)
    return (rect(x, y - h, w, h * 0.45, P["kahve"], rx=10, sw=3) + rect(x, y - h * 0.55, w, h * 0.4, P["acik_mavi"], rx=8, sw=3) +
            rect(x + w * 0.05, y - h * 0.8, w * 0.35, h * 0.22, P["beyaz"], rx=10, sw=2.5) + rect(x, y - h * 0.18, w, h * 0.18, P["kahve"], rx=4, sw=3))
def dolap_on(x, y, w, h):
    return (rect(x, y - h, w, h, P["acik_kahve"], rx=6, sw=3) + line(x + w / 2, y - h, x + w / 2, y, sw=3) +
            circle(x + w / 2 - 14, y - h / 2, 6, K, sw=0) + circle(x + w / 2 + 14, y - h / 2, 6, K, sw=0))
def masa_on2(x, y, w, h):
    return rect(x, y - h, w, 22, P["ahsap"], rx=5, sw=3) + rect(x + 14, y - h + 22, 18, h - 22, P["kahve"], sw=2) + rect(x + w - 32, y - h + 22, 18, h - 22, P["kahve"], sw=2)
def sandalye_arka(x, y, w, h):  # arkadan görünen sandalye, taban orta
    return rect(x - w / 2, y - h, w, h * 0.5, P["turuncu"], rx=8, sw=3) + rect(x - w / 2, y - h * 0.5, w, 16, P["kahve"], sw=2) + rect(x - w / 2 + 6, y - h * 0.5, 12, h * 0.5, P["kahve"], sw=2) + rect(x + w / 2 - 18, y - h * 0.5, 12, h * 0.5, P["kahve"], sw=2)

@gorsel
def P09():
    """Ece'nin odası önden + Ece'nin krokisi (pencere yanlış yerde: yatağın üstünde)."""
    s = Sahne(1600, 1120)
    s.ekle(rect(30, 20, 760, 70, P["lacivert"], rx=14, sw=0), yazi(410, 70, "Odanın önden görünüşü", 38, P["beyaz"], kalin=True))
    oda_on(s, 30, 100, 760, 640, 560)
    s.ekle(pencere_on(370, 160, 220, 170))
    s.ekle(poly([(240, 600), (560, 600), (620, 700), (180, 700)], "#E8A2A0", sw=2.5))
    s.ekle(yatak_on(60, 565, 260, 240), masa_on2(350, 565, 260, 150), sandalye_arka(480, 600, 110, 170), dolap_on(630, 565, 140, 380))
    s.ekle(rect(810, 20, 760, 70, P["mor"], rx=14, sw=0), yazi(1190, 70, "Ece’nin krokisi", 38, P["beyaz"], kalin=True))
    s.ekle(rect(810, 100, 760, 640, KAGIT, rx=10, sw=3))
    x0, y0, w, h = 870, 150, 640, 540
    oda(s, x0, y0, w, h, kapilar=[("d", 0.4, 110)], pencereler=[("u", 0.04, 190)])
    s.ekle(s_yatak(890, 172, 190, 280), s_hali(1080, 430, 260, 140), s_masa(1120, 170, 200, 90), s_sandalye(1190, 268, 56, 50), s_dolap(1370, 170, 120, 100))
    # lejant (alt bant)
    s.ekle(rect(30, 760, 1540, 340, P["beyaz"], rx=14, sw=3), yazi(70, 815, "Lejant", 36, kalin=True, hiza="sol"))
    for i, ad in enumerate(["Yatak", "Masa", "Sandalye", "Dolap", "Halı", "Pencere", "Kapı"]):
        cx = 70 + (i % 4) * 380; cy = 860 + (i // 4) * 110
        s.ekle(LEJ_ODA[ad](cx, cy, 80, 50), yazi(cx + 100, cy + 38, ad, 38, hiza="sol"))
    return s

def mini_sinif(x, y, w, h, kapi="alt", pencere="sag", ogrt="sag"):
    s_ = []
    o = rect(x, y, w, h, ZEMIN_ODA, sw=0) + rect(x, y, w, h, "none", sw=10, extra=f'style="stroke:{DUVAR}"')
    o += s_tahta(x + w * 0.3, y + 12, w * 0.4, 20)
    if pencere == "sag":
        for k in (0.15, 0.55): o += rect(x + w - 8, y + h * k, 16, h * 0.28, P["acik_mavi"], sw=2)
    else:
        for k in (0.15, 0.55): o += rect(x - 8, y + h * k, 16, h * 0.28, P["acik_mavi"], sw=2)
    if kapi == "alt":
        kx = x + w * 0.42
        o += rect(kx, y + h - 6, 90, 12, ZEMIN_ODA, sw=0) + line(kx, y + h, kx, y + h - 90, sw=4) + path(f"M{f(kx)},{f(y+h-90)} A90,90 0 0 1 {f(kx+90)},{f(y+h)}", "none", sw=2.5, extra='stroke-dasharray="7 6"')
    else:
        ky = y + h * 0.62
        o += rect(x - 6, ky, 12, 90, ZEMIN_ODA, sw=0) + line(x, ky, x + 90, ky, sw=4) + path(f"M{f(x+90)},{f(ky)} A90,90 0 0 1 {f(x)},{f(ky+90)}", "none", sw=2.5, extra='stroke-dasharray="7 6"')
    ox = x + w - 175 if ogrt == "sag" else x + 45
    o += s_ogretmen_masasi(ox, y + 55, 130, 60)
    for i in range(2):
        for j in range(2):
            o += s_sira(x + w * 0.24 + i * w * 0.32, y + h * 0.42 + j * h * 0.24, w * 0.2, 36)
    return o

@gorsel
def P10():
    """Dört sınıf krokisi; doğru: 2 (kapı tahtanın karşısında, pencereler sağda, öğretmen masası pencere tarafında)."""
    s = Sahne(1600, 1160)
    tur = [dict(kapi="sol"), dict(), dict(pencere="sol"), dict(ogrt="sol")]
    poz = [(30, 20), (815, 20), (30, 520), (815, 520)]
    for n, ((px, py), kw) in enumerate(zip(poz, tur), 1):
        s.ekle(rect(px, py, 755, 480, KAGIT, rx=12, sw=3))
        s.ekle(mini_sinif(px + 150, py + 40, 560, 410, **kw))
        s.ekle(rect(px + 15, py + 15, 115, 60, P["lacivert"], rx=10, sw=0), yazi(px + 72, py + 57, f"{n}.", 38, P["beyaz"], kalin=True))
    s.ekle(rect(30, 1020, 1540, 125, P["beyaz"], rx=14, sw=3))
    for i, ad in enumerate(["Tahta", "Öğretmen masası", "Sıra", "Pencere", "Kapı"]):
        cx = [55, 330, 790, 1030, 1330][i]
        s.ekle(LEJ_ODA[ad](cx, 1058, 76, 48), yazi(cx + 92, 1096, ad, 36, hiza="sol"))
    return s

def oda_etiketli(s, x, y, w, h, ad, kapi_x, alt_mi, ikonlar="", boy=34):
    s.ekle(rect(x, y, w, h, ZEMIN_ODA, sw=0), ikonlar, rect(x, y, w, h, "none", sw=10, extra=f'style="stroke:{DUVAR}"'))
    yy = y + h if alt_mi else y
    s.ekle(rect(kapi_x, yy - 6, 90, 12, "#EFE6D6", sw=0))
    s.ekle(etiket(x + w / 2, (y + h - 48) if alt_mi else (y + 50), ad, boy))

@gorsel
def P11():
    """Okulun zemin kat krokisi: kütüphanenin karşısı Öğretmenler odası."""
    s = Sahne(1600, 960)
    s.ekle(rect(20, 20, 1560, 920, KAGIT, rx=10, sw=3))
    s.ekle(rect(60, 380, 1480, 160, "#EFE6D6", sw=0))
    sira_ik = lambda x, y: "".join(s_sira(x + i * 100, y + j * 62, 78, 34) for i in range(3) for j in range(2))
    oda_etiketli(s, 60, 60, 370, 320, "4-A Sınıfı", 300, True, s_tahta(140, 72, 200, 16) + sira_ik(100, 140))
    oda_etiketli(s, 430, 60, 370, 320, "4-B Sınıfı", 670, True, s_tahta(510, 72, 200, 16) + sira_ik(470, 140))
    oda_etiketli(s, 800, 60, 370, 320, "Kütüphane", 1040, True, s_kitaplik(830, 75, 310, 36) + s_kitaplik(820, 125, 36, 160) + s_masa(900, 150, 200, 90))
    oda_etiketli(s, 1170, 60, 370, 320, "Müdür odası", 1200, True, s_koltuk(1190, 85, 70, 170, acik="sag") + s_ogretmen_masasi(1320, 150, 170, 80) + s_dolap(1430, 75, 90, 55))
    oda_etiketli(s, 60, 540, 370, 320, "Kantin", 300, False, s_kantin(105, 720, 270, 110))
    oda_etiketli(s, 430, 540, 370, 320, "Tuvaletler", 480, False, "".join(s_lavabo(500 + i * 85, 780, 64, 48) for i in range(3)) + "".join(s_klozet(510 + i * 85, 700, 44, 60) for i in range(3)))
    oda_etiketli(s, 800, 540, 370, 320, "Öğretmenler odası", 840, False, s_yemek_masasi(880, 740, 210, 70), boy=30)
    oda_etiketli(s, 1170, 540, 370, 320, "4-C Sınıfı", 1200, False, sira_ik(1215, 660) + s_tahta(1255, 832, 200, 16))
    s.ekle(line(60, 380, 60, 540, sw=10, color=DUVAR), line(1540, 380, 1540, 540, sw=10, color=DUVAR))
    s.ekle(rect(54, 420, 12, 80, "#EFE6D6", sw=0))
    s.ekle(ok(-10, 460, 130, 460, P["kirmizi"], 8, 30), yazi(190, 475, "Giriş", 38, P["kirmizi"], kalin=True))
    s.ekle(yazi(800, 475, "Koridor", 38, P["koyu_gri"], italik=True))
    return s

@gorsel
def P12():
    """Kerem'in sınıfı: 7 sırada 2, 2 sırada 1 sandalye (16 öğrenci) + öğretmen sandalyesi."""
    s = Sahne(1600, 1060)
    kagit(s, 30, 30, 1060, 1000)
    baslik_serit(s, 60, 50, 1000, "Kerem’in Sınıfı", P["koyu_turuncu"])
    x0, y0, w, h = 100, 170, 920, 810
    oda(s, x0, y0, w, h, kapilar=[("d", 0.06, 120)], pencereler=[("l", 0.15, 160), ("l", 0.55, 160)])
    s.ekle(s_tahta(380, 182, 360, 26), s_ogretmen_masasi(800, 230, 180, 90), s_sandalye(865, 200, 50, 26, arka="ust"))
    tek = {(2, 0): "sag", (0, 2): "sol"}
    for i in range(3):
        for j in range(3):
            x = 220 + i * 260; y = 380 + j * 190
            s.ekle(s_sira(x, y, 190, 70))
            if (i, j) != (2, 0) and (i, j) != (0, 2):
                s.ekle(s_sandalye(x + 22, y + 78, 52, 46), s_sandalye(x + 116, y + 78, 52, 46))
            else:
                s.ekle(s_sandalye(x + (116 if tek[(i, j)] == "sag" else 22), y + 78, 52, 46))
    s.ekle(s_dolap(960, 760, 50, 200), s_bitki(870, 900, 70, 70))
    lejant(s, 1120, 120, 450, lej(["Tahta", "Öğretmen masası", "Sıra", "Sandalye", "Dolap", "Pencere", "Kapı"]), satir=96, boy=36)
    return s

@gorsel
def P13():
    """Sütun grafiği: 4-A sınıfında krokisi çizilen mekânlar."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
    ad = ["Oda", "Sınıf", "Okul\nbahçesi", "Park"]; v = [9, 5, 7, 3]
    ax.bar(ad, v, color=[P["mor"], P["mavi"], P["yesil"], P["turuncu"]], edgecolor=K, linewidth=1.5, width=0.6)
    ax.set_ylim(0, 10); ax.set_yticks(range(0, 11))
    ax.set_ylabel("Öğrenci sayısı", fontsize=15, fontweight="bold"); ax.set_xlabel("Krokisi çizilen mekân", fontsize=15, fontweight="bold")
    ax.set_title("4-A sınıfında krokisi çizilen mekânlar", fontsize=17, fontweight="bold", pad=12)
    ax.tick_params(labelsize=14); ax.grid(axis="y", color="#D0D4DA", linewidth=1); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout()
    yol_ = os.path.join(KLASOR, f"{KOD}_P13.png"); fig.savefig(yol_, facecolor="white"); plt.close(fig)
    return None

def kisi_balon(s, ad_parca, isim, x, y, kh, bx, by, bw, bh, metin, boy=40, ayna=False):
    s.ekle(parca(ad_parca, x, y, yukseklik=kh, ayna=ayna))
    s.ekle(etiket(x, y + 38, isim, 34, dolgu=P["acik_sari"]))
    s.ekle(balon_yazi(bx, by, bw, bh, x + (60 if bx > x else -60), y - kh * 0.8, metin, boy))

@gorsel
def P14():
    """Dört öğrenci krokiyle ilgili konuşuyor (Ayşe'nin sözü yanlış)."""
    s = Sahne(1600, 1200)
    panel(s, 0, 0, 1600, 1200, [rect(0, 0, 1600, 1200, "#FFFFFF", sw=0, extra='opacity="0.55"')], arka="ap_sinif")
    veri = [("ece_on_duz", "Ece", "Krokide yerleri yukarıdan bakmış gibi çizeriz."),
            ("kerem_on_duz", "Kerem", "Sembollerin ne anlama geldiğini lejantta yazarız."),
            ("ayse_on_duz", "Ayşe", "Eşyaları cetvelle ölçüp gerçek boyutlarında çizmeliyiz."),
            ("yusuf_on_duz", "Yusuf", "Krokiye kuzeyi gösteren bir yön oku ekleyebiliriz.")]
    for i, (pa, isim, m) in enumerate(veri):
        kx = 110 + (i % 2) * 800; cy = 560 + (i // 2) * 590
        s.ekle(parca(pa, kx, cy, yukseklik=420))
        s.ekle(etiket(kx, cy + 2, isim, 36, dolgu=P["acik_sari"]))
        s.ekle(balon_yazi(kx + 115, cy - 525, 565, 245, kx + 55, cy - 360, m, 40))
    return s

def mini_oda(x, y, w, h, asama):
    """Çizim aşamaları: 1 duvar, 2 +kapı/pencere, 3 +büyük eşya, 4 +küçük eşya ve lejant."""
    o = rect(x, y, w, h, KAGIT, rx=10, sw=3)
    rx_, ry_, rw, rh = x + 40, y + 90, w - 80, h - 130
    o += rect(rx_, ry_, rw, rh, ZEMIN_ODA if asama >= 1 else KAGIT, sw=9, extra=f'style="stroke:{DUVAR}"')
    if asama >= 2:
        o += rect(rx_ + rw * 0.35, ry_ - 7, rw * 0.3, 14, P["acik_mavi"], sw=2)
        kx = rx_ + rw * 0.7; ky = ry_ + rh
        o += rect(kx, ky - 6, 80, 12, ZEMIN_ODA, sw=0) + line(kx, ky, kx, ky - 80, sw=4) + path(f"M{f(kx)},{f(ky-80)} A80,80 0 0 1 {f(kx+80)},{f(ky)}", "none", sw=2.5, extra='stroke-dasharray="6 5"')
    if asama >= 3:
        o += s_yatak(rx_ + 15, ry_ + 15, 110, 190) + s_dolap(rx_ + rw - 125, ry_ + 15, 110, 70) + s_masa(rx_ + rw * 0.36, ry_ + 15, 150, 60)
    if asama >= 4:
        o += s_sandalye(rx_ + rw * 0.36 + 52, ry_ + 85, 44, 40) + s_hali(rx_ + 150, ry_ + 140, 170, 100) + s_bitki(rx_ + 20, ry_ + rh - 75, 60, 60)
        o += s_kitaplik(rx_ + rw - 40, ry_ + 110, 28, 120)
    return o

@gorsel
def P15():
    """Kerem'in krokisinin dört aşaması karışık: 1=büyük eşyalar, 2=yalnız duvarlar, 3=tamamı, 4=kapı-pencere."""
    s = Sahne(1600, 1150)
    sira = [3, 1, 4, 2]
    poz = [(25, 20), (815, 20), (25, 585), (815, 585)]
    for n, ((px, py), a) in enumerate(zip(poz, sira), 1):
        s.ekle(mini_oda(px, py, 760, 545, a))
        s.ekle(rect(px + 18, py + 16, 230, 58, P["lacivert"], rx=10, sw=0), yazi(px + 133, py + 57, f"{n}. fotoğraf", 34, P["beyaz"], kalin=True))
    return s

def koli_on(x, y, w, h):
    return rect(x - w / 2, y - h, w, h, "#D8A866", rx=4, sw=3) + line(x - w / 2, y - h + 24, x + w / 2, y - h + 24, sw=2) + rect(x - 18, y - h, 36, h, "#E9C58E", sw=2)
def kitap_dik_on(x, y, w, h):
    return rect(x - w / 2, y - h, w, h, P["kirmizi"], rx=6, sw=3) + rect(x - w / 2 + 14, y - h * 0.7, w - 28, h * 0.25, P["beyaz"], rx=3, sw=2)

@gorsel
def P16():
    """Rafta dört eşya (önden): L top, M koli, N bardak, P dik duran kitap; Ece bakıyor."""
    s = Sahne(1600, 900)
    oda_on(s, 0, 0, 1600, 900, 760)
    s.ekle(pencere_on(380, 50, 380, 200))
    s.ekle(rect(140, 470, 1100, 34, P["kahve"], rx=6, sw=3), rect(170, 504, 26, 256, P["kahve"], sw=3), rect(1184, 504, 26, 256, P["kahve"], sw=3))
    s.ekle(rect(140, 740, 1100, 24, P["kahve"], rx=6, sw=3))
    s.ekle(top_on(300, 470, 100), koli_on(560, 470, 220, 200), bardak_on(820, 470, 120, 180), kitap_dik_on(1060, 470, 90, 280))
    for (x, hh) in ((300, "L"), (560, "M"), (820, "N"), (1060, "P")):
        s.ekle(harf(x, 545, hh, r=34))
    s.ekle(parca("ece_yan_duz", 1420, 860, yukseklik=640, ayna=True))
    s.ekle(etiket(1420, 860, "Ece", 36, dolgu=P["acik_sari"]))
    return s

@gorsel
def P17():
    """Market krokisi: renkli reyonlar + lejant; süt ürünleri = N."""
    s = Sahne(1600, 1000)
    kagit(s, 30, 30, 1060, 940)
    baslik_serit(s, 60, 50, 1000, "Mahalle Marketi", P["koyu_yesil"])
    X, Y, W, H = 90, 160, 940, 770
    oda(s, X, Y, W, H, kapilar=[("d", 0.78, 140)], pencereler=[("d", 0.1, 260), ("l", 0.2, 200)])
    R = {"Meyve-sebze": "#9CCB78", "Süt ürünleri": "#BFDCEF", "Ekmek": "#E3C79B", "Temizlik": "#CDB9E6", "İçecek": "#F6B98A"}
    s.ekle(rect(X + 20, Y + 20, 900, 70, R["Süt ürünleri"], rx=6), rect(X + 20, Y + 160, 70, 420, R["Meyve-sebze"], rx=6))
    s.ekle(rect(X + 200, Y + 200, 300, 70, R["Ekmek"], rx=6), rect(X + 200, Y + 360, 300, 70, R["Temizlik"], rx=6))
    s.ekle(rect(X + 590, Y + 200, 300, 70, R["İçecek"], rx=6), rect(X + 590, Y + 360, 300, 70, R["Temizlik"], rx=6))
    for i in range(2): s.ekle(s_tezgah(X + 330 + i * 160, Y + 600, 110, 60), s_masa(X + 340 + i * 160, Y + 670, 90, 26))
    s.ekle(etiket(X + 465, Y + 560, "Kasalar", 32))
    for (x, y) in ((X + 150, Y + 640), (X + 230, Y + 640)): s.ekle(rect(x, y, 60, 44, P["kirmizi"], rx=6), line(x + 8, y + 22, x + 52, y + 22, sw=2))
    s.ekle(etiket(X + 190, Y + 610, "Sepetler", 28))
    for (x, y, hh) in ((X + 470, Y + 55, "P"), (X + 55, Y + 370, "L"), (X + 350, Y + 235, "M"), (X + 740, Y + 235, "N"), (X + 350, Y + 395, "R")):
        s.ekle(harf(x, y, hh))
    s.ekle(ok(X + W * 0.78 + 70, Y + H + 60, X + W * 0.78 + 70, Y + H - 40, P["kirmizi"], 8, 28))
    s.ekle(yazi(X + W * 0.78 - 40, Y + H + 30, "Giriş", 34, P["kirmizi"], kalin=True))
    lejant(s, 1120, 100, 450, [(L(rect, 66, 36, fill=v, rx=6), k) for k, v in R.items()], baslik="Reyonlar", satir=100, boy=36)
    return s

@gorsel
def P18():
    """Ayşe'nin odası: lejantta kitaplık yok (N)."""
    s = Sahne(1600, 1000)
    kagit(s, 30, 30, 1060, 940)
    baslik_serit(s, 60, 50, 1000, "Ayşe’nin Odası", P["kirmizi"])
    X, Y, W, H = 110, 170, 900, 730
    oda(s, X, Y, W, H, kapilar=[("r", 0.7, 130)], pencereler=[("u", 0.55, 240), ("l", 0.5, 180)])
    s.ekle(s_yatak(X + 30, Y + 30, 380, 200), s_masa(X + 520, Y + 25, 260, 100), s_dolap(X + 30, Y + H - 140, 220, 110),
           s_kitaplik(X + 420, Y + H - 70, 280, 50), s_bitki(X + W - 120, Y + 30, 90, 90))
    s.ekle(harf(X + 140, Y + H - 85, "L"), harf(X + W - 75, Y + 165, "N"), harf(X + 560, Y + H - 115, "M"), harf(X + 650, Y + 75, "P"))
    lejant(s, 1120, 110, 450, lej(["Yatak", "Masa", "Dolap", "Bitki", "Pencere", "Kapı"]), satir=100, boy=38)
    return s

@gorsel
def P19():
    """Kroki kontrol listesi tablosu."""
    s = Sahne(1600, 1010)
    s.ekle(rect(20, 20, 1560, 80, P["lacivert"], rx=14, sw=0), yazi(800, 74, "Kroki Kontrol Listesi", 46, P["beyaz"], kalin=True))
    bas = ["Yukarıdan bakılarak çizildi", "Lejant eklendi", "Yön oku eklendi", "Eşyalar doğru yerde"]
    x0, y0, kw, cw, hh, rh = 20, 120, 320, 310, 170, 175
    s.ekle(rect(x0, y0, kw, hh, P["acik_gri"], sw=3), yazi(x0 + kw / 2, y0 + 100, "Öğrenci", 38, kalin=True))
    for j, b in enumerate(bas):
        s.ekle(rect(x0 + kw + j * cw, y0, cw, hh, "#FFF1C9", sw=3))
        ic, n = cok_satir(x0 + kw + j * cw + cw / 2, 0, b, cw - 30, 34, kalin=True)
        s.ekle(f'<g transform="translate(0,{f(y0 + hh / 2 - (n - 1) * 34 * 1.22 / 2 + 12)})">{ic}</g>')
    veri = [("ece_on_duz", "Ece", "vvvx"), ("kerem_on_duz", "Kerem", "vxvv"), ("ayse_on_duz", "Ayşe", "vvvv"), ("yusuf_on_duz", "Yusuf", "vvxv")]
    for i, (pa, ad, h_) in enumerate(veri):
        yy = y0 + hh + i * rh
        s.ekle(rect(x0, yy, kw, rh, P["beyaz"], sw=3), parca(pa, x0 + 70, yy + rh - 8, yukseklik=rh - 20), yazi(x0 + 140, yy + rh / 2 + 15, ad, 42, kalin=True, hiza="sol"))
        for j, c in enumerate(h_):
            s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3))
            xx, ym = x0 + kw + j * cw + cw / 2, yy + rh / 2
            s.ekle(tik(xx, ym, 0.8) if c == "v" else carpi(xx, ym, 0.8))
    return s

@gorsel
def P20():
    """Dedenin bahçesi: yön oku; evin doğusu + çeşmenin kuzeyi = L."""
    s = Sahne(1600, 1060)
    s.ekle(rect(30, 30, 1150, 1000, "#E3F0D4", rx=10, sw=6, extra='style="stroke:#8A5A35;stroke-dasharray:18 8"'))
    s.ekle(s_ev(110, 330, 360, 300), etiket(290, 480, "Ev", 40))
    s.ekle(patika(270, 630, 50, 400))
    s.ekle(rect(700, 90, 400, 200, "#C9A27A", rx=8))
    for i in range(4): s.ekle(rect(720, 105 + i * 46, 360, 30, "#8A6B45", rx=12, sw=2), *(circle(745 + k * 55, 120 + i * 46, 12, P["yesil"], sw=1.5) for k in range(7)))
    s.ekle(etiket(900, 330, "Sebze bahçesi", 32))
    s.ekle(s_cesme(840, 700, 120, 120))
    for (x, y) in ((70, 70), (230, 90), (390, 60), (560, 820), (640, 940), (1060, 920), (80, 760), (110, 900)): s.ekle(s_agac(x, y, 100, 100))
    s.ekle(s_bank(560, 430, 40, 130))
    s.ekle(harf(900, 480, "L"), harf(900, 950, "M"), harf(380, 860, "N"), harf(1090, 760, "P"))
    s.ekle(yon_oku(1330, 160, 80, tum=True))
    lejant(s, 1210, 330, 370, lej(["Ağaç", "Çeşme", "Bank"]) + [(L(s_ev, 60, 44), "Ev")], satir=96, boy=36)
    return s

@gorsel
def P21():
    """Sınıf: tek kişilik sıralar; yeni öğrenci Kerem'in arkası + Ayşe'nin yanı = M."""
    s = Sahne(1600, 1060)
    kagit(s, 30, 30, 1540, 1000)
    X, Y, W, H = 80, 80, 1440, 900
    oda(s, X, Y, W, H, kapilar=[("d", 0.05, 120)], pencereler=[("r", 0.15, 200), ("r", 0.55, 200)])
    s.ekle(s_tahta(X + 520, Y + 14, 400, 28), s_ogretmen_masasi(X + 1150, Y + 70, 200, 90))
    adlar = {(1, 0): "Kerem", (2, 1): "Ayşe", (0, 2): "Ece", (3, 0): "Yusuf"}
    harfler = {(1, 1): "N", (1, 2): "L", (3, 1): "M", (0, 0): "P"}
    for i in range(4):
        for j in range(3):
            x = X + 150 + i * 310; y = Y + 230 + j * 220
            s.ekle(s_sira(x, y, 180, 80), s_sandalye(x + 60, y + 90, 60, 50))
            if (i, j) in adlar: s.ekle(etiket(x + 90, y + 40, adlar[(i, j)], 34, dolgu=P["acik_sari"]))
            if (i, j) in harfler: s.ekle(harf(x + 90, y + 40, harfler[(i, j)], r=34))
    return s

@gorsel
def P22():
    """Kareli kâğıtta üç yol: 1. yol 17, 2. yol 15, 3. yol 19 kare kenarı."""
    s = Sahne(1600, 1000)
    c = 105; gx, gy = 120, 110
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=10, sw=3))
    for i in range(14): s.ekle(line(gx + i * c, gy, gx + i * c, gy + 8 * c, sw=1.5, color="#B9D3EA"))
    for j in range(9): s.ekle(line(gx, gy + j * c, gx + 13 * c, gy + j * c, sw=1.5, color="#B9D3EA"))
    G = lambda a, b: (gx + a * c, gy + b * c)
    yollar = [([(1, 6), (1, 0), (11, 0), (11, 1)], P["mavi"], "1"), ([(1, 6), (4, 6), (4, 4), (8, 4), (8, 1), (11, 1)], P["koyu_yesil"], "2"),
              ([(1, 6), (1, 8), (12, 8), (12, 1), (11, 1)], P["koyu_turuncu"], "3")]
    for pts, renk, n in yollar:
        d = "M" + " L".join(f"{f(G(*p)[0])},{f(G(*p)[1])}" for p in pts)
        s.ekle(f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    for (a, b), n, renk in (((1, 3), "1", P["mavi"]), ((6, 4), "2", P["koyu_yesil"]), ((6, 8), "3", P["koyu_turuncu"])):
        x, y = G(a, b); s.ekle(circle(x, y, 34, renk, sw=3), yazi(x, y + 15, n, 42, P["beyaz"], kalin=True))
    ex, ey = G(1, 6); s.ekle(circle(ex, ey, 16, K, sw=0))
    hx, hy = G(2.5, 7.3); s.ekle(parca("mustakil_ev", hx, hy, yukseklik=110), etiket(hx, hy + 32, "Kerem’in evi", 30))
    ox, oy = G(11, 1); s.ekle(circle(ox, oy, 16, K, sw=0))
    kx_, ky_ = G(10, 3.0); s.ekle(parca("okul", kx_, ky_, yukseklik=150), etiket(kx_, ky_ + 36, "Okul", 32))
    s.ekle(yazi(800, 78, "Kerem’in evinden okula giden yollar", 40, kalin=True))
    return s

def panel_no(s, x, y, n, metin=None):
    t_ = metin or f"{n}."
    w = 60 + len(t_) * 22
    s.ekle(rect(x, y, w, 58, P["lacivert"], rx=10, sw=0), yazi(x + w / 2, y + 42, t_, 36, P["beyaz"], kalin=True))

@gorsel
def P23():
    """Dört çizim: 1 önden ev resmi, 2 sütun grafiği, 3 küre, 4 ev ve bahçe krokisi."""
    s = Sahne(1600, 1100)
    poz = [(20, 20), (810, 20), (20, 560), (810, 560)]; W_, H_ = 770, 520
    for (x, y) in poz: s.ekle(rect(x, y, W_, H_, P["beyaz"], rx=12, sw=3))
    x, y = poz[0]
    s.ekle(rect(x + 3, y + 3, W_ - 6, 340, "#DDEFFA", rx=10, sw=0), rect(x + 3, y + 340, W_ - 6, H_ - 343, P["cimen"], sw=0))
    s.ekle(parca("mustakil_ev", x + 400, y + 430, yukseklik=300), parca("sonbahar_agaci", x + 120, y + 450, yukseklik=280) if "sonbahar_agaci" in D else "",
           s_agac(x + 620, y + 330, 120, 120))
    x, y = poz[3]
    s.ekle(rect(x + 30, y + 80, W_ - 60, H_ - 110, "#E3F0D4", rx=8, sw=5, extra='style="stroke:#8A5A35;stroke-dasharray:14 7"'))
    s.ekle(s_ev(x + 260, y + 140, 260, 190), patika(x + 370, y + 330, 40, 160), s_agac(x + 70, y + 120, 90, 90), s_agac(x + 80, y + 300, 90, 90),
           s_agac(x + 600, y + 120, 90, 90), s_cesme(x + 590, y + 330, 80, 80), s_bank(x + 180, y + 410, 110, 32))
    x, y = poz[1]
    s.ekle(line(x + 90, y + 110, x + 90, y + 460, sw=4), line(x + 90, y + 460, x + 720, y + 460, sw=4))
    for i, (hh, c) in enumerate(((250, P["mavi"]), (170, P["kirmizi"]), (300, P["yesil"]), (120, P["sari"]))):
        s.ekle(rect(x + 140 + i * 145, y + 460 - hh, 95, hh, c, sw=3))
    x, y = poz[2]
    s.ekle(parca("kure", x + 385, y + 490, yukseklik=400))
    for n, (x, y) in enumerate(poz, 1): panel_no(s, x + 14, y + 14, n)
    return s

def ayni_oda(s, x, y, sym, yon=True, baslik="", renk=None):
    s.ekle(rect(x, y, 760, 1000, KAGIT, rx=10, sw=3))
    baslik_serit(s, x + 20, y + 15, 720, baslik, renk, 38, 62)
    X, Y, W, H = x + 60, y + 110, 560, 470
    oda(s, X, Y, W, H, kapilar=[("d", 0.65, 110)], pencereler=[("u", 0.35, 180)])
    s.ekle(sym["Yatak"](X + 25, Y + 25, 150, 260), sym["Masa"](X + 230, Y + 25, 190, 80), sym["Dolap"](X + 450, Y + 25, 90, 150), sym["Halı"](X + 220, Y + 190, 200, 130))
    if yon: s.ekle(yon_oku(x + 690, y + 190, 42))
    ady = y + 610
    s.ekle(rect(x + 40, ady, 680, 370, P["beyaz"], rx=12, sw=3), yazi(x + 380, ady + 50, "Lejant", 34, kalin=True))
    for i, ad in enumerate(["Yatak", "Masa", "Dolap", "Halı"]):
        cy = ady + 80 + i * 70
        s.ekle(sym[ad](x + 90, cy, 90, 54), yazi(x + 210, cy + 40, ad, 36, hiza="sol"))

def s_capraz(renk):
    def g(x, y, w, h):
        return rect(x, y, w, h, renk, rx=4) + line(x, y, x + w, y + h, sw=2.5) + line(x + w, y, x, y + h, sw=2.5)
    return g
def s_elips(renk):
    def g(x, y, w, h): return ellipse(x + w / 2, y + h / 2, w / 2, h / 2, renk)
    return g
def s_tarali(renk):
    def g(x, y, w, h):
        o = rect(x, y, w, h, renk, rx=4)
        for k in range(1, 4): o += line(x + 4, y + h * k / 4, x + w - 4, y + h * k / 4, sw=2)
        return o
    return g

@gorsel
def P24():
    """Aynı oda, iki kroki: yerler aynı, semboller farklı; Kerem'inde yön oku yok."""
    s = Sahne(1600, 1040)
    ece = {"Yatak": s_yatak, "Masa": s_masa, "Dolap": s_dolap, "Halı": s_hali}
    kerem = {"Yatak": s_capraz("#F7D774"), "Masa": s_elips("#B98C5A"), "Dolap": s_tarali("#B9A3D9"), "Halı": s_elips("#9CCB78")}
    ayni_oda(s, 20, 20, ece, True, "Ece’nin krokisi", P["mor"])
    ayni_oda(s, 820, 20, kerem, False, "Kerem’in krokisi", P["koyu_yesil"])
    return s

@gorsel
def P25():
    """Okul bahçesi nöbet yerleri + nöbet çizelgesi; kantin önü L = Yusuf."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1000, 960, "#E6F1D8", rx=8, sw=9, extra=f'style="stroke:{DUVAR}"'))
    s.ekle(s_bina(60, 60, 560, 250, "#F2D7A6"), etiket(340, 185, "Okul binası", 40))
    s.ekle(s_kantin(700, 70, 260, 170), s_spor(560, 560, 420, 370), s_cesme(110, 520, 100, 100))
    s.ekle(rect(330, 970, 180, 20, "#E6F1D8", sw=0), patika(390, 310, 60, 670))
    for yy in (700, 830): s.ekle(s_agac(70, yy, 100, 100))
    s.ekle(s_bank(200, 720, 40, 120), s_bayrak(460, 360, 90, 110))
    s.ekle(harf(830, 300, "L"), harf(420, 920, "M"), harf(250, 570, "N"), harf(770, 520, "P"))
    s.ekle(etiket(250, 945, "Bahçe kapısı", 30))
    s.ekle(rect(1050, 20, 530, 410, P["beyaz"], rx=14, sw=3), rect(1050, 20, 530, 70, P["koyu_turuncu"], rx=14, sw=0), yazi(1315, 68, "Nöbet Çizelgesi", 38, P["beyaz"], kalin=True))
    for i, (ad, h_) in enumerate((("Ece", "M"), ("Kerem", "P"), ("Ayşe", "N"), ("Yusuf", "L"))):
        yy = 100 + i * 80
        s.ekle(line(1070, yy + 75, 1560, yy + 75, sw=1.5, color=P["gri"]) if i < 3 else "", yazi(1100, yy + 52, ad, 40, kalin=True, hiza="sol"), yazi(1380, yy + 52, "→", 40), harf(1470, yy + 38, h_, r=28))
    lejant(s, 1050, 455, 530, lej(["Kantin", "Basketbol sahası", "Çeşme", "Ağaç", "Bank", "Bayrak direği"]), satir=74, boy=34)
    return s

def kucuk_bahce(s, x, y, kantin_sag, baslik, renk):
    s.ekle(rect(x, y, 760, 640, KAGIT, rx=10, sw=3))
    baslik_serit(s, x + 20, y + 15, 720, baslik, renk, 36, 60)
    X, Y = x + 40, y + 100
    s.ekle(rect(X, Y, 680, 510, "#E6F1D8", rx=6, sw=7, extra=f'style="stroke:{DUVAR}"'))
    s.ekle(s_bina(X + 200, Y + 30, 280, 150, "#F2D7A6"), etiket(X + 340, Y + 105, "Okul", 34))
    kx = X + 510 if kantin_sag else X + 30
    s.ekle(s_kantin(kx, Y + 40, 140, 110))
    s.ekle(s_spor(X + 380, Y + 270, 260, 200), patika(X + 320, Y + 180, 44, 330))
    for yy in (230, 340): s.ekle(s_agac(X + 40, Y + yy, 80, 80))
    s.ekle(s_bank(X + 150, Y + 260, 30, 100), s_bayrak(X + 220, Y + 190, 70, 80))
    s.ekle(rect(X + 310, Y + 503, 64, 14, "#E6F1D8", sw=0))
    s.ekle(yon_oku(X + 610, Y - 0 + 210, 34) if False else "")

@gorsel
def P26():
    """Kerem'in krokisi ve öğretmenin düzelttiği kroki: tek fark kantinin yeri."""
    s = Sahne(1600, 800)
    kucuk_bahce(s, 20, 20, False, "Kerem’in krokisi", P["koyu_yesil"])
    kucuk_bahce(s, 820, 20, True, "Öğretmenin düzelttiği kroki", P["mavi"])
    s.ekle(rect(20, 680, 1560, 100, P["beyaz"], rx=12, sw=3))
    for i, ad in enumerate(["Kantin", "Basketbol sahası", "Ağaç", "Bank", "Bayrak direği"]):
        cx = [40, 300, 690, 900, 1150][i]
        s.ekle(LEJ_ODA[ad](cx, 705, 70, 48), yazi(cx + 88, 742, ad, 34, hiza="sol"))
    return s

@gorsel
def P27():
    """Ayşe'nin krokisi: yatak çok küçük, saksı çok büyük (oran hatası)."""
    s = Sahne(1600, 1000)
    kagit(s, 30, 30, 1060, 940)
    baslik_serit(s, 60, 50, 1000, "Ayşe’nin krokisi", P["kirmizi"])
    X, Y, W, H = 110, 170, 900, 730
    oda(s, X, Y, W, H, kapilar=[("d", 0.7, 130)], pencereler=[("u", 0.4, 220)])
    s.ekle(s_yatak(X + 30, Y + 30, 70, 110), s_masa(X + 330, Y + 25, 240, 100), s_sandalye(X + 420, Y + 135, 56, 50),
           s_dolap(X + W - 190, Y + 25, 160, 90), s_bitki(X + 60, Y + 330, 360, 360), s_hali(X + 470, Y + 330, 250, 170))
    lejant(s, 1120, 110, 450, lej(["Yatak", "Masa", "Sandalye", "Dolap", "Bitki", "Halı", "Pencere", "Kapı"]), satir=96, boy=36)
    return s

@gorsel
def P28():
    """Çetele tablosu (sıra 8, dolap 2, pencere 3, bitki 2) + Kerem'in krokisi (pencere 2)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 620, 960, P["beyaz"], rx=14, sw=3), rect(20, 20, 620, 80, P["koyu_turuncu"], rx=14, sw=0), yazi(330, 75, "Sınıftaki eşyalar", 40, P["beyaz"], kalin=True))
    for i, (ad, n, fn) in enumerate((("Sıra", 8, LEJ_ODA["Sıra"]), ("Dolap", 2, LEJ_ODA["Dolap"]), ("Pencere", 3, LEJ_ODA["Pencere"]), ("Bitki", 2, LEJ_ODA["Bitki"]))):
        yy = 130 + i * 205
        s.ekle(fn(50, yy + 35, 90, 60), yazi(160, yy + 80, ad, 40, kalin=True, hiza="sol"), cetele(420, yy + 20, n, 90))
        if i < 3: s.ekle(line(40, yy + 190, 620, yy + 190, sw=1.5, color=P["gri"]))
    s.ekle(rect(670, 20, 910, 960, KAGIT, rx=14, sw=3))
    baslik_serit(s, 690, 35, 870, "Kerem’in krokisi", P["koyu_yesil"], 38, 62)
    X, Y, W, H = 730, 140, 790, 800
    oda(s, X, Y, W, H, kapilar=[("d", 0.05, 110)], pencereler=[("r", 0.15, 170), ("r", 0.6, 170)])
    s.ekle(s_tahta(X + 250, Y + 12, 300, 24), s_ogretmen_masasi(X + 40, Y + 60, 160, 80))
    for i in range(2):
        for j in range(4):
            s.ekle(s_sira(X + 170 + i * 280, Y + 210 + j * 140, 200, 70))
    s.ekle(s_dolap(X + W - 90, Y + 40, 70, 110), s_dolap(X + W - 90, Y + H - 260, 70, 110), s_bitki(X + 30, Y + 230, 70, 70), s_bitki(X + W - 100, Y + H - 100, 70, 70))
    return s

@gorsel
def P29():
    """Mahalle + ninenin tarifi; okulun tam karşısı N."""
    s = Sahne(1600, 1280)
    sokak_izgara(s, 20, 20, 1580, 1000, [430], [900])
    bina_etiketli(s, 60, 120, 250, 250, "Ece’nin evi", "#E9A27A", 32)
    s.ekle(rect(340, 90, 280, 300, "#CFE8B8", rx=10, sw=3), etiket(480, 240, "Park", 34), s_agac(370, 110, 70, 70), s_agac(530, 300, 70, 70))
    bina_etiketli(s, 650, 180, 220, 220, "Eczane", "#BFE3C6", 32)
    s.ekle(s_bina(1000, 150, 270, 240, "#D6D9DE"), harf(1135, 270, "M", r=34))
    bina_etiketli(s, 1300, 120, 250, 270, "Cami", "#E2D3F0", 32) if False else bina_etiketli(s, 1300, 120, 250, 270, "Kütüphane", "#C9D7F0", 30)
    s.ekle(s_bina(60, 600, 250, 220, "#D6D9DE"), harf(185, 710, "P", r=34))
    bina_etiketli(s, 340, 600, 270, 220, "Market", "#F6C2B8", 32)
    s.ekle(s_bina(650, 600, 220, 220, "#D6D9DE"), harf(760, 710, "N", r=34))
    bina_etiketli(s, 1010, 580, 340, 240, "Okul", "#F2D7A6", 40)
    s.ekle(rect(996, 670, 22, 80, P["kahve"], rx=4, sw=3), etiket(1090, 770, "Okul kapısı", 26))
    s.ekle(s_bina(1010, 850, 260, 130, "#D6D9DE"), harf(1140, 915, "L", r=34))
    s.ekle(s_bina(1380, 600, 170, 360, "#F0D0D8"), etiket(1465, 780, "Fırın", 30) if False else etiket(1465, 780, "Spor", 30))
    s.ekle(rect(20, 1020, 1560, 245, "#FFF8E6", rx=12, sw=3))
    s.ekle(parca("nine_yan_gosteren", 1460, 1260, yukseklik=235, ayna=True))
    s.ekle(balon_yazi(40, 1035, 1310, 215, 1385, 1110, "Evden çıkınca parkın önünden geçip eczaneye kadar yürü. Eczanenin köşesinden okula doğru dön. Aradığın pastane, okul kapısının tam karşısındaki binadır.", 38))
    return s

@gorsel
def P30():
    """Park: 6 bank, 2 çöp kutusu (iki bankın yanında)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1100, 960, "#E3F0D4", rx=10, sw=7, extra='style="stroke:#6B8F5A"'))
    s.ekle(patika(80, 470, 980, 60), patika(540, 60, 60, 880))
    s.ekle(s_havuz(440, 400, 260, 200))
    bank = [(150, 400, 130, 40), (350, 600, 130, 40), (700, 400, 130, 40), (880, 560, 130, 40), (470, 160, 40, 130), (620, 760, 40, 130)]
    for b in bank: s.ekle(s_bank(*b))
    s.ekle(s_cop(295, 400, 40, 40), s_cop(470, 300, 40, 40))
    for (x, y) in ((70, 70), (230, 120), (760, 90), (950, 200), (100, 760), (300, 840), (830, 760), (990, 850), (930, 60), (60, 230)): s.ekle(s_agac(x, y, 90, 90))
    s.ekle(s_kaydirak(780, 180, 90, 110), s_kum(150, 600, 140, 90))
    lejant(s, 1150, 60, 420, lej(["Bank", "Çöp kutusu", "Ağaç", "Havuz", "Kaydırak", "Kum havuzu"]), satir=96, boy=36)
    return s

def mini_park(x, y, w, h, tur):
    o = rect(x, y, w, h, "#E3F0D4", rx=8, sw=5, extra='style="stroke:#6B8F5A"')
    hx, hy = (x + w / 2, y + h / 2) if tur != "kose" else (x + 190, y + h - 130)
    o += s_havuz(hx - 80, hy - 55, 160, 110)
    if tur != "kenar":
        for (dx, dy, bw, bh) in ((-130, -15, 30, 80), (100, -15, 30, 80), (-30, -120, 80, 30), (-30, 80, 80, 30)):
            bx, by = hx + dx - (0 if dx < 0 else 0), hy + dy - (25 if abs(dx) > 50 else 0)
            o += s_bank(bx, by, bw, bh)
    else:
        for k in range(4): o += s_bank(x + 30 + k * 130, y + h - 50, 90, 28)
    if tur == "uzak":
        o += s_kaydirak(x + 30, y + 30, 70, 90) + s_salincak(x + w - 150, y + h - 130, 120, 100)
    else:
        o += s_salincak(x + w - 230, y + 25, 110, 95) + s_kaydirak(x + w - 105, y + 25, 70, 90)
    o += s_agac(x + 25, y + 30 if tur in ("kose", "kenar") else y + h - 110, 70, 70)
    return o

@gorsel
def P31():
    """Dört park krokisi; doğru: 4 (havuz ortada, banklar çevresinde, kaydırak salıncağın yanında)."""
    s = Sahne(1600, 1130)
    turler = ["uzak", "kose", "kenar", "dogru"]
    poz = [(20, 20), (810, 20), (20, 520), (810, 520)]
    for n, ((px, py), t_) in enumerate(zip(poz, turler), 1):
        s.ekle(rect(px, py, 770, 480, KAGIT, rx=12, sw=3), mini_park(px + 130, py + 25, 610, 430, t_))
        panel_no(s, px + 15, py + 15, n)
    s.ekle(rect(20, 1015, 1560, 100, P["beyaz"], rx=12, sw=3))
    for i, ad in enumerate(["Havuz", "Bank", "Kaydırak", "Salıncak", "Ağaç"]):
        cx = 50 + i * 310
        s.ekle(LEJ_ODA[ad](cx, 1040, 76, 50), yazi(cx + 95, 1078, ad, 36, hiza="sol"))
    return s

def goz(x, y, aci, harf_):
    """Bakış noktası: harf + bakış yönü oku (aci: 0 doğu, 90 güney, 180 batı, 270 kuzey)."""
    a = math.radians(aci)
    return ok(x + 40 * math.cos(a), y + 40 * math.sin(a), x + 140 * math.cos(a), y + 140 * math.sin(a), P["kirmizi"], 7, 28) + harf(x, y, harf_, r=34)

@gorsel
def P32():
    """Salon krokisi + dört bakış noktası; fotoğraf doğu duvarını gösteriyor (M: batıdan doğuya bakış)."""
    s = Sahne(1600, 1100)
    s.ekle(rect(20, 20, 830, 1060, KAGIT, rx=12, sw=3))
    baslik_serit(s, 40, 35, 790, "Salonun krokisi", P["koyu_yesil"], 38, 62)
    X, Y, W, H = 110, 160, 650, 820
    oda(s, X, Y, W, H, kapilar=[("d", 0.15, 120)], pencereler=[("r", 0.4, 170)])
    s.ekle(s_kitaplik(X + 60, Y + 15, 220, 50), s_tv(X + 360, Y + 15, 220, 55))
    s.ekle(s_koltuk(X + W - 120, Y + 120, 100, 190, acik="sol"), s_bitki(X + W - 105, Y + 640, 85, 85))
    s.ekle(s_dolap(X + 15, Y + 300, 90, 220), s_masa(X + 330, Y + H - 120, 240, 100), s_sehpa(X + 270, Y + 360, 150, 100))
    s.ekle(goz(X + 330, Y + H - 210, 270, "L"), goz(X + 170, Y + 440, 0, "P"), goz(X + 160, Y + 160, 90, "N"), goz(X + 500, Y + 580, 180, "M"))
    s.ekle(yon_oku(X + W - 40, Y - 0 + 0, 0) if False else "")
    # fotoğraf
    s.ekle(rect(880, 250, 700, 560, "#B98E5A", rx=8, sw=3), rect(900, 270, 660, 520, P["beyaz"], sw=2))
    oda_on(s, 900, 270, 660, 520, 650)
    s.ekle(pencere_on(1110, 330, 240, 200), koltuk_on(935, 660, 230, 170), bitki_on(1450, 660, 220))
    s.ekle(etiket(1230, 210, "Ayşe’nin çektiği fotoğraf", 36, dolgu=P["acik_sari"]))
    return s

@gorsel
def P33():
    """Yusuf'un kroki çizme planı (2. adım soru işaretli)."""
    s = Sahne(1600, 950)
    s.ekle(rect(20, 20, 1560, 910, "#EAF4FB", rx=14, sw=0))
    s.ekle(rect(70, 60, 1150, 840, P["beyaz"], rx=10, sw=3))
    for i in range(14): s.ekle(circle(70, 110 + i * 58, 14, P["acik_gri"], sw=2.5))
    for i in range(1, 14): s.ekle(line(110, 100 + i * 58, 1200, 100 + i * 58, sw=1.5, color="#C7DDF0"))
    s.ekle(yazi(645, 130, "Kroki çizme planım", 46, P["lacivert"], kalin=True))
    adim = ["Mekânı gezer, her şeyin nerede durduğuna bakarım.", None, "Eşyaları yukarıdan görünen basit şekillerle çizerim.", "Lejant ve yön oku eklerim."]
    for i, m in enumerate(adim):
        yy = 200 + i * 170
        s.ekle(numara(150, yy + 45, str(i + 1), r=36))
        if m: s.ekle(cok_satir(210, yy + 50, m, 960, 40, hiza="sol")[0])
        else: s.ekle(rect(210, yy, 960, 95, "#FFF4D6", rx=12, sw=3, extra='stroke-dasharray="12 8"'), yazi(690, yy + 68, "?", 60, P["kirmizi"], kalin=True))
    s.ekle(parca("yusuf_on_gosteren", 1400, 900, yukseklik=700))
    return s

@gorsel
def P34():
    """Kerem ve Ece panodaki krokiyi yorumluyor (krokide yön oku yok, ağaçlar daire)."""
    s = Sahne(1600, 1100)
    panel(s, 0, 0, 1600, 1100, [rect(0, 0, 1600, 1100, "#FFFFFF", sw=0, extra='opacity="0.5"')], arka="ap_sinif")
    s.ekle(rect(440, 330, 720, 520, P["mantar"], rx=10, sw=4))
    s.ekle(rect(470, 360, 660, 460, KAGIT, sw=2))
    s.ekle(rect(500, 390, 600, 400, "#E6F1D8", sw=6, extra=f'style="stroke:{DUVAR}"'))
    s.ekle(s_bina(530, 410, 260, 130, "#F2D7A6"), s_spor(860, 560, 210, 200), patika(640, 540, 40, 250))
    for (x, y) in ((520, 600), (520, 700), (820, 420), (930, 420)): s.ekle(s_agac(x, y, 70, 70))
    s.ekle(s_bank(560, 560, 70, 26), rect(632, 782, 56, 14, "#E6F1D8", sw=0))
    s.ekle(raptiye(480, 345) if "raptiye" in globals() else "", raptiye(1120, 345) if "raptiye" in globals() else "")
    s.ekle(parca("kerem_on_gosteren", 250, 1080, yukseklik=520), etiket(250, 1060, "Kerem", 36, dolgu=P["acik_sari"]))
    s.ekle(parca("ece_on_duz", 1350, 1080, yukseklik=500), etiket(1350, 1060, "Ece", 36, dolgu=P["acik_sari"]))
    s.ekle(balon_yazi(30, 30, 640, 270, 230, 560, "Krokideki yön oku sayesinde bahçe kapısının hangi yönde olduğunu bulabiliriz.", 38))
    s.ekle(balon_yazi(930, 30, 640, 270, 1340, 580, "Ağaçlar, yukarıdan bakılınca göründüğü gibi daire şeklinde çizilmiş.", 38))
    return s

def kitaplik_on(x, y, w, h):
    o = rect(x, y - h, w, h, P["kahve"], rx=6, sw=3)
    renk = [P["kirmizi"], P["sari"], P["mavi"], P["yesil"], P["mor"]]
    for r in range(4):
        yy = y - h + 15 + r * (h - 30) / 4
        o += rect(x + 10, yy + (h - 30) / 4 - 8, w - 20, 8, P["acik_kahve"], sw=1.5)
        for k in range(int((w - 30) / 26)):
            o += rect(x + 14 + k * 26, yy + 10, 20, (h - 30) / 4 - 20, renk[(k + r) % 5], sw=1.5)
    return o
def lamba_on(x, y):
    return line(x, y, x, y - 90, sw=5) + poly([(x - 40, y - 90), (x + 40, y - 90), (x + 22, y - 140), (x - 22, y - 140)], P["sari"], sw=3)

@gorsel
def P35():
    """Kerem'in odası önden görünüş (adlı eşyalar)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 70, P["lacivert"], rx=14, sw=0), yazi(800, 70, "Kerem’in odası (önden görünüş)", 40, P["beyaz"], kalin=True))
    oda_on(s, 20, 100, 1560, 880, 760)
    s.ekle(pencere_on(600, 160, 340, 240))
    s.ekle(poly([(420, 790), (1060, 790), (1160, 930), (320, 930)], "#9CCB78", sw=2.5))
    s.ekle(yatak_on(60, 765, 400, 330), masa_on2(600, 765, 340, 200), lamba_on(880, 565), sandalye_arka(760, 800, 130, 210),
           kitaplik_on(1120, 765, 260, 460), bitki_on(1480, 765, 260))
    for (x, y, a) in ((260, 860, "Yatak"), (875, 615, "Masa"), (655, 730, "Sandalye"), (1250, 260, "Kitaplık"), (1480, 860, "Saksı"), (740, 955, "Halı"), (770, 140, "Pencere")):
        s.ekle(etiket(x, y, a, 32, dolgu=P["acik_sari"]))
    return s

@gorsel
def P36():
    """Yusuf'un çizdiği okul bahçesi: L kantin, M basket sahası, N bayrak direği; kapı batıda."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1100, 960, "#E6F1D8", rx=8, sw=9, extra=f'style="stroke:{DUVAR}"'))
    s.ekle(s_bina(700, 60, 380, 420, "#F2D7A6"), etiket(890, 270, "Okul binası", 40))
    s.ekle(s_spor(80, 70, 420, 330), s_kantin(760, 760, 260, 170), s_bayrak(520, 520, 100, 120))
    s.ekle(rect(12, 560, 20, 140, "#E6F1D8", sw=0), patika(20, 600, 880, 60), patika(840, 480, 60, 180), patika(840, 600, 60, 160))
    for (x, y) in ((80, 760), (240, 820), (400, 760), (560, 860)): s.ekle(s_agac(x, y, 100, 100))
    s.ekle(s_bank(120, 470, 140, 40), s_cop(290, 465, 50, 50))
    s.ekle(harf(890, 845, "L"), harf(290, 235, "M"), harf(640, 580, "N"))
    s.ekle(etiket(130, 640, "Bahçe kapısı", 30))
    s.ekle(yon_oku(1300, 150, 70, tum=True))
    lejant(s, 1150, 300, 430, lej(["Kantin", "Basketbol sahası", "Bayrak direği", "Ağaç", "Bank", "Çöp kutusu"]), satir=96, boy=33)
    return s

@gorsel
def P37():
    """4-B sınıfının kroki çalışması sütun grafiği."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
    ad = ["Oda", "Sınıf", "Okul\nbahçesi", "Park", "Market"]; v = [6, 8, 5, 4, 2]
    ax.barh(ad[::-1], v[::-1], color=[P["sari"], P["turuncu"], P["yesil"], P["mavi"], P["mor"]], edgecolor=K, linewidth=1.5, height=0.6)
    ax.set_xlim(0, 10); ax.set_xticks(range(0, 11))
    ax.set_xlabel("Öğrenci sayısı", fontsize=15, fontweight="bold")
    ax.set_title("4-B sınıfında krokisi çizilen mekânlar", fontsize=17, fontweight="bold", pad=12)
    ax.tick_params(labelsize=14); ax.grid(axis="x", color="#D0D4DA", linewidth=1); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(KLASOR, f"{KOD}_P37.png"), facecolor="white"); plt.close(fig)
    return None

@gorsel
def P38():
    """Ayşe'lerin dairesi: lejantsız; L mutfak, M banyo, N salon, P yatak odası."""
    s = Sahne(1600, 1000)
    kagit(s, 20, 20, 1560, 960)
    baslik_serit(s, 50, 35, 1500, "Ayşe’lerin Dairesi", P["mor"], 40, 64)
    X, Y, W, H = 80, 130, 1440, 800
    s.ekle(rect(X, Y, W, H, ZEMIN_ODA, sw=0), rect(X, Y, W, H, "none", sw=14, extra=f'style="stroke:{DUVAR}"'))
    oda(s, X, Y, 620, 450, kapilar=[("r", 0.6, 110)], pencereler=[("u", 0.3, 220)], kalin=10)          # N salon
    oda(s, X + 620, Y, 420, 450, kapilar=[("d", 0.1, 100)], pencereler=[("u", 0.3, 170)], kalin=10)   # L mutfak
    oda(s, X + 1040, Y, 400, 450, kapilar=[("d", 0.1, 100)], pencereler=[("r", 0.3, 160)], kalin=10)  # P yatak
    s.ekle(rect(X + 620, Y + 450, 820, 120, "#EFE6D6", sw=0))
    oda(s, X, Y + 450, 620, 350, kapilar=[("r", 0.1, 100)], pencereler=[("l", 0.3, 150)], kalin=10)    # R çocuk
    oda(s, X + 620, Y + 570, 360, 230, kapilar=[("u", 0.5, 90)], pencereler=[("d", 0.4, 100)], kalin=10)  # M banyo
    s.ekle(rect(X + W - 7, Y + 470, 14, 100, "#EFE6D6", sw=0), etiket(X + 1300, Y + 680, "Giriş →", 32) if False else "")
    s.ekle(s_koltuk(X + 30, Y + 40, 320, 100, acik="alt"), s_sehpa(X + 120, Y + 200, 170, 90), s_tv(X + 80, Y + 360, 260, 50), s_bitki(X + 520, Y + 40, 70, 70))
    s.ekle(s_tezgah(X + 640, Y + 20, 300, 70), s_ocak(X + 700, Y + 23, 64, 64), s_lavabo(X + 820, Y + 26, 64, 58), s_buzdolabi(X + 950, Y + 20, 70, 80), s_yemek_masasi(X + 700, Y + 240, 220, 90))
    s.ekle(s_yatak(X + 1120, Y + 60, 280, 260), s_dolap(X + 1060, Y + 350, 160, 70))
    s.ekle(s_yatak(X + 30, Y + 480, 140, 260), s_masa(X + 380, Y + 700, 200, 80), s_kitaplik(X + 200, Y + 470, 170, 40))
    oda(s, X + 980, Y + 570, 460, 230, kapilar=[("u", 0.4, 90)], kalin=10)
    s.ekle(s_dolap(X + 1000, Y + 700, 180, 80), s_dolap(X + 1240, Y + 700, 180, 80), etiket(X + 1210, Y + 630, "Kiler", 30) if False else "")
    s.ekle(s_kuvet(X + 640, Y + 600, 180, 90), s_klozet(X + 880, Y + 690, 56, 80), s_lavabo(X + 880, Y + 590, 70, 56))
    s.ekle(ok(X + W + 40, Y + 520, X + W - 70, Y + 520, P["kirmizi"], 7, 26), yazi(X + W - 140, Y + 500, "Giriş", 32, P["kirmizi"], kalin=True))
    for (x, y, h_) in ((X + 440, Y + 150, "N"), (X + 830, Y + 160, "L"), (X + 730, Y + 735, "M"), (X + 1330, Y + 380, "P"), (X + 260, Y + 620, "R")):
        s.ekle(harf(x, y, h_, r=34))
    return s

@gorsel
def P39():
    """Mesire alanı: yön oku; kaydırak gölün doğusunda, piknik masaları güneyinde."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1120, 960, "#E3F0D4", rx=10, sw=7, extra='style="stroke:#6B8F5A"'))
    s.ekle(s_havuz(380, 360, 360, 240), etiket(560, 480, "Gölet", 34))
    s.ekle(patika(60, 640, 1020, 56), patika(540, 696, 50, 280), patika(800, 460, 280, 50))
    s.ekle(s_kaydirak(900, 380, 110, 150), s_salincak(880, 140, 170, 130))
    for i in range(3): s.ekle(s_yemek_masasi(200 + i * 230, 780, 150, 80))
    for (x, y) in ((60, 60), (220, 110), (380, 60), (560, 90), (60, 300), (110, 470), (1010, 780), (720, 230)): s.ekle(s_agac(x, y, 100, 100))
    s.ekle(s_cesme(60, 760, 90, 90), s_cop(920, 720, 46, 46))
    s.ekle(etiket(565, 950, "Giriş", 32))
    s.ekle(yon_oku(1320, 140, 72, tum=True))
    lejant(s, 1170, 290, 410, lej(["Havuz", "Kaydırak", "Salıncak", "Yemek masası", "Ağaç", "Çeşme", "Çöp kutusu"]), satir=88, boy=32)
    # lejantta "Havuz" yerine "Gölet" yaz
    s.ogeler = [o.replace(">Havuz<", ">Gölet<").replace(">Yemek masası<", ">Piknik masası<") for o in s.ogeler]
    return s

@gorsel
def P40():
    """Yusuf'un odası önden + krokisi: dolap yanlış tarafta, pencere çizilmemiş."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 760, 70, P["lacivert"], rx=14, sw=0), yazi(400, 70, "Odanın önden görünüşü", 38, P["beyaz"], kalin=True))
    oda_on(s, 20, 100, 760, 640, 560)
    s.ekle(pencere_on(110, 150, 230, 180))
    s.ekle(poly([(260, 600), (560, 600), (620, 700), (200, 700)], "#BFDCEF", sw=2.5))
    s.ekle(masa_on2(60, 565, 300, 160), sandalye_arka(200, 600, 110, 170), yatak_on(380, 565, 230, 230), dolap_on(630, 565, 130, 380))
    s.ekle(rect(820, 20, 760, 70, P["koyu_turuncu"], rx=14, sw=0), yazi(1200, 70, "Yusuf’un krokisi", 38, P["beyaz"], kalin=True))
    s.ekle(rect(820, 100, 760, 640, KAGIT, rx=10, sw=3))
    X, Y, W, H = 880, 150, 640, 540
    oda(s, X, Y, W, H, kapilar=[("d", 0.45, 110)])
    s.ekle(s_dolap(X + 20, Y + 20, 120, 100), s_masa(X + 160, Y + 20, 220, 90), s_sandalye(X + 240, Y + 118, 56, 50), s_yatak(X + 420, Y + 20, 190, 300), s_hali(X + 180, Y + 260, 220, 130))
    s.ekle(rect(20, 760, 1560, 220, P["beyaz"], rx=14, sw=3), yazi(60, 815, "Lejant", 36, kalin=True, hiza="sol"))
    for i, ad in enumerate(["Yatak", "Masa", "Sandalye", "Dolap", "Halı", "Pencere", "Kapı"]):
        cx = 60 + (i % 4) * 380; cy = 840 + (i // 4) * 70
        s.ekle(LEJ_ODA[ad](cx, cy, 76, 48), yazi(cx + 96, cy + 38, ad, 36, hiza="sol"))
    return s

@gorsel
def P41():
    """Ece'nin mahallesi: ev - kütüphane."""
    s = Sahne(1600, 1000)
    sokak_izgara(s, 20, 20, 1580, 980, [320, 660], [560, 1080])
    bina_etiketli(s, 80, 80, 400, 200, "Ece’nin evi", "#E9A27A", 34)
    bina_etiketli(s, 660, 80, 340, 200, "Fırın", "#F7D08A", 34)
    bina_etiketli(s, 1180, 80, 340, 200, "Muhtarlık", "#E2D3F0", 34)
    s.ekle(rect(80, 440, 420, 180, "#CFE8B8", rx=10, sw=3), etiket(290, 530, "Park", 34), s_agac(100, 455, 60, 60), s_agac(420, 540, 60, 60))
    bina_etiketli(s, 650, 440, 150, 180, "Market", "#F6C2B8", 28)
    bina_etiketli(s, 815, 440, 250, 180, "Kütüphane", "#C9D7F0", 32)
    bina_etiketli(s, 1180, 440, 340, 180, "Eczane", "#BFE3C6", 34)
    bina_etiketli(s, 80, 780, 420, 160, "Okul", "#F2D7A6", 36)
    bina_etiketli(s, 660, 780, 380, 160, "Sağlık ocağı", "#F0D0D8", 32)
    bina_etiketli(s, 1180, 780, 340, 160, "Spor salonu", "#D6E4EA", 32)
    s.ekle(s_durak(990, 404, 70, 30), s_yaya(560, 260, 80, 50, yatay=False))
    return s

@gorsel
def P42():
    """Kerem'in okul bahçesi krokisi: lejantta bir sembolün adı yok (?) — çeşme; yön oku yok."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1080, 960, "#E6F1D8", rx=8, sw=9, extra=f'style="stroke:{DUVAR}"'))
    s.ekle(s_bina(60, 60, 520, 260, "#F2D7A6"), etiket(320, 190, "Okul binası", 40))
    s.ekle(s_kantin(780, 70, 260, 170), s_spor(600, 560, 440, 370))
    s.ekle(s_cesme(860, 300, 90, 90), s_cesme(120, 420, 90, 90))
    s.ekle(patika(300, 320, 60, 650), rect(290, 970, 80, 20, "#E6F1D8", sw=0))
    for (x, y) in ((60, 600), (60, 760), (180, 860), (440, 400), (440, 700)): s.ekle(s_agac(x, y, 100, 100))
    s.ekle(s_bank(180, 620, 40, 130), s_bank(460, 560, 120, 40))
    lejant(s, 1140, 120, 440, lej(["Kantin", "Basketbol sahası", "Ağaç", "Bank"]) + [(L(s_cesme, 44, 44), "?")], satir=110, boy=40)
    s.ogeler = [o.replace('fill="#3A3A3A"', 'fill="#D9574F" font-weight="bold"') if '>?</text>' in o and o.startswith("<text") else o for o in s.ogeler]
    return s

@gorsel
def P43():
    """Sınıf krokisi: 10 ikili sıra (20 sandalye), arka sağ köşe boş."""
    s = Sahne(1600, 1000)
    kagit(s, 20, 20, 1560, 960)
    baslik_serit(s, 50, 35, 1500, "4-C Sınıfı", P["mavi"], 40, 64)
    X, Y, W, H = 80, 140, 1150, 800
    oda(s, X, Y, W, H, kapilar=[("l", 0.05, 120)], pencereler=[("r", 0.1, 180), ("r", 0.45, 180), ("r", 0.78, 150)])
    s.ekle(s_tahta(X + 360, Y + 12, 440, 26), s_ogretmen_masasi(X + 100, Y + 60, 200, 90), s_dolap(X + 20, Y + 600, 70, 180))
    poz = [(i, j) for j in range(3) for i in range(4) if not (j == 2 and i >= 2)]
    for (i, j) in poz:
        x = X + 150 + i * 245; y = Y + 240 + j * 190
        s.ekle(s_sira(x, y, 190, 66), s_sandalye(x + 22, y + 74, 52, 46), s_sandalye(x + 116, y + 74, 52, 46))
    s.ekle(s_bitki(X + W - 90, Y + 40, 70, 70))
    lejant(s, 1265, 150, 305, lej(["Sıra", "Sandalye", "Dolap", "Tahta", "Bitki", "Pencere", "Kapı"]), satir=86, boy=32)
    return s

@gorsel
def P44():
    """Ece ve Kerem: krokide renk ve ölçü tartışması."""
    s = Sahne(1600, 1000)
    panel(s, 0, 0, 1600, 1000, [rect(0, 0, 1600, 1000, "#FFFFFF", sw=0, extra='opacity="0.45"')], arka="ap_park")
    s.ekle(parca("ece_on_gosteren", 230, 980, yukseklik=520), etiket(230, 960, "Ece", 36, dolgu=P["acik_sari"]))
    s.ekle(parca("kerem_on_duz", 1370, 980, yukseklik=520), etiket(1370, 960, "Kerem", 36, dolgu=P["acik_sari"]))
    s.ekle(rect(590, 560, 420, 300, KAGIT, rx=6, sw=3, extra='transform="rotate(-4 800 710)"'))
    s.ekle(f'<g transform="rotate(-4 800 710)">' + rect(620, 590, 360, 240, ZEMIN_ODA, sw=6, extra=f'style="stroke:{DUVAR}"') + s_yatak(640, 610, 90, 150) + s_masa(800, 610, 150, 60) + s_hali(760, 720, 150, 80) + "</g>")
    s.ekle(balon_yazi(30, 30, 700, 300, 260, 480, "Krokimi bütün renkli kalemlerimle boyamazsam kroki olmaz. Bir de her eşyayı cetvelle ölçüp çizmeliyim.", 38))
    s.ekle(balon_yazi(870, 30, 700, 300, 1360, 480, "Bence renk ve ölçü şart değil. Önemli olan eşyaların yerlerinin doğru, sembollerin anlaşılır olması.", 38))
    return s

# ---- SON
if __name__ == "__main__":
    calistir(sys.argv[1:] or None)
