"""İTA.8.2.7 ek görseller (V18–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
from ink_ortak import *
ILK = 18
C = dict(SEHIR, Biga=(27.23, 40.23), Denizli=(29.09, 37.78), Hendek=(30.75, 40.80), Bolu=(31.61, 40.74), Yozgat=(34.80, 39.82), Zile=(35.89, 40.30))
MAVI = "#2f6496"

def bati_uc():  # Batı Anadolu: Biga, Kütahya, Denizli halkalı; Ankara nokta
    h = Harita((25.8, 36.6, 33.6, 41.4), 1600).kara()
    for k in ("Biga", "Kütahya", "Denizli"): h.numara(*C[k], r=26)
    h.nokta(*C["Ankara"], r=18, fill=ANA); return h.sahne(110)

def azinlik_harita():  # Türkiye: Samsun, Trabzon, Maraş, Kars halkalı
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("Samsun", "Trabzon", "Maraş", "Kars"): h.numara(*C[k], r=24)
    return h.sahne(110)

def marmara_hat():  # İstanbul, Hendek, Bolu, Ankara halkalı; İstanbul'dan doğuya kesik ok
    h = Harita((27.8, 38.6, 34.2, 41.7), 1600).kara()
    x0, y0 = C["İstanbul"]; x1, y1 = C["Hendek"]
    h.ok([(x0 + 0.3, y0 - 0.02), (x1 - 0.3, y1 + 0.02)], renk=MAVI, sw=6, kesik=True)
    for k in ("İstanbul", "Hendek", "Bolu", "Ankara"): h.numara(*C[k], r=26)
    return h.sahne(110)

def orta_anadolu():  # Ankara, Yozgat, Zile, Konya halkalı
    h = Harita((30.5, 36.6, 38.0, 41.6), 1600).kara()
    for k in ("Ankara", "Yozgat", "Zile", "Konya"): h.numara(*C[k], r=26)
    return h.sahne(110)

def _bant(s, x=60, w=1480, h=130):
    s.ekle(kutu(x, 40, w, h, "#FFFFFF", KOYU, 12)); s.etiket_bandi(x + 10, 50, w - 20, h - 20)

def _oda(renk="#EFE9DF"):
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, renk, sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"])); return s, ZY

def meclis_bant():  # meclis binası önünde iki milletvekili; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), parca("eski_meclis", 800, ZY - 20, genislik=800), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    for x, ad, ay in ((200, "baba_yan_duz", False), (1400, "esnaf_yan_duz", True)): s.ekle(parca(ad, x, ZY + 20, yukseklik=380, ayna=ay))
    _bant(s); return s

def ajans_bant():  # telgraf başında görevli ve haber yazan kişi; boş bant
    s, ZY = _oda()
    s.ekle(rect(420, ZY - 250, 760, 34, P["ahsap"]), rect(460, ZY - 216, 26, 216, P["ahsap"]), rect(1114, ZY - 216, 26, 216, P["ahsap"]))
    s.ekle(parca("telgraf", 650, ZY - 250, yukseklik=150), parca("gazete", 960, ZY - 250, yukseklik=120), parca("esnaf_yan_oturan", 300, ZY + 10, yukseklik=360))
    _bant(s); return s

def gazete_bant():  # masada gazete yığını ve kalem; boş bant
    s, ZY = _oda("#F3EEE6")
    s.ekle(rect(300, ZY - 290, 1000, 40, P["ahsap"]), rect(340, ZY - 250, 30, 250, P["ahsap"]), rect(1230, ZY - 250, 30, 250, P["ahsap"]))
    s.ekle(parca("gazete", 620, ZY - 290, yukseklik=170), parca("gazete", 860, ZY - 290, yukseklik=140), parca("hat_kalem", 1080, ZY - 290, yukseklik=110))
    _bant(s); return s

def mahkeme_bant():  # kürsü ardında üç yargıç, iki yanda asker; boş bant
    s = Sahne(1600, 1000); ZY = 920
    s.ekle(rect(0, 0, 1600, ZY, "#EFE7D8", sw=0), zemin_seridi(1600, ZY, 80, renk=P["kahve"]))
    for i, ad in enumerate(("baba_on_duz", "dede_on_duz", "ogrt_e_on_duz")): s.ekle(parca(ad, 500 + i * 300, 760, yukseklik=420))
    s.ekle(rect(300, 600, 1000, 320, P["ahsap"], sw=4), rect(280, 580, 1040, 40, P["kahve"], sw=3))
    for x, ay in ((130, False), (1470, True)): s.ekle(parca("osmanli_asker", x, ZY + 20, yukseklik=400, ayna=ay))
    _bant(s); return s

def cami_bant():  # cami önünde toplanan halk; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E9EEF1", sw=0), parca("cami_dis", 800, ZY - 30, genislik=900, opak=0.85), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    for x, ad, ay in ((140, "dede_yan_duz", False), (280, "ciftci_yan_duz", False), (1320, "esnaf_yan_duz", True), (1460, "nine_yan_duz", True)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=360, ayna=ay))
    _bant(s); return s

def karargah_bant():  # karargâh çadırı önünde askerler; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E8ECE4", sw=0), parca("cadir_karargah", 800, ZY - 20, genislik=700), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    for x, ay in ((200, False), (360, False), (1240, True), (1400, True)): s.ekle(parca("osmanli_asker", x, ZY + 20, yukseklik=400, ayna=ay))
    _bant(s); return s

def koy_bant():  # köy evleri önünde tedirgin köylüler; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EDF0E6", sw=0), parca("koy_evi", 520, ZY - 20, genislik=560), parca("ahsap_ev", 1100, ZY - 20, genislik=520), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    for x, ad, ay in ((140, "ciftci_yan_duz", False), (1460, "nine_yan_duz", True)): s.ekle(parca(ad, x, ZY + 20, yukseklik=360, ayna=ay))
    _bant(s); return s

OZEL = [(bati_uc, "Batı Anadolu: Biga, Kütahya, Denizli halkalı; Ankara nokta", "Harita"),
        (azinlik_harita, "Türkiye: Samsun, Trabzon, Maraş, Kars halkalı", "Harita"),
        (marmara_hat, "İstanbul, Hendek, Bolu, Ankara halkalı; İstanbul'dan kesik ok", "Harita"),
        (orta_anadolu, "Ankara, Yozgat, Zile, Konya halkalı", "Harita"),
        (meclis_bant, "Meclis binası önünde iki kişi; boş bant", "Sahne / şema"),
        (ajans_bant, "Telgraf ve gazete başında görevli; boş bant", "Sahne / şema"),
        (gazete_bant, "Masada gazeteler; boş bant", "Sahne / şema"),
        (mahkeme_bant, "Mahkeme kürsüsü, yargıçlar, askerler; boş bant", "Sahne / şema"),
        (cami_bant, "Cami önünde halk; boş bant", "Sahne / şema"),
        (karargah_bant, "Karargâh çadırı önünde askerler; boş bant", "Sahne / şema"),
        (koy_bant, "Köy evleri önünde köylüler; boş bant", "Sahne / şema")]
SABLON = [(merdiven, dict(n=5), "Basamak 5"), (zaman_bos, dict(n=6, isaretli=3), "Zaman şeridi 6"), (bos_kartlar, dict(n=6), "Kart 6"),
          (bos_eslestir, dict(n=4, m=4), "Eşleştirme 4+4"), (belge, dict(tur="eski"), "Eski belge"),
          (ogrenciler_balonlu, dict(kisiler=["emre", "zeynep", "can"]), "Balon 3"), (bos_kavram, dict(n=6), "Kavram 6")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("7", OZEL, SABLON, ILK))
