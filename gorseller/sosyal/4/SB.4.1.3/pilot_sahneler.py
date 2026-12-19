"""SB.4.1.3 görselleri (19.12.2026 yeniden yazım) — ilgi, ihtiyaç, yetenek; bütün yazılar kodla.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]
Her görsel sette yalnız bir soruda kullanılır. Tuval 1600 px genişlik; en küçük yazı 44 px (2400 px'te ≈ 66 px).
"""
import sys, os, math
os.environ.setdefault("VK_PNG_PALET", "0")
sys.path.insert(0, "/home/user/site-sorulari/gorseller/sosyal")
from sos_ortak import parca, D, oran, kirp, _PRC, _KLIP, KUT  # noqa
from vektorkit.core import f
from vektorkit import Sahne, P
import vektorkit.core as _vc
from PIL import ImageFont


def _sifir(fn):
    def g(*a, sw=None, extra="", **kw):
        if sw == 0: extra = (extra + ' stroke-opacity="0"').strip()
        return fn(*a, sw=sw, extra=extra, **kw)
    return g
rect, circle, ellipse, path, poly = _sifir(_vc.rect), _sifir(_vc.circle), _sifir(_vc.ellipse), _sifir(_vc.path), _sifir(_vc.poly)
line = _vc.line

KLASOR = os.path.dirname(os.path.abspath(__file__))
KOD = "SB.4.1.3"
FONT = "DejaVu Sans"
K = P["kontur"]
KAGIT = "#FFFDF6"
MIN_BOY = 44
_FNT = {False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 100),
        True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 100)}
UYARI = []


# ---------------------------------------------------------------- yazı
def gen(t, boy, kalin=False):
    return _FNT[kalin].getlength(str(t)) * boy / 100


def _esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def yazi(x, y, t, boy=46, renk=None, kalin=False, hiza="middle"):
    if boy < MIN_BOY: UYARI.append(f"küçük yazı {boy}: {t}")
    a = {"middle": "middle", "sol": "start", "sag": "end"}.get(hiza, hiza)
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(boy)}" fill="{renk or K}" '
            f'text-anchor="{a}"{" font-weight=" + chr(34) + "bold" + chr(34) if kalin else ""}>{_esc(t)}</text>')


def sar(metin, w, boy, kalin=False):
    out, satir = [], ""
    for k in str(metin).split():
        aday = (satir + " " + k).strip()
        if gen(aday, boy, kalin) <= w or not satir: satir = aday
        else: out.append(satir); satir = k
    if satir: out.append(satir)
    for l in out:
        if gen(l, boy, kalin) > w + 2: UYARI.append(f"taşan satır: {l}")
    return out


def cok_satir(x, y, metin, w, boy=46, renk=None, kalin=False, hiza="middle", aralik=1.22):
    ls = sar(metin, w, boy, kalin)
    return "".join(yazi(x, y + i * boy * aralik, l, boy, renk, kalin, hiza) for i, l in enumerate(ls)), len(ls)


def kutu_yazi(x, y, w, h, metin, boy=46, renk=None, kalin=False, hiza="middle", pad=18):
    """Kutunun ortasına sığdırılmış çok satırlı yazı (dikey ortalı)."""
    ls = sar(metin, w - 2 * pad, boy, kalin)
    toplam = len(ls) * boy * 1.2
    if toplam > h + 4: UYARI.append(f"kutuya sığmadı: {metin}")
    y0 = y + (h - toplam) / 2 + boy * 0.86
    xx = {"middle": x + w / 2, "sol": x + pad, "sag": x + w - pad}[hiza]
    return "".join(yazi(xx, y0 + i * boy * 1.2, l, boy, renk, kalin, hiza) for i, l in enumerate(ls))


def balon(x, y, w, h, kx, ky, dolgu=None):
    d = dolgu or P["beyaz"]
    if kx < x or kx > x + w:
        sol = kx < x; bx = x if sol else x + w
        cy = min(max(ky, y + 45), y + h - 45)
        return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
                f'<polygon points="{f(bx)},{f(cy-22)} {f(bx)},{f(cy+22)} {f(kx)},{f(ky)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
                rect(bx - (1 if sol else 5), cy - 19, 6, 38, d, sw=0))
    cx = min(max(kx, x + 60), x + w - 60)
    alt = ky > y + h
    taban = y + h if alt else y
    return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
            f'<polygon points="{f(cx-24)},{f(taban)} {f(cx+24)},{f(taban)} {f(kx)},{f(ky)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
            rect(cx - 21, taban - (5 if alt else 1), 42, 6, d, sw=0))


def balon_yazi(x, y, w, h, kx, ky, metin, boy=46, dolgu=None, kalin=False):
    if len(str(metin).split()) > 8: UYARI.append(f"uzun balon: {metin}")
    return balon(x, y, w, h, kx, ky, dolgu) + kutu_yazi(x, y, w, h, metin, boy, kalin=kalin, pad=24)


def etiket(x, y, metin, boy=44, dolgu=None, renk=None, kalin=True, pad=14):
    w = gen(metin, boy, kalin) + 2 * pad; h = boy * 1.4
    return rect(x - w / 2, y - h / 2, w, h, dolgu or P["beyaz"], rx=10, sw=2.5) + yazi(x, y + boy * 0.36, metin, boy, renk, kalin)


def ad_etiket(x, y, ad):
    return etiket(x, y, ad, 44, dolgu=P["acik_sari"])


def harf(x, y, h, renk=None, r=38):
    c = renk or P["kirmizi"]
    return (circle(x, y, r, P["beyaz"], sw=5, extra=f'style="stroke:{c}"') + yazi(x, y + r * 0.45, h, r * 1.25, c, kalin=True))


def numara(x, y, n, renk=None, r=34):
    c = renk or P["lacivert"]
    return circle(x, y, r, c, sw=0) + yazi(x, y + r * 0.46, n, max(MIN_BOY, r * 1.3), P["beyaz"], kalin=True)


def baslik_serit(x, y, w, metin, renk=None, boy=50, h=80, yrenk=None):
    return rect(x, y, w, h, renk or P["lacivert"], rx=16, sw=0) + yazi(x + w / 2, y + h / 2 + boy * 0.36, metin, boy, yrenk or P["beyaz"], kalin=True)


def kagit(x, y, w, h, renk=KAGIT, rx=10):
    return rect(x + 9, y + 9, w, h, "#000000", rx=rx, sw=0, extra='opacity="0.13"') + rect(x, y, w, h, renk, rx=rx, sw=3)


def tik(x, y, r=1.0, renk=None):
    return f'<path d="M{f(x-34*r)},{f(y)} L{f(x-8*r)},{f(y+28*r)} L{f(x+38*r)},{f(y-30*r)}" fill="none" stroke="{renk or P["koyu_yesil"]}" stroke-width="{f(13*r)}" stroke-linecap="round" stroke-linejoin="round"/>'


def carpi(x, y, r=1.0, renk=None):
    a = 26 * r
    return f'<path d="M{f(x-a)},{f(y-a)} L{f(x+a)},{f(y+a)} M{f(x+a)},{f(y-a)} L{f(x-a)},{f(y+a)}" stroke="{renk or P["kirmizi"]}" stroke-width="{f(12*r)}" stroke-linecap="round"/>'


def yuz(x, y, r, tur="mutlu"):
    """Basit yüz ikonu: mutlu / duz / uzgun."""
    o = circle(x, y, r, P["sari"] if tur == "mutlu" else P["acik_gri"], sw=3)
    o += circle(x - r * 0.35, y - r * 0.2, r * 0.1, K, sw=0) + circle(x + r * 0.35, y - r * 0.2, r * 0.1, K, sw=0)
    if tur == "mutlu": o += f'<path d="M{f(x-r*0.45)},{f(y+r*0.2)} Q{f(x)},{f(y+r*0.65)} {f(x+r*0.45)},{f(y+r*0.2)}" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
    elif tur == "uzgun": o += f'<path d="M{f(x-r*0.4)},{f(y+r*0.5)} Q{f(x)},{f(y+r*0.15)} {f(x+r*0.4)},{f(y+r*0.5)}" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
    else: o += line(x - r * 0.4, y + r * 0.35, x + r * 0.4, y + r * 0.35, sw=4)
    return o


def yildizlar(x, y, n, top=5, r=22, ara=52):
    o = ""
    for i in range(top):
        cx = x + i * ara
        pts = [(cx + (r if j % 2 == 0 else r * 0.45) * math.cos(math.radians(-90 + j * 36)), y + (r if j % 2 == 0 else r * 0.45) * math.sin(math.radians(-90 + j * 36))) for j in range(10)]
        o += poly(pts, P["sari"] if i < n else P["beyaz"], sw=2.5)
    return o


def arka(s, ad, W, H, soluk=0.35):
    """Arka plan levhasını tuvale yay (kırp) ve isteğe bağlı beyaz perde."""
    sc = max(W / D[ad]["w"], H / D[ad]["h"])
    ic = parca(ad, W / 2, H, genislik=D[ad]["w"] * sc)
    if soluk: ic += rect(0, 0, W, H, "#FFFFFF", sw=0, extra=f'opacity="{soluk}"')
    s.ekle(kirp(f"ap{id(s)%99999}", 0, 0, W, H, ic))


