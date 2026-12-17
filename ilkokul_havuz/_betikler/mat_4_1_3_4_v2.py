# M.4.1.3.4 Toplama ve çıkarma işlemini gerektiren problemleri çözer · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
KB = "Pembe tokalı Ece'nin kumbarasında 1250 ₺ var; yanındaki kartta harçlık +875 ₺ yazıyor. Bisikletin etiketinde 1640 ₺ yazıyor. Kalan para kutusu boş."
GR = "Sütun grafiği üç çocuğun kumbarasındaki parayı gösteriyor: Ece (pembe) 1250 ₺, Kerem (mavi) 980 ₺, Ayşe (yeşil) 1420 ₺. Dikey eksen 0'dan 1500'e 250'şer artıyor."
OT = "Otobüsün üstündeki kartta 38 yolcu yazıyor. Duraktaki kartlarda −12 ve +17 yazıyor. Sonuç kutusu boş."
CF = "Çiftlik tablosunda koyun simgesinin yanında 1245, tavuk simgesinin yanında boş kutu var. Alt satırda koyun + tavuk = 3620 yazıyor."
SR = "Şerit modelinde bütün 4500. Parçalardan biri 2750, diğeri boş kutu."
KS = "Mavi şerit Kerem'in 3280 adımını gösteriyor. Ayşe'nin şeridi daha uzun; kesikli fazlalık kısmında 1450 yazıyor. Ayşe'nin toplam kutusu boş."
FS = "Fişte süt 45 ₺, ekmek 15 ₺, konserve 78 ₺ yazıyor. Yanında 200 ₺'lik banknot var; para üstü kutusu boş."
YS = "Mavi tişörtlü Yusuf tahtaya \"2400 − 650 + 300 = 1450\" yazmış."
YL = "Kırmızı, mavi ve yeşil üç şehir noktası var. Kırmızıdan maviye yol 485 km, maviden yeşile yol boş kutu. Altta tüm yol 1120 km diye gösterilmiş."
MZ = "Müze kartlarında 1. gün 2465 ziyaretçi yazıyor. 2. gün kartında \"+380 (1. günden fazla)\" yazıyor. İki günün toplam kutusu boş."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 iki adım toplama-çıkarma (9)
S('K1 · iki adım', 'kolay', 'görsel', q(KB, "Ece harçlığı da kumbaraya koyduktan sonra bisikleti alırsa kaç lirası kalır?"),
  '485', [('2125', 'Bisiklet de çıkarılır.'), ('390', '2125 − 1640 = 485.'), ('1265', 'Harçlık eklenir.')], '1250 + 875 = 2125; 2125 − 1640 = 485.', gorsel='V01'),
S('K1 · iki adım', 'kolay', 'görsel', q(OT, "Duraktan sonra otobüste kaç yolcu vardır?"),
  '43', [('33', '38 − 12 + 17 = 43.'), ('67', '12 yolcu indi.'), ('26', '17 yolcu bindi.')], '38 − 12 = 26; 26 + 17 = 43.', gorsel='V03'),
S('K1 · iki adım', 'kolay', 'görsel', q(FS, "Para üstü kaç lira olmalıdır?"),
  '62', [('138', 'Bu alışveriş toplamı.'), ('72', '200 − 138 = 62.'), ('52', '200 − 138 = 62.')], '45 + 15 + 78 = 138; 200 − 138 = 62.', gorsel='V07'),
S('K1 · iki adım', 'orta', 'görsel', q(MZ, "İki günde toplam kaç kişi müzeyi ziyaret etmiştir?"),
  '5310', [('2845', 'Bu 2. gün.'), ('4930', '2. gün 2845.'), ('5210', '2465 + 2845 = 5310.')], '2465 + 380 = 2845; 2465 + 2845 = 5310.', gorsel='V10'),
S('K1 · iki adım', 'orta', 'metin', "<b>Bir kütüphanede 2350 kitap vardı. 480 kitap ödünç verildi, 215 kitap geri getirildi. Kütüphanede kaç kitap var?</b>",
  '2085', [('2615', 'Ödünç verilenler çıkarılır.'), ('1870', 'Geri getirilenler eklenir.'), ('2145', '1870 + 215 = 2085.')], '2350 − 480 + 215.'),
