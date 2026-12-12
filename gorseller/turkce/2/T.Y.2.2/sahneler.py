"""T.Y.2.2 Yazılarında içerik oluşturabilme · 2. sınıf (resimden hikâye yazma, betimleme, olay sırası, sonunu tamamlama, tanıtma)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.Y.2.2"


def kar(w, h, n=20):
    return "\n".join(esya("kar_tanesi", 40 + (i * 157) % (w - 80), 30 + (i * 97) % (h - 260), 30, capa="merkez") for i in range(n))


def kardan_adam(x, zy, evre, s=1.0, eriyen=False):
    o = []
    if eriyen:
        return "\n".join([ellipse(x, zy - 10 * s, 120 * s, 28 * s, P["beyaz"], sw=3), circle(x, zy - 40 * s, 40 * s, P["beyaz"], sw=3),
                          poly([(x + 30 * s, zy - 45 * s), (x + 80 * s, zy - 35 * s), (x + 30 * s, zy - 30 * s)], P["turuncu"], sw=2)])
    if evre >= 1: o.append(circle(x, zy - 70 * s, 75 * s, P["beyaz"], sw=3))
    if evre >= 2:
        o.append(circle(x, zy - 190 * s, 52 * s, P["beyaz"], sw=3))
        o += [circle(x - 18 * s, zy - 200 * s, 6 * s, P["kontur"], sw=1), circle(x + 18 * s, zy - 200 * s, 6 * s, P["kontur"], sw=1),
              poly([(x, zy - 188 * s), (x + 45 * s, zy - 182 * s), (x, zy - 176 * s)], P["turuncu"], sw=2),
              rect(x - 45 * s, zy - 150 * s, 90 * s, 18 * s, P["kirmizi"], rx=8, sw=2.5)]
        o += [circle(x, zy - 100 * s + k * 35 * s, 6 * s, P["kontur"], sw=1) for k in range(2)]
    return "\n".join(o)


def V01():  # kardan adam hikâyesi (4 panel): kar yağıyor / gövde / tamamlanmış / güneş çıktı, eriyor
    def p(ic, gun=False): return [rect(-5, -5, 810, 630, "#E7F0F8" if not gun else "#DDEFFC", sw=0.01), rect(-5, 470, 810, 160, P["beyaz"], sw=3)] + ic
    a = p([kar(800, 620), pk("ece_yan_yukari", 250), pk("kerem_yan_yukari", 480)])
    b = p([kar(800, 620, 8), pk("ece_yan_egilmis", 200, False, 400), kardan_adam(520, 500, 1, 1.0)], )
    c = p([pk("ece_yan_duz", 200), pk("kerem_yan_duz", 330), kardan_adam(560, 500, 2, 1.1)])
    d = p([circle(660, 110, 70, P["sari"], sw=3), pk("kerem_yan_duz", 250), kardan_adam(560, 500, 0, 1.1, eriyen=True)], True)
    return paneller([a, b, c, d], LW, LH)


def V02():  # betimleme: çiftlikte inek, koyun, tavuk
    return S("ap_ciftlik", E("inek", 520, ZY, 300), E("koyun", 900, ZY, 200, True), E("tavuk", 1180, ZY, 130), E("tavuk_civciv", 1380, ZY, 110, True))


def V03():  # sonunu tamamla (3 panel): Yusuf topla oynuyor / top ağaca takıldı / son panel boş (kesik çerçeve)
    a = [parka("ap_park"), pk("yusuf_yan_duz", 300), esya("futbol_topu", 480, PZ - 2, 60)]
    b = [parka("ap_park"), esya("cinar", 520, PZ + 5, 440), esya("futbol_topu", 540, 200, 55, capa="merkez"), pk("yusuf_yan_yukari", 250)]
    c = [rect(-5, -5, 810, 630, P["beyaz"], sw=0.01), rect(40, 40, 720, 540, "none", rx=12, sw=4, extra='stroke-dasharray="20 14"')]
    return dizi(a, b, c)


def V04():  # davetiye kartı: pasta ve balon, boş satırlar
    return S(None, E("davetiye_bos", 800, 860, 820))


def V05():  # Ayşe'nin doğum günü sahnesi: pasta, balonlar, arkadaşları
    return S("ap_salon", masa(600, ZY, 420, 220), E("kek", 810, ZY - 228, 120), E("balonlar", 1380, 560, 330),
             K("ayse_on_duz", 520), K("ece_yan_duz", 300), K("yusuf_yan_duz", 1120, True), K("kerem_on_duz", 1250))


def V06():  # çantamı tanıtıyorum: okul çantası, beslenme çantası, matara
    return nesneler(["okul_cantasi", "beslenme_cantasi", "su_matarasi"], 3, (500, 420), boylar=[280, 220, 260])


def V07():  # meslek tanıtma: belediye çalışanı, çiftçi, bilim insanı, astronot
    s = Sahne(W, 800); s.ekle(rect(-5, 640, W + 10, 170, P["acik_gri"], sw=0.01))
    for i, ad in enumerate(["isci_on_duz", "ciftci_on_duz", "bilimci_on_duz", "astronot_on_duz"]):
        x = 220 + i * 390; s.ekle(kisi(ad, x, 650)); s.etiket_bandi(x - 150, 680, 300, 90)
    return s


def V08():  # KARIŞIK kahvaltı dizisi: kurulmuş sofra / anne ve Ece hazırlıyor / boş masa -> doğru 3-2-1
    m = lambda: masa(200, PZ, 420, 190)
    a = pzemin("#FFF6E5", P["ahsap"]) + [m(), esya("ekmek", 300, PZ - 198, 50), esya("sut", 400, PZ - 198, 80), esya("salata", 520, PZ - 198, 60), pk("ece_yan_oturan", 130)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [m(), esya("ekmek", 330, PZ - 198, 50), pk("anne_yan_duz", 690, True, 540), pk("ece_yan_duz", 120)]
    c = pzemin("#FFF6E5", P["ahsap"]) + [m()]
    return dizi(a, b, c)


def V09():  # Kerem masada bayrak resmi çizmiş, öğretmen bakıyor
    return S("ap_sinif", masa(560, ZY, 420, 220), rect(640, ZY - 238, 230, 14, P["beyaz"], sw=2), K("kerem_yan_oturan", 470),
             kagit(980, 260, 300, 230, 0, baslik=False), turk_bayragi(1010, 290, 240), K("ogrt_k_yan_gosteren", 1400, True, 560))


def V10():  # betimleme: büyük ceylan
    return S(None, rect(250, 40, 1100, 820, "#F7F1E3", rx=30, sw=3), E("ceylan", 800, 820, 700))


def V11():  # mektup ve zarf
    return S(None, kagit(380, 40, 560, 820, 10, baslik=True, imza=True), zarf(1000, 500, 360, 220))


def V12():  # sonbahar ormanı: Ayşe ve Yusuf yaprak topluyor
    yap = "\n".join(ellipse(300 + (i * 97) % 1000, ZY - 10 - (i * 13) % 40, 16, 8, [P["turuncu"], P["kirmizi"], P["sari"]][i % 3], sw=1.5) for i in range(22))
    return S("ap_orman", E("sonbahar_agaci", 1250, ZY, 600), E("sonbahar_agaci", 250, ZY, 520), yap,
             K("ayse_yan_egilmis", 620), K("yusuf_yan_duz", 900, True))


def V13():  # günlük (3 panel saatli): saat 8 kahvaltı, saat 3 parkta top, saat 8 akşam kitap
    def pan(sa, ic, renk): return [rect(-5, -5, 810, 630, renk, sw=0.01), saat(170, 160, 120, sa, 0)] + ic
    a = pan(8, [esya("ekmek", 500, 400, 120), esya("sut", 640, 420, 170)], "#FFF6E5")
    b = pan(3, [esya("futbol_topu", 560, 420, 160)], "#E8F4E0")
    c = pan(8, [esya("kitap_acik", 560, 420, 150), esya("ay_dolunay", 650, 120, 100, capa="merkez")], "#D9DEEE")
    return dizi(a, b, c)


def V14():  # hayal: Yusuf oturmuş, düşüncesinde gemi ve balık
    return S("ap_sahil", K("yusuf_yan_oturan", 460),
             dusunce(700, 70, 560, 330, 520, 450, esya("gemi", 900, 300, 180) + esya("balik", 1100, 240, 80, capa="merkez")))


def V15():  # meyve tabağı tarifi: elma + armut + muz -> meyve sepeti (şema)
    s = Sahne(W, 520)
    for i, ad in enumerate(["elma", "armut", "muz"]):
        x = 160 + i * 330
        s.ekle(rect(x - 120, 120, 240, 240, P["beyaz"], rx=18, sw=3), esya(ad, x, 240, 170, capa="merkez"))
        s.ekle(rect(x + 140, 230, 50, 14, P["kontur"], rx=4, sw=0.01) if i < 2 else "", rect(x + 158, 212, 14, 50, P["kontur"], rx=4, sw=0.01) if i < 2 else "")
    s.ekle(line(1080, 240, 1170, 240, sw=8), ok_ucu(1190, 240, 0, P["kontur"], 34),
           rect(1220, 100, 300, 280, P["beyaz"], rx=18, sw=3), esya("meyve_sepeti", 1370, 240, 200, capa="merkez"))
    return s


PLAN = [
    ("V01", "olay dizisi (4 panel)", "Kar yağıyor → kardan adamın gövdesi → kardan adam tamam → güneş çıktı, eriyor", "K7, US hikâye yazma", "Kardan adamın evresi", "4 panel bandı", V01),
    ("V02", "sahne (betimleme)", "Çiftlikte inek, koyun, tavuk, civciv", "US betimleme, K4", "Hayvanlar", "yok", V02),
    ("V03", "olay dizisi (son panel boş)", "Yusuf top oynuyor → top ağaca takıldı → boş çerçeve", "K8 sonu tamamlama, US", "Topun yeri", "3. panel boş + 3 bant", V03),
    ("V04", "belge (davetiye)", "Süslü boş davetiye kartı", "K8 davetiye bölümleri, K2", "Kart", "davetiye içi", V04),
    ("V05", "sahne", "Ayşe'nin doğum günü: pasta, balonlar, arkadaşlar", "US duygu yazma, K4", "Pasta, kişiler", "yok", V05),
    ("V06", "seçenek ızgarası", "Okul çantası, beslenme çantası, matara", "K6 eşya tanıtma, US", "Eşya", "3 alt bant", V06),
    ("V07", "kişi ızgarası", "Belediye çalışanı, çiftçi, bilim insanı, astronot", "K6 meslek-yazı eşleme", "Meslek kıyafeti", "4 alt bant", V07),
    ("V08", "olay dizisi KARIŞIK (3 panel)", "Kurulu sofra / anne ve Ece hazırlıyor / boş masa (doğru 3-2-1)", "K7 sıralama", "Masadakiler", "3 panel bandı", V08),
    ("V09", "sahne", "Kerem bayrak resmi çizmiş, öğretmen gösteriyor", "K2, BG Atatürk ve Çocuk teması", "Bayrak resmi", "yok", V09),
    ("V10", "nesne (betimleme)", "Büyük ceylan resmi", "US betimleme", "Boynuz, renk, bacak", "yok", V10),
    ("V11", "belge (mektup)", "Mektup kâğıdı (başlık, satırlar, imza) ve zarf", "K8 mektup bölümleri", "Bölümler", "satırlar", V11),
    ("V12", "sahne", "Sonbahar ormanında Ayşe ve Yusuf yaprak topluyor", "US, K2 mevsim", "Renkli yapraklar", "yok", V12),
    ("V13", "olay dizisi (3 panel, saat)", "Saat 8 kahvaltı, saat 3 top, akşam 8 kitap", "K7 günlük yazma, K8", "Saat, gece/gündüz", "3 panel bandı", V13),
    ("V14", "sahne + düşünce", "Yusuf sahilde düşünüyor: gemi ve balık", "US hayal yazma", "Düşünce", "yok", V14),
    ("V15", "şema (tarif)", "Elma + armut + muz → meyve sepeti", "K7 tarif sırası, K8", "Malzemeler", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Yazılarında içerik oluşturabilme", "2. sınıf Türkçe, 1. dönem. Hedef görselli oran %60.", sys.argv)
