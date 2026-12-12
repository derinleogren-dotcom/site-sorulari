from s7_2_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = v01()
S.append(Q("Haritada İstanbul'dan dünyanın farklı şehirlerine uzanan hava ve deniz yolu bağlantıları gösterilmiştir. Çizgiler yalnızca bağlantıyı gösterir, gerçek güzergâhı yansıtmaz.\n\nBu harita küreselleşmenin hangi özelliğini en iyi yansıtır?",
           ["Ulaşım ağlarının gelişmesiyle uzak yerler arasındaki bağlantıların artması", "Ülkelerin birbirinden tamamen kopması", "Ulaşımın yalnızca kara yoluyla yapılması", "Şehirler arasındaki gerçek uzaklıkların kısalması"], "A", "kolay", "Tip2c", "harita + özellik", "harita", f"gorseller/{T}_01.svg", "a",
           "Ulaşım ağları küreselleşmenin temel araçlarındandır.", "Haritada İstanbul'dan farklı kıtalardaki şehirlere hava ve deniz yolu bağlantıları uzanmaktadır. Bu, uzak yerler arasındaki bağlantıların arttığını gösterir. Cevap A.",
           {"B": "Harita, ülkeler arasındaki bağlantıları göstermektedir.", "C": "Haritada hava ve deniz yolları vardır.", "D": "Şehirler arasındaki gerçek uzaklık değişmez; yalnızca ulaşım süresi kısalır."}, cizim=cz("harita", "Ulaşım ağları (V01)")))

G[f"{T}_02"] = v02()
S.append(Q("Görselde bir akıllı telefonun parçalarının dünyanın farklı yerlerinde üretildiği, bu parçaların tek bir telefonda birleştirildiği gösterilmiştir.\n\nBu durum aşağıdakilerden hangisiyle en iyi açıklanır?",
           ["Bir ürünün üretim sürecinin birçok ülkeye yayılması", "Telefonun tek bir ülkede baştan sona üretilmesi", "Ülkeler arasındaki ticaretin azalması", "Her ülkenin ihtiyacı olan her şeyi kendisinin üretmesi"], "A", "orta", "Tip2b", "görselli + açıklama", "harita", f"gorseller/{T}_02.svg", "a",
           "Küreselleşmeyle üretim zincirleri ülkeler arasına yayılmıştır.", "Telefonun parçaları farklı ülkelerde üretilip bir yerde birleştirilmektedir. Üretim süreci birçok ülkeye yayılmıştır. Cevap A.",
           {"B": "Parçalar farklı ülkelerde üretilmiştir.", "C": "Parçaların taşınması ticareti artırır.", "D": "Ülkeler parçaları birbirinden almaktadır."}, cizim=cz("harita + ürün", "Üretim zinciri (V02)")))

G[f"{T}_03"] = v03()
S.append(Q("Görselde 1 numaralı panelde geçmişte kullanılan bir haberleşme yolu, 2 numaralı panelde günümüzde yapılan görüntülü bir konuşma gösterilmiştir.\n\nGörseldeki değişimi anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Geçmişte uzaktaki biriyle haberleşmek uzun zaman alırken günümüzde anında görüntülü iletişim kurulabilmektedir.", "Günümüzde hiç kimse mektup yazmamaktadır.", "Geçmişte insanlar birbiriyle hiç haberleşemiyordu.", "Görüntülü konuşma mektuptan daha uzun sürede ulaşır."], "A", "orta", "Tip2d", "görselli + yeniden ifade", "resim", f"gorseller/{T}_03.svg", "c",
           "Yeniden ifade, görseldeki bilgiyi abartmadan ve değiştirmeden aktarmaktır.", "1. paneldeki mektup ve kum saati haberleşmenin uzun sürdüğünü, 2. paneldeki tablet anında görüntülü iletişimi gösterir. Cevap A.",
           {"B": "Görsel, mektubun hiç kullanılmadığını söylemez; bu bir abartmadır.", "C": "Geçmişte mektupla haberleşme yapılmaktaydı.", "D": "Görüntülü konuşma anında gerçekleşir."}, cizim=cz("önce/sonra", "İletişim (V03)")))

