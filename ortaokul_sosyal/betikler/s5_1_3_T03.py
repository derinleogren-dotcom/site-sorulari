from s5_1_3_ortak import *
G = {}; S = []; T = "T03"

# 1 · K · B · Tip4d (görsel kavram)
G[f"{T}_01"] = vg("SB.5.1.3_V15", bant={0: "Nine", 1: "Ece", 2: "Dede", 3: "Ali"})
S.append(Q("Ece ve Ali, sınıflarının sosyal sorumluluk projesi kapsamında her ay bir huzurevini ziyaret etmektedir. Görselde bu ziyaretlerden biri verilmiştir.\n\nEce ve Ali'nin bu davranışı aşağıdakilerden hangisine örnektir?",
           ["Ekonomik bir kazanç elde etmeye", "Yaşlılarla vakit geçirerek dayanışma göstermeye", "Kütüphaneden kitap ödünç almaya", "Okulda kermes düzenlemeye"],
           "B", "kolay", "Tip4d", "görselli + bağlam", "resim", f"gorseller/{T}_01.svg", "b",
           "Yaşlıları ziyaret etmek, onlarla zaman ve emek paylaşmak da bir dayanışma biçimidir.", "Ece meyve getirmiş, Ali dedeye kitap okumaktadır; yaşlılarla vakit geçirilmektedir. Cevap B.",
           {"A": "Ziyaretten kazanç beklenmez.", "C": "Ödünç alma söz konusu değildir.", "D": "Görselde kermes yoktur."}, cizim=cz("resim", "Huzurevi ziyareti (V15)")))

# 2 · Z · C · Tip3g (bilgi öncüllü)
S.append(Q("Ahilik, Anadolu'da esnaf ve zanaatkârlar arasında yüzyıllarca süren bir dayanışma teşkilatıdır. Ahilikte usta, çırağını yetiştirir; esnaf zor durumdaki meslektaşına destek olurdu. Bir esnaf günün ilk satışını yaptıktan sonra gelen müşteriyi, henüz satış yapmamış komşu dükkâna gönderirdi.\n\nBu bilgilere göre,\nI. Ahilikte esnaf arasında yardımlaşma vardı.\nII. Ahilikte her esnaf yalnızca kendi kazancını düşünürdü.\nIII. Yardımlaşma, ekonomik hayatta da toplumsal birliği güçlendirmiştir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "zor", "Tip3g", "öncüllü + bilgi metni", "metin", None, "a",
           "Ahilik, ekonomik hayatta dayanışmayı ve paylaşmayı esas alan geleneksel bir teşkilattır.", "Esnafın birbirine destek olması (I) ve müşteriyi komşuya göndermesi ekonomik dayanışmadır (III). II metinle çelişir. Cevap C.",
           {"A": "III de metinden çıkar.", "B": "II metinle çelişir.", "D": "II metinle çelişir."}))

# 3 · O · D · Tip2d (kartlar eşleştirme)
G[f"{T}_03"] = kartlar([("1", "Afetlerde arama kurtarma ve çadır kentlerin kurulmasını düzenler.", None), ("2", "Kan bağışı toplar, afetlerde gıda ve barınma yardımı yapar.", None),
                        ("3", "Toprak kaybını önlemek için fidan dikme kampanyaları düzenler.", None), ("4", "Lösemili çocuklara ve ailelerine destek olur.", None)], 2, numara=False,
                       baslik="Dayanışmaya katkı sağlayan kuruluşlar")
S.append(Q("Görselde, ülkemizde yardımlaşma ve dayanışma alanında çalışan bazı kuruluşların görevleri numaralandırılarak verilmiştir.\n\nNumaralı görevler ile kuruluşlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-Kızılay, 2-AFAD, 3-TEMA, 4-LÖSEV", "1-AFAD, 2-TEMA, 3-Kızılay, 4-LÖSEV", "1-LÖSEV, 2-Kızılay, 3-TEMA, 4-AFAD", "1-AFAD, 2-Kızılay, 3-TEMA, 4-LÖSEV"],
           "D", "orta", "Tip2d", "görselli + eşleştirme", "belge", f"gorseller/{T}_03.svg", "a",
           "Kızılay, AFAD, TEMA ve LÖSEV gibi kuruluşlar toplumda yardımlaşma ve dayanışmayı kurumsal olarak sürdürür.", "Arama kurtarma ve çadır kent AFAD, kan bağışı Kızılay, fidan TEMA, lösemili çocuklar LÖSEV'dir. Cevap D.",
           {"A": "1 ve 2 yer değiştirmiştir.", "B": "Kan bağışı Kızılay'ın, fidan TEMA'nın görevidir.", "C": "1 ve 4 yer değiştirmiştir."}, cizim=cz("kartlar", "Dört kuruluşun görevi", "kod (svg)")))

