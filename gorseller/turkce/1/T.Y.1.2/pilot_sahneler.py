"""T.Y.1.2 (Türkçe 1, yazma: içerik oluşturma) · yazılı, zengin, tekrarsız görseller (karma yol: parça kütüphanesi + kod), 19.12.2026.
Her görsel sette yalnız bir soruda kullanılır. Kart, balon, defter, tablo yazıları görselin içine kodla yazılır.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html, re
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, poly, line, f
from vektorkit.parcalar import kirp, cerceve
from vektorkit.nesne import mantar_pano, raptiye
from PIL import ImageFont

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "T.Y.1.2"
D = dizin()
FONT = "DejaVu Sans"
_F = {}
def _font(fs, kalin):
    k = (round(fs), kalin)
    if k not in _F:
        _F[k] = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if kalin else ""), round(fs))
    return _F[k]
def olc(t, fs, kalin=False): return _font(fs, kalin).getlength(t)

KOYU = "#2B2B2B"
RENK = dict(ece="#E8879C", kerem="#4A90C8", ayse="#5E9E52", yusuf="#D9574F", ogrt="#7A6FB0")

# ---------------------------------------------------------------- yazı
def yazi(x, y, t, fs=44, anchor="middle", kalin=False, renk=KOYU, extra=""):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(fs)}" text-anchor="{anchor}" '
            f'font-weight="{"bold" if kalin else "normal"}" fill="{renk}" {extra}>{html.escape(t)}</text>')

def cok_satir(x, y, satirlar, fs=44, anchor="middle", kalin=False, renk=KOYU, lh=1.22):
    """y = ilk satırın taban çizgisi."""
    return "".join(yazi(x, y + i * fs * lh, s, fs, anchor, kalin, renk) for i, s in enumerate(satirlar))

def balon(cx, cy, metin, tx, ty, fs=46, kalin=False, dolgu="#FFFFFF", kenar=None, pad=26, W=1600):
    """Yazılı konuşma balonu. (cx, cy) balonun merkezi; kuyruk (tx, ty) noktasına uzanır. metin: '\n' ile satırlar."""
    sat = metin.split("\n")
    w = max(olc(s, fs, kalin) for s in sat) + 2 * pad + 10
    h = len(sat) * fs * 1.22 + 2 * pad - fs * 0.22
    x = min(max(cx - w / 2, 8), W - w - 8); y = cy - h / 2
    kk = kenar or P["kontur"]
    # kuyruk tabanı: balonun hedefe bakan kenarı
    if ty > y + h: bx, by, yatay = min(max(tx, x + 45), x + w - 45), y + h, True
    elif ty < y: bx, by, yatay = min(max(tx, x + 45), x + w - 45), y, True
    else: bx, by, yatay = (x + w if tx > x + w else x), min(max(ty, y + 30), y + h - 30), False
    if yatay: p1, p2 = (bx - 22, by), (bx + 22, by)
    else: p1, p2 = (bx, by - 20), (bx, by + 20)
    o = (f'<polygon points="{f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])} {f(tx)},{f(ty)}" fill="{dolgu}" stroke="{kk}" stroke-width="3" stroke-linejoin="round"/>'
         + f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(min(34, h/2.4))}" fill="{dolgu}" stroke="{kk}" stroke-width="3"/>')
    # kuyruk dibini kapat
    if yatay: o += f'<rect x="{f(bx-20)}" y="{f(by-3 if by==y+h else by-3)}" width="40" height="6" fill="{dolgu}"/>'
    else: o += f'<rect x="{f(bx-3)}" y="{f(by-18)}" width="6" height="36" fill="{dolgu}"/>'
    o += cok_satir(x + w / 2, y + pad + fs * 0.8, sat, fs, kalin=kalin)
    return o

def soru_balonu(cx, cy, tx, ty, r=60):
    """Yalnız 'boşluğa ne gelir' sorusu için: içinde soru işareti olan balon."""
    return balon(cx, cy, "?", tx, ty, fs=70, kalin=True, dolgu="#FFF4C2")

def ad(x, y, t, renk=None, fs=40, dolgu="#FFFFFF"):
    """Ad etiketi (merkez x, üst y)."""
    w = olc(t, fs, True) + 40; h = fs * 1.45
    return (rect(x - w / 2, y, w, h, dolgu, rx=h / 2, sw=3, extra=f'style="stroke:{renk or P["kontur"]}"')
            + yazi(x, y + h * 0.72, t, fs, kalin=True, renk=renk or KOYU))

def no(x, y, n, r=34, dolgu="#FFD54A"):
    return circle(x, y, r, dolgu, sw=3) + yazi(x, y + r * 0.42, str(n), r * 1.15, kalin=True)

def tik(x, y, s=1.0, renk=None):
    return f'<path d="M{f(x-34*s)},{f(y)} L{f(x-8*s)},{f(y+28*s)} L{f(x+38*s)},{f(y-32*s)}" fill="none" stroke="{renk or "#2E8B3E"}" stroke-width="{f(13*s)}" stroke-linecap="round" stroke-linejoin="round"/>'
def carpi(x, y, s=1.0, renk=None):
    a = 26 * s
    return f'<path d="M{f(x-a)},{f(y-a)} L{f(x+a)},{f(y+a)} M{f(x+a)},{f(y-a)} L{f(x-a)},{f(y+a)}" stroke="{renk or P["kirmizi"]}" stroke-width="{f(12*s)}" stroke-linecap="round"/>'

def ok(x1, y1, x2, y2, renk=None, k=7, uc=30, kesik=False):
    r = renk or P["koyu_gri"]
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * 0.6 * math.sin(a), by - uc * 0.6 * math.cos(a)); p2 = (bx - uc * 0.6 * math.sin(a), by + uc * 0.6 * math.cos(a))
    da = 'stroke-dasharray="18 12"' if kesik else ""
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{r}" stroke-width="{k}" stroke-linecap="round" {da}/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{r}"/>')

# ---------------------------------------------------------------- kişiler, arka plan
COCUK, YETISKIN = 430, 600
def _kim(a):
    return "_".join(a.split("_")[:2]) if a.startswith(("ogrt", )) else a.split("_")[0]
def kisi(a, x, y, boy=None, ayna=False):
    """Kadro karakteri; ölçek on_duz pozuna göre (oturan da aynı kişi boyunda)."""
    k = _kim(a); ref = D[k + "_on_duz"]["h"]
    boy = boy or (YETISKIN if k in ("ogrt_k", "ogrt_e", "anne", "baba") else COCUK)
    return parca(a, x, y, yukseklik=D[a]["h"] * boy / ref, ayna=ayna)
def gen(a, boy=None):
    k = _kim(a); boy = boy or (YETISKIN if k in ("ogrt_k", "ogrt_e", "anne", "baba") else COCUK)
    return D[a]["w"] * boy / D[k + "_on_duz"]["h"]

_n = [0]
def arka(ad_, x=0, y=0, w=1600, h=900, kx=0.5, ky=1.0, ic=()):
    """Arka plan levhasını (x,y,w,h) kutusuna doldurur, kırpar; ic = aynı koordinatta üstüne çizilecekler."""
    _n[0] += 1
    sc = max(w / D[ad_]["w"], h / D[ad_]["h"]); bw, bh = D[ad_]["w"] * sc, D[ad_]["h"] * sc
    ox = x + (w - bw) * kx; oy = y + (h - bh) * ky
    g = parca(ad_, ox + bw / 2, oy + bh, genislik=bw) + "".join(ic)
    return kirp(f"k{_n[0]}", x, y, w, h, g)

def panel(s, x, y, w, h, ic, ap=None, numara=None, kx=0.5, ky=1.0, alt_yazi=None):
    """Kırpılmış panel; ic panel koordinatlı (0..w, 0..h)."""
    _n[0] += 1
    g = []
    if ap:
        sc = max(w / D[ap]["w"], h / D[ap]["h"]); bw, bh = D[ap]["w"] * sc, D[ap]["h"] * sc
        g.append(parca(ap, (w - bw) * kx + bw / 2, (h - bh) * ky + bh, genislik=bw))
    g += ic
    s.ekle(kirp(f"p{_n[0]}", x, y, w, h, f'<g transform="translate({f(x)},{f(y)})">' + "".join(g) + "</g>"),
           cerceve(x, y, w, h, renk=P["kontur"], sw=4))
    if numara is not None: s.ekle(no(x + 42, y + 42, numara))
    if alt_yazi: s.ekle(yazi(x + w / 2, y + h + 52, alt_yazi, 42, kalin=True))

def tahta(x, y, w, h, satirlar, fs=44, renk="#2F5D46"):
    """Yeşil yazı tahtası (tebeşir yazısı)."""
    o = rect(x - 12, y - 12, w + 24, h + 24, P["kahve"], rx=8) + rect(x, y, w, h, renk, rx=4)
    n = len(satirlar); top = y + (h - n * fs * 1.3) / 2 + fs
    for i, s_ in enumerate(satirlar):
        o += yazi(x + w / 2, top + i * fs * 1.3, s_, fs, kalin=True, renk="#FFFFFF")
    return o

def kart(x, y, w, baslik, satirlar, renk="#4A90C8", fs=40, bfs=42, sol=True, h=None):
    """Bilgi kartı/afiş: renkli başlık şeridi + satırlar. satır: str ya da (etiket, değer)."""
    lh = fs * 1.5; bh = bfs * 1.7
    hh = h or bh + 26 + len(satirlar) * lh + 10
    o = rect(x + 8, y + 10, w, hh, "#000000", rx=16, sw=0, extra='fill-opacity="0.15"') + rect(x, y, w, hh, "#FFFFFF", rx=16, sw=3)
    o += rect(x, y, w, bh, renk, rx=16, sw=3) + rect(x + 1.5, y + bh - 18, w - 3, 18, renk, sw=0)
    o += line(x, y + bh, x + w, y + bh, sw=3)
    o += yazi(x + w / 2, y + bh * 0.68, baslik, bfs, kalin=True, renk="#FFFFFF")
    for i, s_ in enumerate(satirlar):
        yy = y + bh + 26 + (i + 0.72) * lh
        if isinstance(s_, tuple):
            e, d = s_
            o += yazi(x + 28, yy, e, fs, anchor="start") + yazi(x + 36 + olc(e, fs), yy, d, fs, anchor="start", kalin=True, renk="#1F4E8C")
        else:
            o += yazi(x + 28 if sol else x + w / 2, yy, s_, fs, anchor="start" if sol else "middle")
    return o, hh

def pano(x, y, w, h):
    return mantar_pano(x, y, w, h)

def kagit(x, y, w, h, renk="#FFFFFF", rx=10):
    return rect(x + 7, y + 9, w, h, "#000000", rx=rx, sw=0, extra='fill-opacity="0.15"') + rect(x, y, w, h, renk, rx=rx, sw=3)

def ikon(a, cx, cy, h, ayna=False):
    return parca(a, cx, cy, yukseklik=h, capa="merkez", ayna=ayna)

def yuz(cx, cy, r, renk="#F7C948"):
    """Gülen yüz simgesi (resimli grafik birimi)."""
    return (circle(cx, cy, r, renk, sw=3) + circle(cx - r * 0.35, cy - r * 0.2, r * 0.11, KOYU, sw=0)
            + circle(cx + r * 0.35, cy - r * 0.2, r * 0.11, KOYU, sw=0)
            + path(f"M{f(cx-r*0.45)},{f(cy+r*0.2)} Q{f(cx)},{f(cy+r*0.65)} {f(cx+r*0.45)},{f(cy+r*0.2)}", "none", sw=4))

def masa_on(x, y, w, renk=None, bacak=150):
    """Önden masa; üst yüzey y."""
    return (rect(x + 18, y + 20, 18, bacak, P["kahve"], sw=2.5) + rect(x + w - 36, y + 20, 18, bacak, P["kahve"], sw=2.5)
            + rect(x, y, w, 26, renk or P["ahsap"], rx=6, sw=3))

def kapi(x, y, w, h, acik=True):
    o = rect(x, y, w, h, "#8A5A35", sw=3)
    o += rect(x + 10, y + 10, w - 20, h - 10, "#C99B6A" if not acik else "#F5E9D3", sw=3)
    if acik: o += poly([(x + 10, y + 10), (x + w * 0.45, y + 40), (x + w * 0.45, y + h - 20), (x + 10, y + h)], "#B07A48", sw=3)
    return o

def sandalye(x, zemin, renk=None, sirt_sag=True, s_=1.0):
    """Önden-yandan boş sandalye. x = oturak ortası."""
    r = renk or P["mavi"]; oy = zemin - 190 * s_; w = 150 * s_
    sx = x + w / 2 - 16 * s_ if sirt_sag else x - w / 2
    return (rect(x - w / 2 + 8 * s_, oy + 14 * s_, 12 * s_, 176 * s_, P["gri"], sw=2.5) + rect(x + w / 2 - 20 * s_, oy + 14 * s_, 12 * s_, 176 * s_, P["gri"], sw=2.5)
            + rect(sx, oy - 170 * s_, 16 * s_, 180 * s_, r, rx=4, sw=3) + rect(sx + (-30 * s_ if sirt_sag else 0), oy - 170 * s_, 46 * s_, 70 * s_, r, rx=8, sw=3)
            + rect(x - w / 2, oy, w, 20 * s_, r, rx=5, sw=3))

def kaydet(s, kod):
    yol = os.path.join(OUT, f"{KOD}_{kod}")
    os.environ["VK_SVG"] = "0"
    s.kaydet(yol, png_genislik=1600)
    print("✓", kod)

# ---------------------------------------------------------------- T.O.1.1 ek yardımcılar
KART_RENK = ["#4A90C8", "#E07A3F", "#5E9E52", "#8A6BB8", "#D9574F", "#E9A400"]

def kartx(cx, cy, t, fs=72, w=None, h=None, renk="#4A90C8", dolgu="#FFFFFF", kalin=True, yazi_renk=KOYU):
    """Hece/kelime kartı: beyaz, renkli kalın kenarlı; (cx,cy) merkez."""
    w = w or max(olc(t, fs, kalin) + 60, fs * 1.9); h = h or fs * 1.75
    return (rect(cx - w / 2 + 6, cy - h / 2 + 8, w, h, "#000000", rx=18, sw=0, extra='fill-opacity="0.15"')
            + f'<rect x="{f(cx-w/2)}" y="{f(cy-h/2)}" width="{f(w)}" height="{f(h)}" rx="18" fill="{dolgu}" stroke="{renk}" stroke-width="7"/>'
            + yazi(cx, cy + fs * 0.36, t, fs, kalin=kalin, renk=yazi_renk))

def resimkart(cx, cy, ad_, n=None, w=250, h=250, ih=None, dolgu="#FFFFFF", genis=False):
    o = (rect(cx - w / 2 + 6, cy - h / 2 + 8, w, h, "#000000", rx=20, sw=0, extra='fill-opacity="0.15"')
         + rect(cx - w / 2, cy - h / 2, w, h, dolgu, rx=20, sw=4))
    if ad_:
        if genis: o += parca(ad_, cx, cy, genislik=w * 0.82, capa="merkez")
        else: o += ikon(ad_, cx, cy, ih or h * 0.72)
    if n is not None: o += no(cx - w / 2 + 8, cy - h / 2 + 8, n, r=36)
    return o

def karart(x, y, w, h, op=0.45, renk="#1B2340"):
    return rect(x, y, w, h, renk, sw=0, extra=f'fill-opacity="{op}"')

def beyaz_tahta(x, y, w, h):
    return (rect(x - 14, y - 14, w + 28, h + 28, "#9AA3AD", rx=10) + rect(x, y, w, h, "#FFFFFF", rx=4, sw=3)
            + rect(x + w * 0.3, y + h + 14, w * 0.4, 16, "#9AA3AD", rx=4, sw=2))

def defter(x, y, w, h, satir=90, kenar=True, renk="#FFFFFF"):
    o = kagit(x, y, w, h, renk)
    yy = y + satir
    while yy < y + h - 20:
        o += line(x + 20, yy, x + w - 20, yy, sw=2, color="#9CC3E6"); yy += satir
    if kenar: o += line(x + 90, y + 10, x + 90, y + h - 10, sw=2.5, color="#E8879C")
    return o

def harf_tasi(cx, cy, t, s=110, renk="#F7C948"):
    return (rect(cx - s / 2 + 5, cy - s / 2 + 7, s, s, "#000000", rx=14, sw=0, extra='fill-opacity="0.18"')
            + rect(cx - s / 2, cy - s / 2, s, s, renk, rx=14, sw=3.5) + yazi(cx, cy + s * 0.25, t, s * 0.66, kalin=True))

def miknatis(cx, cy, t, renk, fs=96):
    return yazi(cx + 4, cy + 5, t, fs, kalin=True, renk="#00000040") + yazi(cx, cy, t, fs, kalin=True, renk=renk, extra='stroke="#3A3A3A" stroke-width="2.5"')

def yildiz(cx, cy, r, renk="#F7C948"):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, renk, sw=3)

def kitap_kapak(x, y, w, h, renk, satirlar, fs=44, ikon_ad=None):
    o = rect(x + 6, y + 8, w, h, "#000000", rx=8, sw=0, extra='fill-opacity="0.18"') + rect(x, y, w, h, renk, rx=8, sw=3)
    o += rect(x, y, 22, h, "#00000030", sw=0)
    o += rect(x + 34, y + 26, w - 56, len(satirlar) * fs * 1.25 + 26, "#FFFFFF", rx=10, sw=2.5)
    o += cok_satir(x + 6 + w / 2, y + 26 + fs * 1.05, satirlar, fs, kalin=True)
    if ikon_ad: o += ikon(ikon_ad, x + w / 2 + 6, y + h - h * 0.28, h * 0.36)
    return o

def acik_kitap(x, y, w, h):
    """Önden açık kitap (iki sayfa)."""
    o = rect(x - 14, y + 10, w + 28, h, "#8A5A35", rx=12, sw=3)
    o += path(f"M{f(x)},{f(y)} Q{f(x+w/4)},{f(y-24)} {f(x+w/2)},{f(y+6)} L{f(x+w/2)},{f(y+h)} Q{f(x+w/4)},{f(y+h-26)} {f(x)},{f(y+h-4)} Z", "#FFFDF6", sw=3)
    o += path(f"M{f(x+w)},{f(y)} Q{f(x+3*w/4)},{f(y-24)} {f(x+w/2)},{f(y+6)} L{f(x+w/2)},{f(y+h)} Q{f(x+3*w/4)},{f(y+h-26)} {f(x+w)},{f(y+h-4)} Z", "#FFFDF6", sw=3)
    return o

def tabela(cx, zemin, t, fs=56, renk="#2E7D4F", direk=220, w=None):
    w = w or olc(t, fs, True) + 60; h = fs * 1.7; ty = zemin - direk - h
    return (rect(cx - 8, ty + h - 4, 16, direk + 4, P["koyu_gri"], sw=2.5)
            + rect(cx - w / 2, ty, w, h, renk, rx=12, sw=3) + f'<rect x="{f(cx-w/2+8)}" y="{f(ty+8)}" width="{f(w-16)}" height="{f(h-16)}" rx="8" fill="none" stroke="#FFFFFF" stroke-width="3"/>'
            + yazi(cx, ty + h * 0.68, t, fs, kalin=True, renk="#FFFFFF"))

def raf(x, y, w, urun, etiket, n, renk="#C99B6A"):
    o = rect(x, y, w, 320, "#F3E7D3", rx=8, sw=3) + rect(x, y + 230, w, 26, renk, sw=3)
    for j in range(3): o += ikon(urun, x + w * (j + 1) / 4, y + 160, 120)
    efs = min(60, (w - 90) / olc(etiket, 1, True))
    o += rect(x + 30, y + 268, w - 60, 86, "#FFFFFF", rx=10, sw=3) + yazi(x + w / 2, y + 311 + efs * 0.36, etiket, efs, kalin=True, renk="#1F4E8C")
    o += no(x + 34, y + 34, n, r=36)
    return o
def nokta_satir(x, y, n, r=30, renk="#4A90C8"):
    return "".join(circle(x + i * 90, y, r, renk, sw=3) for i in range(n))
def kelime_kutu(cx, cy, t, renk, fs=70, w=300, h=150):
    return (rect(cx - w / 2 + 6, cy - h / 2 + 8, w, h, "#000000", rx=20, sw=0, extra='fill-opacity="0.15"')
            + rect(cx - w / 2, cy - h / 2, w, h, renk, rx=20, sw=4) + yazi(cx, cy + fs * 0.36, t, fs, kalin=True))
def lamba_sonuk(cx, y):
    return (rect(cx - 50, y + 150, 100, 18, P["koyu_gri"], rx=6, sw=2.5) + rect(cx - 6, y + 50, 12, 100, P["koyu_gri"], sw=2)
            + poly([(cx - 60, y + 55), (cx + 60, y + 55), (cx + 34, y - 20), (cx - 34, y - 20)], "#9AA3AD", sw=3))

# ---------------------------------------------------------------- T.Y.1.2 ek yardımcılar
def masa_genis(x, y, w, h=40, bacak=None, renk="#C98F5A"):
    b = bacak if bacak is not None else 1000 - y - h
    return rect(x, y, w, h, renk, rx=8, sw=3) + rect(x + 30, y + h, 28, b, P["kahve"], sw=2.5) + rect(x + w - 58, y + h, 28, b, P["kahve"], sw=2.5)

def defter_yazi(x, y, w, satirlar, fs=56, satir=110, baslik=None, renk="#1F3F8C", bfs=None, kenar=True):
    """Çizgili defter sayfası ve üstünde el yazısı satırları. Yükseklik satır sayısından."""
    n = len(satirlar) + (1 if baslik else 0)
    h = satir * (n + 1) + 10
    o = defter(x, y, w, h, satir=satir, kenar=kenar)
    i0 = 0
    if baslik:
        o += yazi(x + w / 2 + 40, y + satir - 16, baslik, bfs or fs, kalin=True, renk="#B04A2F"); i0 = 1
    for i, t in enumerate(satirlar):
        o += yazi(x + 120, y + satir * (i + i0 + 1) - 16, t, fs, anchor="start", renk=renk)
    return o, h

def bos_kutu(x, y, w, h, t="?", fs=70):
    return rect(x, y, w, h, "#FFF4C2", rx=12, sw=3.5) + (yazi(x + w / 2, y + h / 2 + fs * 0.36, t, fs, kalin=True, renk="#B04A2F") if t else "")

def kirik_kalem(cx, cy, h=40):
    """Kodla çizilmiş, ortadan kırılmış sarı kalem: iki parça masada, kırık uçlar tırtıklı."""
    y = cy - h / 2
    zig = lambda x, yon: " ".join(f"{f(x + (10 if k % 2 else 0) * yon)},{f(y + k * h / 4)}" for k in range(5))
    p1 = (f'<g transform="rotate(-5 {cx-100} {cy})">'
          + rect(cx - 230, y, 34, h, "#F29BB0", rx=6, sw=3) + rect(cx - 200, y, 18, h, "#B9BEC4", sw=3)
          + f'<polygon points="{f(cx-182)},{f(y)} {zig(cx-20, 1)} {f(cx-182)},{f(y+h)}" fill="#F7C948" stroke="{P["kontur"]}" stroke-width="3" stroke-linejoin="round"/>'
          + line(cx - 182, cy, cx - 30, cy, sw=2, color="#E0A800") + "</g>")
    p2 = (f'<g transform="rotate(12 {cx+110} {cy})">'
          + f'<polygon points="{zig(cx+40, -1)} {f(cx+170)},{f(y+h)} {f(cx+170)},{f(y)}" fill="#F7C948" stroke="{P["kontur"]}" stroke-width="3" stroke-linejoin="round"/>'
          + poly([(cx + 170, y), (cx + 230, cy), (cx + 170, y + h)], "#F3D2A6", sw=3) + poly([(cx + 212, cy - 7), (cx + 230, cy), (cx + 212, cy + 7)], "#3A3A3A", sw=2)
          + "</g>")
    return p1 + p2

def kar_yagisi(w=1600, h=1000, n=60, seed=3):
    import random
    r = random.Random(seed); o = ""
    for _ in range(n): o += f'<circle cx="{f(r.uniform(0, w))}" cy="{f(r.uniform(0, h * 0.8))}" r="{f(r.uniform(6, 13))}" fill="#FFFFFF" fill-opacity="0.95"/>' 
    return o

def damla_yagmur(x, y, w, h, n=14, seed=5):
    import random
    r = random.Random(seed); o = ""
    for _ in range(n):
        xx, yy = r.uniform(x, x + w), r.uniform(y, y + h)
        o += line(xx, yy, xx - 8, yy + 26, sw=5, color="#3B7DD8")
    return o

def gunes(cx, cy, r=50):
    o = ""
    for k in range(8):
        a = k * math.pi / 4
        o += line(cx + r * 1.25 * math.cos(a), cy + r * 1.25 * math.sin(a), cx + r * 1.7 * math.cos(a), cy + r * 1.7 * math.sin(a), sw=7, color="#E9A400")
    return o + circle(cx, cy, r, "#F7C948", sw=3)

def bulut_c(cx, cy, s=1.0, renk="#E6E8EB"):
    el = [(cx - 48 * s, cy + 12 * s, 44 * s, 32 * s), (cx + 48 * s, cy + 12 * s, 44 * s, 32 * s), (cx, cy - 10 * s, 54 * s, 44 * s), (cx, cy + 18 * s, 70 * s, 28 * s)]
    o = "".join(f'<ellipse cx="{f(a)}" cy="{f(b)}" rx="{f(c)}" ry="{f(d)}" fill="{P["kontur"]}" stroke="{P["kontur"]}" stroke-width="7"/>' for a, b, c, d in el)
    o += "".join(f'<ellipse cx="{f(a)}" cy="{f(b)}" rx="{f(c)}" ry="{f(d)}" fill="{renk}"/>' for a, b, c, d in el)
    return o

def satir_tablo(x, y, basliklar, genis, satirlar, rh=150, hh=100, fs=48, renk="#FFE9A8"):
    """Basit tablo; hücre: str ya da callable(cx, cy, w, h) -> svg."""
    o = ""; xx = x
    for b, w in zip(basliklar, genis):
        o += rect(xx, y, w, hh, renk, sw=3) + yazi(xx + w / 2, y + hh / 2 + 17, b, fs, kalin=True); xx += w
    for i, sat in enumerate(satirlar):
        yy = y + hh + i * rh; xx = x
        for c, w in zip(sat, genis):
            o += rect(xx, yy, w, rh, "#FFFFFF", sw=3)
            if callable(c): o += c(xx + w / 2, yy + rh / 2, w, rh)
            else: o += yazi(xx + w / 2, yy + rh / 2 + fs * 0.36, c, fs)
            xx += w
    return o


# ================================================================ TEST GÖRSELLERİ
def P01():
    """Salonda halıda top; masada numaralı harf taşları 1 o, 2 p, 3 t; Ece eğilmiş bakıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(masa_genis(80, 520, 900))
    for i, (t, r) in enumerate([("o", "#F7C948"), ("p", "#9CCB78"), ("t", "#BFDCEF")]):
        x = 260 + i * 270
        s.ekle(harf_tasi(x, 420, t, s=170, renk=r), no(x, 290, i + 1, r=38))
    s.ekle(parca("top_oyuncak", 1180, 960, yukseklik=190))
    s.ekle(kisi("ece_yan_egilmis", 1430, 990, ayna=True))
    s.ekle(ikon("oyuncak_ayi", 900, 960, 150))
    kaydet(s, "P01")