G[f"{T}_04"] = v05({0: "K", 1: "L", 2: "M", 3: "N"})
S.append(Q("Grafikte Türkiye'de internet erişimi olan hanelerin oranı (%) yıllara göre gösterilmiştir. (Değerler TÜİK verilerinden yuvarlanmıştır.)\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["İnternet erişimi olan hanelerin oranı 2010-2024 yılları arasında sürekli artmıştır.", "2024 yılında bütün hanelerde internet erişimi vardır.", "En büyük artış 2020-2024 yılları arasında olmuştur.", "2015 yılında hanelerin yarısından azında internet erişimi vardı."], "A", "orta", "Tip2a", "grafikli + yorum", "grafik", f"gorseller/{T}_04.svg", "a",
           "Çizgi grafik bir değişkenin zaman içindeki değişimini gösterir.", "Oran 2010'da yaklaşık %42, 2015'te %70, 2020'de %91, 2024'te %96'dır; her dönemde artmıştır. Cevap A.",
           {"B": "2024'teki oran %100 değil, yaklaşık %96'dır.", "C": "2020-2024 artışı yaklaşık 5 puandır; en büyük artış 2010-2015 arasındadır.", "D": "2015'te oran yaklaşık %70'tir; yarıdan fazladır."}, cizim=cz("çizgi grafik", "İnternet erişimi (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Alan", "Küreselleşmenin etkisi"], [["1", "Ekonomi", "Ülkeler arasındaki ticaret arttı."], ["2", "İletişim", "Bilgi daha hızlı yayılmaya başladı."], ["3", "Ulaşım", "Ülkeler arası seyahat süreleri uzadı."], ["4", "Kültür", "Farklı ülkelerin yemek ve müzikleri yaygınlaştı."]], genis=[50, 200, 600], ust="Merve'nin tablosu")
S.append(Q("Merve, küreselleşmenin farklı alanlardaki etkilerini tabloda göstermiştir. Ancak bir satırda hata yapmıştır.\n\nMerve hangi numaralı satırda hata yapmıştır?",
           ["3", "1", "2", "4"], "A", "kolay", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Ulaşım teknolojileri seyahat sürelerini kısaltmıştır.", "Küreselleşmeyle birlikte hızlı ulaşım araçları yaygınlaşmış, seyahat süreleri kısalmıştır. 3. satır hatalıdır. Cevap A.",
           {"B": "Küreselleşmeyle ticaret artmıştır.", "C": "Bilgi daha hızlı yayılmaktadır.", "D": "Farklı ülkelerin kültürel öğeleri yaygınlaşmıştır."}, cizim=cz("tablo", "Merve'nin tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. örnek", "Bir ülkede çekilen bir dizi aynı anda birçok ülkede izleniyor.", {}), ("2. örnek", "Bir şirketin fabrikaları beş farklı ülkede bulunuyor.", {}), ("3. örnek", "Bir ülkedeki orman yangınının dumanı komşu ülkelere ulaşıyor.", {})], sutun=1, baslik="Küreselleşmeden örnekler")
S.append(Q("Kartlarda küreselleşmenin etkilerine ilişkin üç örnek verilmiştir.\n\nBu örneklerden hangisi küreselleşmenin kültür alanındaki etkisini gösterir?",
           ["1. örnek", "2. örnek", "3. örnek", "2. ve 3. örnek"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "a",
           "Diziler, müzik ve yemek kültürel öğelerdir.", "Bir dizinin birçok ülkede izlenmesi kültürel öğelerin yayılmasıdır. Cevap A.",
           {"B": "Fabrikaların farklı ülkelerde olması ekonomiyle ilgilidir.", "C": "Dumanın komşu ülkelere ulaşması çevreyle ilgilidir.", "D": "Bu iki örnek kültürle ilgili değildir."}, cizim=cz("kartlar", "Örnekler", "kod (svg)")))

S.append(Q("Küreselleşmeyle ilgili şu ifadeler verilmiştir:\n\nI. Ulaşım ve iletişim teknolojilerindeki gelişmeler küreselleşmeyi hızlandırmıştır.\nII. Küreselleşmenin yalnızca olumlu etkileri vardır.\nIII. Küreselleşme ekonomi, kültür ve çevre gibi birçok alanı etkiler.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "II ve III", "I ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Küreselleşmenin olumlu ve olumsuz etkileri vardır.", "Teknolojik gelişmeler küreselleşmeyi hızlandırmıştır (I) ve küreselleşme birçok alanı etkiler (III). Çevre kirliliğinin yayılması gibi olumsuz etkileri de olduğu için II yanlıştır. Cevap D.",
           {"A": "III de doğrudur.", "B": "II yanlıştır.", "C": "II yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi küreselleşmenin insan hayatına etkilerinden biri değildir?",
           ["İnsanların yalnızca yaşadığı köyde üretilen ürünleri kullanabilmesi", "İnternet üzerinden başka bir ülkeden alışveriş yapılabilmesi", "Dünyanın farklı yerlerindeki olayların anında öğrenilebilmesi", "Bazı yabancı kelimelerin günlük konuşmaya girmesi"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Küreselleşme ürünlerin ve bilgilerin dünyaya yayılmasını sağlar.", "Küreselleşme insanların farklı yerlerde üretilen ürünlere ulaşmasını sağlar. Yalnızca köyde üretilenle yetinmek küreselleşmenin etkisi değildir. Cevap A.",
           {"B": "E-ticaret küreselleşmenin etkisidir.", "C": "Hızlı haber alma küreselleşmenin etkisidir.", "D": "Yabancı kelimelerin dile girmesi kültürel etkileşimin sonucudur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "Küreselleşme yalnızca büyük şirketleri etkiler; benim günlük hayatımla hiçbir ilgisi yoktur.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Kerem'in küreselleşmeyle ilgili düşüncesi verilmiştir. Kerem'in düşüncesi yanlıştır.\n\nKerem'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Kullandığımız telefon, izlediğimiz diziler ve yediğimiz bazı yiyecekler bile küreselleşmeyle ilgilidir.", "Küreselleşme yalnızca devletleri ilgilendirir.", "Küreselleşme yalnızca yetişkinlerin hayatını etkiler.", "Küreselleşme yalnızca başka ülkelerde yaşayanları etkiler."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Küreselleşme günlük hayatın içindedir.", "Telefonlar, diziler ve yiyecekler gibi günlük hayattaki pek çok şey küreselleşmeden etkilenir. Cevap A.",
           {"B": "Küreselleşme bireylerin hayatını da etkiler.", "C": "Çocuklar da küreselleşmeden etkilenir.", "D": "Küreselleşme bizim hayatımızı da etkiler."}, cizim=cz("konuşma balonu", "Kerem'in düşüncesi", "kod (svg)")))

S.append(Q("Günümüzde dünyanın bir ucunda yaşanan bir olay, internet ve uydu yayınları sayesinde kısa sürede her yerde duyulmaktadır.\n\nİnternet ve uydu teknolojileri hiç gelişmeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Dünyanın farklı yerlerindeki olaylardan haberdar olmak daha uzun sürerdi.", "Haberler daha hızlı yayılırdı.", "İnsanlar uzak ülkelerdeki olayları anında izlerdi.", "Uzak ülkelerle iletişim daha kolay olurdu."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "İletişim teknolojileri haberin yayılma hızını belirler.", "Bu teknolojiler olmasaydı haberler daha yavaş yollarla ulaşır, olaylardan haberdar olmak daha uzun sürerdi. Cevap A.",
           {"B": "Haberlerin yayılması yavaşlardı.", "C": "Anında izlemek bu teknolojilerle mümkündür.", "D": "İletişim zorlaşırdı."}))

S.append(Q("\"Bir ülkede ortaya çıkan bir salgın, uçak yolculuklarının yaygın olması nedeniyle kısa sürede birçok ülkeye yayıldı. Ülkeler, aşı ve ilaç geliştirmek için bilim insanlarının çalışmalarını birbiriyle paylaştı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Küreselleşme, sorunların hızla yayılmasına yol açabildiği gibi bu sorunların çözümü için iş birliğini de kolaylaştırabilir.", "Uçak yolculukları tamamen yasaklanırsa hiçbir hastalık bir daha yayılmaz; metin bunu açıkça önermektedir.", "Salgın en çok uçakla seyahat eden kişilerin yaşadığı ülkelerde görülmüş olabilir; çünkü uçak yolculukları yaygındır.", "Ülkeler bilgi paylaşmamış, her ülke aşı ve ilacı yalnızca kendi bilim insanlarıyla geliştirmiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Küreselleşmenin hem olumsuz hem olumlu yüzü vardır.", "Metin, salgının uçak yolculuklarıyla hızla yayıldığını ve ülkelerin çözüm için bilgi paylaştığını anlatır. Küreselleşme hem sorunun yayılmasına hem çözüm için iş birliğine katkı sağlamıştır. Cevap A.",
           {"B": "Metinde böyle bir öneri yoktur.", "C": "Metinde salgının en çok hangi ülkelerde görüldüğüne dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre ülkeler çalışmalarını paylaşmıştır."}))

S.append(Q("Farklı toplumların birbirinin dil, yemek, giyim ve müzik gibi kültürel öğelerinden etkilenmesine ne ad verilir?",
           ["Kültürel etkileşim", "Kentleşme", "Nüfus artışı", "Sanayileşme"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Kültürel etkileşim karşılıklı etkilenmedir.", "Toplumların birbirinin kültürel öğelerinden etkilenmesi kültürel etkileşimdir. Cevap A.",
           {"B": "Kentleşme, kent nüfusunun artmasıdır.", "C": "Nüfus artışı, insan sayısının çoğalmasıdır.", "D": "Sanayileşme, üretimde makinelerin yaygınlaşmasıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir ailenin internetten yaptığı alışveriş sayısı", ["2021", "2022", "2023", "2024"], [8, 14, 20, 26], eksen="Alışveriş sayısı", ymax=30, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir ailenin yıllara göre internetten yaptığı alışveriş sayısı gösterilmiştir.\n\n2024 yılında yapılan alışveriş sayısı 2021 yılına göre kaç artmıştır?",
           ["18", "26", "12", "6"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Artış, son değerden ilk değerin çıkarılmasıyla bulunur.", "2024'te 26, 2021'de 8 alışveriş yapılmıştır. 26 − 8 = 18. Cevap A.",
           {"B": "2024 yılının değeridir.", "C": "2022'den 2024'e olan artıştır.", "D": "Bir yıldan ötekine olan artıştır."}, cizim=cz("sütun grafik", "İnternet alışverişi", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Öğretmen dersi hazırlar"), ("2", "?"), ("3", "Öğrenciler evden bağlanır"), ("4", "Ders kaydı paylaşılır")], yon='yatay')
S.append(Q("Görseldeki akışta, internet üzerinden yapılan bir dersin adımları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ders bağlantısı öğrencilere gönderilir", "Ders kaydı silinir", "Öğrenciler okula gelir", "Ders iptal edilir"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Öğrencilerin bağlanabilmesi için önce bağlantı paylaşılmalıdır.", "Ders hazırlandıktan sonra öğrencilere bağlantı gönderilmeli, öğrenciler bu bağlantıyla evden derse katılmalıdır. Cevap A.",
           {"B": "Kayıt dersten sonra paylaşılacaktır.", "C": "Öğrenciler dersi evden izlemektedir.", "D": "İptal edilen derse bağlanılamaz."}, cizim=cz("akış", "Çevrim içi ders", "kod (svg)")))

anahtar_s(S, 3721, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
