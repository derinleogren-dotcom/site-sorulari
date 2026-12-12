import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.2.1"; OC = "SB.7.2.1 Küreselleşmenin insan ve toplum hayatında meydana getirdiği değişimi yorumlayabilme"
BAS = "Sosyal Bilgiler 7 · SB.7.2.1 Küreselleşmenin İnsan ve Toplum Hayatına Etkisi · "
def vv(kod, **kw): return vg("SB.7.2.1_" + kod, **kw)
# Bileşenler: a değişimi inceler · b bağlamdan kopmadan dönüştürür · c nesnel, doğru ve anlamı değiştirmeden yeniden ifade eder
# V01 dünya: İstanbul merkez; i0 New York, i1 Londra, i2 Tokyo (kırmızı = hava), i3 São Paulo, i4 Sidney, i5 Lagos (mavi = deniz), i6 Şanghay (kırmızı); bant 0
# V02 dünya: 5 renkli nokta (New York yeşil, İstanbul turuncu, Lagos pembe, Şanghay i0 işaretli, Tokyo mavi) → telefon
# V03 önce/sonra: i0 mektup + kum saati, i1 tablette görüntülü konuşma; bant 0,1
# V04 market rafı, 5 renkli kutu; anne (x≈1050), Zeynep (x≈1250), sepet
# V05 çizgi grafik: eksen bant 0-5 (0,20,..,100), yıl bant 6-9; nokta i0-i3 = 42, 70, 91, 96 (%, internet erişimi olan hane)
# V06 konteyner gemisi + kamyon (yazısız)
# V07 yiyecek kartları: i0 pizza, i1 sandviç, i2 dondurma, i3 ekmek, i4 sebze tabağı, i5 çay takımı; bant 0-5
# V08 uydu: i0 Amerika'da nokta, i1 Türkiye civarında nokta; sinyal TV ve telefona
# V09 Avrupa: fabrika dumanı bulutları doğuya; bant 0
# V10 Can (x≈400) tablette 4 karelik çevrim içi ders
# V11 kavram haritası: dünya; gemi (sol üst), telefon (sağ üst), pizza (sol alt), fabrika (sağ alt); 4 boş kutu
# V12 kartlar i0 uçak, i1 telefon, i2 fabrika, i3 abur cubur, i4 e-kitap, i5 gemi; yeşil ✓ kutu, kırmızı ✗ kutu
SEHIR = {0: "1", 1: "2", 2: "3", 3: "4", 4: "5", 5: "6", 6: "7"}
def v01(isaret=None, b0="Kırmızı kesik çizgi: hava yolu · Mavi kesik çizgi: deniz yolu"):
    return vv("V01", isaret=SEHIR if isaret is None else isaret, bant={0: b0})
def v02(): return vv("V02", isaret={0: "1"})
def v03(b0="Geçmiş", b1="Günümüz"): return vv("V03", isaret={0: "1", 1: "2"}, bant={0: b0, 1: b1})
def v04(a="Annesi", b="Zeynep"): return etiketle(vv("V04"), [(985, 846, 130, 46, a), (1185, 846, 130, 46, b)])
def v05(nokta=None):
    b = {0: "0", 1: "20", 2: "40", 3: "60", 4: "80", 5: "100", 6: "2010", 7: "2015", 8: "2020", 9: "2024"}
    return vv("V05", bant=b, isaret=nokta or {0: "A", 1: "B", 2: "C", 3: "D"})
def v07(adlar=("Pizza", "Sandviç", "Dondurma", "Ekmek", "Sebze tabağı", "Çay")):
    return vv("V07", isaret={i: str(i + 1) for i in range(6)}, bant={i: t for i, t in enumerate(adlar)})
def v08(): return vv("V08", isaret={0: "1", 1: "2"})
def v10(a="Can"): return etiketle(vv("V10"), [(335, 846, 130, 46, a)])
V11_K = [(60, 320, 460, 110), (1080, 320, 460, 110), (60, 560, 460, 110), (1080, 560, 460, 110)]  # gemi, telefon, pizza, fabrika
def v11(metinler=("", "", "", ""), fs=34): return yaz_kutu(vv("V11"), [(*V11_K[i], t) for i, t in enumerate(metinler) if t], fs=fs)
V12_K = [(80, 800, 680, 360), (840, 800, 680, 360)]
def v12(yesil="", kirmizi="", fs=40):
    s = vv("V12", isaret={i: str(i + 1) for i in range(6)})
    return yaz_kutu(s, [(*V12_K[0], yesil), (*V12_K[1], kirmizi)][:2], fs=fs) if (yesil or kirmizi) else s
