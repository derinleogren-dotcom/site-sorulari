from s6_1_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V03", bant={0: "Geçen yıl", 1: "Bu yıl"})
S.append(Q("Görselde Defne'nin okul futbol takımındaki geçen yılki ve bu yılki durumu gösterilmiştir. Bu yılki görselde Defne'nin kolunda kaptanlık bandı vardır ve takıma yeni katılan bir öğrenciye yol göstermektedir.\n\nGörsele göre Defne'nin takımdaki rolüyle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Takımdan ayrılarak antrenör olmuştur.", "Oyunculuğunun yanında kaptanlık rolünü de üstlenmiştir.", "Takıma yeni katılan bir oyuncu olmuştur.", "Takımdaki rolü bir yıl içinde hiç değişmemiştir."], "B", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_01.svg", "c",
           "Aynı grupta zamanla yeni roller üstlenilebilir.", "Defne bu yıl da takımdadır ve oyuncudur; kol bandı ona kaptanlık rolünün de verildiğini gösterir. Yeni oyuncuya yol göstermesi kaptanlığın bir sorumluluğudur. Cevap B.",
           {"A": "Antrenör yetişkindir; Defne hâlâ oyuncudur.", "C": "Yeni oyuncu yanındaki küçük öğrencidir.", "D": "Kaptanlık yeni bir roldür."}, cizim=cz("önce/sonra", "Defne oyuncu → kaptan (V03)")))

G[f"{T}_02"] = vv("V04", bant={0: "Geçmiş", 1: "Bugün", 2: "Gelecek"})
S.append(Q("Tabloda Zeynep'in geçmişte, bugün ve gelecekte dâhil olduğu ya da olmayı planladığı gruplar ✓ ile gösterilmiştir. Satırlardaki simgeler yukarıdan aşağıya aile, okul, futbol takımı ve hastaneyi göstermektedir.\n\nTabloya göre aşağıdakilerden hangisi söylenebilir?",
           ["Zeynep geçmişte futbol takımında oynamıştır.", "Zeynep gelecekte aile grubundan ayrılacaktır.", "Zeynep gelecekte bir hastanede çalışmayı planlamaktadır.", "Zeynep okul grubuna yalnızca gelecekte dâhil olacaktır."], "C", "orta", "Tip5b", "görselli + tablo okuma", "tablo", f"gorseller/{T}_02.svg", "ç",
           "Kişi gelecekte meslek gruplarına dâhil olabilir; aile grubu hayat boyu sürer.", "Hastane satırında yalnızca \"Gelecek\" sütununda ✓ vardır; Zeynep gelecekte hastanede çalışarak yeni bir gruba dâhil olmayı planlamaktadır. Cevap C.",
           {"A": "Futbol takımı yalnızca bugün işaretlidir.", "B": "Aile satırı üç sütunda da işaretlidir.", "D": "Okul geçmiş ve bugün işaretlidir, gelecek boştur."}, cizim=cz("tablo", "Zeynep geçmiş-bugün-gelecek (V04)")))

G[f"{T}_03"] = vv("V07", bant={0: "4", 1: "Hayat evrelerine göre dâhil olunan grup sayısı"})
S.append(Q("Grafikte bir insanın hayat evrelerine göre dâhil olduğu grup sayısı gösterilmiştir. Sütunların altındaki figürler soldan sağa çocukluk, okul çağı, yetişkinlik ve yaşlılık evrelerini simgelemektedir.\n\nYetişkinlikten yaşlılığa geçerken grup sayısının azalmasının en olası nedeni aşağıdakilerden hangisidir?",
           ["Emeklilikle birlikte iş yerindeki gruptan ayrılınması", "Yaşlılıkta aile grubunun tamamen sona ermesi", "Yaşlıların hiçbir arkadaş grubuna katılamaması", "Okula yeniden başlanarak öğrenci olunması"], "A", "orta", "Tip3j", "grafikli + neden", "grafik", f"gorseller/{T}_03.svg", "a",
           "Emeklilik, kişinin meslek grubundaki rolünü sona erdirir.", "Yetişkin sütunu yaşlı sütunundan biraz yüksektir. Yaşlılıkta emeklilikle iş yerindeki gruptan ayrılmak grup sayısını azaltır. Aile ve arkadaş grupları sürer. Cevap A.",
           {"B": "Aile grubu yaşlılıkta da sürer.", "C": "Yaşlılar da arkadaş ve dernek gruplarına katılır.", "D": "Okula başlamak grup sayısını artırırdı."}, cizim=cz("sütun grafiği", "Evrelere göre grup sayısı (V07)")))

