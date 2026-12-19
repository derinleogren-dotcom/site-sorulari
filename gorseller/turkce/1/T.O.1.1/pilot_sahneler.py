"""T.O.1.1 (Türkçe 1, okuma süreci) · yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod), 19.12.2026.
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
KOD = "T.O.1.1"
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


# ================================================================ TEST GÖRSELLERİ
def P01():
    """Öğretmen kendini tanıtıyor: tahtada karşılama yazısı, balonda adı."""
    s = Sahne(1600, 900)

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


# ================================================================ TEST GÖRSELLERİ
def P01():
    """Tahtada 'Bugünün sesi: e'; altta numaralı üç resim kartı (kedi, elma, top)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(470, 50, 960, 300))
    s.ekle(yazi(950, 150, "Bugünün sesi", 60, kalin=True, renk="#1F4E8C"))
    s.ekle(yazi(950, 312, "e", 170, kalin=True, renk=P["kirmizi"]))
    for i, a in enumerate(["kedi", "elma", "top_oyuncak"]):
        s.ekle(resimkart(640 + i * 320, 560, a, i + 1, w=250, h=230))
    s.ekle(kisi("ogrt_k_yan_gosteren", 240, 990))
    s.ekle(kisi("ece_yan_oturan", 1470, 995, ayna=True), ad(1470, 880, "Ece", RENK["ece"]) if False else "")
    kaydet(s, "P01")

def balon_nesne(cx, cy, renk, t, tx, ty, fs=64):
    return (path(f"M{f(cx)},{f(cy+118)} Q{f(cx+(tx-cx)*0.3+20)},{f((cy+ty)/2)} {f(tx)},{f(ty)}", "none", sw=3)
            + ellipse(cx, cy, 98, 118, renk, sw=3.5) + poly([(cx - 14, cy + 130), (cx + 14, cy + 130), (cx, cy + 114)], renk, sw=3)
            + ellipse(cx - 40, cy - 50, 16, 28, "#FFFFFF", sw=0, extra='fill-opacity="0.55"')
            + yazi(cx, cy + fs * 0.36, t, fs, kalin=True, renk="#FFFFFF", extra='stroke="#2B2B2B" stroke-width="3" paint-order="stroke"'))

def P02():
    """Parkta Kerem'in elinde hece yazılı üç balon (ke, ma, di); Ayşe izliyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    hx, hy = 735, 700
    for (cx, cy, r, t) in [(480, 230, "#D9574F", "ke"), (760, 170, "#4A90C8", "ma"), (1040, 240, "#5E9E52", "di")]:
        s.ekle(balon_nesne(cx, cy, r, t, hx, hy, fs=78))
    s.ekle(kisi("kerem_on_gosteren", 760, 985))
    s.ekle(kisi("ayse_yan_duz", 1300, 985, ayna=True))
    s.ekle(kisi("ece_yan_kosan", 250, 985, boy=330))
    kaydet(s, "P02")

def raf(x, y, w, urun, etiket, n, renk="#C99B6A"):
    o = rect(x, y, w, 320, "#F3E7D3", rx=8, sw=3) + rect(x, y + 230, w, 26, renk, sw=3)
    for j in range(3): o += ikon(urun, x + w * (j + 1) / 4, y + 160, 120)
    efs = min(60, (w - 90) / olc(etiket, 1, True))
    o += rect(x + 30, y + 268, w - 60, 86, "#FFFFFF", rx=10, sw=3) + yazi(x + w / 2, y + 311 + efs * 0.36, etiket, efs, kalin=True, renk="#1F4E8C")
    o += no(x + 34, y + 34, n, r=36)
    return o

def P03():
    """Markette üç raf: etiketler ekmek, elma, süt; Ece'nin elinde 'süt' yazan alışveriş kâğıdı."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_market", h=1000))
    s.ekle(rect(0, 0, 1600, 1000, "#FFFFFF", sw=0, extra='fill-opacity="0.35"'))
    for i, (u, e) in enumerate([("ekmek", "ekmek"), ("elma", "elma"), ("sut_bardak", "süt")]):
        s.ekle(raf(50 + i * 370, 300, 340, u, e, i + 1))
    s.ekle(kisi("anne_yan_gosteren", 1480, 990, ayna=True))
    s.ekle(kisi("ece_on_duz", 1260, 990))
    s.ekle(kagit(1150, 60, 330, 200, "#FFF6B8"), yazi(1315, 130, "Alınacak:", 46, kalin=True),
           yazi(1315, 225, "süt", 80, kalin=True, renk=P["kirmizi"]), line(1260, 262, 1250, 700, sw=3, color="#8A8A8A", extra='stroke-dasharray="10 8"'))
    kaydet(s, "P03")

def P04():
    """Yusuf masada; büyük kitap sayfasında üç ok: 1 soldan sağa, 2 sağdan sola, 3 aşağıdan yukarı."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(kagit(480, 60, 1060, 760, "#FFFDF6"))
    sat = ["Minik kedi bahçede.", "Kedi topla oynuyor.", "Ece kediyi seviyor.", "Kedi çok mutlu."]
    for i, t in enumerate(sat):
        s.ekle(yazi(560, 190 + i * 150, t, 64, anchor="start"))
    s.ekle(ok(560, 225, 1240, 225, renk="#2E8B3E", k=10, uc=40), no(1290, 222, 1, r=38))
    s.ekle(ok(1240, 375, 560, 375, renk=P["kirmizi"], k=10, uc=40), no(1290, 372, 2, r=38))
    s.ekle(ok(1440, 760, 1440, 180, renk="#1F5FB0", k=10, uc=40), no(1440, 130, 3, r=38))
    s.ekle(kisi("yusuf_yan_oturan", 250, 995))
    s.ekle(masa_on(60, 830, 420, bacak=170))
    kaydet(s, "P04")

def nokta_satir(x, y, n, r=30, renk="#4A90C8"):
    return "".join(circle(x + i * 90, y, r, renk, sw=3) for i in range(n))

def P05():
    """Ece'nin hece tablosu: resim | el çırpma (nokta). kedi 2, uçurtma 3, top 2 (yanlış)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(980, 100, "HECE TABLOM", 60, kalin=True, renk="#8A6100"))
    x0, y0, c1, c2, rh = 480, 140, 360, 640, 210
    s.ekle(rect(x0, y0, c1, 110, "#FFE9A8", sw=3), yazi(x0 + c1 / 2, y0 + 74, "Resim", 52, kalin=True))
    s.ekle(rect(x0 + c1, y0, c2, 110, "#FFE9A8", sw=3), yazi(x0 + c1 + c2 / 2, y0 + 74, "El çırpma", 52, kalin=True))
    for i, (a, n) in enumerate([("kedi", 2), ("ucurtma", 3), ("top_oyuncak", 2)]):
        yy = y0 + 110 + i * rh
        s.ekle(rect(x0, yy, c1, rh, "#FFFFFF", sw=3), ikon(a, x0 + c1 / 2, yy + rh / 2, rh * 0.78))
        s.ekle(rect(x0 + c1, yy, c2, rh, "#FFFFFF", sw=3), nokta_satir(x0 + c1 + 110, yy + rh / 2, n, r=34))
    s.ekle(kisi("ece_on_gosteren", 250, 960, boy=520, ayna=True))
    s.ekle(rect(510, 905, 960, 62, "#FFFFFF", rx=12, sw=2.5), circle(560, 936, 20, "#4A90C8", sw=3), yazi(600, 952, "= 1 el çırpma", 44, anchor="start", kalin=True))
    kaydet(s, "P05")

