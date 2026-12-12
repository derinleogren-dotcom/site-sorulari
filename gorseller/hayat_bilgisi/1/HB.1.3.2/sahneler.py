"""HB.1.3.2 Aile yaşamında nezaket ve görgü kurallarına uygun davranabilme · 1. sınıf, 14-15. hafta."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.3.2"
LW, LH, ZY = 800, 620, 540


def kapi(x, zy, h=500, acik=False):
    if acik:
        return "\n".join([rect(x - 120, zy - h, 240, h, "#3B3026", sw=4), rect(x - 150, zy - h, 50, h, P["kahve"], sw=4)])
    return "\n".join([rect(x - 120, zy - h, 240, h, P["kahve"], rx=4, sw=4), circle(x + 80, zy - h * 0.45, 11, P["sari"], sw=2)])


def V01():  # misafir karşılama: nine kapıda, Ece onu karşılıyor (balon), anne arkada
    s = Sahne(W, H); s.ekle(*ic_mekan(W, H, 790, duvar="#F3E9DA", taban=P["ahsap"]))
    s.ekle(kapi(1300, 795, 560, acik=True), kisi("nine_yan_duz", 1300, 795, ayna=True))
    s.ekle(kisi("ece_yan_duz", 950, 795), kisi("anne_yan_duz", 600, 795))
    s.ekle(balon(720, 150, 360, 120, 930, 380)); s.etiket_bandi(720, 150, 360, 120)
    s.kaydet(OUT + f"{KOD}_V01")


def V02():  # sofra: (a) Kerem tek başına yemeğe başlamış, anne ve baba henüz gelmemiş (b) herkes oturmuş, birlikte başlıyor
    def masa(): return [okul_sirasi_yan(240, ZY + 5, 340, 210), esya("salata", 330, ZY - 207, 50), esya("ekmek", 450, ZY - 207, 40)]
    a = ic_mekan(LW, LH, ZY, duvar="#FBF3E4") + masa() + [kisi("kerem_yan_oturan", 170, ZY + 5, 400),
                                                         kisi("anne_yan_duz", 720, ZY + 5, 500, ayna=True)]
    b = ic_mekan(LW, LH, ZY, duvar="#FBF3E4") + masa() + [kisi("kerem_yan_oturan", 170, ZY + 5, 400),
                                                         kisi("anne_yan_oturan", 650, ZY + 5, 500, ayna=True)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V02")


def V03():  # büyüğe yer verme: dede tek sandalyede oturuyor, Yusuf ayakta yanında
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(kisi("dede_yan_oturan", 760, 885), kisi("yusuf_yan_duz", 1080, 885, ayna=True))
    s.ekle(balon(1050, 200, 360, 120, 1080, 470)); s.etiket_bandi(1050, 200, 360, 120)
    s.kaydet(OUT + f"{KOD}_V03")


def V04():  # teşekkür: anne Ayşe'ye sandviç uzatıyor, Ayşe'nin balonu boş
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(kisi("anne_yan_duz", 950, 885, ayna=True), kisi("ayse_yan_duz", 690, 885), esya("sandvic", 815, 640, 60))
    s.ekle(balon(330, 220, 360, 120, 670, 460)); s.etiket_bandi(330, 220, 360, 120)
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # misafir ağırlama (karışık 3 panel): [çay ikramı] [kapı açılıyor, nine geliyor] [selamlaşma] -> doğru 2-3-1
    a = ic_mekan(LW, LH, ZY) + [okul_sirasi_yan(300, ZY + 5, 260, 200), esya("cay_takimi", 430, ZY - 197, 80),
                               kisi("nine_yan_oturan", 680, ZY + 5, 500, ayna=True), kisi("ece_yan_duz", 170, ZY + 5, 400)]
    b = ic_mekan(LW, LH, ZY, duvar="#F3E9DA") + [kapi(600, ZY + 5, 460, acik=True), kisi("nine_yan_duz", 600, ZY + 5, 500, ayna=True),
                                                kisi("anne_yan_gosteren", 250, ZY + 5, 500)]
    c = ic_mekan(LW, LH, ZY, duvar="#F3E9DA") + [kisi("nine_yan_duz", 520, ZY + 5, 500, ayna=True), kisi("ece_yan_duz", 300, ZY + 5, 400),
                                                balon(30, 30, 300, 100, 290, 150)]
    paneller([a, b, c], LW, LH).kaydet(OUT + f"{KOD}_V05")


calistir([V01, V02, V03, V04, V05], sys.argv)
