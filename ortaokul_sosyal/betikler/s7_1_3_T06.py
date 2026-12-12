from s7_1_3_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V05", bant={0: "Kırmızı: depremlerden etkilenen iller · Oklar: yardım gönderilen yönler"})
S.append(Q("Haritada 6 Şubat 2023 depremlerinden etkilenen 11 il kırmızıyla, bu bölgeye farklı illerden gönderilen yardımlar oklarla gösterilmiştir.\n\nDepremlerin etkilediği alanın genişliği düşünüldüğünde aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["Bu kadar geniş bir alandaki ihtiyaçların karşılanması için ülkenin her yerinden destek gerekmiştir.", "Depremler yalnızca tek bir şehri etkilemiştir.", "Yardımlar yalnızca deprem bölgesindeki illerden gelmiştir.", "Depremden etkilenen illerin hepsi Karadeniz kıyısındadır."], "A", "orta", "Tip3e", "harita + değerlendirme", "harita", f"gorseller/{T}_01.svg", "d",
           "Geniş alanı etkileyen afetler ülke çapında dayanışma gerektirir.", "Haritada çok sayıda il kırmızıyla gösterilmiştir ve oklar ülkenin farklı yerlerinden bölgeye uzanır. Geniş bir alandaki ihtiyaçlar için bütün ülke seferber olmuştur. Cevap A.",
           {"B": "Haritada 11 il etkilenmiş olarak gösterilmiştir.", "C": "Okların bir kısmı bölgeye uzak illerden çıkmaktadır.", "D": "Etkilenen iller ülkenin güneyindedir."}, cizim=cz("harita", "2023 depremleri (V05)")))

G[f"{T}_02"] = v07()
S.append(Q("Haritada 1 numara Kıbrıs Adası'nı, 2 numara Anadolu'yu göstermektedir.\n\nTürkiye'nin 1974 yılında 1 numaralı adada gerçekleştirdiği harekâtın temel amacı aşağıdakilerden hangisidir?",
           ["Adadaki Türklerin can ve mal güvenliğini sağlamak", "Adayı turizme açmak", "Adadaki madenleri işletmek", "Adaya giden deniz yollarını kapatmak"], "A", "orta", "Tip2c", "harita + bilgi", "harita", f"gorseller/{T}_02.svg", "b",
           "Kıbrıs Barış Harekâtı, Kıbrıs Türklerinin güvenliği için yapılmıştır.", "1974'te Kıbrıs Türklerinin can güvenliği tehlikeye girmiş, Türkiye Kıbrıs Barış Harekâtı'nı onların güvenliğini sağlamak için gerçekleştirmiştir. Cevap A.",
           {"B": "Harekâtın amacı turizm değildir.", "C": "Harekâtın amacı ekonomik değildir.", "D": "Harekâtın amacı adadaki Türklerin güvenliğidir."}, cizim=cz("harita", "Kıbrıs (V07)")))

G[f"{T}_03"] = v10()
S.append(Q("Görselde 1 numaralı panelde geçmişte cepheye malzeme taşıyan bir kağnı, 2 numaralı panelde günümüzde yardım kolileri taşıyan bir kamyon gösterilmiştir.\n\nBu iki panelden yola çıkılarak gelecekle ilgili aşağıdaki önermelerden hangisi yapılabilir?",
           ["Gelecekte oluşabilecek bir millî mesele karşısında da toplum, dönemin imkânlarını kullanarak dayanışma gösterebilir.", "Gelecekte dayanışmaya hiç gerek kalmayacaktır.", "Gelecekte yardımlar yalnızca kağnılarla taşınacaktır.", "Teknoloji geliştikçe dayanışma ortadan kalkacaktır."], "A", "orta", "Tip3j", "görselli + önerme", "resim", f"gorseller/{T}_03.svg", "ç",
           "Araçlar değişse de dayanışma tutumu sürer.", "Geçmişte kağnı, günümüzde kamyon kullanılmış; ama her iki dönemde de toplum dayanışma göstermiştir. Gelecekte de dönemin imkânlarıyla dayanışma gösterilebileceği önerilebilir. Cevap A.",
           {"B": "Paneller dayanışmanın her dönemde sürdüğünü gösterir.", "C": "Araçlar zamanla değişmiştir.", "D": "2. panel teknolojinin dayanışmayı kolaylaştırdığını gösterir."}, cizim=cz("2 panel", "Geçmiş ve günümüz (V10)")))

