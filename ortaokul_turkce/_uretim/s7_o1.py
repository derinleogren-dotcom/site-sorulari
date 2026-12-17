"""7 · T.O.7.1 · Okumada materyal seçimini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.1"; MET = "Okumada materyal seçimini yönetebilme"
H = "1. Tema · 1-6. hafta · okumada materyal seçimi"
ETIKETLI = {}
TARIF = {
 "V01": "Kütüphane rafı: üstte ansiklopedi takımı, renkli romanlar, ince dergiler; altta ince şiir kitapları, çizgi roman, gri kitap; Defne'nin elinde bayraklı ödev kâğıdı.",
 "V02": "İki tablet: solda kilit simgeli, başlıklı, kaynakça kutulu düzenli sayfa; sağda ünlemli sarı, kırmızı, mavi reklam pencereleri.",
 "V03": "Masada soldan sağa: ansiklopedi takımı, kağnı ve bayrak resimli kitap, yemek kitabı, çizgi roman; yanında Ali.",
 "V04": "Üç açık kitap: büyük resimli birkaç satırlı; küçük resimli orta yoğunlukta; resimsiz sık satırlı kalın.",
 "V05": "Üç kare: dede kulaklıkla telefondan dinliyor; Zeynep serviste tablette okuyor; Can masada basılı kitaba not alıyor.",
 "V06": "Serviste Elif; saatte 15 dakikalık yeşil dilim; yanındaki koltukta ince dergi ve kalın roman.",
 "V07": "Gazete bayii: gazete, gezegenli, toplu, bulmacalı, balonlu dergiler; Ali; esnaf.",
 "V08": "Sütun grafik, dört kitabın oyları: 12, 7, 4, 9.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
RF = "Görselde Defne, okul kütüphanesinde bir rafın önünde durmaktadır. Elinde Millî Mücadele konulu proje ödevi kâğıdı (üstünde bayrak) vardır. Rafın üst katında soldan sağa ansiklopedi takımı, romanlar ve dergiler; alt katında ince şiir kitapları, bir çizgi roman ve bir başka kitap bulunmaktadır.\n\n"
TB = "Görselde yan yana iki tablet ekranı vardır. Soldaki ekranda adres çubuğunda kilit simgesi bulunan, düzgün başlıklı ve altında kaynakça bölümü olan bir sayfa açıktır. Sağdaki ekranda ise yazının üstünü kapatan, ünlem işaretli sarı, kırmızı ve mavi reklam pencereleri vardır; kaynak bölümü yoktur.\n\n"
MS = "Görselde Ali, Millî Mücadele konulu proje ödevi için masadaki materyallere bakmaktadır. Masada soldan sağa: 1 kalın bir ansiklopedi takımı, 2 kapağında kağnı ve bayrak resmi olan bir belgesel kitap, 3 kapağında tencere resmi olan bir yemek kitabı, 4 renkli bir çizgi roman vardır.\n\n"
DZ = "Görselde açık hâlde üç kitap vardır: 1. kitapta sayfanın çoğu büyük bir resimle kaplıdır, yalnızca birkaç satır yazı vardır; 2. kitapta küçük bir resim ve orta yoğunlukta yazı vardır; 3. kitapta hiç resim yoktur, sayfalar küçük puntolu sık satırlarla doludur.\n\n"
ER = "Görselde üç kare vardır: 1. karede gözleri zayıf olan dede, kulaklığıyla telefondan sesli kitap dinlemektedir. 2. karede Zeynep, okul servisinde tablette e-kitap okumaktadır. 3. karede Can, masasında basılı bir kitap okumakta ve kitaba yapışkan notlar yapıştırmaktadır.\n\n"
SR = "Görselde Elif okul servisinde oturmaktadır. Duvardaki saatte yolculuğun 15 dakika sürdüğünü gösteren yeşil bir dilim vardır. Elif'in yanındaki koltukta okumak için seçebileceği iki materyal durmaktadır: ince bir dergi ve 400 sayfalık kalın bir roman.\n\n"
BY = "Görselde bir gazete bayii vardır. Tezgâhta soldan sağa bir gazete, kapağında gezegen olan bir bilim dergisi, kapağında futbol topu olan bir spor dergisi, kapağında bulmaca ızgarası olan bir bulmaca dergisi ve kapağında balonlar olan bir çocuk dergisi durmaktadır. Ali tezgâhın önünde, esnaf ise yanındadır.\n\n"
GR = "Grafikte 7/A sınıfının kitap kulübünde okunacak kitap için yapılan oylamanın sonuçları verilmiştir. Sütunlar soldan sağa \"Çanakkale Günlüğü\" (12 oy), \"Uzay Yolcuları\" (7 oy), \"Bilmeceler\" (4 oy) ve \"Kayıp Harita\" (9 oy) kitaplarına aittir."
S = []
S.append(Q("K", ["görselli", "amaç"], "resim", R + RF + "<b>Defne'nin ödevi için öncelikle yararlanması gereken materyal hangisidir?</b>",
  ["Ansiklopedi takımı", "Çizgi roman", "İnce şiir kitapları", "Dergiler"], "A", "Materyal okuma amacına göre seçilir.", "Proje ödevi bilgi gerektirir.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan seçim: eğlence amaçlıdır.", "C": "Amaca uymayan seçim: duygu odaklıdır.", "D": "Amaca uymayan seçim: kapsamlı bilgi vermez."}, beceri="amaca uygun materyal", mantik="K2 amaç", **V("V01")))
S.append(Q("O", ["görselli", "güvenilirlik"], "resim", R + TB + "<b>Soldaki sayfanın daha güvenilir olduğunu gösteren ipuçları hangisinde birlikte verilmiştir?</b>",
  ["Kilit simgesi ve kaynakça bölümü", "Renkli pencereler ve ünlemler", "Ekranın büyüklüğü ve rengi", "Reklam sayısı ve yazı uzunluğu"], "A", "Güvenli bağlantı ve kaynak gösterme güvenilirlik ölçütüdür.", "Kilit ve kaynakça soldadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güvensizlik işaretidir.", "C": "Doğru ama ilgisiz: ölçüt değildir.", "D": "Ters ilişki: reklam güvenilirliği düşürür."}, beceri="güvenilirlik ölçütü", mantik="K5 güvenilirlik", sabit_sira=True, **V("V02")))
S.append(Q("Z", ["görselli", "güvenilirlik", "öncüllü"], "resim", R + TB + "I. Sağdaki sayfada bilginin nereden alındığı belirtilmemiştir.\nII. Sağdaki sayfadaki pencereler okurun dikkatini dağıtabilir.\nIII. Soldaki sayfadaki bilgilerin hepsinin doğru olduğu kesindir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "Güvenilirlik ipuçları kesinlik değil olasılık verir.", "Kaynak yok, reklam dağıtır; III aşırı genellemedir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: kesinlik yoktur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "amaç", "bağlam"], "resim", R + MS + "<b>Ali'nin ödevine en uygun materyal ve nedeni hangisidir?</b>",
  ["2; konuya doğrudan odaklanan, fotoğraflarla desteklenmiş bilgi içerir.", "3; resimli olduğu için okuması kolaydır.", "4; renkli olduğu için ilgi çekicidir.", "1; en kalın materyaldir."], "A", "Amaca en uygun materyal konuya doğrudan odaklanandır.", "Kağnı ve bayrak Millî Mücadele'yi gösterir.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan seçim: konu dışıdır.", "C": "Amaca uymayan seçim: eğlence amaçlıdır.", "D": "Aşırı genelleme: kalınlık ölçüt değildir."}, beceri="en uygun materyal", mantik="K3 en uygun", **V("V03")))
S.append(Q("O", ["görselli", "amaç", "olumsuz"], "resim", R + MS + "<b>Ali'nin ödevi için kullanması en az uygun olan materyal hangisidir?</b>",
  ["3", "1", "2", "4"], "A", "Konuyla ilgisi olmayan materyal en az uygundur.", "Yemek kitabı konu dışıdır.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan seçim yanlış belirlenmiş: ansiklopedi bilgi verir.", "C": "Amaca uymayan seçim yanlış belirlenmiş: en uygunudur.", "D": "Amaca uymayan seçim yanlış belirlenmiş: tarihî çizgi roman olabilir."}, beceri="olumsuz seçim", mantik="K4 olumsuz", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "düzey"], "resim", R + DZ + "<b>7. sınıf öğrencisi Zeynep'in kendi düzeyine uygun bir okuma için seçmesi gereken kitap hangisidir?</b>",
  ["2", "1", "3", "1 ve 3"], "A", "Materyal okurun düzeyine uygun olmalıdır.", "Orta yoğunluk 7. sınıfa uygundur.", "Doğru cevap A'dır.",
  {"B": "Düzeye uymayan seçim: küçük çocuklar içindir.", "C": "Düzeye uymayan seçim: ileri düzeydir.", "D": "Düzeye uymayan seçim: ikisi de uygun değildir."}, beceri="düzeye uygun seçim", mantik="K6 düzey", sabit_sira=True, **V("V04")))
S.append(Q("K", ["görselli", "düzey", "bağlam"], "resim", R + DZ + "Ece, 5 yaşındaki kardeşine yatmadan önce kitap okuyacaktır.\n\n<b>Ece'nin seçmesi gereken kitap ve nedeni hangisidir?</b>",
  ["1; büyük resimleri ve az yazısıyla küçük çocuğun ilgisini çeker ve anlaşılır olur.", "3; çok bilgi içerdiği için kardeşini geliştirir.", "2; Ece'nin kendi düzeyine uygundur.", "3; resimsiz olduğu için kardeşi dikkatini dağıtmaz."], "A", "Seçim dinleyecek okurun düzeyine göre yapılır.", "Büyük resim, az yazı.", "Doğru cevap A'dır.",
  {"B": "Düzeye uymayan seçim: ileri düzeydir.", "C": "Okur dikkate alınmamış: Ece değil kardeşi dinleyecektir.", "D": "Ters ilişki: resim ilgi çeker."}, beceri="okura göre seçim", mantik="K7 okur", baglam=True, **V("V04")))
S.append(Q("O", ["görselli", "erişim"], "resim", R + ER + "<b>Karelerdeki kişilerin materyal seçimleri hangi ölçüte dayanmaktadır?</b>",
  ["Kişisel ihtiyaç ve okuma ortamı", "Materyalin fiyatı", "Materyalin rengi", "Arkadaşlarının önerisi"], "A", "Materyal türü ihtiyaca ve ortama göre seçilir.", "Göz sorunu, yolculuk, not alma.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: görselde yoktur.", "C": "Doğru ama ilgisiz: ölçüt değildir.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="ölçüt belirleme", mantik="K8 ihtiyaç", **V("V05")))
S.append(Q("Z", ["görselli", "erişim", "uzun şıklı"], "resim", R + ER + "<b>Karelerle ilgili aşağıdaki eşleştirmelerden hangisi doğrudur?</b>",
  ["3. kare: Okuduklarına not alarak ders çalışmak isteyen biri için basılı kitap uygundur.", "1. kare: Gözleri zayıf olan biri için küçük puntolu basılı kitap en uygundur.", "2. kare: Serviste okumak için en uygun materyal kalın bir ansiklopedidir.", "3. kare: Not almak isteyen biri için yalnızca sesli kitap uygundur."], "A", "Materyal ihtiyaca uymalıdır.", "Yapışkan notlar basılı kitabı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gözü zayıf olana sesli kitap uygundur.", "C": "Ters ilişki: taşınabilir e-kitap uygundur.", "D": "Ters ilişki: not için basılı uygundur."}, beceri="durum-materyal eşleştirme", mantik="K10 eşleştirme", **V("V05")))
S.append(Q("K", ["görselli", "süre"], "resim", R + SR + "<b>Elif'in yolculuk süresine uygun materyal seçimi ve gerekçesi hangisidir?</b>",
  ["İnce dergi; 15 dakikada bir yazıyı bitirebilir.", "Kalın roman; uzun olduğu için daha çok şey öğrenir.", "Kalın roman; yolculuk çok uzundur.", "İkisini de aynı anda okumalıdır."], "A", "Okuma süresi materyal seçimini etkiler.", "15 dakikalık dilim, ince dergi.", "Doğru cevap A'dır.",
  {"B": "Süre dikkate alınmamış: 15 dakika kısadır.", "C": "Görsel yanlış okunmuş: süre kısadır.", "D": "Doğru ama ilgisiz: uygulanamaz."}, beceri="süreye uygun seçim", mantik="K13 süre", **V("V06")))
S.append(Q("O", ["görselli", "ilgi"], "resim", R + BY + "Ali, gökyüzünü gözlemlemeyi ve gezegenler hakkında okumayı çok sevmektedir.\n\n<b>Ali'nin ilgisine uygun dergi hangisidir?</b>",
  ["Kapağında gezegen olan dergi", "Kapağında futbol topu olan dergi", "Kapağında bulmaca ızgarası olan dergi", "Kapağında balonlar olan dergi"], "A", "Seçim okurun ilgi alanına göre yapılır.", "Gezegen simgesi bilim dergisidir.", "Doğru cevap A'dır.",
  {"B": "İlgiye uymayan seçim: spordur.", "C": "İlgiye uymayan seçim: bulmacadır.", "D": "İlgiye uymayan seçim: küçük çocuklar içindir."}, beceri="ilgiye göre seçim", mantik="K9 ilgi", baglam=True, **V("V07")))
S.append(Q("Z", ["görselli", "ilgi", "öncüllü"], "resim", R + BY + "I. Bayideki materyaller farklı ilgi alanlarına seslenmektedir.\nII. Güncel olayları izlemek isteyen biri için gazete uygundur.\nIII. Bulmaca dergisi bilimsel araştırma için en uygun kaynaktır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Her materyalin amacı farklıdır.", "Bulmaca dergisi eğlence amaçlıdır.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan seçim: III yanlıştır.", "C": "Amaca uymayan seçim: III yanlıştır.", "D": "Amaca uymayan seçim: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1b bayi öncül", sabit_sira=True, **V("V07")))
S.append(Q("K", ["grafikli", "oylama"], "grafik", GR + "\n\n<b>Grafiğe göre kulüpte okunacak kitap ve aldığı oyun toplam oya oranı hangisidir?</b>",
  ["Çanakkale Günlüğü; toplam 32 oyun %37,5'i", "Kayıp Harita; toplam 32 oyun %28'i", "Çanakkale Günlüğü; toplam 30 oyun %40'ı", "Uzay Yolcuları; toplam 32 oyun %22'si"], "A", "En çok oyu alan seçilir; oran hesaplanır.", "12/32 = 0,375.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: ikincidir.", "C": "İşlem hatası: toplam 32'dir.", "D": "Görsel yanlış okunmuş: üçüncüdür."}, beceri="grafik okuma ve oran", mantik="K15 grafik", **V("V08")))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. \"Kayıp Harita\" ile \"Uzay Yolcuları\"nın oyları toplamı, \"Çanakkale Günlüğü\"nün oyundan fazladır.\nII. En az oyu alan kitap, en çok oyu alanın üçte biri kadar oy almıştır.\nIII. İkinci sırada \"Uzay Yolcuları\" vardır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Değerler karşılaştırılır.", "9 + 7 = 16 > 12; 4 = 12/3; ikinci Kayıp Harita.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: ikinci 9 oyludur.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="grafik öncül", mantik="K16 öncül grafik", sabit_sira=True, **V("V08")))
T1 = "Deniz, Çanakkale Savaşı hakkında bir sunum hazırlayacaktır. İnternette arama yaptığında bir tarih profesörünün üniversite sayfasında yayımladığı makaleye, adı belli olmayan birinin kişisel bloğuna ve bir sosyal medya paylaşımına ulaşmıştır."
S.append(Q("Z", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Deniz'in sunumu için öncelikle yararlanması gereken kaynak hangisidir?</b>",
  ["Tarih profesörünün makalesi", "Kişisel blog", "Sosyal medya paylaşımı", "Üçü de eşit derecede güvenilirdir."], "A", "Yazarı belli, uzman kaynak güvenilirdir.", "Profesör, üniversite sayfası.", "Doğru cevap A'dır.",
  {"B": "Güvenilirlik dikkate alınmamış: yazarı belirsiz.", "C": "Güvenilirlik dikkate alınmamış: denetimsiz.", "D": "Aşırı genelleme: güvenilirlik farklıdır."}, beceri="kaynak güvenilirliği", mantik="K11 kaynak", sabit_sira=True, baglam=True))
T2 = "İyi bir okur, eline geçen her metni okumaz; neden okuyacağını bilir ve materyalini buna göre seçer. Bilgi edinmek isteyen kaynağın güvenilirliğine, eğlenmek isteyen ilgisine, zamanı kısıtlı olan materyalin uzunluğuna bakar."
S.append(Q("K", ["metin", "ana fikir"], "metin", T2 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Materyal seçimi okuma amacına ve koşullarına göre yapılmalıdır.", "Her metin okunmaya değerdir.", "Yalnızca eğlenceli metinler okunmalıdır.", "Uzun metinler her zaman daha yararlıdır."], "A", "Metin seçimin amaca bağlılığını anlatır.", "'Neden okuyacağını bilir.'", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: her metin okunmaz.", "C": "Aşırı genelleme: amaç farklı olabilir.", "D": "Aşırı genelleme: dayanaksızdır."}, beceri="ana fikir", mantik="K12 ana fikir"))
T3 = "(I) Ödevim için ansiklopediden yararlandım. (II) Yolda dinlemek için sesli kitap indirdim. (III) Kardeşime resimli bir masal kitabı aldım. (IV) Sınava hazırlanmak için en kalın kitabı seçtim çünkü kalın kitaplar her zaman daha iyidir."
S.append(Q("O", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerin hangisinde materyal seçimi yanlış bir ölçüte dayandırılmıştır?</b>",
  ["IV", "I", "II", "III"], "A", "Kalınlık tek başına ölçüt değildir.", "'Her zaman daha iyidir' aşırı genellemedir.", "Doğru cevap A'dır.",
  {"B": "Uygun ölçüt: amaç.", "C": "Uygun ölçüt: ortam.", "D": "Uygun ölçüt: okurun düzeyi."}, beceri="yanlış ölçüt", mantik="K17 yanlış ölçüt"))
T4 = "Selin, \"Kutup bölgelerinde iklim değişikliği\" konulu bir araştırma yapacaktır."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T4 + "\n\n<b>Selin'in materyal seçimini en doğru yönettiği seçenek hangisidir?</b>",
  ["Bilimsel kurumların yayınlarını ve güncel tarihli bilim dergilerini seçip yayın tarihlerini ve yazarlarını kontrol etmek", "İlk bulduğu internet sayfasındaki bilgileri doğrudan kullanmak", "Yalnızca kutup hayvanlarının fotoğraflarının olduğu bir çocuk kitabı okumak", "Yıllar önce yayımlanmış bir gezi romanından bilgileri almak"], "A", "Araştırmada güncellik, güvenilirlik ve uygunluk birlikte gözetilir.", "Kurum, güncel tarih, yazar kontrolü.", "Doğru cevap A'dır.",
  {"B": "Güvenilirlik dikkate alınmamış.", "C": "Düzeye uymayan seçim.", "D": "Güncellik dikkate alınmamış."}, beceri="çok ölçütlü seçim", mantik="K18 çok ölçüt", baglam=True))
T5 = "Can, dergide okuduğu bir yazının altında \"Kaynak: Dünya Sağlık Örgütü, 2026\" ifadesini görmüştür."
S.append(Q("K", ["metin", "çıkarım"], "metin", T5 + "\n\n<b>Bu ifade Can'a materyal hakkında hangi bilgiyi verir?</b>",
  ["Yazıdaki bilginin uluslararası bir kuruma dayandığını ve güncel olduğunu", "Yazının bir şiir olduğunu", "Derginin fiyatını", "Yazarın kaç yaşında olduğunu"], "A", "Kaynakça güvenilirlik ve güncellik ipucudur.", "Kurum adı ve 2026 tarihi.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: tür bilgisi yoktur.", "C": "Doğru ama ilgisiz: fiyat yoktur.", "D": "Doğru ama ilgisiz: yaş bilgisi yoktur."}, beceri="kaynak bilgisi", mantik="K19 kaynakça", baglam=True))
T6 = "Ayşe, tatil boyunca hem eğlenmek hem de yeni kelimeler öğrenmek istemektedir."
S.append(Q("O", ["metin", "bağlam"], "metin", T6 + "\n\n<b>Ayşe'nin iki amacını birlikte karşılayacak en uygun materyal hangisidir?</b>",
  ["Düzeyine uygun, sürükleyici bir macera romanı", "Telefon rehberi", "Bir matematik formül kitabı", "Hiç yazısı olmayan bir fotoğraf albümü"], "A", "Materyal birden çok amacı karşılayabilir.", "Roman hem eğlendirir hem söz varlığını geliştirir.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan seçim: eğlendirmez.", "C": "Amaca uymayan seçim: kelime öğretmez.", "D": "Amaca uymayan seçim: kelime öğretmez."}, beceri="çok amaçlı seçim", mantik="K20 çok amaç"))
O = []
O.append(M("K", "resim", R + MS.strip(),
  [("a", "Ali'nin ödevi için materyalleri en uygundan en az uygun olana doğru sıralayınız.", "2 - 1 - 4 - 3 (2 ve 1'in yeri gerekçeyle değişebilir)", 6),
   ("b", "En uygun materyali seçme gerekçenizi iki ölçüte dayandırarak yazınız.", "Örnek: Konuya doğrudan odaklanır; fotoğraflarla desteklenmiş güvenilir bilgi verir.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her ölçüt 3.", "Seçim yapılmamış.", **W("V03")))
O.append(M("O", "resim", R + TB.strip(),
  [("a", "İki sayfayı güvenilirlik bakımından karşılaştırıp iki ölçüt yazınız.", "Kilit/güvenli bağlantı; kaynakça; reklam olmaması", 6),
   ("b", "Bir internet sayfasının güvenilirliğini sınamak için iki soru yazınız.", "Örnek: Yazarı kim? Bilgi hangi kaynağa dayanıyor?", 6)],
  "a ve b doğru: 12 puan.", "a her ölçüt 3; b her soru 3.", "Karşılaştırma yapılamamış.", **W("V02")))
O.append(M("O", "grafik", GR,
  [("a", "Toplam oy sayısını ve en çok oy alan kitabın oranını yazınız.", "32 oy; Çanakkale Günlüğü %37,5", 6),
   ("b", "Grafiği değerlendirip kulübün bir sonraki ay için seçim yapmasına yönelik bir öneri yazınız.", "Örnek: İkinci sıradaki Kayıp Harita sonraki ay okunabilir.", 6)],
  "a ve b doğru: 12 puan.", "a her bilgi 3; b 6.", "Grafik okunamamış.", **W("V08")))
O.append(M("Z", "resim", R + ER.strip(),
  [("a", "Üç karedeki kişilerin seçtiği materyal türlerini ve ihtiyaçlarını yazınız.", "Dede: sesli kitap (göz) · Zeynep: e-kitap (yolculuk) · Can: basılı kitap (not alma)", 5),
   ("b", "Kendi okuma alışkanlığınıza en uygun materyal türünü nedeniyle yazınız.", "Kişisel ihtiyaçla gerekçelendirilmiş seçim", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Materyaller belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "\"Millî Mücadele'de Anadolu kadını\" konulu bir proje ödevi hazırlayacağınızı düşününüz. Bu ödev için okuma materyallerinizi nasıl seçeceğinizi anlatan bir yazı yazınız. Yazınızda hangi tür materyallere (kitap, ansiklopedi, internet, dergi, belgesel) başvuracağınızı, bu materyalleri seçerken kullanacağınız en az üç ölçütü (amaç, güvenilirlik, güncellik, düzey, süre vb.) ve bir materyali neden kullanmayacağınızı açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Materyal türleri 8; üç ölçüt (her biri 6) 18; ölçütlerin gerekçelendirilmesi 9; elenen materyal ve nedeni 7; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Materyal türlerini, en az üç seçim ölçütünü ve elenen materyalin nedenini açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O1", "Materyal Seçimi", S, O, kok)
