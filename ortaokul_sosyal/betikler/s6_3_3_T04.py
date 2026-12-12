from s6_3_3_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V01", isaret=N(6), bant={0: ""})
S.append(Q("Haritada Türk-İslam tarihinde önemli olan bazı şehirler numaralarla, Talas Savaşı'nın yapıldığı yer ise kırmızı daireyle gösterilmiştir.\n\nGazneli Mahmut'un Hindistan seferlerini düzenlediği, Gazneli Devleti'nin merkezi olan şehir hangi numarayla gösterilmiştir?",
           ["5", "6", "3", "4"], "A", "orta", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Gazne, bugünkü Afganistan'dadır ve Gaznelilerin merkezidir.", "Gazne, Hindistan'ın kuzeybatısında, bugünkü Afganistan'dadır; haritada 5 numarayla gösterilmiştir. Cevap A.",
           {"B": "6 numara Bağdat'tır.", "C": "3 numara Buhara'dır.", "D": "4 numara Semerkant'tır."}, cizim=cz("harita", "Merkezler (V01)")))

G[f"{T}_02"] = v03(kutu=["Devlet yönetimi", "Türkçe sözlük", "Ahlak öğütleri"])
S.append(Q("Görselde Karahanlılar döneminde Türk dili ve kültürüyle ilgili yazılmış üç eser temsilî kapaklarla gösterilmiştir. Kırmızı kitap Kutadgu Bilig'i, mavi kitap Divanü Lügati't-Türk'ü temsil etmektedir. Kitapların altındaki kutularda eserlerin konuları yazılıdır.\n\nYeşil kitap aşağıdaki eserlerden hangisini temsil etmektedir?",
           ["Atabetü'l-Hakayık", "Orhun Yazıtları", "Siyasetname", "El-Kanun fi't-Tıb"], "A", "orta", "Tip3h", "görselli + eşleştirme", "şema", f"gorseller/{T}_02.svg", "a",
           "Atabetü'l-Hakayık, Edip Ahmet Yükneki'nin ahlak öğütleri veren Türkçe eseridir.", "Ahlak öğütleri veren ve Karahanlılar döneminde Türkçe yazılan eser Atabetü'l-Hakayık'tır. Cevap A.",
           {"B": "Orhun Yazıtları Kök Türk dönemine aittir; kitap değil taş yazıttır.", "C": "Siyasetname devlet yönetimini anlatan Farsça bir eserdir.", "D": "El-Kanun fi't-Tıb İbn Sina'nın Arapça tıp kitabıdır."}, cizim=cz("kitap kapakları", "Eserler (V03)")))

G[f"{T}_03"] = vv("V06", isaret=N(6))
S.append(Q("Görselde Türk tarihine ait bazı kaynaklar numaralı kartlarda verilmiştir: 1 Kök Türk harfli yazıtlı taş, 2 kitap, 3 Arap harfli sikkeler, 4 kervansaray, 5 çini tabak, 6 kümbet.\n\nBu kaynaklardan hangisi Türklerin İslamiyet'i kabul etmesinden önceki döneme aittir?",
           ["1", "3", "4", "6"], "A", "orta", "Tip2c", "görselli + kaynak", "kart", f"gorseller/{T}_03.svg", "a",
           "Yazıtlı taşlar Kök Türk ve Uygur dönemlerinden kalan kaynaklardır.", "Yazıtlı taş, Orhun Yazıtları gibi İslamiyet'ten önceki dönemin kaynağıdır. Kervansaray ve kümbet İslamiyet'ten sonra yapılmıştır. Cevap A.",
           {"B": "Üzerinde Arap harfleriyle yazı bulunan sikkeler İslamiyet'ten sonraya aittir.", "C": "Kervansaraylar İslamiyet'ten sonra yaygınlaşmıştır.", "D": "Kümbetler İslamiyet'ten sonra yapılan mezar yapılarıdır."}, cizim=cz("kartlar", "Kaynaklar (V06)")))

