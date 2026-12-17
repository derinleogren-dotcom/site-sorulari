# M.4.1.1.3 4, 5 ve 6 basamaklı doğal sayıların bölük/basamak, basamak değeri, çözümleme · 4. sınıf · 50 test + 15 OYSS
# Görseller: gorseller/matematik_ilk/4/M.4.1.1.3 (GORSEL_PLANI.md)
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
TAB = "Bölük-basamak tablosuna 730 529 sayısının rakamları yazılmış. Tablonun üst satırı bölükleri, orta satırı basamakları gösteriyor; başlıklar boş bırakılmış."
CZ = "Kartta 425 306 sayısı yazıyor. Altında bu sayının çözümlenmesi var; iki kutu boş."
VUR = "Kartta 586 342 sayısı yazıyor; 8 rakamı kırmızı daire içine alınmış."
BLK = "Turuncu küpler binlik, yeşil kareler yüzlük, mavi çubuklar onluk, sarı küçük küpler birlik bloklardır."
ABK = "Abaküsün çubukları soldan sağa on binler, binler, yüzler, onlar ve birler basamağını gösteriyor. Çubuklardaki boncuklar soldan sağa 6, 0, 3, 8, 1 tanedir."
EKS = "Kartlarda bir sayının çözümlenmesi yazılmış; bir kutu boş."
AYN = "Kartta 777 777 sayısı yazıyor. Oklar yüz binler, binler ve birler basamağındaki 7 rakamlarını boş kutulara bağlıyor."
KRM = "Mavi tişörtlü Kerem tahtaya 305 040 sayısının çözümlenmesini yazmış."
BLU = "245806 sayısının rakamları aralıksız yazılmış. Mavi parantez soldaki üç rakamın, turuncu parantez sağdaki üç rakamın altında."
PUL = "Masada üzerinde 100 000, 10 000 ve 1000 yazan değer pulları var."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 basamak değeri (8)
S('K1 · basamak değeri', 'kolay', 'görsel', q(VUR, "Daire içindeki rakamın basamak değeri kaçtır?"),
  '80 000', [('8000', '8 on binler basamağında.'), ('800 000', '8 yüz binler basamağında değil.'), ('8', 'Basamak değeri sorulmuş, rakam değeri değil.')], '8 on binler basamağında: 80 000.', gorsel='V03'),
S('K1 · basamak değeri', 'kolay', 'görsel', q(TAB, "Tablodaki 3 rakamının basamak değeri kaçtır?"),
  '30 000', [('3000', '3 soldan ikinci basamakta: on binler.'), ('300 000', 'Yüz binler basamağında 7 var.'), ('300', 'Yüzler basamağında 5 var.')], '730 529 → 3 on binler basamağında.', gorsel='V01'),
S('K1 · basamak değeri', 'orta', 'görsel', q(AYN, "Kutulara soldan sağa hangi sayılar yazılmalıdır?"),
  '700 000, 7000, 7', [('7, 7, 7', 'Aynı rakam farklı basamakta farklı değer alır.'), ('700 000, 70 000, 7', 'Ortadaki ok binler basamağını gösteriyor.'), ('7000, 700, 7', 'En soldaki 7 yüz binler basamağında.')], 'Yüz binler: 700 000; binler: 7000; birler: 7.', gorsel='V07'),
S('K1 · basamak değeri', 'zor', 'görsel', q(AYN, "Soldaki kutuya yazılacak sayı, sağdaki kutuya yazılacak sayının kaç katıdır?"),
  '100 000', [('1000', '700 000 ÷ 7 = 100 000.'), ('6', 'Basamak sayısı değil, değerler karşılaştırılıyor.'), ('10 000', '700 000 ÷ 7 = 100 000.')], '700 000 ÷ 7 = 100 000.', gorsel='V07'),
S('K1 · basamak değeri', 'orta', 'görsel', q(ABK, "Mor boncuklu çubuğun gösterdiği basamak değeri kaçtır?"),
  '300', [('3', 'Mor çubuk yüzler basamağı.'), ('3000', 'Binler çubuğunda boncuk yok.'), ('30', 'Onlar çubuğunda 8 boncuk var.')], 'Yüzler çubuğunda 3 boncuk: 300.', gorsel='V05'),
