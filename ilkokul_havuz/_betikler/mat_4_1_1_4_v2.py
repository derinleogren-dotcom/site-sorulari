# M.4.1.1.4 Doğal sayıları en yakın onluğa veya yüzlüğe yuvarlar · 4. sınıf · 50 test + 15 OYSS
# Görseller: gorseller/matematik_ilk/4/M.4.1.1.4 (GORSEL_PLANI.md)
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
D1 = "Sayı doğrusu 2340'tan 2350'ye kadar birer birer çentiklenmiş; 2346 mavi noktayla gösterilmiş."
D2 = "Sayı doğrusu 1200'den 1300'e kadar onar onar çentiklenmiş. Mavi nokta 1240'ı, yeşil nokta 1250'yi, kırmızı nokta 1290'ı gösteriyor."
TEP = "40'tan 50'ye uzanan yol bir tepe biçiminde; tepenin en yüksek noktası 45'te. Top 47 noktasında duruyor."
TAB = "Stadyum tabelasında \"3847 seyirci\" yazıyor."
BIS = "Mağazadaki bisikletin etiketinde 1285 ₺ yazıyor."
KRT = "Kartlarda 1349, 1351, 1345, 1355 ve 1344 sayıları yazıyor."
AYS = "Pembe tokalı Ayşe tahtaya \"2649 sayısını en yakın yüzlüğe yuvarlarsam 2600 olur.\" yazmış."
D8 = "Sayı doğrusu 5600'den 5700'e kadar onar onar çentiklenmiş; ok tam ortadaki 5650'yi gösteriyor."
OTO = "Tabloda üç otobüs yolculuğunun uzunlukları yazıyor: 487 km, 1235 km ve 892 km."
ARL = "Kartta \"en yakın yüzlüğe yuvarlanınca ≈ 4500\" yazıyor. Altındaki sayı doğrusunda 4450 ile 4549 arası kalın renkle boyanmış."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 onluğa (8)
S('K1 · onluğa', 'kolay', 'görsel', q(D1, "Mavi noktadaki sayı en yakın onluğa yuvarlanırsa hangi sayı elde edilir?"),
  '2350', [('2340', '2346, 2350\'ye daha yakın.'), ('2300', 'Onluğa yuvarlanıyor, yüzlüğe değil.'), ('2400', 'Onluğa yuvarlanıyor.')], 'Birler 6 ≥ 5: 2350.', gorsel='V01'),
S('K1 · onluğa', 'kolay', 'görsel', q(TEP, "Top hangi tarafa yuvarlanır?"),
  '50', [('40', '47, 45\'in 50 tarafında.'), ('45', 'Top tepede durmaz.'), ('47', 'Top yuvarlanır.')], '47 en yakın onluk 50.', gorsel='V03'),
S('K1 · onluğa', 'kolay', 'metin', "<b>734 sayısı en yakın onluğa yuvarlanırsa hangi sayı elde edilir?</b>",
  '730', [('740', 'Birler 4 < 5.'), ('700', 'Onluğa yuvarlanıyor.'), ('735', 'Onluğa yuvarlanınca birler 0 olur.')], '4 < 5 → 730.'),
S('K1 · onluğa', 'orta', 'görsel', q(BIS, "Etiketteki fiyat en yakın onluğa yuvarlanırsa kaç lira olur?"),
  '1290', [('1280', 'Birler 5 → yukarı.'), ('1300', 'Bu yüzlüğe yuvarlama.'), ('1285', 'Yuvarlanınca birler 0 olur.')], '5 → yukarı: 1290.', gorsel='V05'),
S('K1 · onluğa', 'orta', 'görsel', q(OTO, "487 km en yakın onluğa yuvarlanırsa kaç km olur?"),
  '490', [('480', '7 ≥ 5 → yukarı.'), ('500', 'Bu yüzlüğe yuvarlama.'), ('487', 'Yuvarlanınca birler 0 olur.')], '487 ≈ 490.', gorsel='V09'),
S('K1 · onluğa', 'orta', 'metin', "<b>3995 sayısı en yakın onluğa yuvarlanırsa hangi sayı elde edilir?</b>",
  '4000', [('3990', 'Birler 5 → yukarı.'), ('3900', 'Onluğa yuvarlanıyor.'), ('3100', '3995 + 5 = 4000.')], '3995 → 4000.'),
