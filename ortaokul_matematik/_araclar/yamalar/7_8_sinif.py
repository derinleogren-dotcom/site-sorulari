Y = yama
k = "M.8.1.3.1"
Y(k, "O13", ("Hangi firmanın 400 m²'lik", "Hangi firmanın 625 m²'lik"), ("Çevre 80 m: Güven 3600 TL, Bahar 3200 + 400 = 3600 TL. İkisi eşittir; hangisi seçilirse seçilsin aynı tutar ödenir.", "Kenar 25 m, çevre 100 m: Güven 4500 TL, Bahar 4000 + 400 = 4400 TL. Bahar 100 TL daha uygundur."))
k = "M.8.1.3.2"
Y(k, "T94", ("30 kişi için 30 minder alınmıştır, ama bir mindere bir kişi oturacak ve düzen tam kare olacaktır.", "Kulüpte 30 minder vardır; düzenin tam kare olması için minder eklenebilir ya da çıkarılabilir."))
Y(k, "T60", ("Taban kenarı 6 m'yi aşan çadır, kenar uzunluğu 7 m olan boşluğa sığmalıdır.", "Çadırın taban kenarı 6 m'den uzun olmalı ve çadır, bir kenarı 7 m olan kare biçimli boşluğa sığmalıdır."))
Y(k, "T58", ("Kutuların iç kenarları tam santimetredir ve her santimetresi için karton gideri 3 TL'dir.", "Kutuların bir iç kenarı santimetre cinsinden doğal sayıdır. Kutunun karton gideri, bir iç kenarının her santimetresi için 3 TL'dir."))
Y(k, "T100", ("toplam uzunluğu aşağıdakilerden hangisi olabilir?", "toplam uzunluğu aşağıdakilerden hangisine en yakındır?"))
Y("M.8.1.3.3", "T89", ("Bir yamaç paraşütü merkezi iki pistin eğim uzunluğunu ve boyunu veriyor.", "Bir yamaç paraşütü merkezinin dört pisti için iniş uzunluğu ve bekleme süresi tablodadır."))
Y("M.8.1.3.4", "O34", ("Bir hesap makinesinin ekranına √75 ÷ √3 yazılmış, eşittir tuşuna basılmamıştır.", "Bir hesap makinesinin ekranında √75 ÷ √3 işlemi yazılıdır; sonuç henüz görünmemektedir."))
k = "M.8.1.3.5"
Y(k, "O25", ("Sahne 12 m kablo istediğine göre hangi önerinin yetersiz kalacağını açıklayınız.", "Sahne için 12 m kablo gerektiğine göre önerilerin yeterli olup olmayacağını açıklayınız."))
Y(k, "O21", ("En çok parça elde etmek için nasıl kesim yapılacağını bulunuz.", "Çıta yalnız bir tür parçaya da kesilebilseydi en çok kaç parça elde edileceğini, kesimi belirterek bulunuz."))
k = "M.8.1.3.7"
Y(k, "O3", ("0,25 m² satırına kenar olarak 0,05 m ve 5 cm yazmıştır.", "Tablodaki soru işaretli hücrelerden 0,25 m² satırında olanlara 0,05 m ve 5 cm yazmayı düşünmektedir."), ("0,25 m² satırındaki iki değeri düzeltiniz.", "Öğrencinin 0,25 m² satırı için düşündüğü iki değeri düzeltiniz."))
Y(k, "O15", ("6 izci için taban alanı en az", "6 tulumun tek sıra hâlinde yan yana serilebilmesi için taban alanı en az"))
k = "M.8.1.3.8"
Y(k, "T89", g=G("belge", "BULMACA", [("A kutusu", "√■ rasyonel, 40 < ■ < 60"), ("B kutusu", "√(■ · 2) rasyonel, 0 < ■ < 10"), ("C kutusu", "√0,0■ rasyonel, ■ bir rakam")]))
Y(k, "T7", ("Üç nokta, açılımın aynı düzenle sürdüğünü ya da devretmeden devam ettiğini gösterir.", "I. kartta 3 rakamı sonsuza kadar yinelenir. II. karttaki açılım √2 sayısınındır. IV. kartta 1'lerin arasındaki sıfırların sayısı her adımda bir artar."))
Y(k, "T87", ("Çapı bilgi kartında yazan pizza", "Çapı çizimde yazan pizza"), g=G("sekil", 330, 300, [("dilim", 165, 120, 100, i * 45, i * 45 + 45, 3 if i == 1 else 1) for i in range(8)] + [("ok", 165, 252, 67, 252), ("ok", 165, 252, 263, 252), ("yazi", 165, 280, "Çap: 30 cm")]))
k = "M.8.4.1.1"
Y(k, "T3", ("Tam şarjlı olmayan iki telefonun", "İki telefonun"))
Y(k, "T58", ("öğrencinin adımları karışmıştır.", "öğrencinin adımları karışmıştır. Öğrenci, ölçeği çizdiği eksenin üzerine yazacak, sütunları bu ölçeğe göre çizecek, renklerin anlamını en son belirtecektir."))
Y(k, "O11", ("Turnuva için yalnız iki spora saha ayrılacaksa öğrencilerin yüzde kaçının sporunun oynanacağını hesaplayınız.", "Turnuvada saha yalnız en çok seçilen iki spora ayrılırsa öğrencilerin yaklaşık yüzde kaçının seçtiği sporun oynanacağını hesaplayınız."))
Y(k, "O1", ("Dört günün yükü en az kaç tam dolu seferle taşınabilirdi? Hesaplayınız.", "Dört günün toplam yükünün 20 tonluk tek kamyonla en az kaç seferde taşınabileceğini hesaplayınız."))
k = "M.8.4.1.2"
Y(k, "T63", ("İki sınıfın seçimleri ayrı daire grafiklerinde", "İki sınıfın en sevdiği sporlar ayrı daire grafiklerinde"), ("İki sınıfta spor diyenlerin toplamı", "İki sınıfta futbolu seçenlerin toplamı"))
Y(k, "T68", ("Bir ajans, afişteki daire grafiğinde en çok 5 dilim olmasını ve hiçbir dilimin 30°'den küçük olmamasını istemektedir.", "Bir ajans, afişteki daire grafiğinin açılarının eksiksiz bir daire oluşturmasını, en çok 5 dilim bulunmasını ve hiçbir dilimin 30°'den küçük olmamasını istemektedir."))
k = "M.8.2.1.1"
Y(k, "T25", ("Tabloya, alt satırdaki değeri üst satırdakinin tam 5 katı olan yeni bir sütun eklenecektir.\n\nBu sütunun üst satırına hangi sayı yazılır?", "Sütunlardan yalnız birinde alt satırdaki değer, üst satırdaki sayının tam 3 katıdır.\n\nBu sütunun üst satırında hangi sayı vardır?"), cevap="B",
  ilke="Koşul, üst satırdaki sayılar ifadede yerine yazılarak sınanır.", sonuc="x = 3 için 2 · 3 + 3 = 9 ve 9 = 3 · 3'tür. x = 1 için 5 ≠ 3, x = 2 için 7 ≠ 6 olur; değeri 15 olan sütunda x = 6 ve 15 ≠ 18'dir.",
  celdiriciler={"A": "2x + 3 = 3x yerine 2x + x = 3 yazıp x = 1 bulur.", "C": "İlk sütunun alt satırındaki 5 değerini üst satırdaki sayı sanır.", "D": "15'in 3'e tam bölündüğünü görüp alt satırdaki değeri yazar."})
