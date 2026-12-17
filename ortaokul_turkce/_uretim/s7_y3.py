"""7 · T.Y.7.3 · Yazıda içerik ve yapı seçimleri · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.3"; MET = "Yazısında içerik ve yapıya yönelik seçimlerini yönetebilme"
H = "1. Tema · 1-6. hafta · içerik ve yapı"
ETIKETLI = {}
TARIF = {
 "V01": "Paragraf hamburgeri.", "V02": "Mektup, şiir, haber, tarif sayfa maketleri.", "V03": "Karışık dört kış paragrafı kartı.",
 "V04": "Karlı yolda okula yürüyen çocuklar; üç başlık kartı.", "V05": "Ağaç paragrafında çizilen pizza satırı.",
 "V06": "Kardeşe kart ve müdüre dilekçe.", "V07": "Üç yazının giriş-gelişme-sonuç çubukları.",
 "G01": "Sütun grafik: paragraflardaki cümle sayısı.", "G02": "Sütun grafik: yazılardaki yapı hataları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.3/"
bar(GK + "T7_Y3_G01.png", ["Giriş", "1. gelişme", "2. gelişme", "Sonuç"], [3, 6, 5, 2], "Elif'in yazısında paragraf başına cümle", 8, "Cümle")
bar(GK + "T7_Y3_G02.png", ["Sonuç yok", "Konu dışı cümle", "Başlık uygun değil", "Sıra karışık"], [9, 12, 4, 5], "Sınıf yazılarında yapı ve içerik hataları", 14, "Yazı sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir paragraf hamburgeri vardır: üst ekmek (konu cümlesi), ortada üç katman (destekleyici cümleler), alt ekmek (sonuç cümlesi).",
"V02": "dört sayfa maketi vardır: 1 sağ üstte tarih, hitap, paragraflar ve imzadan oluşan sayfa; 2 kıtalardan oluşan sayfa; 3 büyük başlık, fotoğraf ve sütunlardan oluşan sayfa; 4 malzeme listesi ve numaralı adımlardan oluşan sayfa.",
"V03": "karışık sırada dört paragraf kartı vardır: (K) kardan adam eriyor, (L) çocuklar sabah uyanınca pencereden ilk kez yağan karı sevinçle izliyor, (M) kardan adam yapılıyor, (N) kar yağıyor.",
"V04": "bir yazının görseli olarak dağ köyünde karlı yolda okula yürüyen çocuklar vardır; altında üç başlık kartı bulunmaktadır.",
"V05": "beş satırlık bir paragraf şeridi vardır; satırların başında ağaç, fidan, orman, kurumuş yaprak ve pizza dilimi resimleri vardır; pizza satırı kırmızı çizgiyle çizilmiştir.",
"V06": "iki kare vardır: 1. karede küçük kardeşe yazılmış, büyük resimli (balon, kedi), az satırlı ve iri harfli bir kart; 2. karede müdüre yazılmış, resimsiz, düzenli uzun satırlı, tarih ve imza alanı olan bir dilekçe.",
"V07": "üç öğrencinin yazısını gösteren üç yatay çubuk vardır; her biri giriş, gelişme ve sonuç bölümlerine ayrılmıştır: 1. çubukta kısa giriş, uzun gelişme, kısa sonuç; 2. çubukta çok uzun giriş, kısa gelişme ve sonuç; 3. çubukta giriş ve gelişme var, sonuç yoktur.",
}.items()}
ILKE = "Yazar; konuya, amaca, okuyucuya ve türe uygun içerik seçer; yazısını giriş-gelişme-sonuç dengesi, tutarlı paragraf düzeni ve uygun başlıkla yapılandırır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="içerik-yapı", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="içerik-yapı-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="içerik-yapı", mantik=mantik, **k)
S = []
S.append(q("K", ["paragraf"], "V01", "\"Spor yapmak sağlığımızı korur. Kaslarımızı güçlendirir. Kalbimizi çalıştırır. Uykumuzu düzenler. Bu yüzden her gün biraz spor yapmalıyız.\"\n\n", "<b>Bu paragrafta hamburgerin üst ekmeğine karşılık gelen cümle hangisidir?</b>",
  ["Spor yapmak sağlığımızı korur.", "Kaslarımızı güçlendirir.", "Uykumuzu düzenler.", "Bu yüzden her gün biraz spor yapmalıyız."], "Konu cümlesi.",
  {"B": "Destekleyici.", "C": "Destekleyici.", "D": "Sonuç."}, "K1 konu cümlesi"))
S.append(q("K", ["tür-yapı"], "V02", "", "<b>Maketler 1'den 4'e sırasıyla hangi türlere aittir?</b>",
  ["Mektup – şiir – haber – tarif", "Haber – mektup – tarif – şiir", "Şiir – tarif – mektup – haber", "Tarif – haber – şiir – mektup"], "Yapı ipuçları.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K2 tür yapısı"))
S.append(q("O", ["sıra"], "V03", "", "<b>Kartlar olay sırasına göre dizildiğinde doğru sıralama hangisidir?</b>",
  ["N – L – M – K", "L – N – K – M", "M – N – L – K", "K – M – L – N"], "Kar yağar → izlenir → kardan adam → erir.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Ters sıra."}, "K3 olay sırası"))
S.append(q("O", ["başlık"], "V04", "Yazının konusu: karlı yollarda yürüyerek okula ulaşmaya çalışan köy çocuklarının eğitime olan sevgisi.\n\n", "<b>Yazıya konulabilecek en uygun başlık hangisidir?</b>",
  ["Karlı Yollarda Okul Sevgisi", "Kış Tatili Planları", "Futbol Maçı", "Köyde Bir Gün Tarım"], "Kar + okul + sevgi.",
  {"B": "Konu dışı.", "C": "Konu dışı.", "D": "Konu dışı."}, "K4 başlık"))
S.append(q("O", ["tutarlılık"], "V05", "", "<b>Pizza satırının paragraftan çıkarılmasının nedeni hangisidir?</b>",
  ["Paragrafın konusuyla (ağaç/orman) ilgisiz olup anlam bütünlüğünü bozması", "Çok kısa olması", "Paragrafın son cümlesi olması", "Yazım yanlışı içermesi"], "Konu dışı cümle.",
  {"B": "Dayanaksız.", "C": "Dayanaksız.", "D": "Dayanaksız."}, "K5 gereksiz bilgi"))
S.append(q("Z", ["okuyucu", "uzun şıklı"], "V06", "", "<b>İki yazı arasındaki farkların temel nedeni hangisidir?</b>",
  ["Yazılar farklı okuyuculara ve amaçlara yönelik olduğu için içerik, dil ve biçim buna göre seçilmiştir.", "İkinci yazıyı yazan kişi resim çizmeyi bilmediği için yalnızca uzun satırlar kullanmıştır.", "Birinci yazı aceleyle yazıldığı için kısa tutulmuş, ikinci yazı ise zaman olduğu için uzatılmıştır.", "İki yazı da aynı okuyucuya yazılmıştır ve aralarındaki farkların hiçbir nedeni yoktur."], "Okuyucu-amaç uyumu.",
  {"B": "Dayanaksız.", "C": "Dayanaksız.", "D": "Ters yorum."}, "K6 okuyucu uyumu"))
S.append(q("O", ["öncüllü"], "V07", "I. 1. yazının bölümleri dengelidir.\nII. 2. yazıda girişe gereğinden fazla yer verilmiştir.\nIII. 3. yazı bir yargıyla tamamlanmıştır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "3. yazıda sonuç yok.",
  {"B": "Ters yorum.", "C": "III yanlış.", "D": "III yanlış."}, "K7 bölüm dengesi", sabit_sira=True))
S.append(q("Z", ["düzeltme"], "V07", "", "<b>3. yazıyı yazan öğrenciye verilecek en uygun öneri hangisidir?</b>",
  ["Gelişmede anlattıklarını toparlayan bir sonuç paragrafı eklemesi", "Girişi daha da uzatması", "Gelişme bölümünü silmesi", "Başlığı kaldırması"], "Sonuç eksik.",
  {"B": "İlgisiz.", "C": "Ters yorum.", "D": "İlgisiz."}, "K8 sonuç ekleme"))
S.append(q("K", ["tür"], "V02", "Can, annesine sınıfta öğrendiği bir kek yapımını adım adım anlatan bir metin yazacaktır.\n\n", "<b>Can metnini hangi maketin yapısına göre düzenlemelidir?</b>",
  ["4 (malzeme listesi ve numaralı adımlar)", "1 (tarih, hitap, imza)", "2 (kıtalar)", "3 (başlık, fotoğraf, sütunlar)"], "Tarif yapısı.",
  {"B": "Mektup.", "C": "Şiir.", "D": "Haber."}, "K9 amaç-yapı"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte Elif'in yazısındaki paragrafların cümle sayıları verilmiştir: giriş 3, 1. gelişme 6, 2. gelişme 5, sonuç 2.\n\nI. Yazının en uzun bölümü gelişmedir.\nII. Giriş ve sonuç kısa tutulmuştur.\nIII. Yazı toplam 18 cümledir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Toplam 16.",
  {"B": "Hesap hatası.", "C": "III yanlış.", "D": "III yanlış."}, "K10 grafik-denge", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G02", "Grafikte bir sınıfın yazılarında görülen yapı ve içerik hataları verilmiştir: sonuç yok 9, konu dışı cümle 12, başlık uygun değil 4, sıra karışık 5.\n\n<b>Öğretmen en sık görülen hatayı gidermek için hangi etkinliği yaptırmalıdır?</b>",
  ["Paragraflardaki konuyla ilgisiz cümleleri bulup çıkarma", "Başlık bulma", "Olayları sıralama", "Sonuç paragrafı yazma"], "12 en çok.",
  {"B": "En az hata.", "C": "Üçüncü sıra.", "D": "İkinci sıra."}, "K11 grafik-etkinlik"))
S.append(t("K", ["tutarlılık"], "\"(I) Kediler çok temiz hayvanlardır. (II) Günün büyük bölümünü tüylerini yalayarak geçirirler. (III) Köpekler ise sahiplerine çok bağlıdır. (IV) Kediler tuvalet ihtiyaçlarını da belirli bir yerde giderir.\"\n\n<b>Bu paragrafta anlam bütünlüğünü bozan cümle hangisidir?</b>",
  ["III", "I", "II", "IV"], "Köpek: konu dışı.",
  {"B": "Konu cümlesi.", "C": "Destek.", "D": "Destek."}, "K12 akışı bozan"))
S.append(t("O", ["giriş"], "\"Okulumuzun kütüphanesini tanıtan bir yazıya başlayacaksınız.\"\n\n<b>Aşağıdakilerden hangisi bu yazı için en etkili giriş cümlesidir?</b>",
  ["Okulumuzun en sessiz ama en kalabalık yeri neresidir, biliyor musunuz?", "Kütüphanede 3420 kitap vardır ve 12 raf bulunur.", "Sonuç olarak kütüphane çok önemlidir.", "Kitaplar raflara alfabetik dizilir."], "Merak uyandıran giriş.",
  {"B": "Ayrıntı: gelişme.", "C": "Sonuç ifadesi.", "D": "Ayrıntı."}, "K13 giriş seçimi"))
S.append(t("Z", ["öncüllü"], "\"Elif, 'Doğa yürüyüşünün yararları' konulu yazısını planlıyor. Aklındaki bilgiler: (I) Yürüyüş kalbi güçlendirir. (II) Doğada stres azalır. (III) En sevdiği dizi bu akşam başlıyor. (IV) Temiz hava zihni açar.\"\n\n<b>Elif hangi bilgiyi yazısına almamalıdır?</b>",
  ["III", "I", "II", "IV"], "Konu dışı.",
  {"B": "Konuya uygun.", "C": "Konuya uygun.", "D": "Konuya uygun."}, "K14 içerik eleme"))
S.append(t("O", ["sonuç"], "\"Yazının gelişme bölümünde Can, sabah kahvaltısının dikkat, enerji ve sağlık açısından yararlarını anlatmıştır.\"\n\n<b>Bu yazı için en uygun sonuç cümlesi hangisidir?</b>",
  ["Güne güçlü başlamak istiyorsak kahvaltıyı asla atlamamalıyız.", "Kahvaltıda peynir ve zeytin yenir.", "Peki kahvaltı nedir?", "Bazı insanlar öğle yemeğini daha çok sever."], "Toparlayıcı yargı.",
  {"B": "Ayrıntı.", "C": "Giriş sorusu.", "D": "Konu dışı."}, "K15 sonuç seçimi"))
S.append(t("K", ["başlık"], "<b>İyi bir başlıkla ilgili hangisi doğrudur?</b>",
  ["Yazının konusunu yansıtmalı ve okuru merak ettirmelidir.", "Yazıdan uzun olmalıdır.", "Yazının konusuyla ilgisiz olmalıdır.", "Her zaman bir soru olmalıdır."], "Kısa, konuya uygun, ilgi çekici.",
  {"B": "Ters.", "C": "Ters.", "D": "Aşırı genelleme."}, "K16 başlık ölçütü"))
S.append(t("Z", ["uzun şıklı"], "\"Ali'nin yazısı: 'Geçen yaz dedemin köyüne gittim. Köyde çok güzel bir ırmak vardı. Bu yaz da gitmek istiyorum. Bir gün dedemle balığa çıktık ve kocaman bir balık tuttuk. Köyün havası temizdi.'\"\n\n<b>Ali'nin yazısıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Cümleler zaman ve olay sırasına göre düzenlenmemiştir; \"Bu yaz da gitmek istiyorum.\" cümlesi sona alınmalıdır.", "Yazı kusursuzdur ve hiçbir cümlenin yeri değiştirilmemelidir.", "Yazıdaki bütün cümleler konu dışıdır ve tamamen silinmelidir.", "Yazının başlığı olmadığı için cümlelerin sırası önemli değildir."], "Gelecek dileği araya girmiş.",
  {"B": "Ters yorum.", "C": "Aşırı yorum.", "D": "Dayanaksız."}, "K17 sıra düzeltme"))
S.append(t("O", ["okuyucu"], "\"Zeynep, 'Güneş sistemi' konulu bir yazıyı birinci sınıftaki öğrencilere okuyacaktır.\"\n\n<b>Zeynep'in içerik ve dil seçimiyle ilgili en uygun karar hangisidir?</b>",
  ["Kısa cümleler, basit sözcükler ve benzetmelerle anlatmak", "Bilimsel terimlerle dolu uzun paragraflar yazmak", "Yalnızca sayısal verilere yer vermek", "Yabancı kaynaklardan alıntılar yapmak"], "Okuyucu yaşı.",
  {"B": "Okuyucuya uygun değil.", "C": "Uygun değil.", "D": "Uygun değil."}, "K18 okuyucu-dil"))
S.append(q("K", ["paragraf"], "V01", "", "<b>Hamburgerin ortasındaki üç katmanın temsil ettiği destekleyici cümlelerin görevi hangisidir?</b>",
  ["Konu cümlesindeki düşünceyi açıklamak ve örneklerle güçlendirmek", "Yazının başlığını belirlemek", "Yazıyı bitirmek", "Okura soru sormak"], "Gelişme işlevi.",
  {"B": "İlgisiz.", "C": "Sonuç cümlesinin görevi.", "D": "Giriş tekniği."}, "K19 destek cümlesi"))
S.append(t("Z", ["öncüllü"], "\"Can, 'Okulumuzda geri dönüşüm' yazısı için şu bölümleri planladı: (I) Giriş: Çöplerin dünyamıza etkisi (II) Gelişme 1: Okulumuzdaki geri dönüşüm kutuları (III) Gelişme 2: En sevdiğim çizgi film (IV) Sonuç: Hep birlikte daha temiz bir okul\"\n\n<b>Can'ın planıyla ilgili hangisi doğrudur?</b>",
  ["III. bölüm konu dışıdır; yerine geri dönüşümle ilgili bir gelişme bölümü konulmalıdır.", "Planın tamamı konuya uygundur.", "Giriş bölümü gereksizdir.", "Sonuç bölümü konu dışıdır."], "Çizgi film konu dışı.",
  {"B": "Ters yorum.", "C": "Ters yorum.", "D": "Ters yorum."}, "K20 plan denetimi"))
O = []
O.append(M("K", "resim", R + D["V03"].strip(),
  [("a", "Kartları olay sırasına koyunuz.", "N – L – M – K", 6),
   ("b", "Öyküye uygun bir başlık ve bir sonuç cümlesi yazınız.", "Uygun başlık ve toparlayıcı sonuç", 6)],
  "a ve b doğru: 12 puan.", "a 6; b başlık 3, sonuç 3.", "Sıralama yapılmamış.", **W("V03")))
O.append(M("O", "metin", "\"(I) Kediler çok temiz hayvanlardır. (II) Günün büyük bölümünü tüylerini yalayarak geçirirler. (III) Köpekler ise sahiplerine çok bağlıdır. (IV) Kediler tuvalet ihtiyaçlarını da belirli bir yerde giderir.\"",
  [("a", "Anlam bütünlüğünü bozan cümleyi ve nedenini yazınız.", "III; konu kedilerin temizliği, köpek konu dışı", 6),
   ("b", "Paragrafa uygun bir sonuç cümlesi ekleyiniz.", "Kediler temizlikleriyle ... vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Cümle belirlenmemiş."))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "İki yazı arasındaki üç farkı yazınız.", "Resim var/yok, satır sayısı/uzunluk, biçim (tarih-imza)", 6),
   ("b", "Bu farkların nedenini açıklayınız.", "Okuyucu ve amaç farklı", 6)],
  "a ve b doğru: 12 puan.", "a her fark 2; b 6.", "Fark belirlenmemiş.", **W("V06")))
O.append(M("Z", "grafik", "Grafikte bir sınıfın yazılarında görülen yapı ve içerik hataları verilmiştir: sonuç yok 9, konu dışı cümle 12, başlık uygun değil 4, sıra karışık 5.",
  [("a", "En sık ve en az görülen hatayı yazınız.", "Konu dışı cümle 12; başlık 4", 5),
   ("b", "En sık görülen hatayı önlemek için yazara bir öneri yazınız.", "Her cümleyi konu cümlesiyle karşılaştırmak vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G02")))
O.append(M("Z", "metin", "Okulunuzun yeni gelen öğrencilerine okulunuzu tanıtan bir yazı yazınız. Yazınızda uygun bir başlık, merak uyandıran bir giriş, en az iki gelişme paragrafı ve toparlayıcı bir sonuç bulunsun. Her paragrafın bir konu cümlesi olsun ve konu dışı bilgiye yer vermeyiniz. Yazının altına okuyucunuzu göz önünde bulundurarak hangi içerik ve dil seçimlerini yaptığınızı iki cümleyle açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 4; giriş 7; iki gelişme paragrafı (konu cümlesi ve destek) 16; sonuç 6; konu bütünlüğü 6; okuyucu açıklaması 6; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Başlıklı, girişi, iki gelişmesi ve sonucu olan, konu bütünlüğü korunmuş tanıtım yazısı ve seçim açıklaması.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y3", "İçerik ve Yapı", S, O, kok)
