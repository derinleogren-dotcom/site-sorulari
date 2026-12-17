# M.4.1.5.8 Eşit olmayan ifadeleri eşitleme · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
ET = "Terazinin sol kefesi aşağıda; sol kefede 15 + 9, sağ kefede 20 kartı var."
KU = "Masada 8 küplük mavi bir kule ve 5 küplük kırmızı bir kule var."
KD = "Kartta 7 × 6 ○ 40 yazıyor. Altında 7 × 6 = 40 + ▢ yazıyor; daire ve kutu boş."
AG = "Terazinin sol kefesi aşağıda; sol kefede 500 g'lık bir ağırlık, sağ kefede iki tane 200 g'lık ağırlık var."
EC = "Pembe tokalı Ece, 12 + 8 ile 15'i eşitlemek için tahtaya \"12 + 8 = 15 + 3\" yazmış. Konuşma balonu boş."
BL = "Kerem'in önünde 14 bilye, Yusuf'un önünde 8 bilye var."
TB = "Tabloda eşit olmayan üç satır var: 36 ÷ 4 ≠ 3 × 2; 5 × 5 ≠ 30; 48 ÷ 6 ≠ 2 × 5. Her satırın yanındaki düzeltme kutusu boş."
IY = "Kartta 48 ÷ 6 ○ 2 × 5 yazıyor. Altında iki yol var: \"Sol tarafa + ▢\" ve \"Sağ taraftan − ▢\"."
SP = "Sol sepette 9 elma, sağ sepette 5 elma var."
SD = "Sayı doğrusu 0'dan 40'a kadar birer birer bölünmüş. 4 × 6 kartı mavi noktayla 24'ü, 5 × 6 kartı turuncu noktayla 30'u gösteriyor; iki nokta arasındaki kutu boş."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 terazi
S('K1 · terazi', 'kolay', 'görsel', q(ET, "Sol kefedeki ifadenin değeri kaçtır?"), '24', [('20', 'Sağ kefe.'), ('6', 'Çıkarma.'), ('135', 'Çarpma.')], '15 + 9.', gorsel='V01'),
S('K1 · terazi', 'orta', 'görsel', q(ET, "Terazinin dengeye gelmesi için sağ kefeye kaç eklenmelidir?"), '4', [('9', 'Sol kefedeki sayı.'), ('5', '25.'), ('24', 'Sol.')], '24 − 20.', gorsel='V01'),
S('K1 · terazi', 'zor', 'görsel', q(ET, "Sağ kefeye hiçbir şey eklemeden denge sağlamak için soldaki 9 yerine hangi sayı yazılmalıdır?"), '5', [('4', 'Fark.'), ('9', 'Eski.'), ('20', 'Sağ.')], '15 + 5 = 20.', gorsel='V01'),
S('K1 · terazi', 'kolay', 'görsel', q(AG, "Sağ kefedeki ağırlıkların toplamı kaç gramdır?"), '400', [('200', 'Bir tane.'), ('500', 'Sol.'), ('900', 'Hepsi.')], '200 + 200.', gorsel='V04'),
S('K1 · terazi', 'orta', 'görsel', q(AG, "Terazinin dengeye gelmesi için sağ kefeye kaç gram eklenmelidir?"), '100', [('200', '600 olur.'), ('500', 'Sol.'), ('300', '700 olur.')], '500 − 400.', gorsel='V04'),
S('K1 · terazi', 'zor', 'görsel', q(AG, "Sağ kefeye bir şey eklemeden denge sağlamak için ne yapılabilir?"), 'Sol kefedeki ağırlık 400 g\'lık bir ağırlıkla değiştirilir.', [('Sol kefeye 100 g eklenir.', 'Daha ağır.'), ('Sağ kefeden 200 g alınır.', 'Fark büyür.'), ('Sol kefedeki ağırlık 600 g\'lıkla değiştirilir.', 'Daha ağır.')], '400 = 400.', gorsel='V04'),
S('K1 · terazi', 'orta', 'metin', "<b>Bir terazinin sol kefesinde 30 + 12, sağ kefesinde 50 var. Dengeyi sağlamak için hangisi yapılmalıdır?</b>", 'Sol kefeye 8 eklenmeli', [('Sol kefeye 12 eklenmeli', '54 olur.'), ('Sağ kefeye 8 eklenmeli', 'Fark büyür.'), ('Sağ kefeye 12 eklenmeli', 'Fark büyür.')], '42 + 8 = 50.'),
# K2 küp/bilye/sepet (taşıma)
S('K2 · eşitleme', 'kolay', 'görsel', q(KU, "Mavi kulede kırmızı kuleden kaç küp fazla vardır?"), '3', [('13', 'Toplam.'), ('5', 'Kırmızı.'), ('8', 'Mavi.')], '8 − 5.', gorsel='V02'),
S('K2 · eşitleme', 'orta', 'görsel', q(KU, "Kuleleri eşitlemek için kırmızı kuleye kaç küp eklenmelidir?"), '3', [('8', 'Mavi.'), ('2', '7.'), ('13', 'Toplam.')], '5 + 3 = 8.', gorsel='V02'),
S('K2 · eşitleme', 'zor', 'görsel', q(KU, "Mavi kuleden kırmızıya küp taşıyarak kuleler neden eşitlenemez?"), 'Toplam 13 küp iki eşit kuleye bölünemez.', [('Mavi kule daha uzun olduğu için.', 'Taşınabilir.'), ('Kırmızı kule 5 küp olduğu için.', 'Toplama bakılır.'), ('Küpler farklı renkte olduğu için.', 'Renk önemsiz.')], '13 tek sayı.', gorsel='V02'),
S('K2 · eşitleme', 'kolay', 'görsel', q(BL, "Kerem'in Yusuf'tan kaç fazla bilyesi vardır?"), '6', [('22', 'Toplam.'), ('3', 'Verilecek.'), ('8', 'Yusuf.')], '14 − 8.', gorsel='V06'),
S('K2 · eşitleme', 'orta', 'görsel', q(BL, "Bilyelerin eşit olması için Kerem, Yusuf'a kaç bilye vermelidir?"), '3', [('6', 'Fark; ikiye bölünür.'), ('8', 'Yusuf.'), ('11', 'Toplam yarısı.')], '11 − 8.', gorsel='V06'),
S('K2 · eşitleme', 'zor', 'görsel', q(BL, "Eşitlendikten sonra her çocuğun kaç bilyesi olur?"), '11', [('14', 'Kerem eski.'), ('8', 'Yusuf eski.'), ('7', '14 ÷ 2.')], '22 ÷ 2.', gorsel='V06'),
S('K2 · eşitleme', 'kolay', 'görsel', q(SP, "Sepetlerin eşit olması için sol sepetten sağ sepete kaç elma taşınmalıdır?"), '2', [('4', 'Fark.'), ('5', 'Sağ.'), ('7', 'Toplam yarısı.')], '9 − 2 = 5 + 2.', gorsel='V09'),
S('K2 · eşitleme', 'orta', 'görsel', q(SP, "Taşıma yapmadan eşitlemek için sağ sepete kaç elma eklenmelidir?"), '4', [('2', 'Taşıma.'), ('9', 'Sol.'), ('14', 'Toplam.')], '5 + 4 = 9.', gorsel='V09'),
S('K2 · eşitleme', 'zor', 'görsel', q(SP, "Sol sepete 2 elma daha konursa sepetleri eşitlemek için sağ sepete kaç elma eklenmelidir?"), '6', [('4', 'Eski fark.'), ('2', 'Eklenen.'), ('11', 'Sol.')], '11 − 5.', gorsel='V09'),
# K4 karşılaştır-düzelt
S('K4 · karşılaştır', 'kolay', 'görsel', q(KD, "Daireye hangi işaret konmalıdır?"), '>', [('<', '42 > 40.'), ('=', '42 ≠ 40.'), ('+', 'Karşılaştırma.')], '42 > 40.', gorsel='V03'),
S('K4 · karşılaştır', 'orta', 'görsel', q(KD, "Alttaki kutuya hangi sayı yazılmalıdır?"), '2', [('42', 'Sol.'), ('40', 'Sağ.'), ('6', 'Çarpan.')], '42 = 40 + 2.', gorsel='V03'),
S('K4 · karşılaştır', 'zor', 'görsel', q(KD, "7 × 6 ile 40'ı eşitlemek için 7 × 6 tarafından ne çıkarılmalıdır?"), '2', [('6', 'Çarpan.'), ('7', 'Çarpan.'), ('42', 'Değer.')], '42 − 2 = 40.', gorsel='V03'),
S('K4 · karşılaştır', 'kolay', 'görsel', q(IY, "Daireye hangi işaret konmalıdır?"), '<', [('>', '8 < 10.'), ('=', '8 ≠ 10.'), ('×', 'Karşılaştırma.')], '8 < 10.', gorsel='V08'),
S('K4 · karşılaştır', 'orta', 'görsel', q(IY, "\"Sol tarafa + ▢\" yolunda kutuya hangi sayı yazılmalıdır?"), '2', [('8', 'Sol.'), ('10', 'Sağ.'), ('18', 'Toplam.')], '8 + 2 = 10.', gorsel='V08'),
S('K4 · karşılaştır', 'zor', 'görsel', q(IY, "İki yolda kutulara yazılan sayılar için hangisi doğrudur?"), 'İkisine de 2 yazılır.', [('Sola 2, sağa 4 yazılır.', 'Fark 2.'), ('Sola 10, sağa 8 yazılır.', 'Fark.'), ('İkisine de 8 yazılır.', 'Fark 2.')], 'Fark 2.', gorsel='V08'),
S('K4 · karşılaştır', 'orta', 'metin', "<b>9 × 4 ○ 40 karşılaştırmasında boşluğa gelecek işaret ve eşitlemek için 9 × 4'e eklenmesi gereken sayı hangisidir?</b>", '<; 4', [('>; 4', '36 < 40.'), ('<; 36', 'Fark.'), ('=; 0', '36 ≠ 40.')], '36 + 4 = 40.'),
# K5 tablo
S('K5 · tablo', 'kolay', 'görsel', q(TB, "Birinci satırda 36 ÷ 4 ile 3 × 2 arasındaki fark kaçtır?"), '3', [('9', 'Sol.'), ('6', 'Sağ.'), ('15', 'Toplam.')], '9 − 6.', gorsel='V07'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "İkinci satırda eşitlik sağlanması için 30'dan kaç çıkarılmalıdır?"), '5', [('25', 'Sol.'), ('30', 'Sağ.'), ('10', '20 olur.')], '30 − 5 = 25.', gorsel='V07'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "Üçüncü satırda 2 × 5 yerine hangi çarpma yazılırsa eşitlik sağlanır?"), '2 × 4', [('2 × 6', '12.'), ('3 × 5', '15.'), ('2 × 3', '6.')], '8 = 8.', gorsel='V07'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "Birinci satırdaki 3 × 2 yerine 3 × ▢ yazılırsa eşitlik için kutuya hangi sayı gelmelidir?"), '3', [('2', 'Eski.'), ('9', 'Değer.'), ('4', '12.')], '3 × 3 = 9.', gorsel='V07'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(EC, "Ece'nin yazdığı sağ tarafın değeri kaçtır?"), '18', [('20', 'Sol.'), ('15', 'Bir sayı.'), ('45', 'Çarpma.')], '15 + 3.', gorsel='V05'),
S('K6 · hata', 'orta', 'görsel', q(EC, "Eşitliğin doğru olması için 3 yerine hangi sayı yazılmalıdır?"), '5', [('3', 'Eski.'), ('2', 'Fark.'), ('8', 'Sol sayı.')], '20 = 15 + 5.', gorsel='V05'),
S('K6 · hata', 'zor', 'görsel', q(EC, "Ece'nin hatası nedir?"), '20 ile 15 arasındaki farkı 3 olarak hesaplamıştır.', [('Toplamayı 21 bulmuştur.', '20.'), ('Çıkarma yapmıştır.', 'Ekledi.'), ('Hata yapmamıştır.', '20 ≠ 18.')], 'Fark 5.', gorsel='V05'),
S('K6 · hata', 'orta', 'metin', "<b>Can, 6 × 7 ile 50'yi eşitlemek için \"6 × 7 + 6 = 50\" yazdı. Doğru eklenmesi gereken sayı kaçtır?</b>", '8', [('6', 'Can.'), ('7', 'Çarpan.'), ('42', 'Değer.')], '42 + 8 = 50.'),
S('K6 · hata', 'zor', 'metin', "<b>Elif, 45 ile 9 × 4'ü eşitlemek için 45'ten 6 çıkardı. Doğru çıkarılması gereken sayı kaçtır?</b>", '9', [('6', 'Elif.'), ('4', 'Çarpan.'), ('36', 'Değer.')], '45 − 9 = 36.'),
# K7 sayı doğrusu
S('K7 · sayı doğrusu', 'kolay', 'görsel', q(SD, "Kutuya, yani iki nokta arasındaki farka hangi sayı yazılmalıdır?"), '6', [('4', 'Çarpan.'), ('5', 'Çarpan.'), ('54', 'Toplam.')], '30 − 24.', gorsel='V10'),
S('K7 · sayı doğrusu', 'orta', 'görsel', q(SD, "4 × 6'yı 5 × 6'ya eşitlemek için 4 × 6'ya ne eklenmelidir?"), 'Bir tane 6', [('Bir tane 4', '28.'), ('Bir tane 5', '29.'), ('İki tane 6', '36.')], '24 + 6 = 30.', gorsel='V10'),
S('K7 · sayı doğrusu', 'zor', 'görsel', q(SD, "Mavi noktayı turuncu noktaya taşımak için 4 × 6 kartındaki 4 yerine hangi sayı yazılmalıdır?"), '5', [('6', '36.'), ('4', 'Eski.'), ('10', '60.')], '5 × 6 = 30.', gorsel='V10'),
S('K7 · sayı doğrusu', 'zor', 'görsel', q(SD, "Turuncu noktayı mavi noktaya getirmek için 5 × 6 kartı hangi kartla değiştirilmelidir?"), '4 × 6', [('5 × 5', '25.'), ('6 × 6', '36.'), ('3 × 6', '18.')], '24.', gorsel='V10'),
# K8 metin
S('K8 · açıklama', 'kolay', 'metin', "<b>18 ile 25'i eşitlemek için 18'e kaç eklenmelidir?</b>", '7', [('5', '23.'), ('43', 'Toplam.'), ('8', '26.')], '25 − 18.'),
S('K8 · açıklama', 'kolay', 'metin', "<b>40 ile 32'yi eşitlemek için 40'tan kaç çıkarılmalıdır?</b>", '8', [('72', 'Toplam.'), ('12', '28.'), ('6', '34.')], '40 − 32.'),
S('K8 · açıklama', 'orta', 'metin', "<b>3 × 8 ile 30'u eşitlemenin iki yolu hangisinde doğru verilmiştir?</b>", '3 × 8\'e 6 eklemek ya da 30\'dan 6 çıkarmak', [('3 × 8\'e 6 eklemek ya da 30\'a 6 eklemek', 'Fark büyür.'), ('3 × 8\'den 6 çıkarmak ya da 30\'dan 6 çıkarmak', 'Fark büyür.'), ('3 × 8\'e 8 eklemek ya da 30\'dan 8 çıkarmak', 'Fark 6.')], '24 ve 30.'),
S('K8 · açıklama', 'zor', 'metin', "<b>Ali'nin 23, Deniz'in 15 kalemi var. Kalemlerin eşit olması için Ali, Deniz'e kaç kalem vermelidir?</b>", '4', [('8', 'Fark.'), ('19', 'Yarısı.'), ('2', 'Az.')], '19 − 15.'),
S('K8 · açıklama', 'orta', 'metin', "<b>56 ÷ 8 ile 2 × 5'i eşitlemek için 56 ÷ 8'e kaç eklenmelidir?</b>", '3', [('7', 'Sol.'), ('10', 'Sağ.'), ('2', '9.')], '7 + 3 = 10.'),
S('K8 · açıklama', 'zor', 'metin', "<b>Bir sınıfta 17 kız, 11 erkek öğrenci var. Kız ve erkek sayısını eşitlemek için kaç erkek öğrenci daha gelmelidir?</b>", '6', [('3', 'Taşıma değil.'), ('28', 'Toplam.'), ('14', 'Yarısı.')], '17 − 11.'),
S('K8 · açıklama', 'kolay', 'metin', "<b>Hangi ifade 15 ile eşittir?</b>", '10 + 5', [('10 + 4', '14.'), ('10 + 6', '16.'), ('3 × 4', '12.')], '15.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'görsel', q(SP, "Hangisi sepetleri eşitlemenin bir yolu <u>değildir</u>?"), 'Sağ sepetten 4 elma çıkarmak', [('Sol sepetten sağa 2 elma taşımak', 'Eşitler.'), ('Sağ sepete 4 elma eklemek', 'Eşitler.'), ('Sol sepetten 4 elma çıkarmak', 'Eşitler.')], 'Sağ 1 olur.', gorsel='V09'),
S('K3 · olumsuz', 'zor', 'metin', "<b>24 ile 6 × 5'i eşitlemek için hangisi yapılamaz, yani hangisi eşitliği <u>sağlamaz</u>?</b>", '6 × 5\'e 6 eklemek', [('24\'e 6 eklemek', 'Sağlar.'), ('6 × 5\'ten 6 çıkarmak', 'Sağlar.'), ('6 × 5 yerine 6 × 4 yazmak', 'Sağlar.')], '36 ≠ 24.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangi ifade 20'ye eşit <u>değildir</u>?</b>", '4 × 6', [('4 × 5', '20.'), ('25 − 5', '20.'), ('40 ÷ 2', '20.')], '24.'),
S('K4 · karşılaştır', 'kolay', 'metin', "<b>5 × 3 ○ 12 karşılaştırmasında boşluğa hangi işaret gelir?</b>", '>', [('<', '15 > 12.'), ('=', '15 ≠ 12.'), ('−', 'Karşılaştırma.')], '15 > 12.'),
S('K5 · tablo', 'kolay', 'metin', "<b>27 ile 30'u eşitlemek için 27'ye kaç eklenmelidir?</b>", '3', [('7', '34.'), ('57', 'Toplam.'), ('30', 'Sağ.')], '30 − 27.'),
S('K7 · sayı doğrusu', 'orta', 'metin', "<b>Sayı doğrusunda 3 × 7 ile 4 × 7 arasındaki fark kaçtır?</b>", '7', [('3', 'Çarpan.'), ('4', 'Çarpan.'), ('49', 'Toplam.')], '28 − 21.'),
S('K6 · hata', 'zor', 'metin', "<b>Ece, 9 × 3 ile 4 × 8'i eşitlemek için 9 × 3'e 4 ekledi. Doğru eklenmesi gereken sayı kaçtır?</b>", '5', [('4', 'Ece.'), ('8', 'Çarpan.'), ('59', 'Toplam.')], '32 − 27.'),
]
O_ = [
O('terazi', 'kolay', ET, [("Sol kefenin değerini bul.", 2, '24', 'Doğru 2 p.'), ("Dengeyi sağlamanın iki yolunu yaz.", 2, 'Sağa 4 ekle; soldan 4 çıkar', 'Her yol 1 p.')], gorsel='V01'),
O('küpler', 'kolay', KU, [("Farkı bul.", 2, '3', 'Doğru 2 p.'), ("Eşitlemenin bir yolunu açıkla.", 2, 'Kırmızıya 3 ekle', 'Uygun 2 p.')], gorsel='V02'),
O('kart', 'kolay', KD, [("Daireyi ve kutuyu doldur.", 2, '>; 2', 'Her doğru 1 p.'), ("Başka bir yol yaz.", 2, '7 × 6\'dan 2 çıkar', 'Uygun 2 p.')], gorsel='V03'),
O('ağırlık', 'kolay', AG, [("Farkı bul.", 2, '100 g', 'Doğru 2 p.'), ("Dengenin iki yolunu yaz.", 2, 'Sağa 100 g ekle; soldan 100 g çıkar', 'Her yol 1 p.')], gorsel='V04'),
O('Ece', 'kolay', EC, [("Hatayı açıkla.", 2, 'Farkı 3 buldu, 5 olmalı.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '12 + 8 = 15 + 5', 'Doğru 2 p.')], gorsel='V05'),
O('bilye', 'orta', BL, [("Kaç bilye verilmeli?", 2, '3', 'Doğru 2 p.'), ("Neden farkın yarısı? Açıkla.", 2, 'Biri azalır, diğeri artar.', 'Uygun 2 p.')], gorsel='V06'),
O('tablo', 'orta', TB, [("Her satırı düzelt.", 3, '+3; −5; +2 (ya da karşılığı)', 'Her doğru 1 p.'), ("Bir düzeltmeyi açıkla.", 1, 'Fark kadar ekledim', 'Uygun 1 p.')], gorsel='V07'),
O('iki yol', 'orta', IY, [("İşareti ve iki kutuyu doldur.", 2, '<; 2; 2', 'Tümü 2 p.'), ("Neden ikisi de 2?", 2, 'Fark 2.', 'Uygun 2 p.')], gorsel='V08'),
O('sepet', 'orta', SP, [("Taşıma ile eşitle.", 2, '2 elma', 'Doğru 2 p.'), ("Ekleme ile eşitle.", 2, 'Sağa 4', 'Doğru 2 p.')], gorsel='V09'),
O('doğru', 'orta', SD, [("Kutuyu doldur.", 2, '6', 'Doğru 2 p.'), ("Farkın neden 6 olduğunu açıkla.", 2, 'Bir tane 6 fazla.', 'Uygun 2 p.')], gorsel='V10'),
O('para', 'zor', "Elif'in 45 ₺'si, Can'ın 27 ₺'si var.", [("Elif Can'a kaç lira vermeli?", 2, '9', 'Doğru 2 p.'), ("Sonunda her birinin kaç lirası olur?", 2, '36', 'Doğru 2 p.')]),
O('ifade', 'zor', "8 × 7 ve 60", [("Karşılaştır.", 2, '56 < 60', 'Doğru 2 p.'), ("Eşitlemenin iki yolunu yaz.", 2, '+4 ya da 60 − 4', 'Her yol 1 p.')]),
O('çarpan', 'zor', "6 × 9 ≠ 6 × 7", [("Farkı bul.", 2, '12', 'Doğru 2 p.'), ("Sağda hangi çarpan değişmeli?", 2, '7 yerine 9', 'Uygun 2 p.')]),
O('hata', 'zor', "Can 35 ile 50'yi eşitlemek için 35'ten 15 çıkardı.", [("Hatayı açıkla.", 2, 'Küçük sayıdan çıkardı; eklemeli.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '35 + 15 = 50', 'Doğru 2 p.')]),
O('üret', 'zor', "Eşit olmayan iki ifade yazılacak ve eşitlenecek.", [("İki ifade yaz.", 2, 'ör. 4 × 5 ve 26', 'Uygun 2 p.'), ("Eşitle ve açıkla.", 2, 'ör. +6', 'Uygun 2 p.')]),
]
derle(kod='M.4.1.5.8', cikti="Aralarında eşitlik durumu olmayan iki matematiksel ifadenin eşit olması için yapılması gereken işlemleri açıklar.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Eşitlik', T=T, O_=O_, seed=41158,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Eşit olmayan ifadeleri eşitleme; terazi, küp, karşılaştır-düzelt, taşıma, tablo, iki yol, sayı doğrusu. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.8).")
