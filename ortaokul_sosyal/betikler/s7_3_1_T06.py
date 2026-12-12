from s7_3_1_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = v05()
S.append(Q("Haritada Akdeniz'deki bazı önemli noktalar numaralarla gösterilmiştir: 1 Preveze, 2 Rodos, 3 Cezayir, 4 Kıbrıs.\n\nHaritaya göre bu noktalar karşılaştırıldığında Osmanlı Devleti'nin Batı Akdeniz'deki etkisini gösteren nokta hangisidir?",
           ["3", "1", "2", "4"], "A", "orta", "Tip3e", "harita + karşılaştırma", "harita", f"gorseller/{T}_01.svg", "c",
           "Harita okunurken noktaların konumları karşılaştırılır.", "3 numaralı Cezayir, noktalar arasında en batıda, Batı Akdeniz'dedir. Diğer noktalar Doğu Akdeniz'e daha yakındır. Cevap A.",
           {"B": "Preveze Yunanistan'ın batı kıyısındadır; Orta Akdeniz'e yakındır.", "C": "Rodos Doğu Akdeniz'dedir.", "D": "Kıbrıs Doğu Akdeniz'dedir."}, cizim=cz("harita", "Akdeniz (V05)")))

G[f"{T}_02"] = v07()
S.append(Q("Görselde Osmanlı döneminden günümüze ulaşmış bir kervansarayın önünde geleneksel ürünler satan esnaf gösterilmiştir. K ve M esnafı, L ve N alışveriş yapan kişileri göstermektedir.\n\nGörsele göre kervansaray ile çarşı arasındaki ilişki aşağıdakilerden hangisidir?",
           ["Kervansarayların çevresinde ticaret canlanmış ve çarşılar kurulmuştur.", "Kervansaraylar çarşıların kapanmasına yol açmıştır.", "Kervansaraylar yalnızca askerlerin kaldığı yerlerdir.", "Çarşılar kervansaraylardan çok uzak yerlerde kurulmuştur."], "A", "orta", "Tip2c", "görselli + ilişki", "resim", f"gorseller/{T}_02.svg", "d",
           "Kervansaraylar ticaretin ve şehir hayatının gelişmesine katkı sağlamıştır.", "Görselde kervansarayın hemen önünde halı ve çini satan esnaf ile alışveriş yapan kişiler vardır. Bu, kervansarayların çevresinde ticaretin canlandığını gösterir. Cevap A.",
           {"B": "Görselde çarşı canlıdır.", "C": "Kervansaraylar tüccar ve yolcuların konakladığı yerlerdir.", "D": "Görselde çarşı kervansarayın önündedir."}, cizim=cz("sahne", "Çarşı (V07)")))

G[f"{T}_03"] = v10("İstimalet", fs=40)
S.append(Q("Görseldeki kavram haritasında ortadaki kale Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikaları temsil etmektedir. Çevredeki daireler iskân (köy evi), tımar (tarla), donanma (gemi), ticaret (kervansaray) ve istimalet politikalarını göstermektedir.\n\nBu kavram haritasına göre yapılabilecek en uygun değerlendirme aşağıdakilerden hangisidir?",
           ["Osmanlı'nın cihan devleti olması, askerî, ekonomik ve toplumsal politikaların birlikte uygulanmasıyla gerçekleşmiştir.", "Osmanlı yalnızca donanması sayesinde cihan devleti olmuştur.", "Osmanlı'nın büyümesinde ticaretin hiçbir payı yoktur.", "Osmanlı hiçbir politika uygulamadan cihan devleti olmuştur."], "A", "orta", "Tip3j", "görselli + değerlendirme", "şema", f"gorseller/{T}_03.svg", "d",
           "Büyük devletler birden çok alanda birbirini destekleyen politikalar uygular.", "Kavram haritasında askerî (donanma, tımar), ekonomik (ticaret, tımar) ve toplumsal (iskân, istimalet) politikalar birlikte yer almaktadır. Cevap A.",
           {"B": "Haritada donanma dışında başka politikalar da vardır.", "C": "Haritada ticaret de bir politika olarak yer alır.", "D": "Haritada beş politika gösterilmiştir."}, cizim=cz("kavram haritası", "Politikalar (V10)")))

