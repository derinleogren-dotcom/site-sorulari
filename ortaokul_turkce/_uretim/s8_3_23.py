"""8 · T.8.3.23 · Metinler arası karşılaştırma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.23"; MET = "Metinler arasında karşılaştırma yapar."; H = "2. Tema · metinleri karşılaştırma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Metinler; konu, ana fikir, dil ve anlatım, uzunluk gibi yönlerden karşılaştırılır. Aynı eserin farklı çevirileri sözcük seçimi, akıcılık ve aslına bağlılık bakımından; farklı baskıları ise kapak, resim, sayfa sayısı, biçim (basılı/dijital) bakımından farklılık gösterebilir. Karşılaştırmada benzerlikler ve farklılıklar birlikte belirtilir."
q, t = yapici(K, ILKE, "metinleri karşılaştırma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["baskı"], "V01", "", "<b>Masadaki iki kitapla ilgili hangisi söylenebilir?</b>",
  ["Aynı eserin farklı baskılarıdır; kapak tasarımı ve resim bakımından farklılık gösterirler.", "İki farklı yazarın farklı eserleridir.", "İkisi de aynı yıl basılmıştır.", "İkisinin de kapağı resimsizdir."], "Eski/yeni baskı.",
  {"B": "Aynı eser.", "C": "Eski-yeni.", "D": "Biri resimli."}, "K1 baskı farkı"))
S.append(q("O", ["çeviri"], "V02", "", "<b>Görseldeki iki çeviri sayfasının karşılaştırılmasından hangisi çıkarılabilir?</b>",
  ["Aynı metin farklı çevirmenlerce farklı uzunlukta aktarılabilir.", "İki çevirinin kelime sayısı aynıdır.", "İkinci sayfa farklı bir eserdir.", "Çevirilerde resim kullanılmaz."], "5/9 satır.",
  {"B": "Değil.", "C": "Aynı resim.", "D": "Kedi var."}, "K2 çeviri uzunluğu"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Baskılar yeniledikçe sayfa sayısı sürekli artmıştır.", "En kalın baskı resimli 2020 baskısıdır.", "1985 baskısı en ince baskıdır.", "2020 baskısı 1950 baskısından 40 sayfa fazladır."], "320→280 düşüş.",
  {"B": "360.", "C": "280.", "D": "40."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["kaynak"], "V04", "", "<b>Ali'nin masasındaki araçlar dikkate alındığında yaptığı çalışma hangisi olabilir?</b>",
  ["Bir eserin iki çevirisini aslıyla ve birbiriyle karşılaştırmak", "Bir romanı ezberlemek", "Harita çizmek", "Kitap kapağı tasarlamak"], "Büyüteç, sözlük, küre.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 karşılaştırma çalışması"))
S.append(q("O", ["gruplu"], "V06", "", "<b>Grafiğe göre iki çeviriyle ilgili hangisi doğrudur?</b>",
  ["2. çeviri daha anlaşılır ve akıcı, 1. çeviri ise aslına daha bağlıdır.", "1. çeviri her ölçütte üstündür.", "2. çeviri aslına daha bağlıdır.", "İki çeviri her ölçütte eşittir."], "70/85, 65/80, 85/70.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K5 gruplu karşılaştırma", tur="grafikli"))
S.append(q("Z", ["çevirmen"], "V07", "", "<b>Görseldeki çevirmenin sözlük kullanmasının, çevirinin hangi niteliğine katkısı vardır?</b>",
  ["Sözcüklerin anlamını doğru aktararak aslına bağlılığını artırmaya", "Kitabın kapağını güzelleştirmeye", "Sayfa sayısını azaltmaya", "Kitabın fiyatını düşürmeye"], "Doğruluk.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 çeviri niteliği"))
S.append(q("K", ["dört baskı"], "V08", "", "<b>Kartlardaki dört baskıdan hangisi okurun yanında kolayca taşıyıp her yerde okuyabileceği <u>basılı</u> baskıdır?</b>",
  ["İnce cep baskısı", "Eski ciltli baskı", "Resimli kapaklı baskı", "Tablette e-kitap"], "Cep.",
  {"B": "Ağır.", "C": "Büyük.", "D": "Basılı değil."}, "K7 baskı özelliği"))
S.append(q("O", ["çizgi"], "V09", "", "<b>Grafiğe göre romanın yeni baskı sayısıyla ilgili hangisi doğrudur?</b>",
  ["En çok yeni baskı 2010'larda yapılmış, 2020'lerde azalmıştır.", "Baskı sayısı her on yılda azalmıştır.", "En çok baskı 1980'lerde yapılmıştır.", "2000'lerde hiç baskı yapılmamıştır."], "9→5.",
  {"B": "Ters.", "C": "2.", "D": "6."}, "K8 çizgi eğilim", tur="grafikli"))
S.append(q("Z", ["ortam"], "V10", "\"Dede ile Emre aynı romanı okuyor: dede sararmış sayfalı eski bir baskıdan, Emre tabletinden.\"\n\nI. İki okurun okuduğu eser aynıdır.\nII. Eserin sunulduğu ortam farklıdır.\nIII. İki okurun okuduğu metnin konusu farklıdır.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız II", "I ve III", "II ve III"], "III yanlış.",
  {"B": "I de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü ortam"))
S.append(q("K", ["pasta"], "V11", "", "<b>Grafiğe göre sınıfta en az tercih edilen baskı türü ve olası nedeni hangisidir?</b>",
  ["Eski baskı; sayfalarının yıpranmış ve resimsiz olması", "Resimli baskı; çok renkli olması", "E-kitap; hiç okunmaması", "Cep baskısı; en çok tercih edilmesi"], "%10.",
  {"B": "%45.", "C": "%20.", "D": "%25."}, "K10 pasta en az", tur="grafikli"))
S.append(q("O", ["satır farkı"], "V12", "\"1. çeviri: 'Yaşlı adam denize baktı ve içini çekti.' 2. çeviri: 'İhtiyar, gözlerini maviliğe dikip derin bir nefes aldı.'\"", "<b>Görseldeki işaretli satırlarda verilen bu iki çeviriyle ilgili hangisi doğrudur?</b>",
  ["Aynı anlamı farklı sözcük seçimleriyle aktarmışlardır.", "İki çeviri tamamen farklı olayları anlatır.", "İki çeviride aynı sözcükler kullanılmıştır.", "İkinci çeviri bir şiirdir."], "Anlam aynı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 sözcük seçimi"))
S.append(q("Z", ["vitrin"], "V13", "", "<b>Vitrindeki üç kitapla ilgili hangisi kesin olarak söylenebilir?</b>",
  ["Aynı eserin kapak tasarımı farklı baskılarıdır.", "Üç farklı yazara aittirler.", "Üçü de çeviri eserdir.", "Üçünün sayfa sayısı aynıdır."], "Görsel.",
  {"B": "Aynı eser.", "C": "Bilinemez.", "D": "Bilinemez."}, "K12 kesin çıkarım"))
S.append(q("K", ["Venn"], "V14", "", "<b>Venn şemasının kesişim bölgesine iki çeviri için hangisi yazılmalıdır?</b>",
  ["İkisinde de anlatılan olay ve kişiler", "Yalnızca 1. çevirideki sözcükler", "Yalnızca 2. çevirinin kapak rengi", "Çevirmenlerin adları"], "Ortak.",
  {"B": "Sol.", "C": "Sağ.", "D": "Farklı."}, "K13 Venn kesişim"))
S.append(t("O", ["iki metin"], "\"Metin 1: Kediler bağımsız hayvanlardır; yalnız kalmaktan hoşlanırlar. Metin 2: Kediler, sahiplerine bağlı, sevgi dolu dostlardır.\"\n\n<b>Bu iki metinle ilgili hangisi doğrudur?</b>",
  ["Konuları aynı, kedilere bakış açıları farklıdır.", "Konuları farklı, bakış açıları aynıdır.", "İkisi de köpekleri anlatır.", "İkisi de aynı yargıyı bildirir."], "Konu/bakış.",
  {"B": "Ters.", "C": "Değil.", "D": "Farklı."}, "K14 konu-bakış karşılaştırma"))
S.append(t("Z", ["tür"], "\"Metin 1: Leylekler her yıl Afrika'ya göç eder; yolculukları binlerce kilometre sürer. Metin 2: Leylekler gitti yine ufka / Kanatlarında bahar, gözlerinde sıla\"\n\n<b>Bu iki metin hangi yönden farklıdır?</b>",
  ["Birincisi bilgilendirici, ikincisi şiir türündedir.", "Konuları farklıdır.", "İkisi de şiirdir.", "İkisi de bilimsel makaledir."], "Tür.",
  {"B": "Leylek.", "C": "Değil.", "D": "Değil."}, "K15 tür farkı"))
S.append(t("K", ["olumsuz"], "<b>Aynı eserin farklı baskılarını karşılaştıran bir öğrenci aşağıdakilerden hangisini karşılaştırma ölçütü olarak <u>kullanamaz</u>?</b>",
  ["Eserin olay örgüsünün tamamen değişmesi", "Kapak tasarımı", "Sayfa sayısı ve resimler", "Basılı ya da dijital olması"], "Aynı eser.",
  {"B": "Kullanır.", "C": "Kullanır.", "D": "Kullanır."}, "K16 olumsuz ölçüt"))
S.append(t("O", ["yeni çeviri"], "\"Eski çeviri: 'Kalbimin ateşi sönmez ebediyen.' Yeni çeviri: 'Yüreğimdeki ateş sonsuza dek sönmeyecek.'\"\n\n<b>Yeni çevirinin eskisinden farkı hangisidir?</b>",
  ["Daha güncel ve yaygın kullanılan sözcükleri tercih etmesi", "Anlamı tamamen değiştirmesi", "Daha eski sözcükler kullanması", "Cümleyi kısaltıp anlamı daraltması"], "Ebediyen→sonsuza dek.",
  {"B": "Aynı anlam.", "C": "Ters.", "D": "Değil."}, "K17 dil güncelliği"))
S.append(t("Z", ["ölçüt"], "\"İki farklı yayınevinin bastığı aynı masal kitabında; birinde büyük, renkli resimler ve kısa paragraflar, diğerinde küçük, siyah-beyaz çizimler ve uzun paragraflar vardır.\"\n\n<b>Bu iki baskı hangi okur kitlesine göre farklılaşmış olabilir?</b>",
  ["Birincisi daha küçük yaştaki, ikincisi daha büyük yaştaki okurlara", "İkisi de yetişkinlere", "Birincisi akademisyenlere", "İkisi de bebeklere"], "Görsel/uzunluk.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K18 okur kitlesi"))
S.append(t("K", ["benzer-farklı"], "<b>İki metni karşılaştıran öğrenci için aşağıdakilerden hangisi doğrudur?</b>",
  ["Benzerlikleri ve farklılıkları birlikte belirtmelidir.", "Yalnızca benzerlikleri yazmalıdır.", "Yalnızca beğendiği metni anlatmalıdır.", "Metinleri okumadan karşılaştırabilir."], "Bütünlük.",
  {"B": "Eksik.", "C": "Öznel.", "D": "Yanlış."}, "K19 karşılaştırma ilkesi"))
S.append(t("O", ["uzun şıklı"], "<b>Bir yabancı romanın iki farklı çevirisini karşılaştıracak öğrenci için en uygun plan hangisidir?</b>",
  ["İki çeviriden aynı bölümleri seçip sözcük seçimi, cümle yapısı, akıcılık ve aslına bağlılık gibi ölçütlerle tablo hâlinde karşılaştırır; benzerlik ve farklılıkları örneklerle gösterip hangi çevirinin hangi okur için uygun olduğunu gerekçelendirir.", "Kapaklarına bakıp güzel olanı seçer.", "Yalnızca birini okuyup ikisi hakkında yorum yapar.", "Sayfa sayısı fazla olanı daha iyi kabul eder."], "Süreç.",
  {"B": "Yüzeysel.", "C": "Eksik.", "D": "Yanlış ölçüt."}, "K20 karşılaştırma planı"))
O = []
O.append(om("K", "V05", [("a", "Okuduğunuz bir eserin iki baskısını ya da çevirisini dört özellik bakımından tabloda karşılaştırınız.", "Uygun", 8), ("b", "Hangisini tercih ettiğinizi gerekçelendiriniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Terazinin iki kefesine konacak iki ölçüt yazınız.", "Anlaşılırlık, aslına bağlılık vb.", 6), ("b", "Terazinin karşılaştırmayı neden iyi temsil ettiğini açıklayınız.", "Tarafsız değerlendirme", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V14", [("a", "Venn şemasının üç bölgesine birer bilgi yazınız.", "Uygun", 9), ("b", "Kesişim bölgesinin anlamını açıklayınız.", "Ortak özellik", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V06", [("a", "Her ölçütte daha yüksek puan alan çeviriyi yazınız.", "2., 2., 1.", 5), ("b", "Bir öğrenciye hangi çeviriyi önereceğinizi gerekçelendiriniz.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Metin 1: Küçük Prens, gezegeninden ayrılırken çiçeğine veda etti. Metin 2: Küçük Prens yıldızından yola çıkmadan önce gülüyle vedalaştı.\"\n\nYukarıdaki iki çeviriyi sözcük seçimi, anlam ve akıcılık bakımından karşılaştıran bir paragraf yazınız. Benzerlik ve farklılıkları örnek sözcüklerle gösteriniz ve hangisini tercih ettiğinizi gerekçesiyle belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Benzerlik (10); farklılık örnekleri (18); tercih gerekçesi (13); yazım (12).", "Metin yok.",
  puan=53, beklenen="İki çeviriyi örneklerle karşılaştıran gerekçeli paragraf.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_23", "Metinleri karşılaştırma", S, O, kok)