def panel_arka(x, y, w, h, ad, soluk=0.0, kid="pa"):
    sc = max(w / D[ad]["w"], h / D[ad]["h"])
    ic = parca(ad, x + w / 2, y + h, genislik=D[ad]["w"] * sc)
    if soluk: ic += rect(x, y, w, h, "#FFFFFF", sw=0, extra=f'opacity="{soluk}"')
    return kirp(f"{kid}{int(x)}_{int(y)}", x, y, w, h, ic) + rect(x, y, w, h, "none", rx=0, sw=3)


def kisi(ad, x, y, h, ayna=False, isim=None, ey=None):
    o = parca(ad, x, y, yukseklik=h, ayna=ayna)
    if isim: o += ad_etiket(x, ey if ey is not None else y - 30, isim)
    return o


def ikon(ad, x, y, h, capa="merkez"):
    return parca(ad, x, y, yukseklik=h, capa=capa)


def ikon_kutu(ad, cx, cy, w, h):
    """Parçayı w×h kutusuna sığdır (merkez)."""
    o = oran(ad); hh = h
    if hh * o > w: hh = w / o
    return parca(ad, cx, cy, yukseklik=hh, capa="merkez")


def tablo(x, y, kol, satirlar, rh=90, boy=44, bas_dolgu=None, bas_renk=None, zebra=True, hiza=None, bas_h=None):
    """kol: sütun genişlikleri; satirlar[0] başlık. Hücre: str | ('v',) tik | ('x',) çarpı | ('svg', fn(x,y,w,h)) | ('yuz', tur) | ('yildiz', n)."""
    o = ""; yy = y
    for i, sat in enumerate(satirlar):
        h = (bas_h or rh) if i == 0 else rh
        xx = x
        for j, (w, hc) in enumerate(zip(kol, sat)):
            dol = (bas_dolgu or P["lacivert"]) if i == 0 else (("#F3F6FA" if i % 2 == 0 else P["beyaz"]) if zebra else P["beyaz"])
            o += rect(xx, yy, w, h, dol, sw=3)
            cx, cy = xx + w / 2, yy + h / 2
            if isinstance(hc, tuple):
                if hc[0] == "v": o += tik(cx, cy)
                elif hc[0] == "x": o += carpi(cx, cy)
                elif hc[0] == "svg": o += hc[1](xx, yy, w, h)
                elif hc[0] == "yuz": o += yuz(cx, cy, h * 0.32, hc[1])
                elif hc[0] == "yildiz": o += yildizlar(cx - 2 * 50, cy, hc[1], r=21, ara=50)
            elif hc not in (None, ""):
                hz = (hiza[j] if hiza else "middle") if i > 0 else "middle"
                o += kutu_yazi(xx, yy, w, h, hc, boy, renk=(bas_renk or P["beyaz"]) if i == 0 else None, kalin=(i == 0), hiza=hz, pad=14)
            xx += w
        yy += h
    return o, yy


def cubuk(x, y, w, h, adlar, degerler, ymax, adim, renkler=None, eksen="", ikonlar=None, boy=44, deger_yaz=False, etiket_adim=None):
    """Sütun grafiği: (x,y) çizim alanı sol üst; eksen sayıları solda; adlar altta."""
    o = ""; n = len(adlar)
    ea = etiket_adim or adim
    v = 0
    while v <= ymax + 1e-9:
        yy = y + h - h * v / ymax
        o += line(x, yy, x + w, yy, sw=1.5, color="#C9CED6")
        if abs(v / ea - round(v / ea)) < 1e-6: o += yazi(x - 16, yy + boy * 0.36, f"{v:g}", boy, hiza="sag")
        v += adim
    bw = w / n * 0.58
    for i, (a, d) in enumerate(zip(adlar, degerler)):
        cx = x + w / n * (i + 0.5)
        bh = h * d / ymax
        o += rect(cx - bw / 2, y + h - bh, bw, bh, (renkler or [P["mavi"]] * n)[i], sw=3)
        if deger_yaz: o += yazi(cx, y + h - bh - 14, f"{d:g}", boy, kalin=True)
        if ikonlar: o += ikon_kutu(ikonlar[i], cx, y + h + 60, w / n * 0.6, 90)
        ly = y + h + (130 if ikonlar else 20)
        for k, l in enumerate(sar(a, w / n - 10, boy)):
            o += yazi(cx, ly + boy * 0.9 + k * boy * 1.15, l, boy)
    o += line(x, y, x, y + h, sw=4) + line(x, y + h, x + w, y + h, sw=4)
    if eksen: o += f'<g transform="rotate(-90 {f(x-110)} {f(y+h/2)})">' + yazi(x - 110, y + h / 2, eksen, boy, kalin=True) + "</g>"
    return o


def insan_simge(cx, y, r=30, renk=None, yarim=False, kid="y"):
    c = renk or P["turuncu"]
    g = circle(cx, y - r * 0.45, r * 0.5, c, sw=2.5) + path(f"M{f(cx-r)},{f(y+r*1.1)} Q{f(cx-r)},{f(y+r*0.15)} {f(cx)},{f(y+r*0.15)} Q{f(cx+r)},{f(y+r*0.15)} {f(cx+r)},{f(y+r*1.1)} Z", c, sw=2.5)
    if yarim: g = kirp(kid, cx - r - 6, y - r * 1.2, r + 6, r * 2.5, g)
    return g


def telefon(x, y, w, h):
    return rect(x, y, w, h, "#2B2F36", rx=46, sw=3) + rect(x + 22, y + 70, w - 44, h - 140, "#F2F5F9", rx=10, sw=0) + circle(x + w / 2, y + h - 36, 20, "#555B63", sw=0) + rect(x + w / 2 - 50, y + 30, 100, 12, "#555B63", rx=6, sw=0)


def masa_on(x, y, w, renk=None, bacak=160):
    return rect(x, y, w, 26, renk or P["ahsap"], rx=6) + rect(x + 22, y + 26, 18, bacak, P["kahve"]) + rect(x + w - 40, y + 26, 18, bacak, P["kahve"])


def pano(x, y, w, h):
    return rect(x - 18, y - 18, w + 36, h + 36, P["kahve"], rx=14, sw=3) + rect(x, y, w, h, "#D9B57E", rx=6, sw=2)


def raptiye(x, y, c=None):
    return circle(x, y, 13, c or P["kirmizi"], sw=2.5) + circle(x - 4, y - 4, 4, "#FFFFFF", sw=0)


def kaydet(s, kod):
    yol = os.path.join(KLASOR, kod)
    s.kaydet(yol, png_genislik=1600)
    t = open(yol + ".svg", encoding="utf-8").read()
    def bag(m):
        rel = os.path.relpath(os.path.realpath(os.path.join(KUT, m.group(1))), os.path.realpath(KLASOR))
        im = f'<image xlink:href="{rel}" href="{rel}" width="{m.group(2)}" height="{m.group(3)}"/>'
        return f'<g transform="{m.group(4)}" opacity="{m.group(5)}">{im}</g>'
    t = _PRC.sub(bag, t)
    if "xlink:href" in t and "xmlns:xlink" not in t[:600]: t = t.replace("<svg ", '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1)
    open(yol + ".svg", "w", encoding="utf-8").write(t)


GORSELLER = {}
def gorsel(fn):
    GORSELLER[fn.__name__] = fn
    return fn


def calistir(adlar=None):
    for ad, fn in sorted(GORSELLER.items()):
        if adlar and ad not in adlar: continue
        UYARI.clear()
        s = fn()
        kaydet(s, f"{KOD}_{ad}")
        print("✓", ad, ("UYARI: " + " | ".join(UYARI)) if UYARI else "")


# ================================================================ GÖRSELLER
# (sahne fonksiyonları aşağıda: sahneler_*.py parçaları bu dosyaya eklenir)

@gorsel
def P01():
    """Ece'nin 'Ben Kimim?' kartı: sevdikleri, iyi yaptıkları, ihtiyaçları."""
    W, H = 1600, 1040
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.45)
    x, y, w, h = 40, 40, 1100, 960
    s.ekle(kagit(x, y, w, h))
    s.ekle(baslik_serit(x + 30, y + 25, w - 60, "BEN KİMİM?  ·  Ece", P["mor"], 54, 90))
    bol = [("Sevdiğim şeyler", P["kirmizi"], "#FBE3E1", ["Dans etmek", "Kedimle oynamak"]),
           ("İyi yaptığım şeyler", P["mavi"], "#E2EDF8", ["Hızlı koşmak", "Bilmece çözmek"]),
           ("İhtiyaçlarım", P["koyu_yesil"], "#E4F1DF", ["Sağlıklı yemek", "Sıcak bir ev"])]
    yy = y + 140
    for bas, c, ac, mad in bol:
        s.ekle(rect(x + 30, yy, w - 60, 255, ac, rx=16, sw=3, extra=f'style="stroke:{c}"'))
        s.ekle(yazi(x + 60, yy + 62, bas, 50, c, kalin=True, hiza="sol"))
        for i, m in enumerate(mad):
            s.ekle(circle(x + 80, yy + 125 + i * 75, 11, c, sw=0), yazi(x + 110, yy + 142 + i * 75, m, 48, hiza="sol"))
        yy += 275
    s.ekle(ikon("kedi", x + w - 170, y + 330, 150), ikon("ekmek", x + w - 170, y + 880, 110))
    s.ekle(kisi("ece_on_gosteren", 1370, 1020, 820, ayna=True), ad_etiket(1370, 990, "Ece"))
    return s