def P02():
    """Bahçede kelebek; panoda hece kartları 1 le, 2 ke, 3 bek; Kerem gösteriyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    s.ekle(pano(80, 60, 980, 380))
    for i, t in enumerate(["le", "ke", "bek"]):
        cx = 260 + i * 310
        s.ekle(kartx(cx, 270, t, fs=100, w=250, h=170, renk=KART_RENK[i + 1]), no(cx - 110, 170, i + 1, r=38))
    s.ekle(ikon("kelebek_sari", 1240, 220, 200), ikon("cicek_saksi_pembe", 1240, 760, 230))
    s.ekle(kisi("kerem_on_gosteren", 700, 990, ayna=True))
    s.ekle(kisi("ayse_yan_duz", 300, 990))
    kaydet(s, "P02")

def P03():
    """Solda parkta bisikletli Ayşe; sağda Ayşe'nin günlüğü: 'Bugün parkta' '..... bindim.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", w=820, h=1000, kx=0.3))
    s.ekle(kisi("ayse_yan_bisiklette", 420, 960, boy=470))
    s.ekle(ikon("kelebek_mavi", 180, 220, 110))
    s.ekle(rect(820, 0, 780, 1000, "#F3E7D3", sw=0))
    d, h = defter_yazi(860, 160, 700, ["Bugün parkta", ""], fs=64, satir=150, baslik="GÜNLÜĞÜM", bfs=56)
    s.ekle(d, bos_kutu(975, 494, 290, 116, "?", fs=76), yazi(1285, 594, "bindim.", 64, anchor="start", renk="#1F3F8C"))
    s.ekle(ikon("kalem", 1450, 900, 140))
    kaydet(s, "P03")

