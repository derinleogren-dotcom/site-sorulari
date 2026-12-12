from s5_2_2_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V21", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde, kentlerin büyümesinin bazı sonuçları numaralandırılarak verilmiştir.\n\nHava kirliliğinin arttığını gösteren görsel hangi numaralıdır?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip4d", "görselli", "resim", f"gorseller/{T}_01.svg", "b",
           "Fabrika dumanı havayı kirletir.", "3 numaralı görselde fabrika bacasından koyu duman çıkmakta, gökyüzü gri görünmektedir. Cevap C.",
           {"A": "1 trafiği gösterir.", "B": "2 tarım alanındaki fabrikayı gösterir.", "D": "4 yoğun yapılaşmayı gösterir."}, cizim=cz("2×2", "Kentleşmenin sonuçları (V21)")))

G[f"{T}_02"] = balonlar([("Ayşe", "İlimizde yeni bir alışveriş merkezi açıldı.", dict(kiz=True, giysi=PAL[2])),
                         ("Can", "Depremden sonra mahallemizdeki eski binalar yıkıldı.", dict(giysi=PAL[0])),
                         ("Elif", "Kuraklık yüzünden ilimizdeki göl küçüldü.", dict(kiz=True, giysi=PAL[1], gozluk=True))])
S.append(Q("Görselde üç öğrencinin, yaşadıkları ilde gözlemledikleri değişimleri anlattıkları verilmiştir.\n\nHangi öğrencilerin anlattığı değişimin nedeni doğaldır?",
           ["Yalnız Ayşe", "Ayşe ve Can", "Can ve Elif", "Ayşe ve Elif"], "C", "orta", "Tip2a", "görselli + bağlam", "konuşma", f"gorseller/{T}_02.svg", "a",
           "Deprem, kuraklık, sel gibi olaylar doğal; insanların yaptığı yapılar beşerî nedendir.", "Can'ın anlattığı değişim depremden, Elif'inki kuraklıktan kaynaklanmıştır; ikisi de doğaldır. Ayşe'nin anlattığı beşerîdir. Cevap C.",
           {"A": "Alışveriş merkezi beşerîdir.", "B": "Ayşe'nin anlattığı beşerîdir.", "D": "Ayşe'nin anlattığı beşerîdir."}, cizim=cz("konuşma balonları", "3 öğrenci", "kod (svg)")))

G[f"{T}_03"] = sutun_grafik("Bir şehre gelen turist sayısı (bin)", ["2000", "2005", "2010", "2015", "2020"], [20, 25, 30, 70, 110], eksen="Turist sayısı (bin)", ymax=120, adim=20)
S.append(Q("Grafikte bir şehre gelen turist sayısının yıllara göre değişimi verilmiştir. Bu ilde 2010 yılında bir havalimanı açılmıştır.\n\nGrafiğe ve verilen bilgiye göre aşağıdakilerden hangisi söylenebilir?",
           ["Havalimanı açıldıktan sonra turist sayısı hızla artmıştır.", "Turist sayısı her dönemde aynı miktarda artmıştır.", "Havalimanı açıldıktan sonra turist sayısı azalmıştır.", "2000 yılında ile hiç turist gelmemiştir."], "A", "orta", "Tip5d", "grafikli + bağlam", "grafik", f"gorseller/{T}_03.svg", "c",
           "Ulaşım yatırımları bir ilin ekonomisini ve nüfus hareketlerini değiştirir.", "2010'a kadar artış 5'er bindir; 2010'dan sonra 40'ar bin artmıştır. Cevap A.",
           {"B": "Artış miktarları farklıdır.", "C": "Turist sayısı artmıştır.", "D": "2000'de 20 bin turist gelmiştir."}, cizim=cz("sütun grafiği", "20, 25, 30, 70, 110", "kod (svg)")))

