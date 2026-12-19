"""İTA.8.2.5 ek görseller (V21–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
from ink_ortak import *
ILK = 21
C = dict(SEHIR, Tokat=(36.55, 40.31), Kırşehir=(34.17, 39.15))
MAVI, TURUNCU = "#2f6496", "#b0640f"

def sekiz_sehir():  # Türkiye: İstanbul, Samsun, Havza, Amasya, Erzurum, Sivas, Ankara, Trabzon halkalı
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("İstanbul", "Samsun", "Trabzon", "Amasya", "Erzurum", "Sivas", "Ankara"): h.numara(*C[k], r=22)
    return h.sahne(110)

def kongre_iki():  # Erzurum'dan Sivas'a ok; iki halka; İstanbul turuncu nokta
    h = Harita(TR_BBOX, 1600).kara()
    x0, y0 = C["Erzurum"]; x1, y1 = C["Sivas"]
    h.ok([(x0 - 0.4, y0 - 0.05), (x1 + 0.45, y1 + 0.05)], renk=MAVI, sw=7)
    h.nokta(*C["İstanbul"], r=20, fill=TURUNCU)
    for k in ("Erzurum", "Sivas"): h.numara(*C[k], r=26)
    return h.sahne(110)

def karadeniz_uc():  # Orta Karadeniz yakın plan: Samsun, Havza, Amasya, Tokat halkalı, Samsun'dan güneye kesik ok
    h = Harita((34.6, 39.7, 37.6, 41.9), 1600).kara()
    pts = [C["Samsun"], C["Havza"], C["Amasya"], C["Tokat"]]
    for (a, b), (c, d) in zip(pts[:-1], pts[1:]):
        h.ok([(a + (c - a) * 0.18, b + (d - b) * 0.18), (a + (c - a) * 0.8, b + (d - b) * 0.8)], renk=MAVI, sw=6, kesik=True)
    for k in ("Samsun", "Havza", "Amasya", "Tokat"): h.numara(*C[k], r=26)
    return h.sahne(110)

def ankara_yol():  # Sivas'tan Kayseri ve Kırşehir üzerinden Ankara'ya ok; dört halka
    h = Harita((31.0, 37.6, 39.0, 41.4), 1600).kara()
    pts = [C["Sivas"], C["Kayseri"], C["Kırşehir"], C["Ankara"]]
    for (a, b), (c, d) in zip(pts[:-1], pts[1:]):
        h.ok([(a + (c - a) * 0.15, b + (d - b) * 0.15), (a + (c - a) * 0.85, b + (d - b) * 0.85)], renk=KOYU, sw=6)
    for k in ("Sivas", "Kayseri", "Kırşehir", "Ankara"): h.numara(*C[k], r=26)
    return h.sahne(110)

def _bant(s, x=60, w=1480, h=130):
    s.ekle(kutu(x, 40, w, h, "#FFFFFF", KOYU, 12)); s.etiket_bandi(x + 10, 50, w - 20, h - 20)

def vapur_bant():  # Karadeniz'de buharlı gemi, uzakta kıyı; üstte boş bant
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 560, "#DCE6EE", sw=0), rect(0, 560, 1600, 440, "#5d8fbd", sw=0), parca("kiyi", 1350, 600, genislik=600, opak=0.9))
    s.ekle(parca("buharli_gemi", 700, 760, genislik=760)); _bant(s)
    return s

def telgraf_bant():  # telgrafhane: masada telgraf makinesi, başında görevli ve subay; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EFE9DF", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(480, ZY - 260, 640, 34, P["ahsap"]), rect(520, ZY - 226, 26, 226, P["ahsap"]), rect(1054, ZY - 226, 26, 226, P["ahsap"]))
    s.ekle(parca("telgraf", 800, ZY - 260, yukseklik=150), parca("esnaf_yan_oturan", 380, ZY + 10, yukseklik=360), parca("osmanli_asker", 1250, ZY + 20, yukseklik=420, ayna=True))
    _bant(s)
    return s

def kongre_bant():  # kongre binası önünde delegeler; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E9EEF2", sw=0), parca("kongre_bina", 800, ZY, genislik=900), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    for x, ad, ay in ((170, "dede_yan_duz", False), (310, "esnaf_yan_duz", False), (1290, "ciftci_yan_duz", True), (1430, "osmanli_asker", True)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=380, ayna=ay))
    _bant(s)
    return s

def gazete_masa():  # masada gazete, mektup ve mürekkep; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F1EBE1", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(300, ZY - 300, 1000, 40, P["ahsap"]), rect(340, ZY - 260, 30, 260, P["ahsap"]), rect(1230, ZY - 260, 30, 260, P["ahsap"]))
    s.ekle(parca("gazete", 640, ZY - 300, yukseklik=150), parca("mektup", 960, ZY - 300, yukseklik=110), parca("hat_kalem", 1120, ZY - 300, yukseklik=110))
    _bant(s)
    return s

def istasyon_bant():  # tren istasyonu önünde karşılayan halk; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EEF0EC", sw=0), parca("tren_istasyonu", 800, ZY, genislik=820), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    for x, ad, ay in ((150, "nine_yan_duz", False), (280, "ciftci_yan_duz", False), (1320, "anne_yan_duz", True), (1460, "esnaf_yan_duz", True)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=370, ayna=ay))
    _bant(s)
    return s

def miting_bant():  # meydanda bayraklarla toplanan halk; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E7ECEF", sw=0), parca("cami_dis", 1250, ZY - 40, genislik=560, opak=0.55), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(bayrak(240, ZY - 520, 150, direk=520), bayrak(980, ZY - 480, 130, direk=480))
    for i, ad in enumerate(("dede_yan_duz", "ciftci_yan_duz", "anne_yan_duz", "esnaf_yan_duz", "nine_yan_duz", "dede_yan_duz", "ciftci_yan_duz")):
        s.ekle(parca(ad, 380 + i * 150, ZY + 20, yukseklik=360, ayna=i % 2 == 1))
    _bant(s)
    return s

OZEL = [(sekiz_sehir, "Türkiye: İstanbul, Samsun, Trabzon, Amasya, Erzurum, Sivas, Ankara halkalı (7)", "Harita"),
        (kongre_iki, "Erzurum'dan Sivas'a ok; Erzurum, Sivas halkalı; İstanbul turuncu nokta", "Harita"),
        (karadeniz_uc, "Orta Karadeniz: Samsun, Havza, Amasya, Tokat halkalı; aralarında kesik oklar", "Harita"),
        (ankara_yol, "Sivas → Kayseri → Kırşehir → Ankara okları; dört halka", "Harita"),
        (vapur_bant, "Karadeniz'de buharlı gemi; boş bant", "Sahne / şema"),
        (telgraf_bant, "Telgrafhane: telgraf makinesi, görevli ve asker; boş bant", "Sahne / şema"),
        (kongre_bant, "Kongre binası önünde delegeler; boş bant", "Sahne / şema"),
        (gazete_masa, "Masada gazete, mektup ve kalem; boş bant", "Sahne / şema"),
        (istasyon_bant, "Tren istasyonu önünde karşılayan halk; boş bant", "Sahne / şema"),
        (miting_bant, "Meydanda bayraklarla toplanan halk; boş bant", "Sahne / şema")]
SABLON = [(merdiven, dict(n=5), "Basamak şeması 5"), (zaman_bos, dict(n=6, isaretli=4), "Zaman şeridi 6"),
          (bos_kartlar, dict(n=4), "Kart 4"), (bos_eslestir, dict(n=3, m=4), "Eşleştirme 3+4"), (belge, dict(tur="gazete"), "Gazete")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("5", OZEL, SABLON, ILK))
