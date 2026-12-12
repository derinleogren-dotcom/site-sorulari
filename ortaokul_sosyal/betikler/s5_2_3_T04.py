from s5_2_3_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V19", bant={0: "Görevli", 1: "Ali", 2: "Zeynep"})
S.append(Q("Görselde öğrencilerin bir görevliyle birlikte yamaçta yaptığı çalışma verilmiştir.\n\nBu çalışma en çok hangi afetin etkilerini azaltmaya yöneliktir?",
           ["Deprem", "Sel", "Heyelan", "Orman yangını"], "C", "kolay", "Tip4a", "görselli", "resim", f"gorseller/{T}_01.svg", "b",
           "Yamaçlara dikilen ağaçların kökleri toprağı tutar.", "Görselin sağında toprağı kaymış bir yamaç vardır; öğrenciler yamaca fidan dikmektedir. Fidanlar heyelan tehlikesini azaltır. Cevap C.",
           {"A": "Fidan dikimi depreme karşı bir önlem değildir.", "B": "Görselde dere ya da su baskını yoktur.", "D": "Ağaç dikmek yangını önlemez."}, cizim=cz("sahne", "Yamaçta fidan dikimi (V19)")))

G[f"{T}_02"] = vv("V20", bant={0: "Öğretmen", 1: "Emre", 2: "Elif", 3: ["Bu dere taşınca evler", "zarar gördü. Etkinliğimizde", "bunu anlatmalıyız."]})
S.append(Q("Görselde bir öğretmenin, farkındalık etkinliği planlamadan önce öğrencileriyle köylerindeki bir sel bölgesini incelediği an verilmiştir.\n\nBu incelemeden sonra öğrencilerin hazırlayacağı etkinlikte vermesi en uygun mesaj aşağıdakilerden hangisidir?",
           ["Dere yataklarına ve kenarlarına konut yapılmamalıdır.", "Deprem çantası her evde bulunmalıdır.", "Yamaçlara fidan dikilmelidir.", "Ormanda ateş yakılmamalıdır."], "A", "orta", "Tip4d", "görselli + bağlam", "konuşma", f"gorseller/{T}_02.svg", "a",
           "Farkındalık etkinliği, ilde görülen afet riskine göre planlanır.", "İncelenen yerde dere taşmış ve evler suyla dolmuştur. Bu yüzden en uygun mesaj dere yataklarına ev yapılmaması gerektiğidir. Cevap A.",
           {"B": "Deprem çantası bu durumla doğrudan ilgili değildir.", "C": "Fidan dikimi heyelan önlemidir.", "D": "Ateş yakmamak yangın önlemidir."}, cizim=cz("sahne", "Sel bölgesi incelemesi (V20)")))

G[f"{T}_03"] = vv("V01", bant={0: "Öğretmen", 1: "Emre", 2: "Elif", 3: "Can"})
S.append(Q("Görselde bir sınıfta yapılan deprem tatbikatı verilmiştir. Öğrenciler tatbikatta, deprem anında sıraların yanında çömelip başlarını ve enselerini korumayı (çök-kapan-tutun) çalışmaktadır.\n\nDeprem anında bu şekilde davranmanın nedeni aşağıdakilerden hangisidir?",
           ["Sınıftan daha hızlı çıkabilmek", "Öğretmenlerini daha iyi duyabilmek", "Sıraların yerinden oynamasını önlemek", "Düşebilecek eşyalardan zarar görmemek"], "D", "kolay", "Tip4b", "görselli + neden", "resim", f"gorseller/{T}_03.svg", "b",
           "Deprem anında baş ve ense korunarak yaralanma tehlikesi azaltılır.", "Sarsıntı sırasında tavandan ya da raflardan eşya düşebilir. Çömelip başı korumak yaralanmayı önler. Cevap D.",
           {"A": "Sarsıntı sırasında sınıftan çıkılmaz.", "B": "Bu davranış duymakla ilgili değildir.", "C": "Öğrenciler sıraları tutmaz, kendilerini korur."}, cizim=cz("sahne", "Deprem tatbikatı (V01)")))

