"""HB.1.1.2 Sınıf ve okul ortamı (19.12.2026, yaygınlaştırma) · yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod).
Her görsel yalnız bir soruda kullanılır. Etiket, balon yazısı, tablo başlığı görselin içine kodla yazılır.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, poly, line, f
from vektorkit.parcalar import kirp, cerceve
from vektorkit.nesne import mantar_pano, raptiye
from PIL import ImageFont

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.1.2"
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
    """Yazılı konuşma balonu. (cx, cy) balonun merkezi; kuyruk (tx, ty) noktasına uzanır. metin: '\\n' ile satırlar."""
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

def ad(x, y, t, renk=None, fs=44, dolgu="#FFFFFF"):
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

def kart(x, y, w, baslik, satirlar, renk="#4A90C8", fs=44, bfs=46, sol=True, h=None):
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
    from PIL import Image  # PDF boyutu için 128 renk palet (test öğrenci PDF ≤ 4 MB)
    im = Image.open(yol + ".png").convert("RGB").quantize(128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    im.save(yol + ".png", optimize=True)
    print("✓", kod)



# ================================================================ HB.1.1.2 ortak yardımcılar
AD = {"ece": "Ece", "kerem": "Kerem", "ayse": "Ayşe", "yusuf": "Yusuf"}

def duvar(s, W=1600, H=900, zemin=700, renk="#F6EBD6", taban="#DCC6A0"):
    s.ekle(rect(0, 0, W, zemin, renk, sw=0), rect(0, zemin, W, H - zemin, taban, sw=0),
           line(0, zemin, W, zemin, sw=4), rect(0, zemin - 24, W, 24, "#C9B08A", sw=2))

def levha(cx, y, metin, ik=None, renk="#1F4E8C", fs=46, dolgu="#FFFFFF", ikh=None, minw=0):
    """Yazılı levha (üst orta = cx,y). İkon varsa solda."""
    tw = olc(metin, fs, True); ikh = ikh or fs * 1.7
    w = max(minw, tw + 60 + (ikh + 24 if ik else 0)); h = max(ikh + 28, fs * 1.9)
    x = cx - w / 2
    o = rect(x + 6, y + 8, w, h, "#000000", rx=14, sw=0, extra='fill-opacity="0.15"') + rect(x, y, w, h, dolgu, rx=14, sw=4, extra=f'style="stroke:{renk}"')
    tx = x + 30
    if ik:
        o += ikon(ik, x + 30 + ikh / 2, y + h / 2, ikh); tx += ikh + 24
    o += yazi(tx + tw / 2, y + h / 2 + fs * 0.36, metin, fs, kalin=True, renk=renk)
    return o, w, h

def oda(x, y, w, h, ad_, ik=None, dolgu="#FFF8E6", fs=44, ikh=110):
    sat = ad_.split("\n")
    o = rect(x, y, w, h, dolgu, sw=4)
    toplam = (ikh + 16 if ik else 0) + len(sat) * fs * 1.15
    top = y + (h - toplam) / 2
    if ik:
        o += ikon(ik, x + w / 2, top + ikh / 2, ikh); top += ikh + 16
    o += cok_satir(x + w / 2, top + fs * 0.85, sat, fs, kalin=True, lh=1.15)
    return o

def mont(cx, y, renk):
    """Askıda mont (üst orta = askı noktası)."""
    return (path(f"M{f(cx-70)},{f(y+40)} Q{f(cx)},{f(y)} {f(cx+70)},{f(y+40)} L{f(cx+95)},{f(y+250)} L{f(cx+60)},{f(y+250)} L{f(cx+58)},{f(y+120)} "
                 f"L{f(cx+55)},{f(y+300)} L{f(cx-55)},{f(y+300)} L{f(cx-58)},{f(y+120)} L{f(cx-60)},{f(y+250)} L{f(cx-95)},{f(y+250)} Z", renk)
            + line(cx, y + 30, cx, y + 300, sw=3))

def kagit_top(x, y, r=22):
    pts = [(x + r * (1.0 if i % 2 else 0.72) * math.cos(math.radians(i * 40 + 10)), y + r * (1.0 if i % 2 else 0.72) * math.sin(math.radians(i * 40 + 10))) for i in range(9)]
    return (poly(pts, "#FFFFFF", sw=3) + path(f"M{f(x-r*0.5)},{f(y-r*0.3)} L{f(x+r*0.1)},{f(y+r*0.1)} L{f(x+r*0.4)},{f(y-r*0.5)} M{f(x-r*0.2)},{f(y+r*0.5)} L{f(x+r*0.3)},{f(y+r*0.2)}", "none", sw=2))

def masa_ust_plan(x, y, w, h, metin, dolu=True):
    return rect(x, y, w, h, "#FFF3C4" if dolu else "#EEEEEE", rx=10, sw=3) + yazi(x + w / 2, y + h / 2 + 16, metin, 44, kalin=dolu, renk=KOYU if dolu else P["koyu_gri"])

def kapi_levhali(x, y, w, h, metin, renk="#C99B6A", fs=46, ik=None):
    o = rect(x - 14, y - 14, w + 28, h + 14, "#8A5A35", sw=3) + rect(x, y, w, h, renk, sw=3)
    o += rect(x + 24, y + 140, w - 48, h * 0.3, "#FFFFFF", sw=2, extra='fill-opacity="0.25"')
    o += circle(x + w - 34, y + h * 0.55, 12, "#E3C79B", sw=3)
    lv, lw, lh = levha(x + w / 2, y - 30 - (fs * 1.9 if not ik else fs * 1.7 + 28), metin, ik, fs=fs)
    return o + lv

def kroki_kagidi(s, x, y, w, h, baslik):
    s.ekle(kagit(x, y, w, h, "#FFFDF6"), yazi(x + w / 2, y + 72, baslik, 50, kalin=True, renk="#8A6100"))

def yol_ciz(noktalar, renk="#D0312D", k=9):
    d = "M" + " L".join(f"{f(a)},{f(b)}" for a, b in noktalar)
    (x1, y1), (x2, y2) = noktalar[-2], noktalar[-1]
    return (f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{k}" stroke-dasharray="22 14" stroke-linecap="round" stroke-linejoin="round"/>'
            + ok(x1 + (x2 - x1) * 0.6, y1 + (y2 - y1) * 0.6, x2, y2, renk=renk, k=k, uc=40))

def sepet_top(x, y):
    o = parca("sepet", x, y, yukseklik=170)
    return o

# ================================================================ TEST GÖRSELLERİ
def P01():
    """Koridorda üç kapı, levhalar; Kerem topla arkadan."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=820)
    for i, (t, ik) in enumerate([("KÜTÜPHANE", "kitap_yigini"), ("YEMEKHANE", "corba_kase"), ("SPOR SALONU", "futbol_topu")]):
        cx = 270 + i * 530
        s.ekle(kapi_levhali(cx - 150, 330, 300, 490, t, ik=ik, fs=44))
        s.ekle(no(cx, 760, i + 1, r=40))
    s.ekle(kisi("kerem_arka", 520, 990, boy=430), ikon("futbol_topu", 610, 800, 90))
    kaydet(s, "P01")

