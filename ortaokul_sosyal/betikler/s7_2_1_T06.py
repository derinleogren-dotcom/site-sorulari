from s7_2_1_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = v05({0: "K", 1: "L", 2: "M", 3: "N"})
S.append(Q("Grafikte Türkiye'de internet erişimi olan hanelerin oranı (%) yıllara göre gösterilmiştir. (Değerler TÜİK verilerinden yuvarlanmıştır.)\n\nGrafikle ilgili aşağıdaki ifadelerden hangisi doğrudur?",
           ["2010-2015 arasındaki artış, 2020-2024 arasındaki artıştan fazladır.", "2024 yılında hanelerin tamamında internet erişimi vardır.", "İnternet erişimi olan hanelerin oranı 2020'den sonra azalmıştır.", "2010 yılında hanelerin yarısından fazlasında internet erişimi vardı."], "A", "orta", "Tip3e", "grafikli + karşılaştırma", "grafik", f"gorseller/{T}_01.svg", "a",
           "Artış miktarları karşılaştırılarak değişimin hızı yorumlanır.", "2010-2015 arasında oran yaklaşık 42'den 70'e (28 puan), 2020-2024 arasında 91'den 96'ya (5 puan) çıkmıştır. Cevap A.",
           {"B": "2024'te oran yaklaşık %96'dır.", "C": "Oran 2020'den sonra da artmıştır.", "D": "2010'da oran yaklaşık %42'dir; yarıdan azdır."}, cizim=cz("çizgi grafik", "İnternet erişimi (V05)")))

G[f"{T}_02"] = v07()
S.append(Q("Kartlardaki 1, 2 ve 3 numaralı yiyecekler (pizza, sandviç, külah dondurma) dünyanın birçok ülkesinde hazır yiyecek olarak yaygın biçimde tüketilen yiyecekleri; 4, 5 ve 6 numaralılar (ekmek, sebze yemeği, çay) Türk sofralarında geleneksel olarak sık yer alan yiyecek ve içecekleri temsil etmektedir. Bir öğrenci kartlara bakarak \"Küreselleşmeyle Türk mutfağı tamamen değişti.\" demiştir.\n\nBu yorumu kartlardaki bilgilere uygun biçimde düzelten ifade aşağıdakilerden hangisidir?",
           ["Farklı mutfakların yiyecekleri yaygınlaşmış olsa da ekmek ve çay gibi geleneksel öğeler sofralarımızda yer almaya devam etmektedir.", "Türk mutfağında artık hiçbir geleneksel yiyecek kalmamıştır.", "Pizza ve sandviç Türk mutfağının geleneksel yemekleridir.", "Küreselleşme mutfak kültürünü hiç etkilememiştir."], "A", "orta", "Tip2c", "görselli + düzeltme", "kart", f"gorseller/{T}_02.svg", "c",
           "Değişim yorumlanırken süreklilik de gözetilmelidir.", "Kartlarda hem yaygınlaşan yiyecekler hem de geleneksel yiyecek ve içecekler vardır. Değişim olmuş ama gelenek sürmektedir. Cevap A.",
           {"B": "Kartlarda geleneksel yiyecekler de vardır.", "C": "Pizza ve sandviç küreselleşmeyle yaygınlaşmış yiyeceklerdir.", "D": "Kartlar küreselleşmenin mutfağı etkilediğini de gösterir."}, cizim=cz("kartlar", "Yiyecekler (V07)")))

G[f"{T}_03"] = v10()
S.append(Q("Görselde Can, evinde tabletten çevrim içi bir derse katılmaktadır.\n\nGörseldeki uygulamanın bir olumlu ve bir olumsuz yönü aşağıdakilerin hangisinde birlikte doğru verilmiştir?",
           ["Olumlu: Farklı yerlerden derse katılmayı sağlar. Olumsuz: İnternet bağlantısı olmayan öğrenciler derse katılmakta zorlanabilir.", "Olumlu: Öğretmene hiç gerek kalmaz. Olumsuz: Derste kitap kullanılır.", "Olumlu: Arkadaşlarla bahçede oyun oynanır. Olumsuz: Derste ekran kullanılır.", "Olumlu: Ders hiçbir zaman kaydedilmez. Olumsuz: Ders evden izlenir."], "A", "orta", "Tip3j", "görselli + değerlendirme", "resim", f"gorseller/{T}_03.svg", "a",
           "Değişimin olumlu ve olumsuz yönleri birlikte incelenir.", "Çevrim içi ders farklı yerlerden katılmayı sağlar; ancak internet bağlantısı olmayan öğrenciler için zorluk yaratabilir. Cevap A.",
           {"B": "Ekranda öğretmen de vardır; kitap kullanmak olumsuz bir yön değildir.", "C": "Çevrim içi derste bahçede oyun oynanmaz.", "D": "Derslerin kaydedilebilmesi bir imkândır; evden izlemek tek başına olumsuz değildir."}, cizim=cz("sahne", "Çevrim içi ders (V10)")))