G[f"{T}_04"] = vv("V10", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki akışta bir insanın hayatındaki dört dönem birer nesneyle simgelenmiştir: okul çantası, kitap yığını, beyaz önlük ve satranç takımı.\n\nBu nesnelerin simgelediği roller sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Emekli – öğrenci – doktor – üniversite öğrencisi", "Öğrenci – doktor – üniversite öğrencisi – emekli", "Doktor – öğrenci – emekli – üniversite öğrencisi", "Öğrenci – üniversite öğrencisi – doktor – emekli"], "D", "kolay", "Tip4a", "görselli + simge", "şema", f"gorseller/{T}_04.svg", "b",
           "Hayat boyunca roller belli bir sırayla değişir.", "Okul çantası öğrenciliği, kitap yığını yükseköğrenimi, beyaz önlük doktorluğu (meslek), satranç takımı emekliliği simgeler. Cevap D.",
           {"A": "Satranç en sondaki emekliliği simgeler.", "B": "Kitaplar önlükten önce gelir.", "C": "Çanta ilk sıradadır."}, cizim=cz("akış", "Çanta → kitaplar → önlük → satranç (V10)")))

G[f"{T}_05"] = vv("V11", bant={0: "Zeynep", 1: "Emre", 2: "Can", 3: "Elif", 4: "Öğretmen"})
S.append(Q("Görselde 6/B sınıfında sınıf başkanı seçimi yapılmaktadır. Yakalarında rozet bulunan Zeynep ve Emre adaydır; oylar ortadaki sandığa atılmaktadır.\n\nSeçimden sonra sınıfta aşağıdakilerden hangisinin olması beklenir?",
           ["Adayların ikisinin de öğrencilik rolü sona erer.", "Seçimi kaybeden aday sınıf grubundan ayrılır.", "Seçilen adayın öğrencilik rolüne başkanlık rolü eklenir.", "Oy kullanan öğrenciler başkanlık rolünü üstlenir."], "C", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_05.svg", "a",
           "Seçimle aynı grupta yeni bir rol kazanılabilir.", "Seçimi kazanan aday hâlâ öğrencidir; buna sınıf başkanlığı rolü eklenir. Kaybeden aday sınıfta öğrenci olarak kalır. Cevap C.",
           {"A": "İki aday da öğrenci olmayı sürdürür.", "B": "Kaybeden aday sınıfın öğrencisi olarak kalır.", "D": "Başkanlığı yalnızca seçilen aday üstlenir."}, cizim=cz("sahne", "Sınıf başkanı seçimi (V11)")))

G[f"{T}_06"] = karsilastir(("Dedemin çocukluğu", ["Aile", "Köy okulu", "Köyün imece grubu", "Köydeki oyun arkadaşları"]), ("Benim çocukluğum", ["Aile", "Şehirdeki okul", "Robotik kodlama kulübü", "İnternetten satranç grubu"]))
S.append(Q("Görselde Can'ın, dedesinin çocukken dâhil olduğu gruplarla kendi dâhil olduğu grupları karşılaştırdığı tablo verilmiştir.\n\nBu karşılaştırmadan ulaşılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Geçmişteki grupların hiçbiri bugün yoktur.", "Aile ve okul sürerken zamanla yeni grup türleri ortaya çıkmıştır.", "Çocukların dâhil olduğu grup sayısı zamanla azalmıştır.", "Teknoloji, çocukların aileleriyle bağını tamamen koparmıştır."], "B", "orta", "Tip5d", "görselli + karşılaştırma", "kart", f"gorseller/{T}_06.svg", "c",
           "Toplum değiştikçe insanların dâhil olduğu gruplar da değişir.", "İki listede de aile ve okul vardır. Can'ın listesinde ise robotik kulübü ve internetten satranç grubu gibi dedesinin çocukluğunda olmayan gruplar bulunmaktadır. Cevap B.",
           {"A": "Aile ve okul iki dönemde de vardır.", "C": "İki listede de dört grup vardır.", "D": "Can'ın listesinde de aile vardır."}, cizim=cz("karşılaştırma", "Dede ve Can'ın çocukluğu", "kod (svg)")))