G[f"{T}_04"] = vv("V22", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde bazı ulaşım yatırımları numaralandırılarak verilmiştir.\n\n1 numaralı yatırımın yapıldığı ilde ortaya çıkması beklenen sonuç aşağıdakilerden hangisidir?",
           ["Denizdeki gemi sayısının azalması", "İldeki tarlaların genişlemesi", "İlin nüfusunun hızla azalması", "Uzak yerlere kısa sürede ulaşılması"], "D", "orta", "Tip3c", "görselli + sonuç", "resim", f"gorseller/{T}_04.svg", "c",
           "Havalimanları, uzak yerlere hızlı ulaşımı sağlar.", "1 numaralı görselde uçak ve havalimanı vardır; uçakla uzak yerlere kısa sürede gidilir. Cevap D.",
           {"A": "Havalimanı gemi sayısını etkilemez.", "B": "Havalimanı tarla açmaz.", "C": "Ulaşım kolaylaşınca nüfus azalmaz."}, cizim=cz("2×2", "Ulaşım yatırımları (V22)")))

G[f"{T}_05"] = kavram("Ormanlar azaldı", [("1", "Yeni yollar yapıldı"), ("2", "Erozyon arttı"), ("3", "Tarla açıldı"), ("4", "Orman yangınları oldu")])
S.append(Q("Görselde bir ilde ormanların azalmasıyla ilgili bilgiler verilmiştir. Bu bilgilerden biri ormanların azalmasının nedeni değil sonucudur.\n\nBu bilgi aşağıdakilerden hangisidir?",
           ["Erozyon arttı.", "Yeni yollar yapıldı.", "Tarla açıldı.", "Orman yangınları oldu."], "A", "orta", "Tip3g", "görselli + neden-sonuç", "şema", f"gorseller/{T}_05.svg", "ç",
           "Bir değişimin nedenleri ve sonuçları birbirinden ayırt edilmelidir.", "Ağaçlar azalınca toprak tutunamaz ve erozyon artar; erozyon bir sonuçtur. Diğerleri ormanların azalmasına yol açan nedenlerdir. Cevap A.",
           {"B": "Yol yapımı ormanları azaltan bir nedendir.", "C": "Tarla açmak bir nedendir.", "D": "Yangınlar bir nedendir."}, cizim=cz("kavram haritası", "Ormanlar azaldı", "kod (svg)")))

