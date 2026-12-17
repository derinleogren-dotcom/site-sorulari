"""T.K.5.9 · Konuşmasında tahminlerinden yararlanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.9"; MET = "Konuşmasında tahminlerinden yararlanabilme"
H = "1-2. Tema Oyun Dünyası / Atatürk'ü Tanımak · 6-12. hafta · tahminden yararlanma"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.9/"
ETIKETLI = {}
TARIF = {
 "V01": "Ali pencereden kara, damla damla yağmur bırakan bulutlara bakıyor; düşünce balonunda yağmur altında açık kırmızı bir şemsiye.",
 "V02": "Kütüphanede Elif'in elinde kapağında kale resmi olan bir kitap; düşünce balonunda kale ve kırmızı soru işareti.",
 "V03": "Can, içinde yeni tohum ekilmiş, henüz filiz vermemiş toprak bir saksıya bakıyor; düşünce balonunda bakla veren yeşil bezelye bitkisi.",
 "V04": "Güneşli sahilde Defne'nin elinde dondurma; düşünce balonunda yere akmış pembe dondurma birikintisi ve boş külah.",
 "V05": "Turuncu yapraklı sonbahar ağacının yanında Emre, gökyüzünde toplu uçan kuşları gösteriyor; düşünce balonunda kar taneleri.",
 "G01": "Sütun grafik: 5-C sınıfında kitap kapağından konu tahmini sonuçları: doğru tahmin 14, kısmen doğru 7, yanlış 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K9_G01.png", ["Doğru", "Kısmen doğru", "Yanlış"], [14, 7, 3], "Kitap kapağından konu tahmini", 16, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-C sınıfındaki 24 öğrenci, okumadan önce bir kitabın kapağına bakarak konusunu tahmin etti ve kitabı okuduktan sonra tahminlerini değerlendirdi. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "tahmin"], "resim", R + "<b>Ali'nin düşünce balonu aşağıdakilerden hangisini gösterir?</b>",
  ["Kara bulutlara bakarak yağmur yağacağını tahmin ettiğini", "Şemsiyesini kaybettiğini", "Güneşli bir günde dışarı çıkacağını", "Pencerenin kirlendiğini düşündüğünü"], "A", "Tahmin, eldeki ipuçlarından gelecekle ilgili çıkarım yapmaktır.", "Kara bulut ipucudur; balondaki şemsiye ve yağmur tahmindir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Ters ilişki: hava bulutludur.", "D": "Karıştırılan kavram: bulut kir sanılmıştır."}, beceri="tahmini belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "konuşmada tahmin"], "resim", R + "Ali, okula çıkmadan önce annesiyle konuşuyor.\n\n<b>Ali'nin tahmininden yararlanarak kurduğu en uygun cümle hangisidir?</b>",
  ["\"Anne, bulutlar çok kararmış; birazdan yağmur yağacak gibi, şemsiyemi yanıma alayım.\"", "\"Anne, bugün hava çok sıcak olacak.\"", "\"Anne, dün akşam yağmur yağdı mı?\"", "\"Anne, şemsiyeler kaç liradır?\""], "A", "Konuşmada tahmin, ipucuyla birlikte söylenir ve davranışa yön verir.", "A, ipucunu (bulut), tahmini (yağmur) ve kararı (şemsiye) içerir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipucuyla çelişir.", "C": "Karıştırılan kavram: geçmişle ilgili sorudur.", "D": "Doğru ama ilgisiz: tahmin yoktur."}, beceri="tahmini konuşmada kullanma", mantik="K13 içerik üretme", **V("V01")))
S.append(Q("K", ["görselli", "metin", "ipucu"], "resim", R + "<b>Elif'in kitabın konusunu tahmin ederken yararlandığı ipucu hangisidir?</b>",
  ["Kitabın kapağındaki kale resmi", "Kütüphanedeki masalar", "Raflardaki kitapların sayısı", "Pencereden görünen gökyüzü"], "A", "Kitap kapağındaki resim, içeriğe dair ipucu verir.", "Elif kapaktaki kaleye bakıyor; balonda da kale vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kitapla ilgisizdir.", "C": "Doğru ama ilgisiz: konuyu göstermez.", "D": "Doğru ama ilgisiz: kitapla ilgisizdir."}, beceri="ipucunu bulma", mantik="K4c görsel ipucu", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "tahmin cümlesi"], "resim", R + "<b>Elif'in arkadaşlarına söyleyebileceği en uygun tahmin cümlesi hangisidir?</b>",
  ["\"Kapakta büyük bir kale var; bence bu kitap eski zamanlarda bir kalede geçen bir macerayı anlatıyor.\"", "\"Bu kitap kesinlikle uzay hakkındadır.\"", "\"Kitabı okudum, kale hakkında olduğunu biliyorum.\"", "\"Kitabın kaç sayfa olduğunu tahmin ediyorum.\""], "A", "Tahmin, ipucuna dayanır ve \"bence\" gibi ifadelerle kesin olmadığı belirtilir.", "A, kapaktaki ipucunu gerekçe gösterir ve tahmini dile getirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipucuyla çelişir, kesin dille söylenmiştir.", "C": "Karıştırılan kavram: bilgi tahmin değildir.", "D": "Doğru ama ilgisiz: konu tahmini değildir."}, beceri="gerekçeli tahmin", mantik="K5 gerekçeli cümle", **V("V02")))
S.append(Q("O", ["görselli", "metin", "süreç"], "resim", R + "<b>Can'ın düşünce balonundaki bitki için hangisi söylenebilir?</b>",
  ["Saksıdaki tohumun ileride bezelyeye dönüşeceğine dair tahminidir.", "Saksıda şu anda büyümüş olan bitkidir.", "Can'ın geçen yıl gördüğü bir bitkidir.", "Can'ın saksının kırılacağını düşündüğünü gösterir."], "A", "Düşünce balonu, kişinin zihnindeki tahmini gösterir.", "Saksı henüz boştur; bitki balondadır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: saksıda bitki yoktur.", "C": "Karıştırılan kavram: anı ile tahmin karışmıştır.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="zaman ilişkisi", mantik="K4 çıkarım", **V("V03")))
S.append(Q("K", ["görselli", "metin", "doğrulama"], "resim", R + "<b>Can, tahmininin doğru olup olmadığını en iyi nasıl anlayabilir?</b>",
  ["Saksıyı düzenli sulayıp birkaç hafta sonra neyin çıktığını gözlemleyerek", "Tahminini her gün yüksek sesle tekrarlayarak", "Saksıyı hemen kazıp tohumu çıkararak", "Arkadaşlarının tahminlerini sayarak"], "A", "Tahmin, sonradan gözlem ya da bilgiyle doğrulanır.", "Bitkinin çıkması zaman alır; gözlem gerekir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: doğrulama yoktur.", "C": "Ters ilişki: büyümeyi engeller.", "D": "Karıştırılan kavram: çoğunluk doğruluğu göstermez."}, beceri="tahmini doğrulama", mantik="K7 uygulama", **V("V03")))
S.append(Q("O", ["görselli", "metin", "neden-sonuç"], "resim", R + "<b>Defne'nin tahmininin dayandığı neden-sonuç ilişkisi hangisidir?</b>",
  ["Hava sıcak ve güneşli olduğu için dondurma eriyip akacak.", "Deniz dalgalı olduğu için dondurma soğuyacak.", "Bulutlar olduğu için dondurma donacak.", "Kum sıcak olduğu için külah büyüyecek."], "A", "Tahminler çoğunlukla neden-sonuç ilişkisine dayanır.", "Güneş (neden) dondurmayı eritir (sonuç); balonda erimiş dondurma vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ilişki yanlıştır.", "C": "Ters ilişki: güneşlidir.", "D": "Karıştırılan kavram: mantıksız sonuçtur."}, beceri="neden-sonuç", mantik="K6 neden", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Defne'nin tahminine göre söyleyeceği sözlerden hangisi <u>uygun değildir</u>?</b>",
  ["\"Güneş çok yakıyor; dondurmam daha uzun süre hiç erimeden kalacak.\"", "\"Çabuk yemezsem dondurmam eriyip yere akacak.\"", "\"Bu sıcakta dondurmayı gölgede yesem iyi olur.\"", "\"Bence birkaç dakika içinde külahtan damlamaya başlar.\""], "A", "Tahmin ipuçlarıyla tutarlı olmalıdır.", "Sıcak güneş erimeye yol açar; A ipucuyla çelişir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="tutarsız tahmin", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["görselli", "metin", "çoklu ipucu"], "resim", R + "<b>Emre'nin kışın yaklaştığını tahmin ederken kullandığı ipuçları hangileridir?</b>",
  ["Toplu hâlde göç eden kuşlar ve sararıp dökülen yapraklar", "Yağan kar ve donmuş göl", "Açan çiçekler ve yeşil yapraklar", "Güneşli gökyüzü ve sıcak hava"], "A", "Birden fazla ipucu tahmini güçlendirir.", "Resimde göçmen kuşlar ve sonbahar ağacı vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kar yalnız balondadır, tahmindir.", "C": "Ters ilişki: ilkbahar ipuçlarıdır.", "D": "Doğru ama ilgisiz: resimde yoktur."}, beceri="çoklu ipucu", mantik="K4b ipucu", **V("V05")))
S.append(Q("K", ["görselli", "metin", "ayrım"], "resim", R + "<b>Resimde gözlem ve tahmin doğru biçimde hangisinde ayrılmıştır?</b>",
  ["Gözlem: Kuşlar güneye uçuyor. · Tahmin: Yakında kar yağacak.", "Gözlem: Yakında kar yağacak. · Tahmin: Kuşlar güneye uçuyor.", "Gözlem: Kar yağıyor. · Tahmin: Yapraklar dökülüyor.", "Gözlem: Ağaç yeşil. · Tahmin: Kuşlar geri dönüyor."], "A", "Gözlem şu an görülendir; tahmin, gözleme dayanarak gelecek için söylenendir.", "Kuşlar görülmektedir; kar balondadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gözlem ile tahmin yer değiştirmiştir.", "C": "Grafik okuma hatası: kar yağmamaktadır.", "D": "Grafik okuma hatası: ağaç turuncudur."}, beceri="gözlem-tahmin ayrımı", mantik="K10 ayırt etme", sabit_sira=True, **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre tahmini yanlış çıkan öğrenci sayısı kaçtır?</b>",
  ["3", "7", "14", "10"], "A", "İlgili sütun okunur.", "Yanlış sütunu 3'tür.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kısmen doğru sütunudur.", "C": "Grafik okuma hatası: doğru sütunudur.", "D": "Karıştırılan kavram: kısmen doğru ve yanlış toplamıdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Tahmini tam olarak doğru çıkmayan öğrenci sayısı kaçtır?</b>",
  ["10", "7", "3", "14"], "A", "Kısmen doğru ve yanlış sütunları toplanır.", "7 + 3 = 10", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yanlışlar eklenmemiştir.", "C": "Eksik adım: kısmen doğrular eklenmemiştir.", "D": "Ters ilişki: doğru tahmin sayısıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Öğrencilerin yarısından fazlasının tahmini tam olarak doğru çıkmıştır.\nII. Kısmen doğru tahmin edenler, yanlış tahmin edenlerin iki katından fazladır.\nIII. Tahmini yanlış çıkanlar, sınıfın dörtte birinden fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "14 > 12 (I doğru). 7 > 6 (II doğru). 24'ün dörtte biri 6; 3 < 6 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıfta \"Kurtuluş Savaşı'nda Ankara'ya Mektup\" adlı bir hikâye okunacak. Öğretmen, okumadan önce öğrencilerden başlığa bakarak tahminde bulunmalarını istiyor.\n\n<b>Öğrencilerin tahmin konuşmalarından hangisi en uygundur?</b>",
  ["\"Başlıkta Kurtuluş Savaşı ve mektup geçiyor; bence cephedeki bir asker Ankara'daki ailesine mektup yazıyor, okuyunca tahminimin doğru olup olmadığını görürüz.\"", "\"Bu hikâyeyi okumadan da sonunun mutlu biteceğini kesin olarak biliyorum.\"", "\"Başlığa bakmadan bence bu bir uzay macerası, çünkü uzay hikâyelerini severim.\"", "\"Tahmin yapmak gereksiz; hikâyeyi okuyunca nasıl olsa öğreniriz.\""], "A", "Tahmin, ipucuna dayanır, gerekçelendirilir ve doğrulanmaya açıktır.", "A, başlıktaki ipuçlarını kullanır ve doğrulamayı belirtir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: tahmin kesin dille söylenmiştir.", "C": "Ters ilişki: ipucu kullanılmamıştır.", "D": "Ters ilişki: tahmin reddedilmiştir."}, beceri="başlıktan tahmin", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci bir film afişine bakarak filmin konusunu tahmin etti:\n\nEge: \"Afişte bir futbol topu ve stadyum var; bence film bir takımın maç hikâyesi.\"\nNil: \"Oyuncuların hepsi formalı; bu yüzden spor filmi olduğunu düşünüyorum.\"\nBerk: \"Afişe hiç bakmadım ama bence film dinozorlarla ilgili.\"\nAda: \"Kupaya uzanan eller var; bence takım sonunda kupa kazanıyor.\"\n\n<b>Hangi öğrencinin tahmini ipucuna <u>dayanmamaktadır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Tahmin ipucuna dayanmalıdır.", "Berk afişe bakmamıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipucuna dayanır.", "C": "Ters ilişki: ipucuna dayanır.", "D": "Ters ilişki: ipucuna dayanır."}, beceri="ipucusuz tahmin", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Konuşmada tahminden yararlanma adımları karışık verilmiştir:\n1. Tahminini gerekçesiyle birlikte söyler.\n2. İpuçlarını dikkatle inceler.\n3. Olay gerçekleşince tahminini değerlendirir.\n4. İpuçlarından bir tahmin çıkarır.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 1 - 3", "4 - 2 - 1 - 3", "2 - 1 - 4 - 3", "2 - 4 - 3 - 1"], "A", "İpucu, tahmin, söyleme ve değerlendirme sırası izlenir.", "İnceleme (2), tahmin (4), söyleme (1), değerlendirme (3).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce ipuçları incelenir.", "C": "Ters ilişki: tahmin söylenmeden önce çıkarılır.", "D": "Ters ilişki: değerlendirme en sondadır."}, beceri="tahmin süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ece şöyle diyor: \"Tahminim yanlış çıkarsa konuşmam başarısız olmuş demektir; bu yüzden hiç tahmin yapmam.\"\n\n<b>Ece'nin düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Tahminim yanlış çıksa da ipuçlarına dayanarak düşündüğüm için bu bana yeni şeyler öğretir.\"", "\"Tahminlerimi her zaman kesin bilgi gibi söylerim.\"", "\"Yalnızca doğru çıkacağını bildiğim tahminleri söylerim.\"", "\"Tahmin yaparken ipuçlarına bakmama gerek yoktur.\""], "A", "Tahmin, doğrulanmaya açık bir düşünme biçimidir; yanlış çıkması da öğreticidir.", "A, tahminin öğrenme değerini vurgular.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: tahmin kesin değildir.", "C": "Ters ilişki: tahminin doğası belirsizliktir.", "D": "Ters ilişki: ipucu gereklidir."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "ipucu-tahmin"], "metin", "İpuçları:\nI. Gökyüzünde şimşek çaktı.\nII. Fırından mis gibi kokular geliyor.\nIII. Arkadaşımın gözleri doldu, başını önüne eğdi.\n\n<b>İpuçları ile tahminlerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: Birazdan gök gürleyecek. · II: Kek pişiyor. · III: Bir şeye üzülmüş.", "I: Kek pişiyor. · II: Birazdan gök gürleyecek. · III: Bir şeye üzülmüş.", "I: Birazdan gök gürleyecek. · II: Bir şeye üzülmüş. · III: Kek pişiyor.", "I: Bir şeye üzülmüş. · II: Kek pişiyor. · III: Birazdan gök gürleyecek."], "A", "Her tahmin kendi ipucuna dayanmalıdır.", "Şimşek gök gürültüsünü, koku keki, dolan gözler üzüntüyü gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="ipucu-tahmin eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Tahmin, eldeki ipuçlarına dayanılarak yapılır.\nII. Konuşmada tahmin söylenirken \"bence, sanırım\" gibi ifadeler kullanılabilir.\nIII. Tahmin, kesin bilgi olarak sunulmalıdır.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Tahmin kesin bilgi değildir.", "I ve II doğrudur; tahmin kesin bilgi gibi sunulmaz (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="tahmin bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "ifade", "tahmin dili"], "metin", "<b>Aşağıdaki cümlelerin hangisinde bir tahmin dile getirilmiştir?</b>",
  ["\"Yollar kalabalık; sanırım okula biraz geç kalacağız.\"", "\"Okulumuz saat sekizde açılır.\"", "\"Dün okula yürüyerek geldim.\"", "\"Servis aracımız sarı renklidir.\""], "A", "Tahmin, gelecekle ilgili ve kesin olmayan bir çıkarımdır.", "\"Sanırım ... geç kalacağız\" ipucuna dayalı bir tahmindir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgidir.", "C": "Karıştırılan kavram: geçmiş olaydır.", "D": "Karıştırılan kavram: bilgidir."}, beceri="tahmin cümlesini tanıma", mantik="K11 kavram", baglam=False))
O = []
O.append(M("K", "resim", R + "Resimde Ali pencereden kara bulutlara bakıyor; düşünce balonunda şemsiye ve yağmur var.",
  [("a", "Ali'nin yararlandığı ipucunu ve yaptığı tahmini yazınız.", "İpucu: kara bulutlar · Tahmin: yağmur yağacak.", 6),
   ("b", "Ali'nin bu tahmine dayanarak arkadaşına söyleyebileceği bir öneri cümlesi yazınız.", "Örnek: Bulutlar karardı, yağmur yağabilir; şemsiyeni almayı unutma.", 6)],
  "a ve b doğru: 12 puan.", "a'da ipucu 3, tahmin 3; b 6 puan.", "İpucu-tahmin ilişkisi kurulamamış.", **W("V01")))
O.append(M("O", "resim", R + "Resimde Elif, kapağında kale resmi olan bir kitaba bakıyor; düşünce balonunda kale ve soru işareti var.",
  [("a", "Elif'in kitabın konusuyla ilgili yapabileceği bir tahmini gerekçesiyle yazınız.", "Örnek: Kapakta kale olduğu için kitap bir kalede geçen bir macerayı anlatıyor olabilir.", 6),
   ("b", "Elif'in tahminini nasıl doğrulayabileceğini yazınız.", "Kitabı okuyarak ya da arka kapaktaki tanıtım yazısına bakarak", 6)],
  "a ve b doğru: 12 puan.", "a'da tahmin 3, gerekçe 3; b 6 puan.", "Tahmin yapılamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Tahmini tam olarak doğru çıkan ve çıkmayan öğrenci sayılarını yazınız.", "Tam doğru: 14 · Tam doğru çıkmayan: 7 + 3 = 10", 6),
   ("b", "Tahmini yanlış çıkan bir arkadaşınıza bir dahaki sefer için iki öneri yazınız.", "Kapaktaki resme ve başlığa dikkatle bakmak; arka kapak yazısını okumak; birden çok ipucunu birlikte kullanmak (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her sayı 3; b'de her öneri 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resimde Emre sonbahar ağacının yanında, güneye uçan kuşları gösteriyor; düşünce balonunda kar taneleri var.",
  [("a", "Resimdeki bir gözlemi ve bu gözleme dayanan tahmini ayrı ayrı yazınız.", "Gözlem: Kuşlar güneye uçuyor / yapraklar dökülüyor · Tahmin: Kış yaklaşıyor, kar yağacak.", 5),
   ("b", "Emre'nin bu tahmini sınıfta anlatırken kurabileceği iki cümle yazınız; cümlelerden birinde tahmin bildiren bir ifade kullanınız.", "Örnek: Bugün okul yolunda kuşların toplu hâlde güneye uçtuğunu gördüm. Bence kış yaklaşıyor, yakında kar yağabilir.", 6)],
  "a ve b doğru: 11 puan.", "a'da gözlem 2, tahmin 3; b'de her cümle 3 puan.", "Gözlem-tahmin ayrımı yapılamamış.", **W("V05")))
O.append(M("Z", "metin", "Okulunuzda yakında bir \"Oyun ve Kitap Şenliği\" düzenlenecek. Şenliğin nasıl geçeceğini, sınıf arkadaşlarınıza yapacağınız kısa bir konuşmada tahmin edeceksiniz. Konuşmanızın metnini en az 7 cümleyle yazınız. Konuşmanızda en az üç tahminde bulununuz; her tahmininizi bir ipucuna ya da gerekçeye dayandırınız. Tahminlerinizi \"bence, sanırım, büyük olasılıkla\" gibi ifadelerle belirtiniz. Konuşmanızı, şenlikten sonra tahminlerinizi nasıl değerlendireceğinizi söyleyen bir cümleyle bitiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç tahmin 15; her tahminin gerekçesi 12; tahmin bildiren ifadeler 8; değerlendirme cümlesi 6; giriş-gelişme-sonuç düzeni 5; en az 7 cümle 3; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Şenlikle ilgili en az üç gerekçeli tahmin; \"bence, sanırım\" gibi tahmin ifadeleri; tahminlerin nasıl değerlendirileceğini söyleyen bir sonuç; en az 7 cümlelik düzenli konuşma metni.", cevap_mm=130))
bitir(5, K, MET, H, "T5_K9", "Tahminlerden Yararlanma", S, O, kok)
