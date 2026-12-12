from s6_1_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V03", bant={0: "Dil", 1: "Bayramlar", 2: "Gelenekler", 3: "Ortak tarih"})
S.append(Q("Şemanın merkezinde Türk bayrağı, dallarda ise toplumu bir arada tutan bazı kültürel bağlar verilmiştir.\n\nŞemadaki \"Gelenekler\" dalına aşağıdakilerden hangisi örnek olarak yazılabilir?",
           ["Türkçe", "Asker uğurlama", "Malazgirt Meydan Muharebesi", "29 Ekim Cumhuriyet Bayramı"], "B", "kolay", "Tip2b", "görselli + örnekleme", "şema", f"gorseller/{T}_01.svg", "a",
           "Gelenekler, toplumda kuşaktan kuşağa aktarılan alışkanlık ve uygulamalardır.", "Asker uğurlama kuşaktan kuşağa aktarılan bir gelenektir. Türkçe dil, Malazgirt ortak tarih, 29 Ekim bayramlar dalına yazılır. Cevap B.",
           {"A": "Türkçe dil dalına yazılır.", "C": "Malazgirt ortak tarih dalına yazılır.", "D": "29 Ekim bayramlar dalına yazılır."}, cizim=cz("şema", "Kültürel bağlar (V03)")))

G[f"{T}_02"] = vv("V08", bant={0: ["= 10 öğrenci", "yarım simge = 5"]})
S.append(Q("Resimli grafikte bir ortaokulda \"Bizi bir arada tutan en önemli değer\" sorusuna verilen cevaplar gösterilmiştir. Satırlar yukarıdan aşağıya bayramlar, Türkçe, gelenekler ve yardımlaşmayı göstermektedir. Yarım simge 5 öğrenciyi gösterir.\n\nGrafiğe göre gelenekleri ya da yardımlaşmayı seçen toplam kaç öğrenci vardır?",
           ["65", "70", "75", "80"], "C", "zor", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_02.svg", "b",
           "Resimli grafikte simge sayısı anahtardaki değerle çarpılır.", "Gelenekler 3 simge = 30, yardımlaşma 4,5 simge = 45 öğrencidir. 30 + 45 = 75. Cevap C.",
           {"A": "Yardımlaşma 35 sanılmıştır.", "B": "Yarım simge sayılmamıştır.", "D": "Yarım simge 10 sayılmıştır."}, cizim=cz("resimli grafik", "Ortak değer anketi (V08)")))

G[f"{T}_03"] = vv("V02", bant={0: "Öğretmen", 1: "Defne", 2: "Can", 3: "Zeynep"})
S.append(Q("Görselde öğretmenleriyle birlikte bir şehitler anıtını ziyaret eden öğrenciler gösterilmiştir. Öğretmen öğrencilere anıtı göstererek açıklama yapmaktadır.\n\nÖğretmenin yapmış olabileceği en uygun açıklama aşağıdakilerden hangisidir?",
           ["\"Bu anıt, vatanı için hayatını kaybedenleri anmak amacıyla yapılmıştır.\"", "\"Bu anıt, şehrin en yüksek binası olsun diye yapılmıştır.\"", "\"Bu anıtı yalnızca şehre gelen yabancı turistler ziyaret edebilir.\"", "\"Bu anıtın ortak tarihimizle hiçbir ilgisi yoktur.\""], "A", "kolay", "Tip3k", "görselli + açıklama", "resim", f"gorseller/{T}_03.svg", "a",
           "Anıtlar ortak tarihimizi ve vatan sevgisini yaşatır.", "Şehitler anıtları, vatan için hayatını kaybedenleri anmak ve onları gelecek kuşaklara tanıtmak için yapılır. Cevap A.",
           {"B": "Anıtın amacı yükseklik değildir.", "C": "Anıtları herkes ziyaret edebilir.", "D": "Şehitler anıtı ortak tarihimizle ilgilidir."}, cizim=cz("sahne", "Anıt ziyareti (V02)")))

G[f"{T}_04"] = vv("V07", bant={6: "Dede"})
S.append(Q("Görselde bir okul şenliğinde öğrenciler halk oyunu gösterisi için sıraya girmiştir. Öğrencilerden birinin dedesi de gösteride davul zurnayla onlara eşlik edecektir.\n\nBu durum aşağıdakilerden hangisini gösterir?",
           ["Halk oyunlarının yalnızca yaşlılar tarafından oynandığını", "Davul zurnanın yalnızca düğünlerde çalındığını", "Öğrencilerin halk oyunlarını tek başına oynadığını", "Kültürel ögelerin kuşaklar arasında paylaşıldığını"], "D", "orta", "Tip3h", "görselli + yorum", "resim", f"gorseller/{T}_04.svg", "a",
           "Kültürel ögeler büyüklerden küçüklere aktarılarak yaşatılır.", "Çocukların halk oyunu gösterisine dede davul zurnayla eşlik edecektir. Farklı kuşaklar aynı kültürel etkinlikte buluşmuştur. Cevap D.",
           {"A": "Oyunu öğrenciler oynamaktadır.", "B": "Görselde davul zurna okul şenliğinde çalınmaktadır.", "C": "Öğrenciler birlikte sıraya girmiştir."}, cizim=cz("sahne", "Halk oyunu (V07)")))

