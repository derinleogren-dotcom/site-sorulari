from s7_3_2_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = v05()
S.append(Q("Kartlarda 19. yüzyılda Osmanlı Devleti'nde kullanılmaya başlanan bazı yenilikler numaralarla gösterilmiştir.\n\n1 ve 3 numaralı kartlardaki yeniliklerin ortak olan, ancak 2 ve 4 numaralı kartlardaki yeniliklerde bulunmayan özelliği aşağıdakilerden hangisidir?",
           ["Yolcu ve yük taşımada kullanılmaları", "Haber iletmede kullanılmaları", "Kâğıda basılarak çoğaltılmaları", "Yazılı bilgileri saklamaları"], "A", "orta", "Tip3e", "görselli + karşılaştırma", "kart", f"gorseller/{T}_01.svg", "b",
           "Yenilikler kullanıldıkları alanlara göre karşılaştırılabilir.", "1 numaralı kart lokomotif, 3 numaralı kart buharlı gemidir; ikisi de yolcu ve yük taşır. 2 (telgraf) ve 4 (gazete) ise haberleşmeyle ilgilidir. Cevap A.",
           {"B": "Haber iletmek telgrafın ve gazetenin özelliğidir.", "C": "Kâğıda basılmak gazetenin özelliğidir.", "D": "Lokomotif ve gemi bilgi saklamaz."}, cizim=cz("kartlar", "Ulaşım ve haberleşme (V05)")))

G[f"{T}_02"] = v07()
S.append(Q("Haritada Osmanlı Devleti döneminde yapılan iki demiryolu hattı temsilî olarak gösterilmiştir. Mor hat, 3 numaralı nokta Şam'dan 4 numaralı nokta Medine'ye uzanan Hicaz Demiryolu'dur.\n\nHicaz Demiryolu'nun uzandığı yerler dikkate alındığında bu hattın yapılma amaçlarından biri aşağıdakilerden hangisidir?",
           ["Hacıların kutsal topraklara ulaşımını kolaylaştırmak", "Avrupa'ya ticaret malı taşımak", "Karadeniz kıyılarını birbirine bağlamak", "İstanbul'u Balkanlara bağlamak"], "A", "orta", "Tip2c", "harita + amaç", "harita", f"gorseller/{T}_02.svg", "a",
           "Bir ulaşım hattının güzergâhı, yapılma amacına ışık tutar.", "Hat Şam'dan Medine'ye uzanmaktadır. Medine, hac için kutsal topraklara giden Müslümanların uğradığı önemli bir şehirdir. Bu hat hacıların yolculuğunu kolaylaştırmak amacıyla da yapılmıştır. Cevap A.",
           {"B": "Hat Avrupa'ya değil, Arap Yarımadası'na uzanmaktadır.", "C": "Hat Karadeniz kıyısında değildir.", "D": "Hat Balkanlara uzanmamaktadır."}, cizim=cz("harita", "Hicaz Demiryolu (V07)")))

G[f"{T}_03"] = v10(hucre={(0, 0): "Bilgiyi hızlı çoğaltmak", (0, 1): "Kültür", (0, 2): "Kitap ve gazete çoğaldı",
                          (1, 0): "Savaşlarda alınan yenilgiler", (1, 1): "Ordu", (1, 2): "Yeni düzen ordusu kuruldu",
                          (2, 0): "Yönetime katılma isteği", (2, 1): "Yönetim", (2, 2): "Padişahın yetkileri sınırlandı",
                          (3, 0): "Hızlı ulaşım ihtiyacı", (3, 1): "Ulaşım ve ticaret", (3, 2): "Ürünler limanlara hızla taşındı"}, fs=28)