@gorsel
def P02():
    """Kulüp tanıtım panosu: dört kulüp kartı (gün, saat, kimler için)."""
    W, H = 1600, 1180
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.4)
    px, py, pw, ph = 60, 60, 1480, 820
    s.ekle(pano(px, py, pw, ph))
    s.ekle(baslik_serit(px + 380, py + 20, 720, "KULÜPLERİMİZ", P["kirmizi"], 52, 84))
    kart = [("Satranç Kulübü", "Salı 15.00", "Hamle düşünmeyi sevenler", "satranc", "#E2EDF8"),
            ("Drama Kulübü", "Çarşamba 15.00", "Rol yapmayı sevenler", "sahne_konferans", "#FBE3E1"),
            ("Doğa Kulübü", "Perşembe 15.00", "Bitki ve hayvan sevenler", "fidan", "#E4F1DF"),
            ("Müzik Kulübü", "Cuma 15.00", "Çalgı çalmayı sevenler", "gitar", "#FFF1D0")]
    for i, (a, g, k_, ik, c) in enumerate(kart):
        cx = px + 40 + (i % 2) * 720; cy = py + 130 + (i // 2) * 340
        s.ekle(rect(cx, cy, 680, 310, c, rx=14, sw=3), raptiye(cx + 340, cy + 16))
        s.ekle(yazi(cx + 30, cy + 80, a, 52, kalin=True, hiza="sol"))
        s.ekle(yazi(cx + 30, cy + 150, g, 46, P["lacivert"], hiza="sol"))
        t, n = cok_satir(cx + 30, cy + 220, k_, 440, 44, hiza="sol")
        s.ekle(t, ikon_kutu(ik, cx + 575, cy + 200, 170, 160))
    s.ekle(kisi("yusuf_arka", 800, 1180, 300), ad_etiket(800, 1130, "Yusuf"))
    return s


@gorsel
def P03():
    """4-B sınıfı: boş zamanda en çok yapılan etkinlik (sütun grafiği)."""
    W, H = 1600, 1120
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.55)
    s.ekle(kagit(30, 30, 1210, 1060, P["beyaz"]))
    s.ekle(cok_satir(635, 100, "4-B Sınıfı: Boş Zamanda En Çok Yapılan Etkinlik", 1100, 46, kalin=True)[0])
    s.ekle(cubuk(220, 210, 980, 560, ["Kitap", "Futbol", "Resim", "Müzik", "Satranç"], [7, 9, 5, 3, 4], 10, 1,
                 [P["mavi"], P["yesil"], P["kirmizi"], P["mor"], P["turuncu"]], "Öğrenci sayısı",
                 ["kitap_acik", "futbol_topu", "boya_paleti", "gitar", "satranc"], etiket_adim=2))
    s.ekle(kisi("kerem_on_gosteren", 1420, 1110, 760), ad_etiket(1420, 1070, "Kerem"))
    return s


@gorsel
def P04():
    """Üç öğrenci kendini tanıtıyor: ilgi, yetenek, ihtiyaç cümleleri."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.3)
    kis = [("ece_on_duz", 270, "Ece", "Resim yapmayı severim ama çizimlerim pek güzel değil."),
           ("kerem_on_duz", 800, "Kerem", "Problemleri sınıfta herkesten hızlı çözerim."),
           ("yusuf_on_uzgun", 1330, "Yusuf", "Acıkınca derse dikkatimi veremiyorum.")]
    for ad, x, isim, b in kis:
        s.ekle(kisi(ad, x, 1050, 560), ad_etiket(x, 1010, isim))
        s.ekle(balon_yazi(x - 250, 30, 500, 330, x, 480, b, 46))
    return s


@gorsel
def P05():
    """Ayşe'nin çalışma kâğıdı: ihtiyaç mı istek mi? (3. satır hatalı)."""
    W, H = 1600, 1080
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.5)
    s.ekle(kagit(30, 30, 1230, 1020))
    s.ekle(yazi(70, 110, "İhtiyaç mı, istek mi?", 54, P["lacivert"], kalin=True, hiza="sol"), yazi(1220, 110, "Ad: Ayşe", 46, hiza="sag"))
    rows = [["No", "Durum", "İhtiyaç", "İstek"],
            ["1", "Susayınca su içmek", ("v",), ""],
            ["2", "Kışın mont giymek", ("v",), ""],
            ["3", "Yeni model telefon almak", ("v",), ""],
            ["4", "Doğum günü pastası", "", ("v",)],
            ["5", "Hastalanınca ilaç kullanmak", ("v",), ""]]
    t, _ = tablo(50, 160, [100, 680, 230, 170], rows, rh=150, boy=46, hiza=["middle", "sol", "middle", "middle"], bas_h=100)
    s.ekle(t)
    s.ekle(kisi("ayse_on_gosteren", 1440, 1070, 700), ad_etiket(1440, 1030, "Ayşe"))
    return s


@gorsel
def P06():
    """Hastanede muayene: Kerem, doktor ve annesi."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_hastane", W, H, 0.15)
    s.ekle(kisi("doktor_yan_gosteren", 330, 990, 700), ad_etiket(330, 960, "Doktor"))
    s.ekle(kisi("kerem_on_uzgun", 820, 990, 500), ad_etiket(820, 960, "Kerem"))
    s.ekle(kisi("anne_yan_duz", 1290, 990, 680, ayna=True), ad_etiket(1290, 960, "Anne"))
    s.ekle(balon_yazi(30, 30, 720, 160, 330, 330, "Bu ilacı üç gün iç, bol su iç.", 46))
    s.ekle(balon_yazi(760, 150, 600, 210, 820, 500, "Boğazım çok ağrıyor, öksürüyorum.", 46))
    return s


@gorsel
def P07():
    """Yusuf'un gitar çalışma defteri (4 hafta)."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_salon", W, H, 0.45)
    s.ekle(kagit(30, 30, 1150, 940))
    s.ekle(yazi(605, 120, "Gitar Çalışma Defterim", 56, P["koyu_turuncu"], kalin=True))
    rows = [["Hafta", "Haftalık çalışma", "1 dakikada hatasız nota"],
            ["1. hafta", "60 dakika", "8"], ["2. hafta", "90 dakika", "14"], ["3. hafta", "120 dakika", "21"], ["4. hafta", "150 dakika", "30"]]
    t, yb = tablo(60, 180, [250, 400, 440], rows, rh=130, boy=46, bas_dolgu=P["koyu_turuncu"], bas_h=140)
    s.ekle(t)
    s.ekle(ikon("gitar", 1380, 620, 360), kisi("yusuf_yan_oturan", 1390, 990, 520, ayna=True), ad_etiket(1390, 960, "Yusuf"))
    return s


@gorsel
def P08():
    """Ece'nin okul sonrası haftalık programı (buzdolabında)."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_mutfak", W, H, 0.4)
    s.ekle(kagit(40, 40, 1180, 980))
    s.ekle(yazi(630, 130, "Ece'nin Okul Sonrası Programı", 52, P["lacivert"], kalin=True))
    rows = [["Gün", "Etkinlik", "Saat"],
            ["Pazartesi", "Yüzme kursu", "16.00 - 17.00"], ["Salı", "Ödev ve kitap", "16.00 - 17.00"],
            ["Çarşamba", "Resim kursu", "16.00 - 18.00"], ["Perşembe", "Yüzme kursu", "16.00 - 17.00"], ["Cuma", "Parkta oyun", "16.00 - 17.30"]]
    t, _ = tablo(70, 190, [300, 440, 380], rows, rh=130, boy=46, bas_h=100)
    s.ekle(t, circle(140, 60, 22, P["kirmizi"], sw=3), circle(1120, 60, 22, P["mavi"], sw=3))
    s.ekle(kisi("anne_yan_gosteren", 1420, 1050, 760, ayna=True), ad_etiket(1420, 1010, "Anne"))
    return s


@gorsel
def P09():
    """Kerem'in kulüp kayıt formu (seçilecek kulüp boş: '?')."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.45)
    s.ekle(kagit(40, 40, 1150, 980))
    s.ekle(baslik_serit(70, 65, 1090, "KULÜP KAYIT FORMU", P["koyu_yesil"], 52, 86))
    alan = [("Adı:", "Kerem"), ("Sınıfı:", "4-A"),
            ("Sevdiğim etkinlikler:", "Bulmaca çözmek, strateji oyunları"),
            ("İyi olduğum alanlar:", "Hızlı düşünmek, hamle planlamak")]
    yy = 200
    for a, v in alan:
        s.ekle(yazi(80, yy + 50, a, 46, P["koyu_yesil"], kalin=True, hiza="sol"))
        if len(v) < 12:
            s.ekle(yazi(80 + gen(a, 46, True) + 24, yy + 50, v, 48, hiza="sol"), line(80 + gen(a, 46, True) + 14, yy + 66, 1150, yy + 66, sw=2, color=P["gri"]))
            yy += 110
        else:
            s.ekle(yazi(110, yy + 120, v, 48, hiza="sol"), line(100, yy + 136, 1150, yy + 136, sw=2, color=P["gri"]))
            yy += 180
    s.ekle(yazi(80, yy + 70, "Seçtiğim kulüp:", 46, P["koyu_yesil"], kalin=True, hiza="sol"))
    s.ekle(rect(520, yy + 10, 360, 90, P["acik_sari"], rx=12, sw=3), yazi(700, yy + 75, "?", 60, P["kirmizi"], kalin=True))
    s.ekle(kisi("kerem_on_duz", 1400, 1050, 760), ad_etiket(1400, 1010, "Kerem"))
    return s


