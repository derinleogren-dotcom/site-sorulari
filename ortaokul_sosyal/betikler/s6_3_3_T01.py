from s6_3_3_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", isaret=N(6), bant={0: ""})
S.append(Q("Haritada kırmızı daire, 751'de Abbasiler ile Çin arasında yapılan Talas Savaşı'nın yerini göstermektedir. Numaralar bazı şehirleri göstermektedir.\n\nDivanü Lügati't-Türk'ün yazarı Kaşgarlı Mahmut'un adını aldığı, Karahanlıların önemli merkezlerinden olan şehir hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "5"], "A", "orta", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Kaşgar, Karahanlıların önemli kültür merkezlerinden biridir.", "Kaşgar, Talas'ın güneydoğusunda, Doğu Türkistan'dadır; haritada 1 numarayla gösterilmiştir. Cevap A.",
           {"B": "2 numara Karahanlıların bir başka merkezi olan Balasagun'dur.", "C": "3 numara Buhara'dır.", "D": "5 numara Gazneli Devleti'nin merkezi Gazne'dir."}, cizim=cz("harita", "Talas ve merkezler (V01)")))

G[f"{T}_02"] = vv("V02", isaret=N(4))
S.append(Q("Görselde Türklerin İslamiyet'i kabul etmeden önceki (solda) ve sonraki (sağda) hayatlarından bazı örnekler satırlar hâlinde eşleştirilmiştir. 4. satırın solunda, eski Türklerin ölüleri için yaptığı toprak yığını biçimindeki mezar (kurgan) vardır.\n\n4. satırın sağındaki boş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kümbet", "Kervansaray", "Medrese", "Minare"], "A", "orta", "Tip3h", "görselli + tamamlama", "şema", f"gorseller/{T}_02.svg", "ç",
           "Eski Türklerin mezar geleneği İslamiyet'ten sonra kümbet ve türbelerle sürmüştür.", "Kurgan bir mezar yapısıdır. İslamiyet'ten sonra bu geleneğin yerini alan mezar yapısı kümbettir. Cevap A.",
           {"B": "Kervansaray konaklama yapısıdır; 3. satırda çadırın karşılığıdır.", "C": "Medrese eğitim kurumudur.", "D": "Minare caminin bir bölümüdür; mezar yapısı değildir."}, cizim=cz("önce-sonra", "Değişim (V02)")))

G[f"{T}_03"] = vv("V04", bant={0: "751", 1: "Talas Savaşı", 2: "840", 3: "Karahanlı Devleti kuruldu", 4: "X. yüzyıl", 5: "Karahanlılar İslamiyet'i kabul etti", 6: "1040", 7: "?"})
S.append(Q("Görseldeki zaman şeridinde Türk-İslam tarihindeki bazı önemli olaylar verilmiştir. Son olayın açıklaması boş bırakılmıştır.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Dandanakan Savaşı yapıldı", "Malazgirt Savaşı yapıldı", "Uygur Devleti kuruldu", "Kutadgu Bilig yazıldı"], "A", "orta", "Tip5c", "görselli + kronoloji", "şema", f"gorseller/{T}_03.svg", "a",
           "1040 Dandanakan Savaşı'yla Büyük Selçuklu Devleti güçlenmiştir.", "1040 yılında Selçuklular ile Gazneliler arasında Dandanakan Savaşı yapılmıştır. Cevap A.",
           {"B": "Malazgirt Savaşı 1071'de yapılmıştır.", "C": "Uygur Devleti 744'te kurulmuştur; şeritteki ilk olaydan öncedir.", "D": "Kutadgu Bilig 1069-1070'te yazılmıştır."}, cizim=cz("zaman şeridi", "Olaylar (V04)")))