G[f"{T}_04"] = vv("V03", isaret=N8)
S.append(Q("Görselde bir deprem çantası ve çevresinde numaralandırılmış nesneler verilmiştir. Ali, çantasına 1, 2, 4 ve 6 numaralı nesneleri koymuştur.\n\nAli'nin çantasına koyması gereken ve eksik kalan nesneler aşağıdakilerin hangisinde verilmiştir?",
           ["3 ve 5", "3 ve 7", "5 ve 8", "7 ve 8"], "A", "orta", "Tip2a", "görselli + eksik bulma", "resim", f"gorseller/{T}_04.svg", "a",
           "Deprem çantasında su, yiyecek, fener, pil, düdük ve ilk yardım malzemesi bulunur.", "Ali matarayı (1), feneri (2), pili (4) ve düdüğü (6) koymuştur. Eksik olan ilk yardım çantası (3) ve konservedir (5). Oyuncak araba (7) ve top (8) gerekli değildir. Cevap A.",
           {"B": "Oyuncak araba gerekli değildir.", "C": "Top gerekli değildir.", "D": "Bu nesneler çantaya konmaz."}, cizim=cz("düzenek", "Deprem çantası (V03)")))

G[f"{T}_05"] = vv("V05", bant={0: "1", 1: "2", 2: "3", 3: "4"}, bant_kalin=True)
S.append(Q("Görselde bir farkındalık etkinliğinin dört aşaması sırasıyla numaralandırılmıştır.\n\nBuna göre 2 numaralı aşamada yapılan çalışma aşağıdakilerden hangisi olabilir?",
           ["Etkinliğin hedef kitlesini belirlemek", "Afiş ve broşürleri boyayıp hazırlamak", "Sunumu velilerin önünde yapmak", "Anket sonuçlarını incelemek"], "B", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_05.svg", "b",
           "Plandan sonra etkinlikte kullanılacak araçlar hazırlanır.", "1. aşamada plan (kitap), 2. aşamada boya paleti ile hazırlık, 3. aşamada sahnede sunum, 4. aşamada panoda değerlendirme yapılır. Afiş ve broşür hazırlamak 2. aşamadır. Cevap B.",
           {"A": "Hedef kitle 1. aşamada belirlenir.", "C": "Sunum 3. aşamadır.", "D": "Anket sonuçları 4. aşamada incelenir."}, cizim=cz("akış", "Etkinlik aşamaları (V05)")))

G[f"{T}_06"] = vv("V07", isaret=N4, bant={0: "Deprem", 1: "Sel", 2: "Heyelan", 3: "Orman yangını"})
S.append(Q("Görselde bazı afetler numaralandırılmıştır.\n\nNumaralı afetlerden hangisi çoğunlukla insanların dikkatsiz davranışları sonucu başlar ve bu yüzden dikkatli davranılarak büyük ölçüde önlenebilir?",
           ["1", "2", "3", "4"], "D", "orta", "Tip3e", "görselli + karar", "resim", f"gorseller/{T}_06.svg", "a",
           "Orman yangınlarının büyük bölümü sönmemiş sigara, piknik ateşi ve çöp gibi insan kaynaklı nedenlerle çıkar.", "Deprem, sel ve heyelan doğal olaylardır; etkileri azaltılabilir ama olayın kendisi önlenemez. Orman yangınları çoğunlukla insan dikkatsizliğiyle başlar. Cevap D.",
           {"A": "Depremin oluşumu önlenemez.", "B": "Yağışlar ve taşkınlar doğal olaylardır.", "C": "Heyelanın etkileri azaltılabilir, ama genellikle doğal etkenlerle başlar."}, cizim=cz("2×2", "Afet türleri (V07)")))

G[f"{T}_07"] = vv("V15", bant={0: "Elif", 1: "Emre", 2: "Öğretmen"})
S.append(Q("Görselde Elif ve Emre'nin hazırladıkları deprem afişini okul bahçesindeki panoya astıkları an verilmiştir.\n\nAfişin sınıf yerine okul bahçesindeki panoya asılmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Afişin yağmurdan korunması", "Afişin daha kolay hazırlanması", "Afişin daha çok kişi tarafından görülmesi", "Afişin daha az malzemeyle yapılması"], "C", "kolay", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_07.svg", "b",
           "Farkındalık etkinliğinde amaç, bilgiyi hedef kitlenin büyük bölümüne ulaştırmaktır.", "Okul bahçesinden bütün öğrenciler, öğretmenler ve veliler geçer. Afiş orada daha çok kişiye ulaşır. Cevap C.",
           {"A": "Bahçe yağmurdan daha korunaklı değildir.", "B": "Asılacak yer, hazırlamayı kolaylaştırmaz.", "D": "Malzeme miktarı asılan yere bağlı değildir."}, cizim=cz("sahne", "Panoya afiş asma (V15)")))