def P02():
    """Okul krokisi: Ece'nin yolu 1-A'dan lavaboya."""
    s = Sahne(1600, 1000)
    kroki_kagidi(s, 30, 20, 1540, 960, "OKULUMUZUN KROKİSİ")
    x0, w = 70, 365
    ust = [("KÜTÜPHANE", "kitap_yigini"), ("SAĞLIK\nODASI", None), ("MÜDÜR\nODASI", None), ("LAVABO", "sabun")]
    alt = [("KANTİN", "sandvic"), ("GİRİŞ", None), ("SPOR\nSALONU", "futbol_topu")]
    for i, (t, ik) in enumerate(ust): s.ekle(oda(x0 + i * w, 120, w, 300, t, ik, ikh=100))
    s.ekle(rect(x0, 420, 4 * w, 150, "#E9EEF3", sw=4), yazi(x0 + 2 * w, 548, "KORİDOR", 44, kalin=True, renk=P["koyu_gri"]))
    s.ekle(rect(x0, 570, w, 300, "#EAF4E4", sw=4), yazi(x0 + w / 2, 680, "1-A SINIFI", 44, kalin=True))
    for i, (t, ik) in enumerate(alt): s.ekle(oda(x0 + (i + 1) * w, 570, w, 300, t, ik, ikh=100))
    for i in range(4):
        s.ekle(rect(x0 + i * w + w / 2 - 50, 410, 100, 20, P["kahve"], sw=2), rect(x0 + i * w + w / 2 - 50, 560, 100, 20, P["kahve"], sw=2))
    s.ekle(kisi("ece_on_duz", x0 + w / 2 - 60, 862, boy=150), ad(x0 + w / 2 + 70, 760, "Ece", RENK["ece"]))
    s.ekle(yol_ciz([(x0 + w / 2, 615), (x0 + w / 2, 465), (x0 + 3.5 * w, 465), (x0 + 3.5 * w, 395)]))
    kaydet(s, "P02")

def P03():
    """Pazartesi ders çizelgesi ve 'Nerede?' sütunu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(30, 30, 1180, 940))
    x0, y0 = 80, 80
    s.ekle(kagit(x0, y0, 1080, 840))
    s.ekle(rect(x0, y0, 1080, 110, "#E9A400", rx=10, sw=3), yazi(x0 + 540, y0 + 76, "1-A SINIFI · PAZARTESİ", 52, kalin=True, renk="#FFFFFF"))
    s.ekle(rect(x0 + 20, y0 + 130, 520, 90, "#FFE9A8", sw=3), yazi(x0 + 280, y0 + 192, "Ders", 46, kalin=True),
           rect(x0 + 540, y0 + 130, 520, 90, "#FFE9A8", sw=3), yazi(x0 + 800, y0 + 192, "Nerede?", 46, kalin=True))
    sat = [("1. Türkçe", "Sınıf", "akilli_tahta"), ("2. Matematik", "Sınıf", "akilli_tahta"),
           ("3. Beden eğitimi", "Spor salonu", "futbol_topu"), ("4. Okuma saati", "Kütüphane", "kitap_yigini")]
    for i, (d, n, ik) in enumerate(sat):
        yy = y0 + 220 + i * 145
        s.ekle(rect(x0 + 20, yy, 520, 145, "#FFFFFF", sw=3), yazi(x0 + 50, yy + 90, d, 46, anchor="start", kalin=True))
        s.ekle(rect(x0 + 540, yy, 520, 145, "#FFFFFF", sw=3), ikon(ik, x0 + 620, yy + 72, 95), yazi(x0 + 700, yy + 90, n, 46, anchor="start"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1420, 990, boy=640, ayna=True))
    kaydet(s, "P03")

def P04():
    """Okul çalışanları panosu."""
    s = Sahne(1600, 1000)
    s.ekle(pano(20, 20, 1560, 960))
    s.ekle(rect(330, 50, 940, 100, "#15936b", rx=14, sw=3), yazi(800, 118, "OKULUMUZDA ÇALIŞANLAR", 52, kalin=True, renk="#FFFFFF"))
    v = [("ogrt_e_on_duz", "Ahmet Bey", "Müdür", 640), ("ogrt_k_on_duz", "Selin Hanım", "Öğretmen", 640),
         ("hizmetli_on_duz", "Hasan Amca", "Temizlik", 560), ("esnaf_on_duz", "Ali Amca", "Kantin", 560)]
    for i, (k, a, g, boy) in enumerate(v):
        x = 60 + i * 375
        s.ekle(kagit(x, 190, 345, 740))
        s.ekle(rect(x + 20, 210, 305, 420, "#DDEFFA", sw=3))
        s.ekle(kirp(f"cal{i}", x + 20, 210, 305, 420, parca(k, x + 172, 210 + 30 + boy, yukseklik=boy)))
        s.ekle(yazi(x + 172, 715, a, 46, kalin=True, renk="#1F4E8C"))
        s.ekle(rect(x + 40, 760, 265, 100, "#FFF3C4", rx=14, sw=3), yazi(x + 172, 827, g, 46, kalin=True))
        s.ekle(raptiye(x + 172, 205))
    kaydet(s, "P04")

def P05():
    """Kantin sırası: Yusuf sırayı bozuyor."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=800)
    k, hh = kart(60, 40, 760, "KANTİN KURALI", ["Sıraya gir.", "Sıranı bekle."], renk="#E07A3F", fs=48)
    s.ekle(k)
    s.ekle(kisi("esnaf_on_duz", 1300, 700, boy=560))
    s.ekle(parca("kantin_tezgah", 1270, 930, genislik=560))
    sira = [("ayse", 260), ("ece", 500), ("kerem", 740)]
    for kk, x in sira:
        s.ekle(kisi(f"{kk}_yan_duz", x, 980, boy=420))
        s.ekle(ad(x, 470, AD[kk], RENK[kk]))
    s.ekle(kisi("yusuf_yan_kosan", 930, 980, boy=400))
    s.ekle(ad(1000, 530, "Yusuf", RENK["yusuf"]))
    s.ekle(balon(1130, 330, "Önce ben\nalacağım!", 1000, 525, fs=48, kalin=True))
    kaydet(s, "P05")

def _resim_grafik(s, baslik, veri, birim_ik, birim_yazi, dx=150, r=56):
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(800, 100, baslik, 52, kalin=True, renk="#8A6100"))
    n = len(veri); rh = min(165, 640 / n)
    for i, (t, ik, k) in enumerate(veri):
        y = 230 + i * rh * 1.0 + (165 - rh) * 0
        s.ekle(rect(60, y - rh / 2 + 6, 1480, rh - 12, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2))
        s.ekle(ikon(ik, 125, y, 100), yazi(190, y + 16, t, 46, anchor="start", kalin=True))
        s.ekle(line(540, y - rh / 2 + 10, 540, y + rh / 2 - 10, sw=3, color=P["gri"]))
        for j in range(k):
            s.ekle(birim_ik(620 + j * dx, y, r))
    s.ekle(rect(520, 880, 560, 76, "#FFFFFF", rx=14, sw=3), birim_ik(585, 918, 30), yazi(640, 934, birim_yazi, 44, anchor="start", kalin=True))

def P06():
    """Resimli grafik: Okulda en sevdiğimiz yer."""
    s = Sahne(1600, 1000)
    _resim_grafik(s, "1-A: OKULDA EN SEVDİĞİMİZ YER",
                  [("Bahçe", "cinar", 6), ("Kütüphane", "kitap_yigini", 4), ("Spor salonu", "futbol_topu", 5), ("Kantin", "sandvic", 2)],
                  lambda x, y, r: yuz(x, y, r), "= 1 öğrenci")
    kaydet(s, "P06")

def _yildiz(x, y, r):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36); rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return poly(pts, "#F7C948", sw=3)

