"""7 · T.K.7.9 · Konuşmada sesini uygun kullanma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.9"; MET = "Konuşmasında sesini uygun şekilde kullanabilme"
H = "1. Tema · 3-4. hafta · ses kullanımı"
ETIKETLI = {}
TARIF = {
 "V01": "Ses düzeyi göstergesi: alçak, uygun, yüksek.", "V02": "Konuşma hızı kadranları.", "V03": "Kütüphanede fısıltı, bahçede yüksek ses.",
 "V04": "Tonlama eğrileri: soru, bildirme, ünlem.", "V05": "Vurgu ve duraklama.", "V06": "Mikrofon mesafesi.",
 "G01": "Sütun grafik: sunumlarda ses kullanımıyla ilgili geri bildirimler.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.9/"
bar(GK + "T7_K9_G01.png", ["Çok alçak", "Çok hızlı", "Tekdüze", "Uygun"], [7, 10, 5, 12], "Sunumlarda ses kullanımıyla ilgili geri bildirimler", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "üç kare vardır; her karede aynı öğrenci konuşmaktadır ve yanında yedi basamaklı bir ses ölçer bulunur: 1. karede iki basamak doludur, dinleyici duymak için öne eğilmiştir; 2. karede dört basamak doludur, dinleyici gülümsemektedir; 3. karede yedi basamak da dolu ve kırmızıdır, dinleyici rahatsız ve üzgündür.",
"V02": "üç hız kadranı vardır: 1. kadranda ibre en soldadır (çok yavaş), 2. kadranda ortada yeşil bölgededir, 3. kadranda en sağda kırmızı bölgededir.",
"V03": "iki kare vardır: 1. karede kütüphanede Ayşe ile Can elleri ağızlarının önünde fısıldaşmaktadır (küçük ses dalgası); 2. karede okul bahçesinde Ayşe uzaktaki Can'a seslenmektedir (büyük ses dalgaları).",
"V04": "üç satırda ton eğrileri vardır: 1. satırda sonda yükselen eğri ve soru işareti; 2. satırda sonda alçalan eğri ve nokta; 3. satırda ortada sıçrayıp yükselen eğri ve ünlem işareti.",
"V05": "bir ses dalgası çizgisinde iki yerde dikey çizgiyle işaretli boşluk (duraklama) ve bir yerde yıldızla işaretli, diğerlerinden belirgin biçimde yüksek bir tepe (vurgu) vardır.",
"V06": "üç kare vardır: aynı öğrenci ayaklı mikrofona 1. karede çok yakındır (ağzı mikrofona değmektedir, kırmızı çarpı); 2. karede bir karış uzaktadır (yeşil tik); 3. karede çok uzaktadır (soluk, küçük ses dalgası, çarpı).",
}.items()}
ILKE = "Konuşmacı; sesinin yüksekliğini, hızını, tonlamasını, vurgu ve duraklamalarını ortama, dinleyiciye ve anlatmak istediği anlama göre ayarlar."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ses kullanımı", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ses kullanımı", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ses kullanımı", mantik=mantik, **k)
GT = "Grafikte 34 öğrencinin sunumları için arkadaşlarının ses kullanımıyla ilgili verdiği geri bildirimler gösterilmiştir; her sunuma bir geri bildirim verilmiştir.\n\n"
S = []
S.append(q("K", ["ses düzeyi"], "V01", "", "<b>Görsele göre en uygun ses düzeyi hangi karede kullanılmıştır?</b>",
  ["2. karede", "1. karede", "3. karede", "1. ve 3. karede"], "Gülümseyen dinleyici.", {"B": "Duyulmuyor.", "C": "Rahatsız.", "D": "İkisi de uygunsuz."}, "K1 uygun düzey"))
S.append(q("O", ["öncüllü"], "V01", "I. Çok alçak ses, dinleyicinin konuşmayı takip etmesini zorlaştırır.\nII. Çok yüksek ses, dinleyiciyi rahatsız eder.\nIII. Ses düzeyi dinleyicinin tepkisini etkilemez.\n\n", "<b>Numaralanmış yargılardan hangileri görsele göre doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K2 öncüllü ses düzeyi"))
S.append(q("K", ["hız"], "V02", "", "<b>Görsele göre etkili bir konuşmada konuşma hızı hangi kadrandaki gibi olmalıdır?</b>",
  ["2. kadrandaki gibi, ne çok yavaş ne çok hızlı", "1. kadrandaki gibi, çok yavaş", "3. kadrandaki gibi, çok hızlı", "Konuşma boyunca sürekli değişen biçimde"], "Yeşil bölge.",
  {"B": "Sıkıcı.", "C": "Anlaşılmaz.", "D": "Düzensiz."}, "K3 uygun hız"))
S.append(q("O", ["sonuç"], "V02", "", "<b>3. kadrandaki hızla konuşan birinin dinleyicide yaratacağı en olası sorun hangisidir?</b>",
  ["Söylenenlerin anlaşılamaması ve takip edilememesi", "Dinleyicinin uykusunun gelmesi", "Konuşmanın çok uzun sürmesi", "Sesin duyulmaması"], "Çok hızlı.",
  {"B": "Yavaş.", "C": "Ters.", "D": "Düzey."}, "K4 hızlı konuşma sonucu"))
S.append(q("K", ["ortam"], "V03", "", "<b>Ayşe'nin iki karedeki davranışından çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Ses düzeyi bulunulan ortama ve dinleyicinin uzaklığına göre ayarlanmalıdır.", "Her ortamda aynı ses düzeyi kullanılmalıdır.", "Kütüphanede yüksek sesle konuşulmalıdır.", "Bahçede fısıldaşmak gerekir."], "Ortama uyum.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K5 ortama göre ses"))
S.append(q("O", ["tonlama"], "V04", "", "<b>Satırlardaki ton eğrileri sırasıyla hangi cümle türlerine aittir?</b>",
  ["Soru – Bildirme – Ünlem", "Bildirme – Soru – Ünlem", "Ünlem – Bildirme – Soru", "Soru – Ünlem – Bildirme"], "Simgeler.",
  {"B": "Ters.", "C": "Ters.", "D": "2-3 ters."}, "K6 tonlama eşleme"))
S.append(q("Z", ["tonlama uygulama"], "V04", "\"Yarın okula geliyorsun\" sözü yalnızca tonlamayla soru cümlesine dönüştürülmek istenmektedir.\n\n", "<b>Bu cümle hangi satırdaki ton eğrisiyle söylenmelidir?</b>",
  ["1. satır", "2. satır", "3. satır", "Hiçbiri; tonlama anlamı değiştirmez"], "Sonda yükselen.",
  {"B": "Bildirme.", "C": "Ünlem.", "D": "Değiştirir."}, "K7 tonlamayla anlam"))
S.append(q("K", ["vurgu"], "V05", "", "<b>Ses dalgasındaki yıldızlı yüksek tepe neyi göstermektedir?</b>",
  ["Önemli bir sözcüğün vurgulanarak söylenmesini", "Konuşmanın bittiğini", "Konuşmacının nefes aldığını", "Sesin kısıldığını"], "Vurgu.",
  {"B": "Yok.", "C": "Duraklama.", "D": "Ters."}, "K8 vurgu"))
S.append(q("O", ["duraklama"], "V05", "", "<b>Dikey çizgiyle işaretli boşlukların konuşmaya katkısı hangisidir?</b>",
  ["Dinleyiciye düşünme fırsatı vererek anlamı belirginleştirmesi", "Konuşmayı hızlandırması", "Sesin yükselmesini sağlaması", "Konuşmanın tekdüze olmasını sağlaması"], "Duraklama.",
  {"B": "Ters.", "C": "Yok.", "D": "Ters."}, "K9 duraklama"))
S.append(q("Z", ["mikrofon"], "V06", "", "<b>Görsele göre mikrofon kullanımıyla ilgili en doğru öneri hangisidir?</b>",
  ["Mikrofonu ağızdan bir karış kadar uzakta tutarak konuşmak", "Mikrofonu ağza değecek kadar yakın tutmak", "Mikrofondan olabildiğince uzak durmak", "Mikrofonla konuşurken bağırmak"], "Yeşil tik.",
  {"B": "Çarpı.", "C": "Çarpı.", "D": "Uygunsuz."}, "K10 mikrofon mesafesi"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre ses kullanımıyla ilgili en sık görülen sorun hangisidir?</b>",
  ["Çok hızlı konuşma", "Çok alçak konuşma", "Tekdüze konuşma", "Yanlış tonlama"], "10.", {"B": "7.", "C": "5.", "D": "Grafikte yok."}, "K11 grafik en sık sorun"))
S.append(gr("O", ["hesaplama"], "<b>Ses kullanımında sorun yaşadığı belirtilen öğrenci sayısı kaçtır?</b>",
  ["22", "12", "34", "17"], "7+10+5.", {"B": "Uygun.", "C": "Toplam.", "D": "Yanlış."}, "K12 grafik toplam"))
S.append(gr("Z", ["öneri"], "<b>Grafiğe göre sınıfa verilecek en öncelikli ses eğitimi hangisi olmalıdır?</b>",
  ["Konuşma hızını ayarlama çalışması", "Tonlama çalışması", "Ses yükseltme çalışması", "Mikrofon kullanımı çalışması"], "En sık sorun.",
  {"B": "5.", "C": "7.", "D": "Veri yok."}, "K13 grafikten öncelik"))
S.append(t("K", ["vurgu anlamı"], "\"Ben yarın <u>kütüphaneye</u> gideceğim.\"\n\n<b>Altı çizili sözcük vurgulanarak söylendiğinde cümleye kazandırılan anlam hangisidir?</b>",
  ["Gidilecek yerin başka bir yer değil, kütüphane olduğu", "Gidecek kişinin başkası değil, konuşan olduğu", "Gitme zamanının yarın olduğu", "Gitmenin kesin olmadığı"], "Yer vurgusu.",
  {"B": "\"Ben\" vurgusu.", "C": "\"yarın\" vurgusu.", "D": "Yok."}, "K14 vurgu ile anlam"))
S.append(t("O", ["duygu"], "\"Defne, şiir dinletisinde hüzünlü bir şiir okuyacaktır.\"\n\n<b>Defne'nin sesini nasıl kullanması en uygundur?</b>",
  ["Şiirin duygusuna uygun olarak yavaş, yumuşak ve yerinde duraklamalarla okumak", "Hızlı ve neşeli bir tonla okumak", "Çok yüksek sesle bağırarak okumak", "Her dizeyi aynı tonla tekdüze okumak"], "Duyguya uygun.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Tekdüze."}, "K15 duyguya göre ses"))
S.append(t("Z", ["öncüllü"], "\"Kaan'ın sunumu hakkında arkadaşlarının notları: (I) 'Sesin arka sıralardan rahatça duyuluyordu.' (II) 'Önemli bilgileri vurgulayarak söylemen akılda kalmasını sağladı.' (III) 'Bütün sunumu aynı ses tonuyla yaptın, bu yüzden biraz sıkıldık.'\"\n\n<b>Numaralanmış notlardan hangileri Kaan'ın sesini etkili kullandığını gösterir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III olumsuz.", {"B": "II de.", "C": "III olumsuz.", "D": "III olumsuz."}, "K16 öncüllü geri bildirim"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki durumların hangisinde ses en uygun biçimde kullanılmıştır?</b>",
  ["Öğretmen, büyük bir salonda konuşurken sesini arka sıradakilerin duyacağı kadar yükseltti ve önemli kısımlarda kısa duraklamalar yaptı.", "Hastane koridorunda Eren arkadaşına yüksek sesle seslendi.", "Ece, sınıf sunumunu çok hızlı konuşarak iki dakikada bitirdi.", "Ali, masal anlatırken bütün karakterleri aynı tekdüze sesle konuşturdu."], "Ortam + duraklama.",
  {"B": "Ortama uygunsuz.", "C": "Hızlı.", "D": "Tekdüze."}, "K17 uygun ses kullanımı"))
S.append(t("K", ["tekdüzelik"], "<b>Konuşmada tekdüze bir ses tonu kullanmanın en olası sonucu hangisidir?</b>",
  ["Dinleyicinin ilgisinin dağılması", "Konuşmanın daha anlaşılır olması", "Dinleyicinin heyecanlanması", "Konuşmacının daha etkili görünmesi"], "Sıkıcılık.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K18 tekdüzelik sonucu"))
S.append(t("Z", ["nefes"], "\"Uzun bir cümlenin sonuna doğru Selin'in nefesi kesilmiş ve sesi kısılmıştır.\"\n\n<b>Selin'in bu sorunu önlemek için yapması gereken en uygun davranış hangisidir?</b>",
  ["Anlam bütünlüğünü bozmayan yerlerde kısa duraklamalar yaparak nefes almak", "Cümleyi daha hızlı söylemek", "Sesini kısarak konuşmak", "Uzun cümlelerden hiç söz etmemek"], "Duraklama + nefes.",
  {"B": "Kötüleştirir.", "C": "Duyulmaz.", "D": "Kaçınma."}, "K19 nefes yönetimi"))
S.append(t("O", ["ünlem"], "\"Harika, takımımız kazandı\"\n\n<b>Bu söz hangi tonlamayla söylenirse duygu en iyi aktarılır?</b>",
  ["Coşkulu ve yükselen bir tonla, sevinç vurgusuyla", "Alçalan, üzgün bir tonla", "Soru sorar gibi sonda yükselen bir tonla", "Fısıltıyla ve tekdüze"], "Ünlem/coşku.",
  {"B": "Uyumsuz.", "C": "Soru.", "D": "Uyumsuz."}, "K20 ünlem tonlaması"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Üç karedeki ses düzeylerini ve dinleyici tepkilerini açıklayınız.", "Alçak-duymuyor; uygun-memnun; yüksek-rahatsız", 6),
   ("b", "Uygun ses düzeyini belirlemek için iki ölçüt yazınız.", "Ortamın büyüklüğü, dinleyici uzaklığı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Her satırdaki ton eğrisinin hangi cümle türüne ait olduğunu yazınız.", "Soru, bildirme, ünlem", 6),
   ("b", "\"Bugün maç var\" sözünü üç farklı tonla söyleyişini yazıp anlamlarını açıklayınız.", "Bugün maç var? / Bugün maç var. / Bugün maç var!", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Vurgu ve duraklamanın konuşmadaki işlevlerini yazınız.", "Vurgu: önemli sözcüğü belirginleştirir; duraklama: anlamı ayırır, düşünme fırsatı verir", 6),
   ("b", "\"Bu sınavda en önemli şey düzenli çalışmaktır\" cümlesinde nerede vurgu ve duraklama yapacağınızı belirtiniz.", "Örn. \"en önemli şey / düzenli çalışmaktır\"; vurgu: düzenli", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: çok alçak 7, çok hızlı 10, tekdüze 5, uygun 12.",
  [("a", "Sorun yaşayan ve yaşamayan öğrenci sayılarını karşılaştırınız.", "22 sorunlu, 12 uygun", 5),
   ("b", "Tekdüze konuşan öğrencilere iki öneri yazınız.", "Tonlamayı duyguya göre değiştirmek, vurgu yapmak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okul törenindeki büyük salonda 200 kişiye \"Kitap okumanın önemi\" konulu üç dakikalık bir konuşma yapacağınızı düşününüz. Bu konuşmada sesinizi nasıl kullanacağınızı anlatan bir plan yazınız. Planınızda ses düzeyi, konuşma hızı, tonlama, vurgu ve duraklama ile mikrofon kullanımı konularının her birinde ne yapacağınızı gerekçeleriyle açıklayınız; konuşmanızdan bir cümle seçip vurgu ve duraklama yerlerini işaretleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ses düzeyi (8); hız (8); tonlama (8); vurgu-duraklama (8); mikrofon (7); işaretli cümle (8); yazım (6).", "Plan yok.",
  puan=53, beklenen="Ses ögelerinin her birini ortama göre gerekçelendiren ve örnek cümlede uygulayan plan.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K9", "Ses Kullanımı", S, O, kok)
