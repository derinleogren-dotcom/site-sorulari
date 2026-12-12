from s5_1_3_ortak import *
G = {}; S = []; T = "T02"

# 1 · K · C · Tip3j (görselli neden)
G[f"{T}_01"] = vg("SB.5.1.3_V03", bant={0: "Veli", 1: "Nine"})
S.append(Q("Görselde, bir okulda düzenlenen kermes verilmiştir. Satış masasında iki öğrenci görevlidir. Masada bir de bağış kutusu bulunmaktadır.\n\nOkullarda bu tür kermeslerin düzenlenmesinin temel amacı aşağıdakilerden hangisidir?",
           ["Öğrencilere yemek yapmayı öğretmek", "Okul bahçesini daha renkli hâle getirmek", "Elde edilen gelirle ihtiyaç sahiplerine destek olmak", "Velilerin okula gelmesini zorunlu kılmak"],
           "C", "kolay", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_01.svg", "e",
           "Kermes, satıştan elde edilen gelirin bir yardım amacına harcandığı dayanışma etkinliğidir.", "Satışlar ve bağış kutusu, toplanan gelirin yardım için kullanılacağını gösterir. Cevap C.",
           {"A": "Kermesin amacı yemek öğretmek değildir.", "B": "Süsleme amaç değildir.", "D": "Katılım gönüllülüğe dayanır."}, cizim=cz("resim", "Okul kermesi (V03)")))

# 2 · O · A · Tip3b (görselden çıkarım, önce/sonra)
G[f"{T}_02"] = vg("SB.5.1.3_V04", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Fatma Nine, marketten aldığı iki ağır sepeti evine taşımakta zorlanmaktadır. Okuldan dönen Ali ile Zeynep bu durumu fark etmiştir. Görselde, öğrencilerin Fatma Nine'yi fark etmeden önceki ve sonraki durum verilmiştir.\n\nGörseldeki durumdan çıkarılabilecek en uygun yargı aşağıdakilerden hangisidir?",
           ["Yardımlaşma, insanların gündelik hayattaki işlerini kolaylaştırır.", "Yaşlı insanlar alışverişe yalnızca çocuklarla gitmelidir.",
            "Market alışverişleri her zaman iki sepetle yapılmalıdır.", "Öğrenciler okuldan sonra doğrudan evlerine gitmemelidir."], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "b",
           "Küçük yardımlar bile insanların günlük hayatını kolaylaştırır ve toplumsal bağları güçlendirir.", "İlk resimde nine iki sepetle yalnızdır; ikinci resimde sepetleri Ali ve Zeynep taşır. Yardım, ninenin işini kolaylaştırmıştır. Cevap A.",
           {"B": "Görselden böyle bir kural çıkmaz.", "C": "Sepet sayısı bir kural değildir.", "D": "Görselden böyle bir yargıya ulaşılamaz."}, cizim=cz("önce/sonra", "Nine yalnız / Ali ve Zeynep sepetleri taşıyor (V04)")))

# 3 · K · D · Tip2c (eşleştirme, şema)
G[f"{T}_03"] = vg("SB.5.1.3_V07", bant={0: "1", 1: "2", 2: "3", 3: "4"}, bant_kalin=True)
S.append(Q("Görseldeki şemada, bağış kutusu çevresinde numaralandırılmış dört yardım biçimi resimlerle gösterilmiştir. Aşağıda bazı dayanışma faaliyetleri harflerle verilmiştir.\n\na) Ramazanda mahallede kurulan ortak iftar sofrası\nb) Afet bölgesine gönderilen deprem çantaları\nc) Köy okullarına kitap gönderme kampanyası\nd) İhtiyaç sahibi ailelere gıda kolisi hazırlama\n\nNumaralı resimler ile faaliyetler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-c, 2-d, 3-a, 4-b", "1-d, 2-a, 3-c, 4-b", "1-d, 2-c, 3-b, 4-a", "1-d, 2-c, 3-a, 4-b"], "D", "kolay", "Tip2c", "görselli + eşleştirme", "şema", f"gorseller/{T}_03.svg", "a",
           "Dayanışma; gıda, kitap, ortak sofra ve afet yardımı gibi farklı biçimlerde yapılabilir.", "1 gıda kolisi (d), 2 kitaplar (c), 3 iftar sofrası (a), 4 deprem çantası (b). Cevap D.",
           {"A": "1 ve 2 yer değiştirmiştir.", "B": "2 ve 3 yer değiştirmiştir.", "C": "3 ve 4 yer değiştirmiştir."}, cizim=cz("kavram şeması", "Bağış kutusu ve dört yardım biçimi (V07)")))

