"""İTA.8.2.4 ek görseller (V18–V35): soru yazımı hattı. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz/betikler")
from ink_ortak import *
ILK = 18
C = dict(SEHIR, Ayvalık=(26.69, 39.31), Ödemiş=(27.97, 38.23), Aydın=(27.84, 37.85), Alaşehir=(28.52, 38.35), Salihli=(28.14, 38.48),
         Nazilli=(28.32, 37.91), Soma=(27.61, 39.19), Akhisar=(27.84, 38.92), Manisa=(27.43, 38.61))
MAVI, TURUNCU = "#2f6496", "#b0640f"

def bati_sekiz():  # Batı Anadolu: sekiz direniş noktasında boş halka
    h = Harita((25.9, 37.4, 29.4, 39.8), 1600).kara()
    for k in ("Ayvalık", "Soma", "Akhisar", "Salihli", "Ödemiş", "Aydın", "Nazilli", "İzmir"): h.numara(*C[k], r=26)
    return h.sahne(110)

def cepheler_tr():  # Türkiye: Batı, Güney ve Doğu direniş noktaları halkalı
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("Ayvalık", "İzmir", "Adana", "Maraş", "Urfa", "Kars"): h.numara(*C[k], r=24)
    return h.sahne(110)

def yunan_ilerleme():  # İzmir'den kuzeye, doğuya ve güneye kesik mavi oklar; beş yer halkalı
    h = Harita((25.9, 37.4, 29.0, 39.8), 1600).kara()
    for hedef in ("Manisa", "Ayvalık", "Aydın"):
        x0, y0 = C["İzmir"]; x1, y1 = C[hedef]
        h.ok([(x0 + (x1 - x0) * 0.15, y0 + (y1 - y0) * 0.15), (x0 + (x1 - x0) * 0.82, y0 + (y1 - y0) * 0.82)], renk=MAVI, sw=7, kesik=True)
    for k in ("İzmir", "Manisa", "Ayvalık", "Aydın", "Ödemiş"): h.numara(*C[k])
    return h.sahne(110)

def bati_kongre():  # Batı Anadolu kongre şehirleri halkalı, İzmir turuncu nokta
    h = Harita((25.9, 37.4, 29.4, 40.2), 1600).kara()
    h.nokta(*C["İzmir"], r=22, fill=TURUNCU)
    for k in ("Balıkesir", "Alaşehir", "Nazilli"): h.numara(*C[k])
    return h.sahne(110)

def dag_gonullu():  # dağ eteğinde toplanan silahlı gönüllüler; üstte boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E6ECEF", sw=0), parca("dag", 1150, ZY - 20, genislik=900, opak=0.7), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    for x, ad, ay, hh in ((260, "ciftci_yan_duz", False, 400), (450, "osmanli_asker", False, 430), (640, "dede_yan_duz", False, 390), (830, "esnaf_yan_duz", True, 400)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=hh, ayna=ay))
    s.ekle(kutu(60, 40, 1480, 130, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 50, 1460, 110)
    return s

def kale_savunma():  # şehir kalesi önünde savunmaya hazırlanan halk; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EDE6DA", sw=0), parca("kale_surlari", 1000, ZY, genislik=1100), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    for x, ad, ay in ((180, "osmanli_asker", False), (340, "ciftci_yan_duz", False), (500, "anne_yan_duz", False)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=380, ayna=ay))
    s.ekle(kutu(60, 40, 820, 150, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 50, 800, 130)
    return s

def kadin_kagni_bant():  # kağnıyla cephane taşıyan kadınlar; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E9EEF0", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("kagni", 480, ZY + 10, yukseklik=330), parca("top_mermisi", 1350, ZY, yukseklik=160))
    s.ekle(parca("anne_yan_duz", 900, ZY + 20, yukseklik=400, ayna=True), parca("nine_yan_duz", 1080, ZY + 20, yukseklik=380, ayna=True))
    s.ekle(kutu(60, 40, 1480, 130, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 50, 1460, 110)
    return s

def kahve_haber():  # köy kahvesinde gazete okuyan dede ve dinleyenler; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F1EBE1", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(520, ZY - 230, 560, 34, P["ahsap"]), rect(560, ZY - 196, 26, 196, P["ahsap"]), rect(1014, ZY - 196, 26, 196, P["ahsap"]))
    s.ekle(parca("cay_takimi", 800, ZY - 230, yukseklik=110), parca("gazete", 660, ZY - 230, yukseklik=90))
    s.ekle(parca("dede_yan_oturan", 380, ZY + 10, yukseklik=360), parca("esnaf_yan_oturan", 1220, ZY + 10, yukseklik=360, ayna=True), parca("ciftci_yan_duz", 1420, ZY + 20, yukseklik=400, ayna=True))
    s.ekle(kutu(60, 40, 1480, 150, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 50, 1460, 130)
    return s

def karargah_bant():  # cephe karargâhı çadırı, nöbetçi; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E8ECE4", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("cadir_karargah", 520, ZY, genislik=700), parca("osmanli_asker", 1100, ZY + 20, yukseklik=420, ayna=True), bayrak(1300, ZY - 420, 150, direk=420))
    s.ekle(kutu(60, 40, 1480, 130, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 50, 1460, 110)
    return s

def duzenli_sira():  # düzenli ordu: sıra hâlinde askerler, bayrak; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E6EAF0", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]), bayrak(140, ZY - 520, 170, direk=520))
    for i in range(6): s.ekle(parca("osmanli_asker", 440 + i * 190, ZY + 20, yukseklik=430))
    s.ekle(kutu(360, 40, 1180, 130, "#FFFFFF", KOYU, 12)); s.etiket_bandi(370, 50, 1160, 110)
    return s

def siper_bant():  # cephe siperi ve asker; boş bant
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E4E8EA", sw=0), parca("cephe_siper", 800, ZY + 40, genislik=1500), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("osmanli_asker", 1350, ZY + 20, yukseklik=420, ayna=True))
    s.ekle(kutu(60, 40, 1100, 130, "#FFFFFF", KOYU, 12)); s.etiket_bandi(70, 50, 1080, 110)
    return s

def gazete(): return belge(tur="gazete")
def terazi_duz(): return terazi(egim=0)

OZEL = [(bati_sekiz, "Batı Anadolu: Ayvalık, Soma, Akhisar, Salihli, Ödemiş, Aydın, Nazilli, İzmir halkalı", "Harita"),
        (cepheler_tr, "Türkiye: Ayvalık, İzmir, Adana, Maraş, Urfa, Kars halkalı", "Harita"),
        (yunan_ilerleme, "İzmir'den Manisa, Ayvalık ve Aydın'a kesik mavi oklar; İzmir, Manisa, Ayvalık, Aydın, Ödemiş halkalı", "Harita"),
        (bati_kongre, "Batı Anadolu kongre şehirleri: Balıkesir, Alaşehir, Nazilli halkalı; İzmir turuncu nokta", "Harita"),
        (dag_gonullu, "Dağ eteğinde toplanan gönüllüler; boş bant", "Sahne / şema"),
        (kale_savunma, "Kale önünde savunmaya hazırlanan halk; boş bant", "Sahne / şema"),
        (kadin_kagni_bant, "Kağnıyla cephane taşıyan kadınlar; boş bant", "Sahne / şema"),
        (kahve_haber, "Köy kahvesinde gazete, dinleyenler; boş bant", "Sahne / şema"),
        (karargah_bant, "Cephe karargâhı çadırı, nöbetçi, bayrak; boş bant", "Sahne / şema"),
        (duzenli_sira, "Sıra hâlinde düzenli askerler ve bayrak; boş bant", "Sahne / şema"),
        (siper_bant, "Cephe siperi ve asker; boş bant", "Sahne / şema"),
        (terazi_duz, "Dengede terazi, iki boş kefe etiketi", "Sahne / şema")]
SABLON = [(merdiven, dict(n=5), "Basamak şeması 5"), (zaman_bos, dict(n=6, isaretli=2), "Zaman şeridi 6"),
          (bos_kartlar, dict(n=6), "Kart 6"), (bos_kavram, dict(n=5), "Kavram haritası 5"),
          (bos_eslestir, dict(n=3, m=4), "Eşleştirme 3+4"), (belge, dict(tur="gazete"), "Gazete")]
if __name__ == "__main__":
    import arac; print(arac.ek_uret("4", OZEL, SABLON, ILK))