# 4 · K · C · Tip4c (görsel yorum)
G[f"{T}_04"] = vg("SB.5.1.3_V16", bant={0: "Ömer Dede", 1: "Ayşe Hanım", 2: "Murat Bey", 3: "Kerem"})
S.append(Q("Görselde, Ramazan ayında bir mahallenin parkında kurulan ortak iftar sofrası verilmiştir. Sofraya mahallenin farklı evlerinde oturan komşular katılmış, her biri evinden bir yemek getirmiştir.\n\nGörsele ve verilen bilgilere göre aşağıdaki yorumlardan hangisi yapılabilir?",
           ["Komşular yemeklerini ayrı ayrı evlerinde yemeyi tercih etmiştir.", "Sofrada yalnızca bir ailenin hazırladığı yemekler vardır.",
            "Komşular aynı sofrada buluşarak aralarındaki bağları güçlendirmektedir.", "İftar sofrası bir lokantada kurulmuştur."], "C", "kolay", "Tip4c", "görselli + yorum", "resim", f"gorseller/{T}_04.svg", "b",
           "Ortak sofralar paylaşmayı ve komşuluk bağlarını güçlendiren dayanışma geleneklerindendir.", "Farklı evlerden gelen yemekler parkta tek sofrada paylaşılmaktadır. Cevap C.",
           {"A": "Herkes aynı sofradadır.", "B": "Yemekler farklı evlerden gelmiştir.", "D": "Sofra parkta kurulmuştur."}, cizim=cz("resim", "Parkta ortak iftar sofrası (V16)")))