def P06():
    """Kahvaltı masası: 1 ekmek, 2 süt, 3 peynir; Kerem'in bilmecesi balonda; nine oturuyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(kisi("kerem_on_gosteren", 230, 990))
    s.ekle(kisi("nine_yan_oturan", 1440, 990, ayna=True))
    s.ekle(rect(420, 640, 820, 34, "#C98F5A", rx=8, sw=3), rect(450, 674, 26, 316, P["kahve"], sw=2.5), rect(1184, 674, 26, 316, P["kahve"], sw=2.5))
    for i, a in enumerate(["ekmek", "sut_bardak", "peynir_dilim"]):
        cx = 560 + i * 270
        s.ekle(ellipse(cx, 640, 120, 22, "#FFFFFF", sw=3), ikon(a, cx, 560, 150), no(cx, 720, i + 1, r=36))
    s.ekle(balon(560, 200, "Adı k sesiyle biten\nyiyeceği bana ver!", 290, 520, fs=54))
    kaydet(s, "P06")

def P07():
    """Kütüphane: üç kitap kapağı (Kedi Pamuk, Uçan Balon, Küçük Balık); Ayşe 'Balon kitabını arıyorum.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_kutuphane", h=1000))
    s.ekle(rect(80, 760, 1100, 40, "#8A5A35", rx=6, sw=3), rect(110, 800, 30, 190, P["kahve"], sw=2.5), rect(1120, 800, 30, 190, P["kahve"], sw=2.5))
    for i, (r, t) in enumerate([("#E8879C", ["Kedi", "Pamuk"]), ("#4A90C8", ["Uçan", "Balon"]), ("#5E9E52", ["Küçük", "Balık"])]):
        x = 120 + i * 350
        s.ekle(kitap_kapak(x, 360, 300, 400, r, t, fs=56), no(x + 150, 330, i + 1, r=38))
    s.ekle(kisi("ayse_yan_gosteren" if "ayse_yan_gosteren" in D else "ayse_on_gosteren", 1400, 990, ayna=True))
    s.ekle(balon(1200, 150, "Balon kitabını\narıyorum.", 1380, 540, fs=54))
    kaydet(s, "P07")

def P08():
    """Üç okuma yeri: 1 karanlık oda, 2 lambalı masa, 3 sesi açık televizyon yanı."""
    s = Sahne(1600, 700)
    pw, ph = 500, 600
    # 1: karanlık
    ic1 = [kisi("kerem_yan_oturan", 230, 580, boy=380), ikon("kitap_acik", 330, 370, 70), karart(0, 0, pw, ph, 0.55),
           circle(400, 90, 40, "#FFF3B0", sw=2), circle(418, 80, 36, "#3A4470", sw=0)]
    ic2 = [masa_on(250, 400, 230, bacak=200), ikon("masa_lambasi", 420, 330, 150, ayna=True), kisi("ece_yan_oturan", 190, 600, boy=380),
           ikon("kitap_acik", 300, 390, 70)]
    ic3 = [ikon("televizyon", 380, 330, 200), kisi("yusuf_yan_oturan", 150, 590, boy=380), ikon("kitap_acik", 250, 380, 70)]
    for k in range(3):
        for j in range(3): ic3.append(path(f"M{f(470+k*12)},{f(250+j*28 - 30)} q 14 14 0 28", "none", sw=5))
    for i, ic in enumerate([ic1, ic2, ic3]):
        panel(s, 25 + i * 525, 50, pw, ph, ic, ap="ap_salon" if i != 1 else "ap_yatak_oda", numara=i + 1)
    kaydet(s, "P08")

def P09():
    """Masada harf taşları k-a-l-e-m ve kalem resmi; Kerem gösteriyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(rect(40, 520, 1180, 60, "#E3C79B", rx=10, sw=3), rect(70, 580, 30, 410, P["kahve"], sw=2.5), rect(1160, 580, 30, 410, P["kahve"], sw=2.5))
    s.ekle(resimkart(200, 400, "kalem", w=240, h=230))
    for i, t in enumerate("kalem"):
        s.ekle(harf_tasi(400 + i * 150, 440, t, s=140, renk=["#F7C948", "#9CCB78", "#BFDCEF", "#F9B6C4", "#FBE38E"][i]))
    s.ekle(ikon("kalemlik", 1140, 480, 100), ikon("silgi_kalem", 300, 560, 60))
    s.ekle(kisi("kerem_on_gosteren", 1410, 990, ayna=True))
    kaydet(s, "P09")

def P10():
    """Tahtada 'Kedi süt içti.'; altta üç resim: 1 kedi-top, 2 köpek-süt, 3 kedi-süt."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(420, 50, 1000, 200))
    s.ekle(yazi(920, 185, "Kedi süt içti.", 90, kalin=True, renk="#1F4E8C"))
    for i, (a, b) in enumerate([("kedi", "top_oyuncak"), ("kopek", "sut_bardak"), ("kedi", "sut_bardak")]):
        cx = 560 + i * 380; cy = 560
        s.ekle(rect(cx - 170 + 6, cy - 150 + 8, 340, 300, "#000000", rx=20, sw=0, extra='fill-opacity="0.15"'), rect(cx - 170, cy - 150, 340, 300, "#FFFFFF", rx=20, sw=4))
        s.ekle(ikon(a, cx - 55, cy + 10, 210), ikon(b, cx + 95, cy + 60, 110), no(cx - 160, cy - 140, i + 1, r=36))
    s.ekle(kisi("yusuf_yan_oturan", 190, 995))
    kaydet(s, "P10")

