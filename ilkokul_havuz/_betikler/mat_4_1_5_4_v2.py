# M.4.1.5.4 Bölmede tahmin · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
UY = "Kartta 476 ÷ 7 yazıyor. Ok, 476'ya yakın ve 7'ye kolay bölünen 490 ÷ 7 kartına gidiyor. Altta \"≈\" ve \"=\" kutuları boş."
SD = "Sayı doğrusu 60'tan 80'e kadar birer birer bölünmüş. gerçek sonuç 68 mavi, tahmin 70 turuncu noktayla gösterilmiş; iki nokta arasındaki çift oklu kutu boş."
PY = "Parkta 4 çocuk var. \"396 ₺\" kartındaki para çocuklara eşit paylaştırılacak. \"Kişi başı ≈\" kutusu boş."
TB = "Tabloda 245 ÷ 5, 568 ÷ 8 ve 1215 ÷ 3 işlemleri var. \"Tahmin (≈)\" ve \"Sonuç (=)\" sütunlarındaki altı hücre boş. Tahminde bölünen, bölene kolay bölünen en yakın sayıya (250, 560, 1200) çevriliyor."
KR = "Kerem tahtaya \"3150 ÷ 6 ≈ 50\" yazmış. Yanındaki konuşma balonu boş."
AR = "Sayı doğrusu 0'dan 1000'e kadar yüzer yüzer bölünmüş. 300-400, 400-500 ve 500-600 arası üç farklı renkte boyanmış. Üstte 2856 ÷ 7 kartı var."
IK = "Kartta 632 ÷ 8 yazıyor. Ayşe \"≈ 80\", Yusuf \"≈ 60\" diye tahmin etmiş. Sonuç kutusu boş."
OT = "Okul bahçesinde \"342 öğrenci\" kartı ve \"48 koltuklu otobüs\" kartı var. \"≈\" kutusu boş."
HD = "Hedef kartında \"≈ 50\" yazıyor. Altında dört bölme kartı var: 248 ÷ 5, 423 ÷ 6, 361 ÷ 9 ve 510 ÷ 2."
GR = "Sütun grafiğinde üç işlem için turuncu (tahmin) ve mavi (gerçek sonuç) sütunlar var: 184 ÷ 4 için 50 ve 46; 279 ÷ 9 için 30 ve 31; 413 ÷ 7 için 60 ve 59."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 uyumlu sayı
S('K1 · uyumlu sayı', 'kolay', 'görsel', q(UY, "\"≈\" kutusuna hangi sayı yazılmalıdır?"), '70', [('60', '490 ÷ 7 = 70.'), ('68', 'Gerçek sonuç.'), ('80', '560 ÷ 7.')], '490 ÷ 7 = 70.', gorsel='V01'),
S('K1 · uyumlu sayı', 'orta', 'görsel', q(UY, "\"=\" kutusuna, yani gerçek sonuca hangi sayı yazılmalıdır?"), '68', [('70', 'Tahmin.'), ('67', '469.'), ('78', '546.')], '68 × 7 = 476.', gorsel='V01'),
S('K1 · uyumlu sayı', 'orta', 'görsel', q(UY, "Tahminde 476 yerine neden 490 seçilmiştir?"), '476\'ya yakın ve 7\'ye kalansız bölündüğü için.', [('476\'dan küçük olduğu için.', 'Büyük.'), ('Çift sayı olduğu için.', 'Bölünebilirlik.'), ('500\'e en yakın sayı olduğu için.', 'Bölünebilirlik.')], '49 = 7 × 7.', gorsel='V01'),
S('K1 · uyumlu sayı', 'kolay', 'metin', "<b>283 ÷ 4 işleminin sonucunu tahmin etmek için 283 yerine 280 alınırsa tahmin kaç olur?</b>", '70', [('7', '280 ÷ 4.'), ('60', '240 ÷ 4.'), ('80', '320 ÷ 4.')], '280 ÷ 4 = 70.'),
S('K1 · uyumlu sayı', 'orta', 'metin', "<b>Hangisi 538 ÷ 6 işleminin tahmini için en uygun işlemdir?</b>", '540 ÷ 6', [('500 ÷ 6', '6\'ya kalansız bölünmez.'), ('538 ÷ 10', 'Bölen değişmez.'), ('600 ÷ 6', 'Uzak.')], '540 = 6 × 90.'),
S('K1 · uyumlu sayı', 'zor', 'metin', "<b>Bir bölme işleminin tahmini 720 ÷ 8 = 90 ile yapılmıştır. Bölünen hangisi olabilir?</b>", '716', [('760', '760 ÷ 8 için 800 değil 760 uygun.'), ('640', '640 ÷ 8 = 80.'), ('680', '680 ÷ 8 = 85.')], '716 ≈ 720.'),
S('K1 · uyumlu sayı', 'kolay', 'görsel', q(PY, "Kişi başına düşen paranın tahmini kaç liradır?"), '100', [('10', '400 ÷ 4.'), ('99', 'Gerçek.'), ('400', 'Bölünür.')], '400 ÷ 4.', gorsel='V03'),
S('K1 · uyumlu sayı', 'orta', 'görsel', q(PY, "Her çocuğa gerçekte kaç lira düşer?"), '99', [('100', 'Tahmin.'), ('94', '376.'), ('89', '356.')], '396 ÷ 4.', gorsel='V03'),
S('K1 · uyumlu sayı', 'zor', 'görsel', q(PY, "Paraya 404 ₺ eklenir ve hepsi 4 çocuğa paylaştırılırsa kişi başı kaç lira düşer?"), '200', [('100', 'Toplam 800.'), ('101', '404 ÷ 4.'), ('199', '796 ÷ 4.')], '800 ÷ 4.', gorsel='V03'),
# K2 fark
S('K2 · fark', 'kolay', 'görsel', q(SD, "Çift oklu kutuya, yani tahmin ile gerçek sonuç arasındaki farka hangi sayı yazılmalıdır?"), '2', [('8', '70 − 68.'), ('12', '70 − 68.'), ('10', '70 − 68.')], '70 − 68.', gorsel='V02'),
S('K2 · fark', 'orta', 'görsel', q(SD, "Tahmin gerçek sonuca göre nasıldır?"), '2 fazladır.', [('2 eksiktir.', '70 > 68.'), ('Eşittir.', 'Fark 2.'), ('10 fazladır.', 'Fark 2.')], '70 − 68.', gorsel='V02'),
S('K2 · fark', 'zor', 'görsel', q(SD, "Gerçek sonuç, tahminden 2 fazla olsaydı mavi nokta hangi sayıyı gösterirdi?"), '72', [('68', 'Şimdiki.'), ('70', 'Tahmin.'), ('66', '2 eksik.')], '70 + 2.', gorsel='V02'),
S('K2 · fark', 'kolay', 'görsel', q(GR, "279 ÷ 9 için gerçek sonuç kaçtır?"), '31', [('30', 'Tahmin.'), ('29', '261.'), ('39', '351.')], '279 ÷ 9.', gorsel='V10'),
S('K2 · fark', 'orta', 'görsel', q(GR, "Tahmin ile gerçek sonuç arasındaki fark en büyük olan işlem hangisidir?"), '184 ÷ 4', [('279 ÷ 9', 'Fark 1.'), ('413 ÷ 7', 'Fark 1.'), ('Hepsi eşit', '4, 1, 1.')], 'Fark 4.', gorsel='V10'),
S('K2 · fark', 'zor', 'görsel', q(GR, "Hangi işlemde tahmin gerçek sonuçtan küçüktür?"), '279 ÷ 9', [('184 ÷ 4', '50 > 46.'), ('413 ÷ 7', '60 > 59.'), ('Hiçbirinde', '30 < 31.')], '30 < 31.', gorsel='V10'),
S('K2 · fark', 'zor', 'görsel', q(GR, "Üç tahminin toplamı ile üç gerçek sonucun toplamı arasındaki fark kaçtır?"), '4', [('6', '140 − 136.'), ('2', '140 − 136.'), ('0', '140 ≠ 136.')], '140 − 136.', gorsel='V10'),
# K4 tablo
S('K4 · tablo', 'kolay', 'görsel', q(TB, "245 ÷ 5 satırının \"Tahmin\" hücresine hangi sayı yazılmalıdır?"), '50', [('49', 'Gerçek.'), ('40', '200 ÷ 5.'), ('60', '300 ÷ 5.')], '250 ÷ 5.', gorsel='V04'),
S('K4 · tablo', 'orta', 'görsel', q(TB, "568 ÷ 8 satırının \"Sonuç\" hücresine hangi sayı yazılmalıdır?"), '71', [('70', 'Tahmin.'), ('61', '488.'), ('81', '648.')], '568 ÷ 8.', gorsel='V04'),
S('K4 · tablo', 'orta', 'görsel', q(TB, "1215 ÷ 3 satırının \"Tahmin\" hücresine hangi sayı yazılmalıdır?"), '400', [('405', 'Gerçek.'), ('40', '1200 ÷ 3.'), ('300', '900 ÷ 3.')], '1200 ÷ 3.', gorsel='V04'),
S('K4 · tablo', 'zor', 'görsel', q(TB, "Tablodaki hangi işlemde tahmin ile gerçek sonuç arasındaki fark en büyüktür?"), '1215 ÷ 3', [('245 ÷ 5', 'Fark 1.'), ('568 ÷ 8', 'Fark 1.'), ('Üçünde de fark aynıdır.', '1, 1, 5.')], '405 − 400 = 5.', gorsel='V04'),
# K5 aralık
S('K5 · aralık', 'kolay', 'görsel', q(AR, "2856 ÷ 7 işleminin sonucu hangi renkli aralıktadır?"), '400-500', [('300-400', '408.'), ('500-600', '408 < 500.'), ('Hiçbiri', '408.')], '2856 ÷ 7 = 408.', gorsel='V06'),
S('K5 · aralık', 'orta', 'görsel', q(AR, "2856 yerine kolay bölünen 2800 alınırsa tahmin kaç olur?"), '400', [('40', '2800 ÷ 7.'), ('408', 'Gerçek.'), ('500', '3500 ÷ 7.')], '2800 ÷ 7.', gorsel='V06'),
S('K5 · aralık', 'zor', 'görsel', q(AR, "Kartta 2856 yerine 3920 yazsaydı sonuç hangi aralıkta olurdu?"), '500-600', [('400-500', '560.'), ('300-400', '560.'), ('Hiçbiri', '560.')], '3920 ÷ 7 = 560.', gorsel='V06'),
S('K5 · aralık', 'orta', 'metin', "<b>Hangi bölme işleminin sonucu 50 ile 60 arasındadır?</b>", '424 ÷ 8', [('376 ÷ 8', '47.'), ('488 ÷ 8', '61.'), ('392 ÷ 8', '49.')], '53.'),
S('K5 · aralık', 'zor', 'metin', "<b>▢92 ÷ 4 işleminin sonucu 70 ile 80 arasındadır. ▢ yerine hangi rakam yazılmalıdır?</b>", '2', [('1', '192 ÷ 4 = 48.'), ('3', '392 ÷ 4 = 98.'), ('4', '492 ÷ 4 = 123.')], '292 ÷ 4 = 73.'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(KR, "3150 yerine 3000 alınırsa doğru tahmin kaç olur?"), '500', [('50', 'Bir sıfır eksik.'), ('5000', 'Fazla.'), ('525', 'Gerçek.')], '3000 ÷ 6.', gorsel='V05'),
S('K6 · hata', 'orta', 'görsel', q(KR, "Kerem'in hatası nedir?"), 'Bölümün basamak sayısını eksik bulmuştur.', [('Bölüneni çok büyük almıştır.', 'Sıfır eksik.'), ('Bölme yerine çarpma yapmıştır.', 'Bölmüş.'), ('Hata yapmamıştır.', '50 çok küçük.')], '3000 ÷ 6 = 500.', gorsel='V05'),
S('K6 · hata', 'zor', 'görsel', q(KR, "3150 ÷ 6 işleminin gerçek sonucu, doğru tahminden kaç fazladır?"), '25', [('15', '525 − 500.'), ('475', '525 − 50.'), ('5', '525 − 500.')], '525 − 500.', gorsel='V05'),
S('K6 · hata', 'orta', 'metin', "<b>Ela 812 ÷ 9 için \"810 ÷ 9 ≈ 9\" yazdı. Doğru tahmin kaçtır?</b>", '90', [('9', 'Sıfır eksik.'), ('900', 'Fazla.'), ('80', '720 ÷ 9.')], '810 ÷ 9 = 90.'),
# K7 kıyas
S('K7 · kıyas', 'kolay', 'görsel', q(IK, "632 ÷ 8 işleminin gerçek sonucu kaçtır?"), '79', [('80', 'Ayşe\'nin tahmini.'), ('60', 'Yusuf\'un tahmini.'), ('69', '552.')], '79 × 8 = 632.', gorsel='V07'),
S('K7 · kıyas', 'orta', 'görsel', q(IK, "Kimin tahmini gerçek sonuca daha yakındır?"), 'Ayşe', [('Yusuf', 'Fark 19.'), ('İkisi eşit uzaklıkta', '1 ve 19.'), ('Hiçbiri yaklaşamamış', 'Ayşe 1 uzak.')], '80 − 79 = 1.', gorsel='V07'),
S('K7 · kıyas', 'zor', 'görsel', q(IK, "Ayşe tahmininde 632 yerine hangi sayıyı kullanmış olabilir?"), '640', [('600', '75.'), ('630', '8\'e kalansız bölünmez.'), ('480', '60.')], '640 ÷ 8 = 80.', gorsel='V07'),
S('K7 · kıyas', 'orta', 'görsel', q(HD, "Hangi kartın tahmini sonucu hedefe (≈ 50) en yakındır?"), '248 ÷ 5', [('423 ÷ 6', '≈ 70.'), ('361 ÷ 9', '≈ 40.'), ('510 ÷ 2', '≈ 255.')], '250 ÷ 5 = 50.', gorsel='V09'),
S('K7 · kıyas', 'kolay', 'görsel', q(HD, "Hangi kartın sonucu 100'den büyüktür?"), '510 ÷ 2', [('248 ÷ 5', '≈ 50.'), ('423 ÷ 6', '≈ 70.'), ('361 ÷ 9', '≈ 40.')], '255.', gorsel='V09'),
S('K7 · kıyas', 'zor', 'görsel', q(HD, "423 ÷ 6 için kolay bölünen 420 kullanılırsa tahmin kaç olur ve hedeften ne kadar uzaktır?"), '70; 20', [('70; 10', '70 − 50.'), ('60; 10', '420 ÷ 6 = 70.'), ('80; 30', '420 ÷ 6 = 70.')], '420 ÷ 6 = 70.', gorsel='V09'),
# K8 problem
S('K8 · problem', 'kolay', 'görsel', q(OT, "Öğrenci 350, koltuk 50 alınarak kaç otobüs gerektiği tahmin edilirse sonuç kaç olur?"), '7', [('6', '300 ÷ 50.'), ('8', '400 ÷ 50.'), ('70', '350 ÷ 5.')], '350 ÷ 50.', gorsel='V08'),
S('K8 · problem', 'orta', 'görsel', q(OT, "342 ÷ 48 işleminin bölümü ve kalanı nedir?"), 'Bölüm 7, kalan 6', [('Bölüm 7, kalan 0', '336.'), ('Bölüm 6, kalan 54', 'Kalan < 48.'), ('Bölüm 8, kalan 0', '384.')], '7 × 48 = 336.', gorsel='V08'),
S('K8 · problem', 'zor', 'görsel', q(OT, "Bütün öğrencilerin gezi için otobüslere binebilmesi için en az kaç otobüs gerekir?"), '8', [('7', '6 kişi kalır.'), ('6', 'Az.'), ('9', '8 yeter.')], '7 kalan 6 → 8.', gorsel='V08'),
S('K8 · problem', 'kolay', 'metin', "<b>Bir kutu 9 ₺'dir. 362 ₺ ile yaklaşık kaç kutu alınabileceği 360 ÷ 9 ile tahmin edilirse sonuç kaç olur?</b>", '40', [('4', 'Sıfır eksik.'), ('400', 'Fazla.'), ('30', '270 ÷ 9.')], '360 ÷ 9.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir çiftçi 487 fideyi 7 sıraya eşit dikecek. 490 ÷ 7 ile yapılan tahmin ve gerçek bölüm hangisinde doğru verilmiştir?</b>", 'Tahmin 70; gerçek bölüm 69, kalan 4', [('Tahmin 70; gerçek bölüm 70', '7 × 70 = 490.'), ('Tahmin 60; gerçek bölüm 69, kalan 4', '490 ÷ 7.'), ('Tahmin 7; gerçek bölüm 69', 'Sıfır.')], '69 × 7 = 483.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir okul 1190 kitabı 6 sınıfa eşit dağıtacak. Tahmin 1200 ÷ 6 ile yapılıyor. Tahmin, gerçek bölümden kaç fazladır?</b>", '2', [('1', '198 kalan 2.'), ('10', '200 − 198.'), ('0', '200 ≠ 198.')], '1190 ÷ 6 = 198 kalan 2.'),
S('K8 · problem', 'kolay', 'metin', "<b>Bir yolculuk 418 km'dir. Araba saatte yaklaşık 80 km gidiyor. 400 ÷ 80 ile yolculuğun yaklaşık kaç saat süreceği tahmin edilirse sonuç kaç olur?</b>", '5', [('4', '320.'), ('6', '480.'), ('50', 'Sıfır.')], '400 ÷ 80.'),
S('K8 · problem', 'orta', 'metin', "<b>Elif 156 sayfalık kitabı her gün 8 sayfa okuyarak bitirecek. 160 ÷ 8 ile tahmin edilirse kitabı yaklaşık kaç günde bitirir?</b>", '20', [('2', 'Sıfır.'), ('19', 'Gerçek değil, tahmin.'), ('25', '200 ÷ 8.')], '160 ÷ 8.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir manav 634 kg elmayı 9 kg'lık kasalara koyacak. 630 ÷ 9 tahmini ile gerçek bölüm arasındaki fark kaçtır?</b>", '0', [('1', '70 kalan 4.'), ('4', 'Kalan.'), ('9', 'Bölen.')], '634 ÷ 9 = 70 kalan 4; tahmin 70.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'metin', "<b>Hangisi 357 ÷ 6 işleminin tahmini için uygun bir işlem <u>değildir</u>?</b>", '357 ÷ 10', [('360 ÷ 6', 'Uygun.'), ('354 ÷ 6', 'Yakın ve bölünür.'), ('366 ÷ 6', 'Yakın ve bölünür.')], 'Bölen değiştirilmez.'),
S('K3 · olumsuz', 'kolay', 'görsel', "<b>245 ÷ 5, 568 ÷ 8 ve 1215 ÷ 3 işlemleri 250 ÷ 5, 560 ÷ 8 ve 1200 ÷ 3 ile tahmin ediliyor. Hangisi bu tahminlerden biri <u>değildir</u>?</b>", '405', [('50', '245 ÷ 5.'), ('70', '568 ÷ 8.'), ('400', '1215 ÷ 3.')], '405 gerçek sonuç.'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangisinin tahmini 30 <u>değildir</u>? (Bölünen, bölene kolay bölünen en yakın onluğa çevriliyor.)</b>", '358 ÷ 9', [('148 ÷ 5', '150 ÷ 5 = 30.'), ('212 ÷ 7', '210 ÷ 7 = 30.'), ('238 ÷ 8', '240 ÷ 8 = 30.')], '360 ÷ 9 = 40.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi tahmin yaparken kullanılan bir sözcük <u>değildir</u>?</b>", 'Tam olarak', [('Yaklaşık', 'Tahmin.'), ('Aşağı yukarı', 'Tahmin.'), ('Tahminen', 'Tahmin.')], '"Tam olarak" kesin sonuçtur.'),
S('K2 · fark', 'kolay', 'görsel', q(SD, "Turuncu nokta hangi sayıyı gösterir?"), '70', [('68', 'Mavi.'), ('60', 'Başlangıç.'), ('80', 'Bitiş.')], 'Tahmin 70.', gorsel='V02'),
S('K1 · uyumlu sayı', 'zor', 'görsel', q(PY, "Çocuk sayısı 4 yerine 8 olsaydı kişi başı tahmin (400 ÷ 8) kaç lira olurdu?"), '50', [('100', '4 çocuk.'), ('49', 'Gerçek değil.'), ('200', '400 ÷ 2.')], '400 ÷ 8.', gorsel='V03'),
]
O_ = [
O('uyumlu', 'kolay', UY, [("Kutuları doldur.", 2, '70 ve 68', 'Her doğru 1 p.'), ("Farkı bul.", 2, '2', 'Doğru 2 p.')], gorsel='V01'),
O('doğru', 'kolay', SD, [("Kutuyu doldur.", 2, '2', 'Doğru 2 p.'), ("Tahmin neden büyük çıktı?", 2, '490 > 476 alındı.', 'Uygun 2 p.')], gorsel='V02'),
O('paylaşım', 'kolay', PY, [("Tahmini yaz.", 2, '100', 'Doğru 2 p.'), ("Gerçek sonucu bul.", 2, '99', 'Doğru 2 p.')], gorsel='V03'),
O('tablo', 'kolay', TB, [("Tahmin sütununu doldur.", 3, '50, 70, 400', 'Her doğru 1 p.'), ("En uzak tahmini seç.", 1, '1215 ÷ 3', 'Doğru 1 p.')], gorsel='V04'),
O('Kerem', 'kolay', KR, [("Hatayı açıkla.", 2, 'Bölüm üç basamaklı olmalı; 500.', 'Uygun 2 p.'), ("Gerçek sonucu yaz.", 2, '525', 'Doğru 2 p.')], gorsel='V05'),
O('aralık', 'orta', AR, [("Tahmini yaz.", 2, '400', 'Doğru 2 p.'), ("Gerçek sonucu ve aralığı yaz.", 2, '408; 400-500', 'Uygun 2 p.')], gorsel='V06'),
O('iki tahmin', 'orta', IK, [("Gerçek sonucu bul.", 2, '79', 'Doğru 2 p.'), ("Hangi tahmin yakın? Açıkla.", 2, 'Ayşe; fark 1', 'Uygun 2 p.')], gorsel='V07'),
O('otobüs', 'orta', OT, [("Tahmin et.", 2, '≈ 7', 'Doğru 2 p.'), ("Gerçekte kaç otobüs? Açıkla.", 2, '8; 6 kişi kalır', 'Uygun 2 p.')], gorsel='V08'),
O('hedef', 'orta', HD, [("Her kartın tahminini yaz.", 2, '50, 70, 40, 255', 'Yarısı 1 p.'), ("Hedefe en yakın kartı seç.", 2, '248 ÷ 5', 'Doğru 2 p.')], gorsel='V09'),
O('grafik', 'orta', GR, [("Farkları yaz.", 3, '4, 1, 1', 'Her doğru 1 p.'), ("En uzak tahmini seç.", 1, '184 ÷ 4', 'Doğru 1 p.')], gorsel='V10'),
O('kermes', 'zor', "Kermeste 1580 ₺ toplandı; 4 sınıfa eşit verilecek.", [("Tahmin et.", 2, '1600 ÷ 4 = 400', 'Uygun 2 p.'), ("Gerçek sonucu bul; farkı yaz.", 2, '395; 5', 'Her doğru 1 p.')]),
O('karşılaştır', 'zor', "A: 455 ÷ 5, B: 548 ÷ 6", [("Tahminleri yaz.", 2, '90 ve 90', 'Her doğru 1 p.'), ("Gerçek sonuçları bul; hangisi tahmine yakın?", 2, '91; 91 kalan 2 → ikisi de yakın', 'Uygun 2 p.')]),
O('kitap', 'zor', "Bir kitap 214 sayfa; Can her gün 7 sayfa okuyacak.", [("Tahmin et.", 2, '210 ÷ 7 = 30', 'Doğru 2 p.'), ("Gerçekte kaç günde biter?", 2, '31 (30 kalan 4)', 'Uygun 2 p.')]),
O('kural', 'zor', "Ela 389 ÷ 4 için \"400 ÷ 4 = 100\" tahmini yaptı, Can \"388 ÷ 4 = 97\" yaptı.", [("Gerçek sonucu bul.", 2, '97 kalan 1', 'Doğru 2 p.'), ("Hangi tahmin daha kullanışlı? Açıkla.", 2, 'Ela: zihinden kolay; Can: daha yakın', 'Uygun 2 p.')]),
O('üret', 'zor', "Tahmini 60 olan bir bölme işlemi yazılacak (üç basamaklı ÷ bir basamaklı).", [("Bir örnek yaz.", 2, 'ör. 362 ÷ 6', 'Uygun 2 p.'), ("Gerçek sonucu bul.", 2, 'ör. 60 kalan 2', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.5.4', cikti="Bir bölme işleminin sonucunu tahmin eder ve tahminini işlem sonucu ile karşılaştırır.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Bölme işlemi', T=T, O_=O_, seed=41154,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Bölmede tahmin; uyumlu sayı, sayı doğrusu, paylaşım, aralık, iki tahmin, otobüs, hedef, grafik. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.4).")
