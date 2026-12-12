from s5_2_3_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V02", bant={0: "Öğretmen", 1: "Ali", 2: "Zeynep", 3: "Defne", 4: "Can"})
S.append(Q("Görselde bir tatbikat sırasında öğretmenin öğrencileri yeşil tabelalı alana yönlendirdiği an verilmiştir.\n\nÖğrencilerin gittiği bu alanın afet sonrasındaki görevi aşağıdakilerden hangisidir?",
           ["Afetten zarar gören binaların onarılması", "Yardım malzemelerinin depolanması", "İnsanların güvenle toplanıp yardım beklemesi", "Okul eşyalarının korunması"], "C", "kolay", "Tip4a", "görselli", "resim", f"gorseller/{T}_01.svg", "b",
           "Toplanma alanları afet sonrasında insanların güvenle bir araya geldiği açık alanlardır.", "Yeşil tabela toplanma alanını gösterir. Burada insanlar güvenle toplanır, yoklama alınır ve yardım beklenir. Cevap C.",
           {"A": "Onarım toplanma alanında yapılmaz.", "B": "Toplanma alanı depo değildir.", "D": "Toplanma alanı eşyalar için değil, insanlar içindir."}, cizim=cz("sahne", "Toplanma alanına tahliye (V02)")))

G[f"{T}_02"] = vv("V04", bant={0: "DEPREME HAZIRLIK", 1: ["Çantanı hazırla:", "su, fener, düdük,", "ilk yardım malzemesi"], 2: ["Deprem anında", "asansörle hızla", "aşağı in."], 3: ["Yangın söndürücü", "koridorun sonunda", "duvardadır."]}, zemin={1, 2, 3})
S.append(Q("Görselde öğrencilerin hazırladığı bir deprem farkındalık afişi verilmiştir. Öğretmen, afişteki bilgilerden birinin hatalı olduğunu söylemiştir.\n\nAfişteki hatalı bilgi aşağıdakilerden hangisiyle düzeltilmelidir?",
           ["Çantaya yalnızca yiyecek konulur.", "Deprem anında asansör kullanılmaz.", "Yangın söndürücü sınıf dolabında saklanır.", "Deprem çantası her yıl yenisiyle değiştirilir."], "B", "orta", "Tip3d", "görselli + düzeltme", "belge", f"gorseller/{T}_02.svg", "b",
           "Deprem anında asansör kullanılmaz; elektrik kesilebilir ve asansörde mahsur kalınabilir.", "Afişin ikinci bölümünde asansörle inilmesi önerilmiştir. Bu yanlıştır; deprem anında asansör kullanılmamalıdır. Cevap B.",
           {"A": "Çantaya su, fener, düdük gibi malzemeler de konur.", "C": "Söndürücü herkesin görebileceği yerde olmalıdır.", "D": "Bu, afişteki hatayı düzeltmez."}, cizim=cz("afiş", "Deprem hazırlık afişi (V04)")))