# 4 · O · B · Tip5d (resimli grafik)
G[f"{T}_04"] = vg("SB.5.1.3_V10", bant={0: "= 10 TL"}, bant_kalin=True)
S.append(Q("Ali, Zeynep, Emre ve Can bir ay boyunca harçlıklarının bir kısmını sınıfın kumbarasına atmıştır. Resimli grafikte satırlar yukarıdan aşağıya Ali, Zeynep, Emre ve Can'a aittir. Kumbarada biriken parayla köy okuluna tanesi 30 TL olan hikâye kitapları alınacaktır.\n\nBuna göre kumbaradaki parayla en çok kaç kitap alınabilir?",
           ["5", "6", "9", "18"], "B", "orta", "Tip5d", "grafikli + bağlam", "grafik", f"gorseller/{T}_04.svg", "e",
           "Küçük katkılar bir araya geldiğinde büyük bir dayanışmaya dönüşür.", "Simgeler: 4 + 6 + 3 + 5 = 18. 18 × 10 = 180 TL. 180 ÷ 30 = 6 kitap. Cevap B.",
           {"A": "Toplam simge eksik sayılmıştır.", "C": "Para 20 TL'lik kitaba bölünmüş gibi hesaplanmıştır.", "D": "Simge sayısı kitap sayısı sanılmıştır."}, cizim=cz("resimli grafik", "4, 6, 3, 5 simge (V10)")))

# 5 · O · D · Tip3l (sözel sütunlu)
S.append(Q("Aşağıda bazı yardımlaşma ve dayanışma faaliyetleri verilmiştir.\n\n1. Kızılay'ın bayram kampanyasına harçlığından bağış yapmak\n2. Hasta komşusuna çorba götürmek\n3. AFAD'ın afet bölgesi için başlattığı yardım kampanyasına battaniye göndermek\n4. Derse gelemeyen arkadaşına ders notlarını vermek\n\nBu faaliyetlerin \"bir kurum aracılığıyla yapılan\" ve \"kişiler arasında doğrudan yapılan\" olarak gruplandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1, 2", "3, 4"], ["2, 3", "1, 4"], ["1, 4", "2, 3"], ["1, 3", "2, 4"]], "D", "orta", "Tip3l", "sözel sütunlu", "metin", None, "a",
           "Yardımlaşma, kişiler arasında doğrudan ya da Kızılay ve AFAD gibi kurumlar aracılığıyla yapılabilir.", "Kızılay (1) ve AFAD (3) kurumdur. Komşuya çorba (2) ve arkadaşa not (4) doğrudan yardımdır. Cevap D.",
           {"A": "2 doğrudan, 3 kurum aracılığıyladır.", "B": "2 doğrudan, 1 kurum aracılığıyladır.", "C": "4 doğrudan, 3 kurum aracılığıyladır."}, sutun=["Kurum aracılığıyla", "Kişiler arasında doğrudan"]))

# 6 · K · A · Tip4c (görsel yargı)
G[f"{T}_06"] = vg("SB.5.1.3_V12", bant={0: "Kütüphaneci", 1: "Ece", 2: "Kerem", 3: "Zeynep"})
S.append(Q("Görselde, öğrencilerin evlerinden getirdiği kitapları okul kütüphanesine bağışladığı gün verilmiştir.\n\nGörsele göre aşağıdaki yorumlardan hangisi yapılabilir?",
           ["Öğrenciler kitaplarını paylaşarak daha çok kişinin okumasına katkı sağlamaktadır.", "Kütüphanenin raflarında hiç kitap bulunmamaktadır.",
            "Öğrenciler getirdikleri kitapları kütüphanede satmaktadır.", "Kütüphaneye yalnızca öğretmenler girebilmektedir."], "A", "kolay", "Tip4c", "görselli + yorum", "resim", f"gorseller/{T}_06.svg", "e",
           "Kitap bağışı, bilgiyi paylaşmaya dayanan bir dayanışma biçimidir.", "Yerde bağış kitapları ve koli vardır; öğrenciler kitaplarını kütüphaneye vermektedir. Cevap A.",
           {"B": "Raflar kitaplarla doludur.", "C": "Satış yapılmamaktadır; bağış söz konusudur.", "D": "Kütüphanede öğrenciler de vardır."}, cizim=cz("resim", "Kütüphaneye kitap bağışı (V12)")))

