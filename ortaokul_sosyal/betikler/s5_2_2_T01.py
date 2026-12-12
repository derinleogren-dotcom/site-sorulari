from s5_2_2_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", bant={0: "Geçmişte", 1: "Bugün"})
S.append(Q("Görselde aynı yerleşim yerinin geçmişteki ve bugünkü görünümü verilmiştir.\n\nGörsele göre bu yerleşim yerinde aşağıdakilerden hangisi değişmiştir?",
           ["Konutların ve ulaşım araçlarının türü", "Güneşin doğduğu yön", "Ana yönlerin adları", "Mevsimlerin sırası"], "A", "kolay", "Tip4d", "görselli", "resim", f"gorseller/{T}_01.svg", "a",
           "İnsanlar zamanla yaşadıkları çevreyi değiştirir; konutlar ve ulaşım araçları bu değişimin örnekleridir.", "Geçmişte taş evler ve kağnı, bugün apartmanlar ve otobüs vardır. Cevap A.",
           {"B": "Güneşin doğduğu yön değişmez.", "C": "Yönlerin adları değişmez.", "D": "Mevsimlerin sırası değişmez."}, cizim=cz("önce/sonra", "Köy → kent (V01)")))

G[f"{T}_02"] = vv("V09", isaret={0: "1", 1: "2", 2: "3", 3: "4"}, bant={0: "Yol yapımı", 1: "Sanayi", 2: "Sel", 3: "Heyelan"})
S.append(Q("Görselde, çevrenin değişmesine yol açan dört durum numaralandırılarak verilmiştir.\n\nBu durumların doğal ve beşerî nedenler olarak gruplandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1, 2", "3, 4"], ["1, 3", "2, 4"], ["3, 4", "1, 2"], ["2, 4", "1, 3"]], "C", "orta", "Tip4b", "görselli + sütunlu", "resim", f"gorseller/{T}_02.svg", "a",
           "Doğa olayları doğal, insan faaliyetleri beşerî değişim nedenleridir.", "Sel (3) ve heyelan (4) doğa olaylarıdır. Yol yapımı (1) ve sanayi (2) insan faaliyetidir. Cevap C.",
           {"A": "Gruplar ters yazılmıştır.", "B": "Sel doğal, sanayi beşerîdir.", "D": "Yol yapımı beşerî, heyelan doğaldır."}, sutun=["Doğal neden", "Beşerî neden"], cizim=cz("2×2", "Dört neden (V09)")))

G[f"{T}_03"] = grafik_y("V05", ["1990", "2000", "2010", "2020"], "Bir ilin nüfusu (yüz bin kişi)", 12)
S.append(Q("Grafikte bir ilin nüfusunun yıllara göre değişimi verilmiştir.\n\nGrafiğe göre,\nI. İlin nüfusu her dönemde artmıştır.\nII. Nüfus en çok 1990 ile 2000 arasında artmıştır.\nIII. Nüfusun artması, ilde konut ihtiyacını artırmış olabilir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_03.svg", "c",
           "Nüfus artışı; konut, ulaşım ve iş ihtiyacını artırarak çevreyi değiştirir.", "Sütunlar sürekli yükselmiştir (I). 1990–2000 arası artış 2 birimdir; sonraki dönemlerde 3'er birimdir (II yanlış). Artan nüfus için yeni konut gerekir (III). Cevap C.",
           {"A": "III de çıkarılabilir.", "B": "II yanlıştır.", "D": "II yanlıştır."}, cizim=cz("sütun grafiği", "Nüfus 3-5-8-11 (V05)")))