G[f"{T}_08"] = vv("V21", isaret=N4, bant={0: "Afiş hazırlama", 1: "Tatbikat", 2: "Sunum", 3: "Fidan dikimi"})
S.append(Q("Görselde dört farkındalık etkinliği numaralandırılmıştır.\n\nNumaralı etkinliklerden hangisinde katılanlar, afet anında yapılacak davranışı kendileri uygulayarak öğrenir?",
           ["1", "2", "3", "4"], "B", "kolay", "Tip4c", "görselli + bağlam", "resim", f"gorseller/{T}_08.svg", "b",
           "Tatbikatlar, afet anında yapılacakları uygulayarak öğretir.", "Tatbikatta (2) öğrenci, deprem anındaki çök-kapan-tutun hareketini kendisi uygulamaktadır. Fidan dikimi afet öncesi önlemdir, afet anı davranışı değildir. Cevap B.",
           {"A": "Afiş bilgi verir, uygulama yaptırmaz.", "C": "Sunumda dinleyiciler uygulama yapmaz.", "D": "Fidan dikimi afet anında yapılan bir davranış değildir."}, cizim=cz("2×2", "Etkinlik türleri (V21)")))

G[f"{T}_09"] = tablo_svg(["Tarih", "Yapılacak iş"], [["1 Mart", "Plan hazırlanacak."], ["4 Mart", "Katılanlara değerlendirme anketi uygulanacak."], ["8 Mart", "Afişler okul panosuna asılacak."], ["12 Mart", "Okul salonunda sunum yapılacak."]], genis=[260, 740], ust="Etkinlik takvimi")
S.append(Q("Tabloda bir sınıfın deprem farkındalık etkinliği için hazırladığı takvim verilmiştir. Öğretmen takvimde bir sıralama hatası olduğunu söylemiştir.\n\nTakvimdeki hata aşağıdakilerden hangisidir?",
           ["Anketin, afiş ve sunumdan önce uygulanacak olması", "Planın ilk gün hazırlanacak olması", "Afişlerin okul panosuna asılacak olması", "Sunumun okul salonunda yapılacak olması"], "A", "orta", "Tip3d", "tablolu + düzeltme", "tablo", f"gorseller/{T}_09.svg", "c",
           "Değerlendirme, etkinlik uygulandıktan sonra yapılır.", "Değerlendirme anketi 4 Mart'ta, yani afiş ve sunumdan önce yazılmıştır. Etkinlik uygulanmadan değerlendirilemez. Cevap A.",
           {"B": "Plan ilk yapılmalıdır, bu doğrudur.", "C": "Afiş asmak doğru bir uygulamadır.", "D": "Sunumun salonda yapılması uygundur."}, cizim=cz("tablo", "Etkinlik takvimi", "kod (svg)")))

G[f"{T}_10"] = sutun_grafik("Tatbikatta binayı boşaltma süresi", ["1. tatbikat", "2. tatbikat", "3. tatbikat", "4. tatbikat"], [8, 6, 4, 3], eksen="Süre (dakika)", ymax=10, adim=2)
S.append(Q("Grafikte bir okulda yapılan dört deprem tatbikatında binanın boşaltılma süreleri verilmiştir.\n\nGrafiğe göre,\nI. Binanın boşaltılma süresi her tatbikatta kısalmıştır.\nII. 4. tatbikattaki süre, 1. tatbikattaki sürenin yarısından azdır.\nIII. Tatbikatlar, öğrencilerin binayı daha hızlı boşaltmasına katkı sağlamış olabilir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_10.svg", "c",
           "Tatbikatların tekrarlanması, afet anında yapılacakların öğrenilmesini sağlar.", "Süreler 8, 6, 4 ve 3 dakikadır; her seferinde kısalmıştır (I). 8'in yarısı 4'tür; 3 dakika 4'ten azdır (II). Süredeki azalma, tatbikatların öğrenmeye katkı sağladığını gösterir (III). Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de çıkarılabilir.", "C": "I de doğrudur."}, cizim=cz("sütun grafiği", "8-6-4-3", "kod (svg)")))

