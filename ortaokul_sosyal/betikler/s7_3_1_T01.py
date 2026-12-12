from s7_3_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = v01()
S.append(Q("Haritada Osmanlı Devleti'nin topraklarının genişleme aşamaları renklerle temsilî olarak gösterilmiştir. Turuncu alan Anadolu ve Trakya'yı, sarı alan Balkanları, yeşil alanlar Macaristan ile Mısır, Suriye ve Irak çevresini göstermektedir.\n\nHaritaya dayanarak aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Osmanlı toprakları Anadolu'dan başlayarak hem Avrupa'ya hem de Asya ve Afrika'ya doğru genişlemiştir.", "Osmanlı Devleti ilk olarak Mısır'da kurulmuş, sonra Anadolu'ya yayılmıştır.", "Osmanlı Devleti yalnızca doğuya doğru genişlemiştir.", "Osmanlı Devleti Balkanlarda hiç toprak kazanmamıştır."], "A", "orta", "Tip2c", "harita + çıkarım", "harita", f"gorseller/{T}_01.svg", "d",
           "Harita, bir devletin genişleme yönlerini gösterebilir.", "1. dönem Anadolu, 2. dönem Balkanlar, 3. dönem Macaristan ile Arap toprakları ve Mısır'dır. Osmanlı toprakları Anadolu'dan Avrupa, Asya ve Afrika'ya doğru genişlemiştir. Cevap A.",
           {"B": "1. dönem Anadolu'dur; Mısır 3. dönemde yer alır.", "C": "Osmanlı batıya, Balkanlara ve Macaristan'a doğru da genişlemiştir.", "D": "2. dönem Balkanlardır."}, cizim=cz("harita", "Genişleme (V01)")))

G[f"{T}_02"] = v02()
S.append(Q("İstanbul'un fethi sırasında (1453) Osmanlı gemileri, kütükler ve kızaklar üzerinde karadan yürütülerek Haliç'e indirilmiştir. Görselde bu olay temsilî olarak gösterilmiştir.\n\nBu olay Osmanlı Devleti'nin hangi özelliğini en iyi gösterir?",
           ["Fethi gerçekleştirmek için yaratıcı ve yeni askerî yöntemler kullanması", "Savaşlarda yalnızca kara ordusuna güvenmesi", "Deniz yollarını hiç kullanmaması", "Fetih için hiçbir hazırlık yapmaması"], "A", "orta", "Tip2b", "görselli + açıklama", "resim", f"gorseller/{T}_02.svg", "d",
           "Osmanlı fetihlerinde planlama ve yaratıcı askerî yöntemler önemli rol oynamıştır.", "Gemilerin karadan yürütülmesi, önü kapalı Haliç'e girmek için bulunmuş yaratıcı bir yöntemdir. Cevap A.",
           {"B": "Olayda gemiler, yani deniz gücü de kullanılmıştır.", "C": "Gemiler sonunda Haliç'e, yani denize indirilmiştir.", "D": "Gemileri karadan yürütmek büyük bir hazırlık gerektirir."}, cizim=cz("sahne", "Gemilerin karadan yürütülmesi (V02)")))

G[f"{T}_03"] = v03()
S.append(Q("Haritada Osmanlı Devleti'nin uyguladığı bir politika gösterilmiştir. Oklar Anadolu'dan Rumeli'ye yapılan göçleri, ok uçlarındaki evler yeni kurulan köyleri, 1 numaralı nokta Edirne'yi, 2 numaralı nokta Bursa'yı göstermektedir.\n\nBu haritadan aşağıdaki bilgilerden hangisi toplanabilir?",
           ["Anadolu'dan Rumeli'ye insanlar götürülerek yeni köyler kurulmuştur.", "Rumeli'ye yerleştirilenlerin sayısı yüz bindir.", "Göçler yalnızca deniz yoluyla yapılmıştır.", "Yeni köylerde yaşayanların hepsi çiftçidir."], "A", "kolay", "Tip2d", "harita + bilgi toplama", "harita", f"gorseller/{T}_03.svg", "c",
           "Kaynaktan bilgi toplanırken yalnızca kaynakta gösterilen bilgiler alınır.", "Oklar Anadolu'dan Rumeli'ye uzanmakta, ok uçlarında köy evleri bulunmaktadır. Bu, insanların Rumeli'ye yerleştirildiğini gösterir. Cevap A.",
           {"B": "Haritada sayı bilgisi yoktur.", "C": "Haritada göç yolunun deniz mi kara mı olduğu belirtilmemiştir.", "D": "Haritada köylerde yaşayanların mesleği gösterilmemiştir."}, cizim=cz("harita", "İskân (V03)")))

