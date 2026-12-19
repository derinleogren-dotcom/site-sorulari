"""İTA.8.2.3 görselleri: Mondros Ateşkesi ve Osmanlı yönetiminin, Mustafa Kemal'in, halkın tutumu. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA823"
S = dict(SEHIR, Mondros=(25.25, 39.88), Batum=(41.64, 41.65))
ING, FRA, ITA, YUN = "#2f6496", "#6a3fb0", "#4d7d2a", "#b0640f"

def mondros_liman():  # Limni'de koy, demirli zırhlı gemi, sandal (imza gemisi; yazısız)
    s = Sahne(1600, 1000); UY = 430
    s.ekle(rect(0, 0, 1600, UY, "#EAF3FA", sw=0), rect(0, UY, 1600, 570, P["deniz"], sw=0))
    s.ekle(f'<path d="M0,{UY} Q200,300 420,{UY-60} Q600,280 760,{UY} Z" fill="{P["cimen"]}" {kontur(3)}/>', f'<path d="M1100,{UY} Q1300,320 1600,360 V{UY} Z" fill="{P["cimen"]}" {kontur(3)}/>')
    s.ekle(zirhli(820, 640, 760), f'<path d="M300,820 h140 l-20,34 h-100 Z" fill="{P["kahve"]}" {kontur(3)}/>')
    s.ekle(f'<path d="M0,{UY+40} Q400,{UY+60} 800,{UY+40} T1600,{UY+40}" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.6"/>')
    return s

def isgal_haritasi():  # Mondros sonrası işgaller: devlete göre renkli noktalar (İngiliz, Fransız, İtalyan, Yunan)
    h = Harita(TR_BBOX, 1600).kara()
    for k, c in (("İstanbul", ING), ("Musul", ING), ("Batum", ING), ("Urfa", ING), ("Antep", ING), ("Maraş", ING),
                 ("Adana", FRA), ("Mersin", FRA), ("Antalya", ITA), ("Konya", ITA), ("İzmir", YUN)):
        h.nokta(*S[k], r=20, fill=c)
    return h.sahne(110)

def isgal_bos():
    h = Harita(TR_BBOX, 1600).kara()
    for k in ("İstanbul", "İzmir", "Antalya", "Adana", "Musul", "Kars"): h.numara(*S[k])
    return h.sahne(110)

def ingiliz_donanmasi():  # İstanbul: rıhtımda bakan genel subay figürü, boğazda işgal gemileri, karşı kıyıda cami siluetleri
    s = Sahne(1600, 1000); UY, RY = 440, 800
    s.ekle(rect(0, 0, 1600, UY, "#E3E8EE", sw=0), rect(0, UY, 1600, RY - UY, P["deniz"], sw=0), rect(0, RY, 1600, 200, P["yer_gri"], sw=3))
    s.ekle(parca("cami_dis", 400, UY + 10, yukseklik=300, opak=0.55), parca("cami_dis", 1200, UY + 10, yukseklik=260, opak=0.55))
    for x, w in ((500, 420), (980, 360), (1360, 300)): s.ekle(zirhli(x, 640 + (420 - w) * 0.2, w))
    s.ekle(parca("osmanli_asker", 180, 980, yukseklik=330))
    return s

def uc_tutum():  # üç panel: yönetim (bina), asker (cephe), halk (sivil figürler)
    s, k = uc_panel()
    (x1, y1, w1, h1), (x2, y2, w2, h2), (x3, y3, w3, h3) = k
    s.ekle(parca("kongre_bina", x1 + w1 / 2, y1 + h1 - 40, genislik=w1 - 60))
    s.ekle(parca("cadir_karargah", x2 + w2 * 0.35, y2 + h2 - 40, yukseklik=300), parca("osmanli_asker", x2 + w2 * 0.78, y2 + h2 - 30, yukseklik=380))
    s.ekle(parca("nine_on_duz", x3 + w3 * 0.25, y3 + h3 - 30, yukseklik=360), parca("esnaf_on_duz", x3 + w3 * 0.5, y3 + h3 - 30, yukseklik=380), parca("dede_on_duz", x3 + w3 * 0.76, y3 + h3 - 30, yukseklik=360))
    return s

def miting():  # protesto mitingi: kalabalık, boş pankartlar, bayraklar
    s = Sahne(1600, 1000); ZY = 930
    s.ekle(rect(0, 0, 1600, ZY, "#EEF2F6", sw=0), zemin_seridi(1600, ZY, 70, renk=P["yer_gri"]))
    s.ekle(parca("cami_dis", 1300, ZY - 200, yukseklik=520, opak=0.5))
    for x, y in ((300, 260), (980, 230)):
        s.ekle(f'<line x1="{x-20}" y1="{y+160}" x2="{x-20}" y2="{y+420}" stroke="{P["kahve"]}" stroke-width="10"/>', f'<line x1="{x+380}" y1="{y+160}" x2="{x+380}" y2="{y+420}" stroke="{P["kahve"]}" stroke-width="10"/>')
        s.ekle(kutu(x - 40, y, 440, 170, "#FFFFFF", KOYU, 8, 4)); s.etiket_bandi(x - 30, y + 10, 420, 150)
    for x in (120, 1420): s.ekle(bayrak(x, 160, 150, direk=ZY - 300))
    for i, (ad, x) in enumerate((("esnaf_on_duz", 230), ("anne_on_duz", 420), ("dede_on_duz", 600), ("ciftci_on_duz", 780), ("nine_on_duz", 960), ("baba_on_duz", 1140), ("ogrt_k_on_duz", 1320))):
        s.ekle(parca(ad, x, ZY + 20 - (i % 2) * 20, yukseklik=380 - (i % 2) * 30))
    return s

def halk_balon(): return ogrenciler_balonlu(["dede", "anne", "esnaf"])

OZEL = [mondros_liman, isgal_haritasi, isgal_bos, ingiliz_donanmasi, uc_tutum, miting, halk_balon]
SABLON = [(belge, dict(tur="resmi")), (bos_tablo, dict(satir=3, sutun=3, ikonlar=["kongre_bina", "osmanli_asker", "esnaf_on_duz"])),
          (iraksak, dict(n=4)), (yakinsak, dict(n=3)), (ogrenciler_balonlu, dict(kisiler=["defne", "emre", "elif"])), (bos_kartlar, dict(n=4)),
          (bos_agac, {}), (bos_eslestir, dict(n=3, m=4)), (bos_venn, {}), (zaman_bos, dict(n=5, isaretli=4))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
