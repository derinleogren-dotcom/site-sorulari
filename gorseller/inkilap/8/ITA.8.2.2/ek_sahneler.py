"""İTA.8.2.2 ek görseller (V19–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
from ink_ortak import *
ILK = 19
C = dict(Sarıkamış=(42.59, 40.33), Süveyş=(32.55, 29.97), Kut=(45.75, 32.50), Medine=(39.61, 24.47), Kudüs=(35.21, 31.77),
         Çanakkale=SEHIR["Çanakkale"], Galiçya=(24.03, 49.84), Bükreş=(26.10, 44.43), Selanik=SEHIR["Selanik"], İstanbul=SEHIR["İstanbul"],
         Bağdat=(44.36, 33.31), Erzurum=(41.27, 39.90), Kars=(43.10, 40.60), Batum=(41.64, 41.64), Gazze=(34.47, 31.50), Kahire=(31.24, 30.04),
         Basra=(47.80, 30.50), Musul=(43.13, 36.34), Odessa=(30.73, 46.48), Malta=(14.50, 35.90), Şam=(36.29, 33.51), Mekke=(39.83, 21.42), Sana=(44.20, 15.35))
SAL, SAV, YAR, ING = "#C8102E", "#2f6496", "#4d7d2a", "#2f6496"

def cepheler_tum():  # dokuz cephe noktasında boş numara halkası (Avrupa + Orta Doğu)
    h = Harita((16.0, 20.0, 50.0, 52.0), 1600).kara()
    for k in ("Galiçya", "Bükreş", "Selanik", "Çanakkale", "Sarıkamış", "Kut", "Kudüs", "Süveyş", "Medine"): h.numara(*C[k], r=24)
    return h.sahne(110)

def kafkas():  # Erzurum'dan Sarıkamış'a kırmızı saldırı oku; Kars, Batum halkalı
    h = Harita((36.5, 38.2, 46.5, 43.2), 1600).kara()
    h.ok([C["Erzurum"], (41.9, 40.15), (42.38, 40.3)], renk=SAL, sw=9)
    for k in ("Erzurum", "Sarıkamış", "Kars", "Batum"): h.numara(*C[k])
    return h.sahne(110)

def kanal():  # Kudüs'ten Sina çölü üzerinden Süveyş'e kırmızı ok
    h = Harita((28.5, 27.5, 37.5, 34.0), 1600).kara()
    h.ok([C["Kudüs"], C["Gazze"], (33.4, 30.7), (32.85, 30.15)], renk=SAL, sw=9)
    for k in ("Kudüs", "Süveyş", "Kahire"): h.numara(*C[k])
    return h.sahne(110)

def irak():  # Basra'dan Kut'a kesik mavi (karşı taraf ilerleyişi) ok
    h = Harita((39.5, 28.5, 50.5, 37.8), 1600).kara()
    h.ok([C["Basra"], (46.8, 31.2), (46.05, 32.2)], renk=ING, sw=9, kesik=True)
    for k in ("Basra", "Kut", "Bağdat", "Musul"): h.numara(*C[k])
    return h.sahne(110)

def bogaz_ikmal():  # Malta'dan Ege'ye, Boğazlardan Karadeniz'e Odessa'ya uzanan kesik mavi yol
    h = Harita((10.0, 33.5, 42.0, 49.0), 1600).kara()
    h.ok([C["Malta"], (22.0, 36.0), (25.6, 38.8), (26.2, 40.0), C["Çanakkale"], (28.0, 40.7), C["İstanbul"], (29.6, 42.6), C["Odessa"]], renk=ING, sw=7, kesik=True)
    for k in ("Çanakkale", "İstanbul", "Odessa"): h.numara(*C[k])
    return h.sahne(110)

def hicaz():  # Şam-Medine demiryolu (koyu çizgi); Mekke ve San'a halkalı
    h = Harita((32.0, 12.0, 52.0, 35.0), 1600).kara()
    h.ok([C["Şam"], (36.1, 30.0), (37.0, 28.4), (38.0, 26.6), C["Medine"]], renk="#3A3A3A", sw=8, bas=0)
    for k in ("Şam", "Medine", "Mekke", "Sana"): h.numara(*C[k])
    return h.sahne(110)

def cephe_mektup():  # siperde asker; sağda boş mektup kâğıdı (metin alanı)
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E8E4DA", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(parca("cephe_siper", 380, ZY, genislik=700), parca("osmanli_asker", 420, ZY - 40, yukseklik=430))
    s.ekle(kutu(820, 90, 700, 760, "#FBF5E4", P["kahve"], 10, 3)); s.etiket_bandi(850, 120, 640, 700)
    return s

def tabya():  # kıyıda kale surları üstünde top ve asker, denizde zırhlılar; üstte boş bant
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY - 200, "#E3ECF2", sw=0), rect(0, ZY - 200, 1600, 320, P["deniz"], sw=0))
    s.ekle(f'<path d="M0,{ZY-260} L640,{ZY-260} L760,1000 L0,1000 Z" fill="#C9B58E" {kontur(3)}/>')
    s.ekle(parca("kale_surlari", 300, ZY - 230, genislik=520), parca("top", 470, ZY - 330, yukseklik=170), parca("osmanli_asker", 200, ZY - 330, yukseklik=280))
    s.ekle(zirhli(1100, ZY - 120, 380), zirhli(1420, ZY - 60, 300))
    s.ekle(kutu(820, 60, 700, 130, "#FFFFFF", KOYU, 12)); s.etiket_bandi(830, 70, 680, 110)
    return s

def iki_gemi():  # boğazda iki zırhlı, arkada şehir silueti (cami); üstte boş bant
    s = Sahne(1600, 1000); ZY = 760
    s.ekle(rect(0, 0, 1600, ZY, "#EAF0F5", sw=0), rect(0, ZY, 1600, 240, P["deniz"], sw=0))
    s.ekle(f'<path d="M0,{ZY} L0,{ZY-90} L520,{ZY-120} L900,{ZY-80} L1600,{ZY-110} L1600,{ZY} Z" fill="#B8C4B0" {kontur(2)}/>')
    s.ekle(parca("cami_dis", 300, ZY - 100, yukseklik=280))
    s.ekle(zirhli(760, ZY + 70, 460), zirhli(1250, ZY + 120, 380))
    s.ekle(kutu(600, 50, 940, 130, "#FFFFFF", KOYU, 12)); s.etiket_bandi(610, 60, 920, 110)
    return s

def tren_sevk():  # karargâh çadırı, askerler ve yardım kolisi; iki boş bant
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#EEF1E8", sw=0), zemin_seridi(1600, ZY, 120, renk=P["yer_gri"]))
    s.ekle(parca("cadir_karargah", 430, ZY, yukseklik=420), parca("osmanli_asker", 1000, ZY + 20, yukseklik=340), parca("osmanli_asker", 1180, ZY + 20, yukseklik=330))
    s.ekle(parca("yardim_kolisi", 1400, ZY + 20, yukseklik=150))
    s.ekle(kutu(60, 50, 700, 120, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 60, 680, 100)
    s.ekle(kutu(840, 50, 700, 120, "#FFFFFF", KOYU, 12)); s.etiket_bandi(850, 60, 680, 100)
    return s

def kagni_cephane():  # top mermisi taşıyan kağnı ve yanında yürüyen kadın (cephe gerisi)
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#F2ECDD", sw=0), zemin_seridi(1600, ZY, 120, renk=P["kahve"]))
    s.ekle(f'<path d="M0,{ZY-120} Q400,{ZY-260} 800,{ZY-150} T1600,{ZY-170} V{ZY} H0 Z" fill="#D8CDA9" {kontur(2)}/>')
    s.ekle(parca("kagni", 700, ZY, genislik=760))
    for i in range(3): s.ekle(parca("top_mermisi", 620 + i * 70, ZY - 250, yukseklik=120))
    s.ekle(parca("nine_yan_duz", 1250, ZY, yukseklik=420, ayna=True))
    return s

OZEL = [(cepheler_tum, "Dokuz cephe noktasında boş halka: Galiçya, Bükreş, Selanik, Çanakkale, Sarıkamış, Kut, Kudüs, Süveyş, Medine", "Harita"),
        (kafkas, "Kafkas: Erzurum→Sarıkamış kırmızı ok; Erzurum, Sarıkamış, Kars, Batum halkalı", "Harita"),
        (kanal, "Kanal: Kudüs→Sina→Süveyş kırmızı ok; Kudüs, Süveyş, Kahire halkalı", "Harita"),
        (irak, "Irak: Basra→Kut kesik mavi ok; Basra, Kut, Bağdat, Musul halkalı", "Harita"),
        (bogaz_ikmal, "Malta→Ege→Boğazlar→Odessa kesik mavi yol; Çanakkale, İstanbul, Odessa halkalı", "Harita"),
        (hicaz, "Şam-Medine demiryolu; Şam, Medine, Mekke, San'a halkalı", "Harita"),
        (cephe_mektup, "Siperde asker, boş mektup kâğıdı", "Sahne / şema"),
        (tabya, "Kıyı tabyası: sur, top, asker; denizde iki zırhlı; boş bant", "Sahne / şema"),
        (iki_gemi, "Boğazda iki zırhlı, şehir silueti; boş bant", "Sahne / şema"),
        (tren_sevk, "Karargâh çadırı, askerler, yardım kolisi; iki boş bant", "Sahne / şema"),
        (kagni_cephane, "Top mermisi taşıyan kağnı, yanında yürüyen kadın", "Sahne / şema")]
SABLON = [(merdiven, dict(n=4), "Basamak şeması 4"), (zaman_bos, dict(n=5, isaretli=3), "Zaman şeridi 5 (3. kesikli)"),
          (bos_tablo, dict(satir=4, sutun=3), "Tablo 4×3"), (bos_kavram, dict(n=6), "Kavram haritası 6"),
          (bos_eslestir, dict(n=4, m=4), "Eşleştirme 4+4"), (belge, dict(tur="eski"), "Eski belge")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("2", OZEL, SABLON, ILK))