S('K1 · onluğa', 'zor', 'görsel', q(OTO, "1235 km en yakın onluğa yuvarlanırsa kaç km olur?"),
  '1240', [('1230', 'Birler 5 → yukarı.'), ('1200', 'Bu yüzlüğe yuvarlama.'), ('1300', 'Bu yanlış yuvarlama.')], '1235 ≈ 1240.', gorsel='V09'),
S('K1 · onluğa', 'zor', 'metin', "<b>En yakın onluğa yuvarlandığında 80 olan en büyük doğal sayı kaçtır?</b>",
  '84', [('85', '85 → 90.'), ('89', '89 → 90.'), ('75', '75 en küçüğü.')], '75-84 → 80.'),
# K2 yüzlüğe (8)
S('K2 · yüzlüğe', 'kolay', 'görsel', q(TAB, "Seyirci sayısı en yakın yüzlüğe yuvarlanırsa kaç olur?"),
  '3800', [('3900', 'Onlar 4 < 5.'), ('3850', 'Bu onluğa yuvarlama.'), ('4000', 'Yüzlüğe yuvarlanıyor.')], '3847 ≈ 3800.', gorsel='V04'),
S('K2 · yüzlüğe', 'kolay', 'görsel', q(D8, "Okun gösterdiği sayı en yakın yüzlüğe yuvarlanırsa hangi sayı elde edilir?"),
  '5700', [('5600', 'Onlar 5 → yukarı.'), ('5650', 'Yuvarlanınca onlar 0 olur.'), ('6000', 'Yüzlüğe yuvarlanıyor.')], 'Onlar 5 ≥ 5 → 5700.', gorsel='V08'),
S('K2 · yüzlüğe', 'kolay', 'metin', "<b>612 sayısı en yakın yüzlüğe yuvarlanırsa hangi sayı elde edilir?</b>",
  '600', [('610', 'Bu onluğa yuvarlama.'), ('700', 'Onlar 1 < 5.'), ('620', 'Yüzlüğe yuvarlanıyor.')], '612 ≈ 600.'),
S('K2 · yüzlüğe', 'orta', 'görsel', q(BIS, "Etiketteki fiyat en yakın yüzlüğe yuvarlanırsa kaç lira olur?"),
  '1300', [('1200', 'Onlar 8 ≥ 5.'), ('1290', 'Bu onluğa yuvarlama.'), ('1280', 'Yüzlüğe yuvarlanınca onlar 0 olur.')], '1285 ≈ 1300.', gorsel='V05'),
S('K2 · yüzlüğe', 'orta', 'görsel', q(OTO, "892 km en yakın yüzlüğe yuvarlanırsa kaç km olur?"),
  '900', [('800', 'Onlar 9 ≥ 5.'), ('890', 'Bu onluğa yuvarlama.'), ('1000', '892 ≈ 900.')], '892 ≈ 900.', gorsel='V09'),
S('K2 · yüzlüğe', 'orta', 'görsel', q(D2, "Kırmızı noktadaki sayı en yakın yüzlüğe yuvarlanırsa hangi sayı elde edilir?"),
  '1300', [('1200', '1290, 1300\'e daha yakın.'), ('1290', 'Yuvarlanınca onlar 0 olur.'), ('1280', 'Yüzlüğe yuvarlanıyor.')], '1290 ≈ 1300.', gorsel='V02'),
S('K2 · yüzlüğe', 'zor', 'metin', "<b>9962 sayısı en yakın yüzlüğe yuvarlanırsa hangi sayı elde edilir?</b>",
  '10 000', [('9900', 'Onlar 6 ≥ 5.'), ('9960', 'Bu onluğa yuvarlama.'), ('9000', 'Yüzlüğe yuvarlanıyor.')], '9962 → 10 000.'),
S('K2 · yüzlüğe', 'zor', 'görsel', q(ARL, "Hangi sayı en yakın yüzlüğe yuvarlandığında 4500 <u>olmaz</u>?"),
  '4550', [('4450', 'Aralığın başı.'), ('4549', 'Aralığın sonu.'), ('4501', 'Aralıkta.')], '4550 → 4600.', gorsel='V10'),
