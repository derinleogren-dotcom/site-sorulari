import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.3.3"; OC = "SB.7.3.3 Osmanlı kültür ve medeniyet unsurlarına ilişkin oluşturduğu ürünü paylaşabilme"
BAS = "Sosyal Bilgiler 7 · SB.7.3.3 Osmanlı Kültür ve Medeniyeti · "
def vv(kod, **kw): return vg("SB.7.3.3_" + kod, **kw)
# Bileşenler: a kanıtlara dayanarak çıkarım yapar · b kanıtlardaki bilgilerden hareketle görüşünü yansıtan ürün oluşturur · c oluşturduğu ürünü paylaşır
# V01 külliye üstten: i0 merkez (kubbeli cami), i1 sol üst, i2 sağ üst, i3 sol alt, i4 sağ alt (avlulu birimler), i5 alt orta küçük çift kubbeli yapı
# V02 6 kart: 1 süslü levha çerçevesi (hat-tezhip), 2 tezhip deseni, 3 ebru (lale), 4 çini tabak, 5 halı, 6 desenli vazo
# V03 4 kart: 1 çeşme, 2 sadaka taşı, 3 kervansaray kapısı, 4 şadırvan; bant 0-3
# V04 gölge oyunu perdesi, iki soyut silüet; 3 çocuk arkadan: x≈520 erkek, 800 kız, 1080 erkek (etiketle)
# V05 mehter çalgıları: davul-zurna (b0), kös (b1), zil (b2)
# V06 akış: büyüteç (b0) → kitap (b1) → palet (b2) → pano (b3)
# V07 sınıf sergisi: i0 cami maketi, i1 çini tabak, i2 ebru; kız solda (x≈250), erkek sağda (x≈1350) (etiketle)
# V08 sütun grafiği 9/7/6/4/2: pano, cami maketi, telefon, kitap, kamera simgeleri; eksen bantları b0..b5 (0,2,...,10)
# V09 çeşme ayrıntısı: i0 kitabe, i1 saçak, i2 musluk (lüle), i3 yalak
# V10 sol simgeler: cami, davul-zurna, süslü çerçeve (hat/tezhip), şeker kâsesi → sağda 4 boş kutu
# V11 afiş şablonu: sarı başlık bandı, cami ve çini resmi, gri metin çizgileri, 2 alt kutu
# V12 sınıf: kız tahtada cami resmini sunuyor (x≈330), oturan erkek (x≈1050), oturan kız (x≈1300)
def v01(isaret=("1", "2", "3", "4", "5", "6")): return vv("V01", isaret={i: t for i, t in enumerate(isaret)})
def v02(b=("", "", "", "", "", "")): return vv("V02", isaret={i: str(i + 1) for i in range(6)}, bant={i: t for i, t in enumerate(b) if t} or None)
def v03(b=("", "", "", "")): return vv("V03", isaret={i: str(i + 1) for i in range(4)}, bant={i: t for i, t in enumerate(b) if t} or None)
def v04(adlar=("Ali", "Zeynep", "Emre")): return etiketle(vv("V04"), [(x - 70, 846, 140, 46, a) for x, a in zip((520, 800, 1080), adlar) if a])
def v05(b=("Davul ve zurna", "Kös", "Zil")): return vv("V05", bant={i: t for i, t in enumerate(b) if t} or None)
def v06(b=("", "", "", "")): return vv("V06", bant={i: t for i, t in enumerate(b) if t} or None)
def v07(adlar=("Elif", "Can")): return etiketle(vv("V07", isaret={0: "1", 1: "2", 2: "3"}), [(165, 846, 170, 46, adlar[0]), (1265, 846, 170, 46, adlar[1])])
def v08(): return vv("V08", bant={i: str(2 * i) for i in range(6)})
def v09(isaret=("1", "2", "3", "4")): return vv("V09", isaret={i: t for i, t in enumerate(isaret)})
V10_KUTU = [(1100, 50 + 260 * i, 420, 220) for i in range(4)]
def v10(metinler=("", "", "", ""), fs=40): return yaz_kutu(vv("V10"), [(*k, m) for k, m in zip(V10_KUTU, metinler) if m], fs=fs)
def v11(baslik="", kutu=("", ""), fs=40):
    k = []
    if baslik: k.append((160, 120, 880, 140, baslik))
    if kutu[0]: k.append((160, 1360, 400, 120, kutu[0]))
    if kutu[1]: k.append((640, 1360, 400, 120, kutu[1]))
    return yaz_kutu(vv("V11"), k, fs=fs) if k else vv("V11")
def v12(adlar=("Defne", "Ali", "Zeynep")): return etiketle(vv("V12"), [(x, 846, 170, 46, a) for x, a in zip((245, 965, 1215), adlar) if a])
