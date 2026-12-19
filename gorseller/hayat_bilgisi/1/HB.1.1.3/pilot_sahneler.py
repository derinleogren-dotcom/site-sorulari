"""HB.1.1.3 (19.12.2026) · yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod).
Her görsel yalnız bir soruda kullanılır. Etiket, balon yazısı, tablo başlığı görselin içine kodla yazılır.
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
KOD = "HB.1.1.3"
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


AD = {"ece": "Ece", "kerem": "Kerem", "ayse": "Ayşe", "yusuf": "Yusuf"}

def kaydet(s, kod):
    """1600 px, 256 renk palet PNG (PDF boyutu için). Sahne kodu 2400 px kaynağı yeniden üretebilir."""
    os.environ["VK_SVG"] = "0"
    s.kaydet(os.path.join(OUT, f"{KOD}_{kod}"), png_genislik=1600)
    print("✓", kod)

def etiket(x, y, k, fs=44):
    """Çocuğun adı (renkli yuvarlak etiket), x merkez, y üst."""
    return ad(x, y, AD[k], RENK[k], fs=fs)

def tabela(x, y, w, satirlar, renk="#C0392B", fs=46, zemin="#FFFFFF", sw=7, ikonlar=()):
    lh = fs * 1.3; h = len(satirlar) * lh + fs * 0.9
    o = rect(x + 6, y + 8, w, h, "#000000", rx=14, sw=0, extra='fill-opacity="0.15"')
    o += rect(x, y, w, h, zemin, rx=14, sw=sw, extra=f'style="stroke:{renk}"')
    o += cok_satir(x + w / 2, y + fs * 0.45 + fs * 0.95, satirlar, fs, kalin=True, renk=renk, lh=1.3)
    return o, h

def kagit_top(cx, cy, r=26):
    pts = [(cx + r * (1 + 0.25 * math.sin(i * 2.3)) * math.cos(i * math.pi / 5), cy + r * (1 + 0.25 * math.cos(i * 1.7)) * math.sin(i * math.pi / 5)) for i in range(10)]
    return poly(pts, "#FFFFFF", sw=3) + line(cx - r * 0.5, cy - r * 0.2, cx + r * 0.3, cy + r * 0.3, sw=2, color=P["gri"]) + line(cx - r * 0.1, cy + r * 0.5, cx + r * 0.5, cy - r * 0.4, sw=2, color=P["gri"])

def yildiz(cx, cy, r, renk="#F7C948"):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        a = math.radians(-90 + i * 36)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, renk, sw=3)

def bayrak(x, y, w):
    h = w * 2 / 3; c = (x + w * 0.38, y + h / 2)
    return (rect(x, y, w, h, "#E30A17", sw=2) + circle(c[0], c[1], h * 0.25, "#FFFFFF", sw=0)
            + circle(c[0] + h * 0.0625, c[1], h * 0.2, "#E30A17", sw=0) + yildiz(c[0] + h * 0.33, c[1], h * 0.125, "#FFFFFF").replace(f'stroke="{P["kontur"]}"', 'stroke="none"'))

def tablo_cizgi(x0, y0, sutun_w, satir_h, hucreler, baslik_renk="#E9A400", fs=44, ilk_renk="#FFF3C4"):
    """hucreler: satır listesi; ilk satır başlık. Hücre: str ya da ('tik'|'carpi')."""
    o = ""
    for i, sat in enumerate(hucreler):
        xx = x0
        for j, h in enumerate(sat):
            w = sutun_w[j]; yy = y0 + i * satir_h
            dol = baslik_renk if i == 0 else (ilk_renk if j == 0 else "#FFFFFF")
            o += rect(xx, yy, w, satir_h, dol, sw=3)
            if h == "tik": o += tik(xx + w / 2, yy + satir_h / 2 + 2, 0.95)
            elif h == "carpi": o += carpi(xx + w / 2, yy + satir_h / 2, 0.9)
            elif h:
                o += yazi(xx + w / 2, yy + satir_h / 2 + fs * 0.36, h, fs, kalin=(i == 0 or j == 0), renk="#FFFFFF" if i == 0 else KOYU)
            xx += w
    return o

def cocuk_kutu(x, y, w, h):
    return rect(x, y, w, h, "#FFFFFF", rx=18, sw=4)


# ================================================================ TEST GÖRSELLERİ
def P01():
    """Sınıf kuralları panosu (4 kural); Kerem Ayşe'nin yanında boya kalemiyle."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(700, 20, 880, 470))
    k, hh = kart(730, 50, 820, "SINIF KURALLARIMIZ", ["1. Söz alarak konuşuruz.", "2. Çöpü kutuya atarız.",
                                                    "3. Eşyaları izinle kullanırız.", "4. Sırada itişmeyiz."], renk="#15936b", fs=44, bfs=46)
    s.ekle(k, raptiye(750, 68), raptiye(1530, 68))
    s.ekle(masa_on(60, 640, 400, bacak=220))
    s.ekle(ikon("kalemlik", 150, 590, 110), ikon("boya_kalemi", 330, 612, 60))
    s.ekle(kisi("ayse_yan_oturan", 330, 880, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 580, 880, ayna=True), ikon("boya_kalemi", 520, 680, 70))
    s.ekle(etiket(330, 400, "ayse"), etiket(580, 380, "kerem"))
    s.ekle(kisi("yusuf_yan_oturan", 1150, 880, boy=400), kisi("ece_yan_oturan", 1420, 880, boy=400))
    kaydet(s, "P01")

def P02():
    """Öğretmen soru soruyor: Kerem parmak kaldırıyor, Yusuf yerinden bağırıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(rect(60, 50, 560, 330, P["kahve"], rx=8) + rect(72, 62, 536, 306, "#2F5D46", rx=4))
    s.ekle(ikon("kedi", 340, 215, 230))
    s.ekle(kisi("ogrt_k_yan_gosteren", 210, 880))
    s.ekle(balon(520, 470, "Bilen parmak\nkaldırsın.", 300, 520, fs=46))
    s.ekle(kisi("ece_yan_oturan", 870, 880, ayna=True), kisi("kerem_on_gosteren", 1130, 880), kisi("yusuf_yan_oturan", 1430, 880, ayna=True))
    s.ekle(etiket(870, 380, "ece"), etiket(1130, 380, "kerem"), etiket(1430, 380, "yusuf"))
    s.ekle(balon(1390, 150, "Kedi! Kedi!", 1430, 380, fs=54, kalin=True))
    kaydet(s, "P02")

def P03():
    """Kütüphane kuralları tabelası; Ayşe kitap okuyor, Ece rafa kitap koyuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_kutuphane"))
    k, hh = kart(40, 40, 820, "KÜTÜPHANE KURALLARI", ["1. Sessiz ol.", "2. Kitabı özenle tut.", "3. Bitince rafına koy."], renk="#7A6FB0", fs=50, bfs=48)
    s.ekle(k)
    s.ekle(masa_on(900, 650, 480, bacak=210), ikon("kitap_acik", 1090, 625, 70), ikon("kitap_yigini", 1300, 610, 90))
    s.ekle(kisi("ayse_yan_oturan", 1470, 880, ayna=True))
    s.ekle(kisi("ece_yan_duz", 300, 880, ayna=True), ikon("kitap_yigini", 210, 640, 70))
    s.ekle(etiket(300, 390, "ece"), etiket(1470, 400, "ayse"))
    kaydet(s, "P03")

