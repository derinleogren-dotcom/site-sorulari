"""T.Y.1.3 (Türkçe 1, yazma kuralları) · yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod), 19.12.2026.
Her görsel sette yalnız bir soruda kullanılır. Hece, kelime, balon ve tablo yazıları görselin içine kodla yazılır.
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
KOD = "T.Y.1.3"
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



# ---------------------------------------------------------------- T.Y.1.3 ek yardımcılar
MAVI_YAZI = "#1F3F8C"
def el(x, y, t, fs=64, anchor="start", renk=MAVI_YAZI, kalin=False, extra=""):
    """Çocuk yazısı (mavi kalem)."""
    return yazi(x, y, t, fs, anchor=anchor, kalin=kalin, renk=renk, extra=extra)

def soluk(op=0.45):
    return rect(0, 0, 1600, 1000, "#FFFFFF", sw=0, extra=f'fill-opacity="{op}"')

def buzdolabi(x, y, w, h):
    o = rect(x + 10, y + 12, w, h, "#000000", rx=24, sw=0, extra='fill-opacity="0.12"')
    o += rect(x, y, w, h, "#F4F7FA", rx=24, sw=4) + line(x, y + h * 0.36, x + w, y + h * 0.36, sw=4)
    o += rect(x + w - 50, y + 60, 18, 120, "#B8C2CC", rx=8, sw=3) + rect(x + w - 50, y + h * 0.36 + 50, 18, 160, "#B8C2CC", rx=8, sw=3)
    return o

def satirli_kagit(x, y, w, h, n=3, ust=120, ara=150, kenar=True, renk="#FFFFFF", yardimci=False):
    """Çizgili kâğıt; satır taban çizgileri listesi döner."""
    o = kagit(x, y, w, h, renk)
    tabanlar = []
    for i in range(n):
        yy = y + ust + i * ara
        if yardimci:
            o += line(x + 20, yy - 70, x + w - 20, yy - 70, sw=2, color="#9CC3E6")
            o += line(x + 20, yy - 35, x + w - 20, yy - 35, sw=2, color="#9CC3E6", extra='stroke-dasharray="12 10"')
        o += line(x + 20, yy, x + w - 20, yy, sw=3, color="#6FA3D6")
        tabanlar.append(yy)
    if kenar: o += line(x + 80, y + 10, x + 80, y + h - 10, sw=3, color="#E8879C")
    return o, tabanlar

def masa_ust(x, y, w, h=60, renk=None):
    return rect(x, y, w, h, renk or P["ahsap"], rx=8, sw=3) + rect(x, y + h, w, 18, "#8A5A35", sw=3)

def tent_kart(cx, taban, t, fs=60, renk="#FFFFFF", yazi_renk=MAVI_YAZI):
    w = olc(t, fs) + 70; h = fs * 1.7
    return (poly([(cx - w / 2, taban), (cx + w / 2, taban), (cx + w / 2 - 14, taban - h), (cx - w / 2 + 14, taban - h)], renk, sw=3.5)
            + yazi(cx, taban - h * 0.32, t, fs, renk=yazi_renk))

def ayna_yazi(cx, y, t, fs, renk=MAVI_YAZI):
    """Ayna görüntüsü (sağdan sola) yazı."""
    return f'<g transform="translate({f(2*cx)},0) scale(-1,1)">' + yazi(cx, y, t, fs, renk=renk) + '</g>'


# ================================================================ TEST GÖRSELLERİ
def P01():
    """Üç defter kapağı: 1 'ece', 2 'Kerem', 3 'aYşe'; öğretmen gösteriyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.5))
    s.ekle(masa_ust(40, 820, 1180))
    for i, (renk, ad_) in enumerate([("#D9574F", "ece"), ("#4A90C8", "Kerem"), ("#5E9E52", "aYşe")]):
        x = 90 + i * 380
        s.ekle(rect(x + 10, 312, 320, 500, "#000000", rx=14, sw=0, extra='fill-opacity="0.18"'), rect(x, 300, 320, 500, renk, rx=14, sw=4))
        for k in range(8): s.ekle(circle(x + 22, 340 + k * 58, 9, "#DDDDDD", sw=2))
        s.ekle(rect(x + 45, 360, 250, 150, "#FFFFFF", rx=12, sw=3), line(x + 70, 470, x + 270, 470, sw=2, color="#9CC3E6"))
        s.ekle(el(x + 170, 460, ad_, 66, anchor="middle"))
        s.ekle(ikon("boya_kalemi" if i == 1 else ("elma" if i == 0 else "yildiz"), x + 170, 650, 150))
        s.ekle(no(x + 40, 290, i + 1, r=40))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1420, 990, ayna=True))
    kaydet(s, "P01")

def P02():
    """Tahtada 'Kedi süt içti' (nokta yok); Kerem tahtada, öğretmen yanında."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.3))
    s.ekle(tahta(280, 70, 1040, 330, [], fs=10))
    s.ekle(yazi(800, 270, "Kedi süt içti", 110, renk="#FFFFFF"))
    s.ekle(kisi("kerem_yan_yukari", 300, 990))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1330, 990, ayna=True))
    s.ekle(kisi("ece_yan_oturan", 760, 995), kisi("yusuf_yan_oturan", 990, 995))
    kaydet(s, "P02")

def P03():
    """Defter sayfası; dolu iki satır, üçüncü satırda numaralı üç yıldız (1 kenar çizgisinin yanında)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.4))
    k, tb = satirli_kagit(360, 50, 1180, 720, n=4, ust=170, ara=160)
    s.ekle(k)
    s.ekle(el(470, tb[0] - 14, "Bugün okula erken geldim.", 66))
    s.ekle(el(470, tb[1] - 14, "Öğretmenime günaydın dedim.", 66))
    for i, x in enumerate([500, 950, 1440]):
        s.ekle(yildiz(x, tb[2] - 50, 46), no(x, tb[2] + 60, i + 1, r=36))
    s.ekle(kisi("yusuf_yan_oturan", 180, 995))
    s.ekle(masa_ust(300, 800, 1300))
    kaydet(s, "P03")

