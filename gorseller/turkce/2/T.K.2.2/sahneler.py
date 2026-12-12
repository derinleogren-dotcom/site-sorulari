"""T.K.2.2 Konuşmalarında içerik oluşturabilme · 2. sınıf (olay anlatma, betimleme, tanıtma, sıralı anlatım, hayal)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.K.2.2"


def kar_yagisi(w, h, n=26):
    return "\n".join(esya("kar_tanesi", 40 + (i * 157) % (w - 80), 30 + (i * 97) % (h - 300), 36, capa="merkez") for i in range(n))


def V01():  # ekmeğin serüveni (4 panel): buğday tarlası, un fabrikası, fırın küreği ve ekmek, sofrada ekmek
    a = [rect(-5, -5, 810, 630, "#FFF6E5", sw=0.01), esya("bugday_tarla", 400, 560, 420)]
    b = [rect(-5, -5, 810, 630, "#EAF4FB", sw=0.01), esya("un_fabrikasi", 400, 560, 420)]
    c = [rect(-5, -5, 810, 630, "#FDF1E6", sw=0.01), esya("firin_kurek", 400, 560, 460)]
    d = [rect(-5, -5, 810, 630, "#FFF6E5", sw=0.01), esya("yemek_sofrasi", 400, 560, 380)]
    return paneller([a, b, c, d], LW, LH)


def V02():  # betimleme: büyük kedi resmi
    return S(None, rect(300, 60, 1000, 780, "#FDF6EC", rx=30, sw=3), E("kedi", 800, 800, 680))


def V03():  # Ayşe'nin odası: kitaplık, gitar, top; Ayşe önde
    return S(None, rect(0, 0, W, ZY, "#F6EEF7", sw=0.01), zemin_seridi(W, ZY, 40, P["ahsap"]),
             E("kitaplik", 360, ZY, 520), E("gitar", 1250, ZY, 300), E("futbol_topu", 1050, ZY, 80), K("ayse_on_duz", 780))


def V04():  # hikâye kurmak için 6 resim
    return nesneler(["kedi", "ucurtma", "cinar", "yagmur_bulutu", "sut", "hediye_kutusu"], 3, boylar=[230, 260, 280, 200, 220, 200])


def V05():  # yaz: sahilde baba ve Kerem top oynuyor
    return S("ap_sahil", K("baba_yan_duz", 450, False, 560), K("kerem_yan_duz", 1150, True), E("top_oyuncak", 820, ZY - 200, 80, capa="merkez"))


def V06():  # kış: karlı sokakta Yusuf ve annesi
    return S("ap_sokak", rect(0, 0, W, H, "#FFFFFF", sw=0.01, extra='opacity="0.35"'), kar_yagisi(W, H),
             K("anne_yan_duz", 900, False, 540), K("yusuf_yan_yuruyen", 700))


def V07():  # KARIŞIK dizi: Ece köpeğine kavuşuyor / Ece yalnız ve üzgün / Ece panoya ilan asıyor -> doğru 2-3-1
    a = [parka("ap_park"), pk("ece_yan_egilmis", 300), esya("kopek", 500, PZ + 2, 150, True)]
    b = [parka("ap_park"), pk("ece_yan_duz", 330), dusunce(450, 40, 230, 170, 360, 240, yuz(565, 125, 65, "uzgun"))]
    c = pzemin("#EAF4FB") + [mantar_pano(380, 120, 300, 230), kagit(450, 150, 160, 180, 4, baslik=True), pk("ece_yan_yukari", 250)]
    return dizi(a, b, c)


def V08():  # karşılaştırma: köy ve şehir
    return kare_izgara([[parca("ap_koy", 400, 450, yukseklik=450)], [parca("ap_sehir", 400, 450, yukseklik=450)]], 2)


def V09():  # salata yapımı (3 panel): sebze tabağı / salata kasesi / sofrada salata ve ekmek
    a = pzemin("#F2F8EC", P["ahsap"]) + [esya("sebze_tabak", 400, PZ, 260)]
    b = pzemin("#F2F8EC", P["ahsap"]) + [esya("salata", 400, PZ, 220)]
    c = pzemin("#F2F8EC", P["ahsap"]) + [masa(150, PZ, 500, 200), esya("salata", 330, PZ - 208, 110), esya("ekmek", 500, PZ - 208, 70)]
    return dizi(a, b, c)


def V10():  # meslek tanıtma: itfaiye binası önünde itfaiyeci, yangın söndürücü
    return S(None, rect(0, 0, W, ZY, "#EAF4FB", sw=0.01), zemin_seridi(W, ZY, 40, P["yer_gri"]),
             E("itfaiye_bina", 520, ZY, 560), K("itfaiye_yan_gosteren", 1100, True, 560), E("yangin_sondurucu", 1330, ZY, 160))


def V11():  # bayram ziyareti: salonda dede ve nine oturuyor; Kerem ve Ece, bayram şekeri, çay takımı
    return S("ap_salon", K("dede_yan_oturan", 420, False, 560), K("nine_yan_oturan", 620, False, 530),
             masa(780, ZY, 260, 180), E("bayram_sekeri", 860, ZY - 188, 70), E("cay_takimi", 980, ZY - 188, 80),
             K("kerem_yan_duz", 1200, True), K("ece_yan_duz", 1380, True))


def V12():  # doğa gezisi: dağda dede gösteriyor, Ayşe bakıyor; gökte leylekler; yerde dürbün
    return S("ap_dag", K("dede_yan_gosteren", 520, False, 560), K("ayse_yan_yukari", 760),
             E("leylek", 1150, 220, 120, capa="merkez", ayna=True), E("leylek", 1350, 300, 100, capa="merkez", ayna=True), E("durbun", 950, ZY, 60))


def V13():  # konuşma konusu seçme: üç kart (ceylan, roket, çini tabak)
    def kt(ad, renk): return lambda L, Hh: kart(30, 20, L - 60, Hh - 40, renk, (ad, 1))
    return nesneler([kt("ceylan", P["turuncu"]), kt("roket", P["mor"]), kt("cini_tabak", P["mavi"])], 3, (500, 420))


def V14():  # hayal: Kerem oturmuş, düşüncesinde roket ve Ay
    return S("ap_salon", K("kerem_yan_oturan", 520),
             dusunce(760, 80, 520, 330, 590, 420, esya("roket", 900, 245, 230, capa="merkez") + esya("ay_dolunay", 1130, 220, 140, capa="merkez")))


def V15():  # tarlada traktör, çiftçi; Yusuf ve dede bakıyor
    return S("ap_tarla", E("traktor", 1100, ZY, 300), K("ciftci_yan_gosteren", 1400, True, 560),
             K("dede_yan_duz", 380, False, 560), K("yusuf_yan_duz", 580))


PLAN = [
    ("V01", "olay dizisi (4 panel)", "Buğday tarlası → un fabrikası → fırın → sofrada ekmek", "K7 sıralı anlatım, K8 eksik halka", "Panel sırası", "4 panel bandı", V01),
    ("V02", "nesne (betimleme)", "Büyük kedi resmi", "US betimleme cümlesi seçme, K9", "Renk, kuyruk, duruş", "yok", V02),
    ("V03", "sahne (tanıtma)", "Ayşe'nin odası: kitaplık, gitar, top", "K2 kendini tanıtma, K9", "Odadaki eşyalar", "yok", V03),
    ("V04", "seçenek ızgarası", "Kedi, uçurtma, ağaç, yağmur bulutu, süt, hediye", "K6 hikâye kurma, K2", "Resim seçimi", "6 alt bant", V04),
    ("V05", "sahne (betimleme)", "Yaz: sahilde baba ve Kerem top oynuyor", "US, K2 mevsim", "Sahil, top", "yok", V05),
    ("V06", "sahne (betimleme)", "Kış: karlı sokakta Yusuf ve annesi", "US, K7 (V05 ile karşılaştırma)", "Kar", "yok", V06),
    ("V07", "olay dizisi KARIŞIK (3 panel)", "Köpeğine kavuşma / üzgün Ece / ilan asma (doğru 2-3-1)", "K7 sıralama, K11", "Köpeğin olup olmaması", "3 panel bandı", V07),
    ("V08", "karşılaştırma (2 panel)", "Köy ve şehir", "K7 benzer/farklı, US", "Ev tipi, kalabalık", "2 alt bant", V08),
    ("V09", "olay dizisi (3 panel)", "Sebze tabağı → salata → sofrada salata", "K7 tarif anlatma, K8", "Panel sırası", "3 panel bandı", V09),
    ("V10", "sahne (tanıtma)", "İtfaiye binası, itfaiyeci, yangın söndürücü", "K2 meslek tanıtma, K9", "Kıyafet, araç", "yok", V10),
    ("V11", "sahne", "Bayram ziyareti: dede, nine, Kerem, Ece; bayram şekeri, çay", "K2, BG değer", "Şeker, ziyaret", "yok", V11),
    ("V12", "sahne", "Dağ gezisi: dede leylekleri gösteriyor, Ayşe bakıyor; yerde dürbün", "K2, US anlatma", "Gökteki leylekler", "yok", V12),
    ("V13", "seçenek ızgarası (kart)", "Ceylan, roket, çini tabak kartları", "T3k konu seçme, K6", "Kart resmi", "kart satırları + 3 alt bant", V13),
    ("V14", "sahne + düşünce", "Kerem düşünüyor: roket ve Ay", "K2 hayal/gerçek, US", "Düşünce balonu", "yok", V14),
    ("V15", "sahne", "Tarlada traktör ve çiftçi; Yusuf ve dede izliyor", "US anlatma, K2", "Traktör, çiftçi", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Konuşmalarında içerik oluşturabilme", "2. sınıf Türkçe, 1. dönem. Hedef görselli oran %60. Resimden anlatma, betimleme, sıralı anlatım.", sys.argv)