def P04():
    """Sınıf tahtasında üç kelime kartı: 1 okula, 2 gitti., 3 Kerem; öğretmen gösteriyor, Kerem ve Ece sırada."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(380, 60, 1120, 360))
    s.ekle(yazi(940, 140, "Kartlarla cümle yaz.", 52, kalin=True, renk="#1F4E8C"))
    for i, t in enumerate(["okula", "gitti.", "Kerem"]):
        cx = 570 + i * 370
        s.ekle(kartx(cx, 300, t, fs=76, w=330, h=150, renk=KART_RENK[i]), no(cx - 150, 220, i + 1, r=36))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 990))
    s.ekle(kisi("kerem_yan_oturan", 1000, 1000, boy=380, ayna=True), kisi("ece_yan_oturan", 1350, 1000, boy=380, ayna=True))
    kaydet(s, "P04")

def P05():
    """Mutfak: anne masaya kek koyuyor; masada süt ve meyve; Yusuf bakıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(masa_genis(300, 640, 900))
    s.ekle(parca("kek", 700, 645, yukseklik=170), parca("sut_bardak", 960, 645, yukseklik=130), parca("meyve_sepeti", 470, 645, yukseklik=130))
    s.ekle(kisi("anne_yan_gosteren", 1350, 990, ayna=True))
    s.ekle(kisi("yusuf_on_mutlu", 180, 990))
    kaydet(s, "P05")

