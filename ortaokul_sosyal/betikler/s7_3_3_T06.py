from s7_3_3_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = v05()
S.append(Q("Görselde Osmanlı mehter takımında kullanılan bazı çalgılar gösterilmiştir.\n\nDavul ile kös karşılaştırıldığında aşağıdakilerden hangisi ikisinin ortak özelliğidir?",
           ["İkisi de deriye vurularak çalınan çalgılardır.", "İkisi de içine üflenerek çalınan çalgılardır.", "İkisi de tellerine dokunularak çalınan çalgılardır.", "İkisi de iki metal tabağın çarpıştırılmasıyla çalınır."], "A", "orta", "Tip3e", "görselli + karşılaştırma", "resim", f"gorseller/{T}_01.svg", "a",
           "Çalgılar çalınış biçimlerine göre karşılaştırılabilir.", "Davul ve kösün yüzeyine deri gerilmiştir; ikisi de tokmak ya da çubukla deriye vurularak çalınır. Cevap A.",
           {"B": "Üflenerek çalınan çalgı zurnadır.", "C": "Mehterdeki bu çalgıların teli yoktur.", "D": "Metal tabakların çarpıştırılmasıyla çalınan çalgı zildir."}, cizim=cz("resim", "Mehter çalgıları (V05)")))

G[f"{T}_02"] = v07()
S.append(Q("Görselde Elif ve Can'ın sınıflarında açtıkları sergi gösterilmiştir. Sergide 1 numaralı cami maketi, 2 numaralı çini tabak ve 3 numaralı ebru bulunmaktadır.\n\nSergideki 1 ve 2 numaralı eserler arasında aşağıdakilerden hangi ilişki kurulabilir?",
           ["Çini, Osmanlı camilerinin duvarlarını süslemek için de kullanılmıştır.", "Çini tabaklar, camilerin kubbesini taşımak için kullanılmıştır.", "Camiler yalnızca ebruyla süslenmiş, çini hiç kullanılmamıştır.", "Çini ile cami mimarisi arasında hiçbir bağlantı yoktur."], "A", "orta", "Tip2c", "görselli + ilişki", "resim", f"gorseller/{T}_02.svg", "a",
           "Osmanlı mimarisi ve süsleme sanatları birbirini tamamlar.", "Osmanlı camilerinin iç duvarları çok sayıda çiniyle süslenmiştir. Cami maketi ile çini tabak arasında bu ilişki kurulabilir. Cevap A.",
           {"B": "Kubbeyi duvarlar ve ayaklar taşır; çini süsleme amaçlıdır.", "C": "Camilerde çini yaygın olarak kullanılmıştır.", "D": "Çini, cami süslemesinde önemli yer tutar."}, cizim=cz("sahne", "Sınıf sergisi (V07)")))

G[f"{T}_03"] = v10(("Mutfak", "Müzik", "Süsleme sanatları", "Mimari"))
S.append(Q("Görselde bir öğrencinin Osmanlı kültür unsurlarını alanlarla eşleştirdiği çalışma verilmiştir. Soldaki simgeler yukarıdan aşağıya cami, davul ve zurna, süslü levha çerçevesi ve şeker kâsesidir. Sağdaki kutulara öğrencinin yazdığı alanlar yer almaktadır.\n\nBu eşleştirmeyle ilgili aşağıdaki değerlendirmelerden hangisi doğrudur?",
           ["1. ve 4. kutulardaki alanlar yer değiştirirse eşleştirme doğru olur.", "Eşleştirmelerin hepsi doğrudur, hiçbir değişiklik gerekmez.", "Yalnızca 2. kutudaki alan yanlış yazılmıştır.", "2. ve 3. kutulardaki alanlar yer değiştirmelidir."], "A", "orta", "Tip3j", "görselli + değerlendirme", "eşleştirme", f"gorseller/{T}_03.svg", "a",
           "Eşleştirmeler kültür unsurlarının özelliklerine göre değerlendirilir.", "Cami mimariyle, şeker kâsesi mutfakla ilgilidir; ancak öğrenci 1. kutuya mutfak, 4. kutuya mimari yazmıştır. Bu ikisi yer değiştirirse eşleştirme doğru olur. Cevap A.",
           {"B": "1. ve 4. kutular yanlıştır.", "C": "Davul-zurna müzikle doğru eşleşmiştir.", "D": "2. ve 3. kutular doğrudur."}, cizim=cz("eşleştirme", "Öğrenci eşleştirmesi (V10)")))

