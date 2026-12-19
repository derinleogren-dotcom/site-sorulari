"""HB.1.1.4 (19.12.2026) · yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod).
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
KOD = "HB.1.1.4"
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


AD = {"ece": "Ece", "kerem": "Kerem", "ayse": "Ayşe", "yusuf": "Yusuf"}

def kaydet(s, kod):
    """1600 px, 256 renk palet PNG (PDF boyutu için). Sahne kodu 2400 px kaynağı yeniden üretebilir."""
    os.environ["VK_SVG"] = "0"; os.environ["VK_PNG_PALET"] = "0"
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



# ================================================================ HB.1.1.4 ortak
def duygu(cx, cy, r, tip="mutlu", renk="#F7C948"):
    """Duygu yüzü: mutlu, uzgun, saskin, kizgin."""
    o = circle(cx, cy, r, renk, sw=3)
    ey = cy - r * 0.2
    o += circle(cx - r * 0.35, ey, r * 0.11, KOYU, sw=0) + circle(cx + r * 0.35, ey, r * 0.11, KOYU, sw=0)
    if tip == "mutlu":
        o += path(f"M{f(cx-r*0.45)},{f(cy+r*0.2)} Q{f(cx)},{f(cy+r*0.7)} {f(cx+r*0.45)},{f(cy+r*0.2)}", "none", sw=5)
    elif tip == "uzgun":
        o += path(f"M{f(cx-r*0.42)},{f(cy+r*0.55)} Q{f(cx)},{f(cy+r*0.1)} {f(cx+r*0.42)},{f(cy+r*0.55)}", "none", sw=5)
        o += ellipse(cx + r * 0.42, ey + r * 0.32, r * 0.08, r * 0.14, "#6FB7E9", sw=0)
    elif tip == "saskin":
        o += ellipse(cx, cy + r * 0.38, r * 0.16, r * 0.22, KOYU, sw=0)
    elif tip == "kizgin":
        o += line(cx - r * 0.55, ey - r * 0.32, cx - r * 0.18, ey - r * 0.16, sw=5) + line(cx + r * 0.55, ey - r * 0.32, cx + r * 0.18, ey - r * 0.16, sw=5)
        o += path(f"M{f(cx-r*0.4)},{f(cy+r*0.5)} L{f(cx+r*0.4)},{f(cy+r*0.5)}", "none", sw=5)
    return o

def duvar(s, renk="#F3E9D2", zemin="#D9C7A6", zy=700, W=1600, H=900):
    s.ekle(rect(0, 0, W, H, renk, sw=0), rect(0, zy, W, H - zy, zemin, sw=0), line(0, zy, W, zy, sw=4))

def baslik(s, x, y, t, fs=54, renk="#8A6100"):
    s.ekle(yazi(x, y, t, fs, kalin=True, renk=renk))

def goz(cx, cy, w, renk):
    """Göz simgesi: badem biçimi + renkli iris."""
    h = w * 0.55
    o = path(f"M{f(cx-w/2)},{f(cy)} Q{f(cx)},{f(cy-h)} {f(cx+w/2)},{f(cy)} Q{f(cx)},{f(cy+h)} {f(cx-w/2)},{f(cy)} Z", "#FFFFFF", sw=4)
    o += circle(cx, cy, h * 0.42, renk, sw=2.5) + circle(cx, cy, h * 0.17, "#1A1A1A", sw=0) + circle(cx + h * 0.12, cy - h * 0.12, h * 0.07, "#FFFFFF", sw=0)
    return o

def pasta(cx, taban, w, mum):
    """İki katlı pasta + mumlar (sayısı kesin)."""
    o = rect(cx - w / 2, taban - 120, w, 120, "#F4C2D0", rx=14, sw=3)
    o += rect(cx - w * 0.36, taban - 210, w * 0.72, 92, "#FBE6EC", rx=12, sw=3)
    for i in range(7):
        x = cx - w / 2 + 20 + i * (w - 40) / 6
        o += circle(x, taban - 118, 12, "#E8879C", sw=2)
    ww = w * 0.62
    for i in range(mum):
        x = cx - ww / 2 + (i + 0.5) * ww / mum
        o += rect(x - 9, taban - 290, 18, 82, ["#4A90C8", "#F7C948", "#5E9E52"][i % 3], rx=4, sw=2.5)
        o += path(f"M{f(x)},{f(taban-336)} Q{f(x+16)},{f(taban-306)} {f(x)},{f(taban-294)} Q{f(x-16)},{f(taban-306)} {f(x)},{f(taban-336)} Z", "#F29E4C", sw=2)
    return o

def satir_kart(x, y, w, h, ad_, renk, satirlar, fs=46, ikn=None, ikh=150):
    """Adlı kart: üstte renkli ad şeridi, solda ikon, sağda satırlar."""
    o = rect(x + 7, y + 9, w, h, "#000000", rx=16, sw=0, extra='fill-opacity="0.15"') + rect(x, y, w, h, "#FFFFFF", rx=16, sw=3)
    bh = 74
    o += rect(x, y, w, bh, renk, rx=16, sw=3) + rect(x + 1.5, y + bh - 18, w - 3, 18, renk, sw=0) + line(x, y + bh, x + w, y + bh, sw=3)
    o += yazi(x + w / 2, y + 54, ad_, 48, kalin=True, renk="#FFFFFF")
    tx = x + 30
    if ikn:
        o += ikon(ikn, x + 30 + ikh / 2, y + bh + (h - bh) / 2, ikh); tx = x + 60 + ikh
    n = len(satirlar); top = y + bh + (h - bh - n * fs * 1.25) / 2 + fs * 0.85
    for i, s_ in enumerate(satirlar):
        o += yazi(tx, top + i * fs * 1.25, s_, fs, anchor="start", kalin=True)
    return o


# ================================================================ TEST GÖRSELLERİ
def P01():
    """Kerem'in tanıtım kartı (panoda) ve Kerem."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(20, 20, 1160, 600))
    k, hh = kart(50, 50, 1100, "KENDİMİ TANITIYORUM", [("Adım:", "Kerem"), ("Yaşım:", "7"), ("Sevdiğim renk:", "mavi"),
                                                       ("Sevdiğim oyun:", "futbol"), ("İyi yaptığım iş:", "hızlı koşmak")],
                 renk="#4A90C8", fs=48, bfs=50)
    s.ekle(k, raptiye(70, 68), raptiye(1130, 68))
    s.ekle(rect(870, 160, 250, 300, "#E3F0FA", rx=10, sw=3))
    s.ekle(kirp("f01", 870, 160, 250, 300, kisi("kerem_on_duz", 995, 760, boy=560)))
    s.ekle(kisi("kerem_on_gosteren", 1380, 890, boy=470), etiket(1380, 380, "kerem"))
    s.ekle(kisi("ece_yan_oturan", 230, 890, boy=330), kisi("yusuf_yan_oturan", 560, 890, boy=330))
    kaydet(s, "P01")