def lokomotif(x, zemin):
    return (rect(x, zemin - 230, 230, 170, P["kirmizi"], rx=12, sw=3.5) + rect(x + 120, zemin - 330, 110, 110, P["kirmizi"], rx=8, sw=3.5)
            + rect(x + 140, zemin - 312, 70, 60, "#BFDCEF", rx=6, sw=3) + rect(x + 30, zemin - 300, 44, 80, P["koyu_gri"], sw=3)
            + circle(x + 60, zemin - 40, 40, P["koyu_gri"], sw=3.5) + circle(x + 180, zemin - 40, 40, P["koyu_gri"], sw=3.5)
            + circle(x + 30, zemin - 340, 22, "#E6E8EB", sw=2) + circle(x + 10, zemin - 380, 30, "#E6E8EB", sw=2))

def P11():
    """Oyuncak tren: vagonlarda 1 ba, 2 a, 3 ra; yanda araba resmi; Ece ve Kerem."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    z = 800
    s.ekle(rect(60, z - 10, 1480, 16, P["koyu_gri"], sw=2))
    s.ekle(lokomotif(1280, z))
    for i, t in enumerate(["ba", "a", "ra"]):
        x = 940 - i * 340
        s.ekle(rect(x, z - 260, 300, 200, ["#4A90C8", "#5E9E52", "#E9A400"][i], rx=12, sw=3.5),
               rect(x + 30, z - 235, 240, 140, "#FFFFFF", rx=10, sw=3), yazi(x + 150, z - 135, t, 96, kalin=True),
               circle(x + 70, z - 40, 38, P["koyu_gri"], sw=3.5), circle(x + 230, z - 40, 38, P["koyu_gri"], sw=3.5),
               no(x + 150, z - 300, i + 1, r=38), line(x + 300, z - 90, x + 340, z - 90, sw=8))
    s.ekle(resimkart(1360, 220, "araba_kirmizi", w=300, h=230, genis=True))
    s.ekle(kisi("ece_on_gosteren", 150, 990, boy=420, ayna=True))
    kaydet(s, "P11")

def P12():
    """Öğretmen 'kedi' kartını gösteriyor; üç çocuğun balonları: Kerem ki-de, Ece ke-di, Ayşe de-ki."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 990))
    s.ekle(kartx(470, 300, "kedi", fs=96, renk=P["kirmizi"]))
    for i, (k, t) in enumerate([("kerem", "ki - de"), ("ece", "ke - di"), ("ayse", "de - ki")]):
        x = 760 + i * 320
        s.ekle(kisi(f"{k}_on_duz", x, 990, boy=400))
        s.ekle(balon(x, 430, t, x, 575, fs=60))
        s.ekle(ad(x, 900 - 0, {"kerem": "Kerem", "ece": "Ece", "ayse": "Ayşe"}[k], RENK[k], fs=44))
    kaydet(s, "P12")

def kelime_kutu(cx, cy, t, renk, fs=70, w=300, h=150):
    return (rect(cx - w / 2 + 6, cy - h / 2 + 8, w, h, "#000000", rx=20, sw=0, extra='fill-opacity="0.15"')
            + rect(cx - w / 2, cy - h / 2, w, h, renk, rx=20, sw=4) + yazi(cx, cy + fs * 0.36, t, fs, kalin=True))

def P13():
    """Kelime zinciri tahtası: kalem → masa → ? ; Ayşe ve Yusuf."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(220, 60, 1160, 400))
    s.ekle(yazi(800, 150, "KELİME ZİNCİRİ", 58, kalin=True, renk="#8A6100"))
    for i, (t, r) in enumerate([("kalem", "#BFDCEF"), ("masa", "#CDE8C0"), ("?", "#FFF4C2")]):
        cx = 420 + i * 380
        s.ekle(kelime_kutu(cx, 320, t, r, fs=78 if t != "?" else 100, w=290))
        if i < 2: s.ekle(ok(cx + 160, 320, cx + 225, 320, renk=P["kirmizi"], k=10, uc=34))
    s.ekle(kisi("ayse_on_gosteren", 330, 990, ayna=True), kisi("yusuf_on_duz", 1270, 990))
    s.ekle(rect(470, 815, 660, 130, "#FFFFFF", rx=18, sw=3), cok_satir(800, 866, ["Yeni kelime, önceki", "kelimenin son sesiyle başlar."], 40, kalin=True))
    kaydet(s, "P13")

def P14():
    """Kerem'in okuma çizelgesi: her yıldız 1 sayfa. Pzt 3, Salı 5, Çar 2, Per 4, Cuma 1."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F2F8FF", rx=20, sw=4))
    s.ekle(yazi(900, 100, "KEREM'İN OKUMA ÇİZELGESİ", 56, kalin=True, renk="#1F4E8C"))
    veri = [("Pazartesi", 3), ("Salı", 5), ("Çarşamba", 2), ("Perşembe", 4), ("Cuma", 1)]
    for i, (g, n) in enumerate(veri):
        y = 205 + i * 140
        s.ekle(rect(400, y - 62, 1140, 124, "#FFFFFF" if i % 2 else "#E3EEF9", rx=12, sw=2.5))
        s.ekle(yazi(430, y + 18, g, 50, anchor="start", kalin=True))
        s.ekle(line(760, y - 56, 760, y + 56, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(yildiz(840 + j * 140, y, 52))
    s.ekle(rect(800, 905, 520, 66, "#FFFFFF", rx=14, sw=3), yildiz(850, 938, 28), yazi(895, 954, "= 1 sayfa", 44, anchor="start", kalin=True))
    s.ekle(kisi("kerem_on_mutlu" if "kerem_on_mutlu" in D else "kerem_on_duz", 200, 960, boy=500), ikon("kitap_acik", 200, 640, 110))
    kaydet(s, "P14")

def agil(x, zemin, w, hayvan, tabela_t, n, hh=200):
    o = ""
    for k in range(5): o += rect(x + k * w / 4 - 8, zemin - 150, 16, 150, "#B07A48", sw=2.5)
    o += rect(x - 8, zemin - 130, w + 16, 18, "#C99B6A", sw=2.5) + rect(x - 8, zemin - 70, w + 16, 18, "#C99B6A", sw=2.5)
    o += parca(hayvan, x + w / 2, zemin - 10, yukseklik=hh)
    o += tabela(x + w / 2, zemin - 140, tabela_t, fs=58, direk=150, renk="#8A5A35")
    o += no(x + w / 2 - 120, zemin - 380, n, r=36)
    return o

def P15():
    """Çiftlikte üç ağıl ve tabelalar: inek→'inek', tavuk→'koyun' (yanlış), at→'at'. Dede ve Yusuf."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_ciftlik", h=1000))
    for i, (h, t, hh) in enumerate([("inek", "inek", 210), ("tavuk", "koyun", 150), ("at_yan", "at", 230)]):
        s.ekle(agil(70 + i * 420, 900, 360, h, t, i + 1, hh))
    s.ekle(kisi("dede_yan_gosteren" if "dede_yan_gosteren" in D else "dede_on_duz", 1400, 990, ayna=True))
    s.ekle(kisi("yusuf_on_duz", 1520, 990, boy=380))
    kaydet(s, "P15")

def lamba_sonuk(cx, y):
    return (rect(cx - 50, y + 150, 100, 18, P["koyu_gri"], rx=6, sw=2.5) + rect(cx - 6, y + 50, 12, 100, P["koyu_gri"], sw=2)
            + poly([(cx - 60, y + 55), (cx + 60, y + 55), (cx + 34, y - 20), (cx - 34, y - 20)], "#9AA3AD", sw=3))

def P16():
    """Akşam, karanlık oda; Ece masada kitabını açmış; masa lambası sönük; pencerede ay."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_yatak_oda", h=1000))
    s.ekle(masa_on(560, 700, 620, bacak=290), lamba_sonuk(1060, 545))
    s.ekle(kisi("ece_yan_oturan", 470, 995))
    s.ekle(ikon("kitap_acik", 700, 670, 90))
    s.ekle(karart(0, 0, 1600, 1000, 0.42))
    s.ekle(circle(1350, 170, 70, "#FFF3B0", sw=2), circle(1385, 150, 66, "#3F4772", sw=0))
    for (x, y) in [(1150, 120), (1220, 260), (1480, 300), (1050, 220)]: s.ekle(yildiz(x, y, 18, "#FFF3B0"))
    kaydet(s, "P16")

