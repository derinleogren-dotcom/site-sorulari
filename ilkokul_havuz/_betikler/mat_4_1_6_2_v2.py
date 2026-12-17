# M.4.1.6.2 Birim kesirleri karşılaştırma ve sıralama · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
KD = "Kesir duvarında eş uzunlukta 6 şerit üst üste duruyor. Şeritler sırasıyla 1, 2, 3, 4, 6 ve 8 eş parçaya bölünmüş; her şeridin ilk parçası boyalı."
DR = "Eş büyüklükte iki daire var: birinin 1/3'ü, diğerinin 1/5'i boyalı. Aralarındaki karşılaştırma çemberi boş."
PZ = "Masada eş büyüklükte iki pizza var: soldaki 4, sağdaki 6 eş dilime bölünmüş. Ece soldaki pizzadan, Kerem sağdaki pizzadan birer dilim alıyor."
SR = "Kartlarda 1/7, 1/2, 1/9 ve 1/4 yazıyor. Altta aralarında > işaretleri olan 4 boş kutu var."
AY = "Ayşe tahtaya \"1/8 > 1/3\" yazmış. Konuşma balonu boş."
SD = "Alt alta eş uzunlukta üç sayı doğrusu var; hepsi 0'dan 1'e kadar. Birincisi 2, ikincisi 4, üçüncüsü 8 eş parçaya bölünmüş; her doğrunun ilk parçası renkli ve kalın."
KA = "Eş büyüklükte üç kare var: 2 × 2, 3 × 3 ve 4 × 4 eş küçük karelere bölünmüş; her karede bir küçük kare boyalı."
KU = "Eş uzunlukta iki kurdele var: Ece'nin kurdelesi 3, Yusuf'un kurdelesi 5 eş parçaya kesik çizgilerle bölünmüş. Her çocuk kendi kurdelesinden bir parça kesecek."
EP = "Kartta 1/▢ < 1/5 < 1/▢ yazıyor. İki kutu boş."
BR = "Eş büyüklükte üç bardak var: birincisi 1/2'sine, ikincisi 1/4'üne, üçüncüsü 1/3'üne kadar dolu."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 duvar
S('K1 · kesir duvarı', 'kolay', 'görsel', q(KD, "Birden fazla parçaya bölünmüş şeritlerdeki boyalı parçalardan en büyüğü hangi kesri gösterir?"), '1/2', [('1/8', 'En küçük.'), ('1/3', '1/2 daha büyük.'), ('1/4', '1/2 daha büyük.')], 'Az parçalı şerit.', gorsel='V01'),
S('K1 · kesir duvarı', 'orta', 'görsel', q(KD, "Boyalı parçalardan en küçüğü hangi kesri gösterir?"), '1/8', [('1/2', 'En büyük.'), ('1/6', '1/8 daha küçük.'), ('1/3', 'Büyük.')], 'En çok parça.', gorsel='V01'),
S('K1 · kesir duvarı', 'zor', 'görsel', q(KD, "Kesir duvarına göre hangi kural doğrudur?"), 'Payda büyüdükçe birim kesir küçülür.', [('Payda büyüdükçe birim kesir büyür.', 'Tersi.'), ('Bütün birim kesirler eşittir.', 'Farklı.'), ('Payda küçüldükçe birim kesir küçülür.', 'Büyür.')], 'Daha çok parça → küçük parça.', gorsel='V01'),
S('K1 · kesir duvarı', 'orta', 'görsel', q(KD, "Duvardaki 1/3 ile 1/6 için hangisi doğrudur?"), '1/3 > 1/6', [('1/3 < 1/6', 'Tersi.'), ('1/3 = 1/6', 'Farklı.'), ('1/6 > 1/2', 'Tersi.')], '3 parçalı şeridin parçası büyük.', gorsel='V01'),
# K2 iki model
S('K2 · iki model', 'kolay', 'görsel', q(DR, "Karşılaştırma çemberine hangi işaret konmalıdır?"), '>', [('<', '1/3 büyük.'), ('=', 'Farklı.'), ('+', 'Karşılaştırma.')], '1/3 > 1/5.', gorsel='V02'),
S('K2 · iki model', 'orta', 'görsel', q(DR, "Daha büyük boyalı kısım hangi dairededir ve neden?"), '1/3\'ü boyalı dairede; daire daha az parçaya bölünmüştür.', [('1/5\'i boyalı dairede; paydası büyüktür.', 'Tersi.'), ('İkisi eşittir; ikisinde de bir parça boyalıdır.', 'Parça büyüklüğü farklı.'), ('1/5\'i boyalı dairede; daha çok parçası vardır.', 'Parçalar küçük.')], '3 < 5.', gorsel='V02'),
S('K2 · iki model', 'zor', 'görsel', q(DR, "1/5'i boyalı dairenin yerine hangi kesir boyalı bir daire konursa çembere < işareti gelir?"), '1/2', [('1/4', '1/3 > 1/4.'), ('1/6', '1/3 > 1/6.'), ('1/3', 'Eşit.')], '1/3 < 1/2.', gorsel='V02'),
S('K2 · iki model', 'kolay', 'görsel', q(PZ, "Kimin aldığı dilim daha büyüktür?"), 'Ece', [('Kerem', '1/6 < 1/4.'), ('İkisi eşit', 'Farklı.'), ('Bilinemez', 'Pizzalar eş.')], '1/4 > 1/6.', gorsel='V03'),
S('K2 · iki model', 'orta', 'görsel', q(PZ, "Kerem'in aldığı dilim pizzanın kaçta kaçıdır?"), '1/6', [('1/4', 'Ece.'), ('6/1', 'Ters.'), ('1/10', 'Bir pizza 6 dilim.')], '6 dilimden 1.', gorsel='V03'),
S('K2 · iki model', 'zor', 'görsel', q(PZ, "Kerem, Ece'ninkinden daha büyük bir dilim istiyor. Pizza kaç dilime bölünmüş olmalıdır?"), '3', [('5', '1/5 < 1/4.'), ('8', 'Küçük.'), ('4', 'Eşit.')], '1/3 > 1/4.', gorsel='V03'),
S('K2 · iki model', 'kolay', 'görsel', q(KU, "Kimin kestiği parça daha uzundur?"), 'Ece', [('Yusuf', '1/5 < 1/3.'), ('İkisi eşit', 'Farklı.'), ('Bilinemez', 'Kurdeleler eş.')], '1/3 > 1/5.', gorsel='V08'),
S('K2 · iki model', 'orta', 'görsel', q(KU, "Yusuf'un kestiği parça kurdelenin kaçta kaçıdır?"), '1/5', [('1/3', 'Ece.'), ('5/1', 'Ters.'), ('1/8', 'Bir kurdele 5 parça.')], '5 parçadan 1.', gorsel='V08'),
S('K2 · iki model', 'zor', 'görsel', q(KU, "Yusuf, kurdelesini 5 yerine kaç eş parçaya bölerse Ece'ninkine eşit uzunlukta bir parça keser?"), '3', [('5', 'Eski.'), ('6', 'Küçülür.'), ('2', 'Büyür.')], '1/3 = 1/3.', gorsel='V08'),
# K4 sıralama
S('K4 · sıralama', 'kolay', 'görsel', q(SR, "Birinci (en soldaki) kutuya hangi kesir yazılmalıdır?"), '1/2', [('1/9', 'En küçük.'), ('1/7', 'Küçük.'), ('1/4', 'İkinci.')], 'En büyük 1/2.', gorsel='V04'),
S('K4 · sıralama', 'orta', 'görsel', q(SR, "Kesirlerin büyükten küçüğe sıralanışı hangisidir?"), '1/2 > 1/4 > 1/7 > 1/9', [('1/9 > 1/7 > 1/4 > 1/2', 'Ters.'), ('1/2 > 1/7 > 1/4 > 1/9', '1/4 > 1/7.'), ('1/4 > 1/2 > 1/7 > 1/9', '1/2 en büyük.')], 'Payda küçük → büyük.', gorsel='V04'),
S('K4 · sıralama', 'zor', 'görsel', q(SR, "Kartlara 1/5 eklenirse sıralamada kaçıncı kutuya gelir?"), '3.', [('2.', '1/4 daha büyük.'), ('4.', '1/7 daha küçük.'), ('5.', '1/9 daha küçük.')], '1/2 > 1/4 > 1/5 > ...', gorsel='V04'),
S('K4 · sıralama', 'zor', 'görsel', q(SR, "Sıralamada son kutuya gelen kesir hangisidir?"), '1/9', [('1/2', 'İlk.'), ('1/7', 'Üçüncü.'), ('1/4', 'İkinci.')], 'En küçük.', gorsel='V04'),
S('K4 · sıralama', 'kolay', 'metin', "<b>Hangisi en büyük birim kesirdir?</b>", '1/3', [('1/5', 'Küçük.'), ('1/8', 'Küçük.'), ('1/10', 'Küçük.')], 'Payda en küçük.'),
S('K4 · sıralama', 'orta', 'metin', "<b>1/6, 1/3, 1/10 kesirlerinin küçükten büyüğe sıralanışı hangisidir?</b>", '1/10 < 1/6 < 1/3', [('1/3 < 1/6 < 1/10', 'Ters.'), ('1/6 < 1/10 < 1/3', '1/10 en küçük.'), ('1/10 < 1/3 < 1/6', '1/6 < 1/3.')], 'Payda büyük → küçük.'),
S('K4 · sıralama', 'zor', 'metin', "<b>1/4 ile 1/9 arasında olan birim kesirlerden kaç tane vardır?</b>", '4', [('5', '1/5, 1/6, 1/7, 1/8.'), ('3', '4 tane.'), ('9', 'Payda.')], '1/5, 1/6, 1/7, 1/8.'),
# K5 sayı doğrusu/kare/bardak
S('K5 · modeller', 'kolay', 'görsel', q(SD, "Renkli parçalardan en uzunu hangi kesri gösterir?"), '1/2', [('1/4', 'Kısa.'), ('1/8', 'En kısa.'), ('1/1', 'Bütün.')], '2 parçalı doğru.', gorsel='V06'),
S('K5 · modeller', 'orta', 'görsel', q(SD, "Doğrulardaki renkli parçalar için hangisi doğrudur?"), '1/2 > 1/4 > 1/8', [('1/8 > 1/4 > 1/2', 'Ters.'), ('1/4 > 1/2 > 1/8', '1/2 en büyük.'), ('1/2 = 1/4 = 1/8', 'Farklı.')], 'Payda büyür, parça küçülür.', gorsel='V06'),
S('K5 · modeller', 'zor', 'görsel', q(SD, "İkinci doğrudaki renkli parça, birinci doğrudaki renkli parçanın kaçta kaçıdır?"), 'Yarısı', [('İki katı', 'Küçük.'), ('Dörtte biri', '1/4 ve 1/2.'), ('Eşiti', 'Farklı.')], '1/4, 1/2\'nin yarısı.', gorsel='V06'),
S('K5 · modeller', 'kolay', 'görsel', q(KA, "Boyalı küçük karelerden hangisi en büyüktür?"), '2 × 2 karedeki', [('3 × 3 karedeki', '1/9.'), ('4 × 4 karedeki', '1/16.'), ('Hepsi eşit', 'Farklı.')], '1/4.', gorsel='V07'),
S('K5 · modeller', 'orta', 'görsel', q(KA, "3 × 3 karedeki boyalı kısım hangi kesirle gösterilir?"), '1/9', [('1/3', 'Kare 9 parça.'), ('3/9', 'Bir parça.'), ('1/6', '9 parça.')], '9 parçadan 1.', gorsel='V07'),
S('K5 · modeller', 'zor', 'görsel', q(KA, "Boyalı kısımların büyükten küçüğe sıralanışı hangisidir?"), '1/4 > 1/9 > 1/16', [('1/16 > 1/9 > 1/4', 'Ters.'), ('1/9 > 1/4 > 1/16', '1/4 büyük.'), ('1/4 > 1/16 > 1/9', '1/9 > 1/16.')], 'Payda büyür, kısım küçülür.', gorsel='V07'),
S('K5 · modeller', 'kolay', 'görsel', q(BR, "En çok su hangi bardaktadır?"), '1/2\'sine kadar dolu olan', [('1/4\'üne kadar dolu olan', 'En az.'), ('1/3\'üne kadar dolu olan', 'Az.'), ('Hepsinde eşit', 'Farklı.')], '1/2 en büyük.', gorsel='V10'),
S('K5 · modeller', 'orta', 'görsel', q(BR, "Bardaklardaki su miktarının küçükten büyüğe sıralanışı hangisidir?"), '1/4 < 1/3 < 1/2', [('1/2 < 1/3 < 1/4', 'Ters.'), ('1/3 < 1/4 < 1/2', '1/4 < 1/3.'), ('1/4 < 1/2 < 1/3', '1/3 < 1/2.')], 'Payda büyük → az su.', gorsel='V10'),
S('K5 · modeller', 'zor', 'görsel', q(BR, "Dördüncü eş bardak 1/6'sına kadar doldurulursa en az su hangi bardakta olur?"), 'Dördüncü bardakta', [('1/4\'üne kadar dolu olanda', '1/6 < 1/4.'), ('1/3\'üne kadar dolu olanda', 'Büyük.'), ('1/2\'sine kadar dolu olanda', 'En çok.')], '1/6 en küçük.', gorsel='V10'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(AY, "1/8 ile 1/3 arasına hangi işaret konmalıdır?"), '<', [('>', 'Ayşe.'), ('=', 'Farklı.'), ('×', 'Karşılaştırma.')], '1/8 < 1/3.', gorsel='V05'),
S('K6 · hata', 'orta', 'görsel', q(AY, "Ayşe'nin hatası nedir?"), 'Paydası büyük olan birim kesri büyük sanmıştır.', [('Payları karşılaştırmıştır.', 'Paylar eşit.'), ('Kesirleri toplamıştır.', 'Karşılaştırma.'), ('Hata yapmamıştır.', '1/8 küçük.')], '8 > 3 ama 1/8 < 1/3.', gorsel='V05'),
S('K6 · hata', 'zor', 'görsel', q(AY, "Ayşe'nin yazdığının doğru olması için 1/8 yerine hangi birim kesir yazılabilir?"), '1/2', [('1/4', '1/4 < 1/3.'), ('1/3', 'Eşit.'), ('1/9', 'Küçük.')], '1/2 > 1/3.', gorsel='V05'),
S('K6 · hata', 'orta', 'metin', "<b>Can \"1/10 > 1/5 çünkü 10 büyüktür\" dedi. Doğru karşılaştırma hangisidir?</b>", '1/10 < 1/5', [('1/10 > 1/5', 'Can.'), ('1/10 = 1/5', 'Farklı.'), ('1/5 < 1/10', 'Ters.')], 'Payda büyük → küçük.'),
S('K6 · hata', 'zor', 'metin', "<b>Elif 1/7, 1/3, 1/5 kesirlerini büyükten küçüğe \"1/7, 1/5, 1/3\" diye sıraladı. Doğru sıralama hangisidir?</b>", '1/3, 1/5, 1/7', [('1/7, 1/5, 1/3', 'Elif.'), ('1/5, 1/3, 1/7', '1/3 en büyük.'), ('1/3, 1/7, 1/5', '1/5 > 1/7.')], 'Payda küçük → büyük.'),
# K7 eksik payda
S('K7 · eksik payda', 'orta', 'görsel', q(EP, "Soldaki kutuya hangisi yazılabilir?"), '7', [('4', '1/4 > 1/5.'), ('5', 'Eşit.'), ('2', '1/2 > 1/5.')], '1/7 < 1/5.', gorsel='V09'),
S('K7 · eksik payda', 'orta', 'görsel', q(EP, "Sağdaki kutuya hangisi yazılabilir?"), '3', [('6', '1/6 < 1/5.'), ('5', 'Eşit.'), ('9', 'Küçük.')], '1/3 > 1/5.', gorsel='V09'),
S('K7 · eksik payda', 'zor', 'görsel', q(EP, "Sağdaki kutuya yazılabilecek 1'den büyük kaç doğal sayı vardır?"), '3', [('4', '2, 3, 4.'), ('5', '5 olmaz.'), ('2', '2, 3, 4.')], '2, 3, 4.', gorsel='V09'),
S('K7 · eksik payda', 'zor', 'görsel', q(EP, "Soldaki kutuya yazılabilecek en küçük doğal sayı kaçtır?"), '6', [('5', 'Eşit.'), ('4', 'Büyük.'), ('10', 'En küçüğü değil.')], '1/6 < 1/5.', gorsel='V09'),
S('K7 · eksik payda', 'kolay', 'metin', "<b>1/▢ > 1/6 olması için ▢ yerine hangisi yazılabilir?</b>", '4', [('6', 'Eşit.'), ('8', 'Küçük.'), ('12', 'Küçük.')], '1/4 > 1/6.'),
# K8 metin
S('K8 · problem', 'kolay', 'metin', "<b>Eş iki ekmekten biri 4, diğeri 8 eş parçaya bölündü. Hangi ekmeğin bir parçası daha büyüktür?</b>", '4 parçaya bölünenin', [('8 parçaya bölünenin', '1/8 küçük.'), ('İkisi eşit', 'Farklı.'), ('Bilinemez', 'Ekmekler eş.')], '1/4 > 1/8.'),
S('K8 · problem', 'orta', 'metin', "<b>Ali bir pastanın 1/5'ini, Deniz aynı büyüklükteki bir pastanın 1/7'sini yedi. Kim daha çok pasta yemiştir?</b>", 'Ali', [('Deniz', '1/7 < 1/5.'), ('İkisi eşit', 'Farklı.'), ('Bilinemez', 'Pastalar eş.')], '1/5 > 1/7.'),
S('K8 · problem', 'zor', 'metin', "<b>Eş uzunlukta üç ipten Ece 1/4'ünü, Can 1/6'sını, Elif 1/3'ünü kesti. En kısa parçayı kim kesmiştir?</b>", 'Can', [('Ece', '1/4 > 1/6.'), ('Elif', 'En uzun.'), ('Hepsi eşit', 'Farklı.')], '1/6 en küçük.'),
S('K8 · problem', 'kolay', 'metin', "<b>1/2 ile 1/9 karşılaştırıldığında hangisi doğrudur?</b>", '1/2 > 1/9', [('1/2 < 1/9', 'Ters.'), ('1/2 = 1/9', 'Farklı.'), ('1/9 > 1/2', 'Ters.')], 'Payda küçük → büyük.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir bahçenin 1/8'ine domates, 1/4'üne biber ekildi. Hangisine daha geniş alan ayrılmıştır?</b>", 'Bibere', [('Domatese', '1/8 < 1/4.'), ('İkisine eşit', 'Farklı.'), ('Bilinemez', 'Aynı bahçe.')], '1/4 > 1/8.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir şerit önce 3, sonra aynı şerit 6 eş parçaya bölünüyor. 6 parçalı şeritteki bir parça, 3 parçalı şeritteki bir parçanın kaçta kaçıdır?</b>", 'Yarısı', [('İki katı', 'Küçük.'), ('Üçte biri', '1/6 ve 1/3.'), ('Eşiti', 'Farklı.')], '1/6 = 1/3\'ün yarısı.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir birim kesrin paydası artarsa kesrin değeri nasıl değişir?</b>", 'Azalır.', [('Artar.', 'Tersi.'), ('Değişmez.', 'Değişir.'), ('İki katına çıkar.', 'Azalır.')], 'Daha küçük parça.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'metin', "<b>Hangisi 1/5'ten büyük <u>değildir</u>?</b>", '1/7', [('1/2', 'Büyük.'), ('1/3', 'Büyük.'), ('1/4', 'Büyük.')], '1/7 < 1/5.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi birim kesir <u>değildir</u>?</b>", '2/5', [('1/5', 'Birim.'), ('1/9', 'Birim.'), ('1/2', 'Birim.')], 'Pay 1 değil.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi <u>yanlıştır</u>?</b>", '1/8 > 1/6', [('1/2 > 1/4', 'Doğru.'), ('1/3 > 1/4', 'Doğru.'), ('1/6 > 1/8', 'Doğru.')], '1/8 < 1/6.'),
S('K2 · iki model', 'kolay', 'görsel', q(DR, "Hangi dairenin boyalı parçası daha küçüktür?"), '1/5\'i boyalı olan', [('1/3\'ü boyalı olan', 'Büyük.'), ('İkisi eşit', 'Farklı.'), ('Bilinemez', 'Daireler eş.')], '1/5 < 1/3.', gorsel='V02'),
]
O_ = [
O('duvar', 'kolay', KD, [("Boyalı parçaları büyükten küçüğe sırala.", 2, '1/1 > 1/2 > 1/3 > 1/4 > 1/6 > 1/8', 'Doğru 2 p.'), ("Kuralı yaz.", 2, 'Payda büyüdükçe parça küçülür.', 'Uygun 2 p.')], gorsel='V01'),
O('daireler', 'kolay', DR, [("Çembere işaret koy.", 2, '>', 'Doğru 2 p.'), ("Neden? Açıkla.", 2, 'Daha az parçaya bölünen dairenin parçası büyük.', 'Uygun 2 p.')], gorsel='V02'),
O('pizza', 'kolay', PZ, [("Kimin dilimi büyük?", 2, 'Ece', 'Doğru 2 p.'), ("Kesirlerle karşılaştır.", 2, '1/4 > 1/6', 'Doğru 2 p.')], gorsel='V03'),
O('sıralama', 'kolay', SR, [("Kutuları doldur.", 3, '1/2, 1/4, 1/7, 1/9', 'Yarısı 1 p.; tamamı 3 p.'), ("1/5'in yerini göster.", 1, '1/4 ile 1/7 arası', 'Doğru 1 p.')], gorsel='V04'),
O('Ayşe', 'kolay', AY, [("Hatayı açıkla.", 2, 'Paydası büyük olanı büyük sandı.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '1/8 < 1/3', 'Doğru 2 p.')], gorsel='V05'),
O('doğrular', 'orta', SD, [("Renkli parçaları sırala.", 2, '1/2 > 1/4 > 1/8', 'Doğru 2 p.'), ("1/4 ile 1/2'nin ilişkisini yaz.", 2, '1/4, 1/2\'nin yarısı', 'Uygun 2 p.')], gorsel='V06'),
O('kareler', 'orta', KA, [("Kesirleri yaz.", 3, '1/4, 1/9, 1/16', 'Her doğru 1 p.'), ("En küçüğü seç.", 1, '1/16', 'Doğru 1 p.')], gorsel='V07'),
O('kurdele', 'orta', KU, [("Kimin parçası uzun?", 2, 'Ece', 'Doğru 2 p.'), ("Açıkla.", 2, '1/3 > 1/5', 'Uygun 2 p.')], gorsel='V08'),
O('eksik', 'orta', EP, [("İki kutuya uygun sayı yaz.", 2, 'ör. 6 ve 4', 'Her doğru 1 p.'), ("Sağ kutuya yazılabilecek bütün sayıları yaz.", 2, '2, 3, 4', 'Doğru 2 p.')], gorsel='V09'),
O('bardak', 'orta', BR, [("Sırala.", 2, '1/2 > 1/3 > 1/4', 'Doğru 2 p.'), ("Açıkla.", 2, 'Payda büyük → az su', 'Uygun 2 p.')], gorsel='V10'),
O('yarış', 'zor', "Ece yolun 1/3'ünü, Can 1/5'ini, Elif 1/4'ünü koştu (yollar eş).", [("Kim en çok koştu?", 2, 'Ece', 'Doğru 2 p.'), ("Büyükten küçüğe sırala.", 2, '1/3 > 1/4 > 1/5', 'Doğru 2 p.')]),
O('bilmece', 'zor', "Paydası 5'ten büyük, 9'dan küçük birim kesirler.", [("Bunları yaz.", 2, '1/6, 1/7, 1/8', 'Doğru 2 p.'), ("En büyüğünü seç.", 2, '1/6', 'Doğru 2 p.')]),
O('model', 'zor', "1/2 ile 1/6 karşılaştırılacak.", [("Model çizerek karşılaştır.", 2, 'Eş şeritlerle', 'Uygun 2 p.'), ("1/2 kaç tane 1/6 eder?", 2, '3', 'Doğru 2 p.')]),
O('hata', 'zor', "Can 1/9 > 1/2 yazdı.", [("Hatayı açıkla.", 2, 'Payda büyük olan küçük.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '1/9 < 1/2', 'Doğru 2 p.')]),
O('pasta', 'zor', "Eş üç pastadan biri 2, biri 5, biri 10 eş dilime bölündü; her birinden bir dilim alındı.", [("Dilimleri sırala.", 2, '1/2 > 1/5 > 1/10', 'Doğru 2 p.'), ("En küçük dilim hangi pastadan?", 2, '10 dilimli', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.6.2', cikti="Birim kesirleri karşılaştırır ve sıralar.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Kesirler', T=T, O_=O_, seed=41162,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Birim kesirleri karşılaştırma ve sıralama; kesir duvarı, daire, pizza, sıralama, hata, sayı doğruları, kareler, kurdele, eksik payda, bardak. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.6.2).")
