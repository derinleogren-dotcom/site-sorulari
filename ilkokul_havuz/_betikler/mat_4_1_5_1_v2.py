# M.4.1.5.1 Üç basamaklı ÷ en çok iki basamaklı · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
SB = "Bölme şablonunda 384 ÷ 12 işlemi var. Bölüm ve ara adımların kutuları boş."
BL = "1 yüzlük, 4 onluk ve 4 birlik bloktan oluşan 144 sayısı var. Altında 12 boş tabak dizili."
KL = "Bölme şablonunda 250 ÷ 24 işlemi var. Bölüm kutuları ve kırmızı çerçeveli kalan kutusu boş."
TB = "Bölme tablosunun satır başlarında 300 ve 600, sütun başlarında 12, 15 ve 25 yazıyor. Altı hücre boş; her hücreye satırdaki sayının sütundaki sayıya bölümü yazılacak."
GZ = "Okul bahçesinde \"288 öğrenci\" kartı ve \"24 koltuklu servis\" kartı var. Sonuç kutusu boş."
AY = "Ayşe tahtaya \"540 ÷ 27 = 2\" yazmış. Yanındaki konuşma balonu boş."
SG = "Kartta 391 ÷ 17 = 23 yazıyor. Altında sağlama için 23 × 17 = ▢ yazılmış."
ER = "Rakam kartlarıyla 7▢8 ÷ 24 = 32 eşitliği kurulmuş. Kutu boş."
MK = "Makinenin üstünde ÷ 15 yazıyor. Birinci satırda girdi 225, çıktı kutusu boş; ikinci satırda girdi kutusu boş, çıktı 18."
VY = "Tabloda 15'lik (3 sıra, 5 sütun) dolu bir yumurta viyolü ve \"180 yumurta\" kartı var. Sonuç kutusu boş."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 şablon
S('K1 · şablon', 'kolay', 'görsel', q(SB, "İşlemin bölümü kaçtır?"), '32', [('23', 'Önce 38 ÷ 12 = 3.'), ('42', '38\'de 12, 3 kez var.'), ('320', 'Bölüm iki basamaklı.')], '384 ÷ 12 = 32.', gorsel='V01'),
S('K1 · şablon', 'orta', 'görsel', q(SB, "İlk adımda 38'in içinde 12 kaç kez vardır ve kaç artar?"), '3 kez, 2 artar', [('2 kez, 14 artar', '3 kez sığar.'), ('3 kez, 8 artar', '38 − 36 = 2.'), ('4 kez, 0 artar', '48 > 38.')], '3 × 12 = 36.', gorsel='V01'),
S('K1 · şablon', 'zor', 'görsel', q(SB, "Bölünen 384 yerine 396 olsaydı bölüm kaç olurdu?"), '33', [('32', '396 ÷ 12 = 33.'), ('34', '34 × 12 = 408.'), ('31', '31 × 12 = 372.')], '33 × 12 = 396.', gorsel='V01'),
S('K1 · şablon', 'kolay', 'metin', "<b>468 ÷ 13 işleminin bölümü kaçtır?</b>", '36', [('26', '26 × 13 = 338.'), ('34', '34 × 13 = 442.'), ('38', '38 × 13 = 494.')], '36 × 13 = 468.'),
S('K1 · şablon', 'orta', 'metin', "<b>672 ÷ 21 işleminin bölümü kaçtır?</b>", '32', [('22', '22 × 21 = 462.'), ('31', '31 × 21 = 651.'), ('42', 'Fazla.')], '32 × 21 = 672.'),
S('K1 · şablon', 'orta', 'metin', "<b>855 ÷ 45 işleminin bölümü kaçtır?</b>", '19', [('17', '765.'), ('18', '810.'), ('21', '945.')], '19 × 45 = 855.'),
# K2 bloklar/paylaştırma
S('K2 · paylaştırma', 'kolay', 'görsel', q(BL, "Bloklar 12 tabağa eşit paylaştırılırsa her tabağa kaç birim düşer?"), '12', [('11', '11 × 12 = 132.'), ('13', '13 × 12 = 156.'), ('14', '14 × 12 = 168.')], '144 ÷ 12.', gorsel='V02'),
S('K2 · paylaştırma', 'orta', 'görsel', q(BL, "Paylaştırmaya başlamadan önce yüzlük blok ne yapılmalıdır?"), '10 onluğa bozulmalıdır.', [('Bir tabağa konmalıdır.', 'Eşit olmaz.'), ('Kenara ayrılmalıdır.', 'Hepsi paylaştırılır.'), ('Bölmeye katılmamalıdır.', 'O da paylaştırılır.')], '1 yüzlük = 10 onluk.', gorsel='V02'),
S('K2 · paylaştırma', 'zor', 'görsel', q(BL, "Tabaklar 12 yerine 6 olsaydı her tabağa kaç birim düşerdi?"), '24', [('12', 'Tabak yarıya indi.'), ('6', '144 ÷ 6.'), ('36', '144 ÷ 6 = 24.')], '144 ÷ 6.', gorsel='V02'),
S('K2 · paylaştırma', 'kolay', 'görsel', q(GZ, "Bütün öğrenciler için kaç servis gerekir?"), '12', [('10', '240 kişi.'), ('14', '336 kişi.'), ('24', 'Koltuk sayısı.')], '288 ÷ 24.', gorsel='V05'),
S('K2 · paylaştırma', 'orta', 'görsel', q(GZ, "Servislerden biri bozulursa kalan servislerle kaç öğrenci taşınabilir?"), '264', [('288', 'Bir servis eksik.'), ('240', '11 × 24.'), ('276', '11 × 24 = 264.')], '11 × 24.', gorsel='V05'),
S('K2 · paylaştırma', 'zor', 'görsel', q(GZ, "Öğrenci sayısı 300 olsaydı kaç servis gerekirdi?"), '13', [('12', '12 servis 288 kişi taşır; 12 kişi kalır.'), ('14', '13 yeter.'), ('15', '13 yeter.')], '300 ÷ 24 = 12 kalan 12 → 13.', gorsel='V05'),
S('K2 · paylaştırma', 'kolay', 'görsel', q(VY, "Yumurtalar için kaç viyol gerekir?"), '12', [('15', 'Viyoldeki yumurta.'), ('10', '150.'), ('18', '270.')], '180 ÷ 15.', gorsel='V10'),
S('K2 · paylaştırma', 'orta', 'görsel', q(VY, "Viyoldeki bir sırada 5 yumurta var. 180 yumurta kaç sıra eder?"), '36', [('12', 'Bu viyol sayısı.'), ('60', '180 ÷ 3.'), ('30', '180 ÷ 5 = 36.')], '180 ÷ 5.', gorsel='V10'),
S('K2 · paylaştırma', 'zor', 'görsel', q(VY, "Yumurtaların 45'i kırıldı. Kalanlar kaç viyolü tam doldurur?"), '9', [('12', 'Kırıklar çıkarılır.'), ('3', 'Kırılan viyol.'), ('8', '135 ÷ 15 = 9.')], '135 ÷ 15.', gorsel='V10'),
S('K2 · paylaştırma', 'orta', 'metin', "<b>Bir fırın 336 simidi 16'şarlı torbalara koydu. Kaç torba doldu?</b>", '21', [('20', '320.'), ('22', '352.'), ('16', 'Torbadaki.')], '336 ÷ 16.'),
# K4 kalan
S('K4 · kalan', 'kolay', 'görsel', q(KL, "İşlemin bölümü kaçtır?"), '10', [('11', '11 × 24 = 264.'), ('9', '9 × 24 = 216; 34 kalır.'), ('1', 'Bölüm iki basamaklı.')], '10 × 24 = 240.', gorsel='V03'),
S('K4 · kalan', 'orta', 'görsel', q(KL, "Kırmızı çerçeveli kalan kutusuna hangi sayı yazılmalıdır?"), '10', [('1', '250 − 240.'), ('24', 'Kalan bölenden küçük.'), ('26', '250 − 240.')], '250 − 240 = 10.', gorsel='V03'),
S('K4 · kalan', 'zor', 'görsel', q(KL, "Bu işlemde kalan en çok kaç olabilirdi?"), '23', [('24', 'Kalan bölenden küçük.'), ('10', 'Bu bu işlemin kalanı.'), ('9', 'En çok 23.')], 'Kalan < 24.', gorsel='V03'),
S('K4 · kalan', 'zor', 'görsel', q(KL, "Bölünene en az kaç eklenirse bölme kalansız olur?"), '14', [('10', 'Kalan.'), ('24', '10 + 24 = 34.'), ('4', '264 − 250.')], '264 − 250.', gorsel='V03'),
S('K4 · kalan', 'orta', 'metin', "<b>500 ÷ 32 işleminin kalanı kaçtır?</b>", '20', [('15', 'Bölüm.'), ('12', '500 − 480.'), ('2', '500 − 480 = 20.')], '15 × 32 = 480.'),
S('K4 · kalan', 'zor', 'metin', "<b>Bir sayı 18'e bölündüğünde bölüm 25, kalan 7 oluyor. Bu sayı kaçtır?</b>", '457', [('450', 'Kalan eklenir.'), ('443', 'Kalan eklenir.'), ('475', '450 + 7.')], '18 × 25 + 7.'),
# K5 tablo
S('K5 · tablo', 'kolay', 'görsel', q(TB, "300 satırı ile 12 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '25', [('24', '288.'), ('20', '240.'), ('36', '432.')], '300 ÷ 12.', gorsel='V04'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "600 satırı ile 25 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '24', [('12', '300 ÷ 25.'), ('25', '625.'), ('40', '600 ÷ 15.')], '600 ÷ 25.', gorsel='V04'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "600 satırındaki üç hücreye yazılacak sayıların toplamı kaçtır?"), '114', [('57', '300 satırı.'), ('104', '50 + 40 + 24.'), ('90', '50 + 40 + 24.')], '50 + 40 + 24.', gorsel='V04'),
S('K5 · tablo', 'orta', 'görsel', "<b>300 ÷ 15 = 20 ise 600 ÷ 15 işleminin bölümü, 20'ye göre nasıldır?</b>", 'İki katına çıkar.', [('Yarısına iner.', '20 → 40.'), ('300 artar.', '20 → 40.'), ('Değişmez.', 'Değişir.')], '20 → 40.'),
S('K1 · şablon', 'kolay', 'görsel', q(SB, "İkinci adımda aşağı indirilen 4 ile oluşan 24'ün içinde 12 kaç kez vardır?"), '2', [('1', '2 × 12 = 24.'), ('3', '36.'), ('4', '48.')], '24 ÷ 12 = 2.', gorsel='V01'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(AY, "540 ÷ 27 işleminin doğru sonucu kaçtır?"), '20', [('2', 'Sıfır eksik.'), ('200', '5400.'), ('27', 'Bölen.')], '20 × 27 = 540.', gorsel='V06'),
S('K6 · hata', 'orta', 'görsel', q(AY, "Ayşe'nin hatası nedir?"), 'Bölümün birler basamağına 0 yazmayı unutmuştur.', [('Bölmeyi tersten yapmıştır.', '27 ÷ 540 değil.'), ('Bölümün onlar basamağını yanlış bulmuştur.', '2 doğru.'), ('Çarpma yapmıştır.', 'Bölme yapmış.')], '0 kalan basamakta 27 yok → 0.', gorsel='V06'),
S('K6 · hata', 'zor', 'görsel', q(AY, "Ayşe'nin sonucu ile 27'nin çarpımı, 540'tan kaç eksiktir?"), '486', [('54', '2 × 27 = 54.'), ('540', 'Fark.'), ('513', '540 − 54.')], '540 − 54.', gorsel='V06'),
S('K6 · hata', 'orta', 'metin', "<b>Can 624 ÷ 12 = 42 buldu. Sağlama yapınca 42 × 12 = 504 çıktı. Doğru bölüm kaçtır?</b>", '52', [('42', 'Sağlama tutmadı.'), ('62', '744.'), ('50', '600.')], '52 × 12 = 624.'),
# K7 sağlama/ters
S('K7 · sağlama', 'kolay', 'görsel', q(SG, "Kutuya hangi sayı yazılmalıdır?"), '391', [('381', '23 × 17.'), ('40', 'Toplanmaz.'), ('301', '23 × 17 = 391.')], '23 × 17.', gorsel='V07'),
S('K7 · sağlama', 'orta', 'görsel', q(SG, "Sağlama sonucunda bulunan sayı, bölme işleminin hangi terimine eşit olmalıdır?"), 'Bölünen', [('Bölen', '17.'), ('Bölüm', '23.'), ('Kalan', 'Kalan yok.')], '391.', gorsel='V07'),
S('K7 · sağlama', 'zor', 'görsel', q(SG, "Bölünen 391 yerine 400 olsaydı bölüm 23 olurdu. Kalan kaç olurdu?"), '9', [('17', '400 − 391.'), ('0', 'Kalan var.'), ('23', '400 − 391.')], '400 − 391.', gorsel='V07'),
S('K7 · sağlama', 'orta', 'görsel', q(ER, "Kutuya hangi rakam yazılmalıdır?"), '6', [('5', '758.'), ('7', '778.'), ('8', '788.')], '32 × 24 = 768.', gorsel='V08'),
S('K7 · sağlama', 'zor', 'görsel', q(ER, "Bölüm 32 yerine 31 olsaydı bölünen kaç olurdu?"), '744', [('768', 'Bölüm değişti.'), ('792', '33 × 24.'), ('734', '31 × 24 = 744.')], '31 × 24.', gorsel='V08'),
S('K7 · sağlama', 'kolay', 'görsel', q(ER, "Eşitliğin doğruluğunu kontrol etmek için hangi işlem yapılır?"), '32 × 24', [('32 + 24', 'Çarpma.'), ('32 − 24', 'Çarpma.'), ('768 + 24', 'Çarpma.')], 'Bölüm × bölen.', gorsel='V08'),
S('K7 · sağlama', 'orta', 'görsel', q(MK, "Birinci satırdaki çıktı kutusuna hangi sayı yazılmalıdır?"), '15', [('25', '375.'), ('12', '180.'), ('210', 'Çıkarma değil.')], '225 ÷ 15.', gorsel='V09'),
S('K7 · sağlama', 'zor', 'görsel', q(MK, "İkinci satırdaki girdi kutusuna hangi sayı yazılmalıdır?"), '270', [('33', 'Toplama değil.'), ('180', '12 × 15.'), ('250', '270.')], '18 × 15.', gorsel='V09'),
S('K7 · sağlama', 'kolay', 'görsel', q(MK, "Makineye 150 girerse çıktı kaç olur?"), '10', [('15', '225.'), ('135', 'Çıkarma değil.'), ('5', '75.')], '150 ÷ 15.', gorsel='V09'),
S('K7 · sağlama', 'kolay', 'metin', "<b>▢ ÷ 14 = 20 ise ▢ kaçtır?</b>", '280', [('34', 'Çarpılır.'), ('240', '280.'), ('140', '10 × 14.')], '20 × 14.'),
# K8 problem
S('K8 · problem', 'orta', 'metin', "<b>Bir kitap 192 sayfadır. Elif her gün 16 sayfa okursa kitabı kaç günde bitirir?</b>", '12', [('10', '160.'), ('16', 'Günlük.'), ('11', '176.')], '192 ÷ 16.'),
S('K8 · problem', 'zor', 'metin', "<b>430 kalem 25'erli kutulara konacak. Bütün kalemler için en az kaç kutu gerekir?</b>", '18', [('17', '425; 5 kalem kalır.'), ('16', '400.'), ('20', 'Fazla.')], '430 ÷ 25 = 17 kalan 5 → 18.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir çiftçi 920 ₺'lik fideyi 40 ₺'lik paketler hâlinde aldı. Paketlerin 5'ini komşusuna verdi. Kaç paketi kaldı?</b>", '18', [('23', 'Verilenler çıkarılır.'), ('28', 'Çıkarılır.'), ('13', '23 − 5.')], '23 − 5.'),
S('K8 · problem', 'kolay', 'metin', "<b>Bir sınıfta 96 sticker 32 öğrenciye eşit dağıtılacak. Her öğrenci kaç sticker alır?</b>", '3', [('2', '64.'), ('4', '128.'), ('64', 'Çıkarma.')], '96 ÷ 32.'),
S('K8 · problem', 'kolay', 'metin', "<b>Bir kutuda 11 kalem var. 165 kalem kaç kutu eder?</b>", '15', [('14', '154.'), ('16', '176.'), ('11', 'Kutudaki.')], '165 ÷ 11.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'görsel', q(TB, "Hangisi tablodaki hücrelerden birine yazılacak bir sayı <u>değildir</u>?"), '30', [('20', '300 ÷ 15.'), ('40', '600 ÷ 15.'), ('50', '600 ÷ 12.')], '25, 20, 12, 50, 40, 24.', gorsel='V04'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangisinin bölümü 15 <u>değildir</u>?</b>", '345 ÷ 25', [('180 ÷ 12', '15.'), ('225 ÷ 15', '15.'), ('330 ÷ 22', '15.')], '345 ÷ 25 = 13 kalan 20.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Bir bölme işleminde bölen 15'tir. Hangisi bu işlemin kalanı <u>olamaz</u>?</b>", '15', [('0', 'Olur.'), ('7', 'Olur.'), ('14', 'Olur.')], 'Kalan < 15.'),
S('K4 · kalan', 'zor', 'metin', "<b>Bir sayının 16'ya bölümünde bölüm 30 ve kalan en büyük olabilecek sayıdır. Bu sayı kaçtır?</b>", '495', [('480', 'Kalan eklenir.'), ('496', 'Kalan en çok 15.'), ('510', '480 + 15.')], '16 × 30 + 15.'),
]
O_ = [
O('şablon', 'kolay', SB, [("İşlemi şablonda yap.", 2, '32', 'Doğru 2 p.'), ("Sağlamasını yap.", 2, '32 × 12 = 384', 'Doğru 2 p.')], gorsel='V01'),
O('bloklar', 'kolay', BL, [("Her tabağa kaç düşer?", 2, '12', 'Doğru 2 p.'), ("Yüzlüğü nasıl paylaştırdığını açıkla.", 2, '10 onluğa bozdum.', 'Uygun 2 p.')], gorsel='V02'),
O('kalan', 'kolay', KL, [("Bölüm ve kalanı yaz.", 2, '10; 10', 'Her doğru 1 p.'), ("Kalanın bölenden küçük olduğunu göster.", 2, '10 < 24', 'Uygun 2 p.')], gorsel='V03'),
O('tablo', 'kolay', TB, [("Tabloyu doldur.", 3, '25, 20, 12, 50, 40, 24', 'İki hücre 1 p.'), ("Satırlar arasındaki ilişkiyi yaz.", 1, 'İki katı', 'Uygun 1 p.')], gorsel='V04'),
O('servis', 'kolay', GZ, [("Kaç servis?", 2, '12', 'Doğru 2 p.'), ("300 öğrenci olsaydı?", 2, '13', 'Doğru 2 p.')], gorsel='V05'),
O('Ayşe', 'orta', AY, [("Hatayı açıkla.", 2, 'Bölümdeki sıfırı unuttu.', 'Uygun 2 p.'), ("Doğru sonucu ve sağlamayı yaz.", 2, '20; 20 × 27 = 540', 'Her doğru 1 p.')], gorsel='V06'),
O('sağlama', 'orta', SG, [("Kutuyu doldur.", 2, '391', 'Doğru 2 p.'), ("Sağlamanın neden işe yaradığını açıkla.", 2, 'Çarpma bölmenin tersidir.', 'Uygun 2 p.')], gorsel='V07'),
O('eksik rakam', 'orta', ER, [("Rakamı bul.", 2, '6', 'Doğru 2 p.'), ("Nasıl bulduğunu göster.", 2, '32 × 24 = 768', 'Doğru 2 p.')], gorsel='V08'),
O('makine', 'orta', MK, [("Kutuları doldur.", 2, '15 ve 270', 'Her doğru 1 p.'), ("Girdiyi nasıl bulduğunu açıkla.", 2, 'Çıktı × 15', 'Uygun 2 p.')], gorsel='V09'),
O('viyol', 'orta', VY, [("Kaç viyol?", 2, '12', 'Doğru 2 p.'), ("200 yumurta olsaydı kaç viyol dolar, kaç yumurta artar?", 2, '13; 5', 'Her doğru 1 p.')], gorsel='V10'),
O('kermes', 'zor', "Kermeste 456 kurabiye 24'erli kutulara konup kutusu 75 ₺'den satılacak.", [("Kaç kutu olur?", 2, '19', 'Doğru 2 p.'), ("Hepsi satılırsa kaç lira?", 2, '1425', 'Doğru 2 p.')]),
O('kalanlı', 'zor', "Bir sayı 28'e bölününce bölüm 14, kalan 9.", [("Sayıyı bul.", 2, '401', 'Doğru 2 p.'), ("Kalan neden 28 olamaz?", 2, 'Kalan bölenden küçüktür.', 'Uygun 2 p.')]),
O('gezi', 'zor', "520 öğrenci 45 kişilik otobüslerle geziye gidecek.", [("En az kaç otobüs gerekir?", 2, '12', 'Doğru 2 p.'), ("Son otobüste kaç boş koltuk kalır?", 2, '20', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "A: 840 ÷ 24, B: 840 ÷ 12", [("İki bölümü bul.", 2, '35 ve 70', 'Her doğru 1 p.'), ("İlişkiyi açıkla.", 2, 'Bölen yarıya inince bölüm iki katına çıkar.', 'Uygun 2 p.')]),
O('problem', 'zor', "Elif'in 750 boncuğu var; 30'arlı kolye yapacak.", [("Kaç kolye?", 2, '25', 'Doğru 2 p.'), ("Kolyeleri 5 arkadaşına eşit verirse her birine kaç?", 2, '5', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.5.1', cikti="Üç basamaklı doğal sayıları en çok iki basamaklı doğal sayılara böler.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Bölme işlemi', T=T, O_=O_, seed=41151,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Üç basamaklı ÷ iki basamaklı bölme; şablon, bloklar, kalan, tablo, sıfır hatası, sağlama, eksik rakam, makine. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.1).")