def P17():
    """Ayşe 'uçurtma' kartını okuyamıyor; öğretmenin balonu soru işaretli."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(kisi("ayse_yan_oturan", 1050, 995, ayna=True))
    s.ekle(masa_on(600, 760, 360, bacak=230))
    s.ekle(kartx(780, 640, "uçurtma", fs=84, renk=P["mor"]))
    s.ekle(balon(1220, 250, "Bu kelimeyi\nokuyamadım.", 1110, 520, fs=56))
    s.ekle(kisi("ogrt_k_yan_gosteren", 300, 990))
    s.ekle(soru_balonu(520, 230, 360, 420))
    kaydet(s, "P17")

def P18():
    """Hayvanat bahçesi: 1 zürafa, 2 fil, 3 aslan; baba bilmece soruyor; Kerem."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    for i, (a, h) in enumerate([("zurafa", 420), ("fil", 270), ("aslan", 250)]):
        x = 260 + i * 400
        s.ekle(rect(x - 180, 560, 360, 380, "#EAF4DD", rx=14, sw=3))
        s.ekle(parca(a, x, 900, yukseklik=h))
        for k in range(7): s.ekle(line(x - 170 + k * 56, 760, x - 170 + k * 56, 940, sw=4, color="#6E6E6E"))
        s.ekle(rect(x - 180, 750, 360, 14, "#6E6E6E", sw=0), no(x - 150, 590, i + 1, r=38))
    s.ekle(kisi("baba_yan_gosteren" if "baba_yan_gosteren" in D else "baba_on_duz", 1460, 990, ayna=True))
    s.ekle(kisi("kerem_on_duz", 1310, 990, boy=360))
    s.ekle(balon(1080, 170, "Adı a sesiyle başlayan\nhayvanı göster!", 1400, 400, fs=50))
    kaydet(s, "P18")

def P19():
    """Oyuncak rafı: 1 bebek, 2 uçurtma, 3 top; Yusuf rafı düzenliyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_yatak_oda", h=1000))
    s.ekle(rect(200, 300, 1000, 370, "#F3E7D3", sw=3), rect(200, 300, 1000, 30, "#B07A48", rx=6, sw=3), rect(200, 640, 1000, 30, "#B07A48", rx=6, sw=3))
    for x in (200, 1170): s.ekle(rect(x, 300, 30, 370, "#8A5A35", sw=3))
    for i, (a, h) in enumerate([("bebek_oyuncak", 260), ("ucurtma", 300), ("top_oyuncak", 220)]):
        cx = 360 + i * 340
        s.ekle(parca(a, cx, 640, yukseklik=h), no(cx - 120, 380, i + 1, r=38))
    s.ekle(ikon("oyuncak_araba2" if "oyuncak_araba2" in D else "oyuncak_araba", 700, 250, 70))
    s.ekle(kisi("yusuf_on_gosteren", 1400, 990, ayna=True))
    s.ekle(ikon("lego", 400, 930, 90), ikon("ip_atlama", 900, 930, 90))
    kaydet(s, "P19")

def P20():
    """Buzdolabında annenin notu: 'Ece, kek dolapta. Annen'. Ece okuyor; masada meyve kasesi; fırın."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(rect(640, 120, 420, 860, "#E8EEF3", rx=26, sw=4), line(640, 420, 1060, 420, sw=4), rect(670, 300, 20, 90, P["gri"], rx=8, sw=2.5), rect(670, 450, 20, 140, P["gri"], rx=8, sw=2.5))
    s.ekle(kagit(670, 470, 370, 280, "#FFF6B8"), circle(855, 480, 16, P["kirmizi"], sw=2.5))
    s.ekle(cok_satir(855, 560, ["Ece,", "kek dolapta.", "Annen"], 48, kalin=True, renk="#1F4E8C"))
    s.ekle(miknatis(760, 230, "a", "#E07A3F", 70), miknatis(860, 250, "b", "#4A90C8", 70), miknatis(960, 220, "c", "#5E9E52", 70))
    s.ekle(kisi("ece_yan_yukari", 460, 990))
    s.ekle(rect(1150, 700, 420, 30, "#C98F5A", rx=6, sw=3), rect(1170, 730, 22, 260, P["kahve"], sw=2.5), rect(1530, 730, 22, 260, P["kahve"], sw=2.5))
    s.ekle(ikon("meyve_sepeti", 1270, 640, 120), ikon("sut_bardak", 1460, 650, 100))
    kaydet(s, "P20")