S('K1 · basamak değeri', 'kolay', 'metin', "<b>64 218 sayısında 4 rakamının basamak değeri kaçtır?</b>",
  '4000', [('400', '4 binler basamağında.'), ('40 000', 'On binler basamağında 6 var.'), ('4', 'Basamak değeri sorulmuş.')], '64 218: 4 binler basamağında.'),
S('K1 · basamak değeri', 'zor', 'metin', "<b>509 090 sayısındaki iki 9 rakamının basamak değerleri toplamı kaçtır?</b>",
  '9090', [('18', 'Rakam değerleri değil, basamak değerleri toplanır.'), ('9900', 'Binler 9000, onlar 90.'), ('90 090', 'On binler basamağında 0 var.')], '9000 + 90 = 9090.'),
S('K1 · basamak değeri', 'orta', 'görsel', q(TAB, "Tablodaki 9 ile 7 rakamlarının basamak değerleri farkı kaçtır?"),
  '699 991', [('2', 'Basamak değerleri çıkarılır: 700 000 − 9.'), ('699 999', '700 000 − 9 = 699 991.'), ('70 009', '700 000 − 9 = 699 991.')], '700 000 − 9 = 699 991.', gorsel='V01'),
# K2 bölük-basamak (6)
S('K2 · bölük', 'kolay', 'görsel', q(BLU, "Mavi parantezin altındaki rakamlar hangi bölüğü oluşturur?"),
  'binler bölüğü', [('birler bölüğü', 'Birler bölüğü sağdaki üç rakam.'), ('milyonlar bölüğü', 'Sayı 6 basamaklı; milyonlar yok.'), ('yüzler bölüğü', 'Yüzler bir basamaktır, bölük değil.')], 'Sağdan üçer ayrılır: 245 binler bölüğü.', gorsel='V09'),
S('K2 · bölük', 'orta', 'görsel', q(BLU, "Sayı bölüklerine ayrılarak nasıl okunur?"),
  'iki yüz kırk beş bin sekiz yüz altı', [('iki yüz kırk beş sekiz yüz altı', '"Bin" bölük adı okunmalı.'), ('yirmi dört bin beş yüz seksen altı', 'Bölükler sağdan üçer ayrılır.'), ('iki yüz kırk beş bin seksen altı', 'Birler bölüğü 806: sekiz yüz altı.')], '245 | 806.', gorsel='V09'),
S('K2 · bölük', 'kolay', 'görsel', q(TAB, "Tablonun turuncu üst başlığına hangi bölük adı yazılmalıdır?"),
  'birler bölüğü', [('binler bölüğü', 'Binler bölüğü soldaki mavi başlık.'), ('yüzler', 'Yüzler basamaktır, bölük değil.'), ('on binler bölüğü', 'Böyle bir bölük yoktur.')], 'Sağdaki üç basamak birler bölüğü: 529.', gorsel='V01'),
S('K2 · bölük', 'orta', 'metin', "<b>Binler bölüğünde hangi basamaklar bulunur?</b>",
  'binler, on binler, yüz binler', [('birler, onlar, yüzler', 'Bunlar birler bölüğü.'), ('yüzler, binler, on binler', 'Yüzler birler bölüğünde.'), ('binler, yüzler, onlar', 'Bölükler üçer basamaktır; yüzler binler bölüğünde değil.')], 'Binler bölüğü: binler, on binler, yüz binler.'),
S('K2 · bölük', 'zor', 'görsel', q(TAB, "Tablodaki 0 rakamı hangi bölüğün hangi basamağındadır?"),
  'binler bölüğü, binler basamağı', [('birler bölüğü, yüzler basamağı', 'Yüzler basamağında 5 var.'), ('binler bölüğü, on binler basamağı', 'On binler basamağında 3 var.'), ('birler bölüğü, binler basamağı', 'Binler basamağı binler bölüğündedir.')], '730 529: 0 binler basamağında.', gorsel='V01'),
S('K2 · bölük', 'zor', 'metin', "<b>Birler bölüğü 040, binler bölüğü 12 olan sayı hangisidir?</b>",
  '12 040', [('1240', 'Birler bölüğü üç basamaklıdır: 12 | 040.'), ('120 040', 'Binler bölüğü 12, 120 değil.'), ('12 400', 'Birler bölüğü 040.')], '12 | 040 = 12 040.'),
