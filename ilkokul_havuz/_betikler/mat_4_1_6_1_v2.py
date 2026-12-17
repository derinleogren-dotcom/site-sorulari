# M.4.1.6.1 Basit, bileşik, tam sayılı kesir · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
UM = "Üç model var: 1. modelde 4 eş parçalı bir dairenin 3 parçası boyalı. 2. modelde 4'er eş parçalı iki daireden birinin tamamı, diğerinin 1 parçası boyalı. 3. modelde 3'er eş parçalı üç daireden ikisinin tamamı, üçüncünün 1 parçası boyalı. Altlarındaki kesir kutuları boş."
SR = "Her biri 5 eş parçaya bölünmüş iki şerit var. Birinci şeridin tamamı, ikinci şeridin 2 parçası mavi. Altında bileşik kesir ve tam sayılı kesir kutuları boş."
SD = "Sayı doğrusu 0'dan 3'e kadar; her birim 4 eş parçaya bölünmüş. Mavi nokta 1'den sonraki üçüncü çizgide; altındaki kesir kutusu boş."
PZ = "Mutfak masasında 2 tam pizza ve 8 eş dilimden 3 dilimi kalmış bir pizza var. Pizzalar eş büyüklükte."
SN = "Kesir kartlarında 3/7, 9/4, 1 2/5, 5/5, 8/3 ve 2/9 yazıyor. Altta \"basit\", \"bileşik\" ve \"tam sayılı\" yazan üç boş sepet var."
KR = "Kerem'in tahtasında 4'er eş parçalı iki daire var; toplam 5 parça boyalı. Kerem altına 5/8 yazmış. Konuşma balonu boş."
KA = "Her biri 6 eş parçaya bölünmüş 3 kare var; toplam 14 parça yeşil boyalı: ilk iki karenin tamamı ve üçüncü karenin 2 parçası."
DN = "Dönüştürme kartlarında 3 2/5 = ▢/5 ve ▢ ▢/4 = 11/4 yazıyor. Kutular boş."
CK = "Her biri 8 kareden oluşan eş iki çikolata tableti var. Birinci tabletin tamamı, ikinci tabletin 3 karesi kahverengi boyalı."
AL = "6 eş üçgen parçaya bölünmüş eş iki altıgen var. Birinci altıgenin 6 parçası, ikinci altıgenin 1 parçası boyalı."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 modelden kesir
S('K1 · model', 'kolay', 'görsel', q(UM, "1. modeldeki boyalı kısmı gösteren kesir hangisidir?"), '3/4', [('4/3', 'Pay ile payda yer değiştirmiş.'), ('1/4', 'Boyalı olmayan.'), ('3/3', 'Payda 4.')], '3/4.', gorsel='V01'),
S('K1 · model', 'orta', 'görsel', q(UM, "2. modeldeki boyalı kısmı gösteren bileşik kesir hangisidir?"), '5/4', [('5/8', 'Payda bir bütünün parça sayısı.'), ('1/4', 'Yalnız ikinci daire.'), ('4/5', 'Ters.')], '4 + 1 = 5 dörtte bir.', gorsel='V01'),
S('K1 · model', 'zor', 'görsel', q(UM, "3. modeldeki boyalı kısmı gösteren tam sayılı kesir ve bileşik kesir hangisidir?"), '2 1/3 ve 7/3', [('2 1/3 ve 3/7', 'Ters.'), ('1 2/3 ve 5/3', 'İki tam.'), ('2 1/3 ve 6/3', '6 + 1 = 7.')], '2 × 3 + 1 = 7.', gorsel='V01'),
S('K1 · model', 'orta', 'görsel', q(UM, "Hangi modeldeki kesir basit kesirdir?"), '1. model', [('2. model', 'Bileşik.'), ('3. model', 'Tam sayılı.'), ('Hiçbiri', '3/4 basit.')], 'Pay < payda.', gorsel='V01'),
S('K1 · model', 'kolay', 'görsel', q(CK, "Boyalı kareleri gösteren bileşik kesir hangisidir?"), '11/8', [('3/8', 'Yalnız ikinci tablet.'), ('11/16', 'Payda bir tabletin kare sayısı.'), ('8/11', 'Ters.')], '8 + 3 = 11.', gorsel='V09'),
S('K1 · model', 'orta', 'görsel', q(CK, "Boyalı kısmı gösteren tam sayılı kesir hangisidir?"), '1 3/8', [('3 1/8', 'Tam 1.'), ('1 8/3', 'Kesir 3/8.'), ('2 3/8', 'Bir tam tablet.')], '11/8 = 1 3/8.', gorsel='V09'),
S('K1 · model', 'zor', 'görsel', q(CK, "İkinci tablete 5 kare daha boyanırsa boyalı kısım hangi kesirle gösterilir?"), '16/8', [('11/8', 'Eski.'), ('8/16', 'Ters.'), ('16/16', 'Payda 8.')], '2 tam = 16/8.', gorsel='V09'),
S('K1 · model', 'kolay', 'görsel', q(AL, "Boyalı parçaları gösteren bileşik kesir hangisidir?"), '7/6', [('7/12', 'Payda bir altıgen.'), ('1/6', 'Yalnız ikinci.'), ('6/7', 'Ters.')], '6 + 1 = 7.', gorsel='V10'),
S('K1 · model', 'orta', 'görsel', q(AL, "Boyalı parçaları gösteren tam sayılı kesir hangisidir?"), '1 1/6', [('1 6/1', 'Ters.'), ('6 1/6', 'Tam 1.'), ('1 1/7', 'Payda 6.')], '7/6 = 1 1/6.', gorsel='V10'),
# K2 şerit/sayı doğrusu
S('K2 · şerit-doğru', 'kolay', 'görsel', q(SR, "Bileşik kesir kutusuna hangi kesir yazılmalıdır?"), '7/5', [('2/5', 'Yalnız ikinci şerit.'), ('7/10', 'Payda 5.'), ('5/7', 'Ters.')], '5 + 2 = 7.', gorsel='V02'),
S('K2 · şerit-doğru', 'orta', 'görsel', q(SR, "Tam sayılı kesir kutusuna hangi kesir yazılmalıdır?"), '1 2/5', [('2 1/5', 'Tam 1.'), ('1 5/2', 'Kesir 2/5.'), ('1 2/7', 'Payda 5.')], '7/5 = 1 2/5.', gorsel='V02'),
S('K2 · şerit-doğru', 'zor', 'görsel', q(SR, "İki şeridin tamamının mavi olması için kaç parça daha boyanmalıdır?"), '3', [('2', 'Boyalı.'), ('5', 'Bir şerit.'), ('7', 'Boyalı toplam.')], '10 − 7.', gorsel='V02'),
S('K2 · şerit-doğru', 'kolay', 'görsel', q(SD, "Mavi noktanın gösterdiği bileşik kesir hangisidir?"), '7/4', [('3/4', 'Bir tam da var.'), ('4/7', 'Ters.'), ('7/12', 'Payda 4.')], '4 + 3 = 7 dörtte bir.', gorsel='V03'),
S('K2 · şerit-doğru', 'orta', 'görsel', q(SD, "Mavi noktanın gösterdiği tam sayılı kesir hangisidir?"), '1 3/4', [('3 1/4', 'Tam 1.'), ('1 1/4', 'Üç çizgi.'), ('2 3/4', 'Tam 1.')], '7/4 = 1 3/4.', gorsel='V03'),
S('K2 · şerit-doğru', 'zor', 'görsel', q(SD, "Mavi nokta 2 çizgi daha sağa kaydırılırsa hangi tam sayılı kesri gösterir?"), '2 1/4', [('1 5/4', 'Tam sayılı kesirde kesir basit olmalı.'), ('2 3/4', '9/4.'), ('1 1/4', 'Sola.')], '9/4 = 2 1/4.', gorsel='V03'),
S('K2 · şerit-doğru', 'orta', 'metin', "<b>Sayı doğrusunda 0 ile 1 arası 3 eş parçaya bölünmüştür. 0'dan başlayarak 5 parça ilerleyen nokta hangi kesri gösterir?</b>", '5/3', [('3/5', 'Ters.'), ('1/3', '1 parça.'), ('5/6', 'Payda 3.')], '5 üçte bir.'),
# K4 pizza/kare
S('K4 · bütün-parça', 'kolay', 'görsel', q(PZ, "Masadaki pizzalar hangi tam sayılı kesirle gösterilir?"), '2 3/8', [('3 2/8', 'Tam 2.'), ('2 8/3', 'Kesir 3/8.'), ('1 3/8', 'İki tam.')], '2 tam ve 3/8.', gorsel='V04'),
S('K4 · bütün-parça', 'orta', 'görsel', q(PZ, "Masadaki pizzalar kaç sekizde birdir, yani hangi bileşik kesirle gösterilir?"), '19/8', [('11/8', '8 + 3.'), ('5/8', '2 + 3.'), ('16/8', 'Kalan dilim yok.')], '2 × 8 + 3 = 19.', gorsel='V04'),
S('K4 · bütün-parça', 'zor', 'görsel', q(PZ, "Bütün pizzaların tamamının 8'er dilime bölündüğü düşünülürse, 3 tam pizza olması için kaç dilim eksiktir?"), '5', [('3', 'Kalan.'), ('8', 'Bir pizza.'), ('19', 'Toplam.')], '24 − 19.', gorsel='V04'),
S('K4 · bütün-parça', 'kolay', 'görsel', q(KA, "Yeşil parçaları gösteren bileşik kesir hangisidir?"), '14/6', [('14/18', 'Payda bir kare.'), ('6/14', 'Ters.'), ('2/6', 'Yalnız üçüncü.')], '14 altıda bir.', gorsel='V07'),
S('K4 · bütün-parça', 'orta', 'görsel', q(KA, "Yeşil parçaları gösteren tam sayılı kesir hangisidir?"), '2 2/6', [('2 6/2', 'Ters.'), ('1 2/6', 'İki tam.'), ('3 2/6', 'İki tam.')], '14 = 12 + 2.', gorsel='V07'),
S('K4 · bütün-parça', 'zor', 'görsel', q(KA, "Bir kare bir bütün kabul edilirse boyanmamış parçaları gösteren kesir hangisidir?"), '4/6', [('14/6', 'Boyalı.'), ('4/18', 'Payda 6.'), ('2/6', 'Boyalı.')], '18 − 14 = 4.', gorsel='V07'),
S('K4 · bütün-parça', 'orta', 'metin', "<b>Eş 4 parçaya bölünmüş 3 çikolatanın 10 parçası yendi. Yenen kısım hangi tam sayılı kesirle gösterilir?</b>", '2 2/4', [('2 1/4', '8 + 2.'), ('3 2/4', 'İki tam.'), ('10/12', 'Payda 4.')], '10/4 = 2 2/4.'),
# K5 sınıflandırma
S('K5 · sınıflandırma', 'kolay', 'görsel', q(SN, "\"Basit\" sepetine hangi kartlar konmalıdır?"), '3/7 ve 2/9', [('3/7 ve 5/5', '5/5 bileşik.'), ('9/4 ve 8/3', 'Bileşik.'), ('2/9 ve 1 2/5', 'Tam sayılı.')], 'Pay < payda.', gorsel='V05'),
S('K5 · sınıflandırma', 'orta', 'görsel', q(SN, "5/5 kartı hangi sepete konmalıdır?"), 'Bileşik', [('Basit', 'Pay = payda.'), ('Tam sayılı', 'Tam kısmı yok.'), ('Hiçbiri', 'Bileşik.')], 'Pay ≥ payda.', gorsel='V05'),
S('K5 · sınıflandırma', 'zor', 'görsel', q(SN, "\"Bileşik\" sepetine kaç kart konur?"), '3', [('2', '5/5 de.'), ('1', '9/4, 5/5, 8/3.'), ('4', '1 2/5 tam sayılı.')], '9/4, 5/5, 8/3.', gorsel='V05'),
S('K5 · sınıflandırma', 'orta', 'görsel', q(SN, "8/3 kartı tam sayılı kesir olarak nasıl yazılır?"), '2 2/3', [('3 2/8', 'Ters.'), ('2 1/3', '7/3.'), ('2 3/8', 'Payda 3.')], '8 = 6 + 2.', gorsel='V05'),
S('K5 · sınıflandırma', 'kolay', 'metin', "<b>Hangisi basit kesirdir?</b>", '4/9', [('9/4', 'Bileşik.'), ('7/7', 'Bileşik.'), ('2 1/3', 'Tam sayılı.')], 'Pay < payda.'),
S('K5 · sınıflandırma', 'kolay', 'metin', "<b>Hangisi tam sayılı kesirdir?</b>", '3 1/2', [('7/2', 'Bileşik.'), ('1/2', 'Basit.'), ('2/2', 'Bileşik.')], 'Tam ve basit kesir.'),
S('K5 · sınıflandırma', 'zor', 'metin', "<b>▢/6 kesri bileşik kesir olduğuna göre ▢ yerine yazılabilecek en küçük doğal sayı kaçtır?</b>", '6', [('7', '6 da bileşik.'), ('5', 'Basit.'), ('1', 'Basit.')], 'Pay ≥ payda.'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(KR, "Boyalı kısmı gösteren doğru kesir hangisidir?"), '5/4', [('5/8', 'Kerem.'), ('4/5', 'Ters.'), ('3/8', 'Boyasız.')], 'Bir bütün 4 parça.', gorsel='V06'),
S('K6 · hata', 'orta', 'görsel', q(KR, "Kerem'in hatası nedir?"), 'Paydaya iki dairenin toplam parça sayısını yazmıştır.', [('Pay ile paydayı ters yazmıştır.', '5 payda değil.'), ('Boyalı parçaları yanlış saymıştır.', '5 doğru.'), ('Hata yapmamıştır.', '5/4.')], 'Payda bir bütün.', gorsel='V06'),
S('K6 · hata', 'zor', 'görsel', q(KR, "Doğru kesir tam sayılı kesir olarak nasıl yazılır?"), '1 1/4', [('1 1/8', 'Payda 4.'), ('5 1/4', 'Tam 1.'), ('1 4/1', 'Ters.')], '5/4 = 1 1/4.', gorsel='V06'),
S('K6 · hata', 'orta', 'metin', "<b>Ela 7/3'ü tam sayılı kesre çevirirken 3 1/7 yazdı. Doğrusu hangisidir?</b>", '2 1/3', [('3 1/7', 'Ela.'), ('1 4/3', 'Kesir basit olmalı.'), ('2 1/7', 'Payda 3.')], '7 = 6 + 1.'),
S('K6 · hata', 'zor', 'metin', "<b>Can, 2 3/5'i bileşik kesre çevirirken 6/5 yazdı. Doğrusu hangisidir?</b>", '13/5', [('6/5', 'Can.'), ('10/5', 'Pay eklenir.'), ('5/13', 'Ters.')], '2 × 5 + 3.'),
# K7 dönüştürme
S('K7 · dönüştürme', 'kolay', 'görsel', q(DN, "3 2/5 = ▢/5 eşitliğinde kutuya hangi sayı yazılmalıdır?"), '17', [('15', 'Pay eklenir.'), ('10', '2 tam.'), ('6', '3 × 2.')], '3 × 5 + 2.', gorsel='V08'),
S('K7 · dönüştürme', 'orta', 'görsel', q(DN, "11/4 kesri hangi tam sayılı kesre eşittir?"), '2 3/4', [('3 2/4', '12/4 + ...'), ('2 1/4', '9/4.'), ('1 3/4', '7/4.')], '11 = 8 + 3.', gorsel='V08'),
S('K7 · dönüştürme', 'zor', 'görsel', q(DN, "Birinci karttaki 3 2/5 yerine 4 2/5 yazılsaydı kutuya hangi sayı yazılırdı?"), '22', [('17', 'Eski.'), ('20', 'Pay eklenir.'), ('42', 'Yan yana.')], '4 × 5 + 2.', gorsel='V08'),
S('K7 · dönüştürme', 'zor', 'görsel', q(DN, "İkinci karttaki 11/4 yerine 13/4 yazılsaydı tam sayılı kesir ne olurdu?"), '3 1/4', [('2 3/4', 'Eski.'), ('3 3/4', '15/4.'), ('4 1/3', 'Ters.')], '13 = 12 + 1.', gorsel='V08'),
S('K7 · dönüştürme', 'kolay', 'metin', "<b>1 1/2 kaç yarımdır?</b>", '3', [('2', 'Bir tam 2 yarım.'), ('1', 'Eksik.'), ('4', '2 tam.')], '2 + 1.'),
S('K7 · dönüştürme', 'orta', 'metin', "<b>9/2 kesri hangi tam sayılı kesre eşittir?</b>", '4 1/2', [('2 1/9', 'Ters.'), ('4 2/1', 'Ters.'), ('3 1/2', '7/2.')], '9 = 8 + 1.'),
S('K7 · dönüştürme', 'zor', 'metin', "<b>Bir pastanın 2 tamı ve 5/6'sı var. Pasta dilimleri kaç altıda birdir?</b>", '17', [('12', 'Yalnız tamlar.'), ('7', '2 + 5.'), ('15', '10 + 5.')], '2 × 6 + 5.'),
# K8 metin
S('K8 · tanıma', 'kolay', 'metin', "<b>Payı paydasından küçük olan kesre ne ad verilir?</b>", 'Basit kesir', [('Bileşik kesir', 'Pay ≥ payda.'), ('Tam sayılı kesir', 'Tam kısmı var.'), ('Birim kesir', 'Pay 1.')], 'Tanım.'),
S('K8 · tanıma', 'orta', 'metin', "<b>Bir bütünden büyük ya da bir bütüne eşit olan kesirler hangi kesir türüdür?</b>", 'Bileşik kesir', [('Basit kesir', 'Bütünden küçük.'), ('Birim kesir', 'Pay 1.'), ('Denk kesir', 'Başka kavram.')], 'Pay ≥ payda.'),
S('K8 · tanıma', 'zor', 'metin', "<b>Bir tam sayılı kesrin tam kısmı 3 ve kesir kısmının paydası 4'tür. Bu kesir en büyük hangi sayı olabilir?</b>", '3 3/4', [('3 4/4', 'Kesir kısmı basit olmalı.'), ('4 3/4', 'Tam 3.'), ('3 1/4', 'En küçük.')], 'Kesir kısmı en çok 3/4.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'görsel', "<b>9/4, 5/5, 8/3 ve 1 2/5 kartlarından hangisi bileşik kesir <u>değildir</u>?</b>", '1 2/5', [('9/4', 'Bileşik.'), ('5/5', 'Bileşik.'), ('8/3', 'Bileşik.')], 'Tam sayılı.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi bileşik kesir <u>değildir</u>?</b>", '2/3', [('3/2', 'Bileşik.'), ('4/4', 'Bileşik.'), ('6/5', 'Bileşik.')], 'Basit.'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangisi 2 1/4'e eşit <u>değildir</u>?</b>", '9/8', [('9/4', 'Eşit.'), ('2 tam ve 1 çeyrek', 'Eşit.'), ('8/4 ile 1/4', 'Eşit.')], '9/8 < 2.'),
S('K2 · şerit-doğru', 'kolay', 'görsel', q(SR, "Şeritlerdeki bir parça, bir şeridin kaçta kaçıdır?"), '1/5', [('1/10', 'Bir şerit 5 parça.'), ('1/2', '5 parça.'), ('5/1', 'Ters.')], '1/5.', gorsel='V02'),
S('K1 · model', 'zor', 'görsel', q(AL, "İki altıgenin tamamının boyalı olması için kaç parça daha boyanmalıdır ve bir altıgen bir bütün kabul edilirse o zaman kesir ne olur?"), '5 parça; 12/6', [('5 parça; 7/6', 'Yeni kesir.'), ('6 parça; 12/6', '12 − 7 = 5.'), ('5 parça; 12/12', 'Payda 6.')], '12 − 7 = 5.', gorsel='V10'),
]
O_ = [
O('modeller', 'kolay', UM, [("Kutuları doldur.", 3, '3/4; 5/4; 2 1/3', 'Her doğru 1 p.'), ("Türlerini yaz.", 1, 'Basit, bileşik, tam sayılı', 'Uygun 1 p.')], gorsel='V01'),
O('şerit', 'kolay', SR, [("Bileşik kesir?", 2, '7/5', 'Doğru 2 p.'), ("Tam sayılı kesir?", 2, '1 2/5', 'Doğru 2 p.')], gorsel='V02'),
O('doğru', 'kolay', SD, [("Kesri yaz.", 2, '7/4', 'Doğru 2 p.'), ("Tam sayılı kesir olarak yaz.", 2, '1 3/4', 'Doğru 2 p.')], gorsel='V03'),
O('pizza', 'kolay', PZ, [("Tam sayılı kesir?", 2, '2 3/8', 'Doğru 2 p.'), ("Bileşik kesir?", 2, '19/8', 'Doğru 2 p.')], gorsel='V04'),
O('sepetler', 'kolay', SN, [("Kartları sepetlere yerleştir.", 3, 'basit: 3/7, 2/9; bileşik: 9/4, 5/5, 8/3; tam sayılı: 1 2/5', 'Her sepet 1 p.'), ("5/5'in neden bileşik olduğunu açıkla.", 1, 'Pay = payda.', 'Uygun 1 p.')], gorsel='V05'),
O('Kerem', 'orta', KR, [("Hatayı açıkla.", 2, 'Payda bir bütünün parça sayısı olmalı.', 'Uygun 2 p.'), ("Doğru kesri iki biçimde yaz.", 2, '5/4; 1 1/4', 'Her doğru 1 p.')], gorsel='V06'),
O('kareler', 'orta', KA, [("Bileşik kesir?", 2, '14/6', 'Doğru 2 p.'), ("Tam sayılı kesir?", 2, '2 2/6', 'Doğru 2 p.')], gorsel='V07'),
O('dönüştür', 'orta', DN, [("Kutuları doldur.", 3, '17; 2 ve 3', 'Her doğru 1 p.'), ("Birini açıkla.", 1, '3 × 5 + 2', 'Uygun 1 p.')], gorsel='V08'),
O('çikolata', 'orta', CK, [("Bileşik kesir?", 2, '11/8', 'Doğru 2 p.'), ("Tam sayılı kesir?", 2, '1 3/8', 'Doğru 2 p.')], gorsel='V09'),
O('altıgen', 'orta', AL, [("Kesri iki biçimde yaz.", 2, '7/6; 1 1/6', 'Her doğru 1 p.'), ("Bir bütünü aştığını açıkla.", 2, 'Pay > payda.', 'Uygun 2 p.')], gorsel='V10'),
O('model çiz', 'zor', "2 3/4 kesri modellenecek.", [("Kaç daire ve kaç parça boyanır?", 2, '2 tam daire ve 3 çeyrek', 'Uygun 2 p.'), ("Bileşik kesir olarak yaz.", 2, '11/4', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "A: 13/5, B: 2 4/5", [("A'yı tam sayılı kesre çevir.", 2, '2 3/5', 'Doğru 2 p.'), ("Hangisi büyük?", 2, 'B', 'Doğru 2 p.')]),
O('hata', 'zor', "Elif 3 1/3 = 4/3 yazdı.", [("Hatayı açıkla.", 2, 'Tamları paya çevirmedi.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '10/3', 'Doğru 2 p.')]),
O('bilmece', 'zor', "Paydası 7 olan bir kesir 2'den büyük, 3'ten küçük ve payı tek sayı.", [("Bu koşula uyan kesirleri yaz.", 2, '15/7, 17/7, 19/7', 'En az iki 2 p.'), ("Birini tam sayılı kesre çevir.", 2, 'ör. 2 1/7', 'Doğru 2 p.')]),
O('problem', 'zor', "Ece 3 pastayı 8'er dilime böldü; 21 dilim yenildi.", [("Yenen kısmı bileşik kesirle yaz.", 2, '21/8', 'Doğru 2 p.'), ("Tam sayılı kesirle yaz.", 2, '2 5/8', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.6.1', cikti="Basit, bileşik ve tam sayılı kesri tanır ve modellerle gösterir.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Kesirler', T=T, O_=O_, seed=41161,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Basit, bileşik, tam sayılı kesir; daire, şerit, sayı doğrusu, pizza, sınıflandırma, payda hatası, dönüştürme. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.6.1).")
