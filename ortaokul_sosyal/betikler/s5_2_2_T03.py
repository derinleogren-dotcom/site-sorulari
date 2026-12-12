from s5_2_2_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V18", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(Q("Görselde bir yerleşim yerindeki ulaşımın geçmişteki ve bugünkü durumu verilmiştir.\n\nBu değişimin insanların yaşamına etkisi aşağıdakilerden hangisidir?",
           ["Başka yerlere daha kısa sürede ulaşılması", "Tarlaların daha geç sürülmesi", "Yolculukların daha uzun sürmesi", "Köyden hiç çıkılmaması"], "A", "kolay", "Tip4d", "görselli + sonuç", "resim", f"gorseller/{T}_01.svg", "b",
           "Ulaşımdaki gelişmeler insanların yaşamını kolaylaştırır.", "Kağnının yerini hızlı tren almıştır; yolculuklar kısalmıştır. Cevap A.",
           {"B": "Görselde tarla sürme yoktur.", "C": "Tren yolculuğu kısaltır.", "D": "Ulaşım kolaylaşınca yolculuk artar."}, cizim=cz("önce/sonra", "Kağnı → tren (V18)")))

G[f"{T}_02"] = vv("V23", bant={0: "Esnaf", 1: "Ece", 2: "Kerem", 3: ["Eskiden bu sokakta bahçeli", "evler vardı. Şimdi apartmanlar", "ve dükkânlar var."]})
S.append(Q("Görselde Ece ve Kerem'in, mahallelerinde uzun yıllardır çalışan bir esnafla konuştuğu an verilmiştir.\n\nEce ve Kerem'in kullandığı yöntem ve elde ettikleri bilgi aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Gözlem", "Sokağın yönü değişmiştir."], ["Deney", "Bahçeli evler artmıştır."], ["Görüşme", "Sokaktaki konutlar değişmiştir."], ["Görüşme", "Dükkânlar kapanmıştır."]], "C", "orta", "Tip1", "görselli + bağlam", "konuşma", f"gorseller/{T}_02.svg", "ç",
           "Yaşlılarla ve esnafla görüşmek, çevredeki değişimi öğrenmenin yollarındandır.", "Öğrenciler esnafla konuşmuştur (görüşme). Esnaf, bahçeli evlerin yerini apartman ve dükkânların aldığını söylemiştir. Cevap C.",
           {"A": "Öğrenciler soru sormuştur; yön değişimi söylenmemiştir.", "B": "Bahçeli evler azalmıştır.", "D": "Dükkânlar artmıştır."}, sutun=["Yöntem", "Bilgi"], cizim=cz("sahne", "Esnafla görüşme (V23)")))

G[f"{T}_03"] = grafik_y("V05", ["1985", "1995", "2005", "2015"], "Bir ilçenin nüfusu (bin kişi)", 12, carp=10)
S.append(Q("Grafikte bir ilçenin nüfusunun yıllara göre değişimi verilmiştir. Belediye, 2005 ile 2015 arasında artan nüfus için yeni konutlar planlamaktadır.\n\nHer konutta 3 kişi yaşayacağı düşünülürse bu dönemde artan nüfus için kaç konut gerekir?",
           ["3 bin", "10 bin", "30 bin", "90 bin"], "B", "zor", "Tip5c", "grafikli + bağlam", "grafik", f"gorseller/{T}_03.svg", "c",
           "Nüfus artışı, konut ihtiyacını artırarak çevrenin değişmesine yol açar.", "2005'te 80, 2015'te 110 bin kişi vardır; artış 30 bin kişidir. 30 bin ÷ 3 = 10 bin konut. Cevap B.",
           {"A": "30 bin, 3'e bölünmelidir; sonuç 10 bindir.", "C": "30 bin artan kişi sayısıdır.", "D": "Kişi sayısı 3 ile çarpılmamalıdır."}, cizim=cz("sütun grafiği", "Nüfus 30-50-80-110 (V05)")))

