from s7_3_2_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = v02(("Önce: Elle yazılan kitaplar", "Sonra: Baskı makinesi (1727)"))
S.append(Q("Görselde kitapların elle yazıldığı dönemden baskı makinesinin kullanıldığı döneme geçiş temsilî olarak gösterilmiştir. Osmanlı Devleti'nde ilk Türk matbaası 1727'de kurulmuştur.\n\nGörseldeki değişim ile aşağıdaki gelişmelerden hangisi arasında doğrudan bir ilişki kurulabilir?",
           ["19. yüzyılda gazetelerin çok sayıda basılarak halka ulaşması", "Buharlı gemilerin denizlerde kullanılmaya başlanması", "Nizam-ı Cedit ordusunun kurulması", "Avrupalıların Ümit Burnu'nu dolaşması"], "A", "orta", "Tip2c", "görselli + ilişki", "resim", f"gorseller/{T}_01.svg", "b",
           "Matbaa, gazete ve kitap gibi yayınların çoğalmasını sağlamıştır.", "Baskı makinesi aynı metnin çok sayıda kopyasını kısa sürede çıkarır. Gazetelerin çok sayıda basılıp halka ulaşması da baskı makinesiyle mümkündür. Cevap A.",
           {"B": "Buharlı gemiler buhar gücüyle ilgilidir, matbaayla doğrudan ilgili değildir.", "C": "Nizam-ı Cedit askerî bir yeniliktir.", "D": "Ümit Burnu'nun dolaşılması Coğrafi Keşiflerle ilgilidir."}, cizim=cz("önce/sonra", "El yazması ve matbaa (V02)")))

G[f"{T}_02"] = v04(acik=("Matbaa kuruldu", "Yeni ordu kuruldu", "Can ve mal güvenliği", "Hızlı haberleşme", "İlk anayasa"))
S.append(Q("Zaman şeridinde Osmanlı Devleti'nde yapılan bazı yenilikler simgeler, yıllar ve kısa açıklamalarla gösterilmiştir.\n\nZaman şeridini en iyi özetleyen ifade aşağıdakilerden hangisidir?",
           ["Osmanlı Devleti 18 ve 19. yüzyıllarda birçok farklı alanda yenilik yapmıştır.", "Osmanlı Devleti 19. yüzyılda yalnızca ordu ve haberleşmede yenilik yapmıştır.", "Osmanlı yenilikleri 1727'de başlamış ve aynı yüzyıl içinde bitmiştir.", "Osmanlı Devleti yeniliklerin çoğunu 20. yüzyılda yapmıştır."], "A", "orta", "Tip3g", "görselli + özetleme", "zaman şeridi", f"gorseller/{T}_02.svg", "b",
           "Bir zaman şeridi, bir dönemin genel özelliklerini özetlemeye yardımcı olur.", "Şeritte 1727-1876 arasında matbaa (kültür), yeni ordu, can ve mal güvenliği (hukuk), hızlı haberleşme ve ilk anayasa (yönetim) yer almaktadır. Cevap A.",
           {"B": "Şeritte kültür, hukuk ve yönetimle ilgili yenilikler de vardır.", "C": "Şeritteki yenilikler 1876'ya, yani 19. yüzyıla kadar sürmüştür.", "D": "Şeritteki yeniliklerin hepsi 18 ve 19. yüzyıllara aittir."}, cizim=cz("zaman şeridi", "Yenilikler (V04)")))

