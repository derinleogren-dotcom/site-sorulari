import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.3.1"; OC = "SB.7.3.1 Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikaları sorgulayabilme"
BAS = "Sosyal Bilgiler 7 · SB.7.3.1 Osmanlı Devleti'nin Cihan Devleti Hâline Gelmesini Sağlayan Politikalar · "
def vv(kod, **kw): return vg("SB.7.3.1_" + kod, **kw)
# Bileşenler: a merak ettiği konuyu tanımlar · b kaynaklara dayanarak soru sorar · c kaynaklardan bilgi toplar · ç bilgilerin doğruluğunu değerlendirir · d çıkarım yapar
# V01 harita: turuncu Anadolu, sarı Balkanlar, yeşil Mısır-Suriye-Irak-Macaristan; lejant b0 turuncu, b1 sarı, b2 yeşil
# V02 kütükler üzerinde karadan taşınan gemi (kaledeki bayrak yanlış: yeniden çizim) — sorularda kaleye değinme
# V03 Anadolu'dan Rumeli'ye 3 ok + köy evleri; i0 Edirne, i1 Bursa; bant 0
# V04 döngü: kale (üst) → tarla (sağ) → köylü (alt) → asker (sol) → kale; merkez bant 0
# V05 Akdeniz: i0 Preveze, i1 Rodos, i2 Cezayir, i3 Kıbrıs; 4 gemi; bant 0
# V06 kırmızı İpek yolu (İstanbul-Bursa-Sivas-Erzurum-Tebriz), mavi Baharat yolu (Basra-Bağdat-Halep; Kızıldeniz kolu); bant 0
# V07 kervansaray önü çarşı: halıcı (x≈300), nine (520), çinici (1150), dede (1400) — bantlar görünmez, etiketle
# V08 basamak: çocuk b0, gömlekli adam b1, önlüklü usta b2
# V09 zaman şeridi: kale, kervansaray, gülleler, cami, gemi; yıl bantları b0,b2,b4,b6,b8; açıklama b1,b3,b5,b7,b9
# V10 kavram haritası: merkez kale; köy evi (üst), tarla (sağ), gemi (sağ alt), kervansaray (sol alt), boş daire (sol)
# V11 8 kart: 1 gemi, 2 gülle, 3 kervansaray, 4 sikke, 5 köy evi, 6 belge, 7 kale, 8 tarla; 3 kutu
# V12 kütüphane: Defne (x≈400), Emre (x≈1200); masada belge rulosu, sikke
def v01(b=("1. dönem", "2. dönem", "3. dönem")): return vv("V01", bant={i: t for i, t in enumerate(b)})
def v02(): return vv("V02")
def v03(b0="Anadolu'dan Rumeli'ye göç yolları"): return vv("V03", isaret={0: "1", 1: "2"}, bant={0: b0} if b0 else None)
def v04(b0=""): return vv("V04", bant={0: b0}) if b0 else vv("V04")
def v05(b0="Akdeniz'de bazı önemli noktalar"): return vv("V05", isaret={i: str(i + 1) for i in range(4)}, bant={0: b0} if b0 else None)
def v06(b0="Kırmızı: İpek yolu · Mavi: Baharat yolu"): return vv("V06", bant={0: b0} if b0 else None)
def v07(adlar=("K", "L", "M", "N")):
    return etiketle(vv("V07"), [(x - 35, 846, 70, 46, a) for x, a in zip((300, 520, 1150, 1400), adlar) if a])
def v08(b=("Çırak", "Kalfa", "Usta")): return vv("V08", bant={i: t for i, t in enumerate(b)})
def v09(yillar=("1299", "1326", "1453", "1517", "1538"), acik=("", "", "", "", "")):
    d = {}
    for i, (y, a) in enumerate(zip(yillar, acik)):
        d[2 * i] = y; d[2 * i + 1] = a
    return vv("V09", bant=d)
V10_BOS = (330, 380, 180, 112)
def v10(metin="?", fs=40): return yaz_kutu(vv("V10"), [(*V10_BOS, metin)], fs=fs)
def v11(b=("", "", "")): return vv("V11", isaret={i: str(i + 1) for i in range(8)}, bant={i: t for i, t in enumerate(b)})
def v12(adlar=("Defne", "Emre")): return etiketle(vv("V12"), [(330, 846, 140, 46, adlar[0]), (1130, 846, 140, 46, adlar[1])])