BOY = dict(ece=118, kerem=125, ayse=112, yusuf=121)
def P02():
    """Boy cetveli önünde dört çocuk; her başın hizasında çizgi ve cm."""
    s = Sahne(1600, 1080)
    duvar(s, "#EAF4EC", "#D9C7A6", zy=960, H=1080)
    Z = 960
    def yy(cm): return Z - (300 + (cm - 100) * 10)
    s.ekle(rect(90, yy(132) - 10, 120, yy(96) - yy(132) + 20, "#FFF3C4", rx=8, sw=3))
    for cm in range(96, 133, 2):
        w = 50 if cm % 10 == 0 else 26
        s.ekle(line(210 - w, yy(cm), 210, yy(cm), sw=3 if cm % 10 == 0 else 2))
    for cm in (100, 110, 120, 130):
        s.ekle(yazi(150, yy(cm) + 15, str(cm), 42, anchor="end", kalin=True))
    s.ekle(yazi(150, yy(132) - 30, "cm", 44, kalin=True))
    for k, x in [("ece", 480), ("kerem", 770), ("ayse", 1060), ("yusuf", 1350)]:
        cm = BOY[k]; top = yy(cm)
        s.ekle(kisi(f"{k}_on_duz", x, Z, boy=Z - top))
        s.ekle(rect(x - 120, top - 8, 240, 16, "#8A5A35", rx=6, sw=2.5))
        s.ekle(rect(x - 95, top - 92, 190, 66, "#FFFFFF", rx=12, sw=3), yazi(x, top - 42, f"{cm} cm", 44, kalin=True, renk=RENK[k]))
        s.ekle(etiket(x, Z + 22, k))
    s.ekle(yazi(800, 70, "BOY CETVELİMİZ", 56, kalin=True, renk="#2E6B2A"))
    kaydet(s, "P02")

def P03():
    """Resimli grafik: sınıfın göz renkleri (her göz = 1 öğrenci)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    baslik(s, 800, 100, "SINIFIMIZIN GÖZ RENKLERİ")
    veri = [("Kahverengi", 9, "#7A4A24"), ("Siyah", 5, "#2B2B2B"), ("Yeşil", 3, "#4E9A3E"), ("Mavi", 2, "#3D7CC9")]
    for i, (t, n, r) in enumerate(veri):
        y = 230 + i * 160
        s.ekle(rect(60, y - 68, 1480, 136, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2))
        s.ekle(yazi(90, y + 17, t, 48, anchor="start", kalin=True))
        s.ekle(line(420, y - 62, 420, y + 62, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(goz(500 + j * 118, y, 100, r))
    s.ekle(rect(560, 860, 520, 80, "#FFFFFF", rx=14, sw=3), goz(630, 900, 80, "#7A4A24"), yazi(690, 916, "= 1 öğrenci", 46, anchor="start", kalin=True))
    kaydet(s, "P03")

def P04():
    """Sevdiğim yiyecekler tablosu (✓ severim, ✗ sevmem)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", 0, 0, 1600, 1000))
    s.ekle(kagit(40, 30, 1520, 940, "#FFFDF4"))
    baslik(s, 800, 105, "SEVDİĞİMİZ YİYECEKLER")
    W = [380, 280, 280, 280, 280]; x0 = 60
    hucre = [["", "Elma", "Süt", "Havuç", "Balık"],
             ["Ece", "tik", "tik", "tik", "carpi"],
             ["Kerem", "tik", "carpi", "carpi", "tik"],
             ["Ayşe", "carpi", "tik", "carpi", "tik"],
             ["Yusuf", "tik", "tik", "tik", "carpi"]]
    s.ekle(tablo_cizgi(x0, 150, W, 140, hucre, fs=48))
    # başlık ikonları
    xx = x0 + W[0]
    for ik, ad_ in [("elma", "Elma"), ("sut", "Süt"), ("havuc", "Havuç"), ("balik", "Balık")]:
        s.ekle(rect(xx, 150, 280, 140, "#E9A400", sw=3), ikon(ik, xx + 60, 220, 90), yazi(xx + 175, 237, ad_, 46, kalin=True, renk="#FFFFFF")); xx += 280
    s.ekle(tik(560, 905, 0.8), yazi(610, 920, "severim", 44, anchor="start", kalin=True),
           carpi(900, 905, 0.8), yazi(950, 920, "sevmem", 44, anchor="start", kalin=True))
    kaydet(s, "P04")

def P05():
    """Yusuf'un doğum günü: 7 mumlu pasta, pankart."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    s.ekle(parca("bayrak_dizisi", 800, 150, genislik=1500))
    s.ekle(rect(330, 170, 940, 100, "#FFFFFF", rx=18, sw=4), yazi(800, 240, "İYİ Kİ DOĞDUN YUSUF!", 60, kalin=True, renk="#D9574F"))
    s.ekle(kisi("ece_on_mutlu", 260, 880, boy=420), kisi("kerem_on_mutlu", 1380, 880, boy=420))
    s.ekle(kisi("yusuf_on_mutlu", 610, 800, boy=450))
    s.ekle(masa_on(430, 700, 760, renk="#F5E9D3", bacak=180))
    s.ekle(pasta(930, 700, 400, 7))
    s.ekle(parca("hediye_kutusu", 1240, 880, yukseklik=130), parca("balonlar", 90, 560, yukseklik=380))
    s.ekle(etiket(260, 400, "ece"), etiket(1380, 400, "kerem"), etiket(610, 300, "yusuf"))
    kaydet(s, "P05")

def P06():
    """Ece'nin fotoğraf albümü: 1, 4 ve 7 yaşında."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#EADBC4", sw=0))
    s.ekle(rect(40, 40, 1520, 820, "#8A5A35", rx=24, sw=4), rect(70, 70, 1460, 760, "#FFFBF0", rx=12, sw=3))
    baslik(s, 800, 135, "ECE'NİN ALBÜMÜ", 52, renk="#8A5A35")
    for i, (yas, boy, cm) in enumerate([(1, 200, 75), (4, 300, 102), (7, 400, 118)]):
        x = 110 + i * 470; y = 180
        s.ekle(rect(x, y, 440, 520, "#FFFFFF", rx=6, sw=3), rect(x + 20, y + 20, 400, 420, "#DDEFF7", sw=2))
        s.ekle(rect(x + 20, y + 360, 400, 80, "#BFE0A8", sw=0))
        s.ekle(kirp(f"a6{i}", x + 20, y + 20, 400, 420, kisi("ece_on_duz", x + 220, y + 430, boy=boy)))
        s.ekle(yazi(x + 220, y + 495, f"{yas} YAŞINDA", 46, kalin=True))
        s.ekle(rect(x + 120, y + 556, 200, 66, "#FFF3C4", rx=10, sw=3), yazi(x + 220, y + 603, f"{cm} cm", 44, kalin=True))
    kaydet(s, "P06")