def P07():
    """Resimli grafik: Teneffüste neredeyiz? (yıldız = 1 öğrenci)."""
    s = Sahne(1600, 1000)
    _resim_grafik(s, "TENEFFÜSTE NEREDEYİZ?",
                  [("Bahçe", "cinar", 7), ("Sınıf", "akilli_tahta", 3), ("Kütüphane", "kitap_yigini", 2)],
                  _yildiz, "= 1 öğrenci", dx=130, r=58)
    s.ekle(kisi("kerem_on_gosteren", 1440, 990, boy=300))
    kaydet(s, "P07")

def P08():
    """Ece'nin sabahı, karışık üç resim."""
    s = Sahne(1600, 640)
    pw, ph = 500, 580
    # 1: sınıfta oturuyor
    k1 = [masa_on(250, 360, 230, bacak=180), kisi("ece_yan_oturan", 190, 560, boy=300), ikon("kitap_acik", 360, 345, 60)]
    # 2: okul kapısından giriyor
    k2 = [parca("okul_kapisi", 330, 560, yukseklik=330), kisi("ece_yan_yuruyen", 120, 560, boy=300), ikon("okul_cantasi", 70, 470, 70),
          circle(440, 70, 40, "#F7C948", sw=3)]
    # 3: koridorda sınıf kapısı
    k3 = [rect(0, 0, pw, 480, "#F6EBD6", sw=0), rect(0, 480, pw, 100, "#DCC6A0", sw=0),
          rect(260, 150, 180, 330, "#C99B6A", sw=3), circle(420, 330, 10, "#E3C79B", sw=3),
          rect(270, 70, 160, 70, "#FFFFFF", rx=10, sw=3), yazi(350, 122, "1-A", 46, kalin=True, renk="#1F4E8C"),
          kisi("ece_yan_yuruyen", 140, 560, boy=300)]
    for i, (ic, ap) in enumerate([(k1, "ap_sinif"), (k2, "ap_okul_bahce"), (k3, None)]):
        panel(s, 25 + i * 525, 30, pw, ph, ic, ap=ap, numara=i + 1, kx=0.15)
    kaydet(s, "P08")

def P09():
    """Kütüphane: Kerem bağırıyor, Ayşe'nin balonu soru işaretli."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_kutuphane", h=1000, kx=0.5))
    k, hh = kart(470, 30, 660, "KÜTÜPHANE KURALI", ["Sessiz olalım."], renk="#8A6BB8", fs=50, sol=False)
    s.ekle(k)
    s.ekle(kisi("yusuf_yan_oturan", 170, 980, boy=420), ikon("kitap_acik", 300, 720, 80))
    s.ekle(kisi("kerem_on_gosteren", 760, 980, boy=440), kisi("ayse_on_sus_isareti", 1250, 980, boy=440))
    s.ekle(ad(760, 900, "Kerem", RENK["kerem"]), ad(1250, 900, "Ayşe", RENK["ayse"]), ad(170, 900, "Yusuf", RENK["yusuf"]))
    s.ekle(balon(620, 320, "Yusuf! Gel,\nşuna bak!", 740, 530, fs=50, kalin=True))
    s.ekle(soru_balonu(1300, 330, 1250, 520))
    kaydet(s, "P09")

def P10():
    """Sınıf oturma planı (yukarıdan)."""
    s = Sahne(1600, 1000)
    kroki_kagidi(s, 60, 20, 1480, 960, "1-A SINIFININ PLANI")
    x0, y0, w0, h0 = 140, 120, 1320, 820
    s.ekle(rect(x0, y0, w0, h0, "#FFFFFF", sw=5))
    s.ekle(rect(500, y0 + 20, 600, 70, "#2F5D46", rx=6, sw=3), yazi(800, y0 + 72, "TAHTA", 44, kalin=True, renk="#FFFFFF"))
    s.ekle(rect(x0 + 40, y0 + 110, 300, 130, "#D9B98C", rx=8, sw=3), cok_satir(x0 + 190, y0 + 163, ["ÖĞRETMEN", "MASASI"], 44, kalin=True))
    # kapı sol ön
    s.ekle(rect(x0 - 22, y0 + 260, 44, 190, "#C99B6A", sw=3))
    s.ekle(f'<text x="{x0+62}" y="{y0+355}" font-family="{FONT}" font-size="44" font-weight="bold" fill="{KOYU}" text-anchor="middle" transform="rotate(-90 {x0+62} {y0+355})">KAPI</text>')
    # pencere sağ duvar
    s.ekle(rect(x0 + w0 - 22, y0 + 100, 44, 300, P["acik_mavi"], sw=3))
    s.ekle(f'<text x="{x0+w0-62}" y="{y0+250}" font-family="{FONT}" font-size="44" font-weight="bold" fill="#1F4E8C" text-anchor="middle" transform="rotate(90 {x0+w0-62} {y0+250})">PENCERE</text>')
    # çöp kutusu sol arka, kitaplık sağ arka
    s.ekle(ikon("cop_kutusu_sinif", x0 + 80, y0 + h0 - 110, 120), yazi(x0 + 175, y0 + h0 - 60, "ÇÖP KUTUSU", 44, anchor="start", kalin=True))
    s.ekle(rect(x0 + w0 - 360, y0 + h0 - 90, 330, 70, "#8A5A35", rx=6, sw=3), yazi(x0 + w0 - 195, y0 + h0 - 40, "KİTAPLIK", 44, kalin=True, renk="#FFFFFF"))
    plan = [["Ece", "Ayşe", "boş"], ["Kerem", "boş", "Yusuf"]]
    for r_, sat in enumerate(plan):
        for c, a in enumerate(sat):
            bx, by = x0 + 330 + c * 310, y0 + 290 + r_ * 220
            s.ekle(masa_ust_plan(bx, by, 260, 120, a, a != "boş"))
    kaydet(s, "P10")

def P11():
    """Sınıf askılığı: Ayşe'nin askısı boş, montu sandalyede."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=840)
    s.ekle(rect(80, 150, 1100, 60, P["ahsap"], rx=8, sw=3))
    renk = {"ece": "#E8879C", "kerem": "#4A90C8", "ayse": None, "yusuf": "#D9574F"}
    for i, kk in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        cx = 220 + i * 275
        s.ekle(circle(cx, 200, 16, P["koyu_gri"], sw=2))
        if renk[kk]: s.ekle(mont(cx, 210, renk[kk]))
        s.ekle(rect(cx - 115, 560, 230, 80, "#FFFFFF", rx=12, sw=3), yazi(cx, 616, AD[kk].upper(), 46, kalin=True, renk=RENK[kk]))
    s.ekle(sandalye(1470, 840, renk=P["mavi"]), mont(1470, 380, "#5E9E52"))
    s.ekle(kisi("ece_yan_duz", 330, 990, boy=330), kisi("kerem_yan_duz", 600, 990, boy=330))
    s.ekle(kisi("ogrt_k_on_duz", 1270, 990, boy=500))
    kaydet(s, "P11")

