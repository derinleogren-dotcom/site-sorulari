from s6_3_3_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V09", isaret=N(7), bant={0: ""})
S.append(Q("Haritada Orta Asya'dan Anadolu'ya uzanan bir ticaret yolu ve bu yol üzerindeki bazı şehirler numaralarla gösterilmiştir. Yol boyunca çizilen yapılar kervansaraylardır.\n\nAbbasi halifesinin bulunduğu ve 1055'te Tuğrul Bey'in girdiği şehir hangi numarayla gösterilmiştir?",
           ["6", "4", "5", "7"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Bağdat, Abbasi halifeliğinin merkeziydi.", "Bağdat, Dicle kıyısında, Irak'tadır; haritada 6 numarayla gösterilmiştir. Cevap A.",
           {"B": "4 numara İran'daki Nişabur'dur.", "C": "5 numara Rey'dir.", "D": "7 numara Anadolu'daki Konya'dır."}, cizim=cz("harita", "Ticaret yolu (V09)")))

G[f"{T}_02"] = vv("V10", bant={0: "Otağ (çadır)", 1: "Kümbet"})
S.append(Q("Görselin solunda eski Türklerin kullandığı bir çadır, sağında ise İslamiyet'ten sonra Türklerin yaptığı bir mezar yapısı olan kümbet gösterilmiştir. Kümbetlerin çokgen gövdesi ve konik çatısı çadırları andırır.\n\nBu karşılaştırmadan aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Eski Türk çadır geleneği, İslamiyet'ten sonra mezar yapılarında yaşatılmıştır.", "Kümbetler İslamiyet'ten önce yapılmıştır.", "Çadırlar zamanla cami olarak kullanılmıştır.", "Türkler çadır yapmayı İslamiyet'ten sonra öğrenmiştir."], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "ç",
           "İslamiyet'ten sonra Türk mimarisinde eski gelenekler yeni biçimlerle sürmüştür.", "Kümbetin biçiminin çadıra benzemesi, eski geleneğin yeni bir yapıda yaşatıldığını gösterir. Cevap A.",
           {"B": "Kümbetler İslamiyet'ten sonra yapılmıştır.", "C": "Görselde çadırın caminin yerine geçtiği gösterilmez.", "D": "Türkler çadırı İslamiyet'ten önce de kullanıyordu."}, cizim=cz("karşılaştırma", "Otağ ve kümbet (V10)")))

G[f"{T}_03"] = v12_adlar()
S.append(Q("Görselde Ali ve Elif bir Karahanlı sikkesini büyüteçle incelemektedir. Sikkenin üzerinde Arap harfleriyle hükümdarın adı, unvanı ve dinî bir ifade yazılıdır.\n\nBu sikkeden aşağıdakilerden hangisine ulaşılabilir?",
           ["Karahanlılarda Arap alfabesinin kullanıldığına", "Karahanlıların göçebe yaşadığına", "Karahanlıların kâğıt para kullandığına", "Karahanlıların yalnızca Kök Türk alfabesini kullandığına"], "A", "orta", "Tip3e", "görselli + kaynak", "resim", f"gorseller/{T}_03.svg", "a",
           "Sikkeler, üzerindeki yazı ve simgelerle dönemin özelliklerini gösteren kaynaklardır.", "Sikkenin üzerindeki yazıların Arap harfleriyle yazılması, Karahanlılarda Arap alfabesinin kullanıldığını gösterir. Cevap A.",
           {"B": "Sikke yaşam biçimi hakkında bilgi vermez.", "C": "İncelenen sikke metal paradır.", "D": "Sikkenin üzerindeki yazılar Arap harfleriyledir."}, cizim=cz("sahne", "Sikke inceleme (V12)")))

G[f"{T}_04"] = v07(["Türkler İslamiyet'i kabul edince Türkçeyi bıraktılar.", "Hayır, Kutadgu Bilig bu dönemde Türkçe yazıldı.", "Ama Türkçeye Arapça ve Farsça kelimeler de girdi."])
S.append(Q("Görselde Zeynep, Emre ve Defne, İslamiyet'in kabulünden sonra Türkçede görülen değişimi tartışmaktadır.\n\nHangi öğrencilerin söyledikleri doğrudur?",
           ["Emre ve Defne", "Zeynep ve Emre", "Yalnız Zeynep", "Zeynep ve Defne"], "A", "orta", "Tip4c", "görselli + yargı", "konuşma", f"gorseller/{T}_04.svg", "a",
           "Türkler İslamiyet'ten sonra da Türkçeyi kullanmış, ancak Türkçeye yeni kelimeler girmiştir.", "Türkçe bırakılmamış, Kutadgu Bilig gibi Türkçe eserler yazılmıştır (Emre doğru). Türkçeye Arapça ve Farsça kelimeler girmiştir (Defne doğru). Cevap A.",
           {"B": "Zeynep'in söylediği yanlıştır; Türkçe bırakılmamıştır.", "C": "Zeynep'in söylediği yanlıştır.", "D": "Zeynep yanılmaktadır."}, cizim=cz("sahne", "Sınıf tartışması (V07)")))

