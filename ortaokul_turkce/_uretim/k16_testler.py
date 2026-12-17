"""T.K.5.16 · Düşünceyi geliştirme yollarını kullanarak konuşmasını yapılandırabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.16"; MET = "Düşünceyi geliştirme yollarını kullanarak konuşmasını yapılandırabilme"
H = "3. Tema Duygularımı Tanıyorum · 13-15. hafta · düşünceyi geliştirme yolları"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.16/"
ETIKETLI = {}
TARIF = {
 "V01": "Sınıfta Can panodaki daire grafiği gösteriyor; grafikte büyük mavi, yeşil, sarı ve küçük kırmızı dilimler var.",
 "V02": "Sınıfta Elif masadaki üç nesneyi (gazete, konserve kutusu, plastik su matarası) gösteriyor.",
 "V03": "Defne iki saksıyı gösteriyor: pencere önünde güneş alan yemyeşil bitki ve odanın karanlık köşesinde yaprakları sararmış bitki; aralarında terazi simgesi.",
 "V04": "Sınıfta Emre elinde açık bir kitapla panoyu gösteriyor; panoda beyaz önlüklü bir bilim insanı portresi ve büyük tırnak işareti.",
 "V05": "Zeynep kürsüde konuşuyor; ekranda bir sözlük, ondan çıkan bir ok ve pusula resmi.",
 "G01": "Sütun grafik: 5-A sınıfındaki öğrencilerin konuşmalarında en çok kullandıkları düşünceyi geliştirme yolu: örnekleme 10, karşılaştırma 6, sayısal veri 5, tanık gösterme 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K16_G01.png", ["Örnekleme", "Karşılaştırma", "Sayısal veri", "Tanık gösterme"], [10, 6, 5, 3], "En çok kullanılan düşünceyi geliştirme yolu", 12, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-A sınıfındaki 24 öğrenci, yaptıkları konuşmalarda en çok kullandıkları düşünceyi geliştirme yolunu belirtti; her öğrenci tek yol seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "yol"], "resim", R + "Can, evlerde suyun en çok nerede harcandığını anlatırken panodaki grafiği gösteriyor.\n\n<b>Can'ın konuşmasında kullandığı düşünceyi geliştirme yolu hangisidir?</b>",
  ["Sayısal verilerden yararlanma", "Benzetme", "Tanık gösterme", "Tanımlama"], "A", "Sayısal veriler, oran ve miktarlarla düşünceyi destekler.", "Daire grafik su tüketimini oranlarla gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: benzerlik kurulmamıştır.", "C": "Karıştırılan kavram: söz aktarılmamıştır.", "D": "Karıştırılan kavram: tanım yapılmamıştır."}, beceri="yolu belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "veri cümlesi"], "resim", R + "Grafikteki mavi dilim banyoda harcanan suyu, kırmızı dilim mutfakta içme suyunu gösteriyor.\n\n<b>Can'ın grafiğe dayanarak söyleyebileceği en uygun cümle hangisidir?</b>",
  ["\"Grafikte görüldüğü gibi suyun neredeyse yarısı banyoda harcanıyor; bu yüzden duş süremizi kısaltmalıyız.\"", "\"Suyun en çok içmek için harcandığını görüyoruz.\"", "\"Grafikte dört renk var; çok güzel görünüyor.\"", "\"Su, hayatımız için çok önemlidir.\""], "A", "Sayısal veri, düşünceyi kanıtlamak için yorumlanarak kullanılır.", "Mavi dilim en büyüktür, yaklaşık yarıdır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kırmızı dilim en küçüktür.", "C": "Doğru ama ilgisiz: veri yorumlanmamıştır.", "D": "Eksik adım: veri kullanılmamıştır."}, beceri="veriyi konuşmada kullanma", mantik="K13 içerik üretme", **V("V01")))
S.append(Q("K", ["görselli", "metin", "örnekleme"], "resim", R + "Elif, \"Geri dönüşüm evimizde başlar.\" düşüncesini anlatıyor ve masadaki nesneleri tek tek gösteriyor.\n\n<b>Elif'in kullandığı düşünceyi geliştirme yolu hangisidir?</b>",
  ["Örnekleme", "Karşılaştırma", "Sayısal verilerden yararlanma", "Tanık gösterme"], "A", "Örnekleme, düşünceyi somut örneklerle açıklamaktır.", "Gazete, konserve kutusu ve matara geri dönüşüm örnekleridir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: iki şey kıyaslanmamıştır.", "C": "Karıştırılan kavram: sayı yoktur.", "D": "Karıştırılan kavram: kimsenin sözü aktarılmamıştır."}, beceri="örneklemeyi tanıma", mantik="K11 kavram", **V("V02")))
S.append(Q("O", ["görselli", "metin", "örnek cümle"], "resim", R + "<b>Elif'in örneklemeyi doğru kullandığı cümle hangisidir?</b>",
  ["\"Okuduğumuz gazeteler, yemeklerden kalan konserve kutuları ve plastik matara gibi pek çok eşya geri dönüştürülebilir.\"", "\"Geri dönüşüm çok önemlidir, herkes bunu bilmelidir.\"", "\"Plastik, camdan daha hafiftir.\"", "\"Ünlü bir çevreci, 'Doğa bize emanettir.' demiştir.\""], "A", "Örnekleme cümlesi somut örnekler sıralar.", "A, masadaki üç nesneyi örnek gösterir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: örnek yoktur.", "C": "Karıştırılan kavram: karşılaştırmadır.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="örnek cümle", mantik="K4b ipucu", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "karşılaştırma"], "resim", R + "<b>Defne'nin iki saksıyı göstererek ulaşmak istediği sonuç en çok hangisidir?</b>",
  ["Bitkilerin sağlıklı büyümesi için güneş ışığına ihtiyaç vardır.", "Bitkiler karanlıkta daha hızlı büyür.", "Saksıların rengi bitkinin büyümesini etkiler.", "Bitkiler yalnızca su ile yaşar."], "A", "Karşılaştırmada iki durumun farkından bir sonuç çıkarılır.", "Güneş alan bitki yeşil, karanlıktaki bitki sararmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: karanlıktaki bitki sararmıştır.", "C": "Doğru ama ilgisiz: saksılar aynıdır.", "D": "Eksik adım: ışığın etkisi yok sayılmıştır."}, beceri="karşılaştırmadan sonuç", mantik="K4 çıkarım", **V("V03")))
S.append(Q("O", ["görselli", "metin", "sembol"], "resim", R + "<b>Resimdeki terazi simgesi, Defne'nin kullandığı hangi düşünceyi geliştirme yolunu anlatmaktadır?</b>",
  ["Karşılaştırma", "Tanımlama", "Tanık gösterme", "Sayısal verilerden yararlanma"], "A", "Terazi, iki şeyin tartılmasını yani kıyaslanmasını simgeler.", "Terazi iki saksının arasındadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tanım yoktur.", "C": "Karıştırılan kavram: alıntı yoktur.", "D": "Karıştırılan kavram: sayı yoktur."}, beceri="görsel sembol", mantik="K12b şema", **V("V03")))
S.append(Q("K", ["görselli", "metin", "tanık"], "resim", R + "<b>Emre'nin konuşmasında kullandığı düşünceyi geliştirme yolu ve amacı hangisidir?</b>",
  ["Tanık gösterme: Bir bilim insanının sözünü aktararak düşüncesini güçlendirmek", "Örnekleme: Bir bilim insanını örnek vererek konuyu süslemek", "Tanımlama: Bilim insanı kavramının anlamını açıklamak", "Sayısal veri: Bilim insanının yaşını söylemek"], "A", "Tanık göstermede uzman birinin sözü aktarılır, düşünce güçlendirilir.", "Portre ve tırnak işareti, bir sözün aktarıldığını gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: söz aktarımı örnekleme değildir.", "C": "Karıştırılan kavram: tanım yapılmamıştır.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="tanık göstermeyi tanıma", mantik="K6 neden", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Emre'nin tanık gösterirken yapması <u>uygun olmayan</u> davranış hangisidir?</b>",
  ["Aktardığı sözün kime ait olduğunu söylememek", "Sözü değiştirmeden olduğu gibi aktarmak", "Sözün kaynağı olan kitabın adını belirtmek", "Aktardığı sözün kendi düşüncesini nasıl desteklediğini açıklamak"], "A", "Tanık gösterirken sözün sahibi belirtilmelidir.", "Söz sahibi belirtilmezse tanık gösterme işlevini yitirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="tanık gösterme kuralı", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["görselli", "metin", "tanımlama"], "resim", R + "Zeynep, \"Yön bulma\" konulu konuşmasına ekrandaki görsellerle başlıyor.\n\n<b>Zeynep'in konuşmasına en uygun başlangıç cümlesi hangisidir?</b>",
  ["\"Sözlüğe göre pusula, yönleri gösteren ve iğnesi hep kuzeyi gösteren bir araçtır.\"", "\"Pusulam çok güzel ve parlak.\"", "\"Pusula, saatten daha küçüktür.\"", "\"Dedem, 'Kaybolursan pusulana bak.' derdi.\""], "A", "Tanımlama, bir kavramın ne olduğunu açıklar.", "Sözlükten pusulaya giden ok, tanım yapıldığını gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: tanım değildir.", "C": "Karıştırılan kavram: karşılaştırmadır.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="tanım cümlesi", mantik="K5 giriş", **V("V05")))
S.append(Q("K", ["görselli", "metin", "ilişki"], "resim", R + "<b>Ekrandaki sözlükten pusulaya giden ok neyi anlatmaktadır?</b>",
  ["Pusula sözcüğünün anlamının sözlükten açıklanacağını", "Sözlüğün pusulaya dönüştüğünü", "Pusulanın sözlükten daha önemli olduğunu", "Zeynep'in sözlük satın alacağını"], "A", "Tanımlama yolunda kavramın anlamı açıklanır.", "Ok sözlükten pusulaya yönelir: kavramın sözlük anlamı.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sembol gerçek sanılmıştır.", "C": "Doğru ama ilgisiz: değer karşılaştırması yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="görsel ilişki", mantik="K4c görsel ipucu", **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az kullanılan düşünceyi geliştirme yolu hangisidir?</b>",
  ["Tanık gösterme", "Örnekleme", "Karşılaştırma", "Sayısal veri"], "A", "En kısa sütun en az değeri gösterir.", "Tanık gösterme 3 ile en kısadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en çok kullanılandır.", "C": "Grafik okuma hatası: 6'dır.", "D": "Grafik okuma hatası: 5'tir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Örneklemeyi seçenler, sayısal veriyi seçenlerden kaç kişi fazladır?</b>",
  ["5", "4", "7", "6"], "A", "İki sütunun farkı alınır.", "10 - 5 = 5", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: örnekleme ile karşılaştırma farkıdır.", "C": "Karıştırılan kavram: örnekleme ile tanık gösterme farkıdır.", "D": "Karıştırılan kavram: karşılaştırma sayısıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Örneklemeyi seçenler, tanık göstermeyi seçenlerin üç katından fazladır.\nII. Karşılaştırma ile sayısal veriyi seçenlerin toplamı 11'dir.\nIII. Öğrencilerin yarısı örneklemeyi seçmiştir.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "10 > 9 (I doğru). 6 + 5 = 11 (II doğru). 24'ün yarısı 12; 10 ≠ 12 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Ozan, \"Kitap okumak hayal gücümüzü geliştirir.\" düşüncesini sınıfta savunacak ve konuşmasında birden fazla düşünceyi geliştirme yolu kullanmak istiyor.\n\n<b>Ozan'ın konuşma planlarından hangisi bu amaca en uygundur?</b>",
  ["Bir yazarın okumayla ilgili sözünü aktarmak, okuduğu bir masaldan hayalinde canlandırdığı bir sahneyi örnek vermek ve kitap okuyan ile okumayan iki arkadaşın hayal gücünü karşılaştırmak", "Konuşma boyunca yalnızca \"Kitap okumak çok önemlidir.\" cümlesini farklı sözcüklerle tekrar etmek", "Kitap okumanın faydalarını söylemeden en sevdiği bilgisayar oyununu ayrıntılı biçimde anlatmak", "Hiçbir örnek ya da kanıt kullanmadan dinleyicilere kitap okumalarını emretmek"], "A", "Düşünce; tanık gösterme, örnekleme ve karşılaştırma gibi yollarla desteklenir.", "A, üç farklı yolu düşünceyle ilişkili biçimde kullanır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: destek yoktur.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Eksik adım: kanıt yoktur."}, beceri="yolları birleştirme", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci konuşmalarında kullandıkları düşünceyi geliştirme yolunu şöyle açıkladı:\n\nEge: \"Kedilerin evcil olduğunu anlatırken kendi kedimi örnek verdim; bu örneklemedir.\"\nNil: \"Bisiklet ile otomobilin çevreye etkisini kıyasladım; bu karşılaştırmadır.\"\nBerk: \"Sınıfımızın yüzde altmışının spor yaptığını söyledim; bu tanık göstermedir.\"\nAda: \"Dostluğun ne olduğunu açıklayarak başladım; bu tanımlamadır.\"\n\n<b>Hangi öğrencinin açıklaması <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Oran ve sayılarla destekleme sayısal veri kullanmaktır.", "Berk'in kullandığı yol sayısal veridir, tanık gösterme değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış adlandırma", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "yol-cümle"], "metin", "I. \"Ağaçlar havayı temizler; örneğin bir çınar ağacı her gün çevresindeki havayı tazeler.\"\nII. \"Ünlü bir doktor, 'Sağlığın ilk şartı uykudur.' der.\"\nIII. \"Kardeşlik, aynı anne babadan doğmuş kişiler arasındaki bağdır.\"\n\n<b>Cümleler ile düşünceyi geliştirme yollarının doğru eşleştirilmesi hangisidir?</b>",
  ["I: örnekleme · II: tanık gösterme · III: tanımlama", "I: tanımlama · II: tanık gösterme · III: örnekleme", "I: örnekleme · II: tanımlama · III: tanık gösterme", "I: tanık gösterme · II: örnekleme · III: tanımlama"], "A", "Her cümlenin kullandığı yol belirlenir.", "\"Örneğin\" örneklemedir; doktorun sözü tanık göstermedir; \"... bağdır\" tanımlamadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile III karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile II karışmıştır."}, beceri="yol eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Su şöyle diyor: \"Konuşmamda düşüncemi bir kez söylemem yeterli; örnek ya da kanıt vermeme gerek yok.\"\n\n<b>Su'nun düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Düşüncemi örnek, karşılaştırma ya da kanıtlarla desteklersem daha inandırıcı olur.\"", "\"Düşüncemi ne kadar çok tekrar edersem o kadar inandırıcı olur.\"", "\"Düşüncemi hiç söylemeden yalnızca örnek veririm.\"", "\"Konuşmada düşünce söylemek gereksizdir.\""], "A", "Düşünceyi geliştirme yolları konuşmayı inandırıcı kılar.", "A, desteklemenin önemini vurgular.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tekrar kanıt değildir.", "C": "Eksik adım: ana düşünce kaybolur.", "D": "Ters ilişki: ana düşünce gereklidir."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Karşılaştırmada iki ya da daha fazla varlığın benzer ve farklı yönleri ortaya konur.\nII. Örnekleme, soyut bir düşünceyi somutlaştırır.\nIII. Tanık göstermede aktarılan sözün kime ait olduğu gizlenir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Tanık göstermede sözün sahibi belirtilir.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="yollar bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("O", ["metin", "sıralama", "yapı"], "metin", "Kaan'ın \"Spor sağlığımızı korur.\" konulu konuşmasının cümleleri karışık verilmiştir:\n1. \"Örneğin her gün yürüyüş yapan dedem, yaşıtlarından daha zinde.\"\n2. \"Bugün size sporun sağlığımıza etkisini anlatacağım.\"\n3. \"Bu yüzden hepimiz her gün biraz hareket etmeliyiz.\"\n4. \"Spor, kalbimizi ve kaslarımızı güçlendirir.\"\n\n<b>Konuşmanın doğru sıralaması hangisidir?</b>",
  ["2 - 4 - 1 - 3", "4 - 2 - 1 - 3", "2 - 1 - 4 - 3", "2 - 4 - 3 - 1"], "A", "Giriş, düşünce, destek (örnek) ve sonuç sırası izlenir.", "Giriş (2), düşünce (4), örnek (1), sonuç (3).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: giriş başta olmalıdır.", "C": "Ters ilişki: örnek düşünceden sonra gelir.", "D": "Ters ilişki: sonuç en sondadır."}, beceri="konuşmayı yapılandırma", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "destek"], "metin", "Ana düşünce: \"Teknolojiyi dengeli kullanmalıyız.\"\n\n<b>Aşağıdakilerden hangisi bu düşünceyi sayısal veriyle desteklemektedir?</b>",
  ["\"Araştırmalara göre günde üç saatten fazla ekrana bakan çocukların yarısı uyku sorunu yaşıyor.\"", "\"Telefon, eski zamanlardaki mektup gibidir.\"", "\"Örneğin kardeşim tableti bırakınca daha neşeli oluyor.\"", "\"Teknoloji, bilginin araçlarla uygulanmasıdır.\""], "A", "Sayısal veri, miktar ve oranlarla destek sağlar.", "A, \"üç saat\" ve \"yarısı\" gibi sayısal bilgiler içerir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: benzetmedir.", "C": "Karıştırılan kavram: örneklemedir.", "D": "Karıştırılan kavram: tanımlamadır."}, beceri="destek türünü ayırt etme", mantik="K10 ayırt etme", baglam=False))
O = []
O.append(M("K", "resim", R + "Resimde Elif, \"Geri dönüşüm evimizde başlar.\" düşüncesini anlatırken masadaki gazete, konserve kutusu ve su matarasını gösteriyor.",
  [("a", "Elif'in kullandığı düşünceyi geliştirme yolunu adlandırıp gerekçesini yazınız.", "Örnekleme; düşüncesini somut nesnelerle örneklendirmiştir.", 6),
   ("b", "Elif'in bu yolla kurabileceği bir cümle yazınız.", "Örnek: Gazeteler, konserve kutuları ve plastik şişeler gibi atıklar geri dönüştürülebilir.", 6)],
  "a ve b doğru: 12 puan.", "a'da ad 3, gerekçe 3; b 6 puan.", "Yol belirlenememiş.", **W("V02")))
O.append(M("O", "resim", R + "Resimde Defne, güneş alan yeşil bitki ile karanlık köşedeki sararmış bitkiyi gösteriyor; aralarında terazi simgesi var.",
  [("a", "Defne'nin kullandığı düşünceyi geliştirme yolunu ve iki bitki arasındaki farkı yazınız.", "Karşılaştırma · Güneş alan bitki yeşil ve sağlıklı, karanlıktaki bitki sararmış.", 6),
   ("b", "Bu karşılaştırmadan çıkan sonucu bir cümleyle yazınız.", "Bitkilerin sağlıklı büyümesi için güneş ışığı gerekir.", 6)],
  "a ve b doğru: 12 puan.", "a'da yol 3, fark 3; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az kullanılan yolları sayılarıyla yazınız.", "En çok: örnekleme (10) · En az: tanık gösterme (3)", 6),
   ("b", "Tanık göstermeyi kullanmak isteyen bir arkadaşınıza iki öneri yazınız.", "Sözün sahibini belirtmek; sözü değiştirmeden aktarmak; sözün düşünceyi nasıl desteklediğini açıklamak; güvenilir bir kaynak seçmek (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her öneri 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resimde Zeynep kürsüde konuşuyor; ekranda sözlükten pusulaya giden bir ok var.",
  [("a", "Zeynep'in kullandığı düşünceyi geliştirme yolunu adlandırıp pusula için bu yolla bir cümle yazınız.", "Tanımlama · Pusula, yönleri bulmaya yarayan, iğnesi kuzeyi gösteren bir araçtır.", 5),
   ("b", "Zeynep'in konuşmasını sürdürürken pusulayla ilgili örnekleme yapan bir cümle yazınız.", "Örnek: Dağcılar, denizciler ve izciler yollarını pusulayla bulur.", 6)],
  "a ve b doğru: 11 puan.", "a'da yol 2, cümle 3; b 6 puan.", "Yol belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "\"Arkadaşlık, hayatımızı güzelleştirir.\" düşüncesini sınıfta savunacağınız kısa bir konuşma yapacağınızı düşününüz. Konuşmanızın metnini en az 8 cümleyle yazınız. Konuşmanıza arkadaşlığın tanımıyla başlayınız. Düşüncenizi desteklemek için en az bir örnek, bir karşılaştırma ve bir tanık gösterme (bir büyüğünüzün ya da bir yazarın sözü) kullanınız. Konuşmanızı giriş, gelişme ve sonuç düzeninde yapılandırınız ve sonuçta düşüncenizi yeniden vurgulayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Tanımla giriş 8; örnek 8; karşılaştırma 8; tanık gösterme (söz sahibiyle) 8; giriş-gelişme-sonuç düzeni 8; sonuçta düşüncenin vurgulanması 5; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Arkadaşlığın tanımıyla başlayan; örnek, karşılaştırma ve sahibi belirtilmiş bir alıntı içeren; giriş-gelişme-sonuç düzeninde ilerleyip düşünceyi yeniden vurgulayan en az 8 cümlelik konuşma metni.", cevap_mm=130))
bitir(5, K, MET, H, "T5_K16", "Düşünceyi Geliştirme Yolları", S, O, kok)