G[f"{T}_04"] = vv("V07", bant={0: "1", 1: "2", 2: "3", 3: "4", 4: "Fabrika kuruldu"}, bant_kalin=True)
S.append(Q("Görselde bir ilçede fabrika kurulmasının sonuçları numaralı kutularla gösterilmiştir. Aşağıda bu sonuçlar harflerle verilmiştir.\n\na) Hava kirliliğinin artması\nb) Yeni iş imkânlarının oluşması\nc) Konut ihtiyacının artması\nd) Ulaşımın ve göçün artması\n\nNumaralı kutular ile sonuçlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-c, 3-d, 4-b", "1-b, 2-c, 3-d, 4-a", "1-b, 2-d, 3-c, 4-a", "1-c, 2-b, 3-a, 4-d"], "B", "orta", "Tip2c", "görselli + eşleştirme", "şema", f"gorseller/{T}_04.svg", "ç",
           "Bir değişimin birden fazla sonucu olabilir.", "İşçi iş imkânını (1-b), apartman konutu (2-c), otobüs ulaşım ve göçü (3-d), duman bulutu kirliliği (4-a) gösterir. Cevap B.",
           {"A": "İşçi iş imkânını gösterir.", "C": "Apartman konutu, otobüs ulaşımı gösterir.", "D": "Bulut kirliliği gösterir."}, cizim=cz("neden-sonuç şeması", "Fabrika ve 4 sonuç (V07)")))

S.append(Q("Aşağıdakilerden hangisi doğal çevrenin, insan etkisi olmadan değişmesine örnektir?",
           ["Belediye, şehrin girişindeki boş araziye yeni bir park ve yürüyüş yolu yapmıştır.",
            "Köy yolu genişletilip asfaltlanınca köye ulaşım kolaylaşmış ve süre kısalmıştır.",
            "Ovaya kurulan fabrikalar nedeniyle tarım alanları zamanla küçülmeye başlamıştır.",
            "Şiddetli yağışlardan sonra dere taşmış, kıyıdaki bahçeleri sel suları kaplamıştır."], "D", "orta", "Tip3k", "uzun şıklı", "metin", None, "a",
           "Sel, deprem, heyelan gibi doğa olayları çevreyi insan etkisi olmadan da değiştirebilir.", "D'deki değişim şiddetli yağış ve dere taşmasıyla, yani doğa olayıyla olmuştur. Diğerleri insan faaliyetidir. Cevap D.",
           {"A": "Park yapımı insan faaliyetidir.", "B": "Yol yapımı insan faaliyetidir.", "C": "Fabrika kurmak insan faaliyetidir."}))

G[f"{T}_06"] = vv("V04", isaret={0: "1", 1: "2", 2: "3"}, bant={0: "1. dönem", 1: "2. dönem", 2: "3. dönem"})
S.append(Q("Görselde bir göl ile çevresindeki tarlaların üç farklı dönemdeki kuşbakışı görünümü verilmiştir. Sarı dikdörtgenler tarlaları göstermektedir.\n\nGörseldeki değişimin nedeni olarak aşağıdakilerden hangisi düşünülebilir?",
           ["Gölün çevresine çok sayıda ağaç dikilmesi", "Göle yeni derelerin ulaşması", "Tarlaların zamanla terk edilmesi", "Göl suyunun tarlaları sulamak için fazla kullanılması"], "D", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_06.svg", "a",
           "İnsanların doğal kaynakları aşırı kullanması doğal çevreyi değiştirir.", "Dönemler ilerledikçe tarlalar 2'den 9'a çıkmış, göl küçülmüştür. Tarlaların sulanması için suyun fazla kullanılması gölü küçültmüştür. Cevap D.",
           {"A": "Ağaç dikimi görselde yoktur.", "B": "Yeni dereler gölü büyütürdü.", "C": "Tarla sayısı artmıştır."}, cizim=cz("kuşbakışı", "Göl küçülüyor, tarla 2-5-9 (V04)")))

G[f"{T}_07"] = vv("V10", bant={0: "Geçmiş", 1: "Bugün"}, bant_kalin=True)
S.append(Q("Tabloda bir ilçedeki orman, ev, fabrika ve otobüs sayılarının geçmişteki ve bugünkü durumu simgelerle gösterilmiştir. Her simge eşit sayıyı ifade etmektedir.\n\nTabloya göre geçmişten bugüne sayısı azalan unsur ile sayısı en çok artan unsur aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Orman", "Ev"], ["Orman", "Otobüs"], ["Ev", "Fabrika"], ["Otobüs", "Orman"]], "A", "zor", "Tip5b", "tablolu + sütunlu", "tablo", f"gorseller/{T}_07.svg", "b",
           "Beşerî değişimler doğal unsurları etkileyebilir.", "Orman 6'dan 2'ye azalmıştır. Ev 2'den 6'ya (4 simge), otobüs 1'den 4'e (3 simge), fabrika 0'dan 2'ye çıkmıştır; en çok artan evdir. Cevap A.",
           {"B": "Otobüs 3 simge, ev 4 simge artmıştır.", "C": "Ev artmıştır, azalmamıştır.", "D": "Otobüs artmıştır."}, sutun=["Azalan", "En çok artan"], cizim=cz("simgeli tablo", "Geçmiş/bugün (V10)")))

