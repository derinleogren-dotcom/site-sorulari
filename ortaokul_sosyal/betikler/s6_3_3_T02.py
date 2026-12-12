from s6_3_3_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v03(bant={0: "Kutadgu Bilig", 1: "Divanü Lügati't-Türk", 2: "Atabetü'l-Hakayık"})
S.append(Q("Görselde İslamiyet'in kabulünden sonra Türk dili ve kültürüyle ilgili yazılan üç eser temsilî kapaklarla gösterilmiştir. Her kitabın altındaki boş kutuya eserin yazılış amacı yazılacaktır.\n\nKutulara soldan sağa doğru yazılacak amaçlar aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Devlet yönetimini anlatmak – Araplara Türkçe öğretmek – Ahlak öğütleri vermek", "Araplara Türkçe öğretmek – Devlet yönetimini anlatmak – Ahlak öğütleri vermek", "Devlet yönetimini anlatmak – Ahlak öğütleri vermek – Araplara Türkçe öğretmek", "Ahlak öğütleri vermek – Araplara Türkçe öğretmek – Devlet yönetimini anlatmak"], "A", "orta", "Tip2d", "görselli + eşleştirme", "şema", f"gorseller/{T}_01.svg", "a",
           "İslamiyet'ten sonra Türk dili ve kültürüyle ilgili yazılan eserlerin her birinin belirli bir amacı vardır.", "Kutadgu Bilig devlet yönetimini, Divanü Lügati't-Türk Araplara Türkçe öğretmeyi, Atabetü'l-Hakayık ahlak öğütleri vermeyi amaçlar. Cevap A.",
           {"B": "Kutadgu Bilig ile Divanü Lügati't-Türk'ün amaçları yer değiştirmiştir.", "C": "Divanü Lügati't-Türk ile Atabetü'l-Hakayık'ın amaçları yer değiştirmiştir.", "D": "Kutadgu Bilig ile Atabetü'l-Hakayık'ın amaçları yer değiştirmiştir."}, cizim=cz("kitap kapakları", "Eserler (V03)")))

G[f"{T}_02"] = vv("V05", bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselin solunda bozkırda kurulmuş çadırlar, sağında ise kervansaray ve cami bulunan bir şehir gösterilmiştir. Görsel, İslamiyet'in kabulünden sonra Türklerin yaşamında görülen bir değişimi anlatmak için hazırlanmıştır.\n\nBu görselden aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Türkler arasında yerleşik ve şehirli hayat yaygınlaşmıştır.", "Türkler hayvancılığı tamamen bırakmıştır.", "Türkler İslamiyet'ten önce hiç şehir kurmamıştır.", "Türklerin çadır kullanması yasaklanmıştır."], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "a",
           "İslamiyet'in kabulünden sonra Türkler arasında yerleşik hayat ve şehirleşme artmıştır.", "Çadırlardan kervansaray ve camili şehre geçiş, yerleşik ve şehirli hayatın yaygınlaştığını gösterir. Cevap A.",
           {"B": "Görsel hayvancılığın tamamen bırakıldığını göstermez; göçebe yaşam bir süre daha sürmüştür.", "C": "Uygurlar gibi bazı Türk toplulukları İslamiyet'ten önce de şehirler kurmuştu.", "D": "Görselde bir yasaktan söz edilmez."}, cizim=cz("önce-sonra", "Yerleşik hayat (V05)")))

G[f"{T}_03"] = v08_bos("?")
S.append(Q("Görselin merkezinde İslamiyet'in kabulünü temsil eden cami simgesi vardır. Çevredeki kutularda bunun Türk kültüründeki bazı sonuçları gösterilmiştir: kitap, kervansaray ve hat sanatı. Bir kutu boş bırakılmıştır.\n\nBoş kutuya yazılabilecek sonuç aşağıdakilerden hangisidir?",
           ["Medreselerin kurulması", "Kurgan yapımının artması", "Kök Türk alfabesinin yaygınlaşması", "Balbal dikme geleneğinin güçlenmesi"], "A", "kolay", "Tip3e", "görselli + tamamlama", "şema", f"gorseller/{T}_03.svg", "ç",
           "İslamiyet'in kabulüyle medrese gibi yeni eğitim kurumları ortaya çıkmıştır.", "Medreseler İslamiyet'in kabulünden sonra kurulan eğitim kurumlarıdır; kitap, kervansaray ve hat gibi bir sonuçtur. Cevap A.",
           {"B": "Kurgan eski Türklerin mezar geleneğidir; İslamiyet'ten sonra yerini kümbet ve türbelere bırakmıştır.", "C": "İslamiyet'ten sonra Arap alfabesi yaygınlaşmıştır.", "D": "Balbal dikme İslamiyet'ten önceki bir gelenektir."}, cizim=cz("neden-sonuç", "Sonuçlar (V08)")))

