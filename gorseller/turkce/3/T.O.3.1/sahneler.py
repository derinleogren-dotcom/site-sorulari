"""T.O.3.1 Okuma sürecini yönetebilme · 3. sınıf (amaç ve kaynak seçimi, sözlük/ansiklopedi, içindekiler, okuma stratejisi, ortam, okuma planı)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *
from vektorkit.nesne import ansiklopedi

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.O.3.1"


def V01():  # bilgi kaynakları: ansiklopedi, sözlük (kalın kitap), e-kitap, gazete, harita, tablet
    return nesneler([lambda L, Hh: ansiklopedi(L / 2 - 90, 40, 180, 260), lambda L, Hh: kitap_kapagi(L / 2 - 80, 30, 160, 260, P["kirmizi"], None),
                     "e_kitap", "gazete", "harita_rulo", lambda L, Hh: ekran(L / 2 - 90, 40, 180, 270, ("dunya", 1))], 3, boylar=[0, 0, 220, 220, 200, 0])


def V02():  # kütüphanede Ayşe tabletten katalog tarıyor, görevli öğretmen rafı gösteriyor
    return S("ap_kutuphane", K("ayse_yan_duz", 560), tablet(600, 560, 110, 80), K("ogrt_k_yan_gosteren", 900, True, 560))


def V03():  # içindekiler sayfası şeması: başlık bandı, 6 satır, her satırın sonunda boş sayfa kutusu
    s = Sahne(W, 900); x, y, w, h = 420, 30, 760, 840
    s.ekle(rect(x, y, w, h, P["beyaz"], rx=8, sw=3), rect(x + 230, y + 50, 300, 50, P["koyu_gri"], rx=10, sw=0.01))
    for i in range(6):
        yy = y + 170 + i * 105
        s.ekle(rect(x + 60, yy, 380 - (i % 3) * 60, 22, P["gri"], rx=10, sw=0.01))
        s.ekle(line(x + 460 - (i % 3) * 60, yy + 16, x + 590, yy + 16, sw=3, extra='stroke-dasharray="4 10"'))
        s.ekle(rect(x + 610, yy - 14, 90, 50, "#FFF4D6", rx=8, sw=2.5)); s.etiket_bandi(x + 610, yy - 14, 90, 50)
    return s


def V04():  # Kerem masada ansiklopediye büyüteçle bakıyor
    return S("ap_kutuphane", masa(560, ZY, 460, 230), ansiklopedi(720, ZY - 330, 90, 100), E("buyutec", 900, ZY - 238, 90), K("kerem_yan_oturan", 470))


def V05():  # okuma stratejisi (4 panel): kapağa bakma / sayfalara göz gezdirme / dikkatle okuma / arkadaşa özetleme
    a = pzemin("#EAF4FB") + [pk("yusuf_yan_duz", 250), kitap_kapagi(330, 230, 120, 160, P["mavi"], ("dunya_kure", 1))]
    b = pzemin("#EAF4FB") + [pk("yusuf_yan_oturan", 300), esya("kitap_acik", 390, PZ - 220, 60, capa="merkez"), dusunce(450, 60, 250, 160, 380, 210, esya("buyutec", 575, 140, 90, capa="merkez"))]
    c = pzemin("#EAF4FB") + [masa(320, PZ, 330, 170), pk("yusuf_yan_oturan", 250), esya("kitap_acik", 450, PZ - 178, 45)]
    d = [parka("ap_okul_bahce"), pk("yusuf_on_gosteren", 260), pk("kerem_yan_duz", 540, True)]
    return paneller([a, b, c, d], LW, LH)


def V06():  # sesli okuma (sahnede Ece, dinleyenler) / sessiz okuma (kütüphanede Ece) — 2 panel
    a = [parka("ap_sahne"), pk("ece_on_duz", 400, False, 280), esya("kitap_acik", 440, 380, 40, capa="merkez")] + [kisi(n + "_arka", 180 + i * 220, 700, 300) for i, n in enumerate(["kerem", "ayse", "yusuf"])]
    b = [parka("ap_kutuphane"), pk("ece_yan_oturan", 380), esya("kitap_acik", 460, PZ - 230, 45, capa="merkez")]
    return dizi(a, b)


def V07():  # tahmin: dünya ve roket kapaklı kitap; Ayşe düşünüyor (boş balon)
    return S("ap_sinif", K("ayse_yan_duz", 520), kitap_kapagi(600, 540, 160, 210, P["lacivert"], esya("dunya", 680, 650, 70, capa="merkez") + esya("roket", 720, 620, 70, capa="merkez")),
             dusunce(860, 110, 420, 260, 580, 440))


def V08():  # okuma ortamları (3): otobüs durağı kalabalığı, park bankı, sessiz oda
    a = [parka("ap_sokak"), esya("otobus", 560, 470, 200), pk("kerem_yan_duz", 250, False, 400)]
    b = [parka("ap_park"), pk("kerem_yan_oturan", 330, False, 400)]
    c = [parka("ap_salon"), pk("kerem_yan_oturan", 400, False, 400)]
    return dizi(a, b, c)


def V09():  # okuma takvimi: 4 çocuk × 5 gün, tik/çarpı
    T = {(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 0), (1, 2), (1, 4), (2, 1), (2, 2), (2, 3), (3, 0), (3, 4)}
    dolu = {(r, c): ((lambda x, y: tik(x, y, 40)) if (r, c) in T else (lambda x, y: carpi(x, y, 32))) for r in range(4) for c in range(5)}
    s = Sahne(W, 800)
    s.ekle(ikon_tablo(200, 40, [None] * 5, ["ece_on_duz", "kerem_on_duz", "ayse_on_duz", "yusuf_on_duz"], hucre=(200, 140), dolu=dolu))
    return s


def V10():  # şekil grafiği: gün gün okunan sayfa (her kitap simgesi eşit sayfa): 3, 5, 2, 4, 6
    s = Sahne(W, 800); s.ekle(rect(120, 40, 1360, 720, P["beyaz"], rx=12, sw=3))
    for i, n in enumerate([3, 5, 2, 4, 6]):
        x = 260 + i * 250
        s.ekle(rect(x - 90, 660, 180, 70, P["acik_gri"], rx=10, sw=2.5)); s.etiket_bandi(x - 90, 660, 180, 70)
        for k in range(n): s.ekle(esya("kitap_acik", x, 610 - k * 95, 70, capa="merkez"))
    return s


def V11():  # Bilgi Hazinemiz: 4 kapak (küre, mikroskop, güneş sistemi, eski kitap)
    def kap(ad, renk): return lambda L, Hh: kitap_kapagi(L / 2 - 120, 20, 240, 330, renk, (ad, 1))
    return nesneler([kap("kure", P["mavi"]), kap("mikroskop", P["yesil"]), kap("gunes_sistemi_mini", P["lacivert"]), kap("eski_kitap", P["kahve"])], 4, (380, 370))


def V12():  # kitap kalınlıkları: ince, orta, kalın (üstten değil yandan yığın)
    s = Sahne(W, 600); s.ekle(zemin_seridi(W, 480, 40, P["ahsap"]))
    for i, (t, r) in enumerate([(30, P["kirmizi"]), (80, P["mavi"]), (170, P["yesil"])]):
        x = 300 + i * 450
        s.ekle(rect(x - 140, 480 - t, 280, t, r, rx=6, sw=3), rect(x - 130, 480 - t + 6, 260, t - 12, P["beyaz"], rx=4, sw=0.01, extra='opacity="0.5"'))
        s.etiket_bandi(x - 140, 510, 280, 70)
    return s


def V13():  # kütüphane binası önünde dede ve Ayşe; Ayşe'nin elinde üyelik kartı
    return S(None, rect(0, 0, W, ZY, "#EAF4FB", sw=0.01), zemin_seridi(W, ZY, 40, P["yer_gri"]), E("kutuphane_bina", 520, ZY, 560),
             K("dede_yan_duz", 1000, False, 560), K("ayse_yan_duz", 1200, True), kart(1080, 610, 90, 60, P["mavi"], None, 1))


def V14():  # dijital okuma: Kerem tablette okuyor, masada kum saati (süre)
    return S("ap_salon", masa(560, ZY, 420, 220), E("kum_saati", 900, ZY - 228, 130), tablet(640, ZY - 300, 150, 90), K("kerem_yan_oturan", 470))


def V15():  # Yusuf ninesine kitap okuyor (salon)
    return S("ap_salon", K("nine_yan_oturan", 1050, True, 530), K("yusuf_yan_oturan", 700), E("kitap_acik", 790, ZY - 228, 50, capa="merkez"))


PLAN = [
    ("V01", "seçenek ızgarası", "Ansiklopedi, sözlük, e-kitap, gazete, harita, tablet", "K6 amaç-kaynak, T3k", "Kaynak türü", "6 alt bant", V01),
    ("V02", "sahne", "Ayşe kütüphanede tabletten arıyor, görevli rafı gösteriyor", "K2, BG", "Tablet, işaret", "yok", V02),
    ("V03", "belge şeması (içindekiler)", "Başlık, 6 satır, sonda boş sayfa kutuları", "K2 içindekiler okuma, K8", "Satır-kutu", "6 kutu", V03),
    ("V04", "sahne", "Kerem ansiklopediye büyüteçle bakıyor", "K2 kaynak kullanımı", "Ansiklopedi", "yok", V04),
    ("V05", "olay dizisi (4 panel)", "Kapağa bakma → göz gezdirme → okuma → özetleme", "K7 strateji sırası, K8", "Panel sırası", "4 panel bandı", V05),
    ("V06", "karşılaştırma (2 panel)", "Sahnede sesli okuma / kütüphanede sessiz okuma", "K7, K6", "Ortam, dinleyici", "2 panel bandı", V06),
    ("V07", "sahne + düşünce", "Dünya ve roket kapaklı kitap; Ayşe düşünüyor", "BG tahmin, US", "Kapak", "düşünce + kapak bandı", V07),
    ("V08", "karşılaştırma (3 panel)", "Kerem durakta / parkta / odada", "T3k en uygun ortam", "Ortam", "3 panel bandı", V08),
    ("V09", "tablo (tik/çarpı)", "4 çocuk × 5 gün okuma takvimi", "K5, K4 sayma, GR", "Tik sayıları", "sütun başlıkları boş", V09),
    ("V10", "grafik (şekil)", "5 gün: 3, 5, 2, 4, 6 kitap simgesi", "GR, K4, K7", "Simge sayısı", "5 alt bant", V10),
    ("V11", "seçenek ızgarası (kapak)", "Küre, mikroskop, güneş sistemi, eski kitap", "K6 amaç-kitap", "Kapak resmi", "kapak bantları + 4 alt bant", V11),
    ("V12", "karşılaştırma (kitap kalınlığı)", "İnce, orta, kalın kitap", "K7 süre tahmini, T3k", "Kalınlık", "3 alt bant", V12),
    ("V13", "sahne", "Kütüphane binası önünde dede ve kartlı Ayşe", "K2, BG", "Üyelik kartı", "yok", V13),
    ("V14", "sahne", "Kerem tablette okuyor, masada kum saati", "K2, K13 ekran süresi", "Kum saati", "yok", V14),
    ("V15", "sahne", "Yusuf ninesine kitap okuyor", "K2, BG değer", "Okuyan Yusuf", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Okuma sürecini yönetebilme", "3. sınıf Türkçe, 1. dönem (Bilgi Hazinemiz ağırlıklı). Hedef görselli oran %55.", sys.argv)
