"""T.K.5.6 · Yaratıcı konuşma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.6"; MET = "Yaratıcı konuşma yapabilme"
H = "3. Tema Duygularımı Tanıyorum · 13-15. hafta · yaratıcı konuşma"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.6/"
ETIKETLI = {}
TARIF = {
 "V01": "Ali rengârenk dönen bir halkaya (zaman kapısı) doğru yürüyor; halkanın içinde eski bir meclis binası ve eski üniformalı bir asker.",
 "V02": "Uzayda gülümseyen yüzlü Dünya kürsüde konuşuyor, konuşma balonu; çevresinde gezegenler.",
 "V03": "Kukla sahnesinde kedi ve tavşan el kuklaları, arkada Defne; önde iki küçük çocuk izliyor.",
 "V04": "Emre ve Zeynep çimenlikte gökyüzüne bakıyor; bulutlardan biri tavşana, biri gemiye benziyor.",
 "V05": "Zeynep panodaki resmi gösteriyor: halkalı, üzerinde ağaçlar ve şelale olan mor bir gezegen.",
 "G01": "Sütun grafik: 5-D sınıfının yaratıcı konuşma için seçtiği konu: zaman yolculuğu 8, konuşan eşyalar 7, hayalî gezegen 6, süper güç 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K6_G01.png", ["Zaman yolculuğu", "Konuşan eşyalar", "Hayalî gezegen", "Süper güç"], [8, 7, 6, 3], "Yaratıcı konuşma için seçilen konu", 10, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-D sınıfındaki 24 öğrenci yaratıcı konuşma etkinliği için bir konu seçti; her öğrenci bir konu seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "konu"], "resim", R + "Ali, bu resimden yola çıkarak sınıfta yaratıcı bir konuşma yapacak.\n\n<b>Ali'nin konuşması için en uygun konu hangisidir?</b>",
  ["\"Zaman kapısından geçip Kurtuluş Savaşı yıllarına gitseydim\"", "\"Okul çantamın içindekiler\"", "\"Dünyanın en kalabalık şehirleri\"", "\"Kahvaltıda neler yedim?\""], "A", "Yaratıcı konuşmada hayal gücüne dayanan, ilgi çekici bir konu seçilir.", "Resimde zaman kapısının içinde eski bir meclis binası ve eski üniformalı asker vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: resimle ve hayal gücüyle ilgisi yoktur.", "C": "Karıştırılan kavram: bilgi verici konudur.", "D": "Doğru ama ilgisiz: resimle ilgisi yoktur."}, beceri="yaratıcı konu", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "giriş"], "resim", R + "Ali, zaman yolculuğu konulu konuşmasına dinleyicilerin ilgisini çekecek bir cümleyle başlamak istiyor.\n\n<b>Ali'nin seçmesi gereken en uygun giriş cümlesi hangisidir?</b>",
  ["\"Bir sabah okula giderken önümde rengârenk dönen bir kapı belirdi ve içinden yüz yıl önceki Ankara görünüyordu!\"", "\"Benim adım Ali, 5. sınıftayım.\"", "\"Bugün size bir konu anlatacağım.\"", "\"Zaman, saat ve dakikalarla ölçülür.\""], "A", "Yaratıcı konuşmanın girişi merak uyandırmalıdır.", "A, şaşırtıcı bir olayla başlayarak merak uyandırır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ilgi çekmez.", "C": "Eksik adım: merak uyandırmaz.", "D": "Karıştırılan kavram: bilgi verici cümledir."}, beceri="ilgi çekici giriş", mantik="K5 giriş", **V("V01")))
S.append(Q("K", ["görselli", "metin", "kişileştirme"], "resim", R + "<b>Bu resimde, yaratıcı konuşmada kullanılabilecek hangi teknik görülmektedir?</b>",
  ["Dünya'nın insan gibi konuşturulması (kişileştirme)", "Bir olayın gerçek tarihleriyle anlatılması", "Bir deneyin adımlarının açıklanması", "Bir haberin özetlenmesi"], "A", "Kişileştirmede insan dışındaki varlıklara insan özellikleri verilir.", "Dünya'nın yüzü var, kürsüde konuşuyor.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi verici anlatımdır.", "C": "Karıştırılan kavram: açıklamadır.", "D": "Karıştırılan kavram: haber anlatımıdır."}, beceri="kişileştirme", mantik="K11 kavram", **V("V02")))
S.append(Q("O", ["görselli", "metin", "içerik"], "resim", R + "Elif, \"Dünya konuşabilseydi gezegenlere neler anlatırdı?\" konulu yaratıcı bir konuşma yapacak.\n\n<b>Elif'in Dünya'nın ağzından söyleyebileceği en uygun sözler hangisidir?</b>",
  ["\"Sevgili gezegen dostlarım, üzerimde yaşayan insanlar bazen ormanlarımı kesiyor, denizlerimi kirletiyor; ama onlara güveniyorum, beni koruyacaklarını biliyorum.\"", "\"Dünya, Güneş'e uzaklık bakımından üçüncü gezegendir.\"", "\"Dünya'nın yaşı yaklaşık dört buçuk milyar yıldır.\"", "\"Dünya'da yedi kıta vardır.\""], "A", "Yaratıcı konuşmada hayal gücü, duygu ve mesaj birleştirilir.", "A, Dünya'yı konuşturur, duygu ve çevre mesajı verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi cümlesidir.", "C": "Karıştırılan kavram: bilgi cümlesidir.", "D": "Karıştırılan kavram: bilgi cümlesidir."}, beceri="yaratıcı içerik", mantik="K13 içerik üretme", **V("V02")))
S.append(Q("K", ["görselli", "metin", "dinleyici"], "resim", R + "Defne, okulun ilkokul öğrencilerine bir masalı kuklalarla anlatıyor.\n\n<b>Defne'nin kukla kullanmasının en önemli nedeni hangisidir?</b>",
  ["Küçük dinleyicilerin ilgisini çekmek ve masalı canlı biçimde anlatmak", "Masalı daha kısa sürede bitirmek", "Kendi yüzünü saklamak", "Dinleyicilerin konuşmasını engellemek"], "A", "Yaratıcı konuşmada araçlar dinleyiciye göre seçilir.", "Dinleyiciler küçüktür; kuklalar masal kahramanlarını canlandırır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç süre değildir.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Ters ilişki: amaç ilgi çekmektir."}, beceri="dinleyiciye uygun araç", mantik="K6 neden", **V("V03")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", R + "Defne, kuklalarla küçük öğrencilere masal anlatıyor.\n\n<b>Aşağıdakilerden hangisi Defne'nin gösterisine <u>uygun değildir</u>?</b>",
  ["Kuklaları uzun, zor sözcüklerle dolu cümlelerle konuşturmak", "Kedi ve tavşan kuklalarına farklı ses tonları vermek", "Dinleyicilere masalla ilgili küçük sorular sormak", "Masalın sonunda kuklaları dinleyicilere el sallatmak"], "A", "Küçük dinleyiciler için kısa ve anlaşılır cümleler kullanılır.", "Zor sözcükler küçük öğrencilerin anlamasını engeller.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="uygunsuz davranış", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "metin", "benzetme"], "resim", R + "Zeynep bulutları gösterip \"Şu bulut, kulaklarını dikmiş bir tavşan gibi!\" diyor.\n\n<b>Zeynep'in sözünde kullandığı yaratıcı anlatım tekniği hangisidir?</b>",
  ["Benzetme", "Soru sorma", "Bilgi verme", "Sayılarla anlatma"], "A", "Benzetme, bir varlığı başka bir varlığa benzeterek anlatmaktır.", "Bulut, \"gibi\" sözcüğüyle tavşana benzetilmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: soru yoktur.", "C": "Karıştırılan kavram: bilgi verilmez.", "D": "Karıştırılan kavram: sayı yoktur."}, beceri="benzetme", mantik="K9 benzetme", **V("V04")))
S.append(Q("O", ["görselli", "metin", "uygulama"], "resim", R + "Emre, gökyüzündeki bulutlardan yola çıkarak sınıfta yaratıcı bir öykü anlatacak.\n\n<b>Emre'nin öyküsüne en uygun başlangıç hangisidir?</b>",
  ["\"Bir gün gökyüzündeki bulut tavşan, yanındaki bulut gemiye atlayıp gökyüzü denizinde yolculuğa çıktı.\"", "\"Bulutlar su buharından oluşur.\"", "\"Bugün hava bulutluydu.\"", "\"Bulutların türleri şunlardır: küme, katman, sorguç.\""], "A", "Yaratıcı öyküde gözlem hayal gücüyle birleştirilir.", "A, resimdeki tavşan ve gemi bulutlarını hayalî bir olayla birleştirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi cümlesidir.", "C": "Eksik adım: hayal ürünü değildir.", "D": "Karıştırılan kavram: bilgi cümlesidir."}, beceri="gözlemden öykü", mantik="K7b uygulama", **V("V04")))
S.append(Q("K", ["görselli", "metin", "çıkarım"], "resim", R + "<b>Zeynep'in sunumunu yaratıcı bir konuşma yapan özellik hangisidir?</b>",
  ["Gerçekte olmayan bir gezegeni hayal edip onu özellikleriyle anlatması", "Güneş sistemindeki gezegenlerin adlarını sıralaması", "Gezegenlerin Güneş'e uzaklığını sayılarla vermesi", "Ders kitabındaki bilgileri okuması"], "A", "Yaratıcı konuşma hayal gücüne dayanır.", "Mor, halkalı, üzerinde ağaçlar ve şelale olan gezegen hayal ürünüdür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi verici konuşmadır.", "C": "Karıştırılan kavram: bilgi verici konuşmadır.", "D": "Eksik adım: özgün değildir."}, beceri="yaratıcılık ölçütü", mantik="K4 çıkarım", **V("V05")))
S.append(Q("O", ["görselli", "metin", "ayrıntı"], "resim", R + "Zeynep, hayalî gezegenini dinleyicilerin gözünde canlandırmak istiyor.\n\n<b>Zeynep'in resme dayanarak söyleyebileceği en uygun cümle hangisidir?</b>",
  ["\"Mor gezegenimin çevresinde altın sarısı bir halka döner; yüzeyindeki ağaçların arasından masmavi bir şelale akar.\"", "\"Gezegenimi çok seviyorum.\"", "\"Gezegenim güzeldir.\"", "\"Gezegenler uzaydadır.\""], "A", "Ayrıntılı betimleme, hayalî bir şeyi dinleyicinin gözünde canlandırır.", "A, resimdeki renk, halka, ağaç ve şelale ayrıntılarını kullanır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ayrıntı yoktur.", "C": "Eksik adım: ayrıntı yoktur.", "D": "Eksik adım: genel bilgidir."}, beceri="ayrıntılı betimleme", mantik="K4b ipucu", **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az seçilen konu hangisidir?</b>",
  ["Süper güç", "Zaman yolculuğu", "Konuşan eşyalar", "Hayalî gezegen"], "A", "En kısa sütun en az tercihi gösterir.", "Süper güç 3 ile en kısadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en çok seçilendir.", "C": "Grafik okuma hatası: 7'dir.", "D": "Grafik okuma hatası: 6'dır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Zaman yolculuğunu ve hayalî gezegeni seçen öğrenci sayısı toplam kaçtır?</b>",
  ["14", "13", "15", "11"], "A", "İlgili sütunlar toplanır.", "8 + 6 = 14", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: konuşan eşyalar ve hayalî gezegen toplamıdır.", "C": "Karıştırılan kavram: zaman yolculuğu ve konuşan eşyalar toplamıdır.", "D": "Karıştırılan kavram: zaman yolculuğu ve süper güç toplamıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Hayalî gezegeni seçenler, süper gücü seçenlerin iki katıdır.\nII. Öğrencilerin üçte biri zaman yolculuğunu seçmiştir.\nIII. Konuşan eşyaları seçenler, zaman yolculuğunu seçenlerden fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "6 = 2 × 3 (I doğru). 24'ün üçte biri 8'dir (II doğru). 7 < 8 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Defne, \"Bir gün kalemim konuşmaya başlasaydı\" konulu 3 dakikalık yaratıcı bir konuşma yapacak.\n\n<b>Defne'nin konuşma planlarından hangisi hem yaratıcı hem de düzenlidir?</b>",
  ["Girişte kalemin bir sabah \"Günaydın!\" demesiyle merak uyandırmak; gelişmede kalemin yazdığı ödevlerden ve yorgunluğundan yakınmasını anlatmak; sonuçta kalemin \"Beni kırmadan, özenle kullan.\" demesiyle bir mesaj vermek", "Kalemlerin hangi maddelerden yapıldığını sırayla açıklamak", "Kaleminin markasını ve fiyatını söyleyip konuşmayı bitirmek", "Aklına geleni sırasız söyleyip sonunda \"Bitti.\" demek"], "A", "Yaratıcı konuşma, hayal gücünü düzenli bir planla birleştirir.", "A'da kişileştirme, giriş-gelişme-sonuç düzeni ve bir mesaj vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi verici konuşmadır.", "C": "Eksik adım: yaratıcılık yoktur.", "D": "Eksik adım: plan yoktur."}, beceri="yaratıcı konuşma planı", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yaratıcı değil"], "metin", "Dört öğrenci yaratıcı konuşma etkinliğinde şunları anlattı:\n\nEge: Bir gün sırasının ona kendi anılarını anlattığını.\nNil: Bulutlardan yapılmış bir şehirde bir gün geçirdiğini.\nBerk: Okulun kaç yılında açıldığını ve kaç sınıfı olduğunu.\nAda: Okul çantasının içinden çıkan küçük bir ejderhanın maceralarını.\n\n<b>Hangi öğrencinin konuşması yaratıcı konuşmanın özelliklerini <u>taşımaz</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Yaratıcı konuşma hayal gücüne dayanır.", "Berk gerçek bilgiler vermiştir; hayal ürünü bir öge yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kişileştirme vardır.", "C": "Ters ilişki: hayal ürünüdür.", "D": "Ters ilişki: hayal ürünüdür."}, beceri="yaratıcılık ayırt etme", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Kaan, yaratıcı bir konuşmaya hazırlanırken şu adımları izleyecek; adımlar karışık verilmiştir:\n1. Konuşmasını ayna karşısında prova eder.\n2. Hayal ettiği konuyla ilgili fikirlerini not alır.\n3. Hayal gücüyle ilgi çekici bir konu düşünür.\n4. Fikirlerini giriş, gelişme ve sonuç olarak düzenler.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["3 - 2 - 4 - 1", "2 - 3 - 4 - 1", "3 - 4 - 2 - 1", "3 - 2 - 1 - 4"], "A", "Konu, fikir toplama, düzenleme ve prova sırası izlenir.", "Konu (3), not (2), plan (4), prova (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce konu düşünülür.", "C": "Eksik adım: düzenlemeden önce fikirler toplanır.", "D": "Ters ilişki: prova plandan sonradır."}, beceri="hazırlık süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ozan şöyle diyor: \"Yaratıcı konuşmada hiçbir plana gerek yoktur; aklıma ne gelirse sırasız biçimde söylerim.\"\n\n<b>Ozan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Yaratıcı konuşmada hayal gücümü kullanırım ama fikirlerimi düzenli bir plana göre sunarım.\"", "\"Yaratıcı konuşmada yalnızca gerçek bilgileri anlatırım.\"", "\"Yaratıcı konuşmada hiç hayal kurmam.\"", "\"Yaratıcı konuşmayı yalnızca yazılı olarak yaparım.\""], "A", "Yaratıcılık ile düzen birlikte konuşmayı etkili kılar.", "A, hayal gücünü planla birleştirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi verici konuşmadır.", "C": "Ters ilişki: yaratıcılık yok olur.", "D": "Karıştırılan kavram: yazma becerisidir."}, beceri="planlı yaratıcılık", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "teknik-örnek"], "metin", "I. \"Bahçedeki yaşlı çınar bana dallarıyla el salladı.\"\nII. \"Öyle büyük bir dondurma yedim ki dağ kadardı!\"\nIII. \"Bulutlar pamuk gibi yumuşacıktı.\"\n\n<b>Cümleler ile yaratıcı anlatım tekniklerinin doğru eşleştirilmesi hangisidir?</b>",
  ["I: kişileştirme · II: abartma · III: benzetme", "I: benzetme · II: abartma · III: kişileştirme", "I: kişileştirme · II: benzetme · III: abartma", "I: abartma · II: kişileştirme · III: benzetme"], "A", "Her cümle kullandığı teknikle eşleştirilir.", "Çınarın el sallaması kişileştirme; dağ kadar dondurma abartma; pamuk gibi benzetmedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile III karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile II karışmıştır."}, beceri="teknik eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Yaratıcı konuşmada hayal gücüne dayanan özgün fikirler kullanılır.\nII. Kişileştirme ve benzetme, yaratıcı konuşmayı zenginleştirir.\nIII. Yaratıcı konuşmada dinleyicinin yaşı ve ilgisi dikkate alınmaz.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Yaratıcı konuşma da dinleyiciye göre düzenlenir.", "I ve II doğrudur; dinleyici her konuşmada dikkate alınır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="yaratıcı konuşma bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "hayal-gerçek"], "metin", "<b>Aşağıdaki cümlelerden hangisi yaratıcı bir konuşmada hayal gücüyle oluşturulmuş bir cümledir?</b>",
  ["\"Okul zilim bir sabah çalmak yerine şarkı söylemeye başladı.\"", "\"Okulumuzun zili her ders başında çalar.\"", "\"Teneffüs on dakika sürer.\"", "\"Okulumuzda yirmi sınıf vardır.\""], "A", "Hayal ürünü cümleler gerçekte olmayan durumları anlatır.", "Zilin şarkı söylemesi gerçekte olmaz; hayal gücü ürünüdür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek bilgidir.", "C": "Karıştırılan kavram: gerçek bilgidir.", "D": "Karıştırılan kavram: gerçek bilgidir."}, beceri="hayal-gerçek ayrımı", mantik="K10 ayırt etme", baglam=False))

O = []
O.append(M("K", "resim", R + "Resimde Ali, içinde eski bir meclis binası ve eski üniformalı bir asker görünen zaman kapısına doğru yürüyor.",
  [("a", "Ali'nin yapacağı yaratıcı konuşma için bir başlık ve ilgi çekici bir giriş cümlesi yazınız.", "Örnek başlık: Zaman Kapısının Ardında · Giriş: Bir sabah önümde rengârenk dönen bir kapı belirdi!", 6),
   ("b", "Konuşmanın sonunda dinleyicilere verilebilecek bir mesaj yazınız.", "Örnek: Bugünkü özgürlüğümüzü geçmişte verilen emeğe borçluyuz.", 6)],
  "a ve b doğru: 12 puan.", "a'da başlık 3, giriş 3; b 6 puan.", "Yaratıcı bir öge kurulamamış.", **W("V01")))
O.append(M("O", "resim", R + "Resimde gülümseyen yüzlü Dünya kürsüde gezegenlere konuşuyor.",
  [("a", "Resimde kullanılan yaratıcı anlatım tekniğini adlandırıp açıklayınız.", "Kişileştirme: Dünya'ya konuşma gibi insan özellikleri verilmiştir.", 6),
   ("b", "Dünya'nın ağzından gezegenlere söylenebilecek iki cümle yazınız.", "Örnek: Sevgili dostlarım, üzerimdeki ormanlar azalıyor. İnsanların beni koruyacağına inanıyorum.", 6)],
  "a ve b doğru: 12 puan.", "a'da teknik 3, açıklama 3; b'de her cümle 3 puan.", "Teknik belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az seçilen konuyu sayılarıyla yazınız.", "En çok: zaman yolculuğu (8) · En az: süper güç (3)", 6),
   ("b", "\"Süper güç\" konusunu seçen bir arkadaşınıza konuşmasını ilgi çekici kılması için iki öneri yazınız.", "Şaşırtıcı bir olayla başlamak; benzetme ve kişileştirme kullanmak; bir mesajla bitirmek (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her öneri 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Emre ve Zeynep çimenlikte gökyüzüne bakıyor; bulutlardan biri tavşana, biri gemiye benziyor.",
  [("a", "Bulutları benzetme kullanarak anlatan iki cümle yazınız.", "Örnek: Bulut, kulaklarını dikmiş bir tavşan gibiydi. Öbür bulut denizde süzülen bir gemi gibiydi.", 5),
   ("b", "Bu bulutlardan yola çıkan yaratıcı bir öykünün giriş ve sonuç cümlelerini yazınız.", "Örnek giriş: Bulut tavşan bir gün gökyüzü denizine atladı. Sonuç: Akşam olunca iki dost yağmur damlası olup toprağa indi.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de giriş 3, sonuç 3 puan.", "Benzetme yapılamamış.", **W("V04")))
O.append(M("Z", "metin", "\"Bir gün sınıfımızdaki eşyalar konuşmaya başlasaydı\" konulu yaratıcı bir konuşma yapacağınızı düşününüz. Bu konuşmanın metnini en az 8 cümleyle yazınız. Konuşmanızda en az iki eşyayı kişileştiriniz; en az bir benzetme ve bir abartma kullanınız. Konuşmanızı ilgi çekici bir girişle başlatıp giriş, gelişme ve sonuç düzeninde sürdürünüz ve sonunda dinleyicilere bir mesaj veriniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; ilgi çekici giriş 6; iki kişileştirme 10; benzetme 5; abartma 5; giriş-gelişme-sonuç düzeni 8; mesaj 8; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Sınıf eşyalarından en az ikisini konuşturan; benzetme ve abartma kullanan; ilgi çekici bir girişle başlayıp düzenli ilerleyen; sonunda bir mesaj veren, başlıklı, en az 8 cümlelik yaratıcı konuşma metni.", cevap_mm=130))

bitir(5, K, MET, H, "T5_K6", "Yaratıcı Konuşma", S, O, kok)