G[f"{T}_04"] = v12()
S.append(Q("Görselde Defne ve Emre kütüphanede araştırma yapmaktadır. Defne şöyle demiştir: \"Osmanlı Devleti'nin İpek yolu ve Baharat yolunu neden bu kadar önemsediğini merak ediyorum.\"\n\nDefne'nin merak ettiği araştırma konusu en doğru biçimde aşağıdakilerden hangisiyle tanımlanır?",
           ["Osmanlı Devleti'nin ticaret yollarına yönelik politikası", "Osmanlı Devleti'nde meslek eğitimi", "İstanbul'un fethinde kullanılan toplar", "Osmanlı mimarisinde cami yapımı"], "A", "kolay", "Tip2d", "görselli + konu tanımlama", "resim", f"gorseller/{T}_04.svg", "a",
           "Araştırma konusu, merak edilen soruyu kapsayacak biçimde tanımlanır.", "Defne'nin merakı ticaret yollarının Osmanlı için önemiyle ilgilidir. Bu, ticaret yollarına yönelik politikadır. Cevap A.",
           {"B": "Meslek eğitimi loncalarla ilgilidir.", "C": "Toplar fetihle ilgilidir.", "D": "Cami yapımı mimariyle ilgilidir."}, cizim=cz("sahne", "Kütüphane (V12)")))

G[f"{T}_05"] = tablo_svg(["Politika", "Amacı"], [["İskân", "Fethedilen yerlere yeni nüfus yerleştirerek bu yerleri kalıcı hâle getirmek"], ["İstimalet", "Fethedilen yerlerdeki halkın gönlünü kazanmak"], ["Tımar", "Hazineye yük olmadan büyük bir atlı asker gücü elde etmek"]], genis=[180, 720], ust="Politikalar ve amaçları")
S.append(Q("Tabloda Osmanlı Devleti'nin bazı politikaları ve amaçları verilmiştir.\n\nTablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["Osmanlı Devleti iskânla fethedilen yerleri kalıcı hâle getirmeyi, istimaletle halkın gönlünü kazanmayı, tımarla da hazineye yük olmadan asker gücü elde etmeyi amaçlamıştır.", "Osmanlı Devleti bu üç politikayı yalnızca ticareti geliştirmek için uygulamıştır.", "İstimalet politikası fethedilen yerlere yeni nüfus yerleştirmeyi amaçlamıştır.", "Tımar sistemi halkın gönlünü kazanmak için uygulanmıştır."], "A", "orta", "Tip5d", "tablolu + yeniden ifade", "tablo", f"gorseller/{T}_05.svg", "c",
           "Tablodaki bilgiler eksiksiz ve doğru biçimde aktarılır.", "A seçeneği üç politikanın amacını tablodaki gibi eksiksiz aktarır. Cevap A.",
           {"B": "Tabloda ticaretle ilgili bir amaç yoktur.", "C": "Nüfus yerleştirmek iskânın amacıdır.", "D": "Halkın gönlünü kazanmak istimaletin amacıdır."}, cizim=cz("tablo", "Politikalar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kavram: Birincil kaynak", "Olayın yaşandığı döneme ait, olayı yaşayanlar ya da tanık olanlar tarafından oluşturulmuş kaynak", {}), ("2. kavram: İkincil kaynak", "Olaydan sonra, birincil kaynaklardan yararlanılarak hazırlanmış kaynak", {})], sutun=1, baslik="Kavram kartları")