def P04():
    """Mutfak; buzdolabında Kerem'in notu: 'ben parka gittim.' / 'ali ile oynuyorum.' / Kerem."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000), soluk(0.35))
    s.ekle(buzdolabi(420, 40, 760, 950))
    s.ekle(kagit(450, 150, 640, 420, "#FFF6B8"), circle(770, 160, 22, P["kirmizi"], sw=3))
    s.ekle(el(495, 290, "ben parka gittim.", 60))
    s.ekle(el(495, 410, "ali ile oynuyorum.", 60))
    s.ekle(el(1060, 520, "Kerem", 58, anchor="end"))
    s.ekle(kisi("anne_yan_duz", 1360, 990, ayna=True))
    s.ekle(ikon("elma", 560, 700, 110), ikon("muz", 760, 720, 110))
    kaydet(s, "P04")

def P05():
    """Üç çocuğun çizgili kâğıdına yazdığı a: Ece (çizginin üstünde havada), Kerem (çizginin altında), Yusuf (çizgide)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.55))
    konum = {"Ece": -60, "Kerem": 70, "Yusuf": 0}
    for i, (a, dy) in enumerate(konum.items()):
        x = 60 + i * 520
        s.ekle(kagit(x, 50, 460, 420))
        taban = 330
        s.ekle(line(x + 20, taban - 150, x + 440, taban - 150, sw=3, color="#6FA3D6"),
               line(x + 20, taban - 75, x + 440, taban - 75, sw=2.5, color="#9CC3E6", extra='stroke-dasharray="14 10"'),
               line(x + 20, taban, x + 440, taban, sw=4, color="#D9574F"))
        for j, xx in enumerate([x + 120, x + 230, x + 340]):
            s.ekle(yazi(xx, taban + dy, "a", 150, renk=MAVI_YAZI))
        kk = a.lower()
        s.ekle(kisi(f"{kk}_on_duz", x + 230, 990, boy=420))
        s.ekle(ad(x + 230, 490, a, RENK[kk], fs=50))
    kaydet(s, "P05")

def P06():
    """Buzdolabında harf mıknatısları: A a, E e, D ?; tezgâhta numaralı b, d, p."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000), soluk(0.35))
    s.ekle(buzdolabi(330, 30, 700, 960))
    renkler = ["#D9574F", "#4A90C8", "#5E9E52"]
    for i, (b, k) in enumerate([("A", "a"), ("E", "e"), ("D", None)]):
        y = 160 + i * 150
        s.ekle(miknatis(520, y + 40, b, renkler[i], fs=120))
        if k: s.ekle(miknatis(760, y + 40, k, renkler[i], fs=120))
        else: s.ekle(rect(700, y - 70, 130, 130, "#FFF4C2", rx=16, sw=4), yazi(765, y + 30, "?", 100, kalin=True))
    s.ekle(rect(1080, 640, 480, 60, P["ahsap"], rx=8, sw=3), rect(1080, 700, 480, 300, "#C99B6A", sw=3))
    for i, t in enumerate(["b", "d", "p"]):
        x = 1160 + i * 160
        s.ekle(miknatis(x, 590, t, "#E9A400", fs=120), no(x - 40, 470, i + 1, r=34))
    s.ekle(kisi("ece_yan_gosteren" if "ece_yan_gosteren" in D else "ece_on_gosteren", 180, 990))
    kaydet(s, "P06")

def P07():
    """Davetiye: 1 'Sevgili Ayşe,' 2 'Yarın doğum günüm var.' 3 'seni bekliyorum.' — Ece."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.35))
    x, y, w, h = 310, 40, 990, 760
    s.ekle(rect(x + 10, y + 12, w, h, "#000000", rx=20, sw=0, extra='fill-opacity="0.18"'), rect(x, y, w, h, "#FFF8EE", rx=20, sw=4))
    s.ekle(rect(x, y, w, 120, "#E07A3F", rx=20, sw=4), rect(x + 2, y + 90, w - 4, 30, "#E07A3F", sw=0), line(x, y + 120, x + w, y + 120, sw=4))
    s.ekle(yazi(x + w / 2, y + 85, "DAVETİYE", 66, kalin=True, renk="#FFFFFF"))
    for i, t in enumerate(["Sevgili Ayşe,", "Yarın doğum günüm var.", "seni bekliyorum."]):
        yy = y + 260 + i * 140
        s.ekle(no(x + 70, yy - 22, i + 1, r=34), el(x + 130, yy, t, 62), line(x + 120, yy + 20, x + w - 40, yy + 20, sw=2, color="#E0C9A8"))
    s.ekle(el(x + w - 60, y + h - 50, "Ece", 64, anchor="end"))
    s.ekle(ikon("balonlar", 180, 400, 330), ikon("hediye_kutusu", 1420, 820, 170))
    s.ekle(kisi("ece_on_duz", 170, 990, boy=360), kisi("ayse_yan_duz", 1450, 990, boy=380, ayna=True) if False else "")
    kaydet(s, "P07")

def P08():
    """Tahtada 'bugün hava güzel.'; Ece: 'Cümle büyük harfle başlamış.' Yusuf: 'Cümlenin sonunda nokta var.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.3))
    s.ekle(tahta(330, 40, 940, 220, [], fs=10))
    s.ekle(yazi(800, 185, "bugün hava güzel.", 96, renk="#FFFFFF"))
    s.ekle(kisi("ece_yan_oturan", 300, 995), ad(300, 492, "Ece", RENK["ece"], fs=46))
    s.ekle(kisi("yusuf_yan_oturan", 1300, 995, ayna=True), ad(1300, 492, "Yusuf", RENK["yusuf"], fs=46))
    s.ekle(balon(400, 385, "Cümle büyük harfle\nbaşlamış.", 330, 488, fs=46))
    s.ekle(balon(1200, 385, "Cümlenin sonunda\nnokta var.", 1270, 488, fs=46))
    kaydet(s, "P08")

def P09():
    """Üç küçük defter: 'köpek' satıra sığmıyor. 1 sıkıştırılmış, 2 alt satıra yazılmış, 3 kenardan aşağı."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.55))
    for i in range(3):
        x = 40 + i * 520
        k, tb = satirli_kagit(x, 60, 490, 520, n=3, ust=170, ara=140, kenar=True)
        s.ekle(k, no(x + 30, 60, i + 1, r=38))
        if i == 0:
            s.ekle(el(x + 92, tb[0] - 12, "Bahçede bir köp", 46))
            s.ekle(el(x + 92, tb[1] - 12, "ek var.", 46))
        elif i == 1:
            s.ekle(el(x + 92, tb[0] - 12, "Bahçede bir", 46))
            s.ekle(el(x + 92, tb[1] - 12, "köpek var.", 46))
        else:
            s.ekle(el(x + 92, tb[0] - 12, "Bahçede bir", 46))
            for j, ch in enumerate("köpek"):
                s.ekle(el(x + 455, tb[0] - 12 + j * 50, ch, 46, anchor="middle"))
            s.ekle(el(x + 92, tb[1] - 12, "var.", 46))
    s.ekle(kisi("ayse_yan_oturan", 800, 995))
    s.ekle(masa_ust(560, 880, 520, h=40))
    kaydet(s, "P09")

