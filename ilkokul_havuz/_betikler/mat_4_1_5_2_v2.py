# M.4.1.5.2 Dört basamaklı ÷ bir basamaklı · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
SB = "Bölme şablonunda 1548 ÷ 6 işlemi var. Bölüm ve ara adımların kutuları boş."
BL = "2 binlik ve 4 yüzlük bloktan oluşan 2400 sayısı var. Altında 4 boş tabak dizili."
KL = "Bölme şablonunda 2350 ÷ 7 işlemi var. Bölüm kutuları ve kırmızı çerçeveli kalan kutusu boş."
TB = "Bölme tablosunun satır başlarında 1600, 4800 ve 7200; sütun başlarında 2, 4 ve 8 yazıyor. Dokuz hücre boş; her hücreye satırdaki sayının sütundaki sayıya bölümü yazılacak."
CF = "Çiftlikte tavukların yanında \"1260 yumurta\" kartı ve 6'lık (2 sıra, 3 sütun) bir yumurta kolisi var. Sonuç kutusu boş."
YS = "Kırmızı tişörtlü Yusuf tahtaya \"3618 ÷ 9 = 42\" yazmış. Yanındaki konuşma balonu boş."
KB = "\"1248 ₺\" kartından çıkan oklar 4 kumbaraya gidiyor; para kumbaralara eşit paylaştırılacak. Her kumbaranın altındaki kutu boş."
SG = "Kartta 4375 ÷ 8 işleminin bölümü 546, kalanı 7 olarak verilmiş. Altında sağlama için 546 × 8 + 7 = ▢ yazılmış."
EB = "Kartta ▢ ÷ 7 = 1205 eşitliği var. Kutu boş."
KT = "Kütüphanedeki kitaplığın yanında \"2736 kitap\" kartı ve \"÷ 9 raf\" kartı var; kitaplar 9 rafa eşit dizilecek. Sonuç kutusu boş."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 şablon
S('K1 · şablon', 'kolay', 'görsel', q(SB, "İşlemin bölümü kaçtır?"), '258', [('248', '248 × 6 = 1488.'), ('268', '268 × 6 = 1608.'), ('358', 'Fazla.')], '258 × 6 = 1548.', gorsel='V01'),
S('K1 · şablon', 'kolay', 'görsel', q(SB, "Bölme işlemine bölünenin hangi kısmından başlanır?"), '15', [('1', '1 içinde 6 yok.'), ('154', 'İlk 15 yeter.'), ('8', 'Soldan başlanır.')], '15 ÷ 6 = 2.', gorsel='V01'),
S('K1 · şablon', 'orta', 'görsel', q(SB, "İlk adımda 15'in içinde 6 kaç kez vardır ve kaç artar?"), '2 kez, 3 artar', [('3 kez, 0 artar', '18 > 15.'), ('2 kez, 1 artar', '15 − 12 = 3.'), ('1 kez, 9 artar', '2 kez sığar.')], '2 × 6 = 12.', gorsel='V01'),
S('K1 · şablon', 'zor', 'görsel', q(SB, "Bölünen 1548 yerine 1554 olsaydı bölüm kaç olurdu?"), '259', [('258', '1554 ÷ 6 = 259.'), ('260', '1560.'), ('264', '1584.')], '1548 + 6.', gorsel='V01'),
S('K1 · şablon', 'kolay', 'görsel', q(KT, "Her rafa kaç kitap dizileceğini bulmak için hangi işlem yapılır?"), '2736 ÷ 9', [('2736 × 9', 'Paylaştırma.'), ('2736 − 9', 'Paylaştırma.'), ('2736 + 9', 'Paylaştırma.')], 'Eşit paylaştırma: bölme.', gorsel='V10'),
S('K1 · şablon', 'orta', 'metin', "<b>5355 ÷ 5 işleminin bölümü kaçtır?</b>", '1071', [('1701', '8505.'), ('171', '855.'), ('1061', '5305.')], '1071 × 5 = 5355.'),
S('K1 · şablon', 'zor', 'metin', "<b>6534 ÷ 9 işleminin bölümü kaçtır?</b>", '726', [('716', '6444.'), ('736', '6624.'), ('762', '6858.')], '726 × 9 = 6534.'),
# K2 paylaştırma
S('K2 · paylaştırma', 'kolay', 'görsel', q(BL, "Bloklar 4 tabağa eşit paylaştırılırsa her tabağa ne kadar düşer?"), '600', [('6', 'Yüzlükler.'), ('60', '60 × 4 = 240.'), ('500', '2000 ÷ 4.')], '2400 ÷ 4.', gorsel='V02'),
S('K2 · paylaştırma', 'orta', 'görsel', q(BL, "Paylaştırmaya başlamadan önce binlik bloklar ne yapılmalıdır?"), 'Her biri 10 yüzlüğe bozulmalıdır.', [('Her biri 10 onluğa bozulmalıdır.', '1 binlik = 10 yüzlük.'), ('İki tabağa birer tane konmalıdır.', 'Eşit olmaz.'), ('Kenara ayrılmalıdır.', 'Paylaştırılır.')], '24 yüzlük ÷ 4.', gorsel='V02'),
S('K2 · paylaştırma', 'zor', 'görsel', q(BL, "Bloklar 4 yerine 8 tabağa paylaştırılsaydı her tabağa ne kadar düşerdi?"), '300', [('600', 'Tabak iki katı.'), ('1200', '2400 ÷ 2.'), ('200', '2400 ÷ 12.')], '2400 ÷ 8.', gorsel='V02'),
S('K2 · paylaştırma', 'kolay', 'görsel', q(CF, "Yumurtalar için kaç koli gerekir?"), '210', [('21', 'Sıfır unutulmuş.'), ('201', '1206.'), ('120', '720.')], '1260 ÷ 6.', gorsel='V05'),
S('K2 · paylaştırma', 'orta', 'görsel', q(CF, "Her koli 30 ₺'den satılırsa bütün koliler kaç lira eder?"), '6300', [('630', '210 × 30.'), ('3780', '126 × 30.'), ('6030', '210 × 30 = 6300.')], '210 × 30.', gorsel='V05'),
S('K2 · paylaştırma', 'zor', 'görsel', q(CF, "Yumurtaların 60'ı kırıldı. Sağlam yumurtalar kaç koliyi tam doldurur?"), '200', [('210', 'Kırıklar çıkarılır.'), ('10', 'Kırık koli.'), ('190', '1200 ÷ 6 = 200.')], '1200 ÷ 6.', gorsel='V05'),
S('K2 · paylaştırma', 'kolay', 'görsel', q(KB, "Her kumbaranın altındaki kutuya hangi sayı yazılmalıdır?"), '312', [('302', '1208.'), ('412', '1648.'), ('321', '1284.')], '1248 ÷ 4.', gorsel='V07'),
S('K2 · paylaştırma', 'orta', 'görsel', q(KB, "Kumbaralardan birindeki paranın 150 ₺'si harcanırsa o kumbarada kaç lira kalır?"), '162', [('312', 'Harcanan çıkarılır.'), ('1098', 'Bir kumbara.'), ('172', '312 − 150.')], '312 − 150.', gorsel='V07'),
S('K2 · paylaştırma', 'zor', 'görsel', q(KB, "Aynı para 4 yerine 6 kumbaraya eşit paylaştırılsaydı her kumbaraya kaç lira düşerdi?"), '208', [('312', '4 kumbara.'), ('218', '1308.'), ('206', '1236.')], '1248 ÷ 6.', gorsel='V07'),
S('K8 · problem', 'orta', 'görsel', q(KT, "Her rafa kaç kitap dizilir?"), '304', [('34', 'Sıfır unutulmuş.'), ('314', '2826.'), ('340', '3060.')], '2736 ÷ 9.', gorsel='V10'),
S('K2 · paylaştırma', 'zor', 'görsel', q(KT, "Kitapların 306'sı ödünç verilirse kalan kitaplar 9 rafa eşit dizildiğinde her rafa kaç kitap düşer?"), '270', [('304', 'Ödünçler çıkarılır.'), ('260', '2340.'), ('280', '2520.')], '2430 ÷ 9 = 270.', gorsel='V10'),
# K4 kalan
S('K4 · kalan', 'kolay', 'görsel', q(KL, "İşlemin bölümü kaçtır?"), '335', [('305', '2135.'), ('336', '2352 > 2350.'), ('353', '2471.')], '335 × 7 = 2345.', gorsel='V03'),
S('K4 · kalan', 'orta', 'görsel', q(KL, "Kırmızı çerçeveli kalan kutusuna hangi sayı yazılmalıdır?"), '5', [('3', '2350 − 2345.'), ('7', 'Kalan bölenden küçük.'), ('2', '2350 − 2345 = 5.')], '2350 − 2345.', gorsel='V03'),
S('K4 · kalan', 'zor', 'görsel', q(KL, "Bölünene en az kaç eklenirse bölme kalansız olur?"), '2', [('5', 'Kalan.'), ('7', 'Bölen.'), ('12', '5 + 7.')], '2352 − 2350.', gorsel='V03'),
S('K4 · kalan', 'orta', 'metin', "<b>3000 ÷ 7 işleminin kalanı kaçtır?</b>", '4', [('6', '2996.'), ('3', '2997.'), ('428', 'Bölüm.')], '428 × 7 = 2996.'),
S('K4 · kalan', 'kolay', 'görsel', q(KL, "Bu işlemde kalan en çok kaç olabilirdi?"), '6', [('7', 'Kalan bölenden küçük.'), ('5', 'Bu bu işlemin kalanı.'), ('8', 'Fazla.')], 'Kalan < 7.', gorsel='V03'),
# K5 tablo
S('K5 · tablo', 'kolay', 'görsel', q(TB, "1600 satırı ile 2 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '800', [('80', 'Sıfır eksik.'), ('400', '÷ 4.'), ('3200', 'Çarpma.')], '1600 ÷ 2.', gorsel='V04'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "7200 satırı ile 8 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '900', [('90', 'Sıfır eksik.'), ('800', '6400.'), ('1800', '÷ 4.')], '7200 ÷ 8.', gorsel='V04'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "4800 satırındaki üç hücreye yazılacak sayıların toplamı kaçtır?"), '4200', [('4800', '2400 + 1200 + 600.'), ('3600', '2400 + 1200.'), ('4000', '2400 + 1200 + 600 = 4200.')], '2400 + 1200 + 600.', gorsel='V04'),
S('K5 · tablo', 'orta', 'görsel', "<b>1600 ÷ 2 = 800 ve 1600 ÷ 4 = 400'dür. Bölünen aynı kalıp bölen iki katına çıkınca bölüm nasıl değişir?</b>", 'Yarısına iner.', [('İki katına çıkar.', '800 → 400.'), ('2 azalır.', 'Yarıya iner.'), ('Değişmez.', 'Değişir.')], '800 → 400.'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(YS, "3618 ÷ 9 işleminin doğru sonucu kaçtır?"), '402', [('42', 'Sıfır eksik.'), ('420', '3780.'), ('4002', 'Fazla.')], '402 × 9 = 3618.', gorsel='V06'),
S('K6 · hata', 'orta', 'görsel', q(YS, "Yusuf'un hatası nedir?"), 'Bölümün onlar basamağına 0 yazmayı unutmuştur.', [('Bölümün birler basamağına 0 yazmayı unutmuştur.', '42 → 402; boşluk onlarda.'), ('Bölmeye yanlış basamaktan başlamıştır.', '36 doğru.'), ('Çarpma yapmıştır.', 'Bölme.')], '1 içinde 9 yok → 0.', gorsel='V06'),
S('K6 · hata', 'zor', 'görsel', q(YS, "Yusuf sonucunu 42 × 9 ile kontrol etseydi hangi sayıyı bulurdu?"), '378', [('3618', 'Doğru sonuçla.'), ('368', '42 × 9.'), ('418', '42 × 9 = 378.')], '42 × 9.', gorsel='V06'),
S('K6 · hata', 'orta', 'metin', "<b>Elif 4520 ÷ 4 = 113 buldu. Doğru bölüm kaçtır?</b>", '1130', [('113', 'Sıfır eksik.'), ('1103', '4412.'), ('1013', '4052.')], '1130 × 4 = 4520.'),
# K7 sağlama/ters
S('K7 · sağlama', 'kolay', 'görsel', q(SG, "Kutuya hangi sayı yazılmalıdır?"), '4375', [('4368', 'Kalan eklenir.'), ('4382', '4368 + 7.'), ('4365', '4368 + 7.')], '4368 + 7.', gorsel='V08'),
S('K7 · sağlama', 'orta', 'görsel', q(SG, "Sağlamada kalan neden eklenir?"), 'Bölünenin bölen ile bölümün çarpımından fazlası kalandır.', [('Kalan bölenden büyük olduğu için.', 'Küçüktür.'), ('Sonuç büyüsün diye.', 'Neden değil.'), ('Kalan bölüme eşit olduğu için.', '7 ≠ 546.')], 'Bölünen = bölen × bölüm + kalan.', gorsel='V08'),
S('K7 · sağlama', 'zor', 'görsel', q(SG, "Bölünen 4375 yerine 4376 olsaydı bölüm ve kalan ne olurdu?"), 'Bölüm 547, kalan 0', [('Bölüm 546, kalan 8', 'Kalan 8 olamaz.'), ('Bölüm 546, kalan 0', '4368 + 8.'), ('Bölüm 547, kalan 1', '4376 = 547 × 8.')], '547 × 8 = 4376.', gorsel='V08'),
S('K7 · sağlama', 'kolay', 'görsel', q(EB, "Kutuya hangi sayı yazılmalıdır?"), '8435', [('1212', 'Toplama değil.'), ('7435', '1205 × 7.'), ('8405', '1205 × 7 = 8435.')], '1205 × 7.', gorsel='V09'),
S('K7 · sağlama', 'orta', 'görsel', q(EB, "Kutudaki sayı 5'e bölünseydi bölüm kaç olurdu?"), '1687', [('1205', '÷ 7.'), ('1678', '8390.'), ('1697', '8485.')], '1687 × 5 = 8435.', gorsel='V09'),
S('K7 · sağlama', 'zor', 'görsel', q(EB, "Eşitlikteki bölüm 1205 yerine 1250 olsaydı kutuya yazılacak sayı kaç artardı?"), '315', [('45', 'Fark × 7.'), ('8750', 'Yeni bölünen.'), ('305', '45 × 7.')], '45 × 7 = 315.', gorsel='V09'),
S('K7 · sağlama', 'orta', 'metin', "<b>▢ ÷ 6 = 815 ise ▢ kaçtır?</b>", '4890', [('821', 'Çarpma.'), ('4860', '810 × 6.'), ('4980', '830 × 6.')], '815 × 6.'),
# K8 problem
S('K8 · problem', 'kolay', 'metin', "<b>Bir fabrika 1050 şişeyi 5'erli paketledi. Kaç paket oldu?</b>", '210', [('21', 'Sıfır eksik.'), ('201', '1005.'), ('250', '1250.')], '1050 ÷ 5.'),
S('K8 · problem', 'orta', 'metin', "<b>1460 ₺ 4 kardeşe eşit paylaştırıldı. Her kardeş kaç lira aldı?</b>", '365', [('355', '1420.'), ('375', '1500.'), ('3650', 'Fazla.')], '1460 ÷ 4.'),
S('K8 · problem', 'zor', 'metin', "<b>2015 kişi 8 kişilik masalara oturacak. Herkesin oturması için en az kaç masa gerekir?</b>", '252', [('251', '2008; 7 kişi ayakta.'), ('250', '2000.'), ('253', '252 yeter.')], '251 kalan 7 → 252.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir yazar 3 aylık sürede 5400 sayfa okudu. Her ay eşit okudu. 1 ayda okuduğu sayfanın 3 katı kaçtır?</b>", '5400', [('1800', 'Bu bir ay.'), ('600', '1800 ÷ 3.'), ('16 200', '5400 × 3.')], '1800 × 3.'),
S('K8 · problem', 'kolay', 'metin', "<b>Bir hafta 7 gündür. 2100 gün kaç haftadır?</b>", '300', [('30', 'Sıfır eksik.'), ('3000', 'Fazla.'), ('210', '1470.')], '2100 ÷ 7.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir sınıf 3 günde eşit sayıda toplayarak 1296 kapak topladı. Bir günde kaç kapak toplandı?</b>", '432', [('422', '1266.'), ('423', '1269.'), ('442', '1326.')], '1296 ÷ 3.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'görsel', q(TB, "Hangisi tablodaki hücrelerden birine yazılacak bir sayı <u>değildir</u>?"), '1600', [('200', '1600 ÷ 8.'), ('600', '4800 ÷ 8.'), ('3600', '7200 ÷ 2.')], '800, 400, 200, 2400, 1200, 600, 3600, 1800, 900.', gorsel='V04'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangisinin bölümü 400 <u>değildir</u>?</b>", '3600 ÷ 8', [('1600 ÷ 4', '400.'), ('2800 ÷ 7', '400.'), ('3600 ÷ 9', '400.')], '450.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi kalansız bölünemez, yani kalan <u>sıfır değildir</u>?</b>", '1001 ÷ 2', [('1000 ÷ 2', '500.'), ('1002 ÷ 2', '501.'), ('1004 ÷ 2', '502.')], 'Tek sayı.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi \"1500 ÷ 5 = 300\" işleminin sağlaması <u>değildir</u>?</b>", '300 + 5 = 1500', [('300 × 5 = 1500', 'Sağlama.'), ('5 × 300 = 1500', 'Sağlama.'), ('1500 ÷ 300 = 5', 'Sağlama.')], '305.'),
S('K4 · kalan', 'zor', 'metin', "<b>Bir sayı 8'e bölündüğünde bölüm 625, kalan 3 oluyor. Bu sayı kaçtır?</b>", '5003', [('5000', 'Kalan eklenir.'), ('4997', 'Kalan eklenir.'), ('5030', '5000 + 3.')], '625 × 8 + 3.'),
S('K6 · hata', 'zor', 'metin', "<b>Can 5432 ÷ 6 işleminde bölümü 95, kalanı 2 buldu. Doğru bölüm kaçtır?</b>", '905', [('95', 'Sıfır eksik.'), ('950', '5700.'), ('915', '5490.')], '905 × 6 + 2 = 5432.'),
]
O_ = [
O('şablon', 'kolay', SB, [("İşlemi şablonda yap.", 2, '258', 'Doğru 2 p.'), ("Sağlamasını yap.", 2, '258 × 6 = 1548', 'Doğru 2 p.')], gorsel='V01'),
O('bloklar', 'kolay', BL, [("Her tabağa kaç düşer?", 2, '600', 'Doğru 2 p.'), ("Binlikleri nasıl paylaştırdığını açıkla.", 2, 'Yüzlüklere bozdum: 24 yüzlük.', 'Uygun 2 p.')], gorsel='V02'),
O('kalan', 'kolay', KL, [("Bölüm ve kalanı yaz.", 2, '335; 5', 'Her doğru 1 p.'), ("Sağlamasını yap.", 2, '335 × 7 + 5 = 2350', 'Doğru 2 p.')], gorsel='V03'),
O('tablo', 'kolay', TB, [("4800 satırını doldur.", 3, '2400, 1200, 600', 'Her doğru 1 p.'), ("Bir örüntü yaz.", 1, 'Bölen iki katına çıkınca bölüm yarıya iner.', 'Uygun 1 p.')], gorsel='V04'),
O('çiftlik', 'kolay', CF, [("Kaç koli?", 2, '210', 'Doğru 2 p.'), ("İşlemi yaz.", 2, '1260 ÷ 6 = 210', 'Doğru 2 p.')], gorsel='V05'),
O('Yusuf', 'orta', YS, [("Hatayı açıkla.", 2, 'Bölümdeki 0\'ı yazmadı.', 'Uygun 2 p.'), ("Doğru sonucu ve sağlamayı yaz.", 2, '402; 402 × 9 = 3618', 'Her doğru 1 p.')], gorsel='V06'),
O('kumbara', 'orta', KB, [("Kutuları doldur.", 2, '312', 'Doğru 2 p.'), ("6 kumbara olsaydı?", 2, '208', 'Doğru 2 p.')], gorsel='V07'),
O('sağlama', 'orta', SG, [("Kutuyu doldur.", 2, '4375', 'Doğru 2 p.'), ("Kalanın neden 8 olamayacağını açıkla.", 2, 'Kalan bölenden küçüktür.', 'Uygun 2 p.')], gorsel='V08'),
O('eksik', 'orta', EB, [("Kutuyu doldur.", 2, '8435', 'Doğru 2 p.'), ("Nasıl bulduğunu açıkla.", 2, 'Bölüm × bölen', 'Uygun 2 p.')], gorsel='V09'),
O('kütüphane', 'orta', KT, [("Her rafa kaç kitap?", 2, '304', 'Doğru 2 p.'), ("Bölümdeki 0'ın anlamını açıkla.", 2, '3 onluğun içinde 9 olmadığı için onlara 0 yazılır.', 'Uygun 2 p.')], gorsel='V10'),
O('pazar', 'zor', "Bir çiftçi 2520 kg patatesi 5 kg'lık çuvallara koyup çuvalı 40 ₺'den satacak.", [("Kaç çuval?", 2, '504', 'Doğru 2 p.'), ("Hepsi satılırsa kaç lira?", 2, '20 160', 'Doğru 2 p.')]),
O('kalanlı', 'zor', "Bir sayı 6'ya bölününce bölüm 1257, kalan 4.", [("Sayıyı bul.", 2, '7546', 'Doğru 2 p.'), ("Sağlamasını yap.", 2, '1257 × 6 + 4', 'Uygun 2 p.')]),
O('masa', 'zor', "Bir düğüne 1250 kişi gelecek; masalar 8 kişilik.", [("En az kaç masa?", 2, '157', 'Doğru 2 p.'), ("Son masada kaç kişi oturur?", 2, '2', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "A: 4800 ÷ 6, B: 4800 ÷ 3", [("Bölümleri bul.", 2, '800 ve 1600', 'Her doğru 1 p.'), ("İlişkiyi açıkla.", 2, 'Bölen yarıya inince bölüm iki katına çıkar.', 'Uygun 2 p.')]),
O('problem kur', 'zor', "Elif 3672 ÷ 8 ile çözülen bir problem yazacak.", [("Problem yaz.", 2, 'Eşit paylaştırma problemi', 'Uygun 2 p.'), ("Çöz.", 2, '459', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.5.2', cikti="En çok dört basamaklı bir sayıyı bir basamaklı bir sayıya böler.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Bölme işlemi', T=T, O_=O_, seed=41152,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Dört basamaklı ÷ bir basamaklı bölme; şablon, bloklar, kalan, tablo, bölümde sıfır, sağlama, eksik bölünen. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.2).")
