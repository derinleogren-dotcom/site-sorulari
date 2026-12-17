"""8 · T.8.4.15 · Geçiş ve bağlantı ifadeleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.15"; MET = "Yazılarında uygun geçiş ve bağlantı ifadelerini kullanır."; H = "Yazma · geçiş ve bağlantı ifadeleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Geçiş ve bağlantı ifadeleri cümleler ve paragraflar arasında anlam ilişkisi kurar: ilk olarak, ardından, son olarak (sıralama); oysaki, ancak, buna karşın (karşıtlık); başka bir deyişle, yani (açıklama, aynı düşünceyi farklı söyleme); özellikle (vurgulama, öne çıkarma); bu nedenle (sonuç). Uygun ifade, anlatılmak istenen ilişkiye göre seçilir; yazıya akıcılık ve bütünlük kazandırır."
q, t = yapici(K, ILKE, "geçiş ve bağlantı ifadeleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["ekmek"], "V01", "\"............ buğday tarlada hasat edilir. Ardından değirmende un hâline getirilir; un suyla yoğrulup hamur yapılır. ............ hamur fırında pişirilir.\"", "<b>Panellere uygun bu metinde boşluklara sırasıyla hangi ifadeler gelmelidir?</b>",
  ["İlk olarak – Son olarak", "Oysaki – Özellikle", "Başka bir deyişle – İlk olarak", "Son olarak – İlk olarak"], "Sıralama.",
  {"B": "Karşıtlık.", "C": "Açıklama.", "D": "Ters."}, "K1 sıralama ifadeleri"))
S.append(q("O", ["yağmur"], "V02", "", "<b>Panellerdeki durumu anlatan cümlede hangi bağlayıcı kullanılmalıdır?</b>",
  ["Ali güneşli bir gün bekliyordu ............ dışarı çıktığında yağmura yakalandı. → oysaki", "Ali güneşli bir gün bekliyordu ............ dışarı çıktığında yağmura yakalandı. → özellikle", "Ali güneşli bir gün bekliyordu ............ dışarı çıktığında yağmura yakalandı. → ilk olarak", "Ali güneşli bir gün bekliyordu ............ dışarı çıktığında yağmura yakalandı. → başka bir deyişle"], "Beklenti-gerçek.",
  {"B": "Vurgu.", "C": "Sıra.", "D": "Açıklama."}, "K2 karşıtlık"))
S.append(q("Z", ["eşittir"], "V03", "", "<b>Görseldeki eşittir işaretinin temsil ettiği bağlantı ifadesi hangisidir?</b>",
  ["Başka bir deyişle", "Oysaki", "Son olarak", "Özellikle"], "Aynı anlam.",
  {"B": "Karşıtlık.", "C": "Sıra.", "D": "Vurgu."}, "K3 simge-ifade"))
S.append(q("K", ["spot"], "V04", "", "<b>Spot ışığıyla öne çıkarılan kitap, hangi bağlantı ifadesinin işlevini anlatır?</b>",
  ["Özellikle", "Oysaki", "İlk olarak", "Başka bir deyişle"], "Vurgu.",
  {"B": "Karşıtlık.", "C": "Sıra.", "D": "Açıklama."}, "K4 vurgulama"))
S.append(q("O", ["yapboz"], "V05", "", "<b>Görseldeki boş yapboz parçası bir yazıda neyi temsil eder?</b>",
  ["İki paragraf arasında anlam bağı kuran geçiş ifadesini", "Metnin başlığını", "Yazarın adını", "Paragrafın son noktasını"], "Bağlantı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 geçiş işlevi"))
S.append(q("Z", ["köprü"], "V06", "\"Birinci paragraf: Kitap okumak kelime hazinemizi geliştirir. İkinci paragraf: Okudukça yeni sözcükler öğrenir, sözcük dağarcığımızı zenginleştiririz.\"", "<b>Köprünün ortasındaki tabelaya, iki paragrafı bağlamak için hangi ifade yazılmalıdır?</b>",
  ["Başka bir deyişle", "Oysaki", "İlk olarak", "Buna karşın"], "Açıklayarak bağlar.",
  {"B": "Karşıtlık yok.", "C": "Sıra değil.", "D": "Karşıtlık."}, "K6 paragraf köprüsü"))
S.append(q("K", ["sütun"], "V07", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Karşıtlık bildiren \"oysaki\", vurgulama bildiren \"özellikle\"den daha çok kullanılmıştır.", "En çok kullanılan ifade \"ilk olarak\"tır.", "En az kullanılan ifade \"başka bir deyişle\"dir.", "Sıralama bildiren iki ifade birlikte 33 kez kullanılmıştır."], "4<10.",
  {"B": "18.", "C": "3.", "D": "18+15."}, "K7 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["sabah"], "V08", "", "<b>Panellerdeki sabahı anlatan bir paragrafın son cümlesine en uygun başlangıç hangisidir?</b>",
  ["Son olarak servisten inip okul bahçesine girdim.", "İlk olarak çalar saatim çaldı.", "Oysaki kahvaltı yapmamıştım.", "Başka bir deyişle uyandım."], "4. panel.",
  {"B": "1. panel.", "C": "Çelişki.", "D": "Yanlış."}, "K8 son olarak"))
S.append(q("Z", ["iki çocuk"], "V09", "", "<b>Panelleri karşılaştıran cümlede boşluğa hangisi gelmelidir? \"Elif boş zamanlarını bahçede top oynayarak geçirir; ............ Emre odasında kitap okumayı sever.\"</b>",
  ["oysaki", "özellikle", "ilk olarak", "son olarak"], "Karşıtlık.",
  {"B": "Vurgu.", "C": "Sıra.", "D": "Sıra."}, "K9 karşılaştırma"))
S.append(q("K", ["pasta"], "V10", "", "<b>Grafiğe göre bu kompozisyonla ilgili hangisi doğrudur?</b>",
  ["\"İlk olarak, son olarak\" gibi ifadelerin işlevi en büyük paya sahiptir.", "Karşıtlık bildiren bağlayıcılar en çok kullanılmıştır.", "Açıklama işlevi vurgulamadan fazladır.", "Vurgulama işlevi hiç kullanılmamıştır."], "Sıralama %40.",
  {"B": "%20.", "C": "15<25.", "D": "%25."}, "K10 pasta işlev", tur="grafikli"))
S.append(q("O", ["tren"], "V11", "", "<b>Tren benzetmesinde vagonlar arasındaki bağlantı halkaları yazıda neye karşılık gelir?</b>",
  ["Paragrafları birbirine bağlayan geçiş ifadelerine", "Paragrafların içindeki cümlelere", "Yazının başlığına", "Kaynakçaya"], "Halka.",
  {"B": "Vagon içi.", "C": "Lokomotif değil.", "D": "Değil."}, "K11 benzetme"))
S.append(q("Z", ["deney"], "V12", "I. İlk olarak tohumu toprağa bıraktık.\nII. Oysaki saksıyı suladık.\nIII. Son olarak tohumun filizlendiğini gördük.", "<b>Panellerdeki deneyi anlatan bu cümlelerden hangilerinde bağlayıcı doğru kullanılmıştır?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "Oysaki yanlış.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K12 öncüllü doğru kullanım"))
S.append(q("K", ["boşluklu"], "V13", "\"(1) ...... yaz tatilinde köye gittik. (2) ...... dedemin bahçesindeki kirazları topladık. Herkes denizi sever; (3) ...... ben dağları daha çok severim. (4) ...... dedemle vedalaşıp şehre döndük.\"", "<b>Numaralı kutulara sırasıyla hangi ifadeler gelmelidir?</b>",
  ["İlk olarak – Ardından – oysaki – Son olarak", "Oysaki – İlk olarak – özellikle – Ardından", "Son olarak – Oysaki – ilk olarak – Ardından", "İlk olarak – Oysaki – son olarak – Ardından"], "Sıra ve karşıtlık.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K13 boşluk doldurma"))
S.append(t("O", ["başka bir deyişle"], "<b>\"Başka bir deyişle\" ifadesi hangi cümlede doğru kullanılmıştır?</b>",
  ["Dedem çok tutumludur; başka bir deyişle parasını gereksiz yere harcamaz.", "Hava çok güzeldi; başka bir deyişle yağmur yağdı.", "Başka bir deyişle sabah erken kalktım.", "Kitabı okudum; başka bir deyişle sinemaya gittim."], "Aynı düşünce.",
  {"B": "Çelişki.", "C": "Bağ yok.", "D": "Farklı."}, "K14 doğru kullanım"))
S.append(t("Z", ["özellikle"], "\"Bütün meyveleri severim; ............ yazın taze kiraz yemek bana çok keyif verir.\"\n\n<b>Boşluğa hangisi gelmelidir?</b>",
  ["özellikle", "oysaki", "ilk olarak", "başka bir deyişle"], "Vurgu.",
  {"B": "Karşıtlık.", "C": "Sıra.", "D": "Açıklama."}, "K15 özellikle"))
S.append(t("K", ["olumsuz"], "<b>Hangi cümlede bağlantı ifadesi anlama uygun kullanılmamıştır?</b>",
  ["Çok çalıştı; oysaki sınavı kazandı.", "Çok çalıştı; oysaki sınavı kazanamadı.", "Önce ödevini yaptı, son olarak çantasını hazırladı.", "Spor yapmayı sever, özellikle yüzmeyi."], "Karşıtlık yok.",
  {"B": "Uygun.", "C": "Uygun.", "D": "Uygun."}, "K16 hatalı kullanım"))
S.append(t("O", ["işlev"], "<b>Aşağıdaki eşleştirmelerden hangisi <u>yanlıştır</u>?</b>",
  ["oysaki – sıralama", "ilk olarak – sıralama", "özellikle – vurgulama", "başka bir deyişle – açıklama"], "Karşıtlık.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K17 işlev eşleme"))
S.append(t("Z", ["yeniden yazma"], "\"Telefonumu şarja taktım. Ödevimi yazdım. Yattım.\"\n\n<b>Bu cümleleri bağlantı ifadeleriyle en akıcı biçimde birleştiren seçenek hangisidir?</b>",
  ["İlk olarak telefonumu şarja taktım, ardından ödevimi yazdım; son olarak yattım.", "Oysaki telefonumu şarja taktım, özellikle ödevimi yazdım, yattım.", "Başka bir deyişle telefonumu şarja taktım ve yattım.", "Telefonumu şarja taktım ödevimi yazdım yattım."], "Sıra.",
  {"B": "Uyumsuz.", "C": "Eksik.", "D": "Bağsız."}, "K18 birleştirme"))
S.append(t("K", ["katkı"], "<b>Geçiş ve bağlantı ifadelerinin yazıya en önemli katkısı hangisidir?</b>",
  ["Düşünceler arasındaki ilişkiyi göstererek akıcılık ve bütünlük sağlamak", "Yazıyı uzatmak", "Yazım yanlışlarını gidermek", "Başlığı belirlemek"], "Akıcılık.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 katkı"))
S.append(t("O", ["uzun şıklı"], "<b>Yazılarında geçiş ve bağlantı ifadelerini doğru kullanan bir öğrencinin tutumu hangisidir?</b>",
  ["Cümle ve paragraflar arasındaki anlam ilişkisini belirler; sıralamada \"ilk olarak, son olarak\", karşıtlıkta \"oysaki\", açıklamada \"başka bir deyişle\", vurgulamada \"özellikle\" gibi ifadeleri seçer; bunları aşırıya kaçmadan, anlama uygun yerlerde kullanarak yazısını akıcı kılar.", "Her cümlenin başına aynı bağlayıcıyı koyar.", "Bağlayıcıları anlamına bakmadan rastgele kullanır.", "Hiç bağlayıcı kullanmadan kısa cümleler sıralar."], "Bilinçli.",
  {"B": "Tekrar.", "C": "Rastgele.", "D": "Kopuk."}, "K20 kullanım süreci"))
O = []
O.append(om("K", "V15", [("a", "Tahtadaki akış şemasına bir işin üç aşamasını yazıp okların üzerindeki kutulara uygun geçiş ifadelerini yerleştiriniz.", "İlk olarak, ardından, son olarak", 8), ("b", "Bu ifadelerin işlevini yazınız.", "Sıralama", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V09", [("a", "Panellerdeki iki çocuğu \"oysaki\" kullanarak karşılaştıran bir cümle yazınız.", "Uygun", 6), ("b", "Aynı karşılaştırmayı \"başka bir deyişle\" ile açıklayan ikinci bir cümle ekleyiniz.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V12", [("a", "Paneldeki deneyi \"ilk olarak\" ve \"son olarak\" ifadelerini kullanarak dört cümleyle anlatınız.", "Uygun", 9), ("b", "Bir cümlede \"özellikle\" kullanınız.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V14", [("a", "Çalışmadan sonra en çok artış gösteren öğrenciyi ve artış miktarını yazınız.", "Dördü de 4 arttı; eşit", 5), ("b", "Bağlayıcı kullanımının artmasının yazılara etkisini açıklayınız.", "Akıcılık, bütünlük", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Teknolojinin hayatımıza etkileri\" konulu bir kompozisyon yazınız. Yazınızda \"ilk olarak, son olarak, oysaki, başka bir deyişle, özellikle\" ifadelerinin tamamını anlamlarına uygun biçimde kullanınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Beş ifadenin doğru kullanımı (25); paragraf geçişleri (10); konu bütünlüğü (8); yazım (10).", "Metin yok.",
  puan=53, beklenen="Beş bağlayıcının yerinde kullanıldığı kompozisyon.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_15", "Geçiş ve bağlantı ifadeleri", S, O, kok)
