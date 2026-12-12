from s6_1_2_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V04")
S.append(Q("Görselde bir mahallenin sakinleri parkta kurdukları ortak sofrada bir araya gelmiştir. Herkes evinden bir yemek getirmiştir.\n\nMahallede böyle bir ortak sofra kurulmasının en önemli amacı aşağıdakilerden hangisidir?",
           ["Komşuluk ilişkilerini güçlendirip paylaşma duygusunu yaşatmak", "Mahalledeki parkın bakımını bitirmek", "Esnafın satışlarını artırmak", "Herkesin kendi yemeğini tek başına yemesini sağlamak"], "A", "kolay", "Tip3j", "görselli + amaç", "resim", f"gorseller/{T}_01.svg", "a",
           "Ortak sofralar, paylaşma ve komşuluk bağlarını güçlendiren geleneklerdir.", "Herkesin getirdiği yemeği paylaşması, komşuluk ilişkilerini ve paylaşma duygusunu güçlendirir. Cevap A.",
           {"B": "Sofranın amacı park bakımı değildir.", "C": "Yemekler evden getirilmiştir; satış yoktur.", "D": "Sofrada yemekler paylaşılır."}, cizim=cz("sahne", "Mahalle sofrası (V04)")))

G[f"{T}_02"] = vv("V05", bant={0: "Dede", 1: "Baba", 2: "Ali", 3: "Kerem"})
S.append(Q("Görselde bir aile millî takımın maçını birlikte izlemektedir.\n\nMillî takım önemli bir turnuvada kupa kazanırsa ülkede en çok aşağıdakilerden hangisinin yaşanması beklenir?",
           ["İnsanların yalnızca kendi evlerinde sessizce oturması", "Maçı izleyen ailelerin birbirine küsmesi", "Yalnızca futbolcuların ailelerinin sevinmesi", "Farklı şehirlerde insanların ortak bir sevinçle kutlama yapması"], "D", "kolay", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_02.svg", "a",
           "Millî başarılar toplumu ortak bir duyguda birleştirir.", "Millî takımın başarısı bütün milleti ilgilendirir; farklı şehirlerde insanlar ortak sevinçle kutlama yapar. Cevap D.",
           {"A": "Millî başarılar coşkuyla kutlanır.", "B": "Ortak sevinç insanları yakınlaştırır.", "C": "Bütün millet sevinir."}, cizim=cz("sahne", "Millî maç izleyen aile (V05)")))

G[f"{T}_03"] = vv("V09", bant=N4)
S.append(Q("Görseldeki akışta numaralı dört kutu vardır: bayrak, yardım kolisi, çay takımı ve ortak sofra. Bir öğrenci kutulara şunları yazmıştır:\n\n1. Ortak değerler\n2. Bir arada vakit geçirme\n3. Yardımlaşma\n4. Toplumsal birlik\n\nÖğretmeni, iki kutuya yazılanların yer değiştirmesi gerektiğini söylemiştir.\n\nYer değiştirmesi gereken kutular hangileridir?",
           ["1 ve 2", "2 ve 3", "3 ve 4", "1 ve 4"], "B", "orta", "Tip3d", "görselli + düzeltme", "şema", f"gorseller/{T}_03.svg", "b",
           "Görsel bir akışa yazı eklenirken her kutunun simgesine uygun bilgi yazılmalıdır.", "2 numaralı kutudaki yardım kolisi yardımlaşmayı, 3 numaralı kutudaki çay takımı bir arada vakit geçirmeyi simgeler. 2 ile 3 yer değiştirmelidir. Cevap B.",
           {"A": "Bayrak ortak değerleri simgeler; 1 doğrudur.", "C": "Sofra toplumsal birliği simgeler; 4 doğrudur.", "D": "1 ve 4 doğru yerdedir."}, cizim=cz("akış", "Bayrak → koli → çay → sofra (V09)")))

