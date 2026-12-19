"""HB.1.1.1 pilot (19.12.2026) · yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod).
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
KOD = "HB.1.1.1"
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

def kaydet(s, kod):
    yol = os.path.join(OUT, f"{KOD}_{kod}")
    os.environ["VK_SVG"] = "0"
    s.kaydet(yol)
    print("✓", kod)


# ================================================================ TEST GÖRSELLERİ
def P01():
    """Öğretmen kendini tanıtıyor: tahtada karşılama yazısı, balonda adı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(tahta(330, 70, 760, 200, ["1-A SINIFINA", "HOŞ GELDİNİZ!"], fs=56))
    s.ekle(kisi("ogrt_k_yan_gosteren", 330, 880))
    s.ekle(balon(690, 395, "Merhaba çocuklar!\nBenim adım Selin.\nSizin öğretmeninizim.", 400, 360, fs=42))
    for i, (a, x) in enumerate([("ece", 900), ("kerem", 1170), ("ayse", 1440)]):
        s.ekle(kisi(f"{a}_yan_oturan", x, 880, ayna=True))
    kaydet(s, "P01")

def P02():
    """Bahçede tanışma: Ece adını söyleyip soruyor, Ayşe'nin balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("kerem_yan_kosan", 1250, 640, boy=230), kisi("yusuf_yan_kosan", 1430, 640, boy=230, ayna=True),
           ikon("futbol_topu", 1340, 610, 50))
    s.ekle(kisi("ece_on_el_sallayan", 520, 880), kisi("ayse_yan_duz", 900, 880, ayna=True))
    s.ekle(balon(420, 190, "Merhaba!\nBenim adım Ece.\nSenin adın ne?", 520, 430, fs=46))
    s.ekle(soru_balonu(980, 280, 900, 440))
    kaydet(s, "P02")

def P03():
    """Sıralardaki ad kartları ve sıra numaraları."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(rect(0, 560, 1600, 340, "#000000", sw=0, extra='fill-opacity="0.06"'))
    adlar = ["AYŞE", "KEREM", "YUSUF", "ECE"]
    for i, a in enumerate(adlar):
        x = 110 + i * 320
        s.ekle(masa_on(x, 600, 270, bacak=230))
        s.ekle(rect(x + 105, 660, 60, 60, "#FFFFFF", rx=30, sw=3), yazi(x + 135, 704, str(i + 1), 44, kalin=True))
        # üçgen ad kartı
        s.ekle(poly([(x + 40, 600), (x + 230, 600), (x + 215, 520), (x + 55, 520)], "#FFF3C4", sw=3),
               yazi(x + 135, 577, a, 42, kalin=True, renk="#1F4E8C"))
    s.ekle(kisi("kerem_on_gosteren", 1500, 890, boy=380))
    s.ekle(balon(1220, 150, "Benim sıram\nhangisi?", 1440, 480, fs=46))
    kaydet(s, "P03")

def P04():
    """Kerem'in 'Beni tanıyın' kartı panoda."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(560, 40, 820, 600))
    k, hh = kart(620, 90, 700, "BENİ TANIYIN", [("Adım:", "Kerem"), ("Yaşım:", "7"), ("Sevdiğim renk:", "mavi"),
                                               ("Sevdiğim oyun:", "futbol"), ("Sevdiğim hayvan:", "köpek")], fs=42)
    s.ekle(k, raptiye(640, 108), raptiye(1300, 108))
    s.ekle(rect(1205, 318, 56, 50, P["mavi"], rx=8, sw=3), ikon("futbol_topu", 1235, 404, 56), ikon("kopek", 1235, 466, 60))
    s.ekle(kisi("kerem_on_gosteren", 330, 890, boy=470, ayna=True))
    s.ekle(kisi("ayse_yan_oturan", 1480, 890, boy=380, ayna=True))
    kaydet(s, "P04")

def P05():
    """İki tanıtım kartı yan yana (Ayşe ve Yusuf)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(40, 30, 1520, 450))
    k1, h1 = kart(90, 80, 680, "AYŞE'NİN KARTI", [("Yaşım:", "7"), ("Sevdiğim renk:", "yeşil"), ("Sevdiğim yemek:", "makarna"), ("Sevdiğim oyun:", "ip atlama")], renk=P["yesil"], fs=42)
    k2, h2 = kart(830, 80, 680, "YUSUF'UN KARTI", [("Yaşım:", "7"), ("Sevdiğim renk:", "kırmızı"), ("Sevdiğim yemek:", "köfte"), ("Sevdiğim oyun:", "saklambaç")], renk=P["kirmizi"], fs=42)
    s.ekle(k1, k2, raptiye(110, 98), raptiye(750, 98), raptiye(850, 98), raptiye(1490, 98))
    s.ekle(kisi("ayse_on_gosteren", 330, 990, boy=470), kisi("yusuf_on_mutlu", 1170, 990, boy=470))
    kaydet(s, "P05")