@gorsel
def P10():
    """Ece atletizm: eylül 14 sn, mayıs 10 sn; haftada 3 gün antrenman."""
    W, H = 1600, 1000
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F7F9FC", sw=0))
    s.ekle(baslik_serit(40, 30, 1520, "Atletizm Takımı · Ece · 50 metre koşu", P["lacivert"], 50, 86))
    for i, (ay, sn, c) in enumerate((("EYLÜL", "14 saniye", P["kirmizi"]), ("MAYIS", "10 saniye", P["koyu_yesil"]))):
        x = 40 + i * 790
        s.ekle(panel_arka(x, 150, 730, 560, "ap_okul_bahce", 0.1, kid=f"p10{i}"))
        s.ekle(kisi("ece_yan_kosan", x + 300, 690, 400))
        s.ekle(rect(x + 20, 170, 270, 80, c, rx=14, sw=3), yazi(x + 155, 228, ay, 50, P["beyaz"], kalin=True))
        s.ekle(ikon("kronometre", x + 610, 330, 150))
        s.ekle(rect(x + 120, 735, 490, 90, P["beyaz"], rx=14, sw=3), yazi(x + 365, 797, f"Süre: {sn}", 50, c, kalin=True))
    s.ekle(rect(330, 860, 940, 100, P["acik_sari"], rx=18, sw=3), yazi(800, 927, "Haftada 3 gün antrenman", 50, kalin=True))
    return s


@gorsel
def P11():
    """Kulüp anketi resimli grafik: 1 simge = 2 öğrenci; satranç 3,5 · drama 5 · doğa 2 · müzik 4."""
    W, H = 1600, 1100
    s = Sahne(W, H); arka(s, "ap_okul_bahce", W, H, 0.6)
    s.ekle(kagit(30, 30, 1540, 1040, P["beyaz"]))
    s.ekle(yazi(800, 120, "Hangi kulübe katılmak istersiniz?", 54, P["lacivert"], kalin=True))
    satir = [("Satranç", "satranc", 3.5), ("Drama", "sahne_konferans", 5), ("Doğa", "fidan", 2), ("Müzik", "gitar", 4)]
    for i, (a, ik, n) in enumerate(satir):
        y = 210 + i * 175
        s.ekle(rect(60, y, 1480, 160, "#F3F6FA" if i % 2 else P["beyaz"], rx=10, sw=2))
        s.ekle(ikon_kutu(ik, 130, y + 80, 110, 120), yazi(210, y + 97, a, 50, kalin=True, hiza="sol"))
        s.ekle(line(500, y + 10, 500, y + 150, sw=3, color=P["gri"]))
        for j in range(int(math.ceil(n))):
            s.ekle(insan_simge(600 + j * 120, y + 70, 40, yarim=(n - j == 0.5), kid=f"yr{i}{j}"))
    s.ekle(rect(560, 940, 880, 100, P["acik_sari"], rx=16, sw=3))
    s.ekle(insan_simge(650, 980, 34), yazi(720, 1008, "= 2 öğrenci", 50, kalin=True, hiza="sol"))
    return s


@gorsel
def P12():
    """Markette Ayşe ve annesi: alışveriş listesi; Ayşe oyuncak bebek istiyor."""
    W, H = 1600, 1040
    s = Sahne(W, H); arka(s, "ap_market", W, H, 0.2)
    s.ekle(kagit(40, 40, 520, 720, "#FFFBE6"))
    s.ekle(yazi(300, 120, "Alışveriş Listesi", 48, P["kirmizi"], kalin=True))
    for i, m in enumerate(["Ekmek", "Süt", "Yumurta", "Sabun", "Diş macunu"]):
        s.ekle(circle(100, 210 + i * 110, 12, P["kirmizi"], sw=0), yazi(130, 226 + i * 110, m, 50, hiza="sol"))
    s.ekle(kisi("anne_yan_duz", 820, 1030, 720), ad_etiket(820, 990, "Anne"))
    s.ekle(ikon("alisveris_sepeti", 1000, 1030, 220, capa="alt"))
    s.ekle(kisi("ayse_on_gosteren", 1290, 1030, 520, ayna=True), ad_etiket(1290, 990, "Ayşe"))
    s.ekle(ikon("bebek_oyuncak", 1500, 640, 200))
    s.ekle(balon_yazi(830, 30, 740, 230, 1250, 520, "Anne, bu oyuncak bebeği de alalım mı?", 46))
    return s



@gorsel
def P13():
    """Kerem'in kendini değerlendirme çizelgesi: Severim / İyi yaparım."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.5)
    s.ekle(kagit(30, 30, 1200, 940))
    s.ekle(yazi(630, 115, "Kendimi Tanıyorum · Kerem", 52, P["lacivert"], kalin=True))
    ik = lambda ad: ("svg", lambda x, y, w, h, ad=ad: ikon_kutu(ad, x + w / 2, y + h / 2, w - 30, h - 40))
    rows = [["", "Etkinlik", "Severim", "İyi yaparım"],
            [ik("futbol_topu"), "Futbol", ("v",), ("v",)], [ik("boya_paleti"), "Resim", ("v",), ("x",)],
            [ik("radyo"), "Şarkı söyleme", ("x",), ("v",)], [ik("satranc"), "Satranç", ("x",), ("x",)]]
    t, _ = tablo(60, 170, [150, 350, 320, 330], rows, rh=170, boy=46, hiza=["middle", "sol", "middle", "middle"], bas_h=100)
    s.ekle(t)
    s.ekle(kisi("kerem_on_duz", 1420, 990, 760), ad_etiket(1420, 950, "Kerem"))
    return s


@gorsel
def P14():
    """Okul gezisi: dört çocuk ihtiyacını söylüyor."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_park", W, H, 0.25)
    kis = [("ece_on_montlu_bereli", 200, "Ece", "Çok üşüyorum."),
           ("kerem_on_duz", 600, "Kerem", "Karnım çok acıktı."),
           ("ayse_on_duz", 1000, "Ayşe", "Çok yoruldum, uykum geldi."),
           ("yusuf_on_uzgun", 1400, "Yusuf", "Düştüm, dizim kanıyor.")]
    for i, (ad, x, isim, b) in enumerate(kis):
        s.ekle(kisi(ad, x, 1050, 520), ad_etiket(x, 1010, isim))
        s.ekle(balon_yazi(x - 185, 30 + (i % 2) * 150, 370, 230, x, 520, b, 46))
    return s


@gorsel
def P15():
    """Kütüphane ödünç defteri: Ayşe'nin üç ayda aldığı kitap türleri."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_kutuphane", W, H, 0.3)
    s.ekle(kagit(30, 30, 1180, 940, "#FFF8E8"))
    s.ekle(yazi(620, 115, "Ödünç Kitap Defteri · Ayşe", 52, P["kahve"], kalin=True))
    rows = [["Ay", "Hikâye", "Bilim", "Şiir"], ["Eylül", "3", "1", "0"], ["Ekim", "4", "1", "1"], ["Kasım", "5", "2", "0"]]
    t, yb = tablo(60, 170, [320, 270, 270, 260], rows, rh=150, boy=50, bas_dolgu=P["kahve"], bas_h=110)
    s.ekle(t, yazi(620, yb + 80, "Sayılar ödünç alınan kitap sayısıdır.", 44, P["koyu_gri"]))
    s.ekle(kisi("ayse_on_duz", 1410, 990, 740), ad_etiket(1410, 950, "Ayşe"))
    return s


@gorsel
def P16():
    """Salonda Kerem ve dedesi satranç oynuyor; duvarda turnuva belgesi."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_salon", W, H, 0.15)
    s.ekle(kagit(470, 40, 660, 300, "#FFF6DC"))
    s.ekle(yazi(800, 115, "Okul Satranç Turnuvası", 46, P["kahve"], kalin=True), yazi(800, 195, "İkincilik Belgesi", 50, P["kirmizi"], kalin=True), yazi(800, 280, "Kerem", 50))
    s.ekle(kisi("dede_yan_oturan", 400, 990, 600), ad_etiket(400, 960, "Dede"))
    s.ekle(kisi("kerem_yan_oturan", 1200, 990, 500, ayna=True), ad_etiket(1200, 960, "Kerem"))
    s.ekle(masa_on(620, 700, 360, bacak=290), ikon("satranc", 800, 702, 120, capa="alt"))
    s.ekle(balon_yazi(1150, 300, 440, 200, 1190, 560, "Dede, bu akşam da oynayalım mı?", 46))
    return s