G[f"{T}_03"] = v06()
S.append(Q("Bir sınıfta öğrencilerin ailelerine, depreme hazırlık etkinliğinden önce ve sonra anket uygulanmıştır. Grafikte; deprem çantası olan, toplanma alanının yerini bilen ve dolaplarını duvara sabitleyen aile sayıları soldan sağa doğru verilmiştir.\n\nGrafiğe göre,\nI. Etkinlikten sonra üç konuda da aile sayısı artmıştır.\nII. En fazla artış, toplanma alanının yerini bilen aile sayısında olmuştur.\nIII. Etkinlikten sonra dolabını sabitleyen aile sayısı, deprem çantası olan aile sayısından fazladır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_03.svg", "c",
           "Etkinliğin etkisi, öncesi ve sonrası karşılaştırılarak değerlendirilir.", "Artışlar: çanta 4→11 (7), toplanma alanı 6→14 (8), dolap 2→9 (7). Üçü de artmıştır (I) ve en fazla artış toplanma alanındadır (II). Etkinlikten sonra dolap 9, çanta 11'dir; III yanlıştır. Cevap A.",
           {"B": "III yanlıştır.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("gruplu sütun grafik", "Etkinlik öncesi/sonrası (V06)")))

G[f"{T}_04"] = vv("V08", bant={0: "1. durum", 1: "2. durum"}, bant_kalin=True)
S.append(Q("Görselde bir evdeki kitaplığın iki farklı durumu verilmiştir. 2. durumda kitaplığın üst köşeleri duvara bağlanmıştır.\n\n2. durumdaki değişikliğin amacı aşağıdakilerden hangisidir?",
           ["Kitaplığın daha çok kitap almasını sağlamak", "Odanın daha geniş görünmesini sağlamak", "Kitapların tozlanmasını önlemek", "Deprem sırasında kitaplığın devrilmesini önlemek"], "D", "kolay", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_04.svg", "a",
           "Dolap ve kitaplık gibi eşyaların duvara sabitlenmesi depremde yaralanmaları azaltır.", "Kitaplık köşebentlerle duvara bağlanmıştır. Böylece deprem sırasında devrilip birine zarar vermesi önlenir. Cevap D.",
           {"A": "Kitaplığın kapasitesi değişmemiştir.", "B": "Odanın görünümüyle ilgili değildir.", "C": "Köşebent tozlanmayı önlemez."}, cizim=cz("önce/sonra", "Sabitlenmiş kitaplık (V08)")))

G[f"{T}_05"] = vv("V16", bant={0: "Anne", 1: "Ali", 2: ["Çantamızı birlikte", "hazırlayalım. Her nesnenin", "bir görevi var."]})
S.append(Q("Görselde Ali ve annesinin evde deprem çantası hazırladığı an verilmiştir.\n\nYerdeki nesnelerden hangisi, enkaz altında kalan birinin sesle yerini bildirmesine yardımcı olur?",
           ["Düdük", "Radyo", "Su şişesi", "İlk yardım çantası"], "A", "kolay", "Tip4b", "görselli + bağlam", "resim", f"gorseller/{T}_05.svg", "a",
           "Deprem çantasındaki her malzemenin bir görevi vardır.", "Düdük az güçle yüksek ses çıkarır; enkaz altındaki kişi yerini kurtarma ekiplerine duyurabilir. Cevap A.",
           {"B": "Radyo haberleri dinlemeye yarar.", "C": "Su, içmek için gereklidir.", "D": "İlk yardım çantası yaraların tedavisi içindir."}, cizim=cz("sahne", "Evde çanta hazırlığı (V16)")))

G[f"{T}_06"] = vv("V22", bant={0: "Can", 1: "Anne", 2: "Baba", 3: "Dede"})
S.append(Q("Görselde Can'ın okuldaki veli toplantısında, evlerde depreme karşı alınabilecek önlemler hakkında sunum yaptığı an verilmiştir.\n\nCan'ın bu etkinliğinin hedef kitlesi aşağıdakilerden hangisidir?",
           ["Okulun öğretmenleri", "Can'ın sınıf arkadaşları", "Öğrencilerin aileleri", "Belediye çalışanları"], "C", "kolay", "Tip4d", "görselli + bağlam", "resim", f"gorseller/{T}_06.svg", "a",
           "Bir farkındalık etkinliği planlanırken önce kimlere yönelik olacağı belirlenir.", "Sunum veli toplantısında yapılmış ve dinleyenler anne, baba ve dededir. Hedef kitle öğrencilerin aileleridir. Cevap C.",
           {"A": "Dinleyiciler öğretmen değildir.", "B": "Dinleyiciler öğrenci değildir.", "D": "Belediye çalışanları görselde yoktur."}, cizim=cz("sahne", "Veli toplantısında sunum (V22)")))

G[f"{T}_07"] = vv("V13", isaret=N4)
S.append(Q("Görselde bir depremle ilgili dört durum numaralandırılmıştır. Durumlar; depremden önce, deprem anında ve depremden sonra yapılması gerekenleri göstermektedir.\n\nBu durumların oluş sırası aşağıdakilerin hangisinde doğru verilmiştir?",
           ["2 - 4 - 1 - 3", "3 - 2 - 4 - 1", "3 - 4 - 2 - 1", "1 - 2 - 4 - 3"], "B", "orta", "Tip3i", "görselli + sıralama", "resim", f"gorseller/{T}_07.svg", "b",
           "Depreme hazırlık önceden yapılır; deprem anında korunulur, sonra bina boşaltılır ve toplanma alanına gidilir.", "Önce evde çanta hazırlanır (3), deprem anında sıra yanında korunulur (2), sarsıntı bitince sınıftan çıkılır (4) ve toplanma alanına gidilir (1). Cevap B.",
           {"A": "Çanta hazırlığı depremden önce yapılır.", "C": "Önce korunulur, sonra çıkılır.", "D": "Toplanma alanına en son gidilir."}, cizim=cz("4 panel", "Deprem öncesi-anı-sonrası (V13)")))

G[f"{T}_08"] = tablo_svg(["Anket sorusu", "Evet", "Kısmen", "Hayır"], [["Etkinlik ilgimi çekti.", "18", "5", "2"], ["Afişleri kolayca anladım.", "9", "7", "9"], ["Sunumun süresi uygundu.", "20", "3", "2"], ["Toplanma alanının yerini öğrendim.", "21", "3", "1"]], genis=[460, 180, 180, 180], ust="Etkinlik değerlendirme anketi (25 kişi)")
S.append(Q("Tabloda, bir sınıfın yaptığı afet farkındalık etkinliğine katılan 25 kişiye uygulanan değerlendirme anketinin sonuçları verilmiştir.\n\nTabloya göre sınıfın bir sonraki etkinlikte en çok geliştirmesi gereken yön aşağıdakilerden hangisidir?",
           ["Etkinliği daha ilgi çekici hâle getirmek", "Sunumun süresini kısaltmak", "Toplanma alanını daha iyi tanıtmak", "Afişleri daha anlaşılır hazırlamak"], "D", "orta", "Tip5b", "tablolu + değerlendirme", "tablo", f"gorseller/{T}_08.svg", "c",
           "Değerlendirme sonuçları, etkinliğin eksik yönlerini bulmak için kullanılır.", "Afişleri kolayca anlayanlar yalnızca 9 kişidir; 9 kişi anlamadığını söylemiştir. Diğer sorularda 'Evet' diyenler çok fazladır. Cevap D.",
           {"A": "18 kişi ilgi çektiğini söylemiştir.", "B": "20 kişi süreyi uygun bulmuştur.", "C": "21 kişi yerini öğrenmiştir."}, cizim=cz("tablo", "Değerlendirme anketi", "kod (svg)")))

G[f"{T}_09"] = daire_grafik("Velilerin en az bildiği konu", ["Toplanma alanı: %50", "Deprem çantası: %30", "Eşya sabitleme: %20"], [50, 30, 20])
S.append(Q("Bir sınıf, velilere yönelik bir farkındalık etkinliği planlamadan önce kısa bir anket yapmıştır. Grafikte velilerin en az bildiklerini söyledikleri konular verilmiştir.\n\nGrafiğe göre etkinlikte öncelikle hangi konuya ağırlık verilmesi en uygun olur?",
           ["Deprem çantasında bulunması gerekenler", "Toplanma alanının yeri ve önemi", "Eşyaların duvara nasıl sabitleneceği", "Depremin nasıl oluştuğu"], "B", "orta", "Tip5c", "grafikli + karar", "grafik", f"gorseller/{T}_09.svg", "a",
           "Etkinlik planlanırken hedef kitlenin ihtiyaçları göz önünde bulundurulur.", "Velilerin yarısı (%50) toplanma alanının yerini bilmediğini söylemiştir. Bu, en büyük eksiktir. Cevap B.",
           {"A": "Bu konuyu bilmeyenler %30'dur.", "C": "Bu konuyu bilmeyenler %20'dir.", "D": "Grafikte bu konu yoktur."}, cizim=cz("daire grafik", "Velilerin eksikleri", "kod (svg)")))

S.append(Q("Bir sınıfta, sel farkındalık etkinliği için öğrencilere şu görevler verilmiştir:\n\nZeynep: Sel tehlikesini anlatan afiş tasarlayacak.\nAli: Etkinlikten sonra katılanlara dağıtılacak anket formunu hazırlayacak.\nDefne: Etkinliğin hangi gün yapılacağını okul idaresiyle konuşacak.\n\nBu görevler etkinlik aşamalarına göre sınıflandırıldığında hangi eşleştirme doğru olur?",
           [["Defne", "Zeynep", "Ali"], ["Ali", "Defne", "Zeynep"], ["Defne", "Ali", "Zeynep"], ["Zeynep", "Defne", "Ali"]], "A", "zor", "Tip3g", "sınıflandırma + sütunlu", "metin", None, "a",
           "Plan aşamasında zaman ve yer belirlenir, uygulamada araçlar hazırlanıp kullanılır, değerlendirmede sonuçlar ölçülür.", "Günü belirlemek plandır (Defne). Afiş hazırlamak uygulamaya yöneliktir (Zeynep). Anket hazırlamak değerlendirmeye yöneliktir (Ali). Cevap A.",
           {"B": "Anket değerlendirmeye yöneliktir.", "C": "Afiş uygulamaya, anket değerlendirmeye yöneliktir.", "D": "Gün belirlemek plandır."}, sutun=["Plan", "Uygulama", "Değerlendirme"]))

S.append(Q("Yusuf'un sınıfı, okulda orman yangınlarına karşı farkındalık etkinliği planlamış ve planını uygulamaya başlamıştır.\n\nAşağıdakilerden hangisi bu etkinliğin uygulanması aşamasında yapılan bir çalışmadır?",
           ["Okul salonunda orman yangınlarını önlemenin yollarını anlatan sunum yapmak", "Etkinlikte hangi konuların anlatılacağını sınıfça tartışıp bir listeye yazmak", "Etkinlikten sonra katılanların görüşlerini toplayıp eksik yönleri belirlemek", "Etkinlikte kullanılacak malzemelerin listesini öğretmenle birlikte hazırlamak"], "A", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "b",
           "Uygulama aşamasında plan hayata geçirilir.", "Sunum yapmak, planlanan etkinliğin hayata geçirilmesidir. Konuları ve malzemeleri belirlemek plan; görüş toplamak değerlendirmedir. Cevap A.",
           {"B": "Konu belirlemek plan aşamasıdır.", "C": "Görüş toplamak değerlendirme aşamasıdır.", "D": "Malzeme listesi plan aşamasıdır."}))

S.append(Q("Dere kenarında kurulu bir mahallede, sel tehlikesine karşı halkı bilgilendirmek için broşür hazırlanmaktadır.\n\nAşağıdakilerden hangisi bu broşürde yer alacak doğru bir bilgi OLAMAZ?",
           ["Dere yataklarına ev yapılmamalıdır.", "Sel uyarısı yapıldığında yüksek yerlere çıkılmalıdır.", "Sel sırasında akan suyun içinde yürünmemelidir.", "Sel anında suyun yükselişi dere kenarından izlenmelidir."], "D", "kolay", "Tip3a", "olumsuz + bağlam", "metin", None, "b",
           "Sel anında dere kenarından uzak durulur ve yüksek, güvenli yerlere çıkılır.", "Sel sırasında dere kenarında durmak çok tehlikelidir; su aniden yükselebilir. Diğerleri doğru önlemlerdir. Cevap D.",
           {"A": "Bu doğru bir önlemdir.", "B": "Bu doğru bir davranıştır.", "C": "Bu doğru bir uyarıdır."}, kok_tipi="olumsuz"))

S.append(Q("Bir sınıf, deprem farkındalık etkinliğinde okul salonunda bilgisayar ve projeksiyonla sunum yapmayı planlamıştır. Etkinlik günü projeksiyon cihazı çalışmamıştır.\n\nSınıfın etkinliği sürdürebilmek için yapabileceği en uygun davranış aşağıdakilerden hangisidir?",
           ["Etkinliği iptal edip bir daha yapmamak", "Hazırladıkları afiş ve broşürlerle anlatıma devam etmek", "Dinleyicilere evlerine dönmelerini söylemek", "Sunumu yalnızca öğretmenin izlemesini sağlamak"], "B", "kolay", "Tip3f", "problem + bağlam", "metin", None, "b",
           "Uygulama sırasında karşılaşılan sorunlara çözüm üretilir.", "Projeksiyon çalışmasa da afiş ve broşürlerle bilgilendirme yapılabilir; böylece etkinlik amacına ulaşır. Cevap B.",
           {"A": "Bir sorun yüzünden etkinlikten vazgeçmek doğru değildir.", "C": "Dinleyicileri göndermek etkinliği sonlandırır.", "D": "Hedef kitle dinleyicilerdir."}))

G[f"{T}_14"] = balonlar([("Elif", "Etkinliğe katılanların çoğu toplanma alanının yerini öğrendi. Amacımıza ulaştık.", dict(kiz=True)), ("Can", "Etkinlikte ben afiş hazırladım, çok eğlendim.", dict(kiz=False)), ("Defne", "Salon çok kalabalıktı, arkada oturanlar sunumu göremedi.", dict(kiz=True))])
S.append(Q("Görselde, bir farkındalık etkinliğinden sonra üç öğrencinin söyledikleri verilmiştir.\n\nBu öğrencilerden hangileri etkinliği değerlendirirken etkinliğin olumsuz bir yönünü belirtmiştir?",
           ["Yalnız Elif", "Yalnız Can", "Yalnız Defne", "Elif ve Defne"], "C", "orta", "Tip3e", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_14.svg", "c",
           "Değerlendirmede etkinliğin hem başarılı hem eksik yönleri belirlenir.", "Defne, arkada oturanların sunumu göremediğini söyleyerek bir eksikliği belirtmiştir. Elif başarılı bir yönü, Can kendi duygusunu anlatmıştır. Cevap C.",
           {"A": "Elif olumlu bir yönü belirtmiştir.", "B": "Can yalnızca duygusunu anlatmıştır.", "D": "Elif'in söylediği olumludur."}, cizim=cz("konuşma balonları", "3 öğrenci", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