def P06():
    """Resimli grafik: En sevdiğimiz oyun (anahtar: 1 yüz = 1 öğrenci)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(800, 100, "1-A SINIFI: EN SEVDİĞİMİZ OYUN", 54, kalin=True, renk="#8A6100"))
    veri = [("Top", "top_oyuncak", 5), ("İp atlama", "ip_atlama", 4), ("Uçurtma", "ucurtma", 2), ("Lego", "lego", 3)]
    for i, (t, ik, n) in enumerate(veri):
        y = 230 + i * 165
        s.ekle(rect(60, y - 72, 1480, 144, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2))
        s.ekle(ikon(ik, 130, y, 110), yazi(215, y + 16, t, 46, anchor="start", kalin=True))
        s.ekle(line(500, y - 66, 500, y + 66, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(yuz(590 + j * 150, y, 56))
    s.ekle(rect(560, 880, 480, 76, "#FFFFFF", rx=14, sw=3), yuz(620, 918, 30), yazi(670, 934, "= 1 öğrenci", 42, anchor="start", kalin=True))
    kaydet(s, "P06")

def P07():
    """Tablo: Sevdiğimiz meyveler (✓ seviyor, ✗ sevmiyor)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=20, sw=4))
    s.ekle(yazi(800, 92, "HANGİ MEYVEYİ SEVİYORUZ?", 52, kalin=True, renk="#8A6100"))
    x0, y0, kw, cw, rh = 80, 130, 420, 340, 150
    meyve = [("Elma", "elma"), ("Muz", "muz"), ("Armut", "armut")]
    s.ekle(rect(x0, y0, kw, rh, "#FFE9A8", sw=3), yazi(x0 + kw / 2, y0 + 92, "Ad", 46, kalin=True))
    for j, (t, ik) in enumerate(meyve):
        xx = x0 + kw + j * cw
        s.ekle(rect(xx, y0, cw, rh, "#FFE9A8", sw=3), ikon(ik, xx + 95, y0 + rh / 2, 100), yazi(xx + 230, y0 + 92, t, 44, kalin=True))
    tab = [("Ece", "ece", "vvx"), ("Kerem", "kerem", "vxv"), ("Ayşe", "ayse", "xvv"), ("Yusuf", "yusuf", "vxx")]
    for i, (t, k, h) in enumerate(tab):
        yy = y0 + rh * (i + 1) + 0 * i
        s.ekle(rect(x0, yy, kw, rh, "#F4F6F8", sw=3))
        s.ekle(kirp(f"tb{i}", x0, yy, 150, rh, kisi(f"{k}_on_duz", x0 + 75, yy + 12 + 330, boy=330)))
        s.ekle(yazi(x0 + 170, yy + 92, t, 48, anchor="start", kalin=True, renk=RENK[k]))
        for j, v in enumerate(h):
            xx = x0 + kw + j * cw
            s.ekle(rect(xx, yy, cw, rh, "#FFFFFF", sw=3))
            s.ekle(tik(xx + cw / 2, yy + rh / 2 + 4, 1.3) if v == "v" else carpi(xx + cw / 2, yy + rh / 2, 1.2))
    s.ekle(tik(560, 935, 0.8), yazi(600, 948, "seviyor", 40, anchor="start"), carpi(900, 930, 0.8), yazi(940, 948, "sevmiyor", 40, anchor="start"))
    kaydet(s, "P07")

def P08():
    """Ad oyunu: topun gidiş yolu numaralı oklarla."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    pos = {"ece": (230, 950), "kerem": (1000, 760), "ayse": (620, 760), "yusuf": (1380, 950)}
    boy = {"ece": 400, "kerem": 330, "ayse": 330, "yusuf": 400}
    for k, (x, y) in pos.items():
        s.ekle(kisi(f"{k}_on_duz", x, y, boy=boy[k]))
    for k, (x, y) in pos.items():
        s.ekle(ad(x, y - boy[k] - 70, {"ece": "Ece", "kerem": "Kerem", "ayse": "Ayşe", "yusuf": "Yusuf"}[k], RENK[k], fs=40))
    s.ekle(ikon("futbol_topu", 330, 770, 70))
    yol = [("ece", "yusuf"), ("yusuf", "kerem"), ("kerem", "ayse")]
    hed = {"ece": (310, 720), "yusuf": (1300, 720), "kerem": (680, 580), "ayse": (950, 580)}
    for i, (a, b) in enumerate(yol):
        (x1, y1), (x2, y2) = hed[a], hed[b]
        if a == "ece": x1, y1, x2, y2 = 370, 790, 1290, 800
        if a == "yusuf": x1, y1, x2, y2 = 1300, 720, 1080, 600
        if a == "kerem": x1, y1, x2, y2 = 930, 520, 690, 520
        s.ekle(ok(x1, y1, x2, y2, renk="#C0392B", k=9, uc=36, kesik=True))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        s.ekle(no(mx, my - (0 if a != "ece" else 0), i + 1, r=36))
    s.ekle(rect(470, 870, 660, 100, "#FFFFFF", rx=18, sw=3), yazi(800, 935, "Topu alan adını söyler.", 44, kalin=True))
    kaydet(s, "P08")


def P09():
    """Üç kare: Yusuf yalnız, Kerem yanına geliyor, birlikte oynuyorlar."""
    s = Sahne(1600, 640)
    pw, ph = 500, 560
    for i in range(3):
        x = 25 + i * (pw + 25)
        if i == 0:
            ic = [kisi("ayse_yan_kosan", 310, 520, boy=200), kisi("ece_yan_kosan", 440, 520, boy=200), ikon("top_oyuncak", 375, 500, 40),
                  kisi("yusuf_on_uzgun", 150, 545, boy=330)]
        elif i == 1:
            ic = [kisi("yusuf_on_duz", 120, 545, boy=330), kisi("kerem_yan_yuruyen", 380, 545, boy=330, ayna=True),
                  balon(300, 110, "Merhaba!\nBen Kerem.\nOynayalım mı?", 330, 215, fs=38, W=pw)]
        else:
            ic = [kisi("yusuf_on_mutlu", 140, 545, boy=330), kisi("kerem_on_mutlu", 370, 545, boy=330),
                  ikon("futbol_topu", 255, 510, 60), balon(250, 85, "Çok sevindim!", 160, 200, fs=38, W=pw)]
        panel(s, x, 30, pw, ph, ic, ap="ap_okul_bahce", numara=i + 1)
    kaydet(s, "P09")

def P10():
    """Sınıfta öğretmen konuşuyor; bir çocuk arkadaşıyla konuşuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 880))
    s.ekle(balon(330, 120, "Şimdi beni\ndinleyin.", 170, 290, fs=46))
    xs = [("ece", 620, True), ("ayse", 880, True), ("kerem", 1160, False), ("yusuf", 1440, True)]
    for k, x, ay in xs:
        s.ekle(kisi(f"{k}_yan_oturan", x, 860, ayna=ay))
        s.ekle(ad(x, 400, {"ece": "Ece", "kerem": "Kerem", "ayse": "Ayşe", "yusuf": "Yusuf"}[k], RENK[k], fs=38))
    s.ekle(balon(1330, 230, "Teneffüste\nne oynayalım?", 1250, 500, fs=40))
    kaydet(s, "P10")

