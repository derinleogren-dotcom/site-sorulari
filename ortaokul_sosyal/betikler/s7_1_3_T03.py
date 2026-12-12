from s7_1_3_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V08")
S.append(Q("Görselde bir millî bayram gününde evlerin ve apartman dairelerinin balkonlarına asılan bayraklar gösterilmiştir.\n\nBu davranış Türk toplumunun hangi özelliğini en iyi yansıtır?",
           ["Millî değerlere bağlılığını ve ortak duygularını paylaşmasını", "Komşular arasında yarışma isteğini", "Evleri yalnızca süsleme alışkanlığını", "Bayrak satışını artırma amacını"], "A", "kolay", "Tip2a", "görselli + tutum", "resim", f"gorseller/{T}_01.svg", "d",
           "Millî günlerde bayrak asmak ortak duyguların ifadesidir.", "Millî bayramlarda bayrak asmak, toplumun millî değerlere bağlılığını ve aynı sevinci paylaştığını gösterir. Cevap A.",
           {"B": "Bayrak asmak bir yarışma değil, ortak bir duygunun ifadesidir.", "C": "Bayrak asmanın anlamı süslemenin ötesindedir.", "D": "Davranışın amacı ticari değildir."}, cizim=cz("sahne", "Bayraklı evler (V08)")))

G[f"{T}_02"] = v09()
S.append(Q("Grafikte bir okulun 7. sınıf şubelerinin deprem bölgesine gönderilmek üzere topladığı koli sayıları gösterilmiştir.\n\nBu şubeler toplam kaç koli toplamıştır?",
           ["84", "72", "90", "30"], "A", "orta", "Tip2b", "grafikli + işlem", "grafik", f"gorseller/{T}_02.svg", "b",
           "Grafik okunurken her sütunun değeri eksenden belirlenir.", "7-A 18, 7-B 24, 7-C 30, 7-D 12 koli toplamıştır. 18 + 24 + 30 + 12 = 84. Cevap A.",
           {"B": "7-D'nin kolileri eklenmemiştir (18 + 24 + 30).", "C": "Sütunlardan biri yanlış okunmuştur.", "D": "Yalnızca 7-C'nin koli sayısıdır."}, cizim=cz("sütun grafik", "Koliler (V09)")))

G[f"{T}_03"] = v11()
S.append(Q("Görselde Emre, Elif ve bir itfaiye eri, yangında zarar gören ağaçların kesildiği ve yalnızca kütüklerinin kaldığı bir alanda fidan dikmektedir.\n\nBu çalışma, aşağıdaki sorunlardan hangisine karşı gösterilen bir tutumdur?",
           ["Orman yangınlarıyla yeşil alanların yok olması", "Salgın hastalıkların yayılması", "Depremde binaların yıkılması", "Kıyılarda deniz suyunun kirlenmesi"], "A", "kolay", "Tip5c", "görselli + ilişkilendirme", "resim", f"gorseller/{T}_03.svg", "b",
           "Fidan dikmek, yanan ormanları yeniden kazanmaya yöneliktir.", "Kesilen ağaçların kütükleri bu alanda yangın çıktığını gösterir. Fidan dikmek yanan ormanı yeniden yeşertmeye yöneliktir. Cevap A.",
           {"B": "Görselde salgınla ilgili bir öğe yoktur.", "C": "Görselde yıkılmış bina yoktur.", "D": "Görselde deniz ya da kıyı yoktur."}, cizim=cz("sahne", "Fidan dikimi (V11)")))

G[f"{T}_04"] = v12()
S.append(Q("Görseldeki kavram haritasında ortadaki bayrak millî birliği simgelemektedir. Çevredeki kutularda bu birliği güçlendiren tutumlar simgelerle gösterilmiştir. Bir kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılabilir?",
           ["Orman yangınlarından sonra fidan dikmek", "Toplu taşımada yer kapmak için yarışmak", "Ortak kullanım alanlarına zarar vermek", "Yalnızca kendi ihtiyaçlarını düşünmek"], "A", "orta", "Tip2c", "görselli + tamamlama", "şema", f"gorseller/{T}_04.svg", "b",
           "Ortak sorunlar için birlikte çalışmak millî birliği güçlendirir.", "Kumbara (bağış), kağnı (orduya destek) ve koli (afet yardımı), toplumun ortak sorunlar karşısında birlikte hareket ettiğini gösterir. Fidan dikmek de böyle bir tutumdur. Cevap A.",
           {"B": "Yer kapmak için yarışmak birliği güçlendirmez.", "C": "Ortak alanlara zarar vermek topluma zarar verir.", "D": "Yalnızca kendini düşünmek dayanışmaya aykırıdır."}, cizim=cz("kavram haritası", "Millî birlik (V12)")))

