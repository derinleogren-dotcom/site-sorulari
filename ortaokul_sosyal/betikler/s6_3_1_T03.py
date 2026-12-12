from s6_3_1_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V01", isaret=N(3), bant={0: ""})
S.append(Q("Haritada Türklerin anayurdu Türkistan sarı, Anadolu turuncu renkle gösterilmiştir. Kırmızı nokta Orhun Vadisi'ni, oklar göç yönlerini göstermektedir.\n\nHaritaya göre aşağıdakilerden hangisi söylenebilir?",
           ["Türkler Türkistan'dan batıya doğru göç etmiştir.", "Türkler Anadolu'dan doğuya göç ederek Türkistan'a ulaşmıştır.", "Orhun Vadisi Anadolu'da bulunmaktadır.", "Türkistan bugün tek bir ülkenin sınırları içindedir."], "A", "kolay", "Tip3e", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "c",
           "Haritadaki okların yönü göçün yönünü gösterir.", "Oklar Türkistan'dan batıya, Anadolu'ya doğrudur. Cevap A.",
           {"B": "Okların yönü doğudan batıyadır.", "C": "Kırmızı nokta Türkistan'ın doğusundadır.", "D": "Sarı alan birden çok ülkeyi kapsar."}, cizim=cz("harita", "Anayurt (V01)")))

G[f"{T}_02"] = vv("V05", isaret={i: "" for i in range(8)})
S.append(Q("Görselde Türklerin kullandığı 12 hayvanlı takvim gösterilmiştir. Bu takvimde her yıl bir hayvanın adıyla anılır ve aynı hayvanın yılı 12 yılda bir tekrar gelir.\n\n2021 yılı sığır yılıdır. Görseldeki takvimde sığır ve koyun dilimlerinin yerine bakarak 2021'den sonraki ilk koyun yılını bulunuz.",
           ["2027", "2026", "2028", "2033"], "A", "orta", "Tip5c", "görselli + işlem", "çark", f"gorseller/{T}_02.svg", "d",
           "12 hayvanlı takvimde aynı hayvanın yılı 12 yılda bir gelir.", "Takvimde sığır 2. dilimde, koyun 8. dilimdedir; aralarında 6 yıl vardır. 2021 + 6 = 2027. Cevap A.",
           {"B": "Dilimler sayılırken bir eksik sayılmıştır.", "C": "Dilimler sayılırken bir fazla sayılmıştır.", "D": "Bu, bir sonraki sığır yılıdır."}, cizim=cz("takvim çarkı", "12 hayvanlı takvim (V05)")))

G[f"{T}_03"] = v10_adlar(["Defne", "Emre"])
S.append(Q("Görselde Defne ve Emre kütüphanede Kök Türkler hakkında bilgi toplamaktadır. Masada Orhun Yazıtları'ndan birinin fotoğrafı, bir kitap ve bir büyüteç vardır.\n\nFotoğraftaki yazıtlı taş anıt, aşağıdaki kaynak türlerinden hangisine örnektir?",
           ["Yazılı kaynak", "Sözlü kaynak", "Günümüzde yazılmış bir roman", "Bir kişinin anısı"], "A", "kolay", "Tip4d", "görselli + kavram", "resim", f"gorseller/{T}_03.svg", "c",
           "Üzerinde yazı bulunan tarihî belgeler yazılı kaynaktır.", "Orhun Yazıtları taşlara kazınmış yazılardır; yazılı kaynağa örnektir. Cevap A.",
           {"B": "Sözlü kaynaklar destan ve hikâye gibi anlatılarak aktarılan kaynaklardır.", "C": "Yazıt o döneme ait bir belgedir; günümüzde yazılmamıştır.", "D": "Anı, bir kişinin yaşadıklarını anlatmasıdır."}, cizim=cz("sahne", "Kütüphane (V10)")))