def P11():
    """Okul kapısı: anne, Ece ve öğretmen."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("anne_yan_el_tutan", 330, 880), kisi("ece_yan_duz", 540, 880))
    s.ekle(kisi("ogrt_k_yan_duz", 1150, 880, ayna=True))
    s.ekle(balon(1200, 160, "Hoş geldin Ece!\nBen öğretmenin Selin.", 1150, 300, fs=44))
    s.ekle(soru_balonu(620, 330, 560, 450))
    s.ekle(ikon("okul_cantasi", 820, 800, 150))
    kaydet(s, "P11")

def P12():
    """Bir okul günü: sabah, öğle yemeği, okul çıkışı."""
    s = Sahne(1600, 660)
    pw, ph = 500, 560
    for i in range(3):
        x = 25 + i * (pw + 25)
        if i == 0:
            ic = [kisi("kerem_yan_yuruyen", 150, 540, boy=310), kisi("ogrt_k_yan_duz", 380, 540, boy=420, ayna=True),
                  circle(250, 70, 40, "#F7C948", sw=3)]
            ap = "ap_okul_bahce"; t = "Sabah okula geliş"
        elif i == 1:
            ic = [masa_on(220, 380, 260, bacak=170), kisi("ogrt_k_yan_oturan", 330, 545, boy=420),
                  ellipse(400, 372, 55, 14, "#FFFFFF", sw=3), circle(400, 360, 14, P["turuncu"], sw=2),
                  kisi("kerem_yan_duz", 90, 545, boy=310)]
            ap = "ap_sinif"; t = "Öğle yemeği"
        else:
            ic = [kisi("ogrt_k_yan_duz", 120, 540, boy=420), kisi("kerem_yan_yuruyen", 360, 540, boy=310),
                  circle(430, 90, 40, "#F29E4C", sw=3)]
            ap = "ap_okul_bahce"; t = "Okul çıkışı"
        panel(s, x, 25, pw, ph, ic, ap=ap, numara=i + 1, alt_yazi=t)
    kaydet(s, "P12")

def P13():
    """Yoklama: tahtadaki liste ve boş sandalye."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    tx, ty, tw, th = 300, 50, 560, 380
    s.ekle(rect(tx - 12, ty - 12, tw + 24, th + 24, P["kahve"], rx=8) + rect(tx, ty, tw, th, "#2F5D46", rx=4))
    s.ekle(yazi(tx + tw / 2, ty + 70, "YOKLAMA", 50, kalin=True, renk="#FFFFFF"))
    for i, a in enumerate(["1. Ayşe", "2. Ece", "3. Kerem", "4. Yusuf"]):
        yy = ty + 140 + i * 62
        s.ekle(yazi(tx + 60, yy, a, 44, anchor="start", kalin=True, renk="#FFFFFF"))
        s.ekle(rect(tx + 400, yy - 42, 56, 56, "#2F5D46", rx=6, sw=3, extra='style="stroke:#FFFFFF"'))
        if i < 3: s.ekle(tik(tx + 428, yy - 16, 0.85, renk="#FFFFFF"))
    s.ekle(kisi("ogrt_k_yan_duz", 140, 880))
    for k, x in [("ayse", 760), ("ece", 990), ("kerem", 1220)]:
        s.ekle(kisi(f"{k}_yan_oturan", x, 870, boy=400, ayna=True))
    # boş sandalye
    cx = 1450
    s.ekle(sandalye(cx, 870, renk=P["turuncu"]))
    s.ekle(balon(1240, 330, "Buradayım!", 1230, 480, fs=44))
    kaydet(s, "P13")

def P14():
    """Oturma planı (yukarıdan): tahta, kapı, pencere."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(170, 30, 1260, 940))
    x0, y0, w0, h0 = 230, 90, 1140, 820
    s.ekle(kagit(x0, y0, w0, h0))
    s.ekle(yazi(800, y0 + 70, "SINIFIMIZIN OTURMA PLANI", 48, kalin=True, renk="#8A6100"))
    s.ekle(rect(470, y0 + 105, 660, 62, "#2F5D46", rx=6, sw=3), yazi(800, y0 + 150, "TAHTA", 40, kalin=True, renk="#FFFFFF"))
    s.ekle(rect(x0 + w0 - 70, y0 + 230, 44, 470, P["acik_mavi"], sw=3))
    s.ekle(f'<text x="{x0+w0-62}" y="{y0+465}" font-family="{FONT}" font-size="38" font-weight="bold" fill="#1F4E8C" text-anchor="middle" transform="rotate(90 {x0+w0-62} {y0+465})">PENCERE</text>')
    s.ekle(rect(x0 + 26, y0 + 560, 44, 200, "#C99B6A", sw=3))
    s.ekle(f'<text x="{x0+62}" y="{y0+660}" font-family="{FONT}" font-size="36" font-weight="bold" fill="{KOYU}" text-anchor="middle" transform="rotate(-90 {x0+62} {y0+660})">KAPI</text>')
    plan = [["Ayşe", "", "Ece"], ["Kerem", "Yusuf", ""]]
    for r, sat in enumerate(plan):
        for c, a in enumerate(sat):
            bx, by = x0 + 140 + c * 300, y0 + 290 + r * 250
            s.ekle(rect(bx, by, 250, 130, "#FFF3C4" if a else "#F1F1F1", rx=10, sw=3))
            s.ekle(yazi(bx + 125, by + 82, a or "boş", 46, kalin=bool(a), renk=KOYU if a else P["gri"]))
    kaydet(s, "P14")

def P15():
    """Ece kendini sınıfa tanıtıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ece_on_mutlu", 330, 880, boy=450))
    s.ekle(balon(640, 160, "Merhaba! Benim adım Ece.\nYedi yaşındayım.\nResim yapmayı severim.", 400, 430, fs=44))
    s.ekle(kisi("ogrt_k_yan_oturan", 1500, 880, ayna=True))
    for k, x in [("kerem", 820), ("ayse", 1050), ("yusuf", 1280)]:
        s.ekle(kisi(f"{k}_yan_oturan", x, 880, boy=400, ayna=True))
    kaydet(s, "P15")

