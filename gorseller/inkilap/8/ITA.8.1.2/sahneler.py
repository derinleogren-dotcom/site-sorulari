"""İTA.8.1.2 görselleri: Mustafa Kemal'in çocukluk ve öğrenim hayatı (karma yol). Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
from vektorkit.nesne import masa_ust, okul_sirasi_yan, sandalye_yan
from vektorkit.parcalar import deniz_kiyi
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA812"

def kod(n): return f"{K}_V{n:02d}"

def V01():  # Selanik mahallesi: üç katlı ahşap evler sokağı, kimse yok
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), zemin_seridi(1600, ZY, 120, renk=P["yer_gri"]))
    s.ekle(parca("cami_dis", 1380, ZY - 40, yukseklik=520, opak=0.35))
    for x, h in ((230, 440), (1150, 420)): s.ekle(parca("selanik_ev", x, ZY, yukseklik=h, opak=0.9))
    s.ekle(parca("selanik_ev", 690, ZY, yukseklik=620))
    s.ekle(f'<line x1="690" y1="{ZY-640}" x2="690" y2="{ZY-700}" stroke="{KOYU}" stroke-width="4"/>', circle(690, ZY - 730, 32, "#FFFFFF", sw=4))  # işaret halkası
    s.etiket_bandi(560, ZY + 10, 400, 100); return s

def V02():  # Balkanlar haritası: Selanik → Manastır → Selanik → İstanbul öğrenim yolu
    S = SEHIR
    return tarihi_harita((19.0, 38.6, 30.5, 43.6), halkalar=[(*S["Selanik"],), (*S["Manastır"],), (*S["İstanbul"],)],
                         oklar=[[S["Selanik"], (22.1, 41.0), S["Manastır"]], [S["Selanik"], (24.5, 40.75), (26.6, 40.9), S["İstanbul"]]],
                         alt_bant=120)

def V03(): return zaman_bos(6, isaretli=None)          # okul sırası (6 durak)
def V04(): return zaman_bos(5, isaretli=2)             # biri soru işaretli (eksik halka)

def V05():  # eski usul mahalle mektebi / yeni usul okul karşılaştırması
    s, k = iki_panel(1600, 900, renk1="#fdf1e3", renk2="#e7f0f8")
    (x, y, w, h), (x2, y2, w2, h2) = k; ZY = y + h - 30
    s.ekle(rect(x + 4, ZY, w - 8, 26, P["kahve"], sw=0))
    s.ekle(rect(x + 40, ZY - 6, w - 80, 14, "#B5524A", rx=4, sw=2))  # yer kilimi
    s.ekle(parca("dede_yan_oturan", x + 120, ZY, yukseklik=330))
    for i, dx in enumerate((300, 470, 620)):
        s.ekle(rect(x + dx - 50, ZY - 70, 100, 12, P["ahsap"], sw=2.5),  # rahle
               f'<path d="M{x+dx-40},{ZY-58} L{x+dx+30},{ZY} M{x+dx+40},{ZY-58} L{x+dx-30},{ZY}" stroke="{P["kahve"]}" stroke-width="7"/>',
               ellipse(x + dx, ZY - 8, 60, 14, "#C77D7D", sw=2))  # minder
    s.ekle(parca("kitap_acik", x + 300, ZY - 70, yukseklik=40), parca("kitap_acik", x + 470, ZY - 70, yukseklik=40))
    ZY2 = y2 + h2 - 30
    s.ekle(rect(x2 + 4, ZY2, w2 - 8, 26, P["yer_gri"], sw=0))
    s.ekle(rect(x2 + 60, y2 + 60, 360, 200, "#2F4F3A", rx=6, sw=4))  # kara tahta (yazısız)
    s.ekle(f'<path d="M{x2+110},{y2+200} L{x2+180},{y2+110} L{x2+250},{y2+200} Z M{x2+300},{y2+120} h80 v70 h-80 Z" fill="none" stroke="#FFFFFF" stroke-width="5"/>')
    s.ekle(parca("ogrt_e_yan_gosteren", x2 + 520, ZY2, yukseklik=430, ayna=True))
    for dx in (150, 330): s.ekle(okul_sirasi_yan(x2 + dx, ZY2, 150, 120))
    return s

def V06(): return ogrenciler_balonlu(["ali", "zeynep", "emre"])
def V07(): return ogrenciler_balonlu(["elif", "can", "defne", "ali"], W=1800)

def V08():  # askerî okul binası önünde öğrenciler (askerî rüştiye / idadi)
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EEF4F8", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kum"]))
    s.ekle(parca("kongre_bina", 800, ZY - 10, genislik=1300))
    for i, x in enumerate((360, 520, 1080, 1240)): s.ekle(parca("osmanli_asker", x, ZY + 30, yukseklik=330, ayna=i >= 2))
    s.etiket_bandi(600, ZY + 10, 400, 80); return s

def V09():  # okuma masası: eski kitaplar, gazete, kalem, mum ışığı yok (yazısız)
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, 1000, "#FBF6EE", sw=0))
    s.ekle(parca("kitaplik", 1300, ZY, yukseklik=760))
    s.ekle(masa_ust(120, 600, 880, 50), rect(160, 650, 40, ZY - 650, P["kahve"]), rect(920, 650, 40, ZY - 650, P["kahve"]))
    s.ekle(parca("kitap_yigini", 260, 602, yukseklik=220), parca("eski_kitap", 480, 602, yukseklik=110),
           parca("gazete", 700, 602, yukseklik=130), parca("hat_kalem", 900, 602, yukseklik=110))
    s.ekle(zemin_seridi(1600, ZY, 120, renk=P["ahsap"]))
    s.etiket_bandi(100, ZY + 10, 500, 100); return s

def V10():  # matematik dersi: öğretmen tahtada geometri, öğrenciler sırada (kadro değil, yetişkin + sırtı dönük öğrenciler yok)
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F3F0E8", sw=0), zemin_seridi(1600, ZY, 100, renk=P["ahsap"]))
    s.ekle(rect(330, 110, 820, 420, "#2F4F3A", rx=8, sw=5), rect(310, 530, 860, 22, P["kahve"]))
    s.ekle(f'<g fill="none" stroke="#FFFFFF" stroke-width="6"><path d="M430,450 L600,190 L770,450 Z"/><circle cx="950" cy="320" r="120"/><line x1="830" y1="320" x2="1070" y2="320"/></g>')
    s.ekle(parca("ogrt_e_yan_gosteren", 1300, ZY, yukseklik=640, ayna=True))
    s.ekle(parca("saat_duvar", 140, 300, yukseklik=150))
    for dx in (300, 650, 1000): s.ekle(okul_sirasi_yan(dx, ZY, 220, 170))
    return s

def V11():  # Selanik limanı: karşı kıyıda evler ve cami, denizde buharlı gemi ve yelkenli, rıhtımda esnaf
    s = Sahne(1600, 1000); UY, RY = 470, 790
    s.ekle(rect(0, 0, 1600, UY, "#EAF3FA", sw=0), rect(0, UY, 1600, RY - UY, P["deniz"], sw=0), rect(0, RY, 1600, 210, P["kum"], sw=0),
           f'<line x1="0" y1="{RY}" x2="1600" y2="{RY}" stroke="{P["kontur"]}" stroke-width="4"/>')
    s.ekle(parca("cami_dis", 1180, UY + 10, yukseklik=330, opak=0.85))
    for x in (110, 330, 550, 770, 1450): s.ekle(parca("selanik_ev", x, UY + 10, yukseklik=210))
    s.ekle(parca("osmanli_gemi", 340, 720, yukseklik=210), parca("buharli_gemi", 1050, 740, yukseklik=230))
    s.ekle(parca("esnaf_yan_duz", 520, 960, yukseklik=270), parca("dede_yan_gosteren", 760, 960, yukseklik=270, ayna=True),
           parca("kagni", 1260, 975, yukseklik=170))
    return s

def V12():  # baba: kereste ticareti (kağnıda tomruk, istif)
    s = Sahne(1600, 1000); ZY = 880
    s.ekle(rect(0, 0, 1600, ZY, "#EEF6E6", sw=0), zemin_seridi(1600, ZY, 120, renk=P["kum"]))
    s.ekle(parca("ap_orman", 800, 520, genislik=1600, opak=0.35))
    for r in range(4):
        for c in range(5 - r):
            s.ekle(circle(1050 + c * 90 + r * 45, ZY - 45 - r * 80, 42, P["ahsap"], sw=3), circle(1050 + c * 90 + r * 45, ZY - 45 - r * 80, 14, P["acik_kahve"], sw=2))
    s.ekle(parca("kagni", 480, ZY + 10, yukseklik=330))
    s.ekle(parca("baba_yan_gosteren", 850, ZY + 10, yukseklik=470))
    s.etiket_bandi(60, ZY + 10, 500, 100); return s

def V13():  # anne ile babanın okul seçimi tartışması (boş balonlar)
    s = Sahne(1600, 1000); ZY = 930
    s.ekle(rect(0, 0, 1600, ZY, "#FBF6EE", sw=0), zemin_seridi(1600, ZY, 70, renk=P["ahsap"]))
    s.ekle(parca("hali", 800, ZY + 10, genislik=900))
    s.ekle(parca("anne_yan_gosteren", 470, ZY, yukseklik=560), parca("baba_yan_gosteren", 1130, ZY, yukseklik=600, ayna=True))
    s.ekle(balon(60, 40, 620, 260, 470, ZY - 560), balon(920, 40, 620, 260, 1130, ZY - 600))
    s.etiket_bandi(90, 70, 560, 200).etiket_bandi(950, 70, 560, 200); return s

def V14(): return bos_kartlar(4)
def V15(): return bos_agac()
def V16(): return bos_kavram(6)
def V17(): return bos_tablo(4, 3, ikonlar=["okul", "kongre_bina", "osmanli_asker", "kitap_yigini"])
def V18(): return bos_venn()

def V19():  # belge: eski mektup/karne kâğıdı, boş metin alanı ve mühür halkası
    s = Sahne(1400, 1000)
    s.ekle(f'<path d="M120,60 H1260 Q1300,60 1290,120 L1270,900 Q1260,950 1210,940 H160 Q110,945 115,890 L90,120 Q85,60 120,60 Z" fill="#F6ECD2" stroke="{P["kahve"]}" stroke-width="4"/>')
    s.ekle(kutu(200, 150, 1000, 600, "#FFFDF5", "#C9A96E", 10, 2, kesik=True)); s.etiket_bandi(210, 160, 980, 580)
    s.ekle(circle(1100, 840, 60, "none", sw=4), circle(1100, 840, 44, "none", sw=2))
    return s

HEPSI = [V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12, V13, V14, V15, V16, V17, V18, V19]
if __name__ == "__main__":
    for i, fn in enumerate(HEPSI, 1):
        kaydet(fn(), OUT, kod(int(fn.__name__[1:]))); print("ok", fn.__name__)