def P10():
    """Panoda 'SINIF KURALLARIMIZ' afişi: 1 Sırayla konuşuruz. 2 Sınıfı temiz tutarız. 3 Kitaplarımızıkoruruz."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.35))
    s.ekle(pano(250, 40, 1100, 640))
    k, hh = kart(320, 90, 960, "SINIF KURALLARIMIZ", ["", "", ""], renk="#5E9E52", fs=60, bfs=58)
    s.ekle(k)
    for i, t in enumerate(["Sırayla konuşuruz.", "Sınıfı temiz tutarız.", "Kitaplarımızıkoruruz."]):
        yy = 90 + 99 + 26 + (i + 0.72) * 90 + 20
        s.ekle(no(380, yy - 20, i + 1, r=32), el(440, yy, t, 60))
    s.ekle(kisi("ayse_arka", 520, 1000, boy=380), kisi("yusuf_arka", 1080, 1000, boy=380))
    kaydet(s, "P10")

def P11():
    """Tahtada örnek 'Ali topu at.'; Ece 'Ali topu at.', Kerem 'ali topu at.', Yusuf 'Ali topu at' kâğıtları."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    s.ekle(tahta(500, 30, 600, 170, [], fs=10), yazi(800, 145, "Ali topu at.", 80, renk="#FFFFFF"))
    for i, (a, t) in enumerate([("Ece", "Ali topu at."), ("Kerem", "ali topu at."), ("Yusuf", "Ali topu at")]):
        x = 50 + i * 520
        k, tb = satirli_kagit(x, 330, 460, 260, n=1, ust=160, ara=0, kenar=False)
        s.ekle(k, el(x + 50, tb[0] - 14, t, 68))
        kk = a.lower()
        s.ekle(ad(x + 230, 260, a, RENK[kk], fs=50))
        s.ekle(kisi(f"{kk}_on_duz", x + 230, 995, boy=330))
    kaydet(s, "P11")

def P12():
    """Ece'nin kartpostalı (arka yüz): 'ankara çok güzel.' + pul; öğretmen soru işaretli balon."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.4))
    x, y, w, h = 380, 40, 900, 500
    s.ekle(rect(x + 10, y + 12, w, h, "#000000", rx=12, sw=0, extra='fill-opacity="0.18"'), rect(x, y, w, h, "#FFFDF4", rx=12, sw=4))
    s.ekle(line(x + w * 0.58, y + 40, x + w * 0.58, y + h - 40, sw=3, color="#B8A98A"))
    s.ekle(rect(x + w - 170, y + 40, 130, 150, "#E8879C", rx=6, sw=3), rect(x + w - 155, y + 55, 100, 120, "#FFFFFF", rx=4, sw=2),
           ikon("leylek", x + w - 105, y + 115, 95))
    for j in range(3): s.ekle(line(x + w * 0.62, y + 290 + j * 80, x + w - 40, y + 290 + j * 80, sw=3, color="#B8A98A"))
    s.ekle(el(x + 50, y + 200, "ankara", 70), el(x + 50, y + 300, "çok güzel.", 70), el(x + 50, y + 430, "Ece", 60))
    s.ekle(kisi("ece_on_duz", 220, 995, boy=380))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1420, 990, ayna=True))
    s.ekle(balon(1170, 680, "?", 1385, 650, fs=96, kalin=True, dolgu="#FFF4C2", pad=34))
    kaydet(s, "P12")

def P13():
    """Kerem'in günlüğü: 'Bugün parka gittim' / 'Topla oynadım.' / 'Eve geç döndüm'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_yatak_oda", h=1000), soluk(0.35))
    k, tb = satirli_kagit(420, 40, 1100, 720, n=4, ust=230, ara=140)
    s.ekle(k, yazi(970, 140, "Günlüğüm", 66, kalin=True, renk="#B04A2F"))
    for i, t in enumerate(["Bugün parka gittim", "Topla oynadım.", "Eve geç döndüm"]):
        s.ekle(el(530, tb[i] - 14, t, 68))
    s.ekle(kisi("kerem_yan_oturan", 230, 995))
    s.ekle(masa_ust(380, 800, 1220), ikon("masa_lambasi", 1450, 790, 220))
    kaydet(s, "P13")

def P14():
    """Masada numaralı üç kart: 'A a', 'M n', 'E e'; Ayşe eşleştiriyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    s.ekle(masa_ust(60, 700, 1180, h=70))
    for i, (b, k) in enumerate([("A", "a"), ("M", "n"), ("E", "e")]):
        cx = 260 + i * 390
        s.ekle(rect(cx - 160 + 8, 220 + 10, 320, 420, "#000000", rx=20, sw=0, extra='fill-opacity="0.15"'), rect(cx - 160, 220, 320, 420, "#FFFFFF", rx=20, sw=5, extra=f'style="stroke:{KART_RENK[i]}"'))
        s.ekle(yazi(cx - 65, 470, b, 150, kalin=True, renk=KART_RENK[i]), yazi(cx + 75, 470, k, 150, kalin=True, renk=KART_RENK[i]))
        s.ekle(no(cx - 150, 225, i + 1, r=40))
    s.ekle(kisi("ayse_yan_gosteren" if "ayse_yan_gosteren" in D else "ayse_on_gosteren", 1420, 995))
    kaydet(s, "P14")

def P15():
    """Kontrol listesi: kurallar × Ece/Kerem; Kerem boşluk satırında çarpı."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.6))
    x, y = 360, 40; cw = [720, 230, 230]; rh = 175; hh = 120
    W = sum(cw)
    s.ekle(rect(x + 10, y + 12, W, hh + 3 * rh, "#000000", rx=16, sw=0, extra='fill-opacity="0.15"'), rect(x, y, W, hh + 3 * rh, "#FFFFFF", rx=16, sw=4))
    s.ekle(rect(x, y, W, hh, "#8A6BB8", rx=16, sw=4), rect(x + 2, y + hh - 20, W - 4, 20, "#8A6BB8", sw=0))
    basl = ["Yazma kuralı", "Ece", "Kerem"]
    xx = x
    for j, b in enumerate(basl):
        s.ekle(yazi(xx + cw[j] / 2, y + 80, b, 54, kalin=True, renk="#FFFFFF"))
        if j: s.ekle(line(xx, y, xx, y + hh + 3 * rh, sw=4))
        xx += cw[j]
    kurallar = [["Büyük harfle", "başladım."], ["Kelimeler arasında", "boşluk bıraktım."], ["Sonuna nokta", "koydum."]]
    isaret = [(1, 1), (1, 0), (1, 1)]
    for i, kr in enumerate(kurallar):
        ry = y + hh + i * rh
        s.ekle(line(x, ry, x + W, ry, sw=4))
        s.ekle(cok_satir(x + 30, ry + 75, kr, 50, anchor="start"))
        for j, v in enumerate(isaret[i]):
            cx = x + cw[0] + cw[1] * j + cw[1] / 2
            s.ekle(tik(cx, ry + rh / 2, 1.3) if v else carpi(cx, ry + rh / 2, 1.3))
    s.ekle(kisi("ogrt_k_yan_gosteren", 180, 990))
    s.ekle(kisi("ece_on_duz", 1080, 995, boy=300), kisi("kerem_on_duz", 1320, 995, boy=300))
    kaydet(s, "P15")

