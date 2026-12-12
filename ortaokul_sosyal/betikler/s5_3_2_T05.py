from s5_3_2_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V09", bant=V09K)
S.append(Q("Görselde öğretmen, müzedeki Çatalhöyük maketini öğrencilere anlatmaktadır. Öğretmen, burada yaşayan insanların tarım yaptığını, hayvan beslediğini ve yüzlerce yıl aynı yerde yaşadığını söylemiştir.\n\nÖğretmenin anlattığı, insanların sürekli aynı yerde ev yapıp yaşadığı hayat biçimine ne ad verilir?",
           ["Göçebe hayat", "Yerleşik hayat", "Avcı-toplayıcı hayat", "Konar göçer hayat"], "B", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_01.svg", "a",
           "Sürekli aynı yerde ev yapıp yaşamaya yerleşik hayat denir.", "Tarım yapıp aynı yerde yüzlerce yıl yaşayan insanların hayat biçimi yerleşik hayattır. Cevap B.",
           {"A": "Göçebeler sürekli yer değiştirir.", "C": "Avcı-toplayıcılar besin aramak için dolaşır.", "D": "Konar göçerler mevsime göre yer değiştirir."}, cizim=cz("sahne", "Müzede maket (V09)")))

G[f"{T}_02"] = vv("V08", isaret=N6)
S.append(Q("Görselde ilk yerleşimlerde bulunan altı eser numaralandırılmıştır. Bunlar sırasıyla obsidyen, çömlek, buğday, kemik iğne, kilden heykelcik ve damga mühürdür.\n\nNumaralı eserler ile bu eserlerin verdiği bilgilere yönelik eşleştirmelerden hangisi doğrudur?",
           ["1 – Giysi dikildiği", "2 – Hayvan avlandığı", "6 – Eşyaların işaretlendiği", "5 – Tarlaların sulandığı"], "C", "orta", "Tip2a", "görselli + eşleştirme", "resim", f"gorseller/{T}_02.svg", "a",
           "Damga mühürler eşya ya da kumaş işaretlemek, süslemek için kullanılmıştır.", "6 numaradaki damga mühür, eşyaları ya da kumaşları işaretlemek ve süslemek için kullanılmıştır. Cevap C.",
           {"A": "Giysi dikimini kemik iğne (4) gösterir.", "B": "Çömlek, yiyecek saklamak ve pişirmekle ilgilidir.", "D": "Heykelcik inançla ilişkilendirilir."}, cizim=cz("kartlar", "Altı buluntu (V08)")))

G[f"{T}_03"] = vv("V10", bant={0: "Avcılık ve toplayıcılık", 1: "Tarım", 2: "Yerleşik hayat", 3: "Zanaat", 4: "Değiş tokuş"})
S.append(Q("Görselde insanların yaşayışındaki değişim, ok yönüne göre sıralanmıştır.\n\nŞemaya göre değiş tokuşun ortaya çıkmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["İhtiyaçtan fazla ürün ve eşya üretilmesi", "İnsanların mağaralara geri dönmesi", "Avcılığın tamamen yasaklanması", "Yerleşimlerin birbirinden hiç haberi olmaması"], "A", "orta", "Tip3e", "görselli + neden", "şema", f"gorseller/{T}_03.svg", "a",
           "Üretim fazlası, başka ürünlerle değiş tokuş edilir.", "Tarım ve zanaatla insanlar ihtiyaçlarından fazla ürün ve eşya üretmiş, bunları ihtiyaç duydukları başka ürünlerle değiştirmiştir. Cevap A.",
           {"B": "Yerleşik hayattan sonra mağaraya dönülmemiştir.", "C": "Böyle bir yasak yoktur.", "D": "Değiş tokuş yerleşimler arası ilişkiyle olur."}, cizim=cz("akış", "Avcılıktan değiş tokuşa (V10)")))