def P04():
    """Kantin sırası: yerdeki numaralı işaretler; Yusuf yeni geliyor."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 620, "#F4E7CF", sw=0), rect(0, 620, 1600, 280, "#D8C3A0", sw=0), line(0, 620, 1600, 620, sw=4))
    s.ekle(rect(80, 40, 420, 100, "#E07A3F", rx=14, sw=3), yazi(290, 110, "KANTİN", 60, kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("esnaf_yan_duz", 200, 700, boy=470))
    s.ekle(parca("kantin_tezgah", 260, 800, genislik=520))
    for i, x in enumerate([640, 880, 1120, 1360]):
        s.ekle(ellipse(x, 850, 90, 32, "#FFD54A", sw=3), yazi(x, 866, str(i + 1), 44, kalin=True))
    for k, x in [("ayse", 640), ("ece", 880), ("kerem", 1120)]:
        s.ekle(kisi(f"{k}_yan_duz", x, 840, boy=400, ayna=True), etiket(x, 360, k))
    s.ekle(kisi("yusuf_yan_yuruyen", 1520, 760, boy=330, ayna=True), etiket(1500, 380, "yusuf"))
    kaydet(s, "P04")

def _lavabo_duvar(s):
    s.ekle(rect(0, 0, 1600, 900, "#E5F1F7", sw=0))
    for x in range(0, 1600, 80): s.ekle(line(x, 0, x, 640, sw=1.5, color="#C3D9E4"))
    for y in range(0, 640, 80): s.ekle(line(0, y, 1600, y, sw=1.5, color="#C3D9E4"))
    s.ekle(rect(0, 640, 1600, 260, "#B9C7CF", sw=0), line(0, 640, 1600, 640, sw=4))

def P05():
    """Üç lavabo: Ayşe sabunluyor, Ece kurulanıyor, Kerem musluğu açık bırakıp gidiyor."""
    s = Sahne(1600, 900)
    _lavabo_duvar(s)
    s.ekle(parca("musluk_lavabo_kapali", 260, 600, yukseklik=230), parca("musluk_lavabo_kapali", 780, 600, yukseklik=230),
           parca("musluk_lavabo_acik", 1300, 600, yukseklik=230))
    s.ekle(kisi("ayse_yan_duz", 470, 880, boy=420, ayna=True), ikon("sabun", 400, 660, 60))
    s.ekle(kisi("ece_on_duz", 1000, 880, boy=420), ikon("havlu", 1060, 690, 110))
    s.ekle(kisi("kerem_yan_yuruyen", 1510, 880, boy=420))
    s.ekle(etiket(470, 400, "ayse"), etiket(1000, 400, "ece"), etiket(1480, 400, "kerem"))
    kaydet(s, "P05")

def _koridor(s, h=900):
    s.ekle(rect(0, 0, 1600, h, "#F3E9D2", sw=0), rect(0, h - 250, 1600, 250, "#D9C7A6", sw=0), line(0, h - 250, 1600, h - 250, sw=4))
    s.ekle(rect(0, h - 330, 1600, 80, "#C9B48F", sw=0))

def P06():
    """Koridor: 'Koridorda koşmayalım' tabelası; Ece ve Ayşe yürüyor, Yusuf koşuyor."""
    s = Sahne(1600, 900)
    _koridor(s)
    s.ekle(kapi(60, 300, 220, 350), kapi(1320, 300, 220, 350))
    t, h = tabela(480, 50, 640, ["KORİDORDA", "KOŞMAYALIM!"], fs=58)
    s.ekle(t)
    s.ekle(kisi("ece_yan_yuruyen", 450, 860, boy=420), kisi("ayse_yan_yuruyen", 700, 860, boy=420))
    s.ekle(kisi("yusuf_yan_kosan", 1130, 860, boy=420))
    s.ekle(etiket(450, 380, "ece"), etiket(700, 380, "ayse"), etiket(1130, 380, "yusuf"))
    kaydet(s, "P06")

def P07():
    """Sınıf görev çizelgesi (3 gün × 3 görev)."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(20, 20, 1560, 860))
    s.ekle(kagit(50, 50, 1500, 800, "#FFFDF4"))
    s.ekle(yazi(800, 125, "SINIF GÖREV ÇİZELGESİ", 56, kalin=True, renk="#8A6100"))
    hucre = [["Görev", "Pazartesi", "Salı", "Çarşamba"],
             ["Tahta silmek", "Ece", "Yusuf", "Kerem"],
             ["Çiçek sulamak", "Kerem", "Ayşe", "Ece"],
             ["Defter dağıtmak", "Ayşe", "Ece", "Yusuf"]]
    s.ekle(tablo_cizgi(90, 170, [560, 300, 260, 300], 160, hucre, fs=46))
    kaydet(s, "P07")