S('K1 · iki adım', 'orta', 'metin', "<b>Ali'nin 1200 ₺'si var. 345 ₺'lik ayakkabı ve 280 ₺'lik çanta aldı. Kaç lirası kaldı?</b>",
  '575', [('625', '345 + 280 = 625 harcandı.'), ('855', 'Çanta da çıkarılır.'), ('675', '1200 − 625 = 575.')], '1200 − 625.'),
S('K1 · iki adım', 'zor', 'metin', "<b>Bir depoda 5000 kg un vardı. Pazartesi 1850 kg satıldı, salı 1200 kg un geldi, çarşamba 2340 kg satıldı. Depoda kaç kg un kaldı?</b>",
  '2010', [('1990', '5000 − 1850 + 1200 − 2340 = 2010.'), ('4390', 'Çarşamba satışı da çıkarılır.'), ('2110', '4350 − 2340 = 2010.')], '3150 + 1200 = 4350; 4350 − 2340 = 2010.'),
S('K1 · iki adım', 'zor', 'görsel', q(KB, "Ece bisiklet yerine 1980 ₺'lik bir tablet alsaydı kaç lirası kalırdı?"),
  '145', [('485', 'Bisiklet değil tablet alındı.'), ('730', 'Harçlık da eklenir.'), ('245', '2125 − 1980 = 145.')], '2125 − 1980.', gorsel='V01'),
S('K1 · iki adım', 'orta', 'görsel', q(OT, "Bir sonraki durakta 9 yolcu inerse otobüste kaç yolcu kalır?"),
  '34', [('43', 'Bu önceki durak sonrası.'), ('52', 'Yolcular indi.'), ('29', '43 − 9 = 34.')], '43 − 9 = 34.', gorsel='V03'),
# K2 grafik (6)
S('K2 · grafik', 'kolay', 'görsel', q(GR, "Ayşe'nin parası Kerem'in parasından kaç lira fazladır?"),
  '440', [('540', '1420 − 980 = 440.'), ('2400', 'Fark sorulmuş.'), ('340', '1420 − 980 = 440.')], '1420 − 980.', gorsel='V02'),
S('K2 · grafik', 'orta', 'görsel', q(GR, "Üç çocuğun toplam parası kaç liradır?"),
  '3650', [('3550', '1250 + 980 + 1420 = 3650.'), ('2670', 'Ayşe de eklenir.'), ('3750', '2230 + 1420 = 3650.')], '1250 + 980 + 1420.', gorsel='V02'),
S('K2 · grafik', 'orta', 'görsel', q(GR, "Kerem'in parasının Ece'ninki kadar olması için kaç lira daha gerekir?"),
  '270', [('170', '1250 − 980 = 270.'), ('370', '1250 − 980 = 270.'), ('440', 'Bu Ayşe ile fark.')], '1250 − 980.', gorsel='V02'),
S('K2 · grafik', 'zor', 'görsel', q(GR, "Ece, Ayşe'ye 300 ₺ verirse Ayşe'nin parası Ece'nin parasından kaç fazla olur?"),
  '770', [('170', 'Ece 950, Ayşe 1720.'), ('470', '1720 − 950 = 770.'), ('1720', 'Fark sorulmuş.')], 'Ece 950, Ayşe 1720; 1720 − 950 = 770.', gorsel='V02'),
S('K2 · grafik', 'zor', 'metin', "<b>Bir sınıfın kermesinde pazartesi 1340 ₺, salı pazartesiden 260 ₺ az, çarşamba salıdan 410 ₺ fazla toplandı. Üç günde kaç lira toplandı?</b>",
  '3910', [('3490', 'Çarşamba 1490.'), ('3830', '1340 + 1080 + 1490 = 3910.'), ('4430', 'Salı 260 az.')], 'Salı 1080, çarşamba 1490.'),
S('K2 · grafik', 'kolay', 'metin', "<b>Bir manav sabah 450 kg, öğleden sonra 380 kg elma sattı. Manav sabah, öğleden sonra sattığından kaç kg fazla satmıştır?</b>",
  '70', [('830', 'Fark sorulmuş.'), ('170', '450 − 380 = 70.'), ('130', '450 − 380 = 70.')], '450 − 380.'),
