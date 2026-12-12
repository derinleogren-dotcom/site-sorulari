from s5_3_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V02", bant={0: "Göbeklitepe (Şanlıurfa)"})
S.append(Q("Görselde Göbeklitepe'deki T biçimli dikilitaşların canlandırması verilmiştir. Göbeklitepe, bugün bilinen en eski anıtsal yapılardan biri kabul edilmektedir.\n\nGöbeklitepe'nin yapıldığı zaman aşağıdakilerden hangisinde doğru verilmiştir?",
           ["Yaklaşık 500 yıl önce", "Yaklaşık 2 bin yıl önce", "Yaklaşık 4 bin yıl önce", "Yaklaşık 12 bin yıl önce"], "D", "orta", "Tip4d", "görselli + tarihsel bağlam", "resim", f"gorseller/{T}_01.svg", "b",
           "Göbeklitepe yaklaşık 12 bin yıl önce yapılmıştır.", "Göbeklitepe'nin yapımı yaklaşık 12 bin yıl öncesine, tarım yaygınlaşmadan önceki döneme dayanır. Cevap D.",
           {"A": "Bu tarih Osmanlı dönemine denk gelir.", "B": "Bu tarih çok daha yakın bir döneme aittir.", "C": "Bu tarihte yazı çoktan bulunmuştu."}, cizim=cz("sahne", "T biçimli dikilitaşlar (V02)")))

G[f"{T}_02"] = vv("V01", bant={0: "Çatalhöyük"})
S.append(Q("Görselde Çatalhöyük'teki evlerin canlandırması verilmiştir. Evlerin dış duvarlarında kapı ve pencere yoktur; insanlar damdaki açıklıktan merdivenle girip çıkmaktadır.\n\nEvlerin bu şekilde yapılmasının nedeniyle ilgili ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Yabani hayvanlara ve dış tehlikelere karşı korunmak", "Evlerin daha kolay ve çabuk biçimde yıkılmasını sağlamak", "Komşularla hiç görüşmeden ve yardımlaşmadan yaşamak", "Evlere arabayla ve atla girilmesini kolaylaştırmak"], "A", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_02.svg", "c",
           "Yapı biçimleri, insanların ihtiyaç ve tehlikelere verdiği cevapları yansıtır.", "Dışarıdan kapısı olmayan bitişik evler, yabani hayvanların ve dış tehlikelerin içeri girmesini zorlaştırır. Bu nedenle güvenlik amacıyla böyle yapılmış olabilir. Cevap A.",
           {"B": "Evler sağlam olsun diye üst üste yapılmıştır.", "C": "Bitişik evler insanların birbirine yakın yaşadığını gösterir.", "D": "O dönemde araba yoktu."}, cizim=cz("sahne", "Bitişik evler (V01)")))

G[f"{T}_03"] = vv("V03", bant=V03K)
S.append(Q("Görselde arkeolog, kazı alanını iplerle eşit karelere bölmüştür. Karelerin sınırları beyaz iplerle çizilmiştir. Emre, bunun nedenini sormuştur. Arkeolog her buluntunun hangi karede ve hangi derinlikte bulunduğunu not ettiğini söylemiştir.\n\nArkeologların kazı alanını karelere bölmesinin temel amacı aşağıdakilerden hangisidir?",
           ["Kazı alanını daha güzel göstermek", "Buluntuların yerini doğru kaydetmek", "Ziyaretçilerin alana girmesini sağlamak", "Toprağı daha hızlı kazmak"], "B", "kolay", "Tip3e", "görselli + amaç", "resim", f"gorseller/{T}_03.svg", "a",
           "Buluntunun bulunduğu yer ve derinlik, onun yorumlanmasında çok önemlidir.", "Arkeolog her buluntunun hangi karede ve derinlikte bulunduğunu not etmektedir. Karelere bölme, buluntuların yerini doğru kaydetmek içindir. Cevap B.",
           {"A": "Amaç görünüş değildir.", "C": "Kazı alanına ziyaretçi alınmaz.", "D": "Kazı dikkatle ve yavaş yapılır."}, cizim=cz("sahne", "Kazı alanı (V03)")))

