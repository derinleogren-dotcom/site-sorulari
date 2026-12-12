"""HB.1.4.1 Yaşadığı yerin ve ülkemizin genel özelliklerini açıklayabilme · 1. sınıf, 18. hafta (2. dönemde devam)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.4.1"
LW, LH, ZY = 800, 620, 540


def V01():  # köy - şehir karşılaştırması (2 panel)
    a = [arka("ap_koy", LW, 450 * LW / 800)]
    b = [arka("ap_sehir", LW, 450 * LW / 800)]
    paneller([a, b], LW, 450).kaydet(OUT + f"{KOD}_V01")


def V02():  # yeryüzü şekilleri / doğal çevre: dağ, sahil, ova-tarla, orman (izgara)
    c = [[arka(ad, LW, 450)] for ad in ("ap_dag", "ap_sahil", "ap_tarla", "ap_orman")]
    izgara(c, 2, LW, 450).kaydet(OUT + f"{KOD}_V02")


def V03():  # konut türleri: apartman, müstakil ev, köy evi, ahşap ev (izgara, bantlar boş)
    def hucre(ad, h):
        return ic_mekan(LW, 450, 400, duvar="#EAF4FB", taban=P["cimen"]) + [esya(ad, LW / 2, 405, h)]
    c = [hucre("apartman", 360), hucre("mustakil_ev", 300), hucre("koy_evi", 290), hucre("ahsap_ev", 300)]
    izgara(c, 4, 420, 450).kaydet(OUT + f"{KOD}_V03")


def V04():  # yaşanılan yere göre iş: (a) tarlada çiftçi ve traktör (b) şehirde dükkânında esnaf
    a = [arka("ap_tarla", LW, LH), kisi("ciftci_yan_duz", 250, LH - 40, 470), esya("traktor", 560, LH - 40, 220, ayna=True)]
    b = [arka("ap_market", LW, LH), kisi("esnaf_on_duz", 400, LH - 40, 470)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V04")


def V05():  # Kerem köyde, balonu boş ("Ben ... yaşıyorum")
    s = Sahne(W, H); s.ekle(arka("ap_koy"))
    s.ekle(kisi("kerem_on_gosteren", 980, 880))
    s.ekle(balon(1080, 150, 400, 130, 1020, 440)); s.etiket_bandi(1080, 150, 400, 130)
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # Ece şehirde apartman önünde, balonu boş
    s = Sahne(W, H); s.ekle(arka("ap_sehir"))
    s.ekle(kisi("ece_on_gosteren", 620, 880))
    s.ekle(balon(120, 150, 400, 130, 600, 440)); s.etiket_bandi(120, 150, 400, 130)
    s.kaydet(OUT + f"{KOD}_V06")


calistir([V01, V02, V03, V04, V05, V06], sys.argv)
onizleme(OUT, KOD)
