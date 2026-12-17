"""6 · T.Y.6.18 · Yazısını zenginleştirecek biçimde söz varlığını kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.18"; MET = "Yazısını zenginleştirecek biçimde söz varlığını kullanabilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · söz varlığıyla zenginleştirme"
ETIKETLI = {"V05": None}
TARIF = {
 "V01": "Fırtınalı deniz kıyısı: köpüklü dalgalar, gökte şimşek ve martılar, adacıkta ışık saçan deniz feneri; kıyıda baba ve oğlu.",
 "V02": "Köy manzarası önünde bahçe sofrası: buharı tüten çaydanlık, çay bardakları, gözleme, ekmek; nine ve kız; yanda tavuk ve civciv.",
 "V03": "Sekiz kart: üst sıra göl, bulut, dolunay, yıldızlar; alt sıra pamuk, renkli boncuklar, gümüş tepsi, top.",
 "V04": "Solda üç kısa satırlı taslak; ok; sağda uzun metin: yeşil kutulu sözcükler, mavi dalgalı çizgi, turuncu kutu; yanında Emre.",
 "G01": "Sütun grafik: 6-A sınıfı yazılarında kullanılan söz varlığı ögeleri: ikileme 18, benzetme 12, deyim 9, atasözü 3.",
 "V05": "İki numaralı panel: 1'de Elif sınıf panosuna yıldızlı tek bir afiş asmış; 2'de iki çocuk karşılıklı konuşurken ortadaki Can susup dinliyor.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/6/T.Y.6.18/"
bar(GK + "T6_Y18_G01.png", ["İkileme", "Benzetme", "Deyim", "Atasözü"], [18, 12, 9, 3], "Yazılarda kullanılan söz varlığı ögeleri", 20, "Kullanım sayısı")
R = "Görseli inceleyiniz.\n\n"
FR = "Görselde fırtınalı bir deniz kıyısı vardır: köpüklü dev dalgalar yükselmekte, gökte şimşek çakmakta, martılar rüzgârda savrulmaktadır. Uzaktaki adacıkta deniz feneri ışık saçmaktadır. Kıyıda Ali ile babası denizi izlemektedir.\n\n"
KV = "Görselde köy evlerinin önünde, bahçede kurulmuş bir kahvaltı sofrası vardır. Sofrada buharı tüten çaydanlık, çay bardakları, yeni pişmiş gözleme ve ekmek bulunmaktadır. Nine ile Defne karşılıklı oturmaktadır; yanlarında bir tavuk ve civcivi dolaşmaktadır.\n\n"
BZ = "Görselde iki sıra hâlinde sekiz kart vardır. Üst sırada soldan sağa: 1 ay ışığında parlayan göl, 2 bulut, 3 dolunay, 4 yıldızlar. Alt sırada soldan sağa: 5 pamuk, 6 renkli boncuklar, 7 gümüş tepsi, 8 top.\n\n"
TS = "Görselde Emre'nin yazısının iki hâli vardır. Soldaki taslak üç kısa ve tek düze satırdan oluşur. Ortadaki oktan sonra sağdaki metin genişletilmiştir: eklenen sözcükler yeşil kutuyla, bir deyim mavi dalgalı çizgiyle, bir benzetme turuncu kutuyla işaretlenmiştir.\n\n"
AT = "Görselde numaralı iki panel vardır: 1. panelde Elif sınıf panosuna bir sürü kâğıt yerine yıldızlı, özenle hazırlanmış tek bir afiş asmıştır. 2. panelde iki çocuk karşılıklı tartışırken aralarındaki Can sakin bir şekilde susarak onları dinlemektedir.\n\n"
S = []
S.append(Q("K", ["görselli", "ikileme"], "resim", R + FR + "<b>Görseldeki dalgaları anlatmak için kullanılabilecek en uygun ikileme hangisidir?</b>",
  ["köpük köpük", "mis mis", "çıtır çıtır", "pırıl pırıl"], "A", "İkileme görseldeki öğeye uygun olmalıdır.", "Köpüklü dalgalar.", "Doğru cevap A'dır.",
  {"B": "Bağlama uymayan sözcük: koku bildirir.", "C": "Bağlama uymayan sözcük: yiyecek bildirir.", "D": "Bağlama uymayan sözcük: fırtınalı denize uymaz."}, beceri="ikileme seçimi", mantik="K2 ikileme", **V("V01")))
S.append(Q("O", ["görselli", "benzetme", "uzun şıklı"], "resim", R + FR + "<b>Görseli en canlı biçimde anlatan cümle hangisidir?</b>",
  ["Öfkeli dalgalar köpük köpük kayalara saldırırken şimşek, gökyüzünü bir kılıç gibi ikiye yarıyordu.", "Deniz dalgalıydı ve hava kötüydü, gökte de şimşek vardı.", "Kıyıda bir baba ile oğlu duruyordu ve denize bakıyordu.", "Deniz fenerleri gemilere yol göstermek için yapılır."], "A", "İkileme, kişileştirme ve benzetme anlatımı zenginleştirir.", "Köpük köpük, saldırırken, kılıç gibi.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek düze anlatımdır.", "C": "Dar kapsam: fırtına anlatılmamıştır.", "D": "Doğru ama ilgisiz: bilgi cümlesidir."}, beceri="zengin anlatım", mantik="K7 canlı anlatım", **V("V01")))
S.append(Q("Z", ["görselli", "deyim", "bağlam"], "resim", R + FR + "Ali yazısına \"Fırtınayı görünce ... ve babasının elini sıkıca tuttu.\" cümlesini yazacaktır.\n\n<b>Boşluğa gelebilecek en uygun deyim hangisidir?</b>",
  ["ödü koptu", "ağzı kulaklarına vardı", "kulak kabarttı", "gözü doymadı"], "A", "Deyim cümlenin anlamına uygun olmalıdır.", "Korkup el tutmak: ödü kopmak.", "Doğru cevap A'dır.",
  {"B": "Bağlama uymayan sözcük: sevinç bildirir.", "C": "Bağlama uymayan sözcük: gizlice dinlemedir.", "D": "Bağlama uymayan sözcük: açgözlülüktür."}, beceri="deyim seçimi", mantik="K8 deyim", baglam=True, **V("V01")))
S.append(Q("K", ["görselli", "ikileme"], "resim", R + KV + "<b>Görseldeki sofrayı anlatırken aşağıdaki ifadelerden hangisi kullanılamaz?</b>",
  ["Dalgalar uğul uğul sofraya çarpıyordu.", "Çaydanlıktan buram buram buhar yükseliyordu.", "Gözleme mis gibi kokuyordu.", "Civcivler tavuğun peşinden tıpış tıpış yürüyordu."], "A", "İfadeler görseldeki öğelere uymalıdır.", "Sofrada dalga yoktur.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: buhar vardır.", "C": "Görsel yanlış okunmuş: gözleme vardır.", "D": "Görsel yanlış okunmuş: civcivler vardır."}, beceri="olumsuz yargı", mantik="K3 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "duyu", "bağlam"], "resim", R + KV + "<b>Defne'nin bu kahvaltıyı anlatan yazısında hem tat hem koku duyusuna seslenen ifade hangisidir?</b>",
  ["Ninemin sacdan yeni çıkan gözlemesi mis gibi kokuyor, ağızda tereyağı gibi eriyordu.", "Köyün evleri kiremit çatılıydı.", "Tavuk civcivini bahçede gezdiriyordu.", "Uzakta minare görünüyordu."], "A", "Duyu ifadeleri yazıyı zenginleştirir.", "Mis gibi koku, ağızda eriyen tat.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız görme.", "C": "Eksik adım: yalnız görme.", "D": "Eksik adım: yalnız görme."}, beceri="duyu ifadesi", mantik="K9 duyu", baglam=True, **V("V02")))
S.append(Q("Z", ["görselli", "öncüllü"], "resim", R + KV + "I. \"Sıcacık gözleme\" ifadesi görselle uyumludur.\nII. \"Çıtır çıtır ekmek\" ifadesi işitme duyusuna da seslenir.\nIII. \"Buz gibi çay\" ifadesi görseldeki çaya uygundur.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Söz varlığı görselle tutarlı olmalıdır.", "Buharı tüten çay buz gibi değildir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: buhar sıcaklığı gösterir.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "benzetme eşleştirme"], "resim", R + BZ + "<b>Üst sıradaki kartlarla alt sıradaki kartlar benzetme ilişkisiyle eşleştirildiğinde doğru eşleştirme hangisidir?</b>",
  ["1-7, 2-5, 3-8, 4-6", "1-5, 2-7, 3-6, 4-8", "1-8, 2-6, 3-7, 4-5", "1-6, 2-8, 3-5, 4-7"], "A", "Benzetmede ortak özellik aranır.", "Gümüş göl-tepsi, bulut-pamuk, dolunay-top, yıldız-boncuk.", "Doğru cevap A'dır.",
  {"B": "Ortak özellik kurulmamış: karışıktır.", "C": "Ortak özellik kurulmamış: karışıktır.", "D": "Ortak özellik kurulmamış: karışıktır."}, beceri="benzetme eşleştirme", mantik="K6 eşleştirme", sabit_sira=True, **V("V03")))
S.append(Q("O", ["görselli", "benzetme eşleştirme", "bağlam"], "resim", R + BZ + "<b>2 ve 5 numaralı kartlar kullanılarak kurulan en uygun benzetme cümlesi hangisidir?</b>",
  ["Gökyüzündeki bulutlar pamuk gibi yumuşacık görünüyordu.", "Göl, gümüş bir tepsi gibi parlıyordu.", "Dolunay, yuvarlak bir top gibi gökte asılıydı.", "Yıldızlar renkli boncuklar gibi ışıldıyordu."], "A", "İstenen kartlar kullanılmalıdır.", "2 bulut, 5 pamuk.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: 1 ve 7'dir.", "C": "Görsel yanlış okunmuş: 3 ve 8'dir.", "D": "Görsel yanlış okunmuş: 4 ve 6'dır."}, beceri="kartlarla benzetme", mantik="K10 kart cümlesi", baglam=True, **V("V03")))
S.append(Q("Z", ["görselli", "benzetme eşleştirme"], "resim", R + BZ + "<b>1 ve 7 numaralı kartların benzetme ilişkisindeki ortak özellik hangisidir?</b>",
  ["Parlaklık ve düz, yassı görünüm", "Yumuşaklık", "Renklilik", "Yuvarlak, şişkin biçim"], "A", "Benzetme ortak niteliğe dayanır.", "Ay ışığında parlayan göl ve gümüş tepsi.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bulut-pamuk ortaklığıdır.", "C": "Karıştırılan kavram: yıldız-boncuk ortaklığıdır.", "D": "Karıştırılan kavram: dolunay-top ortaklığıdır."}, beceri="ortak özellik", mantik="K11 ortak özellik", **V("V03")))
S.append(Q("K", ["görselli", "zenginleştirme türü"], "resim", R + TS + "<b>Emre'nin son metninde yazısını zenginleştirmek için kullandığı yollar hangisinde birlikte verilmiştir?</b>",
  ["Sözcük ekleme, deyim, benzetme", "Atasözü, sayısal veri, alıntı", "Yalnızca deyim", "Benzetme, ikileme, atasözü"], "A", "Renkli işaretler yolları gösterir.", "Yeşil sözcük, mavi deyim, turuncu benzetme.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: bunlar işaretlenmemiştir.", "C": "Eksik adım: üç yol vardır.", "D": "Görsel yanlış okunmuş: ikileme ve atasözü yoktur."}, beceri="zenginleştirme türü", mantik="K5 tür", **V("V04")))
S.append(Q("O", ["görselli", "zenginleştirme türü", "bağlam"], "resim", R + TS + "Emre'nin taslağındaki bir cümle \"Kar yağdı, her yer beyaz oldu.\" biçimindedir.\n\n<b>Bu cümlenin turuncu kutuya uygun biçimde zenginleştirilmiş hâli hangisidir?</b>",
  ["Kar yağdı, her yer bembeyaz bir gelinlik gibi örtüldü.", "Kar yağdı, her yer beyaz oldu ve soğuk oldu.", "Kar yağdı, çocukların ağzı kulaklarına vardı.", "Kar yağdı, her yer çok çok beyaz oldu."], "A", "Turuncu kutu benzetmedir.", "'gelinlik gibi' benzetmedir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: zenginleşmemiştir.", "C": "Karıştırılan kavram: deyimdir (mavi).", "D": "Eksik adım: tekrardır."}, beceri="benzetmeyle zenginleştirme", mantik="K12 benzetme ekleme", baglam=True, **V("V04")))
S.append(Q("Z", ["görselli", "atasözü"], "resim", R + AT + "<b>1. paneldeki durumu en iyi anlatan atasözü hangisidir?</b>",
  ["Az olsun, öz olsun.", "Damlaya damlaya göl olur.", "Sakla samanı, gelir zamanı.", "Ağaç yaşken eğilir."], "A", "Atasözü durumla örtüşmelidir.", "Çok kâğıt yerine tek, özenli afiş.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çokluk övülür.", "C": "Doğru ama ilgisiz: saklamayla ilgilidir.", "D": "Doğru ama ilgisiz: eğitimle ilgilidir."}, beceri="atasözü-durum", mantik="K13 atasözü", **V("V05")))
S.append(Q("K", ["görselli", "atasözü", "bağlam"], "resim", R + AT + "<b>2. paneldeki Can'ın davranışını anlatmak için yazıda kullanılabilecek atasözü hangisidir?</b>",
  ["Söz gümüşse sükût altındır.", "Bir elin nesi var, iki elin sesi var.", "Komşu komşunun külüne muhtaçtır.", "Gülme komşuna gelir başına."], "A", "Susmanın değeri anlatılır.", "Can tartışmada susup dinliyor.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: iş birliğidir.", "C": "Doğru ama ilgisiz: yardımlaşmadır.", "D": "Doğru ama ilgisiz: alaydır."}, beceri="atasözü seçimi", mantik="K14 atasözü seçimi", **V("V05")))
T1 = "Sabah erkenden kalktım. Kahvaltı yaptım. Okula gittim. Okulda arkadaşlarımı gördüm. Mutlu oldum."
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", T1 + "\n\n<b>Bu paragrafı söz varlığı bakımından en çok zenginleştiren düzenleme hangisidir?</b>",
  ["Sabah horozlar ötmeden yataktan fırladım; annemin mis gibi kokan kahvaltısından sonra okulun yolunu tuttum. Arkadaşlarımı görünce içim içime sığmadı.", "Sabah kalktım ve kahvaltı yaptım, sonra okula gittim ve arkadaşlarımı gördüm, mutlu oldum.", "Sabah erkenden kalktım. Sabah erkenden kahvaltı yaptım. Sabah erkenden okula gittim.", "Sabah. Kahvaltı. Okul. Arkadaşlar. Mutluluk."], "A", "Deyim, ikileme, betimleme yazıyı zenginleştirir.", "Yataktan fırladım, mis gibi, yolunu tuttum, içim içime sığmadı.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız birleştirilmiştir.", "C": "Ters ilişki: tekrar artmıştır.", "D": "Ters ilişki: anlatım daralmıştır."}, beceri="paragraf zenginleştirme", mantik="K15 paragraf", baglam=True))
T2 = "(I) Dedem ağır ağır yürüyerek bahçeye çıktı. (II) Gökyüzü masmavi bir deniz gibiydi. (III) Elinde bir sepet vardı. (IV) Torunlarını görünce gözleri parladı."
S.append(Q("Z", ["metin", "öncüllü"], "metin", T2 + "\n\n<b>Numaralanmış cümlelerin hangisinde söz varlığını zenginleştiren bir öge kullanılmamıştır?</b>",
  ["III", "I", "II", "IV"], "A", "İkileme, benzetme, deyim zenginleştirir.", "I ikileme, II benzetme, IV deyim; III yalın.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ikileme vardır.", "C": "Ters ilişki: benzetme vardır.", "D": "Ters ilişki: deyim vardır."}, beceri="yalın cümleyi bulma", mantik="K16 yalın"))
T3 = "Söz varlığı zengin bir yazar, aynı duyguyu her seferinde aynı kelimelerle anlatmaz. Sevinci bir yerde \"ağzı kulaklarına varmak\" ile, başka bir yerde \"havalara uçmak\" ile verir. Böylece okur her satırda yeni bir tat bulur."
S.append(Q("K", ["metin", "ana fikir"], "metin", T3 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Farklı söz varlığı ögelerini kullanmak yazıyı tekdüzelikten kurtarır.", "Yazarlar sevinci anlatmayı sever.", "Deyimler yalnızca sevinci anlatır.", "Aynı kelimeleri kullanmak yazıyı güçlendirir."], "A", "Metin çeşitliliğin önemini anlatır.", "'Her satırda yeni bir tat'.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: örnektir.", "C": "Aşırı genelleme: dayanaksızdır.", "D": "Ters ilişki: metne aykırıdır."}, beceri="ana fikir", mantik="K4 ana fikir", sabit_sira=True))
T4 = "Selin, \"Çok yoruldum.\" cümlesini daha etkili hâle getirmek istemektedir."
S.append(Q("O", ["metin", "bağlam"], "metin", T4 + "\n\n<b>Selin'in cümlesini deyim kullanarak zenginleştiren seçenek hangisidir?</b>",
  ["Gün boyu koşturmaktan dilim dışarıda kaldı.", "Gün boyu çok çok yoruldum.", "Gün boyu bir arı gibi çalıştım.", "Gün boyu yorgun argın dolaştım."], "A", "Deyim kalıplaşmış mecaz anlatımdır.", "'Dili dışarıda kalmak' deyimdir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tekrardır.", "C": "Karıştırılan kavram: benzetmedir.", "D": "Karıştırılan kavram: ikilemedir."}, beceri="deyimle zenginleştirme", mantik="K17 deyim ekleme", baglam=True))
T5 = "Kelime / Anlamı: \"rengârenk\" – birçok renkli · \"mahmur\" – uykulu · \"ferah\" – geniş, aydınlık"
S.append(Q("Z", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Bu kelimelerin hepsinin yerinde kullanıldığı cümle hangisidir?</b>",
  ["Mahmur gözlerle uyandığımda ferah odamın penceresinden rengârenk çiçekler görünüyordu.", "Rengârenk gözlerle uyandığımda mahmur odamda ferah çiçekler vardı.", "Ferah gözlerle uyandım, rengârenk odamda mahmur çiçekler gördüm.", "Mahmur çiçekler, rengârenk odada ferah bir şekilde uyandı."], "A", "Kelimeler anlamlarına uygun kullanılmalıdır.", "Mahmur göz, ferah oda, rengârenk çiçek.", "Doğru cevap A'dır.",
  {"B": "Bağlama uymayan sözcük: yerleri karışmıştır.", "C": "Bağlama uymayan sözcük: yerleri karışmıştır.", "D": "Bağlama uymayan sözcük: anlamsızdır."}, beceri="kelimeyi yerinde kullanma", mantik="K18 yerinde kullanım"))
T6 = "Atasözü: \"Damlaya damlaya göl olur.\""
S.append(Q("K", ["metin", "bağlam"], "metin", T6 + "\n\n<b>Bu atasözünün yazıda en yerinde kullanıldığı durum hangisidir?</b>",
  ["Her gün on sayfa okuyan Ali'nin yıl sonunda yirmi kitap bitirmesini anlatan bir paragraf", "Yağmurda ıslanan bir çocuğu anlatan bir paragraf", "Gölde balık tutan bir balıkçıyı anlatan bir paragraf", "Bir anda büyük bir ödül kazanan bir öğrenciyi anlatan bir paragraf"], "A", "Atasözü mecaz anlamıyla kullanılır.", "Küçük birikimlerin büyük sonuç vermesi.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: gerçek anlamda kalmıştır.", "C": "Dar kapsam: gerçek anlamda kalmıştır.", "D": "Ters ilişki: birden kazanmadır."}, beceri="atasözünü yerinde kullanma", mantik="K19 atasözü yeri", baglam=True))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte 6-A sınıfının yazılarında kullanılan söz varlığı ögelerinin sayısı verilmiştir: ikileme 18, benzetme 12, deyim 9, atasözü 3.\n\nI. İkileme kullanımı, atasözü kullanımının altı katıdır.\nII. Deyim ve atasözü kullanımının toplamı benzetme kullanımına eşittir.\nIII. Sınıfın yazılarında en az kullanılan öge atasözüdür.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Değerler karşılaştırılır.", "18 = 6 × 3; 9 + 3 = 12; atasözü en az.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II ve III de doğrudur.", "C": "Eksik adım: III de doğrudur.", "D": "Eksik adım: I de doğrudur."}, beceri="grafik öncül", mantik="K20 grafik", sabit_sira=True, **V("G01")))
O = []
O.append(M("K", "resim", R + FR.strip(),
  [("a", "Görseli anlatmak için iki ikileme ve bir benzetme yazınız.", "Örnek: köpük köpük, uğul uğul · şimşek kılıç gibi", 6),
   ("b", "Bu ögeleri kullanarak görseli anlatan iki cümle yazınız.", "İkileme ve benzetme içeren iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a her öge 2; b her cümle 3.", "Söz varlığı ögesi yazılmamış.", **W("V01")))
O.append(M("O", "resim", R + BZ.strip(),
  [("a", "Kartları benzetme ilişkisine göre eşleştiriniz.", "1-7, 2-5, 3-8, 4-6", 6),
   ("b", "Eşleştirmelerden ikisiyle birer benzetme cümlesi yazınız.", "İki doğru benzetme cümlesi", 6)],
  "a ve b doğru: 12 puan.", "a her eşleşme 1,5; b her cümle 3.", "Eşleştirme yapılamamış.", **W("V03")))
O.append(M("O", "resim", R + TS.strip(),
  [("a", "Emre'nin kullandığı üç zenginleştirme yolunu renklerine göre yazınız.", "Yeşil: sözcük ekleme · mavi: deyim · turuncu: benzetme", 6),
   ("b", "\"Çocuklar parkta oynadı.\" cümlesini bir deyim ve bir ikilemeyle zenginleştiriniz.", "Örnek: Çocuklar parkta koşa koşa oynadı, zamanın nasıl geçtiğini anlamadılar.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b deyim 3, ikileme 3.", "Yollar belirlenememiş.", **W("V04")))
O.append(M("Z", "resim", R + KV.strip(),
  [("a", "Görseldeki sofrayı anlatmak için üç duyuya ait birer ifade yazınız.", "Örnek: buram buram buhar (görme), mis gibi gözleme (koku), çıtır çıtır ekmek (tat/işitme)", 5),
   ("b", "Bu ifadelerle sofrayı anlatan iki cümle yazınız.", "Duyu ifadeleri içeren iki cümle", 6)],
  "a ve b doğru: 11 puan.", "a 5; b her cümle 3.", "İfade yazılmamış.", **W("V02")))
O.append(M("Z", "metin", "\"Dilimizin zenginliği\" temasına uygun olarak, unutamadığınız bir günü anlatan bir yazı yazınız. Yazınızda en az iki deyim, iki ikileme, bir benzetme ve bir atasözü kullanınız; kullandığınız bu ögelerin altını çiziniz. Yazınızda aynı kelimeyi gereksiz yere tekrar etmekten kaçınınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki deyim (her biri 5) 10; iki ikileme (her biri 4) 8; benzetme 6; atasözü 6; ögelerin yerinde kullanımı 8; gereksiz tekrar olmaması 4; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="İki deyim, iki ikileme, bir benzetme ve bir atasözü yerinde kullanılmış, en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y18", "Söz Varlığıyla Zenginleştirme", S, O, kok)
