"""6 · T.D.6.6 · Görselle iletilen anlamı belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.6"; MET = "Görselle iletilen anlamı belirleyebilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · görselle iletilen anlam"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.6/"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "Dört numaralı panel, her birinde bayrak direği: 1 hazır olda duran Ali ve tik; 2 sandalyede oturan Can ve çarpı; 3 bayrağa dönüp duran Zeynep ve tik; 4 eğilip telefona bakan Emre ve çarpı.",
 "V02": "Afiş: dalgalanan Türk bayrağının çevresinde kırılmış zincir halkaları; altta toprakta filizlenmiş başaklar.",
 "V03": "Akış görseli: soldan sağa köy evleri, ok, kağnı ve yanında yürüyen yaşlı kadın, ok, karlı dağ, ok, siperler ve bayrak; altta büyük bir kağnı tekerleği.",
 "V04": "Zaman şeridi: solda çadır, at ve ok-yay bulunan kutu; sağda siper ve top bulunan kutu; ortada Anadolu biçimli yeşil leke; iki kutunun altında birer bayrak ve boş tarih kutusu; aralarında soldan sağa ok.",
 "V05": "Karikatür: kökleri toprağa yayılan büyük çınar; dallarında okul, ev ve tepesinde bayrak; ağacın yanında elini gövdeye koymuş dede ve torunu Elif.",
 "G01": "Sütun grafik: 6-E sınıfında dört afişin iletisini doğru bulan öğrenci sayısı: 1. afiş 24, 2. afiş 18, 3. afiş 15, 4. afiş 9.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D6_G01.png", ["1. afiş", "2. afiş", "3. afiş", "4. afiş"], [24, 18, 15, 9], "İletiyi doğru bulan öğrenci sayısı", 28, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
P1 = "Afişte dört panel vardır ve her panelde İstiklal Marşı okunurken bir öğrenci gösterilmiştir: 1'de hazır olda duran Ali (tik), 2'de sandalyede oturmaya devam eden Can (çarpı), 3'te bayrağa dönüp duran Zeynep (tik), 4'te eğilip telefonuna bakan Emre (çarpı).\n\n"
ZN = "Afişte dalgalanan bir Türk bayrağının çevresinde kırılmış zincir halkaları, altta ise toprakta filizlenmiş başaklar vardır.\n\n"
AK = "Bir belgeselin bilgi kartında soldan sağa oklarla bağlı şu görüntüler vardır: köy evleri, kağnı ve yanında yürüyen yaşlı bir kadın, karlı bir dağ, siperler ve bayrak. Kartın altında büyük bir kağnı tekerleği çizilmiştir.\n\n"
ZS = "Zaman şeridinde solda çadır, at ve ok-yay bulunan bir kutu; sağda siper ve top bulunan bir kutu vardır. İki kutu soldan sağa bir okla bağlanmış, ortasına Anadolu biçimli yeşil bir leke konmuştur. İki kutunun altında da aynı bayrak ve birer boş tarih kutusu bulunmaktadır.\n\n"
KR = "Karikatürde kökleri toprağın derinliklerine yayılan büyük bir çınar vardır. Dallarında bir okul ve bir ev, tepesinde bayrak bulunmaktadır. Ağacın yanında dede, elini gövdeye koymuş; torunu Elif onu izlemektedir.\n\n"
G1 = "Grafikte, 6-E sınıfındaki 28 öğrenciden okul panosundaki dört afişin iletisini doğru bulanların sayısı verilmiştir."
S = []
S.append(Q("K", ["görselli", "afiş", "sınıflama"], "resim", R + P1 + "<b>Afişe göre hangi panellerde doğru davranış gösterilmiştir?</b>",
  ["1 ve 3", "2 ve 4", "1 ve 2", "3 ve 4"], "A", "Görseldeki işaretler iletiyi taşır.", "Tik 1 ve 3. panellerdedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çarpılı panellerdir.", "C": "Karıştırılan kavram: 2 çarpılıdır.", "D": "Karıştırılan kavram: 4 çarpılıdır."}, beceri="doğru-yanlış davranış", mantik="K5 sınıflama", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "afiş", "ileti"], "resim", R + P1 + "<b>Bu afişle iletilmek istenen anlam en çok hangisidir?</b>",
  ["İstiklal Marşı okunurken saygıyla, hazır olda ve bayrağa dönük durmalıyız.", "İstiklal Marşı'nı yalnızca okulda okumalıyız.", "Tören sırasında telefonla fotoğraf çekmeliyiz.", "Tören uzun sürerse oturabiliriz."], "A", "Afişin iletisi işaretli davranışlardan çıkarılır.", "Tikli davranışlar saygıyla durmayı, çarpılılar oturmayı ve telefona bakmayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: afişte yer bilgisi yoktur.", "C": "Ters ilişki: telefon çarpılıdır.", "D": "Ters ilişki: oturmak çarpılıdır."}, beceri="afişin iletisi", mantik="K2 belirleme", **V("V01")))
S.append(Q("K", ["görselli", "simge", "yorum"], "resim", R + ZN + "<b>Afişteki kırılmış zincir halkaları en çok neyi simgeler?</b>",
  ["Esaretten kurtulup bağımsızlığa kavuşmayı", "Bayrağın direğe bağlanmasını", "Tarladaki başakların toplanmasını", "Demir işçiliğinin önemini"], "A", "Simgeler, gerçek anlamından öte bir anlam taşır.", "Zincir esareti; kırılması kurtuluşu simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam düzeyidir.", "C": "Doğru ama ilgisiz: başakla ilgilidir.", "D": "Karıştırılan kavram: gerçek anlam düzeyidir."}, beceri="simge yorumu", mantik="K4 simge", **V("V02")))
S.append(Q("O", ["görselli", "simge", "ana ileti"], "resim", R + ZN + "<b>Afişteki bayrak, kırık zincirler ve topraktan filizlenen başaklar birlikte düşünüldüğünde afişin ana iletisi hangisidir?</b>",
  ["Bağımsızlığına kavuşan vatan toprağı, özgürce bereket verir.", "Başaklar yalnızca yazın yetişir.", "Bayrak direği sağlam olmalıdır.", "Zincirler eski bir araçtır."], "A", "Ana ileti, görseldeki ögelerin birlikte yorumlanmasıyla bulunur.", "Kırık zincir bağımsızlığı, bayrak vatanı, başak bereketi simgeler.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: mevsim iletisi yoktur.", "C": "Karıştırılan kavram: gerçek anlam düzeyidir.", "D": "Karıştırılan kavram: tek ögeye dayanır."}, beceri="ana ileti", mantik="K7 ana ileti", **V("V02")))
S.append(Q("O", ["görselli", "akış", "sıralama"], "resim", R + AK + "<b>Bilgi kartındaki akışa göre anlatılan yolculuk hangi sırayla gerçekleşmiştir?</b>",
  ["Köyden yola çıkış - kağnıyla taşıma - karlı dağı aşma - cepheye ulaşma", "Cepheye ulaşma - karlı dağı aşma - köye dönüş - kağnıyla taşıma", "Karlı dağı aşma - köyden yola çıkış - cepheye ulaşma - kağnıyla taşıma", "Kağnıyla taşıma - cepheye ulaşma - köyden yola çıkış - karlı dağı aşma"], "A", "Akış görsellerinde oklar sırayı gösterir.", "Oklar soldan sağa köyden cepheye uzanır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: oklar soldan sağadır.", "C": "Karıştırılan kavram: sıra karışmıştır.", "D": "Karıştırılan kavram: sıra karışmıştır."}, beceri="akış sırası", mantik="K9 sıralama", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "akış", "vurgu"], "resim", R + AK + "<b>Kartın altına büyük bir kağnı tekerleği çizilmesi en çok neyi vurgulamak içindir?</b>",
  ["Cepheye yardımın halkın kağnılarıyla taşınmasının önemini", "Tekerleğin yapımında kullanılan ağacın türünü", "Karlı yolların kaygan olduğunu", "Köy evlerinin sayısını"], "A", "Görselde büyük çizilen öge vurgulanır.", "Kağnı, akışın taşıyıcısıdır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ayrıntıdır.", "C": "Doğru ama ilgisiz: tekerlekle ilgisizdir.", "D": "Doğru ama ilgisiz: tekerlekle ilgisizdir."}, beceri="görsel vurgu", mantik="K4c görsel ipucu", **V("V03")))
S.append(Q("K", ["görselli", "zaman şeridi", "karşılaştırma"], "resim", R + ZS + "<b>İki kutunun altına aynı bayrağın konması ve aralarında Anadolu biçimli lekenin bulunması hangi anlamı iletir?</b>",
  ["Farklı dönemlerde aynı vatanın kazanıldığı ve korunduğu", "İki dönemde aynı silahların kullanıldığı", "İki olayın aynı yıl olduğu", "Anadolu'nun yalnızca ormanlarla kaplı olduğu"], "A", "Karşılaştırmada ortak ögeler iletiyi taşır.", "Aynı bayrak ve ortadaki Anadolu sürekliliği gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: silahlar farklıdır.", "C": "Ters ilişki: ok zaman farkını gösterir.", "D": "Karıştırılan kavram: yeşil renk harita lekesidir."}, beceri="zaman şeridini karşılaştırma", mantik="Tip2 karşılaştırma", **V("V04")))
S.append(Q("O", ["görselli", "zaman şeridi", "tarih"], "resim", R + ZS + "Şerit, Türklerin Anadolu'nun kapılarını açtığı zaferden Kurtuluş Savaşı'nın son büyük zaferine kadar uzanmaktadır.\n\n<b>Soldaki ve sağdaki boş tarih kutularına sırasıyla hangi yıllar yazılmalıdır?</b>",
  ["1071 - 1922", "1922 - 1071", "1453 - 1919", "1071 - 1453"], "A", "Simgeler dönemleri gösterir.", "Çadır, at ve ok-yay Malazgirt'i; siper ve top Büyük Taarruz'u gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ok soldan sağa ilerler.", "C": "Karıştırılan kavram: farklı olaylardır.", "D": "Karıştırılan kavram: sağdaki siper ve top 1922'yi gösterir."}, beceri="simgeden tarih", mantik="K10 zaman", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "karikatür", "ana ileti"], "resim", R + KR + "<b>Bu karikatürle iletilmek istenen anlam en çok hangisidir?</b>",
  ["Vatan sevgisi, kökleri derinde olan ve kuşaktan kuşağa aktarılan bir değerdir.", "Çınar ağaçları çok uzun yaşar.", "Dedeler bahçe işlerinden hoşlanır.", "Okullar ağaçların yanına yapılmalıdır."], "A", "Karikatürde ögeler simge olarak okunur.", "Kökler bağlılığı, dede ve torun kuşakları, bayrak vatanı simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam düzeyidir.", "C": "Doğru ama ilgisiz: iletiyle ilgisizdir.", "D": "Karıştırılan kavram: simge gerçek anlamda okunmuştur."}, beceri="karikatür iletisi", mantik="K13b ileti yorumu", **V("V05")))
S.append(Q("K", ["görselli", "karikatür", "olumsuz"], "resim", R + KR + "<b>Karikatürdeki ögelerden yola çıkılarak aşağıdakilerden hangisine <u>ulaşılamaz</u>?</b>",
  ["Çınar ağacının her yıl meyve verdiği", "Dedenin torununa bir değeri aktardığı", "Okul ve evin vatanla birlikte düşünüldüğü", "Köklerin derin bir bağlılığı simgelediği"], "A", "Olumsuz soruda görselde dayanağı olmayan yargı bulunur.", "Karikatürde meyve yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dede ve torun vardır.", "C": "Ters ilişki: dallarda okul ve ev vardır.", "D": "Ters ilişki: kökler vurgulanmıştır."}, beceri="dayanaksız yargı", mantik="K3 olumsuz", **V("V05")))
S.append(Q("K", ["grafikli", "afiş", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre iletisi en az öğrenci tarafından doğru bulunan afiş hangisidir?</b>",
  ["4. afiş", "3. afiş", "2. afiş", "1. afiş"], "A", "En kısa sütun okunur.", "4. afiş 9'dur.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 15'tir.", "C": "Grafik okuma hatası: 18'dir.", "D": "Ters ilişki: en çoktur."}, beceri="grafik okuma", mantik="K12 grafik", sabit_sira=True, **V("G01")))
S.append(Q("O", ["grafikli", "afiş", "hesap"], "grafik", G1 + "\n\n<b>4. afişin iletisini doğru bulamayan öğrenci sayısı kaçtır?</b>",
  ["19", "9", "15", "21"], "A", "Toplamdan doğru bulanlar çıkarılır.", "28 - 9 = 19", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: doğru bulanlardır.", "C": "Karıştırılan kavram: 3. afişin değeridir.", "D": "İşlem hatası: yanlış çıkarılmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "afiş", "öncüllü"], "grafik", G1 + "\n\nI. 1. afişin iletisi sınıfın büyük çoğunluğu tarafından doğru bulunmuştur.\nII. 4. afişin iletisini doğru bulanlar, sınıfın yarısından azdır.\nIII. Her afişin iletisini doğru bulan öğrenci sayısı eşittir.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "24/28 (I doğru), 9 < 14 (II doğru), değerler farklı (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Öğretmen, sınıfa yazısız bir afiş gösterir ve \"Bu afiş ne anlatıyor?\" diye sorar. Afişte bir okul sırasında oturan öğrencinin önünde açık bir kitap, kitabın sayfalarından yükselen bir merdiven ve merdivenin en üstünde parlayan bir yıldız vardır.\n\n<b>Afişin iletisini belirlemek için izlenecek en doğru yol ve ulaşılacak ileti hangisidir?</b>",
  ["Ögeleri tek tek inceleyip simge anlamlarını düşünmek, sonra birlikte yorumlamak: okumak, insanı adım adım başarıya ulaştırır.", "Yalnızca en büyük ögeye bakmak: afiş merdiven yapımını anlatır.", "Afişin renklerini saymak ve en çok kullanılan rengi söylemek: afiş mavi renkle ilgilidir.", "Afişteki öğrencinin kıyafetini incelemek: afiş okul kıyafetlerinin önemini anlatır."], "A", "Görsel ileti, ögelerin simge anlamları birlikte yorumlanarak bulunur.", "Kitap okumayı, merdiven ilerlemeyi, yıldız başarıyı simgeler.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek ögeye ve gerçek anlama dayanır.", "C": "Doğru ama ilgisiz: renk sayımı ileti vermez.", "D": "Doğru ama ilgisiz: ayrıntıya odaklanır."}, beceri="görsel okuma yolu", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Afişte kurumuş bir toprağın üzerinde tek bir damla su ve o damladan filizlenen yeşil bir fidan vardı. Bu afişle ---- iletilmek isteniyordu.\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["suyun her damlasının yaşam için değerli olduğu", "toprağın kurumasının güzel olduğu", "fidanların yalnızca baharda dikileceği", "yağmurun her gün yağdığı"], "A", "Görsel ileti, ögelerin ilişkisinden çıkarılır.", "Tek damladan yaşam filizlenmektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kuruluk olumsuzdur.", "C": "Doğru ama ilgisiz: mevsim yoktur.", "D": "Ters ilişki: tek damla vardır."}, beceri="ileti tamamlama", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "görsel okuma", "ayırt etme"], "metin", "I. Görseldeki ögelerin büyüklüğü ve konumu\nII. Görselde kullanılan simgeler\nIII. Görselin hangi kâğıda basıldığı\nIV. Görseldeki ögeler arasındaki ilişki\n\n<b>Numaralanmış maddelerden hangisi bir görselin iletisini belirlerken dikkate alınacak bir öge <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Görsel ileti ögeler, simgeler ve ilişkilerle belirlenir.", "Kâğıt türü iletiyi etkilemez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: vurguyu gösterir.", "C": "Ters ilişki: anlam taşır.", "D": "Ters ilişki: iletiyi kurar."}, beceri="ögeleri ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "renk", "neden"], "metin", "Bir trafik güvenliği afişinde, yaya geçidinde duran bir çocuk yeşil renkle, hızla gelen bir otomobil ise kırmızı renkle çizilmiştir.\n\n<b>Afişte bu renklerin seçilmesinin nedeni en çok hangisidir?</b>",
  ["Yeşille güvenli davranışı, kırmızıyla tehlikeyi vurgulamak", "Afişi yalnızca renkli göstermek", "Otomobilin markasını belirtmek", "Çocuğun kıyafetini tanıtmak"], "A", "Renkler görsel iletide anlam taşır.", "Yeşil güven, kırmızı tehlike çağrıştırır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: rengin anlamı göz ardı edilmiştir.", "C": "Doğru ama ilgisiz: marka yoktur.", "D": "Doğru ama ilgisiz: kıyafet iletisi yoktur."}, beceri="rengin işlevi", mantik="K6 neden", baglam=True))
S.append(Q("Z", ["metin", "slogan", "üretme"], "metin", "Bir afişte kocaman bir kitabın sayfaları kanat gibi açılmış, kitabın üzerinde bir çocuk bulutların arasında uçmaktadır.\n\n<b>Bu afişin altına yazılabilecek, görselin iletisiyle en uyumlu slogan hangisidir?</b>",
  ["\"Kitaplar seni hayal dünyasında uçurur.\"", "\"Uçak yolculuğu çok hızlıdır.\"", "\"Bulutlar yağmur getirir.\"", "\"Kitaplarını temiz tut.\""], "A", "Slogan, görselin iletisini kısa ve etkili verir.", "Kanat gibi açılan sayfalar okumanın hayal gücünü simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam düzeyidir.", "C": "Doğru ama ilgisiz: ayrıntıya dayanır.", "D": "Doğru ama ilgisiz: iletiyle ilgisizdir."}, beceri="slogan üretme", mantik="K13 içerik üretme", baglam=True))
S.append(Q("O", ["metin", "simge", "eşleştirme"], "metin", "I. Zeytin dalı   a) Bilgi ve aydınlanma\nII. Yanan meşale   b) Barış\nIII. Kırık zincir   c) Özgürlük\n\n<b>Simgeler, afişlerde en çok ilettikleri anlamlarla eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"], "A", "Yaygın simgelerin anlamları bilinir.", "Zeytin dalı barışı, meşale aydınlanmayı, kırık zincir özgürlüğü simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: anlamlar karışmıştır.", "D": "Karıştırılan kavram: II ve III yer değiştirmiştir."}, beceri="simge-anlam eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
S.append(Q("K", ["metin", "afiş", "hedef kitle"], "metin", "Bir afişte, sınıf panosunun önünde duran öğrenciler, panodaki \"en çok kitap okuyanlar\" listesinde kendi adlarını aramaktadır. Listenin en üstündeki öğrencinin yanında bir kupa simgesi vardır.\n\n<b>Bu afiş en çok kimlere ve hangi amaçla seslenmektedir?</b>",
  ["Öğrencilere, onları daha çok kitap okumaya özendirmek için", "Kütüphanecilere, yeni kitap almaları için", "Velilere, okul aidatını hatırlatmak için", "Öğretmenlere, pano düzenini anlatmak için"], "A", "Görselin hedef kitlesi ve amacı ögelerden çıkarılır.", "Öğrenciler, liste ve kupa okuma yarışmasını ve özendirmeyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kütüphaneci yoktur.", "C": "Doğru ama ilgisiz: aidat iletisi yoktur.", "D": "Karıştırılan kavram: amaç pano düzeni değildir."}, beceri="hedef kitle ve amaç", mantik="K4b ipucu", baglam=True))
O = []
O.append(M("K", "resim", R + P1.strip(),
  [("a", "Doğru davranış gösterilen panelleri ve bu davranışları yazınız.", "1: hazır olda durma · 3: bayrağa dönüp durma", 6),
   ("b", "Afişin iletisini bir cümleyle yazınız.", "İstiklal Marşı okunurken saygıyla, hazır olda ve bayrağa dönük durmalıyız.", 6)],
  "a ve b doğru: 12 puan.", "a'da her panel 3; b 6 puan.", "İleti belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + ZN.strip(),
  [("a", "Afişteki üç ögenin simge anlamlarını yazınız.", "Bayrak: vatan, bağımsızlık · Kırık zincir: esaretten kurtuluş · Başak: bereket, toprak", 6),
   ("b", "Afişin ana iletisini bir cümleyle yazınız.", "Bağımsızlığına kavuşan vatan toprağı, özgürce bereket verir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge 2; b 6 puan.", "Simgeler yorumlanamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "İletisi en çok ve en az doğru bulunan afişleri öğrenci sayılarıyla yazınız.", "En çok: 1. afiş (24) · En az: 4. afiş (9)", 6),
   ("b", "4. afişin iletisinin daha iyi anlaşılması için afişi hazırlayana bir öneri yazınız.", "Örnek: Simgeleri azaltıp ana iletiyi taşıyan ögeyi büyütmeli.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + KR.strip(),
  [("a", "Karikatürdeki kök, dede-torun ve bayrak ögelerinin simge anlamlarını yazınız.", "Kök: derin bağlılık · Dede-torun: kuşaklar arası aktarım · Bayrak: vatan", 5),
   ("b", "Karikatürün iletisini bir cümleyle yazınız.", "Vatan sevgisi, kuşaktan kuşağa aktarılan, kökleri derinde bir değerdir.", 6)],
  "a ve b doğru: 11 puan.", "a'da her öge yaklaşık 1,5; b 6 puan.", "İleti belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "\"Bağımsızlık Yolu\" temasında okul panosuna asılacak yazısız bir afiş tasarladığınızı düşününüz. Afişinizi sözle anlatan bir yazı yazınız. Yazınızda afişte hangi ögeleri kullanacağınızı, bu ögelerin neyi simgelediğini, renk ve büyüklük seçimlerinizin nedenini ve afişin ana iletisini açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Temaya uygun en az üç öge 9; simge anlamları 12; renk ve büyüklük seçiminin gerekçesi 10; ana ileti 10; en az 8 cümle 4; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Temaya uygun ögeleri, simge anlamlarını, renk-büyüklük gerekçelerini ve ana iletiyi açıklayan en az 8 cümlelik afiş tasarım yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D6", "Görselle İletilen Anlam", S, O, kok)
