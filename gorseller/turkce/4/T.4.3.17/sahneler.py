"""T.4.3.17 Metnin ana fikri/ana duygusunu belirler · 4. sınıf (2019). Görseller bir değeri ya da duyguyu açıkça taşır. (masa x = sol kenar)"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.4.3.17"


def V01():  # yardımlaşma: Kerem ninenin alışveriş sepetini taşıyor
    return S("ap_sokak", K("nine_yan_duz", 900, True, 560), K("kerem_yan_duz", 700), E("alisveris_sepeti", 790, ZY - 170, 120, capa="merkez"))


def V02():  # paylaşma: okul bahçesinde Ece sandviçini Ayşe ile paylaşıyor
    return S("ap_okul_bahce", K("ece_yan_duz", 680), E("sandvic", 800, ZY - 215, 70, capa="merkez"), K("ayse_yan_duz", 920, True), E("beslenme_cantasi", 520, ZY, 110))


def V03():  # dürüstlük: Yusuf bulduğu para kesesini/parayı öğretmene uzatıyor
    return S("ap_okul_bahce", K("yusuf_yan_duz", 650), E("bozuk_para", 760, ZY - 200, 45, capa="merkez"), K("ogrt_e_yan_duz", 900, True, 560))


def V04():  # saygı: kütüphanede sessizce okuyan çocuklar
    return S("ap_kutuphane", masa(480, ZY, 640, 230), K("ece_yan_oturan", 400), K("kerem_yan_oturan", 1210, True), E("kitap_acik", 600, ZY - 236, 50), E("kitap_acik", 1000, ZY - 236, 50))


def V05():  # sorumluluk: Ayşe evcil köpeğinin mamasını veriyor
    kap = ellipse(820, ZY - 12, 70, 20, P["kirmizi"], sw=3)
    return S("ap_salon", kap, E("kopek", 1000, ZY, 200, True), K("ayse_yan_egilmis", 640))


def V06():  # azim (3 panel): Kerem bisikletle düşmüş / tekrar deniyor (dede tutuyor) / tek başına sürüyor (bisiklet ile yanında yürüyor)
    a = [parka("ap_park"), esya("bisiklet", 450, PZ, 200), pk("kerem_yan_egilmis", 260)]
    b = [parka("ap_park"), esya("bisiklet", 380, PZ, 200), pk("kerem_yan_duz", 330), pk("dede_yan_gosteren", 600, True, 520)]
    c = [parka("ap_park"), esya("bisiklet", 400, PZ, 200), pk("kerem_yan_yuruyen", 280), esya("gunes_disk", 680, 90, 90, capa="merkez")]
    return dizi(a, b, c)


def V07():  # vatan sevgisi: bayrak töreni; çocuklar arkadan, bayrağa bakıyor
    return S("ap_okul_bahce", bayrak_direk(800, ZY, 640), K("ece_arka", 520), K("kerem_arka", 650), K("ayse_arka", 950), K("yusuf_arka", 1080))


def V08():  # işbirliği: çocuklar birlikte lego kule yapıyor
    return S("ap_salon", E("lego", 800, ZY, 220), K("yusuf_yan_egilmis", 620), K("ece_yan_egilmis", 990, True))


def V09():  # hüzün: yağmurlu günde pencereden bakan Yusuf; top köşede
    return S("ap_salon", rect(0, 0, W, H, "#5B6B80", sw=0.01, extra='opacity="0.25"'), E("yagmur_bulutu", 800, 230, 110, capa="merkez"),
             K("yusuf_arka", 800), E("futbol_topu", 1200, ZY, 70))


def V10():  # sevinç: doğum günü; kek, balonlar, hediye
    return S("ap_salon", masa(560, ZY, 480, 230), E("kek", 800, ZY - 236, 120), E("hediye_kutusu", 650, ZY - 236, 90), E("balonlar", 1250, ZY - 250, 320),
             K("ece_on_duz", 420), K("kerem_on_duz", 1130), E("konfeti", 800, 200, 300, capa="merkez"))


def V11():  # özlem: Ece masada kart yazıyor; düşüncesinde köydeki dedesi
    return S("ap_salon", masa(560, ZY, 420, 230), K("ece_yan_oturan", 470), zarf(680, ZY - 282, 110, 46),
             dusunce(780, 60, 560, 360, 560, 440, kirp("dk", 830, 100, 460, 280, parca("ap_koy", 1060, 380, yukseklik=280) + kisi("dede_on_duz", 1060, 370, 230))))


def V12():  # merhamet: Kerem yağmurda ıslanan yavru kediyi şemsiyesiz, montunun altına alıyor -> kediyi kucağında taşıyor
    return S("ap_park", rect(0, 0, W, H, "#5B6B80", sw=0.01, extra='opacity="0.2"'), K("kerem_yan_duz", 760), E("kedi_yavru", 835, ZY - 175, 75), E("yagmur_bulutu", 1200, 150, 140, capa="merkez"))


def V13():  # aile: akşam yemeği sofrası
    return S("ap_mutfak", masa(560, ZY, 480, 230), E("sebze_tabak", 700, ZY - 236, 60), E("ekmek", 820, ZY - 236, 50), E("salata", 930, ZY - 236, 60), K("anne_yan_oturan", 470, False, 560), K("baba_yan_oturan", 1130, True, 560), K("ayse_on_duz", 1350))


def V14():  # korku: gece ormanda kurt; saklanan ceylan
    return S("ap_orman", rect(0, 0, W, H, "#14213D", sw=0.01, extra='opacity="0.5"'), esya("ay_dolunay", 1350, 130, 100, capa="merkez"),
             E("kurt", 1050, ZY, 230, True), E("ceylan", 420, ZY, 230))


def V15():  # duygu ızgarası: 6 yüz (mutlu, üzgün, şaşkın, kızgın, korkmuş, uykulu)
    return yuzler(["mutlu", "uzgun", "saskin", "kizgin", "korkmus", "uykulu"])


PLAN = [
    ("V01", "sahne", "Ninenin sepetini taşıyan Kerem", "K2 ana fikir (yardımlaşma)", "Sepet", "yok", V01),
    ("V02", "sahne", "Sandviçini paylaşan Ece", "K2 ana fikir (paylaşma)", "Sandviç", "yok", V02),
    ("V03", "sahne", "Bulduğu parayı öğretmene veren Yusuf", "K2 ana fikir (dürüstlük)", "Para", "yok", V03),
    ("V04", "sahne", "Kütüphanede sessizce okuyan çocuklar", "K2 saygı/kural", "Kitaplar", "yok", V04),
    ("V05", "sahne", "Köpeğini besleyen Ayşe", "K2 sorumluluk", "Mama kabı", "yok", V05),
    ("V06", "olay dizisi (3 panel)", "Düşme → dedeyle deneme → tek başına başarı", "K7, K2 azim", "Kerem'in durumu", "3 panel bandı", V06),
    ("V07", "sahne", "Bayrak töreni, arkadan çocuklar", "K2 vatan sevgisi", "Bayrak", "yok", V07),
    ("V08", "sahne", "Birlikte lego kule yapan çocuklar", "K2 işbirliği", "Kule", "yok", V08),
    ("V09", "sahne (duygu)", "Yağmurlu günde pencereye bakan Yusuf", "K2 ana duygu (hüzün)", "Yağmur, top", "yok", V09),
    ("V10", "sahne (duygu)", "Doğum günü kutlaması", "K2 ana duygu (sevinç)", "Kek, balon", "yok", V10),
    ("V11", "sahne (duygu)", "Mektup yazan Ece, düşüncede köydeki dede", "K2 ana duygu (özlem)", "Düşünce balonu", "yok", V11),
    ("V12", "sahne", "Yağmurda yavru kediyi taşıyan Kerem", "K2 merhamet", "Kedi", "yok", V12),
    ("V13", "sahne", "Aile sofrası", "K2 aile sevgisi", "Sofra", "yok", V13),
    ("V14", "sahne (duygu)", "Gece ormanda kurt ve ceylan", "K2 ana duygu (korku)", "Gece, kurt", "yok", V14),
    ("V15", "seçenek ızgarası (duygu)", "Mutlu, üzgün, şaşkın, kızgın, korkmuş, uykulu", "K6 duygu adı", "Yüz", "6 alt bant", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Metnin ana fikri/ana duygusunu belirler", "4. sınıf Türkçe (2019 programı), 1. dönem. Hedef görselli oran %50.", sys.argv)
