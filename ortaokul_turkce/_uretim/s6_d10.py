"""6 · T.D.6.10 · Dinledikleri/izledikleri arasında karşılaştırma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.10"; MET = "Dinledikleri/izledikleri arasında karşılaştırma yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · dinledikleri arasında karşılaştırma"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "İki numaralı belgesel kapağı: 1 kutupta iglo, kızak ve köpek, kuzey ışıkları; 2 sıcak ovada pamuk tarlası, traktör, güneş.",
 "V02": "Karşılaştırma tablosu: sütun başlıkları iglo ve güneş; satırlar: konut (iglo / taş ev), ulaşım (kızak / traktör), giyim (kalın kahverengi giysi / ince açık giysi), besin (balık / buğday).",
 "V03": "İki podcast dalga formu: üstte seyrek, kısa ve düzenli çubuklar; altta sık, yüksek kırmızı çubuklar; her satırda kulaklık.",
 "V04": "Gruplanmış sütun grafik (dakika): Ay Avcısı Eskimolar: barınma 6, beslenme 8, ulaşım 4, oyunlar 2; Ova Çocuk: barınma 3, beslenme 5, ulaşım 2, oyunlar 7.",
 "V05": "Venn şeması: sol dairede iglo, kızak, balık; sağ dairede pamuk, traktör, güneş; ortak alanda okul çantası, anne ve çocuk, top.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
KP = "İzlenecek iki belgeselin kapakları gösterilmiştir: 1. kapakta kutupta bir iglo, kızak ve köpek, gökyüzünde kuzey ışıkları; 2. kapakta sıcak bir ovada pamuk tarlası, traktör ve parlayan güneş vardır.\n\n"
TB = "İki belgeselden edinilen bilgiler tabloda karşılaştırılmıştır. Sol sütun kutup yaşamını, sağ sütun ova yaşamını gösterir. Konut: iglo / taş ev. Ulaşım: kızak / traktör. Giyim: kalın, koyu renkli giysi / ince, açık renkli giysi. Besin: balık / buğday.\n\n"
PD = "Aynı konuyu anlatan iki podcast'in ses dalgaları gösterilmiştir: A konuşmacısının ses çubukları seyrek, kısa ve düzenlidir; B konuşmacısının ses çubukları sık ve yüksektir.\n\n"
G1 = "Grafikte, \"Ay Avcısı Eskimolar\" ve \"Ova Çocuk\" belgesellerinde konulara ayrılan süreler (dakika) verilmiştir."
VN = "Venn şemasında iki dinleme metni karşılaştırılmıştır: sol daire kutup çocuğunu (iglo, kızak, balık), sağ daire ova çocuğunu (pamuk, traktör, güneş) anlatır. Ortak alanda okul çantası, anne ile çocuk ve top vardır.\n\n"
S = []
S.append(Q("K", ["görselli", "kapak", "karşılaştırma"], "resim", R + KP + "<b>İki belgeselin kapakları karşılaştırıldığında aralarındaki temel fark hangisidir?</b>",
  ["Farklı iklimlerdeki yaşam ortamlarını anlatmaları", "Birinin hayvanları, diğerinin bitkileri anlatması", "Birinin çizgi film, diğerinin belgesel olması", "Aynı ülkeyi anlatmaları"], "A", "Karşılaştırmada temel fark belirlenir.", "Kar, iglo ve kuzey ışıkları soğuk; pamuk ve güneş sıcak iklimi gösterir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: iki kapakta da insan yaşamı vardır.", "C": "Ters ilişki: ikisi de belgeseldir.", "D": "Ters ilişki: ortamlar farklıdır."}, beceri="temel farkı bulma", mantik="Tip2 karşılaştırma", **V("V01")))
S.append(Q("O", ["görselli", "kapak", "çıkarım"], "resim", R + KP + "<b>İki belgeseli izleyecek bir öğrenci, karşılaştırma için en çok hangi soruya cevap aramalıdır?</b>",
  ["İklim, insanların yaşam biçimini nasıl etkiler?", "Köpeklerin kaç yıl yaşadığı nedir?", "Traktör hangi yıl icat edilmiştir?", "Kuzey ışıkları hangi renklerdedir?"], "A", "Karşılaştırma sorusu iki içeriği birlikte kapsamalıdır.", "İki kapak farklı iklimlerde yaşamı göstermektedir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: tek ayrıntıdır.", "C": "Doğru ama ilgisiz: tek ayrıntıdır.", "D": "Doğru ama ilgisiz: tek ayrıntıdır."}, beceri="karşılaştırma sorusu", mantik="K4 çıkarım", **V("V01")))
S.append(Q("O", ["görselli", "tablo", "okuma"], "resim", R + TB + "<b>Tabloya göre iki yaşam biçimi arasında ulaşım açısından fark hangisidir?</b>",
  ["Kutupta kızak, ovada traktör kullanılır.", "İki yerde de kızak kullanılır.", "Kutupta traktör, ovada kızak kullanılır.", "İki yerde de traktör kullanılır."], "A", "Tablonun ilgili satırı okunur.", "Ulaşım satırında kızak ve traktör vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: farklıdır.", "C": "Ters ilişki: yerler terstir.", "D": "Ters ilişki: farklıdır."}, beceri="tablo okuma", mantik="K10 tablo", **V("V02")))
S.append(Q("Z", ["görselli", "tablo", "neden"], "resim", R + TB + "<b>Giyim satırındaki farkın en önemli nedeni nedir?</b>",
  ["Kutupta soğuktan korunmak, ovada sıcaktan etkilenmemek gerekmesi", "Kutupta insanların koyu rengi daha çok sevmesi", "Ovada kumaşın daha ucuz olması", "Kutupta çocukların okula gitmemesi"], "A", "Karşılaştırılan farklar nedenleriyle açıklanır.", "Kalın giysi soğuğa, ince açık renkli giysi sıcağa uygundur.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: dayanaksızdır.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="farkın nedeni", mantik="K6 neden", **V("V02")))
S.append(Q("K", ["görselli", "anlatım", "ipucu"], "resim", R + PD + "<b>Ses dalgalarına göre iki konuşmacının anlatım biçimi nasıl karşılaştırılabilir?</b>",
  ["A yavaş ve sakin, B hızlı ve heyecanlı konuşmaktadır.", "A hızlı ve heyecanlı, B yavaş ve sakin konuşmaktadır.", "İkisi de aynı hızda konuşmaktadır.", "İkisi de hiç konuşmamaktadır."], "A", "Ses dalgaları konuşma hızını ve vurgusunu gösterir.", "Seyrek kısa çubuklar yavaşlığı, sık yüksek çubuklar hızı ve heyecanı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tersi doğrudur.", "C": "Ters ilişki: dalgalar farklıdır.", "D": "Ters ilişki: ses vardır."}, beceri="anlatım biçimi", mantik="K4c görsel ipucu", **V("V03")))
S.append(Q("O", ["görselli", "anlatım", "değerlendirme"], "resim", R + PD + "<b>Konuyu ilk kez öğrenecek ve not almak isteyen bir öğrenci için hangi podcast daha uygundur?</b>",
  ["A; yavaş ve düzenli anlatım not almayı kolaylaştırır.", "B; hızlı anlatım daha çok bilgi verir.", "B; yüksek ses daha anlaşılırdır.", "A; çünkü daha kısa sürer."], "A", "Karşılaştırma bir amaç doğrultusunda değerlendirilir.", "Not almak için yavaş ve düzenli anlatım uygundur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hız not almayı zorlaştırır.", "C": "Karıştırılan kavram: yükseklik anlaşılırlık değildir.", "D": "Doğru ama ilgisiz: süre bilgisi yoktur."}, beceri="amaca göre değerlendirme", mantik="K13b değerlendirme", **V("V03")))
S.append(Q("K", ["grafikli", "belgesel", "veri"], "grafik", G1 + "\n\n<b>\"Ova Çocuk\" belgeselinde en uzun süre hangi konuya ayrılmıştır?</b>",
  ["Oyunlar", "Beslenme", "Barınma", "Ulaşım"], "A", "Aynı belgeselin sütunları karşılaştırılır.", "Ova Çocuk'ta oyunlar 7 dakikadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: diğer belgeselin en uzunudur.", "C": "Grafik okuma hatası: 3'tür.", "D": "Grafik okuma hatası: 2'dir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V04")))
S.append(Q("O", ["grafikli", "belgesel", "hesap"], "grafik", G1 + "\n\n<b>İki belgeselin toplam süreleri arasındaki fark kaç dakikadır?</b>",
  ["3", "1", "5", "20"], "A", "Her belgeselin değerleri toplanıp karşılaştırılır.", "6 + 8 + 4 + 2 = 20; 3 + 5 + 2 + 7 = 17; fark 3.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: yanlış toplanmıştır.", "C": "Karıştırılan kavram: oyunlar farkıdır.", "D": "Karıştırılan kavram: bir belgeselin toplamıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V04")))
S.append(Q("Z", ["grafikli", "belgesel", "öncüllü"], "grafik", G1 + "\n\nI. Barınma, beslenme ve ulaşım konularına \"Ay Avcısı Eskimolar\"da daha çok süre ayrılmıştır.\nII. Oyunlar konusuna \"Ova Çocuk\"ta daha çok süre ayrılmıştır.\nIII. İki belgesel de en çok süreyi beslenmeye ayırmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "İki belgesel konu konu karşılaştırılır.", "6>3, 8>5, 4>2 (I); 7>2 (II); Ova Çocuk'ta en çok oyunlar (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
S.append(Q("O", ["grafikli", "belgesel", "çıkarım"], "grafik", G1 + "\n\n<b>Konulara ayrılan süreler karşılaştırıldığında iki belgeselin odak noktası hakkında hangi çıkarım yapılabilir?</b>",
  ["Birincisi zorlu doğada hayatta kalmaya, ikincisi çocukların günlük eğlencesine daha çok odaklanmıştır.", "İki belgesel de yalnızca oyunları anlatmıştır.", "Birincisi oyunlara, ikincisi barınmaya odaklanmıştır.", "İki belgeselin odak noktası tamamen aynıdır."], "A", "Süre dağılımı belgeselin vurgusunu gösterir.", "Eskimolar'da beslenme ve barınma, Ova Çocuk'ta oyunlar öne çıkar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: diğer konular da vardır.", "C": "Ters ilişki: tersi doğrudur.", "D": "Ters ilişki: süreler farklıdır."}, beceri="odak karşılaştırma", mantik="K2 neden-sonuç", **V("V04")))
S.append(Q("Z", ["görselli", "Venn", "ortak"], "resim", R + VN + "<b>Venn şemasına göre iki çocuğun yaşamındaki ortak noktalar hangileridir?</b>",
  ["Okula gitmek, ailesiyle yaşamak ve oyun oynamak", "Kızakla gezmek ve balık tutmak", "Pamuk toplamak ve traktör kullanmak", "Güneşte yaşamak ve iglo yapmak"], "A", "Venn şemasının ortak alanı benzerlikleri gösterir.", "Ortak alanda okul çantası, anne ile çocuk ve top vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yalnız kutup çocuğuna aittir.", "C": "Karıştırılan kavram: yalnız ova çocuğuna aittir.", "D": "Karıştırılan kavram: alanlar karışmıştır."}, beceri="ortak ögeler", mantik="K5b Venn", **V("V05")))
S.append(Q("K", ["görselli", "Venn", "olumsuz"], "resim", R + VN + "<b>Venn şemasına göre aşağıdaki yargılardan hangisi <u>yanlıştır</u>?</b>",
  ["Kızak, iki çocuğun da kullandığı bir araçtır.", "Balık, kutup çocuğunun yaşamında yer alır.", "Traktör, ova çocuğunun yaşamında yer alır.", "Top, iki çocuğun da yaşamında yer alır."], "A", "Olumsuz soruda şemayla çelişen yargı bulunur.", "Kızak yalnızca sol dairededir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="şemaya aykırı yargı", mantik="K3 olumsuz", **V("V05")))
S.append(Q("O", ["görselli", "Venn", "sonuç"], "resim", R + VN + "<b>Venn şemasından iki dinleme metniyle ilgili hangi genel sonuca ulaşılabilir?</b>",
  ["Çocuklar farklı ortamlarda yaşasa da temel ihtiyaçları ve sevinçleri benzerdir.", "İki çocuğun yaşamı her yönüyle aynıdır.", "İki çocuğun hiçbir ortak yönü yoktur.", "Kutup çocuğunun yaşamı ova çocuğununkinden daha eğlencelidir."], "A", "Karşılaştırmanın sonucu benzerlik ve farklılıklar birlikte değerlendirilerek çıkarılır.", "Farklı alanlar ortamı, ortak alan okul, aile ve oyunu gösterir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: farklılıklar vardır.", "C": "Ters ilişki: ortak yönler vardır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="genel sonuç", mantik="K5 sınıflama", **V("V05")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Öğrenciler aynı hafta iki radyo programı dinlemiştir. 1. programda bir Japon çocuğun okulunda öğrencilerin sınıflarını kendilerinin temizlediği, öğle yemeğini sınıfta birlikte yediği anlatılmıştır. 2. programda bir Finlandiyalı çocuğun okulunda derslerin kısa olduğu, her dersin ardından açık havada teneffüs yapıldığı anlatılmıştır.\n\n<b>İki program karşılaştırıldığında ulaşılabilecek en kapsamlı yargı hangisidir?</b>",
  ["İki ülkede okul yaşamı farklı biçimlerde düzenlense de ikisinde de öğrencinin sorumluluk alması ve iyi olması önemsenmektedir.", "Japonya'daki okullarda teneffüs yapılmadığı, Finlandiya'da ise öğrencilerin sınıflarını temizlediği anlatılmıştır.", "İki programda da öğrencilerin okula gitmek istemediği ve derslerin çok uzun olduğu anlatılmıştır.", "İki ülkedeki okulların aynı kurallarla yönetildiği, aralarında hiçbir fark olmadığı anlatılmıştır."], "A", "Karşılaştırmada farklılıklar ve ortak amaç birlikte değerlendirilir.", "Biri sorumluluğa, diğeri öğrencinin dinlenmesine önem vermektedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgiler ülkeler arasında karıştırılmıştır.", "C": "Ters ilişki: dersler kısadır.", "D": "Ters ilişki: farklar vardır."}, beceri="kapsamlı karşılaştırma", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Dinlediğim iki masalda da kahraman yoksul bir çocuktu. Ancak birinci masalda çocuk zekâsıyla, ikinci masalda ise ---- zorlukları aştı.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilirse iki masal arasındaki fark doğru biçimde vurgulanmış olur?</b>",
  ["arkadaşlarının yardımıyla", "zekâsıyla", "yine zekâsıyla", "birinci masaldaki gibi"], "A", "Karşılaştırma cümlesinde \"ancak\" farklılık bildirir.", "Fark vurgulanacağı için ikinci masalda farklı bir yol yazılmalıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: benzerliktir.", "C": "Ters ilişki: benzerliktir.", "D": "Ters ilişki: benzerliktir."}, beceri="fark cümlesi", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "karşılaştırma", "ayırt etme"], "metin", "Öğretmen, iki belgeseli karşılaştırmak için öğrencilerine şu soruları vermiştir:\nI. İki belgeselde hangi konular ortaktır?\nII. Belgesellerin anlatım biçimleri nasıl farklılaşır?\nIII. Birinci belgeselin yönetmeni kaç yaşındadır?\nIV. Hangi belgeselde hangi konuya daha çok yer verilmiştir?\n\n<b>Numaralanmış sorulardan hangisi iki belgeseli karşılaştırmaya yönelik bir soru <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Karşılaştırma soruları iki içeriği birlikte ele alır.", "Yönetmenin yaşı tek bir belgeselle ilgili ve içerik dışıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: karşılaştırma sorusudur.", "C": "Ters ilişki: karşılaştırma sorusudur.", "D": "Ters ilişki: karşılaştırma sorusudur."}, beceri="karşılaştırma sorusunu ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "karşılaştırma", "eşleştirme"], "metin", "Dinlenen iki şiirden biri bir köyde sabahı, diğeri büyük bir şehirde akşamı anlatmaktadır.\nI. Köyde sabah   a) Korna sesleri, ışıklı vitrinler, kalabalık\nII. Şehirde akşam   b) Horoz sesi, çiy damlaları, sessiz yollar\n\n<b>Şiirler, içerdikleri ögelerle doğru eşleştirildiğinde ve karşılaştırıldığında hangisi elde edilir?</b>",
  ["I-a, II-b; şiirlerden biri sakinliği, diğeri hareketliliği yansıtır.", "I-b, II-a; şiirlerden biri sakinliği, diğeri hareketliliği yansıtır.", "I-b, II-a; iki şiir de aynı ortamı anlatır.", "I-a, II-b; iki şiir de sessizliği anlatır."], "B", "Ögeler kendi metinleriyle eşleştirilip karşılaştırılır.", "Horoz ve çiy köy sabahını, korna ve vitrin şehir akşamını gösterir.", "Doğru cevap A'dır.",
  {"A": "Ters ilişki: eşleştirme terstir.", "C": "Eksik adım: ortamlar farklıdır.", "D": "Ters ilişki: eşleştirme terstir."}, beceri="öge-metin eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
S.append(Q("Z", ["metin", "süreç", "sıralama"], "metin", "I. Benzer ve farklı yönleri bir tabloya yazmak\nII. İki metni dikkatle dinleyip not almak\nIII. Karşılaştırmanın sonucunu bir cümleyle ifade etmek\nIV. Karşılaştırma ölçütlerini (konu, kişi, ortam vb.) belirlemek\n\n<b>Dinlenen iki metni karşılaştırırken izlenecek adımlar doğru sırayla hangisidir?</b>",
  ["II - IV - I - III", "IV - I - II - III", "I - II - IV - III", "II - I - III - IV"], "A", "Önce dinlenir, ölçüt belirlenir, karşılaştırılır, sonuca varılır.", "Not, ölçüt, tablo, sonuç.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinlemeden tablo yapılamaz.", "C": "Ters ilişki: tablo dinlemeden önce olamaz.", "D": "Karıştırılan kavram: sonuç en sonda gelir."}, beceri="adımları sıralama", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("O", ["metin", "karşılaştırma", "üretme"], "metin", "Dinlenen iki hikâyede de kahramanlar kaybolan bir köpeği aramaktadır. Birinci hikâyede kahraman köpeği tek başına arar ve bulamaz. İkinci hikâyede kahraman komşularından yardım ister ve köpeği bulur.\n\n<b>İki hikâyeyi karşılaştıran en uygun cümle hangisidir?</b>",
  ["İki hikâyenin konusu aynı olsa da yardım isteyen kahraman amacına ulaşırken tek başına arayan ulaşamamıştır.", "İki hikâyede de kahramanlar köpeği bulamamıştır.", "İki hikâyenin konusu ve sonucu tamamen aynıdır.", "Birinci hikâyede kahraman yardım istemiş, ikincide istememiştir."], "A", "Karşılaştırma cümlesi benzerlik ve farkı birlikte verir.", "Konu ortak, yöntem ve sonuç farklıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ikincide bulunmuştur.", "C": "Ters ilişki: sonuç farklıdır.", "D": "Ters ilişki: tersi doğrudur."}, beceri="karşılaştırma cümlesi", mantik="K13 içerik üretme", baglam=True))
S.append(Q("K", ["metin", "karşılaştırma", "kavram"], "metin", "<b>İki farklı dinleme metnini karşılaştırmanın dinleyiciye en önemli katkısı hangisidir?</b>",
  ["Konuları farklı açılardan görmesini ve daha derin bir anlayış kazanmasını sağlar.", "Dinleme süresini kısaltır.", "Metinlerden birini dinlemeyi gereksiz kılar.", "Yalnızca ezber yapmayı kolaylaştırır."], "A", "Karşılaştırma, düşünmeyi zenginleştirir.", "Benzerlik ve farklılıklar konuya bütüncül bakışı sağlar.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreyle ilgisizdir.", "C": "Ters ilişki: iki metin de dinlenir.", "D": "Karıştırılan kavram: amaç anlamadır."}, beceri="karşılaştırmanın işlevi", mantik="K11 kavram"))
O = []
O.append(M("K", "resim", R + TB.strip(),
  [("a", "Tablodaki dört satırda kutup ve ova yaşamı arasındaki farkları yazınız.", "Konut: iglo/taş ev · Ulaşım: kızak/traktör · Giyim: kalın/ince · Besin: balık/buğday", 6),
   ("b", "Bu farkların ortak nedenini bir cümleyle yazınız.", "İklim ve doğa koşulları insanların yaşam biçimini belirler.", 6)],
  "a ve b doğru: 12 puan.", "a'da her satır 1,5; b 6 puan.", "Farklar belirlenememiş.", **W("V02")))
O.append(M("O", "resim", R + PD.strip(),
  [("a", "İki konuşmacının anlatım biçimini karşılaştırınız.", "A yavaş ve sakin; B hızlı ve heyecanlı", 6),
   ("b", "Hangi durumda B'nin anlatım biçiminin daha uygun olacağını yazınız.", "Örnek: Bir maç ya da yarışma anlatırken heyecan aktarmak için.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "İki belgeselin en çok süre ayırdığı konuları değerleriyle yazınız.", "Ay Avcısı Eskimolar: beslenme (8) · Ova Çocuk: oyunlar (7)", 6),
   ("b", "Barınma konusuna ayrılan süreleri karşılaştırıp farkı işlemle gösteriniz.", "6 - 3 = 3 dakika; Eskimolar'da daha uzun", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V04")))
O.append(M("Z", "resim", R + VN.strip(),
  [("a", "İki çocuğun yaşamındaki iki farkı ve üç ortak noktayı yazınız.", "Farklar: iglo/pamuk tarlası, kızak/traktör · Ortak: okul, aile, oyun", 5),
   ("b", "Karşılaştırmanın sonucunu bir cümleyle yazınız.", "Farklı ortamlarda yaşasalar da çocukların temel ihtiyaçları ve sevinçleri benzerdir.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında farklı ülkelerdeki ya da bölgelerdeki çocukların yaşamını anlatan iki belgesel, program veya hikâye dinlediğinizi düşününüz. Bu iki içeriği karşılaştıran bir yazı yazınız. Yazınızda en az üç ölçüt (konut, okul, oyun, beslenme vb.) belirleyerek benzer ve farklı yönleri açıklayınız ve karşılaştırmanın sonucunu belirtiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki içeriğin tanıtılması 6; en az üç ölçüt (her biri 4) 12; benzerlikler 10; farklılıklar 10; sonuç 6; en az 8 cümle 3; yazım-noktalama 6.", "Yazı yazılmamış.",
  puan=53, beklenen="İki içeriği en az üç ölçüte göre benzerlik ve farklılıklarıyla karşılaştıran ve bir sonuca varan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D10", "Dinledikleri Arasında Karşılaştırma", S, O, kok)