# K4 eksik parça (6)
S('K4 · eksik parça', 'kolay', 'görsel', q(CF, "Çiftlikte kaç tavuk vardır?"),
  '2375', [('4865', 'Toplam 3620.'), ('2475', '3620 − 1245 = 2375.'), ('2385', '3620 − 1245 = 2375.')], '3620 − 1245.', gorsel='V04'),
S('K4 · eksik parça', 'kolay', 'görsel', q(SR, "Boş kutuya hangi sayı yazılmalıdır?"),
  '1750', [('7250', 'Bütünden parça çıkarılır.'), ('2250', '4500 − 2750 = 1750.'), ('1850', '4500 − 2750 = 1750.')], '4500 − 2750.', gorsel='V05'),
S('K4 · eksik parça', 'orta', 'görsel', q(YL, "Maviden yeşile kaç km yol vardır?"),
  '635', [('1605', 'Tüm yol 1120.'), ('735', '1120 − 485 = 635.'), ('535', '1120 − 485 = 635.')], '1120 − 485.', gorsel='V09'),
S('K4 · eksik parça', 'zor', 'görsel', q(CF, "Tavuk sayısı koyun sayısından kaç fazladır?"),
  '1130', [('2375', 'Bu tavuk sayısı.'), ('1230', '2375 − 1245 = 1130.'), ('1030', '2375 − 1245 = 1130.')], 'Tavuk 2375; 2375 − 1245.', gorsel='V04'),
S('K4 · eksik parça', 'zor', 'görsel', q(YL, "Bir otobüs kırmızı şehirden yeşile gidip maviye geri dönüyor. Toplam kaç km yol yapar?"),
  '1755', [('1120', 'Dönüş de eklenir.'), ('1605', 'Dönüş yeşilden maviye: 635.'), ('2240', 'Dönüş tüm yol değil.')], '1120 + 635 = 1755.', gorsel='V09'),
S('K4 · eksik parça', 'orta', 'metin', "<b>İki sayının toplamı 2600'dür. Sayılardan biri 1785'tir. Diğer sayı kaçtır?</b>",
  '815', [('915', '2600 − 1785 = 815.'), ('4385', 'Toplamdan çıkarılır.'), ('825', '2600 − 1785 = 815.')], '2600 − 1785.'),
# K5 karşılaştırma şeridi (5)
S('K5 · şerit', 'kolay', 'görsel', q(KS, "Ayşe toplam kaç adım atmıştır?"),
  '4730', [('1830', 'Ayşe daha çok attı.'), ('4630', '3280 + 1450 = 4730.'), ('3280', 'Bu Kerem.')], '3280 + 1450.', gorsel='V06'),
S('K5 · şerit', 'orta', 'görsel', q(KS, "İkisi toplam kaç adım atmıştır?"),
  '8010', [('4730', 'Bu yalnız Ayşe.'), ('6560', 'Ayşe 4730.'), ('7910', '3280 + 4730 = 8010.')], '3280 + 4730.', gorsel='V06'),
S('K5 · şerit', 'zor', 'görsel', q(KS, "Kerem 900 adım daha atarsa Ayşe ile arasındaki fark kaç adım olur?"),
  '550', [('1450', 'Kerem 4180 olur.'), ('2350', 'Fark azalır.'), ('650', '4730 − 4180 = 550.')], '1450 − 900 = 550.', gorsel='V06'),
S('K5 · şerit', 'orta', 'metin', "<b>Ece 2450 m, Can Ece'den 680 m az koştu. İkisi toplam kaç m koştu?</b>",
  '4220', [('1770', 'Bu Can.'), ('5580', 'Can 680 az.'), ('3130', 'İkisi toplanır.')], 'Can 1770; 2450 + 1770 = 4220.'),
S('K5 · şerit', 'zor', 'metin', "<b>Bir kitap 1260 sayfa. Kerem ilk gün 385, ikinci gün ilk günden 120 fazla sayfa okudu. Kaç sayfa kaldı?</b>",
  '370', [('490', 'İkinci gün 505.'), ('875', 'Bu okunan.'), ('750', '1260 − 890 = 370.')], '385 + 505 = 890; 1260 − 890 = 370.'),