G[f"{T}_08"] = vv("V12", bant={0: "Çiftçi", 1: "Dede", 2: ["Fabrika kurulunca", "tarlalarımız azaldı."], 3: ["Ama gençler artık iş", "bulup köyde kalıyor."]})
S.append(Q("Görselde, köylerinin yakınına fabrika kurulduktan sonra konuşan bir çiftçi ile dedenin söyledikleri verilmiştir.\n\nKonuşmaya göre fabrika kurulmasıyla ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Fabrikanın yalnızca olumlu sonuçları olmuştur.", "Fabrika, tarım alanlarını genişletmiştir.", "Değişimin hem olumlu hem olumsuz sonuçları olmuştur.", "Gençler köyden göç etmeye başlamıştır."], "C", "orta", "Tip3c", "görselli + bağlam", "konuşma", f"gorseller/{T}_08.svg", "c",
           "Çevredeki bir değişimin hem olumlu hem olumsuz sonuçları olabilir.", "Çiftçi tarlaların azaldığını (olumsuz), dede gençlerin iş bulduğunu (olumlu) söylemiştir. Cevap C.",
           {"A": "Tarlaların azalması olumsuzdur.", "B": "Tarlalar azalmıştır.", "D": "Gençler köyde kalmaktadır."}, cizim=cz("sahne", "Çiftçi ve dede (V12)")))

S.append(Q("Ayşe, yaşadığı ilde son yıllarda gerçekleşen olayları şöyle sıralamıştır:\n\nI. Akarsu üzerine bir baraj yapıldı.\nII. Bir deprem bazı binalara zarar verdi.\nIII. İlçeleri birbirine bağlayan yeni bir yol yapıldı.\nIV. Uzun süren kuraklık nedeniyle derelerin suyu azaldı.\n\nBu olaylardan hangileri çevrenin beşerî nedenlerle değişmesine örnektir?",
           ["I ve II", "I ve III", "II ve IV", "III ve IV"], "B", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Baraj ve yol yapımı insan faaliyetidir; deprem ve kuraklık doğa olaylarıdır.", "Baraj (I) ve yol (III) insanlar tarafından yapılmıştır. Deprem ve kuraklık doğaldır. Cevap B.",
           {"A": "Deprem doğal bir olaydır.", "C": "Deprem ve kuraklık doğaldır.", "D": "Kuraklık doğal bir olaydır."}))

