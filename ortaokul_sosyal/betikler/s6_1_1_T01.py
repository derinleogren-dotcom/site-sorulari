from s6_1_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", bant=EVRE)
S.append(Q("Görsel, bir insanın hayat evrelerini ve her evreyi simgeleyen birer nesneyi göstermektedir.\n\nGörselden çıkarılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["İnsanın dâhil olduğu gruplar ve rolleri hayatı boyunca değişebilir.", "İnsan hayatı boyunca yalnızca bir grubun üyesi olarak kalır.", "İnsanın rolleri çocukluktan yaşlılığa kadar hiç değişmez.", "Yaşlılık evresinde insan hiçbir gruba dâhil olmaz."], "A", "kolay", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_01.svg", "d",
           "Kişinin grupları ve rolleri hayat evrelerine göre değişir.", "Oyuncak, okul çantası, kitaplar ve satranç farklı evrelerdeki farklı grup ve rolleri simgeler: çocuk, öğrenci, çalışan, emekli. Bu, rollerin hayat boyunca değiştiğini gösterir. Cevap A.",
           {"B": "Her evrede farklı gruplara dâhil olunur.", "C": "Nesneler her evrede farklı roller olduğunu gösterir.", "D": "Yaşlılar da aile, arkadaş ve mahalle gruplarına dâhildir."}, cizim=cz("zaman şeridi", "Hayat evreleri (V01)")))

G[f"{T}_02"] = vv("V02", bant={0: "Eylül", 1: "Ekim"})
S.append(Q("Görselde Ali'nin eylül ve ekim aylarında sınıfındaki durumu gösterilmiştir. Ekim ayındaki görselde Ali'nin yakasında sınıf başkanı rozeti vardır.\n\nAli'nin sınıf grubundaki rolüyle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Öğrencilik rolü sona ermiş, yerine başkanlık gelmiştir.", "Öğrencilik rolüne sınıf başkanlığı rolü eklenmiştir.", "Sınıfından ayrılarak başka bir gruba geçmiştir.", "Sınıftaki rolü değişmemiş, ailedeki rolü değişmiştir."], "B", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "c",
           "Aynı grupta kişinin rolleri zamanla değişebilir ve yeni roller eklenebilir.", "Ali ekimde de aynı sınıftadır ve öğrencidir; rozet, buna sınıf başkanlığı rolünün eklendiğini gösterir. Cevap B.",
           {"A": "Sınıf başkanı da öğrencidir.", "C": "İki görselde de aynı sınıftadır.", "D": "Görselde aile hakkında bilgi yoktur; değişen sınıftaki rolüdür."}, cizim=cz("önce/sonra", "Ali öğrenci → sınıf başkanı (V02)")))

G[f"{T}_03"] = vv("V06", isaret=N6)
S.append(Q("Görselde altı meslek grubundan birer kişi numaralandırılmıştır. Can, \"Büyüyünce yangınlarda ve afetlerde insanların hayatını kurtaran bir meslek grubunda çalışmak istiyorum.\" demiştir.\n\nCan'ın gelecekte dâhil olmak istediği meslek grubu kaç numarayla gösterilmiştir?",
           ["2", "3", "4", "5"], "D", "kolay", "Tip4b", "görselli + eşleştirme", "resim", f"gorseller/{T}_03.svg", "ç",
           "Kişi gelecekte meslek gruplarına dâhil olarak yeni roller üstlenir.", "Kırmızı-sarı koruyucu kıyafetli ve kasklı 5 numaralı kişi itfaiyecidir; itfaiyeciler yangın ve afetlerde insanları kurtarır. Cevap D.",
           {"A": "2 numara laboratuvar önlüklü bilim insanıdır.", "B": "3 numara öğretmendir.", "C": "4 numara çiftçidir."}, cizim=cz("kartlar", "Altı meslek (V06)")))