G[f"{T}_04"] = v12("Fidan dikimi", fs=44)
S.append(Q("Görseldeki kavram haritasında ortadaki bayrak millî birliği simgelemektedir. Sağ alttaki kutuya \"Fidan dikimi\" yazılmıştır. Diğer kutulardaki kumbara, kağnı ve koli simgeleri ise Türk toplumunun farklı dönemlerde gösterdiği tutumları anlatmaktadır.\n\nBu simgeler aşağıdakilerin hangisinde doğru olaylarla eşleştirilmiştir?",
           ["Kumbara: uçak bağışı kampanyası · Kağnı: Kurtuluş Savaşı'nda cepheye destek · Koli: deprem yardımları", "Kumbara: Kurtuluş Savaşı'nda cepheye destek · Kağnı: deprem yardımları · Koli: uçak bağışı kampanyası", "Kumbara: deprem yardımları · Kağnı: uçak bağışı kampanyası · Koli: Kurtuluş Savaşı'nda cepheye destek", "Kumbara: uçak bağışı kampanyası · Kağnı: deprem yardımları · Koli: Kurtuluş Savaşı'nda cepheye destek"], "A", "orta", "Tip2d", "görselli + eşleştirme", "şema", f"gorseller/{T}_04.svg", "b",
           "Her simge bir dönemin dayanışma biçimini gösterir.", "Kumbara bağış kampanyalarını, kağnı Kurtuluş Savaşı'nda cepheye taşımacılığı, koli ise afet yardımlarını simgeler. Cevap A.",
           {"B": "Kağnı Kurtuluş Savaşı'na, koli afet yardımlarına aittir.", "C": "Kumbara bağış kampanyasını simgeler.", "D": "Kağnı Kurtuluş Savaşı'na, koli deprem yardımlarına aittir."}, cizim=cz("kavram haritası", "Millî birlik (V12)")))

G[f"{T}_05"] = tablo_svg(["Olay", "Yıl"], [["Çanakkale Savaşı", "1915"], ["Türk Tayyare Cemiyeti'nin kurulması", "1925"], ["Kıbrıs Barış Harekâtı", "1974"], ["Marmara Depremi", "1999"]], genis=[520, 200], ust="Olaylar ve yılları")
S.append(Q("Tabloda Türk toplumunun birlik ve dayanışma gösterdiği bazı olaylar yıllarıyla birlikte verilmiştir.\n\nTablodaki olaylardan hangi ikisi arasında 74 yıl vardır?",
           ["Türk Tayyare Cemiyeti'nin kurulması ile Marmara Depremi", "Çanakkale Savaşı ile Kıbrıs Barış Harekâtı", "Çanakkale Savaşı ile Marmara Depremi", "Kıbrıs Barış Harekâtı ile Marmara Depremi"], "A", "orta", "Tip5d", "tablolu + işlem", "tablo", f"gorseller/{T}_05.svg", "c",
           "İki olay arasındaki süre, yılların farkıyla bulunur.", "1999 − 1925 = 74 yıldır. Cevap A.",
           {"B": "1974 − 1915 = 59 yıldır.", "C": "1999 − 1915 = 84 yıldır.", "D": "1999 − 1974 = 25 yıldır."}, cizim=cz("tablo", "Olaylar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kart", "Sel felaketinden sonra köy halkı, evleri zarar gören komşularının evlerini birlikte onardı.", {}), ("2. kart", "Bir aile, elektrik faturasını azaltmak için gereksiz yanan lambaları söndürdü.", {}), ("3. kart", "Bir öğrenci, okul kütüphanesinden aldığı kitabı zamanında geri getirdi.", {})], sutun=1, baslik="Davranış örnekleri")
S.append(Q("Kartlarda bazı davranış örnekleri verilmiştir.\n\nHangi karttaki davranış \"dayanışma\" kavramına örnektir?",
           ["1. kart", "2. kart", "3. kart", "2. ve 3. kart"], "A", "kolay", "Tip4d", "görselli + kavram ayırt etme", "kart", f"gorseller/{T}_06.svg", "b",
           "Dayanışma, zor durumda birlikte hareket etmektir.", "Köy halkının, sel felaketinden zarar gören komşularının evlerini birlikte onarması dayanışmadır. 2. kart tutumluluk, 3. kart sorumluluk örneğidir. Cevap A.",
           {"B": "2. kart tutumluluk örneğidir.", "C": "3. kart sorumluluk örneğidir.", "D": "İki kart da dayanışma örneği değildir."}, cizim=cz("kartlar", "Davranışlar", "kod (svg)")))

