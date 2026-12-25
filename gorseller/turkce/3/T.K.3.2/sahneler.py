"""T.K.3.2 Konuşmalarında içerik oluşturabilme · 3. sınıf (olay anlatma, betimleme, karşılaştırma, görüş ve gerekçe, tanıtma)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.K.3.2"


def V01():  # resimli olay (4 panel): kurbanlık değil; piknik: sepet hazırlama / otobüsle gitme / gölde piknik / çöpleri toplama
    a = [parka("ap_mutfak"), pk("anne_yan_duz", 520, True, 520), pk("kerem_yan_duz", 250, False, 400), esya("meyve_sepeti", 390, PZ, 100)]
    b = [rect(-5, -5, 810, 630, "#D7EEFA", sw=0.01), zemin_seridi(800, PZ, 90, P["yer_gri"]), esya("otobus", 400, PZ, 260)]
    c = [parka("ap_orman"), esya("gol", 560, PZ, 150), pk("kerem_yan_oturan", 230, False, 380), esya("sandvic", 330, PZ - 200, 50, capa="merkez")]
    d = [parka("ap_orman"), pk("kerem_yan_egilmis", 260, False, 400), esya("abur_cubur", 440, PZ + 2, 50), rect(520, PZ - 140, 90, 140, P["yesil"], rx=8, sw=3)]
    return paneller([a, b, c, d], LW, LH)


def V02():  # betimleme: çini tabak, seramik vaza, kilim tezgâhı
    return nesneler(["cini_tabak", "seramik_vazo", "kilim_tezgahi"], 3, (500, 420), boylar=[280, 300, 300])


def V03():  # karşılaştırma: köy evi ve apartman yan yana büyük
    return S(None, rect(0, 0, W, ZY, "#EAF4FB", sw=0.01), zemin_seridi(W, ZY, 40, P["acik_kahve"]), E("koy_evi", 450, ZY, 450), E("apartman", 1150, ZY, 640))


def V04():  # görüş: okul bahçesine ne yapılsın? üç seçenek resmi: kütüphane köşesi (kitaplık), spor alanı, bahçe (çiçek)
    return nesneler(["kitaplik", "spor_sahasi", "ari_cicek"], 3, (500, 420), boylar=[300, 220, 280])


def V05():  # tanıtma: memleket tanıtma — dağ, akarsu, köy evi, kilim (2x2)
    return nesneler(["dag", "akarsu", "koy_evi", "hali"], 2, (760, 400), boylar=[300, 260, 300, 260])


def V06():  # hatıra anlatma: Yusuf sahnede elinde fotoğraf (kamera) anlatıyor; dinleyiciler
    return S("ap_sinif", K("yusuf_on_gosteren", 800), E("kamera", 690, ZY - 270, 60, capa="merkez"),
             K("ece_yan_oturan", 300), K("ayse_yan_oturan", 1250, True))


def V07():  # neden-sonuç anlatma (2 panel): Ayşe bitkiyi sulamamış, solmuş / suladıktan sonra dik
    def bitki(dik):
        if dik:
            return "\n".join([rect(350, PZ - 110, 100, 110, P["koyu_turuncu"], rx=8, sw=3), path(f"M400,{PZ - 110} L400,{PZ - 330}", "none", sw=8, extra=f'style="stroke:{P["koyu_yesil"]}"'),
                              ellipse(360, PZ - 250, 40, 16, P["yesil"], sw=3), ellipse(440, PZ - 290, 40, 16, P["yesil"], sw=3), circle(400, PZ - 340, 26, P["kirmizi"], sw=3)])
        return "\n".join([rect(350, PZ - 110, 100, 110, P["koyu_turuncu"], rx=8, sw=3), path(f"M400,{PZ - 110} Q420,{PZ - 230} 480,{PZ - 200}", "none", sw=8, extra=f'style="stroke:{P["acik_kahve"]}"'),
                          ellipse(380, PZ - 150, 36, 13, P["acik_kahve"], sw=3), ellipse(470, PZ - 180, 36, 13, P["acik_kahve"], sw=3), circle(490, PZ - 190, 22, P["koyu_turuncu"], sw=3)])
    a = pzemin("#FFF6E5", P["ahsap"]) + [bitki(False), pk("ayse_yan_duz", 160, False, 400)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [bitki(True), pk("ayse_yan_duz", 160, False, 400)]
    return dizi(a, b)


def V08():  # meslek röportajı sonrası tanıtma: belediye çalışanı, itfaiyeci, doktor, çiftçi meslek araçlarıyla (4 panel)
    a = pzemin() + [pk("isci_yan_duz", 300, False, 520), esya("kamyon", 600, PZ, 180)]
    b = pzemin() + [pk("itfaiye_yan_duz", 300, False, 520), esya("yangin_sondurucu", 560, PZ, 160)]
    c = pzemin() + [pk("doktor_yan_duz", 300, False, 520), esya("ambulans", 600, PZ, 160)]
    d = pzemin() + [pk("ciftci_yan_duz", 300, False, 520), esya("traktor", 600, PZ, 180)]
    return paneller([a, b, c, d], LW, LH)


def V09():  # Atatürk ve kahramanlarımız: 10 Kasım saygı duruşu, sınıfta Kerem anlatıyor; panoda bayrak
    return S("ap_sinif", pano(900, 220, 380, 280, turk_bayragi(970, 260, 240)), K("kerem_on_duz", 700),
             K("ece_yan_oturan", 300), K("ayse_yan_oturan", 470), K("ogrt_k_yan_duz", 1380, True, 560))


def V10():  # tarif anlatma: çay demleme (3 panel): su ısıtma (çaydanlık yerine çay takımı) / bardaklar / ikram
    a = pzemin("#FFF6E5", P["ahsap"]) + [esya("cay_takimi", 400, PZ, 220)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [masa(150, PZ, 500, 200), esya("cay_takimi", 330, PZ - 208, 110), esya("bayram_sekeri", 520, PZ - 208, 60)]
    c = pzemin("#FFF6E5", P["ahsap"]) + [pk("nine_yan_oturan", 560, True, 520), pk("ece_yan_duz", 250, False, 400), esya("cay_takimi", 390, PZ - 220, 70, capa="merkez")]
    return dizi(a, b, c)


def V11():  # hayvan tanıtma kartları: leylek, ceylan, serçe (konuşma kartı)
    return nesneler([lambda L, Hh, a=a, r=r: kart(30, 20, L - 60, Hh - 40, r, (a, 1), 2) for a, r in (("leylek", P["mavi"]), ("ceylan", P["turuncu"]), ("serce", P["yesil"]))], 3, (500, 440))


def V12():  # görüş tartışması: masada iki seçenek (tablet ve kitap), Ece kitabı, Kerem tableti gösteriyor
    return S("ap_sinif", masa(560, ZY, 480, 230), E("kitap_acik", 680, ZY - 238, 60), tablet(860, ZY - 300, 120, 80),
             K("ece_on_gosteren", 380), K("kerem_on_gosteren", 1250))


def V13():  # gezi anlatımı: müze yerine eski kale surları önünde dede ve Yusuf
    return S(None, rect(0, 0, W, ZY, "#EAF4FB", sw=0.01), zemin_seridi(W, ZY, 40, P["acik_kahve"]), E("kale_surlari", 620, ZY, 620),
             K("dede_yan_gosteren", 1420, True, 560), K("yusuf_yan_yukari", 1180, True))


def V14():  # hayal: "Uzayda bir gün" — astronot ve Ayşe'nin düşüncesi
    return S("ap_uzay", E("uzay_istasyonu", 1100, 300, 260, capa="merkez"), E("astronot_on_duz", 500, 700, 420), E("dunya", 1380, 660, 150, capa="merkez"))


def V15():  # sınıf panosunda dört etkinlik fotoğrafı (yazısız): ağaç dikme, kitap okuma, futbol, satranç
    s = S("ap_sinif")
    ph = [("cinar", 0.9), ("kitap_acik", 0.6), ("futbol_topu", 0.6), ("satranc", 0.7)]
    s.ekle(mantar_pano(700, 180, 700, 400))
    for i, (a, k) in enumerate(ph):
        x, y = 740 + (i % 2) * 330, 210 + (i // 2) * 180
        s.ekle(rect(x, y, 290, 160, P["beyaz"], rx=6, sw=2.5), esya(a, x + 145, y + 80, 140 * k, capa="merkez"), raptiye(x + 145, y + 8))
    s.ekle(K("ayse_yan_gosteren" if False else "ayse_on_gosteren", 520))
    return s


PLAN = [
    ("V01", "olay dizisi (4 panel)", "Piknik: sepet hazırlama → otobüs → gölde yemek → çöp toplama", "K7 sıralı anlatım, K8", "Panel sırası", "4 panel bandı", V01),
    ("V02", "seçenek ızgarası (betimleme)", "Çini tabak, seramik vazo, kilim tezgâhı", "US betimleme, K6", "Desen, renk", "3 alt bant", V02),
    ("V03", "karşılaştırma (tek sahne)", "Köy evi ve apartman yan yana", "K7 benzer-farklı, US", "Yapı özellikleri", "yok", V03),
    ("V04", "seçenek ızgarası (görüş)", "Kitaplık, spor sahası, çiçek bahçesi", "K13 görüş-gerekçe, T3k", "Seçenekler", "3 alt bant", V04),
    ("V05", "seçenek ızgarası (tanıtma)", "Dağ, akarsu, köy evi, halı", "US yöresini tanıtma, K6", "Yöre ögeleri", "4 alt bant", V05),
    ("V06", "sahne", "Yusuf fotoğraf makinesini gösterip hatırasını anlatıyor", "K2, BG", "Kamera", "yok", V06),
    ("V07", "önce/sonra (2 panel)", "Solmuş bitki / sulanmış dik bitki", "K11 neden-sonuç anlatma", "Bitkinin durumu", "2 panel bandı", V07),
    ("V08", "eşleşme ızgarası (4 panel)", "Belediye çalışanı-kamyon, itfaiyeci-söndürücü, doktor-ambulans, çiftçi-traktör", "K6, US meslek tanıtma", "Kişi-araç", "4 panel bandı", V08),
    ("V09", "sahne", "Kerem panodaki bayrağın önünde anlatıyor (Atatürk ve Kahramanlarımız)", "K2, BG", "Bayrak", "yok", V09),
    ("V10", "olay dizisi (3 panel)", "Çay takımı → sofra → nineye ikram", "K7 tarif/süreç anlatma", "Panel sırası", "3 panel bandı", V10),
    ("V11", "seçenek ızgarası (kart)", "Leylek, ceylan, serçe tanıtma kartları", "K6, US tanıtma", "Kart resmi", "kart satırları", V11),
    ("V12", "sahne (görüş)", "Masada kitap ve tablet; Ece ve Kerem farklı görüşte", "K13 görüş-gerekçe", "Kim neyi gösteriyor", "yok", V12),
    ("V13", "sahne", "Kale surları önünde dede gösteriyor, Yusuf bakıyor", "US gezi anlatma, K2", "Kale", "yok", V13),
    ("V14", "sahne (hayal)", "Uzayda astronot, uzay istasyonu, Dünya", "US hayal anlatma", "Uzay ögeleri", "yok", V14),
    ("V15", "sahne", "Panoda 4 etkinlik fotoğrafı; Ayşe anlatıyor", "K2, K6 hangi etkinlik", "Fotoğraflar", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Konuşmalarında içerik oluşturabilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
