"""T.Y.2.1 Yazılı anlatım becerilerini yönetebilme · 2. sınıf (yazma amacı, plan, materyal, oturuş, yazma ortamı)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.Y.2.1"


def defter_ust(x, y, w, h):
    return "\n".join([rect(x, y, w, h, P["beyaz"], rx=3, sw=2.5), line(x + w / 2, y, x + w / 2, y + h, sw=2)])


def V01():  # 2 panel oturuş: masada dik oturup yazıyor / ayakta masaya eğilmiş yazıyor
    a = pzemin("#FFF6E5", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("kerem_yan_oturan", 250), defter_ust(410, PZ - 192, 150, 22)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("kerem_yan_egilmis", 230), defter_ust(410, PZ - 192, 150, 22)]
    return dizi(a, b)


def V02():  # yazma araçları: kalem, silgili kalem, defter, cetvel, boya kalemi, kalemlik
    return nesneler(["kalem", "silgi_kalem", lambda L, Hh: spiral_defter(L / 2 - 90, 50, 180, 250, P["acik_mavi"]), "cetvel", "boya_kalemi", "kalemlik"], 3,
                    boylar=[200, 220, 0, 120, 220, 220])


def V03():  # yazı türleri: mektup-zarf, davetiye, kart, afiş
    return nesneler([lambda L, Hh: zarf(L / 2 - 130, 100, 260, 160), "davetiye_bos",
                     lambda L, Hh: kart(L / 2 - 120, 30, 240, 300, P["yesil"], ("hediye_kutusu", 0.9)),
                     lambda L, Hh: afis(L / 2 - 110, 20, 220, 320, P["turuncu"], ("kitap_yigini", 0.9), 2)], 4, (380, 360), boylar=[0, 250, 0, 0])


def V04():  # yazma planı şeması: düşün (düşünce balonu) -> yaz (kalem ve defter) -> kontrol et (büyüteç)
    s = Sahne(W, 600); xs = [120, 620, 1120]
    ics = [lambda x: dusunce(x + 60, 140, 240, 160, x + 180, 400) + yuz(x + 180, 220, 50, "mutlu"),
           lambda x: spiral_defter(x + 110, 140, 150, 210) + kalem_cizgi(x + 150, 330, x + 300, 160),
           lambda x: esya("buyutec", x + 180, 260, 230, capa="merkez")]
    for i, x in enumerate(xs):
        s.ekle(rect(x, 80, 360, 360, P["beyaz"], rx=18, sw=3), ics[i](x), rect(x, 460, 360, 90, P["acik_gri"], rx=12, sw=2.5))
        s.etiket_bandi(x, 460, 360, 90)
        if i < 2: s.ekle(line(x + 375, 260, x + 485, 260, sw=8), ok_ucu(x + 500, 260, 0, P["kontur"], 34))
    return s


def V05():  # Ece masada mektup yazıyor, düşüncesinde ninesi
    return S("ap_salon", masa(560, ZY, 460, 230), K("ece_yan_oturan", 460), kagit(640, ZY - 262, 130, 30, 0, baslik=False),
             dusunce(820, 90, 380, 300, 560, 430, kisi("nine_on_duz", 1010, 360, 230)))


def V06():  # yazma ortamı: salon, kütüphane, sokak, market
    return kare_izgara([[parca(a, 400, 450, yukseklik=450)] for a in ("ap_salon", "ap_kutuphane", "ap_sokak", "ap_market")])


def V07():  # davetiye hazırlama (3 panel): kart boyuyor / zarfa koyuyor / Ece'ye veriyor
    a = pzemin("#FDF1F4", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("ayse_yan_oturan", 250), kart(410, PZ - 262, 120, 90, P["kirmizi"], None, 1)]
    b = pzemin("#FDF1F4", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("ayse_yan_oturan", 250), zarf(410, PZ - 240, 130, 70)]
    c = [parka("ap_okul_bahce"), pk("ayse_yan_duz", 280), pk("ece_yan_duz", 520, True), zarf(350, PZ - 250, 90, 50)]
    return dizi(a, b, c)


def V08():  # konu seçme: Kerem düşünüyor; düşüncesinde kedi, top, ağaç
    return S("ap_sinif", masa(560, ZY, 420, 220), K("kerem_yan_oturan", 470),
             dusunce(760, 70, 620, 320, 560, 430, esya("kedi", 900, 290, 150) + esya("futbol_topu", 1070, 270, 90) + esya("cinar", 1240, 300, 190)))


def V09():  # markette Yusuf elindeki alışveriş listesine bakıyor, annesi sepeti tutuyor
    return S("ap_market", K("yusuf_yan_duz", 650), kagit(700, 610, 70, 100, 4, baslik=False), K("anne_yan_duz", 950, True, 540),
             E("alisveris_sepeti", 860, ZY - 120, 110))


def V10():  # Ece masaya annesine not bırakıp kapıdan çıkıyor
    return S("ap_mutfak", masa(560, ZY, 420, 220), kagit(720, ZY - 232, 90, 26, 0, baslik=False), K("ece_yan_yuruyen", 1250))


def V11():  # karşılaştırma: düzenli defter sayfası / dağınık sayfa (eğri satırlar, leke)
    def sayfa(duzgun):
        o = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), rect(150, 40, 500, 540, P["beyaz"], rx=6, sw=3), line(210, 40, 210, 580, sw=2, color=P["kirmizi"])]
        for i in range(10):
            y = 90 + i * 48; o.append(line(150, y + 14, 650, y + 14, sw=1.2, color=P["acik_mavi"]))
            if duzgun: o.append(rect(230, y, 390 if i % 4 != 3 else 220, 12, P["gri"], rx=6, sw=0.01))
            else: o.append(f'<rect x="{235 + (i * 37) % 60}" y="{y - 6 + (i % 3) * 5}" width="{260 + (i * 53) % 120}" height="12" rx="6" fill="{P["gri"]}" transform="rotate({(-4 + (i * 7) % 9)} 400 {y})"/>')
        if not duzgun: o += [ellipse(520, 400, 40, 26, "#6D7FB3", sw=0.01, extra='opacity="0.7"'), ellipse(300, 190, 22, 14, "#6D7FB3", sw=0.01, extra='opacity="0.6"')]
        return o
    return dizi(sayfa(True), sayfa(False))


def V12():  # araç-iş eşleştirme: üstte cetvel, silgili kalem, boya kalemi / altta düz çizgi, silinmiş leke, boyalı resim (karışık)
    L, Hh = 500, 300
    c = lambda ic: [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01)] + ic
    return izgara([c([esya("cetvel", 250, 150, 70, capa="merkez")]), c([esya("silgi_kalem", 250, 150, 200, capa="merkez")]), c([esya("boya_kalemi", 250, 150, 200, capa="merkez")]),
                   c([circle(250, 150, 90, P["sari"], sw=3), poly([(250, 70), (330, 200), (170, 200)], P["kirmizi"], sw=3)]),
                   c([line(80, 150, 420, 150, sw=5)]),
                   c([ellipse(250, 150, 110, 45, "#E3E6EA", sw=0.01), path("M170,160 q30,-30 60,0 t60,0", "none", sw=2, extra='opacity="0.35"')])],
                  3, L, Hh, bant=60)


def V13():  # 23 Nisan için sınıfta afiş hazırlayan Ece ve Kerem
    return S("ap_sinif", masa(480, ZY, 600, 230), afis(620, ZY - 300, 300, 80, P["kirmizi"]) if False else rect(600, ZY - 250, 340, 24, P["beyaz"], rx=4, sw=2.5),
             turk_bayragi(690, ZY - 247, 60), E("boya_kalemi", 980, ZY - 238, 80), K("ece_yan_egilmis", 400), K("kerem_yan_egilmis", 1200, True))


def V14():  # 2 panel: Kerem tablette yazıyor / defterde yazıyor
    a = pzemin("#EAF4FB", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("kerem_yan_oturan", 250), tablet(420, PZ - 196, 130, 24)]
    b = pzemin("#EAF4FB", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("kerem_yan_oturan", 250), defter_ust(410, PZ - 192, 150, 22)]
    return dizi(a, b)


def V15():  # kartpostal: solda sahil resmi, sağda satırlar ve pul
    s = Sahne(W, 900)
    s.ekle(rect(200, 120, 1200, 700, "#FFFDF6", rx=14, sw=3), kirp("kp", 240, 160, 540, 620, parca("ap_sahil", 510, 780, yukseklik=620)),
           rect(240, 160, 540, 620, "none", rx=6, sw=3), line(830, 180, 830, 760, sw=2.5),
           rect(1220, 170, 130, 150, P["kirmizi"], rx=6, sw=2.5), satirlar(880, 420, 460, 5, ara=70, kal=10, son=1))
    return s


PLAN = [
    ("V01", "karşılaştırma (2 panel)", "Kerem oturup yazıyor / ayakta eğilip yazıyor", "K10 yanlış duruş, K7", "Duruş", "2 panel bandı", V01),
    ("V02", "seçenek ızgarası", "Kalem, silgili kalem, defter, cetvel, boya, kalemlik", "K6, K2 hangi araç", "Araç", "6 alt bant", V02),
    ("V03", "seçenek ızgarası (belge)", "Zarf, davetiye, kart, afiş", "K6 yazı türü-amaç", "Belge türü", "4 alt bant", V03),
    ("V04", "şema (yazma planı)", "Düşün → yaz → kontrol et", "K7 sıralama, K8 eksik adım", "Kutu sırası", "3 alt bant", V04),
    ("V05", "sahne + düşünce", "Ece masada mektup yazıyor; düşüncesinde ninesi", "K2 kime yazıyor, US", "Düşünce", "yok", V05),
    ("V06", "mekân ızgarası", "Salon, kütüphane, sokak, market", "T3k yazmaya uygun ortam", "Ortam", "4 alt bant", V06),
    ("V07", "olay dizisi (3 panel)", "Ayşe kart yapıyor → zarfa koyuyor → Ece'ye veriyor", "K7, K8", "Kart/zarf", "3 panel bandı", V07),
    ("V08", "sahne + düşünce", "Kerem düşünüyor: kedi, top, ağaç", "K2 konu seçimi, US", "Düşünce içeriği", "yok", V08),
    ("V09", "sahne", "Markette Yusuf alışveriş listesine bakıyor, annesi sepetle", "K2 yazma amacı, BG", "Liste", "liste satırları", V09),
    ("V10", "sahne (çıkarım)", "Ece masaya not bırakıp çıkıyor", "BG çıkarım (neden not yazdı)", "Not kâğıdı", "yok", V10),
    ("V11", "karşılaştırma (2 panel)", "Düzenli defter / eğri satırlı, lekeli defter", "K10, K7", "Satır düzeni", "2 panel bandı", V11),
    ("V12", "eşleştirme ızgarası (3+3)", "Cetvel, silgili kalem, boya / boyalı resim, düz çizgi, silinmiş iz", "K6 araç-iş", "Karışık sıra", "6 alt bant", V12),
    ("V13", "sahne", "23 Nisan için Ece ve Kerem sınıfta afiş hazırlıyor", "K2, BG", "Afiş, bayrak", "yok", V13),
    ("V14", "karşılaştırma (2 panel)", "Kerem tablette / defterde yazıyor", "K7, K13", "Araç", "2 panel bandı", V14),
    ("V15", "belge (kartpostal)", "Solda sahil resmi, sağda satırlar ve pul", "K2 kartpostal bölümleri, K8", "Bölümler", "satırlar", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Yazılı anlatım becerilerini yönetebilme", "2. sınıf Türkçe, 1. dönem. Hedef görselli oran %60.", sys.argv)