G[f"{T}_04"] = v12()
S.append(Q("Görselde Defne, tahtaya yansıttığı resim üzerinden arkadaşları Ali ve Zeynep'e bir sunum yapmaktadır.\n\nTahtadaki resme göre Defne'nin sunumunun konusu en çok aşağıdakilerden hangisi olabilir?",
           ["Osmanlı cami mimarisinin özellikleri", "Osmanlı mutfağının yemekleri", "Mehter müziğinin çalgıları", "Gölge oyununun karakterleri"], "A", "kolay", "Tip2d", "görselli + konu tanımlama", "resim", f"gorseller/{T}_04.svg", "c",
           "Sunumdaki görseller, sunumun konusuyla uyumlu olmalıdır.", "Tahtada kubbeli ve minareli bir cami resmi vardır. Sunumun konusu Osmanlı cami mimarisi olabilir. Cevap A.",
           {"B": "Tahtada yemek resmi yoktur.", "C": "Tahtada çalgı resmi yoktur.", "D": "Tahtada gölge oyunu figürü yoktur."}, cizim=cz("sahne", "Sunum (V12)")))

G[f"{T}_05"] = tablo_svg(["Eser", "Şehir", "Özelliği"], [["Selimiye Camii", "Edirne", "Sinan'ın ustalık eseri"], ["Süleymaniye Külliyesi", "İstanbul", "Birçok hizmet yapısı bir arada"], ["İznik çinileri", "İznik", "Çiçek desenleri"]], genis=[320, 180, 400], ust="Osmanlı eserleri")
S.append(Q("Tabloda Osmanlı dönemine ait bazı eserler, bulundukları ya da üretildikleri şehirler ve özellikleri verilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Edirne'deki Selimiye Sinan'ın ustalık eseridir, İstanbul'daki Süleymaniye'de birçok yapı bir aradadır, İznik çinilerinde çiçek deseni vardır.", "İstanbul'daki Selimiye Sinan'ın ustalık eseridir, Edirne'deki Süleymaniye'de birçok yapı bir aradadır, İznik çinilerinde çiçek deseni vardır.", "Edirne'deki Selimiye'de birçok yapı bir aradadır, İstanbul'daki Süleymaniye Sinan'ın ustalık eseridir, İznik çinilerinde çiçek deseni vardır.", "Edirne'deki Selimiye Sinan'ın ustalık eseridir, İznik'teki Süleymaniye'de birçok yapı bir aradadır, İstanbul çinilerinde çiçek deseni vardır."], "A", "orta", "Tip5d", "tablolu + yeniden ifade", "tablo", f"gorseller/{T}_05.svg", "a",
           "Tablodaki bilgiler anlamı korunarak cümleye dönüştürülebilir.", "Tabloya göre Selimiye-Edirne-ustalık eseri, Süleymaniye-İstanbul-birçok hizmet yapısı, İznik çinileri-İznik-çiçek desenleri eşleşmektedir. Cevap A.",
           {"B": "Selimiye ile Süleymaniye'nin şehirleri yer değiştirmiştir.", "C": "Selimiye ile Süleymaniye'nin özellikleri yer değiştirmiştir.", "D": "Süleymaniye ile çinilerin şehirleri yer değiştirmiştir."}, cizim=cz("tablo", "Osmanlı eserleri", "kod (svg)")))

G[f"{T}_06"] = kartlar([("K", "Su üzerine serpilen boyalarla oluşan desenin kâğıda aktarılmasıdır.", {}), ("L", "Kitap sayfalarının ve levhaların altın ve boyalarla süslenmesidir.", {})], sutun=2, numara=False, baslik="Kavram kartları")
S.append(Q("Kartlarda Osmanlı'da gelişen iki sanat dalı tanımlanmıştır.\n\nK ve L kartlarında tanımlanan sanat dalları aşağıdakilerin hangisinde doğru verilmiştir?",
           ["K: Ebru, L: Tezhip", "K: Tezhip, L: Ebru", "K: Ebru, L: Minyatür", "K: Çini, L: Tezhip"], "A", "orta", "Tip4d", "görselli + kavram ayırt etme", "kart", f"gorseller/{T}_06.svg", "a",
           "Benzer sanat dalları yapılış biçimleriyle ayırt edilir.", "Su üzerindeki boyaların kâğıda aktarılması ebrudur (K). Sayfaların altın ve boyalarla süslenmesi tezhiptir (L). Cevap A.",
           {"B": "İki kavramın yerleri karışmıştır.", "C": "Minyatür küçük boyutlu resim sanatıdır.", "D": "Çini pişmiş toprak üzerine yapılır."}, cizim=cz("kartlar", "Kavram kartları", "kod (svg)")))

