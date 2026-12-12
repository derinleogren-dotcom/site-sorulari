import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.1.3"; OC = "SB.7.1.3 Türk toplumunun millî meseleler karşısında gösterdiği tutum ve davranışlara ilişkin çıkarım yapabilme"
BAS = "Sosyal Bilgiler 7 · SB.7.1.3 Millî Meseleler Karşısında Türk Toplumunun Tutum ve Davranışları · "
def vv(kod, **kw): return vg("SB.7.1.3_" + kod, **kw)
# Bileşenler: a varsayımda bulunur · b örnekleri listeler · c karşılaştırır · ç farklı millî meseleler için önermelerde bulunur · d toplumsal birlikteliğe etkisi açısından değerlendirir
# V01 kağnılar + mermiler (kişi yok); bant 0 alt
# V02 bayrak, kumbara → ok → uçak (yolcu uçağı görünümlü: tarihî kampanya diye sunma, simgesel kullan); bant 0
# V03 hasarlı bina, yardım kamyonu, koli; bant 0 oğlan, 1 kız, 2 baba
# V04 okul bahçesinde bağış standı; bant 0 öğretmen, 1 oğlan (Can), 2 kız (Defne)
# V05 2023 depremleri haritası: 11 il kırmızı; İstanbul, İzmir, Ankara, Trabzon, Van'dan oklar; bant 0
# V06 zaman şeridi: mermi, kağnı, gemi, hasarlı bina, koli; bant çift = yıl, tek = açıklama
# V07 Kıbrıs haritası; i0 ada (sarı), i1 Anadolu; bant 0
# V08 bayrak asılı apartman ve ev (bant yok)
# V09 sütun grafik: eksen bant 0-5 (0,6,..,30), sınıf bant 6-9; değerler 18, 24, 30, 12
# V10 iki panel: i0 kağnı + mermi, i1 kamyon + koliler; bant 0,1
# V11 yanmış alanda fidan: bant 0 oğlan (Emre), 1 kız (Elif), 2 itfaiye eri
# V12 kavram haritası: merkez bayrak; kumbara (sol üst), kağnı (sağ üst), koli (sol alt), boş kutu (sağ alt)
V12_BOS = (1150, 672, 400, 256)
def v12(metin="?", fs=60): return yaz_kutu(vv("V12"), [(*V12_BOS, metin)], fs=fs)
def v09(): return vv("V09", bant={0: "0", 1: "6", 2: "12", 3: "18", 4: "24", 5: "30", 6: "7-A", 7: "7-B", 8: "7-C", 9: "7-D"})
def v06(yil=("1915", "1919-1922", "1974", "1999", "2023"), aciklama=("", "", "", "", "")):
    b = {}
    for i in range(5): b[2 * i] = yil[i]; b[2 * i + 1] = aciklama[i]
    return vv("V06", bant=b)
def v07(b0="Kıbrıs Adası ve Anadolu"): return vv("V07", isaret={0: "1", 1: "2"}, bant={0: b0})
def v10(b0="Geçmiş", b1="Günümüz"): return vv("V10", isaret={0: "1", 1: "2"}, bant={0: b0, 1: b1})
def v03(a="Ali", b="Zeynep", c="Babası"): return etiketle(vv("V03"), [(1085, 846, 130, 46, a), (1285, 846, 130, 46, b), (1435, 846, 130, 46, c)])
def v04(a="Öğretmen", b="Can", c="Defne"): return etiketle(vv("V04"), [(220, 846, 160, 46, a), (1155, 846, 130, 46, b), (1355, 846, 130, 46, c)])
def v11(a="Emre", b="Elif", c="İtfaiye eri"): return etiketle(vv("V11"), [(695, 850, 130, 46, a), (1015, 850, 130, 46, b), (1320, 850, 160, 46, c)])
