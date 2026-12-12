from s6_3_2_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V02", isaret=N(4))
S.append(Q("Görselde İslam bilginlerinin geliştirdiği usturlap gösterilmiştir; numaralar aracın bazı bölümlerini göstermektedir.\n\nBilgi: Usturlapla yıldızların konumu gözlemlenebiliyor, Güneş'in yüksekliği ölçülerek günün saati, namaz vakitleri ve yön belirlenebiliyordu.\n\nBu bilgiye göre usturlabın kullanımı aşağıdakilerden hangisini gösterir?",
           ["Bilimsel bilginin günlük yaşamdaki ihtiyaçlar için de kullanıldığını", "Usturlabın yalnızca bir süs eşyası olduğunu", "Astronominin hukukun bir dalı olduğunu", "Usturlabın yalnızca gece kullanılabildiğini"], "A", "orta", "Tip3g", "görselli + bilgi", "resim", f"gorseller/{T}_01.svg", "c",
           "Bilim araçları günlük yaşamın ihtiyaçlarını karşılamaya da hizmet eder.", "Usturlap hem gökyüzü gözleminde hem de saat, vakit ve yön belirlemede kullanılmıştır. Bilimsel bilgi günlük ihtiyaçlar için de kullanılmıştır. Cevap A.",
           {"B": "Usturlap bir ölçüm aracıdır.", "C": "Astronomi bir bilim dalıdır.", "D": "Bilgide Güneş'in yüksekliğinin de ölçüldüğü belirtilmiştir; gündüz de kullanılır."}, cizim=cz("çizim", "Usturlap (V02)")))

G[f"{T}_02"] = vv("V05", isaret=N(6))
S.append(Q("Kartlarda İslam mimarisine ait bazı yapılar ve yapı bölümleri numaralarla gösterilmiştir.\n\nGenellikle cami avlusunda bulunan, abdest almak için yapılmış musluklu ve çoğunlukla kubbeli yapı hangi numaralı kartta verilmiştir?",
           ["4", "2", "3", "6"], "A", "orta", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_02.svg", "b",
           "Şadırvan, cami avlularında abdest almak için yapılan yapıdır.", "4 numaralı kartta kubbeli, çevresinde musluklar bulunan şadırvan vardır. Cevap A.",
           {"B": "2 numara kervansaraydır.", "C": "3 numara medresedir.", "D": "6 numara minberdir."}, cizim=cz("kartlar", "Mimari (V05)")))

G[f"{T}_03"] = v11({"egitim": "Medrese", "bilim": "Usturlap", "hukuk": "Kadılık", "sanat": "Rasathane", "mimari": "Kubbe"}, merkez="İslam medeniyeti")
S.append(Q("Görseldeki kavram haritasında simgeler alanları göstermektedir: kitap eğitim, usturlap bilim, terazi hukuk, hat çerçevesi sanat, cami mimari. Kutulara her alanla ilgili birer örnek yazılmıştır, ancak örneklerden biri yanlış alana yazılmıştır.\n\nYanlış yazılan örnek ve yazılması gereken alan aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Rasathane – Bilim", "Kadılık – Sanat", "Medrese – Hukuk", "Kubbe – Eğitim"], "A", "orta", "Tip3d", "görselli + düzeltme", "şema", f"gorseller/{T}_03.svg", "b",
           "Rasathane, gökyüzü gözlemlerinin yapıldığı bir bilim merkezidir.", "Rasathane sanat alanının (hat çerçevesi) yanına yazılmıştır; oysa bilim alanıyla ilgilidir. Cevap A.",
           {"B": "Kadılık doğru alana, hukuka yazılmıştır.", "C": "Medrese doğru alana, eğitime yazılmıştır.", "D": "Kubbe doğru alana, mimariye yazılmıştır."}, cizim=cz("kavram haritası", "Alanlar (V11)")))

