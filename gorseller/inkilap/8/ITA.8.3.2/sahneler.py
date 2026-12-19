"""İTA.8.3.2 görselleri: Batı Cephesi'nde gelişmeler (I. İnönü, Londra Konferansı, II. İnönü, Kütahya-Eskişehir). Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA832"
S = SEHIR; YUN = "#2f6496"
BBOX = (26.0, 37.6, 33.6, 41.0)

def bati_harita():  # Yunan ilerleyişi okları (Bursa ve Uşak yönünden), İnönü, Eskişehir, Kütahya, Afyon, Sakarya, Ankara halkaları
    h = Harita(BBOX, 1600).kara()
    h.ok([S["Bursa"], (29.7, 39.95), S["İnönü"]], renk=YUN, kesik=True); h.ok([S["İzmir"], (29.4, 38.67), S["Afyon"]], renk=YUN, kesik=True)
    for k in ("İnönü", "Eskişehir", "Kütahya", "Afyon", "Sakarya", "Ankara"): h.numara(*S[k], r=22)
    return h.sahne(110)

def cekilme():  # Kütahya-Eskişehir sonrası doğuya çekilme: kağnı, yürüyen askerler, ok
    h = Harita(BBOX, 1600).kara()
    h.ok([S["Eskişehir"], (31.2, 39.7), S["Sakarya"]], renk=ANA, sw=10); h.ok([S["Kütahya"], (30.9, 39.3), (31.3, 39.5)], renk=ANA, sw=10)
    for k in ("Eskişehir", "Kütahya", "Sakarya", "Ankara"): h.numara(*S[k], r=22)
    return h.sahne(110)

def londra(): return masa_iki_taraf(sol=("baba_yan_oturan",), sag=("ogrt_e_yan_oturan", "dede_yan_oturan"))

def inonu_siper():  # tepe üstünde siper, askerler ve top; vadi
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#E8EEF2", sw=0), f'<path d="M0,700 Q400,560 800,640 T1600,560 V1000 H0 Z" fill="#B7C99A" {kontur(3)}/>')
    s.ekle(f'<path d="M0,820 Q500,760 900,830 T1600,800 V1000 H0 Z" fill="#9CB57B" {kontur(3)}/>')
    s.ekle(f'<path d="M80,700 Q500,610 1000,660 L1000,720 Q500,670 80,760 Z" fill="#7A5A3A" {kontur(3)}/>')
    for i, x in enumerate((300, 520, 760)): s.ekle(parca("osmanli_asker", x, 790, yukseklik=250))
    s.ekle(f'<path d="M60,720 Q500,630 1020,680 L1020,800 L60,800 Z" fill="#9CB57B" {kontur(3)}/>')
    for i in range(17): x = 80 + i * 58; y = 712 - 62 * (1 - ((x - 540) / 480) ** 2); s.ekle(ellipse(x, y, 40, 22, "#D9C49A", sw=2.5))
    s.ekle(parca("top", 1220, 860, yukseklik=200), parca("osmanli_asker", 1420, 900, yukseklik=320, ayna=True))
    return s

def yuruyus():  # doğuya çekilen kol: kağnılar, askerler, toz
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#F4ECDD", sw=0), zemin_seridi(1600, ZY, 120, renk=P["kum"]))
    s.ekle(f'<path d="M0,560 Q400,470 800,540 T1600,500 V{ZY} H0 Z" fill="#E5D3AE" {kontur(2.5)}/>')
    s.ekle(parca("kagni", 1250, ZY + 10, yukseklik=280))
    for i in range(4): s.ekle(parca("osmanli_asker", 300 + i * 170, ZY + 30, yukseklik=310, ayna=True))
    s.ekle(ok_cizgi(500, 150, 1100, 150, ANA, 10, 34)); return s

def zafer_kutlama():  # meclis önünde sevinç: bayraklar, halk
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(parca("eski_meclis", 800, ZY - 40, genislik=900))
    for x in (60, 1380): s.ekle(bayrak(x, 120, 160, direk=ZY - 80))
    for ad, x in (("nine_on_duz", 280), ("ciftci_on_duz", 420), ("anne_on_duz", 1180), ("dede_on_duz", 1320)): s.ekle(parca(ad, x, ZY + 50, yukseklik=320))
    return s

OZEL = [bati_harita, cekilme, londra, inonu_siper, yuruyus, zafer_kutlama]
SABLON = [(belge, dict(tur="telgraf")), (belge, dict(tur="gazete")), (yakinsak, dict(n=4)), (iraksak, dict(n=4)), (bos_venn, {}),
          (bos_tablo, dict(satir=4, sutun=4, ikonlar=["cephe_siper", "sahne_konferans", "top", "kagni"])), (ogrenciler_balonlu, dict(kisiler=["zeynep", "defne", "emre"])),
          (ogrenciler_balonlu, dict(kisiler=["ali", "can"], W=1400)), (bos_kartlar, dict(n=6)), (bos_agac, {}), (bos_eslestir, dict(n=4, m=5)),
          (zaman_bos, dict(n=6, isaretli=1)), (merdiven, dict(n=4)), (bos_kavram, dict(n=5))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