S.append(Q("Bir sınıf, depreme karşı farkındalık etkinliğini tamamladıktan sonra değerlendirme yapmıştır.\n\nDeğerlendirme aşamasının etkinliğe katkısı aşağıdakilerden hangisinde doğru verilmiştir?",
           ["Etkinlikte kullanılacak afiş ve broşürlerin boyutlarını ve renklerini önceden kesin olarak belirlemek", "Etkinliğin hangi gün, saat ve yerde yapılacağını okul idaresiyle birlikte kararlaştırmak", "Etkinliğin başarılı ve eksik yönlerini bularak sonraki etkinlikleri daha iyi hâle getirmek", "Etkinlikte hangi öğrencinin hangi görevi üstleneceğini bir liste hâlinde yazmak"], "C", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "c",
           "Değerlendirme, bir sonraki etkinliği geliştirmek için yol gösterir.", "Değerlendirmede etkinliğin hangi yönlerinin işe yaradığı, hangilerinin eksik kaldığı belirlenir; bu bilgi sonraki etkinlikleri geliştirir. Diğerleri plan aşamasının işleridir. Cevap C.",
           {"A": "Bu, plan ve hazırlık işidir.", "B": "Bu, plan aşamasının işidir.", "D": "Görev dağılımı plan aşamasındadır."}))

S.append(Q("Aşağıda bir okulda yapılan bazı çalışmalar verilmiştir:\n\nI. Sınıfta küçük öğrencilere deprem çantasının tanıtılması\nII. Okul bahçesinde futbol turnuvası düzenlenmesi\nIII. Mahallede sel tehlikesini anlatan broşürler dağıtılması\n\nBu çalışmalardan hangileri afetlerin etkilerini azaltmaya yönelik bir farkındalık etkinliğidir?",
           ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "b",
           "Farkındalık etkinlikleri, insanları afetlere karşı bilinçlendirmeyi amaçlar.", "Deprem çantasını tanıtmak (I) ve sel broşürü dağıtmak (III) afetlere karşı bilinçlendirir. Futbol turnuvası (II) afetlerle ilgili değildir. Cevap B.",
           {"A": "III de bir farkındalık etkinliğidir.", "C": "II afetlerle ilgili değildir.", "D": "II afetlerle ilgili değildir."}))

S.append(Q("Bir sınıf, mahalledeki huzurevinde yaşayan yaşlılar için deprem farkındalık etkinliği planlamaktadır.\n\nAşağıdakilerden hangisi bu hedef kitleye yönelik etkinlik için uygun DEĞİLDİR?",
           ["Uzun süre ayakta durmayı ve yürümeyi gerektiren bir gezi düzenlemek", "Büyük ve okunaklı yazılarla hazırlanmış broşürler kullanmak", "Bilgileri yavaş, açık ve anlaşılır bir dille anlatmak", "Etkinliği huzurevinin kendi salonunda yapmak"], "A", "orta", "Tip3a", "olumsuz + hedef kitle", "metin", None, "a",
           "Etkinlik, hedef kitlenin özelliklerine ve ihtiyaçlarına göre planlanır.", "Yaşlıların uzun süre ayakta durması ve yürümesi zor olabilir. Büyük yazı, açık anlatım ve yakın yer seçimi uygundur. Cevap A.",
           {"B": "Büyük yazı yaşlılar için uygundur.", "C": "Açık anlatım uygundur.", "D": "Yakın ve tanıdık yer uygundur."}, kok_tipi="olumsuz"))

S.append(Q("Elif'in ailesi beş katlı bir apartmanın üçüncü katında oturmaktadır. Sarsıntı sona erdikten sonra aile binadan çıkmaya karar vermiştir.\n\nAilenin bu durumda yapması gereken en doğru davranış aşağıdakilerden hangisidir?",
           ["Asansörle hızla aşağı inip evin önünde beklemek", "Eşyalarının hepsini toplayıp sonra binadan çıkmak", "Merdivenleri kullanarak çıkmak ve toplanma alanına gitmek", "Balkona çıkıp yardım gelmesini beklemek"], "C", "kolay", "Tip3h", "karar + bağlam", "metin", None, "b",
           "Depremden sonra asansör kullanılmaz; bina merdivenle boşaltılır ve toplanma alanına gidilir.", "Elektrik kesilebileceği için asansör kullanılmaz. Eşya toplamak zaman kaybettirir; balkon tehlikelidir. Merdivenle çıkıp toplanma alanına gitmek doğrudur. Cevap C.",
           {"A": "Asansör kullanılmaz; bina önü de güvenli değildir.", "B": "Eşya toplamak zaman kaybettirir.", "D": "Balkon tehlikeli olabilir."}))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
