import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu
KAZ = "SB.7.4.1"; OC = "SB.7.4.1 Türkiye Cumhuriyeti'nin temel niteliklerini özetleyebilme"
BAS = "Sosyal Bilgiler 7 · SB.7.4.1 Türkiye Cumhuriyeti'nin Nitelikleri · "
# Bileşenler: a çözümler · b sınıflandırır · c yorumlar
def vv(kod, **kw): return vg("SB.7.4.1_" + kod, **kw)
def v01(): return vv("V01")            # sınıfta sandık başı: kabin, şeffaf sandık, anne-dede-nine sırada
def v02(): return vv("V02")            # sol: saltanat çadırı | sağ: meclis binası, bayrak, sandık
def v03(): return vv("V03", isaret={0: "1", 1: "2", 2: "3"})   # 1 anayasa kitabı 2 terazi 3 adliye
def v04(): return vv("V04")            # cami, kilise, havra; yürüyen insanlar
def v05(): return vv("V05")            # belediye görevlisi yaşlıya koli; okul servisi; ambulans
def v06(): return vv("V06", isaret={i: str(i + 1) for i in range(6)})  # 1 okul 2 hastane 3 gazete 4 otobüs 5 ev 6 sandık
def v07(t=""): return yaz_kutu(vv("V07"), [(1215, 790, 345, 240, t)], fs=40) if t else vv("V07")  # merkez bayrak; sandık, terazi, hastane, ibadethaneler, kitap, boş kutu (sağ alt)
def v08(): return vv("V08")            # zaman şeridi 5 simge: meclis binası, bayrak, kitap, kadın+sandık, belge
def v09(): return vv("V09")            # sınıf başkanlığı: kırmızı 12, mavi 9, sarı 5 çetele
def v10(): return vv("V10", isaret={i: str(i + 1) for i in range(8)})  # 1 sandık 2 terazi 3 hastane 4 ibadethaneler 5 ambulans 6 gazete 7 okul 8 koli
def v11(): return vv("V11", bant={i: str(2 * i) for i in range(7)})    # sandık 10, terazi 8, hastane 6, ibadethaneler 5, kitap 3
def v12(h=("", ""), hucre=None, fs=34):
    s = vv("V12", bant={i: t for i, t in enumerate(h) if t} or None)
    return yaz_kutu(s, hucre, fs=fs) if hucre else s
V12_H = {(r, c): (x + 10, y + 10, w - 20, 240) for r, y in enumerate((150, 410, 670, 930)) for c, (x, w) in enumerate(((420, 570), (990, 570)))}
def v12h(h, d, fs=42): return v12(h, [(*V12_H[k], t) for k, t in d.items()], fs)
SIFIR = "Boş, ilgisiz ya da yanlış cevap: 0 puan."
def OQ2(kok, parts, *a, **k):
    """parts: [(etiket, kök, tam ölçüt, kısmi ölçüt, puan, bileşen)] → TAM/KISMİ/SIFIR puanlama blokları."""
    q = OQ(kok, [(l, kk, t, p, b) for l, kk, t, ks, p, b in parts], *a, **k)
    for P_, (l, kk, t, ks, p, b) in zip(q["parts"], parts):
        P_["puanlama"] = dict(tam=f"{p} puan: {t}", kismi=ks, sifir=SIFIR)
    return q
