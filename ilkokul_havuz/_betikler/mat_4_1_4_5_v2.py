# M.4.1.4.5 Çarpımı tahmin etme · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
YC = "Kartta 48 × 6 yazıyor. Ok 50 × 6 kartına gidiyor. Altta \"≈\" kutusu ve \"=\" kutusu boş."
SD = "Sayı doğrusu 200'den 400'e kadar onar onar bölünmüş. 288 mavi, 300 turuncu noktayla gösterilmiş; iki nokta arasındaki çift oklu kutu boş."
KN = "Ece'nin elinde 300 ₺ kartı var. Kantinde 7 sandviç dizilmiş; her birinin etiketinde 38 ₺ yazıyor. \"≈\" kutusu boş."
TB = "Tabloda 23 × 4, 67 × 8 ve 91 × 5 işlemleri var. \"Tahmin (≈)\" ve \"Sonuç (=)\" sütunlarındaki altı hücre boş. Tahminlerde iki basamaklı sayı en yakın onluğa yuvarlanıyor."
KR = "Kerem tahtaya \"72 × 9 ≈ 6300\" yazmış. Yanındaki konuşma balonu boş."
AR = "Sayı doğrusu 0'dan 1000'e kadar yüzer yüzer bölünmüş. 300-400, 400-500 ve 500-600 arası üç farklı renkte boyanmış. Üstte 57 × 8 kartı var."
IK = "Kartta 34 × 7 yazıyor. Ayşe \"≈ 210\", Yusuf \"≈ 245\" diye tahmin etmiş. Sonuç kutusu boş."
GZ = "Okulun önünde 6 servis var; her serviste 49 koltuk var. Kerem'in yanındaki kartta \"280 öğrenci\" yazıyor."
HD = "Hedef kartında \"≈ 400\" yazıyor. Altında dört çarpım kartı var: 38 × 9, 52 × 8, 47 × 6 ve 61 × 7."
GR = "Sütun grafiğinde üç işlem için turuncu (tahmin) ve mavi (gerçek sonuç) sütunlar var: 29 × 3 için 90 ve 87; 41 × 6 için 240 ve 246; 68 × 4 için 280 ve 272."
Y = "En yakın onluğa yuvarlayarak "
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 yuvarla-çarp
S('K1 · yuvarla-çarp', 'kolay', 'görsel', q(YC, "\"≈\" kutusuna hangi sayı yazılmalıdır?"),
  '300', [('240', '50 × 6 = 300.'), ('56', 'Çarpılır.'), ('350', '50 × 6 = 300.')], '50 × 6 = 300.', gorsel='V01'),
S('K1 · yuvarla-çarp', 'kolay', 'görsel', q(YC, "\"=\" kutusuna, yani gerçek sonuca hangi sayı yazılmalıdır?"),
  '288', [('300', 'Bu tahmin.'), ('248', '48 × 6 = 288.'), ('278', '48 × 6 = 288.')], '48 × 6 = 288.', gorsel='V01'),
S('K1 · yuvarla-çarp', 'orta', 'görsel', q(YC, "48 neden 50'ye yuvarlanmıştır?"),
  '50\'ye 40\'tan daha yakın olduğu için.', [('Çift sayı olduğu için.', 'Yakınlığa bakılır.'), ('Birler basamağı 4 olduğu için.', 'Birler 8.'), ('Sonuç büyük çıksın diye.', 'Yakınlığa bakılır.')], '48, 50\'ye 2 uzak.', gorsel='V01'),
S('K1 · yuvarla-çarp', 'kolay', 'metin', "<b>" + Y + "31 × 4 işleminin sonucu yaklaşık kaçtır?</b>",
  '120', [('124', 'Bu gerçek sonuç.'), ('160', '30 × 4.'), ('35', 'Çarpılır.')], '30 × 4.'),
S('K1 · yuvarla-çarp', 'kolay', 'metin', "<b>" + Y + "79 × 3 işleminin sonucu yaklaşık kaçtır?</b>",
  '240', [('210', '80 × 3.'), ('237', 'Gerçek sonuç.'), ('82', 'Çarpılır.')], '80 × 3.'),