def P06():
    """Üç panel (karışık): 1 saksıda açmış çiçek, 2 Ece toprağa tohum ekiyor, 3 Ece saksıyı suluyor."""
    s = Sahne(1600, 700)
    pw, ph = 500, 600
    ic1 = [ikon("cicek_saksi_sari", 250, 380, 300), kisi("ece_on_mutlu", 420, 590, boy=330)]
    ic2 = [parca("saksi_bos", 300, 560, yukseklik=150), kisi("ece_yan_egilmis", 140, 590, boy=380)] + [ellipse(270 + k * 26, 380 + k * 30, 11, 8, "#8A5A35", sw=2) for k in range(3)]
    ic3 = [parca("saksi_bos", 330, 560, yukseklik=150), parca("tohum_cimlenme", 330, 430, yukseklik=110),
           ikon("sulama_kabi", 220, 300, 140), damla_yagmur(280, 330, 80, 70, n=6), kisi("ece_yan_duz", 90, 590, boy=380)]
    for i, ic in enumerate([ic1, ic2, ic3]):
        panel(s, 25 + i * 525, 50, pw, ph, ic, ap="ap_okul_bahce", numara=i + 1)
    kaydet(s, "P06")

def P07():
    """Ece'nin doğum günü davetiyesi: Kime: Ayşe / Gün: Cumartesi / Saat: (boş) / Yer: Ece'nin evi. Masada balonlar."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    k, hh = kart(420, 60, 820, "DOĞUM GÜNÜ DAVETİYESİ", [("Kime:", "Ayşe"), ("Gün:", "Cumartesi"), ("Saat:", ""), ("Yer:", "Ece'nin evi")],
                 renk="#E07A3F", fs=60, bfs=50)
    s.ekle(k, line(640, 60 + 54 * 1.7 + 26 + 2.72 * 90 + 10, 1100, 60 + 54 * 1.7 + 26 + 2.72 * 90 + 10, sw=3, color="#9A9A9A", extra='stroke-dasharray="14 10"'))
    s.ekle(ikon("balonlar", 230, 330, 330), ikon("hediye_kutusu", 1380, 840, 170))
    s.ekle(kisi("ece_on_gosteren", 1380, 990, boy=420, ayna=True) if False else "", kisi("ece_yan_oturan", 600, 1000, boy=380))
    s.ekle(masa_genis(720, 820, 500), ikon("kalem", 950, 800, 40))
    kaydet(s, "P07")

def P08():
    """Kerem'in defteri: 'kerem topu attı.' (küçük harfle başlamış); Kerem masada."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    d, h = defter_yazi(480, 120, 1040, ["kerem topu attı."], fs=96, satir=200, baslik="Kerem'in defteri", bfs=52)
    s.ekle(d)
    s.ekle(kisi("kerem_yan_oturan", 260, 995))
    s.ekle(masa_genis(60, 820, 460), ikon("silgi_kalem", 300, 800, 50), parca("top_oyuncak", 1300, 960, yukseklik=140))
    kaydet(s, "P08")

def P09():
    """Duvarda çerçeveli resim: parkta köpek topun peşinde; altında Ece ve Yusuf'un yazdığı kâğıtlar."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#F4EBDD", sw=0))
    x, y, w, h = 300, 40, 1000, 470
    s.ekle(rect(x - 22, y - 22, w + 44, h + 44, "#8A5A35", rx=8, sw=3))
    s.ekle(arka("ap_park", x, y, w, h, ic=[parca("kopek", x + 420, y + 440, yukseklik=170), parca("top_oyuncak", x + 700, y + 440, yukseklik=90)]))
    s.ekle(cerceve(x, y, w, h, renk=P["kontur"], sw=4))
    for i, (ad_, t, k) in enumerate([("Ece", ["Köpek topun", "peşinden koşuyor."], "ece"), ("Yusuf", ["Kedi ağaçta", "uyuyor."], "yusuf")]):
        kx = 60 + i * 800
        s.ekle(kagit(kx, 590, 680, 260, "#FFFFFF"), ad(kx + 340, 560, ad_, RENK[k], fs=50))
        s.ekle(cok_satir(kx + 340, 720, t, 58, renk="#1F3F8C"))
    kaydet(s, "P09")

def P10():
    """Sınıfta Kerem'in kalemi kırık; Ayşe'nin önünde kalemlik; Kerem'in balonu soru işaretli."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(masa_genis(250, 720, 1100))
    s.ekle(kirik_kalem(560, 696))
    s.ekle(ikon("kalemlik", 1040, 640, 160))
    s.ekle(kisi("kerem_yan_oturan", 330, 1000))
    s.ekle(kisi("ayse_yan_oturan", 1270, 1000, ayna=True))
    s.ekle(balon(380, 280, "?", 360, 560, fs=110, kalin=True, dolgu="#FFF4C2"))
    kaydet(s, "P10")

