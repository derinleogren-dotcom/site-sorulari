"""SB.5.1.3 · Yardımlaşma ve dayanışma faaliyetleri — görseller."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from sos_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.1.3_"

def V01():  # Okulda yardım kolisi kampanyası
    s = Sahne(1600, 1000); y = 880; ty = 700
    ek = [masa_on(560, ty, 520), k("yardim_kolisi", 700, ty, 150), k("yardim_kolisi", 900, ty, 150), k("bagis_kumbarasi", 1030, ty, 110)]
    dizi_sahne(s, "ap_okul_bahce", [("ogrt_k_yan_gosteren", 250, 560), ("zeynep_yan_duz", 480, 420),
                                     ("emre_yan_yuruyen", 1250, 420, True), ("kitap_yigini", 1160, 90, False, y - 230),
                                     ("can_yan_yuruyen", 1460, 420, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V01")

def V02():  # İmece: tarlada hasada yardım
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_tarla", [("ciftci_yan_gosteren", 260, 560), ("dede_yan_duz", 500, 540), ("baba_yan_duz", 760, 560),
                                ("emre_yan_egilmis", 1000, 420), ("defne_yan_yuruyen", 1250, 420, True), ("traktor", 1480, 300, True)], y=y)
    kaydet(s, OUT, K + "V02")

def V03():  # Okul kermesi
    s = Sahne(1600, 1000); y = 880; ty = 690
    ek = [k("elif_on_duz", 640, ty + 150, 400), k("ali_on_duz", 960, ty + 150, 400), masa_on(380, ty, 860, renk="#F3E3C8"), k("kek", 520, ty, 110), k("sandvic", 700, ty, 90), k("meyve_suyu", 860, ty, 120),
          k("pizza", 1010, ty, 70), k("bagis_kumbarasi", 1160, ty, 110)]
    dizi_sahne(s, "ap_okul_bahce", [("anne_yan_duz", 200, 560), ("nine_yan_duz", 1420, 540, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V03")

def V04():  # Önce/sonra: yaşlı komşuya yardım
    s = Sahne(1600, 820)
    panel(s, 20, 20, 770, 680, [k("nine_yan_duz", 420, 640, 420), k("alisveris_sepeti", 520, 640, 120), k("alisveris_sepeti", 320, 640, 120)],
          arka="ap_sokak", kenar=P["kirmizi"])
    panel(s, 810, 20, 770, 680, [k("ali_yan_yuruyen", 200, 640, 340), k("alisveris_sepeti", 290, 640, 110), k("nine_yan_duz", 420, 640, 420),
                                 k("zeynep_yan_yuruyen", 600, 640, 340), k("alisveris_sepeti", 690, 640, 110)], arka="ap_sokak", kenar=P["yesil"])
    s.etiket_bandi(20, 710, 770, 100).etiket_bandi(810, 710, 770, 100)
    kaydet(s, OUT, K + "V04")

def V05():  # Akış: fikir → plan → toplama → dağıtım → teşekkür
    s = Sahne(1600, 600)
    kut = [("ampul", P["acik_sari"]), ("kitap_acik", P["acik_mavi"]), ("yardim_kolisi", P["seftali"]), ("kamyon", "#CFE8C0"), ("hediye_kutusu", "#E6DDF3")]
    for i, (ad, d) in enumerate(kut):
        x = 30 + i * 314
        s.ekle(kutu_ikon(x, 80, 250, 250, ad, d), bos_kutu(x, 370, 250, 80)); s.etiket_bandi(x, 370, 250, 80)
        if i < 4: s.ekle(ok(x + 258, 205, x + 306, 205))
    kaydet(s, OUT, K + "V05")

def V06():  # Sütun grafik: dört sınıfın topladığı koli sayısı (6-10-4-8)
    s = Sahne(1600, 1100); x0, y0, w, h, ust = 200, 880, 1300, 740, 12
    s.ekle(line(x0, y0, x0, y0 - h, sw=4), line(x0, y0, x0 + w, y0, sw=4))
    for kk in range(0, ust + 1, 2):
        yy = y0 - h * kk / ust; s.ekle(line(x0 - 12, yy, x0, yy, sw=3))
        if kk: s.ekle(kesik(x0, yy, x0 + w, yy, renk=P["acik_gri"], k=3))
    for i, (v, r) in enumerate(zip([6, 10, 4, 8], [P["turuncu"], P["mavi"], P["yesil"], P["mor"]])):
        cx = x0 + w / 4 * (i + 0.5); bh = h * v / ust
        s.ekle(rect(cx - 90, y0 - bh, 180, bh, r, sw=3), k("yardim_kolisi", cx, y0 - bh - 6, 70))
        s.ekle(bos_kutu(cx - 90, y0 + 40, 180, 70)); s.etiket_bandi(cx - 90, y0 + 40, 180, 70)
    s.etiket_bandi(x0 - 110, y0 - h - 20, 90, h + 40); s.etiket_bandi(200, 20, 1300, 80)
    kaydet(s, OUT, K + "V06")

def V07():  # Kavram şeması: dayanışma biçimleri
    s = Sahne(1600, 1200); cx, cy = 800, 600
    dallar = [(300, 280, "yardim_kolisi", P["acik_sari"]), (1300, 280, "kitap_yigini", P["acik_mavi"]),
              (300, 920, "iftar_sofrasi", "#CFE8C0"), (1300, 920, "deprem_cantasi", P["seftali"])]
    for x, y, *_ in dallar: s.ekle(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{P["gri"]}" stroke-width="8"/>')
    s.ekle(circle(cx, cy, 180, "#FFF6E8", sw=4), parca("bagis_kumbarasi", cx, cy, yukseklik=220, capa="merkez"))
    for x, y, ad, d in dallar:
        s.ekle(daire_ikon(x, y, 125, ad, d)); s.ekle(bos_kutu(x - 150, y + 145, 300, 64)); s.etiket_bandi(x - 150, y + 145, 300, 64)
    kaydet(s, OUT, K + "V07")

def V08():  # Afet sonrası dayanışma: toplanma alanı, çadır, koli dağıtımı
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 600, P["acik_mavi"], sw=0), rect(0, 600, 1600, 400, P["yer_gri"], sw=0),
          k("toplanma_alani", 260, 640, 330), k("kamp_cadiri", 700, 650, 260), k("kamp_cadiri", 1000, 650, 260)]
    dizi_sahne(s, None, [("itfaiye_yan_gosteren", 260, 560), ("yardim_kolisi", 480, 140), ("baba_yan_duz", 600, 560, True),
                          ("anne_yan_duz", 860, 540, True), ("kamyon", 1360, 330, True), ("ece_on_duz", 1040, 330)], y=y, ek=ek)
    kaydet(s, OUT, K + "V08")

def V09():  # Fikir toplantısı: masa çevresinde 4 öğrenci, boş balonlar
    s = Sahne(1600, 1100); y = 1060; ty = 860
    s.ekle(balon(40, 40, 340, 230, 330, 470, P["acik_sari"]), balon(420, 40, 340, 230, 560, 470, P["acik_mavi"]),
           balon(840, 40, 340, 230, 1040, 470, "#CFE8C0"), balon(1220, 40, 340, 230, 1270, 470, P["seftali"]))
    for x in (40, 420, 840, 1220): s.etiket_bandi(x + 20, 60, 300, 190)
    s.ekle(k("ali_yan_oturan", 330, y, 480), k("zeynep_yan_oturan", 560, y, 480),
           k("defne_yan_oturan", 1040, y, 480, True), k("can_yan_oturan", 1270, y, 480, True),
           masa_on(560, ty, 480), k("spiral_defter" if "spiral_defter" in D else "kitap_acik", 800, ty, 70))
    kaydet(s, OUT, K + "V09")

def V10():  # Resimli grafik: kumbaraya atılan bozuk para (her simge 5 para)
    s = Sahne(1600, 900)
    for i, (ad, n) in enumerate([("ali_on_duz", 4), ("zeynep_on_duz", 6), ("emre_on_duz", 3), ("can_on_duz", 5)]):
        y = 130 + i * 190
        s.ekle(rect(60, y - 85, 170, 170, P["acik_gri"], rx=14, sw=3), k(ad, 145, y + 80, 160), line(260, y - 80, 260, y + 80, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(parca("bozuk_para", 340 + j * 130, y, yukseklik=100, capa="merkez"))
    s.ekle(rect(1180, 780, 360, 100, "#FFF6E8", rx=14, sw=3), parca("bozuk_para", 1240, 830, yukseklik=70, capa="merkez"))
    s.etiket_bandi(1290, 790, 240, 80)
    kaydet(s, OUT, K + "V10")

def V11():  # Kampanya afişi (belge): yazı yerleri boş
    s = Sahne(1200, 1600)
    s.ekle(rect(80, 60, 1040, 1480, P["acik_sari"], rx=24, sw=4), rect(130, 110, 940, 200, P["beyaz"], rx=16, sw=3))
    s.etiket_bandi(130, 110, 940, 200)
    s.ekle(circle(600, 640, 260, P["beyaz"], sw=4), parca("yardim_kolisi", 520, 760, yukseklik=260), parca("kitap_yigini", 720, 760, yukseklik=170))
    s.ekle(parca("hediye_kutusu", 220, 980, yukseklik=130), parca("bagis_kumbarasi", 980, 980, yukseklik=130))
    for i in range(4):
        s.ekle(rect(160, 1020 + i * 120, 880, 90, P["beyaz"], rx=12, sw=3)); s.etiket_bandi(160, 1020 + i * 120, 880, 90)
    kaydet(s, OUT, K + "V11")

def V12():  # Kütüphaneye kitap bağışı
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_kutuphane", [("ogrt_e_yan_gosteren", 260, 580), ("elif_yan_duz", 600, 420, True), ("kitap_yigini", 760, 140),
                                    ("yardim_kolisi", 900, 160), ("can_yan_egilmis", 1100, 410, True), ("zeynep_yan_yukari", 1400, 420)], y=y)
    kaydet(s, OUT, K + "V12")

def V13():  # 2x2: dayanışma örnekleri
    s = Sahne(1600, 1240)
    fidan = rect(574, 380, 12, 110, P["kahve"], sw=2) + circle(580, 360, 45, P["yesil"], sw=3) + ellipse(580, 495, 55, 14, P["kahve"], sw=2)
    izgara4(s, [
        ("ap_market", [k("nine_yan_duz", 250, 500, 380), k("can_yan_duz", 520, 500, 320, True), k("alisveris_sepeti", 420, 500, 100)]),
        ("ap_sinif", [k("elif_yan_oturan", 280, 500, 280), k("emre_yan_oturan", 500, 500, 280, True), k("kitap_acik", 390, 360, 60)]),
        ("ap_sokak", [k("defne_yan_egilmis", 300, 500, 320), k("kedi", 470, 500, 100)]),
        ("ap_park", [k("ali_yan_egilmis", 360, 500, 320), fidan])])
    kaydet(s, OUT, K + "V13")

def V14():  # Görev tablosu (mantık): 4 öğrenci × 4 görev, kısmen dolu
    s = Sahne(1600, 1250)
    H = [["v", "x", None, "x"], [None, None, "x", None], ["x", "v", None, None], [None, None, None, "x"]]
    tablo_ikonlu(s, 50, 20, ["ali_on_duz", "zeynep_on_duz", "emre_on_duz", "defne_on_duz"],
                 ["bagis_kumbarasi", "yardim_kolisi", "boya_paleti", "kamyon"], H, cw=300, rh=235, kw=300)
    kaydet(s, OUT, K + "V14")

# ---- 2. tur (soru yazımı sırasında eklendi) ----
def V15():  # Huzurevi / yaşlı ziyareti: nine ve dede koltukta, Ece meyve sepeti, Ali kitap okuyor
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_salon", [("nine_yan_oturan", 330, 430), ("ece_yan_duz", 620, 400, True), ("meyve_sepeti", 760, 110, False, 880),
                                 ("dede_yan_oturan", 1250, 440, True), ("ali_yan_oturan", 980, 330), ("kitap_acik", 1060, 70, False, 700)], y=y)
    kaydet(s, OUT, K + "V15")

def V16():  # Mahallede ortak iftar sofrası: komşular sokakta aynı sofrada
    s = Sahne(1600, 1000); y = 880
    ty = 700
    ek = [masa_on(330, ty, 980, renk="#F3E3C8"), k("ramazan_pidesi", 560, ty, 55), k("sebze_tabak", 700, ty, 70), k("salata", 840, ty, 70),
          k("hurma", 960, ty, 50), k("meyve_suyu", 1060, ty, 90)]
    dizi_sahne(s, "ap_park", [("dede_yan_oturan", 230, 420), ("anne_yan_oturan", 470, 400), ("baba_yan_oturan", 1130, 420, True),
                                ("kerem_yan_oturan", 1370, 330, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V16")

def V17():  # Parkta sokak hayvanlarına yardım: Defne kediye eğilmiş, Kerem koli taşıyor, köpek
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_park", [("defne_yan_egilmis", 420, 360), ("kedi", 620, 110, True), ("kedi_yavru", 700, 70, True),
                               ("kopek", 1000, 170), ("yardim_kolisi", 1180, 100), ("kerem_yan_egilmis", 1330, 380, True)], y=y)
    kaydet(s, OUT, K + "V17")

def V18():  # 2x2 geleneksel ve günümüz dayanışması: askıda ekmek (fırın), imece (köy), sınıf kumbarası, afet yardımı
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_market", [k("esnaf_yan_duz", 250, 500, 330), k("ekmek", 640, 395, 55), k("baba_yan_duz", 560, 500, 340, True)]),
                ("ap_koy", [k("ciftci_yan_gosteren", 230, 500, 330), k("baba_yan_duz", 450, 500, 330, True), k("dede_yan_duz", 620, 500, 320, True)]),
                ("ap_sinif", [k("kumbara", 385, 430, 110), k("ayse_yan_duz", 220, 500, 260), k("can_yan_duz", 560, 500, 260, True)]),
                ("ap_sokak", [k("catlak_bina", 160, 480, 260), k("kamyon", 420, 500, 170), k("deprem_cantasi", 640, 500, 120)])])
    kaydet(s, OUT, K + "V18")

def V19():  # Bayram ziyareti: dede ve nine oturuyor, çocuklar el öpüyor; sehpada bayram şekeri
    s = Sahne(1600, 1000); y = 880
    ek = [k("bayram_sekeri", 800, 880, 110)]
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 330, 440), ("zeynep_yan_egilmis", 560, 380, True), ("nine_yan_oturan", 1270, 430, True),
                               ("emre_yan_egilmis", 1040, 380)], y=y, ek=ek)
    kaydet(s, OUT, K + "V19")

def V20():  # Sınıfta görev panosu: öğretmen boş panoyu gösteriyor, öğrenciler oturuyor (pano yazılabilir)
    s = Sahne(1600, 1000); y = 880
    ek = [k("pano_bos", 820, 620, 480)]
    dizi_sahne(s, "ap_sinif", [("ogrt_k_yan_gosteren", 250, 560), ("elif_yan_oturan", 1280, 330, True), ("can_yan_oturan", 1470, 330, True)], y=y, ek=ek)
    s.etiket_bandi(560, 200, 520, 380); kaydet(s, OUT, K + "V20")

def V21():  # Önce/sonra: depremde hasar gören bina ve aile / toplanma alanında çadır, koli, kamyon
    s = Sahne(1600, 820)
    panel(s, 20, 20, 770, 680, [k("catlak_bina", 260, 640, 430), k("baba_yan_duz", 520, 640, 330, True), k("defne_yan_duz", 640, 640, 220, True)], arka="ap_sokak", kenar=P["kirmizi"])
    panel(s, 810, 20, 770, 680, [k("kamp_cadiri", 200, 600, 220), k("baba_yan_duz", 380, 640, 330), k("defne_yan_duz", 480, 640, 220), k("yardim_kolisi", 560, 640, 90),
                                 k("kamyon", 680, 640, 160, True)], arka="ap_sokak", kenar=P["yesil"])
    s.etiket_bandi(20, 710, 770, 100).etiket_bandi(810, 710, 770, 100)
    kaydet(s, OUT, K + "V21")

def V22():  # Oyuncak ve kitap bağış standı: masada oyuncaklar, öğrenciler getiriyor
    s = Sahne(1600, 1000); y = 880; ty = 700
    ek = [masa_on(450, ty, 700), k("oyuncak_araba", 560, ty, 70), k("bebek_oyuncak", 700, ty, 120), k("lego", 840, ty, 70), k("top_oyuncak", 960, ty, 80),
          k("kitap_yigini", 1080, ty, 100)]
    dizi_sahne(s, "ap_okul_bahce", [("ogrt_e_yan_duz", 250, 560), ("ayse_yan_yuruyen", 1260, 410, True), ("yusuf_yan_yuruyen", 1470, 420, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V22")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 15)]): globals()[a]()
