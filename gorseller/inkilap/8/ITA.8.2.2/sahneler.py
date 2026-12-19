"""İTA.8.2.2 görselleri: Birinci Dünya Savaşı'nda Osmanlı Devleti'nin durumu (cepheler). Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA822"
C = dict(Sarıkamış=(42.59, 40.33), Süveyş=(32.55, 29.97), Kut=(45.75, 32.50), Medine=(39.61, 24.47), Kudüs=(35.21, 31.77),
         Çanakkale=SEHIR["Çanakkale"], Galiçya=(24.03, 49.84), Bükreş=(26.10, 44.43), Selanik=SEHIR["Selanik"], İstanbul=SEHIR["İstanbul"], Bağdat=(44.36, 33.31))
SAL, SAV, YAR = "#C8102E", "#2f6496", "#4d7d2a"

def cepheler_renkli():  # Orta Doğu cepheleri: saldırı (kırmızı), savunma (mavi) noktaları + numara halkası
    h = Harita((24.5, 21.0, 50.0, 43.5), 1500).kara()
    for k in ("Sarıkamış", "Süveyş"): h.nokta(*C[k], r=24, fill=SAL)
    for k in ("Çanakkale", "Kut", "Kudüs", "Medine"): h.nokta(*C[k], r=24, fill=SAV)
    return h.sahne(110)

def cepheler_bos():  # aynı alan, numara halkaları
    h = Harita((24.5, 21.0, 50.0, 43.5), 1500).kara()
    for k in ("Sarıkamış", "Süveyş", "Çanakkale", "Kut", "Kudüs", "Medine"): h.numara(*C[k])
    return h.sahne(110)

def yardim_cepheleri():  # Avrupa'daki yardım cepheleri: İstanbul'dan Galiçya, Romanya, Makedonya'ya oklar
    h = Harita((17.0, 37.5, 33.0, 52.0), 1600).kara()
    for k in ("Galiçya", "Bükreş", "Selanik"): h.nokta(*C[k], r=24, fill=YAR); h.ok([C["İstanbul"], C[k]], renk=YAR, sw=6, kesik=True)
    h.numara(*C["İstanbul"]); return h.sahne(110)

def bogaz_mayin():  # Çanakkale Boğazı yakın: Erenköy koyunda mayın hattı, boğaz girişinde zırhlılar (simge)
    h = Harita((26.05, 39.92, 26.75, 40.42), 1600).ulkeler(veri="ne_10m_admin_0_countries_tur")
    for i in range(11): h.nokta(26.29 + i * 0.008, 40.035 + i * 0.0045, r=8, fill="#3A3A3A")
    s = h.sahne(110)
    for lo, la in ((26.10, 40.07), (26.11, 39.965)): x, y = h.xy(lo, la); s.ekle(zirhli(x, y, 240))
    return s

def sarikamis():  # karlı dağda yürüyen askerler
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, 1000, "#DCE6EE", sw=0))
    s.ekle(f'<path d="M0,620 L260,300 L470,560 L760,200 L1080,580 L1300,360 L1600,640 V1000 H0 Z" fill="#C9D3DC" {kontur(3)}/>')
    s.ekle(f'<path d="M180,400 L260,300 L340,400 Q300,380 260,410 Q220,380 180,400 Z M680,300 L760,200 L840,300 Q800,280 760,310 Q720,280 680,300 Z M1230,450 L1300,360 L1370,450 Q1330,430 1300,460 Q1270,430 1230,450 Z" fill="#FFFFFF" {kontur(2.5)}/>')
    s.ekle(f'<path d="M0,780 Q800,700 1600,800 V1000 H0 Z" fill="#FFFFFF" {kontur(3)}/>')
    for i, x in enumerate((420, 640, 860, 1080)): s.ekle(parca("osmanli_asker", x, 900 - i * 14, yukseklik=300 - i * 15))
    import random; random.seed(4)
    for _ in range(90): s.ekle(circle(random.uniform(0, 1600), random.uniform(0, 1000), random.uniform(4, 9), "#FFFFFF", sw=0))
    return s

def col():  # çöl cephesi: kum tepeleri, çadır, asker, sıcak güneş
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#FFF4D6", sw=0), circle(1350, 170, 90, P["sari"], sw=0))
    s.ekle(f'<path d="M0,620 Q300,520 600,620 T1200,600 T1600,610 V1000 H0 Z" fill="#EBCB8B" {kontur(3)}/>', f'<path d="M0,780 Q400,700 800,790 T1600,770 V1000 H0 Z" fill="#E2B970" {kontur(3)}/>')
    s.ekle(parca("cadir_karargah", 450, 800, yukseklik=360), parca("osmanli_asker", 900, 900, yukseklik=360), parca("osmanli_asker", 1080, 880, yukseklik=330))
    return s

def cephe_sayisi(yol):  # cephe türlerine göre sayı (saldırı 2, savunma 4, yardım 3)
    cubuk_grafik([2, 4, 3], yol, renkler=[SAL, SAV, YAR], ylim=(0, 5), adim=1)

OZEL = [cepheler_renkli, cepheler_bos, yardim_cepheleri, bogaz_mayin, sarikamis, col, cephe_sayisi]
SABLON = [(iraksak, dict(n=4)), (yakinsak, dict(n=3)), (uc_panel, {}), (ogrenciler_balonlu, dict(kisiler=["zeynep", "ali", "can"])),
          (bos_kartlar, dict(n=6)), (bos_eslestir, dict(n=3, m=3)), (bos_tablo, dict(satir=3, sutun=4, ikonlar=["top", "kale_surlari", "osmanli_asker"])),
          (bos_agac, {}), (belge, dict(tur="telgraf")), (zaman_bos, dict(n=6, isaretli=2)), (bos_kavram, dict(n=4))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
