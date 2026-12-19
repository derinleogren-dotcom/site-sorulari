"""İTA.8.1.3 görselleri: gençlik döneminde fikir hayatını etkileyen kişiler ve olaylar. Görselde yazı yok."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from ink_ortak import *
from vektorkit.nesne import masa_ust, okul_sirasi_yan
OUT = os.path.dirname(os.path.abspath(__file__)); K = "ITA813"
S = SEHIR

def lamba(x, y, h=120):  # gaz lambası (kodla)
    return (ellipse(x, y - h * 0.15, h * 0.28, h * 0.15, P["kahve"], sw=3) + rect(x - h * 0.1, y - h * 0.32, h * 0.2, h * 0.1, P["sari"], sw=2)
            + f'<path d="M{f(x-h*0.18)},{f(y-h*0.32)} Q{f(x-h*0.3)},{f(y-h*0.7)} {f(x)},{f(y-h)} Q{f(x+h*0.3)},{f(y-h*0.7)} {f(x+h*0.18)},{f(y-h*0.32)} Z" fill="#FFF7D6" fill-opacity="0.85" {kontur(3)}/>'
            + ellipse(x, y - h * 0.55, h * 0.06, h * 0.12, P["turuncu"], sw=0))

def V01():  # gizli toplantı: gece, masa başında dört kişi, lamba, kapalı perde
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#3E4A5E", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    s.ekle(rect(1180, 120, 300, 360, "#1F2A3D", sw=4), f'<path d="M1180,120 Q1260,300 1200,480 L1180,480 Z M1480,120 Q1400,300 1460,480 L1480,480 Z" fill="#8A3A3A" {kontur(3)}/>',
           circle(1400, 200, 30, "#F4F1DE", sw=0))
    s.ekle(f'<ellipse cx="760" cy="560" rx="560" ry="420" fill="#FFF7D6" fill-opacity="0.18"/>')
    s.ekle(parca("baba_yan_oturan", 400, ZY, yukseklik=470), parca("ogrt_e_yan_oturan", 1120, ZY, yukseklik=470, ayna=True))
    s.ekle(masa_ust(470, 610, 580, 40), rect(510, 650, 30, ZY - 650, P["kahve"]), rect(980, 650, 30, ZY - 650, P["kahve"]))
    s.ekle(lamba(760, 612, 150), parca("gazete", 600, 612, yukseklik=80), parca("eski_kitap", 920, 612, yukseklik=70))
    return s

def V02():  # elle yazılan gizli gazete: masa üstü, kâğıtlar, divit, mum ışığı
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#C8A27A", sw=0), f'<g stroke="#B08A62" stroke-width="3">' + "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}"/>' for y in range(60, 1000, 120)) + '</g>')
    for i, (x, y, a) in enumerate(((260, 200, -6), (640, 160, 3), (1010, 230, -2))):
        s.ekle(f'<g transform="rotate({a} {x+150} {y+250})"><rect x="{x}" y="{y}" width="330" height="460" fill="#FBF6E6" {kontur(3)}/>'
               + "".join(f'<line x1="{x+30}" y1="{y+60+k*34}" x2="{x+300-(k%3)*40}" y2="{y+60+k*34}" stroke="#4A4A4A" stroke-width="5" stroke-linecap="round" stroke-dasharray="{14+k%4*6} 9"/>' for k in range(12)) + '</g>')
    s.ekle(parca("hat_kalem", 1380, 820, yukseklik=200), lamba(240, 900, 220))
    s.ekle(kutu(560, 760, 520, 150, "#FFFFFF", KOYU, 14, 3)); s.etiket_bandi(570, 770, 500, 130)
    return s

def V03():  # harita: Manastır, Selanik, İstanbul, Şam halkaları (gençlik yılları ve Vatan ve Hürriyet)
    return tarihi_harita((19.0, 31.0, 41.0, 44.0), halkalar=[S["Manastır"], S["Selanik"], S["İstanbul"], S["Şam"]],
                         oklar=[[S["İstanbul"], (31.5, 36.0), S["Şam"]], [S["Şam"], (30.0, 35.0), (25.0, 38.5), S["Selanik"]]], alt_bant=110)

def V04(): return kitap_kapaklari(3)
def V05(): return kitap_kapaklari(4)

def V06():  # Meşrutiyet kutlaması: hükümet binası önünde bayraklar ve kalabalık
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EAF3FA", sw=0), zemin_seridi(1600, ZY, 100, renk=P["yer_gri"]))
    s.ekle(parca("kongre_bina", 800, ZY - 60, genislik=1000))
    for x0, x1 in ((0, 800), (800, 1600)):
        s.ekle(f'<path d="M{x0},90 Q{(x0+x1)/2},180 {x1},90" fill="none" stroke="{KOYU}" stroke-width="4"/>')
        for k in range(1, 8):
            tx = x0 + (x1 - x0) * k / 8; ty = 90 + 45 * (1 - (2 * k / 8 - 1) ** 2) - 2
            s.ekle(f'<polygon points="{tx-30},{ty} {tx+30},{ty} {tx},{ty+70}" fill="{"#C8102E" if k % 2 else "#FFFFFF"}" {kontur(2.5)}/>')
    for i, (ad, x) in enumerate((("esnaf_yan_gosteren", 180), ("dede_yan_duz", 380), ("nine_on_duz", 560), ("baba_on_duz", 1040), ("anne_yan_gosteren", 1230), ("osmanli_asker", 1420))):
        s.ekle(parca(ad, x, ZY + 50, yukseklik=360, ayna=(x > 800 and "yan" in ad)))
    s.etiket_bandi(620, ZY + 10, 360, 80); return s

def V07():  # Avrupa'dan Osmanlı'ya fikir akımlarının yayılışı (Paris'ten oklar)
    P_ = (2.35, 48.86)
    return tarihi_harita((-6.0, 33.0, 40.0, 55.0), halkalar=[P_, S["İstanbul"], S["Selanik"]],
                         oklar=[[P_, (12.0, 47.5), (20.0, 43.0), S["Selanik"]], [P_, (14.0, 49.0), (24.0, 45.5), S["İstanbul"]]], alt_bant=110)

def V08():  # yabancı dil dersi: tahta (yazı bandı boş), öğretmen, sıralar
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#EEF2E6", sw=0), zemin_seridi(1600, ZY, 100, renk=P["ahsap"]))
    s.ekle(rect(260, 110, 880, 400, "#2F4F3A", rx=8, sw=5), rect(240, 510, 920, 22, P["kahve"]))
    s.ekle(kutu(320, 170, 760, 120, "#2F4F3A", "#FFFFFF", 6, 3, kesik=True), kutu(320, 330, 500, 120, "#2F4F3A", "#FFFFFF", 6, 3, kesik=True))
    s.etiket_bandi(330, 180, 740, 100).etiket_bandi(330, 340, 480, 100)
    s.ekle(parca("ogrt_k_yan_gosteren", 1320, ZY, yukseklik=620, ayna=True), rect(40, 160, 180, 240, "#F6ECD2", sw=3), circle(130, 280, 60, "none", sw=3))
    for dx in (330, 660, 990): s.ekle(okul_sirasi_yan(dx, ZY, 220, 170))
    return s

def V09():  # kütüphanede okuyan genç (yetişkin figür) — okuma alışkanlığı
    s = Sahne(1600, 1000); ZY = 900
    s.ekle(rect(0, 0, 1600, ZY, "#F6F0E4", sw=0), zemin_seridi(1600, ZY, 100, renk=P["kahve"]))
    for x in (220, 560, 1380): s.ekle(parca("kitaplik", x, ZY, yukseklik=720))
    s.ekle(masa_ust(760, 620, 480, 36), rect(790, 656, 28, ZY - 656, P["kahve"]), rect(1180, 656, 28, ZY - 656, P["kahve"]))
    s.ekle(parca("ogrt_e_yan_oturan", 860, ZY, yukseklik=460), parca("kitap_acik", 1000, 622, yukseklik=60), parca("kitap_yigini", 1150, 622, yukseklik=130))
    return s

def V10(): return ogrenciler_balonlu(["zeynep", "can", "defne"])
def V11(): return ogrenciler_balonlu(["emre", "elif"], W=1400)
def V12(): return bos_kartlar(5)
def V13(): return bos_agac()
def V14(): return bos_kavram(5)
def V15(): return bos_tablo(3, 3, ikonlar=["eski_kitap", "gazete", "mektup"])
def V16(): return bos_eslestir(4)
def V17(): return zaman_bos(5, isaretli=3)

def V18():  # belge: mektup zarfı ve açık mektup (metin alanı boş)
    s = Sahne(1600, 1000)
    s.ekle(f'<g transform="rotate(-8 420 600)"><rect x="140" y="420" width="560" height="360" fill="#EAD9B4" {kontur(3)}/><path d="M140,420 L420,620 L700,420" fill="none" {kontur(3)}/></g>', circle(300, 560, 40, "#9b1d3a", sw=2))
    s.ekle(f'<path d="M700,90 H1440 V900 H700 Z" fill="#FBF6E6" {kontur(3)}/>', kutu(750, 150, 640, 640, "#FFFDF5", "#C9A96E", 8, 2, kesik=True))
    s.etiket_bandi(760, 160, 620, 620); return s

HEPSI = [V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12, V13, V14, V15, V16, V17, V18]
if __name__ == "__main__":
    for fn in HEPSI: kaydet(fn(), OUT, f"{K}_V{int(fn.__name__[1:]):02d}"); print("ok", fn.__name__)