def P16():
    """Teneffüste Ayşe, Yusuf'a ne oynamayı sevdiğini soruyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_park"))
    s.ekle(kisi("ayse_yan_duz", 500, 880, boy=450), kisi("yusuf_yan_duz", 950, 880, boy=450, ayna=True))
    s.ekle(balon(420, 190, "Merhaba Yusuf!\nNe oynamayı seversin?", 520, 420, fs=44))
    s.ekle(soru_balonu(1060, 300, 960, 430))
    s.ekle(ikon("ip_atlama", 1350, 820, 120), ikon("top_oyuncak", 1480, 830, 90), ikon("ucurtma", 160, 760, 200))
    kaydet(s, "P16")

def _yaka(x, y, t, renk):
    w = max(150, olc(t, 38, True) + 30)
    return (rect(x - w / 2, y, w, 96, "#FFFFFF", rx=10, sw=3) + rect(x - w / 2, y, w, 34, renk, rx=10, sw=3)
            + rect(x - w / 2 + 1.5, y + 20, w - 3, 14, renk, sw=0) + yazi(x, y + 26, "MERHABA", 22, kalin=True, renk="#FFFFFF")
            + yazi(x, y + 80, t, 38, kalin=True))

def P17():
    """Yaka kartlı dört çocuk."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(tahta(420, 60, 760, 130, ["Yaka kartını tak!"], fs=52))
    sira = [("kerem", "KEREM"), ("yusuf", "YUSUF"), ("ece", "ECE"), ("ayse", "AYŞE")]
    for i, (k, t) in enumerate(sira):
        x = 260 + i * 360
        s.ekle(kisi(f"{k}_on_duz", x, 890, boy=600))
        s.ekle(_yaka(x, 470, t, "#3C6FB0"))
    kaydet(s, "P17")

def P18():
    """Doğum günü panosu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(60, 30, 1480, 700))
    s.ekle(rect(420, 60, 760, 90, "#E9A400", rx=14, sw=3), yazi(800, 122, "DOĞUM GÜNLERİMİZ", 50, kalin=True, renk="#FFFFFF"))
    v = [("Ece", "EKİM", "ece"), ("Kerem", "MART", "kerem"), ("Ayşe", "EKİM", "ayse"), ("Yusuf", "MAYIS", "yusuf")]
    for i, (a, ay, k) in enumerate(v):
        x = 110 + i * 350
        s.ekle(kagit(x, 190, 320, 500))
        s.ekle(ikon("kek", x + 160, 320, 190))
        s.ekle(yazi(x + 160, 490, a, 50, kalin=True, renk=RENK[k]))
        s.ekle(rect(x + 40, 540, 240, 90, "#FFF3C4", rx=12, sw=3), yazi(x + 160, 602, ay, 48, kalin=True))
        s.ekle(raptiye(x + 160, 205))
    s.ekle(parca("balonlar", 110, 990, yukseklik=330))
    s.ekle(kisi("ogrt_k_yan_duz", 1460, 1000, boy=520, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 760, 1000, boy=330, ayna=True), kisi("ayse_yan_duz", 900, 1000, boy=330, ayna=True))
    kaydet(s, "P18")

def P19():
    """Tanışma çarkı: ok bir soruda durdu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    cx, cy, R = 560, 470, 400
    dil = [("Adın ne?", "#FFD54A"), ("Kaç\nyaşındasın?", "#9CCB78"), ("Sevdiğin\nrenk?", "#BFDCEF"), ("Sevdiğin\nhayvan?", "#F9B4C4")]
    for i, (t, r) in enumerate(dil):
        a0, a1 = math.radians(-90 + i * 90), math.radians(-90 + (i + 1) * 90)
        p0 = (cx + R * math.cos(a0), cy + R * math.sin(a0)); p1 = (cx + R * math.cos(a1), cy + R * math.sin(a1))
        s.ekle(path(f"M{cx},{cy} L{f(p0[0])},{f(p0[1])} A{R},{R} 0 0 1 {f(p1[0])},{f(p1[1])} Z", r))
        am = (a0 + a1) / 2; tx, ty = cx + R * 0.6 * math.cos(am), cy + R * 0.6 * math.sin(am)
        sat = t.split("\n")
        s.ekle(cok_satir(tx, ty - (len(sat) - 1) * 22 + 14, sat, 40, kalin=True))
    s.ekle(circle(cx, cy, 34, P["kontur"], sw=0))
    # ok: sol-alt dilim (Sevdiğin hayvan?) ortasını gösterir
    am = math.radians(-90 + 3.5 * 90)
    ux, uy = math.cos(am), math.sin(am)
    s.ekle(ok(cx, cy, cx + ux * 150, cy + uy * 150, renk="#C0392B", k=16, uc=46))
    s.ekle(kisi("kerem_on_gosteren", 1200, 990, boy=520, ayna=True))
    s.ekle(kisi("ece_yan_duz", 1460, 990, boy=430, ayna=True))
    kaydet(s, "P19")

def P20():
    """Tanışma çemberi: topu tutan konuşur."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    k, hh = kart(470, 40, 660, "TANIŞMA ÇEMBERİ", ["Topu tutan konuşur.", "Diğerleri dinler."], renk="#8A6BB8", fs=44, sol=False)
    s.ekle(k)
    s.ekle(ellipse(800, 800, 720, 90, "#D9574F", sw=3, extra='fill-opacity="0.35"'))
    s.ekle(kisi("ogrt_k_yan_oturan", 170, 860, ayna=False))
    oturan = [("ece", 470, False), ("kerem", 760, False), ("ayse", 1080, True), ("yusuf", 1390, True)]
    for kk, x, ay in oturan:
        s.ekle(kisi(f"{kk}_yan_oturan", x, 860, boy=400, ayna=ay))
        s.ekle(ad(x, 380, {"ece": "Ece", "kerem": "Kerem", "ayse": "Ayşe", "yusuf": "Yusuf"}[kk], RENK[kk], fs=36))
    s.ekle(ikon("top_oyuncak", 1010, 640, 80))
    kaydet(s, "P20")

def P21():
    """Sınıf kuralları ve bağıran çocuk."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    k, hh = kart(40, 30, 760, "SINIF KURALLARIMIZ", ["1. Selam veririm.", "2. Konuşmak için parmak kaldırırım.", "3. Arkadaşıma adıyla seslenirim."], renk="#15936b", fs=38)
    s.ekle(k)
    s.ekle(kisi("ogrt_k_yan_duz", 950, 880))
    s.ekle(balon(1060, 120, "Kim kendini tanıtmak ister?", 980, 290, fs=40))
    s.ekle(kisi("ayse_on_gosteren", 1240, 880, boy=400), kisi("kerem_on_mutlu", 1460, 880, boy=400))
    s.ekle(ad(1240, 848, "Ayşe", RENK["ayse"], fs=32), ad(1460, 848, "Kerem", RENK["kerem"], fs=32))
    s.ekle(balon(1420, 330, "Ben! Ben!", 1460, 450, fs=44, kalin=True))
    s.ekle(kisi("ece_yan_oturan", 400, 880, boy=400), kisi("yusuf_yan_oturan", 640, 880, boy=400))
    kaydet(s, "P21")

