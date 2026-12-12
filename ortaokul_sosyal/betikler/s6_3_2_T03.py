from s6_3_2_ortak import *
G = {}; S = []; T = "T03"
ALAN = {0: "Eğitim", 1: "Bilim", 2: "Hukuk", 3: "Sanat", 4: "Mimari"}

G[f"{T}_01"] = vv("V05", isaret=N(6))
S.append(Q("Kartlarda İslam mimarisine ait bazı yapılar ve yapı bölümleri numaralarla gösterilmiştir.\n\nCaminin iç duvarında kıble yönünü gösteren, nişe benzeyen bölüm hangi numaralı kartta verilmiştir?",
           ["5", "1", "4", "6"], "A", "orta", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_01.svg", "b",
           "Mihrap, camide kıble yönünü gösteren bölümdür.", "5 numaralı kartta duvara oyulmuş, çini süslemeli niş görülmektedir; bu mihraptır. Cevap A.",
           {"B": "1 numara kubbeli ve minareli bir camidir.", "C": "4 numara abdest alınan şadırvandır.", "D": "6 numara merdivenli minberdir."}, cizim=cz("kartlar", "Mimari (V05)")))

G[f"{T}_02"] = vv("V03", bant=ALAN, isaret=N(8))
S.append(Q("Görselin üst kısmında beş alan, altta ise İslam medeniyetine ait bazı eser ve araçlar numaralı kartlarda verilmiştir.\n\nYalnızca mimari eserlerin yer aldığı kartlar aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["1, 4 ve 8", "2, 6 ve 7", "3, 5 ve 6", "4, 5 ve 7"], "A", "orta", "Tip3h", "görselli + sınıflama", "şema", f"gorseller/{T}_02.svg", "b",
           "Yapılar mimari alanıyla ilişkilendirilir.", "1 numarada medrese binası, 4 numarada kervansaray, 8 numarada şadırvan vardır; üçü de yapıdır. Cevap A.",
           {"B": "2 çini tabak, 6 tezhip, 7 parşömendir; yapı değildir.", "C": "3, 5 ve 6 sanat eseri ve araçtır.", "D": "5 kum saati, 7 parşömendir."}, cizim=cz("sınıflama", "Eser-alan (V03)")))

G[f"{T}_03"] = vv("V07", bant={0: "1. vitrin", 1: "2. vitrin", 2: "3. vitrin"})
S.append(Q("Görselde iki öğrenci bir müzede İslam medeniyetine ait eserleri incelemektedir. 1. vitrinde desenli bir çini tabak, 2. vitrinde el yazması bir kitap, 3. vitrinde ise bir usturlap sergilenmektedir.\n\nVitrinlerdeki eserler 1'den 3'e doğru sırasıyla hangi alanlarla ilişkilendirilir?",
           ["Sanat – Eğitim – Bilim", "Mimari – Hukuk – Bilim", "Sanat – Bilim – Eğitim", "Bilim – Eğitim – Sanat"], "A", "orta", "Tip4b", "görselli + eşleştirme", "resim", f"gorseller/{T}_03.svg", "b",
           "Eserler ilgili oldukları alanlarla ilişkilendirilir.", "Çini tabak bir sanat eseridir, el yazması kitap eğitim ve bilginin aktarılmasıyla, usturlap ise astronomiyle yani bilimle ilgilidir. Cevap A.",
           {"B": "Çini tabak bir yapı değildir; kitap da hukuk kitabı olarak verilmemiştir.", "C": "Usturlap bilim aracıdır; 3. vitrindedir.", "D": "Çini tabak bilim değil sanat eseridir."}, cizim=cz("sahne", "Müze (V07)")))

G[f"{T}_04"] = vv("V10", isaret={0: "K", 1: "L", 2: "M"})
S.append(Q("Görselde bir kitap (K), şifalı otlar (L) ve ilaç hazırlamada kullanılan bir havan (M) yer almaktadır. İslam medeniyetinde hekimler, bitkilerden ilaç hazırlama bilgilerini ayrıntılı biçimde kitaplara yazmıştır.\n\nBu bilgilerin kitaplara yazılmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Bilginin kaybolmadan sonraki kuşaklara aktarılması", "Bitkilerin satışının yasaklanması", "Havan yapımının öğretilmesi", "Hastaların kitap okumaya özendirilmesi"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_04.svg", "c",
           "Yazıya geçirilen bilgi korunur ve sonraki kuşaklara aktarılır.", "İlaç bilgilerinin kitaplara yazılması, bu bilgilerin unutulmadan başka hekimlere ve sonraki kuşaklara aktarılmasını sağlamıştır. Cevap A.",
           {"B": "Kitaplar ilaç hazırlamayı öğretir; bitki satışını yasaklamaz.", "C": "Kitaplar havan yapımını değil ilaç hazırlamayı anlatır.", "D": "Bu kitaplar hastalar için değil hekimler için yazılmıştır."}, cizim=cz("kompozisyon", "Tıp (V10)")))

