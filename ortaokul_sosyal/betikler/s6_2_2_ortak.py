import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import anahtar, yatay_grafik, etiketle
KAZ = "SB.6.2.2"; OC = "SB.6.2.2 Ülkemizin doğal ve beşerî çevre özellikleri arasındaki ilişkiyi çözümleyebilme"
BAS = "Sosyal Bilgiler 6 · SB.6.2.2 Doğal ve Beşerî Çevre İlişkisi · "
def vv(kod, **kw): return vg("SB.6.2.2_" + kod, **kw)
# Bileşenler: a doğal ve beşerî çevre özelliklerini belirler · b aralarındaki ilişkiyi belirler
# V01 iklim haritası: bant 0 yeşil (Karadeniz), 1 turuncu (Akdeniz), 2 mor (Marmara/geçiş), 3 krem (karasal) lejant; isaret 0 Trabzon kıyısı, 1 Antalya, 2 Balıkesir-Bursa, 3 Kırşehir-Kayseri
# V02 yükselti: bant 0 yeşil alçak, 1 sarı orta, 2 kahve yüksek (Doğu Anadolu)
# V03 nüfus yoğunluğu: bant 0 koyu kırmızı yoğun, 1 turuncu orta, 2 açık seyrek; isaret 0 İstanbul (yoğun), 1 Tunceli (seyrek), 2 Konya (açık), 3 Gaziantep (yoğun). Konya'yı soru dayanağı yapma.
# V04 2x2: isaret 0 dağlık alan (taş ev, koyun), 1 ova (buğday, traktör), 2 kıyı (yük gemisi), 3 şehir (apartman, fabrika); bant 0-3 panel altları
# V05: kart isaret 0 ahşap ev, 1 taş ev, 2 cumbalı konak; bant 0-2 kart altları; harita isaret 3 Doğu Karadeniz, 4 İç/Doğu Anadolu sınırı (Sivas), 5 Trakya
# V06: sol harita (Rize yeşil nokta, Antalya turuncu, Konya sarı isaret 0); sağ sütun grafik yeşil 2300, turuncu 1100, sarı 320; bant 0-5 eksen 0..2500 (500'er), 6-8 sütun adları, 9 harita altı yazı, 10 büyük boş alan
# V07 şema: isaret 0 dağ→koyun, 1 ova→traktör, 2 kıyı→gemi, 3 orman→boş kutu
# V08 heyelan sahnesi (yağmur, yamaç, ahşap ve taş evler); bant görünmez
# V09 8 kart: isaret 0 dağ, 1 fabrika, 2 akarsu, 3 tren, 4 orman, 5 apartman, 6 bulut, 7 cami; bant 0 yeşil kutu başlığı, 1 turuncu kutu başlığı
# V10 önce/sonra: isaret 0 vadi-akarsu, 1 baraj-göl-enerji hattı; bant 0, 1 panel altları
# V11 yığılmış sütun: bant 0-5 eksen 0..100 (%20), 6-8 yıllar (1950, 2000, 2023); turuncu şehir, yeşil köy (1950 %25, 2000 %65, 2023 %93 şehir)
# V12 yayla sahnesi: çadır, çoban, koyunlar, inek, dağ eteği; bant görünmez
V06B = {0: "0", 1: "500", 2: "1000", 3: "1500", 4: "2000", 5: "2500", 6: "Rize", 7: "Antalya", 8: "Konya"}
V11B = {0: "%0", 1: "%20", 2: "%40", 3: "%60", 4: "%80", 5: "%100", 6: "1950", 7: "2000", 8: "2023"}
N = lambda n: {i: str(i + 1) for i in range(n)}
import random as _rnd
def oto_anahtar(seed, sabit):
    """14 harflik dengeli anahtar; sabit={indeks: harf} (Tip1 maddeleri). Aynı harf art arda 3 kez gelmez."""
    r = _rnd.Random(seed)
    while True:
        h = list("AAAABBBBCCCDDD") if r.random() < .5 else list("AAABBBCCCCDDDD")
        r.shuffle(h)
        for i, l in sabit.items():
            if h[i] != l:
                j = next((k for k in range(14) if h[k] == l and k not in sabit), None)
                if j is None: break
                h[i], h[j] = h[j], h[i]
        s = "".join(h)
        if all(s[i] == l for i, l in sabit.items()) and not any(s[i] == s[i+1] == s[i+2] for i in range(12)):
            return s
