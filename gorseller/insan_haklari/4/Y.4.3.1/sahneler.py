"""Y.4.3.1 İnsanların farklılıklarına saygı gösterir · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.3.1"
LW, LH = 800, 600
COCUKLAR = ["ece", "kerem", "ayse", "yusuf", "defne", "ali", "zeynep", "can"]
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # sınıf fotoğrafı: sekiz farklı çocuk yan yana
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    for i, ad in enumerate(COCUKLAR): s.ekle(kisi(f"{ad}_on_duz", 170 + i * 180, 885, 380 + (i * 37) % 60))
    s.kaydet(yol("V01"))

def V02():  # aile kuşakları: dede, nine, baba, anne, Ece, Kerem
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    for i, ad in enumerate(["dede", "nine", "baba", "anne"]): s.ekle(kisi(f"{ad}_on_duz", 220 + i * 260, 885))
    s.ekle(kisi("ece_on_duz", 1250, 885), kisi("kerem_on_duz", 1430, 885))
    s.kaydet(yol("V02"))

def V03():  # meslekler: 6 panel
    ic = [[rect0(0, 0, LW, LH, "#EAF4FB"), zemin(LW, 500, "#DCE7EE"), kisi(f"{m}_on_duz", 400, 570, 480)] for m in ["doktor", "itfaiye", "ciftci", "esnaf", "bilimci", "isci"]]
    izgara(ic, 3, LW, LH, bant=80).kaydet(yol("V03"))

def V04():  # ilgi alanları: dört çocuk ve dört etkinlik (eşleştirme; eşyalar karışık sırada ayrı satırda)
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    for i, ad in enumerate(["ayse", "kerem", "defne", "ali"]):
        x = 230 + i * 380; s.ekle(kisi(f"{ad}_on_duz", x, 470, 360), circle(x, 520, 14, P["koyu_gri"], sw=0))
    for i, (e, h) in enumerate([("gitar", 220), ("futbol_topu", 110), ("satranc", 110), ("kitap_acik", 90)]):
        x = 230 + i * 380; s.ekle(circle(x, 640, 14, P["koyu_gri"], sw=0), esya(e, x, 900, h))
    s.kaydet(yol("V04"))

def V05():  # boy farkı: boy cetveli önünde farklı boylarda dört çocuk
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FBF3E4"), zemin(W, 820, "#D9C2A0"), boy_cetveli(120, 885, 700, 10))
    for i, (ad, b) in enumerate([("zeynep", 440), ("can", 360), ("ece", 400), ("emre", 470)]): s.ekle(kisi(f"{ad}_on_duz", 420 + i * 300, 885, b))
    s.kaydet(yol("V05"))

def V06():  # yemek tercihleri: üç farklı tabak, her birinin üstünde gülen yüz
    ic = [[rect0(0, 0, LW, LH, "#FFFDF4"), masa(400, 600, 700, 160), esya(e, 400, 440, h), yuz(400, 130, 70, "mutlu")] for e, h in [("salata", 150), ("pizza_dilim", 150), ("sebze_tabak", 140)]]
    izgara(ic, 3, LW, LH, bant=90).kaydet(yol("V06"))

def V07():  # yeni gelen Defne kenarda; Ece ona elini uzatıp oyuna çağırıyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("defne_yan_duz", 330, 885), soru_daire(330, 470, 55), kisi("ece_on_gosteren", 720, 885), balon(560, 230, 320, 110, 720, 460))
    s.ekle(kisi("kerem_yan_duz", 1150, 885, ayna=True), kisi("yusuf_yan_duz", 1350, 885, ayna=True), esya("futbol_topu", 1000, 885, 70))
    s.kaydet(yol("V07"))

def V08():  # iki çemberli şema: sol Ece'nin sevdikleri, sağ Kerem'in; ortak alan boş (kesik)
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    s.ekle(circle(620, 520, 380, "#E98FA0", sw=5, extra='fill-opacity="0.25"'), circle(980, 520, 380, "#4F9AD8", sw=5, extra='fill-opacity="0.25"'))
    s.ekle(esya("tuval_sovale", 420, 560, 200), esya("kitap_acik", 430, 760, 80), esya("satranc", 1190, 520, 90), esya("bisiklet", 1190, 760, 150))
    s.ekle(soru_daire(800, 520, 110))
    s.ekle(yuz_kirp("ece", 420, 210, 80), yuz_kirp("kerem", 1180, 210, 80))
    s.kaydet(yol("V08"))

def V09():  # dünya küresi çevresinde el ele çocuklar
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF4FB"), zemin(W, 800, "#CFE3B8"), esya("dunya_kure", 800, 760, 520))
    for i, ad in enumerate(["ali", "zeynep", "kerem"]): s.ekle(kisi(f"{ad}_on_duz", 150 + i * 160, 885, 380))
    for i, ad in enumerate(["defne", "can", "ece"]): s.ekle(kisi(f"{ad}_on_duz", 1130 + i * 160, 885, 380))
    s.kaydet(yol("V09"))

def V10():  # karşılaştırma: sol alay (Kerem işaret edip gülüyor, Can yalnız) çarpı · sağ birlikte oyun tik
    def pnl(iyi):
        o = [rect0(0, 0, LW, LH, "#EAF4FB"), zemin(LW, 450, "#CFE3B8")]
        if iyi: o += [kisi("kerem_yan_duz", 280, 560, 360), esya("futbol_topu", 400, 560, 60), kisi("can_yan_duz", 520, 560, 360, ayna=True), tik(700, 120, 70)]
        else: o += [kisi("kerem_on_gosteren", 250, 560, 360), bagiran_balon(110, 40, 230, 90, 240, 210), kisi("can_yan_duz", 560, 560, 360, ayna=True), soru_daire(560, 150, 45), carpi(720, 120, 70, P["kirmizi"])]
        return o
    paneller([pnl(False), pnl(True)], LW, LH).kaydet(yol("V10"))

def V11():  # renkli yapboz: farklı parçalar bir bütün; bir parça eksik (kesik)
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    renk = ["#E98FA0", "#4F9AD8", "#5E9A4E", "#D2483F", "#F2B544", "#7A4A9A"]
    a = 200; x0, y0 = 400, 200
    for r_ in range(3):
        for c in range(4):
            x, y = x0 + c * a, y0 + r_ * a
            if (r_, c) == (1, 2): s.ekle(rect(x, y, a, a, "none", sw=4, extra='stroke-dasharray="14 10"')); continue
            col = renk[(r_ * 4 + c) % 6]
            s.ekle(rect(x, y, a, a, col, sw=4))
            if c < 3: s.ekle(circle(x + a, y + a / 2, 28, col, sw=0))
            if r_ < 2: s.ekle(circle(x + a / 2, y + a, 28, col, sw=0))
    s.kaydet(yol("V11"))

def V12():  # veri: sınıfın sevdiği etkinlikler çubuk grafiği (simge eksen, sayı çizgileri boş)
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    x0, y0, bw, birim = 260, 800, 180, 85
    for k in range(9): s.ekle(line(x0, y0 - k * birim, 1450, y0 - k * birim, sw=1, color="#C9D6DF"))
    s.ekle(line(x0, y0, 1450, y0, sw=4), line(x0, y0, x0, y0 - 8 * birim - 20, sw=4))
    for k in range(1, 9): s.ekle(rect(x0 - 70, y0 - k * birim - 18, 50, 36, "#F3F7FA", sw=1.5))
    renk = ["#4F9AD8", "#5E9A4E", "#F2B544", "#E98FA0"]
    for i, ((e, h), n) in enumerate(zip([("gitar", 150), ("futbol_topu", 100), ("kitap_acik", 100), ("satranc", 110)], [4, 7, 5, 3])):
        x = x0 + 80 + i * 280; s.ekle(rect(x, y0 - n * birim, bw, n * birim, renk[i], sw=3), esya(e, x + bw / 2, y0 + 20 + h, h))
    s.kaydet(yol("V12"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