G[f"{T}_05"] = tablo_svg(["Bilgin", "Doğum yılı (yaklaşık)", "Alan"], [["İbn Sina", "980", "Tıp, felsefe"], ["Harezmi", "780", "Matematik"], ["Biruni", "973", "Astronomi, coğrafya"], ["Farabi", "870", "Felsefe, müzik"]], genis=[220, 340, 380], ust="Bilginler")
S.append(Q("Tabloda İslam medeniyetinde yetişen bazı bilginler ve yaklaşık doğum yılları verilmiştir.\n\nBu bilginlerin doğum yıllarına göre en eskiden en yeniye doğru sıralanışı aşağıdakilerden hangisidir?",
           ["Harezmi – Farabi – Biruni – İbn Sina", "Harezmi – Biruni – Farabi – İbn Sina", "Farabi – Harezmi – İbn Sina – Biruni", "İbn Sina – Biruni – Farabi – Harezmi"], "A", "orta", "Tip5c", "tablolu + sıralama", "tablo", f"gorseller/{T}_05.svg", "a",
           "Kronolojik sıralamada küçük yıl daha eskidir.", "Doğum yılları küçükten büyüğe 780 (Harezmi), 870 (Farabi), 973 (Biruni), 980 (İbn Sina) biçimindedir. Cevap A.",
           {"B": "Biruni (973), Farabi'den (870) sonra doğmuştur.", "C": "Harezmi (780) en eski bilgindir.", "D": "Bu sıralama en yeniden en eskiye doğrudur."}, cizim=cz("tablo", "Bilginler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Vakıf nedir?", "Bir kişinin malını, toplumun yararına sürekli hizmet vermesi için bağışlamasıdır.", {}), ("Vakıfla yapılanlar", "Medrese, darüşşifa, kervansaray, kütüphane, çeşme", {}), ("Hizmet", "Bu yapıların giderleri vakfın gelirleriyle karşılanırdı.", {})], sutun=1)
S.append(Q("Kartlarda İslam medeniyetinde yaygınlaşan vakıflarla ilgili bilgiler verilmiştir.\n\nKartlara göre vakıflarla ilgili aşağıdakilerden hangisi doğrudur?",
           ["Eğitim, sağlık ve ticaret gibi farklı alanlarda hizmet sunulmasını sağlamıştır.", "Yalnızca devlet tarafından kurulabilmiştir.", "Yalnızca cami yapımı için kurulmuştur.", "Hizmetler kısa bir süre sonra sona ermiştir."], "A", "orta", "Tip3e", "görselli + doğru", "kart", f"gorseller/{T}_06.svg", "b",
           "Vakıflar toplumun eğitim, sağlık ve barınma gibi ihtiyaçlarını karşılamıştır.", "Vakıflarla medrese (eğitim), darüşşifa (sağlık), kervansaray (ticaret ve yolculuk) gibi yapılar kurulmuştur. Cevap A.",
           {"B": "Kartta vakfı bir kişinin kurabileceği belirtilmiştir.", "C": "Vakıflarla medrese, darüşşifa gibi pek çok yapı kurulmuştur.", "D": "Vakıflar sürekli hizmet vermek amacıyla kurulmuştur."}, cizim=cz("bilgi kartları", "Vakıf", "kod (svg)")))

S.append(Q("Kervansaraylarla ilgili şu ifadeler verilmiştir:\n\nI. Ticaret yolları üzerinde yapılmıştır.\nII. Yolculara ve tüccarlara konaklama imkânı sunmuştur.\nIII. Hastaların tedavi edildiği başlıca yerlerdir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Kervansaraylar ticaret yolları üzerindeki konaklama yapılarıdır.", "Kervansaraylar ticaret yolları üzerinde yapılmış (I) ve yolculara konaklama imkânı sunmuştur (II). Hastaların tedavi edildiği yerler darüşşifalardır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır; hastalar darüşşifalarda tedavi edilirdi.", "D": "III yanlıştır."}))