S('K1 · yuvarla-çarp', 'orta', 'metin', "<b>" + Y + "64 × 9 işleminin sonucu yaklaşık kaçtır?</b>",
  '540', [('576', 'Gerçek sonuç.'), ('630', '60 × 9.'), ('600', '60 × 9 = 540.')], '60 × 9.'),
S('K1 · yuvarla-çarp', 'zor', 'metin', "<b>Bir sayı en yakın onluğa yuvarlanıp 7 ile çarpılınca 350 bulunuyor. Bu sayı hangisi olabilir?</b>",
  '46', [('44', '40 × 7 = 280.'), ('56', '60 × 7 = 420.'), ('35', '40 × 7.')], '46 → 50; 50 × 7 = 350.'),
# K2 tahmin-gerçek fark
S('K2 · fark', 'orta', 'görsel', q(SD, "Çift oklu kutuya, yani tahmin ile gerçek sonuç arasındaki farka hangi sayı yazılmalıdır?"),
  '12', [('2', '300 − 288.'), ('22', '300 − 288 = 12.'), ('88', '300 − 288.')], '300 − 288 = 12.', gorsel='V02'),
S('K2 · fark', 'kolay', 'görsel', q(SD, "Hangi nokta tahmini gösterir?"),
  'Turuncu nokta (300)', [('Mavi nokta (288)', 'Gerçek sonuç.'), ('200', 'Başlangıç.'), ('400', 'Bitiş.')], 'Tahmin 300.', gorsel='V02'),
S('K2 · fark', 'zor', 'görsel', q(SD, "Tahmin gerçek sonuca göre nasıldır?"),
  'Gerçek sonuçtan 12 fazladır.', [('Gerçek sonuçtan 12 eksiktir.', '300 > 288.'), ('Gerçek sonuca eşittir.', 'Fark 12.'), ('Gerçek sonuçtan 100 fazladır.', 'Fark 12.')], '300 − 288.', gorsel='V02'),
S('K2 · fark', 'zor', 'görsel', q(GR, "Hangi işlemde tahmin gerçek sonuçtan küçüktür?"),
  '41 × 6', [('29 × 3', '90 > 87.'), ('68 × 4', '280 > 272.'), ('Hiçbirinde', '240 < 246.')], '240 < 246.', gorsel='V10'),
S('K2 · fark', 'orta', 'görsel', q(GR, "Tahmin ile gerçek sonuç arasındaki fark en büyük olan işlem hangisidir?"),
  '68 × 4', [('29 × 3', 'Fark 3.'), ('41 × 6', 'Fark 6.'), ('Hepsi eşit', '3, 6, 8.')], 'Fark 8.', gorsel='V10'),
S('K2 · fark', 'orta', 'görsel', q(GR, "29 × 3 için tahmin ile gerçek sonuç arasındaki fark kaçtır?"),
  '3', [('7', '90 − 87.'), ('13', '90 − 87.'), ('87', 'Gerçek sonuç.')], '90 − 87.', gorsel='V10'),
S('K2 · fark', 'zor', 'görsel', q(GR, "Üç işlemin tahminlerinin toplamı ile gerçek sonuçlarının toplamı arasındaki fark kaçtır?"),
  '5', [('17', '610 − 605.'), ('0', '610 ≠ 605.'), ('15', '610 − 605 = 5.')], '610 − 605.', gorsel='V10'),
S('K2 · fark', 'orta', 'metin', "<b>" + Y + "22 × 8 işleminin tahmini ile gerçek sonucu arasındaki fark kaçtır?</b>",
  '16', [('2', '176 − 160.'), ('6', '176 − 160.'), ('24', '176 − 160 = 16.')], '176 − 160.'),
# K4 tablo
S('K4 · tablo', 'kolay', 'görsel', q(TB, "23 × 4 satırının \"Tahmin\" hücresine hangi sayı yazılmalıdır?"),
  '80', [('92', 'Gerçek.'), ('100', '20 × 4.'), ('27', 'Çarpılır.')], '20 × 4.', gorsel='V04'),
S('K4 · tablo', 'orta', 'görsel', q(TB, "67 × 8 satırının \"Sonuç\" hücresine hangi sayı yazılmalıdır?"),
  '536', [('560', 'Tahmin.'), ('486', '67 × 8 = 536.'), ('546', '67 × 8 = 536.')], '67 × 8.', gorsel='V04'),