# K6 hata (5)
S('K6 · hata', 'kolay', 'görsel', q(YS, "Yusuf'un hatası nedir?"),
  'Önce toplamayı yapmış; soldan sağa sırayla işlem yapmalıydı.', [('Hata yoktur.', 'Doğru sonuç 2050.'), ('Çıkarmayı yanlış yapmış.', '2400 − 950 = 1450 doğru hesap.'), ('300\'ü çıkarmalıydı.', '+300 eklenir.')], '2400 − 650 = 1750; 1750 + 300 = 2050.', gorsel='V08'),
S('K6 · hata', 'orta', 'görsel', q(YS, "Doğru sonuç kaçtır?"),
  '2050', [('1450', 'Yusuf\'un sonucu.'), ('1750', '300 de eklenir.'), ('3350', '650 çıkarılır.')], '2400 − 650 + 300.', gorsel='V08'),
S('K6 · hata', 'zor', 'görsel', q(YS, "Yusuf'un sonucu doğru sonuçtan kaç eksiktir?"),
  '600', [('300', '2050 − 1450 = 600.'), ('650', '2050 − 1450 = 600.'), ('500', '2050 − 1450 = 600.')], '2050 − 1450.', gorsel='V08'),
S('K6 · hata', 'orta', 'metin', "<b>Elif \"Bir otobüste 40 yolcu vardı; 15 indi, 8 bindi\" problemini 40 + 15 − 8 = 47 diye çözdü. Elif'in hatası nedir?</b>",
  'İnenleri ekleyip binenleri çıkarmış; doğrusu 40 − 15 + 8 = 33.', [('Hata yoktur.', 'İnenler çıkarılır.'), ('Hepsini toplamalıydı: 63.', 'İnenler çıkarılır.'), ('Hepsini çıkarmalıydı: 17.', 'Binenler eklenir.')], '33.'),
S('K6 · hata', 'zor', 'görsel', q(FS, "Kasiyer para üstünü 72 ₺ verdi. Kasiyer hangi hatayı yapmış olabilir?"),
  'Toplamı 128 ₺ hesaplamış.', [('Toplamı 138 ₺ hesaplamış.', 'O zaman 62 verirdi.'), ('Ekmeği toplama katmamış.', 'O zaman 77 verirdi.'), ('Hata yapmamış.', 'Doğrusu 62.')], '200 − 72 = 128.', gorsel='V07'),
# K7 problem kurma (4)
S('K7 · problem kurma', 'kolay', 'görsel', q(SR, "Hangi problem bu şerit modeline uyar?"),
  'Bir okulda 4500 öğrenci var; 2750\'si kız. Kaç erkek öğrenci var?', [('Bir okulda 4500 kız, 2750 erkek var. Kaç öğrenci var?', 'Bütün 4500.'), ('2750 ve 4500\'ün toplamı kaçtır?', 'Bütün 4500.'), ('Bir okulda 2750 öğrenci var; 4500 öğrenci geldi.', 'Bütün 4500.')], 'Bütünden parça çıkarılır.', gorsel='V05'),
S('K7 · problem kurma', 'orta', 'görsel', q(MZ, "2. günün ziyaretçi sayısını bulmak için hangi işlem yapılır?"),
  '2465 + 380', [('2465 − 380', '2. gün fazla.'), ('380 + 380', '1. gün 2465.'), ('2465 + 2465', 'Fazla 380.')], '2845.', gorsel='V10'),
S('K7 · problem kurma', 'zor', 'metin', "<b>Hangi problemin çözümü 1500 − 650 + 200 işlemidir?</b>",
  'Ece\'nin 1500 ₺\'si vardı; 650 ₺ harcadı, 200 ₺ harçlık aldı. Kaç lirası oldu?', [('Ece\'nin 1500 ₺\'si vardı; 650 ₺ ve 200 ₺ harcadı.', 'Bu 1500 − 650 − 200.'), ('Ece 1500 ₺, 650 ₺ ve 200 ₺ biriktirdi.', 'Bu toplama.'), ('Ece\'nin 650 ₺\'si vardı; 1500 ₺ harçlık aldı, 200 ₺ harcadı.', 'Bu 650 + 1500 − 200.')], '−650, +200.'),
