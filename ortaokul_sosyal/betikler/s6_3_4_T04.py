from s6_3_4_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = etiketle(vv("V01", isaret={3: "4", 4: "5"}, bant={0: ""}), [(1344, 478, 60, 50, "1"), (446, 581, 60, 50, "2"), (1064, 383, 60, 50, "3")])
S.append(Q("Haritada XI-XIII. yüzyıllarda Anadolu'da önemli olayların yaşandığı bazı yerler numaralarla gösterilmiştir. Çapraz kılıçlı işaretler savaş yerlerini göstermektedir.\n\n1176'da Türkiye Selçuklu Sultanı II. Kılıç Arslan'ın Bizans ordusunu yendiği savaş, hangi numaralı yerde yapılmıştır?",
           ["2", "1", "3", "5"], "A", "orta", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Miryokefalon, Batı Anadolu'da, Denizli ile Afyonkarahisar arasındaki bölgededir.", "Miryokefalon Savaşı Batı Anadolu'da yapılmıştır; haritada batıdaki 2 numaralı kılıç işaretiyle gösterilmiştir. Cevap A.",
           {"B": "1 numara doğudaki Malazgirt'tir.", "C": "3 numara Sivas yakınlarındaki Kösedağ'dır.", "D": "5 numara Konya'dır; savaş yeri değildir."}, cizim=cz("harita", "Olay yerleri (V01)")))

G[f"{T}_02"] = etiketle(vv("V04", bant={0: "I. Haçlı Seferi'nin yolu"}), [(700, 395, 190, 50, "İstanbul"), (790, 515, 190, 50, "Konya"), (870, 740, 190, 50, "Kudüs")])
S.append(Q("Haritada I. Haçlı Seferi'nin yolu gösterilmiştir. Haçlılar bu sefer sırasında Türkiye Selçuklularının başkenti İznik'i almış, Orta Anadolu'dan geçerken Türklerle savaşmıştır. Ancak Türkler Orta ve Doğu Anadolu'da tutunmayı başarmıştır.\n\nBu bilgilere göre Haçlı Seferleri'nin Anadolu'nun Türkleşmesine etkisiyle ilgili hangisi söylenebilir?",
           ["Türkleşmenin batıya doğru ilerlemesini bir süre yavaşlatmış, ancak durduramamıştır.", "Türklerin Anadolu'dan tamamen çıkmasına yol açmıştır.", "Anadolu'yu Haçlıların kalıcı yurdu hâline getirmiştir.", "Anadolu'nun Türkleşmesini hiçbir şekilde etkilememiştir."], "A", "orta", "Tip3b", "görselli + yorum", "harita", f"gorseller/{T}_02.svg", "c",
           "Haçlı Seferleri Türkleri batıda geriletmiş ama Anadolu'dan çıkaramamıştır.", "Başkentin kaybedilmesi Türkleri batıda geriletmiş, ancak Türkler Orta ve Doğu Anadolu'da tutunarak Türkleşmeyi sürdürmüştür. Cevap A.",
           {"B": "Türkler Anadolu'da tutunmuştur.", "C": "Haçlılar Anadolu'dan geçip Kudüs'e gitmiştir.", "D": "Başkentin kaybedilmesi Türkleşmeyi etkilemiştir."}, cizim=cz("harita", "Haçlı yolu (V04)")))

G[f"{T}_03"] = vv("V08", isaret=N(8), bant={0: "Siyasi faaliyet", 1: "Askerî mücadele"})
S.append(Q("Görselde numaralı kartlar verilmiştir: 1 çapraz kılıç, 2 antlaşma belgesi, 3 kale, 4 sikke, 5 ordugâh çadırları, 6 elçinin getirdiği mektup, 7 hükümdar çadırı, 8 kervansaray.\n\n\"Siyasi faaliyet\" kutusuna konulması gereken kartlar aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["2 ve 6", "1 ve 5", "1 ve 2", "5 ve 6"], "A", "orta", "Tip2d", "görselli + sınıflama", "kart", f"gorseller/{T}_03.svg", "b",
           "Antlaşma yapmak ve elçi göndermek siyasi faaliyettir.", "Antlaşma belgesi ve elçinin getirdiği mektup devletler arasındaki siyasi ilişkileri gösterir. Cevap A.",
           {"B": "Kılıç ve ordugâh askerî mücadeledir.", "C": "Kılıç askerî mücadeledir.", "D": "Ordugâh askerî mücadeledir."}, cizim=cz("kartlar", "Sınıflama (V08)")))