S('K4 · tablo', 'orta', 'görsel', q(TB, "91 × 5 satırının \"Tahmin\" hücresine hangi sayı yazılmalıdır?"),
  '450', [('455', 'Gerçek.'), ('500', '90 × 5.'), ('96', 'Çarpılır.')], '90 × 5.', gorsel='V04'),
S('K4 · tablo', 'zor', 'görsel', q(TB, "Tablodaki hangi işlemde tahmin gerçek sonuca en yakındır?"),
  '91 × 5', [('23 × 4', 'Fark 12.'), ('67 × 8', 'Fark 24.'), ('Üçünde de fark aynıdır.', '12, 24, 5.')], 'Fark 5.', gorsel='V04'),
# K5 aralık
S('K5 · aralık', 'orta', 'görsel', q(AR, "57 × 8 işleminin sonucu hangi renkli aralıktadır?"),
  '400-500', [('300-400', '456.'), ('500-600', '456 < 500.'), ('Hiçbiri', '456.')], '57 × 8 = 456.', gorsel='V06'),
S('K5 · aralık', 'kolay', 'görsel', q(AR, "57 × 8 için en yakın onluğa yuvarlanarak yapılan tahmin kaçtır?"),
  '480', [('400', '60 × 8.'), ('456', 'Gerçek.'), ('65', 'Çarpılır.')], '60 × 8.', gorsel='V06'),
S('K5 · aralık', 'zor', 'görsel', q(AR, "Karttaki 57 yerine 67 yazılırsa sonuç hangi aralıkta olur?"),
  '500-600', [('400-500', '536.'), ('300-400', '536.'), ('600-700', '536 < 600.')], '67 × 8 = 536.', gorsel='V06'),
S('K5 · aralık', 'orta', 'metin', "<b>Hangi çarpımın sonucu 200 ile 300 arasındadır?</b>",
  '42 × 6', [('28 × 6', '168.'), ('53 × 6', '318.'), ('19 × 9', '171.')], '252.'),
S('K5 · aralık', 'zor', 'metin', "<b>6 ile çarpımı 300'e en yakın olan sayı hangisidir?</b>",
  '51', [('46', '276.'), ('55', '330.'), ('45', '270.')], '306; fark 6.'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(KR, "72 × 9 için doğru tahmin kaçtır?"),
  '630', [('6300', '72 → 70.'), ('720', '70 × 9 = 630.'), ('648', 'Gerçek.')], '70 × 9.', gorsel='V05'),
S('K6 · hata', 'orta', 'görsel', q(KR, "Kerem'in hatası nedir?"),
  '72\'yi 700\'e yuvarlamıştır.', [('9\'u 10\'a yuvarlamıştır.', '700 × 9 = 6300.'), ('72\'yi 80\'e yuvarlamıştır.', '80 × 9 = 720.'), ('Toplama yapmıştır.', '81 olurdu.')], '700 × 9 = 6300.', gorsel='V05'),
S('K6 · hata', 'zor', 'görsel', q(KR, "72 × 9 işleminin gerçek sonucu, doğru tahminden kaç fazladır?"),
  '18', [('8', '648 − 630.'), ('2', '648 − 630.'), ('5652', 'Doğru tahmin 630.')], '648 − 630.', gorsel='V05'),
S('K6 · hata', 'orta', 'metin', "<b>Ela 38 × 5 için \"30 × 5 = 150\" diye tahmin etti. En yakın onluğa yuvarlamada doğru tahmin kaçtır?</b>",
  '200', [('150', '38 → 40.'), ('190', 'Gerçek.'), ('250', '40 × 5.')], '40 × 5.'),
# K7 kıyas
S('K7 · kıyas', 'kolay', 'görsel', q(IK, "34 × 7 işleminin gerçek sonucu kaçtır?"),
  '238', [('210', 'Ayşe\'nin tahmini.'), ('245', 'Yusuf\'un tahmini.'), ('218', '34 × 7 = 238.')], '238.', gorsel='V07'),
