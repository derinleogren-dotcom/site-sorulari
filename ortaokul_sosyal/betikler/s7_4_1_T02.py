from s7_4_1_ortak import *
G = {}; S = []; T = "T02"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = v06()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 okul, 2 hastane, 3 gazete, 4 otobüs, 5 ev, 6 seçim sandığı. Her kart, anayasada güvence altına alınan bir hakkı ya da özgürlüğü temsil etmektedir.\n\nHangi numaralı kart basın özgürlüğünü temsil eder?",
    ["3", "1", "4", "6"], "A", "kolay", "Tip2a", "görselli + eşleştirme", "kart", g(1), "a",
    "Demokratik devlette basın özgürdür; sansür uygulanmaz.", "Gazete, basın özgürlüğünün simgesidir. Okul eğitim, otobüs seyahat, sandık seçme hakkını temsil eder. Cevap A.",
    {"B": "Okul eğitim hakkını temsil eder.", "C": "Otobüs seyahat özgürlüğünü temsil eder.", "D": "Sandık seçme hakkını temsil eder."}, cizim=cz("kartlar", "Hak kartları (V06)")))

G[f"{T}_02"] = v07("Sosyal devlet")
S.append(Q("Kavram haritasının merkezinde Türk bayrağı, çevresinde ise Türkiye Cumhuriyeti'nin niteliklerini temsil eden simgeler vardır: seçim sandığı, terazi, hastane, cami-kilise-havra ve kitap. Sağ alttaki kutuya bir öğrenci \"Sosyal devlet\" yazmıştır.\n\nÖğrencinin yazdığı nitelik, haritadaki hangi simgeyle aynı niteliği temsil eder?",
    ["Hastane", "Terazi", "Seçim sandığı", "Cami-kilise-havra"], "A", "orta", "Tip2b", "görselli + kavram haritası", "kavram haritası", g(2), "b",
    "Sosyal devletin en belirgin örnekleri sağlık, eğitim ve sosyal yardım hizmetleridir.", "Hastane, vatandaşa sunulan sağlık hizmetini, yani sosyal devleti temsil eder. Cevap A.",
    {"B": "Terazi hukuk devletini temsil eder.", "C": "Sandık demokrasiyi temsil eder.", "D": "İbadethaneler laikliği temsil eder."}, cizim=cz("kavram haritası", "Nitelikler haritası (V07)")))

G[f"{T}_03"] = v09()
S.append(Q("Görselde bir sınıfta yapılan sınıf başkanlığı seçimi gösterilmiştir. Tahtadaki çeteleye göre kırmızı aday 12, mavi aday 9, sarı aday 5 oy almıştır. Seçime sınıftaki bütün öğrenciler katılmıştır.\n\nBu seçimle ilgili aşağıdaki yargılardan hangisine ulaşılabilir?",
    ["Seçimi kazanan aday, oyların yarısından azını almıştır.", "Mavi aday oyların yarısından fazlasını almıştır.", "Sarı adayın oy sayısı mavi adayınkinden fazladır.", "Sınıfta 30 öğrenci vardır."], "A", "zor", "Tip5c", "görselli + veri yorumu", "resim", g(3), "c",
    "Seçimlerde çoğunluğun kararı geçerlidir; oylar dikkatle sayılır.", "Toplam oy 12 + 9 + 5 = 26'dır. Kazanan kırmızı aday 12 oy almıştır; 12, 26'nın yarısı olan 13'ten azdır. Cevap A.",
    {"B": "Mavi 9 oy almıştır; 13'ten azdır.", "C": "Sarı 5, mavi 9 oy almıştır.", "D": "Toplam oy 26'dır."}, cizim=cz("sahne", "Sınıf seçimi (V09)")))

G[f"{T}_04"] = v11()
S.append(Q("Grafikte bir okulun 7. sınıf öğrencilerine \"Türkiye Cumhuriyeti'nin niteliklerinden hangisini anlatan bir pano hazırlamak istersiniz?\" sorusunun cevapları simgelerle gösterilmiştir. Simgeler soldan sağa seçim sandığı, terazi, hastane, cami-kilise-havra ve kitaptır.\n\nGrafiğe göre en çok tercih edilen nitelik aşağıdakilerden hangisidir?",
    ["Demokratik devlet", "Hukuk devleti", "Sosyal devlet", "Laik devlet"], "A", "kolay", "Tip5a", "grafikli + okuma", "grafik", g(4), "a",
    "Grafikte en uzun sütun en çok tercih edileni gösterir.", "En uzun sütun seçim sandığına aittir (10). Sandık demokratik devleti temsil eder. Cevap A.",
    {"B": "Terazi 8 ile ikinci sıradadır.", "C": "Hastane 6 kişi tarafından seçilmiştir.", "D": "İbadethaneler 5 kişi tarafından seçilmiştir."}, cizim=cz("sütun grafik", "Pano tercihi (V11)")))

