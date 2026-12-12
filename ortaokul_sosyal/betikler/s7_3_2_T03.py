from s7_3_2_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = v08()
S.append(Q("Görselde, 19. yüzyılın sonlarında Osmanlı Devleti'nde ilk kez açılan Meclis-i Umumi'yi temsil eden bir bina gösterilmiştir. Bu meclis 1876'da ilan edilen Kanun-ı Esasi'ye göre 1877'de toplanmıştır.\n\nBu meclisin açılmasının temel amacı aşağıdakilerden hangisidir?",
           ["Halkın temsilcilerinin de yönetime katılmasını sağlamak", "Padişahın yetkilerini artırmak", "Ordudaki askerlerin sayısını artırmak", "Yeni ticaret yolları bulmak"], "A", "kolay", "Tip2a", "görselli + amaç", "resim", f"gorseller/{T}_01.svg", "a",
           "Meclis, halkın yönetime katılmasının bir yoludur.", "Meclis-i Umumi'nin Meclis-i Mebusan bölümünün üyeleri seçimle belirlenmiştir. Meclisin açılmasıyla halkın temsilcilerinin de yönetime katılması amaçlanmıştır. Cevap A.",
           {"B": "Meclis padişahın yanında yeni bir karar organıdır; yetkileri artırmaz.", "C": "Meclis askerî bir kurum değildir.", "D": "Meclis ticaret yolu bulmakla ilgili değildir."}, cizim=cz("sahne", "Meclis binası (V08)")))

G[f"{T}_02"] = v09(("Önce: Medrese", "Sonra: Yeni tip okul"))
S.append(Q("Görselin 1. bölümünde Osmanlı Devleti'nde yüzyıllardır eğitim veren medrese, 2. bölümünde ise 19. yüzyılda açılmaya başlanan yeni tip okullardan biri temsilî olarak gösterilmiştir. Bu okullarda matematik, fen ve yabancı dil gibi dersler de okutulmuştur.\n\nOsmanlı Devleti'nin yeni tip okullar açmasının nedeni aşağıdakilerden hangisidir?",
           ["Avrupa'daki bilim ve teknolojiyi bilen subay, memur ve öğretmen yetiştirme ihtiyacı", "Medreselerde okuyacak hiç öğrenci kalmaması", "Okullarda yalnızca din eğitimi verilmesinin istenmesi", "Avrupa devletlerinin Osmanlı'ya okul açmayı yasaklaması"], "A", "orta", "Tip2b", "görselli + neden", "resim", f"gorseller/{T}_02.svg", "a",
           "Eğitimdeki yenilikler, devletin yetişmiş insan ihtiyacından doğmuştur.", "Yeni tip okullarda matematik, fen ve yabancı dil okutulmuştur. Devlet, Avrupa'nın bilim ve teknolojisini bilen subay, memur ve öğretmenlere ihtiyaç duyduğu için bu okulları açmıştır. Cevap A.",
           {"B": "Medreseler bu dönemde de eğitim vermeye devam etmiştir.", "C": "Yeni okullarda fen ve dil gibi farklı dersler okutulmuştur.", "D": "Böyle bir yasak yoktur; Osmanlı kendi okullarını açmıştır."}, cizim=cz("önce/sonra", "Medrese ve yeni okul (V09)")))

G[f"{T}_03"] = v11(("Sanayileşen Avrupa devletleri", "Osmanlı Devleti"))
S.append(Q("Görseldeki terazinin aşağı inen kefesinde fabrika ve buharlı gemi, yukarıda kalan kefesinde ise yelkenli bir gemi bulunmaktadır. Kefelerin altında hangi tarafı temsil ettikleri yazılmıştır.\n\nBu görselle 19. yüzyıla ait hangi durum anlatılmak istenmiştir?",
           ["Sanayileşen Avrupa devletleri güç bakımından Osmanlı Devleti'nin önüne geçmiştir.", "Osmanlı Devleti Avrupa devletlerinden daha çok fabrikaya sahiptir.", "Avrupa devletleri ile Osmanlı Devleti'nin gücü eşittir.", "Yelkenli gemiler buharlı gemilerden daha güçlüdür."], "A", "orta", "Tip5c", "görselli + yorum", "terazi", f"gorseller/{T}_03.svg", "c",
           "Sanayi İnkılabı dünya dengelerini Avrupa lehine değiştirmiştir.", "Fabrika ve buharlı geminin bulunduğu Avrupa kefesi ağır basmaktadır. Bu, sanayileşen Avrupa'nın Osmanlı'nın önüne geçtiğini anlatır. Cevap A.",
           {"B": "Fabrikalar Avrupa kefesindedir.", "C": "Kefeler aynı hizada değildir.", "D": "Yelkenlinin bulunduğu kefe yukarıda, yani hafif kalmıştır."}, cizim=cz("terazi", "Değişen dengeler (V11)")))

