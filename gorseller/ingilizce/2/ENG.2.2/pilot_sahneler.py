"""ENG.2.2 pilot görselleri (19.12.2026). Her görsel setin (test + OYSS) yalnız bir sorusunda kullanılır.
Bütün yazılar kodla, DejaVu Sans, en küçük ~44 birim (1600 genişlik) yazılır.
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot_ortak import *

K = "ENG.2.2_"
W, H = 1600, 1000

# Renkler (soruda adı geçen renkler net olsun)
R = dict(red="#D9302C", blue="#2F6FD0", yellow="#F5C518", green="#3BA346", orange="#F28C1E",
         purple="#8B4FC0", pink="#F48FBF", brown="#8B5A2B", black="#2A2A2A", white="#FFFFFF", grey="#9AA3AD")

# ------------------------------------------------------------------ çizim yardımcıları
def sira(x, y, w, h=26, bacak=200):
    """Sıra/masa: üst yüzey sol üstü (x,y)."""
    return (rect(x, y, w, h, P["ahsap"], rx=6, sw=3) + rect(x + 20, y + h, 20, bacak, P["kahve"], sw=2.5)
            + rect(x + w - 40, y + h, 20, bacak, P["kahve"], sw=2.5))

def kurşun(x, y, l, renk, aci=0, k=26):
    """Kurşun kalem: (x,y) arka uç, l uzunluk, aci derece."""
    g = (rect(0, -k / 2, l * 0.78, k, renk, rx=3, sw=2.5) + rect(-k * 0.5, -k / 2, k * 0.6, k, "#F4A6B8", rx=4, sw=2.5)
         + rect(0, -k / 2, k * 0.25, k, "#C9CDD2", sw=2)
         + poly([(l * 0.78, -k / 2), (l, 0), (l * 0.78, k / 2)], P["ahsap"], sw=2.5)
         + poly([(l * 0.93, -k * 0.16), (l, 0), (l * 0.93, k * 0.16)], "#333333", sw=1))
    return f'<g transform="translate({f(x)},{f(y)}) rotate({aci})">{g}</g>'

def boya(x, y, l, renk, aci=-90, k=34):
    """Mum boya: (x,y) alt uç; varsayılan dik."""
    g = (rect(0, -k / 2, l * 0.8, k, renk, rx=4, sw=2.5) + rect(l * 0.18, -k / 2, l * 0.42, k, "#FFFFFF", sw=2)
         + poly([(l * 0.8, -k / 2), (l, -k * 0.12), (l, k * 0.12), (l * 0.8, k / 2)], renk, sw=2.5))
    return f'<g transform="translate({f(x)},{f(y)}) rotate({aci})">{g}</g>'

def kitap(x, y, w, h, renk, yazi_=None, boy=34):
    """Kapalı kitap önden (sol üst x,y)."""
    o = rect(x, y, w, h, renk, rx=6, sw=3) + rect(x, y, w * 0.12, h, "#000000", rx=0, sw=0, extra='opacity="0.15"')
    o += line(x + w * 0.12, y, x + w * 0.12, y + h, sw=2.5)
    if yazi_: o += yazi(x + w * 0.56, y + h / 2 + boy * 0.35, yazi_, boy, "#FFFFFF", True)
    return o

def kitap_sirt(x, yb, w, h, renk):
    """Rafta dik kitap sırtı (alt orta x, taban yb)."""
    return rect(x - w / 2, yb - h, w, h, renk, rx=4, sw=2.5) + line(x - w / 2 + 6, yb - h * 0.82, x + w / 2 - 6, yb - h * 0.82, sw=2, color="#FFFFFF")

def defter(x, y, w, h, renk):
    o = rect(x, y, w, h, renk, rx=6, sw=3)
    for i in range(6):
        o += circle(x + 14, y + 20 + i * (h - 40) / 5, 6, "#FFFFFF", sw=2)
    o += rect(x + w * 0.3, y + h * 0.18, w * 0.55, h * 0.18, "#FFFFFF", rx=4, sw=2)
    return o

def silgi(cx, cy, w=110, renk="#F4A6B8"):
    return rect(cx - w / 2, cy - w * 0.22, w * 0.55, w * 0.44, renk, rx=6, sw=2.5) + rect(cx + w * 0.05, cy - w * 0.22, w * 0.45, w * 0.44, P["mavi"], rx=6, sw=2.5)

def cetvel(x, y, w, h=50):
    o = rect(x, y, w, h, P["sari"], rx=4, sw=2.5)
    for i in range(1, int(w / 22)):
        o += line(x + i * 22, y, x + i * 22, y + (h * 0.45 if i % 5 == 0 else h * 0.25), sw=2)
    return o

def canta(cx, yb, h, renk, cep=None):
    """Kodla sırt çantası (alt orta)."""
    w = h * 0.8; x = cx - w / 2; y = yb - h
    o = path(f"M{f(cx-w*0.22)},{f(y+h*0.12)} Q{f(cx)},{f(y-h*0.12)} {f(cx+w*0.22)},{f(y+h*0.12)}", "none", sw=10).replace(f'stroke="{P["kontur"]}"', f'stroke="{P["kontur"]}"')
    o += rect(x, y + h * 0.08, w, h * 0.92, renk, rx=w * 0.22, sw=3.5)
    o += rect(x + w * 0.16, y + h * 0.52, w * 0.68, h * 0.36, renk, rx=w * 0.1, sw=3)
    o += rect(x + w * 0.16, y + h * 0.52, w * 0.68, h * 0.36, "#FFFFFF", rx=w * 0.1, sw=0, extra='opacity="0.25"')
    o += line(x + w * 0.22, y + h * 0.62, x + w * 0.78, y + h * 0.62, sw=3)
    return o

def kalem_kutusu(cx, cy, w, renk):
    h = w * 0.42
    o = rect(cx - w / 2, cy - h / 2, w, h, renk, rx=h * 0.4, sw=3.5)
    o += line(cx - w * 0.4, cy - h * 0.1, cx + w * 0.4, cy - h * 0.1, sw=3)
    o += circle(cx + w * 0.38, cy - h * 0.1, 8, "#C9CDD2", sw=2)
    return o

def balon_r(cx, cy, r, renk, ip=180):
    """Renkli uçan balon; ipin ucu (cx, cy+r*1.2+ip)."""
    o = line(cx, cy + r * 1.2, cx + 6, cy + r * 1.2 + ip, sw=2.5)
    o += ellipse(cx, cy, r, r * 1.2, renk, sw=3) + poly([(cx - 10, cy + r * 1.22), (cx + 10, cy + r * 1.22), (cx, cy + r * 1.08)], renk, sw=2)
    o += ellipse(cx - r * 0.35, cy - r * 0.45, r * 0.18, r * 0.28, "#FFFFFF", sw=0)
    return o

def tablet(cx, cy, w, ekran="#BFDCEF"):
    h = w * 0.72
    return rect(cx - w / 2, cy - h / 2, w, h, "#2F3640", rx=18, sw=3) + rect(cx - w / 2 + 16, cy - h / 2 + 16, w - 32, h - 32, ekran, rx=6, sw=0) + circle(cx + w / 2 - 9, cy, 4, "#777", sw=0)

def pencere(x, y, w, h, acik=False, dis="#BFE3F5", kar=False):
    o = rect(x - 12, y - 12, w + 24, h + 24, "#FFFFFF", rx=4, sw=3.5)
    o += rect(x, y, w, h, dis, sw=3)
    if kar:
        o += rect(x, y + h * 0.75, w, h * 0.25, "#FFFFFF", sw=0)
        for i in range(16): o += circle(x + 20 + (i * 67) % (w - 30), y + 25 + (i * 41) % (h * 0.6), 11, "#FFFFFF", sw=1.5)
    if acik:
        o += poly([(x + w / 2, y), (x + w / 2 - w * 0.3, y + 18), (x + w / 2 - w * 0.3, y + h - 18), (x + w / 2, y + h)], "#DDEFFA", sw=3)
        o += poly([(x + w / 2, y), (x + w / 2 + w * 0.3, y + 18), (x + w / 2 + w * 0.3, y + h - 18), (x + w / 2, y + h)], "#DDEFFA", sw=3)
    else:
        o += line(x + w / 2, y, x + w / 2, y + h, sw=6, color="#FFFFFF") + line(x, y + h / 2, x + w, y + h / 2, sw=6, color="#FFFFFF")
        o += rect(x, y, w, h, "none", sw=3)
    return o

def kapi(x, yb, w=240, h=480, acik=False):
    y = yb - h
    if not acik:
        return parca("kapi_on", x + w / 2, yb, yukseklik=h)
    o = rect(x, y, w, h, "#3A3A3A", sw=3.5)
    o += poly([(x, y), (x - w * 0.42, y + 30), (x - w * 0.42, yb + 18), (x, yb)], "#B9773F", sw=3.5)
    o += circle(x - w * 0.34, y + h * 0.55, 8, "#E3C79B", sw=2)
    return o

def tahta(x, y, w, h, satir=None, boy=52):
    o = rect(x - 12, y - 12, w + 24, h + 24, "#9C6B3F", rx=6, sw=3) + rect(x, y, w, h, "#3F6B4F", sw=3)
    if satir:
        for i, t in enumerate(satir):
            o += yazi(x + w / 2, y + h / 2 + (i - (len(satir) - 1) / 2) * boy * 1.3 + boy * 0.35, t, boy, "#FFFFFF", True)
    return o

def duvar_zemin(s, w=W, h=H, duvar="#F5EEDC", zemin="#E3CFA6", z=760):
    s.ekle(rect(0, 0, w, z, duvar, sw=0), rect(0, z, w, h - z, zemin, sw=0), line(0, z, w, z, sw=3))

def kart(cx, cy, w, h, renk, metin=None, boy=44):
    o = rect(cx - w / 2, cy - h / 2, w, h, renk, rx=12, sw=3.5)
    if metin: o += yazi(cx, cy + boy * 0.35, metin, boy, "#FFFFFF" if renk not in (R["yellow"], R["white"], "#FFFFFF") else YAZI, True)
    return o

def ad_etiketi(x, y, ad, boy=44):
    return etiket(x, y, ad, boy, P["acik_sari"])

def projektor(cx, cy, w):
    h = w * 0.42
    return (rect(cx - w / 2, cy - h / 2, w, h, "#E6E8EB", rx=14, sw=3.5) + circle(cx + w * 0.25, cy, h * 0.32, "#5E6670", sw=3)
            + circle(cx + w * 0.25, cy, h * 0.16, "#BFDCEF", sw=2) + rect(cx - w * 0.4, cy - h * 0.25, w * 0.3, h * 0.12, "#A7AFB8", sw=0)
            + rect(cx - w * 0.4, cy - h * 0.05, w * 0.3, h * 0.12, "#A7AFB8", sw=0))

def kutu_numara(cx, cy, n, boy=46):
    return numara(cx, cy, n, 36, P["acik_sari"], boy)

# ------------------------------------------------------------------ P01 geç kalan Kerem kapıyı çalıyor
def P01():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=250)
    s.ekle(rect(0, 0, 330, H, "#EFE6D2", sw=0), line(330, 0, 330, H, sw=3))
    s.ekle(kapi(40, 930, 250, 520, acik=True))
    s.ekle(parca("kerem_yan_kapi_calan", 150, 950, yukseklik=390))
    s.ekle(kisi("ogrt_k_yan_duz", 900, 950, 560, ayna=True))
    s.ekle(parca("ayse_yan_oturan", 1200, 990, yukseklik=330, ayna=True), parca("yusuf_yan_oturan", 1440, 990, yukseklik=330, ayna=True))
    o, w, h = balon(560, 150, "Good morning, children!", 46, 520, kuyruk=(880, 950 - 560 * 0.86))
    s.ekle(o)
    kx, ky = bas_konum("kerem", 150, 950, 390)
    s.ekle(soru_balonu(70, 250, 220, 120, kuyruk=(170, ky - 10)))
    s.ekle(saat(1450, 120, 80, 9, 10))
    return kaydet(s, K + "P01")

# ------------------------------------------------------------------ P02 öğretmen: Open your books
def P02():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=-120, olcek=1.15)
    s.ekle(kisi("ogrt_k_yan_gosteren", 330, 960, 580))
    s.ekle(parca("ece_yan_oturan", 1000, 990, yukseklik=340, ayna=True), parca("kerem_yan_oturan", 1440, 990, yukseklik=340, ayna=True))
    s.ekle(sira(650, 780, 290, bacak=190), sira(1090, 780, 290, bacak=190))
    s.ekle(kitap(720, 730, 130, 50, R["red"]), kitap(1160, 730, 130, 50, R["green"]))
    tx, ty = bas_konum("ogrt_k", 330, 960, 580)
    o, w, h = balon(420, 90, "Open your books, please!", 48, 620, kuyruk=(370, ty - 10))
    s.ekle(o)
    return kaydet(s, K + "P02")

# ------------------------------------------------------------------ P03 sıranın üstündeki eşyalar (sayma)
def P03():
    s = Sahne(W, 900)
    duvar_zemin(s, h=900, z=640)
    s.ekle(rect(80, 520, 1440, 50, P["ahsap"], rx=10, sw=3.5), rect(130, 570, 40, 240, P["kahve"], sw=3), rect(1430, 570, 40, 240, P["kahve"], sw=3))
    # masa üstü (kuşbakışı şerit)
    s.ekle(rect(80, 110, 1440, 420, "#EBD3A8", rx=18, sw=3.5))
    s.ekle(kalem_kutusu(270, 210, 300, R["purple"]))
    for i, (renk, a) in enumerate([(R["red"], 0), (R["blue"], 0), (R["green"], 0), (R["yellow"], 0)]):
        s.ekle(kurşun(520, 170 + i * 70, 420, renk, a))
    s.ekle(silgi(1100, 200, 150), silgi(1300, 260, 150, "#BFE3B4"))
    s.ekle(cetvel(560, 440, 600, 56))
    s.ekle(defter(1180, 330, 280, 170, R["orange"]))
    s.ekle(parca("ece_on_gosteren", 1480, 990, yukseklik=330) if False else "")
    s.ekle(etiket(800, 700, "Ece's desk", 48, P["acik_sari"]))
    return kaydet(s, K + "P03")

# ------------------------------------------------------------------ P04 dört çocuk, dört çanta
def P04():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=120, olcek=1.2)
    kisiler = [("ece_on_duz", "Ece", R["pink"]), ("kerem_on_duz", "Kerem", R["green"]), ("ayse_on_duz", "Ayşe", R["purple"]), ("yusuf_on_duz", "Yusuf", R["blue"])]
    for i, (ad, n, rk) in enumerate(kisiler):
        x = 190 + i * 390
        s.ekle(kisi(ad, x, 900, 440 if ad.startswith(("ayse", "yusuf")) else 400))
        s.ekle(canta(x + 150, 905, 190, rk))
        s.ekle(ad_etiketi(x + 40, 955, n, 46))
    return kaydet(s, K + "P04")

# ------------------------------------------------------------------ P05 eşya tablosu
def P05():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFF9EC", rx=20, sw=4))
    s.ekle(yazi(800, 105, "OUR SCHOOL THINGS", 60, P["lacivert"], True))
    veri = [("ece", "Ece", "pink", "blue"), ("kerem", "Kerem", "blue", "blue"), ("ayse", "Ayşe", "yellow", "red"), ("yusuf", "Yusuf", "green", "blue")]
    rows = []
    for ad, n, b, k in veri:
        rows.append([lambda x, y, w, h, ad=ad, n=n: yuz(ad, x + 85, y + h / 2, h * 0.36) + yazi(x + 175, y + h / 2 + 17, n, 48, kalin=True, hiza="start"), b, k])
    o, th = tablo(150, 150, [480, 400, 420], 180, ["Name", "Bag", "Pencil case"], rows, boy=50, bas_h=100)
    s.ekle(o)
    return kaydet(s, K + "P05")

# ------------------------------------------------------------------ P06 sütun grafiği: sevilen renkler
def P06():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=-150, olcek=1.1)
    veri = [("red", 6), ("blue", 8), ("green", 4), ("yellow", 5), ("purple", 3)]
    def ciz(fig, ax):
        ax.bar([a for a, _ in veri], [b for _, b in veri], color=[R[a] for a, _ in veri], edgecolor="#3A3A3A", linewidth=2.5)
        ax.set_yticks(range(0, 10)); ax.set_ylim(0, 9)
        ax.grid(axis="y", color="#CCCCCC"); ax.set_axisbelow(True)
        ax.set_title("Our favourite colours", fontsize=30, fontweight="bold", pad=14)
        ax.set_ylabel("pupils", fontsize=27)
        ax.tick_params(labelsize=27)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    import matplotlib; matplotlib.rcParams["font.size"] = 27
    uri, (gw, gh) = grafik_png(ciz, 9, 6.6, 200)
    w = 1060; h = w * gh / gw
    s.ekle(rect(40, 30, w + 40, h + 40, "#FFFFFF", rx=14, sw=4), gomulu_resim(uri, 60, 50, w, h))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1330, 980, 600, ayna=True))
    return kaydet(s, K + "P06")

# ------------------------------------------------------------------ P07 resimli tablo: kutudaki boyalar
def P07():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F3F8FC", rx=20, sw=4))
    s.ekle(yazi(800, 105, "Crayons in our box", 60, P["lacivert"], True))
    veri = [("red", 5), ("blue", 3), ("green", 2), ("yellow", 4)]
    for i, (rn, n) in enumerate(veri):
        y = 160 + i * 200
        s.ekle(rect(80, y, 1440, 180, "#FFFFFF", rx=12, sw=3))
        s.ekle(rect(80, y, 320, 180, R[rn], rx=12, sw=3))
        s.ekle(yazi(240, y + 108, rn, 58, "#FFFFFF" if rn not in ("yellow",) else YAZI, True))
        for j in range(n):
            s.ekle(boya(490 + j * 120, y + 165, 150, R[rn]))
    return kaydet(s, K + "P07")

# ------------------------------------------------------------------ P08 üç çocuk, üç yönerge
def P08():
    s = Sahne(W, 820)
    pw, ph = 513, 780
    poz = [(20, 20), (543, 20), (1066, 20)]
    def ic_duvar():
        return [rect(0, 0, pw, ph, "#F5EEDC", sw=0), rect(0, 620, pw, 160, "#E3CFA6", sw=0), line(0, 620, pw, 620, sw=3)]
    icler = [
        ic_duvar() + [tahta(60, 60, 390, 200), parca("ece_on_gosteren", 260, 740, yukseklik=520)],
        ic_duvar() + [pencere(60, 70, 300, 210), sira(40, 520, 250, bacak=110), parca("yusuf_yan_oturan", 360, 740, yukseklik=420, ayna=True)],
        ic_duvar() + [kapi(260, 690, 210, 470, acik=True), parca("ayse_yan_kapi_calan", 130, 740, yukseklik=440)],
    ]
    for i, ((x, y), ic) in enumerate(zip(poz, icler)):
        panel(s, x, y, pw, ph, ic)
        s.ekle(numara(x + 50, y + 50, i + 1, 36, P["acik_sari"], 46))
    return kaydet(s, K + "P08")

# ------------------------------------------------------------------ P09 karışık sıralı üç resim
def P09():
    s = Sahne(W, 900)
    s.ekle(rect(20, 20, 1560, 130, P["acik_sari"], rx=16, sw=3.5))
    s.ekle(yazi(800, 105, "Take out your book. Open it. Write.", 50, kalin=True))
    pw, ph = 500, 700
    for i in range(3):
        x = 30 + i * 523; y = 180
        ic = [rect(0, 0, pw, ph, "#F5EEDC", sw=0), rect(0, 520, pw, 180, "#E3CFA6", sw=0)]
        ic += [rect(20, 420, 460, 30, P["ahsap"], rx=6, sw=3), rect(50, 450, 22, 250, P["kahve"], sw=2), rect(430, 450, 22, 250, P["kahve"], sw=2)]
        if i == 0:   # yazıyor
            ic += [parca("kitap_acik", 250, 425, yukseklik=150), kurşun(220, 330, 150, R["red"], 40)]
        if i == 1:   # çantadan çıkarıyor
            ic += [canta(250, 420, 230, R["green"]), kitap(170, 150, 160, 70, R["blue"]), ok(250, 240, 250, 140, P["kirmizi"], k=8)]
        if i == 2:   # açık kitap, kalem yok
            ic += [parca("kitap_acik", 250, 425, yukseklik=150)]
            ic += [canta(80, 420, 0.01, R["green"])] if False else []
        panel(s, x, y, pw, ph, ic)
        s.ekle(numara(x + 50, y + 50, i + 1, 36, P["acik_sari"], 46))
    return kaydet(s, K + "P09")

# ------------------------------------------------------------------ P10 pencere yerine kapı
def P10():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(tahta(560, 90, 520, 300))
    s.ekle(pencere(1230, 120, 300, 300, acik=True))
    s.ekle(kapi(170, 900, 250, 520, acik=True))
    s.ekle(parca("yusuf_yan_kapi_calan", 260, 960, yukseklik=430, ayna=True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 950, 960, 590))
    s.ekle(parca("ece_yan_oturan", 1350, 990, yukseklik=330, ayna=True))
    tx, ty = bas_konum("ogrt_k", 950, 960, 590)
    o, w, h = balon(1010, 470, "Close the window, please!", 46, 520, kuyruk=(975, ty + 10))
    s.ekle(o)
    return kaydet(s, K + "P10")

# ------------------------------------------------------------------ P11 okul alışveriş listesi
def P11():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EAF2F8", sw=0))
    s.ekle(rect(0, 760, W, 240, "#D9C7A6", sw=0), line(0, 760, W, 760, sw=3))
    # raf
    s.ekle(rect(900, 80, 660, 600, "#E3C79B", rx=8, sw=3.5))
    for k in range(3): s.ekle(rect(900, 260 + k * 190, 660, 22, P["kahve"], sw=2.5))
    for j, rk in enumerate([R["red"], R["blue"], R["green"], R["orange"], R["purple"]]): s.ekle(defter(930 + j * 125, 120, 105, 140, rk))
    for j in range(4): s.ekle(cetvel(930 + j * 150, 230, 130, 30))
    s.ekle(parca("boya_kalemi", 1030, 450, yukseklik=150), parca("boya_kalemi", 1180, 450, yukseklik=150), parca("kalemlik", 1420, 450, yukseklik=130))
    s.ekle(silgi(980, 620, 120), silgi(1130, 620, 120), parca("okul_cantasi", 1420, 640, yukseklik=170))
    # liste
    s.ekle(rect(60, 40, 560, 680, "#FFFDF5", rx=10, sw=4), rect(60, 40, 560, 110, P["mavi"], rx=10, sw=4))
    s.ekle(yazi(340, 115, "SCHOOL LIST", 54, "#FFFFFF", True))
    for i, t in enumerate(["2 notebooks", "1 ruler", "1 eraser", "6 crayons", "1 bag"]):
        y = 230 + i * 105
        s.ekle(rect(100, y - 42, 46, 46, "#FFFFFF", rx=6, sw=3), yazi(180, y, t, 50, hiza="start"))
    s.ekle(parca("ece_yan_duz", 720, 960, yukseklik=420), kisi("anne_yan_duz", 560, 960, 600) if False else "")
    return kaydet(s, K + "P11")

# ------------------------------------------------------------------ P12 kırtasiye rafı, Ece'nin notu
def P12():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#FDF3E4", sw=0), rect(0, 800, W, 200, "#D9C7A6", sw=0), line(0, 800, W, 800, sw=3))
    s.ekle(rect(560, 140, 1000, 470, "#E3C79B", rx=8, sw=3.5), rect(540, 600, 1040, 40, P["kahve"], rx=6, sw=3))
    setler = [(R["blue"], R["red"]), (R["red"], R["yellow"]), (R["blue"], R["yellow"])]
    for i, (kk, cc) in enumerate(setler):
        cx = 730 + i * 330
        s.ekle(kalem_kutusu(cx, 420, 250, kk), cetvel(cx - 130, 520, 260, 52) .replace(P["sari"], cc))
        s.ekle(kutu_numara(cx, 230, i + 1))
    s.ekle(kisi("esnaf_on_duz", 1400, 140, 0.01) if False else "")
    # not kâğıdı
    s.ekle(rect(40, 60, 460, 330, "#FFF4C2", rx=6, sw=3.5), circle(270, 75, 12, P["kirmizi"], sw=2))
    s.ekle(yazi(270, 150, "Buy:", 52, P["koyu_turuncu"], True))
    s.ekle(yazi(70, 230, "a blue pencil case", 44, hiza="start"), yazi(70, 310, "a yellow ruler", 44, hiza="start"))
    s.ekle(parca("ece_yan_duz", 330, 980, yukseklik=430))
    s.ekle(kisi("anne_yan_duz", 140, 980, 580))
    return kaydet(s, K + "P12")

# ------------------------------------------------------------------ sınıf krokisi yardımcıları
def kroki_cerceve(s, x0=120, y0=60, w=1360, h=880):
    s.ekle(rect(x0, y0, w, h, "#F7F2E7", rx=6, sw=6))
    return x0, y0, w, h

def kroki_sira(cx, cy, ad=None, boy=44, renk="#E3C79B"):
    o = rect(cx - 120, cy - 45, 240, 90, renk, rx=8, sw=3)
    if ad: o += yazi(cx, cy + boy * 0.36, ad, boy, kalin=True)
    return o

# ------------------------------------------------------------------ P13 sınıf krokisi: çöp kutusu
def P13():
    s = Sahne(W, 1000)
    x0, y0, w, h = kroki_cerceve(s)
    s.ekle(rect(500, 70, 600, 70, "#3F6B4F", sw=3), yazi(800, 124, "BOARD", 46, "#FFFFFF", True))
    s.ekle(rect(620, 190, 360, 110, "#C99B6A", rx=8, sw=3), yazi(800, 262, "TEACHER", 44, kalin=True))
    s.ekle(rect(105, 700, 30, 200, "#8A5A35", sw=3), yazi(200, 690, "DOOR", 44, kalin=True))
    s.ekle(circle(230, 860, 55, P["yesil"], sw=3), yazi(330, 875, "BIN", 44, kalin=True))
    s.ekle(rect(1465, 300, 30, 360, "#BFE3F5", sw=3), yazi(1340, 480, "WINDOW", 44, kalin=True))
    for r in range(3):
        for c in range(2):
            s.ekle(kroki_sira(620 + c * 380, 420 + r * 170))
    s.ekle(yuz("kerem", 1000, 760, 55))
    s.ekle(etiket(1000, 860, "Kerem", 44, P["acik_sari"]))
    return kaydet(s, K + "P13")

# ------------------------------------------------------------------ P14 oturma krokisi
def P14():
    s = Sahne(W, 1000)
    x0, y0, w, h = kroki_cerceve(s)
    s.ekle(rect(500, 70, 600, 70, "#3F6B4F", sw=3), yazi(800, 124, "BOARD", 46, "#FFFFFF", True))
    s.ekle(rect(105, 610, 30, 220, "#8A5A35", sw=3), yazi(160, 590, "DOOR", 44, kalin=True, hiza="start"))
    s.ekle(rect(1465, 380, 30, 180, "#BFE3F5", sw=3), yazi(1440, 350, "WINDOW", 44, kalin=True, hiza="end"))
    adlar = [["Ece", "Deniz", "Ayşe"], ["Yusuf", "Arda", "Kerem"]]
    for r in range(2):
        for c in range(3):
            s.ekle(kroki_sira(400 + c * 450 + (0 if c == 2 else 0), 470 + r * 250, adlar[r][c], 46))
    s.ekle(rect(620, 830, 360, 90, "#C99B6A", rx=8, sw=3), yazi(800, 890, "TEACHER", 44, kalin=True))
    return kaydet(s, K + "P14")

# ------------------------------------------------------------------ P15 Ece'nin elindeki tablet
def P15():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=-100, olcek=1.1)
    s.ekle(parca("akilli_tahta", 330, 520, yukseklik=330))
    s.ekle(sira(880, 760, 300, bacak=200), parca("bilgisayar", 1000, 765, yukseklik=190))
    s.ekle(parca("kerem_yan_oturan", 1270, 990, yukseklik=340, ayna=True))
    s.ekle(parca("ece_yan_oturan", 620, 990, yukseklik=340))
    s.ekle(tablet(735, 760, 120))
    s.ekle(kisi("ogrt_k_yan_gosteren", 150, 990, 560))
    tx, ty = bas_konum("ogrt_k", 150, 990, 560)
    o, w, h = balon(260, 110, "Ece, what's this?", 48, 500, kuyruk=(180, ty - 5))
    s.ekle(o)
    ex, ey = bas_konum("ece", 620, 990, 340)
    s.ekle(soru_balonu(560, 420, 200, 110, kuyruk=(630, ey - 5)))
    return kaydet(s, K + "P15")

# ------------------------------------------------------------------ P16 numaralı cihazlar, film günü
def P16():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(rect(80, 60, 700, 440, "#FFFFFF", sw=4), yazi(430, 300, "FILM TIME!", 60, P["koyu_gri"], True))
    s.ekle(rect(850, 520, 700, 30, P["ahsap"], rx=6, sw=3), rect(880, 550, 26, 330, P["kahve"], sw=2.5), rect(1495, 550, 26, 330, P["kahve"], sw=2.5))
    s.ekle(parca("hesap_makinesi", 960, 520, yukseklik=210), projektor(1200, 460, 220), parca("saat_duvar", 1420, 520, yukseklik=190))
    for i, x in enumerate([960, 1200, 1420]): s.ekle(kutu_numara(x, 600 + 0, [2, 1, 3][i]))
    s.ekle(kisi("ogrt_k_yan_duz", 640, 980, 580))
    s.ekle(parca("kerem_yan_oturan", 260, 1000, yukseklik=300), parca("ayse_yan_oturan", 430, 1000, yukseklik=300))
    return kaydet(s, K + "P16")

# ------------------------------------------------------------------ P17 renk karıştırma
def P17():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=200, olcek=1.1)
    s.ekle(rect(80, 70, 900, 330, "#FFFFFF", rx=18, sw=4))
    s.ekle(circle(230, 230, 95, R["red"], sw=3), yazi(230, 380, "red", 46, kalin=True))
    s.ekle(yazi(395, 255, "+", 90, kalin=True))
    s.ekle(circle(560, 230, 95, R["yellow"], sw=3), yazi(560, 380, "yellow", 46, kalin=True))
    s.ekle(yazi(725, 255, "=", 90, kalin=True))
    s.ekle(circle(880, 230, 80, "#FFFFFF", sw=4), yazi(880, 262, "?", 90, kalin=True))
    s.ekle(parca("tuval_sovale", 1220, 960, yukseklik=520))
    s.ekle(parca("ece_yan_duz", 860, 980, yukseklik=430))
    s.ekle(parca("boya_paleti", 1450, 990, yukseklik=200))
    return kaydet(s, K + "P17")

# ------------------------------------------------------------------ P18 duyamayan Yusuf
def P18():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(pencere(1080, 90, 440, 330))
    s.ekle(parca("kamyon", 1300, 400, yukseklik=150))
    s.ekle(yazi(1300, 205, "BRRRM!", 56, P["kirmizi"], True, beyaz_kenar=True))
    s.ekle(tahta(70, 80, 520, 300))
    s.ekle(kisi("ogrt_k_yan_gosteren", 330, 960, 580))
    s.ekle(parca("ece_yan_oturan", 860, 990, yukseklik=330, ayna=True), parca("yusuf_yan_oturan", 1340, 990, yukseklik=350, ayna=True))
    tx, ty = bas_konum("ogrt_k", 330, 960, 580)
    o, w, h = balon(420, 430, "Take out your crayons.", 46, 460, kuyruk=(360, ty - 5))
    s.ekle(o)
    yx, yy = bas_konum("yusuf", 1340, 990, 350)
    s.ekle(soru_balonu(1150, 470, 200, 110, kuyruk=(1320, yy - 5)))
    return kaydet(s, K + "P18")

def resim_ev(x, y, w, h, gunes_r=R["yellow"], agac_r=R["green"], cati=R["red"], kapi_r=R["brown"], top=None):
    """Tuval üstüne çocuk resmi."""
    o = rect(x, y, w, h, "#FFFFFF", sw=4) + rect(x, y, w, h * 0.7, "#CFE8FA", sw=0) + rect(x, y + h * 0.7, w, h * 0.3, "#CDEBC0", sw=0) + rect(x, y, w, h, "none", sw=4)
    o += circle(x + w * 0.82, y + h * 0.18, h * 0.1, gunes_r, sw=3)
    hx, hy, hw = x + w * 0.12, y + h * 0.45, w * 0.36
    o += rect(hx, hy, hw, h * 0.37, "#FFF3D6", sw=3) + poly([(hx - 15, hy), (hx + hw / 2, hy - h * 0.2), (hx + hw + 15, hy)], cati, sw=3)
    o += rect(hx + hw * 0.38, hy + h * 0.17, hw * 0.26, h * 0.2, kapi_r, sw=3)
    tx = x + w * 0.7
    o += rect(tx - 12, y + h * 0.55, 24, h * 0.28, R["brown"], sw=3) + circle(tx, y + h * 0.48, h * 0.13, agac_r, sw=3)
    if top: o += circle(x + w * 0.9, y + h * 0.86, h * 0.06, top, sw=3)
    return o

# ------------------------------------------------------------------ P19 Ece'nin resmi
def P19():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=-150, olcek=1.1)
    s.ekle(rect(560, 760, 24, 220, P["kahve"], sw=3), rect(1060, 760, 24, 220, P["kahve"], sw=3))
    s.ekle(resim_ev(470, 120, 700, 640, kapi_r=R["brown"], agac_r=R["green"], cati=R["red"], gunes_r=R["yellow"]))
    s.ekle(parca("ece_on_gosteren", 1350, 990, yukseklik=430, ayna=True))
    s.ekle(etiket(820, 70, "My picture by Ece", 46, P["acik_sari"]))
    s.ekle(parca("boya_kalemi", 250, 990, yukseklik=200))
    return kaydet(s, K + "P19")

# ------------------------------------------------------------------ P20 Kerem resmini anlatıyor
def P20():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=100, olcek=1.1)
    s.ekle(resim_ev(120, 330, 620, 520, gunes_r=R["yellow"], agac_r=R["green"], cati=R["blue"], kapi_r=R["red"]))
    s.ekle(parca("kerem_on_duz", 900, 990, yukseklik=440))
    kx, ky = bas_konum("kerem", 900, 990, 440)
    o, w, h = balon(820, 120, "My sun is orange. My tree is green.", 48, 640, kuyruk=(910, ky - 5))
    s.ekle(o)
    s.ekle(parca("ayse_yan_oturan", 1350, 1000, yukseklik=330, ayna=True))
    return kaydet(s, K + "P20")

# ------------------------------------------------------------------ P21 parti balonları
def P21():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=0, olcek=1.1)
    s.ekle(flama_dizisi(40, 40, 1560, 40, 14))
    renkler = [R["red"], R["purple"], R["yellow"], R["purple"], R["green"], R["red"], R["purple"], R["yellow"], R["red"], R["purple"], R["green"]]
    for i, rk in enumerate(renkler):
        x = 640 + i * 85
        s.ekle(balon_r(x, 200 + (i % 3) * 45, 46, rk, ip=180 - (i % 3) * 45))
    s.ekle(rect(600, 430, 960, 20, P["kahve"], rx=8, sw=2))
    s.ekle(kisi("ogrt_k_yan_gosteren", 330, 980, 580))
    tx, ty = bas_konum("ogrt_k", 330, 980, 580)
    o, w, h = balon(40, 110, "How many purple balloons?", 46, 480, kuyruk=(350, ty - 5))
    s.ekle(o)
    s.ekle(parca("kerem_yan_duz", 950, 990, yukseklik=400, ayna=True), parca("ayse_yan_duz", 1200, 990, yukseklik=420, ayna=True))
    return kaydet(s, K + "P21")

# ------------------------------------------------------------------ P22 kayıp eşya tablosu
def P22():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFF6E8", rx=20, sw=4))
    s.ekle(yazi(800, 110, "LOST AND FOUND", 64, P["koyu_turuncu"], True))
    rows = [["a ruler", "green", "Ece"], ["a bag", "red", "Yusuf"], ["a pencil case", "purple", "Ayşe"], ["an eraser", "pink", "Kerem"]]
    o, th = tablo(130, 160, [560, 400, 380], 175, ["Thing", "Colour", "Name"], rows, boy=50, bas_h=100, bas_dolgu=P["koyu_turuncu"])
    s.ekle(o)
    return kaydet(s, K + "P22")

def cizgili_kutu(cx, cy, w, r1, r2=None):
    h = w * 0.42
    o = rect(cx - w / 2, cy - h / 2, w, h, r1, rx=h * 0.4, sw=3.5)
    if r2:
        cid = f"ck{int(cx)}{int(cy)}"
        st = "".join(rect(cx - w / 2 + k * w / 6, cy - h / 2, w / 12, h, r2, sw=0) for k in range(6))
        o += f'<clipPath id="{cid}"><rect x="{f(cx-w/2)}" y="{f(cy-h/2)}" width="{f(w)}" height="{f(h)}" rx="{f(h*0.4)}"/></clipPath><g clip-path="url(#{cid})">{st}</g>'
        o += rect(cx - w / 2, cy - h / 2, w, h, "none", rx=h * 0.4, sw=3.5)
    o += line(cx - w * 0.4, cy - h * 0.1, cx + w * 0.4, cy - h * 0.1, sw=3)
    return o

# ------------------------------------------------------------------ P23 kayıp kalem kutuları
def P23():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(rect(560, 430, 940, 340, "#C99B6A", rx=10, sw=4), rect(560, 430, 940, 70, "#B58553", rx=10, sw=4))
    s.ekle(yazi(1030, 482, "LOST AND FOUND", 46, "#FFFFFF", True))
    for i, (a, b) in enumerate([(R["pink"], None), (R["pink"], R["purple"]), (R["purple"], R["yellow"])]):
        cx = 720 + i * 310
        s.ekle(cizgili_kutu(cx, 620, 250, a, b), kutu_numara(cx, 720, i + 1, 44))
    s.ekle(kisi("hizmetli_yan_duz", 1500, 980, 560, ayna=True) if False else "")
    s.ekle(parca("ayse_yan_duz", 300, 980, yukseklik=440))
    ax, ay = bas_konum("ayse", 300, 980, 440)
    o, w, h = balon(60, 120, "My pencil case is pink and purple.", 48, 620, kuyruk=(320, ay - 5))
    s.ekle(o)
    return kaydet(s, K + "P23")

# ------------------------------------------------------------------ P24 gürültülü sınıf
def P24():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=-100, olcek=1.1)
    s.ekle(kisi("ogrt_k_on_duz", 260, 980, 580))
    s.ekle(parca("kerem_on_ziplayan", 700, 960, yukseklik=420), parca("yusuf_on_ziplayan", 1050, 960, yukseklik=440), parca("ayse_on_mutlu", 1380, 980, yukseklik=430))
    for x, y in ((600, 470), (1150, 440), (1480, 500)):
        s.ekle(yazi(x, y, "!!", 60, P["kirmizi"], True))
    tx, ty = bas_konum("ogrt_k", 260, 980, 580)
    o, w, h = balon(330, 80, "Be quiet, please!", 54, 520, kuyruk=(300, ty - 5))
    s.ekle(o)
    return kaydet(s, K + "P24")

def ter(cx, cy, r=14):
    return path(f"M{f(cx)},{f(cy-r*1.6)} Q{f(cx+r)},{f(cy)} {f(cx)},{f(cy+r)} Q{f(cx-r)},{f(cy)} {f(cx)},{f(cy-r*1.6)} Z", "#7FC4F0", sw=2)

# ------------------------------------------------------------------ P25 sıcak sınıf, kapalı pencere
def P25():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(pencere(980, 80, 520, 380, acik=False, dis="#FFE7A3"))
    s.ekle(gunes(1240, 230, 70))
    s.ekle(rect(80, 80, 260, 110, "#FFFFFF", rx=12, sw=3.5), yazi(210, 155, "32 °C", 56, P["kirmizi"], True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 760, 970, 580))
    s.ekle(parca("kerem_yan_oturan", 230, 1000, yukseklik=330), parca("ece_yan_oturan", 470, 1000, yukseklik=330))
    s.ekle(parca("yusuf_yan_oturan", 1380, 1000, yukseklik=340, ayna=True))
    for x, y in ((290, 690), (530, 690), (1340, 680)):
        s.ekle(ter(x, y), ter(x + 30, y + 40, 10))
    tx, ty = bas_konum("ogrt_k", 760, 970, 580)
    s.ekle(soru_balonu(470, 240, 220, 120, kuyruk=(760, ty - 5)))
    return kaydet(s, K + "P25")

# ------------------------------------------------------------------ P26 numaralı eşyalar (adlandırma)
def P26():
    s = Sahne(W, 900)
    s.ekle(rect(0, 0, W, 900, "#EEF5EA", sw=0), rect(0, 640, W, 260, "#D9C7A6", sw=0), line(0, 640, W, 640, sw=3))
    s.ekle(rect(60, 560, 1180, 34, P["ahsap"], rx=8, sw=3.5), rect(90, 594, 30, 300, P["kahve"], sw=3), rect(1180, 594, 30, 300, P["kahve"], sw=3))
    s.ekle(defter(110, 380, 210, 180, R["blue"]))
    s.ekle(cetvel(380, 505, 330, 50))
    s.ekle(parca("okul_cantasi", 860, 565, yukseklik=330))
    s.ekle(silgi(1110, 520, 160))
    for n, x, y in ((1, 215, 330), (2, 545, 450), (3, 860, 180), (4, 1110, 440)): s.ekle(kutu_numara(x, y, n))
    s.ekle(parca("kerem_on_gosteren", 1420, 880, yukseklik=440, ayna=True))
    return kaydet(s, K + "P26")

# ------------------------------------------------------------------ P27 renk kartlarını gösteren çocuklar
def P27():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=-100, olcek=1.1)
    s.ekle(kisi("ogrt_k_yan_duz", 220, 980, 580))
    tx, ty = bas_konum("ogrt_k", 220, 980, 580)
    o, w, h = balon(40, 70, "Show me the green card, please!", 46, 500, kuyruk=(240, ty - 5))
    s.ekle(o)
    kisiler = [("kerem", R["red"], "Kerem"), ("ayse", R["yellow"], "Ayşe"), ("yusuf", R["green"], "Yusuf"), ("ece", R["blue"], "Ece")]
    for i, (k, rk, n) in enumerate(kisiler):
        x = 680 + i * 250
        hh = 420
        s.ekle(parca(f"{k}_on_duz", x, 930, yukseklik=hh))
        s.ekle(line(x - 60, 930 - hh * 0.55, x - 70, 930 - hh * 0.98, sw=8, color=P["kahve"]))
        s.ekle(kart(x - 70, 930 - hh * 1.08, 150, 110, rk))
        s.ekle(ad_etiketi(x, 965, n, 44))
    return kaydet(s, K + "P27")

# ------------------------------------------------------------------ P28 bayrak boyama sayfası
def P28():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F3EFE6", sw=0))
    s.ekle(rect(80, 50, 900, 900, "#FFFFFF", sw=4))
    s.ekle(yazi(530, 150, "Colour the flag!", 60, kalin=True))
    # boyanmamış bayrak taslağı
    x, y, w = 160, 260, 740; h = w * 2 / 3; G = h; cy = y + h / 2
    s.ekle(rect(x, y, w, h, "#FFFFFF", sw=5))
    s.ekle(f'<circle cx="{f(x+0.5*G)}" cy="{f(cy)}" r="{f(0.25*G)}" fill="#FFFFFF" stroke="#3A3A3A" stroke-width="4"/>')
    s.ekle(f'<circle cx="{f(x+0.5625*G)}" cy="{f(cy)}" r="{f(0.2*G)}" fill="#FFFFFF" stroke="#3A3A3A" stroke-width="4"/>')
    import math
    sx, sr = x + 0.7292 * G, 0.125 * G
    pts = [(sx + (sr if i % 2 == 0 else sr * 0.382) * math.cos(math.radians(180 + i * 36)), cy + (sr if i % 2 == 0 else sr * 0.382) * math.sin(math.radians(180 + i * 36))) for i in range(10)]
    s.ekle(poly(pts, "#FFFFFF", sw=4))
    for i, rk in enumerate([R["blue"], R["red"], R["green"], R["yellow"]]):
        s.ekle(boya(1090 + i * 120, 620, 300, rk, k=60))
    s.ekle(parca("ece_on_gosteren", 1300, 990, yukseklik=330) if False else "")
    return kaydet(s, K + "P28")

def kucuk_kart(cx, cy, metin, boy=46, dolgu="#FFFFFF"):
    return etiket(cx, cy, metin, boy, dolgu, kalin=True)

# ------------------------------------------------------------------ P29 eşya kartları, boş kart
def P29():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(kapi(80, 900, 250, 520))
    s.ekle(tahta(450, 100, 560, 320))
    s.ekle(pencere(1170, 110, 330, 300))
    s.ekle(parca("sandalye_tahta", 1250, 960, yukseklik=300))
    s.ekle(kucuk_kart(205, 560, "door"), kucuk_kart(1335, 470, "window"), kucuk_kart(1250, 700, "chair"))
    s.ekle(etiket(730, 260, "?", 70, "#FFF4C2"))
    s.ekle(parca("kerem_yan_duz", 700, 970, yukseklik=430))
    s.ekle(kisi("ogrt_k_yan_duz", 950, 970, 580, ayna=True))
    return kaydet(s, K + "P29")

# ------------------------------------------------------------------ P30 tahtadaki liste, üç sıra
def P30():
    s = Sahne(W, H)
    duvar_zemin(s, z=520)
    s.ekle(tahta(420, 60, 760, 260, ["Bring: a ruler", "and crayons."], 54))
    adlar = [("Ece", ["cetvel", "boya"]), ("Kerem", ["cetvel", "kitap"]), ("Ayşe", ["boya", "silgi"])]
    for i, (n, es) in enumerate(adlar):
        x = 70 + i * 520
        s.ekle(sira(x, 620, 420, h=34, bacak=260))
        for j, e in enumerate(es):
            ex = x + 110 + j * 210
            if e == "cetvel": s.ekle(cetvel(ex - 90, 566, 190, 48))
            if e == "boya": s.ekle(parca("boya_kalemi", ex, 622, yukseklik=170))
            if e == "kitap": s.ekle(kitap(ex - 80, 540, 160, 80, R["blue"]))
            if e == "silgi": s.ekle(silgi(ex, 590, 140))
        s.ekle(ad_etiketi(x + 210, 750, n, 48))
    return kaydet(s, K + "P30")

def elma_c(cx, cy, r, renk):
    return (path(f"M{f(cx)},{f(cy-r*0.7)} C{f(cx+r*1.3)},{f(cy-r*1.3)} {f(cx+r*1.2)},{f(cy+r*1.1)} {f(cx)},{f(cy+r*0.9)} C{f(cx-r*1.2)},{f(cy+r*1.1)} {f(cx-r*1.3)},{f(cy-r*1.3)} {f(cx)},{f(cy-r*0.7)} Z", renk, sw=3)
            + line(cx, cy - r * 0.7, cx + 6, cy - r * 1.15, sw=5, color=P["kahve"]) + ellipse(cx + r * 0.35, cy - r * 1.0, r * 0.28, r * 0.12, P["koyu_yesil"], sw=2))

# ------------------------------------------------------------------ P31 beslenme kutusu
def P31():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=-80, olcek=1.1)
    s.ekle(rect(120, 560, 820, 40, P["ahsap"], rx=8, sw=3.5), rect(150, 600, 30, 380, P["kahve"], sw=3), rect(880, 600, 30, 380, P["kahve"], sw=3))
    s.ekle(rect(200, 330, 660, 240, "#BFE3B4", rx=24, sw=4), line(530, 340, 530, 560, sw=3))
    s.ekle(elma_c(330, 460, 80, R["green"]), parca("muz", 630, 520, yukseklik=110), parca("portakal", 780, 545, yukseklik=110) if "portakal" in D else "")
    s.ekle(parca("ece_yan_oturan", 1080, 1000, yukseklik=360, ayna=True))
    s.ekle(kisi("ogrt_k_yan_duz", 1400, 990, 580, ayna=True))
    tx, ty = bas_konum("ogrt_k", 1400, 990, 580)
    o, w, h = balon(990, 90, "What colour is your apple, Ece?", 46, 560, kuyruk=(1390, ty - 5))
    s.ekle(o)
    ex, ey = bas_konum("ece", 1080, 1000, 360)
    s.ekle(soru_balonu(960, 430, 200, 110, kuyruk=(1060, ey - 5)))
    return kaydet(s, K + "P31")

# ------------------------------------------------------------------ P32 kitaplık, renkli kitaplar
def P32():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(rect(120, 100, 900, 800, "#C99B6A", rx=8, sw=4))
    raf = [[R["blue"], R["red"], R["green"], R["blue"], R["yellow"], R["red"], R["green"]],
           [R["red"], R["blue"], R["purple"], R["yellow"], R["blue"], R["orange"], R["green"]]]
    for k, dizi in enumerate(raf):
        yb = 470 + k * 400
        s.ekle(rect(150, yb - 340, 840, 340, "#E9D3AE", sw=2.5), rect(140, yb, 860, 26, P["kahve"], sw=3))
        x = 185
        for j, rk in enumerate(dizi):
            hh = 250 + (j * 37) % 70; ww = 80 + (j * 13) % 30
            s.ekle(kitap_sirt(x + ww / 2, yb, ww, hh, rk)); x += ww + 22
    s.ekle(kisi("ogrt_k_yan_gosteren", 1260, 980, 590, ayna=True))
    tx, ty = bas_konum("ogrt_k", 1260, 980, 590)
    o, w, h = balon(1060, 60, "How many blue books?", 46, 480, kuyruk=(1250, ty - 5))
    s.ekle(o)
    s.ekle(parca("kerem_yan_duz", 1480, 980, yukseklik=400, ayna=True))
    return kaydet(s, K + "P32")

def cetele(x, y, n, boy=70, renk=None):
    o = ""
    for g in range(n // 5 + (1 if n % 5 else 0)):
        m = min(5, n - g * 5); gx = x + g * 150
        for i in range(min(m, 4)):
            o += line(gx + i * 26, y, gx + i * 26, y + boy, sw=7, color=renk or P["kontur"])
        if m == 5: o += line(gx - 14, y + boy * 0.8, gx + 92, y + boy * 0.2, sw=7, color=renk or P["kontur"])
    return o

# ------------------------------------------------------------------ P33 çetele: çanta renkleri
def P33():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#3F6B4F", rx=16, sw=6))
    s.ekle(yazi(800, 115, "Class 2-A: our bag colours", 58, "#FFFFFF", True))
    veri = [("red", 6), ("blue", 3), ("green", 6), ("yellow", 2)]
    for i, (rn, n) in enumerate(veri):
        y = 190 + i * 190
        s.ekle(rect(120, y, 360, 140, R[rn], rx=14, sw=3), yazi(300, y + 90, rn, 56, "#FFFFFF" if rn != "yellow" else YAZI, True))
        s.ekle(cetele(580, y + 32, n, 80, "#FFFFFF"))
    return kaydet(s, K + "P33")

# ------------------------------------------------------------------ P34 defterdeki yanlış, numaralı eşyalar
def P34():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F5EEDC", sw=0))
    s.ekle(rect(60, 460, 1020, 40, P["ahsap"], rx=8, sw=3.5), rect(90, 500, 30, 500, P["kahve"], sw=3), rect(1020, 500, 30, 500, P["kahve"], sw=3))
    s.ekle(rect(110, 60, 600, 390, "#FFFFFF", rx=8, sw=4))
    for i in range(5): s.ekle(line(130, 140 + i * 70, 690, 140 + i * 70, sw=2, color="#9CC3E6"))
    s.ekle(yazi(150, 195, "My bag is blue.", 50, P["lacivert"], hiza="start", italik=True))
    s.ekle(yazi(150, 335, "My ruler is yelow.", 50, P["lacivert"], hiza="start", italik=True))
    s.ekle(f'<ellipse cx="{550}" cy="{318}" rx="140" ry="48" fill="none" stroke="{R["red"]}" stroke-width="6"/>')
    s.ekle(silgi(800, 420, 150), cetvel(880, 290, 180, 40), boya(1000, 440, 160, R["green"], aci=-60))
    s.ekle(kutu_numara(800, 350, 1), kutu_numara(970, 240, 2), kutu_numara(1080, 330, 3))
    s.ekle(parca("ece_yan_duz", 1330, 980, yukseklik=430, ayna=True))
    ex, ey = bas_konum("ece", 1330, 980, 430)
    o, w, h = balon(1150, 280, "Oops! A mistake!", 46, 420, kuyruk=(1320, ey - 5))
    s.ekle(o)
    return kaydet(s, K + "P34")

# ================================================================== OYSS görselleri
# ------------------------------------------------------------------ P35 Kerem'in eşyaları (numaralı)
def P35():
    s = Sahne(W, 900)
    s.ekle(rect(0, 0, W, 900, "#EAF2F8", sw=0), rect(40, 300, 1520, 560, "#EBD3A8", rx=18, sw=4))
    s.ekle(yazi(800, 90, "Kerem's things", 60, P["lacivert"], True))
    s.ekle(kitap(110, 420, 250, 300, R["red"]))
    s.ekle(kurşun(430, 560, 330, R["yellow"], -20, 34))
    s.ekle(cetvel(420, 720, 380, 60))
    s.ekle(silgi(970, 620, 200))
    s.ekle(parca("boya_kalemi", 1300, 800, yukseklik=380))
    for n, x, y in ((1, 235, 380), (2, 600, 410), (3, 610, 820), (4, 970, 520), (5, 1300, 380)): s.ekle(kutu_numara(x, y, n))
    s.ekle(parca("kerem_on_mutlu", 1500, 300, yukseklik=1) if False else "")
    return kaydet(s, K + "P35")

# ------------------------------------------------------------------ P36 yatay grafik: 2-B renkleri
def P36():
    s = Sahne(W, 1000)
    veri = [("orange", 3), ("pink", 7), ("green", 5), ("brown", 2)]
    def ciz(fig, ax):
        ax.barh([a for a, _ in veri][::-1], [b for _, b in veri][::-1], color=[R[a] for a, _ in veri][::-1], edgecolor="#3A3A3A", linewidth=2.5)
        ax.set_xticks(range(0, 9)); ax.set_xlim(0, 8)
        ax.grid(axis="x", color="#CCCCCC"); ax.set_axisbelow(True)
        ax.set_title("Class 2-B: favourite colours", fontsize=30, fontweight="bold", pad=14)
        ax.set_xlabel("pupils", fontsize=27); ax.tick_params(labelsize=27)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    uri, (gw, gh) = grafik_png(ciz, 10, 6.4, 200)
    w = 1180; h = w * gh / gw
    s.ekle(rect(30, 30, w + 40, h + 40, "#FFFFFF", rx=14, sw=4), gomulu_resim(uri, 50, 50, w, h))
    s.ekle(parca("ayse_on_gosteren", 1440, 980, yukseklik=440, ayna=True))
    return kaydet(s, K + "P36")

# ------------------------------------------------------------------ P37 kışın açık pencere
def P37():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(pencere(950, 90, 520, 380, acik=True, dis="#9FB8D0", kar=True))
    s.ekle(rect(80, 80, 260, 110, "#FFFFFF", rx=12, sw=3.5), yazi(210, 155, "2 °C", 56, P["mavi"], True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 700, 970, 580))
    s.ekle(parca("ece_on_montlu_bereli", 220, 980, yukseklik=400), parca("kerem_on_montlu_bereli", 450, 980, yukseklik=400))
    s.ekle(parca("yusuf_on_montlu_bereli", 1350, 980, yukseklik=420))
    tx, ty = bas_konum("ogrt_k", 700, 970, 580)
    s.ekle(soru_balonu(430, 230, 220, 120, kuyruk=(700, ty - 5)))
    return kaydet(s, K + "P37")

# ------------------------------------------------------------------ P38 Yusuf kapıda, iki balon
def P38():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, 560, H, "#E6E8EB", sw=0), rect(0, 820, 560, 180, "#C9CDD2", sw=0))
    s.ekle(rect(560, 0, 1040, H, "#F5EEDC", sw=0), rect(560, 820, 1040, 180, "#E3CFA6", sw=0), line(560, 0, 560, H, sw=6))
    s.ekle(yazi(280, 110, "CORRIDOR", 50, P["koyu_gri"], True))
    s.ekle(kapi(440, 900, 240, 500))
    s.ekle(parca("yusuf_yan_kapi_calan", 310, 970, yukseklik=440))
    s.ekle(tahta(980, 90, 520, 260, ["2-A"], 70))
    s.ekle(kisi("ogrt_e_yan_duz", 1100, 970, 600, ayna=True))
    s.ekle(parca("ayse_yan_oturan", 1430, 1000, yukseklik=330, ayna=True))
    yx, yy = bas_konum("yusuf", 310, 970, 440)
    s.ekle(soru_balonu(60, 260, 220, 120, kuyruk=(320, yy - 5)))
    tx, ty = bas_konum("ogrt_e", 1100, 970, 600)
    s.ekle(soru_balonu(760, 260, 220, 120, kuyruk=(1090, ty - 5)))
    s.ekle(numara(170, 230, 1, 34, P["acik_sari"], 44), numara(870, 230, 2, 34, P["acik_sari"], 44))
    return kaydet(s, K + "P38")

# ------------------------------------------------------------------ P39 numaralı gökkuşağı
def P39():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#EAF6FB", sw=0), rect(0, 820, W, 180, "#9CCB78", sw=0))
    renk = [R["red"], R["orange"], R["yellow"], R["green"], R["blue"]]
    cx, cy = 800, 860
    for i, rk in enumerate(renk):
        r = 700 - i * 90
        s.ekle(path(f"M{cx-r},{cy} A{r},{r} 0 0,1 {cx+r},{cy} L{cx+r-90},{cy} A{r-90},{r-90} 0 0,0 {cx-r+90},{cy} Z", rk, sw=3))
        s.ekle(numara(cx, cy - r + 45, i + 1, 34, "#FFFFFF", 44))
    s.ekle(parca("ece_on_gosteren", 800, 990, yukseklik=330))
    return kaydet(s, K + "P39")

# ------------------------------------------------------------------ P40 sınıfta numaralı nesneler
def P40():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(tahta(420, 90, 560, 300))
    s.ekle(kapi(80, 900, 250, 520))
    s.ekle(pencere(1150, 130, 330, 300))
    s.ekle(parca("saat_duvar", 1065, 200, yukseklik=110))
    s.ekle(parca("cop_kutusu_sinif", 1460, 940, yukseklik=220))
    for n, x, y in ((1, 700, 450), (2, 205, 330), (3, 1315, 490), (4, 1065, 300), (5, 1460, 680)): s.ekle(kutu_numara(x, y, n))
    s.ekle(parca("ece_yan_oturan", 620, 1000, yukseklik=330), parca("kerem_yan_oturan", 900, 1000, yukseklik=330))
    return kaydet(s, K + "P40")

# ------------------------------------------------------------------ P41 üç panel: yönergeyi yazdırma
def P41():
    s = Sahne(W, 820)
    pw, ph = 513, 780
    poz = [(20, 20), (543, 20), (1066, 20)]
    def ic_duvar():
        return [rect(0, 0, pw, ph, "#F5EEDC", sw=0), rect(0, 620, pw, 160, "#E3CFA6", sw=0), line(0, 620, pw, 620, sw=3)]
    icler = [
        ic_duvar() + [parca("sandalye_tahta", 140, 700, yukseklik=280), parca("kerem_on_duz", 330, 740, yukseklik=470), ok(400, 450, 400, 230, P["kirmizi"], k=10, uc=34)],
        ic_duvar() + [parca("ece_on_sus_isareti", 256, 740, yukseklik=500)],
        ic_duvar() + [sira(30, 520, 200, bacak=110), parca("ayse_on_gosteren", 320, 740, yukseklik=520)],
    ]
    for i, ((x, y), ic) in enumerate(zip(poz, icler)):
        panel(s, x, y, pw, ph, ic)
        s.ekle(numara(x + 50, y + 50, i + 1, 36, P["acik_sari"], 46))
    return kaydet(s, K + "P41")

# ------------------------------------------------------------------ P42 bilgisayar köşesi, numaralı cihazlar
def P42():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(parca("saat_duvar", 800, 260, yukseklik=200))
    s.ekle(rect(150, 560, 1300, 34, P["ahsap"], rx=8, sw=3.5), rect(180, 594, 30, 300, P["kahve"], sw=3), rect(1390, 594, 30, 300, P["kahve"], sw=3))
    s.ekle(parca("bilgisayar", 380, 565, yukseklik=300), tablet(830, 500, 230), parca("hesap_makinesi", 1200, 565, yukseklik=230))
    for n, x, y in ((1, 380, 220), (2, 800, 110), (3, 830, 360), (4, 1200, 290)): s.ekle(kutu_numara(x, y, n))
    s.ekle(parca("yusuf_yan_duz", 1500, 980, yukseklik=430, ayna=True))
    return kaydet(s, K + "P42")

# ------------------------------------------------------------------ P43 benim eşyalarım kartı
def P43():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFF9EC", rx=20, sw=4))
    s.ekle(yazi(800, 105, "ME AND MY THINGS", 60, P["koyu_turuncu"], True))
    s.ekle(yuz("kerem", 1420, 120, 75))
    es = [("bag", lambda: canta(230, 360, 190, R["orange"])), ("pencil case", lambda: kalem_kutusu(230, 485, 240, R["green"])), ("ruler", lambda: cetvel(110, 672, 240, 56).replace(P["sari"], R["blue"]))]
    for i, (n, fn) in enumerate(es):
        y = 290 + i * 210
        s.ekle(fn())
        s.ekle(yazi(440, y, f"My {n} is", 54, hiza="start"))
        s.ekle(line(440 + genislik(f"My {n} is", 54) + 20, y + 8, 1450, y + 8, sw=4, color=P["gri"]))
    return kaydet(s, K + "P43")

# ------------------------------------------------------------------ P44 renk avı
def P44():
    s = Sahne(W, H)
    duvar_zemin(s)
    s.ekle(tahta(420, 90, 560, 300, ["COLOUR HUNT!"], 56))
    s.ekle(kapi(80, 900, 250, 520))
    s.ekle(rect(1130, 120, 220, 220, "#FFFFFF", sw=0))
    s.ekle(circle(1240, 230, 100, R["yellow"], sw=4), circle(1240, 230, 78, "#FFFFFF", sw=3), line(1240, 230, 1240, 175, sw=6), line(1240, 230, 1280, 230, sw=5))
    s.ekle(rect(1380, 780, 140, 180, R["red"], rx=10, sw=3.5), rect(1370, 760, 160, 30, R["red"], rx=6, sw=3))
    s.ekle(canta(700, 960, 220, R["purple"]))
    s.ekle(parca("ayse_on_gosteren", 1050, 980, yukseklik=440))
    return kaydet(s, K + "P44")

TUM = {}
def kayit():
    g = globals()
    for k_, v in list(g.items()):
        if k_.startswith("P") and k_[1:].isdigit() and callable(v): TUM[k_] = v

if __name__ == "__main__":
    kayit()
    adlar = sys.argv[1:] or sorted(TUM)
    for a in adlar: TUM[a]()
