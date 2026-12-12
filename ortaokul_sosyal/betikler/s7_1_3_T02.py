from s7_1_3_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v04()
S.append(Q("Görselde bir okulun bahçesinde deprem bölgesindeki öğrenciler için kurulan bağış standı gösterilmiştir. Öğretmen, Can ve Defne'ye kampanyayı anlatmaktadır.\n\nBu kampanya öğrencilere en çok hangi değeri kazandırır?",
           ["Dayanışma", "Tasarruf", "Bilimsellik", "Estetik"], "A", "kolay", "Tip3b", "görselli + değer", "resim", f"gorseller/{T}_01.svg", "d",
           "Bağış kampanyaları dayanışma değerini geliştirir.", "Öğrenciler, afetten etkilenen yaşıtlarına yardım etmek için bir araya gelmektedir; bu dayanışmadır. Cevap A.",
           {"B": "Kampanyanın amacı para biriktirmek değil yardım etmektir.", "C": "Bilimsellik araştırma ve kanıtla ilgilidir.", "D": "Estetik güzellik anlayışıyla ilgilidir."}, cizim=cz("sahne", "Bağış standı (V04)")))

G[f"{T}_02"] = v06(aciklama=("Çanakkale Savaşı", "Kurtuluş Savaşı", "Kıbrıs Barış Harekâtı", "Marmara Depremi", "Kahramanmaraş merkezli depremler"))
S.append(Q("Zaman şeridinde Türk toplumunun birlik ve dayanışma gösterdiği bazı olaylar yıllarıyla verilmiştir.\n\nZaman şeridindeki olaylardan kaç tanesi doğal afettir?",
           ["2", "1", "3", "5"], "A", "kolay", "Tip5c", "zaman şeridi + sınıflama", "zaman şeridi", f"gorseller/{T}_02.svg", "c",
           "Depremler doğal afettir; savaşlar ve harekâtlar değildir.", "1999 Marmara Depremi ve 2023 Kahramanmaraş merkezli depremler doğal afettir. Diğer üçü savaş ve harekâttır. Cevap A.",
           {"B": "İki deprem vardır.", "C": "Kıbrıs Barış Harekâtı doğal afet değildir.", "D": "Savaşlar doğal afet değildir."}, cizim=cz("zaman şeridi", "Olaylar (V06)")))

G[f"{T}_03"] = v07()
S.append(Q("Haritada 1 numara Kıbrıs Adası'nı, 2 numara Anadolu'yu göstermektedir.\n\nHaritaya göre Kıbrıs'ın Türkiye için önemli olmasının nedenlerinden biri aşağıdakilerden hangisidir?",
           ["Adanın Anadolu'ya çok yakın olması", "Adanın Karadeniz'de bulunması", "Adanın Anadolu'ya kara yoluyla bağlı olması", "Adanın Ege Denizi'nin kuzeyinde bulunması"], "A", "orta", "Tip3h", "harita + konum", "harita", f"gorseller/{T}_03.svg", "b",
           "Kıbrıs, Anadolu'nun hemen güneyinde, Akdeniz'dedir.", "Haritada Kıbrıs'ın Anadolu'nun güney kıyılarına çok yakın olduğu görülmektedir. Bu yakınlık adayı Türkiye için önemli kılar. Cevap A.",
           {"B": "Kıbrıs Akdeniz'dedir.", "C": "Kıbrıs bir adadır; karayla bağlantısı yoktur.", "D": "Kıbrıs Doğu Akdeniz'dedir."}, cizim=cz("harita", "Kıbrıs (V07)")))