# K4 çözümleme (7)
S('K4 · çözümleme', 'kolay', 'görsel', q(CZ, "Birinci boş kutuya hangi sayı yazılmalıdır?"),
  '5000', [('500', '5 binler basamağında.'), ('50 000', 'On binlerde 2 var.'), ('5', '5 binler basamağında: 5000.')], '425 306: binlerde 5 → 5000.', gorsel='V02'),
S('K4 · çözümleme', 'kolay', 'görsel', q(CZ, "İkinci boş kutuya hangi sayı yazılmalıdır?"),
  '6', [('60', 'Onlar basamağında 0 var.'), ('600', '6 birler basamağında.'), ('0', 'Birlerde 6 var.')], 'Birler basamağı 6.', gorsel='V02'),
S('K4 · çözümleme', 'orta', 'görsel', q(BLK, "Bloklarla gösterilen sayının çözümlenmesi hangisidir?"),
  '2000 + 300 + 40 + 5', [('200 + 30 + 4 + 5', 'Turuncu küpler binliktir.'), ('2000 + 300 + 4 + 5', 'Her mavi çubuk 10 eder.'), ('2 + 3 + 4 + 5', 'Blokların değerleri farklıdır.')], '2 binlik, 3 yüzlük, 4 onluk, 5 birlik.', gorsel='V04'),
S('K4 · çözümleme', 'kolay', 'görsel', q(PUL, "Pulların gösterdiği sayı kaçtır?"),
  '234 000', [('9', 'Pul sayısı değil, değerleri toplanır.'), ('243 000', '10 000\'lik pul 3, 1000\'lik pul 4 tane.'), ('23 400', '100 000\'lik pul 2 tane: 200 000.')], '200 000 + 30 000 + 4000.', gorsel='V10'),
S('K4 · çözümleme', 'orta', 'metin', "<b>300 000 + 7000 + 20 + 8 toplamı hangi sayıdır?</b>",
  '307 028', [('370 028', 'On binlerde rakam yok: 0.'), ('307 208', '20 onlar basamağında.'), ('3728', '300 000 altı basamaklıdır.')], '3 0 7 0 2 8.'),
S('K4 · çözümleme', 'zor', 'metin', "<b>4 on binlik, 12 binlik ve 5 onluk kaç eder?</b>",
  '52 050', [('41 250', '12 binlik 12 000 eder.'), ('412 050', '4 on binlik 40 000 eder.'), ('52 500', '5 onluk 50 eder.')], '40 000 + 12 000 + 50 = 52 050.'),
S('K4 · çözümleme', 'zor', 'görsel', q(ABK, "Abaküste gösterilen sayıya 2 binlik eklenirse hangi sayı elde edilir?"),
  '62 381', [('60 581', 'Binlik eklenir, yüzlük değil.'), ('80 381', '2 binlik 2000 eder.'), ('60 383', 'Binlik eklenir, birlik değil.')], '60 381 + 2000 = 62 381.', gorsel='V05'),
# K5 eksik terim (5)
S('K5 · eksik terim', 'kolay', 'görsel', q(EKS, "Boş kutuya hangi sayı yazılmalıdır?"),
  '8000', [('800', '68 407: binlerde 8.'), ('80 000', 'On binlerde 6 var.'), ('8', '8 binler basamağında.')], '68 407 − 60 407 = 8000.', gorsel='V06'),
S('K5 · eksik terim', 'orta', 'görsel', q(EKS, "Boş kutuya 6000 yazılsaydı toplam hangi sayı olurdu?"),
  '66 407', [('68 407', 'Boş kutu değişti.'), ('60 467', '6000 binler basamağına yazılır.'), ('606 407', '60 000 + 6000 = 66 000.')], '60 000 + 6000 + 400 + 7.', gorsel='V06'),
S('K5 · eksik terim', 'orta', 'metin', "<b>91 053 = 90 000 + ■ + 50 + 3 eşitliğinde ■ yerine hangi sayı gelmelidir?</b>",
  '1000', [('100', '1 binler basamağında.'), ('10 000', 'On binlerde 9 var.'), ('1', '1 binler basamağında: 1000.')], '91 053 − 90 053 = 1000.'),