G[f"{T}_05"] = tablo_svg(["No", "Değişim alanı", "Örnek"], [["1", "Mimari", "Kümbet"], ["2", "Eğitim", "Medrese"], ["3", "Yazı", "Arap alfabesi"], ["4", "Hukuk", "Kurgan"]], genis=[80, 320, 420], ust="Burak'ın tablosu")
S.append(Q("Burak, İslamiyet'in kabulüyle Türklerde görülen değişimleri alanlarıyla eşleştirmiştir.\n\nBurak hangi satırdaki eşleştirmeyi düzeltmelidir?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Kurgan, eski Türklerin mezar geleneğidir; hukukla ilgili değildir.", "Kurgan İslamiyet'ten önceki bir mezar türüdür ve hukukla ilgisi yoktur. Hukuk alanında kadılık gibi bir örnek yazılmalıdır. Cevap A.",
           {"B": "Kümbet İslamiyet'ten sonra yapılan mezar yapısıdır; mimari alanındadır.", "C": "Medrese bir eğitim kurumudur.", "D": "Türkler İslamiyet'ten sonra Arap alfabesini kullanmıştır."}, cizim=cz("tablo", "Değişim alanları", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Ticaret", "Doğu ile Batı arasındaki ticaret yolları Selçuklu toprakları üzerinden geçiyordu.", {}), ("Şehirler", "Nişabur, Merv, Rey, İsfahan gibi şehirler büyüyordu.", {}), ("Tüccarlar", "Uzak yolculuk yapan tüccarlar güvenli konaklama yerlerine ihtiyaç duyuyordu.", {})], sutun=1, baslik="Selçuklu döneminin koşulları")
S.append(Q("Kartlarda Selçuklular döneminin bazı koşulları verilmiştir.\n\nBu koşullar altında Selçukluların ticaret yolları üzerine çok sayıda kervansaray yaptırmasının temel nedeni aşağıdakilerden hangisidir?",
           ["Ticaret yollarını güvenli hâle getirip ticareti geliştirmek", "Göçebe hayatı yaygınlaştırmak", "Kurultay geleneğini sürdürmek", "Kök Türk yazıtlarını korumak"], "A", "orta", "Tip3j", "görselli + neden", "kart", f"gorseller/{T}_06.svg", "b",
           "Dönemin koşulları, yapılan yapıların türünü ve amacını etkiler.", "Ticaret yolları Selçuklu topraklarından geçiyordu ve tüccarlar güvenli konaklamaya ihtiyaç duyuyordu. Kervansaraylar ticareti geliştirmek için yaptırılmıştır. Cevap A.",
           {"B": "Kervansaraylar yerleşik ticaret düzenine hizmet eder.", "C": "Kervansaraylar meclis yeri değildir.", "D": "Kartlarda yazıtlarla ilgili bilgi yoktur."}, cizim=cz("bilgi kartları", "Dönemin koşulları", "kod (svg)")))

S.append(Q("Talas Savaşı ile ilgili şu ifadeler verilmiştir:\n\nI. 751'de Abbasiler ile Çin arasında yapılmıştır.\nII. Savaşta Karluklar Abbasileri desteklemiştir.\nIII. Büyük Selçuklu Devleti bu savaşla kurulmuştur.\n\nBu ifadelerden hangileri doğrudur?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "A", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Talas Savaşı, Türk-Arap ilişkilerinde bir dönüm noktasıdır.", "Talas Savaşı 751'de Abbasiler ile Çin arasında yapılmış (I) ve Karluklar Abbasileri desteklemiştir (II). Büyük Selçuklu Devleti 1040'ta Dandanakan Savaşı'ndan sonra güçlenmiştir (III yanlış). Cevap A.",
           {"B": "III yanlıştır.", "C": "III yanlış, I doğrudur.", "D": "III yanlıştır."}))

S.append(Q("Ahmet Yesevi, XII. yüzyılda Türkistan'da yaşamış bir Türk düşünürüdür.\n\nAhmet Yesevi ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Divanü Lügati't-Türk'ü yazmıştır.", "Öğütlerini Türkçe şiirlerle anlatmıştır.", "İslamiyet'in Türkler arasında yayılmasına katkı sağlamıştır.", "Şiirleri Divan-ı Hikmet'te toplanmıştır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Ahmet Yesevi, Türkçe hikmetleriyle İslamiyet'in Türkler arasında yayılmasına katkı sağlamıştır.", "Divanü Lügati't-Türk'ü Kaşgarlı Mahmut yazmıştır; Ahmet Yesevi için bu söylenemez. Cevap A.",
           {"B": "Ahmet Yesevi öğütlerini Türkçe şiirlerle anlatmıştır.", "C": "Hikmetleri İslamiyet'in halk arasında yayılmasına katkı sağlamıştır.", "D": "Şiirleri Divan-ı Hikmet'te toplanmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Karahanlılar döneminde yaşayan Türklerin günlük hayatını, kullandıkları kelimeleri ve geleneklerini öğrenmek istiyorum. Hangi kaynağa bakmalıyım?", dict(kiz=True, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Ece'nin araştırmak istediği konu verilmiştir.\n\nEce için en uygun kaynak ve gerekçesi aşağıdakilerden hangisidir?",
           ["Divanü Lügati't-Türk; çünkü Türk boylarının kelimelerini, geleneklerini ve yaşamını örneklerle anlatır.", "Orhun Yazıtları; çünkü Karahanlı dönemindeki günlük yaşamı ayrıntılı anlatır.", "Atabetü'l-Hakayık; çünkü Türkçe kelimelerin anlamlarını açıklayan bir sözlüktür.", "Divan-ı Hikmet; çünkü Karahanlı devlet yönetimini anlatan bir eserdir."], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Divanü Lügati't-Türk, XI. yüzyıl Türklerinin dilini ve kültürünü öğrenmek için temel bir kaynaktır.", "Divanü Lügati't-Türk, Türkçe kelimeleri örnek cümleler, atasözleri ve şiirlerle açıklar; Türklerin yaşamı ve gelenekleri hakkında bilgi verir. Cevap A.",
           {"B": "Orhun Yazıtları Kök Türk dönemine aittir.", "C": "Atabetü'l-Hakayık bir ahlak kitabıdır; sözlük değildir.", "D": "Divan-ı Hikmet öğüt veren şiirlerden oluşur."}, cizim=cz("konuşma balonu", "Ece'nin araştırması", "kod (svg)")))

S.append(Q("Türkler İslamiyet'i kabul ettikten sonra medreselerde eğitim Arapça yapılmış, bilim eserleri çoğunlukla Arapça yazılmıştır. Buna rağmen Kutadgu Bilig, Atabetü'l-Hakayık ve Divan-ı Hikmet gibi eserler Türkçe yazılmıştır.\n\nBu Türkçe eserler yazılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Türkçenin yazı ve edebiyat dili olarak gelişmesi gecikirdi.", "Türkçe hiç konuşulmazdı.", "Arap alfabesi hiç kullanılmazdı.", "Medreseler kapanırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "ç",
           "Türkçe eserler Türkçenin yazı dili olarak gelişmesine katkı sağlamıştır.", "Bu eserler Türkçenin yazı ve edebiyat dili olarak gelişmesini sağlamıştır; yazılmasalardı bu gelişme gecikirdi. Cevap A.",
           {"B": "Türkçe günlük hayatta konuşulmaya devam ederdi.", "C": "Arap alfabesi bu eserlerden bağımsız olarak kullanılıyordu.", "D": "Medreseler Türkçe eserlere bağlı değildi."}))

S.append(Q("Selçuklular döneminde varlıklı kişiler vakıflar kurarak kervansaray, medrese ve darüşşifa gibi yapıların giderlerini karşılamıştır. Bu yapılarda hizmetler çoğunlukla ücretsiz verilirdi.\n\nBu uygulamanın günümüzle karşılaştırılmasıyla ilgili en uygun ifade aşağıdakilerden hangisidir?",
           ["Günümüzde de vakıf ve derneklerin okul, yurt ve sağlık hizmetleri sunması, toplum yararına hizmet anlayışının sürdüğünü gösterir.", "Günümüzde eğitim ve sağlık hizmetlerinin hiçbiri ücretsiz değildir; bu nedenle Selçuklu dönemindeki anlayışla hiçbir benzerlik yoktur.", "Selçuklu dönemindeki vakıflar yalnızca devlet tarafından kurulduğu için bugünkü bakanlıkların tamamen aynısıdır ve halkın bu hizmetlere hiçbir katkısı olmamıştır.", "Vakıf geleneği Selçuklulardan hemen sonra sona ermiş, bu nedenle günümüzde toplum yararına hizmet veren böyle bir kurum hiç bulunmamaktadır."], "A", "zor", "Tip3f", "uzun şıklı + karşılaştırma", "metin", None, "c",
           "Geçmişteki uygulamalar günümüzdekilerle karşılaştırılarak benzerlik ve farklar bulunur.", "Bugün de vakıf ve dernekler okul, yurt ve sağlık hizmeti sunmaktadır. Bu, toplum yararına hizmet anlayışının sürdüğünü gösterir. Cevap A.",
           {"B": "Günümüzde devlet okulları ve pek çok sağlık hizmeti ücretsizdir; vakıflar da hizmet vermektedir.", "C": "Metinde vakıfları varlıklı kişilerin kurduğu belirtilmiştir.", "D": "Vakıflar günümüzde de vardır."}))

S.append(Q("İslamiyet'in kabulünden sonra Türklerin kullanmaya başladığı, Ay'ın hareketlerine göre düzenlenen takvim aşağıdakilerden hangisidir?",
           ["Hicri takvim", "12 Hayvanlı Türk Takvimi", "Celali Takvimi", "Miladi takvim"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Hicri takvim Ay yılına göre düzenlenmiştir.", "Ay'ın hareketlerine göre düzenlenen takvim Hicri takvimdir. Cevap A.",
           {"B": "12 Hayvanlı Türk Takvimi İslamiyet'ten önce de kullanılıyordu.", "C": "Celali Takvimi Selçuklu döneminde hazırlanmıştır ama Güneş yılına göre düzenlenmiştir.", "D": "Miladi takvim Güneş yılına göredir."}))

G[f"{T}_13"] = sutun_grafik("XII. yüzyılda bir Selçuklu şehrindeki yapılar (temsilî)", ["Cami", "Medrese", "Kervansaray", "Darüşşifa", "Hamam"], [8, 5, 3, 2, 6], eksen="Yapı sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Grafikte XII. yüzyılda bir Selçuklu şehrinde bulunan bazı yapıların sayıları verilmiştir.\n\nEğitim ve sağlık hizmeti veren yapıların toplam sayısı kaçtır?",
           ["7", "5", "8", "10"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "ç",
           "Yapıların işlevleri bilinerek grafikten veri okunur.", "Eğitim veren medrese 5, sağlık hizmeti veren darüşşifa 2'dir. 5 + 2 = 7. Cevap A.",
           {"B": "Yalnızca medreselerin sayısıdır.", "C": "Medrese ve kervansarayın toplamıdır.", "D": "Medrese, kervansaray ve darüşşifanın toplamıdır; kervansaray eğitim ya da sağlık hizmeti vermez."}, cizim=cz("sütun grafik", "Şehirdeki yapılar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Sikkeyi bulma"), ("2", "Üzerindeki yazıları okuma"), ("3", "?"), ("4", "Sonuç çıkarma")], yon='yatay')
S.append(Q("Görseldeki akışta tarihî bir sikkenin kaynak olarak incelenme adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Bilgileri başka kaynaklarla karşılaştırma", "Sikkeyi müzeye bağışlama", "Sikkeyi yeniden bastırma", "Sikkenin bulunduğu yeri arama"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Kaynaklardan elde edilen bilgiler başka kaynaklarla karşılaştırılarak doğrulanır.", "Sikkeden okunan bilgiler, sonuç çıkarmadan önce başka kaynaklarla karşılaştırılmalıdır. Cevap A.",
           {"B": "Bağış, inceleme sürecinin bir adımı değildir.", "C": "Sikkeyi yeniden bastırmak kaynak incelemesi değildir.", "D": "Sikke 1. adımda bulunmuştur."}, cizim=cz("akış", "Kaynak inceleme", "kod (svg)")))

anahtar_s(S, 3303, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