S('K7 · problem kurma', 'kolay', 'metin', "<b>\"Bir sınıfta 28 öğrenci vardı. 3 öğrenci ayrıldı, 5 öğrenci geldi.\" Sınıftaki öğrenci sayısı için hangi işlem yapılır?</b>",
  '28 − 3 + 5', [('28 + 3 − 5', 'Ayrılanlar çıkarılır.'), ('28 + 3 + 5', 'Ayrılanlar çıkarılır.'), ('28 − 3 − 5', 'Gelenler eklenir.')], '30.'),
# K8 tahmin-kontrol (4)
S('K8 · kontrol', 'orta', 'görsel', q(KB, "Sayılar en yakın yüzlüklere yuvarlanarak işlem yapılırsa Ece için kalan para kaç lira bulunur?"),
  '600', [('500', '1300 + 900 − 1600 = 600.'), ('485', 'Bu gerçek sonuç.'), ('700', '1300 + 900 − 1600 = 600.')], '1250 ≈ 1300, 875 ≈ 900, 1640 ≈ 1600.', gorsel='V01'),
S('K8 · kontrol', 'kolay', 'görsel', q(CF, "Tavuk sayısı bulunduktan sonra hangi işlemle kontrol edilir?"),
  '1245 + 2375 = 3620', [('3620 + 1245 = 4865', 'Bütün ile parça toplanmaz.'), ('2375 − 1245 = 1130', 'Bu fark.'), ('3620 − 2375 = 1245 + 1', 'Kontrol tam olmalı.')], 'Parçalar toplanınca bütün.', gorsel='V04'),
S('K8 · kontrol', 'zor', 'görsel', q(YL, "Can maviden yeşile olan yolu 735 km buldu. Hangi kontrol Can'ın yanıldığını gösterir?"),
  '485 + 735 = 1220; bu tüm yoldan fazladır.', [('735 − 485 = 250 olduğu için', 'Bu bir kontrol değildir.'), ('1120 + 485 = 1605 olduğu için', 'Bütüne parça eklenmez.'), ('735 + 1120 = 1855 olduğu için', 'Bütüne parça eklenmez.')], 'Parçaların toplamı bütüne eşit olmalı.', gorsel='V09'),
# K9 bağlam (4)
S('K9 · bağlam', 'kolay', 'görsel', q(MZ, "2. gün kaç kişi müzeyi ziyaret etmiştir?"),
  '2845', [('2085', '2. gün daha fazla.'), ('2745', '2465 + 380 = 2845.'), ('5310', 'Bu iki günün toplamı.')], '2465 + 380.', gorsel='V10'),
S('K9 · bağlam', 'zor', 'görsel', q(MZ, "3. gün ziyaretçi sayısı 2. günden 560 az olursa üç günde kaç kişi gelmiş olur?"),
  '7595', [('7035', '3. gün 2285.'), ('5310', '3. gün de eklenir.'), ('8155', '3. gün 560 az.')], '5310 + 2285 = 7595.', gorsel='V10'),
S('K9 · bağlam', 'kolay', 'görsel', q(FS, "Alışverişin toplamı kaç liradır?"),
  '138', [('128', '45 + 15 + 78 = 138.'), ('62', 'Bu para üstü.'), ('148', '45 + 15 + 78 = 138.')], '45 + 15 + 78.', gorsel='V07'),
S('K9 · bağlam', 'orta', 'görsel', q(SR, "Bilinen parça 500 artırılırsa bütünün yine 4500 olması için diğer parça kaç olmalıdır?"),
  '1250', [('2250', 'Diğer parça 500 azalır.'), ('1750', 'Bu eski değer.'), ('3250', 'Bilinen parça 3250 olur.')], '4500 − 3250 = 1250.', gorsel='V05'),
# K10 adım adım (3)
S('K10 · adım adım', 'orta', 'görsel', q(OT, "Duraktan sonra otobüste kaç yolcu olduğunu bulmak için hangi işlem yapılır?"),
  '38 − 12 + 17', [('38 + 12 − 17', 'İnen 12 çıkarılır.'), ('38 + 12 + 17', 'İnen yolcu çıkarılır.'), ('38 − 12 − 17', 'Binen 17 eklenir.')], '43.', gorsel='V03'),