def P12():
    """Okulun dört bölümü, numaralı fotoğraflar."""
    s = Sahne(1600, 1240)
    pw, ph = 760, 500
    poz = [(27, 27), (813, 27), (27, 640), (813, 640)]
    gym = [rect(0, 0, pw, 330, "#DDEBF5", sw=0), rect(0, 330, pw, 170, "#E3B979", sw=0), line(0, 330, pw, 330, sw=3),
           circle(380, 420, 70, "none", sw=4), rect(40, 120, 140, 200, "#FFFFFF", sw=3), kisi("kerem_yan_kosan", 300, 480, boy=280), ikon("futbol_topu", 430, 455, 50),
           kisi("yusuf_yan_kosan", 560, 480, boy=280, ayna=True)]
    yemek = [rect(0, 0, pw, 330, "#FBEFD9", sw=0), rect(0, 330, pw, 170, "#D8C3A0", sw=0), masa_on(160, 330, 460, bacak=140),
             kisi("ece_yan_yemek_yiyen", 120, 480, boy=280), kisi("ayse_yan_yemek_yiyen", 650, 480, boy=280, ayna=True),
             ikon("corba_kase", 330, 310, 60), ikon("corba_kase", 460, 310, 60)]
    kut = [kisi("ayse_yan_oturan", 400, 480, boy=280), ikon("kitap_acik", 500, 330, 60)]
    sahne_ = [kisi("ece_on_el_sallayan", 380, 330, boy=170), kisi("yusuf_arka", 200, 500, boy=220), kisi("kerem_arka", 560, 500, boy=220)]
    ic = [(kut, "ap_kutuphane", "KÜTÜPHANE"), (yemek, None, "YEMEKHANE"), (gym, None, "SPOR SALONU"), (sahne_, "ap_sahne", "KONFERANS SALONU")]
    for i, ((x, y), (k, ap, t)) in enumerate(zip(poz, ic)):
        panel(s, x, y, pw, ph, k, ap=ap, numara=i + 1)
        s.ekle(yazi(x + pw / 2, y + ph + 62, f"{i+1}. {t}", 46, kalin=True))
    kaydet(s, "P12")

def P13():
    """Tatbikat krokisi: yeşil oklar arka kapıya."""
    s = Sahne(1600, 1000)
    kroki_kagidi(s, 30, 20, 1540, 960, "ACİL DURUMDA ÇIKIŞ YOLU")
    x0, y0 = 90, 130
    for i, (t, ik) in enumerate([("1-A SINIFI", None), ("1-B SINIFI", None), ("KÜTÜPHANE", "kitap_yigini")]):
        s.ekle(oda(x0 + i * 340, y0, 340, 280, t, ik, dolgu="#EAF4E4" if i == 0 else "#FFF8E6", ikh=90))
    s.ekle(rect(x0, y0 + 280, 1020, 150, "#E9EEF3", sw=4), yazi(x0 + 510, y0 + 412, "KORİDOR", 44, kalin=True, renk=P["koyu_gri"]))
    for i, (t, ik) in enumerate([("KANTİN", "sandvic"), ("ÖN KAPI", None), ("LAVABO", "sabun")]):
        s.ekle(oda(x0 + i * 340, y0 + 430, 340, 260, t, ik, ikh=90))
    # arka kapı sağda
    s.ekle(rect(x0 + 1020 - 10, y0 + 300, 20, 110, "#8A5A35", sw=2))
    s.ekle(yazi(x0 + 1100, y0 + 230, "ARKA", 44, kalin=True), yazi(x0 + 1100, y0 + 280, "KAPI", 44, kalin=True))
    # ön kapı işareti
    s.ekle(rect(x0 + 340 + 120, y0 + 680, 100, 20, "#8A5A35", sw=2))
    # toplanma alanı
    s.ekle(rect(x0 + 1195, y0 + 180, 265, 420, "#CFEAC0", rx=20, sw=4))
    s.ekle(ikon("toplanma_alani", x0 + 1327, y0 + 330, 200), cok_satir(x0 + 1327, y0 + 480, ["TOPLANMA", "ALANI"], 44, kalin=True, renk="#2E6B2A"))
    # yeşil oklar
    for ax in [x0 + 230, x0 + 470, x0 + 710, x0 + 930]:
        s.ekle(ok(ax - 80, y0 + 330, ax + 60, y0 + 330, renk="#1E9E4A", k=14, uc=40))
    s.ekle(ok(x0 + 1035, y0 + 345, x0 + 1190, y0 + 345, renk="#1E9E4A", k=14, uc=40))
    s.ekle(ok(x0 + 170, y0 + 230, x0 + 170, y0 + 300, renk="#1E9E4A", k=14, uc=36))
    kaydet(s, "P13")

def P14():
    """Tatbikat: toplanma alanı; Kerem okula geri koşuyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(parca("toplanma_alani", 1250, 640, yukseklik=380))
    s.ekle(rect(1095, 300, 310, 140, "#2E8B57", rx=10, sw=0), cok_satir(1250, 360, ["TOPLANMA", "ALANI"], 46, kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("ogrt_k_on_duz", 1450, 980, boy=560))
    for kk, x in [("ece", 900), ("ayse", 1070), ("yusuf", 1240)]:
        s.ekle(kisi(f"{kk}_on_duz", x, 980, boy=380))
    s.ekle(kisi("kerem_yan_kosan", 330, 980, boy=400, ayna=True))
    s.ekle(ad(180, 560, "Kerem", RENK["kerem"]))
    s.ekle(balon(520, 330, "Çantamı\nalayım!", 400, 600, fs=50, kalin=True))
    kaydet(s, "P14")

def _lavabo_panel(cocuk, extra=()):
    ic = [rect(0, 0, 500, 580, "#E8F1F5", sw=0)]
    for i in range(0, 500, 62):
        for j in range(0, 420, 62): ic.append(rect(i, j, 62, 62, "#E8F1F5", sw=1))
    ic += [rect(0, 420, 500, 160, "#C9D6DE", sw=0), line(0, 420, 500, 420, sw=3)]
    return ic

def P15():
    """Lavabo: üç resim."""
    s = Sahne(1600, 640)
    pw, ph = 500, 580
    k1 = _lavabo_panel(None) + [parca("musluk_lavabo_acik", 150, 380, genislik=250), rect(140, 380, 20, 180, "#FFFFFF", sw=2),
                                kisi("yusuf_yan_yuruyen", 390, 560, boy=330)]
    k2 = _lavabo_panel(None) + [parca("musluk_lavabo_acik", 290, 380, genislik=250), ikon("sabun", 420, 250, 60),
                                kisi("ece_yan_duz", 120, 560, boy=330), circle(215, 230, 16, "#FFFFFF", sw=2), circle(240, 205, 12, "#FFFFFF", sw=2), circle(200, 200, 10, "#FFFFFF", sw=2)]
    k3 = _lavabo_panel(None) + [parca("musluk_lavabo_acik", 250, 380, genislik=250), kisi("kerem_yan_duz", 110, 560, boy=330),
                                kisi("ayse_on_uzgun", 410, 560, boy=330), balon(300, 95, "Islattın beni!", 400, 220, fs=44, W=500)]
    for a in range(6):
        k3.append(ellipse(300 + a * 18, 200 + (a % 3) * 30, 9, 14, "#7FB4D4", sw=2))
    for i, ic in enumerate([k1, k2, k3]):
        panel(s, 25 + i * 525, 30, pw, ph, ic, numara=i + 1)
    kaydet(s, "P15")

def P16():
    """Kat panosu."""
    s = Sahne(1600, 1000)
    duvar(s, H=1000, zemin=880)
    x0, y0, w0 = 60, 40, 1100
    s.ekle(kagit(x0, y0, w0, 820, "#FFFFFF"))
    s.ekle(rect(x0, y0, w0, 100, "#1F4E8C", rx=10, sw=3), yazi(x0 + w0 / 2, y0 + 70, "OKULUMUZUN KATLARI", 52, kalin=True, renk="#FFFFFF"))
    katlar = [("2. KAT", [("Müdür odası", None), ("Öğretmenler odası", None)]),
              ("1. KAT", [("1. sınıflar", "okul_cantasi"), ("Kütüphane", "kitap_yigini")]),
              ("ZEMİN KAT", [("Kantin", "sandvic"), ("Spor salonu", "futbol_topu")])]
    for i, (k, odalar) in enumerate(katlar):
        yy = y0 + 130 + i * 225
        s.ekle(rect(x0 + 20, yy, 300, 205, "#FFE9A8", sw=3), yazi(x0 + 170, yy + 120, k, 46, kalin=True))
        for j, (o, ik) in enumerate(odalar):
            xx = x0 + 320 + j * 380
            s.ekle(rect(xx, yy, 380, 205, "#FFFFFF", sw=3))
            if ik: s.ekle(ikon(ik, xx + 190, yy + 70, 90))
            sat = o.split(" ") if not ik and len(o) > 12 else [o]
            ty = yy + (150 if ik else (88 if len(sat) > 1 else 118))
            s.ekle(cok_satir(xx + 190, ty, sat, 44, kalin=True))
    s.ekle(kisi("anne_yan_duz", 1300, 990, boy=600, ayna=True), kisi("kerem_on_gosteren", 1480, 990, boy=420, ayna=True))
    kaydet(s, "P16")

def P17():
    """Kayıp eşya dolabı."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=850)
    x0, y0, w0, h0 = 120, 60, 760, 790
    s.ekle(rect(x0, y0, w0, h0, "#B98E5A", rx=8, sw=4), rect(x0 + 25, y0 + 170, w0 - 50, h0 - 195, "#F5E9D3", sw=3))
    s.ekle(rect(x0 + 40, y0 + 20, w0 - 80, 130, "#FFFFFF", rx=10, sw=3),
           yazi(x0 + w0 / 2, y0 + 75, "KAYIP EŞYA", 50, kalin=True, renk="#C0392B"),
           yazi(x0 + w0 / 2, y0 + 130, "Hasan Amca'ya sorunuz.", 44, kalin=True))
    s.ekle(line(x0 + 25, y0 + 480, x0 + w0 - 25, y0 + 480, sw=6))
    s.ekle(ikon("su_matarasi", x0 + 150, y0 + 360, 220), rect(x0 + 85, y0 + 320, 130, 66, "#FFFFFF", rx=8, sw=3), yazi(x0 + 150, y0 + 369, "ECE", 46, kalin=True))
    s.ekle(ikon("kalemlik", x0 + 400, y0 + 400, 130), ikon("beslenme_cantasi", x0 + 610, y0 + 390, 150))
    s.ekle(mont(x0 + 200, y0 + 500, "#8A6BB8"), ikon("okul_cantasi", x0 + 520, y0 + 650, 230))
    s.ekle(kisi("hizmetli_yan_duz", 1080, 990, boy=600, ayna=True), kisi("ece_yan_duz", 1350, 990, boy=420, ayna=True))
    kaydet(s, "P17")