G[f"{T}_06"] = vv("V03", isaret={0: "1", 1: "2", 2: "3"}, bant={0: "1. dönem", 1: "2. dönem", 2: "3. dönem"})
S.append(Q("Görselde bir yerin üç farklı dönemdeki görünümü verilmiştir.\n\nGörsele göre,\nI. 1. dönemde bu yerde tarım yapılmaktadır.\nII. 2. dönemde bu yere fabrika kurulmuştur.\nIII. 3. dönemde tarım alanı genişlemiştir.\n\nifadelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_06.svg", "a",
           "Sanayi ve yapılaşma tarım alanlarını azaltabilir.", "1. dönemde buğday tarlası (I), 2. dönemde fabrika (II) vardır. 3. dönemde tarla kalmamıştır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "Tarım alanı yok olmuştur.", "D": "III yanlıştır."}, cizim=cz("üç dönem", "Tarla → fabrika → apartman (V03)")))

G[f"{T}_07"] = akis([("1", "Ağaçlar kesildi"), ("2", "Toprak tutunamadı"), ("3", "?"), ("4", "Evler zarar gördü")])
S.append(Q("Görselde bir köyde yaşanan değişimin aşamaları neden-sonuç ilişkisine göre sıralanmıştır. 3. aşama boş bırakılmıştır.\n\n3. aşamaya aşağıdakilerden hangisi yazılmalıdır?",
           ["Köye yeni bir yol yapıldı", "Köyün nüfusu arttı", "Tarlalar sulandı", "Yağmurlarda heyelan oldu"], "D", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_07.svg", "ç",
           "İnsan faaliyetleri, doğal afetlerin etkisini artırabilir.", "Toprak tutunamayınca yağmurlarla kayar ve heyelan olur; heyelan evlere zarar verir. Cevap D.",
           {"A": "Yol yapımı bu zinciri tamamlamaz.", "B": "Nüfus artışı evlerin zarar görmesini açıklamaz.", "C": "Sulama zarar oluşturmaz."}, cizim=cz("akış şeması", "4 aşama, 3. boş", "kod (svg)")))

G[f"{T}_08"] = kartlar([("1", "Sel nedeniyle köprü yıkıldı.", None), ("2", "Yeni yol yapılınca köye ulaşım kolaylaştı.", None),
                        ("3", "Kuraklık nedeniyle buğday üretimi azaldı.", None), ("4", "Fabrika atıkları dereyi kirletti.", None)], 2, numara=False, baslik="Değişim kartları")
S.append(Q("Görseldeki kartlarda bir ilde yaşanan bazı değişimler verilmiştir.\n\nHangi kartlarda doğal bir olay, beşerî unsurları olumsuz etkilemiştir?",
           ["1 ve 2", "1 ve 3", "2 ve 4", "3 ve 4"], "B", "orta", "Tip2b", "görselli + sınıflandırma", "belge", f"gorseller/{T}_08.svg", "b",
           "Doğal olaylar, insanların yaptığı yapıları ve faaliyetleri etkileyebilir.", "1'de sel (doğal) köprüyü (beşerî), 3'te kuraklık (doğal) buğday üretimini (beşerî faaliyet) etkilemiştir. Cevap B.",
           {"A": "2'deki değişim beşerîdir ve olumludur.", "C": "2 ve 4'teki nedenler beşerîdir.", "D": "4'teki neden beşerîdir."}, cizim=cz("kartlar", "4 değişim", "kod (svg)")))

G[f"{T}_09"] = vv("V23", bant={0: "Esnaf", 1: "Ece", 2: "Kerem", 3: ["Mahalleye metro gelince", "dükkânıma gelen", "müşteri arttı."]})
S.append(Q("Görselde Ece ve Kerem'in mahallelerindeki bir esnafla konuştuğu an verilmiştir.\n\nEsnafın anlattığı değişimin onun yaşamına etkisi aşağıdakilerden hangisidir?",
           ["Dükkânını kapatmak zorunda kalması", "Mahalleden taşınması", "Kazancının artması", "Daha az çalışması"], "C", "kolay", "Tip3b", "görselli + bağlam", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Ulaşımdaki değişimler ticareti ve insanların gelirini etkiler.", "Metro gelince dükkâna gelen müşteri artmıştır; bu da esnafın kazancını artırır. Cevap C.",
           {"A": "Müşterisi artan esnaf dükkânını kapatmaz.", "B": "Taşınmaktan söz edilmemiştir.", "D": "Müşteri arttığı için daha çok çalışır."}, cizim=cz("sahne", "Esnafla görüşme (V23)")))

G[f"{T}_10"] = tablo_svg(["Arazi kullanımı", "1990 (%)", "2020 (%)"], [["Tarım", "60", "45"], ["Orman", "30", "25"], ["Yerleşim", "10", "30"]], genis=[400, 300, 300], ust="Bir ilçede arazi kullanımı")
S.append(Q("Tabloda bir ilçenin arazisinin 1990 ve 2020 yıllarında nasıl kullanıldığı yüzde olarak verilmiştir.\n\nTabloya göre yerleşim alanlarının genişlemesinden en çok etkilenen alan ve bu alandaki azalma miktarı aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Tarım", "%15"], ["Orman", "%5"], ["Orman", "%15"], ["Tarım", "%20"]], "A", "zor", "Tip5b", "tablolu + sütunlu", "tablo", f"gorseller/{T}_10.svg", "b",
           "Yerleşim alanları genellikle tarım ve orman alanları üzerine genişler.", "Tarım 60'tan 45'e (%15), orman 30'dan 25'e (%5) azalmıştır. En çok tarım etkilenmiştir. Cevap A.",
           {"B": "Orman %5 azalmıştır ama en çok etkilenen tarımdır.", "C": "Orman %5 azalmıştır.", "D": "Tarım %15 azalmıştır."}, sutun=["Alan", "Azalma"], cizim=cz("tablo", "Arazi kullanımı 1990/2020", "kod (svg)")))

