"""İTA.8.3.5 görselleri: Sakarya Meydan Savaşı ve Büyük Taarruz'da Mustafa Kemal'in rolü. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA835"
S = dict(SEHIR, Kocatepe=(30.55, 38.72))
YUN = "#2f6496"

def sakarya_harita():  # Sakarya ırmağı (yaklaşık, kodla), Polatlı, Ankara; Yunan ilerleyişi oku
    h = Harita((29.8, 38.6, 33.6, 40.6), 1600).kara()
    h.ham(f'<path d="M{h.xy(30.4,40.5)[0]},{h.xy(30.4,40.5)[1]} ' + " ".join(f'L{h.xy(*p)[0]:.1f},{h.xy(*p)[1]:.1f}' for p in ((30.3, 40.1), (30.6, 39.8), (31.3, 39.5), (31.9, 39.4), (32.2, 39.7), (31.9, 40.0), (31.6, 40.3))) + '" fill="none" stroke="#4A8FC9" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    h.ok([S["Eskişehir"], (31.0, 39.55)], renk=YUN, kesik=True)
    h.nokta(*S["Ankara"], r=22, fill=ANA); h.numara(*S["Polatlı"]); h.numara(*S["Eskişehir"])
    return h.sahne(110)

def hat_satih():  # iki panel: tek hat savunması (çizgi) | satıh (alan) savunması
    s, k = iki_panel(1600, 900, ok=False)
    (x, y, w, h), (x2, y2, w2, h2) = k
    s.ekle(f'<line x1="{x+60}" y1="{y+h/2}" x2="{x+w-60}" y2="{y+h/2}" stroke="{ANA}" stroke-width="16"/>')
    for i in range(6): s.ekle(ok_cizgi(x + 80 + i * 110, y + 60, x + 80 + i * 110, y + h / 2 - 20, YUN, 5, 18))
    s.ekle(f'<rect x="{x2+60}" y="{y2+h2*0.3}" width="{w2-120}" height="{h2*0.6}" fill="{ANA}" fill-opacity="0.25" stroke="{ANA}" stroke-width="5" stroke-dasharray="20 12"/>')
    for r in range(3):
        for c in range(5): s.ekle(circle(x2 + 120 + c * 125, y2 + h2 * 0.38 + r * 105, 16, ANA, sw=2))
    for i in range(6): s.ekle(ok_cizgi(x2 + 80 + i * 110, y2 + 60, x2 + 80 + i * 110, y2 + h2 * 0.3 - 20, YUN, 5, 18))
    return s

def taarruz_harita():  # Kocatepe'den taarruz, Dumlupınar, İzmir'e ilerleyiş; Bursa
    h = Harita((26.0, 37.6, 32.5, 40.6), 1600).kara()
    h.ok([S["Kocatepe"], (30.1, 38.8), S["Dumlupınar"]], renk=ANA, sw=9); h.ok([S["Dumlupınar"], (28.8, 38.5), (27.8, 38.45), S["İzmir"]], renk=ANA, sw=9)
    h.ok([S["Dumlupınar"], (29.6, 39.4), S["Bursa"]], renk=ANA, sw=6, kesik=True)
    for k in ("Kocatepe", "Dumlupınar", "İzmir", "Bursa", "Mudanya"): h.numara(*S[k], r=22)
    return h.sahne(110)

def kocatepe():  # şafakta tepe: siluet askerler ve top, ufukta doğan güneş
    s = Sahne(1600, 1000)
    s.ekle(f'<defs><linearGradient id="sf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E4A6E"/><stop offset="0.6" stop-color="#E9A35E"/><stop offset="1" stop-color="#F7D39A"/></linearGradient></defs><rect width="1600" height="1000" fill="url(#sf)"/>')
    s.ekle(circle(1150, 700, 120, "#FBE38E", sw=0))
    s.ekle(f'<path d="M0,1000 L0,700 Q300,520 600,560 Q800,600 900,700 Q1200,760 1600,720 V1000 Z" fill="#3B3A45"/>')
    s.ekle(parca("top", 420, 600, yukseklik=150, opak=0.0))
    s.ekle(f'<g fill="#2A2933">' + "".join(f'<rect x="{x}" y="{y}" width="30" height="110" rx="12"/><circle cx="{x+15}" cy="{y-18}" r="20"/>' for x, y in ((360, 470), (450, 455), (540, 460))) + '</g>')
    s.ekle(f'<path d="M640,540 h120 l40,-30 l8,10 l-40,30 v30 h-128 Z" fill="#2A2933"/>', circle(670, 580, 26, "#2A2933", sw=0), circle(750, 580, 26, "#2A2933", sw=0))
    return s

def izmir_giris():  # İzmir rıhtımı: süvari yerine yürüyen askerler, bayraklar, karşılayan halk, liman
    s = Sahne(1600, 1000); UY, RY = 420, 760
    s.ekle(rect(0, 0, 1600, UY, "#EAF3FA", sw=0), rect(0, UY, 1600, RY - UY, P["deniz"], sw=0), rect(0, RY, 1600, 240, P["yer_gri"], sw=3))
    s.ekle(f'<path d="M0,{UY} Q300,300 700,{UY-30} Q1000,300 1600,{UY-10} V{UY} Z" fill="#9CB57B" {kontur(2.5)}/>')
    for x in (300, 1300): s.ekle(bayrak(x, 160, 140, direk=RY))
    for i in range(4): s.ekle(parca("osmanli_asker", 520 + i * 130, 980, yukseklik=280))
    for ad, x in (("nine_on_duz", 120), ("ciftci_on_duz", 1180), ("anne_on_duz", 1320), ("dede_on_duz", 1460)): s.ekle(parca(ad, x, 990, yukseklik=270))
    return s

def mudanya(): return masa_iki_taraf(sol=("ogrt_e_yan_oturan", "baba_yan_oturan"), sag=("dede_yan_oturan", "esnaf_yan_oturan"))
def baskomutan(): return meclis_ic(balonlu=True)

OZEL = [sakarya_harita, hat_satih, taarruz_harita, kocatepe, izmir_giris, mudanya, baskomutan]
SABLON = [(belge, dict(tur="telgraf")), (belge, dict(tur="resmi")), (yakinsak, dict(n=4)), (iraksak, dict(n=4)), (bos_tablo, dict(satir=3, sutun=4, ikonlar=["cephe_siper", "top", "eski_meclis"])),
          (ogrenciler_balonlu, dict(kisiler=["elif", "zeynep", "can"])), (bos_kartlar, dict(n=6)), (bos_agac, {}), (bos_eslestir, dict(n=4, m=4)),
          (bos_kavram, dict(n=6)), (zaman_bos, dict(n=6, isaretli=3)), (merdiven, dict(n=5, isaretli=4)), (bos_venn, {})]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