G[f"{T}_05"] = v12h(("Nitelik", "Örnek"), {(0, 0): "Demokratik devlet", (1, 0): "Hukuk devleti", (2, 0): "Sosyal devlet", (3, 0): "?"})
S.append(Q("Tabloda Türkiye Cumhuriyeti'nin niteliklerini temsil eden simgeler ve nitelik adları verilmiştir. Son satırda cami, kilise ve havra simgesinin karşısındaki hücre boş bırakılmıştır.\n\nBoş hücreye yazılması gereken nitelik aşağıdakilerden hangisidir?",
    ["Laik devlet", "Sosyal devlet", "Demokratik devlet", "Hukuk devleti"], "A", "kolay", "Tip3i", "tablolu + tamamlama", "tablo", g(5), "b",
    "Laik devlet, farklı inançlara eşit uzaklıkta durur.", "Farklı dinlere ait ibadethanelerin bir arada bulunması laiklik niteliğini temsil eder. Cevap A.",
    {"B": "Sosyal devlet tabloda hastane satırındadır.", "C": "Demokratik devlet sandık satırındadır.", "D": "Hukuk devleti terazi satırındadır."}, cizim=cz("tablo", "Nitelik tablosu (V12)")))

G[f"{T}_06"] = v01()
S.append(Q("Görselde seçim günü oy kullanmak için sıraya girmiş üç kuşaktan seçmenler, oy kabini ve şeffaf seçim sandığı gösterilmiştir.\n\nSandığın şeffaf olmasının amacı aşağıdakilerden hangisidir?",
    ["Seçimin güvenilir olmasını sağlamak ve sandığa önceden oy atılmadığını göstermek", "Seçmenlerin kime oy verdiğini herkesin görmesini sağlamak", "Oy pusulalarının daha hızlı sayılmasını sağlamak", "Sandığın daha az yer kaplamasını sağlamak"], "A", "orta", "Tip3g", "görselli + amaç", "resim", g(6), "c",
    "Demokratik seçimlerde oy gizli, sayım ise açık ve denetlenebilir olmalıdır.", "Şeffaf sandık içinin boş ya da dolu olduğunu herkese gösterir; böylece seçimin güvenilirliği artar. Oylar kabinde gizli kullanıldığı için kimin kime oy verdiği görünmez. Cevap A.",
    {"B": "Oy gizlidir; zarflar kapalıdır.", "C": "Sayım hızıyla ilgili değildir.", "D": "Yer kaplamakla ilgili değildir."}, cizim=cz("sahne", "Sandık başı (V01)")))

S.append(Q("Türkiye Cumhuriyeti'nin nitelikleriyle ilgili şu bilgiler verilmiştir:\n\nI. Devletin resmî dili Türkçedir.\nII. Başkenti Ankara'dır.\nIII. Millî marşı İstiklal Marşı'dır.\n\nBu bilgilerden hangileri Anayasa'nın 3. maddesinde yer alır?",
    ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
    "Anayasa'nın 3. maddesi devletin bütünlüğünü, dilini, bayrağını, millî marşını ve başkentini belirler.", "Anayasa'nın 3. maddesine göre dil Türkçe, bayrak ay yıldızlı al bayrak, millî marş İstiklal Marşı, başkent Ankara'dır. Üçü de yer alır. Cevap D.",
    {"A": "II ve III de yer alır.", "B": "III de yer alır.", "C": "I de yer alır."}))

