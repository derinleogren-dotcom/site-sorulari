from s7_3_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v04()
S.append(Q("Görselde Osmanlı Devleti'ndeki tımar sistemini anlatan bir döngü gösterilmiştir. Kale devleti, tarla toprağı, köylü toprağı işleyip vergi veren halkı, asker ise sipahiyi temsil etmektedir.\n\nBu döngüden aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Topraktan elde edilen gelirle asker yetiştirilmiş, böylece devlet, köylü ve sipahi birbirine bağlanmıştır.", "Köylüler topraktan elde ettikleri ürünün hiçbir bölümünü vergi olarak vermemiştir.", "Sipahiler yalnızca tarlada çalışmış, hiç savaşa katılmamıştır.", "Devletin toprakla hiçbir ilgisi bulunmamaktadır."], "A", "orta", "Tip3b", "görselli + çıkarım", "şema", f"gorseller/{T}_01.svg", "d",
           "Tımar sisteminde toprak, üretim ve askerlik birbirine bağlıdır.", "Döngüde devlet toprağı verir, köylü toprağı işleyip vergi öder, sipahi bu gelirle asker olarak devlete hizmet eder. Cevap A.",
           {"B": "Döngüde köylünün vergi verdiği gösterilmektedir.", "C": "Sipahi, asker olarak gösterilmiştir.", "D": "Döngü devletten (kale) başlar ve toprağa uzanır."}, cizim=cz("döngü", "Tımar (V04)")))

G[f"{T}_02"] = v06()
S.append(Q("Haritada İpek yolu ve Baharat yolunun Osmanlı topraklarından geçen bölümleri gösterilmiştir. Yollar üzerindeki simgeler kervansarayları göstermektedir.\n\nBu yolların Osmanlı denetiminde olması Osmanlı Devleti'ne en çok hangi yönden katkı sağlamıştır?",
           ["Ticaretten ve gümrük vergilerinden elde edilen gelirlerin artması", "Osmanlı ordusunun savaşlarda hiç asker kaybetmemesi", "Tarımın tamamen terk edilmesi", "Halkın başka şehirlere göç etmesinin yasaklanması"], "A", "orta", "Tip5c", "harita + yorum", "harita", f"gorseller/{T}_02.svg", "d",
           "Ticaret yollarını denetleyen devlet ekonomik güç kazanır.", "Ticaret yolları üzerinden geçen mallardan vergi alınır, kervansaraylar ticareti kolaylaştırır. Bu, devletin gelirlerini artırır. Cevap A.",
           {"B": "Ticaret yolları askerî kayıplarla ilgili değildir.", "C": "Haritada tarımla ilgili bir bilgi yoktur; ticaret tarımı ortadan kaldırmaz.", "D": "Haritada göçle ilgili bir bilgi yoktur."}, cizim=cz("harita", "Ticaret yolları (V06)")))

G[f"{T}_03"] = v07()
S.append(Q("Görselde Osmanlı döneminden günümüze ulaşmış bir kervansarayın önünde geleneksel ürünler satan esnaf gösterilmiştir. K halı satan, M çini satan esnafı; L ve N ise alışveriş yapan kişileri göstermektedir.\n\nBu görselden yola çıkarak bir araştırma için sorulabilecek en uygun soru aşağıdakilerden hangisidir?",
           ["Osmanlı döneminde kervansaraylar ticaretin gelişmesine nasıl katkı sağlamıştır?", "Günümüzde en çok satılan telefon markası hangisidir?", "Dünyanın en uzun nehri hangisidir?", "Bir futbol takımında kaç oyuncu bulunur?"], "A", "kolay", "Tip3h", "görselli + soru sorma", "resim", f"gorseller/{T}_03.svg", "b",
           "Kaynağa dayanarak sorulan soru, kaynağın konusuyla ilgili olmalıdır.", "Görselde kervansaray ve önünde ticaret yapan esnaf vardır. Kervansarayların ticarete katkısı bu görselden yola çıkılarak araştırılabilir. Cevap A.",
           {"B": "Görselle ve Osmanlı dönemiyle ilgisi yoktur.", "C": "Görselle ilgisi yoktur.", "D": "Görselle ilgisi yoktur."}, cizim=cz("sahne", "Çarşı (V07)")))