S('K10 · adım adım', 'zor', 'metin', "<b>Bir apartmanda 96 kişi yaşıyor. 1. ay 14 kişi taşındı, 2. ay 23 kişi geldi, 3. ay 9 kişi taşındı. Apartmanda kaç kişi yaşıyor?</b>",
  '96', [('124', 'Taşınanlar çıkarılır.'), ('86', '96 − 14 + 23 − 9 = 96.'), ('106', '96 − 14 + 23 − 9 = 96.')], '82, 105, 96.'),
S('K10 · adım adım', 'kolay', 'metin', "<b>Bir sepette 60 elma vardı. 25 elma yendi, 30 elma eklendi. Sepette kaç elma var?</b>",
  '65', [('55', '35 + 30 = 65.'), ('115', 'Yenenler çıkarılır.'), ('5', 'Eklenenler eklenir.')], '60 − 25 + 30.'),
# K3 olumsuz (4)
S('K3 · olumsuz', 'orta', 'görsel', q(FS, "Fişle ilgili hangisi <u>yanlıştır</u>?"),
  'En pahalı ürün süttür.', [('En ucuz ürün ekmektir.', 'Doğru.'), ('Alışverişin toplamı 138 ₺\'dir.', 'Doğru.'), ('Konserve 78 ₺\'dir.', 'Doğru.')], 'En pahalı konserve.', gorsel='V07'),
S('K10 · adım adım', 'zor', 'metin', "<b>Bir kumbarada bir miktar para vardı. 450 ₺ harcandı, sonra 275 ₺ eklendi ve kumbarada 1000 ₺ oldu. Başta kumbarada kaç lira vardı?</b>",
  '1175', [('825', 'Geriye doğru: 1000 − 275 + 450.'), ('1725', '1000 − 275 + 450 = 1175.'), ('1275', '725 + 450 = 1175.')], '1000 − 275 = 725; 725 + 450 = 1175.'),
S('K3 · olumsuz', 'zor', 'görsel', q(CF, "Hangisi çiftlikle ilgili <u>yanlıştır</u>?"),
  'Koyunlar tavuklardan fazladır.', [('Tavuk sayısı 2375\'tir.', 'Doğru.'), ('Hayvanların toplamı 3620\'dir.', 'Doğru.'), ('Tavuklar koyunlardan 1130 fazladır.', 'Doğru.')], '1245 &lt; 2375.', gorsel='V04'),
S('K3 · olumsuz', 'orta', 'metin', "<b>Hangi problem toplama ve çıkarma birlikte <u>gerektirmez</u>?</b>",
  'Ali\'nin 350 bilyesi var, 120 tane daha aldı. Kaç bilyesi oldu?', [('Ali\'nin 350 bilyesi vardı; 120\'sini verdi, 80 aldı.', 'İkisi de gerekir.'), ('Bir otobüste 40 kişi vardı; 12 indi, 9 bindi.', 'İkisi de gerekir.'), ('Kumbarada 500 ₺ vardı; 200 ₺ eklendi, 350 ₺ harcandı.', 'İkisi de gerekir.')], 'Yalnız toplama.'),