G[f"{T}_04"] = vv("V06", isaret=N(6), bant={0: "Yazılı kaynak", 1: "Yazısız kaynak"})
S.append(Q("Görselde Türk-İslam tarihine ait bazı kaynaklar numaralı kartlarda verilmiştir: 1 yazıtlı taş, 2 kitap, 3 sikkeler, 4 kervansaray, 5 çini tabak, 6 kümbet. Sikkelerin üzerinde hükümdarın adı ve yazılar bulunmaktadır.\n\nYazısız kaynak kutusuna konulması gereken kartlar aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["4, 5 ve 6", "1, 2 ve 3", "3, 4 ve 5", "1, 4 ve 6"], "A", "orta", "Tip2d", "görselli + sınıflama", "kart", f"gorseller/{T}_04.svg", "a",
           "Üzerinde yazı bulunan kaynaklar yazılı, bulunmayanlar yazısız kaynaktır.", "Yazıtlı taş, kitap ve üzerinde yazı bulunan sikkeler yazılı kaynaktır. Kervansaray, çini tabak ve kümbet yazısız kaynaktır. Cevap A.",
           {"B": "Bunların hepsi yazılı kaynaktır.", "C": "Sikkelerin üzerinde yazı vardır; yazılı kaynaktır.", "D": "Yazıtlı taş yazılı kaynaktır."}, cizim=cz("kartlar", "Kaynaklar (V06)")))

