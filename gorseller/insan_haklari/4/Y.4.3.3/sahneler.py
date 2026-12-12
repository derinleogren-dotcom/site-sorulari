"""Y.4.3.3 İnsanların hak ve özgürlükler bakımından eşit olduğunu bilir · görseller (yalnız PNG)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.3.3"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # okula giren farklı çocuklar (eğitim hakkı)
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    for i, ad in enumerate(["can", "zeynep", "kerem", "defne", "yusuf"]): s.ekle(kisi(f"{ad}_arka", 300 + i * 250, 885, 380 + (i % 2) * 30))
    s.kaydet(yol("V01"))

def V02():  # hastanede sırada farklı yaşlarda insanlar (sağlık hakkı)
    s = Sahne(W, H); s.ekle(arka("ap_hastane"))
    s.ekle(kisi("doktor_yan_duz", 250, 885))
    for i, ad in enumerate(["dede_yan_duz", "ayse_yan_duz", "isci_yan_duz", "nine_yan_duz", "ali_yan_duz"]): s.ekle(kisi(ad, 520 + i * 230, 885, ayna=True))
    s.kaydet(yol("V02"))

def V03():  # oy sandığı önünde sıradaki farklı yetişkinler (seçme hakkı)
    s = Sahne(W, H); s.ekle(arka("ap_sinif"), masa(330, 885, 300, 250), oy_sandigi(330, 635, 180))
    for i, ad in enumerate(["nine", "ciftci", "doktor", "isci", "anne"]): s.ekle(kisi(f"{ad}_yan_duz", 620 + i * 210, 885, ayna=True))
    s.ekle(oy_pusulasi(560, 560, 50))
    s.kaydet(yol("V03"))

def V04():  # kütüphanede ödünç kitap alan farklı kişiler
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"), masa(330, 885, 360, 250), esya("kitap_yigini", 330, 635, 110))
    for i, ad in enumerate(["dede", "elif", "kerem", "anne"]): s.ekle(kisi(f"{ad}_yan_duz", 640 + i * 240, 885, ayna=True))
    s.kaydet(yol("V04"))

def V05():  # 4 kimlik kartı: farklı çocuklar, aynı kart
    s = Sahne(W, 900); s.ekle(rect0(0, 0, W, 900, "#FFFFFF"))
    for i, ad in enumerate(["ece", "can", "zeynep", "yusuf"]): s.ekle(kimlik_karti(130 + (i % 2) * 720, 60 + (i // 2) * 420, 620, ad))
    s.kaydet(yol("V05"))

def V06():  # büyük şemsiye altında farklı insanlar (hakların herkesi koruması)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#D6E4EE"))
    def _kubbe(x):
        t = (x - 200) / 1200; return (1 - t) ** 2 * 330 + 2 * t * (1 - t) * (-60) + t * t * 330
    for k in range(140):
        x, y = (k * 197) % W, (k * 113) % 760
        if 170 < x < 1440 and y + 50 > _kubbe(min(max(x - 12, 200), 1400)) - 25: continue
        s.ekle(line(x, y, x - 12, y + 40, sw=3, color="#7FA7D8"))
    s.ekle(path("M200,330 Q800,-60 1400,330 Z", "#E07A3F", sw=5))
    for k in range(1, 6): s.ekle(path(f"M{200 + (k - 1) * 240},330 Q{320 + (k - 1) * 240},300 {440 + (k - 1) * 240},330", "#C8642F", sw=3))
    s.ekle(rect(792, 180, 16, 520, P["koyu_gri"], sw=0), zemin(W, 820, "#BFD3A8"))
    for i, ad in enumerate(["dede", "ece", "baba", "can", "nine", "kerem"]): s.ekle(kisi(f"{ad}_on_duz", 300 + i * 200, 885, 480 if ad in ("dede", "baba", "nine") else 360))
    s.kaydet(yol("V06"))

def V07():  # ortada kalp, çevresinde eşit uzaklıkta 6 kişi portresi
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    for i, ad in enumerate(["ece", "kerem", "defne", "ali", "zeynep", "can"]):
        a = math.radians(-90 + i * 60); x, y = 800 + 380 * math.cos(a), 500 + 380 * math.sin(a)
        s.ekle(line(800, 500, x, y, sw=5, color=P["gri"]), yuz_kirp(ad, x, y, 85))
    s.ekle(circle(800, 500, 120, "#FFF4D6", sw=4), kalp(800, 505, 80))
    s.kaydet(yol("V07"))

def V08():  # karşılaştırma: sol Ece maça alınmıyor (çarpı) · sağ Ece ve Kerem birlikte oynuyor (tik)
    def pnl(iyi):
        o = [rect0(0, 0, LW, LH, "#EAF4FB"), zemin(LW, 450, "#CFE3B8")]
        if iyi: o += [kisi("ece_yan_duz", 280, 560, 360), esya("futbol_topu", 400, 560, 60), kisi("kerem_yan_duz", 520, 560, 360, ayna=True), tik(700, 120, 70)]
        else: o += [kisi("kerem_on_gosteren", 470, 560, 360), bagiran_balon(330, 40, 230, 90, 460, 210), esya("futbol_topu", 600, 560, 60), kisi("ece_yan_duz", 170, 560, 360), soru_daire(170, 150, 45), carpi(720, 120, 70, P["kirmizi"])]
        return o
    paneller([pnl(False), pnl(True)], LW, LH).kaydet(yol("V08"))

def V09():  # herkese bir oy: 6 farklı yetişkinin altında birer oy pusulası
    s = Sahne(W, 800); s.ekle(rect0(0, 0, W, 800, "#FFFFFF"))
    for i, ad in enumerate(["dede", "anne", "doktor", "ciftci", "nine", "isci"]):
        x = 160 + i * 256; s.ekle(yuz_kirp(ad, x, 220, 95), oy_pusulasi(x, 520, 110))
    s.kaydet(yol("V09"))

def V10():  # doktor muayenesi: üç panelde farklı hastalar
    ic = [[rect0(0, 0, LW, LH, "#EEF5F8"), zemin(LW, 460, "#DCE7EE"), kisi("doktor_yan_duz", 250, 570, 470), kisi(h, 540, 570, 470 if h.split("_")[0] in ("dede", "isci") else 340, ayna=True)]
          for h in ["dede_yan_duz", "ece_yan_duz", "isci_yan_duz"]]
    izgara(ic, 3, LW, LH, bant=90).kaydet(yol("V10"))

def V11():  # parkta farklı insanlar parktan birlikte yararlanıyor
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("nine_yan_yuruyen" if "nine_yan_yuruyen" in D else "nine_yan_duz", 250, 885), kisi("baba_yan_duz", 520, 885), kisi("yusuf_yan_yuruyen", 800, 885),
           esya("bisiklet", 1100, 885, 220), kisi("zeynep_yan_duz", 1300, 885, ayna=True), esya("ucurtma", 1350, 300, 200))
    s.kaydet(yol("V11"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