G[f"{T}_04"] = v12(("Baskı makinesi", "Telgraf", "Gazete"))
S.append(Q("Zeynep ve Can müzede üç vitrindeki eserleri incelemektedir. Vitrinlerde 18 ve 19. yüzyılda Osmanlı Devleti'nde kullanılmaya başlanan baskı makinesi, telgraf ve gazete bulunmaktadır.\n\nBu üç yeniliğin ortak özelliği aşağıdakilerden hangisidir?",
           ["Bilginin ve haberlerin yayılmasını kolaylaştırmaları", "Yolcu ve yük taşımada kullanılmaları", "Yalnızca savaşlarda kullanılmaları", "Tarımda üretimi artırmaları"], "A", "kolay", "Tip2c", "görselli + ilişki", "resim", f"gorseller/{T}_04.svg", "b",
           "Matbaa, telgraf ve gazete haberleşme ve kültür alanını etkilemiştir.", "Baskı makinesi kitapları, gazete haberleri çoğaltır; telgraf haberleri hızla iletir. Üçü de bilginin ve haberlerin yayılmasını kolaylaştırır. Cevap A.",
           {"B": "Bunlar ulaşım araçları değildir.", "C": "Bu yenilikler günlük hayatta da kullanılmıştır.", "D": "Bu yenilikler tarımla doğrudan ilgili değildir."}, cizim=cz("sahne", "Müze vitrinleri (V12)")))

G[f"{T}_05"] = tablo_svg(["Padişah", "Döneminde yapılan yenilik"], [["III. Selim", "Nizam-ı Cedit ordusu kuruldu."], ["III. Selim", "Avrupa başkentlerinde daimî elçilikler açıldı."], ["II. Mahmut", "Yeniçeri Ocağı kaldırıldı."], ["Abdülmecit", "Tanzimat Fermanı ilan edildi."]], genis=[220, 680], ust="Padişahlar ve yenilikler")
S.append(Q("Tabloda bazı Osmanlı padişahları ve onların döneminde yapılan yenilikler verilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["III. Selim ordu ve dış ilişkilerde, II. Mahmut orduda, Abdülmecit hukuk ve yönetimde yenilik yapmıştır.", "III. Selim ordu ve hukukta, II. Mahmut dış ilişkilerde, Abdülmecit orduda yenilik yapmıştır.", "III. Selim orduda, II. Mahmut hukuk ve yönetimde, Abdülmecit dış ilişkilerde yenilik yapmıştır.", "III. Selim dış ilişkilerde, II. Mahmut ordu ve hukukta, Abdülmecit eğitimde yenilik yapmıştır."], "A", "orta", "Tip5d", "tablolu + yeniden ifade", "tablo", f"gorseller/{T}_05.svg", "ç",
           "Tablodaki bilgiler anlamı korunarak cümleye dönüştürülebilir.", "III. Selim ordu (Nizam-ı Cedit) ve dış ilişkilerde (daimî elçilikler), II. Mahmut orduda (Yeniçeri Ocağı'nın kaldırılması), Abdülmecit hukuk ve yönetimde (Tanzimat Fermanı) yenilik yapmıştır. Cevap A.",
           {"B": "Tanzimat Fermanı (hukuk) Abdülmecit dönemindedir; daimî elçilikler (dış ilişkiler) III. Selim dönemindedir.", "C": "Hukuk ve yönetimdeki yenilik Abdülmecit dönemindedir; dış ilişkilerdeki yenilik III. Selim dönemindedir.", "D": "Tabloda eğitimle ilgili bir yenilik yoktur; II. Mahmut dönemindeki yenilik orduyla ilgilidir."}, cizim=cz("tablo", "Padişahlar ve yenilikler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kart", "Telgraf hatları kuruldu.", {}), ("2. kart", "Lale bahçeleri düzenlendi.", {}), ("3. kart", "Yeni tip okullar açıldı.", {}), ("4. kart", "Buharlı gemiler satın alındı ve yapıldı.", {})], sutun=2, numara=False, baslik="Yenilik kartları")