def P16():
    """l harfi çalışma kâğıdı: başlama noktası ve yön okları. 1 aşağıdan yukarı, 2 yukarıdan aşağı (doğru), 3 ortadan iki yöne."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.5))
    s.ekle(kagit(330, 30, 1240, 760))
    # lejant
    s.ekle(circle(420, 110, 26, "#2E8B3E", sw=3), yazi(470, 127, "başla", 50, anchor="start"))
    s.ekle(ok(680, 110, 820, 110, renk=P["kirmizi"], k=9, uc=34), yazi(850, 127, "yön", 50, anchor="start"))
    for i in range(3):
        x = 380 + i * 400; top, bot = 260, 700
        s.ekle(rect(x, 200, 340, 560, "#F7FBFF", rx=16, sw=3))
        s.ekle(line(x + 15, top, x + 325, top, sw=2, color="#9CC3E6"), line(x + 15, bot, x + 325, bot, sw=3, color="#6FA3D6"))
        cx = x + 130
        s.ekle(f'<line x1="{cx}" y1="{top+10}" x2="{cx}" y2="{bot}" stroke="#B8C2CC" stroke-width="34" stroke-linecap="round"/>')
        ax = x + 240
        if i == 0:
            s.ekle(circle(cx, bot - 5, 26, "#2E8B3E", sw=3), ok(ax, bot - 20, ax, top + 30, renk=P["kirmizi"], k=9, uc=36))
        elif i == 1:
            s.ekle(circle(cx, top + 15, 26, "#2E8B3E", sw=3), ok(ax, top + 30, ax, bot - 20, renk=P["kirmizi"], k=9, uc=36))
        else:
            mid = (top + bot) / 2
            s.ekle(circle(cx, mid, 26, "#2E8B3E", sw=3), ok(ax, mid, ax, top + 30, renk=P["kirmizi"], k=9, uc=36), ok(ax, mid, ax, bot - 20, renk=P["kirmizi"], k=9, uc=36))
        s.ekle(no(x + 10, 200, i + 1, r=38))
    s.ekle(kisi("kerem_yan_oturan", 170, 995))
    s.ekle(masa_ust(300, 830, 1300, h=50))
    kaydet(s, "P16")

def P17():
    """Kerem'in kâğıdı: balon 'dalon', kedi 'kedi', elma 'elma'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    s.ekle(kagit(60, 40, 1140, 720))
    for i, (a, t) in enumerate([("balon", "dalon"), ("kedi", "kedi"), ("elma", "elma")]):
        cx = 250 + i * 380
        s.ekle(resimkart(cx, 270, a, i + 1, w=300, h=330))
        s.ekle(line(cx - 150, 640, cx + 150, 640, sw=3, color="#6FA3D6"), el(cx, 620, t, 84, anchor="middle"))
    s.ekle(kisi("kerem_yan_duz", 1400, 995, ayna=True))
    kaydet(s, "P17")

def P18():
    """Yusuf'un defteri: 1 'kalem' düzgün, 2 'k a l e m' aralıklı, 3 boyları karışık."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.4))
    k, tb = satirli_kagit(360, 40, 1180, 740, n=3, ust=230, ara=220)
    s.ekle(k)
    s.ekle(no(300, tb[0] - 40, 1, r=38), no(300, tb[1] - 40, 2, r=38), no(300, tb[2] - 40, 3, r=38))
    s.ekle(el(480, tb[0] - 8, "kalem", 110))
    xx = 480
    for ch in "kalem":
        s.ekle(el(xx, tb[1] - 8, ch, 110)); xx += olc(ch, 110) + 95
    xx = 480
    for ch, fs in zip("kalem", [150, 56, 130, 60, 160]):
        s.ekle(el(xx, tb[2] - 8, ch, fs)); xx += olc(ch, fs) + 6
    s.ekle(kisi("yusuf_yan_oturan", 150, 995))
    s.ekle(masa_ust(300, 840, 1300, h=50), ikon("kalem", 1420, 900, 90))
    kaydet(s, "P18")

def P19():
    """Tahtada 'ece ve yusuf bahçede.'; Kerem yazmış, öğretmen bakıyor; pencereden bahçe."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.3))
    s.ekle(tahta(260, 50, 1080, 250, [], fs=10), yazi(800, 210, "ece ve yusuf bahçede.", 88, renk="#FFFFFF"))
    s.ekle(kisi("kerem_yan_yukari", 380, 990))
    s.ekle(kisi("ogrt_e_yan_gosteren", 1330, 990, ayna=True))
    s.ekle(kisi("ayse_yan_oturan", 820, 995))
    kaydet(s, "P19")

