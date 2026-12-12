from s6_3_4_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = etiketle(vv("V04", bant={0: "I. Haçlı Seferi'nin yolu"}), [(700, 395, 190, 50, "İstanbul"), (790, 515, 190, 50, "Konya"), (870, 740, 190, 50, "Kudüs")])
S.append(Q("Haritada I. Haçlı Seferi'nde Haçlı ordularının izlediği yol kesik çizgiyle gösterilmiştir. Haçlıların amacı Kudüs'ü almaktı.\n\nHaritaya göre Haçlı Seferleri'nin Türkiye Selçuklu Devleti'ni doğrudan etkilemesinin nedeni aşağıdakilerden hangisidir?",
           ["Haçlıların Kudüs'e giden yolunun Anadolu'dan geçmesi", "Haçlıların denizden Mısır'a gitmesi", "Kudüs'ün Anadolu'nun ortasında bulunması", "Haçlıların yalnızca İstanbul'u almak istemesi"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Haçlıların karadan izlediği yol Anadolu'dan geçmiştir.", "Haritada Avrupa'dan gelen yol İstanbul'dan Anadolu'ya geçip Konya üzerinden Kudüs'e ulaşır. Bu yüzden Haçlılar Türkiye Selçuklularıyla karşılaşmıştır. Cevap A.",
           {"B": "Haritadaki yol karadan Anadolu'dan geçmektedir.", "C": "Kudüs Anadolu'nun güneyinde, Anadolu dışındadır.", "D": "Haçlıların hedefi Kudüs'tür."}, cizim=cz("harita", "Haçlı yolu (V04)")))

G[f"{T}_02"] = etiketle(vv("V06", bant={0: ""}), [(250, 630, 190, 50, "Antalya"), (600, 620, 170, 50, "Alanya"), (840, 125, 150, 50, "Sinop")])
S.append(Q("Haritada Türkiye Selçuklu Devleti döneminde kullanılan bir ticaret yolu, yol üzerindeki kervansaraylar ve Selçukluların aldığı Antalya, Alanya ve Sinop limanları gösterilmiştir.\n\nHaritadaki bilgiler Türkiye Selçuklularının hangi politikasını en iyi yansıtır?",
           ["Kara ticaret yollarını limanlara bağlayarak ticareti geliştirme", "Yalnızca Doğu Anadolu'da ticaret yapma", "Deniz ticaretinden uzak durma", "Ticaret yollarını kapatarak ülkeyi koruma"], "A", "orta", "Tip2c", "görselli + çıkarım", "harita", f"gorseller/{T}_02.svg", "c",
           "Limanlar ve kervansaraylı yollar ticaretin canlanmasını sağlar.", "Yol, kervansaraylarla korunmuş ve Akdeniz'deki Antalya, Alanya ile Karadeniz'deki Sinop limanlarına bağlanmıştır. Bu, ticareti geliştirme politikasını gösterir. Cevap A.",
           {"B": "Yol Antalya'dan Erzurum'a kadar uzanır.", "C": "Limanların alınması deniz ticaretine önem verildiğini gösterir.", "D": "Kervansaraylar yolları açık ve güvenli tutmak için yapılmıştır."}, cizim=cz("harita", "Ticaret yolu (V06)")))

G[f"{T}_03"] = vv("V08", isaret=N(8), bant={0: "Siyasi faaliyet", 1: "Askerî mücadele"})
S.append(Q("Görselde numaralı kartlar verilmiştir: 1 çapraz kılıç, 2 antlaşma belgesi, 3 kale, 4 sikke, 5 ordugâh çadırları, 6 elçinin getirdiği mektup, 7 hükümdar çadırı, 8 kervansaray. Kartlar, \"Siyasi faaliyet\" ve \"Askerî mücadele\" kutularına yerleştirilecektir.\n\n\"Askerî mücadele\" kutusuna konulması gereken kartlar aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["1 ve 5", "2 ve 6", "4 ve 8", "2 ve 5"], "A", "orta", "Tip2d", "görselli + sınıflama", "kart", f"gorseller/{T}_03.svg", "b",
           "Savaş ve ordu, askerî mücadeleyi; antlaşma ve elçi, siyasi faaliyeti gösterir.", "Çapraz kılıç savaşı, ordugâh çadırları savaş sırasında ordunun konakladığı yeri gösterir; ikisi de askerî mücadeledir. Cevap A.",
           {"B": "Antlaşma ve elçi mektubu siyasi faaliyettir.", "C": "Sikke ve kervansaray ekonomi ve yönetimle ilgilidir.", "D": "Antlaşma belgesi siyasi faaliyettir."}, cizim=cz("kartlar", "Sınıflama (V08)")))

G[f"{T}_04"] = vv("V10", bant={0: ""})
S.append(Q("Haritada Türkiye Selçuklu Devleti'nin başkentinin İznik'ten Konya'ya taşınması kesikli okla gösterilmiştir. Mor nokta Bizans'ın başkenti İstanbul'dur.\n\nBaşkentin Konya'ya taşınmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Haçlıların Bizans'la birlikte İznik'i alması", "Moğolların İznik'i kuşatması", "Konya'nın deniz kıyısında olması", "Malazgirt Savaşı'nın kaybedilmesi"], "A", "orta", "Tip3j", "görselli + neden", "harita", f"gorseller/{T}_04.svg", "a",
           "I. Haçlı Seferi sırasında İznik 1097'de kaybedilmiştir.", "Haçlılar Bizans'ın desteğiyle 1097'de İznik'i almış, Türkiye Selçukluları başkenti Konya'ya taşımıştır. Cevap A.",
           {"B": "Moğollar XIII. yüzyılda Anadolu'ya gelmiştir.", "C": "Konya Orta Anadolu'dadır; deniz kıyısında değildir.", "D": "Malazgirt Savaşı'nı Selçuklular kazanmıştır."}, cizim=cz("harita", "Başkent değişimi (V10)")))

