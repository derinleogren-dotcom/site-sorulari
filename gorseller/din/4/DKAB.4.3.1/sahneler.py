"""DKAB.4.3.1 Bireyin güzel ahlaklı olmasında dinin rolünü fark eder · görseller (insan yok, yazı yok; durum eşya ve hayvanlarla)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
from _calistir import calistir_hepsi
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.3.1"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # komşu kapısında örtülü yemek tepsisi (paylaşma)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F2E6CF"), zemin(W, 800, "#D8C3A0"))
    s.ekle(kapi(800, 800, 580, acik=False), paspas(800, 815, 330))
    s.ekle(ellipse(560, 805, 130, 22, "#C0C6CC"), kase(560, 790, 150, buharli=True), path("M470,725 Q560,660 650,725 Z", "#F7F1E3", sw=2))
    s.kaydet(yol("V01"))

def V02():  # kayıp cüzdan: parkta bankta cüzdan → kayıp eşya kutusunda (dürüstlük)
    a = [arka("ap_park", LW, LH) if False else parca("ap_park", 400, 600, yukseklik=600), cuzdan(250, 520, 90)]
    b = [rect0(0, 0, LW, LH, "#EAF1F6"), zemin(LW, 470, "#CFD8DF"), p("okul_kapisi", 250, 480, h=300), rect(450, 330, 240, 200, "#F29E4C", rx=8), cuzdan(570, 420, 90)]
    panel_sahne(f"{KOD}_V02", OUT, [a, b], oklar=True)

def V03():  # kapı önünde kediye su ve mama kabı (merhamet)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E3F1FA"), zemin(W, 760, "#D8D2C4"), rect0(200, 160, 1000, 600, "#F2E6CF"))
    s.ekle(kapi(700, 760, 520, acik=False), p("kedi", 1150, 850, h=200, ayna=True), kase(980, 850, 120, renk=P["acik_mavi"], buharli=False), kase(870, 850, 100, renk="#C99B6A", buharli=False))
    s.kaydet(yol("V03"))

def _park(cop_var):
    o = [rect0(0, 0, LW, LH, "#E3F1FA"), zemin(LW, 470, P["cimen"]), agac_tepe(130, 480, 300, P["yesil"])]
    sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4"); from _ihvd import cop_kutusu, cop
    o.append(cop_kutusu(680, 520, 130))
    if cop_var: o += [cop(250, 520, 0), cop(420, 560, 1), cop(560, 500, 2), cop(330, 470, 0, 0.8), cop(470, 575, 1, 0.9)]
    return o
def V04():  # önce/sonra: çöplü park → temiz park
    panel_sahne(f"{KOD}_V04", OUT, [_park(True), _park(False)], oklar=True)

def V05():  # askıda ekmek: fırın vitrininde askıya asılmış ekmek poşetleri
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7EEDD"), zemin(W, 780, "#D8C3A0"))
    s.ekle(rect(200, 140, 1200, 640, "#C8693E", sw=4), rect(260, 200, 700, 400, "#FFF4D6", sw=4))
    for i in range(4): s.ekle(p("ekmek", 360 + i * 170, 560, h=80), p("ekmek", 360 + i * 170, 430, h=80))
    s.ekle(line(260, 330, 960, 330, sw=6, color=P["kahve"]), line(1040, 300, 1340, 300, sw=8, color=P["kahve"]))
    for i in range(3):
        x = 1090 + i * 100
        s.ekle(line(x, 300, x, 340, sw=3), rect(x - 38, 340, 76, 140, "#FFFFFF", rx=8), p("ekmek", x, 470, h=40))
    s.ekle(kapi(1190, 780, 260, acik=False) if False else rect(1040, 520, 300, 260, "#9C6B43", sw=4))
    s.kaydet(yol("V05"))

def V06():  # ağaçta kuş evi ve yem kabı, serçeler (hayvanlara merhamet)
    s = Sahne(W, H); s.ekle(gok(W, H, "#E3F1FA"), zemin(W, 800, P["cimen"]))
    s.ekle(agac_tepe(700, 810, 760, P["yesil"]), kus_evi(980, 470, 150), line(900, 480, 1060, 480, sw=10, color=P["kahve"]))
    s.ekle(p("serce", 1120, 480, h=90, ayna=True), p("serce", 1280, 810, h=90), ellipse(1200, 800, 60, 14, "#C99B6A", sw=2))
    s.kaydet(yol("V06"))

def V07():  # olay sırası karışık: [onarılmış cam] [kırık cam + top] [kapıda top ve özür kartı]; doğru 2-3-1
    a = [rect0(0, 0, LW, LH, "#F2E6CF"), kirik_cam_pencere(220, 100, 360, 300, False), rect0(0, 470, LW, 130, "#D8C3A0")]
    b = [rect0(0, 0, LW, LH, "#F2E6CF"), kirik_cam_pencere(220, 100, 360, 300, True), rect0(0, 470, LW, 130, "#D8C3A0"), parca("futbol_topu", 330, 540, yukseklik=80)]
    c = [rect0(0, 0, LW, LH, "#F2E6CF"), rect0(0, 470, LW, 130, "#D8C3A0"), kapi(400, 470, 400, acik=False), parca("futbol_topu", 230, 530, yukseklik=70),
         kart(500, 330, 130, 130, kalp(565, 380, 30))]
    panel_sahne(f"{KOD}_V07", OUT, [a, b, c])

def V08():  # kütüphane iade kutusu ve teslim edilen kitaplar (emanete özen)
    s = Sahne(W, H); s.ekle(parca("ap_kutuphane", W / 2, H, yukseklik=H))
    s.ekle(rect(620, 560, 360, 320, "#4A7FC1", rx=10), rect(680, 600, 240, 30, "#2E3B5E", rx=8), p("kitap_yigini", 1080, 880, h=140))
    s.kaydet(yol("V08"))

def _h(*g): return [rect0(0, 0, LW, LH, "#FFFFFF"), *g]
def V09():  # ızgara 2x3: komşu tepsisi, cüzdan, kedi kabı, çöp kutusu, yardım kolisi, kitap
    sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4"); from _ihvd import cop_kutusu
    ic = [_h(kase(400, 450, 300), path("M250,315 Q400,200 550,315 Z", "#F7F1E3", sw=2)), _h(cuzdan(400, 420, 280)),
          _h(p("kedi", 500, 500, h=260, ayna=True), kase(280, 500, 160, renk=P["acik_mavi"], buharli=False)), _h(cop_kutusu(400, 520, 360)),
          _h(p("yardim_kolisi", 400, 520, h=360)), _h(p("kitap_yigini", 400, 500, h=300))]
    panel_sahne(f"{KOD}_V09", OUT, ic, cols=3)

def V10():  # önce/sonra: bayat ekmek çöpte değil, kuşlara ufalanmış
    a = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 470, "#E3C79B"), masa(400, 600, 500, 200), p("ekmek", 400, 402, h=70)]
    b = [rect0(0, 0, LW, LH, "#E3F1FA"), zemin(LW, 470, P["cimen"])] + [circle0(300 + (i * 37) % 260, 510 + (i * 23) % 50, 6, "#E3C79B") for i in range(14)] + \
        [parca("serce", 300, 520, yukseklik=80), parca("serce", 520, 540, yukseklik=80, ayna=True), parca("serce", 650, 500, yukseklik=70, ayna=True)]
    panel_sahne(f"{KOD}_V10", OUT, [a, b], oklar=True)

def V11():  # karşılaştırma: açık kalmış musluk / kapalı musluk (israf)
    a = [rect0(0, 0, LW, LH, "#EAF1F6"), musluk(330, 170, 300, True)]
    b = [rect0(0, 0, LW, LH, "#EAF1F6"), musluk(330, 170, 300, False)]
    panel_sahne(f"{KOD}_V11", OUT, [a, b])

def V12():  # simge grafiği: sınıfın iyilik kumbarası, 4 hafta (kalp: 3, 6, 4, 7)
    simge_grafigi([(lambda x, y, b: kalp(x, y, b * 0.35), n) for n in (3, 6, 4, 7)], yol("V12"))

def V13():  # bayramda akraba ziyareti: salonda şeker ve çay, kapıda ayakkabılar
    s = Sahne(W, H); s.ekle(parca("ap_salon", W / 2, H, yukseklik=H))
    s.ekle(masa(700, 880, 480, 200), p("bayram_sekeri", 620, 684, h=120), p("cay_takimi", 800, 684, h=110))
    for i, c in enumerate([P["kahve"], P["kirmizi"], P["mavi"], P["kahve"]]): s.ekle(ayakkabi(1080 + i * 110, 880, 95, c))
    s.kaydet(yol("V13"))

def V14():  # sokak köpeği için kulübe ve mama kabı
    s = Sahne(W, H); s.ekle(parca("ap_park", W / 2, H, yukseklik=H))
    s.ekle(kulube(560, 880, 300), p("kopek", 900, 885, h=190, ayna=True), kase(760, 880, 110, renk="#C99B6A", buharli=False))
    s.kaydet(yol("V14"))

def V15():  # güzel ahlak ağacı: kökte Mushaf, 5 boş meyve (doğruluk, merhamet, yardımlaşma, temizlik, saygı)
    s = Sahne(W, 1000); s.ekle(zemin(W, 760, "#B58A5A"))
    s.ekle(mushaf(800, 940, 110), poly([(760, 770), (840, 770), (825, 440), (775, 440)], P["kahve"]))
    for dx, dy, r in [(-200, 0, 200), (200, 0, 200), (0, -110, 220), (-90, 70, 180), (90, 70, 180)]: s.ekle(circle(800 + dx, 380 + dy, r, P["yesil"], sw=3))
    for x, y in [(590, 350), (800, 200), (1010, 350), (670, 500), (930, 500)]: s.ekle(kalp(x, y, 55, "#FFFFFF"))
    s.kaydet(yol("V15"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
