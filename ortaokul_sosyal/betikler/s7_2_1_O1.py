from s7_2_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = v01()
S.append(OQ("Haritada İstanbul'dan dünyanın farklı şehirlerine uzanan ulaşım bağlantıları gösterilmiştir. Çizgiler yalnızca bağlantıyı gösterir, gerçek güzergâhı yansıtmaz.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "İstanbul'a hava yoluyla bağlanan şehirlerin numaralarını yazınız.", "1, 2, 3 ve 7 (her biri 1 puan; yanlış numara eklenirse 1 puan düşülür, en az 0).", 4, "a"),
             ("b", "Haritadaki gibi ulaşım bağlantılarının artmasının insan hayatına İKİ etkisini yazınız.", "Her uygun etki 3 puan: uzak yerlere kısa sürede ulaşılması, ticaretin ve ürün çeşidinin artması, turizmin gelişmesi, farklı kültürlerle tanışma, salgınların daha hızlı yayılabilmesi.", 6, "a"),
             ("c", "Haritaya bakan bir öğrenci \"Dünya küçüldü.\" demiştir. Bu sözü anlamını değiştirmeden kendi cümlenizle yazınız.", "Uygun ifade (4): Ulaşım hızlandığı için uzak yerler arasındaki yolculuk süresi kısaldı ve dünyanın farklı yerleri birbirine daha yakın hissettiriyor. İletişimin hızlanmasıyla uzaktaki insanların birbirine yakınlaştığını anlatan ifade de kabul edilir. Anlamı doğru ama eksik ifade (ör. yalnızca 'Ulaşım hızlandı.') 2 puan alır. Dünyanın gerçekten küçüldüğünü yazan öğrenci puan almaz.", 4, "c")],
            "orta", "K15", f"gorseller/{T}_01.svg", "harita", "Ulaşım ağları dünyanın farklı yerlerini birbirine bağlar.", "", cizim=cz("harita", "Ulaşım ağları (V01)")))

G[f"{T}_02"] = v02()
S.append(OQ("Görselde bir akıllı telefonun parçalarının dünyanın farklı yerlerinde üretilip tek bir telefonda birleştirildiği gösterilmiştir. 1 numaralı nokta, parçaların birleştirildiği yeri göstermektedir. Bir öğrenci şöyle demiştir:\n\nAyşe: \"Telefonun parçalarının farklı ülkelerde üretilmesi ülkeleri birbirine bağımlı hâle getirir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ayşe'nin düşüncesini görselden yararlanarak destekleyiniz.", "Telefonun yapılabilmesi için farklı ülkelerde üretilen parçaların bir araya gelmesi gerekir; bir ülke diğerinin ürettiği parçaya ihtiyaç duyar (4).", 4, "a"),
             ("b", "Parçaları üreten ülkelerden birindeki fabrikalar bir süre kapanırsa ne olabileceğini İKİ sonuçla açıklayınız.", "Her uygun sonuç 3 puan: telefon üretimi gecikir; telefon fiyatları artabilir; başka ülkelerdeki satışlar ve çalışanlar etkilenir; şirketler parçayı başka ülkeden almaya çalışır.", 6, "a")],
            "orta", "K13", f"gorseller/{T}_02.svg", "harita", "Küresel üretim zincirleri ülkeleri birbirine bağlar.", "", cizim=cz("harita + ürün", "Üretim zinciri (V02)")))

G[f"{T}_03"] = vv("V06")
S.append(OQ("Görselde yük dolu bir konteyner gemisi ve kıyıda bekleyen bir kamyon gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Konteyner gemileriyle yapılan deniz taşımacılığının yaygınlaşmasının ÜÇ etkisini yazınız. Etkilerden en az biri olumsuz olmalıdır.", "Her uygun etki 3 puan. Olumlu: ülkeler arası ticaretin artması, ürün çeşidinin artması, ürünlerin daha ucuza taşınması, limanlarda iş imkânlarının artması. Olumsuz: deniz kirliliği, yakıt kullanımıyla hava kirliliği, yerel üreticilerin rekabette zorlanması. Olumsuz etki yazılmazsa 3 puan düşülür.", 9, "a"),
             ("b", "Yazdığınız etkileri tek bir cümlede, abartmadan özetleyiniz.", "Uygun özet (3): Deniz taşımacılığı ticareti ve ürün çeşidini artırmış ama çevreye zarar verebilecek sonuçlar da doğurmuştur. \"Tamamen, hiç, bütün\" gibi abartılı genellemeler içeren özet 1 puan alır. 3b, öğrencinin 3a'da yazdığı etkilerle tutarlılığına göre puanlanır; yalnızca bir yönü veren özet 2 puan alır.", 3, "c")],
            "orta", "K7", f"gorseller/{T}_03.svg", "resim", "Küresel ticaretin olumlu ve olumsuz sonuçları vardır.", "", cizim=cz("sahne", "Konteyner gemisi (V06)")))