G[f"{T}_04"] = v10()
S.append(Q("Görseldeki kavram haritasında ortadaki kale, Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikaları temsil etmektedir. Köy evi iskânı, tarla tımar sistemini, gemi donanmayı, kervansaray ticareti göstermektedir. Bir daire boş bırakılmıştır.\n\nBoş daireye aşağıdakilerden hangisi yazılabilir?",
           ["Fethedilen yerlerde hoşgörüyle halkın gönlünü kazanma (istimalet)", "Tarımın terk edilmesi", "Ticaretin yasaklanması", "Ordunun dağıtılması"], "A", "kolay", "Tip2b", "görselli + tamamlama", "şema", f"gorseller/{T}_04.svg", "c",
           "Osmanlı'nın büyümesinde askerî, ekonomik ve toplumsal politikalar birlikte etkilidir.", "İstimalet politikası da Osmanlı'nın büyümesini sağlayan politikalardandır. Diğer seçenekler devleti zayıflatır. Cevap A.",
           {"B": "Tarım tımar sisteminin temelidir; terk edilmesi devleti zayıflatır.", "C": "Ticaret, devletin gelir kaynaklarındandır.", "D": "Ordunun dağıtılması fetihleri durdurur."}, cizim=cz("kavram haritası", "Politikalar (V10)")))

