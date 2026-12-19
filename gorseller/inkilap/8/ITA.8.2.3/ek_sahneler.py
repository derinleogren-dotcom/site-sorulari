"""İTA.8.2.3 ek görseller (V18–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
from ink_ortak import *
ILK = 18
C = dict(SEHIR, Van=(43.38, 38.50), Bitlis=(42.11, 38.40), Diyarbakır=(40.22, 37.91), Harput=(39.22, 38.67), Limni=(25.25, 39.88),
         İskenderun=(36.17, 36.59), Pozantı=(34.87, 37.42), Batum=(41.64, 41.65), Odessa=(30.73, 46.48))
MAVI, KIRMIZI = "#2f6496", "#C8102E"

def isgal_sekiz():  # sekiz işgal noktasında boş halka
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("İstanbul", "İzmir", "Antalya", "Konya", "Adana", "Antep", "Urfa", "Musul"): h.numara(*C[k], r=24)
    return h.sahne(110)

def vilayet_sitte():  # Doğu Anadolu'da altı vilayet merkezi ve Kars halkalı
    h = Harita((35.0, 36.0, 45.5, 42.0), 1600).kara()
    for k in ("Erzurum", "Van", "Bitlis", "Diyarbakır", "Harput", "Sivas", "Kars"): h.numara(*C[k])
    return h.sahne(110)

def bogaz_isgal():  # Ege'den Çanakkale Boğazı'na, Marmara'dan İstanbul'a giren kesik mavi ok; Limni halkalı
    h = Harita((23.5, 38.6, 30.5, 42.0), 1600).kara()
    h.ok([(25.0, 39.4), (25.9, 39.9), (26.4, 40.15), (27.2, 40.6), (28.3, 40.85), (28.85, 40.98)], renk=MAVI, sw=8, kesik=True)
    for k in ("Limni", "Çanakkale", "İstanbul"): h.numara(*C[k])
    return h.sahne(110)

def iskenderun():  # Akdeniz'den İskenderun'a kesik mavi ok; Adana, İskenderun, Antep, Halep halkalı
    h = Harita((32.5, 35.3, 39.5, 38.6), 1600).kara()
    h.ok([(34.6, 35.6), (35.6, 36.2), (36.05, 36.5)], renk=MAVI, sw=8, kesik=True)
    for k in ("Adana", "İskenderun", "Antep", "Halep"): h.numara(*C[k])
    return h.sahne(110)

def demiryolu():  # İstanbul-Eskişehir-Konya-Adana demiryolu (koyu çizgi), Pozantı (Toros) halkalı
    h = Harita(TR_BBOX, 1600).kara()
    h.ok([C["İstanbul"], (29.9, 40.75), C["Eskişehir"], C["Afyon"], C["Konya"], C["Pozantı"], C["Adana"], (36.6, 37.0), C["Halep"]], renk="#3A3A3A", sw=7, bas=0)
    for k in ("İstanbul", "Konya", "Pozantı", "Halep"): h.numara(*C[k])
    return h.sahne(110)

def karadeniz_batum():  # Doğu Karadeniz: Trabzon, Batum, Kars, Erzurum halkalı (İngiliz denetimi)
    h = Harita((35.2, 38.8, 45.0, 42.8), 1600).kara()
    for k in ("Samsun", "Trabzon", "Batum", "Kars", "Erzurum"): h.numara(*C[k])
    return h.sahne(110)

def telgraf_masasi():  # telgraf başında subay, önünde boş telgraf kâğıdı bandı
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EEF2F5", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(rect(150, ZY - 260, 600, 40, P["kahve"]), rect(170, ZY - 220, 30, 220, P["kahve"]), rect(700, ZY - 220, 30, 220, P["kahve"]))
    s.ekle(parca("telgraf", 450, ZY - 260, yukseklik=200), parca("osmanli_asker", 900, ZY, yukseklik=520, ayna=True))
    s.ekle(kutu(1000, 80, 540, 520, "#FFFDF5", KOYU, 8, 3)); s.etiket_bandi(1020, 100, 500, 480)
    return s

def rihtim_bant():  # rıhtımdan boğazdaki işgal gemilerine bakan figür; üstte boş söz bandı
    s = Sahne(1600, 1000); UY, RY = 500, 820
    s.ekle(rect(0, 0, 1600, UY, "#E3E8EE", sw=0), rect(0, UY, 1600, RY - UY, P["deniz"], sw=0), rect(0, RY, 1600, 180, P["yer_gri"], sw=3))
    s.ekle(parca("cami_dis", 1250, UY + 10, yukseklik=260, opak=0.55))
    for x, w in ((560, 380), (980, 320)): s.ekle(zirhli(x, 700, w))
    s.ekle(parca("baba_yan_duz", 200, 990, yukseklik=380))
    s.ekle(kutu(420, 50, 1120, 150, "#FFFFFF", KOYU, 12)); s.etiket_bandi(430, 60, 1100, 130)
    return s

def silah_teslim():  # depo önünde toplar, mermi sandıkları, kilitli kapı, nöbetçi; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E8E4DA", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(rect(900, ZY - 500, 600, 500, "#C9B89A", sw=3), rect(1080, ZY - 300, 240, 300, P["kahve"], sw=3), circle(1290, ZY - 150, 14, "#555", sw=2))
    s.ekle(parca("top", 300, ZY, yukseklik=220), parca("top", 640, ZY, yukseklik=200))
    for i in range(4): s.ekle(rect(80 + i * 110, ZY - 330, 100, 70, P["ahsap"], sw=3))
    s.ekle(parca("osmanli_asker", 1420, ZY, yukseklik=380, ayna=True))
    s.ekle(kutu(60, 50, 760, 120, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 60, 740, 100)
    return s

def cemiyet_toplanti():  # masa çevresinde toplantı, arkada boş pano
    s = masa_iki_taraf(bayraklar=False)
    s.etiket_bandi(1600 / 2 - 250, 110, 500, 280)
    return s

def gazete(): return belge(tur="gazete")

def terazi_duz(): return terazi(egim=0)

OZEL = [(isgal_sekiz, "Sekiz işgal noktasında boş halka: İstanbul, İzmir, Antalya, Konya, Adana, Antep, Urfa, Musul", "Harita"),
        (vilayet_sitte, "Doğu Anadolu: Erzurum, Van, Bitlis, Diyarbakır, Harput, Sivas, Kars halkalı", "Harita"),
        (bogaz_isgal, "Ege'den Boğazlara ve İstanbul'a kesik mavi ok; Limni, Çanakkale, İstanbul halkalı", "Harita"),
        (iskenderun, "Akdeniz'den İskenderun'a kesik mavi ok; Adana, İskenderun, Antep, Halep halkalı", "Harita"),
        (demiryolu, "İstanbul-Konya-Adana-Halep demiryolu; İstanbul, Konya, Pozantı, Halep halkalı", "Harita"),
        (karadeniz_batum, "Doğu Karadeniz: Samsun, Trabzon, Batum, Kars, Erzurum halkalı", "Harita"),
        (telgraf_masasi, "Telgraf masası, subay; boş telgraf metni alanı", "Sahne / şema"),
        (rihtim_bant, "Rıhtımdan işgal gemilerine bakan figür; üstte boş söz bandı", "Sahne / şema"),
        (silah_teslim, "Depo önünde toplar, mermi sandıkları, nöbetçi; boş bant", "Sahne / şema"),
        (cemiyet_toplanti, "Toplantı masası, arkada boş pano", "Sahne / şema"),
        (gazete, "Gazete sayfası (manşet + resim kutusu)", "Belge"),
        (terazi_duz, "Dengede terazi, iki boş kefe etiketi", "Sahne / şema")]
SABLON = [(merdiven, dict(n=5), "Basamak şeması 5"), (zaman_bos, dict(n=6, isaretli=3), "Zaman şeridi 6"),
          (bos_kartlar, dict(n=6), "Kart 6"), (bos_kavram, dict(n=5), "Kavram haritası 5"),
          (bos_eslestir, dict(n=4, m=4), "Eşleştirme 4+4"), (belge, dict(tur="telgraf"), "Telgraf belgesi")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("3", OZEL, SABLON, ILK))