G[f"{T}_04"] = v12()
S.append(OQ("Kartlarda küreselleşmeyle ilgili simgeler numaralandırılmıştır. 5 numaralı kart için olumlu ve olumsuz birer etki model olarak verilmiştir.\n\nModel: 5 (e-kitap) · Olumlu etki: Farklı ülkelerde yazılmış kitaplara kolayca ulaşılabilir. · Olumsuz etki: Uzun süre ekrandan okumak göz sağlığını olumsuz etkileyebilir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de modele uygun olarak 2 ve 4 numaralı kartlar için birer olumlu ve birer olumsuz etki yazınız. Olumlu etkileri yeşil kutuya, olumsuz etkileri kırmızı kutuya kart numarasıyla birlikte yazınız.", "2 (telefon): olumlu bilgiye ve insanlara hızlı ulaşma (2), olumsuz ekran bağımlılığı, yüz yüze iletişimin azalması, yanlış bilginin hızla yayılması (2). 4 (abur cubur): olumlu farklı ülkelerin ürünlerini tanıma, ürün çeşidinin artması, ürünlere her yerde ulaşılabilmesi (2), olumsuz sağlıksız beslenme, obezite (2).", 8, "a"),
             ("b", "Kartlardan yola çıkarak küreselleşmenin günlük hayata etkisini tek bir cümlede nesnel biçimde ifade ediniz.", "Uygun cümle (6): Küreselleşme günlük hayatı kolaylaştıran imkânlar sunarken bazı olumsuz sonuçlara da yol açabilmektedir. Yalnızca olumlu ya da yalnızca olumsuz yön yazılırsa 3 puan; kişisel duygu (\"çok kötü\", \"harika\") içerirse 2 puan düşülür.", 6, "c")],
            "zor", "K18", f"gorseller/{T}_04.svg", "kart", "Değişim olumlu ve olumsuz yönleriyle birlikte değerlendirilir.", "", cizim=cz("sınıflama", "Simgeler (V12)")))

S.append(OQ("Bir öğrenci küreselleşmeyle ilgili şunu yazmıştır:\n\nAli: \"Küreselleşme sayesinde artık bütün ülkelerin kültürü tamamen aynı oldu.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ali'nin düşüncesindeki hatayı açıklayınız.", "Küreselleşme kültürler arasındaki etkileşimi artırmıştır, ama kültürler tamamen aynılaşmamıştır; toplumlar kendi dil, gelenek ve yemeklerini de sürdürmektedir (4).", 4, "c"),
             ("b", "Düşüncenizi İKİ örnekle destekleyiniz.", "Her uygun örnek 3 puan: dünyada yaygın yiyecekler tüketilse de ekmek, çay gibi geleneksel öğeler sürmektedir; bayramlar ve geleneksel törenler kutlanmaktadır; her ülke kendi dilini konuşmaktadır; yerel el sanatları ve festivaller yaşatılmaktadır.", 6, "a")],
            "orta", "K2", None, "metin", "Kültürel etkileşim kültürlerin tamamen aynılaşması demek değildir.", ""))