G[f"{T}_04"] = vv("V10", bant={0: "Çadır", 1: "Kümbet"})
S.append(Q("Görselde eski Türklerin kullandığı bir çadır ile Türk-İslam mimarisinde görülen bir kümbet karşılaştırılmıştır. Kümbetlerin gövdesi ve konik çatısı çadırı andırır.\n\nTürklerin kümbetleri bu biçimde yapmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Eski yaşam biçimlerinden gelen gelenekleri yeni dinle birlikte sürdürmeleri", "Yapı için taş bulamamaları", "Kümbetleri göç ederken yanlarında taşımaları", "Bu biçimin yalnızca Araplar tarafından kullanılması"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_04.svg", "ç",
           "Türkler İslamiyet'i kabul ettikten sonra da eski geleneklerinin bir kısmını sürdürmüştür.", "Kümbetin çadıra benzemesi, Türklerin eski yaşam biçimlerinden gelen geleneği yeni mimaride sürdürdüğünü gösterir. Cevap A.",
           {"B": "Kümbetler taştan yapılmıştır.", "C": "Kümbetler sabit mezar yapılarıdır; taşınmaz.", "D": "Kümbet Türklere özgü bir yapıdır."}, cizim=cz("karşılaştırma", "Çadır ve kümbet (V10)")))