G[f"{T}_04"] = v12(["Olay", "Tarih", "Sonuç"], {(0, 0): "Malazgirt Savaşı", (0, 1): "1071", (0, 2): "Anadolu'nun kapıları açıldı", (1, 0): "Türkiye Selçuklu Devleti'nin kurulması", (1, 1): "1075", (1, 2): "İznik başkent oldu", (2, 0): "Miryokefalon Savaşı", (2, 1): "1176", (2, 2): "Bizans'ın umudu kalmadı", (3, 0): "Kösedağ Savaşı", (3, 1): "1243", (3, 2): "Moğollar Anadolu'dan çıkarıldı"}, fs=40)
S.append(Q("Bir öğrenci, XI-XIII. yüzyıllarda Anadolu'da yaşanan bazı olayları satırlar hâlinde tabloya yazmıştır. Satırlardan birinde sonuç yanlış yazılmıştır.\n\nÖğrenci kaçıncı satırda hata yapmıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_04.svg", "a",
           "Kösedağ'da Moğollar kazanmıştır.", "Kösedağ Savaşı'nı Moğollar kazanmış, Türkiye Selçukluları Moğol egemenliğine girmiştir. 4. satırdaki sonuç yanlıştır. Cevap A.",
           {"B": "Malazgirt'ten sonra Anadolu'nun kapıları açılmıştır.", "C": "Türkiye Selçuklularının ilk başkenti İznik'tir.", "D": "Miryokefalon'dan sonra Bizans Anadolu'yu geri alma umudunu kaybetmiştir."}, cizim=cz("tablo", "Olaylar (V12)")))

