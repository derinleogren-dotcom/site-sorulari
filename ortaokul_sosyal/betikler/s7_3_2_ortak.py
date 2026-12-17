import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.3.2"; OC = "SB.7.3.2 Değişen dünya dengeleri karşısında Osmanlı Devleti'nin uyguladığı yenilikleri neden ve sonuçlarıyla yorumlayabilme"
BAS = "Sosyal Bilgiler 7 · SB.7.3.2 Değişen Dünya Dengeleri ve Osmanlı Yenilikleri · "
def vv(kod, **kw): return vg("SB.7.3.2_" + kod, **kw)
# Bileşenler: a yeniliklerin nedenlerini inceler · b etkilediği unsurları inceler · c etkilerini sorgular · ç neden ve sonuçlarını bilgilere dayanarak ifade eder
# V01 harita: kırmızı eski yol (Hindistan → Osmanlı toprakları → Avrupa), mavi deniz yolu (Avrupa → Afrika'nın güneyi → Hindistan); i0 Hindistan, i1 Avrupa (Batı Avrupa/İtalya kıyısı), i2 Ümit Burnu; turuncu XVI-XVIII. yy Osmanlı toprakları (temsilî: Anadolu, Balkanlar, Suriye, Irak, Mısır); bant 0
# V02 önce/sonra: el yazması (rulo, kalem, mürekkep) / baskı makinesi + kitaplar; i0, i1; bant 0, 1
# V03 önce/sonra: köyde el tezgâhı / şehirde fabrika, buharlı gemi, lokomotif; i0, i1; bant 0, 1
# V04 zaman şeridi: baskı makinesi, asker (yeni düzen ordusu), belge rulosu, telgraf, meclis binası; yıl bantları 0,2,4,6,8; açıklama 1,3,5,7,9
# V05 6 kart: 1 lokomotif, 2 telgraf, 3 buharlı gemi, 4 gazete, 5 istasyon binası, 6 mektup; bant 0-5
# V06 şema: sol harita rulosu (üst), fabrika (orta), açık kitap (alt) → merkez meclis binası → sağda 3 boş kutu
# V07 harita: i0 İstanbul, i1 (İzmit yönü) kırmızı hat; i2 Şam, i3 Medine mor hat (Hicaz); lokomotif; bant 0
# V08 meclis binası (temsilî), yazısız
# V09 önce/sonra: medrese / yeni tip okul binası; i0, i1; bant 0, 1
# V10 tablo: satırlar baskı makinesi, asker, meclis binası, lokomotif; 3 boş sütun; başlık bantları 0-2
# V11 terazi: aşağı inen sol kefe fabrika + buharlı gemi; yukarıda kalan sağ kefe yelkenli; bant 0 (sol), 1 (sağ)
# V12 müze: vitrin 1 baskı makinesi, vitrin 2 telgraf, vitrin 3 gazete; kız (x≈520), erkek (x≈1060); vitrin bantları 0-2
def v01(b0="Kırmızı: eski ticaret yolu · Mavi: yeni deniz yolu", isaret=("1", "2", "3")):
    return vv("V01", isaret={i: t for i, t in enumerate(isaret)}, bant={0: b0} if b0 else None)
def v02(b=("Önce", "Sonra")): return vv("V02", isaret={0: "1", 1: "2"}, bant={i: t for i, t in enumerate(b) if t} or None)
def v03(b=("Önce", "Sonra")): return vv("V03", isaret={0: "1", 1: "2"}, bant={i: t for i, t in enumerate(b) if t} or None)
def v04(yillar=("1727", "1793", "1839", "1855", "1876"), acik=("", "", "", "", "")):
    d = {}
    for i, (y, a) in enumerate(zip(yillar, acik)):
        d[2 * i] = y; d[2 * i + 1] = a
    return vv("V04", bant=d)
def v05(b=("", "", "", "", "", "")): return vv("V05", isaret={i: str(i + 1) for i in range(6)}, bant={i: t for i, t in enumerate(b) if t} or None)
V06_KUTU = [(1200, 80, 360, 240), (1200, 380, 360, 240), (1200, 680, 360, 240)]
def v06(metinler=("", "", ""), fs=34): return yaz_kutu(vv("V06"), [(*k, m) for k, m in zip(V06_KUTU, metinler) if m], fs=fs)
def v07(b0="Kırmızı: Anadolu Demiryolu · Mor: Hicaz Demiryolu", isaret=("1", "2", "3", "4")):
    return vv("V07", isaret={i: t for i, t in enumerate(isaret)}, bant={0: b0} if b0 else None)
def v08(): return vv("V08")
def v09(b=("Önce", "Sonra")): return vv("V09", isaret={0: "1", 1: "2"}, bant={i: t for i, t in enumerate(b) if t} or None)
def v10(bas=("Nedeni", "Etkilediği alan", "Sonucu"), hucre=None, fs=30):
    s = vv("V10", bant={i: t for i, t in enumerate(bas)})
    if hucre:
        s = yaz_kutu(s, [(340 + 400 * c, 140 + 260 * r, 400, 260, t) for (r, c), t in hucre.items()], fs=fs)
    return s
def v11(b=("", "")): return vv("V11", bant={i: t for i, t in enumerate(b) if t} or None)
def v12(vitrin=("1. vitrin", "2. vitrin", "3. vitrin"), adlar=("Zeynep", "Can")):
    s = vv("V12", bant={i: t for i, t in enumerate(vitrin)})
    return etiketle(s, [(450, 846, 140, 46, adlar[0]), (990, 846, 140, 46, adlar[1])])