# K4 sayı doğrusu (6)
S('K4 · sayı doğrusu', 'kolay', 'görsel', q(D2, "Mavi noktadaki sayı en yakın yüzlüğe yuvarlanırsa hangi sayı elde edilir?"),
  '1200', [('1300', 'Onlar 4 < 5.'), ('1240', 'Yuvarlanınca onlar 0 olur.'), ('1250', 'Yüzlüğe yuvarlanıyor.')], '1240 ≈ 1200.', gorsel='V02'),
S('K4 · sayı doğrusu', 'orta', 'görsel', q(D2, "Yeşil noktadaki sayı en yakın yüzlüğe yuvarlanırsa hangi sayı elde edilir?"),
  '1300', [('1200', 'Onlar 5 → yukarı.'), ('1250', 'Yuvarlanınca onlar 0 olur.'), ('1260', 'Yüzlüğe yuvarlanıyor.')], '1250 → 1300.', gorsel='V02'),
S('K4 · sayı doğrusu', 'orta', 'görsel', q(D1, "Mavi nokta 2340'a mı 2350'ye mi daha yakındır ve kaç birim uzaktadır?"),
  "2350'ye, 4 birim", [("2340'a, 6 birim", '2346 − 2340 = 6, 2350 − 2346 = 4.'), ("2350'ye, 6 birim", '2350 − 2346 = 4.'), ('İkisine eşit uzaklıkta', 'Ortası 2345.')], '4 < 6.', gorsel='V01'),
S('K4 · sayı doğrusu', 'zor', 'görsel', q(D8, "Ok bir çentik sola kaydırılırsa gösterdiği sayı en yakın yüzlüğe yuvarlandığında ne olur?"),
  '5600', [('5700', '5640: onlar 4 < 5.'), ('5640', 'Yuvarlanınca onlar 0 olur.'), ('5650', 'Ok bir çentik sola kaydı.')], '5640 ≈ 5600.', gorsel='V08'),
S('K4 · sayı doğrusu', 'zor', 'görsel', q(TEP, "Top tepenin tam üstüne konsaydı en yakın onluğa yuvarlama kuralına göre hangi sayıya yuvarlanırdı?"),
  '50', [('40', 'Birler 5 ise yukarı yuvarlanır.'), ('45', 'Yuvarlanınca birler 0 olur.'), ('Hiçbir sayıya', 'Kural: 5 ve üstü yukarı.')], '45 → 50.', gorsel='V03'),
S('K4 · sayı doğrusu', 'orta', 'metin', "<b>Sayı doğrusunda 760 ile 770 arasındaki bir sayı en yakın onluğa yuvarlanınca 770 oluyor. Bu sayı hangisi olabilir?</b>",
  '766', [('764', '764 → 760.'), ('761', '761 → 760.'), ('759', '759 760\'tan küçük.')], '765-769 → 770.'),
# K5 hangi sayılar (6)
S('K5 · hangi sayılar', 'kolay', 'görsel', q(KRT, "Hangi kart en yakın onluğa yuvarlanınca 1340 olur?"),
  '1344', [('1345', '1345 → 1350.'), ('1349', '1349 → 1350.'), ('1351', '1351 → 1350.')], '1344: 4 < 5.', gorsel='V06'),
S('K5 · hangi sayılar', 'orta', 'görsel', q(KRT, "Kaç kart en yakın onluğa yuvarlanınca 1350 olur?"),
  '3', [('4', '1355 → 1360.'), ('5', '1344 → 1340.'), ('2', '1345 de 1350 olur.')], '1349, 1351, 1345.', gorsel='V06'),
S('K5 · hangi sayılar', 'zor', 'görsel', q(KRT, "1355 kartı en yakın onluğa yuvarlanınca hangi sayı olur?"),
  '1360', [('1350', 'Birler 5 → yukarı.'), ('1400', 'Onluğa yuvarlanıyor.'), ('1300', 'Onluğa yuvarlanıyor.')], '1355 → 1360.', gorsel='V06'),
S('K5 · hangi sayılar', 'orta', 'görsel', q(ARL, "Kalın aralıkta kaç doğal sayı vardır?"),
  '100', [('99', '4549 − 4450 + 1 = 100.'), ('50', 'Aralık 4450\'den 4549\'a.'), ('101', '4549 − 4450 + 1 = 100.')], '100 sayı.', gorsel='V10'),
