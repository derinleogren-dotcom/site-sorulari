"""HB.1.1.2 Sınıf ve okul ortamını tanıyabilme · görseller (karma yol)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan, mantar_pano, raptiye

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.1.2"


def oda(s, x, y, w, h, renk, ic=()):
    s.ekle(rect(x, y, w, h, renk, sw=4))
    for e in ic: s.ekle(e)


def V01():  # okul krokisi (kuşbakışı): bölümler simgeyle; Ece girişte, kesik yol kütüphaneye
    s = Sahne(W, 1200)
    s.ekle(rect(80, 80, 1440, 1000, "#F4F1EA", sw=5))                     # bina
    s.ekle(rect(80, 520, 1440, 160, "#E6E2D8", sw=0))                     # koridor
    ust = [(80, "#DCEBF7", "kitaplik", 230), (440, "#FBE7C9", "kantin_tezgah", 150),
           (800, "#E2F1DA", "futbol_topu", 140), (1160, "#F6DDE3", "sahne_konferans", 190)]
    for x, renk, ad, h in ust:
        oda(s, x, 80, 360, 440, renk, [esya(ad, x + 180, 300, h, capa="merkez")])
    alt = [(80, "#EFE6F7", None), (440, "#FFF5D6", "sinif"), (1160, "#DCF3F1", "lavabo")]
    for x, renk, tur in alt:
        oda(s, x, 680, 360, 400, renk)
    # sınıf: üç sıra; lavabo: sabun + havlu; sol alt: öğretmenler odası (masa + saat)
    for k in range(3):
        s.ekle(rect(480 + k * 100, 840, 80, 50, P["ahsap"], rx=4, sw=3))
    s.ekle(rect(520, 730, 200, 26, P["koyu_yesil"], sw=3))
    s.ekle(esya("sabun", 1260, 900, 90, capa="merkez"), esya("havlu", 1420, 900, 140, capa="merkez"))
    s.ekle(rect(150, 840, 220, 90, P["ahsap"], rx=6, sw=3), esya("saat_duvar", 260, 760, 90, capa="merkez"))
    # giriş kapısı (alt orta), Ece'nin yolu
    s.ekle(rect(880, 1068, 200, 26, P["kahve"], sw=3))
    s.ekle(rect(800, 680, 360, 400, "#F4F1EA", sw=0))                     # giriş holü
    s.ekle(kesik_yol([(980, 1030), (980, 600), (300, 600), (300, 530)]), ok_ucu(300, 530, -90))
    s.ekle(ust_cocuk(980, 1060, "ece", 30))
    s.kaydet(OUT + f"{KOD}_V01")


def V02():  # kütüphane: Ayşe masada kitap okuyor, Kerem raftan kitap alıyor
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("kerem_yan_yukari", 330, 885, ayna=True))
    zy = 885
    s.ekle(okul_sirasi_yan(820, zy, 300, 245))
    s.ekle(esya("kitap_acik", 900, zy - 257, 60))
    s.ekle(kisi("ayse_yan_oturan", 760, zy))
    s.kaydet(OUT + f"{KOD}_V02")


def V03():  # kantin: kantinci tezgâhın arkasında, Kerem sırada, arkasında Yusuf
    s = Sahne(W, H)
    s.ekle(rect(-5, 760, W + 10, 150, P["acik_gri"], sw=0), rect(-5, -5, W + 10, 765, "#FFF8EC", sw=0))
    s.ekle(kisi("esnaf_on_duz", 520, 690, 520))
    s.ekle(esya("kantin_tezgah", 560, 790, 420))
    s.ekle(kisi("kerem_yan_duz", 980, 800, ayna=True), kisi("yusuf_yan_duz", 1200, 800, ayna=True))
    s.kaydet(OUT + f"{KOD}_V03")


def V04():  # okulun bölümleri: 4 küçük resim + boş adlar (kütüphane, kantin, spor sahası, konferans salonu)
    LW, LH = 700, 480
    def kutu(ad, h): return [rect(-5, -5, LW + 10, LH + 10, "#F7FAFC", sw=0), esya(ad, LW / 2, LH / 2, h, capa="merkez")]
    z = izgara([kutu("kitaplik", 400), kutu("kantin_tezgah", 330), kutu("spor_sahasi", 360), kutu("sahne_konferans", 400)],
               4, LW, LH, bant=90)
    z.kaydet(OUT + f"{KOD}_V04")


def V05():  # sınıfın bölümleri: tahta, öğretmen masası, pencere, sıralar -> çizgili boş etiketler
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    hedef = [(220, 260, 60, 60), (420, 560, 600, 340), (1250, 330, 1100, 460), (1400, 640, 1340, 820)]
    for tx, ty, bx, by in [(220, 330, 240, 140), (380, 560, 520, 700), (800, 230, 1000, 120), (1380, 660, 1330, 820)]:
        pass
    noktalar = [((260, 300), (260, 140)), ((400, 570), (560, 720)), ((800, 260), (1000, 120)), ((1350, 700), (1360, 840))]
    for (px, py), (bx, by) in noktalar:
        s.ekle(line(px, py, bx, by, sw=3), circle(px, py, 9, P["kirmizi"], sw=2))
        s.ekle(rect(bx - 110, by - 35, 220, 70, P["beyaz"], rx=8, sw=3)); s.etiket_bandi(bx - 110, by - 35, 220, 70)
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # sınıf eşyaları ve bir farklı nesne (inek): hangisi sınıfta kullanılmaz
    LW, LH = 500, 400
    def kutu(ad, h): return [rect(-5, -5, LW + 10, LH + 10, "#FFFFFF", sw=0), esya(ad, LW / 2, LH / 2 + 10, h, capa="merkez")]
    izgara([kutu("okul_cantasi", 300), kutu("abakus", 280), kutu("cetvel", 90), kutu("boya_kalemi", 300),
            kutu("kalemlik", 230), kutu("inek", 260)], 3, LW, LH, bant=80).kaydet(OUT + f"{KOD}_V06")


def V07():  # okulda çalışanlar: kadın öğretmen, okul müdürü (takım elbiseli), kantinci, doktor
    s = Sahne(W, 820)
    s.ekle(rect(-5, 660, W + 10, 170, P["acik_gri"], sw=0))
    for i, ad in enumerate(["ogrt_k_on_duz", "ogrt_e_on_duz", "esnaf_on_duz", "doktor_on_duz"]):
        x = 220 + i * 390
        s.ekle(kisi(ad, x, 670, 540))
        s.etiket_bandi(x - 150, 700, 300, 90)
    s.kaydet(OUT + f"{KOD}_V07")


def V08():  # yangın tatbikatı: alarm duvarda, çocuklar sırayla toplanma alanına yürüyor, öğretmen yönlendiriyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(esya("toplanma_alani", 1380, 860, 300))
    for i, ad in enumerate(["yusuf", "ece", "ayse", "kerem"]):
        s.ekle(kisi(f"{ad}_yan_yuruyen", 280 + i * 190, 880, 380))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1080, 870, 520))
    s.kaydet(OUT + f"{KOD}_V08")


def lavabo(x, zy):
    return "\n".join([rect(x - 130, zy - 330, 260, 40, P["acik_gri"], rx=10, sw=3),
                      rect(x - 30, zy - 290, 60, 290, P["acik_gri"], sw=3),
                      rect(x - 12, zy - 410, 24, 80, P["gri"], rx=6, sw=3),
                      rect(x - 12, zy - 410, 70, 22, P["gri"], rx=6, sw=3),
                      rect(x - 150, zy - 700, 300, 260, "#DDEFF7", rx=8, sw=3)])   # ayna


def V09():  # lavabo: Ece elini yıkıyor; sabun lavabonun yanında, havlu askıda
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 790, "#EAF5F5", sw=0), rect(-5, 780, W + 10, 130, P["acik_gri"], sw=0))
    s.ekle(rect(-5, 560, W + 10, 220, "#D6ECEC", sw=0), line(0, 560, W, 560, sw=2))
    s.ekle(lavabo(800, 790))
    s.ekle(esya("sabun", 880, 462, 55))
    s.ekle(rect(1060, 520, 240, 18, P["ahsap"], rx=4, sw=3), esya("havlu", 1180, 345, 190, capa="sol_ust") if False else esya("havlu", 1180, 520, 180))
    s.ekle(kisi("ece_yan_egilmis", 560, 790))
    s.kaydet(OUT + f"{KOD}_V09")


def V10():  # okul servisi: Yusuf servise doğru yürüyor, yaya yolunda bekleyen öğretmen
    s = Sahne(W, H); s.ekle(arka("ap_sokak"))
    s.ekle(esya("okul_servisi", 1150, 830, 330))
    s.ekle(kisi("yusuf_yan_yuruyen", 600, 830, 360))
    s.kaydet(OUT + f"{KOD}_V10")


def V11():  # bayrak töreni: çocuklar arkadan, bayrağa dönük sıra; öğretmen yanlarında
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    for i, ad in enumerate(["kerem", "ayse", "yusuf", "ece"]):
        s.ekle(kisi(f"{ad}_arka", 420 + i * 220, 880, 380))
    s.ekle(kisi("ogrt_k_yan_duz", 1360, 870, 520, ayna=True))
    s.kaydet(OUT + f"{KOD}_V11")


def V12():  # sınıf planı (kuşbakışı): tahta, öğretmen masası, kitap köşesi, çöp kutusu, pano, pencere, kapı; Kerem'in yeri
    s = Sahne(W, 1200)
    s.ekle(rect(150, 60, 1300, 1080, "#FBF6EC", sw=4))
    s.ekle(rect(500, 70, 600, 40, P["koyu_yesil"], sw=3))                  # tahta
    s.ekle(rect(240, 180, 260, 110, P["ahsap"], rx=6, sw=3))               # öğretmen masası (sol ön)
    s.ekle(rect(1440, 300, 26, 520, P["acik_mavi"], sw=3))                 # pencere
    s.ekle(rect(136, 880, 26, 200, P["kahve"], sw=3))                      # kapı
    s.ekle(rect(1180, 960, 260, 170, "#E2F1DA", sw=3), esya("kitap_yigini", 1310, 1045, 110, capa="merkez"))  # kitap köşesi
    s.ekle(rect(162, 400, 30, 300, P["mantar"], sw=3))                     # pano (sol duvar)
    s.ekle(circle(1380, 160, 38, P["gri"], sw=3), circle(1380, 160, 24, P["koyu_gri"], sw=2))  # çöp kutusu
    plan = [[None, None, "kerem", None], [None, None, None, None]]
    for r, sira in enumerate(plan):
        y = 480 + r * 260
        for c in range(2):
            x0 = 330 + c * 560
            s.ekle(rect(x0, y - 60, 380, 80, P["ahsap"], rx=6, sw=3))
            for k in range(2):
                s.ekle(ust_cocuk(x0 + 95 + k * 190, y + 70, sira[c * 2 + k]))
    s.kaydet(OUT + f"{KOD}_V12")


def kapi(x, zy, renk, simge, h=420):
    return "\n".join([rect(x - 110, zy - h, 220, h, renk, rx=4, sw=4), circle(x + 75, zy - h * 0.45, 10, P["sari"], sw=2),
                      rect(x - 80, zy - h - 120, 160, 100, P["beyaz"], rx=8, sw=3),
                      esya(simge, x, zy - h - 70, 75, capa="merkez")])


def V13():  # koridor: üç kapı, üstlerinde simgeli levha (kitap, top, elma); Kerem koridorda arkadan
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 760, "#F3EEE4", sw=0), rect(-5, 760, W + 10, 150, P["acik_gri"], sw=0))
    for x, renk, simge in [(330, P["mavi"], "kitap_acik"), (800, P["yesil"], "futbol_topu"), (1270, P["turuncu"], "elma")]:
        s.ekle(kapi(x, 765, renk, simge))
    s.ekle(kisi("kerem_arka", 800, 890, 360))
    s.kaydet(OUT + f"{KOD}_V13")


def V14():  # resim grafiği: okulda en sevdiğimiz yer (kütüphane 4, bahçe 6, spor sahası 5, kantin 2)
    s = Sahne(W, 1000)
    satir = [("kitap_acik", 4), ("cinar", 6), ("futbol_topu", 5), ("sandvic", 2)]
    s.ekle(rect(60, 60, 1480, 880, P["beyaz"], sw=3))
    for i, (ad, n) in enumerate(satir):
        y = 60 + i * 220
        if i: s.ekle(line(60, y, 1540, y, sw=2.5))
        s.ekle(rect(60, y, 300, 220, "#FFF6DA", sw=3)); s.etiket_bandi(60, y, 300, 220)
        for k in range(n):
            s.ekle(esya(ad, 450 + k * 175, y + 110, 140, capa="merkez"))
    s.kaydet(OUT + f"{KOD}_V14")


def V15():  # önce/sonra: dağınık sınıf köşesi -> toplanmış
    LW, LH, ZY = 800, 600, 520
    def oda_(): return [rect(-5, -5, LW + 10, LH + 10, "#FBF6EC", sw=0), rect(-5, ZY, LW + 10, 100, P["ahsap"], sw=0),
                        okul_sirasi_yan(260, ZY, 340, 200)]
    p1 = oda_() + [esya("okul_cantasi", 140, ZY + 30, 130), esya("kitap_acik", 470, ZY + 40, 50),
                   esya("boya_kalemi", 650, ZY + 35, 90), esya("silgi_kalem", 330, ZY + 45, 50),
                   esya("abur_cubur", 560, ZY + 60, 60)]
    p2 = oda_() + [esya("kitap_yigini", 340, ZY - 212, 70), esya("kalemlik", 520, ZY - 212, 60),
                   esya("okul_cantasi", 690, ZY + 5, 150)]
    paneller([p1, p2], LW, LH).kaydet(OUT + f"{KOD}_V15")


def V16():  # sınıf panosu ve takvim köşesi: pano, saat, yangın tüpü, çöp kutusu; boş etiket kartları
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 780, "#F5EFE3", sw=0), rect(-5, 770, W + 10, 140, P["ahsap"], sw=0))
    s.ekle(esya("pano_bos", 600, 620, 440), esya("saat_duvar", 1150, 220, 160, capa="merkez"))
    s.ekle(esya("yangin_sondurucu", 1350, 780, 220))
    s.ekle(rect(1060, 650, 120, 130, P["gri"], rx=10, sw=3), rect(1050, 640, 140, 24, P["koyu_gri"], rx=6, sw=3))
    for bx, by in [(600, 700), (1150, 330), (1350, 830), (1120, 830)]:
        pass
    s.kaydet(OUT + f"{KOD}_V16")


calistir([V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12, V13, V14, V15, V16], sys.argv)
