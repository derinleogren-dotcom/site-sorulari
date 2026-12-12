import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "T04"

S.append(Q("Aşağıdakilerden hangisi kültürel özelliklere saygı göstermenin birlikte yaşamaya etkilerinden biridir?",
           ["Farklılıkların tamamen yok olması", "İnsanların birbirinden uzaklaşması", "Toplumsal barışın güçlenmesi", "Geleneklerin unutulması"], "C", "kolay", "Tip3h", "bilgi", "yok", None, "c",
           "Farklılıklara saygı, insanların bir arada barış içinde yaşamasını sağlar.", "Saygı, kırgınlığı önler ve barışı güçlendirir. Cevap C.",
           {"A": "Saygı farklılıkları korur.", "B": "Saygı insanları yakınlaştırır.", "D": "Saygı gelenekleri yaşatır."}, baglam=False))

G[f"{T}_02"] = vg("SB.5.1.2_V01", bant={0: "Elif", 1: "Kerem", 2: "Zeynep", 3: "Emre", 4: "Ece", 5: "Öğretmen"})
S.append(Q("Görselde bir okulun kültür şenliği verilmiştir.\n\nGörsele göre,\nI. Şenlikte el sanatlarına yer verilmiştir.\nII. Şenlikte geleneksel bir çalgı tanıtılmıştır.\nIII. Şenliğe yalnızca öğretmenler katılmıştır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip4a", "görselli öncüllü", "resim", f"gorseller/{T}_02.svg", "a",
           "Kültür şenlikleri el sanatı, müzik ve yemek gibi kültürel ögeleri tanıtır.", "Çini tabak ve ebru el sanatıdır (I), davul-zurna geleneksel çalgıdır (II). Stantlarda öğrenciler vardır (III yanlış). Cevap A.",
           {"B": "III görselle çelişir.", "C": "III görselle çelişir.", "D": "III görselle çelişir."}, kok_tipi="öncüllü", cizim=cz("resim", "Kültür şenliği (V01)")))

S.append(Q("Durumlar\n1. Okulda farklı yörelerin oyunlarıyla bir şenlik yapılması\n2. Mahalleye yeni taşınan komşuya hoş geldin ziyareti yapılması\n3. Türkçe bilmeyen bir turiste yol tarif edilirken sabırlı davranılması\n\nSonuçlar\na) Komşuluk bağları güçlenir.\nb) Ülkemize gelenler kendini güvende ve değerli hisseder.\nc) Öğrenciler birbirinin kültürünü tanır.\n\nYukarıdaki durumlar ile sonuçlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a", "1-c, 2-a, 3-b"], "D", "kolay", "Tip2c", "eşleştirme", "metin", None, "c",
           "Saygılı davranışlar okulda, mahallede ve toplumda farklı olumlu sonuçlar doğurur.", "Şenlik → kültürü tanıma (c), ziyaret → komşuluk (a), turiste sabır → güven (b). Cevap D.",
           {"A": "Şenlik komşuluk bağıyla ilgili değildir.", "B": "Şenliğin sonucu kültürü tanımadır.", "C": "Ziyaretin sonucu komşuluk bağıdır."}, kok_tipi="eşleştirme"))

S.append(Q("Bir okulda düzenlenen kültür haftasından önce ve sonra öğrencilere \"Farklı yörelerden gelen yakın arkadaşın var mı?\" diye sorulmuştur. \"Evet\" diyen öğrenci sayıları tabloda verilmiştir.\n\nTabloya göre aşağıdakilerden hangisi doğrudur?",
           ["Bütün şubelerde \"evet\" diyen öğrenci sayısı artmıştır.", "\"Evet\" diyen öğrenci sayısının en çok arttığı şube 5/C'dir.",
            "Kültür haftasından sonra \"evet\" diyen öğrenci sayısı en çok olan şube 5/A'dır.", "5/B'de \"evet\" diyen öğrenci sayısı azalmıştır."], "B", "zor", "Tip5c", "tablo", "tablo", None, "a",
           "Önce-sonra karşılaştırmasında fark hesaplanır.", "Artışlar: 5/A 8, 5/B 3, 5/C 12, 5/D 0. En çok artış 5/C; sonrası en çok 20 ile 5/C; 5/D'de değişme yok. Cevap B.",
           {"A": "5/D'de değişme olmamıştır.", "C": "Sonrasında en çok 5/C'dir (20).", "D": "5/B'de 12'den 15'e artmıştır."},
           tablo={"baslik": ["Şube", "Kültür haftasından önce", "Kültür haftasından sonra"], "satirlar": [["5/A", "10", "18"], ["5/B", "12", "15"], ["5/C", "8", "20"], ["5/D", "14", "14"]]}))

