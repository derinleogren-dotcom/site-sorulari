from s7_1_3_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V02")
S.append(Q("Görselde bir okulun bağış kampanyası için hazırladığı afiş tasarımı gösterilmiştir. Afişte bayrak, içinde paralar biriken bir kumbara ve kumbaradan bir uçağa uzanan ok yer almaktadır.\n\nBu afişte en çok hangi düşünce vurgulanmaktadır?",
           ["Ortak bir ihtiyacı herkesin katkısıyla birlikte karşılamak", "Bireysel kazancı artırmak için para biriktirmek", "Yurt dışına seyahat etmeyi teşvik etmek", "Bağışların yalnızca devlet tarafından yapılması"], "A", "orta", "Tip2c", "görselli + ilke", "resim", f"gorseller/{T}_01.svg", "d",
           "Bağış kampanyaları ortak ihtiyaçlar için birlikte hareket etmeyi vurgular.", "Bayrak kampanyanın ortak bir amaca hizmet ettiğini, kumbara herkesin katkısını, uçak ise bu katkılarla karşılanan büyük ihtiyacı gösterir. Cevap A.",
           {"B": "Afişteki bayrak ve ok, bireysel kazancı değil ortak amacı anlatır.", "C": "Uçak, seyahati değil bağışlarla karşılanan ihtiyacı simgeler.", "D": "Kumbara, halkın bağış yaptığını gösterir."}, cizim=cz("kompozisyon", "Afiş (V02)")))

G[f"{T}_02"] = v04()
S.append(Q("Görselde bir okulun bahçesinde deprem bölgesi için kurulan bağış standı gösterilmiştir. Öğrenci meclisi, toplanan koli sayısını artırmak için öneriler hazırlamaktadır.\n\nAşağıdakilerden hangisi en uygun öneridir?",
           ["Velilere ve mahalle sakinlerine duyuru yaparak kampanyaya katılımı genişletmek", "Kampanyayı başkalarından gizli tutmak", "Yalnızca öğretmenlerin bağış yapmasını istemek", "Kolileri ihtiyaç sorulmadan rastgele doldurmak"], "A", "orta", "Tip3g", "görselli + öneri", "resim", f"gorseller/{T}_02.svg", "ç",
           "Katılımı genişletmek dayanışmayı büyütür.", "Duyuruyu veliler ve mahalle sakinleriyle paylaşmak daha çok kişinin katkı sağlamasını mümkün kılar. Cevap A.",
           {"B": "Kampanya gizlenirse katılım azalır.", "C": "Katkıyı tek bir gruba bırakmak katılımı azaltır.", "D": "İhtiyaca uygun olmayan koliler işe yaramayabilir."}, cizim=cz("sahne", "Bağış standı (V04)")))

G[f"{T}_03"] = v09()
S.append(Q("Grafikte bir okulun 7. sınıf şubelerinin deprem bölgesi için topladığı koli sayıları gösterilmiştir.\n\nHangi iki şubenin topladığı kolilerin toplamı 7-C şubesinin topladığı koli sayısına eşittir?",
           ["7-A ile 7-D", "7-B ile 7-D", "7-A ile 7-B", "7-B ile 7-C"], "A", "orta", "Tip2b", "grafikli + işlem", "grafik", f"gorseller/{T}_03.svg", "b",
           "Grafikteki değerler eksenden okunur.", "7-C 30 koli toplamıştır. 7-A 18, 7-D 12 koli toplamıştır; 18 + 12 = 30. Cevap A.",
           {"B": "24 + 12 = 36 eder.", "C": "18 + 24 = 42 eder.", "D": "7-C'nin kendisi de toplamın içindedir; 24 + 30 = 54 eder."}, cizim=cz("sütun grafik", "Koliler (V09)")))