G[f"{T}_04"] = vv("V11", bant=V11N)
S.append(Q("Görselde bir kazı alanındaki toprak katmanları yukarıdan aşağıya numaralandırılmıştır. 2. katmanda eski bir mermi, 3. katmanda çömlek ve kilden bir heykelcik bulunmuştur.\n\nBu kesite göre aşağıdakilerden hangisi söylenebilir?",
           ["Mermi, çömlekten daha eskidir.", "Meyve suyu bardağı en eski buluntudur.", "Taş balta, mermiden daha yenidir.", "Çömlek, mermiden daha eskidir."], "D", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "b",
           "Aşağıdaki katman, üstündeki katmandan daha eskidir.", "Çömlek 3. katmanda, mermi 2. katmandadır. Daha derindeki çömlek daha eskidir. Cevap D.",
           {"A": "Mermi daha üstte; daha yenidir.", "B": "Meyve suyu bardağı en üstte; en yenidir.", "C": "Taş balta daha derinde; daha eskidir."}, cizim=cz("kesit", "Toprak katmanları (V11)")))

G[f"{T}_05"] = vv("V12", bant={0: ["Kabartmalar", "onların inançlarıyla", "ilgilidir."], 1: ["Kabartmalar çevrelerindeki", "hayvanları anlatan", "resimlerdir."], 2: ["İki görüş de olabilir.", "Yeni kazılar daha çok", "bilgi verecektir."]})
S.append(Q("Görselde soldan sağa Ali, Zeynep ve Emre, Göbeklitepe'deki dikilitaşlarda bulunan hayvan kabartmaları hakkındaki görüşlerini söylemektedir.\n\nEmre'nin tutumu aşağıdakilerden hangisine örnektir?",
           ["Yalnızca kendi görüşünü doğru kabul etmeye", "Farklı görüşlere açık olup yeni kanıtları beklemeye", "Arkadaşlarının görüşlerini dinlemeden reddetmeye", "Konuyu araştırmaya gerek olmadığını düşünmeye"], "B", "orta", "Tip3g", "görselli + bakış açısı", "resim", f"gorseller/{T}_05.svg", "c",
           "Tarihî konularda farklı görüşlere açık olmak ve yeni kanıtlara göre düşünmek gerekir.", "Emre iki görüşün de mümkün olduğunu söylemiş ve yeni kazıların daha çok bilgi vereceğini belirtmiştir. Bu, farklı görüşlere açık olmak ve yeni kanıtları beklemektir. Cevap B.",
           {"A": "Emre iki görüşü de mümkün görmüştür.", "C": "Emre görüşleri reddetmemiştir.", "D": "Emre yeni kazıları beklemektedir."}, cizim=cz("görüş balonları", "Üç öğrenci (V12)")))

G[f"{T}_06"] = vv("V14", bant={0: "Can"})
S.append(Q("Görselde Can, Göbeklitepe'deki dikilitaşların bir benzerinin yanında durmaktadır. Can, \"Bu taşları yapanlar iyi bir iş bölümü yapmış olmalı.\" demiştir.\n\nCan'ın bu düşüncesini destekleyen en güçlü kanıt aşağıdakilerden hangisidir?",
           ["Taşların üzerinde hayvan kabartmaları bulunması", "Taşların Şanlıurfa'da bulunması", "Taşların çok büyük ve ağır olması", "Taşların T harfine benzemesi"], "C", "orta", "Tip3k", "görselli + kanıt", "resim", f"gorseller/{T}_06.svg", "c",
           "Büyük taşları oymak, taşımak ve dikmek iş bölümü gerektirir.", "Bir insandan çok daha büyük ve ağır taşları taşımak ve dikmek için birçok kişinin farklı görevler üstlenmesi gerekir. Cevap C.",
           {"A": "Kabartmalar sanatı ve inancı gösterir.", "B": "Konum iş bölümünü göstermez.", "D": "Biçim iş bölümünü göstermez."}, cizim=cz("sahne", "Dikilitaş ve Can (V14)")))