S('K5 · hangi sayılar', 'zor', 'metin', "<b>En yakın yüzlüğe yuvarlandığında 700 olan en küçük doğal sayı kaçtır?</b>",
  '650', [('600', '600 → 600.'), ('649', '649 → 600.'), ('700', 'En küçüğü 650.')], '650-749 → 700.'),
S('K5 · hangi sayılar', 'kolay', 'görsel', q(TAB, "Seyirci sayısı en yakın onluğa yuvarlanırsa kaç olur?"),
  '3850', [('3840', 'Birler 7 ≥ 5.'), ('3800', 'Bu yüzlüğe yuvarlama.'), ('3900', 'Onluğa yuvarlanıyor.')], '3847 ≈ 3850.', gorsel='V04'),
# K6 bağlam (6)
S('K6 · bağlam', 'kolay', 'görsel', q(TAB, "Spiker \"Yaklaşık 3850 seyirci var.\" dedi. Spiker sayıyı nasıl yuvarlamıştır?"),
  'en yakın onluğa', [('en yakın yüzlüğe', 'Yüzlüğe yuvarlasaydı 3800 olurdu.'), ('en yakın bine', 'Bine yuvarlasaydı 4000 olurdu.'), ('yuvarlamamıştır', '3847 ≠ 3850.')], '3847 ≈ 3850.', gorsel='V04'),
S('K6 · bağlam', 'orta', 'metin', "<b>Bir okulda 1468 öğrenci var. Müdür sayıyı en yakın yüzlüğe yuvarlayarak söylüyor. Müdür hangi sayıyı söyler?</b>",
  '1500', [('1400', 'Onlar 6 ≥ 5.'), ('1470', 'Bu onluğa yuvarlama.'), ('1000', 'Yüzlüğe yuvarlanıyor.')], '1468 ≈ 1500.'),
S('K6 · bağlam', 'orta', 'görsel', q(BIS, "Ali'nin 1250 ₺'si var. Ali fiyatı en yakın yüzlüğe yuvarlayıp \"Param yetiyor.\" diyor. Ali hakkında ne söylenebilir?"),
  'Yanılıyor; bisiklet 1285 ₺, parası 35 ₺ eksik.', [('Haklı; parası yeter.', '1250 < 1285.'), ('Haklı; 50 ₺ artar.', '1300 de 1250\'den büyük.'), ('Parası 50 ₺ eksik.', 'Gerçek fiyat 1285: 35 ₺ eksik.')], '1285 − 1250 = 35.', gorsel='V05'),
S('K6 · bağlam', 'zor', 'metin', "<b>Bir pazarda satılan karpuz sayısı en yakın onluğa yuvarlanınca 230 oluyor. Satılan karpuz sayısı en fazla kaç olabilir?</b>",
  '234', [('235', '235 → 240.'), ('239', '239 → 240.'), ('230', 'En fazla 234.')], '225-234.'),
S('K6 · bağlam', 'zor', 'görsel', q(OTO, "Üç yolculuk en yakın yüzlüğe yuvarlanıp toplanırsa kaç km bulunur?"),
  '2600', [('2614', 'Yuvarlamadan toplam.'), ('2620', 'Bu onluğa yuvarlanmış toplam.'), ('2500', '500 + 1200 + 900 = 2600.')], '500 + 1200 + 900.', gorsel='V09'),
S('K6 · bağlam', 'kolay', 'metin', "<b>Bir sınıfta 28 öğrenci var. Öğrenci sayısı en yakın onluğa yuvarlanırsa kaç olur?</b>",
  '30', [('20', '8 ≥ 5.'), ('28', 'Yuvarlanınca birler 0 olur.'), ('100', 'Onluğa yuvarlanıyor.')], '28 ≈ 30.'),
# K7 karşılaştırma (5)
S('K7 · karşılaştırma', 'kolay', 'görsel', q(D2, "Hangi iki nokta en yakın yüzlüğe yuvarlanınca aynı sayıyı verir?"),
  'yeşil ve kırmızı', [('mavi ve yeşil', '1240 → 1200, 1250 → 1300.'), ('mavi ve kırmızı', '1240 → 1200, 1290 → 1300.'), ('Hiçbiri', '1250 ve 1290 → 1300.')], '1250, 1290 → 1300.', gorsel='V02'),
