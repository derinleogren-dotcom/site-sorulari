"""İTA.8.3.4 görselleri: Tekâlif-i Millîye Emirleri doğrultusunda yapılan uygulamalar. Görselde yazı yok.
Grafik verisi emirlerdeki oranlardır: erzak %40, ticari mal %40, taşıt %20 (ayda bir sefer)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
from vektorkit.nesne import masa_ust
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA834"

def corap(x, y, s=1, c="#B5524A"):
    return f'<path d="M{x},{y} v{60*s} q0,{30*s} {30*s},{30*s} h{40*s} q{15*s},0 {15*s},-{15*s} q0,-{15*s} -{15*s},-{15*s} h-{25*s} v-{60*s} Z" fill="{c}" {kontur(2.5)}/>'

def komisyon():  # Tekâlif komisyonu: masada defter, sırada eşya getiren halk
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F3EEE3", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("baba_yan_oturan", 260, ZY, yukseklik=420), masa_ust(320, 620, 380, 36), rect(350, 656, 26, ZY - 656, P["kahve"]), rect(650, 656, 26, ZY - 656, P["kahve"]))
    s.ekle(parca("kitap_acik", 500, 622, yukseklik=60), bayrak(120, 120, 150, direk=600))
    s.ekle(parca("nine_yan_duz", 830, ZY + 20, yukseklik=400, ayna=True), corap(760, 600, 1.2))
    s.ekle(parca("ciftci_yan_duz", 1040, ZY + 20, yukseklik=430, ayna=True), parca("kagni", 1380, ZY + 10, yukseklik=270, ayna=True))
    return s

def esya_yigini():  # toplanan eşyalar: çorap, çamaşır, çarık, çuvallar, nal
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#FBF6EE", sw=0), zemin_seridi(1600, ZY, 120, renk=P["ahsap"]))
    for i in range(5): s.ekle(corap(140 + i * 70, 640 + (i % 2) * 20, 1.4, ["#B5524A", "#6E8FB5", "#8A6B4A", "#B5524A", "#5E7F4A"][i]))
    for i in range(3): s.ekle(rect(560 + i * 20, 700 - i * 40, 260, 40, ["#F2F0E8", "#E8E2D2", "#F2F0E8"][i], rx=6, sw=2.5))
    for i, (x, y) in enumerate(((1000, ZY - 80), (1110, ZY - 80), (1055, ZY - 190), (1220, ZY - 80))):
        s.ekle(ellipse(x, y, 60, 75, "#D9B98C", sw=3), f'<path d="M{x-16},{y-78} Q{x},{y-100} {x+16},{y-78}" fill="none" {kontur(3)}/>')
    s.ekle(f'<path d="M1380,{ZY-40} a50,50 0 1,1 100,0" fill="none" stroke="#777" stroke-width="18"/>', f'<path d="M1400,{ZY-130} q30,-30 60,0 l10,50 h-80 Z" fill="#8A5A35" {kontur(2.5)}/>')
    return s

def oran_grafik(yol):  # çubuk grafik: erzak %40, ticari mal %40, taşıt %20 (kategori adları boş)
    cubuk_grafik([40, 40, 20], yol, ylim=(0, 50), adim=10)
def pasta_40(yol):  # daire grafik: %40 teslim edilen pay, %60 kalan
    pasta([40, 60], yol, renkler=[ANA, "#E6E8EB"])

def kadin_dikis():  # evde dikiş/örgü yapan kadınlar, sepet (cephe için giyecek)
    s = Sahne(1600, 1000); ZY = 920
    s.ekle(rect(0, 0, 1600, ZY, "#F6EFE4", sw=0), zemin_seridi(1600, ZY, 80, renk=P["kahve"]), parca("hali", 800, ZY + 10, genislik=900, opak=0.9))
    s.ekle(parca("nine_yan_oturan", 520, ZY, yukseklik=440), parca("anne_yan_oturan", 1080, ZY, yukseklik=450, ayna=True))
    s.ekle(ellipse(800, ZY - 50, 110, 50, "#C99B6A", sw=3)); [s.ekle(corap(740 + i * 50, ZY - 130, 0.8)) for i in range(3)]
    return s

def demirci():  # demirci ocağı: örs, çekiç, nal (emir: demirci-marangoz çalışacak)
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#E9E1D3", sw=0), zemin_seridi(1600, ZY, 100, renk="#8A7A6A"))
    s.ekle(rect(150, 560, 380, 340, "#9AA0A6", sw=4), rect(200, 200, 280, 360, "#7D8792", sw=4))
    s.ekle(f'<path d="M230,560 L280,470 L320,520 L350,440 L390,520 L420,480 L450,560 Z" fill="#F29E4C" {kontur(3)}/>', f'<path d="M290,560 L330,500 L360,540 L400,500 L420,560 Z" fill="#F7C948"/>')
    s.ekle(f'<path d="M820,{ZY} L860,700 L760,700 L740,660 L1040,660 L1000,700 L920,700 L960,{ZY} Z" fill="#5E6670" {kontur(3)}/>')
    s.ekle(parca("esnaf_yan_gosteren", 1250, ZY + 20, yukseklik=460, ayna=True))
    return s

OZEL = [komisyon, esya_yigini, oran_grafik, pasta_40, kadin_dikis, demirci]
SABLON = [(belge, dict(tur="resmi")), (bos_tablo, dict(satir=4, sutun=3, ikonlar=["kagni", "top_mermisi", "ekmek", "kitap_acik"])), (yakinsak, dict(n=3)), (iraksak, dict(n=4)),
          (ogrenciler_balonlu, dict(kisiler=["emre", "defne", "ali"])), (bos_kartlar, dict(n=6)), (bos_agac, {}), (bos_eslestir, dict(n=5, m=5)),
          (bos_kavram, dict(n=6)), (bos_venn, {}), (zaman_bos, dict(n=4, isaretli=None))]
if __name__ == "__main__": print(uret(K, OUT, OZEL, SABLON))
