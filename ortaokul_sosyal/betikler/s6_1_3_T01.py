from s6_1_3_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", bant={0: "Bir sabah Gül Sokak"})
S.append(Q("Görselde bir sabah Gül Sokak'ta görülen durum gösterilmiştir.\n\nGörseldeki sorunlardan hangisi yayaların güvenliğini en doğrudan tehdit etmektedir?",
           ["Yaya geçidinin üzerine park etmiş kamyon", "Yol kenarına bırakılmış çöp torbaları", "Apartmandan yayılan yüksek ses", "Sokakta aç dolaşan kedi"], "A", "kolay", "Tip2b", "görselli + fark etme", "resim", f"gorseller/{T}_01.svg", "a",
           "Toplumsal sorunları fark etmek, çözüm üretmenin ilk adımıdır.", "Yaya geçidinin üzerine bir kamyon park etmiştir; yaşlı kadın karşıya geçemeden beklemektedir. Bu durum yayaların güvenliğini doğrudan tehdit eder. Cevap A.",
           {"B": "Çöp torbaları çevre ve sağlık sorunudur.", "C": "Gürültü huzuru bozar ama yayaların yolunu kapatmaz.", "D": "Aç kedi sokak hayvanlarıyla ilgili bir sorundur."}, cizim=cz("sahne", "Sokakta dört sorun (V01)")))

G[f"{T}_02"] = vv("V04", bant={0: ["1. Çöp kutuları", "yetersiz."], 1: ["2. İnsanlar çöpü", "yere atıyor."], 2: ["3. Çöpler geç", "toplanıyor."]})
S.append(Q("Görselde muhtarlıkta yapılan bir toplantı gösterilmiştir. Toplantıda mahalle parkının kirli olması konuşulmuş, katılımcılar balonlardaki görüşleri dile getirmiştir.\n\nBu görüşlerle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Aynı sorunun nedenleri farklı açılardan açıklanmıştır.", "Katılımcıların hepsi sorunun tek bir nedeni olduğunu düşünmektedir.", "Katılımcılar parkın kirli olmadığını savunmaktadır.", "Görüşlerin hepsi sorunun çözümünü belediyeye bırakmaktadır."], "A", "orta", "Tip3h", "görselli + karşılaştırma", "resim", f"gorseller/{T}_02.svg", "b",
           "Bir toplumsal sorunun birden çok nedeni olabilir; farklı bakış açıları bu nedenleri ortaya çıkarır.", "Birinci görüş çöp kutusu azlığını, ikincisi insanların davranışını, üçüncüsü çöplerin geç toplanmasını neden olarak gösterir. Aynı sorunun nedenleri farklı açılardan açıklanmıştır. Cevap A.",
           {"B": "Üç farklı neden söylenmiştir.", "C": "Hepsi parkın kirli olduğunu kabul eder.", "D": "Belediyeden söz eden yoktur; ikinci görüş insan davranışını öne çıkarır."}, cizim=cz("sahne", "Muhtarlık toplantısı (V04)")))

G[f"{T}_03"] = v06("Şikâyet eden kişi sayısı")
S.append(Q("Bir mahallede yapılan ankette sakinlere \"Mahallemizin en önemli sorunu nedir?\" diye sorulmuştur. Grafikte simgeler yukarıdan aşağıya çöp, trafik, gürültü, sokak hayvanları ve park eksikliği sorunlarını göstermektedir.\n\nMuhtar, sorunları şikâyet sayısına göre en çoktan en aza doğru ele almaya karar verirse üçüncü sırada hangi sorunu ele alır?",
           ["Park eksikliği", "Trafik", "Gürültü", "Sokak hayvanları"], "A", "orta", "Tip5d", "grafikli + öncelik", "grafik", f"gorseller/{T}_03.svg", "ç",
           "Sorunlar önceliklendirilirken toplanan veriler dikkate alınabilir.", "Çubuklar uzundan kısaya çöp, trafik, park eksikliği, gürültü ve sokak hayvanları sırasındadır. Üçüncü sırada park eksikliği vardır. Cevap A.",
           {"B": "Trafik ikinci sıradadır.", "C": "Gürültünün çubuğu park eksikliğinden kısadır; dördüncüdür.", "D": "Sokak hayvanları en kısa çubuktur."}, cizim=cz("yatay çubuk", "Mahalle anketi (V06)")))