S.append(Q("Aşağıdaki değişimlerden hangisi doğal çevrenin korunmasına katkı sağlar?",
           ["Kentteki boş alanlara parklar yapılması ve bu alanlara fidanlar dikilmesi",
            "Kentin çevresindeki ormanlık alanların ağaçları kesilerek bu alanlara yeni konutlar yapılması",
            "Fabrika atıklarının hiç arıtılmadan yakındaki dereye ve göle doğrudan bırakılması",
            "Kıyı boyunca sahildeki kumların iş makineleriyle çıkarılarak inşaatlarda kullanılması"], "A", "orta", "Tip3k", "uzun şıklı", "metin", None, "c",
           "İnsanlar çevreyi olumsuz etkileyebildiği gibi korumak için de çalışabilir.", "Park yapılması ve fidan dikilmesi yeşil alanları artırır. Diğerleri doğal çevreye zarar verir. Cevap A.",
           {"B": "Ormanlık alanlar azalır.", "C": "Dere ve göl kirlenir.", "D": "Kıyılar bozulur."}))

G[f"{T}_12"] = karsilastir(("Olumlu sonuçlar", ["Ulaşım hızlandı.", "Trafik azaldı.", "Kazı sırasında gürültü oluştu."]),
                           ("Olumsuz sonuçlar", ["Bazı ağaçlar kesildi.", "Yol çalışmaları uzun sürdü.", "Bazı dükkânlar bir süre kapandı."]))
S.append(Q("Görselde Arda'nın, kentlerine metro yapılmasının sonuçlarını iki gruba ayırdığı tablo verilmiştir. Öğretmeni, bir sonucun yanlış gruba yazıldığını söylemiştir.\n\nYanlış gruba yazılan sonuç aşağıdakilerden hangisidir?",
           ["Ulaşım hızlandı.", "Bazı ağaçlar kesildi.", "Kazı sırasında gürültü oluştu.", "Trafik azaldı."], "C", "orta", "Tip3d", "görselli + düzeltme", "tablo", f"gorseller/{T}_12.svg", "c",
           "Bir değişimin olumlu ve olumsuz sonuçları ayırt edilmelidir.", "Gürültü insanları rahatsız eder; olumsuz bir sonuçtur ve sağ gruba yazılmalıdır. Cevap C.",
           {"A": "Ulaşımın hızlanması olumludur.", "B": "Ağaç kesilmesi olumsuzdur; doğru gruptadır.", "D": "Trafiğin azalması olumludur."}, cizim=cz("karşılaştırma", "Metro sonuçları", "kod (svg)")))

S.append(Q("Aşağıdakilerden hangisi beşerî çevrenin unsurlarından biri <u>değildir</u>?",
           ["Köprü", "Okul", "Fabrika", "Akarsu"], "D", "kolay", "Tip3a", "olumsuz", "metin", None, "a",
           "Beşerî unsurlar insanların yaptığı yapılardır; doğal unsurlar insan etkisi olmadan oluşur.", "Akarsu doğal bir unsurdur. Köprü, okul ve fabrika insanlar tarafından yapılmıştır. Cevap D.",
           {"A": "Köprü insan yapısıdır.", "B": "Okul insan yapısıdır.", "C": "Fabrika insan yapısıdır."}, kok_tipi="olumsuz"))

G[f"{T}_14"] = sutun_grafik("Bir kentteki park sayısı", ["2005", "2010", "2015", "2020"], [8, 14, 22, 30], eksen="Park sayısı", ymax=35, adim=5)
S.append(Q("Grafikte bir kentteki park sayısının yıllara göre değişimi verilmiştir.\n\nBu değişimden,\nI. çocukların oyun alanları,\nII. kentteki hava kalitesi,\nIII. denizlerin derinliği\n\nunsurlarından hangilerinin olumlu etkilenmesi beklenir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_14.svg", "b",
           "Parklar ve yeşil alanlar hem insanlara hem de doğal çevreye yarar sağlar.", "Park sayısı artınca oyun alanları (I) çoğalır, ağaçlar havayı temizler (II). Denizlerin derinliği etkilenmez. Cevap B.",
           {"A": "II de olumlu etkilenir.", "C": "III etkilenmez.", "D": "III etkilenmez."}, cizim=cz("sütun grafiği", "8, 14, 22, 30", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