def P21():
    """Kitap sayfası, 3 satır; Ece'nin parmağı 1. satırın sonunda (kırmızı halka); yıldızlar 1,2,3."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(kagit(420, 60, 1120, 700, "#FFFDF6"))
    sat = ["Ece bahçede top oynar.", "Kerem ip atlar.", "Ayşe kitap okur."]
    for i, t in enumerate(sat): s.ekle(yazi(540, 200 + i * 200, t, 68, anchor="start"))
    s.ekle('<circle cx="1395" cy="180" r="40" fill="none" stroke="#D9574F" stroke-width="9"/>', ok(1440, 100, 1412, 142, renk=P["kirmizi"], k=7, uc=26))
    s.ekle(yazi(1300, 112, "parmak", 44, kalin=True, renk=P["kirmizi"], anchor="end"))
    for (x, y, n) in [(1120, 400, 1), (480, 380, 2), (480, 580, 3)]:
        s.ekle(yildiz(x, y, 34), no(x, y - 62, n, r=30))
    s.ekle(kisi("ece_yan_oturan", 240, 995))
    s.ekle(masa_on(70, 830, 380, bacak=170))
    kaydet(s, "P21")

def P22():
    """Kerem'in çalışma kâğıdı: balık 'ba_ık', kedi 'ke_i', top 'to_'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(kagit(380, 40, 900, 900, "#FFFFFF"))
    s.ekle(yazi(830, 120, "Eksik harfi bul", 56, kalin=True, renk="#8A6100"))
    for i, (a, t1, t2) in enumerate([("balik", "ba", "ık"), ("kedi", "ke", "i"), ("top_oyuncak", "to", "")]):
        y = 300 + i * 240
        s.ekle(no(440, y - 70, i + 1, r=32), ikon(a, 560, y, 180))
        x = 720
        s.ekle(yazi(x, y + 30, t1, 84, anchor="start", kalin=True)); x += olc(t1, 84, True) + 14
        s.ekle(rect(x, y - 50, 90, 110, "#FFF4C2", rx=10, sw=3)); x += 104
        if t2: s.ekle(yazi(x, y + 30, t2, 84, anchor="start", kalin=True))
    s.ekle(kisi("kerem_yan_oturan", 1420, 995, ayna=True))
    kaydet(s, "P22")

def P23():
    """Kitap kurdu panosu: Ece 4, Kerem 2, Ayşe 5, Yusuf 3 kitap."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(80, 40, 1440, 920))
    s.ekle(rect(470, 70, 660, 96, "#FFFFFF", rx=14, sw=3), yazi(800, 138, "KİTAP KURDU PANOSU", 52, kalin=True, renk="#2E7D4F"))
    veri = [("Ece", "ece", 4), ("Kerem", "kerem", 2), ("Ayşe", "ayse", 5), ("Yusuf", "yusuf", 3)]
    for i, (t, k, n) in enumerate(veri):
        y = 260 + i * 160
        s.ekle(rect(150, y - 68, 1300, 136, "#FFFFFF", rx=12, sw=2.5))
        s.ekle(yazi(190, y + 18, t, 54, anchor="start", kalin=True, renk=RENK[k]))
        for j in range(n): s.ekle(kitap_kapak(500 + j * 170, y - 58, 110, 116, KART_RENK[(i + j) % 6], [], fs=1) if False else ikon("kitap_yigini" if False else "eski_kitap", 560 + j * 170, y, 112))
    s.ekle(rect(520, 865, 560, 76, "#FFFFFF", rx=14, sw=3), ikon("eski_kitap", 590, 903, 56), yazi(640, 920, "= 1 kitap", 46, anchor="start", kalin=True))
    kaydet(s, "P23")

def P24():
    """Sınıfta numaralı eşyalar: 1 duvar saati, 2 kapı, 3 masa; Kerem'in elinde 'masa' kartı."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(ikon("saat_duvar", 260, 220, 200), no(140, 120, 1, r=38))
    s.ekle(kapi(520, 300, 260, 660, acik=False), circle(750, 640, 12, P["sari"], sw=2), no(520, 300, 2, r=38))
    s.ekle(masa_on(880, 700, 420, bacak=260), no(880, 660, 3, r=38), ikon("kitap_yigini", 1100, 640, 110))
    s.ekle(kisi("kerem_on_gosteren", 1450, 990, ayna=False))
    s.ekle(kartx(1370, 360, "masa", fs=84, renk=P["kirmizi"]))
    kaydet(s, "P24")

def ad_karti(x, y, t, fs=56):
    w = olc(t, fs, True) + 70
    return (poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 18, y - 110), (x - w / 2 + 18, y - 110)], "#FFF3C4", sw=3)
            + yazi(x, y - 36, t, fs, kalin=True, renk="#1F4E8C"))

def P25():
    """Sıralarda yeni öğrencilerin ad kartları: Ali, Can, Deniz; öğretmen."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    for i, t in enumerate(["Ali", "Can", "Deniz"]):
        x = 560 + i * 360
        s.ekle(masa_on(x - 150, 640, 300, bacak=320), ad_karti(x, 640, t, fs=64), no(x - 120, 470, i + 1, r=36))
        s.ekle(sandalye(x, 990, s_=0.9))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 990))
    s.ekle(balon(600, 180, "Yeni arkadaşlarımızın\nadları sıralarda yazılı.", 300, 420, fs=48))
    kaydet(s, "P25")

def P26():
    """Kütüphane: kural panosu (1 Sessiz oku, 2 Kitabı özenle tut, 3 Kitabı yerine koy); Kerem bağırıyor; Ece 'şşş'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_kutuphane", h=1000))
    k, hh = kart(80, 60, 700, "KÜTÜPHANE KURALLARI", ["1. Sessiz oku.", "2. Kitabı özenle tut.", "3. Kitabı yerine koy."], renk="#2E7D4F", fs=48, bfs=46)
    s.ekle(k)
    s.ekle(kisi("kerem_on_gosteren", 1050, 990, ayna=True))
    s.ekle(balon(1260, 200, "Yusuf! Çabuk\nburaya gel!", 1100, 520, fs=56, kalin=True))
    s.ekle(kisi("ece_on_sus_isareti", 420, 990, boy=400))
    s.ekle(kisi("yusuf_yan_oturan", 1420, 995, ayna=True), ikon("kitap_acik", 1310, 760, 80))
    kaydet(s, "P26")

def P27():
    """Mutfak masasında beş meyve: armut, portakal, nar, elma, muz; Ayşe sepetle."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(rect(80, 620, 1150, 36, "#C98F5A", rx=8, sw=3), rect(110, 656, 28, 334, P["kahve"], sw=2.5), rect(1170, 656, 28, 334, P["kahve"], sw=2.5))
    for i, (a, h) in enumerate([("armut", 190), ("portakal", 160), ("nar", 170), ("elma", 160), ("muz", 130)]):
        s.ekle(parca(a, 200 + i * 225, 625, yukseklik=h))
    s.ekle(kisi("ayse_yan_duz", 1400, 990, ayna=True), ikon("sepet", 1290, 760, 140))
    kaydet(s, "P27")

def P28():
    """Buzdolabında harf mıknatıslarıyla üç kelime: ev, okul, kitap; Ece."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(rect(500, 60, 760, 920, "#EAF0F5", rx=30, sw=4), line(500, 330, 1260, 330, sw=4),
           rect(530, 200, 22, 100, P["gri"], rx=8, sw=2.5), rect(530, 370, 22, 160, P["gri"], rx=8, sw=2.5))
    cols = ["#D9574F", "#4A90C8", "#5E9E52", "#E9A400", "#8A6BB8"]
    for r, w in enumerate(["ev", "okul", "kitap"]):
        y = 470 + r * 170
        for j, ch in enumerate(w):
            s.ekle(miknatis(640 + j * 120, y, ch, cols[(r + j) % 5], fs=120))
    s.ekle(miknatis(900, 260, "★", "#E9A400", 90))
    s.ekle(kisi("ece_on_gosteren", 1420, 990, boy=470, ayna=False))
    kaydet(s, "P28")

