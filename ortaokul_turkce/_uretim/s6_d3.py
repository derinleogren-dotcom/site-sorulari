"""6 · T.D.6.3 · Dinleyeceğinin/izleyeceğinin içeriğine yönelik tahminde bulunabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.3"; MET = "Dinleyeceğinin/izleyeceğinin içeriğine yönelik tahminde bulunabilme"
H = "1-2. Tema Dilimizin Zenginliği / Bağımsızlık Yolu · 6-9. hafta · dinleme öncesi tahmin"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.3/"
ETIKETLI = {"V02": None}
TARIF = {
 "V01": "Video kapak karesi: karlı yolda yük kağnısı ve yanında kahverengi at; tepede siperler ve dalgalanan Türk bayrağı; ortada oynat düğmesi; başlık şeridi boş.",
 "V02": "Üç numaralı video kapağı: 1 karlı yolda yüklü kağnı ve yanında yürüyen nine; 2 bayrak direği önünde hazır olda duran çocuklar; 3 kale önünde çadırlar ve atlar.",
 "V03": "Can ve Defne tablet başında; tablette kar içinde at ve bayrak; Can'ın düşünce balonunda at ve madalya, Defne'nin balonunda kağnı ve cephane sandığı.",
 "V04": "Okul panosunda tören afişi: büyük Türk bayrağı, boş takvim yaprağı, nota işaretleri, mikrofon, sıralanmış çocuk korosu.",
 "V05": "Eski radyo; üstünde iki düşünce balonu: solda ok-yay ve kalkan, sağda top ve bayrak; aralarında soldan sağa ok.",
 "V06": "Tahmin-doğrulama çizelgesi: sütunlar izlemeden önce ve izledikten sonra; satırlar at (✓ ✓), kağnı (✗ ✓), bayrak (✓ ✓), kar (✗ ✓).",
 "G01": "Sütun grafik: 6-B sınıfında izlemeden önce yapılan tahminlerin izledikten sonraki durumu: tamamen doğru 8, kısmen doğru 12, yanlış 6.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D3_G01.png", ["Tamamen doğru", "Kısmen doğru", "Yanlış"], [8, 12, 6], "Tahminlerin izledikten sonraki durumu", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
KP = "Görsel, sınıfta izlenecek bir videonun kapak karesidir. Başlık henüz yazılmamıştır.\n\n"
VK = "Üç video kapağı vardır: 1'de karlı yolda yüklü bir kağnı ve yanında yürüyen bir nine; 2'de bayrak direği önünde hazır olda duran çocuklar; 3'te bir kale önünde çadırlar ve atlar.\n\n"
CD = "Can ve Defne bir videoyu izlemeden önce tahmin yapmaktadır. Tabletteki kapakta kar içinde bir at ve bayrak vardır. Can'ın düşünce balonunda bir at ve madalya, Defne'nin balonunda bir kağnı ve cephane sandığı vardır.\n\n"
AF = "Okul panosundaki bir afişte büyük bir Türk bayrağı, tarihi boş bırakılmış bir takvim yaprağı, nota işaretleri, bir mikrofon ve sıralanmış çocuklardan oluşan bir koro vardır.\n\n"
RD = "Bir radyo programının duyuru görselinde radyonun üstünde iki balon vardır: soldaki balonda ok-yay ve kalkan, sağdaki balonda top ve bayrak; iki balon soldan sağa bir okla bağlanmıştır.\n\n"
CZ = "Çizelgede bir öğrencinin videoyu izlemeden önceki tahminleri ve izledikten sonraki durumu gösterilmiştir. Tik, öğenin videoda yer aldığını (tahminde ✓ beklediğini); çarpı, yer almayacağını düşündüğünü gösterir. Satırlar: at (önce ✓, sonra ✓), kağnı (önce ✗, sonra ✓), bayrak (önce ✓, sonra ✓), kar (önce ✗, sonra ✓).\n\n"
G1 = "Grafikte, 6-B sınıfındaki öğrencilerin bir belgeseli izlemeden önce yaptıkları tahminlerin izledikten sonraki durumu verilmiştir."
S = []
S.append(Q("K", ["görselli", "kapak", "tahmin"], "resim", R + KP + "<b>Bu videonun içeriğine yönelik en uygun tahmin hangisidir?</b>",
  ["Savaş yıllarında cepheye yardım taşınmasına katkı sağlayan bir atın hikâyesi", "Bir at yarışında birinci olan bir atın hikâyesi", "Karlı dağlarda kayak yapan çocukların hikâyesi", "Bir çiftlikte at yetiştiriciliğinin anlatıldığı bir belgesel"], "A", "Tahmin, kapaktaki ipuçlarına dayanmalıdır.", "Kağnı, siperler ve bayrak savaş yıllarını; at yardım taşıyan kafileyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yarış ipucu yoktur.", "C": "Doğru ama ilgisiz: yalnız kara dayanır.", "D": "Eksik adım: savaş ipuçları göz ardı edilmiştir."}, beceri="kapaktan tahmin", mantik="K4 çıkarım", **V("V01")))
S.append(Q("O", ["görselli", "kapak", "ipucu"], "resim", R + KP + "<b>Videonun savaş yıllarını anlattığını tahmin etmeyi en çok sağlayan ipuçları hangileridir?</b>",
  ["Tepedeki siperler ve bayrak", "Yağan kar ve beyaz yol", "Oynat düğmesi ve ilerleme çubuğu", "Atın rengi ve boyu"], "A", "Tahminde konuyu belirleyen ipuçları seçilir.", "Siperler savaşı, bayrak vatan konusunu gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: mevsimi gösterir.", "C": "Doğru ama ilgisiz: oynatıcı ögesidir.", "D": "Doğru ama ilgisiz: konuyu göstermez."}, beceri="ipucu seçme", mantik="K4c görsel ipucu", **V("V01")))
S.append(Q("O", ["görselli", "kapaklar", "eşleştirme"], "resim", R + VK + "I. \"Kağnılarla Cepheye Taşınan Umut\"\nII. \"Bayrağımıza Saygı\"\nIII. \"Malazgirt Öncesi Ordugâh\"\n\n<b>Başlıklar, içeriği en iyi tahmin ettiren kapaklarla eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-1, II-2, III-3", "I-2, II-1, III-3", "I-3, II-2, III-1", "I-1, II-3, III-2"], "A", "Başlık ve kapak ipuçları birlikte değerlendirilir.", "Kağnı 1'de, bayrak töreni 2'de, kale ve çadırlar 3'tedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: I ve III yer değiştirmiştir.", "D": "Karıştırılan kavram: II ve III yer değiştirmiştir."}, beceri="başlık-kapak eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V02")))
S.append(Q("Z", ["görselli", "kapaklar", "belirleme"], "resim", R + VK + "<b>Kurtuluş Savaşı'nda cepheye yardım taşıyan Anadolu kadınlarını anlatan bir videonun kapağı hangisi olabilir?</b>",
  ["1", "2", "3", "1 ve 3"], "A", "Kapak, içeriği yansıtmalıdır.", "1. kapakta karlı yolda yüklü kağnı ve nine vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tören konusudur.", "C": "Karıştırılan kavram: daha eski bir dönemdir.", "D": "Aşırı genelleme: 3 uygun değildir."}, beceri="içerik-kapak", mantik="K2 belirleme", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "tahmin", "karşılaştırma"], "resim", R + CD + "<b>Kapaktaki ipuçlarına göre hangi öğrencinin tahmini daha uygundur ve neden?</b>",
  ["Defne'nin; çünkü kar ve bayrak, savaş yıllarında cepheye yardım taşınmasını düşündürür.", "Can'ın; çünkü kapakta bir at vardır.", "Can'ın; çünkü madalya kapakta açıkça görülür.", "İkisininki de aynı ölçüde uygundur; çünkü ikisinde de at vardır."], "A", "Tahminler kapaktaki tüm ipuçlarıyla karşılaştırılır.", "Kapakta yarışı gösteren bir öge yoktur; kar ve bayrak cephe yolculuğunu düşündürür.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: diğer ipuçları dikkate alınmamıştır.", "C": "Ters ilişki: kapakta madalya yoktur.", "D": "Aşırı genelleme: tahminler eşit değildir."}, beceri="tahminleri karşılaştırma", mantik="Tip2 karşılaştırma", **V("V03")))
S.append(Q("O", ["görselli", "tahmin", "değerlendirme"], "resim", R + CD + "<b>Can'ın tahminiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Kapaktaki yalnızca bir ipucuna (ata) dayanmış, kar ve bayrak ipuçlarını dikkate almamıştır.", "Kapaktaki bütün ipuçlarını kullanmıştır.", "Hiçbir ipucuna dayanmamıştır.", "Videoyu izledikten sonra tahmin yapmıştır."], "A", "İyi bir tahmin birden çok ipucuna dayanır.", "Can'ın balonunda at ve madalya vardır; kar ve bayrak yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipuçları eksik kullanılmıştır.", "C": "Aşırı genelleme: at ipucunu kullanmıştır.", "D": "Ters ilişki: izlemeden önce yapmıştır."}, beceri="tahmini değerlendirme", mantik="K13b değerlendirme", **V("V03")))
S.append(Q("K", ["görselli", "afiş", "tahmin"], "resim", R + AF + "<b>Bu afiş, aşağıdakilerden hangisinin dinleneceği bir tören için hazırlanmış olabilir?</b>",
  ["İstiklal Marşı'nın koroyla seslendirilmesi", "Bir futbol maçının anlatımı", "Bir masalın sesli okunması", "Hava durumu haberleri"], "A", "Afişteki ipuçları dinlenecek içeriği tahmin ettirir.", "Bayrak, nota işaretleri ve koro, milli marşın seslendirileceğini düşündürür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Karıştırılan kavram: nota ve koro masalı göstermez.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="afişten tahmin", mantik="K6 tahmin gerekçesi", **V("V04")))
S.append(Q("Z", ["görselli", "afiş", "olumsuz"], "resim", R + AF + "<b>Afişteki ipuçlarına dayanarak aşağıdakilerden hangisi tahmin <u>edilemez</u>?</b>",
  ["Törende konuşmacının kim olacağı", "Törende müzik olacağı", "Bir koronun yer alacağı", "Törenin milli bir konuyla ilgili olacağı"], "A", "Tahmin yalnızca ipuçlarının desteklediği konularda yapılır.", "Afişte konuşmacıyla ilgili bir ipucu yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: nota işaretleri vardır.", "C": "Ters ilişki: koro vardır.", "D": "Ters ilişki: bayrak vardır."}, beceri="tahminin sınırı", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["görselli", "radyo", "tahmin"], "resim", R + RD + "<b>Bu radyo programının konusu en çok hangisi olabilir?</b>",
  ["Malazgirt'ten Büyük Taarruz'a uzanan zaferlerin anlatılması", "Radyonun icadının anlatılması", "Okçuluk sporunun kurallarının anlatılması", "Eski silahların nasıl yapıldığının anlatılması"], "A", "Simgeler ve ok, programın akışını tahmin ettirir.", "Ok-yay ve kalkan Malazgirt'i, top ve bayrak Büyük Taarruz'u düşündürür; ok bu iki dönemi bağlar.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: radyo yalnızca yayın aracıdır.", "C": "Eksik adım: yalnız bir balona dayanır.", "D": "Karıştırılan kavram: bayrak ve ok göz ardı edilmiştir."}, beceri="duyurudan tahmin", mantik="K10 konu tahmini", **V("V05")))
S.append(Q("K", ["görselli", "radyo", "uygulama"], "resim", R + RD + "<b>Duyurudaki iki balonu birbirine bağlayan ok, programın anlatımıyla ilgili hangi tahmini yapmayı sağlar?</b>",
  ["Olayların eski dönemden yeni döneme doğru anlatılacağı", "Programın çok kısa süreceği", "Programda yalnızca müzik çalınacağı", "Programın canlı olmayacağı"], "A", "Görseldeki yön işaretleri anlatım sırasını düşündürür.", "Ok, ok-yaydan topa doğru yani eskiden yeniye uzanır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreye dair ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="ipucunu kullanma", mantik="K7 uygulama", **V("V05")))
S.append(Q("O", ["görselli", "çizelge", "doğrulama"], "resim", R + CZ + "<b>Öğrencinin kaç tahmini izledikten sonra yanlış çıkmıştır?</b>",
  ["2", "1", "3", "4"], "A", "Önce ve sonra sütunları karşılaştırılır.", "Kağnı ve kar için önce ✗, sonra ✓ vardır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: biri sayılmamıştır.", "C": "İşlem hatası: fazla sayılmıştır.", "D": "Karıştırılan kavram: satır sayısıdır."}, beceri="çizelge okuma", mantik="K12b tablo", sabit_sira=True, **V("V06")))
S.append(Q("Z", ["görselli", "çizelge", "öncüllü"], "resim", R + CZ + "I. Öğrenci atın ve bayrağın videoda yer alacağını doğru tahmin etmiştir.\nII. Öğrenci videonun karlı bir ortamda geçeceğini tahmin edememiştir.\nIII. Öğrencinin bütün tahminleri doğru çıkmıştır.\n\n<b>Numaralanmış yargılardan hangileri çizelgeye göre doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar çizelgeyle sınanır.", "At ve bayrak ✓✓ (I); kar ✗✓ (II); kağnı ve kar yanlış (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="çizelge yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
S.append(Q("K", ["grafikli", "tahmin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok öğrencinin tahmini hangi durumdadır?</b>",
  ["Kısmen doğru", "Tamamen doğru", "Yanlış", "Hepsi eşit"], "A", "En uzun sütun okunur.", "Kısmen doğru 12'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 8'dir.", "C": "Ters ilişki: en azdır.", "D": "Ters ilişki: değerler farklıdır."}, beceri="grafik okuma", mantik="K12 grafik", sabit_sira=True, **V("G01")))
S.append(Q("O", ["grafikli", "tahmin", "hesap"], "grafik", G1 + "\n\n<b>Tahmini tamamen doğru çıkmayan öğrenci sayısı kaçtır?</b>",
  ["18", "12", "6", "26"], "A", "Tamamen doğru dışındakiler toplanır.", "12 + 6 = 18", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız kısmen doğrudur.", "C": "Eksik adım: yalnız yanlıştır.", "D": "Karıştırılan kavram: toplam öğrencidir."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Öğretmen, izlenecek belgeselin yalnızca adını söyler: \"Kağnı Kafilesinin Yolculuğu\". Ardından öğrencilerden izlemeden önce tahmin yapmalarını ister.\n\n<b>Aşağıdaki öğrenci tahminlerinden hangisi başlığa en çok dayanan ve izledikten sonra doğrulanabilecek bir tahmindir?</b>",
  ["\"Belgeselde, yük taşıyan kağnılardan oluşan bir kafilenin bir yerden başka bir yere yaptığı yolculuğun ve yolda karşılaştığı zorlukların anlatılacağını düşünüyorum.\"", "\"Belgeseli çok beğeneceğimi ve izledikten sonra arkadaşlarıma da önereceğimi, çünkü belgeselleri hep sevdiğimi düşünüyorum.\"", "\"Belgeselde, şehirdeki trafik sorununun ve toplu taşımanın geleceğinin tartışılacağını, uzmanların görüş bildireceğini düşünüyorum.\"", "\"Belgeselin bir saat süreceğini, ortasında bir ara verileceğini ve sonunda sınav yapılacağını düşünüyorum.\""], "A", "Tahmin içeriğe yönelik olmalı ve ipucuna dayanmalıdır.", "A, başlıktaki \"kağnı\", \"kafile\" ve \"yolculuk\" sözcüklerine dayanır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: içerik değil beğeni tahminidir.", "C": "Doğru ama ilgisiz: başlıkla ilgisizdir.", "D": "Karıştırılan kavram: içerik değil süre-düzen tahminidir."}, beceri="başlıktan tahmin", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Videoyu izledikten sonra tahminlerimi kontrol ettim; ---- .\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["bazıları doğru çıktı, yanlış çıkanların nedenini düşündüm", "videoyu hiç izlemediğim için bir şey söyleyemem", "tahmin yapmanın gereksiz olduğuna karar verdim", "videonun başlığını değiştirdim"], "A", "Tahminler dinleme sonrasında doğrulanır.", "Kontrol, doğru ve yanlış tahminleri ayırmayı gerektirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: video izlenmiştir.", "C": "Ters ilişki: tahminin işlevine aykırıdır.", "D": "Doğru ama ilgisiz: anlamsızdır."}, beceri="tahmini doğrulama", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "ipucu", "ayırt etme"], "metin", "I. Videonun başlığı\nII. Kapak karesindeki görüntüler\nIII. Videoyu yükleyen kişinin doğum yılı\nIV. Konuşmacının kim olduğu\n\n<b>Numaralanmış maddelerden hangisi izlenecek videonun içeriğini tahmin etmek için kullanılacak bir ipucu <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Tahmin ipuçları içerikle ilişkili olmalıdır.", "Yükleyenin doğum yılı içerik hakkında bilgi vermez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipucudur.", "C": "Ters ilişki: ipucudur.", "D": "Ters ilişki: ipucudur."}, beceri="ipucunu ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "tahmin", "işlev"], "metin", "<b>Dinlemeden/izlemeden önce içeriğe yönelik tahmin yapmanın dinleyiciye en önemli katkısı hangisidir?</b>",
  ["Dinleyicinin merakını artırır ve dikkatini içeriğe yöneltir.", "Dinlemeyi gereksiz kılar.", "Dinlenen metni kısaltır.", "Konuşmacının hızını düşürür."], "A", "Tahmin, dinlemeye hazırlıktır.", "Dinleyici tahminini doğrulamak için dikkatle dinler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinleme yine gereklidir.", "C": "Doğru ama ilgisiz: metni değiştirmez.", "D": "Doğru ama ilgisiz: konuşmacıyı etkilemez."}, beceri="tahminin işlevi", mantik="K11 kavram"))
S.append(Q("Z", ["metin", "süreç", "sıralama"], "metin", "I. Videoyu izlerken tahminlerle karşılaşılan bilgileri karşılaştırmak\nII. Başlık ve kapak görselindeki ipuçlarını incelemek\nIII. İzledikten sonra doğru ve yanlış tahminleri belirlemek\nIV. İpuçlarına dayanarak tahminleri not etmek\n\n<b>Tahmin sürecinin adımları doğru sırayla hangisinde verilmiştir?</b>",
  ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "I - II - IV - III"], "A", "Önce ipucu incelenir, sonra tahmin yazılır, dinlenir ve doğrulanır.", "İnceleme, not etme, karşılaştırma, doğrulama.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipucu incelenmeden tahmin yazılmaz.", "C": "Karıştırılan kavram: not etme izlemeden önce olur.", "D": "Ters ilişki: izleme en başta olamaz."}, beceri="süreci sıralama", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("O", ["metin", "başlık", "üretme"], "metin", "Sınıfta \"Cepheye Koşan At\" adlı bir hikâye dinlenecektir.\n\n<b>Bu başlığa dayanarak yapılan tahminlerden hangisi en uygundur?</b>",
  ["Bir atın, savaş zamanında cepheye ulaşmak için zorlu bir yolculuk yaptığı anlatılacaktır.", "Bir atın, at yarışında birinci olduğu anlatılacaktır.", "Bir atın, çiftlikte nasıl beslendiği anlatılacaktır.", "Bir çocuğun, ata binmeyi öğrendiği anlatılacaktır."], "A", "Tahmin başlıktaki sözcüklere dayanır.", "\"Cephe\" savaşı, \"koşan\" bir yolculuğu düşündürür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: koşmak yarış anlamında alınmıştır.", "C": "Doğru ama ilgisiz: cephe ipucu yok sayılmıştır.", "D": "Doğru ama ilgisiz: başlıkta yoktur."}, beceri="başlıktan tahmin", mantik="K13 içerik üretme"))
O = []
O.append(M("K", "resim", R + KP + "Görselde karlı yolda yük kağnısı ve yanında bir at, tepede siperler ve bayrak vardır.",
  [("a", "Kapaktaki üç ipucunu yazınız.", "Kağnı, siperler, bayrak (kar, at)", 6),
   ("b", "Bu ipuçlarına dayanarak videoya bir başlık öneriniz ve içeriğini bir cümleyle tahmin ediniz.", "Örnek: \"Cephenin Sadık Yoldaşı\" · Savaş yıllarında cepheye yardım taşıyan bir at anlatılacak.", 6)],
  "a ve b doğru: 12 puan.", "a'da her ipucu 2; b'de başlık 3, tahmin 3 puan.", "İpuçları belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + CD.strip(),
  [("a", "Kimin tahmininin kapağa daha uygun olduğunu yazınız.", "Defne'nin", 6),
   ("b", "Can'ın tahminini kapağa uygun hâle getirmesi için neyi dikkate alması gerektiğini yazınız.", "Kar ve bayrak ipuçlarını da dikkate almalı; savaş yıllarıyla ilişkilendirmelidir.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Değerlendirme yapılamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "Sınıfta kaç öğrencinin tahmin yaptığını işlemle gösteriniz.", "8 + 12 + 6 = 26", 6),
   ("b", "Tahmini yanlış çıkan öğrencilere bir öneri yazınız.", "Örnek: Başlık ve kapaktaki birden fazla ipucunu birlikte değerlendirmeliler.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + CZ.strip(),
  [("a", "Öğrencinin doğru ve yanlış çıkan tahminlerini yazınız.", "Doğru: at, bayrak · Yanlış: kağnı, kar", 5),
   ("b", "Tahmin-doğrulama çizelgesi kullanmanın dinleyiciye yararını yazınız.", "Dinlediğini tahminleriyle karşılaştırarak dikkatle dinlemesini ve kendini değerlendirmesini sağlar.", 6)],
  "a ve b doğru: 11 puan.", "a'da her grup 2,5; b 6 puan.", "Çizelge okunamamış.", **W("V06")))
O.append(M("Z", "metin", "\"Bağımsızlık Yolu\" temasında izleyeceğiniz bir belgeselin adının \"Bir Milletin Uyanışı\" olduğunu düşününüz. İzlemeden önce bu belgeselin içeriğine yönelik bir tahmin yazısı yazınız. Yazınızda başlıktaki ipuçlarını, belgeselde hangi olayların, kişilerin ve yerlerin yer alabileceğini ve tahminlerinizin gerekçelerini açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlıktaki ipuçlarını belirleme 10; olay tahmini 10; kişi ve yer tahmini 10; tahmin gerekçeleri 12; en az 8 cümle 4; yazım-noktalama 7.", "Yazı yazılmamış.",
  puan=53, beklenen="Başlıktaki ipuçlarına dayanan, olay, kişi ve yer tahminleri ile gerekçeleri içeren en az 8 cümlelik tahmin yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D3", "Dinleme Öncesi Tahmin", S, O, kok)