G[f"{T}_04"] = vv("V11", bant={0: "K", 1: "L", 2: "M", 3: "N"})
S.append(Q("Görseldeki akışta bir araştırmanın aşamaları K, L, M ve N kutularıyla sırasıyla gösterilmiştir. Bir öğrencinin Uygurlarla ilgili araştırmasının adımları karışık olarak verilmiştir:\n\nI. Kaynaklardan Uygur matbaası hakkında bilgi toplar.\nII. \"Uygurlar kitaplarını nasıl basmıştı?\" diye sorar.\nIII. Uygurların kitaplarını merak eder.\nIV. Topladığı bilgilerden \"Uygurlar yazılı kültüre önem vermiştir.\" çıkarımını yapar.\n\nBu adımlar K'den N'ye doğru hangi sırayla yazılmalıdır?",
           ["III, II, I, IV", "II, III, I, IV", "III, I, II, IV", "I, II, III, IV"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_04.svg", "a",
           "Sorgulama merak, soru, bilgi toplama ve çıkarım aşamalarıyla ilerler.", "Önce merak edilir (III), sonra soru sorulur (II), kaynaklardan bilgi toplanır (I) ve çıkarım yapılır (IV). Cevap A.",
           {"B": "Soru sormadan önce konu merak edilmelidir.", "C": "Bilgi toplamadan önce soru sorulmalıdır.", "D": "Araştırma bilgi toplamayla başlamaz."}, cizim=cz("akış", "Sorgulama (V11)")))

G[f"{T}_05"] = vv("V08", bant={0: "MÖ 220", 1: "", 2: "552", 3: "", 4: "744", 5: ""})
S.append(Q("Görseldeki zaman şeridinde Türkistan'da kurulan üç Türk devletinin kuruluş yılları ve simgeleri verilmiş, devlet adları yazılmamıştır.\n\nYazıtlı taş simgesi ve 552 yılı hangi devleti göstermektedir?",
           ["Kök Türk", "Asya Hun", "Uygur", "Avar"], "A", "kolay", "Tip2a", "görselli + eşleştirme", "şema", f"gorseller/{T}_05.svg", "c",
           "Kök Türkler 552'de kurulmuş ve Orhun Yazıtlarını dikmiştir.", "552'de kurulan ve yazıtlarıyla bilinen devlet Kök Türklerdir. Cevap A.",
           {"B": "Asya Hunları MÖ 220'de kurulmuştur; simgesi otağdır.", "C": "Uygurlar 744'te kurulmuştur; simgesi kitaptır.", "D": "Avarlar bu şeritte yer almaz; 552'de kurulan devlet Kök Türklerdir."}, cizim=cz("zaman şeridi", "Devletler (V08)")))

G[f"{T}_06"] = tablo_svg(["No", "Kaynak", "Türü"], [["1", "Orhun Yazıtları", "Yazılı kaynak"], ["2", "Dilden dile anlatılan Oğuz Kağan Destanı", "Sözlü kaynak"], ["3", "Kazıda bulunan bir ok ucu", "Kalıntı (buluntu)"], ["4", "Çinli bir tarihçinin yazdığı kayıt", "Sözlü kaynak"]], genis=[80, 600, 320], ust="Defne'nin kaynak tablosu")
S.append(Q("Defne, ilk Türk devletleriyle ilgili kullandığı kaynakları türlerine göre bir tabloya yazmıştır.\n\nDefne'nin tablosunda hangi satırda hata vardır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Yazıyla kaydedilmiş belgeler yazılı kaynaktır.", "Çinli tarihçinin yazdığı kayıt yazıyla tutulmuştur; sözlü değil yazılı kaynaktır. Cevap A.",
           {"B": "Orhun Yazıtları yazılı kaynaktır.", "C": "Dilden dile anlatılan destan sözlü kaynaktır.", "D": "Kazıda bulunan eşya kalıntıdır."}, cizim=cz("tablo", "Kaynak türleri", "kod (svg)")))

S.append(Q("Asya Hun Devleti ile ilgili şu ifadeler verilmiştir:\n\nI. Türkistan'da kurulan ilk Türk devletlerindendir.\nII. Mete Han döneminde ordu onlu sisteme göre düzenlenmiştir.\nIII. Yerleşik hayata geçen ilk Türk devletidir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "c",
           "Asya Hunları göçebe yaşamış, Mete Han orduyu onlu sisteme göre düzenlemiştir.", "I ve II doğrudur. Yerleşik hayata geçen ilk Türk devleti Uygurlardır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III Uygurlarla ilgilidir.", "D": "III yanlıştır."}))