@gorsel
def P17():
    """Kerem'in haftalık harçlık planı."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_salon", W, H, 0.45)
    s.ekle(kagit(30, 30, 1120, 940))
    s.ekle(yazi(590, 115, "Harçlık Planım · Kerem", 52, P["koyu_yesil"], kalin=True))
    s.ekle(rect(60, 160, 1060, 100, P["acik_sari"], rx=14, sw=3), yazi(590, 228, "Haftalık harçlığım: 100 TL", 50, kalin=True))
    rows = [["Nereye harcayacağım?", "Tutar"], ["Kantinde süt ve tost", "50 TL"], ["Kumbaraya biriktirme", "30 TL"], ["Çıkartma albümü", "20 TL"]]
    t, _ = tablo(60, 300, [760, 300], rows, rh=140, boy=48, bas_dolgu=P["koyu_yesil"], hiza=["sol", "middle"], bas_h=100)
    s.ekle(t)
    s.ekle(ikon("kumbara", 1220, 990, 120, capa="alt"), kisi("kerem_on_duz", 1330, 990, 560), ad_etiket(1330, 950, "Kerem"))
    s.ekle(kisi("baba_yan_duz", 1510, 990, 720, ayna=True))
    return s


@gorsel
def P18():
    """Sınıfta tartışma: 'Yetenek nedir?' üç öğrencinin görüşü."""
    W, H = 1600, 1100
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.3)
    s.ekle(rect(470, 30, 660, 120, "#2F5D50", rx=12, sw=5, extra='style="stroke:#8A5A35"'), yazi(800, 110, "Yetenek nedir?", 56, P["beyaz"], kalin=True))
    kis = [("ece_on_duz", 270, "Ece", "Yeteneklerimiz çalıştıkça gelişir."),
           ("kerem_on_duz", 800, "Kerem", "Bir işi sevmek, onda iyi olmak demektir."),
           ("ayse_on_duz", 1330, "Ayşe", "Herkesin yetenekleri farklı olabilir.")]
    for ad, x, isim, b in kis:
        s.ekle(kisi(ad, x, 1090, 540), ad_etiket(x, 1050, isim))
        s.ekle(balon_yazi(x - 250, 190, 500, 300, x, 540, b, 46))
    return s


@gorsel
def P19():
    """Ece'nin fotoğrafçılık hikâyesi: karışık dört kare (K, L, M, N)."""
    W, H = 1600, 1230
    s = Sahne(W, H)
    kare = [("K", "ap_park", "Gezide ilk fotoğraflarımı çektim."), ("L", "ap_sinif", "Fotoğrafım okul sergisine asıldı."),
            ("M", "ap_sinif", "Fotoğrafçılık kulübüne yazıldım."), ("N", "ap_salon", "Dedemin eski makinesini merak ettim.")]
    for i, (h, ap, cap) in enumerate(kare):
        x = 20 + (i % 2) * 790; y = 20 + (i // 2) * 610
        s.ekle(panel_arka(x, y, 770, 450, ap, 0.15, kid=f"k19{i}"))
        if h == "K":
            s.ekle(kisi("ece_yan_duz", x + 330, y + 445, 380), ikon("kamera", x + 410, y + 200, 70), ikon("kelebek_sari", x + 600, y + 170, 90))
        elif h == "L":
            for j in range(3):
                fx = x + 90 + j * 220
                s.ekle(rect(fx, y + 60, 180, 140, "#B98E5A", rx=4, sw=3), rect(fx + 14, y + 74, 152, 112, "#BFDCEF", sw=2))
            s.ekle(ikon("sonbahar_agaci", x + 400, y + 182, 100), rect(x + 330, y + 215, 140, 30, P["sari"], rx=8, sw=2))
            s.ekle(kisi("ece_on_mutlu", x + 400, y + 445, 230), kisi("ogrt_k_yan_duz", x + 640, y + 445, 380, ayna=True))
        elif h == "M":
            s.ekle(kisi("ece_on_duz", x + 200, y + 445, 340), masa_on(x + 320, y + 320, 200, bacak=110), ikon("kamera", x + 420, y + 322, 80, capa="alt"), kisi("kerem_on_duz", x + 640, y + 445, 340))
        else:
            s.ekle(kisi("dede_yan_oturan", x + 230, y + 445, 380), ikon("kamera", x + 420, y + 290, 110), kisi("ece_yan_duz", x + 560, y + 445, 360, ayna=True))
        s.ekle(harf(x + 55, y + 55, h, r=40))
        s.ekle(rect(x, y + 460, 770, 130, P["beyaz"], rx=12, sw=3), kutu_yazi(x, y + 460, 770, 130, cap, 46))
    return s


@gorsel
def P20():
    """Yetenek Şenliği afişi: saat, etkinlik, yer."""
    W, H = 1600, 1150
    s = Sahne(W, H); arka(s, "ap_okul_bahce", W, H, 0.3)
    s.ekle(kagit(130, 30, 1340, 860, "#FFFDF2"))
    s.ekle(ikon("bayrak_dizisi", 800, 90, 90), baslik_serit(260, 150, 1080, "YETENEK ŞENLİĞİ · 20 Mayıs", P["kirmizi"], 54, 96))
    rows = [["Saat", "Etkinlik", "Yer"], ["10.00", "Resim sergisi", "Spor salonu"], ["11.00", "Şiir dinletisi", "Konferans salonu"],
            ["13.00", "Satranç turnuvası", "Kütüphane"], ["14.00", "Mini konser", "Okul bahçesi"]]
    t, _ = tablo(180, 280, [200, 560, 480], rows, rh=115, boy=46, bas_dolgu=P["mor"], bas_h=95)
    s.ekle(t)
    s.ekle(kisi("ayse_arka", 620, 1150, 330), ad_etiket(620, 1110, "Ayşe"), kisi("yusuf_arka", 980, 1150, 330), ad_etiket(980, 1110, "Yusuf"))
    return s


@gorsel
def P21():
    """Kerem'in odası: harfli eşyalar (K satranç, L gitar, M yatak, N teleskop)."""
    W, H = 1600, 1000
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, 640, "#F3EAD8", sw=0), rect(0, 640, W, 360, "#E8D3B0", sw=0), line(0, 640, W, 640, sw=3))
    s.ekle(rect(620, 90, 360, 260, "#BFDCEF", rx=6, sw=5), line(800, 90, 800, 350, sw=4), ikon("saat_duvar", 1200, 200, 130))
    s.ekle(kisi("kerem_on_gosteren", 150, 990, 560), ad_etiket(150, 950, "Kerem"))
    s.ekle(masa_on(300, 620, 300, bacak=330), ikon("satranc", 450, 622, 120, capa="alt"))
    s.ekle(ikon("gitar", 740, 960, 400, capa="alt"))
    s.ekle(ikon("yatak_yan", 1090, 960, 330, capa="alt"))
    s.ekle(ikon("teleskop", 1450, 960, 400, capa="alt"))
    s.ekle(harf(450, 440, "K"), harf(740, 500, "L"), harf(1090, 560, "M"), harf(1450, 500, "N"))
    return s


@gorsel
def P22():
    """Yetenek etkinliği jüri puanları (10 üzerinden)."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_sahne", W, H, 0.35)
    s.ekle(kagit(60, 40, 1480, 640))
    s.ekle(yazi(800, 125, "Jüri Puanları (10 üzerinden)", 54, P["mor"], kalin=True))
    rows = [["Öğrenci", "Şarkı", "Şiir okuma", "Resim"], ["Ayşe", "6", "9", "5"], ["Yusuf", "9", "4", "7"]]
    t, _ = tablo(100, 180, [360, 320, 400, 320], rows, rh=140, boy=52, bas_dolgu=P["mor"], bas_h=110)
    s.ekle(t)
    s.ekle(kisi("ayse_on_mutlu", 560, 990, 300), ad_etiket(560, 960, "Ayşe"), kisi("yusuf_on_duz", 1040, 990, 300), ad_etiket(1040, 960, "Yusuf"))
    s.ekle(kisi("ogrt_k_yan_oturan", 190, 990, 300), kisi("ogrt_e_yan_oturan", 1420, 990, 300, ayna=True))
    return s


@gorsel
def P23():
    """Mahalle krokisi: K sağlık ocağı, L okul, M fırın, N giyim mağazası; Ece'nin evi."""
    W, H = 1600, 1060
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#E3F0D4", sw=0))
    yol = "#C9CDD2"
    s.ekle(rect(0, 470, W, 120, yol, sw=0), rect(700, 0, 120, H, yol, sw=0))
    for xx in range(20, W, 90): s.ekle(rect(xx, 525, 50, 10, P["beyaz"], sw=0))
    for yy in range(20, H, 90): s.ekle(rect(755, yy, 10, 50, P["beyaz"], sw=0))
    s.ekle(ikon("hastane", 330, 430, 330, capa="alt"), ikon("okul", 1200, 430, 330, capa="alt"))
    # fırın
    s.ekle(rect(170, 700, 360, 260, "#F6D8A8", rx=6, sw=3), rect(150, 670, 400, 50, P["kahve"], rx=8, sw=3), rect(220, 760, 260, 140, "#FFF6E0", rx=6, sw=3), ikon("ekmek", 350, 830, 90))
    # giyim mağazası
    s.ekle(rect(1010, 700, 380, 260, "#D7E6F5", rx=6, sw=3), rect(990, 670, 420, 50, P["lacivert"], rx=8, sw=3), rect(1060, 760, 280, 140, "#FFFFFF", rx=6, sw=3), ikon("tisort", 1140, 830, 100), ikon("pantolon", 1270, 830, 110))
    s.ekle(harf(330, 70, "K", r=44), harf(1200, 70, "L", r=44), harf(350, 1010, "M", r=44), harf(1200, 1010, "N", r=44))
    return s


