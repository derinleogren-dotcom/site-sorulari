"""6 · T.D.6.19 · Dinlediğinden/izlediğinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.19"; MET = "Dinlediğinden/izlediğinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · dinlediğinden söz varlığını geliştirme"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.19/"
ETIKETLI = {"V04": None, "V05": None}
TARIF = {
 "V01": "Televizyonda: salonda dede anlatıyor; Can ve Defne öne eğilmiş, gözleri dedede; masada ters çevrilmiş telefon.",
 "V02": "Televizyonda: Zeynep pencerenin önünde dışarı bakıyor; yolun ucundan yaklaşan araba; yerde hediye kutusu.",
 "V03": "Televizyonda: Can kürsüde konuşuyor, konuşma balonunda birbirine dolanmış ip; salonda dinleyen arkadaşları.",
 "V04": "İki numaralı panel: 1'de Emre diş hekimi kapısının önünde annesinin yanında geriye doğru eğik duruyor; 2'de Emre koltukta gülümsüyor, elinde diş fırçası.",
 "V05": "Üç numaralı kare: 1 cama vuran yağmur damlaları; 2 buhar çıkan, kaynayan çaydanlık; 3 rüzgârda savrulan yapraklar arasında yürüyen Ali.",
 "V06": "Televizyonda: karanlık apartman sahanlığında Defne'nin annesi mum uzatıyor, yaşlı komşu kadın çorba kâsesi uzatıyor.",
 "G01": "Sütun grafik: 6-F sınıfının bir belgeselden not aldığı yeni sözler: deyim 8, ikileme 6, atasözü 5, terim 3.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D19_G01.png", ["Deyim", "İkileme", "Atasözü", "Terim"], [8, 6, 5, 3], "Belgeselden not alınan yeni sözler", 10, "Söz sayısı")
R = "Görseli inceleyiniz.\n\n"
D1 = "İzlenen filmde dede bir masal anlatmaktadır. Can ve Defne öne eğilmiş, gözlerini dededen ayırmadan dinlemektedir; telefonları masada ters çevrilmiştir. Anlatıcı şöyle der: \"Çocuklar dedelerinin her sözüne ---- .\"\n\n"
D2 = "İzlenen filmde Zeynep pencerenin önünde durmakta, yolun ucundan yaklaşan arabaya bakmaktadır; yerde bir hediye kutusu vardır. Anlatıcı şöyle der: \"Zeynep, yurt dışından gelecek ablasını ---- .\"\n\n"
D3 = "İzlenen filmde Can okul töreninde kürsüde konuşmaktadır. Konuşma balonunda birbirine dolanmış bir ip çizilmiştir. Anlatıcı şöyle der: \"Heyecandan Can'ın dili dolaştı.\"\n\n"
D4 = "Filmde 1. panelde Emre diş hekiminin kapısında annesinin yanında gövdesi geriye doğru eğik durmaktadır; 2. panelde koltukta gülümsemekte, elinde hediye diş fırçası vardır. Anlatıcı şöyle der: \"Emre'nin ayakları geri geri gidiyordu; ama içeri girince korkacak bir şey olmadığını gördü.\"\n\n"
D5 = "Kısa filmin üç karesinde sırasıyla cama vuran yağmur damlaları, buhar çıkararak kaynayan çaydanlık ve rüzgârda savrulan yapraklar arasında yürüyen Ali görülmektedir. Anlatıcı şöyle der: \"Yağmur cama tıp tıp vuruyordu. Mutfakta çaydanlık fokur fokur kaynıyordu. Dışarıda Ali, hışır hışır savrulan yaprakların arasında yürüyordu.\"\n\n"
D6 = "Filmde kışın elektriklerin kesildiği bir apartmanda Defne'nin annesi yaşlı komşusuna mum uzatmakta, komşu da ona sıcak çorba vermektedir. Film şu sözle biter: \"Komşu komşunun külüne muhtaçtır.\"\n\n"
G1 = "Grafikte, 6-F sınıfının izlediği bir belgeselden okuma defterine not aldığı yeni sözlerin türlere göre sayısı verilmiştir."
S = []
S.append(Q("K", ["görselli", "deyim", "boşluk"], "resim", R + D1 + "<b>Anlatıcının cümlesinde boş bırakılan yere görsele en uygun deyim hangisidir?</b>",
  ["kulak verdi", "kulak ardı etti", "kulağına küpe takmadı", "kulak misafiri oldu"], "A", "Deyim görseldeki duruma uymalıdır.", "Çocuklar dikkatle dinlemektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önemsememektir.", "C": "Ters ilişki: ders almamaktır.", "D": "Karıştırılan kavram: istemeden duymaktır."}, beceri="görsel-deyim", mantik="K8 boşluk", **V("V01")))
S.append(Q("O", ["görselli", "deyim", "ipucu"], "resim", R + D1 + "<b>Görseldeki hangi ayrıntı, çocukların dinlemeye tüm dikkatlerini verdiklerini en açık biçimde gösterir?</b>",
  ["Öne eğilmeleri ve telefonlarını ters çevirmeleri", "Odada kitaplık bulunması", "Dedenin şapka takması", "Pencerenin açık olması"], "A", "Deyimin anlamı görsel ipuçlarıyla desteklenir.", "Öne eğilme ilgiyi, ters telefon dikkat dağıtıcıdan uzaklaşmayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ortam ayrıntısıdır.", "C": "Doğru ama ilgisiz: kişi ayrıntısıdır.", "D": "Doğru ama ilgisiz: ortam ayrıntısıdır."}, beceri="deyimi destekleyen ipucu", mantik="K4c görsel ipucu", **V("V01")))
S.append(Q("O", ["görselli", "deyim", "boşluk"], "resim", R + D2 + "<b>Boş bırakılan yere getirilebilecek ve Zeynep'in durumunu en iyi anlatan deyim hangisidir?</b>",
  ["dört gözle bekliyordu", "gözden çıkarmıştı", "göz ardı ediyordu", "gözüne kestirmişti"], "A", "Deyim, durum ve duyguya uymalıdır.", "Pencereden bakma ve hediye, özlemle beklemeyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: vazgeçmektir.", "C": "Ters ilişki: önemsememektir.", "D": "Karıştırılan kavram: bir şeyi yapmaya karar vermektir."}, beceri="durum-deyim", mantik="K2 belirleme", **V("V02")))
S.append(Q("Z", ["görselli", "deyim", "anlam"], "resim", R + D2 + "<b>\"Dört gözle beklemek\" deyiminin anlamı hangisidir?</b>",
  ["Birini ya da bir şeyi büyük bir özlem ve sabırsızlıkla beklemek", "Gözlük takarak beklemek", "Bir şeyi umursamadan beklemek", "Dört kişiyle birlikte beklemek"], "A", "Deyim mecaz anlamıyla yorumlanır.", "Zeynep'in pencere başındaki bekleyişi özlemi ve sabırsızlığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam çağrışımıdır.", "C": "Ters ilişki: istekle beklemektedir.", "D": "Karıştırılan kavram: gerçek anlam çağrışımıdır."}, beceri="deyim anlamı", mantik="K11 kavram", **V("V02")))
S.append(Q("K", ["görselli", "deyim", "görsel"], "resim", R + D3 + "<b>Konuşma balonundaki dolanmış ip, \"dili dolaşmak\" deyiminin hangi anlamını görselleştirmektedir?</b>",
  ["Heyecan ya da telaştan sözcükleri düzgün söyleyememek", "Çok uzun konuşmak", "Yabancı dilde konuşmak", "Sessizce konuşmak"], "A", "Deyimin anlamı görsel simgeyle anlatılabilir.", "Dolanmış ip, birbirine karışan sözcükleri simgeler.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreyle ilgisizdir.", "C": "Doğru ama ilgisiz: dille ilgisizdir.", "D": "Doğru ama ilgisiz: ses düzeyiyle ilgisizdir."}, beceri="deyim-simge", mantik="K4 çıkarım", **V("V03")))
S.append(Q("Z", ["görselli", "deyim", "olumsuz"], "resim", R + D3 + "<b>Aşağıdaki cümlelerin hangisinde \"dil\" sözcüğüyle kurulan deyim, Can'ın durumunu anlatmak için <u>kullanılamaz</u>?</b>",
  ["Can, arkadaşlarına karşı dilini tuttu.", "Can, heyecandan kekeleyip dilinin döndüğünce konuştu.", "Can'ın dili dolaştı, ne diyeceğini şaşırdı.", "Can, telaşla konuşurken dili sürçtü."], "A", "Deyimin anlamı duruma uymalıdır.", "\"Dilini tutmak\" susmak, söylememek anlamındadır; Can konuşmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: duruma uygundur.", "C": "Ters ilişki: duruma uygundur.", "D": "Ters ilişki: duruma uygundur."}, beceri="uygun olmayan deyim", mantik="K3 olumsuz", **V("V03")))
S.append(Q("O", ["görselli", "deyim", "değişim"], "resim", R + D4 + "<b>Panellere göre Emre'nin duygusundaki değişim hangisidir?</b>",
  ["Korku ve isteksizlikten rahatlama ve sevince", "Sevinçten korkuya", "Öfkeden üzüntüye", "Merak ve heyecandan sıkıntıya"], "A", "Deyim ve görseller birlikte duygu değişimini gösterir.", "\"Ayakları geri geri gitmek\" isteksizliği, 2. paneldeki gülümseme sevinci gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: değişim terstir.", "C": "Doğru ama ilgisiz: öfke yoktur.", "D": "Ters ilişki: sonunda sıkıntı yoktur."}, beceri="duygu değişimi", mantik="Tip2 karşılaştırma", **V("V04")))
S.append(Q("K", ["görselli", "deyim", "üretme"], "resim", R + D4 + "<b>\"Ayakları geri geri gitmek\" deyimini doğru anlamda kullanan cümle hangisidir?</b>",
  ["Karanlık bodruma inerken ayaklarım geri geri gidiyordu.", "Geri vitese takınca araba geri geri gitti.", "Yengeçler kumda geri geri gidiyordu.", "Dans ederken iki adım geri geri gittim."], "A", "Deyim mecaz anlamıyla kullanılmalıdır.", "A'da istememe, çekinme anlamı vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlamdır.", "C": "Karıştırılan kavram: gerçek anlamdır.", "D": "Karıştırılan kavram: gerçek anlamdır."}, beceri="deyimi kullanma", mantik="K13 içerik üretme", **V("V04")))
S.append(Q("Z", ["görselli", "ikileme", "eşleştirme"], "resim", R + D5 + "<b>Karelerdeki sesler ile anlatıcının kullandığı ikilemeler sırasıyla nasıl eşleşir?</b>",
  ["1-tıp tıp, 2-fokur fokur, 3-hışır hışır", "1-fokur fokur, 2-tıp tıp, 3-hışır hışır", "1-hışır hışır, 2-fokur fokur, 3-tıp tıp", "1-tıp tıp, 2-hışır hışır, 3-fokur fokur"], "A", "Ses yansımalı ikilemeler sesin kaynağıyla eşleşir.", "Yağmur tıp tıp, çaydanlık fokur fokur, yaprak hışır hışır ses verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1 ve 2 yer değiştirmiştir.", "C": "Karıştırılan kavram: 1 ve 3 yer değiştirmiştir.", "D": "Karıştırılan kavram: 2 ve 3 yer değiştirmiştir."}, beceri="ses-ikileme eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "ikileme", "tür"], "resim", R + D5 + "<b>Anlatıcının kullandığı üç ikilemenin ortak özelliği hangisidir?</b>",
  ["Doğadaki seslerin yansımasıyla oluşmuş olmaları", "Zıt anlamlı sözcüklerden oluşmaları", "Biri anlamlı biri anlamsız iki sözcükten oluşmaları", "Eş anlamlı iki farklı sözcükten oluşmaları"], "A", "İkilemeler oluşum biçimine göre sınıflandırılır.", "Tıp, fokur, hışır sözcükleri seslerin yansımasıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: \"az çok\" türüdür.", "C": "Karıştırılan kavram: \"çay may\" türüdür.", "D": "Karıştırılan kavram: \"eş dost\" türüdür."}, beceri="ikileme türü", mantik="K5 sınıflama", **V("V05")))
S.append(Q("K", ["görselli", "atasözü", "anlam"], "resim", R + D6 + "<b>Filmin sonundaki atasözü, görüntüdeki durumla birlikte düşünüldüğünde hangi anlamı taşır?</b>",
  ["Komşular her an birbirinin yardımına ihtiyaç duyabilir; bu yüzden iyi ilişkiler kurmalıdır.", "Kışın sobanın küllerini komşuya vermek gerekir.", "Elektrik kesintisinde mum yakmak gerekir.", "Komşular birbirine yemek götürmemelidir."], "A", "Atasözü, durumla birlikte mecaz anlamıyla yorumlanır.", "Anne mum, komşu çorba vererek birbirlerine yardım etmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam çağrışımıdır.", "C": "Eksik adım: yalnızca görüntüye dayanır.", "D": "Ters ilişki: yardımlaşma vardır."}, beceri="atasözü anlamı", mantik="K6 durum-anlam", **V("V06")))
S.append(Q("O", ["görselli", "atasözü", "öncüllü"], "resim", R + D6 + "I. Görüntüdeki karşılıklı yardımlaşma atasözünün anlamını desteklemektedir.\nII. Atasözündeki \"kül\" sözcüğü, en küçük ve değersiz görünen şeyi anlatmaktadır.\nIII. Atasözü, komşuların birbirinden uzak durması gerektiğini anlatmaktadır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Atasözünün anlamı ve görüntüyle ilişkisi değerlendirilir.", "Yardımlaşma (I) ve \"kül\"ün en değersiz şeyi anlatması (II) doğrudur; III terstir.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlıştır.", "D": "Ters ilişki: III yanlıştır."}, beceri="atasözünü değerlendirme", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
S.append(Q("Z", ["grafikli", "söz varlığı", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre sınıfın en çok not aldığı söz türü hangisidir?</b>",
  ["Deyim", "İkileme", "Atasözü", "Terim"], "A", "En uzun sütun okunur.", "Deyim 8'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 6'dır.", "C": "Grafik okuma hatası: 5'tir.", "D": "Ters ilişki: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", sabit_sira=True, **V("G01")))
S.append(Q("K", ["grafikli", "söz varlığı", "hesap"], "grafik", G1 + "\n\n<b>Sınıfın not aldığı deyim ve atasözlerinin toplamı, ikileme ve terimlerin toplamından kaç fazladır?</b>",
  ["4", "13", "9", "2"], "A", "Gruplar toplanıp karşılaştırılır.", "8 + 5 = 13; 6 + 3 = 9; fark 4.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ilk grubun toplamıdır.", "C": "Karıştırılan kavram: ikinci grubun toplamıdır.", "D": "İşlem hatası: yanlış gruplanmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo programında sunucu şöyle der: \"Bugün dilimizdeki 'el' sözcüğüyle kurulan deyimleri konuşacağız. Örneğin bir işe yardım etmek 'el uzatmak', bir işi bırakmak 'el çekmek', çok beceriklilik 'eli çabuk olmak' ile anlatılır.\"\n\n<b>Bu programı dinleyen bir öğrencinin söz varlığını geliştirmek için yapabileceği en etkili çalışma hangisidir?</b>",
  ["Öğrendiği deyimleri anlamlarıyla birlikte defterine yazmak, her birini kendi kurduğu bir cümlede kullanmak ve günlük konuşmalarında bu deyimlere yer vermek", "Programda geçen deyimleri ezberlemek ama anlamlarını öğrenmeye gerek duymamak ve hiçbir cümlede kullanmamak", "Programı dinledikten sonra 'el' sözcüğünün kaç harften oluştuğunu sayıp defterine yazmak", "Yalnızca 'el' sözcüğünün gerçek anlamını sözlükten bulmak ve deyimleri önemsememek"], "A", "Söz varlığı; öğrenme, kaydetme ve kullanmayla gelişir.", "A seçeneği deyimleri anlamıyla öğrenip kullanmayı içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: anlam ve kullanım yoktur.", "C": "Doğru ama ilgisiz: söz varlığına katkısı yoktur.", "D": "Eksik adım: deyimler göz ardı edilmiştir."}, beceri="söz varlığı stratejisi", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "ikileme", "ayırt etme"], "metin", "Dinlenen bir masaldan alınan sözler:\nI. Yavaş yavaş\nII. Şırıl şırıl\nIII. Eğri büğrü\nIV. Kitap defter\n\n<b>Numaralanmış ikilemelerden hangisi ses yansımalı sözcüklerden oluşmuştur?</b>",
  ["II", "I", "III", "IV"], "A", "Ses yansımalı ikilemede sözcük bir sesi taklit eder.", "Şırıl şırıl suyun sesini yansıtır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: aynı sözcüğün tekrarıdır.", "C": "Karıştırılan kavram: biri anlamsızdır.", "D": "Karıştırılan kavram: yakın anlamlı sözcüklerdir."}, beceri="ikileme türünü ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("K", ["metin", "bağlam", "anlam"], "metin", "Dinlenen bir hikâyede şu cümle geçer: \"Annesi, Elif'in odasını toplamadığını görünce 'Bu iş böyle olmaz, ya toplarsın ya da bu akşam parka gitmek yok.' dedi; Elif de çaresiz, işi oluruna bıraktı.\"\n\n<b>Bu cümlede altı çizili olmayan \"oluruna bırakmak\" deyiminin anlamı bağlama göre hangisidir?</b>",
  ["Bir şeyin olacağı gibi olmasını beklemek, karışmamak", "Bir işi hemen bitirmek", "Bir şeyi yerine koymak", "Birine yardım etmek"], "A", "Deyimin anlamı bağlamdan çıkarılır.", "Elif çaresiz kalıp duruma müdahale etmemiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: işi yapmamıştır.", "C": "Doğru ama ilgisiz: bağlamda yoktur.", "D": "Doğru ama ilgisiz: bağlamda yoktur."}, beceri="bağlamdan deyim anlamı", mantik="K7 uygulama", baglam=True))
S.append(Q("O", ["metin", "atasözü", "eşleştirme"], "metin", "I. Bir film izleyen Ali, kardeşine kızıp sonra pişman olan kahramanı gördü.   a) Damlaya damlaya göl olur.\nII. Bir belgeselde, her gün biraz para biriktirerek okul kuran yaşlı bir kadın anlatıldı.   b) Öfkeyle kalkan zararla oturur.\nIII. Bir masalda tembel karınca kışın aç kaldı.   c) Sakla samanı, gelir zamanı.\n\n<b>Dinlenen/izlenen durumlar en uygun atasözleriyle eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"], "A", "Atasözü, durumun anlamıyla eşleştirilir.", "Öfke-pişmanlık b, birikim a, kış hazırlığı c ile ilgilidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: anlamlar karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="durum-atasözü", mantik="K9 eşleştirme", sabit_sira=True))
S.append(Q("Z", ["metin", "söz varlığı", "kavram"], "metin", "<b>Dinlediği ya da izlediği metinlerden yeni deyim, atasözü ve ikilemeler öğrenmek bir öğrenciye en çok hangi yönden katkı sağlar?</b>",
  ["Duygu ve düşüncelerini daha zengin, etkili ve doğru ifade etmesine", "Metinleri daha hızlı bitirmesine", "Yalnızca sınavlarda yüksek not almasına", "Yabancı dil öğrenmesine"], "A", "Söz varlığı, anlatım gücünü artırır.", "Deyim ve atasözleri anlatıma zenginlik katar.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: hızla ilgisizdir.", "C": "Eksik adım: katkıyı daraltır.", "D": "Doğru ama ilgisiz: Türkçe söz varlığıdır."}, beceri="söz varlığının katkısı", mantik="K6b katkı"))
S.append(Q("K", ["metin", "deyim", "değerlendirme"], "metin", "Bir öğrenci, dinlediği belgeselde öğrendiği \"göz atmak\" deyimini şu cümlede kullanmıştır: \"Sınavdan önce notlarıma şöyle bir göz attım.\"\n\n<b>Öğrencinin deyimi kullanmasıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Doğrudur; deyim \"kısaca bakmak, gözden geçirmek\" anlamında yerinde kullanılmıştır.", "Yanlıştır; deyim \"göze bir şey atmak\" anlamındadır.", "Yanlıştır; deyim yalnızca kitaplar için kullanılır.", "Doğrudur; çünkü cümlede \"sınav\" sözcüğü vardır."], "A", "Deyim kullanımı anlam-bağlam uyumuyla değerlendirilir.", "Sınavdan önce notlara kısaca bakmak deyimin anlamına uyar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlam çağrışımıdır.", "C": "Aşırı genelleme: her şey için kullanılır.", "D": "Doğru ama ilgisiz: gerekçe yanlıştır."}, beceri="deyim kullanımını değerlendirme", mantik="K13b değerlendirme", baglam=True))
O = []
O.append(M("K", "resim", R + D2.strip(),
  [("a", "Boşluğa uygun deyimi ve anlamını yazınız.", "Dört gözle beklemek: büyük bir özlem ve sabırsızlıkla beklemek", 6),
   ("b", "Bu deyimi kendi yaşamınızdan bir durumu anlatan cümlede kullanınız.", "Örnek: Yaz tatilini dört gözle bekliyorum.", 6)],
  "a ve b doğru: 12 puan.", "a'da deyim 3, anlam 3; b 6 puan.", "Deyim belirlenememiş.", **W("V02")))
O.append(M("O", "resim", R + D5.strip(),
  [("a", "Anlatıcının kullandığı ikilemeleri ve hangi sesi yansıttıklarını yazınız.", "Tıp tıp: yağmur · Fokur fokur: kaynayan su · Hışır hışır: yapraklar", 6),
   ("b", "Farklı bir sesi yansıtan bir ikilemeyle bir cümle yazınız.", "Örnek: Dere şırıl şırıl akıyordu.", 6)],
  "a ve b doğru: 12 puan.", "a'da her ikileme 2; b 6 puan.", "İkilemeler belirlenememiş.", **W("V05")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az not alınan söz türlerini sayılarıyla yazınız.", "En çok: Deyim (8) · En az: Terim (3)", 6),
   ("b", "Belgeselden öğrenilen yeni sözleri kalıcı hâle getirmek için bir öneri yazınız.", "Örnek: Öğrenilen sözlerle her gün birkaç cümle kurmak ve konuşmada kullanmak.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + D6.strip(),
  [("a", "Atasözünün anlamını kendi cümlelerinizle yazınız.", "Komşular en küçük şeyde bile birbirine muhtaç olabilir; bu yüzden iyi geçinmeli ve yardımlaşmalıdır.", 5),
   ("b", "Atasözünü destekleyen bir yaşam örneği yazınız.", "Örnek: Kar yağdığında komşumuz arabamızı itmemize yardım etti.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Anlam açıklanamamış.", **W("V06")))
O.append(M("Z", "metin", "Son izlediğiniz bir film, dizi ya da belgeselde duyduğunuz en az bir deyim, bir atasözü ve bir ikilemeyi düşününüz. Bu sözleri kullanarak bir olay anlatan kısa bir hikâye yazınız. Hikâyenizde sözlerin altını çiziniz; hikâyenin sonunda her birinin anlamını ve hangi içerikte duyduğunuzu açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Olay örgüsü 8; deyimin doğru kullanımı 8; atasözünün doğru kullanımı 8; ikilemenin doğru kullanımı 6; anlam açıklamaları 12; en az 8 cümle 4; yazım-noktalama 7.", "Hikâye yazılmamış.",
  puan=53, beklenen="Dinlenen/izlenen içerikten öğrenilen bir deyim, bir atasözü ve bir ikilemeyi doğru kullanan ve anlamlarını açıklayan en az 8 cümlelik hikâye.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D19", "Dinlediğinden Söz Varlığını Geliştirme", S, O, kok)
