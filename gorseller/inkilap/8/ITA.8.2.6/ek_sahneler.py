"""İTA.8.2.6 ek görseller (V18–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
from ink_ortak import *
ILK = 18
C = dict(SEHIR, Gümülcine=(25.40, 41.12), Hatay=(36.16, 36.20), Batum=(41.64, 41.65))
MAVI, TURUNCU = "#2f6496", "#b0640f"

def istanbul_ankara():  # İstanbul'dan Ankara'ya ok; iki halka
    h = Harita(TR_BBOX, 1600).kara()
    x0, y0 = C["İstanbul"]; x1, y1 = C["Ankara"]
    h.ok([(x0 + 0.5, y0 - 0.25), (x1 - 0.45, y1 + 0.15)], renk=MAVI, sw=7)
    for k in ("İstanbul", "Ankara"): h.numara(*C[k], r=26)
    return h.sahne(110)

def dort_sehir():  # Erzurum, Sivas, Ankara, İstanbul halkalı
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("Erzurum", "Sivas", "Ankara", "İstanbul"): h.numara(*C[k], r=24)
    return h.sahne(110)

def trakya_bogaz():  # Trakya ve Boğazlar yakın plan: Gümülcine, Edirne, Çanakkale, İstanbul
    h = Harita((23.6, 39.3, 30.6, 42.4), 1600).kara()
    for k in ("Gümülcine", "Edirne", "Çanakkale", "İstanbul"): h.numara(*C[k], r=26)
    return h.sahne(110)

def guney_sinir():  # Güney yakın plan: Hatay, Halep, Antep, Musul
    h = Harita((34.0, 34.6, 45.0, 38.6), 1600).kara()
    for k in ("Hatay", "Halep", "Antep", "Musul"): h.numara(*C[k], r=26)
    return h.sahne(110)

def _bant(s, x=60, w=1480, h=130):
    s.ekle(kutu(x, 40, w, h, "#FFFFFF", KOYU, 12)); s.etiket_bandi(x + 10, 50, w - 20, h - 20)

def meclis_bant():  # ilk meclis binası önünde halk; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), parca("eski_meclis", 800, ZY - 20, genislik=820), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    for x, ad, ay in ((150, "ciftci_yan_duz", False), (290, "nine_yan_duz", False), (1310, "esnaf_yan_duz", True), (1450, "osmanli_asker", True)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=370, ayna=ay))
    _bant(s)
    return s

def kale_kutlama():  # Ankara Kalesi önünde bayraklarla toplanan halk; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EDF1F4", sw=0), parca("kale_surlari", 800, ZY - 120, genislik=880, opak=0.6), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(bayrak(70, 230, 130, direk=ZY - 230), bayrak(1390, 230, 130, direk=ZY - 230))
    for i, ad in enumerate(("dede_yan_duz", "anne_yan_duz", "ciftci_yan_duz", "osmanli_asker", "esnaf_yan_duz", "nine_yan_duz", "baba_yan_duz")):
        s.ekle(parca(ad, 250 + i * 180, ZY + 20, yukseklik=340, ayna=i % 2 == 1))
    _bant(s)
    return s

def gazete_bant():  # masada gazete ve mektup; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F3EEE6", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(260, ZY - 290, 1080, 40, P["ahsap"]), rect(300, ZY - 250, 30, 250, P["ahsap"]), rect(1270, ZY - 250, 30, 250, P["ahsap"]))
    s.ekle(parca("gazete", 560, ZY - 290, yukseklik=170), parca("eski_kitap", 860, ZY - 290, yukseklik=110), parca("mektup", 1120, ZY - 290, yukseklik=110))
    _bant(s)
    return s

def telgraf_bant():  # telgraf makinesi başında görevli; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EEE8DD", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(560, ZY - 250, 560, 34, P["ahsap"]), rect(600, ZY - 216, 26, 216, P["ahsap"]), rect(1054, ZY - 216, 26, 216, P["ahsap"]))
    s.ekle(parca("telgraf", 840, ZY - 250, yukseklik=150), parca("esnaf_yan_oturan", 450, ZY + 10, yukseklik=360), parca("dede_yan_duz", 1300, ZY + 20, yukseklik=400, ayna=True))
    _bant(s)
    return s

def isgal_bant():  # İstanbul kıyısı önünde savaş gemileri; boş bant
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 600, "#DDE4EA", sw=0), parca("cami_dis", 1200, 610, genislik=620, opak=0.5), rect(0, 600, 1600, 400, "#56789a", sw=0))
    s.ekle(parca("osmanli_gemi", 430, 860, genislik=560), parca("buharli_gemi", 1080, 880, genislik=560))
    _bant(s)
    return s

def harita_masa():  # masada açık harita rulosu ve kalem; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EFEADF", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(240, ZY - 280, 1120, 40, P["ahsap"]), rect(280, ZY - 240, 30, 240, P["ahsap"]), rect(1290, ZY - 240, 30, 240, P["ahsap"]))
    s.ekle(parca("harita_rulo", 760, ZY - 280, yukseklik=190), parca("hat_kalem", 1130, ZY - 280, yukseklik=110))
    _bant(s)
    return s

def istasyon_bant():  # istasyon önünde vekilleri karşılayan halk; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EEF0EC", sw=0), parca("tren_istasyonu", 800, ZY, genislik=820), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    for x, ad, ay in ((140, "dede_yan_duz", False), (270, "anne_yan_duz", False), (1330, "ciftci_yan_duz", True), (1460, "nine_yan_duz", True)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=360, ayna=ay))
    _bant(s)
    return s

OZEL = [(istanbul_ankara, "İstanbul'dan Ankara'ya ok; iki halka", "Harita"),
        (dort_sehir, "Türkiye: Erzurum, Sivas, Ankara, İstanbul halkalı", "Harita"),
        (trakya_bogaz, "Trakya-Boğazlar: Gümülcine, Edirne, Çanakkale, İstanbul halkalı", "Harita"),
        (guney_sinir, "Güney: Hatay, Halep, Antep, Musul halkalı", "Harita"),
        (meclis_bant, "İlk meclis binası önünde halk; boş bant", "Sahne / şema"),
        (kale_kutlama, "Kale önünde bayraklarla halk; boş bant", "Sahne / şema"),
        (gazete_bant, "Masada gazete, kitap, mektup; boş bant", "Sahne / şema"),
        (telgraf_bant, "Telgraf başında görevli; boş bant", "Sahne / şema"),
        (isgal_bant, "Kıyı önünde savaş gemileri; boş bant", "Sahne / şema"),
        (harita_masa, "Masada harita ve kalem; boş bant", "Sahne / şema"),
        (istasyon_bant, "Tren ve karşılayan halk; boş bant", "Sahne / şema")]
SABLON = [(merdiven, dict(n=5), "Basamak 5"), (zaman_bos, dict(n=6, isaretli=3), "Zaman şeridi 6"), (bos_kartlar, dict(n=6), "Kart 6"),
          (bos_eslestir, dict(n=5, m=5), "Eşleştirme 5+5"), (belge, dict(tur="eski"), "Eski belge"),
          (ogrenciler_balonlu, dict(kisiler=["elif", "ali", "defne"]), "Balon 3"), (bos_kavram, dict(n=5), "Kavram 5")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("6", OZEL, SABLON, ILK))