S.append(Q("Zeynep'in önümüzdeki yıllarda yaşayabileceği bazı durumlar şunlardır:\n\nI. Üniversiteyi kazanarak bir üniversitenin öğrencisi olması\nII. Kardeşinin doğmasıyla abla olması\nIII. Başka bir mahalleye taşınarak yeni bir mahallenin sakini olması\n\nBu durumlardan hangileri Zeynep'in dâhil olduğu grupların ya da rollerinin değişmesine örnektir?",
           ["Yalnız I", "I ve II", "I, II ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + varsayım", "metin", None, "a",
           "Eğitim, aileye yeni üye katılması ve taşınma kişinin grup ve rollerini değiştirir.", "I'de yeni bir gruba (üniversite), II'de aile içinde yeni bir role (abla), III'te yeni bir gruba (yeni mahalle) dâhil olur. Hepsi değişime örnektir. Cevap C.",
           {"A": "II ve III de değişime örnektir.", "B": "Taşınma da yeni bir gruba dâhil olmaktır.", "D": "Üniversiteye başlamak da yeni bir gruptur."}))

G[f"{T}_05"] = tablo_svg(["Grup", "25 yıl önce", "Bugün"], [["Aile", "Kız evlat", "Kız evlat, anne"], ["Okul", "Öğrenci", "Öğretmen"], ["Spor kulübü", "Voleybolcu", "—"], ["Mahalle", "Komşu", "Komşu, muhtar"]], genis=[280, 340, 380], ust="Ayşe Hanım'ın rolleri")
S.append(Q("Tabloda Ayşe Hanım'ın 25 yıl önceki ve bugünkü bazı grupları ile rolleri verilmiştir.\n\nTabloya göre Ayşe Hanım'ın aşağıdaki rollerinden hangisi 25 yıl içinde değişmeden sürmüştür?",
           ["Öğrenci", "Kız evlat", "Voleybolcu", "Muhtar"], "B", "orta", "Tip5c", "tablolu + karşılaştırma", "tablo", f"gorseller/{T}_05.svg", "c",
           "Bazı roller (evlat olmak gibi) hayat boyu sürer, bazıları değişir ya da sona erer.", "Aile satırında kız evlat rolü iki sütunda da vardır. Öğrencilik öğretmenliğe dönüşmüş, voleybolculuk bitmiş, muhtarlık yeni eklenmiştir. Cevap B.",
           {"A": "Okulda artık öğretmendir.", "C": "Spor kulübündeki rolü sona ermiştir.", "D": "Muhtarlık bugün eklenen yeni bir roldür."}, cizim=cz("tablo", "25 yıl önce – bugün", "kod (svg)")))

G[f"{T}_06"] = vv("V08", isaret=N4)
S.append(Q("Görseldeki numaralı fotoğraflar bir ailenin yıllar içindeki hâlini sırasıyla göstermektedir.\n\n3 numaralı fotoğraftan 4 numaralı fotoğrafa geçerken ailenin yapısında meydana gelen değişiklik aşağıdakilerden hangisidir?",
           ["Dedenin katılmasıyla aile geniş aileye dönüşmüştür.", "İkinci çocuğun doğmasıyla aile kalabalıklaşmıştır.", "Çocuklar büyüyerek aileden ayrılmıştır.", "Anne ve baba ilk kez bir aile kurmuştur."], "A", "orta", "Tip3e", "görselli + değişim", "resim", f"gorseller/{T}_06.svg", "c",
           "Aileye yeni üyelerin katılması aile yapısını ve aile içindeki rolleri değiştirir.", "4 numaralı fotoğrafta aileye dede katılmıştır. Anne, baba ve çocukların yanında büyükanne ya da büyükbabanın yaşadığı aileye geniş aile denir. Cevap A.",
           {"B": "İkinci çocuk 2'den 3'e geçerken gelmiştir.", "C": "Çocuklar hâlâ ailededir.", "D": "Aile 1 numaralı fotoğrafta kurulmuştur."}, cizim=cz("4 fotoğraf", "Ailenin değişimi (V08)")))

G[f"{T}_07"] = sutun_grafik("Bir insanın dâhil olduğu grup sayısı", ["6 yaş", "12 yaş", "35 yaş", "70 yaş"], [2, 5, 6, 4], eksen="Grup sayısı", ymax=8, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir insanın farklı yaşlarda dâhil olduğu grup sayısı verilmiştir.\n\nGrafiğe göre art arda gelen iki ölçüm arasında grup sayısındaki en büyük artış hangisinde olmuştur?",
           ["12 ile 35 yaş arası", "35 ile 70 yaş arası", "6 ile 12 yaş arası", "Hiçbir ölçüm arasında artış yoktur"], "C", "zor", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_07.svg", "c",
           "Okul çağıyla birlikte kişinin dâhil olduğu grup sayısı hızla artar.", "Artışlar: 6→12 yaş 3 grup, 12→35 yaş 1 grup; 35→70 yaş arasında 2 grup azalmıştır. En büyük ardışık artış 6 ile 12 yaş arasındadır. Cevap C.",
           {"A": "Bu aralıkta yalnızca 1 grup artmıştır.", "B": "Bu aralıkta grup sayısı azalmıştır.", "D": "6 ile 12 ve 12 ile 35 yaş arasında artış vardır."}, cizim=cz("sütun grafiği", "2-5-6-4", "kod (svg)")))

