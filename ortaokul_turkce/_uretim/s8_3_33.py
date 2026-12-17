"""8 · T.8.3.33 · Yazılı metin ile medya sunumunu karşılaştırma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.33"; MET = "Edebî eserin yazılı metni ile medya sunumunu karşılaştırır."; H = "2. Tema · eser ve uyarlama"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Bir edebî eserin film, dizi, çizgi film, tiyatro ya da radyo uyarlaması; kahramanlar, mekân, zaman ve olay yönünden yazılı metinle karşılaştırılır. Uyarlamalarda kahraman eklenebilir/çıkarılabilir, mekân ve zaman değiştirilebilir, olay sırası değişebilir. Yazılı metin okurun hayal gücüne, görsel sunum ise görüntü, ses ve müziğe dayanır."
q, t = yapici(K, ILKE, "eser ve uyarlama", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["iki panel"], "V01", "", "<b>Kitaptaki resim ile film sahnesi karşılaştırıldığında hangi ögede değişiklik yapılmıştır?</b>",
  ["Zaman", "Kahramanlar", "Mekânın türü (orman)", "Kahramanların sayısı"], "Gece→gündüz.",
  {"B": "Aynı.", "C": "Aynı.", "D": "Aynı."}, "K1 zaman değişikliği"))
S.append(q("O", ["sinema"], "V02", "", "<b>Ali ve Zeynep'in izlediği filmi, okudukları kitapla karşılaştırırken film için hangisi söylenebilir?</b>",
  ["Mekânı ve kahramanları görüntü ve sesle doğrudan gösterir.", "Okurun hayal gücünü kitaptan daha çok çalıştırır.", "Hiç görsel öge içermez.", "Yalnızca yazıyla anlatır."], "Görsel sunum.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K2 film özelliği"))
S.append(q("Z", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrencilerin yarısından fazlası filmi kitaptan daha çok beğenmiştir.", "Kitabı daha çok beğenenler en kalabalık gruptur.", "İkisini eşit beğenenler en az kişidir.", "Ankete toplam 32 öğrenci katılmıştır."], "10/32.",
  {"B": "16.", "C": "6.", "D": "32."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["tiyatro"], "V05", "", "<b>Bir romanın tiyatro uyarlamasını yazılı metinden ayıran özellik hangisidir?</b>",
  ["Olayların oyuncular tarafından sahnede canlı olarak canlandırılması", "Hiç diyalog içermemesi", "Okurun sayfaları kendisinin çevirmesi", "Mekânın yalnızca yazıyla betimlenmesi"], "Sahne.",
  {"B": "Ters.", "C": "Kitap.", "D": "Kitap."}, "K4 tiyatro"))
S.append(q("O", ["sıra"], "V06", "\"Kitapta Emre'nin hikâyesi okulda başlar; köyden göç etmesi ise geriye dönüşle anlatılır. Filmde ise olaylar köyden başlayarak sırayla gösterilir.\"", "<b>Bu karşılaştırmaya göre uyarlamada hangi değişiklik yapılmıştır?</b>",
  ["Olayların sunuluş sırası değiştirilmiştir.", "Kahramanın adı değiştirilmiştir.", "Mekânlar tamamen çıkarılmıştır.", "Hikâyenin sonu değiştirilmiştir."], "Sıra.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K5 olay sırası"))
S.append(q("Z", ["pasta"], "V07", "", "<b>Grafiğe göre film uyarlamasında en çok ve en az değişiklik yapılan ögeler sırasıyla hangisidir?</b>",
  ["Olay – zaman", "Mekân – kahraman", "Kahraman – olay", "Zaman – mekân"], "40/15.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K6 pasta en çok/az", tur="grafikli"))
S.append(q("K", ["çizgi film"], "V08", "", "<b>Kitap resmi ile çizgi film ekranı karşılaştırıldığında kahraman kadrosunda hangi değişiklik görülür?</b>",
  ["Defne çıkarılmış, köpek yerine kedi konmuştur.", "Yeni bir insan kahraman eklenmiştir.", "Hiçbir değişiklik yoktur.", "Can çıkarılmıştır."], "Kadro.",
  {"B": "Yok.", "C": "Var.", "D": "Can var."}, "K7 kadro değişikliği"))
S.append(q("O", ["gruplu"], "V09", "", "<b>Grafiğe göre dizi uyarlamasıyla ilgili hangisi doğrudur?</b>",
  ["Dizide kahraman, mekân ve olay sayılarının hepsi kitaptakinden fazladır.", "Dizide kahraman sayısı azaltılmıştır.", "Dizideki mekân sayısı kitaptakiyle aynıdır.", "Dizide olay sayısı kitaptakinin yarısıdır."], "Hepsi arttı.",
  {"B": "8→12.", "C": "5→9.", "D": "20→30."}, "K8 gruplu dizi", tur="grafikli"))
S.append(q("Z", ["animasyon"], "V10", "\"Defne romanı okurken uzay istasyonunu kendi hayal ettiği gibi canlandırdı; Emre ise animasyonda istasyonu hazır görüntülerle izledi.\"\n\nI. Yazılı metin, okurun hayal gücünü daha çok çalıştırır.\nII. Animasyon, mekânı görsel olarak somutlaştırır.\nIII. İki sunumda hikâyenin konusu tamamen farklıdır.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü"))
S.append(q("K", ["radyo"], "V11", "", "<b>Bir hikâyenin radyo tiyatrosu uyarlamasında dinleyici mekânı ve olayları en çok neyle algılar?</b>",
  ["Seslendirme, ses efektleri ve müzikle", "Renkli görüntülerle", "Sahne dekoruyla", "Kitabın resimleriyle"], "Ses.",
  {"B": "Görüntü yok.", "C": "Yok.", "D": "Yok."}, "K10 radyo uyarlaması"))
S.append(q("O", ["çizgi"], "V12", "", "<b>Grafiğe göre film uyarlamasının romanın okunmasına etkisiyle ilgili hangisi söylenebilir?</b>",
  ["Film yayımlandığı ay ödünç alma sayısı en yükseğe çıkmış, sonra azalmakla birlikte filmden öncekinden yüksek kalmıştır.", "Filmden sonra roman hiç okunmamıştır.", "Ödünç alma sayısı her ay azalmıştır.", "En yüksek sayı Ekim ayındadır."], "18; 9>5.",
  {"B": "Ters.", "C": "Ters.", "D": "4."}, "K11 çizgi etki", tur="grafikli"))
S.append(q("Z", ["köprü"], "V13", "", "<b>Kitap resmi ile film karesi karşılaştırıldığında uyarlamada hangi değişiklik yapılmıştır?</b>",
  ["Hikâyenin zamanı geçmişten günümüze taşınmış, mekân modernleştirilmiştir.", "Akarsu çıkarılmıştır.", "Hikâye geçmişe götürülmüştür.", "Hiçbir değişiklik yapılmamıştır."], "Eski→modern.",
  {"B": "Var.", "C": "Ters.", "D": "Var."}, "K12 zaman-mekân güncelleme"))
S.append(q("K", ["afiş"], "V15", "", "<b>Kitap kapağı ile film afişi karşılaştırıldığında film afişi için hangisi söylenebilir?</b>",
  ["Zamanı gündüze çevirmiş ve kahramanı öne çıkararak dikkat çekmeyi amaçlamıştır.", "Kitap kapağıyla tamamen aynıdır.", "Kaleyi çıkarmıştır.", "Gece sahnesini korumuştur."], "Gündüz, kahraman.",
  {"B": "Değil.", "C": "Kale var.", "D": "Ters."}, "K13 afiş karşılaştırma"))
S.append(t("O", ["kahraman"], "\"Romanda kahramanın yakın arkadaşı olan Mehmet, film uyarlamasında hiç yer almıyor.\"\n\n<b>Bu karşılaştırma hangi öge yönünden yapılmıştır?</b>",
  ["Kahramanlar", "Mekân", "Zaman", "Olay"], "Kişi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K14 öge belirleme"))
S.append(t("Z", ["neden"], "<b>Yönetmenlerin bir romanı filme uyarlarken bazı olayları çıkarmasının en olası nedeni hangisidir?</b>",
  ["Filmin süresinin sınırlı olması", "Romanın çok kısa olması", "Olayların hepsinin önemsiz olması", "Okurların romanı okumamış olması"], "Süre.",
  {"B": "Ters.", "C": "Değil.", "D": "İlgisiz."}, "K15 değişiklik nedeni"))
S.append(t("K", ["olumsuz"], "<b>Bir eserin yazılı metni ile film uyarlamasını karşılaştıran öğrenci aşağıdakilerden hangisini karşılaştırma ölçütü olarak <u>kullanmaz</u>?</b>",
  ["Sinema salonundaki koltukların rengi", "Kahramanlar", "Olayların sırası", "Mekân ve zaman"], "İlgisiz.",
  {"B": "Ölçüt.", "C": "Ölçüt.", "D": "Ölçüt."}, "K16 olumsuz ölçüt"))
S.append(t("O", ["mekân"], "\"Kitapta olaylar Anadolu'da küçük bir kasabada geçer. Dizi uyarlamasında ise olaylar İstanbul'da büyük bir şehirde geçmektedir.\"\n\n<b>Bu değişiklik hikâyenin hangi ögesini doğrudan etkilemiştir?</b>",
  ["Mekân", "Zaman", "Kahramanların adı", "Eserin yazarı"], "Yer.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K17 mekân değişikliği"))
S.append(t("Z", ["sadakat"], "<b>Bir uyarlamanın esere \"sadık\" olduğunu söyleyebilmek için aşağıdakilerden hangisi gereklidir?</b>",
  ["Kahraman, olay, mekân ve zamanın büyük ölçüde korunması", "Bütün kahramanların değiştirilmesi", "Hikâyenin sonunun tersine çevrilmesi", "Konunun tamamen değiştirilmesi"], "Korunma.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K18 esere bağlılık"))
S.append(t("K", ["dörtlü"], "\"(1) Romandaki kış mevsimi filmde yaza çevrilmiş. (2) Romandaki köy filmde kasabaya dönüşmüş. (3) Romandaki kahramanın kız kardeşi filmde erkek kardeş olmuş. (4) Romandaki yangın olayı filmde sel olarak gösterilmiş.\"\n\n<b>Numaralı değişikliklerin ilgili olduğu ögeler sırasıyla hangisidir?</b>",
  ["zaman – mekân – kahraman – olay", "mekân – zaman – olay – kahraman", "zaman – kahraman – mekân – olay", "olay – mekân – kahraman – zaman"], "Sıra.",
  {"B": "Değil.", "C": "2-3 ters.", "D": "Değil."}, "K19 dörtlü eşleme"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir romanın film uyarlamasını izleyen öğrencinin iki eseri en etkili biçimde karşılaştırma yolu hangisidir?</b>",
  ["Kahramanlar, mekân, zaman ve olaylar başlıklarından oluşan bir tablo hazırlar; her başlıkta kitapla filmi karşılaştırıp benzerlik ve farklılıkları yazar; yapılan değişikliklerin olası nedenlerini ve hikâyeye etkisini değerlendirir.", "Yalnızca hangisini daha çok beğendiğini söyler.", "Filmin süresini kitabın sayfa sayısıyla karşılaştırır.", "Filmi izlemeden kitaptan hareketle yorum yapar."], "Süreç.",
  {"B": "Öznel.", "C": "Yüzeysel.", "D": "Eksik."}, "K20 karşılaştırma yolu"))
O = []
O.append(om("K", "V03", [("a", "Okuduğunuz ve uyarlamasını izlediğiniz bir eser için tabloyu doldurunuz.", "Uygun", 8), ("b", "En dikkat çekici farkı belirtiniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V14", [("a", "Panodaki iki sütuna bir eserin kitabı ve filmiyle ilgili ikişer özellik yazınız.", "Uygun", 8), ("b", "Hangisini tercih ettiğinizi gerekçelendiriniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V13", [("a", "İki panel arasındaki iki farkı yazınız.", "Köprü, araçlar, binalar", 6), ("b", "Bu değişikliklerin hikâyenin zamanını nasıl etkilediğini açıklayınız.", "Günümüze taşınmış", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V09", [("a", "Her ögede dizide kitaba göre kaç artış olduğunu yazınız.", "4, 4, 10", 5), ("b", "Dizi yapımcılarının neden öge eklediğini yorumlayınız.", "Uzun yayın süresi", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okuduğunuz ve film, dizi ya da çizgi film uyarlamasını izlediğiniz bir eseri karşılaştıran bir yazı yazınız. Yazınızda kahramanlar, mekân, zaman ve olaylar bakımından en az birer benzerlik ya da farklılığa yer veriniz; son paragrafta hangi sunumu daha başarılı bulduğunuzu gerekçesiyle açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört öge karşılaştırması (28); gerekçeli değerlendirme (12); yazım (13).", "Metin yok.",
  puan=53, beklenen="Dört öge bakımından eser-uyarlama karşılaştırması.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_33", "Eser ve uyarlama", S, O, kok)
