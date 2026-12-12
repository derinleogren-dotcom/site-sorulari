"""T.K.2.3 Konuşma kurallarını uygulayabilme · 2. sınıf (söz alma, sözü kesmeme, göz teması, ses tonu, nezaket sözcükleri)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.K.2.3"


def ses_olcer(cx, cy, n):
    o = []
    for i in range(3):
        h = 50 + i * 45; dolu = i < n
        o.append(rect(cx - 110 + i * 80, cy + 80 - h, 60, h, [P["yesil"], P["sari"], P["kirmizi"]][i] if dolu else P["acik_gri"], rx=8, sw=3))
    return "\n".join(o)


def V01():  # sınıfta Kerem el kaldırıyor; diğerleri oturuyor; öğretmen ona bakıyor
    return S("ap_sinif", K("ayse_yan_oturan", 330), K("kerem_on_gosteren", 640), K("yusuf_yan_oturan", 900), K("ogrt_e_yan_duz", 1350, True, 560))


def V02():  # 2 panel: Ece anlatırken Yusuf araya giriyor / Yusuf bekleyip dinliyor
    a = pzemin() + [pk("ece_yan_duz", 230), pk("yusuf_on_gosteren", 560)]
    b = pzemin() + [pk("ece_yan_duz", 230), pk("yusuf_yan_duz", 560, True)]
    return dizi(a, b)


def V03():  # 2 panel göz teması: Ayşe öğretmene dönük konuşuyor / arkasını dönmüş konuşuyor
    a = pzemin("#FFF6E5") + [pk("ayse_yan_duz", 260), pk("ogrt_k_yan_duz", 560, True, 560)]
    b = pzemin("#FFF6E5") + [pk("ayse_yan_duz", 260, True), pk("ogrt_k_yan_duz", 560, True, 560)]
    return dizi(a, b)


def V04():  # market kasasında Kerem satıcıya para veriyor (boş balon)
    return S("ap_market", E("market_kasasi", 1000, ZY, 300), K("esnaf_yan_duz", 1300, True, 560), K("kerem_yan_duz", 760),
             E("bozuk_para", 880, ZY - 200, 40, capa="merkez"), balon(250, 230, 380, 120, 740, 470))


def V05():  # sokakta Yusuf komşu nine ile selamlaşıyor (boş balon)
    return S("ap_sokak", K("yusuf_yan_duz", 650), K("nine_yan_duz", 950, True, 530), balon(200, 240, 380, 120, 640, 470))


def V06():  # kütüphanede herkes okurken Kerem ayakta yüksek sesle seslenmiş (hata)
    return S("ap_kutuphane", masa(500, ZY, 460, 230), K("ayse_yan_oturan", 420), K("ece_yan_oturan", 1080, True),
             E("kitap_acik", 640, ZY - 238, 45), E("kitap_acik", 860, ZY - 238, 45), K("kerem_on_gosteren", 1350))


def V07():  # eşleştirme: üstte kütüphane, park, hastane; altta ses ölçer (1, 3, 2 çubuk)
    L, Hh = 500, 330
    ust = [[parca(a, L / 2, Hh, yukseklik=Hh)] for a in ("ap_kutuphane", "ap_park", "ap_hastane")]
    alt = [[rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), ses_olcer(L / 2, Hh / 2, n)] for n in (2, 1, 3)]
    return izgara(ust + alt, 3, L, Hh, bant=70)


def V08():  # salonda dede kitap okurken Ece telefonla alçak sesle konuşuyor, uzakta
    return S("ap_salon", K("dede_yan_oturan", 420, False, 560), E("kitap_acik", 560, ZY - 300, 50, capa="merkez"),
             K("ece_yan_duz", 1250, True), E("akilli_telefon", 1205, ZY - 300, 60, capa="merkez"))


def V09():  # söz alma sırası (3 panel KARIŞIK): Kerem konuşuyor / Kerem el kaldırıyor / öğretmen ona işaret ediyor -> doğru 2-3-1
    a = pzemin() + [pk("kerem_on_gosteren", 250), pk("ogrt_k_yan_duz", 600, True, 560)]
    b = pzemin() + [pk("kerem_yan_oturan", 250), pk("ogrt_k_yan_duz", 600, True, 560)]
    c = pzemin() + [pk("kerem_yan_oturan", 250), pk("ogrt_k_yan_gosteren", 600, True, 560)]
    a[2] = pk("kerem_yan_duz", 250)
    b2 = pzemin() + [pk("kerem_on_gosteren", 250), pk("ogrt_k_yan_duz", 600, True, 560)]
    return dizi(a, b2, c)


def V10():  # konuşurken yüz ifadesi: kızgın, mutlu, üzgün, nötr
    return yuzler(["kizgin", "mutlu", "uzgun", "notr"])


def V11():  # okul bahçesinde Kerem ve Yusuf karşılıklı aynı anda konuşuyor; Ayşe aralarında sırayı gösteriyor
    return S("ap_okul_bahce", K("kerem_on_gosteren", 520), K("yusuf_on_gosteren", 1080), K("ayse_on_duz", 800),
             balon(260, 200, 300, 110, 470, 440), balon(1040, 200, 300, 110, 1120, 440))


def V12():  # misafir: salonda dede oturuyor; Ece çay ikram ediyor (boş balon)
    return S("ap_salon", K("dede_yan_oturan", 1100, True, 560), K("ece_yan_duz", 760), E("cay_takimi", 900, ZY - 240, 80, capa="merkez"),
             balon(260, 240, 360, 120, 740, 470))


def V13():  # 2 panel hitap: Ayşe dedeyle konuşuyor / Ayşe arkadaşı Kerem'le konuşuyor (iki boş balon)
    a = pzemin("#F2F8EC") + [pk("ayse_yan_duz", 250, False, 360), pk("dede_yan_duz", 560, True, 500), balon(30, 15, 330, 90, 260, 165)]
    b = pzemin("#F2F8EC") + [pk("ayse_yan_duz", 250, False, 360), pk("kerem_yan_duz", 560, True, 360), balon(30, 15, 330, 90, 260, 165)]
    return dizi(a, b)


def V14():  # doktor muayenesi: Yusuf doktorun sorusunu cevaplıyor (boş balon), annesi yanında
    return S("ap_hastane", K("doktor_yan_oturan", 1100, True, 560), K("yusuf_yan_oturan", 720), K("anne_yan_duz", 430, False, 540),
             balon(560, 200, 360, 120, 740, 470))


def V15():  # kuşbakışı sınıf çemberi: yuvarlak halı etrafında 6 çocuk; konuşma topu Ayşe'de
    s = Sahne(W, 900); s.ekle(rect(0, 0, W, 900, "#F4EBDD", sw=0.01), circle(800, 450, 330, "#E9C9A0", sw=3), circle(800, 450, 250, "#F3DEBF", sw=2))
    adlar = ["ayse", "kerem", "ece", "yusuf", "kerem", "ece"]
    for i, ad in enumerate(adlar):
        a = math.radians(-90 + i * 60); x, y = 800 + 380 * math.cos(a), 450 + 380 * math.sin(a)
        s.ekle(ust_cocuk(x, y, ad, 46))
    s.ekle(circle(800 + 300 * math.cos(math.radians(-90)), 450 + 300 * math.sin(math.radians(-90)) + 10, 30, P["kirmizi"], sw=3))
    return s


PLAN = [
    ("V01", "sahne", "Sınıfta Kerem el kaldırıyor, öğretmen ona bakıyor", "K2 söz alma, K9", "Kerem'in kalkık eli", "yok", V01),
    ("V02", "karşılaştırma (2 panel)", "Ece anlatırken Yusuf araya giriyor / Yusuf dinliyor", "K10 hata, K7", "Yusuf'un pozu", "2 panel bandı", V02),
    ("V03", "karşılaştırma (2 panel)", "Ayşe öğretmene dönük / arkası dönük konuşuyor", "K10 göz teması, K13", "Ayşe'nin yönü", "2 panel bandı", V03),
    ("V04", "sahne", "Markette Kerem satıcıya para veriyor", "K8 nezaket sözü (balon)", "Konuşan Kerem", "balon", V04),
    ("V05", "sahne", "Yusuf komşu nine ile selamlaşıyor", "K8 selamlaşma sözü, US", "Konuşan Yusuf", "balon", V05),
    ("V06", "sahne", "Kütüphanede herkes okurken Kerem ayakta sesleniyor", "K10 hata bulma, T3k", "Kerem'in pozu, mekân", "yok", V06),
    ("V07", "eşleştirme ızgarası (3+3)", "Kütüphane, park, hastane / 2, 1, 3 çubuklu ses ölçer", "K6 mekân-ses tonu eşleme", "Çubuk sayısı", "6 alt bant", V07),
    ("V08", "sahne", "Dede kitap okurken Ece uzakta telefonla konuşuyor", "K13 görüş, K9", "Uzaklık, telefon", "yok", V08),
    ("V09", "olay dizisi KARIŞIK (3 panel)", "Kerem konuşuyor / el kaldırıyor / öğretmen işaret ediyor (doğru 2-3-1)", "K7 söz alma sırası", "Poz ve işaret", "3 panel bandı", V09),
    ("V10", "seçenek ızgarası (duygu)", "Kızgın, mutlu, üzgün, nötr yüz", "T3k uygun yüz ifadesi", "Yüz ifadesi", "4 alt bant", V10),
    ("V11", "sahne", "Kerem ve Yusuf aynı anda konuşuyor, Ayşe aralarında", "K10, K11 ne yapmalı", "İki balon aynı anda", "2 balon", V11),
    ("V12", "sahne", "Ece dedesine çay ikram ediyor", "K8 nezaket sözü", "Konuşan Ece", "balon", V12),
    ("V13", "karşılaştırma (2 panel)", "Ayşe dedesiyle / arkadaşıyla konuşuyor", "K6 hitap-kişi eşleme", "Dinleyen kişi", "2 balon + 2 panel bandı", V13),
    ("V14", "sahne", "Doktor soruyor, Yusuf cevaplıyor, annesi yanında", "K8 balon, K2", "Konuşan Yusuf", "balon", V14),
    ("V15", "şema (kuşbakışı)", "Halı çevresinde 6 çocuk, konuşma topu Ayşe'de (üstte)", "K2 sıra kimde, K9", "Topun yeri", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Konuşma kurallarını uygulayabilme", "2. sınıf Türkçe, 1. dönem. Hedef görselli oran %60.", sys.argv)