def _sinif_panel(dagik):
    ic = [masa_on(60, 380, 200, bacak=140), masa_on(300, 380, 200, bacak=140), ikon("cop_kutusu_sinif", 640, 470, 120)]
    if dagik:
        for x, y in [(90, 540), (230, 555), (380, 535), (520, 560), (300, 520), (600, 545)]:
            ic.append(kagit_top(x, y, 34))
    return ic

def P18():
    """Teneffüsten önce / sonra."""
    s = Sahne(1600, 700)
    pw, ph = 760, 580
    panel(s, 27, 20, pw, ph, _sinif_panel(False), ap="ap_sinif", numara=1, kx=0.6)
    panel(s, 813, 20, pw, ph, _sinif_panel(True), ap="ap_sinif", numara=2, kx=0.6)
    s.ekle(yazi(27 + pw / 2, 670, "Teneffüsten önce", 46, kalin=True), yazi(813 + pw / 2, 670, "Teneffüsten sonra", 46, kalin=True))
    kaydet(s, "P18")

def P19():
    """Koliler ve bölüm kapıları."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=880)
    for i, (t, ik) in enumerate([("LAVABO", "sabun"), ("KÜTÜPHANE", "kitap_yigini"), ("SPOR SALONU", "futbol_topu")]):
        cx = 230 + i * 440
        s.ekle(kapi_levhali(cx - 130, 230, 260, 400, t, fs=44))
    for i, ik in enumerate(["kitap_yigini", "futbol_topu", "sabun"]):
        cx = 280 + i * 360
        s.ekle(parca("koli", cx, 960, yukseklik=230))
        s.ekle(circle(cx, 840, 62, "#FFFFFF", sw=3), ikon(ik, cx, 840, 80), no(cx - 110, 760, i + 1, r=40))
    s.ekle(kisi("hizmetli_yan_gosteren", 1420, 990, boy=600, ayna=True))
    kaydet(s, "P19")

def P20():
    """Yön levhası; Ece soruyor, Hasan Amca'nın balonu boş (soru işaretli)."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=850)
    s.ekle(rect(330, 40, 940, 260, "#1F4E8C", rx=18, sw=4))
    s.ekle(ok(640, 115, 400, 115, renk="#FFFFFF", k=14, uc=44), yazi(700, 135, "KÜTÜPHANE", 56, anchor="start", kalin=True, renk="#FFFFFF"))
    s.ekle(yazi(420, 245, "LAVABO", 56, anchor="start", kalin=True, renk="#FFFFFF"), ok(960, 225, 1200, 225, renk="#FFFFFF", k=14, uc=44))
    s.ekle(line(330, 170, 1270, 170, sw=3, color="#FFFFFF"))
    s.ekle(kisi("ece_yan_duz", 520, 990, boy=430), kisi("hizmetli_yan_duz", 1060, 990, boy=600, ayna=True))
    s.ekle(balon(300, 460, "Lavabo\nnerede?", 480, 600, fs=50))
    s.ekle(soru_balonu(1300, 470, 1100, 470))
    kaydet(s, "P20")

def P21():
    """'Sınıfımızda neler var?' kartları."""
    s = Sahne(1600, 1000)
    s.ekle(pano(20, 20, 1180, 960))
    s.ekle(rect(150, 45, 920, 100, "#E9A400", rx=14, sw=3), yazi(610, 113, "SINIFIMIZDA NELER VAR?", 50, kalin=True, renk="#FFFFFF"))
    v = [("Tahta", "akilli_tahta"), ("Çöp kutusu", "cop_kutusu_sinif"), ("Yatak", "yatak_yan"), ("Kitaplık", "kitaplik")]
    for i, (t, ik) in enumerate(v):
        x, y = 70 + (i % 2) * 555, 180 + (i // 2) * 395
        s.ekle(kagit(x, y, 525, 365))
        s.ekle(ikon(ik, x + 262, y + 150, 220), yazi(x + 262, y + 330, t, 50, kalin=True, renk="#1F4E8C"), raptiye(x + 262, y + 16))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1400, 990, boy=640, ayna=True))
    kaydet(s, "P21")