def P07():
    """Spor salonu önünde ayakkabı rafı; numaralar ve adlar."""
    s = Sahne(1600, 900)
    duvar(s, "#E9EEF5", "#C9B48F", zy=760)
    s.ekle(rect(1180, 120, 360, 620, "#8A5A35", sw=3), rect(1195, 135, 330, 605, "#C99B6A", sw=3))
    t, h = tabela(1150, 30, 420, ["SPOR SALONU"], renk="#2E6B2A", fs=46)
    s.ekle(t)
    s.ekle(rect(60, 520, 1060, 24, P["kahve"], sw=3), rect(60, 740, 1060, 20, P["kahve"], sw=3),
           rect(60, 520, 24, 240, P["kahve"], sw=3), rect(1096, 520, 24, 240, P["kahve"], sw=3))
    veri = [("ece", "ayakkabi_cift_kirmizi", 30), ("kerem", "ayakkabi_cift_mavi", 32), ("ayse", "spor_ayakkabi", 29), ("yusuf", "bot", 31)]
    for i, (k, a, n) in enumerate(veri):
        x = 190 + i * 255
        s.ekle(parca(a, x, 518, genislik=200))
        s.ekle(rect(x - 110, 560, 220, 165, "#FFFFFF", rx=12, sw=3, extra=f'style="stroke:{RENK[k]}"'))
        s.ekle(yazi(x, 615, AD[k], 46, kalin=True, renk=RENK[k]), yazi(x, 700, f"{n}", 64, kalin=True))
    s.ekle(yazi(590, 380, "AYAKKABI RAFI", 56, kalin=True, renk="#8A5A35"))
    s.ekle(rect(330, 90, 520, 200, "#FFFFFF", rx=14, sw=3), yazi(590, 170, "Ayakkabılar", 46, kalin=True, renk="#2E6B2A"),
           yazi(590, 240, "numarasıyla rafta", 46, kalin=True, renk="#2E6B2A"))
    s.ekle(kisi("ayse_yan_yuruyen", 1250, 890, boy=380), kisi("kerem_yan_yuruyen", 1440, 890, boy=380))
    kaydet(s, "P07")

def P08():
    """Pano: Neleri iyi yaparız? (dört kart)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", 0, 0, 1600, 1000))
    s.ekle(pano(20, 20, 1560, 960))
    baslik(s, 800, 110, "NELERİ İYİ YAPARIZ?", 58, renk="#FFFFFF")
    kartlar = [("ece", "boya_paleti", ["Resim", "yaparım."]), ("kerem", "futbol_topu", ["Hızlı", "koşarım."]),
               ("ayse", "gitar", ["Şarkı", "söylerim."]), ("yusuf", "lego", ["Legodan", "kule yaparım."])]
    for i, (k, ik, sat) in enumerate(kartlar):
        x = 60 + (i % 2) * 750; y = 160 + (i // 2) * 400
        s.ekle(satir_kart(x, y, 720, 360, AD[k], RENK[k], sat, fs=50, ikn=ik, ikh=190))
        s.ekle(raptiye(x + 360, y + 12))
    kaydet(s, "P08")

def P09():
    """Bahçede Kerem ve Yusuf sevdiklerini anlatıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("kerem_yan_duz", 420, 880, boy=440), kisi("yusuf_yan_duz", 1180, 880, boy=440, ayna=True))
    s.ekle(parca("futbol_topu", 800, 870, yukseklik=120))
    s.ekle(etiket(230, 520, "kerem"), etiket(1370, 520, "yusuf"))
    s.ekle(balon(380, 170, "Futbolu ve\nelmayı severim.", 420, 420, fs=50))
    s.ekle(balon(1220, 170, "Ben futbolu ve\nmuzu severim.", 1180, 420, fs=50))
    kaydet(s, "P09")

def P10():
    """Ayşe aynanın karşısında; balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_yatak_oda"))
    mx, my, mw, mh = 900, 150, 520, 720
    s.ekle(rect(mx - 24, my - 24, mw + 48, mh + 48, "#8A5A35", rx=30, sw=4))
    ic = rect(mx, my, mw, mh, "#DDEFF7", sw=0) + kisi("ayse_yan_duz", mx + 230, my + mh + 20, boy=560, ayna=True)
    ic += path(f"M{mx+60},{my+40} L{mx+140},{my+40} L{mx+40},{my+160} Z", "#FFFFFF", sw=0, extra='fill-opacity="0.6"')
    s.ekle(kirp("ayna10", mx, my, mw, mh, ic), rect(mx, my, mw, mh, "none", sw=4))
    s.ekle(kisi("ayse_yan_duz", 560, 890, boy=560))
    s.ekle(etiket(560, 270, "ayse"))
    s.ekle(soru_balonu(240, 230, 500, 380))
    kaydet(s, "P10")

def P11():
    """Duygu panosu: Bugün nasıl hissediyorum?"""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", 0, 0, 1600, 1000))
    s.ekle(pano(20, 20, 1560, 960))
    baslik(s, 800, 105, "BUGÜN NASIL HİSSEDİYORUM?", 56, renk="#FFFFFF")
    kol = [("MUTLU", "mutlu", ["ece", "yusuf"], "#F7C948"), ("ÜZGÜN", "uzgun", ["kerem"], "#9CC7EA"), ("ŞAŞKIN", "saskin", ["ayse"], "#F6B38A")]
    for i, (t, tip, kim, r) in enumerate(kol):
        x = 70 + i * 490
        s.ekle(kagit(x, 150, 450, 790, "#FFFDF4"))
        s.ekle(duygu(x + 225, 290, 105, tip, r), yazi(x + 225, 470, t, 52, kalin=True))
        for j, k in enumerate(kim):
            y = 530 + j * 150
            s.ekle(rect(x + 65, y, 320, 110, "#FFFFFF", rx=16, sw=4, extra=f'style="stroke:{RENK[k]}"'), raptiye(x + 225, y + 6),
                   yazi(x + 225, y + 75, AD[k], 52, kalin=True, renk=RENK[k]))
    kaydet(s, "P11")

def P12():
    """Sütun grafiği: en sevdiğimiz oyun."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=20, sw=4))
    baslik(s, 800, 95, "EN SEVDİĞİMİZ OYUN", 56, renk="#2E6B2A")
    x0, y0, bw, gap, k = 230, 820, 230, 100, 75
    for v in range(0, 9):
        y = y0 - v * k
        s.ekle(line(x0, y, 1520, y, sw=2 if v else 4, color="#C9CDD2" if v else P["kontur"]))
        s.ekle(yazi(x0 - 25, y + 15, str(v), 44, anchor="end", kalin=True))
    s.ekle(line(x0, y0, x0, y0 - 8 * k - 20, sw=4))
    s.ekle(yazi(75, 470, "Öğrenci sayısı", 44, kalin=True, extra='transform="rotate(-90 75 470)"'))
    veri = [("Saklambaç", 6, "#F29E4C"), ("İp atlama", 4, "#E8879C"), ("Futbol", 8, "#4A90C8"), ("Lego", 5, "#6BAA5A")]
    for i, (t, v, r) in enumerate(veri):
        x = x0 + 70 + i * (bw + gap)
        s.ekle(rect(x, y0 - v * k, bw, v * k, r, sw=3))
        s.ekle(yazi(x + bw / 2, y0 + 62, t, 46, kalin=True))
    kaydet(s, "P12")