@gorsel
def P24():
    """Ayşe'nin bir günü (saat) sütun grafiği."""
    W, H = 1600, 1100
    s = Sahne(W, H); arka(s, "ap_yatak_oda", W, H, 0.6)
    s.ekle(kagit(30, 30, 1260, 1040, P["beyaz"]))
    s.ekle(yazi(660, 110, "Ayşe'nin Bir Günü", 54, P["lacivert"], kalin=True))
    s.ekle(cubuk(230, 180, 1020, 600, ["Uyku", "Okul", "Yemek", "Ödev", "Oyun", "Diğer"], [9, 6, 2, 2, 2, 3], 10, 1,
                 [P["mor"], P["mavi"], P["turuncu"], P["kirmizi"], P["yesil"], P["gri"]], "Süre (saat)",
                 ["yatak_yan", "okul_cantasi", "corba_kase", "kalem", "top_oyuncak", "saat_duvar"], etiket_adim=1))
    s.ekle(kisi("ayse_on_duz", 1450, 1090, 700), ad_etiket(1450, 1050, "Ayşe"))
    return s


@gorsel
def P25():
    """Dört kulüp tabelası (1-4) ve dört çocuğun sözleri."""
    W, H = 1600, 1200
    s = Sahne(W, H); arka(s, "ap_okul_bahce", W, H, 0.35)
    tab = [("1", "Drama", "sahne_konferans"), ("2", "Fotoğraf", "kamera"), ("3", "Doğa", "fidan"), ("4", "Müzik", "davul_zurna")]
    for i, (n, a, ik) in enumerate(tab):
        x = 30 + i * 392
        s.ekle(rect(x, 30, 370, 230, P["beyaz"], rx=16, sw=3), numara(x + 45, 75, n), yazi(x + 210, 95, a, 50, kalin=True), ikon_kutu(ik, x + 185, 185, 200, 110))
    kis = [("ece_on_duz", 200, "Ece", "Kameramla her anı çekerim."), ("kerem_on_duz", 600, "Kerem", "Sahnede rol yapmayı severim."),
           ("ayse_on_duz", 1000, "Ayşe", "Fidan dikmek beni mutlu eder."), ("yusuf_on_duz", 1400, "Yusuf", "Ritim tutmakta çok iyiyim.")]
    for ad, x, isim, b in kis:
        s.ekle(kisi(ad, x, 1190, 480), ad_etiket(x, 1150, isim))
        s.ekle(balon_yazi(x - 185, 300, 370, 330, x, 700, b, 46))
    return s


@gorsel
def P26():
    """Ayşe'nin duygu günlüğü: beş gün, yüz ifadeleri."""
    W, H = 1600, 1150
    s = Sahne(W, H); arka(s, "ap_yatak_oda", W, H, 0.45)
    s.ekle(kagit(30, 30, 1240, 1090, "#FFFDF0"))
    for yy in range(40, 1110, 36): s.ekle(circle(52, yy, 7, P["gri"], sw=0))
    s.ekle(yazi(660, 110, "Günlüğüm · Ayşe", 54, P["mor"], kalin=True))
    gun = [("Pazartesi", "Kardeşime masal okudum.", "mutlu"), ("Salı", "Bulaşıkları kuruladım.", "duz"), ("Çarşamba", "Kütüphaneden masal kitabı seçtim.", "mutlu"),
           ("Perşembe", "Televizyonda maç izledim.", "duz"), ("Cuma", "Okulda kendi hikâyemi yazdım.", "mutlu")]
    for i, (g, m, y) in enumerate(gun):
        yy = 160 + i * 160
        s.ekle(yazi(90, yy + 60, g + ":", 46, P["mor"], kalin=True, hiza="sol"), kutu_yazi(380, yy, 760, 130, m, 46, hiza="sol"), yuz(1190, yy + 65, 50, y))
        s.ekle(line(80, yy + 145, 1250, yy + 145, sw=2, color="#D6DCE4"))
    s.ekle(rect(80, 975, 1160, 120, P["beyaz"], rx=14, sw=3), yuz(150, 1035, 40, "mutlu"), yazi(205, 1052, "Çok mutlu oldum", 44, hiza="sol"), yuz(700, 1035, 40, "duz"), yazi(755, 1052, "Sıkıldım", 44, hiza="sol"))
    s.ekle(kisi("ayse_yan_oturan", 1430, 1130, 560, ayna=True), ad_etiket(1430, 1100, "Ayşe"))
    return s


@gorsel
def P27():
    """Ece'nin 'Temel İhtiyaçlarımız' afişi: beş numaralı kart (5. kart yanlış)."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.4)
    s.ekle(pano(50, 50, 1500, 760))
    s.ekle(baslik_serit(400, 70, 800, "TEMEL İHTİYAÇLARIMIZ", P["koyu_yesil"], 52, 86))
    kart = [("Beslenme", "ekmek"), ("Barınma", "mustakil_ev"), ("Giyinme", "mont"), ("Sağlık", "ilac_seti"), ("Yeni oyuncak", "lego")]
    for i, (a, ik) in enumerate(kart):
        x = 80 + i * 292
        s.ekle(rect(x, 190, 270, 580, P["beyaz"], rx=14, sw=3), raptiye(x + 135, 206), numara(x + 50, 250, str(i + 1)))
        s.ekle(ikon_kutu(ik, x + 135, 420, 220, 220), kutu_yazi(x, 570, 270, 180, a, 44, kalin=False, pad=10))
    s.ekle(kisi("ece_on_gosteren", 800, 1050, 230), ad_etiket(800, 1010, "Ece"))
    return s


@gorsel
def P28():
    """Satranç deneme dersi: keyif ve öğretmen puanı."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.45)
    s.ekle(kagit(30, 30, 1220, 940))
    s.ekle(yazi(640, 115, "Satranç Deneme Dersi", 54, P["lacivert"], kalin=True))
    rows = [["Öğrenci", "Keyif aldı mı?", "Öğretmen puanı (10 üzerinden)"], ["Ece", "Evet", "8"], ["Kerem", "Hayır", "9"], ["Ayşe", "Evet", "3"], ["Yusuf", "Hayır", "2"]]
    t, _ = tablo(60, 170, [300, 380, 480], rows, rh=135, boy=48, bas_h=150)
    s.ekle(t)
    s.ekle(kisi("ogrt_e_on_duz", 1430, 990, 760))
    s.ekle(masa_on(1280, 800, 300, bacak=190), ikon("satranc", 1430, 802, 110, capa="alt"))
    return s


@gorsel
def P29():
    """Telefonda anneden Kerem'e üç mesaj."""
    W, H = 1600, 1100
    s = Sahne(W, H); arka(s, "ap_okul_bahce", W, H, 0.3)
    x, y, w, h = 420, 30, 760, 1040
    s.ekle(telefon(x, y, w, h))
    s.ekle(rect(x + 22, y + 70, w - 44, 100, P["koyu_yesil"], sw=0), yazi(x + w / 2, y + 138, "Annem", 50, P["beyaz"], kalin=True))
    mes = ["Eve gelince önce sıcak çorbanı iç.", "Sonra ödevini bitir.", "Saat 18.00'de yüzme kursun var."]
    yy = y + 210
    for m in mes:
        ls = sar(m, 560, 46); bh = len(ls) * 56 + 50
        s.ekle(rect(x + 50, yy, 640, bh, P["beyaz"], rx=24, sw=3), kutu_yazi(x + 50, yy, 640, bh, m, 46, hiza="sol", pad=30))
        yy += bh + 40
    s.ekle(kisi("kerem_on_duz", 1400, 1090, 640), ad_etiket(1400, 1050, "Kerem"))
    s.ekle(ikon("okul_cantasi", 230, 1080, 260, capa="alt"))
    return s


@gorsel
def P30():
    """Antrenör ve Kerem: takıma seçilemedi, öneri."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_okul_bahce", W, H, 0.15)
    s.ekle(kisi("ogrt_e_yan_gosteren", 420, 990, 700), ad_etiket(420, 960, "Antrenör"))
    s.ekle(kisi("kerem_on_uzgun", 1150, 990, 520), ad_etiket(1150, 960, "Kerem"), ikon("futbol_topu", 1360, 990, 110, capa="alt"))
    s.ekle(balon_yazi(30, 30, 700, 220, 420, 300, "Her gün top sürme çalış, sonra tekrar dene.", 46))
    s.ekle(balon_yazi(860, 200, 700, 200, 1150, 470, "Takıma seçilemedim, çok üzgünüm.", 46))
    return s


@gorsel
def P31():
    """Yusuf'un iki halkalı şeması: Severim / İyi yaparım."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_yatak_oda", W, H, 0.55)
    s.ekle(kagit(30, 30, 1280, 940, P["beyaz"]))
    s.ekle(yazi(670, 110, "Yusuf'un Şeması", 52, P["lacivert"], kalin=True))
    s.ekle(ellipse(480, 590, 420, 330, "#FBE3E1", sw=4, extra='fill-opacity="0.8"'), ellipse(860, 590, 420, 330, "#E2EDF8", sw=4, extra='fill-opacity="0.6"'))
    s.ekle(yazi(330, 220, "Severim", 50, P["kirmizi"], kalin=True), yazi(1010, 220, "İyi yaparım", 50, P["mavi"], kalin=True))
    s.ekle(kutu_yazi(90, 380, 380, 160, "Uzay belgeseli izlemek", 44), kutu_yazi(90, 610, 380, 160, "Bisiklete binmek", 44))
    s.ekle(kutu_yazi(500, 510, 340, 160, "Gitar çalmak", 46, kalin=True))
    s.ekle(kutu_yazi(880, 380, 380, 160, "Hızlı hesap yapmak", 44), kutu_yazi(880, 610, 380, 160, "Kâğıt katlamak", 44))
    s.ekle(kisi("yusuf_on_gosteren", 1460, 990, 640, ayna=False), ad_etiket(1460, 950, "Yusuf"))
    return s


