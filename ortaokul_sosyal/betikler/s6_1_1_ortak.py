import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.6.1.1"; OC = "SB.6.1.1 Dâhil olduğu grupların ve bu gruplardaki rollerinin zaman içerisinde değişebileceğine ilişkin çıkarım yapabilme"
BAS = "Sosyal Bilgiler 6 · SB.6.1.1 Zaman İçinde Değişen Gruplar ve Roller · "
def vv(kod, **kw): return vg("SB.6.1.1_" + kod, **kw)
# Bileşenler: a varsayım · b listeleme · c karşılaştırma · ç gelecek önermesi · d değerlendirme
# V01 bant 0-3: çocukluk (oyuncak), öğrencilik (çanta), yetişkinlik (kitap), yaşlılık (satranç)
# V02 bant 0-1: Ali sırada öğrenci → Ali rozetli sınıf başkanı (Emre yanında) · V03 bant 0-1: antrenör+Defne+Emre → Defne kol bantlı kaptan + küçük yeni oyuncu
# V04 bant 0-2 sütun başlıkları; satırlar aile, okul, futbol, hastane (Zeynep) ✓: aile ✓✓✓, okul ✓✓–, futbol –✓–, hastane ––✓
# V05 bant: 0 kitaplar (sol üst), 1 hastane (sağ üst), 2 yardım kolisi (sol alt), 3 ev (sağ alt); merkezde Can; kesik çizgiler
# V06 isaret 0-5: doktor, bilim insanı, öğretmen, çiftçi, itfaiyeci, esnaf · V07 sütunlar çocuk 2, öğrenci 4, yetişkin 6, yaşlı 5; bant 0 = 4 çizgisi etiketi, 1 başlık
# V08 isaret 0-3: çift, +çocuk, +2. çocuk, +dede · V09 bant 0-2 balonlar: dede, baba, Ali · V10 bant 0-3: çanta, kitaplar, önlük, satranç
# V11 bant 0 Zeynep (rozet), 1 Emre (rozet), 2 Can, 3 Elif, 4 öğretmen; ortada oy sandığı · V12 isaret+bant 0 ev (anne), 1 sınıf, 2 futbol, 3 kamp (izci)
EVRE = {0: "Çocukluk", 1: "Okul çağı", 2: "Yetişkinlik", 3: "Yaşlılık"}
N6 = {i: str(i + 1) for i in range(6)}; N4 = {i: str(i + 1) for i in range(4)}
