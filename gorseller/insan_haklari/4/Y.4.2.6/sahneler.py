"""Y.4.2.6 Hak ve özgürlüklere saygı gösterir · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire, ses_dalgasi
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.2.6"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
def bos_daire(x, y, r=55): return soru_daire(x, y, r)
def hoparlor(cx, cy, b):
    return (rect(cx - b * 0.9, cy - b * 0.3, b * 0.4, b * 0.6, P["koyu_gri"], sw=2) +
            poly([(cx - b * 0.5, cy - b * 0.3), (cx - b * 0.05, cy - b * 0.7), (cx - b * 0.05, cy + b * 0.7), (cx - b * 0.5, cy + b * 0.3)], P["koyu_gri"], sw=2) +
            ses_dalgasi(cx + b * 0.1, cy, b * 0.3, n=3, yon=0))

def V01():  # Kerem kapalı oda kapısını çalıp bekliyor (özel alana saygı)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FBF3E4"), zemin(W, 760, "#D9C2A0"), kapi(900, 885, 560, acik=False))
    s.ekle(kisi("kerem_yan_duz", 560, 885), ses_dalgasi(720, 560, 30, n=3, yon=0))
    s.kaydet(yol("V01"))

def V02():  # kütüphanede okuyan çocuklar; ses simgesinin üstünde çarpı
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("ece_yan_oturan", 500, 890), masa(800, 885, 420, 230), esya("kitap_acik", 760, 655, 45), esya("kitap_acik", 880, 655, 45), kisi("ayse_yan_oturan", 1100, 890, ayna=True))
    s.ekle(circle(1380, 600, 110, "#FFFFFF", sw=5), hoparlor(1375, 600, 90), carpi(1380, 600, 150, P["kirmizi"]))
    s.kaydet(yol("V02"))

def V03():  # sınıfta Ayşe konuşuyor (boş balon), diğerleri ona dönük dinliyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ayse_on_gosteren", 420, 885), balon(280, 230, 320, 110, 430, 450))
    for i, ad in enumerate(["kerem", "ece", "yusuf"]): s.ekle(kisi(f"{ad}_yan_oturan", 850 + i * 230, 890, ayna=True))
    s.kaydet(yol("V03"))

def V04():  # Yusuf, Ece'nin boya kalemini kullanmadan önce izin istiyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ece_yan_oturan", 520, 890), masa(800, 885, 400, 230), esya("kalemlik", 760, 655, 90), esya("boya_kalemi", 860, 655, 50), kisi("yusuf_yan_duz", 1150, 885, ayna=True))
    s.ekle(balon(1020, 250, 300, 110, 1140, 470), bos_daire(520, 410))
    s.kaydet(yol("V04"))

def V05():  # üç panel: her çocuk kendi seçtiği etkinlikte (seçme özgürlüğü)
    def pnl(ad, esy, h):
        return [rect0(0, 0, LW, LH, "#EAF4FB"), zemin(LW, 470, "#CFE3B8"), kisi(f"{ad}_on_duz", 300, 560, 360), esya(esy, 560, 560, h)]
    izgara([pnl("ayse", "satranc", 110), pnl("kerem", "futbol_topu", 90), pnl("ece", "tuval_sovale", 300)], 3, LW, LH, bant=90).kaydet(yol("V05"))

def V06():  # önce/sonra: parkta yere atılmış çöpler → çöpler kutuda, park temiz (ortak alan hakkı)
    def pnl(temiz):
        o = [rect0(0, 0, LW, LH, "#EAF4FB"), zemin(LW, 420, "#B8D99A"), agac_tepe(130, 430, 300, "#6FAF5A"), cop_kutusu(620, 520, 150)]
        if temiz: o.append(kisi("kerem_yan_duz", 440, 560, 340))
        else:
            for i, (x, y) in enumerate([(300, 500), (420, 540), (360, 470), (500, 490)]): o.append(cop(x, y, i % 3, 1.3))
        return o
    paneller([pnl(False), pnl(True)], LW, LH).kaydet(yol("V06"))

def V07():  # karşılaştırma: sol panelde sessiz dinleyen öğrenciler (tik), sağda bağıran öğrenci (çarpı)
    def pnl(bagir):
        o = [rect0(0, 0, LW, LH, "#FBF3E4"), zemin(LW, 440, "#E3D3BA"), rect(80, 70, 300, 180, "#3F6B4A", sw=6), kisi("ogrt_k_yan_duz", 430, 560, 440, ayna=True),
             kisi("kerem_yan_oturan", 600, 565, 300, ayna=True)]
        if bagir: o += [bagiran_balon(560, 90, 200, 90, 640, 270), carpi(720, 470, 60, P["kirmizi"])]
        else: o.append(tik(720, 470, 60))
        return o
    paneller([pnl(False), pnl(True)], LW, LH).kaydet(yol("V07"))

def _dolap(x, y, w, h, renk, acik=False):
    o = rect(x, y, w, h, "#C9D6DF", sw=3) + rect(x + 12, y + 12, w - 24, h - 24, renk if not acik else "#3B4752", sw=3)
    o += "".join(rect(x + 30, y + 40 + k * 22, w - 60, 8, "#FFFFFF" if not acik else "none", sw=1) for k in range(3))
    o += circle(x + w - 34, y + h / 2, 8, P["sari"], sw=2)
    return o
def V08():  # dolap gözleri: Kerem yalnızca kendi dolabını açıyor
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FBF3E4"), zemin(W, 780, "#D9C2A0"))
    renk = ["#E98FA0", "#4F9AD8", "#5E9A4E", "#D2483F", "#F2B544"]
    for i in range(5): s.ekle(_dolap(250 + i * 220, 330, 200, 440, renk[i], acik=(i == 0)))
    s.ekle(esya("okul_cantasi", 350, 700, 130), kisi("kerem_yan_duz", 170, 885))
    s.kaydet(yol("V08"))

def V09():  # masada kapalı, kilitli günlük; Ayşe yanından geçiyor, açmıyor
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FBF3E4"), zemin(W, 760, "#D9C2A0"), masa(600, 885, 420, 240))
    s.ekle(rect(520, 590, 180, 55, "#7A4A9A", rx=6, sw=3), rect(690, 605, 30, 25, P["sari"], rx=4, sw=2), circle(705, 600, 10, "none", sw=4))
    s.ekle(kisi("ayse_yan_yuruyen", 1100, 885))
    s.kaydet(yol("V09"))

def V10():  # veri: sınıfın hafta boyunca kazandığı "saygı yıldızları" (simge grafiği)
    gun = [(lambda cx, cy, b: yildiz5(cx, cy, b * 0.45), n) for n in (3, 5, 4, 6, 2)]
    simge_grafigi(gun, yol("V10"), sh=140, bas=230)

def V11():  # kontrol listesi: 4 davranış simgesi + yanında boş kutu
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"), rect(220, 40, 1160, 920, "#FFFDF4", rx=20, sw=4))
    sim = [lambda y: kapi(420, y + 85, 150, acik=False), lambda y: hoparlor(420, y + 10, 70),
           lambda y: esya("boya_kalemi", 420, y + 70, 120), lambda y: yuz(420, y + 10, 60, "mutlu")]
    for i, f_ in enumerate(sim):
        y = 140 + i * 215; s.ekle(f_(y), rect(560, y - 30, 560, 80, "#F3F7FA", rx=8, sw=2), bos_kutu(1180, y - 40, 100, 100, kenar=P["koyu_gri"]))
    s.kaydet(yol("V11"))

def V12():  # bisiklet sırası: Ayşe bisikletin yanında, Kerem ve Ece sıralarını bekliyor
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(esya("bisiklet", 480, 885, 260), kisi("ayse_yan_duz", 650, 885, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 950, 885, ayna=True), kisi("ece_yan_duz", 1170, 885, ayna=True), esya("kum_saati", 1400, 885, 140))
    s.kaydet(yol("V12"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
