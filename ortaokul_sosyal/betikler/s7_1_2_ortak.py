import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.1.2"; OC = "SB.7.1.2 Özel gereksinimli bireyler için fırsat eşitliğini sürdürmeye yönelik fikir üretebilme"
BAS = "Sosyal Bilgiler 7 · SB.7.1.2 Özel Gereksinimli Bireyler İçin Fırsat Eşitliği · "
def vv(kod, **kw): return vg("SB.7.1.2_" + kod, **kw)
# Bileşenler: a fırsat eşitliğini sürdürmenin önemini fark eder · b benzer girişimleri inceler · c yeni fikirler üretir
# V01 okul girişi: panel 1 yalnız merdiven, panel 2 merdiven + rampa + sarı şerit; bant 0,1; isaret 0,1 panel köşesi
# V02 kaldırım: sarı hissedilebilir yüzey; i0 direk, i1 çöp kutusu, i2 boş şerit; yürüyen kız
# V03 simge kartları: 0 tekerlekli sandalye, 1 baston (görme), 2 üstü çizili kulak (işitme), 3 kabartma nokta, 4 asansör, 5 rampa; kart numarası isaret 1,3,4,9,10,12
# V04 otobüs açılır rampa + boş tekerlekli sandalye + simge (yazısız)
# V05 kabartma alfabe: hücre 0 = nokta 1 (a), 1 = 1,2 (b), 2 = 1,4 (c), 3 = 1,4,5 (d), 4 ve 5 boş; bant 0-5
# V06 tablo: okul 1/2 (isaret 0,1); satır rampa, asansör, kabartma yazı, işitme desteği, tekerlekli sandalye erişimi; Okul1 ✓✓✗✗✓, Okul2 ✗✓✓✗✗
# V07 sınıf: öğretmen, Zeynep (yanında boş tekerlekli sandalye), Ali
# V08 fikir panosu: 4 boş not, Can gösteriyor, Elif
# V09 kesit: i0 merdiven, i1 asansör, i2 rampa
# V10 sesli trafik ışığı: i0 ışık, i1 ses dalgaları, i2 sarı şerit
# V11 resimli grafik: kitap okuma 4, afiş 3, resim 2,5, spor 3,5 simge; bant 0-3 satır, 4 alt not (1 simge = 2 öğrenci)
# V12 akış: büyüteç, kitap, ampul, pano; bant 0-3
V03_KART = {1: "1", 3: "2", 4: "3", 9: "4", 10: "5", 12: "6"}
def v03(bant=None): return vv("V03", isaret=V03_KART, bant=bant or {})
def v07(adlar=True):
    s = vv("V07")
    return etiketle(s, [(170, 836, 160, 46, "Öğretmen"), (840, 836, 130, 46, "Zeynep"), (1295, 836, 110, 46, "Ali")]) if adlar else s
V08_N = [(572, 172, 136, 136), (932, 172, 136, 136), (572, 342, 136, 136), (932, 342, 136, 136)]
def v08(notlar, fs=26):
    s = etiketle(vv("V08"), [(270, 836, 120, 46, "Can"), (1270, 836, 120, 46, "Elif")])
    return yaz_kutu(s, [(*V08_N[i], t) for i, t in enumerate(notlar) if t], fs=fs)
def v11(satir, not_="Her simge 2 öğrenciyi göstermektedir."):
    return vv("V11", bant={**{i: t for i, t in enumerate(satir)}, 4: not_})
def v02(isaret=None): return vv("V02", isaret=isaret or {0: "1", 1: "2", 2: "3"}, isaret_ok={1: (871, 645)})