G[f"{T}_04"] = v11()
S.append(Q("Görselde Emre, Elif ve bir itfaiye eri, yangında zarar gören ağaçların kesildiği ve yalnızca kütüklerinin kaldığı bir alanda birlikte fidan dikmektedir.\n\nBu çalışmanın toplumsal birlikteliğe katkısı aşağıdakilerden hangisidir?",
           ["Farklı yaş ve meslekten insanların ortak bir sorun için birlikte çalışmasını sağlar.", "Yangınla mücadeleyi yalnızca itfaiyenin görevi hâline getirir.", "Çocukların doğa ile ilgili çalışmalardan uzak durmasını sağlar.", "Yanan alanların bakımsız bırakılmasına yol açar."], "A", "orta", "Tip5b", "görselli + değerlendirme", "resim", f"gorseller/{T}_04.svg", "d",
           "Ortak sorunlar için birlikte çalışmak birliği güçlendirir.", "Görselde çocuklar ve bir itfaiye eri yanan alanı yeniden yeşertmek için birlikte çalışmaktadır. Bu, farklı kesimleri ortak bir amaçta buluşturur. Cevap A.",
           {"B": "Görselde çocuklar da çalışmaya katılmaktadır.", "C": "Çocuklar çalışmaya katılmaktadır.", "D": "Fidan dikmek yanan alanı yeniden kazanmaya yöneliktir."}, cizim=cz("sahne", "Fidan dikimi (V11)")))

G[f"{T}_05"] = tablo_svg(["Millî mesele", "Toplumun tutumu"], [["Kurtuluş Savaşı", "Halk orduya cephane ve yiyecek taşıdı."], ["1999 Marmara Depremi", "Gönüllüler arama kurtarmaya katıldı."], ["1974 Kıbrıs meselesi", "?"]], genis=[320, 540], ust="Millî meseleler ve tutumlar")
S.append(Q("Tabloda bazı millî meseleler ve Türk toplumunun bu meseleler karşısındaki tutumları verilmiştir. Son satır soru işaretiyle boş bırakılmıştır.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Toplum, Kıbrıs Türklerinin güvenliğine sahip çıktı.", "Halk kağnılarla cepheye cephane taşıdı.", "Yanan ormanlara fidan dikildi.", "Depremzedeler için çadır gönderildi."], "A", "orta", "Tip4c", "tablolu + tamamlama", "tablo", f"gorseller/{T}_05.svg", "b",
           "Kıbrıs meselesinde toplum, adadaki Türklerin güvenliğini millî bir mesele saymıştır.", "1974'te Kıbrıs Türklerinin can güvenliği tehlikeye girmiş, Türk toplumu onlara sahip çıkmıştır. Cevap A.",
           {"B": "Kağnılarla cephane taşınması Kurtuluş Savaşı'na aittir.", "C": "Fidan dikimi orman yangınlarıyla ilgilidir.", "D": "Çadır gönderilmesi depremle ilgilidir."}, cizim=cz("tablo", "Meseleler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. haber", "Salgın döneminde geliri azalan aileler için başlatılan kampanyaya çok sayıda bağış yapıldı.", {}), ("2. haber", "Depremden sonra gönüllü arama kurtarma ekipleri bölgeye ulaştı.", {}), ("3. haber", "Millî bayramda şehir meydanında coşkulu bir tören yapıldı.", {})], sutun=1, baslik="Gazete haberleri")