G[f"{T}_03"] = v09(("Önce: Medrese", "Sonra: Yeni tip okul"))
S.append(Q("Görselin 1. bölümünde medrese, 2. bölümünde ise 19. yüzyılda açılan yeni tip okullardan biri temsilî olarak gösterilmiştir. Yeni tip okullar açılırken medreseler de eğitim vermeye devam etmiştir.\n\nBu durumun eğitim alanındaki sonucu aşağıdakilerden hangisidir?",
           ["Medreseler ile yeni tip okullar bir arada bulunmuş, eğitimde iki farklı yapı ortaya çıkmıştır.", "Medreseler hemen kapatılmış, yalnızca yeni okullar kalmıştır.", "Eğitimde hiçbir değişiklik olmamıştır.", "Yeni okullarda yalnızca din dersleri okutulmuştur."], "A", "orta", "Tip2b", "görselli + sonuç", "resim", f"gorseller/{T}_03.svg", "c",
           "Yeni okullar açılırken eski okulların sürmesi eğitimde ikilik yaratmıştır.", "Yeni tip okullar açılmış, medreseler de açık kalmıştır. Böylece eğitimde iki farklı yapı bir arada bulunmuştur. Cevap A.",
           {"B": "Bilgide medreselerin eğitime devam ettiği belirtilmiştir.", "C": "Yeni tip okulların açılması bir değişikliktir.", "D": "Yeni okullarda fen, matematik gibi dersler de okutulmuştur."}, cizim=cz("önce/sonra", "Medrese ve yeni okul (V09)")))

G[f"{T}_04"] = v11(("Osmanlı Devleti", "Sanayileşen Avrupa devletleri"))
S.append(Q("Bir öğrenci 19. yüzyılda değişen dünya dengelerini anlatmak için görseldeki teraziyi kullanmış ve kefelerin altına yazı eklemiştir. Terazinin aşağı inen kefesinde fabrika ve buharlı gemi, yukarıda kalan kefesinde yelkenli bir gemi vardır. Öğretmeni görselde bir hata olduğunu söylemiştir.\n\nÖğrencinin hatası aşağıdakilerden hangisidir?",
           ["Fabrika ve buharlı geminin bulunduğu kefeye \"Osmanlı Devleti\" yazması", "Terazinin bir kefesini aşağıda göstermesi", "Kefelerden birine yelkenli gemi koyması", "Kefelerin altına yazı eklemesi"], "A", "zor", "Tip5b", "görselli + hata bulma", "terazi", f"gorseller/{T}_04.svg", "c",
           "19. yüzyılda sanayileşen Avrupa, Osmanlı Devleti'nin önüne geçmiştir.", "Fabrika ve buharlı gemi sanayileşmeyi gösterir; ağır basan bu kefe sanayileşen Avrupa devletlerini temsil etmelidir. Öğrenci bu kefeye \"Osmanlı Devleti\" yazmıştır. Cevap A.",
           {"B": "Bir kefenin aşağıda olması güç farkını anlatır; doğrudur.", "C": "Yelkenli, sanayileşmenin gerisinde kalan tarafı temsil eder.", "D": "Kefeleri adlandırmak hata değildir; hata yazıların yerindedir."}, cizim=cz("terazi", "Hatalı terazi (V11)")))