G[f"{T}_04"] = v10("Dayanışma Sofrası", "Bir ay boyunca her akşam", "Cumhuriyet Meydanı")
S.append(Q("Yerel gazetede şu haber yer almıştır: \"Belediye, deprem bölgesinden şehrimize gelen aileler için bir ay boyunca her akşam Cumhuriyet Meydanı'nda 500 kişilik dayanışma sofrası kuracak.\" Görselin solunda bu haber, sağında bir öğrencinin haberden hazırladığı afiş gösterilmiştir.\n\nHaberdeki bilgilerden hangisi afişe aktarılmamıştır?",
           ["Etkinliğin adı", "Etkinliğin yeri", "Etkinliğin zamanı", "Sofranın kaç kişilik olduğu"], "D", "orta", "Tip3k", "görselli + dönüştürme", "belge", f"gorseller/{T}_04.svg", "b",
           "Bilgi dönüştürülürken önemli ayrıntıların korunup korunmadığı kontrol edilmelidir.", "Afişte etkinliğin adı (dayanışma sofrası), yeri (Cumhuriyet Meydanı) ve zamanı (bir ay boyunca her akşam) vardır; 500 kişilik olduğu yazılmamıştır. Cevap D.",
           {"A": "Afişin başlığında ad vardır.", "B": "Cumhuriyet Meydanı yazılıdır.", "C": "\"Bir ay boyunca her akşam\" yazılıdır."}, cizim=cz("dönüştürme", "Haber → afiş (V10)")))

G[f"{T}_05"] = vv("V12", isaret=N4)
S.append(Q("Görselde dört gelenek numaralandırılmıştır: 1 bayramda büyüklerin elinin öpülmesi, 2 köy düğünü, 3 asker uğurlama, 4 bayramlaşma.\n\nBu geleneklerin ortak özelliği aşağıdakilerden hangisidir?",
           ["Yalnızca köylerde yaşatılmaları", "Yalnızca bayramlarda yapılmaları", "İnsanları bir araya getirip aralarındaki bağı güçlendirmeleri", "Yalnızca çocuklar tarafından yapılmaları"], "C", "orta", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_05.svg", "a",
           "Gelenekler insanları ortak duygularda buluşturur.", "El öpme, düğün, asker uğurlama ve bayramlaşma insanları bir araya getirir ve aralarındaki bağı güçlendirir. Cevap C.",
           {"A": "Asker uğurlama şehirde de yapılır.", "B": "Düğün ve asker uğurlama bayramla ilgili değildir.", "D": "Görsellerde yetişkinler de vardır."}, cizim=cz("2×2", "Dört gelenek (V12)")))

G[f"{T}_06"] = tablo_svg(["Gelenek / etkinlik", "Yeri", "Özelliği"], [["Kına gecesi", "Anadolu'nun birçok yeri", "Düğünden önce yapılır."], ["Hıdrellez", "Trabzon", "Baharın gelişi kutlanır."], ["Kırkpınar Yağlı Güreşleri", "Edirne", "Her yaz yapılır."]], genis=[330, 300, 370], ust="Ece'nin tablosu")
S.append(Q("Öğretmen aşağıdaki metni okumuş, Ece de metindeki bilgileri görseldeki tabloya aktarmıştır:\n\n\"Kına gecesi Anadolu'nun birçok yerinde düğünden önce yapılır. Hıdrellez, Edirne'de baharın gelişini kutlamak için coşkuyla kutlanır. Kırkpınar Yağlı Güreşleri de her yaz Edirne'de yapılır.\"\n\nEce'nin tablosuyla ilgili aşağıdakilerden hangisi doğrudur?",
           ["Hıdrellezin yeri yanlış aktarılmıştır.", "Kına gecesinin özelliği yanlış aktarılmıştır.", "Kırkpınar'ın yeri yanlış aktarılmıştır.", "Bütün bilgiler doğru aktarılmıştır."], "A", "orta", "Tip5b", "tablolu + dönüştürme", "tablo", f"gorseller/{T}_06.svg", "b",
           "Metin tabloya dönüştürülürken bilgiler doğru satıra ve sütuna yazılmalıdır.", "Metinde Hıdrellezin Edirne'de kutlandığı yazmaktadır; tabloda Trabzon yazılmıştır. Cevap A.",
           {"B": "Kına gecesi düğünden önce yapılır; doğrudur.", "C": "Kırkpınar Edirne'dedir; doğrudur.", "D": "Hıdrellezin yeri yanlıştır."}, cizim=cz("tablo", "Gelenekler tablosu", "kod (svg)")))

S.append(Q("Aşağıda bazı ögeler verilmiştir:\n\nI. İstiklal Marşı\nII. Türk bayrağı\nIII. Vatan\n\nBu ögelerden hangileri millî değerlerimizdendir?",
           ["Yalnız I", "I ve II", "I, II ve III", "II ve III"], "C", "kolay", "Tip1", "öncüllü + kavram", "metin", None, "a",
           "Bayrak, İstiklal Marşı ve vatan, milletimizin ortak millî değerleridir.", "İstiklal Marşı ve Türk bayrağı millî sembollerimiz; vatan ise uğruna mücadele edilen ortak millî değerimizdir. Cevap C.",
           {"A": "II ve III de millî değerdir.", "B": "Vatan da millî değerdir.", "D": "İstiklal Marşı da millî değerdir."}))

