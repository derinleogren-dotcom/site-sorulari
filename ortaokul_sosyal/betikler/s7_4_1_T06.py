from s7_4_1_ortak import *
G = {}; S = []; T = "T06"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = v08()
S.append(Q("Zaman şeridinde soldan sağa şu gelişmeler simgelerle gösterilmiştir:\n1 TBMM'nin açılması (1920)\n2 Cumhuriyet'in ilanı (1923)\n3 1924 Anayasası'nın (Teşkilât-ı Esasiye Kanunu) kabulü\n4 Kadınlara milletvekili seçme ve seçilme hakkının verilmesi (1934)\n5 Laiklik ilkesinin anayasaya girmesi (1937)\n\nBu gelişmelerle ilgili aşağıdakilerden hangisi söylenebilir?",
    ["Devletin temel nitelikleri, Cumhuriyet'in ilanından sonra da yapılan düzenlemelerle güçlendirilmiştir.", "Bütün temel nitelikler TBMM'nin açıldığı gün anayasaya yazılmıştır.", "Cumhuriyet'in ilanı, TBMM'nin açılmasından önce gerçekleşmiştir.", "Kadınlara seçme hakkı laiklik ilkesinden sonra verilmiştir."], "A", "orta", "Tip2d", "görselli + zaman şeridi yorumu", "zaman şeridi", g(1), "c",
    "Cumhuriyet'in nitelikleri bir süreç içinde, aşama aşama yerleşmiştir.", "1923'ten sonra 1924, 1934 ve 1937'de yapılan düzenlemeler nitelikleri güçlendirmiştir. Cevap A.",
    {"B": "Laiklik 1937'de, kadınların seçme hakkı 1934'te gelmiştir.", "C": "TBMM 1920'de, Cumhuriyet 1923'te.", "D": "1934, 1937'den öncedir."}, cizim=cz("zaman şeridi", "Gelişmeler (V08)")))

G[f"{T}_02"] = v04()
S.append(Q("Görselde aynı caddede cami, kilise ve havra ile bu yapıların önünden geçen insanlar gösterilmiştir.\n\nBu görsel, Anayasa'daki aşağıdaki ifadelerden hangisiyle doğrudan ilişkilidir?",
    ["\"Herkes, vicdan, dinî inanç ve kanaat hürriyetine sahiptir.\"", "\"Herkes, sağlıklı ve dengeli bir çevrede yaşama hakkına sahiptir.\"", "\"Kimse, eğitim ve öğrenim hakkından yoksun bırakılamaz.\"", "\"Vatandaşlar, seçme ve seçilme hakkına sahiptir.\""], "A", "orta", "Tip2j", "görselli + metin eşleştirme", "resim", g(2), "a",
    "Laiklik, din ve vicdan özgürlüğünün anayasal güvencesidir.", "Farklı inançlara ait ibadethaneler din ve vicdan özgürlüğünü, yani laikliği gösterir. Cevap A.",
    {"B": "Çevre hakkıyla ilgilidir.", "C": "Eğitim hakkıyla ilgilidir.", "D": "Siyasi haklarla ilgilidir."}, cizim=cz("sahne", "İbadethaneler (V04)")))

G[f"{T}_03"] = v05()
S.append(Q("Görselde belediye görevlisinin yaşlı bir kadına gıda kolisi verdiği, yolda ambulansın ve okul servisinin bulunduğu bir sokak gösterilmiştir. Bu hizmetlerin giderleri vatandaşların ödediği vergilerle karşılanmaktadır.\n\nBu bilgiye göre vergi ödemekle sosyal devlet arasındaki ilişki için aşağıdakilerden hangisi söylenebilir?",
    ["Ödenen vergiler, devletin ihtiyaç sahiplerine hizmet sunmasını mümkün kılar.", "Vergiler yalnızca seçimlerin yapılması için kullanılır.", "Sosyal hizmetler yalnızca vergi ödeyenlere sunulur.", "Vergi ödemek, sosyal devlet hizmetlerini azaltır."], "A", "zor", "Tip3p", "görselli + bağlam ilişkilendirme", "resim", g(3), "c",
    "Vatandaşlık sorumlulukları, sosyal devletin sürdürülmesini sağlar.", "Gıda yardımı, ambulans ve okul servisi vergilerle karşılanır; vergiler sosyal hizmetlerin kaynağıdır. Cevap A.",
    {"B": "Vergiler birçok kamu hizmetinde kullanılır.", "C": "Sosyal hizmetler ihtiyaç sahibi herkese sunulur.", "D": "Vergiler sosyal hizmetlerin kaynağıdır."}, cizim=cz("sahne", "Sosyal hizmetler (V05)")))

