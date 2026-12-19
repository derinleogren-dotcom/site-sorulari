"""İTA.8.2.8 ek görseller (V18–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8/ITA.8.2.7")
from ink_ortak import *
from ek_sahneler import meclis_bant, gazete_bant, cami_bant, karargah_bant, koy_bant, ajans_bant
ILK = 18
C = dict(SEHIR, Sarıkamış=(42.59, 40.33))

def sevr_bes():  # Türkiye: Edirne, İzmir, Antalya, Adana, Erzurum halkalı; Ankara nokta
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("Edirne", "İzmir", "Antalya", "Adana", "Erzurum"): h.numara(*C[k], r=24)
    h.nokta(*C["Ankara"], r=16, fill=ANA); return h.sahne(110)

def bogazlar():  # Marmara: boğazlar bölgesi taralı; Çanakkale, İstanbul, Edirne halkalı
    h = Harita((25.6, 38.9, 31.0, 42.1), 1600).kara()
    h.bolge([(26.1, 40.0), (27.0, 40.0), (29.0, 40.4), (29.9, 40.8), (29.4, 41.25), (28.0, 41.1), (26.6, 40.6)], "#9a7b00", opacity=0.45)
    for k in ("Çanakkale", "İstanbul", "Edirne"): h.numara(*C[k], r=26)
    return h.sahne(110)

def cephe_dort():  # Türkiye: İnönü, Sakarya, Kars, Antep halkalı
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("İnönü", "Sakarya", "Kars", "Antep"): h.numara(*C[k], r=24)
    return h.sahne(110)

def dogu_uc():  # Doğu: Erzurum, Sarıkamış, Kars, Gümrü halkalı
    h = Harita((38.5, 38.2, 45.5, 41.9), 1600).kara()
    for k in ("Erzurum", "Sarıkamış", "Kars", "Gümrü"): h.numara(*C[k], r=26)
    return h.sahne(110)

OZEL = [(sevr_bes, "Türkiye: Edirne, İzmir, Antalya, Adana, Erzurum halkalı; Ankara nokta", "Harita"),
        (bogazlar, "Marmara: Boğazlar bölgesi taralı; Çanakkale, İstanbul, Edirne halkalı", "Harita"),
        (cephe_dort, "Türkiye: İnönü, Sakarya, Kars, Antep halkalı", "Harita"),
        (dogu_uc, "Doğu: Erzurum, Sarıkamış, Kars, Gümrü halkalı", "Harita"),
        (meclis_bant, "Meclis binası önünde iki kişi; boş bant", "Sahne / şema"),
        (gazete_bant, "Masada gazeteler; boş bant", "Sahne / şema"),
        (cami_bant, "Cami önünde toplanan halk (miting); boş bant", "Sahne / şema"),
        (karargah_bant, "Karargâh çadırı önünde askerler; boş bant", "Sahne / şema"),
        (koy_bant, "Köy evleri önünde köylüler; boş bant", "Sahne / şema"),
        (ajans_bant, "Telgraf ve gazete başında görevli; boş bant", "Sahne / şema")]
SABLON = [(merdiven, dict(n=5), "Basamak 5"), (zaman_bos, dict(n=6, isaretli=3), "Zaman şeridi 6"), (bos_kartlar, dict(n=6), "Kart 6"),
          (bos_eslestir, dict(n=3, m=3), "Eşleştirme 3+3"), (belge, dict(tur="eski"), "Eski belge"),
          (ogrenciler_balonlu, dict(kisiler=["elif", "ali", "defne"]), "Balon 3"), (bos_kavram, dict(n=6), "Kavram 6"), (yakinsak, dict(n=4), "Yakınsak 4")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("8", OZEL, SABLON, ILK))
