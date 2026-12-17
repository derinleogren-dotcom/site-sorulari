"""7 · T.D.7.1 · Dinlemede/izlemede materyal seçimi · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.1"; MET = "Dinlemede/izlemede materyal seçimini yönetebilme"
H = "1. Tema · 1-2. hafta · dinleme materyali seçimi"
ETIKETLI = {}
TARIF = {
 "V01": "Kerem kamp hazırlığında: çadır kurulumu, pizza, futbol videoları.", "V02": "Üç video kartı: onaylı doktor, abartılı kapak, kırık bağlantı.",
 "V03": "Defne'nin 10 dakikalık teneffüsü: kısa ve uzun video.", "V04": "Emre uçurtma yapmak istiyor: radyo ve adım adım video.",
 "V05": "Ali servisi beklerken kulaklıkla dinliyor.", "V06": "Sütun grafik: sınıfın tercih ettiği materyaller.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "Kerem kamp hazırlığı yapmaktadır, yanında sırt çantası vardır; düşünce balonunda dağ ve çadır bulunur. Önündeki tablette üç numaralı video kartı vardır: 1. kartta çadır kurulumu, 2. kartta pizza, 3. kartta futbol topu görülmektedir.",
"V02": "tablette üç video kartı vardır: 1. kartta önlüklü bir doktor ve köşede mavi onay rozeti; 2. kartta abur cubur, kocaman kırmızı ünlemler ve oklarla abartılı bir kapak; 3. kartta bulanık gri bir kutu ve kırık bağlantı simgesi bulunmaktadır.",
"V03": "Defne teneffüstedir; duvardaki saatte yalnızca 10 dakikalık dilim renklidir. Önünde iki video kartı vardır: 1. kartın süre çubuğu çok kısa, 2. kart ise art arda dört bölümden oluşan çok uzun bir seridir.",
"V04": "Emre uçurtma yapmayı öğrenmek istemektedir (düşünce balonunda uçurtma, makas, ip). Masada iki seçenek vardır: ekranı olmayan bir radyo ve el hareketlerini adım adım gösteren bir video.",
"V05": "Ali kaldırımda servisi beklemektedir; kulağındaki kulaklıktan ses dalgaları çıkmaktadır (sesli kitap ya da podcast), gözü yoldadır.",
"V06": "bir sınıftaki öğrencilerin en çok tercih ettiği dinleme/izleme materyallerini gösteren sütun grafik vardır: belgesel 9, podcast 4, sesli kitap 6, haber 3, çizgi film 11 öğrenci.",
}.items()}
ILKE = "Dinleyici/izleyici; amacına, konuya, süreye, ortama ve kaynağın güvenilirliğine göre uygun materyali seçer."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="materyal seçimi", mantik=mantik, **k, **V(v))
def gr(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="materyal seçimi", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="materyal seçimi", mantik=mantik, **k)
S = []
S.append(q("K", ["amaç"], "V01", "", "<b>Kerem'in amacına en uygun video hangisidir?</b>",
  ["1. video", "2. video", "3. video", "Hiçbiri"], "Kamp → çadır.", {"B": "Pizza ilgisiz.", "C": "Futbol ilgisiz.", "D": "1 uygun."}, "K1 amaca uygun seçim"))
S.append(q("O", ["gerekçe"], "V01", "", "<b>Kerem'in seçiminde dikkate aldığı ölçüt hangisidir?</b>",
  ["Materyalin dinleme/izleme amacıyla ilişkisi", "Videonun renkli olması", "Videonun en çok izlenen video olması", "Videonun en kısa video olması"], "Amaç ilişkisi.",
  {"B": "Yüzeysel.", "C": "Görselde yok.", "D": "Görselde yok."}, "K2 seçim ölçütü"))
S.append(q("K", ["güvenilirlik"], "V02", "", "<b>Sağlıklı beslenme hakkında bilgi edinmek isteyen biri için en güvenilir kaynak hangisidir?</b>",
  ["1. kart", "2. kart", "3. kart", "2. ve 3. kart"], "Uzman + onay.", {"B": "Abartılı kapak.", "C": "Kırık bağlantı.", "D": "İkisi de güvenilmez."}, "K3 güvenilir kaynak"))
S.append(q("Z", ["öncüllü"], "V02", "I. 2. kartın abartılı kapağı içeriğin güvenilirliğini sorgulatır.\nII. 3. karttaki materyale ulaşılamaz.\nIII. 1. kartın onay rozeti, içeriği paylaşan hesabın doğrulanmış olduğuna işaret eder.\n\n", "<b>Numaralanmış yargılardan hangileri görsele göre çıkarılabilir?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "Üçü de.", {"B": "Eksik.", "C": "III de doğru.", "D": "I de doğru."}, "K4 öncüllü güvenilirlik"))
S.append(q("O", ["süre"], "V03", "", "<b>Defne'nin hangi videoyu seçmesi daha uygundur?</b>",
  ["1. video, çünkü teneffüs süresine sığar.", "2. video, çünkü daha çok bilgi verir.", "2. video, çünkü bölümlere ayrılmıştır.", "İkisini de art arda izlemelidir."], "10 dk.",
  {"B": "Süreye sığmaz.", "C": "Süre aşılır.", "D": "Süre yetmez."}, "K5 süreye göre seçim"))
S.append(q("K", ["biçim"], "V04", "", "<b>Emre'nin seçmesi gereken materyal ve gerekçesi hangisidir?</b>",
  ["Video; el becerisi gerektiren adımları görmek gerekir.", "Radyo; dinlemek daha kolaydır.", "Radyo; ekran gözü yorar.", "Video; renkli olduğu için eğlencelidir."], "Görsel adım.",
  {"B": "Adım görülmez.", "C": "Gerekçe yanlış.", "D": "Gerekçe yüzeysel."}, "K6 biçime göre seçim"))
S.append(q("O", ["ortam"], "V05", "", "<b>Ali'nin materyal seçimi için en doğru yorum hangisidir?</b>",
  ["Gözünü yoldan ayırmadan yalnızca dinleyerek izlenebilecek sesli bir materyali seçmesi ortama uygundur.", "Yolda dikkatli olması gerektiği için video izlemesi daha uygundur.", "Servis beklerken hiçbir materyal dinlenmez.", "Sesli kitap yalnızca evde dinlenebilir."], "Ortam, güvenlik.",
  {"B": "Ters.", "C": "Aşırı genelleme.", "D": "Yanlış."}, "K7 ortama göre seçim"))
S.append(gr("K", ["sütun"], "V06", "", "<b>Grafiğe göre en çok ve en az tercih edilen materyaller sırasıyla hangileridir?</b>",
  ["Çizgi film – haber", "Belgesel – podcast", "Çizgi film – podcast", "Belgesel – haber"], "11 ve 3.",
  {"B": "İkisi de değil.", "C": "Podcast 4.", "D": "Belgesel 9."}, "K8 en çok-en az"))
S.append(gr("O", ["hesaplama"], "V06", "", "<b>Yalnızca kulakla dinlenen materyalleri (podcast, sesli kitap) seçen öğrenci sayısı kaçtır?</b>",
  ["10", "9", "13", "7"], "4+6.", {"B": "Belgesel.", "C": "Yanlış toplam.", "D": "Haber+podcast."}, "K9 grafik toplama"))
S.append(gr("Z", ["çıkarım"], "V06", "Öğretmen, öğrencilerin bilgi edinmeye yönelik materyalleri daha çok tercih etmesini istemektedir.\n\n", "<b>Grafiğe göre öğretmenin en çok teşvik etmesi gereken değişim hangisidir?</b>",
  ["Çizgi film izleyen öğrencilerin bir bölümünün belgesel ya da haber gibi bilgilendirici materyallere yönelmesi", "Belgesel izleyen öğrencilerin çizgi filme geçmesi", "Podcast dinleyenlerin sayısının azaltılması", "Haber izleyen öğrencilerin sesli kitaba yönelmesi"], "Eğlence ağırlıklı en büyük grup.",
  {"B": "Ters.", "C": "Ters.", "D": "Bilgilendiriciden ayrılır."}, "K10 grafikten öneri"))
S.append(t("K", ["bağlam"], "\"Zeynep, fen ödevi için depremler hakkında bilgi toplayacaktır.\"\n\n<b>Zeynep'in seçmesi gereken en uygun materyal hangisidir?</b>",
  ["Bir üniversitenin yer bilimleri bölümünün hazırladığı belgesel", "Deprem sahnesi olan bir macera filmi", "Bir şarkıcının deprem anısını anlattığı video", "Kaynağı belirsiz, \"Şok deprem gerçekleri!\" başlıklı video"], "Bilimsel, güvenilir.",
  {"B": "Kurgu.", "C": "Kişisel anı.", "D": "Kaynak belirsiz."}, "K11 ödeve göre seçim"))
S.append(t("O", ["ölçüt"], "<b>Aşağıdakilerden hangisi dinleme/izleme materyali seçerken kullanılacak bir ölçüt değildir?</b>",
  ["Materyalin en çok beğeni alan materyal olması", "Materyalin dinleyicinin yaşına uygun olması", "Materyalin kaynağının güvenilir olması", "Materyalin amaca uygun olması"], "Beğeni ölçüt değil.",
  {"B": "Ölçüt.", "C": "Ölçüt.", "D": "Ölçüt."}, "K12 ölçüt dışı"))
S.append(t("Z", ["öncüllü"], "\"Burak, İstanbul'un fethini öğrenmek için bir video arıyor. Bulduğu video 3 yıl önce bir tarih profesörü tarafından hazırlanmış, 15 dakika sürüyor ve altında kaynakça veriliyor.\"\n\nI. Hazırlayanın uzmanlığı\nII. Kaynakça bulunması\nIII. Videonun yayın tarihi\n\n<b>Burak bu videonun güvenilirliğini değerlendirirken numaralanmış bilgilerden hangilerinden yararlanmalıdır?</b>",
  ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "Tarihî konuda güncellik belirleyici değil; uzman+kaynakça.",
  {"B": "Kaynakça da.", "C": "Belirleyici değil.", "D": "I eksik."}, "K13 güvenilirlik ölçütleri"))
S.append(t("O", ["yaş"], "\"7. sınıf öğrencisi Elif, bir kanalın içeriklerinin '18 yaş üstü izleyiciler içindir' uyarısı taşıdığını görmüştür.\"\n\n<b>Elif'in yapması gereken en doğru davranış hangisidir?</b>",
  ["Yaşına uygun başka bir materyal seçmek", "Uyarıyı dikkate almadan izlemek", "Sesi kısarak izlemek", "Arkadaşlarına önermek"], "Yaş uygunluğu.",
  {"B": "Kural dışı.", "C": "Çözüm değil.", "D": "Yanlış."}, "K14 yaşa uygunluk"))
S.append(t("K", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi materyal seçimini doğru yönetmiştir?</b>",
  ["Kitap tanıtımı yapacak olan Ece, yazarla yapılmış güncel bir röportajı yayınevinin resmî sayfasından bulup dinledi.", "Sınava hazırlanan Can, konuyla ilgisi olmayan ama çok izlenen eğlenceli videoları izledi.", "Yemek yapmayı öğrenmek isteyen Ayşe, tarifleri kaynağı belli olmayan bir sesli mesajdan dinledi.", "Masal dinlemek isteyen küçük kardeşine Ali, korku filmi açtı."], "Amaç+güvenilir kaynak.",
  {"B": "Amaç dışı.", "C": "Kaynak belirsiz, biçim uygunsuz.", "D": "Yaşa uygunsuz."}, "K15 doğru seçim örneği"))
S.append(t("Z", ["sıralama"], "I. Bulunan materyallerin kaynağını ve süresini kontrol etme\nII. Dinleme/izleme amacını belirleme\nIII. Amaca uygun materyalleri arama\nIV. En uygun materyali seçip dinleme/izleme\n\n<b>Materyal seçme sürecinin doğru sıralaması hangisidir?</b>",
  ["II – III – I – IV", "III – II – I – IV", "II – I – III – IV", "I – II – III – IV"], "Amaç, arama, kontrol, seçme.",
  {"B": "Amaç önce.", "C": "Arama önce.", "D": "Amaç önce."}, "K16 süreç sırası"))
S.append(t("O", ["bağlam"], "\"Melis, hafta sonu ailesiyle gideceği müzeyi tanımak istiyor; ancak evde internet bağlantısı çok yavaş.\"\n\n<b>Melis için en uygun materyal hangisidir?</b>",
  ["Müzenin resmî sayfasındaki kısa sesli tanıtım kaydı", "Müze hakkında yüksek çözünürlüklü iki saatlik belgesel", "Müzeyi gezen birinin canlı yayını", "Müzeyle ilgili bir film"], "Bağlantı ve güvenilirlik.",
  {"B": "Yavaş bağlantıda zor.", "C": "Canlı yayın yüklenmez.", "D": "Kurgu, uzun."}, "K17 koşula göre seçim"))
S.append(t("Z", ["uzun şıklı"], "\"Okul gazetesinde 'İzlemeden önce düşün!' başlıklı bir yazı yayımlanmıştır.\"\n\n<b>Bu başlığın vermek istediği mesaj aşağıdakilerden hangisidir?</b>",
  ["Bir materyali izlemeye başlamadan önce amaca, kaynağa ve süreye uygun olup olmadığı değerlendirilmelidir.", "İzlenen her şey sonradan arkadaşlarla tartışılmalıdır.", "Hiçbir video izlenmemeli, yalnızca kitap okunmalıdır.", "Video izlerken not almak gerekir."], "Bilinçli seçim.",
  {"B": "Sonrası.", "C": "Aşırı.", "D": "İzleme sırası."}, "K18 bilinçli tüketim"))
S.append(q("K", ["değerlendirme"], "V02", "2. kartın kapağında \"Bunu izlemeyen pişman olur!!!\" yazmaktadır; videonun kimin tarafından hazırlandığı belli değildir.\n\n", "<b>Bu videoyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Abartılı ifadeler ve belirsiz kaynak, videonun güvenilirliğini düşürür.", "Çok dikkat çektiği için güvenilirdir.", "Ünlem işaretleri bilginin doğruluğunu gösterir.", "Kapak videonun içeriği hakkında bilgi vermez, izlenmelidir."], "Güvenilmez göstergeler.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Değerlendirmeyi atlar."}, "K19 abartılı kapak"))
S.append(q("O", ["karşılaştırma"], "V03", "Defne, hafta sonu boş vaktinde bir konuyu ayrıntılı öğrenmek istemektedir.\n\n", "<b>Bu durumda Defne için en uygun seçim ve gerekçesi hangisidir?</b>",
  ["2. video; süre yeterli olduğunda ayrıntılı bölümler daha çok bilgi sunar.", "1. video; kısa videolar her zaman daha iyidir.", "Hiçbiri; hafta sonu video izlenmez.", "1. video; teneffüs süresine sığar."], "Koşul değişti.",
  {"B": "Genelleme.", "C": "İlgisiz.", "D": "Bağlam teneffüs değil."}, "K20 koşula göre değişen seçim"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Kerem hangi videoyu seçmelidir? Gerekçesini yazınız.", "1. video; kamp amacına uygun", 6),
   ("b", "Diğer iki videonun hangi durumlarda uygun olabileceğini yazınız.", "Yemek yapmak / maç izlemek isteyen biri için", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Kartları güvenilirlik bakımından sıralayınız.", "1 güvenilir; 2 şüpheli; 3 ulaşılamaz", 6),
   ("b", "Bir kaynağın güvenilir olduğunu gösteren iki ipucu yazınız.", "Uzman hazırlayan, onaylı hesap, kaynakça vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "grafik", R + D["V06"].strip(),
  [("a", "Grafikte toplam kaç öğrencinin tercihi gösterilmiştir?", "33", 6),
   ("b", "Grafiğe göre sınıfa bir materyal önerisi yazınız ve gerekçelendiriniz.", "Örn. belgesel; bilgilendirici ve ilgi görüyor", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "resim", R + D["V04"].strip(),
  [("a", "Emre için en uygun materyali seçip gerekçelendiriniz.", "Video; adımlar görülmeli", 5),
   ("b", "Radyonun daha uygun olacağı bir öğrenme durumu yazınız.", "Örn. bir şiir ya da hikâye dinlemek", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("Z", "metin", "Sınıfınız \"Su tasarrufu\" konulu bir proje hazırlayacaktır. Projede kullanmak üzere dinleme/izleme materyali seçme planınızı yazınız. Planınızda amacınızı, materyal aramak için kullanacağınız iki kaynağı, materyalleri değerlendirirken kullanacağınız en az dört ölçütü ve seçtiğiniz materyali projede nasıl kullanacağınızı açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Amaç (8); iki kaynak (10); dört ölçüt (20); kullanım (10); düzen ve yazım (5).", "Plan yazılmamış.",
  puan=53, beklenen="Amacı, kaynakları, ölçütleri ve kullanımı açıklayan materyal seçme planı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D1", "Dinleme Materyali Seçimi", S, O, kok)