S.append(Q("Kartlarda üç farklı gazete haberi verilmiştir.\n\nBu haberlerden hangisi salgın döneminde Türk toplumunun gösterdiği tutuma örnektir?",
           ["1. haber", "2. haber", "3. haber", "2. ve 3. haber"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "b",
           "Salgın dönemi, toplumun dayanışma gösterdiği zor zamanlardan biridir.", "1. haberde salgın döneminde geliri azalan ailelere yönelik dayanışma anlatılmıştır. Cevap A.",
           {"B": "2. haber bir doğal afetle ilgilidir.", "C": "3. haber millî bayramla ilgilidir.", "D": "Bu haberler salgınla ilgili değildir."}, cizim=cz("kartlar", "Haberler", "kod (svg)")))

S.append(Q("2023 depremlerinden sonra Türk toplumunda görülen bazı davranışlar şunlardır:\n\nI. Ülkenin her yerinden bölgeye yardım gönderilmesi\nII. Kan bağışı için kuyrukların oluşması\nIII. Farklı illerdeki okulların depremden etkilenen öğrencileri kabul edip onlara destek olması\n\nBu davranışlardan hangileri dayanışma örneğidir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "b",
           "Dayanışma maddi yardımın yanında manevi desteği de kapsar.", "Yardım göndermek (I), kan bağışı (II) ve etkilenen öğrencilere okullarda destek olmak (III), zor durumdaki insanlara yardım etmektir. Üçü de dayanışmadır. Cevap D.",
           {"A": "II ve III de dayanışmadır.", "B": "III de dayanışmadır.", "C": "I de dayanışmadır."}))

S.append(Q("Aşağıdakilerden hangisi millî günlerde toplumsal birlikteliği güçlendiren bir davranış değildir?",
           ["Tören sırasında yüksek sesle müzik dinleyerek töreni rahatsız etmek", "Evlere ve iş yerlerine bayrak asmak", "Törenlere katılmak", "İstiklal Marşı'nı hep birlikte okumak"], "A", "kolay", "Tip3a", "olumsuz + değerlendirme", "metin", None, "d",
           "Ortak törenlere saygı birlikteliği güçlendirir.", "Töreni rahatsız etmek, ortak duyguların paylaşılmasını engeller ve birlikteliğe zarar verir. Cevap A.",
           {"B": "Bayrak asmak ortak duyguyu yansıtır.", "C": "Törenlere katılmak birliği güçlendirir.", "D": "İstiklal Marşı'nı birlikte okumak ortak duyguyu güçlendirir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Duru", "Dayanışma yalnızca savaş yıllarında gösterilir; günümüzde böyle bir ihtiyaç yoktur.", dict(kiz=True, giysi=PAL[4], sac=1))])
S.append(Q("Görselde Duru'nun dayanışmayla ilgili düşüncesi verilmiştir. Duru'nun düşüncesi yanlıştır.\n\nDuru'nun düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Günümüzde de depremler, orman yangınları ve salgınlar gibi zor zamanlarda dayanışma gösterilmektedir.", "Dayanışma yalnızca bir şehirde yaşayanlar arasında olur.", "Günümüzde insanların birbirine hiç ihtiyacı yoktur.", "Dayanışma yalnızca devlet kurumları arasında olur."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Dayanışma her dönemde farklı millî meselelerde görülür.", "Türk toplumu günümüzde de depremler, orman yangınları ve salgın gibi durumlarda dayanışma göstermektedir. Cevap A.",
           {"B": "Dayanışma ülkenin her yerinden insanları bir araya getirebilir.", "C": "Zor zamanlarda insanlar birbirine ihtiyaç duyar.", "D": "Bireyler de dayanışmaya katılır."}, cizim=cz("konuşma balonu", "Duru'nun düşüncesi", "kod (svg)")))

S.append(Q("Kurtuluş Savaşı'nda İnebolu limanına gelen cephane, halkın kağnılarıyla Kastamonu üzerinden Ankara'ya taşınmıştır.\n\nBu yolda taşımacılık yapan halk olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Cephanenin cepheye ulaştırılması zorlaşır, gecikirdi.", "Cephane daha hızlı ulaştırılırdı.", "İnebolu limanına daha çok gemi gelirdi.", "Ordunun cephanesi artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Halkın taşımacılığı cephanenin ulaşmasında belirleyiciydi.", "Cephane halkın kağnılarıyla taşınmıştır. Bu taşımacılık olmasaydı cephanenin cepheye ulaşması zorlaşırdı. Cevap A.",
           {"B": "Taşıyan olmasaydı cephane gecikirdi.", "C": "Taşımacılığın limana gelen gemi sayısıyla doğrudan ilgisi yoktur.", "D": "Cephane ulaşmasaydı ordunun cephanesi azalırdı."}))

S.append(Q("\"2023 depremlerinden sonra bölgeden gelen bazı öğrenciler farklı illerdeki okullara kaydoldu. Bu okullardaki öğrenciler yeni arkadaşları için kırtasiye ve giysi topladı, onları okul kulüplerine davet etti.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Dayanışma yalnızca maddi yardımla sınırlı kalmamış, yeni gelen öğrencilerin okula uyum sağlamasına destek olmayı da kapsamıştır.", "Depremden etkilenen bütün öğrenciler aynı ildeki tek bir okula gitmiş ve eğitimlerine yalnızca o okulda, hep birlikte devam etmiştir.", "Yeni gelen öğrencilerin çoğu kulüplere katılmak istememiş olabilir; çünkü onları kulüplere öğrenciler davet etmiştir.", "Okullarda kırtasiye ve giysi toplamak yalnızca öğretmenlerin görevi olduğu için öğrenciler bu işe katılmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Dayanışma maddi ve manevi desteği birlikte içerir.", "Öğrenciler hem kırtasiye ve giysi toplamış hem de yeni arkadaşlarını kulüplere davet etmiştir. Dayanışma, uyum sağlamaya destek olmayı da kapsamıştır. Cevap A.",
           {"B": "Metne göre öğrenciler farklı illerdeki okullara gitmiştir.", "C": "Metinde öğrencilerin kulüplere katılmak isteyip istemediği belirtilmemiştir; bu ihtimal metne dayanmaz.", "D": "Metne göre kırtasiye ve giysiyi öğrenciler toplamıştır."}))

S.append(Q("Ülkenin bağımsızlığını, güvenliğini ya da halkın yaşamını derinden etkileyen ve çözümü için toplumun birlikte hareket etmesini gerektiren sorunlara ne ad verilir?",
           ["Millî mesele", "Kişisel sorun", "Ekonomik büyüme", "Kültürel etkileşim"], "A", "orta", "Tip4a", "kavram", "metin", None, "b",
           "Millî meseleler bütün toplumu ilgilendirir.", "Bağımsızlık, güvenlik ya da halkın yaşamını derinden etkileyen ve toplumun birlikte hareket etmesini gerektiren sorunlar millî meselelerdir. Cevap A.",
           {"B": "Kişisel sorun yalnızca bireyi ilgilendirir.", "C": "Ekonomik büyüme üretimin artmasıdır.", "D": "Kültürel etkileşim, toplumların birbirinden etkilenmesidir."}))

G[f"{T}_13"] = sutun_grafik("7-B sınıfı: Hangi kampanyaya katıldınız?", ["Fidan", "Koli", "Kitap", "Afiş"], [12, 9, 6, 5], eksen="Öğrenci sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıftaki öğrencilerin katıldığı kampanyalar gösterilmiştir.\n\nFidan kampanyasına katılan öğrenci sayısı, kitap kampanyasına katılan öğrenci sayısının kaç katıdır?",
           ["2", "3", "6", "4"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Kat, büyük sayının küçük sayıya bölünmesiyle bulunur.", "Fidan kampanyasına 12, kitap kampanyasına 6 öğrenci katılmıştır. 12 ÷ 6 = 2. Cevap A.",
           {"B": "Fidan ile koli kampanyası arasındaki farktır (12 − 9).", "C": "Kitap kampanyasına katılan öğrenci sayısıdır.", "D": "Hesap yanlış yapılmıştır."}, cizim=cz("sütun grafik", "Kampanyalar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Ordunun ihtiyacı belirlendi"), ("2", "?"), ("3", "Halk malının bir kısmını verdi"), ("4", "Malzeme cepheye taşındı")], yon='yatay')
S.append(Q("Görseldeki akışta, Kurtuluş Savaşı yıllarında ordunun ihtiyaçlarının halkın desteğiyle karşılanma süreci gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Tekâlif-i Milliye Emirleri yayımlandı", "Türk Tayyare Cemiyeti kuruldu", "Kıbrıs Barış Harekâtı yapıldı", "Ordu dağıtıldı"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Tekâlif-i Milliye Emirleri halktan orduya destek istemiştir.", "Ordunun ihtiyaçları belirlendikten sonra 1921'de Tekâlif-i Milliye Emirleri yayımlanmış, halk da malının bir kısmını orduya vermiştir. Cevap A.",
           {"B": "Türk Tayyare Cemiyeti 1925'te, savaştan sonra kurulmuştur.", "C": "Kıbrıs Barış Harekâtı 1974'te yapılmıştır.", "D": "Ordu dağıtılsaydı malzeme cepheye taşınmazdı."}, cizim=cz("akış", "Tekâlif-i Milliye", "kod (svg)")))

anahtar_s(S, 3715, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