def P22():
    """Ad zinciri oyunu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_park", h=1000))
    sira = [("ece", "Ben Ece."), ("kerem", "Bu Ece,\nben Kerem."), ("ayse", "Bu Ece,\nbu Kerem,\nben Ayşe."), ("yusuf", None)]
    for i, (k, t) in enumerate(sira):
        x = 220 + i * 390
        s.ekle(kisi(f"{k}_on_duz", x, 980, boy=430))
        if t: s.ekle(balon(x, 330 - i * 20 if i < 3 else 300, t, x, 535, fs=42))
        else: s.ekle(soru_balonu(x, 380, x, 535))
    for i in range(3):
        s.ekle(ok(330 + i * 390, 620, 500 + i * 390, 620, renk=P["koyu_gri"], k=8, uc=30))
    kaydet(s, "P22")

def P23():
    """Yemek saatinde Kerem, yalnız oturan Ayşe'yi masasına çağırıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(masa_on(180, 640, 330, bacak=220), kisi("ayse_yan_yemek_yiyen", 120, 880, boy=400))
    s.ekle(masa_on(900, 640, 520, bacak=220))
    s.ekle(kisi("ece_yan_yemek_yiyen", 1450, 880, boy=400, ayna=True))
    s.ekle(sandalye(1010, 880, renk=P["turuncu"], sirt_sag=False))
    s.ekle(ikon("beslenme_cantasi", 1220, 598, 90), ikon("elma", 1320, 612, 56), ikon("sandvic", 400, 610, 60))
    s.ekle(kisi("kerem_on_el_sallayan", 720, 880, boy=430))
    s.ekle(balon(720, 200, "Ayşe, gel!\nBizimle otur!", 700, 430, fs=46))
    kaydet(s, "P23")

def P24():
    """Sınıf fotoğrafı (adlar altta)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EFE6D8", sw=0))
    s.ekle(rect(60, 40, 1480, 920, "#B98E5A", rx=12, sw=4), rect(100, 80, 1400, 700, "#FFFFFF", sw=3))
    ic = []
    sira = [("ayse", 260), ("ece", 490), ("yusuf", 720), ("kerem", 950)]
    for k, x in sira: ic.append(kisi(f"{k}_on_duz", x, 690, boy=430))
    ic.append(kisi("ogrt_k_on_duz", 1270, 690, boy=580))
    s.ekle(arka("ap_okul_bahce", 100, 80, 1400, 700, ic=ic))
    s.ekle(rect(100, 800, 1400, 140, "#FFFFFF", sw=3))
    s.ekle(yazi(800, 845, "1-A SINIFI", 36, kalin=True, renk="#8A6100"))
    for (k, x), a in zip(sira + [("ogrt", 1270)], ["Ayşe", "Ece", "Yusuf", "Kerem", "Selin Öğretmen"]):
        s.ekle(yazi(x, 910, a, 38 if k != "ogrt" else 34, kalin=True, renk=RENK.get(k, RENK["ogrt"])))
    kaydet(s, "P24")

def P25():
    """Bahçede bulunan eşyalar ve ad etiketleri."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    # bank
    s.ekle(rect(560, 650, 520, 30, P["kahve"], rx=6, sw=3), rect(590, 680, 24, 170, P["kahve"], sw=3), rect(1030, 680, 24, 170, P["kahve"], sw=3))
    s.ekle(ikon("su_matarasi", 700, 540, 200))
    s.ekle(rect(645, 520, 110, 52, "#FFFFFF", rx=8, sw=3), yazi(700, 558, "AYŞE", 32, kalin=True))
    s.ekle(ikon("okul_cantasi", 940, 540, 200))
    s.ekle(rect(870, 600, 140, 52, "#FFFFFF", rx=8, sw=3), yazi(940, 638, "ECE", 34, kalin=True))
    s.ekle(kisi("kerem_yan_egilmis", 360, 880, boy=430))
    s.ekle(balon(300, 220, "Bu matara\nkimin?", 380, 470, fs=46))
    s.ekle(kisi("ayse_yan_kosan", 1300, 880, boy=380, ayna=True), kisi("yusuf_on_duz", 1500, 880, boy=400))
    kaydet(s, "P25")

def P26():
    """Ece'nin ilk okul günü: karışık dört kare."""
    s = Sahne(1600, 1180)
    pw, ph = 760, 540
    poz = [(27, 27), (813, 27), (27, 613), (813, 613)]
    karelr = [
        ("ap_sinif", [masa_on(330, 330, 300, bacak=200), kisi("ece_yan_oturan", 300, 530, boy=330),
                      poly([(380, 330), (560, 330), (545, 270), (395, 270)], "#FFF3C4", sw=3), yazi(470, 316, "ECE", 40, kalin=True, renk="#1F4E8C")]),
        ("ap_okul_bahce", [kisi("anne_yan_el_tutan", 240, 530, boy=460), kisi("ece_yan_duz", 400, 530, boy=330), ikon("okul_cantasi", 600, 470, 110)]),
        ("ap_sinif", [kapi(80, 120, 170, 420), kisi("ece_yan_duz", 330, 530, boy=330), kisi("ogrt_k_yan_duz", 560, 530, boy=460, ayna=True),
                      balon(300, 90, "Günaydın\nöğretmenim!", 330, 220, fs=38, W=pw)]),
        ("ap_okul_bahce", [kisi("ece_yan_kosan", 220, 530, boy=320), kisi("ayse_yan_kosan", 480, 530, boy=320), ikon("top_oyuncak", 640, 490, 70)]),
    ]
    for i, ((x, y), (ap, ic)) in enumerate(zip(poz, karelr)):
        panel(s, x, y, pw, ph, ic, ap=ap, numara=i + 1)
    kaydet(s, "P26")