# 7 · Z · C · Tip3g (bilgi öncüllü)
S.append(Q("Osmanlı Devleti döneminde bazı cami avlularında sadaka taşları bulunurdu. Yardım etmek isteyenler taşın üstündeki çukura para bırakır, ihtiyacı olan kişi de yalnızca ihtiyacı kadarını alırdı. Böylece yardım eden ile yardım alan birbirini görmezdi.\n\nBu bilgiye göre,\nI. Bu gelenekte yardım alan kişinin onuru korunmuştur.\nII. Sadaka taşları, insanların ihtiyaçtan fazla para biriktirmesi için kullanılmıştır.\nIII. Yardımlaşma, geçmişten bu yana toplumsal birliği koruyan bir değerdir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "zor", "Tip3g", "öncüllü + bilgi metni", "metin", None, "a",
           "Geleneksel dayanışma uygulamaları, yardım alanın onurunu koruyarak toplumsal birliği güçlendirmiştir.", "Taraflar birbirini görmediği için onur korunur (I). Herkes yalnızca ihtiyacı kadarını alır (II yanlış). Gelenek, yardımlaşmanın eskiden beri süren bir değer olduğunu gösterir (III). Cevap C.",
           {"A": "III de metinden çıkar.", "B": "II metinle çelişir.", "D": "II metinle çelişir."}))

# 8 · Z · B · Tip5b (tablo sütunlu)
G[f"{T}_08"] = tablo_svg(["Faaliyet", "1. hafta", "2. hafta", "3. hafta"], [["Fidan dikimi", "15", "14", "13"], ["Kitap bağışı", "8", "11", "14"], ["Huzurevi ziyareti", "10", "12", "9"]],
                         genis=[340, 220, 220, 220], ust="Dayanışma faaliyetlerine katılan öğrenci sayısı")
S.append(Q("Bir okulun öğrenci kulübü üç hafta boyunca üç farklı dayanışma faaliyeti düzenlemiştir. Tabloda her faaliyete katılan öğrenci sayıları verilmiştir.\n\nBuna göre üç haftada toplam katılımın en fazla olduğu faaliyet ile katılımın her hafta arttığı faaliyet aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Kitap bağışı", "Fidan dikimi"], ["Fidan dikimi", "Kitap bağışı"], ["Fidan dikimi", "Huzurevi ziyareti"], ["Huzurevi ziyareti", "Kitap bağışı"]], "B", "zor", "Tip5b", "tablolu + sütunlu", "tablo", f"gorseller/{T}_08.svg", "e",
           "Dayanışma faaliyetlerinin sonuçlarını izlemek, faaliyetleri geliştirmeye yardım eder.", "Toplamlar: fidan 42, kitap 33, ziyaret 31. Her hafta artan yalnızca kitap bağışıdır (8 → 11 → 14). Cevap B.",
           {"A": "Sütunlar yer değiştirmiştir.", "C": "Ziyarette 3. hafta azalma vardır.", "D": "En fazla toplam fidan dikimindedir."}, sutun=["Toplam katılım en fazla", "Her hafta artan"], cizim=cz("tablo", "3 faaliyet × 3 hafta", "kod (svg)")))

