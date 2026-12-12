from s6_3_2_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V12", isaret=N(6), bant={0: ""})
S.append(Q("Haritada kırmızı kesik çizgi, kâğıt üretiminin İslam dünyasından Avrupa'ya uzanan yolunu; mavi ok ise bir adadan İtalya'ya bilgi aktarımını göstermektedir. Bazı şehirler numaralarla işaretlenmiştir.\n\nİslam medeniyetine ait bilgilerin Sicilya Adası'ndan İtalya'ya aktarılmasında merkez olan şehir hangi numarayla gösterilmiştir?",
           ["6", "3", "4", "5"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Sicilya, Endülüs gibi İslam medeniyetinden Avrupa'ya bilgi aktarımının köprülerinden biridir.", "Mavi ok Sicilya Adası'ndaki 6 numaradan (Palermo) İtalya'ya uzanır. Cevap A.",
           {"B": "3 numara Mısır'daki Kahire'dir.", "C": "4 numara Endülüs'teki Kurtuba'dır.", "D": "5 numara Fransa'daki Paris'tir."}, cizim=cz("harita", "Bilginin yolu (V12)")))

G[f"{T}_02"] = v04_adlar()
S.append(Q("Görselde Elif ve Can kütüphanede çalışmaktadır. Masadaki kırmızı ok, eski bir parşömendeki bilgilerin başka bir dile aktarılarak yeni bir kitaba yazılmasını göstermektedir.\n\nGörseldeki bu durum, İslam medeniyetinde aşağıdaki faaliyetlerden hangisiyle ilişkilendirilir?",
           ["Çeviri faaliyetleri", "Kervansaray yapımı", "Gökyüzü gözlemi", "Çini yapımı"], "A", "kolay", "Tip3h", "görselli + kavram", "resim", f"gorseller/{T}_02.svg", "b",
           "Çeviri faaliyetleri bilginin bir dilden ötekine aktarılmasını sağlamıştır.", "Bilgilerin başka bir dile aktarılarak yeni bir kitaba yazılması çeviridir. Beytülhikme bu faaliyetlerin merkezidir. Cevap A.",
           {"B": "Kervansaray yapımı mimariyle ilgilidir.", "C": "Gökyüzü gözlemi rasathanelerde yapılırdı.", "D": "Çini yapımı sanatla ilgilidir."}, cizim=cz("sahne", "Kütüphane (V04)")))

G[f"{T}_03"] = vv("V07", bant={0: "Çini tabak", 1: "El yazması kitap", 2: "Usturlap"})
S.append(Q("Görselde iki öğrenci bir müzede İslam medeniyetine ait eserleri incelemektedir. Bu eserler bugün farklı ülkelerin müzelerinde korunmakta ve dünyanın her yerinden ziyaretçiler tarafından incelenmektedir.\n\nBu eserlerin insanlığın ortak mirası sayılmasının temel nedeni aşağıdakilerden hangisidir?",
           ["Farklı toplumlarca korunan ve günümüze bilgi aktaran eserler olmaları", "Yalnızca tek bir aileye ait olmaları", "Hiçbir bilgi içermemeleri", "Yakın zamanda üretilmiş olmaları"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_03.svg", "c",
           "Ortak miras, bütün insanlığın yararlandığı ve koruduğu değerlerdir.", "Eserler farklı ülkelerde korunmakta ve herkes tarafından incelenmektedir; geçmişten bugüne bilgi aktarırlar. Cevap A.",
           {"B": "Eserler müzelerde herkese açıktır.", "C": "Kitap ve usturlap gibi eserler bilgi aktarır.", "D": "Bu eserler yüzyıllar öncesine aittir."}, cizim=cz("sahne", "Müze (V07)")))

G[f"{T}_04"] = vv("V09")
S.append(Q("Görselde bir masanın üzerinde terazi, kitap ve mühürlü bir belge bulunmaktadır. Bu öğeler İslam medeniyetinin hukuk alanındaki katkılarını tanıtan bir panoda kullanılacaktır.\n\nPanoda terazi aşağıdaki kavramlardan hangisini simgelemektedir?",
           ["Adalet", "Bilim", "Sanat", "Zenginlik"], "A", "kolay", "Tip4d", "görselli + kavram", "resim", f"gorseller/{T}_04.svg", "b",
           "Terazi, hukukta tarafların eşit tutulmasını, yani adaleti simgeler.", "Hukuk panosunda terazi, iki tarafı eşit tartmayı, yani adaleti simgeler. Cevap A.",
           {"B": "Bilimi usturlap gibi araçlar simgeler.", "C": "Sanatı hat, tezhip gibi eserler simgeler.", "D": "Terazi ticarette de kullanılır; ancak hukuk panosunda zenginliği değil adaleti simgeler."}, cizim=cz("kompozisyon", "Hukuk (V09)")))

G[f"{T}_05"] = tablo_svg(["Kurum", "İşlev"], [["1. Medrese", "a. Hastaların tedavisi"], ["2. Rasathane", "b. Eğitim"], ["3. Darüşşifa", "c. Konaklama"], ["4. Kervansaray", "d. Gökyüzü gözlemi"]], genis=[400, 500], ust="Kurumlar ve işlevleri")
S.append(Q("Tabloda İslam medeniyetindeki bazı kurumlar ve işlevler karışık olarak verilmiştir.\n\nKurumlar işlevleriyle doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?",
           ["1-b, 2-d, 3-a, 4-c", "1-a, 2-d, 3-b, 4-c", "1-b, 2-c, 3-a, 4-d", "1-d, 2-b, 3-c, 4-a"], "A", "orta", "Tip2d", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Her kurum belirli bir toplumsal ihtiyaca hizmet etmiştir.", "Medrese eğitim (b), rasathane gökyüzü gözlemi (d), darüşşifa hastaların tedavisi (a), kervansaray konaklama (c). Cevap A.",
           {"B": "Medrese eğitim kurumudur; darüşşifa hastanedir.", "C": "Rasathane gözlem, kervansaray konaklama yeridir.", "D": "Medrese gözlem yeri değildir."}, cizim=cz("tablo", "Kurum-işlev", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. ipucu", "X. yüzyılda Buhara yakınlarında doğdum.", {}), ("2. ipucu", "Tıp ve felsefe alanlarında eserler yazdım.", {}), ("3. ipucu", "Tıp kitabım Latinceye çevrildi, Avrupa'da yüzyıllarca okutuldu.", {})], sutun=1, baslik="Ben kimim?")
S.append(Q("Kartlarda İslam medeniyetinde yetişen bir bilginle ilgili ipuçları verilmiştir.\n\nİpuçlarında anlatılan bilgin aşağıdakilerden hangisidir?",
           ["İbn Sina", "Harezmi", "Biruni", "Farabi"], "A", "orta", "Tip3g", "görselli + bilgi", "kart", f"gorseller/{T}_06.svg", "a",
           "İbn Sina, El-Kanun fi't-Tıb adlı eseriyle tanınan tıp ve felsefe bilginidir.", "Tıp ve felsefe alanında çalışan, tıp kitabı Avrupa'da yüzyıllarca okutulan bilgin İbn Sina'dır. Cevap A.",
           {"B": "Harezmi matematik alanında çalışmıştır.", "C": "Biruni astronomi, coğrafya ve tarih alanlarında çalışmıştır.", "D": "Farabi felsefe ve müzik alanlarında çalışmıştır; tıp kitabıyla tanınmaz."}, cizim=cz("bilgi kartları", "Ben kimim?", "kod (svg)")))

S.append(Q("İslam medeniyetinde tıp alanıyla ilgili şu ifadeler verilmiştir:\n\nI. Hastaların tedavi edildiği darüşşifalar kurulmuştur.\nII. Bitkilerden ilaç hazırlama bilgileri kitaplara yazılmıştır.\nIII. Ameliyat hiç yapılmamış, yalnızca bitkilerle tedavi uygulanmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "İslam medeniyetinde tıp; hastaneler, ilaç bilgisi ve cerrahi alanlarında gelişmiştir.", "Darüşşifalar kurulmuş (I) ve ilaç bilgileri kitaplara yazılmıştır (II). Endülüslü Zehravi gibi hekimler ameliyat yapmış, cerrahi aletleri tanıtmıştır (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "III yanlıştır.", "D": "III yanlış, I doğrudur."}))

S.append(Q("Endülüs, VIII-XV. yüzyıllar arasında İslam medeniyetinin Avrupa'daki önemli merkezlerinden biri olmuştur.\n\nEndülüs ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Bilgilerin Avrupa'ya aktarılmasında hiçbir rolü olmamıştır.", "Kurtuba önemli bir ilim merkezi olmuştur.", "Kurtuba'daki kütüphanelerde çok sayıda kitap bulunmuştur.", "Kâğıt Avrupa'ya bu bölge üzerinden de ulaşmıştır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Endülüs, İslam medeniyetiyle Avrupa arasında bir köprüdür.", "Endülüs, çeviriler ve ilim merkezleriyle bilgilerin Avrupa'ya aktarılmasında önemli rol oynamıştır. Cevap A.",
           {"B": "Kurtuba Avrupa'dan öğrenci çeken bir ilim merkeziydi.", "C": "Kurtuba büyük kütüphaneleriyle tanınırdı.", "D": "Kâğıt Avrupa'ya Endülüs üzerinden de geçmiştir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emre", "Ödevimde İslam medeniyetinin bilime katkısına bir örnek vereceğim. Hangisini seçsem?", dict(kiz=False, giysi=PAL[3], sac=1))])
S.append(Q("Görselde Emre, ödevi için bir örnek aramaktadır.\n\nEmre için en uygun örnek ve gerekçesi aşağıdakilerden hangisidir?",
           ["Harezmi'nin cebir çalışmaları; çünkü matematikte yeni bir dal ortaya koymuştur.", "Kervansaraylar; çünkü ticaret yolları üzerinde yapılmıştır.", "Kadılık; çünkü davalar yazılı kurallara göre görülmüştür.", "Tezhip; çünkü kitap sayfaları altınla süslenmiştir."], "A", "kolay", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Bilim alanındaki katkılar matematik, astronomi, tıp gibi dallarda görülür.", "Emre bilime katkı arıyor. Harezmi'nin cebir çalışmaları matematik alanındadır; bilime katkıya örnektir. Cevap A.",
           {"B": "Kervansaray mimariyle ilgilidir.", "C": "Kadılık hukukla ilgilidir.", "D": "Tezhip sanatla ilgilidir."}, cizim=cz("konuşma balonu", "Emre'nin ödevi", "kod (svg)")))

S.append(Q("Eski Yunan bilginlerinin pek çok eseri IX. yüzyılda Beytülhikme'de Arapçaya çevrilmiştir. Bu eserlerin bir kısmının Yunanca asılları sonradan kaybolmuş, bugün yalnızca Arapça çevirileri sayesinde bilinmektedir.\n\nBu çeviriler yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Eski Yunan bilginlerinin bazı eserleri günümüze ulaşmayabilirdi.", "Yunanca hiçbir zaman yazılmazdı.", "Arapça bir bilim dili olarak hiç gelişmezdi.", "İslam dünyasında hiç kitap yazılmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Çeviriler eserlerin korunmasını ve günümüze ulaşmasını da sağlamıştır.", "Bazı eserlerin asılları kaybolmuş ve yalnızca Arapça çevirileriyle bilinmektedir. Çeviriler olmasaydı bu eserler günümüze ulaşmayabilirdi. Cevap A.",
           {"B": "Yunanca eserler çevirilerden önce yazılmıştır.", "C": "Arapça çeviriler dışında da pek çok bilim eserinde kullanılmıştır; bu aşırı bir genellemedir.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("İslam medeniyetinde medreselerde okuyan bir öğrenci, bir hocadan aldığı dersi başarıyla tamamladığında ona \"icazet\" adı verilen bir belge verilirdi. Bu belge, öğrencinin o konuyu öğretebileceğini gösterirdi.\n\nBu uygulamanın eğitim alanındaki katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Öğrenilen bilginin bir belgeyle onaylanması, eğitimin düzenli ve güvenilir biçimde yürütülmesine katkı sağlamıştır.", "İcazet yalnızca zengin ailelerin çocuklarına verildiği için eğitim toplumun küçük bir kesimine ayrılmış ve öğrenci sayısı azalmıştır.", "İcazet en çok öğrencinin hangi medresede kaldığını göstermek için kullanıldığından, eğitimin içeriğinden çok barınma düzeninin takip edilmesine yaramıştır.", "İcazet verilmesi öğrencilerin derslere devam etmesini gereksiz kılmış, bu nedenle medreselerde düzenli eğitim sona ermiştir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Belgelendirme, eğitimin düzenini ve güvenilirliğini artırır.", "İcazet, öğrencinin bir konuyu öğrendiğini ve öğretebileceğini gösteren bir belgedir; eğitimin düzenli ve güvenilir olmasını sağlamıştır. Cevap A.",
           {"B": "Metinde icazetin dersi tamamlayan öğrenciye verildiği belirtilmiştir.", "C": "İcazet, öğrencinin konuyu öğretebileceğini gösteren bir eğitim belgesidir; barınmayla ilgili değildir.", "D": "İcazet dersi tamamlayana verildiğinden derse devamı gerektirir."}))

S.append(Q("Yazıyı belirli ölçü ve kurallara göre güzel ve estetik biçimde yazma sanatına ne ad verilir?",
           ["Hat", "Tezhip", "Minyatür", "Çini"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Hat, İslam medeniyetinde gelişen güzel yazı sanatıdır.", "Yazının kurallarına göre güzel yazılmasına hat denir. Cevap A.",
           {"B": "Tezhip kitap süsleme sanatıdır.", "C": "Minyatür kitaplardaki küçük resimlerdir.", "D": "Çini desenli pişmiş toprak kaplamadır."}))

G[f"{T}_13"] = sutun_grafik("Latinceye çevrilen kitapların alanları (temsilî)", ["Astronomi", "Tıp", "Matematik", "Felsefe"], [12, 15, 9, 6], eksen="Kitap sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Grafikte İspanya'da Arapçadan Latinceye çevrilen bazı kitapların alanlarına göre sayıları verilmiştir.\n\nTıp ve matematik alanlarında çevrilen kitapların toplamı kaçtır?",
           ["24", "21", "27", "15"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikten okunan değerler toplanır.", "Tıp 15, matematik 9 kitaptır. 15 + 9 = 24. Cevap A.",
           {"B": "Astronomi ve matematiğin toplamıdır.", "C": "Astronomi ve tıbbın toplamıdır.", "D": "Yalnızca tıbbın değeridir."}, cizim=cz("sütun grafik", "Çeviri alanları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Şifalı bitkileri toplama"), ("2", "Bitkileri kurutma"), ("3", "?"), ("4", "Hastaya ilacı verme")], yon='yatay')
S.append(Q("Görseldeki akışta bir darüşşifada bitkilerden ilaç hazırlanma süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Bitkileri havanda dövüp ilaç hazırlama", "Şifalı bitkileri toplama", "Hastayı muayene etme", "İlacın tarifini kitaba yazma"], "A", "orta", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "İlaç hazırlama toplama, kurutma, dövme ve karıştırma aşamalarından geçer.", "Kurutulan bitkiler havanda dövülüp ilaç hazırlanır, ardından hastaya verilir. Cevap A.",
           {"B": "Bitkiler 1. adımda toplanmıştır.", "C": "Muayene ilaç hazırlamadan önce yapılır.", "D": "Tarifi yazmak ilacı hazırlamak değildir; hastaya ilacı vermek için önce ilaç hazırlanmalıdır."}, cizim=cz("akış", "İlaç hazırlama", "kod (svg)")))

anahtar_s(S, 3206, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
