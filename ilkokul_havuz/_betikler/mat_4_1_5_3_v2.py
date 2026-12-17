# M.4.1.5.3 10, 100, 1000'e zihinden bölme · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
BT = "Basamak tablosunun üst satırında 45 000 yazıyor. Yanında ÷ 10 kartı var; oklar rakamları bir basamak sağa taşıyor. Alt satırdaki kutular boş."
KD = "Üç kartta 72 000 ÷ 10, 72 000 ÷ 100 ve 72 000 ÷ 1000 yazıyor. Kartların altındaki kutular boş."
TB = "Tablonun satır başlarında 8000, 36 000 ve 90 000; sütun başlarında 10, 100 ve 1000 yazıyor. Dokuz hücre boş; her hücreye satırdaki sayının sütundaki sayıya bölümü yazılacak."
BN = "\"25 000 ₺\" kartının yanında 100 ₺'lik banknot destesi var. \"Kaç tane?\" kutusu boş."
EC = "Pembe tokalı Ece tahtaya \"40 000 ÷ 100 = 40\" yazmış. Yanındaki konuşma balonu boş."
EK = "İki eşitlikte kutular boş: ▢ ÷ 1000 = 63 ve 84 000 ÷ ▢ = 840."
MK = "İşlem makinesinin üstünde ÷ 1000 yazıyor. Birinci satırda girdi 57 000, çıktı kutusu boş; ikinci satırda girdi kutusu boş, çıktı 9."
KL = "Kütüphanede \"12 000 kitap\" kartı var. Kolilerin üstünde \"100 kitap\" yazıyor. \"Kaç koli?\" kutusu boş."
ES = "Solda 30 000 ÷ 10, 30 000 ÷ 100 ve 30 000 ÷ 1000 işlemleri; sağda karışık sırada 30, 3000 ve 300 sonuçları var."
SM = "Rakam kartlarıyla 68 000 ÷ 100 yazılmış. Bölünenin son iki sıfırı ve bölenin iki sıfırı kırmızıyla çizilmiş; sonuç kutusu boş."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 ÷10
S('K1 · 10 ile', 'kolay', 'görsel', q(BT, "Alt satırda hangi sayı oluşur?"), '4500', [('450', '÷ 100 değil.'), ('45', '÷ 1000 değil.'), ('450 000', 'Bölme küçültür.')], '45 000 ÷ 10.', gorsel='V01'),
S('K1 · 10 ile', 'orta', 'görsel', q(BT, "Kaydırmadan sonra 4 rakamı hangi basamakta olur?"), 'Binler', [('On binler', 'Sağa kaydı.'), ('Yüzler', '5 yüzlerde.'), ('Onlar', '4500.')], '4500.', gorsel='V01'),
S('K1 · 10 ile', 'zor', 'görsel', q(BT, "Oklar rakamları iki basamak daha sağa taşırsa sayı kaç olur?"), '45', [('450', 'Toplam üç basamak.'), ('4500', 'Bir kaydırma.'), ('4', 'Kaydırma rakam silmez.')], '45 000 ÷ 1000.', gorsel='V01'),
S('K1 · 10 ile', 'kolay', 'görsel', q(KD, "Soldaki kartın altına hangi sayı yazılmalıdır?"), '7200', [('720', '÷ 100.'), ('72', '÷ 1000.'), ('720 000', 'Bölme.')], '72 000 ÷ 10.', gorsel='V02'),
S('K1 · 10 ile', 'kolay', 'metin', "<b>6300 ÷ 10 işleminin sonucu kaçtır?</b>", '630', [('63', '÷ 100.'), ('6300', 'Bir sıfır silinir.'), ('63 000', 'Bölme.')], '630.'),
S('K1 · 10 ile', 'orta', 'metin', "<b>Bir kutuda 10 kalem var. 2400 kalem kaç kutu eder?</b>", '240', [('24', '÷ 100.'), ('2400', 'Bölünür.'), ('24 000', 'Bölünür.')], '2400 ÷ 10.'),
# K2 ÷100
S('K2 · 100 ile', 'kolay', 'görsel', q(KD, "Ortadaki kartın altına hangi sayı yazılmalıdır?"), '720', [('7200', '÷ 10.'), ('72', '÷ 1000.'), ('7 200 000', 'Bölme.')], '72 000 ÷ 100.', gorsel='V02'),
S('K2 · 100 ile', 'kolay', 'görsel', q(BN, "25 000 ₺ kaç tane 100 ₺'lik banknot eder?"), '250', [('25', '÷ 1000.'), ('2500', '÷ 10.'), ('2 500 000', 'Bölme.')], '25 000 ÷ 100.', gorsel='V04'),
S('K2 · 100 ile', 'orta', 'görsel', q(BN, "Aynı para 10 ₺'lik banknotlarla ödenseydi kaç banknot gerekirdi?"), '2500', [('250', '100 ₺.'), ('25', '1000 ₺.'), ('25 000', '1 ₺.')], '25 000 ÷ 10.', gorsel='V04'),
S('K2 · 100 ile', 'zor', 'görsel', q(BN, "Desteden 40 banknot harcanırsa kalan banknotlar kaç lira eder?"), '21 000', [('210', 'Banknot sayısı.'), ('24 960', '40 ₺ değil.'), ('4000', 'Harcanan.')], '210 × 100.', gorsel='V04'),
S('K2 · 100 ile', 'kolay', 'görsel', q(KL, "Kitaplar için kaç koli gerekir?"), '120', [('12', '÷ 1000.'), ('1200', '÷ 10.'), ('1 200 000', 'Bölme.')], '12 000 ÷ 100.', gorsel='V08'),
S('K2 · 100 ile', 'orta', 'görsel', q(KL, "Kolilerin her birine 100 yerine 1000 kitap konsaydı kaç koli gerekirdi?"), '12', [('120', '100\'lük.'), ('1200', '÷ 10.'), ('1', 'Fazla küçük.')], '12 000 ÷ 1000.', gorsel='V08'),
S('K8 · problem', 'zor', 'görsel', q(KL, "Kitaplığa 3000 kitap daha gelirse, bütün kitaplar için kaç koli gerekir?"), '150', [('120', 'Yeni kitaplar da.'), ('30', 'Yalnız yeniler.'), ('1500', '÷ 10.')], '15 000 ÷ 100.', gorsel='V08'),
S('K2 · 100 ile', 'kolay', 'görsel', q(SM, "Sonuç kutusuna hangi sayı yazılmalıdır?"), '680', [('68', '÷ 1000.'), ('6800', '÷ 10.'), ('6 800 000', 'Bölme.')], '68 000 ÷ 100.', gorsel='V10'),
S('K2 · 100 ile', 'orta', 'görsel', q(SM, "Bölünenden neden tam iki sıfır çizilmiştir?"), 'Bölende iki sıfır olduğu için.', [('Bölünende üç sıfır olduğu için.', 'Bölene bakılır.'), ('Sonuç çift sayı olsun diye.', 'Kural değil.'), ('68 iki basamaklı olduğu için.', 'Bölene bakılır.')], 'Eşit sayıda sıfır silinir.', gorsel='V10'),
S('K2 · 100 ile', 'zor', 'görsel', q(SM, "Aynı yolla 68 000 ÷ 1000 yapılsaydı bölünenden kaç sıfır çizilir ve sonuç kaç olurdu?"), '3 sıfır; 68', [('2 sıfır; 680', 'Bölende 3 sıfır.'), ('3 sıfır; 680', '68.'), ('1 sıfır; 6800', 'Üç sıfır.')], 'Üç sıfır silinir.', gorsel='V10'),
S('K2 · 100 ile', 'orta', 'metin', "<b>53 000 ÷ 100 işleminin sonucu kaçtır?</b>", '530', [('53', '÷ 1000.'), ('5300', '÷ 10.'), ('5 300 000', 'Bölme.')], '530.'),
# K4 ÷1000
S('K4 · 1000 ile', 'kolay', 'görsel', q(KD, "Sağdaki kartın altına hangi sayı yazılmalıdır?"), '72', [('720', '÷ 100.'), ('7200', '÷ 10.'), ('7', 'Rakam silinmez.')], '72 000 ÷ 1000.', gorsel='V02'),
S('K4 · 1000 ile', 'orta', 'görsel', q(MK, "Birinci satırdaki çıktı kutusuna hangi sayı yazılmalıdır?"), '57', [('570', '÷ 100.'), ('5700', '÷ 10.'), ('5', 'Rakam silinmez.')], '57 000 ÷ 1000.', gorsel='V07'),
S('K4 · 1000 ile', 'zor', 'görsel', q(MK, "İkinci satırdaki girdi kutusuna hangi sayı yazılmalıdır?"), '9000', [('900', '900 ÷ 1000 tam değil.'), ('90 000', '90.'), ('9', 'Girdi.')], '9 × 1000.', gorsel='V07'),
S('K4 · 1000 ile', 'kolay', 'görsel', q(MK, "Makineye 4000 girerse çıktı kaç olur?"), '4', [('40', '÷ 100.'), ('400', '÷ 10.'), ('4000', 'Bölünür.')], '4000 ÷ 1000.', gorsel='V07'),
S('K4 · 1000 ile', 'orta', 'metin', "<b>Bir kilogram 1000 gramdır. 26 000 gram kaç kilogramdır?</b>", '26', [('260', '÷ 100.'), ('2600', '÷ 10.'), ('26 000', 'Bölünür.')], '26 000 ÷ 1000.'),
S('K4 · 1000 ile', 'zor', 'metin', "<b>Bir fabrika 85 000 vidayı 1000'erli kutulara koydu. Kutuların 30'u satıldı. Kaç kutu kaldı?</b>", '55', [('85', 'Satılan çıkarılır.'), ('850', '÷ 100.'), ('820', '850 − 30.')], '85 − 30.'),
# K5 tablo/örüntü
S('K5 · tablo', 'kolay', 'görsel', q(TB, "8000 satırı ile 10 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '800', [('80', '÷ 100.'), ('8', '÷ 1000.'), ('80 000', 'Bölme.')], '8000 ÷ 10.', gorsel='V03'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "36 000 satırı ile 100 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '360', [('36', '÷ 1000.'), ('3600', '÷ 10.'), ('306', 'Sıfırlar sondan silinir.')], '36 000 ÷ 100.', gorsel='V03'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "90 000 satırındaki üç hücreye yazılacak sayıların toplamı kaçtır?"), '9990', [('999', 'Sıfırlar.'), ('9900', '+ 90.'), ('9090', '+ 900.')], '9000 + 900 + 90.', gorsel='V03'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "Tablodaki hangi hücreye 36 yazılır?"), '36 000 satırı, 1000 sütunu', [('36 000 satırı, 100 sütunu', '360.'), ('36 000 satırı, 10 sütunu', '3600.'), ('8000 satırı, 1000 sütunu', '8.')], '36 000 ÷ 1000.', gorsel='V03'),
S('K5 · tablo', 'orta', 'görsel', q(ES, "30 000 ÷ 100 işlemi sağdaki hangi sonuçla eşleşir?"), '300', [('30', '÷ 1000.'), ('3000', '÷ 10.'), ('Hiçbiri', '300.')], '300.', gorsel='V09'),
S('K5 · tablo', 'kolay', 'görsel', q(ES, "30 000 ÷ 10 işlemi sağdaki hangi sonuçla eşleşir?"), '3000', [('30', '÷ 1000.'), ('300', '÷ 100.'), ('Hiçbiri', '3000.')], '3000.', gorsel='V09'),
S('K5 · tablo', 'zor', 'görsel', q(ES, "Bölen 10'dan 100'e, 100'den 1000'e çıktıkça sonuçlar nasıl değişir?"), 'Her seferinde 10\'da birine iner.', [('Her seferinde 10 katına çıkar.', 'Küçülür.'), ('Her seferinde 10 azalır.', 'Kat olarak.'), ('Her seferinde yarısına iner.', '10\'da bir.')], '3000, 300, 30.', gorsel='V09'),
S('K5 · tablo', 'orta', 'metin', "<b>50 000, 5000, 500, ... örüntüsünde sonraki terim kaçtır?</b>", '50', [('5', 'Bir adım.'), ('0', '÷ 10.'), ('400', '÷ 10.')], '500 ÷ 10.'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(EC, "40 000 ÷ 100 işleminin doğru sonucu kaçtır?"), '400', [('40', 'Fazla sıfır silinmiş.'), ('4000', '÷ 10.'), ('4', 'Çok fazla silinmiş.')], '40 000 ÷ 100.', gorsel='V05'),
S('K6 · hata', 'orta', 'görsel', q(EC, "Ece'nin hatası nedir?"), 'Bölünenden iki yerine üç sıfır silmiştir.', [('Bölünenden bir sıfır silmiştir.', '4000 olurdu.'), ('Hiç sıfır silmemiştir.', '40 000 olurdu.'), ('Çarpma yapmıştır.', '4 000 000 olurdu.')], '40 = 40 000 ÷ 1000.', gorsel='V05'),
S('K6 · hata', 'zor', 'görsel', q(EC, "Ece'nin bulduğu sonuç, aşağıdaki işlemlerden hangisinin doğru sonucudur?"), '40 000 ÷ 1000', [('40 000 ÷ 10', '4000.'), ('4000 ÷ 10', '400.'), ('400 ÷ 100', '4.')], '40.', gorsel='V05'),
S('K6 · hata', 'orta', 'metin', "<b>Kerem \"70 000 ÷ 1000 = 700\" yazdı. Doğru sonuç kaçtır?</b>", '70', [('700', 'Bir sıfır eksik silinmiş.'), ('7000', '÷ 10.'), ('7', 'Fazla.')], '70.'),
S('K6 · hata', 'zor', 'metin', "<b>Elif \"20 500 ÷ 100 = 25\" yazdı. Doğru sonuç kaçtır?</b>", '205', [('25', 'Ortadaki 0 silinmez.'), ('2050', '÷ 10.'), ('250', 'Ortadaki 0 korunur.')], 'Yalnız sondaki iki sıfır.'),
# K7 eksik sayı
S('K7 · eksik sayı', 'orta', 'görsel', q(EK, "Birinci eşitlikteki kutuya hangi sayı yazılmalıdır?"), '63 000', [('6300', '6300 ÷ 1000 = 63 olmaz.'), ('630', 'Fazla küçük.'), ('630 000', '630.')], '63 × 1000.', gorsel='V06'),
S('K7 · eksik sayı', 'kolay', 'görsel', q(EK, "İkinci eşitlikteki kutuya hangi sayı yazılmalıdır?"), '100', [('10', '8400.'), ('1000', '84.'), ('840', '100.')], '84 000 ÷ 100.', gorsel='V06'),
S('K7 · eksik sayı', 'zor', 'görsel', q(EK, "İkinci eşitlikte sonuç 840 yerine 84 olsaydı kutuya hangi sayı yazılırdı?"), '1000', [('100', '840.'), ('10', '8400.'), ('10 000', 'Fazla.')], '84 000 ÷ 1000.', gorsel='V06'),
S('K7 · eksik sayı', 'zor', 'görsel', q(EK, "Birinci eşitlikte 1000 yerine 100 yazılsaydı kutuya hangi sayı yazılırdı?"), '6300', [('63 000', '630.'), ('630', 'Küçük.'), ('63', 'Bölüm.')], '63 × 100.', gorsel='V06'),
S('K7 · eksik sayı', 'orta', 'metin', "<b>▢ ÷ 10 = 4700 ise ▢ kaçtır?</b>", '47 000', [('470', 'Bölme.'), ('4700', 'Bölüm.'), ('470 000', '47 000.')], '4700 × 10.'),
# K8 problem
S('K8 · problem', 'kolay', 'metin', "<b>Bir paket 10 peçetedir. 900 peçete kaç paket eder?</b>", '90', [('9', '÷ 100.'), ('900', 'Bölünür.'), ('9000', 'Çarpma.')], '900 ÷ 10.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir rulo 100 metredir. 7000 metre kablo kaç rulo eder?</b>", '70', [('7', '÷ 1000.'), ('700', '÷ 10.'), ('7000', 'Bölünür.')], '7000 ÷ 100.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir kitapçı 40 000 ₺'lik kitabı 1000 ₺'lik paketlerle aldı. Paketlerin 15'i satıldı. Kalan paketler kaç lira eder?</b>", '25 000', [('25', 'Paket sayısı.'), ('15 000', 'Satılan.'), ('39 985', 'Paket çıkarılır.')], '25 × 1000.'),
S('K8 · problem', 'kolay', 'metin', "<b>3000 metre kaç tane 1000 metredir?</b>", '3', [('30', '÷ 100.'), ('300', '÷ 10.'), ('3000', 'Bölünür.')], '3000 ÷ 1000.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir okul 18 000 ₺ ile 100 ₺'lik kitaplardan alacak. En çok kaç kitap alabilir?</b>", '180', [('18', '÷ 1000.'), ('1800', '÷ 10.'), ('1080', 'Sıfırlar sondan.')], '18 000 ÷ 100.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'metin', "<b>Hangisinin sonucu 500 <u>değildir</u>?</b>", '50 000 ÷ 1000', [('5000 ÷ 10', '500.'), ('50 000 ÷ 100', '500.'), ('500 000 ÷ 1000', '500.')], '50.'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangisi 1000'e bölündüğünde sonucu bir doğal sayı <u>olmaz</u>?</b>", '45 500', [('45 000', '45.'), ('9000', '9.'), ('80 000', '80.')], 'Son üç basamak sıfır değil.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisinin sonucu 60 <u>değildir</u>?</b>", '6000 ÷ 10', [('600 ÷ 10', '60.'), ('6000 ÷ 100', '60.'), ('60 000 ÷ 1000', '60.')], '600.'),
S('K5 · tablo', 'zor', 'görsel', q(ES, "Sağdaki üç sonucun toplamı kaçtır?"), '3330', [('333', 'Sıfırlar korunur.'), ('3300', '+ 30.'), ('3030', '+ 300.')], '3000 + 300 + 30.', gorsel='V09'),
]
O_ = [
O('kaydırma', 'kolay', BT, [("Alt satırı doldur.", 2, '4500', 'Doğru 2 p.'), ("Rakamların neden sağa kaydığını açıkla.", 2, '÷ 10 her basamağı 10\'da birine indirir.', 'Uygun 2 p.')], gorsel='V01'),
O('kartlar', 'kolay', KD, [("Kutuları doldur.", 3, '7200, 720, 72', 'Her doğru 1 p.'), ("Kuralı yaz.", 1, 'Bölendeki sıfır kadar sıfır silinir.', 'Uygun 1 p.')], gorsel='V02'),
O('tablo', 'kolay', TB, [("36 000 satırını doldur.", 3, '3600, 360, 36', 'Her doğru 1 p.'), ("Bir örüntü yaz.", 1, 'Bölen 10 katına çıkınca bölüm 10\'da birine iner.', 'Uygun 1 p.')], gorsel='V03'),
O('banknot', 'kolay', BN, [("Kaç banknot?", 2, '250', 'Doğru 2 p.'), ("10 ₺'lik olsaydı?", 2, '2500', 'Doğru 2 p.')], gorsel='V04'),
O('Ece', 'kolay', EC, [("Hatayı açıkla.", 2, 'Fazla sıfır sildi.', 'Uygun 2 p.'), ("Doğru sonucu yaz.", 2, '400', 'Doğru 2 p.')], gorsel='V05'),
O('eksik', 'orta', EK, [("Kutuları doldur.", 2, '63 000 ve 100', 'Her doğru 1 p.'), ("Birini nasıl bulduğunu açıkla.", 2, 'Ters işlem: 63 × 1000', 'Uygun 2 p.')], gorsel='V06'),
O('makine', 'orta', MK, [("Kutuları doldur.", 2, '57 ve 9000', 'Her doğru 1 p.'), ("Girdiyi nasıl bulduğunu açıkla.", 2, 'Çıktı × 1000', 'Uygun 2 p.')], gorsel='V07'),
O('koli', 'orta', KL, [("Kaç koli?", 2, '120', 'Doğru 2 p.'), ("1000'lik koliyle kaç?", 2, '12', 'Doğru 2 p.')], gorsel='V08'),
O('eşleştir', 'orta', ES, [("Eşleştir.", 3, '3000, 300, 30', 'Her doğru 1 p.'), ("Örüntüyü açıkla.", 1, 'Her seferinde 10\'da bir.', 'Uygun 1 p.')], gorsel='V09'),
O('sıfır silme', 'orta', SM, [("Sonucu yaz.", 2, '680', 'Doğru 2 p.'), ("Neden iki sıfır silindi?", 2, 'Bölende iki sıfır var.', 'Uygun 2 p.')], gorsel='V10'),
O('depo', 'zor', "Bir depoda 64 000 kg un var; 1000 kg'lık çuvallara ve 100 kg'lık torbalara konabilir.", [("Kaç çuval olur?", 2, '64', 'Doğru 2 p.'), ("Kaç torba olur?", 2, '640', 'Doğru 2 p.')]),
O('hata', 'zor', "Can 30 600 ÷ 100 = 36 yazdı.", [("Hatayı bul.", 2, 'Ortadaki 0\'ı sildi.', 'Uygun 2 p.'), ("Doğru sonucu yaz.", 2, '306', 'Doğru 2 p.')]),
O('örüntü', 'zor', "90 000, 9000, 900, ...", [("Sonraki iki terimi yaz.", 2, '90, 9', 'Her doğru 1 p.'), ("Kuralı açıkla.", 2, 'Her terim ÷ 10.', 'Uygun 2 p.')]),
O('karşılaştır', 'zor', "A: 48 000 ÷ 10, B: 48 000 ÷ 100, C: 48 000 ÷ 1000", [("Üçünü hesapla.", 3, '4800, 480, 48', 'Her doğru 1 p.'), ("En büyük hangisi, neden?", 1, 'A; bölen en küçük.', 'Uygun 1 p.')]),
O('para', 'zor', "Bir okul 75 000 ₺ topladı. 1000 ₺'lik bursları öğrencilere verecek.", [("Kaç burs?", 2, '75', 'Doğru 2 p.'), ("100 ₺'lik hediye kartı olsaydı kaç?", 2, '750', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.5.3', cikti="Son üç basamağı sıfır olan en çok beş basamaklı doğal sayıları 10, 100 ve 1000'e zihinden böler.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Bölme işlemi', T=T, O_=O_, seed=41153,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="10, 100, 1000'e zihinden bölme; basamak kayması, örüntü, tablo, para, hata, eksik sayı, makine, sıfır silme. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.3).")
