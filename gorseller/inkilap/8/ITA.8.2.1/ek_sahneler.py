"""İTA.8.2.1 ek görseller (V18–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
from ink_ortak import *
ILK = 18
C = dict(Londra=(-0.13, 51.51), Paris=(2.35, 48.86), Petersburg=(30.31, 59.94), Berlin=(13.40, 52.52), Viyana=(16.37, 48.21),
         Roma=(12.50, 41.90), Saraybosna=(18.41, 43.86), Bağdat=(44.36, 33.31), İstanbul=SEHIR["İstanbul"], Belgrad=(20.46, 44.79),
         Alsas=(7.4, 48.4), Brüksel=(4.35, 50.85), Trieste=(13.77, 45.65), Süveyş=(32.55, 29.97), Cebelitarık=(-5.35, 36.14))
MAVI, KIRMIZI = "#2f6496", "#C8102E"

def sorun_bolgeleri():  # Avrupa: Alsas-Loren, Belçika, Trieste, Balkanlar, Boğazlar numara halkalı
    h = Harita((-6.0, 36.0, 34.0, 56.0), 1600).kara()
    for k in ("Alsas", "Brüksel", "Trieste", "Saraybosna", "İstanbul"): h.numara(*C[k])
    return h.sahne(110)

def somurge_yolu():  # Londra'dan Cebelitarık-Süveyş üzerinden Hindistan'a deniz yolu ve Berlin-Bağdat hattı kesişimi
    h = Harita((-12.0, 8.0, 78.0, 58.0), 1600).kara()
    h.ok([C["Londra"], (-9.5, 44), C["Cebelitarık"], (12, 37), C["Süveyş"], (38, 20), (44, 12.5), (55, 14), (72.8, 19.0)], renk=MAVI, sw=7, kesik=True)
    h.ok([C["Berlin"], C["Viyana"], C["İstanbul"], (37.2, 36.9), C["Bağdat"], (47.8, 30.5)], renk=KIRMIZI, sw=8)
    for k in ("Londra", "Berlin", "Süveyş"): h.numara(*C[k])
    h.numara(72.8, 19.0); h.numara(47.8, 30.5); return h.sahne(110)

def panslav():  # Petersburg'dan Balkanlara ve Boğazlara inen oklar; Viyana'dan Balkanlara karşı ok
    h = Harita((5.0, 36.0, 42.0, 62.0), 1600).kara()
    h.ok([C["Petersburg"], (31, 52), (28, 46.5), C["Belgrad"]], renk=MAVI, sw=8)
    h.ok([C["Petersburg"], (36, 50), (33, 44), C["İstanbul"]], renk=MAVI, sw=8, kesik=True)
    h.ok([C["Viyana"], (18.0, 45.5), C["Saraybosna"]], renk=KIRMIZI, sw=8)
    for k in ("Petersburg", "Viyana", "Belgrad", "İstanbul"): h.numara(*C[k])
    return h.sahne(110)

def ittifak_haritasi():  # altı başkentte numara halkası, ayrıca Belçika ve İstanbul; blok sorusu için boş
    h = Harita((-11.0, 35.0, 42.0, 62.0), 1600).kara()
    for k in ("Berlin", "Viyana", "Roma", "Londra", "Paris", "Petersburg", "Brüksel", "İstanbul"): h.numara(*C[k], r=24)
    return h.sahne(110)

def gazete_okuyan():  # kahvede gazete okuyan dede ve esnaf, duvarda boş manşet panosu
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F3EBDD", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(kutu(420, 70, 760, 260, "#FFFFFF", KOYU, 12, 4)); s.etiket_bandi(440, 90, 720, 220)
    s.ekle(parca("dede_yan_oturan", 430, ZY, yukseklik=430), parca("esnaf_yan_oturan", 1170, ZY, yukseklik=430, ayna=True))
    s.ekle(parca("gazete", 800, ZY - 260, yukseklik=170), parca("cay_takimi", 800, ZY - 60, yukseklik=150))
    return s

def fabrika_gemi():  # iki panel: solda fabrika, sağda yük taşıyan buharlı gemi (ham madde–pazar)
    s, k = iki_panel()
    (x1, y1, w1, h1), (x2, y2, w2, h2) = k
    s.ekle(parca("fabrika", x1 + w1 / 2, y1 + h1 - 30, yukseklik=h1 - 120))
    s.ekle(parca("buharli_gemi", x2 + w2 / 2, y2 + h2 - 40, yukseklik=h2 - 200))
    return s

def uc_neden():  # üç panel: fabrika, top, bayrak dizisi (ekonomi, silahlanma, milliyetçilik) — başlıklar boş
    s, k = uc_panel()
    for (x, y, w, h), ad in zip(k, ("fabrika", "top", "bayrak_dizisi")):
        s.ekle(parca(ad, x + w / 2, y + h - 60, genislik=w * 0.8))
    return s

def ittifak_masasi(): return masa_iki_taraf()  # iki taraf masada; ittifak/anlaşma görüşmesi

def telgrafhane():  # telgraf masasında görevli, önünde bekleyen iki kişi; duvarda boş ilan kâğıdı
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EEF2F5", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(rect(150, ZY - 260, 600, 40, P["kahve"]), rect(170, ZY - 220, 30, 220, P["kahve"]), rect(700, ZY - 220, 30, 220, P["kahve"]))
    s.ekle(parca("telgraf", 450, ZY - 260, yukseklik=200), parca("baba_yan_oturan", 300, ZY, yukseklik=420))
    s.ekle(parca("esnaf_yan_duz", 1050, ZY, yukseklik=480, ayna=True), parca("dede_yan_duz", 1300, ZY, yukseklik=480, ayna=True))
    s.ekle(kutu(900, 80, 600, 300, "#FFFDF5", KOYU, 8, 3)); s.etiket_bandi(920, 100, 560, 260)
    return s

def silah_depo():  # tersane/depo: top, mermi yığınları, savaş gemisi; iki boş sayı bandı (silahlanma)
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY - 150, "#E6E8EB", sw=0), rect(0, ZY - 150, 1600, 270, P["deniz"], sw=0), rect(0, ZY - 170, 760, 290, P["yer_gri"], sw=3))
    s.ekle(parca("top", 220, ZY - 170, yukseklik=230))
    for r in range(3):
        for c in range(3 - r): s.ekle(parca("top_mermisi", 470 + (c - (2 - r) / 2) * 60, ZY - 170 - r * 100, yukseklik=100))
    s.ekle(parca("buharli_gemi", 1180, ZY + 20, yukseklik=330))
    s.ekle(kutu(80, 60, 560, 110, "#FFFFFF", KOYU, 12)); s.etiket_bandi(90, 70, 540, 90)
    return s

OZEL = [(sorun_bolgeleri, "Avrupa: Alsas-Loren, Belçika, Trieste, Saraybosna, İstanbul numara halkalı", "Harita"),
        (somurge_yolu, "İngiltere'nin Hindistan deniz yolu (kesik mavi) ve Berlin-Bağdat hattı (kırmızı); 5 halka", "Harita"),
        (panslav, "Rusya'dan Balkanlara/Boğazlara, Viyana'dan Bosna'ya oklar; 4 halka", "Harita"),
        (ittifak_haritasi, "Sekiz şehirde boş numara halkası (bloklar)", "Harita"),
        (gazete_okuyan, "Kahvede gazete okuyan dede ve esnaf, boş manşet panosu", "Sahne / şema"),
        (fabrika_gemi, "İki panel: fabrika → buharlı gemi, boş başlıklar", "Sahne / şema"),
        (uc_neden, "Üç panel: fabrika, top, bayraklar; boş başlıklar", "Sahne / şema"),
        (ittifak_masasi, "Antlaşma masası, iki taraf", "Sahne / şema"),
        (telgrafhane, "Telgrafhane, boş ilan kâğıdı", "Sahne / şema"),
        (silah_depo, "Tersane: top, mermi yığını, savaş gemisi; boş bant", "Sahne / şema")]
SABLON = [(merdiven, dict(n=5), "Basamak şeması 5"), (zaman_bos, dict(n=4), "Zaman şeridi 4"), (bos_kartlar, dict(n=3), "Kart 3"),
          (bos_tablo, dict(satir=3, sutun=4), "Tablo 3×4"), (kitap_kapaklari, dict(n=3), "Üç kitap kapağı"), (belge, dict(tur="telgraf"), "Telgraf belgesi"),
          (bos_kavram, dict(n=5), "Kavram haritası 5"), (yakinsak, dict(n=5), "Neden-sonuç 5→1")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("1", OZEL, SABLON, ILK))