# 5 · Z · B · Tip5c (daire grafiği yargı)
G[f"{T}_05"] = daire_grafik("Kermes gelirinin harcandığı alanlar (toplam 2400 TL)", ["Kırtasiye yardımı: 900 TL", "Kitap: 600 TL", "Fidan: 600 TL", "Hayvan barınağı: 300 TL"], [900, 600, 600, 300])
S.append(Q("Bir okulun kermesinden elde edilen 2400 TL'nin hangi alanlarda harcandığı daire grafiğinde verilmiştir.\n\nGrafiğe göre,\nI. Gelirin en büyük payı kırtasiye yardımına ayrılmıştır.\nII. Hayvan barınağına ayrılan para, kitaba ayrılan paranın yarısıdır.\nIII. Fidana ayrılan para, kırtasiye yardımına ayrılan paradan fazladır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip5c", "öncüllü + grafikli", "grafik", f"gorseller/{T}_05.svg", "e",
           "Dayanışma etkinliklerinden elde edilen gelir, farklı ihtiyaçlara planlı biçimde dağıtılabilir.", "900 en büyük paydır (I). 300, 600'ün yarısıdır (II). 600 < 900 olduğu için III yanlıştır. Cevap B.",
           {"A": "II de grafikten çıkar.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("daire grafiği", "900, 600, 600, 300", "kod (svg)")))

# 6 · O · A · Tip4a (görselli öncüllü)
G[f"{T}_06"] = vg("SB.5.1.3_V17", bant={0: "Defne", 1: "Kerem"})
S.append(Q("Görselde, Defne ve Kerem'in mahallelerindeki parkta yaptığı bir etkinlik verilmiştir.\n\nGörsele göre,\nI. Defne ve Kerem parktaki hayvanlarla ilgilenmektedir.\nII. Görseldeki hayvanlar Defne'nin evinde yaşamaktadır.\nIII. Parktaki bütün hayvanlar bir barınaktan getirilmiştir.\n\nifadelerinden hangileri söylenebilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "A", "orta", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_06.svg", "e",
           "Sokak hayvanlarıyla ilgilenmek, canlılara yönelik bir yardımlaşma davranışıdır.", "Defne kedilere eğilmiş, Kerem köpeğin yanındaki koliye uzanmaktadır (I). Hayvanların nerede yaşadığı ve nereden geldiği görselden anlaşılamaz (II, III). Cevap A.",
           {"B": "II'ye görselden ulaşılamaz.", "C": "III'e görselden ulaşılamaz.", "D": "II ve III'e ulaşılamaz."}, cizim=cz("resim", "Parkta sokak hayvanlarına yardım (V17)")))

# 7 · K · B · Tip3a (olumsuz)
S.append(Q("Bir okulda deprem bölgesi için yardım kampanyası düzenlenmiştir.\n\nBu kampanyaya katılan öğrencilerin aşağıdaki davranışlarından hangisi <u>yanlıştır</u>?",
           ["Yetkililerin açıkladığı ihtiyaç listesine göre bağış yapmak", "Kullanılamayacak kadar yıpranmış giysileri koliye koymak",
            "Bağışları resmî kurumlar aracılığıyla göndermek", "Kolilerin üzerine içindekileri yazmak"], "B", "kolay", "Tip3a", "olumsuz + bağlam", "metin", None, "e",
           "Yardım, ihtiyaca uygun ve kullanılabilir olmalıdır; bu, yardım alanlara saygının da göstergesidir.", "Yıpranmış giysiler işe yaramaz ve yardım alanları incitebilir. Cevap B.",
           {"A": "İhtiyaca göre bağış doğrudur.", "C": "Kurum aracılığı yardımın ulaşmasını sağlar.", "D": "Etiketleme dağıtımı kolaylaştırır."}, kok_tipi="olumsuz"))

# 8 · Z · D · Tip3c (varsayım, önce/sonra)
G[f"{T}_08"] = vg("SB.5.1.3_V21", bant={0: "Depremden hemen sonra", 1: "Yardımlar ulaştıktan sonra"})
S.append(Q("Görselde, depremde evi hasar gören bir ailenin depremden hemen sonraki ve yardımlar ulaştıktan sonraki durumu verilmiştir. Aileye çadır ve gıda kolisi, ülkenin dört bir yanından gönderilen yardımlarla ulaşmıştır.\n\nToplumda yardımlaşma ve dayanışma olmasaydı bu ailenin aşağıdaki durumlardan hangisiyle karşılaşması beklenirdi?",
           ["Ailenin evi daha kısa sürede yeniden yapılır, aile eski hayatına hemen dönerdi.", "Aile, ihtiyaç duyduğu çadır ve kolilerden daha fazlasına ulaşabilirdi.",
            "Aileye yardım eden kurumların ve gönüllülerin sayısı giderek artardı.", "Aile, barınma ve beslenme gibi temel ihtiyaçlarını karşılamakta zorlanırdı."], "D", "zor", "Tip3c", "uzun şıklı + varsayım", "resim", f"gorseller/{T}_08.svg", "c",
           "Afetlerde dayanışma, insanların temel ihtiyaçlarının karşılanmasını sağlar.", "Çadır ve koli yardımla gelmiştir. Dayanışma olmasaydı aile barınma ve beslenme sorunu yaşardı. Cevap D.",
           {"A": "Yardım olmadan iyileşme gecikir.", "B": "Yardım olmadan daha az destek olur.", "C": "Dayanışma yoksa yardım edenler de olmaz."}, kok_tipi="varsayım", cizim=cz("önce/sonra", "Hasarlı bina / çadır, koli, kamyon (V21)")))

# 9 · O · C · K13 (görüş değerlendirme)
G[f"{T}_09"] = balonlar([("Ece", "Yardım etmek için çok paramızın olması gerekmez. Zamanımızı ve emeğimizi de paylaşabiliriz.", dict(kiz=True, giysi=PAL[2])),
                         ("Can", "Yardımlaşma yalnızca büyüklerin işidir. Çocuklar bu konuda katkı sağlayamaz.", dict(giysi=PAL[0])),
                         ("Yusuf", "Yardım ettiğimiz kişinin onurunu kırmamaya dikkat etmeliyiz.", dict(giysi=PAL[1]))])
S.append(Q("Görselde, sosyal bilgiler dersinde yardımlaşma konusunda konuşan üç öğrencinin görüşleri verilmiştir.\n\nBu öğrencilerden hangilerinin görüşü yardımlaşma ve dayanışma ile ilgili doğru bir bilgi içermektedir?",
           ["Yalnız Ece", "Ece ve Can", "Ece ve Yusuf", "Can ve Yusuf"], "C", "orta", "K13", "görselli + görüş", "belge", f"gorseller/{T}_09.svg", "a",
           "Herkes zamanını, emeğini ve bilgisini paylaşarak yardımlaşmaya katkı sağlayabilir; yardım alanın onuru korunmalıdır.", "Ece emeğin de paylaşılabileceğini, Yusuf onurun korunmasını söyler; ikisi doğrudur. Çocuklar da katkı sağlayabilir, Can yanılır. Cevap C.",
           {"A": "Yusuf'un görüşü de doğrudur.", "B": "Can'ın görüşü yanlıştır.", "D": "Can'ın görüşü yanlıştır."}, cizim=cz("konuşma balonları", "Üç görüş", "kod (svg)")))

# 10 · O · A · Tip3b (belge çıkarım, görev panosu)
G[f"{T}_10"] = vg("SB.5.1.3_V20", zemin=True, bant={1: "Elif", 2: "Can",
                                                   3: ["KİTAP KAMPANYASI", "Elif: Afiş hazırlama", "Can: Kitapları sayma", "Ece: Kolileri bantlama", "Herkes: Kitap getirme"]})
S.append(Q("Görselde, öğretmenin kitap kampanyası için sınıfta hazırladığı görev panosu verilmiştir.\n\nBu panonun hazırlanmasının grup çalışmasına en önemli katkısı aşağıdakilerden hangisidir?",
           ["Her öğrencinin görevini bilmesini sağlayarak işlerin düzenli yürümesine yardım etmesi", "Kampanyanın yalnızca bir öğrenci tarafından yürütülmesini sağlaması",
            "Öğrencilerin kitap getirmesine gerek bırakmaması", "Kampanyanın süresini belirlemesi"], "A", "orta", "Tip3b", "görselli + belge", "belge", f"gorseller/{T}_10.svg", "c",
           "Görev paylaşımı, grup çalışmasında karışıklığı önler ve herkesin katkı sağlamasını kolaylaştırır.", "Panoda her öğrencinin görevi yazılıdır ve kitap getirme görevi herkese verilmiştir. Cevap A.",
           {"B": "Görevler birçok öğrenciye paylaştırılmıştır.", "C": "Herkesin kitap getirmesi istenmiştir.", "D": "Panoda süre bilgisi yoktur."}, cizim=cz("resim + pano", "Sınıfta görev panosu (V20)")))

# 11 · Z · A · Tip3k (uzun şıklı karar)
S.append(Q("Muhtar Ayten Hanım, mahallede yalnız yaşayan yaşlı komşuların kış aylarında alışveriş ve ilaç almakta zorlandığını fark etmiştir. Mahalledeki gençlerle bir toplantı yapmıştır.\n\nBu sorunu çözmek için aşağıdakilerden hangisi en uygun karardır?",
           ["Gönüllü gençlerden bir liste oluşturup her yaşlı komşuya bir gencin haftalık olarak yardım etmesini sağlamak",
            "Yaşlı komşulardan kış boyunca evlerinden hiç çıkmamalarını ve ihtiyaçlarını kendilerinin çözmelerini istemek",
            "Sorunun yalnızca yaşlı komşuların akrabalarını ilgilendirdiğini düşünüp mahallede herhangi bir çalışma yapmamak",
            "Gençlerin ilk hafta yaşlılara bir kez yardım etmesini ve ardından bu çalışmayı tamamen sona erdirmesini istemek"],
           "A", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "ç",
           "Kalıcı dayanışma, sorunu fark edip görevleri paylaşan ve sürekli olan çözümlerle sağlanır.", "Gönüllü listesi görevleri paylaştırır, haftalık yardım da desteğin sürekli olmasını sağlar. Cevap A.",
           {"B": "Sorunu çözmez, yaşlıları yalnız bırakır.", "C": "Dayanışma bütün toplumun sorumluluğudur.", "D": "Kış boyu süren sorun tek seferlik yardımla çözülmez."}))

# 12 · K · D · Tip2b (numaralı resim - kavram eşleştirme)
G[f"{T}_12"] = vg("SB.5.1.3_V18", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı resimlerde farklı yardımlaşma ve dayanışma örnekleri verilmiştir. 1. resimde bakkalda bir müşteri ihtiyaç sahibi biri için fazladan bir ekmeğin parasını ödemekte, 2. resimde köylüler bir komşunun evinin çatısını birlikte onarmak için toplanmaktadır.\n\nK: Afet bölgesine yardım ulaştırma\nL: Askıda ekmek\nM: İmece\nN: Sınıf kumbarasında para biriktirme\n\nResimler ile kavramlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-K, 2-M, 3-N, 4-L", "1-L, 2-N, 3-M, 4-K", "1-M, 2-L, 3-N, 4-K", "1-L, 2-M, 3-N, 4-K"], "D", "kolay", "Tip2b", "görselli + eşleştirme", "resim", f"gorseller/{T}_12.svg", "a",
           "Askıda ekmek ve imece geleneksel; kumbara ve afet yardımı da günümüzde yaygın dayanışma örnekleridir.", "1 bakkalda fazladan ödenen ekmek (L), 2 köylülerin toplanması (M), 3 sınıfta kumbara (N), 4 hasarlı bina ve yardım kamyonu (K). Cevap D.",
           {"A": "1. resim askıda ekmektir.", "B": "2 ve 3 yer değiştirmiştir.", "C": "1 ve 2 yer değiştirmiştir."}, cizim=cz("resim 2×2", "Askıda ekmek, imece, kumbara, afet (V18)")))

# 13 · O · D · Tip3f (problem, mantık)
S.append(Q("Ayşe, Can, Ece ve Yusuf, pazartesiden perşembeye kadar her gün biri olmak üzere huzurevindeki yaşlıları ziyaret edecektir. Her öğrenci yalnız bir gün gidecektir.\n• Can salı günü gidecektir.\n• Ayşe, Can'dan sonra gidecek ancak perşembe günü gitmeyecektir.\n• Yusuf pazartesi günü gitmeyecektir.\n\nBuna göre perşembe günü huzurevini ziyaret edecek öğrenci kimdir?",
           ["Ayşe", "Can", "Ece", "Yusuf"], "D", "orta", "Tip3f", "problem + bağlam", "metin", None, "c",
           "Grup çalışmasında görevlerin günlere paylaştırılması, dayanışmanın düzenli ve sürekli olmasını sağlar.", "Can salı, Ayşe çarşamba gider. Kalan pazartesi ve perşembedir; Yusuf pazartesi gitmeyeceği için perşembe gider, Ece pazartesi gider. Cevap D.",
           {"A": "Ayşe çarşamba gider.", "B": "Can salı gider.", "C": "Ece pazartesi gider."}))

# 14 · K · B · Tip3e (doğru yargı, görsel bağlam)
G[f"{T}_14"] = vg("SB.5.1.3_V22", bant={0: "Öğretmen", 1: "Ayşe", 2: "Yusuf"})
S.append(Q("Görselde, okulda kurulan oyuncak ve kitap bağış standı verilmiştir. Öğretmen öğrencilere \"Bağışlayacağımız oyuncakların ve kitapların temiz ve sağlam olmasına dikkat edelim.\" demiştir.\n\nÖğretmenin bu uyarısıyla ilgili aşağıdaki yargılardan hangisi doğrudur?",
           ["Bağışlar yalnızca yeni alınmış ürünlerden oluşmalıdır.", "Bağışlanan eşyaların kullanılabilir olması, yardım alanlara verilen değeri gösterir.",
            "Oyuncak bağışı yalnızca bayramlarda yapılabilir.", "Bağış standına yalnızca öğretmenler ürün getirebilir."], "B", "kolay", "Tip3e", "görselli + yargı", "resim", f"gorseller/{T}_14.svg", "e",
           "Yardımda verilen eşyanın kullanılabilir olması, yardım alana saygının göstergesidir.", "Temiz ve sağlam eşya, yardım alan çocukların onurunu korur ve işe yarar. Cevap B.",
           {"A": "Kullanılmış ama sağlam eşyalar da bağışlanabilir.", "C": "Bağış her zaman yapılabilir.", "D": "Öğrenciler de getirmektedir."}, cizim=cz("resim", "Oyuncak ve kitap bağış standı (V22)")))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
