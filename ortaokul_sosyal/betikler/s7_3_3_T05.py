from s7_3_3_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = v02()
S.append(Q("Kartlarda Osmanlı sanatına ait bazı eserler numaralarla gösterilmiştir. 3 numaralı kartta bir ebru, 4 numaralı kartta bir çini tabak bulunmaktadır.\n\n3 ve 4 numaralı eserlerde ortak olarak görülen süsleme motifi aşağıdakilerden hangisidir?",
           ["Lale ve çiçek motifleri", "Gemi ve deniz resimleri", "At ve kuş figürleri", "Harflerden oluşan yazılar"], "A", "orta", "Tip2c", "görselli + ilişki", "kart", f"gorseller/{T}_01.svg", "a",
           "Lale ve çiçek motifleri Osmanlı süsleme sanatlarında sıkça kullanılmıştır.", "Ebrunun ortasında bir lale, çini tabakta ise lale ve başka çiçekler görülmektedir. Ortak motif lale ve çiçektir. Cevap A.",
           {"B": "İki eserde de gemi resmi yoktur.", "C": "İki eserde de hayvan figürü yoktur.", "D": "İki eserde de yazı yoktur."}, cizim=cz("kartlar", "Sanat eserleri (V02)")))

G[f"{T}_02"] = v04()
S.append(Q("Görselde Ali, Zeynep ve Emre bir gölge oyunu izlemektedir. Gölge oyununda figürlerin arkasından ışık tutulur ve figürlerin gölgesi perdeye düşer.\n\nGölge oyunu ile günümüzdeki sinema karşılaştırıldığında aşağıdakilerden hangisi ikisinin benzer yönüdür?",
           ["İkisinde de izleyiciler bir perdeye yansıyan görüntüleri izler.", "İkisi de yalnızca radyodan sesli olarak dinlenir.", "İkisinde de görüntüler yalnızca mum ışığıyla oluşturulur.", "İkisi de ilk kez 21. yüzyılda ortaya çıkmıştır."], "A", "orta", "Tip3g", "görselli + karşılaştırma", "resim", f"gorseller/{T}_02.svg", "a",
           "Geleneksel eğlence biçimleri ile günümüz eğlenceleri arasında benzerlikler kurulabilir.", "Gölge oyununda figürlerin görüntüsü perdeye düşer; sinemada da görüntüler perdeye yansıtılır. Cevap A.",
           {"B": "İkisi de görüntüyle izlenir.", "C": "Sinemada görüntüler elektrikli makinelerle oluşturulur.", "D": "Gölge oyunu yüzyıllar öncesine dayanır."}, cizim=cz("sahne", "Gölge oyunu (V04)")))

G[f"{T}_03"] = v09()
S.append(Q("Görselde bir Osmanlı çeşmesinin bölümleri numaralarla işaretlenmiştir. 3 numaralı bölüm, çeşmenin ön yüzündeki küçük metal parçadır.\n\n3 numaralı bölümün işlevi aşağıdakilerden hangisidir?",
           ["Suyun dışarıya akmasını sağlamak", "Çeşmenin yapım tarihini göstermek", "Çeşmeyi yağmur ve güneşten korumak", "Akan suyun birikmesini sağlamak"], "A", "orta", "Tip2b", "görselli + işlev", "resim", f"gorseller/{T}_03.svg", "a",
           "Bir yapının bölümleri farklı işlevlere sahiptir.", "3 numaralı bölüm çeşmenin musluğudur (lüle); suyun akmasını sağlar. Cevap A.",
           {"B": "Yapım tarihi yazı levhasına (kitabe, 1) yazılır.", "C": "Çeşmeyi koruyan bölüm üstteki saçaktır (2).", "D": "Suyun biriktiği bölüm alttaki yalaktır (4)."}, cizim=cz("detay", "Çeşme (V09)")))