S('K7 · kıyas', 'orta', 'görsel', q(IK, "Kimin tahmini gerçek sonuca daha yakındır?"),
  'Yusuf', [('Ayşe', 'Fark 28.'), ('İkisi eşit uzaklıkta', '28 ve 7.'), ('Hiçbiri yaklaşamamış', 'Yusuf 7 uzak.')], '245 − 238 = 7.', gorsel='V07'),
S('K7 · kıyas', 'zor', 'görsel', q(IK, "Ayşe 34'ü en yakın onluğa yuvarladı. Yusuf ise 34'ü hangi sayı olarak alıp 7 ile çarptı?"),
  '35', [('30', 'Ayşe\'nin.'), ('40', '280 olurdu.'), ('34', '238 olurdu.')], '35 × 7 = 245.', gorsel='V07'),
S('K7 · kıyas', 'zor', 'görsel', q(HD, "Gerçek sonucu hedefe (400'e) en yakın olan kart hangisidir?"),
  '52 × 8', [('61 × 7', '427, fark 27.'), ('38 × 9', '342.'), ('47 × 6', '282.')], '416, fark 16.', gorsel='V09'),
S('K7 · kıyas', 'orta', 'görsel', q(HD, "Hangi kartın en yakın onluğa yuvarlanarak yapılan tahmini tam 400'dür?"),
  '52 × 8', [('38 × 9', '360.'), ('47 × 6', '300.'), ('61 × 7', '420.')], '50 × 8.', gorsel='V09'),
S('K7 · kıyas', 'kolay', 'görsel', q(HD, "Hangi kartın sonucu 300'den küçüktür?"),
  '47 × 6', [('52 × 8', '416.'), ('61 × 7', '427.'), ('38 × 9', '342.')], '47 × 6 = 282.', gorsel='V09'),
# K8 problem (yeter mi)
S('K8 · problem', 'kolay', 'görsel', q(KN, "7 sandviçin fiyatı en yakın onluğa yuvarlanarak tahmin edilirse kaç lira olur?"),
  '280', [('210', '40 × 7.'), ('266', 'Gerçek.'), ('350', '40 × 7.')], '40 × 7.', gorsel='V03'),
S('K8 · problem', 'orta', 'görsel', q(KN, "Ece'nin parası 7 sandviçe yeter mi?"),
  'Yeter; 34 ₺ artar.', [('Yetmez; 34 ₺ eksik kalır.', '266 < 300.'), ('Yeter; 20 ₺ artar.', 'Bu tahminle.'), ('Tam yeter, para artmaz.', '300 − 266.')], '300 − 266 = 34.', gorsel='V03'),
S('K8 · problem', 'zor', 'görsel', q(KN, "Ece 7 yerine 8 sandviç almak isterse parası yeter mi?"),
  'Yetmez; 4 ₺ eksik kalır.', [('Yeter; 4 ₺ artar.', '304 > 300.'), ('Yeter; 20 ₺ artar.', '304.'), ('Yetmez; 38 ₺ eksik kalır.', '304 − 300.')], '38 × 8 = 304.', gorsel='V03'),
S('K8 · problem', 'kolay', 'görsel', q(GZ, "Servislerdeki koltuk sayısı en yakın onluğa yuvarlanarak tahmin edilirse kaç olur?"),
  '300', [('240', '50 × 6.'), ('294', 'Gerçek.'), ('55', 'Çarpılır.')], '50 × 6.', gorsel='V08'),
S('K8 · problem', 'orta', 'görsel', q(GZ, "Servislerde gerçekte kaç koltuk vardır?"),
  '294', [('284', '49 × 6.'), ('300', 'Tahmin.'), ('254', '49 × 6 = 294.')], '49 × 6.', gorsel='V08'),
S('K8 · problem', 'zor', 'görsel', q(GZ, "Bütün öğrenciler oturduktan sonra kaç koltuk boş kalır?"),
  '14', [('20', 'Bu tahminle.'), ('4', '294 − 280.'), ('24', '294 − 280.')], '294 − 280.', gorsel='V08'),
