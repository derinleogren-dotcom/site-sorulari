from s6_2_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V04", isaret=N(4))
S.append(Q("Görseldeki numaralı panellerde farklı doğal ortamlar ve bu ortamlardaki insan etkinlikleri gösterilmiştir.\n\nPanel numarası, doğal ortam ve ekonomik faaliyet eşleştirmelerinden hangisi doğrudur?",
           ["3 · Kıyı · Deniz taşımacılığı", "1 · Düz ova · Sanayi", "2 · Dağlık alan · Deniz taşımacılığı", "4 · Kıyı · Tahıl tarımı"], "A", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_01.svg", "b",
           "Doğal ortamın sunduğu olanaklar ekonomik faaliyetleri belirler.", "3 numaralı panelde kıyıda bir yük gemisi vardır; kıyılar deniz taşımacılığına uygundur. Cevap A.",
           {"B": "1 numaralı panel engebeli alan ve hayvancılığı gösterir.", "C": "2 numaralı panel ovada tahıl tarımını gösterir.", "D": "4 numaralı panel şehir ve sanayiyi gösterir."}, cizim=cz("2x2 panel", "Doğal ortam-ekonomik faaliyet (V04)")))

G[f"{T}_02"] = vv("V02", bant={0: "Alçak", 1: "Orta yükselti", 2: "Yüksek"})
S.append(Q("Haritada Türkiye'nin yükselti basamakları renklerle gösterilmiştir.\n\nHaritaya göre aşağıdakilerden hangisi söylenebilir?",
           ["Kıyılar genellikle alçak, Doğu Anadolu ise yüksektir.", "Türkiye'nin her yerinde yükselti aynıdır.", "Yükselti genel olarak batıdan doğuya doğru azalır.", "İç Anadolu, kıyı bölgelerinden daha alçaktır."], "A", "kolay", "Tip4c", "görselli + harita", "harita", f"gorseller/{T}_02.svg", "a",
           "Türkiye'de yükselti genel olarak batıdan doğuya doğru artar.", "Kıyılar yeşil (alçak), İç Anadolu sarı (orta), Doğu Anadolu kahverengi (yüksek) gösterilmiştir. Cevap A.",
           {"B": "Haritada üç farklı yükselti basamağı vardır.", "C": "Yükselti batıdan doğuya artar.", "D": "İç Anadolu kıyılardan yüksektir."}, cizim=cz("harita", "Yükselti basamakları (V02)")))

G[f"{T}_03"] = vv("V06", bant={**V06B, 9: "", 10: ""}, kutu=[(990, 66, 160, 44, "2300 mm", True, 32), (1170, 373, 160, 44, "1100 mm", True, 32), (1350, 573, 160, 44, "320 mm", True, 32)])
S.append(Q("Görseldeki haritada Rize (yeşil), Antalya (turuncu) ve Konya (sarı) gösterilmiş, grafikte bu illerin yaklaşık yıllık yağış miktarları (mm) verilmiştir. Çay bitkisi bol ve her mevsime dağılmış yağış ister.\n\nÇay tarımı için en uygun il ve nedeni aşağıdakilerin hangisinde verilmiştir?",
           ["Rize · Yıllık yağışın en fazla olması", "Konya · Yıllık yağışın en az olması", "Antalya · Yağışın Rize'den fazla olması", "Konya · Yağışın Antalya'dan fazla olması"], "A", "orta", "Tip5c", "grafikli + yorum", "grafik", f"gorseller/{T}_03.svg", "b",
           "Tarım ürünlerinin yetiştiği yerler yağış koşullarına bağlıdır.", "Grafikte en yüksek sütun Rize'ye aittir (yaklaşık 2300 mm). Bol yağış çay tarımına uygundur. Cevap A.",
           {"B": "Konya en az yağışı alır; çay için uygun değildir.", "C": "Antalya'nın yağışı Rize'den azdır.", "D": "Konya'nın yağışı Antalya'dan azdır."}, cizim=cz("harita + sütun", "Yağış karşılaştırması (V06)")))

