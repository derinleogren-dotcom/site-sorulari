from s7_1_3_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V01")
S.append(Q("Görselde Kurtuluş Savaşı yıllarında cepheye cephane taşıyan kağnılar temsilî olarak gösterilmiştir.\n\nHalkın kağnılarla cephane taşıması en çok aşağıdakilerden hangisine katkı sağlamıştır?",
           ["Ordunun cephane ihtiyacının karşılanmasına", "Demir yolu ağının genişlemesine", "Dış ticaretin artmasına", "Şehirlerin hızla büyümesine"], "A", "kolay", "Tip3j", "görselli + sonuç", "resim", f"gorseller/{T}_01.svg", "b",
           "Halkın taşıdığı cephane ordunun savaşabilmesini sağladı.", "Kağnılarla taşınan cephane cepheye ulaştırılarak ordunun ihtiyacı karşılanmıştır. Cevap A.",
           {"B": "Kağnı taşımacılığı demir yoluyla ilgili değildir.", "C": "Kağnılar ticaret için değil cephane için kullanılmıştır.", "D": "Kağnı taşımacılığının şehirleşmeyle ilgisi yoktur."}, cizim=cz("sahne", "Kağnılar (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Görselde Ali, Zeynep ve babası depremden zarar gören bir bölgeye gıda kolisi getirmiştir.\n\nBu ailenin davranışının toplumsal birlikteliğe etkisi aşağıdakilerden hangisidir?",
           ["Afetzedelerin yalnız olmadıklarını hissetmelerini sağlayarak birlik duygusunu güçlendirir.", "Toplumda bireylerin birbirinden uzaklaşmasına yol açar.", "Yalnızca ailenin kendi ihtiyaçlarını karşılar.", "Afetten etkilenen bölgeyle diğer bölgeler arasındaki bağı zayıflatır."], "A", "orta", "Tip2a", "görselli + değerlendirme", "resim", f"gorseller/{T}_02.svg", "d",
           "Yardımlaşma birlik duygusunu güçlendirir.", "Zor durumdaki insanlara yardım etmek onların yalnız olmadığını hissettirir ve toplumda birlik duygusunu güçlendirir. Cevap A.",
           {"B": "Yardımlaşma insanları birbirine yaklaştırır.", "C": "Koliler afetzedeler için getirilmiştir.", "D": "Yardım bölgeler arasındaki bağı güçlendirir."}, cizim=cz("sahne", "Deprem yardımı (V03)")))

G[f"{T}_03"] = v06(aciklama=("Çanakkale Savaşı", "Kurtuluş Savaşı", "Kıbrıs Barış Harekâtı", "Marmara Depremi", "?"))
S.append(Q("Zaman şeridinde Türk toplumunun birlik ve dayanışma gösterdiği bazı olaylar verilmiştir. Son olayın adı soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Kahramanmaraş merkezli depremler", "Türk Tayyare Cemiyeti'nin kurulması", "Tekâlif-i Milliye Emirleri", "Sakarya Meydan Muharebesi"], "A", "orta", "Tip3b", "zaman şeridi + tamamlama", "zaman şeridi", f"gorseller/{T}_03.svg", "c",
           "2023 yılında Kahramanmaraş merkezli depremler yaşanmıştır.", "Son olay 2023 yılına aittir ve simgesi yardım kolisidir. 6 Şubat 2023'te Kahramanmaraş merkezli depremler yaşanmış, ülkenin her yerinden yardım gönderilmiştir. Cevap A.",
           {"B": "Türk Tayyare Cemiyeti 1925'te kurulmuştur.", "C": "Tekâlif-i Milliye Emirleri 1921'de yayımlanmıştır.", "D": "Sakarya Meydan Muharebesi Kurtuluş Savaşı yıllarında yapılmıştır."}, cizim=cz("zaman şeridi", "Olaylar (V06)")))