G[f"{T}_05"] = vv("V11", bant={0: "Dede", 1: "Zeynep", 2: ["Gençliğimde köyün yolunu", "imeceyle birlikte yapardık."], 3: ["Bugün de mahallemizdeki", "parkı birlikte temizledik."]})
S.append(Q("Görselde dede ile torunu Zeynep'in konuşmaları verilmiştir.\n\nBu konuşmalardan çıkarılabilecek ortak düşünce aşağıdakilerden hangisidir?",
           ["Yardımlaşma geleneği yalnızca köylerde vardır.", "Birlikte çalışma geleneği farklı biçimlerde sürmektedir.", "Eskiden insanlar hiç yardımlaşmazdı.", "Bugün parklar yalnızca belediye tarafından temizlenir."], "B", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_05.svg", "a",
           "Yardımlaşma gelenekleri zamanla biçim değiştirerek sürer.", "Dede köyde imeceyle yol yaptıklarını, Zeynep mahallede parkı birlikte temizlediklerini anlatır. İkisinde de birlikte çalışma vardır. Cevap B.",
           {"A": "Zeynep şehirdeki mahallesini anlatır.", "C": "Dede imeceyi anlatır.", "D": "Zeynep parkı birlikte temizlediklerini söyler."}, cizim=cz("görüş balonları", "Dede ve Zeynep (V11)")))

G[f"{T}_06"] = tablo_svg(["Soru", "Cevap"], [["Ne?", "Halk oyunları gösterisi"], ["Nerede?", "Kastamonu"], ["Ne zaman?", "19 Mayıs"], ["Kim?", "200 öğrenci"], ["Neden?", ""]], genis=[300, 700], ust="Haberin 5N1K tablosu")
S.append(Q("Bir gazetede şu haber yer almıştır:\n\n\"19 Mayıs'ta Kastamonu'da 200 öğrenci, Atatürk'ün Samsun'a çıkışının yıl dönümünü kutlamak için halk oyunları gösterisi yaptı.\"\n\nBir öğrenci bu haberi görseldeki tabloya dönüştürmüş, \"Neden?\" satırını boş bırakmıştır.\n\nBu satıra aşağıdakilerden hangisi yazılmalıdır?",
           ["Atatürk'ün Samsun'a çıkışının yıl dönümünü kutlamak", "Kastamonu'daki 200 öğrencinin bir araya gelmesini sağlamak", "Okul bahçesinde halk oyunları gösterisi yapmak", "19 Mayıs günü öğrencileri bir meydanda toplamak"], "A", "orta", "Tip5b", "tablolu + dönüştürme", "tablo", f"gorseller/{T}_06.svg", "b",
           "Haber tabloya dönüştürülürken her bilgi doğru satıra yazılmalıdır.", "\"Neden?\" sorusu olayın amacını sorar. Haberde gösterinin Atatürk'ün Samsun'a çıkışının yıl dönümünü kutlamak için yapıldığı yazmaktadır. Diğer seçenekler \"Kim?\", \"Ne?\" ve \"Ne zaman?\" satırlarına ait bilgilerdir. Cevap A.",
           {"B": "Bu, \"Kim?\" satırındaki bilgidir; gösterinin amacı değildir.", "C": "Bu, \"Ne?\" sorusunun cevabıdır; ayrıca haberde okul bahçesi geçmez.", "D": "Bu, zaman bilgisidir; amaç değildir."}, cizim=cz("tablo", "5N1K tablosu", "kod (svg)")))

S.append(Q("Türkçe ile ilgili şu yargılar verilmiştir:\n\nI. Ortak dil, insanların birbirini anlamasını sağlar.\nII. Türküler, masallar ve destanlar Türkçe ile kuşaktan kuşağa aktarılır.\nIII. Türkçe yalnızca okullarda konuşulan bir dildir.\n\nBu yargılardan hangileri doğrudur?",
           ["Yalnız I", "II ve III", "I, II ve III", "I ve II"], "D", "kolay", "Tip1", "öncüllü + yargı", "metin", None, "a",
           "Türkçe, toplumumuzu birbirine bağlayan en önemli kültürel bağlardandır.", "Ortak dil anlaşmayı sağlar (I) ve kültür ögeleri dil yoluyla aktarılır (II). Türkçe evde, sokakta, her yerde konuşulur; III yanlıştır. Cevap D.",
           {"A": "II de doğrudur.", "B": "III yanlıştır.", "C": "III yanlıştır."}))

