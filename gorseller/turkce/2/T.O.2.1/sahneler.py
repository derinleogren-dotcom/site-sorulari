"""T.O.2.1 Okuma sürecini yönetebilme · 2. sınıf (okuma amacı, materyal ve ortam seçimi, okuma duruşu, okuma öncesi tahmin)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.O.2.1"
KARANLIK = 'opacity="0.55"'


def V01():  # 2 panel okuma mesafesi: kitap masada uygun uzaklıkta / kitap yüze çok yakın
    a = pzemin("#FFF6E5", P["ahsap"]) + [masa(330, PZ, 330, 170), pk("ayse_yan_oturan", 250), esya("kitap_acik", 520, PZ - 178, 40)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [masa(330, PZ, 330, 170), pk("ayse_yan_oturan", 250), esya("kitap_acik", 330, PZ - 330, 70, capa="merkez")]
    return dizi(a, b)


def V02():  # 2 panel ortam: aydınlık oda / karanlık oda (Ece kitap okuyor)
    a = [parka("ap_salon"), pk("ece_yan_oturan", 400), esya("kitap_acik", 480, PZ - 230, 45, capa="merkez")]
    b = [parka("ap_salon"), rect(-5, -5, 810, 630, "#1B2440", sw=0.01, extra=KARANLIK), pk("ece_yan_oturan", 400), esya("kitap_acik", 480, PZ - 230, 45, capa="merkez")]
    return dizi(a, b)


def V03():  # okuma materyalleri: e-kitap, gazete, kitap, mektup, eski kitap, tablet
    return nesneler(["e_kitap", "gazete", "kitap_acik", "mektup", "eski_kitap", lambda L, Hh: ekran(L / 2 - 90, 40, 180, 270, ("kedi", 1))], 3,
                    boylar=[220, 220, 160, 200, 200, 0])


def V04():  # kütüphanede Kerem rafa bakıyor, elinde kitap; öğretmen öneriyor
    return S("ap_kutuphane", K("kerem_yan_yukari", 560), K("ogrt_e_yan_gosteren", 900, True, 560), kitap_kapagi(610, 600, 90, 120, P["yesil"], ("ceylan", 1)))


def V05():  # kitabın serüveni KARIŞIK: e-kitap, kil tablet, eski kitap, papirüs -> doğru 2-4-3-1
    return nesneler(["e_kitap", "kil_tablet", "eski_kitap", "papirus"], 4, (380, 360), boylar=[220, 220, 200, 220])


def V06():  # salonda nine yanındaki Ece'ye kitap okuyor
    return S("ap_salon", K("nine_yan_oturan", 640, False, 530), E("kitap_acik", 800, ZY - 300, 60, capa="merkez"), K("ece_yan_oturan", 1050, True))


def V07():  # okuma öncesi tahmin: Yusuf kurt ve koyun kapağına bakıyor; boş düşünce balonu
    return S("ap_sinif", K("yusuf_yan_duz", 560), kitap_kapagi(640, 560, 150, 200, P["yesil"], esya("koyun", 715, 700, 60, capa="merkez") + esya("kurt", 755, 640, 50, capa="merkez")),
             dusunce(900, 120, 400, 250, 620, 470))


def V08():  # okuma öncesi-sırası-sonrası: kapağa bakma / okuma / defterine resim çizme
    a = pzemin("#EAF4FB") + [pk("kerem_yan_duz", 250), kitap_kapagi(330, 230, 120, 160, P["kirmizi"], ("ucurtma", 1))]
    b = pzemin("#EAF4FB") + [pk("kerem_yan_oturan", 300), esya("kitap_acik", 390, PZ - 220, 45, capa="merkez")]
    c = pzemin("#EAF4FB") + [masa(320, PZ, 330, 170), pk("kerem_yan_oturan", 250), acik_defter_ciz(410, PZ - 200, 150, 30)]
    return dizi(a, b, c)


def acik_defter_ciz(x, y, w, h):
    return "\n".join([rect(x, y, w, h, P["beyaz"], rx=3, sw=2.5), line(x + w / 2, y, x + w / 2, y + h, sw=2), esya("ucurtma", x + w * 0.75, y + h / 2, h * 0.9, capa="merkez")])


def V09():  # sınıf okuma köşesi: kitaplık, halı; Ece ve Ayşe oturmuş okuyor
    return S("ap_sinif", E("kitaplik", 1300, ZY, 420), ellipse(820, ZY - 10, 420, 50, "#E9C9A0", sw=3),
             K("ece_yan_oturan", 640), E("kitap_acik", 720, ZY - 228, 40, capa="merkez"), K("ayse_yan_oturan", 1000, True), E("kitap_acik", 920, ZY - 228, 40, capa="merkez"))


def V10():  # kütüphane kuralları: radyo yasak, yiyecek yasak, kitap yığını bilgi, saat uyarı
    return levhalar([("radyo", "yasak", 0.8), ("sandvic", "yasak", 0.8), ("kitap_yigini", "bilgi", 0.95), ("saat_duvar", "uyari", 0.7)])


def V11():  # okuma çizelgesi: satırlar 4 çocuk, sütunlar basılı kitap / e-kitap; hücrelerde çetele
    s = Sahne(W, 800)
    s.ekle(ikon_tablo(320, 40, ["kitap_acik", "e_kitap"], ["ece_on_duz", "kerem_on_duz", "ayse_on_duz", "yusuf_on_duz"], hucre=(320, 140),
                      cetele={(0, 0): 6, (0, 1): 2, (1, 0): 3, (1, 1): 4, (2, 0): 8, (2, 1): 1, (3, 0): 5, (3, 1): 5}))
    return s


def V12():  # şekil grafiği: her çocuğun okuduğu kitap sayısı kadar kitap simgesi (Ece 4, Kerem 2, Ayşe 5, Yusuf 3)
    s = Sahne(W, 800); s.ekle(rect(260, 40, 1260, 720, P["beyaz"], rx=12, sw=3))
    for i, (ad, n) in enumerate([("ece", 4), ("kerem", 2), ("ayse", 5), ("yusuf", 3)]):
        y = 120 + i * 170
        s.ekle(kisi(ad + "_on_duz", 170, y + 75, 150), line(260, y + 85, 1520, y + 85, sw=1.5, color=P["acik_gri"]))
        for k in range(n):
            s.ekle(esya("kitap_acik", 380 + k * 200, y + 5, 90, capa="merkez"))
    return s


def V13():  # parkta bankta dede gazete okuyor, Kerem yanında kitap okuyor
    return S("ap_park", K("dede_yan_oturan", 640, False, 560), E("gazete", 790, ZY - 300, 80, capa="merkez"),
             K("kerem_yan_oturan", 1000, True), E("kitap_acik", 920, ZY - 228, 40, capa="merkez"))


def V14():  # üç dijital ekran: leylek, roket, kedi içerikleri
    return nesneler([lambda L, Hh, a=a: ekran(L / 2 - 110, 30, 220, 320, (a, 1)) for a in ("leylek", "roket", "kedi")], 3, (500, 380))


def V15():  # sahilde Ayşe kumda oturup okuyor; annesi yanında
    return S("ap_sahil", K("ayse_yan_oturan", 760), E("kitap_acik", 840, ZY - 228, 45, capa="merkez"), K("anne_yan_duz", 1150, True, 540))


PLAN = [
    ("V01", "karşılaştırma (2 panel)", "Ayşe kitabı uygun uzaklıkta / yüzüne çok yakın tutuyor", "K10 hata, K7", "Kitap-göz uzaklığı", "2 panel bandı", V01),
    ("V02", "karşılaştırma (2 panel)", "Ece aydınlık odada / karanlık odada okuyor", "K10, T3k", "Işık", "2 panel bandı", V02),
    ("V03", "seçenek ızgarası", "E-kitap, gazete, kitap, mektup, eski kitap, tablet", "K6 amaç-materyal", "Materyal türü", "6 alt bant", V03),
    ("V04", "sahne", "Kütüphanede Kerem kitap seçiyor, öğretmen öneriyor", "K2 materyal seçimi, BG", "Elindeki kapak", "kapak bandı", V04),
    ("V05", "seçenek ızgarası (karışık sıra)", "E-kitap, kil tablet, eski kitap, papirüs (doğru 2-4-3-1)", "K7 kronolojik sıralama", "Yazı malzemesinin dönemi", "4 alt bant", V05),
    ("V06", "sahne", "Nine Ece'ye kitap okuyor (salonda)", "K2, K9", "Okuyan nine", "yok", V06),
    ("V07", "sahne + düşünce", "Yusuf kurt-koyun kapağına bakıyor, boş düşünce balonu", "BG tahmin, US", "Kapak resmi", "düşünce balonu + kapak bandı", V07),
    ("V08", "olay dizisi (3 panel)", "Kapağa bakma → okuma → defterine resim çizme", "K7 okuma öncesi/sırası/sonrası", "Panel sırası", "3 panel bandı", V08),
    ("V09", "sahne", "Sınıf okuma köşesi: kitaplık, halı, okuyan Ece ve Ayşe", "K2 okuma ortamı, K9", "Okuma köşesi", "yok", V09),
    ("V10", "levha ızgarası", "Radyo yasak, yiyecek yasak, kitaplar (bilgi), saat (uyarı)", "K6, K9", "Levha türü", "4 alt bant", V10),
    ("V11", "tablo (çetele)", "4 çocuk × basılı/e-kitap çetele tablosu", "GR, K4 sayma, K5", "Çetele sayıları (6-2, 3-4, 8-1, 5-5)", "yok", V11),
    ("V12", "grafik (şekil grafiği)", "Okunan kitap: Ece 4, Kerem 2, Ayşe 5, Yusuf 3", "GR, K4, K7 en çok/en az", "Simge sayısı", "yok", V12),
    ("V13", "sahne", "Parkta dede gazete, Kerem kitap okuyor", "K6 kim ne okuyor", "Gazete/kitap", "yok", V13),
    ("V14", "seçenek ızgarası (ekran)", "Leylek, roket, kedi içerikli tabletler", "T3k amaca uygun dijital metin", "Ekran resmi", "ekran satırları + 3 alt bant", V14),
    ("V15", "sahne", "Sahilde Ayşe kumda okuyor, annesi yanında", "K13 görüş, K2", "Mekân", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Okuma sürecini yönetebilme", "2. sınıf Türkçe, 1. dönem (4. tema Okuma Serüvenimiz ağırlıklı). Hedef görselli oran %60.", sys.argv)
