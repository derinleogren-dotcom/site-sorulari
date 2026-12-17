# M.4.1.5.6 Bölme problemleri · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
BY = "Parkta 4 çocuk var. Torbadaki bilyelerin kartında \"96 bilye\" yazıyor; bilyeler çocuklara eşit paylaştırılacak. Sonuç kutusu boş."
TK = "Okul bahçesinde \"156 öğrenci\" kartı ve futbol topunun yanında \"takımda 12 kişi\" kartı var. Sonuç kutusu boş."
KL = "\"125 kalem\" kartının yanında 12 kalemlik bir kalem kutusu çizilmiş. \"Dolu kutu\" ve \"artan kalem\" kutuları boş."
SR = "Şerit modelde bütün şerit 840'ı gösteriyor ve 6 eş parçaya bölünmüş. Bir parçanın altındaki kutu boş."
IA = "3 kurabiye kutusunun her birinin kartında \"24 kurabiye\" yazıyor. Yanda 8 tabak var; kurabiyeler tabaklara eşit dağıtılacak. \"Toplam\" ve \"tabak başı\" kutuları boş."
AY = "Ayşe, \"50 kişi 8 kişilik masalara oturacak. Kaç masa gerekir?\" sorusu için tahtaya \"50 ÷ 8 = 6 (kalan 2) → 6 masa\" yazmış. Konuşma balonu boş."
PK = "6 şişelik bir su paketinin etiketinde \"144 ₺\" yazıyor. \"Bir şişe\" kutusu boş."
SG = "Şekil grafiğinde okunan kitap sayısı gösteriliyor: Ece 6, Kerem 4, Ayşe 5 kitap simgesi. Ece'nin satırının sonunda \"48 kitap\" kartı var. Anahtardaki \"1 simge = ▢\" kutusu boş."
KO = "Açık kitabın yanında \"96 sayfa\" kartı ve \"günde 8 sayfa\" kartı var. Takvimin yanındaki gün kutusu boş."
YL = "Bir yol 5 noktayla 4 eş bölüme ayrılmış. Yolun tamamının uzunluğu 360 km. Bir bölümün altındaki kutu boş."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 paylaştırma
S('K1 · paylaştırma', 'kolay', 'görsel', q(BY, "Her çocuğa kaç bilye düşer?"), '24', [('4', 'Çocuk.'), ('92', 'Çıkarma.'), ('26', '104.')], '96 ÷ 4.', gorsel='V01'),
S('K1 · paylaştırma', 'orta', 'görsel', q(BY, "Bir çocuk bilyelerinin 9'unu kaybederse kaç bilyesi kalır?"), '15', [('24', 'Kaybedilen çıkarılır.'), ('87', 'Bir çocuk.'), ('5', '24 − 9 = 15.')], '24 − 9.', gorsel='V01'),
S('K1 · paylaştırma', 'zor', 'görsel', q(BY, "Bilyeler 4 yerine 6 çocuğa eşit paylaştırılsaydı her çocuk kaç bilye az alırdı?"), '8', [('16', 'Yeni pay.'), ('2', 'Çocuk farkı.'), ('24', 'Eski pay.')], '24 − 16.', gorsel='V01'),
S('K1 · paylaştırma', 'kolay', 'görsel', q(SR, "Bir parçanın değeri kaçtır?"), '140', [('120', '720.'), ('150', '900.'), ('834', 'Çıkarma.')], '840 ÷ 6.', gorsel='V04'),
S('K1 · paylaştırma', 'orta', 'görsel', q(SR, "Şeridin 4 parçası kaçı gösterir?"), '560', [('140', 'Bir parça.'), ('280', '2 parça.'), ('600', '4 × 140.')], '4 × 140.', gorsel='V04'),
S('K1 · paylaştırma', 'zor', 'görsel', q(SR, "Şerit 6 yerine 7 eş parçaya bölünseydi bir parça kaç olurdu?"), '120', [('140', '6 parça.'), ('147', '840 ÷ 7 = 120.'), ('833', 'Çıkarma.')], '840 ÷ 7.', gorsel='V04'),
S('K1 · paylaştırma', 'kolay', 'görsel', q(PK, "Bir şişe su kaç liradır?"), '24', [('6', 'Şişe sayısı.'), ('138', 'Çıkarma.'), ('26', '156.')], '144 ÷ 6.', gorsel='V07'),
S('K1 · paylaştırma', 'orta', 'görsel', q(PK, "Aynı fiyattan 10 şişe alınırsa kaç lira ödenir?"), '240', [('144', '6 şişe.'), ('1440', '10 paket.'), ('250', '10 × 24.')], '10 × 24.', gorsel='V07'),
S('K1 · paylaştırma', 'zor', 'görsel', q(PK, "500 ₺ ile en çok kaç paket alınabilir ve kaç lira artar?"), '3 paket; 68 ₺ artar', [('3 paket; 32 ₺ artar', '500 − 432.'), ('4 paket; 0 ₺ artar', '576 > 500.'), ('20 paket; 20 ₺ artar', 'Şişe değil paket.')], '3 × 144 = 432.', gorsel='V07'),
S('K7 · ölçü', 'kolay', 'görsel', q(YL, "Bir bölüm kaç km'dir?"), '90', [('72', '360 ÷ 5.'), ('120', '360 ÷ 3.'), ('356', 'Çıkarma.')], '360 ÷ 4.', gorsel='V10'),
S('K1 · paylaştırma', 'orta', 'metin', "<b>1350 ₺ 9 kardeşe eşit paylaştırıldı. Her kardeş kaç lira aldı?</b>", '150', [('105', '945.'), ('140', '1260.'), ('160', '1440.')], '1350 ÷ 9.'),
# K2 gruplama
S('K2 · gruplama', 'kolay', 'görsel', q(TK, "Kaç takım kurulur?"), '13', [('12', 'Takımdaki.'), ('14', '168.'), ('144', 'Çıkarma.')], '156 ÷ 12.', gorsel='V02'),
S('K2 · gruplama', 'orta', 'görsel', q(TK, "Takımlardaki kişi sayısı 12 yerine 13 olsaydı kaç takım kurulurdu?"), '12', [('13', '12 kişilik.'), ('11', '143.'), ('14', '182.')], '156 ÷ 13.', gorsel='V02'),
S('K2 · gruplama', 'zor', 'görsel', q(TK, "Okula 24 öğrenci daha gelirse 12 kişilik takımlardan kaç takım daha kurulabilir?"), '2', [('15', 'Toplam takım.'), ('24', 'Yeni öğrenci.'), ('12', 'Takımdaki.')], '24 ÷ 12.', gorsel='V02'),
S('K2 · gruplama', 'kolay', 'görsel', q(KO, "Kitap kaç günde biter?"), '12', [('8', 'Günlük.'), ('88', 'Çıkarma.'), ('11', '88.')], '96 ÷ 8.', gorsel='V09'),
S('K2 · gruplama', 'orta', 'görsel', q(KO, "Günde 8 yerine 12 sayfa okunursa kitap kaç gün erken biter?"), '4', [('8', 'Yeni süre.'), ('12', 'Eski süre.'), ('3', '12 − 8.')], '12 − 8 = 4.', gorsel='V09'),
S('K2 · gruplama', 'zor', 'görsel', q(KO, "İlk 5 gün okunduktan sonra kaç sayfa kalır?"), '56', [('40', 'Okunan.'), ('91', '5 sayfa değil.'), ('64', '96 − 32.')], '96 − 40.', gorsel='V09'),
S('K2 · gruplama', 'orta', 'metin', "<b>Bir fırın 432 simidi 9'arlı torbalara koydu. Kaç torba doldu?</b>", '48', [('47', '423.'), ('49', '441.'), ('423', 'Çıkarma.')], '432 ÷ 9.'),
# K4 kalan yorumlama
S('K4 · kalan', 'kolay', 'görsel', q(KL, "Kaç kutu tamamen dolar?"), '10', [('11', '132.'), ('12', 'Kutudaki.'), ('9', '108.')], '125 ÷ 12 = 10 kalan 5.', gorsel='V03'),
S('K4 · kalan', 'orta', 'görsel', q(KL, "Kutulara konduktan sonra kaç kalem artar?"), '5', [('10', 'Kutu.'), ('7', '125 − 120.'), ('2', '125 − 120.')], '125 − 120.', gorsel='V03'),
S('K4 · kalan', 'zor', 'görsel', q(KL, "Bütün kalemlerin kutulara konması için en az kaç kutu gerekir?"), '11', [('10', 'Artan 5 kalem.'), ('12', 'Fazla.'), ('5', 'Artan.')], '10 kutu + 1.', gorsel='V03'),
S('K4 · kalan', 'zor', 'görsel', q(KL, "Son kutunun da dolması için kaç kalem daha gerekir?"), '7', [('5', 'Artan.'), ('12', 'Kutu.'), ('2', '12 − 5 = 7.')], '12 − 5.', gorsel='V03'),
S('K4 · kalan', 'kolay', 'görsel', q(AY, "Herkesin oturması için kaç masa gerekir?"), '7', [('6', '2 kişi ayakta.'), ('8', 'Fazla.'), ('2', 'Kalan.')], '6 masa + 1.', gorsel='V06'),
S('K4 · kalan', 'orta', 'görsel', q(AY, "Ayşe'nin hatası nedir?"), 'Artan 2 kişi için bir masa daha eklemeyi unutmuştur.', [('Bölmeyi yanlış yapmıştır.', '6 kalan 2 doğru.'), ('Kalanı yanlış bulmuştur.', '2 doğru.'), ('Çarpma yapmıştır.', 'Bölmüş.')], 'Kalan için +1 masa.', gorsel='V06'),
S('K4 · kalan', 'zor', 'görsel', q(AY, "Masalar 8 yerine 6 kişilik olsaydı en az kaç masa gerekirdi?"), '9', [('8', '48; 2 kişi kalır.'), ('6', '36.'), ('10', '9 yeter.')], '50 ÷ 6 = 8 kalan 2 → 9.', gorsel='V06'),
S('K4 · kalan', 'orta', 'metin', "<b>100 yumurta 12'lik kolilere konacak. Kaç koli tamamen dolar?</b>", '8', [('9', '108.'), ('4', 'Kalan.'), ('12', 'Koli.')], '100 ÷ 12 = 8 kalan 4.'),
S('K4 · kalan', 'zor', 'metin', "<b>Bir kurdele 75 cm'dir. 9 cm'lik parçalar kesilecek. En çok kaç parça kesilir ve kaç cm artar?</b>", '8 parça; 3 cm', [('9 parça; 0 cm', '81 > 75.'), ('8 parça; 1 cm', '75 − 72.'), ('7 parça; 12 cm', 'Bir parça daha.')], '75 ÷ 9 = 8 kalan 3.'),
# K5 iki adımlı
S('K5 · iki adım', 'kolay', 'görsel', q(IA, "Toplam kaç kurabiye vardır?"), '72', [('27', 'Toplama.'), ('48', '2 kutu.'), ('96', '4 kutu.')], '3 × 24.', gorsel='V05'),
S('K5 · iki adım', 'orta', 'görsel', q(IA, "Her tabağa kaç kurabiye düşer?"), '9', [('3', 'Kutu.'), ('8', 'Tabak.'), ('24', 'Kutudaki.')], '72 ÷ 8.', gorsel='V05'),
S('K5 · iki adım', 'zor', 'görsel', q(IA, "Bir kutu daha gelirse ve kurabiyeler 12 tabağa eşit dağıtılırsa her tabağa kaç kurabiye düşer?"), '8', [('9', 'Eski.'), ('6', '72 ÷ 12.'), ('12', 'Tabak.')], '96 ÷ 12.', gorsel='V05'),
S('K5 · iki adım', 'orta', 'metin', "<b>Bir sınıf 5 kutu, her kutuda 36 olan kalemleri 9 gruba eşit dağıttı. Her gruba kaç kalem düştü?</b>", '20', [('4', '36 ÷ 9.'), ('180', 'Toplam.'), ('18', '162.')], '180 ÷ 9.'),
S('K5 · iki adım', 'zor', 'metin', "<b>Elif'in 240 ₺'si var. Bunun 90 ₺'siyle kitap aldı, kalan parayı 6 arkadaşına eşit paylaştırdı. Her arkadaşına kaç lira verdi?</b>", '25', [('40', '240 ÷ 6.'), ('15', '90 ÷ 6.'), ('150', 'Kalan para.')], '150 ÷ 6.'),
S('K5 · iki adım', 'kolay', 'metin', "<b>Bir kutuda 6 sıra, her sırada 5 çikolata var. Çikolatalar 3 kişiye eşit paylaştırılırsa her birine kaç çikolata düşer?</b>", '10', [('30', 'Toplam.'), ('2', '6 ÷ 3.'), ('15', '45.')], '30 ÷ 3.'),
# K6 grafik
S('K6 · grafik', 'kolay', 'görsel', q(SG, "Anahtardaki kutuya, yani bir simgenin değerine hangi sayı yazılmalıdır?"), '8', [('6', 'Simge sayısı.'), ('42', 'Çıkarma.'), ('48', 'Ece\'nin toplamı.')], '48 ÷ 6.', gorsel='V08'),
S('K6 · grafik', 'orta', 'görsel', q(SG, "Kerem kaç kitap okumuştur?"), '32', [('4', 'Simge.'), ('24', '3 × 8.'), ('40', 'Ayşe.')], '4 × 8.', gorsel='V08'),
S('K6 · grafik', 'zor', 'görsel', q(SG, "Üç öğrenci toplam kaç kitap okumuştur?"), '120', [('15', 'Simge sayısı.'), ('96', 'Ayşe eksik.'), ('112', '14 × 8.')], '15 × 8.', gorsel='V08'),
S('K6 · grafik', 'orta', 'metin', "<b>Bir şekil grafiğinde 7 simge 56 kitabı gösteriyor. Bir simge kaç kitaptır?</b>", '8', [('7', 'Simge.'), ('49', 'Çıkarma.'), ('9', '63.')], '56 ÷ 7.'),
# K7 mesafe/ölçü
S('K7 · ölçü', 'orta', 'görsel', q(YL, "Yolun 3 bölümü kaç km'dir?"), '270', [('90', 'Bir bölüm.'), ('180', '2 bölüm.'), ('240', '3 × 80.')], '3 × 90.', gorsel='V10'),
S('K7 · ölçü', 'zor', 'görsel', q(YL, "Yol 4 yerine 6 eş bölüme ayrılsaydı bir bölüm kaç km kısalırdı?"), '30', [('60', 'Yeni bölüm.'), ('90', 'Eski bölüm.'), ('2', 'Bölüm farkı.')], '90 − 60.', gorsel='V10'),
S('K7 · ölçü', 'zor', 'görsel', q(YL, "Bir araç her saat 45 km gidiyor. Bir bölümü kaç saatte gider?"), '2', [('90', 'Bölüm.'), ('8', '360 ÷ 45.'), ('4', 'Bölüm sayısı.')], '90 ÷ 45.', gorsel='V10'),
S('K7 · ölçü', 'kolay', 'metin', "<b>48 metrelik ip 6 eş parçaya bölündü. Bir parça kaç metredir?</b>", '8', [('6', 'Parça.'), ('42', 'Çıkarma.'), ('9', '54.')], '48 ÷ 6.'),
S('K7 · ölçü', 'orta', 'metin', "<b>Bir koşucu 3600 metrelik parkuru 9 turda koşuyor. Bir tur kaç metredir?</b>", '400', [('40', 'Sıfır eksik.'), ('360', '3240.'), ('450', '4050.')], '3600 ÷ 9.'),
# K8 problem kurma/işlem seçimi
S('K8 · işlem seçimi', 'kolay', 'metin', "<b>\"84 öğrenci 7 sıraya eşit dizildi. Her sırada kaç öğrenci var?\" problemini çözmek için hangi işlem yapılır?</b>", '84 ÷ 7', [('84 × 7', 'Paylaştırma.'), ('84 − 7', 'Paylaştırma.'), ('84 + 7', 'Paylaştırma.')], 'Bölme.'),
S('K8 · işlem seçimi', 'orta', 'metin', "<b>Hangi problem 96 ÷ 8 işlemiyle çözülür?</b>", '96 kalem 8 kutuya eşit konuyor. Bir kutuda kaç kalem var?', [('96 kalemden 8\'i kayboldu. Kaç kalem kaldı?', 'Çıkarma.'), ('Bir kutuda 96 kalem var. 8 kutuda kaç kalem var?', 'Çarpma.'), ('96 kaleme 8 kalem eklendi. Kaç kalem oldu?', 'Toplama.')], 'Paylaştırma.'),
S('K8 · işlem seçimi', 'zor', 'metin', "<b>Bir otobüs 48 kişiliktir. 300 öğrenci geziye gidecek. Bu problemde 300 ÷ 48 işleminin kalanı neyi gösterir?</b>", 'Dolu otobüslere sığmayan öğrenci sayısını', [('Gereken otobüs sayısını', 'Bölüm + 1.'), ('Bir otobüsteki koltuk sayısını', '48.'), ('Boş koltuk sayısını', 'Kalan öğrenci.')], 'Kalan = artan öğrenci.'),
S('K8 · işlem seçimi', 'kolay', 'metin', "<b>45 balon 5 çocuğa eşit verildi. Her çocuk kaç balon aldı?</b>", '9', [('8', '40.'), ('40', 'Çıkarma.'), ('10', '50.')], '45 ÷ 5.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'görsel', q(SG, "Hangisi grafiğe göre <u>doğru değildir</u>?"), 'Ayşe 48 kitap okumuştur.', [('Ece 48 kitap okumuştur.', 'Doğru.'), ('Kerem 32 kitap okumuştur.', 'Doğru.'), ('Ayşe 40 kitap okumuştur.', 'Doğru.')], 'Ayşe 5 × 8 = 40.', gorsel='V08'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi bölme ile çözülen bir problem <u>değildir</u>?</b>", '5 kutuda 12\'şer kalem var. Toplam kaç kalem var?', [('60 kalem 5 kutuya eşit konuyor. Bir kutuda kaç kalem var?', 'Bölme.'), ('60 kalem 12\'şer kutulanıyor. Kaç kutu olur?', 'Bölme.'), ('60 kalem 5 öğrenciye eşit veriliyor. Her biri kaç alır?', 'Bölme.')], 'Çarpma.'),
S('K3 · olumsuz', 'zor', 'metin', "<b>63 kişi 8 kişilik arabalarla gidecek. Hangisi <u>doğru değildir</u>?</b>", '7 araba yeterlidir.', [('63 ÷ 8 işleminin bölümü 7\'dir.', 'Doğru.'), ('7 araba dolduğunda 7 kişi kalır.', 'Doğru.'), ('En az 8 araba gerekir.', 'Doğru.')], '7 kişi kalır.'),
S('K6 · grafik', 'kolay', 'metin', "<b>Bir şekil grafiğinde 30 kitap 6 simgeyle gösteriliyor. Bir simge kaç kitaptır?</b>", '5', [('6', 'Simge.'), ('24', 'Çıkarma.'), ('36', 'Toplama.')], '30 ÷ 6.'),
]
O_ = [
O('bilye', 'kolay', BY, [("Kişi başı kaç bilye?", 2, '24', 'Doğru 2 p.'), ("İşlemi ve sağlamasını yaz.", 2, '96 ÷ 4 = 24; 24 × 4 = 96', 'Her doğru 1 p.')], gorsel='V01'),
O('takım', 'kolay', TK, [("Kaç takım?", 2, '13', 'Doğru 2 p.'), ("13 kişilik olsaydı?", 2, '12', 'Doğru 2 p.')], gorsel='V02'),
O('kalan', 'kolay', KL, [("Dolu kutu ve artan kalem?", 2, '10; 5', 'Her doğru 1 p.'), ("Hepsi için kaç kutu? Açıkla.", 2, '11; artan için bir kutu', 'Uygun 2 p.')], gorsel='V03'),
O('şerit', 'kolay', SR, [("Bir parça?", 2, '140', 'Doğru 2 p.'), ("4 parça?", 2, '560', 'Doğru 2 p.')], gorsel='V04'),
O('kurabiye', 'kolay', IA, [("Kutuları doldur.", 2, '72 ve 9', 'Her doğru 1 p.'), ("Adımları açıkla.", 2, 'Önce çarp, sonra böl.', 'Uygun 2 p.')], gorsel='V05'),
O('Ayşe', 'orta', AY, [("Hatayı açıkla.", 2, 'Artan 2 kişiyi unuttu.', 'Uygun 2 p.'), ("Doğru cevabı yaz.", 2, '7 masa', 'Doğru 2 p.')], gorsel='V06'),
O('paket', 'orta', PK, [("Bir şişe?", 2, '24 ₺', 'Doğru 2 p.'), ("10 şişe?", 2, '240 ₺', 'Doğru 2 p.')], gorsel='V07'),
O('grafik', 'orta', SG, [("Anahtarı bul.", 2, '8', 'Doğru 2 p.'), ("Kerem ve Ayşe?", 2, '32; 40', 'Her doğru 1 p.')], gorsel='V08'),
O('kitap', 'orta', KO, [("Kaç gün?", 2, '12', 'Doğru 2 p.'), ("Günde 12 sayfa olsaydı?", 2, '8', 'Doğru 2 p.')], gorsel='V09'),
O('yol', 'orta', YL, [("Bir bölüm?", 2, '90 km', 'Doğru 2 p.'), ("Saatte 45 km giden araç bütün yolu kaç saatte gider?", 2, '8', 'Doğru 2 p.')], gorsel='V10'),
O('kermes', 'zor', "Kermeste 336 kurabiye 8'erli paketlenip paketi 15 ₺'den satıldı.", [("Kaç paket?", 2, '42', 'Doğru 2 p.'), ("Gelir?", 2, '630 ₺', 'Doğru 2 p.')]),
O('gezi', 'zor', "275 öğrenci 40 kişilik otobüslerle gidecek.", [("En az kaç otobüs?", 2, '7', 'Doğru 2 p.'), ("Son otobüste kaç boş koltuk?", 2, '5', 'Doğru 2 p.')]),
O('problem kur', 'zor', "Elif 144 ÷ 12 ile çözülen bir problem yazacak.", [("Problem yaz.", 2, 'Uygun paylaştırma/gruplama', 'Uygun 2 p.'), ("Çöz.", 2, '12', 'Doğru 2 p.')]),
O('alışveriş', 'zor', "Can'ın 500 ₺'si var; 8 ₺'lik defterlerden alacak.", [("En çok kaç defter?", 2, '62', 'Doğru 2 p.'), ("Kaç lira artar?", 2, '4', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "A sınıfı 96 kitabı 8 rafa, B sınıfı 105 kitabı 7 rafa eşit dizdi.", [("Raf başı sayıları bul.", 2, '12 ve 15', 'Her doğru 1 p.'), ("Hangisinde rafta daha çok kitap var, kaç fazla?", 2, 'B; 3', 'Uygun 2 p.')]),
]
derle(kod='M.4.1.5.6', cikti="Doğal sayılarla en az bir bölme işlemi gerektiren problemleri çözer.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Bölme işlemi', T=T, O_=O_, seed=41156,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Bölme problemleri; paylaştırma, gruplama, kalan yorumlama, iki adımlı, şekil grafiği, ölçü, işlem seçimi. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.6).")