G[f"{T}_05"] = tablo_svg(["Olay", "Yıl"], [["Kıbrıs Barış Harekâtı", "1974"], ["Çanakkale Savaşı", "1915"], ["Marmara Depremi", "1999"], ["Tekâlif-i Milliye Emirleri", "1921"]], genis=[520, 200], ust="Olaylar ve yılları")
S.append(Q("Tabloda Türk toplumunun birlik ve dayanışma gösterdiği bazı olaylar yıllarıyla birlikte karışık olarak verilmiştir.\n\nBu olayların eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?",
           ["Çanakkale Savaşı, Tekâlif-i Milliye Emirleri, Kıbrıs Barış Harekâtı, Marmara Depremi", "Tekâlif-i Milliye Emirleri, Çanakkale Savaşı, Kıbrıs Barış Harekâtı, Marmara Depremi", "Çanakkale Savaşı, Kıbrıs Barış Harekâtı, Tekâlif-i Milliye Emirleri, Marmara Depremi", "Marmara Depremi, Kıbrıs Barış Harekâtı, Tekâlif-i Milliye Emirleri, Çanakkale Savaşı"], "A", "orta", "Tip5d", "tablolu + kronoloji", "tablo", f"gorseller/{T}_05.svg", "c",
           "Kronolojik sıra yıllara bakılarak belirlenir.", "1915 (Çanakkale Savaşı), 1921 (Tekâlif-i Milliye), 1974 (Kıbrıs Barış Harekâtı), 1999 (Marmara Depremi). Cevap A.",
           {"B": "1921, 1915'ten sonradır.", "C": "1974, 1921'den sonradır.", "D": "Bu sıralama yeniden eskiye doğrudur."}, cizim=cz("tablo", "Olaylar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Kampanya 1", "Deprem bölgesindeki okullara kitap ve kırtasiye gönderelim.", {}), ("Kampanya 2", "Okul bahçesine fidan dikelim.", {}), ("Kampanya 3", "Millî bayram için okul panosunu süsleyelim.", {})], sutun=1, baslik="Öğrenci meclisine gelen öneriler")
