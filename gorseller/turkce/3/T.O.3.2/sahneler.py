"""T.O.3.2 Okudukları ile ilgili anlam oluşturabilme · 3. sınıf (görsel/grafik/tablo okuma, basit ve üst düzey çıkarım, karşılaştırma)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.O.3.2"


def V01():  # sütun grafiği (yazısız): en sevilen meyve — elma 6, armut 3, muz 5, çilek yerine üzüm yok -> meyve sepeti 2
    s = Sahne(W, 900); x0, y0 = 220, 760
    s.ekle(line(x0, 60, x0, y0, sw=4), line(x0, y0, 1500, y0, sw=4))
    for k in range(1, 8): s.ekle(line(x0, y0 - k * 95, 1500, y0 - k * 95, sw=1.5, color=P["acik_gri"]))
    for i, (ad, n, r) in enumerate([("elma", 6, P["kirmizi"]), ("armut", 3, P["yesil"]), ("muz", 5, P["sari"]), ("meyve_sepeti", 2, P["turuncu"])]):
        x = 360 + i * 300
        s.ekle(rect(x - 80, y0 - n * 95, 160, n * 95, r, rx=6, sw=3), esya(ad, x, y0 + 70, 90, capa="merkez"))
    return s


def V02():  # kuşbakışı şehir krokisi: okul, kütüphane, hastane, park; ok yönleri
    s = Sahne(W, 900); s.ekle(rect(0, 0, W, 900, "#E3EFD8", sw=0.01))
    s.ekle(rect(0, 400, W, 110, P["yer_gri"], sw=0.01), rect(740, 0, 120, 900, P["yer_gri"], sw=0.01), rect(0, 0, 120, 900, P["yer_gri"], sw=0.01))
    for x in range(20, W, 90): s.ekle(rect(x, 450, 45, 10, P["beyaz"], sw=0.01))
    s.ekle(esya("okul", 430, 370, 240), esya("kutuphane_bina", 1200, 370, 260), esya("hastane", 430, 860, 260), esya("cinar", 1100, 850, 200), esya("cinar", 1300, 870, 170))
    s.ekle(rect(140, 420, 70, 70, GOMLEK["yusuf"], rx=35, sw=3))
    return s


def V03():  # afiş: ağaç dikme şenliği — iki resim: fidan ve çocuklar
    ic = esya("cinar", 700, 530, 210, capa="merkez") + kisi("kerem_on_duz", 880, 620, 200) + kisi("ayse_on_duz", 960, 620, 200)
    return S(None, afis(480, 30, 640, 840, P["yesil"], ic, 4))


def V04():  # kayıp köpek ilanı panoda; yanında küçük harita kâğıdı
    return S(None, pano(300, 40, 1000, 820, kagit(380, 90, 520, 720, 0), rect(450, 200, 380, 280, P["beyaz"], rx=8, sw=2.5), esya("kopek", 640, 340, 240, capa="merkez"),
                        satirlar(450, 540, 380, 5, ara=44, kal=15), raptiye(640, 110), kagit(960, 140, 280, 300, 0, baslik=False),
                        rect(990, 200, 220, 14, P["yer_gri"], sw=0.01), rect(1090, 170, 14, 250, P["yer_gri"], sw=0.01), circle(1150, 300, 14, P["kirmizi"], sw=2), raptiye(1100, 155)))


def V05():  # tarif kartı: 3 adım resmi (sebze tabağı, salata, sofrada) + satırlar
    s = Sahne(W, 900); s.ekle(rect(160, 40, 1280, 820, P["acik_sari"], rx=24, sw=3))
    for i, (ad, h) in enumerate([("sebze_tabak", 170), ("salata", 160), ("yemek_sofrasi", 200)]):
        x = 230 + i * 400
        s.ekle(rect(x, 100, 340, 300, P["beyaz"], rx=14, sw=2.5), esya(ad, x + 170, 250, h, capa="merkez"), satirlar(x + 20, 440, 300, 6, ara=60, kal=14))
    return s


def V06():  # bilgi kartı: leylek, küçük simgeler (ev çatısı, göl) ve satırlar
    s = Sahne(W, 900); s.ekle(kart(300, 30, 1000, 840, P["mavi"], ("leylek", 1), 4))
    s.ekle(rect(1110, 70, 150, 130, P["beyaz"], rx=10, sw=2.5), esya("koy_evi", 1185, 190, 100), rect(1110, 220, 150, 130, P["beyaz"], rx=10, sw=2.5), esya("gol", 1185, 285, 90, capa="merkez"))
    return s


def V07():  # çıkarım: yağmurda Kerem koşar adım; ıslak zemin, bulutlar
    yag = "\n".join(line(50 + (i * 83) % 1550, 50 + (i * 47) % 700, 30 + (i * 83) % 1550, 100 + (i * 47) % 700, sw=3, color=P["deniz"]) for i in range(90))
    return S("ap_sokak", rect(0, 0, W, H, "#5E6B80", sw=0.01, extra='opacity="0.35"'), esya("yagmur_bulutu", 400, 120, 160, capa="merkez"),
             esya("yagmur_bulutu", 1200, 140, 180, capa="merkez"), yag, K("kerem_yan_yuruyen", 800), E("okul_cantasi", 700, ZY - 220, 1) if False else "")


def V08():  # KARIŞIK deprem tatbikatı (3 panel): toplanma alanı / masa altında çök-kapan / alarm çalıyor -> 3-2-1
    a = [parka("ap_okul_bahce"), esya("toplanma_alani", 560, PZ, 200), pk("ayse_on_duz", 250, False, 360)]
    b = [parka("ap_sinif"), masa(200, PZ, 400, 170), pk("ayse_yan_egilmis", 400, False, 300)]
    c = [parka("ap_sinif"), esya("yangin_alarm", 560, 150, 110, capa="merkez"), pk("ayse_yan_yukari", 330, False, 380)]
    return dizi(a, b, c)


def V09():  # nöbet çizelgesi: 4 çocuk × 5 gün, her sütunda bir tik
    T = {(0, 0), (1, 1), (2, 2), (3, 3), (0, 4)}
    dolu = {(r, c): (lambda x, y: tik(x, y, 44)) for (r, c) in T}
    s = Sahne(W, 800); s.ekle(ikon_tablo(200, 40, [None] * 5, ["ece_on_duz", "kerem_on_duz", "ayse_on_duz", "yusuf_on_duz"], hucre=(200, 140), dolu=dolu))
    return s


def V10():  # bilgi görseli: kelebeğin yaşam döngüsü
    return S(None, parca("kelebek_dongu", 800, 450, genislik=1400, capa="merkez"))


def V11():  # gezi: kervansaray önünde dede ve Kerem
    return S(None, rect(0, 0, W, ZY, "#FBEFD9", sw=0.01), zemin_seridi(W, ZY, 40, P["acik_kahve"]), E("kervansaray", 640, ZY, 520),
             K("dede_yan_gosteren", 1200, True, 560), K("kerem_yan_yukari", 1400, True))


def V12():  # karşılaştırma: eski ulaşım kağnı / yeni ulaşım tren
    a = [rect(-5, -5, 810, 630, "#F6EEDC", sw=0.01), zemin_seridi(800, PZ, 90, P["acik_kahve"]), esya("kagni", 400, PZ, 300)]
    b = [rect(-5, -5, 810, 630, "#E5F0F8", sw=0.01), zemin_seridi(800, PZ, 90, P["yer_gri"]), esya("tren", 400, PZ, 220)]
    return dizi(a, b)


def V13():  # köyde nine fırından ekmek çıkarıyor; Ayşe izliyor
    return S("ap_koy", E("firin_kurek", 650, ZY, 380), K("nine_yan_gosteren", 950, True, 530), K("ayse_yan_duz", 1250, True), E("ekmek", 1100, ZY - 250, 60, capa="merkez"))


def V14():  # gazete spor sayfası: iki fotoğraf (spor sahası, kupa) ve sütunlar
    s = Sahne(W, 900)
    s.ekle(rect(300, 30, 1000, 840, "#FBFAF6", rx=6, sw=3), rect(340, 60, 920, 70, P["koyu_gri"], rx=6, sw=0.01),
           rect(340, 160, 440, 300, P["acik_mavi"], rx=6, sw=2.5), esya("spor_sahasi", 560, 310, 220, capa="merkez"),
           rect(820, 160, 440, 300, "#FFF4D6", rx=6, sw=2.5), kupa(1040, 430, 230), satirlar(340, 500, 440, 8, ara=42, kal=13), satirlar(820, 500, 440, 8, ara=42, kal=13))
    return s


def V15():  # dijital mesaj ekranı: iki kişinin sırayla mesajları (baş simgeleri + gri balonlar)
    s = Sahne(W, 900); s.ekle(ekran(500, 20, 600, 860))
    for i in range(5):
        y = 150 + i * 135; sag = i % 2 == 1
        ad = "kerem" if sag else "ayse"
        cx = 1010 if sag else 590
        s.ekle(ust_cocuk(cx, y + 30, ad, 28), rect(cx - 340 if sag else cx + 50, y, 290, 70, "#DCEBF7" if sag else P["acik_gri"], rx=22, sw=2))
    return s


PLAN = [
    ("V01", "grafik (sütun)", "En sevilen meyve: elma 6, armut 3, muz 5, karışık meyve 2", "GR, K4, K7 en çok/en az, T3k", "Sütun yükseklikleri", "eksen etiketleri yok", V01),
    ("V02", "kroki (kuşbakışı)", "Okul, kütüphane, hastane, park; Yusuf sol yolda", "K12 yol tarifi, K2", "Binaların konumu", "yok", V02),
    ("V03", "belge (afiş)", "Ağaç dikme şenliği afişi: ağaç ve iki çocuk", "K2, K9", "Afiş resmi", "başlık + 4 satır", V03),
    ("V04", "belge (ilan + kroki)", "Kayıp köpek ilanı ve yanında küçük kroki", "K2, BG çıkarım", "Köpek, kroki işareti", "satırlar", V04),
    ("V05", "belge (tarif)", "3 adımlı tarif kartı: sebze, salata, sofra", "K7 sıralama, K2", "Adım resimleri", "satırlar", V05),
    ("V06", "belge (bilgi kartı)", "Leylek kartı; yanda ev çatısı ve göl simgeleri", "K2, K9", "Simgeler", "satırlar", V06),
    ("V07", "sahne (çıkarım)", "Yağmurda yürüyen Kerem, kara bulutlar", "BG çıkarım, US", "Yağmur", "yok", V07),
    ("V08", "olay dizisi KARIŞIK (3 panel)", "Toplanma alanı / masa yanında çök-kapan / alarm (doğru 3-2-1)", "K7, K11", "Panel ipuçları", "3 panel bandı", V08),
    ("V09", "tablo (nöbet çizelgesi)", "4 çocuk × 5 gün; Ece iki gün", "K5, K4, K2", "Tik yerleri", "sütun başlıkları boş", V09),
    ("V10", "bilgi görseli", "Kelebeğin yaşam döngüsü", "K7, K2", "Döngü sırası", "yok", V10),
    ("V11", "sahne", "Kervansaray önünde dede anlatıyor, Kerem bakıyor", "K2, BG", "Yapı", "yok", V11),
    ("V12", "karşılaştırma (2 panel)", "Kağnı / tren", "K7 eski-yeni, K5", "Araç", "2 panel bandı", V12),
    ("V13", "sahne", "Köyde nine fırın küreğiyle ekmek çıkarıyor, Ayşe izliyor", "K2, BG kültür", "Fırın, ekmek", "yok", V13),
    ("V14", "belge (gazete)", "Spor sayfası: saha ve kupa fotoğrafları, sütunlar", "K2 haber konusu", "Fotoğraflar", "başlık + sütunlar", V14),
    ("V15", "belge (dijital mesaj)", "Ayşe ve Kerem'in sırayla mesajları (gri balonlar)", "K2, K7 kim kaç mesaj", "Balon sırası", "mesaj balonları boş", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Okudukları ile ilgili anlam oluşturabilme", "3. sınıf Türkçe, 1. dönem. Okuma metni soruda; görsel metne eşlik eder. Hedef görselli oran %55.", sys.argv)