@gorsel
def P32():
    """Hava durumu (yarın kar, -3 °C) ve harfli giysiler."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_yatak_oda", W, H, 0.4)
    s.ekle(rect(40, 40, 620, 460, "#2B2F36", rx=30, sw=3), rect(65, 65, 570, 410, "#DCEBF7", rx=12, sw=0))
    s.ekle(yazi(350, 140, "Yarın", 54, P["lacivert"], kalin=True), ikon("bulut", 230, 260, 130), ikon("kar_tanesi", 160, 390, 70), ikon("kar_tanesi", 300, 400, 70))
    s.ekle(yazi(470, 320, "−3 °C", 76, P["mavi"], kalin=True), yazi(470, 420, "Karlı", 54, kalin=True))
    gi = [("K", "tisort"), ("L", "sort"), ("M", "mont"), ("N", "sandalet")]
    for i, (hh, ik) in enumerate(gi):
        x = 120 + i * 300
        s.ekle(rect(x - 120, 560, 240, 330, P["beyaz"], rx=16, sw=3), ikon_kutu(ik, x, 730, 200, 220), harf(x, 560, hh))
    s.ekle(kisi("yusuf_on_duz", 1400, 990, 700), ad_etiket(1400, 950, "Yusuf"))
    return s


@gorsel
def P33():
    """Gezi listesi (tahtada) ve Kerem'in çantasından çıkanlar."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.35)
    s.ekle(rect(40, 40, 700, 560, "#2F5D50", rx=12, sw=6, extra='style="stroke:#8A5A35"'))
    s.ekle(yazi(390, 120, "Geziye getirin:", 52, P["beyaz"], kalin=True))
    for i, m in enumerate(["Su şişesi", "Yağmurluk", "Öğle yemeği", "Şapka"]):
        s.ekle(yazi(110, 220 + i * 95, "• " + m, 50, P["beyaz"], hiza="sol"))
    s.ekle(rect(790, 40, 770, 120, P["acik_sari"], rx=16, sw=3), yazi(1175, 117, "Kerem'in çantasındakiler", 48, kalin=True))
    es = [("su_matarasi", "Su şişesi"), ("yagmurluk", "Yağmurluk"), ("sapka", "Şapka"), ("akilli_telefon", "Tablet"), ("top_oyuncak", "Top")]
    for i, (ik, a) in enumerate(es):
        x = 870 + (i % 3) * 250; y = 200 + (i // 3) * 360
        s.ekle(rect(x - 122, y, 244, 320, P["beyaz"], rx=14, sw=3), ikon_kutu(ik, x, y + 130, 180, 200), kutu_yazi(x - 122, y + 230, 244, 90, a, 44, kalin=False, pad=0))
    s.ekle(ikon("okul_cantasi", 1410, 1040, 260, capa="alt"))
    s.ekle(kisi("kerem_on_gosteren", 330, 1050, 420, ayna=True), ad_etiket(330, 1010, "Kerem"))
    return s


# ================================================================ OYSS görselleri
@gorsel
def P34():
    """Altı eşya kartı ve iki kutu: Temel ihtiyaç / İstek."""
    W, H = 1600, 1100
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.4)
    es = [("Su", "su_matarasi"), ("Mont", "mont"), ("Bisiklet", "bisiklet"), ("İlaç", "ilac_seti"), ("Tablet oyunu", "akilli_telefon"), ("Ekmek", "ekmek")]
    for i, (a, ik) in enumerate(es):
        x = 40 + i * 258
        s.ekle(rect(x, 40, 240, 330, P["beyaz"], rx=16, sw=3), ikon_kutu(ik, x + 120, 160, 190, 180), kutu_yazi(x, 250, 240, 118, a, 44, kalin=True, pad=4))
    for j, (a, c) in enumerate((("Temel ihtiyaç", P["koyu_yesil"]), ("İstek", P["koyu_turuncu"]))):
        x = 130 + j * 820
        s.ekle(poly([(x, 620), (x + 520, 620), (x + 480, 1040), (x + 40, 1040)], "#E9C99A", sw=3), rect(x - 20, 580, 560, 70, c, rx=10, sw=3), yazi(x + 260, 632, a, 50, P["beyaz"], kalin=True))
    s.ekle(kisi("ece_on_gosteren", 800, 1090, 600), ad_etiket(800, 1050, "Ece"))
    return s


@gorsel
def P35():
    """Yusuf'un gitar çalışma süreleri (dakika, beş gün)."""
    W, H = 1600, 1100
    s = Sahne(W, H); arka(s, "ap_salon", W, H, 0.6)
    s.ekle(kagit(30, 30, 1540, 1040, P["beyaz"]))
    s.ekle(yazi(760, 110, "Yusuf'un Gitar Çalışma Süresi", 52, P["koyu_turuncu"], kalin=True), ikon("gitar", 1420, 110, 150, capa="merkez"))
    s.ekle(cubuk(230, 190, 1290, 680, ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], [20, 30, 0, 40, 30], 50, 10,
                 [P["turuncu"]] * 5, "Süre (dakika)", boy=44))
    return s


@gorsel
def P36():
    """Yusuf'un ihtiyaç haritası: dört dal dolu, beşinci dal '?'."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.5)
    s.ekle(kagit(30, 30, 1240, 1000, P["beyaz"]))
    cx, cy = 650, 540
    dal = [("Beslenme", "corba_kase", -150), ("Barınma", "mustakil_ev", -30), ("Giyinme", "mont", 30), ("Sağlık", "ilac_seti", 150), ("?", None, 90)]
    for a, ik, ang in dal:
        r = 360 if ang != 90 else 330
        x = cx + r * math.cos(math.radians(ang)) * 1.25; y = cy + r * math.sin(math.radians(ang)) * 1.0
        s.ekle(line(cx, cy, x, y, sw=5, color=P["gri"]))
        if ik:
            s.ekle(rect(x - 160, y - 110, 320, 220, "#E4F1DF", rx=20, sw=3), ikon_kutu(ik, x, y - 30, 160, 110), yazi(x, y + 80, a, 46, kalin=True))
        else:
            s.ekle(rect(x - 160, y - 90, 320, 160, P["acik_sari"], rx=20, sw=3), yazi(x, y + 20, "?", 70, P["kirmizi"], kalin=True))
    s.ekle(circle(cx, cy, 190, P["lacivert"], sw=3), kutu_yazi(cx - 185, cy - 110, 370, 220, "Temel İhtiyaçlarım", 44, P["beyaz"], kalin=True, pad=6))
    s.ekle(kisi("yusuf_on_duz", 1430, 1050, 700), ad_etiket(1430, 1010, "Yusuf"))
    return s


@gorsel
def P37():
    """Ece ve Kerem tartışıyor: ilgi ve yetenek aynı mı?"""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_park", W, H, 0.2)
    s.ekle(kisi("ece_on_gosteren", 330, 990, 560), ad_etiket(330, 960, "Ece"))
    s.ekle(kisi("kerem_on_duz", 1270, 990, 560), ad_etiket(1270, 960, "Kerem"))
    s.ekle(balon_yazi(40, 40, 680, 220, 330, 420, "İlgi ve yetenek aynı şeydir.", 48))
    s.ekle(balon_yazi(880, 40, 680, 220, 1270, 420, "Hayır, ikisi farklı şeylerdir.", 48))
    return s


@gorsel
def P38():
    """Mağaza vitrini: fiyat etiketleri; Ece'nin kumbarasında 700 TL."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_sokak", W, H, 0.3)
    s.ekle(rect(40, 40, 1060, 680, "#DCEBF7", rx=10, sw=6, extra='style="stroke:#5E6670"'), rect(40, 40, 1060, 80, P["lacivert"], rx=10, sw=0), yazi(570, 98, "MAĞAZA", 50, P["beyaz"], kalin=True))
    ur = [("mont", "Mont", "400 TL"), ("bot", "Bot", "300 TL"), ("oyuncak_araba", "Oyuncak araba", "350 TL")]
    for i, (ik, a, fi) in enumerate(ur):
        x = 215 + i * 350
        s.ekle(ikon_kutu(ik, x, 330, 260, 260), rect(x - 160, 470, 320, 230, P["beyaz"], rx=14, sw=3), kutu_yazi(x - 160, 475, 320, 120, a, 44, pad=6), yazi(x, 670, fi, 52, P["kirmizi"], kalin=True))
    s.ekle(kisi("ece_on_montlu_bereli", 1340, 1050, 520), ad_etiket(1340, 1010, "Ece"), ikon("kumbara", 1500, 1050, 150, capa="alt"))
    s.ekle(balon_yazi(1130, 60, 450, 300, 1320, 520, "Kumbaramda 700 TL var. Montum yırtıldı.", 46))
    return s


