import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.2.2"; OC = "SB.7.2.2 Bölgesel ve küresel sorunların çözümünde ülkemizin rolünü özetleyebilme"
BAS = "Sosyal Bilgiler 7 · SB.7.2.2 Bölgesel ve Küresel Sorunların Çözümünde Ülkemizin Rolü · "
def vv(kod, **kw): return vg("SB.7.2.2_" + kod, **kw)
# Bileşenler: a çözümleme yapar · b sınıflandırma yapar · c yorumlar
# V01 harita: Türkiye'den yardım okları i0 Somali, i1 Pakistan, i2 Afganistan, i3 Suriye, i4 Libya; bant 0
# V02 harita: Karadeniz tahıl koridoru i0 Odesa, i1 İstanbul Boğazı; gemi; ekmek simgesi; bant 0
# V03 çadır kent + yardım kolileri (bant görünmez)
# V04 hasarlı bina, iki kurtarma görevlisi (x≈910, x≈1350), köpek, Türk bayrağı
# V05 masada üç yetişkin (x≈350 mavi, 800 turuncu, 1250 yeşil bayrakçık)
# V06 sütun: kâğıt mavi 120, plastik sarı 80, cam yeşil 60, metal gri 40; eksen bantları b0..b6 = 0..120
# V07 kurak alanda su kuyusu + pompa, Türk bayrağı; V08 kurum binası önünde 7 bayrak
# V09 kartlar i0 sel, i1 fabrika, i2 çadır, i3 heyelan, i4 termometre, i5 hasarlı bina; kutu b0 mavi, b1 turuncu
# V10 termometre → sel, kuraklık, çadır, boş kutu (1150,672,400,256)
# V11 pist: uçak, koliler, kamyon; V12 akış büyüteç → kumbara → uçak → okul; 4 bant
ULKE = ["Somali", "Pakistan", "Afganistan", "Suriye", "Libya"]
def v01(isaret=None, b0="1 Somali · 2 Pakistan · 3 Afganistan · 4 Suriye · 5 Libya"):
    return vv("V01", isaret=isaret or {i: str(i + 1) for i in range(5)}, bant={0: b0} if b0 else None)
def v02(b0="Tahıl gemilerinin rotası"):
    return vv("V02", isaret={0: "1", 1: "2"}, bant={0: b0} if b0 else None)
def v03(): return vv("V03")
def v04(adlar=None):
    s = vv("V04")
    return etiketle(s, [(845, 846, 130, 46, adlar[0]), (1285, 846, 130, 46, adlar[1])]) if adlar else s
def v05(adlar=("A", "B", "C")):
    return etiketle(vv("V05"), [(x - 40, 846, 80, 46, a) for x, a in zip((350, 800, 1250), adlar)])
def v06(): return vv("V06", bant={i: str(20 * i) for i in range(7)})
def v07(): return vv("V07")
def v08(): return vv("V08")
def v09(b0="", b1=""):
    return vv("V09", isaret={i: str(i + 1) for i in range(6)}, bant={0: b0, 1: b1})
V10_BOS = (1150, 672, 400, 256)
def v10(metin="?", fs=60): return yaz_kutu(vv("V10"), [(*V10_BOS, metin)], fs=fs)
def v11(): return vv("V11")
def v12(b=("Sorunu belirleme", "Yardım toplama", "Ulaştırma", "Kalıcı çözüm")):
    return vv("V12", bant={i: t for i, t in enumerate(b)})