G[f"{T}_05"] = tablo_svg(["No", "Alan", "İslamiyet'ten önce", "İslamiyet'ten sonra"], [["1", "Yazı", "Kök Türk alfabesi", "Arap alfabesi"], ["2", "Hükümdar unvanı", "Kağan, han", "Sultan, han"], ["3", "Takvim", "12 Hayvanlı Türk Takvimi", "Hicri takvim de kullanıldı"], ["4", "Yaşam biçimi", "Çoğunlukla göçebe", "Hep göçebe kaldılar"]], genis=[70, 230, 330, 370], ust="Defne'nin tablosu")
S.append(Q("Defne, İslamiyet'in kabulüyle Türklerin hayatında görülen bazı değişimleri bir tabloya yazmıştır.\n\nDefne topladığı bilgileri kaynaklarla karşılaştırdığında hangi satırı düzeltmelidir?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "İslamiyet'ten sonra Türkler arasında yerleşik hayat ve şehirleşme artmıştır.", "İslamiyet'ten sonra cami, medrese, kervansaray gibi yapılarla şehir hayatı gelişmiş, yerleşik hayat yaygınlaşmıştır. 4. satır düzeltilmelidir. Cevap A.",
           {"B": "Türkler İslamiyet'ten sonra Arap alfabesini kullanmıştır.", "C": "Selçuklu hükümdarları sultan unvanını kullanmıştır.", "D": "Hicri takvim de kullanılmaya başlanmıştır."}, cizim=cz("tablo", "Değişim tablosu", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("İslamiyet'ten önce", ["Kök Türk ve Uygur alfabeleri", "Taşa kazınan yazıtlar", "Devlet işleri kurultayda"]), ("İslamiyet'ten sonra", ["Arap alfabesi", "Kâğıda yazılan kitaplar", "Medreselerde eğitim"]))
S.append(Q("Görselde Türklerin İslamiyet'i kabul etmeden önceki ve sonraki hayatlarından bazı örnekler karşılaştırılmıştır.\n\nBu karşılaştırmaya göre aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Türkler yeni dinin etkisiyle yazı ve eğitim alanında yeni uygulamalar benimsemiştir.", "Türkler eski geleneklerinin hepsini değiştirmeden korumuştur.", "Türkler yazıyı ilk kez İslamiyet'ten sonra öğrenmiştir.", "Türkler İslamiyet'ten sonra eğitime önem vermemiştir."], "A", "orta", "Tip3b", "görselli + çıkarım", "tablo", f"gorseller/{T}_06.svg", "a",
           "İslamiyet'in kabulü Türklerin yazı, eğitim ve kültür hayatında değişime yol açmıştır.", "Alfabe değişmiş, kitaplar ve medreseler ortaya çıkmıştır. Bu, yazı ve eğitimde yeni uygulamaların benimsendiğini gösterir. Cevap A.",
           {"B": "Karşılaştırma alfabe ve eğitimde değişim olduğunu gösterir.", "C": "Türkler daha önce Kök Türk ve Uygur alfabelerini kullanıyordu.", "D": "Medreselerde eğitim verilmeye başlanmıştır."}, cizim=cz("karşılaştırma", "Önce ve sonra", "kod (svg)")))

S.append(Q("Divanü Lügati't-Türk ile ilgili şu ifadeler verilmiştir:\n\nI. Kaşgarlı Mahmut tarafından yazılmıştır.\nII. Araplara Türkçe öğretmek amacıyla yazılmıştır.\nIII. Hükümdarlara devlet yönetimi hakkında öğütler veren bir eserdir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Divanü Lügati't-Türk, Türkçe-Arapça bir sözlüktür.", "Eseri Kaşgarlı Mahmut yazmıştır (I) ve amacı Araplara Türkçe öğretmektir (II). Devlet yönetimiyle ilgili öğütler Kutadgu Bilig'dedir (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "III Kutadgu Bilig'le ilgilidir.", "D": "III yanlıştır; I doğrudur."}))

S.append(Q("Türkler X. yüzyıldan itibaren büyük topluluklar hâlinde İslamiyet'i kabul etmiştir.\n\nAşağıdakilerden hangisi İslamiyet'in kabulünden sonra Türklerde görülen değişimlerden biri değildir?",
           ["Türkçenin tamamen bırakılıp yalnızca Arapça konuşulması", "Arap alfabesinin kullanılmaya başlanması", "Cami ve medrese gibi yapıların yapılması", "Arapça ve Farsça bazı kelimelerin Türkçeye girmesi"], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "ç",
           "Türkler İslamiyet'i kabul ettikten sonra da dillerini korumuştur.", "Türkler Türkçeyi bırakmamış; Kutadgu Bilig, Divan-ı Hikmet gibi Türkçe eserler yazılmıştır. Cevap A.",
           {"B": "Türkler İslamiyet'ten sonra Arap alfabesini kullanmıştır.", "C": "Cami ve medreseler yapılmıştır.", "D": "Türkçeye Arapça ve Farsça kelimeler girmiştir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Zeynep", "İslamiyet'i kabul eden Türkler eski geleneklerinin hepsini bıraktı.", dict(kiz=True, giysi=PAL[2], sac=1)), ("Emre", "Bence bazı eski gelenekler yeni biçimlerle sürdü.", dict(kiz=False, giysi=PAL[0], sac=0))])
S.append(Q("Görselde Zeynep ve Emre, İslamiyet'in kabulünden sonra Türklerde görülen değişimi tartışmaktadır.\n\nEmre'nin görüşünü desteklemek için kullanılabilecek en uygun örnek aşağıdakilerden hangisidir?",
           ["Kümbetlerin biçiminin eski Türk çadırlarına benzemesi", "Arap alfabesinin kullanılmaya başlanması", "Şehirlerde camilerin yapılması", "Medreselerde eğitim verilmesi"], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Eski Türk gelenekleri İslamiyet'ten sonra yeni biçimlerle sürmüştür.", "Kümbetlerin gövdesi ve konik çatısı eski Türk çadırlarını andırır. Bu, eski geleneğin yeni bir yapıda sürdüğünü gösterir. Cevap A.",
           {"B": "Bu bir değişimdir; eski bir geleneğin sürdüğünü göstermez.", "C": "Camiler İslamiyet'le gelen yeni yapılardır.", "D": "Medreseler İslamiyet'ten sonra kurulan yeni kurumlardır."}, cizim=cz("konuşma balonu", "Zeynep ve Emre", "kod (svg)")))

S.append(Q("Karahanlılar ve Selçuklular, ticaret yolları üzerine çok sayıda kervansaray yaptırmıştır. Kervansaraylarda farklı bölgelerden gelen tüccarlar konaklar, mallarını korur, haber ve bilgi alışverişi yapardı.\n\nBu yapılar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ticaret ve farklı kültürler arasındaki etkileşim yavaşlardı.", "Ticaret tamamen dururdu.", "Şehirler hiç kurulmazdı.", "Camiler yapılamazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "ç",
           "Kervansaraylar ticaretin ve kültürel etkileşimin gelişmesine katkı sağlamıştır.", "Kervansaraylar güvenli konaklama ve bilgi alışverişi sağladığından olmasaydı ticaret ve kültürel etkileşim yavaşlardı. Cevap A.",
           {"B": "Ticaret zorlaşırdı ama tamamen durmazdı; bu aşırı bir genellemedir.", "C": "Şehirlerin kurulması yalnızca kervansaraylara bağlı değildir.", "D": "Camilerin yapılması kervansaraylara bağlı değildir."}))

S.append(Q("XI. yüzyılda İslam dünyasında bilim dili Arapça, edebiyat dili ise çoğunlukla Farsçaydı. Buna rağmen Yusuf Has Hacib, Kutadgu Bilig adlı eserini Türkçe yazmıştır.\n\nBu durumun dönemin koşulları içindeki önemini en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Türklerin kendi dillerine önem verdiğini göstermiş, Türkçenin bir edebiyat ve kültür dili olarak gelişmesine katkı sağlamıştır.", "Eserin yalnızca Araplar tarafından okunması amaçlanmış, bu nedenle eser Türkler arasında hiç okunmamıştır.", "Türkçenin Arapçanın yerini alarak İslam dünyasının tek bilim dili hâline gelmesini sağlamış ve Arapça eserlerin yazımını durdurmuştur.", "Farsçanın Türkler arasında yasaklanmasına yol açmış, bundan sonra Türk ülkelerinde Farsça hiçbir eser yazılmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Kutadgu Bilig, Türkçenin edebiyat dili olarak gelişmesinde önemli bir eserdir.", "Arapça ve Farsçanın yaygın olduğu bir dönemde eserin Türkçe yazılması, Türkçeye verilen önemi gösterir ve Türkçenin edebiyat dili olarak gelişmesine katkı sağlar. Cevap A.",
           {"B": "Eser Türkçe yazıldığı için Türkler tarafından okunmuştur; Araplara yönelik eser Divanü Lügati't-Türk'tür.", "C": "Arapça bilim dili olmayı sürdürmüştür.", "D": "Farsça eserler yazılmaya devam etmiştir."}))

S.append(Q("XII. yüzyılda yaşayan Ahmet Yesevi'nin öğüt veren şiirlerinin toplandığı eser aşağıdakilerden hangisidir?",
           ["Divan-ı Hikmet", "Kutadgu Bilig", "Divanü Lügati't-Türk", "Atabetü'l-Hakayık"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Divan-ı Hikmet, Ahmet Yesevi'nin hikmetlerinden oluşur.", "Ahmet Yesevi'nin öğüt veren şiirleri Divan-ı Hikmet'te toplanmıştır. Cevap A.",
           {"B": "Kutadgu Bilig'i Yusuf Has Hacib yazmıştır.", "C": "Divanü Lügati't-Türk'ü Kaşgarlı Mahmut yazmıştır.", "D": "Atabetü'l-Hakayık'ı Edip Ahmet Yükneki yazmıştır."}))

G[f"{T}_13"] = sutun_grafik("Bir müzedeki Karahanlı eserleri (temsilî)", ["Sikke", "Seramik", "Kitap", "Mimari parça"], [18, 12, 6, 9], eksen="Eser sayısı", ymax=20, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir müzede sergilenen Karahanlılara ait eserlerin türlerine göre sayıları verilmiştir.\n\nGrafiğe göre sikke sayısı, kitap sayısının kaç katıdır?",
           ["3", "2", "6", "12"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikteki iki değer bölme işlemiyle karşılaştırılır.", "Sikke 18, kitap 6'dır. 18 ÷ 6 = 3. Cevap A.",
           {"B": "Sikke ile mimari parçanın oranıdır.", "C": "Kitap sayısıdır.", "D": "Sikke ile kitap arasındaki farktır."}, cizim=cz("sütun grafik", "Karahanlı eserleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Talas Savaşı (751)"), ("2", "Türk-Arap ilişkilerinin artması"), ("3", "?"), ("4", "Karahanlıların İslamiyet'i kabul etmesi")], yon='yatay')
S.append(Q("Görseldeki akışta Türklerin İslamiyet'i kabul etme süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["İslamiyet'in Türk boyları arasında yayılması", "Malazgirt Savaşı'nın yapılması", "Kutadgu Bilig'in yazılması", "Kök Türk Devleti'nin kurulması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Talas Savaşı'ndan sonra artan ilişkiler İslamiyet'in Türkler arasında yayılmasını kolaylaştırmıştır.", "Türk-Arap ilişkileri arttıkça İslamiyet Türk boyları arasında yayılmış, sonunda Karahanlılar İslamiyet'i kabul etmiştir. Cevap A.",
           {"B": "Malazgirt Savaşı 1071'de, bu süreçten sonra yapılmıştır.", "C": "Kutadgu Bilig XI. yüzyılda, Karahanlıların İslamiyet'i kabulünden sonra yazılmıştır.", "D": "Kök Türk Devleti 552'de, Talas Savaşı'ndan önce kurulmuştur."}, cizim=cz("akış", "İslamiyet'in kabulü", "kod (svg)")))

anahtar_s(S, 3301, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