G[f"{T}_08"] = kartlar([("Haber 1", "Belediye, ihtiyaç sahibi ailelere kış boyunca ücretsiz yakacak dağıttı.", {}), ("Haber 2", "Mahkeme, bir bakanlığın kanuna aykırı bulunan kararını iptal etti.", {}), ("Haber 3", "Yerel seçimlerde seçmenler muhtarlarını belirlemek için sandığa gitti.", {})], sutun=1, baslik="Gazete haberleri")
S.append(Q("Kartlarda bir gazetede yer alan üç haber verilmiştir.\n\nHaberler sırasıyla Türkiye Cumhuriyeti'nin hangi nitelikleriyle eşleştirilmelidir?",
    ["Sosyal devlet – Hukuk devleti – Demokratik devlet", "Hukuk devleti – Sosyal devlet – Demokratik devlet", "Sosyal devlet – Demokratik devlet – Laik devlet", "Laik devlet – Hukuk devleti – Sosyal devlet"], "A", "orta", "Tip2e", "görselli + bağlam eşleştirme", "kart", g(8), "b",
    "Nitelikler günlük hayattaki olaylarda somut olarak görülür.", "Yakacak yardımı sosyal devlet, bakanlık kararının mahkemece iptali hukuk devleti, muhtar seçimi demokratik devlettir. Cevap A.",
    {"B": "İlk iki eşleşme yer değiştirmiştir.", "C": "Mahkeme kararı hukuk devletidir; seçim demokrasidir.", "D": "Yakacak yardımı laiklikle ilgili değildir."}, cizim=cz("kartlar", "Haberler", "kod (svg)")))

S.append(Q("1924 Anayasası'nda \"Türkiye Devleti'nin dini, din-i İslam'dır.\" ifadesi yer alıyordu. Bu ifade 1928'de anayasadan çıkarıldı. 1937'de ise laiklik ilkesi anayasaya eklendi.\n\nBu gelişmelerden aşağıdakilerden hangisi çıkarılabilir?",
    ["Laiklik ilkesi, anayasaya aşama aşama yapılan değişikliklerle yerleşmiştir.", "Laiklik ilkesi Cumhuriyet'in ilanıyla aynı gün anayasaya girmiştir.", "1924 Anayasası'nda devletin bir resmî dini yoktu.", "Laiklik ilkesi 1928'de anayasaya eklenmiştir."], "A", "zor", "Tip3b", "bağlam + çıkarım", "metin", None, "a",
    "Laiklik, Cumhuriyet'in ilk yıllarında adım adım hayata geçirilmiştir.", "Önce resmî din ifadesi çıkarılmış (1928), sonra laiklik eklenmiştir (1937). Bu, ilkenin aşama aşama yerleştiğini gösterir. Cevap A.",
    {"B": "Laiklik 1937'de eklenmiştir.", "C": "1924 Anayasası'nda resmî din ifadesi vardı.", "D": "1928'de yalnızca resmî din ifadesi çıkarılmıştır."}))