def P27():
    """Üç tanışma resmi."""
    s = Sahne(1600, 640)
    pw, ph = 500, 580
    kareler = [
        [kisi("yusuf_on_el_sallayan", 150, 560, boy=320), kisi("kerem_arka", 360, 560, boy=320),
         balon(240, 140, "Merhaba!", 165, 225, fs=40, W=pw)],
        [kisi("ece_yan_duz", 150, 560, boy=320), kisi("ayse_yan_duz", 350, 560, boy=320, ayna=True),
         balon(150, 115, "Ben Ece.", 150, 235, fs=38, W=pw), balon(370, 195, "Ben de Ayşe!", 350, 250, fs=34, W=pw)],
        [kisi("yusuf_on_uzgun", 120, 560, boy=320), kisi("ayse_yan_kosan", 360, 560, boy=300),
         balon(330, 140, "Seninle\noynamam!", 380, 270, fs=38, W=pw)],
    ]
    for i, ic in enumerate(kareler):
        panel(s, 25 + i * 525, 30, pw, ph, ic, ap="ap_park", numara=i + 1, kx=0.3 + 0.2 * i)
    kaydet(s, "P27")

def P28():
    """Yusuf konuşuyor; Ece'nin üç farklı davranışı."""
    s = Sahne(1600, 640)
    pw, ph = 500, 580
    kareler = [
        [kisi("yusuf_yan_duz", 120, 560, boy=320), kisi("ece_yan_yukari", 360, 560, boy=320), ikon("ucurtma", 450, 140, 120),
         balon(170, 110, "Benim bir\nkedim var.", 130, 240, fs=36, W=pw)],
        [kisi("yusuf_yan_duz", 120, 560, boy=320), kisi("ece_yan_duz", 360, 560, boy=320, ayna=True),
         balon(170, 110, "Benim bir\nkedim var.", 130, 240, fs=36, W=pw), balon(395, 188, "Ben de ip\natlarım!", 370, 250, fs=32, W=pw)],
        [kisi("yusuf_yan_duz", 120, 560, boy=320), kisi("ece_yan_duz", 360, 560, boy=320, ayna=True),
         balon(170, 110, "Benim bir\nkedim var.", 130, 240, fs=36, W=pw)],
    ]
    for i, ic in enumerate(kareler):
        panel(s, 25 + i * 525, 30, pw, ph, ic, ap="ap_okul_bahce", numara=i + 1, kx=0.2 + 0.3 * i)
    kaydet(s, "P28")

def P29():
    """Kerem'in doldurduğu 'Arkadaşını bul' oyun kartı."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    x0, y0, w0, h0 = 90, 40, 1060, 920
    s.ekle(kagit(x0, y0, w0, h0, "#FFFDF4"))
    s.ekle(rect(x0, y0, w0, 110, "#E9A400", rx=10, sw=3), yazi(x0 + w0 / 2, y0 + 75, "ARKADAŞINI BUL!", 54, kalin=True, renk="#FFFFFF"))
    hucre = [("Kedisi var.", "kedi", "Ayşe"), ("Futbol oynar.", "futbol_topu", "Yusuf"),
             ("Kardeşi var.", "bebek_oyuncak", "Ece"), ("Resim yapar.", "boya_paleti", "Ece")]
    for i, (t, ik, a) in enumerate(hucre):
        cx, cy = x0 + 40 + (i % 2) * 500, y0 + 150 + (i // 2) * 380
        s.ekle(rect(cx, cy, 480, 350, "#FFFFFF", rx=14, sw=3))
        s.ekle(ikon(ik, cx + 95, cy + 120, 140), yazi(cx + 180, cy + 132, t, 37, anchor="start", kalin=True))
        s.ekle(line(cx + 40, cy + 290, cx + 440, cy + 290, sw=3, color=P["gri"]))
        s.ekle(yazi(cx + 240, cy + 275, a, 58, kalin=True, renk="#1F4E8C", extra='font-style="italic"'))
    s.ekle(kisi("kerem_on_mutlu", 1380, 990, boy=600))
    kaydet(s, "P29")

def P30():
    """Ece sınıfa giriyor; içeride öğretmen ve üç arkadaşı var."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kapi(1330, 230, 250, 650))
    s.ekle(kisi("ece_on_el_sallayan", 1420, 880, boy=420))
    s.ekle(balon(1290, 130, "Günaydın!", 1400, 440, fs=46))
    s.ekle(kisi("ogrt_k_yan_duz", 170, 880))
    for k, x in [("kerem", 520), ("ayse", 800), ("yusuf", 1080)]:
        s.ekle(kisi(f"{k}_yan_oturan", x, 870, boy=400, ayna=True))
    kaydet(s, "P30")