G[f"{T}_04"] = v12()
S.append(Q("Kartlarda küreselleşmeyle ilgili bazı simgeler numaralandırılmıştır.\n\nKartlardaki simgelerden hangileri küreselleşmenin ulaşım ve taşımacılık alanındaki etkisini gösterir?",
           ["1 ve 6", "2 ve 5", "3 ve 4", "1 ve 3"], "A", "kolay", "Tip2d", "görselli + sınıflama", "kart", f"gorseller/{T}_04.svg", "b",
           "Uçak ve gemi ulaşım ve taşımacılık araçlarıdır.", "1 numaralı kartta uçak, 6 numaralı kartta konteyner gemisi vardır. İkisi de ulaşım ve taşımacılık araçlarıdır. Cevap A.",
           {"B": "Telefon ve e-kitap iletişim ve bilgiyle ilgilidir.", "C": "Fabrika ve abur cubur ulaşımla ilgili değildir.", "D": "Fabrika (3) ulaşım aracı değildir."}, cizim=cz("sınıflama", "Simgeler (V12)")))

G[f"{T}_05"] = tablo_svg(["Haberleri takip ettiği yer", "Kişi sayısı"], [["İnternet", "24"], ["Televizyon", "10"], ["Gazete", "6"], ["Toplam", "40"]], genis=[420, 260], ust="Anket sonuçları")
S.append(Q("Tabloda bir mahallede 40 kişiyle yapılan bir anketin sonuçları verilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden ifade eden cümle aşağıdakilerden hangisidir?",
           ["Ankete katılanların yarısından fazlası haberleri internetten takip etmektedir.", "Ankete katılanların çoğu haberleri gazeteden takip etmektedir.", "Haberleri televizyondan takip edenler, internetten takip edenlerden fazladır.", "Ankete katılanların hiçbiri gazete okumamaktadır."], "A", "orta", "Tip5d", "tablolu + yeniden ifade", "tablo", f"gorseller/{T}_05.svg", "c",
           "Tablodaki sayılar sözel ifadeye doğru aktarılmalıdır.", "40 kişinin 24'ü haberleri internetten takip etmektedir; 24, 40'ın yarısı olan 20'den fazladır. Cevap A.",
           {"B": "Gazeteden takip eden 6 kişidir; çoğunluk değildir.", "C": "Televizyon 10, internet 24 kişidir.", "D": "6 kişi haberleri gazeteden takip etmektedir."}, cizim=cz("tablo", "Anket", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kart", "Ülkeler arasındaki etkileşimin artarak dünyanın birbirine daha bağlı hâle gelmesi", {}), ("2. kart", "Kırsal alanlardan kentlere doğru yaşanan nüfus hareketi", {}), ("3. kart", "Üretimde el emeği yerine makinelerin kullanılmaya başlanması", {})], sutun=1, baslik="Kavram açıklamaları")
S.append(Q("Kartlarda üç farklı kavramın açıklaması verilmiştir.\n\nHangi kart küreselleşme kavramını doğru açıklamaktadır?",
           ["1. kart", "2. kart", "3. kart", "1. ve 3. kart"], "A", "kolay", "Tip4d", "görselli + kavram ayırt etme", "kart", f"gorseller/{T}_06.svg", "a",
           "Küreselleşme dünyanın birbirine bağlanmasıdır.", "Ülkeler arasındaki etkileşimin artarak dünyanın birbirine bağlanması küreselleşmedir. 2. kart göçü, 3. kart sanayileşmeyi açıklar. Cevap A.",
           {"B": "2. kart göçü açıklar.", "C": "3. kart sanayileşmeyi açıklar.", "D": "3. kart sanayileşmeyi açıklar."}, cizim=cz("kartlar", "Kavramlar", "kod (svg)")))

S.append(Q("Aşağıdakilerden hangileri küreselleşmenin kültür alanındaki etkilerine örnektir?\n\nI. Türk dizilerinin yurt dışında izlenmesiyle Türk kültürünün tanınması\nII. Farklı ülkelerin müziklerine ulaşmanın kolaylaşması\nIII. Bazı yabancı kelimelerin günlük konuşmaya girmesi",
           ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "A", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Dizi, müzik ve dil kültürün öğeleridir.", "Dizilerin yurt dışında izlenmesi (I), farklı müziklere ulaşma (II) ve yabancı kelimelerin dile girmesi (III) kültür alanındaki etkilerdir. Cevap A.",
           {"B": "II ve III de kültürel etkilerdir.", "C": "III de kültürel bir etkidir.", "D": "I de kültürel bir etkidir."}))

S.append(Q("Aşağıdakilerden hangisi internet ve sosyal medyayı bilinçli kullanmaya yönelik bir davranış değildir?",
           ["Kaynağı belli olmayan haberleri hemen paylaşmak", "Kişisel bilgilerini tanımadığı kişilerle paylaşmamak", "Ekran karşısında geçirdiği süreyi sınırlamak", "Okuduğu bilgiyi farklı kaynaklardan doğrulamak"], "A", "kolay", "Tip3a", "olumsuz + değerlendirme", "metin", None, "a",
           "Bilinçli kullanıcı bilgiyi paylaşmadan önce doğrular.", "Kaynağı belli olmayan haberleri paylaşmak yanlış bilginin yayılmasına yol açar. Cevap A.",
           {"B": "Kişisel bilgileri korumak bilinçli bir davranıştır.", "C": "Ekran süresini sınırlamak sağlığı korur.", "D": "Bilgiyi doğrulamak bilinçli bir davranıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Efe", "Bir ülkenin fabrikasından çıkan duman yalnızca o ülkenin sorunudur; diğer ülkeleri ilgilendirmez.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde Efe'nin hava kirliliğiyle ilgili düşüncesi verilmiştir. Efe'nin düşüncesi yanlıştır.\n\nEfe'nin düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Duman rüzgârla sınırları aşıp başka ülkelere ulaşabilir; bu nedenle hava kirliliği ülkelerin birlikte çözmesi gereken bir sorundur.", "Hava kirliliği yalnızca fabrika çalışanlarını ilgilendirir.", "Fabrika dumanı hiçbir zaman zarar vermez.", "Hava kirliliği yalnızca köylerde görülür."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Çevre sorunları sınır tanımaz.", "Rüzgâr dumanı başka ülkelere taşıyabilir. Hava kirliliği küresel bir sorundur ve iş birliği gerektirir. Cevap A.",
           {"B": "Kirlilik çevredeki herkesi etkiler.", "C": "Fabrika dumanı sağlığa ve çevreye zarar verebilir.", "D": "Hava kirliliği şehirlerde de görülür."}, cizim=cz("konuşma balonu", "Efe'nin düşüncesi", "kod (svg)")))

S.append(Q("Son yıllarda internet bağlantısının yaygınlaşması ve hızlanmasıyla alışveriş, eğitim ve bankacılık gibi pek çok işlem evden yapılabilir hâle gelmiştir.\n\nGelecekte internet daha da yaygınlaşır ve hızlanırsa aşağıdakilerden hangisi beklenir?",
           ["Bilgiye ve hizmetlere uzaktan ulaşma imkânları daha da artar.", "İnsanlar internetten hiç yararlanmaz.", "Uzaktan yapılan işlemler azalır.", "Bilgiye ulaşmak zorlaşır."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Mevcut eğilimler gelecekle ilgili varsayım için dayanak olur.", "İnternet yaygınlaştıkça uzaktan yapılan işlemler artmıştır. Bu eğilim sürerse bilgiye ve hizmetlere uzaktan ulaşma imkânları daha da artar. Cevap A.",
           {"B": "Eğilim internet kullanımının arttığını gösterir.", "C": "Uzaktan işlemler artmaktadır.", "D": "İnternet bilgiye ulaşmayı kolaylaştırır."}))

S.append(Q("\"Yurt dışında yaşayan bazı Türk aileler, çocuklarına Türkçe öğretmek için onları hafta sonu kurslarına göndermekte, bayramlarda geleneksel yemekler yapmaktadır. Bu aileler bulundukları ülkenin dilini de öğrenmekte ve o ülkenin kültürüyle etkileşim içinde yaşamaktadır.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["İnsanlar farklı kültürlerle etkileşim içinde yaşarken kendi kültürlerini de korumaya çalışabilir.", "Bu aileler bulundukları ülkenin dilini öğrenmeyi kesinlikle reddetmiş ve yalnızca Türkçe konuşmuştur.", "Bu ailelerin çocukları Türkçeyi bulundukları ülkenin dilinden daha iyi konuşuyor olabilir; çünkü kursa gitmektedirler.", "Yurt dışında yaşayan aileler bayramları kutlamayı ve geleneksel yemek yapmayı tamamen bırakmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Kültürel etkileşim ve kültürü koruma bir arada olabilir.", "Metne göre aileler hem bulundukları ülkenin dilini öğrenip kültürüyle etkileşmekte hem de Türkçeyi ve gelenekleri yaşatmaktadır. Cevap A.",
           {"B": "Metne göre aileler bulundukları ülkenin dilini de öğrenmektedir.", "C": "Metinde çocukların hangi dili daha iyi konuştuğuna dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre aileler bayramlarda geleneksel yemekler yapmaktadır."}))

S.append(Q("Bir ülkenin başka ülkelerle yaptığı mal ve hizmet alışverişine ne ad verilir?",
           ["Dış ticaret", "Tasarruf", "İç göç", "Tarım"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Dış ticaret küreselleşmenin ekonomik boyutudur.", "Ülkeler arasındaki mal ve hizmet alışverişi dış ticarettir. Cevap A.",
           {"B": "Tasarruf, kaynakları dikkatli kullanmaktır.", "C": "İç göç, ülke içindeki nüfus hareketidir.", "D": "Tarım, bitkisel ve hayvansal üretimdir."}))

G[f"{T}_13"] = sutun_grafik("Okulun çevrim içi kütüphanesinden ödünç alınan e-kitaplar", ["Eylül", "Ekim", "Kasım", "Aralık"], [30, 45, 60, 75], eksen="E-kitap sayısı", ymax=80, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir okulun çevrim içi kütüphanesinden aylara göre ödünç alınan e-kitap sayıları gösterilmiştir. E-kitap sayısı her ay bir önceki aya göre aynı miktarda artmıştır.\n\nBu artış aynı biçimde sürerse Ocak ayında kaç e-kitap ödünç alınır?",
           ["90", "75", "100", "105"], "A", "orta", "Tip5a", "grafikli + tahmin", "grafik", f"gorseller/{T}_13.svg", "b",
           "Düzenli artış sonraki değeri tahmin etmeyi sağlar.", "E-kitap sayısı her ay 15 artmıştır. 75 + 15 = 90. Cevap A.",
           {"B": "Aralık ayının değeridir.", "C": "Artış 25 olarak alınmıştır.", "D": "Artış 30 olarak alınmıştır."}, cizim=cz("sütun grafik", "E-kitaplar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Sorun birçok ülkeyi etkiler"), ("2", "Bilim insanları veri toplar"), ("3", "?"), ("4", "Ortak kararlar uygulanır")], yon='yatay')
S.append(Q("Görseldeki akışta, iklim değişikliği gibi küresel bir sorunla mücadele sürecinin adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ülkeler toplantılarda çözüm önerilerini tartışır", "Her ülke sorunu görmezden gelir", "Toplanan veriler gizlenir", "Bilimsel çalışmalar durdurulur"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Küresel sorunlar ortak kararlarla çözülür.", "Veriler toplandıktan sonra ülkeler bir araya gelip çözüm önerilerini tartışmalı, ardından ortak kararları uygulamalıdır. Cevap A.",
           {"B": "Görmezden gelinen sorun çözülemez.", "C": "Gizlenen verilerle ortak karar alınamaz.", "D": "Çalışmalar durursa çözüm üretilemez."}, cizim=cz("akış", "Küresel sorun", "kod (svg)")))

anahtar_s(S, 3726, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
