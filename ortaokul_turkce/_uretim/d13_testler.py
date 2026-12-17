"""T.D.5.13 · Dinlediğinin/izlediğinin anahtar kelimelerini belirlemeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.13"; MET = "Dinlediğinin/izlediğinin anahtar kelimelerini belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · dinlediğinin/izlediğinin anahtar kelimeleri"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.13/"
ETIKETLI = {}
TARIF = {
 "V01": "Televizyonda deniz: suda şişe ve poşetler, balık; kıyıda eğilmiş Emre, yanında çöp kutusu.",
 "V02": "Yazısız şema: güneş, denizden yükselen buhar okları, bulut, yağmur, dağdan denize inen ok.",
 "V03": "Gece gökyüzü: çizgilerle birleştirilmiş Büyükayı yıldızları, hilal; teleskopla bakan Can.",
 "V04": "Tablette orman: ağaçlar, çimende tavşan, mantarlar, çiçekte arı, gökte kuşlar.",
 "V05": "Gece odada uyuyan çocuk; yanda saat, komodinde ters çevrilmiş telefon; pencerede ay.",
 "G01": "Sütun grafik: 5-A sınıfının anahtar kelimeyi belirlerken yararlandığı ipucu: sık tekrar 9, ses vurgusu 7, ekrandaki yazı 5, görüntü 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D13_G01.png", ["Sık tekrar", "Ses vurgusu", "Ekrandaki yazı", "Görüntü"], [9, 7, 5, 3], "Anahtar kelimeyi belirlerken yararlanılan ipucu", 11, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
def D(m): return R + "Resimdeki karenin bulunduğu videoda şu sözler dinlenmektedir:\n\n\"" + m + "\"\n\n"
T1 = "Her yıl denizlere milyonlarca ton plastik atık karışıyor. Bu plastik atıklar, balıkların ve diğer deniz canlılarının yaşamını tehdit ediyor. Kıyılarda çöp toplayan gönüllüler, denizlerin korunmasına büyük katkı sağlıyor."
T2 = "Güneşin ısıttığı deniz suyu buharlaşarak gökyüzüne yükselir. Su buharı soğuyunca bulutları oluşturur. Bulutlardan düşen yağmur, dağlardan akarsulara, oradan da yeniden denize ulaşır. Bu sürekli dolaşıma su döngüsü denir."
T3 = "Açık bir gecede gökyüzüne baktığımızda binlerce yıldız görürüz. Bazı yıldızlar bir araya gelerek takımyıldızları oluşturur. Büyükayı takımyıldızı bunlardan biridir. Teleskopla bu yıldızları daha ayrıntılı gözlemleyebiliriz."
T4 = "Orman ekosisteminde ağaçlar, mantarlar, tavşanlar, arılar ve kuşlar birbirine bağlı yaşar. Arılar çiçekleri tozlaştırır, tavşanlar otlarla beslenir, mantarlar ise çürüyen yaprakları toprağa karıştırır. Ekosistemdeki her canlı ötekilerin yaşamını etkiler."
T5 = "Sağlıklı bir uyku için her gece aynı saatte yatmak gerekir. Uyumadan önce telefon ve tablet gibi ekranlardan uzak durmak, beynin dinlenmesini kolaylaştırır. Çocukların her gece en az dokuz saat uyuması önerilir."
G1 = "5-A sınıfındaki 24 öğrenciye, bir belgeselin anahtar kelimelerini belirlerken en çok hangi ipucundan yararlandıkları soruldu; her öğrenci bir ipucu seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "anahtar kelime"], "resim", D(T1) + "<b>Dinlenen metnin anahtar kelimeleri aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
  ["deniz, plastik atık, deniz canlıları, gönüllü", "her yıl, milyonlarca, büyük, katkı", "balık, kıyı, ton, yıl", "bu, ve, diğer, oradan"], "A", "Anahtar kelimeler, metnin konusunu en iyi yansıtan sözcüklerdir.", "Metin denizlere karışan plastik atıkların canlılara zararını ve gönüllülerin katkısını anlatır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: konuyu yansıtmaz.", "C": "Eksik adım: konunun temelini vermez.", "D": "Karıştırılan kavram: işlev sözcükleridir."}, beceri="anahtar kelime belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "başlık"], "resim", D(T1) + "<b>Anahtar kelimelerden yararlanılarak bu video için verilebilecek en uygun başlık hangisidir?</b>",
  ["Denizlerimizi Plastik Atıklardan Koruyalım", "Balık Tutmanın Püf Noktaları", "Yaz Tatilinde Sahil Eğlencesi", "Denizde Yüzme Kuralları"], "A", "Başlık, anahtar kelimelerden yola çıkılarak oluşturulur.", "Deniz, plastik atık ve koruma anahtar kavramlardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: balık tutma anlatılmaz.", "C": "Doğru ama ilgisiz: eğlence anlatılmaz.", "D": "Doğru ama ilgisiz: yüzme anlatılmaz."}, beceri="anahtar kelimeden başlık", mantik="K5 başlık", **V("V01")))
S.append(Q("K", ["görselli", "metin", "kavram"], "resim", D(T2) + "<b>Dinlenen metnin anahtar kelimeleri aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
  ["buharlaşma, bulut, yağmur, su döngüsü", "güneş, gökyüzü, oradan, yeniden", "deniz, dağ, soğuyunca, düşen", "sürekli, denir, ısıttığı, yükselir"], "A", "Anahtar kelimeler, metindeki temel kavramlardır.", "Metin su döngüsünün aşamalarını anlatır: buharlaşma, bulut, yağmur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: işlev sözcükleri vardır.", "C": "Eksik adım: süreç kavramları eksiktir.", "D": "Karıştırılan kavram: eylem ekleri ve yardımcı sözcüklerdir."}, beceri="kavram belirleme", mantik="K11 kavram", **V("V02")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D(T2) + "<b>Aşağıdaki sözcüklerden hangisi bu metnin anahtar kelimesi <u>olamaz</u>?</b>",
  ["yeniden", "su döngüsü", "buharlaşma", "bulut"], "A", "Anahtar kelime konuyu taşır; zaman ve bağlantı sözcükleri anahtar kelime olmaz.", "\"Yeniden\" konuyu yansıtmaz.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konunun adıdır.", "C": "Ters ilişki: sürecin aşamasıdır.", "D": "Ters ilişki: sürecin aşamasıdır."}, beceri="anahtar kelime olmayan", mantik="K3 olumsuz", **V("V02")))
S.append(Q("K", ["görselli", "metin", "görsel-metin"], "resim", D(T3) + "<b>Hem karede çizgilerle gösterilen hem de metinde anahtar kelime olan kavram hangisidir?</b>",
  ["Takımyıldız", "Gece", "Ay", "Gözlemci"], "A", "Görüntüde öne çıkarılan ve metinde vurgulanan kavram anahtar kelimedir.", "Karede yıldızlar çizgiyle birleştirilmiştir; metinde \"takımyıldız\" iki kez geçer.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: metinde ana kavram değildir.", "C": "Eksik adım: metinde geçmez.", "D": "Eksik adım: metinde geçmez."}, beceri="görsel-metin ilişkisi", mantik="K7c karşılaştırma", **V("V03")))
S.append(Q("O", ["görselli", "metin", "seçme"], "resim", D(T3) + "<b>Bu videonun konusunu en iyi yansıtan anahtar kelimeler hangileridir?</b>",
  ["yıldız, takımyıldız, Büyükayı, teleskop", "açık, binlerce, biri, ayrıntılı", "gece, bakmak, görmek, gelmek", "gökyüzü, araya, bunlardan, daha"], "A", "Anahtar kelimeler konuyu bütün olarak yansıtmalıdır.", "Metin yıldızları, takımyıldızları ve teleskopla gözlemi anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: niteleme sözcükleridir.", "C": "Karıştırılan kavram: genel eylemlerdir.", "D": "Eksik adım: işlev sözcükleri vardır."}, beceri="anahtar kelime seçme", mantik="K4 seçme", **V("V03")))
S.append(Q("K", ["görselli", "metin", "ana kavram"], "resim", D(T4) + "<b>Metindeki bütün canlıları kapsayan ve en önemli anahtar kelime olan kavram hangisidir?</b>",
  ["Ekosistem", "Tavşan", "Mantar", "Arı"], "A", "En kapsayıcı anahtar kelime, diğerlerini içine alan kavramdır.", "Tüm canlılar \"orman ekosistemi\" içinde birbirine bağlıdır; ekosistem iki kez geçer.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek bir canlıdır.", "C": "Eksik adım: tek bir canlıdır.", "D": "Eksik adım: tek bir canlıdır."}, beceri="kapsayıcı anahtar kelime", mantik="K8 ana kavram", **V("V04")))
S.append(Q("O", ["görselli", "metin", "eksik"], "resim", D(T4) + "Selin videoyu izlerken yalnızca \"arı, çiçek, tozlaştırmak\" sözcüklerini not aldı.\n\n<b>Selin'in notlarında eksik kalan en önemli anahtar kelime hangisidir?</b>",
  ["Ekosistem", "Kuş", "Toprak", "Yaprak"], "A", "Notlarda konunun ana kavramı bulunmalıdır.", "Selin yalnızca bir ayrıntıyı not almış; konunun ana kavramı ekosistemi atlamıştır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ayrıntıdır.", "C": "Eksik adım: ayrıntıdır.", "D": "Eksik adım: ayrıntıdır."}, beceri="eksik anahtar kelime", mantik="K13b eksik", **V("V04")))
S.append(Q("K", ["görselli", "metin", "anahtar kelime"], "resim", D(T5) + "<b>Aşağıdakilerden hangisi bu metnin anahtar kelimelerinden biridir?</b>",
  ["Uyku", "Tablet", "Gece", "Beyin"], "A", "Anahtar kelime metnin konusunu taşır.", "Metin sağlıklı uykuyu anlatır; \"uyku\" ve \"uyumak\" sözcükleri tekrar eder.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: örnek olarak geçen bir araçtır.", "C": "Eksik adım: zaman ayrıntısıdır.", "D": "Eksik adım: bir kez geçen ayrıntıdır."}, beceri="anahtar kelime belirleme", mantik="K4b tekrar", **V("V05")))
S.append(Q("O", ["görselli", "metin", "not"], "resim", D(T5) + "<b>Anahtar kelimelerle alınmış en uygun not aşağıdakilerden hangisidir?</b>",
  ["Sağlıklı uyku: her gece aynı saat, ekransız, en az 9 saat", "Telefon ve tablet güzel araçlardır.", "Gece ay çok parlak olur.", "Beyin dinlenir, kolaylaşır, önerilir."], "A", "Anahtar kelimelerle not, metnin ana bilgilerini kısaca toplar.", "A, metnin üç önemli önerisini anahtar kelimelerle verir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: metnin iletisini yansıtmaz.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Eksik adım: anlamsız bir dizidir."}, beceri="anahtar kelimeyle not", mantik="K5c not", **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin en çok yararlandığı ipucu hangisidir?</b>",
  ["Sık tekrar", "Ses vurgusu", "Ekrandaki yazı", "Görüntü"], "A", "En yüksek sütun en çok tercihi gösterir.", "Sık tekrar 9 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 7'dir.", "C": "Grafik okuma hatası: 5'tir.", "D": "Grafik okuma hatası: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Ses vurgusundan ve ekrandaki yazıdan yararlananların toplamı kaçtır?</b>",
  ["12", "10", "14", "16"], "A", "İki sütunun değeri toplanır.", "7 + 5 = 12", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başka sütunların toplamıdır.", "C": "Karıştırılan kavram: başka sütunların toplamıdır.", "D": "Karıştırılan kavram: tekrar ve vurgu toplamıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Sık tekrardan yararlananlar, görüntüden yararlananların üç katıdır.\nII. Öğrencilerin yarısından fazlası sık tekrardan ya da ses vurgusundan yararlanmıştır.\nIII. Ekrandaki yazıdan yararlananlar, ses vurgusundan yararlananlardan fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "9 = 3 × 3 (I doğru). 9 + 7 = 16 > 12 (II doğru). 5 < 7 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul radyosunda şu metin dinlendi: \"Bisiklet sürerken kask takmak hayat kurtarır. Kask, düşme anında başımızı darbelere karşı korur. Ayrıca bisikletin ön ve arka lambaları, akşam saatlerinde sürücünün görülmesini sağlar. Kask ve lamba, güvenli sürüşün vazgeçilmezleridir.\"\n\n<b>Aşağıdakilerden hangisi metnin anahtar kelimelerini ve bunların seçilme gerekçesini doğru vermektedir?</b>",
  ["Bisiklet, kask, lamba, güvenli sürüş; çünkü bu sözcükler metinde tekrar eder ve metnin konusunu oluşturur.", "Hayat, ayrıca, akşam; çünkü bu sözcükler metnin başında, ortasında ve sonunda yer alır.", "Baş, darbe, ön, arka; çünkü bu sözcükler kısa ve akılda kalıcıdır.", "Takmak, korur, sağlar; çünkü metinde en çok eylem bildiren sözcükler önemlidir."], "A", "Anahtar kelimeler konuyu taşıyan, tekrar eden ya da vurgulanan sözcüklerdir.", "Kask ve lamba ikişer kez geçer; metin bisiklette güvenli sürüşü anlatır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: yeri ölçüt değildir.", "C": "Aşırı genelleme: kısalık ölçüt değildir.", "D": "Karıştırılan kavram: eylemler konuyu taşımaz."}, beceri="anahtar kelime gerekçesi", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış belirleme"], "metin", "Dinlenen metin: \"Arılar, çiçeklerden topladıkları nektarı kovanlarında bala dönüştürür. Bir kovanda binlerce arı birlikte çalışır.\" Dört öğrenci anahtar kelimeleri şöyle belirledi:\n\nEge: arı, bal, kovan\nNil: arı, nektar, bal\nBerk: binlerce, birlikte, topladıkları\nAda: arı, kovan, nektar\n\n<b>Hangi öğrencinin belirlediği sözcükler metnin anahtar kelimeleri <u>değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Anahtar kelimeler konuyu taşıyan adlardır.", "Berk'in sözcükleri sayı, birliktelik ve eylem bildirir; konuyu yansıtmaz.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuyu yansıtır.", "C": "Ters ilişki: konuyu yansıtır.", "D": "Ters ilişki: konuyu yansıtır."}, beceri="yanlış belirleme", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Ece, izlediği bir belgeselin anahtar kelimelerini belirlerken şu adımları izleyecek; adımlar karışık verilmiştir:\n1. Not aldığı sözcüklerden konuyu en iyi yansıtanları seçer.\n2. Belgeseli dikkatle izler.\n3. Seçtiği anahtar kelimelerle belgeselin konusunu bir cümleyle yazar.\n4. Sık tekrarlanan ve vurgulanan sözcükleri not alır.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 1 - 3", "4 - 2 - 1 - 3", "2 - 1 - 4 - 3", "2 - 4 - 3 - 1"], "A", "İzleme, not alma, seçme ve kullanma sırası izlenir.", "İzle (2), not al (4), seç (1), konuyu yaz (3).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce izlenir.", "C": "Eksik adım: seçmeden önce not alınır.", "D": "Ters ilişki: konuyu yazmak seçimden sonradır."}, beceri="anahtar kelime süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Bir videonun anahtar kelimeleri, videodaki en uzun sözcüklerdir.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Bir videonun anahtar kelimeleri, konuyu en iyi yansıtan ve genellikle tekrar edilen ya da vurgulanan sözcüklerdir.\"", "\"Bir videonun anahtar kelimeleri, en kısa sözcüklerdir.\"", "\"Bir videonun anahtar kelimeleri, yalnızca ilk cümledeki sözcüklerdir.\"", "\"Bir videonun anahtar kelimeleri, en zor anlaşılan sözcüklerdir.\""], "A", "Anahtar kelimeler konuyu yansıtma ölçütüne göre seçilir.", "Sözcüğün uzunluğu, kısalığı ya da yeri ölçüt değildir.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: uzunluk ölçüt değildir.", "C": "Aşırı genelleme: yer ölçüt değildir.", "D": "Aşırı genelleme: zorluk ölçüt değildir."}, beceri="anahtar kelime ölçütü", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Anahtar kelimeler, dinlenen metnin konusunu en iyi yansıtan sözcüklerdir.\nII. Anahtar kelimeler çoğu zaman metinde tekrar edilir ya da vurgulanır.\nIII. \"ve, ile, ama\" gibi bağlaçlar anahtar kelime olarak seçilir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Anahtar kelimeler konuyu taşır; bağlaçlar konu taşımaz.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="anahtar kelime bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "uygulama", "konu çıkarma"], "metin", "Can, izlediği bir videonun anahtar kelimelerini şöyle not aldı: \"deprem, deprem çantası, su, el feneri, toplanma alanı\"\n\n<b>Bu anahtar kelimelere göre videonun konusu en çok hangisidir?</b>",
  ["Depreme karşı hazırlıklı olmak", "Kamp malzemelerini seçmek", "Su tasarrufu yapmak", "Elektrik kesintisinde ne yapılacağı"], "A", "Anahtar kelimeler birlikte düşünülerek konu bulunur.", "Bütün sözcükler deprem hazırlığıyla ilgilidir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: deprem ve toplanma alanı açıklanmaz.", "C": "Eksik adım: yalnızca bir sözcüğe dayanır.", "D": "Eksik adım: yalnızca bir sözcüğe dayanır."}, beceri="anahtar kelimeden konu", mantik="K7b uygulama", baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "anahtar kelime"], "metin", "Dinlenen metin: \"Kitap okumak, hayal gücümüzü geliştirir. Kitap okuyan çocuklar yeni sözcükler öğrenir ve kendini daha iyi ifade eder.\"\n\n<b>Bu metnin en önemli anahtar kelimesi hangisidir?</b>",
  ["Kitap okumak", "Çocuklar", "Daha iyi", "Yeni"], "A", "En çok tekrar eden ve konuyu taşıyan sözcük en önemli anahtar kelimedir.", "\"Kitap okumak\" iki kez geçer ve konunun kendisidir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: konunun kendisi değildir.", "C": "Karıştırılan kavram: niteleme sözüdür.", "D": "Karıştırılan kavram: niteleme sözüdür."}, beceri="en önemli anahtar kelime", mantik="K9 ayırt etme", baglam=False))

O = []
O.append(M("K", "resim", D(T1),
  [("a", "Dinlenen metnin dört anahtar kelimesini yazınız.", "deniz, plastik atık, deniz canlıları, gönüllü (koruma)", 6),
   ("b", "Bu anahtar kelimeleri kullanarak metnin konusunu bir cümleyle yazınız.", "Örnek: Denizlere karışan plastik atıklar deniz canlılarına zarar verir; gönüllüler denizleri korur.", 6)],
  "a ve b doğru: 12 puan.", "a'da her kelime 1,5; b 6 puan.", "Anahtar kelimeler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", D(T2),
  [("a", "Metnin anahtar kelimelerini su döngüsündeki sırasına göre yazınız.", "buharlaşma → bulut → yağmur → akarsu → deniz", 6),
   ("b", "Bu anahtar kelimeleri seçerken hangi ipuçlarından yararlandığınızı yazınız.", "Konuyu taşımaları, şemada görülmeleri, sürecin aşamalarını göstermeleri", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de en az iki ipucu 6 puan.", "Anahtar kelimeler belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az yararlanılan ipucunu sayılarıyla yazınız.", "En çok: sık tekrar (9) · En az: görüntü (3)", 6),
   ("b", "Ses vurgusunun anahtar kelimeyi belirlemeye nasıl yardım ettiğini açıklayınız.", "Konuşmacı önemli sözcükleri daha güçlü ya da yavaş söyler; bu sözcükler dikkati çeker.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", D(T5),
  [("a", "Metnin üç anahtar kelimesini yazınız.", "uyku, ekran, saat (dinlenme, dokuz saat)", 5),
   ("b", "Anahtar kelimelerinizi kullanarak sınıf panosu için kısa bir uyarı notu yazınız.", "Örnek: Sağlıklı uyku için her gece aynı saatte yat, ekranları kapat, en az dokuz saat uyu!", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de anahtar kelimeleri kullanma 6 puan.", "Anahtar kelimeler belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "Son zamanlarda izlediğiniz bir belgeseli, eğitim videosunu ya da dinlediğiniz bir radyo programını düşününüz. Bu içeriği anahtar kelimeleriyle tanıtan en az 8 cümlelik bir yazı yazınız. Yazınızda içeriğin konusunu, belirlediğiniz en az dört anahtar kelimeyi ve her birini neden seçtiğinizi (tekrar, vurgu, ekrandaki yazı, görüntü vb.) açıklayınız. Son olarak anahtar kelimelerinizi kullanarak içeriğe bir başlık öneriniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; konu 6; dört anahtar kelime 12; seçim gerekçeleri 12; anahtar kelimelerden başlık önerisi 8; konuyla tutarlılık 4; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Dinlediği/izlediği bir içeriğin konusunu tanıtan; en az dört anahtar kelimeyi tekrar, vurgu, ekrandaki yazı ya da görüntü gibi gerekçelerle açıklayan; bu kelimelerden bir başlık öneren, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D13", "Dinlediğinin Anahtar Kelimeleri", S, O, kok)