def P20():
    """Sınıf askılığı: 1 'Kerem', 2 'Ece', 3 'yusuf' etiketleri, askılarda çanta ve mont."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#F3E9D8", sw=0), rect(0, 820, 1600, 180, "#D9C3A0", sw=0), line(0, 820, 1600, 820, sw=3))
    s.ekle(rect(80, 180, 1440, 90, P["ahsap"], rx=10, sw=3))
    for i, (t, esya) in enumerate([("Kerem", "okul_cantasi"), ("Ece", "mont"), ("yusuf", "okul_cantasi")]):
        cx = 330 + i * 470
        s.ekle(rect(cx - 150, 60, 300, 100, "#FFFFFF", rx=12, sw=3), el(cx, 132, t, 64, anchor="middle"))
        s.ekle(no(cx - 160, 60, i + 1, r=34))
        s.ekle(circle(cx, 240, 18, "#9AA3AD", sw=3), path(f"M{cx},{240} q0,50 30,50", "none", sw=6))
        s.ekle(parca(esya, cx, 600, yukseklik=340))
    s.ekle(kisi("ayse_yan_duz", 1450, 995, boy=380, ayna=True))
    kaydet(s, "P20")

def P21():
    """Tahtada karışık sırada üç kart: 1 'Sonuna nokta koy.' 2 'Büyük harfle başla.' 3 'Kelimeleri ayırarak yaz.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.3))
    s.ekle(beyaz_tahta(120, 40, 1360, 470))
    kartlar = [(["Sonuna", "nokta koy."], "."), (["Büyük harfle", "başla."], "B"), (["Kelimeleri", "ayırarak yaz."], "a  b")]
    for i, (sat, ik) in enumerate(kartlar):
        x = 170 + i * 445
        s.ekle(rect(x + 6, 78, 410, 400, "#000000", rx=18, sw=0, extra='fill-opacity="0.15"'), rect(x, 70, 410, 400, "#FFFFFF", rx=18, sw=5, extra=f'style="stroke:{KART_RENK[i]}"'))
        s.ekle(circle(x + 205, 200, 26, KART_RENK[i], sw=0) if ik == "." else yazi(x + 205, 230, ik, 120, kalin=True, renk=KART_RENK[i]))
        s.ekle(cok_satir(x + 205, 340, sat, 46, kalin=True))
        s.ekle(no(x + 10, 75, i + 1, r=36))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 990))
    s.ekle(kisi("ece_yan_oturan", 900, 995, ayna=True), kisi("kerem_yan_oturan", 1250, 995, ayna=True))
    kaydet(s, "P21")

def P22():
    """Pano: 'Noktayı unuttum!' resimli grafik; Ece 1, Kerem 4, Ayşe 2, Yusuf 3 kırmızı daire."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.35))
    s.ekle(pano(300, 30, 1000, 760))
    s.ekle(rect(360, 70, 880, 100, "#D9574F", rx=14, sw=3), yazi(800, 140, "Noktayı unuttum!", 60, kalin=True, renk="#FFFFFF"))
    for i, (a, n) in enumerate([("Ece", 1), ("Kerem", 4), ("Ayşe", 2), ("Yusuf", 3)]):
        y = 200 + i * 140
        s.ekle(rect(360, y, 880, 120, "#FFFFFF", rx=12, sw=3), yazi(390, y + 80, a, 56, anchor="start", kalin=True, renk=RENK[a.lower().replace("ş", "s")]))
        for j in range(n): s.ekle(circle(680 + j * 130, y + 60, 44, P["kirmizi"], sw=3))
    s.ekle(rect(360, 770, 880, 0.1, "#FFFFFF", sw=0))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1460, 990, ayna=True), kisi("kerem_on_duz", 170, 995, boy=380))
    kaydet(s, "P22")

def P23():
    """Ayşe'nin defteri: satır başları; 2. satır ortadan başlamış."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.4))
    k, tb = satirli_kagit(380, 40, 1160, 740, n=4, ust=200, ara=150)
    s.ekle(k, yazi(960, 120, "Kedim", 60, kalin=True, renk="#B04A2F"))
    for i, (t, x0) in enumerate([("Bir kedim var.", 485), ("Adı Pamuk.", 900), ("Pamuk süt içer.", 485)]):
        s.ekle(no(330, tb[i] - 30, i + 1, r=36), el(x0, tb[i] - 14, t, 66))
    s.ekle(kisi("ayse_yan_oturan", 170, 995), ikon("kedi", 1380, 900, 190))
    s.ekle(masa_ust(320, 810, 960, h=50))
    kaydet(s, "P23")

def P24():
    """Masada numaralı kelime kartları: 1 'okula' 2 'gitti' 3 '.' 4 'Ece'; Yusuf diziyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    s.ekle(masa_ust(40, 640, 1220, h=70))
    for i, t in enumerate(["okula", "gitti", ".", "Ece"]):
        cx = 190 + i * 300
        s.ekle(rect(cx - 140 + 6, 330 + 8, 280, 200, "#000000", rx=18, sw=0, extra='fill-opacity="0.15"'),
               rect(cx - 140, 330, 280, 200, "#FFFFFF", rx=18, sw=6, extra=f'style="stroke:{KART_RENK[i]}"'))
        if t == ".": s.ekle(circle(cx, 470, 20, KOYU, sw=0))
        else: s.ekle(yazi(cx, 455, t, 70, kalin=True))
        s.ekle(no(cx - 120, 335, i + 1, r=38))
    s.ekle(kisi("yusuf_on_gosteren", 1430, 995))
    kaydet(s, "P24")

def P25():
    """Okul bahçesinde tabela: 'çimlere basmayalım.'; Ece ve Kerem boyalarıyla."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(tabela(800, 860, "çimlere basmayalım.", fs=70, renk="#2E7D4F", direk=330))
    s.ekle(ikon("boya_paleti", 1160, 880, 120), ikon("cicek_saksi_pembe", 560, 880, 150))
    s.ekle(kisi("ece_yan_duz", 270, 990), kisi("kerem_yan_duz", 1360, 990, ayna=True))
    kaydet(s, "P25")

def P26():
    """Sıralarda ad kartları: 1 'Ece' 2 'Ayşe' 3 'mereK' (sağdan sola yazılmış)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    for i, (a, t) in enumerate([("ece", "Ece"), ("ayse", "Ayşe"), ("kerem", "mereK")]):
        cx = 280 + i * 520
        s.ekle(kisi(f"{a}_on_duz", cx, 1040, boy=640))
        s.ekle(rect(cx - 235, 790, 470, 36, P["ahsap"], rx=6, sw=3), rect(cx - 225, 826, 450, 200, "#C99B6A", sw=3))
        s.ekle(tent_kart(cx, 792, t, fs=70, renk="#FFFFFF"))
        s.ekle(no(cx - 200, 900, i + 1, r=40))
    kaydet(s, "P26")

def P27():
    """Kerem aynı cümleyi üç satıra yazmış: 1 bitişik, 2 çok aralıklı, 3 bir parmak aralıklı; öğretmen balonu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    k, tb = satirli_kagit(40, 300, 1160, 660, n=3, ust=170, ara=190)
    s.ekle(k)
    s.ekle(no(150, tb[0] - 40, 1, r=36), el(210, tb[0] - 14, "Ecekitapokudu.", 72))
    xx = 210
    for w_ in ["Ece", "kitap", "okudu."]:
        s.ekle(el(xx, tb[1] - 14, w_, 72)); xx += olc(w_, 72) + 200
    s.ekle(no(150, tb[1] - 40, 2, r=36))
    xx = 210
    for w_ in ["Ece", "kitap", "okudu."]:
        s.ekle(el(xx, tb[2] - 14, w_, 72)); xx += olc(w_, 72) + 45
    s.ekle(no(150, tb[2] - 40, 3, r=36))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1420, 990, ayna=True))
    s.ekle(balon(800, 140, "Kelimeler arasına\nbir parmak boşluk bırakın.", 1340, 300, fs=50))
    kaydet(s, "P27")

