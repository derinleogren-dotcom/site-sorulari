"""T.4.3.16 Okuduğu metnin konusunu belirler · 4. sınıf (2019 programı). Her görsel bir metnin konusunu açıkça gösterir."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.4.3.16"


def V01():  # ağaç dikme: Kerem ve dede parkta fidan (küçük çınar) dikiyor
    return S("ap_park", E("cinar", 820, ZY, 230), K("kerem_yan_egilmis", 640), K("dede_yan_duz", 1060, True, 560))


def V02():  # deprem çantası hazırlayan aile
    return S("ap_salon", masa(800, ZY, 520, 230), E("deprem_cantasi", 800, ZY - 236, 170), E("su_matarasi", 660, ZY - 236, 90), E("pil", 950, ZY - 236, 50),
             K("anne_yan_duz", 450, False, 560), K("ece_yan_duz", 600), K("baba_yan_duz", 1170, True, 560))


def V03():  # trafik güvenliği: yaya geçidinde baba ve Yusuf, trafik ışığı
    return S("ap_sokak", E("trafik_isigi", 1250, ZY, 420), K("baba_yan_yuruyen" if False else "baba_yan_duz", 700, False, 560), K("yusuf_yan_yuruyen", 860))


def V04():  # sağlıklı beslenme: mutfakta masada salata, meyve sepeti, süt; kenarda abur cubur üstü çarpı
    return S("ap_mutfak", masa(760, ZY, 560, 230), E("salata", 640, ZY - 236, 100), E("meyve_sepeti", 790, ZY - 236, 120), E("sut", 930, ZY - 236, 110),
             K("kerem_yan_oturan", 410), E("abur_cubur", 1300, ZY, 150), carpi(1300, ZY - 200, 60))


def V05():  # uzay yolculuğu: uzay arka planı, roket, astronot
    return S("ap_uzay", E("roket", 520, ZY, 560), K("astronot_yan_gosteren", 1000, True, 560), E("saturn", 1300, 200, 160, capa="merkez"))


def V06():  # hasat: tarlada traktör ve çiftçi
    return S("ap_tarla", E("traktor", 520, ZY, 330), K("ciftci_yan_duz", 1050, True, 560))


def V07():  # tasarruf: Ayşe kumbarasına para atıyor
    return S("ap_salon", masa(760, ZY, 420, 230), E("kumbara", 800, ZY - 236, 140), E("bozuk_para", 690, ZY - 236, 40), K("ayse_yan_oturan", 560))


def V08():  # hayvan sevgisi: Ece sokak kedisine su veriyor
    kap = ellipse(760, ZY - 10, 60, 18, P["mavi"], sw=3)
    return S("ap_park", kap, E("kedi", 900, ZY, 150, True), K("ece_yan_egilmis", 600))


def V09():  # bayram ziyareti: nine ve dede, şeker, çocuklar
    return S("ap_salon", masa(800, ZY, 360, 230), E("bayram_sekeri", 800, ZY - 236, 90), K("nine_yan_oturan", 520, False, 560), K("dede_yan_oturan", 1080, True, 560),
             K("kerem_on_duz", 1320), K("ece_on_duz", 1460))


def V10():  # kişisel temizlik: diş fırçası, sabun, havlu, diş
    return nesneler(["dis_fircasi", "sabun", "havlu", "dis"], 4, (380, 360), boylar=[220, 150, 220, 180])


def V11():  # okuma alışkanlığı: Yusuf salonda kitap okuyor, yanında kitap yığını
    return S("ap_salon", masa(740, ZY, 360, 230), K("yusuf_yan_oturan", 680), E("kitap_acik", 850, ZY - 236, 50), E("kitap_yigini", 1150, ZY, 160))


def V12():  # spor: spor sahasında futbol oynayan çocuklar
    return S("ap_okul_bahce", K("kerem_yan_yuruyen", 520), E("futbol_topu", 760, ZY, 70), K("yusuf_yan_yuruyen", 980, True))


def V13():  # tarih gezisi: Birinci Meclis binası önünde öğretmen ve öğrenciler
    return S("ap_sehir", E("eski_meclis", 600, ZY - 30, 420), K("ogrt_k_yan_gosteren", 1050, True, 560), K("ayse_yan_duz", 1250, True), K("kerem_yan_duz", 1400, True))


def V14():  # bilim: laboratuvarda mikroskopla bakan Ayşe, bilim insanı
    return S("ap_lab", masa(760, ZY, 460, 230), E("mikroskop", 760, ZY - 236, 170), K("ayse_yan_egilmis", 560), K("bilimci_yan_gosteren", 1080, True, 560))


def V15():  # kütüphane haftası: çocuklar raflardan kitap seçiyor
    return S("ap_kutuphane", K("ece_yan_yukari", 420), K("kerem_on_duz", 760), E("kitap_acik", 760, ZY - 230, 60, capa="merkez"), K("ayse_yan_duz", 1100, True))


PLAN = [
    ("V01", "sahne", "Parkta fidan diken Kerem ve dede", "K2 konu", "Fidan, eğilen çocuk", "yok", V01),
    ("V02", "sahne", "Deprem çantası hazırlayan aile", "K2 konu, BG (afet)", "Çanta, matara, pil", "yok", V02),
    ("V03", "sahne", "Yaya geçidinde baba ve Yusuf, trafik ışığı", "K2 konu", "Geçit ve ışık", "yok", V03),
    ("V04", "sahne", "Sağlıklı sofra; abur cubur çarpılı", "K2 konu, K5", "Yiyecekler, çarpı", "yok", V04),
    ("V05", "sahne", "Uzay, roket, astronot", "K2 konu", "Uzay ögeleri", "yok", V05),
    ("V06", "sahne", "Tarlada traktör ve çiftçi", "K2 konu", "Tarla, traktör", "yok", V06),
    ("V07", "sahne", "Kumbaraya para atan Ayşe", "K2 konu (tasarruf)", "Kumbara", "yok", V07),
    ("V08", "sahne", "Sokak kedisine su veren Ece", "K2 konu (hayvan sevgisi)", "Su kabı, kedi", "yok", V08),
    ("V09", "sahne", "Bayram ziyareti", "K2 konu, BG (kültür)", "Şeker, büyükler", "yok", V09),
    ("V10", "seçenek ızgarası", "Diş fırçası, sabun, havlu, diş", "K6 ortak konu", "Nesneler", "4 alt bant", V10),
    ("V11", "sahne", "Salonda kitap okuyan Yusuf", "K2 konu", "Kitaplar", "yok", V11),
    ("V12", "sahne", "Okul bahçesinde futbol", "K2 konu", "Top", "yok", V12),
    ("V13", "sahne", "Birinci Meclis önünde gezi", "K2 konu, BG (Cumhuriyet)", "Bina", "yok", V13),
    ("V14", "sahne", "Laboratuvarda mikroskop", "K2 konu", "Mikroskop", "yok", V14),
    ("V15", "sahne", "Kütüphanede kitap seçen çocuklar", "K2 konu", "Raflar", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Okuduğu metnin konusunu belirler", "4. sınıf Türkçe (2019 programı), 1. dönem. Hedef görselli oran %50.", sys.argv)
