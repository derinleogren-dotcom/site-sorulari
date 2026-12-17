"""6 · T.K.6.8 · Hazırlıksız konuşma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.8"; MET = "Hazırlıksız konuşma yapabilme"
H = "2. Tema Millî Kültürümüz · 7-12. hafta · hazırlıksız konuşma"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Sınıfta öğretmen konu çarkını çevirmiş; çark dilimlerinde bayrak, at, kağnı, madalya, okul, kitap; üstteki ok bayrakta; şaşkın Emre ve soru işareti.",
 "V02": "Kum saati ve 1 dakikalık kronometre; Zeynep'in düşünce balonunda kapı, yol, bayrak kutuları oklarla bağlı; Zeynep konuşuyor.",
 "V03": "Okul bahçesinde Can, Elif'e mikrofon uzatıyor; arkada bayrak direği ve okul; Elif'in balonunda koro ve nota.",
 "V04": "Dört numaralı kare: 1 balonda bayraktan futbol topuna ok; 2 balonda saat; 3 üç nokta; 4 hız çizgileri.",
 "V05": "Çizgi grafik: bir öğrencinin 1 dakikalık hazırlıksız konuşmalarındaki duraksama sayısı: 1. hafta 9, 2. hafta 7, 3. hafta 4, 4. hafta 2.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
CK = "Görselde öğretmen sınıfta bir konu çarkı çevirmiştir. Çarkın dilimlerinde bayrak, at, kağnı, madalya, okul ve kitap simgeleri vardır. Çarkın üstündeki ok bayrak diliminde durmuştur. Tahtaya çağrılan Emre şaşkındır; başının yanında bir soru işareti vardır.\n\n"
KS = "Görselde bir kum saati ve 1 dakikayı gösteren bir kronometre vardır. Zeynep'e hazırlıksız konuşması için bir konu verilmiştir. Zeynep'in düşünce balonunda oklarla bağlanmış üç kutu vardır: kapı (giriş), yol (gelişme) ve bayrak (sonuç). Ardından Zeynep konuşmaya başlamıştır.\n\n"
MK = "Görselde 29 Ekim törenden sonra okul bahçesinde okul gazetesinin muhabiri Can, Elif'e mikrofon uzatıp \"Tören hakkında neler hissettin?\" diye sormuştur. Arkada bayrak direği ve süslenmiş okul binası vardır. Elif'in düşünce balonunda tören sırasında şarkı söyleyen koro ve bir müzik notası vardır.\n\n"
SR = "Görselde hazırlıksız konuşmada sık görülen dört sorun numaralandırılmıştır: 1. karedeki öğrencinin konuşma balonunda bayraktan futbol topuna giden bir ok vardır. 2. karedeki öğrencinin balonunda yalnızca bir saat vardır. 3. karedeki öğrencinin yanında art arda üç nokta (\"ııı… şey…\") vardır. 4. karedeki öğrencinin yanında hız çizgileri vardır.\n\n"
G1 = "Grafikte, hazırlıksız konuşma çalışmaları yapan Selin'in dört hafta boyunca 1 dakikalık konuşmalarındaki duraksama sayısı verilmiştir."
S = []
S.append(Q("K", ["görselli", "konu çarkı", "durum"], "resim", R + CK + "<b>Emre'nin içinde bulunduğu konuşma durumu hangisidir?</b>",
  ["Önceden hazırlanmadan, anında verilen bir konuda konuşma", "Haftalarca hazırlandığı bir sunum", "Karşıt görüşlerin savunulduğu bir münazara", "Yazılı bir metni okuma"], "A", "Hazırlıksız konuşma anlık verilen konuda yapılır.", "Konu çarkla rastgele belirlenmiş, Emre şaşkındır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hazırlık yoktur.", "C": "Karıştırılan kavram: tek konuşmacı vardır.", "D": "Karıştırılan kavram: okuma değildir."}, beceri="durumu belirleme", mantik="K2 durum", **V("V01")))
S.append(Q("O", ["görselli", "konu çarkı", "uygulama"], "resim", R + CK + "<b>Emre'nin konuşmasına başlarken söyleyebileceği en uygun cümle hangisidir?</b>",
  ["\"Bayrağımız, bağımsızlığımızın ve birliğimizin simgesidir; size bayrağın benim için ne ifade ettiğini anlatacağım.\"", "\"Benim en sevdiğim hayvan attır.\"", "\"Bu konuyu hiç bilmiyorum, konuşmayacağım.\"", "\"Dün akşam bir film izledim.\""], "A", "Hazırlıksız konuşmada da konu açıkça tanıtılır.", "Ok bayrak dilimindedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başka dilimdir.", "C": "Ters ilişki: konuşmaktan kaçınmaktır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="konuya uygun giriş", mantik="K7 uygulama", **V("V01")))
S.append(Q("Z", ["görselli", "konu çarkı", "öneri"], "resim", R + CK + "<b>Emre'nin şaşkınlığını yenmesi için ilk yapması gereken hangisidir?</b>",
  ["Kısa bir an derin nefes alıp konuyla ilgili bildiklerini hatırlamak", "Hemen sınıftan çıkmak", "Konuyu değiştirmek için arkadaşlarına şaka yapmak", "Öğretmene başka bir konu vermesi için ısrar etmek"], "A", "Hazırlıksız konuşmada sakin kalıp ön bilgi hatırlanır.", "Kısa düşünme anı düşünceyi toparlar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuşma yapılmaz.", "C": "Ters ilişki: konudan kaçmaktır.", "D": "Ters ilişki: duruma uyulmaz."}, beceri="kaygıyı yönetme", mantik="K7b öneri", **V("V01")))
S.append(Q("K", ["görselli", "hızlı plan", "yapı"], "resim", R + KS + "<b>Zeynep'in düşünce balonundaki üç kutu neyi gösterir?</b>",
  ["Konuşmaya başlamadan önce giriş, gelişme ve sonuçtan oluşan hızlı bir plan yaptığını", "Konuşmasının üç dakika süreceğini", "Üç farklı konu seçtiğini", "Konuşmasını yazıya geçirdiğini"], "A", "Hazırlıksız konuşmada zihinde hızlı plan yapılır.", "Kapı, yol, bayrak bölümleri gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: süre 1 dakikadır.", "C": "Ters ilişki: tek konunun bölümleridir.", "D": "Ters ilişki: zihinde planlanmıştır."}, beceri="hızlı plan", mantik="Tip2 plan", **V("V02")))
S.append(Q("O", ["görselli", "hızlı plan", "süre"], "resim", R + KS + "<b>Kronometrenin 1 dakikayı göstermesi Zeynep'in konuşmasını nasıl etkilemelidir?</b>",
  ["Her bölümü kısa tutup en önemli düşüncelere odaklanmalıdır.", "Olabildiğince çok ayrıntı vermelidir.", "Yalnızca girişi yapıp konuşmayı bitirmelidir.", "Süreyi önemsemeden konuşmalıdır."], "A", "Hazırlıksız konuşma kısa ve öz olmalıdır.", "Süre kısa olduğu için ana düşünceler seçilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süre yetmez.", "C": "Aşırı daraltma: konuşma eksik kalır.", "D": "Ters ilişki: süreye uyulmalıdır."}, beceri="süreye uyum", mantik="K6 süre", **V("V02")))
S.append(Q("Z", ["görselli", "röportaj", "uygun cevap"], "resim", R + MK + "<b>Elif'in düşünce balonundaki anıya dayanarak vereceği en uygun cevap hangisidir?</b>",
  ["\"Koro İzmir Marşı'nı söylerken bütün okul hep bir ağızdan eşlik etti; o an gözlerim doldu, çok gururlandım.\"", "\"Bilmiyorum.\"", "\"Tören çok uzundu, hiç dinlemedim.\"", "\"Yarın matematik sınavımız var.\""], "A", "Hazırlıksız cevapta yaşantı ve duygu kısa ve net aktarılır.", "Balon koro ve müziği gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: cevap verilmemiştir.", "C": "Ters ilişki: balonla çelişir.", "D": "Doğru ama ilgisiz: soruyla ilgisizdir."}, beceri="hazırlıksız cevap", mantik="K11 cevap", **V("V03")))
S.append(Q("K", ["görselli", "röportaj", "kaynak"], "resim", R + MK + "<b>Elif'in hazırlıksız cevabını kolaylaştıran en önemli etken nedir?</b>",
  ["Soruyla ilgili olayı az önce kendisinin yaşamış olması", "Sorunun önceden kendisine verilmiş olması", "Cevabını yazıp ezberlemiş olması", "Mikrofonun büyük olması"], "A", "Yaşantılar hazırlıksız konuşmanın kaynağıdır.", "Tören yeni bitmiştir; anılar tazedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hazırlıksızdır.", "C": "Ters ilişki: ezber yoktur.", "D": "Doğru ama ilgisiz: etken değildir."}, beceri="hazırlıksız konuşmanın kaynağı", mantik="K4 kaynak", **V("V03")))
S.append(Q("O", ["görselli", "sorunlar", "eşleştirme"], "resim", R + SR + "<b>Karelerde gösterilen sorunlar sırasıyla hangisinde doğru adlandırılmıştır?</b>",
  ["1 konudan sapma, 2 uzun duraklama, 3 dolgu sesleri, 4 çok hızlı konuşma", "1 uzun duraklama, 2 konudan sapma, 3 çok hızlı konuşma, 4 dolgu sesleri", "1 konudan sapma, 2 dolgu sesleri, 3 uzun duraklama, 4 çok hızlı konuşma", "1 çok hızlı konuşma, 2 uzun duraklama, 3 dolgu sesleri, 4 konudan sapma"], "A", "Sorunlar görsel ipuçlarıyla belirlenir.", "Ok sapma, saat duraklama, üç nokta dolgu, hız çizgisi hızdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: hepsi karışmıştır.", "C": "Karıştırılan kavram: 2 ile 3 karışmıştır.", "D": "Karıştırılan kavram: 1 ile 4 karışmıştır."}, beceri="sorunları adlandırma", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "sorunlar", "çözüm"], "resim", R + SR + "<b>3. karedeki sorunu yaşayan öğrenciye verilebilecek en uygun öneri hangisidir?</b>",
  ["Düşünmek için \"ııı\" demek yerine kısa bir sessizlik bırakmak", "Daha da hızlı konuşmak", "Konuyu değiştirmek", "Konuşmayı hemen bitirmek"], "A", "Dolgu sesleri bilinçli duraklamayla azaltılır.", "Kısa sessizlik, dolgu sesinden iyidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 4. karenin sorunudur.", "C": "Karıştırılan kavram: 1. karenin sorunudur.", "D": "Ters ilişki: sorun çözülmez."}, beceri="soruna çözüm", mantik="K9 çözüm", **V("V04")))
S.append(Q("K", ["görselli", "sorunlar", "neden"], "resim", R + SR + "<b>1. karedeki sorunun dinleyiciler üzerindeki etkisi en çok nedir?</b>",
  ["Konuşmanın ana düşüncesini takip etmekte zorlanmaları", "Konuşmayı daha iyi anlamaları", "Konuşmanın daha kısa sürmesi", "Konuşmacının sesini duyamamaları"], "A", "Konudan sapma anlamayı zorlaştırır.", "Bayraktan futbola geçiş konuyu dağıtır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlamayı zorlaştırır.", "C": "Doğru ama ilgisiz: süreyle ilgisizdir.", "D": "Karıştırılan kavram: ses sorunudur."}, beceri="sorunun etkisi", mantik="K4b etki", **V("V04")))
S.append(Q("O", ["grafikli", "gelişim", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre Selin'in duraksama sayısı en çok hangi iki hafta arasında azalmıştır?</b>",
  ["2. ve 3. hafta arasında", "1. ve 2. hafta arasında", "3. ve 4. hafta arasında", "1. ve 4. hafta arasında"], "A", "Ardışık haftalar arasındaki azalma karşılaştırılır.", "9→7: 2; 7→4: 3; 4→2: 2.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: azalma 2'dir.", "C": "İşlem hatası: azalma 2'dir.", "D": "Karıştırılan kavram: ardışık değildir."}, beceri="grafik okuma", mantik="K15 hesap", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "gelişim", "öncüllü"], "grafik", G1 + "\n\nI. Selin'in duraksama sayısı her hafta azalmıştır.\nII. 4. haftadaki duraksama sayısı 1. haftadakinin yarısından azdır.\nIII. Selin 3. haftada hiç duraksamamıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "9-7-4-2 azalış (I); 2 < 4,5 (II); 3. hafta 4 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("K", ["grafikli", "gelişim", "sonuç"], "grafik", G1 + "\n\n<b>Grafikten çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Düzenli çalışma ile hazırlıksız konuşmada akıcılık gelişebilir.", "Hazırlıksız konuşma becerisi hiç gelişmez.", "Selin'in konuşma süresi her hafta kısalmıştır.", "Selin 4. haftada hazırlıklı konuşmuştur."], "A", "Sonuç verinin bütününden çıkarılır.", "Duraksamalar düzenli azalmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gelişme vardır.", "C": "Doğru ama ilgisiz: süre hep 1 dakikadır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="veriden sonuç", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul gezisinde müze rehberi, öğrencilere birden \"Aranızda bu müzedeki eserlerden birini arkadaşlarına tanıtmak isteyen var mı?\" diye sormuştur. Kaan söz almış; önce gördüğü kağnıyı göstermiş, kağnının cepheye nasıl cephane taşıdığını anlatmış, kendi dedesinin köyündeki eski kağnıyla bir karşılaştırma yapmış ve \"Bu kağnı bize, kazanılan zaferde herkesin emeği olduğunu hatırlatıyor.\" diyerek sözünü bitirmiştir.\n\n<b>Kaan'ın hazırlıksız konuşmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Konuyu hemen belirlemiş, gözlemini ve kendi yaşantısını kullanarak giriş-gelişme-sonuç düzeninde konuşmuş ve anlamlı bir sonuçla bitirmiştir.", "Konuşmasında hiçbir plan izlememiş, konudan sapmış ve sonuçsuz bırakmıştır.", "Konuşmasını önceden yazıp ezberlediği için hazırlıklı bir konuşma yapmıştır.", "Yalnızca dedesinin köyünü anlatmış, müzedeki eserden hiç söz etmemiştir."], "A", "Hazırlıksız konuşmada da düzen ve ana düşünce korunur.", "Kaan gözlem, yaşantı ve sonuç cümlesini kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: düzenli konuşmuştur.", "C": "Ters ilişki: soru anlık sorulmuştur.", "D": "Ters ilişki: kağnıyı anlatmıştır."}, beceri="hazırlıksız konuşmayı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Hazırlıksız konuşmalarda konuşmacı önceden plan yapamadığı için konuya ilişkin ---- yararlanır ve düşüncelerini zihninde kısa sürede düzenler.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["bilgi ve deneyimlerinden", "yazılı notlarından", "hazırladığı slaytlardan", "ezberlediği metinden"], "A", "Hazırlıksız konuşmanın dayanağı ön bilgidir.", "Plan yapılamadığından not, slayt ya da ezber olmaz.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hazırlık gerektirir.", "C": "Ters ilişki: hazırlık gerektirir.", "D": "Ters ilişki: hazırlık gerektirir."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "hazırlıksız", "ayırt etme"], "metin", "<b>Aşağıdaki durumlardan hangisi hazırlıksız konuşmaya örnek <u>değildir</u>?</b>",
  ["Bir hafta önceden duyurulan şiir dinletisinde ezberlenmiş şiiri okumak", "Sokakta bir muhabirin ani sorusunu yanıtlamak", "Sınıfta öğretmenin birden sorduğu bir soruya düşüncesini söylemek", "Telefonda yolu soran birine adres tarif etmek"], "A", "Hazırlıksız konuşma önceden plan yapılmadan gerçekleşir.", "Duyurulmuş ve ezberlenmiş okuma hazırlıklıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlıktır.", "C": "Ters ilişki: anlıktır.", "D": "Ters ilişki: anlıktır."}, beceri="hazırlıksız olmayanı ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("O", ["metin", "hazırlıksız", "sıralama"], "metin", "I. Ana düşünceyi açık bir cümleyle söylemek\nII. Konuyu dinleyip kısa bir an düşünmek\nIII. Bir örnek ya da yaşantıyla düşünceyi desteklemek\nIV. Kısa bir sonuç cümlesiyle bitirmek\n\n<b>Hazırlıksız konuşmanın adımları doğru sırayla hangisidir?</b>",
  ["II - I - III - IV", "I - II - III - IV", "II - III - I - IV", "IV - II - I - III"], "A", "Hazırlıksız konuşmada da kısa plan izlenir.", "Düşün, söyle, destekle, bitir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önce düşünülür.", "C": "Karıştırılan kavram: ana düşünce örnekten önce gelir.", "D": "Ters ilişki: sonuç sondadır."}, beceri="adım sıralama", mantik="K10 sıralama", sabit_sira=True))
S.append(Q("Z", ["metin", "hazırlıksız", "değerlendirme"], "metin", "Doğum günü kutlamasında Damla'dan birden bir konuşma yapması istenmiştir. Damla \"Ben şey… yani… bilmiyorum ki… şey işte… teşekkürler.\" demiştir.\n\n<b>Damla'nın konuşmasındaki en belirgin sorun hangisidir?</b>",
  ["Dolgu sözcükleri kullanması ve düşüncesini toparlayamaması", "Çok uzun konuşması", "Konudan sapıp başka bir konuya geçmesi", "Çok yüksek sesle konuşması"], "A", "Hazırlıksız konuşmada dolgu sözcükleri akıcılığı bozar.", "\"şey, yani, işte\" dolgu sözcükleridir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çok kısadır.", "C": "Doğru ama ilgisiz: sapma yoktur.", "D": "Doğru ama ilgisiz: ses bilgisi yoktur."}, beceri="sorunu belirleme", mantik="K3 sorun"))
S.append(Q("K", ["metin", "hazırlıksız", "düzeltme"], "metin", "Damla'nın doğum günü konuşmasını düzeltmek için şu öneriler yapılmıştır.\n\n<b>Bu önerilerden hangisi Damla'nın hazırlıksız konuşmasını geliştirmek için en uygundur?</b>",
  ["\"Önce bir an durup en önemli duygunu belirle, sonra kısa ve net cümlelerle söyle.\"", "\"Bir dahaki sefere konuşmayı reddet.\"", "\"Daha çok 'şey' diyerek zaman kazan.\"", "\"Konuşmanı yazıp ezberlemeden asla konuşma.\""], "A", "Hazırlıksız konuşmada kısa düşünme anı ve net ifade gerekir.", "Duygu belirlenip açık söylenmelidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: beceri gelişmez.", "C": "Ters ilişki: sorunu artırır.", "D": "Ters ilişki: hazırlıksız konuşmada mümkün değildir."}, beceri="geliştirme önerisi", mantik="K13 öneri"))
S.append(Q("O", ["metin", "hazırlıksız", "çıkarım"], "metin", "Öğretmen: \"Hazırlıksız konuşma becerisi, günlük hayatta en sık kullandığımız konuşma becerisidir.\"\n\n<b>Öğretmenin bu sözünün en güçlü gerekçesi hangisidir?</b>",
  ["Günlük hayattaki konuşmaların çoğunun önceden planlanmadan, anlık olarak yapılması", "Hazırlıksız konuşmanın hiç kuralının olmaması", "Hazırlıklı konuşmaların yasak olması", "Hazırlıksız konuşmanın yalnızca okulda yapılması"], "A", "Gerekçe, durumun gerçek nedenini vermelidir.", "Selamlaşma, soru-cevap, tarif gibi konuşmalar anlıktır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kuralları vardır.", "C": "Ters ilişki: yasak değildir.", "D": "Ters ilişki: her yerde yapılır."}, beceri="gerekçe çıkarma", mantik="K5 gerekçe"))
O = []
O.append(M("K", "resim", R + CK.strip(),
  [("a", "Emre'nin konuşacağı konuyu ve bu konuşmanın türünü yazınız.", "Konu: bayrak · Tür: hazırlıksız konuşma", 6),
   ("b", "Emre'nin konuşmasına başlayabileceği bir giriş cümlesi yazınız.", "Örnek: \"Bayrağımız, bağımsızlığımızın simgesidir; bana ne ifade ettiğini anlatmak istiyorum.\"", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Konu belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + KS.strip(),
  [("a", "Zeynep'in düşünce balonundaki üç kutunun neyi gösterdiğini yazınız.", "Giriş (kapı), gelişme (yol), sonuç (bayrak): konuşmanın hızlı planı", 6),
   ("b", "Hazırlıksız konuşmada hızlı plan yapmanın yararını açıklayınız.", "Düşünceler düzenli sıralanır, konudan sapılmaz, süre iyi kullanılır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Plan yorumlanamamış.", **W("V02")))
O.append(M("O", "resim", R + SR.strip(),
  [("a", "Dört karedeki sorunları adlandırınız.", "1 konudan sapma · 2 uzun duraklama · 3 dolgu sesleri · 4 çok hızlı konuşma", 6),
   ("b", "Bu sorunlardan ikisi için birer çözüm önerisi yazınız.", "Örnek: Sapma için ana düşünceyi akılda tutmak · hız için cümle aralarında kısa duraklamalar yapmak", 6)],
  "a ve b doğru: 12 puan.", "a'da her sorun 1,5; b'de her öneri 3.", "Sorunlar belirlenememiş.", **W("V04")))
O.append(M("Z", "grafik", G1,
  [("a", "1. ve 4. haftadaki duraksama sayılarını ve aradaki farkı yazınız.", "1. hafta 9, 4. hafta 2; fark 7", 5),
   ("b", "Selin'in gelişimini sağlamış olabilecek iki çalışmayı yazınız.", "Örnek: Her gün bir dakikalık konuşma alıştırması yapmak · kendi konuşmasını kaydedip dinlemek", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her çalışma 3.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "Okulunuzun 29 Ekim töreninden sonra yerel bir televizyon muhabirinin size mikrofon uzatıp \"Cumhuriyet senin için ne ifade ediyor?\" diye sorduğunu düşününüz. Bu soruya hazırlıksız olarak vereceğiniz cevabı yazınız. Cevabınızda kısa bir giriş, düşüncenizi destekleyen bir yaşantı ya da örnek ve etkili bir sonuç cümlesi bulunsun; dolgu sözcükleri kullanmayınız. Ardından hazırlıksız konuşurken sakin kalmak için neler yapacağınızı iki cümleyle açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Giriş 8; ana düşünce 10; yaşantı/örnek 10; sonuç cümlesi 8; dolgu sözcüğü olmaması 4; sakin kalma açıklaması 8; yazım-noktalama ve uzunluk 5.", "Cevap yazılmamış.",
  puan=53, beklenen="Giriş, ana düşünce, destekleyici yaşantı ve sonuç içeren hazırlıksız cevap ile sakin kalma yollarını açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K8", "Hazırlıksız Konuşma", S, O, kok)