# 9 · K · D · Tip3e (doğru yargı, müzakere)
S.append(Q("5/A sınıfı kermes gelirini köy okuluna kitap almak için, 5/B sınıfı ise hayvan barınağına mama almak için kullanmak istemiştir. Okul meclisi toplantısında iki sınıfın temsilcileri görüşlerini gerekçeleriyle anlatmış, birbirlerini dinlemiştir. Sonunda gelirin iki amaç için eşit paylaştırılmasına karar verilmiştir.\n\nBu durumla ilgili aşağıdaki yargılardan hangisi doğrudur?",
           ["İki sınıf da kendi görüşünden hiç vazgeçmemiştir.", "Karar, öğretmenler tarafından tek başına verilmiştir.",
            "Toplantıda bir karara varılamamıştır.", "Farklı görüşler konuşularak ortak bir karara varılmıştır."], "D", "kolay", "Tip3e", "bağlam + yargı", "metin", None, "d",
           "Müzakerede taraflar birbirini dinleyerek ortak bir çözüm bulur.", "Temsilciler görüşlerini anlatmış, dinlemiş ve geliri paylaştırma kararı almıştır. Cevap D.",
           {"A": "İki taraf da ortak çözüm için uzlaşmıştır.", "B": "Kararı meclis vermiştir.", "C": "Karar alınmıştır."}))

# 10 · K · C · Tip3h (kavram / örnek, balon)
G[f"{T}_10"] = balonlar([("Kerem", "Mahallemizdeki fırından ekmek alırken bir ekmeğin parasını fazladan ödüyorum. O ekmek, ihtiyacı olan biri alsın diye fırında bekletiliyor.", dict(giysi=PAL[3], gozluk=True))])
S.append(Q("Görselde Kerem'in yaptığı bir davranış verilmiştir.\n\nKerem'in anlattığı dayanışma uygulaması aşağıdakilerden hangisidir?",
           ["İmece", "Kermes", "Askıda ekmek", "Kumbara"], "C", "kolay", "Tip3h", "görselli + kavram", "belge", f"gorseller/{T}_10.svg", "a",
           "Askıda ekmek, ihtiyaç sahibi için önceden ekmek parası ödenmesine dayanan bir dayanışma geleneğidir.", "Fazladan ödenen ekmeğin ihtiyacı olan için bekletilmesi askıda ekmektir. Cevap C.",
           {"A": "İmece, bir işi birlikte yapmaktır.", "B": "Kermes satış etkinliğidir.", "D": "Kumbara para biriktirme aracıdır."}, cizim=cz("konuşma balonu", "Kerem askıda ekmeği anlatıyor", "kod (svg)")))

# 11 · O · A · Tip4b (görselli sütunlu sınıflama)
G[f"{T}_11"] = vg("SB.5.1.3_V13", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı resimlerde öğrencilerin yaptığı bazı yardım davranışları verilmiştir.\n\nBu davranışların \"insanlara yönelik\" ve \"doğaya ve hayvanlara yönelik\" olarak gruplandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1, 2", "3, 4"], ["1, 3", "2, 4"], ["2, 4", "1, 3"], ["1, 2, 3", "4"]], "A", "orta", "Tip4b", "görselli + sütunlu", "resim", f"gorseller/{T}_11.svg", "b",
           "Yardımlaşma yalnızca insanlara değil, doğaya ve hayvanlara da yönelik olabilir.", "1 markette yaşlı komşuya, 2 sınıfta arkadaşa yardım vardır. 3 yoldaki kediye, 4 fidan dikmeye yöneliktir. Cevap A.",
           {"B": "3 kediye yöneliktir; 2 arkadaşa yöneliktir.", "C": "1 ve 2 insanlara yöneliktir.", "D": "3 hayvana yöneliktir."}, sutun=["İnsanlara yönelik", "Doğaya ve hayvanlara yönelik"], cizim=cz("resim 2×2", "Dört yardım davranışı (V13)")))