S('K5 · eksik terim', 'zor', 'metin', "<b>500 000 + ■ + 600 + 4 = 520 604 eşitliğinde ■ yerine hangi sayı gelmelidir?</b>",
  '20 000', [('2000', '2 on binler basamağında.'), ('200', 'Yüzlerde 6 var.'), ('20', '2 on binler basamağında.')], 'On binler basamağı 2.'),
S('K5 · eksik terim', 'zor', 'görsel', q(CZ, "Boş kutulara yazılacak sayıların toplamı kaçtır?"),
  '5006', [('11', 'Basamak değerleri toplanır: 5000 + 6.'), ('5060', 'İkinci kutu 6.'), ('5600', 'Yüzlerde 3, birlerde 6.')], '5000 + 6 = 5006.', gorsel='V02'),
# K6 model-temsil (6)
S('K6 · model', 'kolay', 'görsel', q(BLK, "Bloklarla gösterilen sayı kaçtır?"),
  '2345', [('14', 'Blok sayısı değil, değeri bulunur.'), ('5432', 'En büyük değerli bloklar binlik.'), ('2354', '4 onluk, 5 birlik.')], '2000 + 300 + 40 + 5.', gorsel='V04'),
S('K6 · model', 'kolay', 'görsel', q(ABK, "Abaküste gösterilen sayı kaçtır?"),
  '60 381', [('6381', 'Binler çubuğu boş: 0 yazılmalı.'), ('63 810', 'Çubuklar on binlerden birlere.'), ('18', 'Boncuk sayısı değil, sayı sorulmuş.')], '6 0 3 8 1.', gorsel='V05'),
S('K6 · model', 'orta', 'görsel', q(PUL, "Kaç tane 1000'lik pul daha konursa pullar 240 000'i gösterir?"),
  '6', [('16', '240 000 − 234 000 = 6000.'), ('60', '6000 = 6 tane 1000.'), ('1', '6000 eksik.')], '6000 ÷ 1000 = 6.', gorsel='V10'),
S('K6 · model', 'zor', 'görsel', q(BLK, "Bloklardan 1 yüzlük çıkarılıp 1 binlik eklenirse hangi sayı gösterilir?"),
  '3245', [('2445', 'Binlik eklenince binler artar.'), ('3345', 'Bir yüzlük de çıkarıldı.'), ('2245', 'Bir binlik eklendi.')], '2345 + 1000 − 100 = 3245.', gorsel='V04'),
S('K6 · model', 'orta', 'görsel', q(ABK, "Abaküsteki sayıyı 70 381 yapmak için ne yapılmalıdır?"),
  'on binler çubuğuna 1 boncuk eklenmeli', [('binler çubuğuna 1 boncuk eklenmeli', 'Bu 61 381 yapar.'), ('yüzler çubuğuna 1 boncuk eklenmeli', 'Bu 60 481 yapar.'), ('on binler çubuğundan 1 boncuk çıkarılmalı', 'Bu 50 381 yapar.')], '60 381 + 10 000 = 70 381.', gorsel='V05'),
S('K6 · model', 'zor', 'görsel', q(PUL, "Masadaki 100 000'lik pullardan biri kaldırılırsa pullar hangi sayıyı gösterir?"),
  '134 000', [('224 000', 'Kaldırılan 100 000\'lik.'), ('233 000', '1000\'lik pul kaldırılmadı.'), ('34 000', 'Bir 100 000\'lik kalır.')], '234 000 − 100 000.', gorsel='V10'),
# K7 karşılaştırma (5)
S('K7 · karşılaştırma', 'kolay', 'görsel', q(VUR, "Kartta en büyük basamak değerine sahip rakam hangisidir?"),
  '5', [('8', '8 on binlerde, 5 yüz binlerde.'), ('6', '6 binler basamağında.'), ('2', '2 birler basamağında.')], '5 → 500 000.', gorsel='V03'),
S('K7 · karşılaştırma', 'orta', 'görsel', q(VUR, "Daire içindeki rakamın basamak değeri, 2 rakamının basamak değerinin kaç katıdır?"),
  '40 000', [('4', 'Rakamlar değil, basamak değerleri bölünür.'), ('4000', '80 000 ÷ 2 = 40 000.'), ('400', '80 000 ÷ 2 = 40 000.')], '80 000 ÷ 2 = 40 000.', gorsel='V03'),