G[f"{T}_04"] = vv("V10", isaret={0: "1", 1: "2"}, bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde bir vadinin baraj yapılmadan önceki (1) ve sonraki (2) hâli gösterilmiştir.\n\nBu değişiklikle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["İnsanlar doğal çevreyi değiştirerek elektrik üretmiştir.", "Vadideki akarsu kendiliğinden bir göle dönüşmüştür.", "Baraj yapılması doğal çevreyi hiç etkilememiştir.", "Vadide doğal çevre ögesi olarak enerji hattı oluşmuştur."], "A", "orta", "Tip3e", "görselli + kavram", "resim", f"gorseller/{T}_04.svg", "b",
           "İnsanlar ihtiyaçları için doğal çevreyi değiştirebilir.", "2. görselde akarsuyun önüne baraj yapılmış, baraj gölü oluşmuş ve enerji hatları kurulmuştur. İnsanlar doğal çevreyi değiştirerek elektrik üretmiştir. Cevap A.",
           {"B": "Göl, barajın yapılmasıyla oluşmuştur.", "C": "Vadide göl oluşmuş, doğal çevre değişmiştir.", "D": "Enerji hattı insan yapımıdır; beşerî çevre ögesidir."}, cizim=cz("önce-sonra", "Baraj (V10)")))

G[f"{T}_05"] = vv("V11", bant=V11B, kutu=[(1350, 232, 220, 50, "Şehir", True, 38), (1350, 502, 220, 50, "Köy", True, 38)])
S.append(Q("Grafikte Türkiye'de şehirlerde (turuncu) ve köylerde (yeşil) yaşayanların toplam nüfus içindeki yaklaşık oranları gösterilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Şehirlerde yaşayanların oranı 1950'den 2023'e sürekli artmıştır.", "1950 yılında nüfusun çoğu şehirlerde yaşamaktaydı.", "Köylerde yaşayanların oranı sürekli artmıştır.", "2000 yılında köy ve şehir nüfusu oranları eşittir."], "A", "kolay", "Tip5d", "grafikli + karşılaştırma", "grafik", f"gorseller/{T}_05.svg", "a",
           "Türkiye'de zamanla köylerden şehirlere göç olmuş, şehir nüfusu artmıştır.", "Turuncu bölüm 1950'de yaklaşık %25, 2000'de %65, 2023'te %93'tür; sürekli artmıştır. Cevap A.",
           {"B": "1950'de şehirde yaşayanlar yaklaşık %25'tir; çoğunluk köydedir.", "C": "Yeşil bölüm sürekli küçülmüştür.", "D": "2000'de şehir oranı yaklaşık %65'tir; eşit değildir."}, cizim=cz("yığılmış sütun", "Şehir-köy nüfusu (V11)")))

G[f"{T}_06"] = kavram("Doğu Karadeniz", [("İklim", "Her mevsim yağışlı"), ("Bitki örtüsü", "Ormanlar"), ("Tarım", "?"), ("Yerleşme", "Dağınık")])
S.append(Q("Görseldeki kavram haritasında Doğu Karadeniz'in bazı doğal ve beşerî özellikleri verilmiştir. \"Tarım\" dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Çay ve fındık", "Buğday ve arpa", "Turunçgil ve muz", "Pamuk ve zeytin"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_06.svg", "b",
           "Her mevsim yağışlı iklim çay ve fındık tarımına uygundur.", "Doğu Karadeniz'de her mevsim yağış görülür; bu iklimde çay ve fındık yetişir. Cevap A.",
           {"B": "Buğday ve arpa kurak iç bölgelerde yaygındır.", "C": "Turunçgil ve muz Akdeniz kıyılarında yetişir.", "D": "Pamuk ve zeytin Ege ve Akdeniz'de yaygındır."}, cizim=cz("kavram haritası", "Doğu Karadeniz", "kod (svg)")))

