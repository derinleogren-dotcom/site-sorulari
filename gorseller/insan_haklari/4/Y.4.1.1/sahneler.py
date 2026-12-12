"""Y.4.1.1 İnsan olmanın niteliklerini açıklar · görseller (kadro + kod, yazı yok).
Çalıştır: python3 -I sahneler.py [V01 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.1"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # Ece salonda tuvale resim yapıyor (yaratıcılık, sanat)
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(esya("tuval_sovale", 980, 880, 420), kisi("ece_yan_duz", 760, 885), esya("boya_paleti", 640, 885, 70))
    s.kaydet(yol("V01"))

def V02():  # Kerem kütüphanede kitap okuyor (öğrenme, merak)
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("kerem_yan_oturan", 700, 885), masa(980, 885, 380, 250), esya("kitap_acik", 920, 640, 70), esya("kitap_yigini", 1080, 640, 110))
    s.kaydet(yol("V02"))

def V03():  # bahçede Ayşe'nin kitapları düşmüş, Yusuf eğilip topluyor (yardımlaşma)
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ayse_yan_duz", 520, 885), kisi("yusuf_yan_egilmis", 900, 885, ayna=True))
    for x, a in [(650, -10), (740, 15)]: s.ekle(parca("kitap_acik", x, 885, yukseklik=55, aci=a))
    s.ekle(esya("okul_cantasi", 430, 885, 120))
    s.kaydet(yol("V03"))

def V04():  # karşılaştırma: kuş hep aynı yuvayı yapar / Kerem legolarla farklı yapılar kurar
    a = [rect0(0, 0, LW, LH, "#E3F1FA"), dal(80, 330, 700), yuva(420, 340, 220), parca("serce", 600, 340, yukseklik=110, ayna=True)]
    b = [rect0(0, 0, LW, LH, "#FFF4E0"), zemin(LW, 520, "#E3C79B"), kisi("kerem_yan_oturan", 230, 590, 360),
         parca("lego", 470, 590, yukseklik=90), parca("lego", 600, 590, yukseklik=150), parca("lego", 720, 590, yukseklik=110)]
    paneller([a, b], LW, LH).kaydet(yol("V04"))

def V05():  # Ece ve Ayşe parkta konuşuyor (dil, iletişim), boş balonlar
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("ece_yan_duz", 620, 885), kisi("ayse_yan_duz", 980, 885, ayna=True))
    s.ekle(balon(330, 300, 330, 120, 600, 495), balon(1000, 300, 330, 120, 990, 495))
    s.kaydet(yol("V05"))

def V06():  # bilim insanı laboratuvarda mikroskopla inceliyor (düşünme, keşif)
    s = Sahne(W, H); s.ekle(arka("ap_lab"))
    s.ekle(kisi("bilimci_yan_oturan", 620, 885), esya("mikroskop", 900, 600, 200), esya("beherglas", 1040, 600, 90))
    s.kaydet(yol("V06"))

def V07():  # Yusuf sokakta büyükannenin alışveriş sepetini taşıyor (yardım, saygı)
    s = Sahne(W, H); s.ekle(arka("ap_sokak"))
    s.ekle(kisi("nine_yan_duz", 900, 885), kisi("yusuf_yan_yuruyen", 700, 885), esya("alisveris_sepeti", 800, 800, 120))
    s.kaydet(yol("V07"))

def V08():  # duygu kartları: mutlu, üzgün, şaşkın, kızgın (insanın duyguları)
    ic = [[rect0(0, 0, LW, LH, "#FFFFFF"), yuz(400, 300, 210, d)] for d in ("mutlu", "uzgun", "saskin", "kizgin")]
    paneller(ic, LW, LH, bant=90).kaydet(yol("V08"))

def V09():  # tablo: kedi / kuş / Kerem × yemek yer, uyur, kitap okur, resim yapar (tik/çarpı)
    s = Sahne(W, 1100); x0, y0, cw, ch, bas = 60, 40, 300, 240, 280
    satir = [lambda x, y: parca("kedi", x, y + 90, yukseklik=170), lambda x, y: parca("serce", x, y + 80, yukseklik=150),
             lambda x, y: kisi("kerem_on_duz", x, y + 110, 220)]
    sutun = [lambda x, y: esya("elma", x, y + 60, 110), lambda x, y: ellipse(x, y + 20, 80, 30, P["acik_mavi"]) + circle(x - 55, y - 5, 28, "#FFFFFF") + rect(x - 85, y + 20, 170, 30, P["mavi"], rx=10),
             lambda x, y: esya("kitap_acik", x, y + 50, 90), lambda x, y: esya("boya_paleti", x, y + 55, 100)]
    tablo = [[1, 1, 0, 0], [1, 1, 0, 0], [1, 1, 1, 1]]
    s.ekle(rect(x0, y0, bas + 4 * cw, ch * 4, "#FFFFFF", sw=3), rect(x0, y0, bas + 4 * cw, ch, "#FFF4D6", sw=3))
    for j, fn in enumerate(sutun): s.ekle(fn(x0 + bas + j * cw + cw / 2, y0 + ch / 2))
    for i, fn in enumerate(satir):
        y = y0 + (i + 1) * ch; s.ekle(line(x0, y, x0 + bas + 4 * cw, y, sw=3), fn(x0 + bas / 2, y + ch / 2 - 20))
        for j in range(4):
            cx = x0 + bas + j * cw + cw / 2
            s.ekle(tik(cx, y + ch / 2, 80) if tablo[i][j] else carpi(cx, y + ch / 2, 70))
    for j in range(5): s.ekle(line(x0 + bas + j * cw, y0, x0 + bas + j * cw, y0 + 4 * ch, sw=3))
    s.kaydet(yol("V09"))

def _bahce(): return [rect0(0, 0, LW, LH, "#E3F1FA"), zemin(LW, 500, "#9A7048")]
def V10():  # olay sırası karışık: [sulama] [fidan büyümüş] [tohum ekme]; doğru sıra 3-1-2
    a = _bahce() + [kisi("ece_yan_duz", 250, 560, 380), sulama_kabi(400, 420, 90), filiz(560, 520, 50)] + [line(540 + i * 12, 440, 545 + i * 12, 480, sw=3, color=P["mavi"]) for i in range(4)]
    b = _bahce() + [kisi("ece_on_duz", 220, 560, 380), parca("sonbahar_agaci", 520, 540, yukseklik=440) if False else agac_tepe(540, 540, 420, P["yesil"])]
    c = _bahce() + [kisi("ece_yan_egilmis", 330, 560, 380), ellipse(560, 515, 70, 18, "#6E4A2C")] + [circle0(530 + i * 25, 505, 6, "#E9D8A6") for i in range(3)]
    paneller([a, b, c], LW, LH).kaydet(yol("V10"))

def V11():  # sınıfta Ayşe parmak kaldırıp düşüncesini söylüyor, öğretmen dinliyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_duz", 330, 885), kisi("ayse_on_gosteren", 900, 885), kisi("kerem_yan_oturan", 1150, 885, ayna=True), kisi("ece_yan_oturan", 1390, 885, ayna=True))
    s.ekle(balon(830, 230, 300, 110, 900, 470))
    s.kaydet(yol("V11"))

def V12():  # parkta Kerem topunu Yusuf'la paylaşıyor (kesik yol: top Kerem'den Yusuf'a)
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("kerem_yan_duz", 520, 885), kisi("yusuf_yan_duz", 1080, 885, ayna=True))
    s.ekle(kesik_yol([(600, 700), (800, 560), (960, 700)], sw=5), esya("futbol_topu", 960, 760, 70))
    s.kaydet(yol("V12"))

def V13():  # Ece parkta köpeğe kapta su veriyor (merhamet)
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("ece_yan_egilmis", 640, 885), kase(820, 880, 120, dolu=True, renk=P["acik_mavi"], buharli=False), esya("kopek", 1000, 885, 180, ayna=True))
    s.kaydet(yol("V13"))

def V14():  # okul sahnesinde müzik aletleri, çocuklar arkadan izliyor (sanat)
    s = Sahne(W, H); s.ekle(arka("ap_sahne"))
    s.ekle(esya("gitar", 620, 640, 230), esya("davul_zurna", 950, 640, 200))
    for i, ad in enumerate(["ece", "kerem", "ayse"]): s.ekle(kisi(f"{ad}_arka", 500 + i * 300, 900, 330))
    s.kaydet(yol("V14"))

def _park(cop_var):
    o = [rect0(0, 0, LW, LH, "#E3F1FA"), zemin(LW, 470, P["cimen"]), agac_tepe(130, 480, 300, P["yesil"]), cop_kutusu(700, 520, 120)]
    if cop_var: o += [cop(250, 520, 0), cop(420, 560, 1), cop(560, 500, 2), cop(330, 470, 0, 0.8), cop(600, 570, 1, 0.9)]
    else: o += [kisi("kerem_yan_egilmis", 360, 580, 330), kisi("ayse_yan_duz", 560, 580, 330), cop(470, 545, 0)]
    return o
def V15():  # önce/sonra: çöplü park → Kerem ve Ayşe topluyor
    paneller([_park(True), _park(False)], LW, LH).kaydet(yol("V15"))

def V16():  # mutfakta aile sofrası: anne, baba, Ece birlikte yemekte (sevgi, aile)
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(kisi("anne_yan_oturan", 470, 885), masa(800, 885, 520, 300), kisi("ece_yan_oturan", 1130, 885, ayna=True))
    s.ekle(kase(680, 585, 120), tabak(820, 587, 150, "pilav"), tabak(940, 587, 110, "salata"))
    s.kaydet(yol("V16"))

def V17():  # karşılaştırma: arılar hep aynı peteği yapar / insanlar farklı evler yapar
    a = [rect0(0, 0, LW, LH, "#FFF7E0"), parca("ari_petek", 400, 520, yukseklik=420)]
    b = [rect0(0, 0, LW, LH, "#E3F1FA"), zemin(LW, 480, P["cimen"]), parca("apartman", 150, 490, yukseklik=330),
         parca("ahsap_ev", 400, 490, yukseklik=210), parca("koy_evi", 640, 490, yukseklik=180)]
    paneller([a, b], LW, LH).kaydet(yol("V17"))

from _din4 import agac_tepe
if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
