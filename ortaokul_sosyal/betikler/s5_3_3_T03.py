from s5_3_3_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V15", isaret=N4)
S.append(Q("Görselde Mezopotamya ve Anadolu medeniyetlerinin ortak mirasa yaptığı dört katkı numaralandırılmıştır: kil tablet, tekerlekli araba, ilk sikkeler ve kanun steli.\n\nNumaralı katkılardan hangisi Anadolu'daki Lidyalılara aittir?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip2a", "görselli + eşleştirme", "resim", f"gorseller/{T}_01.svg", "a",
           "Madenî parayı ilk kullanan medeniyet Lidyalılardır.", "3 numaradaki sikkeler, Lidyalıların ilk kez kullandığı madenî paralardır. Tablet ve tekerlek Sümerlerin, kanun steli Babillilerin katkısıdır. Cevap C.",
           {"A": "Yazı Sümerlerin katkısıdır.", "B": "Tekerlek Sümerlerin katkısıdır.", "D": "Kanun steli Babillilere aittir."}, cizim=cz("2×2", "Dört katkı (V15)")))

G[f"{T}_02"] = vv("V12", bant={0: "Van çevresi · Urartular"})
S.append(Q("Görselde Van çevresinde yaşayan Urartuların yaptığı yapılar canlandırılmıştır. Görselde karlı bir dağ, tarlalara uzanan bir su kanalı ve bir kale görülmektedir.\n\nGörseldeki ögelerden hangisi Urartuların tarımı geliştirmek için çalıştığına kanıt olarak gösterilebilir?",
           ["Taş kale duvarları", "Tarlalara uzanan su kanalı", "Karlı dağın zirvesi", "Gökyüzündeki açık hava"], "B", "orta", "Tip3k", "görselli + kanıt", "resim", f"gorseller/{T}_02.svg", "a",
           "Sulama kanalları tarıma verilen önemi gösterir.", "Dağdan gelen suyun kanalla tarlalara taşınması, Urartuların tarımı geliştirmek için çalıştığını gösterir. Cevap B.",
           {"A": "Kale savunmayla ilgilidir.", "C": "Dağ doğal bir unsurdur.", "D": "Hava durumu bir yapı değildir."}, cizim=cz("sahne", "Urartu kanalı (V12)")))

G[f"{T}_03"] = vv("V14", bant={i: str(i + 1) for i in range(6)})
S.append(Q("Görselde altı eser numaralandırılmıştır (eserler zaman sırasına göre dizilmemiştir): 1 zigurat, 2 kanun steli, 3 kil tablet arşivi, 4 aslanlı kapı, 5 kale, 6 sikke.\n\nBu eserlerden hangileri Anadolu medeniyetlerine aittir?",
           ["1, 2 ve 3", "2, 4 ve 6", "4, 5 ve 6", "1, 3 ve 5"], "C", "orta", "Tip4c", "görselli + sınıflama", "resim", f"gorseller/{T}_03.svg", "b",
           "Aslanlı Kapı Hititlerin, kaleler Urartuların, sikke Lidyalıların eseridir.", "Aslanlı kapı (4) Hititlere, kale (5) Urartulara, sikke (6) Lidyalılara aittir. Zigurat Sümerlerin, kanun steli Babillilerin, tablet arşivi Asurluların eseridir. Cevap C.",
           {"A": "Bunların hepsi Mezopotamya'ya aittir.", "B": "2 Mezopotamya'ya aittir.", "D": "1 ve 3 Mezopotamya'ya aittir."}, cizim=cz("zaman şeridi", "Altı eser (V14)")))