S.append(Q("Tabloda Osmanlı Devleti'nde yapılan bazı yenilikler simgelerle gösterilmiş; her yeniliğin nedeni, etkilediği alan ve sonucu yazılmıştır. Simgeler yukarıdan aşağıya baskı makinesi, asker (yeni düzen ordusu), meclis binası ve lokomotiftir.\n\nTabloya göre aşağıdaki değerlendirmelerden hangisi doğrudur?",
           ["Meclisin açılması yönetimi etkilemiş ve padişahın yetkilerinin sınırlanmasıyla sonuçlanmıştır.", "Lokomotif en çok kültür alanını etkilemiştir.", "Baskı makinesinin kullanılmasının nedeni savaşlarda alınan yenilgilerdir.", "Yeni düzen ordusu yönetime katılma isteği nedeniyle kurulmuştur."], "A", "orta", "Tip3j", "görselli + değerlendirme", "tablo", f"gorseller/{T}_03.svg", "ç",
           "Tablodaki bilgiler satır satır okunarak değerlendirilir.", "Meclis binası satırında etkilenen alan yönetim, sonuç ise padişahın yetkilerinin sınırlanmasıdır. Cevap A.",
           {"B": "Lokomotif ulaşım ve ticareti etkilemiştir.", "C": "Baskı makinesinin nedeni bilgiyi hızlı çoğaltmaktır.", "D": "Yeni düzen ordusunun nedeni savaşlarda alınan yenilgilerdir."}, cizim=cz("tablo", "Yenilik tablosu (V10)")))

G[f"{T}_04"] = v12(("Baskı makinesi", "Telgraf", "Gazete"))
S.append(Q("Zeynep ve Can bir müzede baskı makinesi, telgraf ve gazetenin sergilendiği vitrinleri incelemektedir. Öğretmenleri, müzede gördükleri eserlerden yola çıkarak bir araştırma konusu belirlemelerini istemiştir.\n\nZeynep ve Can'ın vitrinlerdeki eserlere dayanarak belirleyebilecekleri en uygun araştırma konusu aşağıdakilerden hangisidir?",
           ["Osmanlı'da haberleşme ve basın alanındaki yenilikler", "Osmanlı'da kullanılan tarım aletleri", "Osmanlı donanmasının deniz savaşları", "Osmanlı camilerindeki süslemeler"], "A", "kolay", "Tip2d", "görselli + konu tanımlama", "resim", f"gorseller/{T}_04.svg", "a",
           "Araştırma konusu, incelenen kaynaklarla ilişkili olmalıdır.", "Baskı makinesi, telgraf ve gazete haberleşme ve basınla ilgilidir. En uygun konu Osmanlı'da haberleşme ve basın alanındaki yeniliklerdir. Cevap A.",
           {"B": "Vitrinlerde tarım aleti yoktur.", "C": "Vitrinlerde gemi yoktur.", "D": "Vitrinlerde mimari eser yoktur."}, cizim=cz("sahne", "Müze (V12)")))

G[f"{T}_05"] = tablo_svg(["Yenilik", "Etkilediği unsur", "Sonucu"], [["Telgraf", "Haberleşme", "Haberler aynı gün ulaştı."], ["Demiryolu", "Ulaşım", "Yolculuk süresi kısaldı."], ["Buharlı gemi", "Donanma", "Gemiler rüzgâra bağlı kalmadı."]], genis=[200, 250, 450], ust="Yenilikler ve sonuçları")
S.append(Q("Tabloda Osmanlı Devleti'nde yapılan bazı yenilikler, etkiledikleri unsurlar ve sonuçları verilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Telgrafla haberler aynı gün ulaşmış, demiryoluyla yolculuk kısalmış, buharlı gemilerle donanma rüzgâra bağlı kalmamıştır.", "Telgrafla yolculuk kısalmış, demiryoluyla haberler aynı gün ulaşmış, buharlı gemilerle donanma rüzgâra bağlı kalmamıştır.", "Telgrafla haberler aynı gün ulaşmış, demiryoluyla donanma rüzgâra bağlı kalmamış, buharlı gemilerle yolculuk kısalmıştır.", "Telgrafla donanma güçlenmiş, demiryoluyla yolculuk kısalmış, buharlı gemilerle haberler aynı gün ulaşmıştır."], "A", "orta", "Tip5d", "tablolu + yeniden ifade", "tablo", f"gorseller/{T}_05.svg", "b",
           "Tablodaki bilgiler anlamı korunarak cümleye dönüştürülebilir.", "Tabloya göre telgraf-haberleşme-haberlerin aynı gün ulaşması, demiryolu-ulaşım-yolculuğun kısalması, buharlı gemi-donanma-rüzgâra bağlı kalmama eşleşmektedir. Cevap A.",
           {"B": "Telgraf ile demiryolunun sonuçları yer değiştirmiştir.", "C": "Demiryolu ile buharlı geminin sonuçları yer değiştirmiştir.", "D": "Telgraf ile buharlı geminin sonuçları yer değiştirmiştir."}, cizim=cz("tablo", "Yenilikler ve sonuçları", "kod (svg)")))

