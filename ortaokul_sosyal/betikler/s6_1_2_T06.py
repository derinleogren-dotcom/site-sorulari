from s6_1_2_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V07", bant={6: "Dede"})
S.append(Q("Görselde bir okul şenliğinde halk oyunu gösterisi için sıraya girmiş öğrenciler ve yanlarında davul zurnasıyla bekleyen bir dede gösterilmiştir.\n\nGörseldeki etkinlik aşağıdaki kültürel bağ türlerinden hangisine örnektir?",
           ["Ortak dil", "Halk kültürü ve sanat", "Ortak tarih", "Millî sembol"], "B", "kolay", "Tip4c", "görselli + sınıflama", "resim", f"gorseller/{T}_01.svg", "a",
           "Halk oyunları ve halk müziği halk kültürünün ve sanatın parçasıdır.", "Halk oyunları ve davul zurna, halk kültürü ve sanatın ögeleridir. Cevap B.",
           {"A": "Dil konuşma ve yazıyla ilgilidir.", "C": "Ortak tarih yaşanmış olaylarla ilgilidir.", "D": "Millî semboller bayrak ve İstiklal Marşı gibi ögelerdir."}, cizim=cz("sahne", "Halk oyunu (V07)")))

G[f"{T}_02"] = vv("V01")
S.append(Q("Görselde bir okulda yapılan millî bayram töreni gösterilmiştir.\n\nGörselle ilgili aşağıdaki ifadelerden hangisi nesneldir?",
           ["Törende öğrenciler bayrağın önünde sıraya girmiştir.", "Bu tören şehrin en güzel törenidir.", "Törendeki süsler bence çok eğlenceli görünüyor.", "Öğrencilerin hepsi törenden çok sıkılmıştır."], "A", "kolay", "Tip3e", "görselli + nesnel ifade", "resim", f"gorseller/{T}_02.svg", "c",
           "Nesnel ifadeler görselde gözlenebilen ve doğrulanabilen bilgilere dayanır.", "Görselde öğrenciler bayrağın önünde sıra hâlinde durmaktadır; bu herkesçe doğrulanabilir. Diğerleri kişisel görüş ya da kanıtlanamayan yargılardır. Cevap A.",
           {"B": "\"En güzel\" kişisel bir yargıdır.", "C": "\"Bence\" kişisel görüş bildirir.", "D": "Görselden böyle bir şey anlaşılmaz; öznel bir yargıdır."}, cizim=cz("sahne", "Bayram töreni (V01)")))

G[f"{T}_03"] = vv("V06", bant={0: "Depremden sonra Malatya'ya yardım gönderen iller"})
S.append(Q("Haritada bir depremden sonra Türkiye'nin farklı illerinden Malatya'ya gönderilen yardımlar oklarla gösterilmiştir.\n\nHaritadaki bilgiyi anlamını değiştirmeden ifade eden cümle aşağıdakilerden hangisidir?",
           ["Malatya, depremden sonra diğer illere yardım göndermiştir.", "Depremden sonra yalnızca Malatya'ya komşu iller yardım etmiştir.", "Depremden sonra Türkiye'nin farklı illerinden Malatya'ya yardım gönderilmiştir.", "Depremden sonra hiçbir il Malatya'ya yardım etmemiştir."], "C", "orta", "Tip4b", "görselli + yeniden ifade", "harita", f"gorseller/{T}_03.svg", "b",
           "Haritadaki bilgi cümleye dönüştürülürken anlamı korunmalıdır.", "Oklar ülkenin farklı illerinden Malatya'ya yönelmiştir. C bu bilgiyi doğru aktarır. Cevap C.",
           {"A": "Okların yönü Malatya'ya doğrudur.", "B": "Uzak illerden de yardım gelmiştir.", "D": "Birçok ilden yardım gelmiştir."}, cizim=cz("harita", "Yardım okları (V06)")))