S.append(Q("Kerem 11 yaşındadır. Kerem'in gelecekteki grupları ve rolleriyle ilgili şu önermeler yapılmıştır:\n\nI. Bir meslek grubuna dâhil olarak çalışan rolünü üstlenebilir.\nII. Doğduğu aileden ayrılıp başka bir ailenin evladı olarak yeniden doğabilir.\nIII. Gönüllü bir kuruluşa katılarak gönüllü rolünü üstlenebilir.\n\nBu önermelerden hangileri gerçekleşebilir?",
           ["I ve III", "Yalnız II", "I ve II", "I, II ve III"], "A", "zor", "Tip1", "öncüllü + gelecek önermesi", "metin", None, "ç",
           "Gelecekte meslek ve gönüllülük gibi gruplara dâhil olunabilir; doğuştan gelen aile bağı değişmez.", "Kerem büyüyünce bir meslek grubunda çalışabilir (I) ve gönüllü bir kuruluşa katılabilir (III). Doğuştan kazanılan evlatlık rolü değişmez; II gerçekleşemez. Cevap A.",
           {"B": "II gerçekleşemez.", "C": "II gerçekleşemez, III gerçekleşebilir.", "D": "II gerçekleşemez."}))

S.append(Q("Kişi bazı gruplara doğuştan, bazılarına ise kendi isteğiyle sonradan dâhil olur.\n\nAşağıdakilerden hangisi kişinin kendi isteğiyle sonradan dâhil olduğu bir grup DEĞİLDİR?",
           ["Satranç kulübü", "Aile", "İzci grubu", "Gönüllü yardım derneği"], "B", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "b",
           "Aileye doğuştan dâhil olunur.", "Satranç kulübüne, izci grubuna ve yardım derneğine kişi kendi isteğiyle katılır. Aileye ise doğuştan dâhil olunur. Cevap B.",
           {"A": "Kulübe istekle katılınır.", "C": "İzciliğe istekle katılınır.", "D": "Derneklere istekle üye olunur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = akis([("5. sınıf", "Sınıfın öğrencisi"), ("6. sınıf", "Kütüphane kulübü üyesi"), ("Ocak", "Kulübün sekreteri"), ("7. sınıf", "Kulübün başkanı")], yon='yatay')
S.append(Q("Görseldeki akışta Selin'in okuldaki rolleri zaman sırasıyla verilmiştir (\"Ocak\", 6. sınıfın ocak ayını gösterir).\n\nAkıştan çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Selin her yıl farklı bir okula geçmiştir.", "Selin'in rolleri hep aynı kalmıştır.", "Bir gruptaki rol, zamanla sorumluluğu artacak biçimde değişebilir.", "Kulüp başkanı olunca sınıfın öğrencisi olma rolü biter."], "C", "orta", "Tip3g", "görselli + sonuç", "şema", f"gorseller/{T}_09.svg", "d",
           "Kişi bir grupta zamanla daha fazla sorumluluk gerektiren roller üstlenebilir.", "Selin kulübe üye olarak katılmış, önce sekreter sonra başkan olmuştur; her yeni rol daha fazla sorumluluk getirir. Cevap C.",
           {"A": "Akışta okul değişikliğinden söz edilmez.", "B": "Rolleri üye → sekreter → başkan diye değişmiştir.", "D": "Başkan da o okulun öğrencisidir."}, cizim=cz("akış", "Selin'in rolleri", "kod (svg)")))

S.append(Q("Öğretmen, öğrencilerden gruplarının ve rollerinin gelecekte nasıl değişebileceğini düşünmelerini istemiştir. Dört öğrenci şunları söylemiştir:\n\nAli: \"Üniversiteye gidersem yeni bir öğrenci grubuna katılırım.\"\nDefne: \"Ben on yıl sonra da bu sınıfın öğrencisi olacağım.\"\nEmre: \"Büyüyünce bir meslek sahibi olunca çalışan rolüm olacak.\"\nElif: \"Kardeşim doğarsa abla olacağım.\"\n\nHangi öğrencinin söylediği gerçekleşemez?",
           ["Defne", "Ali", "Elif", "Emre"], "A", "kolay", "Tip3d", "bağlam + hata bulma", "metin", None, "a",
           "Okuldaki sınıf grubu her yıl değişir; öğrencilik belli bir dönemle sınırlıdır.", "Öğrenciler her yıl üst sınıfa geçer; on yıl sonra Defne bu sınıfta olmayacaktır. Diğerlerinin söyledikleri gerçekleşebilir. Cevap A.",
           {"B": "Üniversite yeni bir gruptur.", "C": "Kardeşin doğması abla rolü kazandırır.", "D": "Meslek sahibi olunca çalışan rolü kazanılır."}))

G[f"{T}_11"] = tablo_svg(["Yıl", "Olay", "Arda'nın yeni rolü"], [["2015", "Kız kardeşi doğdu.", "Ağabey"], ["2020", "İlkokula başladı.", "Öğrenci"], ["2023", "İzci grubuna katıldı.", "İzci"], ["2025", "Kuzeni doğdu.", "Kuzen"]], genis=[160, 440, 400], ust="Arda'nın yeni rolleri")
S.append(Q("Tabloda Arda'nın hayatındaki bazı olaylar ve bu olaylarla kazandığı roller verilmiştir.\n\nTablodaki rollerden hangisini Arda kendi isteğiyle kazanmıştır?",
           ["Ağabey", "İzci", "Öğrenci", "Kuzen"], "B", "orta", "Tip4d", "tablolu + sınıflama", "tablo", f"gorseller/{T}_11.svg", "b",
           "Bazı roller kişinin isteğine bağlıdır, bazıları onun dışında gelişen olaylarla kazanılır.", "İzci grubuna katılmak Arda'nın kendi seçimidir. Ağabeylik ve kuzenlik aileye yeni üye gelmesiyle, öğrencilik ise zorunlu eğitimle kazanılmıştır. Cevap B.",
           {"A": "Kardeşinin doğmasıyla kazanılmıştır.", "C": "Okula başlamak zorunludur.", "D": "Kuzeninin doğmasıyla kazanılmıştır."}, cizim=cz("tablo", "Arda'nın yeni rolleri", "kod (svg)")))

S.append(Q("Fatma Hanım otuz yıl hemşire olarak çalıştıktan sonra emekli oldu. Emekli olduktan sonra Kızılay'a gönüllü olarak katıldı ve afet bölgelerinde ilk yardım eğitimleri vermeye başladı. Fatma Hanım, \"Hastanedeki görevim bitti ama insanlara yardım etmeyi bırakmadım.\" demektedir.\n\nMetne göre Fatma Hanım ile ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Emekli olunca hiçbir gruba dâhil olmamıştır.", "Hemşirelik rolünü hastanede sürdürmektedir.", "Kızılay'a doğuştan dâhil olan bir üye olarak çalışmıştır.", "Bir grubundan ayrılmış, yeni bir gruba katılmıştır."], "D", "orta", "Tip3e", "uzun metin + bağlam", "metin", None, "d",
           "Bir grupta rol sona erdiğinde kişi yeni gruplara katılabilir.", "Fatma Hanım emeklilikle hastanedeki gruptan ayrılmış, Kızılay'a gönüllü olarak katılmıştır. Cevap D.",
           {"A": "Kızılay'a katılmıştır.", "B": "Hastanedeki görevi bitmiştir.", "C": "Kızılay'a kendi isteğiyle sonradan katılmıştır."}))

G[f"{T}_13"] = sutun_grafik("6/A sınıfında gelecekte çalışılmak istenen alanlar", ["Sağlık", "Eğitim", "Mühendislik", "Spor"], [9, 6, 7, 4], eksen="Öğrenci sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Grafikte 6/A sınıfındaki öğrencilerin gelecekte hangi alanda çalışmak istedikleri gösterilmiştir. Her öğrenci yalnızca bir alan seçmiştir.\n\nGrafiğe göre gelecekte sağlık ya da eğitim alanındaki meslek gruplarına dâhil olmak isteyen kaç öğrenci vardır?",
           ["13", "11", "15", "16"], "C", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "ç",
           "Öğrenciler gelecekte dâhil olmak istedikleri meslek gruplarını şimdiden düşünebilir.", "Sağlık 9, eğitim 6 öğrencidir: 9 + 6 = 15. Cevap C.",
           {"A": "Eğitim ve mühendislik toplanmıştır (6 + 7).", "B": "Hiçbir iki alanın toplamı 11 değildir; sütunlar yanlış okunmuştur.", "D": "Sağlık ve mühendislik toplanmıştır (9 + 7)."}, cizim=cz("sütun grafiği", "9-6-7-4", "kod (svg)")))

S.append(Q("Bir öğrenci, \"Rollerimizin çoğu zamanla değişir ama bazı rollerimiz hayatımız boyunca sürer.\" demiştir.\n\nAşağıdakilerden hangisi bu düşünceyi destekleyen bir örnektir?",
           ["Ali'nin ilkokuldan sonra ortaokula geçmesi", "Defne'nin takım kaptanlığını başka bir arkadaşına bırakması", "Kerem'in taşınınca yeni bir mahallenin sakini olması", "Elif'in altmış yaşındayken de annesinin kızı olması"], "D", "zor", "Tip3k", "bağlam + destekleyen örnek", "metin", None, "d",
           "Evlatlık gibi aile rolleri hayat boyu sürer.", "Bir kişi hangi yaşta olursa olsun anne ve babasının evladıdır; bu rol hayat boyu sürer. Diğer seçeneklerde roller değişmiştir. Cevap D.",
           {"A": "Okul grubu değişmiştir.", "B": "Kaptanlık rolü sona ermiştir.", "C": "Mahalle grubu değişmiştir."}))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