G[f"{T}_04"] = vv("V04", bant={0: "Avcı-toplayıcı hayat", 1: "Yerleşik hayat"})
S.append(Q("Görselde iki farklı yaşam biçimi verilmiştir.\n\nİkinci görselde yer alan ve insanların besinlerini artık kendilerinin ürettiğini gösteren ögeler aşağıdakilerden hangisidir?",
           ["Mağara ve ateş", "Taş balta ve orman", "Buğday demetleri ve koyun", "Mağara ve taş balta"], "C", "kolay", "Tip5d", "görselli + karşılaştırma", "resim", f"gorseller/{T}_04.svg", "a",
           "Tarım ve hayvancılık besin üretmektir.", "İkinci görseldeki buğday demetleri tarımı, koyun hayvancılığı gösterir. Bunlar besinin üretildiğini gösterir. Cevap C.",
           {"A": "Mağara ve ateş ilk görseldedir.", "B": "Taş balta ve orman ilk görseldedir.", "D": "Bu ögeler ilk görseldedir."}, cizim=cz("önce/sonra", "İki yaşam biçimi (V04)")))

G[f"{T}_05"] = vv("V06", isaret=N4)
S.append(Q("Görselde Çatalhöyük'teki bir evin içi kesit olarak verilmiştir. Evdeki bazı yerler numaralandırılmıştır.\n\nNumaralı yerlerden hangileri evde yemek pişirildiğini ve eve damdan girilip çıkıldığını gösterir?",
           ["1 ve 2", "1 ve 4", "2 ve 3", "3 ve 4"], "D", "orta", "Tip2b", "görselli + numara seçme", "resim", f"gorseller/{T}_05.svg", "a",
           "Ev içindeki ögeler gündelik hayatı gösterir.", "3 numaradaki ocakta yemek pişirilir, 4 numaradaki merdivenle damdaki açıklıktan girilip çıkılır. Cevap D.",
           {"A": "1 buğday, 2 çömlek ve heykelciktir.", "B": "1 numarada buğday depolanmıştır.", "C": "2 numarada çömlek ve heykelcik vardır."}, cizim=cz("kesit", "Çatalhöyük evi içi (V06)")))

G[f"{T}_06"] = vv("V07", isaret=N4, bant={0: "1 Hacılar · 2 Çatalhöyük · 3 Göbeklitepe · 4 Çayönü"})
S.append(Q("Haritada Anadolu'daki dört ilk yerleşim yeri numaralandırılmış, adları haritanın altına yazılmıştır.\n\nHaritaya göre birbirine en yakın olan iki yerleşim yeri aşağıdakilerden hangisidir?",
           ["Göbeklitepe ve Çayönü", "Hacılar ve Çayönü", "Hacılar ve Göbeklitepe", "Çatalhöyük ve Çayönü"], "A", "orta", "Tip4b", "görselli + harita", "harita", f"gorseller/{T}_06.svg", "b",
           "Harita üzerindeki uzaklıklar karşılaştırılarak yakınlık belirlenir.", "3 (Göbeklitepe) ve 4 (Çayönü) Güneydoğu Anadolu'da birbirine en yakın konumdadır. Hacılar ile Çatalhöyük de yakındır ama Göbeklitepe ile Çayönü kadar değildir. Cevap A.",
           {"B": "Hacılar batıda, Çayönü doğudadır; çok uzaktır.", "C": "Biri batıda, diğeri güneydoğudadır.", "D": "Çatalhöyük İç Anadolu'da, Çayönü Güneydoğu'dadır."}, cizim=cz("harita", "Dört ilk yerleşim (V07)")))

G[f"{T}_07"] = vv("V13", bant=V13B)
S.append(Q("Tabloda ilk yerleşimlerde kullanılan bazı ögeler ile bugün aynı ihtiyaç için kullanılan ögeler yan yana verilmiştir.\n\nTablodaki eşleştirmelerden hangisi barınma ihtiyacıyla ilgilidir?",
           ["Taş balta – Traktör", "Çömlek – Konserve kutusu", "Kerpiç ev – Apartman", "Buğday demeti – Market rafı"], "C", "kolay", "Tip5b", "görselli + tablo okuma", "tablo", f"gorseller/{T}_07.svg", "a",
           "Her satır aynı ihtiyacın geçmişte ve bugün nasıl karşılandığını gösterir.", "İlk yerleşimlerde insanlar kerpiç evlerde barınırdı; bugün apartmanlarda otururuz. Bu satır barınma ihtiyacıyla ilgilidir. Cevap C.",
           {"A": "Bu satır üretimde kullanılan araçlarla ilgilidir.", "B": "Bu satır yiyeceklerin saklanmasıyla ilgilidir.", "D": "Bu satır beslenmeyle ilgilidir."}, cizim=cz("tablo", "Geçmiş ve bugün (V13)")))