G[f"{T}_06"] = sutun_grafik("Bir şirketin ürünlerini sattığı ülke sayısı", ["2018", "2020", "2022", "2024"], [5, 9, 14, 20], eksen="Ülke sayısı", ymax=25, adim=5, deger_yaz=True)
S.append(OQ("Grafikte bir şirketin ürünlerini sattığı ülke sayısı yıllara göre gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ülke sayısının en çok arttığı dönemi ve artış miktarını yazınız.", "2022-2024 (2): 6 ülke (2). '2022'den 2024'e' yazımı da kabul edilir.", 4, "a"),
             ("b", "Şirketin en az 10 ülkeye satış yaptığı yılları yazınız.", "2022 ve 2024 (her biri 2 puan; yanlış yıl eklenirse 1 puan düşülür).", 4, "b"),
             ("c", "Grafikteki değişimi, grafiği görmeyen birine anlamını değiştirmeden anlatan bir cümle yazınız.", "Uygun cümle (4): Şirketin ürünlerini sattığı ülke sayısı 2018'de 5 iken her dönem artarak 2024'te 20'ye çıkmıştır. Sayı ya da yön hatası varsa 2 puan.", 4, "c")],
            "orta", "K10", f"gorseller/{T}_06.svg", "grafik", "Grafikteki değişim sözel olarak doğru aktarılabilir.", "", cizim=cz("sütun grafik", "Şirketin pazarları", "kod (svg)")))

G[f"{T}_07"] = tablo_svg(["Alan", "Değişim", "Olumlu / Olumsuz"], [["", "", ""], ["", "", ""], ["", "", ""]], genis=[200, 480, 200], ust="Değişimler tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Görüntülü konuşma uygulamaları sayesinde farklı ülkelerde yaşayan aileler birbirini her gün görebilmektedir. Büyük şirketlerin mağazaları pek çok şehirde açılmış, bazı küçük yerel dükkânlar bu rekabet karşısında zorlanmıştır. Türk dizileri birçok ülkede izlenerek Türk kültürünün tanınmasına katkı sağlamaktadır.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki üç değişimi, ilgili oldukları alanı ve olumlu mu olumsuz mu olduklarını tabloya yazınız. Alan sütununa ekonomi, iletişim, kültür, çevre alanlarından birini yazınız.", "İletişim · ailelerin görüntülü konuşabilmesi · olumlu. Ekonomi · büyük mağazalar karşısında yerel dükkânların zorlanması · olumsuz. Kültür · Türk dizilerinin yurt dışında izlenmesi · olumlu. Her satır 4 puan: alan 1, değişim 2, olumlu/olumsuz 1. İletişim yerine 'teknoloji', ekonomi yerine 'ticaret' kabul edilir. 2. satırda değişim 'büyük mağazaların açılması' olarak yazılır ve olumlu yön gerekçelendirilirse (ürün çeşidi artar vb.) ya da 'hem olumlu hem olumsuz' denirse tam puan verilir.", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_07.svg", "tablo", "Metindeki bilgiler bağlamı korunarak tabloya dönüştürülür.", "", cizim=cz("tablo", "Değişimler", "kod (svg)")))

G[f"{T}_08"] = tablo_svg(["Kod", "Alan"], [["E", "Ekonomi"], ["İ", "İletişim"], ["K", "Kültür"], ["Ç", "Çevre"]], genis=[120, 400], ust="Kodlama kuralı")
S.append(OQ("Tabloda küreselleşmenin etkilediği alanlar için kodlar verilmiştir.\n\nÖrnekler: 1) Bir ülkenin ürünlerini başka ülkelere satması 2) Uzaktaki arkadaşa anında mesaj gönderilmesi 3) Farklı ülkelerin müziklerinin dinlenmesi 4) Okyanuslarda plastik atıkların birikmesi 5) Bir şirketin farklı ülkelerde fabrika açması 6) Haberlerin sosyal medyada hızla yayılması 7) Yabancı bir bayramın bazı ülkelerde kutlanmaya başlanması 8) Sera gazlarının artmasıyla iklimin değişmesi\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Her örneğin numarasının yanına kurala uygun kodu yazınız.", "1 E, 2 İ, 3 K, 4 Ç, 5 E, 6 İ, 7 K, 8 Ç (her doğru kod 2 puan).", 16, "b")],
            "orta", "K9", f"gorseller/{T}_08.svg", "tablo", "Küreselleşmenin etkileri alanlara göre sınıflandırılabilir.", "", cizim=cz("tablo", "Kodlama kuralı", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
