"""T.K.5.2 · Konuşmada yöntem ve teknik seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.2"; MET = "Konuşmada yöntem ve teknik seçimlerini yönetebilme"
H = "2. Tema Atatürk'ü Tanımak · 7-8. hafta · konuşmada yöntem ve teknik seçme"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.2/"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "İki panel: 1 Elif sınıfın önünde tek başına anlatıyor, öğrenciler dinliyor; 2 Elif ve Can karşılıklı oturmuş, iki yönlü konuşma balonları.",
 "V02": "Emre kürsüde; kürsüde kum saati; yanında öğretmenin elinde kronometre; tahtada üç maddelik liste.",
 "V03": "Okul sahnesinde Defne ile Ali bir öyküyü canlandırıyor; önde sırtı dönük izleyiciler.",
 "V04": "Can perdeye yansıtılan sütun grafiği gösteriyor; masada bilgisayar.",
 "V05": "Kütüphanede Zeynep, halının etrafındaki küçük öğrencilere büyük resimli kitap gösterip masal anlatıyor.",
 "G01": "Sütun grafik: 5-B sınıfının sunumlarında en çok kullandığı teknik: görsel destek 9, canlandırma 6, soru-cevap 5, hikâyeleştirme 4.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K2_G01.png", ["Görsel destek", "Canlandırma", "Soru-cevap", "Hikâyeleştirme"], [9, 6, 5, 4], "Sunumlarda en çok kullanılan teknik", 11, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
G1 = "5-B sınıfındaki 24 öğrenciye sunumlarında en çok hangi tekniği kullandıkları soruldu; her öğrenci bir teknik seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "karşılaştırma"], "resim", RR + "<b>Resimlerdeki konuşmalarla ilgili hangisi doğrudur?</b>",
  ["1'de Elif tek başına konuşmakta (sözlü üretim), 2'de Can'la karşılıklı konuşmaktadır (sözlü etkileşim).", "İki resimde de Elif tek başına konuşmaktadır.", "1'de karşılıklı, 2'de tek kişilik bir konuşma vardır.", "İki resimde de kimse konuşmamaktadır."], "A", "Yöntem seçiminde konuşmanın tek yönlü mü karşılıklı mı olacağı belirlenir.", "1'de Elif sınıfın önünde anlatıyor; 2'de balonlar iki yönlüdür.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 2'de Can da konuşuyor.", "C": "Ters ilişki: durumlar yer değiştirmiştir.", "D": "Grafik okuma hatası: konuşma balonları vardır."}, beceri="üretim-etkileşim", mantik="K7c karşılaştırma", **V("V01")))
S.append(Q("O", ["görselli", "metin", "durum"], "resim", RR + "<b>Aşağıdaki durumların hangisinde 2 numaralı resimdeki konuşma yöntemi seçilmelidir?</b>",
  ["Arkadaşıyla hafta sonu yapacakları geziyi birlikte planlarken", "Sınıfa bir kitabı tanıtırken", "Okul törenine şiir okurken", "Sınıfa bir deneyin sonuçlarını sunarken"], "A", "Karşılıklı görüş alışverişi gereken durumlarda sözlü etkileşim seçilir.", "Gezi planı iki kişinin birlikte karar vermesini gerektirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sözlü üretimdir.", "C": "Karıştırılan kavram: sözlü üretimdir.", "D": "Karıştırılan kavram: sözlü üretimdir."}, beceri="duruma göre yöntem", mantik="K8 durum", **V("V01")))
S.append(Q("K", ["görselli", "metin", "süre"], "resim", R + "<b>Kürsüdeki kum saati ve öğretmenin elindeki kronometre, Emre'nin konuşmasında hangi konuya dikkat etmesi gerektiğini gösterir?</b>",
  ["Konuşmasını verilen süre içinde tamamlamaya", "Sesini olabildiğince yükseltmeye", "Konuşmasını ezberden okumaya", "Dinleyicilere hiç bakmamaya"], "A", "Süre sınırlı konuşmalarda içerik süreye göre seçilir.", "Kum saati ve kronometre sürenin ölçüldüğünü gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ses ile ilgili ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Ters ilişki: dinleyiciyle göz teması gerekir."}, beceri="süre yönetimi", mantik="K4c amaç", **V("V02")))
S.append(Q("O", ["görselli", "metin", "plan"], "resim", R + "<b>Tahtadaki üç maddelik liste, Emre'nin konuşmasıyla ilgili en çok neyi düşündürür?</b>",
  ["Konuşmasını üç ana noktaya göre planladığını", "Konuşmasında üç kez ara vereceğini", "Üç kişiyle birlikte konuşacağını", "Konuşmasının üç saat süreceğini"], "A", "Kısa süreli konuşmada ana noktalar önceden belirlenir.", "Kısa madde işaretleri konuşmanın planıdır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Grafik okuma hatası: kürsüde yalnız Emre vardır.", "D": "Ters ilişki: kum saati kısa süreyi gösterir."}, beceri="plan çıkarımı", mantik="K4 çıkarım", **V("V02")))
S.append(Q("K", ["görselli", "metin", "teknik"], "resim", R + "<b>Defne ile Ali'nin sahnede kullandığı konuşma tekniği hangisidir?</b>",
  ["Canlandırma", "Münazara", "Röportaj", "Görsel destekli sunum"], "A", "Canlandırmada bir öykü ya da olay rol yapılarak anlatılır.", "İkisi sahnede bir öyküyü rol yaparak sunuyor.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: karşıt görüş tartışmasıdır.", "C": "Karıştırılan kavram: soru-cevaptır.", "D": "Grafik okuma hatası: perde ya da grafik yoktur."}, beceri="teknik belirleme", mantik="K2 belirleme", **V("V03")))
S.append(Q("O", ["görselli", "metin", "katkı"], "resim", R + "<b>Bir öyküyü canlandırarak anlatmanın en önemli katkısı hangisidir?</b>",
  ["Olayları dinleyicinin gözünde canlandırıp ilgiyi artırması", "Konuşmanın süresini kısaltması", "Dinleyicinin soru sormasını engellemesi", "Konuşmacının hiç hazırlanmamasını sağlaması"], "A", "Canlandırma, anlatımı görsel ve etkileyici kılar.", "İzleyiciler olayı hareket ve rollerle görür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç süre değildir.", "C": "Ters ilişki: soru sormayı engellemez.", "D": "Ters ilişki: prova gerektirir."}, beceri="tekniğin katkısı", mantik="K4b katkı", **V("V03")))
S.append(Q("K", ["görselli", "metin", "özellik"], "resim", R + "<b>Can'ın kullandığı görsel destekli sunum tekniği en çok hangi tür bilgiyi anlatırken uygundur?</b>",
  ["Sayılarla ifade edilen ve karşılaştırılan bilgileri", "Bir fıkrayı", "Bir şiiri", "Bir arkadaşla günlük sohbeti"], "A", "Teknik, anlatılacak içeriğe göre seçilir.", "Sütun grafik sayısal verileri karşılaştırmayı kolaylaştırır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: grafik gerektirmez.", "C": "Doğru ama ilgisiz: grafik gerektirmez.", "D": "Karıştırılan kavram: sözlü etkileşimdir."}, beceri="içeriğe göre teknik", mantik="K5 özellik", **V("V04")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Can'ın görsel destekli sunumunda aşağıdakilerden hangisini yapması <u>uygun değildir</u>?</b>",
  ["Konuşma boyunca perdeye dönüp dinleyicilere sırtını vermek", "Grafikteki önemli sütunu göstererek açıklamak", "Grafiği dinleyicilerin görebileceği büyüklükte yansıtmak", "Grafikteki bilgileri kendi cümleleriyle anlatmak"], "A", "Görsel destek kullanılırken dinleyiciyle iletişim sürdürülür.", "Sürekli perdeye dönmek göz temasını keser.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygun bir davranıştır.", "C": "Ters ilişki: uygun bir davranıştır.", "D": "Ters ilişki: uygun bir davranıştır."}, beceri="uygunsuz davranış", mantik="K3 olumsuz", **V("V04")))
S.append(Q("K", ["görselli", "metin", "dinleyici"], "resim", R + "<b>Zeynep'in masal anlatırken büyük resimli bir kitap kullanmasının nedeni en çok hangisidir?</b>",
  ["Dinleyicilerin küçük yaşta olması ve resimlerle daha kolay anlaması", "Masalın çok uzun olması", "Kütüphanede ışığın az olması", "Zeynep'in masalı ezberlememiş olması"], "A", "Teknik seçiminde dinleyicinin yaşı ve düzeyi dikkate alınır.", "Dinleyiciler ilkokul öğrencileridir; resimler ilgiyi ve anlamayı artırır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="dinleyici analizi", mantik="K6 neden", **V("V05")))
S.append(Q("O", ["görselli", "metin", "uygulama"], "resim", R + "<b>Zeynep'in anlatımını küçük dinleyicileri için daha etkili kılacak bir başka teknik hangisidir?</b>",
  ["Masal kahramanlarını farklı ses tonlarıyla konuşturmak", "Masalı çok hızlı okuyup bitirmek", "Kitabı kapatıp dinleyicilere sırtını dönmek", "Masaldaki zor sözcükleri açıklamadan geçmek"], "A", "Küçük yaştaki dinleyiciler için anlatım canlı ve anlaşılır olmalıdır.", "Ses tonunu değiştirmek kahramanları ayırt ettirir, ilgiyi artırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlamayı zorlaştırır.", "C": "Ters ilişki: iletişimi keser.", "D": "Ters ilişki: anlamayı zorlaştırır."}, beceri="teknik ekleme", mantik="K7b uygulama", **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok kullanılan teknik hangisidir?</b>",
  ["Görsel destek", "Canlandırma", "Soru-cevap", "Hikâyeleştirme"], "A", "En yüksek sütun en çok tercihi gösterir.", "Görsel destek 9 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 6'dır.", "C": "Grafik okuma hatası: 5'tir.", "D": "Grafik okuma hatası: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Görsel destek kullananlar, soru-cevap ve hikâyeleştirme kullananların toplamıyla karşılaştırıldığında hangisi doğrudur?</b>",
  ["Toplamla eşittir.", "Toplamdan 1 fazladır.", "Toplamdan 2 azdır.", "Toplamdan 4 fazladır."], "A", "Önce toplam bulunur, sonra karşılaştırılır.", "5 + 4 = 9; görsel destek de 9'dur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: işlem hatası.", "C": "Eksik adım: işlem hatası.", "D": "Karıştırılan kavram: görsel destek-soru-cevap farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Canlandırmayı kullananlar, öğrencilerin dörtte biridir.\nII. Hikâyeleştirmeyi kullananlar, görsel desteği kullananların yarısından azdır.\nIII. Soru-cevap tekniğini kullananlar, canlandırmayı kullananlardan fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "24'ün dörtte biri 6'dır (I doğru). 9'un yarısı 4,5'tir; 4 daha azdır (II doğru). 5 < 6 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Defne, sınıfta 5 dakikada \"Bitkiler ışığa nasıl yönelir?\" deneyinin adımlarını ve sonucunu anlatacak. Sınıfta projeksiyon cihazı vardır.\n\n<b>Defne'nin seçmesi gereken en uygun yöntem ve teknik hangisidir?</b>",
  ["Deneyin adımlarını fotoğraflarla perdeye yansıtıp sırayla açıklamak, sonuçta ölçümleri bir grafikle göstermek ve son dakikada arkadaşlarının sorularını cevaplamak", "Deneyi hiç göstermeden yalnızca bir fıkra anlatmak", "Deneyle ilgili bir şiir okuyup konuşmayı bitirmek", "Arkadaşlarıyla karşı görüşleri savunduğu bir münazara yapmak"], "A", "Yöntem ve teknik; amaç, içerik, süre ve olanaklara göre seçilir.", "Bilgilendirici bir deney anlatımında görsel destek, grafik ve soru-cevap uygundur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: amaca uygun değildir.", "C": "Eksik adım: bilgi verilmez.", "D": "Karıştırılan kavram: karşıt görüş yoktur."}, beceri="durum analiziyle seçim", mantik="K5b gerekçe"))
S.append(Q("Z", ["metin", "eşleştirme", "durum-teknik"], "metin", "Durumlar:\nI. Birinci sınıf öğrencilerine bir masal anlatmak\nII. Sınıfın okuma alışkanlıklarıyla ilgili anket sonuçlarını sunmak\nIII. Tarihî bir olayı sahnede canlı biçimde anlatmak\n\nTeknikler: canlandırma, resimli kitap ve ses tonu değişimi, grafikle görsel destek\n\n<b>Durumlar ile tekniklerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: resimli kitap ve ses tonu değişimi · II: grafikle görsel destek · III: canlandırma", "I: grafikle görsel destek · II: resimli kitap ve ses tonu değişimi · III: canlandırma", "I: resimli kitap ve ses tonu değişimi · II: canlandırma · III: grafikle görsel destek", "I: canlandırma · II: grafikle görsel destek · III: resimli kitap ve ses tonu değişimi"], "A", "Her durum amacına ve dinleyicisine uygun teknikle eşleşir.", "Küçüklere resim ve ses tonu; anket sonucuna grafik; sahnede olay anlatımına canlandırma.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="durum-teknik eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrencinin konuşmalarında seçtikleri teknikler şöyledir:\n\nEge: Anket sonuçlarını anlatırken sütun grafik kullandı.\nNil: Bir masalı anlatırken kahramanları farklı ses tonlarıyla konuşturdu.\nBerk: Sınıfa bir fıkra anlatırken her cümlesini ayrıntılı bir tabloyla gösterdi.\nAda: Okul gezisini anlatırken gezide çektiği fotoğrafları gösterdi.\n\n<b>Hangi öğrencinin seçtiği teknik konuşmasının amacına <u>uygun değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Teknik, konuşmanın amacına uygun seçilmelidir.", "Fıkranın amacı eğlendirmektir; ayrıntılı tablo eğlenceyi ve akıcılığı bozar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaca uygundur.", "C": "Ters ilişki: amaca uygundur.", "D": "Ters ilişki: amaca uygundur."}, beceri="uygun olmayan teknik", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Kaan, sınıfta yapacağı konuşma için teknik seçerken şu adımları izleyecek; adımlar karışık verilmiştir:\n1. Konuşmasını yapar ve tekniğin işe yarayıp yaramadığını değerlendirir.\n2. Konuşmasının amacını ve dinleyicilerini belirler.\n3. Seçtiği teknikle konuşmasının provasını yapar.\n4. Amacına ve dinleyicilerine uygun tekniği seçer.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 3 - 1", "4 - 2 - 3 - 1", "2 - 3 - 4 - 1", "2 - 4 - 1 - 3"], "A", "Analiz, seçim, prova, uygulama ve değerlendirme sırası izlenir.", "Amaç-dinleyici (2), seçim (4), prova (3), konuşma-değerlendirme (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce analiz yapılır.", "C": "Eksik adım: prova seçimden sonradır.", "D": "Ters ilişki: prova konuşmadan öncedir."}, beceri="teknik seçme süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ozan şöyle diyor: \"Her konuşmamda aynı tekniği kullanırım; konunun ve dinleyicinin ne olduğu fark etmez.\"\n\n<b>Ozan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Her konuşmamda konuma, amacıma ve dinleyicilerime uygun tekniği seçerim.\"", "\"Her konuşmamda yalnızca grafik kullanırım.\"", "\"Konuşmalarımda hiçbir teknik kullanmam.\"", "\"Her konuşmamda en uzun tekniği seçerim.\""], "A", "Teknik seçimi duruma göre değişir.", "A, konu, amaç ve dinleyiciye göre seçim yapmayı önerir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: yine tek tekniktir.", "C": "Ters ilişki: konuşma etkisiz olur.", "D": "Aşırı genelleme: uzunluk ölçüt değildir."}, beceri="teknik seçimi tutumu", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Konuşmada kullanılacak teknik, dinleyicinin yaşına ve ilgisine göre seçilir.\nII. Sayısal bilgiler grafik gibi görsellerle desteklenebilir.\nIII. Süre sınırlı bir konuşmada konuşmacı istediği kadar uzun konuşabilir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Teknik seçimi; dinleyici, içerik ve süreye göre yapılır.", "I ve II doğrudur; süre sınırına uyulmalıdır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="teknik bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "sonuç", "tahmin"], "metin", "Irmak'ın sınıfta 3 dakikalık konuşma süresi vardı. Irmak hiç plan yapmadı ve konuşmasının girişini çok uzun tuttu.\n\n<b>Bu durumun en olası sonucu hangisidir?</b>",
  ["Süre dolduğu için konuşmasının asıl bölümünü ve sonucunu anlatamaması", "Konuşmasını herkesten önce bitirmesi", "Bütün bilgileri ayrıntılı anlatabilmesi", "Dinleyicilerin konuşmayı daha iyi anlaması"], "A", "Süreye göre plan yapılmazsa konuşma eksik kalır.", "Girişi uzun tuttuğu için süre asıl bölüme yetmez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süre yetmemiştir.", "C": "Ters ilişki: süre yetmemiştir.", "D": "Ters ilişki: konuşma eksik kalmıştır."}, beceri="sonuç tahmini", mantik="K13 sonuç", baglam=False))

O = []
O.append(M("K", "resim", RR + "1 numaralı resimde Elif sınıfa tek başına bir konu anlatıyor; 2 numaralı resimde Can'la karşılıklı konuşuyor.",
  [("a", "İki resimdeki konuşma yöntemlerini adlandırınız.", "1: sözlü üretim (tek yönlü anlatım) · 2: sözlü etkileşim (karşılıklı konuşma)", 6),
   ("b", "Her yöntem için birer konuşma durumu örneği yazınız.", "Sözlü üretim: sınıfa kitap tanıtmak · Sözlü etkileşim: arkadaşla proje planlamak (uygun örnekler)", 6)],
  "a ve b doğru: 12 puan.", "a'da her yöntem 3; b'de her örnek 3 puan.", "Yöntemler ayırt edilememiş.", **W("V01")))
O.append(M("O", "resim", R + "Zeynep kütüphanede küçük öğrencilere büyük resimli kitap gösterip masal anlatıyor.",
  [("a", "Zeynep'in dinleyicilerine göre seçtiği tekniği ve nedenini yazınız.", "Resimli kitap; dinleyiciler küçük yaştadır, resimlerle daha kolay anlar ve ilgilenir.", 6),
   ("b", "Zeynep'in anlatımına ekleyebileceği iki teknik öneriniz.", "Ses tonunu kahramanlara göre değiştirmek; dinleyicilere sorular sormak; jest ve mimik kullanmak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da teknik 3, neden 3; b'de her teknik 3 puan.", "Teknik belirlenememiş.", **W("V05")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan tekniği sayılarıyla yazınız.", "En çok: görsel destek (9) · En az: hikâyeleştirme (4)", 6),
   ("b", "Görsel desteğin bu kadar çok tercih edilmesinin olası bir nedenini yazınız.", "Bilgiyi göstermek anlamayı kolaylaştırır ve dinleyicinin dikkatini çeker.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Emre kürsüde; kürsüde kum saati, öğretmenin elinde kronometre, tahtada üç maddelik plan var.",
  [("a", "Emre'nin konuşmasında süreyi iyi kullanmak için seçtiği iki yolu yazınız.", "Konuşmayı üç ana maddeyle planlamak; kum saati/kronometreyle süreyi izlemek", 5),
   ("b", "Süre biterken konuşmasını henüz bitirememiş bir konuşmacının ne yapması gerektiğini yazınız.", "Kalan noktaları kısaca özetleyip bir sonuç cümlesiyle bitirmek.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Süre yönetimi açıklanamamış.", **W("V02")))
O.append(M("Z", "metin", "Okulunuzda \"Atatürk'ün çocukluğu\" konulu bir etkinlikte konuşma yapacağınızı düşününüz. Dinleyicileriniz 3. sınıf öğrencileri, süreniz 4 dakikadır. Bu konuşmada kullanacağınız yöntem ve teknikleri anlatan en az 8 cümlelik bir yazı yazınız. Yazınızda konuşmanın sözlü üretim mi sözlü etkileşim mi olacağını, seçtiğiniz en az iki tekniği ve neden seçtiğinizi, süreyi nasıl kullanacağınızı belirtiniz. Seçtiğiniz bir teknik işe yaramazsa ne yapacağınızı da yazınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; yöntem belirleme 6; iki teknik 10 ve gerekçeleri 10; dinleyiciye uygunluk 6; süre planı 6; teknik değiştirme planı 4; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Konuşmayı sözlü üretim (ya da sonunda soru-cevapla etkileşim) olarak belirleyen; küçük dinleyicilere uygun resim, hikâyeleştirme, canlandırma gibi en az iki tekniği gerekçeleriyle seçen; 4 dakikayı bölümlere ayıran; teknik işe yaramazsa değiştireceğini belirten, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_K2", "Konuşmada Yöntem ve Teknik Seçimi", S, O, kok)