G[f"{T}_10"] = vv("V11", bant={0: "Geçmiş", 1: "Bugün"}, bant_kalin=True, yazi=KUZEY)
S.append(Q("Görselde bir kasabanın geçmişteki ve bugünkü kuşbakışı görünümü verilmiştir. Turuncu kareler yapıları, yeşil daireler ağaçları, mavi şerit dereyi göstermektedir.\n\nGörsele göre,\nI. Yapı sayısı artmıştır.\nII. Yeşil alanlar azalmıştır.\nIII. Derenin yeri değişmiştir.\n\nifadelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_10.svg", "b",
           "Yapılaşma arttıkça yeşil alanlar azalabilir.", "Bugün turuncu kareler çok artmış (I), yeşil daireler azalmıştır (II). Dere aynı yerdedir (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "Dere aynı yerdedir.", "D": "Dere aynı yerdedir."}, cizim=cz("kuşbakışı", "Kasaba geçmiş/bugün (V11)")))

G[f"{T}_11"] = vv("V20", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde bir fabrikanın ve çevresinin önceki ve sonraki durumu verilmiştir.\n\nBu değişimi sağlamak için yapılmış olabilecek çalışma aşağıdakilerden hangisidir?",
           ["Bacaya filtre takılması, güneş enerjisi kullanılması ve ağaç dikilmesi", "Fabrikada daha fazla kömür yakılması ve üretimin artırılması", "Fabrikanın çevresindeki ağaçların kesilerek yol yapılması", "Fabrikanın atıklarının yakındaki dereye bırakılması"], "A", "orta", "Tip3h", "görselli + çözüm", "resim", f"gorseller/{T}_11.svg", "c",
           "İnsanlar, çevreye verdikleri zararı azaltmak için önlemler alabilir.", "Sonraki görselde duman yoktur, güneş paneli ve ağaçlar vardır. Cevap A.",
           {"B": "Kömür yakmak dumanı artırır.", "C": "Ağaçlar azalmamış, artmıştır.", "D": "Atıklar kirliliği artırır."}, cizim=cz("önce/sonra", "Dumanlı fabrika → temiz (V20)")))

G[f"{T}_12"] = akis([("1", "Ovada fabrikalar kuruldu"), ("2", "?"), ("3", "Konut ihtiyacı arttı"), ("4", "Tarlalara evler yapıldı")])
S.append(Q("Görselde bir ilde yaşanan değişimin aşamaları neden-sonuç ilişkisine göre sıralanmıştır. 2. aşama boş bırakılmıştır.\n\n2. aşamaya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ovada yeni bir baraj gölü oluştu", "Tarlalarda üretim arttı", "Bir deprem binalara zarar verdi", "İş bulmak için şehre gelenler arttı"], "D", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_12.svg", "ç",
           "Bir değişim, başka değişimlere yol açarak zincir oluşturur.", "Fabrikalar iş imkânı sunar; iş için gelenler artınca konut ihtiyacı artar. Cevap D.",
           {"A": "Baraj, fabrika ile konut arasında bağ kurmaz.", "B": "Tarla üretimi konut ihtiyacını açıklamaz.", "C": "Deprem doğal bir olaydır ve zincire uymaz."}, cizim=cz("akış şeması", "4 aşama, 2. boş", "kod (svg)")))

G[f"{T}_13"] = vv("V16", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True, yazi=KUZEY)
S.append(Q("Görselde bir akarsu vadisinin baraj yapılmadan önceki ve sonraki kuşbakışı görünümü verilmiştir. Turuncu kareler evleri, yeşil daireler ağaçları göstermektedir.\n\nGörsele göre baraj yapılmasının sonucu aşağıdakilerden hangisidir?",
           ["Akarsuyun tamamen kuruması", "Ağaç sayısının artması", "Evlerin baraj gölünden uzağa taşınması", "Akarsuyun akış yönünün değişmesi"], "C", "zor", "Tip3e", "görselli + sonuç", "resim", f"gorseller/{T}_13.svg", "b",
           "Barajlar yerleşim yerlerini ve doğal çevreyi değiştirebilir.", "Önce akarsu kenarında olan evler, sonra gölün dışına, kenarlara taşınmıştır. Cevap C.",
           {"A": "Akarsu gölden sonra akmaya devam eder.", "B": "Ağaç sayısı artmamıştır.", "D": "Akarsu yine kuzeyden güneye akar."}, cizim=cz("kuşbakışı", "Baraj önce/sonra (V16)")))

G[f"{T}_14"] = sutun_grafik("Bir ildeki araç sayısı (bin)", ["2005", "2010", "2015", "2020"], [20, 35, 55, 80], eksen="Araç sayısı (bin)", ymax=90, adim=10)
S.append(Q("Grafikte bir ildeki araç sayısının yıllara göre değişimi verilmiştir.\n\nGrafikteki değişimin ilde ortaya çıkarabileceği sonuçlar arasında aşağıdakilerden hangisi <u>yer almaz</u>?",
           ["Trafik sıkışıklığının artması", "Ormanlık alanların genişlemesi", "Hava kirliliğinin artması", "Otopark ihtiyacının artması"], "B", "orta", "Tip3a", "grafikli + olumsuz", "grafik", f"gorseller/{T}_14.svg", "b",
           "Araç sayısındaki artış trafik, kirlilik ve otopark sorunlarına yol açar.", "Araç sayısının artması ormanları genişletmez; tersine yol yapımı için ormanlar azalabilir. Cevap B.",
           {"A": "Araç artınca trafik artar.", "C": "Egzoz gazı hava kirliliğini artırır.", "D": "Araç artınca otopark ihtiyacı artar."}, kok_tipi="olumsuz", cizim=cz("sütun grafiği", "20, 35, 55, 80", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
