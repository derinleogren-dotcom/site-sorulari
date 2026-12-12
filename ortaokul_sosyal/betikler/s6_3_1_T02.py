from s6_3_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V03", bant={0: ""})
S.append(Q("Görselde, öğrencilerin hazırladığı bir canlandırmada ilk Türk devletlerindeki kurultay toplantısı gösterilmektedir. Boy beylerini canlandıran kişiler otağın önünde oturarak devlet işlerini görüşmektedir.\n\nBu canlandırmaya bakarak ilk Türk devletleriyle ilgili aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Önemli kararlar birlikte görüşülerek alınırdı.", "Hükümdar kararları kimseye danışmadan alırdı.", "Toplantılar yalnızca taş binalarda yapılırdı.", "Devlet işleri yazılı bir anayasaya göre yürütülürdü."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_01.svg", "d",
           "Kurultay, ilk Türk devletlerinde danışma ve karar meclisidir.", "Beylerin bir araya gelip devlet işlerini görüşmesi, kararların danışılarak alındığını gösterir. Cevap A.",
           {"B": "Kurultayda kararlar danışılarak alınırdı.", "C": "Görselde toplantı otağın önünde yapılmaktadır.", "D": "İlk Türk devletlerinde yazısız hukuk (töre) vardı; yazılı anayasa yoktu."}, cizim=cz("sahne", "Kurultay canlandırması (V03)")))

G[f"{T}_02"] = vv("V06", isaret=N(2), bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde Uygurların yaşamındaki bir değişim \"önce\" ve \"sonra\" olarak gösterilmiştir.\n\nGörseldeki değişimle ilgili aşağıdakilerden hangisi doğrudur?",
           ["Göçebe yaşamdan tarım ve yazılı kültürün geliştiği yerleşik yaşama geçilmiştir.", "Yerleşik yaşamdan çadırlarda süren göçebe yaşama dönülmüştür.", "Tarım bırakılmış, yalnızca hayvancılık yapılmaya başlanmıştır.", "Yazılı kültür ortadan kalkmış, kitaplar kullanılmamıştır."], "A", "kolay", "Tip3e", "görselli + değişim", "resim", f"gorseller/{T}_02.svg", "d",
           "Uygurlar yerleşik hayata geçen ilk Türk devletidir.", "\"Önce\" panelinde çadır ve koyunlar, \"sonra\" panelinde kerpiç ev, buğday ve kitap vardır. Bu, göçebe yaşamdan yerleşik yaşama geçişi gösterir. Cevap A.",
           {"B": "Değişim çadırdan eve doğrudur.", "C": "\"Sonra\" panelinde buğday vardır; tarım başlamıştır.", "D": "\"Sonra\" panelinde kitap vardır."}, cizim=cz("önce/sonra", "Yerleşik hayat (V06)")))

G[f"{T}_03"] = vv("V07", bant={0: "Tahta kalıp", 1: "Kâğıda baskı", 2: "Kitap"})
S.append(Q("Görselde Uygurların kullandığı bir yöntemin aşamaları gösterilmiştir: Yazılar tahta bir kalıba ters olarak oyulur, kalıp mürekkeplenip kâğıda bastırılır ve basılan sayfalar kitap hâline getirilir.\n\nGörseldeki yöntemi tanımlamak için aşağıdaki kavramlardan hangisi en uygundur?",
           ["Matbaacılık", "Taşa yazı kazıma", "Elle kitap yazma", "Takvim hazırlama"], "A", "kolay", "Tip4d", "görselli + kavram", "şema", f"gorseller/{T}_03.svg", "c",
           "Uygurlar tahta kalıplarla baskı yaparak matbaayı kullanmıştır.", "Tahta kalıpla kâğıda baskı yapılıp kitap hazırlanması matbaacılıktır (tahta baskı). Cevap A.",
           {"B": "Taşa kazıma Kök Türk yazıtlarının yöntemidir; burada kalıpla kâğıda baskı yapılmaktadır.", "C": "Elle yazmada kalıp kullanılmaz.", "D": "Takvim zaman ölçmeyle ilgilidir."}, cizim=cz("akış", "Tahta baskı (V07)")))