G[f"{T}_05"] = tablo_svg(["Alparslan", "II. Kılıç Arslan", "I. Alaaddin Keykubat"], [["?", "?", "?"]], genis=[320, 320, 340], ust="Hükümdarlar (soldan sağa)")
S.append(Q("Tabloda Anadolu'nun Türkleşmesinde önemli rol oynayan üç hükümdar verilmiştir.\n\nBu hükümdarların dönemlerinde gerçekleşen olaylar sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Malazgirt Savaşı – Miryokefalon Savaşı – Alanya'nın alınması", "Miryokefalon Savaşı – Malazgirt Savaşı – Alanya'nın alınması", "Malazgirt Savaşı – Alanya'nın alınması – Miryokefalon Savaşı", "Alanya'nın alınması – Miryokefalon Savaşı – Malazgirt Savaşı"], "A", "orta", "Tip4b", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Olaylar, dönemin hükümdarıyla birlikte öğrenilir.", "Malazgirt'i Alparslan (1071), Miryokefalon'u II. Kılıç Arslan (1176) kazanmıştır; Alanya'yı I. Alaaddin Keykubat almıştır (1221). Cevap A.",
           {"B": "Malazgirt'i Alparslan kazanmıştır.", "C": "Miryokefalon II. Kılıç Arslan dönemindedir.", "D": "Sıra tersten verilmiştir."}, cizim=cz("tablo", "Hükümdarlar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Bir tarih kitabından (sadeleştirilmiş)", "I. Haçlı Seferi'nden sonra Anadolu'ya gelen yeni Haçlı orduları, Türkiye Selçukluları ile Danişmentlilerin birlikte hareket etmesiyle Orta Anadolu'da ağır yenilgilere uğratıldı.", {})], sutun=1, baslik="Kaynak")
S.append(Q("Kartta Haçlı Seferleri ile ilgili bir kaynak sadeleştirilerek verilmiştir.\n\nBu kaynaktan aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["Anadolu'daki Türk devletleri ortak tehlikeye karşı iş birliği yapmıştır.", "Danişmentliler Haçlıların yanında savaşmıştır.", "Haçlılar Anadolu'yu tamamen ele geçirmiştir.", "Türkiye Selçukluları Haçlılarla hiç savaşmamıştır."], "A", "orta", "Tip3g", "görselli + kaynak", "kart", f"gorseller/{T}_06.svg", "a",
           "Kaynaktaki ifadeler olaylar arasındaki ilişkileri gösterir.", "Kaynakta Türkiye Selçukluları ile Danişmentlilerin birlikte hareket ederek Haçlıları yendiği anlatılır. Bu, ortak tehlikeye karşı iş birliğidir. Cevap A.",
           {"B": "Danişmentliler Selçuklularla birlikte Haçlılara karşı savaşmıştır.", "C": "Haçlılar ağır yenilgilere uğramıştır.", "D": "Selçuklular Haçlılarla savaşmıştır."}, cizim=cz("bilgi kartı", "Haçlılara karşı", "kod (svg)")))

