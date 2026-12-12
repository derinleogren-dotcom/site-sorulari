from s6_3_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V12", isaret={0: "K", 1: "L", 2: "M", 3: "N", 4: "P", 5: "R"}, bant={0: ""})
S.append(Q("Haritada kırmızı kesik çizgi, kâğıt üretiminin İslam dünyasından Avrupa'ya uzanan yolunu; mavi ok ise Sicilya'dan İtalya'ya bilgi aktarımını göstermektedir. Bazı şehirler harflerle işaretlenmiştir.\n\nKâğıdın Avrupa'nın içlerine ulaşmadan önce geçtiği, Endülüs'teki ilim merkezi hangi harfle gösterilmiştir?",
           ["N", "M", "P", "R"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Kâğıt, Endülüs üzerinden Avrupa'ya geçmiştir.", "Kesik çizgi Kuzey Afrika'dan İspanya'ya geçer; N, Endülüs'teki Kurtuba'dır. Yol buradan Avrupa'ya (P) uzanır. Cevap A.",
           {"B": "M Mısır'daki Kahire'dir; Afrika'dadır.", "C": "P Avrupa'daki Paris'tir; kâğıt buraya Endülüs'ten sonra ulaşmıştır.", "D": "R Sicilya'daki Palermo'dur; mavi okla gösterilen başka bir aktarım yoludur."}, cizim=cz("harita", "Kâğıdın yolu (V12)")))

G[f"{T}_02"] = vv("V02", isaret=N(4))
S.append(Q("Görselde İslam bilginlerinin geliştirerek yaygın biçimde kullandığı usturlap adlı araç gösterilmiştir. Numaralar aracın bazı bölümlerini göstermektedir.\n\nBu araçla ilgili aşağıdakilerden hangisi doğrudur?",
           ["Gök cisimlerinin konumunu ölçerek zamanı ve yönü belirlemede kullanılmıştır.", "Hastalar için ilaç hazırlamada kullanılmıştır.", "Kitapların sayfalarını çoğaltmada kullanılmıştır.", "Çarşılarda ticaret mallarını tartmada kullanılmıştır."], "A", "kolay", "Tip3e", "görselli + doğru", "resim", f"gorseller/{T}_02.svg", "a",
           "Usturlap astronomi ve zaman ölçümünde kullanılan bir bilim aracıdır.", "Usturlap; yıldızların ve Güneş'in konumunu ölçerek zamanı, yönü ve yeri belirlemeye yarar. Cevap A.",
           {"B": "İlaç hazırlamada havan gibi araçlar kullanılır.", "C": "Usturlap bir baskı aracı değildir.", "D": "Malları tartmak için terazi kullanılır."}, cizim=cz("çizim", "Usturlap (V02)")))

G[f"{T}_03"] = v04_adlar()
S.append(Q("Görselde Elif ve Can kütüphanede araştırma yapmaktadır. Okudukları kaynakta şu bilgi vardır:\n\n\"Eski Yunanlı bir bilginin geometri kitabı IX. yüzyılda Bağdat'ta Arapçaya çevrilmiştir. İslam bilginleri kitaptaki bazı hataları düzeltmiş, yeni örnekler ve açıklamalar eklemiştir.\"\n\nBu bilgiye göre aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["İslam bilginleri çevirdikleri eserleri inceleyip geliştirmiştir.", "Yunanca eserler İslam dünyasında hiç okunmamıştır.", "Çevrilen kitap olduğu gibi bırakılmış, üzerinde çalışılmamıştır.", "Eser Arapçaya çevrildikten sonra okunması yasaklanmıştır."], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_03.svg", "c",
           "Çeviriler, bilginin bir medeniyetten ötekine aktarılmasını sağlamıştır.", "Kitap çevrilmekle kalmamış, hataları düzeltilmiş ve yeni açıklamalarla geliştirilmiştir. Cevap A.",
           {"B": "Eser çevrilmiş ve açıklamalar eklenmiştir; okunmuştur.", "C": "Bilginler hataları düzeltmiş, yeni örnekler eklemiştir.", "D": "Esere açıklamalar eklenmesi, okunup geliştirildiğini gösterir."}, cizim=cz("sahne", "Kütüphane (V04)")))

G[f"{T}_04"] = tablo_svg(["No", "Eser"], [["1", "Kubbetü's-Sahra (Kudüs)"], ["2", "El-Kanun fi't-Tıb"], ["3", "Nizamiye Medresesi (Bağdat)"], ["4", "Harezmi'nin cebir kitabı"]], genis=[90, 700], ust="Eserler")
S.append(Q("Tabloda İslam medeniyetine ait bazı eserler numaralanmıştır.\n\nBu eserlerin ilgili olduğu alanlar 1'den 4'e doğru sırasıyla hangi seçenekte doğru verilmiştir?",
           ["Mimari – Tıp – Eğitim – Matematik", "Mimari – Eğitim – Tıp – Matematik", "Sanat – Tıp – Mimari – Hukuk", "Eğitim – Tıp – Mimari – Matematik"], "A", "orta", "Tip4b", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_04.svg", "b",
           "Eserler ilgili oldukları alanlarla ilişkilendirilir.", "Kubbetü's-Sahra bir mimari eserdir; El-Kanun bir tıp kitabıdır; Nizamiye Medresesi bir eğitim kurumudur; Harezmi'nin kitabı matematik alanındadır. Cevap A.",
           {"B": "El-Kanun tıp, Nizamiye eğitimdir; sıra karışmıştır.", "C": "Harezmi'nin kitabı hukukla değil matematikle ilgilidir.", "D": "Kubbetü's-Sahra bir yapıdır; mimari alanındadır."}, cizim=cz("tablo", "Eserler", "kod (svg)")))

G[f"{T}_05"] = karsilastir(("Parşömen", ["Hayvan derisinden yapılır.", "Üretimi uzun sürer.", "Pahalıdır."]), ("Kâğıt", ["Bitki liflerinden yapılır.", "Kolay ve hızlı üretilir.", "Ucuzdur."]))
S.append(Q("Görselde iki yazı malzemesi karşılaştırılmıştır. VIII. yüzyıldan itibaren İslam dünyasında kâğıt kullanımı hızla yaygınlaşmıştır.\n\nBu karşılaştırmaya göre kâğıdın yaygınlaşması en çok aşağıdakilerden hangisini kolaylaştırmıştır?",
           ["Kitapların çoğalmasını ve bilginin daha çok kişiye ulaşmasını", "Hayvancılığın gelişmesini", "Taş yazıtların artmasını", "Kervansarayların yapılmasını"], "A", "orta", "Tip5d", "görselli + karşılaştırma", "tablo", f"gorseller/{T}_05.svg", "c",
           "Ucuz ve kolay üretilen yazı malzemesi, yazılı eserlerin artmasını sağlar.", "Kâğıt parşömene göre ucuz ve hızlı üretildiği için daha çok kitap yazılabilmiş, bilgi daha çok kişiye ulaşmıştır. Cevap A.",
           {"B": "Kâğıt bitkiden yapılır; hayvancılıkla ilgili değildir.", "C": "Kâğıt taş yazıtların yerine yazılı eser üretimini kolaylaştırmıştır.", "D": "Kervansaraylar ticaret yollarıyla ilgilidir."}, cizim=cz("karşılaştırma", "Parşömen ve kâğıt", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Kavram", "Selin'in açıklaması"], [["Medrese", "Eğitim verilen kurum"], ["Rasathane", "Hastaların tedavi edildiği yer"], ["Kervansaray", "Yolcuların konakladığı yapı"], ["Kütüphane", "Kitapların korunduğu ve okunduğu yer"]], genis=[260, 620], ust="Selin'in kavram tablosu")
S.append(Q("Selin, İslam medeniyetindeki bazı kurumları açıklayan bir tablo hazırlamıştır. Tablodaki açıklamalardan biri yanlıştır.\n\nYanlış açıklamanın doğrusu aşağıdakilerden hangisidir?",
           ["Gök cisimlerinin gözlemlendiği yer", "Hukuk kurallarının yazıldığı yer", "Ticaret mallarının saklandığı depo", "Çini tabakların üretildiği atölye"], "A", "orta", "Tip3d", "tablolu + düzeltme", "tablo", f"gorseller/{T}_06.svg", "a",
           "Rasathane gök cisimlerinin gözlemlendiği bilim merkezidir.", "Hastaların tedavi edildiği yer darüşşifadır. Rasathane ise gök cisimlerinin gözlemlendiği yerdir; düzeltilmesi gereken açıklama budur. Cevap A.",
           {"B": "Rasathanenin hukukla ilgisi yoktur.", "C": "Ticaret malları çarşı ve kervansaraylarda saklanırdı.", "D": "Rasathane bir sanat atölyesi değildir."}, cizim=cz("tablo", "Kavramlar", "kod (svg)")))

S.append(Q("Endülüs ile ilgili şu bilgiler verilmiştir:\n\nI. Kurtuba'daki kütüphanelerde bulunan Arapça eserler Avrupalı bilginlerce incelenmiştir.\nII. Avrupa'nın farklı yerlerinden öğrenciler eğitim için Endülüs'e gelmiştir.\nIII. Endülüs'ten kalan Arapça bilim kitapları Latinceye çevrilmiştir.\n\nBu bilgilerden hangileri Endülüs'ün İslam medeniyetinden Avrupa'ya bilgi aktarımında köprü olduğunu gösterir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "c",
           "Endülüs, İslam medeniyetindeki bilgilerin Avrupa'ya aktarıldığı merkezlerdendir.", "Arapça eserlerin Avrupalı bilginlerce incelenmesi (I), Avrupalı öğrencilerin buraya gelmesi (II) ve kitapların Latinceye çevrilmesi (III) Endülüs'ün köprü rolünü gösterir. Cevap D.",
           {"A": "II ve III de bilgi aktarımını gösterir.", "B": "III de bilgi aktarımını gösterir.", "C": "I de Avrupalıların bu bilgilere ulaştığını gösterir."}))

S.append(Q("İbn Sina, X-XI. yüzyıllarda yaşamış bir İslam bilginidir.\n\nİbn Sina ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Eserlerini yalnızca Yunanca yazmıştır.", "El-Kanun fi't-Tıb adlı eseri yazmıştır.", "Eserleri Latinceye çevrilerek Avrupa'da okutulmuştur.", "Tıp ve felsefe alanlarında çalışmıştır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "İbn Sina tıp ve felsefe alanındaki çalışmalarıyla tanınır.", "İbn Sina eserlerini Arapça ve Farsça yazmıştır; yalnızca Yunanca yazdığı söylenemez. Cevap A.",
           {"B": "El-Kanun fi't-Tıb İbn Sina'nın eseridir.", "C": "El-Kanun Latinceye çevrilip Avrupa'da ders kitabı olmuştur.", "D": "İbn Sina hem tıp hem felsefe alanında eserler vermiştir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Can", "İslam bilginleri yalnızca eski kitapları çevirmiştir; yeni bir şey üretmemişlerdir.", dict(kiz=False, giysi=PAL[1], sac=0)), ("Elif", "Bence çevirdikleri bilgileri geliştirmişler, yeni bilgiler de ortaya koymuşlardır.", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(Q("Görselde Can ve Elif, İslam bilginlerinin bilime katkısını tartışmaktadır.\n\nElif'in görüşünü desteklemek için kullanılabilecek en uygun bilgi aşağıdakilerden hangisidir?",
           ["Harezmi'nin cebir alanında yeni bir dal ortaya koyması", "Beytülhikme'de Yunanca kitapların Arapçaya çevrilmesi", "Kâğıt yapımının Çinlilerden öğrenilmesi", "Kervansarayların ticaret yolları üzerine yapılması"], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "c",
           "İslam bilginleri çevirdikleri bilgileri geliştirmiş ve yeni bilgiler üretmiştir.", "Harezmi'nin cebiri ayrı bir dal olarak ortaya koyması, bilginlerin yalnızca çeviri yapmadığını, yeni bilgi ürettiğini gösterir. Cevap A.",
           {"B": "Bu bilgi yalnızca çeviriyi anlatır; Can'ın sözüne daha yakındır.", "C": "Kâğıdın öğrenilmesi yeni bilgi üretildiğini göstermez.", "D": "Bu bilgi bilimle değil ticaretle ilgilidir."}, cizim=cz("konuşma balonu", "Can ve Elif", "kod (svg)")))

S.append(Q("Nizamiye Medreselerinde okuyan öğrencilerin barınma ve yemek ihtiyaçları karşılanır, onlara burs verilirdi.\n\nBu medreselerde öğrencilere burs ve barınma imkânı sağlanmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Maddi durumu iyi olmayan yetenekli öğrencilerin eğitim almaları zorlaşırdı.", "Medreselerde hiç ders yapılmazdı.", "İslam dünyasında bilim tamamen ortadan kalkardı.", "Medreseler kervansaraya dönüştürülürdü."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Burs ve barınma imkânı eğitimi daha çok kişiye ulaştırır.", "Burs ve barınma olmasaydı yalnızca durumu iyi olanlar okuyabilir, yetenekli ama yoksul öğrencilerin eğitimi zorlaşırdı. Cevap A.",
           {"B": "Dersler yine yapılırdı; değişen öğrencilerin okuma imkânı olurdu.", "C": "Bilim başka kurumlarda da sürerdi; bu aşırı bir genellemedir.", "D": "Kurumun işlevi değişmezdi."}))

S.append(Q("İslam medeniyetinde kadılar davalara yazılı hukuk kurallarına göre bakar; zengin ile fakir, yönetici ile halk arasında ayrım yapmadan karar vermeye çalışırdı.\n\nBu anlayışın insanlığın ortak mirasına katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Hukuk önünde herkesin eşit sayılması ve kararların yazılı kurallara dayanması, adalet anlayışının gelişmesine katkı sağlamıştır.", "Kadıların yalnızca yöneticilerin ve zenginlerin davalarına bakması, hukukun toplumun belirli bir kesimine ayrılmasına ve halkın mahkemeden uzak kalmasına yol açmıştır.", "Davaların yazılı kurallar yerine kadının kişisel isteğine göre sonuçlandırılması, hukukta birliği sağlamıştır.", "Kadıların her davada önce taraflarla uzlaşma araması, mahkemelerin yerini zamanla arabuluculuk kurullarının almasına ve yazılı kuralların önemini yitirmesine yol açmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Yazılı kurallara dayanan ve kişiler arasında ayrım yapmayan yargı, adalet anlayışının temelidir.", "Metinde kadıların yazılı kurallara göre ve ayrım yapmadan karar verdiği belirtilmiştir. Bu, hukuk önünde eşitlik ve adalet anlayışına katkıdır. Cevap A.",
           {"B": "Kadılar herkesin davasına bakardı; metin ayrım yapılmadığını söyler.", "C": "Metinde kararların yazılı kurallara dayandığı belirtilmiştir.", "D": "Metinde kararların yazılı kurallara göre verildiği belirtilmiştir; yazılı kuralların önemi artmıştır."}))

S.append(Q("Kitap sayfalarının altın yaldız ve renkli bitkisel desenlerle süslenmesi sanatına ne ad verilir?",
           ["Tezhip", "Hat", "Çini", "Minyatür"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Tezhip, İslam medeniyetinde gelişen kitap süsleme sanatıdır.", "Sayfaların altın yaldız ve desenlerle süslenmesine tezhip denir. Cevap A.",
           {"B": "Hat, yazının güzel yazılması sanatıdır.", "C": "Çini, desenli pişmiş toprak kaplamadır.", "D": "Minyatür, kitaplarda yer alan küçük resimlerdir."}))

G[f"{T}_13"] = v08()
S.append(Q("Bir okulun öğrencileri müze gezisinden sonra \"En çok ilgimi çeken alan\" anketini doldurmuştur. Grafikteki simgeler soldan sağa mimari (cami), bilim (usturlap), sanat (hat çerçevesi), eğitim (kitap) ve hukuk (terazi) alanlarını göstermektedir.\n\nEn çok ilgi çeken alanı seçen öğrenci sayısı, en az ilgi çeken alanı seçenlerden kaç fazladır?",
           ["9", "6", "7", "12"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikte en büyük ve en küçük değer bulunup karşılaştırılır.", "En çok ilgi çeken mimari 12, en az ilgi çeken hukuk 3 öğrencidir. 12 − 3 = 9. Cevap A.",
           {"B": "Bilim (9) ile hukuk (3) arasındaki farktır.", "C": "Mimari (12) ile eğitim (5) arasındaki farktır.", "D": "Yalnızca mimarinin değeridir."}, cizim=cz("sütun grafik", "Gezi anketi (V08)")))

G[f"{T}_14"] = akis([("1", "Eski Yunan bilim eserleri"), ("2", "Arapçaya çeviri (Bağdat)"), ("3", "?"), ("4", "Avrupa'da bilimsel gelişmeler")], yon='yatay')
S.append(Q("Görseldeki akışta bilginin bir medeniyetten ötekine aktarılma süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Arapçadan Latinceye çeviri (İspanya)", "Latinceden Arapçaya çeviri (Bağdat)", "Yunanca eserlerin yeniden yazılması (Atina)", "Kâğıdın Çin'den getirilmesi"], "A", "orta", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Bilgi Yunancadan Arapçaya, Arapçadan da Latinceye çevrilerek Avrupa'ya ulaşmıştır.", "Arapçaya çevrilip geliştirilen eserler, İspanya'da (Tuleytula) Latinceye çevrilerek Avrupa'ya ulaşmış ve oradaki gelişmeleri etkilemiştir. Cevap A.",
           {"B": "Çeviri yönü terstir; Avrupa'ya ulaşmak için Arapçadan Latinceye çevrilmesi gerekir.", "C": "Bilgi Arapça çeviriler yoluyla aktarılmıştır.", "D": "Kâğıdın gelişi bu aktarım zincirinin bir adımı değildir."}, cizim=cz("akış", "Bilginin aktarımı", "kod (svg)")))

anahtar_s(S, 3202, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
