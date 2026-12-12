"""DKAB.4.2.2 İslam'ın şartlarını söyler · görseller (insan yok, yazı yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
from _calistir import calistir_hepsi
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.2.2"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
RENK5 = [DIN["ana"], "#4A7FC1", "#E07A3F", "#6BAA5A", "#C9A13B"]

def V01():  # beş sütunlu yapı, bir sütun eksik (kesik)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F3F7FA"), rect(240, 790, 1120, 50, "#D9CDB8"))
    s.ekle(poly([(220, 250), (800, 70), (1380, 250)], "#C8693E"), rect(240, 250, 1120, 50, "#D9CDB8"))
    for i in range(5): s.ekle(sutun(360 + i * 220, 790, 90, 490, bos=(i == 3)))
    for i in range(5): s.etiket_bandi(300 + i * 220, 820, 120, 60)
    s.kaydet(yol("V01"))

def V02():  # namaz: cami içi, mihrap önünde seccade
    s = Sahne(W, H); s.ekle(parca("ap_cami_ic", W / 2, H, yukseklik=H)); s.ekle(p("seccade", 800, 890, h=230))
    s.kaydet(yol("V02"))

def V03():  # oruç: gün batımı, iftar sofrası
    s = Sahne(W, H); s.ekle(gok(W, H, DIN["alacakaranlik"]), circle0(1300, 430, 90, "#F6C35B"), rect0(-5, 430, W + 10, 500, "#E8D3B0"))
    s.ekle(cami_siluet(1300, 430, 200, "#8A5A44"), masa(700, 880, 860, 330), p("iftar_sofrasi", 700, 600, h=130) if False else "",
           p("ramazan_pidesi", 520, 552, h=80), p("hurma", 720, 552, h=80), kase(900, 550, 150))
    s.kaydet(yol("V03"))

def V04():  # zekât: bağış kumbarası, bozuk paralar, yardım kolisi
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4F1EA"), zemin(W, 760, "#DDD3C2"))
    s.ekle(p("bagis_kumbarasi", 450, 840, h=320), p("bozuk_para", 800, 840, h=120), p("yardim_kolisi", 1150, 850, h=300))
    s.kaydet(yol("V04"))

def V05():  # hac: Kâbe ve çevresinde dairesel oklar (tavaf)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7E8CC"), ellipse(800, 760, 640, 120, "#EFEAE0", sw=2))
    s.ekle(egri_ok(1280, 700, 320, 700, bukum=0.08, sw=8, renk=DIN["ana"]), p("kabe", 800, 760, h=440))
    s.ekle(egri_ok(300, 800, 1300, 800, bukum=0.18, sw=8))
    s.kaydet(yol("V05"))

def V06():  # kelime-i şehadet: boş hat levhası, tezhipli
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC")); s.ekle(p("hat_cerceve", 800, 840, h=760))
    s.kaydet(yol("V06"))

def V07():  # 5 simge ızgarası: levha, seccade, hilal+hurma, kumbara, Kâbe
    ic = [[rect0(0, 0, LW, LH, "#FFFFFF"), p("hat_cerceve", 400, 520, h=420)], [rect0(0, 0, LW, LH, "#FFFFFF"), p("seccade", 400, 560, h=500)],
          [rect0(0, 0, LW, LH, DIN["gece"]), hilal(400, 200, 90), p("hurma", 400, 520, h=150)], [rect0(0, 0, LW, LH, "#FFFFFF"), p("bagis_kumbarasi", 400, 540, h=420)],
          [rect0(0, 0, LW, LH, "#FFFFFF"), p("kabe", 400, 540, h=420)]]
    panel_sahne(f"{KOD}_V07", OUT, ic, cols=5)

def V08():  # Ramazan takvimi: 30 gün (6x5), ilk 18 gün tikli
    s = Sahne(W, 1000); x0, y0, cw, ch = 200, 170, 200, 150
    s.ekle(rect(x0 - 20, y0 - 130, 6 * cw + 40, 5 * ch + 160, "#FFFFFF", rx=14), rect(x0 - 20, y0 - 130, 6 * cw + 40, 110, DIN["gece"], rx=14), hilal(x0 + 3 * cw, y0 - 75, 40))
    sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul"); from ilk import tik
    for i in range(30):
        r, c = divmod(i, 6); x, y = x0 + c * cw, y0 + r * ch
        s.ekle(rect(x + 6, y + 6, cw - 12, ch - 12, "#F3F7FA", rx=8, sw=2))
        if i < 18: s.ekle(tik(x + cw / 2, y + ch / 2, 60))
    s.kaydet(yol("V08"))

def V09():  # hac yolculuğu sıralama (karışık): [Kâbe] [bavul+ev] [uçak]; doğru 2-3-1
    a = [rect0(0, 0, LW, LH, "#F7E8CC"), parca("kabe", 400, 520, yukseklik=360)]
    b = [rect0(0, 0, LW, LH, "#F2E6CF"), rect0(0, 480, LW, 120, "#D8C3A0"), kapi(250, 480, 330, acik=False), bavul(520, 520, 220)]
    c = [rect0(0, 0, LW, LH, "#D6ECF8"), bulut0(200, 150, 80), parca("ucak", 420, 380, yukseklik=220, aci=-10)]
    panel_sahne(f"{KOD}_V09", OUT, [a, b, c])

def V10():  # zekât oranı: 40 bozuk para; 1 tanesi ayrılmış, kumbaraya gidiyor
    s = Sahne(W, 1000)
    for i in range(40):
        r, c = divmod(i, 8); s.ekle(bozuk(150 + c * 105, 220 + r * 120, 42, "#E3B23C" if i else "#F2F2F2"))
    s.ekle(soru_daire(150, 220, 50))
    s.ekle(bozuk(1250, 260, 42), ok(1100, 260, 1190, 260, sw=7), p("bagis_kumbarasi", 1300, 760, h=380))
    s.kaydet(yol("V10"))

def V11():  # beş vakit saat (rakamsız): 06.00, 13.00, 16.30, 19.00, 20.30 ve gök renkleri
    s = Sahne(W, 600); vakit = [(6, 0, DIN["sabah"]), (13, 0, "#D6ECF8"), (16, 30, "#E6EEF5"), (19, 0, DIN["alacakaranlik"]), (20, 30, DIN["gece"])]
    for i, (sa, dk, r) in enumerate(vakit):
        x = 40 + i * 310; s.ekle(rect(x, 40, 290, 420, r, rx=16, sw=3), saat_ikon(x + 145, 230, 115, sa, dk))
        s.etiket_bandi(x, 480, 290, 90)
    s.kaydet(yol("V11"))

def V12():  # 5 dilimli halka, ortada boş; dilimlerde simgeler
    s = Sahne(W, 1000); cx, cy, R = 800, 500, 430
    s.ekle(dilim_cember(cx, cy, R, 5, ["#E4F4F4", "#E6EEF8", "#FCE8D8", "#E8F3E3", "#F6EDD3"], bos_i=None))
    ik = [p("hat_cerceve", 0, 85, h=170), p("seccade", 0, 105, h=210), hilal(0, 0, 70, gok_renk="#FCE8D8"), p("bagis_kumbarasi", 0, 85, h=170), p("kabe", 0, 80, h=160)]
    for i, g in enumerate(ik):
        x, y = dilim_merkez(cx, cy, R, 5, i); s.ekle(grup(g, x, y))
    s.kaydet(yol("V12"))

def V13():  # oruç günü: sahur (gece) → iftar (akşam)
    a = [rect0(0, 0, LW, LH, DIN["gece"]), yildizlar(LW, 300, 20, 2, 4), hilal(620, 110, 45), saat_ikon(170, 170, 90, 4, 0), masa(450, 600, 520, 200), p("hurma", 400, 402, h=70)]
    b = [rect0(0, 0, LW, LH, DIN["alacakaranlik"]), circle0(640, 300, 70, "#F6C35B"), saat_ikon(170, 170, 90, 19, 0), masa(450, 600, 520, 200),
         p("ramazan_pidesi", 360, 402, h=60), kase(540, 400, 110)]
    panel_sahne(f"{KOD}_V13", OUT, [a, b], oklar=True)

def V14():  # abdest: şadırvan, sabun, havlu
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E3F1FA"), zemin(W, 760, "#E6E1D6"))
    s.ekle(p("sadirvan", 650, 860, h=560), p("havlu", 1150, 860, h=130), p("sabun", 1350, 860, h=100))
    s.kaydet(yol("V14"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
