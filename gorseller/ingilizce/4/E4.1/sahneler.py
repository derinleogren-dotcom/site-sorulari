"""E4.1 Classroom Rules (2018 programı): izin isteme (May I come in/go out?), basit rica (Give me the book, please), yönerge verme, 1-50 sayılar.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.nesne import ansiklopedi

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "E4.1"
ZEMIN = 885


def V01():  # May I come in?: Kerem açık kapıda (çantalı), saat 9'u geçiyor, öğretmen tahtada
    s = Sahne(W, H); s.ekle(gok(W, H, "#F6EEDD"), rect(-5, 860, W + 10, 60, P["acik_kahve"]))
    s.ekle(tahta(780, 170, 700, 360), saat(1530, 110, 55, 9, 10))
    s.ekle(kapi(120, 860, 260, 600, acik=True), kisi("kerem_yan_yuruyen", 290, 885))
    s.ekle(kisi("ogrt_k_yan_duz", 900, 885, ayna=True))
    s.ekle(balon(330, 140, 300, 110, 330, 470), balon(980, 560, 300, 100, 900, 380) if False else balon(1000, 40, 300, 100, 910, 330))
    return s


def V02():  # May I go out?: Ayşe sırasının yanında el kaldırmış, kapıyı gösteriyor; öğretmen masada
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_e_yan_oturan", 420, ZEMIN), kisi("ayse_on_gosteren", 1000, ZEMIN), kisi("yusuf_yan_oturan", 1350, ZEMIN, ayna=True))
    s.ekle(balon(1050, 170, 320, 110, 1000, 470), balon(150, 200, 300, 110, 420, 450))
    return s


def V03():  # rica: Ece, yanındaki Yusuf'tan cetveli istiyor; cetvel Yusuf'un masasında
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ece_yan_oturan", 450, ZEMIN), ik.masa(530, 695, 300, ZEMIN), esya("kitap_acik", 640, 697, 60))
    s.ekle(kisi("yusuf_yan_oturan", 1150, ZEMIN, ayna=True), ik.masa(770, 695, 300, ZEMIN), esya("cetvel", 900, 697, 35))
    s.ekle(balon(250, 150, 320, 110, 450, 450), balon(1100, 150, 320, 110, 1150, 450))
    return s


def _yon(t):
    o = [rect(-5, -5, 610, 610, "#F6EEDD", sw=0.01), rect(-5, 540, 610, 70, P["acik_kahve"])]
    if t == "tahta": o += [tahta(150, 90, 420, 260), rect(380, 130, 150, 170, "#3F6E4E", sw=0.01), path("M180,150 q40,-20 80,0 t80,0 M190,230 q40,-20 80,0", "none", sw=6, extra='style="stroke:#FFFFFF"'), kisi("ece_yan_yukari", 120, 580, boy=380)]
    elif t == "pencere": o += [pencere(260, 100, 240, 220, acik=True), kisi("kerem_yan_duz", 160, 580, boy=380)]
    elif t == "kapi": o += [kapi(330, 545, 170, 380), kisi("yusuf_yan_duz", 200, 580, boy=380)]
    elif t == "isik_ac": o += [lamba(300, 150, 120, True), kisi("ayse_on_duz", 300, 580, boy=330)]
    elif t == "isik_kapa": o += [karanlik(600, 600, .4), lamba(300, 150, 120, False), kisi("ayse_on_duz", 300, 580, boy=330)]
    else: o += [ansiklopedi(240, 360, 160, 50, renk=P["mavi"]), kisi("ece_yan_duz", 140, 580, boy=380), kisi("kerem_yan_duz", 470, 580, boy=380, ayna=True)]
    return o


def V04():  # yönergeler: tahtayı sil, pencereyi aç, kapıyı kapat, ışığı aç, ışığı kapat, kitabı ver
    return izgara([_yon(t) for t in ("tahta", "pencere", "kapi", "isik_ac", "isik_kapa", "kitap")], 3, 600, 600)


def _isik(acik):
    o = [parca("ap_sinif", 400, 600, yukseklik=600), lamba(560, 40, 60, acik)]
    for i, ad in enumerate(["ece", "kerem"]): o.append(kisi(f"{ad}_yan_oturan", 330 + i * 170, 595, boy=300, ayna=True))
    if not acik: o.insert(1, karanlik(800, 600, .5))
    return o


def V05():  # önce/sonra: sınıf karanlık / ışık açık
    return paneller([_isik(False), _isik(True)], 800, 600, bant=90)


def kalem_destesi(cx, yb, n, renk):
    """n kalemlik deste; 10'luk deste lastikle bağlı."""
    o = []; w = 22
    for i in range(n):
        x = cx - n * w / 2 + i * w
        o.append(grup([rect(0, 0, w - 2, 170, renk, rx=3, sw=2), poly([(0, 0), (w - 2, 0), ((w - 2) / 2, -26)], P["acik_kahve"], sw=2)], x, yb - 170))
    if n == 10: o.append(rect(cx - n * w / 2 - 6, yb - 100, n * w + 10, 18, P["kirmizi"], rx=6, sw=2))
    return "".join(o)