def P28():
    """Yusuf'un defteri: 'Bugün hava güzel.' satır çizgilerini keserek yukarı doğru kaymış."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.4))
    k, tb = satirli_kagit(380, 40, 1160, 740, n=4, ust=200, ara=150)
    s.ekle(k)
    s.ekle(f'<g transform="rotate(-11 520 {tb[2]-14})">' + el(520, tb[2] - 14, "Bugün hava güzel.", 78) + '</g>')
    s.ekle(kisi("yusuf_yan_oturan", 170, 995), ikon("silgi_kalem", 1420, 880, 110))
    s.ekle(masa_ust(320, 810, 1280, h=50))
    kaydet(s, "P28")

def telefon(x, y, w, h):
    o = rect(x + 10, y + 12, w, h, "#000000", rx=50, sw=0, extra='fill-opacity="0.2"') + rect(x, y, w, h, "#2B2B2B", rx=50, sw=3)
    o += rect(x + 22, y + 70, w - 44, h - 140, "#F2F5F8", rx=10, sw=0) + circle(x + w / 2, y + h - 36, 18, "#555555", sw=2)
    return o

def P29():
    """Telefon ekranında Kerem'in babasına mesajı: 'baba okuldan çıktım'; okul bahçesi."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000), soluk(0.25))
    x, y, w, h = 540, 30, 560, 940
    s.ekle(telefon(x, y, w, h))
    s.ekle(rect(x + 22, y + 70, w - 44, 110, "#4A90C8", sw=0), yazi(x + w / 2, y + 145, "Babam", 54, kalin=True, renk="#FFFFFF"))
    s.ekle(rect(x + 50, y + 260, 450, 120, "#E4E8EC", rx=30, sw=2), yazi(x + 80, y + 335, "Okul bitti mi?", 48, anchor="start"))
    s.ekle(rect(x + 70, y + 450, 450, 200, "#CDEBC4", rx=30, sw=2), cok_satir(x + 100, y + 530, ["baba okuldan", "çıktım"], 54, anchor="start", renk=MAVI_YAZI))
    s.ekle(kisi("kerem_on_duz", 300, 990, boy=430), kisi("baba_yan_duz", 1370, 990, ayna=True) if False else "")
    s.ekle(ikon("okul_cantasi", 1300, 880, 200))
    kaydet(s, "P29")

def P30():
    """Otogar: numaralı üç otobüs, tabelalar 'İzmir', 'konya', 'Bursa'; Kerem ve babası."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sehir", h=1000), soluk(0.35))
    s.ekle(rect(0, 760, 1600, 240, "#C7C7C7", sw=0))
    for i, t in enumerate(["İzmir", "konya", "Bursa"]):
        cx = 270 + i * 440
        s.ekle(parca("otobus", cx, 760, genislik=400))
        s.ekle(rect(cx - 150, 260, 300, 110, "#1B2340", rx=12, sw=3), yazi(cx, 336, t, 68, kalin=True, renk="#FFD54A"))
        s.ekle(no(cx - 160, 262, i + 1, r=36), line(cx, 370, cx, 450, sw=4))
    s.ekle(kisi("baba_yan_gosteren", 1440, 995, ayna=True), kisi("kerem_yan_yukari", 1240, 995, ayna=True))
    kaydet(s, "P30")

def P31():
    """Yusuf'un hayvanları ve ad levhaları: köpek 'karabaş', kuş 'maviş', balık 'Pamuk'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.35))
    hay = [("kopek", 260, "karabaş"), ("serce", 210, "maviş"), ("balik_turuncu", 150, "Pamuk")]
    for i, (a, hh, t) in enumerate(hay):
        cx = 260 + i * 470
        if a == "serce":
            s.ekle(rect(cx - 150, 500, 300, 340, "none", rx=30, sw=5), *[line(cx - 150 + k * 50, 520, cx - 150 + k * 50, 840, sw=3, color="#8A8A8A") for k in range(1, 6)])
            s.ekle(parca(a, cx, 790, yukseklik=hh), rect(cx - 170, 840, 340, 30, P["kahve"], sw=3))
        elif a.startswith("balik"):
            s.ekle(ellipse(cx, 720, 180, 150, "#CFE8F7", sw=4), parca(a, cx, 760, yukseklik=hh), rect(cx - 170, 860, 340, 30, P["kahve"], sw=3))
        else:
            s.ekle(parca(a, cx, 880, yukseklik=hh))
        s.ekle(rect(cx - 170, 220, 340, 120, "#FFFFFF", rx=14, sw=4), el(cx, 305, t, 66, anchor="middle"))
        s.ekle(line(cx, 340, cx, 430, sw=4, color="#8A8A8A"))
    s.ekle(kisi("yusuf_on_gosteren", 1480, 995, boy=380))
    kaydet(s, "P31")