S('K7 · karşılaştırma', 'orta', 'metin', "<b>2463 sayısı en yakın onluğa ve en yakın yüzlüğe yuvarlanıyor. İki sonuç arasındaki fark kaçtır?</b>",
  '40', [('60', '2460 − 2500 = −40; fark 40.'), ('3', 'Sonuçlar 2460 ve 2500.'), ('100', '2500 − 2460 = 40.')], '2500 − 2460 = 40.'),
S('K7 · karşılaştırma', 'zor', 'metin', "<b>Hangi sayı hem en yakın onluğa hem en yakın yüzlüğe yuvarlandığında aynı sonucu verir?</b>",
  '1302', [('1287', '1290 ve 1300.'), ('1355', '1360 ve 1400.'), ('1346', '1350 ve 1300.')], '1302 → 1300 ve 1300.'),
S('K7 · karşılaştırma', 'orta', 'görsel', q(KRT, "En yakın onluğa yuvarlandığında en küçük sonucu veren kart hangisidir?"),
  '1344', [('1345', '1345 → 1350.'), ('1349', '1349 → 1350.'), ('1351', '1351 → 1350.')], '1344 → 1340.', gorsel='V06'),
S('K7 · karşılaştırma', 'zor', 'görsel', q(D1, "Mavi nokta en yakın onluğa ve en yakın yüzlüğe yuvarlanıyor. İki sonuçtan hangisi 2346'ya daha yakındır?"),
  'onluğa yuvarlanan 2350', [('yüzlüğe yuvarlanan 2300', '2346 − 2300 = 46, 2350 − 2346 = 4.'), ('İkisi eşit uzaklıkta', '4 ≠ 46.'), ('yüzlüğe yuvarlanan 2400', '2346 → 2300.')], '4 < 46.', gorsel='V01'),
# K8 hata analizi (5)
S('K8 · hata', 'kolay', 'görsel', q(AYS, "Ayşe'nin yazdığı için hangisi doğrudur?"),
  'Doğrudur; onlar basamağı 4 olduğu için aşağı yuvarlanır.', [('Yanlıştır; 2700 olmalı.', 'Onlar 4 < 5.'), ('Yanlıştır; 2650 olmalı.', 'Bu onluğa yuvarlama.'), ('Yanlıştır; birler 9 olduğu için yukarı yuvarlanır.', 'Yüzlüğe yuvarlarken onlar basamağına bakılır.')], '2649: onlar 4 → 2600.', gorsel='V07'),
S('K8 · hata', 'orta', 'görsel', q(AYS, "Ayşe aynı sayıyı en yakın onluğa yuvarlasaydı hangi sayıyı yazmalıydı?"),
  '2650', [('2640', 'Birler 9 ≥ 5.'), ('2600', 'Bu yüzlüğe yuvarlama.'), ('2700', 'Onluğa yuvarlanıyor.')], '2649 → 2650.', gorsel='V07'),
S('K8 · hata', 'orta', 'metin', "<b>Can, 4572 sayısını en yakın yüzlüğe yuvarlarken \"Birler 2, aşağı yuvarlarım: 4500.\" diyor. Can'ın hatası nedir?</b>",
  'Onlar basamağına bakmalıydı; sonuç 4600.', [('Hata yok.', 'Yüzlüğe yuvarlarken onlara bakılır.'), ('Sonuç 4570 olmalı.', 'Bu onluğa yuvarlama.'), ('Sonuç 5000 olmalı.', 'Bu bine yuvarlama.')], '7 ≥ 5 → 4600.'),
S('K8 · hata', 'zor', 'metin', "<b>Elif, 395'i en yakın onluğa yuvarlayıp 390 yazdı. Elif'in hatası nedir?</b>",
  'Birler 5 olduğu için 400 yazmalıydı.', [('Hata yok.', 'Birler 5 → yukarı.'), ('300 yazmalıydı.', 'Onluğa yuvarlanıyor.'), ('395 yazmalıydı.', 'Yuvarlanınca birler 0 olur.')], '395 → 400.'),
