"""8 · T.8.3.28 · Vurgulama biçimleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.28"; MET = "Metinde önemli noktaların vurgulanış biçimlerini kavrar."; H = "2. Tema · vurgulama biçimleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Metinlerde önemli noktalar altını çizme, koyu (kalın) ya da eğik (italik) yazma, renklendirme, farklı punto veya yazı tipi kullanma, çerçeve/kutu içine alma gibi yollarla vurgulanır. Vurgulama okurun dikkatini önemli bilgiye çeker, hatırlamayı kolaylaştırır; ancak aşırı vurgulama etkisini yitirir."
q, t = yapici(K, ILKE, "vurgulama biçimleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["altı çizili"], "V01", "", "<b>Görseldeki sayfada kullanılan vurgulama yolu hangisidir?</b>",
  ["Altını çizme", "Koyu yazma", "Eğik yazma", "Farklı punto kullanma"], "Kırmızı çizgi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 altını çizme"))
S.append(q("O", ["fosforlu"], "V02", "", "<b>Görseldeki sayfada sarıyla boyanan satırlar okur için ne ifade eder?</b>",
  ["Metnin önemli bulunan, sonradan kolayca bulunması istenen bölümleridir.", "Metnin yanlış yazılmış bölümleridir.", "Silinmesi gereken satırlardır.", "Metnin başlığıdır."], "Önem.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K2 renklendirme işlevi"))
S.append(q("Z", ["koyu"], "V03", "", "<b>Görseldeki sayfada bir satırın diğerlerinden kalın yazılması hangi amaca hizmet eder?</b>",
  ["Okurun dikkatini o satırdaki bilgiye çekmek", "Sayfayı daha uzun göstermek", "Yazım hatasını gizlemek", "Satırı okunmaz hâle getirmek"], "Dikkat.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K3 koyu yazma işlevi"))
S.append(q("K", ["dört parça"], "V04", "", "<b>Görseldeki dört sayfa parçasında kullanılan vurgulama yolları sırasıyla hangisidir?</b>",
  ["altını çizme – renklendirme – koyu yazma – eğik yazma", "koyu yazma – altını çizme – renklendirme – eğik yazma", "eğik yazma – renklendirme – altını çizme – koyu yazma", "renklendirme – koyu yazma – eğik yazma – altını çizme"], "Sıra.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K4 dörtlü eşleme"))
S.append(q("O", ["Elif"], "V05", "", "<b>Elif'in ders kitabında yaptığı çalışmanın ona en önemli katkısı hangisidir?</b>",
  ["Tekrar ederken önemli bilgileri hızla bulup hatırlamasını kolaylaştırır.", "Kitabın sayfalarını çoğaltır.", "Okumayı tamamen gereksiz kılar.", "Kitabı süsler."], "Tekrar.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K5 vurgulamanın yararı"))
S.append(q("Z", ["afiş"], "V06", "", "<b>Afişte başlığın büyük ve kalın yazılmasının nedeni hangisidir?</b>",
  ["Afişe bakan kişinin ilk olarak başlığı fark etmesini sağlamak", "Afişte yer kalmadığını göstermek", "Başlığı daha az önemli göstermek", "Resmi gizlemek"], "Punto.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K6 punto işlevi"))
S.append(q("K", ["sütun"], "V07", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrencilerin yarısından fazlası fosforlu kalem kullanmaktadır.", "En çok kullanılan yol altını çizmedir.", "Yapışkan not en az kullanılan yoldur.", "Altını çizme ile fosforlu kalem toplamı %65'tir."], "%30.",
  {"B": "35.", "C": "15.", "D": "65."}, "K7 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["bilgi kutusu"], "V08", "", "<b>Ders kitabı sayfasındaki renkli çerçeveli bilgi kutusunun işlevi hangisidir?</b>",
  ["Önemli bir bilgiyi metnin geri kalanından ayırarak öne çıkarmak", "Sayfayı boş göstermek", "Okurun o bilgiyi atlamasını sağlamak", "Sayfa numarasını belirtmek"], "Çerçeve.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K8 çerçeve işlevi"))
S.append(q("Z", ["sunum"], "V09", "\"Zeynep'in slaydında: Başlık: Su Döngüsü • Buharlaşma • <b>Yoğuşma</b> • Yağış\"\n\nI. Başlık büyük puntoyla yazılmıştır.\nII. Bir madde kırmızı ve kalın yazılarak vurgulanmıştır.\nIII. Slaytta hiçbir vurgulama yolu kullanılmamıştır.", "<b>Görsele göre yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü slayt"))
S.append(q("K", ["aşırı"], "V10", "", "<b>İki sayfa karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Sayfanın tamamını boyamak vurgulamayı etkisiz kılar; yalnızca önemli noktalar vurgulanmalıdır.", "Ne kadar çok satır boyanırsa o kadar iyi öğrenilir.", "Hiçbir satırı boyamamak en doğrusudur.", "İki sayfa arasında hiçbir fark yoktur."], "Aşırı vurgu.",
  {"B": "Ters.", "C": "Değil.", "D": "Fark var."}, "K10 aşırı vurgulama"))
S.append(q("O", ["ayraç"], "V11", "", "<b>Emre'nin kitabında kullandığı yöntemin vurgulamadaki farkı hangisidir?</b>",
  ["Önemli sayfaları kitabı karalamadan, kolayca bulunacak biçimde işaretler.", "Satırların altını çizer.", "Yazıyı kalınlaştırır.", "Kitabın kapağını değiştirir."], "Yapışkan not.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 yapışkan not"))
S.append(q("Z", ["gruplu"], "V12", "", "<b>Grafiğe göre vurgulayarak çalışmanın etkisiyle ilgili hangisi doğrudur?</b>",
  ["İki grup arasındaki hatırlama farkı zaman geçtikçe artmıştır.", "Vurgulamayan grup her ölçümde daha iyi hatırlamıştır.", "İki grup 7. günde eşit hatırlamıştır.", "Vurgulayan grubun hatırlama oranı hiç düşmemiştir."], "5→20→25.",
  {"B": "Ters.", "C": "65/40.", "D": "Düştü."}, "K12 gruplu fark", tur="grafikli"))
S.append(q("K", ["gazete"], "V13", "", "<b>Gazete ön sayfasında başlıkların farklı büyüklükte yazılması okura neyi gösterir?</b>",
  ["Haberlerin önem sırasını", "Haberlerin yazar adlarını", "Gazetenin fiyatını", "Haberlerin yanlış olduğunu"], "Hiyerarşi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K13 punto hiyerarşisi"))
S.append(t("O", ["eğik"], "<b>Bir metinde kitap adı ya da yabancı sözcüklerin eğik (italik) yazılmasının amacı hangisidir?</b>",
  ["Bu sözcükleri metnin geri kalanından ayırt etmek", "Okurun bu sözcükleri atlamasını sağlamak", "Metni daha kısa göstermek", "Yazım yanlışını belirtmek"], "Ayırt.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K14 italik işlevi"))
S.append(t("Z", ["seçim"], "<b>Ders notlarında sınavda mutlaka hatırlanması gereken bir tanımı vurgulamak isteyen öğrenci için en uygun yol hangisidir?</b>",
  ["Tanımı renkli kalemle boyayıp kutu içine almak", "Tanımı küçük ve soluk yazmak", "Tanımı silmek", "Tanımın yanına ilgisiz çizimler yapmak"], "Belirginlik.",
  {"B": "Ters.", "C": "Ters.", "D": "Dikkat dağıtır."}, "K15 uygun yol seçimi"))
S.append(t("K", ["olumsuz"], "<b>Aşağıdakilerden hangisi bir vurgulama yolu <u>değildir</u>?</b>",
  ["Metni baştan sona aynı biçimde yazmak", "Altını çizmek", "Koyu yazmak", "Farklı renk kullanmak"], "Ayrım yok.",
  {"B": "Vurgu.", "C": "Vurgu.", "D": "Vurgu."}, "K16 olumsuz vurgu"))
S.append(t("O", ["mesaj"], "\"Yarın saat 9'da toplanıyoruz, <b>kimliğinizi unutmayın!</b>\"\n\n<b>Bu mesajda bir bölümün kalın yazılmasının amacı hangisidir?</b>",
  ["Unutulmaması gereken önemli bir uyarıya dikkat çekmek", "Saati gizlemek", "Mesajı uzatmak", "Toplantıyı iptal etmek"], "Uyarı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K17 mesajda vurgu"))
S.append(t("Z", ["sözlü"], "<b>Konuşmada önemli bir noktayı vurgulamak için yazıdaki altını çizmenin yerini en çok hangisi tutar?</b>",
  ["Sesini yükseltip o sözcüğe vurgu yapmak ve kısa bir duraklama vermek", "Daha hızlı konuşmak", "Sözcüğü hiç söylememek", "Konuyu değiştirmek"], "Sözlü vurgu.",
  {"B": "Ters.", "C": "Ters.", "D": "Değil."}, "K18 sözlü vurgu"))
S.append(t("K", ["kapsam"], "\"Bir öğrenci ders kitabının her sayfasındaki her satırın altını çizdi.\"\n\n<b>Bu öğrencinin yaptığı hata hangisidir?</b>",
  ["Önemli ile önemsizi ayırt etmediği için vurgulama işlevini yitirmiştir.", "Hiç vurgulama yapmamıştır.", "Renkli kalem kullanmıştır.", "Yalnızca başlıkları vurgulamıştır."], "Aşırılık.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K19 vurgulama hatası"))
S.append(t("O", ["uzun şıklı"], "<b>Bir bilgi metnini çalışırken vurgulama yollarını en etkili kullanan öğrencinin yaklaşımı hangisidir?</b>",
  ["Metni önce bir kez baştan sona okur; ardından yalnızca ana fikir, tanım ve anahtar kavramları seçip renk, altını çizme ya da kutu gibi tutarlı bir sistemle vurgular; tekrar ederken bu işaretlerden yararlanır.", "Okumadan önce bütün satırları boyar.", "Hiçbir yeri vurgulamadan metni ezberlemeye çalışır.", "Her paragrafı farklı ve rastgele renklerle boyar."], "Süreç.",
  {"B": "Aşırı.", "C": "Etkisiz.", "D": "Tutarsız."}, "K20 etkili vurgulama"))
O = []
O.append(om("K", "V15", [("a", "Üç not kartında kullanılan vurgulama yollarını yazınız.", "Punto, daire içine alma, ok", 6), ("b", "Bunlardan birini kendi ders notunuzda nasıl kullanacağınızı açıklayınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V14", [("a", "Defne'nin mesajındaki kırmızı ve kalın satırın amacını yazınız.", "Önemli bilgiye dikkat çekmek", 6), ("b", "Dijital ortamlarda kullanılan iki vurgulama yolu daha yazınız.", "Büyük harf, emoji, italik", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V10", [("a", "İki sayfadan hangisinin daha etkili vurgulandığını yazınız.", "İkinci sayfa", 4), ("b", "Nedenini açıklayınız.", "Seçici vurgulama", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("Z", "V12", [("a", "7. gündeki iki grup arasındaki farkı yazınız.", "25 puan", 5), ("b", "Grafiğe dayanarak vurgulamanın öğrenmeye etkisini açıklayınız.", "Kalıcılığı artırır", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Sınıf panosuna asılacak \"Deprem anında yapılması gerekenler\" konulu kısa bir bilgilendirme metni hazırlayınız. Metninizde başlık, en az üç madde ve bir uyarı cümlesi bulunsun. Hangi bölümü hangi vurgulama yoluyla (büyük punto, kalın yazı, renk, altını çizme, çerçeve vb.) öne çıkaracağınızı belirtip nedenini açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "İçerik (15); en az üç vurgulama yolu (15); gerekçeler (15); yazım (8).", "Metin yok.",
  puan=53, beklenen="Vurgulama yolları gerekçeli bilgilendirme metni.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_28", "Vurgulama biçimleri", S, O, kok)