S.append(Q("Osmanlı külliyeleriyle ilgili şu bilgiler verilmiştir:\n\nI. Külliyeler vakıflar aracılığıyla yaşatılırdı.\nII. İmaretlerde yoksullara yemek verilirdi.\nIII. Darüşşifalar öğrencilerin eğitim gördüğü okullardı.\n\nBu bilgilerden hangileri doğrudur?",
           ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "A", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "a",
           "Külliyeler vakıf sistemiyle topluma hizmet vermiştir.", "Külliyeler vakıflarla yaşatılırdı (I). İmaretlerde yoksullara yemek verilirdi (II). Darüşşifalar hastanedir; eğitim verilen yer medresedir (III yanlış). Cevap A.",
           {"B": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi oluşturulan bir ürünü paylaşırken dikkat edilmesi gerekenlerden biri değildir?",
           ["Başkalarının eserlerini kaynak göstermeden kendi eseri gibi sunmak", "Yararlanılan kaynakları belirtmek", "Anlaşılır ve açık bir dil kullanmak", "Dinleyicilerin sorularını cevaplamak"], "A", "kolay", "Tip3a", "olumsuz + paylaşma", "metin", None, "c",
           "Ürün paylaşılırken emeğe saygı gösterilir ve kaynak belirtilir.", "Başkalarının eserlerini kaynak göstermeden kendi eseri gibi sunmak doğru değildir. Cevap A.",
           {"B": "Kaynak belirtmek gerekir.", "C": "Anlaşılır dil paylaşımı kolaylaştırır.", "D": "Soruları cevaplamak paylaşımın parçasıdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kuzey", "Osmanlı kültürü günümüzde tamamen kayboldu; bugün hiçbir izi kalmadı.", dict(kiz=False, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Kuzey'in düşüncesi verilmiştir. Kuzey'in düşüncesi yanlıştır.\n\nKuzey'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Cami, çeşme, çini ve ebru gibi pek çok unsur bugün de yaşamaktadır.", "Osmanlı kültürü bugün yalnızca Avrupa ülkelerinde yaşamaktadır.", "Osmanlı'ya ait eserlerin hepsi yıkılmış ve kaybolmuştur.", "Müzelerde Osmanlı kültürüne ait hiçbir eser bulunmamaktadır."], "A", "kolay", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Osmanlı kültür mirası günümüzde de yaşamaktadır.", "Osmanlı'dan kalan camiler, çeşmeler, çini ve ebru gibi sanatlar bugün de yaşamaktadır. Cevap A.",
           {"B": "Osmanlı kültürü Türkiye'de ve birçok ülkede yaşamaktadır.", "C": "Birçok Osmanlı eseri günümüze ulaşmıştır.", "D": "Müzelerde çok sayıda Osmanlı eseri vardır."}, cizim=cz("konuşma balonu", "Kuzey'in düşüncesi", "kod (svg)")))

S.append(Q("Osmanlı'da hamamlar yalnızca yıkanma yeri değildi; insanlar burada buluşup sohbet eder, düğün öncesinde eğlenceler düzenlerdi.\n\nHamamlar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["İnsanların temizlenmesi ve bir araya gelip sosyalleşmesi zorlaşırdı.", "İnsanlar daha sık bir araya gelirdi.", "Düğün öncesi eğlenceler artardı.", "Temizlik ihtiyacı daha kolay karşılanırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Hamamlar Osmanlı'da temizlik ve sosyal hayatın merkezlerinden biridir.", "Hamamlar olmasaydı temizlik ihtiyacını karşılamak ve insanların bir araya gelmesi zorlaşırdı. Cevap A.",
           {"B": "Buluşma yeri azalınca bir araya gelmek zorlaşır.", "C": "Hamam eğlenceleri yapılamazdı.", "D": "Hamam olmayınca temizlik zorlaşırdı."}))

S.append(Q("\"Osmanlı saray mutfağında yüzlerce aşçı çalışırdı. Saray mutfağında geliştirilen lokum, baklava ve akide şekeri gibi tatlılar zamanla halk arasında da yaygınlaştı. Bayramlarda misafirlere şeker ve lokum ikram etmek bir gelenek hâline geldi.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Saray mutfağındaki bazı tatlılar zamanla halk arasında da yaygınlaşmıştır.", "Lokum ve baklava yalnızca sarayda yenir, halk bunları tanımazdı.", "Saraydaki aşçıların hepsi Avrupa'dan getirilmiş olabilir; çünkü sayıları yüzlerceydi.", "Bayramlarda misafirlere herhangi bir ikramda bulunulmazdı."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Kültür unsurları toplumun farklı kesimleri arasında yayılır.", "Metinde saray mutfağında gelişen tatlıların halk arasında yaygınlaştığı ve bayram geleneği hâline geldiği anlatılmaktadır. Cevap A.",
           {"B": "Metinde tatlıların halk arasında yaygınlaştığı yazmaktadır.", "C": "Metinde aşçıların nereden geldiğine dair bilgi yoktur. Bu ihtimal metne dayanmaz.", "D": "Metinde bayramlarda şeker ve lokum ikram edildiği yazmaktadır."}))

S.append(Q("Bir milletin geçmiş kuşaklardan devraldığı ve gelecek kuşaklara aktardığı maddi ve manevi değerlerin tümüne ne ad verilir?",
           ["Kültürel miras", "Vakıf", "Külliye", "Lonca"], "A", "orta", "Tip4a", "kavram", "metin", None, "a",
           "Kültürel mirasın korunması ve aktarılması herkesin sorumluluğudur.", "Geçmişten devralınıp geleceğe aktarılan maddi ve manevi değerlerin tümü kültürel mirastır. Cevap A.",
           {"B": "Vakıf, hayır amaçlı kurulan kurumdur.", "C": "Külliye, bir arada yapılmış yapı topluluğudur.", "D": "Lonca, esnaf örgütüdür."}))

G[f"{T}_13"] = sutun_grafik("Sınıf ürünlerinin aldığı oylar", ["Afiş", "Maket", "Sunum", "Video"], [7, 11, 9, 5], eksen="Oy sayısı", ymax=12, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıfta hazırlanan Osmanlı kültürü ürünlerinin aldığı oylar gösterilmiştir.\n\nMaketin aldığı oy, videonun aldığı oydan kaç fazladır?",
           ["6", "2", "4", "16"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki değerler karşılaştırılarak fark bulunur.", "Maket 11, video 5 oy almıştır. 11 − 5 = 6. Cevap A.",
           {"B": "Maket ile sunum arasındaki farktır.", "C": "Sunum ile video arasındaki farktır.", "D": "Maket ve videonun toplamıdır."}, cizim=cz("sütun grafik", "Ürün oyları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Ürün tamamlanır"), ("2", "?"), ("3", "Ürün sergide ya da sunumda paylaşılır"), ("4", "Geri bildirim alınır")], yon='yatay')
S.append(Q("Görseldeki akışta, bir öğrencinin Osmanlı kültürüyle ilgili hazırladığı ürünü paylaşma adımları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Paylaşım için yer, zaman ve yöntem belirlenir", "Ürünün konusu yeniden seçilir", "Kaynaklardan yeni bilgiler toplanır", "Ürün geri bildirimlere göre düzeltilir"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Ürün paylaşılmadan önce paylaşımın yolu planlanır.", "Ürün tamamlandıktan sonra nerede, ne zaman ve nasıl paylaşılacağı belirlenir; ardından ürün paylaşılır. Cevap A.",
           {"B": "Konu en başta seçilir; ürün tamamlanmıştır.", "C": "Bilgi toplama ürün oluşturulmadan önce yapılır.", "D": "Düzeltme geri bildirim alındıktan sonra yapılır."}, cizim=cz("akış", "Paylaşma adımları", "kod (svg)")))

anahtar_s(S, 3766, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
