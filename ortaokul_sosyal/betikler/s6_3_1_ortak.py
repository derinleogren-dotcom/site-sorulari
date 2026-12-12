import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import anahtar, yatay_grafik, etiketle
from s6_2_2_ortak import oto_anahtar
from s6_2_3_ortak import anahtar_s
KAZ = "SB.6.3.1"; OC = "SB.6.3.1 Türkistan'da kurulan ilk Türk devletlerinin medeniyetimize katkılarını sorgulayabilme"
BAS = "Sosyal Bilgiler 6 · SB.6.3.1 Türkistan'da Kurulan İlk Türk Devletleri · "
def vv(kod, **kw): return vg("SB.6.3.1_" + kod, **kw)
# Bileşenler: a merak ettiği konuyu tanımlar · b kaynaklara dayanarak soru sorar · c kaynaklardan bilgi toplar · ç bilgilerin doğruluğunu değerlendirir · d çıkarım yapar
# V01 harita: Türkistan sarı, Anadolu turuncu, Orhun kırmızı nokta (Moğolistan); isaret 0 Kazakistan içinde, 1 Anadolu, 2 Türkmenistan/Özbekistan; batıya göç okları; bant 0 alt
# V02 yazıtlı taş anıt (soyut işaretler), Zeynep (kız, solda) ve Ali (oğlan, sağda); bantlar görünmez → v02_adlar
# V03 kurultay: otağ önünde sandalyelerde 4 yetişkin; bant 0 görünmez
# V04 onlu sistem: kırmızı 1 → 10 turuncu → 100 küçük; bant 0/1/2 sağda; alt boş kutu (kutu ile)
# V05 12 hayvanlı takvim: saat yönünde 1 isaret0, 2 sığır, 3 i1, 4 i2, 5 i3, 6 i4, 7 i5, 8 koyun, 9 i6, 10 tavuk, 11 köpek, 12 i7
# V06 önce (i0: çadır, koyun) / sonra (i1: kerpiç ev, buğday, kitap); bant 0, 1 alt
# V07 tahta baskı kalıbı → kâğıda baskı → kitap; bant 0-2
# V08 zaman şeridi: otağ, yazıtlı taş, kitap; bant 0/2/4 yıl, 1/3/5 açıklama
# V09 tablo: satır i0-i2 numara, b0-b2 devlet adı; sütun simgeleri: yazıtlı taş, otağ, buğday, halı; hücreler boş
# V10 kütüphane: Defne (kız, solda), Emre (oğlan, sağda), ekranda taş anıt, kitap, büyüteç; bantlar görünmez → v10_adlar
# V11 sorgulama akışı: büyüteç → balon → kitap → ampul; bant 0-3
# V12 bozkır (arka planda buğday tarlası!): otağ, çadır, ateş, 2 koyun, inek; bant 0 görünmez
N = lambda n: {i: str(i + 1) for i in range(n)}
def v02_adlar(a): return etiketle(vv("V02"), [(x, y, w, h, t) for (x, y, w, h), t in zip([(1065, 380, 160, 48), (1345, 355, 150, 48)], a) if t])
def v10_adlar(a): return etiketle(vv("V10"), [(x, y, w, h, t) for (x, y, w, h), t in zip([(300, 395, 150, 48), (1150, 395, 150, 48)], a) if t])