S('K8 · hata', 'zor', 'görsel', q(D8, "Deniz \"Ok tam ortada; 5600 ile 5700'e eşit uzaklıkta, o yüzden yuvarlanamaz.\" diyor. Deniz'e hangi açıklama yapılmalıdır?"),
  'Onlar basamağı 5 ise yukarı yuvarlanır: 5700.', [('Haklısın, yuvarlanamaz.', 'Kural vardır: 5 yukarı.'), ('Aşağı yuvarlanır: 5600.', '5 yukarı yuvarlanır.'), ('5650 yazılır.', 'Yüzlüğe yuvarlanıyor.')], '5650 → 5700.', gorsel='V08'),
# K9 en büyük/küçük (3)
S('K9 · en büyük-küçük', 'orta', 'metin', "<b>En yakın yüzlüğe yuvarlandığında 3000 olan en büyük doğal sayı kaçtır?</b>",
  '3049', [('3050', '3050 → 3100.'), ('3099', '3099 → 3100.'), ('2950', 'Bu en küçüğü.')], '2950-3049.'),
S('K9 · en büyük-küçük', 'kolay', 'görsel', q(ARL, "Kalın aralığın en küçük sayısı kaçtır?"),
  '4450', [('4400', '4400 → 4400.'), ('4500', 'Aralık 4450\'den başlıyor.'), ('4449', '4449 → 4400.')], '4450.', gorsel='V10'),
S('K9 · en büyük-küçük', 'zor', 'metin', "<b>Rakamları 3, 6, 8, 1 olan dört basamaklı en büyük sayı en yakın yüzlüğe yuvarlanırsa hangi sayı bulunur?</b>",
  '8600', [('8700', '8631: onlar 3 < 5.'), ('8630', 'Bu onluğa yuvarlama.'), ('9000', 'Yüzlüğe yuvarlanıyor.')], '8631 ≈ 8600.'),
# K3 olumsuz (3)
S('K3 · olumsuz', 'kolay', 'görsel', q(TEP, "Top hangi noktada olsaydı 40'a yuvarlanırdı? Hangisi bu noktalardan biri <u>değildir</u>?"),
  '46', [('41', '41 → 40.'), ('43', '43 → 40.'), ('44', '44 → 40.')], '46 → 50.', gorsel='V03'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi en yakın yüzlüğe yuvarlanınca 800 <u>olmaz</u>?</b>",
  '852', [('760', '760 → 800.'), ('849', '849 → 800.'), ('801', '801 → 800.')], '852 → 900.'),
