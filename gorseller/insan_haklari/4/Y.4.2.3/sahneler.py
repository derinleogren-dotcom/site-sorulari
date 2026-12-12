"""Y.4.2.3 Hak ve özgürlüklerini kullanabilen ve kullanamayan çocukların yaşantılarını karşılaştırır · görseller (yalnız PNG).
Not: zorlayıcı sahneler yaşa uygun, yumuşak tutuldu (şiddet yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import kitap_dik
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.2.3"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
def bidon(x, zemin_y, h, renk="#4A7FC1"):
    w = h * 0.7
    return rect(x - w / 2, zemin_y - h, w, h, renk, rx=12) + rect(x - w * 0.15, zemin_y - h - 18, w * 0.3, 20, P["koyu_gri"], rx=4) + rect(x - w * 0.35, zemin_y - h * 0.95, w * 0.3, h * 0.12, renk, rx=6)
def ikili(a, b, v): paneller([a, b], LW, LH).kaydet(yol(v))

def V01():  # Kerem sınıfta / Kerem okul saatinde tarlada çalışıyor
    ikili([arka("ap_sinif", LW, LH), kisi("kerem_yan_oturan", 420, 590, 380)],
          [arka("ap_tarla", LW, LH), kisi("kerem_yan_egilmis", 360, 590, 380), esya("bugday_tarla", 560, 590, 120)], "V01")

def V02():  # Ayşe parkta ip atlıyor / Ayşe evde beşikteki kardeşine bakmak zorunda, dışarıda çocuklar oynuyor
    ikili([arka("ap_park", LW, LH), kisi("ayse_on_duz", 400, 590, 380), esya("ip_atlama", 400, 594, 100)],
          [rect0(0, 0, LW, LH, "#F3EEF8"), zemin(LW, 470, "#D9C2A0"), pencere(470, 80, 260, 220, gece=False), besik(420, 570, 200), kisi("ayse_yan_duz", 200, 590, 380)], "V02")

def V03():  # Yusuf'un önünde dolu sofra / boş tabak
    def sof(dolu):
        o = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 470, "#E3C79B"), kisi("yusuf_yan_oturan", 220, 590, 380), masa(520, 590, 400, 240)]
        o += [kase(450, 350, 110), tabak(600, 352, 130, "pilav"), esya("elma", 680, 352, 40)] if dolu else [tabak(520, 352, 140)]
        return o
    ikili(sof(True), sof(False), "V03")

def V04():  # ev / deprem sonrası çadır kenti
    ikili([rect0(0, 0, LW, LH, "#E3F1FA"), zemin(LW, 470, P["cimen"]), esya("mustakil_ev", 400, 490, 340), kisi("ece_on_duz", 640, 590, 320)],
          [rect0(0, 0, LW, LH, "#E9EEF2"), zemin(LW, 440, "#C9BFA8"), esya("kamp_cadiri", 160, 470, 150), esya("kamp_cadiri", 420, 460, 140), esya("kamp_cadiri", 660, 470, 150),
           kisi("ece_on_duz", 420, 590, 320)], "V04")

def V05():  # hastanede muayene / köyde hastane çok uzakta, Ece uzun yolda
    ikili([arka("ap_hastane", LW, LH), kisi("doktor_yan_gosteren", 300, 590, 430), kisi("ece_yan_duz", 520, 590, 380, ayna=True)],
          [arka("ap_koy", LW, LH), esya("hastane", 690, 300, 70), kesik_yol([(200, 560), (450, 420), (680, 300)], P["koyu_gri"], 4), kisi("ece_yan_yuruyen", 200, 590, 300)], "V05")

def V06():  # dolu kütüphane / kitabı az, boş raflı köy okulu
    raf = lambda dolu: [rect0(0, 0, LW, LH, "#F7F1E3"), zemin(LW, 500, "#D9C2A0"), rect(180, 80, 440, 420, P["kahve"])] + \
        [rect(200, 100 + i * 100, 400, 80, "#F3E6CF", sw=2) for i in range(4)] + \
        ([kitap_dik(230 + j * 32, 180 + i * 100, 26, 70, [P["mavi"], P["kirmizi"], P["yesil"], P["sari"]][(i + j) % 4], sus=False) for i in range(4) for j in range(12)] if dolu else
         [kitap_dik(240, 380, 26, 70, P["mavi"], False), kitap_dik(272, 380, 26, 70, P["kirmizi"], False)])
    from _din4 import kitap_dik
    ikili(raf(True) + [kisi("kerem_yan_duz", 700, 590, 380, ayna=True)], raf(False) + [kisi("kerem_yan_duz", 700, 590, 380, ayna=True)], "V06")

def V07():  # evde musluktan su / Yusuf uzaktaki çeşmeden bidonla su taşıyor
    ikili([rect0(0, 0, LW, LH, "#EAF1F6"), musluk(450, 160, 240, True), kisi("yusuf_yan_duz", 220, 590, 380)],
          [arka("ap_koy", LW, LH), kisi("yusuf_yan_yuruyen", 350, 590, 360), bidon(450, 500, 90), bidon(250, 500, 90)], "V07")

def V08():  # tablo: Ece ve Kerem × okul, sağlık, oyun, beslenme (Ece hepsi tik; Kerem okul ve oyun çarpı)
    s = Sahne(W, 900); x0, y0, cw, ch, bas = 80, 40, 300, 260, 240
    sutun = [lambda x, y: esya("okul", x, y + 75, 140), lambda x, y: esya("hastane", x, y + 75, 140), lambda x, y: esya("futbol_topu", x, y + 55, 110), lambda x, y: esya("meyve_sepeti", x, y + 60, 110)]
    tablo = [[1, 1, 1, 1], [0, 1, 0, 1]]
    s.ekle(rect(x0, y0, bas + 4 * cw, 3 * ch, "#FFFFFF", sw=3), rect(x0, y0, bas + 4 * cw, ch, "#FFF4D6", sw=3))
    for j, fn in enumerate(sutun): s.ekle(fn(x0 + bas + j * cw + cw / 2, y0 + ch / 2))
    for i, ad in enumerate(["ece_on_duz", "kerem_on_duz"]):
        y = y0 + (i + 1) * ch; s.ekle(line(x0, y, x0 + bas + 4 * cw, y, sw=3), kisi(ad, x0 + bas / 2, y + ch - 12, 200))
        for j in range(4): s.ekle(tik(x0 + bas + j * cw + cw / 2, y + ch / 2, 80) if tablo[i][j] else carpi(x0 + bas + j * cw + cw / 2, y + ch / 2, 70))
    for j in range(5): s.ekle(line(x0 + bas + j * cw, y0, x0 + bas + j * cw, y0 + 3 * ch, sw=3))
    s.kaydet(yol("V08"))

def V09():  # okul saatinde (saat 10) Kerem markette kasada çalışıyor
    s = Sahne(W, H); s.ekle(arka("ap_market"))
    s.ekle(kisi("kerem_yan_duz", 640, 820, 380), esya("market_kasasi", 720, 885, 330), kisi("anne_yan_duz", 1050, 885, ayna=True), saat(1400, 150, 90, 10, 0))
    s.kaydet(yol("V09"))

def V10():  # çadır kentte okul çadırı: çocuklar çadırda ders yapıyor (umut, çözüm)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E9EEF2"), zemin(W, 700, "#C9BFA8"))
    s.ekle(poly([(250, 880), (800, 250), (1350, 880)], "#E8E1CF"), poly([(560, 880), (800, 520), (1040, 880)], "#C9BFA8"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1150, 885, ayna=True), kisi("ece_yan_oturan", 700, 890, 330), kisi("yusuf_yan_oturan", 880, 890, 330))
    s.ekle(esya("kamp_cadiri", 150, 720, 160), esya("kamp_cadiri", 1480, 720, 160))
    s.kaydet(yol("V10"))

def V11():  # okul servisine binen Ece / köyde uzun yoldan okula yürüyen Ayşe
    ikili([arka("ap_okul_bahce", LW, LH), esya("okul_servisi", 520, 560, 200), kisi("ece_yan_yuruyen", 250, 590, 340)],
          [arka("ap_koy", LW, LH), esya("okul", 690, 280, 60), kesik_yol([(220, 560), (480, 400), (680, 290)], P["koyu_gri"], 4), kisi("ayse_yan_yuruyen", 220, 590, 300)], "V11")

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