Y(k, "T91", ("Bir teleferiğin kalkış istasyonundan olan yüksekliği, geçen t dakikaya göre 45t metredir.", "Yer düzeyinden kalkan bir teleferiğin yerden yüksekliği, geçen t dakikaya göre 45t metredir."), ("kartal ve 200 m yüksekteki dağ evi", "kartal ve yerden 200 m yüksekteki dağ evi"))
Y(k, "O7", ("x birim uzunluğunu 3 kareyle gösteriyor ve", "x uzunluğunu 3 kareyle, 1 birimi 1 kareyle gösteriyor;"), ("ikinci şeridi çizerek hangi şeridin uzun olduğunu belirtiniz.", "ikinci şeridi çizerek iki şeridin uzunluğunu karşılaştırınız."), ("x 4 kareyle gösterilseydi şeritlerin yine eşit olup olmayacağını açıklayınız.", "x 4 kareyle gösterilseydi bu karşılaştırmanın değişip değişmeyeceğini açıklayınız."), ("Eşit olmaz: 2 · 4", "Değişir, ikinci şerit uzun olur: 2 · 4"))
Y(k, "O23", ("Yatay ve düşey kolların uzunluklarını", "Köşedeki kareyi yalnız yatay kola sayarak yatay ve düşey kolların uzunluklarını"))
k = "M.8.2.1.2"
Y(k, "O7", ("Emre'nin hatalı olduğu satırı belirleyerek nedenini açıklayınız.", "Emre'nin −4 ile yaptığı çarpmaları yazdığı satırı bularak bu satırda neyi eksik bıraktığını açıklayınız."))
Y(k, "O33", ("ortak kısa bir kenar boyunca birleşmiştir", "x m'lik kenar boyunca birleşmiştir"))
Y("M.8.2.1.3", "O25", ("Ada, üç ifadenin", "Ada, iki ifadenin"))
k = "M.8.2.2.1"
Y(k, "T101", ("Payları toplamıştır ; 18", "İki tarafı 9 ile çarpmıştır ; 18"), ("Payları toplamıştır ; 40,5", "İki tarafı 9 ile çarpmıştır ; 40,5"), ("Payların toplanması gerektiğini bilmez.", "Doğru çözümü bulur ama hatayı paydayı yok eden çarpma adımında arar."), ("Öğrencinin bulduğu sonucu doğru sanır.", "Hatayı yanlış adımda arar, öğrencinin bulduğu sonucu da doğru sanır."))
Y(k, "O29", ("İki mağara gezgini 90 m derinlikteki bir mağaranın girişinden inmeye başlıyor.", "90 m derinliğindeki bir mağarada Yiğit girişten, Önder ise 10 m derinlikteki sahanlıktan aynı anda inmeye başlıyor."))
k = "M.8.5.1.1"
Y(k, "T119", ("Bu çarkta birbirine komşu dilimlerdeki harflerden oluşan kaç farklı harf ikilisi vardır?", "Bu çarkta komşu iki dilimde bulunan iki farklı harften kaç değişik harf ikilisi oluşur?"))
Y(k, "T42", ("Bir kenarında masaya oturan dörtyüzlü zar", "Bir yüzü masaya gelen dörtyüzlü zar"))
Y(k, "T117", ("Bir yolcunun bileti ıslanmış, kodun yalnız bir bölümü okunabilmektedir.", "Bir yolcunun bileti ıslanmış, vagon numarasının yanındaki tek harf silinmiştir."))
Y(k, "T89", ("Üç ipucu verilmiştir.", "Çekmecelerin adları ve iki ipucu karttadır."))
Y("M.8.5.1.2", "T75", ("A ve B küplerinin yüzlerindeki sayılar açınım olarak verilmiştir.", "A ve B, küp biçiminde iki zardır; altışar yüzleri görselde yan yana gösterilmiştir."))
Y("M.8.5.1.3", "T26", ("Bir salyangoz yarışı oyununda her elemeden sonra bir salyangoz oyundan çıkıyor ve kalanlardan biri kurayla \"şanslı\" ilan ediliyor. Oyuna 5 salyangoz başlıyor.", "Bir oyun 5 oyuncak salyangozla başlıyor. Her turda önce oyunda bulunanlardan biri kurayla \"şanslı\" ilan ediliyor, sonra bir salyangoz oyundan çıkıyor."), ("Kalan bir salyangozun", "Hâlâ oyunda olan bir salyangozun"))
k = "M.8.5.1.4"
Y(k, "O6", ("Yorumdaki yanlış satırı belirleyiniz.", "Yorumdaki ilk yanlış satırı belirleyiniz."))
Y(k, "T70", ("kazanma olasılıkları doğruda verilmiştir.", "kazanma olasılıkları tablodadır."))
Y("M.8.5.1.5", "O25", ("3. kattaki bir dairenin çıkma olasılığını, bu kattaki", "Kurada çıkan dairenin 3. katta bulunma olasılığını, bu kattaki"))
# ---- M.8.1.1 ve M.8.1.2 ----
Y("M.8.1.1.2", "T29", g=G("kartlar", ["48 elma", "60 armut"], W=360))
Y("M.8.1.2.1", "O34", g=G("sutun", ["bırakma", "1. sıçrama", "2. sıçrama"], [324, 108, 36], "Yükseklik (cm)", adim=60))
Y("M.8.1.2.2", "T23", g=G("sekil", 640, 110, [z for i, t in enumerate(["3⁵", "?", "?", "?"]) for z in [("cokgen", [(10 + i*180, 45), (90 + i*180, 45), (90 + i*180, 95), (10 + i*180, 95)], 0), ("yazi", 50 + i*180, 77, t, 21)]] + [z for i, t in enumerate(["÷ 3²", "× 9", "karesini al"]) for z in [("ok", 94 + i*180, 70, 184 + i*180, 70), ("yazi", 139 + i*180, 34, t, 19)]]))
# ---- 7. sınıf ----
Y("MAT.7.1.2", "T32", g=G("sekil", 620, 150, [("cokgen", [(20, 70), (600, 70), (600, 120), (20, 120)], 1)] + [("cizgi", 30 + 28*i, 70, 30 + 28*i, 92 if i % 2 == 0 else 81) for i in range(21)] + [("yazi", 30, 112, "0"), ("yazi", 583, 112, "1 m"), ("cokgen", [(30, 38), (262, 38), (282, 50), (262, 62), (30, 62)], 3), ("cizgi", 282, 26, 282, 70, 1)]), ilke="Cetvelde büyük aralık 0,1 m'dir; iki büyük çizginin ortasındaki kısa çizgi 0,05 m ekler.")
Y("MAT.7.1.3", "T57", ("K arabası yolun 5/8'ini, L 0,6'sını, M 7/12'sini gitti.", "Her arabanın, yolun ne kadarını gittiği tablodadır."), g=G("tablo", ["Araba", "Yolun gidilen kısmı"], [["K", "5/8"], ["L", "0,6"], ["M", "7/12"]]))
Y("MAT.7.1.3", "O24", ("Tahminlerden hangisinin hiç yapılmasaydı da aralığın değişmeyeceğini nedeniyle açıklayınız.", "Hangi iki tahmin hiç yapılmasaydı da aralığın değişmeyeceğini nedeniyle açıklayınız."), ("−1/2 (ya da −1/5); −0,4'ten büyük olan sayı zaten −1/2'den de büyüktür", "−1/2 ile −1/5; −0,4'ten büyük sayı zaten −1/2'den; −0,25'ten küçük sayı da zaten −1/5'ten küçüktür"), ("Gereksiz tahmini yazıp nedenini açıklamayan", "Yalnız bir gereksiz tahmini nedeniyle yazan ya da ikisini neden belirtmeden yazan"))
Y("MAT.7.1.4", "T101", ("A: 30", "K: 30"), ("B: 24", "L: 24"), ("C: 40", "M: 40"), ("D: 28", "N: 28"), ("En çok D'de", "En çok N'de"), ("C'de 18 m", "M'de 18 m"), ("A'da 22,5", "K'da 22,5"), ("B'de 20 m", "L'de 20 m"), secenekler=["K", "L", "M", "N"], cevap="D", g=G("tablo", ["Top", "Uzunluk (m)", "Satılan kısım"], [["K", "30", "2/5"], ["L", "24", "1/6"], ["M", "40", "0,55"], ["N", "28", "0,25"]]),
  celdiriciler={"A": "2/5'i 0,25 diye çevirir; K'da 22,5 m kaldığını sanır.", "B": "Satılan kısmın en küçük olmasını yeterli sayar; L'de 20 m kalır.", "C": "En uzun topu seçer; M'de 18 m kalır."})
