"""İTA.8.3.3 görselleri: Maarif Kongresi; millî ve çağdaş eğitime verilen önem. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
from vektorkit.nesne import okul_sirasi_yan
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA833"
S = SEHIR

def kongre_ogretmen():  # salon: kürsü, oturan öğretmenler (kadın ve erkek), bayrak
    s = Sahne(1600, 1000); ZY = 930
    s.ekle(rect(0, 0, 1600, ZY, "#F2EDE3", sw=0), zemin_seridi(1600, ZY, 70, renk=P["kahve"]), bayrak(700, 70, 200))
    s.ekle(rect(630, ZY - 330, 340, 330, P["ahsap"], sw=4), rect(600, ZY - 360, 400, 40, P["kahve"], sw=3))
    for i, (ad, x) in enumerate((("ogrt_k_yan_oturan", 140), ("ogrt_e_yan_oturan", 360), ("ogrt_k_yan_oturan", 1240), ("ogrt_e_yan_oturan", 1460))):
        s.ekle(parca(ad, x, ZY, yukseklik=400, ayna=x > 800))
    return s

def cephe_okul():  # iki panel: cephe (siper, asker) | sınıf (tahta, sıra, öğretmen) — aynı anda
    s, k = iki_panel(1600, 900, ok=False)
    (x, y, w, h), (x2, y2, w2, h2) = k; ZY = y + h - 30
    s.ekle(f'<path d="M{x+20},{ZY-100} Q{x+w/2},{ZY-180} {x+w-20},{ZY-110} L{x+w-20},{ZY} L{x+20},{ZY} Z" fill="#9CB57B" {kontur(2.5)}/>')
    for i in range(9): s.ekle(ellipse(x + 60 + i * 75, ZY - 120 - 40 * (1 - ((i - 4) / 4) ** 2), 40, 20, "#D9C49A", sw=2))
    s.ekle(parca("osmanli_asker", x + w * 0.5, ZY - 40, yukseklik=300), parca("top", x + w * 0.2, ZY, yukseklik=150))
    ZY2 = y2 + h2 - 30
    s.ekle(rect(x2 + 50, y2 + 60, 380, 220, "#2F4F3A", rx=6, sw=4), parca("ogrt_e_yan_gosteren", x2 + w2 - 110, ZY2, yukseklik=430, ayna=True))
    for dx in (140, 330): s.ekle(okul_sirasi_yan(x2 + dx, ZY2, 150, 120))
    s.ekle(f'<g stroke="{KOYU}" stroke-width="7" fill="none"><line x1="790" y1="380" x2="810" y2="380"/><line x1="790" y1="400" x2="810" y2="400"/></g>')
    return s

def yakin_cephe():  # harita: Ankara ve Sakarya cephesi arasındaki kısa mesafe
    h = Harita((29.0, 38.4, 34.5, 41.0), 1600).kara()
    h.nokta(*S["Ankara"], r=24, fill=ANA); h.numara(*S["Sakarya"]); h.numara(*S["Polatlı"], r=20)
    h.ok([S["Sakarya"], S["Ankara"]], renk=KOYU, sw=5, kesik=True)
    return h.sahne(110)

def kitap_masa():  # millî eğitim: ders kitapları, harita rulosu, bayrak, divit
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#FBF6EE", sw=0), rect(100, 620, 1400, 50, P["ahsap"], sw=3), rect(140, 670, 40, 330, P["kahve"]), rect(1420, 670, 40, 330, P["kahve"]))
    s.ekle(parca("kitap_yigini", 360, 622, yukseklik=260), parca("kitap_acik", 720, 622, yukseklik=120), parca("harita_rulo", 1050, 622, yukseklik=150), parca("hat_kalem", 1320, 622, yukseklik=140))
    s.ekle(bayrak(640, 120, 260)); return s

def ogrenci_sira():  # bugünün sınıfı: kadro öğrencileri sırada (eğitimin bugüne etkisi)
    s = Sahne(1600, 1000); ZY = 920
    s.ekle(parca("ap_sinif", 800, ZY + 80, genislik=1600, opak=0.45), zemin_seridi(1600, ZY, 80, renk=P["acik_gri"]))
    for i, k in enumerate(("ali", "zeynep", "emre", "elif")): s.ekle(parca(f"{k}_yan_oturan", 250 + i * 360, ZY, yukseklik=420))
    for i in range(4): s.ekle(okul_sirasi_yan(360 + i * 360, ZY, 180, 150))
    return s

def egitim_terazi(): return terazi(egim=0)

OZEL = [kongre_ogretmen, cephe_okul, yakin_cephe, kitap_masa, ogrenci_sira, egitim_terazi]
SABLON = [(belge, dict(tur="resmi")), (belge, dict(tur="eski")), (bos_kavram, dict(n=6)), (bos_venn, {}), (bos_tablo, dict(satir=3, sutun=3, ikonlar=["okul", "kitap_yigini", "ogrt_k_on_duz"])),
          (ogrenciler_balonlu, dict(kisiler=["defne", "can", "zeynep"])), (bos_kartlar, dict(n=4)), (bos_agac, {}), (bos_eslestir, dict(n=4)), (iraksak, dict(n=4)), (zaman_bos, dict(n=5, isaretli=2))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