S.append(Q("Türkçe, kültürel bağlarımızın en önemlisidir. Onu doğru ve özenli kullanmak hepimizin görevidir.\n\nAşağıdakilerden hangisi Türkçeyi doğru ve özenli kullanmaya örnek DEĞİLDİR?",
           ["Kelimelerin anlamını sözlükten öğrenmek", "Türkçesi varken gereksiz yere yabancı kelimeler kullanmak", "Yazarken yazım kurallarına dikkat etmek", "Türkçe kitaplar okuyarak kelime dağarcığını geliştirmek"], "B", "kolay", "Tip3a", "olumsuz + davranış", "metin", None, "a",
           "Dilimizi korumak, kültürel bağlarımızı korumaktır.", "Türkçe karşılığı olan kelimeler yerine gereksiz yere yabancı kelimeler kullanmak dili özenli kullanmaya aykırıdır. Cevap B.",
           {"A": "Sözlük kullanmak özenli bir davranıştır.", "C": "Yazım kurallarına uymak özenlidir.", "D": "Kitap okumak dili geliştirir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Can", "Dün akşam millî takımın maçını ailemle izledik. Tribünlerde binlerce Türk bayrağı vardı. Maç televizyondan canlı yayınlandı. Bence millî maç izlemek dünyanın en güzel duygusudur.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Can'ın millî maçlarla ilgili konuşması verilmiştir.\n\nCan'ın konuşmasındaki öznel (kişisel görüş bildiren) cümle aşağıdakilerden hangisidir?",
           ["Bence millî maç izlemek dünyanın en güzel duygusudur.", "Dün akşam millî takımın maçını ailemle izledik.", "Tribünlerde binlerce Türk bayrağı vardı.", "Maç televizyondan canlı yayınlandı."], "A", "orta", "Tip4d", "görselli + öznel ifade", "resim", f"gorseller/{T}_09.svg", "c",
           "Öznel ifadeler kişisel görüş, beğeni ya da duygu bildirir; kanıtlanamaz.", "\"Bence\" ve \"en güzel\" sözleri Can'ın kişisel görüşünü bildirir; bu cümle özneldir. Diğer üç cümle yaşanmış ve doğrulanabilir durumları anlatır. Cevap A.",
           {"B": "Yaşanmış bir olayı bildirir; doğrulanabilir.", "C": "Tribünde görülen bir durumu bildirir.", "D": "Yayın doğrulanabilir bir bilgidir."}, cizim=cz("konuşma balonu", "Can", "kod (svg)")))

S.append(Q("Bayramlarda küs olan insanların barışması, büyüklerin ziyaret edilmesi ve ihtiyaç sahiplerinin gözetilmesi toplumumuzda önemli bir gelenektir.\n\nBu gelenek olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Bayram tatillerinin daha uzun sürmesi", "Şehirler arası yolculukların artması", "Akrabaların birbirini daha sık ziyaret etmesi", "Toplumdaki dargınlıkların uzun süre devam etmesi"], "D", "orta", "Tip3g", "bağlam + varsayım", "metin", None, "a",
           "Bayram gelenekleri toplumdaki küslükleri giderir ve bağları güçlendirir.", "Bayramlar küslerin barışması için bir fırsattır. Bu gelenek olmasaydı dargınlıklar uzun süre devam ederdi. Cevap D.",
           {"A": "Tatil süresi bu gelenekle belirlenmez.", "B": "Ziyaret geleneği olmasaydı yolculuklar artmaz, azalırdı.", "C": "Ziyaret geleneği olmasaydı ziyaretler azalırdı."}))

S.append(Q("Kurtuluş Savaşı yıllarında Antep'i işgal eden düşmana karşı halk aylarca direndi. Kadınlar yaralılara baktı, çocuklar cephane taşıdı, esnaf dükkânındaki malları savunmaya verdi. Türkiye Büyük Millet Meclisi, bu kahramanca savunma nedeniyle şehre \"Gazi\" unvanını verdi.\n\nBu metinden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Antep savunmasına yalnızca cephedeki askerler katılmış, halk uzak durmuştur.", "Esnaf savunmaya hiç destek vermemiştir.", "Halkın birlik içinde direnişi millî mücadelede önemli rol oynamıştır.", "Gazi unvanı şehre savaş başlamadan önce Meclis tarafından verilmiştir."], "C", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "a",
           "Ortak tarihteki dayanışma, millî birliğimizin temel taşlarındandır.", "Kadınlar, çocuklar ve esnaf birlikte direnmiş; bu birlik nedeniyle şehre Gazi unvanı verilmiştir. Cevap C.",
           {"A": "Kadınlar, çocuklar ve esnaf da katılmıştır.", "B": "Esnaf mallarını savunmaya vermiştir.", "D": "Unvan savunma nedeniyle sonradan verilmiştir."}))

