"""7 · T.K.7.2 · Konuşma yöntem ve teknikleri seçimi · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.2"; MET = "Konuşma yöntem ve tekniklerine yönelik seçimlerini yönetebilme"
H = "1. Tema · 1-2. hafta · konuşma teknikleri"
ETIKETLI = {}
TARIF = {
 "V01": "Emre soru-cevap tekniği kullanıyor.", "V02": "Defne Güneş Sistemi afişiyle anlatıyor.", "V03": "Kerem uçurtma yaparak gösteriyor.",
 "V04": "Ayşe arkadaşlarına hikâye anlatıyor.", "V05": "Sahnede doktor ve astronot rolleri.", "V06": "Dört teknik kartı.",
 "G01": "Sütun grafik: dinleyicilerin en çok hatırladığı sunumlar (tekniğe göre).",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.2/"
bar(GK + "T7_K2_G01.png", ["Düz anlatım", "Görsel destekli", "Gösterip anlatma", "Canlandırma"], [8, 17, 20, 22], "Sunumdan bir hafta sonra konuyu hatırlayan öğrenci sayısı", 25, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "konuşmacı Emre dinleyicilere dönmüştür, eli açıktır; dinleyicilerden üçünün üstünde soru işaretli konuşma balonları, Emre'nin balonunda tik vardır.",
"V02": "Defne panodaki büyük Güneş Sistemi afişini bir çubukla göstermektedir; afişte gezegenler sırayla dizilidir.",
"V03": "Kerem masada uçurtma yapmaktadır; masada uçurtma iskeleti için çaprazlanmış çıtalar vardır; karşısında arkadaşları izlemektedir; Kerem'in konuşma balonunda iki küçük adım resmi vardır.",
"V04": "Ayşe halının ortasında oturmuş bir hikâye anlatmaktadır; çevresinde halka olmuş dört arkadaşının ortak hayal balonunda bir kağnı vardır.",
"V05": "sahnede biri doktor önlüklü, diğeri astronot kostümlü iki öğrenci rol yapmaktadır; önde seyirciler oturmaktadır.",
"V06": "soldan sağa 1-4 diye numaralandırılmış dört kart vardır: 1. harita ve iğne; 2. sütun grafiği; 3. masada somut bir nesne (pusula); 4. açık bir masal kitabı ve kağnı.",
}.items()}
ILKE = "Konuşmacı; amacına, konusuna ve dinleyicisine göre soru-cevap, görsel destekli anlatım, gösterip anlatma, hikâyeleştirme, canlandırma gibi yöntem ve teknikleri seçip uygular."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="konuşma teknikleri", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="konuşma teknikleri", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="konuşma teknikleri", mantik=mantik, **k)
GT = "Grafikte 25 kişilik bir sınıfta farklı tekniklerle yapılan dört sunumun konusunu bir hafta sonra hatırlayan öğrenci sayıları verilmiştir.\n\n"
S = []
S.append(q("K", ["teknik"], "V01", "", "<b>Emre'nin konuşmasında kullandığı teknik hangisidir?</b>",
  ["Soru-cevap", "Hikâye anlatma", "Canlandırma", "Gösterip anlatma"], "Sorular + cevap.", {"B": "Yok.", "C": "Yok.", "D": "Nesne yok."}, "K1 soru-cevap"))
S.append(q("O", ["katkı"], "V01", "", "<b>Bu tekniğin konuşmaya en önemli katkısı hangisidir?</b>",
  ["Dinleyicileri sürece katarak anlamadıkları noktaların açıklığa kavuşmasını sağlaması", "Konuşmayı kısaltması", "Konuşmacının dinlenmesini sağlaması", "Görsel malzeme ihtiyacını artırması"], "Etkileşim.",
  {"B": "Değil.", "C": "Değil.", "D": "İlgisiz."}, "K2 soru-cevap katkısı"))
S.append(q("K", ["görsel"], "V02", "", "<b>Defne'nin afiş kullanmasının konuşmasına katkısı hangisidir?</b>",
  ["Gezegenlerin sırasını ve büyüklüklerini dinleyicinin gözüyle görmesini sağlayarak anlatımı somutlaştırması", "Konuşmayı uzatması", "Defne'nin konuşmasına gerek bırakmaması", "Dinleyicilerin dikkatini dağıtması"], "Somutlaştırma.",
  {"B": "Değil.", "C": "Ters.", "D": "Ters."}, "K3 görsel destek"))
S.append(q("O", ["gösterip anlatma"], "V03", "", "<b>Kerem'in kullandığı tekniğe en uygun konu hangisidir?</b>",
  ["Bir el işinin nasıl yapıldığını adım adım öğretmek", "Bir şiirin duygusunu aktarmak", "Bir tarihî olayın nedenlerini tartışmak", "Bir kitabın yazarını tanıtmak"], "Uygulamalı süreç.",
  {"B": "Uygun değil.", "C": "Tartışma.", "D": "Tanıtım."}, "K4 tekniğe uygun konu"))
S.append(q("Z", ["öncüllü"], "V03", "I. Dinleyiciler işlemi gözleriyle takip edebilmektedir.\nII. Konuşma balonundaki adım resimleri sözlü anlatımı desteklemektedir.\nIII. Bu teknik, soyut kavramları açıklamak için en uygun tekniktir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K5 öncüllü gösterme"))
S.append(q("K", ["hikâye"], "V04", "", "<b>Ayşe'nin kullandığı teknik ve bu tekniğin dinleyiciler üzerindeki etkisi hangisidir?</b>",
  ["Hikâye anlatma; dinleyicilerin zihninde ortak bir görüntü canlandırması", "Soru-cevap; dinleyicilerin soru sorması", "Görsel destekli anlatım; afiş göstermesi", "Canlandırma; dinleyicilerin rol yapması"], "Ortak hayal balonu.",
  {"B": "Yok.", "C": "Afiş yok.", "D": "Yok."}, "K6 hikâye anlatma"))
S.append(q("O", ["canlandırma"], "V05", "", "<b>Sahnedeki öğrencilerin kullandığı teknik, en çok hangi amaca uygundur?</b>",
  ["Meslekleri, o mesleği yapan kişilerin ağzından tanıtarak dinleyiciyi etkilemek", "Sayısal verileri açıklamak", "Bir haritayı betimlemek", "Bir deneyi göstermek"], "Rol yapma.",
  {"B": "Grafik.", "C": "Harita.", "D": "Gösterme."}, "K7 canlandırma amacı"))
S.append(q("Z", ["eşleştirme"], "V06", "I. \"Türkiye'nin en yüksek dağlarını tanıtacağım.\"\nII. \"Okulumuzda yıllara göre öğrenci sayısını anlatacağım.\"\nIII. \"Yön bulmayı öğreteceğim.\"\nIV. \"Dedemden dinlediğim bir masalı anlatacağım.\"\n\n", "<b>Konuşma konularına en uygun kartlar sırasıyla hangileridir?</b>",
  ["1 – 2 – 3 – 4", "2 – 1 – 4 – 3", "1 – 3 – 2 – 4", "4 – 2 – 3 – 1"], "Harita, grafik, pusula, masal.",
  {"B": "Ters.", "C": "II-III ters.", "D": "I-IV ters."}, "K8 konu-kart eşleme"))
S.append(q("K", ["kart seçimi"], "V06", "\"Okulumuzda öğrencilerin en çok tercih ettiği sporları anlatacağım.\"\n\n", "<b>Bu konuşma için en uygun kart hangisidir?</b>",
  ["2", "1", "3", "4"], "Sayısal.", {"B": "Harita.", "C": "Nesne.", "D": "Masal."}, "K9 tek kart seçimi"))
S.append(q("O", ["karşılaştırma"], "V02", "Defne aynı konuyu ertesi gün görme engelli bir arkadaşının da bulunduğu bir grupta anlatacaktır.\n\n", "<b>Defne'nin yöntemini nasıl uyarlaması en uygundur?</b>",
  ["Afişle birlikte gezegenlerin büyüklüklerini farklı boy toplarla dokunarak gösterip ayrıntılı sözlü betimleme yapmak", "Yalnızca afişi göstermeye devam etmek", "Konuşmayı iptal etmek", "Afişi daha büyük yapmak"], "Kapsayıcı yöntem.",
  {"B": "Yetersiz.", "C": "Kaçınma.", "D": "Yetersiz."}, "K10 yönteme uyarlama"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre en az hatırlanan sunum hangi teknikle yapılmıştır?</b>",
  ["Düz anlatım", "Görsel destekli", "Gösterip anlatma", "Canlandırma"], "8.", {"B": "17.", "C": "20.", "D": "22."}, "K11 grafik en az"))
S.append(gr("O", ["hesaplama"], "<b>Canlandırmayla yapılan sunumu hatırlayan öğrenci sayısı, düz anlatımla yapılanı hatırlayandan kaç fazladır?</b>",
  ["14", "22", "8", "12"], "22-8.", {"B": "Değer.", "C": "Değer.", "D": "Yanlış."}, "K12 grafik fark"))
S.append(gr("Z", ["genelleme"], "<b>Grafikten çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Dinleyiciyi sürece katan ve birden çok duyuya hitap eden teknikler, konunun daha iyi hatırlanmasını sağlar.", "Düz anlatım en etkili tekniktir.", "Görsel destek hatırlamayı azaltır.", "Hangi teknik kullanılırsa kullanılsın hatırlama aynıdır."], "8→22.",
  {"B": "Ters.", "C": "Ters.", "D": "Farklı."}, "K13 grafik genelleme"))
S.append(t("K", ["seçim"], "\"Emine, sınıfta 'İlk yardımda yaralı nasıl taşınır?' konulu bir konuşma yapacaktır.\"\n\n<b>Emine'nin seçmesi gereken en uygun teknik hangisidir?</b>",
  ["Bir arkadaşıyla uygulamalı olarak gösterip anlatma", "Yalnızca kâğıttan okuma", "Bir masal anlatma", "Sayısal veriler sunma"], "Uygulama.",
  {"B": "Etkisiz.", "C": "İlgisiz.", "D": "Uygun değil."}, "K14 konuya göre teknik"))
S.append(t("O", ["dinleyici"], "\"Hasan, anaokulu öğrencilerine 'Dişlerimizi neden fırçalamalıyız?' konusunu anlatacaktır.\"\n\n<b>Hasan için en uygun yöntem hangisidir?</b>",
  ["Kuklalarla kısa bir hikâye canlandırıp dişlerini fırçalamayan bir karakterin başına gelenleri anlatmak", "Diş çürüğüyle ilgili istatistikleri okumak", "Diş yapısını tıbbi terimlerle anlatmak", "Uzun bir konferans vermek"], "Yaş grubu.",
  {"B": "Ağır.", "C": "Ağır.", "D": "Sıkıcı."}, "K15 dinleyiciye göre yöntem"))
S.append(t("Z", ["öncüllü"], "\"Yasin, 'Çanakkale Savaşı' konulu konuşmasında şunları yapmıştır: (I) Bir askerin mektubunu okuyarak duygusal bir giriş yaptı. (II) Savaşın kronolojisini bir zaman çizelgesiyle gösterdi. (III) Konuşmasını dinleyicilere 'Sizce bu fedakârlığı nasıl anabiliriz?' diye sorarak bitirdi.\"\n\n<b>Numaralanmış bölümlerde kullanılan teknikler sırasıyla hangisidir?</b>",
  ["Alıntı/hikâyeleştirme – Görsel destek – Soru sorma", "Canlandırma – Sayısal veri – Gösterme", "Soru sorma – Hikâyeleştirme – Görsel destek", "Görsel destek – Alıntı – Canlandırma"], "Sinyaller.",
  {"B": "Yanlış.", "C": "Ters.", "D": "Ters."}, "K16 öncüllü teknikler"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi yöntem seçimini amacına en uygun biçimde yapmıştır?</b>",
  ["Fen öğretmeni, suyun kaynama noktasını anlatırken sınıfta küçük bir deney yaparak termometredeki değişimi gösterdi.", "Edebiyat öğretmeni, bir şiirin duygusunu anlatmak için sütun grafiği kullandı.", "Matematik öğretmeni, kesirleri anlatmak için yalnızca bir masal okudu.", "Coğrafya öğretmeni, dağların yerini anlatırken harita yerine yemek tarifi gösterdi."], "Uyumlu.",
  {"B": "Uyumsuz.", "C": "Eksik.", "D": "Saçma."}, "K17 amaca uygun yöntem"))
S.append(t("K", ["gerekçe"], "<b>Bir konuşmacının birden fazla tekniği bir arada kullanmasının en önemli yararı hangisidir?</b>",
  ["Farklı öğrenme biçimlerine sahip dinleyicilerin hepsine ulaşabilmesi", "Konuşmanın daha uzun sürmesi", "Hazırlık yapmasına gerek kalmaması", "Dinleyicilerin soru sormasını engellemesi"], "Çeşitlilik.",
  {"B": "Amaç değil.", "C": "Ters.", "D": "Ters."}, "K18 çoklu teknik"))
S.append(t("Z", ["değerlendirme"], "\"Tuba, 'Yeni okul kütüphanemiz' konulu konuşmasında kütüphanenin planını gösteren bir afiş hazırlamış; ancak afiş çok küçük olduğu için arka sıradakiler göremeyip sıkılmıştır.\"\n\n<b>Tuba'nın bir sonraki konuşmasında yapması gereken en uygun düzenleme hangisidir?</b>",
  ["Görseli herkesin görebileceği boyutta hazırlamak ya da akıllı tahtaya yansıtmak", "Görsel kullanmaktan vazgeçmek", "Arka sıradakileri dikkate almamak", "Konuşmayı yalnızca ön sıradakilere yapmak"], "Tekniği iyileştirme.",
  {"B": "Kaçınma.", "C": "Ters.", "D": "Ters."}, "K19 tekniği iyileştirme"))
S.append(t("O", ["tartışma"], "\"Sınıf, 'Okul formaları kaldırılmalı mı?' konusunda farklı görüşleri ortaya koymak istemektedir.\"\n\n<b>Bu amaç için en uygun konuşma yöntemi hangisidir?</b>",
  ["Münazara ya da panel düzenleyerek farklı görüşleri karşılıklı tartışmak", "Tek kişinin masal anlatması", "Bir deneyin gösterilmesi", "Bir şiirin okunması"], "Görüş tartışma.",
  {"B": "Uygun değil.", "C": "Uygun değil.", "D": "Uygun değil."}, "K20 tartışma yöntemi"))
O = []
O.append(M("K", "resim", R + D["V03"].strip(),
  [("a", "Kerem'in kullandığı tekniği adlandırınız.", "Gösterip anlatma", 6),
   ("b", "Bu teknikle anlatılabilecek iki farklı konu yazınız.", "Origami, kek yapımı vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Dört kartın temsil ettiği teknikleri yazınız.", "Yer betimleme, sayısal açıklama, gösterme, öyküleme", 6),
   ("b", "\"Su döngüsü\" konusu için hangi kartı seçeceğinizi gerekçesiyle yazınız.", "Örn. 3 (deney/gösterme) ya da görsel", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Sahnedeki tekniği adlandırıp hangi konu için seçilmiş olabileceğini yazınız.", "Canlandırma; meslekler", 6),
   ("b", "Bu tekniğin iki yararını yazınız.", "İlgi çeker, akılda kalır", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: düz anlatım 8, görsel destekli 17, gösterip anlatma 20, canlandırma 22.",
  [("a", "En etkili ve en az etkili teknikler arasındaki farkı yazınız.", "Canlandırma 22, düz anlatım 8; fark 14", 5),
   ("b", "Grafiğe göre sınıf sunumları için bir öneri yazınız.", "Düz anlatım yerine görsel/uygulamalı teknikler", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Sınıfınızda \"Geri dönüşüm\" konulu 5 dakikalık bir konuşma yapacaksınız; dinleyiciler 5. sınıf öğrencileridir. Konuşmanız için bir yöntem-teknik planı yazınız. Planınızda konuşmanın giriş, gelişme ve sonuç bölümlerinde kullanacağınız en az üç farklı tekniği (soru-cevap, görsel destek, gösterip anlatma, hikâyeleştirme, canlandırma vb.) belirtiniz; her tekniği neden seçtiğinizi dinleyici ve amaç açısından gerekçelendiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç teknik (15); bölümlere uygun yerleştirme (12); dinleyiciye göre gerekçe (12); amaca göre gerekçe (8); yazım (6).", "Plan yok.",
  puan=53, beklenen="Bölümlere göre üç teknik seçen ve dinleyici/amaca göre gerekçelendiren plan.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K2", "Konuşma Teknikleri", S, O, kok)
