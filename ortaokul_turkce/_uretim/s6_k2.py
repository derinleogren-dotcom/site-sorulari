"""6 · T.K.6.2 · Konuşma yöntem ve tekniklerine yönelik seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.2"; MET = "Konuşma yöntem ve tekniklerine yönelik seçimlerini yönetebilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · konuşma yöntem ve teknikleri"
GK = "/mnt/project-files/gorseller/turkce/6/T.K.6.2/"
ETIKETLI = {"V01": None, "V05": None, "V06": None}
TARIF = {
 "V01": "Dört numaralı kare: 1 iki öğrenci masada karşılıklı, farklı renk balonlar ve terazi; 2 sahnede mikrofonla tek konuşmacı; 3 kız öğrenci dedesine mikrofon tutuyor; 4 taçlı ve pelerinli iki öğrenci canlandırma yapıyor.",
 "V02": "Zeynep işaret çubuğuyla perdedeki dünya haritasını gösteriyor, haritada konum işaretleri; masada bilgisayar.",
 "V03": "Münazara düzeni: solda mavi örtülü masada iki öğrenci, sağda kırmızı örtülü masada iki öğrenci; ortada kürsü ve kum saati.",
 "V04": "Dede ayakta eliyle işaret ederek anlatıyor, düşünce balonunda bayraklı bir kale, yanında inişli çıkışlı ses dalgası; iki çocuk oturup dinliyor.",
 "V05": "Dört numaralı kart: 1 mikrofon, 2 perde ve işaret çubuğu, 3 not kartları, 4 taç.",
 "V06": "İki numaralı panel: 1'de Elif elinde not kartı, arkada yazılı perde ile sunum yapıyor; 2'de okul bahçesinde arkadaşı soru soruyor (soru işareti), Elif'in balonunda ampul.",
 "G01": "Sütun grafik: 6-B sınıfında öğrencilerin en çok sevdiği konuşma yöntemi: sunum 9, canlandırma 8, münazara 6, söyleşi 5, hikâye anlatma 4.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_K2_G01.png", ["Sunum", "Canlandırma", "Münazara", "Söyleşi", "Hikâye anlatma"], [9, 8, 6, 5, 4], "En çok sevilen konuşma yöntemi", 10, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
TU = "Görselde dört farklı konuşma durumu numaralandırılmıştır: 1. karede iki öğrenci masada karşılıklı oturmuş, aralarında farklı renkte iki konuşma balonu ve bir terazi vardır. 2. karede bir öğrenci sahnede mikrofon önünde tek başına konuşmaktadır. 3. karede bir kız öğrenci dedesine mikrofon tutmaktadır. 4. karede biri taç takmış, biri pelerin giymiş iki öğrenci bir sahneyi canlandırmaktadır.\n\n"
SN = "Görselde Zeynep, \"Dünyaya yayılan Türkçe sözcükler\" konulu sunumunda perdeye yansıttığı dünya haritasındaki konum işaretlerini işaret çubuğuyla göstermektedir. Yanındaki masada bir bilgisayar vardır.\n\n"
MU = "Görselde bir münazara düzeni vardır: solda mavi örtülü masada iki öğrenci, sağda kırmızı örtülü masada iki öğrenci karşılıklı oturmaktadır. Ortada bir kürsü, kürsünün önünde bir kum saati vardır. Konu: \"Yabancı kökenli sözcükler yerine Türkçe karşılıkları kullanılmalıdır.\"\n\n"
HA = "Görselde dede, karşısında oturan iki çocuğa eski bir kalenin hikâyesini anlatmaktadır. Eliyle işaret ederek anlatırken düşünce balonunda bayraklı bir kale vardır; sesi, yanındaki inişli çıkışlı dalga çizgisinde gösterildiği gibi yükselip alçalmaktadır.\n\n"
AR = "Görselde dört araç kartı numaralandırılmıştır: 1 mikrofon, 2 perde ve işaret çubuğu, 3 not kartları, 4 taç.\n\n"
HH = "Görselde Elif iki farklı konuşma durumundadır. 1. panelde elinde not kartlarıyla, arkasındaki perdeye yansıttığı yazıyla sınıfa sunum yapmaktadır. 2. panelde teneffüste okul bahçesinde arkadaşı ona birden bir soru sormuş, Elif'in aklına hemen bir cevap gelmiştir (ampul).\n\n"
G1 = "Grafikte, 6-B sınıfındaki 32 öğrencinin en çok sevdiği konuşma yöntemi verilmiştir."
S = []
S.append(Q("K", ["görselli", "konuşma türleri", "adlandırma"], "resim", R + TU + "<b>Numaralı karelerde gösterilen konuşma yöntemleri sırasıyla hangisinde doğru verilmiştir?</b>",
  ["1 tartışma, 2 sunum, 3 söyleşi, 4 canlandırma", "1 sunum, 2 tartışma, 3 canlandırma, 4 söyleşi", "1 söyleşi, 2 sunum, 3 tartışma, 4 canlandırma", "1 tartışma, 2 canlandırma, 3 sunum, 4 söyleşi"], "A", "Her konuşma yönteminin ayırt edici ögesi vardır.", "Terazi tartışmayı, tek konuşmacı sunumu, mikrofon tutma söyleşiyi, kostüm canlandırmayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1, 2 ile 3, 4 karışmıştır.", "C": "Karıştırılan kavram: 1 ile 3 karışmıştır.", "D": "Karıştırılan kavram: 2, 3, 4 karışmıştır."}, beceri="yöntemi tanıma", mantik="Tip3k adlandırma", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "konuşma türleri", "uygulama"], "resim", R + TU + "Ayşe, mahallelerinin en yaşlı sakininden eski bayram geleneklerini öğrenip sınıfa aktaracaktır.\n\n<b>Ayşe'nin bilgi toplamak için kullanacağı yöntem hangi karedekine benzer?</b>",
  ["3", "1", "2", "4"], "A", "Yöntem, amaca göre seçilir.", "Birinden bilgi almak için söyleşi yapılır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: tartışmadır.", "C": "Karıştırılan kavram: sunumdur.", "D": "Karıştırılan kavram: canlandırmadır."}, beceri="amaca uygun yöntem", mantik="K7 uygulama", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "sunum", "işlev"], "resim", R + SN + "<b>Zeynep'in haritayı kullanması sunumuna en çok hangi katkıyı sağlar?</b>",
  ["Sözcüklerin hangi ülkelere yayıldığını dinleyicilerin gözünde somutlaştırır.", "Sunumun süresini uzatır.", "Zeynep'in sesini daha gür kılar.", "Dinleyicilerin soru sormasını engeller."], "A", "Görsel destek bilgiyi somutlaştırır.", "Haritadaki işaretler yerleri gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç süre değildir.", "C": "Karıştırılan kavram: ses kullanımıdır.", "D": "Ters ilişki: engellemez."}, beceri="görsel desteğin işlevi", mantik="K6 işlev", **V("V02")))
S.append(Q("K", ["görselli", "sunum", "olumsuz"], "resim", R + SN + "<b>Zeynep'in bu sunumda yapmaması gereken hangisidir?</b>",
  ["Sırtını dinleyicilere dönüp perdedeki yazıları baştan sona okumak", "Haritadaki işaretleri sırayla göstermek", "Dinleyicilerle göz teması kurmak", "Her ülke için kısa bir örnek sözcük vermek"], "A", "Sunumda görsel, konuşmayı destekler; yerini tutmaz.", "Perdeden okumak iletişimi koparır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğru davranıştır.", "C": "Ters ilişki: doğru davranıştır.", "D": "Ters ilişki: doğru davranıştır."}, beceri="sunum hatası", mantik="K3 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "münazara", "kural"], "resim", R + MU + "<b>Bu düzende kürsünün önündeki kum saatinin bulunmasının nedeni nedir?</b>",
  ["Münazarada her konuşmacıya eşit ve sınırlı süre verildiği için", "Münazaranın konusunu belirlemek için", "Takımların yerini değiştirmek için", "Dinleyicilerin oy vermesini sağlamak için"], "A", "Münazara belli kurallarla ve sürelerle yapılır.", "Kum saati süreyi ölçer.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: konu önceden bellidir.", "C": "Doğru ama ilgisiz: yer değişmez.", "D": "Karıştırılan kavram: oylama değildir."}, beceri="münazara kuralı", mantik="K2 neden", **V("V03")))
S.append(Q("Z", ["görselli", "münazara", "karşılaştırma"], "resim", R + MU + "<b>Bu münazarayı serbest bir sınıf tartışmasından ayıran özellik hangisidir?</b>",
  ["Karşıt görüşü savunan iki takımın, belirli kurallar ve sürelerle sırayla konuşması", "Herkesin istediği zaman söz alması", "Konunun tartışma sırasında belirlenmesi", "Tek bir görüşün savunulması"], "A", "Münazara kurallı bir tartışmadır.", "İki takım, kürsü ve süre vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: söz sırası bellidir.", "C": "Ters ilişki: konu önceden bellidir.", "D": "Ters ilişki: iki görüş vardır."}, beceri="münazarayı ayırt etme", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("K", ["görselli", "hikâye anlatma", "teknik"], "resim", R + HA + "<b>Dedenin hikâye anlatırken kullandığı teknikler hangileridir?</b>",
  ["Jest-mimik kullanma ve sesini olaya göre değiştirme", "Not kartlarından okuma ve slayt gösterme", "Karşı görüşü çürütme", "Soru-cevap yoluyla bilgi toplama"], "A", "Hikâye anlatmada ses ve beden dili kullanılır.", "El hareketi ve inişli çıkışlı ses dalgası vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sunum tekniğidir.", "C": "Karıştırılan kavram: münazara tekniğidir.", "D": "Karıştırılan kavram: söyleşi tekniğidir."}, beceri="anlatma tekniği", mantik="K11 teknik", **V("V04")))
S.append(Q("O", ["görselli", "hikâye anlatma", "çıkarım"], "resim", R + HA + "<b>Dedenin sesini yükseltip alçaltmasının dinleyiciler üzerindeki etkisi en çok nedir?</b>",
  ["Hikâyeyi canlı kılarak dinleyicilerin ilgisini sürekli tutar.", "Dinleyicilerin uyumasına yol açar.", "Hikâyenin konusunu değiştirir.", "Hikâyeyi kısaltır."], "A", "Ses tonundaki değişim ilgiyi canlı tutar.", "Tekdüze ses sıkar; değişken ses ilgi çeker.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ilgiyi artırır.", "C": "Doğru ama ilgisiz: konu değişmez.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="tekniğin etkisi", mantik="K4 çıkarım", **V("V04")))
S.append(Q("Z", ["görselli", "araçlar", "eşleştirme"], "resim", R + AR + "I. Bir masal kahramanını canlandırma\nII. Haritayla bilgi sunma\nIII. Okul radyosunda haber okuma\n\n<b>Numaralanmış konuşma durumları araç kartlarıyla doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-4, II-2, III-1", "I-3, II-2, III-1", "I-4, II-1, III-2", "I-2, II-4, III-3"], "A", "Her yöntemin kendine uygun aracı vardır.", "Taç canlandırma, perde sunum, mikrofon radyo içindir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: not kartı canlandırma aracı değildir.", "C": "Karıştırılan kavram: II ve III karışmıştır.", "D": "Karıştırılan kavram: hepsi karışmıştır."}, beceri="durum-araç eşleştirme", mantik="K10 eşleştirme", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "hazırlıklı-hazırlıksız", "ayırt etme"], "resim", R + HH + "<b>İki paneldeki konuşmalarla ilgili hangisi doğrudur?</b>",
  ["1. paneldeki konuşma hazırlıklı, 2. paneldeki konuşma hazırlıksızdır.", "İki konuşma da hazırlıklıdır.", "1. paneldeki konuşma hazırlıksız, 2. paneldeki hazırlıklıdır.", "İki konuşma da hazırlıksızdır."], "A", "Hazırlıklı konuşmada plan ve araç vardır; hazırlıksız konuşma anlık gelişir.", "Not kartı ve slayt hazırlığı, ani soru hazırlıksızlığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 2. panel anlıktır.", "C": "Ters ilişki: tersidir.", "D": "Ters ilişki: 1. panelde hazırlık vardır."}, beceri="hazırlıklı-hazırlıksız", mantik="Tip3d ayırt etme", sabit_sira=True, **V("V06")))
S.append(Q("O", ["görselli", "hazırlıklı-hazırlıksız", "öneri"], "resim", R + HH + "<b>Elif'in 2. paneldeki gibi hazırlıksız konuşmalarda başarılı olması için en uygun öneri hangisidir?</b>",
  ["Kısa bir an düşünüp ana fikrini belirledikten sonra açık ve kısa cümlelerle konuşmak", "Cevap vermeden önce slayt hazırlamak", "Soruyu yanıtlamadan uzaklaşmak", "Aklına gelen her şeyi sırasız söylemek"], "A", "Hazırlıksız konuşmada da düşünce düzenlenir.", "Ampul, aklına gelen fikri gösterir; düzenli aktarılmalıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlık konuşmada slayt olmaz.", "C": "Ters ilişki: iletişim kopar.", "D": "Ters ilişki: düzensizdir."}, beceri="hazırlıksız konuşma", mantik="K7b öneri", **V("V06")))
S.append(Q("Z", ["grafikli", "yöntem", "öncüllü"], "grafik", G1 + "\n\nI. Sunumu seçen öğrenci sayısı, hikâye anlatmayı seçenlerin iki katından fazladır.\nII. Münazara ve söyleşiyi seçenlerin toplamı canlandırmayı seçenlerden fazladır.\nIII. En az tercih edilen yöntem söyleşidir.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "9 > 8 (I); 6 + 5 = 11 > 8 (II); en az hikâye anlatma 4 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: en az hikâye anlatmadır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("K", ["grafikli", "yöntem", "karar"], "grafik", G1 + "\n\nÖğretmen, sınıfın en çok sevdiği iki yöntemi birleştiren bir etkinlik planlayacaktır.\n\n<b>Grafiğe göre öğretmenin planlaması gereken etkinlik hangisidir?</b>",
  ["Kostümlü canlandırmalarla desteklenen bir sunum", "Söyleşiyle desteklenen bir münazara", "Hikâye anlatmayla desteklenen bir söyleşi", "Münazarayla desteklenen bir hikâye anlatma"], "A", "Karar, veriye dayanmalıdır.", "En yüksek iki değer sunum (9) ve canlandırmadır (8).", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 3. ve 4. sıradakilerdir.", "C": "Grafik okuma hatası: en az sevilenlerdir.", "D": "Grafik okuma hatası: yanlış ikilidir."}, beceri="veriye dayalı seçim", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "6-A sınıfı, \"Türkçemizin zenginliği\" haftası için bir etkinlik düzenleyecektir. Öğrencilerden biri yöresel ağız özelliklerini büyükanneleriyle konuşarak derleyecek, biri Türkçe kökenli sözcüklerin yayıldığı ülkeleri haritayla anlatacak, iki grup da \"Okulda yalnızca Türkçe tabelalar kullanılmalı mı?\" konusunu karşılıklı savunacaktır.\n\n<b>Bu etkinlikte kullanılacak konuşma yöntemleri sırasıyla hangisinde en doğru biçimde verilmiştir?</b>",
  ["Yöresel ağız özelliklerini derlemek için söyleşi, sözcüklerin yayılışını haritayla anlatmak için sunum, tabela konusunu karşılıklı savunmak için münazara", "Yöresel ağız özelliklerini derlemek için münazara, sözcüklerin yayılışını haritayla anlatmak için canlandırma, tabela konusunu savunmak için hikâye anlatma", "Yöresel ağız özelliklerini derlemek için sunum, sözcüklerin yayılışını haritayla anlatmak için söyleşi, tabela konusunu savunmak için canlandırma", "Yöresel ağız özelliklerini derlemek için canlandırma, sözcüklerin yayılışını anlatmak için münazara, tabela konusunu savunmak için söyleşi"], "A", "Yöntem, konuşmanın amacına göre seçilir.", "Bilgi derleme söyleşi, bilgi aktarma sunum, karşıt görüş savunma münazaradır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: amaçla uyuşmaz.", "C": "Karıştırılan kavram: söyleşi ile sunum yer değiştirmiştir.", "D": "Karıştırılan kavram: hepsi karışmıştır."}, beceri="amaca göre yöntem seçme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Söyleşi yapacak kişi, konuşmaya başlamadan önce konuğuna yönelteceği ---- ; böylece konuşma amacından sapmaz.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["soruları önceden hazırlar", "slaytları renklendirir", "kostümünü seçer", "karşı görüşleri çürütür"], "A", "Söyleşi soru-cevap biçiminde planlanır.", "Hazır sorular konuşmayı yönlendirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sunum hazırlığıdır.", "C": "Karıştırılan kavram: canlandırma hazırlığıdır.", "D": "Karıştırılan kavram: münazara tekniğidir."}, beceri="söyleşi hazırlığı", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "yöntem", "durum"], "metin", "Kerem, sınıf arkadaşlarına Nasreddin Hoca'nın bir fıkrasını anlatacaktır. Fıkranın sonunu merakla beklemelerini ve gülmelerini istemektedir.\n\n<b>Kerem'in kullanması en uygun teknik hangisidir?</b>",
  ["Fıkrayı, kahramanların konuşmalarını ses değişiklikleri ve jestlerle canlandırarak anlatmak", "Fıkrayı slayt üzerinden okumak", "Fıkra hakkında münazara düzenlemek", "Fıkrayı tek düze bir sesle hızlıca söylemek"], "A", "Teknik, amaca göre seçilir.", "Merak ve güldürü için canlı anlatım gerekir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: canlılık kaybolur.", "C": "Karıştırılan kavram: amaç tartışma değildir.", "D": "Ters ilişki: etkiyi azaltır."}, beceri="duruma uygun teknik", mantik="K13 teknik seçimi", baglam=True))
S.append(Q("O", ["metin", "yöntem", "kavram"], "metin", "<b>\"Münazara\" en doğru biçimde hangisiyle açıklanır?</b>",
  ["Bir konuyu karşıt görüşleri savunan iki grubun, belirli kurallar çerçevesinde tartışması", "Bir kişinin bir konuyu tek başına izleyicilere anlatması", "Bir kişiye sorular sorarak bilgi alınması", "Bir olayın kostümlerle canlandırılması"], "A", "Münazara kurallı tartışmadır.", "İki karşıt grup ve kurallar vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sunumdur.", "C": "Karıştırılan kavram: söyleşidir.", "D": "Karıştırılan kavram: canlandırmadır."}, beceri="kavram", mantik="K11b kavram"))
S.append(Q("Z", ["metin", "yöntem", "olumsuz"], "metin", "I. Sunumda görselleri konuşmayı destekleyecek biçimde kullanmak\nII. Söyleşide konuğun sözünü sık sık kesmek\nIII. Münazarada karşı tarafın görüşünü kanıtla çürütmek\nIV. Canlandırmada role uygun ses tonu kullanmak\n\n<b>Numaralanmış davranışlardan hangisi yöntemin doğru kullanımına aykırıdır?</b>",
  ["II", "I", "III", "IV"], "A", "Söyleşide konuk dinlenir.", "Söz kesmek söyleşi kuralına aykırıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="hatalı kullanımı belirleme", mantik="K3b aykırılık", sabit_sira=True))
S.append(Q("K", ["metin", "yöntem", "değerlendirme"], "metin", "Ela, \"Atasözlerimiz\" konulu sunumunda yirmi slayt hazırlamış, her slayda uzun paragraflar yazmış ve sunum boyunca slaytları okumuştur. Arkadaşları sıkılmış, birkaçı not almayı bırakmıştır.\n\n<b>Ela'nın yöntem seçimini yönetmesiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Sunum yöntemini seçmesi uygundur ama slaytları kısa tutup konuşmasıyla açıklaması gerekirdi.", "Sunum yöntemi bu konu için hiç uygun değildir.", "Slaytları okuması sunumu daha etkili kılmıştır.", "Arkadaşlarının sıkılması Ela ile ilgili değildir."], "A", "Yöntem kadar tekniğin doğru kullanımı da önemlidir.", "Uzun slayt ve okuma dinleyiciyi sıkmıştır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: yöntem uygundur.", "C": "Ters ilişki: sıkılma vardır.", "D": "Ters ilişki: nedeni sunumdur."}, beceri="tekniği değerlendirme", mantik="K13b değerlendirme"))
S.append(Q("O", ["metin", "yöntem", "sıralama"], "metin", "I. Sorularını önceden hazırlamak\nII. Konuğu belirleyip randevu almak\nIII. Söyleşiyi yapıp notlar almak\nIV. Söyleşide öğrendiklerini sınıfa aktarmak\n\n<b>Bir söyleşi yapacak öğrencinin izleyeceği adımlar doğru sırayla hangisidir?</b>",
  ["II - I - III - IV", "I - II - IV - III", "III - II - I - IV", "II - III - I - IV"], "A", "Söyleşi planlı adımlarla yapılır.", "Konuk, sorular, söyleşi, aktarma.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: aktarma sondadır.", "C": "Ters ilişki: söyleşi hazırlıktan sonradır.", "D": "Karıştırılan kavram: sorular söyleşiden önce hazırlanır."}, beceri="söyleşi süreci", mantik="K9 sıralama", sabit_sira=True))
O = []
O.append(M("K", "resim", R + TU.strip(),
  [("a", "Numaralı karelerdeki konuşma yöntemlerini yazınız.", "1 tartışma · 2 sunum · 3 söyleşi · 4 canlandırma", 6),
   ("b", "Canlandırma yöntemini hangi amaçla kullanacağınızı bir örnekle yazınız.", "Örnek: Bir hikâyedeki olayı ve kahramanları sınıfa canlı biçimde göstermek için.", 6)],
  "a ve b doğru: 12 puan.", "a'da her yöntem 1,5; b 6 puan.", "Yöntemler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + MU.strip(),
  [("a", "Münazaranın serbest tartışmadan farklarını yazınız.", "İki karşıt takım vardır; konuşma sırası ve süresi bellidir; hakem/jüri vardır.", 6),
   ("b", "Münazarada karşı görüşü çürütmek için kullanılabilecek bir tekniği yazınız.", "Örnek: Kanıt ve örnek göstermek, istatistik vermek, karşı tarafın görüşündeki çelişkiyi göstermek.", 6)],
  "a ve b doğru: 12 puan.", "a'da her fark 2; b 6 puan.", "Farklar yazılmamış.", **W("V03")))
O.append(M("O", "resim", R + HA.strip(),
  [("a", "Dedenin kullandığı iki anlatım tekniğini yazınız.", "El hareketleri (jest) · sesini yükseltip alçaltma", 6),
   ("b", "Bu tekniklerin dinleyicilere etkisini açıklayınız.", "Hikâyeyi canlandırır, merak uyandırır, ilgiyi sürekli tutar.", 6)],
  "a ve b doğru: 12 puan.", "a'da her teknik 3; b 6 puan.", "Teknikler belirlenememiş.", **W("V04")))
O.append(M("Z", "grafik", G1,
  [("a", "En çok ve en az sevilen yöntemleri öğrenci sayılarıyla yazınız.", "En çok: sunum (9) · En az: hikâye anlatma (4)", 5),
   ("b", "Hikâye anlatmayı daha sevilir kılmak için bir öneri yazınız.", "Örnek: Ses ve beden dilinin etkili kullanıldığı hikâye anlatma yarışmaları düzenlemek.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okulunuzda \"Türkçemizin Zenginliği\" haftasında bir konuşma yapacağınızı düşününüz. Konuşmanız için sunum, söyleşi, münazara, canlandırma ya da hikâye anlatma yöntemlerinden birini seçiniz. Seçtiğiniz yöntemi, konuşmanızın amacını, yöntemi neden seçtiğinizi, kullanacağınız en az iki tekniği ya da aracı ve bunların dinleyicilere katkısını anlatan bir yazı yazınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Yöntem ve amaç 10; seçim gerekçesi 12; iki teknik/araç (her biri 6) 12; dinleyiciye katkı 11; en az 8 cümle 3; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Seçilen konuşma yöntemini, amacını, gerekçesini, en az iki tekniği ve katkılarını açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K2", "Konuşma Yöntem ve Teknikleri", S, O, kok)