S('K7 · karşılaştırma', 'zor', 'görsel', q(VUR, "Daire içindeki rakam ile 4 rakamının yerleri değiştirilirse sayı nasıl değişir?"),
  '40 000 azalıp 40 artar; sonuç 546 382 olur', [('Sayı değişmez.', 'Rakamların basamak değerleri değişir.'), ('Sayı büyür ve 586 342 + 40 olur.', 'On binlerde 8 yerine 4 gelir.'), ('Sayı 584 362 olur.', '8 on binlerde, 4 onlarda.')], '586 342 → 546 382.', gorsel='V03'),
S('K7 · karşılaştırma', 'kolay', 'metin', "<b>Hangi sayıda 6 rakamının basamak değeri en büyüktür?</b>",
  '612 400', [('16 240', '6 binlerde: 6000.'), ('41 260', '6 onlarda: 60.'), ('206 041', '6 binlerde: 6000.')], '612 400 → 600 000.'),
S('K7 · karşılaştırma', 'orta', 'görsel', q(AYN, "Ortadaki kutuya yazılacak sayı ile sağdaki kutuya yazılacak sayının farkı kaçtır?"),
  '6993', [('0', 'Aynı rakam farklı değer alır.'), ('7000', '7000 − 7 = 6993.'), ('693', '7000 − 7 = 6993.')], '7000 − 7.', gorsel='V07'),
# K8 hata analizi (5)
S('K8 · hata', 'orta', 'görsel', q(KRM, "Kerem'in çözümlemesindeki hata nedir?"),
  '40 yerine 400 yazmış', [('300 000 yerine 30 000 yazmalıydı', '3 yüz binlerde: 300 000 doğru.'), ('5000 yerine 500 yazmalıydı', '5 binlerde: 5000 doğru.'), ('Hata yoktur.', '305 040\'ta 4 onlar basamağında.')], '305 040 = 300 000 + 5000 + 40.', gorsel='V08'),
S('K8 · hata', 'zor', 'görsel', q(KRM, "Kerem'in yazdığı toplam hangi sayıdır?"),
  '305 400', [('305 040', 'Kerem 40 değil 400 yazmış.'), ('350 400', '5000 binlerde.'), ('309 400', 'Toplam 300 000 + 5000 + 400.')], '300 000 + 5000 + 400 = 305 400.', gorsel='V08'),
S('K8 · hata', 'kolay', 'görsel', q(KRM, "Kerem'in yazdığı sayıda 4 rakamı hangi basamaktadır?"),
  'onlar', [('yüzler', 'Sayı 305 040; yüzlerde 0.'), ('birler', 'Birlerde 0 var.'), ('binler', 'Binlerde 5 var.')], '305 040: 4 onlar basamağında.', gorsel='V08'),
S('K8 · hata', 'orta', 'metin', "<b>Elif, 70 806 sayısını \"7000 + 800 + 6\" diye çözümlemiştir. Elif'in hatası nedir?</b>",
  '70 000 yerine 7000 yazmıştır', [('800 yerine 80 yazmalıydı', '8 yüzler basamağında: 800 doğru.'), ('6 yerine 60 yazmalıydı', '6 birler basamağında.'), ('0\'ları da toplama yazmalıydı', 'Sıfırlar çözümlemede yazılmayabilir.')], '70 806 = 70 000 + 800 + 6.'),
S('K8 · hata', 'zor', 'metin', "<b>Can, \"Bir sayıda aynı rakam iki kez geçerse iki rakamın basamak değeri de aynıdır.\" diyor. Hangi sayı Can'ın yanıldığını gösterir?</b>",
  '303 000', [('3', 'Tek rakam var.'), ('300', 'Bir tane 3 var.'), ('3000', 'Bir tane 3 var.')], '303 000: 300 000 ve 3000 farklı.'),
# K9 bağlam (5)
S('K9 · bağlam', 'orta', 'görsel', q(PUL.replace('Masada','Ece\'nin oyun masasında'), "Ece bu pullara bir tane daha 10 000'lik pul ekliyor. Yeni sayının on binler basamağındaki rakam kaçtır?"),
  '4', [('3', 'Bir pul eklendi: 3 + 1.'), ('2', '2 yüz binler basamağında.'), ('5', 'Bir pul eklendi.')], '244 000.', gorsel='V10'),