G[f"{T}_04"] = v10()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 seçim sandığı, 2 terazi, 3 hastane, 4 cami-kilise-havra, 5 ambulans, 6 gazete, 7 okul, 8 gıda kolisi. Kartlar \"Demokratik\", \"Laik\", \"Sosyal\" ve \"Hukuk\" kutularına yerleştirilecektir.\n\nEn çok kartın yerleştirileceği kutu ve kart sayısı aşağıdakilerden hangisidir?",
    ["Sosyal – 4", "Demokratik – 2", "Hukuk – 2", "Laik – 3"], "A", "orta", "Tip2e", "görselli + sınıflama sayma", "kart", g(4), "b",
    "Sınıflamada her kart yalnızca bir kutuya yerleştirilir.", "Sosyal: hastane, ambulans, okul, koli (4). Demokratik: sandık, gazete (2). Hukuk: terazi (1). Laik: ibadethaneler (1). Cevap A.",
    {"B": "Demokratik kutuda 2 kart vardır ama en çok değildir.", "C": "Hukuk kutusunda yalnızca terazi vardır.", "D": "Laik kutusunda yalnızca ibadethaneler vardır."}, cizim=cz("kartlar", "Sınıflama kartları (V10)")))

G[f"{T}_05"] = v02()
S.append(Q("Görselin sol bölümünde bir hükümdar çadırı, sağ bölümünde ise Türk bayrağının dalgalandığı meclis binası ve seçim sandığı gösterilmiştir.\n\nGörselin sağ bölümündeki yönetim anlayışında aşağıdakilerden hangisi görülmez?",
    ["Ülkeyi yönetme yetkisinin bir aileye miras olarak geçmesi", "Milletin temsilcilerini seçimle belirlemesi", "Kanunların millet adına meclis tarafından yapılması", "Yöneticilerin belirli süre için görev yapması"], "A", "orta", "Tip3a", "görselli + olumsuz", "önce/sonra", g(5), "a",
    "Cumhuriyette yönetim bir aileye ait değildir; egemenlik millettedir.", "Meclis ve sandık cumhuriyeti gösterir. Yetkinin aileye miras kalması saltanatın, yani sol bölümün özelliğidir. Cevap A.",
    {"B": "Sandık seçimi gösterir.", "C": "Meclis kanun yapar.", "D": "Seçilen yöneticiler süreli görev yapar."}, kok_tipi="olumsuz", cizim=cz("önce/sonra", "Saltanattan cumhuriyete (V02)")))

S.append(Q("Türkiye Cumhuriyeti'nin nitelikleriyle ilgili şu bilgiler verilmiştir:\n\nI. Devletin bütün işlemleri yargı denetimine açıktır.\nII. Kanunlar anayasaya aykırı olamaz.\nIII. Herkes kanun önünde eşittir.\n\nBu bilgilerden hangileri hukuk devleti niteliğiyle ilgilidir?",
    ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "b",
    "Hukuk devletinde yargı denetimi, anayasanın üstünlüğü ve eşitlik birlikte bulunur.", "Üç bilgi de hukuk devletinin gereğidir. Cevap D.",
    {"A": "II ve III de hukuk devletiyle ilgilidir.", "B": "III de hukuk devletiyle ilgilidir.", "C": "I de hukuk devletiyle ilgilidir."}))

G[f"{T}_07"] = sutun_grafik("Okul meclisi seçimine katılım", ["5. sınıflar", "6. sınıflar", "7. sınıflar", "8. sınıflar"], [80, 90, 70, 100], eksen="Oy kullanan öğrenci (%)", ymax=100, adim=20, deger_yaz=True)
S.append(Q("Grafikte bir okulda yapılan okul meclisi seçimine sınıf düzeylerine göre katılım oranları gösterilmiştir. Okul yönetimi, katılımın en düşük olduğu sınıf düzeyinde seçimin önemini anlatan bir etkinlik yapacaktır.\n\nEtkinlik hangi sınıf düzeyinde yapılmalıdır?",
    ["7. sınıflar", "5. sınıflar", "6. sınıflar", "8. sınıflar"], "A", "kolay", "Tip5c", "grafikli + karar", "grafik", g(7), "c",
    "Demokrasinin güçlenmesi için seçimlere katılım önemlidir.", "En düşük katılım %70 ile 7. sınıflardadır. Cevap A.",
    {"B": "5. sınıflarda katılım %80'dir.", "C": "6. sınıflarda katılım %90'dır.", "D": "8. sınıflarda katılım %100'dür."}, cizim=cz("sütun grafik", "Okul meclisi", "kod (svg)")))

