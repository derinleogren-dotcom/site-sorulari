"""İTA.8.2.6 görselleri: Misakımillî'nin kabulü ve TBMM'nin açılışı; ulusal egemenlik ve tam bağımsızlık. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA826"
S = dict(SEHIR, Batum=(41.64, 41.65), Ardahan=(42.70, 41.11), Gümülcine=(25.40, 41.12), Hatay=(36.16, 36.20))

def misak_harita():  # bugünkü Türkiye vurgulu; sınır dışında kalan Misakımillî konuları numara halkalı
    h = Harita((22.5, 34.0, 46.0, 43.5), 1600).ulkeler(renk={"TUR": "#F3D9DF"})
    for k in ("Batum", "Musul", "Gümülcine", "Hatay", "Kars"): h.numara(*S[k])
    return h.sahne(110)

def meclis_acilis():  # ilk meclis binası önünde bayrak, halk ve askerler (açılış günü)
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(parca("eski_meclis", 800, ZY - 30, genislik=1050), bayrak(130, 140, 170, direk=ZY - 120), bayrak(1300, 140, 170, direk=ZY - 120))
    for ad, x in (("osmanli_asker", 280), ("dede_on_duz", 430), ("nine_on_duz", 1170), ("ciftci_on_duz", 1320)):
        s.ekle(parca(ad, x, ZY + 50, yukseklik=330))
    return s

def tasinma():  # İstanbul'daki meclis binası → Ankara'daki ilk meclis (ok)
    s, k = iki_panel(1600, 900)
    (x, y, w, h), (x2, y2, w2, h2) = k
    s.ekle(parca("kongre_bina", x + w / 2, y + h - 40, genislik=w - 80), parca("eski_meclis", x2 + w2 / 2, y2 + h2 - 40, genislik=w2 - 80))
    return s

def meclis_icerde(): return meclis_ic(balonlu=True)

def egemenlik_terazi(): return terazi(egim=10)

def sandik_halk():  # seçim: sandık başında sırayla oy veren halk (ulusal egemenlik)
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F3EEE3", sw=0), zemin_seridi(1600, ZY, 100, renk=P["ahsap"]))
    s.ekle(rect(260, 560, 320, 30, P["kahve"], sw=3), rect(290, 590, 24, ZY - 590, P["kahve"]), rect(526, 590, 24, ZY - 590, P["kahve"]))
    s.ekle(rect(330, 400, 180, 160, "#C9A96E", sw=3), rect(380, 395, 80, 12, "#3A3A3A", sw=0))
    for i, ad in enumerate(("dede_yan_duz", "ciftci_yan_duz", "esnaf_yan_duz", "baba_yan_duz", "nine_yan_duz")):
        s.ekle(parca(ad, 720 + i * 180, ZY + 20, yukseklik=430, ayna=True))
    return s

OZEL = [misak_harita, meclis_acilis, tasinma, meclis_icerde, egemenlik_terazi, sandik_halk]
SABLON = [(belge, dict(tur="resmi")), (bos_kavram, dict(n=6)), (bos_venn, {}), (bos_tablo, dict(satir=3, sutun=3, ikonlar=["eski_meclis", "kongre_bina", "bayrak_dizisi"])),
          (ogrenciler_balonlu, dict(kisiler=["emre", "zeynep", "can"])), (bos_kartlar, dict(n=4)), (bos_agac, {}), (bos_eslestir, dict(n=4, m=4)),
          (yakinsak, dict(n=4)), (zaman_bos, dict(n=5, isaretli=2)), (iraksak, dict(n=3))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