S.append(Q("Aşağıda bazı durumlar verilmiştir:\n\nI. Kıyılarda limanların kurulması\nII. Yağışlı yerlerde çatıların eğimli yapılması\nIII. Bir akarsuyun önüne baraj yapılması\n\nBu durumlardan hangileri doğal çevrenin beşerî çevreyi etkilemesine örnektir?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + ilişki", "metin", None, "b",
           "Doğal koşullar insanların yaptığı yapıların yerini ve biçimini etkiler.", "Liman yerinin kıyı olması (I) ve çatı biçiminin yağışa göre yapılması (II) doğal çevrenin etkisidir. Baraj yapmak (III) insanın doğal çevreyi değiştirmesidir. Cevap C.",
           {"A": "II de doğal çevrenin etkisidir.", "B": "III insanın doğal çevreyi değiştirmesidir.", "D": "III insanın doğal çevreyi değiştirmesidir."}))

S.append(Q("Çevremizdeki ögelerin bir kısmı doğal, bir kısmı beşerîdir.\n\nAşağıdakilerden hangisi beşerî çevre ögesi DEĞİLDİR?",
           ["Volkanik dağ", "Köprü", "Liman", "Baraj"], "A", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "İnsan yapımı ögeler beşerî, doğanın oluşturduğu ögeler doğaldır.", "Volkanik dağ doğal süreçlerle oluşmuştur; doğal çevre ögesidir. Köprü, liman ve baraj insan yapımıdır. Cevap A.",
           {"B": "Köprü insan yapımıdır.", "C": "Liman insan yapımıdır.", "D": "Baraj insan yapımıdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ahmet", "Köyümüzde arazi çok engebeli, tarım alanımız az. Yazın hayvanlarımızı serin yaylalara çıkarırız.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Ahmet'in köyünü anlattığı konuşma verilmiştir.\n\nAhmet'in köyünde en yaygın ekonomik faaliyet aşağıdakilerden hangisidir?",
           ["Hayvancılık", "Seracılık", "Balıkçılık", "Çay tarımı"], "A", "kolay", "Tip4d", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Engebeli ve yüksek yerlerde tarım alanı az olduğundan hayvancılık yaygındır.", "Ahmet tarım alanının az olduğunu ve hayvanları yaylaya çıkardıklarını söylemiştir. Bu, hayvancılığın yaygın olduğunu gösterir. Cevap A.",
           {"B": "Seracılık ılık kıyılarda yapılır.", "C": "Ahmet deniz ya da gölden söz etmemiştir.", "D": "Çay bol yağışlı kıyı yamaçlarında yetişir; Ahmet bundan söz etmemiştir."}, cizim=cz("konuşma balonu", "Ahmet'in köyü", "kod (svg)")))

S.append(Q("İstanbul, Karadeniz'i Marmara Denizi'ne bağlayan İstanbul Boğazı'nın iki yakasında kurulmuştur. Şehirde büyük limanlar vardır.\n\nİstanbul'da boğaz ve limanlar bulunmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ticaretin ve nüfusun daha az gelişmesi", "Kışların daha soğuk geçmesi", "Yıllık yağış miktarının azalması", "Ormanların daha geniş yer kaplaması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Ulaşım ve ticaret olanakları nüfusu çeker.", "Boğaz ve limanlar deniz ticaretini ve ulaşımı kolaylaştırır; iş olanakları nüfusu artırır. Bunlar olmasaydı ticaret ve nüfus daha az gelişirdi. Cevap A.",
           {"B": "Boğaz ve liman iklimi belirlemez.", "C": "Yağış miktarı limanlara bağlı değildir.", "D": "Boğaz ve limanların ormanlarla doğrudan ilişkisi yoktur."}))

S.append(Q("Konya Ovası'nda buğday ve arpa gibi tahılların tarımı çok yaygındır.\n\nBu durumu en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Arazinin düz ve geniş olması, kurağa dayanıklı tahılların yetişmesine ve makineli tarıma uygun ortam oluşturmuştur.", "Her mevsim bol yağış alması, ormanların çok geniş yer kaplaması ve arazinin dik ve eğimli olması tahıl tarımını kolaylaştırmıştır.", "Arazinin düz ve geniş olması tarımı kolaylaştırmış; ancak buğday bu ovada yalnızca seralarda yetiştirilebilmektedir.", "Kıyıda bulunması ve limanlarının gelişmiş olması nedeniyle tahıllar yurt dışından getirilip burada yetiştirilir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Düz ve geniş ovalar, az yağış isteyen tahıllar için uygundur.", "Konya Ovası düz ve geniştir, yağışı azdır. Tahıllar kurağa dayanıklıdır ve makineyle ekilip biçilebilir. Cevap A.",
           {"B": "Konya az yağış alır ve arazisi düzdür.", "C": "Düz arazi doğru bir etkendir ama buğday seralarda değil tarlada yetişir.", "D": "Konya kıyıda değildir."}))

S.append(Q("Bir yerde uzun yıllar boyunca görülen sıcaklık, yağış ve rüzgâr gibi hava olaylarının ortalamasına bir ad verilir.\n\nBu ad aşağıdakilerden hangisidir?",
           ["İklim", "Hava durumu", "Yükselti", "Bitki örtüsü"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "İklim uzun süreli ortalama hava koşullarıdır.", "Uzun yıllar boyunca görülen ortalama hava koşulları iklimdir. Cevap A.",
           {"B": "Hava durumu kısa süreli hava koşullarıdır.", "C": "Yükselti bir yerin deniz seviyesinden yüksekliğidir.", "D": "Bitki örtüsü bir yerdeki doğal bitkilerdir."}))

G[f"{T}_13"] = sutun_grafik("Bir kıyı kasabasında otel doluluk oranı", ["Ocak", "Nisan", "Temmuz", "Ekim"], [20, 45, 95, 50], eksen="Doluluk (%)", ymax=100, adim=20, deger_yaz=True)
S.append(Q("Grafikte Akdeniz kıyısındaki bir kasabada bazı aylarda otellerin doluluk oranı verilmiştir.\n\nDoluluk oranının Temmuz ayında en yüksek olmasının doğal nedeni aşağıdakilerden hangisidir?",
           ["Yazın havanın sıcak ve güneşli olması", "Temmuz ayında kar yağışının artması", "Yaz aylarında deniz suyunun çok soğuk olması", "Yaz aylarında yağışın en fazla olması"], "A", "kolay", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "b",
           "Akdeniz ikliminde yazlar sıcak ve güneşlidir; bu durum deniz turizmini geliştirir.", "Temmuz'da doluluk %95'tir. Akdeniz'de yazın hava sıcak ve güneşli olduğu için deniz turizmi canlanır. Cevap A.",
           {"B": "Akdeniz kıyılarında yazın kar yağmaz.", "C": "Yazın deniz suyu ılıktır.", "D": "Akdeniz ikliminde yazlar kuraktır."}, cizim=cz("sütun grafiği", "Otel doluluğu", "kod (svg)")))

G[f"{T}_14"] = kartlar([("1", "Verimli ova → Tarım", {}), ("2", "Uzun kıyı → Balıkçılık", {}), ("3", "Geniş orman → Kerestecilik", {}), ("4", "Yüksek ve soğuk dağ → Seracılık", {})], sutun=2, numara=False, baslik="Doğal ortam → Ekonomik faaliyet")
S.append(Q("Görseldeki kartlarda doğal ortamlar ile bu ortamlarda yapılan ekonomik faaliyetler eşleştirilmiştir.\n\nHangi kartta yanlış bir eşleştirme yapılmıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip3h", "görselli + hata bulma", "kart", f"gorseller/{T}_14.svg", "b",
           "Seracılık kışları ılık, güneşli kıyılarda yapılır.", "Yüksek ve soğuk dağlarda seracılık yapılmaz; burada hayvancılık yaygındır. Seracılık ılık kıyılarda gelişmiştir. Cevap A.",
           {"B": "Verimli ovalar tarıma uygundur.", "C": "Kıyılarda balıkçılık yapılır.", "D": "Ormanlar kerestecilik için hammadde sağlar."}, cizim=cz("kartlar", "Eşleştirme kartları", "kod (svg)")))

anahtar(S, oto_anahtar(2202, {6: "C"}))
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