S('K8 · problem', 'kolay', 'metin', "<b>Bir kalem 19 ₺'dir. 5 kalemin fiyatı en yakın onluğa yuvarlanarak tahmin edilirse kaç lira olur?</b>",
  '100', [('95', 'Gerçek.'), ('50', '20 × 5.'), ('24', 'Çarpılır.')], '20 × 5.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir kutuda 42 bilye var. 9 kutudaki bilyeler için tahmin ve gerçek sonuç hangisinde doğru verilmiştir?</b>",
  'Tahmin 360; gerçek 378', [('Tahmin 400; gerçek 378', '40 × 9 = 360.'), ('Tahmin 360; gerçek 368', '42 × 9 = 378.'), ('Tahmin 450; gerçek 378', '40 × 9.')], '40 × 9; 42 × 9.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir bahçıvan her sıraya 28 fide dikecek. 300 fidesi var. Tahmine göre 9 sıra yeter gibi görünüyor. Gerçekte 9 sıra için kaç fide eksik kalır?</b>",
  'Eksik kalmaz; 48 fide artar.', [('12 fide eksik kalır.', '252 < 300.'), ('48 fide eksik kalır.', 'Artar.'), ('Eksik kalmaz; 30 fide artar.', '300 − 252 = 48.')], '28 × 9 = 252.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'metin', "<b>Hangisinin en yakın onluğa yuvarlanarak yapılan tahmini 200 <u>değildir</u>?</b>",
  '46 × 5', [('41 × 5', '40 × 5.'), ('38 × 5', '40 × 5.'), ('44 × 5', '40 × 5.')], '46 → 50; 250.'),
S('K3 · olumsuz', 'zor', 'görsel', q(AR, "57 × 8 için hangisi <u>doğru değildir</u>?"),
  'Sonuç 500\'den büyüktür.', [('Tahmin 480\'dir.', '60 × 8.'), ('Sonuç 456\'dır.', 'Doğru.'), ('Tahmin sonuçtan büyüktür.', '480 > 456.')], '456 < 500.', gorsel='V06'),
S('K1 · yuvarla-çarp', 'kolay', 'görsel', q(YC, "48 sayısı en yakın onluğa yuvarlanınca hangi sayı olur?"),
  '50', [('40', '48, 50\'ye yakın.'), ('45', 'Onluğa yuvarlanır.'), ('100', 'Onluğa.')], '50.', gorsel='V01'),
S('K2 · fark', 'kolay', 'görsel', q(SD, "Mavi nokta hangi sayıyı gösterir?"),
  '288', [('300', 'Turuncu.'), ('280', 'Mavi 288.'), ('290', 'Mavi 288.')], '288.', gorsel='V02'),
S('K1 · yuvarla-çarp', 'kolay', 'metin', "<b>" + Y + "53 × 2 işleminin sonucu yaklaşık kaçtır?</b>",
  '100', [('106', 'Gerçek.'), ('120', '50 × 2.'), ('55', 'Çarpılır.')], '50 × 2.'),
S('K5 · aralık', 'zor', 'metin', "<b>▢7 × 4 işleminin sonucu 350 ile 400 arasındadır. ▢ yerine hangi rakam yazılmalıdır?</b>",
  '9', [('6', '67 × 4 = 268.'), ('7', '77 × 4 = 308.'), ('8', '87 × 4 = 348.')], '97 × 4 = 388.'),

