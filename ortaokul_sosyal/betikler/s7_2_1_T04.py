from s7_2_1_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = v01()
S.append(Q("Haritada İstanbul'dan dünyanın farklı şehirlerine uzanan ulaşım bağlantıları numaralarla gösterilmiştir. Çizgiler yalnızca bağlantıyı gösterir, gerçek güzergâhı yansıtmaz.\n\nHaritaya göre İstanbul'dan hangi numaralı şehirlere deniz yolu bağlantısı gösterilmiştir?",
           ["4, 5 ve 6", "1, 2 ve 3", "1, 3 ve 7", "2, 6 ve 7"], "A", "orta", "Tip3j", "harita + okuma", "harita", f"gorseller/{T}_01.svg", "a",
           "Haritada lejant okunarak bilgi çıkarılır.", "Alt yazıya göre mavi kesik çizgiler deniz yolunu gösterir. Mavi çizgiler 4, 5 ve 6 numaralı şehirlere uzanmaktadır. Cevap A.",
           {"B": "1, 2 ve 3 numaralı şehirlere kırmızı (hava yolu) çizgiler uzanır.", "C": "Bu şehirlere hava yolu bağlantısı gösterilmiştir.", "D": "2 ve 7 numaralı şehirlere hava yolu bağlantısı gösterilmiştir."}, cizim=cz("harita", "Ulaşım ağları (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Görselde 1 numaralı panelde geçmişte kullanılan bir haberleşme yolu, 2 numaralı panelde günümüzde yapılan görüntülü bir konuşma gösterilmiştir.\n\nİki paneli karşılaştıran cümlelerden hangisi görseldeki bilgiyi nesnel ve doğru biçimde ifade eder?",
           ["1. panelde haberleşmenin uzun zaman aldığı, 2. panelde ise anında görüntülü iletişim kurulabildiği görülmektedir.", "2. panel, 1. paneldekinden çok daha mutlu bir hayatı göstermektedir.", "1. paneldeki haberleşme yolu tamamen yanlış ve gereksizdir.", "2. panelde bir kişi mektup yazmaktadır."], "A", "orta", "Tip2a", "görselli + nesnel ifade", "resim", f"gorseller/{T}_02.svg", "c",
           "Nesnel ifade, kişisel duygu ve yargı içermez.", "A seçeneği yalnızca görselde görüleni aktarır. B ve C kişisel yargı içerir, D ise görselle çelişir. Cevap A.",
           {"B": "\"Daha mutlu\" kişisel bir yargıdır; görselde mutlulukla ilgili bilgi yoktur.", "C": "\"Yanlış ve gereksiz\" kişisel bir yargıdır.", "D": "2. panelde görüntülü konuşma vardır."}, cizim=cz("önce/sonra", "İletişim (V03)")))

G[f"{T}_03"] = vv("V06")
S.append(Q("Görselde yük dolu bir konteyner gemisi ve kıyıda bekleyen bir kamyon gösterilmiştir.\n\nGörseldeki gibi konteyner gemileriyle yapılan taşımacılık en çok aşağıdaki değişimlerden hangisine katkı sağlamıştır?",
           ["Ülkeler arasındaki ticaretin artmasına", "Kırsal nüfusun hızla artmasına", "El yazması kitapların çoğalmasına", "Ülkelerin dış ticareti bırakmasına"], "A", "kolay", "Tip3b", "görselli + sonuç", "resim", f"gorseller/{T}_03.svg", "a",
           "Deniz taşımacılığı küresel ticaretin temelidir.", "Konteyner gemileri çok miktarda ürünü uzak ülkelere taşıyabilir. Bu, ülkeler arasındaki ticaretin artmasına katkı sağlamıştır. Cevap A.",
           {"B": "Taşımacılığın kırsal nüfusla doğrudan ilgisi yoktur.", "C": "El yazması kitaplarla ilgisi yoktur.", "D": "Gemiler dış ticareti artırır."}, cizim=cz("sahne", "Konteyner gemisi (V06)")))

G[f"{T}_04"] = v08()
S.append(Q("Görselde dünyanın farklı yerlerinden (1 ve 2) gönderilen sinyallerin uydu aracılığıyla televizyon ve telefonlara ulaştığı gösterilmiştir.\n\nGörseldeki teknolojinin günlük hayata etkisini anlamı değiştirmeden ifade eden cümle aşağıdakilerden hangisidir?",
           ["Uydu teknolojisi, uzak yerlerdeki görüntü ve bilgilerin televizyon ve telefonlara hızla ulaşmasını sağlar.", "Uydular telefonların yerini tamamen almıştır.", "Uydu yayınları yalnızca tek bir ülkede izlenebilir.", "Uydular televizyon ve telefon üretir."], "A", "orta", "Tip2b", "görselli + yeniden ifade", "resim", f"gorseller/{T}_04.svg", "c",
           "Görseldeki bilgi doğru ve abartısız aktarılmalıdır.", "Sinyaller uydu aracılığıyla uzak bir yerden televizyon ve telefonlara ulaşmaktadır. Cevap A.",
           {"B": "Görselde telefon da vardır; uydu telefonun yerini almamıştır.", "C": "Sinyaller farklı kıtalar arasında iletilmektedir.", "D": "Uydular sinyal iletir, cihaz üretmez."}, cizim=cz("uzay sahnesi", "Uydu (V08)")))

G[f"{T}_05"] = kartlar([("1. örnek", "Türk dizileri pek çok ülkede izlenmektedir.", {}), ("2. örnek", "Japon mutfağına ait bazı yemekler Türkiye'de de yaygınlaşmıştır.", {}), ("3. örnek", "Farklı ülkelerden müzisyenler ortak konserler vermektedir.", {})], sutun=1, baslik="Günümüzden örnekler")
S.append(Q("Kartlarda günümüzden üç örnek verilmiştir.\n\nBu örneklerin ortak noktası aşağıdaki kavramlardan hangisiyle en iyi açıklanır?",
           ["Kültürel etkileşim", "Sanayileşme", "Kentleşme", "Nüfus artışı"], "A", "kolay", "Tip4b", "görselli + kavram", "kart", f"gorseller/{T}_05.svg", "a",
           "Dizi, yemek ve müzik kültürel öğelerdir.", "Örneklerde diziler, yemekler ve müzik farklı ülkeler arasında yayılmaktadır. Bu, kültürel etkileşimdir. Cevap A.",
           {"B": "Örnekler üretimde makineleşmeyle ilgili değildir.", "C": "Örnekler kentlerin büyümesiyle ilgili değildir.", "D": "Örnekler nüfusla ilgili değildir."}, cizim=cz("kartlar", "Örnekler", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Olumsuz etkiler", ["Çevre kirliliğinin yayılması", "Yerel kültürün zayıflama tehlikesi", "Sağlıksız beslenmenin yaygınlaşması"]), ("Olumlu etkiler", ["Bilgiye hızlı ulaşma", "Ürün çeşidinin artması", "?"]))
S.append(Q("Görselde küreselleşmenin bazı olumlu ve olumsuz etkileri verilmiştir. Olumlu etkiler listesindeki son madde soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılabilir?",
           ["Bilim insanları arasındaki iş birliğinin kolaylaşması", "Salgın hastalıkların hızla yayılması", "Gereksiz tüketimin artması", "Bazı yerel el sanatlarının unutulması"], "A", "orta", "Tip3e", "görselli + sınıflama", "kart", f"gorseller/{T}_06.svg", "b",
           "Olumlu ve olumsuz etkiler ayırt edilmelidir.", "Bilim insanlarının farklı ülkelerden birlikte çalışabilmesi küreselleşmenin olumlu bir etkisidir. Diğerleri olumsuz etkilerdir. Cevap A.",
           {"B": "Salgınların yayılması olumsuz bir etkidir.", "C": "Gereksiz tüketim olumsuz bir etkidir.", "D": "El sanatlarının unutulması olumsuz bir etkidir."}, cizim=cz("karşılaştırma", "Olumlu ve olumsuz", "kod (svg)")))

S.append(Q("Küreselleşmeyle ilgili şu ifadeler verilmiştir:\n\nI. Küreselleşme ülkeler arasındaki etkileşimi artırır.\nII. Küreselleşmeyle birlikte bütün ülkelerin kültürleri tamamen aynılaşmıştır.\nIII. Bir ülkede yaşanan ekonomik sorun başka ülkeleri de etkileyebilir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız II", "I ve III", "I ve II", "II ve III"], "B", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "a",
           "Değişimi yorumlarken abartılı genellemelerden kaçınılır.", "Küreselleşme etkileşimi artırır (I) ve ülkeleri birbirine bağımlı hâle getirdiği için bir ülkedeki sorun diğerlerini etkileyebilir (III). Kültürler etkileşse de tamamen aynılaşmamıştır (II yanlış). Cevap B.",
           {"A": "II bir abartmadır.", "C": "II yanlıştır.", "D": "II yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi küreselleşmenin iletişim alanındaki etkilerinden biri değildir?",
           ["Ülkeler arasındaki gümrük vergilerinin azaltılması", "Uzaktaki birine anında mesaj gönderilebilmesi", "Farklı ülkelerdeki insanlarla görüntülü konuşulabilmesi", "Haberlerin sosyal medyada hızla yayılması"], "A", "orta", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Gümrük vergileri ticaretle ilgilidir.", "Gümrük vergilerinin azaltılması ekonomi ve ticaret alanındaki bir değişimdir; iletişim alanıyla ilgili değildir. Cevap A.",
           {"B": "Anında mesajlaşma iletişim alanındadır.", "C": "Görüntülü konuşma iletişim alanındadır.", "D": "Haberlerin hızla yayılması iletişim alanındadır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "İnternetteki bütün bilgiler yanlıştır.", dict(kiz=True, giysi=PAL[5], sac=0)), ("Ozan", "İnternetle bilgiye kolayca ulaşabiliriz ama bilgilerin doğruluğunu kontrol etmeliyiz.", dict(kiz=False, giysi=PAL[1], sac=1)), ("Nisa", "İnternet bilgiye ulaşmayı zorlaştırmıştır.", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(Q("Öğretmen, \"İnternet bilgiye ulaşmayı kolaylaştırmıştır ancak her bilgi doğru değildir.\" cümlesini öğrencilerin kendi sözcükleriyle yeniden ifade etmesini istemiştir. Görselde üç öğrencinin cümlesi verilmiştir.\n\nHangi öğrenci cümleyi anlamını değiştirmeden ifade etmiştir?",
           ["Ozan", "Ece", "Nisa", "Ece ve Nisa"], "A", "kolay", "Tip3k", "görselli + yeniden ifade", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Yeniden ifade, cümlenin her iki yargısını da korumalıdır.", "Ozan, hem bilgiye ulaşmanın kolaylaştığını hem de bilgilerin doğrulanması gerektiğini söylemiştir. Cevap A.",
           {"B": "\"Bütün bilgiler yanlıştır\" bir abartmadır.", "C": "Nisa'nın cümlesi öğretmenin cümlesiyle çelişir.", "D": "İki öğrenci de anlamı değiştirmiştir."}, cizim=cz("konuşma balonları", "Cümleler", "kod (svg)")))

S.append(Q("Bir akıllı telefonun parçaları farklı ülkelerdeki fabrikalarda üretilmekte, ardından başka bir ülkede birleştirilmektedir.\n\nParçaları üreten ülkelerden birindeki fabrikalar bir süre kapanırsa aşağıdakilerden hangisi beklenir?",
           ["Telefonun üretimi gecikebilir ve bu durum başka ülkelerdeki satışları da etkileyebilir.", "Telefon üretimi hiç etkilenmez.", "Telefonlar daha hızlı üretilir.", "Yalnızca fabrikanın bulunduğu ülkedeki insanlar etkilenir."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Küreselleşme ülkeleri ekonomik olarak birbirine bağımlı hâle getirir.", "Parçalardan biri üretilemezse telefon birleştirilemez; üretim gecikir ve başka ülkelerdeki satışlar da etkilenebilir. Cevap A.",
           {"B": "Eksik parça üretimi etkiler.", "C": "Parça eksikliği üretimi yavaşlatır.", "D": "Telefonlar birçok ülkede satıldığı için başka ülkeler de etkilenir."}))

S.append(Q("\"Bir köyde dokunan el halıları, internette açılan bir satış sayfası sayesinde farklı ülkelerdeki müşterilere satılmaya başlandı. Bunun üzerine köyde dokumacılığı bırakmış bazı aileler yeniden halı dokumaya başladı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Küreselleşme, uygun biçimde kullanıldığında yerel ürünlerin tanıtılmasına ve yaşatılmasına katkı sağlayabilir.", "Köydeki bütün aileler başka işlerini bırakıp yalnızca halı dokumacılığı yapmaya başlamıştır.", "Halıları en çok komşu ülkelerdeki müşteriler almış olabilir; çünkü satışlar internetten yapılmıştır.", "İnternetten yapılan satışlar, köydeki halı dokumacılığının tamamen unutulmasına yol açmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Küreselleşme yerel kültüre fırsat da sunabilir.", "Metne göre internetten satış sayesinde halılar dünyaya ulaşmış, bırakılan dokumacılık yeniden canlanmıştır. Cevap A.",
           {"B": "Metinde bazı ailelerden söz edilmektedir.", "C": "Metinde müşterilerin hangi ülkelerden olduğu belirtilmemiştir; bu ihtimal metne dayanmaz.", "D": "Metne göre dokumacılık yeniden canlanmıştır."}))

S.append(Q("Ulaşım ve iletişim teknolojileri sayesinde dünyanın, insanların birbirinden kolayca haberdar olduğu küçük bir köy gibi algılanmasını anlatan kavram aşağıdakilerden hangisidir?",
           ["Küresel köy", "Kırsal yerleşme", "Kentsel dönüşüm", "Köy enstitüsü"], "A", "orta", "Tip4a", "kavram", "metin", None, "c",
           "Küresel köy benzetmesi dünyanın birbirine bağlandığını anlatır.", "Dünyanın iletişim ve ulaşım sayesinde küçük bir köy gibi algılanmasına küresel köy denir. Cevap A.",
           {"B": "Kırsal yerleşme, köy gibi kırsal alanlardaki yerleşmedir.", "C": "Kentsel dönüşüm, şehirlerdeki yapıların yenilenmesidir.", "D": "Köy enstitüleri, Cumhuriyet döneminde öğretmen yetiştiren okullardır."}))

G[f"{T}_13"] = sutun_grafik("Bir okulda yabancı dil kurslarına katılan öğrenciler", ["İngilizce", "Almanca", "Arapça", "Japonca"], [45, 20, 15, 10], eksen="Öğrenci sayısı", ymax=50, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir okulda yabancı dil kurslarına katılan öğrenci sayıları gösterilmiştir.\n\nİngilizce kursuna katılan öğrenci sayısı ile diğer üç kursa katılan öğrencilerin toplamı arasındaki fark kaçtır?",
           ["0", "5", "25", "35"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Önce diğer kursların toplamı bulunur, sonra fark alınır.", "Diğer üç kurs: 20 + 15 + 10 = 45. İngilizce de 45'tir. Fark 45 − 45 = 0. Cevap A.",
           {"B": "Arapça ile Japonca arasındaki farktır.", "C": "İngilizce ile Almanca arasındaki farktır.", "D": "İngilizce ile Japonca arasındaki farktır."}, cizim=cz("sütun grafik", "Dil kursları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Dizi bir ülkede çekilir"), ("2", "Yayın hakkı satılır"), ("3", "?"), ("4", "Türkiye'de yayınlanır")], yon='yatay')
S.append(Q("Görseldeki akışta, yabancı bir dizinin Türkiye'deki bir televizyon kanalında yayınlanma süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Türkçe seslendirme ya da altyazı hazırlanır", "Dizinin çekimleri durdurulur", "Yayın hakkı geri alınır", "Dizinin bütün bölümleri silinir"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Yabancı dildeki yapımlar izleyicinin anlayacağı biçime dönüştürülür.", "Yayın hakkı alınan dizi, Türk izleyicilerin anlayabilmesi için seslendirilir ya da altyazı eklenir, sonra yayınlanır. Cevap A.",
           {"B": "Dizi zaten çekilmiştir.", "C": "Yayın hakkı geri alınırsa dizi yayınlanamaz.", "D": "Silinen bölümler yayınlanamaz."}, cizim=cz("akış", "Dizi yayını", "kod (svg)")))

anahtar_s(S, 3724, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