S.append(Q("IX. yüzyılda kurulan Beytülhikme, İslam medeniyetinin önemli bilim merkezlerinden biridir.\n\nBeytülhikme ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Endülüs'teki Kurtuba şehrinde kurulmuştur.", "Bağdat'ta kurulmuştur.", "Farklı dillerdeki eserler burada Arapçaya çevrilmiştir.", "Bilginler burada farklı medeniyetlerin eserlerini incelemiştir."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Beytülhikme Abbasiler döneminde Bağdat'ta kurulmuştur.", "Beytülhikme Bağdat'ta kurulmuştur; Kurtuba'da değildir. Cevap A.",
           {"B": "Beytülhikme Bağdat'tadır.", "C": "Beytülhikme bir çeviri merkezidir.", "D": "Yunan, Hint ve İran eserleri burada incelenmiştir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Zeynep", "Kâğıdı ilk Avrupalılar üretmiş, sonra İslam dünyasına öğretmişler.", dict(kiz=True, giysi=PAL[2], sac=1))])
S.append(Q("Görselde Zeynep'in kâğıt hakkında söylediği verilmiştir. Zeynep'in bilgisi yanlıştır.\n\nZeynep'in bilgisini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Kâğıt Çin'de bulunmuş, üretimi İslam dünyasından Endülüs ve Sicilya yoluyla Avrupa'ya geçmiştir.", "Kâğıt Endülüs'te icat edilmiş, oradan Çin'e götürülmüştür.", "Kâğıt Çin'de bulunmuş, Avrupa üzerinden İslam dünyasına gelmiştir.", "Kâğıt İslam dünyasında hiç kullanılmamıştır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Kâğıt üretimi Semerkant'tan Bağdat'a, oradan Mısır, Endülüs ve Sicilya yoluyla Avrupa'ya yayılmıştır.", "Kâğıt Çin'de bulunmuştur; üretimi Avrupa'dan İslam dünyasına değil, İslam dünyasından Avrupa'ya geçmiştir. Cevap A.",
           {"B": "Kâğıt Endülüs'te icat edilmemiştir; yol yönü de yanlıştır.", "C": "Kâğıt Çin'de bulunmuştur ama Avrupa'ya İslam dünyasından geçmiştir; yön yanlıştır.", "D": "Kâğıt İslam dünyasında yaygın biçimde kullanılmıştır."}, cizim=cz("konuşma balonu", "Zeynep'in yanılgısı", "kod (svg)")))

