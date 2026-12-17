"""7 · T.O.7.3 · Okuyacağı metnin içeriğine yönelik tahminde bulunabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.3"; MET = "Okuyacağı metnin içeriğine yönelik tahminde bulunabilme"
H = "1. Tema · 1-6. hafta · metnin içeriğini tahmin etme"
ETIKETLI = {}
TARIF = {
 "V01": "Kitap kapağı: bulutların üstünde tek başına uçan martı; aşağıda kıyıda sürü hâlinde martılar.",
 "V02": "Kitap kapağı: üst haznesinde az kum kalan kum saati; solunda spor ayakkabı ve kitap, sağında solmuş çiçek.",
 "V03": "Kitap kapağı: karlı tepede dalgalanan Türk bayrağı; tepeye uzanan tekerlek izleri; şafak renginde gökyüzü.",
 "V04": "Kitap kapağı: sokak lambası altında eskici arabası; arabada kolu kopuk oyuncak ayı ve saat; yanında kumbaralı çocuk gölgesi.",
 "V05": "Üç kare: toprağa düşen tohum; rüzgârda eğilen, çubukla desteklenen fidan; meyveli ağaç ve gölgesinde oturan çocuk.",
 "V06": "Gazete sayfası: kupa ve model uçakla duran Emre'nin fotoğrafı; altta dört arkadaşının fotoğrafı.",
 "V07": "Afiş: hedef tahtasının tam ortasına saplanmış ok; önünde koşu ayakkabıları ve kronometre.",
 "V08": "İki kare: kalabalık sınıfta telefonuna bakan yalnız Can; ikinci kare soru işaretli boş.",
 "V09": "Rafta dört kapak: roket ve yıldızlar; deniz feneri ve dalgalar; kale ve sancak; orman ve hayvan izleri.",
 "V10": "Tablette dergi kapağı: ortada telefon, çevresinde kızgın, şaşkın, gülen yüzler; telefondan çıkan zincir bir bileğe dolanmış.",
 "V11": "Kitap kapağı: dere üstünde ortası eksik tahta köprünün iki ucunda Elif ve Zeynep.",
 "G01": "Sütun grafik: 30 öğrencinin tahmin sonuçları: tamamen doğru 6, kısmen doğru 15, yanlış 9.",
 "V12": "Yol ayrımında Defne: solda karanlık yol, telefon ve zincir; sağda aydınlık yol, kitap, top ve iki arkadaş.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.3/"
bar(GK + "T7_O3_G01.png", ["Tamamen doğru", "Kısmen doğru", "Yanlış"], [6, 15, 9], "Kapaktan yapılan tahminlerin sonucu", 16, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {
"V01": "Görselde bir kitap kapağı vardır: bulutların üstünde tek başına süzülen bir martı; aşağıda kıyıda sürü hâlinde duran martılar. Kitabın adı kapakta yazılı değildir.\n\n",
"V02": "Görselde bir kitap kapağı vardır: ortada üst haznesinde çok az kum kalmış bir kum saati; kum saatinin solunda spor ayakkabı ve kitap, sağında solmuş bir çiçek.\n\n",
"V03": "Görselde bir kitap kapağı vardır: karlı bir tepenin üstünde dalgalanan Türk bayrağı; tepeye doğru kıvrılan karlı yolda tekerlek izleri; gökyüzü şafak rengindedir.\n\n",
"V04": "Görselde bir kitap kapağı vardır: sokak lambasının altında bir eskici arabası; arabada kolu kopuk eski bir oyuncak ayı ve kurmalı bir saat; arabanın yanında elinde kumbara tutan bir çocuğun gölgesi.\n\n",
"V05": "Görselde bir kitabın üç bölümünün kapak resimleri sırasıyla verilmiştir: 1 toprağa düşen bir tohum, 2 rüzgârda eğilen ve bir çubukla desteklenen fidan, 3 meyve veren büyük bir ağaç ve gölgesinde oturan bir çocuk.\n\n",
"V06": "Görselde bir gazete sayfası vardır. Başlıklar okunmamaktadır. Büyük fotoğrafta Emre bir kupa ve kırmızı bir model uçakla durmaktadır; alttaki küçük fotoğrafta sınıf arkadaşları onu alkışlamaktadır.\n\n",
"V07": "Görselde bir afiş vardır: büyük bir hedef tahtasının tam ortasına saplanmış bir ok; tahtanın önünde bağcıkları bağlanmış koşu ayakkabıları ve bir kronometre. Afişin yazı bandı boştur.\n\n",
"V08": "Görselde bir öykünün ilk ve son sayfa resimleri vardır: 1. karede Can, kalabalık sınıfta başı önde, elinde telefonla tek başına durmaktadır; arkadaşları kendi aralarındadır. 2. kare boş bırakılmış, yalnızca soru işareti konmuştur.\n\n",
"V09": "Görselde bir raftaki dört kitap kapağı soldan sağa sıralanmıştır: 1 roket ve yıldızlar, 2 deniz feneri ve dalgalar, 3 kale surları ve sancak, 4 orman ve toprakta hayvan izleri.\n\n",
"V10": "Görselde tablet ekranında bir dergi kapağı vardır: ortada parlayan bir telefon, çevresinde kızgın, şaşkın ve gülen yüz simgeleri; telefondan uzanan zincir halkaları bir çocuğun bileğine dolanmıştır.\n\n",
"V11": "Görselde bir kitap kapağı vardır: iki yamaç arasındaki derenin üstüne kurulan tahta köprünün iki ucunda Elif ve Zeynep durmaktadır; köprünün ortasındaki tahtalar henüz tamamlanmamıştır.\n\n",
"V12": "Görselde bir öykü kapağı vardır: Defne bir yol ayrımında durmaktadır. Sol yol karanlıktır, kenarında büyük bir telefon ve zincir vardır. Sağ yol aydınlıktır, kenarında kitap, top ve bir grup arkadaş vardır.\n\n",
}
def q(z, kal, v, kok_, o, ilke, veri, c, beceri, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + kok_, o, "A", ilke, veri, "Doğru cevap A'dır.", c, beceri=beceri, mantik=mantik, **k, **V(v))
S = []
S.append(q("K", ["kapak tahmini"], "V01", "<b>Bu kapaktan yola çıkılarak kitabın konusu hakkında yapılabilecek en güçlü tahmin hangisidir?</b>",
  ["Kalabalıktan ayrılıp kendi yolunu ve hayallerini izleyen bir kahramanın öyküsü", "Martıların beslenme alışkanlıklarını anlatan bilimsel bir metin", "Bir balıkçı köyünün tarihi", "Bulutların nasıl oluştuğunu anlatan bir yazı"], "Tahmin, kapaktaki ipuçlarının birlikte yorumlanmasıyla yapılır.", "Yalnız ve yüksekte uçan martı ile sürü zıtlığı.", {"B": "Dayanaksız tahmin: bilimsel ipucu yoktur.", "C": "Dayanaksız tahmin: köy görünmez.", "D": "Dar kapsam: yalnız buluta odaklanmıştır."}, "kapaktan tahmin", "K2 kapak"))
S.append(q("O", ["kapak tahmini", "öncüllü"], "V02", "I. Kitap zamanın hızla geçtiğini işleyebilir.\nII. Spor ayakkabı ve kitap, zamanı iyi değerlendirmeyi düşündürür.\nIII. Solmuş çiçek, kitabın yalnızca bahçecilik anlattığını gösterir.\n\n<b>Numaralanmış tahminlerden hangileri kapakla desteklenir?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "Simgeler mecaz anlamıyla yorumlanır.", "Az kalan kum ve solmuş çiçek zamanı, ayakkabı ve kitap değerlendirmeyi düşündürür.", {"B": "Dar kapsam: simge gerçek anlamda alınmış.", "C": "Dar kapsam: III yanlıştır.", "D": "Dar kapsam: III yanlıştır."}, "öncül değerlendirme", "K1 öncül", sabit_sira=True))
S.append(q("Z", ["kapak tahmini", "bağlam"], "V03", "<b>Kapaktaki hangi ipuçları kitabın Millî Mücadele ile ilgili olduğunu düşündürür?</b>",
  ["Tepedeki bayrak ve karlı yoldaki tekerlek izleri", "Gökyüzünün rengi ve bulutlar", "Kapağın büyüklüğü", "Kitabın kalınlığı"], "Tahmin ipucuna dayanmalıdır.", "Bayrak ve kağnı izleri.", {"B": "Dar kapsam: tek başına yetmez.", "C": "Doğru ama ilgisiz: ipucu değildir.", "D": "Doğru ama ilgisiz: görselde yoktur."}, "ipucu belirleme", "K8 ipucu", sabit_sira=True))
S.append(q("K", ["kapak tahmini", "uzun şıklı"], "V04", "<b>Kapağa dayanarak öykünün olay örgüsüyle ilgili yapılan tahminlerden hangisi en güçlüdür?</b>",
  ["Biriktirdiği parayla eskiciden eski bir oyuncak alan çocuğun, bu oyuncağın geçmişiyle ilgili bir sırrı keşfetmesi", "Bir çocuğun uzaya yolculuk ederek yeni gezegenler keşfetmesi", "Bir sınıfın futbol turnuvasında şampiyon olması", "Bir bilim insanının laboratuvarda yeni bir ilaç bulması"], "Tahmin kapaktaki öğeleri birleştirir.", "Eskici, eski oyuncak, kumbara.", {"B": "Dayanaksız tahmin.", "C": "Dayanaksız tahmin.", "D": "Dayanaksız tahmin."}, "olay örgüsü tahmini", "K13 örgü"))
S.append(q("O", ["sıralama"], "V05", "<b>Bölüm resimlerine göre kitabın ana konusu hakkında en uygun tahmin hangisidir?</b>",
  ["Zorluklarla büyüyen birinin zamanla başkalarına da yararlı hâle gelmesi", "Ağaçların hangi topraklarda yetiştiği", "Rüzgârın oluşumu", "Bir çocuğun meyve toplama oyunu"], "Bölümler arasındaki değişim konuyu gösterir.", "Tohum → desteklenen fidan → gölge veren ağaç.", {"B": "Dar kapsam: gerçek anlamda kalmış.", "C": "Dar kapsam: tek ögeye odaklanmış.", "D": "Dar kapsam: son kareye odaklanmış."}, "konu tahmini", "K7 gelişim"))
S.append(q("Z", ["sıralama", "bağlam"], "V05", "<b>2. bölümdeki destek çubuğu öyküde neyi simgeliyor olabilir?</b>",
  ["Zor zamanlarda kahramana yardım eden bir aile büyüğünü ya da öğretmeni", "Kahramanın düşmanını", "Bir doğa olayını", "Kitabın yazarını"], "Simge, bağlamına göre yorumlanır.", "Rüzgârda eğilen fidanı ayakta tutar.", {"B": "Ters ilişki: destek olur.", "C": "Karıştırılan kavram: rüzgâr doğa olayıdır.", "D": "Dayanaksız tahmin."}, "simge yorumu", "K10 simge"))
S.append(q("K", ["haber"], "V06", "<b>Gazete sayfasındaki haberin konusu ile ilgili en güçlü tahmin hangisidir?</b>",
  ["Emre'nin bir model uçak yarışmasında birincilik kazanması", "Emre'nin uçakla yurt dışına gitmesi", "Sınıfın futbol maçı kazanması", "Okulda yangın tatbikatı yapılması"], "Haber fotoğrafları konuyu tahmin etmeye yardım eder.", "Kupa ve model uçak.", {"B": "Dayanaksız tahmin: model uçaktır.", "C": "Dayanaksız tahmin: top yoktur.", "D": "Dayanaksız tahmin."}, "haber tahmini", "K9 haber"))
S.append(q("O", ["haber", "olumsuz"], "V06", "<b>Fotoğraflara dayanarak aşağıdakilerden hangisi tahmin edilemez?</b>",
  ["Yarışmanın hangi şehirde yapıldığı", "Emre'nin bir başarı kazandığı", "Arkadaşlarının bu başarıdan memnun olduğu", "Başarının model uçakla ilgili olduğu"], "Tahmin yalnızca ipuçlarına dayanır.", "Şehirle ilgili ipucu yoktur.", {"B": "Ters ilişki: kupa vardır.", "C": "Ters ilişki: alkışlıyorlar.", "D": "Ters ilişki: model uçak vardır."}, "olumsuz tahmin", "K3 olumsuz"))
S.append(q("Z", ["afiş"], "V07", "<b>Afişin yazı bandına gelecek metnin konusu en olası hangisidir?</b>",
  ["Hedefe odaklanıp düzenli çalışmanın başarı getirdiği", "Okçuluk malzemelerinin fiyatları", "Spor ayakkabısı nasıl bağlanır", "Saat tamiri"], "Afiş simgeleri ortak bir mesaj verir.", "Ortadaki ok, ayakkabı, kronometre.", {"B": "Dar kapsam: gerçek anlamda kalmış.", "C": "Dar kapsam: tek ögeye odaklanmış.", "D": "Dayanaksız tahmin."}, "afiş tahmini", "K11 afiş"))
S.append(q("K", ["öykü sonu", "uzun şıklı"], "V08", "<b>1. kareye göre öykünün sonu için yapılan tahminlerden hangisi öykünün sorununa en uygun çözümü sunar?</b>",
  ["Can'ın telefonunu cebine koyup arkadaşlarının yanına giderek onlarla sohbete katılması", "Can'ın telefonuyla daha uzun süre vakit geçirmesi", "Can'ın okulu değiştirmesi", "Can'ın arkadaşlarının da telefonlarına bakmaya başlaması"], "Son, öykünün sorununu çözmeye yöneliktir.", "Sorun: telefonla yalnızlaşma.", {"B": "Ters ilişki: sorun derinleşir.", "C": "Dayanaksız tahmin.", "D": "Ters ilişki: sorun yayılır."}, "son tahmini", "K14 son"))
S.append(q("O", ["eşleştirme"], "V09", "Kitapların adları \"Kayıp Şövalyenin Sancağı\", \"Ormanın Sessiz İzcisi\", \"Yıldızlara Yolculuk\" ve \"Fener Bekçisinin Günlüğü\"dür.\n\n<b>Kapaklar soldan sağa bu adlarla eşleştirildiğinde doğru sıralama hangisidir?</b>",
  ["Yıldızlara Yolculuk - Fener Bekçisinin Günlüğü - Kayıp Şövalyenin Sancağı - Ormanın Sessiz İzcisi", "Fener Bekçisinin Günlüğü - Yıldızlara Yolculuk - Ormanın Sessiz İzcisi - Kayıp Şövalyenin Sancağı", "Kayıp Şövalyenin Sancağı - Ormanın Sessiz İzcisi - Yıldızlara Yolculuk - Fener Bekçisinin Günlüğü", "Ormanın Sessiz İzcisi - Kayıp Şövalyenin Sancağı - Fener Bekçisinin Günlüğü - Yıldızlara Yolculuk"], "Kapak resmi başlıkla ilişkilidir.", "Roket, fener, kale, orman.", {"B": "Eşleştirme hatası.", "C": "Eşleştirme hatası.", "D": "Eşleştirme hatası."}, "kapak-başlık eşleştirme", "K6 eşleştirme", sabit_sira=True))
S.append(q("Z", ["dijital", "öncüllü"], "V10", "I. Dergideki yazı, telefonun duygularımızı etkilediğini işleyebilir.\nII. Zincir, telefonun bir bağımlılığa dönüşebileceğini simgeler.\nIII. Yazı, telefonların teknik özelliklerini tanıtmaktadır.\n\n<b>Numaralanmış tahminlerden hangileri kapakla desteklenir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Simgelerin mecaz anlamları değerlendirilir.", "Duygu yüzleri ve zincir.", {"B": "Dar kapsam: gerçek anlamda kalmış.", "C": "Dar kapsam: III yanlıştır.", "D": "Dar kapsam: III yanlıştır."}, "öncül değerlendirme", "K1b dijital öncül", sabit_sira=True))
S.append(q("K", ["köprü", "bağlam"], "V11", "<b>Köprünün ortasının tamamlanmamış olması öyküyle ilgili hangi tahmini destekler?</b>",
  ["İki arkadaş arasındaki bir kırgınlığın, ikisinin de çabasıyla giderilmeye çalışılacağı", "Öykünün köprü yapım tekniklerini anlattığı", "Derede balık tutulacağı", "İki kızın kardeş olduğu"], "Simge öykünün temasını gösterir.", "Karşılıklı el uzatma ve eksik köprü.", {"B": "Dar kapsam: gerçek anlamda kalmış.", "C": "Dayanaksız tahmin.", "D": "Dayanaksız tahmin."}, "simgeden tahmin", "K15 köprü"))
S.append(q("O", ["yol ayrımı"], "V12", "<b>Kapağa göre öykünün konusu hakkında en güçlü tahmin hangisidir?</b>",
  ["Defne'nin ekran bağımlılığına hayır diyerek arkadaşlarıyla ve kitaplarla dolu bir hayatı seçmesi", "Defne'nin yolunu kaybetmesi", "Defne'nin yeni bir telefon alması", "Defne'nin karanlıktan korkması"], "Zıt simgeler bir seçimi anlatır.", "Karanlık-telefon-zincir / aydınlık-kitap-arkadaş.", {"B": "Dar kapsam: gerçek anlamda kalmış.", "C": "Ters ilişki: telefon olumsuz simgedir.", "D": "Dar kapsam: tek ögeye odaklanmış."}, "seçim teması", "K16 seçim"))
T1 = "Kitabın adı: \"Dedemin Bavulu\". Arka kapak yazısı: \"Tavan arasında bulunan eski bir bavul, Selin'i dedesinin hiç anlatmadığı bir yolculuğun izine götürecekti...\""
S.append(Q("Z", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Bu bilgilere dayanarak yapılabilecek en uygun tahmin hangisidir?</b>",
  ["Selin'in bavuldaki eşyalardan yola çıkarak dedesinin geçmişini öğreneceği", "Selin'in yeni bir bavul satın alacağı", "Kitabın bavul yapımını anlattığı", "Selin'in dedesiyle tatile gideceği"], "A", "Ad ve arka kapak yazısı birlikte değerlendirilir.", "'Hiç anlatmadığı yolculuğun izi.'", "Doğru cevap A'dır.",
  {"B": "Dayanaksız tahmin.", "C": "Dar kapsam: gerçek anlamda.", "D": "Dayanaksız tahmin: geçmişe yöneliktir."}, beceri="arka kapaktan tahmin", mantik="K17 arka kapak", baglam=True))
T2 = "Okumadan önce tahminde bulunmak, okura metne bir soruyla girme imkânı verir. Okur, tahmininin doğru çıkıp çıkmadığını merak ederek okur; böylece dikkati artar, metni daha iyi anlar."
S.append(Q("K", ["metin", "ana fikir"], "metin", T2 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Okumadan önce tahminde bulunmak, okurun dikkatini ve anlamasını artırır.", "Tahminler her zaman doğru çıkar.", "Okurlar soru sormamalıdır.", "Metni anlamak için tahmin gereksizdir."], "A", "Metin tahminin okumaya katkısını anlatır.", "'Dikkati artar, daha iyi anlar.'", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: doğruluk merak edilir.", "C": "Ters ilişki: soruyla girilir.", "D": "Ters ilişki: metne aykırıdır."}, beceri="ana fikir", mantik="K12 ana fikir", sabit_sira=True))
T3 = "(I) Kapakta yağmurda şemsiyesini bir yaşlıya tutan çocuk var; bu kitap yardımlaşmayı anlatıyor olabilir. (II) Başlık \"Son Tren\" olduğuna göre öykü bir yolculukla ilgili olabilir. (III) Kitabın sayfa sayısı 120 olduğuna göre öykü kesinlikle mutlu sonla biter. (IV) Arka kapakta \"gizemli mektup\" ifadesi geçtiğine göre öyküde bir sır çözülecek olabilir."
S.append(Q("O", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerin hangisinde dayanaksız bir tahmin yapılmıştır?</b>",
  ["III", "I", "II", "IV"], "A", "Tahmin içerikle ilgili ipuçlarına dayanmalıdır.", "Sayfa sayısı sonu göstermez; 'kesinlikle' aşırıdır.", "Doğru cevap A'dır.",
  {"B": "Dayanaklı: kapak ipucu.", "C": "Dayanaklı: başlık ipucu.", "D": "Dayanaklı: arka kapak ipucu."}, beceri="dayanaksız tahmin", mantik="K18 dayanaksız"))
T4 = "Ece, \"Kırık Kanatlı Serçe\" adlı kitabın kapağına bakarak öykünün yaralı bir kuşu iyileştiren bir çocuğu anlatacağını tahmin etmiştir. Kitabı okuyunca öykünün, sakatlığına rağmen koşu yarışına katılan bir çocuğu anlattığını görmüştür."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T4 + "\n\n<b>Ece'nin bu deneyiminden çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Tahminler okurken sınanır ve gerektiğinde metindeki bilgilere göre düzeltilir.", "Tahmin yapmak okumayı olumsuz etkiler, bu yüzden hiç yapılmamalıdır.", "Kitap adları her zaman gerçek anlamda kullanılır.", "Okur tahminini değiştirmemeli, metni kendi tahminine göre yorumlamalıdır."], "A", "Tahmin okuma sürecinde gözden geçirilir.", "'Kırık kanat' mecazdır; tahmin düzeltilmiştir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: tahmin yararlıdır.", "C": "Ters ilişki: mecazdır.", "D": "Ters ilişki: tahmin düzeltilmelidir."}, beceri="tahmini sınama", mantik="K19 sınama", baglam=True))
T5 = "Bir haber metninin başlığı: \"Köyün Çocukları Bu Kez Okula Teleferikle Gidecek\""
S.append(Q("K", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Bu başlığa dayanarak haberin içeriğiyle ilgili hangisi tahmin edilebilir?</b>",
  ["Köy ile okul arasında ulaşımı zorlaştıran engebeli bir arazi bulunduğu", "Haberin bir masal olduğu", "Çocukların okula hiç gitmediği", "Teleferiğin şehir merkezinde bulunduğu"], "A", "Başlıktaki sözcükler içerik hakkında ipucu verir.", "Teleferik engebeli arazide kullanılır.", "Doğru cevap A'dır.",
  {"B": "Dayanaksız tahmin: haberdir.", "C": "Ters ilişki: okula gidecekler.", "D": "Dayanaksız tahmin: köydür."}, beceri="başlıktan tahmin", mantik="K20 başlık", baglam=True))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte 30 öğrencinin bir kitabın kapağına bakarak yaptığı tahminlerin, kitap okunduktan sonraki sonuçları verilmiştir: tamamen doğru 6, kısmen doğru 15, yanlış 9.\n\nI. Öğrencilerin yarısının tahmini kısmen doğru çıkmıştır.\nII. Tahmini en az kısmen doğru çıkan öğrencilerin oranı %70'tir.\nIII. Tahmini yanlış çıkan öğrenciler, tamamen doğru tahmin edenlerden azdır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Değerler 30'a göre hesaplanır.", "15/30 yarı; 21/30 = %70; 9 > 6.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: 9 > 6.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="grafik öncül", mantik="K4 grafik", sabit_sira=True, **V("G01")))
O = []
O.append(M("K", "resim", R + D["V08"].strip(),
  [("a", "1. karedeki durumu ve öykünün olası sorununu yazınız.", "Can kalabalıkta telefonla yalnız; sorun: ekran yüzünden yalnızlaşma", 6),
   ("b", "Boş bırakılan 2. kare için bir son tahmini yazınız ve gerekçelendiriniz.", "Gerekçeli son tahmini (örnek: telefonu bırakıp arkadaşlarına katılır)", 6)],
  "a ve b doğru: 12 puan.", "a 6; b tahmin 3, gerekçe 3.", "Tahmin yapılmamış.", **W("V08")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Kapaktaki üç simgenin neyi düşündürdüğünü yazınız.", "Kum saati: zamanın geçişi · ayakkabı ve kitap: zamanı değerlendirme · solmuş çiçek: kaybedilen zaman", 6),
   ("b", "Kitap için uygun bir ad öneriniz ve konusunu bir cümleyle tahmin ediniz.", "Örnek: Kum Saati; zamanın kıymetini geç anlayan bir genç", 6)],
  "a ve b doğru: 12 puan.", "a her simge 2; b ad 2, konu 4.", "Simgeler yorumlanmamış.", **W("V02")))
O.append(M("O", "resim", R + D["V11"].strip(),
  [("a", "Kapaktaki köprü ve iki kızın duruşu öykü hakkında ne düşündürüyor?", "İki arkadaş arasında bir kopukluk; barışma çabası", 6),
   ("b", "Öyküde köprünün nasıl tamamlanacağını tahmin eden iki cümle yazınız.", "Gerekçeli iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Tahmin yapılmamış.", **W("V11")))
O.append(M("Z", "resim", R + D["V12"].strip(),
  [("a", "İki yolun neyi simgelediğini yazınız.", "Sol: ekran bağımlılığı, yalnızlık · Sağ: okuma, oyun, arkadaşlık", 5),
   ("b", "Öykünün başlığını tahmin edip bir cümleyle gerekçelendiriniz.", "Örnek: Hayır Diyebilmek; Defne karanlık yolu reddediyor.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Simgeler yorumlanmamış.", **W("V12")))
O.append(M("Z", "metin", "Okuyacağınız bir kitabın yalnızca adını ve kapağını gördüğünüzü düşününüz: Kitabın adı \"Pusulasız Yolculuk\", kapağında sisli bir denizde küçük bir kayık ve kayığın içinde bir harita tutan iki çocuk vardır. Bu bilgilere dayanarak kitabın konusu, kahramanları, karşılaşacakları sorun ve olası sonu hakkında tahminlerinizi yazınız. Her tahmininizi kapaktaki ya da addaki bir ipucuna dayandırınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konu tahmini ve ipucu 10; kahramanlar 8; sorun tahmini 10; son tahmini 10; her tahminin ipucuna dayanması 4; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Konu, kahraman, sorun ve son hakkında ipuçlarına dayalı tahminler içeren en az 8 cümlelik yazı.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O3", "Metin İçeriğini Tahmin", S, O, kok)