G[f"{T}_04"] = v05()
S.append(Q("Haritada Akdeniz'deki bazı önemli noktalar numaralarla gösterilmiştir. 1 numaralı nokta Preveze'dir. 1538'de Osmanlı donanması burada Haçlı donanmasını yenmiştir.\n\nBu bilgiye dayanarak yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Preveze zaferiyle Osmanlı'nın Akdeniz'deki deniz gücü artmıştır.", "Osmanlı Devleti Preveze'den sonra donanmasını tamamen dağıtmıştır.", "Preveze zaferi Osmanlı'nın karadaki savaşlarını kaybetmesine yol açmıştır.", "Osmanlı Devleti Akdeniz'e hiç ilgi göstermemiştir."], "A", "orta", "Tip2a", "harita + çıkarım", "harita", f"gorseller/{T}_04.svg", "d",
           "Deniz zaferleri bir devletin deniz ticareti ve güvenliği üzerindeki etkisini artırır.", "Haçlı donanmasının yenilmesi, Osmanlı'nın Akdeniz'de güçlü bir deniz gücü hâline geldiğini gösterir. Cevap A.",
           {"B": "Zafer kazanan bir devletin donanmasını dağıtması beklenmez; bilgide de böyle bir ifade yoktur.", "C": "Bilgide karadaki savaşlarla ilgili bir ifade yoktur.", "D": "Haritadaki gemiler ve zafer, Osmanlı'nın Akdeniz'e ilgisini gösterir."}, cizim=cz("harita", "Akdeniz (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Olay", "Yıl"], [["1", "İstanbul'un fethi", "1453"], ["2", "Mohaç Meydan Muharebesi", "1526"], ["3", "Preveze Deniz Savaşı", "1538"], ["4", "Mısır seferi", "1453"]], genis=[50, 460, 160], ust="Ece'nin topladığı bilgiler")