def V06():  # 10'luk desteler: 3 deste + 4 tek kalem (34); ikinci satır 4 deste + 7 tek (47)
    s = Sahne(W, 900)
    for r, (d, t) in enumerate([(3, 4), (4, 7)]):
        y = 40 + r * 430; s.ekle(rect(60, y, 1480, 400, "#FFFFFF", rx=18, sw=2.5))
        for i in range(d): s.ekle(kalem_destesi(220 + i * 260, y + 330, 10, P["sari"]))
        for i in range(t): s.ekle(kalem_destesi(220 + d * 260 + i * 44, y + 330, 1, P["mavi"]))
    return s


def V07():  # sınıf kuralları afişi: 5 satır; solda ikon (çöp kutusu, saat, kitap, el kaldıran çocuk portresi, mutlu yüz), sağda boş satır, en sağda tik
    s = Sahne(W, 1100)
    s.ekle(rect(200, 30, 1200, 1040, "#FFF8E6", rx=24, sw=4), rect(450, 60, 700, 100, P["kirmizi"], rx=16, sw=3)); s.etiket_bandi(450, 60, 700, 100)
    ik_ = [lambda x, y: cop_kutusu(x, y + 60, 120), lambda x, y: esya("saat_duvar", x, y, 120, capa="merkez"), lambda x, y: esya("kitap_acik", x, y, 90, capa="merkez"),
           lambda x, y: portre("yusuf", x, y, 60), lambda x, y: ik.yuz(x, y, 55, "mutlu")]
    for i, fn in enumerate(ik_):
        y = 250 + i * 165
        s.ekle(fn(330, y), rect(450, y - 45, 760, 90, "#FFFFFF", rx=12, sw=2)); s.etiket_bandi(450, y - 45, 760, 90)
        s.ekle(tik(1290, y, 70))
    return s


def V08():  # kural ihlali: Yusuf yere kâğıt atmış (çöp kutusu boş), Kerem sırasında oturuyor, Ece tahtaya bakıyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("yusuf_yan_duz", 600, ZEMIN), cop_kutusu(1000, 885, 140))
    for x, y in ((700, 870), (760, 880), (680, 885)): s.ekle(circle(x, y, 18, "#FFFFFF", sw=2.5))
    s.ekle(kisi("kerem_yan_oturan", 1250, ZEMIN, ayna=True), kisi("ece_yan_yukari", 250, ZEMIN, ayna=True))
    return s


def _izin(a):
    o = [rect(-5, -5, 810, 610, "#F6EEDD", sw=0.01), rect(-5, 560, 810, 50, P["acik_kahve"])]
    if a == 0: o += [kapi(440, 565, 200, 460), kisi("kerem_yan_duz", 330, 595, boy=340), balon(120, 60, 240, 80, 330, 240)]
    elif a == 1: o += [kapi(60, 565, 200, 460, acik=True), kisi("kerem_yan_yuruyen", 260, 595, boy=340), kisi("ogrt_k_yan_gosteren", 560, 595, boy=440, ayna=True), balon(500, 30, 240, 80, 560, 160)]
    else: o += [kisi("kerem_yan_oturan", 330, 595, boy=340), ik.masa(400, 435, 250, 595), esya("kitap_acik", 520, 437, 60)]
    return o