def P22():
    """Sınıf görevleri tablosu."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=20, sw=4))
    s.ekle(yazi(800, 100, "1-A SINIF GÖREVLERİ", 54, kalin=True, renk="#8A6100"))
    x0, y0, c1, c2, rh = 80, 150, 900, 540, 170
    s.ekle(rect(x0, y0, c1, 90, "#FFE9A8", sw=3), yazi(x0 + c1 / 2, y0 + 62, "Görev", 46, kalin=True),
           rect(x0 + c1, y0, c2, 90, "#FFE9A8", sw=3), yazi(x0 + c1 + c2 / 2, y0 + 62, "Kim yapacak?", 46, kalin=True))
    v = [("Çiçekleri sulamak", "sulama_kabi", "ece"), ("Tahtayı silmek", "akilli_tahta", "kerem"),
         ("Kitaplığı düzenlemek", "kitaplik", "ayse"), ("Panoyu düzenlemek", "pano_bos", "yusuf")]
    for i, (t, ik, kk) in enumerate(v):
        yy = y0 + 90 + i * rh
        s.ekle(rect(x0, yy, c1, rh, "#FFFFFF", sw=3), ikon(ik, x0 + 100, yy + rh / 2, 130), yazi(x0 + 200, yy + rh / 2 + 17, t, 48, anchor="start", kalin=True))
        s.ekle(rect(x0 + c1, yy, c2, rh, "#F4F6F8", sw=3))
        s.ekle(kirp(f"gv{i}", x0 + c1 + 20, yy + 10, 170, rh - 20, kisi(f"{kk}_on_duz", x0 + c1 + 105, yy + 10 + 400, boy=400)))
        s.ekle(yazi(x0 + c1 + 220, yy + rh / 2 + 17, AD[kk], 50, anchor="start", kalin=True, renk=RENK[kk]))
    kaydet(s, "P22")

def P23():
    """Kütüphane rafı renkli etiketler; Kerem'in kitabı."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=880, renk="#EFE3CC")
    raf = [("MASALLAR", "#D9574F"), ("HAYVANLAR", "#3E9B4F"), ("BİLMECELER", "#3C78C3")]
    for i, (t, r) in enumerate(raf):
        x = 30 + i * 355
        s.ekle(parca("kitaplik", x + 170, 860, genislik=330))
        s.ekle(rect(x + 5, 380, 330, 100, r, rx=12, sw=3), yazi(x + 170, 446, t, 44, kalin=True, renk="#FFFFFF"))
    # kitap kapağı (büyük)
    bx, by = 1110, 60
    s.ekle(rect(bx + 8, by + 10, 450, 520, "#000000", rx=12, sw=0, extra='fill-opacity="0.15"'), rect(bx, by, 450, 520, "#FFF8E6", rx=12, sw=4))
    s.ekle(rect(bx, by, 40, 520, "#C9B08A", sw=3), ikon("kedi", bx + 230, by + 250, 230))
    s.ekle(circle(bx + 340, by + 440, 50, "#3E9B4F", sw=3))
    s.ekle(yazi(bx + 230, by + 75, "Kerem'in kitabı", 44, kalin=True, renk="#1F4E8C"))
    s.ekle(kisi("kerem_on_gosteren", 1340, 990, boy=360))
    kaydet(s, "P23")

def P24():
    """Okul gezisi planı: numaralı duraklar."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(800, 100, "1-A SINIFININ OKUL GEZİSİ", 54, kalin=True, renk="#8A6100"))
    duraklar = [("Sınıf", "akilli_tahta", 280, 330), ("Kütüphane", "kitap_yigini", 1320, 330), ("Kantin", "sandvic", 1320, 740), ("Bahçe", "cinar", 280, 740)]
    for i in range(3):
        (_, _, x1, y1), (_, _, x2, y2) = duraklar[i], duraklar[i + 1]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        s.ekle(ok(x1 + dx / L * 220, y1 + dy / L * 170, x2 - dx / L * 220, y2 - dy / L * 170, renk="#C0392B", k=12, uc=44, kesik=True))
    for i, (t, ik, x, y) in enumerate(duraklar):
        s.ekle(rect(x - 200, y - 150, 400, 300, "#FFFFFF", rx=24, sw=4))
        s.ekle(ikon(ik, x, y - 30, 150), yazi(x, y + 115, t, 48, kalin=True), no(x - 200, y - 150, i + 1, r=48))
    s.ekle(kisi("ece_on_duz", 730, 620, boy=240), kisi("yusuf_on_duz", 870, 620, boy=240))
    kaydet(s, "P24")

def P25():
    """Spor salonu kuralları; Yusuf topu yerde bırakıp çıkıyor."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 640, "#DDEBF5", sw=0), rect(0, 640, 1600, 360, "#E3B979", sw=0), line(0, 640, 1600, 640, sw=4))
    for x in range(0, 1600, 160): s.ekle(line(x, 640, x - 80, 1000, sw=1.5, color="#C99A5B"))
    k, hh = kart(40, 30, 860, "SPOR SALONU KURALLARI", ["1. Spor ayakkabısı giy.", "2. Topu sepete koy."], renk="#15936b", fs=48)
    s.ekle(k)
    s.ekle(parca("kapi_on", 1430, 640, yukseklik=420))
    s.ekle(parca("sepet", 1020, 760, yukseklik=170), ikon("futbol_topu", 990, 610, 70), ikon("futbol_topu", 1060, 615, 70))
    s.ekle(kisi("ayse_yan_duz", 870, 960, boy=400), ikon("futbol_topu", 970, 700, 70))
    s.ekle(kisi("yusuf_yan_yuruyen", 1260, 960, boy=400), ikon("futbol_topu", 1120, 930, 75))
    s.ekle(ad(1260, 480, "Yusuf", RENK["yusuf"]), ad(870, 480, "Ayşe", RENK["ayse"]))
    s.ekle(kisi("ogrt_e_yan_duz", 220, 980, boy=600))
    kaydet(s, "P25")

def P26():
    """Yemekhane masası: 6 sandalye, 4 tabak."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=760)
    lv, lw, lh = levha(800, 40, "YEMEKHANE", "corba_kase", renk="#C0392B", fs=54)
    s.ekle(lv)
    for i in range(6):
        cx = 260 + i * 216
        s.ekle(rect(cx - 70, 330, 140, 250, P["mavi"], rx=14, sw=3))
    s.ekle(rect(110, 560, 1380, 50, P["ahsap"], rx=10, sw=3), rect(150, 610, 30, 300, P["kahve"], sw=3), rect(1420, 610, 30, 300, P["kahve"], sw=3))
    for i in [0, 1, 3, 5]:
        cx = 260 + i * 216
        s.ekle(ellipse(cx, 560, 90, 22, "#FFFFFF", sw=3), ellipse(cx, 556, 55, 12, "#F1F1F1", sw=2))
    s.ekle(kisi("ayse_yan_duz", 1520, 990, boy=420, ayna=True))
    kaydet(s, "P26")

def P27():
    """Zil çaldı: kural kartı, üç çocuk sırada, Kerem hâlâ top oynuyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    k, hh = kart(40, 30, 700, "ZİL ÇALINCA", ["Oyunu bırak.", "Sıraya gir."], renk="#E07A3F", fs=50, sol=False)
    s.ekle(k)
    s.ekle(parca("okul_zili", 900, 300, yukseklik=220))
    s.ekle(kisi("ogrt_k_yan_duz", 1480, 990, boy=580, ayna=True))
    for kk, x in [("ece", 1290), ("ayse", 1120), ("yusuf", 950)]:
        s.ekle(kisi(f"{kk}_yan_duz", x, 990, boy=380))
    s.ekle(kisi("kerem_yan_kosan", 330, 990, boy=400, ayna=True), ikon("futbol_topu", 170, 950, 80))
    s.ekle(ad(330, 530, "Kerem", RENK["kerem"]))
    kaydet(s, "P27")

