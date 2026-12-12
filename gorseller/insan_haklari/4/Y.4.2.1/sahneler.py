"""Y.4.2.1 Hak, özgürlük ve sorumluluk arasındaki ilişkiyi fark eder · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from vektorkit.nesne import spiral_defter
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.2.1"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # dengede terazi: sol kefede top (oyun hakkı), sağ kefede defter (ödev sorumluluğu)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F3F7FA"))
    s.ekle(terazi_kod(800, 850, 900, 0, lambda x, y: esya("futbol_topu", x, y - 5, 110), lambda x, y: spiral_defter(x - 55, y - 140, 110, 135)))
    s.kaydet(yol("V01"))

def V02():  # kütüphane: kitabı ödünç alma / takvimde iade günü (iki panel)
    a = [arka("ap_kutuphane", LW, LH), kisi("kerem_yan_duz", 300, 590, 380), esya("kitap_yigini", 520, 590, 110)]
    b = [rect0(0, 0, LW, LH, "#F7F1E3"), takvim(220, 90, 360, isaret=(3, 2)), esya("kitap_acik", 600, 560, 80)]
    paneller([a, b], LW, LH).kaydet(yol("V02"))

def V03():  # parkta oyun + Ayşe çöpünü kutuya atıyor
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("kerem_yan_duz", 380, 885), esya("futbol_topu", 520, 885, 70), kisi("yusuf_yan_duz", 680, 885, ayna=True))
    s.ekle(kisi("ayse_yan_egilmis", 1100, 885), cop_kutusu(1300, 885, 180), cop(1210, 760, 1, 0.9))
    s.kaydet(yol("V03"))

def V04():  # sınıfta Ayşe söz almış konuşuyor, diğerleri ona dönük dinliyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ayse_on_gosteren", 520, 885), balon(380, 230, 330, 110, 520, 470))
    for i, ad in enumerate(["ece", "kerem", "yusuf"]): s.ekle(kisi(f"{ad}_yan_oturan", 900 + i * 200, 890, ayna=True))
    s.kaydet(yol("V04"))

def V05():  # hata: Kerem konuşurken Yusuf araya giriyor (iki balon üst üste)
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("kerem_yan_duz", 650, 885), kisi("yusuf_yan_duz", 1000, 885, ayna=True), kisi("ece_yan_oturan", 1300, 890, ayna=True))
    s.ekle(balon(430, 240, 330, 110, 640, 480), balon(720, 300, 330, 110, 1000, 480))
    s.kaydet(yol("V05"))

def V06():  # Ece evde masada ödev yapıyor
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(kisi("ece_yan_oturan", 620, 885), masa(880, 885, 360, 280), spiral_defter(800, 560, 110, 45), esya("kalemlik", 960, 605, 80))
    s.kaydet(yol("V06"))

def V07():  # sınıf seçimi panosu: 3 aday kartı (fotoğraflı), önünde sandık
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), zemin(W, 780, "#E3C79B"))
    s.ekle(rect(250, 80, 1100, 460, "#C99B6A", rx=10, sw=5))
    for i, ad in enumerate(["ece", "kerem", "ayse"]):
        x = 320 + i * 340; s.ekle(rect(x, 120, 280, 380, "#FFFFFF", sw=3))
        s.ekle(f'<clipPath id="ad{i}"><rect x="{x+30}" y="140" width="220" height="230"/></clipPath><g clip-path="url(#ad{i})">' + kisi(f"{ad}_on_duz", x + 140, 140 + 230 * 2.7, 600) + "</g>")
        s.ekle(rect(x + 30, 140, 220, 230, "none", sw=3), rect(x + 40, 400, 200, 34, "#F3F7FA", rx=6, sw=2), rect(x + 40, 450, 200, 34, "#F3F7FA", rx=6, sw=2))
    s.ekle(masa(1300, 885, 300, 200), oy_sandigi(1300, 685, 130))
    s.kaydet(yol("V07"))

def V08():  # eşleştirme: hak simgeleri (kitap, top, okul, park ağacı) ↔ sorumluluk simgeleri (takvim, çöp kutusu, defter, sulama)
    s = Sahne(W, 1000)
    sol = [lambda x, y: esya("kitap_yigini", x, y + 50, 100), lambda x, y: esya("futbol_topu", x, y + 45, 90),
           lambda x, y: esya("okul", x, y + 50, 100), lambda x, y: agac_tepe(x, y + 60, 120, P["yesil"])]
    sag = [lambda x, y: cop_kutusu(x, y + 55, 110), lambda x, y: sulama_kabi(x, y + 45, 90), lambda x, y: takvim(x - 55, y - 55, 110), lambda x, y: spiral_defter(x - 45, y - 55, 90, 110)]
    for i in range(4):
        y = 130 + i * 230
        s.ekle(rect(200, y - 95, 300, 190, "#E8F3FB", rx=16, sw=3), sol[i](350, y), circle0(520, y, 12, P["kontur"]))
        s.ekle(rect(1100, y - 95, 300, 190, "#FDF0E1", rx=16, sw=3), sag[i](1250, y), circle0(1080, y, 12, P["kontur"]))
    s.kaydet(yol("V08"))

def _oda(): return [rect0(0, 0, LW, LH, "#FFF4E0"), zemin(LW, 470, "#D9C2A0")]
def V09():  # önce/sonra: dağınık oyuncaklar → kutuda toplanmış, Ece yanında
    a = _oda() + [oyuncak_dagin(100, 560, 600, True)]
    b = _oda() + [kisi("ece_yan_duz", 250, 590, 380), oyuncak_dagin(100, 590, 600, False)]
    paneller([a, b], LW, LH).kaydet(yol("V09"))

def V10():  # kantinde sıra: tezgâh önünde 4 çocuk sırada
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), zemin(W, 760, "#E3D3BA"))
    s.ekle(esya("kantin_tezgah", 300, 885, 420), kisi("esnaf_yan_duz", 220, 885, 520) if False else "")
    for i, ad in enumerate(["ece", "yusuf", "ayse", "kerem"]): s.ekle(kisi(f"{ad}_yan_duz", 650 + i * 230, 885, ayna=True))
    s.kaydet(yol("V10"))

def V11():  # Kerem okul bahçesine fidan dikiyor, Ece suluyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("kerem_yan_egilmis", 600, 885), filiz(780, 880, 130), kisi("ece_yan_duz", 1000, 885, ayna=True), sulama_kabi(900, 720, 80))
    s.kaydet(yol("V11"))

def V12():  # döngü şeması: hak → özgürlük → sorumluluk (3 boş kutu, oklar)
    s = Sahne(W, 1000); cx, cy, R = 800, 520, 330
    for i, ik in enumerate([esya("okul", 0, 50, 90), esya("ucurtma", 0, 50, 100), cop_kutusu(0, 50, 100)]):
        x, y = polar(cx, cy, R, -90 + i * 120)
        s.ekle(bos_kutu(x - 190, y - 90, 380, 180, kenar=[P["mavi"], P["yesil"], P["turuncu"]][i]), grup(ik, x - 110, y))
        s.ekle(egri_ok(*polar(cx, cy, R, -90 + i * 120 + 35), *polar(cx, cy, R, -90 + i * 120 + 85), bukum=-0.2, sw=7))
    s.kaydet(yol("V12"))

def V13():  # kütüphanede Kerem ve Yusuf konuşuyor (balonlar), Ayşe kitap okumaya çalışıyor
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("ayse_yan_oturan", 400, 885), masa(640, 885, 300, 250), esya("kitap_acik", 600, 640, 50))
    s.ekle(kisi("kerem_yan_duz", 1000, 885), kisi("yusuf_yan_duz", 1250, 885, ayna=True), balon(800, 260, 260, 100, 990, 480), balon(1150, 220, 260, 100, 1240, 480))
    s.kaydet(yol("V13"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
