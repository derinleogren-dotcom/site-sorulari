"""6 · T.O.6.18 · Şiirin biçim özelliklerini belirlemeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.18"; MET = "Şiirin biçim özelliklerini belirlemeye yönelik çözümleme yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · şiirin biçim özellikleri"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.18/"
ETIKETLI = {}
TARIF = {
 "V01": "İki şiir sayfası: soldaki sayfada başlık, küçük iglo resmi ve aralarında boşluk bulunan dörder dizelik üç bölüm, dizeler eşit uzunlukta; sağdaki sayfada dize uzunlukları farklı, girintili ve bölümlere ayrılmamış on iki dize.",
 "V02": "İki dörtlük şeması: soldaki dörtlükte dize sonları sırasıyla kırmızı, mavi, kırmızı, mavi; sağdaki dörtlükte kırmızı, kırmızı, yeşil, kırmızı; aynı renkler kesikli çizgilerle bağlı.",
 "V03": "Hece şeması: üstteki kutuda dört dize, her dizede 7 turuncu daire, her dizede 4. daireden sonra kırmızı bir çizgi; alttaki kutuda dört dize, sırasıyla 5, 9, 6 ve 11 yeşil daire.",
 "V04": "Şiir sayfası: üstte kutup gecesi ve iglo resmi; altında başlık ve iki dörtlük; her dörtlüğün son dizesi sarı renkle işaretlenmiş; sağ altta şair adı yeri.",
 "V05": "Sütun grafik: sınıf kitaplığındaki 60 şiirde kullanılan nazım birimi: dörtlük 28, beyit 9, bent 8, serbest 15.",
 "V06": "Sınıfta Zeynep elindeki kâğıttan şiir okuyor; panoda dört dize ve her dizenin ortasında kırmızı çizgi; Can sırasında parmaklarıyla masaya vuruyor, masanın üstünde yedi küçük ses işareti.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
G1 = "Grafikte bir sınıf kitaplığındaki 60 şiirin nazım birimlerine göre dağılımı verilmiştir."
S = []
S.append(Q("K", ["görselli", "nazım birimi", "dörtlük"], "resim", R + "<b>Soldaki şiirin nazım birimi ve bölüm sayısı hangisidir?</b>",
  ["Dörtlük; üç dörtlük", "Beyit; üç beyit", "Dörtlük; dört dörtlük", "Bent; iki bent"], "A", "Nazım birimi, şiirin bölümlerini oluşturan dize gruplarıdır.", "Soldaki şiirde boşluklarla ayrılmış dörder dizelik üç bölüm vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: beyit iki dizedir.", "C": "Grafik okuma hatası: üç bölüm vardır.", "D": "Karıştırılan kavram: bent değildir."}, beceri="nazım birimi", mantik="K12b şema", **V("V01")))
S.append(Q("O", ["görselli", "serbest şiir", "karşılaştırma"], "resim", R + "<b>Sağdaki şiirin biçim özellikleri için hangisi söylenebilir?</b>",
  ["Dize uzunlukları farklıdır ve belirli bir nazım birimi yoktur; serbest bir biçimde yazılmıştır.", "Dörtlüklerden oluşur ve dizeleri eşit uzunluktadır.", "Beyitlerden oluşur.", "Hiç dizesi yoktur, düz yazıdır."], "A", "Serbest şiirde dize uzunluğu ve bölüm düzeni serbesttir.", "Sağdaki şiirde girintili, farklı uzunlukta, bölümlere ayrılmamış dizeler vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: soldaki şiirin özelliğidir.", "C": "Grafik okuma hatası: ikişerli bölüm yoktur.", "D": "Ters ilişki: dizeler vardır."}, beceri="serbest şiir", mantik="K4c görsel ipucu", **V("V01")))
S.append(Q("K", ["görselli", "uyak", "düzen"], "resim", R + "Şemada aynı renkle gösterilen dize sonları birbiriyle uyaklıdır.\n\n<b>Soldaki dörtlüğün uyak düzeni hangisidir?</b>",
  ["abab (çapraz uyak)", "aaba (mani tipi)", "aabb (düz uyak)", "abba (sarmal uyak)"], "A", "Uyak düzeni, aynı sesle biten dizelerin sırasıyla gösterilir.", "Kırmızı-mavi-kırmızı-mavi: 1 ile 3, 2 ile 4 uyaklıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sağdaki dörtlüğün düzenidir.", "C": "Karıştırılan kavram: ardışık dizeler uyaklı değildir.", "D": "Karıştırılan kavram: 1 ile 4 uyaklı değildir."}, beceri="uyak düzeni", mantik="K11 kavram", **V("V02")))
S.append(Q("Z", ["görselli", "uyak", "uygulama"], "resim", R + "Şemada aynı renkle gösterilen dize sonları birbiriyle uyaklıdır.\n\nI. \"Kar yağar kutup gecesi\"\nII. \"Sönmez kızağın sesi\"\nIII. \"Yıldızlar parlar üstte\"\nIV. \"Uyur köyün neşesi\"\n\n<b>Bu dörtlüğün uyak düzeni şemadaki hangi dörtlüğe benzer?</b>",
  ["Sağdaki dörtlüğe (aaba)", "Soldaki dörtlüğe (abab)", "İkisine de benzemez; hiç uyak yoktur.", "Soldaki dörtlüğe (aabb)"], "A", "Dize sonlarındaki ses benzerlikleri karşılaştırılır.", "gecesi, sesi, neşesi uyaklı; üstte farklıdır: aaba.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 2 ile 4 değil, 1, 2 ve 4 uyaklıdır.", "C": "Ters ilişki: uyak vardır.", "D": "Karıştırılan kavram: soldaki dörtlük aabb değildir."}, beceri="uyak düzenini uygulama", mantik="K7 uygulama", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "hece ölçüsü", "çıkarım"], "resim", R + "Şemada her daire bir heceyi göstermektedir.\n\n<b>Üstteki ve alttaki şiirler karşılaştırıldığında hangisi söylenebilir?</b>",
  ["Üstteki şiir 7'li hece ölçüsüyle yazılmıştır; alttaki şiirde hece sayıları düzensizdir.", "İki şiir de 7'li hece ölçüsüyle yazılmıştır.", "Alttaki şiir 11'li hece ölçüsüyle yazılmıştır.", "Üstteki şiirin dizelerindeki hece sayıları farklıdır."], "A", "Hece ölçüsünde dizelerdeki hece sayısı eşittir.", "Üstte her dizede 7 hece; altta 5, 9, 6, 11 hece vardır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: alttaki düzensizdir.", "C": "Grafik okuma hatası: yalnız son dize 11 hecelidir.", "D": "Ters ilişki: hepsi 7'dir."}, beceri="hece ölçüsü", mantik="K4 çıkarım", **V("V03")))
S.append(Q("K", ["görselli", "durak", "kavram"], "resim", R + "<b>Üstteki şiirde her dizenin 4. hecesinden sonra çizilen kırmızı çizgi neyi göstermektedir?</b>",
  ["Durak; okurken dizenin bölündüğü ses duraklamasını", "Uyağın başladığı yeri", "Dizenin bittiği yeri", "Şiirin başlığını"], "A", "Hece ölçülü şiirde durak, dizelerin okunurken bölündüğü yerdir.", "Çizgi her dizede aynı yerdedir (4 + 3).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: uyak dize sonundadır.", "C": "Ters ilişki: dize 7 hecede biter.", "D": "Doğru ama ilgisiz: başlık değildir."}, beceri="durak kavramı", mantik="K2 belirleme", **V("V03")))
S.append(Q("O", ["görselli", "nakarat", "kavram"], "resim", R + "<b>Şiirde her dörtlüğün son dizesinin aynı olması ve sarıyla işaretlenmesi hangi biçim özelliğini gösterir?</b>",
  ["Nakarat", "Redif", "Serbest ölçü", "Beyit"], "A", "Nakarat, şiirde bölüm sonlarında tekrarlanan dize ya da dizelerdir.", "Her dörtlüğün son dizesi tekrar etmektedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: dize sonundaki ek ve sözcük tekrarıdır.", "C": "Karıştırılan kavram: ölçüyle ilgilidir.", "D": "Karıştırılan kavram: iki dizelik birimdir."}, beceri="nakarat", mantik="K10 ayırt etme", **V("V04")))
S.append(Q("Z", ["görselli", "nakarat", "işlev"], "resim", R + "<b>Bu şiirde nakarat kullanılmasının şiire katkısı en çok hangisidir?</b>",
  ["Ana duyguyu pekiştirir ve şiire ahenk katar.", "Şiiri daha kısa hâle getirir.", "Şiirdeki uyakları ortadan kaldırır.", "Şiiri düz yazıya dönüştürür."], "A", "Tekrarlar, şiirde ahengi ve anlamı güçlendirir.", "Aynı dizenin tekrarı ana duyguyu vurgular.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dize sayısını artırır.", "C": "Ters ilişki: uyakla birlikte kullanılabilir.", "D": "Ters ilişki: şiir biçimi korunur."}, beceri="nakaratın işlevi", mantik="K6 neden", **V("V04")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre kitaplıkta en çok kullanılan nazım birimi hangisidir?</b>",
  ["Dörtlük", "Beyit", "Bent", "Serbest"], "A", "En uzun sütun en çok değeri gösterir.", "Dörtlük 28'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 9'dur.", "C": "Ters ilişki: en az olandır.", "D": "Grafik okuma hatası: 15'tir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Belirli bir nazım birimiyle (dörtlük, beyit ya da bent) yazılmış şiirlerin sayısı kaçtır?</b>",
  ["45", "37", "28", "15"], "A", "İlgili sütunlar toplanır.", "28 + 9 + 8 = 45", "Doğru cevap A'dır.",
  {"B": "Eksik adım: bent eklenmemiştir.", "C": "Eksik adım: yalnız dörtlüktür.", "D": "Ters ilişki: serbest şiirlerdir."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Şiirlerin dörtte biri serbest biçimde yazılmıştır.\nII. Beyitle yazılan şiirler, bentle yazılanlardan 1 fazladır.\nIII. Dörtlükle yazılan şiirler, şiirlerin yarısından fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "60'ın dörtte biri 15 (I doğru). 9 - 8 = 1 (II doğru). 60'ın yarısı 30; 28 < 30 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "etkinlik", "hece sayma"], "resim", R + "Zeynep şiir okurken Can her heceyi masaya bir kez vurarak sayıyor.\n\n<b>Can'ın masadaki yedi ses işaretine göre yaptığı belirleme hangisidir?</b>",
  ["Okunan dizenin 7 heceden oluştuğunu", "Şiirin 7 dörtlükten oluştuğunu", "Şiirde 7 uyak bulunduğunu", "Şiirin 7 dakika sürdüğünü"], "A", "Hece ölçüsü, heceler sayılarak belirlenir.", "Her vuruş bir heceyi gösterir; yedi vuruş yedi hecedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: nazım birimidir.", "C": "Karıştırılan kavram: uyaktır.", "D": "Doğru ama ilgisiz: süre değildir."}, beceri="hece sayma", mantik="K13 uygulama", **V("V06")))
S.append(Q("K", ["görselli", "etkinlik", "durak"], "resim", R + "<b>Panodaki dizelerin ortasındaki kırmızı çizgilere göre Zeynep şiiri okurken ne yapmalıdır?</b>",
  ["Her dizede çizginin olduğu yerde kısa bir duraklama yapmalıdır.", "Çizgilerin olduğu yerde okumayı bitirmelidir.", "Çizgilerden sonraki sözcükleri okumamalıdır.", "Çizgilerin olduğu yerde sesini en yükseğe çıkarmalıdır."], "A", "Durak, okumada kısa bir duraklamadır.", "Çizgiler dizelerin ortasında durak yerlerini gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dize devam eder.", "C": "Ters ilişki: dizenin tamamı okunur.", "D": "Karıştırılan kavram: vurguyla karıştırılmıştır."}, beceri="durakla okuma", mantik="K8 okuma", **V("V06")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Buzdan evler sıra sıra\nKızak kayar karanlıkta\nKutup yıldızı başımda\nYol gösterir uzaklarda\"\n\n<b>Bu dörtlüğün biçim özellikleri en doğru ve eksiksiz biçimde hangisinde verilmiştir?</b>",
  ["Nazım birimi dörtlüktür; her dize 8 hecelidir; 2., 3. ve 4. dizelerin sonundaki \"-da\" eki rediftir.", "Nazım birimi beyittir; dizeler farklı hece sayısındadır; uyak yoktur.", "Nazım birimi dörtlüktür; dizeler 7 hecelidir; uyak düzeni abab'dır.", "Şiir serbest biçimdedir; nakarat kullanılmıştır."], "A", "Biçim çözümlemesinde nazım birimi, ölçü ve ahenk ögeleri birlikte incelenir.", "Dört dize vardır; Buz-dan-ev-ler-sı-ra-sı-ra 8 hecedir; karanlıkta, başımda, uzaklarda dizelerinde \"-da\" tekrar eder.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: dört dize vardır, hece sayıları eşittir.", "C": "Grafik okuma hatası: dizeler 8 hecelidir.", "D": "Ters ilişki: hece ölçülüdür, nakarat yoktur."}, beceri="kapsamlı biçim çözümlemesi", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci şiirin biçim özellikleriyle ilgili şunları söyledi:\n\nEge: \"İki dizeden oluşan nazım birimine beyit denir.\"\nNil: \"Hece ölçüsünde dizelerdeki hece sayısı eşittir.\"\nBerk: \"Uyak, dizelerin başındaki ses benzerliğidir.\"\nAda: \"Serbest şiirde dize uzunlukları farklı olabilir.\"\n\n<b>Hangi öğrencinin söylediği <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Uyak, dize sonlarındaki ses benzerliğidir.", "Berk uyağı dize başında sanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış bilgi", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ayşe şöyle diyor: \"Bir metnin şiir olabilmesi için mutlaka uyaklı ve hece ölçülü olması gerekir.\"\n\n<b>Ayşe'nin düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Şiirler uyaklı ve ölçülü olabileceği gibi serbest biçimde de yazılabilir.\"", "\"Şiirlerde hiçbir zaman uyak kullanılmaz.\"", "\"Şiirler yalnızca beyitlerle yazılır.\"", "\"Uyaksız metinler düz yazıdır, şiir sayılmaz.\""], "A", "Serbest şiir de şiirdir.", "A, biçim çeşitliliğini kabul eder.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: uyak kullanılabilir.", "C": "Aşırı genelleme: farklı birimler vardır.", "D": "Ters ilişki: serbest şiir de şiirdir."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Redif, dize sonlarında tekrarlanan aynı görevli ek ya da sözcüklerdir.\nII. Dörtlük, dört dizeden oluşan nazım birimidir.\nIII. Hece ölçüsünde her dizenin hece sayısı farklı olmalıdır.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Hece ölçüsünde hece sayıları eşittir.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="biçim bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "kavram-tanım"], "metin", "I. Beyit\nII. Uyak\nIII. Nakarat\n\n<b>Kavramlar ile tanımlarının doğru eşleştirilmesi hangisidir?</b>",
  ["I: iki dizelik nazım birimi · II: dize sonlarındaki ses benzerliği · III: bölüm sonlarında tekrarlanan dize", "I: dize sonlarındaki ses benzerliği · II: iki dizelik nazım birimi · III: bölüm sonlarında tekrarlanan dize", "I: iki dizelik nazım birimi · II: bölüm sonlarında tekrarlanan dize · III: dize sonlarındaki ses benzerliği", "I: bölüm sonlarında tekrarlanan dize · II: dize sonlarındaki ses benzerliği · III: iki dizelik nazım birimi"], "A", "Her kavram kendi tanımıyla eşleştirilir.", "Beyit iki dize, uyak ses benzerliği, nakarat tekrarlanan dizedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="kavram eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "boşluk", "uyak tamamlama"], "metin", "\"Kutup gecesi uzun, karanlık\nBuzlar üstünde ince bir ----\"\n\n<b>Boşluğa hangi sözcük getirilirse dizeler arasında uyak oluşur?</b>",
  ["aydınlık", "parıltı", "yıldız", "rüzgâr"], "A", "Uyak, dize sonlarındaki ses benzerliğiyle oluşur.", "\"karanlık\" ile \"aydınlık\" \"-lık\" sesleriyle uyaklıdır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ses benzerliği zayıftır.", "C": "Eksik adım: ses benzerliği yoktur.", "D": "Eksik adım: ses benzerliği yoktur."}, beceri="uyak tamamlama", mantik="K9 boşluk doldurma", baglam=False))
S.append(Q("O", ["metin", "sıralama", "çözümleme"], "metin", "Bir şiirin biçim özelliklerini çözümleyecek öğrencinin izleyeceği adımlar karışık verilmiştir:\n1. Dize sonlarındaki ses benzerliklerini işaretleyip uyak düzenini yazar.\n2. Şiirin kaç dizelik bölümlerden oluştuğuna bakarak nazım birimini belirler.\n3. Bulduğu özellikleri bir tabloda toplar.\n4. Her dizenin hecelerini sayarak ölçüyü belirler.\n\n<b>En uygun sıralama hangisidir?</b>",
  ["2 - 4 - 1 - 3", "3 - 2 - 4 - 1", "1 - 3 - 2 - 4", "4 - 3 - 1 - 2"], "A", "Çözümleme genelden ayrıntıya gider, sonunda toplanır.", "Önce birim (2), sonra ölçü (4), uyak (1), en sonda tablo (3).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tablo en sondadır.", "C": "Ters ilişki: tablo en sondadır.", "D": "Ters ilişki: tablo en sondadır."}, beceri="çözümleme süreci", mantik="K14 sıralama", baglam=False))
O = []
O.append(M("K", "resim", R + "Görselde iki şiir sayfası vardır: soldaki şiir dizeleri eşit uzunlukta, boşluklarla ayrılmış dörder dizelik üç bölümden; sağdaki şiir farklı uzunlukta, bölümlere ayrılmamış on iki dizeden oluşuyor.",
  [("a", "İki şiirin nazım birimlerini yazınız.", "Soldaki: dörtlük (üç dörtlük) · Sağdaki: belirli bir nazım birimi yok (serbest)", 6),
   ("b", "İki şiiri dize uzunluğu ve düzen bakımından karşılaştırınız.", "Soldakinde dizeler eşit ve düzenli; sağdakinde dizeler farklı uzunlukta ve serbest düzende", 6)],
  "a ve b doğru: 12 puan.", "a'da her şiir 3; b 6 puan.", "Nazım birimi belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + "Görselde iki dörtlük şeması vardır: soldakinde dize sonları kırmızı, mavi, kırmızı, mavi; sağdakinde kırmızı, kırmızı, yeşil, kırmızı renklidir. Aynı renkler uyaklı dizeleri gösterir.",
  [("a", "İki dörtlüğün uyak düzenlerini harflerle yazınız.", "Soldaki: abab · Sağdaki: aaba", 6),
   ("b", "Sağdaki uyak düzenine uygun dört dizelik bir dörtlük yazınız.", "Örnek: Karlar yağar dağa / Rüzgâr eser bağa / Çocuklar oynar / Gün doğar sağa", 6)],
  "a ve b doğru: 12 puan.", "a'da her düzen 3; b 6 puan.", "Uyak düzeni belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Serbest şiirlerin bütün şiirlere oranını kesir olarak yazınız.", "15/60 = 1/4", 6),
   ("b", "Dörtlük ile beyit arasındaki farkı açıklayıp kitaplıktaki sayılarını karşılaştırınız.", "Dörtlük dört, beyit iki dizeden oluşur; dörtlükle yazılan şiir (28) beyitle yazılandan (9) 19 fazladır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de tanım 3, karşılaştırma 3 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + "Görselde iki hece şeması vardır: üstteki şiirin dört dizesinde 7'şer hece ve her dizede 4. heceden sonra durak çizgisi; alttaki şiirin dizelerinde 5, 9, 6 ve 11 hece vardır.",
  [("a", "Hangi şiirin hece ölçüsüyle yazıldığını ve ölçüsünü yazınız.", "Üstteki şiir; 7'li hece ölçüsü (4 + 3 duraklı)", 5),
   ("b", "7'li hece ölçüsüne uygun bir dize yazıp hecelerini ayırarak gösteriniz.", "Örnek: Kar-lar ya-ğar sa-ba-ha (7 hece)", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de dize 3, heceleme 3 puan.", "Ölçü belirlenememiş.", **W("V03")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında, kutuplarda ya da çölde yaşayan bir çocuğun gözünden iki dörtlükten oluşan bir şiir yazınız. Şiirinizde dizelerin hece sayısı eşit olsun (7'li ya da 8'li hece ölçüsü). Her dörtlükte belirli bir uyak düzeni kullanınız ve iki dörtlüğün son dizesini aynı yapınız (nakarat). Şiirinize bir başlık koyunuz. Şiirin altına; nazım birimini, hece ölçüsünü (bir dizeyi heceleyerek), uyak düzenini ve nakaratı açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; iki dörtlük 6; eşit hece sayısı 10; uyak düzeni 10; nakarat 6; temaya uygunluk 6; biçim açıklaması (birim, ölçü, uyak, nakarat) 12.", "Şiir yazılmamış.",
  puan=53, beklenen="Başlıklı, iki dörtlükten oluşan, hece sayısı eşit, belirli uyak düzenli ve nakaratlı şiir; altında nazım birimi, ölçü (heceleme ile), uyak düzeni ve nakarat açıklaması.", cevap_mm=130))
bitir(6, K, MET, H, "T6_O18", "Şiirin Biçim Özellikleri", S, O, kok)
