import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import anahtar, yatay_grafik, etiketle
from s6_2_2_ortak import oto_anahtar
KAZ = "SB.6.2.3"; OC = "SB.6.2.3 Ülkemizin Türk dünyasıyla kültürel iş birliklerini yorumlayabilme"
BAS = "Sosyal Bilgiler 6 · SB.6.2.3 Türk Dünyasıyla Kültürel İş Birlikleri · "
def vv(kod, **kw): return vg("SB.6.2.3_" + kod, **kw)
# Bileşenler: a inceler · b bağlamdan kopmadan dönüştürür · c nesnel, doğru ve anlamı değiştirmeden yeniden ifade eder
# V01 harita: isaret 0 Türkiye (Ankara), 1 Azerbaycan (Bakü), 2 Kazakistan (Astana), 3 Kırgızistan (Bişkek), 4 Özbekistan (Taşkent), 5 Türkmenistan (Aşkabat); bant 0 alt
# V02 uçuş yayları Ankara'dan: isaret 0 Bakü, 1 Astana, 2 Bişkek, 3 Taşkent, 4 Aşkabat; bant 0 alt
# V03 Nevruz sahnesi (davul-zurna, dede, ateş, oğlan, kız, anne); bantlar görünmez → v03_adlar
# V04 6 kart: isaret 0 halı, 1 kilim tezgâhı, 2 davul-zurna, 3 eski kitap, 4 çay takımı, 5 otağ; bant 0-5 kart altları
# V05 toplantı: 5 yetişkin, 6 renkli temsilî bayrakçık (gerçek bayrak değil); bantlar görünmez
# V06 resimli grafik: satırlar müzik 3, çay 3,5, otağ 2,5, kitap 4 simge; bant 0-3 satır adları (sağda), 4 alt not
# V07 zaman şeridi: uçak, bina, kitap, radyo; bant 0/2/4/6 yıl, 1/3/5/7 açıklama
# V08 TV + harita: isaret 0 Azerbaycan, 1 Kazakistan, 2 Kırgızistan, 3 Özbekistan, 4 Türkmenistan; bant 0 alt
# V09 kütüphane: solda kız, sağda oğlan, masada eski kitap ve kitaplar; bantlar görünmez → v09_adlar
# V10 Venn: sol Türkiye, sağ Azerbaycan, kesişimde davul-zurna, halı, çay; bant 0, 1 alt; boş kutular V10_SOL / V10_SAG
# V11 okul festivali: otağ, kilim tezgâhı, kız, oğlan; bantlar görünmez → v11_adlar
# V12 akış: ampul → bina → kitap → radyo; bant 0-3 alt
N = lambda n: {i: str(i + 1) for i in range(n)}
V06B = {0: "Halk müziği", 1: "Yemek ve çay", 2: "Otağ sergisi", 3: "Kitap okuma", 4: "Her simge 10 öğrenciyi gösterir."}
V07B = {0: "1992", 1: "Öğrenci değişimi", 2: "1993", 3: "Kültür teşkilatı", 4: "", 5: "Ortak kitaplar", 6: "", 7: "Ortak yayınlar"}
V10_SOL = [(260, 260, 240, 120), (260, 430, 240, 120), (260, 600, 240, 120)]
V10_SAG = [(1100, 260, 240, 120), (1100, 430, 240, 120), (1100, 600, 240, 120)]
def v03_adlar(a): return etiketle(vv("V03"), [(x, y, w, h, t) for (x, y, w, h), t in zip([(410, 300, 140, 48), (930, 420, 140, 48), (1180, 400, 140, 48), (1370, 280, 140, 48)], a) if t])
def v09_adlar(a): return etiketle(vv("V09"), [(x, y, w, h, t) for (x, y, w, h), t in zip([(310, 410, 170, 48), (1130, 410, 160, 48)], a) if t])
def v11_adlar(a): return etiketle(vv("V11"), [(x, y, w, h, t) for (x, y, w, h), t in zip([(1075, 400, 150, 48), (1345, 390, 150, 48)], a) if t])
# Kör çözüm düzeltmesi: sınırda duran işaretlere ülke içine gösterge çizgisi
V01_OK = {3: (1255, 505), 4: (1040, 575)}
V08_OK = {2: (1378, 398), 3: (1212, 382)}
V06B[4] = "Her simge 10, yarım simge 5 öğrenciyi gösterir."
import re as _re
def anahtar_s(S, seed, sabit):
    """Sayısal seçenekleri küçükten büyüğe dizer, bu soruların harfini sabitler, sonra oto_anahtar uygular."""
    sabit = dict(sabit); L = "ABCD"
    for i, q in enumerate(S):
        s = q["secenekler"]
        if not all(_re.fullmatch(r"\d+([.,]\d+)?", x.strip()) for x in s): continue
        o = sorted(range(4), key=lambda k: float(s[k].replace(",", ".")))
        e = q["cevap"]; y = L[o.index(L.index(e))]
        q["secenekler"] = [s[k] for k in o]
        q["celdiriciler"] = {L[o.index(L.index(k))]: v for k, v in q["celdiriciler"].items()}
        assert q["sonuc"].count(f"Cevap {e}.") == 1; q["sonuc"] = q["sonuc"].replace(f"Cevap {e}.", f"Cevap {y}.")
        q["cevap"] = y; sabit[i] = y
    anahtar(S, oto_anahtar(seed, sabit))