S('K3 · olumsuz', 'zor', 'görsel', q(AYS, "Hangisi en yakın yüzlüğe yuvarlanınca 2600 <u>olmaz</u>?"),
  '2650', [('2551', '2551 → 2600.'), ('2649', '2649 → 2600.'), ('2600', '2600 → 2600.')], '2650 → 2700.', gorsel='V07'),
]
O_ = [
O('sayı doğrusu', 'kolay', D1, [("Mavi noktadaki sayıyı en yakın onluğa yuvarla.", 2, '2350', 'Doğru 2 p.'), ("Neden? Açıkla.", 2, '2346, 2350\'ye 4, 2340\'a 6 birim uzak.', 'Uygun 2 p.')], gorsel='V01'),
O('tepe', 'kolay', TEP, [("Top hangi sayıya yuvarlanır?", 2, '50', 'Doğru 2 p.'), ("40'a yuvarlanan iki sayı yaz.", 2, '41-44 arasından iki sayı', 'Her doğru 1 p.')], gorsel='V03'),
O('tabela', 'kolay', TAB, [("Seyirci sayısını en yakın onluğa yuvarla.", 2, '3850', 'Doğru 2 p.'), ("En yakın yüzlüğe yuvarla.", 2, '3800', 'Doğru 2 p.')], gorsel='V04'),
O('bisiklet', 'kolay', BIS, [("Fiyatı en yakın onluğa yuvarla.", 2, '1290', 'Doğru 2 p.'), ("En yakın yüzlüğe yuvarla.", 2, '1300', 'Doğru 2 p.')], gorsel='V05'),
O('kartlar', 'kolay', KRT, [("1350'ye yuvarlanan kartları yaz.", 3, '1345, 1349, 1351', 'Her doğru 1 p.'), ("1355 kaça yuvarlanır?", 1, '1360', 'Doğru 1 p.')], gorsel='V06'),
O('üç nokta', 'orta', D2, [("Üç noktayı en yakın yüzlüğe yuvarla.", 3, 'mavi 1200, yeşil 1300, kırmızı 1300', 'Her doğru 1 p.'), ("Yeşil nokta neden 1300'e yuvarlanır?", 1, 'Onlar basamağı 5.', 'Uygun 1 p.')], gorsel='V02'),
O('Ayşe', 'orta', AYS, [("Ayşe haklı mı? Açıkla.", 2, 'Haklı; onlar 4 < 5.', 'Karar 1 p, açıklama 1 p.'), ("Sayıyı en yakın onluğa yuvarla.", 2, '2650', 'Doğru 2 p.')], gorsel='V07'),
O('orta nokta', 'orta', D8, [("Ok hangi sayıyı gösteriyor?", 2, '5650', 'Doğru 2 p.'), ("En yakın yüzlüğe yuvarla ve kuralı yaz.", 2, '5700; onlar 5 ise yukarı.', 'Sonuç 1 p, kural 1 p.')], gorsel='V08'),
O('otobüs', 'orta', OTO, [("Üç uzunluğu en yakın onluğa yuvarla.", 3, '490, 1240, 890', 'Her doğru 1 p.'), ("1235'i en yakın yüzlüğe yuvarla.", 1, '1200', 'Doğru 1 p.')], gorsel='V09'),
O('aralık', 'orta', ARL, [("4500'e yuvarlanan en küçük ve en büyük sayı nedir?", 2, '4450 ve 4549', 'Her doğru 1 p.'), ("4550 neden bu aralıkta değil?", 2, '4550 → 4600.', 'Uygun 2 p.')], gorsel='V10'),
O('tahmin', 'zor', "Bir manav sabah 386 kg, öğleden sonra 412 kg meyve sattı.", [("İki sayıyı en yakın yüzlüğe yuvarlayıp toplamı tahmin et.", 2, '400 + 400 = 800', 'Doğru 2 p.'), ("Gerçek toplamı bul ve tahminle karşılaştır.", 2, '798; tahmin 2 fazla.', 'Toplam 1 p, karşılaştırma 1 p.')]),
O('gizli', 'zor', "Gizli sayı 3 basamaklı. En yakın onluğa yuvarlanınca 570, en yakın yüzlüğe yuvarlanınca 600 oluyor. Birler basamağı 3.", [("Gizli sayı kaçtır?", 2, '573', 'Doğru 2 p.'), ("Nasıl bulduğunu açıkla.", 2, '565-574 aralığında, birleri 3: 573.', 'Uygun 2 p.')]),
O('aralık bul', 'zor', "Bir kumbaradaki para en yakın onluğa yuvarlanınca 160 ₺ oluyor.", [("Kumbarada en az ve en çok kaç lira olabilir?", 2, '155 ve 164', 'Her doğru 1 p.'), ("Bu aralıkta kaç farklı tutar var?", 2, '10', 'Doğru 2 p.')]),
O('hata', 'zor', "Ece, 7951 sayısını en yakın yüzlüğe yuvarlayıp 7900 yazdı.", [("Ece'nin hatasını açıkla.", 2, 'Onlar 5, yukarı yuvarlanmalı.', 'Uygun 2 p.'), ("Doğru sonucu yaz.", 2, '8000', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "Ali 6449, Veli 6451 sayısını en yakın yüzlüğe yuvarlıyor.", [("İkisinin sonuçlarını yaz.", 2, '6400 ve 6500', 'Her doğru 1 p.'), ("Sayılar arasında 2 fark varken sonuçlar neden 100 farklı?", 2, 'Biri aşağı, diğeri yukarı yuvarlandı (sınır 6450).', 'Uygun 2 p.')]),
]
derle(kod='M.4.1.1.4', cikti='Doğal sayıları en yakın onluğa veya yüzlüğe yuvarlar.',
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Doğal sayılar', T=T, O_=O_, seed=41114,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_='Onluğa/yüzlüğe yuvarlama, sayı doğrusu, tepe modeli, aralıklar, bağlam, hata analizi. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.1.4).')
