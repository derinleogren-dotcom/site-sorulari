"""6 · T.Y.6.17 · Yazısında düşünceyi geliştirme yollarını kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.17"; MET = "Yazısında düşünceyi geliştirme yollarını kullanabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · düşünceyi geliştirme yolları"
ETIKETLI = {}
TARIF = {
 "V01": "Can kırmızı alet çantasının yanında; bölmelerde sözlük kitabı, madde listesi, terazi, sütun grafik, tırnak işareti, yaklaşık işaretli iki daire.",
 "V02": "Solda dört paragraf kutusu: sayı kutucukları, tırnak, iglo ve kutu, madde noktaları; sağda yukarıdan aşağı kişi, sütun grafik, üç çizgi, terazi kolu; arada eşleştirme noktaları.",
 "V03": "İki kâğıt: solda dört kısa satır ve kenarda iki kırmızı soru işareti; sağda sarı, yeşil, mavi vurgulu satırlar eklenmiş metin ve yıldız.",
 "V04": "Ali masada; kar tanesi simgeli en yüksek koyu mavi sütunlu üç sütunlu grafik; oktan sonra defterde aynı renkle vurgulanmış bir satır.",
 "V05": "Gruplu sütun grafik, ilk taslak/son metin: örnekleme 12/20, tanımlama 8/14, karşılaştırma 5/11, sayısal veri 2/9, tanık gösterme 1/6.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
AC = "Görselde Can, bir yazarın araç çantası olarak çizilmiş kırmızı bir çantanın yanında durmaktadır. Çantanın altı bölmesinde şu simgeler vardır: sözlük kitabı (tanımlama), madde listesi (örnekleme), terazi (karşılaştırma), sütun grafik (sayısal veri), tırnak işareti (tanık gösterme) ve aralarında \"≈\" işareti bulunan iki daire (benzetme).\n\n"
ES = "Görselde solda numaralanmış dört paragraf kutusu vardır; her kutunun başında bir ipucu simgesi bulunur: 1. kutuda sayı kutucukları, 2. kutuda tırnak işareti, 3. kutuda yan yana iglo ve kerpiç ev, 4. kutuda madde noktaları. Sağda yukarıdan aşağıya dört teknik simgesi vardır: bir kişi (tanık gösterme), sütun grafik (sayısal veri), alt alta üç çizgi (örnekleme) ve terazi kolu (karşılaştırma).\n\n"
TS = "Görselde aynı yazının iki hâli vardır. Soldaki ilk taslak dört kısa, genel satırdan oluşur; kenarında öğretmenin koyduğu iki kırmızı soru işareti (\"Örnek nerede?\", \"Kanıt nerede?\") vardır. Sağdaki son metinde satır aralarına sarı (örnek), yeşil (sayısal veri) ve mavi (alıntı) renkle vurgulanmış satırlar eklenmiştir; köşede yıldız vardır.\n\n"
AL = "Görselde Ali masasında oturmaktadır. Önünde Eskimoların mevsimlere göre avlanma günlerini gösteren üç sütunlu bir grafik vardır; kar tanesi simgeli (kış) koyu mavi sütun en yüksektir, diğer iki sütun daha kısadır. Grafikten deftere doğru bir ok çizilmiştir; defterde bir satır aynı koyu mavi renkle vurgulanmıştır.\n\n"
GR = "Grafikte bir sınıfın 28 bilgilendirici yazısında düşünceyi geliştirme yollarının ilk taslakta ve son metinde kaç yazıda kullanıldığı verilmiştir: örnekleme 12/20, tanımlama 8/14, karşılaştırma 5/11, sayısal veri 2/9, tanık gösterme 1/6."
S = []
S.append(Q("K", ["görselli", "teknik seçimi", "bağlam"], "resim", R + AC + "Can, yazısında \"Kutup bölgesinde kışın sıcaklık eksi 50 dereceye kadar düşer.\" bilgisini kullanacaktır.\n\n<b>Can bu cümleyle çantadaki hangi araçtan yararlanmış olur?</b>",
  ["Sütun grafik", "Sözlük kitabı", "Tırnak işareti", "Terazi"], "A", "Sayı içeren bilgi sayısal veridir.", "Eksi 50 derece.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tanımlamadır.", "C": "Karıştırılan kavram: tanık göstermedir.", "D": "Karıştırılan kavram: karşılaştırmadır."}, beceri="teknik belirleme", mantik="K8 araç", **V("V01")))
S.append(Q("O", ["görselli", "teknik seçimi"], "resim", R + AC + "<b>Tırnak işareti simgeli araç kullanılarak yazılmış cümle hangisidir?</b>",
  ["Kutup araştırmacısı Nansen, \"Buz, insana sabrı öğretir.\" der.", "İglo, kar bloklarından yapılmış kubbe biçimli bir evdir.", "İglo bir kar topu gibi yuvarlaktır.", "Eskimolar fok, balina ve balık avlar."], "A", "Tanık gösterme bir uzmanın sözünü aktarır.", "Alıntı ve kaynak kişi.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tanımlamadır.", "C": "Karıştırılan kavram: benzetmedir.", "D": "Karıştırılan kavram: örneklemedir."}, beceri="teknik tanıma", mantik="K1 tanık", **V("V01")))
S.append(Q("Z", ["görselli", "teknik seçimi", "uzun şıklı"], "resim", R + AC + "<b>Aşağıdaki cümlelerin hangisinde çantadaki araçlardan ikisi birlikte kullanılmıştır?</b>",
  ["Norveç'te kışın gün yalnızca 5 saat sürerken Mısır'da 11 saate yakındır.", "Fiyort, buzulların oyduğu vadilere denizin dolmasıyla oluşan körfezdir.", "Kuzey ışıkları gökyüzünde dalgalanan renkli bir perde gibidir.", "Kutup hayvanlarına kutup ayısı, fok ve kutup tilkisi örnek verilebilir."], "A", "Bir cümlede birden fazla yol kullanılabilir.", "A'da sayısal veri ve karşılaştırma vardır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız tanımlamadır.", "C": "Eksik adım: yalnız benzetmedir.", "D": "Eksik adım: yalnız örneklemedir."}, beceri="çoklu teknik", mantik="K10 çoklu", **V("V01")))
S.append(Q("K", ["görselli", "eşleştirme"], "resim", R + ES + "<b>2. paragraf kutusu sağdaki hangi simgeyle eşleşir?</b>",
  ["Kişi", "Sütun grafik", "Alt alta üç çizgi", "Terazi kolu"], "A", "Tırnak alıntıdır, alıntı tanık göstermedir.", "Tırnak → kişi.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1. kutu ile eşleşir.", "C": "Karıştırılan kavram: 4. kutu ile eşleşir.", "D": "Karıştırılan kavram: 3. kutu ile eşleşir."}, beceri="eşleştirme", mantik="K2 eşleştirme", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "eşleştirme", "öncüllü"], "resim", R + ES + "I. 1. kutu sütun grafikle eşleşir.\nII. 3. kutu terazi koluyla eşleşir.\nIII. 4. kutu kişi simgesiyle eşleşir.\n\n<b>Numaralanmış eşleştirmelerden hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "İpucu simgesi tekniği gösterir.", "Sayı→grafik, iki nesne→terazi, madde→liste.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: madde noktaları örneklemedir.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="eşleştirme denetimi", mantik="K3 öncül", sabit_sira=True, **V("V02")))
S.append(Q("Z", ["görselli", "eşleştirme", "bağlam"], "resim", R + ES + "<b>3. paragraf kutusu için yazılmış en uygun cümle hangisidir?</b>",
  ["İglo soğuğa karşı kalın kar duvarlarıyla korurken kerpiç ev sıcağa karşı kalın toprak duvarlarıyla korur.", "İglo yaklaşık iki saatte yapılabilir.", "Bir Eskimo, \"İglom benim kalemdir.\" demiştir.", "İglo, kerpiç ev, çadır ve kulübe geleneksel ev örnekleridir."], "A", "İki nesne ve terazi karşılaştırmadır.", "İglo ve kerpiç ev karşılaştırılmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sayısal veridir.", "C": "Karıştırılan kavram: tanık göstermedir.", "D": "Karıştırılan kavram: örneklemedir."}, beceri="kutuya uygun cümle", mantik="K9 kutu", **V("V02")))
S.append(Q("K", ["görselli", "taslak geliştirme"], "resim", R + TS + "<b>Son metnin ilk taslağa göre güçlü olmasının nedeni hangisidir?</b>",
  ["Genel yargılar örnek, sayısal veri ve alıntıyla desteklenmiştir.", "Metin kısaltılmıştır.", "Başlık değiştirilmiştir.", "Soru işaretleri metne eklenmiştir."], "A", "Düşünceyi geliştirme yolları yargıyı somutlaştırır.", "Sarı, yeşil, mavi eklemeler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uzamıştır.", "C": "Görsel yanlış okunmuş: başlık görünmez.", "D": "Görsel yanlış okunmuş: soru işaretleri öğretmenindir."}, beceri="taslak karşılaştırma", mantik="K5 taslak", **V("V03")))
S.append(Q("O", ["görselli", "taslak geliştirme", "olumsuz"], "resim", R + TS + "<b>Son metne yapılan eklemelere göre aşağıdaki yollardan hangisinin kullanıldığı söylenemez?</b>",
  ["Benzetme", "Örnekleme", "Sayısal veri", "Tanık gösterme"], "A", "Renkler kullanılan yolları gösterir.", "Sarı örnek, yeşil sayı, mavi alıntı.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: sarıdır.", "C": "Görsel yanlış okunmuş: yeşildir.", "D": "Görsel yanlış okunmuş: mavidir."}, beceri="olumsuz yargı", mantik="K4 olumsuz", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "taslak geliştirme", "bağlam"], "resim", R + TS + "İlk taslakta \"Kutup bölgelerinde yaşam çok zordur.\" cümlesinin yanında \"Kanıt nerede?\" soru işareti vardır.\n\n<b>Bu cümleden sonra eklenecek en uygun yeşil satır hangisidir?</b>",
  ["Kışın sıcaklık eksi 50 dereceye kadar düşer ve güneş aylarca doğmaz.", "Kutup bölgeleri çok güzeldir.", "Bir gezgin, \"Kutup beni büyüledi.\" demiştir.", "Kutupta penguen gibi hayvanlar yaşar."], "A", "Yeşil satır sayısal kanıttır.", "Eksi 50 derece ve aylarca.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kanıt değildir.", "C": "Karıştırılan kavram: mavi alıntıdır; zorluğu kanıtlamaz.", "D": "Karıştırılan kavram: sarı örnektir."}, beceri="kanıt ekleme", mantik="K11 kanıt", baglam=True, **V("V03")))
S.append(Q("K", ["görselli", "veriden cümle"], "resim", R + AL + "<b>Ali'nin defterindeki vurgulu satırda yazması en olası cümle hangisidir?</b>",
  ["Eskimolar en çok kış aylarında avlanır.", "Eskimolar yazın hiç avlanmaz.", "Eskimolar ilkbaharda en çok avlanır.", "Eskimolar her mevsim eşit gün avlanır."], "A", "Vurgu rengi en yüksek sütunla aynıdır.", "Kar tanesi simgeli koyu mavi sütun en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: yaz sütunu vardır.", "C": "Görsel yanlış okunmuş: kış en yüksektir.", "D": "Görsel yanlış okunmuş: sütunlar farklıdır."}, beceri="veriden cümle", mantik="K15 veri", **V("V04")))
S.append(Q("O", ["görselli", "veriden cümle", "uzun şıklı"], "resim", R + AL + "<b>Ali'nin grafikten yararlanarak yazısını geliştirmesi hangi amaca hizmet eder?</b>",
  ["Eskimoların yaşamının mevsimlere bağlı olduğu düşüncesini somut verilerle destekleyerek okuru ikna etmek", "Yazıyı daha renkli göstermek için defterini boyamak", "Okura matematik sorusu sormak ve yanıtı bulmasını beklemek", "Grafikteki sütunların renklerini okura tanıtmak"], "A", "Sayısal veri düşünceye inandırıcılık katar.", "Grafikten deftere ok.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç süs değildir.", "C": "Doğru ama ilgisiz: amaç değildir.", "D": "Dar kapsam: içerik değildir."}, beceri="amaç belirleme", mantik="K12 amaç", **V("V04")))
S.append(Q("Z", ["grafikli", "gelişim"], "grafik", GR + "\n\n<b>İlk taslaktan son metne en fazla artış hangi yolda olmuştur?</b>",
  ["Örnekleme", "Sayısal veri", "Tanımlama", "Tanık gösterme"], "A", "Her yol için fark hesaplanır.", "Artışlar: örnekleme 8, tanımlama 6, karşılaştırma 6, sayısal veri 7, tanık 5.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 7, 8'den azdır.", "C": "İşlem hatası: 6'dır.", "D": "İşlem hatası: 5'tir."}, beceri="grafik hesap", mantik="K16 artış", **V("V05")))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. Son metinde yazıların yarısından fazlasında tanımlama kullanılmıştır.\nII. Sayısal veri kullanan yazı sayısı dört katından fazla artmıştır.\nIII. İlk taslakta en az kullanılan yol tanık göstermedir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["II ve III", "Yalnız I", "I ve II", "I, II ve III"], "A", "Değerler 28 yazıya göre değerlendirilir.", "14 = 14 (yarısı, fazlası değil); 9 > 8; 1 en az.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 14 yarıdır.", "C": "İşlem hatası: I yanlıştır.", "D": "İşlem hatası: I yanlıştır."}, beceri="grafik öncül", mantik="K14 öncül grafik", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "yorum"], "grafik", GR + "\n\n<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Öğrenciler yazılarını gözden geçirirken düşünceyi geliştirme yollarına daha çok başvurmuştur.", "Son metinde tanık gösterme en çok kullanılan yol olmuştur.", "İlk taslakta hiçbir yazıda sayısal veri kullanılmamıştır.", "Son metinde bütün yazılarda örnekleme kullanılmıştır."], "A", "Bütün yollar son metinde artmıştır.", "Her sütun çiftinde yeşil daha yüksektir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: en az kullanılandır.", "C": "Görsel yanlış okunmuş: 2 yazıda vardır.", "D": "İşlem hatası: 20/28'dir."}, beceri="grafik genelleme", mantik="K13 genelleme", **V("V05")))
T1 = "(I) Fiyort, buzulların oyduğu derin vadilere denizin dolmasıyla oluşan dar ve uzun körfezdir. (II) Norveç'te bin binden fazla fiyort bulunur. (III) Fiyortların yamaçları, gökyüzüne uzanan dev duvarlar gibidir. (IV) Coğrafyacı Ayşe Yılmaz'a göre \"Fiyortlar, buzul çağının bugüne bıraktığı imzalardır.\""
S.append(Q("Z", ["metin", "öncüllü"], "metin", T1 + "\n\n<b>Numaralanmış cümlelerde kullanılan düşünceyi geliştirme yolları sırasıyla hangisidir?</b>",
  ["Tanımlama - sayısal veri - benzetme - tanık gösterme", "Örnekleme - tanımlama - karşılaştırma - benzetme", "Tanımlama - örnekleme - tanık gösterme - benzetme", "Benzetme - sayısal veri - tanımlama - örnekleme"], "A", "Her cümlenin yolu ayrı belirlenir.", "Tanım, 'binden fazla', 'gibi', alıntı.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I tanımdır.", "C": "Karıştırılan kavram: II sayısaldır.", "D": "Karıştırılan kavram: I tanımdır."}, beceri="yol belirleme", mantik="K17 sıralı yollar", sabit_sira=True))
T2 = "Çocukların okula gidiş yolları ülkeden ülkeye değişir. Örneğin Endonezya'da bazı çocuklar ip köprülerden geçer, Kenya'da kilometrelerce yürür, Norveç'te ise kayakla okula ulaşır."
S.append(Q("K", ["metin", "çıkarım"], "metin", T2 + "\n\n<b>Bu paragrafta düşünceyi geliştirmek için ağırlıklı olarak hangi yola başvurulmuştur?</b>",
  ["Örnekleme", "Tanımlama", "Tanık gösterme", "Benzetme"], "A", "'Örneğin' ile somut durumlar sıralanmıştır.", "Endonezya, Kenya, Norveç örnekleri.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tanım yoktur.", "C": "Karıştırılan kavram: alıntı yoktur.", "D": "Karıştırılan kavram: 'gibi' yoktur."}, beceri="yol belirleme", mantik="K6 örnekleme", sabit_sira=True))
T3 = "Ece, \"Ova çocukları doğayla iç içe yaşar.\" cümlesini yazmış, ancak paragrafı bu tek cümleden ibaret kalmıştır."
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", T3 + "\n\n<b>Ece'nin düşüncesini geliştirmek için yazabileceği en uygun devam hangisidir?</b>",
  ["Sabahları hayvanları otlatmaya götürür, öğlen dere kenarında oyun oynar, akşam bahçeden sebze toplarlar; tıpkı bir ağacın kökleri gibi toprağa bağlıdırlar.", "Ova, düz ve geniş arazi parçasıdır; ovalar genellikle tarıma elverişlidir ve verimlidir.", "Ben de bir gün ovada yaşamak isterim; çünkü şehirde yaşamak çok sıkıcı ve yorucu.", "Ova çocukları doğayla iç içe yaşar; ova çocukları gerçekten de doğayla iç içedir."], "A", "Yargı örnek ve benzetmeyle desteklenir.", "Günlük örnekler ve ağaç benzetmesi.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ovayı tanımlar, çocukları anlatmaz.", "C": "Doğru ama ilgisiz: kişisel istektir.", "D": "Ters ilişki: tekrardır."}, beceri="düşünce geliştirme", mantik="K18 geliştirme", baglam=True))
T4 = "Bilgilendirici bir yazıda düşünceyi geliştirme yolları, yapı ustasının tuğlaları gibidir. Usta tek bir tuğlayla duvar öremez; yazar da tek bir yargıyla okuru ikna edemez. Örnek, tanım, karşılaştırma ve sayılar bir araya geldiğinde yazı sağlam bir yapıya kavuşur."
S.append(Q("Z", ["metin", "ana fikir"], "metin", T4 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Düşünceyi geliştirme yollarının birlikte kullanılması yazıyı güçlü ve inandırıcı kılar.", "Yapı ustaları yazar gibidir.", "Bilgilendirici yazılarda yalnızca örnek kullanılmalıdır.", "Tek bir yargı okuru ikna etmeye yeter."], "A", "Benzetme ana fikre hizmet eder.", "'Bir araya geldiğinde sağlam yapı'.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: benzetmenin kendisidir.", "C": "Aşırı genelleme: birden çok yol önerilir.", "D": "Ters ilişki: metne aykırıdır."}, beceri="ana fikir", mantik="K7 ana fikir", sabit_sira=True))
T5 = "Kutup tilkisinin kürkü kışın beyaz, yazın kahverengidir."
S.append(Q("K", ["metin", "bağlam"], "metin", "Bir öğrenci şu cümleyi yazmıştır: \"" + T5 + "\"\n\n<b>Bu cümleyi karşılaştırma yoluyla geliştiren seçenek hangisidir?</b>",
  ["Kar tavşanı da kutup tilkisi gibi mevsime göre renk değiştirir; ancak tavşanın kulak uçları yıl boyu siyah kalır.", "Kutup tilkisinin kürkü çok yumuşaktır.", "Kutup tilkileri yaklaşık 3-6 kilogram ağırlığındadır.", "Biyolog Kaya, \"Tilkinin kürkü doğanın kamuflajıdır.\" der."], "A", "Karşılaştırma iki varlığı birlikte ele alır.", "Tilki ve tavşan benzerlik-farklılık.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: betimlemedir.", "C": "Karıştırılan kavram: sayısal veridir.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="karşılaştırmayla geliştirme", mantik="K19 karşılaştırma", baglam=True))
T6 = "\"Mısır'daki piramitler çok büyüktür.\""
S.append(Q("O", ["metin", "bağlam"], "metin", "Defne yazısında şu genel yargıyı kullanmıştır: " + T6 + "\n\n<b>Bu yargıyı sayısal veriyle destekleyen cümle hangisidir?</b>",
  ["Keops Piramidi'nin yüksekliği yaklaşık 140 metredir; bu, 45 katlı bir binaya denktir.", "Piramitler dağlar gibi gökyüzüne yükselir.", "Bir tarihçi, \"Piramitler insan emeğinin anıtıdır.\" der.", "Piramit, tabanı kare olan ve yanları üçgen biçiminde birleşen yapıdır."], "A", "Sayısal veri yargıyı ölçülebilir kılar.", "140 metre, 45 kat.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: benzetmedir.", "C": "Karıştırılan kavram: tanık göstermedir.", "D": "Karıştırılan kavram: tanımlamadır."}, beceri="sayısal veriyle destek", mantik="K20 sayısal"))
O = []
O.append(M("K", "resim", R + ES.strip(),
  [("a", "Dört paragraf kutusunu sağdaki teknik simgeleriyle eşleştiriniz.", "1-sütun grafik (sayısal veri) · 2-kişi (tanık) · 3-terazi (karşılaştırma) · 4-üç çizgi (örnekleme)", 6),
   ("b", "\"Kutup bölgesi\" konusunda 4. kutunun tekniğine uygun bir cümle yazınız.", "Örnek: Kutup bölgesinde kutup ayısı, fok, penguen gibi hayvanlar yaşar.", 6)],
  "a ve b doğru: 12 puan.", "a her eşleşme 1,5; b 6.", "Eşleştirme yapılamamış.", **W("V02")))
O.append(M("O", "resim", R + TS.strip(),
  [("a", "Son metne eklenen üç renk vurgusunun gösterdiği düşünceyi geliştirme yollarını yazınız.", "Sarı: örnekleme · yeşil: sayısal veri · mavi: tanık gösterme (alıntı)", 6),
   ("b", "\"Çöl hayatı zordur.\" yargısını sarı ve yeşil vurguya uygun iki cümleyle destekleyiniz.", "Bir örnek cümlesi ve bir sayısal veri cümlesi", 6)],
  "a ve b doğru: 12 puan.", "a her yol 2; b her cümle 3.", "Renkler yorumlanamamış.", **W("V03")))
O.append(M("O", "grafik", GR,
  [("a", "Her yolun ilk taslaktan son metne artışını yazınız.", "Örnekleme 8, tanımlama 6, karşılaştırma 6, sayısal veri 7, tanık gösterme 5", 6),
   ("b", "Son metinde en az kullanılan yolu ve bu yolu kullanmanın yazıya bir katkısını yazınız.", "Tanık gösterme; uzman görüşü yazıyı inandırıcı kılar.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b yol 2, katkı 4.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + AC.strip(),
  [("a", "Çantadaki altı aracın hangi düşünceyi geliştirme yollarını simgelediğini yazınız.", "Tanımlama, örnekleme, karşılaştırma, sayısal veri, tanık gösterme, benzetme", 5),
   ("b", "\"Kuzey ışıkları\" konusunda benzetme ve tanımlama yollarıyla birer cümle yazınız.", "Bir benzetme ('gibi') ve bir tanım cümlesi", 6)],
  "a ve b doğru: 11 puan.", "a 5; b her cümle 3.", "Araçlar yorumlanamamış.", **W("V01")))
O.append(M("Z", "metin", "\"Farklı ülkelerde çocukluk\" konulu bilgilendirici bir yazı yazınız. Yazınızda en az dört farklı düşünceyi geliştirme yolu kullanınız (tanımlama, örnekleme, karşılaştırma, sayısal veri, tanık gösterme, benzetme). Kullandığınız her yolun altını çiziniz ve yanına adını yazınız. Yazınız giriş, gelişme ve sonuç bölümlerinden oluşsun ve en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört farklı yolun doğru kullanımı (her biri 6) 24; yolların doğru adlandırılması 8; giriş-gelişme-sonuç 10; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="En az dört düşünceyi geliştirme yolu doğru kullanılmış ve adlandırılmış, bölümlü, en az 8 cümlelik bilgilendirici yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y17", "Düşünceyi Geliştirme Yolları", S, O, kok)