G[f"{T}_05"] = tablo_svg(["Politika", "Örnek"], [["I. İskân", "a) Fethedilen bir şehirde halkın ibadethanelerine dokunulmaması"], ["II. İstimalet", "b) Anadolu'dan bazı Türkmen ailelerin Rumeli'deki bir köye yerleştirilmesi"], ["III. Tımar", "c) Bir sipahiye bir köyün vergi gelirinin verilmesi"]], genis=[200, 700], ust="Politikalar ve örnekler")
S.append(Q("Tabloda Osmanlı Devleti'nin bazı politikaları ve örnekler karışık olarak verilmiştir.\n\nPolitikalar ile örnekler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "c",
           "Her politika, kendine özgü uygulamalarla tanınır.", "Ailelerin Rumeli'ye yerleştirilmesi iskândır (I-b). İbadethanelere dokunulmaması istimalettir (II-a). Sipahiye vergi geliri verilmesi tımardır (III-c). Cevap A.",
           {"B": "İbadethanelere dokunulmaması iskân değil istimalettir.", "C": "Sipahiye gelir verilmesi iskân değil tımardır.", "D": "Sipahiye gelir verilmesi istimalet değil tımardır."}, cizim=cz("tablo", "Politikalar", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("İskân politikası", ["Anadolu'dan getirilen aileler Rumeli'ye yerleştirildi.", "Fethedilen bölgelerde Türk nüfusu arttı.", "Yeni köyler ve şehirler kuruldu."]), ("İstimalet politikası", ["Halkın inanç ve geleneklerine saygı gösterildi.", "Vergiler hafifletildi.", "Halkın gönlü kazanıldı."]))
S.append(Q("Görselde Osmanlı Devleti'nin iki politikası karşılaştırılmıştır.\n\nBu iki politikanın ortak amacı aşağıdakilerden hangisidir?",
           ["Fethedilen toprakların kalıcı olarak Osmanlı yönetiminde kalmasını sağlamak", "Fethedilen topraklardaki halkı tamamen göç ettirmek", "Ticaret yollarını kapatmak", "Donanmayı güçlendirmek"], "A", "orta", "Tip3g", "görselli + karşılaştırma", "şema", f"gorseller/{T}_06.svg", "d",
           "Farklı politikalar ortak bir amaca hizmet edebilir.", "İskânla fethedilen yerlerde Türk nüfusu artırılmış, istimaletle halkın gönlü kazanılmıştır. İkisi de fethedilen toprakların kalıcı olarak elde tutulmasını amaçlar. Cevap A.",
           {"B": "İstimalet halkın gönlünü kazanmayı amaçlar; halkı göç ettirmez.", "C": "İki politika da ticaretle ilgili değildir.", "D": "İki politika da donanmayla ilgili değildir."}, cizim=cz("karşılaştırma", "İskân ve istimalet", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nin deniz politikasıyla ilgili şu bilgiler verilmiştir:\n\nI. Preveze Deniz Savaşı'nı Osmanlı donanması kazanmıştır.\nII. Osmanlı Devleti Akdeniz'de hiç toprak kazanamamıştır.\nIII. Rodos, Osmanlı Devleti'nin fethettiği ilk yerdir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "A", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Bilgilerin doğruluğu tarihî olaylarla karşılaştırılarak değerlendirilir.", "Preveze'yi 1538'de Osmanlı donanması kazanmıştır (I doğru). Osmanlı Akdeniz'de Rodos, Kıbrıs gibi adaları almıştır (II yanlış). Rodos 1522'de alınmıştır; Osmanlı'nın ilk fethi değildir (III yanlış). Cevap A.",
           {"B": "II yanlıştır.", "C": "III yanlıştır.", "D": "II ve III yanlıştır."}))

S.append(Q("Bir öğrenci \"Osmanlı Devleti tımar sistemiyle nasıl güçlendi?\" konusunu araştırmaktadır.\n\nAşağıdakilerden hangisi bu öğrencinin araştırması için sorabileceği sorulardan biri değildir?",
           ["Osmanlı camilerinde kubbeler nasıl yapılırdı?", "Sipahiler hangi görevleri üstlenirdi?", "Köylüler topraktan elde ettikleri ürünün vergisini kime öderdi?", "Tımar sistemi orduya nasıl katkı sağladı?"], "A", "kolay", "Tip3a", "olumsuz + soru sorma", "metin", None, "b",
           "Araştırma soruları konuyla doğrudan ilgili olmalıdır.", "Kubbelerin yapımı mimariyle ilgilidir; tımar sistemiyle ilgisi yoktur. Cevap A.",
           {"B": "Sipahiler tımar sisteminin bir parçasıdır.", "C": "Köylünün vergisi tımar sistemiyle ilgilidir.", "D": "Tımar sisteminin orduya katkısı konunun özüdür."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "İstanbul 1453 yılında fethedildi.", dict(kiz=True, giysi=PAL[1], sac=0)), ("Can", "İstanbul'un fethi tarihin en heyecanlı olayıdır.", dict(kiz=False, giysi=PAL[2], sac=1)), ("Ayşe", "Fetihten sonra bütün dünya Osmanlı'ya hayran kaldı.", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(Q("Görselde üç öğrencinin İstanbul'un fethiyle ilgili ifadeleri verilmiştir.\n\nHangi öğrencinin ifadesi kaynaklarla doğrulanabilecek bir bilgidir?",
           ["Selin", "Can", "Ayşe", "Can ve Ayşe"], "A", "orta", "Tip3k", "görselli + doğruluk değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Bilgi kanıtla doğrulanabilir; görüş kişiden kişiye değişir.", "Fethin yılı kaynaklarla doğrulanabilecek bir bilgidir. Can kişisel görüşünü, Ayşe ise doğrulanamayacak abartılı bir yargıyı dile getirmiştir. Cevap A.",
           {"B": "\"En heyecanlı\" kişisel bir görüştür.", "C": "\"Bütün dünya hayran kaldı\" doğrulanamayan, abartılı bir yargıdır.", "D": "İkisinin de ifadesi doğrulanabilir bir bilgi değildir."}, cizim=cz("konuşma balonu", "Üç öğrenci", "kod (svg)")))

S.append(Q("Osmanlı Devleti, İpek yolu ve Baharat yolunun önemli bölümlerini denetimi altına almıştır. Bu yollardan geçen mallardan vergi alınmış, yollar üzerinde kervansaraylar yapılmıştır.\n\nOsmanlı Devleti bu yolları denetimi altına almasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ticaretten elde edilen gelirler azalır, devletin ekonomik gücü zayıflardı.", "Devletin gümrük gelirleri artardı.", "Kervansaraylar daha çok yapılırdı.", "Tüccarlar Osmanlı topraklarına daha sık gelirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Ticaret yolları devletin önemli gelir kaynaklarındandır.", "Yollar denetlenmeseydi mallardan vergi alınamaz, devletin gelirleri azalırdı. Cevap A.",
           {"B": "Denetim olmasaydı gümrük geliri azalırdı.", "C": "Yollar denetlenmeseydi kervansaray yapılması gerekmezdi.", "D": "Denetim ve güvenlik olmadan tüccarlar daha az gelirdi."}))

S.append(Q("\"1516-1517 yıllarında yapılan seferlerle Suriye, Filistin ve Mısır Osmanlı topraklarına katıldı. Böylece Baharat yolunun önemli bölümleri Osmanlı denetimine girdi. Halifelik de bu seferin ardından Osmanlı padişahlarına geçti.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Bu seferlerle Osmanlı Devleti'nin hem ekonomik hem de dinî ve siyasi gücü artmıştır.", "Bu seferlerden sonra Osmanlı Devleti'nin bütün ekonomik sorunları tamamen ve kalıcı olarak ortadan kalkmıştır.", "Seferlere katılan askerlerin çoğu Mısır'da yerleşmiş olabilir; çünkü Mısır verimli topraklara sahiptir.", "Bu seferler Osmanlı'nın topraklarını küçültmüş ve ticaret gelirlerini azaltmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Fetihler bir devletin ekonomik ve siyasi gücünü birlikte etkileyebilir.", "Baharat yolunun denetimi ekonomik gücü, halifeliğin Osmanlı'ya geçmesi dinî ve siyasi gücü artırmıştır. Cevap A.",
           {"B": "\"Bütün sorunlar tamamen\" ifadesi metne dayanmayan bir abartıdır.", "C": "Metinde askerlerin nereye yerleştiğine dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre topraklar genişlemiş, ticaret yolları denetime girmiştir."}))

S.append(Q("Bir devletin savaş gemilerinin bütününe ne ad verilir?",
           ["Donanma", "Lonca", "Tımar", "Kervansaray"], "A", "kolay", "Tip4a", "kavram", "metin", None, "c",
           "Donanma, deniz gücünün temelidir.", "Savaş gemilerinin bütününe donanma denir. Cevap A.",
           {"B": "Lonca, esnaf örgütüdür.", "C": "Tımar, toprak düzenidir.", "D": "Kervansaray, konaklama yapısıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir araştırmada kullanılan kaynaklar", ["Kitap", "Belge", "Harita", "Fotoğraf"], [12, 8, 5, 7], eksen="Kaynak sayısı", ymax=15, adim=5, deger_yaz=True)
S.append(Q("Bir öğrenci Osmanlı Devleti'nin ticaret politikasını araştırırken kullandığı kaynakları türlerine göre grafikte göstermiştir.\n\nÖğrencinin kullandığı kaynakların toplam sayısı kaçtır?",
           ["32", "12", "20", "25"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Toplam, bütün değerlerin toplanmasıyla bulunur.", "12 + 8 + 5 + 7 = 32. Cevap A.",
           {"B": "Kitap sayısıdır.", "C": "Kitap ve belge sayılarının toplamıdır.", "D": "Kitap, belge ve harita sayılarının toplamıdır."}, cizim=cz("sütun grafik", "Kaynaklar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Devlet bir toprağın vergi gelirini sipahiye verir"), ("2", "Köylü toprağı işler ve vergisini sipahiye öder"), ("3", "?"), ("4", "Sipahi askerleriyle sefere katılır")], yon='yatay')
S.append(Q("Görseldeki akışta tımar sisteminin işleyişi gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Sipahi bu gelirle atlı asker yetiştirir", "Köylü toprağı terk eder", "Devlet sipahiye hazineden maaş öder", "Sipahi toprağı satar"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Tımar sisteminde sipahi, topraktan aldığı gelirle asker yetiştirir.", "Sipahi köylüden aldığı vergiyle geçinir ve atlı asker yetiştirir; savaş zamanı bu askerlerle sefere katılır. Cevap A.",
           {"B": "Köylü toprağı işlemeye devam eder.", "C": "Tımar sisteminde sipahi hazineden maaş almaz; topraktan gelir elde eder.", "D": "Toprak devletindir; sipahi toprağı satamaz."}, cizim=cz("akış", "Tımar işleyişi", "kod (svg)")))

anahtar_s(S, 3742, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