def P31():
    """Yusuf öğretmenine kaba sesleniyor; kalemi yerde."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_oturan", 330, 880))
    s.ekle(kisi("yusuf_yan_oturan", 1050, 880, boy=420, ayna=True))
    s.ekle(balon(1080, 250, "Hey, sen!\nKalemim düştü.", 1020, 450, fs=46))
    s.ekle(ikon("kalem", 840, 850, 70), kisi("ece_yan_oturan", 1380, 880, boy=400, ayna=True))
    kaydet(s, "P31")

def P32():
    """'Bil bakalım ben kimim?' kartı ve sevdiği eşyalarla dört çocuk."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    k, hh = kart(400, 20, 800, "BİL BAKALIM BEN KİMİM?", ["Kazağım kırmızı.", "Uçurtma uçurmayı severim."], renk="#8A6BB8", fs=44, sol=False)
    s.ekle(k)
    v = [("ece", "Ece", "boya_paleti"), ("kerem", "Kerem", "futbol_topu"), ("ayse", "Ayşe", "kitap_acik"), ("yusuf", "Yusuf", "ucurtma")]
    for i, (kk, a, ik) in enumerate(v):
        x = 170 + i * 390
        s.ekle(kisi(f"{kk}_on_duz", x, 900, boy=470), ikon(ik, x + 150, 820, 140 if ik != "ucurtma" else 200))
        s.ekle(ad(x + 60, 920, a, RENK[kk], fs=38))
    kaydet(s, "P32")


# ================================================================ OYSS GÖRSELLERİ
def P33():
    """Yusuf'un 'Kendimi tanıtıyorum' kartı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    k, hh = kart(430, 60, 760, "KENDİMİ TANITIYORUM", [("Adım:", "Yusuf"), ("Yaşım:", "7"), ("Sevdiğim oyun:", "saklambaç"), ("Sevdiğim hayvan:", "kedi"), ("Sevdiğim yemek:", "köfte")], renk=P["kirmizi"], fs=44)
    s.ekle(k, ikon("kedi", 1110, 60 + 75 + 26 + 3.5 * 66, 70))
    s.ekle(kisi("yusuf_on_gosteren", 220, 880, boy=470, ayna=True))
    s.ekle(kisi("ece_yan_oturan", 1350, 880, boy=400, ayna=True))
    kaydet(s, "P33")

def P34():
    """Yeni öğrenci kapıda; öğretmen onu tanıtıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kapi(40, 230, 250, 650))
    s.ekle(kisi("ayse_on_uzgun", 380, 880, boy=420), kisi("ogrt_k_yan_gosteren", 590, 880, boy=600, ayna=True))
    s.ekle(balon(760, 140, "Bu Ayşe.\nBugün aramıza katıldı.", 640, 300, fs=44))
    for k, x in [("ece", 980), ("kerem", 1210), ("yusuf", 1440)]:
        s.ekle(kisi(f"{k}_yan_oturan", x, 880, boy=400, ayna=True))
    kaydet(s, "P34")