S.append(Q("Tarihî eserler, geçmişten bugüne ulaşan ortak kültürel mirasımızdır.\n\nAşağıdakilerden hangisi kültürel mirasımızı korumaya yönelik bir davranış DEĞİLDİR?",
           ["Müzeleri ziyaret edip eserler hakkında bilgi edinmek", "Tarihî bir çeşmenin onarımı için kampanya düzenlemek", "Tarihî bir yapının duvarına adını kazımak", "Eski türküleri derleyip kayıt altına almak"], "C", "kolay", "Tip3a", "olumsuz + davranış", "metin", None, "a",
           "Kültürel mirası korumak herkesin görevidir.", "Tarihî yapıya yazı kazımak esere zarar verir. Diğer davranışlar kültürel mirası tanımaya ve korumaya yöneliktir. Cevap C.",
           {"A": "Müze ziyareti mirası tanımaktır.", "B": "Onarım kampanyası mirası korur.", "D": "Türküleri derlemek mirası korur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = karsilastir(("Ayşe'nin şehirdeki bayramı", ["Bayram sabahı büyüklerin eli öpülür.", "Komşularla bayramlaşılır.", "Uzaktaki akrabalar görüntülü aranır."]), ("Murat'ın köydeki bayramı", ["Bayram sabahı büyüklerin eli öpülür.", "Köydeki bütün evler ziyaret edilir.", "Köy meydanında toplu bayramlaşma yapılır."]))
S.append(Q("Görselde şehirde yaşayan Ayşe ile köyde yaşayan Murat'ın bayram geleneklerini anlattıkları bilgiler karşılaştırılmıştır.\n\nKarşılaştırmaya göre iki yerde de görülen ortak gelenek aşağıdakilerden hangisidir?",
           ["Büyüklerin elinin öpülmesi", "Akrabaların görüntülü aranması", "Köy meydanında toplu bayramlaşma", "Köydeki bütün evlerin ziyaret edilmesi"], "A", "kolay", "Tip5d", "görselli + karşılaştırma", "kart", f"gorseller/{T}_09.svg", "c",
           "Yaşanılan yer farklı olsa da ortak gelenekler insanları birleştirir.", "\"Bayram sabahı büyüklerin eli öpülür.\" bilgisi iki listede de vardır. Cevap A.",
           {"B": "Yalnızca Ayşe'nin listesinde vardır.", "C": "Yalnızca Murat'ın listesinde vardır.", "D": "Yalnızca Murat'ın listesinde vardır."}, cizim=cz("karşılaştırma", "Şehirde ve köyde bayram", "kod (svg)")))

S.append(Q("Ülkemizde deprem, sel gibi afetlerden sonra insanlar yardım kampanyaları düzenler, gönüllüler afet bölgesine koşar.\n\nToplumumuzda böyle bir yardımlaşma geleneği olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Afetlerin daha az zarara yol açması", "Afet bölgelerinin daha hızlı toparlanması", "Afetten etkilenenlerin yaralarının daha geç sarılması", "Gönüllü sayısının her yıl artması"], "C", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Yardımlaşma, zor günlerde toplumun yaralarını daha hızlı sarar.", "Yardımlaşma olmasaydı afetten etkilenenlere ulaşan destek azalır, yaralar daha geç sarılırdı. Cevap C.",
           {"A": "Yardımlaşma olmasaydı zarar azalmaz; yaralar daha zor sarılırdı.", "B": "Yardım azalırsa toparlanma yavaşlar.", "D": "Yardımlaşma geleneği olmasaydı gönüllü sayısı artmazdı."}))

S.append(Q("Bir mahallede fırının önüne \"Askıda Ekmek\" panosu kondu. Ekmek alan kişiler isterse fazladan bir ekmeğin parasını ödüyor, bu ekmekler ihtiyacı olanlara ücretsiz veriliyor. Mahalle sakinleri, kimin yardım ettiğinin ve kimin yardım aldığının bilinmemesinin bu uygulamayı daha değerli kıldığını söylüyor.\n\nBu metinden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Mahallede ekmek yalnızca para ile alınabilmektedir.", "Yardımlaşma geleneği yeni uygulamalarla sürmektedir.", "Yardım edenlerin adları panoda duyurulmaktadır.", "Bu uygulama yalnızca bayramlarda yapılmaktadır."], "B", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "a",
           "Yardımlaşma ve dayanışma gelenekleri günümüzde de yeni biçimlerde yaşatılır.", "Askıda ekmek, ihtiyaç sahiplerine kimliği belli olmadan yardım edilmesini sağlayan bir uygulamadır. Bu, yardımlaşma geleneğinin bugün de sürdüğünü gösterir. Cevap B.",
           {"A": "İhtiyacı olanlar ücretsiz alabilmektedir.", "C": "Kimin yardım ettiği bilinmemektedir.", "D": "Metinde bayramdan söz edilmez."}))

G[f"{T}_12"] = kartlar([("Ansiklopediden", "23 Nisan Ulusal Egemenlik ve Çocuk Bayramı'nda farklı ülkelerden gelen çocuklar Türk ailelerinin evlerinde konuk edilir ve Türk çocuklarıyla birlikte gösteriler yapar.", {})], sutun=1, numara=False)
S.append(Q("Görselde bir ansiklopediden alınan bilgi verilmiştir.\n\nBu bilgiyi anlamını değiştirmeden ve nesnel biçimde yeniden ifade eden cümle aşağıdakilerden hangisidir?",
           ["23 Nisan'da yalnızca Türk çocukları okullarda ve meydanlarda gösteri yapar.", "23 Nisan en eğlenceli bayramdır; bu yüzden bütün çocuklar onu çok sever.", "Farklı ülkelerden gelen çocuklar 23 Nisan'da ailelerin yanında değil otellerde konaklar.", "23 Nisan'da farklı ülkelerden gelen çocuklar Türk ailelerinde kalır ve Türk çocuklarıyla gösteri yapar."], "D", "orta", "Tip3e", "görselli + yeniden ifade", "kart", f"gorseller/{T}_12.svg", "c",
           "Yeniden ifadede bilgi korunur, kişisel yorum eklenmez.", "Doğru seçenek metindeki bilgileri (farklı ülkelerden çocuklar, Türk ailelerinde konuk olma, birlikte gösteri) koruyarak anlatır. B kişisel yorum içerir; A ve C bilgiyi değiştirir. Cevap D.",
           {"A": "Farklı ülkelerden çocuklar da gösteri yapar.", "B": "\"En eğlenceli\" kişisel bir yargıdır.", "C": "Çocuklar ailelerin evlerinde konuk edilir."}, cizim=cz("alıntı kartı", "Ansiklopedi bilgisi", "kod (svg)")))

S.append(Q("Bir toplumda uzun yıllardır sürdürülen, yazılı olmasa da herkesin uymaya özen gösterdiği davranış kurallarına ne ad verilir?",
           ["Örf ve âdet", "Kanun", "Yönetmelik", "Sözleşme"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Örf ve âdetler toplumu bir arada tutan yazısız kurallardır.", "Yazılı olmayan ama toplumca benimsenen ve kuşaktan kuşağa aktarılan davranış kurallarına örf ve âdet denir. Cevap A.",
           {"B": "Kanunlar yazılı kurallardır.", "C": "Yönetmelikler yazılı kurallardır.", "D": "Sözleşmeler taraflar arasında yazılı olarak yapılır."}))

G[f"{T}_14"] = sutun_grafik("Okul halk oyunları ekibindeki öğrenci sayısı", ["2022", "2023", "2024", "2025"], [12, 18, 24, 30], eksen="Öğrenci sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir okulun halk oyunları ekibindeki öğrenci sayısının yıllara göre değişimi verilmiştir.\n\nGrafiği doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Ekipteki öğrenci sayısı her yıl azalmıştır.", "Ekipteki öğrenci sayısı 2024'te en yüksek değere ulaşmıştır.", "Ekipteki öğrenci sayısı her yıl 6 artmıştır.", "Ekipteki öğrenci sayısı dört yılda iki katına çıkmıştır."], "C", "orta", "Tip5c", "grafikli + yeniden ifade", "grafik", f"gorseller/{T}_14.svg", "b",
           "Grafikteki bilgi doğru ve anlamı değiştirmeden cümleye dönüştürülmelidir.", "Sayılar 12, 18, 24, 30'dur; her yıl 6 artmıştır. 2025 en yüksek değerdir; 12'den 30'a çıkış iki kattan fazladır. Cevap C.",
           {"A": "Sayı her yıl artmıştır.", "B": "En yüksek değer 2025'tedir.", "D": "12'nin iki katı 24'tür; 30'a çıkmıştır."}, cizim=cz("sütun grafiği", "12-18-24-30", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