def P11():
    """Ece'nin hafta sonu planı tablosu: Cumartesi sabah - parka gitmek; Cumartesi akşam - kitap okumak; Pazar - dedemi ziyaret."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F2F8FF", rx=20, sw=4))
    s.ekle(yazi(800, 100, "ECE'NİN HAFTA SONU PLANI", 58, kalin=True, renk="#1F4E8C"))
    ik = lambda a: (lambda cx, cy, w, h: ikon(a, cx - w / 2 + 90, cy, h * 0.75))
    sat = [["Cumartesi sabah", lambda cx, cy, w, h: ikon("salincak" if "salincak" in D else "top_oyuncak", cx - w / 2 + 80, cy, 100) + yazi(cx - w / 2 + 160, cy + 18, "parka gitmek", 52, anchor="start")],
           ["Cumartesi akşam", lambda cx, cy, w, h: ikon("kitap_acik", cx - w / 2 + 80, cy, 90) + yazi(cx - w / 2 + 160, cy + 18, "kitap okumak", 52, anchor="start")],
           ["Pazar", lambda cx, cy, w, h: ikon("mustakil_ev", cx - w / 2 + 80, cy, 100) + yazi(cx - w / 2 + 160, cy + 18, "dedemi ziyaret", 52, anchor="start")]]
    s.ekle(satir_tablo(100, 160, ["Gün", "Yapacağım şey"], [560, 880], sat, rh=180, hh=110, fs=52))
    s.ekle(kisi("ece_on_gosteren", 1430, 990, boy=340, ayna=True) if False else "")
    s.ekle(rect(100, 860, 1440, 90, "#FFFFFF", rx=14, sw=3), yazi(820, 922, "Ece her işi yaptıkça günlüğüne yazıyor.", 46, kalin=True, renk="#8A6100"))
    kaydet(s, "P11")

def P12():
    """Sokak: Kerem 'KÜTÜPHANE' tabelalı binaya giriyor; köşede evdeki not: 'Anne, ben ..... gittim.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sokak", h=1000))
    s.ekle(parca("kutuphane_bina", 1080, 900, yukseklik=560))
    s.ekle(rect(830, 250, 500, 100, "#2E7D4F", rx=12, sw=3), yazi(1080, 320, "KÜTÜPHANE", 64, kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("kerem_yan_yuruyen", 640, 990))
    s.ekle(kagit(40, 40, 620, 300, "#FFF6B8"), circle(350, 52, 16, P["kirmizi"], sw=2.5))
    s.ekle(yazi(80, 130, "Anne, ben", 60, anchor="start", kalin=True, renk="#1F3F8C"), bos_kutu(70, 170, 260, 100, "?", fs=64),
           yazi(350, 240, "gittim.", 60, anchor="start", kalin=True, renk="#1F3F8C"))
    kaydet(s, "P12")

def P13():
    """Masada armut; numaralı hece kartları 1 mut, 2 ka, 3 ar, 4 le; Yusuf bakıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(masa_genis(80, 640, 1100))
    s.ekle(parca("armut", 980, 645, yukseklik=230), ikon("sepet", 1120, 590, 120))
    for i, t in enumerate(["mut", "ka", "ar", "le"]):
        cx = 220 + (i % 2) * 330; cy = 210 + (i // 2) * 230
        s.ekle(kartx(cx, cy, t, fs=96, w=260, h=170, renk=KART_RENK[i]), no(cx - 120, cy - 80, i + 1, r=36))
    s.ekle(kisi("yusuf_on_gosteren", 1420, 990, ayna=True))
    kaydet(s, "P13")

def P14():
    """Mutfakta Ayşe süt içiyor; buzdolabında kelime kartları: Ayşe | süt | içti. | masa."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(rect(620, 60, 900, 920, "#EAF0F5", rx=30, sw=4), line(620, 300, 1520, 300, sw=4), rect(650, 330, 22, 140, P["gri"], rx=8, sw=2.5))
    for i, t in enumerate(["Ayşe", "süt", "içti.", "masa"]):
        cx = 870 + (i % 2) * 420; cy = 440 + (i // 2) * 230
        s.ekle(kartx(cx, cy, t, fs=84, w=330, h=150, renk=KART_RENK[i]))
    s.ekle(kisi("ayse_yan_yemek_yiyen" if False else "ayse_on_mutlu", 330, 990))
    s.ekle(ikon("sut_bardak", 470, 640, 110))
    kaydet(s, "P14")

def P15():
    """Karlı bahçe: Kerem ve Yusuf kardan adam yapmış; kar yağıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(rect(0, 0, 1600, 1000, "#DCE9F5", sw=0, extra='fill-opacity="0.55"'), rect(0, 780, 1600, 220, "#FFFFFF", sw=0))
    s.ekle(ellipse(800, 790, 900, 40, "#FFFFFF", sw=0))
    s.ekle(parca("kardan_adam", 780, 960, yukseklik=520))
    s.ekle(kisi("kerem_on_montlu_bereli", 330, 990), kisi("yusuf_on_montlu_bereli", 1270, 990))
    s.ekle(kar_yagisi())
    kaydet(s, "P15")

def P16():
    """Üç panel (karışık): 1 Yusuf çantasıyla okula yürüyor, 2 Yusuf yatakta uyuyor, 3 Yusuf dişlerini fırçalıyor."""
    s = Sahne(1600, 700)
    pw, ph = 500, 600
    ic1 = [kisi("yusuf_yan_yuruyen", 250, 590, boy=420), parca("okul", 420, 420, yukseklik=260)]
    ic2 = [parca("yatak_yan", 260, 590, genislik=440), kisi("yusuf_yan_uyuyan", 250, 470, boy=420),
           circle(420, 90, 40, "#FFF3B0", sw=2), circle(438, 80, 36, "#3A4470", sw=0)]
    ic3 = [parca("lavabo_cocuk", 330, 590, yukseklik=330), kisi("yusuf_on_dis_fircalayan", 150, 590, boy=420)]
    panel(s, 25, 50, pw, ph, ic1, ap="ap_sokak", numara=1)
    panel(s, 550, 50, pw, ph, ic2, ap="ap_yatak_oda", numara=2)
    panel(s, 1075, 50, pw, ph, ic3, ap="ap_salon", numara=3)
    kaydet(s, "P16")

def P17():
    """Mutfak: anne 'Ekmek ve süt al.' diyor; Kerem'in listesi: 1. ekmek, 2. (boş)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(kisi("anne_yan_gosteren", 330, 990))
    s.ekle(balon(380, 160, "Ekmek ve süt al.", 400, 420, fs=58))
    s.ekle(kisi("kerem_yan_duz", 1350, 990, ayna=True))
    s.ekle(kagit(720, 300, 520, 420, "#FFF6B8"), rect(720, 300, 520, 84, "#E9A400", sw=3), yazi(980, 360, "LİSTE", 54, kalin=True, renk="#FFFFFF"))
    s.ekle(yazi(770, 490, "1.", 64, anchor="start", kalin=True), yazi(850, 490, "ekmek", 70, anchor="start", renk="#1F3F8C"))
    s.ekle(yazi(770, 640, "2.", 64, anchor="start", kalin=True), bos_kutu(850, 560, 300, 110, "?", fs=70))
    s.ekle(ikon("ekmek", 600, 700, 110) if False else "")
    kaydet(s, "P17")

def P18():
    """Ece'nin defteri 'Kedim Pamuk': 1 Kedim beyaz ve tüylüdür. 2 Pamuk sütü çok sever. 3 Ben otobüsle okula giderim."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    d, h = defter_yazi(420, 60, 1140, ["1. Kedim turuncu ve tüylü.", "2. Pamuk sütü çok sever.", "3. Ben otobüsle okula giderim."],
                       fs=56, satir=140, baslik="Kedim Pamuk", bfs=60)
    s.ekle(d)
    s.ekle(kisi("ece_yan_oturan", 220, 995))
    s.ekle(parca("kedi", 900, 990, yukseklik=200), ikon("sut_bardak", 1100, 940, 90))
    kaydet(s, "P18")

def P19():
    """Sınıfın hava durumu çizelgesi: Pazartesi güneşli, Salı yağmurlu, Çarşamba bulutlu; Ayşe gösteriyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(60, 40, 1180, 900))
    s.ekle(rect(240, 70, 820, 96, "#FFFFFF", rx=14, sw=3), yazi(650, 138, "HAVA DURUMU ÇİZELGESİ", 50, kalin=True, renk="#1F4E8C"))
    for i, (g, k) in enumerate([("Pazartesi", "gunes"), ("Salı", "yagmur"), ("Çarşamba", "bulut")]):
        y = 200 + i * 240
        s.ekle(rect(110, y, 1080, 210, "#FFFFFF", rx=14, sw=3), yazi(150, y + 125, g, 64, anchor="start", kalin=True))
        cx, cy = 900, y + 105
        if k == "gunes": s.ekle(gunes(cx, cy, 52))
        elif k == "yagmur": s.ekle(bulut_c(cx, cy - 25, 1.0, "#B8C2CC"), damla_yagmur(cx - 70, cy + 20, 140, 50, n=7))
        else: s.ekle(bulut_c(cx - 50, cy, 0.9), bulut_c(cx + 60, cy + 10, 0.8))
    s.ekle(kisi("ayse_on_gosteren", 1420, 990, ayna=True))
    kaydet(s, "P19")

def P20():
    """Salonda nine Ece'ye hediye kutusu veriyor; Ece'nin balonu soru işaretli."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(kisi("nine_yan_gosteren", 1150, 990, ayna=True))
    s.ekle(ikon("hediye_kutusu", 880, 620, 170))
    s.ekle(kisi("ece_on_mutlu", 560, 990))
    s.ekle(balon(330, 300, "?", 500, 540, fs=110, kalin=True, dolgu="#FFF4C2"))
    s.ekle(ikon("balonlar", 1450, 300, 260))
    kaydet(s, "P20")

def P21():
    """Pazarda MANAV tabelalı tezgâh: portakallar; anne sepetine portakal koyuyor; Ayşe'nin günlük kartı: 'Annem manavdan ..... aldı.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sokak", h=1000))
    s.ekle(rect(80, 520, 820, 60, "#8A5A35", rx=8, sw=3), rect(110, 580, 760, 400, "#C99B6A", sw=3))
    s.ekle(rect(80, 200, 820, 30, "#D9574F", sw=3), rect(80, 230, 820, 50, "#FFFFFF", sw=3))
    for k in range(8): s.ekle(rect(80 + k * 102.5, 230, 51, 50, "#D9574F", sw=0))
    s.ekle(rect(110, 200, 18, 320, P["koyu_gri"], sw=2), rect(852, 200, 18, 320, P["koyu_gri"], sw=2))
    s.ekle(rect(300, 90, 380, 100, "#2E7D4F", rx=12, sw=3), yazi(490, 162, "MANAV", 66, kalin=True, renk="#FFFFFF"))
    for k in range(6): s.ekle(ikon("portakal", 200 + k * 110, 470 + (k % 2) * 10, 100))
    s.ekle(kisi("anne_yan_gosteren", 1080, 990, ayna=True), ikon("sepet", 960, 760, 130), kisi("ayse_yan_duz", 1450, 990, ayna=True))
    s.ekle(kagit(950, 40, 620, 280, "#FFFFFF"))
    s.ekle(yazi(985, 130, "Annem manavdan", 56, anchor="start", renk="#1F3F8C"), bos_kutu(985, 170, 280, 110, "?", fs=64),
           yazi(1285, 250, "aldı.", 56, anchor="start", renk="#1F3F8C"))
    kaydet(s, "P21")

def P22():
    """Tahtada 'top kelimesiyle cümle yaz'; Ayşe'nin kâğıdı 'Top kırmızıdır.', Kerem'in kâğıdı 'Kırmızı top.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(tahta(300, 50, 1000, 200, ["“top” kelimesiyle", "bir cümle yaz."], fs=60))
    for i, (ad_, t, k, kk) in enumerate([("Ayşe", "Top kırmızıdır.", "ayse", "ayse_on_gosteren"), ("Kerem", "Kırmızı top.", "kerem", "kerem_on_gosteren")]):
        x = 60 + i * 820
        s.ekle(kagit(x + 150, 330, 560, 200, "#FFFFFF"), yazi(x + 430, 455, t, 64, renk="#1F3F8C"))
        s.ekle(kisi(kk, x + 160 if i == 0 else x + 620, 990, boy=400, ayna=(i == 1)), ad(x + 430, 600, ad_, RENK[k], fs=52))
    s.ekle(parca("top_oyuncak", 800, 960, yukseklik=130))
    kaydet(s, "P22")

def P23():
    """Kerem'in kartı 'Kuş ağaçtaki yuvasında.'; üç panel: 1 kuş gökyüzünde uçuyor, 2 kuş ağaçtaki yuvada, 3 kuş yerde su içiyor."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#FFF7EA", sw=0))
    s.ekle(kagit(330, 30, 940, 150, "#FFF6B8"), yazi(800, 130, "Kuş ağaçtaki yuvasında.", 64, kalin=True, renk="#1F3F8C"))
    pw, ph = 480, 520
    ic1 = [bulut_c(110, 110, 0.9, "#FFFFFF"), parca("mustakil_ev", 250, 470, yukseklik=330), parca("serce", 250, 175, yukseklik=90)]
    ic2 = [parca("cinar", 240, 520, yukseklik=520), parca("yuva_yumurtali", 300, 300, yukseklik=80), parca("serce", 300, 250, yukseklik=90)]
    ic3 = [ellipse(260, 440, 120, 30, "#7FB8E6", sw=3), parca("serce", 200, 430, yukseklik=100, ayna=True)]
    for i, ic in enumerate([ic1, ic2, ic3]):
        _n[0] += 1
        x = 40 + i * 520; y = 250
        g = rect(0, 0, pw, ph, "#CFE8F7", sw=0) + rect(0, ph - 90, pw, 90, "#9CCB78", sw=0) + "".join(ic)
        s.ekle(kirp(f"q{_n[0]}", x, y, pw, ph, f'<g transform="translate({x},{y})">' + g + "</g>"), cerceve(x, y, pw, ph, renk=P["kontur"], sw=4), no(x + 42, y + 42, i + 1))
    s.ekle(kisi("kerem_on_gosteren", 1500, 995, boy=260) if False else "")
    kaydet(s, "P23")

def P24():
    """Buzdolabında üç not: 1 'Anne, parktayım.' 2 'Anne, Ayşe ile parktayım. Saat 5'te gelirim.' 3 'Anne, saat 5'te gelirim.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(rect(420, 30, 900, 950, "#EAF0F5", rx=30, sw=4), line(420, 250, 1320, 250, sw=4), rect(450, 120, 22, 100, P["gri"], rx=8, sw=2.5))
    notlar = [["Anne, parktayım."], ["Anne, Ayşe ile", "parktayım.", "Saat 5'te gelirim."], ["Anne, saat 5'te", "gelirim."]]
    yy = [60, 290, 660]; hh = [150, 330, 220]; renk = ["#FFF6B8", "#D8F0FF", "#FFE0E8"]
    for i, t in enumerate(notlar):
        s.ekle(kagit(560, yy[i], 700, hh[i], renk[i]), no(560, yy[i] + 10, i + 1, r=36))
        s.ekle(cok_satir(910, yy[i] + 90, t, 56, kalin=True, renk="#1F3F8C", lh=1.3))
    s.ekle(kisi("ece_yan_duz", 200, 990), ikon("top_oyuncak", 1450, 930, 110))
    kaydet(s, "P24")

def P25():
    """Kerem'in masasında karışık kartlar: sıcak | Kediler | uyudu. | bahçede; Kerem yazıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(masa_genis(80, 640, 1100))
    for i, (t, x, y, r) in enumerate([("sıcak", 300, 330, -6), ("Kediler", 720, 290, 5), ("uyudu.", 330, 520, 4), ("bahçede", 760, 520, -4)]):
        s.ekle(f'<g transform="rotate({r} {x} {y})">' + kartx(x, y, t, fs=72, w=390, h=150, renk=KART_RENK[i]) + "</g>")
    s.ekle(parca("kedi", 1050, 645, yukseklik=150), kisi("kerem_yan_duz", 1400, 990, ayna=True))
    kaydet(s, "P25")

def P26():
    """Yusuf'un defteri: 'Annemiçokseviyorum.' (bitişik); anne yanında."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    d, h = defter_yazi(440, 120, 1110, ["Annemiçokseviyorum."], fs=76, satir=200, baslik="Yusuf'un defteri", bfs=52)
    s.ekle(d)
    s.ekle(kisi("yusuf_yan_oturan", 200, 995), masa_genis(40, 830, 380), ikon("kalem", 260, 810, 40))
    s.ekle(parca("cicek_saksi_pembe", 1420, 990, yukseklik=220))
    kaydet(s, "P26")

def P27():
    """Resimli grafik 'En sevdiğimiz hayvan': kedi 5, köpek 3, kuş 2; Ayşe."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(800, 100, "SINIFIMIZIN EN SEVDİĞİ HAYVAN", 56, kalin=True, renk="#8A6100"))
    for i, (ad_, a, n) in enumerate([("kedi", "kedi", 5), ("köpek", "kopek", 3), ("kuş", "serce", 2)]):
        y = 260 + i * 210
        s.ekle(rect(80, y - 90, 1100, 180, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2.5))
        s.ekle(yazi(120, y + 20, ad_, 60, anchor="start", kalin=True), line(330, y - 80, 330, y + 80, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(yuz(410 + j * 150, y, 52))
    s.ekle(rect(240, 860, 560, 80, "#FFFFFF", rx=14, sw=3), yuz(300, 900, 30), yazi(350, 917, "= 1 öğrenci", 48, anchor="start", kalin=True))
    s.ekle(kisi("ayse_on_gosteren", 1400, 980, boy=480, ayna=True))
    kaydet(s, "P27")

def P28():
    """Üç panel: 1 Kerem dondurma alıyor, 2 dondurma yere düşmüş, 3 soru işaretli boş panel."""
    s = Sahne(1600, 700)
    pw, ph = 500, 600
    ic1 = [rect(280, 250, 220, 350, "#F7D9E3", sw=3), rect(280, 230, 220, 40, "#E8879C", sw=3), ikon("dondurma_koni", 390, 340, 140),
           kisi("kerem_yan_duz", 170, 590, boy=420)]
    ic2 = [kisi("kerem_yan_duz", 170, 590, boy=420), ellipse(370, 568, 90, 22, "#F9B6C4", sw=3),
           f'<g transform="rotate(110 380 520)">' + parca("dondurma_koni", 380, 520, yukseklik=190, capa="merkez") + "</g>"]
    ic3 = [rect(0, 0, pw, ph, "#FFF4C2", sw=0), yazi(250, 370, "?", 260, kalin=True, renk="#B04A2F")]
    for i, ic in enumerate([ic1, ic2, ic3]):
        panel(s, 25 + i * 525, 50, pw, ph, ic, ap="ap_park" if i < 2 else None, numara=i + 1)
    kaydet(s, "P28")

def P29():
    """Sınıfta doğum günü kutlaması: masada pasta, balonlar, konfeti; çocuklar ve öğretmen."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(ikon("bayrak_dizisi", 800, 90, 120) if "bayrak_dizisi" in D else "")
    s.ekle(masa_genis(450, 650, 700))
    s.ekle(parca("kek", 800, 655, yukseklik=200), ikon("hediye_kutusu", 560, 590, 110))
    s.ekle(ikon("balonlar", 200, 330, 330), ikon("konfeti", 1350, 220, 180))
    s.ekle(kisi("ece_on_mutlu", 330, 990, boy=400), kisi("kerem_on_ziplayan", 1250, 990, boy=420), kisi("ayse_on_el_sallayan", 1050, 990, boy=380),
           kisi("ogrt_k_on_duz", 1480, 990))
    kaydet(s, "P29")

def P30():
    """Ece'nin defteri: başlık satırı soru işaretli; 3 cümle köpeği Karabaş'ı anlatıyor; Ece ve köpek."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    d, h = defter_yazi(460, 50, 1100, ["Benim bir köpeğim var.", "Adı Karabaş.", "Onunla parkta koşarız."], fs=58, satir=150, baslik=" ", bfs=58)
    s.ekle(d, bos_kutu(760, 70, 540, 110, "?", fs=70))
    s.ekle(kisi("ece_yan_duz", 200, 990), parca("kopek", 330, 990, yukseklik=190) if False else parca("kopek", 1300, 990, yukseklik=200))
    kaydet(s, "P30")

def P31():
    """Ece'nin tebrik kartı: '24 Kasım' · 'Sevgili Öğretmenim,' · boş satır (?) · 'Ece'; Ece ve öğretmen."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    x, y, w, h = 440, 50, 760, 640
    s.ekle(rect(x + 10, y + 12, w, h, "#000000", rx=16, sw=0, extra='fill-opacity="0.18"'), rect(x, y, w, h, "#FFF7F0", rx=16, sw=4))
    s.ekle(f'<rect x="{x+24}" y="{y+24}" width="{w-48}" height="{h-48}" rx="12" fill="none" stroke="#E07A3F" stroke-width="6" stroke-dasharray="20 12"/>')
    s.ekle(yazi(x + w - 60, y + 110, "24 Kasım", 56, anchor="end", kalin=True, renk="#B04A2F"))
    s.ekle(yazi(x + 70, y + 230, "Sevgili Öğretmenim,", 62, anchor="start", renk="#1F3F8C"))
    s.ekle(bos_kutu(x + 70, y + 290, w - 140, 150, "?", fs=90))
    s.ekle(yazi(x + w - 70, y + 550, "Ece", 62, anchor="end", kalin=True, renk="#1F3F8C"))
    s.ekle(ikon("cicek_saksi_mor", x + 120, y + 540, 120))
    s.ekle(kisi("ece_on_gosteren", 250, 990, boy=420, ayna=True), kisi("ogrt_k_on_duz", 1420, 990))
    kaydet(s, "P31")

def P32():
    """Tahta: kelime kutusu 'sıcak · soğuk'; 1. Kışın hava ..... olur. 2. Yazın hava ..... olur. Solda kar, sağda güneş resmi."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(80, 40, 1440, 640))
    s.ekle(rect(480, 80, 640, 120, "#FFE9A8", rx=16, sw=3), yazi(650, 162, "sıcak", 66, kalin=True, renk="#B04A2F"), yazi(950, 162, "soğuk", 66, kalin=True, renk="#B04A2F"), line(800, 100, 800, 180, sw=3, color="#B04A2F"))
    for i, (t1, t2, ik) in enumerate([("1. Kışın hava", "olur.", "kar"), ("2. Yazın hava", "olur.", "gunes")]):
        y = 330 + i * 200
        s.ekle(yazi(330, y, t1, 64, anchor="start", renk="#1F3F8C"))
        x2 = 330 + olc(t1, 64) + 20
        s.ekle(bos_kutu(x2, y - 80, 260, 110, "", fs=60), yazi(x2 + 280, y, t2, 64, anchor="start", renk="#1F3F8C"))
        if ik == "kar": s.ekle(ikon("kar_tanesi", 190, y - 25, 130))
        else: s.ekle(gunes(190, y - 25, 44))
    s.ekle(kisi("ogrt_e_yan_gosteren", 1440, 990, ayna=True), kisi("yusuf_yan_oturan", 300, 1000, boy=330), kisi("ayse_yan_oturan", 650, 1000, boy=330))
    kaydet(s, "P32")

def P33():
    """Resimli kelime kâğıdı: 1 araba → 'araba', 2 elma → 'elma', 3 kalem → 'kalen'; Ece kontrol ediyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(kagit(60, 60, 1180, 620, "#FFFFFF"))
    s.ekle(yazi(650, 140, "Resmin adını yaz.", 56, kalin=True, renk="#8A6100"))
    for i, (a, t, g) in enumerate([("araba_kirmizi", "araba", True), ("elma", "elma", False), ("kalem", "kalen", False)]):
        cx = 260 + i * 390
        s.ekle(resimkart(cx, 330, a, i + 1, w=300, h=240, genis=g))
        s.ekle(line(cx - 140, 560, cx + 140, 560, sw=3, color="#9CC3E6"), yazi(cx, 545, t, 72, renk="#1F3F8C"))
    s.ekle(kisi("ece_yan_duz", 1420, 990, ayna=True), kisi("kerem_yan_oturan", 500, 1000, boy=330))
    kaydet(s, "P33")

def P34():
    """Sınıf görev çizelgesi: Pazartesi Kerem çiçek sulama; Salı Ayşe tahta silme; Çarşamba Yusuf çöp toplama."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F4FBF1", rx=20, sw=4))
    s.ekle(yazi(800, 105, "SINIF GÖREV ÇİZELGESİ", 60, kalin=True, renk="#2E7D4F"))
    sat = [["Pazartesi", "Kerem", lambda cx, cy, w, h: ikon("sulama_kabi", cx - w / 2 + 80, cy, 100) + yazi(cx - w / 2 + 160, cy + 18, "çiçek sulamak", 50, anchor="start")],
           ["Salı", "Ayşe", lambda cx, cy, w, h: ikon("silgi_kalem", cx - w / 2 + 80, cy, 80) + yazi(cx - w / 2 + 160, cy + 18, "tahta silmek", 50, anchor="start")],
           ["Çarşamba", "Yusuf", lambda cx, cy, w, h: ikon("cop_kutusu_sinif", cx - w / 2 + 80, cy, 100) + yazi(cx - w / 2 + 160, cy + 18, "çöp toplamak", 50, anchor="start")]]
    s.ekle(satir_tablo(70, 160, ["Gün", "Kim", "Görev"], [380, 320, 760], sat, rh=180, hh=110, fs=52, renk="#CDE8C0"))
    s.ekle(rect(260, 870, 1080, 80, "#FFFFFF", rx=14, sw=3), yazi(800, 925, "Görevini yapan, günlüğüne yazar.", 46, kalin=True, renk="#2E7D4F"))
    kaydet(s, "P34")

def P35():
    """Yusuf'un odası (kodla): yatakta oyuncak ayı, masada lamba ve kitaplar, yerde top; odada hiç saksı yok."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 700, "#F6EEDD", sw=0), rect(0, 700, 1600, 300, "#E3C79B", sw=0), line(0, 700, 1600, 700, sw=4))
    s.ekle(rect(620, 110, 360, 300, "#BFE3F7", sw=4), line(800, 110, 800, 410, sw=4), line(620, 260, 980, 260, sw=4), rect(600, 400, 400, 22, "#FFFFFF", sw=3))
    s.ekle(parca("yatak_yan", 1200, 960, genislik=720))
    s.ekle(parca("oyuncak_ayi", 1180, 690, yukseklik=190))
    s.ekle(masa_genis(80, 640, 480), parca("masa_lambasi", 200, 645, yukseklik=210), parca("kitap_yigini", 430, 645, yukseklik=110))
    s.ekle(parca("top_oyuncak", 760, 960, yukseklik=150))
    s.ekle(kisi("yusuf_on_gosteren", 560, 990, boy=360) if False else "")
    kaydet(s, "P35")

def P36():
    """Panoda dört hece kartı: ka, yık, lem, ba; Ece gösteriyor, Yusuf defterine yazıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(200, 40, 1200, 360))
    for i, t in enumerate(["ka", "yık", "lem", "ba"]):
        cx = 370 + i * 290
        s.ekle(kartx(cx, 220, t, fs=100, w=240, h=170, renk=KART_RENK[i]))
    s.ekle(kisi("ece_on_gosteren", 1420, 990, ayna=False))
    s.ekle(kisi("yusuf_yan_oturan", 500, 1000, boy=380), masa_genis(560, 780, 380), ikon("kitap_acik", 720, 770, 60))
    kaydet(s, "P36")