def P32():
    """Kerem'in masasında üç soru kartı: 1 'Kitabım nerede?' 2 'Saat kaç oldu.' 3 'Kalemin var mı.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    s.ekle(masa_ust(40, 760, 1520, h=60))
    for i, t in enumerate(["Kitabım nerede?", "Saat kaç oldu.", "Kalemin var mı."]):
        x = 70 + i * 500; w = 470
        s.ekle(rect(x + 6, 250 + 8, w, 220, "#000000", rx=18, sw=0, extra='fill-opacity="0.15"'), rect(x, 250, w, 220, "#FFFDF4", rx=18, sw=5, extra=f'style="stroke:{KART_RENK[i]}"'))
        sat = t.split(" ", 1) if olc(t, 62) > w - 60 else [t]
        s.ekle(cok_satir(x + w / 2, 350 if len(sat) == 1 else 335, sat, 62, renk=MAVI_YAZI) if len(sat) == 1 else cok_satir(x + w / 2, 340, sat, 60, renk=MAVI_YAZI))
        s.ekle(no(x + 10, 255, i + 1, r=38))
    s.ekle(kisi("kerem_on_duz", 560, 1000, boy=260) if False else "")
    s.ekle(ikon("kalemlik", 300, 740, 150), ikon("kitap_acik", 1250, 745, 130))
    kaydet(s, "P32")

def P33():
    """Tahtada üç cümle: 1 'kedi uyudu.' 2 'Kedi uyudu' 3 'Kediuyudu.'; öğretmen."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.3))
    s.ekle(tahta(360, 40, 1000, 560, [], fs=10))
    for i, t in enumerate(["kedi uyudu.", "Kedi uyudu", "Kediuyudu."]):
        y = 190 + i * 160
        s.ekle(circle(470, y - 28, 40, "#FFD54A", sw=3), yazi(470, y - 10, str(i + 1), 50, kalin=True), yazi(560, y, t, 88, anchor="start", renk="#FFFFFF"))
    s.ekle(kisi("ogrt_e_yan_gosteren", 190, 990), ikon("kedi", 1450, 900, 200))
    s.ekle(kisi("ayse_yan_oturan", 900, 995, ayna=True))
    kaydet(s, "P33")

def P34():
    """Okul panosunda duyuru: 1 'Cuma günü kitap şenliği var.' 2 'herkes bir kitap getirsin.' 3 'Şenlik bahçede olacak'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000), soluk(0.3))
    s.ekle(pano(170, 30, 1260, 640))
    k, hh = kart(220, 70, 1160, "DUYURU", ["", "", ""], renk="#8A6BB8", fs=70, bfs=60)
    s.ekle(k)
    for i, t in enumerate(["Cuma günü kitap şenliği var.", "herkes bir kitap getirsin.", "Şenlik bahçede olacak"]):
        yy = 70 + 102 + 26 + (i + 0.72) * 105 + 14
        s.ekle(no(280, yy - 20, i + 1, r=32), el(335, yy, t, 60))
    s.ekle(kisi("ayse_yan_yukari", 300, 995, boy=380), kisi("yusuf_yan_yukari", 1300, 995, boy=380, ayna=True), ikon("kitap_yigini", 800, 900, 160))
    kaydet(s, "P34")

# ================================================================ OYSS GÖRSELLERİ
def P35():
    """Tahtada 'Ali ile Ece okula gitti.'; Kerem defterine yazıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.3))
    s.ekle(tahta(240, 40, 1120, 250, [], fs=10), yazi(800, 200, "Ali ile Ece okula gitti.", 84, renk="#FFFFFF"))
    k, tb = satirli_kagit(560, 520, 820, 330, n=2, ust=120, ara=130)
    s.ekle(k)
    s.ekle(el(670, tb[0] - 14, "Ali ile Ece", 64))
    s.ekle(kisi("kerem_yan_oturan", 330, 995), masa_ust(480, 860, 1000, h=50))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1460, 990, ayna=True))
    kaydet(s, "P35")

def P36():
    """Ayşe'nin dedesine kartı: 'sevgili dedem,' / 'Seni çok özledim' / 'Ayşe'; posta kutusu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sokak", h=1000), soluk(0.3))
    x, y, w, h = 360, 40, 880, 560
    s.ekle(rect(x + 10, y + 12, w, h, "#000000", rx=16, sw=0, extra='fill-opacity="0.18"'), rect(x, y, w, h, "#FFF8EE", rx=16, sw=4))
    s.ekle(rect(x + 20, y + 20, w - 40, h - 40, "none", rx=10, sw=3, extra='stroke-dasharray="16 10"'))
    s.ekle(el(x + 80, y + 170, "sevgili dedem,", 70), el(x + 80, y + 310, "Seni çok özledim", 70), el(x + w - 80, y + 460, "Ayşe", 64, anchor="end"))
    s.ekle(ikon("posta_kutusu", 1400, 800, 330), kisi("ayse_yan_duz", 1160, 995, boy=400))
    s.ekle(kisi("dede_on_duz", 200, 990) if False else ikon("mektup", 220, 820, 150))
    kaydet(s, "P36")

def P37():
    """Ece'nin defteri: 'Bugünhavaçokgüzel.'; pencerede güneş."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.35))
    k, tb = satirli_kagit(360, 60, 1180, 560, n=3, ust=200, ara=150)
    s.ekle(k, el(470, tb[0] - 14, "Bugünhavaçokgüzel.", 84))
    s.ekle(kisi("ece_yan_oturan", 180, 995), masa_ust(320, 800, 1280, h=50), ikon("silgi_kalem", 1250, 760, 110))
    kaydet(s, "P37")

def P38():
    """Okul bahçesinde sınıfın hayvan köşesi: sepette kedi 'Tekir', kafeste kuş 'boncuk'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000), soluk(0.2))
    # kedi
    s.ekle(ellipse(420, 880, 220, 50, P["ahsap"], sw=3), parca("kedi", 420, 900, yukseklik=280))
    s.ekle(rect(260, 330, 320, 120, "#FFFFFF", rx=14, sw=4), el(420, 415, "Tekir", 70, anchor="middle"), line(420, 450, 420, 600, sw=4, color="#8A8A8A"))
    # kuş kafesi
    cx = 1000
    s.ekle(rect(cx - 160, 520, 320, 360, "none", rx=30, sw=5), *[line(cx - 160 + k * 53, 540, cx - 160 + k * 53, 880, sw=3, color="#8A8A8A") for k in range(1, 6)])
    s.ekle(parca("serce", cx, 830, yukseklik=210), rect(cx - 180, 880, 360, 30, P["kahve"], sw=3))
    s.ekle(rect(cx - 170, 330, 340, 120, "#FFFFFF", rx=14, sw=4), el(cx, 415, "boncuk", 70, anchor="middle"), line(cx, 450, cx, 520, sw=4, color="#8A8A8A"))
    s.ekle(kisi("ayse_yan_duz", 1400, 995, ayna=True), kisi("kerem_yan_duz", 150, 995))
    kaydet(s, "P38")

def P39():
    """Kerem'in günlüğü: 'dün dedemlere gittik' / 'Dedem bana masal anlattı'; dede koltukta."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000), soluk(0.35))
    k, tb = satirli_kagit(80, 40, 1100, 600, n=3, ust=220, ara=150)
    s.ekle(k, yazi(630, 130, "Günlüğüm", 64, kalin=True, renk="#B04A2F"))
    s.ekle(el(190, tb[0] - 14, "dün dedemlere gittik", 70), el(190, tb[1] - 14, "Dedem bana masal anlattı", 70))
    s.ekle(kisi("dede_yan_oturan", 1380, 995, ayna=True), kisi("kerem_on_duz", 700, 995, boy=330))
    kaydet(s, "P39")

