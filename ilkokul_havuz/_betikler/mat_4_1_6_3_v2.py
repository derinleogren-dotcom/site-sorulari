# M.4.1.6.3 Bir çokluğun basit kesir kadarı · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
EL = "12 elma kesik çizgili 3 eş gruba ayrılmış. Yanında 1/3 kesri ve boş bir kutu var."
BY = "20 bilye 4 sıra hâlinde dizilmiş; her sırada 5 bilye var. Yanında 3/4 kesri ve boş bir kutu var."
SR = "Şerit modelde bütün 24'ü gösteriyor ve 4 eş parçaya bölünmüş; 3 parça boyalı. Boyalı kısmın altındaki kutu boş."
SN = "Sınıfta \"30 öğrenci\" kartı var. Kartın yanında \"kızlar: 2/5\" yazıyor. Sonuç kutusu boş."
PR = "Bir 50 ₺ ve bir 10 ₺'lik banknot var. Yanında \"harcanan: 1/4\" yazıyor. \"Harcanan\" ve \"kalan\" kutuları boş."
YS = "Kırmızı tişörtlü Yusuf tahtada 18 noktayı 3 eş gruba (6'şar) ayırmış ve altına \"18'in 2/3'ü = 6\" yazmış. Konuşma balonu boş."
YM = "12'lik bir yumurta kolisi (2 sıra, 6 sütun) dolu. Yanında \"kırık: 1/4\" yazıyor. \"Kırık\" ve \"sağlam\" kutuları boş."
TB = "Tablonun satır başlarında 24, 36 ve 40; sütun başlarında 1/4 ve 3/4 yazıyor. Her hücreye satırdaki sayının sütundaki kesri kadarı yazılacak; altı hücre boş."
KT = "Açık bir kitabın yanında \"120 sayfa\" kartı ve \"okunan: 2/3\" yazıyor. \"Okunan\" ve \"kalan\" kutuları boş."
DZ = "4 satır ve 6 sütundan oluşan 24 noktalık dizi var; 6 sütun ince çizgilerle ayrılmış. Yanında 5/6 kesri var."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 eşit gruplar
S('K1 · eşit gruplar', 'kolay', 'görsel', q(EL, "12 elmanın 1/3'ü kaç elmadır?"), '4', [('3', 'Grup sayısı.'), ('9', '2/3 değil, 12 − 3.'), ('36', 'Çarpma.')], '12 ÷ 3.', gorsel='V01'),
S('K1 · eşit gruplar', 'orta', 'görsel', q(EL, "12 elmanın 2/3'ü kaç elmadır?"), '8', [('4', '1/3.'), ('6', 'Yarısı.'), ('10', '12 − 2.')], '2 × 4.', gorsel='V01'),
S('K1 · eşit gruplar', 'zor', 'görsel', q(EL, "Elmalar 3 yerine 4 eş gruba ayrılsaydı, 12 elmanın 3/4'ü kaç elma olurdu?"), '9', [('3', '1/4.'), ('8', '2/3.'), ('4', '1/3.')], '3 × 3.', gorsel='V01'),
S('K1 · eşit gruplar', 'kolay', 'görsel', q(BY, "20 bilyenin 1/4'ü kaç bilyedir?"), '5', [('4', 'Sıra sayısı.'), ('15', '3/4.'), ('80', 'Çarpma.')], '20 ÷ 4.', gorsel='V02'),
S('K1 · eşit gruplar', 'orta', 'görsel', q(BY, "Kutuya, yani 20 bilyenin 3/4'üne hangi sayı yazılmalıdır?"), '15', [('5', '1/4.'), ('12', '3 × 4.'), ('17', '20 − 3.')], '3 × 5.', gorsel='V02'),
S('K1 · eşit gruplar', 'zor', 'görsel', q(BY, "Bilyelerin 3/4'ü Ece'nin, kalanı Can'ındır. Ece'nin Can'dan kaç fazla bilyesi vardır?"), '10', [('15', 'Ece.'), ('5', 'Can.'), ('20', 'Toplam.')], '15 − 5.', gorsel='V02'),
S('K1 · eşit gruplar', 'kolay', 'görsel', q(DZ, "Dizideki bir sütunda kaç nokta vardır, yani 24'ün 1/6'sı kaçtır?"), '4', [('6', 'Sütun sayısı.'), ('5', 'Pay.'), ('18', '24 − 6.')], '24 ÷ 6.', gorsel='V10'),
S('K1 · eşit gruplar', 'orta', 'görsel', q(DZ, "24 noktanın 5/6'sı kaç noktadır?"), '20', [('4', '1/6.'), ('5', 'Pay.'), ('19', '24 − 5.')], '5 × 4.', gorsel='V10'),
S('K1 · eşit gruplar', 'zor', 'görsel', q(DZ, "Dizide 5/6'sı boyandıktan sonra boyanmamış nokta sayısının 1/2'si kaçtır?"), '2', [('4', 'Boyanmamış.'), ('10', '20 ÷ 2.'), ('12', '24 ÷ 2.')], '4 ÷ 2.', gorsel='V10'),
# K2 şerit
S('K2 · şerit', 'kolay', 'görsel', q(SR, "Şeritteki bir parça kaçı gösterir?"), '6', [('4', 'Parça sayısı.'), ('3', 'Boyalı.'), ('8', '24 ÷ 3.')], '24 ÷ 4.', gorsel='V03'),
S('K2 · şerit', 'orta', 'görsel', q(SR, "Boyalı kısmın altındaki kutuya hangi sayı yazılmalıdır?"), '18', [('6', 'Bir parça.'), ('12', '2 parça.'), ('21', '24 − 3.')], '3 × 6.', gorsel='V03'),
S('K2 · şerit', 'zor', 'görsel', q(SR, "Şeridin bütünü 24 yerine 40 olsaydı boyalı kısım kaç olurdu?"), '30', [('18', 'Eski.'), ('10', 'Bir parça.'), ('37', '40 − 3.')], '3 × 10.', gorsel='V03'),
S('K2 · şerit', 'orta', 'metin', "<b>Bir şerit 35'i göstermektedir ve 5 eş parçaya bölünmüştür. 4 parçası kaçı gösterir?</b>", '28', [('7', 'Bir parça.'), ('31', '35 − 4.'), ('20', '4 × 5.')], '4 × 7.'),
# K4 problem (sınıf/para/yumurta/kitap)
S('K4 · problem', 'kolay', 'görsel', q(SN, "Sınıftaki kız öğrenci sayısı kaçtır?"), '12', [('6', '1/5.'), ('18', 'Erkek.'), ('15', 'Yarısı.')], '30 ÷ 5 × 2.', gorsel='V04'),
S('K4 · problem', 'orta', 'görsel', q(SN, "Sınıftaki erkek öğrenci sayısı kaçtır?"), '18', [('12', 'Kız.'), ('28', '30 − 2.'), ('25', '30 − 5.')], '30 − 12.', gorsel='V04'),
S('K4 · problem', 'zor', 'görsel', q(SN, "Sınıfa 5 kız öğrenci daha gelirse kız öğrenci sayısı kaç olur?"), '17', [('12', 'Eski.'), ('14', '35 × 2/5.'), ('23', 'Erkek + 5.')], '12 + 5.', gorsel='V04'),
S('K4 · problem', 'kolay', 'görsel', q(PR, "Toplam para kaç liradır?"), '60', [('50', 'Bir banknot.'), ('10', 'Bir banknot.'), ('15', 'Harcanan.')], '50 + 10.', gorsel='V05'),
S('K4 · problem', 'orta', 'görsel', q(PR, "Harcanan para kaç liradır?"), '15', [('4', 'Payda.'), ('45', 'Kalan.'), ('20', '1/3.')], '60 ÷ 4.', gorsel='V05'),
S('K4 · problem', 'zor', 'görsel', q(PR, "Kalan paranın 1/3'ü kaç liradır?"), '15', [('45', 'Kalan.'), ('20', '60 ÷ 3.'), ('5', '15 ÷ 3.')], '45 ÷ 3.', gorsel='V05'),
S('K4 · problem', 'kolay', 'görsel', q(YM, "Kırık yumurta sayısı kaçtır?"), '3', [('4', 'Payda.'), ('9', 'Sağlam.'), ('6', 'Yarısı.')], '12 ÷ 4.', gorsel='V07'),
S('K4 · problem', 'orta', 'görsel', q(YM, "Sağlam yumurta sayısı kaçtır?"), '9', [('3', 'Kırık.'), ('8', '12 − 4.'), ('11', '12 − 1.')], '12 − 3.', gorsel='V07'),
S('K4 · problem', 'zor', 'görsel', q(YM, "Aynı orandan 5 kolide kaç kırık yumurta olur?"), '15', [('3', 'Bir koli.'), ('45', 'Sağlam.'), ('20', '5 × 4.')], '5 × 3.', gorsel='V07'),
S('K9 · kitap', 'kolay', 'görsel', q(KT, "Okunan sayfa sayısı kaçtır?"), '80', [('40', '1/3.'), ('60', 'Yarısı.'), ('118', '120 − 2.')], '120 ÷ 3 × 2.', gorsel='V09'),
S('K9 · kitap', 'orta', 'görsel', q(KT, "Okunmayan sayfa sayısı kaçtır?"), '40', [('80', 'Okunan.'), ('60', 'Yarısı.'), ('117', '120 − 3.')], '120 − 80.', gorsel='V09'),
S('K9 · kitap', 'zor', 'görsel', q(KT, "Kalan sayfalar her gün 8 sayfa okunarak bitirilirse kaç gün gerekir?"), '5', [('10', '80 ÷ 8.'), ('15', '120 ÷ 8.'), ('40', 'Kalan.')], '40 ÷ 8.', gorsel='V09'),
# K5 tablo
S('K5 · tablo', 'kolay', 'görsel', q(TB, "24 satırı ile 1/4 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '6', [('4', 'Payda.'), ('8', '1/3.'), ('18', '3/4.')], '24 ÷ 4.', gorsel='V08'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "36 satırı ile 3/4 sütununun kesiştiği hücreye hangi sayı yazılmalıdır?"), '27', [('9', '1/4.'), ('12', '1/3.'), ('33', '36 − 3.')], '3 × 9.', gorsel='V08'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "40 satırındaki iki hücreye yazılacak sayıların toplamı kaçtır?"), '40', [('30', '3/4.'), ('10', '1/4.'), ('20', 'Yarısı.')], '10 + 30.', gorsel='V08'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "Her satırda 3/4 hücresindeki sayı, 1/4 hücresindeki sayının kaç katıdır?"), '3', [('4', 'Payda.'), ('2', '3 kat.'), ('1', 'Farklı.')], '3/4 = 3 × 1/4.', gorsel='V08'),
S('K5 · tablo', 'orta', 'görsel', q(DZ, "Dizideki 24 noktanın 2/6'sı kaç noktadır?"), '8', [('2', 'Pay.'), ('4', '1/6.'), ('22', '24 − 2.')], '2 × 4.', gorsel='V10'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(YS, "18'in 2/3'ü kaçtır?"), '12', [('6', 'Yalnız 1/3.'), ('9', 'Yarısı.'), ('16', '18 − 2.')], '2 × 6.', gorsel='V06'),
S('K6 · hata', 'orta', 'görsel', q(YS, "Yusuf'un hatası nedir?"), '18\'in yalnızca 1/3\'ünü bulmuş, 2 grubu almamıştır.', [('Noktaları yanlış gruplamıştır.', '6\'şar doğru.'), ('18\'i 2\'ye bölmüştür.', '6 bulmuş.'), ('Hata yapmamıştır.', '12 olmalı.')], '2 grup = 12.', gorsel='V06'),
S('K6 · hata', 'zor', 'görsel', q(YS, "Yusuf'un bulduğu 6 sayısı 18'in hangi kesri kadarıdır?"), '1/3', [('2/3', 'Bu 12.'), ('1/6', '3.'), ('1/2', '9.')], '18 ÷ 3.', gorsel='V06'),
S('K6 · hata', 'orta', 'metin', "<b>Ela, 32'nin 3/8'ini bulmak için 32 ÷ 3 yapmaya çalıştı. Doğru sonuç kaçtır?</b>", '12', [('4', '1/8.'), ('8', '1/4.'), ('29', '32 − 3.')], '32 ÷ 8 × 3.'),
S('K6 · hata', 'zor', 'metin', "<b>Can, 45'in 2/5'ini 45 − 2 = 43 diye buldu. Doğru sonuç kaçtır?</b>", '18', [('43', 'Can.'), ('9', '1/5.'), ('27', '3/5.')], '45 ÷ 5 × 2.'),
# K7 metin hesap
S('K7 · hesap', 'kolay', 'metin', "<b>16'nın 1/2'si kaçtır?</b>", '8', [('2', 'Payda.'), ('14', '16 − 2.'), ('32', 'Çarpma.')], '16 ÷ 2.'),
S('K7 · hesap', 'kolay', 'metin', "<b>21'in 1/7'si kaçtır?</b>", '3', [('7', 'Payda.'), ('14', '21 − 7.'), ('28', 'Toplama.')], '21 ÷ 7.'),
S('K7 · hesap', 'orta', 'metin', "<b>36'nın 5/9'u kaçtır?</b>", '20', [('4', '1/9.'), ('16', '4/9.'), ('31', '36 − 5.')], '5 × 4.'),
S('K7 · hesap', 'zor', 'metin', "<b>Bir sayının 1/5'i 7'dir. Bu sayının 3/5'i kaçtır?</b>", '21', [('35', 'Sayı.'), ('7', '1/5.'), ('14', '2/5.')], '3 × 7.'),
S('K7 · hesap', 'orta', 'metin', "<b>Hangisi 30'un 2/3'üdür?</b>", '20', [('10', '1/3.'), ('15', 'Yarısı.'), ('28', '30 − 2.')], '2 × 10.'),
# K8 problem metin
S('K8 · problem', 'kolay', 'metin', "<b>40 öğrencinin 1/4'ü gözlüklüdür. Kaç öğrenci gözlüklüdür?</b>", '10', [('4', 'Payda.'), ('30', 'Gözlüksüz.'), ('36', '40 − 4.')], '40 ÷ 4.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir manavda 56 karpuzun 3/7'si satıldı. Kaç karpuz kaldı?</b>", '32', [('24', 'Satılan.'), ('8', '1/7.'), ('53', '56 − 3.')], '56 − 24.'),
S('K8 · problem', 'zor', 'metin', "<b>Elif 90 ₺'nin 1/3'ü ile kitap, kalan paranın 1/2'si ile kalem aldı. Kaç lirası kaldı?</b>", '30', [('60', 'Kitaptan sonra.'), ('45', '90 ÷ 2.'), ('15', '30 ÷ 2.')], '90 − 30 = 60; 60 − 30 = 30.'),
S('K8 · problem', 'kolay', 'metin', "<b>Bir kutudaki 18 kalemin 1/3'ü kırmızıdır. Kaç kalem kırmızıdır?</b>", '6', [('3', 'Payda.'), ('12', 'Kırmızı olmayan.'), ('15', '18 − 3.')], '18 ÷ 3.'),
S('K8 · problem', 'orta', 'metin', "<b>Bir yolun uzunluğu 72 km'dir. Ali yolun 5/8'ini gitti. Kaç km gitmiştir?</b>", '45', [('9', '1/8.'), ('27', 'Kalan.'), ('67', '72 − 5.')], '5 × 9.'),
S('K8 · problem', 'zor', 'metin', "<b>Bir sınıfta 28 öğrenci var. Öğrencilerin 3/4'ü geziye katıldı. Katılanların 1/3'ü kızdır. Geziye kaç kız katılmıştır?</b>", '7', [('21', 'Katılanlar.'), ('14', '2/3.'), ('9', '28 ÷ 3.')], '21 ÷ 3.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'görsel', q(SR, "Hangisi şerit modele göre <u>yanlıştır</u>?"), '24\'ün 3/4\'ü 12\'dir.', [('Bir parça 6\'yı gösterir.', 'Doğru.'), ('24\'ün 3/4\'ü 18\'dir.', 'Doğru.'), ('Boyanmamış kısım 6\'yı gösterir.', 'Doğru.')], '18 olmalı.', gorsel='V03'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangisinin sonucu 6 <u>değildir</u>?</b>", '24\'ün 1/3\'ü', [('12\'nin 1/2\'si', '6.'), ('18\'in 1/3\'ü', '6.'), ('30\'un 1/5\'i', '6.')], '8.'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>20'nin 1/4'ünü bulmak için hangisi <u>yapılmaz</u>?</b>", '20 − 4', [('20 ÷ 4', 'Yapılır.'), ('20\'yi 4 eş gruba ayırıp bir grubu almak', 'Yapılır.'), ('4 × ▢ = 20 eşitliğinde ▢\'yi bulmak', 'Yapılır.')], '20 − 4 = 16.'),
S('K7 · hesap', 'kolay', 'metin', "<b>10'un 1/5'i kaçtır?</b>", '2', [('5', 'Payda.'), ('15', 'Toplama.'), ('50', 'Çarpma.')], '10 ÷ 5.'),
]
O_ = [
O('elma', 'kolay', EL, [("12'nin 1/3'ü?", 2, '4', 'Doğru 2 p.'), ("Gruplarla açıkla.", 2, '3 eş gruptan biri', 'Uygun 2 p.')], gorsel='V01'),
O('bilye', 'kolay', BY, [("1/4'ü?", 2, '5', 'Doğru 2 p.'), ("3/4'ü?", 2, '15', 'Doğru 2 p.')], gorsel='V02'),
O('şerit', 'kolay', SR, [("Bir parça?", 2, '6', 'Doğru 2 p.'), ("Boyalı kısım?", 2, '18', 'Doğru 2 p.')], gorsel='V03'),
O('sınıf', 'kolay', SN, [("Kız sayısı?", 2, '12', 'Doğru 2 p.'), ("Erkek sayısı?", 2, '18', 'Doğru 2 p.')], gorsel='V04'),
O('para', 'kolay', PR, [("Harcanan?", 2, '15 ₺', 'Doğru 2 p.'), ("Kalan?", 2, '45 ₺', 'Doğru 2 p.')], gorsel='V05'),
O('Yusuf', 'orta', YS, [("Hatayı açıkla.", 2, 'Yalnız 1/3\'ü buldu.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '12', 'Doğru 2 p.')], gorsel='V06'),
O('yumurta', 'orta', YM, [("Kırık?", 2, '3', 'Doğru 2 p.'), ("Sağlam?", 2, '9', 'Doğru 2 p.')], gorsel='V07'),
O('tablo', 'orta', TB, [("Tabloyu doldur.", 3, '6, 18; 9, 27; 10, 30', 'Her satır 1 p.'), ("Bir ilişki yaz.", 1, '3/4, 1/4\'ün 3 katı', 'Uygun 1 p.')], gorsel='V08'),
O('kitap', 'orta', KT, [("Okunan?", 2, '80', 'Doğru 2 p.'), ("Kalan?", 2, '40', 'Doğru 2 p.')], gorsel='V09'),
O('dizi', 'orta', DZ, [("1/6'sı?", 2, '4', 'Doğru 2 p.'), ("5/6'sı?", 2, '20', 'Doğru 2 p.')], gorsel='V10'),
O('pazar', 'zor', "Bir çiftçi 84 kg domatesin 2/7'sini sattı.", [("Satılan?", 2, '24 kg', 'Doğru 2 p.'), ("Kalan?", 2, '60 kg', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "A: 40'ın 3/5'i, B: 36'nın 2/3'ü", [("İkisini hesapla.", 2, '24 ve 24', 'Her doğru 1 p.'), ("Karşılaştır.", 2, 'Eşit', 'Doğru 2 p.')]),
O('bütün', 'zor', "Bir sayının 1/4'ü 9.", [("Sayıyı bul.", 2, '36', 'Doğru 2 p.'), ("3/4'ünü bul.", 2, '27', 'Doğru 2 p.')]),
O('hata', 'zor', "Can 25'in 3/5'ini 25 ÷ 3 diye hesaplamaya çalıştı.", [("Hatayı açıkla.", 2, 'Paydaya bölüp payla çarpmalı.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '15', 'Doğru 2 p.')]),
O('problem', 'zor', "Bir okulda 120 öğrencinin 3/8'i servisle geliyor.", [("Servisle gelen?", 2, '45', 'Doğru 2 p.'), ("Yürüyerek gelen?", 2, '75', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.6.3', cikti="Bir çokluğun belirtilen bir basit kesir kadarını belirler.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Kesirler', T=T, O_=O_, seed=41163,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Çokluğun kesri kadarı; eşit gruplar, şerit, sınıf, para, hata, yumurta, tablo, kitap, dizi. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.6.3).")