G[f"{T}_04"] = vv("V01", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(Q("Görselde bir yerleşim yerinin geçmişteki ve bugünkü görünümü verilmiştir.\n\nBu değişimin olumsuz sonuçlarından biri aşağıdakilerden hangisi olabilir?",
           ["Okula ulaşımın kolaylaşması", "Yeni iş yerlerinin açılması", "Sağlık hizmetlerine kolay ulaşılması", "Gürültünün ve trafiğin artması"], "D", "orta", "Tip3c", "görselli + sonuç", "resim", f"gorseller/{T}_04.svg", "c",
           "Kentleşmenin olumlu sonuçlarının yanında olumsuz sonuçları da vardır.", "Apartmanların ve araçların artması gürültüyü ve trafiği artırır. Diğer seçenekler olumlu sonuçlardır. Cevap D.",
           {"A": "Bu olumlu bir sonuçtur.", "B": "Bu olumlu bir sonuçtur.", "C": "Bu olumlu bir sonuçtur."}, cizim=cz("önce/sonra", "Köy → kent (V01)")))

G[f"{T}_05"] = kavram("Baraj yapıldı", [("Sonuç 1", "Elektrik üretildi"), ("Sonuç 2", "Tarlalar sulandı"), ("Sonuç 3", "Köyler su altında kaldı"), ("Sonuç 4", "Taşkınlar önlendi")])
S.append(Q("Görselde bir akarsu üzerine baraj yapılmasının bazı sonuçları verilmiştir.\n\nBu sonuçlardan hangisi olumsuzdur?",
           ["Elektrik üretildi.", "Tarlalar sulandı.", "Köyler su altında kaldı.", "Taşkınlar önlendi."], "C", "kolay", "Tip4c", "görselli + sınıflandırma", "şema", f"gorseller/{T}_05.svg", "c",
           "Barajların olumlu sonuçlarının yanında olumsuz sonuçları da olabilir.", "Köylerin su altında kalması, insanların evlerini terk etmesine yol açar. Cevap C.",
           {"A": "Elektrik üretimi olumludur.", "B": "Sulama olumludur.", "D": "Taşkınların önlenmesi olumludur."}, cizim=cz("kavram haritası", "Baraj ve 4 sonuç", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["No", "Neden", "Sonuç"], [["1", "Köye yeni yol yapıldı.", "Ulaşım kolaylaştı."], ["2", "Fabrikalar kuruldu.", "Hava kirliliği arttı."], ["3", "Yamaçtaki ağaçlar kesildi.", "Heyelan tehlikesi azaldı."], ["4", "Baraj yapıldı.", "Tarlalar sulandı."]],
                         genis=[100, 450, 450], ust="Neden-sonuç tablosu")
S.append(Q("Tabloda, bir öğrencinin çevredeki değişimlerle ilgili hazırladığı neden-sonuç eşleştirmeleri verilmiştir.\n\nTablodaki eşleştirmelerden hangisi <u>yanlıştır</u>?",
           ["1", "2", "3", "4"], "C", "orta", "Tip3a", "tablolu + olumsuz", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Ağaç kökleri toprağı tutar; ağaçların kesilmesi heyelan ve erozyon tehlikesini artırır.", "Ağaçlar kesilince toprak tutunamaz ve heyelan tehlikesi artar; azalmaz. Cevap C.",
           {"A": "Yol ulaşımı kolaylaştırır.", "B": "Fabrikalar havayı kirletebilir.", "D": "Barajlar sulamada kullanılır."}, kok_tipi="olumsuz", cizim=cz("tablo", "4 neden-sonuç", "kod (svg)")))

G[f"{T}_07"] = vv("V20", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde bir fabrikanın ve çevresinin önceki ve sonraki durumu verilmiştir.\n\nGörseldeki değişimden en olumlu etkilenen doğal unsur aşağıdakilerden hangisidir?",
           ["Hava", "Toprak altındaki madenler", "Denizler", "Dağlar"], "A", "kolay", "Tip3e", "görselli + etkilenen", "resim", f"gorseller/{T}_07.svg", "b",
           "Fabrikaların aldığı önlemler, hava kirliliğini azaltır.", "Önceki görselde koyu duman ve gri gökyüzü, sonrakinde temiz mavi gökyüzü vardır; hava temizlenmiştir. Cevap A.",
           {"B": "Madenler görselde yoktur.", "C": "Görselde deniz yoktur.", "D": "Görselde dağ yoktur."}, cizim=cz("önce/sonra", "Dumanlı → temiz fabrika (V20)")))

G[f"{T}_08"] = vv("V10", bant={0: "Geçmiş", 1: "Bugün"}, bant_kalin=True)
S.append(Q("Tabloda bir ilçedeki orman, ev, fabrika ve otobüs sayılarının geçmişteki ve bugünkü durumu simgelerle gösterilmiştir.\n\nTabloya göre,\nI. Geçmişte hiç fabrika yokken bugün fabrikalar vardır.\nII. Ev sayısı üç katına çıkmıştır.\nIII. Bugün otobüs simgeleri orman simgelerinden fazladır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip5a", "öncüllü + tablolu", "tablo", f"gorseller/{T}_08.svg", "b",
           "Tablolar, değişimi sayılarla karşılaştırmayı sağlar.", "Fabrika 0'dan 2'ye (I), ev 2'den 6'ya, yani üç katına (II) çıkmıştır. Bugün 4 otobüs, 2 orman simgesi vardır (III). Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}, cizim=cz("simgeli tablo", "Geçmiş/bugün (V10)")))

S.append(Q("Aşağıdakilerden hangisinde çevredeki bir değişim, nedeni ve sonucuyla birlikte ifade edilmiştir?",
           ["İlimizde son yıllarda çok sayıda yeni apartman yapılmış ve satışa çıkarılmıştır.",
            "Ovaya fabrikalar kurulduğu için tarım alanları azalmış, havadaki kirlilik artmıştır.",
            "Eskiden köyümüzde taş evler vardı; bugün bunlardan yalnızca birkaçı ayakta duruyor.",
            "Belediye, şehrin merkezinde bulunan eski parkı yeniden düzenlemeye karar vermiştir."], "B", "zor", "Tip3k", "uzun şıklı", "metin", None, "ç",
           "Değişim anlatılırken nedeni (neden oldu) ve sonucu (ne oldu) birlikte belirtilmelidir.", "B'de neden (fabrikaların kurulması) ve sonuçları (tarım alanlarının azalması, kirliliğin artması) birlikte verilmiştir. Cevap B.",
           {"A": "Yalnızca değişim verilmiştir.", "C": "Neden belirtilmemiştir.", "D": "Yalnızca bir karar verilmiştir; sonuç yoktur."}))

G[f"{T}_10"] = vv("V11", bant={0: "Geçmiş", 1: "Bugün"}, bant_kalin=True, yazi=KUZEY)
S.append(Q("Görselde bir kasabanın geçmişteki ve bugünkü kuşbakışı görünümü verilmiştir. Turuncu kareler yapıları, yeşil daireler ağaçları göstermektedir.\n\nGörsele göre kasabada bugün yapılması gereken en uygun çalışma aşağıdakilerden hangisidir?",
           ["Yeni parklar ve yeşil alanlar oluşturmak", "Kalan ağaçları da keserek yeni yapılar yapmak", "Dereyi kurutarak üzerine yol yapmak", "Kasabadaki yolları kapatmak"], "A", "orta", "Tip3h", "görselli + çözüm", "resim", f"gorseller/{T}_10.svg", "c",
           "Yapılaşmanın arttığı yerlerde yeşil alanlar korunmalı ve artırılmalıdır.", "Bugün yapılar çok artmış, ağaçlar azalmıştır. Yeşil alan oluşturmak bu sorunu azaltır. Cevap A.",
           {"B": "Bu, yeşil alanları daha da azaltır.", "C": "Dereyi kurutmak doğal çevreye zarar verir.", "D": "Yolları kapatmak ulaşımı engeller."}, cizim=cz("kuşbakışı", "Kasaba (V11)")))

G[f"{T}_11"] = sutun_grafik("Bir köyün nüfusu", ["1990", "2000", "2010", "2020"], [900, 700, 450, 300], eksen="Kişi sayısı", ymax=1000, adim=100)
S.append(Q("Grafikte bir köyün nüfusunun yıllara göre değişimi verilmiştir.\n\nGrafikteki değişimin nedeni aşağıdakilerden hangisi olabilir?",
           ["Köye yeni fabrikaların kurulması", "Köyde yeni okulların açılması", "Köye kentten göç edilmesi", "Gençlerin iş bulmak için kente göç etmesi"], "D", "orta", "Tip3j", "grafikli", "grafik", f"gorseller/{T}_11.svg", "a",
           "İş imkânlarının az olduğu yerlerden kentlere göç yaşanır.", "Köyün nüfusu sürekli azalmıştır. Bunun nedeni insanların, özellikle gençlerin köyden ayrılmasıdır. Cevap D.",
           {"A": "Fabrika kurulsaydı nüfus artardı.", "B": "Yeni okullar nüfusu azaltmaz.", "C": "Köye göç olsaydı nüfus artardı."}, cizim=cz("sütun grafiği", "900, 700, 450, 300", "kod (svg)")))

G[f"{T}_12"] = vv("V12", bant={0: "Çiftçi", 1: "Dede", 2: ["Fabrikanın atık suyu", "dereye karışıyor."], 3: ["Eskiden bu derede", "balık tutardık."]})
S.append(Q("Görselde, köylerinin yakınına kurulan fabrikayla ilgili konuşan bir çiftçi ile dedenin söyledikleri verilmiştir.\n\nKonuşmaya göre fabrikadan olumsuz etkilenen doğal unsur aşağıdakilerden hangisidir?",
           ["Toprak", "Dere", "Orman", "Dağ"], "B", "kolay", "Tip3b", "görselli + bağlam", "konuşma", f"gorseller/{T}_12.svg", "b",
           "Fabrika atıkları akarsuları kirletebilir.", "Çiftçi atık suyun dereye karıştığını, dede eskiden derede balık tutulduğunu söylemiştir; dere kirlenmiştir. Cevap B.",
           {"A": "Konuşmada toprak geçmemektedir.", "C": "Konuşmada orman geçmemektedir.", "D": "Konuşmada dağ geçmemektedir."}, cizim=cz("sahne", "Çiftçi ve dede (V12)")))

G[f"{T}_13"] = vv("V04", isaret={0: "1", 1: "2", 2: "3"}, bant={0: "1. dönem", 1: "2. dönem", 2: "3. dönem"})
S.append(Q("Görselde bir gölün ve çevresindeki tarlaların üç farklı dönemdeki kuşbakışı görünümü verilmiştir. Sarı dikdörtgenler tarlaları göstermektedir.\n\nGöldeki değişim bu şekilde devam ederse ileride ortaya çıkabilecek sorun aşağıdakilerden hangisidir?",
           ["Tarla sayısının azalarak sıfıra inmesi", "Gölün taşarak tarlaları basması", "Tarlaları sulayacak suyun kalmaması", "Gölün çevresinde ormanların genişlemesi"], "C", "orta", "Tip4a", "görselli + tahmin", "resim", f"gorseller/{T}_13.svg", "c",
           "Doğal kaynakların bilinçsizce kullanılması ileride kaynakların tükenmesine yol açabilir.", "Göl her dönemde küçülmüştür. Bu sürerse göl kuruyabilir ve tarlalar sulanamaz. Cevap C.",
           {"A": "Tarla sayısı artmaktadır.", "B": "Göl küçülmektedir, taşmaz.", "D": "Görselde orman yoktur."}, cizim=cz("kuşbakışı", "Göl küçülüyor (V04)")))

G[f"{T}_14"] = karsilastir(("Doğal nedenler", ["Deprem", "Sel", "Baraj yapımı"]), ("Beşerî nedenler", ["Fabrika kurulması", "Yol yapımı", "Maden çıkarılması"]))
S.append(Q("Görselde Elif'in çevreyi değiştiren nedenleri iki gruba ayırdığı tablo verilmiştir. Öğretmeni, bir nedenin yanlış gruba yazıldığını söylemiştir.\n\nYanlış gruba yazılan neden aşağıdakilerden hangisidir?",
           ["Baraj yapımı", "Sel", "Yol yapımı", "Maden çıkarılması"], "A", "orta", "Tip3d", "görselli + düzeltme", "tablo", f"gorseller/{T}_14.svg", "a",
           "İnsanların yaptığı her çalışma beşerî nedendir.", "Baraj insanlar tarafından yapılır; beşerî nedenler grubuna yazılmalıdır. Cevap A.",
           {"B": "Sel doğal bir olaydır; doğru gruptadır.", "C": "Yol yapımı beşerîdir; doğru gruptadır.", "D": "Maden çıkarma beşerîdir; doğru gruptadır."}, cizim=cz("karşılaştırma", "İki grup neden", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
