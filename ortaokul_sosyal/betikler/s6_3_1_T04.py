from s6_3_1_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = v02_adlar(["Zeynep", "Ali"])
S.append(Q("Görselde Zeynep ve Ali, yazıtlı bir taş anıtı incelemektedir.\n\nGörseli inceleyen öğrencilerin yaptığı aşağıdaki yorumlardan hangisi doğrudur?",
           ["Anıttaki işaretler, onu yapanların yazı kullandığını gösterir.", "Anıt, Uygurların bastığı bir kitabın sayfasıdır.", "Anıtta yazı yoktur, yalnızca süsleme vardır.", "Anıt, bir hükümdar otağının kapısıdır."], "A", "kolay", "Tip4c", "görselli + yorum", "resim", f"gorseller/{T}_01.svg", "d",
           "Taşa kazınmış işaretler bir yazının kullanıldığını gösterir.", "Anıtın üzerinde sıra sıra işaretler vardır; bu işaretler yazıdır ve anıtı yapanların yazı bildiğini gösterir. Cevap A.",
           {"B": "Anıt taştandır; kâğıda basılmış bir sayfa değildir.", "C": "Sıra sıra dizilmiş işaretler yazıdır.", "D": "Anıt yere dikilmiş bir taştır; çadır kapısı değildir."}, cizim=cz("sahne", "Yazıtlı taş (V02)")))

G[f"{T}_02"] = vv("V04", bant={0: "1", 1: "10", 2: "100"})
S.append(Q("Görselde Mete Han'ın Asya Hun ordusunda kurduğu onlu sistem gösterilmiştir. Bu sistemde ordu onar, yüzer ve biner kişilik birliklere ayrılmış, her birliğin başına bir komutan getirilmiştir.\n\nMete Han'ın orduyu bu biçimde düzenlemesinin en önemli amacı aşağıdakilerden hangisidir?",
           ["Büyük bir orduyu kolayca yönetmek ve komutları hızla iletmek", "Askerlerin sayısını her yıl azaltmak", "Askerlerin yalnızca otağın çevresinde kalmasını sağlamak", "Ordunun tarım yaparak yiyecek üretmesini sağlamak"], "A", "orta", "Tip3j", "görselli + neden", "şema", f"gorseller/{T}_02.svg", "d",
           "Kademeli birlikler büyük orduların yönetimini kolaylaştırır.", "Her birliğin bir komutanı olması, komutların kademe kademe hızla iletilmesini ve büyük ordunun kolay yönetilmesini sağlar. Cevap A.",
           {"B": "Onlu sistem asker sayısını azaltmak için kurulmamıştır.", "C": "Ordu bozkırda hareket hâlindeydi.", "D": "Onlu sistem bir ordu düzenidir; tarımla ilgili değildir."}, cizim=cz("şema", "Onlu sistem (V04)")))

G[f"{T}_03"] = vv("V06", isaret=N(2), bant={0: "", 1: ""})
S.append(Q("Görselde Uygurların yaşamındaki değişim iki panelle gösterilmiştir. Aşağıda bazı özellikler verilmiştir:\n\nI. Kalıcı konut\nII. Taşınabilir konut\nIII. Tarım\nIV. Hayvancılık\n\n1 numaralı panel bu özelliklerden hangileriyle eşleşir?",
           ["II ve IV", "I ve III", "I ve IV", "II ve III"], "A", "orta", "Tip2d", "görselli + eşleştirme", "resim", f"gorseller/{T}_03.svg", "c",
           "Göçebe yaşamda taşınabilir konut ve hayvancılık, yerleşik yaşamda kalıcı konut ve tarım öne çıkar.", "1 numaralı panelde çadır (taşınabilir konut) ve koyunlar (hayvancılık) vardır. Cevap A.",
           {"B": "Kalıcı konut ve tarım 2 numaralı paneldedir.", "C": "1 numaralı panelde kalıcı konut yoktur.", "D": "1 numaralı panelde tarım yoktur."}, cizim=cz("önce/sonra", "Paneller (V06)")))