S('K2 · fark', 'zor', 'metin', "<b>Bir kitap 27 ₺'dir. 8 kitabın fiyatı en yakın onluğa yuvarlanarak tahmin ediliyor. Tahmin ile gerçek fiyat arasındaki fark kaç liradır?</b>",
  '24', [('3', 'Her kitapta 3 ₺, 8 kitapta 24 ₺.'), ('16', '240 − 216.'), ('216', 'Gerçek fiyat.')], '240 − 216.'),
]
O_ = [
O('yuvarla', 'kolay', YC, [("Kutuları doldur.", 2, '300 ve 288', 'Her doğru 1 p.'), ("Farkı bul.", 2, '12', 'Doğru 2 p.')], gorsel='V01'),
O('doğru', 'kolay', SD, [("Kutuyu doldur.", 2, '12', 'Doğru 2 p.'), ("Tahmin büyük mü küçük mü? Açıkla.", 2, 'Büyük; 48 yukarı yuvarlandı.', 'Uygun 2 p.')], gorsel='V02'),
O('kantin', 'kolay', KN, [("Tahmini yaz.", 2, '280', 'Doğru 2 p.'), ("Para yeter mi? Gerçek sonuçla göster.", 2, '266; yeter, 34 ₺ artar.', 'Uygun 2 p.')], gorsel='V03'),
O('tablo', 'kolay', TB, [("Tahmin sütununu doldur.", 3, '80, 560, 450', 'Her doğru 1 p.'), ("En yakın tahmini seç.", 1, '91 × 5', 'Doğru 1 p.')], gorsel='V04'),
O('Kerem', 'orta', KR, [("Hatayı açıkla.", 2, '72\'yi 700 aldı.', 'Uygun 2 p.'), ("Doğru tahmini ve gerçek sonucu yaz.", 2, '630; 648', 'Her doğru 1 p.')], gorsel='V05'),
O('aralık', 'orta', AR, [("Tahmini yaz.", 2, '480', 'Doğru 2 p.'), ("Sonucun aralığını bul.", 2, '456; 400-500', 'Uygun 2 p.')], gorsel='V06'),
O('iki tahmin', 'kolay', IK, [("Gerçek sonucu bul.", 2, '238', 'Doğru 2 p.'), ("Hangi tahmin yakın? Açıkla.", 2, 'Yusuf; fark 7', 'Uygun 2 p.')], gorsel='V07'),
O('servis', 'orta', GZ, [("Koltukları tahmin et.", 2, '300', 'Doğru 2 p.'), ("Gerçekte yeter mi?", 2, '294; yeter, 14 boş', 'Uygun 2 p.')], gorsel='V08'),
O('hedef', 'orta', HD, [("Her kartın tahminini yaz.", 2, '360, 400, 300, 420', 'Yarısı 1 p.'), ("Hedefe en yakın kartı seç.", 2, '52 × 8', 'Doğru 2 p.')], gorsel='V09'),
O('grafik', 'orta', GR, [("Her işlemdeki farkı yaz.", 3, '3, 6, 8', 'Her doğru 1 p.'), ("En iyi tahmini seç.", 1, '29 × 3', 'Doğru 1 p.')], gorsel='V10'),
O('pazar', 'zor', "Bir manav 9 kasa elma aldı; her kasa 33 kg. Arabası en çok 300 kg taşıyor.", [("Tahmin et.", 2, '270', 'Doğru 2 p.'), ("Gerçek sonucu bul; araba taşır mı?", 2, '297; taşır', 'Uygun 2 p.')]),
O('karşılaştır', 'zor', "A: 58 × 4, B: 62 × 4", [("İkisinin tahminini yaz.", 2, '240 ve 240', 'Her doğru 1 p.'), ("Gerçek sonuçları bul; hangisi tahmine yakın?", 2, '232 ve 248; ikisi de 8 uzak', 'Uygun 2 p.')]),
O('bilet', 'zor', "Bir sinema bileti 45 ₺. Bir aile 6 bilet alacak; 250 ₺'si var.", [("Tahmin et ve yorumla.", 2, '50 × 6 = 300', 'Uygun 2 p.'), ("Gerçek fiyatı bul; para yeter mi?", 2, '270; yetmez, 20 ₺ eksik', 'Uygun 2 p.')]),
O('kural', 'zor', "Can, 25 × 8 için 30 × 8 = 240 tahmin etti.", [("Doğru yuvarlamayı açıkla.", 2, '25 en yakın onluğa yuvarlanınca 30 olur.', 'Uygun 2 p.'), ("Gerçek sonucu ve farkı bul.", 2, '200; 40', 'Her doğru 1 p.')]),
O('üret', 'zor', "Tahmini 350 olan bir çarpma işlemi yazılacak.", [("İki basamaklı × bir basamaklı bir örnek yaz.", 2, 'ör. 48 × 7', 'Uygun 2 p.'), ("Gerçek sonucu bul.", 2, 'ör. 336', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.4.5', cikti="En çok iki basamaklı bir doğal sayı ile bir basamaklı bir doğal sayının çarpımını tahmin eder ve tahminini işlem sonucu ile karşılaştırır.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Çarpma işlemi', T=T, O_=O_, seed=41145,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Çarpımı tahmin etme ve karşılaştırma; yuvarla-çarp, sayı doğrusu, para yeter mi, aralık, iki tahmin, grafik. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.4.5).")