# ================================================================ OYSS GÖRSELLERİ
def P37():
    """Tahtada dört hece kartı: ma, ka, sa, lem; altta masa ve kalem resimleri."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(300, 50, 1220, 340))
    for i, t in enumerate(["ma", "ka", "sa", "lem"]):
        cx = 470 + i * 290
        s.ekle(kartx(cx, 220, t, fs=100, w=240, h=170, renk=KART_RENK[i]))
    s.ekle(masa_genis(560, 700, 560), parca("kalem", 840, 670, genislik=170, capa="merkez"), ikon("kalemlik", 1020, 640, 110))
    s.ekle(kisi("ogrt_k_yan_gosteren", 170, 990), kisi("kerem_yan_oturan", 1350, 1000, boy=380, ayna=True))
    kaydet(s, "P37")

def P38():
    """Okul bahçesinde Ece sulama kabıyla çiçekleri suluyor; Yusuf fidan dikiyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(rect(200, 800, 1200, 120, "#8A5A35", rx=20, sw=3))
    for k, a in enumerate(["cicek_saksi_sari", "cicek_saksi_pembe", "cicek_saksi_mor"]): s.ekle(parca(a, 420 + k * 230, 830, yukseklik=220))
    s.ekle(kisi("ece_yan_duz", 200, 990), ikon("sulama_kabi", 300, 640, 140), damla_yagmur(360, 660, 90, 80, n=6))
    s.ekle(parca("fidan", 1180, 830, yukseklik=280), kisi("yusuf_yan_egilmis", 1400, 990, ayna=True))
    kaydet(s, "P38")