G[f"{T}_04"] = kartlar([("Meraga Rasathanesi", "XIII. yüzyıl", {}), ("Beytülhikme", "IX. yüzyıl", {}), ("Kubbetü's-Sahra", "VII. yüzyıl", {}), ("Nizamiye Medreseleri", "XI. yüzyıl", {})], sutun=2)
S.append(Q("Kartlarda İslam medeniyetine ait bazı eser ve kurumlar, yapıldıkları yüzyıllarla birlikte verilmiştir.\n\nBu eser ve kurumların eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?",
           ["Kubbetü's-Sahra – Beytülhikme – Nizamiye Medreseleri – Meraga Rasathanesi", "Beytülhikme – Kubbetü's-Sahra – Nizamiye Medreseleri – Meraga Rasathanesi", "Kubbetü's-Sahra – Nizamiye Medreseleri – Beytülhikme – Meraga Rasathanesi", "Meraga Rasathanesi – Nizamiye Medreseleri – Beytülhikme – Kubbetü's-Sahra"], "A", "orta", "Tip5c", "görselli + sıralama", "kart", f"gorseller/{T}_04.svg", "a",
           "Yüzyıllar küçükten büyüğe sıralanarak kronolojik sıra bulunur.", "VII (Kubbetü's-Sahra), IX (Beytülhikme), XI (Nizamiye), XIII (Meraga). Cevap A.",
           {"B": "Kubbetü's-Sahra (VII) Beytülhikme'den (IX) eskidir.", "C": "Beytülhikme (IX) Nizamiye'den (XI) eskidir.", "D": "Bu sıralama yeniden eskiye doğrudur."}, cizim=cz("bilgi kartları", "Yüzyıllar", "kod (svg)")))

