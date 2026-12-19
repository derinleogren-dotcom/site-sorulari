"""İTA.8.2.7 görselleri: TBMM'ye karşı ayaklanmalar ve alınan tedbirler. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA827"
S = dict(SEHIR, Bolu=(31.61, 40.74), Düzce=(31.16, 40.84), Hendek=(30.75, 40.80), Yozgat=(34.80, 39.82), Zara=(37.75, 39.90), Biga=(27.23, 40.23), Bozkır=(32.25, 37.19))

def ayaklanma_harita():  # ayaklanma yerleri numara halkalı
    h = Harita((26.0, 36.3, 39.5, 42.0), 1600).kara()
    for k in ("Biga", "Hendek", "Bolu", "Yozgat", "Zara", "Bozkır", "Kütahya"): h.numara(*S[k], r=22)
    h.nokta(*S["Ankara"], r=16, fill=ANA); return h.sahne(110)

def ayaklanma_renkli():  # aynı yerler, türüne göre renkli noktalar (üç tür)
    h = Harita((26.0, 36.3, 39.5, 42.0), 1600).kara()
    for k, c in (("Biga", "#2f6496"), ("Düzce", "#2f6496"), ("Bolu", "#2f6496"), ("Yozgat", "#2f6496"), ("Bozkır", "#2f6496"), ("Zara", "#b0640f"), ("Kütahya", "#4d7d2a")):
        h.nokta(*S[k], r=22, fill=c)
    h.nokta(*S["Ankara"], r=16, fill=ANA); return h.sahne(110)

def mahkeme():  # İstiklal Mahkemesi: uzun kürsü ardında üç oturan figür, önde boş sanık yeri
    s = Sahne(1600, 1000); ZY = 920
    s.ekle(rect(0, 0, 1600, ZY, "#EFE7D8", sw=0), zemin_seridi(1600, ZY, 80, renk=P["kahve"]))
    s.ekle(bayrak(700, 90, 200))
    for i, ad in enumerate(("baba_on_duz", "dede_on_duz", "ogrt_e_on_duz")): s.ekle(parca(ad, 500 + i * 300, 720, yukseklik=440))
    s.ekle(rect(300, 560, 1000, 360, P["ahsap"], sw=4), rect(280, 540, 1040, 40, P["kahve"], sw=3))
    s.ekle(rect(80, 700, 160, 220, "#D9B98C", sw=3), rect(1360, 700, 160, 220, "#D9B98C", sw=3))
    return s

def fetva_karsi():  # iki panel: iki ayrı fetva belgesi (rulo kâğıt), aralarında karşıtlık oku yok
    s, k = iki_panel(1600, 900, ok=False)
    for (x, y, w, h), c in zip(k, ("#2f6496", ANA)):
        s.ekle(parca("parsomen", x + w / 2, y + h - 60, yukseklik=h - 140), circle(x + w / 2, y + h - 150, 40, c, sw=3))
        s.ekle(kutu(x + w / 2 - 150, y + 150, 300, 300, "#FFFFFF", "#C9A96E", 6, 2, kesik=True)); s.etiket_bandi(x + w / 2 - 140, y + 160, 280, 280)
    s.ekle(f'<g stroke="{KOYU}" stroke-width="8" stroke-linecap="round"><line x1="770" y1="380" x2="830" y2="440"/><line x1="830" y1="380" x2="770" y2="440"/></g>')
    return s

def ajans():  # haber ağı: merkez (Ankara) ve çevresindeki telgraf/gazete düğümleri — şema
    s = Sahne(1600, 1000); cx, cy = 800, 500
    s.ekle(circle(cx, cy, 120, ACIK, sw=5, extra=f'stroke="{ANA}"').replace('stroke="#3A3A3A"', "", 1), parca("telgraf", cx, cy + 60, yukseklik=120))
    import math as m
    for i, ikon in enumerate(("gazete", "telgraf", "mektup", "gazete", "telgraf", "mektup")):
        a = -m.pi / 2 + i * m.pi / 3; x, y = cx + 520 * m.cos(a), cy + 340 * m.sin(a)
        s.ekle(f'<line x1="{f(cx+130*m.cos(a))}" y1="{f(cy+130*m.sin(a))}" x2="{f(x-90*m.cos(a))}" y2="{f(y-90*m.sin(a))}" stroke="{KOYU}" stroke-width="5" stroke-dasharray="14 10"/>')
        s.ekle(circle(x, y, 85, PAL[i], sw=3), parca(ikon, x, y + 40, yukseklik=80))
    return s

OZEL = [ayaklanma_harita, ayaklanma_renkli, mahkeme, fetva_karsi, ajans]
SABLON = [(belge, dict(tur="resmi")), (belge, dict(tur="gazete")), (yakinsak, dict(n=4)), (iraksak, dict(n=4)), (bos_tablo, dict(satir=3, sutun=3, ikonlar=["eski_meclis", "parsomen", "telgraf"])),
          (ogrenciler_balonlu, dict(kisiler=["defne", "ali", "elif"])), (bos_kartlar, dict(n=5)), (bos_agac, {}), (bos_eslestir, dict(n=3, m=3)),
          (bos_kavram, dict(n=4)), (zaman_bos, dict(n=5, isaretli=1)), (bos_venn, {})]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