S.append(Q("Kişinin dâhil olduğu gruplar ve rolleri zaman içinde değişebilir.\n\nAşağıdakilerden hangisi bir kişinin rolünün zaman içinde değişmesine örnek DEĞİLDİR?",
           ["Öğrenciyken öğretmen olan Elif Hanım'ın okula öğretmen olarak dönmesi", "Kardeşi doğan Can'ın ağabey olması", "Emekli olan Hasan Bey'in iş yerindeki görevinden ayrılması", "Emre'nin her sabah okula yürüyerek gitmesi"], "D", "kolay", "Tip3a", "olumsuz + örnek", "metin", None, "b",
           "Rol, kişinin grup içindeki yeri ve bu yerin getirdiği sorumluluklardır.", "Okula yürüyerek gitmek bir alışkanlıktır; Emre'nin herhangi bir gruptaki rolünde değişiklik yoktur. Diğerlerinde yeni bir rol kazanılmış ya da bir rol bırakılmıştır. Cevap D.",
           {"A": "Öğrencilikten öğretmenliğe geçmiştir.", "B": "Ağabeylik yeni bir roldür.", "C": "Çalışan rolü sona ermiştir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = vv("V12", isaret=N4, bant={0: "Aile", 1: "Okul", 2: "Futbol takımı", 3: "İzci grubu"})
S.append(Q("Görselde Emre'nin dâhil olduğu dört grup numaralandırılmıştır.\n\nEmre bu gruplardan hangisine doğuştan dâhil olmuştur?",
           ["Aile", "Okul", "Futbol takımı", "İzci grubu"], "A", "kolay", "Tip4c", "görselli + sınıflama", "resim", f"gorseller/{T}_09.svg", "b",
           "Aile grubuna doğuştan dâhil olunur; diğer gruplara sonradan katılınır.", "Kişi aileye doğduğu anda dâhil olur. Okula belli bir yaşta başlanır; futbol takımına ve izci grubuna isteğe bağlı olarak sonradan katılınır. Cevap A.",
           {"B": "Okula belli bir yaşta başlanır.", "C": "Futbol takımına sonradan ve isteğe bağlı katılınır.", "D": "İzci grubuna sonradan ve isteğe bağlı katılınır."}, cizim=cz("2×2", "Emre'nin grupları (V12)")))

G[f"{T}_10"] = vv("V09", bant={0: ["Öğretmendim,", "şimdi emekliyim."], 1: ["Öğrenciydim,", "şimdi mühendisim."], 2: ["Öğrenciyim,", "doktor olacağım."]})
S.append(Q("Görselde bir ailenin dede, baba ve çocuk olmak üzere üç kuşağının konuşmaları verilmiştir. Dede torunlarına masal okumaktadır; baba iki çocuk babasıdır.\n\nÜç konuşmada ortak olarak vurgulanan düşünce aşağıdakilerden hangisidir?",
           ["Ailede herkesin rolü aynıdır.", "Meslek seçimi aile tarafından yapılır.", "Kişinin rolleri hayatı boyunca değişir.", "Öğrencilik hayat boyu süren bir roldür."], "C", "orta", "Tip3h", "görselli + ortak düşünce", "resim", f"gorseller/{T}_10.svg", "d",
           "Rollerin değişmesi her kuşakta görülür.", "Dede öğretmenlikten emekliliğe, baba öğrencilikten mühendisliğe ve babalığa geçmiş; çocuk da öğrencilikten doktorluğa geçmeyi düşünmektedir. Hepsi rollerin zamanla değiştiğini anlatır. Cevap C.",
           {"A": "Her biri farklı roller anlatmaktadır.", "B": "Meslek seçiminin aileyle ilgisinden söz edilmez.", "D": "Dede ve baba artık öğrenci değildir."}, cizim=cz("görüş balonları", "Üç kuşak (V09)")))

S.append(Q("Elif ve ailesi, babasının işi nedeniyle yaz tatilinde başka bir şehre taşınacaktır.\n\nBu taşınmanın ardından Elif'in yaşaması en olası durum aşağıdakilerden hangisidir?",
           ["Ailesindeki kız evlat rolü sona erer.", "Yeni bir okulun ve sınıfın öğrencisi olur.", "Hiçbir yeni gruba dâhil olamaz.", "Eski arkadaşlarıyla tüm bağı ortadan kalkar."], "B", "kolay", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Taşınma, kişinin bazı gruplarını değiştirir; aile gibi gruplar sürer.", "Taşınan Elif yeni bir okula kaydolur ve yeni bir sınıfın öğrencisi olur. Ailesindeki rolü sürer; eski arkadaşlarıyla da iletişimini sürdürebilir. Cevap B.",
           {"A": "Aile rolleri taşınmayla değişmez.", "C": "Yeni okul, mahalle gibi gruplara katılır.", "D": "Bağ zayıflayabilir ama \"tüm bağ\" kesin bir yargıdır; iletişim sürebilir."}))

G[f"{T}_12"] = kartlar([("1", "Torun sahibi oldu.", {}), ("2", "İlkokula başladı.", {}), ("3", "Öğretmen olarak işe başladı.", {}), ("4", "Üniversiteden mezun oldu.", {})], sutun=2, numara=False, baslik="Ayten Hanım'ın hayatından olaylar")
S.append(Q("Görseldeki kartlarda Ayten Hanım'ın hayatından dört olay karışık sırayla verilmiştir.\n\nBu olayların yaşanma sırası aşağıdakilerden hangisidir?",
           ["4 - 2 - 3 - 1", "2 - 3 - 4 - 1", "2 - 4 - 1 - 3", "2 - 4 - 3 - 1"], "D", "orta", "Tip3i", "görselli + sıralama", "kart", f"gorseller/{T}_12.svg", "c",
           "Roller hayat evrelerine göre sırayla kazanılır.", "Önce ilkokula başlar (2), üniversiteyi bitirir (4), öğretmen olur (3) ve yıllar sonra torun sahibi olur (1). Cevap D.",
           {"A": "Üniversite ilkokuldan sonra gelir.", "B": "Öğretmen olmak için önce üniversite bitirilir.", "C": "Torun sahibi olmak işe başlamaktan sonra gelir."}, cizim=cz("kartlar", "Dört olay", "kod (svg)")))

S.append(Q("Aşağıda bazı olaylar ve bu olaylarla kazanılan roller verilmiştir.\n\n1. Kardeşin doğması\n2. Bir işe başlamak\n3. Çalışma hayatını bitirmek\n4. Evlenmek\n\na) Emekli\nb) Eş\nc) Abla ya da ağabey\nd) Çalışan\n\nOlaylar ile kazanılan roller aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-b, 2-d, 3-a, 4-c", "1-d, 2-c, 3-a, 4-b"], "A", "kolay", "Tip2c", "eşleştirme", "metin", None, "b",
           "Hayattaki olaylar kişiye yeni roller kazandırır.", "Kardeşin doğmasıyla abla/ağabey (c), işe başlamakla çalışan (d), çalışma hayatını bitirmekle emekli (a), evlenmekle eş (b) olunur. Cevap A.",
           {"B": "Çalışan ile emekli yer değiştirmiş.", "C": "Eş ile abla/ağabey yer değiştirmiş.", "D": "Abla/ağabey ile çalışan yer değiştirmiş."}))

S.append(Q("Hakan Bey gençliğinde bir futbol kulübünde oyuncuydu. Futbolu bıraktıktan sonra aynı kulüpte önce alt yaş takımlarının antrenörü, birkaç yıl sonra da kulübün teknik direktörü oldu. Hakan Bey bugün hâlâ bu kulüpte çalışmaktadır.\n\nHakan Bey'in hayatından çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Kişi bir grupta yalnızca tek bir rolü hayat boyu üstlenebilir.", "Kişi bir gruptaki rolü değişince gruptan da ayrılmak zorundadır.", "Kişi bir gruptan ayrılmadan da o gruptaki rolü değişebilir.", "Spor kulüplerinde roller hiçbir zaman zamanla değişmez."], "C", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Aynı grupta kalarak farklı rollere geçilebilir.", "Hakan Bey yıllarca aynı kulüpte kalmış, ama rolü oyunculuktan antrenörlüğe, sonra teknik direktörlüğe değişmiştir. Cevap C.",
           {"A": "Aynı kulüpte üç farklı rol üstlenmiştir.", "B": "Rolü değişmiş ama kulüpte kalmıştır.", "D": "Hakan Bey'in rolleri zamanla değişmiştir."}))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