G[f"{T}_04"] = vv("V16", bant=V16K)
S.append(Q("Görselde öğretmen, müzedeki üç vitrini öğrencilere anlatmaktadır. Elif'in önündeki vitrinde kil tablet, Can'ın önündekinde sikke, Defne'nin önündekinde kanun steli vardır. Öğretmen, eserlerden ikisinin Mezopotamya'ya, birinin Anadolu'ya ait olduğunu söylemiştir.\n\nAnadolu'ya ait eser hangi öğrencinin önündeki vitrindedir?",
           ["Elif'in", "Can'ın", "Defne'nin", "Öğretmenin"], "B", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "a",
           "Sikke Lidyalıların, kil tablet ve kanun steli Mezopotamya medeniyetlerinin katkısıdır.", "Sikke Lidyalıların katkısıdır ve Anadolu'ya aittir. Kil tablet Sümerlerin, kanun steli Babillilerin katkısıdır. Cevap B.",
           {"A": "Kil tablet burada Mezopotamya eseridir.", "C": "Kanun steli Babillilere aittir.", "D": "Öğretmenin önünde vitrin yoktur."}, cizim=cz("sahne", "Müzede vitrinler (V16)")))

G[f"{T}_05"] = vv("V02")
S.append(Q("Görselde Sümerlerin kullandığı kil tablet ve kalem verilmiştir. Sümerler ürün kayıtlarını, kanunları ve hikâyelerini bu tabletlere yazmıştır.\n\nSümerlerin yazıyı bulmasının insanlık için en önemli sonucu aşağıdakilerden hangisidir?",
           ["Bilgilerin kaydedilip sonraki kuşaklara aktarılabilmesi", "Tekerleğin icat edilmesi", "Tarımın tamamen bırakılması", "İnsanların göçebe hayata dönmesi"], "A", "orta", "Tip3j", "görselli + sonuç", "resim", f"gorseller/{T}_05.svg", "a",
           "Yazı, bilginin kalıcı olmasını ve aktarılmasını sağlar.", "Yazıyla bilgiler kaydedilmiş, unutulmadan sonraki kuşaklara aktarılmıştır. Tarih çağları da yazıyla başlamıştır. Cevap A.",
           {"B": "Tekerlek ayrı bir buluştur.", "C": "Yazı tarım kayıtlarında da kullanılmıştır.", "D": "Yazı yerleşik toplumlarda gelişmiştir."}, cizim=cz("nesne", "Kil tablet (V02)")))

G[f"{T}_06"] = vv("V05", bant={0: "Lidyalıların ilk sikkeleri", 1: "Bugünkü madenî paralar"})
S.append(Q("Görselde Lidyalıların kullandığı ilk sikkeler ile bugünkü madenî paralar verilmiştir. Paradan önce insanlar ürünlerini başka ürünlerle değiştirerek alışveriş yapıyordu.\n\nParanın kullanılmaya başlanmasının ticarete en önemli etkisi aşağıdakilerden hangisidir?",
           ["Ticaretin tamamen durması", "Ürünlerin hiç satılamaması", "İnsanların yalnızca takas yapması", "Alışverişin kolaylaşıp hızlanması"], "D", "orta", "Tip3e", "görselli + etki", "resim", f"gorseller/{T}_06.svg", "a",
           "Para, değeri belli bir ödeme aracı olarak alışverişi kolaylaştırır.", "Takasta iki tarafın da birbirinin ürününe ihtiyacı olmalıdır. Para bu sorunu ortadan kaldırmış, alışverişi kolaylaştırıp hızlandırmıştır. Cevap D.",
           {"A": "Para ticareti geliştirmiştir.", "B": "Ürünler parayla daha kolay satılmıştır.", "C": "Para takasın yerini almıştır."}, cizim=cz("karşılaştırma", "İlk sikke ve bugünkü para (V05)")))

G[f"{T}_07"] = tablo_svg(["Medeniyet", "Kurulduğu bölge", "Katkısı"], [["Sümerler", "Mezopotamya", "Yazı, tekerlek"], ["Hititler", "Anadolu", "Kadeş Antlaşması"], ["Babilliler", "Mezopotamya", "Hammurabi Kanunları"], ["Frigler", "?", "Tarıma verilen önem"]], genis=[280, 340, 380])
S.append(Q("Tabloda bazı medeniyetler, kuruldukları bölgeler ve ortak mirasa katkıları verilmiştir. Friglerin başkenti Gordion'dur.\n\nTablodaki soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Anadolu", "Mezopotamya", "Mısır", "Yunanistan"], "A", "kolay", "Tip5b", "tablolu + tamamlama", "tablo", f"gorseller/{T}_07.svg", "b",
           "Frigler Orta Anadolu'da kurulmuştur.", "Friglerin başkenti Gordion bugünkü Ankara'nın Polatlı ilçesindedir; Frigler Anadolu medeniyetidir. Cevap A.",
           {"B": "Mezopotamya Dicle ile Fırat arasıdır.", "C": "Gordion Mısır'da değildir.", "D": "Gordion Yunanistan'da değildir."}, cizim=cz("tablo", "Medeniyet-bölge-katkı", "kod (svg)")))