G[f"{T}_04"] = vv("V08", bant={0: ["= 10 öğrenci", "yarım simge = 5"]})
S.append(Q("Resimli grafikte bir ortaokulda \"Bizi bir arada tutan en önemli değer\" sorusuna verilen cevaplar gösterilmiştir. Satırlar yukarıdan aşağıya bayramlar, Türkçe, gelenekler ve yardımlaşmayı göstermektedir. Yarım simge 5 öğrenciyi gösterir. Bir öğrenci grafiği metne dönüştürürken dört cümle yazmıştır.\n\nBu cümlelerden hangisi grafiğe göre yanlıştır?",
           ["En çok seçilen değer Türkçedir.", "Bayramları 50 öğrenci seçmiştir.", "En az seçilen değer geleneklerdir.", "Gelenekleri seçenler yardımlaşmayı seçenlerden fazladır."], "D", "orta", "Tip5d", "grafikli + dönüştürme", "grafik", f"gorseller/{T}_04.svg", "b",
           "Grafik metne dönüştürülürken sayısal karşılaştırmalar doğru yapılmalıdır.", "Gelenekler 30, yardımlaşma 45 öğrencidir; gelenekleri seçenler daha azdır. D yanlıştır. Diğer cümleler doğrudur. Cevap D.",
           {"A": "Türkçe 60 ile en çoktur; doğrudur.", "B": "5 simge = 50; doğrudur.", "C": "Gelenekler 30 ile en azdır; doğrudur."}, cizim=cz("resimli grafik", "Ortak değer anketi (V08)")))

G[f"{T}_05"] = vv("V11", bant={0: "Dede", 1: "Zeynep", 2: ["Bizim zamanımızda", "düğünler üç gün sürerdi."], 3: ["Ablamın düğünü bir günde bitti", "ama yine davul zurna çaldı."]})
S.append(Q("Görselde dede ile torunu Zeynep'in düğünler hakkındaki konuşmaları verilmiştir.\n\nBu konuşmalardan çıkarılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["Düğünler artık hiç yapılmamaktadır.", "Düğün geleneği biçim değiştirse de bazı ögeleriyle sürmektedir.", "Eskiden düğünlerde müzik çalınmazdı.", "Düğünlerin süresi hiç değişmemiştir."], "B", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_05.svg", "a",
           "Gelenekler zamanla değişebilir ama özlerini koruyarak sürer.", "Düğünün süresi üç günden bir güne inmiş, ama davul zurna gibi ögeler sürmektedir. Cevap B.",
           {"A": "Zeynep'in ablasının düğünü yapılmıştır.", "C": "Dede böyle bir şey söylemez.", "D": "Süre üç günden bir güne inmiştir."}, cizim=cz("görüş balonları", "Dede ve Zeynep (V11)")))

G[f"{T}_06"] = kavram("Toplumsal birlik", [("Ortak dil", "Türkçe"), ("Ortak tarih", "Kurtuluş Savaşı"), ("Ortak gelenekler", "Bayramlaşma"), ("?", "Bayrak, İstiklal Marşı")])
S.append(Q("Şemada toplumsal birliği sağlayan bazı ögeler ve örnekleri verilmiştir. Bir dalın başlığı soru işaretiyle boş bırakılmıştır.\n\nBoş bırakılan başlığa aşağıdakilerden hangisi yazılmalıdır?",
           ["Millî semboller", "Ortak meslekler", "Ortak iklim", "Ortak ekonomi"], "A", "kolay", "Tip2a", "görselli + tamamlama", "şema", f"gorseller/{T}_06.svg", "a",
           "Bayrak ve İstiklal Marşı millî sembollerimizdir.", "Dalın örnekleri bayrak ve İstiklal Marşı'dır; bunlar millî sembollerdir. Cevap A.",
           {"B": "Bayrak ve marş meslek değildir.", "C": "İklimle ilgisi yoktur.", "D": "Ekonomiyle ilgisi yoktur."}, cizim=cz("kavram haritası", "Toplumsal birlik", "kod (svg)")))

S.append(Q("Aşağıda bazı davranışlar verilmiştir:\n\nI. Millî bayram törenlerine katılmak\nII. Komşuların zor günde birbirine yardım etmesi\nIII. Farklı görüşlere saygı göstermek\n\nBu davranışlardan hangileri toplumsal birliği güçlendirir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "kolay", "Tip1", "öncüllü + davranış", "metin", None, "a",
           "Ortak değerlere sahip çıkmak, yardımlaşmak ve saygı birliği güçlendirir.", "Törenler ortak duyguları, yardımlaşma dayanışmayı, saygı ise bir arada yaşamayı güçlendirir. Üçü de birliği güçlendirir. Cevap D.",
           {"A": "II ve III de güçlendirir.", "B": "III de güçlendirir.", "C": "I de güçlendirir."}))

