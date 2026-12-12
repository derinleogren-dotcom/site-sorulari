"""T.D.3.2 Dinledikleri/izledikleri ile ilgili anlam oluşturabilme · 3. sınıf (yüzey anlam, basit çıkarım, karşılaştırma, sınıflandırma)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.D.3.2"


def V01():  # KARIŞIK tatbikat dizisi (4 panel): toplanma alanında sayım / alarm çalıyor / sırayla yürüyüş / toplanma alanına varış -> 2-3-4-1
    a = [parka("ap_okul_bahce"), esya("toplanma_alani", 640, PZ, 200), pk("ogrt_e_yan_gosteren", 420, False, 520), pk("kerem_on_duz", 150, False, 340), pk("ece_on_duz", 260, False, 340)]
    b = [parka("ap_sinif"), esya("yangin_alarm", 560, 150, 120, capa="merkez"), pk("kerem_yan_yukari", 250, False, 380), pk("ece_yan_yukari", 380, False, 380)]
    c = [parka("ap_okul_bahce"), pk("ogrt_e_yan_yuruyen" if False else "ogrt_e_yan_duz", 620, False, 520), pk("ece_yan_yuruyen", 430, False, 360), pk("kerem_yan_yuruyen", 270, False, 360), pk("ayse_yan_yuruyen", 110, False, 360)]
    d = [parka("ap_okul_bahce"), esya("toplanma_alani", 600, PZ, 200), pk("kerem_on_duz", 300, False, 340), pk("ece_on_duz", 420, False, 340)]
    return paneller([a, b, c, d], LW, LH)


def V02():  # çıkarım: Yusuf kumbarasının yanında, düşüncesinde bisiklet
    return S("ap_salon", masa(560, ZY, 360, 210), E("kumbara", 720, ZY - 218, 110), K("yusuf_yan_duz", 460),
             dusunce(840, 90, 420, 280, 600, 430, esya("bisiklet", 1050, 330, 180)))


def V03():  # sınıflandırma: köpek, ağaç, kalem, balık, koli, serçe (canlı/cansız)
    return nesneler(["kopek", "cinar", "kalem", "balik", "koli", "serce"], 3, boylar=[230, 260, 200, 140, 200, 150])


def V04():  # karşılaştırma: köy evi önünde nine ve tavuk / apartman önünde anne ve otobüs
    a = [rect(-5, -5, 810, 630, "#EAF4FB", sw=0.01), zemin_seridi(800, PZ, 90, P["acik_kahve"]), esya("koy_evi", 400, PZ, 330), pk("nine_yan_duz", 150, False, 420), esya("tavuk", 650, PZ, 90, True)]
    b = [rect(-5, -5, 810, 630, "#EAF4FB", sw=0.01), zemin_seridi(800, PZ, 90, P["yer_gri"]), esya("apartman", 420, PZ, 440), pk("anne_yan_duz", 120, False, 420), esya("otobus", 650, PZ, 120)]
    return dizi(a, b)


def V05():  # dağ yürüyüşü: dede ceylanı gösteriyor, Ayşe bakıyor
    return S("ap_dag", K("dede_yan_gosteren", 420, False, 560), K("ayse_yan_duz", 640), E("ceylan", 1250, ZY - 40, 200, True))


def V06():  # çıkarım: okul bahçesinde yerde beslenme çantası; Kerem eğilmiş bakıyor; Ece uzaklaşıyor
    return S("ap_okul_bahce", E("beslenme_cantasi", 820, ZY, 80), K("kerem_yan_egilmis", 640), K("ece_yan_yuruyen", 1300))


def V07():  # duygular: korkmuş, uykulu, şaşkın, mutlu
    return yuzler(["korkmus", "uykulu", "saskin", "mutlu"])


def V08():  # kuşbakışı orman kroki: çadır, göl, iki yol (biri ağaçlar arasından, biri köprüden)
    s = Sahne(W, 900); s.ekle(rect(0, 0, W, 900, "#DCEBCB", sw=0.01))
    s.ekle(ellipse(1250, 620, 230, 150, P["deniz"], sw=3), rect(640, 380, 120, 260, P["deniz"], sw=0.01))
    for x, y in [(300, 220), (420, 150), (520, 300), (900, 180), (1050, 120), (330, 700), (600, 780)]:
        s.ekle(circle(x, y, 55, P["koyu_yesil"], sw=3), circle(x - 10, y - 10, 25, P["yesil"], sw=0.01))
    s.ekle(esya("kamp_cadiri", 260, 520, 150), rect(630, 470, 140, 40, P["acik_kahve"], rx=6, sw=3))
    s.ekle(kesik_yol([(340, 480), (480, 420), (700, 300), (900, 330), (1100, 470)], P["kirmizi"]),
           kesik_yol([(340, 520), (500, 500), (700, 490), (900, 560), (1040, 600)], P["mavi"]))
    return s


def V09():  # eşleştirme: üstte doktor, çiftçi, itfaiyeci; altta ambulans, yangın söndürücü, traktör (karışık)
    L, Hh = 500, 330
    c = lambda ic: [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01)] + ic
    return izgara([c([kisi("doktor_on_duz", 250, 320, 300)]), c([kisi("ciftci_on_duz", 250, 320, 300)]), c([kisi("itfaiye_on_duz", 250, 320, 300)]),
                   c([esya("traktor", 250, 290, 180)]), c([esya("ambulans", 250, 290, 170)]), c([esya("yangin_sondurucu", 250, 300, 220)])], 3, L, Hh, bant=70)


def V10():  # bilgi görseli: kurbağanın yaşam döngüsü
    return S(None, parca("kurbaga_dongu", 800, 450, genislik=1500, capa="merkez"))


def V11():  # 5 günlük hava durumu şeridi: güneş, bulut, yağmur, kar, güneş
    s = Sahne(W, 420)
    ikon = [lambda x, y: circle(x, y, 70, P["sari"], sw=3), lambda x, y: esya("bulut", x, y, 120, capa="merkez"),
            lambda x, y: esya("yagmur_bulutu", x, y, 150, capa="merkez"), lambda x, y: esya("kar_tanesi", x, y, 140, capa="merkez"),
            lambda x, y: circle(x, y, 70, P["sari"], sw=3)]
    for i, fn in enumerate(ikon):
        x = 40 + i * 310
        s.ekle(rect(x, 40, 280, 240, P["beyaz"], rx=14, sw=3), fn(x + 140, 160), rect(x, 300, 280, 80, P["acik_gri"], rx=10, sw=2.5)); s.etiket_bandi(x, 300, 280, 80)
    return s


def V12():  # markette nine meyve alıyor; satıcı tartıyor
    return S("ap_market", K("nine_yan_duz", 600, False, 530), E("meyve_sepeti", 700, ZY - 120, 100), K("esnaf_yan_gosteren", 1000, True, 560),
             E("esit_kollu_terazi", 1250, ZY - 360, 170))


def V13():  # bayrak asma: şehirde dede ve Ayşe bayrak direğinin yanında
    return S("ap_sehir", bayrak_direk(950, ZY, 620, 240), K("dede_yan_duz", 600, False, 560), K("ayse_yan_yukari", 780))


def V14():  # laboratuvarda bilim insanı ve Ayşe mikroskopla bakıyor
    return S("ap_lab", K("bilimci_yan_gosteren", 1100, True, 560), K("ayse_yan_egilmis", 640), E("mikroskop", 820, 625, 150))


def V15():  # kütüphane binası önünde sıra olmuş çocuklar
    return S(None, rect(0, 0, W, ZY, "#EAF4FB", sw=0.01), zemin_seridi(W, ZY, 40, P["yer_gri"]), E("kutuphane_bina", 520, ZY, 560),
             K("ece_yan_duz", 900), K("kerem_yan_duz", 1060), K("ayse_yan_duz", 1220), K("yusuf_yan_duz", 1380))


PLAN = [
    ("V01", "olay dizisi KARIŞIK (4 panel)", "Toplanma alanında sayım / alarm / sırayla yürüyüş / alana varış (doğru 2-3-4-1)", "K7 sıralama, K11", "Mekân ve ikonlar", "4 panel bandı", V01),
    ("V02", "sahne + düşünce (çıkarım)", "Yusuf kumbarasının yanında, düşüncesinde bisiklet", "BG çıkarım (amaç), US", "Kumbara+bisiklet", "yok", V02),
    ("V03", "seçenek ızgarası (sınıflandırma)", "Köpek, ağaç, kalem, balık, koli, serçe", "K6 canlı/cansız gruplama, K4", "Canlılık", "6 alt bant", V03),
    ("V04", "karşılaştırma (2 panel)", "Köy evi, nine, tavuk / apartman, anne, otobüs", "K7 benzer-farklı, K5", "Yaşam alanı", "2 panel bandı", V04),
    ("V05", "sahne", "Dağda dede ceylanı gösteriyor, Ayşe bakıyor", "K2, K9", "Ceylan", "yok", V05),
    ("V06", "sahne (çıkarım)", "Yerde beslenme çantası, Kerem eğilmiş, Ece uzaklaşıyor", "BG çıkarım (çanta kimin), T3k", "Çanta, Ece'nin yönü", "yok", V06),
    ("V07", "seçenek ızgarası (duygu)", "Korkmuş, uykulu, şaşkın, mutlu", "K2 kahramanın duygusu", "Yüz ifadesi", "4 alt bant", V07),
    ("V08", "kroki (kuşbakışı)", "Çadırdan göle iki yol: kırmızı (ağaçlar), mavi (köprü)", "K12 yol bulma, K2", "Yolların geçtiği yerler", "yok", V08),
    ("V09", "eşleştirme ızgarası (3+3)", "Doktor, çiftçi, itfaiyeci / traktör, ambulans, söndürücü", "K6 eşleştirme", "Karışık sıra", "6 alt bant", V09),
    ("V10", "bilgi görseli", "Kurbağanın yaşam döngüsü", "K7 sıralama, K2", "Döngü aşamaları", "yok", V10),
    ("V11", "çizelge (hava durumu)", "5 gün: güneş, bulut, yağmur, kar, güneş", "GR, K4, K5", "Simgeler", "5 alt bant", V11),
    ("V12", "sahne", "Markette nine meyve alıyor, satıcı tartıyor", "K2, BG", "Terazi, sepet", "yok", V12),
    ("V13", "sahne", "Şehirde dede ve Ayşe dalgalanan bayrağa bakıyor", "K2, BG (Atatürk ve Kahramanlarımız)", "Bayrak", "yok", V13),
    ("V14", "sahne", "Laboratuvarda bilim insanı ve mikroskoba bakan Ayşe", "K2, K9", "Mikroskop", "yok", V14),
    ("V15", "sahne", "Kütüphane binası önünde sırada 4 çocuk", "K2 sıra (kaçıncı), K4", "Sıradaki yer", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Dinledikleri/izledikleri ile ilgili anlam oluşturabilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