def P08():
    """Resimli grafik: Bir haftada aldığımız kural yıldızları."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(800, 100, "KURAL YILDIZLARIMIZ", 56, kalin=True, renk="#8A6100"))
    veri = [("ece", 4), ("kerem", 2), ("ayse", 5), ("yusuf", 3)]
    for i, (k, n) in enumerate(veri):
        y = 230 + i * 165
        s.ekle(rect(60, y - 72, 1480, 144, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2))
        s.ekle(kirp(f"g8{i}", 70, y - 70, 140, 140, kisi(f"{k}_on_duz", 140, y + 330, boy=380)))
        s.ekle(yazi(230, y + 17, AD[k], 50, anchor="start", kalin=True, renk=RENK[k]))
        s.ekle(line(470, y - 66, 470, y + 66, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(yildiz(560 + j * 150, y, 60))
    s.ekle(rect(470, 880, 740, 80, "#FFFFFF", rx=14, sw=3), yildiz(530, 920, 32), yazi(575, 936, "= kurala uyduğu 1 gün", 44, anchor="start", kalin=True))
    kaydet(s, "P08")


def el(cx, cy, h=90):
    return ikon("el_acik_on", cx, cy, h)

def P09():
    """Yeni kural oylaması: her el bir oy."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F4FAF2", rx=20, sw=4))
    s.ekle(yazi(800, 100, "YENİ KURALIMIZI SEÇİYORUZ", 56, kalin=True, renk="#2E6B2A"))
    veri = [("Söz alarak konuşalım.", 5), ("Sırada bekleyelim.", 7), ("Sınıfı temiz tutalım.", 4)]
    for i, (t, n) in enumerate(veri):
        y = 260 + i * 200
        s.ekle(rect(50, y - 85, 1500, 170, "#FFFFFF" if i % 2 else "#E3F0DD", rx=12, sw=2))
        s.ekle(yazi(80, y + 16, t, 46, anchor="start", kalin=True))
        s.ekle(line(680, y - 78, 680, y + 78, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(el(770 + j * 112, y, 120))
    s.ekle(rect(560, 860, 480, 90, "#FFFFFF", rx=14, sw=3), el(625, 905, 70), yazi(680, 922, "= 1 oy", 48, anchor="start", kalin=True))
    kaydet(s, "P09")

def _oda(x, y, w, h, ad_, renk, ikn=None):
    o = rect(x, y, w, h, renk, sw=4)
    o += yazi(x + w / 2, y + (60 if ikn else h / 2 + 16), ad_, 44, kalin=True)
    if ikn: o += ikon(ikn, x + w / 2, y + h / 2 + 40, h * 0.5)
    return o

def P10():
    """Okul katı krokisi: Kerem sınıftan kantine gidecek."""
    s = Sahne(1600, 1000)
    s.ekle(rect(10, 10, 1580, 980, "#FFFFFF", rx=16, sw=4))
    s.ekle(yazi(800, 80, "OKULUMUZUN KROKİSİ", 54, kalin=True, renk="#8A6100"))
    s.ekle(_oda(40, 120, 480, 330, "SINIFIMIZ", "#FFF3C4", "sandalye_tahta"),
           _oda(560, 120, 480, 330, "KÜTÜPHANE", "#E8E1F5", "kitaplik"),
           _oda(1080, 120, 480, 330, "KANTİN", "#FDE2CF", "kantin_tezgah"))
    s.ekle(rect(40, 450, 1520, 150, "#EDEDED", sw=4), yazi(800, 580, "KORİDOR", 44, kalin=True, renk=P["koyu_gri"]))
    s.ekle(_oda(40, 600, 480, 330, "LAVABO", "#DDEFF7", "lavabo_cocuk"),
           _oda(560, 600, 480, 330, "MERDİVEN", "#ECECEC"),
           _oda(1080, 600, 480, 330, "BAHÇE KAPISI", "#E1F1D8", "okul_kapisi"))
    for i in range(4): s.ekle(line(600, 800 + i * 34, 1000, 800 + i * 34, sw=4, color=P["gri"]))
    for x in (280, 800, 1320):
        s.ekle(rect(x - 60, 440, 120, 20, "#FFFFFF", sw=0), rect(x - 60, 590, 120, 20, "#FFFFFF", sw=0))
    s.ekle(ok(300, 495, 1300, 495, renk="#C0392B", k=9, uc=34, kesik=True))
    s.ekle(circle(250, 495, 24, RENK["kerem"], sw=3), ad(130, 530, "Kerem", RENK["kerem"], fs=44))
    kaydet(s, "P10")

def P11():
    """Kerem ders başlamışken sınıf kapısını çalıyor; balonu soru işaretli."""
    s = Sahne(1600, 900)
    _koridor(s)
    s.ekle(parca("kapi_on", 1000, 660, yukseklik=560))
    s.ekle(rect(940, 150, 120, 70, "#FFFFFF", rx=8, sw=3), yazi(1000, 202, "1-A", 46, kalin=True))
    s.ekle(parca("saat_duvar", 1420, 200, yukseklik=170))
    s.ekle(kisi("kerem_yan_kapi_calan", 640, 860, boy=450))
    s.ekle(etiket(470, 600, "kerem"))
    s.ekle(soru_balonu(330, 250, 590, 450))
    t, h = tabela(1230, 380, 340, ["DERS", "VAR"], renk="#2E6B2A", fs=50)
    s.ekle(t)
    kaydet(s, "P11")

def P12():
    """Ayşe'nin silgisi yok; Ece'nin silgisi sırada. Ayşe'nin balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ayse_yan_oturan", 360, 880), kisi("ece_yan_oturan", 1250, 880, ayna=True))
    s.ekle(masa_on(470, 640, 680, bacak=220))
    s.ekle(ikon("kalemlik", 620, 590, 100), ikon("silgi_kalem", 1000, 610, 70))
    s.ekle(etiket(360, 400, "ayse"), etiket(1250, 400, "ece"))
    s.ekle(soru_balonu(560, 260, 420, 450))
    s.ekle(balon(1220, 180, "Silgim burada.", 1240, 420, fs=46))
    kaydet(s, "P12")

def P13():
    """Deprem tatbikatı: öğretmen toplanma alanına götürüyor; Yusuf geri dönüyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(parca("toplanma_alani", 1400, 700, yukseklik=380))
    s.ekle(rect(1262, 365, 278, 120, "#2E8B57", rx=6, sw=0), cok_satir(1401, 413, ["TOPLANMA", "ALANI"], 44, kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("ogrt_e_yan_gosteren", 1080, 880, boy=560))
    for k, x in [("kerem", 850), ("ece", 650), ("ayse", 450)]:
        s.ekle(kisi(f"{k}_yan_yuruyen", x, 880, boy=400), etiket(x, 410, k))
    s.ekle(kisi("yusuf_yan_kosan", 170, 880, boy=400, ayna=True), etiket(170, 410, "yusuf"))
    s.ekle(balon(250, 200, "Çantamı alayım!", 180, 400, fs=46))
    kaydet(s, "P13")

def P14():
    """Okul servisi ve servis kuralları kartı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    k, hh = kart(30, 30, 560, "SERVİS KURALLARI", ["1. Sırayla bin.", "2. Kemerini tak.", "3. Yerinde otur.", "4. Sakin konuş."], renk="#E07A3F", fs=48, bfs=48)
    s.ekle(k)
    s.ekle(parca("okul_servisi", 1170, 860, genislik=820))
    s.ekle(kisi("ece_yan_yuruyen", 660, 880, boy=400), etiket(660, 410, "ece"))
    s.ekle(kisi("ayse_yan_duz", 450, 880, boy=400), kisi("kerem_yan_duz", 250, 880, boy=400))
    kaydet(s, "P14")

def cicek(x, y, renk):
    o = line(x, y, x, y - 60, sw=5, color=P["koyu_yesil"]) + ellipse(x + 14, y - 30, 14, 7, P["yesil"], sw=2)
    for i in range(5):
        a = math.radians(i * 72); o += circle(x + 15 * math.cos(a), y - 70 + 15 * math.sin(a), 12, renk, sw=2)
    return o + circle(x, y - 70, 9, "#F7C948", sw=2)

def P15():
    """Top çiçek tarhına kaçtı; tabela 'Çiçekleri koruyalım'."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(ellipse(800, 760, 330, 90, "#8A5A35", sw=3))
    import random; R = random.Random(3)
    for i in range(18):
        x = 520 + (i % 9) * 70 + R.randint(-10, 10); y = 730 + (i // 9) * 55
        s.ekle(cicek(x, y, ["#E8879C", "#F29E4C", "#B07FD0"][i % 3]))
    s.ekle(ikon("futbol_topu", 830, 760, 70))
    s.ekle(rect(1050, 520, 16, 300, P["kahve"], sw=2))
    t, h = tabela(880, 380, 360, ["ÇİÇEKLERİ", "KORUYALIM"], renk="#2E6B2A", fs=46)
    s.ekle(t)
    s.ekle(kisi("kerem_yan_duz", 330, 880, boy=420), kisi("yusuf_on_gosteren", 130, 880, boy=420))
    s.ekle(etiket(330, 400, "kerem"), etiket(110, 400, "yusuf"))
    s.ekle(kisi("ogrt_e_yan_duz", 1420, 880, boy=560, ayna=True))
    kaydet(s, "P15")

def P16():
    """Beslenme sonrası sınıf: yerde buruşuk kâğıtlar, çöp kutusunda bir kâğıt."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(parca("cop_kutusu_sinif", 1450, 880, yukseklik=260))
    s.ekle(kagit_top(1445, 625, 38))
    for x, y in [(520, 850), (760, 800), (980, 860), (1190, 810)]:
        s.ekle(kagit_top(x, y, 40))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 880))
    s.ekle(balon(560, 300, "Yerde çöp\nkalmasın!", 330, 330, fs=48))
    s.ekle(kisi("ece_yan_duz", 870, 760, boy=330, ayna=True), kisi("kerem_yan_duz", 1080, 760, boy=330, ayna=True))
    kaydet(s, "P16")

def _sira_masa(items):
    return masa_on(140, 420, 480, bacak=150) + "".join(items)

def P17():
    """Kerem'in sırası: ders başında düzenli, ders sonunda dağınık."""
    s = Sahne(1600, 760)
    pw, ph = 760, 620
    k1 = [masa_on(120, 400, 520, bacak=180), ikon("kitap_yigini", 260, 340, 110), ikon("kalemlik", 470, 350, 100),
          ikon("okul_cantasi", 640, 520, 150)]
    k2 = [masa_on(120, 400, 520, bacak=180), ikon("kitap_acik", 300, 530, 80), ikon("kalemlik", 450, 375, 70),
          line(200, 560, 260, 540, sw=8, color=P["kirmizi"]), line(520, 575, 590, 560, sw=8, color=P["mavi"]),
          kagit_top(400, 560, 34), kagit_top(560, 380, 30), kisi("kerem_yan_duz", 690, 590, boy=380, ayna=True)]
    panel(s, 27, 20, pw, ph, k1, ap="ap_sinif", numara=1, alt_yazi="Ders başında")
    panel(s, 813, 20, pw, ph, k2, ap="ap_sinif", numara=2, alt_yazi="Ders sonunda")
    kaydet(s, "P17")

def _num_rozet(x, y, n):
    return no(x, y, n, r=40)

def P18():
    """Okul hizmetlisi üç tabelayı asacak (1, 2, 3)."""
    s = Sahne(1600, 900)
    _koridor(s)
    veri = [("Kitapları", "özenle tut.", "kitap_acik", "#7A6FB0"), ("Ellerini", "sabunla yıka.", "sabun", "#2B7BB9"),
            ("Topu bahçede", "oyna.", "futbol_topu", "#2E6B2A")]
    for i, (a, b, ik, r) in enumerate(veri):
        x = 40 + i * 520
        s.ekle(rect(x + 6, 48, 480, 400, "#000000", rx=16, sw=0, extra='fill-opacity="0.15"'), rect(x, 40, 480, 400, "#FFFFFF", rx=16, sw=7, extra=f'style="stroke:{r}"'))
        s.ekle(ikon(ik, x + 240, 170, 150), cok_satir(x + 240, 330, [a, b], 46, kalin=True, renk=r))
        s.ekle(_num_rozet(x + 40, 80, i + 1))
    s.ekle(kisi("hizmetli_yan_duz", 1250, 880, boy=420, ayna=True))
    s.ekle(kisi("ayse_yan_duz", 400, 880, boy=400), kisi("yusuf_yan_duz", 600, 880, boy=400, ayna=True))
    kaydet(s, "P18")

def P19():
    """Sınıftaki ses ışığı: kırmızı yanıyor; tahtada 'Okuma saati'."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(tahta(60, 60, 600, 140, ["OKUMA SAATİ"], fs=56))
    x, y = 700, 40
    s.ekle(rect(x, y, 200, 560, "#3A3A3A", rx=30, sw=3))
    for i, (r, dim, t) in enumerate([("#E53935", False, "SESSİZ"), ("#FBC02D", True, "FISILTI"), ("#43A047", True, "NORMAL SES")]):
        cy = y + 100 + i * 180
        s.ekle(circle(x + 100, cy, 70, r, sw=3, extra='fill-opacity="0.25"' if dim else ""))
        if not dim: s.ekle(circle(x + 100, cy, 88, "none", sw=8, extra='style="stroke:#FFEB3B"'))
        s.ekle(rect(x + 230, cy - 42, olc(t, 48, True) + 40, 84, "#FFFFFF", rx=14, sw=3), yazi(x + 250, cy + 17, t, 48, anchor="start", kalin=True))
    s.ekle(kisi("ece_yan_oturan", 230, 880, boy=400), ikon("kitap_acik", 370, 600, 70))
    s.ekle(kisi("kerem_yan_oturan", 500, 880, boy=400), ikon("kitap_acik", 640, 600, 70))
    s.ekle(kisi("ogrt_k_yan_duz", 1490, 880, ayna=True))
    kaydet(s, "P19")

def P20():
    """Merdiven: Ece tırabzana tutunuyor, Ayşe yürüyor, Kerem basamaklardan atlıyor."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#F3E9D2", sw=0))
    pts = [(0, 330)]
    for i in range(8):
        x0 = i * 200; yy = 330 + i * 70
        pts += [(x0 + 200, yy), (x0 + 200, yy + 70)]
    pts += [(1600, 900), (0, 900)]
    s.ekle(poly(pts, "#C9B48F", sw=3))
    for i in range(8): s.ekle(line(i * 200, 330 + i * 70, i * 200 + 200, 330 + i * 70, sw=6, color="#8A6A45"))
    s.ekle(line(0, 110, 1600, 670, sw=12, color=P["kahve"]))
    for i in range(9): s.ekle(line(i * 200, 110 + i * 70, i * 200, 330 + i * 70, sw=5, color=P["kahve"]))
    s.ekle(kisi("ece_yan_yuruyen", 300, 400, boy=380))
    s.ekle(kisi("ayse_yan_yuruyen", 700, 540, boy=380))
    s.ekle(kisi("kerem_on_ziplayan", 1180, 560, boy=380))
    s.ekle(etiket(300, 0 + 10, "ece"), etiket(700, 150, "ayse"), etiket(1180, 160, "kerem"))
    t, h = tabela(1060, 740, 500, ["Tırabzana tutun!"], renk="#C0392B", fs=44)
    s.ekle(t)
    kaydet(s, "P20")

def P21():
    """İstiklal Marşı: çocuklar hazır olda; Yusuf Kerem'le konuşuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(rect(150, 60, 14, 820, P["gri"], sw=3), bayrak(164, 70, 260))
    s.ekle(kisi("ogrt_k_on_duz", 420, 880))
    for k, x in [("ece", 700), ("ayse", 920), ("kerem", 1140)]:
        s.ekle(kisi(f"{k}_on_duz", x, 880, boy=420), etiket(x, 400, k))
    s.ekle(kisi("yusuf_yan_duz", 1380, 880, boy=420, ayna=True), etiket(1500, 400, "yusuf"))
    s.ekle(balon(1110, 170, "Teneffüste top\noynayalım mı?", 1360, 480, fs=46))
    kaydet(s, "P21")

def P22():
    """Kerem'in kural çizelgesi (4 gün, 2 kural)."""
    s = Sahne(1600, 900)
    s.ekle(rect(10, 10, 1580, 880, "#FFFDF4", rx=18, sw=4))
    s.ekle(yazi(800, 95, "KEREM'İN KURAL ÇİZELGESİ", 56, kalin=True, renk="#8A6100"))
    hucre = [["Kural", "Pazartesi", "Salı", "Çarşamba", "Perşembe"],
             ["Söz aldım.", "tik", "tik", "carpi", "tik"],
             ["Sıramı topladım.", "carpi", "tik", "tik", "tik"]]
    s.ekle(tablo_cizgi(40, 150, [440, 280, 260, 280, 260], 170, hucre, fs=44))
    s.ekle(tik(470, 760, 0.9), yazi(520, 780, "Uydum.", 46, anchor="start", kalin=True),
           carpi(900, 755, 0.85), yazi(950, 780, "Uymadım.", 46, anchor="start", kalin=True))
    s.ekle(kirp("k22", 1380, 690, 180, 180, kisi("kerem_on_duz", 1470, 690 + 420, boy=450)))
    kaydet(s, "P22")

def P23():
    """Geri dönüşüm kutuları (KÂĞIT, PLASTİK, CAM); Ece buruşuk resim kâğıdıyla."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(parca("geri_donusum_kutulari", 1010, 860, genislik=900))
    for x, t in [(737, "KÂĞIT"), (1010, "PLASTİK"), (1283, "CAM")]:
        w = olc(t, 46, True) + 36
        s.ekle(rect(x - w / 2, 420, w, 76, "#FFFFFF", rx=12, sw=3), yazi(x, 474, t, 46, kalin=True))
    s.ekle(kisi("ece_yan_duz", 300, 880, boy=430), kagit_top(390, 650, 40))
    s.ekle(etiket(300, 390, "ece"))
    kaydet(s, "P23")

def P24():
    """Bahçede bankta kalem kutusu; öğretmenin yanında 'KAYIP EŞYA' kutusu."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(rect(260, 690, 480, 30, P["ahsap"], rx=6, sw=3), rect(260, 610, 480, 24, P["ahsap"], rx=6, sw=3),
           rect(290, 720, 22, 140, P["koyu_gri"], sw=2), rect(690, 720, 22, 140, P["koyu_gri"], sw=2))
    s.ekle(ikon("kalemlik", 520, 655, 90))
    s.ekle(kisi("ece_yan_egilmis", 860, 880, boy=420, ayna=True), etiket(860, 450, "ece"))
    s.ekle(parca("koli", 1250, 880, yukseklik=230))
    s.ekle(rect(1080, 560, 340, 80, "#FFFFFF", rx=10, sw=3), yazi(1250, 616, "KAYIP EŞYA", 44, kalin=True, renk="#C0392B"))
    s.ekle(kisi("ogrt_e_yan_duz", 1480, 880, boy=560, ayna=True))
    kaydet(s, "P24")

def P25():
    """İp atlama sırası: Ayşe atlamayı bitirdi; sırada Ece, Yusuf, Kerem."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ayse_on_ziplayan", 300, 820, boy=430))
    s.ekle(path("M215,560 Q300,960 385,560", "none", sw=7, extra='style="stroke:#C0392B"'))
    s.ekle(etiket(300, 330, "ayse"))
    s.ekle(balon(330, 150, "Ben bitirdim!", 300, 320, fs=46))
    for i, k in enumerate(["ece", "yusuf", "kerem"]):
        x = 760 + i * 280
        s.ekle(kisi(f"{k}_yan_duz", x, 880, boy=420, ayna=True), etiket(x, 400, k), no(x, 840, i + 1, r=36))
    s.ekle(ok(1500, 640, 1500, 840, renk=P["koyu_gri"], k=7) if False else "")
    kaydet(s, "P25")

def _sira_ust(w, h, ic, renk="#E3C79B"):
    o = rect(20, 20, w - 40, h - 40, renk, rx=10, sw=4)
    for i in range(4): o += line(30, 80 + i * 110, w - 30, 80 + i * 110, sw=2, color="#C9A877")
    return o + "".join(ic)

def P26():
    """Resim dersi: üç sıranın üstten görünüşü (Ece, Yusuf, Ayşe)."""
    s = Sahne(1600, 640)
    pw, ph = 500, 520
    kag = lambda: rect(110, 80, 280, 340, "#FFFFFF", sw=3)
    ic1 = [kag(), circle(250, 170, 50, "#F7C948", sw=3), path("M150,380 L210,260 L270,380 Z", P["yesil"]), path("M230,380 L300,280 L370,380 Z", P["koyu_yesil"]),
           ikon("boya_kalemi", 420, 430, 70)]
    ic2 = [path("M80,120 Q160,40 220,140 T380,120 T450,200", "none", sw=9, extra='style="stroke:#D9574F"'),
           path("M90,300 Q180,220 260,330 T430,300", "none", sw=9, extra='style="stroke:#4A7FC1"'),
           path("M120,420 L200,360 L270,440 L360,370", "none", sw=9, extra='style="stroke:#6BAA5A"'), ikon("boya_kalemi", 400, 440, 70)]
    ic3 = [ikon("kitap_acik", 250, 250, 260), ikon("boya_kalemi", 410, 440, 70)]
    for i, (ic, k) in enumerate([(ic1, "ece"), (ic2, "yusuf"), (ic3, "ayse")]):
        x = 25 + i * 525
        panel(s, x, 20, pw, ph, [_sira_ust(pw, ph, ic)], numara=None)
        s.ekle(ad(x + pw / 2, 555, AD[k] + "'nin sırası" if k != "ayse" else "Ayşe'nin sırası", RENK[k], fs=44))
    kaydet(s, "P26")

def P27():
    """Okul girişindeki kural afişi (4 kural) ve afişe bakan çocuklar."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    s.ekle(kagit(300, 30, 1000, 720, "#FFFDF4"))
    s.ekle(rect(300, 30, 1000, 100, "#E9A400", rx=10, sw=3), yazi(800, 100, "OKULUMUZUN KURALLARI", 52, kalin=True, renk="#FFFFFF"))
    kur = [("el_acik_on", "Söz al."), ("cop_kutusu_sinif", "Çöpü kutuya at."), ("spor_ayakkabi", "Koşma, yürü."), ("sabun", "Ellerini yıka.")]
    for i, (ik, t) in enumerate(kur):
        cx = 300 + 250 + (i % 2) * 500; cy = 160 + (i // 2) * 290
        s.ekle(rect(cx - 225, cy, 450, 270, "#FFFFFF", rx=14, sw=3), no(cx - 185, cy + 40, i + 1, r=32))
        s.ekle(ikon(ik, cx, cy + 105, 140), yazi(cx, cy + 240, t, 46, kalin=True))
    s.ekle(kisi("kerem_arka", 160, 990, boy=380), kisi("ece_arka", 1440, 990, boy=380))
    kaydet(s, "P27")

def imza(x, y, w=200):
    return path(f"M{x},{y} q30,-50 50,0 t50,-10 t40,-30 t40,20 t{w-180},-10", "none", sw=5, extra='style="stroke:#1F4E8C"')

def P28():
    """Sınıf sözleşmesi: üç öğrenci imzaladı, Ayşe'nin yeri boş."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(140, 20, 1320, 960))
    s.ekle(kagit(200, 60, 1200, 880, "#FFFDF4"))
    s.ekle(yazi(800, 140, "SINIF SÖZLEŞMEMİZ", 56, kalin=True, renk="#8A6100"))
    s.ekle(cok_satir(260, 230, ["1. Söz alarak konuşuruz.", "2. Sınıfımızı temiz tutarız.", "3. Arkadaşlarımıza saygılıyız."], 46, anchor="start", lh=1.35))
    s.ekle(line(240, 420, 1360, 420, sw=3, color=P["gri"]))
    for i, k in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        x = 260 + (i % 2) * 560; y = 520 + (i // 2) * 200
        s.ekle(yazi(x, y, AD[k], 50, anchor="start", kalin=True, renk=RENK[k]))
        s.ekle(line(x, y + 110, x + 440, y + 110, sw=3, color=P["koyu_gri"]))
        if k != "ayse": s.ekle(imza(x + 60, y + 95))
    s.ekle(yazi(800, 925, "İmzalayan kurallara uyar.", 44, kalin=True, renk=P["koyu_gri"]))
    kaydet(s, "P28")

def P29():
    """Servis bekleme yeri: sarı çizginin gerisinde bekleyenler; Kerem çizgiyi geçmiş."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#DDEFF7", sw=0))
    s.ekle(parca("okul", 1100, 470, yukseklik=380))
    s.ekle(rect(0, 470, 1600, 240, "#D8D2C4", sw=0), line(0, 470, 1600, 470, sw=3))
    s.ekle(rect(0, 690, 1600, 18, "#F7C948", sw=0))
    s.ekle(rect(0, 730, 1600, 170, "#6E7378", sw=0), rect(0, 712, 1600, 18, "#BDBDBD", sw=0))
    for x in range(40, 1600, 200): s.ekle(rect(x, 810, 110, 12, "#FFFFFF", sw=0))
    s.ekle(rect(110, 300, 14, 380, P["gri"], sw=2))
    t, h = tabela(20, 120, 420, ["SERVİS", "BEKLEME YERİ"], renk="#1F4E8C", fs=46)
    s.ekle(t)
    for k, x in [("ece", 560), ("ayse", 760), ("yusuf", 960)]:
        s.ekle(kisi(f"{k}_yan_duz", x, 670, boy=360, ayna=True), etiket(x, 230, k))
    s.ekle(kisi("kerem_yan_duz", 1320, 800, boy=360, ayna=True), etiket(1320, 360, "kerem"))
    s.ekle(parca("okul_servisi", 230, 880, genislik=420))
    kaydet(s, "P29")