G[f"{T}_04"] = vv("V09", isaret=N(3), bant={0: "", 1: "", 2: ""})
S.append(Q("Görseldeki tabloda Türkistan'da kurulan üç Türk devleti kuruluş sırasına göre numaralandırılmıştır (1 en eski, 3 en yeni). Dört katkı alanı simgelerle verilmiştir: yazı (yazıtlı taş), yönetim (otağ), tarım (buğday), sanat (halı). Bir öğrenci her devletin en belirgin katkısını ilgili hücreye işaretleyecektir.\n\nTarım sütununda en belirgin katkıyı yapan devlet hangi numarayla gösterilmiştir?",
           ["3", "1", "2", "Satırların hiçbiri"], "A", "orta", "Tip2a", "görselli + tablo okuma", "tablo", f"gorseller/{T}_04.svg", "c",
           "Uygurlar yerleşik hayata geçerek tarımla uğraşmıştır.", "Kuruluş sırasına göre 1 Asya Hun, 2 Kök Türk, 3 Uygur'dur. Uygurlar yerleşik hayata geçen ilk Türk devleti olarak tarımı geliştirmiştir. Cevap A.",
           {"B": "1 numara Asya Hunlarıdır; göçebe yaşamışlardır.", "C": "2 numara Kök Türklerdir; en belirgin katkıları yazıdır.", "D": "Uygurlar tarımla uğraşmıştır; 3. satır işaretlenmelidir."}, cizim=cz("tablo", "Devlet-katkı (V09)")))

G[f"{T}_05"] = vv("V12", bant={0: ""})
S.append(Q("Görselde ilk Türklerin yaşamından bir kesit gösterilmiştir.\n\nGörseli inceleyen bir öğrencinin yaptığı aşağıdaki yorumlardan hangisi doğrudur?",
           ["Kolayca kurulup sökülebilen çadırlar, yer değiştiren göçebe yaşama uygundur.", "Görseldeki konutlar taş ve tuğladan yapılmış kalıcı yapılardır.", "Görselde hiç evcil hayvan bulunmamaktadır.", "Görseldeki büyük süslü çadır, sıradan halkın evidir."], "A", "orta", "Tip4c", "görselli + yorum", "resim", f"gorseller/{T}_05.svg", "d",
           "Göçebe toplumlar taşınabilir konutlarda yaşar ve hayvancılıkla geçinir.", "Görseldeki otağ ve çadır taşınabilir konutlardır; bu, sürüleriyle yer değiştiren göçebe yaşama uygundur. Cevap A.",
           {"B": "Otağ ve çadır keçe ve kumaştan yapılır; taşınabilir.", "C": "Görselde koyunlar ve inek vardır.", "D": "Büyük süslü çadır otağdır; hükümdar çadırıdır."}, cizim=cz("sahne", "Bozkır yaşamı (V12)")))

G[f"{T}_06"] = tablo_svg(["No", "Devlet", "Katkı"], [["1", "Asya Hun", "Tahta baskıyla kitap basmıştır."], ["2", "Kök Türk", "Orhun Yazıtlarını dikmiştir."], ["3", "Uygur", "Orduyu onlu sisteme göre düzenlemiştir."]], genis=[80, 240, 680], ust="Can'ın tablosu")
S.append(Q("Can'ın hazırladığı tabloda bazı katkılar yanlış devletle eşleştirilmiştir.\n\nHangi iki satırdaki katkılar yer değiştirirse tablo doğru hâle gelir?",
           ["1 ve 3", "1 ve 2", "2 ve 3", "Yalnızca 2. satır silinmelidir"], "A", "orta", "Tip3d", "tablolu + düzeltme", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Onlu sistem Asya Hunlarına, tahta baskı Uygurlara aittir.", "Tahta baskı Uygurlara, onlu sistem Asya Hunlarına aittir. 1 ve 3. satırların katkıları yer değiştirirse tablo doğru olur. Cevap A.",
           {"B": "2. satır doğrudur; değiştirilirse yanlış olur.", "C": "2. satır doğrudur.", "D": "2. satır doğrudur; silinmesi hatayı düzeltmez."}, cizim=cz("tablo", "Yer değiştirme", "kod (svg)")))