S.append(Q("Lidyalılarla ilgili şu bilgiler verilmiştir:\n\nI. Başkentleri Sardes'tir.\nII. Madenî parayı ilk kullanan medeniyettir.\nIII. Ziguratlarıyla tanınırlar.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Lidyalıların başkenti Sardes'tir (Manisa); madenî parayı ilk onlar kullanmıştır.", "I ve II Lidyalılar için doğrudur. Zigurat ise Sümerlere aittir (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_09"] = sutun_grafik("Proje için seçilen medeniyet", ["Hititler", "Urartular", "Lidyalılar", "Sümerler"], [9, 6, 5, 8], eksen="Öğrenci sayısı", ymax=10, adim=1)
S.append(Q("Bir sınıftaki öğrenciler proje ödevi için birer medeniyet seçmiştir. Seçimler grafikte gösterilmiştir.\n\nGrafiğe göre Anadolu medeniyetlerini seçen toplam öğrenci sayısı kaçtır?",
           ["20", "14", "23", "28"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "b",
           "Hititler, Urartular ve Lidyalılar Anadolu'da; Sümerler Mezopotamya'da kurulmuştur.", "Anadolu medeniyetleri: Hititler 9, Urartular 6, Lidyalılar 5. 9 + 6 + 5 = 20. Cevap A.",
           {"B": "Lidyalılar eklenmemiştir.", "C": "Sümerler eklenip bir Anadolu medeniyeti çıkarılmıştır.", "D": "Bu, bütün öğrencilerin sayısıdır."}, cizim=cz("sütun grafiği", "9-6-5-8", "kod (svg)")))

S.append(Q("Friglerin kanunlarında, tarlayı süren bir öküzü öldürmenin cezası çok ağırdı. Frigler ayrıca toprağı sulamaya ve verimli kullanmaya özen göstermiştir.\n\nBu bilgilere dayanarak Friglerle ilgili ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Frigler hayvanları yalnızca süs ve eğlence amacıyla beslemiş olabilir.", "Frigler tarımla hiç uğraşmamış, yalnızca ticaret yapmış olabilir.", "Frigler tarıma ve tarımdaki hayvanlara büyük önem vermiş olabilir.", "Frigler öküzleri yalnızca savaşlarda ve yük taşımada kullanmış olabilir."], "C", "zor", "Tip3c", "uzun şıklı + bağlam", "metin", None, "a",
           "Kanunlar, bir toplumun neye önem verdiğini gösterir.", "Tarlayı süren öküzü öldürmenin ağır cezası ve toprağa özen, Friglerin tarıma ve tarımdaki hayvanlara çok önem verdiğini düşündürür. Cevap C.",
           {"A": "Öküz tarlayı sürmek için kullanılmıştır.", "B": "Bilgiler tarıma önem verildiğini gösterir.", "D": "Metinde savaştan söz edilmez."}))

S.append(Q("Ece: \"Mezopotamya'nın katkıları daha önemlidir; çünkü yazı orada bulunmuştur.\"\nKerem: \"Anadolu'nun katkıları daha önemlidir; çünkü para ve antlaşma bugün de kullanılmaktadır.\"\n\nİki öğrencinin konuşmasıyla ilgili yapılabilecek en doğru değerlendirme aşağıdakilerden hangisidir?",
           ["Yalnız Ece haklıdır; Anadolu'nun hiçbir katkısı yoktur.", "Yalnız Kerem haklıdır; Mezopotamya'nın hiçbir katkısı yoktur.", "İkisi de haksızdır; iki bölgenin de katkısı yoktur.", "İki bölgenin de ortak mirasa önemli katkıları vardır."], "D", "orta", "Tip3g", "bağlam + bakış açısı", "metin", None, "c",
           "Farklı medeniyetlerin katkıları birlikte insanlığın ortak mirasını oluşturur.", "Yazı Mezopotamya'nın, para ve antlaşma Anadolu'nun önemli katkılarıdır. İki bölgenin katkıları da bugünkü hayatımızı etkiler. Cevap D.",
           {"A": "Anadolu'nun para, antlaşma gibi katkıları vardır.", "B": "Mezopotamya'nın yazı, tekerlek gibi katkıları vardır.", "C": "İki bölgenin de katkıları vardır."}))

S.append(Q("Sümerler, Mezopotamya'nın güneyinde kurulmuş ve insanlığa birçok buluş kazandırmıştır.\n\nAşağıdakilerden hangisi Sümerlerin ortak mirasa katkılarından biri DEĞİLDİR?",
           ["Yazının bulunması", "Tekerleğin icadı", "Kadeş Antlaşması'nın imzalanması", "Ziguratların yapılması"], "C", "kolay", "Tip3a", "bilgi + olumsuz", "metin", None, "a",
           "Kadeş Antlaşması Hititlerle Mısırlılar arasında yapılmıştır.", "Yazı, tekerlek ve zigurat Sümerlerin katkılarıdır. Kadeş Antlaşması ise Hititlerin imzaladığı bir antlaşmadır. Cevap C.",
           {"A": "Yazıyı Sümerler bulmuştur.", "B": "Tekerleği Sümerler icat etmiştir.", "D": "Ziguratları Sümerler yapmıştır."}, kok_tipi="olumsuz"))

S.append(Q("Devletlerin savaşı sona erdirmek ve barışı korumak için yaptıkları yazılı anlaşmadır. Bilinen en eski örneklerinden biri Hititlerle Mısırlılar arasında yapılmıştır.\n\nTanımı verilen kavram aşağıdakilerden hangisidir?",
           ["Kanun", "Antlaşma", "Takvim", "Sikke"], "B", "kolay", "Tip4d", "tanım + kavram", "metin", None, "a",
           "Devletler arasındaki yazılı barış anlaşmalarına antlaşma denir.", "Savaşı bitirip barışı korumak için devletler arasında yapılan yazılı anlaşma antlaşmadır. Hititlerle Mısırlılar arasındaki Kadeş Antlaşması bunun bilinen en eski örneklerindendir. Cevap B.",
           {"A": "Kanun bir devletin kendi halkı için koyduğu kuraldır.", "C": "Takvim zamanı ölçmeye yarar.", "D": "Sikke madenî paradır."}))

G[f"{T}_14"] = kavram("Lidyalılar", [("Başkent", "Sardes"), ("Bölge", "Batı Anadolu"), ("Katkı", "Madenî para"), ("Yapı", "Zigurat")])
S.append(Q("Görselde Arda'nın Lidyalılarla ilgili hazırladığı bir şema verilmiştir. Arda, şemadaki dallardan birine yanlış bilgi yazmıştır.\n\nŞemadaki hangi daldaki bilgi yanlıştır?",
           ["Başkent", "Bölge", "Katkı", "Yapı"], "D", "orta", "Tip3d", "görselli + hata bulma", "şema", f"gorseller/{T}_14.svg", "a",
           "Zigurat Sümerlerin yapısıdır.", "Lidyalıların başkenti Sardes'tir, Batı Anadolu'da kurulmuşlardır ve madenî parayı ilk kullananlardır. Zigurat ise Sümerlerin yapısıdır. Cevap D.",
           {"A": "Başkent Sardes'tir.", "B": "Lidyalılar Batı Anadolu'dadır.", "C": "Madenî para Lidyalıların katkısıdır."}, cizim=cz("kavram haritası", "Lidyalılar", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