S.append(Q("Diyarbakır'daki Çayönü'nde yapılan kazılarda evcil koyun ve domuz kemikleri, dokuma bir kumaş parçası ve bakırdan yapılmış küçük boncuklar bulunmuştur.\n\nBu buluntulara göre Çayönü'nde yaşayanlarla ilgili,\n\nI. Hayvan beslemişlerdir.\nII. Dokuma yapmışlardır.\nIII. Bakırı işlemişlerdir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + buluntu", "metin", None, "a",
           "Her buluntu, bir yargıyı destekleyen kanıttır.", "Evcil hayvan kemikleri hayvancılığı (I), kumaş parçası dokumacılığı (II), bakır boncuklar bakırın işlendiğini (III) gösterir. Cevap D.",
           {"A": "Kumaş ve bakır buluntuları da vardır.", "B": "Bakır boncuklar da bulunmuştur.", "C": "Evcil hayvan kemikleri de bulunmuştur."}))

G[f"{T}_09"] = sutun_grafik("Çatalhöyük'ü ziyaret eden okul grubu sayısı", ["Ekim", "Kasım", "Aralık", "Ocak"], [20, 30, 15, 35], eksen="Okul grubu", ymax=40, adim=5)
S.append(Q("Grafikte Konya'daki Çatalhöyük ören yerini dört ayda ziyaret eden okul grubu sayıları verilmiştir.\n\nGrafiğe göre Kasım ve Ocak aylarındaki toplam ziyaret, Ekim ve Aralık aylarındaki toplam ziyaretten kaç fazladır?",
           ["15", "30", "45", "65"], "B", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "a",
           "Grafikteki değerler toplanıp farkı alınır.", "Kasım + Ocak = 30 + 35 = 65. Ekim + Aralık = 20 + 15 = 35. Fark 65 − 35 = 30. Cevap B.",
           {"A": "Ocak ile Ekim'in farkıdır.", "C": "Toplama yanlış yapılmıştır.", "D": "Bu, Kasım ve Ocak'ın toplamıdır."}, cizim=cz("sütun grafiği", "20-30-15-35", "kod (svg)")))

S.append(Q("Çatalhöyük'teki bir evin duvarında yan yana dizilmiş evler ve bunların arkasında iki tepeli bir yanardağ resmi bulunmuştur. Bazı araştırmacılar bu resmin bilinen en eski yerleşim planlarından biri olduğunu düşünmektedir.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Çatalhöyük'te yaşayanlar, sokaklarını levhalara yazarak adlandırmıştır.", "Çatalhöyük'te yaşayanlar yanardağları hiç görmemiş, hayal ederek çizmiştir.", "Çatalhöyük'te yaşayanlar çevrelerini gözlemleyip resimle anlatmıştır.", "Çatalhöyük'te yaşayanlar resim yapmayı başka ülkelerden öğrenmiştir."], "C", "zor", "Tip3j", "uzun şıklı + bağlam", "metin", None, "c",
           "Duvar resimleri, insanların çevrelerini nasıl gördüğüne ışık tutar.", "Resimde evler ve yanardağ birlikte çizilmiştir. Bu, insanların yaşadıkları çevreyi gözlemleyip resim yoluyla anlattığını gösterir. Cevap C.",
           {"A": "O dönemde yazı yoktu.", "B": "Resimde gerçek çevreye benzeyen bir yanardağ vardır; hayal ürünü olduğu söylenemez.", "D": "Metinde böyle bir bilgi yoktur."}))