S.append(Q("Kök Türk Devleti ile ilgili şu ifadeler verilmiştir:\n\nI. 552 yılında Bumin Kağan tarafından kurulmuştur.\nII. \"Türk\" adını devlet adı olarak kullanan ilk Türk devletidir.\nIII. Orhun Yazıtlarını diktirmiştir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "c",
           "Kök Türkler 552'de kurulmuş, Türk adını devlet adı olarak kullanmış ve Orhun Yazıtlarını dikmiştir.", "Üç ifade de Kök Türklerle ilgili doğru bilgilerdir. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Bir öğrenci ilk Türk devletlerinin katkıları hakkında kaynaklardan bilgi toplamaktadır.\n\nAşağıdakilerden hangisi bilgi toplarken yapılmaması gereken bir davranıştır?",
           ["Kaynağını belirtmeden bilgiyi ödeve aktarmak", "Birden fazla kaynağı karşılaştırmak", "Güvenilir kaynakları seçmek", "Topladığı bilgileri konulara göre düzenlemek"], "A", "kolay", "Tip3a", "olumsuz + süreç", "metin", None, "c",
           "Bilgi toplarken kaynak belirtilir, kaynaklar karşılaştırılır ve bilgiler düzenlenir.", "Kaynağın not edilmemesi, bilginin doğruluğunun sonradan kontrol edilmesini zorlaştırır. Cevap A.",
           {"B": "Kaynakları karşılaştırmak doğruluğu artırır.", "C": "Güvenilir kaynak seçmek doğru bir davranıştır.", "D": "Bilgileri düzenlemek doğru bir davranıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Can", "Orhun Yazıtları'nı Uygurlar dikmiştir. Bunu bir arkadaşımdan duydum.", dict(kiz=False, giysi=PAL[0], sac=0)), ("Zeynep", "Ders kitabında Orhun Yazıtları'nın Kök Türklere ait olduğu yazıyor. Bunu bir ansiklopediden de kontrol ettim.", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(Q("Görselde Can ve Zeynep'in Orhun Yazıtları hakkında söyledikleri verilmiştir.\n\nHangi öğrenci topladığı bilginin doğruluğunu değerlendirmiştir?",
           ["Zeynep", "Can", "İkisi de", "İkisi de değerlendirmemiştir"], "A", "orta", "Tip3k", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Bir bilginin doğruluğu, güvenilir kaynaklar karşılaştırılarak değerlendirilir.", "Zeynep bilgiyi ders kitabından almış ve ansiklopediyle karşılaştırmıştır. Can ise duyduğu bilgiyi kontrol etmemiştir; bilgisi de yanlıştır. Cevap A.",
           {"B": "Can bilgiyi bir arkadaşından duymuş, kontrol etmemiştir.", "C": "Can bilgisini kontrol etmemiştir.", "D": "Zeynep bilgiyi iki kaynaktan kontrol etmiştir."}, cizim=cz("konuşma balonları", "Bilgi kontrolü", "kod (svg)")))

S.append(Q("Uygurlar yerleşik hayata geçerek şehirler kurmuş, tarımla uğraşmış ve kütüphaneler oluşturmuştur.\n\nUygurlar yerleşik hayata geçmeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Kalıcı yapıların, kütüphanelerin ve tarım alanlarının daha az gelişmesi", "Türklerin hayvan beslemeyi tamamen bırakması", "Orhun Yazıtlarının hiç dikilmemesi", "Uygurların daha çok kitap basması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Yerleşik hayat kalıcı yapıların, tarımın ve yazılı kültürün gelişmesini kolaylaştırır.", "Şehirler, tarım alanları ve kütüphaneler yerleşik hayatla gelişmiştir. Uygurlar göçebe kalsaydı bunlar daha az gelişirdi. Cevap A.",
           {"B": "Göçebe yaşamda hayvancılık daha da önemlidir.", "C": "Orhun Yazıtları Kök Türklere aittir; Uygurların yaşam biçimine bağlı değildir.", "D": "Kütüphane ve matbaa yerleşik hayatla gelişmiştir; göçebe kalınsaydı daha çok kitap basılmazdı."}))

S.append(Q("Türklerin kullandığı 12 hayvanlı takvimin medeniyetimize katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Takvim yılları sırayla adlandırarak zamanı ölçmeyi sağlamış, uzun süre kullanılıp kültürel mirasımızın parçası olmuştur.", "Takvim ayları hayvan adlarıyla adlandırmış ve daha çok yılın on iki ayını sıralamak için kullanılmıştır.", "Takvim yalnızca Uygurlar tarafından kullanılmış, diğer Türk toplulukları arasında yayılmamıştır.", "Takvim tarım işlerinin zamanını belirlemek için hazırlanmış ve yalnızca ekim zamanını göstermiştir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "d",
           "12 hayvanlı takvimde her yıl bir hayvanın adıyla anılır.", "Takvimde yıllar 12 hayvanın adıyla sırayla anılır; böylece zaman ölçülür. Takvim uzun süre kullanılmış ve kültürümüzün parçası olmuştur. Cevap A.",
           {"B": "Takvimde aylar değil, yıllar hayvan adlarıyla anılır.", "C": "Takvimi Kök Türkler başta olmak üzere birçok Türk topluluğu kullanmıştır.", "D": "Takvim yılları adlandırır; yalnızca ekim zamanını göstermez."}))

S.append(Q("İlk Türk devletlerinde toplum düzenini sağlayan, yazılı olmayan ve gelenek ile göreneklere dayanan hukuk kurallarının bütününe ne ad verilir?",
           ["Töre", "Kurultay", "Balbal", "Otağ"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "c",
           "Töre, ilk Türk devletlerinde yazısız hukuk kurallarıdır.", "Gelenek ve göreneklere dayanan yazısız hukuk kurallarına töre denir. Cevap A.",
           {"B": "Kurultay devlet meclisidir.", "C": "Balbal mezarlara dikilen taşlardır.", "D": "Büyük süslü çadır otağdır; hükümdar çadırıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir müzenin Türk tarihi salonundaki eserler", ["Asya Hun", "Kök Türk", "Uygur"], [15, 25, 40], eksen="Eser sayısı", ymax=50, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir müzenin Türk tarihi salonunda sergilenen eserlerin devletlere göre sayısı verilmiştir.\n\nUygurlara ait eserlerin sayısı, Asya Hunlarına ait eserlerin sayısından kaç fazladır?",
           ["25", "10", "15", "40"], "A", "orta", "Tip5d", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki iki değer arasındaki fark çıkarma işlemiyle bulunur.", "Uygur 40, Asya Hun 15 eserdir. 40 − 15 = 25. Cevap A.",
           {"B": "Kök Türk ile Asya Hun arasındaki farktır.", "C": "Asya Hun eser sayısıdır.", "D": "Uygur eser sayısıdır."}, cizim=cz("sütun grafik", "Müze eserleri", "kod (svg)")))

G[f"{T}_14"] = kavram("Kök Türk Devleti", [("Kuruluş", "552"), ("Kurucu", "Bumin Kağan"), ("Eser", "Orhun Yazıtları"), ("Önemli katkı", "Tahta baskı")])
S.append(Q("Görseldeki kavram haritasında Kök Türk Devleti ile ilgili bilgiler verilmiştir.\n\nKavram haritasının hangi dalında yanlış bilgi vardır?",
           ["Önemli katkı", "Kuruluş", "Kurucu", "Eser"], "A", "orta", "Tip3h", "görselli + hata bulma", "şema", f"gorseller/{T}_14.svg", "ç",
           "Tahta baskı Uygurların katkısıdır.", "Tahta baskı (matbaa) Uygurlara aittir; Kök Türklerin katkısı olarak yazılması yanlıştır. Cevap A.",
           {"B": "Kök Türkler 552'de kurulmuştur.", "C": "Kurucusu Bumin Kağan'dır.", "D": "Orhun Yazıtları Kök Türklere aittir."}, cizim=cz("kavram haritası", "Kök Türk", "kod (svg)")))

anahtar_s(S, 3102, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