G[f"{T}_04"] = v11("Osmanlı'da Mehter Müziği", ("Kaynak: Ders kitabı", "Hazırlayan: Ece"), fs=44)
S.append(Q("Görselde Ece'nin Osmanlı kültürüyle ilgili hazırladığı afiş gösterilmiştir. Öğretmeni afişte bir hata olduğunu söylemiştir.\n\nEce'nin afişindeki hata aşağıdakilerden hangisidir?",
           ["Başlık ile afişteki resimlerin konusu birbiriyle uyumlu değildir.", "Afişin alt kısmına hazırlayanın adı yazılmıştır.", "Afişte yararlanılan kaynak belirtilmiştir.", "Afişin başlığı en üstte büyük harflerle yer almıştır."], "A", "orta", "Tip5b", "görselli + hata bulma", "afiş", f"gorseller/{T}_04.svg", "b",
           "Bir üründe başlık, görsel ve metin aynı konuyu anlatmalıdır.", "Başlık mehter müziğinden söz etmektedir; resimler ise cami ve çini tabaktır. Başlık ile resimler uyumlu değildir. Cevap A.",
           {"B": "Hazırlayanın adını yazmak doğrudur.", "C": "Kaynak belirtmek doğrudur.", "D": "Başlığın üstte olması doğrudur."}, cizim=cz("afiş", "Ece'nin afişi (V11)")))