S.append(Q("Atatürk, \"Cumhuriyet, yüksek ahlaki değer ve niteliklere dayanan bir idaredir. Cumhuriyet fazilettir.\" demiştir.\n\nBu sözden aşağıdakilerden hangisi çıkarılabilir?",
    ["Cumhuriyet yönetimi, ahlaki değerlere sahip vatandaşlar ve yöneticilerle güçlenir.", "Cumhuriyet yalnızca seçimlerin yapılmasından ibarettir.", "Cumhuriyette vatandaşların hiçbir sorumluluğu yoktur.", "Cumhuriyet, bir hükümdarın erdemine bağlı bir yönetimdir."], "A", "zor", "Tip3b", "bağlam + söz yorumu", "metin", None, "c",
    "Cumhuriyetin yaşaması, vatandaşların ve yöneticilerin erdemli davranmasına bağlıdır.", "\"Fazilet\" erdem demektir. Söz, cumhuriyetin ahlaklı ve erdemli insanlarla güçleneceğini anlatır. Cevap A.",
    {"B": "Sözde seçimden söz edilmez; cumhuriyet daha geniş bir anlayıştır.", "C": "Erdem, sorumluluk gerektirir.", "D": "Cumhuriyette hükümdar yoktur."}))

G[f"{T}_09"] = balonlar([("Arda", "Ben sınıf başkanı seçildim; artık sınıf kurallarına uymak zorunda değilim.", dict(kiz=False, giysi=PAL[2], sac=1))])
S.append(Q("Görselde sınıf başkanı seçilen Arda'nın düşüncesi verilmiştir.\n\nArda'nın düşüncesi Türkiye Cumhuriyeti'nin hangi niteliğiyle bağdaşmaz?",
    ["Hukuk devleti", "Sosyal devlet", "Laik devlet", "Üniter devlet"], "A", "kolay", "Tip3d", "görselli + bağdaşmazlık", "konuşma", g(9), "c",
    "Hukuk devletinde seçilenler de dâhil herkes kurallara uyar.", "Seçilmiş biri olarak kurallara uymamak, herkesin kurallara bağlı olduğu hukuk devleti anlayışıyla bağdaşmaz. Cevap A.",
    {"B": "Düşünce sosyal hizmetlerle ilgili değildir.", "C": "Düşünce inançla ilgili değildir.", "D": "Düşünce ülkenin bütünlüğüyle ilgili değildir."}, cizim=cz("konuşma balonu", "Arda'nın düşüncesi", "kod (svg)")))

G[f"{T}_10"] = kartlar([("İpucu 1", "Kimse inancından dolayı kınanamaz.", {}), ("İpucu 2", "Devlet işleri akıl ve bilime göre yürütülür.", {}), ("İpucu 3", "Kimse ibadete zorlanamaz.", {})], sutun=1, baslik="Hangi nitelik?")
S.append(Q("Kartlarda bir bilmece oyununda verilen üç ipucu yer almaktadır.\n\nİpuçlarının anlattığı nitelik aşağıdakilerden hangisidir?",
    ["Laik devlet", "Demokratik devlet", "Sosyal devlet", "Hukuk devleti"], "A", "kolay", "Tip2k", "görselli + ipucundan sonuç", "kart", g(10), "a",
    "Laiklik din ve vicdan özgürlüğünü ve devlet işlerinin akla ve bilime dayanmasını içerir.", "İnanç nedeniyle kınanmama, akıl ve bilim, ibadete zorlanmama laikliğin özellikleridir. Cevap A.",
    {"B": "Demokrasi seçim ve katılımla ilgilidir.", "C": "Sosyal devlet refah hizmetleriyle ilgilidir.", "D": "Hukuk devleti yargı ve kanunlarla ilgilidir."}, cizim=cz("kartlar", "İpuçları", "kod (svg)")))

S.append(Q("Bir öğrenci, \"Türkiye Cumhuriyeti'nin temel nitelikleri birbirinden bağımsızdır; biri olmasa da diğerleri tam olarak uygulanabilir.\" demiştir.\n\nBu görüşü çürütmek için en uygun kanıt aşağıdakilerden hangisidir?",
    ["Bağımsız mahkemeler olmadan seçimlerin adil yapılıp yapılmadığı denetlenemez.", "Sosyal devlet hastaneler ve okullar açarak vatandaşa hizmet eder.", "Laik devlette kimse ibadete zorlanamaz.", "Seçimler belirli aralıklarla tekrarlanır."], "A", "zor", "Tip3r", "bağlam + kanıt seçme", "metin", None, "c",
    "Nitelikler birbirini tamamlar; hukuk olmadan demokrasi, demokrasi olmadan hukuk eksik kalır.", "Seçimlerin adilliğinin mahkemelerce denetlenmesi, demokrasinin hukuk devletine bağlı olduğunu gösterir; nitelikler birbirinden bağımsız değildir. Cevap A.",
    {"B": "Yalnız bir niteliği anlatır; ilişkiyi göstermez.", "C": "Yalnız laikliği anlatır.", "D": "Yalnız demokrasiyi anlatır."}))