S.append(Q("İlk Türk devletlerinin bazı katkıları günümüze kadar ulaşmıştır.\n\nAşağıdakilerden hangisi ilk Türk devletlerinden günümüze ulaşan katkılardan biri değildir?",
           ["Yazılı bir anayasayla yönetim", "Orduda onlu düzene dayanan birlikler", "Önemli kararların danışılarak alınması geleneği", "Keçeden çadır yapımı ve atlı yaşam kültürü"], "A", "kolay", "Tip3a", "olumsuz + ilişki", "metin", None, "d",
           "Onlu düzen, danışma geleneği ve dokumacılık ilk Türk devletlerinden günümüze ulaşmıştır.", "İlk Türk devletlerinde yazılı anayasa yoktu; düzen yazısız hukuk (töre) ile sağlanırdı. Cevap A.",
           {"B": "Onlu sistem günümüz ordu düzeninin temellerindendir.", "C": "Kurultay danışma geleneğine örnektir.", "D": "Keçe çadır ve atlı yaşam göçebe Türklerden günümüze ulaşan kültür unsurlarıdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Uygurlar tahta baskıyla kâğıda yazı basmıştır. Bu yüzden Uygur döneminde kitap sayısı artmış olabilir.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Ece'nin Uygurlarla ilgili yaptığı bir çıkarım verilmiştir.\n\nEce'nin çıkarımını destekleyen bilgi aşağıdakilerden hangisidir?",
           ["Uygur şehirlerinde kütüphanelerin bulunduğu bilinmektedir.", "Uygur Devleti 744 yılında kurulmuştur.", "Kök Türkler Orhun Yazıtlarını taşlara kazımıştır.", "Asya Hunları orduyu onlu sisteme göre düzenlemiştir."], "A", "orta", "Tip3b", "görselli + kanıt", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Bir çıkarım, onunla doğrudan ilgili bir bilgiyle desteklenir.", "Kütüphanelerin varlığı çok sayıda kitap bulunduğunu gösterir; Ece'nin çıkarımını doğrudan destekler. Cevap A.",
           {"B": "Doğru bir bilgidir ama kitap sayısıyla ilgili değildir.", "C": "Kök Türklerle ilgilidir; Uygur kitaplarıyla ilgili değildir.", "D": "Asya Hunlarıyla ilgilidir."}, cizim=cz("konuşma balonu", "Ece'nin çıkarımı", "kod (svg)")))

S.append(Q("Mete Han, Asya Hun ordusunu onar, yüzer ve biner kişilik birliklere ayırmış, her birliğin başına bir komutan getirmiştir.\n\nMete Han orduyu bu şekilde düzenlemeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Büyük ordunun yönetilmesinin ve komutların iletilmesinin zorlaşması", "Asya Hun Devleti'nin hiç kurulmamış olması", "Askerlerin sayısının kendiliğinden artması", "Orhun Yazıtlarının daha önce dikilmesi"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Düzenli birlikler, büyük bir ordunun kolay yönetilmesini sağlar.", "Onlu sistem komutların kademe kademe iletilmesini sağlar. Bu düzen olmasaydı büyük bir orduyu yönetmek zorlaşırdı. Cevap A.",
           {"B": "Devlet onlu sistemden önce kurulmuştur.", "C": "Ordu düzeni asker sayısını artırmaz.", "D": "Orhun Yazıtları Kök Türklere aittir; ordu düzeniyle ilgili değildir."}))

S.append(Q("Orhun Yazıtları, Kök Türkler döneminde taşlara kazınmış yazılardır.\n\nOrhun Yazıtlarının medeniyetimiz için önemini en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Türkçe yazılmış en eski belgelerdendir ve Kök Türk tarihini onların kendi anlatımıyla öğrenmemizi sağlar.", "Uygurların tahta baskıyla bastığı kitaplardır ve Türklerin yerleşik hayata geçişini anlatan ilk eserlerdir.", "Çinli tarihçilerin Türkler hakkında yazdığı kayıtlardır ve bu nedenle Türklerin kendi görüşlerini hiç yansıtmaz.", "Mete Han'ın orduyu düzenlerken kullandığı askerî tablolardır ve yalnızca birliklerdeki asker sayılarını gösterir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "d",
           "Orhun Yazıtları Türklerin kendi diliyle yazılmış en eski belgelerdendir.", "Yazıtlar Türkçe yazılmıştır ve Kök Türklerin olaylarını kendi bakış açılarıyla anlatır. Cevap A.",
           {"B": "Tahta baskı kitaplar Uygurlara aittir; yazıtlar taşa kazınmıştır.", "C": "Yazıtlar Kök Türklerin kendi anlatımıdır.", "D": "Yazıtlar ordu tablosu değildir; tarihî olayları anlatır."}))

S.append(Q("Eski Türklerde mezarların yanına dikilen ve ölen kişinin hayattayken yendiği düşmanları temsil ettiğine inanılan taşlara ne ad verilir?",
           ["Balbal", "Töre", "Kurultay", "Otağ"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "c",
           "Balbal, mezarların yanına dikilen taşlardır.", "Ölen kişinin yendiği düşmanları temsil eden mezar taşlarına balbal denir. Cevap A.",
           {"B": "Töre yazısız hukuk kurallarıdır.", "C": "Kurultay devlet meclisidir.", "D": "Otağ hükümdar çadırıdır."}))

G[f"{T}_13"] = yatay_grafik("Defne'nin kaynaklardan topladığı bilgi sayısı", ["Ansiklopedi", "Ders kitabı", "İnternet sitesi", "Müze broşürü"], [8, 6, 10, 4], eksen="Bilgi sayısı", xmax=12, adim=2)
S.append(Q("Grafikte Defne'nin ilk Türk devletleriyle ilgili farklı kaynaklardan topladığı bilgi sayıları verilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["En çok bilgi internet sitesinden toplanmıştır.", "En az bilgi ansiklopediden toplanmıştır.", "Ders kitabından toplanan bilgi, müze broşüründen toplanandan azdır.", "Defne toplam 20 bilgi toplamıştır."], "A", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki değerler karşılaştırılarak yorum yapılır.", "En uzun çubuk internet sitesine (10) aittir. Cevap A.",
           {"B": "En az bilgi müze broşüründen (4) toplanmıştır.", "C": "Ders kitabı 6, müze broşürü 4'tür.", "D": "Toplam 8 + 6 + 10 + 4 = 28'dir."}, cizim=cz("yatay çubuk grafik", "Kaynaklar", "kod (svg)")))

G[f"{T}_14"] = kavram("Uygur Devleti", [("Kuruluş", "552"), ("Yaşam", "Yerleşik"), ("Katkı", "Tahta baskı"), ("Alfabe", "Uygur alfabesi")])
S.append(Q("Görseldeki kavram haritasında Uygur Devleti ile ilgili bilgiler verilmiştir.\n\nKavram haritasının hangi dalında yanlış bilgi vardır?",
           ["Kuruluş", "Yaşam", "Katkı", "Alfabe"], "A", "orta", "Tip3h", "görselli + hata bulma", "şema", f"gorseller/{T}_14.svg", "ç",
           "Uygur Devleti 744'te kurulmuştur.", "552 Kök Türklerin kuruluş yılıdır; Uygurlar 744'te kurulmuştur. Cevap A.",
           {"B": "Uygurlar yerleşik hayata geçmiştir.", "C": "Uygurlar tahta baskı kullanmıştır.", "D": "Uygurlar Uygur alfabesini kullanmıştır."}, cizim=cz("kavram haritası", "Uygur", "kod (svg)")))

anahtar_s(S, 3103, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