S.append(Q("Millî meseleler karşısında gösterilen ortak tutumlarla ilgili şu ifadeler verilmiştir:\n\nI. Toplumun moralini ve direncini artırır.\nII. Bireyler arasındaki bağları güçlendirir.\nIII. Toplumun zor zamanları daha kolay atlatmasına yardım eder.\n\nBu ifadelerden hangileri doğrudur?",
           ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "A", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "d",
           "Ortak tutumlar toplumsal birlikteliği her yönden güçlendirir.", "Ortak tutumlar toplumun moralini ve direncini artırır (I), bireyler arasındaki bağları güçlendirir (II) ve zor zamanların daha kolay atlatılmasını sağlar (III). Cevap A.",
           {"B": "II ve III de doğrudur.", "C": "III de doğrudur.", "D": "I de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi orman yangınlarını önlemeye yönelik doğru bir davranış değildir?",
           ["Ormanlık alanda yakılan ateşi söndürmeden ayrılmak", "Ormanda cam şişe ve çöp bırakmamak", "Gördüğü dumanı hemen 112'ye bildirmek", "Yasak bölgelerde ateş yakmamak"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "ç",
           "Söndürülmeyen ateş orman yangınına yol açabilir.", "Söndürülmeden bırakılan ateş rüzgârla yayılarak orman yangınına neden olabilir. Diğerleri yangını önlemeye yöneliktir. Cevap A.",
           {"B": "Cam şişeler güneş ışığını toplayarak yangın başlatabilir; bırakmamak doğrudur.", "C": "Erken bildirim yangının büyümesini önler.", "D": "Yasak bölgelerde ateş yakmamak yangını önler."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Efe", "Millî bayramlarda bayrak asmak yalnızca bir süslemedir; toplumsal birlikteliğe hiçbir etkisi yoktur.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde Efe'nin millî bayramlarda bayrak asmakla ilgili düşüncesi verilmiştir. Efe'nin düşüncesi yanlıştır.\n\nEfe'nin düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Bayrak asmak, toplumun ortak sevinci ve millî değerlere bağlılığı paylaştığını gösterir; bu da birlik duygusunu güçlendirir.", "Bayrak yalnızca resmî binalara asılabilir.", "Bayrak asmak yalnızca komşular arasında yarışma yaratır.", "Bayraklar yalnızca evleri güzel göstermek için asılır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Millî semboller ortak duyguları ifade eder.", "Bayrak millî birliğin sembolüdür. Bayramlarda bayrak asmak ortak sevinci ve millî değerlere bağlılığı paylaşmaktır; bu da birlik duygusunu güçlendirir. Cevap A.",
           {"B": "Vatandaşlar da evlerine bayrak asabilir.", "C": "Bayrak asmak ortak bir duygunun ifadesidir.", "D": "Bayrak asmanın anlamı süslemenin ötesindedir."}, cizim=cz("konuşma balonu", "Efe'nin düşüncesi", "kod (svg)")))

S.append(Q("Türk toplumu geçmişte depremler, orman yangınları ve salgınlar gibi zor zamanlarda bağış kampanyalarına katılmış, gönüllü olarak çalışmıştır.\n\nGelecekte büyük bir sel felaketi yaşanırsa, bu deneyimlere göre Türk toplumunun nasıl bir tutum göstermesi beklenir?",
           ["Ülkenin farklı yerlerinden insanlar bağış ve gönüllü çalışmayla bölgeye destek olur.", "İnsanlar sel bölgesiyle hiç ilgilenmez.", "Yalnızca sel bölgesinde yaşayanlar birbirine yardım eder.", "Yardım kampanyalarına kimse katılmaz."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Geçmişteki tutumlar gelecekle ilgili varsayım için dayanak olur.", "Toplum geçmişteki zor zamanlarda bağış ve gönüllülükle dayanışma göstermiştir. Benzer bir durumda yine bölgeye destek olması beklenir. Cevap A.",
           {"B": "Geçmiş deneyimler bunun tersini gösterir.", "C": "Geçmişte yardım ülkenin her yerinden gelmiştir.", "D": "Geçmişte kampanyalara büyük katılım olmuştur."}))

S.append(Q("\"Çanakkale Savaşı'nda Anadolu'nun ve Osmanlı Devleti'nin farklı bölgelerinden gelen askerler omuz omuza savaştı. Cephe gerisindeki halk, askerlere yiyecek ve giysi gönderdi. Bu savaşta kazanılan başarı, kısa süre sonra başlayan Millî Mücadele'de halka moral kaynağı oldu.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Ortak bir tehlike karşısında gösterilen birlik, sonraki mücadelelerde de toplumun direncini güçlendirmiştir.", "Çanakkale Savaşı'nda yalnızca tek bir bölgeden gelen askerler savaşmış, diğer bölgeler savaşa katılmamıştır.", "Halkın gönderdiği yiyecekler askerlerin ihtiyacından fazla olabilir; bu yüzden bir kısmı geri gönderilmiş olabilir.", "Çanakkale Savaşı, Millî Mücadele sona erdikten birkaç yıl sonra başlamış ve kısa sürede bitmiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Birlik içinde kazanılan başarı toplumun moralini yükseltir.", "Metin, farklı bölgelerden gelenlerin birlikte savaştığını ve kazanılan başarının Millî Mücadele'de moral kaynağı olduğunu söyler. Birlik sonraki mücadelelerde de direnci güçlendirmiştir. Cevap A.",
           {"B": "Metne göre askerler farklı bölgelerden gelmiştir.", "C": "Metinde yiyeceklerin miktarına dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre Millî Mücadele, Çanakkale Savaşı'ndan sonra başlamıştır."}))

S.append(Q("Kurtuluş Savaşı yıllarında, ordunun ihtiyaçlarını karşılamak için halkın elindeki yiyecek, giyecek ve taşıma araçları gibi malların bir bölümünü orduya vermesini isteyen 1921 tarihli emirlere ne ad verilir?",
           ["Tekâlif-i Milliye Emirleri", "Misak-ı Millî", "Amasya Genelgesi", "Mondros Ateşkes Antlaşması"], "A", "orta", "Tip4a", "kavram", "metin", None, "b",
           "Tekâlif-i Milliye, \"millî yükümlülükler\" anlamına gelir.", "1921'de yayımlanan ve halktan orduya mal vermesini isteyen emirler Tekâlif-i Milliye Emirleri'dir. Cevap A.",
           {"B": "Misak-ı Millî, millî sınırları belirleyen kararlardır.", "C": "Amasya Genelgesi, Millî Mücadele'nin gerekçesini ve yöntemini açıklayan belgedir.", "D": "Mondros Ateşkes Antlaşması, Osmanlı Devleti'nin I. Dünya Savaşı'ndan çekildiği antlaşmadır."}))

G[f"{T}_13"] = sutun_grafik("Bir mahallede afetlere hazırlık eğitimine katılanlar", ["2022", "2023", "2024", "2025"], [40, 120, 90, 100], eksen="Kişi sayısı", ymax=140, adim=20, deger_yaz=True)
S.append(Q("Grafikte bir mahallede düzenlenen afetlere hazırlık eğitimine katılanların sayısı yıllara göre gösterilmiştir.\n\n2023 yılında katılımın bir önceki yıla göre artmasının en olası nedeni aşağıdakilerden hangisidir?",
           ["Şubat 2023'teki büyük depremlerin ardından toplumun afetlere hazırlık konusundaki duyarlılığının artması", "2023 yılında mahallenin nüfusunun yarıya inmesi", "Eğitimin 2023 yılında hiç duyurulmaması", "İnsanların afetlere hazırlığı gereksiz bulması"], "A", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "a",
           "Büyük afetler toplumun hazırlık bilincini artırır.", "Katılım 2022'de 40 iken 2023'te 120'ye çıkmıştır. Şubat 2023'teki depremler toplumu afetlere hazırlık konusunda daha duyarlı hâle getirmiş olabilir. Cevap A.",
           {"B": "Nüfus azalsaydı katılımın artması beklenmezdi.", "C": "Duyuru yapılmasaydı katılım azalırdı.", "D": "Katılımın artması tersini gösterir."}, cizim=cz("sütun grafik", "Hazırlık eğitimi", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Alarm çalar"), ("2", "Çök, kapan, tutun"), ("3", "?"), ("4", "Toplanma alanında yoklama")], yon='yatay')
S.append(Q("Görseldeki akışta, bir okulda yapılan deprem tatbikatının adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Sarsıntı bitince sakin biçimde toplanma alanına gidilir", "Sarsıntı sürerken asansöre binilir", "Koşarak ve itişerek merdivenlerden inilir", "Sınıfta oturup beklemeye devam edilir"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Sarsıntı bitince sakin biçimde toplanma alanına gidilir.", "Çök-kapan-tutun hareketinden sonra sarsıntı bitince sakin biçimde toplanma alanına gidilir; orada yoklama yapılır. Cevap A.",
           {"B": "Deprem sırasında asansör kullanılmaz.", "C": "Koşmak ve itişmek kazalara yol açar.", "D": "Bu durumda toplanma alanında yoklama yapılamaz."}, cizim=cz("akış", "Deprem tatbikatı", "kod (svg)")))

anahtar_s(S, 3716, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