S.append(Q("Ece, Osmanlı Devleti'nin genişleme dönemine ait bazı olayları ve yıllarını tabloya yazmıştır. Ece, bilgilerin doğruluğunu kontrol ettiğinde bir satırda yanlış bilgi olduğunu fark etmiştir.\n\nTablodaki hangi numaralı satırda yanlış bilgi vardır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + doğruluk değerlendirme", "tablo", f"gorseller/{T}_05.svg", "ç",
           "Toplanan bilgilerin doğruluğu güvenilir kaynaklarla karşılaştırılarak değerlendirilir.", "Mısır seferi 1516-1517 yıllarında yapılmıştır; 1453 İstanbul'un fethinin yılıdır. 4. satır yanlıştır. Cevap A.",
           {"B": "İstanbul 1453'te fethedilmiştir.", "C": "Mohaç Meydan Muharebesi 1526'da yapılmıştır.", "D": "Preveze Deniz Savaşı 1538'de yapılmıştır."}, cizim=cz("tablo", "Ece'nin bilgileri", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kaynak", "Bir sancaktaki tımarların ve sipahilerin kaydedildiği eski bir defter", {}), ("2. kaynak", "Günümüzde çekilmiş bir cami minaresi fotoğrafı", {}), ("3. kaynak", "Bir müzedeki gemi maketinin çizimi", {})], sutun=1, baslik="Kaynak kartları")
S.append(Q("Bir öğrenci, Osmanlı Devleti'nde tımar sisteminin nasıl işlediğini merak etmektedir. Kartlarda ulaşabileceği bazı kaynaklar verilmiştir.\n\nÖğrencinin merak ettiği konuyla ilgili bilgi toplamak için en uygun kaynak hangisidir?",
           ["1. kaynak", "2. kaynak", "3. kaynak", "2. ve 3. kaynak"], "A", "kolay", "Tip3k", "görselli + kaynak seçme", "kart", f"gorseller/{T}_06.svg", "c",
           "Bilgi toplarken konuyla doğrudan ilgili kaynak seçilir.", "Tımar sistemi sipahilere verilen topraklarla ilgilidir. Tımarların ve sipahilerin kaydedildiği defter bu konuda doğrudan bilgi verir. Cevap A.",
           {"B": "Minare fotoğrafı mimariyle ilgilidir.", "C": "Gemi maketi deniz gücüyle ilgilidir.", "D": "Bu iki kaynak tımar sistemiyle ilgili değildir."}, cizim=cz("kartlar", "Kaynaklar", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nin uyguladığı politikalarla ilgili şu bilgiler verilmiştir:\n\nI. İskân politikasıyla Anadolu'dan Rumeli'ye Türkmen aileleri yerleştirilmiştir.\nII. İstimalet politikasıyla fethedilen yerlerdeki halkın inanç ve geleneklerine saygı gösterilmiştir.\nIII. Tımar sistemi sayesinde devlet, hazineden maaş ödemeden çok sayıda atlı asker yetiştirmiştir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Osmanlı'nın büyümesinde birbirini tamamlayan politikalar etkili olmuştur.", "Anadolu'dan Rumeli'ye Türkmen aileleri yerleştirilmiştir (I). Fethedilen yerlerde halkın inanç ve geleneklerine saygı gösterilmiştir (II). Tımar sisteminde sipahiler, topraktan toplanan vergiyle geçinip asker yetiştirmiştir (III). Üçü de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "I ve III de doğrudur.", "C": "II de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikalardan biri değildir?",
           ["Fethedilen yerlerdeki halkın dinini zorla değiştirmek", "Anadolu'dan Rumeli'ye Türkmen aileleri yerleştirmek", "Fethedilen yerlerdeki halka hoşgörüyle yaklaşmak", "Önemli ticaret yollarını denetim altına almak"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "ç",
           "Osmanlı fethettiği yerlerde hoşgörü politikası izlemiştir.", "Osmanlı Devleti istimalet politikasıyla halkın inancına saygı göstermiştir. Dini zorla değiştirmek bu politikaya aykırıdır. Cevap A.",
           {"B": "Bu, iskân politikasıdır.", "C": "Bu, istimalet politikasıdır.", "D": "Ticaret yollarını denetlemek ekonomik güç sağlamıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kerem", "Osmanlı Devleti yalnızca savaşlar kazanarak büyüdü; bunun dışında hiçbir politikası yoktu.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Kerem'in düşüncesi verilmiştir. Kerem'in düşüncesi yanlıştır.\n\nKerem'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Osmanlı'nın büyümesinde iskân, istimalet, tımar ve ticaret yollarını denetleme gibi politikalar da etkili olmuştur.", "Osmanlı Devleti hiç savaş yapmamıştır.", "Osmanlı Devleti yalnızca ticaretle uğraşmıştır.", "Osmanlı Devleti'nin toprakları hiç genişlememiştir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Bir devletin güçlenmesinde askerî, ekonomik ve toplumsal politikalar birlikte etkilidir.", "Osmanlı Devleti savaşların yanında iskân, istimalet, tımar ve ticaret politikalarıyla da güçlenmiştir. Cevap A.",
           {"B": "Osmanlı Devleti birçok savaş yapmıştır.", "C": "Osmanlı'nın askerî ve toplumsal politikaları da vardır.", "D": "Osmanlı toprakları üç kıtaya yayılmıştır."}, cizim=cz("konuşma balonu", "Kerem'in düşüncesi", "kod (svg)")))

S.append(Q("Osmanlı Devleti fethettiği yerlerde halkın inancına, diline ve geleneklerine saygı göstermiş; vergileri hafifleterek halkın gönlünü kazanmaya çalışmıştır.\n\nOsmanlı Devleti bu politikayı uygulamasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Fethedilen yerlerde halkın devlete bağlılığı azalır, isyanlar artabilirdi.", "Fethedilen yerlerin halkı devlete daha çok bağlanırdı.", "Fethedilen topraklarda yönetmek daha kolay olurdu.", "Vergiler kendiliğinden azalırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Halkın gönlünün kazanılması, fethedilen toprakların korunmasını kolaylaştırır.", "Halkın inancına ve geleneklerine saygı gösterilmeseydi halk devlete karşı gelebilir, isyanlar çıkabilirdi. Cevap A.",
           {"B": "Saygı gösterilmeyen halkın bağlılığı azalır.", "C": "Hoşnutsuz bir halkı yönetmek zorlaşır.", "D": "Politika uygulanmasaydı vergi hafifletilmezdi."}))

S.append(Q("\"Osmanlılar 1326'da Bursa'yı aldıktan sonra şehirde zamanla bedesten, han ve kervansaraylar inşa etti. Bursa, İpek yolu üzerinde önemli bir ticaret merkezi hâline geldi. İran'dan getirilen ham ipek burada işlenerek satıldı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Osmanlılar ticareti destekleyen yapılar inşa ederek ekonomik güç kazanmıştır.", "Bursa'daki bütün halk yalnızca ipek ticaretiyle geçinmiş, başka hiçbir meslek yapılmamıştır.", "Bursa'ya gelen tüccarların çoğu Avrupa'dan gelmiş olabilir; çünkü şehir Avrupa'ya yakındır.", "Osmanlılar Bursa'yı aldıktan sonra ticaretle hiç ilgilenmemiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Ticaret yollarının denetlenmesi ve ticari yapılar devlete gelir sağlar.", "Metinde Osmanlıların bedesten, han ve kervansaray yaptırdığı, Bursa'nın ticaret merkezi olduğu anlatılmaktadır. Bu, Osmanlıların ticaretten ekonomik güç kazandığını gösterir. Cevap A.",
           {"B": "\"Bütün halk\" ve \"başka hiçbir meslek\" ifadeleri metne dayanmaz.", "C": "Metinde tüccarların nereden geldiğine dair bilgi yoktur; metin İran'dan gelen ipekten söz eder. Bu ihtimal metne dayanmaz.", "D": "Metinde ticaret yapıları inşa edildiği yazmaktadır."}))

S.append(Q("Bir yerin savaşla ya da antlaşmayla ele geçirilip devletin topraklarına katılmasına ne ad verilir?",
           ["Fetih", "İskân", "İstimalet", "Lonca"], "A", "kolay", "Tip4a", "kavram", "metin", None, "c",
           "Fetihler Osmanlı topraklarını genişletmiştir.", "Bir yerin ele geçirilip devlet topraklarına katılması fetihtir. Cevap A.",
           {"B": "İskân, insanların yeni yerlere yerleştirilmesidir.", "C": "İstimalet, halkın gönlünü kazanma politikasıdır.", "D": "Lonca, esnaf ve zanaatkâr örgütüdür."}))

G[f"{T}_13"] = sutun_grafik("Bir müzedeki Osmanlı dönemi eserleri", ["Sikke", "Belge", "Silah", "Çini"], [45, 30, 25, 20], eksen="Eser sayısı", ymax=50, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir müzede sergilenen Osmanlı dönemi eserlerinin sayısı türlerine göre gösterilmiştir.\n\nSikke ve belge sayılarının toplamı, silah ve çini sayılarının toplamından kaç fazladır?",
           ["30", "75", "45", "20"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Kaynaktaki sayısal veriler işlem yapılarak karşılaştırılabilir.", "Sikke + belge = 45 + 30 = 75. Silah + çini = 25 + 20 = 45. 75 − 45 = 30. Cevap A.",
           {"B": "Sikke ve belgenin toplamıdır.", "C": "Silah ve çininin toplamıdır.", "D": "Çini sayısıdır."}, cizim=cz("sütun grafik", "Müze eserleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Merak edilen konu belirlenir"), ("2", "?"), ("3", "Kaynaklardan bilgi toplanır"), ("4", "Bilgilerin doğruluğu kontrol edilir")], yon='yatay')
S.append(Q("Görseldeki akışta, Osmanlı Devleti'nin politikalarını araştıran bir öğrencinin çalışma adımları gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Konuyla ilgili sorular hazırlanır", "Araştırma raporu sınıfa sunulur", "Bilgilerin yanlış olanları ayıklanır", "Araştırmanın sonuçları yazılır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Araştırmada önce konu belirlenir, sonra sorular hazırlanır.", "Merak edilen konu belirlendikten sonra bu konuyla ilgili sorular hazırlanır; ardından bu sorulara cevap aramak için kaynaklardan bilgi toplanır. Cevap A.",
           {"B": "Sunum araştırmanın son aşamasıdır.", "C": "Yanlış bilgiler doğruluk kontrolünde, yani 4. adımda ayıklanır.", "D": "Sonuçlar bilgi toplandıktan sonra yazılır."}, cizim=cz("akış", "Araştırma adımları", "kod (svg)")))

anahtar_s(S, 3741, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