G[f"{T}_05"] = tablo_svg(["Zaman", "Olay"], [["1025 dolayı", "İbn Sina, El-Kanun fi't-Tıb'ı Arapça olarak tamamladı."], ["XII. yüzyıl", "Eser İspanya'da (Tuleytula) Latinceye çevrildi."], ["1473", "Eser Avrupa'da matbaada basıldı."], ["XVII. yüzyıl", "Eser Avrupa'daki bazı tıp okullarında hâlâ okutuluyordu."]], genis=[220, 760], ust="Bir eserin yolculuğu")
S.append(Q("Tabloda İbn Sina'nın El-Kanun fi't-Tıb adlı eserinin yazıldıktan sonra geçirdiği bazı aşamalar verilmiştir.\n\nTablodaki bilgilere göre aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Eser yüzyıllar boyunca farklı toplumlarda kullanılarak ortak mirasın bir parçası olmuştur.", "Eser yazıldıktan kısa süre sonra unutulmuştur.", "Eser yalnızca Arapça bilenler tarafından okunmuştur.", "Eser yalnızca İslam dünyasında okutulmuştur."], "A", "orta", "Tip3b", "tablolu + çıkarım", "tablo", f"gorseller/{T}_05.svg", "c",
           "Farklı toplumlarda uzun süre kullanılan eserler insanlığın ortak mirasına dönüşür.", "Eser Latinceye çevrilmiş, Avrupa'da basılmış ve yaklaşık altı yüzyıl sonra bile okutulmuştur. Cevap A.",
           {"B": "Eser yüzyıllar sonra bile okutulmuştur.", "C": "Eser Latinceye çevrilmiştir.", "D": "Eser Avrupa'da da okutulmuştur."}, cizim=cz("tablo", "El-Kanun'un yolculuğu", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Darüşşifa", ["Hastalar tedavi edilir.", "Hekimler yetiştirilir.", "Vakıf gelirleriyle desteklenir."]), ("Medrese", ["Öğrencilere ders verilir.", "Bilginler yetiştirilir.", "Vakıf gelirleriyle desteklenir."]))
S.append(Q("Görselde İslam medeniyetindeki iki kurum karşılaştırılmıştır.\n\nKarşılaştırmaya göre bu iki kurumun ortak özelliği aşağıdakilerden hangisidir?",
           ["İkisinde de eğitim verilmesi ve vakıf gelirleriyle desteklenmeleri", "İkisinde de hastaların tedavi edilmesi", "İkisinin de yalnızca devlet hazinesinden desteklenmesi", "İkisinin de ticaret yolları üzerinde kurulması"], "A", "orta", "Tip5d", "görselli + karşılaştırma", "tablo", f"gorseller/{T}_06.svg", "b",
           "Kurumlar ortak özelliklerine göre karşılaştırılabilir.", "Darüşşifada hekimler, medresede bilginler yetiştirilir; ikisi de vakıf gelirleriyle desteklenir. Cevap A.",
           {"B": "Medresede hasta tedavi edilmez.", "C": "İkisinin de vakıf gelirleriyle desteklendiği belirtilmiştir.", "D": "Görselde ticaret yollarıyla ilgili bilgi yoktur."}, cizim=cz("karşılaştırma", "Darüşşifa ve medrese", "kod (svg)")))

S.append(Q("Hat sanatı ile ilgili şu ifadeler verilmiştir:\n\nI. Yazının belirli kurallara göre güzel yazılmasıdır.\nII. Kitapların ve yapıların süslenmesinde kullanılmıştır.\nIII. Gökyüzü gözlemlerinde kullanılan bir yöntemdir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve III", "I ve II"], "D", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Hat, yazıyı sanat eserine dönüştüren bir sanattır.", "Hat yazının güzel yazılmasıdır (I); kitaplarda ve yapıların duvarlarında süsleme olarak kullanılmıştır (II). Gökyüzü gözlemiyle ilgisi yoktur (III yanlış). Cevap D.",
           {"A": "II de doğrudur.", "B": "III yanlıştır.", "C": "III yanlış, II doğrudur."}))

S.append(Q("İslam medeniyetinde darüşşifalar önemli sağlık kurumlarıydı.\n\nDarüşşifalarla ilgili aşağıdakilerden hangisi söylenemez?",
           ["Yalnızca zengin hastalar tedavi edilmiştir.", "Hastalar tedavi edilmiştir.", "Tıp eğitimi de verilmiştir.", "Vakıf gelirleriyle desteklenmiştir."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Darüşşifalarda tedavi çoğunlukla ücretsizdi ve herkese açıktı.", "Darüşşifalar vakıflarla desteklendiğinden zengin-yoksul ayrımı yapılmadan hastalar tedavi edilirdi. Cevap A.",
           {"B": "Darüşşifalar hastanedir.", "C": "Darüşşifalarda hekimler de yetiştirilirdi.", "D": "Giderleri vakıf gelirleriyle karşılanırdı."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Defne", "Bence İslam medeniyetinin insanlığa en değerli katkısı mimaridir.", dict(kiz=True, giysi=PAL[5], sac=0))])
S.append(Q("Görselde Defne'nin İslam medeniyetinin katkıları hakkında söylediği verilmiştir.\n\nDefne'nin ifadesiyle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Bir görüştür; başka biri bilimi ya da eğitimi daha değerli bulabilir.", "Herkesin kabul ettiği kanıtlanmış bir bilgidir.", "Yanlış bir bilgidir; çünkü İslam medeniyetinde mimari eser yoktur.", "Bilimsel bir yasadır; değiştirilemez."], "A", "orta", "Tip4c", "görselli + yargı", "konuşma", f"gorseller/{T}_09.svg", "c",
           "\"En değerli\" gibi değerlendirme içeren ifadeler görüş bildirir.", "\"Bence\" ve \"en değerli\" ifadeleri kişisel değerlendirme bildirir; bu bir görüştür. Cevap A.",
           {"B": "Değerlendirme içeren ifadeler kanıtlanmış bilgi değildir.", "C": "İslam medeniyetinin pek çok mimari eseri vardır.", "D": "Kişisel görüşler bilimsel yasa değildir."}, cizim=cz("konuşma balonu", "Defne'nin görüşü", "kod (svg)")))

S.append(Q("İslam medeniyetinde medrese, darüşşifa, kervansaray, kütüphane ve çeşme gibi pek çok yapı vakıflar aracılığıyla kurulmuş ve giderleri vakıf gelirleriyle karşılanmıştır.\n\nVakıflar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Eğitim, sağlık ve konaklama gibi hizmetlerin sürdürülmesi zorlaşırdı.", "Medreselerde okutulan dersler tamamen değişirdi.", "Bütün yapılar yıkılırdı.", "İnsanlar hiç ticaret yapmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Vakıflar toplumun ortak ihtiyaçlarının karşılanmasını sağlamıştır.", "Bu yapıların giderleri vakıflarca karşılandığından vakıflar olmasaydı eğitim, sağlık ve konaklama hizmetleri zorlaşırdı. Cevap A.",
           {"B": "Vakıflar derslerin içeriğini değil, kurumların giderlerini karşılardı.", "C": "Bu aşırı bir genellemedir.", "D": "Ticaret vakıflardan bağımsız olarak yapılırdı."}))

S.append(Q("IX. yüzyılda yaşayan Harezmi'nin matematik kitapları XII. yüzyılda Latinceye çevrilmiştir. Avrupalılar onun adını \"Algoritmi\" biçiminde yazmış; bugün kullanılan \"algoritma\" sözcüğü bu addan gelmektedir.\n\nBu bilgilerden İslam medeniyetinin ortak mirasa katkısıyla ilgili en uygun yargı aşağıdakilerden hangisidir?",
           ["İslam bilginlerinin matematik çalışmaları, günümüzde de kullanılan kavram ve yöntemlerin oluşmasına katkı sağlamıştır.", "Harezmi'nin kitapları yalnızca kendi döneminde okunmuş, bu nedenle günümüze hiçbir etkisi kalmamıştır.", "Harezmi'nin adının bir sözcüğe dönüşmesi, onun en çok dil bilimi alanında çalıştığını ve matematikle az ilgilendiğini gösterir.", "Harezmi'nin eserleri yalnızca dil öğrenmek için çevrilmiş, matematik bilgisi Avrupa'ya hiç ulaşmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Bilim insanlarının çalışmaları sonraki dönemleri ve farklı toplumları etkiler.", "Harezmi'nin eserlerinin çevrilmesi ve adının günümüzdeki bir kavrama dönüşmesi, çalışmalarının bugün de etkili olduğunu gösterir. Cevap A.",
           {"B": "Eserler yüzyıllar sonra çevrilmiş ve günümüze etki etmiştir.", "C": "Harezmi matematik alanında çalışmıştır; adı matematik eserleri sayesinde tanınmıştır.", "D": "Çevrilen kitaplar matematik kitaplarıdır."}))

S.append(Q("El yazması kitaplarda metni anlatmak ya da süslemek için yapılan küçük boyutlu resimlere ne ad verilir?",
           ["Minyatür", "Hat", "Tezhip", "Çini"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Minyatür, kitaplardaki küçük boyutlu resim sanatıdır.", "El yazması kitaplardaki küçük resimlere minyatür denir. Cevap A.",
           {"B": "Hat yazının güzel yazılması sanatıdır.", "C": "Tezhip sayfaları altın ve desenlerle süsleme sanatıdır; resim değildir.", "D": "Çini desenli pişmiş toprak kaplamadır."}))

G[f"{T}_13"] = v08()
S.append(Q("Bir okulun öğrencileri müze gezisinden sonra \"En çok ilgimi çeken alan\" anketini doldurmuştur. Grafikteki simgeler soldan sağa mimari (cami), bilim (usturlap), sanat (hat çerçevesi), eğitim (kitap) ve hukuk (terazi) alanlarını göstermektedir.\n\nMimariyi seçen öğrenci sayısı, hukuku seçen öğrenci sayısının kaç katıdır?",
           ["4", "3", "9", "12"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikte iki değer bölme işlemiyle karşılaştırılır.", "Mimari 12, hukuk 3 öğrencidir. 12 ÷ 3 = 4. Cevap A.",
           {"B": "Bilim (9) ile hukukun (3) oranıdır.", "C": "Mimari ile hukukun farkıdır.", "D": "Mimariyi seçenlerin sayısıdır."}, cizim=cz("sütun grafik", "Gezi anketi (V08)")))

G[f"{T}_14"] = akis([("1", "Kâğıdın hazırlanması"), ("2", "Hattatın metni yazması"), ("3", "?"), ("4", "Kitabın ciltlenmesi")], yon='yatay')
S.append(Q("Görseldeki akışta İslam medeniyetinde el yazması bir kitabın hazırlanma aşamaları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Sayfaların tezhiple süslenmesi", "Kâğıdın hazırlanması", "Kitabın Latinceye çevrilmesi", "Kitabın kütüphanede okunması"], "A", "orta", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "c",
           "El yazması kitaplar yazı, süsleme ve cilt aşamalarından geçerek hazırlanır.", "Hattat metni yazdıktan sonra sayfalar tezhiple süslenir, en son kitap ciltlenir. Cevap A.",
           {"B": "Kâğıt 1. adımda hazırlanmıştır.", "C": "Çeviri kitabın hazırlanma aşaması değildir; kitap hazırlandıktan sonra yapılabilir.", "D": "Kitap ciltlendikten sonra okunur."}, cizim=cz("akış", "Kitap hazırlama", "kod (svg)")))

anahtar_s(S, 3205, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
