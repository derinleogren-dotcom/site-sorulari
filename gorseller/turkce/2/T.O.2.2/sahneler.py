"""T.O.2.2 Okudukları ile ilgili anlam oluşturabilme · 2. sınıf (yüzey anlam, basit çıkarım, görsel-metin ilişkisi).
Okuma metni soruda verilir; görsel metne eşlik eder (afiş, davetiye, ilan, kroki, sahne)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.O.2.2"


def V01():  # kitap şenliği afişi (yazısız)
    return S(None, afis(520, 30, 560, 840, P["mor"], ("kitap_yigini", 0.95), 4))


def V02():  # doğum günü davetiyesi: kart, pasta ve balon resmi
    ic = esya("kek", 700, 400, 170, capa="merkez") + esya("balonlar", 930, 390, 250, capa="merkez")
    return S(None, kart(420, 80, 760, 740, P["kirmizi"], ic, 3))


def V03():  # kayıp kedi ilanı panoda
    return S(None, pano(380, 40, 840, 820, kagit(520, 90, 560, 720, 0, baslik=True), satirlar(590, 570, 420, 5, ara=44, kal=15),
                        rect(600, 220, 400, 300, P["beyaz"], rx=10, sw=2.5), esya("kedi", 800, 370, 260, capa="merkez"),
                        raptiye(800, 110)))


def V04():  # kek tarifi kartı: kek resmi ve satırlar; yanında süt ve un torbası yerine süt
    return S(None, kart(300, 80, 620, 740, P["turuncu"], ("kek", 0.95), 4), E("sut", 1150, 760, 260), E("elma", 1340, 760, 130))


def V05():  # köyde nine'nin bahçesi: nine, tavuk, koyun, köy evleri
    return S("ap_koy", K("nine_yan_gosteren", 520, False, 530), E("tavuk", 820, ZY, 120, True), E("koyun", 1100, ZY, 190, True), K("ayse_yan_duz", 1350, True))


def V06():  # serçe hikâyesi (3 panel): yerde serçe, Kerem görüyor / Kerem kutuyla taşıyor / serçe uçuyor, Kerem el sallıyor
    a = [parka("ap_park"), pk("kerem_yan_egilmis", 300), esya("serce", 470, PZ + 2, 60, True)]
    b = [parka("ap_park"), pk("kerem_yan_yuruyen", 360), esya("koli", 440, PZ - 230, 70, capa="merkez")]
    c = [parka("ap_park"), pk("kerem_on_gosteren", 300), esya("serce", 560, 120, 70, capa="merkez", ayna=True)]
    return dizi(a, b, c)


def V07():  # Ece masada mektup okuyor; yanında açılmış zarf
    return S("ap_salon", masa(560, ZY, 460, 230), K("ece_yan_oturan", 460), kagit(560, 560, 110, 140, 5, baslik=False),
             zarf(880, 600, 140, 60, pul=True))


def V08():  # kroki (kuşbakışı): ev, okul, park, market; yollar ve kavşak (soru: Ece hangi binaya gitti?)
    s = Sahne(W, 900); s.ekle(rect(0, 0, W, 900, "#E3EFD8", sw=0.01))
    for r in [rect(0, 400, W, 110, P["yer_gri"], sw=0.01), rect(740, 0, 120, 900, P["yer_gri"], sw=0.01)]: s.ekle(r)
    for x in range(20, W, 90): s.ekle(rect(x, 450, 45, 10, P["beyaz"], sw=0.01))
    for y in range(20, 900, 90): s.ekle(rect(795, y, 10, 45, P["beyaz"], sw=0.01))
    s.ekle(esya("mustakil_ev", 360, 370, 250), esya("okul", 1200, 370, 260), esya("ap_park" if False else "cinar", 320, 840, 220),
           esya("cinar", 500, 860, 180), rect(1020, 600, 360, 250, "#F6E7C8", rx=10, sw=3), esya("meyve_sepeti", 1200, 760, 120))
    s.ekle(circle(560, 450, 34, GOMLEK["ece"], sw=3))
    return s


def V09():  # metinde anlatılan canlı: arı ve çiçek, kelebek döngüsü, serçe, balık
    return nesneler(["ari_cicek", "kelebek_dongu", "serce", "balik"], 4, (380, 360), boylar=[230, 230, 150, 140])


def V10():  # önce/sonra: okul bahçesi boş / çocuklar fidan dikmiş (üç bitki)
    def b(x, e): return bitki_k(x, PZ, e)
    a = [parka("ap_okul_bahce"), pk("yusuf_yan_duz", 150)]
    c = [parka("ap_okul_bahce"), pk("yusuf_yan_duz", 150), b(380, 2), b(540, 2), b(700, 2)]
    return dizi(a, c)


def bitki_k(x, zy, e, s=1.0):
    o = [ellipse(x, zy, 55 * s, 13 * s, P["kahve"], sw=2.5), path(f"M{x},{zy} L{x},{zy - 140 * s}", "none", sw=6, extra=f'style="stroke:{P["koyu_yesil"]}"')]
    for k, (dx, dy) in enumerate([(-30, -60), (30, -85), (-28, -115), (26, -138)]):
        o.append(ellipse(x + dx * s, zy + dy * s, 30 * s, 13 * s, P["yesil"], sw=2.5))
    return "\n".join(o)


def V11():  # sınıf panosunda üç afiş; Ayşe okuyor
    return S("ap_sinif", pano(500, 200, 900, 380, afis(540, 230, 250, 320, P["yesil"], ("cinar", 1), 2), afis(825, 230, 250, 320, P["mavi"], ("balik", 1), 2),
                                  afis(1110, 230, 250, 320, P["turuncu"], ("kitap_yigini", 1), 2)), K("ayse_yan_yukari", 380))


def V12():  # gazete haberi düzeni: başlık bandı, itfaiye fotoğrafı, sütun satırları
    s = Sahne(W, 900)
    s.ekle(rect(300, 30, 1000, 840, "#FBFAF6", rx=6, sw=3), rect(340, 60, 920, 70, P["koyu_gri"], rx=6, sw=0.01),
           rect(340, 160, 540, 360, P["acik_mavi"], rx=6, sw=2.5), esya("itfaiye_bina", 610, 500, 300),
           satirlar(910, 170, 350, 9, ara=40, kal=14), satirlar(340, 560, 920, 7, ara=42, kal=14))
    return s


def V13():  # parkta Ece, Kerem, Ayşe; her birinin boş konuşma balonu (kim söyledi)
    return S("ap_park", K("ece_yan_duz", 360), K("kerem_on_duz", 800), K("ayse_yan_duz", 1240, True),
             balon(130, 180, 300, 110, 360, 450), balon(650, 140, 300, 110, 800, 440), balon(1170, 180, 300, 110, 1230, 450))
    

def V14():  # tablo: 4 çocuk × 4 hobi (gitar, top, satranç, boya); tik/çarpı
    T = {(0, 0): tik, (0, 3): tik, (1, 1): tik, (1, 2): tik, (2, 0): tik, (2, 1): tik, (3, 2): tik, (3, 3): tik}
    dolu = {}
    for r in range(4):
        for c in range(4):
            dolu[(r, c)] = (lambda x, y: tik(x, y, 50)) if (r, c) in T else (lambda x, y: carpi(x, y, 40))
    s = Sahne(W, 800)
    s.ekle(ikon_tablo(250, 40, ["gitar", "futbol_topu", "satranc", "boya_paleti"], ["ece_on_duz", "kerem_on_duz", "ayse_on_duz", "yusuf_on_duz"],
                      hucre=(220, 140), dolu=dolu))
    return s


def V15():  # mutfakta kek, balonlar, hediye kutusu; anne süslüyor (çıkarım: ne kutlanacak)
    return S("ap_mutfak", masa(560, ZY, 480, 230), E("kek", 700, ZY - 238, 110), E("hediye_kutusu", 900, ZY - 238, 100),
             E("balonlar", 1350, 560, 330), K("anne_yan_gosteren", 420, False, 540))


PLAN = [
    ("V01", "belge (afiş)", "Kitap şenliği afişi: kitap yığını resmi, boş başlık ve satırlar", "K2 afiş okuma, K9", "Afiş resmi (bilgi metinde)", "başlık bandı + 4 satır", V01),
    ("V02", "belge (davetiye)", "Doğum günü davetiye kartı: pasta ve balonlar", "K2 ne zaman/nerede, K8", "Kart resmi", "3 satır", V02),
    ("V03", "belge (ilan)", "Panoda kayıp kedi ilanı", "K2, BG çıkarım", "Kedi resmi", "başlık + 5 satır", V03),
    ("V04", "belge (tarif)", "Kek tarifi kartı, yanında süt ve elma", "K2, K10 (tarifte olmayan)", "Kart ve malzemeler", "4 satır", V04),
    ("V05", "sahne", "Köyde nine bahçesini gösteriyor; tavuk, koyun, Ayşe", "K2, K4, K9", "Hayvanlar", "yok", V05),
    ("V06", "olay dizisi (3 panel)", "Yerde serçe → Kerem kutuda taşıyor → serçe uçuyor", "K7, K11 neden-sonuç", "Serçenin yeri", "3 panel bandı", V06),
    ("V07", "sahne", "Ece masada mektup okuyor, açılmış zarf", "K2 kimden mektup, BG", "Mektup, zarf", "mektup satırları", V07),
    ("V08", "kroki (kuşbakışı)", "Kavşakta Ece; ev, okul, park, manav", "K12 yol bulma, K2", "Binaların yönü", "yok", V08),
    ("V09", "seçenek ızgarası", "Arı-çiçek, kelebek döngüsü, serçe, balık", "K2 metindeki canlı", "Canlı", "4 alt bant", V09),
    ("V10", "önce/sonra (2 panel)", "Okul bahçesi boş / üç fidan dikilmiş", "K11 ne değişti, K4", "Fidan sayısı", "2 panel bandı", V10),
    ("V11", "sahne", "Sınıf panosunda 3 afiş (ağaç, balık, kitap); Ayşe okuyor", "K6 başlık-afiş, K2", "Afiş resimleri", "afiş satırları", V11),
    ("V12", "belge (haber)", "Gazete sayfası: başlık bandı, itfaiye fotoğrafı, satırlar", "K2 haber konusu, K9", "Fotoğraf", "başlık + satırlar", V12),
    ("V13", "sahne", "Parkta Ece, Kerem, Ayşe; üç boş balon", "K13 kim söyledi, K6", "Balon sahibi", "3 balon", V13),
    ("V14", "tablo (tik/çarpı)", "4 çocuk × gitar, top, satranç, boya", "K5, K9, K2", "Tik yerleri", "yok", V14),
    ("V15", "sahne (çıkarım)", "Mutfakta kek, hediye, balonlar; anne hazırlıyor", "BG çıkarım, US", "Kek+hediye+balon", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Okudukları ile ilgili anlam oluşturabilme", "2. sınıf Türkçe, 1. dönem. Okuma metni soruda; görsel metne eşlik eder. Hedef görselli oran %60.", sys.argv)
