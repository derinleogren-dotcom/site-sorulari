"""6 · T.O.6.19 · Bilgilendirici metinde düşünceyi geliştirme yollarını belirlemeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.19"; MET = "Bilgilendirici metinde düşünceyi geliştirme yollarını belirlemeye yönelik çözümleme yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · düşünceyi geliştirme yolları"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.19/"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Altı kart: üst sıra soldan sağa açık sözlük, madde imli liste, terazi; alt sıra soldan sağa sütun grafik, konuşan kişi ve tırnak işareti, iki daire arasında ≈ işareti.",
 "V02": "Bilgi metni sayfası: başlık, sağ üstte fiyort fotoğrafı; paragraflarda sarı, yeşil ve mavi renkle işaretlenmiş üç bölüm; mavi bölümün başında tırnak işareti; kenarda aynı renklerde daireler.",
 "V03": "Sütun grafik: Kuzey Norveç'te bir kasabada aylara göre ortalama günlük gün ışığı süresi (saat): Aralık 0, Mart 12, Haziran 24, Eylül 12.",
 "V04": "İki numaralı panel: 1. panelde güneşli sıcak bir yerde düz damlı, küçük pencereli toprak ev ve palmiye; 2. panelde kar yağarken dik ve karlı çatılı, büyük pencereli ahşap ev.",
 "V05": "Solda kuşbakışı bir kıyı haritası: denizin karaya parmak gibi uzanan uzun ve dar girintileri; ortada ≈ işareti; sağda parmakları aşağı bakan bir el.",
 "V06": "Bir kâşif günlüğü sayfası: büyük tırnak işaretleri arasında dört satır alıntı ve altında imza; yanda beyaz önlüklü bir bilim insanı portresi, pusula ve eski harita rulosu.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
G1 = "Bir bilgilendirici metinde kullanılan grafikte, Kuzey Norveç'teki bir kasabada aylara göre ortalama günlük gün ışığı süresi (saat) verilmiştir."
KR = "Kartlar üst sırada soldan sağa sözlük, madde imli liste, terazi; alt sırada soldan sağa sütun grafik, konuşan kişi ve tırnak işareti, ≈ işaretidir. Her kart bir düşünceyi geliştirme yolunu simgelemektedir.\n\n"
S = []
S.append(Q("K", ["görselli", "kartlar", "eşleştirme"], "resim", R + KR + "<b>Terazi, sütun grafik ve ≈ kartlarının simgelediği düşünceyi geliştirme yolları sırasıyla hangisidir?</b>",
  ["Karşılaştırma - sayısal verilerden yararlanma - benzetme", "Tanımlama - örnekleme - karşılaştırma", "Benzetme - tanık gösterme - tanımlama", "Örnekleme - benzetme - sayısal verilerden yararlanma"], "A", "Simgeler, yolun işlevini gösterir.", "Terazi kıyaslamayı, grafik sayısal veriyi, ≈ benzerliği gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sözlük ve liste kartlarıdır.", "C": "Karıştırılan kavram: sıra karışmıştır.", "D": "Karıştırılan kavram: sıra karışmıştır."}, beceri="simge-yol eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "kartlar", "uygulama"], "resim", R + KR + "\"Fiyort, buzulların aşındırmasıyla oluşmuş, denizin karaya doğru uzanan dar ve derin koyudur.\"\n\n<b>Bu cümlede kullanılan düşünceyi geliştirme yolu hangi kartla gösterilmiştir?</b>",
  ["Sözlük kartı", "Terazi kartı", "Sütun grafik kartı", "Tırnak işareti kartı"], "A", "Tanımlama, bir kavramın ne olduğunu açıklar.", "Cümle \"fiyort\" kavramını tanımlamaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: karşılaştırma yoktur.", "C": "Karıştırılan kavram: sayısal veri yoktur.", "D": "Karıştırılan kavram: alıntı yoktur."}, beceri="tanımlamayı belirleme", mantik="K7 uygulama", **V("V01")))
S.append(Q("K", ["görselli", "sayfa", "renk"], "resim", R + "Sayfada sarı bölüm bir kavramın tanımını, yeşil bölüm sayı ve tarihleri, mavi bölüm tırnak içinde bir alıntıyı göstermektedir.\n\n<b>Mavi bölümde kullanılan düşünceyi geliştirme yolu hangisidir?</b>",
  ["Tanık gösterme", "Tanımlama", "Sayısal verilerden yararlanma", "Benzetme"], "A", "Tanık göstermede uzman bir kişinin sözü aktarılır.", "Mavi bölüm tırnak içinde alıntıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sarı bölümdür.", "C": "Karıştırılan kavram: yeşil bölümdür.", "D": "Karıştırılan kavram: benzetme yoktur."}, beceri="yolu belirleme", mantik="K2 belirleme", **V("V02")))
S.append(Q("Z", ["görselli", "sayfa", "amaç"], "resim", R + "Sayfada sarı bölüm bir kavramın tanımını, yeşil bölüm sayı ve tarihleri, mavi bölüm tırnak içinde bir alıntıyı göstermektedir.\n\n<b>Yazarın bu metinde üç farklı düşünceyi geliştirme yolu kullanmasının amacı en çok hangisidir?</b>",
  ["Bilgiyi açık, somut ve güvenilir biçimde sunarak okurun konuyu kavramasını sağlamak", "Metni yalnızca daha uzun göstermek", "Okuru güldürmek", "Konuyu belirsiz bırakmak"], "A", "Düşünceyi geliştirme yolları anlatımı güçlendirir.", "Tanım açıklık, sayılar somutluk, alıntı güvenilirlik sağlar.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç uzunluk değildir.", "C": "Karıştırılan kavram: bilgilendirici metnin amacı değildir.", "D": "Ters ilişki: konu açıklanmaktadır."}, beceri="yolların işlevi", mantik="K6 neden", **V("V02")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre gün ışığının hiç olmadığı ay hangisidir?</b>",
  ["Aralık", "Mart", "Haziran", "Eylül"], "A", "Sıfır değerli sütun okunur.", "Aralık 0 saattir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 12 saattir.", "C": "Ters ilişki: 24 saattir.", "D": "Grafik okuma hatası: 12 saattir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V03")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Haziran'daki günlük gün ışığı süresi, Mart'takinin kaç katıdır?</b>",
  ["2", "12", "3", "24"], "A", "Değerler oranlanır.", "24 ÷ 12 = 2", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: farktır.", "C": "Karıştırılan kavram: işlem hatasıdır.", "D": "Karıştırılan kavram: Haziran değeridir."}, beceri="grafik hesap", mantik="K15 hesap", **V("V03")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Mart ve Eylül'de gün ışığı süresi eşittir.\nII. Haziran'da kasabada güneş hiç batmaz.\nIII. Grafik, metinde tanık gösterme yolunun kullanıldığını gösterir.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle ve kavram bilgisiyle sınanır.", "12 = 12 (I doğru). 24 saat gün ışığı vardır (II doğru). Grafik sayısal veridir, tanık gösterme değildir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V03")))
S.append(Q("O", ["görselli", "karşılaştırma", "ilişki"], "resim", R + "Paneller bir bilgilendirici metindeki iki konut türünü göstermektedir.\n\n<b>Metinde bu iki evin birlikte anlatılmasıyla hangi düşünceyi geliştirme yolu kullanılmıştır ve hangi sonuca ulaşılır?</b>",
  ["Karşılaştırma; evlerin yapısı bölgenin iklimine göre değişir.", "Tanımlama; ev, insanların barındığı yapıdır.", "Benzetme; evler birbirinin aynısıdır.", "Tanık gösterme; bir mimarın sözü aktarılmıştır."], "A", "Karşılaştırmada iki varlığın benzer ve farklı yönleri ortaya konur.", "Sıcak yerde düz damlı küçük pencereli ev, soğuk yerde dik çatılı büyük pencereli ev vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tanım yoktur.", "C": "Ters ilişki: evler farklıdır.", "D": "Karıştırılan kavram: alıntı yoktur."}, beceri="karşılaştırma", mantik="K4c görsel ipucu", **V("V04")))
S.append(Q("K", ["görselli", "karşılaştırma", "gerekçe"], "resim", R + "Paneller bir bilgilendirici metindeki iki konut türünü göstermektedir.\n\n<b>2. paneldeki evin çatısının dik olmasının en olası nedeni hangisidir?</b>",
  ["Çatıya yağan karın birikmeden kayması", "Evin daha uzun görünmesi", "Güneşin daha çok içeri girmesi", "Evin toprak yapılması"], "A", "Karşılaştırmadan neden-sonuç ilişkisine ulaşılır.", "2. panelde kar yağmaktadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: estetik değildir.", "C": "Karıştırılan kavram: pencerelerle ilgilidir.", "D": "Ters ilişki: ev ahşaptır."}, beceri="neden çıkarımı", mantik="K4 çıkarım", **V("V04")))
S.append(Q("O", ["görselli", "benzetme", "cümle"], "resim", R + "<b>Görseldeki ilişkiyi en iyi anlatan benzetme cümlesi hangisidir?</b>",
  ["\"Fiyortlar, denizin karaya uzanan parmakları gibidir.\"", "\"Fiyortlar, Norveç'in batı kıyısındadır.\"", "\"Fiyortların sayısı binden fazladır.\"", "\"Bir kâşif, 'Fiyortlar büyüleyicidir.' der.\""], "A", "Benzetmede bir varlık, ortak özelliği olan başka bir varlığa benzetilir.", "Dar ve uzun girintiler parmaklara benzer.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi cümlesidir.", "C": "Karıştırılan kavram: sayısal veridir.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="benzetme cümlesi", mantik="K13 içerik üretme", **V("V05")))
S.append(Q("Z", ["görselli", "benzetme", "işlev"], "resim", R + "<b>Bilgilendirici bir metinde fiyortların el parmaklarına benzetilmesinin okura katkısı nedir?</b>",
  ["Okurun görmediği bir yer şeklini, iyi bildiği bir şeyle zihninde canlandırmasını sağlar.", "Fiyortların sayısını öğretir.", "Fiyortların oluşum tarihini verir.", "Bir uzmanın görüşünü aktarır."], "A", "Benzetme, soyut ya da bilinmeyen bir şeyi bilinene yaklaştırır.", "Parmak benzetmesi, kıyının biçimini somutlaştırır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sayısal veridir.", "C": "Karıştırılan kavram: tarih bilgisidir.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="benzetmenin işlevi", mantik="K11 kavram", **V("V05")))
S.append(Q("O", ["görselli", "tanık", "olumsuz"], "resim", R + "Görselde bir kâşifin günlüğünden alıntı yapılan bir sayfa gösterilmektedir.\n\n<b>Bu alıntının bilgilendirici bir metinde tanık gösterme amacıyla kullanılması için hangisi <u>gerekli değildir</u>?</b>",
  ["Alıntının uyaklı olması", "Alıntının kime ait olduğunun belirtilmesi", "Alıntının değiştirilmeden aktarılması", "Alıntının konuyla ilgili olması"], "A", "Tanık göstermede kaynak belirtilir, söz değiştirilmez ve konuyla ilgili olur.", "Uyak, tanık göstermenin koşulu değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gereklidir.", "C": "Ters ilişki: gereklidir.", "D": "Ters ilişki: gereklidir."}, beceri="tanık gösterme koşulları", mantik="K3 olumsuz", **V("V06")))
S.append(Q("K", ["görselli", "tanık", "ipucu"], "resim", R + "<b>Görselde alıntının bir tanığa ait olduğunu en açık biçimde gösteren ögeler hangileridir?</b>",
  ["Tırnak işaretleri, imza ve kâşifin portresi", "Pusula ve harita rulosu", "Sayfanın rengi", "Satırların uzunluğu"], "A", "Tanık göstermede alıntı ve kaynak birlikte verilir.", "Tırnak alıntıyı, imza ve portre kaynağı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: bağlamı gösterir, tanığı değil.", "C": "Doğru ama ilgisiz: ipucu değildir.", "D": "Doğru ama ilgisiz: ipucu değildir."}, beceri="tanık ipuçları", mantik="K4b ipucu", **V("V06")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "\"(I) Sahra, dünyanın en büyük sıcak çölüdür. (II) Yüzölçümü yaklaşık 9 milyon kilometrekaredir. (III) Gündüzleri sıcaklık 50 dereceye çıkarken geceleri sıfırın altına inebilir. (IV) Çöl, gündüzleri bir fırın, geceleri ise bir buzdolabı gibidir.\"\n\n<b>Bu paragrafta kullanılan düşünceyi geliştirme yolları en doğru biçimde hangisinde verilmiştir?</b>",
  ["I: tanımlama · II ve III: sayısal verilerden yararlanma · IV: benzetme", "I: benzetme · II ve III: tanık gösterme · IV: tanımlama", "I: tanımlama · II ve III: karşılaştırma · IV: örnekleme", "I: örnekleme · II ve III: sayısal verilerden yararlanma · IV: tanık gösterme"], "A", "Her cümlenin işlevi ayrı ayrı belirlenir.", "I Sahra'yı tanımlar; II ve III sayılar verir; IV \"gibi\" ile benzetme yapar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: alıntı yoktur.", "C": "Karıştırılan kavram: sayılar karşılaştırma değil, veridir.", "D": "Karıştırılan kavram: alıntı yoktur."}, beceri="paragrafta yolları belirleme", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci aşağıdaki cümlelerde kullanılan düşünceyi geliştirme yollarını şöyle belirledi:\n\nEge: \"'Penguenler, örneğin imparator pengueni, buz üzerinde yaşar.' cümlesinde örnekleme vardır.\"\nNil: \"'Kutuplar, ekvatora göre çok daha soğuktur.' cümlesinde karşılaştırma vardır.\"\nBerk: \"'Buzullar dünyadaki tatlı suyun yaklaşık yüzde yetmişini barındırır.' cümlesinde benzetme vardır.\"\nAda: \"'Bir kutup kâşifi, \\\"Buz, sabrı öğretir.\\\" der.' cümlesinde tanık gösterme vardır.\"\n\n<b>Hangi öğrencinin belirlemesi <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Oran ve sayılar sayısal veri yoludur.", "Berk'in cümlesinde sayısal veri vardır, benzetme yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış belirleme", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Deniz şöyle diyor: \"'Gibi' sözcüğünün geçtiği her cümlede benzetme vardır.\"\n\n<b>Deniz'in düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Benzetme, iki varlık arasında ortak bir özellik kurulduğunda vardır; 'gibi' her zaman benzetme bildirmez.\"", "\"Benzetme yalnızca şiirde kullanılır.\"", "\"'Gibi' sözcüğü yalnızca karşılaştırma bildirir.\"", "\"Benzetme için mutlaka sayı kullanılmalıdır.\""], "A", "Benzetme anlam ilişkisiyle belirlenir; \"gibi\" örnek ya da tahmin de bildirebilir.", "\"Elma, armut gibi meyveler\" cümlesinde \"gibi\" örnek bildirir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: her türde kullanılır.", "C": "Aşırı genelleme: farklı anlamlar taşır.", "D": "Karıştırılan kavram: sayısal veriyle karışmıştır."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Örnekleme, genel bir düşünceyi somut örneklerle açıklar.\nII. Sayısal veriler, bilgilendirici metinde anlatılanları kanıtlamaya yardımcı olur.\nIII. Tanık göstermede alıntının sahibini belirtmeye gerek yoktur.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Tanık göstermede söz sahibi belirtilir.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="yollar bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "boşluk", "örnekleme"], "metin", "\"Kutup bölgelerinde soğuğa dayanıklı pek çok hayvan yaşar; ---- kutup ayısı, fok ve penguen bunlardan bazılarıdır.\"\n\n<b>Boşluğa hangisi getirilirse cümlede örnekleme yolu açıkça belirtilmiş olur?</b>",
  ["örneğin", "ancak", "bu yüzden", "kısacası"], "A", "\"Örneğin\" ifadesi örneklemeyi gösterir.", "Ardından gelen hayvanlar genel yargının örnekleridir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: karşıtlık bildirir.", "C": "Karıştırılan kavram: sonuç bildirir.", "D": "Karıştırılan kavram: özetleme bildirir."}, beceri="örnekleme ifadesi", mantik="K9 boşluk doldurma", baglam=False))
S.append(Q("O", ["metin", "ayırt etme", "karşılaştırma-benzetme"], "metin", "<b>Aşağıdaki cümlelerden hangisinde karşılaştırma yapılmıştır?</b>",
  ["\"Mısır'daki evlerin pencereleri, Norveç'teki evlerinkinden daha küçüktür.\"", "\"Kum tepeleri, denizin dalgaları gibidir.\"", "\"Vaha, çölde suyun bulunduğu yeşil alandır.\"", "\"Bir çöl gezgini, 'Su, çölde altından değerlidir.' der.\""], "A", "Karşılaştırmada iki varlık bir özellik bakımından üstünlük ya da eşitlik yönünden ele alınır.", "A'da iki ülkenin evleri pencere büyüklüğü bakımından kıyaslanır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: benzetmedir.", "C": "Karıştırılan kavram: tanımlamadır.", "D": "Karıştırılan kavram: tanık göstermedir."}, beceri="karşılaştırmayı ayırt etme", mantik="K10 ayırt etme", baglam=False))
S.append(Q("Z", ["metin", "sıralama", "plan"], "metin", "Bir öğrenci, \"Çöller\" konulu bilgilendirici bir paragraf yazacak; kullanacağı cümleler karışık verilmiştir:\n1. \"Örneğin Sahra ve Gobi, dünyanın en bilinen çölleridir.\"\n2. \"Çöl, yıllık yağış miktarı çok az olan kurak bölgedir.\"\n3. \"Sonuç olarak çöller, yaşamın en zor koşullarda bile sürebildiğini gösterir.\"\n4. \"Sahra'da gündüz sıcaklığı 50 dereceye ulaşabilir.\"\n\n<b>Paragrafın en uygun sıralaması hangisidir?</b>",
  ["2 - 1 - 4 - 3", "1 - 2 - 4 - 3", "2 - 4 - 3 - 1", "3 - 2 - 1 - 4"], "A", "Paragraf, tanımla başlar, örnek ve verilerle gelişir, sonuçla biter.", "Tanım (2), örnek (1), sayısal veri (4), sonuç (3).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tanım önce gelir.", "C": "Ters ilişki: sonuç en sondadır.", "D": "Ters ilişki: sonuç başa alınmıştır."}, beceri="paragraf planı", mantik="K14 sıralama", baglam=False))
O = []
O.append(M("K", "resim", R + KR.strip(),
  [("a", "Kartların simgelediği altı düşünceyi geliştirme yolunu sırasıyla yazınız.", "Tanımlama, örnekleme, karşılaştırma, sayısal verilerden yararlanma, tanık gösterme, benzetme", 6),
   ("b", "\"Kutuplar\" konusunda terazi kartına uygun bir cümle yazınız.", "Örnek: Kuzey Kutbu, Güney Kutbu'na göre daha az soğuktur.", 6)],
  "a ve b doğru: 12 puan.", "a'da her yol 1; b 6 puan.", "Yollar belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + "Görselde iki konut vardır: 1. panelde güneşli sıcak bir yerde düz damlı, küçük pencereli toprak ev; 2. panelde kar yağan bir yerde dik ve karlı çatılı, büyük pencereli ahşap ev.",
  [("a", "İki evi karşılaştıran bir cümle yazınız.", "Örnek: Sıcak bölgedeki evin pencereleri, soğuk bölgedekinden daha küçüktür.", 6),
   ("b", "Bu karşılaştırmadan çıkan sonucu ve kullanılan düşünceyi geliştirme yolunu yazınız.", "Evlerin yapısı iklime göre değişir · Karşılaştırma", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de sonuç 3, yol 3 puan.", "Karşılaştırma yapılamamış.", **W("V04")))
O.append(M("O", "grafik", G1,
  [("a", "Gün ışığının en uzun ve en kısa olduğu ayları değerleriyle yazınız.", "En uzun: Haziran (24) · En kısa: Aralık (0)", 6),
   ("b", "Bu verileri kullanarak bilgilendirici bir metne eklenebilecek bir cümle yazınız ve kullandığınız yolu belirtiniz.", "Örnek: Bu kasabada Haziran'da gün ışığı 24 saat sürerken Aralık'ta güneş hiç doğmaz. (Sayısal verilerden yararlanma)", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de cümle 4, yol 2 puan.", "Grafik okunamamış.", **W("V03")))
O.append(M("Z", "resim", R + "Görselde denizin karaya parmak gibi uzanan girintilerinin bulunduğu kıyı haritası ile bir el arasında ≈ işareti vardır.",
  [("a", "Görseldeki ilişkiyi anlatan bir benzetme cümlesi yazınız.", "Örnek: Fiyortlar, denizin karaya uzanan parmakları gibidir.", 5),
   ("b", "Fiyortlarla ilgili, tanımlama yolunu kullanan bir cümle yazınız.", "Örnek: Fiyort, buzulların oyduğu, denizin karaya uzanan dar ve derin koyudur.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Benzetme kurulamamış.", **W("V05")))
O.append(M("Z", "metin", "Kutuplarda, çölde ya da yağmur ormanlarında yaşamı anlatan bilgilendirici bir metin yazınız. Metniniz en az 8 cümle ve giriş, gelişme, sonuç bölümlerinden oluşsun. Metninizde en az dört farklı düşünceyi geliştirme yolu kullanınız: tanımlama, örnekleme, karşılaştırma, sayısal verilerden yararlanma, benzetme, tanık gösterme. Metnin altına, kullandığınız her yolun hangi cümlede yer aldığını yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konuya uygun bilgilendirici içerik 8; giriş-gelişme-sonuç 6; dört farklı yol (her biri 6) 24; yolların doğru belirtilmesi 8; en az 8 cümle 3; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Seçilen bölgeyi anlatan, giriş-gelişme-sonuç düzeninde, en az dört düşünceyi geliştirme yolu içeren en az 8 cümlelik bilgilendirici metin ve yolların hangi cümlelerde kullanıldığını gösteren açıklama.", cevap_mm=130))
bitir(6, K, MET, H, "T6_O19", "Düşünceyi Geliştirme Yolları", S, O, kok)
