"""SB.7.3.3 · Osmanlı kültür ve medeniyet unsurları; ürün oluşturma ve paylaşma — görseller (yazısız, gerçek kişi yok)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.3.3_"
TAS = "#E3D5BC"; TAS2 = "#CDBB9B"

def kubbe_ust(cx, cy, r, renk="#7FA9C9"):
    return circle(cx, cy, r, renk, sw=3) + circle(cx, cy, r * 0.55, "#9CC3E6", sw=2) + circle(cx, cy, r * 0.12, "#E1B74C", sw=2)

def V01():  # Külliye kuşbakışı: ortada cami (büyük kubbe), çevrede medrese, imaret, darüşşifa, hamam, çeşme; 6 boş işaret
    s = Sahne(1600, 1100); s.ekle(rect(0, 0, 1600, 1100, "#CFE3B4", sw=0), rect(80, 80, 1440, 940, "#EFE6D2", rx=20, sw=3))
    s.ekle(rect(600, 330, 400, 400, TAS, sw=3), kubbe_ust(800, 530, 150))
    for (x, y) in [(600, 330), (1000, 330), (600, 730), (1000, 730)]: s.ekle(circle(x, y, 26, "#F1F1F1", sw=3))
    for i in range(4): s.ekle(kubbe_ust(650 + i * 100, 270, 32))
    for (x, y, w, h, n) in [(140, 140, 340, 380, 6), (1120, 140, 340, 380, 6), (140, 620, 340, 340, 4), (1120, 620, 340, 340, 4)]:
        s.ekle(rect(x, y, w, h, TAS, sw=3), rect(x + 50, y + 50, w - 100, h - 100, "#F6F0E2", sw=2))
        for j in range(n): s.ekle(kubbe_ust(x + 30 + (j % 3) * ((w - 60) / 2), y + 25 + (j // 3) * (h - 50), 20, "#A9C4D9"))
    s.ekle(rect(700, 820, 200, 140, TAS, sw=3), kubbe_ust(760, 890, 36), kubbe_ust(840, 890, 36), circle(800, 120 + 40, 30, "#7FA9C9", sw=3))
    for (x, y) in [(800, 530), (310, 330), (1290, 330), (310, 790), (1290, 790), (800, 890)]: s.ekle(isaret(x, y - (0 if (x, y) != (800, 530) else 0), 28, P["sari"]))
    kaydet(s, OUT, K + "V01")

def V02():  # Sanat kartları: hat, tezhip, ebru, çini, halı, vazo
    s = Sahne(1600, 1150)
    for i, ad in enumerate(["hat_cerceve", "tezhip_motif", "ebru", "cini_tabak", "hali", "seramik_vazo"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560; ih = min(330, 420 / oran(ad))
        s.ekle(rect(x, y, 500, 460, "#FFF8EC", rx=18, sw=3), k(ad, x + 250, y + 420, ih), circle(x + 40, y + 40, 24, P["beyaz"], sw=3)); s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V02")

def cesme(x, y, w):
    h = w * 1.1; o = rect(x - w / 2, y - h, w, h, TAS, sw=3)
    o += path(f"M{x-w*0.62},{y-h} L{x+w*0.62},{y-h} L{x+w*0.5},{y-h-w*0.14} L{x-w*0.5},{y-h-w*0.14} Z", TAS2, sw=3)
    o += path(f"M{x-w*0.3},{y-h*0.25} L{x-w*0.3},{y-h*0.7} Q{x},{y-h*0.95} {x+w*0.3},{y-h*0.7} L{x+w*0.3},{y-h*0.25} Z", "#D8C6A6", sw=3)
    o += rect(x - w * 0.28, y - h * 0.92, w * 0.56, h * 0.13, "#F6F0E2", sw=2)
    o += rect(x - 10, y - h * 0.45, 20, 30, "#9AA3AD", sw=2) + f'<path d="M{x},{y-h*0.45+30} L{x},{y-h*0.22}" stroke="{P["mavi"]}" stroke-width="6"/>'
    o += rect(x - w * 0.4, y - h * 0.22, w * 0.8, h * 0.12, "#BFAE8E", sw=3)
    return o

def sadaka_tasi(x, y, h):
    return rect(x - h * 0.15, y - h, h * 0.3, h, TAS, sw=3) + f'<ellipse cx="{x}" cy="{y-h}" rx="{h*0.16}" ry="{h*0.05}" fill="#8F8573" stroke="{P["kontur"]}" stroke-width="2"/>'

def V03():  # Vakıf eserleri: çeşme, sadaka taşı, kervansaray, şadırvan
    s = Sahne(1600, 820)
    ic = [lambda x, y: cesme(x, y, 220), lambda x, y: sadaka_tasi(x, y, 300), lambda x, y: k("kervansaray", x, y, 260), lambda x, y: k("sadirvan", x, y, 280)]
    for i, fn in enumerate(ic):
        x = 30 + i * 392; s.ekle(rect(x, 30, 370, 640, "#F3F7FA", rx=18, sw=3), fn(x + 185, 600), circle(x + 40, 70, 24, P["beyaz"], sw=3)); s.etiket_bandi(x, 690, 370, 100)
    kaydet(s, OUT, K + "V03")

def V04():  # Gölge oyunu perdesi: ışıklı perde, iki soyut kukla gölgesi, arkadan izleyen çocuklar
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#3A2E3F", sw=0), rect(300, 100, 1000, 520, "#8C6A3E", rx=10, sw=4), rect(330, 130, 940, 460, "#FFF2C6", sw=2))
    for (cx, ay) in [(620, 1), (980, -1)]:
        sil = (circle(cx, 300, 50, "#4A3B2C", sw=0) + path(f"M{cx-60},{360} L{cx+60},{360} L{cx+70},{520} L{cx-70},{520} Z", "#4A3B2C", sw=0)
               + rect(cx - 6, 520, 12, 90, "#6B4F33", sw=0) + line(cx + ay * 60, 380, cx + ay * 140, 300, sw=12, color="#4A3B2C"))
        s.ekle(sil)
    s.ekle(k("ali_arka", 520, 900, 300), k("zeynep_arka", 800, 900, 300), k("emre_arka", 1080, 900, 310))
    kaydet(s, OUT, K + "V04")

def kos(x, y, r):
    return path(f"M{x-r},{y-r*0.6} Q{x},{y+r*0.9} {x+r},{y-r*0.6} Z", "#8C6A3E", sw=3) + f'<ellipse cx="{x}" cy="{y-r*0.6}" rx="{r}" ry="{r*0.25}" fill="#F3E6C8" stroke="{P["kontur"]}" stroke-width="3"/>'

def V05():  # Mehter çalgıları: davul-zurna, kös (kodla), zil (kodla)
    s = Sahne(1600, 700)
    s.ekle(k("davul_zurna", 350, 600, 420), kos(850, 520, 220), circle(1250, 330, 110, "#E1B74C", sw=3), circle(1250, 330, 25, "#C99A3E", sw=2), circle(1380, 380, 110, "#E1B74C", sw=3), circle(1380, 380, 25, "#C99A3E", sw=2))
    for x in (350, 850, 1310): s.etiket_bandi(x - 170, 620, 340, 60)
    kaydet(s, OUT, K + "V05")

def V06():  # Ürün süreci: büyüteç (kanıt topla) → kitap (incele) → boya paleti (ürün oluştur) → pano (paylaş)
    s = Sahne(1600, 600)
    for i, ad in enumerate(["buyutec", "eski_kitap", "boya_paleti", "pano_bos"]):
        x = 40 + i * 395; s.ekle(kutu_ikon(x, 80, 330, 300, ad, ["#FFF2C6", "#E3F1DA", "#DCEBF7", "#FCE8CF"][i]))
        if i < 3: s.ekle(ok(x + 335, 230, x + 390, 230, P["koyu_gri"], 6, 20))
        s.etiket_bandi(x, 400, 330, 110)
    kaydet(s, OUT, K + "V06")

def V07():  # Sınıf sergisi: masada cami maketi, çini, ebru; panoda afiş; öğrenciler
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sinif", [("elif_yan_duz", 250, 420), ("can_on_gosteren", 1350, 440)], y=880)
    s.ekle(rect(420, 600, 760, 30, "#B98E5A", rx=6, sw=3), rect(450, 630, 26, 250, "#8C6239", sw=2), rect(1124, 630, 26, 250, "#8C6239", sw=2))
    s.ekle(k("cami_dis", 600, 605, 180), k("cini_tabak", 830, 605, 110), k("ebru", 1030, 605, 130))
    for x in (600, 830, 1030): s.ekle(circle(x, 380, 26, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V07")

def V08():  # Sınıf anketi: hazırlanacak ürün türü (renk numaralı) 9, 7, 6, 4, 2
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 60, 1300, 660; deg = [9, 7, 6, 4, 2]; renk = ["#E07A3F", "#F7C948", "#9CC3E6", "#B9D99B", "#C9B6E4"]
    for t in range(0, 11, 2):
        Y = y0 + h - h * t / 10; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    ik = ["pano_bos", "MAKET", "tablet_ik", "kitap_acik", "kamera"]
    for i, v in enumerate(deg):
        bx = x0 + 70 + i * 250; bh = h * v / 10
        s.ekle(rect(bx, y0 + h - bh, 140, bh, renk[i], sw=3))
        ad = ik[i]
        s.ekle(daire_ikon(bx + 70, y0 + h + 90, 70, "cami_dis" if ad == "MAKET" else ("akilli_telefon" if ad == "tablet_ik" else ad), P["beyaz"]))
    kaydet(s, OUT, K + "V08")

def V09():  # Çeşme ayrıntısı: 4 bölüme kesik çizgiyle boş işaret
    s = Sahne(1400, 1100); s.ekle(rect(0, 0, 1400, 1100, "#EEF5FA", sw=0), rect(0, 980, 1400, 120, "#D8CCB4", sw=0), cesme(700, 980, 600))
    w = 600; h = w * 1.1
    for (X, Y, x2, y2) in [(700, 980 - h * 0.86, 1150, 220), (700, 980 - h - w * 0.07, 250, 200), (700, 980 - h * 0.43, 1150, 560), (700, 980 - h * 0.16, 250, 780)]:
        s.ekle(kesik(X, Y, x2, y2, P["koyu_gri"]), isaret(x2, y2, 32))
    kaydet(s, OUT, K + "V09")

def V10():  # Eşleştirme: sol 4 simge (cami, davul-zurna, hat, lokum/şeker) — sağ 4 boş kutu, ortada noktalar
    s = Sahne(1600, 1100)
    for i, ad in enumerate(["cami_dis", "davul_zurna", "hat_cerceve", "bayram_sekeri"]):
        y = 50 + i * 260; s.ekle(kutu_ikon(80, y, 420, 220, ad, "#FFF8EC"), circle(560, y + 110, 16, P["koyu_gri"], sw=0), circle(1040, y + 110, 16, P["koyu_gri"], sw=0), bos_kutu(1100, y, 420, 220))
    kaydet(s, OUT, K + "V10")

def V11():  # Afiş taslağı: başlık bandı, iki görsel alanı (cami, çini), metin satırları boş
    s = Sahne(1200, 1600)
    s.ekle(rect(0, 0, 1200, 1600, "#E9EEF2", sw=0), rect(100, 60, 1000, 1480, "#FFFDF6", rx=10, sw=4), rect(160, 120, 880, 140, "#F2C230", rx=12, sw=3))
    s.ekle(rect(160, 310, 420, 420, "#EEF5FA", sw=3), k("cami_dis", 370, 700, 330), rect(620, 310, 420, 420, "#EEF5FA", sw=3), k("cini_tabak", 830, 520, 300, ) if False else k("cini_tabak", 830, 680, 300))
    for i in range(6): s.ekle(rect(160, 790 + i * 90, 880 if i % 3 != 2 else 600, 40, "#E4E4DE", rx=8, sw=0))
    s.ekle(rect(160, 1360, 400, 120, "#CFE3F7", rx=12, sw=3), rect(640, 1360, 400, 120, "#E3F1DA", rx=12, sw=3))
    kaydet(s, OUT, K + "V11")

def V12():  # Sunum: Defne panoda cami görselini gösteriyor, sınıf dinliyor
    s = Sahne(1600, 900)
    ek = [rect(520, 120, 600, 400, "#C9A46A", rx=12, sw=4), rect(545, 145, 550, 350, "#FFFDF6", sw=0)]
    dizi_sahne(s, "ap_sinif", [("defne_on_gosteren", 330, 440), ("ali_yan_oturan", 1050, 380, True), ("zeynep_yan_oturan", 1300, 370, True)], y=880, ek=ek)
    s.ekle(k("cami_dis", 820, 480, 300))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
