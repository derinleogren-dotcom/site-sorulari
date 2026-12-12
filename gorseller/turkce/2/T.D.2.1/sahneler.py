"""T.D.2.1 Dinlemeyi/izlemeyi yönetebilme · 2. sınıf (materyal seçimi, dinleme stratejisi, başlık/görselden tahmin, dinleme ortamı)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.D.2.1"


def V01():  # sınıfta öğretmen kitap okuyor; Ece, Ayşe, Kerem oturup dinliyor; Yusuf arkasını dönmüş ayakta (hata)
    return S("ap_sinif", K("ogrt_k_yan_duz", 1350, True), E("kitap_acik", 1265, 560, 60),
             K("ece_yan_oturan", 330), K("ayse_yan_oturan", 620), K("kerem_yan_oturan", 900), K("yusuf_yan_duz", 1090, True))


def V02():  # dinlenecek hikâyenin kapağı için 4 seçenek
    def kap(ad, renk, k=1):
        return lambda L, Hh: kitap_kapagi(L / 2 - 120, 20, 240, 330, renk, (ad, k))
    return nesneler([kap("kedi", P["mavi"]), kap("cinar", P["yesil"]), kap("roket", P["mor"]), kap("leylek", P["turuncu"])], 4, (380, 370))


def V03():  # tek kapak: ağaca takılmış uçurtma ve ağaca bakan çocuk -> konu tahmini
    ic = "\n".join([esya("cinar", 880, 695, 330), esya("ucurtma", 850, 360, 120, capa="merkez"),
                    kisi("kerem_yan_yukari", 700, 695, 230)])
    return S(None, kitap_kapagi(560, 40, 520, 760, P["kirmizi"]), grup(ic, tx=0, ty=0))


def V04():  # izleme/dinleme materyali: radyo, tablet, kitap, gazete
    return nesneler(["radyo", lambda L, Hh: ekran(L / 2 - 90, 40, 180, 270, ("serce", 1)), "kitap_acik", "gazete"], 4, (380, 360),
                    boylar=[200, 0, 160, 230])


def V05():  # salonda Kerem radyodan masal dinliyor; Yusuf yanında top sektiriyor (dinlemeyi zorlaştıran durum)
    return S("ap_salon", masa(250, ZY, 300, 200), E("radyo", 400, ZY - 200 - 8, 110),
             K("kerem_yan_oturan", 720, True), K("yusuf_on_duz", 1150), E("futbol_topu", 1260, ZY - 120, 70))


def V06():  # okul sahnesinde öğretmen anlatıyor; dinleyen çocuklar arkadan görünüyor
    return S("ap_sahne", K("ogrt_e_yan_gosteren", 800, False, 520, 700),
             K("ece_arka", 380), K("kerem_arka", 640), K("ayse_arka", 1000), K("yusuf_arka", 1260))


def V07():  # olay dizisi (dinleme öncesi-sırası-sonrası): kapak gösterme, dinleme, el kaldırıp soru sorma
    a = pzemin() + [pk("ogrt_k_yan_gosteren", 520, True, 560), kitap_kapagi(150, 120, 170, 230, P["turuncu"], ("leylek", 1))]
    b = pzemin() + [pk("ogrt_k_yan_oturan", 560, True, 560), E("kitap_acik", 470, 330, 50), pk("ece_yan_oturan", 200)]
    c = pzemin() + [pk("ece_on_gosteren", 330), pk("ogrt_k_yan_duz", 620, True, 560)]
    return dizi(a, b, c)


def V08():  # Ayşe bir kapağa bakıyor; düşünce balonunda leylek yuvası (tahmin)
    return S("ap_kutuphane", K("ayse_yan_duz", 560), kitap_kapagi(640, 560, 150, 200, P["turuncu"], ("leylek", 1)),
             dusunce(980, 120, 360, 240, 640, 470, esya("leylek", 1160, 240, 170, capa="merkez")))


def V09():  # Atatürk ve Çocuk teması: dinlenecek metin için 4 görsel (bayrak, balonlar, okul, kitap yığını)
    return nesneler([lambda L, Hh: turk_bayragi(L / 2 - 120, Hh / 2 - 80, 240), "balonlar", "okul", "kitap_yigini"], 4, (380, 360),
                    boylar=[0, 260, 200, 200])


def V10():  # dinlerken not alma: Yusuf oturmuş defterine yazıyor, öğretmen boş tahtayı gösteriyor
    return S("ap_sinif", tahta(980, 240, 420, 260), K("ogrt_e_yan_gosteren", 860, False, 560),
             masa(340, ZY, 360, 210), K("yusuf_yan_oturan", 290), spiral_defter(470, ZY - 236, 120, 26))


def V11():  # dinleme kuralları piktogramları
    return levhalar([("akilli_telefon", "yasak"), ("abur_cubur", "yasak"), ("kitap_acik", "zorunlu"), ("top_oyuncak", "yasak")])


def V12():  # önce/sonra: aynı sınıf; 1. panel çocuklar öğretmene dönük, 2. panelde birbirlerine dönük konuşuyorlar
    a = pzemin("#FFF6E5") + [pk("ogrt_k_yan_duz", 680, True, 560), pk("kerem_yan_oturan", 230), pk("ayse_yan_oturan", 430)]
    b = pzemin("#FFF6E5") + [pk("ogrt_k_yan_duz", 680, True, 560), pk("kerem_yan_oturan", 230), pk("ayse_yan_oturan", 430, True)]
    return dizi(a, b)


def V13():  # kütüphanede Ece rafa uzanıp kitap seçiyor; masada kitap yığını
    return S("ap_kutuphane", K("ece_yan_yukari", 520), E("kitap_yigini", 900, ZY - 60, 120), K("ogrt_k_yan_gosteren", 1220, True))


def V14():  # salonda dede ve Kerem ekranda leylek belgeseli izliyor
    return S("ap_salon", rect(960, 620, 300, 260, P["kahve"], rx=6, sw=3), ekran(900, 320, 420, 300, ("leylek", 1.05), 2), K("dede_yan_oturan", 430, False, 560), K("kerem_yan_oturan", 650))


def V15():  # dört dinleme ortamı: park, kütüphane, sınıf, sahne (en uygun yer)
    return kare_izgara([[parca(a, 400, 450, yukseklik=450)] for a in ("ap_park", "ap_kutuphane", "ap_sokak", "ap_sahne")])


PLAN = [
    ("V01", "sahne", "Sınıfta öğretmen kitap okuyor; Ece, Ayşe, Kerem oturup dinliyor; Yusuf ayakta, arkasını dönmüş", "K10 hata bulma, K13 görüş", "Yusuf'un yönü ve duruşu", "yok", V01),
    ("V02", "seçenek ızgarası", "4 kitap kapağı: kedi, çınar, roket, leylek", "GS, K6 (başlık-kapak eşleme), BG tahmin", "Kapak resmi", "4 alt bant + kapak başlık bandı boş", V02),
    ("V03", "belge (kapak)", "Kapak: ağaca takılan uçurtma, ağaca bakan Kerem", "BG konu tahmini, US", "Uçurtmanın ağaçta olması", "kapak başlık bandı", V03),
    ("V04", "seçenek ızgarası", "Radyo, tablet (kuş videosu), kitap, gazete", "K6 materyal-amaç eşleme, K2", "Materyalin dinleme/izleme/okuma türü", "4 alt bant", V04),
    ("V05", "sahne", "Kerem radyodan masal dinliyor, Yusuf yanında top oynuyor", "K11 neden-sonuç, T3k karar", "Topun ve radyonun yeri", "yok", V05),
    ("V06", "sahne", "Okul sahnesinde öğretmen anlatıyor, 4 çocuk arkadan izliyor", "K2, K9 D/Y", "Hepsinin sahneye dönük olması", "yok", V06),
    ("V07", "olay dizisi (3 panel)", "Öğretmen kapağı gösteriyor → okuyor → Ece el kaldırıyor", "K7 sıralama (dinleme öncesi/sırası/sonrası)", "Panel sırası", "3 panel bandı", V07),
    ("V08", "sahne + düşünce", "Ayşe leylekli kapağa bakıyor, düşüncesinde leylek", "BG tahmin, K13", "Düşünce balonu", "kapak başlık bandı", V08),
    ("V09", "seçenek ızgarası", "Bayrak, balonlar, okul, kitap yığını (Atatürk ve Çocuk teması)", "K6, GS başlıktan konu tahmini", "Görsel-konu uyumu", "4 alt bant", V09),
    ("V10", "sahne", "Yusuf dinlerken defterine not alıyor, öğretmen tahtayı gösteriyor", "K2 strateji, K9", "Defter, tahta", "tahta boş", V10),
    ("V11", "levha ızgarası", "Telefon yasak, yiyecek yasak, kitap zorunlu, oyuncak yasak", "K9 D/Y, K6", "Levha türü (yasak/zorunlu)", "4 alt bant", V11),
    ("V12", "karşılaştırma (2 panel)", "Aynı sınıf: çocuklar öğretmene dönük / Ayşe Kerem'e dönmüş", "K10, K7 karşılaştırma", "Ayşe'nin yönü", "2 panel bandı", V12),
    ("V13", "sahne", "Kütüphanede Ece raftan kitap seçiyor, öğretmen gösteriyor", "K2 materyal seçimi, BG", "Ece'nin bakış yönü", "yok", V13),
    ("V14", "sahne", "Dede ve Kerem ekranda leylek belgeseli izliyor", "K6, K2 (izleme)", "Ekrandaki leylek", "ekran metin satırları gri", V14),
    ("V15", "mekân ızgarası", "Park, kütüphane, sokak, sahne", "T3k en uygun dinleme ortamı", "Mekân gürültüsü", "4 alt bant", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Dinlemeyi/izlemeyi yönetebilme", "2. sınıf Türkçe, 1. dönem (Değerlerimizle Varız, Atatürk ve Çocuk, Doğada Neler Oluyor, Okuma Serüvenimiz). Hedef görselli oran %60.", sys.argv)
