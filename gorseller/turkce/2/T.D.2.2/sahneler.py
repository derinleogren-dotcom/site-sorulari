"""T.D.2.2 Dinledikleri/izledikleri ile ilgili anlam oluşturabilme · 2. sınıf (yüzey anlam, basit çıkarım, karşılaştırma).
Dinleme metinleri bu sahnelere göre yazılır: kim, nerede, ne zaman, ne yaptı, neden, sonra ne oldu."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.D.2.2"


def V01():  # KARIŞIK dizi: [Ece kitapları rafa diziyor] [yerde dağınık kitaplar, Ece bakıyor] [öğretmen teşekkür ediyor] -> doğru 2-1-3
    kl = esya("kitaplik", 600, PZ + 5, 330)
    a = pzemin("#FFF6E5") + [kl, pk("ece_yan_yukari", 380)]
    b = pzemin("#FFF6E5") + [kl, pk("ece_yan_egilmis", 220), esya("kitap_yigini", 430, PZ + 4, 70), esya("kitap_acik", 330, PZ + 4, 40)]
    c = pzemin("#FFF6E5") + [kl, pk("ece_yan_duz", 250), pk("ogrt_k_yan_gosteren", 430, True, 560)]
    return dizi(a, b, c)


def V02():  # sokakta Yusuf ninenin alışveriş sepetini taşıyor
    return S("ap_sokak", K("nine_yan_yuruyen" if False else "nine_yan_duz", 950, False, 530), K("yusuf_yan_yuruyen", 700),
             E("alisveris_sepeti", 800, ZY - 120, 110))


def V03():  # 23 Nisan: okul bahçesinde bayrak süsleri, balonlar, bayrak direği; dört çocuk
    return S("ap_okul_bahce", E("bayrak_dizisi", 800, 300, 150, capa="merkez"), bayrak_direk(240, ZY, 560, 200),
             E("balonlar", 1450, 640, 320), K("ece_on_duz", 560), K("kerem_on_duz", 760), K("ayse_on_duz", 960), K("yusuf_on_duz", 1160))


def V04():  # çiftlikte Ayşe kediye, çiftçi köpeğe mama veriyor
    return S("ap_ciftlik", K("ayse_yan_egilmis", 520), E("kedi", 720, ZY, 140, True), ellipse(640, ZY - 6, 40, 12, P["beyaz"], sw=3),
             K("ciftci_yan_duz", 1350, True), E("kopek", 1100, ZY, 180))


def V05():  # ipuçlu çıkarım: ormanda çadır, sırt çantası, pusula; dede ve Yusuf -> kamp
    return S("ap_orman", E("kamp_cadiri", 1150, ZY, 300), E("okul_cantasi", 900, ZY, 90), E("pusula", 662, ZY - 178, 44, capa="merkez"),
             K("dede_yan_gosteren", 420, False, 560), K("yusuf_yan_duz", 700, True))


def V06():  # çıkarım: hastanede doktor, oturan Ece, annesi -> Ece hasta
    return S("ap_hastane", K("doktor_yan_gosteren", 1200, True, 560), K("ece_yan_oturan", 760), K("anne_yan_duz", 450, False, 540))


def V07():  # önce/sonra: Kerem'in odası dağınık / toplu (oyuncaklar kutuda)
    a = pzemin("#FDF1F4", P["ahsap"]) + [pk("kerem_on_duz", 400), esya("lego", 140, PZ + 2, 50), esya("oyuncak_araba2", 620, PZ + 2, 50),
                                        esya("top_oyuncak", 250, PZ - 120, 60), esya("bebek_oyuncak", 700, PZ + 2, 80), esya("kitap_acik", 560, PZ + 2, 30)]
    b = pzemin("#FDF1F4", P["ahsap"]) + [pk("kerem_on_duz", 400), esya("koli", 640, PZ + 2, 130), esya("kitap_yigini", 150, PZ + 2, 80)]
    return dizi(a, b)


def V08():  # mevsim ipuçları: sonbahar ağacı, kar, yaz ağacı ve güneş, çiçek ve arı
    def gok(renk): return rect(-5, -5, 810, 460, renk, sw=0.01)
    kar = [gok("#DCE9F5"), rect(-5, 380, 810, 80, P["beyaz"], sw=0.01)] + [esya("kar_tanesi", 60 + (i * 137) % 700, 40 + (i * 83) % 300, 40, capa="merkez") for i in range(10)]
    son = [gok("#FCEBD2"), zemin_seridi(800, 380, 80, P["acik_kahve"]), esya("sonbahar_agaci", 400, 400, 340)]
    yaz = [gok("#D7EEFA"), zemin_seridi(800, 380, 80), esya("cinar", 450, 400, 330), esya("gunes_disk", 120, 100, 110, capa="merkez")]
    bah = [gok("#EAF7E1"), zemin_seridi(800, 380, 80), esya("ari_cicek", 400, 390, 300)]
    return kare_izgara([son, kar, yaz, bah], 2, (800, 450))


def V09():  # günün zamanı: üç rakamsız saat ve yanında olay (kahvaltı 8, okul 10, uyku 21)
    def pan(sa, ic, renk):
        return [rect(-5, -5, 810, 630, renk, sw=0.01), saat(230, 230, 150, sa, 0)] + ic
    a = pan(8, [esya("ekmek", 560, 300, 120), esya("sut", 680, 320, 150)], "#FFF6E5")
    b = pan(10, [esya("okul_cantasi", 600, 330, 200)], "#EAF4FB")
    c = pan(21, [esya("ay_dolunay", 600, 220, 140, capa="merkez"), esya("yildiz", 700, 120, 50, capa="merkez")], "#3B4A6B")
    return dizi(a, b, c)


def V10():  # kişi ızgarası: doktor, itfaiyeci, çiftçi, satıcı
    s = Sahne(W, 800); s.ekle(rect(-5, 640, W + 10, 170, P["acik_gri"], sw=0.01))
    for i, ad in enumerate(["doktor_on_duz", "itfaiye_on_duz", "ciftci_on_duz", "esnaf_on_duz"]):
        x = 220 + i * 390; s.ekle(kisi(ad, x, 650, 520)); s.etiket_bandi(x - 150, 680, 300, 90)
    return s


def V11():  # kahramanın duygusu: mutlu, üzgün, şaşkın, kızgın
    return yuzler(["mutlu", "uzgun", "saskin", "kizgin"])


def V12():  # paylaşma: Ece bağış kumbarasına para atıyor, yanında yardım kolisi, Kerem koli taşıyor
    return S("ap_okul_bahce", masa(560, ZY, 420, 220), E("bagis_kumbarasi", 700, ZY - 228, 120), E("yardim_kolisi", 880, ZY - 228, 120),
             K("ece_yan_duz", 450), K("kerem_yan_yuruyen", 1250, True), E("koli", 1150, ZY - 170, 100))


def V13():  # parkta Ayşe bankta tek başına; Ece onu oyuna çağırıyor (gösteriyor), Yusuf ip tutuyor
    return S("ap_park", K("ayse_yan_oturan", 420), K("ece_on_gosteren", 900), K("yusuf_yan_duz", 1150, True), E("ip_atlama", 1030, ZY, 110))


def V14():  # köyde tatil: köy evi önünde dede, nine, Kerem; tavuklar
    return S("ap_koy", K("dede_on_duz", 560, False, 560), K("nine_on_duz", 760, False, 530), K("kerem_yan_duz", 980, True),
             E("tavuk", 1250, ZY, 120), E("tavuk", 1400, ZY - 10, 110, True))


def V15():  # neden-sonuç 2 panel: masada unutulan matara; parkta Ayşe suyunu Kerem'le paylaşıyor
    a = pzemin("#FFF6E5", P["ahsap"]) + [masa(90, PZ, 300, 170), esya("su_matarasi", 240, PZ - 178, 90), pk("kerem_yan_yuruyen", 600)]
    b = [parka("ap_park"), pk("kerem_yan_duz", 300), pk("ayse_yan_duz", 520, True), esya("su_matarasi", 420, PZ - 220, 70)]
    return dizi(a, b)


PLAN = [
    ("V01", "olay dizisi KARIŞIK (3 panel)", "Ece rafa kitap diziyor / yerde dağınık kitaplar / öğretmen teşekkür ediyor (doğru sıra 2-1-3)", "K7 sıralama, K11 sonra ne oldu", "Kitapların yeri", "3 panel bandı", V01),
    ("V02", "sahne", "Yusuf ninenin alışveriş sepetini taşıyor (sokak)", "K2 kim/kime, BG değer", "Sepetin Yusuf'ta olması", "yok", V02),
    ("V03", "sahne", "23 Nisan: okul bahçesi, bayrak süsleri, balonlar, 4 çocuk", "K2 ne zaman, K4 sayma", "Bayrak, süs, balon", "yok", V03),
    ("V04", "sahne", "Çiftlikte Ayşe kediye, çiftçi köpeğe mama veriyor", "K6 kim-hangi hayvan, K9", "Kişi-hayvan eşleşmesi", "yok", V04),
    ("V05", "sahne (çıkarım)", "Ormanda çadır, çanta, pusula; dede ve Yusuf", "BG çıkarım (ne yapıyorlar), US", "Çadır+çanta+pusula", "yok", V05),
    ("V06", "sahne (çıkarım)", "Hastanede doktor, oturan Ece, annesi", "BG çıkarım (neden oradalar), K13", "Doktor, mekân", "yok", V06),
    ("V07", "karşılaştırma (2 panel)", "Kerem'in odası dağınık / toplu", "K7 karşılaştırma, K11 ne değişti", "Oyuncakların yeri", "2 panel bandı", V07),
    ("V08", "seçenek ızgarası (mevsim)", "Sonbahar ağacı, kar, yaz ve güneş, çiçek ve arı", "K6 mevsim, K2 hikâye ne zaman", "Mevsim ipucu", "4 alt bant", V08),
    ("V09", "olay dizisi (3 panel, saat)", "Saat 8 kahvaltı, saat 10 okul, saat 21 gece", "K7 zaman sırası, K8 eksik halka", "Saat ibreleri", "3 panel bandı", V09),
    ("V10", "kişi ızgarası", "Doktor, itfaiyeci, çiftçi, satıcı", "K2 kim anlatıyor/kime gitti", "Meslek kıyafeti", "4 alt bant", V10),
    ("V11", "seçenek ızgarası (duygu)", "Mutlu, üzgün, şaşkın, kızgın yüz", "K2 kahramanın duygusu, T3k", "Yüz ifadesi", "4 alt bant", V11),
    ("V12", "sahne", "Ece bağış kumbarasına para atıyor, Kerem koli taşıyor", "K2, BG değer (paylaşma)", "Kumbara, koli", "yok", V12),
    ("V13", "sahne (çıkarım)", "Ayşe bankta yalnız; Ece onu gösterip oyuna çağırıyor; Yusuf ip tutuyor", "BG çıkarım, K13 görüş", "Ece'nin işareti, Ayşe'nin yalnızlığı", "yok", V13),
    ("V14", "sahne", "Köyde dede, nine, Kerem ve tavuklar", "K2 nerede/kiminle, K4", "Mekân, kişiler", "yok", V14),
    ("V15", "neden-sonuç (2 panel)", "Masada unutulan matara / parkta Ayşe suyunu paylaşıyor", "K11 neden-sonuç, K7", "Mataranın yeri", "2 panel bandı", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Dinledikleri/izledikleri ile ilgili anlam oluşturabilme", "2. sınıf Türkçe, 1. dönem. Dinleme metni sahneye göre yazılır (öğretmen okur). Hedef görselli oran %60.", sys.argv)