S('K9 · bağlam', 'zor', 'metin', "<b>Bir şehrin nüfusu 408 615'tir. Nüfus 10 000 kişi artarsa yeni nüfusun on binler basamağında hangi rakam olur?</b>",
  '1', [('0', '10 000 artınca on binler 0\'dan 1\'e çıkar.'), ('9', '408 615 + 10 000 = 418 615.'), ('4', '4 yüz binlerde.')], '418 615.'),
# K10 sayı oluşturma (4)
S('K10 · sayı oluşturma', 'kolay', 'görsel', q(BLU, "Turuncu parantezin altındaki rakamlar hangi bölüğü oluşturur?"),
  'birler bölüğü', [('binler bölüğü', 'Binler bölüğü mavi parantezde.'), ('onlar bölüğü', 'Onlar bir basamaktır.'), ('yüz binler bölüğü', 'Böyle bir bölük yoktur.')], 'Sağdaki üç rakam: 806.', gorsel='V09'),
S('K10 · sayı oluşturma', 'orta', 'metin', "<b>Yüz binler basamağı 4, on binler basamağı 0, binler basamağı 9, diğer basamakları 0 olan sayı hangisidir?</b>",
  '409 000', [('49 000', 'Sayı altı basamaklı.'), ('490 000', 'On binlerde 0 olmalı.'), ('400 900', 'Binlerde 9.')], '4 0 9 0 0 0.'),
S('K10 · sayı oluşturma', 'orta', 'görsel', q(EKS, "Kartlardaki çözümleme tamamlandığında oluşan sayının yüzler basamağındaki rakam kaçtır?"),
  '4', [('0', 'Yüzlerde 400 → 4.'), ('8', '8 binler basamağında.'), ('7', '7 birler basamağında.')], '68 407.', gorsel='V06'),
S('K10 · sayı oluşturma', 'zor', 'metin', "<b>Rakamları birbirinden farklı, binler basamağı 7 olan en küçük beş basamaklı sayı hangisidir?</b>",
  '17 023', [('10 723', 'Binler basamağında 7 olmalı.'), ('17 000', 'Rakamlar farklı olmalı.'), ('70 123', 'Binler basamağında 7 olmalı, on binlerde değil.')], '1 7 0 2 3.'),