G[f"{T}_04"] = vv("V11", isaret=N(4), bant={0: "İftar sofrası", 1: "Bayram şekeri", 2: "Ramazan pidesi", 3: "Cami"})
S.append(Q("Görseldeki kartlarda günümüz Türkiye'sinde yaygın olan bazı uygulamalar ve yapılar gösterilmiştir.\n\nKartlardaki örneklerle ilgili aşağıdaki yargılardan hangisi doğrudur?",
           ["İslamiyet'in kabulüyle oluşan bazı gelenekler günümüzde de sürmektedir.", "Bu gelenekler yalnızca XI. yüzyılda uygulanmış, sonra unutulmuştur.", "Bu gelenekler İslamiyet'ten önceki Türk inanışlarından gelmektedir.", "Bu gelenekler yalnızca büyük şehirlerde görülmektedir."], "A", "orta", "Tip4c", "görselli + yargı", "kart", f"gorseller/{T}_04.svg", "c",
           "İslamiyet'in kabulüyle oluşan pek çok gelenek günümüzde de yaşamaktadır.", "İftar sofrası, bayram şekeri, ramazan pidesi ve camiler bugün de yaşamımızın parçasıdır. Cevap A.",
           {"B": "Bu gelenekler bugün de sürmektedir.", "C": "Ramazan ve bayram gelenekleri İslamiyet'le ilgilidir.", "D": "Bu gelenekler köylerde de yaygındır."}, cizim=cz("kartlar", "Günümüzdeki izler (V11)")))

G[f"{T}_05"] = tablo_svg(["Devlet", "Kuruluş"], [["Büyük Selçuklu", "1040"], ["Karahanlı", "840"], ["Gazneli", "963"]], genis=[400, 300], ust="Türk-İslam devletleri")
S.append(Q("Tabloda bazı Türk-İslam devletleri ve kuruluş yılları verilmiştir.\n\nBu devletlerin kuruluş yıllarına göre eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?",
           ["Karahanlı – Gazneli – Büyük Selçuklu", "Gazneli – Karahanlı – Büyük Selçuklu", "Büyük Selçuklu – Gazneli – Karahanlı", "Karahanlı – Büyük Selçuklu – Gazneli"], "A", "kolay", "Tip5c", "tablolu + sıralama", "tablo", f"gorseller/{T}_05.svg", "a",
           "Kronolojik sıralamada küçük yıl daha eskidir.", "840 (Karahanlı), 963 (Gazneli), 1040 (Büyük Selçuklu). Cevap A.",
           {"B": "Karahanlılar (840) Gaznelilerden (963) önce kurulmuştur.", "C": "Bu sıralama yeniden eskiye doğrudur.", "D": "Gazneliler (963) Büyük Selçuklulardan (1040) önce kurulmuştur."}, cizim=cz("tablo", "Devletler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. ipucu", "XI. yüzyılda yaşadım; Türk boylarının yaşadığı yerleri gezdim.", {}), ("2. ipucu", "Türkçe sözlüğümü Bağdat'ta halifeye sundum.", {}), ("3. ipucu", "Eserime Türk boylarının yerlerini gösteren bir dünya haritası da çizdim.", {})], sutun=1, baslik="Ben kimim?")
S.append(Q("Kartlarda İslamiyet'in kabulünden sonra yaşamış bir Türk bilginiyle ilgili ipuçları verilmiştir.\n\nİpuçlarında anlatılan bilgin aşağıdakilerden hangisidir?",
           ["Kaşgarlı Mahmut", "Yusuf Has Hacib", "Ahmet Yesevi", "Edip Ahmet Yükneki"], "A", "orta", "Tip3g", "görselli + bilgi", "kart", f"gorseller/{T}_06.svg", "a",
           "Kaşgarlı Mahmut, Divanü Lügati't-Türk adlı sözlüğün yazarıdır.", "Türk boylarını gezen, Türkçe sözlüğünü Bağdat'ta halifeye sunan ve eserine dünya haritası koyan bilgin Kaşgarlı Mahmut'tur. Cevap A.",
           {"B": "Yusuf Has Hacib Kutadgu Bilig'i yazmıştır; bir sözlük yazmamıştır.", "C": "Ahmet Yesevi öğüt veren şiirleriyle tanınır.", "D": "Edip Ahmet Yükneki ahlak öğütleri veren Atabetü'l-Hakayık'ı yazmıştır."}, cizim=cz("bilgi kartları", "Ben kimim?", "kod (svg)")))