def P30():
    """Beslenme sonrası iki masa: 1. masa temiz, 2. masa dağınık."""
    s = Sahne(1600, 720)
    pw, ph = 760, 560
    m1 = [masa_on(110, 360, 540, bacak=170), ikon("beslenme_cantasi", 240, 320, 90), ikon("beslenme_cantasi", 520, 320, 90)]
    m2 = [masa_on(110, 360, 540, bacak=170), kagit_top(220, 340, 30), kagit_top(560, 345, 28), ellipse(390, 360, 80, 14, "#7FB4D4", sw=2),
          ikon("gazoz_kutu", 470, 330, 60), kagit_top(330, 520, 30), circle(250, 356, 5, P["kahve"], sw=0), circle(270, 354, 5, P["kahve"], sw=0)]
    panel(s, 27, 20, pw, ph, m1, ap="ap_sinif", numara=1, alt_yazi="1. masa: Ece ve Kerem")
    panel(s, 813, 20, pw, ph, m2, ap="ap_sinif", numara=2, alt_yazi="2. masa: Ayşe ve Yusuf")
    kaydet(s, "P30")

def P31():
    """Ece'nin beslenme saati: üç resim karışık sırada."""
    s = Sahne(1600, 600)
    pw, ph = 500, 540
    k1 = [masa_on(250, 330, 220, bacak=180), kisi("ece_yan_yemek_yiyen", 190, 520, boy=330), ikon("sandvic", 360, 310, 60)]
    k2 = [parca("lavabo_cocuk", 320, 520, yukseklik=380), kisi("ece_yan_duz", 150, 520, boy=330), ikon("sabun", 230, 370, 50)]
    k3 = [parca("cop_kutusu_sinif", 340, 520, yukseklik=200), kisi("ece_yan_egilmis", 170, 520, boy=330), kagit_top(300, 300, 26)]
    for i, (k, ap) in enumerate([(k1, "ap_sinif"), (k2, None), (k3, "ap_sinif")]):
        x = 25 + i * 525
        if ap is None: k = [rect(0, 0, pw, ph, "#E5F1F7", sw=0), rect(0, 430, pw, 110, "#B9C7CF", sw=0)] + k
        panel(s, x, 30, pw, ph, k, ap=ap, numara=i + 1)
    kaydet(s, "P31")

