"""İTA.8.2.4 görselleri: Kuvâ-yı Millîye'nin oluşum süreci ve sonrası. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA824"
S = dict(SEHIR, Ayvalık=(26.69, 39.31), Ödemiş=(27.97, 38.23), Aydın=(27.84, 37.85), Alaşehir=(28.52, 38.35), Salihli=(28.14, 38.48), Nazilli=(28.32, 37.91))

def bati_harita():  # Batı Anadolu direniş merkezleri ve kongre şehirleri (halkalar), İzmir'den yayılan kesik oklar
    h = Harita((25.6, 36.9, 31.0, 40.6), 1600).kara()
    for k in ("İzmir",): h.nokta(*S[k], r=22, fill="#b0640f")
    for k in ("Ayvalık", "Ödemiş", "Aydın", "Balıkesir", "Alaşehir"): h.numara(*S[k])
    h.ok([S["İzmir"], (27.6, 38.6), S["Salihli"]], renk="#b0640f", kesik=True); h.ok([S["İzmir"], (27.5, 38.0), S["Nazilli"]], renk="#b0640f", kesik=True)
    return h.sahne(110)

def guney_harita():  # Güney cephesi direniş şehirleri
    h = Harita((33.5, 35.6, 40.5, 38.6), 1600).kara()
    for k in ("Adana", "Antep", "Maraş", "Urfa", "Mersin"): h.numara(*S[k])
    return h.sahne(110)

def koy_gonullu():  # köy meydanı: gönüllüler toplanıyor, kağnıda cephane sandıkları
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(parca("ap_koy", 800, ZY + 100, genislik=1600, opak=0.55), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("kagni", 380, ZY + 10, yukseklik=340))
    for x, ad, ay in ((820, "ciftci_yan_duz", False), (980, "osmanli_asker", True), (1150, "dede_yan_gosteren", True), (1330, "esnaf_yan_duz", True)):
        s.ekle(parca(ad, x, ZY + 20, yukseklik=420, ayna=ay))
    return s

def kadin_cephane():  # karlı yolda kağnı ile cephane taşıyan kadınlar (genel figür)
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#E1E8EE", sw=0), f'<path d="M0,{ZY} Q500,{ZY-90} 1000,{ZY-30} T1600,{ZY-60} V1000 H0 Z" fill="#FFFFFF" {kontur(3)}/>')
    s.ekle(f'<path d="M0,520 L300,300 L600,520 L900,260 L1250,520 L1600,320 V{ZY-60} H0 Z" fill="#CCD6DE" {kontur(2.5)}/>')
    s.ekle(parca("kagni", 560, ZY + 20, yukseklik=320))
    s.ekle(parca("anne_yan_duz", 920, ZY + 30, yukseklik=400, ayna=True), parca("nine_yan_duz", 1120, ZY + 30, yukseklik=380, ayna=True))
    import random; random.seed(9)
    for _ in range(70): s.ekle(circle(random.uniform(0, 1600), random.uniform(0, 1000), random.uniform(4, 8), "#FFFFFF", sw=0))
    return s

def kongre_salonu():  # bölgesel kongre: salon, kürsü, dinleyenler
    return meclis_ic()

def duzenli_ordu():  # önce/sonra: düzensiz gönüllü grubu → düzenli asker sırası
    s, k = iki_panel(1600, 900)
    (x, y, w, h), (x2, y2, w2, h2) = k; ZY = y + h - 30
    for i, (ad, dx, hh) in enumerate((("ciftci_yan_duz", 0.15, 300), ("osmanli_asker", 0.38, 330), ("dede_yan_duz", 0.62, 290), ("esnaf_yan_duz", 0.85, 310))):
        s.ekle(parca(ad, x + w * dx, ZY - (i % 2) * 30, yukseklik=hh, ayna=i % 2 == 1))
    for i in range(5): s.ekle(parca("osmanli_asker", x2 + 90 + i * 140, ZY, yukseklik=320))
    return s

OZEL = [bati_harita, guney_harita, koy_gonullu, kadin_cephane, kongre_salonu, duzenli_ordu]
SABLON = [(yakinsak, dict(n=4)), (iraksak, dict(n=3)), (bos_venn, {}), (ogrenciler_balonlu, dict(kisiler=["can", "zeynep", "ali"])),
          (bos_kartlar, dict(n=5)), (bos_tablo, dict(satir=4, sutun=3, ikonlar=["kagni", "top_mermisi", "osmanli_asker", "kongre_bina"])),
          (bos_agac, {}), (belge, dict(tur="telgraf")), (bos_eslestir, dict(n=4)), (bos_kavram, dict(n=6)), (zaman_bos, dict(n=5, isaretli=0))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
