"""İTA.8.2.1 görselleri: Birinci Dünya Savaşı'nın sebepleri ve başlamasına yol açan gelişmeler. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA821"
C = dict(Londra=(-0.13, 51.51), Paris=(2.35, 48.86), Petersburg=(30.31, 59.94), Berlin=(13.40, 52.52), Viyana=(16.37, 48.21),
         Roma=(12.50, 41.90), Saraybosna=(18.41, 43.86), Bağdat=(44.36, 33.31), İstanbul=SEHIR["İstanbul"], Belgrad=(20.46, 44.79))
MAVI, KIRMIZI = "#2f6496", "#C8102E"

def bloklar():  # Avrupa: başkentlerde iki renkte büyük noktalar (blok), Saraybosna halkası
    h = Harita((-11.0, 35.0, 42.0, 62.0), 1600).kara()
    for k in ("Londra", "Paris", "Petersburg"): h.nokta(*C[k], r=26, fill=MAVI)
    for k in ("Berlin", "Viyana", "Roma"): h.nokta(*C[k], r=26, fill=KIRMIZI)
    h.numara(*C["Saraybosna"], r=30); return h.sahne(110)

def bos_baskentler():  # aynı harita, yalnız numara halkaları (blok eşleme sorusu)
    h = Harita((-11.0, 35.0, 42.0, 62.0), 1600).kara()
    for k in ("Londra", "Paris", "Petersburg", "Berlin", "Viyana", "Roma"): h.numara(*C[k])
    return h.sahne(110)

def bagdat_hatti():  # Berlin–İstanbul–Bağdat demiryolu
    h = Harita((5.0, 28.0, 50.0, 56.0), 1600).kara()
    h.ok([C["Berlin"], C["Viyana"], C["Belgrad"], C["İstanbul"], (32.8, 39.9), (37.2, 36.9), C["Bağdat"]], renk=KOYU, sw=8)
    for k in ("Berlin", "İstanbul", "Bağdat"): h.numara(*C[k])
    return h.sahne(110)

def somurge():  # sanayi ve hammadde: fabrika, bacadan duman, rıhtımda buharlı gemi, hammadde çuvalları
    s = Sahne(1600, 1000); UY = 640
    s.ekle(rect(0, 0, 1600, UY, "#E6E8EB", sw=0), rect(0, UY, 1600, 360, P["deniz"], sw=0), rect(0, UY - 20, 900, 380, P["yer_gri"], sw=3))
    s.ekle(parca("fabrika", 380, UY - 20, yukseklik=480))
    for i in range(4): s.ekle(ellipse(560 + i * 55, 170 - i * 30, 70 + i * 10, 40 + i * 6, "#B9BEC4", sw=0, extra='opacity="0.8"'))
    s.ekle(parca("buharli_gemi", 1200, UY + 210, yukseklik=330))
    for i, (x, y) in enumerate(((700, 860), (790, 860), (745, 790), (880, 860))):
        s.ekle(ellipse(x, y, 50, 55, "#D9B98C", sw=3), f'<path d="M{x-14},{y-58} Q{x},{y-80} {x+14},{y-58}" fill="none" {kontur(3)}/>')
    return s

def silahlanma():  # silahlanma yarışı: iki taraf, top ve mermi yığınları karşı karşıya
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 800, ZY, "#e7f0f8", sw=0), rect(800, 0, 800, ZY, ACIK, sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(f'<line x1="800" y1="0" x2="800" y2="{ZY}" stroke="{KOYU}" stroke-width="5" stroke-dasharray="20 14"/>')
    for x, ay in ((260, False), (1340, True)):
        s.ekle(parca("top", x, ZY, yukseklik=260, ayna=ay))
        for r in range(3):
            for c in range(3 - r): s.ekle(parca("top_mermisi", x + (180 if not ay else -180) + (c - (2 - r) / 2) * 60, ZY - r * 110, yukseklik=110))
    s.ekle(kutu(80, 60, 400, 90, "#FFFFFF", MAVI, 14), kutu(1120, 60, 400, 90, "#FFFFFF", KIRMIZI, 14)); s.etiket_bandi(90, 65, 380, 80).etiket_bandi(1130, 65, 380, 80)
    return s

def suikast_sokak():  # Saraybosna sokağı: kalabalık kaldırımda, köprü; olay anı yok (şiddet içermez)
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), rect(0, ZY - 140, 1600, 140, P["deniz"], sw=0), zemin_seridi(1600, ZY, 120, renk=P["yer_gri"]))
    s.ekle(f'<path d="M200,{ZY-140} Q800,{ZY-330} 1400,{ZY-140}" fill="none" stroke="#B9A88A" stroke-width="40"/>')
    for i in range(5): s.ekle(f'<path d="M{330+i*240},{ZY-140} v-{120 if i in (0,4) else 160} " stroke="#B9A88A" stroke-width="26"/>')
    for x in (150, 1450): s.ekle(parca("selanik_ev", x, ZY - 140, yukseklik=420, opak=0.9))
    for i, (ad, x) in enumerate((("esnaf_on_duz", 420), ("nine_on_duz", 560), ("dede_on_duz", 1040), ("baba_on_duz", 1180))):
        s.ekle(parca(ad, x, ZY + 60, yukseklik=300))
    s.etiket_bandi(600, ZY + 10, 400, 100); return s

def terazi_egik(): return terazi(egim=-8)

OZEL = [bloklar, bos_baskentler, bagdat_hatti, somurge, silahlanma, suikast_sokak, terazi_egik]
SABLON = [(yakinsak, dict(n=4)), (iraksak, dict(n=3)), (bos_venn, {}), (ogrenciler_balonlu, dict(kisiler=["ali", "defne", "emre"])),
          (bos_kartlar, dict(n=4)), (bos_eslestir, dict(n=4)), (bos_tablo, dict(satir=4, sutun=3, ikonlar=["fabrika", "top", "buharli_gemi", "top_mermisi"])),
          (bos_agac, {}), (belge, dict(tur="gazete")), (zaman_bos, dict(n=5, isaretli=1))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
