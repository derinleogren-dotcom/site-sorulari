"""Y.4.2.5 Hak ve özgürlüklerin ihlal edildiği durumların çözümünde üstlenebileceği sorumluluklar · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire
from vektorkit.nesne import mantar_pano, raptiye
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.2.5"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # Kerem kenardaki Ayşe'yi oyuna çağırıyor
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("ayse_yan_duz", 300, 885), kisi("kerem_on_gosteren", 700, 885), esya("futbol_topu", 850, 885, 70), kisi("yusuf_yan_duz", 1150, 885, ayna=True), balon(560, 260, 320, 110, 700, 470))
    s.kaydet(yol("V01"))

def V02():  # Ece öğretmenine yaşadığı sorunu anlatıyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_duz", 500, 885), kisi("ece_yan_duz", 760, 885, ayna=True), balon(700, 250, 330, 110, 770, 470))
    s.kaydet(yol("V02"))

def V03():  # sınıf kuralları panosu: 5 boş satır, yanlarında tik
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), mantar_pano(300, 60, 1000, 760))
    s.ekle(rect(400, 110, 800, 90, P["acik_sari"], rx=8, sw=3))
    for i in range(5):
        y = 250 + i * 110; s.ekle(rect(480, y, 700, 80, "#FFFFFF", rx=8, sw=3), tik(430, y + 40, 50))
    s.kaydet(yol("V03"))

def V04():  # okul meclisi toplantısı: masa çevresinde çocuklar ve öğretmen
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("kerem_yan_oturan", 430, 890), kisi("ece_yan_oturan", 600, 890), masa(830, 885, 460, 260), esya("kitap_acik", 780, 625, 40), oy_pusulasi(900, 600, 40),
           kisi("ayse_yan_oturan", 1080, 890, ayna=True), kisi("yusuf_yan_oturan", 1250, 890, ayna=True), kisi("ogrt_e_yan_duz", 1450, 885, ayna=True))
    s.kaydet(yol("V04"))

def V05():  # öneri kutusu: Yusuf katlanmış kâğıdı kutuya atıyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(masa(950, 885, 260, 250), rect(880, 495, 140, 140, "#4A7FC1", rx=8), rect(910, 505, 80, 14, P["kontur"], sw=1), kisi("yusuf_yan_duz", 700, 885), rect(800, 600, 50, 36, "#FFFFFF", sw=2))
    s.kaydet(yol("V05"))

def V06():  # çözüm akışı: sorun (üzgün yüz) → konuşma (iki balon) → çözüm (mutlu yüz); altında boş kutular
    s = Sahne(W, 700)
    s.ekle(yuz(250, 260, 120, "uzgun"), ok(420, 260, 560, 260, sw=8), balon(600, 150, 200, 90, 640, 300), balon(820, 200, 200, 90, 950, 330),
           ok(1060, 260, 1200, 260, sw=8), yuz(1340, 260, 120, "mutlu"))
    for x in (110, 610, 1200): s.ekle(bos_kutu(x, 470, 290, 120, kenar=P["koyu_gri"]))
    s.kaydet(yol("V06"))

def V07():  # Ece ve Ayşe masada afiş hazırlıyor (boş afiş, boya kalemleri)
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ece_yan_oturan", 500, 890), masa(800, 885, 420, 260), rect(640, 590, 320, 36, "#FFFFFF", sw=3), esya("boya_kalemi", 900, 626, 60), kisi("ayse_yan_oturan", 1100, 890, ayna=True))
    s.ekle(rect(1200, 150, 300, 380, "#FFFFFF", sw=4), yuz(1350, 260, 60, "mutlu"), rect(1230, 360, 240, 30, "#F3F7FA", sw=2), rect(1230, 410, 240, 30, "#F3F7FA", sw=2))
    s.kaydet(yol("V07"))

def V08():  # karar ağacı: durum kutusu → iki yol → iki sonuç yüzü (biri boş)
    s = Sahne(W, 1000)
    s.ekle(bos_kutu(600, 60, 400, 150, kenar=P["mavi"]), line(800, 210, 450, 450, sw=6), line(800, 210, 1150, 450, sw=6))
    s.ekle(bos_kutu(250, 450, 400, 140, kenar=P["yesil"]), bos_kutu(950, 450, 400, 140, kenar=P["kirmizi"]))
    s.ekle(line(450, 590, 450, 700, sw=6), line(1150, 590, 1150, 700, sw=6), yuz(450, 810, 100, "mutlu"), soru_daire(1150, 810, 100))
    s.kaydet(yol("V08"))

def V09():  # önce/sonra: kantin önünde karışık kalabalık → düzenli sıra
    a = [rect0(0, 0, LW, LH, "#F7F1E3"), zemin(LW, 470, "#E3D3BA"), esya("kantin_tezgah", 130, 590, 220),
         kisi("kerem_yan_duz", 330, 590, 300, ayna=True), kisi("ece_yan_duz", 400, 570, 300), kisi("yusuf_yan_duz", 500, 595, 300, ayna=True), kisi("ayse_on_duz", 600, 575, 300)]
    b = [rect0(0, 0, LW, LH, "#F7F1E3"), zemin(LW, 470, "#E3D3BA"), esya("kantin_tezgah", 130, 590, 220)] + \
        [kisi(f"{ad}_yan_duz", 330 + i * 125, 590, 300, ayna=True) for i, ad in enumerate(["kerem", "ece", "yusuf", "ayse"])]
    paneller([a, b], LW, LH).kaydet(yol("V09"))

def _giris(rampa):
    o = [rect0(0, 0, LW, LH, "#E3F1FA"), zemin(LW, 500, "#CFC7B8"), rect(180, 440, 440, 60, "#B9B2A3", sw=3), esya("okul", 400, 442, 280)]
    for i in range(3): o.append(rect(340 - i * 15, 440 + i * 20, 120 + i * 30, 20, "#A8A091", sw=2))
    if rampa: o.append(poly([(620, 440), (790, 500), (620, 500)], "#9FB8C8", sw=3) + line(620, 425, 790, 485, sw=4, color=P["koyu_gri"]))
    return o
def V10():  # önce/sonra: okul girişinde yalnız merdiven → rampa eklenmiş
    paneller([_giris(False), _giris(True)], LW, LH).kaydet(yol("V10"))

def V11():  # Kerem masada mektup yazıyor; pencereden muhtarlık görünüyor
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), zemin(W, 740, "#D9C2A0"), rect(1000, 120, 440, 330, "#D6ECF8", sw=6), esya("muhtarlik", 1220, 440, 220))
    s.ekle(kisi("kerem_yan_oturan", 520, 885), masa(785, 885, 380, 215), esya("mektup", 720, 670, 70), esya("kalem", 820, 670, 25))
    s.kaydet(yol("V11"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
