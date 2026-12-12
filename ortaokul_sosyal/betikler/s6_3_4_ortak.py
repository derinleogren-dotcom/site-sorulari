import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import anahtar, yatay_grafik, etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.6.3.4"; OC = "SB.6.3.4 XI-XIII. yüzyıllar arasında meydana gelen siyasi faaliyetler ve askerî mücadelelerin Anadolu'nun Türkleşmesi ve İslamlaşmasına etkisini özetleyebilme"
BAS = "Sosyal Bilgiler 6 · SB.6.3.4 Anadolu'nun Türkleşmesi ve İslamlaşması · "
def vv(kod, **kw): return vg("SB.6.3.4_" + kod, **kw)
# Bileşenler: a siyasi faaliyet ve askerî mücadeleleri çözümler · b sınıflandırır · c Türkleşme ve İslamlaşmaya etkisini yorumlar
# V01 Türkiye haritası: isaret 0 Malazgirt (doğu, kılıç), 1 Miryokefalon (güneybatı, kılıç), 2 Kösedağ (Sivas, kılıç), 3 İznik (sarı), 4 Konya (sarı); bant 0 alt
# V02 beylik haritası, lejant bant 0 mavi Saltuklu (Erzurum), 1 yeşil Mengücekli (Erzincan), 2 sarı Danişmentli (Sivas-Tokat-Kayseri), 3 pembe Artuklu (Diyarbakır-Mardin), 4 mor Çaka (İzmir)
# V03 zaman şeridi: kılıç, kale, kılıç, kılıç; bant 0/2/4/6 yıl, 1/3/5/7 açıklama
# V04 Haçlı güzergâhı: isaret 0 İstanbul, 1 Konya, 2 Kudüs; bant 0
# V05 merkez çapraz kılıç → çadır (sol üst), cami (sağ üst, Osmanlı tipi!), kervansaray (sol alt), BOŞ (sağ alt, v05_bos)
# V06 ticaret yolu Antalya-Konya-Kayseri-Sivas-Erzurum + Sivas-Sinop; isaret 0 Antalya, 1 Alanya, 2 Sinop; bant 0
# V07 kale önünde ordugâh (otağ, çadırlar, kırmızı sancaklar), kişi yok
# V08 8 kart: i0 kılıç, i1 antlaşma belgesi (parşömen), i2 kale, i3 sikke, i4 ordugâh çadırı, i5 mektup, i6 otağ, i7 kervansaray; bant 0 mavi kutu, 1 turuncu kutu
# V09 Türkmen göçü: isaret 0 Horasan (oklar başı), kırmızı nokta Malazgirt; bant 0
# V10 İznik → Konya kesik ok, kale simgeleri, İstanbul mor nokta; bant 0
# V11 Moğol okları (mor, doğudan), isaret 0 Kösedağ; bant 0
# V12 tablo: satır simgeleri kılıç, kale, kılıç, kılıç; bant 0-2 sütun başlığı; hücreler v12()
def v05_bos(t, fs=60): return yaz_kutu(vv("V05"), [(1150, 670, 400, 260, t)], fs=fs)
def v12(basliklar, hucre, fs=40):
    s = vv("V12", bant={i: b for i, b in enumerate(basliklar)})
    return yaz_kutu(s, [(340 + c * 400 + 8, 140 + r * 260 + 8, 384, 244, t) for (r, c), t in hucre.items() if t], fs=fs)
def v03(yil, aciklama):
    b = {}
    for i in range(4): b[2 * i] = yil[i]; b[2 * i + 1] = aciklama[i]
    return vv("V03", bant=b)