G[f"{T}_11"] = balonlar([("Ali", "Çatalhöyük'te evler birbirine bitişikti.", dict(kiz=False, giysi=PAL[0])), ("Ece", "Evlerin arasında geniş sokaklar vardı.", dict(kiz=True, giysi=PAL[2])), ("Kerem", "Evlerin duvarlarında resimler bulunurdu.", dict(kiz=False, giysi=PAL[1]))])
S.append(Q("Görselde üç öğrenci Çatalhöyük'le ilgili öğrendiklerini söylemektedir.\n\nHangi öğrencinin söylediği yanlıştır?",
           ["Ece", "Ali", "Kerem", "Ali ve Kerem"], "A", "kolay", "Tip3d", "görselli + hata bulma", "balon", f"gorseller/{T}_11.svg", "a",
           "Çatalhöyük'te evler bitişikti; sokak yoktu.", "Evler bitişik olduğu için aralarında sokak yoktu; insanlar damların üzerinde dolaşırdı. Ece'nin söylediği yanlıştır. Cevap A.",
           {"B": "Evler bitişikti; Ali doğru söylemiştir.", "C": "Duvar resimleri vardı; Kerem doğru söylemiştir.", "D": "İkisi de doğru söylemiştir."}, cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

S.append(Q("Göbeklitepe, 2018 yılında UNESCO Dünya Mirası Listesi'ne alınmıştır. Her yıl binlerce yerli ve yabancı turist burayı ziyaret etmektedir.\n\nAşağıdakilerden hangisi Göbeklitepe'nin günümüzdeki önemini açıklayan bir ifade DEĞİLDİR?",
           ["İnsanlık tarihinin ilk dönemlerine ışık tutar.", "Bölgenin turizmine ve ekonomisine katkı sağlar.", "Bugün hâlâ bir ibadet yeri olarak kullanılır.", "Tüm insanlığın ortak mirası olarak korunur."], "C", "orta", "Tip3a", "bağlam + olumsuz", "metin", None, "a",
           "Göbeklitepe bugün bir ören yeri ve dünya mirasıdır.", "Göbeklitepe bugün ibadet yeri olarak kullanılmaz; koruma altındaki bir ören yeridir. Diğer seçenekler önemini açıklar. Cevap C.",
           {"A": "Bu bir önemidir.", "B": "Turizm yoluyla ekonomiye katkı sağlar.", "D": "UNESCO listesindedir."}, kok_tipi="olumsuz"))

S.append(Q("Elif, \"Çatalhöyük'te yaşayanlar tarım yapsa da avlanmayı sürdürmüştür.\" görüşünü bir sunumda savunmak istemektedir.\n\nElif'in bu görüşünü desteklemek için kullanabileceği en uygun kanıt aşağıdakilerden hangisidir?",
           ["Evlerin damdan merdivenle girilecek biçimde yapılması", "Ev duvarlarındaki av sahneleri ve yaban hayvanı kemikleri", "Ev içindeki sekilerde depolanmış bol miktarda buğday", "Evlerde bulunan desenli ve boyalı çömlek parçaları"], "B", "orta", "Tip3k", "görüş + kanıt", "metin", None, "c",
           "Bir görüş, onunla doğrudan ilgili kanıtla desteklenir.", "Av sahneleri ve yaban hayvanı kemikleri avcılığın sürdüğünü doğrudan gösterir. Diğer seçenekler avcılıkla ilgili değildir. Cevap B.",
           {"A": "Bu, yapı biçimiyle ilgilidir.", "C": "Bu, tarımı gösterir.", "D": "Bu, çömlekçiliği gösterir."}))

S.append(Q("Çatalhöyük'te bulunan kilden kadın heykelcikleri hakkında iki araştırmacı şunları söylemiştir:\n\n1. araştırmacı: \"Bu heykelcikler bereket ve inançla ilgili olmalıdır.\"\n2. araştırmacı: \"Bunlar çocukların oyuncakları ya da süs eşyası da olabilir.\"\n\nBu durumdan çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Aynı buluntu farklı biçimlerde yorumlanabilir.", "Araştırmacılardan biri mutlaka yalan söylemektedir.", "Heykelciklerin hiçbir anlamı yoktur.", "Buluntular yorumlanmadan saklanmalıdır."], "A", "zor", "Tip3g", "bağlam + bakış açısı", "metin", None, "c",
           "Yazılı kaynağı olmayan buluntular farklı bakış açılarıyla yorumlanabilir.", "İki araştırmacı aynı heykelcikleri farklı yorumlamıştır. Bu, aynı kaynağın farklı bakış açılarıyla yorumlanabileceğini gösterir. Cevap A.",
           {"B": "Farklı yorum yapmak yalan söylemek değildir.", "C": "İkisi de bir anlam yüklemiştir.", "D": "Buluntular incelenip yorumlanır."}))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
