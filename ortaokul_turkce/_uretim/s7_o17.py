"""7 · T.O.7.17 · Şiirin biçim özellikleri · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.17"; MET = "Şiirin biçim özelliklerini belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · şiirin biçim özellikleri"
ETIKETLI = {}
TARIF = {
 "V01": "Şiir maketi: üç dörtlük, uyak düzeni abab.", "V02": "Şiir maketi: iki kıta, redif blokları ve aabb uyak.",
 "V03": "Ölçülü-uyaklı şiir ile serbest şiir maketi.", "V04": "İkilik, üçlük, dörtlük maketleri.",
 "V05": "Hece kutucukları 6+5; üçüncü dizede 12 hece.", "V06": "Şiir dinletisi; perdede aaba düzenli kıtalar.",
 "V07": "Şiir kitapçığı: bayrak resmi, iki dörtlük abab.", "V08": "Uyak eşleştirme kartları: üç renkli çift.",
 "G01": "Sütun grafik: dörtlükte dizelerin hece sayısı (8,8,8,7).", "G02": "Sütun grafik: antolojide nazım birimleri.",
 "G03": "Sütun grafik: şiirdeki uyak türleri.", "G04": "Sütun grafik: serbest şiirde dize uzunlukları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.17/"
bar(GK + "T7_O17_G01.png", ["1. dize", "2. dize", "3. dize", "4. dize"], [8, 8, 8, 7], "Bir dörtlükte dizelerin hece sayısı", 10, "Hece")
bar(GK + "T7_O17_G02.png", ["Dörtlük", "Serbest", "Beyit", "Üçlük"], [18, 12, 7, 3], "Şiir antolojisinde nazım birimleri", 20, "Şiir sayısı")
bar(GK + "T7_O17_G03.png", ["Yarım uyak", "Tam uyak", "Zengin uyak"], [4, 6, 2], "Bir şiirdeki uyak türleri", 8, "Sayı")
bar(GK + "T7_O17_G04.png", ["1. dize", "2. dize", "3. dize", "4. dize", "5. dize"], [5, 12, 3, 9, 7], "Bir şiirde dizelerin hece sayısı", 14, "Hece")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "üç kıtadan oluşan bir şiir sayfası vardır; her kıta dört dizedir; dize sonlarındaki renkli daireler her kıtada kırmızı-mavi-kırmızı-mavi düzenindedir (aynı renk uyaklı dizeleri gösterir).",
"V02": "iki kıtalık bir şiir sayfası vardır; her dizenin sonunda aynı gri blok (bütün dizelerde tekrar eden aynı ek/sözcük) ve hemen önünde renkli bir daire vardır; daireler her kıtada kırmızı-kırmızı-mavi-mavi düzenindedir.",
"V03": "iki şiir yan yana verilmiştir: soldakinin bütün dizeleri eşit uzunluktadır, şiir dörtlüklerden oluşur ve dize sonlarında uyak işaretleri vardır; sağdakinin dize uzunlukları çok farklıdır, kıtaları farklı sayıda dizeden oluşur ve uyak işareti yoktur.",
"V04": "üç küçük şiir maketi vardır: 1. şiir iki dizelik, 2. şiir üç dizelik, 3. şiir dört dizelik kıtalardan oluşmaktadır.",
"V05": "üç dize hece kutucuklarına bölünmüştür: ilk iki dize on bir kareden oluşur ve altıncı kareden sonra kalın bir durak çizgisi vardır; üçüncü dize on iki karedir ve kırmızıyla çerçevelenmiştir.",
"V06": "Zeynep kürsüde şiir okumaktadır; arkadaki perdede şiirin dört dizelik iki kıtası vardır ve dize sonlarındaki işaretler her kıtada a-a-b-a düzenindedir.",
"V07": "bir şiir kitapçığı sayfası vardır: üstte dalgalanan bayrak resmi, altında dört dizelik iki kıta bulunur; dize sonları her kıtada a-b-a-b düzeninde renklendirilmiştir.",
"V08": "altı kelime kartı iki sütun hâlinde dizilmiştir; kartların köşelerindeki aynı renkli üçgenler birbiriyle uyaklı kelimeleri gösterir.",
}.items()}
ILKE = "Şiirin biçimi; dize, kıta (nazım birimi), uyak, redif, uyak düzeni ve ölçü (hece sayısı, durak) ögeleriyle çözümlenir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="şiir biçimi", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="şiir biçimi-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="şiir biçimi", mantik=mantik, **k)
S = []
S.append(q("K", ["uyak düzeni"], "V01", "", "<b>Şiirin uyak düzeni hangisidir?</b>",
  ["Çapraz uyak (abab)", "Düz uyak (aabb)", "Sarma uyak (abba)", "Mani tipi (aaba)"], "Kırmızı-mavi-kırmızı-mavi.",
  {"B": "Düzen karıştırma.", "C": "Düzen karıştırma.", "D": "Düzen karıştırma."}, "K1 çapraz"))
S.append(q("O", ["redif"], "V02", "", "<b>Görseldeki gri bloklar ve şiirin uyak düzeni hangisinde doğru verilmiştir?</b>",
  ["Redif – düz uyak (aabb)", "Uyak – çapraz uyak (abab)", "Redif – sarma uyak (abba)", "Durak – düz uyak (aabb)"], "Tekrar eden aynı ek/sözcük redif; kırmızı-kırmızı-mavi-mavi.",
  {"B": "Kavram karıştırma.", "C": "Düzen karıştırma.", "D": "Kavram karıştırma: durak hecededir."}, "K2 redif-düz"))
S.append(q("O", ["karşılaştırma", "uzun şıklı"], "V03", "", "<b>İki şiirin biçimiyle ilgili hangisi doğrudur?</b>",
  ["Soldaki şiir ölçülü ve uyaklıdır; sağdaki ise belli bir ölçüsü ve uyağı olmayan serbest şiirdir.", "İki şiir de dörtlüklerle yazılmıştır ve dizelerinin hece sayıları birbirine tamamen eşittir.", "Sağdaki şiir ölçülü ve uyaklıdır; soldaki ise dize uzunlukları değişen serbest bir şiirdir.", "İki şiir de uyaksızdır; yalnızca dizelerin uzunlukları bakımından birbirinden ayrılırlar."], "Sol eşit+uyak; sağ düzensiz, uyaksız.",
  {"B": "Görsel yanlış okunmuş: sağ farklı.", "C": "Ters eşleme.", "D": "Görsel yanlış okunmuş: solda uyak var."}, "K3 serbest-ölçülü"))
S.append(q("K", ["nazım birimi"], "V04", "", "<b>Maketlerdeki nazım birimleri sırasıyla hangisidir?</b>",
  ["Beyit (ikilik) – üçlük – dörtlük", "Dörtlük – üçlük – beyit", "Üçlük – beyit – dörtlük", "Beyit – dörtlük – üçlük"], "2-3-4 dize.",
  {"B": "Ters sıra.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K4 nazım birimi"))
S.append(q("Z", ["öncüllü"], "V05", "I. Şiir 11'li hece ölçüsüyle yazılmıştır.\nII. Durak, dizeleri 6+5 biçiminde böler.\nIII. Üçüncü dize ölçüye uymamaktadır.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "11 kare, 6'dan sonra durak, 3. dize 12.",
  {"B": "Eksik değerlendirme.", "C": "Eksik değerlendirme: III doğru.", "D": "Eksik değerlendirme: I doğru."}, "K5 hece-durak", sabit_sira=True))
S.append(q("O", ["bağlam"], "V06", "", "<b>Zeynep'in okuduğu şiirin kıtalarındaki uyak düzeni hangisidir?</b>",
  ["Birinci, ikinci ve dördüncü dizeler uyaklı; üçüncü dize serbest (aaba)", "Bütün dizeler uyaklı (aaaa)", "Çapraz uyak (abab)", "Sarma uyak (abba)"], "a-a-b-a.",
  {"B": "Görsel yanlış okunmuş: b var.", "C": "Düzen karıştırma.", "D": "Düzen karıştırma."}, "K6 aaba"))
S.append(q("K", ["sayma"], "V07", "", "<b>Kitapçıktaki şiir kaç dizeden oluşmaktadır ve nazım birimi nedir?</b>",
  ["8 dize – dörtlük", "4 dize – beyit", "2 dize – dörtlük", "8 dize – üçlük"], "2 kıta × 4 dize.",
  {"B": "Hesap hatası.", "C": "Kavram karıştırma: kıta sayısı.", "D": "Kavram karıştırma."}, "K7 dize sayısı"))
S.append(q("Z", ["eşleştirme"], "V08", "Boş kartlara şu altı kelime yazılacaktır: toprak, yollar, sessiz, yaprak, kollar, deniz. Kelimeler, uyaklı olanlar aynı renkli üçgenli kartlara gelecek biçimde yerleştirilecektir.\n\n", "<b>Aynı renkli kartlara yazılması gereken uyaklı çiftler hangisinde doğru verilmiştir?</b>",
  ["toprak–yaprak, yollar–kollar, sessiz–deniz", "toprak–yollar, yaprak–deniz, sessiz–kollar", "toprak–deniz, yollar–yaprak, sessiz–kollar", "toprak–kollar, yaprak–sessiz, yollar–deniz"], "Ortak ses: -rak, -ollar, -iz.",
  {"B": "Uyak yok.", "C": "Uyak yok.", "D": "Uyak yok."}, "K8 uyak eşleştirme"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte bir dörtlükte dizelerin hece sayıları verilmiştir: 1. dize 8, 2. dize 8, 3. dize 8, 4. dize 7.\n\nI. Şiir 8'li hece ölçüsüyle yazılmak istenmiştir.\nII. Dördüncü dize ölçüye uymamaktadır.\nIII. Dörtlükte toplam 32 hece vardır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "8+8+8+7 = 31.",
  {"B": "Hesap hatası: 31.", "C": "Hesap hatası: III yanlış.", "D": "Hesap hatası: III yanlış."}, "K9 grafik-hece", sabit_sira=True))
S.append(g("Z", ["öncüllü"], "G02", "Grafikte bir şiir antolojisindeki şiirlerin nazım birimlerine göre sayısı verilmiştir: dörtlük 18, serbest 12, beyit 7, üçlük 3.\n\nI. Antolojide en çok dörtlüklerle yazılmış şiir vardır.\nII. Antolojide toplam 40 şiir vardır.\nIII. Beyitle yazılan şiirler, serbest şiirlerden fazladır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "18 en çok; 40; 7 < 12.",
  {"B": "Grafik yanlış okunmuş.", "C": "Grafik yanlış okunmuş: III.", "D": "Grafik yanlış okunmuş: III."}, "K10 grafik-birim", sabit_sira=True))
S.append(g("O", ["bağlam"], "G03", "Grafikte bir şiirdeki uyakların türlerine göre sayısı verilmiştir: yarım uyak 4, tam uyak 6, zengin uyak 2.\n\n<b>Grafiğe göre bu şiirle ilgili hangisi söylenebilir?</b>",
  ["Şiirde en çok iki sesin benzeşmesiyle oluşan uyak kullanılmıştır.", "Şiirde en çok tek sesin benzeşmesiyle oluşan uyak kullanılmıştır.", "Şiirde en çok üç ya da daha fazla sesin benzeşmesiyle oluşan uyak kullanılmıştır.", "Şiirde hiç uyak kullanılmamıştır."], "Tam uyak (iki ses) 6 ile en çok.",
  {"B": "Grafik yanlış okunmuş: yarım 4.", "C": "Grafik yanlış okunmuş: zengin 2.", "D": "Ters yorum."}, "K11 grafik-uyak"))
S.append(g("Z", ["bağlam"], "G04", "Grafikte bir şiirin dizelerindeki hece sayıları verilmiştir: 5, 12, 3, 9, 7.\n\n<b>Grafiğe göre bu şiir için en doğru yargı hangisidir?</b>",
  ["Dizelerin hece sayıları düzenli olmadığı için şiir serbest ölçüyle yazılmıştır.", "Şiir 7'li hece ölçüsüyle yazılmıştır.", "Şiirin bütün dizeleri eşit uzunluktadır.", "Şiir 12'li hece ölçüsüyle yazılmıştır."], "Değerler düzensiz.",
  {"B": "Tek değere bakma.", "C": "Grafik yanlış okunmuş.", "D": "Tek değere bakma."}, "K12 grafik-serbest"))
S.append(t("K", ["hece"], "\"Dağların ardında güneş doğarken\"\n\n<b>Bu dize kaç heceden oluşmaktadır?</b>",
  ["11", "10", "12", "9"], "Dağ-la-rın-ar-dın-da-gü-neş-do-ğar-ken.",
  {"B": "Sayma hatası.", "C": "Sayma hatası.", "D": "Sayma hatası."}, "K13 hece sayma"))
S.append(t("O", ["durak"], "\"Yeşil yaylalarda koşar kuzular\"\n\n<b>Bu dizenin durak yeri hangisinde doğru gösterilmiştir?</b>",
  ["Yeşil yaylalarda / koşar kuzular (6+5)", "Yeşil / yaylalarda koşar kuzular (2+9)", "Yeşil yayla / larda koşar kuzular (4+7)", "Yeşil yaylalarda koşar / kuzular (8+3)"], "Ye-şil-yay-la-lar-da / ko-şar-ku-zu-lar.",
  {"B": "Durak hatası.", "C": "Durak sözcüğü bölemez.", "D": "Durak hatası."}, "K14 durak"))
S.append(t("Z", ["redif-uyak"], "\"Akşam iner köyün taşları\nSessizce döner kuşları\"\n\n<b>Bu dizelerdeki redif ve uyak hangisinde doğru verilmiştir?</b>",
  ["Redif: -ları · Uyak: -ş", "Redif: -aşları · Uyak: yok", "Redif: yok · Uyak: -ları", "Redif: -ı · Uyak: -lar"], "Aynı görevli -lar (çoğul) + -ı (iyelik) redif; taş/kuş: ş yarım uyak.",
  {"B": "Kavram karıştırma: aş/uş farklı.", "C": "Kavram karıştırma: ekler redif.", "D": "Eksik ayırma."}, "K15 redif-uyak"))
S.append(t("O", ["uyak türü"], "<b>Aşağıdaki sözcük çiftlerinden hangisinde zengin uyak vardır?</b>",
  ["yaprak – toprak", "kuş – taş", "gönül – gül", "dal – yol"], "\"rak\" üç ses.",
  {"B": "Yarım uyak: ş.", "C": "Tam uyak: ül.", "D": "Yarım uyak: l."}, "K16 zengin uyak"))
S.append(t("K", ["kavram"], "\"Şiirde her bir satıra ____, satırların oluşturduğu her bir bölüme ____ denir.\"\n\n<b>Bu cümledeki boşluklara sırasıyla hangisi getirilmelidir?</b>",
  ["dize – kıta", "kıta – dize", "uyak – redif", "hece – durak"], "Satır = dize; bölüm = kıta.",
  {"B": "Ters eşleme.", "C": "Kavram karıştırma.", "D": "Kavram karıştırma."}, "K17 dize-kıta"))
S.append(t("Z", ["öncüllü", "uzun şıklı"], "\"Pencereden bakıyorum\nsokağın sonunda\nbir çocuk\nuçurtmasını göğe asmış\nbekliyor rüzgârı\"\n\n<b>Bu şiirin biçim özellikleriyle ilgili hangisi doğrudur?</b>",
  ["Dizelerin hece sayıları farklıdır ve düzenli bir uyak yoktur; şiir serbest ölçüyle yazılmıştır.", "Şiir dörtlüklerle yazılmıştır ve bütün dizelerin sonunda aynı ek redif olarak tekrar edilmiştir.", "Şiir 7'li hece ölçüsüyle yazılmıştır ve dizeler arasında düzenli bir çapraz uyak vardır.", "Şiir beyitlerle yazılmıştır ve her beytin dizeleri kendi arasında zengin uyaklıdır."], "Hece: 8, 6, 3, 9, 6; uyak düzeni yok; tek bölüm 5 dize.",
  {"B": "Metin yanlış okunmuş: 5 dize.", "C": "Metin yanlış okunmuş: hece farklı.", "D": "Metin yanlış okunmuş."}, "K18 serbest tanıma"))
S.append(t("O", ["bağlam"], "\"Bir şair, şiirinin bütün kıtalarında ilk iki dizeyi kendi arasında, son iki dizeyi de kendi arasında uyaklı yazmıştır.\"\n\n<b>Bu şiirin uyak düzeni hangisidir?</b>",
  ["aabb (düz uyak)", "abab (çapraz uyak)", "abba (sarma uyak)", "aaba"], "1-2, 3-4 uyaklı.",
  {"B": "Düzen karıştırma.", "C": "Düzen karıştırma.", "D": "Düzen karıştırma."}, "K19 tarif-düzen"))
S.append(t("K", ["ölçü"], "\"Bir şiirde bütün dizelerin hece sayısı birbirine eşitse bu şiir hece ölçüsüyle yazılmıştır.\"\n\n\"Bahar geldi dağlara (7)\nÇiçek açtı bağlara (7)\nKuşlar döndü yuvaya (7)\nSevinç doldu çağlara (7)\"\n\n<b>Bu şiir hangi ölçüyle yazılmıştır?</b>",
  ["7'li hece ölçüsü", "Serbest ölçü", "8'li hece ölçüsü", "11'li hece ölçüsü"], "Her dize 7 hece.",
  {"B": "Ters yorum: eşit.", "C": "Sayma hatası.", "D": "Sayma hatası."}, "K20 ölçü belirleme"))
O = []
O.append(M("K", "resim", R + D["V05"].strip(),
  [("a", "Şiirin ölçüsünü ve durak yerini yazınız.", "11'li hece ölçüsü; 6+5 durak", 6),
   ("b", "Üçüncü dizedeki sorunu ve nasıl düzeltilebileceğini yazınız.", "12 hece, ölçü bozulmuş; bir hece çıkarılmalı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Ölçü belirlenmemiş.", **W("V05")))
O.append(M("O", "metin", "\"Akşam iner köyün taşları\nSessizce döner kuşları\"",
  [("a", "Dizelerdeki redifi ve uyağı yazınız.", "Redif: -ları; uyak: -ş (yarım uyak)", 6),
   ("b", "Uyağın türünü gerekçesiyle yazınız.", "Yarım uyak; tek ses (ş) benzeşiyor", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Redif-uyak ayrılmamış."))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "İki şiir arasındaki üç biçim farkını yazınız.", "Ölçü (eşit/farklı), uyak (var/yok), nazım birimi (dörtlük/düzensiz)", 6),
   ("b", "Sağdaki şiirin ölçü türünü yazınız.", "Serbest ölçü", 6)],
  "a ve b doğru: 12 puan.", "a her fark 2; b 6.", "Fark belirlenmemiş.", **W("V03")))
O.append(M("Z", "grafik", "Grafikte bir dörtlükte dizelerin hece sayıları verilmiştir: 1. dize 8, 2. dize 8, 3. dize 8, 4. dize 7.",
  [("a", "Şiirin ölçüsünü ve ölçüye uymayan dizeyi yazınız.", "8'li hece; 4. dize", 5),
   ("b", "Dördüncü dizeyi düzeltmek için ne yapılması gerektiğini yazınız.", "Bir hece eklenmeli", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Doğayı ya da okulunuzu konu alan, iki dörtlükten oluşan bir şiir yazınız. Şiirinizde bütün dizeler aynı hece sayısında olsun ve kıtalarda çapraz (abab) ya da düz (aabb) uyak düzenini kullanınız. Şiirin altına her dizenin hece sayısını, kullandığınız uyak düzenini, en az bir uyak ve bir redif örneğini yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki dörtlük 8; eşit hece sayısı 10; uyak düzeni 10; uyak örneği 6; redif örneği 6; hece sayılarının gösterilmesi 5; yazım-noktalama 8.", "Şiir yazılmamış.",
  puan=53, beklenen="Eşit heceli, abab ya da aabb uyak düzeninde iki dörtlük ve biçim çözümlemesi.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O17", "Şiirin Biçim Özellikleri", S, O, kok)
