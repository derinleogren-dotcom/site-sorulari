"""HB.1.1.3 Sınıf ve okul ortamında kurallara uygun davranabilme · 1. sınıf, 4-5. hafta."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan, mantar_pano, raptiye

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.1.3"
LW, LH, ZY = 800, 620, 540


def V01():  # söz alma: [Kerem parmak kaldırmış, öğretmen ona dönük] [Ece konuşurken Kerem de konuşuyor: iki balon üst üste]
    a = [parca("ap_sinif", LW / 2, LH, yukseklik=LH), kisi("ogrt_k_yan_duz", 200, LH - 20, 520),
         kisi("kerem_on_gosteren", 520, LH - 20, 400)]
    b = [parca("ap_sinif", LW / 2, LH, yukseklik=LH), kisi("ece_yan_duz", 250, LH - 20, 400),
         kisi("kerem_yan_duz", 520, LH - 20, 400, ayna=True),
         balon(60, 40, 300, 100, 240, 210), balon(360, 70, 300, 100, 520, 210)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V01")


def V02():  # kantinde sıra: Ayşe, Yusuf, Ece sırada; Kerem sıranın yanından tezgâha gelmiş (sıraya uymuyor)
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 765, "#FFF8EC", sw=0.01), rect(-5, 760, W + 10, 150, P["acik_gri"], sw=0.01), line(0, 760, W, 760, sw=2))
    s.ekle(kisi("esnaf_on_duz", 380, 690, 520), esya("kantin_tezgah", 420, 790, 420))
    for i, ad in enumerate(["ayse", "yusuf", "ece"]):
        s.ekle(kisi(f"{ad}_yan_duz", 900 + i * 200, 800, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 760, 860, 400, ayna=True))
    s.kaydet(OUT + f"{KOD}_V02")


def V03():  # sınıf temizliği: Ayşe kâğıdı çöp kutusuna atıyor; Kerem'in sırasının yanında yerde buruşuk kâğıtlar
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(cop_kutusu(560, 885, 170), kisi("ayse_yan_duz", 400, 885))
    s.ekle(kagit_top(510, 650, 20))
    s.ekle(kisi("kerem_yan_oturan", 1150, 885, ayna=True))
    for x, y in [(980, 880), (1040, 860), (920, 868)]: s.ekle(kagit_top(x, y, 24))
    s.kaydet(OUT + f"{KOD}_V03")


def bagiran_balon(x, y, w, h, tx, ty):
    import math
    n = 16; pts = []
    for i in range(n * 2):
        a = math.pi * 2 * i / (n * 2); rr = 1.0 if i % 2 == 0 else 0.78
        pts.append((x + w / 2 + w / 2 * rr * math.cos(a), y + h / 2 + h / 2 * rr * math.sin(a)))
    return poly([(x + w * 0.45, y + h * 0.8), (x + w * 0.6, y + h * 0.8), (tx, ty)], P["acik_sari"], sw=3) + poly(pts, P["acik_sari"], sw=3)


def V04():  # kütüphane: Ayşe ve Ece okuyor; Yusuf yüksek sesle konuşuyor (dikenli balon)
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(okul_sirasi_yan(560, 885, 420, 230), esya("kitap_acik", 650, 643, 50), esya("kitap_acik", 860, 643, 50))
    s.ekle(kisi("ayse_yan_oturan", 480, 885), kisi("ece_yan_oturan", 1060, 885, ayna=True))
    s.ekle(kisi("yusuf_on_duz", 1350, 885))
    s.ekle(bagiran_balon(1150, 160, 360, 220, 1340, 470))
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # teneffüs çıkışı: çocuklar kapının önünde sıra olmuş (arkadan), öğretmen kapıda
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 765, "#F3EEE4", sw=0.01), rect(-5, 760, W + 10, 150, P["acik_gri"], sw=0.01), line(0, 760, W, 760, sw=2))
    s.ekle(rect(1180, 300, 240, 465, P["kahve"], rx=4, sw=4), circle(1385, 540, 11, P["sari"], sw=2))
    for i, ad in enumerate(["kerem", "ece", "yusuf", "ayse"]):
        s.ekle(kisi(f"{ad}_yan_duz", 300 + i * 190, 880, 380))
    s.ekle(kisi("ogrt_k_yan_duz", 1080, 870, 520, ayna=True))
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # lavabo sırası: Ece elini yıkıyor, Kerem ve Ayşe arkasında bekliyor
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 790, "#EAF5F5", sw=0.01), rect(-5, 560, W + 10, 220, "#D6ECEC", sw=0.01), line(0, 560, W, 560, sw=2),
           rect(-5, 780, W + 10, 130, P["acik_gri"], sw=0.01), line(0, 780, W, 780, sw=2))
    s.ekle(lavabo(1300, 790), esya("sabun", 1370, 492, 45))
    s.ekle(kisi("ece_yan_egilmis", 1120, 790))
    s.ekle(kisi("kerem_yan_duz", 820, 790), kisi("ayse_yan_duz", 600, 790))
    s.kaydet(OUT + f"{KOD}_V06")


def V07():  # koridor (kuşbakışı): herkes kendi sağından yürüyor; bir çocuk (Yusuf, kırmızı) ters şeritte
    s = Sahne(W, 900)
    s.ekle(rect(60, 250, 1480, 400, "#EFE9DD", sw=4), line(80, 450, 1520, 450, sw=5, color=P["gri"], extra='stroke-dasharray="40 30"'))
    for x in (200, 650, 1100): s.ekle(rect(x, 230, 200, 22, P["kahve"], sw=3)); s.ekle(rect(x + 100, 648, 200, 22, P["kahve"], sw=3))
    s.ekle(ok_ucu(1450, 560, 0, P["yesil"], 50), line(1250, 560, 1420, 560, sw=8, color=P["yesil"]))
    s.ekle(ok_ucu(150, 340, 180, P["yesil"], 50), line(350, 340, 180, 340, sw=8, color=P["yesil"]))
    def yon_ok(x, y, sag):
        d = 1 if sag else -1
        return line(x + d * 50, y, x + d * 120, y, sw=6, color=P["koyu_gri"]) + ok_ucu(x + d * 135, y, 0 if sag else 180, P["koyu_gri"], 30)
    for x, ad, y, sag in [(450, "ece", 560, True), (800, "ayse", 560, True), (1050, "kerem", 340, False), (1150, "yusuf", 560, False)]:
        s.ekle(ust_cocuk(x, y, ad), yon_ok(x, y + 5, sag))
    s.kaydet(OUT + f"{KOD}_V07")


def V08():  # bahçe: çiçek tarhı (çitli), top tarhın içine girmiş; Kerem ve Yusuf oyun alanında
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(rect(120, 760, 520, 110, "#8A5A35", rx=10, sw=3))
    for k in range(9):
        x = 160 + k * 55
        s.ekle(line(x, 790, x, 720, sw=4, color=P["koyu_yesil"]), circle(x, 712, 17, ["#E86C8B", "#F7C948", "#8A6BB8"][k % 3], sw=2.5))
    s.ekle(esya("futbol_topu", 420, 800, 60))
    s.ekle(kisi("kerem_yan_duz", 900, 880, ayna=True), kisi("yusuf_yan_duz", 1250, 880, ayna=True))
    s.kaydet(OUT + f"{KOD}_V08")


def V09():  # sınıf kuralları panosu: 4 kart (söz alan Kerem yüzü + el, çöp kutusu, kitap, sabun), altlarında boş satır
    s = Sahne(W, 1000)
    s.ekle(mantar_pano(80, 60, 1440, 880))
    s.ekle(rect(560, 100, 480, 100, P["acik_sari"], rx=6, sw=3)); s.etiket_bandi(560, 100, 480, 100)
    kartlar = ["el", "cop", "kitap_acik", "sabun"]
    for i, k in enumerate(kartlar):
        x = 160 + i * 340
        s.ekle(rect(x, 260, 280, 500, P["beyaz"], sw=3), raptiye(x + 140, 272))
        if k == "el": s.ekle(kisi("kerem_on_gosteren", x + 140, 600, 300))
        elif k == "cop": s.ekle(cop_kutusu(x + 140, 600, 220), kagit_top(x + 140, 330, 26))
        else: s.ekle(esya(k, x + 140, 460, 140, capa="merkez"))
        s.ekle(rect(x + 20, 640, 240, 90, "#F7FAFC", sw=2)); s.etiket_bandi(x + 20, 640, 240, 90)
    s.kaydet(OUT + f"{KOD}_V09")


def V10():  # resim grafiği: haftanın kural yıldızları (satır başında yüz portresi): Ece 4, Kerem 2, Ayşe 5, Yusuf 3
    s = Sahne(W, 1000)
    s.ekle(rect(60, 60, 1480, 880, P["beyaz"], sw=3))
    for i, (ad, n) in enumerate([("ece", 4), ("kerem", 2), ("ayse", 5), ("yusuf", 3)]):
        y = 60 + i * 220
        if i: s.ekle(line(60, y, 1540, y, sw=2.5))
        s.ekle(rect(60, y, 260, 220, "#FFF6DA", sw=3), yuz_kirp(ad, 190, y + 110, 85))
        for k in range(n): s.ekle(esya("yildiz", 450 + k * 210, y + 110, 140, capa="merkez"))
    s.kaydet(OUT + f"{KOD}_V10")


def V11():  # yemekten önce (sıralı 3 panel): el yıkama -> masaya oturma -> beslenmeyi açma
    zy = ZY + 5
    a = [rect(-5, -5, LW + 10, LH + 10, "#EAF5F5", sw=0.01), rect(-5, ZY, LW + 10, 100, P["acik_gri"], sw=0.01), line(0, ZY, LW, ZY, sw=2),
         lavabo(540, zy), esya("sabun", 610, zy - 298, 40), kisi("ece_yan_egilmis", 360, zy, 440)]
    b = [rect(-5, -5, LW + 10, LH + 10, "#FBF3E4", sw=0.01), rect(-5, ZY, LW + 10, 100, P["ahsap"], sw=0.01), line(0, ZY, LW, ZY, sw=2),
         okul_sirasi_yan(390, zy, 320, 230), esya("beslenme_cantasi", 560, zy - 242, 80), kisi("ece_yan_oturan", 320, zy, 440)]
    c = [rect(-5, -5, LW + 10, LH + 10, "#FBF3E4", sw=0.01), rect(-5, ZY, LW + 10, 100, P["ahsap"], sw=0.01), line(0, ZY, LW, ZY, sw=2),
         okul_sirasi_yan(390, zy, 320, 230), esya("sandvic", 480, zy - 242, 55), esya("elma", 600, zy - 242, 50),
         kisi("ece_yan_oturan", 320, zy, 440)]
    paneller([a, b, c], LW, LH).kaydet(OUT + f"{KOD}_V11")


def V12():  # servise binme: kapı açık serviste sırayla bekleyen çocuklar, öğretmen
    s = Sahne(W, H); s.ekle(arka("ap_sokak"))
    s.ekle(esya("okul_servisi", 1220, 840, 340, ayna=True))
    for i, ad in enumerate(["ayse", "kerem", "ece"]):
        s.ekle(kisi(f"{ad}_yan_duz", 380 + i * 190, 600, 360))
    s.ekle(kisi("ogrt_k_yan_duz", 170, 595, 500))
    s.kaydet(OUT + f"{KOD}_V12")


calistir([V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12], sys.argv)
