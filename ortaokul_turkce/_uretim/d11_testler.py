"""T.D.5.11 · Öyküleyici metinde hikâye unsurlarını belirlemeye yönelik çözümleme yapabilme (dinleme/izleme) · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.11"; MET = "Öyküleyici metinde hikâye unsurlarını belirlemeye yönelik çözümleme yapabilme"
H = "2. Tema Atatürk'ü Tanımak · 7-8. hafta · dinlenen/izlenen öyküde hikâye unsurları"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.11/"
ETIKETLI = {"V06": None}
TARIF = {
 "V01": "Tablette gece köy evi odası: duvarda kilim, pencerede dolunay ve yıldızlar; dede sandalyede anlatıyor, Elif karşısında dinliyor; rafta yanan lamba.",
 "V02": "Televizyonda park: ağaçta mahsur kedi; Can ağacı gösteriyor; itfaiyeci merdivenle gelmiş; köpek yanında.",
 "V03": "Projeksiyonda yaz günü sahil: parlak güneş, deniz; Defne ve Emre kumdan kale yapıyor; yanda kova.",
 "V04": "Şema: ortada açık kitap; dört kart: iki çocuk, ev, saat ve ay, oklarla bağlı üç nokta.",
 "V05": "Film şeridi 3 kare: uçurtma ağaca takılı, Emre bakıyor; dede yanında sopayla; uçurtma yeniden gökyüzünde.",
 "V06": "İki panel aynı yer: 1 sabah güneş, Zeynep sırt çantasıyla yürüyor; 2 akşam gün batımı, sokak lambası yanık.",
 "G01": "Sütun grafik: 5-B sınıfında izlenen öyküde en kolay belirlenen unsur: kişiler 10, mekân 7, zaman 4, olay 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D11_G01.png", ["Kişiler", "Mekân", "Zaman", "Olay"], [10, 7, 4, 3], "İzlenen öyküde en kolay belirlenen unsur", 12, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
def D(m): return R + "Videoda şu öykü dinlenmektedir:\n\n\"" + m + "\"\n\n"
T2 = "Parkta top oynayan Can, ağacın tepesinde miyavlayan bir kedi gördü. Kedi korkudan aşağı inemiyordu. Can hemen itfaiyeyi aradı. Kısa süre sonra gelen itfaiyeci merdivenle ağaca tırmandı ve kediyi kurtardı. Can'ın köpeği Karabaş da bu sırada durmadan havladı."
T5 = "Bir bahar günü Emre, dedesiyle parka gitti. Rüzgârda uçurduğu uçurtması birden ağaca takıldı. Emre çok üzüldü. Dedesi uzun bir sopayla uçurtmayı dalların arasından kurtardı. Uçurtma yeniden gökyüzünde süzülünce ikisi de sevinçle güldü."
G1 = "5-B sınıfındaki 24 öğrenciye, izledikleri bir öyküde en kolay belirledikleri hikâye unsuru soruldu; her öğrenci bir unsur seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "mekân"], "resim", R + "Resim, izlenen bir öykünün karesidir.\n\n<b>Karedeki ipuçlarına göre öykünün mekânı ve zamanı hangisidir?</b>",
  ["Bir köy evinin odası, gece", "Bir okul bahçesi, öğle", "Bir orman, sabah", "Bir şehir parkı, akşamüstü"], "A", "Mekân ve zaman, karedeki ipuçlarından belirlenir.", "Kilimli oda ve gaz lambası köy evini; dolunay ve yıldızlar geceyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kareye uymaz.", "C": "Grafik okuma hatası: kareye uymaz.", "D": "Grafik okuma hatası: kareye uymaz."}, beceri="mekân-zaman", mantik="K6 yer", **V("V01")))
S.append(Q("O", ["görselli", "metin", "ipucu"], "resim", R + "<b>Karede öykünün zamanını gösteren ipucu hangisidir?</b>",
  ["Penceredeki dolunay ve yıldızlar", "Duvardaki kilim", "Dedenin oturduğu sandalye", "Elif'in kazağının rengi"], "A", "Zaman unsuru, gün ışığı ve gökyüzü gibi ipuçlarından anlaşılır.", "Dolunay ve yıldızlar gecenin göstergesidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: mekân ipucudur.", "C": "Karıştırılan kavram: mekân ipucudur.", "D": "Doğru ama ilgisiz: zamanı göstermez."}, beceri="zaman ipucu", mantik="K4b ipucu", **V("V01")))
S.append(Q("K", ["görselli", "metin", "olay"], "resim", D(T2) + "<b>Öyküdeki temel sorun aşağıdakilerden hangisidir?</b>",
  ["Kedinin ağacın tepesinde mahsur kalması", "Can'ın topunu kaybetmesi", "Köpeğin kaybolması", "İtfaiyecinin merdiveninin kırılması"], "A", "Olay unsuru, öyküdeki sorun ve çözümünü içerir.", "Kedi korkudan aşağı inemiyordu; öykü bu sorunun çözümünü anlatır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: metinde geçmez.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Doğru ama ilgisiz: metinde geçmez."}, beceri="olay belirleme", mantik="K2 belirleme", **V("V02")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D(T2) + "<b>Aşağıdakilerden hangisi öyküdeki kişi ve varlık kadrosunda <u>yer almaz</u>?</b>",
  ["Bir kuş", "Can", "İtfaiyeci", "Köpek Karabaş"], "A", "Kişi ve varlık kadrosu, öyküde rol alanlardır.", "Öyküde Can, kedi, itfaiyeci ve Karabaş vardır; kuş yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ana kişidir.", "C": "Ters ilişki: kediyi kurtarmıştır.", "D": "Ters ilişki: öyküde havlar."}, beceri="kişi kadrosu", mantik="K3 olumsuz", **V("V02")))
S.append(Q("K", ["görselli", "metin", "zaman-mekân"], "resim", R + "Resim, izlenen bir öykünün karesidir.\n\n<b>Karede öykünün mekânı ve zamanıyla ilgili hangisi söylenebilir?</b>",
  ["Öykü yaz mevsiminde, bir sahilde geçmektedir.", "Öykü kış mevsiminde, bir dağ evinde geçmektedir.", "Öykü gece, bir sınıfta geçmektedir.", "Öykü sonbaharda, bir ormanda geçmektedir."], "A", "Mevsim ve mekân, karedeki ipuçlarıyla belirlenir.", "Parlak güneş, deniz ve kumdan kale yaz ve sahili gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: güneşli bir sahildir.", "C": "Ters ilişki: gündüzdür.", "D": "Grafik okuma hatası: orman yoktur."}, beceri="mevsim ve yer", mantik="K10 zaman", **V("V03")))
S.append(Q("O", ["görselli", "metin", "şema"], "resim", R + "Şema, hikâye unsurlarını göstermektedir.\n\n<b>Saat ve ay simgesinin bulunduğu kart hangi unsuru göstermektedir?</b>",
  ["Zaman", "Mekân", "Kişiler", "Olay"], "A", "Şemadaki simgeler unsurları temsil eder.", "Saat ve ay, olayın ne zaman geçtiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ev simgesidir.", "C": "Karıştırılan kavram: çocuk yüzleridir.", "D": "Karıştırılan kavram: oklu noktalardır."}, beceri="şema okuma", mantik="K12b şema okuma", **V("V04")))
S.append(Q("K", ["görselli", "metin", "olay şeması"], "resim", R + "Şema, hikâye unsurlarını göstermektedir.\n\n<b>Oklarla birbirine bağlanmış üç noktanın bulunduğu kart neyi anlatmaktadır?</b>",
  ["Olayların birbirini izleyerek sıralandığını", "Öyküdeki kişi sayısının üç olduğunu", "Öykünün üç farklı mekânda geçtiğini", "Öykünün üç gün sürdüğünü"], "A", "Olay unsuru, birbirine bağlı olaylar dizisidir.", "Oklar, olayların sırasını ve bağlantısını gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kişiler ayrı karttadır.", "C": "Karıştırılan kavram: mekân ayrı karttadır.", "D": "Karıştırılan kavram: zaman ayrı karttadır."}, beceri="olay örgüsü kavramı", mantik="K11 kavram", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D(T5) + "<b>Film şeridindeki kareler ile öykünün bölümlerinin doğru eşleştirilmesi hangisidir?</b>",
  ["1. kare: giriş (sorunun ortaya çıkışı) · 2. kare: gelişme (çözüm arayışı) · 3. kare: sonuç", "1. kare: sonuç · 2. kare: giriş · 3. kare: gelişme", "1. kare: gelişme · 2. kare: sonuç · 3. kare: giriş", "1. kare: giriş · 2. kare: sonuç · 3. kare: gelişme"], "A", "Olay örgüsü giriş, gelişme ve sonuç bölümlerinden oluşur.", "Uçurtma takılır (giriş), dede sopayla kurtarır (gelişme), uçurtma yeniden uçar (sonuç).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıra karışmıştır.", "C": "Ters ilişki: sıra karışmıştır.", "D": "Karıştırılan kavram: gelişme ile sonuç karışmıştır."}, beceri="olay örgüsü", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "metin", "çözüm"], "resim", D(T5) + "<b>Öyküdeki sorun nasıl çözülmüştür?</b>",
  ["Dede uzun bir sopayla uçurtmayı dallardan kurtarmıştır.", "Emre ağaca tırmanıp uçurtmayı almıştır.", "Rüzgâr uçurtmayı ağaçtan düşürmüştür.", "Emre yeni bir uçurtma almıştır."], "A", "Olayın çözümü, sorunun nasıl giderildiğini anlatır.", "\"Dedesi uzun bir sopayla uçurtmayı dalların arasından kurtardı.\"", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: metinde geçmez.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Doğru ama ilgisiz: metinde geçmez."}, beceri="sorun-çözüm", mantik="K5 nasıl", **V("V05")))
S.append(Q("K", ["görselli", "metin", "duygu"], "resim", D(T5) + "<b>Öykünün başından sonuna Emre'nin duygusu nasıl değişmiştir?</b>",
  ["Üzüntüden sevince", "Sevinçten üzüntüye", "Korkudan öfkeye", "Hiç değişmemiştir."], "A", "Kişinin duygusu, olayın gelişimine göre değişebilir.", "Uçurtma takılınca \"çok üzüldü\"; sonunda \"sevinçle güldü\".", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıra terstir.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Ters ilişki: duygusu değişmiştir."}, beceri="kişinin duygu değişimi", mantik="K6b duygu değişimi", **V("V05")))
S.append(Q("O", ["görselli", "metin", "karşılaştırma"], "resim", RR + "İki resim, aynı öykünün aynı mekânda geçen iki farklı sahnesidir.\n\n<b>İki sahne arasında değişen hikâye unsuru hangisidir?</b>",
  ["Zaman: birinci sahne sabah, ikinci sahne akşamdır.", "Mekân: birinci sahne park, ikinci sahne evdir.", "Kişi: iki sahnede farklı kişiler vardır.", "Hiçbir unsur değişmemiştir."], "A", "Sahneler karşılaştırılarak değişen unsur belirlenir.", "Mekân ve kişi aynıdır; 1'de doğan güneş, 2'de gün batımı ve yanan lamba vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: mekân aynıdır.", "C": "Grafik okuma hatası: iki sahnede de Zeynep vardır.", "D": "Ters ilişki: zaman değişmiştir."}, beceri="unsur karşılaştırma", mantik="K7c karşılaştırma", **V("V06")))
S.append(Q("K", ["görselli", "metin", "çıkarım"], "resim", RR + "<b>İkinci resimde Zeynep'in okuldan eve döndüğünü düşündüren ipuçları hangileridir?</b>",
  ["Güneşin batıyor olması ve sokak lambasının yanması", "Ağacın yeşil olması ve yolun düz olması", "Zeynep'in sırt çantasının olmaması", "Sahnede başka bir çocuğun olması"], "A", "Zaman ve yön ipuçları birlikte değerlendirilir.", "Akşam olmuştur.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: iki sahnede de aynıdır.", "C": "Grafik okuma hatası: çantası vardır.", "D": "Grafik okuma hatası: başka çocuk yoktur."}, beceri="ipucu birleştirme", mantik="K4 çıkarım", **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin belirlemekte en çok zorlandığı unsur hangisidir?</b>",
  ["Olay", "Kişiler", "Mekân", "Zaman"], "A", "En az seçilen unsur, en zor belirlenen unsurdur.", "Olay 3 ile en kısa sütundur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en kolay belirlenendir.", "C": "Grafik okuma hatası: 7'dir.", "D": "Grafik okuma hatası: 4'tür."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Kişileri seçen öğrenci sayısı, zamanı ve olayı seçenlerin toplamından kaç fazladır?</b>",
  ["3", "6", "7", "10"], "A", "Önce toplam bulunur, sonra fark alınır.", "4 + 3 = 7; 10 − 7 = 3", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kişiler-zaman farkıdır.", "C": "Eksik adım: yalnızca toplamdır.", "D": "Eksik adım: kişiler sayısıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Kişileri seçenler, olayı seçenlerin üç katından fazladır.\nII. Mekânı ve zamanı seçenlerin toplamı, kişileri seçenlerden fazladır.\nIII. Öğrencilerin yarısı kişileri seçmiştir.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "10 > 9 (I doğru). 7 + 4 = 11 > 10 (II doğru). 24'ün yarısı 12'dir; 10 değildir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul radyosunda şu öykü dinlendi: \"Geçen kış, kar tatilinin ilk sabahı Defne ile kardeşi Ali, köydeki dedelerinin bahçesinde kardan adam yaptılar. Kardan adamın burnu için havuç bulamayınca dedeleri onlara kilerden bir havuç getirdi. Kardan adam tamamlanınca üçü birlikte fotoğraf çektirdi.\"\n\n<b>Öykünün hikâye unsurlarını doğru veren seçenek hangisidir?</b>",
  ["Kişiler: Defne, Ali, dede · Mekân: köydeki dedelerinin bahçesi · Zaman: geçen kış, kar tatilinin ilk sabahı · Olay: kardan adam yapıp havuç sorununu dedenin yardımıyla çözmeleri", "Kişiler: Defne, Ali · Mekân: okul radyosu · Zaman: bugün · Olay: radyoda öykü dinlemeleri", "Kişiler: dede, kardan adam · Mekân: kiler · Zaman: yaz tatili · Olay: havuç toplamaları", "Kişiler: Defne, Ali, dede · Mekân: şehirdeki evleri · Zaman: bahar sabahı · Olay: fotoğraf çekmeleri"], "A", "Unsurlar öykünün içinden belirlenir; öykünün dinlendiği yer unsur değildir.", "Öykü kişileri üç kişidir; olaylar köydeki bahçede, geçen kış kar tatilinde geçer.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: dinlenen yer, öykünün mekânı değildir.", "C": "Karıştırılan kavram: kiler yan mekândır; zaman kıştır.", "D": "Karıştırılan kavram: mekân köydür, zaman kıştır."}, beceri="unsurları bütün olarak belirleme", mantik="K5b özet"))
S.append(Q("O", ["metin", "olumsuz", "yanlış belirleme"], "metin", "Dinlenen öykü: \"Bir pazar sabahı Elif, annesiyle birlikte pazara gitti. Pazarda kaybolan küçük bir kediyi buldu ve sahibine ulaştırdı.\" Dört öğrenci unsurları şöyle belirledi:\n\nEge: Kişiler Elif ve annesidir.\nNil: Mekân pazardır.\nBerk: Zaman, pazardır.\nAda: Olay, kaybolan kediyi sahibine ulaştırmaktır.\n\n<b>Hangi öğrencinin belirlemesi <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Mekân ile zaman karıştırılmamalıdır.", "\"Pazar\" (yer) mekândır; zaman \"bir pazar sabahı\"dır. Berk mekânı zaman sanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="unsur karışıklığı", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "olay sırası"], "metin", D(T2).replace(R, "").replace("Videoda", "Bir videoda") + "Olaylar karışık verilmiştir:\n1. İtfaiyeci kediyi kurtardı.\n2. Can ağaçtaki kediyi gördü.\n3. Can itfaiyeyi aradı.\n4. İtfaiyeci merdivenle ağaca tırmandı.\n\n<b>Olayların öyküdeki sırası hangisidir?</b>",
  ["2 - 3 - 4 - 1", "3 - 2 - 4 - 1", "2 - 4 - 3 - 1", "2 - 3 - 1 - 4"], "A", "Olay örgüsünde olaylar birbirini izler.", "Gördü (2), aradı (3), tırmandı (4), kurtardı (1).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önce kediyi görmüştür.", "C": "Eksik adım: önce itfaiye aranmıştır.", "D": "Ters ilişki: tırmanmadan kurtarılamaz."}, beceri="olay sırası", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ozan şöyle diyor: \"Bir öyküyü dinlerken yalnızca kişileri bilmem yeterlidir; diğer unsurlar önemli değildir.\"\n\n<b>Ozan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Bir öyküyü dinlerken kişileri, mekânı, zamanı ve olayı birlikte belirlerim.\"", "\"Bir öyküyü dinlerken yalnızca mekânı bilmem yeterlidir.\"", "\"Bir öyküyü dinlerken yalnızca son cümleye dikkat ederim.\"", "\"Bir öyküyü dinlerken anlatıcının sesine dikkat etmem yeterlidir.\""], "A", "Hikâye unsurları birlikte öykünün bütününü oluşturur.", "A dört unsuru birlikte içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yine tek unsurdur.", "C": "Eksik adım: olaylar kaçırılır.", "D": "Doğru ama ilgisiz: unsur değildir."}, beceri="unsurların bütünlüğü", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("K", ["metin", "unsur türü", "ayırt etme"], "metin", "Dinlenen bir öyküden alınan şu ifadeler verilmiştir.\n\n<b>Bu ifadelerden hangisi \"olay\" unsuruna örnektir?</b>",
  ["Mert, kaybettiği anahtarını arkadaşlarıyla birlikte aradı.", "Akşamüstü saat beşte", "Mert ve arkadaşları", "Mahallenin küçük parkında"], "A", "Olay, kişilerin yaşadıkları ve yaptıklarıdır.", "A bir yaşantıyı anlatır; B zaman, C kişi, D mekândır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: zamandır.", "C": "Karıştırılan kavram: kişilerdir.", "D": "Karıştırılan kavram: mekândır."}, beceri="unsur ayırt etme", mantik="K9 ayırt etme", baglam=False))

O = []
O.append(M("K", "resim", D(T2),
  [("a", "Öykünün kişi ve varlık kadrosunu ve mekânını yazınız.", "Can, kedi, itfaiyeci, köpek Karabaş · Mekân: park", 6),
   ("b", "Öyküdeki sorunu ve çözümünü yazınız.", "Sorun: kedi ağaçta mahsur kaldı · Çözüm: Can itfaiyeyi aradı, itfaiyeci merdivenle kediyi kurtardı.", 6)],
  "a ve b doğru: 12 puan.", "a'da kadro 3, mekân 3; b'de sorun 3, çözüm 3 puan.", "Unsurlar belirlenememiş.", **W("V02")))
O.append(M("O", "resim", D(T5),
  [("a", "Film şeridindeki üç kareyi giriş, gelişme ve sonuç olarak adlandırıp her birinde ne olduğunu yazınız.", "Giriş: uçurtma ağaca takıldı · Gelişme: dede sopayla kurtardı · Sonuç: uçurtma yeniden uçtu, sevindiler.", 6),
   ("b", "Öykünün zamanını ve mekânını yazınız.", "Zaman: bir bahar günü · Mekân: park", 6)],
  "a ve b doğru: 12 puan.", "a'da her bölüm 2; b'de her unsur 3 puan.", "Bölümler belirlenememiş.", **W("V05")))
O.append(M("O", "grafik", G1,
  [("a", "En kolay ve en zor belirlenen unsuru sayılarıyla yazınız.", "En kolay: kişiler (10) · En zor: olay (3)", 6),
   ("b", "Olay unsurunu belirlemekte zorlanan bir arkadaşınıza bir öneri yazınız.", "Örnek: \"Önce ne oldu, sonra ne oldu, sonunda ne oldu?\" sorularını sorarak dinlemesi.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", RR + "İki resim, aynı öykünün aynı mekânda geçen iki sahnesidir.",
  [("a", "İki sahnede değişen ve değişmeyen hikâye unsurlarını yazınız.", "Değişen: zaman (sabah → akşam) · Değişmeyen: mekân (park/sokak), kişi (Zeynep)", 5),
   ("b", "İki sahne arasında Zeynep'in yaşamış olabileceği bir olayı tahmin ederek yazınız.", "Örnek: Okula gitti, derslere katıldı, akşam eve döndü.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Unsurlar belirlenememiş.", **W("V06")))
O.append(M("Z", "metin", "Dinlediğiniz ya da izlediğiniz bir öyküyü, masalı veya çizgi filmi düşününüz. Bu öykünün hikâye unsurlarını tanıtan, en az 8 cümlelik bir yazı yazınız. Yazınızda kişi ve varlık kadrosunu, mekânı, zamanı ve olayı ayrı ayrı belirtiniz. Olayı giriş, gelişme ve sonuç bölümleriyle anlatınız; öyküdeki sorunu ve nasıl çözüldüğünü yazınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; kişi kadrosu 6; mekân 6; zaman 6; giriş-gelişme-sonuç 12; sorun ve çözüm 12; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Dinlediği/izlediği bir öykünün kişilerini, mekânını, zamanını ayrı ayrı belirten; olayı giriş, gelişme ve sonuç bölümleriyle, sorun ve çözümüyle anlatan, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D11", "Dinlenen Öyküde Hikâye Unsurları", S, O, kok)
