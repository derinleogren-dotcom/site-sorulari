"""T.Y.3.2 Yazılarında içerik oluşturabilme · 3. sınıf (görselden hikâye, betimleme, hikâye unsurları, sonunu tamamlama, bilgilendirici metin, şiir, tarif, kart, gözlem, anı, diyalog, haber, başlık, karşılaştırma, hayal)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.Y.3.2"


def V01():  # resimli hikâye (4 panel): Ayşe parkta yavru kedi buluyor / panoya ilan asıyor / nine geliyor / nine kediyi kucaklıyor
    a = [parka("ap_park"), pk("ayse_yan_egilmis", 330), esya("kedi_yavru", 470, PZ, 80)]
    b = pzemin("#EEF4FB") + [pano(330, 120, 380, 300, kagit(430, 150, 150, 220, 5)), pk("ayse_yan_yukari", 230), esya("kedi_yavru", 150, PZ, 70)]
    c = [parka("ap_sokak"), pk("ayse_yan_duz", 260), esya("kedi_yavru", 380, PZ, 70), pk("nine_yan_duz", 560, True, 520)]
    d = [parka("ap_sokak"), pk("ayse_yan_duz", 260), pk("nine_yan_duz", 500, True, 520), esya("kedi_yavru", 440, PZ - 230, 80)]
    return paneller([a, b, c, d], LW, LH)


def V02():  # betimleme: sonbahar ağacı, altında yapraklar; Ece bakıyor
    yap = "".join(ellipse(700 + i * 73 % 600, ZY - 8 - (i * 37 % 20), 18, 9, [P["turuncu"], P["sari"], P["kirmizi"]][i % 3], sw=2) for i in range(14))
    return S("ap_park", E("sonbahar_agaci", 900, ZY, 640), yap, K("ece_yan_yukari", 480))


def V03():  # hikâye unsurları seçimi: kişiler (dede, itfaiyeci, astronot) / yerler (sahil, orman, köy)
    bg = lambda ad: (lambda L, Hh: kirp("k" + ad, 40, 30, L - 80, Hh - 60, parca(ad, L / 2, Hh - 30, yukseklik=Hh - 60, capa="alt")))
    return nesneler(["dede_on_duz", "itfaiye_on_duz", "astronot_on_duz", bg("ap_sahil"), bg("ap_orman"), bg("ap_koy")], 3, (500, 360), boylar=[300, 300, 300, 0, 0, 0])


def V04():  # sonunu tamamla (3 panel): Ece parkta güneşte okuyor / yağmur bulutu geliyor / boş (kesik çerçeve)
    a = [parka("ap_park"), esya("gunes_disk", 680, 90, 100, capa="merkez"), pk("ece_yan_oturan", 330), esya("kitap_acik", 430, PZ - 250, 40, capa="merkez")]
    b = [parka("ap_park"), rect(-5, -5, 810, 630, "#41536B", sw=0.01, extra='opacity="0.3"'), esya("yagmur_bulutu", 560, 130, 220, capa="merkez"), pk("ece_yan_yukari", 300)]
    c = [rect(-5, -5, 810, 630, P["beyaz"], sw=0.01), rect(60, 60, 680, 500, P["beyaz"], rx=20, sw=4, extra='stroke-dasharray="22 16"'), soru_isareti_balon(330, 220, 140, 140, 400, 290) if False else ""]
    return dizi(a, b, c)


def V05():  # bilgilendirici metin görseli (2 panel): arı ve çiçek / bal peteği
    a = [rect(-5, -5, 810, 630, "#FFF8E1", sw=0.01), esya("ari_cicek", 400, 310, 440, capa="merkez")]
    b = [rect(-5, -5, 810, 630, "#FFF8E1", sw=0.01), esya("ari_petek", 400, 310, 400, capa="merkez")]
    return dizi(a, b)


def V06():  # şiir görseli: karlı köy, kar taneleri; Kerem ve Yusuf kar topu
    kar = "".join(circle((i * 137) % 1600, (i * 89) % 700, 7 + i % 3 * 3, P["beyaz"], sw=1.5) for i in range(70))
    return S("ap_koy", rect(0, 0, W, H, "#DDE7F2", sw=0.01, extra='opacity="0.45"'), rect(0, ZY - 40, W, H - ZY + 40, "#F7FBFF", sw=0.01), kar,
             K("kerem_yan_egilmis", 620), K("yusuf_yan_duz", 1000, True))


def V07():  # tarif şeması: ekmek + salata + peynir yerine süt -> sandviç
    s = Sahne(W, 600); xs = [60, 470, 880]
    for i, ad in enumerate(["ekmek", "salata", "sut"]):
        x = xs[i]
        s.ekle(rect(x, 90, 300, 300, P["beyaz"], rx=18, sw=3), esya(ad, x + 150, 240, 200, capa="merkez"), rect(x, 410, 300, 80, P["acik_gri"], rx=12, sw=2.5)); s.etiket_bandi(x, 410, 300, 80)
        if i < 2: s.ekle(line(x + 330, 240, x + 380, 240, sw=8), line(x + 355, 215, x + 355, 265, sw=8))
    s.ekle(line(1210, 240, 1260, 240, sw=8), ok_ucu(1278, 240, 0, P["kontur"], 30), rect(1300, 90, 260, 300, "#FFF4D6", rx=18, sw=3), esya("sandvic", 1430, 240, 180, capa="merkez"),
           rect(1300, 410, 260, 80, P["acik_gri"], rx=12, sw=2.5)); s.etiket_bandi(1300, 410, 260, 80)
    return s


def V08():  # teşekkür kartı: Kerem masada kart yazıyor, düşüncesinde itfaiyeci ağaçtaki kediyi kurtarıyor
    ic = esya("cinar", 1000, 380, 260) + esya("kedi", 1010, 200, 60, capa="merkez") + kisi("itfaiye_yan_yukari" if False else "itfaiye_yan_duz", 1180, 380, 240, True)
    return S("ap_salon", masa(560, ZY, 460, 230), K("kerem_yan_oturan", 460), kart(640, ZY - 300, 130, 70, P["yesil"], None, 1),
             dusunce(800, 60, 520, 360, 560, 440, ic))


def V09():  # gözlem günlüğü (3 panel): tohum / çimlenme / bezelye bitkisi
    bg = [rect(-5, -5, 810, 630, "#EEF6E6", sw=0.01), rect(-5, 480, 810, 160, P["ahsap"], sw=0.01)]
    return dizi(bg + [esya("bezelye_tohum", 400, 300, 220, capa="merkez")], bg + [esya("tohum_cimlenme", 400, 300, 400, capa="merkez")], bg + [esya("bezelye_bitkisi", 400, 520, 480)])


def V10():  # anı: 29 Ekim okul bahçesi; bayrak direği, balonlar, çocuklar
    return S("ap_okul_bahce", bayrak_direk(800, ZY, 620), E("balonlar", 1250, ZY - 300, 300), K("ece_on_duz", 480), K("kerem_on_duz", 620), K("ayse_on_duz", 1000), K("yusuf_on_duz", 1140))


def V11():  # diyalog: dede ve Yusuf çay içiyor; iki boş konuşma balonu
    return S("ap_salon", masa(800, ZY, 480, 230), E("cay_takimi", 800, ZY - 236, 110), K("dede_yan_oturan", 520, False, 560), K("yusuf_yan_oturan", 1080, True),
             balon(300, 80, 380, 140, 460, 300), balon(980, 140, 360, 130, 1060, 440))


def V12():  # haber: okulda yangın tatbikatı; itfaiyeci söndürücüyü gösteriyor, öğrenciler izliyor
    return S("ap_okul_bahce", K("itfaiye_yan_gosteren", 1000, True, 560), E("yangin_sondurucu", 1180, ZY, 160),
             K("ece_yan_duz", 420), K("yusuf_yan_duz", 560), K("ayse_yan_duz", 700), K("ogrt_k_yan_duz", 250, False, 560))


def V13():  # başlık bulma: 3 kitap kapağı (roket, ceylan, gemi), başlık bantları boş
    return nesneler([lambda L, Hh: kitap_kapagi(L / 2 - 120, 20, 240, 330, P["mor"], ("roket", 1)), lambda L, Hh: kitap_kapagi(L / 2 - 120, 20, 240, 330, P["yesil"], ("ceylan", 1)),
                     lambda L, Hh: kitap_kapagi(L / 2 - 120, 20, 240, 330, P["mavi"], ("gemi", 0.42))], 3, (500, 380))


def V14():  # karşılaştırma yazısı (2 panel): köy / şehir
    return dizi([parka("ap_koy")], [parka("ap_sokak")])


def V15():  # hayal: Yusuf masada düşünüyor; düşüncesinde roket, Satürn, astronot
    ic = esya("roket", 900, 300, 200) + esya("saturn", 1060, 200, 90, capa="merkez") + kisi("astronot_on_duz", 1220, 340, 210)
    return S("ap_salon", masa(560, ZY, 420, 220), K("yusuf_yan_oturan", 470), dusunce(760, 60, 620, 340, 560, 430, ic))


PLAN = [
    ("V01", "resimli hikâye (4 panel)", "Yavru kedi bulunur, ilan asılır, nine gelir, kedi sahibine döner", "K7 sıra, K13 hikâye yazma", "Kedinin yeri", "4 panel bandı", V01),
    ("V02", "sahne (betimleme)", "Sonbahar ağacı, yere düşen yapraklar, Ece", "K2 betimleme", "Renk ve yapraklar", "yok", V02),
    ("V03", "seçenek ızgarası (unsur)", "Dede, itfaiyeci, astronot / sahil, orman, köy", "K6 kişi-yer seçimi", "Kişi ve yer", "6 alt bant", V03),
    ("V04", "sonunu tamamla (3 panel)", "Güneşte okuma → yağmur bulutu → boş çerçeve", "K13 son yazma", "Hava değişimi", "3 panel bandı, son panel boş", V04),
    ("V05", "karşılaştırma (2 panel)", "Arı-çiçek / bal peteği", "K2 bilgilendirici metin", "Arının işi", "2 panel bandı", V05),
    ("V06", "sahne (şiir)", "Karlı köy, kar taneleri, Kerem ve Yusuf", "K2 şiir konusu", "Kar", "yok", V06),
    ("V07", "şema (tarif)", "Ekmek + salata + süt → sandviç", "K8 eksik malzeme, K7 sıra", "Malzemeler", "4 alt bant", V07),
    ("V08", "sahne (kart)", "Kerem teşekkür kartı yazıyor; düşüncede itfaiyeci ve kedi", "K2 kartın amacı", "Düşünce balonu", "yok", V08),
    ("V09", "olay dizisi (3 panel)", "Tohum → çimlenme → bitki", "K7 gözlem günlüğü", "Bitkinin boyu", "3 panel bandı", V09),
    ("V10", "sahne (anı)", "29 Ekim okul bahçesi, bayrak, balonlar, çocuklar", "K2 anı, BG (Atatürk teması)", "Bayrak, balon", "yok", V10),
    ("V11", "sahne (diyalog)", "Dede ve Yusuf çay içiyor; 2 boş balon", "K6 konuşma çizgisi/diyalog", "Kimin konuştuğu", "2 balon", V11),
    ("V12", "sahne (haber)", "Okulda yangın tatbikatı", "K2 5N1K", "Kişiler ve söndürücü", "yok", V12),
    ("V13", "seçenek ızgarası (başlık)", "Roket, ceylan, gemi kapakları", "K6 başlık-içerik", "Kapak resmi", "3 alt bant + boş başlık bantları", V13),
    ("V14", "karşılaştırma (2 panel)", "Köy / şehir", "K5 karşılaştırma yazısı", "Yapılar, araçlar", "2 panel bandı", V14),
    ("V15", "sahne (hayal)", "Yusuf düşünüyor; roket, Satürn, astronot", "K2 hayal-gerçek", "Düşünce balonu", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Yazılarında içerik oluşturabilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
