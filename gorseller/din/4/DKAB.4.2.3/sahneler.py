"""DKAB.4.2.3 Kur'an-ı Kerim'in iç düzeni ile ilgili kavramları tanımlar · görseller (yazı yok: satırlar gri çizgi)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
from _calistir import calistir_hepsi
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.2.3"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
KAGIT = "#F4ECDC"

def V01():  # kapalı Mushaf (yeşil tezhipli cilt)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, KAGIT), mushaf(800, 820, 500))
    s.kaydet(yol("V01"))

def V02():  # açık Mushaf: sağ sayfada sure başlığı bandı + 5 ayet durağı, sol sayfada 4 durak
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EFE7D6"))
    s.ekle(mushaf_sayfa(810, 60, 600, 780, duraklar=[(3, 0.4), (5, 0.8), (7, 0.2), (8, 0.9), (10, 0.5)], sure_bandi=1))
    s.ekle(mushaf_sayfa(190, 60, 600, 780, duraklar=[(2, 0.6), (4, 0.3), (7, 0.7), (10, 0.95)]))
    s.ekle(line(800, 60, 800, 840, sw=6, color="#C9A13B"))
    s.etiket_bandi(1430, 120, 150, 90); s.etiket_bandi(20, 400, 150, 90)
    s.kaydet(yol("V02"))

def V03():  # 30 cüz: rafta 30 ince cüz kitapçığı (6 renk döngüsü)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, KAGIT))
    renk = [DIN["ana"], "#4A7FC1", "#8A6BB8", "#E07A3F", "#6BAA5A", "#C9A13B"]
    for r in range(2):
        y = 420 + r * 380; s.ekle(rect(80, y, 1440, 30, P["kahve"]))
        for i in range(15): s.ekle(kitap_dik(140 + i * 94, y, 80, 290, renk[(r * 15 + i) % 6], sus=False))
    s.kaydet(yol("V03"))

def V04():  # iç içe: ayet durağı → sayfa → cüz kitapçığı → Mushaf (büyüklük sırası)
    s = Sahne(W, 700)
    s.ekle(circle(170, 350, 60, "#FFF8E6", sw=4, extra='style="stroke:#C9A13B"'), circle0(170, 350, 22, "#C9A13B"))
    s.ekle(ok(260, 350, 360, 350, sw=7), mushaf_sayfa(390, 170, 260, 360, duraklar=[(3, 0.5), (7, 0.3)], satir=9))
    s.ekle(ok(680, 350, 780, 350, sw=7), kitap_dik(900, 560, 200, 380, "#4A7FC1"))
    s.ekle(ok(1030, 350, 1130, 350, sw=7), mushaf(1320, 620, 330))
    for x in (110, 400, 800, 1155): s.etiket_bandi(x, 620, 240, 70)
    s.kaydet(yol("V04"))

def V05():  # iki sayfa karşılaştırma: A sayfasında 3 durak, B sayfasında 6 durak
    a = [rect0(0, 0, LW, LH, "#EFE7D6"), mushaf_sayfa(220, 20, 360, 560, duraklar=[(2, 0.7), (6, 0.2), (9, 0.6)], satir=11)]
    b = [rect0(0, 0, LW, LH, "#EFE7D6"), mushaf_sayfa(220, 20, 360, 560, duraklar=[(1, 0.5), (3, 0.9), (4, 0.3), (6, 0.7), (8, 0.2), (10, 0.8)], satir=11)]
    panel_sahne(f"{KOD}_V05", OUT, [a, b])

def V06():  # sure başı: tezhipli başlık bandı (boş) ve altında besmele yeri (boş kutu), sonra satırlar
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FFF8E6"), rect(200, 60, 1200, 780, "none", sw=6, extra='style="stroke:#C9A13B"'))
    s.ekle(rect(300, 120, 1000, 150, "#E4F4F4", rx=20, sw=4, extra='style="stroke:#C9A13B"'), p("tezhip_motif", 360, 260, h=120), p("tezhip_motif", 1240, 260, h=120))
    s.ekle(soru_kutusu(500, 310, 600, 100))
    for i in range(6): s.ekle(line(300, 480 + i * 60, 1300, 480 + i * 60, sw=14, color="#B9B2A3"))
    s.ekle(circle(1000, 540, 22, "#FFF8E6", sw=3, extra='style="stroke:#C9A13B"'), circle0(1000, 540, 8, "#C9A13B"))
    s.kaydet(yol("V06"))

def V07():  # cami içi, rahlede açık Mushaf
    s = Sahne(W, H); s.ekle(parca("ap_cami_ic", W / 2, H, yukseklik=H), rahle(800, 880, 330))
    s.kaydet(yol("V07"))

def V08():  # hatim takvimi: 30 kutu, her gün bir cüz; 21 kutuda küçük kitapçık simgesi
    s = Sahne(W, 1000); x0, y0, cw, ch = 200, 120, 200, 160
    for i in range(30):
        r, c = divmod(i, 6); x, y = x0 + c * cw, y0 + r * ch
        s.ekle(rect(x + 6, y + 6, cw - 12, ch - 12, "#F3F7FA", rx=8, sw=2))
        if i < 21: s.ekle(kitap_dik(x + cw / 2, y + ch - 25, 60, 100, "#4A7FC1", sus=False))
    s.kaydet(yol("V08"))

def V09():  # kavram basamakları: Mushaf → cüz → sayfa → ayet; boş kutular kademeli küçülüyor
    s = Sahne(W, 1000)
    for i, (w, ik) in enumerate([(1100, mushaf(0, 60, 70)), (850, kitap_dik(0, 60, 50, 110, "#4A7FC1", False)),
                                  (600, mushaf_sayfa(-40, -55, 80, 110, satir=6)), (380, circle0(0, 0, 25, "#C9A13B"))]):
        y = 80 + i * 220; x = 800 - w / 2
        s.ekle(bos_kutu(x, y, w, 160), grup(ik, x + 90, y + 80))
        if i < 3: s.ekle(ok(800, y + 165, 800, y + 215, sw=6, uc=18))
    s.kaydet(yol("V09"))

def V10():  # kitaplıkta Mushaf ve cüz seti, mahfaza (kese)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, KAGIT), rect(300, 640, 1000, 36, P["kahve"]))
    s.ekle(mushaf(520, 640, 230))
    for i in range(8): s.ekle(kitap_dik(800 + i * 60, 640, 52, 260, ["#4A7FC1", "#6BAA5A"][i % 2], sus=False))
    s.ekle(rect(800 - 30, 640 - 300, 8 * 60 + 10, 300, "none", sw=4, extra='style="stroke:#8A5A35"'))
    s.ekle(p("tezhip_motif", 1400, 900, h=170) if False else "")
    s.kaydet(yol("V10"))

def V11():  # sure geçişi: sayfanın ortasında yeni sure başlığı bandı
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EFE7D6"))
    s.ekle(mushaf_sayfa(500, 40, 600, 820, duraklar=[(1, 0.6), (3, 0.95), (7, 0.4), (9, 0.85)], sure_bandi=5, satir=12))
    s.kaydet(yol("V11"))

def V12():  # simge grafiği: 4 arkadaşın bir haftada okuduğu sayfa sayısı (3, 5, 2, 4)
    sayfa = lambda cx, cy, b: mushaf_sayfa(cx - b * 0.3, cy - b * 0.42, b * 0.6, b * 0.84, satir=6)
    simge_grafigi([(sayfa, 3), (sayfa, 5), (sayfa, 2), (sayfa, 4)], yol("V12"))

def V13():  # eşleştirme: ayet durağı, sure bandı, cüz kitapçığı, Mushaf ↔ boş kartlar
    s = Sahne(W, 1000)
    ik = [lambda x, y: circle(x, y, 50, "#FFF8E6", sw=4, extra='style="stroke:#C9A13B"') + circle0(x, y, 18, "#C9A13B"),
          lambda x, y: rect(x - 110, y - 35, 220, 70, "#E4F4F4", rx=14, sw=3, extra='style="stroke:#C9A13B"'),
          lambda x, y: kitap_dik(x, y + 70, 80, 140, "#4A7FC1", False), lambda x, y: mushaf(x, y + 75, 110)]
    for i, fn in enumerate(ik):
        y = 130 + i * 220
        s.ekle(rect(150, y - 90, 300, 180, "#FFFFFF", rx=16, sw=3), fn(300, y), circle0(470, y, 12, DIN["koyu"]))
        s.ekle(circle0(1000, 130 + ((i + 2) % 4) * 220, 12, DIN["koyu"]) if False else "", bos_kutu(1020, y - 70, 480, 140), circle0(1000, y, 12, DIN["koyu"]))
    s.kaydet(yol("V13"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