S.append(Q("Ortak tarih, milletin birlikte yaşadığı önemli olaylardan oluşur.\n\nAşağıdakilerden hangisi ortak tarihimizle ilgili bir olay DEĞİLDİR?",
           ["Çanakkale Savaşı", "Malazgirt Meydan Muharebesi", "Kına gecesi", "Kurtuluş Savaşı"], "C", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Ortak tarih yaşanmış olaylardan, gelenekler ise kuşaktan kuşağa aktarılan uygulamalardan oluşur.", "Çanakkale, Malazgirt ve Kurtuluş Savaşı tarihî olaylardır. Kına gecesi bir gelenektir. Cevap C.",
           {"A": "Tarihî bir savaştır.", "B": "Tarihî bir savaştır.", "D": "Tarihî bir mücadeledir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ali", "Dedem Erzurumlu, anneannem İzmirli. Evimizde hem cağ kebabı hem boyoz yapılır.", dict(giysi=PAL[0], sac=1)),
                         ("Elif", "Biz Hataylıyız, komşumuz Trabzonlu. Bayramlarda birbirimizin yöresel yemeklerini tadarız.", dict(kiz=True, giysi=PAL[2], sac=2))])
S.append(Q("Görselde Ali ile Elif'in konuşmaları verilmiştir.\n\nBu konuşmalardan ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Farklı yörelerin kültürel zenginlikleri paylaşılarak birlik güçlenir.", "Herkes yalnızca kendi yöresinin yemeğini yemelidir.", "Yöresel yemekler yalnızca bayramlarda yapılır.", "Farklı yörelerden insanlar birbirini tanımaz."], "A", "orta", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_09.svg", "a",
           "Yöresel farklılıklar ortak kültürümüzün zenginliğidir.", "Ali'nin evinde farklı yörelerin yemekleri yapılmakta, Elif'in ailesi komşularıyla yemeklerini paylaşmaktadır. Bu paylaşım insanları yakınlaştırır. Cevap A.",
           {"B": "Konuşmalarda farklı yemekler paylaşılır.", "C": "Ali'nin evinde her zaman yapılır.", "D": "Komşular birbirini tanır ve paylaşır."}, cizim=cz("konuşma balonu", "Ali ve Elif", "kod (svg)")))

S.append(Q("Millî bayramlarımızda ortak tarihimizin önemli olayları törenlerle anılır.\n\nMillî bayramlar kutlanmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Okulların daha uzun süre açık kalması", "Bütün geleneklerin aynı kalması", "Ortak tarihimizin önemli olaylarının hatırlanmasının zorlaşması", "Türkçenin daha az konuşulması"], "C", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Millî bayramlar ortak tarih bilincini yaşatır.", "Millî bayramlar TBMM'nin açılışı, Cumhuriyetin ilanı gibi olayları her yıl hatırlatır. Kutlanmasaydı bu olayların hatırlanması zorlaşırdı. Cevap C.",
           {"A": "Okul süresiyle ilgisi yoktur.", "B": "Gelenekler bayramlardan bağımsız olarak değişebilir.", "D": "Dil kullanımıyla doğrudan ilgisi yoktur."}))

S.append(Q("Kızılay 1868 yılında savaşlarda yaralanan askerlere yardım etmek amacıyla kuruldu. Bugün depremden sele, salgından göçe kadar pek çok zor durumda yardım ulaştırmaktadır. Kızılay'ın çalışmalarında binlerce gönüllü görev almakta, halkın bağışları ise bu çalışmaların sürmesini sağlamaktadır.\n\nBu metinden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Kızılay yalnızca savaş zamanlarında çalışan bir kuruluştur.", "Yardımlaşma kurumlaşarak sürekli ve düzenli hâle gelmiştir.", "Kızılay'ın çalışmalarına halk hiç katılmamaktadır.", "Kızılay yalnızca askerlere yardım etmektedir."], "B", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "a",
           "Kızılay gibi kurumlar toplumdaki yardımlaşma geleneğini kalıcı hâle getirir.", "Kızılay yüz elli yılı aşkın süredir farklı zor durumlarda yardım ulaştırmakta, gönüllüler ve bağışlarla çalışmaktadır. Bu, yardımlaşmanın kurumlaştığını gösterir. Cevap B.",
           {"A": "Bugün afet ve göç gibi durumlarda da çalışır.", "C": "Gönüllüler ve bağışçılar halktandır.", "D": "Herkese yardım etmektedir."}))