# 12 · O · B · Tip5a (öncüllü + grafik)
G[f"{T}_12"] = sutun_grafik("Hayvan barınağı için toplanan mama paketi", ["5/A", "5/B", "5/C", "5/D"], [15, 25, 10, 20], eksen="Paket sayısı", ymax=30, adim=5)
S.append(Q("Bir okulun beşinci sınıfları, mahalledeki hayvan barınağı için mama toplamıştır. Grafikte sınıfların topladığı mama paketi sayıları verilmiştir.\n\nGrafiğe göre,\nI. 5/B'nin topladığı paket sayısı, 5/C'ninkinin iki katından fazladır.\nII. Sınıflar toplam 70 paket mama toplamıştır.\nIII. Okuldaki bütün öğrenciler kampanyaya katılmıştır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_12.svg", "e",
           "Hayvanlara yönelik kampanyalar da toplumsal dayanışmanın bir parçasıdır.", "5/B 25, 5/C 10 paket: 25 > 20 (I). 15 + 25 + 10 + 20 = 70 (II). Katılan öğrenci sayısı hakkında bilgi yoktur (III). Cevap B.",
           {"A": "II de hesapla doğrulanır.", "C": "III'e ulaşılamaz.", "D": "III'e ulaşılamaz."}, cizim=cz("sütun grafiği", "15, 25, 10, 20", "kod (svg)")))

# 13 · Z · C · Tip3c (varsayım)
S.append(Q("Yusuf'un apartmanında oturanlar her ay toplanıp apartmanın ihtiyaçlarını konuşmakta ve yaşlı komşuların işlerine yardım etmektedir. Bir kış gecesi apartmanın kalorifer kazanı bozulduğunda komşular birbirine ısıtıcı ve battaniye vermiştir. Kazan da ertesi gün ortak toplanan parayla onarılmıştır.\n\nBu apartmanda komşular arasında dayanışma olmasaydı aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?",
           ["Komşular kendi başlarının çaresine bakarak kazanı aynı gece daha hızlı onarırdı.", "Yaşlı komşuların günlük işleri kimseden yardım almadan eskisinden daha kolay hâle gelirdi.",
            "Kazan bozulduğunda soğukta kalan aileler destek bulamaz, sorunun çözümü de gecikirdi.", "Apartman toplantılarına katılım artar, komşular birbirini daha sık ziyaret etmeye başlardı."], "C", "zor", "Tip3c", "uzun şıklı + varsayım", "metin", None, "c",
           "Dayanışma, toplulukların ortak sorunları birlikte ve daha kolay çözmesini sağlar.", "Isıtıcı paylaşımı ve ortak para, sorunu hızla çözmüştür. Dayanışma olmasaydı bu destekler olmaz, sorun zor çözülürdü. Cevap C.",
           {"A": "Ortak para olmadan onarım gecikirdi.", "B": "Yardım olmadan yaşlıların işleri zorlaşırdı.", "D": "Dayanışma azalınca katılım da azalır."}, kok_tipi="varsayım"))

# 14 · Z · A · Tip3k (karar, karşılaştırma)
G[f"{T}_14"] = karsilastir(("1. plan", ["Her öğrenci istediği gün ders notlarını götürür.", "Bazı günler kimse gitmez, bazı günler aynı notlar iki kez gider."]),
                           ("2. plan", ["Bir çizelgeyle her gün bir öğrenci notları götürür.", "Hafta sonu sınıf temsilcileri birlikte ziyaret eder."]))
S.append(Q("Bacağını kırdığı için iki hafta okula gelemeyecek olan Mert'e destek olmak isteyen 5/E sınıfı iki plan hazırlamış, sonunda 2. planı uygulamaya karar vermiştir. Planlar görselde verilmiştir.\n\n2. planın 1. plana göre en önemli üstünlüğü aşağıdakilerden hangisidir?",
           ["Görevlerin paylaşılması sayesinde yardımın düzenli ve sürekli olması", "Mert'in ders notlarına hiç ihtiyaç duymaması",
            "Yalnızca bir öğrencinin bütün sorumluluğu üstlenmesi", "Mert'in arkadaşlarıyla hiç görüşmemesi"], "A", "zor", "Tip3k", "görselli + karar", "şema", f"gorseller/{T}_14.svg", "c",
           "Grup çalışmasında görev paylaşımı, dayanışmanın düzenli ve etkili olmasını sağlar.", "2. planda çizelgeyle her gün bir öğrenci görevlidir; yardım aksamaz. Cevap A.",
           {"B": "Notlar her gün götürülür; ihtiyaç vardır.", "C": "Görev herkese paylaştırılmıştır.", "D": "Hafta sonu ziyaret de vardır."}, cizim=cz("karşılaştırma", "İki destek planı", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