S.append(Q("Usturlap; yıldızların ve Güneş'in konumunu ölçerek zamanı, yönü ve bulunulan yeri belirlemeye yarayan bir araçtır. İslam bilginleri bu aracı geliştirerek yaygın biçimde kullanmıştır.\n\nUsturlap geliştirilip yaygınlaşmasaydı o dönemde aşağıdakilerden hangisi beklenirdi?",
           ["Yolcuların ve denizcilerin yön ve zaman belirlemesi zorlaşırdı.", "Kervansaray yapımı tamamen dururdu.", "Kitaplar hiç yazılamazdı.", "Bütün bilim çalışmaları sona ererdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Bilim araçları günlük yaşamdaki sorunların çözümüne katkı sağlar.", "Usturlap yön, zaman ve yer belirlemeye yaradığından olmasaydı yolcular ve denizciler bu konularda zorlanırdı. Cevap A.",
           {"B": "Kervanlar başka yollarla da yön bulabilirdi; bu aşırı bir genellemedir.", "C": "Usturlap kitap yazımıyla ilgili değildir.", "D": "Bilim yalnızca usturlaba bağlı değildir."}))

S.append(Q("İslam mimarisinde kubbe, kemer, avlu ve çini süslemeler farklı toplumların yapı tekniklerinden de yararlanılarak geliştirilmiştir. Bu özellikler sonraki yüzyıllarda pek çok farklı bölgedeki yapıda kullanılmıştır.\n\nBu durumun insanlığın ortak mirasına katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Farklı geleneklerden beslenerek geliştirilen yapı teknikleri, sonraki yapıları etkileyerek ortak bir mimari mirasın oluşmasına katkı sağlamıştır.", "İslam mimarisi başka toplumların yapı tekniklerinden hiç yararlanmadan, yalnızca kendi içinde gelişmiş ve hiçbir yapıyı etkilememiştir.", "Kubbe ve kemer yalnızca saraylarda kullanıldığı için bu teknikler halkın kullandığı yapılara hiçbir zaman ulaşmamıştır.", "Bu yapı özellikleri daha çok süsleme amacı taşıdığından yapıların dayanıklılığına bir katkı sağlamamış, yalnızca görünüşlerini değiştirmiştir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Medeniyetler birbirinden etkilenerek ortak mirası zenginleştirir.", "Metinde tekniklerin farklı toplumlardan da yararlanılarak geliştirildiği ve sonra pek çok bölgede kullanıldığı belirtilmiştir. Bu, ortak bir mimari mirasa katkıdır. Cevap A.",
           {"B": "Metinde farklı toplumların tekniklerinden yararlanıldığı belirtilmiştir.", "C": "Bu teknikler camiler, medreseler gibi halkın kullandığı yapılarda da görülür.", "D": "Kubbe ve kemer yapının yükünü taşımaya yarayan tekniklerdir; yalnızca süsleme değildir."}))

S.append(Q("XIII. yüzyılda Meraga şehrinde kurulan ve gökyüzü gözlemlerinin yapıldığı bilim merkezine verilen genel ad aşağıdakilerden hangisidir?",
           ["Rasathane", "Darüşşifa", "Medrese", "Kervansaray"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Rasathane, gök cisimlerinin gözlemlendiği bilim merkezidir.", "Gökyüzü gözlemlerinin yapıldığı merkezlere rasathane denir; Meraga Rasathanesi bunların en ünlülerindendir. Cevap A.",
           {"B": "Darüşşifa hastanedir.", "C": "Medrese eğitim kurumudur.", "D": "Kervansaray konaklama yapısıdır."}))

G[f"{T}_13"] = sutun_grafik("Sınıf panosundaki kartların alanlara göre sayısı", ["Eğitim", "Bilim", "Hukuk", "Sanat", "Mimari"], [4, 7, 2, 5, 6], eksen="Kart sayısı", ymax=8, adim=1, deger_yaz=True)
S.append(Q("Bir sınıf, İslam medeniyetinin katkılarını tanıtan kartlarla bir pano hazırlamıştır. Grafikte kartların alanlara göre sayısı verilmiştir.\n\nBilim ve mimari kartlarının toplamı, diğer alanların kartlarının toplamından kaç fazladır?",
           ["2", "3", "4", "13"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki değerler gruplanarak toplanır ve karşılaştırılır.", "Bilim ve mimari: 7 + 6 = 13. Diğerleri: 4 + 2 + 5 = 11. 13 − 11 = 2. Cevap A.",
           {"B": "Bilim ile hukuk arasındaki fark değil, iki grubun farkı sorulmuştur.", "C": "Mimari ile hukukun farkıdır.", "D": "Yalnızca bilim ve mimarinin toplamıdır."}, cizim=cz("sütun grafik", "Pano kartları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Gökyüzünü gözlemleme"), ("2", "Ölçümleri kaydetme"), ("3", "?"), ("4", "Sonuçları kitapta yazma")], yon='yatay')
S.append(Q("Görseldeki akışta gökyüzünü inceleyen bir bilginin izlediği adımlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kayıtları karşılaştırıp hesaplama yapma", "Kitabın kapağını ciltleme", "Gözlem araçlarını hazırlama", "Sonuçları öğrencilere anlatma"], "A", "orta", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "c",
           "Bilimsel çalışma gözlem, kayıt, hesaplama ve sonuçları yazma adımlarıyla ilerler.", "Kaydedilen ölçümler karşılaştırılıp hesaplanmadan sonuç yazılamaz. Cevap A.",
           {"B": "Ciltleme, kitap yazıldıktan sonra yapılır.", "C": "Araçlar gözlemden önce hazırlanır; 1. adımdan önce gelir.", "D": "Sonuçlar hesaplanıp yazıldıktan sonra anlatılabilir."}, cizim=cz("akış", "Rasathane çalışması", "kod (svg)")))

anahtar_s(S, 3203, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