G[f"{T}_06"] = kartlar([("K", "Padişahın yetkilerini sınırlayan, Osmanlı Devleti'nin ilk anayasasıdır.", {}), ("L", "1856'da ilan edilen ve gayrimüslimlere Müslümanlarla eşit haklar tanıyan fermandır.", {})], sutun=2, numara=False, baslik="Kavram kartları")
S.append(Q("Kartlarda Osmanlı Devleti'nde hukuk ve yönetim alanında yapılan iki yenilik tanımlanmıştır.\n\nK ve L kartlarında tanımlanan yenilikler aşağıdakilerin hangisinde doğru verilmiştir?",
           ["K: Kanun-ı Esasi, L: Islahat Fermanı", "K: Tanzimat Fermanı, L: Islahat Fermanı", "K: Islahat Fermanı, L: Kanun-ı Esasi", "K: Kanun-ı Esasi, L: Tanzimat Fermanı"], "A", "orta", "Tip4d", "görselli + kavram ayırt etme", "kart", f"gorseller/{T}_06.svg", "ç",
           "Benzer yenilikler tarihleri ve içerikleriyle birbirinden ayırt edilir.", "Osmanlı'nın ilk anayasası Kanun-ı Esasi'dir (K). 1856'da gayrimüslimlere eşit haklar tanıyan belge Islahat Fermanı'dır (L). Cevap A.",
           {"B": "Tanzimat Fermanı bir anayasa değildir.", "C": "İki kavramın yerleri karışmıştır.", "D": "Tanzimat Fermanı 1839'da ilan edilmiştir."}, cizim=cz("kartlar", "Kavram kartları", "kod (svg)")))

