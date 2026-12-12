"""T.K.2.1 Konuşmalarını yönetebilme · 2. sınıf (konuşma amacı, ortam, dinleyici, hazırlık, materyal)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.K.2.1"


def V01():  # Ece sahnede kürsünün yanında konuşuyor; öğretmen ve çocuklar arkadan dinliyor
    return S("ap_sahne", K("ece_on_gosteren", 800, False, 330, 690),
             K("kerem_arka", 330, False, 470, 960), K("ayse_arka", 640, False, 470, 960), K("yusuf_arka", 1000, False, 470, 960), K("ogrt_k_arka" if False else "ogrt_k_on_duz", 1330, False, 620, 990))


def V02():  # konuşma ortamları: sınıf, sahne, market, hastane
    return kare_izgara([[parca(a, 400, 450, yukseklik=450)] for a in ("ap_sinif", "ap_sahne", "ap_market", "ap_hastane")])


def V03():  # hazırlık dizisi: Yusuf masada not alıyor / annesine prova yapıyor / sınıfta anlatıyor
    a = pzemin("#FFF6E5", P["ahsap"]) + [masa(300, PZ, 330, 170), pk("yusuf_yan_oturan", 230), spiral_defter(420, PZ - 192, 110, 22)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [pk("anne_yan_oturan", 560, True, 540), pk("yusuf_on_gosteren", 250)]
    c = [parka("ap_sinif"), pk("yusuf_on_gosteren", 400), pk("kerem_arka", 180, False, 400), pk("ece_arka", 640, False, 400)]
    return dizi(a, b, c)


def V04():  # dinleyiciye göre konuşma: dede, öğretmen, arkadaş (Kerem), doktor
    s = Sahne(W, 800); s.ekle(rect(-5, 640, W + 10, 170, P["acik_gri"], sw=0.01))
    for i, ad in enumerate(["dede_on_duz", "ogrt_e_on_duz", "kerem_on_duz", "doktor_on_duz"]):
        x = 220 + i * 390; s.ekle(kisi(ad, x, 650)); s.etiket_bandi(x - 150, 680, 300, 90)
    return s


def V05():  # Ayşe sınıf panosundaki afişi gösterip anlatıyor
    return S("ap_sinif", pano(820, 250, 460, 330, afis(900, 270, 300, 290, P["yesil"], ("leylek", 1), 2), raptiye(850, 280), raptiye(1250, 280)),
             K("ayse_yan_duz", 650), K("ogrt_k_yan_oturan", 1420, True, 560))


def V06():  # Kerem salonda telefonla konuşuyor; nine yanında oturuyor
    return S("ap_salon", K("nine_yan_oturan", 1150, True, 530), K("kerem_yan_duz", 700), E("akilli_telefon", 760, ZY - 300, 70, capa="merkez"))


def V07():  # konuşma planı şeması: 3 kutu oklarla (kendini tanıtma: Kerem / topu / evi)
    s = Sahne(W, 600)
    xs = [120, 620, 1120]
    ics = [lambda x: kisi("kerem_on_duz", x + 180, 420, 300), lambda x: esya("futbol_topu", x + 180, 260, 170, capa="merkez"),
           lambda x: esya("mustakil_ev", x + 180, 400, 260)]
    for i, x in enumerate(xs):
        s.ekle(rect(x, 80, 360, 360, P["beyaz"], rx=18, sw=3), ics[i](x)); s.etiket_bandi(x, 460, 360, 90)
        s.ekle(rect(x, 460, 360, 90, P["acik_gri"], rx=12, sw=2.5))
        if i < 2:
            s.ekle(line(x + 375, 260, x + 485, 260, sw=8), ok_ucu(x + 500, 260, 0, P["kontur"], 34))
    return s


def V08():  # okulun ilk günü: Ayşe öğretmene kendini tanıtıyor (boş konuşma balonu)
    return S("ap_okul_bahce", K("ayse_yan_duz", 640), K("ogrt_k_yan_duz", 940, True, 560), balon(200, 260, 380, 120, 610, 470))


def V09():  # "Dünyamız" konuşması için materyal: harita, küre, kitap, mikroskop
    return nesneler(["harita_rulo", "kure", "kitap_acik", "mikroskop"], 4, (380, 360), boylar=[200, 240, 160, 240])


def V10():  # 2 panel: kalabalık dinleyiciye sahnede konuşma / dedeye yakından konuşma (ses tonu)
    a = [parka("ap_sahne"), pk("ece_on_gosteren", 400, False, 300)] + [kisi(n + "_arka", 170 + i * 230, 700, 300) for i, n in enumerate(["kerem", "ayse", "yusuf"])]
    b = pzemin("#FFF6E5", P["ahsap"]) + [pk("dede_yan_oturan", 520, True, 540), pk("ece_yan_duz", 300)]
    return dizi(a, b)


def V11():  # markette Ece satıcıdan ekmek istiyor (boş balon)
    return S("ap_market", K("ece_yan_duz", 700), K("esnaf_yan_duz", 1050, True, 560), balon(250, 220, 380, 120, 680, 470))


def V12():  # kütüphanede Ayşe ve Ece yan yana alçak sesle konuşuyor; duvarda telefon yasak levhası
    return S("ap_kutuphane", levha(1350, 330, 80, esya("akilli_telefon", 1350, 330, 76, capa="merkez"), "yasak"),
             masa(560, ZY, 460, 230), K("ayse_yan_oturan", 470), K("ece_yan_oturan", 1150, True), E("kitap_acik", 790, ZY - 238, 50))


def V13():  # sınıf önünde konuşurken duygu: korkmuş, mutlu, nötr, şaşkın
    return yuzler(["korkmus", "mutlu", "notr", "saskin"])


def V14():  # 2 panel: Kerem anlatırken dinleyenler ilgili (hepsi dönük) / ilgisiz (ikisi arkasını dönmüş)
    a = pzemin("#EAF4FB") + [pk("kerem_on_gosteren", 620), pk("ayse_yan_oturan", 150), pk("yusuf_yan_oturan", 350)]
    b = pzemin("#EAF4FB") + [pk("kerem_on_gosteren", 620), pk("ayse_yan_oturan", 150, True), pk("yusuf_arka", 350)]
    return dizi(a, b)


def V15():  # 23 Nisan gösterisi: sahnede Yusuf ve Ece; bayrak süsleri
    return S("ap_sahne", E("bayrak_dizisi", 800, 120, 120, capa="merkez"), K("yusuf_on_gosteren", 640, False, 360, 700), K("ece_on_duz", 960, False, 360, 700),
             turk_bayragi(1250, 300, 180))


PLAN = [
    ("V01", "sahne", "Ece sahnede konuşuyor, öğretmen ve çocuklar dinliyor", "K2 konuşmacı/dinleyici, BG", "Ece'nin sahnede olması", "yok", V01),
    ("V02", "mekân ızgarası", "Sınıf, sahne, market, hastane", "K6 ortam-konuşma türü eşleme", "Mekân", "4 alt bant", V02),
    ("V03", "olay dizisi (3 panel)", "Yusuf not alıyor → annesine prova → sınıfta anlatıyor", "K7 hazırlık sırası, K8 eksik adım", "Panel sırası", "3 panel bandı", V03),
    ("V04", "kişi ızgarası", "Dede, öğretmen, arkadaş, doktor", "K6 hitap-kişi, K2", "Kişi", "4 alt bant", V04),
    ("V05", "sahne", "Ayşe panodaki afişi göstererek anlatıyor", "K2 materyal kullanımı, K9", "Afiş", "afiş satırları boş", V05),
    ("V06", "sahne", "Kerem salonda telefonla konuşuyor, nine yanında", "BG, K13 (telefon konuşması kuralı)", "Telefon", "yok", V06),
    ("V07", "şema (konuşma planı)", "3 kutu: Kerem → futbol topu → ev (kendini tanıtma planı)", "K7 sıralama, K8 boşluk", "Kutu sırası", "3 alt bant", V07),
    ("V08", "sahne", "Ayşe okulun ilk günü öğretmene kendini tanıtıyor", "K8 balon (uygun söz), US", "Konuşan Ayşe", "balon", V08),
    ("V09", "seçenek ızgarası", "Harita, küre, kitap, mikroskop", "T3k konuya uygun materyal", "Materyal-konu uyumu", "4 alt bant", V09),
    ("V10", "karşılaştırma (2 panel)", "Sahnede kalabalığa / dedeye yakından konuşma", "K7 karşılaştırma (ses tonu)", "Dinleyici sayısı, uzaklık", "2 panel bandı", V10),
    ("V11", "sahne", "Markette Ece satıcıdan ekmek istiyor", "K8 balon, K2", "Konuşan Ece", "balon", V11),
    ("V12", "sahne", "Kütüphanede Ayşe ve Ece alçak sesle konuşuyor; telefon yasak levhası", "K9 D/Y, K13", "Levha, mekân", "yok", V12),
    ("V13", "seçenek ızgarası (duygu)", "Korkmuş, mutlu, nötr, şaşkın yüz", "K2 konuşmacının duygusu", "Yüz ifadesi", "4 alt bant", V13),
    ("V14", "karşılaştırma (2 panel)", "Dinleyenler ilgili / ikisi arkasını dönmüş", "K10, K11 (ne yapmalı)", "Dinleyicilerin yönü", "2 panel bandı", V14),
    ("V15", "sahne", "23 Nisan gösterisi: sahnede Yusuf ve Ece, bayrak", "K2 ne zaman, BG", "Bayrak, süs", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Konuşmalarını yönetebilme", "2. sınıf Türkçe, 1. dönem. Hedef görselli oran %60. Konuşma becerisi sorularında görsel bağlam taşır (kim, kime, nerede).", sys.argv)