G[f"{T}_04"] = vv("V09", isaret=N4, bant={0: "", 1: "", 2: "", 3: ""})
S.append(Q("Görselde dört çözüm önerisi numaralandırılmıştır. Aşağıda ise bazı sorunlar verilmiştir.\n\na) Atıkların doğada uzun yıllar yok olmaması\nb) Kısa mesafelerde bile otomobil kullanılması\nc) Çok sayıda özel aracın aynı anda yola çıkması\nç) Şehirde yeşil alanların azalması\n\nNumaralı çözümler ile sorunlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-b, 3-c, 4-ç", "1-a, 2-c, 3-b, 4-ç", "1-ç, 2-b, 3-c, 4-a", "1-b, 2-a, 3-ç, 4-c"], "A", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_04.svg", "c",
           "Çözüm önerisi, sorunun nedenine yönelik olmalıdır.", "1'de geri dönüşüm kutuları atıklarla (a), 2'de bisiklet kısa mesafelerde araç kullanımıyla (b), 3'te otobüs özel araç kalabalığıyla (c), 4'te fidan dikme yeşil alan azlığıyla (ç) ilgilidir. Cevap A.",
           {"B": "Bisiklet kısa mesafe, otobüs çok sayıda özel araç sorununa uygundur.", "C": "Geri dönüşüm ve ağaç dikme yer değiştirmiştir.", "D": "Hiçbir eşleştirme doğru değildir."}, cizim=cz("2×2", "Dört çözüm (V09)")))

G[f"{T}_05"] = tablo_svg(["Sorun", "Çözüm önerisi"], [["Okul önünde trafik kazası riski", "Okul önüne yaya geçidi ve hız kesici yapılması"], ["Sınıfta kâğıt israfı", "Müsvedde kâğıtların arka yüzünün kullanılması"], ["Parkta oyun alanı yetersizliği", "Parktaki banklara gölgelik yapılması"], ["Musluklardan su israfı", "Lavabolara uyarı afişleri asılması"]], genis=[450, 550], ust="6/A sınıfının tablosu")
S.append(Q("Bir sınıfta okul ve çevresindeki sorunlar ile bunlara yönelik çözüm önerileri görseldeki tabloya yazılmıştır.\n\nTablodaki hangi sorun için yazılan çözüm önerisi sorunla ilgili değildir?",
           ["Parkta oyun alanı yetersizliği", "Okul önünde trafik kazası riski", "Sınıfta kâğıt israfı", "Musluklardan su israfı"], "A", "orta", "Tip5b", "tablolu + uygunluk", "tablo", f"gorseller/{T}_05.svg", "c",
           "Bir çözüm önerisi sorunun kendisine yönelik olmalıdır.", "Oyun alanı yetersizliğine gölgelik yapmak çözüm olmaz; yeni oyun alanı ya da oyun araçları eklemek gerekir. Diğer öneriler sorunlarla ilgilidir. Cevap A.",
           {"B": "Yaya geçidi ve hız kesici kaza riskini azaltır.", "C": "Kâğıdın iki yüzünü kullanmak israfı azaltır.", "D": "Uyarı afişleri su tasarrufunu hatırlatır."}, cizim=cz("tablo", "Sorun-çözüm tablosu", "kod (svg)")))