Y("MAT.7.3.1", "T73", g=G("sekil", 560, 230, [("cokgen", [(50, 170), (230, 170), (133, 101)], 0), ("cokgen", [(510, 170), (330, 170), (427, 101)], 1), ("cizgi", 280, 20, 280, 215, 1), ("aci", (50, 170), (230, 170), (133, 101), "40°"), ("olcu", 50, 170, 230, 170, "5 cm", -22), ("olcu", 50, 170, 133, 101, "3 cm", 26), ("yazi", 420, 198, "?"), ("yazi", 484, 128, "?")]), kok="Mavi üçgen kesikli doğruya göre yansıtılmıştır. Mavi üçgenin çevresi 11,3 cm'dir.\n\nGörüntü üçgenin, mavi üçgende uzunluğu yazılmamış olan kenara karşılık gelen kenarı kaç cm'dir?")
Y("MAT.7.4.1", "T44", ("Sarı yapının önden,", "Sarı yapı 11 küpten oluşmaktadır. Bu yapının önden,"))
Y("MAT.7.4.1", "T74", g=G("kupler", [[3, 3, 2], [3, 2, 2]], 40, "kahve"))
Y("MAT.7.4.2", "T53", g=G("prizma", 3, 3, 3, birim=True))
Y("MAT.7.4.3", "T14", ("Bilge bu kez kutuya önce II'deki", "I'deki yapının tam sığdığı bir kutu vardır. Bilge, boş kutuya önce II'deki"))
Y("MAT.7.4.4", "T12", g=G("prizma", 10, 5, 2, "10 m", "5 m", "2 m"))
Y("MAT.7.4.4", "T82", ("b ve c ayrıtları sabit tutulan kutuların", "b = 2 cm ve c = 5 cm olan kutuların"), g=G("cizgi", ["1", "2", "3", "4"], [10, 20, 30, 40], "V (cm³)", "a (cm)"))
Y("MAT.7.4.4", "T103", ("bir bölmenin ölçüleri çizimdedir.", "bir bölmenin ölçüleri çizimdedir. Her sırada bölmelerin 4 cm'lik kenarları uç uca gelmektedir."))
Y("MAT.7.4.5", "T10", g=G("prizma", 1, 1, 1, "1 dm", "1 dm", "1 dm"))
Y("MAT.7.4.6", "T11", ("Küplerden biri 1 birim ayrıtlıdır.", "Yapıdaki her küpün ayrıtı 1 birimdir."))
Y("MAT.7.4.6", "T59", ("musluk iki kat fazla su akıtacak kadar açılmıştır.", "musluk dakikada akan suyu 2 katına çıkaracak kadar açılmıştır."))
Y("MAT.7.4.6", "T61", g=G("prizma", 2.4, 1.6, 1, "2,4 m", "1,6 m", "1 m", renk=5))
Y("MAT.7.4.6", "T68", g=G("prizma", 10, 8, 2.5, "10 m", "8 m", "2,5 m", renk=1))
Y("MAT.7.4.6", "T95", g=G("prizma", 20, 15, 1, "20 m", "15 m", "0,1 m", renk=2), kok="Spor salonunun 20 m × 15 m'lik zeminine beton dökülecektir. Mühendis, temsilî çizimde yazan kalınlığın 2 cm artırılmasını istemiştir. Mikser bir seferde 5 m³ beton getirmektedir.\n\nBeton kaç metreküp, sefer sayısı kaç artar?")
Y("MAT.7.6.1", "O1", ("Görevlinin 6 sayısını nereden almış olabileceğini açıklayınız.", "Gecikmesi 6 dakikayı aşmayan seferlerin bütün seferlerin yüzde kaçı olduğunu bulunuz."), ("Yatay eksendeki 0, 2, 4, 6, 8, 10 sayılarına bakmış, kaç sefer olduğunu gösteren noktaları saymamıştır.", "5 + 7 + 4 + 2 = 18 sefer; 18/20 = 90/100 = %90"), ("\"Yanlış okumuş.\" deyip noktaların sayılmadığını belirtmeyen cevap 1 puan alır.", "18 seferi sayıp yüzdeye çevirmeyen cevap 1 puan alır."))
Y("MAT.7.6.2", "T25", ("Grafik asıldıktan sonra", "Bir okulda 7. sınıfların en sevdiği rengi gösteren grafik asıldıktan sonra"), g=G("sutun", ["Kırmızı", "Mavi", "Yeşil"], [15, 25, 20], "Öğrenci sayısı", "Renk", adim=5))
Y("MAT.7.6.2", "O22", ("Kantinci, bir sınıfın en sevdiği", "Kantinci, 7. sınıfların en sevdiği"), ("\"Sınıfın çoğu çilek", "\"Öğrencilerin çoğu çilek"), ("Sınıfın yarısından çoğunun", "Öğrencilerin yarısından çoğunun"))