G[f"{T}_04"] = vv("V09", isaret=N(3), bant={0: "", 1: "", 2: ""})
S.append(Q("Görseldeki tablonun satırlarına devlet adları yazılmamıştır. Bir öğrenci, yazıtlı taş sütununda Orhun Yazıtları için 2. satırı, buğday sütununda yerleşik hayata geçen ilk Türk devleti için 3. satırı işaretleyecektir.\n\nBuna göre 2 ve 3 numaralı satırlara yazılması gereken devletler hangi seçenekte doğru verilmiştir?\n\n(Seçenekler 2. satır / 3. satır sırasıyla verilmiştir.)",
           ["Kök Türk / Uygur", "Uygur / Kök Türk", "Asya Hun / Uygur", "Kök Türk / Asya Hun"], "A", "orta", "Tip4b", "görselli + sütunlu", "tablo", f"gorseller/{T}_04.svg", "c",
           "Orhun Yazıtları Kök Türklere aittir; yerleşik hayata geçen ilk Türk devleti Uygurlardır.", "2. satır Kök Türk, 3. satır Uygur olmalıdır. Cevap A.",
           {"B": "İki satır yer değiştirmiştir.", "C": "Orhun Yazıtları Asya Hunlarına ait değildir.", "D": "Yerleşik hayata geçen ilk Türk devleti Asya Hunları değildir."}, cizim=cz("tablo", "Devlet-katkı (V09)")))

G[f"{T}_05"] = vv("V12", bant={0: ""})
S.append(Q("Görselde ilk Türklerin yaşamından bir kesit gösterilmiştir.\n\nGörseldeki öğelerden hangisi ilk Türklerin hayvancılıkla geçindiğini gösteren bir kanıttır?",
           ["Koyunlar ve inek", "Otağın süslü kubbesi", "Yanan ateş", "Yeşil çadır"], "A", "kolay", "Tip3e", "görselli + kanıt", "resim", f"gorseller/{T}_05.svg", "c",
           "Bozkırdaki göçebe Türklerin temel geçim kaynağı hayvancılıktır.", "Koyunlar ve inek, hayvancılığı doğrudan gösteren öğelerdir. Cevap A.",
           {"B": "Otağ hükümdar çadırıdır; hayvancılığı göstermez.", "C": "Ateş ısınma ve yemek için kullanılır.", "D": "Çadır göçebe yaşamı gösterir ama hayvancılığın kanıtı değildir."}, cizim=cz("sahne", "Bozkır (V12)")))

G[f"{T}_06"] = karsilastir(("Kök Türkler", ["Göçebe yaşam", "Konut: çadır", "Yazılar taşlara kazındı."]), ("Uygurlar", ["Yerleşik yaşam", "Konut: kerpiç ev", "Yazılar kâğıda basıldı."]))
S.append(Q("Görselde Kök Türkler ile Uygurların bazı özellikleri karşılaştırılmıştır.\n\nBu karşılaştırmadan aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Yaşam biçimi, konut türünü ve yazı malzemesini etkilemiş olabilir.", "Kök Türkler yazıyı hiç kullanmamıştır.", "Uygurlar çadırda yaşamaya devam etmiştir.", "İki devletin yaşam biçimi tamamen aynıdır."], "A", "orta", "Tip3b", "görselli + çıkarım", "tablo", f"gorseller/{T}_06.svg", "d",
           "Yerleşik yaşam kalıcı konutları ve kâğıt gibi malzemelerin kullanımını kolaylaştırır.", "Göçebe Kök Türkler çadırda yaşamış ve taşa yazmış; yerleşik Uygurlar kerpiç evde yaşamış ve kâğıda basmıştır. Yaşam biçimi konutu ve yazı malzemesini etkilemiştir. Cevap A.",
           {"B": "Kök Türkler yazılarını taşlara kazımıştır.", "C": "Uygurların konutu kerpiç evdir.", "D": "Biri göçebe, diğeri yerleşiktir."}, cizim=cz("karşılaştırma", "Kök Türk–Uygur", "kod (svg)")))