G[f"{T}_10"] = balonlar([("Mert", "Sosyal devlet, devletin yalnızca zengin vatandaşlara hizmet vermesidir.", dict(kiz=False, giysi=PAL[0], sac=1)), ("Zeynep", "Laiklik, din ve devlet işlerinin ayrılması ve herkese din ve vicdan özgürlüğü tanınmasıdır.", dict(kiz=True, giysi=PAL[3], sac=2)), ("Berk", "Hukuk devletinde mahkemeler hükümetin emriyle karar verir.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde üç öğrencinin Türkiye Cumhuriyeti'nin nitelikleriyle ilgili söyledikleri verilmiştir.\n\nHangi öğrencinin ya da öğrencilerin söylediği doğrudur?",
    ["Yalnız Zeynep", "Yalnız Mert", "Mert ve Berk", "Zeynep ve Berk"], "A", "orta", "Tip3h", "görselli + doğruluk değerlendirme", "konuşma", g(10), "c",
    "Nitelikler doğru tanımlandığında birbirinden ayırt edilir.", "Sosyal devlet bütün vatandaşları, özellikle ihtiyaç sahiplerini gözetir (Mert yanlış). Hukuk devletinde mahkemeler bağımsızdır (Berk yanlış). Zeynep doğrudur. Cevap A.",
    {"B": "Sosyal devlet yalnız zenginlere hizmet etmez.", "C": "İkisi de yanlıştır.", "D": "Mahkemeler bağımsızdır; Berk yanlıştır."}, cizim=cz("konuşma balonu", "Üç öğrenci", "kod (svg)")))

G[f"{T}_11"] = akis([("1", "TBMM bir kanun çıkarır"), ("2", "Bir vatandaş kanunun anayasaya aykırı olduğunu düşünür"), ("3", "?"), ("4", "Aykırı bulunan kanun iptal edilir")], yon='yatay')
S.append(Q("Akışta, anayasaya aykırı bir kanunun iptal edilme süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
    ["Anayasa Mahkemesi kanunu inceler", "Vatandaşlar sokakta oylama yapar", "Kanun yeniden yazılması için halka dağıtılır", "Cumhurbaşkanı yeni seçim yapılmasına karar verir"], "A", "orta", "Tip3j", "görselli + süreç tamamlama", "şema", g(11), "a",
    "Hukuk devletinde kanunların anayasaya uygunluğu yargı tarafından denetlenir.", "Kanunun anayasaya uygunluğunu Anayasa Mahkemesi denetler ve aykırı bulursa iptal eder. Cevap A.",
    {"B": "Kanunlar sokak oylamasıyla iptal edilmez.", "C": "Kanunlar halka dağıtılarak değiştirilmez.", "D": "Seçim kararı kanunun iptaliyle ilgili değildir."}, cizim=cz("akış", "Kanunun denetimi", "kod (svg)")))

S.append(Q("Aşağıdakilerden hangisi laik devlet niteliğiyle bağdaşmaz?",
    ["Devletin, vatandaşlarını inançlarına göre farklı haklara sahip kılması", "Herkesin dilediği inanca sahip olabilmesi", "Kimsenin ibadete zorlanamaması", "Kimsenin inancından dolayı kınanamaması"], "A", "orta", "Tip3a", "olumsuz + değerlendirme", "metin", None, "a",
    "Laik devlette vatandaşlar inançlarından dolayı ayrıcalık ya da ayrımla karşılaşmaz.", "İnanca göre farklı haklar tanımak eşitliğe ve laikliğe aykırıdır. Diğerleri din ve vicdan özgürlüğünün gereğidir. Cevap A.",
    {"B": "İnanç özgürlüğü laikliğin gereğidir.", "C": "İbadete zorlanmamak laikliğin gereğidir.", "D": "İnançtan dolayı kınanmamak anayasal güvencedir."}, kok_tipi="olumsuz"))

S.append(Q("Bir ülkede devlet; yollar, köprüler, okullar ve hastaneler yapmaktadır. Ancak bu ülkede yöneticiler seçimle belirlenmemekte, mahkemeler yöneticilerin kararlarını denetleyememektedir.\n\nBu ülke için aşağıdaki yorumlardan hangisi yapılabilir?",
    ["Sosyal hizmetler sunulsa da demokratik devlet ve hukuk devleti nitelikleri eksiktir.", "Okul ve hastane yapıldığı için bütün temel nitelikleri taşıyan, demokratik ve sosyal bir hukuk devletidir.", "Bu ülkede yalnız hukuk devleti niteliği vardır; vatandaşlara hiçbir sosyal hizmet sunulmamaktadır.", "Yöneticiler halk tarafından düzenli seçimlerle belirlendiği için demokratik bir ülkedir."], "A", "zor", "Tip3k", "uzun şıklı + bağlam yorum", "metin", None, "c",
    "Bir devletin nitelikleri birbirini tamamlar; biri olmadan diğerleri eksik kalır.", "Okul ve hastane sosyal devleti gösterir. Seçim olmaması demokratik, yargı denetimi olmaması hukuk devleti niteliğinin eksik olduğunu gösterir. Cevap A.",
    {"B": "Seçim ve yargı denetimi yoktur.", "C": "Yargı denetimi yoktur; sosyal hizmet vardır.", "D": "Yöneticiler seçimle belirlenmemektedir."}))

G[f"{T}_14"] = karsilastir(("Saltanat yönetimi", ["Yönetim babadan oğula geçer", "Egemenlik hükümdara aittir", "?"]), ("Cumhuriyet yönetimi", ["Yöneticiler seçimle belirlenir", "Egemenlik millete aittir", "Yöneticiler belirli süre görev yapar"]))
S.append(Q("Görselde saltanat ve cumhuriyet yönetimleri karşılaştırılmıştır. Saltanat yönetimi kutusundaki son madde boş bırakılmıştır.\n\nBoş bırakılan yere aşağıdakilerden hangisi yazılmalıdır?",
    ["Hükümdar ömür boyu görevde kalır", "Yöneticiler halk tarafından seçilir", "Kanunları millet adına meclis yapar", "Yöneticiler dört yılda bir değişir"], "A", "kolay", "Tip3l", "görselli + karşılaştırma", "şema", g(14), "b",
    "Karşılaştırmada her madde, karşı sütundaki maddenin zıddıdır.", "Cumhuriyette yöneticiler belirli süre görev yapar; saltanatta ise hükümdar ömür boyu görevde kalır. Cevap A.",
    {"B": "Seçim cumhuriyetin özelliğidir.", "C": "Meclis cumhuriyetin özelliğidir.", "D": "Belirli süre görev cumhuriyetin özelliğidir."}, cizim=cz("karşılaştırma", "Saltanat-cumhuriyet", "kod (svg)")))

anahtar_s(S, 3772, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