G[f"{T}_05"] = tablo_svg(["Avrupa'daki gelişme", "", "Osmanlı'ya etkisi"], [["I. Coğrafi Keşifler", "", "a. Milliyetçilik fikriyle isyanlar çıktı."], ["II. Sanayi İnkılabı", "", "b. Orduyu yenileme ihtiyacı doğdu."], ["III. Fransız İhtilali", "", "c. Ticaret yollarından alınan gümrük geliri azaldı."], ["IV. Avrupa ordularının güçlenmesi", "", "ç. El tezgâhları ucuz mallarla rekabet edemedi."]], genis=[360, 20, 520], ust="Eşleştirme")
S.append(Q("Tablonun sol sütununda Avrupa'daki bazı gelişmeler, sağ sütununda ise bu gelişmelerin Osmanlı Devleti'ne etkileri karışık olarak verilmiştir.\n\nGelişmeler ve etkileri doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?",
           ["I-c, II-ç, III-a, IV-b", "I-a, II-b, III-c, IV-ç", "I-ç, II-c, III-a, IV-b", "I-c, II-b, III-ç, IV-a"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "a",
           "Avrupa'daki her gelişme Osmanlı'yı farklı bir yönden etkilemiştir.", "Coğrafi Keşifler gümrük gelirini azaltmıştır (c). Sanayi İnkılabı el tezgâhlarını zor durumda bırakmıştır (ç). Fransız İhtilali milliyetçilik fikrini yaymıştır (a). Avrupa ordularının güçlenmesi ordu yenileme ihtiyacı doğurmuştur (b). Cevap A.",
           {"B": "Coğrafi Keşifler milliyetçilikle ilgili değildir.", "C": "Coğrafi Keşifler el tezgâhlarıyla, Sanayi İnkılabı gümrük geliriyle eşleşmez.", "D": "Fransız İhtilali el tezgâhlarıyla ilgili değildir."}, cizim=cz("tablo", "Eşleştirme", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kaynak", "Tanzimat Fermanı'nın 1839'da Gülhane'de okunan metninin aslı", {}), ("2. kaynak", "Tanzimat dönemini anlatan bir dizi filminden bir sahne", {}), ("3. kaynak", "Bir öğrencinin sosyal medyada paylaştığı kısa bir yorum", {})], sutun=1, baslik="Kaynak kartları")
S.append(Q("Bir öğrenci, Tanzimat Fermanı'nda hangi haklardan söz edildiğini en güvenilir biçimde öğrenmek istemektedir. Kartlarda ulaşabileceği bazı kaynaklar verilmiştir.\n\nÖğrencinin kullanması gereken en güvenilir kaynak hangisidir?",
           ["1. kaynak", "2. kaynak", "3. kaynak", "2. ve 3. kaynak"], "A", "kolay", "Tip3k", "görselli + kaynak değerlendirme", "kart", f"gorseller/{T}_06.svg", "b",
           "Bir belgenin içeriğini öğrenmek için en güvenilir kaynak belgenin aslıdır.", "Fermanda neler yazdığını en güvenilir biçimde fermanın asıl metni gösterir. Cevap A.",
           {"B": "Dizi sahneleri kurgu içerebilir.", "C": "Kişisel yorumlar doğrulanmamış olabilir.", "D": "Bu iki kaynak fermanın aslı kadar güvenilir değildir."}, cizim=cz("kartlar", "Kaynaklar", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nde ulaşım ve haberleşme alanında yapılan yeniliklerle ilgili şu bilgiler verilmiştir:\n\nI. Telgraf, haberlerin uzak yerlere kısa sürede ulaşmasını sağlamıştır.\nII. Demiryolları, tarım ürünlerinin limanlara taşınmasını kolaylaştırmıştır.\nIII. Hicaz Demiryolu, hacıların yolculuğunu kolaylaştırmıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "ç",
           "Ulaşım ve haberleşme yenilikleri ekonomik ve sosyal hayatı etkilemiştir.", "Telgraf haberleşmeyi hızlandırmıştır (I). Demiryolları tarım ürünlerini limanlara taşımıştır (II). Hicaz Demiryolu hacıların yolculuğunu kolaylaştırmıştır (III). Üçü de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi Osmanlı Devleti'nin 18 ve 19. yüzyıllarda yaptığı yeniliklerin amaçlarından biri değildir?",
           ["Avrupa ile bütün ilişkileri kesmek", "Devleti eski gücüne kavuşturmak", "Orduyu Avrupa ordularıyla baş edebilecek hâle getirmek", "Devletin dağılmasını önlemek"], "A", "kolay", "Tip3a", "olumsuz + amaç", "metin", None, "a",
           "Osmanlı yenilikleri devleti güçlendirmeyi ve korumayı amaçlamıştır.", "Osmanlı Devleti yenilik yaparken Avrupa'yı örnek almış, ilişkilerini geliştirmiştir. Avrupa ile ilişkileri kesmek bir amaç değildir. Cevap A.",
           {"B": "Devleti eski gücüne kavuşturmak temel amaçtır.", "C": "Askerî yeniliklerin amacıdır.", "D": "Yeniliklerin önemli bir amacıdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Nehir", "Tanzimat Fermanı ile Osmanlı'da halkın temsilcilerinin yer aldığı ilk meclis açıldı.", dict(kiz=True, giysi=PAL[1], sac=0))])
S.append(Q("Görselde Nehir'in düşüncesi verilmiştir. Nehir'in düşüncesi yanlıştır.\n\nNehir'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["İlk meclis Kanun-ı Esasi'den sonra, 1877'de açılmıştır.", "İlk meclis Tanzimat'tan önce, III. Selim döneminde açılmıştır.", "İlk meclis Lale Devri'nde, matbaayla aynı yıllarda açılmıştır.", "İlk meclis Islahat Fermanı'yla birlikte, 1856'da açılmıştır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Yeniliklerin sonuçları doğru bilgilere dayanarak ifade edilir.", "Tanzimat Fermanı (1839) can, mal ve namus güvenliğini sağlamıştır; meclis açmamıştır. Halkın temsilcilerinin yer aldığı ilk meclis, 1876'da ilan edilen Kanun-ı Esasi'ye göre 1877'de açılmıştır. Cevap A.",
           {"B": "III. Selim döneminde meclis açılmamıştır.", "C": "Lale Devri'nde meclis açılmamıştır.", "D": "Islahat Fermanı ile meclis açılmamıştır."}, cizim=cz("konuşma balonu", "Nehir'in düşüncesi", "kod (svg)")))

S.append(Q("15. yüzyılın sonunda Avrupalı denizciler Afrika'nın güney ucundaki Ümit Burnu'nu dolaşarak Hindistan'a ulaşan bir deniz yolu buldu. Bu yolun bulunmasından önce Doğu'nun ipek ve baharatı büyük ölçüde Osmanlı topraklarından geçerek Avrupa'ya ulaşıyordu.\n\nBu deniz yolu bulunmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Doğu ile Avrupa arasındaki ticaret büyük ölçüde Osmanlı topraklarından geçmeye devam ederdi.", "Osmanlı topraklarından geçen ticaret malları azalırdı.", "Avrupalı tüccarlar Afrika'yı dolaşarak Hindistan'a giderdi.", "Akdeniz limanları önemini kaybederdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Yeni ticaret yollarının bulunması eski yolların önemini azaltır.", "Yeni deniz yolu bulunmasaydı ticaret eskisi gibi Osmanlı topraklarından geçmeye devam ederdi. Cevap A.",
           {"B": "Yeni yol olmasaydı mallar Osmanlı'dan geçmeyi sürdürürdü.", "C": "Bu, yeni yolun bulunmasıyla mümkün olmuştur.", "D": "Akdeniz limanları yeni yol yüzünden önem kaybetmiştir."}))

S.append(Q("\"Lale Devri'nde (1718-1730) Osmanlı Devleti, Paris ve Viyana gibi Avrupa şehirlerine geçici elçiler gönderdi. Elçiler gittikleri yerlerdeki saraylar, bahçeler, fabrikalar ve okullar hakkında raporlar yazdı. Bu dönemde İstanbul'da Avrupa tarzı bahçeler düzenlendi ve ilk Türk matbaası kuruldu.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Osmanlı Devleti bu dönemde Avrupa'yı yakından tanımaya ve bazı yeniliklerini örnek almaya çalışmıştır.", "Elçiler Avrupa'da kalıcı olarak yaşamaya başlamıştır.", "Bu dönemde Osmanlı ordusu Avrupa usulüne göre tamamen yenilenmiş olabilir; çünkü elçiler fabrikaları da görmüştür.", "Osmanlı Devleti bu dönemde Avrupa ile bütün ilişkilerini kesmiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "ç",
           "Lale Devri, Osmanlı'nın Avrupa'yı örnek almaya başladığı dönemdir.", "Elçilerin Avrupa'yı inceleyip rapor yazması, Avrupa tarzı bahçeler ve matbaa, Osmanlı'nın Avrupa'yı tanımaya ve örnek almaya çalıştığını gösterir. Cevap A.",
           {"B": "Metinde elçilerin geçici olarak gönderildiği yazmaktadır.", "C": "Metinde ordunun yenilendiğine dair bilgi yoktur. Bu ihtimal metne dayanmaz.", "D": "Metinde Avrupa'ya elçi gönderildiği yazmaktadır."}))

S.append(Q("Güçlü devletlerin hammadde ve pazar elde etmek amacıyla başka ülkelerin topraklarını ve kaynaklarını ele geçirip denetimleri altına almasına ne ad verilir?",
           ["Sömürgecilik", "Milliyetçilik", "Meşrutiyet", "Rönesans"], "A", "orta", "Tip4a", "kavram", "metin", None, "a",
           "Sanayileşen Avrupa devletleri hammadde ve pazar için sömürgeler edinmiştir.", "Hammadde ve pazar için başka ülkelerin topraklarını ve kaynaklarını ele geçirmek sömürgeciliktir. Cevap A.",
           {"B": "Milliyetçilik, millet bilincine dayanan bir düşüncedir.", "C": "Meşrutiyet, meclisli yönetim şeklidir.", "D": "Rönesans, Avrupa'da sanat ve bilimde yaşanan yeniden doğuştur."}))

G[f"{T}_13"] = sutun_grafik("Müzede en çok ilgi gören eserler", ["Telgraf", "Lokomotif maketi", "Baskı makinesi", "Buharlı gemi maketi"], [14, 22, 12, 14], eksen="Ziyaretçi sayısı", ymax=24, adim=4, deger_yaz=True)
S.append(Q("Grafikte bir müzede bir günde en çok ilgi gören eserlerin önünde duran ziyaretçi sayıları gösterilmiştir. Lokomotif ve buharlı gemi maketleri ulaşımla, telgraf ve baskı makinesi ise haberleşme ve basımla ilgilidir.\n\nUlaşımla ilgili eserlerin ziyaretçi sayısı, haberleşme ve basımla ilgili eserlerin ziyaretçi sayısından kaç fazladır?",
           ["10", "2", "8", "26"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Ulaşım: 22 + 14 = 36. Haberleşme ve basım: 14 + 12 = 26. 36 − 26 = 10. Cevap A.",
           {"B": "Telgraf ile baskı makinesi arasındaki farktır.", "C": "Lokomotif maketi ile telgraf arasındaki farktır.", "D": "Haberleşme ve basımla ilgili eserlerin toplamıdır."}, cizim=cz("sütun grafik", "Müze ziyaretçileri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Osmanlı ordusu Avrupa karşısında yenilgiler alır"), ("2", "III. Selim yeni bir ordu kurar"), ("3", "?"), ("4", "Yeni ordu 1807'deki isyanla kaldırılır")], yon='yatay')
S.append(Q("Görseldeki akışta, Nizam-ı Cedit ordusunun kuruluşundan kaldırılmasına kadar yaşananlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Yeniçeriler ve yeniliklere karşı çıkanlar tepki gösterir", "Yeni ordu bütün halk tarafından desteklenir", "Yeniçeriler yeni orduya katılmak için başvurur", "Osmanlı ordusu Avrupa'nın en güçlü ordusu olur"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Bazı yenilikler toplumun bazı kesimlerinden tepki görmüştür.", "Yeni orduya yeniçeriler ve yeniliklere karşı çıkanlar tepki göstermiş; bu tepki 1807'deki isyanla ordunun kaldırılmasına yol açmıştır. Cevap A.",
           {"B": "Herkes destekleseydi ordu isyanla kaldırılmazdı.", "C": "Yeniçeriler yeni orduya karşı çıkmıştır.", "D": "Ordu kısa sürede kaldırılmıştır."}, cizim=cz("akış", "Nizam-ı Cedit", "kod (svg)")))

anahtar_s(S, 3755, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
