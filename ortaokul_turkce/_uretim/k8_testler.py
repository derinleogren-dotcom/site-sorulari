"""T.K.5.8 · Konuşmasında sesini uygun şekilde kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.8"; MET = "Konuşmasında sesini uygun şekilde kullanabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · sesi uygun kullanma"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.8/"
ETIKETLI = {"V01": None, "V02": None, "V03": None}
TARIF = {
 "V01": "İki panel: 1. panelde kütüphanede iki kız yakın durup fısıldaşıyor; 2. panelde okul bahçesinde Can uzaktaki birine el uzatıp sesleniyor, sesi dalgalarla gösterilmiş.",
 "V02": "Üç panel: Ali ve yanında beş kutulu ses çubuğu; 1. panelde 1 kutu dolu (yeşil), 2. panelde 3 kutu dolu (yeşil, yeşil, sarı), 3. panelde 5 kutu dolu (yeşilden kırmızıya).",
 "V03": "İki panel: 1. panelde Emre'nin konuşma balonunda sık, sıkışık satırlar ve yanında tavşan; 2. panelde aralıklı, düzenli satırlar ve yeşil tik.",
 "V04": "Okul tiyatro salonu sahnesinde mikrofon ayağı önünde Can; ses dalgaları en arka sıradaki öğrencilere kadar uzanıyor.",
 "V05": "Sınıfta tahtanın önünde Elif kısık sesle konuşuyor; arka sırada Ali elini kulağına götürmüş, başının üstünde soru işareti.",
 "V06": "Oturma odasında dede masal anlatıyor; ağzından inişli çıkışlı sarı bir ses dalgası çıkıyor; Defne ve Can dinliyor.",
 "V07": "Sütun grafik: ortamlara göre ses düzeyi (desibel): fısıltı 30, sohbet 50, sınıfta konuşma 60, teneffüste bağırma 85; 70 desibelde kesikli bir sınır çizgisi.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
R = "Resmi inceleyiniz.\n\n"
G1 = "Grafikte bazı ortamlarda ölçülen ses düzeyleri desibel olarak verilmiştir. Kesikli çizgi (70 desibel), kulağı rahatsız etmeye başlayan sınırı göstermektedir."
S = []
S.append(Q("K", ["görselli", "metin", "ortam"], "resim", R + "<b>Resimdeki iki durum birlikte düşünüldüğünde hangi sonuca ulaşılır?</b>",
  ["Sesin şiddeti, bulunulan ortama ve dinleyicinin uzaklığına göre ayarlanmalıdır.", "Her ortamda aynı ses şiddetiyle konuşulmalıdır.", "Kütüphanede de bahçede de bağırarak konuşulmalıdır.", "Uzaktaki birine seslenirken fısıldamak gerekir."], "A", "Ses, ortama ve dinleyiciye göre ayarlanır.", "Kütüphanede fısıldanıyor, bahçede uzaktaki kişiye yüksek sesle sesleniliyor.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: ortam farkı yok sayılmıştır.", "C": "Ters ilişki: kütüphanede sessiz olunur.", "D": "Ters ilişki: uzaktaki kişi fısıltıyı duymaz."}, beceri="ortama uygun ses", mantik="K4 çıkarım", **V("V01")))
S.append(Q("O", ["görselli", "metin", "gerekçe"], "resim", R + "<b>1. paneldeki öğrencilerin fısıldaşmasının en önemli nedeni hangisidir?</b>",
  ["Kütüphanede çalışan diğer kişileri rahatsız etmemek", "Birbirlerine kızgın olmaları", "Seslerinin kısılmış olması", "Kitapların sesi duymasını engellemek"], "A", "Kütüphane sessiz çalışılan bir ortamdır.", "Rafların ve çalışma masalarının olduğu bir kütüphanedirler.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: resimde ipucu yoktur.", "C": "Doğru ama ilgisiz: resimde ipucu yoktur.", "D": "Karıştırılan kavram: mantıksızdır."}, beceri="ortamın kuralı", mantik="K6 neden", **V("V01")))
S.append(Q("K", ["görselli", "metin", "ses şiddeti"], "resim", R + "Ali; kalabalık olmayan bir sınıfta arkadaşlarına kısa bir sunum yapacak.\n\n<b>Ali'nin bu durumda kullanması gereken ses şiddeti hangi paneldeki gibidir?</b>",
  ["2. panel", "1. panel", "3. panel", "Hiçbiri; ses şiddeti önemsizdir."], "A", "Sınıfta herkesin rahatça duyabileceği orta düzeyde ses kullanılır.", "2. panelde ses çubuğu orta düzeydedir (3/5).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: çok kısıktır, arkadaşları duymaz.", "C": "Aşırı genelleme: bağırmaya yakındır.", "D": "Ters ilişki: ses şiddeti önemlidir."}, beceri="ses şiddeti seçimi", mantik="K4c görsel ipucu", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", R + "I. Annesine kulağına bir sır söylemek\nII. Sınıf arkadaşlarına bir kitabı tanıtmak\nIII. Maç sırasında sahanın öbür ucundaki takım arkadaşına seslenmek\n\n<b>Durumlar ile panellerdeki ses şiddetinin doğru eşleştirilmesi hangisidir?</b>",
  ["I: 1. panel · II: 2. panel · III: 3. panel", "I: 2. panel · II: 1. panel · III: 3. panel", "I: 1. panel · II: 3. panel · III: 2. panel", "I: 3. panel · II: 2. panel · III: 1. panel"], "A", "Ses şiddeti dinleyicinin uzaklığı ve ortama göre artar ya da azalır.", "Sır en kısık, sınıf orta, uzaktaki arkadaş en yüksek sesi gerektirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Ters ilişki: sıra tersine çevrilmiştir."}, beceri="durum-ses eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "metin", "hız"], "resim", R + "<b>Panellere göre Emre'nin konuşmasıyla ilgili hangisi söylenebilir?</b>",
  ["1. panelde çok hızlı konuştuğu için anlaşılması zordur; 2. paneldeki gibi uygun hızda konuşması doğrudur.", "1. paneldeki hızlı konuşma her zaman daha etkilidir.", "2. panelde çok yavaş konuştuğu için konuşması yanlıştır.", "Konuşma hızının anlaşılmaya hiçbir etkisi yoktur."], "A", "Konuşma hızı dinleyicinin anlayabileceği düzeyde olmalıdır.", "Tavşan ve sıkışık satırlar hızı; tik ve aralıklı satırlar uygun hızı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hızlı konuşma anlaşılmayı zorlaştırır.", "C": "Ters ilişki: tik doğruyu gösterir.", "D": "Ters ilişki: hız önemlidir."}, beceri="konuşma hızı", mantik="K4b ipucu", **V("V03")))
S.append(Q("K", ["görselli", "metin", "sembol"], "resim", R + "<b>1. paneldeki tavşan resmi neyi anlatmak için kullanılmıştır?</b>",
  ["Emre'nin çok hızlı konuştuğunu", "Emre'nin tavşanlar hakkında konuştuğunu", "Emre'nin çok yavaş konuştuğunu", "Emre'nin sesinin çok kısık olduğunu"], "A", "Tavşan hızın simgesidir.", "Tavşan sıkışık satırların yanındadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sembol gerçek konu sanılmıştır.", "C": "Ters ilişki: yavaşlık kaplumbağayla anlatılır.", "D": "Karıştırılan kavram: hız değil şiddettir."}, beceri="görsel sembol", mantik="K11 kavram", **V("V03")))
S.append(Q("O", ["görselli", "metin", "mikrofon"], "resim", R + "<b>Can'ın büyük salonda mikrofon kullanmasının amacı hangisidir?</b>",
  ["Sesinin en arka sıradakilere de ulaşmasını sağlamak", "Bağırarak konuşmasını kolaylaştırmak", "Konuşmasını daha kısa sürede bitirmek", "Ön sıradakilerin onu duymasını engellemek"], "A", "Büyük salonlarda ses mikrofonla herkese ulaştırılır.", "Ses dalgaları en arka sıraya kadar uzanır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: mikrofon bağırmayı gereksiz kılar.", "C": "Doğru ama ilgisiz: süreyle ilgisi yoktur.", "D": "Ters ilişki: herkes duymalıdır."}, beceri="araçla ses", mantik="K2 belirleme", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Can'ın mikrofonla konuşurken yapması <u>uygun olmayan</u> davranış hangisidir?</b>",
  ["Mikrofona ağzını dayayarak bağırmak", "Mikrofonla ağzı arasında bir karış kadar mesafe bırakmak", "Konuşmadan önce derin bir nefes almak", "Sözcükleri açık ve anlaşılır biçimde söylemek"], "A", "Mikrofonda bağırmak sesi bozar, dinleyiciyi rahatsız eder.", "Mikrofon sesi zaten yükseltir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="mikrofon kullanımı", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["görselli", "metin", "sorun-çözüm"], "resim", R + "<b>Elif'in yaşadığı sorunu çözmek için en uygun öneri hangisidir?</b>",
  ["Derin nefes alıp sesini arka sıradakilerin duyabileceği kadar yükseltmesi", "Konuşmasını daha da kısık sesle sürdürmesi", "Arkadaşlarına sırtını dönerek tahtaya doğru konuşması", "Konuşmasını hızlandırıp çabucak bitirmesi"], "A", "Sesin şiddeti, en uzaktaki dinleyicinin duyacağı biçimde ayarlanır.", "Ali elini kulağına götürmüş, soru işareti duyamadığını gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorun büyür.", "C": "Ters ilişki: ses dinleyiciden uzaklaşır.", "D": "Eksik adım: hızlanmak anlaşılmayı da zorlaştırır."}, beceri="sorun çözme", mantik="K7 uygulama", **V("V05")))
S.append(Q("K", ["görselli", "metin", "dinleyici tepkisi"], "resim", R + "<b>Ali'nin davranışı Elif'e hangi bilgiyi vermektedir?</b>",
  ["Sesinin arka sıralara yeterince ulaşmadığını", "Konuşmasının çok uzun sürdüğünü", "Konuşmasının çok ilgi çekici olduğunu", "Ali'nin konuşma sırası istediğini"], "A", "Dinleyicinin beden dili konuşmacıya geri bildirim verir.", "El kulağa götürülmüş ve soru işareti vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreyle ilgili ipucu yoktur.", "C": "Ters ilişki: Ali duyamamaktadır.", "D": "Karıştırılan kavram: el kaldırma ile karıştırılmıştır."}, beceri="geri bildirimi anlama", mantik="K8 geri bildirim", **V("V05")))
S.append(Q("O", ["görselli", "metin", "tonlama"], "resim", R + "<b>Dedenin masal anlatırken ses dalgasının inişli çıkışlı olması neyi gösterir?</b>",
  ["Olaylara ve duygulara göre sesinin tonunu değiştirdiğini", "Masalı tek düze bir sesle anlattığını", "Masalı yazılı metinden okuduğunu", "Sesinin giderek kısıldığını"], "A", "Tonlama, anlatıma canlılık katar.", "Dalga inip çıkar; ses tonu değişmektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tek düze ses düz çizgidir.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Grafik okuma hatası: dalga küçülmemektedir."}, beceri="ses tonu", mantik="K12b şema", **V("V06")))
S.append(Q("Z", ["görselli", "metin", "uygulama"], "resim", R + "Dede, masalda kurdun kuzuyu korkuttuğu bölüme geldi.\n\n<b>Dedenin bu bölümü anlatırken sesini kullanma biçimi en uygun hangisidir?</b>",
  ["Kurdun sözlerini kalın ve tok, kuzunun sözlerini ince ve titrek bir sesle söylemek", "Tüm karakterlerin sözlerini aynı tonla, hızlıca okumak", "Bu bölümü sesini hiç değiştirmeden fısıldayarak anlatmak", "Korkutucu bölümü atlayıp masalın sonuna geçmek"], "A", "Karakterlere göre ses tonu değiştirmek anlatımı canlandırır.", "Kurt ile kuzunun duyguları farklıdır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tonlama yoktur.", "C": "Eksik adım: canlandırma yoktur.", "D": "Doğru ama ilgisiz: ses kullanımıyla ilgisi yoktur."}, beceri="karaktere göre ses", mantik="K13 içerik üretme", **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre kulağı rahatsız etmeye başlayan sınırı aşan ortam hangisidir?</b>",
  ["Teneffüste bağırma", "Sınıfta konuşma", "Sohbet", "Fısıltı"], "A", "Kesikli çizginin üstündeki sütun sınırı aşar.", "Yalnız 85 desibel 70'in üstündedir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 60 < 70'tir.", "C": "Grafik okuma hatası: 50 < 70'tir.", "D": "Ters ilişki: en düşük düzeydir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V07")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Teneffüste bağırma, rahatsızlık sınırını kaç desibel aşmaktadır?</b>",
  ["15", "25", "35", "10"], "A", "Değer ile sınır arasındaki fark alınır.", "85 - 70 = 15", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bağırma ile sınıfta konuşma farkıdır.", "C": "Karıştırılan kavram: bağırma ile sohbet farkıdır.", "D": "Karıştırılan kavram: sınır ile sınıfta konuşma farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V07")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Sınıfta konuşma, sohbetten 10 desibel daha yüksektir.\nII. Fısıltı, rahatsızlık sınırının yarısından azdır.\nIII. Sınıfta konuşma rahatsızlık sınırını aşmaktadır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "60 - 50 = 10 (I doğru). 70'in yarısı 35; 30 < 35 (II doğru). 60 < 70 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V07")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Defne, okul törenine katılan yaklaşık iki yüz kişinin önünde, mikrofon olmadan kısa bir şiir okuyacak.\n\n<b>Defne'nin sesini kullanma planlarından hangisi en uygundur?</b>",
  ["Okumaya başlamadan derin bir nefes almak, sesini en arkadakilerin duyacağı kadar yükseltip bağırmamak, dizeleri acele etmeden okumak ve duyguya göre tonlamak", "Heyecanını gizlemek için şiiri olabildiğince hızlı okuyup hemen yerine dönmek", "Sesini yalnızca ön sıradakilerin duyacağı kadar kısık tutup tek düze bir tonla okumak", "Herkes duysun diye bütün şiiri en yüksek sesle bağırarak ve hiç durmadan okumak"], "A", "Etkili seste nefes, uygun şiddet, hız ve tonlama birlikte kullanılır.", "A, dört ögeyi de doğru biçimde içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: hız anlaşılmayı zorlaştırır.", "C": "Eksik adım: arka sıra duymaz, tonlama yoktur.", "D": "Aşırı genelleme: bağırmak rahatsız eder."}, beceri="ses planı", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci sınıfta sunum yaparken şöyle davrandı:\n\nEge: Sunuma başlamadan önce derin bir nefes aldı.\nNil: Önemli sözcükleri vurgulayarak söyledi.\nBerk: Heyecanlandığı için sözcükleri yutarak çok hızlı konuştu.\nAda: Sesini arka sıradakilerin de duyacağı kadar yükseltti.\n\n<b>Hangi öğrencinin davranışı sesi uygun kullanmaya <u>uygun değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Sözcükler açık söylenmeli, hız dengeli olmalıdır.", "Berk sözcükleri yutmuş ve çok hızlı konuşmuştur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="uygunsuz davranış", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Konuşurken ne kadar yüksek sesle konuşursam o kadar iyi anlaşılırım.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Sesimi ortama ve dinleyicilerin uzaklığına göre ayarlarsam iyi anlaşılırım.\"", "\"Her zaman fısıldayarak konuşursam iyi anlaşılırım.\"", "\"Ne kadar hızlı konuşursam o kadar iyi anlaşılırım.\"", "\"Sesimin tonu ve şiddeti anlaşılmayı etkilemez.\""], "A", "Ses şiddeti ortama göre ayarlanır; aşırı yüksek ses rahatsız eder.", "A, sesin duruma göre ayarlanmasını söyler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tersi uçtur.", "C": "Karıştırılan kavram: hız ile şiddet karışmıştır.", "D": "Ters ilişki: ses anlaşılmayı etkiler."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Konuşmadan önce derin nefes almak sesi rahatlatır.\nII. Sözcükleri doğru telaffuz etmek konuşmanın anlaşılmasını kolaylaştırır.\nIII. Masal anlatırken tek düze bir ses tonu dinleyiciyi daha çok etkiler.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Nefes, telaffuz ve tonlama sesi etkili kullanmanın alt becerileridir.", "I ve II doğrudur; tek düze ses dinleyiciyi sıkar (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="ses kullanma bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "vurgu", "anlam"], "metin", "Öğretmen \"<b>Yarın</b> müzeye gidiyoruz.\" cümlesini \"yarın\" sözcüğünü vurgulayarak söyledi.\n\n<b>Bu vurguyla öğretmen en çok hangi bilgiyi öne çıkarmıştır?</b>",
  ["Gezinin zamanını", "Gezinin yerini", "Geziye kimlerin gideceğini", "Gezinin nasıl yapılacağını"], "A", "Vurgulanan sözcük cümlede öne çıkarılan bilgidir.", "\"Yarın\" zaman bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: \"müzeye\" vurgulanmamıştır.", "C": "Doğru ama ilgisiz: vurgulanmamıştır.", "D": "Doğru ama ilgisiz: cümlede yoktur."}, beceri="vurgu", mantik="K10 vurgu", baglam=False))
O = []
O.append(M("K", "resim", R + "Resimde 1. panelde kütüphanede iki öğrenci fısıldaşıyor; 2. panelde Can okul bahçesinde uzaktaki birine sesleniyor.",
  [("a", "İki paneldeki ses şiddeti farkını açıklayınız.", "Kütüphanede kısık ses (fısıltı), bahçede uzaktaki kişiye yüksek ses kullanılmıştır.", 6),
   ("b", "Bu farkın nedenini ortam ve dinleyici açısından yazınız.", "Kütüphanede başkalarını rahatsız etmemek gerekir; bahçede dinleyici uzaktadır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de ortam 3, dinleyici 3 puan.", "Fark belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + "Resimde Elif tahtanın önünde kısık sesle konuşuyor; arka sıradaki Ali elini kulağına götürmüş.",
  [("a", "Elif'in konuşmasındaki sorunu ve bunu nasıl anladığınızı yazınız.", "Sesi çok kısıktır; Ali'nin elini kulağına götürmesi ve soru işareti duyamadığını gösterir.", 6),
   ("b", "Elif'e sesini daha iyi kullanması için iki öneri yazınız.", "Derin nefes almak; sesini yükseltmek; yüzünü dinleyicilere dönmek; sözcükleri açık söylemek (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da sorun 3, ipucu 3; b'de her öneri 3 puan.", "Sorun belirlenememiş.", **W("V05")))
O.append(M("O", "grafik", G1,
  [("a", "Rahatsızlık sınırının altında kalan ortamları yazınız.", "Fısıltı, sohbet, sınıfta konuşma", 6),
   ("b", "Grafiğe dayanarak teneffüste konuşurken nasıl davranılması gerektiğini bir gerekçeyle yazınız.", "Bağırmadan konuşmalıyız; çünkü bağırma 85 desibelle 70 desibellik sınırı aşar ve kulağı rahatsız eder.", 6)],
  "a ve b doğru: 12 puan.", "a'da her ortam 2; b'de öneri 3, gerekçe 3 puan.", "Grafik okunamamış.", **W("V07")))
O.append(M("Z", "resim", R + "Resimde dede, Defne ve Can'a masal anlatıyor; sesi inişli çıkışlı bir dalgayla gösterilmiş.",
  [("a", "Dedenin sesini kullanma biçiminin masalı nasıl etkilediğini yazınız.", "Ses tonunu değiştirmesi masalı canlı ve ilgi çekici kılar.", 5),
   ("b", "Masalda sevinen bir karakterle üzülen bir karakterin sözlerini hangi ses tonuyla söylemek gerektiğini yazınız.", "Sevinen karakter: neşeli, canlı, biraz yüksek ton · Üzülen karakter: yavaş, alçak, kırık ton", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her karakter 3 puan.", "Ton ilişkisi kurulamamış.", **W("V06")))
O.append(M("Z", "metin", "Okulunuzun bahçesinde yapılacak bir oyun şenliğini, sınıf sınıf dolaşarak duyuracaksınız. Önce duyuru metninizi en az 6 cümleyle yazınız: şenliğin adını, yerini, zamanını ve hangi oyunların oynanacağını belirtiniz. Ardından bu duyuruyu sınıflarda okurken sesinizi nasıl kullanacağınızı en az 4 cümleyle açıklayınız; nefes, ses şiddeti, konuşma hızı, vurgu ve tonlamadan en az dördüne değininiz ve hangi sözcükleri neden vurgulayacağınızı örnekle gösteriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Duyuruda ad, yer, zaman, oyunlar 12; en az 6 cümle 5; ses kullanımında dört öge 20; vurgu örneği ve gerekçesi 8; açıklık ve düzen 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Ad, yer, zaman ve oyunları içeren en az 6 cümlelik duyuru; nefes, şiddet, hız, vurgu ve tonlamadan en az dördünü açıklayan ve vurgulanacak sözcüğü örnekle gerekçelendiren en az 4 cümlelik açıklama.", cevap_mm=130))
bitir(5, K, MET, H, "T5_K8", "Sesi Uygun Kullanma", S, O, kok)
