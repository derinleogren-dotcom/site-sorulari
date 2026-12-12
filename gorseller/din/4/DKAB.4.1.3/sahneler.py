"""DKAB.4.1.3 Dilek ve dualarda kullanılan dinî ifadelere örnekler verir · görseller (insan yok, yazı yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
from _calistir import calistir_hepsi
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.3"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
ODA = "#EFE6F5"

def V01():  # yatak odası, gece penceresi: uyumadan önce dua
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, ODA), zemin(W, 760, "#D9C2A0"))
    s.ekle(pencere(980, 150, 380, 330), yatak(650, 860, 760), p("kitap_acik", 1250, 860, h=50))
    s.kaydet(yol("V01"))

def V02():  # önce/sonra: kurumuş saksı bitkisi → yağmur sonrası çiçek açmış
    a = [rect0(0, 0, LW, LH, "#F4E3C4"), gunes(650, 110, 55), zemin(LW, 470, "#D7B47C"), saksi_bitki(400, 520, 300, False)]
    b = [rect0(0, 0, LW, LH, "#D6ECF8"), bulut0(400, 90, 110, "#C9D3DE"), zemin(LW, 470, "#8C6A45"), saksi_bitki(400, 520, 300, True)] + \
        [line(300 + i * 40, 150, 290 + i * 40, 190, sw=4, color=P["mavi"]) for i in range(6)]
    panel_sahne(f"{KOD}_V02", OUT, [a, b], oklar=True)

def V03():  # dua köşesi: seccade, rahlede Kur'an, tesbih
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC"), zemin(W, 700, "#E3D3BA"))
    s.ekle(p("seccade", 640, 880, h=460), rahle(1050, 860, 300), tesbih(330, 760, 80))
    s.kaydet(yol("V03"))

def V04():  # iftar sofrası, hurma, pide: yemek duası
    s = Sahne(W, H); s.ekle(parca("ap_mutfak", W / 2, H, yukseklik=H))
    s.ekle(masa(800, 880, 820, 320), p("ramazan_pidesi", 620, 562, h=80), p("hurma", 820, 562, h=80), kase(1000, 560, 150))
    s.kaydet(yol("V04"))

def V05():  # evde hasta odası: komodinde ilaç, termometre, su; yatak
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF1F6"), zemin(W, 760, "#CFD8DF"))
    s.ekle(pencere(260, 160, 320, 280, gece=False), yatak(820, 860, 700, "#E98FA0"), masa(1340, 860, 260, 220, P["ahsap"]))
    s.ekle(ilac_sisesi(1300, 640, 100), hap_kutusu(1400, 640, 90))
    s.kaydet(yol("V05"))

def V06():  # karne ve kupa: başarı dileği
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FFF7E8"), zemin(W, 700, "#E3C79B"))
    s.ekle(masa(800, 880, 900, 200), karne(560, 420, 220), kupa(1000, 682, 240))
    s.kaydet(yol("V06"))

def V07():  # sınav sabahı: saat, takvimde daireli gün, kalem, sınav kâğıdı
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), zemin(W, 720, "#E3C79B"))
    s.ekle(saat_ikon(320, 260, 130, 8, 30), takvim(1080, 110, 320, isaret=(1, 1)))
    s.ekle(masa(760, 890, 800, 260), sinav_kagidi(620, 480, 110), p("kalem", 880, 630, h=40))
    s.kaydet(yol("V07"))

def V08():  # havalimanı: kalkan uçak, bavullar
    s = Sahne(W, H); s.ekle(gok(W, H, "#D6ECF8"), bulut0(300, 180, 120), bulut0(1250, 120, 90), zemin(W, 720, "#B9BEC4"))
    s.ekle(rect0(-5, 760, W + 10, 20, "#FFFFFF"), parca("ucak", 1050, 520, yukseklik=260, aci=-12), bavul(300, 860, 220), bavul(470, 860, 160, P["mavi"]))
    s.kaydet(yol("V08"))

def V09():  # sahur: gece, saat 3, pide ve hurma
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#2E3B5E"), pencere(1100, 120, 340, 300), zemin(W, 720, "#4A3A2E"))
    s.ekle(saat_ikon(320, 250, 120, 3, 0), masa(760, 890, 700, 230), p("ramazan_pidesi", 640, 662, h=70), p("hurma", 860, 662, h=70))
    s.kaydet(yol("V09"))

def _hucre(fn): return [rect0(0, 0, LW, LH, "#FFFFFF"), fn]
def V10():  # eşleştirme: yatak, bavul, ilaç, sınav, yağmur bulutu, iftar sofrası
    ic = [_hucre(yatak(400, 480, 520)), _hucre(bavul(400, 520, 360)), _hucre(ilac_sisesi(330, 500, 260) + hap_kutusu(510, 500, 200)),
          _hucre(sinav_kagidi(310, 130, 180)), [rect0(0, 0, LW, LH, "#FFFFFF"), p("yagmur_bulutu", 400, 480, h=340)],
          _hucre(p("iftar_sofrasi", 400, 520, h=400))]
    panel_sahne(f"{KOD}_V10", OUT, ic, cols=3)

def V11():  # gün dizisi karışık: [sahur gece] [iftar gün batımı] [öğle]; doğru 1-3-2
    a = [rect0(0, 0, LW, LH, DIN["gece"]), hilal(620, 120, 50), masa(400, 600, 500, 200), p("hurma", 400, 402, h=80)]
    b = [rect0(0, 0, LW, LH, DIN["alacakaranlik"]), circle0(400, 470, 90, "#F6C35B"), rect0(0, 470, LW, 130, "#C89B6E"), cami_siluet(400, 470, 240, "#5A3E2E")]
    c = [rect0(0, 0, LW, LH, "#D6ECF8"), gunes(400, 110, 60), rect0(0, 470, LW, 130, P["cimen"]), cami_siluet(400, 470, 240, "#D9CDB8")]
    panel_sahne(f"{KOD}_V11", OUT, [a, b, c])

def V12():  # yeni dikilmiş fidanlar ve sulama: bereket dileği
    s = Sahne(W, H); s.ekle(gok(W, H, "#E3F1FA"), zemin(W, 640, "#8C6A45"))
    for i in range(6): s.ekle(filiz(220 + i * 230, 760 + (i % 2) * 40, 110))
    s.ekle(p("traktor", 1350, 640, h=200))
    s.kaydet(yol("V12"))

def V13():  # bağış: kumbara ve yardım kolisi (Allah razı olsun)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4F1EA"), zemin(W, 740, "#DDD3C2"))
    s.ekle(p("bagis_kumbarasi", 500, 820, h=360), p("yardim_kolisi", 1050, 840, h=300))
    s.kaydet(yol("V13"))

def V14():  # bayram tebrik kartları: hilal, cami, gül, Kâbe simgeli 4 boş kart
    s = Sahne(W, H); cw = 340
    simgeler = [lambda x, y: hilal(x, y, 60, gok_renk=DIN["acik"]) , lambda x, y: cami_siluet(x, y + 70, 120, DIN["ana"]),
                lambda x, y: vazo_cicek(x, y + 80, 160, ("#D9574F",) * 3), lambda x, y: p("kabe", x, y + 75, h=140)]
    for i, fn in enumerate(simgeler):
        x = 50 + i * (cw + 50); s.ekle(kart(x, 160, cw, 520, fn(x + cw / 2, 160 + 150)))
    s.kaydet(yol("V14"))

def V15():  # yağmur duası: önce kurak tarla, kara bulutlar geliyor (tek sahne)
    s = Sahne(W, H); s.ekle(gok(W, H, "#E9E2D0"), catlak_toprak(0, 600, W, 300, 5))
    s.ekle(p("yagmur_bulutu", 1250, 380, h=260), bulut0(900, 160, 130, "#B7BFC9"))
    for i in range(8): s.ekle(kuru_ot(120 + i * 180, 680 + (i % 3) * 60, 70))
    s.kaydet(yol("V15"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