def V09():  # olay dizisi (karışık): [Kerem oturmuş] [kapıyı çalıyor] [öğretmen buyur diyor] → doğru 2-3-1
    return paneller([_izin(2), _izin(0), _izin(1)], 800, 600, bant=90)


def V10():  # resim grafiği: 4A, 4B, 4C sınıf mevcutları; her portre 5 öğrenci (30, 25, 35)
    s = Sahne(W, 900); x0, y0 = 60, 60
    for r, n in enumerate([6, 5, 7]):
        y = y0 + r * 270
        s.ekle(rect(x0, y, 260, 250, "#FFF8E6", sw=2.5), rect(x0 + 260, y, 1220, 250, "#FFFFFF", sw=2.5)); s.etiket_bandi(x0, y, 260, 250)
        for k in range(n): s.ekle(portre(COCUKLAR[k % 4], x0 + 380 + k * 160, y + 125, 65))
    return s


def V11():  # kütüphane: Ece görevliden kitap istiyor; görevli masada kitabı uzatıyor
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1050, ZEMIN, ayna=True), ik.masa(700, 700, 360, ZEMIN), esya("kitap_yigini", 800, 702, 90), ansiklopedi(930, 660, 90, 40, renk=P["kirmizi"]))
    s.ekle(kisi("ece_yan_duz", 480, ZEMIN))
    s.ekle(balon(200, 180, 320, 110, 470, 470), balon(1100, 120, 320, 110, 1050, 330))
    return s


def _durum(kapi_acik, isik):
    o = [rect(-5, -5, 810, 610, "#F6EEDD", sw=0.01), rect(-5, 560, 810, 50, P["acik_kahve"]), kapi(90, 565, 200, 440, acik=kapi_acik), pencere(470, 150, 220, 180), lamba(580, 20, 70, isik)]
    if not isik: o.insert(1, karanlik(800, 600, .35))
    return o


def V12():  # 4 durum: kapı açık/kapalı × ışık açık/kapalı (görsel seçenekli soru)
    return izgara([_durum(True, False), _durum(False, True), _durum(True, True), _durum(False, False)], 2, 800, 600, bant=80)


def V13():  # tombala kartı (1-50): 5×5 boş hücre, 6 hücre işaretli; sayılar sonra eklenir
    s = Sahne(W, 1100)
    s.ekle(rect(300, 30, 1000, 1040, P["mor"], rx=24, sw=3), rect(330, 60, 940, 120, "#FFFFFF", rx=14, sw=2.5)); s.etiket_bandi(330, 60, 940, 120)
    isa = {1, 7, 12, 13, 18, 24}
    for r in range(5):
        for c in range(5):
            x = 340 + c * 186; y = 210 + r * 168
            s.ekle(rect(x, y, 176, 158, "#FFFFFF", rx=10, sw=2.5)); s.etiket_bandi(x, y, 176, 158)
            if r * 5 + c in isa: s.ekle(circle(x + 88, y + 79, 62, "none", sw=0.01, extra=f'style="stroke:{P["kirmizi"]};stroke-width:8"'))
    return s


def V14():  # sınıfta projeksiyon: ışık kapalı, perdede boş görüntü; öğretmen yanında; çocuklar oturuyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"), karanlik(W, H, .45))
    s.ekle(rect(420, 90, 760, 430, "#FFFFFF", sw=3), rect(460, 130, 680, 350, "#E8F3FA", sw=0.01), mevsim_agaci(800, 450, 300, "yaz"))
    s.ekle(kisi("ogrt_e_yan_gosteren", 250, ZEMIN), kisi("ayse_yan_oturan", 900, ZEMIN, ayna=True), kisi("kerem_yan_oturan", 1250, ZEMIN, ayna=True))
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