def P13():
    """Kerem'in yapabildikleri: geçen yıl / bu yıl."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", 0, 0, 1600, 1000))
    s.ekle(kagit(30, 30, 1180, 940, "#FFFDF4"))
    baslik(s, 620, 110, "KEREM'İN YAPABİLDİKLERİ", 52, renk="#1F4E8C")
    hucre = [["", "Geçen yıl", "Bu yıl"],
             ["Ayakkabı bağlamak", "carpi", "tik"],
             ["Bisiklete binmek", "carpi", "tik"],
             ["Yüzmek", "carpi", "carpi"],
             ["Resim yapmak", "tik", "tik"]]
    s.ekle(tablo_cizgi(60, 160, [520, 300, 300], 130, hucre, baslik_renk="#4A90C8", fs=44))
    s.ekle(tik(300, 885, 0.8), yazi(350, 900, "yapabiliyor", 44, anchor="start", kalin=True),
           carpi(700, 885, 0.8), yazi(750, 900, "yapamıyor", 44, anchor="start", kalin=True))
    s.ekle(kisi("kerem_on_gosteren", 1400, 980, boy=470), etiket(1400, 470, "kerem"))
    kaydet(s, "P13")

def parmak_izi(cx, cy, tip, renk="#34507A"):
    o = ellipse(cx, cy, 110, 145, "#FFFFFF", sw=3)
    st = f'fill="none" stroke="{renk}" stroke-width="7" stroke-linecap="round"'
    if tip == "girdap":
        for i in range(1, 7): o += f'<ellipse cx="{cx}" cy="{cy+5}" rx="{i*15}" ry="{i*20}" {st}/>'
    elif tip == "ilmek":
        for i in range(1, 7):
            w = i * 15; h = i * 22
            o += f'<path d="M{f(cx-w)},{f(cy+110)} L{f(cx-w)},{f(cy)} Q{f(cx-w)},{f(cy-h)} {f(cx)},{f(cy-h)} Q{f(cx+w)},{f(cy-h)} {f(cx+w)},{f(cy)} L{f(cx+w*0.4)},{f(cy+110)}" {st}/>'
    elif tip == "kemer":
        for i in range(7):
            yy = cy + 100 - i * 32
            o += f'<path d="M{f(cx-95+i*6)},{f(yy)} Q{f(cx)},{f(yy-40-i*6)} {f(cx+95-i*6)},{f(yy)}" {st}/>'
    else:  # cift ilmek
        for i in range(1, 6):
            o += f'<path d="M{f(cx-i*18)},{f(cy-i*18)} Q{f(cx+i*30)},{f(cy-i*10)} {f(cx)},{f(cy)} Q{f(cx-i*30)},{f(cy+i*10)} {f(cx+i*18)},{f(cy+i*18)}" {st}/>'
    return kirp(f"pz{cx}", cx - 110, cy - 145, 220, 290, o) + ellipse(cx, cy, 110, 145, "none", sw=3)

def P14():
    """Parmak izlerimiz kâğıdı + mürekkep, büyüteç."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#E3C79B", sw=0))
    s.ekle(kagit(40, 30, 1240, 840, "#FFFFFF"))
    baslik(s, 660, 105, "PARMAK İZLERİMİZ", 54, renk="#34507A")
    for i, (k, tip) in enumerate([("ece", "ilmek"), ("kerem", "girdap"), ("ayse", "kemer"), ("yusuf", "cift")]):
        x = 190 + i * 300
        s.ekle(parmak_izi(x, 400, tip))
        s.ekle(etiket(x, 600, k, fs=46))
    s.ekle(rect(90, 720, 1140, 110, "#FFF3C4", rx=14, sw=3), yazi(660, 795, "Her izin altına sahibinin adını yazdık.", 44, kalin=True))
    s.ekle(rect(1330, 120, 220, 140, "#34507A", rx=16, sw=3), rect(1350, 140, 180, 100, "#1E3352", rx=10, sw=2))
    s.ekle(ikon("buyutec", 1440, 560, 300))
    kaydet(s, "P14")

def P15():
    """Yusuf'un kapı pervazındaki boy işaretleri (100-130 cm arası yakın görünüm)."""
    s = Sahne(1600, 1000)
    duvar(s, "#F6EEDD", "#C9A97A", zy=920, H=1000)
    Z = 920
    def yy(cm): return Z - (300 + (cm - 100) * 12)
    s.ekle(rect(520, 40, 60, 880, "#FFFFFF", sw=3), rect(580, 40, 420, 880, "#C99B6A", sw=3), rect(1000, 40, 60, 880, "#FFFFFF", sw=3))
    s.ekle(circle(960, 560, 16, "#8A6100", sw=3))
    for yas, cm in [(5, 109), (6, 115), (7, 121)]:
        y = yy(cm)
        s.ekle(line(520, y, 580, y, sw=7, color="#D9574F"))
        s.ekle(rect(60, y - 34, 400, 68, "#FFFFFF", rx=12, sw=3), yazi(260, y + 15, f"{yas} yaş: {cm} cm", 44, kalin=True))
        s.ekle(line(460, y, 520, y, sw=3))
    s.ekle(kisi("yusuf_yan_duz", 1220, Z, boy=Z - yy(121), ayna=True), etiket(1400, 420, "yusuf"))
    s.ekle(balon(1290, 150, "Her yaş günümde\nboyumu işaretledik.", 1240, 360, fs=46))
    s.ekle(ikon("kalem", 300, 700, 120))
    kaydet(s, "P15")