G[f"{T}_04"] = vv("V08")
S.append(Q("Görselde bir millî bayram gününde evlere asılan bayraklar gösterilmiştir.\n\nAşağıdakilerden hangisi bu davranışla aynı duyguyu yansıtır?",
           ["Millî maçlarda tribündeki herkesin İstiklal Marşı'nı birlikte okuması", "Bir mağazanın indirim afişi asması", "Komşuların bahçe sınırı için tartışması", "Bir öğrencinin defterinin kapağını süslemesi"], "A", "orta", "Tip2b", "görselli + benzerlik", "resim", f"gorseller/{T}_04.svg", "c",
           "Ortak millî semboller toplumu bir araya getirir.", "Bayrak asmak ve İstiklal Marşı'nı birlikte okumak, millî sembollere bağlılığı ve ortak duyguyu paylaşmayı yansıtır. Cevap A.",
           {"B": "İndirim afişi ticari bir amaçla asılır.", "C": "Tartışma ortak bir duyguyu yansıtmaz.", "D": "Defter süslemek kişisel bir davranıştır."}, cizim=cz("sahne", "Bayraklı evler (V08)")))

G[f"{T}_05"] = kartlar([("1. haber", "Depremden etkilenenler için kan bağışı merkezlerinde uzun kuyruklar oluştu.", {}), ("2. haber", "Salgında geliri azalan aileler için başlatılan kampanyaya bağışlar yağdı.", {}), ("3. haber", "Orman yangınlarını söndürme çalışmalarına bölge halkı da gönüllü olarak katıldı.", {})], sutun=1, baslik="Gazete haberleri")
S.append(Q("Kartlarda farklı olaylarla ilgili üç haber verilmiştir.\n\nBu haberlerin ortak noktası aşağıdaki kavramlardan hangisiyle en iyi açıklanır?",
           ["Yardımlaşma ve dayanışma", "Bağımsızlık", "Kentleşme", "Rekabet"], "A", "kolay", "Tip4b", "görselli + kavram", "kart", f"gorseller/{T}_05.svg", "b",
           "Farklı zor zamanlarda ortak tutum dayanışmadır.", "Üç haberde de insanlar zor durumdaki diğer insanlara destek olmaktadır. Bu, yardımlaşma ve dayanışmadır. Cevap A.",
           {"B": "Haberler bir devletin bağımsızlığıyla ilgili değildir.", "C": "Haberler şehirlerin büyümesiyle ilgili değildir.", "D": "Haberlerde yarışma değil destek vardır."}, cizim=cz("kartlar", "Haberler", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Kurtuluş Savaşı yılları", ["Halk kağnılarla cephane taşıdı.", "Halk elindeki malların bir kısmını orduya verdi.", "Kadınlar askerler için giysi dikti."]), ("2023 depremleri", ["Gönüllüler arama kurtarmaya katıldı.", "Okullarda yardım kolileri hazırlandı.", "Kan bağışı kampanyalarına katılım arttı."]))
S.append(Q("Görselde iki farklı dönemde Türk toplumunun gösterdiği bazı tutumlar verilmiştir.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Her iki dönemde de halk, ortak sorun karşısında imkânlarını paylaşmıştır.", "Her iki dönemde de halk cepheye cephane taşımıştır.", "Kurtuluş Savaşı yıllarında kadınlar mücadeleye katılmamıştır.", "2023 depremlerinde yalnızca devlet kurumları yardım etmiştir."], "A", "orta", "Tip3e", "görselli + karşılaştırma", "kart", f"gorseller/{T}_06.svg", "c",
           "Dönemler farklı olsa da dayanışma tutumu ortaktır.", "Kurtuluş Savaşı'nda halk malını ve emeğini orduya, 2023'te ise emeğini ve imkânlarını afetzedelere sunmuştur. Her iki dönemde de imkânlar paylaşılmıştır. Cevap A.",
           {"B": "Cephane taşıma yalnızca Kurtuluş Savaşı yıllarına aittir.", "C": "Kadınların askerler için giysi diktiği belirtilmiştir.", "D": "Gönüllüler ve okullar da yardım etmiştir."}, cizim=cz("karşılaştırma", "İki dönem", "kod (svg)")))

S.append(Q("Kıbrıs ile ilgili şu ifadeler verilmiştir:\n\nI. Kıbrıs Adası Akdeniz'de yer alır.\nII. Kıbrıs Adası Anadolu'nun kuzeyindedir.\nIII. Kıbrıs Türklerinin güvenliği Türk toplumu tarafından millî bir mesele olarak görülmüştür.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız II", "I ve III", "I ve II", "II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "b",
           "Kıbrıs, Anadolu'nun güneyinde, Akdeniz'dedir.", "Kıbrıs Adası Akdeniz'dedir (I). Kıbrıs Türklerinin güvenliği millî bir mesele olarak görülmüştür (III). Ada Anadolu'nun kuzeyinde değil güneyindedir (II yanlış). Cevap B.",
           {"A": "II yanlıştır.", "C": "II yanlıştır.", "D": "II yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi deprem gibi afetlerden sonra yardım ederken doğru bir davranış değildir?",
           ["Bölgenin ihtiyacını sormadan, kullanılamayacak durumdaki eşyaları göndermek", "Yetkili kurumlar aracılığıyla bağış yapmak", "Gönüllü olmadan önce gerekli eğitimi almak", "Açıklanan ihtiyaç listelerini takip etmek"], "A", "kolay", "Tip3a", "olumsuz + değerlendirme", "metin", None, "ç",
           "Yardım ihtiyaca uygun olmalıdır.", "Kullanılamayacak eşyalar bölgede gereksiz yük oluşturur ve gerçek ihtiyaçların karşılanmasını geciktirir. Cevap A.",
           {"B": "Yetkili kurumlar yardımın doğru yere ulaşmasını sağlar.", "C": "Eğitimli gönüllüler daha etkili çalışır.", "D": "İhtiyaç listesi yardımı doğru yönlendirir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Herkes yardımını kendi başına yapsın; kimse kimseyle iş birliği yapmasın.", dict(kiz=True, giysi=PAL[5], sac=0)), ("Ozan", "Mahalle olarak bir yardım ekibi kuralım; herkes imkânına göre katkı sağlasın.", dict(kiz=False, giysi=PAL[1], sac=1)), ("Nisa", "Yalnızca zengin aileler yardım etsin; diğerlerinin katkısına gerek yok.", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(Q("Görselde, sel felaketi yaşanan bir ilçeye yardım etmek isteyen üç öğrencinin önerileri verilmiştir.\n\nHangi öğrencinin önerisi toplumsal birlikteliği en çok güçlendirir?",
           ["Ozan", "Ece", "Nisa", "Ece ve Nisa"], "A", "kolay", "Tip3k", "görselli + seçme", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Herkesin imkânına göre katıldığı ortak çalışma birliği güçlendirir.", "Ozan, herkesin katkı sağlayabileceği ortak bir çalışma önermektedir. Bu, toplumsal birlikteliği en çok güçlendirir. Cevap A.",
           {"B": "İş birliği yapmamak birlikteliği zayıflatır.", "C": "Katkıyı yalnızca bir gruba bırakmak birlikteliği zayıflatır.", "D": "İki öneri de birlikteliği güçlendirmez."}, cizim=cz("konuşma balonları", "Öneriler", "kod (svg)")))

S.append(Q("1999 Marmara Depremi'nden sonra okullarda ve iş yerlerinde deprem tatbikatları yaygınlaşmış, afetlere hazırlık eğitimleri artırılmıştır.\n\nBu çalışmalar yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Sonraki afetlerde toplumun hazırlıksız yakalanma olasılığı artardı.", "Depremlerin sayısı azalırdı.", "Afetlerde can kaybı kesinlikle hiç yaşanmazdı.", "İnsanlar depremde nasıl davranacaklarını daha iyi bilirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Hazırlık çalışmaları afetlerin zararını azaltır.", "Tatbikat ve eğitimler insanların afet anında doğru davranmasını sağlar. Bunlar yapılmasaydı toplum afetlere daha hazırlıksız olurdu. Cevap A.",
           {"B": "Eğitimler depremlerin sayısını etkilemez.", "C": "Eğitim olmasaydı kayıplar artabilirdi.", "D": "Eğitim olmasaydı insanlar daha az bilgi sahibi olurdu."}))

S.append(Q("\"1925'te kurulan Türk Tayyare Cemiyeti, ordu için uçak almak amacıyla halktan bağış topladı. Bağış yapanlar arasında öğrenciler, işçiler ve çiftçiler de vardı. Toplanan bağışlarla ordu için uçaklar alındı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Toplumun farklı kesimleri, ülkenin savunma ihtiyacını ortak bir mesele olarak görmüş ve buna katkı sağlamıştır.", "Alınan uçakların hepsi yurt içinde üretilmiştir; çünkü bağışlar halktan toplanmıştır.", "Kampanyaya en çok bağışı öğrenciler yapmış olabilir; çünkü öğrenciler bağış yapanlar arasında ilk sırada sayılmıştır.", "Cemiyet yalnızca zengin kişilerden bağış kabul etmiş, diğer vatandaşların katkısını istememiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Savunma ihtiyacı bütün toplumun ortak meselesi olarak görülmüştür.", "Metne göre öğrenciler, işçiler ve çiftçiler gibi farklı kesimler bağış yapmış, bağışlarla uçak alınmıştır. Bu, toplumun savunmayı ortak bir mesele olarak gördüğünü gösterir. Cevap A.",
           {"B": "Metinde uçakların nerede üretildiği belirtilmemiştir.", "C": "Sayılma sırası bağış miktarını göstermez; bu ihtimal metne dayanmaz.", "D": "Metne göre farklı kesimlerden bağış alınmıştır."}))

S.append(Q("Kişinin ülkesini ve milletini sevmesine, onun iyiliği ve geleceği için çalışmasına ne ad verilir?",
           ["Vatanseverlik", "Bilimsellik", "Estetik", "Tutumluluk"], "A", "kolay", "Tip4a", "kavram", "metin", None, "d",
           "Vatanseverlik, ülke ve millet sevgisiyle çalışmaktır.", "Ülkesini ve milletini sevmek, onun için çalışmak vatanseverliktir. Cevap A.",
           {"B": "Bilimsellik, bilimsel yöntemlere bağlılıktır.", "C": "Estetik, güzellik anlayışıdır.", "D": "Tutumluluk, kaynakları dikkatli kullanmaktır."}))

G[f"{T}_13"] = sutun_grafik("Öğrenci meclisinin kitap kampanyasında toplanan kitaplar", ["Ekim", "Kasım", "Aralık", "Ocak"], [120, 180, 90, 150], eksen="Kitap sayısı", ymax=200, adim=40, deger_yaz=True)
S.append(Q("Grafikte bir okulun öğrenci meclisinin düzenlediği kitap kampanyasında aylara göre toplanan kitap sayıları gösterilmiştir. Toplanan kitapların yarısı deprem bölgesindeki okullara gönderilmiştir.\n\nDeprem bölgesindeki okullara kaç kitap gönderilmiştir?",
           ["270", "540", "180", "300"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Önce toplam bulunur, sonra yarısı alınır.", "120 + 180 + 90 + 150 = 540 kitap toplanmıştır. Yarısı 540 ÷ 2 = 270'tir. Cevap A.",
           {"B": "Toplanan kitapların tamamıdır.", "C": "Yalnızca Kasım ayının değeridir.", "D": "Ekim ve Ocak aylarının toplamıdır."}, cizim=cz("sütun grafik", "Kitaplar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bağış noktasına gidilir"), ("2", "?"), ("3", "Kan verilir"), ("4", "Dinlenilir")], yon='yatay')
S.append(Q("Görseldeki akışta, afetten sonra düzenlenen bir kan bağışı kampanyasına katılan bir kişinin izlediği adımlar gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Sağlık kontrolünden geçilir", "Bağıştan vazgeçilir", "Bağış noktasından ayrılınır", "Kan bağışı sonrası ikram alınır"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Kan vermeden önce bağışçının sağlığı kontrol edilir.", "Bağış noktasına gelen kişi önce sağlık kontrolünden geçer; kan vermeye uygunsa kan verir. Cevap A.",
           {"B": "Vazgeçilirse kan verilemez.", "C": "Ayrılan kişi kan veremez.", "D": "İkram kan verildikten sonra alınır."}, cizim=cz("akış", "Kan bağışı", "kod (svg)")))

anahtar_s(S, 3714, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