def P28():
    """Müdür odası kapısı ve yazısı; Kerem elinde kâğıtla."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=880)
    s.ekle(kapi_levhali(560, 330, 360, 550, "MÜDÜR ODASI", fs=50))
    s.ekle(rect(575, 420, 330, 190, "#FFFFFF", rx=10, sw=3), cok_satir(740, 478, ["Kapıyı", "çalıp", "bekleyiniz."], 44, kalin=True))
    s.ekle(kisi("kerem_yan_duz", 300, 990, boy=430))
    s.ekle(rect(370, 640, 110, 140, "#FFFFFF", sw=3), line(385, 670, 465, 670, sw=2), line(385, 700, 465, 700, sw=2), line(385, 730, 445, 730, sw=2))
    s.ekle(parca("saksi_bitki", 1120, 880, yukseklik=260), kisi("hizmetli_on_duz", 1400, 990, boy=600))
    kaydet(s, "P28")

def P29():
    """Sınıf panosu üç bölüm; Ayşe elinde resmiyle."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(30, 30, 1200, 760))
    bol = [("DUYURULAR", "#3C78C3"), ("RESİMLERİMİZ", "#E07A3F"), ("KURALLARIMIZ", "#15936b")]
    for i, (t, r) in enumerate(bol):
        x = 45 + i * 395
        s.ekle(rect(x, 60, 385, 90, r, rx=10, sw=3), yazi(x + 192, 120, t, 44, kalin=True, renk="#FFFFFF"))
    # duyuru kağıtları
    s.ekle(kagit(90, 190, 300, 230), parca("okul_zili", 240, 400, yukseklik=170), kagit(120, 460, 260, 280), ikon("toplanma_alani", 250, 600, 200))
    # resimler
    for j, (x, y) in enumerate([(460, 190), (590, 420)]):
        s.ekle(kagit(x, y, 220, 200), circle(x + 160, y + 60, 30, "#F7C948", sw=2),
               poly([(x + 40, y + 170), (x + 40, y + 110), (x + 90, y + 70), (x + 140, y + 110), (x + 140, y + 170)], "#E9A4A4", sw=2))
    # kurallar (ikonlu)
    s.ekle(kagit(850, 190, 365, 560))
    for k_, (ik, t) in enumerate([("cop_kutusu_sinif", "Çöpe at."), ("kitap_acik", "Düzenli ol."), ("ayse_on_sus_isareti", "Sessiz ol.")]):
        yy = 290 + k_ * 170
        s.ekle(ikon(ik, 895, yy, 80 if ik != "ayse_on_sus_isareti" else 130), yazi(945, yy + 15, t, 44, anchor="start", kalin=True))
    s.ekle(kisi("ayse_on_gosteren", 1470, 990, boy=480, ayna=True))
    s.ekle(kagit(1250, 640, 200, 180), circle(1410, 690, 28, "#F7C948", sw=2), ikon("cicek_saksi_pembe", 1320, 760, 100))
    kaydet(s, "P29")

def P30():
    """Koridorda üç sınıf kapısı; Kerem 1-B önünde (arkadan)."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=820)
    for i, (t, r) in enumerate([("2-A", "#A7C7E7"), ("1-B", "#F3C98B"), ("1-A", "#B5D99C")]):
        cx = 270 + i * 530
        s.ekle(kapi_levhali(cx - 150, 300, 300, 520, t, renk=r, fs=60))
    s.ekle(kisi("kerem_arka", 800, 990, boy=450))
    s.ekle(balon(1110, 580, "Benim sınıfım\n1-A.", 880, 690, fs=48))
    kaydet(s, "P30")

def P31():
    """Sağlık odası."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_hastane", h=1000))
    lv, lw, lh = levha(800, 30, "SAĞLIK ODASI", None, renk="#C0392B", fs=54)
    s.ekle(lv)
    s.ekle(rect(800 - lw / 2 - 120, 30, 100, 100, "#FFFFFF", rx=10, sw=3), rect(800 - lw / 2 - 85, 45, 30, 70, "#D0312D", sw=0), rect(800 - lw / 2 - 105, 65, 70, 30, "#D0312D", sw=0))
    s.ekle(kisi("doktor_yan_duz", 520, 990, boy=600), kisi("ayse_yan_oturan", 820, 990, boy=420, ayna=True))
    s.ekle(ikon("ilac_seti", 1150, 760, 160), kisi("ogrt_k_yan_duz", 1400, 990, boy=580, ayna=True))
    kaydet(s, "P31")

def P32():
    """Sınıfta numaralı üç eşya; Ece elinde kâğıt çöpü."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(1180, 120, 380, 300), kagit(1220, 160, 140, 110), kagit(1390, 180, 130, 120))
    s.ekle(ikon("cop_kutusu_sinif", 1000, 780, 200))
    s.ekle(no(110, 200, 1, r=48), no(1370, 80, 2, r=48), no(1000, 640, 3, r=48))
    s.ekle(kisi("ece_on_duz", 640, 890, boy=460), kagit_top(735, 690, 38))
    kaydet(s, "P32")

# ================================================================ OYSS GÖRSELLERİ
def P33():
    """İkinci okul krokisi: 1-B'den lavaboya yol anlatma."""
    s = Sahne(1600, 1000)
    kroki_kagidi(s, 30, 20, 1540, 960, "BİZİM OKULUN KROKİSİ")
    x0, w = 70, 365
    ust = [("1-A SINIFI", None), (None, None), ("KANTİN", "sandvic"), ("SAĞLIK\nODASI", None)]
    alt = [("KÜTÜPHANE", "kitap_yigini"), ("GİRİŞ", None), ("LAVABO", "sabun"), ("SPOR\nSALONU", "futbol_topu")]
    for i, (t, ik) in enumerate(ust):
        if t: s.ekle(oda(x0 + i * w, 120, w, 300, t, ik, ikh=100))
    s.ekle(rect(x0 + w, 120, w, 300, "#EAF4E4", sw=4), yazi(x0 + 1.5 * w, 200, "1-B SINIFI", 44, kalin=True))
    s.ekle(rect(x0, 420, 4 * w, 150, "#E9EEF3", sw=4), yazi(x0 + 2 * w, 512, "KORİDOR", 44, kalin=True, renk=P["koyu_gri"]))
    for i, (t, ik) in enumerate(alt): s.ekle(oda(x0 + i * w, 570, w, 300, t, ik, ikh=100))
    for i in range(4):
        s.ekle(rect(x0 + i * w + w / 2 - 50, 410, 100, 20, P["kahve"], sw=2), rect(x0 + i * w + w / 2 - 50, 560, 100, 20, P["kahve"], sw=2))
    s.ekle(kisi("yusuf_on_duz", x0 + 1.5 * w - 60, 405, boy=150), ad(x0 + 1.5 * w + 70, 300, "Yusuf", RENK["yusuf"]))
    kaydet(s, "P33")

def P34():
    """Okul bahçesinde çalışanlar, ad etiketli."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(kisi("hizmetli_yan_gosteren", 200, 980, boy=560))
    s.ekle(kisi("esnaf_on_duz", 680, 900, boy=520), parca("kantin_tezgah", 680, 990, genislik=440))
    s.ekle(kisi("ogrt_e_on_duz", 1110, 980, boy=580))
    s.ekle(kisi("ogrt_k_yan_duz", 1460, 980, boy=560, ayna=True))
    for x, t in [(200, "Hasan Amca"), (680, "Ali Amca"), (1110, "Ahmet Bey"), (1425, "Selin Hanım")]:
        s.ekle(ad(x, 290, t, "#1F4E8C"))
    kaydet(s, "P34")

def P35():
    """Sınıfta numaralı beş eşya."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(1180, 140, 380, 280), kagit(1220, 180, 140, 110), kagit(1390, 200, 130, 120))
    s.ekle(ikon("cop_kutusu_sinif", 1480, 800, 170))
    s.ekle(no(110, 200, 1, r=48), no(460, 500, 2, r=48), no(870, 120, 3, r=48), no(1370, 100, 4, r=48), no(1480, 660, 5, r=48))
    s.ekle(kisi("kerem_yan_oturan", 1180, 890, boy=360, ayna=True))
    kaydet(s, "P35")

