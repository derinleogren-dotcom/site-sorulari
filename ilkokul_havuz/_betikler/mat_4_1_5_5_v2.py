# M.4.1.5.5 Çarpma ve bölme ilişkisi · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
DZ = "4 satır ve her satırda 6 nokta olan bir nokta dizisi var. Yanında 4 × 6 = ▢, ▢ ÷ 4 = 6 ve 24 ÷ ▢ = 4 yazıyor."
UC = "Üçgen kartın tepesinde 56, alt köşelerinde 7 ve 8 yazıyor. Yanında dört boş işlem satırı var."
EG = "5 grup var; her grupta 3 kırmızı nokta bulunuyor."
TM = "37 sayısı önce × 9 makinesine giriyor, çıkan sayı sonra ÷ 9 makinesine giriyor. İki çıktı kutusu boş."
EK = "İki eşitlikte kutular boş: ▢ × 12 = 144 ve 15 × ▢ = 105."
YS = "Kırmızı tişörtlü Yusuf tahtaya \"72 ÷ 8 = 9\" ve sağlaması için \"9 × 9 = 72\" yazmış. Konuşma balonu boş."
SD = "Sayı doğrusu 0'dan 42'ye kadar birer birer bölünmüş. 0'dan başlayıp 42'ye kadar 7'şer birimlik eşit sıçramalar çizilmiş."
KB = "Mutfakta bir tepside 3 sıra, her sırada 8 kurabiye var. Yanında 4 çocuk duruyor; kurabiyeler çocuklara eşit paylaştırılacak. Sonuç kutusu boş."
TB = "Tablonun sütunlarında □, △, □ × △ ve (□ × △) ÷ △ yazıyor. Satırlarda □ ve △ sırasıyla 6-4, 9-7 ve 12-5. Diğer hücreler boş."
ES = "Solda 6 × 9 = 54, 8 × 7 = 56 ve 4 × 12 = 48; sağda karışık sırada 48 ÷ 4 = 12, 54 ÷ 9 = 6 ve 56 ÷ 8 = 7 yazıyor."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 dizi/aile
S('K1 · işlem ailesi', 'kolay', 'görsel', q(DZ, "Dizide toplam kaç nokta vardır?"), '24', [('10', 'Toplama değil.'), ('20', '4 × 5.'), ('28', '4 × 7.')], '4 × 6.', gorsel='V01'),
S('K1 · işlem ailesi', 'kolay', 'görsel', q(DZ, "24 ÷ ▢ = 4 işleminde kutuya hangi sayı yazılmalıdır?"), '6', [('4', '24 ÷ 4 = 6.'), ('24', 'Bölünen.'), ('8', '24 ÷ 8 = 3.')], '24 ÷ 6 = 4.', gorsel='V01'),
S('K1 · işlem ailesi', 'orta', 'görsel', q(DZ, "Dizideki noktalar 6'şarlı gruplara ayrılırsa kaç grup olur?"), '4', [('6', 'Gruptaki nokta.'), ('3', '18.'), ('24', 'Toplam.')], '24 ÷ 6.', gorsel='V01'),
S('K1 · işlem ailesi', 'zor', 'görsel', q(DZ, "Diziye aynı uzunlukta 2 satır daha eklenirse hangi bölme işlemi doğru olur?"), '36 ÷ 6 = 6', [('24 ÷ 6 = 4', 'Eski dizi.'), ('42 ÷ 6 = 7', '7 satır olurdu.'), ('30 ÷ 6 = 5', '6 satır.')], '6 × 6 = 36.', gorsel='V01'),
S('K1 · işlem ailesi', 'kolay', 'görsel', q(UC, "Üçgendeki sayılarla yazılabilecek çarpma işlemi hangisidir?"), '7 × 8 = 56', [('7 + 8 = 15', 'Çarpma.'), ('56 × 7 = 8', 'Yanlış.'), ('8 × 56 = 7', 'Yanlış.')], '7 × 8.', gorsel='V02'),
S('K1 · işlem ailesi', 'orta', 'görsel', q(UC, "Hangisi üçgendeki sayılarla yazılabilen bir bölme işlemidir?"), '56 ÷ 8 = 7', [('8 ÷ 56 = 7', 'Bölünen 56.'), ('56 ÷ 7 = 9', '8.'), ('7 ÷ 8 = 56', 'Yanlış.')], '56 ÷ 8 = 7.', gorsel='V02'),
S('K1 · işlem ailesi', 'zor', 'görsel', q(UC, "Üçgenin tepesi 56 yerine 63 olsaydı alt köşelerden 7 aynı kalırsa diğer köşe kaç olurdu?"), '9', [('8', '56.'), ('56', 'Tepe.'), ('70', '63 + 7.')], '63 ÷ 7.', gorsel='V02'),
S('K1 · işlem ailesi', 'orta', 'görsel', q(UC, "Dört boş satıra üçgenden kaç farklı çarpma ve bölme işlemi yazılabilir?"), '2 çarpma, 2 bölme', [('4 çarpma', 'Bölme de.'), ('1 çarpma, 3 bölme', '2 ve 2.'), ('3 çarpma, 1 bölme', '2 ve 2.')], '7×8, 8×7, 56÷7, 56÷8.', gorsel='V02'),
S('K1 · işlem ailesi', 'kolay', 'metin', "<b>9 × 6 = 54 ise 54 ÷ 9 kaçtır?</b>", '6', [('9', '54 ÷ 6.'), ('45', 'Çıkarma.'), ('63', 'Toplama.')], 'Ters işlem.'),
# K2 eşit gruplar
S('K2 · eşit gruplar', 'kolay', 'görsel', q(EG, "Toplam kaç nokta vardır?"), '15', [('8', 'Toplama.'), ('5', 'Grup.'), ('18', '6 × 3.')], '5 × 3.', gorsel='V03'),
S('K2 · eşit gruplar', 'orta', 'görsel', q(EG, "Hangi bölme işlemi bu görsele uygundur?"), '15 ÷ 5 = 3', [('15 ÷ 3 = 3', 'Bölüm 5.'), ('5 ÷ 3 = 15', 'Yanlış.'), ('15 ÷ 5 = 10', '3.')], '15 nokta 5 gruba.', gorsel='V03'),
S('K2 · eşit gruplar', 'zor', 'görsel', q(EG, "Aynı noktalar her grupta 5 nokta olacak şekilde yeniden gruplanırsa kaç grup olur?"), '3', [('5', 'Gruptaki.'), ('15', 'Toplam.'), ('10', '15 − 5.')], '15 ÷ 5.', gorsel='V03'),
S('K2 · eşit gruplar', 'kolay', 'görsel', q(KB, "Tepside kaç kurabiye vardır?"), '24', [('11', 'Toplama.'), ('32', '4 × 8.'), ('16', '2 × 8.')], '3 × 8.', gorsel='V08'),
S('K2 · eşit gruplar', 'orta', 'görsel', q(KB, "Her çocuğa kaç kurabiye düşer?"), '6', [('8', 'Sıradaki.'), ('3', 'Sıra.'), ('4', 'Çocuk.')], '24 ÷ 4.', gorsel='V08'),
S('K2 · eşit gruplar', 'zor', 'görsel', q(KB, "Çocuklardan biri gelmezse, kurabiyeler kalan çocuklara eşit paylaştırılırsa her birine kaç düşer?"), '8', [('6', '4 çocuk.'), ('7', '21.'), ('3', 'Çocuk.')], '24 ÷ 3.', gorsel='V08'),
S('K2 · eşit gruplar', 'zor', 'görsel', q(KB, "Her çocuğun 6 kurabiye alması için 6 çocuk olsaydı tepside kaç kurabiye olmalıydı?"), '36', [('24', '4 çocuk.'), ('30', '5 × 6.'), ('42', '7 × 6.')], '6 × 6.', gorsel='V08'),
S('K2 · eşit gruplar', 'orta', 'metin', "<b>7 kutuda 8'er kalem vardır. Bu kalemler 8 öğrenciye eşit dağıtılırsa her öğrenciye kaç kalem düşer?</b>", '7', [('8', 'Kutudaki.'), ('56', 'Toplam.'), ('6', '48.')], '56 ÷ 8.'),
# K4 ters işlem
S('K4 · ters işlem', 'kolay', 'görsel', q(TM, "Birinci çıktı kutusuna hangi sayı yazılmalıdır?"), '333', [('46', 'Toplama.'), ('323', '37 × 9.'), ('343', '37 × 9 = 333.')], '37 × 9.', gorsel='V04'),
S('K4 · ters işlem', 'orta', 'görsel', q(TM, "İkinci çıktı kutusuna hangi sayı yazılmalıdır?"), '37', [('333', 'Bölündü.'), ('9', 'Bölen.'), ('27', '243.')], '333 ÷ 9.', gorsel='V04'),
S('K4 · ters işlem', 'zor', 'görsel', q(TM, "İki makineden geçen bir sayının başa dönmesinin nedeni nedir?"), 'Aynı sayıyla çarpma ve bölme birbirinin tersidir.', [('9 tek sayı olduğu için.', 'Her sayıda olur.'), ('37 asal olduğu için.', 'Her sayıda.'), ('Makineler bozuk olduğu için.', 'Kural.')], '× 9 ve ÷ 9.', gorsel='V04'),
S('K4 · ters işlem', 'zor', 'görsel', q(TM, "Makinelerin sırası değiştirilse ve 45 önce ÷ 9, sonra × 9 makinesine girse son çıktı kaç olur?"), '45', [('5', 'Ara çıktı.'), ('405', 'Yalnız çarpma.'), ('9', 'Bölen.')], '5 × 9 = 45.', gorsel='V04'),
S('K4 · ters işlem', 'orta', 'metin', "<b>Bir sayı 6 ile çarpılıp sonuç 6'ya bölününce 48 bulunuyor. Bu sayı kaçtır?</b>", '48', [('8', '48 ÷ 6.'), ('288', '48 × 6.'), ('54', 'Toplama.')], 'Ters işlemler.'),
S('K4 · ters işlem', 'kolay', 'metin', "<b>Bölme işleminin tersi hangi işlemdir?</b>", 'Çarpma', [('Toplama', 'Çıkarmanın tersi.'), ('Çıkarma', 'Toplamanın tersi.'), ('Bölme', 'Kendisi.')], 'Çarpma.'),
# K5 eksik çarpan
S('K5 · eksik çarpan', 'kolay', 'görsel', q(EK, "Birinci eşitlikteki kutuya hangi sayı yazılmalıdır?"), '12', [('11', '132.'), ('13', '156.'), ('132', 'Çıkarma.')], '144 ÷ 12.', gorsel='V05'),
S('K5 · eksik çarpan', 'orta', 'görsel', q(EK, "İkinci eşitlikteki kutuya hangi sayı yazılmalıdır?"), '7', [('6', '90.'), ('8', '120.'), ('90', 'Çıkarma.')], '105 ÷ 15.', gorsel='V05'),
S('K5 · eksik çarpan', 'orta', 'görsel', q(EK, "İkinci eşitlikteki eksik çarpanı bulmak için hangi işlem yapılır?"), '105 ÷ 15', [('105 × 15', 'Ters işlem bölme.'), ('105 − 15', 'Çarpma ters.'), ('15 ÷ 105', 'Bölünen 105.')], 'Bölme.', gorsel='V05'),
S('K5 · eksik çarpan', 'zor', 'görsel', q(EK, "İki kutuya yazılacak sayıların çarpımı kaçtır?"), '84', [('19', 'Toplam.'), ('72', '12 × 6.'), ('96', '12 × 8.')], '12 × 7.', gorsel='V05'),
S('K5 · eksik çarpan', 'kolay', 'metin', "<b>8 × ▢ = 64 ise ▢ kaçtır?</b>", '8', [('7', '56.'), ('9', '72.'), ('56', 'Çıkarma.')], '64 ÷ 8.'),
S('K5 · eksik çarpan', 'zor', 'metin', "<b>▢ × 25 = 175 ise ▢ ÷ 7 kaçtır?</b>", '1', [('7', '▢.'), ('5', '35 ÷ 7.'), ('25', 'Çarpan.')], '▢ = 7; 7 ÷ 7 = 1.'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(YS, "72 ÷ 8 = 9 işleminin doğru sağlaması hangisidir?"), '9 × 8 = 72', [('9 × 9 = 72', '81.'), ('72 × 8 = 9', 'Yanlış.'), ('9 + 8 = 72', 'Çarpma.')], 'Bölüm × bölen.', gorsel='V06'),
S('K6 · hata', 'orta', 'görsel', q(YS, "Yusuf'un sağlamadaki hatası nedir?"), 'Bölen yerine bölümü iki kez kullanmıştır.', [('Bölmeyi yanlış yapmıştır.', '72 ÷ 8 = 9 doğru.'), ('Toplama yapmıştır.', 'Çarpmış.'), ('Hata yapmamıştır.', '9 × 9 = 81.')], '9 × 8 olmalı.', gorsel='V06'),
S('K6 · hata', 'zor', 'görsel', q(YS, "Yusuf'un yazdığı 9 × 9 işleminin gerçek sonucu, 72'den kaç fazladır?"), '9', [('8', '81 − 72.'), ('1', '81 − 72.'), ('81', 'Sonuç.')], '81 − 72.', gorsel='V06'),
S('K6 · hata', 'orta', 'metin', "<b>Ela 63 ÷ 7 = 8 buldu. Sağlama yaptığında 8 × 7 = 56 çıktı. Doğru bölüm kaçtır?</b>", '9', [('8', 'Sağlama tutmadı.'), ('7', 'Bölen.'), ('10', '70.')], '9 × 7 = 63.'),
# K7 sayı doğrusu
S('K7 · sayı doğrusu', 'kolay', 'görsel', q(SD, "0'dan 42'ye kaç sıçrama yapılmıştır?"), '6', [('7', 'Sıçrama boyu.'), ('5', '35.'), ('42', 'Varış.')], '42 ÷ 7.', gorsel='V07'),
S('K7 · sayı doğrusu', 'orta', 'görsel', q(SD, "Sayı doğrusundaki sıçramalar hangi iki işlemi birlikte gösterir?"), '6 × 7 = 42 ve 42 ÷ 7 = 6', [('6 + 7 = 13 ve 13 − 7 = 6', 'Çarpma.'), ('7 × 7 = 49 ve 49 ÷ 7 = 7', '6 sıçrama.'), ('42 × 7 = 294 ve 294 ÷ 7 = 42', 'Yanlış.')], '6 sıçrama × 7.', gorsel='V07'),
S('K7 · sayı doğrusu', 'zor', 'görsel', q(SD, "Aynı aralık 6'şar birimlik sıçramalarla gidilirse kaç sıçrama gerekir?"), '7', [('6', '36.'), ('8', '48.'), ('42', 'Varış.')], '42 ÷ 6.', gorsel='V07'),
S('K7 · sayı doğrusu', 'zor', 'görsel', q(SD, "Dördüncü sıçramanın bittiği nokta hangi sayıdır?"), '28', [('21', '3 sıçrama.'), ('35', '5 sıçrama.'), ('24', '4 × 6.')], '4 × 7.', gorsel='V07'),
# K8 tablo/eşleştirme
S('K8 · tablo', 'kolay', 'görsel', q(TB, "6-4 satırında □ × △ hücresine hangi sayı yazılmalıdır?"), '24', [('10', 'Toplama.'), ('2', 'Çıkarma.'), ('28', '7 × 4.')], '6 × 4.', gorsel='V09'),
S('K8 · tablo', 'orta', 'görsel', q(TB, "9-7 satırında (□ × △) ÷ △ hücresine hangi sayı yazılmalıdır?"), '9', [('7', 'b.'), ('63', 'a × b.'), ('16', 'Toplama.')], '63 ÷ 7.', gorsel='V09'),
S('K8 · tablo', 'zor', 'görsel', q(TB, "Tablonun son sütununda her satırda hangi sayı bulunur?"), '□ sayısının kendisi', [('△ sayısının kendisi', '△ ile bölündü.'), ('□ × △', 'Bölündü.'), ('Her zaman 1', '□.')], 'Çarpıp aynı sayıya bölünce başa dönülür.', gorsel='V09'),
S('K8 · tablo', 'orta', 'görsel', q(TB, "12-5 satırının □ × △ hücresine hangi sayı yazılmalıdır?"), '60', [('17', 'Toplama.'), ('55', '11 × 5.'), ('65', '13 × 5.')], '12 × 5.', gorsel='V09'),
S('K8 · tablo', 'kolay', 'görsel', q(ES, "6 × 9 = 54 işlemi sağdaki hangi işlemle eşleşir?"), '54 ÷ 9 = 6', [('48 ÷ 4 = 12', '4 × 12.'), ('56 ÷ 8 = 7', '8 × 7.'), ('Hiçbiri', '54 ÷ 9.')], 'Aynı sayılar.', gorsel='V10'),
S('K8 · tablo', 'orta', 'görsel', q(ES, "48 ÷ 4 = 12 işlemi soldaki hangi işlemle eşleşir?"), '4 × 12 = 48', [('6 × 9 = 54', 'Farklı.'), ('8 × 7 = 56', 'Farklı.'), ('Hiçbiri', '4 × 12.')], 'Aynı sayılar.', gorsel='V10'),
S('K8 · tablo', 'zor', 'görsel', q(ES, "Soldaki 8 × 7 = 56 işlemi için sağda yazılmamış olan bölme işlemi hangisidir?"), '56 ÷ 7 = 8', [('56 ÷ 8 = 7', 'Sağda var.'), ('8 ÷ 7 = 56', 'Yanlış.'), ('56 ÷ 56 = 1', 'Aileden değil.')], '56 ÷ 7.', gorsel='V10'),
S('K8 · tablo', 'zor', 'metin', "<b>a × 8 = 96 ise 96 ÷ a kaçtır?</b>", '8', [('12', 'a.'), ('96', 'Çarpım.'), ('104', 'Toplama.')], 'a = 12; 96 ÷ 12 = 8.'),
S('K8 · tablo', 'orta', 'metin', "<b>Bir sayı 4'e bölünüp sonra 4 ile çarpılınca 52 bulunuyor. Bu sayı kaçtır?</b>", '52', [('13', 'Ara sonuç.'), ('208', '× 4.'), ('48', 'Çıkarma.')], 'Ters işlemler.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'metin', "<b>6 × 8 = 48 işleminin ailesinde hangisi <u>yoktur</u>?</b>", '48 ÷ 4 = 12', [('8 × 6 = 48', 'Aile.'), ('48 ÷ 6 = 8', 'Aile.'), ('48 ÷ 8 = 6', 'Aile.')], '4 ve 12 yok.'),
S('K3 · olumsuz', 'kolay', 'görsel', q(EG, "Hangisi görseldeki gruplarla gösterilen bir işlem <u>değildir</u>?"), '5 × 5 = 25', [('5 × 3 = 15', 'Görsel.'), ('15 ÷ 5 = 3', 'Görsel.'), ('3 × 5 = 15', 'Görsel.')], '15 nokta var.', gorsel='V03'),
S('K1 · işlem ailesi', 'kolay', 'metin', "<b>7 × 4 = 28 ise 28 ÷ 4 kaçtır?</b>", '7', [('4', '28 ÷ 7.'), ('24', 'Çıkarma.'), ('32', 'Toplama.')], 'Ters işlem.'),
S('K3 · olumsuz', 'zor', 'metin', "<b>a ÷ 9 = 7 ise hangisi <u>doğru değildir</u>?</b>", 'a = 16', [('9 × 7 = a', 'Doğru.'), ('a ÷ 7 = 9', 'Doğru.'), ('a = 63', 'Doğru.')], 'a = 63.'),
]
O_ = [
O('dizi', 'kolay', DZ, [("Kutuları doldur.", 3, '24, 24, 6', 'Her doğru 1 p.'), ("İlişkiyi yaz.", 1, 'Aynı dizi çarpma ve bölmeyi gösterir.', 'Uygun 1 p.')], gorsel='V01'),
O('üçgen', 'kolay', UC, [("Dört işlemi yaz.", 4, '7×8, 8×7, 56÷7, 56÷8', 'Her doğru 1 p.')], gorsel='V02'),
O('gruplar', 'kolay', EG, [("Çarpma işlemini yaz.", 2, '5 × 3 = 15', 'Doğru 2 p.'), ("İki bölme işlemi yaz.", 2, '15 ÷ 5 = 3, 15 ÷ 3 = 5', 'Her doğru 1 p.')], gorsel='V03'),
O('makine', 'kolay', TM, [("Kutuları doldur.", 2, '333 ve 37', 'Her doğru 1 p.'), ("Neden başa döndü? Açıkla.", 2, 'Çarpma ve bölme terstir.', 'Uygun 2 p.')], gorsel='V04'),
O('eksik', 'kolay', EK, [("Kutuları doldur.", 2, '12 ve 7', 'Her doğru 1 p.'), ("Kullandığın işlemi yaz.", 2, '144 ÷ 12, 105 ÷ 15', 'Uygun 2 p.')], gorsel='V05'),
O('Yusuf', 'orta', YS, [("Hatayı açıkla.", 2, 'Bölen yerine bölümü kullandı.', 'Uygun 2 p.'), ("Doğru sağlamayı yaz.", 2, '9 × 8 = 72', 'Doğru 2 p.')], gorsel='V06'),
O('sıçrama', 'orta', SD, [("Çarpma ve bölme işlemini yaz.", 2, '6 × 7 = 42; 42 ÷ 7 = 6', 'Her doğru 1 p.'), ("6'şar sıçramayla kaç?", 2, '7', 'Doğru 2 p.')], gorsel='V07'),
O('kurabiye', 'orta', KB, [("Toplam kurabiye?", 2, '24', 'Doğru 2 p.'), ("Kişi başı?", 2, '6', 'Doğru 2 p.')], gorsel='V08'),
O('tablo', 'orta', TB, [("Tabloyu doldur.", 3, '24/6, 63/9, 60/12', 'Her satır 1 p.'), ("Son sütunu açıkla.", 1, 'a\'ya geri döner.', 'Uygun 1 p.')], gorsel='V09'),
O('eşleştir', 'orta', ES, [("Eşleştir.", 3, '54↔54÷9, 56↔56÷8, 48↔48÷4', 'Her doğru 1 p.'), ("Bir eşleşmeyi açıkla.", 1, 'Aynı üç sayı', 'Uygun 1 p.')], gorsel='V10'),
O('aile', 'zor', "Sayılar: 9, 12, 108", [("Dört işlem yaz.", 2, '9×12, 12×9, 108÷9, 108÷12', 'Yarısı 1 p.'), ("108 ÷ 12'yi çarpmayla kontrol et.", 2, '9 × 12 = 108', 'Doğru 2 p.')]),
O('bilmece', 'zor', "Bir sayıyı 8'e böldüm, 15 buldum.", [("Sayıyı bul.", 2, '120', 'Doğru 2 p.'), ("Nasıl bulduğunu açıkla.", 2, '15 × 8', 'Uygun 2 p.')]),
O('problem', 'zor', "Bir kutuda 12 yumurta var; 7 kutu var.", [("Toplam yumurtayı bul.", 2, '84', 'Doğru 2 p.'), ("Yumurtalar 6'şarlı paketlenirse kaç paket?", 2, '14', 'Doğru 2 p.')]),
O('hata', 'zor', "Can 96 ÷ 4 = 24'ün sağlamasını 24 × 24 = 96 diye yazdı.", [("Hatayı bul.", 2, 'Bölen 4 yerine 24 kullandı.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '24 × 4 = 96', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "A: 7 × 9, B: 63 ÷ 9, C: 63 ÷ 7", [("Üçünü hesapla.", 3, '63, 7, 9', 'Her doğru 1 p.'), ("İlişkiyi açıkla.", 1, 'Aynı aileden.', 'Uygun 1 p.')]),
]
derle(kod='M.4.1.5.5', cikti="Çarpma ve bölme arasındaki ilişkiyi fark eder.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Bölme işlemi', T=T, O_=O_, seed=41155,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Çarpma-bölme ilişkisi; dizi, işlem üçgeni, eşit gruplar, ters işlem, eksik çarpan, sağlama hatası, sayı doğrusu, tablo. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.5).")
