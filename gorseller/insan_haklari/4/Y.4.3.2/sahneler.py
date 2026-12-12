"""Y.4.3.2 Adalet ve eşitlik kavramlarını birbiriyle ilişkili olarak açıklar · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire, dilim_cember
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.3.2"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
def kutu_ahsap(x, zy, w, h): return rect(x - w / 2, zy - h, w, h, "#C89B62", sw=3) + line(x - w / 2, zy - h / 2, x + w / 2, zy - h / 2, sw=2)
def kurabiye(cx, cy, r=26):
    return circle(cx, cy, r, "#D9A15A", sw=2.5) + "".join(circle(cx + dx * r, cy + dy * r, r * 0.13, "#5A3A22", sw=0) for dx, dy in [(-0.4, -0.3), (0.3, -0.2), (0, 0.35), (0.35, 0.3)])

def _cit(destek):  # destek: her çocuğun altındaki kutu sayısı
    o = [rect0(0, 0, LW, LH, "#EAF4FB"), rect0(0, 180, LW, 100, "#8CC46E"), esya("futbol_topu", 400, 262, 34), zemin(LW, 520, "#D9C2A0")]
    o.append(rect0(0, 275, LW, 245, "#B07A4A"))
    for k in range(17): o.append(rect(k * 48, 265, 40, 255, "#C8915A", sw=2))
    for i, (ad, b) in enumerate([("emre", 400), ("ece", 330), ("can", 235)]):
        x = 170 + i * 230; zy = 600
        for j in range(destek[i]): o.append(kutu_ahsap(x, zy - j * 90, 150, 90))
        o.append(kisi(f"{ad}_arka", x, zy - destek[i] * 90, b))
    return o
def V01():  # çit arkasından maç: sol her çocuğa bir kutu (eşit) · sağ ihtiyaca göre kutu (adil)
    paneller([_cit([1, 1, 1]), _cit([0, 1, 2])], LW, LH).kaydet(yol("V01"))

def V02():  # dört eşit dilimli pizza, çevresinde dört çocuk
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FFFDF4"), circle(800, 450, 300, "#FFFFFF", sw=4))
    s.ekle(circle(800, 450, 255, "#D9913E", sw=4), circle(800, 450, 220, "#F6C445", sw=0))
    for (dx, dy) in [(-120, -110), (90, -140), (140, -40), (-150, 40), (-60, 130), (110, 110), (-40, -30), (40, 60), (-130, -20), (60, -60), (150, 50), (-90, 180), (20, -170)]:
        s.ekle(circle(800 + dx, 450 + dy, 24, "#C8412F", sw=2), circle(800 + dx - 7, 450 + dy - 7, 5, "#E8735F", sw=0))
    for (dx, dy) in [(-80, -60), (30, -100), (100, 10), (-110, 90), (0, 150), (-170, -80), (170, -100), (60, 170)]:
        s.ekle(line(800 + dx - 14, 450 + dy + 6, 800 + dx + 14, 450 + dy - 6, sw=8, color="#3E8E3E"))
    for (dx, dy) in [(-30, -150), (80, -10), (-160, 110), (130, 170), (-10, 70)]:
        s.ekle(circle(800 + dx, 450 + dy, 9, "#3A3A3A", sw=0))
    s.ekle(line(800, 195, 800, 705, sw=6, color="#B86F25"), line(545, 450, 1055, 450, sw=6, color="#B86F25"))
    for (x, y), ad in zip([(800, 100), (1250, 450), (800, 800), (350, 450)], ["ece", "kerem", "ayse", "yusuf"]): s.ekle(yuz_kirp(ad, x, y, 75))
    s.kaydet(yol("V02"))

def _tabaklar(a, b):
    o = [rect0(0, 0, LW, LH, "#FFFDF4"), yuz_kirp("ali", 220, 120, 70), yuz_kirp("zeynep", 580, 120, 70)]
    for cx, n in ((220, a), (580, b)):
        o.append(ellipse(cx, 380, 160, 60, "#FFFFFF", sw=3))
        for k in range(n): o.append(kurabiye(cx - 90 + (k % 3) * 90, 370 - (k // 3) * 50))
    return o
def V03():  # önce/sonra: kurabiye 5-1 → 3-3
    paneller([_tabaklar(5, 1), _tabaklar(3, 3)], LW, LH).kaydet(yol("V03"))

def V04():  # dengedeki terazi: iki kefede üçer elma
    elmalar = lambda x, y: "".join(esya("elma", x - 60 + k * 60, y - 10, 70) for k in range(3))
    s = Sahne(W, 900); s.ekle(rect0(0, 0, W, 900, "#FFFFFF"), terazi_kod(800, 860, 900, 0, elmalar, elmalar)); s.kaydet(yol("V04"))

def _ayakkabi_pnl(ayni):
    o = [rect0(0, 0, LW, LH, "#FBF3E4"), zemin(LW, 440, "#E3D3BA")]
    for i, (ad, b, L) in enumerate([("emre", 420, 120), ("ece", 360, 95), ("can", 300, 70)]):
        x = 170 + i * 230; o.append(kisi(f"{ad}_on_duz", x, 480, b)); o.append(ayakkabi(x, 560, 95 if ayni else L, "#4F9AD8"))
    return o
def V05():  # sol herkese aynı numara ayakkabı · sağ herkese kendi numarası
    paneller([_ayakkabi_pnl(True), _ayakkabi_pnl(False)], LW, LH).kaydet(yol("V05"))

def V06():  # söz hakkı: dört çocuğun üstünde eşit süre gösteren saatler
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    for i, ad in enumerate(["kerem", "ece", "yusuf", "ayse"]):
        x = 420 + i * 260; s.ekle(kisi(f"{ad}_yan_oturan", x, 890, ayna=True), saat(x, 330, 60, 0, 15))
    s.ekle(kisi("ogrt_k_yan_duz", 170, 885))
    s.kaydet(yol("V06"))

def V07():  # ihtiyaca göre: gözlüklü Can tahtaya en yakın sırada oturuyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("can_yan_oturan", 430, 890, ayna=True), kisi("ece_yan_oturan", 750, 890, ayna=True), kisi("kerem_yan_oturan", 1050, 890, ayna=True), kisi("ayse_yan_oturan", 1330, 890, ayna=True))
    s.kaydet(yol("V07"))

def V08():  # koşu: tüm çocuklar aynı başlangıç çizgisinde, her biri kendi kulvarında
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF4FB"), poly([(560, 380), (1040, 380), (1600, 900), (0, 900)], "#C8644A", sw=0))
    for k in range(5): s.ekle(line(560 + k * 120, 380, k * 400, 900, sw=4, color="#FFFFFF"))
    s.ekle(rect0(0, 820, W, 16, "#FFFFFF"))
    for i, ad in enumerate(["ali", "defne", "kerem", "zeynep"]): s.ekle(kisi(f"{ad}_arka", 200 + i * 400, 830, 400))
    s.kaydet(yol("V08"))

def V09():  # kavram haritası: ortada terazi, iki yanda boş kutu, aralarında çift yönlü ok
    s = Sahne(W, 800); s.ekle(rect0(0, 0, W, 800, "#FFFFFF"), terazi_kod(800, 470, 360, 0))
    s.ekle(bos_kutu(100, 330, 360, 140, kenar=P["mavi"]), bos_kutu(1140, 330, 360, 140, kenar=P["yesil"]))
    s.ekle(egri_ok(280, 490, 1320, 490, bukum=-0.2, sw=6), egri_ok(1320, 490, 280, 490, bukum=0.2, sw=6))
    s.kaydet(yol("V09"))

def V10():  # veri: sınıf görevlerinin dağılımı (eşit: 3,3,3,3)
    simge_grafigi([(lambda cx, cy, b: yildiz5(cx, cy, b * 0.45), 3) for _ in range(4)], yol("V10"), sh=140)
def V11():  # veri: sınıf görevlerinin dağılımı (eşit değil: 5,1,4,2)
    simge_grafigi([(lambda cx, cy, b: yildiz5(cx, cy, b * 0.45), n) for n in (5, 1, 4, 2)], yol("V11"), sh=140)

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
