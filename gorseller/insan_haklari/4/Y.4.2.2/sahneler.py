"""Y.4.2.2 İnsan olma sorumluluğunu taşımanın yollarını açıklar · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.2.2"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # Kerem kapı önünde kediye mama veriyor
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E3F1FA"), zemin(W, 780, "#D8D2C4"), rect0(150, 160, 700, 620, "#F2E6CF"), kapi(500, 780, 500, acik=False))
    s.ekle(kisi("kerem_yan_egilmis", 900, 885), kase(1070, 880, 110, renk="#C99B6A", buharli=False), esya("kedi", 1240, 885, 190, ayna=True))
    s.kaydet(yol("V01"))

def V02():  # Ece ve Ayşe parkta fidan dikiyor, sulama kabı
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("ece_yan_egilmis", 620, 885), filiz(800, 885, 150), ellipse(800, 885, 80, 16, "#6E4A2C"), kisi("ayse_yan_duz", 1000, 885, ayna=True), sulama_kabi(920, 720, 80))
    s.kaydet(yol("V02"))

def V03():  # Yusuf apartman kapısını dedeye açık tutuyor
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF1F6"), zemin(W, 820, "#CFC7B8"), rect0(250, 120, 1100, 700, "#E8D6BC"))
    s.ekle(kapi(760, 820, 600, acik=True), kisi("yusuf_yan_duz", 520, 885), kisi("dede_yan_duz", 1060, 885, ayna=True))
    s.kaydet(yol("V03"))

def V04():  # Ayşe atığı doğru geri dönüşüm kutusuna atıyor (3 renk kutu)
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    for i, r in enumerate([P["mavi"], P["sari"], P["yesil"]]): s.ekle(geri_donusum(820 + i * 200, 885, 230, r))
    s.ekle(kisi("ayse_yan_duz", 540, 885), cop(650, 640, 1, 0.9))
    s.kaydet(yol("V04"))

def V05():  # önce/sonra: Kerem açık kalmış musluğu kapatıyor
    a = [rect0(0, 0, LW, LH, "#EAF1F6"), musluk(420, 160, 260, True), kisi("kerem_yan_duz", 200, 590, 400)]
    b = [rect0(0, 0, LW, LH, "#EAF1F6"), musluk(420, 160, 260, False), kisi("kerem_yan_duz", 200, 590, 400)]
    paneller([a, b], LW, LH).kaydet(yol("V05"))

def V06():  # sınıfta Ece yere düşen kalemi Yusuf'a veriyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ece_on_gosteren", 700, 885), esya("kalem", 820, 620, 25), kisi("yusuf_yan_oturan", 1050, 890, ayna=True))
    s.kaydet(yol("V06"))

def V07():  # yardım kampanyası masası: koliler, kitaplar; Kerem kitap getiriyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(masa(800, 885, 520, 250), esya("yardim_kolisi", 700, 635, 150), esya("kitap_yigini", 900, 635, 110), kisi("kerem_yan_yuruyen", 400, 885), esya("kitap_yigini", 500, 720, 70))
    s.ekle(kisi("ogrt_e_yan_duz", 1200, 885, ayna=True))
    s.kaydet(yol("V07"))

def V08():  # hasta arkadaş ziyareti: Ayşe meyve sepetiyle, Ece yatakta (evde)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F3EEF8"), zemin(W, 760, "#D9C2A0"), pencere(1150, 140, 300, 260, gece=False))
    s.ekle(yatak(560, 860, 640, "#E98FA0"), circle(330, 700, 42, P["sac_kahve"], sw=3), circle(334, 722, 36, P["ten"], sw=3))
    s.ekle(kisi("ayse_yan_duz", 1080, 885, ayna=True), esya("meyve_sepeti", 960, 800, 90))
    s.kaydet(yol("V08"))

def _h(*g): return [rect0(0, 0, LW, LH, "#FFFFFF"), *g]
def V09():  # ızgara 2x3: fidan, kedi kabı, geri dönüşüm, musluk, kitap bağışı, yardım kolisi
    ic = [_h(filiz(400, 480, 300), ellipse(400, 480, 120, 22, "#6E4A2C")), _h(kase(300, 480, 180, renk="#C99B6A", buharli=False), esya("kedi", 540, 480, 260, ayna=True)),
          _h(geri_donusum(400, 520, 380, P["mavi"])), _h(musluk(330, 120, 300, True)), _h(esya("kitap_yigini", 400, 500, 300)), _h(esya("yardim_kolisi", 400, 520, 360))]
    izgara(ic, 3, LW, LH).kaydet(yol("V09"))

def V10():  # simge grafiği: sınıfın geri dönüşüme attığı şişe sayısı, 4 hafta (3, 5, 8, 6)
    sise = lambda x, y, b: cop(x - b * 0.12, y + b * 0.35, 1, b / 55)
    simge_grafigi([(sise, n) for n in (3, 5, 8, 6)], yol("V10"))

def V11():  # hayvan barınağı: Kerem ve baba köpeğe mama getiriyor
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kulube(1250, 885, 280), esya("kopek", 1020, 885, 180, ayna=True), kase(880, 880, 110, renk="#C99B6A", buharli=False))
    s.ekle(kisi("kerem_yan_duz", 650, 885), kisi("baba_yan_duz", 420, 885))
    s.kaydet(yol("V11"))

def V12():  # sahilde çöp toplayan çocuklar
    s = Sahne(W, H); s.ekle(arka("ap_sahil"))
    s.ekle(kisi("yusuf_yan_egilmis", 500, 885), cop(620, 870, 1), kisi("ece_yan_egilmis", 950, 885, ayna=True), cop(830, 875, 0), cop_kutusu(1300, 885, 180), cop(300, 860, 2))
    s.kaydet(yol("V12"))

def V13():  # karşılaştırma: boş odada lamba yanık, güneşli gün / lamba kapalı
    a = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 470, "#D9C2A0"), pencere(460, 110, 260, 220, gece=False), ampul_lamba(250, 200, 40, True)]
    b = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 470, "#D9C2A0"), pencere(460, 110, 260, 220, gece=False), ampul_lamba(250, 200, 40, False)]
    paneller([a, b], LW, LH).kaydet(yol("V13"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
