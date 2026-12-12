"""T.D.3.1 Dinlemeyi/izlemeyi yönetebilme · 3. sınıf (materyal ve strateji seçimi, izleme öncesi tahmin, not alma, ortam, süre)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.D.3.1"


def V01():  # köy meydanında dede masal anlatıyor; çocuklar çevresinde oturmuş dinliyor
    return S("ap_koy", K("dede_yan_oturan", 1150, True, 560), K("ece_yan_oturan", 500), K("kerem_yan_oturan", 700), K("ayse_yan_oturan", 900))


def V02():  # izleme/dinleme materyalleri: radyo, kamera, gazete, e-kitap, belgesel ekranı, kitap yığını
    return nesneler(["radyo", "kamera", "gazete", "e_kitap", lambda L, Hh: ekran(L / 2 - 150, 60, 300, 220, ("kurt", 1), 2), "kitap_yigini"], 3,
                    boylar=[180, 170, 220, 220, 0, 200])


def V03():  # belgesel stratejisi (3 panel): izlemeden önce soru yazma / izleme / arkadaşına anlatma
    a = pzemin("#EAF4FB", P["ahsap"]) + [masa(320, PZ, 330, 170), pk("ayse_yan_oturan", 250), kagit(420, PZ - 300, 90, 120, 4, baslik=False)]
    b = pzemin("#EAF4FB", P["ahsap"]) + [rect(470, 300, 260, 240, P["kahve"], sw=3), ekran(430, 120, 340, 220, ("ari_cicek", 1), 1), pk("ayse_yan_oturan", 250)]
    c = [parka("ap_okul_bahce"), pk("ayse_on_gosteren", 280), pk("ece_yan_duz", 540, True)]
    return dizi(a, b, c)


def V04():  # tahmin: büyük ekranda orman ve kurt videosu; Yusuf bakıyor, boş düşünce balonu
    return S(None, rect(0, 0, W, H, "#F3F1EC", sw=0.01), ekran(520, 120, 760, 520, ("kurt", 1.1), 2), K("yusuf_yan_duz", 330),
             dusunce(60, 40, 360, 220, 300, 430))


def V05():  # 2 panel ortam: kalabalık sokak / sessiz kütüphane (Kerem radyo/telefon dinliyor)
    a = [parka("ap_sokak"), esya("otobus", 560, 470, 200), pk("kerem_yan_duz", 250, False, 420), esya("akilli_telefon", 300, PZ - 300, 50, capa="merkez")]
    b = [parka("ap_kutuphane"), pk("kerem_yan_oturan", 300, False, 420), esya("akilli_telefon", 370, PZ - 230, 50, capa="merkez")]
    return dizi(a, b)


def V06():  # izleme süresi (2 panel): saat 4.00 ve 4.30, televizyon ekranı yanında
    a = pzemin("#FFF6E5", P["ahsap"]) + [saat(200, 200, 140, 4, 0), ekran(400, 150, 340, 230, ("ceylan", 1), 1)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [saat(200, 200, 140, 4, 30), ekran(400, 150, 340, 230, ("ceylan", 1), 1)]
    return dizi(a, b)


def V07():  # kahraman itfaiyeci: ağaçta kalan kediye uzanıyor; Ece bakıyor
    return S("ap_park", E("cinar", 900, ZY, 720), E("kedi", 980, 360, 110, True), K("itfaiye_yan_gosteren", 720, False, 560), K("ece_yan_yukari", 430))


def V08():  # salonda dede ve nine radyo dinliyor, Kerem not alıyor
    return S("ap_salon", masa(700, ZY, 280, 190), E("radyo", 840, ZY - 198, 110), K("dede_yan_oturan", 520, False, 560),
             K("nine_yan_oturan", 1180, True, 530), spiral_defter(300, 560, 100, 140) if False else "", K("kerem_yan_oturan", 300))


def V09():  # Doğayı Tanıyoruz teması: izlenecek belgesel için 4 görsel
    return nesneler(["ari_cicek", "kelebek_dongu", "akarsu", "dag"], 4, (380, 360), boylar=[230, 220, 200, 200])


def V10():  # şiir dinletisi: Ayşe kürsü yanında okuyor; dinleyiciler arkadan
    return S("ap_sahne", K("ayse_on_duz", 850, False, 330, 690), K("kerem_arka", 330, False, 470, 960), K("ece_arka", 700, False, 470, 960),
             K("yusuf_arka", 1080, False, 470, 960), K("ogrt_e_arka" if False else "ogrt_e_on_duz", 1380, False, 620, 990))


def V11():  # izleme çizelgesi: 4 çocuk × belgesel (ağaç), çizgi film (kedi), haber (gazete); tik/çarpı
    T = {(0, 0), (0, 1), (1, 1), (1, 2), (2, 0), (3, 0), (3, 1), (3, 2)}
    dolu = {(r, c): ((lambda x, y: tik(x, y, 50)) if (r, c) in T else (lambda x, y: carpi(x, y, 40))) for r in range(4) for c in range(3)}
    s = Sahne(W, 800)
    s.ekle(ikon_tablo(330, 40, [lambda: None] and ["cinar", "kedi", "gazete"], ["ece_on_duz", "kerem_on_duz", "ayse_on_duz", "yusuf_on_duz"], hucre=(240, 140), dolu=dolu))
    return s


def V12():  # Kerem telefondan hava durumu dinliyor; düşüncesinde yağmur bulutu; pencere
    return S("ap_salon", K("kerem_yan_duz", 520), E("akilli_telefon", 575, ZY - 300, 60, capa="merkez"),
             dusunce(700, 110, 420, 260, 560, 430, esya("yagmur_bulutu", 910, 240, 190, capa="merkez")))


def V13():  # kültür dinletisi: köy meydanında davul-zurna, çocuklar ve dede dinliyor
    return S("ap_koy", E("davul_zurna", 820, ZY, 300), K("ece_on_duz", 420), K("yusuf_on_duz", 580), K("dede_on_duz", 1180, False, 560), K("ayse_on_duz", 1380))


def V14():  # not alma şablonu: üç satır başında kişi, ev, saat simgesi; yanları boş
    s = Sahne(W, 800); s.ekle(rect(300, 40, 1000, 720, P["beyaz"], rx=10, sw=3), rect(300, 40, 1000, 90, P["acik_sari"], rx=10, sw=3))
    for i, fn in enumerate([lambda y: kisi("kerem_on_duz", 420, y + 75, 140), lambda y: esya("mustakil_ev", 420, y, 120, capa="merkez"),
                            lambda y: saat(420, y, 55, 3, 0), lambda y: esya("ucurtma", 420, y, 120, capa="merkez")]):
        y = 220 + i * 150
        s.ekle(fn(y), rect(520, y - 50, 740, 100, P["beyaz"], rx=8, sw=2.5, extra='stroke-dasharray="12 8"'))
    return s


def V15():  # belgesel konusu: tarla, dağ, laboratuvar, uzay
    return kare_izgara([[parca(a, 400, 450, yukseklik=450)] for a in ("ap_tarla", "ap_dag", "ap_lab", "ap_uzay")])


PLAN = [
    ("V01", "sahne", "Köy meydanında dede masal anlatıyor, 3 çocuk oturup dinliyor", "K2, BG", "Anlatan dede", "yok", V01),
    ("V02", "seçenek ızgarası", "Radyo, kamera, gazete, e-kitap, belgesel ekranı, kitaplar", "K6 dinleme/izleme/okuma materyali", "Materyal türü", "6 alt bant", V02),
    ("V03", "olay dizisi (3 panel)", "Soru yazma → belgesel izleme → arkadaşına anlatma", "K7 öncesi/sırası/sonrası", "Panel sırası", "3 panel bandı", V03),
    ("V04", "sahne + düşünce", "Ekranda kurt videosu, Yusuf izliyor, boş düşünce balonu", "BG tahmin, US", "Ekran görüntüsü", "düşünce balonu", V04),
    ("V05", "karşılaştırma (2 panel)", "Kerem kalabalık sokakta / sessiz kütüphanede dinliyor", "T3k uygun ortam, K7", "Ortam", "2 panel bandı", V05),
    ("V06", "karşılaştırma (2 panel, saat)", "4.00 ve 4.30 saatleri, aynı belgesel", "K4 süre hesabı", "İbreler", "2 panel bandı", V06),
    ("V07", "sahne", "İtfaiyeci ağaçtaki kediye uzanıyor, Ece bakıyor", "BG tahmin, K2", "Kedinin yeri", "yok", V07),
    ("V08", "sahne", "Dede ve nine radyo dinliyor, Kerem dinliyor", "K2, K9", "Radyo", "yok", V08),
    ("V09", "seçenek ızgarası", "Arı-çiçek, kelebek döngüsü, akarsu, dağ", "K6 başlık-görsel", "Görsel konusu", "4 alt bant", V09),
    ("V10", "sahne", "Ayşe sahnede şiir okuyor; dinleyiciler arkadan", "K2, K13", "Sahne", "yok", V10),
    ("V11", "tablo (tik/çarpı)", "4 çocuk × belgesel, çizgi film, haber", "K5, K4, K9", "Tik yerleri", "yok", V11),
    ("V12", "sahne + düşünce", "Kerem telefondan hava durumu dinliyor, düşüncesinde yağmur", "K11 amaç, BG", "Düşünce", "yok", V12),
    ("V13", "sahne", "Köy meydanında davul-zurna; dinleyen çocuklar ve dede", "K2, BG kültür", "Çalgı", "yok", V13),
    ("V14", "şablon (not alma)", "Kişi, ev, saat, uçurtma simgeli 4 boş not satırı", "K8 not tamamlama, K5", "Satır simgeleri", "4 kesik çizgili kutu", V14),
    ("V15", "mekân ızgarası", "Tarla, dağ, laboratuvar, uzay", "K6 belgesel konusu", "Mekân", "4 alt bant", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Dinlemeyi/izlemeyi yönetebilme", "3. sınıf Türkçe, 1. dönem (Değerlerimizle Yaşıyoruz, Atatürk ve Kahramanlarımız, Doğayı Tanıyoruz, Bilgi Hazinemiz). Hedef görselli oran %55.", sys.argv)