def P35():
    """Ece kendini tanıtırken Kerem sözünü kesiyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ece_on_duz", 420, 880, boy=440), kisi("kerem_on_mutlu", 820, 880, boy=440))
    s.ekle(balon(330, 200, "Benim adım Ece.\nBen...", 410, 430, fs=44))
    s.ekle(balon(880, 300, "Ben de Kerem!\nFutbolu severim!", 830, 430, fs=44, kalin=True))
    s.ekle(kisi("ogrt_k_yan_oturan", 1420, 880, ayna=True))
    kaydet(s, "P35")

def P36():
    """Resimli grafik: Sevdiğimiz renk."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFDF4", rx=20, sw=4))
    s.ekle(yazi(800, 100, "1-A SINIFI: SEVDİĞİMİZ RENK", 54, kalin=True, renk="#8A6100"))
    veri = [("Kırmızı", "#D9574F", 3), ("Mavi", "#4A7FC1", 5), ("Sarı", "#F7C948", 2), ("Yeşil", "#6BAA5A", 4)]
    for i, (t, r, n) in enumerate(veri):
        y = 230 + i * 165
        s.ekle(rect(60, y - 72, 1480, 144, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2))
        s.ekle(rect(90, y - 45, 90, 90, r, rx=12, sw=3), yazi(205, y + 16, t, 46, anchor="start", kalin=True))
        s.ekle(line(500, y - 66, 500, y + 66, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(yuz(590 + j * 150, y, 56))
    s.ekle(rect(560, 880, 480, 76, "#FFFFFF", rx=14, sw=3), yuz(620, 918, 30), yazi(670, 934, "= 1 öğrenci", 42, anchor="start", kalin=True))
    kaydet(s, "P36")

def P37():
    """Öğretmen kendini tahtada tanıtıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(470, 30, 1090, 500))
    s.ekle(kagit(510, 70, 1010, 420))
    s.ekle(yazi(1015, 140, "SELİN ÖĞRETMENİ TANIYALIM", 48, kalin=True, renk="#7A6FB0"))
    v = [("kitap_acik", "Kitap okumayı severim."), ("bisiklet", "Bisiklet sürerim."), ("kedi", "Kedimin adı Pamuk.")]
    for i, (ik, t) in enumerate(v):
        y = 230 + i * 100
        s.ekle(ikon(ik, 610, y, 84), yazi(690, y + 16, t, 44, anchor="start"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 230, 880, boy=620))
    for k, x in [("kerem", 760), ("ayse", 1040), ("yusuf", 1320)]:
        s.ekle(kisi(f"{k}_yan_oturan", x, 890, boy=360, ayna=True))
    kaydet(s, "P37")

def P38():
    """İki kare: sabah okula geliş ve okul çıkışı (balonsuz)."""
    s = Sahne(1600, 700)
    pw, ph = 760, 560
    k1 = [kisi("ayse_yan_yuruyen", 250, 540, boy=330), kisi("ogrt_e_yan_duz", 540, 540, boy=460, ayna=True), circle(110, 140, 46, "#F7C948", sw=3)]
    k2 = [kisi("ogrt_e_on_duz", 220, 540, boy=460), kisi("ayse_yan_yuruyen", 520, 540, boy=330), circle(660, 120, 46, "#F29E4C", sw=3)]
    panel(s, 27, 20, pw, ph, k1, ap="ap_okul_bahce", numara=1, alt_yazi="Sabah okula gelince", kx=0.2)
    panel(s, 813, 20, pw, ph, k2, ap="ap_okul_bahce", numara=2, alt_yazi="Okuldan çıkarken", kx=0.8)
    kaydet(s, "P38")

def P39():
    """Bahçede ad oyunu: kural kartı, top Ece'de."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_park"))
    k, hh = kart(420, 30, 760, "OYUNUN KURALI", ["Topu atmadan önce", "arkadaşının adını söyle!"], renk="#E07A3F", fs=44, sol=False)
    s.ekle(k)
    s.ekle(kisi("ece_yan_duz", 300, 880, boy=420), ikon("top_oyuncak", 395, 620, 80))
    s.ekle(kisi("yusuf_yan_duz", 1300, 880, boy=420, ayna=True))
    s.ekle(kisi("kerem_on_duz", 700, 760, boy=330), kisi("ayse_on_duz", 960, 760, boy=330))
    for x, y, a, kk in [(300, 400, "Ece", "ece"), (700, 365, "Kerem", "kerem"), (960, 365, "Ayşe", "ayse"), (1300, 400, "Yusuf", "yusuf")]:
        s.ekle(ad(x, y, a, RENK[kk], fs=36))
    x1, y1, cx_, cy_, x2, y2 = 440, 650, 830, 960, 1220, 700
    s.ekle(f'<path d="M{x1},{y1} Q{cx_},{cy_} {x2},{y2}" fill="none" stroke="#C0392B" stroke-width="8" stroke-dasharray="18 12" stroke-linecap="round"/>')
    a = math.atan2(y2 - cy_, x2 - cx_); u = 36
    s.ekle(poly([(x2 + 10 * math.cos(a), y2 + 10 * math.sin(a)), (x2 - u * math.cos(a) + u * 0.6 * math.sin(a), y2 - u * math.sin(a) - u * 0.6 * math.cos(a)),
                 (x2 - u * math.cos(a) - u * 0.6 * math.sin(a), y2 - u * math.sin(a) + u * 0.6 * math.cos(a))], "#C0392B", sw=0))
    kaydet(s, "P39")

def P40():
    """Kerem'in Ayşe ile yaptığı tanışma söyleşisi (tablo)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=20, sw=4))
    s.ekle(yazi(620, 95, "ARKADAŞIMI TANIYORUM", 52, kalin=True, renk="#8A6100"))
    x0, y0, c1, c2, rh = 60, 140, 560, 520, 130
    s.ekle(rect(x0, y0, c1, rh, "#4A90C8", sw=3), yazi(x0 + c1 / 2, y0 + 82, "Kerem'in sorusu", 42, kalin=True, renk="#FFFFFF"))
    s.ekle(rect(x0 + c1, y0, c2, rh, "#5E9E52", sw=3), yazi(x0 + c1 + c2 / 2, y0 + 82, "Ayşe'nin cevabı", 42, kalin=True, renk="#FFFFFF"))
    sat = [("Adın ne?", "Ayşe"), ("Kaç yaşındasın?", "7"), ("En sevdiğin yemek?", "Makarna"), ("En sevdiğin oyun?", "İp atlama"), ("Kardeşin var mı?", "Yok")]
    for i, (q, a) in enumerate(sat):
        yy = y0 + rh * (i + 1)
        s.ekle(rect(x0, yy, c1, rh, "#EEF5FB", sw=3), yazi(x0 + 30, yy + 82, q, 42, anchor="start"))
        s.ekle(rect(x0 + c1, yy, c2, rh, "#FFFFFF", sw=3), yazi(x0 + c1 + c2 / 2, yy + 82, a, 46, kalin=True, renk="#2E6B2A"))
    s.ekle(kisi("kerem_on_gosteren", 1290, 960, boy=500, ayna=True), kisi("ayse_on_mutlu", 1470, 960, boy=450))
    kaydet(s, "P40")

def P41():
    """Sınıfın arkadaşlık ağacı: yapraklarda adlar, bir yaprak yeni öğrenciye ayrılmış."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(330, 20, 940, 960))
    s.ekle(kagit(370, 60, 860, 880, "#FFFDF4"))
    s.ekle(yazi(800, 135, "ARKADAŞLIK AĞACIMIZ", 50, kalin=True, renk="#2E6B2A"))
    s.ekle(rect(745, 560, 70, 340, P["kahve"], rx=16, sw=3))
    s.ekle(path("M780,600 Q690,520 600,470", "none", sw=26, extra=f'style="stroke:{P["kahve"]}"'), path("M780,600 Q880,520 990,470", "none", sw=26, extra=f'style="stroke:{P["kahve"]}"'))
    s.ekle(ellipse(800, 430, 360, 230, P["cimen"], sw=3))
    yap = [(570, 330, "Ece", "ece"), (1030, 330, "Kerem", "kerem"), (620, 520, "Ayşe", "ayse"), (980, 520, "Yusuf", "yusuf")]
    for x, y, a, kk in yap:
        s.ekle(ellipse(x, y, 120, 62, "#FFFFFF", sw=3, extra=f'style="stroke:{P["koyu_yesil"]};stroke-width:5"'), yazi(x, y + 15, a, 42, kalin=True, renk=RENK[kk]))
    s.ekle(ellipse(800, 290, 120, 62, "#FFF4C2", sw=3, extra=f'style="stroke:{P["koyu_yesil"]};stroke-width:5"'), yazi(800, 312, "?", 64, kalin=True))
    s.ekle(rect(420, 820, 760, 80, "#FFFFFF", rx=12, sw=3), yazi(800, 875, "Her yaprakta bir arkadaşımız var.", 38))
    kaydet(s, "P41")

def P42():
    """Tanışma adımları afişi ve tanışan iki çocuk."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_okul_bahce", h=1000))
    k, hh = kart(40, 40, 760, "TANIŞIRKEN", ["1. Gülümse.", "2. Selam ver.", "3. Adını söyle.", "4. Arkadaşının adını sor."], renk="#15936b", fs=46)
    s.ekle(k)
    s.ekle(kisi("ece_on_el_sallayan", 1030, 980, boy=450), kisi("kerem_yan_duz", 1390, 980, boy=450, ayna=True))
    s.ekle(balon(1020, 330, "Merhaba!", 1030, 520, fs=46), balon(1390, 180, "Merhaba!\nBen Kerem.\nSenin adın ne?", 1390, 520, fs=42))
    kaydet(s, "P42")


if __name__ == "__main__":
    adlar = sys.argv[1:] or [f"P{i:02d}" for i in range(1, 43)]
    for a in adlar: globals()[a]()