G[f"{T}_05"] = tablo_svg(["Yapı", "", "İşlevi"], [["I. İmaret", "", "a. Yolcuların konaklaması"], ["II. Darüşşifa", "", "b. Gelip geçenlere su ve şerbet ikram edilmesi"], ["III. Kervansaray", "", "c. Yoksullara yemek verilmesi"], ["IV. Sebil", "", "ç. Hastaların tedavi edilmesi"]], genis=[260, 20, 600], ust="Eşleştirme")
S.append(Q("Tablonun sol sütununda Osmanlı vakıf yapıları, sağ sütununda ise bu yapıların işlevleri karışık olarak verilmiştir.\n\nYapılar ve işlevleri doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?",
           ["I-c, II-ç, III-a, IV-b", "I-a, II-ç, III-c, IV-b", "I-c, II-b, III-a, IV-ç", "I-ç, II-c, III-a, IV-b"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "a",
           "Vakıf yapıları farklı toplumsal ihtiyaçları karşılamıştır.", "İmarette yemek verilir (c), darüşşifada hasta tedavi edilir (ç), kervansarayda yolcu konaklar (a), sebilde su ve şerbet ikram edilir (b). Cevap A.",
           {"B": "İmaret ile kervansarayın işlevleri yer değiştirmiştir.", "C": "Darüşşifa ile sebilin işlevleri yer değiştirmiştir.", "D": "İmaret ile darüşşifanın işlevleri yer değiştirmiştir."}, cizim=cz("tablo", "Eşleştirme", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kaynak", "Sinan'ın eserlerini dönemin yazılı kaynaklarına dayanarak listeleyen akademik bir kitap", {}), ("2. kaynak", "Bir sosyal medya hesabında kaynak gösterilmeden yapılmış bir paylaşım", {}), ("3. kaynak", "Bir arkadaşın aklında kalanları anlattığı kısa bir konuşma", {})], sutun=1, baslik="Kaynak kartları")
S.append(Q("Bir öğrenci, Mimar Sinan'ın yaptığı eserlerin listesine en güvenilir biçimde ulaşmak istemektedir. Kartlarda ulaşabileceği bazı kaynaklar verilmiştir.\n\nÖğrencinin kullanması gereken en güvenilir kaynak hangisidir?",
           ["1. kaynak", "2. kaynak", "3. kaynak", "2. ve 3. kaynak"], "A", "kolay", "Tip3k", "görselli + kaynak değerlendirme", "kart", f"gorseller/{T}_06.svg", "a",
           "Güvenilir kaynak, bilgilerini kanıtlara dayandıran kaynaktır.", "Dönemin yazılı kaynaklarına dayanan akademik kitap en güvenilir kaynaktır. Cevap A.",
           {"B": "Kaynaksız paylaşımlar doğrulanmamış olabilir.", "C": "Hatırlanan bilgiler eksik ya da yanlış olabilir.", "D": "Bu iki kaynak güvenilir değildir."}, cizim=cz("kartlar", "Kaynaklar", "kod (svg)")))

S.append(Q("Osmanlı kültürüyle ilgili şu bilgiler verilmiştir:\n\nI. Selimiye Camii Edirne'dedir.\nII. Karagöz ve Hacivat bir gölge oyunudur.\nIII. Mehter, Osmanlı ordusunun askerî bandosudur.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Kültür unsurlarına ait bilgiler kanıtlarla doğrulanabilir.", "Selimiye Camii Edirne'dedir (I). Karagöz ve Hacivat bir gölge oyunudur (II). Mehter askerî bandodur (III). Üçü de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi Osmanlı'dan günümüze ulaşan somut (elle tutulabilen) kültür mirası örneklerinden biri değildir?",
           ["Meddahların anlattığı hikâyeler", "Edirne'deki Selimiye Camii", "Bir mahalledeki Osmanlı çeşmesi", "Müzedeki bir İznik çinisi tabak"], "A", "orta", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Kültür mirası somut ve somut olmayan olarak ikiye ayrılır.", "Cami, çeşme ve çini tabak elle tutulabilen somut eserlerdir. Meddah hikâyeleri sözlü kültüre ait somut olmayan mirastır. Cevap A.",
           {"B": "Selimiye Camii somut bir mimari eserdir.", "C": "Çeşme somut bir eserdir.", "D": "Çini tabak somut bir eserdir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Pelin", "Ürünümü paylaşırken yalnızca beğenen arkadaşlarımın yorumlarını dinlerim; eleştirileri hiç dikkate almam.", dict(kiz=True, giysi=PAL[1], sac=0))])
S.append(Q("Görselde Pelin'in ürün paylaşmayla ilgili düşüncesi verilmiştir. Pelin'in düşüncesi yanlıştır.\n\nPelin'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Eleştiriler de dinlenmeli, ürün bu görüşlerle geliştirilmelidir.", "Ürün hiç kimseyle paylaşılmamalı, saklanmalıdır.", "Yalnızca öğretmenin yorumları dikkate alınmalıdır.", "Eleştiri gelen ürün hemen bir kenara atılmalıdır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Paylaşılan ürün, gelen geri bildirimlerle geliştirilir.", "Ürün paylaşılırken farklı görüşler ve eleştiriler de dinlenmeli, ürün bu geri bildirimlerle geliştirilmelidir. Cevap A.",
           {"B": "Ürün paylaşılmak için hazırlanır.", "C": "Arkadaşların görüşleri de değerlidir.", "D": "Eleştiriler ürünü geliştirmek için kullanılır."}, cizim=cz("konuşma balonu", "Pelin'in düşüncesi", "kod (svg)")))

S.append(Q("Osmanlı'da her meslekteki esnaf ve zanaatkârlar örgütlenmişti. Bu örgütler ürünlerin kalitesini ve fiyatını denetler, hileli mal satanları cezalandırırdı.\n\nBu denetim olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Kalitesiz ve hileli ürün satışı artardı.", "Ürünlerin kalitesi kendiliğinden artardı.", "Hileli mal satanlar daha çok cezalandırılırdı.", "Fiyatlar her yerde aynı kalırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Esnaf örgütleri üretimde kaliteyi ve güveni sağlamıştır.", "Denetim olmasaydı kalitesiz ve hileli ürünler denetlenmeden satılabilirdi. Cevap A.",
           {"B": "Denetim olmayınca kalite düşebilir.", "C": "Denetim olmayınca ceza da verilmez.", "D": "Denetim olmayınca fiyatlar düzensizleşebilir."}))

S.append(Q("\"Mimar Sinan'ın İstanbul'da yaptığı Süleymaniye Külliyesi'nde cami, medreseler, darüşşifa, imaret, hamam ve dükkânlar bir arada yer alır. Külliyenin giderleri, vakfa ait dükkân ve arazilerin gelirleriyle karşılanırdı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Süleymaniye Külliyesi, vakıf gelirleriyle topluma birçok hizmet sunmuştur.", "Süleymaniye Külliyesi'nde yalnızca ibadet edilir, başka hizmet verilmezdi.", "Külliyenin giderlerini halk her gün para ödeyerek karşılamış olabilir; çünkü hizmetler çok çeşitlidir.", "Süleymaniye Külliyesi Edirne'de bulunmakta ve tek yapıdan oluşmaktadır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Külliyeler vakıf sistemiyle yaşatılmıştır.", "Metinde külliyede birçok hizmet yapısının bulunduğu ve giderlerin vakıf gelirleriyle karşılandığı yazmaktadır. Cevap A.",
           {"B": "Metinde medrese, darüşşifa, imaret gibi yapılar sayılmıştır.", "C": "Metinde giderlerin vakıf gelirleriyle karşılandığı yazmaktadır; halkın ödediği yazmaz. Bu ihtimal metne dayanmaz.", "D": "Metinde külliyenin İstanbul'da olduğu yazmaktadır."}))

S.append(Q("Osmanlı döneminde kitap sayfalarına ve levhalara küçük boyutlu, renkli resimler yapan sanatçıya ne ad verilir?",
           ["Nakkaş", "Hattat", "Meddah", "Mimar"], "A", "orta", "Tip4a", "kavram", "metin", None, "a",
           "Nakkaşlar minyatür ve süsleme sanatının ustalarıdır.", "Küçük boyutlu, renkli resimler (minyatür) yapan sanatçıya nakkaş denir. Cevap A.",
           {"B": "Hattat, hat sanatçısıdır.", "C": "Meddah, hikâye anlatan halk sanatçısıdır.", "D": "Mimar, yapıları tasarlayan kişidir."}))

G[f"{T}_13"] = sutun_grafik("Okul sergisindeki ürünler", ["Afiş", "Maket", "Kitapçık", "Sunum"], [8, 5, 6, 3], eksen="Ürün sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir okulun Osmanlı kültürü sergisinde yer alan ürünlerin sayısı türlerine göre gösterilmiştir.\n\nAfiş ve kitapçık sayılarının toplamı, maket ve sunum sayılarının toplamından kaç fazladır?",
           ["6", "2", "3", "8"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Afiş + kitapçık = 8 + 6 = 14. Maket + sunum = 5 + 3 = 8. 14 − 8 = 6. Cevap A.",
           {"B": "Afiş ile kitapçık arasındaki farktır.", "C": "Afiş ile maket arasındaki farktır.", "D": "Maket ve sunumun toplamıdır."}, cizim=cz("sütun grafik", "Sergi ürünleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Tekneye özel kıvamlı su konur"), ("2", "Su yüzeyine boyalar serpilir"), ("3", "?"), ("4", "Kâğıt kurumaya bırakılır")], yon='yatay')
S.append(Q("Görseldeki akışta Osmanlı'da yaygın olan ebru sanatının yapılış adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kâğıt su yüzeyine bırakılarak desen aktarılır", "Tekne yıkanarak kaldırılır", "Kâğıda kalemle yazı yazılır", "Boyalar fırında pişirilir"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Ebruda su üzerinde oluşan desen kâğıda aktarılır.", "Boyalar serpildikten sonra kâğıt su yüzeyine bırakılır ve desen kâğıda geçer; ardından kâğıt kurutulur. Cevap A.",
           {"B": "Tekne, desen aktarılmadan kaldırılmaz.", "C": "Kâğıda yazı yazmak hat sanatıdır.", "D": "Fırında pişirme çini yapımında kullanılır."}, cizim=cz("akış", "Ebru yapımı", "kod (svg)")))

anahtar_s(S, 3765, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
