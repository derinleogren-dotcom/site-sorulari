from s5_2_3_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V20", bant={0: "Öğretmen", 1: "Emre", 2: "Elif", 3: ["Bu bölgede yaşanan afeti", "inceleyelim, sonra", "etkinliğimizi planlayalım."]})
S.append(Q("Görselde bir öğretmenin öğrencileriyle yaşadıkları yerde yaptığı inceleme gezisi verilmiştir.\n\nÖğrencilerin planlayacağı farkındalık etkinliği en çok hangi afetle ilgili olmalıdır?",
           ["Deprem", "Sel", "Orman yangını", "Çığ"], "B", "kolay", "Tip4a", "görselli", "resim", f"gorseller/{T}_01.svg", "a",
           "Farkındalık etkinliği, yaşanılan yerde görülen afetlere göre planlanır.", "İncelenen yerde dere taşmış, yollar ve evlerin önü suyla dolmuştur. Bu, sel afetidir. Cevap B.",
           {"A": "Görselde yıkılmış bina yoktur.", "C": "Görselde yangın yoktur.", "D": "Görselde kar ve dağ yamacı yoktur."}, cizim=cz("sahne", "Sel bölgesi incelemesi (V20)")))

G[f"{T}_02"] = vv("V09")
S.append(Q("Görselde bir okulun, yangın farkındalık etkinliği için itfaiye görevlisini okula davet ettiği an verilmiştir.\n\nOkulun bu etkinliğe bir itfaiye görevlisini davet etmesinin en önemli yararı aşağıdakilerden hangisidir?",
           ["Bilgilerin konunun uzmanından doğru ve güvenilir biçimde öğrenilmesi", "Etkinliğin daha kısa sürede bitmesi", "Öğrencilerin hiçbir görev almaması", "Etkinlik için hiç malzeme gerekmemesi"], "A", "orta", "Tip3c", "görselli + yarar", "resim", f"gorseller/{T}_02.svg", "b",
           "Farkındalık etkinliklerinde konunun uzmanlarından yararlanmak bilgilerin doğruluğunu artırır.", "İtfaiye görevlileri yangınla mücadelede uzmandır. Onların anlatımı bilgilerin doğru ve güvenilir olmasını sağlar. Cevap A.",
           {"B": "Etkinliğin süresi bununla ilgili değildir.", "C": "Öğrencilerin görev alması önemlidir.", "D": "Sahnede yangın söndürücü gibi malzemeler vardır."}, cizim=cz("sahne", "İtfaiye sunumu (V09)")))

G[f"{T}_03"] = vv("V10", bant={0: "İtfaiyeci", 1: "Defne", 2: "Öğretmen", 3: "Can"})
S.append(Q("Görselde okul bahçesinde yapılan yangın söndürücü eğitimi verilmiştir. İtfaiyeci, Defne'ye küçük ateşi söndürücüyle söndürmeyi öğretmektedir.\n\nDefne'nin söndürücüyü kullanırken yapması gereken doğru davranış aşağıdakilerden hangisidir?",
           ["Söndürücüyü alevlerin en üst kısmına doğru sıkmak", "Ateşe çok yaklaşıp söndürücüyü tek eliyle tutmak", "Söndürücüyü alevin dibine, yani yanan maddeye doğru sıkmak", "Söndürücüyü ateşin üzerine fırlatmak"], "C", "orta", "Tip3h", "görselli + karar", "resim", f"gorseller/{T}_03.svg", "b",
           "Yangın söndürücü, alevin dibine yani yanan maddeye doğru sıkılır.", "Ateşi söndürmek için yanan madde söndürülmelidir. Bu yüzden söndürücü alevin üstüne değil dibine sıkılır. Cevap C.",
           {"A": "Alevin üstüne sıkmak ateşi söndürmez.", "B": "Ateşe çok yaklaşmak tehlikelidir.", "D": "Söndürücü fırlatılmaz."}, cizim=cz("sahne", "Söndürücü eğitimi (V10)")))