def P39():
    """Üç panel: 1 Ayşe ile anne kek hamuru karıştırıyor, 2 anne keki fırına koyuyor, 3 aile masada kek yiyor."""
    s = Sahne(1600, 700)
    pw, ph = 500, 600
    kase = lambda x, y: ellipse(x, y, 90, 26, "#F5E9D3", sw=3) + path(f"M{x-90},{y} Q{x},{y+110} {x+90},{y}", "#BFDCEF", sw=3)
    ic1 = [masa_genis(60, 430, 380, bacak=170), kase(250, 420), parca("yumurta", 360, 430, yukseklik=60),
           kisi("anne_yan_duz", 420, 590, boy=470, ayna=True), kisi("ayse_yan_duz", 90, 590, boy=360)]
    ic2 = [rect(250, 250, 220, 340, "#9AA3AD", rx=10, sw=3), rect(275, 330, 170, 160, "#2B2B2B", rx=8, sw=3), rect(285, 340, 150, 140, "#E07A3F", rx=6, sw=0, extra='fill-opacity="0.6"'),
           kisi("anne_yan_gosteren", 140, 590, boy=470)]
    ic3 = [masa_genis(60, 440, 380, bacak=160), parca("kek", 250, 445, yukseklik=120), kisi("ayse_on_mutlu", 90, 590, boy=340), kisi("baba_on_duz", 430, 590, boy=470)]
    for i, ic in enumerate([ic1, ic2, ic3]):
        panel(s, 25 + i * 525, 50, pw, ph, ic, ap="ap_mutfak", numara=i + 1)
    kaydet(s, "P39")

