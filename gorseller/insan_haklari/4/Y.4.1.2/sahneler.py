"""Y.4.1.2 İnsanın doğuştan gelen temel ve vazgeçilmez hakları olduğunu bilir · görseller."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import besik, agac_tepe, ilac_sisesi
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.2"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # yeni doğan: salonda beşik, anne ve baba yanında (haklar doğuştan)
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(kisi("anne_yan_duz", 520, 885), besik(820, 870, 260), kisi("baba_yan_duz", 1120, 885, ayna=True))
    s.kaydet(yol("V01"))

def V02():  # sağlık: hastanede doktor Kerem'i muayene ediyor
    s = Sahne(W, H); s.ekle(arka("ap_hastane"))
    s.ekle(kisi("doktor_yan_gosteren", 640, 885), kisi("kerem_yan_duz", 900, 885, ayna=True))
    s.kaydet(yol("V02"))

def V03():  # eğitim: sınıfta öğretmen tahtada, çocuklar sıralarında
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_e_yan_gosteren", 330, 885))
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]): s.ekle(kisi(f"{ad}_yan_oturan", 830 + i * 190, 890, ayna=True))
    s.kaydet(yol("V03"))

def V04():  # oyun: parkta Ece ip atlıyor, Yusuf uçurtma uçuruyor, Kerem topla
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("ece_on_duz", 420, 885), esya("ip_atlama", 420, 890, 120), kisi("yusuf_yan_yukari", 900, 885), esya("ucurtma", 1150, 300, 170),
           line(960, 640, 1120, 300, sw=2.5), kisi("kerem_yan_duz", 1300, 885, ayna=True), esya("futbol_topu", 1200, 885, 70))
    s.kaydet(yol("V04"))

def V05():  # beslenme: Ayşe mutfakta sofrada, anne yemeği getiriyor
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(kisi("ayse_yan_oturan", 520, 885), masa(800, 885, 460, 290), kase(720, 595, 120), tabak(860, 597, 130, "pilav"), esya("elma", 960, 597, 50))
    s.ekle(kisi("anne_yan_duz", 1150, 885, ayna=True))
    s.kaydet(yol("V05"))

def V06():  # barınma: Kerem okuldan evine yürüyor
    s = Sahne(W, H); s.ekle(gok(W, H, "#E3F1FA"), zemin(W, 780, P["cimen"]), rect0(-5, 800, W + 10, 100, "#CFC7B8"))
    s.ekle(esya("mustakil_ev", 1100, 790, 520), kisi("kerem_yan_yuruyen", 500, 885), esya("okul_cantasi", 0, 0, 1) if False else "")
    s.kaydet(yol("V06"))

def _h(fn): return [rect0(0, 0, LW, LH, "#FFFFFF"), fn]
def V07():  # hak simgeleri ızgarası: hastane, okul, top, sofra, ev, kimlik, kitap, oyuncak
    ic = [_h(esya("hastane", 400, 520, 380)), _h(esya("okul", 400, 520, 340)), _h(esya("futbol_topu", 400, 470, 300)),
          _h(esya("yemek_sofrasi", 400, 500, 380)), _h(esya("mustakil_ev", 400, 520, 400)), _h(kimlik_karti(160, 150, 480)),
          _h(esya("kitap_yigini", 400, 500, 320)), _h(esya("bebek_oyuncak", 400, 520, 360))]
    paneller(ic[:4], LW, LH, bant=80).kaydet(yol("V07a")) if False else None
    izgara(ic, 4, LW, LH).kaydet(yol("V07"))

def V08():  # kimlik belgesi (yazısız): fotoğraflı kart, adın ve kimliğin hakkı
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F3EA"))
    s.ekle(kimlik_karti(380, 200, 840, "ece"))
    s.kaydet(yol("V08"))

def V09():  # hak ağacı: gövde ve 6 boş meyve (etiket yeri), kökte boş kutu
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FFFFFF"), zemin(W, 820, "#B58A5A"))
    s.ekle(poly([(760, 820), (840, 820), (825, 470), (775, 470)], P["kahve"]))
    for dx, dy, r in [(-200, 0, 200), (200, 0, 200), (0, -110, 220), (-90, 70, 180), (90, 70, 180)]: s.ekle(circle(800 + dx, 420 + dy, r, P["yesil"], sw=3))
    for x, y in [(590, 390), (800, 240), (1010, 390), (670, 540), (930, 540), (800, 410)]: s.ekle(circle(x, y, 58, "#FFFFFF", sw=4, extra=f'style="stroke:{P["kirmizi"]}"'))
    s.ekle(bos_kutu(620, 835, 360, 55))
    s.kaydet(yol("V09"))

def V10():  # güvenlik: Yusuf kaskıyla bisikletin yanında
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(esya("bisiklet", 620, 885, 300), kisi("yusuf_yan_duz", 900, 885, ayna=True), esya("kask", 1000, 890, 80))
    s.kaydet(yol("V10"))

def V11():  # korunma: yaya geçidinde Ece ve Ayşe, okul servisi durmuş bekliyor
    s = Sahne(W, H); s.ekle(arka("ap_sokak"))
    s.ekle(esya("okul_servisi", 1250, 800, 260), kisi("ece_yan_yuruyen", 620, 885, 360), kisi("ayse_yan_yuruyen", 760, 885, 360))
    s.kaydet(yol("V11"))

def V12():  # yaşam evreleri: beşik (bebek) → Kerem → baba → dede; haklar ömür boyu
    zem = lambda: [rect0(0, 0, LW, LH, "#F3F7FA"), zemin(LW, 520, "#E3D3BA")]
    pan = [zem() + [besik(400, 560, 260)], zem() + [kisi("kerem_on_duz", 400, 570, 400)],
           zem() + [kisi("baba_on_duz", 400, 570, 520)], zem() + [kisi("dede_on_duz", 400, 570, 500)]]
    paneller(pan, LW, LH).kaydet(yol("V12"))

def V13():  # tablo: 4 çocuk × okul, hastane, oyun, ev; hepsi tikli (haklar herkes için)
    s = Sahne(W, 1250); x0, y0, cw, ch, bas = 80, 30, 300, 230, 240
    sutun = [lambda x, y: esya("okul", x, y + 80, 150), lambda x, y: esya("hastane", x, y + 80, 150),
             lambda x, y: esya("futbol_topu", x, y + 60, 110), lambda x, y: esya("mustakil_ev", x, y + 85, 160)]
    s.ekle(rect(x0, y0, bas + 4 * cw, 5 * ch, "#FFFFFF", sw=3), rect(x0, y0, bas + 4 * cw, ch, "#FFF4D6", sw=3))
    for j, fn in enumerate(sutun): s.ekle(fn(x0 + bas + j * cw + cw / 2, y0 + ch / 2))
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        y = y0 + (i + 1) * ch; s.ekle(line(x0, y, x0 + bas + 4 * cw, y, sw=3), kisi(f"{ad}_on_duz", x0 + bas / 2, y + ch - 12, 200))
        for j in range(4): s.ekle(tik(x0 + bas + j * cw + cw / 2, y + ch / 2, 80))
    for j in range(5): s.ekle(line(x0 + bas + j * cw, y0, x0 + bas + j * cw, y0 + 5 * ch, sw=3))
    s.kaydet(yol("V13"))

def V14():  # bilgiye erişim: kütüphanede Ece ve Yusuf raftan kitap seçiyor
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("ece_yan_yukari", 560, 885), kisi("yusuf_yan_duz", 820, 885), esya("kitap_acik", 980, 890, 50))
    s.kaydet(yol("V14"))

def V15():  # herkesin hakkı: şehirde farklı insanlar (nine, işçi, çiftçi, doktor, çocuklar)
    s = Sahne(W, H); s.ekle(arka("ap_sehir"))
    for i, ad in enumerate(["nine_on_duz", "isci_on_duz", "ayse_on_duz", "ciftci_on_duz", "kerem_on_duz", "doktor_on_duz", "dede_on_duz"]):
        s.ekle(kisi(ad, 170 + i * 210, 885))
    s.kaydet(yol("V15"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