G[f"{T}_12"] = kartlar([("1", "23 Nisan", {}), ("2", "19 Mayıs", {}), ("3", "30 Ağustos", {}), ("4", "29 Ekim", {})], sutun=4, numara=False, baslik="Millî bayramlarımız")
S.append(Q("Görseldeki kartlarda millî bayramlarımız numaralandırılmıştır. Aşağıda ise bu bayramlarda anılan olaylar harflerle verilmiştir.\n\na) Cumhuriyetin ilan edilmesi\nb) Türkiye Büyük Millet Meclisinin açılması\nc) Büyük Taarruz'un zaferle sonuçlanması\nç) Mustafa Kemal'in Samsun'a çıkması\n\nKartlar ile olaylar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-ç, 3-c, 4-b", "1-b, 2-ç, 3-c, 4-a", "1-b, 2-c, 3-ç, 4-a", "1-ç, 2-b, 3-c, 4-a"], "B", "orta", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_12.svg", "a",
           "Millî bayramlar ortak tarihimizin önemli olaylarını anar.", "23 Nisan TBMM'nin açılışı (b), 19 Mayıs Samsun'a çıkış (ç), 30 Ağustos Büyük Taarruz zaferi (c), 29 Ekim Cumhuriyetin ilanıdır (a). Cevap B.",
           {"A": "23 Nisan ile 29 Ekim yer değiştirmiştir.", "C": "19 Mayıs ile 30 Ağustos yer değiştirmiştir.", "D": "23 Nisan ile 19 Mayıs yer değiştirmiştir."}, cizim=cz("kartlar", "Dört millî bayram", "kod (svg)")))

S.append(Q("Edirne'de yapılan Kırkpınar Yağlı Güreşleri, Manisa'daki Mesir Macunu Festivali ve Konya'daki Mevlânâ'yı anma törenleri her yıl yurdun dört bir yanından ve dünyadan pek çok kişiyi bir araya getirir.\n\nBu etkinliklerin ortak özelliği aşağıdakilerden hangisidir?",
           ["Kültürel mirasımızı yaşatıp insanları bir araya getirmeleri", "Yalnızca o ilde yaşayanların katılabilmesi", "Her gün düzenlenmeleri", "Yalnızca sporla ilgili olmaları"], "A", "orta", "Tip3h", "bağlam + ortak nokta", "metin", None, "a",
           "Geleneksel etkinlikler kültürel mirası yaşatır ve toplumsal bağları güçlendirir.", "Üç etkinlik de yüzyıllardır sürdürülen kültürel mirasımızın parçasıdır ve farklı yerlerden insanları bir araya getirir. Cevap A.",
           {"B": "Dünyanın her yerinden katılım olur.", "C": "Her yıl düzenlenirler.", "D": "Yalnızca güreş sporla ilgilidir."}))

G[f"{T}_14"] = sutun_grafik("Mahalledeki kan bağışı kampanyasına katılanlar", ["Ocak", "Şubat", "Mart", "Nisan"], [40, 120, 80, 60], eksen="Kişi sayısı", ymax=140, adim=20, deger_yaz=True)
S.append(Q("Bir mahallede şubat ayında yaşanan bir afetten sonra kan bağışı kampanyası yoğunlaşmıştır. Grafikte kampanyaya katılan kişi sayısı aylara göre verilmiştir.\n\nGrafiği yorumlayan aşağıdaki cümlelerden hangisi doğrudur?",
           ["Kampanyaya en az katılım şubat ayında olmuştur.", "Kampanyaya katılım her ay düzenli olarak artmıştır.", "Afetin yaşandığı ayda dayanışma en yüksek düzeye çıkmıştır.", "Nisan ayında katılım ocak ayının iki katı olmuştur."], "C", "zor", "Tip5d", "grafikli + yorum", "grafik", f"gorseller/{T}_14.svg", "b",
           "Zor günlerde toplumun dayanışması artar.", "Afetin yaşandığı şubat ayında katılım 120 ile en yüksek değere çıkmıştır. Nisan 60, ocak 40'tır; iki kat değildir. Cevap C.",
           {"A": "Şubat en yüksek aydır.", "B": "Mart ve nisanda azalmıştır.", "D": "40'ın iki katı 80'dir; nisan 60'tır."}, cizim=cz("sütun grafiği", "40-120-80-60", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
