"""7 · T.O.7.8 · Derin anlama yönelik üst düzey çıkarımlar · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.8"; MET = "Metnin derin anlamını belirlemeye yönelik üst düzey çıkarımlar yapabilme"
H = "1. Tema · 1-6. hafta · üst düzey çıkarım"
ETIKETLI = {}
TARIF = {
 "V01": "Asfalt çatlağından çıkan sarı çiçek.", "V02": "Asansör bozuk; Can merdivenle herkesten önce varıyor.",
 "V03": "Küçükten büyüğe domino dizisi.", "V04": "Derin köklü çınar ayakta, yüzeysel köklü genç ağaç devrik.",
 "V05": "Can'ın gölgesi astronot gölgesi.", "V06": "Aynı yağmur: sevinen çiftçi, kaçan piknikçi aile.",
 "V07": "Erirken çevresini aydınlatan mum.", "V08": "Tek başına kımıldamayan kaya, birlikte çekilince oynuyor.",
 "V09": "Yalnız martı; yıllar sonra genç martılara uçuş öğretiyor.", "V10": "Kavanoz: önce büyük taşlar sığar, önce kum konunca sığmaz.",
 "V11": "Telefondan kalpler uçuşan Defne; tozlu iki kişilik oyun, boş sandalye.", "V12": "Eskici arabasındaki radyo dedeye çocukluğunu hatırlatıyor.",
 "G01": "Sütun grafik: 7. sınıfların günlük ekran süresi ve aileyle sohbet süresi (dk).",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.8/"
bar(GK + "T7_O8_G01.png", ["Ekran (2024)", "Ekran (2026)", "Sohbet (2024)", "Sohbet (2026)"], [150, 210, 60, 35], "Günlük ortalama süre (dakika)", 240, "Dakika")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "gri asfaltın çatlağından başını uzatmış tek bir sarı çiçek vardır; çevresinde ayak izleri ve bisiklet tekerleği izi görülmektedir; çiçeğin üstüne güneş ışığı düşmektedir.",
"V02": "iki kare vardır: 1. karede asansörün kapısında \"bozuk\" işareti vardır ve önünde kalabalık bir kuyruk beklemektedir, Can da kuyruktadır; 2. karede Can merdivenleri tek tek çıkarak en üst kata herkesten önce varmıştır, aşağıda kuyruk hâlâ beklemektedir.",
"V03": "masada uzun bir domino dizisi vardır: en baştaki küçük taşa Zeynep'in parmağı dokunmuştur; taşlar giderek büyümekte, sondaki en büyük taş devrilmek üzeredir.",
"V04": "fırtınada iki ağaç ve toprağın kesiti vardır: solda kökleri toprağın derinlerine yayılmış yaşlı çınar ayakta durmaktadır; sağda kökleri yüzeyde kalmış genç ağaç devrilmiş, kökleri havadadır.",
"V05": "akşam bir odada Can masa lambasının önünde elinde oyuncak bir roketle durmaktadır; duvara düşen gölgesi bir astronotun gölgesidir.",
"V06": "aynı yağmurun yağdığı iki kare vardır: 1. karede kuru tarlası ıslanan çiftçi kollarını açmış, gülümsemektedir; 2. karede parkta piknik yapan bir aile ıslanan örtüyü bırakıp koşarak kaçmaktadır.",
"V07": "karanlık bir odada masanın ortasında yarısı erimiş yanan bir mum vardır; mumun ışığında Ali, Zeynep ve Elif kitap okumaktadır; mumun dibinde erimiş balmumu birikmiştir.",
"V08": "iki kare vardır: 1. karede Emre tek başına büyük bir kayaya bağlı halatı çekmekte, kaya kıpırdamamaktadır; 2. karede Emre, Ali, Defne ve Can birlikte çekmekte, kaya yerinden oynamıştır.",
"V09": "iki kare vardır: 1. karede bir martı sürüden ayrı, yalnız bir kayalıkta oturmaktadır; 2. karede yıllar sonra aynı martının çevresinde genç martılar dizilmiş, o kanadını açarak onlara uçuşu göstermektedir.",
"V10": "üç karelik bir kavanoz deneyi vardır: 1. karede boş kavanozun yanında büyük taşlar, çakıllar ve kum vardır; 2. karede önce büyük taşlar konmuş, çakıl ve kum araya dolmuş, kavanoz tam dolmuştur; 3. karede önce kum ve çakıl konmuş, büyük taşlar sığmayıp dışarıda kalmıştır.",
"V11": "gece odasında Defne sandalyede oturmaktadır; elindeki telefonun ekranından yukarı doğru yüzlerce kalp simgesi uçuşmaktadır; odanın kapısı kapalıdır; masadaki iki kişilik oyun tahtası toz içindedir ve ikinci sandalye boştur.",
"V12": "sokaktaki eskici arabasında eski bir lambalı radyo vardır; dede radyoya dokunmuş, gülümsemektedir; dedenin düşünce balonunda çocukken ailesiyle aynı radyonun başında oturduğu sahne vardır.",
}.items()}
ILKE = "Simgeler, karşıtlıklar ve ayrıntılar birlikte yorumlanarak metnin derin anlamına ulaşılır."
def q(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="üst düzey çıkarım", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="üst düzey çıkarım", mantik=mantik, **k)
S = []
S.append(q("O", ["simge"], "V01", "<b>Görselin iletmek istediği derin anlam hangisidir?</b>",
  ["Zor koşullar, yaşama tutunma isteğini yok edemez.", "Asfalt yollar çiçeklerle süslenmelidir.", "Bisikletliler çiçeklere dikkat etmelidir.", "Çiçekler en çok güneşli havada açar."], "Çatlak/gri asfalt (zorluk) – çiçek (direnç).",
  {"B": "Yüzeyde kalma.", "C": "Yüzeyde kalma: iz ayrıntıdır.", "D": "Yüzeyde kalma."}, "K1 simge"))
S.append(q("O", ["karşılaştırma"], "V02", "<b>İki kare birlikte düşünüldüğünde ulaşılabilecek en kapsamlı yargı hangisidir?</b>",
  ["Kolay yolu beklemek yerine emek isteyen yolu seçen, hedefine daha önce ulaşabilir.", "Asansörler sık sık bozulur.", "Merdiven çıkmak sağlıklıdır.", "Kalabalık yerlerde sabırlı olmak gerekir."], "Kuyruk hâlâ bekliyor, Can varmış.",
  {"B": "Yüzeyde kalma.", "C": "Dar kapsam.", "D": "Ters yorum: bekleyenler geride."}, "K2 iki kare"))
S.append(q("Z", ["neden-sonuç"], "V03", "<b>Görselden çıkarılabilecek en uygun ders hangisidir?</b>",
  ["Küçük bir başlangıç, zincirleme etkiyle büyük sonuçlar doğurabilir.", "Domino oyunu sabır ister.", "Büyük taşlar küçük taşları devirir.", "Oyuncakları dikkatli kullanmak gerekir."], "Küçük taş → giderek büyüyen taşlar.",
  {"B": "Yüzeyde kalma.", "C": "Ters yorum: küçük devirir.", "D": "Dayanaksız yorum."}, "K3 zincirleme"))
S.append(q("O", ["karşıtlık", "uzun şıklı"], "V04", "<b>Görseldeki karşıtlıkla verilmek istenen derin anlam hangisidir?</b>",
  ["Sağlam temellere ve köklü değerlere sahip olan, hayatın sarsıcı olayları karşısında ayakta kalabilir.", "Yaşlı ağaçlar her zaman genç ağaçlardan daha uzun boylu ve daha gösterişli olur.", "Fırtınalı havalarda ağaçların yakınında bulunmak insanlar için tehlikelidir.", "Genç ağaçların daha fazla sulanması ve güneş alan yerlere dikilmesi gerekir."], "Derin kök ayakta, yüzeysel kök devrik.",
  {"B": "Yüzeyde kalma: boy karşılaştırması yok.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K4 karşıtlık"))
S.append(q("K", ["hayal"], "V05", "<b>Duvardaki gölge Can hakkında neyi sezdirmektedir?</b>",
  ["Astronot olma hayalini", "Karanlıktan korktuğunu", "Lambanın bozuk olduğunu", "Roketi kırdığını"], "Oyuncak roket + astronot gölgesi.",
  {"B": "Dayanaksız yorum.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K5 gölge-hayal"))
S.append(q("Z", ["öncüllü"], "V06", "I. Aynı olay, kişilerin ihtiyaçlarına göre farklı değerlendirilebilir.\nII. Yağmur herkes için zararlıdır.\nIII. Bir durumun iyi ya da kötü olması bakış açısına bağlı olabilir.\n\n<b>Görselden hangi çıkarımlara ulaşılabilir?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "Çiftçi sevinçli, aile kaçıyor.",
  {"B": "Ters yorum: çiftçi seviniyor.", "C": "Ters yorum: II yanlış.", "D": "Ters yorum: II yanlış."}, "K6 bakış açısı", sabit_sira=True))
S.append(q("O", ["simge"], "V07", "<b>Mum, aşağıdaki kişilerden hangisini simgelemeye en uygundur?</b>",
  ["Kendini yorarak öğrencilerine bilgi veren fedakâr bir öğretmeni", "Ders çalışmayı sevmeyen bir öğrenciyi", "Elektrik kesintisinden şikâyet eden bir komşuyu", "Kitap toplamayı seven bir koleksiyoncuyu"], "Eriyerek (kendini tüketerek) çevresini aydınlatan mum.",
  {"B": "Ters yorum.", "C": "Yüzeyde kalma.", "D": "Dayanaksız yorum."}, "K7 simge-kişi"))
S.append(q("K", ["atasözü"], "V08", "<b>Görselin iletisini en iyi karşılayan atasözü hangisidir?</b>",
  ["Bir elin nesi var, iki elin sesi var.", "Damlaya damlaya göl olur.", "Sakla samanı, gelir zamanı.", "Ağaç yaşken eğilir."], "Tek başına olmayan, birlikte oluyor.",
  {"B": "Benzer ama farklı ileti: birikim.", "C": "İlgisiz.", "D": "İlgisiz."}, "K8 atasözü"))
S.append(q("Z", ["bağlam"], "V09", "<b>İki kare birlikte düşünüldüğünde martı hakkında ulaşılabilecek en doğru yargı hangisidir?</b>",
  ["Yalnız kalmayı göze alarak kendini geliştiren, zamanla başkalarına yol gösterir.", "Martılar yaşlandıkça sürüden uzaklaşır.", "Genç martılar uçmayı kendi kendine öğrenir.", "Kayalıklar martıların en sevdiği yerdir."], "Önce yalnız, sonra öğretmen.",
  {"B": "Ters yorum: sonradan sürü çevresinde.", "C": "Ters yorum: öğretiliyor.", "D": "Yüzeyde kalma."}, "K9 dönüşüm"))
S.append(q("Z", ["benzetme", "uzun şıklı"], "V10", "<b>Kavanoz zamanımızı, taşlar da yapacağımız işleri temsil ediyorsa görselin derin anlamı hangisidir?</b>",
  ["Önce önemli işlere yer açılırsa küçük işler de araya sığar; küçük işlerle başlayan ise önemli olanlara zaman bulamaz.", "Kavanozu doldururken kumu en sona bırakmak, taşların kırılmasını önlemenin en güvenli yoludur.", "Zamanımızı verimli kullanmak için büyük işleri bırakıp yalnızca küçük işleri hızla bitirmeliyiz.", "Bir işi yapmanın tek doğru yolu vardır ve herkes o yolu öğrenene kadar denemelidir."], "2. kare tam, 3. kare büyükler dışarıda.",
  {"B": "Yüzeyde kalma.", "C": "Ters yorum.", "D": "Aşırı genelleme."}, "K10 temsil"))
S.append(q("O", ["karşıtlık"], "V11", "<b>Görseldeki ayrıntılarla sezdirilen eleştiri hangisidir?</b>",
  ["Sanal ilgi artarken gerçek dostluklar ve paylaşımlar ihmal edilmektedir.", "Gece geç saatlere kadar oyun oynamak zararlıdır.", "Odalar düzenli tutulmalıdır.", "Telefonun şarjı her gece doldurulmalıdır."], "Yüzlerce kalp – tozlu oyun, boş sandalye.",
  {"B": "Ters yorum: oyun oynanmıyor.", "C": "Yüzeyde kalma.", "D": "Dayanaksız yorum."}, "K11 eleştiri"))
S.append(q("K", ["duygu"], "V12", "<b>Dedenin gülümsemesinin nedeni en doğru hangisidir?</b>",
  ["Radyonun ona çocukluğunu ve ailesiyle geçen güzel günleri hatırlatması", "Radyoyu ucuza satın alacak olması", "Eskicinin onu tanıması", "Radyodan sevdiği bir şarkının çalması"], "Düşünce balonunda aile ve aynı radyo.",
  {"B": "Dayanaksız yorum.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum: radyo eski, çalmıyor."}, "K12 hatıra"))
S.append(Q("Z", ["grafikli", "öncüllü"], "grafik", "Grafikte 7. sınıf öğrencilerinin günlük ortalama ekran süresi ve aileleriyle sohbet süresi verilmiştir: ekran 2024'te 150, 2026'da 210 dakika; sohbet 2024'te 60, 2026'da 35 dakika.\n\nI. Ekran süresi arttıkça aileyle sohbet süresi azalmıştır.\nII. 2026'da ekran süresi, sohbet süresinin altı katıdır.\nIII. Öğrenciler 2026'da ailelerini daha az sevmektedir.\n\n<b>Grafikten yapılan çıkarımlardan hangileri verilerle desteklenir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", ILKE, "150→210 artış, 60→35 azalış; 210 = 6×35; sevgi ölçülmemiş.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: sevgi ölçülmez.", "C": "Aşırı genelleme: III desteklenmez.", "D": "Aşırı genelleme: III desteklenmez."}, beceri="grafikten çıkarım", mantik="K13 grafik", sabit_sira=True, **V("G01")))
S.append(t("O", ["bağlam"], "Usta, çırağına önce bir yıl boyunca yalnızca odun taşıttı. Çırak sonunda dayanamayıp sordu: \"Ne zaman marangozluk öğreneceğim?\" Usta gülümsedi: \"Bir yıldır öğreniyorsun; artık hangi odunun hangi işe yarayacağını elinle bilirsin.\"\n\n<b>Ustanın sözlerinden çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Ustalık, sıradan görünen işlerdeki sabırlı deneyimle kazanılır.", "Çıraklar yalnızca odun taşımalıdır.", "Marangozluk bir yılda öğrenilir.", "Usta, çırağına güvenmemektedir."], "Odun taşırken odunu tanımayı öğrenmiş.",
  {"B": "Yüzeyde kalma.", "C": "Aşırı genelleme.", "D": "Ters yorum."}, "K14 örtük öğreti"))
S.append(t("Z", ["öncüllü"], "Köyün kuyusu yıllarca herkesin suyunu karşıladı. Bir yaz köylüler, kuyunun kendi bahçelerine yakın olmadığını söyleyerek her biri kendi kuyusunu kazdı. Ertesi yaz yer altı suyu azaldı; köydeki kuyuların hiçbirinden su çıkmadı.\n\nI. Ortak kaynaklar bölündüğünde herkes zarar görebilir.\nII. Bireysel çıkar, toplumun ortak yararını tehlikeye atabilir.\nIII. Köylüler kuyu kazmayı bilmemektedir.\n\n<b>Metnin derin anlamına yönelik yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Ortak kuyu → herkes kendi → hepsi kurur.",
  {"B": "Yüzeyde kalma: kuyular kazıldı.", "C": "Dayanaksız: III yanlış.", "D": "Dayanaksız: III yanlış."}, "K15 öncül-tema", sabit_sira=True))
S.append(t("O", ["yazar amacı"], "\"Büyük şehirde herkesin bir saati var ama kimsenin zamanı yok.\"\n\n<b>Bu cümlede yazarın vurgulamak istediği düşünce hangisidir?</b>",
  ["Şehir hayatının telaşı insanlara kendilerine ve birbirlerine ayıracak vakit bırakmamaktadır.", "Büyük şehirlerde saatler daha pahalıdır.", "Şehirde yaşayanlar dakik değildir.", "Herkes kol saati takmalıdır."], "Saat (nesne) – zaman (vakit) karşıtlığı.",
  {"B": "Yüzeyde kalma.", "C": "Ters yorum.", "D": "Yüzeyde kalma."}, "K16 sözcük oyunu"))
S.append(t("Z", ["uzun şıklı"], "Hikâyenin başında kasabanın tek fırıncısı, ekmeklerini yalnızca parası olanlara satıyordu. Bir kış gecesi fırının önünde üşüyen bir çocuğu içeri aldı, ona sıcak bir ekmek verdi. Hikâyenin son cümlesi şöyleydi: \"O kıştan sonra fırının kapısında bir sepet hep dolu durdu.\"\n\n<b>Son cümleden yola çıkılarak fırıncıyla ilgili hangisi çıkarılabilir?</b>",
  ["Fırıncı yaşadığı olaydan sonra değişmiş; ihtiyacı olanlar için kapısına her gün ücretsiz ekmek bırakmaya başlamıştır.", "Fırıncı o kıştan sonra ekmek satışlarını artırmak için kapısına yeni bir vitrin ve satış sepeti koymuştur.", "Fırıncı çocuğa verdiği ekmeğin parasını almak için sepeti kapıya koymuş ve çocuğun gelmesini beklemiştir.", "Fırıncı o kış çok fazla ekmek yaptığı için satamadığı ekmekleri atmak yerine kapıya bırakmak zorunda kalmıştır."], "Başta yalnız paralıya – çocuk olayı – kapıda hep dolu sepet.",
  {"B": "Yüzeyde kalma.", "C": "Ters yorum.", "D": "Dayanaksız yorum."}, "K17 karakter dönüşümü"))
S.append(t("K", ["metin"], "Dedem, bahçesine diktiği ceviz fidanının meyvesini göremeyeceğini biliyordu. Yine de her sabah onu suladı.\n\n<b>Bu metinden dede hakkında hangisi çıkarılabilir?</b>",
  ["Kendisinden sonrakileri düşünen, gelecek kuşaklar için emek veren biridir.", "Bahçe işlerinden hoşlanmaz.", "Ceviz yemeyi çok sever.", "Fidanın kuruyacağını düşünmektedir."], "Meyveyi göremeyecek ama suluyor.",
  {"B": "Ters yorum.", "C": "Ters yorum: meyveyi göremeyecek.", "D": "Ters yorum: suluyor."}, "K18 değer"))
S.append(t("O", ["bağlam"], "Kemancı, konserin ortasında telinin koptuğunu fark etti. Durmadı; kalan üç telle eseri sonuna kadar çaldı. Salon ayağa kalktığında bir eleştirmen şöyle yazdı: \"Bu akşam müziği keman değil, kemancı çaldı.\"\n\n<b>Eleştirmenin sözüyle anlatılmak istenen hangisidir?</b>",
  ["Başarıyı araçtan çok, kişinin ustalığı ve kararlılığı belirler.", "Kemanın kalitesi düşüktür.", "Konser yarıda kalmıştır.", "Kemancı, eser bitince yeni bir keman almıştır."], "Eksik telle tamamlanan eser.",
  {"B": "Yüzeyde kalma.", "C": "Metin yanlış okunmuş.", "D": "Dayanaksız yorum."}, "K19 yorum cümlesi"))
S.append(t("Z", ["ana düşünce"], "Rüzgâr, ağaca \"Seni kökünden sökeceğim!\" dedi ve bütün gücüyle esti. Ağaç eğildi, eğildi ama kırılmadı. Rüzgâr dindiğinde ağaç yavaşça doğruldu. Yanındaki kuru dal ise eğilemediği için çoktan kırılmıştı.\n\n<b>Metnin derin anlamı hangisidir?</b>",
  ["Esnek olabilen zorluklar karşısında ayakta kalır; katı olan kırılır.", "Rüzgârlı havalarda ağaçlar budanmalıdır.", "Kuru dallar ağaca zarar verir.", "Rüzgâr ağaçlardan güçlüdür."], "Eğilen ağaç – kırılan kuru dal karşıtlığı.",
  {"B": "Yüzeyde kalma.", "C": "Yüzeyde kalma.", "D": "Ters yorum: ağaç kırılmadı."}, "K20 fabl"))
O = []
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Görseldeki karşıtlığı yazınız.", "Derin kökler ayakta – yüzeysel kökler devrik", 6),
   ("b", "Kökün insan hayatında neyi simgeleyebileceğini bir örnekle açıklayınız.", "Değerler, aile, sağlam bilgi vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b simge 3, örnek 3.", "Karşıtlık belirlenmemiş.", **W("V04")))
O.append(M("O", "resim", R + D["V10"].strip(),
  [("a", "2. ve 3. kare arasındaki farkı yazınız.", "2'de önce büyük taşlar: hepsi sığar; 3'te önce kum: taşlar dışarıda", 6),
   ("b", "Taşlar ve kumun hayatınızda neyi temsil edebileceğini örnekleyiniz.", "Taş: ders, sağlık, aile · Kum: oyun, sosyal medya vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Fark belirlenmemiş.", **W("V10")))
O.append(M("Z", "metin", "Köyün kuyusu yıllarca herkesin suyunu karşıladı. Bir yaz köylüler, kuyunun kendi bahçelerine yakın olmadığını söyleyerek her biri kendi kuyusunu kazdı. Ertesi yaz yer altı suyu azaldı; köydeki kuyuların hiçbirinden su çıkmadı.",
  [("a", "Metnin derin anlamını bir cümleyle yazınız.", "Bireysel çıkar ortak yararı tüketir; paylaşılan kaynak birlikte korunmalı", 6),
   ("b", "Bu anlamı günümüzden bir örnekle ilişkilendiriniz.", "İklim, su tasarrufu, ortak alanlar vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Derin anlam belirlenmemiş."))
O.append(M("Z", "resim", R + D["V11"].strip(),
  [("a", "Görseldeki karşıt iki ögeyi ve anlamlarını yazınız.", "Kalpler (sanal ilgi) – tozlu oyun/boş sandalye (ihmal edilen gerçek ilişki)", 5),
   ("b", "Görsele bir başlık koyunuz.", "İletiye uygun başlık", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Karşıtlık belirlenmemiş.", **W("V11")))
O.append(M("Z", "metin", "Bir nesneyi (mum, anahtar, köprü, pusula gibi) simge olarak kullanarak derin bir anlam taşıyan kısa bir hikâye yazınız. Hikâyede bu anlamı doğrudan söylemeyiniz; okurun nesne ve olaylardan çıkarmasını sağlayınız. Hikâyenin altına, seçtiğiniz nesnenin neyi simgelediğini ve okurun hangi derin anlama ulaşmasını istediğinizi iki cümleyle açıklayınız. Hikâyeniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Simgenin tutarlı kullanımı 12; anlamın doğrudan söylenmeden sezdirilmesi 12; olay örgüsü 8; açıklama cümleleri 8; en az 8 cümle 5; yazım-noktalama 8.", "Hikâye yazılmamış.",
  puan=53, beklenen="Bir nesneyi simge olarak kullanan, derin anlamı sezdiren en az 8 cümlelik hikâye ve iki cümlelik açıklama.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O8", "Üst Düzey Çıkarım", S, O, kok)