def P29():
    """Kara tahtada 'elma armut üzüm'; Kerem'in defterinde 'elma armut ünüm'."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(tahta(140, 50, 1320, 220, ["elma     armut     üzüm"], fs=84))
    s.ekle(defter(560, 400, 820, 420, satir=130))
    s.ekle(yazi(700, 500, "Kerem'in defteri", 44, anchor="start", kalin=True, renk="#8A6100"))
    for i, t in enumerate(["elma", "armut", "ünüm"]):
        s.ekle(yazi([680, 905, 1150][i], 630, t, 64, anchor="start", renk="#1F3F8C"))
    s.ekle(kisi("kerem_yan_oturan", 330, 995))
    s.ekle(masa_on(470, 820, 960, bacak=170))
    kaydet(s, "P29")

def P30():
    """Okul bahçesinde duyuru panosu: 'Cuma günü okula kitabını getir.' Ece ve Yusuf okuyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(rect(560, 600, 24, 380, P["kahve"], sw=3), rect(1300, 600, 24, 380, P["kahve"], sw=3))
    s.ekle(pano(440, 120, 1000, 520))
    k, hh = kart(520, 170, 840, "DUYURU", ["Cuma günü okula", "kitabını getir.", "Okuma şenliği var!"], renk=P["kirmizi"], fs=56, bfs=54, sol=False)
    s.ekle(k, raptiye(540, 190), raptiye(1340, 190))
    s.ekle(kisi("ece_yan_yukari", 250, 990), kisi("yusuf_yan_yukari", 1540, 990, ayna=True))
    kaydet(s, "P30")

def P31():
    """Üç çocuk resim kartı tutuyor: Kerem-balon, Ece-elma, Yusuf-top; ad etiketleri."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    for i, (k, a, t) in enumerate([("kerem", "balon", "Kerem"), ("ece", "elma", "Ece"), ("yusuf", "top_oyuncak", "Yusuf")]):
        x = 300 + i * 500
        s.ekle(kisi(f"{k}_on_duz", x, 990, boy=460))
        s.ekle(resimkart(x, 330, a, w=280, h=260), line(x - 80, 460, x - 60, 700, sw=6, color=P["kahve"]))
        s.ekle(ad(x, 90, t, RENK[k], fs=52))
    kaydet(s, "P31")

def P32():
    """Bahçede kelebek; Ayşe'nin hece kartları: ke | ? | bek."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    s.ekle(ikon("kelebek_mavi", 380, 360, 230), ikon("saksi_bitki", 380, 640, 200))
    s.ekle(rect(620, 100, 900, 290, "#FFFFFF", rx=20, sw=4))
    for i, t in enumerate(["ke", "?", "bek"]):
        s.ekle(kartx(780 + i * 290, 245, t, fs=90, w=230, h=160, renk=KART_RENK[i], dolgu="#FFF4C2" if t == "?" else "#FFFFFF"))
    s.ekle(kisi("ayse_on_gosteren", 1000, 990, ayna=False))
    s.ekle(kisi("kerem_yan_duz", 1380, 990, ayna=True))
    kaydet(s, "P32")

def P33():
    """Kantin: menü panosu 'BUGÜNÜN MENÜSÜ: çorba, makarna, muz'; Ece ve Kerem sırada."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(rect(0, 0, 1600, 1000, "#FFF7EA", sw=0, extra='fill-opacity="0.92"'))
    s.ekle(rect(0, 760, 1600, 240, "#E9D8BE", sw=0))
    s.ekle(parca("kantin_tezgah", 520, 900, genislik=900))
    s.ekle(tahta(100, 60, 860, 330, ["BUGÜNÜN MENÜSÜ", "çorba", "makarna", "muz"], fs=58, renk="#2F4F46"))
    s.ekle(kisi("ece_yan_yukari", 1180, 990, ayna=True), kisi("kerem_yan_duz", 1420, 990, ayna=True))
    s.ekle(balon(1290, 160, "Bugün hangi\nmeyve var?", 1200, 520, fs=54))
    kaydet(s, "P33")

def P34():
    """Resimli sözlük: balık-'balık', kedi-'kedi', köpek-'kuş'; Ayşe ve Yusuf."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_kutuphane", h=1000))
    s.ekle(acik_kitap(180, 150, 1240, 540))
    s.ekle(rect(540, 30, 520, 80, "#FFFFFF", rx=14, sw=3), yazi(800, 88, "RESİMLİ SÖZLÜK", 52, kalin=True, renk="#8A6100"))
    for i, (a, t) in enumerate([("balik", "balık"), ("kedi", "kedi"), ("kopek", "kuş")]):
        cx = 360 + i * 440 if i < 2 else 1210
        s.ekle(ikon(a, cx, 360, 230), yazi(cx, 590, t, 72, kalin=True, renk="#1F4E8C"), no(cx - 140, 210, i + 1, r=36))
    s.ekle(kisi("ayse_on_gosteren", 330, 995, boy=380, ayna=True), kisi("yusuf_on_duz", 1300, 995, boy=380))
    kaydet(s, "P34")

def P35():
    """Mıknatıslı tahta: büyük 'o' harfi; resimler 1 okul, 2 ördek, 3 otobüs; erkek öğretmen."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(360, 50, 1180, 600))
    s.ekle(rect(400, 100, 220, 220, "#FFE9A8", rx=24, sw=4), yazi(510, 270, "o", 200, kalin=True, renk=P["kirmizi"]))
    for i, (a, g) in enumerate([("okul", True), ("ordek", False), ("otobus", True)]):
        cx = 780 + i * 270 if i < 2 else 1320
        cx = [780, 1050, 1340][i]
        s.ekle(resimkart(cx, 480, a, i + 1, w=250, h=230, genis=g))
    s.ekle(kisi("ogrt_e_yan_gosteren", 190, 990))
    s.ekle(kisi("kerem_yan_oturan", 1350, 1000, boy=330, ayna=True), kisi("ayse_yan_oturan", 1050, 1000, boy=330, ayna=True))
    kaydet(s, "P35")

def P36():
    """Masada altı hece kartı: ka, le, de, ke, di, lem; Yusuf."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(rect(80, 560, 1150, 40, "#C98F5A", rx=8, sw=3), rect(110, 600, 30, 390, P["kahve"], sw=2.5), rect(1170, 600, 30, 390, P["kahve"], sw=2.5))
    hece = ["ka", "le", "de", "ke", "di", "lem"]
    s.ekle(pano(110, 60, 1000, 450))
    for i, t in enumerate(hece):
        r, c = divmod(i, 3)
        s.ekle(kartx(300 + c * 310, 200 + r * 200, t, fs=96, w=250, h=160, renk=KART_RENK[i]))
    s.ekle(kisi("yusuf_on_gosteren", 1420, 990, ayna=True))
    kaydet(s, "P36")