G[f"{T}_05"] = kavram("Anadolu'nun Türkleşmesi", [("Askerî", "Savaşlar ve fetihler"), ("Göç", "Türkmenlerin gelmesi"), ("Siyasi", "?"), ("Dinî-kültürel", "Cami ve medreseler")])
S.append(Q("Zihin haritasında Anadolu'nun Türkleşmesini sağlayan etkenler alanlarına göre gruplandırılmıştır. \"Siyasi\" dalının altı soru işaretiyle boş bırakılmıştır.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Türk beyliklerinin ve devletlerinin kurulması", "Kervansarayların yapılması", "Türkmenlerin yaylak ve kışlaklara yerleşmesi", "Medreselerde eğitim verilmesi"], "A", "orta", "Tip3e", "şemalı + tamamlama", "şema", f"gorseller/{T}_05.svg", "b",
           "Devlet ve beylik kurmak siyasi faaliyettir.", "Anadolu'da Türk beyliklerinin ve Türkiye Selçuklu Devleti'nin kurulması siyasi bir gelişmedir. Cevap A.",
           {"B": "Kervansaraylar ekonomiyle ilgilidir.", "C": "Bu, göç ve yerleşmeyle ilgilidir.", "D": "Medreseler eğitim ve kültürle ilgilidir."}, cizim=cz("zihin haritası", "Türkleşmenin etkenleri", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Sugdak Seferi", "Sultan I. Alaaddin Keykubat döneminde Sinop'tan gemilerle Karadeniz'in kuzeyine, Kırım'daki Sugdak'a sefer düzenlendi. Sugdak, Karadeniz'in kuzeyindeki önemli bir ticaret merkeziydi.", {})], sutun=1, baslik="Bilgi kartı")
S.append(Q("Kartta Türkiye Selçuklularının bir seferi anlatılmıştır.\n\nBu sefer Türkiye Selçuklularının aşağıdaki amaçlarından hangisini en iyi gösterir?",
           ["Ticaret yollarını denizaşırı bölgelere kadar genişletmek", "Haçlıları Anadolu'dan çıkarmak", "Moğolların ilerleyişini durdurmak", "Başkenti Kırım'a taşımak"], "A", "orta", "Tip3g", "görselli + kaynak", "kart", f"gorseller/{T}_06.svg", "a",
           "Türkiye Selçukluları ticarete büyük önem vermiştir.", "Seferin hedefi Karadeniz'in kuzeyindeki bir ticaret merkezidir. Bu, ticaret yollarını denizaşırı bölgelere genişletme amacını gösterir. Cevap A.",
           {"B": "Sugdak Kırım'dadır; Haçlılarla ilgili değildir.", "C": "Kartta Moğollardan söz edilmez.", "D": "Başkent Konya'dır; kartta böyle bir bilgi yoktur."}, cizim=cz("bilgi kartı", "Sugdak Seferi", "kod (svg)")))

S.append(Q("Malazgirt Savaşı ile ilgili şu ifadeler verilmiştir:\n\nI. Sultan Alparslan komutasında kazanılmıştır.\nII. Bizans'ın yardımıyla kazanılmıştır.\nIII. Türkmenlerin Anadolu'ya göçünü hızlandırmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Malazgirt Savaşı 1071'de Büyük Selçuklular ile Bizans arasında yapılmıştır.", "Savaşı Alparslan kazanmış (I), Türkmen göçleri hızlanmıştır (III). Savaş Bizans'a karşı yapılmıştır; II yanlıştır. Cevap C.",
           {"A": "III de doğrudur.", "B": "II yanlıştır.", "D": "II yanlıştır."}))

S.append(Q("Malazgirt Savaşı'ndan sonra Türkmen obaları gruplar hâlinde Anadolu'ya göç etmiştir.\n\nAşağıdakilerden hangisi bu göçlerin sonuçlarından biri değildir?",
           ["Haçlı Seferleri'nin başlaması", "Anadolu'da Türk nüfusunun artması", "Anadolu'da yeni köy ve kasabaların kurulması", "Türk kültürünün Anadolu'ya yayılması"], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "c",
           "Göçler bir bölgenin nüfusunu ve kültürünü değiştirir.", "Haçlı Seferleri Avrupalıların Kudüs'ü alma isteğiyle başlamıştır; Türkmen göçlerinin sonucu değildir. Cevap A.",
           {"B": "Göçlerle Türk nüfusu artmıştır.", "C": "Türkmenler yeni yerleşim yerleri kurmuştur.", "D": "Türkmenler kültürlerini Anadolu'ya taşımıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emir", "Danişmentliler, Anadolu'nun güneydoğusunda, Mardin çevresinde kurulmuştu.", dict(kiz=False, giysi=PAL[2], sac=2))])
S.append(Q("Görselde Emir'in söyledikleri verilmiştir. Emir'in bilgisi yanlıştır.\n\nEmir'in bilgisini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Danişmentliler Orta Anadolu'da, Sivas, Tokat ve Kayseri çevresinde kurulmuştur.", "Danişmentliler İzmir'de kurulmuş ve donanma oluşturmuştur.", "Danişmentliler Malazgirt'ten önce Anadolu'dan çekilmiştir.", "Danişmentliler Erzurum çevresinde kurulan tek beyliktir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Danişmentliler Orta Anadolu'da kurulmuştur.", "Danişmentlilerin merkezleri Sivas, Tokat, Niksar ve Kayseri'dir. Mardin çevresinde Artuklular kurulmuştur. Cevap A.",
           {"B": "İzmir'de Çaka Beyliği kurulmuştur.", "C": "Danişmentliler Malazgirt'ten sonra kurulmuştur.", "D": "Erzurum çevresinde Saltuklular kurulmuştur."}, cizim=cz("konuşma balonu", "Emir'in yanılgısı", "kod (svg)")))

S.append(Q("Çaka Bey, İzmir'de kurduğu beylikte gemiler yaptırarak bir donanma oluşturmuş ve Ege'deki bazı adaları almıştır.\n\nÇaka Bey donanma kurmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Türklerin Ege'de denizden mücadele etmesi gecikirdi.", "Türkler Anadolu'ya hiç gelemezdi.", "Malazgirt Savaşı kaybedilirdi.", "İzmir'de hiç yerleşim olmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Donanma denizde mücadeleyi mümkün kılar.", "Metne göre adalar donanma sayesinde alınmıştır. Donanma kurulmasaydı Türklerin Ege'de denizden mücadele etmesi gecikirdi. Cevap A.",
           {"B": "Türkler karadan Anadolu'ya gelmiştir.", "C": "Malazgirt 1071'de, karada yapılmıştır.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("Malazgirt'ten sonra Anadolu'ya gelen Türkmenler, yerleştikleri bazı yerlere eski yurtlarındaki yer adlarını vermiştir. Örneğin Erzurum'daki Horasan ilçesi adını Türkmenlerin geldiği Horasan bölgesinden alır.\n\nBu durumla ilgili en uygun yorum aşağıdakilerden hangisidir?",
           ["Türkmenler Anadolu'yu yeni yurt olarak benimsemiş ve eski yurtlarının kültürünü buraya taşımıştır.", "Türkmenler Anadolu'da kısa bir süre kalmış, kısa süre sonra eski yurtları olan Horasan'a geri dönmüştür.", "Türkmenler Anadolu'ya geldikten sonra eski yurtlarıyla ilgili bütün bağlarını tamamen koparmıştır.", "Bu yer adları Türkmenler gelmeden önce de Bizans döneminde aynı biçimde kullanılmaktaydı."], "A", "zor", "Tip3f", "uzun şıklı + yorum", "metin", None, "c",
           "Yer adları bir bölgeye kimlerin yerleştiğini gösterir.", "Türkmenlerin yeni yerleşim yerlerine eski yurtlarının adlarını vermesi, Anadolu'yu yurt edindiklerini ve kültürlerini buraya taşıdıklarını gösterir. Cevap A.",
           {"B": "Türkmenler Anadolu'ya kalıcı olarak yerleşmiştir.", "C": "Eski yurtların adlarını vermek bağların sürdüğünü gösterir.", "D": "Bu adlar Türkmenlerle birlikte gelmiştir."}))

S.append(Q("Türk devletlerinde hükümdarın oğulları olan şehzadeleri yetiştirmekle ve onlara yönetim konusunda yol göstermekle görevlendirilen devlet adamına ne ad verilir?",
           ["Atabey", "Uç beyi", "Kadı", "Subaşı"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Atabeyler şehzadelerin yetiştirilmesinden sorumludur.", "Şehzadeleri yetiştiren devlet adamına atabey denir. Cevap A.",
           {"B": "Uç beyi sınır bölgelerindeki beydir.", "C": "Kadı yargılama yapan görevlidir.", "D": "Subaşı şehirde güvenliği sağlayan askerî görevlidir."}))

G[f"{T}_13"] = sutun_grafik("Müzenin Selçuklu salonundaki eserler", ["Sikke", "Çini", "Kitap", "Silah"], [18, 12, 6, 9], eksen="Eser sayısı", ymax=20, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir müzenin Selçuklu salonunda sergilenen eserlerin türlerine göre sayıları gösterilmiştir.\n\nSalondaki sikke sayısı, kitap sayısının kaç katıdır?",
           ["3", "2", "12", "24"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "İki değer bölme işlemiyle karşılaştırılır.", "Sikke 18, kitap 6; 18 ÷ 6 = 3. Cevap A.",
           {"B": "Sikke ile silah sayısının oranıdır.", "C": "İki değerin farkıdır.", "D": "İki değerin toplamıdır."}, cizim=cz("sütun grafik", "Müze", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Haçlıların İznik'i alması (1097)"), ("2", "Başkentin Konya'ya taşınması"), ("3", "?"), ("4", "Konya'nın önemli bir kültür merkezi olması")], yon='yatay')
S.append(Q("Görseldeki akışta Konya'nın Türkiye Selçuklularının başkenti olmasından sonraki süreç gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Konya'da cami, medrese ve saray yapılması", "Malazgirt Savaşı'nın yapılması", "Haçlıların Kudüs'ten çekilmesi", "Moğolların Konya'yı başkent yapması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Başkent olan şehirlerde imar faaliyetleri artar.", "Konya başkent olunca burada cami, medrese ve saray gibi yapılar yapılmış, şehir önemli bir kültür merkezi olmuştur. Cevap A.",
           {"B": "Malazgirt 1071'de yapılmıştır.", "C": "Bu, Konya'nın gelişmesini açıklamaz.", "D": "Moğollar Konya'yı başkent yapmamıştır."}, cizim=cz("akış", "Konya", "kod (svg)")))

anahtar_s(S, 3404, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
