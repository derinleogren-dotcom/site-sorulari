"""İTA.8.3.1 görselleri: Doğu ve Güney cephelerinde gelişmeler. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA831"
S = dict(SEHIR, Sarıkamış=(42.59, 40.33), Ardahan=(42.70, 41.11))

def dogu_harita():  # Erzurum → Sarıkamış → Kars → Gümrü ilerleyişi
    h = Harita((39.5, 38.8, 46.0, 42.0), 1600).kara()
    h.ok([S["Erzurum"], (42.0, 40.1), S["Sarıkamış"], S["Kars"], S["Gümrü"]], renk=ANA)
    for k in ("Erzurum", "Sarıkamış", "Kars", "Gümrü", "Ardahan"): h.numara(*S[k], r=22)
    return h.sahne(110)

def guney_harita():  # Güney: Adana, Antep, Maraş, Urfa, Hatay halkaları
    h = Harita((33.8, 35.6, 40.2, 38.4), 1600).kara()
    for k in ("Adana", "Antep", "Maraş", "Urfa", "Hatay"): h.numara(*S[k])
    return h.sahne(110)

def sehir_savunma():  # sur içinde şehir savunması: surlar, bayrak, halk ve gönüllü
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F3ECE0", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("kale_surlari", 800, ZY - 60, genislik=1500), bayrak(760, 60, 180, direk=330))
    for ad, x, ay in (("ciftci_yan_duz", 300, False), ("osmanli_asker", 480, False), ("anne_yan_duz", 1120, True), ("esnaf_yan_gosteren", 1300, True)):
        s.ekle(parca(ad, x, ZY + 40, yukseklik=360, ayna=ay))
    return s

def unvanlar(): return madalya(3)

def gumru_masa(): return masa_iki_taraf()

def kars_kale():  # karlı dağlar önünde kale, yürüyen asker birliği
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#DFE7EE", sw=0), f'<path d="M0,500 L300,250 L600,480 L950,200 L1300,470 L1600,300 V{ZY} H0 Z" fill="#C9D3DC" {kontur(2.5)}/>')
    s.ekle(f'<path d="M0,{ZY-120} Q800,{ZY-200} 1600,{ZY-110} V1000 H0 Z" fill="#FFFFFF" {kontur(3)}/>')
    s.ekle(parca("kale_surlari", 1150, ZY - 140, yukseklik=330))
    for i in range(4): s.ekle(parca("osmanli_asker", 180 + i * 150, ZY + 40 - i * 8, yukseklik=300 - i * 10))
    return s

OZEL = [dogu_harita, guney_harita, sehir_savunma, unvanlar, gumru_masa, kars_kale]
SABLON = [(belge, dict(tur="resmi")), (iraksak, dict(n=3)), (bos_venn, {}), (bos_tablo, dict(satir=3, sutun=4, ikonlar=["kale_surlari", "osmanli_asker", "bayrak_dizisi"])),
          (ogrenciler_balonlu, dict(kisiler=["can", "elif", "ali"])), (bos_kartlar, dict(n=4)), (bos_agac, {}), (bos_eslestir, dict(n=3, m=3)),
          (zaman_bos, dict(n=5, isaretli=3)), (bos_kavram, dict(n=4)), (yakinsak, dict(n=3))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