def P32():
    """Öğretmen kural önerisi istiyor; üç çocuk öneri söylüyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 160, 880))
    s.ekle(balon(260, 110, "Hangi kuralı\nkoyalım?", 200, 300, fs=46))
    for k, x, t in [("ece", 600, "Sırada\nitişmeyelim."), ("kerem", 960, "Sınıfta\nkoşalım."), ("ayse", 1340, "Konuşmak için\nparmak\nkaldıralım.")]:
        s.ekle(kisi(f"{k}_on_gosteren", x, 880, boy=400), etiket(x, 420, k))
        s.ekle(balon(x, 200 if k != "ayse" else 190, t, x, 410, fs=46))
    kaydet(s, "P32")


# ================================================================ OYSS GÖRSELLERİ
def P33():
    """Sınıf kuralları panosu: 4. kural yeri soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(520, 20, 1060, 560))
    k, hh = kart(560, 50, 980, "1-A SINIFI KURALLARI", ["1. Söz alarak konuşuruz.", "2. Sınıfı temiz tutarız.", "3. Eşyalarımızı paylaşırız.", "4."], renk="#2B7BB9", fs=48, bfs=48)
    s.ekle(k, raptiye(580, 68), raptiye(1520, 68))
    s.ekle(rect(660, 400, 160, 64, "#FFF4C2", rx=10, sw=3), yazi(740, 448, "?", 56, kalin=True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 880))
    s.ekle(kisi("yusuf_yan_oturan", 760, 880, boy=400, ayna=True), kisi("ece_yan_oturan", 1050, 880, boy=400, ayna=True),
           kisi("ayse_yan_oturan", 1340, 880, boy=400, ayna=True))
    kaydet(s, "P33")