S.append(Q("Kartlarda bir okulun öğrenci meclisine gelen üç kampanya önerisi verilmiştir. Meclisin amacı, afetten etkilenen öğrencilerin eğitimlerine destek olmaktır.\n\nMeclis bu amaca göre hangi kampanyayı seçmelidir?",
           ["Kampanya 1", "Kampanya 2", "Kampanya 3", "Kampanya 2 ve 3"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "ç",
           "Kitap ve kırtasiye eğitime doğrudan destektir.", "Deprem bölgesindeki okullara kitap ve kırtasiye göndermek, afetten etkilenen öğrencilerin eğitimine doğrudan destek olur. Cevap A.",
           {"B": "Fidan dikmek çevreye yöneliktir.", "C": "Pano süslemek millî bayram hazırlığıdır.", "D": "İki kampanya da meclisin amacına uygun değildir."}, cizim=cz("kartlar", "Kampanya önerileri", "kod (svg)")))

S.append(Q("Türk toplumunun millî meselelerde gösterdiği dayanışmanın sonuçlarıyla ilgili şu ifadeler verilmiştir:\n\nI. Toplumsal birliktelik güçlenir.\nII. Zor zamanların etkileri daha kolay atlatılır.\nIII. Toplumdaki bütün farklılıklar tamamen ortadan kalkar.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "d",
           "Dayanışma birlikteliği güçlendirir ama farklılıkları yok etmez.", "Dayanışma birlikteliği güçlendirir (I) ve zor zamanların daha kolay atlatılmasını sağlar (II). Ancak toplumdaki farklılıkları ortadan kaldırmaz; farklılıklar birlikte yaşamın zenginliğidir (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi Kurtuluş Savaşı yıllarında halkın orduya destek olmak için yaptıklarından biri değildir?",
           ["Türk Tayyare Cemiyeti'nin bağış kampanyasıyla ordu için uçak alması", "Kağnılarla cepheye cephane taşıması", "Tekâlif-i Milliye Emirleri ile elindeki malların bir kısmını orduya vermesi", "Cephedeki askerler için çorap ve çamaşır dikmesi"], "A", "zor", "Tip3a", "olumsuz + kronoloji", "metin", None, "b",
           "Türk Tayyare Cemiyeti 1925'te, savaştan sonra kurulmuştur.", "Kurtuluş Savaşı 1919-1922 yılları arasında yapılmıştır. Türk Tayyare Cemiyeti ise 1925'te kurulmuştur; bu nedenle onun bağış kampanyası Kurtuluş Savaşı yıllarına ait değildir. Cevap A.",
           {"B": "Kağnılarla cephane taşınması Kurtuluş Savaşı yıllarına aittir.", "C": "Tekâlif-i Milliye Emirleri 1921'de yayımlanmıştır.", "D": "Halk cephedeki askerler için giysi hazırlamıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Arda", "Kıbrıs, Türkiye'den çok uzakta olduğu için Kıbrıs meselesi Türk toplumunu hiç ilgilendirmez.", dict(kiz=False, giysi=PAL[3], sac=2))])
S.append(Q("Görselde Arda'nın Kıbrıs meselesiyle ilgili düşüncesi verilmiştir. Arda'nın düşüncesi yanlıştır.\n\nArda'nın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Kıbrıs Anadolu'ya çok yakındır ve adada Türkler yaşamaktadır; bu nedenle Kıbrıs Türk toplumu için millî bir meseledir.", "Kıbrıs Karadeniz'de olduğu için Türkiye'yi ilgilendirir.", "Kıbrıs meselesi yalnızca adada yaşayanları ilgilendirir.", "Kıbrıs meselesi yalnızca ekonomik bir konudur."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Kıbrıs, konumu ve adadaki Türk varlığı nedeniyle millî bir meseledir.", "Kıbrıs, Anadolu'nun güney kıyılarına çok yakındır ve adada Kıbrıs Türkleri yaşamaktadır. Bu nedenle Türk toplumu Kıbrıs'ı millî bir mesele olarak görür. Cevap A.",
           {"B": "Kıbrıs Akdeniz'dedir.", "C": "Kıbrıs Türklerinin güvenliği bütün Türk toplumunu ilgilendirir.", "D": "Kıbrıs meselesinin güvenlik ve tarih boyutu da vardır."}, cizim=cz("konuşma balonu", "Arda'nın düşüncesi", "kod (svg)")))

S.append(Q("Çanakkale Savaşı'nda Anadolu'nun ve Osmanlı Devleti'nin farklı bölgelerinden gelen insanlar ortak düşmana karşı birlikte savaşmıştır.\n\nToplumun farklı kesimleri bu birlikteliği göstermeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Düşmana karşı direnç zayıflar, savunma zorlaşırdı.", "Savaş daha kısa sürede ve kolayca kazanılırdı.", "Ordunun asker sayısı artardı.", "Halkın birbirine bağlılığı güçlenirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Birlik olmak savunma gücünü artırır.", "Farklı bölgelerden insanlar bir araya gelmeseydi savaşacak insan sayısı ve dayanışma azalır, savunma zorlaşırdı. Cevap A.",
           {"B": "Birlikteliğin olmaması savaşı zorlaştırırdı.", "C": "Birlik olmasaydı asker sayısı azalırdı.", "D": "Birlik olmasaydı bağlılık zayıflardı."}))

S.append(Q("\"Kurtuluş Savaşı'nda Anadolu kadınları kağnılarla cephaneyi cepheye taşıdı, tarlalarda çalışarak yiyecek üretimini sürdürdü, askerler için giysi dikti.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Millî mücadeleye yalnızca askerler değil, kadınlar da dâhil toplumun farklı kesimleri katkı sağlamıştır.", "Kadınlar mücadeleye yalnızca cephe gerisinde katılmış, cephede hiçbir görev almamıştır; metin bunu açıkça göstermektedir.", "Kağnıların tamamını kadınlar yapmış olabilir; çünkü cephaneyi kağnılarla kadınlar taşımıştır.", "Savaş yıllarında Anadolu'da tarım tamamen durmuş, yiyecek ihtiyacı yalnızca dışarıdan karşılanmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "b",
           "Kurtuluş Savaşı bütün milletin mücadelesidir.", "Metin, kadınların cephane taşıma, tarım ve giysi dikme gibi işlerle mücadeleye katkı sağladığını anlatır. Mücadeleye toplumun farklı kesimleri katılmıştır. Cevap A.",
           {"B": "Metinde cephede görev alıp almadıklarına ilişkin bir bilgi yoktur.", "C": "Metinde kağnıların kimler tarafından yapıldığı belirtilmemiştir; bu ihtimal metne dayanmaz.", "D": "Metne göre kadınlar tarlalarda çalışmayı sürdürmüştür."}))

S.append(Q("Bir milleti oluşturan bireylerin ortak tarih, kültür ve ülküler etrafında birleşerek birlikte hareket etmesine ne ad verilir?",
           ["Millî birlik ve beraberlik", "Göç", "Rekabet", "Bireysellik"], "A", "kolay", "Tip4a", "kavram", "metin", None, "d",
           "Millî birlik, ortak değerler etrafında bir arada olmaktır.", "Ortak tarih, kültür ve ülküler etrafında birleşmek millî birlik ve beraberliktir. Cevap A.",
           {"B": "Göç, insanların yer değiştirmesidir.", "C": "Rekabet, yarışma durumudur.", "D": "Bireysellik, kişinin kendisini öne çıkarmasıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir ilçede Millî Ağaçlandırma Günü'nde dikilen fidanlar", ["2022", "2023", "2024", "2025"], [1200, 1500, 2100, 2400], eksen="Fidan sayısı", ymax=2500, adim=500, deger_yaz=True)
S.append(Q("Grafikte bir ilçede her yıl 11 Kasım Millî Ağaçlandırma Günü'nde dikilen fidan sayıları gösterilmiştir.\n\nDikilen fidan sayısının bir önceki yıla göre en çok arttığı yıl hangisidir?",
           ["2023", "2024", "2025", "Her yıl aynı miktarda artmıştır."], "B", "orta", "Tip5a", "grafikli + karşılaştırma", "grafik", f"gorseller/{T}_13.svg", "c",
           "Artış, ardışık yılların farkıyla bulunur.", "2023'te 300, 2024'te 600, 2025'te 300 artış vardır. En çok artış 2024'tedir. Cevap B.",
           {"A": "2023'teki artış 300'dür.", "C": "2025'teki artış 300'dür; en çok fidan dikilen yıl olsa da en çok artış bu yılda değildir.", "D": "Artış miktarları farklıdır."}, cizim=cz("sütun grafik", "Fidanlar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Yangın bölgesi incelenir"), ("2", "Fidan bağışı toplanır"), ("3", "?"), ("4", "Fidanlar sulanır")], yon='yatay')
S.append(Q("Görseldeki akışta, orman yangınından sonra bir okulun yürüttüğü ağaçlandırma çalışmasının adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Fidanlar dikilir", "Bağışlar geri verilir", "Yangın bölgesi terk edilir", "Fidanlar satılır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Fidanlar toplanınca dikilir, sonra bakımı yapılır.", "Fidan bağışı toplandıktan sonra fidanlar dikilmeli, ardından sulanıp bakımı yapılmalıdır. Cevap A.",
           {"B": "Bağışlar ağaçlandırma için toplanmıştır.", "C": "Bölge terk edilirse fidan dikilemez.", "D": "Fidanlar ağaçlandırma amacıyla bağışlanmıştır."}, cizim=cz("akış", "Ağaçlandırma", "kod (svg)")))

anahtar_s(S, 3713, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