def P16():
    """Tahtada bilmece; Ece, Ayşe, Kerem."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(tahta(420, 40, 760, 330, ["Saçım iki kuyruklu.", "Elbisem pembe.", "Ben kimim?"], fs=54))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 880, boy=560))
    for k, x in [("ayse", 680), ("kerem", 980), ("ece", 1280)]:
        s.ekle(kisi(f"{k}_on_duz", x, 880, boy=420), etiket(x, 400, k))
    kaydet(s, "P16")

def P17():
    """Ece ile Ayşe karşılaştırma tablosu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", 0, 0, 1600, 1000))
    s.ekle(kisi("ece_on_duz", 160, 980, boy=440), etiket(160, 480, "ece"))
    s.ekle(kisi("ayse_on_duz", 1440, 980, boy=440), etiket(1440, 480, "ayse"))
    s.ekle(kagit(300, 40, 1000, 920, "#FFFDF4"))
    baslik(s, 800, 120, "ECE İLE AYŞE", 52, renk="#8A6100")
    hucre = [["", "Ece", "Ayşe"],
             ["Yaşı", "7", "7"],
             ["Saçı", "uzun", "kısa"],
             ["Sevdiği renk", "pembe", "yeşil"],
             ["Sevdiği hayvan", "kedi", "köpek"]]
    s.ekle(tablo_cizgi(325, 170, [450, 250, 250], 150, hucre, fs=44))
    kaydet(s, "P17")

def P18():
    """Kulüp afişi + Kerem'in balonu."""
    s = Sahne(1600, 900)
    duvar(s, "#F3E9D2", "#D9C7A6", zy=700)
    s.ekle(pano(40, 30, 900, 440))
    k, hh = kart(70, 60, 840, "KULÜPLERİMİZ", ["Resim kulübü: Salı", "Satranç kulübü: Perşembe", "Futbol kulübü: Cuma"], renk="#7A6FB0", fs=50, bfs=52)
    s.ekle(k)
    for i, ik in enumerate(["boya_paleti", "satranc", "futbol_topu"]):
        s.ekle(ikon(ik, 830, 60 + 89 + 26 + (i + 0.5) * 75 + 4, 64))
    s.ekle(kisi("kerem_yan_duz", 1200, 880, boy=440, ayna=True), etiket(1360, 470, "kerem"))
    s.ekle(balon(1260, 160, "Satranç oynamayı\nçok severim.", 1210, 420, fs=48))
    s.ekle(kisi("ece_yan_yuruyen", 330, 880, boy=300))
    kaydet(s, "P18")

def P19():
    """Parkta Ayşe tekerlekli sandalyede; üç çocuğun balonu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", 0, 0, 1600, 1000))
    s.ekle(kisi("ece_yan_duz", 170, 980, boy=420), etiket(170, 500, "ece"))
    s.ekle(parca("ayse_yan_tekerlekli_sandalye", 560, 980, yukseklik=380), etiket(560, 540, "ayse"))
    s.ekle(kisi("kerem_on_gosteren", 1000, 980, boy=420), parca("futbol_topu", 860, 975, yukseklik=90), etiket(1000, 500, "kerem"))
    s.ekle(kisi("yusuf_yan_duz", 1400, 980, boy=420, ayna=True), etiket(1400, 500, "yusuf"))
    s.ekle(balon(250, 130, "Gel, birlikte\noynayalım!", 170, 495, fs=48))
    s.ekle(balon(800, 300, "Topu sana\natıyorum Ayşe!", 980, 495, fs=48))
    s.ekle(balon(1330, 130, "Sen bizimle\noynayamazsın!", 1400, 495, fs=48))
    kaydet(s, "P19")

def P20():
    """Doğum günü takvimi panosu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", 0, 0, 1600, 1000))
    s.ekle(pano(20, 20, 1560, 960))
    baslik(s, 800, 100, "DOĞUM GÜNÜ TAKVİMİMİZ", 56, renk="#FFFFFF")
    aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    adlar = {0: ("Ece", RENK["ece"]), 1: ("Ela", "#7A6FB0"), 2: ("Kerem", RENK["kerem"]), 4: ("Can", "#E07A3F"),
             5: ("Ayşe", RENK["ayse"]), 8: ("Mina", "#15936b"), 9: ("Yusuf", RENK["yusuf"]), 11: ("Efe", "#8A6100")}
    renkler = ["#BFDCEF", "#BFDCEF", "#CDEBC0", "#CDEBC0", "#CDEBC0", "#FDE59A", "#FDE59A", "#FDE59A", "#F6C9A8", "#F6C9A8", "#F6C9A8", "#BFDCEF"]
    for i, a in enumerate(aylar):
        x = 60 + (i % 4) * 375; y = 150 + (i // 4) * 270
        s.ekle(rect(x, y, 350, 245, "#FFFFFF", rx=14, sw=3), rect(x, y, 350, 85, renkler[i], rx=14, sw=3), rect(x + 1.5, y + 65, 347, 20, renkler[i], sw=0))
        s.ekle(line(x, y + 85, x + 350, y + 85, sw=3), yazi(x + 175, y + 60, a, 46, kalin=True))
        if i in adlar:
            t, r = adlar[i]
            s.ekle(yazi(x + 175, y + 180, t, 54, kalin=True, renk=r))
    kaydet(s, "P20")

def P21():
    """Kerem bebekken giydiği tişörtü buldu; annesi ve Kerem konuşuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_yatak_oda"))
    s.ekle(kisi("anne_yan_gosteren", 1250, 890, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 620, 890, boy=440), etiket(470, 420, "kerem"))
    s.ekle(parca("tisort", 760, 700, yukseklik=110))
    s.ekle(rect(150, 700, 280, 180, "#C99B6A", rx=8, sw=3), rect(165, 715, 250, 70, "#E3C79B", sw=2), circle(290, 750, 10, P["kahve"], sw=2))
    s.ekle(balon(500, 150, "Bana çok\nküçük!", 600, 420, fs=52, kalin=True))
    s.ekle(balon(1130, 130, "Bunu bir yaşındayken\ngiyerdin.", 1210, 310, fs=48))
    kaydet(s, "P21")

def P22():
    """Yetenek şenliği programı (sahne önünde)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sahne", 0, 0, 1600, 1000))
    k, hh = kart(260, 60, 1080, "YETENEK ŞENLİĞİ", ["1. Ece: Resim yapacak.", "2. Yusuf: İp atlayacak.", "3. Ayşe: Şarkı söyleyecek.", "4. Kerem: Fıkra anlatacak."],
                 renk="#C0392B", fs=54, bfs=56)
    s.ekle(k)
    for i, ik in enumerate(["boya_paleti", "ip_atlama", "gitar", "kitap_acik"]):
        s.ekle(ikon(ik, 1240, 60 + 95 + 26 + (i + 0.5) * 81 + 6, 70))
    kaydet(s, "P22")

def P23():
    """Ayşe'nin tanıtım formu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", 0, 0, 1600, 1000))
    k, hh = kart(40, 40, 1120, "ÖĞRENCİ TANITIM FORMU", [("Adı:", "Ayşe"), ("Yaşı:", "7"), ("Boyu:", "112 cm"), ("Göz rengi:", "kahverengi"),
                                                          ("Sevdiği hayvan:", "kedi"), ("Sevdiği oyun:", "saklambaç")], renk="#15936b", fs=50, bfs=50)
    s.ekle(k)
    s.ekle(rect(860, 170, 260, 320, "#E6F4EA", rx=10, sw=3), kirp("f23", 860, 170, 260, 320, kisi("ayse_on_duz", 990, 800, boy=600)))
    s.ekle(kisi("ayse_on_gosteren", 1380, 980, boy=470), etiket(1380, 480, "ayse"))
    kaydet(s, "P23")

def P24():
    """Dört çocuk kendini bir cümleyle anlatıyor."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", 0, 0, 1600, 1000))
    veri = [("ece", "Saçım uzun ve\nkahverengi."), ("kerem", "Futbol oynamayı\nseverim."), ("ayse", "Karanlıkta biraz\nkorkarım."), ("yusuf", "Yüzmeyi iyi\nbilirim.")]
    for i, (k, t) in enumerate(veri):
        x = 200 + i * 400
        s.ekle(kisi(f"{k}_on_duz", x, 980, boy=430), etiket(x, 500, k))
        s.ekle(balon(x, 130 + (i % 2) * 150, t, x, 495, fs=46))
    kaydet(s, "P24")