S.append(Q("Kartlarda iki kavram ve tanımları verilmiştir.\n\nAşağıdakilerden hangisi 1. kavrama (birincil kaynak) örnektir?",
           ["İstanbul'un fethi sırasında yazılmış bir mektup", "Günümüzde yazılmış bir tarih ders kitabı", "Fetihle ilgili hazırlanmış bir belgesel", "Bir ansiklopedideki İstanbul'un fethi maddesi"], "A", "orta", "Tip4d", "görselli + kavram ayırt etme", "kart", f"gorseller/{T}_06.svg", "ç",
           "Birincil kaynaklar olayın yaşandığı döneme aittir.", "Fetih sırasında yazılmış bir mektup olayın yaşandığı döneme aittir; birincil kaynaktır. Diğerleri sonradan hazırlanmış ikincil kaynaklardır. Cevap A.",
           {"B": "Ders kitabı sonradan hazırlanmış ikincil kaynaktır.", "C": "Belgesel sonradan hazırlanmış ikincil kaynaktır.", "D": "Ansiklopedi maddesi ikincil kaynaktır."}, cizim=cz("kartlar", "Kaynak türleri", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nin Akdeniz'deki faaliyetleriyle ilgili şu bilgiler verilmiştir:\n\nI. Osmanlı Devleti Rodos ve Kıbrıs'ı fethetmiştir.\nII. Cezayir, Osmanlı Devleti'ne bağlanmıştır.\nIII. Osmanlı donanması Preveze'de yenilmiştir.\n\nBu bilgilerden hangileri doğrudur?",
           ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "A", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Bilgilerin doğruluğu tarihî olaylarla karşılaştırılarak değerlendirilir.", "Rodos (1522) ve Kıbrıs (1571) fethedilmiştir (I). Cezayir 1519'da Osmanlı'ya bağlanmıştır (II). Preveze'de Osmanlı donanması zafer kazanmıştır (III yanlış). Cevap A.",
           {"B": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi Osmanlı Devleti'nin ticaret yollarını denetlemesinin sonuçlarından biri değildir?",
           ["Osmanlı ordusunun karadaki bütün savaşları kaybetmesi", "Gümrük gelirlerinin artması", "Bazı şehirlerin önemli ticaret merkezleri hâline gelmesi", "Yollar üzerinde kervansaraylar yapılması"], "A", "kolay", "Tip3a", "olumsuz + sonuç", "metin", None, "d",
           "Ticaret yollarının denetlenmesi ekonomik sonuçlar doğurur.", "Ticaret yollarını denetlemenin kara savaşlarının kaybedilmesiyle ilgisi yoktur; Osmanlı bu dönemde birçok zafer kazanmıştır. Cevap A.",
           {"B": "Yollardan geçen mallardan vergi alınmıştır.", "C": "Bursa gibi şehirler ticaret merkezi olmuştur.", "D": "Kervansaraylar ticareti kolaylaştırmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Arda", "Tarih kaynaklarını okurken soru sormaya gerek yok; yazanları ezberlemek yeterlidir.", dict(kiz=False, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Arda'nın düşüncesi verilmiştir. Arda'nın düşüncesi yanlıştır.\n\nArda'nın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Kaynakları okurken soru sormak, konuyu daha iyi anlamayı ve yeni bilgilere ulaşmayı sağlar.", "Tarih kaynakları hiç okunmamalıdır.", "Kaynaklardaki bilgiler her zaman eksiksizdir; soru sormak gereksizdir.", "Yalnızca resimlere bakmak yeterlidir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Kaynaklara dayalı sorular araştırmayı derinleştirir.", "Soru sormak kaynaktaki bilgileri sorgulamayı, nedenleri ve sonuçları araştırmayı sağlar. Cevap A.",
           {"B": "Tarih öğrenmek için kaynaklar okunmalıdır.", "C": "Kaynaklar eksik ya da hatalı olabilir.", "D": "Yazılı kaynaklar da incelenmelidir."}, cizim=cz("konuşma balonu", "Arda'nın düşüncesi", "kod (svg)")))

S.append(Q("İstanbul'un fethiyle Osmanlı Devleti'nin Anadolu ve Rumeli'deki toprakları birleşmiş, boğazlar Osmanlı denetimine girmiştir.\n\nOsmanlı Devleti İstanbul'u fethetmeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Anadolu ile Rumeli arasındaki bağlantı zayıf kalır, boğazlardaki ticaret denetlenemezdi.", "Boğazlar yine Osmanlı denetiminde olurdu.", "Anadolu ile Rumeli toprakları daha güçlü biçimde birleşirdi.", "Osmanlı'nın ticaret gelirleri artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "İstanbul, Osmanlı'nın iki kıtadaki topraklarını birleştiren merkezdir.", "İstanbul alınmasaydı Anadolu ile Rumeli arasındaki bağlantı zayıf kalır, boğazlar ve buradan geçen ticaret Osmanlı denetiminde olmazdı. Cevap A.",
           {"B": "Boğazlar İstanbul'un fethiyle denetime girmiştir.", "C": "Topraklar İstanbul'un fethiyle birleşmiştir.", "D": "Boğaz ticareti denetlenemezse gelirler artmaz."}))

S.append(Q("\"Osmanlı Devleti Gelibolu'da ve İstanbul'da tersaneler kurdu. Bu tersanelerde savaş gemileri yapıldı, denizcilik bilen ustalar çalıştırıldı. Donanma güçlendikçe Akdeniz'deki adalar ve kıyılar fethedildi.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Osmanlı Devleti deniz gücünü artırmak için tersane gibi kalıcı yatırımlar yapmıştır.", "Osmanlı Devleti tersaneler sayesinde dünyadaki bütün denizlere tek başına hâkim olmuş, başka hiçbir devletin donanması kalmamıştır.", "Tersanelerde çalışan ustaların çoğu Gelibolu'da doğmuş olabilir; çünkü tersanelerden biri Gelibolu'dadır.", "Osmanlı Devleti denizlerle hiç ilgilenmemiş, yalnızca karada savaşmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Deniz hâkimiyeti tersane ve donanma gibi kalıcı yatırımlar gerektirir.", "Metinde tersaneler kurulduğu, gemiler yapıldığı ve donanmanın güçlenmesiyle fetihler yapıldığı anlatılır. Cevap A.",
           {"B": "\"Bütün denizler\" ve \"başka hiçbir devlet\" ifadeleri metne dayanmaz.", "C": "Metinde ustaların nerede doğduğuna dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metinde tersaneler ve deniz fetihleri anlatılır."}))

S.append(Q("Osmanlı padişahlarının yazılı olarak verdiği emirlere ne ad verilir?",
           ["Ferman", "Lonca", "Tımar", "Kervansaray"], "A", "kolay", "Tip4a", "kavram", "metin", None, "c",
           "Fermanlar önemli birincil kaynaklardır.", "Padişahın yazılı emrine ferman denir. Cevap A.",
           {"B": "Lonca, esnaf örgütüdür.", "C": "Tımar, toprak düzenidir.", "D": "Kervansaray, konaklama yapısıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir müzedeki Osmanlı sikkeleri (yüzyıllara göre)", ["14. yüzyıl", "15. yüzyıl", "16. yüzyıl", "17. yüzyıl"], [15, 25, 40, 20], eksen="Sikke sayısı", ymax=45, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir müzede sergilenen Osmanlı sikkelerinin sayısı yüzyıllara göre gösterilmiştir.\n\nBir yüzyıl için ortalama sikke sayısı kaçtır?",
           ["25", "40", "100", "20"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Ortalama, toplamın değer sayısına bölünmesiyle bulunur.", "15 + 25 + 40 + 20 = 100. 100 ÷ 4 = 25. Cevap A.",
           {"B": "En çok sikkenin bulunduğu yüzyılın değeridir.", "C": "Toplam sikke sayısıdır.", "D": "17. yüzyılın değeridir."}, cizim=cz("sütun grafik", "Sikkeler", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Konuyla ilgili sorular hazırlanır"), ("2", "Kaynaklardan bilgi toplanır"), ("3", "Bilgilerin doğruluğu değerlendirilir"), ("4", "?")], yon='yatay')
S.append(Q("Görseldeki akışta, Osmanlı Devleti'nin politikalarını sorgulayan bir öğrencinin araştırma adımları gösterilmiştir. Dördüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Edinilen bilgilerden hareketle çıkarım yapılır", "Merak edilen konu belirlenir", "Konuyla ilgili sorular hazırlanır", "Kaynaklar aranmaya başlanır"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "d",
           "Doğruluğu değerlendirilen bilgilerden çıkarım yapılır.", "Bilgiler toplanıp doğruluğu değerlendirildikten sonra bu bilgilerden hareketle çıkarım yapılır. Cevap A.",
           {"B": "Konu araştırmanın başında belirlenir.", "C": "Sorular 1. adımda hazırlanmıştır.", "D": "Kaynaklar bilgi toplamadan önce aranır."}, cizim=cz("akış", "Araştırma adımları", "kod (svg)")))

anahtar_s(S, 3746, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