S.append(Q("Malazgirt Savaşı'ndan sonra Anadolu'da yaşanan bazı gelişmeler şunlardır:\n\nI. Anadolu'da ilk Türk beylikleri kurulmuştur.\nII. Türkiye Selçuklu Devleti kurulmuştur.\nIII. Anadolu'da cami ve medreseler yapılmıştır.\n\nBu gelişmelerden hangileri Anadolu'nun Türkleşmesi ve İslamlaşmasına katkı sağlamıştır?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + yorum", "metin", None, "c",
           "Siyasi yapılar Türkleşmeyi, dinî ve eğitim yapıları İslamlaşmayı güçlendirmiştir.", "Beylikler (I) ve Türkiye Selçuklu Devleti (II) Anadolu'da Türk yönetimini kurmuş; cami ve medreseler (III) İslamlaşmayı güçlendirmiştir. Cevap D.",
           {"A": "II ve III de katkı sağlamıştır.", "B": "III de katkı sağlamıştır.", "C": "I de katkı sağlamıştır."}))

S.append(Q("1243'te Türkiye Selçukluları ile Moğollar arasında Kösedağ Savaşı yapılmıştır.\n\nAşağıdakilerden hangisi Kösedağ Savaşı'nın sonuçlarından biri değildir?",
           ["Anadolu'nun kapılarının Türklere açılması", "Türkiye Selçuklularının Moğol egemenliğine girmesi", "Türkiye Selçuklu Devleti'nin zayıflaması", "Anadolu'da beyliklerin güçlenmeye başlaması"], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Kösedağ yenilgisi Türkiye Selçuklularını zayıflatmıştır.", "Anadolu'nun kapılarının Türklere açılması 1071 Malazgirt Savaşı'nın sonucudur. Cevap A.",
           {"B": "Kösedağ'dan sonra Selçuklular Moğol egemenliğine girmiştir.", "C": "Yenilgi devleti zayıflatmıştır.", "D": "Devlet zayıflayınca beylikler güçlenmeye başlamıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Zehra", "Malazgirt'ten sonra Anadolu'da Türk nüfusu hızla arttı.", dict(kiz=True, giysi=PAL[4], sac=2))])
S.append(Q("Görselde Zehra'nın bir görüşü verilmiştir.\n\nAşağıdakilerden hangisi Zehra'nın görüşünü destekleyen bir kanıttır?",
           ["Türkmen obalarının gruplar hâlinde Anadolu'ya göç etmesi", "Bizans'ın başkentinin İstanbul olması", "Haçlıların Kudüs'ü almak istemesi", "Pasinler Savaşı'nın Malazgirt'ten önce yapılması"], "A", "orta", "Tip3k", "görselli + kanıt seçme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Göçler bir bölgenin nüfusunu doğrudan etkiler.", "Türkmen obalarının Anadolu'ya göç etmesi Türk nüfusunun arttığını doğrudan gösterir. Cevap A.",
           {"B": "Bizans'ın başkenti nüfusla ilgili bir kanıt değildir.", "C": "Haçlıların amacı Türk nüfusunu göstermez.", "D": "Bu, Malazgirt'ten önceki bir olaydır."}, cizim=cz("konuşma balonu", "Zehra'nın görüşü", "kod (svg)")))