G[f"{T}_07"] = vv("V15", isaret=N4, bant=V15B)
S.append(Q("Görselde ilk yerleşimlerde bulunan bazı buluntular ve kalıntılar numaralandırılmıştır.\n\nNumaralı buluntulardan hangileri besin üretimiyle ilgilidir?",
           ["1 ve 2", "2 ve 3", "3 ve 4", "1 ve 4"], "A", "orta", "Tip4c", "görselli + sınıflama", "resim", f"gorseller/{T}_07.svg", "a",
           "Tarım ve hayvancılık besin üretimidir.", "1 numaradaki öğütme taşı tahılın öğütülmesini (tarım), 2 numaradaki ağıl hayvancılığı gösterir. Duvar resmi sanatla, dokuma ise giyimle ilgilidir. Cevap A.",
           {"B": "Duvar resmi besin üretimi değildir.", "C": "Duvar resmi ve dokuma besin üretimi değildir.", "D": "Dokuma giyimle ilgilidir."}, cizim=cz("2×2", "Dört buluntu (V15)")))

S.append(Q("Göbeklitepe ve Çatalhöyük ile ilgili şu bilgiler verilmiştir:\n\nI. Göbeklitepe, Çatalhöyük'ten daha eskidir.\nII. Her iki yerleşim de Anadolu'dadır.\nIII. Her iki yerleşimde de yazı kullanılmıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + tarihsel bağlam", "metin", None, "b",
           "Göbeklitepe yaklaşık 12 bin, Çatalhöyük yaklaşık 9 bin yıl öncesine aittir; ikisinde de yazı yoktur.", "Göbeklitepe daha eskidir (I). İkisi de Anadolu'dadır (II). İkisinde de yazı kullanılmamıştır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_09"] = daire_grafik("Sunum konusu seçimi (30 öğrenci)", ["Çatalhöyük (%40)", "Göbeklitepe (%30)", "Çayönü (%20)", "Hacılar (%10)"], [40, 30, 20, 10])
S.append(Q("Bir sınıftaki 30 öğrenci, Anadolu'daki ilk yerleşim yerlerinden birini sunum konusu olarak seçmiştir. Seçimlerin dağılımı daire grafiğinde verilmiştir.\n\nGrafiğe göre Göbeklitepe'yi seçen öğrenci sayısı kaçtır?",
           ["3", "6", "9", "12"], "C", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "a",
           "Yüzdelik dilim, toplamın o kadarlık kısmıdır.", "30'un %30'u 9'dur (30 × 30 ÷ 100 = 9). Cevap C.",
           {"A": "Bu, Hacılar'ı seçen öğrenci sayısıdır.", "B": "Bu, Çayönü'nü seçen öğrenci sayısıdır.", "D": "Bu, Çatalhöyük'ü seçen öğrenci sayısıdır."}, cizim=cz("daire grafiği", "40-30-20-10", "kod (svg)")))

S.append(Q("Anadolu'daki ilk yerleşim yerleri çoğunlukla verimli ovalarda ve su kaynaklarına yakın yerlerde kurulmuştur. Örneğin Çatalhöyük, Konya Ovası'nda bir akarsuyun kenarında kurulmuştur.\n\nBu bilgilerden ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["İnsanlar yerleşim yeri seçerken yalnızca güzel manzaraya ve havanın serinliğine bakmıştır.", "İnsanlar yerleşim yerlerini çoğunlukla yüksek dağların zirvelerine kurmuştur.", "İnsanlar Konya Ovası dışında Anadolu'nun hiçbir yerinde yerleşim kurmamıştır.", "İnsanlar yerleşim yerini seçerken tarım ve su ihtiyacını göz önünde tutmuştur."], "D", "zor", "Tip3l", "uzun şıklı + bağlam", "metin", None, "b",
           "Yerleşim yeri seçiminde verimli toprak ve su en önemli etkenlerdir.", "Verimli ovalar tarım, akarsular su ihtiyacı için önemlidir. İnsanlar yerleşim yerlerini bu ihtiyaçlara göre seçmiştir. Cevap D.",
           {"A": "Metinde manzaradan söz edilmez.", "B": "Metne göre ovalar seçilmiştir.", "C": "Çatalhöyük yalnızca bir örnektir."}))

S.append(Q("Defne, Çatalhöyük'te yaşayan insanların gündelik hayatı hakkında bilgi toplamaktadır.\n\nAşağıdakilerden hangisi bu dönemle ilgili doğrudan kanıt sunan bir kaynaktır?",
           ["Çatalhöyük'te geçen bir çizgi film", "Çatalhöyük'ü anlatan bir çocuk romanı", "Kazıda bulunan bir çömlek", "Arkadaşının hazırladığı sunum"], "C", "orta", "Tip3h", "bağlam + kaynak", "metin", None, "a",
           "O döneme ait buluntular, dönemle ilgili doğrudan kanıttır.", "Kazıda bulunan çömlek o dönemde yaşayan insanların yaptığı gerçek bir eserdir. Diğerleri sonradan hazırlanmış anlatımlardır. Cevap C.",
           {"A": "Çizgi film sonradan hazırlanmış bir anlatımdır.", "B": "Roman hayal ürünü olabilir.", "D": "Sunum başka kaynaklardan derlenmiştir."}))

S.append(Q("İnsanlar avcı-toplayıcı hayattan yerleşik hayata geçtikçe yaşayışlarında birçok değişiklik olmuştur.\n\nAşağıdakilerden hangisi yerleşik hayata geçişin sonuçlarından biri DEĞİLDİR?",
           ["Köylerin kurulması", "Ürünlerin depolanması", "Nüfusun artması", "Yiyecek için sürekli göç edilmesi"], "D", "kolay", "Tip3a", "bilgi + olumsuz", "metin", None, "a",
           "Yerleşik hayatta insanlar aynı yerde yaşar.", "Yerleşik hayatta köyler kurulmuş, ürünler depolanmış, nüfus artmıştır. Sürekli göç ise avcı-toplayıcı hayatın özelliğidir. Cevap D.",
           {"A": "Köyler yerleşik hayatla kurulmuştur.", "B": "Fazla ürünler depolanmıştır.", "C": "Besin artınca nüfus artmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = akis([("1", "Buğday ekildi"), ("2", "?"), ("3", "Taneler öğütüldü"), ("4", "Ekmek pişirildi")])
S.append(Q("Görselde ilk yerleşimlerde buğdaydan ekmek yapılmasına kadar geçen aşamalar verilmiştir.\n\nSoru işaretli aşamaya aşağıdakilerden hangisi yazılmalıdır?",
           ["Çömlekler boyandı", "Ekinler biçildi", "Koyunlar kırkıldı", "Kerpiçler kurutuldu"], "B", "kolay", "Tip3i", "görselli + aşama", "şema", f"gorseller/{T}_13.svg", "a",
           "Tarımda ekimden sonra hasat gelir.", "Ekilen buğday olgunlaşınca biçilir (hasat), sonra taneleri öğütülür. Cevap B.",
           {"A": "Bu, çömlekçilikle ilgilidir.", "C": "Bu, hayvancılıkla ilgilidir.", "D": "Bu, ev yapımıyla ilgilidir."}, cizim=cz("akış", "Buğdaydan ekmeğe", "kod (svg)")))

S.append(Q("Göbeklitepe'de yapılan kazılarda çok sayıda yabani hayvan kemiği ve içine bol miktarda sıvı alabilen büyük taş kaplar bulunmuştur.\n\nBu bilgilere dayanarak ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Göbeklitepe'de insanlar kalabalık gruplar hâlinde toplanmış olabilir.", "Göbeklitepe'de yalnızca tek bir aile yaşamış olabilir.", "Göbeklitepe'de hiç yemek yenmemiş olabilir.", "Göbeklitepe'de hayvanlar evcilleştirilmiş olabilir."], "A", "zor", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Çok sayıda hayvan kemiği ve büyük kaplar, kalabalık topluluklar için hazırlanan yemekleri düşündürür.", "Çok sayıda yabani hayvan kemiği ve büyük taş kaplar, burada birçok insanın bir araya gelip birlikte yemek yediğini düşündürür. Cevap A.",
           {"B": "Tek aile için bu kadar büyük kaplar gerekmez.", "C": "Hayvan kemikleri yemek yenildiğini gösterir.", "D": "Bulunan kemikler yabani hayvanlara aittir."}))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