G[f"{T}_05"] = vg("SB.5.1.2_V07", zemin=True, bant={0: ["Kilim:", "İpler tezgâhta", "dokunarak", "yapılır."], 1: ["Çini:", "Desenli, sırlı,", "fırında pişmiş", "seramiktir."],
                                                   2: ["Ebru:", "Su üzerine", "serpilen boyayla", "desen sanatı"], 3: ["Hat:", "Kamış kalemle", "yazılan güzel", "yazı sanatı"]})
S.append(Q("Elif, farklı yörelerden arkadaşlarının ailelerinden öğrendiği el sanatlarını görseldeki panoda tanıtmıştır. Panonun amacı, sınıftaki herkesin birbirinin kültürünü tanımasını sağlamaktır.\n\nBu panoya verilebilecek en uygun başlık aşağıdakilerden hangisidir?",
           ["Yöremizin Doğal Güzellikleri", "El Sanatlarımız: Kültürümüzü Tanıyalım, Birbirimizi Anlayalım", "Teknolojideki Son Gelişmeler", "Okulumuzun Spor Takımları"], "B", "kolay", "Tip4d", "görselli + belge", "belge", f"gorseller/{T}_05.svg", "b",
           "Ürünün başlığı içeriğini ve amacını yansıtmalıdır.", "Panoda dört el sanatı tanıtılmıştır; amaç kültürü tanıyıp birbirini anlamaktır. Cevap B.",
           {"A": "Panoda doğal güzellik yoktur.", "C": "El sanatları teknolojik gelişme değildir.", "D": "Panoda spor yoktur."}, cizim=cz("pano", "El sanatları panosu (V07)")))

G[f"{T}_06"] = vg("SB.5.1.2_V10", bant={0: "Defne", 1: "Ali", 2: "Ece", 3: "Emre"})
S.append(Q("Görselde Defne, Kütahyalı dedesinin yaptığı çini tabağı sınıfa tanıtmaktadır.\n\nGörsele ve verilen bilgiye göre aşağıdaki yorumlardan hangisi doğrudur?",
           ["Defne'nin sunumu, arkadaşlarının başka bir yörenin el sanatını tanımasını sağlayarak kültürel özelliklere ilgiyi artırmıştır.",
            "Defne'nin sunumu, çini sanatının yalnızca Kütahya'da yaşayan insanları ilgilendirdiğini ve başkalarının öğrenmemesi gerektiğini göstermiştir.",
            "Defne sunumunda tabağı hiç göstermeyip yalnızca anlattığı için arkadaşları tabağın nasıl göründüğünü öğrenememiştir.",
            "Sınıftaki öğrenciler ayakta durarak dinlediği için sunum, sınıf yerine kalabalık bir okul bahçesinde yapılmıştır."], "A", "orta", "Tip4c", "görselli + uzun şıklı", "resim", f"gorseller/{T}_06.svg", "b",
           "Kültürel bir ögeyi tanıtmak, başkalarının o kültürü tanımasını ve saygı duymasını sağlar.", "Defne tabağı elinde göstermektedir; sınıfta öğrenciler sıralarında oturup dinlemektedir. Cevap A.",
           {"B": "Tanıtımın amacı başkalarının öğrenmesidir.", "C": "Görselde tabak Defne'nin elindedir.", "D": "Öğrenciler oturmaktadır ve ortam sınıftır."}, cizim=cz("resim", "Defne'nin sunumu (V10)")))