S.append(Q("Kutadgu Bilig ile ilgili şu ifadeler verilmiştir:\n\nI. Yusuf Has Hacib tarafından yazılmıştır.\nII. Karahanlı hükümdarına sunulmuştur.\nIII. Türkçe yazılmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Kutadgu Bilig, Karahanlılar döneminde Türkçe yazılmış bir eserdir.", "Kutadgu Bilig'i Yusuf Has Hacib yazmış (I), Karahanlı hükümdarına sunmuştur (II) ve eser Türkçedir (III). Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Karahanlılar, X. yüzyılda İslamiyet'i kabul etmiştir.\n\nKarahanlılar ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Türkistan'da kurulan ilk Türk devletidir.", "İslamiyet'i devlet dini olarak kabul eden ilk Türk devletidir.", "Kutadgu Bilig bu devlet döneminde yazılmıştır.", "Kaşgar ve Balasagun önemli merkezleridir."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Karahanlılar İslamiyet'i devlet dini olarak kabul eden ilk Türk devletidir.", "Türkistan'da kurulan ilk Türk devleti Asya Hun Devleti'dir; Karahanlılar için bu söylenemez. Cevap A.",
           {"B": "Karahanlılar İslamiyet'i devlet dini yapan ilk Türk devletidir.", "C": "Kutadgu Bilig Karahanlılar döneminde yazılmıştır.", "D": "Kaşgar ve Balasagun Karahanlıların merkezleridir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kaan", "Kullandığımız \"kitap, kalem, mektep\" gibi kelimeler eski Türkçeden mi geliyor?", dict(kiz=False, giysi=PAL[4], sac=1))])
S.append(Q("Görselde Kaan'ın bir sorusu verilmiştir.\n\nKaan'ın sorusuna verilebilecek en uygun cevap aşağıdakilerden hangisidir?",
           ["Bu kelimeler İslamiyet'in kabulünden sonra Arapçadan Türkçeye geçmiştir.", "Bu kelimeler Kök Türk yazıtlarında da kullanılmıştır.", "Bu kelimeler Türkçeden Arapçaya geçmiştir.", "Bu kelimeler Türkçeye son yıllarda girmiştir."], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "c",
           "İslamiyet'in kabulünden sonra Türkçeye Arapça ve Farsça pek çok kelime girmiştir; bunların bir kısmı bugün de kullanılır.", "\"Kitap, kalem, mektep\" Arapça kökenli kelimelerdir; İslamiyet'in kabulünden sonra Türkçeye geçmiş ve bugün de kullanılmaktadır. Cevap A.",
           {"B": "Kök Türk yazıtları İslamiyet'ten öncedir; bu kelimeler orada geçmez.", "C": "Geçiş Arapçadan Türkçeye doğrudur.", "D": "Bu kelimeler yüzyıllardır kullanılmaktadır."}, cizim=cz("konuşma balonu", "Kaan'ın sorusu", "kod (svg)")))