S('K3 · olumsuz', 'kolay', 'görsel', q(KS, "Hangisi <u>yanlıştır</u>?"),
  'Kerem, Ayşe\'den çok adım atmıştır.', [('Ayşe 4730 adım atmıştır.', 'Doğru.'), ('Ayşe, Kerem\'den 1450 adım fazla atmıştır.', 'Doğru.'), ('Kerem 3280 adım atmıştır.', 'Doğru.')], 'Ayşe fazla.', gorsel='V06'),
]
O_ = [
O('kumbara', 'kolay', KB, [("Harçlıktan sonra kumbarada kaç lira olur?", 2, '2125', 'Doğru 2 p.'), ("Bisikletten sonra kaç lira kalır?", 2, '485', 'Doğru 2 p.')], gorsel='V01'),
O('grafik', 'kolay', GR, [("Üç çocuğun toplam parası nedir?", 2, '3650', 'Doğru 2 p.'), ("En çok ve en az parası olan arasındaki fark nedir?", 2, '440', 'Doğru 2 p.')], gorsel='V02'),
O('otobüs', 'kolay', OT, [("Duraktan sonra kaç yolcu var?", 2, '43', 'Doğru 2 p.'), ("İşlemi yaz.", 2, '38 − 12 + 17', 'Doğru 2 p.')], gorsel='V03'),
O('çiftlik', 'kolay', CF, [("Tavuk sayısını bul.", 2, '2375', 'Doğru 2 p.'), ("Toplama ile kontrol et.", 2, '1245 + 2375 = 3620', 'Doğru 2 p.')], gorsel='V04'),
O('fiş', 'kolay', FS, [("Toplamı bul.", 2, '138', 'Doğru 2 p.'), ("Para üstünü bul.", 2, '62', 'Doğru 2 p.')], gorsel='V07'),
O('şerit', 'orta', SR, [("Boş parçayı bul.", 2, '1750', 'Doğru 2 p.'), ("Modele uygun bir problem yaz.", 2, 'Bütünden parçanın çıkarıldığı problem', 'Uygun 2 p.')], gorsel='V05'),
O('adımlar', 'orta', KS, [("Ayşe kaç adım attı?", 2, '4730', 'Doğru 2 p.'), ("İkisi toplam kaç adım attı?", 2, '8010', 'Doğru 2 p.')], gorsel='V06'),
O('hata', 'orta', YS, [("Yusuf'un hatasını açıkla.", 2, 'Soldan sağa yapmadı; önce topladı.', 'Uygun 2 p.'), ("Doğru sonucu yaz.", 2, '2050', 'Doğru 2 p.')], gorsel='V08'),
O('yol', 'orta', YL, [("Maviden yeşile kaç km?", 2, '635', 'Doğru 2 p.'), ("Kontrol et.", 2, '485 + 635 = 1120', 'Doğru 2 p.')], gorsel='V09'),
O('müze', 'orta', MZ, [("2. gün kaç ziyaretçi?", 2, '2845', 'Doğru 2 p.'), ("İki günün toplamı?", 2, '5310', 'Doğru 2 p.')], gorsel='V10'),
O('üç adım', 'zor', "Bir kırtasiyede 2500 defter vardı. Pazartesi 875 satıldı, salı 600 defter geldi, çarşamba 1140 satıldı.", [("Çarşamba akşamı kaç defter kaldı?", 2, '1085', 'Doğru 2 p.'), ("İşlemleri sırasıyla yaz.", 2, '2500 − 875 = 1625; + 600 = 2225; − 1140 = 1085', 'Uygun 2 p.')]),
O('karşılaştır', 'zor', "Ece 1450 ₺, Can Ece'den 380 ₺ az, Deniz Can'dan 520 ₺ fazla biriktirdi.", [("Can ve Deniz kaç lira biriktirdi?", 2, '1070 ve 1590', 'Her doğru 1 p.'), ("Üçünün toplamı kaç lira?", 2, '4110', 'Doğru 2 p.')]),
O('problem kur', 'zor', "İşlem: 3000 − 1250 + 480", [("Bu işleme uygun bir problem yaz.", 2, 'Uygun problem', 'Uygun 2 p.'), ("Problemini çöz.", 2, '2230', 'Doğru 2 p.')]),
O('hata', 'zor', "Ali 'Bir depoda 4000 kg vardı; 1500 kg geldi, 2300 kg gitti' problemini 4000 − 1500 − 2300 = 200 diye çözdü.", [("Ali'nin hatasını açıkla.", 2, 'Gelen 1500 eklenmeli.', 'Uygun 2 p.'), ("Doğru sonucu bul.", 2, '3200', 'Doğru 2 p.')]),
O('tahmin', 'zor', "Bir okul 3 günde 1980, 2025 ve 1495 fidan dikti. Hedef 6000 fidan.", [("Toplamı tahmin et.", 2, '2000 + 2000 + 1500 = 5500', 'Uygun 2 p.'), ("Hedefe ulaşmak için kaç fidan daha gerekir?", 2, '500 (gerçek toplam 5500)', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.3.4', cikti='Doğal sayılarla toplama ve çıkarma işlemini gerektiren problemleri çözer.',
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Çıkarma işlemi', T=T, O_=O_, seed=41134,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_='Toplama-çıkarma problemleri; iki-üç adım, grafik, şerit modeli, eksik parça, problem kurma, kontrol, hata analizi. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.3.4).')