G[f"{T}_04"] = v10()
S.append(Q("Görselde 1 numaralı panelde geçmişte cepheye malzeme taşıyan bir kağnı, 2 numaralı panelde günümüzde yardım kolileri taşıyan bir kamyon gösterilmiştir.\n\nİki panel karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?",
           ["Dayanışmada kullanılan araçlar değişse de birbirine destek olma tutumu sürmektedir.", "Geçmişte toplumda hiç dayanışma görülmemiştir.", "Günümüzde yardımlar yalnızca hayvanlarla taşınmaktadır.", "Teknoloji geliştikçe dayanışma ortadan kalkmıştır."], "A", "orta", "Tip2b", "görselli + karşılaştırma", "resim", f"gorseller/{T}_04.svg", "c",
           "Değişen araçlara rağmen dayanışma tutumu süreklidir.", "Her iki panelde de ihtiyaç duyulan yere malzeme taşınmaktadır; yalnızca kullanılan araç değişmiştir. Dayanışma tutumu sürmektedir. Cevap A.",
           {"B": "1. panel geçmişteki dayanışmayı gösterir.", "C": "2. panelde kamyon kullanılmaktadır.", "D": "2. panel günümüzde de dayanışmanın sürdüğünü gösterir."}, cizim=cz("2 panel", "Geçmiş ve günümüz (V10)")))

