"""6 · T.Y.6.1 · Yazma sürecini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.1"; MET = "Yazma sürecini yönetebilme"
H = "1. Tema Dilimizin Zenginliği · 1-18. hafta · yazma sürecini yönetme"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Beş kare yan yana: temize çekilmiş metin panoda; beyin fırtınası balonları; kırmızı düzeltmeli taslak; iki öğrenci taslağı birlikte okuyor; kalemle hızlı taslak yazılıyor.",
 "V02": "Defne üç bölmeli yazma planını inceliyor: küçük giriş kutusu, üç maddeli büyük gelişme kutusu, küçük sonuç kutusu; köşede kağnı.",
 "V03": "Taslak kâğıt ve beş maddelik kontrol listesi: başlık tik, paragraf girintisi tik, noktalama çarpı, büyük harf tik, yazım (sözlük) boş.",
 "V04": "Dört numaralı kare: okul panosu, bilgisayarda sınıf blogu, zarf ve posta kutusu, sınıfta kâğıttan okuyan öğrenci.",
 "V05": "Sütun grafik: planlama 10, taslak 25, gözden geçirme 10, düzeltme 10, temize çekme 5 dakika.",
 "V06": "Can ile Elif masada; Elif Can'ın taslağını okuyor, kenarında soru işaretli ve tikli yapışkan notlar var.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
SR = "Görselde soldan sağa beş kare vardır: 1. karede başlıklı, temize çekilmiş metin sınıf panosunda asılıdır; 2. karede düşünce balonları (beyin fırtınası) vardır; 3. karede üstü çizili, kırmızı düzeltmeli bir taslak vardır; 4. karede iki öğrenci bir taslağı birlikte okumaktadır; 5. karede kalemle hızlıca ilk taslak yazılmaktadır.\n\n"
PL = "Görselde Defne, \"Kağnı\" konulu yazısı için hazırladığı üç bölmeli yazma planını incelemektedir. Planın üstte küçük bir giriş bölmesi (2 satır), ortada üç maddelik büyük bir gelişme bölmesi ve altta küçük bir sonuç bölmesi (2 satır) vardır.\n\n"
KL = "Görselde Ayşe'nin taslağı ve yanında gözden geçirme kontrol listesi vardır. Liste maddeleri ve işaretleri sırasıyla şöyledir: başlık (tik), paragraf girintisi (tik), noktalama (çarpı), büyük harf (tik), yazım/sözlük kontrolü (boş, işaretlenmemiş).\n\n"
PY = "Görselde yazıyı paylaşma yolları numaralanmıştır: 1 okul panosu, 2 bilgisayar ekranında sınıf blogu, 3 zarf ve posta kutusu (mektup), 4 sınıfta ayakta kâğıttan yüksek sesle okuma.\n\n"
GR = "Grafikte Zeynep'in 60 dakikalık bir yazma çalışmasında aşamalara ayırdığı süreler (dakika) verilmiştir."
AO = "Görselde Elif, Can'ın taslağını okumakta ve kenarına yapışkan notlar koymaktadır: bir notta soru işareti, bir notta tik vardır. Can onu dinlemektedir.\n\n"
S = []
S.append(Q("K", ["görselli", "sıralama"], "resim", R + SR + "<b>Karelerdeki aşamaların yazma sürecindeki doğru sıralaması hangisidir?</b>",
  ["2 - 5 - 4 - 3 - 1", "5 - 2 - 4 - 3 - 1", "2 - 5 - 3 - 1 - 4", "1 - 2 - 5 - 4 - 3"], "A", "Yazma süreci planlama, taslak, gözden geçirme, düzeltme, yayımlama sırasıyla ilerler.", "Beyin fırtınası 2, taslak 5, akran okuması 4, düzeltme 3, pano 1.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: plan taslaktan önce gelir.", "C": "Sıra hatası: akran okuması düzeltmeden önce, yayımlama sondadır.", "D": "Sıra hatası: yayımlama başa konmuştur."}, beceri="süreç sıralama", mantik="K7 sıralama", **V("V01")))
S.append(Q("O", ["görselli", "aşama"], "resim", R + SR + "<b>2. karedeki çalışma yazma sürecinin hangi aşamasına aittir?</b>",
  ["Planlama", "Taslak yazma", "Düzeltme", "Yayımlama"], "A", "Beyin fırtınası fikir üretmedir.", "Düşünce balonları yazmadan önce fikir toplamayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: henüz yazı yok.", "C": "Karıştırılan kavram: 3. kare.", "D": "Karıştırılan kavram: 1. kare."}, beceri="aşama tanıma", mantik="K1 aşama", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "eksik adım", "bağlam"], "resim", R + SR + "Barış, 5. karedeki gibi taslağını yazdıktan hemen sonra metnini panoya asmıştır.\n\n<b>Barış'ın atladığı aşamalar hangi karelerde gösterilmiştir?</b>",
  ["3 ve 4", "1 ve 2", "2 ve 5", "1 ve 4"], "A", "Taslak ile yayımlama arasında gözden geçirme ve düzeltme vardır.", "Akran okuması 4, düzeltme 3.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 1 yaptığı aşamadır.", "C": "Ters ilişki: 5'i yapmıştır.", "D": "Eksik adım: 1 yayımlamadır."}, beceri="eksik aşama", mantik="K8 eksik", baglam=True, **V("V01")))
S.append(Q("K", ["görselli", "plan"], "resim", R + PL + "<b>Defne'nin planına göre yazısında en çok yer ayıracağı bölüm ve bunun nedeni hangisidir?</b>",
  ["Gelişme; konuyu açan üç ana düşünce burada yer alacaktır.", "Giriş; okuru konuya hazırlayacaktır.", "Sonuç; yazının ana düşüncesi burada verilecektir.", "Başlık; dikkati çekecektir."], "A", "Planda bölme büyüklüğü ayrılan yeri gösterir.", "Gelişme en büyük ve üç maddelidir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: giriş küçüktür.", "C": "Görsel yanlış okunmuş: sonuç küçüktür.", "D": "Doğru ama ilgisiz: başlık bölme değildir."}, beceri="plan okuma", mantik="K10 plan", **V("V02")))
S.append(Q("Z", ["görselli", "plan", "öncüllü"], "resim", R + PL + "I. Defne yazmaya başlamadan önce düşüncelerini bölümlere ayırmıştır.\nII. Defne'nin gelişme bölümünde kağnı ile ilgili üç ayrı düşünceye yer vermesi beklenir.\nIII. Defne'nin planı yazının taslağını yazmış olduğunu gösterir.\n\n<b>Numaralanmış yargılardan hangileri görselle desteklenir?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Plan taslaktan önceki aşamadır.", "Bölmeler ve üç madde I ve II'yi destekler; plan taslak değildir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II de desteklenir.", "C": "Karıştırılan kavram: plan taslak değildir.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K3 öncül", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "kontrol listesi"], "resim", R + KL + "<b>Ayşe'nin metnini temize çekmeden önce mutlaka yapması gereken iki iş hangisidir?</b>",
  ["Noktalama hatalarını düzeltmek ve yazım kontrolünü yapmak", "Başlığı ve paragraf girintisini yeniden yapmak", "Büyük harfleri ve başlığı değiştirmek", "Metni tamamen yeniden yazmak"], "A", "Kontrol listesinde çarpı ve boş maddeler yapılacak işlerdir.", "Noktalama çarpı, yazım boş.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: bunlar tiklidir.", "C": "Görsel yanlış okunmuş: tiklidir.", "D": "Aşırı genelleme: yalnızca iki madde eksiktir."}, beceri="liste yorumlama", mantik="K9 liste", **V("V03")))
S.append(Q("Z", ["görselli", "kontrol listesi", "olumsuz"], "resim", R + KL + "<b>Kontrol listesine göre aşağıdakilerden hangisi Ayşe'nin taslağı için söylenemez?</b>",
  ["Yazım yanlışları denetlenmiş ve giderilmiştir.", "Metnin bir başlığı vardır.", "Paragraflar girintiyle başlamaktadır.", "Büyük harfler doğru kullanılmıştır."], "A", "Boş madde henüz denetlenmemiş demektir.", "Yazım maddesi boştur.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: tiklidir.", "C": "Görsel yanlış okunmuş: tiklidir.", "D": "Görsel yanlış okunmuş: tiklidir."}, beceri="olumsuz yargı", mantik="K4 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "paylaşma", "bağlam"], "resim", R + PY + "Selin, köyde yaşayan dedesine okulda yaşadığı bir günü anlatan yazısını ulaştırmak istemektedir. Dedesinin bilgisayarı ve interneti yoktur.\n\n<b>Selin için en uygun paylaşma yolu hangisidir?</b>",
  ["3", "1", "2", "4"], "A", "Paylaşma yolu okura göre seçilir.", "Uzaktaki ve interneti olmayan okura mektup ulaşır.", "Doğru cevap A'dır.",
  {"B": "Okur dikkate alınmamış: pano okuldadır.", "C": "Okur dikkate alınmamış: internet yoktur.", "D": "Okur dikkate alınmamış: dede sınıfta değildir."}, beceri="paylaşma yolu seçme", mantik="K6 paylaşma", sabit_sira=True, baglam=True, **V("V04")))
S.append(Q("O", ["görselli", "paylaşma", "uzun şıklı"], "resim", R + PY + "<b>Numaralanmış paylaşma yollarıyla ilgili aşağıdaki eşleştirmelerden hangisi doğrudur?</b>",
  ["2. yol, metne okulun dışından pek çok okurun ulaşmasını ve yorum yazmasını sağlar.", "4. yol, metnin kalıcı olarak saklanmasının en güvenli yoludur.", "1. yol, metnin yalnızca bir kişiye ulaşmasını sağlar.", "3. yol, metnin sınıftaki herkes tarafından aynı anda dinlenmesini sağlar."], "A", "Her paylaşma yolunun okur kitlesi farklıdır.", "Blog geniş okura ulaşır, yorum alınabilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sesli okuma kalıcı değildir.", "C": "Ters ilişki: pano çok kişiye ulaşır.", "D": "Karıştırılan kavram: bu 4. yoldur."}, beceri="paylaşma yolu özelliği", mantik="K11 kitle", **V("V04")))
S.append(Q("O", ["grafikli", "süre"], "grafik", GR + "\n\n<b>Grafiğe göre Zeynep'in en çok süre ayırdığı aşama hangisidir?</b>",
  ["Taslak", "Planlama", "Gözden geçirme", "Temize çekme"], "A", "En uzun sütun aranır.", "Taslak 25 dakikadır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: 10'dur.", "C": "Görsel yanlış okunmuş: 10'dur.", "D": "Görsel yanlış okunmuş: en kısadır."}, beceri="grafik okuma", mantik="K14 grafik", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "süre", "hesap"], "grafik", GR + "\n\n<b>Zeynep'in taslak yazdıktan sonra metni üzerinde çalıştığı toplam süre kaç dakikadır?</b>",
  ["25", "20", "15", "35"], "A", "Taslaktan sonraki aşamalar toplanır.", "10 + 10 + 5 = 25.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: temize çekme eklenmemiş.", "C": "Eksik adım: bir aşama eksik.", "D": "İşlem hatası: planlama eklenmiş."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V05")))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. Zeynep, sürenin yarısından fazlasını taslak yazmaya ayırmıştır.\nII. Gözden geçirme ile düzeltmeye ayrılan süre eşittir.\nIII. Planlamaya ayrılan süre temize çekmeye ayrılanın iki katıdır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["II ve III", "Yalnız I", "I ve II", "I, II ve III"], "A", "Her yargı değerlerle karşılaştırılır.", "Taslak 25/60 yarıdan azdır; 10=10; 10=2×5.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 25, 30'dan azdır.", "C": "İşlem hatası: I yanlıştır.", "D": "İşlem hatası: I yanlıştır."}, beceri="öncül değerlendirme", mantik="K3b grafik öncül", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "akran okuması"], "resim", R + AO + "<b>Elif'in soru işaretli notu Can'a ne anlatmaktadır?</b>",
  ["Metnin o bölümünün anlaşılmadığını, açıklanması gerektiğini", "O bölümün çok başarılı olduğunu", "Metnin bittiğini", "Metnin panoya asılabileceğini"], "A", "Akran okumasında notlar geri bildirimdir.", "Soru işareti belirsizliği, tik beğeniyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bu tikli nottur.", "C": "Doğru ama ilgisiz: dayanaksız.", "D": "Sıra hatası: henüz düzeltme yapılmamıştır."}, beceri="geri bildirim yorumlama", mantik="K12 not", **V("V06")))
S.append(Q("Z", ["görselli", "akran okuması", "uzun şıklı"], "resim", R + AO + "<b>Can'ın bu geri bildirimden sonra yazma sürecini en doğru biçimde yönetmesi hangisidir?</b>",
  ["Soru işaretli bölümü açıklığa kavuşturacak biçimde yeniden yazmak, tikli bölümü korumak ve sonra metni bir kez daha gözden geçirmek", "Tikli bölümü silip soru işaretli bölümü aynen bırakmak ve metni hemen paylaşmak", "Geri bildirimleri dikkate almadan metni temize çekmek ve öğretmenine teslim etmek", "Metnin tamamını bir kenara bırakıp başka bir konuda yeni bir yazıya başlamak"], "A", "Geri bildirim düzeltmeye yansıtılır.", "Sorunlu yer düzeltilir, güçlü yer korunur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güçlü yön silinmiştir.", "C": "Eksik adım: düzeltme yoktur.", "D": "Aşırı genelleme: tüm metin gereksiz yere bırakılmıştır."}, beceri="süreci yönetme", mantik="K13 düzeltme", **V("V06")))
T1 = "Ali, \"Okulumuzun bahçesi\" konulu yazısını yazmadan önce bahçede gözlem yapmış, gördüklerini not almış ve notlarını önemine göre sıralamıştır."
S.append(Q("K", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Ali'nin yaptığı çalışmalar yazma sürecinin hangi aşamasıdır?</b>",
  ["Hazırlık ve planlama", "Taslak yazma", "Düzeltme", "Yayımlama"], "A", "Yazmadan önceki bilgi toplama ve düzenleme planlamadır.", "Gözlem, not ve sıralama.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: henüz yazmamıştır.", "C": "Sıra hatası: metin yoktur.", "D": "Sıra hatası: paylaşma yoktur."}, beceri="aşama tanıma", mantik="K1b hazırlık", sabit_sira=True, baglam=True))
T2 = "Kerem, taslağını yazarken her cümleden sonra durup kelimelerin yazımını sözlükten kontrol etmektedir. Bu yüzden düşüncelerinin akışını kaybetmekte ve bir saatte ancak bir paragraf yazabilmektedir."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T2 + "\n\n<b>Kerem'e verilecek en uygun öneri hangisidir?</b>",
  ["Taslakta önce düşüncelerini akıcı biçimde yazması, yazım denetimini gözden geçirme aşamasına bırakması", "Sözlük kullanmayı tamamen bırakıp yazım kurallarını önemsememesi", "Yazmadan önce bütün kelimelerin yazımını ezberlemesi, sonra taslağa başlaması", "Her paragrafı bitirince metni panoya asıp arkadaşlarının yorumunu beklemesi"], "A", "Her aşamanın odak noktası farklıdır.", "Taslakta akış, gözden geçirmede biçim önemlidir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: yazım önemlidir.", "C": "Doğru ama ilgisiz: uygulanamaz.", "D": "Sıra hatası: yayımlama sondadır."}, beceri="süreç yönetimi önerisi", mantik="K16 öneri", baglam=True))
T3 = "(I) Gülay, \"Dilimizin zenginliği\" konulu yazısı için önce aklına gelen kelimeleri bir kâğıda yazdı. (II) Sonra bu kelimeleri giriş, gelişme ve sonuç başlıkları altında topladı. (III) Taslağını yazdıktan sonra metni yüksek sesle okuyup anlamı bozuk cümleleri belirledi. (IV) Ardından ablasının önerileriyle bu cümleleri yeniden yazdı. (V) Son olarak metnini okul dergisine gönderdi."
S.append(Q("O", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerin hangisinde gözden geçirme aşaması anlatılmaktadır?</b>",
  ["III", "II", "IV", "V"], "A", "Gözden geçirme hataların belirlenmesidir.", "III'te sorunlu cümleler belirlenir; IV düzeltmedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: planlamadır.", "C": "Karıştırılan kavram: düzeltmedir.", "D": "Karıştırılan kavram: yayımlamadır."}, beceri="aşama belirleme", mantik="K2 gözden geçirme", sabit_sira=True))
S.append(Q("K", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Gülay'ın yazma sürecinde aşağıdakilerden hangisini yaptığı söylenemez?</b>",
  ["Taslağını yazmadan önce bir arkadaşının görüşünü almıştır.", "Planlama yapmıştır.", "Metnini düzeltmiştir.", "Metnini paylaşmıştır."], "A", "Metinde her aşamanın kanıtı aranır.", "Ablasının görüşü taslaktan sonra alınmıştır; plan II, düzeltme IV, paylaşım V.", "Doğru cevap A'dır.",
  {"B": "Metin yanlış okunmuş: II'de vardır.", "C": "Metin yanlış okunmuş: IV'te vardır.", "D": "Metin yanlış okunmuş: V'te vardır."}, beceri="olumsuz yargı", mantik="K4b metin olumsuz"))
T4 = "Taslak bir yazının ilk hâlidir; hatasız olması beklenmez. Yazar, taslakta düşüncelerini kâğıda dökmeye odaklanır. Metin, gözden geçirme ve düzeltme aşamalarında olgunlaşır."
S.append(Q("O", ["metin", "çıkarım"], "metin", T4 + "\n\n<b>Bu metinden aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
  ["Yazının son hâline birden fazla aşamadan geçerek ulaşılır.", "İyi yazarlar taslak yazmaz.", "Taslakta yapılan hatalar düzeltilemez.", "Gözden geçirme taslaktan önce yapılır."], "A", "Metin aşamalı olgunlaşmayı anlatır.", "Taslak, gözden geçirme, düzeltme.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: metne aykırıdır.", "C": "Ters ilişki: düzeltme vardır.", "D": "Sıra hatası: sonra yapılır."}, beceri="çıkarım", mantik="K5 çıkarım", sabit_sira=True))
T5 = "Mine, 20 dakikalık sınav yazısında 18 dakika boyunca taslak yazmış, metnini hiç okumadan teslim etmiştir. Öğretmeni, metinde çok sayıda yazım ve noktalama hatası olduğunu belirtmiştir."
S.append(Q("Z", ["metin", "bağlam", "neden-sonuç"], "metin", T5 + "\n\n<b>Mine'nin yaşadığı sorunun temel nedeni hangisidir?</b>",
  ["Süreyi aşamalara dengeli dağıtmayıp gözden geçirmeye zaman ayırmaması", "Konuyu bilmemesi", "Taslak yazmaya hiç zaman ayırmaması", "Metnini paylaşmaması"], "A", "Süre yönetimi süreç yönetiminin parçasıdır.", "Gözden geçirme yapılmadığı için hatalar kalmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: dayanaksızdır.", "C": "Ters ilişki: 18 dakika taslak yazmıştır.", "D": "Doğru ama ilgisiz: sorunla ilgisi yoktur."}, beceri="neden belirleme", mantik="K17 neden", baglam=True))
O = []
O.append(M("K", "resim", R + SR.strip(),
  [("a", "Kareleri yazma sürecindeki sırasına göre numaralarıyla yazınız.", "2 - 5 - 4 - 3 - 1", 6),
   ("b", "4. karedeki aşamanın yazara katkısını yazınız.", "Örnek: Başka bir okurun gözüyle anlaşılmayan ya da hatalı yerleri fark etmesini sağlar.", 6)],
  "a ve b doğru: 12 puan.", "a tam sıra 6; b 6.", "Sıra kurulamamış.", **W("V01")))
O.append(M("O", "resim", R + KL.strip(),
  [("a", "Listeye göre tamamlanmış ve tamamlanmamış maddeleri yazınız.", "Tamam: başlık, girinti, büyük harf · Eksik: noktalama (hatalı), yazım (denetlenmemiş)", 6),
   ("b", "Ayşe'nin bundan sonra izlemesi gereken iki adımı yazınız.", "Noktalamayı düzeltip yazımı sözlükle denetlemek; ardından temize çekmek", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her adım 3.", "Liste okunamamış.", **W("V03")))
O.append(M("O", "grafik", GR,
  [("a", "Zeynep'in planlama ile gözden geçirmeye ayırdığı toplam süreyi yazınız.", "20 dakika", 6),
   ("b", "Zeynep'in süre dağılımını değerlendirip bir öneri yazınız.", "Örnek: Dengelidir; temize çekme süresi kısa olduğundan gerekirse düzeltmeden 2-3 dakika aktarılabilir.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b değerlendirme 3, öneri 3.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + PY.strip(),
  [("a", "1 ve 2 numaralı paylaşma yollarının okur kitlesini karşılaştırınız.", "Pano: okuldaki okurlar · Blog: okul dışından da geniş okur, yorum yapılabilir", 5),
   ("b", "Sınıf dergisi için yazdığınız bir şiiri hangi yolla paylaşırdınız? Nedeniyle yazınız.", "Örnek: 4; şiirin ses ahengini dinleyiciler duyar.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b seçim 2, neden 4.", "Paylaşma yolları ayırt edilememiş.", **W("V04")))
O.append(M("Z", "metin", "\"Dilimizin zenginliği\" konulu bir yazı yazacağınızı düşününüz. Bu yazıyı hazırlarken yazma sürecini nasıl yöneteceğinizi anlatan bir metin yazınız. Metninizde planlama aşamasında ne yapacağınızı, taslağı nasıl yazacağınızı, gözden geçirmede neleri kontrol edeceğinizi, kimden geri bildirim alacağınızı, düzeltmeyi nasıl yapacağınızı ve yazınızı nerede paylaşacağınızı nedenleriyle açıklayınız. Metniniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Planlama 8; taslak 7; gözden geçirme ölçütleri 10; geri bildirim 7; düzeltme 8; paylaşma ve nedeni 5; en az 8 cümle 3; yazım-noktalama 5.", "Metin yazılmamış.",
  puan=53, beekenen=None) if False else M("Z", "metin", "\"Dilimizin zenginliği\" konulu bir yazı yazacağınızı düşününüz. Bu yazıyı hazırlarken yazma sürecini nasıl yöneteceğinizi anlatan bir metin yazınız. Metninizde planlama aşamasında ne yapacağınızı, taslağı nasıl yazacağınızı, gözden geçirmede neleri kontrol edeceğinizi, kimden geri bildirim alacağınızı, düzeltmeyi nasıl yapacağınızı ve yazınızı nerede paylaşacağınızı nedenleriyle açıklayınız. Metniniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Planlama 8; taslak 7; gözden geçirme ölçütleri 10; geri bildirim 7; düzeltme 8; paylaşma ve nedeni 5; en az 8 cümle 3; yazım-noktalama 5.", "Metin yazılmamış.",
  puan=53, beklenen="Planlama, taslak, gözden geçirme, geri bildirim, düzeltme ve paylaşma aşamalarını nedenleriyle açıklayan en az 8 cümlelik metin.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y1", "Yazma Sürecini Yönetme", S, O, kok)
