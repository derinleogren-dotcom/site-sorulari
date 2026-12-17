# M.4.1.5.7 Eşitlikte verilmeyen değer · 4. sınıf · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/mnt/project-files/ilkokul_havuz/_betikler')
from sozel3 import S, O, derle
TR = "Dengede duran terazinin sol kefesinde 3 × 4, sağ kefesinde 2 × ▢ kartı var."
K1 = "Eşitlik kartında 24 + 16 = ▢ + 30 yazıyor."
K2 = "Eşitlik kartında 45 ÷ 5 = 3 × ▢ yazıyor."
KK = "Dengede duran terazinin sol kefesinde 8 ve 5 küplük iki kule, sağ kefesinde 6 küplük bir kule ve küp sayısı bilinmeyen kesik çizgili bir kule var."
KR = "Kerem tahtaya \"18 + 7 = ▢ + 5\" eşitliğini yazmış ve kutuya 25 yazmış. Konuşma balonu boş."
ES = "Solda 6 × 8, 36 ÷ 4 ve 7 + 9; sağda karışık sırada 4 × 4, 50 − 2 ve 3 × 3 ifadeleri var."
EL = "Dengede duran terazinin sol kefesinde 12 elma, sağ kefesinde 7 elma ve içindeki elma sayısı bilinmeyen bir kutu var."
K3 = "Eşitlik kartında 100 − ▢ = 64 + 16 yazıyor."
TB = "Tabloda üç eşitlik var: 9 × 4 = 6 × ▢; 56 ÷ 7 = ▢ − 2; ▢ + 15 = 5 × 5."
AG = "Dengede duran terazinin sol kefesinde 300 g ve 200 g'lık ağırlıklar, sağ kefesinde 150 g'lık bir ağırlık ve değeri bilinmeyen bir ağırlık var."
q = lambda c, s: c + "<br><b>" + s + "</b>"
T = [
# K1 terazi
S('K1 · terazi', 'kolay', 'görsel', q(TR, "Kutuya hangi sayı yazılmalıdır?"), '6', [('12', 'Sol kefe.'), ('5', '2 × 5 = 10.'), ('4', '2 × 4 = 8.')], '12 = 2 × 6.', gorsel='V01'),
S('K1 · terazi', 'orta', 'görsel', q(TR, "Terazinin dengede olması neyi gösterir?"), 'İki kefedeki ifadelerin değeri eşittir.', [('Sol kefe daha ağırdır.', 'Denge.'), ('Sağ kefe daha ağırdır.', 'Denge.'), ('Kefelerde aynı sayılar vardır.', 'Değerler eşit.')], 'Denge = eşitlik.', gorsel='V01'),
S('K1 · terazi', 'zor', 'görsel', q(TR, "Sol kefedeki kart 3 × 6 olsaydı terazinin dengede kalması için kutuya hangi sayı yazılmalıydı?"), '9', [('6', 'Eski.'), ('18', 'Sol.'), ('8', '16.')], '18 = 2 × 9.', gorsel='V01'),
S('K1 · terazi', 'kolay', 'görsel', q(KK, "Kesik çizgili kulede kaç küp olmalıdır?"), '7', [('13', 'Sol toplam.'), ('6', 'Sağdaki kule.'), ('19', '13 + 6.')], '8 + 5 = 6 + 7.', gorsel='V04'),
S('K1 · terazi', 'orta', 'görsel', q(KK, "Hangi eşitlik teraziyi gösterir?"), '8 + 5 = 6 + ▢', [('8 + 5 = ▢', 'Sağda 6 da var.'), ('8 × 5 = 6 × ▢', 'Toplama.'), ('8 + 5 + 6 = ▢', 'İki taraf.')], 'İki kefe.', gorsel='V04'),
S('K1 · terazi', 'zor', 'görsel', q(KK, "Sol kefeden 5 küplük kule alınırsa dengenin sağlanması için kesik çizgili kulede kaç küp olmalıdır?"), '2', [('7', 'Eski.'), ('8', 'Sol.'), ('3', '8 − 5.')], '8 = 6 + 2.', gorsel='V04'),
S('K1 · terazi', 'kolay', 'görsel', q(EL, "Kutuda kaç elma olmalıdır?"), '5', [('7', 'Sağdaki.'), ('12', 'Sol.'), ('19', 'Toplam.')], '12 = 7 + 5.', gorsel='V07'),
S('K1 · terazi', 'orta', 'görsel', q(EL, "Sol kefeye 3 elma daha konursa dengenin sağlanması için kutuda kaç elma olmalıdır?"), '8', [('5', 'Eski.'), ('3', 'Eklenen.'), ('15', 'Sol.')], '15 = 7 + 8.', gorsel='V07'),
S('K1 · terazi', 'zor', 'görsel', q(EL, "Her kefeye 4'er elma daha konursa kutudaki elma sayısı nasıl değişmelidir?"), 'Değişmemelidir.', [('4 artmalıdır.', 'İki yana eşit eklendi.'), ('4 azalmalıdır.', 'Değişmez.'), ('8 artmalıdır.', 'Değişmez.')], 'İki yana aynı ekleme dengeyi bozmaz.', gorsel='V07'),
S('K9 · ağırlık', 'kolay', 'görsel', q(AG, "Değeri bilinmeyen ağırlık kaç gramdır?"), '350', [('500', 'Sol toplam.'), ('150', 'Sağdaki.'), ('650', 'Toplam.')], '500 − 150.', gorsel='V10'),
S('K9 · ağırlık', 'orta', 'görsel', q(AG, "Sol kefedeki 200 g'lık ağırlık 400 g'lıkla değiştirilirse bilinmeyen ağırlık kaç gram olmalıdır?"), '550', [('350', 'Eski.'), ('400', 'Yeni ağırlık.'), ('700', 'Sol.')], '700 − 150.', gorsel='V10'),
S('K9 · ağırlık', 'zor', 'görsel', q(AG, "Bilinmeyen ağırlık yerine yalnızca 50 g'lık ağırlıklar kullanılacaktır. Kaç tane gerekir?"), '7', [('5', '250.'), ('10', '500.'), ('3', '150.')], '350 ÷ 50.', gorsel='V10'),
# K2 eşitlik kartı toplama/çıkarma
S('K2 · eşitlik kartı', 'kolay', 'görsel', q(K1, "Kutuya hangi sayı yazılmalıdır?"), '10', [('40', 'Sol toplam.'), ('70', '40 + 30.'), ('14', '24 − 10.')], '40 = 10 + 30.', gorsel='V02'),
S('K2 · eşitlik kartı', 'orta', 'görsel', q(K1, "Eşittir işaretinin bu karttaki anlamı nedir?"), 'İki yanın değeri aynıdır.', [('Sağa işlemin sonucu yazılır.', 'Denge.'), ('Sol taraf büyüktür.', 'Eşit.'), ('Sağ taraf büyüktür.', 'Eşit.')], 'Denge.', gorsel='V02'),
S('K2 · eşitlik kartı', 'zor', 'görsel', q(K1, "Karttaki 30 yerine 25 yazılsaydı kutuya hangi sayı yazılırdı?"), '15', [('10', 'Eski.'), ('5', 'Fark.'), ('65', 'Toplama.')], '40 − 25.', gorsel='V02'),
S('K2 · eşitlik kartı', 'kolay', 'görsel', q(K3, "Kutuya hangi sayı yazılmalıdır?"), '20', [('80', 'Sağ.'), ('36', '100 − 64.'), ('16', 'Sağdaki.')], '100 − 20 = 80.', gorsel='V08'),
S('K2 · eşitlik kartı', 'orta', 'görsel', q(K3, "Eşitliğin sağ tarafının değeri kaçtır?"), '80', [('48', 'Çıkarma.'), ('20', 'Kutu.'), ('100', 'Sol baş.')], '64 + 16.', gorsel='V08'),
S('K2 · eşitlik kartı', 'zor', 'görsel', q(K3, "Sağdaki 16 yerine 26 yazılsaydı kutuya hangi sayı yazılırdı?"), '10', [('20', 'Eski.'), ('30', 'Ters.'), ('90', 'Sağ.')], '100 − 90.', gorsel='V08'),
S('K2 · eşitlik kartı', 'orta', 'metin', "<b>35 + ▢ = 50 + 12 eşitliğinde ▢ kaçtır?</b>", '27', [('62', 'Sağ.'), ('15', '50 − 35.'), ('97', 'Toplam.')], '62 − 35.'),
S('K2 · eşitlik kartı', 'kolay', 'metin', "<b>9 + 6 = ▢ + 5 eşitliğinde ▢ kaçtır?</b>", '10', [('15', 'Sol.'), ('20', '15 + 5.'), ('11', '6 + 5.')], '15 − 5.'),
# K4 çarpma/bölme
S('K4 · çarpma-bölme', 'kolay', 'görsel', q(K2, "Kutuya hangi sayı yazılmalıdır?"), '3', [('9', 'Sol.'), ('27', '3 × 9.'), ('6', '3 × 6 = 18.')], '9 = 3 × 3.', gorsel='V03'),
S('K4 · çarpma-bölme', 'orta', 'görsel', q(K2, "Sol tarafın değeri kaçtır?"), '9', [('40', 'Çıkarma.'), ('50', 'Toplama.'), ('225', 'Çarpma.')], '45 ÷ 5.', gorsel='V03'),
S('K4 · çarpma-bölme', 'zor', 'görsel', q(K2, "Karttaki 45 yerine 60 yazılsaydı kutuya hangi sayı yazılırdı?"), '4', [('3', 'Eski.'), ('12', 'Sol.'), ('5', '15.')], '12 = 3 × 4.', gorsel='V03'),
S('K4 · çarpma-bölme', 'orta', 'metin', "<b>4 × 9 = 12 × ▢ eşitliğinde ▢ kaçtır?</b>", '3', [('36', 'Sol.'), ('4', '48.'), ('24', 'Çıkarma.')], '36 ÷ 12.'),
S('K4 · çarpma-bölme', 'zor', 'metin', "<b>72 ÷ ▢ = 2 × 4 eşitliğinde ▢ kaçtır?</b>", '9', [('8', 'Sağ.'), ('64', 'Çıkarma.'), ('6', '12.')], '72 ÷ 9 = 8.'),
S('K4 · çarpma-bölme', 'kolay', 'metin', "<b>5 × 4 = 10 × ▢ eşitliğinde ▢ kaçtır?</b>", '2', [('20', 'Sol.'), ('10', '100.'), ('4', '40.')], '20 = 10 × 2.'),
# K5 tablo
S('K5 · tablo', 'kolay', 'görsel', q(TB, "Birinci eşitlikteki kutuya hangi sayı yazılmalıdır?"), '6', [('36', 'Sol.'), ('4', '24.'), ('9', '54.')], '36 = 6 × 6.', gorsel='V09'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "İkinci eşitlikteki kutuya hangi sayı yazılmalıdır?"), '10', [('8', 'Sol.'), ('6', '4.'), ('63', 'Toplama.')], '8 = 10 − 2.', gorsel='V09'),
S('K5 · tablo', 'orta', 'görsel', q(TB, "Üçüncü eşitlikteki kutuya hangi sayı yazılmalıdır?"), '10', [('25', 'Sağ.'), ('40', '25 + 15.'), ('15', 'Sol.')], '25 − 15.', gorsel='V09'),
S('K5 · tablo', 'zor', 'görsel', q(TB, "Üç kutuya yazılacak sayıların toplamı kaçtır?"), '26', [('24', '6 + 8 + 10.'), ('30', '10 + 10 + 10.'), ('16', 'İki kutu.')], '6 + 10 + 10.', gorsel='V09'),
# K6 hata
S('K6 · hata', 'kolay', 'görsel', q(KR, "Kutuya doğru olarak hangi sayı yazılmalıdır?"), '20', [('25', 'Kerem.'), ('30', '25 + 5.'), ('5', 'Sağ.')], '25 = 20 + 5.', gorsel='V05'),
S('K6 · hata', 'orta', 'görsel', q(KR, "Kerem'in hatası nedir?"), 'Eşittiri sonucu yazma işareti sanmıştır.', [('Toplamayı yanlış yapmıştır.', '18 + 7 = 25 doğru.'), ('5\'i çıkarmıştır.', 'Kutuya 25.'), ('Hata yapmamıştır.', '25 + 5 = 30.')], 'Sağ taraf 30 oldu.', gorsel='V05'),
S('K6 · hata', 'zor', 'görsel', q(KR, "Kerem'in yazdığına göre sağ tarafın değeri sol taraftan kaç fazladır?"), '5', [('25', 'Sol.'), ('30', 'Sağ.'), ('0', 'Eşit değil.')], '30 − 25.', gorsel='V05'),
S('K6 · hata', 'orta', 'metin', "<b>Ela, 6 × 5 = ▢ × 3 eşitliğinde kutuya 30 yazdı. Doğru sayı kaçtır?</b>", '10', [('30', 'Sol.'), ('15', '45.'), ('90', '30 × 3.')], '30 = 10 × 3.'),
S('K6 · hata', 'zor', 'metin', "<b>Can, 40 − 15 = ▢ − 5 eşitliğinde kutuya 20 yazdı. Doğru sayı kaçtır?</b>", '30', [('20', 'Çıkardı.'), ('25', 'Sol.'), ('35', '40 − 5.')], '25 = 30 − 5.'),
# K7 eşleştirme
S('K7 · eşleştirme', 'kolay', 'görsel', q(ES, "6 × 8 ifadesi sağdaki hangi ifadeye eşittir?"), '50 − 2', [('4 × 4', '16.'), ('3 × 3', '9.'), ('Hiçbiri', '48.')], '48.', gorsel='V06'),
S('K7 · eşleştirme', 'orta', 'görsel', q(ES, "36 ÷ 4 ifadesi sağdaki hangi ifadeye eşittir?"), '3 × 3', [('4 × 4', '16.'), ('50 − 2', '48.'), ('Hiçbiri', '9.')], '9.', gorsel='V06'),
S('K7 · eşleştirme', 'zor', 'görsel', q(ES, "7 + 9 = 4 × 4 eşitliğinde 4 × 4 yerine 2 × ▢ yazılsaydı kutuya hangi sayı gelirdi?"), '8', [('16', 'Değer.'), ('4', '8.'), ('7', '14.')], '16 = 2 × 8.', gorsel='V06'),
S('K7 · eşleştirme', 'orta', 'metin', "<b>Hangisi 8 × 3 ifadesine eşittir?</b>", '30 − 6', [('20 + 3', '23.'), ('48 ÷ 3', '16.'), ('4 × 5', '20.')], '24.'),
S('K7 · eşleştirme', 'zor', 'metin', "<b>Hangi ifade 63 ÷ 9 ile eşit değerdedir?</b>", '14 ÷ 2', [('3 × 3', '9.'), ('10 − 4', '6.'), ('2 × 4', '8.')], '7.'),
# K8 açıklama
S('K8 · açıklama', 'orta', 'metin', "<b>12 + 8 = 15 + 5 eşitliğinin doğru olduğu nasıl açıklanır?</b>", 'İki tarafın değeri de 20\'dir.', [('Her iki tarafta da iki sayı vardır.', 'Değere bakılır.'), ('İki tarafta da toplama vardır.', 'Değere bakılır.'), ('Sayıların hepsi çifttir.', '15 tek.')], '20 = 20.'),
S('K8 · açıklama', 'kolay', 'metin', "<b>Hangisi doğru bir eşitliktir?</b>", '7 + 3 = 5 + 5', [('7 + 3 = 5 + 4', '10 ≠ 9.'), ('7 + 3 = 6 + 5', '10 ≠ 11.'), ('7 + 3 = 2 + 9', '10 ≠ 11.')], '10 = 10.'),
S('K8 · açıklama', 'zor', 'metin', "<b>a + 14 = 30 + 6 ise a × 2 kaçtır?</b>", '44', [('22', 'a.'), ('72', '36 × 2.'), ('36', 'Sağ.')], 'a = 22.'),
S('K8 · açıklama', 'kolay', 'metin', "<b>20 = 4 × ▢ eşitliğinde ▢ kaçtır?</b>", '5', [('4', '16.'), ('16', 'Çıkarma.'), ('80', 'Çarpma.')], '4 × 5.'),
S('K8 · açıklama', 'orta', 'metin', "<b>▢ − 8 = 3 × 7 eşitliğinde ▢ kaçtır?</b>", '29', [('21', 'Sağ.'), ('13', '21 − 8.'), ('31', '23.')], '21 + 8.'),
# K3 olumsuz
S('K3 · olumsuz', 'orta', 'görsel', q(ES, "Hangisi soldaki ifadelerden birine eşit <u>değildir</u>?"), '5 × 5', [('4 × 4', '7 + 9.'), ('50 − 2', '6 × 8.'), ('3 × 3', '36 ÷ 4.')], '25 eşleşmez.', gorsel='V06'),
S('K3 · olumsuz', 'kolay', 'metin', "<b>Hangisi 12'ye eşit <u>değildir</u>?</b>", '3 × 5', [('3 × 4', '12.'), ('6 + 6', '12.'), ('24 ÷ 2', '12.')], '15.'),
S('K3 · olumsuz', 'zor', 'metin', "<b>Hangi eşitlik <u>doğru değildir</u>?</b>", '36 ÷ 6 = 2 × 4', [('5 × 6 = 15 × 2', '30.'), ('40 − 8 = 4 × 8', '32.'), ('7 × 7 = 50 − 1', '49.')], '6 ≠ 8.'),
S('K2 · eşitlik kartı', 'kolay', 'görsel', q(K1, "Eşitliğin sol tarafının değeri kaçtır?"), '40', [('30', 'Sağdaki sayı.'), ('8', 'Çıkarma.'), ('384', 'Çarpma.')], '24 + 16.', gorsel='V02'),
S('K6 · hata', 'zor', 'görsel', q(KR, "Kutuda 25 kalsaydı, eşitliğin doğru olması için soldaki 7 yerine hangi sayı yazılmalıydı?"), '12', [('7', 'Eski.'), ('5', 'Sağdaki.'), ('30', 'Sağ toplam.')], '18 + 12 = 30.', gorsel='V05'),
]
O_ = [
O('terazi', 'kolay', TR, [("Kutuyu doldur.", 2, '6', 'Doğru 2 p.'), ("Eşitliği açıkla.", 2, '3 × 4 = 12 = 2 × 6', 'Uygun 2 p.')], gorsel='V01'),
O('kart', 'kolay', K1, [("Kutuyu doldur.", 2, '10', 'Doğru 2 p.'), ("Eşittirin anlamını açıkla.", 2, 'İki yan eşit değerde.', 'Uygun 2 p.')], gorsel='V02'),
O('bölme kartı', 'kolay', K2, [("Kutuyu doldur.", 2, '3', 'Doğru 2 p.'), ("Kontrol et.", 2, '9 = 9', 'Uygun 2 p.')], gorsel='V03'),
O('küp', 'kolay', KK, [("Kesik kuleyi bul.", 2, '7', 'Doğru 2 p.'), ("Eşitliği yaz.", 2, '8 + 5 = 6 + 7', 'Doğru 2 p.')], gorsel='V04'),
O('Kerem', 'kolay', KR, [("Hatayı açıkla.", 2, 'Eşittiri sonuç sandı.', 'Uygun 2 p.'), ("Doğrusunu yaz.", 2, '20', 'Doğru 2 p.')], gorsel='V05'),
O('eşleştir', 'orta', ES, [("Eşleştir.", 3, '6×8↔50−2, 36÷4↔3×3, 7+9↔4×4', 'Her doğru 1 p.'), ("Birini açıkla.", 1, 'Değerler eşit', 'Uygun 1 p.')], gorsel='V06'),
O('elma', 'orta', EL, [("Kutudaki elma?", 2, '5', 'Doğru 2 p.'), ("Sola 3 elma eklenirse?", 2, '8', 'Doğru 2 p.')], gorsel='V07'),
O('fark kartı', 'orta', K3, [("Kutuyu doldur.", 2, '20', 'Doğru 2 p.'), ("Nasıl bulduğunu açıkla.", 2, 'Sağ 80; 100 − 20 = 80', 'Uygun 2 p.')], gorsel='V08'),
O('tablo', 'orta', TB, [("Kutuları doldur.", 3, '6, 10, 10', 'Her doğru 1 p.'), ("Birini kontrol et.", 1, 'ör. 36 = 36', 'Uygun 1 p.')], gorsel='V09'),
O('ağırlık', 'orta', AG, [("Bilinmeyen ağırlık?", 2, '350 g', 'Doğru 2 p.'), ("Nasıl buldun?", 2, '500 − 150', 'Uygun 2 p.')], gorsel='V10'),
O('üret', 'zor', "▢ + 18 = 40 − 7", [("Kutuyu bul.", 2, '15', 'Doğru 2 p.'), ("Eşitliğin sağlandığını göster.", 2, '33 = 33', 'Uygun 2 p.')]),
O('iki kutu', 'zor', "6 × ▢ = 48 ve ▢ + ▢ = 30 − 14 (iki eşitlikte aynı sayı)", [("Sayıyı bul.", 2, '8', 'Doğru 2 p.'), ("İkisini de kontrol et.", 2, '48 = 48; 16 = 16', 'Uygun 2 p.')]),
O('problem', 'zor', "Elif'in 25 + 15 boncuğu, Can'ın 30 boncuğu ve bir kutu boncuğu var. İkisinin boncukları eşit.", [("Eşitliği yaz.", 2, '25 + 15 = 30 + ▢', 'Uygun 2 p.'), ("Kutuda kaç boncuk?", 2, '10', 'Doğru 2 p.')]),
O('hata', 'zor', "Can 7 × 8 = ▢ × 4 için kutuya 56 yazdı.", [("Hatayı açıkla.", 2, 'Sağ tarafı hesaba katmadı.', 'Uygun 2 p.'), ("Doğrusunu bul.", 2, '14', 'Doğru 2 p.')]),
O('karşılaştır', 'zor', "A: 90 ÷ ▢ = 3 × 5, B: 90 − ▢ = 3 × 5", [("A'daki kutu?", 2, '6', 'Doğru 2 p.'), ("B'deki kutu?", 2, '75', 'Doğru 2 p.')]),
]
derle(kod='M.4.1.5.7', cikti="Aralarında eşitlik durumu olan iki matematiksel ifadeden birinde verilmeyen değeri belirler ve eşitliğin sağlandığını açıklar.",
      ders='Matematik', ders_kod='matematik', ders_klasor='matematik_ilk', konu='Eşitlik', T=T, O_=O_, seed=41157,
      gorsel_hedef=0.65, sinif=4, gorsel_max=4,
      not_="Eşitlikte bilinmeyen; terazi, eşitlik kartı, küp kuleleri, hata, eşleştirme, tablo, ağırlık. Görseller vektör (gorseller/matematik_ilk/4/M.4.1.5.7).")