G[f"{T}_05"] = tablo_svg(["Tutum", "Örnek"], [["I. Yardımlaşma", "a) Millî bayramlarda evlere bayrak asılması"], ["II. Millî bilinç", "b) Yanan ormanlar için fidan bağışlanması"], ["III. Çevre duyarlılığı", "c) Depremden sonra komşuların birlikte çadır kurması"]], genis=[260, 600], ust="Tutumlar ve örnekler")
S.append(Q("Tabloda bazı tutumlar ve bu tutumlara ilişkin örnekler karışık olarak verilmiştir.\n\nTutumlar ile örnekler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-c, II-a, III-b", "I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Her tutum, onu en iyi yansıtan davranışla eşleşir.", "Komşuların birlikte çadır kurması yardımlaşmadır (I-c). Bayrak asmak millî bilinci yansıtır (II-a). Fidan bağışı çevre duyarlılığıdır (III-b). Cevap A.",
           {"B": "Bayrak asmak yardımlaşma değil millî bilinç örneğidir.", "C": "Fidan bağışı çevre duyarlılığıdır, yardımlaşma değildir.", "D": "Fidan bağışı çevre duyarlılığı, bayrak asmak millî bilinç örneğidir."}, cizim=cz("tablo", "Tutumlar", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("1999 Marmara Depremi", ["Ülkenin dört bir yanından gönüllüler bölgeye gitti.", "Yurt dışından da arama kurtarma ekipleri geldi.", "Sonrasında afetlere hazırlık eğitimleri arttı."]), ("2023 depremleri", ["On bir il depremlerden etkilendi.", "Ülkenin her yerinden gönüllüler bölgeye ulaştı.", "Okullarda ve mahallelerde yardım kolileri hazırlandı."]))
S.append(Q("Görselde iki depremden sonra yaşananlarla ilgili bazı bilgiler verilmiştir.\n\nİki depremde de görülen ortak tutum aşağıdakilerden hangisidir?",
           ["Ülkenin farklı yerlerinden gönüllülerin bölgeye yardıma gitmesi", "On bir ilin depremden etkilenmesi", "Yalnızca yurt dışından yardım gelmesi", "Deprem sonrasında yardım kolisi hazırlanmaması"], "A", "orta", "Tip3g", "görselli + karşılaştırma", "kart", f"gorseller/{T}_06.svg", "c",
           "Gönüllülük iki afette de görülen ortak tutumdur.", "Her iki listede de ülkenin farklı yerlerinden gönüllülerin bölgeye gittiği belirtilmiştir. Cevap A.",
           {"B": "On bir ilin etkilenmesi yalnızca 2023 depremleri için verilmiştir.", "C": "Yurt içinden de gönüllüler bölgeye gitmiştir.", "D": "2023'te yardım kolileri hazırlanmıştır."}, cizim=cz("karşılaştırma", "İki deprem", "kod (svg)")))

S.append(Q("Aşağıdaki olaylardan hangileri savaş dönemlerinde halkın orduya destek vermesine örnektir?\n\nI. Kağnılarla cepheye cephane taşınması\nII. Tekâlif-i Milliye Emirleri ile halkın orduya yiyecek ve giyecek vermesi\nIII. Orman yangınlarından sonra yanan alanlara fidan dikilmesi",
           ["I ve II", "Yalnız III", "I ve III", "II ve III"], "A", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "b",
           "Savaş dönemindeki destek, cepheye ve orduya yöneliktir.", "Kağnılarla cephane taşınması ve Tekâlif-i Milliye ile orduya mal verilmesi Kurtuluş Savaşı yıllarında yaşanmıştır. Fidan dikimi bir çevre sorununa karşı gösterilen tutumdur. Cevap A.",
           {"B": "III savaşla ilgili değildir.", "C": "III savaşla ilgili değildir; II ise savaş dönemine aittir.", "D": "III savaşla ilgili değildir; I ise savaş dönemine aittir."}))

S.append(Q("Aşağıdakilerden hangisi afetlerden sonra toplumsal birlikteliği güçlendiren davranışlardan biri değildir?",
           ["Doğruluğu kontrol edilmemiş yardım çağrılarını sosyal medyada paylaşmak", "Yaşadığı yerdeki yardım toplama noktalarında gönüllü çalışmak", "Kan bağışı kampanyalarına katılmak", "Eğitim alarak gönüllü çalışmalara katılmak"], "A", "orta", "Tip3a", "olumsuz + değerlendirme", "metin", None, "d",
           "Yanlış bilgi yardımların yanlış yönlenmesine yol açar.", "Doğruluğu kontrol edilmemiş çağrılar karışıklığa, yardımların yanlış yere gitmesine ve güvensizliğe yol açabilir. Diğerleri birlikteliği güçlendirir. Cevap A.",
           {"B": "Yardım toplama noktalarında çalışmak yardımları hızlandırır.", "C": "Kan bağışı afetzedelere doğrudan yardımdır.", "D": "Eğitimli gönüllüler çalışmalara katkı sağlar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Bölgede neye ihtiyaç olduğunu öğrenmeden elimizdeki her şeyi hemen gönderelim.", dict(kiz=True, giysi=PAL[2], sac=1)), ("Kaan", "Yetkili kurumların açıkladığı ihtiyaç listesine göre bağış yapalım.", dict(kiz=False, giysi=PAL[0], sac=0)), ("Nil", "Yardım işini başkalarına bırakalım; nasılsa birileri yardım eder.", dict(kiz=True, giysi=PAL[4], sac=2))])
S.append(Q("Görselde, depremden etkilenen bölgeye yardım etmek isteyen üç öğrencinin önerileri verilmiştir.\n\nHangi öğrencinin önerisi en uygundur?",
           ["Kaan", "Ece", "Nil", "Ece ve Nil"], "A", "kolay", "Tip3k", "görselli + seçme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Yardımlar ihtiyaca göre ve düzenli biçimde yapılmalıdır.", "İhtiyaç listesine göre bağış yapmak, yardımların gerçekten gerekli olan yere ulaşmasını sağlar. Cevap A.",
           {"B": "İhtiyaç bilinmeden gönderilen eşyalar kullanılamayabilir.", "C": "Yardımı başkalarına bırakmak sorumluluktan kaçmaktır.", "D": "İki öğrencinin önerisi de uygun değildir."}, cizim=cz("konuşma balonları", "Öneriler", "kod (svg)")))

S.append(Q("1925 yılında kurulan Türk Tayyare Cemiyeti, halktan topladığı bağışlarla ordu için uçak alınmasını sağlamıştır.\n\nHalk bu kampanyaya katılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Uçak alımı için gereken kaynağın bulunması zorlaşırdı.", "Orduya daha çok uçak alınırdı.", "Cemiyet daha fazla bağış toplardı.", "Halkın ülke savunmasına katkısı artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Kampanyanın başarısı halkın katılımına bağlıydı.", "Uçaklar halkın bağışlarıyla alınmıştır. Halk katılmasaydı gereken para bulunamaz, uçak alımı zorlaşırdı. Cevap A.",
           {"B": "Bağış azalınca alınan uçak sayısı da azalırdı.", "C": "Halk katılmasaydı bağış azalırdı.", "D": "Katılım olmasaydı halkın katkısı azalırdı."}))

S.append(Q("\"2020 yılında yaşanan salgında, geliri azalan aileler için bir yardım kampanyası başlatıldı. Kampanyaya kısa sürede ülkenin her yerinden çok sayıda vatandaş bağış yaptı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Türk toplumu yalnızca savaş ve afetlerde değil, salgın gibi farklı zor zamanlarda da dayanışma gösterebilir.", "Kampanyaya bağış yapanların hepsi aynı şehirde yaşamaktadır; çünkü kampanya kısa sürede büyük ilgi görmüştür.", "Kampanyaya bağış yapanların çoğu sağlık çalışanı olabilir; çünkü salgın döneminde en çok onlar çalışmıştır.", "Salgın döneminde ailelerin hiçbirinin geliri değişmemiş, kampanya yalnızca eski bir gelenek olarak her yıl aynı biçimde sürdürülmüştür."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Dayanışma farklı türdeki millî meselelerde de görülür.", "Metin, bir salgında geliri azalan aileler için ülkenin her yerinden bağış yapıldığını anlatır. Bu, dayanışmanın salgın gibi farklı zor zamanlarda da görüldüğünü gösterir. Cevap A.",
           {"B": "Metinde bağışların ülkenin her yerinden yapıldığı belirtilmiştir.", "C": "Metinde bağış yapanların mesleklerine dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metin, geliri azalan aileler olduğunu söylemektedir."}))

S.append(Q("Kişinin kendi çıkarından ve rahatından vazgeçerek başkaları ya da toplum için özveride bulunmasına ne ad verilir?",
           ["Fedakârlık", "Hoşgörü", "Girişimcilik", "Saygı"], "A", "kolay", "Tip4a", "kavram", "metin", None, "b",
           "Fedakârlık, kendinden vazgeçerek başkası için çalışmaktır.", "Kendi çıkarından ve rahatından vazgeçip başkaları için özveride bulunmak fedakârlıktır. Cevap A.",
           {"B": "Hoşgörü, farklılıklara anlayış göstermektir.", "C": "Girişimcilik, yeni bir iş kurmak için risk almaktır.", "D": "Saygı, başkalarının değerine önem vermektir."}))

G[f"{T}_13"] = sutun_grafik("Bir mahallede kan bağışı kampanyasına katılanlar", ["Pazartesi", "Salı", "Çarşamba", "Perşembe"], [15, 25, 40, 30], eksen="Kişi sayısı", ymax=50, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir mahallede düzenlenen kan bağışı kampanyasına katılanların sayısı günlere göre gösterilmiştir.\n\nKatılımın en çok olduğu gün ile en az olduğu gün arasındaki fark kaçtır?",
           ["25", "40", "15", "10"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Fark, en büyük değerden en küçük değerin çıkarılmasıyla bulunur.", "En çok katılım Çarşamba (40), en az katılım Pazartesi (15) günüdür. 40 − 15 = 25. Cevap A.",
           {"B": "En çok katılımın olduğu günün değeridir.", "C": "En az katılımın olduğu günün değeridir.", "D": "Çarşamba ile Perşembe arasındaki farktır."}, cizim=cz("sütun grafik", "Kan bağışı", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Gönüllü başvurusu"), ("2", "?"), ("3", "Bölgeye gidiş"), ("4", "Ekiple çalışma")], yon='yatay')
S.append(Q("Görseldeki akışta, afet bölgesinde gönüllü olarak çalışmak isteyen bir kişinin izlemesi gereken adımlar gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Afet eğitimi alınır", "Başvuru iptal edilir", "Bölgeden geri dönülür", "Ekip dağıtılır"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Gönüllüler bölgeye gitmeden önce eğitim almalıdır.", "Afet bölgesinde güvenli ve etkili çalışabilmek için gönüllüler başvurudan sonra eğitim almalı, ardından bölgeye gidip ekiple çalışmalıdır. Cevap A.",
           {"B": "Başvuru iptal edilirse bölgeye gidilemez.", "C": "Henüz bölgeye gidilmemiştir.", "D": "Ekip dağıtılırsa ekiple çalışılamaz."}, cizim=cz("akış", "Gönüllülük adımları", "kod (svg)")))

anahtar_s(S, 3712, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