S.append(Q("1071'deki Malazgirt Savaşı'nda Selçuklu ordusu Bizans'ı yenmiştir. Bu zaferden sonra Türkler Anadolu'ya yoğun biçimde gelmeye başlamıştır.\n\nMalazgirt Savaşı'nı Bizans kazansaydı aşağıdakilerden hangisi beklenirdi?",
           ["Türklerin Anadolu'ya yerleşmesi gecikirdi.", "Haçlı Seferleri hiç yapılmazdı.", "Türkler hiç devlet kuramazdı.", "Bizans Orta Asya'yı ele geçirirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Malazgirt zaferi Türklerin Anadolu'ya yerleşmesinin yolunu açmıştır.", "Metne göre Türkler bu zaferden sonra Anadolu'ya yoğun biçimde gelmiştir. Bizans kazansaydı bu yerleşme gecikirdi. Cevap A.",
           {"B": "Haçlı Seferleri'nin amacı Kudüs'tür.", "C": "Türkler Malazgirt'ten önce de devletler kurmuştur.", "D": "Bu aşırı ve dayanaksız bir yorumdur."}))

S.append(Q("Türkiye Selçukluları fethettikleri yerlerde farklı dinlerden insanlara inançlarını yaşama hakkı tanımış, ağır vergileri kaldırarak halka iyi davranmıştır.\n\nBu uygulamanın Anadolu'nun Türkleşmesine etkisiyle ilgili en uygun yorum aşağıdakilerden hangisidir?",
           ["Yerli halkın Türk yönetimini benimsemesini kolaylaştırmış, farklı toplulukların bir arada yaşamasını sağlamıştır.", "Bu uygulamalar yalnızca vergi gelirlerini artırmak için yapılmış, halkın yönetime bakışını ise hiç değiştirmemiştir.", "Bu uygulamalar nedeniyle yerli halkın tamamı Anadolu'yu terk etmiş, bölgede yalnızca Türkler kalmıştır.", "Bu uygulamalar yalnızca İstanbul'da uygulanmış, Anadolu'daki diğer şehirlerde hiçbir zaman görülmemiştir."], "A", "zor", "Tip3f", "uzun şıklı + yorum", "metin", None, "c",
           "Hoşgörülü yönetim, farklı toplulukların bir arada yaşamasını kolaylaştırır.", "İnanç özgürlüğü ve hafif vergiler halkın Türk yönetimini benimsemesini kolaylaştırmış, Anadolu'da bir arada yaşama kültürü oluşmuştur. Cevap A.",
           {"B": "Ağır vergilerin kaldırılması gelirleri artırma amacı taşımaz ve halkın yönetime bakışını olumlu etkilemiştir.", "C": "Yerli halk Anadolu'da yaşamaya devam etmiştir.", "D": "İstanbul o dönemde Bizans'ın başkentiydi."}))

S.append(Q("Türkiye Selçuklu Devleti'nde sınır bölgelerinde görev yapan, buradaki Türkmenleri yöneten ve fetihleri sürdüren beylere ne ad verilir?",
           ["Uç beyi", "Atabey", "Kadı", "Vezir"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Uç beyleri sınırlarda fetihleri sürdürmüştür.", "Sınır bölgelerine uç, buradaki beylere uç beyi denir. Cevap A.",
           {"B": "Atabey şehzadeleri yetiştiren görevlidir.", "C": "Kadı yargılama yapan görevlidir.", "D": "Vezir hükümdara yardımcı olan yöneticidir."}))

G[f"{T}_13"] = sutun_grafik("Okul kütüphanesindeki tarih kitapları", ["Malazgirt", "Haçlı Seferleri", "Kösedağ", "Beylikler"], [15, 9, 6, 12], eksen="Kitap sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir okul kütüphanesindeki bazı tarih kitaplarının konularına göre sayıları gösterilmiştir.\n\nHangi iki konudaki kitapların toplamı, Malazgirt konusundaki kitap sayısına eşittir?",
           ["Haçlı Seferleri ve Kösedağ", "Kösedağ ve Beylikler", "Haçlı Seferleri ve Beylikler", "Malazgirt ve Kösedağ"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikteki değerler toplanarak karşılaştırılır.", "Haçlı Seferleri 9, Kösedağ 6; 9 + 6 = 15, Malazgirt 15'tir. Cevap A.",
           {"B": "6 + 12 = 18 eder.", "C": "9 + 12 = 21 eder.", "D": "Malazgirt'in kendisi toplama katılamaz; 15 + 6 = 21 eder."}, cizim=cz("sütun grafik", "Kütüphane", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bizans'ın Anadolu'yu geri almak istemesi"), ("2", "Miryokefalon Savaşı (1176)"), ("3", "?"), ("4", "Anadolu'nun Türk yurdu olduğunun kesinleşmesi")], yon='yatay')
S.append(Q("Görseldeki akışta Miryokefalon Savaşı'nın öncesi ve sonrası gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Bizans'ın yenilerek Anadolu'yu geri alma umudunu kaybetmesi", "Malazgirt Savaşı'nın yapılması", "Moğolların Anadolu'ya girmesi", "Haçlıların Kudüs'ü alması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Miryokefalon zaferi Bizans'ın Anadolu'yu geri alma çabalarını sona erdirmiştir.", "Bizans yenilince Anadolu'yu geri alma umudunu kaybetmiş, Anadolu'nun Türk yurdu olduğu kesinleşmiştir. Cevap A.",
           {"B": "Malazgirt 1071'de, Miryokefalon'dan önce yapılmıştır.", "C": "Moğollar XIII. yüzyılda gelmiştir; bu akışla ilgisi yoktur.", "D": "Haçlıların Kudüs'ü alması Anadolu'nun Türk yurdu olmasını açıklamaz."}, cizim=cz("akış", "Miryokefalon", "kod (svg)")))

anahtar_s(S, 3402, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
