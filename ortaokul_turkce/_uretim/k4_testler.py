"""T.K.5.4 · İletişimi sürdürmek amacıyla soru sorabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.4"; MET = "İletişimi sürdürmek amacıyla soru sorabilme"
H = "3. Tema Duygularımı Tanıyorum · 13-15. hafta · iletişimi sürdürmek için soru sorma"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.4/"
ETIKETLI = {"V05": None}
TARIF = {
 "V01": "Buğday tarlasında Emre bir çiftçiyle konuşuyor; başının üstünde soru işareti; arkada kırmızı traktör.",
 "V02": "Müzede rehber piramit maketini gösteriyor; Defne elini kaldırmış, başının üstünde soru işareti; yanında Ali.",
 "V03": "Hastanede Ali ve annesi doktorun karşısında; Ali'nin konuşma balonunda soru işareti.",
 "V04": "Sınıfta teleskobun yanında beyaz önlüklü bilim insanı; öğrenciler parmak kaldırmış.",
 "V05": "İki panel: 1 Zeynep evde telefonla konuşuyor, başının üstünde soru işareti; 2 köy evinde nine telefonla konuşuyor.",
 "V06": "Kütüphanede Can elindeki kâğıdı göstererek görevliye soru soruyor; masada kitaplar.",
 "G01": "Sütun grafik: 5-C sınıfının konuk yazarla söyleşide sorduğu soru türleri: açık uçlu 12, evet-hayır 8, konu dışı 4.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K4_G01.png", ["Açık uçlu", "Evet-hayır", "Konu dışı"], [12, 8, 4], "Söyleşide sorulan soru türleri", 14, "Soru sayısı")
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
G1 = "5-C sınıfı, okula gelen bir yazarla söyleşi yaptı. Grafik, öğrencilerin sorduğu 24 sorunun türlerine göre dağılımını göstermektedir."
S = []
S.append(Q("K", ["görselli", "metin", "açık uçlu"], "resim", R + "Emre, okul gazetesi için çiftçiyle röportaj yapıyor. Çiftçi, \"Bu tarlada yirmi yıldır buğday yetiştiriyorum.\" dedi.\n\n<b>Emre'nin konuşmayı sürdürmek için sorabileceği en uygun soru hangisidir?</b>",
  ["\"Buğdayı ekmekten hasada kadar hangi işleri yapıyorsunuz?\"", "\"Yirmi yıl mı?\"", "\"Traktörünüz kırmızı mı?\"", "\"Siz de çiftçi misiniz?\""], "A", "Açık uçlu sorular karşıdakinin ayrıntılı cevap vermesini sağlar ve konuşmayı sürdürür.", "A, çiftçinin yaptığı işleri anlatmasına fırsat verir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: kısa bir onay sorusudur.", "C": "Doğru ama ilgisiz: konuyu sürdürmez.", "D": "Ters ilişki: cevabı zaten bilinmektedir."}, beceri="açık uçlu soru", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", R + "Emre çiftçiyle buğday yetiştirme konusunda röportaj yapıyor.\n\n<b>Aşağıdaki sorulardan hangisi röportajı sürdürmeye en az katkı sağlar, yani <u>uygun değildir</u>?</b>",
  ["\"Bugün kaçta kalktınız?\"", "\"Kuraklık olduğunda buğdayları nasıl koruyorsunuz?\"", "\"Hasat zamanının geldiğini nasıl anlıyorsunuz?\"", "\"Çiftçiliği size kim öğretti?\""], "A", "Sorular konuşmanın konusuyla ilgili olmalıdır.", "Kalkma saati buğday yetiştirme konusuyla ilgili değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuyla ilgilidir.", "C": "Ters ilişki: konuyla ilgilidir.", "D": "Ters ilişki: konuyla ilgilidir."}, beceri="konuya uygun soru", mantik="K3 olumsuz", **V("V01")))
S.append(Q("K", ["görselli", "metin", "duruma uygun"], "resim", R + "Rehber, \"Bu piramitler binlerce yıl önce yapılmıştır.\" diyor. Defne merak ettiği bir şeyi sormak istiyor.\n\n<b>Defne'nin sorabileceği en uygun soru hangisidir?</b>",
  ["\"O dönemde bu kadar büyük taşlar nasıl taşınmış?\"", "\"Müzenin kafeteryası nerede?\"", "\"Bugün akşam yemeğinde ne var?\"", "\"Saat kaç oldu?\""], "A", "Soru, dinlenen konuyla bağlantılı olmalıdır.", "A, rehberin anlattığı piramit konusunu sürdürür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: konu dışıdır.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="konuya bağlı soru", mantik="K8 durum", **V("V02")))
S.append(Q("O", ["görselli", "metin", "kural"], "resim", R + "<b>Defne'nin sorusunu sorarken uyması gereken kural hangisidir?</b>",
  ["Rehberin sözünü bitirmesini bekleyip elini kaldırarak söz istemek", "Rehber konuşurken araya girip yüksek sesle sormak", "Sorusunu Ali'ye fısıldayıp rehberi dinlememek", "Sorusunu müzeden çıkınca sormak"], "A", "Soru sorarken söz sırasına ve nezakete uyulur.", "Defne elini kaldırmış; rehberin konuşmasını bitirmesini beklemelidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sözü kesmektir.", "C": "Ters ilişki: dinlemeyi bırakmaktır.", "D": "Eksik adım: rehber orada olmayacaktır."}, beceri="soru sorma kuralı", mantik="K4b kural", **V("V02")))
S.append(Q("K", ["görselli", "metin", "uygulama"], "resim", R + "Doktor, Ali'ye \"Bu şurubu günde iki kez içeceksin.\" diyor. Ali, ilacı doğru kullanmak istiyor.\n\n<b>Ali'nin sorması gereken en uygun soru hangisidir?</b>",
  ["\"Şurubu yemekten önce mi, sonra mı içmeliyim?\"", "\"Şurup ne renk?\"", "\"Sizin en sevdiğiniz renk hangisi?\"", "\"Hastane kaçta kapanıyor?\""], "A", "Soru, bilgiyi tamamlamak ve iletişimi sürdürmek için sorulur.", "Ali'nin ilacı doğru kullanması için ne zaman içeceğini bilmesi gerekir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kullanımla ilgili değildir.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="bilgiyi tamamlayan soru", mantik="K7b uygulama", **V("V03")))
S.append(Q("O", ["görselli", "metin", "takip sorusu"], "resim", R + "Bilim insanı şöyle diyor: \"Bu teleskopla Ay'ın yüzeyindeki çukurları, yani kraterleri görebiliriz.\"\n\n<b>Öğrencilerin konuşmayı derinleştirecek en uygun takip sorusu hangisidir?</b>",
  ["\"Bu kraterler nasıl oluşmuş?\"", "\"Teleskop ağır mı?\"", "\"Siz de bizim okulda mı okudunuz?\"", "\"Teneffüs ne zaman?\""], "A", "Takip sorusu, karşıdakinin söylediğinden yola çıkar.", "A, bilim insanının söylediği kraterler hakkında daha fazla bilgi ister.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: söylenene bağlı değildir.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="takip sorusu", mantik="K9 takip", **V("V04")))
S.append(Q("K", ["görselli", "metin", "empati"], "resim", RR + "Zeynep ninesini telefonla aradı. Nine öksürerek \"Biraz rahatsızım kızım, ateşim var.\" dedi.\n\n<b>Zeynep'in iletişimi sürdürmek ve ninesine ilgi göstermek için sorabileceği en uygun soru hangisidir?</b>",
  ["\"Ne zamandır rahatsızsın nineciğim, doktora gidebildin mi? Bir ihtiyacın var mı?\"", "\"Benim bugünkü sınavımı sormayacak mısın?\"", "\"Köyde hava nasıl?\"", "\"Neyse, ben kapatıyorum, olur mu?\""], "A", "İletişimi sürdürmek için karşıdakinin durumuna yönelik ilgili sorular sorulur.", "A, ninenin söylediği rahatsızlıkla ilgilenir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kendine yöneliktir.", "C": "Eksik adım: ninenin durumu sorulmaz.", "D": "Ters ilişki: konuşmayı bitirir."}, beceri="ilgi gösteren soru", mantik="K6 empati", **V("V05")))
S.append(Q("O", ["görselli", "metin", "karşılaştırma"], "resim", RR + "<b>Zeynep'in ninesiyle telefonda konuşması, yüz yüze konuşmaya göre hangi açıdan farklıdır?</b>",
  ["Ninesinin yüz ifadesini göremediği için onun sözlerini ve ses tonunu dikkatle dinleyip ona göre soru sorması gerekir.", "Telefonda soru sorulamaz.", "Telefonda yalnızca evet-hayır soruları sorulur.", "Telefonda konuşurken dinlemeye gerek yoktur."], "A", "İletişim ortamı, soru sorma biçimini etkiler.", "1 ve 2'de farklı yerlerdeler; birbirlerini göremezler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: soru sorulabilir.", "C": "Aşırı genelleme: her tür soru sorulabilir.", "D": "Ters ilişki: dinleme daha da önemlidir."}, beceri="ortama göre soru", mantik="K7c karşılaştırma", **V("V05")))
S.append(Q("K", ["görselli", "metin", "amaç"], "resim", R + "Can'ın elindeki kâğıt, öğretmeninin \"Okuyacağın kitapları yaz.\" diyerek verdiği boş listedir.\n\n<b>Can'ın görevliye sorması gereken en uygun soru hangisidir?</b>",
  ["\"Beşinci sınıf öğrencileri için hangi kitapları önerirsiniz?\"", "\"Burada kaç yıldır çalışıyorsunuz?\"", "\"Bu kâğıdı atabilir misiniz?\"", "\"Kütüphane ne zaman yapıldı?\""], "A", "Soru, konuşmanın amacına hizmet etmelidir.", "Can'ın amacı listesini dolduracak kitapları bulmaktır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaçla ilgisi yoktur.", "C": "Ters ilişki: listeyi doldurmalıdır.", "D": "Doğru ama ilgisiz: amaçla ilgisi yoktur."}, beceri="amaca uygun soru", mantik="K5 amaç", **V("V06")))
S.append(Q("O", ["görselli", "metin", "nezaket"], "resim", R + "<b>Can'ın görevliye sorusunu sorarken kullanabileceği en nazik ifade hangisidir?</b>",
  ["\"Affedersiniz, bana kitap seçmemde yardımcı olabilir misiniz?\"", "\"Hemen bana kitap bulun!\"", "\"Kitap lazım.\"", "\"Siz burada ne iş yapıyorsunuz ki?\""], "A", "Soru sorarken nezaket ifadeleri iletişimi kolaylaştırır.", "\"Affedersiniz\" ve \"yardımcı olabilir misiniz\" nazik ifadelerdir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: emir kipidir, kabadır.", "C": "Eksik adım: nezaket ifadesi yoktur.", "D": "Ters ilişki: saygısızdır."}, beceri="nazik soru", mantik="K11 nezaket", **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok sorulan soru türü hangisidir?</b>",
  ["Açık uçlu", "Evet-hayır", "Konu dışı", "Üçü eşittir."], "A", "En yüksek sütun en çok tercihi gösterir.", "Açık uçlu 12 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 8'dir.", "C": "Grafik okuma hatası: en azdır.", "D": "Grafik okuma hatası: değerler farklıdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Konuşmayı sürdürmeye en az katkı sağlayan konu dışı sorular, bütün soruların kaçta kaçıdır?</b>",
  ["Altıda biri", "Dörtte biri", "Üçte biri", "Yarısı"], "A", "Bir bölümün bütüne oranı bölme işlemiyle bulunur.", "4 ÷ 24 = 1/6", "Doğru cevap A'dır.",
  {"B": "Eksik adım: 6 olsaydı dörtte biri olurdu.", "C": "Karıştırılan kavram: evet-hayır sorularının oranıdır.", "D": "Karıştırılan kavram: açık uçlu soruların oranıdır."}, beceri="oran hesabı", mantik="K15 hesap", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Soruların yarısı açık uçludur.\nII. Evet-hayır soruları, konu dışı soruların iki katıdır.\nIII. Konu dışı sorular, açık uçlu sorulardan fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "12 = 24 ÷ 2 (I doğru). 8 = 2 × 4 (II doğru). 4 < 12 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul gazetesinde çalışan Ece, okulun aşçısı Fatma Hanım'la röportaj yapacak. Fatma Hanım röportajın başında \"Her gün dört yüz öğrenciye yemek hazırlıyoruz.\" dedi.\n\n<b>Ece'nin röportajı sürdürmek için hazırladığı soru dizilerinden hangisi en uygundur?</b>",
  ["\"Dört yüz kişilik yemeği hazırlamaya saat kaçta başlıyorsunuz? Menüyü nasıl belirliyorsunuz? Öğrencilerin en çok sevdiği yemek hangisi?\"", "\"Kaç yaşındasınız? Evli misiniz? Arabanız var mı?\"", "\"Yemekler güzel mi? Mutfak büyük mü? Çatal var mı?\"", "\"Benim yemeğimi neden az koydunuz? Tatlı neden yok? Ben makarna istiyorum!\""], "A", "Röportaj soruları; konuya bağlı, açık uçlu ve karşıdakinin anlattığından yola çıkan sorulardır.", "A'daki sorular söylenene bağlıdır ve ayrıntılı cevap gerektirir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kişisel ve konu dışıdır.", "C": "Eksik adım: evet-hayır sorularıdır.", "D": "Ters ilişki: şikâyettir, röportaj sorusu değildir."}, beceri="röportaj soruları", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış soru"], "metin", "Konuk yazar, \"İlk kitabımı on yaşındayken bir deftere yazmıştım.\" dedi. Dört öğrenci şu soruları sordu:\n\nEge: \"O defterdeki öyküyü neden yazmak istemiştiniz?\"\nNil: \"O ilk öykü sonradan bir kitapta yayımlandı mı?\"\nBerk: \"Okulumuzun bahçesini beğendiniz mi?\"\nAda: \"On yaşındaki bir çocuk yazar olmak için neler yapmalı?\"\n\n<b>Hangi öğrencinin sorusu yazarın söylediğiyle bağlantılı <u>değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "İletişimi sürdüren soru, karşıdakinin söylediğine dayanır.", "Bahçe sorusu yazarın anlattığıyla ilgili değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: söylenene bağlıdır.", "C": "Ters ilişki: söylenene bağlıdır.", "D": "Ters ilişki: söylenene bağlıdır."}, beceri="bağlantısız soru", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Deniz, sınıfa gelen bir konuğa soru soracak. Adımlar karışık verilmiştir:\n1. Konuğun cevabını dikkatle dinler.\n2. Konuğun anlattıklarını dinleyip merak ettiği noktayı belirler.\n3. Elini kaldırıp söz verilmesini bekler.\n4. Sorusunu nazikçe sorar.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 3 - 4 - 1", "3 - 2 - 4 - 1", "2 - 4 - 3 - 1", "2 - 3 - 1 - 4"], "A", "Dinleme, söz isteme, sorma ve cevabı dinleme sırası izlenir.", "Merak edilen nokta (2), söz isteme (3), soru (4), cevabı dinleme (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce dinlenir.", "C": "Ters ilişki: söz almadan sorulmaz.", "D": "Ters ilişki: cevap sorudan sonra gelir."}, beceri="soru sorma süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ozan şöyle diyor: \"Soru sormak konuyu bilmediğimi gösterir; bu yüzden hiç soru sormam.\"\n\n<b>Ozan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Soru sormak, konuyu daha iyi anlamamı ve konuşmanın sürmesini sağlar.\"", "\"Soru sormak yalnızca öğretmenlerin işidir.\"", "\"Yalnızca evet-hayır soruları sorarım.\"", "\"Soru sormak konuşmacıyı rahatsız eder.\""], "A", "Soru sormak öğrenmenin ve iletişimin parçasıdır.", "A, soru sormanın anlamaya ve iletişime katkısını belirtir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: herkes soru sorabilir.", "C": "Eksik adım: iletişimi sınırlar.", "D": "Aşırı genelleme: uygun soru rahatsız etmez."}, beceri="soru sorma tutumu", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "soru sözcüğü"], "metin", "Bir öğrenci, sınıfa gelen itfaiyeciye şu bilgileri öğrenmek istiyor:\nI. Yangının hangi sebeple çıktığını\nII. Yangın tüpünün kullanılma yolunu\nIII. İtfaiyenin olay yerine hangi saatte vardığını\n\n<b>Her bilgi için kullanılması gereken soru sözcüklerinin doğru eşleştirilmesi hangisidir?</b>",
  ["I: Neden · II: Nasıl · III: Ne zaman", "I: Nasıl · II: Neden · III: Ne zaman", "I: Neden · II: Ne zaman · III: Nasıl", "I: Ne zaman · II: Nasıl · III: Neden"], "A", "Soru sözcüğü, istenen bilginin türüne göre seçilir.", "Sebep: neden; yöntem: nasıl; zaman: ne zaman.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="soru sözcüğü seçimi", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "ayırt etme", "soru türü"], "metin", "<b>Aşağıdaki sorulardan hangisi karşıdakinin ayrıntılı cevap vermesini sağlayan açık uçlu bir sorudur?</b>",
  ["\"Bu kitabı yazarken en çok neler zorladı sizi?\"", "\"Kitabınızı beğendiniz mi?\"", "\"Kitabın kapağı mavi mi?\"", "\"Kitabınız iki yüz sayfa mı?\""], "A", "Açık uçlu sorular evet-hayır ile cevaplanamaz.", "B, C ve D evet ya da hayır ile cevaplanır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: evet-hayır sorusudur.", "C": "Karıştırılan kavram: evet-hayır sorusudur.", "D": "Karıştırılan kavram: evet-hayır sorusudur."}, beceri="açık-kapalı ayrımı", mantik="K10 ayırt etme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. İletişimi sürdürmek için karşıdakinin söylediklerinden yola çıkan sorular sorulur.\nII. Soru sorarken nezaket ifadeleri kullanmak iletişimi kolaylaştırır.\nIII. Konuşmacı konuşurken sözünü kesip hemen soru sormak en doğru davranıştır.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Soru sormanın kuralları iletişimi sağlıklı kılar.", "I ve II doğrudur; söz kesilmez, sıra beklenir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="soru sorma bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", R + "Emre, okul gazetesi için buğday tarlasında çiftçiyle röportaj yapıyor.",
  [("a", "Emre'nin sorabileceği iki açık uçlu soru yazınız.", "Örnek: Buğdayı nasıl ekiyorsunuz? Hasat zamanını nasıl anlıyorsunuz?", 6),
   ("b", "Çiftçi \"Bu yıl kuraklık yüzünden ürün az oldu.\" derse sorulabilecek bir takip sorusu yazınız.", "Örnek: Kuraklığın etkisini azaltmak için neler yaptınız?", 6)],
  "a ve b doğru: 12 puan.", "a'da her soru 3; b 6 puan.", "Uygun soru yazılamamış.", **W("V01")))
O.append(M("O", "resim", RR + "Zeynep ninesini telefonla aradı. Nine öksürerek \"Biraz rahatsızım kızım, ateşim var.\" dedi.",
  [("a", "Zeynep'in ninesine ilgi göstermek için sorabileceği iki soru yazınız.", "Örnek: Ne zamandır rahatsızsın? Doktora gittin mi? Bir ihtiyacın var mı?", 6),
   ("b", "Telefonda soru sorarken nelere dikkat edilmesi gerektiğini iki maddeyle yazınız.", "Karşıdakinin sözlerini ve ses tonunu dikkatle dinlemek; anlaşılır ve nazik konuşmak (uygun herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her soru 3; b'de her madde 3 puan.", "Uygun soru yazılamamış.", **W("V05")))
O.append(M("O", "grafik", G1,
  [("a", "Her soru türünün sayısını yazınız.", "Açık uçlu 12 · Evet-hayır 8 · Konu dışı 4", 6),
   ("b", "Söyleşide açık uçlu soruların neden daha yararlı olduğunu açıklayınız.", "Yazarın ayrıntılı cevap vermesini sağlar, konuşmayı sürdürür ve daha çok bilgi öğrenilir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değer 2; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Bilim insanı şöyle diyor: \"Bu teleskopla Ay'ın yüzeyindeki çukurları, yani kraterleri görebiliriz.\"",
  [("a", "Bilim insanının sözlerinden yola çıkan iki takip sorusu yazınız.", "Örnek: Kraterler nasıl oluşur? Teleskopla başka hangi gök cisimlerini görebiliriz?", 5),
   ("b", "Sorunuzu sormadan önce ve sorduktan sonra nasıl davranacağınızı yazınız.", "Önce: el kaldırıp söz beklemek · Sonra: cevabı dikkatle dinlemek, teşekkür etmek", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de önce 3, sonra 3 puan.", "Takip sorusu yazılamamış.", **W("V04")))
O.append(M("Z", "metin", "Okulunuza bir hayvan barınağında çalışan gönüllü konuk olarak gelecek. Gönüllü konuşmasına \"Barınağımızda yüzden fazla kedi ve köpek var.\" diye başlayacak. Bu söyleşide soracağınız soruları planlayan en az 8 cümlelik bir yazı yazınız. Yazınızda en az üç açık uçlu soru ve gönüllünün olası bir cevabına yönelik bir takip sorusu yazınız; sorularınızı neden seçtiğinizi, hangi nezaket ifadelerini kullanacağınızı ve söz sırasına nasıl uyacağınızı açıklayınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; üç açık uçlu soru 15; takip sorusu 8; soruların gerekçesi 9; nezaket ifadeleri 6; söz sırası 4; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Barınak konusuna bağlı en az üç açık uçlu soru ve olası bir cevaba yönelik takip sorusu yazan; soruları gerekçelendiren; nezaket ifadelerini ve söz sırasına uymayı açıklayan, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_K4", "İletişimi Sürdürmek İçin Soru Sorma", S, O, kok)