S.append(Q("Mehmet Âkif Ersoy tarafından yazılan, 12 Mart 1921'de Türkiye Büyük Millet Meclisinde kabul edilen ve milletimizin bağımsızlık ruhunu dile getiren eser aşağıdakilerden hangisidir?",
           ["Gençliğe Hitabe", "Nutuk", "Onuncu Yıl Marşı", "İstiklal Marşı"], "D", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "İstiklal Marşı millî marşımızdır.", "Mehmet Âkif Ersoy'un yazdığı ve 12 Mart 1921'de TBMM'de kabul edilen millî marşımız İstiklal Marşı'dır. Cevap D.",
           {"A": "Gençliğe Hitabe Atatürk'e aittir.", "B": "Nutuk Atatürk'ün eseridir.", "C": "Onuncu Yıl Marşı Cumhuriyetin onuncu yılı için yazılmıştır."}))

G[f"{T}_13"] = kartlar([("Gezi rehberinden", "Türk kahvesi kültürü ve geleneği, 2013 yılında UNESCO'nun İnsanlığın Somut Olmayan Kültürel Mirası Listesi'ne alınmıştır. Türk kahvesi eşliğinde yapılan sohbetler dostlukları pekiştirir.", {})], sutun=1, numara=False)
S.append(Q("Görselde bir gezi rehberinden alınan bilgi verilmiştir.\n\nBu bilgiyi anlamını değiştirmeden ve kişisel yorum ya da yanlış bilgi eklemeden yeniden ifade eden cümle aşağıdakilerden hangisidir?",
           ["Türk kahvesi kültürü 2013'te UNESCO listesine alınmıştır ve kahve sohbetleri dostluğu güçlendirir.", "Türk kahvesi dünyanın en lezzetli içeceğidir; bu yüzden herkes onu her gün içmelidir.", "Türk kahvesi 2013 yılında UNESCO tarafından bulunmuş ve ilk kez içilmeye başlanmıştır.", "UNESCO, 2013 yılında Türk kahvesinin sohbetlerde içilmesini yasaklamıştır."], "A", "orta", "Tip3k", "görselli + yeniden ifade", "kart", f"gorseller/{T}_13.svg", "c",
           "Yeniden ifadede bilgi korunur; kişisel yorum ya da yanlış bilgi eklenmez.", "Doğru seçenek metindeki iki bilgiyi (2013'te UNESCO listesine alınma ve sohbetlerin dostluğu pekiştirmesi) korur. Diğerlerinden biri kişisel yorum ekler, ikisi yanlış bilgi verir. Cevap A.",
           {"B": "\"En lezzetli\" kişisel bir yargıdır.", "C": "2013 listeye alınma yılıdır.", "D": "UNESCO kahveyi koruma altına almıştır."}, cizim=cz("alıntı kartı", "Gezi rehberi", "kod (svg)")))

G[f"{T}_14"] = sutun_grafik("Okul türkü korosundaki öğrenci sayısı", ["6/A", "6/B", "6/C", "6/D"], [8, 12, 10, 6], eksen="Öğrenci sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(Q("Bir okulda, yöresel türküleri yaşatmak için türkü korosu kurulmuştur. Grafikte 6. sınıflardan koroya katılan öğrenci sayıları verilmiştir.\n\nGrafiğe göre koroya en çok öğrenci katılan iki sınıftan toplam kaç öğrenci katılmıştır?",
           ["18", "20", "22", "24"], "C", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_14.svg", "b",
           "Türkü korosu gibi etkinlikler kültürel mirasın yaşatılmasına katkı verir.", "En çok katılım 6/B (12) ve 6/C (10) sınıflarındandır: 12 + 10 = 22. Cevap C.",
           {"A": "6/B ile 6/D toplanmıştır.", "B": "6/B ile 6/A toplanmıştır.", "D": "Toplama hatası yapılmıştır."}, cizim=cz("sütun grafiği", "8-12-10-6", "kod (svg)")))

anahtar(S, "DBACADCBBDACCA")
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
