"""ENG.3.2 pilot görselleri (19.12.2026, brief V2). Her görsel setin (test + OYSS) yalnız BİR sorusunda kullanılır.
Bütün yazılar kodla, DejaVu Sans, en küçük 44 birim (1600 genişlik ≈ 2400'de 66 px) yazılır. PNG 1600 px.
Yardımcıların bir kısmı ENG.2.2 pilot_sahneler.py'den alındı.
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot_ortak import *

K = "ENG.3.2_"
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

# ------------------------------------------------------------------ sınıf krokisi yardımcıları
def kroki_cerceve(s, x0=120, y0=60, w=1360, h=880):
    s.ekle(rect(x0, y0, w, h, "#F7F2E7", rx=6, sw=6))
    return x0, y0, w, h

def kroki_sira(cx, cy, ad=None, boy=44, renk="#E3C79B"):
    o = rect(cx - 120, cy - 45, 240, 90, renk, rx=8, sw=3)
    if ad: o += yazi(cx, cy + boy * 0.36, ad, boy, kalin=True)
    return o


# ------------------------------------------------------------------ ENG.3.2 ek yardımcılar
OGRT = "ogrt_k"   # Ms. Aydın

def dusunce(cx, cy, r, ic, kuyruk=None):
    """Düşünce bulutu (içine svg); kuyruk=(x,y) küçük daireler oraya iner."""
    o = ""
    for a in range(0, 360, 40):
        o += circle(cx + r * 0.82 * math.cos(math.radians(a)), cy + r * 0.62 * math.sin(math.radians(a)), r * 0.36, "#FFFFFF", sw=3.5)
    o += ellipse(cx, cy, r * 0.95, r * 0.7, "#FFFFFF", sw=0)
    if kuyruk:
        tx, ty = kuyruk
        for i, rr in enumerate((r * 0.14, r * 0.1, r * 0.07)):
            t = 0.45 + i * 0.22
            o += circle(cx + (tx - cx) * t, cy + r * 0.6 + (ty - cy - r * 0.6) * t, rr, "#FFFFFF", sw=3)
    return o + ic

def makas(cx, cy, w=160, renk=None, aci=0):
    renk = renk or R["red"]
    g = (poly([(0, -6), (w * 0.62, -w * 0.05), (w * 0.62, 0)], "#C9CDD2", sw=2.5) + poly([(0, 6), (w * 0.62, w * 0.05), (w * 0.62, 0)], "#AEB4BB", sw=2.5)
         + ellipse(-w * 0.2, -w * 0.13, w * 0.17, w * 0.11, renk, sw=3) + ellipse(-w * 0.2, w * 0.13, w * 0.17, w * 0.11, renk, sw=3)
         + ellipse(-w * 0.2, -w * 0.13, w * 0.08, w * 0.05, "#FFFFFF", sw=2) + ellipse(-w * 0.2, w * 0.13, w * 0.08, w * 0.05, "#FFFFFF", sw=2)
         + circle(0, 0, 6, P["kontur"], sw=0))
    return f'<g transform="translate({f(cx)},{f(cy)}) rotate({aci})">{g}</g>'

def yapistirici(cx, yb, h=150, renk=None):
    w = h * 0.36
    return (rect(cx - w / 2, yb - h * 0.72, w, h * 0.72, renk or R["purple"], rx=8, sw=3) + rect(cx - w / 2 + 4, yb - h * 0.55, w - 8, h * 0.25, "#FFFFFF", rx=4, sw=0)
            + rect(cx - w * 0.42, yb - h, w * 0.84, h * 0.3, "#FFFFFF", rx=6, sw=3))

def firca(x, y, l, renk, aci=-60):
    g = (rect(0, -7, l * 0.7, 14, renk, rx=6, sw=2.5) + rect(l * 0.7, -9, l * 0.1, 18, "#C9CDD2", sw=2.5)
         + path(f"M{f(l*0.8)},-10 Q{f(l)},0 {f(l*0.8)},10 Z", "#5A3A22", sw=2))
    return f'<g transform="translate({f(x)},{f(y)}) rotate({aci})">{g}</g>'

def kagit(x, y, w, h, renk="#FFFFFF", aci=0):
    return f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">' + rect(x, y, w, h, renk, rx=4, sw=3) + "</g>"

def kagit_top(cx, cy, r=26):
    """Buruşuk kâğıt topu (düzensiz çokgen + kırışık çizgileri)."""
    pts = [(cx + r * k * math.cos(math.radians(a)), cy + r * k * math.sin(math.radians(a))) for a, k in
           ((0, 1.0), (40, 0.8), (75, 1.05), (115, 0.85), (160, 1.0), (200, 0.78), (245, 1.05), (290, 0.82), (325, 1.0))]
    return (poly(pts, "#F4F4F0", sw=3) + line(cx - r * 0.5, cy - r * 0.1, cx + r * 0.2, cy + r * 0.3, sw=2, color="#9AA3AD")
            + line(cx + r * 0.1, cy - r * 0.6, cx - r * 0.1, cy + r * 0.1, sw=2, color="#9AA3AD") + line(cx + r * 0.2, cy + r * 0.3, cx + r * 0.6, cy - r * 0.2, sw=2, color="#9AA3AD"))

def poster(x, y, w, h, baslik, renk, boy=54, zemin="#FFFDF5"):
    o = rect(x, y, w, h, zemin, rx=14, sw=4) + rect(x, y, w, boy * 1.9, renk, rx=14, sw=4) + rect(x + 3, y + boy * 1.9 - 16, w - 6, 16, renk, sw=0)
    o += line(x, y + boy * 1.9, x + w, y + boy * 1.9, sw=4)
    return o + yazi(x + w / 2, y + boy * 1.3, baslik, boy, "#FFFFFF", True)

def dijital(cx, cy, metin, boy=50, dolgu="#2F3640", renk="#7CF29A"):
    w = genislik(metin, boy, True) + 40
    return rect(cx - w / 2, cy - boy * 0.85, w, boy * 1.7, dolgu, rx=12, sw=3.5) + yazi(cx, cy + boy * 0.36, metin, boy, renk, True)

def ders_ikon(ders, cx, cy, r):
    """Ders simgesi (yalnız simge, yazısız)."""
    m = {"maths": "abakus", "music": "gitar", "art": "boya_paleti", "PE": "futbol_topu", "science": "mikroskop",
         "Turkish": "kitap_acik", "English": "kitap_acik"}
    if ders == "English":
        return parca("kitap_acik", cx, cy, genislik=r * 2.1, capa="merkez") + etiket(cx, cy + r * 0.85, "ABC", r * 0.42, P["acik_sari"])
    if ders == "Turkish":
        return parca("kitap_acik", cx, cy, genislik=r * 2.1, capa="merkez") + turk_bayragi(cx - r * 0.35, cy + r * 0.55, r * 0.7)
    ad = m[ders]
    if oran(ad) > 1: return parca(ad, cx, cy, genislik=r * 2, capa="merkez")
    return parca(ad, cx, cy, yukseklik=r * 2, capa="merkez")

def sinif_arka(s, dx=0, olcek=1.0):
    arka(s, "ap_sinif", W, H, dx=dx, olcek=olcek)

# ------------------------------------------------------------------ P01 Look at the board (Kerem pencereye bakıyor)
def P01():
    s = Sahne(W, H)
    duvar_zemin(s, z=700)
    s.ekle(tahta(60, 70, 640, 360, ["pencil", "ruler", "eraser"], 60))
    s.ekle(pencere(1180, 90, 340, 320))
    s.ekle(parca("kelebek_sari", 1350, 230, yukseklik=90, capa="merkez"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 830, 930, 600, ayna=True))
    tx, ty = bas_konum("ogrt_k", 830, 930, 600)
    o, w, h = balon(780, 60, "Look at the board, please!", 48, 400, kuyruk=(850, ty - 10))
    s.ekle(o)
    s.ekle(kisi("ayse_arka", 560, 990, 400), kisi("yusuf_arka", 1000, 990, 410))
    s.ekle(kisi("kerem_yan_yukari", 1330, 990, 400))
    for x, n in ((560, "Ayşe"), (1000, "Yusuf"), (1330, "Kerem")):
        s.ekle(ad_etiketi(x, 545, n, 44))
    return kaydet(s, K + "P01")

# ------------------------------------------------------------------ P02 teneffüs: çocuklar kapıda sıraya girmiş, öğretmen balonu ?
def P02():
    s = Sahne(W, H)
    duvar_zemin(s, z=720)
    s.ekle(parca("kapi_on", 190, 720, yukseklik=520))
    s.ekle(parca("okul_zili", 520, 150, yukseklik=110, capa="merkez") if "okul_zili" in D else "")
    s.ekle(saat(760, 140, 80, 10, 40))
    s.ekle(dijital(760, 290, "10:40 BREAK", 44))
    for i, ad in enumerate(["ece_yan_duz", "kerem_yan_duz", "ayse_yan_duz", "yusuf_yan_duz"]):
        s.ekle(kisi(ad, 420 + i * 190, 980, 390 if ad[0] in "ek" else 420, ayna=True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1380, 960, 600, ayna=True))
    tx, ty = bas_konum("ogrt_k", 1380, 960, 600)
    s.ekle(soru_balonu(1180, 120, 260, 140, kuyruk=(1400, ty - 15), boy=80))
    s.ekle(sira(1100, 760, 0.1, bacak=0) if False else "")
    return kaydet(s, K + "P02")

# ------------------------------------------------------------------ P03 sınıf kuralları panosu + yerde kâğıtlar
def P03():
    s = Sahne(W, H)
    duvar_zemin(s, z=730)
    s.ekle(poster(40, 40, 820, 660, "OUR CLASS RULES", P["mavi"], 54))
    kurallar = ["Raise your hand.", "Listen to the teacher.", "Line up at the door.", "Put the rubbish in the bin."]
    for i, k in enumerate(kurallar):
        y = 230 + i * 125
        s.ekle(numara(100, y - 16, i + 1, 32, P["acik_sari"], 40), yazi(150, y, k, 46, hiza="start"))
    s.ekle(parca("cop_kutusu_sinif", 1060, 760, yukseklik=230))
    for (x, y) in ((1170, 880), (1260, 930), (1110, 960), (1340, 900), (1230, 820)):
        s.ekle(kagit_top(x, y, 34))
    s.ekle(kagit_top(1395, 700, 30))
    s.ekle(kisi("yusuf_yan_duz", 1460, 990, 430, ayna=True))
    s.ekle(kisi("ogrt_k_yan_duz", 940, 990, 560) if False else "")
    s.ekle(ad_etiketi(1460, 560, "Yusuf", 44))
    s.ekle(saat(1300, 160, 85, 11, 0))
    return kaydet(s, K + "P03")

# ------------------------------------------------------------------ P04 dört panel, saatli yönergeler (karışık sıra)
def P04():
    s = Sahne(W, 1100)
    pw, ph = 785, 535
    poz = [(10, 10), (805, 10), (10, 555), (805, 555)]
    # 1=9:05 Open your books, 2=9:00 Come in, 3=9:40 Close your books. Line up!, 4=9:02 Sit down
    panel_ler = [
        ("9:05", "Open your books.", [sira(330, 400, 300, bacak=110), parca("ece_yan_oturan", 300, 530, yukseklik=270), kitap(420, 362, 150, 40, R["red"])]),
        ("9:00", "Come in, please.", [parca("kapi_on", 160, 530, yukseklik=380), parca("ece_yan_yuruyen", 360, 530, yukseklik=270)]),
        ("9:40", "Close your books. Line up!", [parca("kapi_on", 120, 530, yukseklik=380), parca("ece_yan_duz", 330, 530, yukseklik=270, ayna=True), parca("kerem_yan_duz", 450, 530, yukseklik=270, ayna=True)]),
        ("9:02", "Sit down, please.", [sira(330, 400, 300, bacak=110), parca("ece_yan_duz", 280, 530, yukseklik=270)]),
    ]
    for i, ((x, y), (zaman, soz, ic)) in enumerate(zip(poz, panel_ler)):
        icx = [rect(0, 0, pw, 420, "#F5EEDC", sw=0), rect(0, 420, pw, 115, "#E3CFA6", sw=0), line(0, 420, pw, 420, sw=3)] + ic
        icx.append(kisi("ogrt_k_yan_gosteren", 680, 530, 400, ayna=True))
        panel(s, x, y, pw, ph, icx)
        o, w, h = balon(x + 230, y + 22, soz, 44, 520, kuyruk=(x + 690, y + 530 - 400 * 0.86 - 5))
        s.ekle(o)
        s.ekle(numara(x + 50, y + 50, i + 1, 36, P["acik_sari"], 46))
        s.ekle(dijital(x + 110, y + 160, zaman, 46))
    return kaydet(s, K + "P04")

# ------------------------------------------------------------------ P05 matematik dersi, Ayşe susamış (düşünce: su bardağı)
def bardak_su(cx, cy, h):
    w = h * 0.7
    o = poly([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w * 0.38, cy + h / 2), (cx - w * 0.38, cy + h / 2)], "#EAF6FD", sw=3.5)
    o += poly([(cx - w * 0.46, cy - h * 0.2), (cx + w * 0.46, cy - h * 0.2), (cx + w * 0.38, cy + h / 2 - 3), (cx - w * 0.38, cy + h / 2 - 3)], "#7FC4EE", sw=0)
    return o + poly([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w * 0.38, cy + h / 2), (cx - w * 0.38, cy + h / 2)], "none", sw=3.5)

def P05():
    s = Sahne(W, H)
    duvar_zemin(s, z=720)
    s.ekle(tahta(60, 70, 560, 300, ["MATHS", "5 + 4 = ?"], 64))
    s.ekle(kisi("ogrt_k_yan_gosteren", 700, 960, 600, ayna=True))
    s.ekle(sira(1020, 740, 420, bacak=200))
    s.ekle(kisi("ayse_on_el_sallayan", 1180, 990, 470))
    ax, ay = bas_konum("ayse", 1180, 990, 470)
    s.ekle(dusunce(1420, 200, 150, bardak_su(1420, 200, 150), kuyruk=(1250, ay - 40)))
    s.ekle(soru_balonu(900, 300, 200, 120, kuyruk=(1160, ay - 20), boy=76))
    s.ekle(ad_etiketi(1180, 950, "Ayşe", 44))
    return kaydet(s, K + "P05")

# ------------------------------------------------------------------ P06 Instruction Wheel (4 dilim, ok üstte)
def P06():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EEF4FA", sw=0))
    cx, cy, r = 560, 540, 410
    dilim = [("Close your\nbook.", "#F7C873"), ("Raise your\nhand.", "#9CD3A8"), ("Line up.", "#F2A3A0"), ("Stand up.", "#9EC6EE")]
    # üst dilim: -135..-45 derece
    for i, (t, rk) in enumerate(dilim):
        a1 = math.radians(-135 + i * 90); a2 = math.radians(-45 + i * 90)
        s.ekle(path(f"M{f(cx)},{f(cy)} L{f(cx+r*math.cos(a1))},{f(cy+r*math.sin(a1))} A{r},{r} 0 0,1 {f(cx+r*math.cos(a2))},{f(cy+r*math.sin(a2))} Z", rk, sw=4))
        am = math.radians(-90 + i * 90)
        lx, ly = cx + r * 0.58 * math.cos(am), cy + r * 0.58 * math.sin(am)
        ln = t.split("\n")
        s.ekle(satirlar(lx, ly - (len(ln) - 1) * 28 + 16, ln, 46, kalin=True))
    s.ekle(circle(cx, cy, 48, P["koyu_gri"], sw=4))
    s.ekle(poly([(cx - 46, 40), (cx + 46, 40), (cx, 160)], P["kirmizi"], sw=4))
    s.ekle(yazi(1220, 120, "INSTRUCTION WHEEL", 54, P["lacivert"], True))
    s.ekle(kisi("kerem_on_gosteren", 1180, 980, 470, ayna=True) if "kerem_on_gosteren" in D else "")
    s.ekle(kisi("ece_on_duz", 1420, 980, 440))
    s.ekle(ad_etiketi(1180, 950, "Kerem", 44), ad_etiketi(1420, 950, "Ece", 44))
    return kaydet(s, K + "P06")

# ------------------------------------------------------------------ P07 saat 10.30 / 10.35: tahta temizlendi
def P07():
    s = Sahne(W, 1000)
    pw, ph = 785, 980
    for i, (zaman, dolu) in enumerate((("10:30", True), ("10:35", False))):
        x = 10 + i * 795
        ic = [rect(0, 0, pw, 700, "#F5EEDC", sw=0), rect(0, 700, pw, 280, "#E3CFA6", sw=0), line(0, 700, pw, 700, sw=3)]
        ic.append(tahta(50, 170, 520, 330, ["12 + 5 = 17", "9 - 3 = 6"] if dolu else None, 56))
        ic.append(pencere(620, 190, 130, 250))
        ic.append(rect(60, 760, 300, 26, P["ahsap"], rx=6, sw=3) + rect(80, 786, 20, 170, P["kahve"], sw=2) + rect(320, 786, 20, 170, P["kahve"], sw=2))
        for k in range(4): ic.append(kitap(110 + k * 8, 730 - k * 34, 200, 34, [R["red"], R["blue"], R["green"], R["yellow"]][k]))
        if dolu:
            ic.append(parca("yusuf_yan_duz", 600, 960, yukseklik=430, ayna=True))
        else:
            ic.append(parca("yusuf_arka", 420, 960, yukseklik=430))
            ic.append(rect(470, 470, 70, 40, "#5E86C9", rx=8, sw=3))
        panel(s, x, 10, pw, ph, ic)
        s.ekle(dijital(x + pw - 140, 90, zaman, 52))
    return kaydet(s, K + "P07")

# ------------------------------------------------------------------ P08 görev listesi + numaralı çocuklar
def P08():
    s = Sahne(W, 1050)
    duvar_zemin(s, h=1050, z=700)
    s.ekle(rect(38, 28, 804, 444, "#9C6B3F", rx=6, sw=3), rect(50, 40, 780, 420, "#3F6B4F", sw=3))
    s.ekle(yazi(440, 110, "CLASS HELPERS", 54, "#FFE58A", True))
    for i, t in enumerate(["Ece: water the plants", "Kerem: clean the board", "Ayşe: open the window", "Yusuf: give out the books"]):
        s.ekle(yazi(90, 190 + i * 72, t, 46, "#FFFFFF", hiza="start"))
    s.ekle(pencere(1230, 80, 300, 330, acik=True))
    # 1 Ayşe pencere
    s.ekle(kisi("ayse_yan_yukari", 1300, 1010, 420))
    # 2 Ece çiçek sulama
    s.ekle(rect(880, 610, 240, 24, P["ahsap"], rx=6, sw=3), rect(900, 634, 20, 300, P["kahve"], sw=2), rect(1080, 634, 20, 300, P["kahve"], sw=2))
    s.ekle(parca("saksi_bitki", 960, 612, yukseklik=170), parca("sulama_kabi", 1080, 540, yukseklik=100, capa="merkez", ayna=True))
    s.ekle(kisi("ece_yan_duz", 1180, 1010, 390, ayna=True))
    # 3 Yusuf kitap dağıtıyor
    s.ekle(kisi("yusuf_yan_duz", 650, 1010, 420))
    for k in range(4): s.ekle(kitap(680 - k * 4, 760 - k * 30, 150, 30, [R["red"], R["blue"], R["green"], R["yellow"]][k]))
    s.ekle(sira(330, 800, 230, bacak=180), kitap(360, 770, 120, 30, R["orange"]))
    # 4 Kerem tahta
    s.ekle(kisi("kerem_arka", 200, 1010, 390), rect(230, 520, 70, 40, "#5E86C9", rx=8, sw=3))
    for n, (x, y) in enumerate(((1300, 540), (1180, 560), (650, 540), (200, 570)), 1):
        s.ekle(numara(x, y, n, 36, P["acik_sari"], 46))
    return kaydet(s, K + "P08")

# ------------------------------------------------------------------ P09 alışveriş listesi + masadaki eşyalar (cetvel yok)
def P09():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EAF2F8", sw=0), rect(0, 700, W, 300, "#D9C7A6", sw=0), line(0, 700, W, 700, sw=3))
    s.ekle(rect(40, 40, 560, 640, "#FFFDF5", rx=10, sw=4), rect(40, 40, 560, 110, P["mavi"], rx=10, sw=4), rect(43, 130, 554, 20, P["mavi"], sw=0))
    s.ekle(yazi(320, 115, "SHOPPING LIST", 52, "#FFFFFF", True))
    for i, t in enumerate(["2 notebooks", "3 pencils", "1 eraser", "1 ruler", "1 glue stick"]):
        s.ekle(yazi(90, 240 + i * 95, "• " + t, 50, hiza="start"))
    # masa (üstten eğik görünüm)
    s.ekle(poly([(700, 420), (1540, 420), (1590, 720), (650, 720)], "#E9C99A", sw=4), rect(650, 720, 940, 34, P["kahve"], sw=3))
    s.ekle(defter(760, 450, 170, 220, R["green"]), defter(960, 450, 170, 220, R["orange"]))
    for k, rk in enumerate((R["red"], R["blue"], R["yellow"])):
        s.ekle(kurşun(1170, 480 + k * 60, 250, rk))
    s.ekle(silgi(1260, 670, 130))
    s.ekle(yapistirici(1510, 700, 170))
    s.ekle(kisi("kerem_yan_duz", 610, 990, 420) if False else "")
    s.ekle(kisi("kerem_on_duz", 1380, 1000, 0.01) if False else "")
    s.ekle(kisi("anne_yan_gosteren", 330, 1000, 300) if False else "")
    s.ekle(ad_etiketi(1120, 820, "Kerem's things", 48))
    return kaydet(s, K + "P09")

# ------------------------------------------------------------------ P10 sınıf krokisi (BOOKCASE yanında 3 numara)
def P10():
    s = Sahne(W, 1000)
    x0, y0, w, h = kroki_cerceve(s, 260, 40, 1080, 920)
    s.ekle(rect(560, 50, 480, 70, "#3F6B4F", sw=3), yazi(800, 102, "BOARD", 46, "#FFFFFF", True))
    s.ekle(rect(1060, 150, 250, 100, "#C99B6A", rx=8, sw=3), yazi(1185, 215, "TEACHER", 42 + 2, kalin=True))
    s.ekle(rect(245, 760, 30, 170, "#8A5A35", sw=3), yazi(150, 860, "DOOR", 46, kalin=True))
    s.ekle(rect(1325, 300, 30, 460, "#BFE3F5", sw=3), yazi(1470, 545, "WINDOW", 44, kalin=True))
    s.ekle(rect(275, 420, 70, 200, "#B98552", sw=3), yazi(130, 535, "BOOK-", 44, kalin=True), yazi(130, 585, "CASE", 44, kalin=True))
    s.ekle(circle(330, 200, 50, P["yesil"], sw=3), yazi(330, 290, "BIN", 44, kalin=True))
    s.ekle(rect(1140, 840, 150, 95, "#C9D3DD", rx=8, sw=3), yazi(950, 905, "COMPUTER", 44, kalin=True))
    n = 1
    for r in range(3):
        for c in range(2):
            cx = 560 + c * 380; cy = 360 + r * 190
            s.ekle(kroki_sira(cx, cy), numara(cx, cy, n, 36, "#FFFFFF", 46))
            n += 1
    return kaydet(s, K + "P10")

# ------------------------------------------------------------------ P11 okul kırtasiye köşesi: fiyat etiketleri
def fiyat(cx, cy, ad, tl):
    """İki satırlı fiyat etiketi: ad / fiyat (cy = etiket ortası)."""
    w = max(genislik(ad, 44, True), genislik(f"{tl} TL", 48, True)) + 34
    return (rect(cx - w / 2, cy - 56, w, 112, "#FFF4C2", rx=10, sw=3) + yazi(cx, cy - 8, ad, 44, kalin=True)
            + yazi(cx, cy + 44, f"{tl} TL", 48, P["kirmizi"], True))

def P11():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#FDF3E4", sw=0), rect(0, 820, W, 180, "#D9C7A6", sw=0), line(0, 820, W, 820, sw=3))
    s.ekle(rect(30, 30, 1100, 700, "#E3C79B", rx=8, sw=4))
    for k in range(2): s.ekle(rect(30, 360 + k * 340, 1100, 26, P["kahve"], sw=3))
    # üst raf
    s.ekle(*(kurşun(90, 110 + j * 44, 250, rk) for j, rk in enumerate((R["red"], R["blue"], R["green"]))))
    s.ekle(fiyat(210, 290, "pencil", 3))
    s.ekle(silgi(520, 160, 150), fiyat(520, 290, "eraser", 2))
    s.ekle(cetvel(700, 140, 380, 60), fiyat(890, 290, "ruler", 4))
    # alt raf
    s.ekle(yapistirici(150, 570, 150), yapistirici(240, 570, 150, R["green"]), fiyat(200, 640, "glue stick", 6))
    s.ekle(defter(480, 405, 130, 165, R["blue"]), defter(510, 415, 130, 165, R["red"]), fiyat(570, 640, "notebook", 8))
    s.ekle(makas(900, 500, 220, R["orange"], -20), fiyat(920, 640, "scissors", 7))
    s.ekle(kisi("esnaf_yan_duz", 1280, 990, 600, ayna=True))
    s.ekle(kisi("ece_yan_duz", 900, 1000, 0.01) if False else "")
    s.ekle(kisi("ece_on_duz", 1480, 1000, 400))
    ex, ey = bas_konum("ece", 1480, 1000, 400)
    o, w, h = balon(1140, 60, "A ruler and a glue stick, please.", 44, 440, kuyruk=(1470, ey - 75))
    s.ekle(o)
    s.ekle(ad_etiketi(1480, 960, "Ece", 44))
    return kaydet(s, K + "P11")

# ------------------------------------------------------------------ P12 kayıp eşya dolabı A-B-C
def P12():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F5EEDC", sw=0), rect(0, 860, W, 140, "#E3CFA6", sw=0), line(0, 860, W, 860, sw=3))
    s.ekle(rect(40, 30, 960, 820, "#C99B6A", rx=10, sw=4), rect(70, 120, 900, 700, "#F2E3C9", sw=3))
    s.ekle(yazi(520, 95, "LOST AND FOUND", 54, "#FFFFFF", True))
    for k in range(3):
        y = 120 + k * 235
        s.ekle(rect(70, y + 205, 900, 26, P["kahve"], sw=3))
        s.ekle(etiket(130, y + 110, "ABC"[k], 56, "#FFFFFF"))
    # A: kırmızı kutu + mavi fermuar, cetvel
    def kk(cx, cy, govde, fer):
        w = 300; h = 120
        return (rect(cx - w / 2, cy - h / 2, w, h, govde, rx=50, sw=4) + line(cx - w * 0.42, cy - 18, cx + w * 0.42, cy - 18, sw=12, color=fer)
                + line(cx - w * 0.42, cy - 18, cx + w * 0.42, cy - 18, sw=3) .replace("stroke-width", 'stroke-opacity="0.0" stroke-width') + circle(cx + w * 0.42, cy - 18, 12, "#C9CDD2", sw=2.5))
    s.ekle(kk(420, 260, R["red"], R["blue"]), cetvel(620, 250, 300, 50))
    s.ekle(kk(420, 495, R["blue"], R["yellow"]), parca("okul_cantasi", 800, 555, yukseklik=190))
    s.ekle(kk(420, 730, R["blue"], R["red"]), parca("su_matarasi", 790, 790, yukseklik=180))
    s.ekle(kisi("yusuf_yan_gosteren", 1250, 990, 450, ayna=True) if "yusuf_yan_gosteren" in D else kisi("yusuf_on_gosteren", 1250, 990, 450))
    yx, yy = bas_konum("yusuf", 1250, 990, 450)
    o, w, h = balon(1060, 80, "My pencil case is blue. It has a yellow zip.", 44, 500, kuyruk=(1250, yy - 10))
    s.ekle(o)
    s.ekle(ad_etiketi(1250, 950, "Yusuf", 44))
    return kaydet(s, K + "P12")

# ------------------------------------------------------------------ P13 numaralı sınıf eşyaları (bilgisayar = 3)
def P13():
    s = Sahne(W, H)
    duvar_zemin(s, z=700)
    s.ekle(parca("akilli_tahta", 560, 470, genislik=600))
    s.ekle(parca("saat_duvar", 1000, 200, yukseklik=150, capa="merkez"))
    s.ekle(parca("kitaplik", 140, 760, yukseklik=520))
    s.ekle(rect(1180, 560, 360, 26, P["ahsap"], rx=6, sw=3), rect(1200, 586, 22, 250, P["kahve"], sw=2), rect(1498, 586, 22, 250, P["kahve"], sw=2))
    s.ekle(parca("bilgisayar", 1360, 562, yukseklik=230))
    s.ekle(parca("cop_kutusu_sinif", 1000, 900, yukseklik=210))
    s.ekle(kisi("kerem_arka", 700, 990, 400))
    s.ekle(kisi("ogrt_k_yan_gosteren", 380, 990, 560))
    for n, (x, y) in enumerate(((1090, 140), (140, 190), (1360, 260), (1000, 650), (560, 170)), 1):
        s.ekle(numara(x, y, n, 38, P["acik_sari"], 48))
    s.ekle(ad_etiketi(700, 545, "Kerem", 44))
    return kaydet(s, K + "P13")

# ------------------------------------------------------------------ P14 MY ART BAG kontrol listesi
def tik(cx, cy, var):
    if var: return circle(cx, cy, 34, "#CDEFC4", sw=3) + yazi(cx, cy + 20, "✓", 58, "#2E8B3E", True)
    return circle(cx, cy, 34, "#F9D0CE", sw=3) + yazi(cx, cy + 20, "✗", 58, P["kirmizi"], True)

def P14():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F3EEF8", sw=0))
    s.ekle(poster(40, 30, 900, 940, "MY ART BAG", P["mor"], 56))
    satir = [("crayons", True, lambda x, y: parca("boya_kalemi", x, y + 50, yukseklik=100)),
             ("scissors", False, lambda x, y: makas(x, y, 130, R["blue"], -15)),
             ("glue stick", True, lambda x, y: yapistirici(x, y + 50, 110)),
             ("paper", True, lambda x, y: kagit(x - 50, y - 40, 90, 80, "#FFFFFF", -8) + kagit(x - 35, y - 32, 90, 80, "#FCEFC7", 6)),
             ("ruler", False, lambda x, y: cetvel(x - 80, y - 20, 160, 40))]
    for i, (ad, var, ik) in enumerate(satir):
        y = 230 + i * 150
        s.ekle(line(80, y + 72, 900, y + 72, sw=2, color=P["gri"]))
        s.ekle(ik(170, y), yazi(300, y + 18, ad, 52, hiza="start"), tik(820, y, var))
    s.ekle(parca("okul_cantasi", 1150, 800, yukseklik=330))
    s.ekle(kisi("ece_on_gosteren", 1420, 990, 470, ayna=True) if False else kisi("ece_on_duz", 1430, 990, 450))
    s.ekle(ad_etiketi(1430, 950, "Ece", 44))
    return kaydet(s, K + "P14")

# ------------------------------------------------------------------ P15 Yusuf'un sırası (fotoğraf)
def P15():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#2F3640", sw=0), rect(30, 30, W - 60, H - 60, "#FFFFFF", rx=10, sw=0))
    s.ekle(rect(60, 60, W - 120, 640, "#F5EEDC", sw=0), rect(60, 700, W - 120, 240, "#E3CFA6", sw=0), line(60, 700, W - 60, 700, sw=3))
    # sıra
    s.ekle(rect(330, 470, 640, 34, P["ahsap"], rx=6, sw=3.5), rect(360, 504, 28, 400, P["kahve"], sw=3), rect(910, 504, 28, 400, P["kahve"], sw=3))
    s.ekle(kitap(400, 420, 230, 50, R["green"]))
    s.ekle(kalem_kutusu(810, 440, 230, R["purple"]))
    for k, rk in enumerate((R["red"], R["blue"])): s.ekle(kurşun(730 + k * 40, 420, 120, rk, -60))
    s.ekle(parca("okul_cantasi", 650, 900, yukseklik=250))
    # sandalye + cetvel
    s.ekle(parca("sandalye_tahta", 1220, 905, yukseklik=430))
    s.ekle(cetvel(1110, 655, 230, 44))
    s.ekle(etiket(800, 150, "Yusuf's desk", 54, P["acik_sari"]))
    return kaydet(s, K + "P15")

# ------------------------------------------------------------------ P16 sütun grafiği: sanat odasındaki malzemeler
def P16():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#FBF6EE", sw=0))
    def ciz(fig, ax):
        et = ["scissors", "glue", "brushes", "crayons"]; dg = [8, 5, 10, 6]
        ax.bar(et, dg, color=["#F2A3A0", "#C6A7E0", "#9CD3A8", "#F7C873"], edgecolor="#3A3A3A", linewidth=1.8, width=0.6, zorder=3)
        ax.set_ylim(0, 12); ax.set_yticks(range(0, 13, 2))
        ax.grid(axis="y", color="#D5DAE0", linewidth=1, zorder=0)
        ax.set_ylabel("How many?", fontsize=26, fontweight="bold")
        ax.set_title("Things in the Art Room", fontsize=30, fontweight="bold", color="#34507A", pad=16)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
        ax.tick_params(axis="x", labelsize=26); ax.tick_params(axis="y", labelsize=26)
    uri, (pw, ph) = grafik_png(ciz, 8.4, 5.6)
    gw = 1120; gh = gw * ph / pw
    s.ekle(rect(20, 20, gw + 40, H - 40, "#FFFFFF", rx=16, sw=4), gomulu_resim(uri, 40, 40 + (H - 80 - gh) / 2, gw, gh))
    s.ekle(kisi("ayse_on_gosteren", 1380, 980, 480))
    s.ekle(parca("boya_paleti", 1380, 300, yukseklik=180, capa="merkez"))
    s.ekle(ad_etiketi(1380, 940, "Ayşe", 44))
    return kaydet(s, K + "P16")

# ------------------------------------------------------------------ P17 bilmece kartı (cevap: clock)
def P17():
    s = Sahne(W, H)
    duvar_zemin(s, z=720)
    s.ekle(parca("kitaplik", 1440, 720, yukseklik=430))
    s.ekle(rect(80, 60, 900, 600, "#FFF8E1", rx=20, sw=5), rect(80, 60, 900, 110, P["turuncu"], rx=20, sw=5), rect(83, 150, 894, 20, P["turuncu"], sw=0))
    s.ekle(yazi(530, 135, "RIDDLE TIME", 58, "#FFFFFF", True))
    for i, t in enumerate(["I am on the wall.", "I am round.", "I have numbers", "and two hands.", "What am I?"]):
        s.ekle(yazi(130, 260 + i * 88, t, 54, P["lacivert"] if i == 4 else None, i == 4, hiza="start"))
    s.ekle(kisi("ece_on_gosteren", 1120, 990, 470, ayna=True) if "ece_on_gosteren" in D else kisi("ece_on_duz", 1120, 990, 470))
    s.ekle(kisi("kerem_yan_oturan", 520, 990, 330) if "kerem_yan_oturan" in D else "")
    s.ekle(kisi("yusuf_yan_oturan", 760, 990, 340) if "yusuf_yan_oturan" in D else "")
    s.ekle(ad_etiketi(1120, 950, "Ece", 44))
    return kaydet(s, K + "P17")

# ------------------------------------------------------------------ P18 tahtada resimli sözcük listesi (rular)
def P18():
    s = Sahne(W, H)
    duvar_zemin(s, z=760)
    s.ekle(rect(38, 38, 1124, 664, "#9C6B3F", rx=6, sw=3), rect(50, 50, 1100, 640, "#FFFFFF", sw=3))
    s.ekle(yazi(600, 125, "Kerem's words", 56, P["lacivert"], True))
    ik = [lambda x, y: kurşun(x - 90, y, 180, R["red"]), lambda x, y: cetvel(x - 100, y - 25, 200, 50),
          lambda x, y: silgi(x, y, 150), lambda x, y: defter(x - 55, y - 70, 110, 140, R["green"])]
    for i, (w_, f_) in enumerate(zip(["pencil", "rular", "eraser", "notebook"], ik)):
        cx = 170 + (i % 2) * 500; cy = 260 + (i // 2) * 250
        s.ekle(f_(cx, cy), yazi(cx + 150, cy + 22, w_, 62, P["koyu_gri"], hiza="start"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1300, 990, 600, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 1000, 990, 400, ayna=True) if False else kisi("kerem_arka", 950, 1000, 390))
    s.ekle(ad_etiketi(950, 970, "Kerem", 44))
    return kaydet(s, K + "P18")

# ------------------------------------------------------------------ P19 haftalık ders programı (English: Mon, Wed, Thu)
PROGRAM = {"Mon": ["English", "Maths", "Turkish", "PE"], "Tue": ["Maths", "Science", "Art", "Turkish"],
           "Wed": ["Turkish", "English", "Maths", "Music"], "Thu": ["Science", "Turkish", "English", "PE"],
           "Fri": ["Maths", "Art", "Turkish", "Music"]}
def P19():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EEF4FA", sw=0))
    s.ekle(rect(20, 20, W - 40, 110, P["lacivert"], rx=14, sw=4), yazi(800, 98, "CLASS 3-A TIMETABLE", 58, "#FFFFFF", True))
    gun = list(PROGRAM)
    sw_ = [150] + [282] * 5
    rows = [[str(i + 1)] + [PROGRAM[g][i] for g in gun] for i in range(4)]
    o, th = tablo(30, 160, sw_, 180, [""] + gun, rows, bas_dolgu=P["mavi"], boy=48, bas_boy=50, bas_h=100)
    s.ekle(o)
    return kaydet(s, K + "P19")

# ------------------------------------------------------------------ P20 salı çizelgesi + saat 11:10
def P20():
    s = Sahne(W, H)
    duvar_zemin(s, z=760)
    s.ekle(rect(60, 60, 680, 680, "#FFFDF5", rx=14, sw=4), rect(60, 60, 680, 120, R["green"], rx=14, sw=4), rect(63, 160, 674, 20, R["green"], sw=0))
    s.ekle(yazi(400, 142, "TUESDAY", 60, "#FFFFFF", True))
    for i, (zm, d) in enumerate((("9:00", "Maths"), ("10:00", "Music"), ("11:00", "Art"), ("12:00", "PE"))):
        y = 290 + i * 120
        s.ekle(yazi(110, y, zm, 54, P["kirmizi"], True, hiza="start"), yazi(380, y, d, 56, hiza="start"))
        s.ekle(line(100, y + 40, 700, y + 40, sw=2, color=P["gri"]))
    s.ekle(saat(1180, 260, 190, 11, 10))
    s.ekle(sira(860, 800, 420, bacak=170), kisi("ayse_yan_oturan", 1350, 1000, 360, ayna=True))
    s.ekle(parca("boya_paleti", 1000, 760, yukseklik=90, capa="merkez"), firca(1080, 790, 120, R["blue"], -20))
    s.ekle(ad_etiketi(1350, 960, "Ayşe", 44))
    return kaydet(s, K + "P20")

# ------------------------------------------------------------------ ortak sütun grafiği (büyük yazı)
def bar(baslik, et, dg, renk, ust, ylabel="Number of pupils", adim=2, w_in=8.4, h_in=5.6):
    def ciz(fig, ax):
        ax.bar(et, dg, color=renk, edgecolor="#3A3A3A", linewidth=1.8, width=0.6, zorder=3)
        ax.set_ylim(0, ust); ax.set_yticks(range(0, ust + 1, adim))
        ax.grid(axis="y", color="#D5DAE0", linewidth=1, zorder=0)
        ax.set_ylabel(ylabel, fontsize=24, fontweight="bold")
        ax.set_title(baslik, fontsize=29, fontweight="bold", color="#34507A", pad=16)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
        ax.tick_params(axis="x", labelsize=25); ax.tick_params(axis="y", labelsize=25)
    return grafik_png(ciz, w_in, h_in)

# ------------------------------------------------------------------ P21 akıllı tahtada en sevilen dersler grafiği
def P21():
    s = Sahne(W, H)
    duvar_zemin(s, z=800)
    uri, (pw, ph) = bar("Our Favourite Lessons", ["maths", "music", "art", "PE", "English"], [7, 4, 6, 9, 5],
                        ["#9EC6EE", "#C6A7E0", "#F2A3A0", "#9CD3A8", "#F7C873"], 10, w_in=9.0, h_in=5.8)
    gw = 1180; gh = gw * ph / pw
    s.ekle(rect(30, 20, gw + 40, gh + 40, "#E6E8EB", rx=10, sw=4), rect(45, 35, gw + 10, gh + 10, "#FFFFFF", sw=2), gomulu_resim(uri, 50, 40, gw, gh))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1400, 990, 620, ayna=True))
    s.ekle(parca("kerem_yan_oturan", 1050, 1000, yukseklik=250, ayna=True) if False else "")
    return kaydet(s, K + "P21")

# ------------------------------------------------------------------ P22 çetele: en sevilen mevsim
def cetele(x, y, n, boy=70):
    o = ""
    for g in range(n // 5 + (1 if n % 5 else 0)):
        k = min(5, n - g * 5); gx = x + g * 150
        for i in range(min(k, 4)):
            o += line(gx + i * 26, y - boy / 2, gx + i * 26, y + boy / 2, sw=7, color="#2A2A2A")
        if k == 5: o += line(gx - 14, y + boy * 0.35, gx + 92, y - boy * 0.35, sw=7, color=P["kirmizi"])
    return o

def P22():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F4F1EA", sw=0))
    s.ekle(poster(30, 30, 1150, 940, "FAVOURITE SEASONS", P["yesil"], 54))
    ik = {"winter": lambda x, y: parca("kardan_adam", x, y, yukseklik=120, capa="merkez"),
          "spring": lambda x, y: agac(x, y + 60, 130, "ilkbahar"),
          "summer": lambda x, y: gunes(x, y, 36),
          "autumn": lambda x, y: parca("sonbahar_agaci", x, y, yukseklik=125, capa="merkez")}
    for i, (m, n) in enumerate((("winter", 6), ("spring", 4), ("summer", 9), ("autumn", 3))):
        y = 245 + i * 185
        s.ekle(line(60, y + 92, 1150, y + 92, sw=2, color=P["gri"]))
        s.ekle(ik[m](120, y), yazi(220, y + 20, m, 56, kalin=True, hiza="start"))
        s.ekle(cetele(600, y, n))
    s.ekle(kisi("yusuf_on_gosteren", 1400, 990, 480, ayna=True))
    s.ekle(ad_etiketi(1400, 950, "Yusuf", 44))
    return kaydet(s, K + "P22")

# ------------------------------------------------------------------ P23 koridor kapıları, Kerem gitarla
def P23():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, 760, "#EFE7D6", sw=0), rect(0, 760, W, 240, "#CFC3AE", sw=0), line(0, 760, W, 760, sw=4))
    adlar = [("ART ROOM", R["pink"]), ("MUSIC ROOM", R["purple"]), ("SCIENCE LAB", R["green"]), ("LIBRARY", R["blue"])]
    for i, (a, rk) in enumerate(adlar):
        cx = 205 + i * 397
        s.ekle(parca("kapi_on", cx, 760, yukseklik=440))
        w = genislik(a, 46, True) + 40
        s.ekle(rect(cx - w / 2, 150, w, 90, rk, rx=12, sw=4), yazi(cx, 212, a, 46, "#FFFFFF", True))
    s.ekle(kisi("kerem_yan_yuruyen", 900, 990, 420))
    s.ekle(parca("gitar", 990, 860, yukseklik=300, capa="merkez", aci=20))
    s.ekle(ad_etiketi(700, 900, "Kerem", 44))
    return kaydet(s, K + "P23")

# ------------------------------------------------------------------ P24 tahtada toplama, Kerem "Twelve!"
def P24():
    s = Sahne(W, H)
    duvar_zemin(s, z=720)
    s.ekle(tahta(60, 60, 640, 320, ["8 + 4 = ?"], 90))
    s.ekle(kisi("ogrt_k_yan_gosteren", 800, 970, 600, ayna=True))
    s.ekle(sira(1050, 760, 480, bacak=200), parca("abakus", 1180, 762, yukseklik=170), kitap(1330, 720, 170, 40, R["blue"]))
    s.ekle(kisi("kerem_on_el_sallayan", 1400, 1000, 430) if "kerem_on_el_sallayan" in D else "")
    kx, ky = bas_konum("kerem", 1400, 1000, 430)
    o, w, h = balon(1050, 170, "Twelve!", 64, 400, kuyruk=(1390, ky - 60), kalin=True)
    s.ekle(o)
    s.ekle(ad_etiketi(1400, 960, "Kerem", 44))
    return kaydet(s, K + "P24")

# ------------------------------------------------------------------ P25 dört çocuk, dört balon (hobi → ders)
def P25():
    s = Sahne(W, H)
    arka(s, "ap_okul_bahce", W, H)
    cocuk = [("ece_on_duz", "Ece", "I love painting pictures."), ("kerem_on_duz", "Kerem", "I love numbers."),
             ("ayse_on_duz", "Ayşe", "I love songs and the piano."), ("yusuf_on_duz", "Yusuf", "I love running and jumping.")]
    for i, (ad, n, m) in enumerate(cocuk):
        x = 210 + i * 395
        s.ekle(kisi(ad, x, 990, 400 if ad[0] in "ek" else 430))
        o, w, h = balon(x - 180, 40 + (i % 2) * 190, m, 44, 360, kuyruk=(x, 990 - 420 * 0.8 - 20), min_w=360)
        s.ekle(o)
        s.ekle(ad_etiketi(x, 950, n, 44))
    return kaydet(s, K + "P25")

# ------------------------------------------------------------------ P26 Kerem'in çantasından çıkanlar
def P26():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EAF2F8", sw=0), rect(0, 720, W, 280, "#D9C7A6", sw=0), line(0, 720, W, 720, sw=3))
    s.ekle(poly([(300, 400), (1300, 400), (1360, 700), (240, 700)], "#E9C99A", sw=4), rect(240, 700, 1120, 34, P["kahve"], sw=3))
    s.ekle(parca("abakus", 480, 640, yukseklik=210))
    s.ekle(parca("boya_paleti", 860, 560, yukseklik=190, capa="merkez"))
    s.ekle(firca(1010, 640, 200, R["red"], -25), firca(1050, 660, 200, R["blue"], -25))
    s.ekle(parca("okul_cantasi", 1430, 720, yukseklik=260))
    s.ekle(kisi("kerem_on_gosteren", 140, 1000, 460) if "kerem_on_gosteren" in D else kisi("kerem_on_duz", 140, 1000, 460))
    s.ekle(etiket(800, 120, "Kerem's bag today", 56, P["acik_sari"]))
    return kaydet(s, K + "P26")

# ------------------------------------------------------------------ P27 okul kulüpleri afişi
def P27():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F5EEDC", sw=0), rect(0, 860, W, 140, "#E3CFA6", sw=0))
    s.ekle(rect(30, 30, 1160, 940, "#C99B6A", rx=10, sw=4), rect(55, 55, 1110, 890, "#FFFDF5", sw=3))
    s.ekle(yazi(610, 140, "SCHOOL CLUBS", 62, P["lacivert"], True))
    kul = [("Art Club", "Monday", "boya_paleti"), ("Sports Club", "Tuesday", "futbol_topu"),
           ("Music Club", "Wednesday", "gitar"), ("Science Club", "Friday", "mikroskop")]
    for i, (a, g, ik) in enumerate(kul):
        x = 85 + (i % 2) * 545; y = 200 + (i // 2) * 370
        s.ekle(rect(x, y, 505, 340, ["#FBE8EF", "#E3F1F7", "#F1E3F7", "#E8F4DD"][i], rx=16, sw=3))
        s.ekle(parca(ik, x + 252, y + 125, yukseklik=150, capa="merkez") if oran(ik) <= 1.2 else parca(ik, x + 252, y + 125, genislik=190, capa="merkez"))
        s.ekle(yazi(x + 252, y + 255, a, 50, kalin=True), yazi(x + 252, y + 315, g, 48, P["kirmizi"], True))
    s.ekle(kisi("ayse_on_duz", 1400, 990, 470))
    s.ekle(ad_etiketi(1400, 950, "Ayşe", 44))
    return kaydet(s, K + "P27")

# ------------------------------------------------------------------ P28 Ece ile Kerem mesajlaşıyor
def P28():
    s = Sahne(W, H)
    arka(s, "ap_salon", W, H)
    s.ekle(telefon(450, 30, 700, 940, "Kerem", [(True, "Hi Kerem! What lessons do we have on Monday?"),
                                                (False, "Maths, English and PE."), (True, "Thanks!")], 46, avatar="kerem"))
    s.ekle(kisi("ece_yan_oturan", 230, 990, 380))
    s.ekle(ad_etiketi(230, 560, "Ece", 44))
    return kaydet(s, K + "P28")

# ------------------------------------------------------------------ P29 takvim: APRIL, 15'inde pasta
def P29():
    s = Sahne(W, H)
    duvar_zemin(s, z=820)
    o, th = takvim(30, 30, 1180, "April", 30, 3, isaret={15: (P["acik_sari"], ikon_pasta, None)}, baslik_renk=R["green"], boy=54)
    s.ekle(o)
    s.ekle(kisi("kerem_on_gosteren", 1320, 990, 480, ayna=True) if False else kisi("kerem_on_duz", 1400, 990, 470))
    s.ekle(etiket(1400, 330, "My birthday!", 46, P["acik_sari"]))
    s.ekle(ad_etiketi(1400, 950, "Kerem", 44))
    return kaydet(s, K + "P29")

# ------------------------------------------------------------------ P30 pencereden karlı bahçe, Ayşe montlu
def P30():
    s = Sahne(W, H)
    duvar_zemin(s, z=800, duvar="#EDE4F2", zemin="#CDB89A")
    x, y, w, h = 120, 70, 860, 640
    ic = [rect(0, 0, w, h, "#CFE3F2", sw=0), rect(0, h * 0.68, w, h * 0.32, "#FFFFFF", sw=0),
          parca("kardan_adam", 300, h * 0.95, yukseklik=300), parca("mustakil_ev", 680, h * 0.72, yukseklik=220)]
    for i in range(30): ic.append(circle(30 + (i * 97) % (w - 40), 25 + (i * 53) % (h * 0.6), 9, "#FFFFFF", sw=1.5))
    panel(s, x, y, w, h, ic)
    s.ekle(rect(x - 16, y - 16, w + 32, h + 32, "none", sw=0), line(x + w / 2, y, x + w / 2, y + h, sw=12, color="#FFFFFF"), line(x, y + h / 2, x + w, y + h / 2, sw=12, color="#FFFFFF"))
    s.ekle(rect(x - 14, y - 14, w + 28, h + 28, "none", sw=4), rect(x - 30, y + h + 14, w + 60, 30, "#FFFFFF", rx=6, sw=3))
    s.ekle(kisi("ayse_on_montlu_bereli", 1260, 990, 520))
    s.ekle(parca("atki", 1480, 780, yukseklik=120, capa="merkez"), parca("eldiven_kis", 1100, 850, yukseklik=110, capa="merkez"))
    s.ekle(ad_etiketi(1260, 950, "Ayşe", 44))
    return kaydet(s, K + "P30")

# ------------------------------------------------------------------ P31 Ayşe'nin bavulu (yaz eşyaları)
def P31():
    s = Sahne(W, H)
    duvar_zemin(s, z=640, duvar="#E6F1F7", zemin="#D8C3A0")
    # açık bavul: kapak üstte, gövde altta
    s.ekle(rect(200, 140, 900, 360, "#3F7FC1", rx=30, sw=4), rect(230, 170, 840, 300, "#9FC6EA", rx=20, sw=3))
    s.ekle(rect(200, 520, 900, 400, "#3F7FC1", rx=30, sw=4), rect(230, 550, 840, 340, "#CFE3F2", rx=20, sw=3))
    s.ekle(parca("gunes_gozlugu", 420, 320, genislik=260, capa="merkez"), parca("gunes_sapkasi", 850, 330, genislik=300, capa="merkez"))
    s.ekle(parca("mayo", 380, 720, yukseklik=250, capa="merkez"), parca("sandalet", 660, 760, genislik=220, capa="merkez") if "sandalet" in D else "")
    s.ekle(parca("sort", 920, 720, yukseklik=220, capa="merkez") if "sort" in D else "")
    s.ekle(kisi("ayse_on_mutlu", 1360, 990, 480))
    s.ekle(etiket(1360, 120, "Ayşe's suitcase", 50, P["acik_sari"]))
    s.ekle(ad_etiketi(1360, 950, "Ayşe", 44))
    return kaydet(s, K + "P31")

# ------------------------------------------------------------------ P32 doğa günlüğü: aynı ağaç dört ay
def P32():
    s = Sahne(W, 1060)
    pw, ph = 785, 520
    poz = [(10, 10), (805, 10), (10, 540), (805, 540)]
    ayl = [("JANUARY", "kis", "#DCE9F5", True), ("APRIL", "ilkbahar", "#E3F4FB", False), ("JULY", "yaz", "#D7EEFB", False), ("?", "sonbahar", "#F4E9DA", False)]
    for i, ((x, y), (ad, m, gok, kar_)) in enumerate(zip(poz, ayl)):
        ic = [rect(0, 0, pw, ph, gok, sw=0), rect(0, 400, pw, 120, "#FFFFFF" if kar_ else "#A8D08D" if m != "sonbahar" else "#D9B26B", sw=0)]
        if m == "sonbahar": ic.append(parca("sonbahar_agaci", 400, 430, yukseklik=360))
        else: ic.append(agac(400, 430, 360, m))
        if kar_:
            for k in range(18): ic.append(circle(40 + (k * 83) % 700, 30 + (k * 47) % 330, 8, "#FFFFFF", sw=1.5))
            ic.append(rect(0, 395, pw, 20, "#FFFFFF", sw=0))
        if m == "yaz": ic.append(gunes(680, 90, 45))
        panel(s, x, y, pw, ph, ic)
        if ad == "?":
            s.ekle(soru_balonu(x + 20, y + 20, 140, 100, boy=72))
        else:
            s.ekle(etiket(x + 20 + genislik(ad, 48, True) / 2 + 14, y + 60, ad, 48, "#FFFFFF"))
    return kaydet(s, K + "P32")

# ------------------------------------------------------------------ P33 yağmurlu gün grafiği
def P33():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EEF3F8", sw=0))
    uri, (pw, ph) = bar("Rainy Days in Our Town", ["winter", "spring", "summer", "autumn"], [14, 9, 2, 11],
                        ["#9EC6EE", "#9CD3A8", "#F7C873", "#F2A36B"], 16, ylabel="Number of days", w_in=8.6, h_in=5.8)
    gw = 1120; gh = gw * ph / pw
    s.ekle(rect(20, 20, gw + 40, H - 40, "#FFFFFF", rx=16, sw=4), gomulu_resim(uri, 40, 40 + (H - 80 - gh) / 2, gw, gh))
    s.ekle(kisi("kerem_yan_semsiyeli", 1380, 980, 470, ayna=True))
    s.ekle(parca("yagmur_bulutu", 1380, 200, yukseklik=170, capa="merkez"))
    return kaydet(s, K + "P33")

# ------------------------------------------------------------------ P34 okul etkinlikleri afişi (ay adlarıyla)
def P34():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F5EEDC", sw=0), rect(0, 860, W, 140, "#E3CFA6", sw=0))
    s.ekle(poster(30, 30, 1110, 940, "OUR SCHOOL YEAR", P["kirmizi"], 56))
    olay = [("Music Concert", "March", "gitar"), ("Science Fair", "May", "mikroskop"), ("Sports Day", "June", "futbol_topu"), ("Art Show", "December", "boya_paleti")]
    for i, (a, m, ik) in enumerate(olay):
        y = 245 + i * 180
        s.ekle(parca(ik, 140, y, yukseklik=130, capa="merkez") if oran(ik) <= 1.2 else parca(ik, 140, y, genislik=150, capa="merkez"))
        s.ekle(yazi(240, y + 20, a, 54, kalin=True, hiza="start"), yazi(1080, y + 20, m, 54, P["kirmizi"], True, hiza="end"))
        s.ekle(line(70, y + 90, 1100, y + 90, sw=2, color=P["gri"]))
    s.ekle(kisi("dede_yan_duz", 1300, 990, 600, ayna=True))
    s.ekle(kisi("yusuf_on_duz", 1500, 990, 420))
    s.ekle(ad_etiketi(1500, 950, "Yusuf", 44))
    return kaydet(s, K + "P34")

# ================================================================== OYSS görselleri (P35-P45)
# ------------------------------------------------------------------ P35 numaralı eşyalar: window, bookcase, desk, chair, bin
def P35():
    s = Sahne(W, H)
    duvar_zemin(s, z=700)
    s.ekle(pencere(1080, 90, 420, 360))
    s.ekle(parca("kitaplik", 190, 760, yukseklik=560))
    s.ekle(sira(520, 640, 420, bacak=220), kitap(600, 600, 180, 40, R["blue"]))
    s.ekle(parca("sandalye_tahta", 1080, 880, yukseklik=380))
    s.ekle(parca("cop_kutusu_sinif", 1420, 900, yukseklik=220))
    s.ekle(kisi("kerem_yan_duz", 1280, 990, 0.01) if False else "")
    for n, (x, y) in enumerate(((1290, 60), (190, 150), (730, 740), (1080, 470), (1420, 620)), 1):
        s.ekle(numara(x, y, n, 40, P["acik_sari"], 50))
    s.ekle(kagit_top(1300, 940, 30), kagit_top(1350, 960, 26))
    return kaydet(s, K + "P35")

# ------------------------------------------------------------------ P36 FRIDAY programı yalnız simgelerle
def P36():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EEF4FA", sw=0))
    s.ekle(poster(30, 30, 1140, 940, "FRIDAY", P["turuncu"], 60))
    sirali = ["maths", "music", "PE", "art"]
    for i, d in enumerate(sirali):
        x = 90 + (i % 2) * 545; y = 210 + (i // 2) * 370
        s.ekle(rect(x, y, 500, 330, "#FFFFFF", rx=16, sw=3))
        s.ekle(numara(x + 50, y + 50, i + 1, 36, P["acik_sari"], 46))
        s.ekle(ders_ikon(d, x + 250, y + 170, 115))
    s.ekle(kisi("kerem_on_duz", 1390, 990, 470))
    s.ekle(ad_etiketi(1390, 950, "Kerem", 44))
    return kaydet(s, K + "P36")

# ------------------------------------------------------------------ P37 Ayşe'nin fotoğraf albümü (4 ay)
def P37():
    s = Sahne(W, 1080)
    s.ekle(rect(0, 0, W, 1080, "#7A5236", sw=0), rect(20, 20, W - 40, 1040, "#F7EEDD", rx=10, sw=3))
    pw, ph = 740, 470
    poz = [(40, 40), (820, 40), (40, 560), (820, 560)]
    icler = [
        ("FEBRUARY", [rect(0, 0, pw, ph, "#DCE9F5", sw=0), rect(0, 360, pw, 110, "#FFFFFF", sw=0), parca("kardan_adam", 220, 450, yukseklik=280), parca("ayse_on_montlu_bereli", 520, 460, yukseklik=320)]),
        ("MAY", [rect(0, 0, pw, ph, "#E3F4FB", sw=0), rect(0, 360, pw, 110, "#A8D08D", sw=0), agac(170, 400, 330, "ilkbahar"), parca("ucurtma", 470, 140, yukseklik=170, capa="merkez"), parca("ayse_on_mutlu", 560, 460, yukseklik=320)]),
        ("AUGUST", [], ),
        ("NOVEMBER", [rect(0, 0, pw, ph, "#C9D3DD", sw=0), rect(0, 360, pw, 110, "#B9A27E", sw=0), parca("sonbahar_agaci", 170, 420, yukseklik=330), parca("ayse_yan_semsiyeli", 520, 460, yukseklik=330)]),
    ]
    sc = max(pw / D["ap_sahil"]["w"], ph / D["ap_sahil"]["h"])
    icler[2] = ("AUGUST", [parca("ap_sahil", pw / 2, ph, genislik=D["ap_sahil"]["w"] * sc), gunes(640, 80, 40), parca("ayse_on_mutlu", 380, 460, yukseklik=320)])
    for k in range(25):
        icler[3][1].append(line(30 + (k * 71) % 700, 20 + (k * 37) % 300, 20 + (k * 71) % 700, 50 + (k * 37) % 300, sw=3, color="#5E86C9"))
    for (x, y), (ad, ic) in zip(poz, icler):
        panel(s, x, y, pw, ph, ic)
        s.ekle(etiket(x + pw / 2, y + ph - 10, ad, 50, "#FFFFFF"))
    return kaydet(s, K + "P37")

# ------------------------------------------------------------------ P38 dört numaralı yönerge resmi (yazısız resim; yazma görevi)
def P38():
    s = Sahne(W, 1100)
    pw, ph = 785, 535
    poz = [(10, 10), (805, 10), (10, 555), (805, 555)]
    zemin = lambda: [rect(0, 0, pw, 420, "#F5EEDC", sw=0), rect(0, 420, pw, 115, "#E3CFA6", sw=0), line(0, 420, pw, 420, sw=3)]
    icler = [
        zemin() + [sira(200, 370, 300, bacak=130), parca("kerem_on_el_sallayan", 350, 525, yukseklik=330), kisi("ogrt_k_yan_duz", 680, 525, 420, ayna=True)],
        zemin() + [parca("kapi_on", 120, 420, yukseklik=360)] + [parca(a, 320 + i * 125, 525, yukseklik=280, ayna=True) for i, a in enumerate(["ece_yan_duz", "kerem_yan_duz", "ayse_yan_duz", "yusuf_yan_duz"])],
        zemin() + [sira(250, 400, 360, bacak=110), parca("ece_yan_oturan", 230, 525, yukseklik=290), parca("kitap_acik", 470, 405, genislik=200)],
        zemin() + [parca("yusuf_on_sus_isareti", 300, 525, yukseklik=360), parca("kitaplik", 600, 420, yukseklik=300), parca("ece_yan_oturan", 470, 525, yukseklik=240) if False else ""],
    ]
    for i, ((x, y), ic) in enumerate(zip(poz, icler)):
        panel(s, x, y, pw, ph, ic)
        s.ekle(numara(x + 50, y + 50, i + 1, 36, P["acik_sari"], 46))
    return kaydet(s, K + "P38")

# ------------------------------------------------------------------ P39 3-B sınıfı en sevilen mevsim grafiği
def P39():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F4F8EE", sw=0))
    uri, (pw, ph) = bar("Class 3-B: Favourite Seasons", ["winter", "spring", "summer", "autumn"], [5, 7, 10, 3],
                        ["#9EC6EE", "#9CD3A8", "#F7C873", "#F2A36B"], 12, w_in=8.6, h_in=5.8)
    gw = 1120; gh = gw * ph / pw
    s.ekle(rect(20, 20, gw + 40, H - 40, "#FFFFFF", rx=16, sw=4), gomulu_resim(uri, 40, 40 + (H - 80 - gh) / 2, gw, gh))
    s.ekle(kisi("ogrt_e_yan_gosteren", 1400, 990, 620, ayna=True))
    return kaydet(s, K + "P39")

# ------------------------------------------------------------------ P40 Ece'nin açık kalem kutusu (üstten)
def kalemtras(cx, cy, w=90, renk=None):
    return rect(cx - w / 2, cy - w * 0.35, w, w * 0.7, renk or R["green"], rx=10, sw=3) + circle(cx - w * 0.15, cy, w * 0.18, "#2A2A2A", sw=2) + rect(cx + w * 0.1, cy - w * 0.25, w * 0.28, w * 0.5, "#C9CDD2", sw=2)

def P40():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#E9C99A", sw=0))
    for k in range(6): s.ekle(line(0, 160 * k + 60, W, 160 * k + 40, sw=2, color="#D2AE7C"))
    s.ekle(rect(150, 140, 1300, 720, R["pink"], rx=90, sw=5), rect(200, 190, 1200, 620, "#FFF3F7", rx=60, sw=3))
    for k, rk in enumerate((R["red"], R["blue"], R["green"])):
        s.ekle(kurşun(300, 290 + k * 80, 560, rk))
    s.ekle(silgi(1050, 300, 190), silgi(1250, 330, 170, "#BFE3B4"))
    s.ekle(cetvel(300, 600, 700, 70))
    s.ekle(kalemtras(1200, 640, 140, R["orange"]))
    s.ekle(etiket(800, 935, "Ece's pencil case", 52, P["acik_sari"]))
    return kaydet(s, K + "P40")

# ------------------------------------------------------------------ P41 sınıf kuralları: 4. kural yalnız resim + ?
def P41():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EAF2F8", sw=0))
    s.ekle(poster(30, 30, 1540, 940, "CLASS 3-A RULES", P["mavi"], 56))
    kur = [("Listen to the teacher.", lambda x, y: parca("ogrt_k_on_duz", x, y + 75, yukseklik=150)),
           ("Raise your hand.", lambda x, y: parca("ece_on_el_sallayan", x, y + 75, yukseklik=150)),
           ("Line up at the door.", lambda x, y: parca("kapi_on", x - 40, y + 75, yukseklik=150) + parca("kerem_yan_duz", x + 30, y + 75, yukseklik=120, ayna=True)),
           (None, lambda x, y: parca("cop_kutusu_sinif", x + 40, y + 75, yukseklik=140) + kagit_top(x - 50, y - 20, 28) + ok(x - 30, y + 5, x + 10, y + 20, P["kirmizi"], k=6, uc=20))]
    for i, (t, ik) in enumerate(kur):
        y = 245 + i * 180
        s.ekle(numara(100, y, i + 1, 38, P["acik_sari"], 48), ik(260, y))
        if t: s.ekle(yazi(400, y + 20, t, 56, hiza="start"))
        else: s.ekle(soru_balonu(400, y - 55, 220, 110, boy=72))
        s.ekle(line(60, y + 88, 1540, y + 88, sw=2, color=P["gri"]))
    return kaydet(s, K + "P41")

# ------------------------------------------------------------------ P42 doğum günleri tablosu
def P42():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#FDF3E4", sw=0))
    s.ekle(flama_dizisi(40, 40, 1560, 40, 18))
    s.ekle(yazi(800, 205, "OUR BIRTHDAYS", 62, P["kirmizi"], True))
    satir = [("Ece", "5 January"), ("Kerem", "12 June"), ("Ayşe", "3 October"), ("Yusuf", "20 April")]
    def ad_h(n):
        return lambda x, y, w, h: yuz(n.lower().replace("ş", "s"), x + 75, y + h / 2, 52) + yazi(x + 150, y + h / 2 + 20, n, 54, kalin=True, hiza="start")
    rows = [[ad_h(n), d] for n, d in satir]
    o, th = tablo(250, 245, [560, 540], 160, ["Name", "Birthday"], rows, bas_dolgu=P["lacivert"], boy=56, bas_boy=56, bas_h=100)
    s.ekle(o)
    return kaydet(s, K + "P42")

# ------------------------------------------------------------------ P43 tahtada öğretmen notu + Kerem'in mesajı
def P43():
    s = Sahne(W, H)
    duvar_zemin(s, z=800)
    s.ekle(rect(28, 38, 864, 704, "#9C6B3F", rx=6, sw=3), rect(40, 50, 840, 680, "#3F6B4F", sw=3))
    s.ekle(yazi(460, 140, "ART LESSON TOMORROW!", 52, "#FFE58A", True))
    s.ekle(yazi(90, 240, "Bring:", 54, "#FFFFFF", True, hiza="start"))
    for i, t in enumerate(["crayons", "scissors", "glue", "paper"]):
        s.ekle(yazi(140, 330 + i * 90, "• " + t, 54, "#FFFFFF", hiza="start"))
    s.ekle(telefon(980, 60, 560, 760, "Ece", [(False, "What do we need for art tomorrow?"), (True, "?")], 44, avatar="ece"))
    s.ekle(kisi("kerem_yan_duz", 900, 1000, 0.01) if False else "")
    s.ekle(etiket(1260, 900, "Kerem's phone", 48, P["acik_sari"]))
    return kaydet(s, K + "P43")

# ------------------------------------------------------------------ P44 fen laboratuvarı: Ayşe mikroskopta
def P44():
    s = Sahne(W, H)
    arka(s, "ap_lab", W, H)
    s.ekle(parca("mikroskop", 760, 660, yukseklik=260))
    s.ekle(parca("ayse_yan_egilmis", 560, 990, yukseklik=420))
    s.ekle(kisi("bilimci_yan_gosteren", 1250, 990, 620, ayna=True) if False else kisi("ogrt_k_yan_gosteren", 1250, 990, 600, ayna=True))
    tx, ty = bas_konum("ogrt_k", 1250, 990, 600)
    s.ekle(soru_balonu(1000, 70, 240, 130, kuyruk=(1260, ty - 15), boy=80))
    s.ekle(ad_etiketi(560, 540, "Ayşe", 44))
    return kaydet(s, K + "P44")

# ------------------------------------------------------------------ P45 yağmurlu sonbahar sokağı
def P45():
    s = Sahne(W, H)
    arka(s, "ap_park", W, H)
    s.ekle(rect(0, 0, W, H, "#6B7C8F", sw=0, extra='opacity="0.25"'))
    s.ekle(parca("sonbahar_agaci", 220, 760, yukseklik=520), parca("sonbahar_agaci", 1420, 740, yukseklik=480))
    s.ekle(parca("yagmur_bulutu", 500, 120, yukseklik=170, capa="merkez"), parca("yagmur_bulutu", 1100, 110, yukseklik=150, capa="merkez"))
    for k in range(60):
        x = (k * 131) % 1580 + 10; y = 200 + (k * 67) % 600
        s.ekle(line(x, y, x - 10, y + 40, sw=3, color="#4A78B8"))
    s.ekle(kisi("ece_yan_semsiyeli", 640, 990, 430), kisi("kerem_yan_semsiyeli", 900, 990, 430, ayna=True))
    for k in range(10):
        s.ekle(ellipse(120 + k * 150, 960 - (k % 3) * 18, 26, 12, [P["turuncu"], P["koyu_turuncu"], P["sari"]][k % 3], sw=2))
    return kaydet(s, K + "P45")