S.append(Q("III. Selim dönemiyle ilgili şu bilgiler verilmiştir:\n\nI. Nizam-ı Cedit adlı yeni bir ordu kurulmuştur.\nII. Avrupa başkentlerinde daimî elçilikler açılmıştır.\nIII. Tanzimat Fermanı ilan edilmiştir.\n\nBu bilgilerden hangileri doğrudur?",
           ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "A", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "III. Selim ordu ve dış ilişkilerde yenilikler yapmıştır.", "III. Selim Nizam-ı Cedit ordusunu kurmuş (I) ve Avrupa başkentlerinde daimî elçilikler açmıştır (II). Tanzimat Fermanı 1839'da Abdülmecit döneminde ilan edilmiştir (III yanlış). Cevap A.",
           {"B": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır; I doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi Coğrafi Keşiflerin sonuçlarından biri değildir?",
           ["Akdeniz limanlarının eskisinden daha fazla önem kazanması", "Avrupalıların yeni kıtaları tanıması", "Avrupa'ya altın ve gümüş akışının artması", "Osmanlı'nın ticaret yollarından elde ettiği gelirin azalması"], "A", "orta", "Tip3a", "olumsuz + sonuç", "metin", None, "ç",
           "Coğrafi Keşifler ticaretin merkezini Akdeniz'den okyanuslara kaydırmıştır.", "Coğrafi Keşiflerle ticaret okyanus yollarına kaymış, Akdeniz limanları önemini kaybetmiştir. Akdeniz limanlarının daha fazla önem kazanması bir sonuç değildir. Cevap A.",
           {"B": "Amerika gibi yeni kıtalar tanınmıştır.", "C": "Yeni topraklardan Avrupa'ya altın ve gümüş taşınmıştır.", "D": "Ticaret yolları değişince Osmanlı'nın gelirleri azalmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Arda", "Osmanlı Devleti'nin yenilik yapmasının tek nedeni, Avrupa'da yeni icatların ortaya çıkmasıydı.", dict(kiz=False, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Arda'nın düşüncesi verilmiştir. Arda'nın düşüncesi eksik ve yanlıştır.\n\nArda'nın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Yenilgiler, ekonomik sorunlar ve milliyetçilik de yeniliklerin nedenleridir.", "Yeniliklerin asıl nedeni Lale Devri'ndeki bahçe ve saray eğlenceleridir.", "Yeniliklerin asıl nedeni Avrupa'ya gönderilen elçilerin isteğidir.", "Yeniliklerin asıl nedeni Osmanlı'nın yeni topraklar fethetmesidir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Osmanlı yeniliklerinin askerî, ekonomik ve siyasi birçok nedeni vardır.", "Avrupa'daki icatların yanında askerî yenilgiler, ekonomik sorunlar ve milliyetçilik fikrinin yarattığı isyanlar da Osmanlı'yı yenilik yapmaya yöneltmiştir. Cevap A.",
           {"B": "Bahçe düzenlemeleri yeniliklerin nedeni değildir.", "C": "Elçiler Avrupa'yı tanıtmıştır; ama yeniliklerin asıl nedeni devletin karşılaştığı sorunlardır.", "D": "Bu dönemde Osmanlı toprak kaybetmiştir; yenilikler gerilemeyi durdurmak için yapılmıştır."}, cizim=cz("konuşma balonu", "Arda'nın düşüncesi", "kod (svg)")))

S.append(Q("1831'de Osmanlı Devleti'nin ilk resmî gazetesi Takvim-i Vekayi çıkarılmıştır. Devletin aldığı kararlar, yeni kanunlar ve atamalar bu gazeteyle halka ve memurlara duyurulmuştur.\n\nTakvim-i Vekayi çıkarılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Devletin kararlarının halka ve memurlara duyurulması zorlaşırdı.", "Devletin kararları halka daha hızlı ulaşırdı.", "Memurlar yeni kanunları daha kolay öğrenirdi.", "Gazetelerin sayısı artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Gazete, devletin halkla iletişimini kolaylaştırmıştır.", "Takvim-i Vekayi olmasaydı kararlar, kanunlar ve atamalar bu kadar geniş bir kitleye kolayca duyurulamazdı. Cevap A.",
           {"B": "Gazete olmasaydı kararlar daha yavaş duyurulurdu.", "C": "Gazete olmasaydı kanunları öğrenmek zorlaşırdı.", "D": "İlk resmî gazete çıkmasaydı gazete sayısı artmazdı."}))

S.append(Q("\"1838'de İngiltere ile imzalanan Balta Limanı Ticaret Antlaşması ile İngiliz tüccarlar Osmanlı topraklarında düşük gümrük vergisiyle ticaret yapma hakkı elde etti. Böylece İngiliz fabrikalarında üretilen mallar Osmanlı pazarlarına daha kolay girdi. Bu durum Osmanlı'daki yerli üreticileri zor durumda bıraktı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Bu antlaşma, Osmanlı'daki yerli üretimin Avrupa sanayisi karşısında zayıflamasında etkili olmuştur.", "Antlaşmadan sonra Osmanlı'da hiçbir ürün üretilmemiştir.", "Osmanlı tüccarları da İngiltere'de düşük vergi ödemiş olabilir; çünkü antlaşma iki ülke arasında yapılmıştır.", "Antlaşma İngiliz mallarının Osmanlı'ya girmesini zorlaştırmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Düşük gümrük vergisi, yabancı malların yerli malların önüne geçmesine yol açabilir.", "Metinde İngiliz mallarının düşük vergiyle Osmanlı pazarlarına kolayca girdiği ve yerli üreticilerin zor durumda kaldığı anlatılmaktadır. Cevap A.",
           {"B": "Metin \"zor durumda bıraktı\" der; üretimin tamamen durduğunu söylemez.", "C": "Metinde Osmanlı tüccarlarının İngiltere'de ödediği vergiden söz edilmez. Bu ihtimal metne dayanmaz.", "D": "Metinde İngiliz mallarının daha kolay girdiği yazmaktadır."}))

S.append(Q("16. yüzyılda Avrupa'da Katolik Kilisesi'nin uygulamalarına karşı başlatılan ve Hristiyanlıkta yeni mezheplerin ortaya çıkmasına yol açan harekete ne ad verilir?",
           ["Reform", "Rönesans", "Aydınlanma", "Coğrafi Keşifler"], "A", "orta", "Tip4a", "kavram", "metin", None, "a",
           "Reform, Avrupa'da kilisenin gücünü sarsmıştır.", "Katolik Kilisesi'ne karşı başlatılıp yeni mezheplerin doğmasına yol açan 16. yüzyıl hareketi Reform'dur. Cevap A.",
           {"B": "Rönesans, sanat ve bilimde yaşanan yeniden doğuştur.", "C": "Aydınlanma, 18. yüzyılda aklı ve bilimi öne çıkaran düşünce hareketidir.", "D": "Coğrafi Keşifler, yeni deniz yolları ve kıtaların bulunmasıdır."}))

G[f"{T}_13"] = sutun_grafik("Sınıfın hazırladığı yenilik posterleri", ["Ordu", "Eğitim", "Hukuk", "Ulaşım"], [6, 7, 4, 10], eksen="Poster sayısı", ymax=12, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıfın Osmanlı yenilikleriyle ilgili hazırladığı posterlerin sayısı konularına göre gösterilmiştir.\n\nOrdu ve ulaşım konulu posterlerin toplamı, eğitim ve hukuk konulu posterlerin toplamından kaç fazladır?",
           ["5", "1", "3", "4"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Ordu + ulaşım = 6 + 10 = 16. Eğitim + hukuk = 7 + 4 = 11. 16 − 11 = 5. Cevap A.",
           {"B": "Eğitim ile ordu arasındaki farktır.", "C": "Eğitim ile hukuk arasındaki farktır.", "D": "Ulaşım ile ordu arasındaki farktır."}, cizim=cz("sütun grafik", "Posterler", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Fransız İhtilali olur (1789)"), ("2", "Milliyetçilik fikri yayılır"), ("3", "?"), ("4", "Osmanlı Devleti toprak kaybeder")], yon='yatay')
S.append(Q("Görseldeki akışta, Fransız İhtilali'nin Osmanlı Devleti'ni nasıl etkilediği adım adım gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Osmanlı'daki farklı milletler bağımsızlık için isyan eder", "Osmanlı'daki bütün topluluklar devlete daha çok bağlanır", "Avrupa'da krallıklar güçlenir", "Osmanlı Devleti yeni topraklar fetheder"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Milliyetçilik, çok uluslu Osmanlı Devleti'ni olumsuz etkilemiştir.", "Milliyetçilik fikri yayılınca Osmanlı'daki farklı milletler bağımsızlık için isyan etmiş, bu da toprak kayıplarına yol açmıştır. Cevap A.",
           {"B": "Milliyetçilik ayrılık isteğini artırmıştır.", "C": "Fransız İhtilali kralların gücünü sarsmıştır.", "D": "Akış toprak kaybıyla sonuçlanmaktadır."}, cizim=cz("akış", "Fransız İhtilali'nin etkisi", "kod (svg)")))

anahtar_s(S, 3756, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