G[f"{T}_05"] = tablo_svg(["Alan", "İslamiyet'ten önce", "İslamiyet'ten sonra"], [["Takvim", "12 Hayvanlı Türk Takvimi", "Hicri takvim"], ["Yazı", "Kök Türk alfabesi", "Arap alfabesi"], ["Dil", "Türkçe", "Türkçe"], ["Hükümdar unvanı", "Kağan", "Sultan"]], genis=[280, 330, 330], ust="Karşılaştırma tablosu")
S.append(Q("Tabloda Türklerin İslamiyet'i kabul etmeden önceki ve sonraki hayatlarından bazı örnekler karşılaştırılmıştır.\n\nTabloya göre hangi alanda temel bir değişim olmamıştır?",
           ["Dil", "Takvim", "Yazı", "Hükümdar unvanı"], "A", "kolay", "Tip5d", "tablolu + karşılaştırma", "tablo", f"gorseller/{T}_05.svg", "a",
           "İslamiyet'in kabulünden sonra bazı alanlar değişmiş, bazıları sürmüştür.", "Tabloda dil satırında iki dönemde de Türkçe yazmaktadır; Türkler dillerini korumuştur. Cevap A.",
           {"B": "Hicri takvim de kullanılmaya başlanmıştır.", "C": "Kök Türk alfabesinin yerini Arap alfabesi almıştır.", "D": "Kağan unvanının yerine sultan unvanı kullanılmıştır."}, cizim=cz("tablo", "Karşılaştırma", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Kaşgarlı Mahmut (sadeleştirilmiş)", "Türk dilinin Arap diliyle iki yarış atı gibi birlikte koştuğunu göstermek için bu kitabı yazdım.", {})], sutun=1, baslik="Divanü Lügati't-Türk'ten")
S.append(Q("Kartta Kaşgarlı Mahmut'un Divanü Lügati't-Türk'te eserin amacıyla ilgili söylediği bir söz sadeleştirilerek verilmiştir.\n\nBu sözden aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["Kaşgarlı Mahmut, Türkçenin Arapça kadar zengin bir dil olduğunu göstermek istemiştir.", "Kaşgarlı Mahmut eserinde at yarışlarını anlatmak istemiştir.", "Kaşgarlı Mahmut Türkçenin Arapçadan daha eski olduğunu kanıtlamıştır.", "Kaşgarlı Mahmut Arapça öğrenmeyi gereksiz bulmuştur."], "A", "orta", "Tip3g", "görselli + kaynak", "kart", f"gorseller/{T}_06.svg", "a",
           "Kaynaktaki ifadeler, yazarın amacını anlamak için yorumlanır.", "\"İki yarış atı gibi birlikte koşmak\", Türkçenin Arapçayla eşit düzeyde zengin bir dil olduğunu anlatır. Cevap A.",
           {"B": "Yarış atı benzetmedir; konu at yarışı değildir.", "C": "Sözde dillerin yaşından söz edilmez.", "D": "Eser Araplara Türkçe öğretmek için yazılmıştır; Arapça değerli görülmüştür."}, cizim=cz("bilgi kartı", "Kaşgarlı Mahmut", "kod (svg)")))

S.append(Q("İslamiyet'in kabulünden sonra Türk mimarisiyle ilgili şu ifadeler verilmiştir:\n\nI. Kervansaraylar ticaret yolları üzerinde yapılmıştır.\nII. Kümbetler mezar yapısı olarak kullanılmıştır.\nIII. Kurganlar bu dönemde yaygınlaşmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "ç",
           "İslamiyet'ten sonra Türk mimarisinde kervansaray, kümbet gibi yapılar yaygınlaşmıştır.", "Kervansaraylar ticaret yollarında yapılmış (I), kümbetler mezar yapısıdır (II). Kurganlar İslamiyet'ten önceki mezar geleneğidir (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlış, I doğrudur."}))

S.append(Q("Gazneliler, X-XII. yüzyıllarda bugünkü Afganistan ve çevresinde hüküm süren bir Türk-İslam devletidir.\n\nGazneliler ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Talas Savaşı'nı kazanmıştır.", "Gazneli Mahmut sultan unvanını kullanmıştır.", "Hindistan'a seferler düzenlemiştir.", "Merkezleri Gazne şehridir."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Gazneliler Hindistan seferleriyle tanınır.", "Talas Savaşı 751'de, Gazneliler kurulmadan çok önce Abbasiler ile Çin arasında yapılmıştır. Cevap A.",
           {"B": "Gazneli Mahmut sultan unvanını kullanan ilk Türk hükümdarlarındandır.", "C": "Gazneli Mahmut Hindistan'a pek çok sefer yapmıştır.", "D": "Gaznelilerin merkezi Gazne'dir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Mehmet", "Kurgan ve balbal gibi eski mezar gelenekleri İslamiyet'le birlikte hiç değişmeden sürdü.", dict(kiz=False, giysi=PAL[5], sac=0))])
S.append(Q("Görselde Mehmet'in söyledikleri verilmiştir. Mehmet'in bilgisi yanlıştır.\n\nMehmet'in bilgisini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Bu gelenekler değişmiş; mezarlar için kümbet ve türbeler yapılmaya başlanmıştır.", "Bu gelenekler İslamiyet'ten sonra daha da yaygınlaşmıştır.", "Türkler İslamiyet'ten önce mezar yapmazdı.", "Kurganlar İslamiyet'ten sonra kervansaraya dönüştürülmüştür."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "İslamiyet'in kabulüyle Türklerin cenaze ve mezar gelenekleri değişmiştir.", "İslamiyet'ten sonra kurgan ve balbal geleneği yerini kümbet ve türbelere bırakmıştır. Cevap A.",
           {"B": "Bu gelenekler İslamiyet'ten sonra azalmıştır.", "C": "Kurganlar İslamiyet'ten önceki mezarlardır.", "D": "Kurganlar mezardır; kervansaraya dönüştürülmemiştir."}, cizim=cz("konuşma balonu", "Mehmet'in yanılgısı", "kod (svg)")))

S.append(Q("Selçuklular, büyük şehirlerde medreseler kurmuştur. Bu medreselerde yetişenler kadı, öğretmen ve devlet görevlisi olarak çalışmıştır.\n\nSelçuklular medreseler kurmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Devletin ihtiyaç duyduğu bilgili görevlileri yetiştirmek zorlaşırdı.", "Devlet hiç kurulmazdı.", "Türkler okuma yazmayı tamamen unuturdu.", "Ticaret yolları kapanırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "ç",
           "Medreseler devletin ihtiyaç duyduğu görevlileri yetiştirmiştir.", "Medreselerde kadı, öğretmen ve devlet görevlileri yetişiyordu. Medreseler olmasaydı bu görevlileri yetiştirmek zorlaşırdı. Cevap A.",
           {"B": "Devlet medreselerden önce kurulmuştur.", "C": "Bu aşırı bir genellemedir.", "D": "Ticaret yolları medreselere bağlı değildir."}))

S.append(Q("İslamiyet'in kabulüyle Türkler Ramazan ve Kurban bayramlarını kutlamaya başlamıştır. Bayramlarda yoksullara yardım etmek, büyükleri ziyaret etmek, küsleri barıştırmak gibi gelenekler yerleşmiştir.\n\nBu geleneklerin günümüzle karşılaştırılmasıyla ilgili en uygun ifade aşağıdakilerden hangisidir?",
           ["Bu gelenekler günümüzde de büyük ölçüde sürmekte, toplumsal dayanışmayı ve aile bağlarını güçlendirmektedir.", "Bu gelenekler günümüzde tamamen unutulmuş, bayramlarda yoksullara yardım etme ve büyükleri ziyaret etme alışkanlığı kalmamıştır.", "Bayramlar günümüzde yalnızca resmî tatil olarak görülmekte, sosyal ve kültürel anlamlarını tamamen yitirmiş bulunmaktadır.", "Bu gelenekler günümüzde yalnızca büyük şehirlerde yaşatılmakta, köylerde ve kasabalarda ise hiç uygulanmamaktadır."], "A", "zor", "Tip3f", "uzun şıklı + karşılaştırma", "metin", None, "c",
           "İslamiyet'in kabulüyle oluşan bayram gelenekleri günümüzde de yaşamaktadır.", "Bugün de bayramlarda büyükler ziyaret edilmekte, yoksullara yardım edilmekte, küsler barıştırılmaktadır. Bu gelenekler dayanışmayı güçlendirir. Cevap A.",
           {"B": "Bu gelenekler bugün de yaşamaktadır.", "C": "Bayramlar sosyal ve kültürel anlamını korumaktadır.", "D": "Bayram gelenekleri köylerde de yaygındır."}))

S.append(Q("Eski Türklerde ölen bir savaşçının mezarının yanına, onun savaşta yendiği düşman sayısınca dikilen taşlara ne ad verilir?",
           ["Balbal", "Kurgan", "Kümbet", "Yuğ"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "b",
           "Balbal, İslamiyet'ten önceki Türk mezar geleneğinin bir parçasıdır.", "Mezarın yanına yendiği düşman sayısınca dikilen taşlara balbal denir. Cevap A.",
           {"B": "Kurgan toprak yığını biçimindeki mezardır.", "C": "Kümbet İslamiyet'ten sonra yapılan mezar yapısıdır.", "D": "Yuğ, ölen kişinin ardından yapılan yas törenidir."}))

G[f"{T}_13"] = sutun_grafik("Öğrencilerin ödev için seçtiği eserler", ["Kutadgu Bilig", "Divanü Lügati't-Türk", "Divan-ı Hikmet", "Atabetü'l-Hakayık"], [9, 12, 5, 4], eksen="Öğrenci sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıftaki öğrencilerin ödev için seçtiği eserler gösterilmiştir.\n\nDivanü Lügati't-Türk'ü seçen öğrenci sayısı, Atabetü'l-Hakayık'ı seçenlerin kaç katıdır?",
           ["3", "2", "4", "8"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikteki iki değer bölme işlemiyle karşılaştırılır.", "Divanü Lügati't-Türk 12, Atabetü'l-Hakayık 4 öğrenci. 12 ÷ 4 = 3. Cevap A.",
           {"B": "Bu değer grafikteki iki eser arasında doğru bir oran değildir.", "C": "Atabetü'l-Hakayık'ı seçenlerin sayısıdır.", "D": "İki değer arasındaki farktır."}, cizim=cz("sütun grafik", "Eser seçimi", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "İslamiyet'in kabulü"), ("2", "Medreselerin kurulması"), ("3", "?"), ("4", "Türkçe ve Arapça eserlerin artması")], yon='yatay')
S.append(Q("Görseldeki akışta İslamiyet'in kabulünden sonra Türklerin eğitim ve kültür hayatındaki bir değişim süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Yetişmiş bilgin sayısının artması", "Ticaret yollarının kapanması", "Bilginlerin başka ülkelere gitmesi", "Göçebe hayata dönülmesi"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Eğitim kurumları bilgin yetiştirerek eser sayısının artmasını sağlar.", "Medreselerde yetişen bilginler eser yazmış, böylece eserlerin sayısı artmıştır. Cevap A.",
           {"B": "Ticaret yollarının kapanması eser artışıyla ilgili değildir.", "C": "Bilginlerin ülkeden gitmesi eser sayısını azaltır.", "D": "Medreseler yerleşik hayatla ilişkilidir; göçebeliğe dönüş eser artışını açıklamaz."}, cizim=cz("akış", "Eğitim ve kültür", "kod (svg)")))

anahtar_s(S, 3304, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