# K11 olumsuz (1) — K3 kalıbı olumsuz kök
S('K3 · olumsuz', 'kolay', 'görsel', q(CZ, "Bu çözümlemeyle ilgili hangisi <u>yanlıştır</u>?"),
  '300, sayının onlar basamağındaki değerdir.', [('400 000, yüz binler basamağının değeridir.', 'Doğru bir ifade.'), ('20 000, on binler basamağının değeridir.', 'Doğru bir ifade.'), ('Sayının onlar basamağında 0 vardır.', 'Doğru bir ifade.')], '300 yüzler basamağının değeridir.', gorsel='V02'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangisi 506 027 sayısı için <u>yanlıştır</u>?</b>",
  'Binler bölüğü 027\'dir.', [('Birler bölüğü 027\'dir.', 'Doğru.'), ('Binler basamağında 6 vardır.', 'Doğru.'), ('On binler basamağında 0 vardır.', 'Doğru.')], 'Binler bölüğü 506.'),
]
O_ = [
O('tablo', 'kolay', TAB, [("Tablonun başlıklarını yaz.", 2, 'Bölükler: binler, birler. Basamaklar: yüz binler, on binler, binler, yüzler, onlar, birler.', 'Bölükler 1 p, basamaklar 1 p.'), ("Sayıyı okunuşuyla yaz.", 2, 'yedi yüz otuz bin beş yüz yirmi dokuz', 'Doğru 2 p.')], gorsel='V01'),
O('çözümleme', 'kolay', CZ, [("Boş kutuları doldur.", 2, '5000 ve 6', 'Her doğru 1 p.'), ("Sayının bölüklerini yaz.", 2, 'binler 425, birler 306', 'Her doğru 1 p.')], gorsel='V02'),
O('bloklar', 'kolay', BLK, [("Bloklar kaçı gösterir?", 2, '2345', 'Doğru 2 p.'), ("Sayıyı çözümle.", 2, '2000 + 300 + 40 + 5', 'Doğru 2 p.')], gorsel='V04'),
O('abaküs', 'kolay', ABK, [("Abaküsteki sayıyı yaz.", 2, '60 381', 'Doğru 2 p.'), ("Binler çubuğunda neden boncuk yok?", 2, 'Binler basamağında 0 var.', 'Uygun 2 p.')], gorsel='V05'),
O('pullar', 'kolay', PUL, [("Pullar kaçı gösterir?", 2, '234 000', 'Doğru 2 p.'), ("300 000 olması için hangi pullar eklenmeli?", 2, '6 tane 10 000\'lik ve 6 tane 1000\'lik ya da eşdeğeri', 'Toplam 66 000 eklenirse 2 p.')], gorsel='V10'),
O('eksik terim', 'orta', EKS, [("Boş kutuya ne yazılır?", 2, '8000', 'Doğru 2 p.'), ("Nasıl buldun? Açıkla.", 2, '68 407\'de binler basamağında 8 var.', 'Uygun 2 p.')], gorsel='V06'),
O('aynı rakam', 'orta', AYN, [("Kutuları doldur.", 3, '700 000, 7000, 7', 'Her doğru 1 p.'), ("Aynı rakamın değerleri neden farklı?", 1, 'Bulunduğu basamak farklı.', 'Uygun 1 p.')], gorsel='V07'),
O('hata', 'orta', KRM, [("Kerem'in hatasını bul.", 2, '40 yerine 400 yazmış.', 'Doğru 2 p.'), ("Doğru çözümlemeyi yaz.", 2, '300 000 + 5000 + 40', 'Doğru 2 p.')], gorsel='V08'),
O('bölük', 'orta', BLU, [("Parantezlerin altına bölük adlarını yaz.", 2, 'mavi: binler, turuncu: birler', 'Her doğru 1 p.'), ("Sayıyı oku.", 2, 'iki yüz kırk beş bin sekiz yüz altı', 'Doğru 2 p.')], gorsel='V09'),
O('vurgulu rakam', 'orta', VUR, [("Daire içindeki rakamın basamağı ve basamak değeri nedir?", 2, 'on binler, 80 000', 'Her doğru 1 p.'), ("Sayıyı çözümle.", 2, '500 000 + 80 000 + 6000 + 300 + 40 + 2', 'Doğru 2 p.')], gorsel='V03'),
O('oluştur', 'zor', "4, 0, 7, 1, 9, 2 kartlarının her biri bir kez kullanılarak altı basamaklı sayılar yazılacak.", [("En büyük sayıyı yaz.", 2, '974 210', 'Doğru 2 p.'), ("En küçük sayıyı yaz.", 2, '102 479', 'Doğru 2 p.')]),
O('bağlam', 'zor', "Bir müzeyi bir yılda 283 506 kişi ziyaret etti.", [("Sayının bölüklerini yaz.", 2, 'binler 283, birler 506', 'Her doğru 1 p.'), ("8 ve 6 rakamlarının basamak değerlerini yaz.", 2, '80 000 ve 6', 'Her doğru 1 p.')]),
O('gizli sayı', 'zor', "Gizli sayı beş basamaklı. On binler basamağı 3, binler basamağı on binlerin iki katı, yüzler basamağı 0, onlar ve birler basamağı 5.", [("Gizli sayıyı yaz.", 2, '36 055', 'Doğru 2 p.'), ("Sayıyı çözümle.", 2, '30 000 + 6000 + 50 + 5', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "Ali 450 450 sayısını yazdı.", [("İki 4'ün basamak değerlerini yaz.", 2, '400 000 ve 400', 'Her doğru 1 p.'), ("Büyük olan küçüğün kaç katı?", 2, '1000', 'Doğru 2 p.')]),
O('eksik', 'zor', "702 309 = 700 000 + ■ + 300 + ▲", [("■ ve ▲ yerine ne gelir?", 2, '2000 ve 9', 'Her doğru 1 p.'), ("On binler basamağı neden yazılmadı?", 2, 'On binlerde 0 var.', 'Uygun 2 p.')]),
]
derle(kod='M.4.1.1.3', cikti='4, 5 ve 6 basamaklı doğal sayıların bölüklerini ve basamaklarını, basamaklarındaki rakamların basamak değerlerini belirler ve çözümler.',
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Doğal sayılar', T=T, O_=O_, seed=41113,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_='Bölük-basamak, basamak değeri, çözümleme, eksik terim, aynı rakam farklı değer, bloklar, abaküs, değer pulları, hata analizi. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.1.3).')