S.append(Q("İlk Türk devletleriyle ilgili şu ifadeler verilmiştir:\n\nI. Kurultay, devlet işlerinin görüşüldüğü meclistir.\nII. Töre, yazılı bir anayasadır.\nIII. Balbal, mezarların yanına dikilen ve ölen kişinin yendiği düşmanları temsil eden taşlardır.\n\nBu ifadelerden hangileri doğrudur?",
           ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "orta", "Tip1", "öncüllü + kavram", "metin", None, "c",
           "Töre yazısız hukuk kurallarıdır.", "Kurultay meclistir (I), balbal mezar taşıdır (III). Töre yazılı değil, yazısız hukuktur (II yanlış). Cevap A.",
           {"B": "III de doğrudur.", "C": "II yanlıştır.", "D": "II yanlıştır."}))

S.append(Q("Uygurlar, Türkistan'da kurulan ilk Türk devletleri arasında önemli bir yere sahiptir.\n\nUygurlarla ilgili aşağıdakilerden hangisi söylenemez?",
           ["Göçebe yaşamı sürdürüp hiç şehir kurmamışlardır.", "Tahta baskıyla kâğıda yazı basmışlardır.", "Şehirlerinde kütüphaneler bulunmuştur.", "Tarımla uğraşmışlardır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "ç",
           "Uygurlar yerleşik hayata geçerek şehirler kurmuştur.", "Uygurlar yerleşik hayata geçen ilk Türk devletidir ve şehirler kurmuştur. Cevap A.",
           {"B": "Uygurlar tahta baskı kullanmıştır.", "C": "Uygur şehirlerinde kütüphaneler vardı.", "D": "Uygurlar tarımla uğraşmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kaan", "Uygurlar tahta kalıplarla hangi tür eserler basmıştır?", dict(kiz=False, giysi=PAL[2], sac=1)), ("İpek", "Asya Hunlarının en ünlü hükümdarı kimdir?", dict(kiz=True, giysi=PAL[0], sac=2))])
S.append(Q("Öğretmen sınıfa şu kaynağı okumuştur: \"Uygurlar kâğıt üretmiş ve tahta kalıplarla baskı yapmıştır.\" Ardından öğrencilerden bu kaynağa dayanan birer soru sormalarını istemiştir. Görselde Kaan ve İpek'in soruları verilmiştir.\n\nHangi öğrencinin sorusu kaynağa dayanan bir sorudur?",
           ["Kaan", "İpek", "İkisi de", "İkisi de değildir"], "A", "orta", "Tip3k", "görselli + soru sorma", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Kaynağa dayalı soru, kaynakta geçen bilgiden yola çıkar.", "Kaan'ın sorusu kaynaktaki tahta baskı bilgisinden yola çıkmaktadır. İpek'in sorusu Asya Hunlarıyla ilgilidir; kaynakta yer almaz. Cevap A.",
           {"B": "İpek'in sorusu kaynakla ilgili değildir.", "C": "İpek'in sorusu kaynağa dayanmaz.", "D": "Kaan'ın sorusu kaynağa dayanır."}, cizim=cz("konuşma balonları", "Sorular", "kod (svg)")))

S.append(Q("Uygurlar kâğıt üretmiş ve tahta kalıplarla aynı metni birçok kez basabilmiştir.\n\nUygurlar baskı tekniğini kullanmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Yazılı eserlerin çoğaltılmasının zorlaşması", "Uygurların tarımı tamamen bırakması", "Kök Türklerin yazıtları daha önce dikmesi", "Uygurların göçebe yaşama hemen dönmesi"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Baskı tekniği yazılı eserlerin hızla çoğaltılmasını sağlar.", "Baskı olmasaydı her kitabın elle yazılması gerekir, eserlerin çoğaltılması zorlaşırdı. Cevap A.",
           {"B": "Baskı tekniği tarımla ilgili değildir.", "C": "Yazıtların tarihi Uygur baskısına bağlı değildir.", "D": "Baskı tekniğinin olmaması yaşam biçimini hemen değiştirmez."}))

S.append(Q("Uygurların yerleşik hayata geçmesinin Türk medeniyetine katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Şehirlerde tarım, mimari ve yazılı kültür gelişmiş; kütüphaneler ve basılı eserler ortaya çıkmıştır.", "Yerleşik hayatla Uygurlar hayvancılığı bırakmış ve geçimlerini yalnızca ticaretle sağlamaya başlamıştır.", "Yerleşik hayat daha çok ordunun güçlenmesini sağlamış ve onlu ordu sisteminin kurulmasına yol açmıştır.", "Yerleşik hayatla birlikte Uygurlar taşlara yazıt dikmeye başlamış ve Orhun Yazıtlarını oluşturmuştur."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "d",
           "Yerleşik hayat kalıcı yapıların, tarımın ve yazılı kültürün gelişmesini sağlar.", "Uygurlar yerleşik hayatla şehirler kurmuş, tarımı ve mimariyi geliştirmiş, kütüphaneler ve basılı eserler oluşturmuştur. Cevap A.",
           {"B": "Hayvancılık yerleşik hayatta da sürmüştür.", "C": "Onlu sistem Asya Hunlarına aittir.", "D": "Orhun Yazıtları Kök Türklere aittir."}))

S.append(Q("İlk Türk devletlerinde hükümdarın yaşadığı ve devlet işlerinin yürütüldüğü büyük, süslü çadıra ne ad verilir?",
           ["Otağ", "Balbal", "Töre", "Kurultay"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "c",
           "Otağ hükümdar çadırıdır.", "Hükümdarın yaşadığı büyük ve süslü çadıra otağ denir. Cevap A.",
           {"B": "Balbal mezar taşıdır.", "C": "Töre yazısız hukuktur.", "D": "Kurultay meclistir."}))

G[f"{T}_13"] = sutun_grafik("Okul kütüphanesindeki ilk Türk devletleri kitapları", ["Asya Hun", "Kök Türk", "Uygur"], [8, 14, 10], eksen="Kitap sayısı", ymax=16, adim=4, deger_yaz=True)
S.append(Q("Grafikte bir okul kütüphanesinde ilk Türk devletleriyle ilgili kitapların devletlere göre sayısı verilmiştir.\n\nBir öğrenci bu kitapların hepsinden bilgi toplamak isterse kaç kitap incelemesi gerekir?",
           ["32", "22", "24", "42"], "A", "kolay", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki tüm değerler toplanır.", "8 + 14 + 10 = 32. Cevap A.",
           {"B": "Kök Türk ve Asya Hun kitapları toplanmıştır.", "C": "Kök Türk ve Uygur kitapları toplanmıştır.", "D": "Bir sayı yanlış okunmuştur."}, cizim=cz("sütun grafik", "Kütüphane kitapları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Yazı tahtaya ters oyulur"), ("2", "?"), ("3", "Kâğıt kalıba bastırılır"), ("4", "Sayfalar kitap yapılır")], yon='yatay')
S.append(Q("Görseldeki akışta Uygurların tahta baskı yönteminin aşamaları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kalıp mürekkeplenir", "Kitap okunur", "Taşa yazı kazınır", "Sayfalar ciltlenir"], "A", "orta", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "c",
           "Tahta baskıda kalıp mürekkeplenip kâğıda bastırılır.", "Yazı oyulduktan sonra kalıp mürekkeplenir; ardından kâğıt bastırılır. Cevap A.",
           {"B": "Kitap, baskı tamamlandıktan sonra okunur.", "C": "Taşa yazı kazıma Kök Türklerin yöntemidir.", "D": "Ciltleme son aşamadadır."}, cizim=cz("akış", "Tahta baskı", "kod (svg)")))

anahtar_s(S, 3104, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
