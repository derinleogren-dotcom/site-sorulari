"""T.K.3.3 Konuşma kurallarını uygulayabilme · 3. sınıf (beden dili, göz teması, nezaket, söz alma, hitap, ses ve hız, tartışma kuralları)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.K.3.3"


def V01():  # sunumda beden dili: 3 panel — dinleyiciye dönük / arkası dönük tahtaya konuşuyor / ellerini cebinde değil ama yere bakıyor (eğilmiş)
    a = [parka("ap_sinif"), pk("ayse_on_gosteren", 400)]
    b = [parka("ap_sinif"), pk("ayse_arka", 400)]
    c = [parka("ap_sinif"), pk("ayse_yan_egilmis", 400)]
    return dizi(a, b, c)


def V02():  # tartışma: masa etrafında kuşbakışı 5 çocuk, ikisi aynı anda konuşuyor (balon)
    s = Sahne(W, 900); s.ekle(rect(0, 0, W, 900, "#F4EBDD", sw=0.01), rect(560, 300, 480, 300, P["ahsap"], rx=20, sw=3))
    pos = [(800, 220, "kerem"), (1110, 450, "ayse"), (800, 680, "yusuf"), (490, 450, "ece"), (1000, 680, "kerem")]
    for x, y, ad in pos: s.ekle(ust_cocuk(x, y, ad, 46))
    s.ekle(balon(860, 60, 260, 90, 820, 190), balon(1180, 300, 260, 90, 1120, 420))
    return s


def V03():  # özür dileme: koridorda Yusuf Ayşe'ye çarpmış, kitaplar yerde; Yusuf'un balonu boş
    return S("ap_okul_bahce", K("yusuf_yan_duz", 700), K("ayse_yan_duz", 950, True), E("kitap_yigini", 830, ZY, 70), E("kitap_acik", 900, ZY + 2, 40),
             balon(300, 220, 360, 120, 690, 470))


def V04():  # hitap: okul müdürü yerine erkek öğretmen, kapıcı yerine belediye çalışanı, satıcı, doktor (kime nasıl hitap)
    s = Sahne(W, 800); s.ekle(rect(-5, 640, W + 10, 170, P["acik_gri"], sw=0.01))
    for i, ad in enumerate(["ogrt_e_on_duz", "isci_on_duz", "esnaf_on_duz", "doktor_on_duz"]):
        x = 220 + i * 390; s.ekle(kisi(ad, x, 650)); s.etiket_bandi(x - 150, 680, 300, 90)
    return s


def V05():  # telefon nezaketi (2 panel): Kerem yemek masasında telefonla konuşuyor / masadan kalkıp kenarda konuşuyor
    a = pzemin("#FFF6E5", P["ahsap"]) + [masa(200, PZ, 420, 190), pk("kerem_yan_oturan", 140, False, 380), esya("akilli_telefon", 210, PZ - 330, 40, capa="merkez"), pk("baba_yan_oturan", 690, True, 500)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [masa(200, PZ, 420, 190), pk("baba_yan_oturan", 690, True, 500), pk("kerem_yan_duz", 80, True, 400), esya("akilli_telefon", 40, PZ - 360, 40, capa="merkez")]
    return dizi(a, b)


def V06():  # ses-hız göstergesi: kaplumbağa yerine hız: 3 ses ölçer + 3 hız oku (yavaş, normal, hızlı) çiftleri
    s = Sahne(W, 500)
    for i, n in enumerate([1, 2, 3]):
        x = 120 + i * 480
        s.ekle(rect(x, 40, 400, 300, P["beyaz"], rx=16, sw=3))
        for k in range(3):
            s.ekle(rect(x + 70 + k * 90, 260 - (60 + k * 50), 60, 60 + k * 50, [P["yesil"], P["sari"], P["kirmizi"]][k] if k < n else P["acik_gri"], rx=8, sw=3))
        s.ekle(rect(x, 360, 400, 90, P["acik_gri"], rx=12, sw=2.5)); s.etiket_bandi(x, 360, 400, 90)
    return s


def V07():  # söz alma sırası: sınıfta üç el kalkmış (Ece, Kerem, Ayşe), öğretmen Ayşe'yi gösteriyor
    return S("ap_sinif", K("ece_on_gosteren", 330), K("kerem_on_gosteren", 620), K("ayse_on_gosteren", 910), K("ogrt_k_yan_gosteren", 1300, True, 560))


def V08():  # dinleyiciye saygı (2 panel): Ece anlatırken Yusuf saatine/telefona bakıyor / Yusuf Ece'ye bakıyor
    a = pzemin() + [pk("ece_yan_duz", 260), pk("yusuf_yan_egilmis", 560), esya("akilli_telefon", 500, PZ - 220, 40, capa="merkez")]
    b = pzemin() + [pk("ece_yan_duz", 260), pk("yusuf_yan_duz", 560, True)]
    return dizi(a, b)


def V09():  # misafir karşılama: kapıda dede ve nine; Ayşe ve annesi karşılıyor (boş balon)
    return S("ap_salon", K("dede_yan_duz", 1200, True, 560), K("nine_yan_duz", 1380, True, 530), K("ayse_yan_duz", 900), K("anne_yan_duz", 650, False, 540),
             balon(560, 200, 360, 120, 890, 470))


def V10():  # yaşlıya yol tarifi: sokakta nine soruyor, Kerem kibarca gösteriyor (boş balon)
    return S("ap_sokak", K("nine_yan_duz", 1000, True, 530), K("kerem_on_gosteren", 700), balon(260, 220, 360, 120, 690, 450))


def V11():  # yüz ifadesi uygunluğu: üzücü bir haberi anlatırken (yüzler: gülen, üzgün, kızgın, şaşkın)
    return yuzler(["mutlu", "uzgun", "kizgin", "saskin"])


def V12():  # kütüphanede fısıltı (2 panel): Ece ve Ayşe birbirine yakın, alçak ses / uzaktan bağırarak seslenme
    a = [parka("ap_kutuphane"), pk("ece_yan_duz", 330), pk("ayse_yan_duz", 450, True)]
    b = [parka("ap_kutuphane"), pk("ece_on_gosteren", 120), pk("ayse_yan_duz", 680, True)]
    return dizi(a, b)


def V13():  # teşekkür: markette satıcı poşeti veriyor, Yusuf alıyor (boş balon)
    return S("ap_market", K("esnaf_yan_gosteren", 1050, True, 560), K("yusuf_yan_duz", 750), E("alisveris_sepeti", 900, ZY - 160, 100),
             balon(300, 220, 360, 120, 740, 470))


def V14():  # sınıf kuralları levhaları: telefon yasak, el kaldır (kişi), yiyecek yasak, kitap zorunlu
    return levhalar([("akilli_telefon", "yasak", 0.85), (lambda cx, cy, r: kisi("kerem_on_gosteren", cx, cy + r * 0.75, r * 1.5), "zorunlu"),
                     ("abur_cubur", "yasak", 0.8), ("kitap_yigini", "bilgi", 0.9)])


def V15():  # görüntülü görüşme: tablette dede görünüyor, Ece konuşuyor
    ic = kisi("dede_on_duz", 1060, 640, 300)
    return S("ap_salon", ekran(820, 260, 480, 420), rect(860, 300, 400, 300, P["acik_mavi"], rx=6, sw=1.5), kirp("ek", 860, 300, 400, 300, ic),
             K("ece_yan_oturan", 560))


PLAN = [
    ("V01", "karşılaştırma (3 panel)", "Ayşe dinleyiciye dönük / arkası dönük / yere eğilmiş konuşuyor", "K10, T3k doğru beden dili", "Duruş", "3 panel bandı", V01),
    ("V02", "şema (kuşbakışı tartışma)", "Masa etrafında 5 çocuk, ikisi aynı anda konuşuyor", "K10, K11 kural", "İki balon", "2 balon", V02),
    ("V03", "sahne", "Yusuf Ayşe'ye çarpmış, kitaplar yerde", "K8 özür sözü", "Kitaplar, konuşan Yusuf", "balon", V03),
    ("V04", "kişi ızgarası", "Öğretmen, belediye çalışanı, satıcı, doktor", "K6 hitap sözü eşleme", "Kişi", "4 alt bant", V04),
    ("V05", "karşılaştırma (2 panel)", "Kerem sofrada telefonla konuşuyor / masadan kalkıp konuşuyor", "K10, K13", "Kerem'in yeri", "2 panel bandı", V05),
    ("V06", "şema (ses ölçer)", "1, 2, 3 çubuklu ses ölçerler", "K6 ortam-ses eşleme", "Çubuk sayısı", "3 alt bant", V06),
    ("V07", "sahne", "Üç çocuk el kaldırmış, öğretmen Ayşe'yi gösteriyor", "K2 söz kimde, K9", "Öğretmenin işareti", "yok", V07),
    ("V08", "karşılaştırma (2 panel)", "Ece anlatırken Yusuf telefona eğilmiş / Ece'ye bakıyor", "K10, K7", "Yusuf'un yönü", "2 panel bandı", V08),
    ("V09", "sahne", "Kapıda dede ve nine; Ayşe ve annesi karşılıyor", "K8 karşılama sözü", "Konuşan Ayşe", "balon", V09),
    ("V10", "sahne", "Sokakta nine yol soruyor, Kerem gösteriyor", "K8 kibar yanıt, US", "Konuşan Kerem", "balon", V10),
    ("V11", "seçenek ızgarası (duygu)", "Gülen, üzgün, kızgın, şaşkın yüz", "T3k habere uygun yüz ifadesi", "Yüz ifadesi", "4 alt bant", V11),
    ("V12", "karşılaştırma (2 panel)", "Kütüphanede yakından alçak ses / uzaktan seslenme", "K10, K7", "Uzaklık", "2 panel bandı", V12),
    ("V13", "sahne", "Markette satıcı sepeti veriyor, Yusuf alıyor", "K8 teşekkür sözü", "Konuşan Yusuf", "balon", V13),
    ("V14", "levha ızgarası", "Telefon yasak, el kaldır, yiyecek yasak, kitap", "K6, K9 sınıf kuralları", "Levha türü", "4 alt bant", V14),
    ("V15", "sahne", "Ece tablette dedesiyle görüntülü konuşuyor", "K2, K13 (görüntülü konuşma kuralları)", "Ekrandaki dede", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Konuşma kurallarını uygulayabilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