def P40():
    """Davetiye: 'Sevgili Ayşe, Doğum günüme gel!' · Gün: Pazar · Saat: 14.00 · Yer: Park; Ayşe okuyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    k, hh = kart(380, 50, 860, "DAVETİYE", ["Sevgili Ayşe,", "Doğum günüme gel!", ("Gün:", "Pazar"), ("Saat:", "14.00"), ("Yer:", "Park")],
                 renk="#8A6BB8", fs=58, bfs=58)
    s.ekle(k, yazi(1180, 50 + hh - 30, "Kerem", 56, anchor="end", kalin=True, renk="#8A6BB8"))
    s.ekle(ikon("balonlar", 200, 330, 320), kisi("ayse_yan_yukari", 1400, 990, ayna=True))
    kaydet(s, "P40")

def P41():
    """Masada karışık kelime kartları: parkta | Yusuf | koştu. ; Yusuf parkta koşuyor (arka resim)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    s.ekle(kisi("yusuf_yan_kosan", 1300, 990))
    s.ekle(rect(60, 80, 900, 420, "#FFFFFF", rx=20, sw=4, extra='fill-opacity="0.95"'))
    for i, (t, x, y, r) in enumerate([("parkta", 280, 200, -5), ("Yusuf", 700, 200, 4), ("koştu.", 500, 390, -3)]):
        s.ekle(f'<g transform="rotate({r} {x} {y})">' + kartx(x, y, t, fs=84, w=350, h=150, renk=KART_RENK[i + 2]) + "</g>")
    kaydet(s, "P41")

def P42():
    """Kerem'in defteri iki cümle: 1 'bugün okulda resim yaptım' 2 'Ali ile topoynadık.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    d, h = defter_yazi(360, 60, 1200, ["1. bugün okulda resim yaptım", "2. Ali ile topoynadık."], fs=64, satir=170, baslik="Kerem'in defteri", bfs=54)
    s.ekle(d)
    s.ekle(kisi("kerem_yan_oturan", 190, 995), masa_genis(20, 830, 360), ikon("boya_kalemi", 200, 810, 60))
    kaydet(s, "P42")

def P43():
    """Karlı park: kardan adam, kartopu oynayan Kerem ve Ece, bereli Ayşe; kar yağıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    s.ekle(rect(0, 0, 1600, 1000, "#DCE9F5", sw=0, extra='fill-opacity="0.5"'), rect(0, 760, 1600, 240, "#FFFFFF", sw=0))
    s.ekle(parca("kardan_adam", 800, 940, yukseklik=440))
    s.ekle(kisi("kerem_on_montlu_bereli", 300, 990))
    s.ekle(kisi("ece_on_montlu_bereli", 1150, 990), kisi("ayse_on_montlu_bereli", 1430, 990, boy=400))
    s.ekle(kar_yagisi(seed=9))
    kaydet(s, "P43")

def P44():
    """Annenin notu: 'Kahvaltı için peynir, zeytin ve ekmek al.'; Kerem'in listesi: 1. peynir, 2. ?, 3. ?; market."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_market", h=1000))
    s.ekle(rect(0, 0, 1600, 1000, "#FFFFFF", sw=0, extra='fill-opacity="0.3"'))
    s.ekle(kagit(60, 50, 700, 300, "#FFF6B8"), cok_satir(410, 140, ["Kahvaltı için peynir,", "zeytin ve ekmek al.", "Annen"], 52, kalin=True, renk="#B04A2F"))
    s.ekle(kagit(820, 50, 520, 560, "#FFFFFF"), rect(820, 50, 520, 84, "#4A90C8", sw=3), yazi(1080, 110, "Kerem'in listesi", 48, kalin=True, renk="#FFFFFF"))
    s.ekle(yazi(860, 240, "1.", 60, anchor="start", kalin=True), yazi(940, 240, "peynir", 64, anchor="start", renk="#1F3F8C"))
    for j in range(2):
        s.ekle(yazi(860, 390 + j * 150, f"{j+2}.", 60, anchor="start", kalin=True), bos_kutu(940, 320 + j * 150, 300, 100, "?", fs=60))
    s.ekle(kisi("kerem_yan_duz", 330, 990), ikon("alisveris_sepeti", 520, 900, 140))
    kaydet(s, "P44")

def P45():
    """Yusuf'un hafta sonu çizelgesi: Cumartesi - dedemle balık tuttuk; Pazar - bisiklete bindim (resimli)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFF7F0", rx=20, sw=4))
    s.ekle(yazi(800, 105, "YUSUF'UN HAFTA SONU", 60, kalin=True, renk="#B04A2F"))
    for i, (g, ikonlar) in enumerate([("Cumartesi", [("dede_on_duz", 240), ("balik", 120)]), ("Pazar", [("bisiklet", 200), ("ap_park", 0)])]):
        y = 190 + i * 370
        s.ekle(rect(80, y, 1440, 330, "#FFFFFF", rx=16, sw=3), rect(80, y, 380, 330, "#FFD9C2", rx=16, sw=3))
        s.ekle(yazi(270, y + 185, g, 64, kalin=True))
        if i == 0:
            s.ekle(parca("dede_on_duz", 640, y + 320, yukseklik=290), parca("yusuf_on_mutlu", 830, y + 320, yukseklik=230), parca("fidan", 1080, y + 320, yukseklik=270), ikon("sulama_kabi", 1330, y + 250, 120))
        else:
            s.ekle(parca("yusuf_yan_bisiklette", 900, y + 320, yukseklik=290), parca("cinar", 1300, y + 320, yukseklik=290), parca("cinar", 620, y + 320, yukseklik=250))
    kaydet(s, "P45")

def P46():
    """Üç panel: 1 Ece uçurtma uçuruyor, 2 uçurtma ağaca takılmış, 3 soru işaretli boş panel."""
    s = Sahne(1600, 700)
    pw, ph = 500, 600
    ic1 = [kisi("ece_yan_yukari", 130, 590, boy=380), line(170, 330, 380, 140, sw=3), parca("ucurtma", 400, 170, yukseklik=160, capa="merkez")]
    ic2 = [parca("cinar", 330, 590, yukseklik=500), f'<g transform="rotate(25 350 170)">' + parca("ucurtma", 350, 170, yukseklik=150, capa="merkez") + "</g>",
           kisi("ece_on_uzgun", 110, 590, boy=380)]
    ic3 = [rect(0, 0, pw, ph, "#FFF4C2", sw=0), yazi(250, 370, "?", 260, kalin=True, renk="#B04A2F")]
    for i, ic in enumerate([ic1, ic2, ic3]):
        panel(s, 25 + i * 525, 50, pw, ph, ic, ap="ap_park" if i < 2 else None, numara=i + 1)
    kaydet(s, "P46")

if __name__ == "__main__":
    ad_ = sys.argv[1:] or sorted(k for k in globals() if re.fullmatch(r"P\d\d", k))
    for k in ad_: globals()[k]()