S.append(Q("Aşağıdakilerden hangisi birlikte yaşamayı güçlendiren davranışlardan biri <u>değildir</u>?",
           ["Komşuların bayramlarda birbirini ziyaret etmesi", "Farklı yörelerden komşuların düğünlerine katılmak",
            "Arkadaşının getirdiği yöresel yemeğe \"tuhaf\" diyerek tatmayı reddetmek", "Mahallede herkesin yemeğini getirdiği ortak bir sofra kurmak"], "C", "kolay", "Tip3a", "olumsuz", "yok", None, "c",
           "Farklı kültürel ögelere karşı küçümseyici tutum birlikte yaşamayı zayıflatır.", "Yöresel yemeği küçümsemek saygısızlıktır. Cevap C.",
           {"A": "Bayram ziyareti bağları güçlendirir.", "B": "Düğüne katılmak paylaşmadır.", "D": "Ortak sofra kaynaştırır."}, kok_tipi="olumsuz", baglam=False))

G[f"{T}_08"] = vg("SB.5.1.2_V14", bant={0: "Fadime Nine", 1: "Zeynep", 2: "Ali", 3: "Öğretmen"})
S.append(Q("Görselde, sınıfın köy gezisinden bir an görülmektedir.\n\nGörsele göre aşağıdakilerden hangisi söylenebilir?",
           ["Kilim, bir fabrikada makineyle dokunmaktadır.", "Gezi, kalabalık bir şehir merkezinde yapılmaktadır.", "Öğrenciler kilimi kendileri dokumaktadır.", "Öğrenciler geleneksel bir el sanatını yerinde gözlemlemektedir."],
           "D", "kolay", "Tip3e", "görselli", "resim", f"gorseller/{T}_08.svg", "a",
           "Kültürel özellikler yerinde gözlemlenerek tanınabilir.", "Fadime Nine el tezgâhında dokumakta, öğrenciler izlemektedir; arka planda köy evleri vardır. Cevap D.",
           {"A": "Tezgâh el tezgâhıdır, ortam köydür.", "B": "Arka planda köy vardır.", "C": "Dokuyan Fadime Nine'dir."}, cizim=cz("resim", "Kilim dokuyan nine (V14)")))

G[f"{T}_09"] = daire_grafik("5/E sınıfında kültür projesi için hazırlanan ürünler", ["Broşür: 6 öğrenci", "Poster: 9 öğrenci", "Video: 3 öğrenci", "Sunum: 6 öğrenci"], [6, 9, 3, 6])
S.append(Q("5/E sınıfındaki her öğrenci, kültürel özelliklere saygıyı anlatan tek bir ürün hazırlamıştır. Öğrencilerin hazırladığı ürünler grafikte verilmiştir.\n\nBuna göre sınıftaki öğrencilerin kaçta kaçı poster hazırlamıştır?",
           ["1/4", "3/8", "1/2", "2/3"], "B", "orta", "Tip5d", "grafikli", "grafik", f"gorseller/{T}_09.svg", "b",
           "Kültürel özellikler farklı ürünlere dönüştürülebilir; grafikte parça bütüne oranlanır.", "Toplam 6 + 9 + 3 + 6 = 24; poster 9/24 = 3/8. Cevap B.",
           {"A": "Broşür ya da sunum oranıdır (6/24).", "C": "Poster yarıdan azdır.", "D": "Oran ters kurulmuş ya da yanlış toplanmış."}, cizim=cz("daire grafiği", "6, 9, 3, 6", "kod (svg)")))

G[f"{T}_10"] = vg("SB.5.1.2_V02", bant={0: "Annesi", 1: "Elif", 2: "Nazmiye Nine"})
S.append(Q("Görselde Elif ile annesi, Erzurum'dan mahallelerine yeni taşınan Nazmiye Nine'ye hoş geldin ikramı götürmektedir. Nazmiye Nine şehirde hiç kimseyi tanımamaktadır.\n\nMahalleden hiç kimse Nazmiye Nine'yi ziyaret etmeseydi aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Nazmiye Nine kendini mahallede yalnız ve yabancı hissedebilirdi.", "Nazmiye Nine'nin mahalleye uyumu hızlanırdı.", "Nazmiye Nine komşularıyla daha çabuk kaynaşırdı.", "Mahallede ortak etkinlikler artardı."],
           "A", "orta", "Tip3c", "görselli", "resim", f"gorseller/{T}_10.svg", "c",
           "Komşuluk ve ikram gelenekleri yeni gelenlerin topluma katılmasını kolaylaştırır.", "Hiç kimseyi tanımayan biri ziyaret edilmezse kendini yalnız hisseder. Cevap A.",
           {"B": "Ziyaret olmazsa uyum yavaşlar.", "C": "Kaynaşma için tanışmak gerekir.", "D": "Ziyaretsizlik ortak etkinlikleri artırmaz."}, cizim=cz("resim", "Komşuya ikram (V02)")))

