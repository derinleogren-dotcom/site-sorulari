"""6 · T.Y.6.2 · Yazma strateji, yöntem ve tekniklerine yönelik seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.2"; MET = "Yazma strateji, yöntem ve tekniklerine yönelik seçimlerini yönetebilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · yazma stratejisi ve tekniği seçme"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Kümeleme: ortada Türk bayraklı açık kitap; çevresinde kil tablet, sözlük, harita, sayfa, mikrofon simgeli balonlar ve bir boş balon.",
 "V02": "Ali parkta bankta defter tutuyor; defterde göz ve kulak simgeli satırlar; havuzda ördekler, yürüyen iki çocuk, yaprak döken sonbahar ağacı.",
 "V03": "Ortada haber kâğıdı, çevresinde altı kutu: kişi ve konum kutuları dolu; saat, soru işareti, dişli, ampul kutuları boş.",
 "V04": "Dört numaralı kart: kilitli defter ve takvim yaprağı; zarf ve pul; fotoğraf panosu; gazete ve mikrofon.",
 "V05": "Emre masada kesintisiz satırlar yazıyor; duvar saatinde 5 dakikalık dilim kırmızı; silgi kenarda kullanılmamış.",
 "G01": "Sütun grafik: 6-B sınıfında yazıya hazırlıkta en çok kullanılan teknik: kümeleme 12, 5N1K 8, gözlem 6, serbest yazma 4.",
 "V06": "Mutfak sahnesi: pencere, buharı tüten çaydanlık ve yerde çay takımı; yanda beş duyu tablosu: göz ve burun satırları dolu, kulak, dil, el boş.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/6/T.Y.6.2/"
bar(GK + "T6_Y2_G01.png", ["Kümeleme", "5N1K", "Gözlem", "Serbest yazma"], [12, 8, 6, 4], "Yazıya hazırlıkta en çok kullanılan teknik", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
KM = "Görselde Nehir'in \"Türkçe\" konulu yazısı için yaptığı çalışma vardır. Ortada Türk bayraklı açık bir kitap simgesi, bunun çevresinde çizgilerle bağlanmış balonlar bulunmaktadır. Balonlarda sırasıyla kil tablet (eski yazıtlar), sözlük, harita (Türkçenin konuşulduğu yerler), yazılı bir sayfa (şiir) ve mikrofon simgeleri vardır; sol üstteki bir balon ise boştur.\n\n"
GZ = "Görselde Ali parkta bir bankta oturmuş, defterine not almaktadır. Defterindeki satırların başında göz ve kulak simgeleri vardır. Önünde havuzda yüzen ördekler, el ele yürüyen iki çocuk ve yaprakları kızarıp dökülen bir ağaç görülmektedir.\n\n"
NK = "Görselde Efe'nin haber yazısı için hazırladığı şema vardır. Ortada boş bir haber kâğıdı, çevresinde altı kutu bulunmaktadır: kişi (Kim?), saat (Ne zaman?), konum iğnesi (Nerede?), soru işareti (Ne?), dişli (Nasıl?) ve ampul (Niçin?). Yalnızca kişi ve konum kutularının içi doldurulmuştur; diğer dört kutu boştur.\n\n"
TR = "Görselde numaralanmış dört kart vardır: 1. kartta kilitli bir defter ve altında takvim yaprakları, 2. kartta pullu bir zarf, 3. kartta panoya tutturulmuş eski fotoğraflar, 4. kartta gazete ve mikrofon bulunmaktadır.\n\n"
SY = "Görselde Emre masada yazı yazmaktadır. Duvardaki saatte 5 dakikalık bir dilim kırmızıyla işaretlenmiştir. Kâğıttaki satırlar kesintisiz ve silintisizdir; silgi kullanılmadan masanın kenarında durmaktadır.\n\n"
BT = "Görselde solda bir kış akşamı mutfak sahnesi (pencere, buharı tüten çaydanlık, yerde çay takımı), sağda Gizem'in betimleme için hazırladığı beş duyu tablosu vardır. Tabloda göz ve burun satırları doldurulmuş; kulak, dil ve el satırları boş bırakılmıştır.\n\n"
S = []
S.append(Q("K", ["görselli", "teknik adı"], "resim", R + KM + "<b>Nehir'in kullandığı yazmaya hazırlık tekniği hangisidir?</b>",
  ["Kümeleme", "Serbest yazma", "5N1K", "Gözlem"], "A", "Merkezdeki konuya bağlı fikirlerin dallandırılması kümelemedir.", "Merkez ve çevresindeki bağlı balonlar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: süreli, kesintisiz yazmadır.", "C": "Karıştırılan kavram: soru şemasıdır.", "D": "Karıştırılan kavram: gerçek ortam izlenir."}, beceri="teknik tanıma", mantik="K2 teknik", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "eksik kutu"], "resim", R + KM + "<b>Boş balona yazılabilecek en uygun fikir hangisidir?</b>",
  ["Türkçede atasözleri ve deyimler", "Dünyanın en yüksek dağları", "Futbolun kuralları", "Bilgisayarın parçaları"], "A", "Kümelemede her fikir merkez konuya bağlıdır.", "Yalnızca A Türkçeyle ilgilidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: konu dışı.", "C": "Doğru ama ilgisiz: konu dışı.", "D": "Doğru ama ilgisiz: konu dışı."}, beceri="eksik fikir", mantik="K8 eksik", **V("V01")))
S.append(Q("Z", ["görselli", "öncüllü"], "resim", R + KM + "I. Harita balonu, Türkçenin konuşulduğu coğrafyayla ilgili bir paragraf yazılabileceğini gösterir.\nII. Kil tablet balonu, Türkçenin tarihî gelişimine değinilebileceğini düşündürür.\nIII. Bu çalışma, metnin yazımı tamamlandıktan sonra yapılmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "Kümeleme yazmadan önce yapılır.", "Balonlar paragraf fikirleridir; III yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: hazırlık tekniğidir.", "C": "Sıra hatası: III yanlıştır.", "D": "Sıra hatası: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "gözlem"], "resim", R + GZ + "<b>Ali'nin yazmak için seçtiği yöntem ve bunun yazısına katkısı hangisidir?</b>",
  ["Gözlem yaparak yazma; ayrıntılı ve canlı betimlemeler yapabilir.", "Kümeleme; fikirlerini merkeze bağlar.", "Serbest yazma; belirli sürede durmadan yazar.", "Röportaj; uzman görüşü alır."], "A", "Duyularla doğrudan izleme gözleme dayalı yazmadır.", "Parkta oturup duyu simgeli not alıyor.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: şema yoktur.", "C": "Görsel yanlış okunmuş: süre yoktur.", "D": "Görsel yanlış okunmuş: kimseyle konuşmuyor."}, beceri="yöntem tanıma", mantik="K3 yöntem", **V("V02")))
S.append(Q("O", ["görselli", "gözlem", "uzun şıklı"], "resim", R + GZ + "<b>Ali'nin defterindeki simgeler dikkate alındığında hangisi onun notlarından biri olamaz?</b>",
  ["Ihlamur çiçeklerinin tatlı kokusu bütün parkı sarmıştı.", "Ördekler havuzda sıra sıra yüzüyordu.", "Çocukların kahkahaları parkın her yerinden duyuluyordu.", "Kızaran yapraklar rüzgârla yere süzülüyordu."], "A", "Notlar simgedeki duyulara göre alınmıştır.", "Defterde yalnızca göz ve kulak vardır; koku notu yoktur.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: göz notudur.", "C": "Görsel yanlış okunmuş: kulak notudur.", "D": "Görsel yanlış okunmuş: göz notudur."}, beceri="olumsuz yargı", mantik="K4 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "5N1K"], "resim", R + NK + "<b>Efe'nin haberini yazmadan önce yanıtlaması gereken sorular hangileridir?</b>",
  ["Ne zaman, ne, nasıl, niçin", "Kim, nerede, ne, nasıl", "Kim, ne zaman, nerede, niçin", "Ne, nerede, nasıl, niçin"], "A", "Boş kutular yanıtlanmamış sorulardır.", "Kişi ve konum dolu; saat, soru, dişli, ampul boş.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: kim ve nerede doludur.", "C": "Görsel yanlış okunmuş: kim ve nerede doludur.", "D": "Görsel yanlış okunmuş: nerede doludur."}, beceri="eksik soru belirleme", mantik="K9 5N1K", **V("V03")))
S.append(Q("Z", ["görselli", "5N1K", "bağlam"], "resim", R + NK + "Efe'nin haberi \"Okulumuzda Türkçe Şenliği yapıldı\" başlığını taşıyacaktır.\n\n<b>Ampul kutusuna yazılacak en uygun bilgi hangisidir?</b>",
  ["Öğrencilere Türkçeyi doğru ve güzel kullanmayı sevdirmek için", "Okul konferans salonunda", "26 Eylül Dil Bayramı'nda", "Şiir dinletisi ve bilgi yarışmasıyla"], "A", "Ampul \"Niçin?\" sorusudur.", "Amaç bildiren bilgi.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Nerede.", "C": "Karıştırılan kavram: Ne zaman.", "D": "Karıştırılan kavram: Nasıl."}, beceri="kutu doldurma", mantik="K10 niçin", baglam=True, **V("V03")))
S.append(Q("K", ["görselli", "tür-araç", "bağlam"], "resim", R + TR + "Damla, her akşam gün içinde yaşadıklarını ve duygularını tarih atarak yazmak istemektedir.\n\n<b>Damla'nın yazacağı türü gösteren kart hangisidir?</b>",
  ["1", "2", "3", "4"], "A", "Kilitli defter ve takvim günlüğü simgeler.", "Tarihli, kişisel, günlük yazı.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: mektup.", "C": "Karıştırılan kavram: anı geçmişe yöneliktir.", "D": "Karıştırılan kavram: haber."}, beceri="tür eşleme", mantik="K6 tür", sabit_sira=True, baglam=True, **V("V04")))
S.append(Q("O", ["görselli", "tür-araç", "uzun şıklı"], "resim", R + TR + "<b>Kartlar ile yazı türleri ve bu türlerde kullanılacak yöntem eşleştirmelerinden hangisi doğrudur?</b>",
  ["3: Anı; yıllar önce yaşanan bir olay, fotoğraflar ve hatıralar yardımıyla hatırlanarak yazılır.", "4: Mektup; uzaktaki bir yakına duygu ve düşünceler hitap ederek iletilir.", "2: Haber; olay 5N1K sorularına yanıt verilerek tarafsızca aktarılır.", "1: Anı; geçmişte yaşanmış önemli olaylar fotoğraflardan yararlanılarak yazılır."], "A", "Her kartın simgesi bir türü gösterir.", "Eski fotoğraflar anıyı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 4 haberdir.", "C": "Karıştırılan kavram: 2 mektuptur.", "D": "Karıştırılan kavram: 1 günlüktür."}, beceri="tür-yöntem eşleme", mantik="K11 eşleme", **V("V04")))
S.append(Q("Z", ["görselli", "serbest yazma"], "resim", R + SY + "<b>Emre'nin uyguladığı tekniğin özelliği aşağıdakilerden hangisidir?</b>",
  ["Belirli bir sürede, düzeltme yapmadan, aklına geleni durmadan yazmak", "Konuyu merkeze koyup fikirleri dallandırmak", "Altı soruya yanıt arayarak bilgi toplamak", "Metni yazdıktan sonra kontrol listesiyle denetlemek"], "A", "Serbest yazmada süre sınırlı, akış kesintisizdir.", "Kırmızı 5 dakika, silintisiz satırlar, kullanılmayan silgi.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kümeleme.", "C": "Karıştırılan kavram: 5N1K.", "D": "Karıştırılan kavram: gözden geçirme."}, beceri="teknik tanıma", mantik="K2b serbest", **V("V05")))
S.append(Q("K", ["görselli", "serbest yazma", "bağlam"], "resim", R + SY + "<b>Emre'nin bu tekniği seçmesi en çok hangi durumda yararlı olur?</b>",
  ["Konu hakkında ne yazacağını bilemediği ve fikir bulmakta zorlandığı durumda", "Metnin yazım yanlışlarını düzeltmek istediği durumda", "Bir olayı tarafsızca haber yapması gerektiği durumda", "Yazısını okul gazetesinde yayımlamak istediği durumda"], "A", "Teknik seçimi amaca göre yapılır.", "Serbest yazma fikir akışını başlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: düzeltme aşaması.", "C": "Karıştırılan kavram: 5N1K uygundur.", "D": "Doğru ama ilgisiz: paylaşmadır."}, beceri="teknik seçme", mantik="K5 seçim", baglam=True, **V("V05")))
S.append(Q("O", ["görselli", "betimleme"], "resim", R + BT + "<b>Gizem'in tablosunu tamamlaması için yazabileceği en uygun cümle hangisidir?</b>",
  ["Çaydanlığın fokurtusu odanın sessizliğini bozuyordu.", "Pencereden kar yağışı görünüyordu.", "Taze demlenmiş çayın kokusu odaya yayılıyordu.", "Perdeler sarı renkteydi."], "A", "Boş satırlar kulak, dil ve el duyularıdır.", "A işitme duyusuna aittir; diğerleri dolu satırların duyularıdır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: göz satırı doludur.", "C": "Görsel yanlış okunmuş: burun satırı doludur.", "D": "Görsel yanlış okunmuş: göz satırı doludur."}, beceri="duyu tamamlama", mantik="K12 duyu", **V("V06")))
S.append(Q("Z", ["görselli", "betimleme", "öncüllü"], "resim", R + BT + "I. Gizem, betimlemesinde birden fazla duyuya yer vermeyi amaçlamıştır.\nII. Tabloya göre Gizem'in metninde henüz tat ve dokunmayla ilgili ayrıntı yoktur.\nIII. Gizem'in kullandığı teknik, olayları oluş sırasına göre anlatmaya yöneliktir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız II", "II ve III", "I, II ve III"], "A", "Betimleme duyulara dayanır, öyküleme olay sırasına.", "Beş duyulu tablo, dil ve el satırları boş.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: I de doğrudur.", "C": "Karıştırılan kavram: III öykülemedir.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1b betimleme öncül", sabit_sira=True, **V("V06")))
T1 = "Öğretmen, sınıftan \"Bir kelimenin hikâyesi\" konulu bir yazı istemiştir. Arda, seçtiği \"kalem\" kelimesinin kökenini ve anlam değişimini öğrenmek için önce sözlüklere ve güvenilir kaynaklara başvurmuş, bulduklarını not kartlarına yazmıştır."
S.append(Q("K", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Arda'nın yazma sürecinde seçtiği strateji hangisidir?</b>",
  ["Kaynak tarayarak bilgi toplama", "Serbest yazma", "Gözlem yapma", "Akran okuması"], "A", "Bilgi gerektiren konularda kaynak taranır.", "Sözlük ve kaynaklardan not kartı.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: süreli yazmadır.", "C": "Karıştırılan kavram: doğrudan izlemedir.", "D": "Sıra hatası: taslaktan sonradır."}, beceri="strateji tanıma", mantik="K13 kaynak", sabit_sira=True, baglam=True))
T2 = "Selin, öğretmeninin istediği tanıtım yazısında kendi şehrini anlatacaktır. Ancak yazıya başlamadan önce kümeleme, 5N1K ve serbest yazma tekniklerinden hangisini kullanacağına karar verememektedir."
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", T2 + "\n\n<b>Selin'in teknik seçimini yönetmesi için en uygun yol hangisidir?</b>",
  ["Şehrin tarihî yerleri, yemekleri ve gelenekleri gibi farklı yönlerini düzenlemek için kümelemeyi seçmek", "Her üç tekniği de aynı anda kullanıp hangisinin daha uzun metin çıkardığına bakmak", "Teknik seçmeden doğrudan temize çekmeye başlamak ve sonunda gerekirse düzeltmek", "Yalnızca 5N1K'yı kullanıp yazıyı bir haber metni gibi tarafsız biçimde yazmak"], "A", "Teknik, metnin amacına ve türüne göre seçilir.", "Tanıtım çok yönlü konuyu bölümlendirmeyi gerektirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaç uzunluk değildir.", "C": "Eksik adım: planlama atlanmıştır.", "D": "Karıştırılan kavram: haber türüne uygundur."}, beceri="amaca göre seçim", mantik="K14 amaç", baglam=True))
T3 = "(I) Haber yazacak öğrenci, olayı aydınlatmak için 5N1K sorularından yararlanır. (II) Bir yeri anlatacak öğrenci, gözlem yaparak duyularıyla edindiği ayrıntıları not alır. (III) Fikir bulamayan öğrenci, serbest yazmayla düşüncelerini harekete geçirir. (IV) Anı yazacak öğrenci, yalnızca hayal gücüne dayanarak olayları kurgular."
S.append(Q("Z", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerin hangisinde yanlış bir teknik seçimi vardır?</b>",
  ["IV", "I", "II", "III"], "A", "Anı yaşanmış olaylara dayanır.", "Hayal gücüne dayalı kurgu anıya uymaz.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="yanlış seçimi bulma", mantik="K15 hata", sabit_sira=True))
T4 = "İyi bir yazar, her yazısı için aynı yolu izlemez. Yazacağı türe, okuruna ve amacına bakarak hangi tekniği kullanacağına karar verir; gerektiğinde bir tekniği bırakıp başkasını dener."
S.append(Q("K", ["metin", "çıkarım"], "metin", T4 + "\n\n<b>Bu metinden çıkarılabilecek en kapsamlı yargı hangisidir?</b>",
  ["Yazma tekniği, metnin türüne, okuruna ve amacına göre esnek biçimde seçilmelidir.", "Her yazar tek bir teknikte uzmanlaşmalıdır.", "Teknik seçimi yazının başarısını etkilemez.", "Yazarlar okurlarını dikkate almadan yazar."], "A", "Metin uyarlanabilir seçimi vurgular.", "Tür, okur, amaç ve gerektiğinde değiştirme.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: aynı yol izlenmez.", "C": "Ters ilişki: seçim önemlidir.", "D": "Ters ilişki: okur dikkate alınır."}, beceri="ana fikir", mantik="K16 çıkarım"))
T5 = "Bora, deniz kenarını anlatan bir yazı yazmak için önce internetten bir fotoğraf bulup ona bakarak yazmaya karar vermiş; ancak yazısı kuru ve genel kalmıştır. Ertesi gün sahile gidip dalga sesini, yosun kokusunu ve kumun sıcaklığını not etmiş, yazısını bu notlarla yeniden düzenlemiştir."
S.append(Q("O", ["metin", "bağlam", "neden-sonuç"], "metin", T5 + "\n\n<b>Bora'nın ikinci yazısının daha başarılı olmasının nedeni hangisidir?</b>",
  ["Doğrudan gözlem yaparak farklı duyulara ait ayrıntılar toplaması", "Fotoğrafa daha uzun süre bakması", "Yazısını daha kısa tutması", "Konusunu değiştirmesi"], "A", "Seçimin sonucunu değerlendirip strateji değiştirmek süreç yönetimidir.", "Ses, koku, dokunma ayrıntıları.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: fotoğraftan vazgeçmiştir.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Ters ilişki: konu aynıdır."}, beceri="neden belirleme", mantik="K17 neden", baglam=True))
T6 = "Ece, \"Okul kütüphanemiz\" konulu yazısı için önce kütüphaneye gidip rafları, okuma köşesini ve kitap okuyan öğrencileri incelemiş; sonra kütüphane görevlisine kütüphanenin ne zaman kurulduğunu ve kaç kitap bulunduğunu sormuştur."
S.append(Q("Z", ["metin", "bağlam"], "metin", T6 + "\n\n<b>Ece'nin yazısına hazırlanırken birlikte kullandığı yöntemler hangileridir?</b>",
  ["Gözlem ve görüşme", "Kümeleme ve serbest yazma", "Serbest yazma ve kaynak tarama", "Kümeleme ve gözlem"], "A", "Birden fazla yöntem birlikte kullanılabilir.", "İnceleme gözlem, görevliye soru görüşmedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: dallandırma yoktur.", "C": "Karıştırılan kavram: kaynak taranmamıştır.", "D": "Eksik adım: görüşme atlanmış."}, beceri="yöntem belirleme", mantik="K7 yöntem birleşimi", sabit_sira=True, baglam=True))
GT = "Grafikte 6-B sınıfındaki 30 öğrencinin yazıya hazırlanırken en çok kullandığı teknik verilmiştir."
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", GT + "\n\nI. Öğrencilerin üçte birinden fazlası kümeleme tekniğini tercih etmiştir.\nII. 5N1K'yı seçenlerin sayısı, gözlem ve serbest yazmayı seçenlerin toplamından fazladır.\nIII. Serbest yazmayı seçenler, kümelemeyi seçenlerin üçte biri kadardır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Her yargı değerlerle karşılaştırılır.", "30'un üçte biri 10, 12 > 10; 6 + 4 = 10 > 8; 12 / 3 = 4.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: III de doğrudur.", "C": "İşlem hatası: 8, 10'dan azdır.", "D": "İşlem hatası: II yanlıştır."}, beceri="grafik öncül", mantik="K18 grafik", sabit_sira=True, **V("G01")))
O = []
O.append(M("K", "resim", R + KM.strip(),
  [("a", "Nehir'in kullandığı tekniğin adını ve bu tekniği nasıl uyguladığını yazınız.", "Kümeleme; konuyu ortaya yazıp ilgili fikirleri çevresindeki balonlara bağlamış", 6),
   ("b", "Boş balon için bir fikir ve bu fikirle yazılabilecek paragrafın konusunu yazınız.", "Örnek: Atasözleri; Türkçenin söz varlığının zenginliği", 6)],
  "a ve b doğru: 12 puan.", "a ad 3, uygulama 3; b fikir 3, paragraf 3.", "Teknik tanınmamış.", **W("V01")))
O.append(M("O", "resim", R + NK.strip(),
  [("a", "Şemada yanıtlanmış ve yanıtlanmamış soruları yazınız.", "Yanıtlı: Kim, Nerede · Yanıtsız: Ne zaman, Ne, Nasıl, Niçin", 6),
   ("b", "Boş kutular için okulunuzda olmuş bir etkinliğe uygun yanıtlar yazınız.", "Dört yanıt; örnek: Ne zaman: 26 Eylül; Ne: şenlik; Nasıl: yarışmalarla; Niçin: dil bilinci için", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her kutu 1,5.", "Şema okunamamış.", **W("V03")))
O.append(M("O", "resim", R + BT.strip(),
  [("a", "Tablodaki boş duyu satırları için mutfak sahnesine uygun birer ayrıntı yazınız.", "Kulak: çaydanlık fokurtusu · Dil: çayın tadı · El: bardağın sıcaklığı", 6),
   ("b", "Tablodaki ayrıntıları kullanarak iki cümlelik bir betimleme yazınız.", "Duyulara dayalı iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a her duyu 2; b her cümle 3.", "Duyu ayrıntısı yazılmamış.", **W("V06")))
O.append(M("Z", "resim", R + TR.strip(),
  [("a", "Kartların gösterdiği türleri sırasıyla yazınız.", "1 günlük, 2 mektup, 3 anı, 4 haber", 5),
   ("b", "4. karttaki türü yazarken hangi tekniği seçerdiniz? Nedeniyle yazınız.", "Örnek: 5N1K; olayın bütün yönlerini eksiksiz aktarmak için", 6)],
  "a ve b doğru: 11 puan.", "a 5; b teknik 2, neden 4.", "Türler belirlenmemiş.", **W("V04")))
O.append(M("Z", "metin", "\"Türkçemizin zenginliği\" konulu bir yazı yazacaksınız. Önce kümeleme, 5N1K, gözlem, serbest yazma ve kaynak tarama tekniklerinden birini seçerek hazırlığınızı yapınız. Ardından yazınızı yazınız. Yazınızın sonunda seçtiğiniz tekniği, neden seçtiğinizi ve tekniğin yazınıza katkısını iki üç cümleyle değerlendiriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Seçilen teknikle hazırlık 10; konuya uygun içerik 12; giriş-gelişme-sonuç düzeni 8; teknik seçimin nedeni 8; katkının değerlendirilmesi 7; en az 8 cümle 3; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Bir teknikle hazırlanmış, düzenli, en az 8 cümlelik yazı ve teknik seçiminin gerekçeli değerlendirmesi.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y2", "Yazma Stratejisi Seçme", S, O, kok)