def P37():
    """Ayşe'nin okuma takvimi: Pazartesi Minik Kuş, Salı Mavi Deniz, Çarşamba Ayı ile Arı."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFF7F0", rx=20, sw=4))
    s.ekle(yazi(960, 110, "AYŞE'NİN OKUMA TAKVİMİ", 56, kalin=True, renk="#B04A2F"))
    x0, y0, c1, c2, rh = 420, 160, 420, 700, 170
    s.ekle(rect(x0, y0, c1, 110, "#FFD9C2", sw=3), yazi(x0 + c1 / 2, y0 + 74, "Gün", 52, kalin=True))
    s.ekle(rect(x0 + c1, y0, c2, 110, "#FFD9C2", sw=3), yazi(x0 + c1 + c2 / 2, y0 + 74, "Okuduğum kitap", 52, kalin=True))
    for i, (g, k) in enumerate([("Pazartesi", "Minik Kuş"), ("Salı", "Mavi Deniz"), ("Çarşamba", "Ayı ile Arı"), ("Perşembe", "Minik Kuş")]):
        yy = y0 + 110 + i * rh
        s.ekle(rect(x0, yy, c1, rh, "#FFFFFF", sw=3), yazi(x0 + 30, yy + rh / 2 + 18, g, 54, anchor="start", kalin=True))
        s.ekle(rect(x0 + c1, yy, c2, rh, "#FFFFFF", sw=3), ikon("eski_kitap", x0 + c1 + 80, yy + rh / 2, 100), yazi(x0 + c1 + 160, yy + rh / 2 + 20, k, 58, anchor="start"))
    s.ekle(kisi("ayse_on_gosteren", 220, 960, boy=520, ayna=True))
    kaydet(s, "P37")

def P38():
    """Sokakta 'okul' tabelası; Ece: 'Tabelada 4 harf var.' Kerem: 'Bu kelime iki heceli.'"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sokak", h=1000))
    s.ekle(rect(785, 380, 30, 600, P["koyu_gri"], sw=3))
    s.ekle(poly([(560, 250), (1000, 250), (1080, 330), (1000, 410), (560, 410)], "#1F5FB0", sw=4), yazi(780, 365, "okul", 110, kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("ece_yan_yukari", 450, 990), kisi("kerem_yan_yukari", 1150, 990, ayna=True))
    s.ekle(balon(290, 120, "Tabelada\n4 harf var.", 420, 540, fs=54))
    s.ekle(balon(1330, 120, "Bu kelime\niki hecelidir.", 1170, 540, fs=54))
    kaydet(s, "P38")

# ================================================================ OYSS GÖRSELLERİ
def P39():
    """Tahtada dört hece kartı: 1 di, 2 ba, 3 ke, 4 lık; yanda akvaryumdaki balık; Ece."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(beyaz_tahta(380, 50, 1140, 330))
    for i, t in enumerate(["di", "ba", "ke", "lık"]):
        cx = 530 + i * 280
        s.ekle(kartx(cx, 230, t, fs=96, w=220, h=160, renk=KART_RENK[i]), no(cx - 100, 140, i + 1, r=34))
    s.ekle(rect(560, 700, 480, 30, "#C98F5A", rx=6, sw=3), rect(590, 730, 24, 260, P["kahve"], sw=2.5), rect(986, 730, 24, 260, P["kahve"], sw=2.5))
    s.ekle(parca("balik", 800, 702, yukseklik=250))
    s.ekle(kisi("ece_on_gosteren", 1350, 990, ayna=True), kisi("yusuf_yan_oturan", 250, 995))
    kaydet(s, "P39")

def P40():
    """Markette etiketli raflar: peynir, süt, yumurta; Kerem ve baba."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_market", h=1000))
    s.ekle(rect(0, 0, 1600, 1000, "#FFFFFF", sw=0, extra='fill-opacity="0.35"'))
    for i, (u, e) in enumerate([("peynir_dilim", "peynir"), ("sut_bardak", "süt"), ("yumurta", "yumurta")]):
        s.ekle(raf(40 + i * 380, 280, 350, u, e, i + 1, renk="#9CB8D6"))
    s.ekle(kisi("baba_yan_duz", 1470, 990, ayna=True), kisi("kerem_on_gosteren", 1260, 990, boy=400, ayna=True), ikon("alisveris_sepeti", 1180, 900, 130))
    kaydet(s, "P40")

def P41():
    """Salonda Kerem kitap okuyor; televizyon yüksek sesle açık; perdeler kapalı, oda loş, lamba sönük."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(rect(960, 640, 400, 200, "#8A5A35", rx=8, sw=3), rect(1150, 600, 20, 44, P["koyu_gri"], sw=2))
    s.ekle(rect(980, 340, 360, 260, "#2B2B2B", rx=12, sw=3), rect(998, 358, 324, 224, "#7FD1FF", rx=6, sw=2),
           rect(998, 500, 324, 82, "#9CCB78", sw=0), circle(1250, 410, 36, "#F7C948", sw=2))
    s.ekle(lamba_sonuk(250, 560), rect(170, 730, 160, 260, "#B07A48", rx=6, sw=3))
    s.ekle(kisi("kerem_yan_oturan", 680, 995, boy=430))
    s.ekle(ikon("kitap_acik", 800, 770, 90))
    s.ekle(karart(0, 0, 1600, 1000, 0.4))
    s.ekle(rect(998, 358, 324, 224, "#BFE9FF", rx=6, sw=0, extra='fill-opacity="0.55"'))
    for k in range(3):
        r = 50 + k * 40
        s.ekle(f'<path d="M{f(1350+r*0.5)},{f(470-r)} A {r} {r} 0 0 1 {f(1350+r*0.5)},{f(470+r)}" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round"/>')
    kaydet(s, "P41")

def P42():
    """Kelime zinciri kâğıdı: ev → vazo → ? ; Ayşe ve Yusuf parkta."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    s.ekle(kagit(260, 60, 1080, 330, "#FFFFFF"))
    s.ekle(yazi(800, 140, "Kelime zinciri", 54, kalin=True, renk="#8A6100"))
    for i, (t, r) in enumerate([("ev", "#BFDCEF"), ("vazo", "#CDE8C0"), ("?", "#FFF4C2")]):
        cx = 470 + i * 330
        s.ekle(kelime_kutu(cx, 270, t, r, fs=80, w=250, h=140))
        if i < 2: s.ekle(ok(cx + 135, 270, cx + 195, 270, renk=P["kirmizi"], k=10, uc=32))
    s.ekle(kisi("ayse_yan_duz", 520, 990), kisi("yusuf_yan_duz", 1080, 990, ayna=True), ikon("vazo_cicekli", 800, 880, 200))
    kaydet(s, "P42")