@gorsel
def P39():
    """Kulüp haftalık programı ve Ayşe'nin boş günleri."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_okul_bahce", W, H, 0.35)
    s.ekle(kagit(30, 30, 1130, 1000))
    s.ekle(yazi(595, 115, "Kulüp Programı (15.00 - 16.00)", 50, P["koyu_yesil"], kalin=True))
    rows = [["Gün", "Kulüp"], ["Pazartesi", "Futbol"], ["Salı", "Resim"], ["Çarşamba", "Satranç"], ["Perşembe", "Koro"], ["Cuma", "Bilim"]]
    t, _ = tablo(80, 170, [480, 560], rows, rh=135, boy=48, bas_dolgu=P["koyu_yesil"], bas_h=100)
    s.ekle(t)
    s.ekle(kisi("ayse_on_duz", 1390, 1050, 600), ad_etiket(1390, 1010, "Ayşe"))
    s.ekle(balon_yazi(1180, 50, 400, 300, 1390, 450, "Salı ve perşembe günleri boşum.", 46))
    return s


@gorsel
def P40():
    """Diş hekimi muayenesi: hekim önerisi, Yusuf ve babası."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_hastane", W, H, 0.15)
    s.ekle(kisi("doktor_yan_gosteren", 330, 990, 700), ad_etiket(330, 960, "Diş hekimi"))
    s.ekle(kisi("yusuf_on_duz", 820, 990, 500), ad_etiket(820, 960, "Yusuf"), ikon("dis_fircasi", 940, 760, 140))
    s.ekle(kisi("baba_yan_duz", 1300, 990, 700, ayna=True), ad_etiket(1300, 960, "Baba"))
    s.ekle(balon_yazi(30, 30, 760, 200, 330, 300, "Dişlerini günde iki kez fırçala.", 46))
    s.ekle(balon_yazi(880, 50, 680, 180, 1300, 300, "Şekerli yiyecekleri azaltacağız.", 46))
    return s


@gorsel
def P41():
    """Yusuf'un yıldız çizelgesi: ne kadar severim / ne kadar iyi yaparım (5 yıldız)."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_yatak_oda", W, H, 0.5)
    s.ekle(kagit(30, 30, 1260, 940))
    s.ekle(yazi(660, 110, "Yıldız Çizelgem · Yusuf", 52, P["mor"], kalin=True))
    rows = [["Etkinlik", "Ne kadar severim?", "Ne kadar iyi yaparım?"], ["Basketbol", ("yildiz", 5), ("yildiz", 2)], ["Origami", ("yildiz", 4), ("yildiz", 5)],
            ["Şarkı söylemek", ("yildiz", 1), ("yildiz", 4)], ["Bahçecilik", ("yildiz", 5), ("yildiz", 5)]]
    t, _ = tablo(60, 170, [380, 410, 410], rows, rh=150, boy=46, bas_dolgu=P["mor"], hiza=["sol", "middle", "middle"], bas_h=140)
    s.ekle(t)
    s.ekle(kisi("yusuf_on_gosteren", 1460, 990, 640), ad_etiket(1460, 950, "Yusuf"))
    return s


@gorsel
def P42():
    """Ece'nin yüzme hikâyesi: haziran, temmuz, ağustos."""
    W, H = 1600, 900
    s = Sahne(W, H)
    kare = [("HAZİRAN", "Suya girmekten korktum."), ("TEMMUZ", "Yüzme kursuna başladım."), ("AĞUSTOS", "Yarışta madalya aldım.")]
    for i, (ay, cap) in enumerate(kare):
        x = 20 + i * 530; w = 510
        s.ekle(rect(x, 20, w, 600, "#E8F4FA", sw=3))
        s.ekle(rect(x, 400, w, 220, P["deniz"], sw=0), rect(x, 380, w, 30, "#D9E2E8", sw=0), line(x, 410, x + w, 410, sw=3))
        s.ekle(rect(x, 20, w, 600, "none", sw=3))
        if i == 0:
            s.ekle(kisi("ece_on_uzgun", x + 170, 400, 330))
        elif i == 1:
            s.ekle(kisi("ece_on_duz", x + 150, 400, 330), kisi("ogrt_k_yan_gosteren", x + 380, 400, 360, ayna=True))
        else:
            s.ekle(kisi("ece_on_mutlu", x + 200, 400, 330), ikon("kupa", x + 400, 390, 150, capa="alt"))
        s.ekle(rect(x + 20, 40, 250, 70, P["lacivert"], rx=12, sw=0), yazi(x + 145, 90, ay, 44, P["beyaz"], kalin=True))
        s.ekle(rect(x, 640, w, 220, P["beyaz"], rx=12, sw=3), kutu_yazi(x, 640, w, 220, cap, 46))
    return s


@gorsel
def P43():
    """Sınıfımızın hobileri: resimli grafik, 1 simge = 2 öğrenci."""
    W, H = 1600, 1060
    s = Sahne(W, H); arka(s, "ap_sinif", W, H, 0.6)
    s.ekle(kagit(30, 30, 1540, 1000, P["beyaz"]))
    s.ekle(yazi(800, 115, "Sınıfımızın Hobileri (4-C)", 54, P["koyu_yesil"], kalin=True))
    satir = [("Kitap okumak", "kitap_acik", 3), ("Futbol", "futbol_topu", 4), ("Resim", "boya_paleti", 2), ("Müzik", "gitar", 3)]
    for i, (a, ik, n) in enumerate(satir):
        y = 180 + i * 170
        s.ekle(rect(60, y, 1480, 155, "#F3F6FA" if i % 2 else P["beyaz"], rx=10, sw=2))
        s.ekle(ikon_kutu(ik, 125, y + 78, 100, 110), yazi(200, y + 95, a, 46, kalin=True, hiza="sol"), line(560, y + 10, 560, y + 145, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(insan_simge(660 + j * 130, y + 65, 40, renk=P["yesil"]))
    s.ekle(rect(560, 880, 880, 100, P["acik_sari"], rx=16, sw=3), insan_simge(650, 920, 34, renk=P["yesil"]), yazi(720, 948, "= 2 öğrenci", 50, kalin=True, hiza="sol"))
    return s


@gorsel
def P44():
    """Ev kesiti: K yatak, L mutfak masası, M giysi dolabı, N ilaç dolabı."""
    W, H = 1600, 1080
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EAF4FB", sw=0))
    s.ekle(poly([(60, 300), (800, 40), (1540, 300)], "#C9574F", sw=4))
    s.ekle(rect(100, 300, 1400, 740, "#FFF7EA", sw=5), line(800, 300, 800, 1040, sw=5), line(100, 670, 1500, 670, sw=5))
    s.ekle(ikon("yatak_yan", 450, 650, 230, capa="alt"), ikon("yemek_masasi_yan", 1150, 650, 220, capa="alt"), ikon("meyve_sepeti", 1150, 470, 80, capa="alt") if False else "")
    s.ekle(rect(300, 760, 260, 270, P["acik_kahve"], rx=6, sw=3), line(430, 760, 430, 1030, sw=3), circle(415, 900, 6, K, sw=0), circle(445, 900, 6, K, sw=0), ikon("tisort", 640, 1020, 110, capa="alt"))
    s.ekle(rect(1060, 760, 200, 170, P["beyaz"], rx=6, sw=3), rect(1140, 790, 40, 110, P["kirmizi"], sw=0), rect(1105, 825, 110, 40, P["kirmizi"], sw=0), ikon("ilac_seti", 1360, 1030, 120, capa="alt"))
    s.ekle(harf(450, 360, "K"), harf(1150, 360, "L"), harf(430, 720, "M"), harf(1160, 720, "N"))
    return s


@gorsel
def P45():
    """Kerem'in okul sonrası saatleri (16.00-21.00)."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_salon", W, H, 0.45)
    s.ekle(kagit(30, 30, 1180, 940))
    s.ekle(yazi(620, 115, "Kerem'in Okul Sonrası", 52, P["lacivert"], kalin=True))
    rows = [["Saat", "Ne yapıyor?"], ["16.00 - 19.00", "Futbol oynuyor"], ["19.00 - 20.00", "Akşam yemeği"], ["20.00 - 21.00", "Televizyon izliyor"], ["21.00", "Uyuyor"]]
    t, yb = tablo(60, 170, [460, 660], rows, rh=130, boy=48, bas_h=100)
    s.ekle(t, rect(60, yb + 40, 1120, 110, "#FBE3E1", rx=14, sw=3), yazi(620, yb + 110, "Ödev: Yapılmadı", 50, P["kirmizi"], kalin=True))
    s.ekle(kisi("kerem_on_duz", 1400, 990, 680), ad_etiket(1400, 950, "Kerem"), ikon("futbol_topu", 1530, 990, 100, capa="alt"))
    return s


@gorsel
def P46():
    """Yetenek gösterisi kayıt listesi: ad, yetenek, süre."""
    W, H = 1600, 1000
    s = Sahne(W, H); arka(s, "ap_sahne", W, H, 0.35)
    s.ekle(kagit(30, 30, 1200, 940))
    s.ekle(yazi(630, 115, "Yetenek Gösterisi Kayıt Listesi", 50, P["kirmizi"], kalin=True))
    rows = [["Ad", "Göstereceği yetenek", "Süre"], ["Ece", "Jimnastik", "3 dakika"], ["Kerem", "Sihirbazlık", "4 dakika"], ["Ayşe", "Şiir okuma", "2 dakika"], ["Yusuf", "Gitar çalma", "5 dakika"]]
    t, yb = tablo(60, 170, [260, 520, 360], rows, rh=125, boy=48, bas_dolgu=P["kirmizi"], bas_h=130)
    s.ekle(t, yazi(630, yb + 90, "Gösteri en fazla 15 dakika sürecek.", 46, P["koyu_gri"], kalin=True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1420, 990, 720, ayna=True), ad_etiket(1420, 950, "Öğretmen"))
    return s


if __name__ == "__main__":
    calistir(sys.argv[1:] or None)