def P40():
    """Parkta bankın üstünde kelime kartları: 1 'oynadı' 2 'Kerem' 3 'parkta' 4 '.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000), soluk(0.2))
    s.ekle(rect(100, 640, 1200, 50, P["ahsap"], rx=10, sw=3), rect(160, 690, 30, 200, P["kahve"], sw=3), rect(1210, 690, 30, 200, P["kahve"], sw=3))
    for i, t in enumerate(["oynadı", "Kerem", "parkta", "."]):
        cx = 250 + i * 300
        s.ekle(rect(cx - 140 + 6, 410 + 8, 280, 200, "#000000", rx=18, sw=0, extra='fill-opacity="0.15"'),
               rect(cx - 140, 410, 280, 200, "#FFFFFF", rx=18, sw=6, extra=f'style="stroke:{KART_RENK[i+1]}"'))
        if t == ".": s.ekle(circle(cx, 550, 20, KOYU, sw=0))
        else: s.ekle(yazi(cx, 535, t, 66, kalin=True))
        s.ekle(no(cx - 120, 415, i + 1, r=38))
    s.ekle(kisi("kerem_on_gosteren", 1450, 995), ikon("top_oyuncak", 1300, 930, 110))
    kaydet(s, "P40")

def P41():
    """Ece'nin defteri: satır sonunda 'kelebek' sığmıyor; kelebek uçuyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000), soluk(0.35))
    k, tb = satirli_kagit(80, 300, 1100, 520, n=3, ust=160, ara=150)
    s.ekle(k)
    s.ekle(el(190, tb[0] - 14, "Ece bahçede mavi bir", 76))
    x_son = 190 + olc("Ece bahçede mavi bir ", 76)
    s.ekle(rect(x_son, tb[0] - 90, 1160 - x_son, 100, "#FFF4C2", rx=10, sw=0, extra='fill-opacity="0.9"'))
    s.ekle(rect(400, 60, 420, 150, "#FFFFFF", rx=18, sw=5, extra='style="stroke:#8A6BB8"'), yazi(610, 160, "kelebek", 72, kalin=True, renk=MAVI_YAZI))
    s.ekle(ok(800, 210, x_son + 60, tb[0] - 95, renk=P["kirmizi"], k=7, uc=30, kesik=True), yazi(1020, 220, "?", 90, kalin=True, renk=P["kirmizi"]))
    s.ekle(kisi("ece_yan_duz", 1400, 995, ayna=True), ikon("kelebek_mavi", 1250, 140, 140), ikon("kelebek_sari", 1450, 260, 110))
    kaydet(s, "P41")

def P42():
    """Sınıfta üç ad kartı: 'Ece', 'yusuf', 'Kerem'; Yusuf kartının başında."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.45))
    s.ekle(masa_ust(60, 620, 1480, h=60))
    for i, t in enumerate(["Ece", "yusuf", "Kerem"]):
        cx = 320 + i * 480
        s.ekle(tent_kart(cx, 622, t, fs=84))
        s.ekle(no(cx - 170, 400, i + 1, r=38))
    s.ekle(kisi("yusuf_yan_duz", 800, 1000, boy=330) if False else "")
    s.ekle(ikon("kalemlik", 320, 760, 0.1) if False else "")
    s.ekle(kisi("yusuf_on_gosteren", 1460, 1000, boy=330), kisi("ece_on_duz", 140, 1000, boy=330))
    kaydet(s, "P42")

def P43():
    """Ayşe'nin elindeki kart: 'Kalemin var mı' (işaret yok); Kerem kalemlikle."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.4))
    s.ekle(rect(410, 70, 780, 260, "#000000", rx=20, sw=0, extra='fill-opacity="0.15"'), rect(400, 60, 780, 260, "#FFFDF4", rx=20, sw=5, extra='style="stroke:#E07A3F"'))
    s.ekle(el(790, 220, "Kalemin var mı", 84, anchor="middle"))
    s.ekle(kisi("ayse_yan_duz", 380, 995), kisi("kerem_yan_oturan", 1200, 995, ayna=True))
    s.ekle(masa_ust(820, 760, 300, h=40), ikon("kalemlik", 970, 700, 120))
    kaydet(s, "P43")

def P44():
    """Yusuf'un kâğıdı 'yusuf top oynadı' + kontrol listesi (büyük harf ✗, boşluk ✓, nokta ✗)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000), soluk(0.6))
    k, tb = satirli_kagit(60, 40, 1000, 200, n=1, ust=140, ara=0, kenar=False)
    s.ekle(k, el(120, tb[0] - 14, "yusuf top oynadı", 80))
    x, y = 60, 300; cw = [760, 240]; rh = 130; hh = 100; W = sum(cw)
    s.ekle(rect(x + 10, y + 12, W, hh + 3 * rh, "#000000", rx=16, sw=0, extra='fill-opacity="0.15"'), rect(x, y, W, hh + 3 * rh, "#FFFFFF", rx=16, sw=4))
    s.ekle(rect(x, y, W, hh, "#4A90C8", rx=16, sw=4), rect(x + 2, y + hh - 20, W - 4, 20, "#4A90C8", sw=0))
    s.ekle(yazi(x + cw[0] / 2, y + 68, "Kontrol listesi", 52, kalin=True, renk="#FFFFFF"), yazi(x + cw[0] + cw[1] / 2, y + 68, "Yusuf", 52, kalin=True, renk="#FFFFFF"))
    s.ekle(line(x + cw[0], y, x + cw[0], y + hh + 3 * rh, sw=4))
    for i, (t, v) in enumerate([("Büyük harfle başladım.", 0), ("Kelimeleri ayırdım.", 1), ("Sonuna nokta koydum.", 0)]):
        ry = y + hh + i * rh
        s.ekle(line(x, ry, x + W, ry, sw=4), yazi(x + 30, ry + 82, t, 50, anchor="start"))
        s.ekle(tik(x + cw[0] + cw[1] / 2, ry + rh / 2, 1.2) if v else carpi(x + cw[0] + cw[1] / 2, ry + rh / 2, 1.2))
    s.ekle(kisi("yusuf_on_duz", 1320, 995, boy=430), ikon("top_oyuncak", 1480, 930, 120))
    kaydet(s, "P44")