def P43():
    """Masada karışık harf taşları m, e, a, l; meyve kasesi; Ayşe."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_mutfak", h=1000))
    s.ekle(rect(80, 600, 1100, 40, "#C98F5A", rx=8, sw=3), rect(110, 640, 30, 350, P["kahve"], sw=2.5), rect(1120, 640, 30, 350, P["kahve"], sw=2.5))
    for i, (t, x, y, r) in enumerate([("m", 260, 520, "#F7C948"), ("e", 470, 530, "#9CCB78"), ("a", 680, 515, "#BFDCEF"), ("l", 890, 528, "#F9B6C4")]):
        s.ekle(f'<g transform="rotate({(-8, 6, -4, 9)[i]} {x} {y})">' + harf_tasi(x, y, t, s=150, renk=r) + "</g>")
    s.ekle(ikon("meyve_sepeti", 1060, 540, 120))
    s.ekle(kisi("ayse_yan_egilmis", 1380, 990, ayna=True))
    kaydet(s, "P43")

def P44():
    """Ece'nin açık kitabı: sol sayfa 4, sağ sayfa 5; satırlarda metin."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(acik_kitap(360, 70, 1180, 680))
    for j, sat in enumerate([["Kerem parka gitti.", "Topu yanındaydı.", "Ayşe'yi gördü."], ["İkisi top oynadı.", "Sonra eve döndüler.", "Çok yoruldular."]]):
        x0 = 400 + j * 590
        for i, t in enumerate(sat): s.ekle(yazi(x0, 200 + i * 150, t, 50, anchor="start"))
        s.ekle(circle(x0 + 250, 690, 36, "#FFFFFF", sw=3), yazi(x0 + 250, 708, str(4 + j), 50, kalin=True))
    s.ekle(kisi("ece_yan_oturan", 190, 995))
    kaydet(s, "P44")

def P45():
    """Kerem'in alışveriş listesi: ekmek, peynr (yanlış), süt; markette."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_market", h=1000))
    s.ekle(kagit(520, 60, 560, 640, "#FFF6B8"), rect(520, 60, 560, 70, "#E9A400", sw=3))
    s.ekle(yazi(800, 112, "Alışveriş listesi", 48, kalin=True, renk="#FFFFFF"))
    for i, t in enumerate(["ekmek", "peynr", "süt"]):
        s.ekle(no(600, 250 + i * 160, i + 1, r=34), yazi(670, 278 + i * 160, t, 84, anchor="start", renk="#1F3F8C"))
    s.ekle(kisi("kerem_yan_duz", 300, 990), kisi("anne_yan_gosteren", 1350, 990, ayna=True), ikon("alisveris_sepeti", 1150, 900, 140))
    kaydet(s, "P45")

def P46():
    """Kitap kapağı: 'Pamuk ile Minik Kuş' (kedi ve serçe resmi); Ece kitabı inceliyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_kutuphane", h=1000))
    x, y, w, h = 520, 60, 640, 860
    s.ekle(rect(x + 10, y + 12, w, h, "#000000", rx=12, sw=0, extra='fill-opacity="0.18"'), rect(x, y, w, h, "#7FB4D4", rx=12, sw=4), rect(x, y, 34, h, "#5F93B3", sw=3))
    s.ekle(rect(x + 70, y + 50, w - 110, 230, "#FFFFFF", rx=16, sw=3), cok_satir(x + 17 + w / 2, y + 145, ["Pamuk ile", "Minik Kuş"], 72, kalin=True, renk="#B04A2F"))
    s.ekle(rect(x + 70, y + 330, w - 110, 470, "#EAF4DD", rx=16, sw=3), parca("kedi", x + 250, y + 780, yukseklik=330), parca("serce", x + 470, y + 560, yukseklik=170, ayna=True))
    s.ekle(kisi("ece_on_gosteren", 1350, 990, ayna=False), kisi("kerem_yan_oturan", 250, 995))
    kaydet(s, "P46")

def P47():
    """Okul girişinde afiş: KİTAP ŞENLİĞİ · Gün: Cuma · Yer: Okul bahçesi · Saat: 10.00; Ayşe ve Kerem."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    k, hh = kart(420, 60, 760, "KİTAP ŞENLİĞİ", [("Gün:", "Cuma"), ("Yer:", "Okul bahçesi"), ("Saat:", "10.00")], renk="#8A6BB8", fs=58, bfs=60)
    s.ekle(rect(560, 60 + hh, 22, 960 - hh, P["kahve"], sw=3), rect(1020, 60 + hh, 22, 960 - hh, P["kahve"], sw=3), k)
    s.ekle(ikon("kitap_yigini", 1080, 260, 110), ikon("balonlar", 340, 300, 260))
    s.ekle(kisi("ayse_yan_yukari", 250, 990), kisi("kerem_yan_yukari", 1350, 990, ayna=True))
    kaydet(s, "P47")

def P48():
    """Çiftlikte üç hayvan: 1 inek, 2 tavuk, 3 koyun; Dede ve Ece."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_ciftlik", h=1000))
    for i, (a, h) in enumerate([("inek", 300), ("tavuk", 200), ("koyun", 230)]):
        x = 260 + i * 400
        s.ekle(ellipse(x, 905, 170, 26, "#000000", sw=0, extra='fill-opacity="0.12"'), parca(a, x, 910, yukseklik=h), no(x - 140, 560, i + 1, r=40))
    s.ekle(kisi("dede_yan_gosteren" if "dede_yan_gosteren" in D else "dede_on_duz", 1400, 990, ayna=True), kisi("ece_on_duz", 1530, 990, boy=380))
    kaydet(s, "P48")

if __name__ == "__main__":
    ad_ = sys.argv[1:] or sorted(k for k in globals() if re.fullmatch(r"P\d\d", k))
    for k in ad_: globals()[k]()