G[f"{T}_11"] = vg("SB.5.1.2_V09", bant={0: "Öğretmen", 1: "Zeynep", 2: "Kerem", 3: "Elif"})
S.append(Q("Görselde, tarihî bir camiyi gezmeye gelen öğrenciler görülmektedir. Öğrenciler cami avlusuna girdikleri sırada içeride ibadet edenler vardır.\n\nBu durumda öğrencilerin yapması gereken en uygun davranış aşağıdakilerden hangisidir?",
           ["Yüksek sesle konuşarak gezmeye devam etmek", "Avluda koşarak oyun oynamak", "İbadet edenlerin fotoğrafını izin almadan çekmek", "Sessizce bekleyerek ibadet edenleri rahatsız etmemek"],
           "D", "zor", "Tip3k", "görselli + karar", "resim", f"gorseller/{T}_11.svg", "a",
           "İnançlara ve ibadet yerlerine saygı, kültürel özelliklere saygının parçasıdır.", "İbadet sırasında sessiz kalmak ve beklemek saygıdır. Cevap D.",
           {"A": "Yüksek ses ibadet edenleri rahatsız eder.", "B": "İbadet yerinde koşmak uygun değildir.", "C": "İzinsiz fotoğraf kişisel alana saygısızlıktır."}, cizim=cz("resim", "Cami önünde öğrenciler (V09)")))

S.append(Q("Almanya'da yaşayan Yılmaz ailesi, bayramlarda Alman komşularına baklava ikram etmektedir. Komşuları da kendi yılbaşı kutlamalarında onlara kurabiye getirmektedir. Ailenin kızı Elif'in okulunda düzenlenen dil gününde, öğretmeni Elif'in Türkçe bir şiir okumasını istemiştir.\n\nBuna göre,\nI. Kültürel özelliklere saygı, farklı ülkelerden insanların birlikte yaşamasını kolaylaştırır.\nII. Elif, okulunda kendi kültürünü ifade etme fırsatı bulmuştur.\nIII. Yılmaz ailesi kendi bayramlarını kutlamayı bırakmıştır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "zor", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Kültürel özelliklere karşılıklı saygı, farklı toplumlardan insanların uyum içinde yaşamasını sağlar.", "Komşular karşılıklı ikramlaşmıştır (I); Elif Türkçe şiir okumuştur (II). Aile bayramlarda baklava ikram etmektedir (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "III metinle çelişir."}, kok_tipi="öncüllü"))

G[f"{T}_13"] = kartlar([("Ürün 1", "Yöresel yemek tariflerini anlatan el yazısı kitapçık", None), ("Ürün 2", "Okulun internet sitesinde yayımlanan, mahalle büyükleriyle yapılmış sesli röportaj", None),
                        ("Ürün 3", "El sanatlarını gösteren sulu boya resimlerden sergi", None), ("Ürün 4", "Yöresel oyunları tanıtan, bilgisayarda hazırlanmış sunum", None)], 2, numara=False)
S.append(Q("Bir sınıfta öğrenciler, kültürel özellikleri tanıtmak için görseldeki ürünleri hazırlamıştır.\n\nÜrünlerin yazılı, görsel ve dijital olarak sınıflandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1", "3", "2, 4"], ["1, 4", "3", "2"], ["3", "1", "2, 4"], ["1", "2, 3", "4"]], "A", "zor", "Tip2b", "görselli + sütunlu", "şema", f"gorseller/{T}_13.svg", "b",
           "Kültürel özellikler yazılı, görsel ve dijital ürünlere dönüştürülebilir.", "Kitapçık yazılı; resim sergisi görsel; internette yayımlanan sesli röportaj ve bilgisayar sunumu dijitaldir. Cevap A.",
           {"B": "Bilgisayarda hazırlanan sunum dijitaldir.", "C": "Kitapçık yazılı, resim sergisi görseldir.", "D": "İnternette yayımlanan sesli röportaj dijital bir üründür."}, sutun=["Yazılı", "Görsel", "Dijital"], cizim=cz("kartlar", "Dört ürün", "kod (svg)")))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · Test 04", OC, S, G)