G[f"{T}_04"] = vv("V11")
S.append(Q("Bir farkındalık etkinliğinden sonra katılanlar görüşlerini panoya yapışkan notla bildirmiştir. Yeşil not 'Beğendim', sarı not 'Kısmen beğendim', kırmızı not 'Beğenmedim' anlamına gelmektedir.\n\nPanoya göre,\nI. Etkinliği beğenenler en kalabalık gruptur.\nII. Kısmen beğenenlerin sayısı, beğenmeyenlerin sayısının iki katıdır.\nIII. Etkinliği bütün katılanlar beğenmiştir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip5a", "öncüllü + görselli", "belge", f"gorseller/{T}_04.svg", "c",
           "Görüş panoları, etkinliğin değerlendirilmesinde kullanılır.", "Yeşil not 7, sarı 4, kırmızı 2'dir. Beğenenler en kalabalıktır (I). 4, 2'nin iki katıdır (II). 2 kişi beğenmemiştir; III yanlıştır. Cevap A.",
           {"B": "III yanlıştır.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("değerlendirme panosu", "7-4-2 (V11)")))

G[f"{T}_05"] = vv("V12", bant={0: "Planı yaz", 1: "Afişleri boya", 2: "Örnek çanta hazırla", 3: "Toplanma alanını gez", 4: "Okulda sunum yap", 5: "Görüş panosunu incele"})
S.append(Q("Görselde bir sınıfın farkındalık etkinliği için hazırladığı kontrol listesi verilmiştir. Tamamlanan adımlar işaretlenmiştir.\n\nSınıfın sıradaki işi ve bu işin ait olduğu aşama aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Planı yazmak", "Plan"], ["Okulda sunum yapmak", "Uygulama"], ["Görüş panosunu incelemek", "Uygulama"], ["Okulda sunum yapmak", "Değerlendirme"]], "B", "orta", "Tip3e", "görselli + kontrol listesi + sütunlu", "belge", f"gorseller/{T}_05.svg", "c",
           "Kontrol listesi, etkinliğin hangi aşamada olduğunu gösterir.", "İlk dört adım tamamlanmıştır; sıradaki iş 5. adım olan okulda sunum yapmaktır. Sunum, etkinliğin uygulama aşamasıdır. Cevap B.",
           {"A": "Plan yazılmıştır.", "C": "Görüş panosunu incelemek son adımdır ve değerlendirmedir.", "D": "Sunum değerlendirme değil uygulamadır."}, sutun=["Sıradaki iş", "Aşama"], cizim=cz("kontrol listesi", "6 adım (V12)")))

G[f"{T}_06"] = vv("V17", bant={0: "Zeynep", 1: "Ali", 2: "Elif", 3: "Can", 4: ["Evlerimizdeki dolapları", "ve kitaplıkları duvara", "sabitlemeliyiz."]})
S.append(Q("Görselde Zeynep'in sınıfta yaptığı sunumdan bir an verilmiştir.\n\nZeynep'in anlattığı önlem aşağıdakilerden hangisidir?",
           ["Deprem anında yapılacak bir davranış", "Depremden önce alınacak bir önlem", "Depremden sonra yapılacak bir davranış", "Sel anında yapılacak bir davranış"], "B", "kolay", "Tip3g", "görselli + sınıflandırma", "konuşma", f"gorseller/{T}_06.svg", "a",
           "Eşyaları sabitlemek depremden önce alınan bir önlemdir.", "Dolap ve kitaplıklar deprem olmadan önce duvara sabitlenir; böylece deprem sırasında devrilmezler. Cevap B.",
           {"A": "Deprem anında sabitleme yapılamaz.", "C": "Sabitleme depremden sonra işe yaramaz.", "D": "Bu önlem selle ilgili değildir."}, cizim=cz("sahne", "Sınıfta sunum (V17)")))

G[f"{T}_07"] = vv("V23", bant={0: "Görevli", 1: "Nine", 2: "Anne", 3: "Kerem", 4: ["Toplanma alanına giderken", "yaşlılarımıza ve çocuklara", "yardım edelim."]})
S.append(Q("Görselde belediye görevlisinin mahallede yaptığı bir bilgilendirme etkinliği verilmiştir.\n\nGörevlinin sözlerinde öne çıkan değer aşağıdakilerden hangisidir?",
           ["Bilimsellik", "Estetik", "Yardımlaşma", "Tasarruf"], "C", "kolay", "Tip4d", "görselli + değer", "konuşma", f"gorseller/{T}_07.svg", "b",
           "Afet anında ve sonrasında yardımlaşma hayat kurtarır.", "Görevli, toplanma alanına giderken yaşlılara ve çocuklara yardım edilmesini istemektedir. Bu, yardımlaşma değeridir. Cevap C.",
           {"A": "Sözlerde bilimsel bir yöntemden söz edilmez.", "B": "Sözler güzellikle ilgili değildir.", "D": "Sözler tasarrufla ilgili değildir."}, cizim=cz("sahne", "Mahallede bilgilendirme (V23)")))

G[f"{T}_08"] = vv("V18", bant={0: "Esnaf", 1: "Ayşe", 2: "Yusuf", 3: ["Broşürü okuyup komşularınızla", "da paylaşır mısınız?"]})
S.append(Q("Görselde Ayşe ve Yusuf'un mahallelerindeki esnafa sel broşürü verdiği an gösterilmiştir.\n\nAyşe'nin esnaftan broşürü komşularıyla paylaşmasını istemesinin amacı aşağıdakilerden hangisidir?",
           ["Broşürlerin daha hızlı bitmesini sağlamak", "Esnafın dükkânını süslemek", "Broşür hazırlamanın maliyetini artırmak", "Bilgilerin daha çok kişiye ulaşmasını sağlamak"], "D", "kolay", "Tip3j", "görselli + amaç", "konuşma", f"gorseller/{T}_08.svg", "b",
           "Farkındalık etkinliğinin amacı, bilgiyi olabildiğince çok kişiye ulaştırmaktır.", "Esnaf çok kişiyle karşılaşır. Broşürü paylaşırsa sel bilgileri daha çok kişiye ulaşır. Cevap D.",
           {"A": "Amaç broşürü bitirmek değildir.", "B": "Amaç süsleme değildir.", "C": "Paylaşmak maliyeti artırmaz."}, cizim=cz("sahne", "Broşür dağıtımı (V18)")))

G[f"{T}_09"] = vv("V19", bant={0: "Görevli", 1: "Ali", 2: "Zeynep"})
S.append(Q("Görselde öğrencilerin, toprak kayması yaşanan bir yamaçta yeni dikilen fidanları incelediği an verilmiştir.\n\nYamaca fidan dikilmesi heyelan tehlikesini aşağıdakilerin hangisiyle azaltır?",
           ["Ağaç köklerinin toprağı tutması", "Yamaçta yağışın hiç görülmemesi", "Yamaca daha çok ev yapılabilmesi", "Akarsuyun yönünün değişmesi"], "A", "kolay", "Tip4b", "görselli + neden", "resim", f"gorseller/{T}_09.svg", "b",
           "Bitki örtüsü toprağın kaymasını ve aşınmasını azaltır.", "Ağaçların kökleri toprağı bir arada tutar; bu da toprağın kaymasını zorlaştırır. Cevap A.",
           {"B": "Fidanlar yağışı engellemez.", "C": "Yamaçlara ev yapmak tehlikeyi artırır.", "D": "Fidanlar akarsuyun yönünü değiştirmez."}, cizim=cz("sahne", "Fidan dikimi (V19)")))

G[f"{T}_10"] = sutun_grafik("Sınıfların hedefe ulaşma oranı", ["5-A", "5-B", "5-C", "5-D"], [80, 100, 50, 70], eksen="Hedefe ulaşma (%)", ymax=100, adim=20)
S.append(Q("Dört sınıf farklı farkındalık etkinlikleri yapmış ve her sınıf kendine bir hedef belirlemiştir. Grafikte sınıfların hedeflerine ulaşma oranları verilmiştir.\n\nGrafiğe göre hedefine tam olarak ulaşan sınıf ve hedefinden en uzak kalan sınıf aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["5-A", "5-C"], ["5-B", "5-C"], ["5-B", "5-D"], ["5-D", "5-A"]], "B", "orta", "Tip5b", "grafikli + karşılaştırma + sütunlu", "grafik", f"gorseller/{T}_10.svg", "c",
           "Değerlendirmede etkinliğin sonucu, başlangıçta belirlenen hedefle karşılaştırılır.", "5-B'nin oranı %100'dür; hedefine tam ulaşmıştır. En düşük oran %50 ile 5-C'dedir; hedefinden en uzak kalan odur. Cevap B.",
           {"A": "5-A hedefe tam ulaşamamıştır.", "C": "En uzak kalan 5-C'dir.", "D": "5-D hedefe tam ulaşamamıştır."}, sutun=["Tam ulaşan", "En uzak kalan"], cizim=cz("sütun grafiği", "80-100-50-70", "kod (svg)")))

S.append(Q("Bir sınıfın deprem farkındalık etkinliğinde yaptığı bazı çalışmalar şunlardır:\n\nI. Okul çevresindeki evlere broşür dağıtıldı.\nII. Anket sonuçları sınıfta incelendi.\nIII. Okulda deprem tatbikatı yapıldı.\n\nBu çalışmalardan hangileri etkinliğin uygulama aşamasında yapılmıştır?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "b",
           "Uygulama aşamasında plan hayata geçirilir; değerlendirmede sonuçlar incelenir.", "Broşür dağıtmak (I) ve tatbikat yapmak (III) uygulamadır. Anket sonuçlarını incelemek (II) değerlendirmedir. Cevap C.",
           {"A": "III de uygulamadır.", "B": "II değerlendirmedir.", "D": "II değerlendirmedir."}))

S.append(Q("Bir sınıf, velilere yönelik deprem sunumunu tamamlamıştır. Değerlendirme formlarında velilerin çoğu, bilgilerin çok hızlı anlatıldığını ve bazı kavramları anlamadıklarını yazmıştır.\n\nSınıfın bir sonraki sunumda bu sorunu gidermek için yapması en uygun olan çalışma aşağıdakilerden hangisidir?",
           ["Sunumu daha büyük bir salonda yapıp daha çok veliyi davet etmek", "Sunumun konusunu değiştirerek selle ilgili bilgiler anlatmak", "Sunumda kullanılan afişlerin renklerini değiştirmek", "Bilgileri daha yavaş anlatıp kavramları örneklerle açıklamak"], "D", "orta", "Tip3f", "uzun şıklı + problem", "metin", None, "c",
           "Değerlendirmede belirlenen eksikler bir sonraki etkinlikte giderilir.", "Sorun anlatımın hızı ve kavramların anlaşılmamasıdır. Daha yavaş anlatmak ve örnek vermek bu sorunu çözer. Cevap D.",
           {"A": "Salonun büyüklüğü sorunu çözmez.", "B": "Konu değiştirmek sorunu çözmez.", "C": "Afiş renkleri anlatım hızını etkilemez."}))

S.append(Q("Yamaçlarda kurulu bir köyde heyelan tehlikesine karşı farkındalık etkinliği düzenlenecektir.\n\nAşağıdakilerden hangisi bu etkinlikte verilecek doğru bir mesaj OLAMAZ?",
           ["Yamaçlardaki ağaçlar kesilmemelidir.", "Yamaçların eteğinde biriken toprak ve kayalar yetkililere bildirilmelidir.", "Yamaçlardaki ağaçlar kesilerek yerine ev yapılmalıdır.", "Çıplak yamaçlar ağaçlandırılmalıdır."], "C", "kolay", "Tip3a", "olumsuz + bağlam", "metin", None, "b",
           "Ağaçların kesilmesi ve yamaçlara yapılaşma heyelan tehlikesini artırır.", "Ağaçları kesip ev yapmak toprağın tutunmasını azaltır ve heyelan riskini artırır. Diğerleri doğru mesajlardır. Cevap C.",
           {"A": "Bu doğru bir mesajdır.", "B": "Belirtileri bildirmek doğrudur.", "D": "Ağaçlandırma doğru bir önlemdir."}, kok_tipi="olumsuz"))

S.append(Q("Bir farkındalık etkinliğinin aşamaları ve bu aşamalarda yapılan çalışmalar eşleştirilecektir.\n\nAşamalar: 1. Planlama  2. Uygulama  3. Değerlendirme\nÇalışmalar: a) Katılanlara ne öğrendiklerini sormak  b) Etkinliğin amacını ve hedef kitlesini belirlemek  c) Mahallede tatbikat düzenlemek\n\nEşleştirme aşağıdakilerin hangisinde doğru verilmiştir?",
           ["1-a, 2-b, 3-c", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-b, 2-c, 3-a"], "D", "orta", "Tip2a", "eşleştirme + bağlam", "metin", None, "a",
           "Bir etkinlik planlama, uygulama ve değerlendirme aşamalarıyla yürütülür.", "Amaç ve hedef kitleyi belirlemek planlamadır (1-b). Tatbikat düzenlemek uygulamadır (2-c). Ne öğrenildiğini sormak değerlendirmedir (3-a). Cevap D.",
           {"A": "Planlama a ile eşleşmez.", "B": "Planlama c ile eşleşmez.", "C": "Uygulama a ile eşleşmez."}))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