S.append(Q("Kartlarda Osmanlı Devleti döneminde gerçekleşen bazı gelişmeler verilmiştir.\n\nBu gelişmelerden hangisi Osmanlı donanmasını Avrupa donanmaları karşısında güçlendirmeyi amaçlar?",
           ["4. kart", "1. kart", "2. kart", "3. kart"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "a",
           "Askerî yenilikler Avrupa karşısında güç kazanmayı amaçlamıştır.", "Donanmayı güçlendirmek için buharlı gemiler satın alınmış ve yapılmıştır. Cevap A.",
           {"B": "Telgraf haberleşme yeniliğidir.", "C": "Lale bahçeleri kültürel hayatla ilgilidir.", "D": "Yeni okullar eğitim yeniliğidir."}, cizim=cz("kartlar", "Yenilik kartları", "kod (svg)")))

S.append(Q("1856'da ilan edilen Islahat Fermanı ile ilgili şu bilgiler verilmiştir:\n\nI. Gayrimüslimlere Müslümanlarla eşit haklar tanınmıştır.\nII. Avrupa devletlerinin Osmanlı'nın iç işlerine karışmasını önlemek amaçlanmıştır.\nIII. Osmanlı Devleti'nin ilk anayasası olarak kabul edilmiştir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "zor", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Islahat Fermanı gayrimüslimlerin haklarını genişletmiştir.", "Islahat Fermanı gayrimüslimlere eşit haklar tanımıştır (I). Avrupa devletlerinin bu bahaneyle iç işlere karışmasını önlemek amaçlanmıştır (II). Osmanlı'nın ilk anayasası 1876'da ilan edilen Kanun-ı Esasi'dir (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Fransız İhtilali (1789) sonrasında Avrupa'da yayılan fikirler Osmanlı Devleti'ni de etkilemiştir.\n\nAşağıdakilerden hangisi bu fikirlerden biri değildir?",
           ["Kralın sınırsız yetkiye sahip olması gerektiği", "Milliyetçilik", "Kanun önünde eşitlik", "Özgürlük"], "A", "orta", "Tip3a", "olumsuz + neden", "metin", None, "a",
           "Fransız İhtilali milliyetçilik, eşitlik ve özgürlük fikirlerini yaymıştır.", "Fransız İhtilali kralın sınırsız yetkilerine karşı yapılmıştır. Kralın sınırsız yetkisi bu fikirlerden biri değildir. Cevap A.",
           {"B": "Milliyetçilik, Fransız İhtilali'nin yaydığı en etkili fikirdir.", "C": "Eşitlik, ihtilalin yaydığı fikirlerdendir.", "D": "Özgürlük, ihtilalin yaydığı fikirlerdendir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emir", "Sanayi İnkılabı yalnızca Avrupa'yı etkiledi; Osmanlı ekonomisinde hiçbir değişiklik olmadı.", dict(kiz=False, giysi=PAL[2], sac=1))])
S.append(Q("Görselde Emir'in düşüncesi verilmiştir. Emir'in düşüncesi yanlıştır.\n\nEmir'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Ucuz Avrupa malları Osmanlı pazarlarına girmiş, el üretimi zorlanmıştır.", "Sanayi İnkılabı önce Osmanlı'da başlamış, sonra Avrupa'ya geçmiştir.", "Osmanlı ile Avrupa arasındaki ticaret bu dönemde tamamen durmuştur.", "Sanayi İnkılabı Osmanlı'da yalnızca tarım ürünlerini artırmıştır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Sanayi İnkılabı, sanayileşemeyen ülkelerin ekonomisini de etkilemiştir.", "Avrupa'nın fabrikalarda ürettiği ucuz mallar Osmanlı pazarlarına girmiş, el tezgâhları bu mallarla rekabette zorlanmıştır. Cevap A.",
           {"B": "Sanayi İnkılabı İngiltere'de başlamıştır.", "C": "Osmanlı ile Avrupa arasında ticaret sürmüştür.", "D": "Sanayi İnkılabı en çok üretimi ve ulaşımı etkilemiştir."}, cizim=cz("konuşma balonu", "Emir'in düşüncesi", "kod (svg)")))

S.append(Q("1727'de kurulan ilk Türk matbaasında sözlük, tarih ve coğrafya kitapları basılmıştır. Elle yazılan bir kitabın tek bir kopyası aylar sürerken matbaada aynı kitabın yüzlerce kopyası basılabiliyordu.\n\nMatbaa kurulmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Kitaplar daha az sayıda insana ulaşırdı.", "Kitaplar daha ucuz ve daha bol olurdu.", "Bir kitabın çok sayıda kopyası kısa sürede hazırlanırdı.", "Elle kitap yazan kişilere ihtiyaç kalmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Matbaa bilginin yayılmasını hızlandırmıştır.", "Matbaa olmasaydı kitaplar yine elle yazılır, az sayıda kopya hazırlanır ve kitaplar daha az insana ulaşırdı. Cevap A.",
           {"B": "Elle yazılan kitaplar daha pahalı ve azdır.", "C": "Çok kopyayı kısa sürede hazırlamak matbaayla mümkündür.", "D": "Matbaa olmasaydı elle yazanlara daha çok ihtiyaç olurdu."}))

S.append(Q("\"III. Selim, 1793'te Avrupa usulüne göre eğitilen Nizam-ı Cedit ordusunu kurdu. Bu ordunun giderleri için yeni vergiler kondu. Yeniçeriler ve yeniliklere karşı çıkan bazı çevreler bu orduya tepki gösterdi. 1807'de çıkan bir isyan sonucunda Nizam-ı Cedit ordusu kaldırıldı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Osmanlı'da bazı yenilikler toplumun bazı kesimlerinde tepkiyle karşılanmıştır.", "Nizam-ı Cedit ordusu hiçbir savaşa katılmamış olabilir; çünkü kısa bir süre varlığını sürdürmüştür.", "Yeni ordunun giderleri için hiçbir vergi alınmamıştır.", "Yeniçeriler Nizam-ı Cedit ordusunu desteklemiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Yeniliklerin başarısı, toplumun onları benimsemesine de bağlıdır.", "Metinde yeniçerilerin ve bazı çevrelerin yeni orduya tepki gösterdiği, bir isyanla ordunun kaldırıldığı anlatılmaktadır. Bu, yeniliklerin tepkiyle karşılandığını gösterir. Cevap A.",
           {"B": "Metinde ordunun savaşlara katılıp katılmadığına dair bilgi yoktur. Bu ihtimal metne dayanmaz.", "C": "Metinde yeni vergiler konduğu yazmaktadır.", "D": "Metinde yeniçerilerin tepki gösterdiği yazmaktadır."}))

S.append(Q("18. yüzyılda Avrupa'da aklı ve bilimi rehber alan, kralların sınırsız yetkilerini sorgulayan düşünce hareketine ne ad verilir?",
           ["Aydınlanma", "Reform", "Coğrafi Keşifler", "Sanayi İnkılabı"], "A", "orta", "Tip4a", "kavram", "metin", None, "a",
           "Aydınlanma fikirleri Fransız İhtilali'ne zemin hazırlamıştır.", "Aklı ve bilimi rehber alan, kralların yetkilerini sorgulayan 18. yüzyıl düşünce hareketi Aydınlanma'dır. Cevap A.",
           {"B": "Reform, 16. yüzyılda Hristiyanlıkta yaşanan mezhep ayrılığıdır.", "C": "Coğrafi Keşifler, yeni deniz yolları ve kıtaların bulunmasıdır.", "D": "Sanayi İnkılabı, üretimde makinelerin kullanılmasıdır."}))

G[f"{T}_13"] = sutun_grafik("\"En önemli yenilik\" oylaması", ["Matbaa", "Telgraf", "Demiryolu", "Yeni okullar"], [9, 6, 10, 4], eksen="Oy sayısı", ymax=12, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıfta yapılan \"Osmanlı'nın en önemli yeniliği\" oylamasının sonuçları gösterilmiştir.\n\nMatbaa ve yeni okullara verilen oyların toplamı, telgraf ve demiryoluna verilen oyların toplamından kaç eksiktir?",
           ["3", "13", "16", "1"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Matbaa + yeni okullar = 9 + 4 = 13. Telgraf + demiryolu = 6 + 10 = 16. 16 − 13 = 3. Cevap A.",
           {"B": "Matbaa ve yeni okulların toplamıdır.", "C": "Telgraf ve demiryolunun toplamıdır.", "D": "Demiryolu ile matbaa arasındaki farktır."}, cizim=cz("sütun grafik", "Oylama", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Avrupalılar Ümit Burnu'nu dolaşarak Hindistan'a ulaşır"), ("2", "Doğu malları Osmanlı topraklarına uğramadan taşınır"), ("3", "?"), ("4", "Osmanlı Devleti yeni gelir kaynakları arar")], yon='yatay')
S.append(Q("Görseldeki akışta, Coğrafi Keşiflerin Osmanlı Devleti'ni nasıl etkilediği adım adım gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Osmanlı'nın ticaret yollarından aldığı gümrük gelirleri azalır", "Osmanlı topraklarından geçen mal miktarı artar", "Avrupalılar Hindistan'a gitmekten vazgeçer", "Akdeniz limanları her zamankinden daha kalabalık olur"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Ticaret yollarının değişmesi Osmanlı gelirlerini azaltmıştır.", "Mallar Osmanlı topraklarına uğramayınca gümrük gelirleri azalır; bu yüzden devlet yeni gelir kaynakları arar. Cevap A.",
           {"B": "Mallar Osmanlı topraklarına uğramamaktadır.", "C": "Avrupalılar yeni yolla Hindistan'a gitmeyi sürdürmüştür.", "D": "Akdeniz limanlarına gelen mal azalmıştır."}, cizim=cz("akış", "Keşiflerin etkisi", "kod (svg)")))

anahtar_s(S, 3753, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