def kutu(x, y, w, h, renk, t, kart_t):
    o = rect(x, y, w, h, renk, rx=10, sw=4) + rect(x - 10, y - 30, w + 20, 40, renk, rx=8, sw=4)
    o += rect(x + 4, y + 70, w - 8, 90, "#FFFFFF", rx=12, sw=3) + yazi(x + w / 2, y + 130, t, 44, kalin=True)
    # kutudan taşan örnek kart
    o += rect(x + 40, y - 190, w - 80, 150, "#FFFDF4", rx=10, sw=3) + cok_satir(x + w / 2, y - 125, kart_t.split("\n"), 44)
    return o

def P25():
    """Üç kutuya kart ayırma; Ece'nin elinde bir kart kaldı."""
    s = Sahne(1600, 1000)
    duvar(s, "#EAF4EC", "#D9C7A6", zy=760, H=1000)
    s.ekle(kisi("ece_on_duz", 140, 990, boy=430), etiket(140, 500, "ece"))
    s.ekle(rect(20, 70, 360, 190, "#FFF3C4", rx=12, sw=4), cok_satir(200, 145, ["Ayakkabımı", "bağlarım."], 48, kalin=True))
    s.ekle(ok(200, 270, 160, 470, renk=RENK["ece"], k=6, uc=26))
    for i, (t, r, kt) in enumerate([("Görünüşüm", "#9CC7EA", "Saçım\nkahverengi."), ("Sevdiklerim", "#F6B38A", "Kedileri\nseverim."),
                                    ("Yapabildiklerim", "#B9DFA8", "Resim\nyaparım.")]):
        x = 385 + i * 405
        s.ekle(kutu(x, 560, 398, 400, r, t, kt))
    kaydet(s, "P25")

def P26():
    """Koşu yarışı kürsüsü."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    Z = 880
    blok = [(2, 560, 200, "yusuf"), (1, 800, 300, "kerem"), (3, 1040, 130, "ayse")]
    for n, x, h, k in blok:
        s.ekle(rect(x - 120, Z - h, 240, h, ["#F7C948", "#C9CDD2", "#D9A47C"][n - 1], sw=4))
        s.ekle(yazi(x, Z - h / 2 + 30, str(n), 80, kalin=True))
        s.ekle(kisi(f"{k}_on_mutlu", x, Z - h, boy=380), etiket(x, Z - h - 440, k))
    s.ekle(kisi("ece_yan_duz", 1380, 880, boy=420, ayna=True), etiket(1380, 400, "ece"))
    s.ekle(rect(60, 40, 400, 110, "#FFFFFF", rx=14, sw=4), yazi(260, 115, "KOŞU YARIŞI", 54, kalin=True, renk="#C0392B"))
    kaydet(s, "P26")

def P27():
    """Kerem'in günlüğü (açık defter)."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#E3C79B", sw=0))
    s.ekle(rect(60, 40, 1480, 820, "#1F4E8C", rx=24, sw=4), rect(90, 60, 700, 780, "#FFFFFF", rx=8, sw=3), rect(810, 60, 700, 780, "#FFFFFF", rx=8, sw=3))
    for x0 in (90, 810):
        for i in range(9): s.ekle(line(x0 + 30, 250 + i * 70, x0 + 670, 250 + i * 70, sw=2, color="#BFDCEF"))
    s.ekle(yazi(440, 140, "KEREM'İN GÜNLÜĞÜ", 50, kalin=True, renk="#1F4E8C"), yazi(1160, 140, "12 Ekim", 50, kalin=True, renk="#1F4E8C"))
    s.ekle(cok_satir(130, 235, ["Bugün resim yaptım.", "Resmim güzel olmadı.", "Biraz üzüldüm."], 50, anchor="start", lh=1.4))
    s.ekle(duygu(440, 690, 90, "uzgun", "#9CC7EA"))
    s.ekle(cok_satir(850, 235, ["Teneffüste futbol", "oynadık. Gol attım.", "Çok sevindim!"], 50, anchor="start", lh=1.4))
    s.ekle(duygu(1080, 690, 90, "mutlu"), ikon("futbol_topu", 1300, 690, 140))
    kaydet(s, "P27")