S.append(Q("Divanü Lügati't-Türk'ün yazarı, eserine Türk boylarının yaşadığı yerleri gösteren bir harita eklemiştir. Bu harita, XI. yüzyıl Türk dünyasını gösteren en eski haritalardandır.\n\nBu harita çizilmeseydi aşağıdakilerden hangisi beklenirdi?",
           ["XI. yüzyılda Türk boylarının nerelerde yaşadığını öğrenmek zorlaşırdı.", "Türk boyları hiç var olmazdı.", "Arap alfabesi kullanılmazdı.", "Divanü Lügati't-Türk hiç yazılamazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Eski haritalar geçmişteki yerleşim alanlarını öğrenmemizi sağlayan kaynaklardır.", "Harita, Türk boylarının XI. yüzyıldaki yerlerini gösterir. Olmasaydı bu bilgiyi öğrenmek zorlaşırdı. Cevap A.",
           {"B": "Haritanın olmaması boyların var olmasını etkilemez.", "C": "Alfabe kullanımı haritaya bağlı değildir.", "D": "Sözlük haritadan bağımsız olarak yazılabilirdi."}))

S.append(Q("Divanü Lügati't-Türk XI. yüzyılda Bağdat'ta yazılmıştır. O dönemde Selçuklular İslam dünyasında güçlenmiş, Türkler siyasi ve askerî bakımdan önemli bir yere gelmişti.\n\nEserin yazılmasına yol açan dönemin koşulunu en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Türklerin İslam dünyasındaki etkisinin artması, Arapların Türkçeyi öğrenme ihtiyacını ortaya çıkarmıştır.", "Arapların Türklerle hiçbir ilişkisi bulunmadığından Türkçe yalnızca bir merak konusu olarak öğrenilmiş ve eser hiç okunmamıştır.", "Türklerin Arapçayı tamamen bırakıp yalnızca Türkçe konuşmaya başlaması, Arapların da Türkçeyi ana dil olarak benimsemesine yol açmıştır.", "Türkçenin İslam dünyasında Arapçanın yerini alarak bilim dili olması, bütün bilim eserlerinin Türkçe yazılmasını zorunlu kılmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Dönemin koşulları, eserlerin yazılma amaçlarını etkiler.", "Türklerin İslam dünyasında güçlenmesi, Arapların Türkçeyi öğrenmesini gerekli kılmıştır. Divanü Lügati't-Türk bu ihtiyaçla yazılmıştır. Cevap A.",
           {"B": "Metinde Türklerin İslam dünyasında önemli bir yere geldiği belirtilmiştir; ilişkiler yoğundur.", "C": "Türkler Arapçayı bilim ve din dili olarak kullanmayı sürdürmüştür.", "D": "Arapça bilim dili olmayı sürdürmüştür."}))

S.append(Q("İslamiyet'in kabulünden sonra Türk hükümdarlarının kullanmaya başladığı, \"güç ve yönetim yetkisi sahibi\" anlamına gelen unvan aşağıdakilerden hangisidir?",
           ["Sultan", "Kağan", "Yabgu", "Tudun"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Sultan unvanı Türk-İslam devletlerinde hükümdar unvanı olarak kullanılmıştır.", "Gazneli Mahmut ve Selçuklu hükümdarları sultan unvanını kullanmıştır. Cevap A.",
           {"B": "Kağan İslamiyet'ten önceki Türk hükümdar unvanıdır.", "C": "Yabgu Kök Türklerde kağana bağlı yöneticilerin unvanıdır.", "D": "Tudun eski Türklerde bir yönetici unvanıdır."}))

G[f"{T}_13"] = yatay_grafik("100 kelimelik bir metindeki kelimelerin kökenleri (temsilî)", ["Türkçe", "Arapça", "Farsça", "Diğer diller"], [60, 25, 10, 5], eksen="Kelime sayısı", xmax=70, adim=10)
S.append(Q("Grafikte, Selçuklu dönemine ait 100 kelimelik Türkçe bir metindeki kelimelerin kökenleri verilmiştir.\n\nMetindeki Arapça ve Farsça kökenli kelimelerin toplamı kaçtır?",
           ["35", "25", "40", "65"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikten okunan değerler toplanır.", "Arapça 25, Farsça 10 kelimedir. 25 + 10 = 35. Cevap A.",
           {"B": "Yalnızca Arapça kelimelerin sayısıdır.", "C": "Türkçe olmayan bütün kelimelerin sayısıdır.", "D": "Türkçe ve diğer dillerden gelen kelimelerin toplamıdır."}, cizim=cz("yatay çubuk grafik", "Kelime kökenleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Göçebe hayat"), ("2", "İslamiyet'in kabulü"), ("3", "?"), ("4", "Şehirlerin büyümesi")], yon='yatay')
S.append(Q("Görseldeki akışta İslamiyet'in kabulünden sonra Türklerin yaşamındaki bir değişim süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Cami, medrese ve kervansarayların yapılması", "Ticaret yollarının önem kaybetmesi", "Hayvancılığın tamamen bırakılması", "Kök Türk alfabesinin kullanılması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Kalıcı yapıların artması şehirlerin büyümesini sağlamıştır.", "İslamiyet'in kabulünden sonra cami, medrese ve kervansaray gibi kalıcı yapılar yapılmış, bu da şehirlerin büyümesini sağlamıştır. Cevap A.",
           {"B": "İslamiyet'ten sonra ticaret yolları önem kazanmıştır.", "C": "Hayvancılık bırakılmamış, yerleşik hayatla birlikte sürmüştür.", "D": "Kök Türk alfabesi İslamiyet'ten önce kullanılmıştır."}, cizim=cz("akış", "Yerleşik hayat", "kod (svg)")))

anahtar_s(S, 3302, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