def P34():
    """Kantin: Yusuf sıranın önüne geçiyor; kantinci uyarıyor."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 620, "#F4E7CF", sw=0), rect(0, 620, 1600, 280, "#D8C3A0", sw=0), line(0, 620, 1600, 620, sw=4))
    s.ekle(kisi("esnaf_yan_duz", 200, 700, boy=470))
    s.ekle(parca("kantin_tezgah", 260, 800, genislik=520))
    s.ekle(balon(300, 130, "Lütfen sıranı bekle!", 230, 300, fs=46))
    s.ekle(kisi("yusuf_yan_kosan", 640, 860, boy=400, ayna=True), etiket(640, 390, "yusuf"))
    for k, x in [("ece", 920), ("kerem", 1170), ("ayse", 1420)]:
        s.ekle(kisi(f"{k}_yan_duz", x, 860, boy=400, ayna=True), etiket(x, 390, k))
    s.ekle(balon(1200, 160, "Biz sıradaydık!", 1160, 380, fs=46))
    kaydet(s, "P34")

def P35():
    """Kütüphane: Kerem bağırıyor, Ayşe sus işareti yapıyor, Ece okuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_kutuphane"))
    t, h = tabela(560, 40, 480, ["SESSİZ", "OLALIM"], renk="#7A6FB0", fs=52)
    s.ekle(t)
    s.ekle(masa_on(60, 650, 420, bacak=210), ikon("kitap_acik", 300, 625, 70))
    s.ekle(kisi("ece_yan_oturan", 150, 880, boy=400))
    s.ekle(kisi("kerem_on_ziplayan", 900, 880, boy=420), etiket(720, 560, "kerem"))
    s.ekle(balon(1000, 290, "HADİ GEL,\nTOP OYNAYALIM!", 950, 450, fs=48, kalin=True))
    s.ekle(kisi("ayse_on_sus_isareti", 1360, 880, boy=420), etiket(1360, 400, "ayse"), etiket(150, 420, "ece"))
    kaydet(s, "P35")