G[f"{T}_06"] = balonlar([("Defne", "Kantinde çok ekmek atılıyor; çünkü porsiyonlar çok büyük.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Can", "Bence öğrenciler yemeği beğenmediği için ekmeği de bırakıyor.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde okul kantinindeki ekmek israfıyla ilgili iki öğrencinin konuşması verilmiştir.\n\nBu konuşmalarla ilgili aşağıdakilerden hangisi doğrudur?",
           ["İki öğrenci aynı sorunun nedenini farklı biçimde açıklamıştır.", "İki öğrenci de kantinde israf olmadığını düşünmektedir.", "Defne, sorunun nedeninin öğrencilerin yemeği beğenmemesi olduğunu söylemiştir.", "Can, porsiyonların küçültülmesini çözüm olarak önermiştir."], "A", "orta", "Tip3e", "görselli + bakış açısı", "konuşma", f"gorseller/{T}_06.svg", "b",
           "Aynı soruna farklı bakış açılarından bakılabilir.", "Defne israfın nedenini porsiyonların büyüklüğüne, Can ise yemeğin beğenilmemesine bağlamıştır. İkisi aynı sorunun nedenini farklı açıklamıştır. Cevap A.",
           {"B": "İkisi de israfın olduğunu kabul eder.", "C": "Bu görüş Can'a aittir.", "D": "Can bir neden söylemiştir; çözüm önermemiştir."}, cizim=cz("konuşma balonları", "Defne ve Can", "kod (svg)")))

S.append(Q("Aşağıda bazı durumlar verilmiştir:\n\nI. Bir ilçede parkların ve oyun alanlarının yetersiz olması\nII. Bir öğrencinin kalemini evde unutması\nIII. Bir şehirde trafik sıkışıklığının her gün yaşanması\n\nBu durumlardan hangileri toplumsal bir sorundur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "kolay", "Tip1", "öncüllü + kavram", "metin", None, "a",
           "Toplumsal sorunlar toplumun birçok üyesini etkileyen sorunlardır.", "Park yetersizliği ve trafik sıkışıklığı birçok insanı etkiler; toplumsal sorundur. Kalemi evde unutmak yalnızca bir kişiyi ilgilendiren kişisel bir durumdur. Cevap C.",
           {"A": "Trafik sıkışıklığı da toplumsal bir sorundur.", "B": "Kalemi unutmak kişisel bir durumdur.", "D": "Kalemi unutmak kişisel bir durumdur."}))

S.append(Q("Bir sınıfta okul bahçesindeki kalabalık sorununa çözüm bulmak için tartışma yapılmaktadır.\n\nAşağıdakilerden hangisi bu tartışmada uygun bir davranış DEĞİLDİR?",
           ["Farklı görüşteki arkadaşının sözünü kesip kendi önerisinde ısrar etmek", "Önerisini gerekçeleriyle birlikte açıklamak", "Arkadaşlarının önerilerini dikkatle dinlemek", "Ortak bir karara varmak için öneriler arasında uzlaşmaya çalışmak"], "A", "kolay", "Tip3a", "olumsuz + davranış", "metin", None, "ç",
           "Müzakerede herkes saygıyla dinlenir ve ortak karar aranır.", "Sözü kesmek ve yalnızca kendi önerisinde ısrar etmek farklı görüşleri yok sayar; müzakereye uygun değildir. Cevap A.",
           {"B": "Gerekçe sunmak müzakereye uygundur.", "C": "Dinlemek müzakerenin temelidir.", "D": "Uzlaşma aramak müzakerenin amacıdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = akis([("1. adım", "Kâğıt israfı fark edildi."), ("2. adım", "Nedenler tartışıldı."), ("3. adım", "?"), ("4. adım", "Seçilen öneri uygulandı.")], yon='yatay')
S.append(Q("Görselde bir sınıfın kâğıt israfı sorununu çözmek için izlediği adımlar gösterilmiştir. Üçüncü adım boş bırakılmıştır.\n\nBoş bırakılan adıma aşağıdakilerden hangisi yazılmalıdır?",
           ["Çözüm önerileri geliştirilip oylandı.", "Sınıfa daha fazla kâğıt alındı.", "Sorunun var olmadığına karar verildi.", "Sorun bir sonraki yıla bırakıldı."], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_09.svg", "ç",
           "Bir sorun çözülürken önce fark edilir, sonra tartışılır, çözüm üretilip karara bağlanır ve uygulanır.", "Nedenler tartışıldıktan sonra çözüm önerileri geliştirilir ve aralarından biri seçilir; 4. adımda seçilen öneri uygulanmıştır. Cevap A.",
           {"B": "Daha fazla kâğıt almak israfı artırır.", "C": "1. adımda sorun fark edilmiştir.", "D": "4. adımda öneri uygulanmıştır; sorun bırakılmamıştır."}, cizim=cz("akış", "Dört adım", "kod (svg)")))

S.append(Q("Bir belediye, mahalledeki park sorununu çözmek için mahalle sakinlerine hiç danışmadan parkın yerine otopark yapmaya karar vermiştir.\n\nSakinlerin görüşü alınmadan verilen bu karar sonucunda aşağıdakilerden hangisinin yaşanması beklenir?",
           ["Çözümün sakinlerce benimsenmemesi", "Sakinlerin karara daha çok sahip çıkması", "Mahallede hiçbir sorunun kalmaması", "Çocukların oyun alanlarının artması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "ç",
           "Farklı görüşler dikkate alınmadan verilen kararlar toplumda benimsenmeyebilir.", "Sakinlerin görüşü alınmadığı için onların ihtiyaçları göz ardı edilmiştir; bu karar sakinlerce benimsenmeyebilir. Cevap A.",
           {"B": "Danışılmayan kişiler karara daha az sahip çıkar.", "C": "Park kaybolacağı için yeni sorunlar çıkabilir.", "D": "Park yerine otopark yapılınca oyun alanı azalır."}))

S.append(Q("Bir ilçede kaldırımlarda rampa olmadığı için tekerlekli sandalye kullanan kişiler zorluk yaşamaktadır. Belediye; engelliler derneği, esnaf temsilcileri ve mahalle muhtarlarıyla toplantı yapmıştır. Toplantıda farklı öneriler konuşulmuş, sonunda ana caddelerden başlayarak bütün kaldırımlara rampa yapılmasına karar verilmiştir.\n\nBu süreçle ilgili aşağıdaki yargılardan hangisi doğrudur?",
           ["Sorunun çözümünde etkilenen kişilerin ve ilgili kurumların görüşleri birlikte dikkate alınmıştır.", "Karar, sorundan etkilenen kişilerin görüşü sorulmadan yalnızca belediye tarafından verilmiştir.", "Toplantıda yalnızca esnaf temsilcilerinin önerisi konuşulmuş ve bu öneri hemen kabul edilmiştir.", "Farklı öneriler konuşulmuş ama karar engelliler derneğinin görüşü alınmadan verilmiştir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "ç",
           "Toplumsal sorunlar, etkilenen kişilerin ve ilgili kurumların görüşleri alınarak çözülürse daha kalıcı sonuç verir.", "Toplantıya sorundan etkilenenleri temsil eden engelliler derneği, esnaf ve muhtarlar katılmış; farklı öneriler konuşularak karar verilmiştir. Cevap A.",
           {"B": "Engelliler derneği toplantıya katılmıştır.", "C": "Farklı öneriler konuşulmuştur.", "D": "Engelliler derneği toplantıya katılmış ve görüşünü söylemiştir."}))

S.append(Q("Farklı görüşlere sahip kişilerin bir sorunu karşılıklı konuşarak, birbirlerinin önerilerini dinleyerek ortak bir karara varmaya çalışmasına ne ad verilir?",
           ["Müzakere", "Kampanya", "Dilekçe", "Anket"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "ç",
           "Müzakere, ortak karara varmak için karşılıklı görüşmedir.", "Tarafların konuşarak ve birbirini dinleyerek ortak karar araması müzakeredir. Cevap A.",
           {"B": "Kampanya, bir amaç için insanları harekete geçirme çalışmasıdır.", "C": "Dilekçe, bir isteği yazılı olarak bildirmektir.", "D": "Anket, görüşleri sorularla toplamaktır."}))

G[f"{T}_13"] = sutun_grafik("Kantinde atılan ekmek sayısı", ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], [60, 62, 40, 25, 20], eksen="Ekmek sayısı", ymax=70, adim=10, deger_yaz=True)
S.append(Q("Bir okulun kantininde çarşamba gününden itibaren \"İsteyene yarım ekmek\" uygulaması başlatılmıştır. Grafikte bir haftada atılan ekmek sayıları verilmiştir.\n\nUygulamanın sürmesini savunan bir öğrenci, grafikten hangi gerekçeyi kullanabilir?",
           ["Uygulama başladıktan sonra atılan ekmek sayısı her gün azalmıştır.", "Haftanın her günü atılan ekmek sayısı birbirine eşittir.", "Uygulama başlamadan önce atılan ekmek sayısı daha azdır.", "En çok ekmek uygulamanın başladığı çarşamba günü atılmıştır."], "A", "orta", "Tip5a", "grafikli + savunma", "grafik", f"gorseller/{T}_13.svg", "d",
           "Bir çözüm önerisi veriye dayalı gerekçelerle savunulur.", "Çarşambadan sonra atılan ekmek sayısı 40, 25 ve 20'ye düşmüştür. Bu, uygulamanın israfı azalttığını gösteren bir gerekçedir. Cevap A.",
           {"B": "Sayılar her gün farklıdır.", "C": "Önceki günlerde 60 ve 62 ekmek atılmıştır; daha fazladır.", "D": "En çok ekmek salı günü atılmıştır."}, cizim=cz("sütun grafiği", "60-62-40-25-20", "kod (svg)")))

G[f"{T}_14"] = kartlar([("1", "Okula yeni bir bahçe arsası satın almak", {}), ("2", "Sınıfların teneffüse farklı saatlerde çıkması", {}), ("3", "Yalnızca 8. sınıfların bahçeye çıkması", {}), ("4", "Bahçenin üstüne çatı yaptırmak", {})], sutun=2, numara=False, baslik="Bahçe kalabalığı için öneriler")
S.append(Q("Okul meclisinde teneffüslerde bahçenin çok kalabalık olması sorunu için görseldeki öneriler sunulmuştur. Meclis, seçilecek önerinin şu ölçütlere uyması gerektiğine karar vermiştir:\n\n• Az masraflı olmalı.\n• Bütün öğrencilere eşit fırsat vermeli.\n• Kısa sürede uygulanabilmeli.\n\nBu ölçütlerin tamamına uyan öneri hangisidir?",
           ["2", "1", "3", "4"], "A", "orta", "Tip3k", "görselli + ölçüt", "kart", f"gorseller/{T}_14.svg", "ç",
           "Öneriler, birlikte belirlenen ölçütlere göre değerlendirilip düzenlenir.", "Teneffüslerin farklı saatlerde yapılması masrafsızdır, bütün sınıflara eşit fırsat verir ve hemen uygulanabilir. Cevap A.",
           {"B": "Arsa almak çok masraflıdır ve uzun sürer.", "C": "Yalnızca bir sınıf düzeyine fırsat verir.", "D": "Çatı masraflıdır ve kalabalığı azaltmaz."}, cizim=cz("kartlar", "Dört öneri", "kod (svg)")))

anahtar(S, "BDACBACADCBACD")
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
