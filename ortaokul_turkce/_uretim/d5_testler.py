"""T.D.5.5 · Dinlediğinin/izlediğinin yüzey anlamını belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.5"; MET = "Dinlediğinin/izlediğinin yüzey anlamını belirleyebilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · dinlediğinin/izlediğinin yüzey anlamı"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.5/"
ETIKETLI = {}
TARIF = {
 "V01": "Haber bülteni: spiker; köşe penceresinde suyla çevrili evler; kırmızı alt şerit.",
 "V02": "Okul bahçesinde fidan dikme: öğretmen gösteriyor, Zeynep ve Can fidanlara eğilmiş; yanda saat kulesi.",
 "V03": "Gün batımında sahil yolunda kasklı Ali ve Elif bisiklet sürüyor; martılar.",
 "V04": "Kış; donmuş göl, kar yağıyor; buzun üstünde Can ve Defne, yerde kırmızı atkı.",
 "V05": "Okul bahçesinde direkteki hoparlörden duyuru; dinleyen öğrenciler; köşede saat.",
 "V06": "Barınakta Elif ve Emre kedi ve köpeği besliyor; kulübeler; beyaz önlüklü veteriner.",
 "G01": "Sütun grafik: 5-F sınıfında dinleme sonrası 5N1K sorularını doğru cevaplayan öğrenci sayısı: kim 22, ne 20, nerede 18, ne zaman 15, neden 10.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D5_G01.png", ["Kim?", "Ne?", "Nerede?", "Ne zaman?", "Neden?"], [22, 20, 18, 15, 10], "Dinleme sonrası soruları doğru cevaplayanlar", 25, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
def D(m): return R + "Resimdeki karenin bulunduğu videoda şu sözler dinlenmektedir:\n\n\"" + m + "\"\n\n"
T1 = "Dün gece Karadeniz'deki bir köyde aniden bastıran yağmur sele yol açtı. Su basan evlerdeki yirmi kişi, itfaiye ekipleri tarafından kurtarıldı."
T2 = "Cuma sabahı saat 10.00'da okul bahçesinde fidan dikme etkinliği yapıldı. Öğretmenimiz Murat Bey, Zeynep ve Can'a fidanların nasıl dikileceğini gösterdi."
T3 = "Ali ile Elif, akşamüstü güneş batarken sahil yolunda bisiklet sürdüler. Kasklarını takmayı unutmadılar çünkü güvenlik her şeyden önce gelir."
T4 = "Kış tatilinde donmuş gölün üstünde kayan Can'ın atkısı, esen rüzgârla uçup buza düştü. Defne atkıyı yerden alıp Can'a uzattı."
T5 = "Saat 12.30'da okul radyosundan bir duyuru yapıldı: Kitap okuma yarışmasına katılmak isteyen öğrenciler, cuma gününe kadar adlarını kütüphaneye yazdırmalıdır."
T6 = "Hafta sonu Elif ile Emre, mahallelerindeki hayvan barınağında gönüllü olarak çalıştı. Kedileri ve köpekleri beslediler; veteriner hekim de hayvanların aşılarını yaptı."
G1 = "5-F sınıfındaki 24 öğrenci bir haber dinledikten sonra beş soruyu cevapladı. Grafik, her soruyu doğru cevaplayan öğrenci sayısını göstermektedir."
S = []
S.append(Q("K", ["görselli", "metin", "ne"], "resim", D(T1) + "<b>Dinlenen habere göre köyde ne olmuştur?</b>",
  ["Yağmur sele yol açmış, evleri su basmıştır.", "Köyde büyük bir yangın çıkmıştır.", "Köye kar yağmış, yollar kapanmıştır.", "Köyde bir deprem olmuştur."], "A", "Yüzey anlamda \"ne oldu?\" sorusunun cevabı doğrudan metinde bulunur.", "\"Yağmur sele yol açtı\", \"su basan evler\" ifadeleri ve karedeki sular.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: itfaiye geçse de yangın yoktur.", "C": "Karıştırılan kavram: kar söz konusu değildir.", "D": "Doğru ama ilgisiz: metinde deprem yoktur."}, beceri="ne sorusu", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "nerede"], "resim", D(T1) + "<b>Olay nerede yaşanmıştır?</b>",
  ["Karadeniz'deki bir köyde", "Bir şehir merkezinde", "Bir itfaiye binasında", "Bir sahil kasabasında"], "A", "\"Nerede?\" sorusunun cevabı yer bildiren sözlerde aranır.", "Metinde \"Karadeniz'deki bir köyde\" denmiştir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: köy denmiştir.", "C": "Karıştırılan kavram: itfaiye kurtaran ekiptir.", "D": "Aşırı genelleme: kasaba denmemiştir."}, beceri="nerede sorusu", mantik="K6 yer", **V("V01")))
S.append(Q("K", ["görselli", "metin", "ne zaman"], "resim", D(T2) + "<b>Fidan dikme etkinliği ne zaman yapılmıştır?</b>",
  ["Cuma sabahı saat 10.00'da", "Cuma akşamı saat 10.00'da", "Pazartesi sabahı saat 10.00'da", "Cuma öğleden sonra"], "A", "\"Ne zaman?\" sorusunun cevabı zaman bildiren sözlerdedir.", "Metinde \"Cuma sabahı saat 10.00'da\" denmiştir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sabah denmiştir.", "C": "Eksik adım: gün cumadır.", "D": "Eksik adım: sabahtır."}, beceri="ne zaman sorusu", mantik="K10 zaman", **V("V02")))
S.append(Q("O", ["görselli", "metin", "kim"], "resim", D(T2) + "<b>Fidanların nasıl dikileceğini kim göstermiştir?</b>",
  ["Öğretmen Murat Bey", "Zeynep", "Can", "Okul müdürü"], "A", "\"Kim?\" sorusunun cevabı eylemi yapan kişidir.", "\"Öğretmenimiz Murat Bey ... gösterdi.\"", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gösterilen kişidir.", "C": "Karıştırılan kavram: gösterilen kişidir.", "D": "Doğru ama ilgisiz: metinde geçmez."}, beceri="kim sorusu", mantik="K11 kişi", **V("V02")))
S.append(Q("K", ["görselli", "metin", "neden"], "resim", D(T3) + "<b>Ali ile Elif kasklarını neden takmışlardır?</b>",
  ["Güvenlik her şeyden önce geldiği için", "Güneş gözlerini aldığı için", "Hava soğuk olduğu için", "Martılardan korktukları için"], "A", "\"Neden?\" sorusunun cevabı \"çünkü\" gibi sebep bildiren sözlerde bulunur.", "\"... çünkü güvenlik her şeyden önce gelir.\"", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: metinde sebep olarak geçmez.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Doğru ama ilgisiz: martılar yalnızca karededir."}, beceri="neden sorusu", mantik="K4 neden", **V("V03")))
S.append(Q("O", ["görselli", "metin", "görsel-metin uyumu"], "resim", D(T3) + "<b>Aşağıdaki bilgilerden hangisi hem dinlenen metinde hem de karede vardır?</b>",
  ["Bisiklet sürmenin sahil yolunda ve gün batımında olması", "Ali'nin sırt çantasının rengi", "Gökyüzündeki martılar", "Denizdeki yelkenli"], "A", "Yüzey anlam belirlenirken metin ve görüntü karşılaştırılır.", "Metinde \"sahil yolu\" ve \"güneş batarken\"; karede deniz kıyısı ve batan güneş vardır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnızca karededir.", "C": "Eksik adım: yalnızca karededir.", "D": "Eksik adım: yalnızca karededir."}, beceri="görsel-metin karşılaştırma", mantik="K7c karşılaştırma", **V("V03")))
S.append(Q("K", ["görselli", "metin", "nasıl"], "resim", D(T4) + "<b>Can'ın atkısı nasıl buza düşmüştür?</b>",
  ["Esen rüzgârla uçarak", "Defne çekerek", "Can çıkarıp atarak", "Kızağa takılarak"], "A", "\"Nasıl?\" sorusunun cevabı olayın oluş biçimini bildirir.", "\"atkısı, esen rüzgârla uçup buza düştü\"", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Defne atkıyı geri vermiştir.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Doğru ama ilgisiz: metinde geçmez."}, beceri="nasıl sorusu", mantik="K5 nasıl", **V("V04")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D(T4) + "<b>Aşağıdakilerden hangisi dinlenen metinde <u>yer almaz</u>?</b>",
  ["Can'ın buzda kayarken düştüğü", "Olayın kış tatilinde geçtiği", "Gölün donmuş olduğu", "Defne'nin atkıyı Can'a uzattığı"], "A", "Yüzey anlamda yalnızca metinde söylenenler esas alınır.", "Metinde atkının düştüğü söylenir; Can'ın düştüğü söylenmez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: metinde vardır.", "C": "Ters ilişki: metinde vardır.", "D": "Ters ilişki: metinde vardır."}, beceri="metinde olmayan bilgi", mantik="K3 olumsuz", **V("V04")))
S.append(Q("K", ["görselli", "metin", "konu"], "resim", D(T5) + "<b>Duyurunun konusu aşağıdakilerden hangisidir?</b>",
  ["Kitap okuma yarışmasına katılım", "Kütüphanenin kapanış saati", "Öğle yemeğinin saati", "Okul radyosunun açılışı"], "A", "Duyurunun konusu, verilen bilginin ne ile ilgili olduğudur.", "Duyuru, yarışmaya katılmak isteyenlere seslenir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kütüphane yalnızca yerdir.", "C": "Karıştırılan kavram: 12.30 duyuru saatidir.", "D": "Doğru ama ilgisiz: radyo yalnızca araçtır."}, beceri="duyuru konusu", mantik="K8 konu", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D(T5) + "I. Duyurunun yapıldığı saat\nII. Adların yazdırılacağı yer\nIII. Adların yazdırılması için son gün\n\n<b>Sorular ile cevapların doğru eşleştirilmesi hangisidir?</b>",
  ["I: 12.30 · II: kütüphane · III: cuma", "I: cuma · II: kütüphane · III: 12.30", "I: 12.30 · II: okul radyosu · III: cuma", "I: 12.30 · II: kütüphane · III: pazartesi"], "A", "Her soru, metindeki ilgili bilgiyle eşleştirilir.", "Saat 12.30; yer kütüphane; son gün cuma.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: saat ile gün karışmıştır.", "C": "Karıştırılan kavram: duyurunun yapıldığı araçtır.", "D": "Eksik adım: son gün cumadır."}, beceri="ayrıntı eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "metin", "ayrıntı"], "resim", D(T6) + "<b>Veteriner hekim barınakta ne yapmıştır?</b>",
  ["Hayvanların aşılarını yapmıştır.", "Kedileri ve köpekleri beslemiştir.", "Barınağa yeni kulübeler yapmıştır.", "Elif ile Emre'ye gönüllülüğü anlatmıştır."], "A", "Metindeki her kişinin yaptığı iş ayrı ayrı belirlenir.", "\"veteriner hekim de hayvanların aşılarını yaptı\"", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bunu Elif ile Emre yapmıştır.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Doğru ama ilgisiz: metinde geçmez."}, beceri="ayrıntı belirleme", mantik="K4b ayrıntı", **V("V06")))
S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", D(T6) + "I. Elif ile Emre barınakta gönüllü olarak çalışmıştır.\nII. Hayvanları veteriner hekim beslemiştir.\nIII. Çalışma hafta sonu yapılmıştır.\n\n<b>Hangileri dinlenen metne göre doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Yargılar metindeki bilgilerle karşılaştırılır.", "I ve III metinde vardır; hayvanları Elif ile Emre beslemiştir (II yanlış).", "Doğru olanlar I ve III'tür.",
  {"B": "Eksik adım: III de doğrudur.", "C": "Karıştırılan kavram: II yanlıştır.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="doğru-yanlış", mantik="K1c öncüllü", sabit_sira=True, **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin en çok zorlandığı soru hangisidir?</b>",
  ["Neden?", "Kim?", "Nerede?", "Ne zaman?"], "A", "En az doğru cevaplanan soru, en çok zorlanılan sorudur.", "\"Neden?\" 10 ile en kısa sütundur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en kolay sorudur.", "C": "Grafik okuma hatası: 18'dir.", "D": "Grafik okuma hatası: 15'tir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>\"Kim?\" sorusunu doğru cevaplayanlar, \"Neden?\" sorusunu doğru cevaplayanlardan kaç fazladır?</b>",
  ["12", "10", "7", "2"], "A", "Fark, büyük değerden küçük değer çıkarılarak bulunur.", "22 − 10 = 12", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: neden sütununun değeridir.", "C": "Karıştırılan kavram: kim-ne zaman farkıdır.", "D": "Karıştırılan kavram: kim-ne farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. \"Ne zaman?\" sorusunu sınıfın yarısından fazlası doğru cevaplamıştır.\nII. Doğru cevap sayısı \"Kim?\"den \"Neden?\"e doğru her soruda azalmıştır.\nIII. \"Neden?\" sorusunu doğru cevaplayan öğrenci sayısı sınıfın yarısıdır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "15 > 12 (I doğru). 22, 20, 18, 15, 10 sürekli azalır (II doğru). 24'ün yarısı 12'dir; 10 değildir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul radyosunda şu haber dinlendi: \"Salı günü öğleden sonra 5-A sınıfı öğrencileri, okulun yakınındaki parkta çöp toplama etkinliği düzenledi. Öğrenciler, parkı ziyaret edenlerin temiz bir ortamda vakit geçirmesi için iki saat boyunca çalıştı.\"\n\n<b>Haberi kim, ne, nerede, ne zaman ve neden sorularının cevaplarını eksiksiz içerecek biçimde özetleyen cümle hangisidir?</b>",
  ["Salı öğleden sonra 5-A öğrencileri, ziyaretçiler temiz bir ortamda vakit geçirsin diye okulun yakınındaki parkta çöp topladı.", "5-A öğrencileri parkta iki saat boyunca çok güzel vakit geçirdi.", "Salı günü okulun yakınındaki parkta bir etkinlik düzenlendi.", "Öğrenciler, temiz bir çevre için her gün çöp topluyor."], "A", "Özet, yüzey anlamdaki temel bilgileri eksiksiz içermelidir.", "A; kim (5-A), ne (çöp toplama), nerede (park), ne zaman (salı öğleden sonra), neden (temiz ortam) bilgilerini içerir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: öğrenciler çalışmıştır, eğlenmemiştir.", "C": "Eksik adım: kim, ne ve neden eksiktir.", "D": "Aşırı genelleme: her gün denmemiştir."}, beceri="5N1K özeti", mantik="K5b özet"))
S.append(Q("O", ["metin", "olumsuz", "cevaplanamayan soru"], "metin", "Dinlenen bir öyküde şöyle denmektedir: \"Pazartesi sabahı Ayşe, okulun bahçesinde yaralı bir serçe buldu. Serçeyi yumuşak bir bezle kutuya koyup öğretmenine götürdü.\"\n\n<b>Aşağıdaki sorulardan hangisinin cevabı dinlenen metinde <u>yoktur</u>?</b>",
  ["Serçe neden yaralanmıştı?", "Serçeyi kim buldu?", "Serçe nerede bulundu?", "Ayşe serçeyi kime götürdü?"], "A", "Yüzey anlam sorularının cevapları metinde açıkça bulunmalıdır.", "Metinde serçenin neden yaralandığı söylenmemiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: cevabı Ayşe'dir.", "C": "Ters ilişki: cevabı okul bahçesidir.", "D": "Ters ilişki: cevabı öğretmenidir."}, beceri="cevaplanamayan soru", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "olay sırası"], "metin", "Dinlenen bir öyküde olaylar şöyle anlatılıyor: \"Mert sabah erkenden uyandı. Kahvaltısını yaptıktan sonra çantasını hazırladı. Okula giderken yolda arkadaşı Kerem'le karşılaştı ve birlikte yürüdüler.\" Olaylar karışık verilmiştir:\n1. Kerem'le karşılaştı.\n2. Çantasını hazırladı.\n3. Uyandı.\n4. Kahvaltısını yaptı.\n\n<b>Olayların dinlenen metindeki sırası hangisidir?</b>",
  ["3 - 4 - 2 - 1", "3 - 2 - 4 - 1", "4 - 3 - 2 - 1", "3 - 4 - 1 - 2"], "A", "Olay sırası, metindeki zaman sözcüklerinden çıkarılır.", "Uyandı (3), kahvaltı (4), çanta (2), Kerem (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: çanta kahvaltıdan sonra hazırlanmıştır.", "C": "Ters ilişki: önce uyanılır.", "D": "Eksik adım: karşılaşma okul yolundadır."}, beceri="olay sırası", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Selin şöyle diyor: \"Bir haberi dinlerken yalnızca olayın kimin başına geldiğini anlamam yeterlidir.\"\n\n<b>Selin'in düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Bir haberi dinlerken kim, ne, nerede, ne zaman, nasıl ve neden sorularının cevaplarını belirlerim.\"", "\"Bir haberi dinlerken yalnızca olayın yerini anlamam yeterlidir.\"", "\"Bir haberi dinlerken spikerin giysilerine dikkat ederim.\"", "\"Bir haberi dinlerken yalnızca başlığı dinlerim.\""], "A", "Yüzey anlam, 5N1K sorularının cevaplarıyla belirlenir.", "A, haberin temel bilgilerinin tümünü kapsar.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yine tek bilgiyle yetinir.", "C": "Doğru ama ilgisiz: içerikle ilgili değildir.", "D": "Eksik adım: ayrıntılar kaçırılır."}, beceri="5N1K", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("K", ["metin", "soru-cevap", "uyum"], "metin", "Dinlenen bir haberde şöyle denmektedir:\n\n\"" + T1 + "\"\n\n<b>\"İtfaiye ekipleri tarafından\" cevabı aşağıdaki sorulardan hangisine aittir?</b>",
  ["Evlerdeki insanlar kimler tarafından kurtarıldı?", "Sel nerede oldu?", "Sel ne zaman oldu?", "Sel neden oldu?"], "A", "Cevap, onu isteyen soru sözcüğüyle eşleşir.", "\"Kimler tarafından\" sorusu, kurtaranları sorar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: cevabı Karadeniz'deki köydür.", "C": "Karıştırılan kavram: cevabı dün gecedir.", "D": "Karıştırılan kavram: cevabı yağmurdur."}, beceri="soru-cevap uyumu", mantik="K9 uyum", baglam=False))

O = []
O.append(M("K", "resim", D(T1),
  [("a", "Haberdeki olayın ne olduğunu, nerede ve ne zaman yaşandığını yazınız.", "Sel; Karadeniz'deki bir köyde; dün gece", 6),
   ("b", "Evlerdeki kişileri kimlerin kurtardığını ve selin nedenini yazınız.", "İtfaiye ekipleri; aniden bastıran yağmur", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 2; b'de her bilgi 3 puan.", "Bilgiler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", D(T2),
  [("a", "Etkinliğin ne olduğunu ve nerede yapıldığını yazınız.", "Fidan dikme; okul bahçesi", 6),
   ("b", "Kimin kime ne gösterdiğini bir cümleyle yazınız.", "Murat Bey, Zeynep ve Can'a fidanların nasıl dikileceğini gösterdi.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Bilgiler belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az doğru cevaplanan soruyu sayılarıyla yazınız.", "En çok: Kim? (22) · En az: Neden? (10)", 6),
   ("b", "Öğrencilerin \"Neden?\" sorusunu daha iyi cevaplayabilmesi için dinlerken neye dikkat etmeleri gerektiğini yazınız.", "\"Çünkü, bu yüzden, için\" gibi sebep bildiren sözlere dikkat etmek.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", D(T6),
  [("a", "Metindeki kişileri ve her birinin ne yaptığını yazınız.", "Elif ve Emre: hayvanları besledi · Veteriner hekim: aşı yaptı", 5),
   ("b", "Metne göre cevabı \"hafta sonu\" ve \"mahallelerindeki hayvan barınağında\" olan iki soru yazınız.", "Elif ile Emre ne zaman çalıştı? · Elif ile Emre nerede çalıştı?", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her soru 3 puan.", "Bilgiler belirlenememiş.", **W("V06")))
O.append(M("Z", "metin", "Son zamanlarda dinlediğiniz ya da izlediğiniz bir haberi, bir okul duyurusunu veya bir videoyu düşününüz. Bu içeriği arkadaşlarınıza aktaran en az 8 cümlelik bir yazı yazınız. Yazınızda kim, ne, nerede, ne zaman, nasıl ve neden sorularının cevaplarını açıkça veriniz; dinlediğinizde/izlediğinizde olmayan bilgileri eklemeyiniz. Yazınızın sonunda, bu içerikle ilgili cevabını bulamadığınız bir soruyu da yazınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; kim 6; ne 6; nerede 6; ne zaman 6; nasıl 6; neden 6; cevabı olmayan soru 6; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Dinlediği/izlediği bir içeriği 5N1K sorularının cevaplarıyla eksiksiz aktaran, içerikte olmayan bilgi eklemeyen, sonunda cevabı içerikte bulunmayan bir soru yazan, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D5", "Dinlediğinin Yüzey Anlamı", S, O, kok)