def P36():
    """El yıkama adımları, karışık dört resim."""
    s = Sahne(1600, 1260)
    pw, ph = 760, 520
    def el(ic_):
        return [rect(0, 0, pw, ph, "#E8F1F5", sw=0)] + ic_
    karelr = [
        el([ikon("havlu", 380, 280, 300)]),
        el([parca("musluk_lavabo_acik", 380, 470, genislik=480)]),
        el([ikon("sabun", 380, 280, 300)]),
        el([parca("musluk_lavabo_acik", 330, 470, genislik=420), ikon("sabun", 620, 250, 120)] + [circle(250 + a * 45, 330 + (a % 2) * 25, 18, "#FFFFFF", sw=2) for a in range(5)]),
    ]
    adlar = ["Kurularız.", "Islatırız.", "Sabunlarız.", "Duruları­z."]
    adlar[3] = "Durularız."
    for i, ic_ in enumerate(karelr):
        x, y = 27 + (i % 2) * 786, 27 + (i // 2) * 615
        panel(s, x, y, pw, ph, ic_)
        s.ekle(no(x + 50, y + 50, "ABCD"[i], r=44))
        s.ekle(yazi(x + pw / 2, y + ph + 54, adlar[i], 48, kalin=True))
    kaydet(s, "P36")

def _kitap_ik(x, y, r):
    return rect(x - r * 0.7, y - r * 0.85, r * 1.4, r * 1.7, "#3C78C3", rx=6, sw=3) + rect(x - r * 0.7, y - r * 0.85, r * 0.3, r * 1.7, "#2A5A99", sw=2)

def P37():
    """Resimli grafik: Kütüphaneden aldığımız kitaplar."""
    s = Sahne(1600, 1000)
    _resim_grafik(s, "BU HAFTA ALDIĞIMIZ KİTAPLAR",
                  [("Masal", "kitap_acik", 5), ("Hayvanlar", "kedi", 3), ("Bilmece", "kitap_yigini", 4)],
                  _kitap_ik, "= 1 kitap", dx=140, r=58)
    kaydet(s, "P37")

def P38():
    """Tatbikat: sıra hâlinde toplanma alanına yürüyüş."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(parca("toplanma_alani", 1330, 640, yukseklik=380), rect(1175, 300, 310, 140, "#2E8B57", rx=10, sw=0),
           cok_satir(1330, 360, ["TOPLANMA", "ALANI"], 46, kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("ogrt_k_yan_yuruyen" if "ogrt_k_yan_yuruyen" in D else "ogrt_k_yan_duz", 1000, 990, boy=560))
    for kk, x in [("ece", 820), ("kerem", 640), ("ayse", 460), ("yusuf", 280)]:
        s.ekle(kisi(f"{kk}_yan_yuruyen", x, 990, boy=380))
    s.ekle(ok(120, 960, 1150, 960, renk="#1E9E4A", k=10, uc=40, kesik=True))
    kaydet(s, "P38")

def P39():
    """Kütüphanede yanlış davranışlar."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_kutuphane", h=1000))
    k, hh = kart(530, 25, 540, "KÜTÜPHANE", ["Sessiz ol. Kitabı koru."], renk="#8A6BB8", fs=44, sol=False)
    s.ekle(k)
    s.ekle(kisi("ayse_yan_oturan", 210, 990, boy=410), ikon("kitap_acik", 340, 730, 80))
    s.ekle(kisi("kerem_on_gosteren", 640, 990, boy=430), balon(560, 330, "Hey! Buraya\ngelin!", 640, 540, fs=48, kalin=True))
    s.ekle(kisi("yusuf_yan_yemek_yiyen", 1040, 990, boy=420), ikon("sandvic", 1150, 760, 80))
    s.ekle(kisi("ece_yan_kosan", 1400, 990, boy=400), ikon("kitap_acik", 1250, 960, 90))
    for kk, x in [("ayse", 210), ("kerem", 640), ("yusuf", 1040), ("ece", 1400)]:
        s.ekle(ad(x, 520 if kk != "kerem" else 870, AD[kk], RENK[kk]))
    kaydet(s, "P39")

def P40():
    """Sınıf kuralları panosu; Yusuf parmak kaldırmadan bağırıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    k, hh = kart(30, 30, 820, "SINIF KURALLARIMIZ", ["1. Söz almak için parmak kaldır.", "2. Eşyalarını topla.", "3. Çöpü çöp kutusuna at."], renk="#15936b", fs=44)
    s.ekle(k)
    s.ekle(kisi("ogrt_k_yan_duz", 1000, 990, boy=580))
    s.ekle(balon(1130, 160, "Sınıfımızda\nkaç pencere var?", 1010, 380, fs=46))
    s.ekle(kisi("ece_on_gosteren", 1280, 990, boy=400), kisi("yusuf_on_mutlu", 1480, 990, boy=400))
    s.ekle(balon(1440, 480, "Bir! Bir!", 1480, 600, fs=48, kalin=True))
    s.ekle(ad(1280, 900, "Ece", RENK["ece"]), ad(1480, 900, "Yusuf", RENK["yusuf"]))
    s.ekle(kisi("kerem_yan_oturan", 300, 990, boy=400), kisi("ayse_yan_oturan", 600, 990, boy=400))
    kaydet(s, "P40")

def P41():
    """Okul bahçesi planı."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#E7F2DC", rx=20, sw=4))
    s.ekle(yazi(800, 100, "OKUL BAHÇEMİZ", 54, kalin=True, renk="#2E6B2A"))
    s.ekle(rect(540, 130, 520, 250, "#F6D7A7", sw=4), parca("okul", 800, 305, yukseklik=160), yazi(800, 360, "OKUL BİNASI", 44, kalin=True))
    alan = [("OYUN ALANI", "futbol_topu", 60, 410, 710, 250, "#FFFFFF"), ("ÇİÇEK BAHÇESİ", "cicek_saksi_pembe", 830, 410, 710, 250, "#FFFFFF"),
            ("TOPLANMA ALANI", "toplanma_alani", 60, 690, 710, 250, "#D6F0C8"), ("OTURMA YERİ", None, 830, 690, 710, 250, "#FFFFFF")]
    for t, ik, x, y, w, h, r in alan:
        s.ekle(rect(x, y, w, h, r, rx=18, sw=4))
        if ik: s.ekle(ikon(ik, x + 120, y + h / 2, 160))
        else:
            s.ekle(rect(x + 60, y + 110, 160, 26, P["kahve"], rx=6, sw=3), rect(x + 75, y + 136, 16, 60, P["kahve"], sw=2), rect(x + 190, y + 136, 16, 60, P["kahve"], sw=2))
        s.ekle(yazi(x + 230, y + h / 2 + 16, t, 46, anchor="start", kalin=True))
    kaydet(s, "P41")

def P42():
    """Kantin sırası, numaralı."""
    s = Sahne(1600, 1000); duvar(s, H=1000, zemin=800)
    lv, lw, lh = levha(500, 40, "KANTİN", "sandvic", renk="#E07A3F", fs=56)
    s.ekle(lv)
    s.ekle(kisi("esnaf_on_duz", 1330, 700, boy=560), parca("kantin_tezgah", 1300, 930, genislik=560))
    for i, kk in enumerate(["kerem", "ece", "ayse", "yusuf"]):
        x = 860 - i * 210
        s.ekle(kisi(f"{kk}_yan_duz", x, 960, boy=400))
        s.ekle(ad(x, 450, AD[kk], RENK[kk]))
        s.ekle(no(x, 400, i + 1, r=40))
    kaydet(s, "P42")

if __name__ == "__main__":
    adlar = sys.argv[1:] or [f"P{i:02d}" for i in range(1, 43)]
    for a in adlar: globals()[a]()
