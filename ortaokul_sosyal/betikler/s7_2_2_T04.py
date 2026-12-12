from s7_2_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = v01()
S.append(Q("Haritada Türkiye'den yardım ulaştırılan bazı ülkeler numaralarla gösterilmiştir.\n\nHaritaya göre Türkiye'den Afrika kıtasındaki ülkelere uzanan oklar hangi numaralı ülkelere gitmektedir?",
           ["1 ve 5", "2 ve 3", "3 ve 4", "2 ve 4"], "A", "orta", "Tip3j", "harita + okuma", "harita", f"gorseller/{T}_01.svg", "a",
           "Harita okunurken işaretlerin bulunduğu kıta belirlenir.", "1 numaralı Somali ve 5 numaralı Libya Afrika kıtasındadır. Pakistan, Afganistan ve Suriye Asya'dadır. Cevap A.",
           {"B": "Pakistan ve Afganistan Asya'dadır.", "C": "Afganistan ve Suriye Asya'dadır.", "D": "Pakistan ve Suriye Asya'dadır."}, cizim=cz("harita", "Yardım okları (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Görselde savaştan kaçan insanlar için kurulmuş bir çadır kent gösterilmiştir.\n\nGörselle ilgili aşağıdaki ifadelerden hangisi nesneldir?",
           ["Görselde yeşil bir alanda sıra sıra kurulmuş çadırlar ve yardım kolileri bulunmaktadır.", "Çadırlarda yaşamak dünyanın en zor işidir.", "Bu çadır kent, kurulmuş en güzel çadır kenttir.", "Çadırların rengi insanlara kesinlikle umut vermektedir."], "A", "kolay", "Tip2a", "görselli + nesnel ifade", "resim", f"gorseller/{T}_02.svg", "c",
           "Nesnel ifade, kişisel görüş içermeyen ve görselle doğrulanabilen ifadedir.", "A seçeneği görselde görülenleri kişisel yorum katmadan anlatır. Cevap A.",
           {"B": "\"Dünyanın en zor işi\" kişisel bir yargıdır.", "C": "\"En güzel\" kişisel bir değerlendirmedir.", "D": "\"Kesinlikle umut vermektedir\" kişisel bir yorumdur."}, cizim=cz("sahne", "Çadır kent (V03)")))

G[f"{T}_03"] = v06()
S.append(Q("Grafikte bir okulda sıfır atık uygulaması kapsamında bir ayda ayrı kutularda toplanan atıkların miktarı (kg) gösterilmiştir. Atıklar geri dönüşüm tesisine gönderilmiştir.\n\nOkulun bu uygulamasının küresel sorunların çözümüne en önemli katkısı aşağıdakilerden hangisidir?",
           ["Doğal kaynakların korunmasına ve çevre kirliliğinin azalmasına destek olması", "Okulun öğrenci sayısını artırması", "Ülkeler arasındaki anlaşmazlıkları çözmesi", "Salgın hastalıkları tamamen ortadan kaldırması"], "A", "orta", "Tip3b", "görselli + sonuç", "grafik", f"gorseller/{T}_03.svg", "a",
           "Küçük adımlar küresel çevre sorunlarına katkı sağlar.", "Atıkların geri dönüştürülmesi yeni hammadde ihtiyacını azaltır ve çevreye atılan atığı azaltır. Bu, küresel çevre sorunlarının çözümüne katkıdır. Cevap A.",
           {"B": "Geri dönüşüm öğrenci sayısıyla ilgili değildir.", "C": "Atık toplamak arabuluculuk değildir.", "D": "Atık toplamak salgınları tamamen ortadan kaldırmaz."}, cizim=cz("sütun grafik", "Okul atıkları (V06)")))

G[f"{T}_04"] = v08()
S.append(Q("Görselde birçok ülkenin bayrağını temsil eden bayrakların dalgalandığı uluslararası bir kuruluşun binası gösterilmiştir.\n\nTürkiye'nin bu tür kuruluşlarda yer alması Türkiye'ye aşağıdaki imkânlardan hangisini sağlar?",
           ["Bölgesel ve küresel sorunlarla ilgili görüşlerini diğer ülkelere duyurmak ve ortak kararlara katılmak", "Diğer ülkelerin iç işlerini tek başına yönetmek", "Kendi yasalarını başka ülkelere zorla kabul ettirmek", "Uluslararası anlaşmalardan tamamen uzak durmak"], "A", "orta", "Tip2b", "görselli + yorum", "resim", f"gorseller/{T}_04.svg", "c",
           "Uluslararası kuruluşlar ortak kararların alındığı yerlerdir.", "Bu kuruluşlarda ülkeler bir araya gelir, görüşlerini paylaşır ve ortak kararlar alır. Türkiye de bu sayede sorunların çözümüne katılır. Cevap A.",
           {"B": "Bu kuruluşlar ülkelerin bağımsızlığına saygı gösterir.", "C": "Kararlar ortak görüşmeyle alınır.", "D": "Kuruluşlarda yer almak anlaşmalara katılmayı kolaylaştırır."}, cizim=cz("sahne", "Uluslararası kuruluş (V08)")))

G[f"{T}_05"] = kartlar([("Tanım", "Bir ülkenin, başka bir ülkenin eğitim, sağlık ve tarım gibi alanlarda gelişmesine uzun süreli destek vermesi", {})], sutun=1, numara=False, baslik="Kavram kartı")
S.append(Q("Görseldeki kartta bir kavramın tanımı verilmiştir.\n\nBu tanım aşağıdaki kavramlardan hangisine aittir?",
           ["Kalkınma yardımı", "Arabuluculuk", "Göç", "Kıtlık"], "A", "kolay", "Tip4b", "görselli + kavram", "kart", f"gorseller/{T}_05.svg", "a",
           "Kalkınma yardımı uzun vadeli destek demektir.", "Eğitim, sağlık ve tarım gibi alanlarda uzun süreli destek kalkınma yardımıdır. Cevap A.",
           {"B": "Arabuluculuk anlaşmazlıkların çözümüne yardım etmektir.", "C": "Göç yaşanılan yerin değiştirilmesidir.", "D": "Kıtlık yiyecek sıkıntısıdır."}, cizim=cz("kart", "Kavram kartı", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["", "Yapılan çalışma"], [["1", "Depremzedelere battaniye dağıtmak"], ["2", "Kurak bir bölgede sulama kanalı yapmak"], ["3", "Selden etkilenenlere sıcak yemek vermek"], ["4", "Yoksul bir bölgede hastane inşa etmek"], ["5", "Çiftçilere modern tarım eğitimi vermek"]], genis=[50, 700], ust="Yardım çalışmaları")
S.append(Q("Tabloda farklı ülkelere yapılan bazı yardım çalışmaları verilmiştir. Bu çalışmalar \"acil yardım\" ve \"kalıcı çözüm\" olarak iki gruba ayrılacaktır.\n\nHangi numaralı çalışmalar \"kalıcı çözüm\" grubunda yer alır?",
           ["2, 4 ve 5", "1 ve 3", "1, 2 ve 4", "3, 4 ve 5"], "A", "orta", "Tip3e", "tablolu + sınıflama", "tablo", f"gorseller/{T}_06.svg", "b",
           "Acil yardım o anki ihtiyacı, kalıcı çözüm uzun vadeli ihtiyacı karşılar.", "Battaniye ve sıcak yemek o anki ihtiyacı karşılar (acil yardım). Sulama kanalı, hastane ve tarım eğitimi uzun süre fayda sağlar (kalıcı çözüm). Cevap A.",
           {"B": "1 ve 3 acil yardımdır.", "C": "1 numaralı çalışma acil yardımdır.", "D": "3 numaralı çalışma acil yardımdır."}, cizim=cz("tablo", "Yardım çalışmaları", "kod (svg)")))

S.append(Q("Göç ve sığınmacılarla ilgili şu bilgiler verilmiştir:\n\nI. Göç, hem göç veren hem de göç alan ülkeleri etkiler.\nII. Türkiye, dünyada en çok sığınmacıya ev sahipliği yapan ülkelerden biridir.\nIII. Sığınmacılar yalnızca Avrupa ülkelerine gider.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Göç bölgesel ve küresel etkileri olan bir sorundur.", "Göç her iki ülkeyi de etkiler (I). Türkiye milyonlarca sığınmacıya ev sahipliği yapmaktadır (II). Sığınmacılar farklı kıtalardaki ülkelere gidebilir; III yanlıştır. Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi küresel ısınmayla mücadele için yapılabilecek çalışmalardan biri değildir?",
           ["Ormanlık alanların azaltılması", "Güneş ve rüzgâr enerjisinin daha çok kullanılması", "Toplu taşımanın yaygınlaştırılması", "Ağaçlandırma çalışmaları yapılması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Ormanlar havadaki karbondioksiti azaltır.", "Ormanların azalması küresel ısınmayı artırır. Bu, mücadele yollarından biri değildir. Cevap A.",
           {"B": "Yenilenebilir enerji sera gazını azaltır.", "C": "Toplu taşıma yakıt tüketimini azaltır.", "D": "Ağaçlandırma havadaki karbondioksiti azaltır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Defne", "Türkiye, Paris İklim Anlaşması'nı onaylayarak iklim değişikliğiyle mücadeleye katılmıştır.", dict(kiz=True, giysi=PAL[4], sac=1)), ("Ozan", "Türkiye, tahıl gemilerinin Karadeniz'den çıkabilmesi için arabuluculuk yapmıştır.", dict(kiz=False, giysi=PAL[0], sac=2)), ("Melis", "Türk arama kurtarma ekipleri yurt dışındaki depremlerde görev yapmıştır.", dict(kiz=True, giysi=PAL[2], sac=0))])
S.append(Q("Görselde üç öğrencinin Türkiye'nin rolüne ilişkin verdikleri örnekler yer almaktadır. Öğrencilerin hepsi doğru bilgi vermiştir.\n\nHangi öğrenci Türkiye'nin küresel çevre sorunlarının çözümüne katkısına örnek vermiştir?",
           ["Defne", "Ozan", "Melis", "Ozan ve Melis"], "A", "orta", "Tip3k", "görselli + sınıflama", "konuşma", f"gorseller/{T}_09.svg", "b",
           "İklim değişikliği küresel bir çevre sorunudur.", "Paris İklim Anlaşması iklim değişikliğiyle mücadele için imzalanmıştır. Defne çevre alanında örnek vermiştir. Cevap A.",
           {"B": "Ozan'ın örneği gıda sorunu ve arabuluculukla ilgilidir.", "C": "Melis'in örneği afetlerde insani yardımla ilgilidir.", "D": "İki örnek de çevreyle ilgili değildir."}, cizim=cz("konuşma balonu", "Üç öğrenci", "kod (svg)")))

S.append(Q("Birleşmiş Milletler gibi uluslararası kuruluşlarda farklı ülkelerin temsilcileri bir araya gelerek ortak sorunları görüşmektedir.\n\nBu tür uluslararası kuruluşlar hiç olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ülkelerin ortak sorunları bir arada görüşüp çözüm bulması zorlaşırdı.", "Küresel sorunlar kendiliğinden ortadan kalkardı.", "Ülkeler arasındaki iş birliği artardı.", "Ülkelerin hiçbir sorunu kalmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Uluslararası kuruluşlar iş birliğini kolaylaştırır.", "Bu kuruluşlar ülkeleri bir araya getirir. Olmasalardı ortak sorunları görüşmek ve birlikte çözüm bulmak zorlaşırdı. Cevap A.",
           {"B": "Sorunlar iş birliği olmadan çözülmez.", "C": "İş birliği zorlaşırdı.", "D": "Kuruluşların olmaması sorunları ortadan kaldırmaz."}))

S.append(Q("\"2019 yılında Arnavutluk'ta yaşanan depremde birçok ev yıkıldı. Türkiye, arama kurtarma ekipleri göndermenin yanı sıra evleri yıkılan aileler için yeni konutlar yaptırdı. Konutlar tamamlandıktan sonra ailelere teslim edildi.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Türkiye, afet anındaki yardımın yanında afet sonrasında yeniden yapılanmaya da destek vermiştir.", "Arnavutluk'taki depremde yıkılan bütün binaları yalnızca Türkiye yeniden yapmış ve başka hiçbir ülke yardım etmemiştir.", "Yeni konutların depreme dayanıklı olması için özel malzemeler kullanılmış olabilir; çünkü bölge deprem bölgesidir.", "Türkiye, depremden sonra yalnızca arama kurtarma ekibi göndermiş, başka bir destek vermemiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Afet yardımı, afetten sonraki yeniden yapılanmayı da kapsayabilir.", "Metinde hem arama kurtarma ekiplerinin gönderildiği hem de yeni konutların yapılıp ailelere teslim edildiği anlatılmaktadır. Cevap A.",
           {"B": "Metinde başka ülkelerle ilgili bilgi yoktur; \"bütün\" ve \"yalnızca\" ifadeleri metne dayanmaz.", "C": "Metinde kullanılan malzemelerle ilgili bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metinde konut yapıldığı açıkça yazmaktadır."}))

S.append(Q("Doğal ya da insan kaynaklı olup insanların hayatını olumsuz etkileyen, can ve mal kaybına yol açan olaylara ne ad verilir?",
           ["Afet", "Festival", "Göç", "Arabuluculuk"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Deprem, sel, heyelan birer afettir.", "Can ve mal kaybına yol açan olaylar afettir. Cevap A.",
           {"B": "Festival bir kutlama etkinliğidir.", "C": "Göç yaşanılan yerin değiştirilmesidir.", "D": "Arabuluculuk anlaşmazlığın çözümüne yardım etmektir."}))

G[f"{T}_13"] = sutun_grafik("Kardeş okula gönderilen kitap sayısı", ["5-A", "5-B", "6-A", "6-B"], [40, 55, 35, 70], eksen="Kitap sayısı", ymax=80, adim=10, deger_yaz=True)
S.append(Q("Bir okulun öğrencileri, depremden etkilenen bir ülkedeki kardeş okula kitap göndermiştir. Grafikte sınıfların gönderdiği kitap sayısı gösterilmiştir.\n\nSınıfların gönderdiği toplam kitap sayısı kaçtır?",
           ["200", "70", "165", "130"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Toplam, bütün değerlerin toplanmasıyla bulunur.", "40 + 55 + 35 + 70 = 200. Cevap A.",
           {"B": "En çok kitap gönderen sınıfın değeridir.", "C": "6-A dışındaki sınıfların toplamıdır.", "D": "İlk üç sınıfın toplamıdır."}, cizim=cz("sütun grafik", "Kitap yardımı", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bağış kampanyası başlatılır"), ("2", "Bağışlar toplanır"), ("3", "Yardım kolileri hazırlanır"), ("4", "?")], yon='yatay')
S.append(Q("Görseldeki akışta, afetten etkilenen bir ülke için düzenlenen yardım kampanyasının adımları gösterilmiştir. Dördüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Koliler ihtiyaç bölgesine gönderilir", "Bağış kampanyası duyurulur", "Bağışlar sayılmaya başlanır", "Kolilerin içine konacak ürünler seçilir"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Hazırlanan yardımlar son aşamada ihtiyaç sahiplerine ulaştırılır.", "Koliler hazırlandıktan sonra ihtiyaç bölgesine gönderilir. Cevap A.",
           {"B": "Duyuru ilk adımdır.", "C": "Bağışlar kolilerden önce toplanır.", "D": "Ürünler koliler hazırlanırken seçilir."}, cizim=cz("akış", "Yardım kampanyası", "kod (svg)")))

anahtar_s(S, 3734, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
