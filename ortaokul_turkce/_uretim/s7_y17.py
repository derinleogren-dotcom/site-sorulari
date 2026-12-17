"""7 · T.Y.7.17 · Yazısında düşünceyi geliştirme yollarını kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.17"; MET = "Yazısında düşünceyi geliştirme yollarını kullanabilme"
H = "1. Tema · 1-6. hafta · düşünceyi geliştirme yollarını kullanma"
ETIKETLI = {}
TARIF = {
 "V01": "Yazı sayfasında sütun grafiği; kaynak bandı boş.", "V02": "Bilim insanından alıntı kutusu.",
 "V03": "Genel cümle ve üç örnek: çöp kutusu, bisiklet, fidan.", "V04": "Kâğıt kitap – e-kitap iki sütunlu kutu.",
 "V05": "Kalp ≈ fabrika benzetmesi.", "V06": "Dört paragraf şeridi: tanım, tanık, sayısal veri, benzetme simgeleri.",
 "G01": "Sütun grafik: okulda bisikletle gelen öğrenci sayısı.", "G02": "Sütun grafik: yazılarda kullanılan geliştirme yolu sayısı ve puan.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.17/"
bar(GK + "T7_Y17_G01.png", ["2023", "2024", "2025", "2026"], [20, 35, 60, 95], "Okula bisikletle gelen öğrenci sayısı", 100, "Öğrenci")
bar(GK + "T7_Y17_G02.png", ["1 yol", "2 yol", "3 yol", "4 yol"], [55, 68, 80, 88], "Kullanılan geliştirme yolu sayısına göre yazı puanı", 100, "Puan")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir yazı sayfasının ortasına yerleştirilmiş, son sütunu en yüksek olan dört sütunlu bir grafik ve bir yüzde dilimi vardır; grafiğin altındaki kaynak bandı boş bırakılmıştır.",
"V02": "bir yazı sayfasının ortasında çerçeveli bir alıntı kutusu vardır: solda bir bilim insanı resmi, sağda büyük tırnak işaretleri ve satırlar bulunmaktadır.",
"V03": "bir yazı sayfasında kalın yazılmış genel bir cümle ve altında madde işaretli üç örnek satırı vardır; satır başlarında çöp kutusu, bisiklet ve fidan resimleri bulunmaktadır.",
"V04": "bir yazı sayfasında iki sütunlu bir kutu vardır: solda kâğıt kitap, sağda e-kitap okuyucu; altlarında üçer tik/çarpı satırı bulunmaktadır.",
"V05": "bir yazı sayfasının ortasında bir kalp kesiti ile bir fabrika resmi ve aralarında \"yaklaşık eşittir\" işareti vardır.",
"V06": "alt alta dört paragraf şeridi vardır; şeritlerin solunda sırasıyla eşittir (tanım), tırnak (tanık gösterme), sütun grafiği (sayısal veri) ve yaklaşık eşittir (benzetme) simgeleri bulunmaktadır.",
}.items()}
ILKE = "Yazar; tanımlama, örnekleme, karşılaştırma, benzetme, tanık gösterme ve sayısal verilerden yararlanma yollarını amacına uygun seçerek düşüncesini geliştirir ve destekler."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme (yazma)", mantik=mantik, **k, **V(v))
def gr(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme (yazma)", mantik=mantik, **k)
S = []
S.append(q("O", ["kaynak"], "V01", "", "<b>Yazar, grafiğin altındaki boş kaynak bandını neden doldurmalıdır?</b>",
  ["Sayısal verinin güvenilirliğini göstermek ve okurun doğrulayabilmesini sağlamak için", "Sayfayı süslemek için", "Grafiği büyütmek için", "Yazıyı uzatmak için"], "Kaynak = güvenilirlik.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K1 kaynak gösterme"))
S.append(q("K", ["yol"], "V02", "", "<b>Yazar sayfaya bu kutuyu ekleyerek hangi düşünceyi geliştirme yolunu kullanmıştır?</b>",
  ["Tanık gösterme", "Benzetme", "Örnekleme", "Tanımlama"], "Uzman alıntısı.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K2 alıntı kutusu"))
S.append(q("Z", ["kurallar", "uzun şıklı"], "V02", "Can yazısına bir bilim insanının sözünü eklemek istemektedir.\n\n", "<b>Can'ın alıntıyı doğru kullanması için aşağıdakilerden hangisini yapması gerekir?</b>",
  ["Sözü tırnak içinde aynen aktarmalı, sözün sahibini belirtmeli ve alıntıyı kendi düşüncesine bağlamalıdır.", "Sözü kendi sözüymüş gibi tırnak kullanmadan yazmalı ve kimin söylediğini belirtmemelidir.", "Sözü istediği gibi değiştirerek tırnak içinde vermeli, sahibinin adını yazmamalıdır.", "Alıntıyı yazının sonuna, hiçbir açıklama yapmadan ve konuyla ilişkilendirmeden eklemelidir."], "Doğru alıntı kuralları.",
  {"B": "İntihal.", "C": "Çarpıtma.", "D": "Bağlamsız."}, "K3 alıntı kuralı"))
S.append(q("O", ["örnek"], "V03", "Kalın genel cümle: \"Çevreyi korumak için herkes bir şeyler yapabilir.\"\n\n", "<b>Resimlere uygun örnek satırları hangisinde verilmiştir?</b>",
  ["Atıkları ayrıştırmak – kısa mesafelerde bisiklet kullanmak – fidan dikmek", "Uzun duş almak – araba kullanmak – ağaç kesmek", "Plastik poşet kullanmak – ışıkları açık bırakmak – çöp atmak", "Televizyon izlemek – oyun oynamak – kitap okumak"], "Çöp kutusu, bisiklet, fidan.",
  {"B": "Ters örnekler.", "C": "Ters örnekler.", "D": "Konu dışı."}, "K4 örnek yazma"))
S.append(q("K", ["yol"], "V03", "", "<b>Sayfadaki düzenleme hangi düşünceyi geliştirme yoluna dayanır?</b>",
  ["Örnekleme", "Tanık gösterme", "Benzetme", "Sayısal veri"], "Genel → örnekler.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K5 örnekleme düzeni"))
S.append(q("O", ["karşılaştırma"], "V04", "", "<b>Bu kutudan yola çıkılarak yazılacak paragrafta hangi yol kullanılır ve hangi ifade en uygundur?</b>",
  ["Karşılaştırma – \"Kâğıt kitap göz yormaz; e-kitap ise daha kolay taşınır.\"", "Benzetme – \"Kitap bir dosttur.\"", "Tanımlama – \"Kitap, ciltlenmiş sayfalardır.\"", "Tanık gösterme – \"Yazar şöyle der.\""], "İki sütun, artı-eksi.",
  {"B": "Yol karıştırma.", "C": "Yol karıştırma.", "D": "Yol karıştırma."}, "K6 kutu-karşılaştırma"))
S.append(q("O", ["benzetme"], "V05", "", "<b>Görseldeki benzetmeyi en iyi biçimde yazıya döken cümle hangisidir?</b>",
  ["\"Kalp, vücudumuzda hiç durmadan çalışarak kanı her yere gönderen bir fabrika gibidir.\"", "\"Fabrikalar şehirlerin dışına kurulur.\"", "\"Kalbimiz göğüs kafesimizdedir.\"", "\"Fabrikalarda çok işçi çalışır.\""], "Kalp ≈ fabrika.",
  {"B": "Benzetme yok.", "C": "Bilgi.", "D": "Benzetme yok."}, "K7 benzetme yazma"))
S.append(q("Z", ["öncüllü"], "V06", "Bir öğrencinin yazısındaki paragraflar:\nI. \"Vatanseverlik, insanın yurduna duyduğu derin sevgidir.\"\nII. \"Atatürk 'Ne mutlu Türküm diyene!' demiştir.\"\nIII. \"Örneğin Kurtuluş Savaşı'nda Şerife Bacı cepheye kağnıyla cephane taşımıştır.\"\nIV. \"Vatan, bir ağacın kökleri gibidir; bizi toprağa bağlar.\"\n\n", "<b>Numaralanmış paragraflardan hangisi şeritlerdeki dört simgeden hiçbirine karşılık gelmez?</b>",
  ["III", "I", "II", "IV"], "I tanım, II tanık, IV benzetme; III örnekleme (şeritte yok).",
  {"B": "Tanım şeridi.", "C": "Tanık şeridi.", "D": "Benzetme şeridi."}, "K8 şerit eşleştirme"))
S.append(q("K", ["eksik yol"], "V06", "", "<b>Şeritlerde gösterilmeyen düşünceyi geliştirme yolu hangisidir?</b>",
  ["Örnekleme", "Tanımlama", "Tanık gösterme", "Benzetme"], "Dört simge: tanım, tanık, sayısal, benzetme.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K9 eksik yol"))
S.append(gr("O", ["bağlam"], "G01", "Grafikte okula bisikletle gelen öğrenci sayısı verilmiştir: 2023'te 20, 2024'te 35, 2025'te 60, 2026'da 95.\n\n", "<b>\"Okulumuzda bisiklet kullanımı hızla yaygınlaşıyor.\" düşüncesini bu grafikle destekleyen en uygun cümle hangisidir?</b>",
  ["\"Bisikletle gelen öğrenci sayısı dört yılda 20'den 95'e çıkmıştır.\"", "\"Bisiklet sağlıklı bir taşıttır.\"", "\"Bisiklet, iki tekerlekli bir taşıttır.\"", "\"Bisikletler rengârenktir.\""], "Sayısal veri.",
  {"B": "Veri yok.", "C": "Tanım.", "D": "İlgisiz."}, "K10 grafikle destek"))
S.append(gr("Z", ["öncüllü"], "G02", "Bir sınıfta yazılar, içlerinde kullanılan düşünceyi geliştirme yolu sayısına göre gruplanmış ve ortalama puanları hesaplanmıştır: 1 yol 55, 2 yol 68, 3 yol 80, 4 yol 88.\n\nI. Kullanılan yol sayısı arttıkça ortalama puan artmıştır.\nII. 4 yol kullananların puanı, 1 yol kullananlardan 33 puan fazladır.\nIII. 2 yol kullananlar en yüksek puanı almıştır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "88-55=33.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K11 grafik-puan", sabit_sira=True))
S.append(q("Z", ["sayısal"], "V01", "Yazının ana düşüncesi: \"Okulumuzda kitap okuma oranı her yıl artıyor.\"\n\n", "<b>Grafiğin bu yazıya en uygun katkısı hangisidir?</b>",
  ["Ana düşünceyi somut ve ölçülebilir verilerle destekleyerek inandırıcılığı artırır.", "Yazının konusunu değiştirir.", "Yazıyı yalnızca görsel olarak süsler.", "Yazıyı kısaltır."], "Sayısal veri = kanıt.",
  {"B": "Ters.", "C": "Dar.", "D": "İlgisiz."}, "K12 grafik katkısı"))
S.append(t("K", ["tanım"], "\"Yazının ilk paragrafında 'Empati' kavramını açıklamak isteyen Elif'in yazacağı cümle:\"\n\n<b>Bu amaca en uygun cümle hangisidir?</b>",
  ["\"Empati, kendimizi başkasının yerine koyarak onun duygularını anlamaya çalışmaktır.\"", "\"Empati çok önemlidir.\"", "\"Herkes empati kurmalıdır.\"", "\"Dün arkadaşıma empatiyle yaklaştım.\""], "Tanım.",
  {"B": "Yargı.", "C": "Öneri.", "D": "Anlatım."}, "K13 tanım yazma"))
S.append(t("O", ["seçim"], "\"Ali, 'Sağlıklı beslenme' yazısında 'Şeker tüketimi çocuklarda diş çürüklerini artırır.' düşüncesini en inandırıcı biçimde desteklemek istiyor.\"\n\n<b>Ali'nin seçmesi gereken en uygun destek hangisidir?</b>",
  ["Bir sağlık kuruluşunun araştırmasından alınmış sayısal veri", "Şekerin tatlı olduğunu belirten cümle", "Kendi sevdiği tatlıyı anlatan cümle", "Şekeri kara bir buluta benzeten cümle"], "Kanıt gücü.",
  {"B": "Destek değil.", "C": "Kişisel.", "D": "Benzetme zayıf kanıt."}, "K14 en güçlü destek"))
S.append(t("Z", ["uzun şıklı"], "\"Zeynep 'Kitap okumak hayal gücünü geliştirir.' cümlesiyle başlayan bir paragraf yazacaktır.\"\n\n<b>Bu düşünceyi birden çok geliştirme yoluyla destekleyen en iyi paragraf devamı hangisidir?</b>",
  ["\"Kitaplar, bizi başka dünyalara taşıyan uçan halılar gibidir. Örneğin bir masal okurken kendimizi bir sarayda bulabiliriz. Bir araştırmaya göre düzenli okuyan çocukların yaratıcılık puanı yüzde otuz daha yüksektir.\"", "\"Kitap okumak hayal gücünü geliştirir. Hayal gücü önemlidir. Bu yüzden kitap okumak hayal gücünü geliştirir.\"", "\"Ben kitap okumayı severim. Dün de bir kitap okudum. Kitabın kapağı maviydi ve çok güzeldi.\"", "\"Kitaplar kâğıttan yapılır. Kâğıt ağaçlardan elde edilir. Ağaçlar ormanlarda yetişir.\""], "Benzetme + örnek + sayısal veri.",
  {"B": "Tekrar.", "C": "Konu dışı anlatım.", "D": "Konu dışı."}, "K15 çoklu yol"))
S.append(t("O", ["hata"], "\"Can'ın paragrafı: 'Spor sağlığa çok yararlıdır. Spor yapmak iyidir. Herkes spor yapmalıdır, çünkü spor yararlıdır.'\"\n\n<b>Can'ın paragrafındaki temel sorun hangisidir?</b>",
  ["Düşünce hiçbir geliştirme yoluyla desteklenmemiş, aynı yargı tekrar edilmiştir.", "Paragraf çok fazla örnek içermektedir.", "Paragrafta çok sayıda sayısal veri vardır.", "Paragraf yalnızca alıntılardan oluşmaktadır."], "Destek yok, tekrar.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K16 desteksiz yargı"))
S.append(t("K", ["örnek"], "\"Türkçemizde yabancı dillerden geçmiş pek çok sözcük vardır. ________\"\n\n<b>Boşluğa örnekleme yoluyla getirilebilecek en uygun cümle hangisidir?</b>",
  ["\"Örneğin 'kitap' Arapçadan, 'pantolon' Fransızcadan gelmiştir.\"", "\"Dil, insanlar arasında anlaşmayı sağlar.\"", "\"Türkçe güzel bir dildir.\"", "\"Dil, bir milletin aynası gibidir.\""], "\"Örneğin\" + somut örnek.",
  {"B": "Tanım.", "C": "Yargı.", "D": "Benzetme."}, "K17 örnek ekleme"))
S.append(t("Z", ["öncüllü"], "\"Elif'in yazısındaki cümleler: (I) 'Bal arıları dans ederek iletişim kurar.' (II) 'Arı uzmanı Prof. Ayşe Yılmaz, \"Bir arı kovanı, kusursuz işleyen bir şehirdir.\" diyor.' (III) 'Bir kovanda yaklaşık 50 bin arı yaşar.'\"\n\n<b>II ve III numaralı cümlelerde sırasıyla hangi yollar kullanılmıştır?</b>",
  ["Tanık gösterme – sayısal veri", "Benzetme – tanımlama", "Sayısal veri – örnekleme", "Tanımlama – benzetme"], "Uzman sözü; 50 bin.",
  {"B": "Yol karıştırma.", "C": "Sıra hatası.", "D": "Yol karıştırma."}, "K18 iki cümle"))
S.append(t("O", ["bağlam"], "\"Defne, ikna edici bir yazıda 'Okul bahçesine güneş paneli kurulmalı.' önerisini destekleyecektir.\"\n\n<b>Defne'nin önerisini karşılaştırma yoluyla destekleyen cümle hangisidir?</b>",
  ["\"Güneş paneli, elektrik faturasını yarıya indirirken kömürle üretilen elektrik gibi havayı da kirletmez.\"", "\"Güneş paneli, güneş ışığını elektriğe dönüştüren düzenektir.\"", "\"Mühendis Can Bey güneş enerjisini çok önemsiyor.\"", "\"Güneş, dünyamızın ışık kaynağıdır.\""], "Güneş paneli vs kömür.",
  {"B": "Tanım.", "C": "Tanık.", "D": "Bilgi."}, "K19 karşılaştırma desteği"))
S.append(t("K", ["amaç"], "<b>Yazar düşüncesini geliştirme yollarıyla desteklediğinde okur üzerindeki en önemli etkisi hangisidir?</b>",
  ["Düşünce daha açık, anlaşılır ve inandırıcı olur.", "Yazı karmaşıklaşır.", "Okur konudan uzaklaşır.", "Yazının konusu değişir."], "Açıklık + inandırıcılık.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K20 etki"))
O = []
O.append(M("K", "resim", R + D["V06"].strip(),
  [("a", "\"Ağaç dikmek geleceğe yatırımdır.\" düşüncesi için tanım ve benzetme şeritlerine birer cümle yazınız.", "Tanım ve benzetme cümleleri", 6),
   ("b", "Aynı düşünce için tanık gösterme ve sayısal veri şeritlerine birer cümle yazınız.", "Alıntı ve sayı içeren cümleler", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Cümle yazılmamış.", **W("V06")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Kâğıt kitap ve e-kitabın ikişer özelliğini yazınız.", "Göz yormaz, sayfa kokusu / kolay taşınır, ışıklı ekran vb.", 6),
   ("b", "Bu özellikleri kullanarak karşılaştırma yoluyla bir paragraf yazınız.", "Karşılaştırma ifadeli paragraf", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Karşılaştırma yok.", **W("V04")))
O.append(M("O", "metin", "\"Can'ın paragrafı: 'Spor sağlığa çok yararlıdır. Spor yapmak iyidir. Herkes spor yapmalıdır, çünkü spor yararlıdır.'\"",
  [("a", "Paragraftaki sorunu yazınız.", "Destek yok, tekrar", 6),
   ("b", "Paragrafı en az iki farklı geliştirme yolu kullanarak yeniden yazınız.", "Örnek, sayısal veri, tanık vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sorun belirlenmemiş."))
O.append(M("Z", "grafik", "Grafikte okula bisikletle gelen öğrenci sayısı verilmiştir: 2023'te 20, 2024'te 35, 2025'te 60, 2026'da 95.",
  [("a", "Grafikteki artışı bir sayısal veri cümlesiyle yazınız.", "Dört yılda 20'den 95'e çıktı", 5),
   ("b", "Bu cümleyi kullanarak \"Okulumuza bisiklet park yeri yapılmalı\" önerisini destekleyiniz.", "Veriye dayalı öneri", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "\"Teknolojiyi bilinçli kullanmalıyız.\" düşüncesini savunan bir yazı yazınız. Yazınızda en az dört farklı düşünceyi geliştirme yolu kullanınız (tanımlama, örnekleme, karşılaştırma, benzetme, tanık gösterme, sayısal veri). Tanık gösterme ve sayısal veri kullandıysanız kaynağını belirtiniz. Yazınızın altına her yolu hangi cümlede kullandığınızı gösteriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört yolun amaca uygun kullanımı (her biri 8) 32; kaynak belirtme 4; yolların gösterilmesi 5; tutarlılık 4; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="En az dört geliştirme yolunun kullanıldığı, kaynaklı ve gösterimli en az 8 cümlelik yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y17", "Düşünceyi Geliştirme Yollarını Kullanma", S, O, kok)