def P36():
    """Görev çizelgesi: perşembe ve cuma."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(20, 20, 1560, 860))
    s.ekle(kagit(50, 50, 1500, 800, "#FFFDF4"))
    s.ekle(yazi(800, 125, "BU HAFTANIN GÖREVLERİ", 56, kalin=True, renk="#2B7BB9"))
    hucre = [["Görev", "Perşembe", "Cuma"],
             ["Pencereleri açmak", "Ayşe", "Kerem"],
             ["Çöpleri toplamak", "Yusuf", "Ece"],
             ["Kitaplığı düzenlemek", "Kerem", "Ayşe"]]
    s.ekle(tablo_cizgi(90, 170, [640, 380, 380], 160, hucre, baslik_renk="#2B7BB9", ilk_renk="#E6F1FA", fs=46))
    kaydet(s, "P36")

def P37():
    """Resimli grafik: grupların temizlik yıldızları."""
    s = Sahne(1600, 900)
    s.ekle(rect(20, 20, 1560, 860, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(800, 100, "TEMİZLİK YILDIZLARI", 56, kalin=True, renk="#8A6100"))
    veri = [("Mavi grup", "#4A90C8", 5), ("Kırmızı grup", "#D9574F", 2), ("Yeşil grup", "#5E9E52", 4)]
    for i, (t, r, n) in enumerate(veri):
        y = 250 + i * 190
        s.ekle(rect(60, y - 80, 1480, 160, "#FFFFFF", rx=12, sw=2))
        s.ekle(rect(80, y - 55, 380, 110, r, rx=20, sw=3), yazi(270, y + 17, t, 48, kalin=True, renk="#FFFFFF"))
        for j in range(n): s.ekle(yildiz(580 + j * 150, y, 62))
    s.ekle(rect(500, 780, 600, 80, "#FFFFFF", rx=14, sw=3), yildiz(560, 820, 32), yazi(605, 836, "= temiz bir gün", 46, anchor="start", kalin=True))
    kaydet(s, "P37")

def P38():
    """Tatbikat krokisi: sınıftan toplanma alanına numaralı yol."""
    s = Sahne(1600, 1000)
    s.ekle(rect(10, 10, 1580, 980, "#FFFFFF", rx=16, sw=4))
    s.ekle(yazi(800, 80, "TATBİKAT YOLUMUZ", 54, kalin=True, renk="#C0392B"))
    s.ekle(_oda(40, 130, 420, 300, "SINIFIMIZ", "#FFF3C4", "sandalye_tahta"))
    s.ekle(rect(460, 230, 640, 120, "#EDEDED", sw=4), yazi(780, 310, "KORİDOR", 44, kalin=True, renk=P["koyu_gri"]))
    s.ekle(_oda(1100, 130, 460, 300, "MERDİVEN", "#ECECEC"))
    s.ekle(rect(40, 520, 1520, 440, "#E1F1D8", sw=4), yazi(1050, 600, "OKUL BAHÇESİ", 46, kalin=True, renk="#2E6B2A"))
    s.ekle(parca("toplanma_alani", 400, 950, yukseklik=400))
    s.ekle(rect(255, 597, 293, 126, "#2E8B57", rx=6, sw=0), cok_satir(401, 648, ["TOPLANMA", "ALANI"], 44, kalin=True, renk="#FFFFFF"))
    s.ekle(ok(300, 300, 540, 300, renk="#C0392B", k=9, uc=34), no(420, 300, 1, r=34))
    s.ekle(ok(1000, 290, 1170, 290, renk="#C0392B", k=9, uc=34), no(1060, 230, 2, r=34))
    s.ekle(ok(1330, 380, 1330, 640, renk="#C0392B", k=9, uc=34), no(1390, 520, 3, r=34))
    s.ekle(ok(1250, 720, 640, 760, renk="#C0392B", k=9, uc=34), no(950, 690, 4, r=34))
    kaydet(s, "P38")

def P39():
    """Lavabo: Ece musluğu açık bırakmış, kâğıt havlu yerde; Ayşe bekliyor."""
    s = Sahne(1600, 900)
    _lavabo_duvar(s)
    s.ekle(parca("musluk_lavabo_acik", 450, 600, yukseklik=240))
    s.ekle(parca("cop_kutusu_sinif", 820, 880, yukseklik=230))
    s.ekle(kagit_top(560, 850, 36), kagit_top(660, 870, 30))
    s.ekle(kisi("ece_yan_yuruyen", 1080, 880, boy=420), etiket(1080, 400, "ece"))
    s.ekle(kisi("ayse_yan_duz", 1400, 880, boy=420, ayna=True), etiket(1400, 400, "ayse"))
    s.ekle(balon(1420, 150, "Musluk açık\nkaldı!", 1400, 390, fs=46))
    kaydet(s, "P39")

def P40():
    """Kerem masasını dağınık bırakıp bahçeye gidiyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(masa_on(160, 600, 620, bacak=260))
    s.ekle(ikon("muz", 300, 570, 70), kagit_top(430, 575, 30), ellipse(580, 598, 80, 12, "#7FB4D4", sw=2), ikon("gazoz_kutu", 700, 560, 70))
    s.ekle(kagit_top(350, 850, 32), kagit_top(620, 870, 28))
    s.ekle(kisi("kerem_yan_kosan", 1150, 880, boy=420), etiket(1150, 400, "kerem"), ikon("futbol_topu", 1320, 820, 70))
    s.ekle(rect(1380, 300, 200, 580, "#8A5A35", sw=3), rect(1395, 315, 170, 565, "#F5E9D3", sw=3))
    kaydet(s, "P40")

