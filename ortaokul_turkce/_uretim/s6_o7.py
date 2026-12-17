"""6 · T.O.6.7 · Görselle iletilen anlamı belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.7"; MET = "Görselle iletilen anlamı belirleyebilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · görselle iletilen anlam"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.7/"
ETIKETLI = {"V07": None}
TARIF = {
 "V01": "Üç sütunlu bilgi grafiği, sütunların üstünde boş ad kutuları; soldan sağa 1. sütun piramit, palmiye, güneş, nehir; 2. sütun yel değirmeni, portakal ağacı, gitar; 3. sütun kuzey ışıkları ve kar tanesi, fiyort, yük gemisi.",
 "V02": "Afiş: dünya küresinin altında el ele tutuşmuş altı çocuk; kürede iglo, yel değirmeni ve piramit simgeleri.",
 "V03": "Karikatür: kayığın içindeki sandalyede kitap okuyan Elif; açık kitaptan yükselen renkli bir yol üzerinde piramit, yel değirmeni ve iglo; altında su.",
 "V04": "Harita: ortada bir okul binası; dört işaretten okula kesikli oklar: kuzeyde kızak, doğuda kayık, batıda dağ, güneyde yürüyerek giden çocuk.",
 "V05": "Sütun grafik: 21 Aralık'ta gün ışığı süresi (saat): Kahire 10,3; Madrid 9,3; Ankara 9,4; Tromsø 0.",
 "V06": "Kırmızı çerçeveli üçgen uyarı levhası; içinde çatlamış buz ve suya düşen insan silueti; levha donmuş göl kenarında; yanında köpek ve kızak.",
 "V07": "Üç karelik çizgi roman, kareler numaralı: 1. karede karda Ali titriyor; 2. karede Can, Ali'ye kırmızı atkısını uzatıyor; 3. karede ikisi iglonun önünde oturmuş, aralarında ateşte balık pişiyor.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
G1 = "Grafikte 21 Aralık günü dört şehirde gün ışığının sürdüğü süre (saat) verilmiştir. Tromsø, Norveç'in kuzeyinde bir şehirdir."
S = []
S.append(Q("K", ["görselli", "bilgi grafiği", "eşleştirme"], "resim", R + "Sütunlar soldan sağa 1, 2 ve 3 olarak numaralandırılmıştır.\n\n<b>Bilgi grafiğindeki sütunların ait olduğu ülkelerin doğru eşleştirilmesi hangisidir?</b>",
  ["1: Mısır · 2: İspanya · 3: Norveç", "1: İspanya · 2: Mısır · 3: Norveç", "1: Mısır · 2: Norveç · 3: İspanya", "1: Norveç · 2: İspanya · 3: Mısır"], "A", "Bilgi grafiklerinde simgeler, anlatılan yerin özelliklerini gösterir.", "Piramit ve nehir Mısır'ı, yel değirmeni ve gitar İspanya'yı, kuzey ışıkları ve fiyort Norveç'i gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1 ile 2 karışmıştır.", "C": "Karıştırılan kavram: 2 ile 3 karışmıştır.", "D": "Karıştırılan kavram: 1 ile 3 karışmıştır."}, beceri="simge-ülke eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "bilgi grafiği", "çıkarım"], "resim", R + "<b>Bilgi grafiğinden aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
  ["Ülkelerin iklimi ve doğası, insanların yaşayışını ve simgelerini etkiler.", "Üç ülkenin de iklimi aynıdır.", "Bütün ülkelerde ulaşım yalnızca gemiyle yapılır.", "Ülkelerin hepsinde kar yağmaz."], "A", "Görseldeki ayrıntılardan genel bir yargıya ulaşılır.", "Sıcak ülkede palmiye ve güneş, soğuk ülkede kar ve kuzey ışıkları vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: iklimler farklıdır.", "C": "Aşırı genelleme: gemi yalnız 3. sütundadır.", "D": "Grafik okuma hatası: 3. sütunda kar vardır."}, beceri="genel yargı", mantik="K4 çıkarım", **V("V01")))
S.append(Q("K", ["görselli", "afiş", "ileti"], "resim", R + "<b>Afişin vermek istediği ileti en uygun biçimde hangisidir?</b>",
  ["Farklı kültürlerden insanlar dostluk ve kardeşlik içinde bir arada yaşayabilir.", "Dünyanın en kalabalık ülkeleri bu çocukların ülkeleridir.", "Çocuklar yalnızca kendi ülkelerinde oyun oynamalıdır.", "Dünya, buzullar yüzünden giderek küçülmektedir."], "A", "Afişlerde simgeler ve düzen tek bir iletiyi destekler.", "El ele tutuşan çocuklar ve farklı kültür simgeleri kardeşliği anlatır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: nüfus bilgisi yoktur.", "C": "Ters ilişki: el ele tutuşma birliği gösterir.", "D": "Karıştırılan kavram: görselde böyle bir ipucu yoktur."}, beceri="afiş iletisi", mantik="K2 belirleme", **V("V02")))
S.append(Q("O", ["görselli", "afiş", "slogan"], "resim", R + "<b>Bu afişin altına yazılabilecek en uygun slogan hangisidir?</b>",
  ["\"Renklerimiz farklı, dünyamız ortak!\"", "\"Kutuplarda hayat zordur!\"", "\"Piramitleri görmeden ölme!\"", "\"Yel değirmenleri enerji üretir!\""], "A", "Slogan, görselin ana iletisini kısa ve etkili biçimde verir.", "Görsel, farklılıkların ortak dünyada buluşmasını anlatır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek bir ayrıntıya odaklanır.", "C": "Eksik adım: tek bir ayrıntıya odaklanır.", "D": "Doğru ama ilgisiz: bilgi cümlesidir."}, beceri="slogan seçme", mantik="K13 içerik üretme", **V("V02")))
S.append(Q("Z", ["görselli", "karikatür", "mecaz"], "resim", R + "<b>Karikatürde Elif'in kitaptan çıkan yolun üzerindeki yapılara bakarken bir kayıkta oturması neyi anlatmaktadır?</b>",
  ["Okumanın insanı hayal yoluyla farklı ülkelere ve kültürlere götürdüğünü", "Elif'in kitabı okurken suya düştüğünü", "Kitapların su geçirmez olması gerektiğini", "Elif'in gerçekten bir gezi yaptığını"], "A", "Karikatürde abartılı ögeler mecaz anlam taşır.", "Kayık yolculuğu, kitaptan çıkan dünya yapıları ise kitabın götürdüğü yerleri simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam sanılmıştır.", "C": "Doğru ama ilgisiz: ileti değildir.", "D": "Karıştırılan kavram: mecaz gerçek sanılmıştır."}, beceri="karikatür iletisi", mantik="K7b mecaz", **V("V03")))
S.append(Q("O", ["görselli", "karikatür", "olumsuz"], "resim", R + "<b>Bu karikatür için aşağıdakilerden hangisi söylenemez?</b>",
  ["Kitap okumanın zararlarını eleştirmektedir.", "Hayal gücüne vurgu yapmaktadır.", "Farklı kültürlere ait simgeler kullanmaktadır.", "Okumayı bir yolculuğa benzetmektedir."], "A", "Karikatürün iletisi ayrıntılarla tutarlı biçimde belirlenir.", "Karikatür okumayı olumlu bir yolculuk olarak anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: söylenebilir.", "C": "Ters ilişki: söylenebilir.", "D": "Ters ilişki: söylenebilir."}, beceri="olumsuz yargı", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "harita", "bilgi"], "resim", R + "<b>Haritada okula giden yollarla ilgili hangisi söylenebilir?</b>",
  ["Dünyanın farklı yerlerindeki çocuklar okula farklı yollarla ulaşmaktadır.", "Bütün çocuklar okula servisle gitmektedir.", "Haritadaki çocukların hepsi aynı ülkede yaşamaktadır.", "Okul, haritanın en kuzeyindedir."], "A", "Haritadaki simgeler bilgi verir.", "Kızak, kayık, dağ yolu ve yürüyen çocuk farklı ulaşım yollarıdır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: servis yoktur.", "C": "Ters ilişki: işaretler farklı kıtalardadır.", "D": "Grafik okuma hatası: okul ortadadır."}, beceri="harita okuma", mantik="K4c görsel ipucu", **V("V04")))
S.append(Q("Z", ["görselli", "harita", "uyum"], "resim", R + "<b>Haritadaki kızak simgesinin en kuzeydeki işaretin yanında bulunmasının nedeni hangisidir?</b>",
  ["Kuzeydeki karlı bölgelerde kızağın ulaşım aracı olarak kullanılması", "Kızağın en hızlı ulaşım aracı olması", "Okula en yakın yerin kuzey olması", "Kuzeyde hiç yol bulunmaması"], "A", "Görseldeki ayrıntılar, gerçek yaşamla ilişkilendirilerek yorumlanır.", "Kuzey kutup bölgesi karlıdır; kızak kara uygundur.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: hız karşılaştırması yoktur.", "C": "Grafik okuma hatası: mesafe ipucu yoktur.", "D": "Aşırı genelleme: yol olmadığı söylenemez."}, beceri="neden-sonuç", mantik="K6 neden", **V("V04")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre 21 Aralık'ta gün ışığının en uzun sürdüğü şehir hangisidir?</b>",
  ["Kahire", "Madrid", "Ankara", "Tromsø"], "A", "En uzun sütun en büyük değeri gösterir.", "Kahire 10,3 saattir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 9,3'tür.", "C": "Grafik okuma hatası: 9,4'tür.", "D": "Ters ilişki: hiç gün ışığı yoktur."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Kahire'de gün ışığı, Madrid'dekinden kaç saat daha uzundur?</b>",
  ["1", "0,9", "1,1", "0,1"], "A", "İki değerin farkı alınır.", "10,3 - 9,3 = 1", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Kahire ile Ankara farkıdır.", "C": "Karıştırılan kavram: işlem hatasıdır.", "D": "Karıştırılan kavram: Ankara ile Madrid farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Ankara'da gün ışığı, Madrid'dekinden biraz daha uzundur.\nII. Tromsø'da 21 Aralık'ta Güneş hiç doğmaz.\nIII. Dört şehirde de gün ışığı 9 saatten uzundur.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "9,4 > 9,3 (I doğru). Tromsø 0 saat (II doğru). Tromsø 9'dan kısadır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "levha", "ileti"], "resim", R + "<b>Levhanın göl kenarındaki insanlara verdiği ileti hangisidir?</b>",
  ["Buz ince olabilir; buzun üzerine çıkmak tehlikelidir.", "Gölde balık tutmak serbesttir.", "Gölde yüzmek için uygun bir yer vardır.", "Kızakla buzun üzerinde yarışılabilir."], "A", "Uyarı levhaları kısa ve açık bir tehlike iletisi verir.", "Kırmızı üçgen tehlikeyi; çatlayan buz ve düşen insan, ince buzu gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: balık simgesi yoktur.", "C": "Ters ilişki: göl donmuştur, levha tehlike bildirir.", "D": "Ters ilişki: buza çıkmak tehlikelidir."}, beceri="levha iletisi", mantik="K11 kavram", **V("V06")))
S.append(Q("Z", ["görselli", "levha", "davranış"], "resim", R + "<b>Köpekli kızağıyla göle gelen bir kişinin levhaya göre en doğru davranışı hangisidir?</b>",
  ["Kızağı buzun üzerine sürmeyip gölün çevresinden dolaşmak", "Köpeği önden göndererek buzu denemek", "Buzun ortasına hızla geçmek", "Levhayı görmezden gelip yoluna devam etmek"], "A", "Görselden alınan ileti davranışa dönüştürülür.", "Levha buza çıkmanın tehlikeli olduğunu bildirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tehlike sürer.", "C": "Ters ilişki: tehlikeyi artırır.", "D": "Ters ilişki: uyarı yok sayılmıştır."}, beceri="iletiyi uygulama", mantik="K7 uygulama", **V("V06")))
S.append(Q("K", ["görselli", "çizgi roman", "ana fikir"], "resim", R + "<b>Çizgi romanın ana fikri en uygun biçimde hangisidir?</b>",
  ["Paylaşmak, farklı yerlerden insanları dost yapar.", "Kutuplarda yaşamak çok kolaydır.", "Kırmızı atkı en sıcak giysidir.", "Balık pişirmek zor bir iştir."], "A", "Çizgi romanda karelerin sırası ana fikri oluşturur.", "Can atkısını paylaşır; sonunda ikisi birlikte gülerek yemek yer.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Ali üşümektedir.", "C": "Doğru ama ilgisiz: ayrıntıdır.", "D": "Doğru ama ilgisiz: ayrıntıdır."}, beceri="ana fikir", mantik="K5 seçme", **V("V07")))
S.append(Q("O", ["görselli", "çizgi roman", "kare"], "resim", R + "<b>Çizgi romanda olayın dönüm noktası hangi karededir ve gerekçesi nedir?</b>",
  ["2. kare; Can'ın atkısını uzatmasıyla Ali'nin sorunu çözülmeye başlar.", "1. kare; Ali'nin üşüdüğü görülür.", "3. kare; iki arkadaş yemek yer.", "1. kare; kar yağmaktadır."], "A", "Dönüm noktası, durumun değiştiği andır.", "1. karede sorun, 2. karede çözüm, 3. karede sonuç vardır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sorunun tanıtıldığı karedir.", "C": "Eksik adım: sonuç karesidir.", "D": "Eksik adım: ortam bilgisidir."}, beceri="olay yapısı", mantik="K8 yapı", **V("V07")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir dergide \"Farklı Dünyalar\" sayfası hazırlanacak. Sayfada Norveç'teki kutup gecesini anlatan bir yazı yer alacak ve yazıya bir görsel eklenecek.\n\n<b>Hangi görsel seçimi yazının iletisini en iyi destekler?</b>",
  ["Karanlık gökyüzünde parlayan kuzey ışıkları, karla kaplı evler ve sokak lambalarıyla aydınlatılmış yollarda okula giden çocukların resmi", "Güneşli bir sahilde dondurma yiyen çocukların renkli fotoğrafı", "Bir çöl kasabasında develerin su içtiği vahanın çizimi", "Tarihî bir saray bahçesinde açan laleleri gösteren bir afiş"], "A", "Görsel, metnin konusuyla ve iletisiyle uyumlu olmalıdır.", "Kutup gecesinde Güneş doğmaz; karanlık, kar ve kuzey ışıkları bunu anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güneşli sahil kutup gecesiyle çelişir.", "C": "Doğru ama ilgisiz: başka bir iklimdir.", "D": "Doğru ama ilgisiz: konuyla ilgisi yoktur."}, beceri="metin-görsel uyumu", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci, görsellerle ilgili şu yorumları yaptı:\n\nEge: \"Yağmurlu bir gökyüzü resmi, kasvetli bir duyguyu destekleyebilir.\"\nNil: \"Uyarı levhalarında kırmızı renk genellikle tehlikeyi bildirir.\"\nBerk: \"Bir afişteki ileti, yalnızca altındaki yazıdan anlaşılır; resimler iletiye katkı yapmaz.\"\nAda: \"Grafikler, sayısal bilgileri karşılaştırmayı kolaylaştırır.\"\n\n<b>Hangi öğrencinin yorumu <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Görseller iletinin taşıyıcısıdır.", "Berk görselin iletiye katkısını yok saymıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış yorum", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Defne şöyle diyor: \"Bir görseli anlamak için yalnızca en büyük nesneye bakmak yeterlidir.\"\n\n<b>Defne'nin düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Bir görseli anlamak için renkleri, simgeleri, ayrıntıları ve bunlar arasındaki ilişkiyi birlikte değerlendirmeliyim.\"", "\"Bir görseli anlamak için yalnızca renklerine bakmalıyım.\"", "\"Görseller anlam taşımaz, yalnızca süs içindir.\"", "\"Bir görseli anlamak için yalnızca başlığını okumalıyım.\""], "A", "Görsel anlam, ögelerin bütünüyle kurulur.", "A, bütüncül bakışı anlatır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek ögeye indirgenmiştir.", "C": "Ters ilişki: görseller anlam taşır.", "D": "Eksik adım: görsel ögeler yok sayılmıştır."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Karikatürlerde abartı, iletiyi güçlendirmek için kullanılır.\nII. Bilgi grafiklerinde simgeler, bilgiyi kısa yoldan aktarır.\nIII. Bir görselin iletisi, ayrıntılarından bağımsız olarak belirlenir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "İleti, ayrıntılar yorumlanarak belirlenir.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="görsel okuma bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "görsel türü"], "metin", "<b>Aşağıdaki iletilerden hangisini vermek için en uygun görsel türü <u>sütun grafiğidir</u>?</b>",
  ["Dört ülkenin yıllık yağış miktarlarını karşılaştırmak", "Bir masalın olaylarını sırayla anlatmak", "Yaya geçidinde dikkatli olunması gerektiğini bildirmek", "Bir ülkenin geleneksel kıyafetini tanıtmak"], "A", "Sütun grafikleri sayısal verileri karşılaştırır.", "Yağış miktarları sayısal veridir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: çizgi roman uygundur.", "C": "Karıştırılan kavram: levha uygundur.", "D": "Karıştırılan kavram: fotoğraf/resim uygundur."}, beceri="görsel türünü seçme", mantik="K10 ayırt etme", baglam=False))
O = []
O.append(M("K", "resim", R + "Görselde üç sütunlu bir bilgi grafiği vardır: 1. sütunda piramit, palmiye, güneş ve nehir; 2. sütunda yel değirmeni, portakal ağacı ve gitar; 3. sütunda kuzey ışıkları, kar tanesi, fiyort ve gemi.",
  [("a", "Her sütunun hangi ülkeyi anlattığını birer ipucuyla yazınız.", "1: Mısır (piramit) · 2: İspanya (yel değirmeni/gitar) · 3: Norveç (kuzey ışıkları/fiyort)", 6),
   ("b", "Bu görselden iklim ile yaşam arasındaki ilişkiye dair bir yargı çıkarınız.", "Örnek: İnsanların yaşayışı ve kültürel simgeleri, yaşadıkları yerin iklimine göre biçimlenir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her ülke 2; b 6 puan.", "Eşleştirme yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + "Görselde kitap okuyan Elif bir kayıkta oturuyor; kitaptan yükselen renkli bir yol üzerinde piramit, yel değirmeni ve iglo var.",
  [("a", "Karikatürdeki kayık ve kitaptan çıkan yolun neyi simgelediğini yazınız.", "Kayık yolculuğu; yol kitabın götürdüğü hayal dünyasını/ülkeleri simgeler.", 6),
   ("b", "Karikatürün iletisini bir cümleyle yazınız.", "Kitap okumak insanı hayal yoluyla farklı dünyalara götürür.", 6)],
  "a ve b doğru: 12 puan.", "a'da her simge 3; b 6 puan.", "Simge yorumlanamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "Gün ışığının en uzun ve en kısa olduğu şehirleri değerleriyle yazınız.", "En uzun: Kahire (10,3) · En kısa: Tromsø (0)", 6),
   ("b", "Tromsø'daki değeri, şehrin konumuyla ilişkilendirerek açıklayınız.", "Tromsø çok kuzeydedir; kışın kutup gecesi yaşanır, Güneş doğmaz.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + "Görselde üç karelik çizgi roman vardır: 1. karede Ali karda titriyor, 2. karede Can ona kırmızı atkısını uzatıyor, 3. karede ikisi iglonun önünde birlikte balık pişiriyor.",
  [("a", "Kareleri sorun, çözüm ve sonuç olarak adlandırınız.", "1. kare sorun · 2. kare çözüm · 3. kare sonuç", 5),
   ("b", "3. kare için bir konuşma balonu cümlesi yazınız; cümle çizgi romanın iletisini yansıtsın.", "Örnek: Paylaşınca hem ısındık hem de dost olduk!", 6)],
  "a ve b doğru: 11 puan.", "a'da sorun 2, çözüm 2, sonuç 1; b 6 puan.", "Kareler yorumlanamamış.", **W("V07")))
O.append(M("Z", "metin", "Okulunuzda \"Farklı Dünyalar Haftası\" düzenlenecek ve sizden etkinliğe bir afiş tasarlamanız isteniyor. Tasarlayacağınız afişi yazıyla anlatınız. Yazınız en az 8 cümleden oluşsun. Afişte hangi resimleri ve simgeleri kullanacağınızı, renkleri neden seçtiğinizi ve ögeleri afişte nasıl yerleştireceğinizi açıklayınız. Afişinizin vermek istediği iletiyi açıkça yazınız ve bu iletiyi destekleyen kısa bir slogan ekleyiniz. Son olarak afişinizi gören birinin hangi duyguyu yaşamasını istediğinizi belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Resim ve simgeler (en az üç) 12; renk seçimi ve gerekçesi 8; yerleşim 6; açık ileti 10; slogan 6; okurda uyandırılacak duygu 5; en az 8 cümle 3; yazım-noktalama 3.", "Yazı yazılmamış.",
  puan=53, beklenen="Farklı kültürleri yansıtan en az üç simge, gerekçeli renk seçimi ve yerleşim açıklaması içeren; açık bir iletisi, uygun bir sloganı ve hedeflenen duyguyu belirten en az 8 cümlelik afiş tasarım yazısı.", cevap_mm=130))
bitir(6, K, MET, H, "T6_O7", "Görselle İletilen Anlam", S, O, kok)
