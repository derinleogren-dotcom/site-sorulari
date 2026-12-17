from s7_4_1_ortak import *
G = {}; S = []; T = "T01"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = v01()
S.append(Q("Görselde bir okulda kurulan seçim sandığı ve oy kullanmak için sıraya girmiş seçmenler gösterilmiştir. Seçmenler oylarını kabinde kimseye göstermeden kullanmaktadır.\n\nGörseldeki uygulama, Türkiye Cumhuriyeti'nin aşağıdaki niteliklerinden hangisiyle doğrudan ilgilidir?",
    ["Demokratik devlet", "Laik devlet", "Sosyal devlet", "Hukuk devleti"], "A", "kolay", "Tip2a", "görselli + nitelik belirleme", "resim", g(1), "a",
    "Demokratik devlette yöneticiler, vatandaşların serbest, eşit ve gizli oyuyla seçilir.", "Sandık, kabin ve gizli oy; vatandaşların yöneticilerini seçimle belirlediğini gösterir. Bu, demokratik devlet niteliğidir. Cevap A.",
    {"B": "Laiklik din ve devlet işlerinin ayrılmasıdır.", "C": "Sosyal devlet vatandaşın refahını gözetir.", "D": "Hukuk devleti, herkesin hukuka bağlı olmasıdır."}, cizim=cz("sahne", "Sandık başı (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Kartlarda numaralarla bazı simgeler gösterilmiştir: 1 Anayasa kitabı, 2 terazi, 3 adliye binası.\n\nBu simgelerin üçünün birlikte temsil ettiği nitelik aşağıdakilerden hangisidir?",
    ["Hukuk devleti", "Sosyal devlet", "Laik devlet", "Demokratik devlet"], "A", "orta", "Tip2b", "görselli + ortak özellik", "kart", g(2), "b",
    "Hukuk devletinde devletin bütün işlemleri anayasaya ve kanunlara uygun olmak zorundadır; bağımsız mahkemeler bunu denetler.", "Anayasa (hukuk kuralları), terazi (adalet) ve adliye (bağımsız yargı) birlikte hukuk devletini temsil eder. Cevap A.",
    {"B": "Sosyal devletin simgeleri hastane, okul, yardım gibi hizmetlerdir.", "C": "Laikliğin simgesi farklı ibadethanelerdir.", "D": "Demokrasinin simgesi seçim sandığıdır."}, cizim=cz("kartlar", "Hukuk simgeleri (V03)")))

S.append(Q("Türkiye Cumhuriyeti'nin yönetimiyle ilgili şu bilgiler verilmiştir:\n\nI. Egemenlik kayıtsız şartsız milletindir.\nII. Devlet, bütün inançlara eşit mesafede durur.\nIII. Millet, yöneticilerini düzenli aralıklarla yapılan seçimlerle belirler.\n\nBu bilgilerden hangileri demokratik devlet niteliğiyle doğrudan ilgilidir?",
    ["Yalnız I", "I ve II", "I ve III", "I, II ve III"], "C", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "b",
    "Demokraside yönetme yetkisi millete aittir ve millet bu yetkiyi seçimle kullanır.", "I (millî egemenlik) ve III (seçim) demokrasiyle ilgilidir. II, laiklik niteliğidir. Cevap C.",
    {"A": "III de demokrasiyle ilgilidir.", "B": "II laiklikle ilgilidir.", "D": "II laiklikle ilgilidir."}))

G[f"{T}_04"] = v04()
S.append(Q("Görselde aynı caddede yan yana bulunan cami, kilise ve havra gösterilmiştir. Bu şehirde yaşayan insanlar ibadetlerini diledikleri yerde özgürce yapabilmektedir.\n\nGörseldeki durum, Türkiye Cumhuriyeti'nin aşağıdaki niteliklerinden hangisinin sonucudur?",
    ["Laik devlet", "Sosyal devlet", "Hukuk devleti", "Cumhuriyet"], "A", "orta", "Tip2c", "görselli + sonuç", "resim", g(4), "c",
    "Laik devlette din ve vicdan özgürlüğü güvence altındadır; devlet hiçbir inancı ayırmaz.", "Farklı inançtan insanların ibadetlerini özgürce yapabilmesi, laiklik sayesinde din ve vicdan özgürlüğünün korunmasıdır. Cevap A.",
    {"B": "Sosyal devlet refah hizmetleriyle ilgilidir.", "C": "Hukuk devleti yargı ve kanunlarla ilgilidir.", "D": "Cumhuriyet yönetim biçimidir; ibadet özgürlüğünü doğrudan açıklamaz."}, cizim=cz("sahne", "İbadethaneler (V04)")))

G[f"{T}_05"] = v05()
S.append(Q("Görselde belediye görevlisinin yaşlı bir kadına gıda kolisi verdiği, yolda ambulansın ve okul servisinin bulunduğu bir sokak gösterilmiştir.\n\nGörseldeki hizmetler sunulmasaydı aşağıdakilerden hangisinin ortaya çıkması beklenirdi?",
    ["İhtiyaç sahiplerinin beslenme, sağlık ve eğitim sorunlarının artması", "Seçimlerde oy kullanan vatandaş sayısının artması", "Mahkemelerin daha bağımsız karar vermesi", "Farklı inançtaki insanların ibadet yerlerinin çoğalması"], "A", "orta", "Tip3c", "bağlam + görselli varsayım", "resim", g(5), "c",
    "Sosyal devlet, vatandaşlarının refahını ve insanca yaşamasını gözetir.", "Gıda yardımı, ambulans ve okul servisi sosyal devlet hizmetleridir. Bunlar olmasaydı yoksulluk, sağlık ve eğitim sorunları artardı. Cevap A.",
    {"B": "Seçime katılım bu hizmetlerle ilgili değildir.", "C": "Yargı bağımsızlığı bu hizmetlerle ilgili değildir.", "D": "İbadet yerleri bu hizmetlerle ilgili değildir."}, cizim=cz("sahne", "Sosyal hizmetler (V05)")))

G[f"{T}_06"] = sutun_grafik("7-A sınıfı anketi: En çok önemsediğim nitelik", ["Demokratik", "Laik", "Sosyal", "Hukuk"], [11, 6, 8, 7], eksen="Öğrenci sayısı", ymax=12, adim=2, deger_yaz=True)
S.append(Q("Grafikte 7-A sınıfındaki öğrencilerin Türkiye Cumhuriyeti'nin niteliklerinden en çok önemsedikleri nitelik gösterilmiştir. Her öğrenci yalnız bir nitelik seçmiştir.\n\nLaik ve hukuk devleti niteliklerini seçen öğrencilerin toplamı, demokratik devlet niteliğini seçenlerden kaç fazladır?",
    ["2", "5", "13", "32"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", g(6), "a",
    "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Laik + hukuk = 6 + 7 = 13. Demokratik = 11. 13 − 11 = 2. Cevap A.",
    {"B": "Laik ile demokratik arasındaki farktır.", "C": "Yalnızca toplamdır.", "D": "Sınıfın tamamıdır."}, cizim=cz("sütun grafik", "Sınıf anketi", "kod (svg)")))

G[f"{T}_07"] = balonlar([("Ece", "Hukuk devletinde yalnızca vatandaşlar kanunlara uyar; devleti yönetenler kanunlarla bağlı değildir.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Ece'nin hukuk devletiyle ilgili düşüncesi verilmiştir. Ece'nin düşüncesi yanlıştır.\n\nEce'nin düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
    ["Hukuk devletinde devleti yönetenler de dâhil herkes anayasaya ve kanunlara uymak zorundadır.", "Hukuk devletinde kanunları yalnızca mahkemeler yapar ve uygular.", "Hukuk devletinde vatandaşlar da kanunlara uymak zorunda değildir.", "Hukuk devletinde kanunlar her yıl yeniden yazılır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", g(7), "a",
    "Hukuk devletinde yöneticiler ve vatandaşlar hukuk kuralları önünde eşittir.", "Hukukun üstünlüğü ilkesine göre yöneticiler de kanunlarla bağlıdır; devletin işlemleri yargı denetimine açıktır. Cevap A.",
    {"B": "Kanunları TBMM yapar; mahkemeler uygular.", "C": "Vatandaşlar da kanunlara uymak zorundadır.", "D": "Kanunların her yıl yeniden yazılması gerekmez."}, cizim=cz("konuşma balonu", "Ece'nin düşüncesi", "kod (svg)")))

S.append(Q("Din işleri ile devlet işlerinin birbirinden ayrılmasına, devletin bütün inançlara eşit uzaklıkta durarak herkesin din ve vicdan özgürlüğünü güvence altına almasına ne ad verilir?",
    ["Laiklik", "Demokrasi", "Cumhuriyet", "Sosyal devlet"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
    "Laiklik, Türkiye Cumhuriyeti'nin temel niteliklerinden biridir.", "Din ve devlet işlerinin ayrılması ve din ve vicdan özgürlüğünün güvencesi laikliktir. Cevap A.",
    {"B": "Demokrasi halkın yönetime katılmasıdır.", "C": "Cumhuriyet, milletin kendi yöneticilerini seçtiği yönetim biçimidir.", "D": "Sosyal devlet refahı gözetir."}))

G[f"{T}_09"] = v08()
S.append(Q("Zaman şeridinde soldan sağa şu gelişmeler simgelerle gösterilmiştir:\n1 TBMM'nin açılması (1920)\n2 Cumhuriyet'in ilanı (1923)\n3 1924 Anayasası'nın (Teşkilât-ı Esasiye Kanunu) kabulü\n4 Kadınlara milletvekili seçme ve seçilme hakkının verilmesi (1934)\n5 Laiklik ilkesinin anayasaya girmesi (1937)\n\nHangi numaralı gelişme, kadınların ülke yönetimine katılmasını sağlayarak demokrasinin güçlenmesine katkıda bulunmuştur?",
    ["4", "1", "2", "5"], "A", "kolay", "Tip2d", "görselli + zaman şeridi", "zaman şeridi", g(9), "a",
    "Seçme ve seçilme hakkının bütün vatandaşlara tanınması demokrasiyi güçlendirir.", "1934'te kadınlara milletvekili seçme ve seçilme hakkı verilmesiyle kadınlar ülke yönetimine katılmıştır. Cevap A.",
    {"B": "TBMM'nin açılması millî egemenliğin başlangıcıdır; kadın hakkı içermez.", "C": "Cumhuriyet'in ilanı yönetim biçimini belirlemiştir.", "D": "1937 laiklikle ilgilidir."}, cizim=cz("zaman şeridi", "Gelişmeler (V08)")))

G[f"{T}_10"] = tablo_svg(["", "Nitelik", "Örnek uygulama"], [["1", "Demokratik devlet", "Vatandaşlar yöneticilerini seçimle belirler."], ["2", "Laik devlet", "Devlet bütün inançlara eşit uzaklıkta durur."], ["3", "Sosyal devlet", "Mahkemeler kararlarını bağımsız olarak verir."], ["4", "Hukuk devleti", "Devletin işlemleri yargı denetimine açıktır."]], genis=[50, 280, 570], ust="Arda'nın tablosu")
S.append(Q("Arda, Türkiye Cumhuriyeti'nin niteliklerini ve bunlara ait birer örnek uygulamayı tabloya yazmıştır. Öğretmeni bir satırda örneğin niteliğe uymadığını söylemiştir.\n\nTablodaki hangi numaralı satırda yanlışlık vardır?",
    ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", g(10), "b",
    "Her nitelik kendine özgü uygulamalarla tanınır.", "Mahkemelerin bağımsızlığı hukuk devletiyle ilgilidir; sosyal devletin örneği sağlık, eğitim, sosyal yardım gibi hizmetlerdir. Cevap A.",
    {"B": "Seçim demokrasinin örneğidir.", "C": "İnançlara eşit uzaklık laikliğin örneğidir.", "D": "Yargı denetimi hukuk devletinin örneğidir."}, cizim=cz("tablo", "Arda'nın tablosu", "kod (svg)")))

S.append(Q("Anayasa'nın 2. maddesinde Türkiye Cumhuriyeti \"demokratik, laik ve sosyal bir hukuk devleti\" olarak tanımlanmıştır. Anayasa'nın 4. maddesine göre ise devletin niteliklerini belirten ilk üç maddenin değiştirilmesi teklif dahi edilemez.\n\nBu bilgilerden yapılabilecek en uygun yorum aşağıdakilerden hangisidir?",
    ["Devletin temel nitelikleri çok önemli görüldüğü için anayasada değiştirilemez biçimde güvence altına alınmıştır.", "Anayasanın hiçbir maddesi değiştirilemez; bu nedenle kabul edildiği günden bu yana anayasada hiçbir zaman, hiçbir değişiklik yapılmamıştır.", "Devletin nitelikleri, her genel seçimden sonra göreve başlayan yeni meclis tarafından baştan yeniden belirlenir.", "Devletin temel nitelikleri, yalnızca yüksek mahkemelerin vereceği bir kararla değiştirilebilen geçici kurallar olarak görülmüştür."], "A", "zor", "Tip3f", "uzun şıklı + yorum", "metin", None, "c",
    "Anayasanın değiştirilemez maddeleri devletin temel yapısını korur.", "Değiştirilmesinin teklif dahi edilememesi, temel niteliklerin güvence altına alındığını gösterir. Cevap A.",
    {"B": "Yalnızca ilk üç madde değiştirilemez; diğer maddeler değiştirilebilir.", "C": "Değiştirilemez nitelikler seçimle yeniden belirlenmez.", "D": "Bu maddeler mahkeme kararıyla da değiştirilemez."}))

G[f"{T}_12"] = v10()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 seçim sandığı, 2 terazi, 3 hastane, 4 cami-kilise-havra, 5 ambulans, 6 gazete, 7 okul, 8 gıda kolisi. Öğrenciler bu kartları niteliklere göre kutulara yerleştirecektir.\n\n\"Sosyal devlet\" kutusuna yerleştirilmesi gereken kartlar hangileridir?",
    ["3, 5, 7 ve 8", "1, 2 ve 6", "2, 4 ve 6", "1, 3, 4 ve 5"], "A", "zor", "Tip2e", "görselli + sınıflama", "kart", g(12), "b",
    "Sosyal devlet; sağlık, eğitim ve sosyal yardım gibi hizmetlerle vatandaşın refahını sağlar.", "Hastane ve ambulans (sağlık), okul (eğitim) ve gıda kolisi (sosyal yardım) sosyal devlet hizmetleridir. Cevap A.",
    {"B": "Sandık ve gazete demokrasiyle, terazi hukuk devletiyle ilgilidir.", "C": "Terazi hukuk, ibadethaneler laiklik, gazete demokrasiyle ilgilidir.", "D": "Sandık demokrasi, ibadethaneler laiklikle ilgilidir."}, cizim=cz("kartlar", "Sınıflama kartları (V10)")))

S.append(Q("Aşağıdakilerden hangisi demokratik devlet niteliğinin göstergelerinden biri değildir?",
    ["Ülkeyi yönetenlerin babadan oğula geçen bir soyla belirlenmesi", "Seçimlerin gizli oy, açık sayım ilkesiyle yapılması", "Farklı görüşteki siyasi partilerin kurulabilmesi", "Basının haber yapma özgürlüğüne sahip olması"], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
    "Demokraside yöneticiler seçimle belirlenir; yönetim bir aileye ait değildir.", "Yönetimin soya bağlı olarak babadan oğula geçmesi saltanatın özelliğidir, demokrasiyle bağdaşmaz. Cevap A.",
    {"B": "Gizli oy açık sayım demokratik seçimin ilkesidir.", "C": "Çok partili hayat demokrasinin göstergesidir.", "D": "Basın özgürlüğü demokrasinin göstergesidir."}, kok_tipi="olumsuz"))

G[f"{T}_14"] = v02()
S.append(Q("Görselin sol bölümünde bir hükümdar çadırı, sağ bölümünde ise üzerinde Türk bayrağı dalgalanan meclis binası ve seçim sandığı gösterilmiştir.\n\nGörseldeki değişim aşağıdakilerden hangisini anlatmaktadır?",
    ["Yönetme yetkisinin bir hanedandan alınarak millete geçmesini", "Ülkenin başkentinin başka bir şehre taşınmasını", "Din ve devlet işlerinin birleştirilmesini", "Seçimlerin kaldırılarak yönetimin tek kişiye bırakılmasını"], "A", "orta", "Tip3e", "görselli + değişim", "önce/sonra", g(14), "c",
    "Cumhuriyetle egemenlik bir kişiden ya da hanedandan millete geçmiştir.", "Hükümdar çadırından meclis ve sandığa geçiş, yönetme yetkisinin millete geçtiğini, yani cumhuriyet ve millî egemenliği anlatır. Cevap A.",
    {"B": "Görselde başkentle ilgili bir ipucu yoktur.", "C": "Cumhuriyetle din ve devlet işleri ayrılmıştır.", "D": "Sandık, seçimlerin yapıldığını gösterir."}, cizim=cz("önce/sonra", "Saltanattan cumhuriyete (V02)")))

anahtar_s(S, 3771, {2: "C"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