def P41():
    """Okul bahçesi: Kerem çiçekleri suluyor, Ayşe çiçek koparmak üzere."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(ellipse(800, 770, 360, 85, "#8A5A35", sw=3))
    for i in range(16):
        x = 500 + (i % 8) * 85; y = 745 + (i // 8) * 50
        s.ekle(cicek(x, y, ["#E8879C", "#F29E4C", "#B07FD0"][i % 3]))
    s.ekle(kisi("kerem_yan_duz", 300, 880, boy=420), ikon("sulama_kabi", 400, 660, 90), etiket(300, 400, "kerem"))
    s.ekle(kisi("ayse_yan_egilmis", 1190, 880, boy=420, ayna=True), etiket(1190, 470, "ayse"))
    s.ekle(rect(1424, 380, 14, 500, P["kahve"], sw=2))
    t, h = tabela(1255, 240, 335, ["BAHÇEMİZİ", "KORUYALIM"], renk="#2E6B2A", fs=44)
    s.ekle(t)
    kaydet(s, "P41")

def P42():
    """Lavabo kartı askısı boş; Kerem parmak kaldırıyor; Ece'nin sandalyesi boş."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(rect(1250, 160, 300, 720, "#8A5A35", sw=3), rect(1265, 175, 270, 705, "#C99B6A", sw=3))
    k, hh = kart(820, 30, 420, "LAVABO KARTI", ["Kart askıdaysa", "izin al, kartı", "alıp çık."], renk="#E07A3F", fs=44, bfs=44, sol=False)
    s.ekle(k)
    s.ekle(circle(1030, 380, 14, P["koyu_gri"], sw=2), line(1030, 380, 1030, 410, sw=6, color=P["koyu_gri"]))
    s.ekle(rect(955, 420, 150, 100, "#FFFFFF", rx=10, sw=4, extra='stroke-dasharray="14 10" fill-opacity="0.7"'), yazi(1030, 485, "boş", 44, kalin=True, renk=P["koyu_gri"]))
    s.ekle(kisi("ogrt_k_yan_oturan", 160, 880))
    s.ekle(sandalye(520, 880, renk=P["turuncu"]), ad(520, 560, "Ece", RENK["ece"], fs=44))
    s.ekle(kisi("kerem_on_gosteren", 700, 880, boy=420), etiket(700, 400, "kerem"))
    kaydet(s, "P42")

if __name__ == "__main__":
    adlar = sys.argv[1:] or sorted(k for k in globals() if re.match(r"^P\d\d$", k))
    for a in adlar: globals()[a]()