def P28():
    """Yusuf'un odası: gitar, piyano, nota afişi."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_yatak_oda"))
    s.ekle(parca("piyano_dik", 1250, 880, yukseklik=420))
    s.ekle(parca("gitar", 860, 880, yukseklik=330))
    s.ekle(kagit(1060, 60, 400, 300, "#FFF3C4"))
    for i, (x, y) in enumerate([(1140, 250), (1240, 200), (1340, 260)]):
        s.ekle(ellipse(x, y, 30, 22, KOYU, sw=0), line(x + 27, y, x + 27, y - 110, sw=6))
    s.ekle(line(1167, 140, 1267, 90, sw=10), line(1267, 90, 1367, 150, sw=10))
    s.ekle(kisi("yusuf_on_mutlu", 500, 880, boy=440), etiket(500, 380, "yusuf"))
    kaydet(s, "P28")

def P29():
    """Resimli grafik: en sevdiğimiz mevsim (her yüz 1 öğrenci)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F4FAF2", rx=20, sw=4))
    baslik(s, 800, 100, "EN SEVDİĞİMİZ MEVSİM", 56, renk="#2E6B2A")
    veri = [("İlkbahar", 6), ("Yaz", 7), ("Sonbahar", 2), ("Kış", 3)]
    for i, (t, n) in enumerate(veri):
        y = 230 + i * 160
        s.ekle(rect(60, y - 68, 1480, 136, "#FFFFFF" if i % 2 else "#E3F0DD", rx=12, sw=2))
        s.ekle(yazi(90, y + 17, t, 48, anchor="start", kalin=True))
        s.ekle(line(400, y - 62, 400, y + 62, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(yuz(480 + j * 125, y, 50))
    s.ekle(rect(580, 860, 440, 80, "#FFFFFF", rx=14, sw=3), yuz(640, 900, 32), yazi(690, 916, "= 1 öğrenci", 46, anchor="start", kalin=True))
    kaydet(s, "P29")

def P30():
    """El çizimleri ve uzunlukları."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#E3C79B", sw=0))
    s.ekle(kagit(40, 30, 1520, 940, "#FFFFFF"))
    baslik(s, 800, 110, "ELLERİMİZİN UZUNLUĞU", 54, renk="#8A6100")
    for i, (k, cm) in enumerate([("ece", 12), ("kerem", 14), ("ayse", 11), ("yusuf", 13)]):
        x = 240 + i * 370; h = cm * 30; alt = 680
        s.ekle(f'<g opacity="0.95">' + parca("el_acik_on", x, alt, yukseklik=h) + '</g>')
        s.ekle(etiket(x, alt + 30, k, fs=46))
        s.ekle(rect(x - 90, alt + 120, 180, 70, "#FFF3C4", rx=12, sw=3), yazi(x, alt + 170, f"{cm} cm", 46, kalin=True))
    kaydet(s, "P30")

def P31():
    """Teneffüs: Ece'nin dondurması yere düştü."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_park"))
    s.ekle(kisi("ece_on_uzgun", 620, 880, boy=430), etiket(620, 380, "ece"))
    s.ekle(f'<g transform="rotate(115 760 850)">' + parca("dondurma_koni", 760, 850, yukseklik=130, capa="merkez") + '</g>')
    s.ekle(ellipse(700, 868, 60, 16, "#F4C2D0", sw=2))
    s.ekle(kisi("kerem_on_mutlu", 1100, 880, boy=430), parca("futbol_topu", 1250, 875, yukseklik=90), etiket(1100, 380, "kerem"))
    s.ekle(kisi("ayse_yan_duz", 220, 880, boy=420), etiket(220, 400, "ayse"))
    kaydet(s, "P31")

# ================================================================ OYSS GÖRSELLERİ
def P32():
    """Yusuf'un tanıtım kartı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(20, 20, 1200, 640))
    k, hh = kart(50, 50, 1140, "BENİ TANIYOR MUSUN?", [("Adım:", "Yusuf"), ("Yaşım:", "7"), ("Saçım:", "açık kahverengi"),
                                                       ("Sevdiğim hayvan:", "köpek"), ("Sevdiğim yemek:", "makarna"), ("İyi yaptığım iş:", "kule yapmak")],
                 renk="#D9574F", fs=48, bfs=50)
    s.ekle(k, raptiye(70, 68), raptiye(1170, 68))
    s.ekle(rect(900, 160, 260, 310, "#FBE3E1", rx=10, sw=3), kirp("f32", 900, 160, 260, 310, kisi("yusuf_on_duz", 1030, 780, boy=580)))
    s.ekle(kisi("yusuf_on_gosteren", 1420, 890, boy=460), etiket(1420, 380, "yusuf"))
    s.ekle(parca("kopek", 1240, 890, yukseklik=160))
    kaydet(s, "P32")

def P33():
    """Yatay sütun grafiği: 1-B sınıfından dört öğrencinin boyu."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=20, sw=4))
    baslik(s, 800, 100, "BOYLARIMIZ (cm)", 56, renk="#1F4E8C")
    x0, k = 300, 9.0  # 100 cm'den başlar
    for v in range(100, 131, 5):
        x = x0 + (v - 100) * 36
        s.ekle(line(x, 170, x, 790, sw=2 if v > 100 else 4, color="#C9CDD2" if v > 100 else P["kontur"]))
        s.ekle(yazi(x, 850, str(v), 44, kalin=True))
    veri = [("Ela", 116, "#8A6BB8"), ("Can", 120, "#F29E4C"), ("Mina", 109, "#15936b"), ("Efe", 124, "#4A90C8")]
    for i, (t, v, r) in enumerate(veri):
        y = 210 + i * 145
        s.ekle(yazi(270, y + 83, t, 50, anchor="end", kalin=True))
        s.ekle(rect(x0, y + 20, (v - 100) * 36, 90, r, sw=3))
        s.ekle(yazi(x0 + (v - 100) * 36 + 20, y + 82, str(v), 46, anchor="start", kalin=True, renk=r))
    s.ekle(yazi(800, 930, "Sayılar santimetre (cm) olarak boyu gösteriyor.", 44, kalin=True, renk=P["koyu_gri"]))
    kaydet(s, "P33")

def sac(cx, cy, r, renk):
    """Saç rengi simgesi: yuvarlak baş + renkli saç."""
    return (circle(cx, cy + r * 0.15, r * 0.85, "#F1C6A0", sw=3)
            + path(f"M{f(cx-r*0.9)},{f(cy+r*0.1)} Q{f(cx-r*0.9)},{f(cy-r*0.95)} {f(cx)},{f(cy-r*0.95)} Q{f(cx+r*0.9)},{f(cy-r*0.95)} {f(cx+r*0.9)},{f(cy+r*0.1)} Q{f(cx+r*0.4)},{f(cy-r*0.45)} {f(cx)},{f(cy-r*0.4)} Q{f(cx-r*0.4)},{f(cy-r*0.45)} {f(cx-r*0.9)},{f(cy+r*0.1)} Z", renk, sw=3)
            + circle(cx - r * 0.3, cy + r * 0.15, r * 0.09, KOYU, sw=0) + circle(cx + r * 0.3, cy + r * 0.15, r * 0.09, KOYU, sw=0)
            + path(f"M{f(cx-r*0.25)},{f(cy+r*0.45)} Q{f(cx)},{f(cy+r*0.65)} {f(cx+r*0.25)},{f(cy+r*0.45)}", "none", sw=3))

def P34():
    """Resimli grafik: sınıfın saç renkleri."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    baslik(s, 800, 100, "SINIFIMIZIN SAÇ RENKLERİ")
    veri = [("Siyah", 8, "#2B2B2B"), ("Kahverengi", 7, "#7A4A24"), ("Sarı", 3, "#E8C15A"), ("Kızıl", 2, "#C8582B")]
    for i, (t, n, r) in enumerate(veri):
        y = 230 + i * 160
        s.ekle(rect(60, y - 68, 1480, 136, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2))
        s.ekle(yazi(90, y + 17, t, 48, anchor="start", kalin=True))
        s.ekle(line(420, y - 62, 420, y + 62, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(sac(500 + j * 125, y, 54, r))
    s.ekle(rect(560, 860, 480, 80, "#FFFFFF", rx=14, sw=3), sac(625, 900, 34, "#7A4A24"), yazi(680, 916, "= 1 öğrenci", 46, anchor="start", kalin=True))
    kaydet(s, "P34")

def P35():
    """Kerem ve Ayşe'nin 'Severim' kartları."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("kerem_on_duz", 150, 890, boy=420), etiket(150, 410, "kerem"))
    s.ekle(kisi("ayse_on_duz", 1450, 890, boy=420), etiket(1450, 410, "ayse"))
    for i, (k, sat, iks) in enumerate([("kerem", ["Futbol", "Elma", "Kedi"], ["futbol_topu", "elma", "kedi"]),
                                       ("ayse", ["Şarkı", "Elma", "Köpek"], ["gitar", "elma", "kopek"])]):
        x = 300 + i * 520
        s.ekle(kagit(x, 60, 480, 600, "#FFFFFF"))
        s.ekle(rect(x, 60, 480, 90, RENK[k], rx=10, sw=3), yazi(x + 240, 122, f"{AD[k].upper()} SEVER", 48, kalin=True, renk="#FFFFFF"))
        for j, (t, ik) in enumerate(zip(sat, iks)):
            y = 230 + j * 150
            s.ekle(ikon(ik, x + 100, y, 110), yazi(x + 190, y + 18, t, 54, anchor="start", kalin=True))
    kaydet(s, "P35")

def P36():
    """Ece'nin büyürken giydiği ayakkabılar (1, 4, 7 yaş)."""
    s = Sahne(1600, 900)
    duvar(s, "#F6EEDD", "#C9A97A", zy=760)
    baslik(s, 800, 90, "ECE'NİN AYAKKABILARI", 56, renk="#8A5A35")
    s.ekle(rect(60, 520, 1320, 26, P["kahve"], sw=3))
    for i, (yas, no_, w) in enumerate([(1, 18, 150), (4, 25, 215), (7, 30, 270)]):
        x = 260 + i * 440
        s.ekle(parca("ayakkabi_cift_kirmizi", x, 518, genislik=w))
        s.ekle(rect(x - 160, 580, 320, 150, "#FFFFFF", rx=14, sw=3), yazi(x, 640, f"{yas} yaşında", 46, kalin=True), yazi(x, 705, f"{no_} numara", 46, kalin=True, renk="#C0392B"))
    s.ekle(kisi("ece_yan_duz", 1470, 890, boy=400, ayna=True), etiket(1470, 440, "ece"))
    kaydet(s, "P36")

def P37():
    """Yusuf'un uçurtması ağaca takıldı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_park"))
    s.ekle(parca("sonbahar_agaci", 1150, 880, yukseklik=820))
    s.ekle(f'<g transform="rotate(-20 1120 260)">' + parca("ucurtma", 1120, 260, yukseklik=220, capa="merkez") + '</g>')
    s.ekle(path("M1150,350 Q1000,500 760,600", "none", sw=3))
    s.ekle(kisi("yusuf_on_uzgun", 700, 880, boy=430), etiket(700, 380, "yusuf"))
    s.ekle(kisi("kerem_yan_yuruyen", 250, 880, boy=420), etiket(250, 400, "kerem"))
    kaydet(s, "P37")

def P38():
    """Haftanın yıldızı panosu: Ayşe."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(20, 20, 1120, 700))
    s.ekle(yildiz(110, 145, 62), yildiz(1050, 145, 62))
    s.ekle(yazi(580, 165, "HAFTANIN YILDIZI: AYŞE", 50, kalin=True, renk="#FFFFFF"))
    k, hh = kart(80, 250, 1000, "AYŞE BU HAFTA", ["İpi durmadan 30 kez atladı.", "Arkadaşlarına bir şarkı öğretti.", "Resmini sınıf panosuna astı."], renk="#5E9E52", fs=48, bfs=48)
    s.ekle(k)
    s.ekle(kisi("ayse_on_mutlu", 1350, 890, boy=440), etiket(1350, 380, "ayse"), parca("ip_atlama", 1200, 880, yukseklik=150))
    kaydet(s, "P38")

def P39():
    """Yusuf oyuncak bebekle oynuyor; Kerem ve Ece konuşuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    s.ekle(kisi("yusuf_yan_oturan", 780, 880, boy=420), parca("bebek_oyuncak", 900, 720, yukseklik=150), etiket(760, 420, "yusuf"))
    s.ekle(kisi("kerem_yan_duz", 250, 880, boy=430), etiket(250, 400, "kerem"))
    s.ekle(kisi("ece_yan_duz", 1350, 880, boy=430, ayna=True), etiket(1350, 400, "ece"))
    s.ekle(balon(310, 150, "Erkekler bebekle\noynamaz!", 260, 395, fs=48))
    s.ekle(balon(1270, 150, "Herkes sevdiği\noyuncakla oynar.", 1340, 395, fs=48))
    kaydet(s, "P39")

def P40():
    """Resimli grafik: sevdiğimiz hayvanlar (hayvan resmi = 1 öğrenci)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F4F7FC", rx=20, sw=4))
    baslik(s, 800, 100, "EN SEVDİĞİMİZ HAYVAN", 56, renk="#1F4E8C")
    veri = [("Kedi", 7, "kedi"), ("Köpek", 6, "kopek"), ("Balık", 4, "balik_turuncu"), ("Kuş", 3, "serce")]
    for i, (t, n, ik) in enumerate(veri):
        y = 230 + i * 160
        s.ekle(rect(60, y - 68, 1480, 136, "#FFFFFF" if i % 2 else "#E2ECF8", rx=12, sw=2))
        s.ekle(yazi(90, y + 17, t, 48, anchor="start", kalin=True))
        s.ekle(line(330, y - 62, 330, y + 62, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(ikon(ik, 420 + j * 150, y, 85 if ik.startswith("balik") else 110))
    s.ekle(rect(500, 860, 600, 80, "#FFFFFF", rx=14, sw=3), yazi(800, 916, "Her resim = 1 öğrenci", 46, kalin=True))
    kaydet(s, "P40")


if __name__ == "__main__":
    adlar = sys.argv[1:] or sorted(k for k in globals() if re.match(r"^P\d\d$", k))
    for a in adlar: globals()[a]()