G[f"{T}_12"] = tablo_svg(["Ülke", "Seçim var mı?", "Mahkemeler bağımsız mı?", "Ücretsiz sağlık var mı?"], [["K", "Evet", "Evet", "Hayır"], ["L", "Hayır", "Hayır", "Evet"], ["M", "Evet", "Evet", "Evet"], ["N", "Evet", "Hayır", "Evet"]], genis=[100, 250, 330, 320], ust="Hayalî ülkeler")
S.append(Q("Tabloda hayalî dört ülkenin bazı özellikleri verilmiştir.\n\nTablodaki bilgilere göre demokratik, sosyal ve hukuk devleti niteliklerinin üçünü birlikte taşıyan ülke hangisidir?",
    ["M", "K", "L", "N"], "A", "orta", "Tip5f", "tablolu + karşılaştırma", "tablo", g(12), "b",
    "Seçim demokrasiyi, bağımsız mahkemeler hukuk devletini, ücretsiz sağlık sosyal devleti gösterir.", "Üç özelliğin hepsine \"Evet\" denen ülke M'dir. Cevap A.",
    {"B": "K'de ücretsiz sağlık yoktur.", "C": "L'de seçim ve bağımsız mahkeme yoktur.", "D": "N'de mahkemeler bağımsız değildir."}, cizim=cz("tablo", "Hayalî ülkeler", "kod (svg)")))

S.append(Q("Anayasa'nın 2. maddesinde Türkiye Cumhuriyeti'nin; toplumun huzuru, millî dayanışma ve adalet anlayışı içinde, insan haklarına saygılı, Atatürk milliyetçiliğine bağlı, demokratik, laik ve sosyal bir hukuk devleti olduğu belirtilmiştir.\n\nBu maddeye göre aşağıdakilerden hangisi Türkiye Cumhuriyeti'nin nitelikleri arasında sayılmamıştır?",
    ["Federal devlet", "İnsan haklarına saygılı", "Atatürk milliyetçiliğine bağlı", "Sosyal devlet"], "A", "kolay", "Tip3s", "metin + olumsuz okuma", "metin", None, "a",
    "Türkiye Cumhuriyeti üniter yapıdadır; ülkesi ve milletiyle bölünmez bir bütündür.", "Federal devlet maddede geçmez; Türkiye üniter bir devlettir. Diğerleri maddede sayılmıştır. Cevap A.",
    {"B": "Maddede yer alır.", "C": "Maddede yer alır.", "D": "Maddede yer alır."}, kok_tipi="olumsuz"))

G[f"{T}_14"] = akis([("1", "Bir vatandaşın evine izinsiz el konulur"), ("2", "Vatandaş avukatıyla mahkemeye başvurur"), ("3", "Mahkeme taraflarını dinler"), ("4", "?")], yon='yatay')
S.append(Q("Akışta, hayalî bir olayda bir vatandaşın hakkını arama süreci gösterilmiştir. Dördüncü kutu boş bırakılmıştır.\n\nHukuk devletinde bu süreç nasıl sonuçlanmalıdır?",
    ["Mahkeme kanunlara göre bağımsız karar verir; haksızlık varsa ev sahibine geri verilir.", "Mahkeme, kanunlara bakmadan el koyan kişinin makamına ve gücüne göre kararını onun lehine verir.", "Vatandaş, karar verilmeden evini zorla geri almak zorunda kalır.", "Dava, mahkeme yerine mahalle sakinlerinin kendi aralarında yaptığı bir oylamayla sonuçlandırılır."], "A", "orta", "Tip3j", "görselli + uzun şıklı süreç", "şema", g(14), "c",
    "Hukuk devletinde mülkiyet hakkı güvencededir; mahkemeler bağımsız ve tarafsızdır.", "Bağımsız mahkeme kanuna göre karar verir ve haksızlığı giderir. Cevap A.",
    {"B": "Mahkemeler tarafsızdır; makama göre karar vermez.", "C": "Hukuk devletinde kimse hakkını zorla almaz.", "D": "Dava oylamayla değil, yargı kararıyla sonuçlanır."}, cizim=cz("akış", "Hak arama", "kod (svg)")))

anahtar_s(S, 3776, {5: "D"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
