"""Y.4.1.3 Haklarına kendi yaşamından örnekler verir · görseller (kadro + kod, yazı yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import yatak, pencere, ilac_sisesi, hap_kutusu, saat_ikon, gunes
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.3"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # Ece sabah okul kapısına geliyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ece_yan_yuruyen", 600, 885), kisi("ayse_yan_yuruyen", 820, 885), kisi("ogrt_k_yan_duz", 1150, 885, ayna=True))
    s.kaydet(yol("V01"))

def V02():  # aşı: doktor Ece'ye aşı yapacak, anne yanında
    s = Sahne(W, H); s.ekle(arka("ap_hastane"))
    s.ekle(kisi("ece_yan_oturan", 720, 885), kisi("doktor_yan_duz", 960, 885, ayna=True), esya("enjektor", 880, 560, 40), kisi("anne_yan_duz", 450, 885))
    s.kaydet(yol("V02"))

def V03():  # kahvaltı: Ayşe ve annesi sofrada
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(kisi("anne_yan_oturan", 500, 885), masa(800, 885, 460, 290), esya("ekmek", 700, 597, 50), kase(830, 595, 100, renk="#F7F1E3", buharli=False), esya("sut", 940, 597, 90),
           kisi("ayse_yan_oturan", 1100, 885, ayna=True))
    s.kaydet(yol("V03"))

def V04():  # Yusuf parkta arkadaşlarıyla top oynuyor
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("yusuf_yan_duz", 450, 885), esya("futbol_topu", 620, 885, 70), kisi("kerem_yan_duz", 900, 885, ayna=True), kisi("ece_on_duz", 1200, 885))
    s.kaydet(yol("V04"))

def _oda(gece=False): return [rect0(0, 0, LW, LH, "#EFE6F5" if gece else "#FFF7E8"), zemin(LW, 470, "#D9C2A0")]
def V05():  # Ece'nin bir günü (karışık): [okul] [uyku] [kahvaltı] [park]; doğru 3-1-4-2
    okul = [arka("ap_sinif", LW, LH), kisi("ece_yan_oturan", 400, 590, 400)]
    uyku = _oda(True) + [pencere(470, 60, 240, 200), yatak(330, 560, 520, "#E98FA0")]
    kahv = _oda() + [kisi("ece_yan_oturan", 230, 590, 380), masa(470, 590, 320, 200), esya("ekmek", 420, 392, 40), esya("sut", 530, 392, 70)]
    park = [arka("ap_park", LW, LH), kisi("ece_on_duz", 300, 590, 380), esya("ip_atlama", 300, 594, 110), esya("ucurtma", 600, 200, 120)]
    paneller([okul, uyku, kahv, park], LW, LH).kaydet(yol("V05"))

def V06():  # Kerem kütüphanede masada okuyor
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("kerem_yan_oturan", 1150, 885, ayna=True), masa(900, 885, 340, 250), esya("kitap_acik", 920, 640, 60), kisi("ayse_yan_yukari", 450, 885))
    s.kaydet(yol("V06"))

def V07():  # sınıf başkanlığı seçimi: sandık masada, çocuklar sırada
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(masa(500, 885, 320, 260), oy_sandigi(500, 625, 170))
    for i, ad in enumerate(["kerem", "ayse", "yusuf"]): s.ekle(kisi(f"{ad}_yan_duz", 760 + i * 180, 885, ayna=True))
    s.ekle(oy_pusulasi(700, 640, 50), kisi("ogrt_k_on_duz", 220, 885))
    s.kaydet(yol("V07"))

def V08():  # Ayşe'nin resmi panoda: arkadaşları resmi inceliyor (ifade)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), zemin(W, 780, "#E3C79B"))
    s.ekle(esya("pano_bos", 800, 600, 440))
    s.ekle(rect(700, 300, 200, 150, "#FFFFFF", sw=3), gunes(760, 340, 22), f'<path d="M705,445 L760,380 L800,420 L850,360 L895,445 Z" fill="{P["yesil"]}"/>')
    for i, ad in enumerate(["ece", "kerem", "yusuf"]): s.ekle(kisi(f"{ad}_arka", 560 + i * 240, 900, 360))
    s.ekle(kisi("ayse_on_gosteren", 1300, 885, 380))
    s.kaydet(yol("V08"))

def V09():  # Yusuf hasta, evde yatakta; annesi ilaç getiriyor
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF1F6"), zemin(W, 760, "#CFD8DF"))
    s.ekle(pencere(1150, 140, 300, 260, gece=False), yatak(650, 860, 700, "#D2483F"), circle(450, 690, 45, P["sac_sari"], sw=3), circle(452, 712, 38, P["ten"], sw=3))
    s.ekle(kisi("anne_yan_duz", 1150, 885, ayna=True), ilac_sisesi(1060, 640, 70))
    s.kaydet(yol("V09"))

def _h(*fn): return [rect0(0, 0, LW, LH, "#FFFFFF"), *fn]
def V10():  # eşleştirme: okul çantası, yatak, sofra, top, stetoskop/hastane, kitap
    ic = [_h(esya("okul_cantasi", 400, 520, 360)), _h(yatak(400, 500, 560)), _h(esya("yemek_sofrasi", 400, 520, 400)),
          _h(esya("futbol_topu", 400, 460, 280)), _h(esya("hastane", 400, 520, 380)), _h(esya("kitap_yigini", 400, 500, 300))]
    izgara(ic, 3, LW, LH).kaydet(yol("V10"))

def V11():  # simge grafiği: Kerem'in bir haftası (okul 5, oyun 7, kitap 4, spor 2), satır adları boş
    s = Sahne(W, 760); x0, y0, sh, bas = 40, 40, 170, 230
    satir = [("okul_cantasi", 5), ("futbol_topu", 7), ("kitap_acik", 4), ("bisiklet", 2)]
    s.ekle(rect(x0, y0, W - 80, 4 * sh, "#FFFFFF", sw=3), rect(x0, y0, bas, 4 * sh, "#FFF4D6", sw=3))
    for i, (ad, n) in enumerate(satir):
        y = y0 + i * sh
        if i: s.ekle(line(x0, y, W - 40, y, sw=3))
        hh = {"kitap_acik": 62, "bisiklet": 80}.get(ad, 110)
        for k in range(n): s.ekle(esya(ad, x0 + bas + 85 + k * 150, y + sh / 2 + hh / 2, hh))
    s.kaydet(yol("V11"))

def V12():  # yoklama: öğretmen Ece'nin adını söylüyor (balon), Ece parmak kaldırıyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_oturan", 330, 885), balon(140, 250, 330, 110, 350, 470))
    s.ekle(kisi("ece_on_gosteren", 900, 885), kisi("kerem_yan_oturan", 1150, 885, ayna=True), kisi("yusuf_yan_oturan", 1390, 885, ayna=True))
    s.kaydet(yol("V12"))

def V13():  # Ayşe'nin odası: kendi yatağı, kitaplığı, masası
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E8F3EC"), zemin(W, 740, "#D9C2A0"))
    s.ekle(pencere(650, 130, 300, 250, gece=False), yatak(380, 860, 520, "#5E9A4E"), esya("kitaplik", 1350, 860, 520), masa(1000, 860, 300, 200), esya("kalemlik", 960, 662, 80))
    s.kaydet(yol("V13"))

def V14():  # karşılaştırma: Kerem oyuncak arabasıyla oynuyor / aynı Kerem gece uyuyor (oyun ve dinlenme)
    a = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 470, "#E3C79B"), kisi("kerem_yan_egilmis", 330, 590, 400), esya("oyuncak_araba2", 560, 590, 90), esya("lego", 680, 590, 70)]
    b = _oda(True) + [pencere(480, 60, 240, 200), yatak(330, 560, 520), circle(150, 440, 30, P["sac_siyah"], sw=3), circle(152, 455, 25, P["ten"], sw=3), saat_ikon(680, 380, 60, 9, 0)]
    paneller([a, b], LW, LH).kaydet(yol("V14"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
