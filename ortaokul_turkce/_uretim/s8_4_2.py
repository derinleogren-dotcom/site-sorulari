"""8 · T.8.4.2 · Bilgilendirici metin yazma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.2"; MET = "Bilgilendirici metin yazar."; H = "Yazma · bilgilendirici metin"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Bilgilendirici metin, okuru bir konuda nesnel ve doğru bilgilerle aydınlatmak için yazılır. Giriş (konuyu tanıtma), gelişme (bilgileri tanımlama, örnek, karşılaştırma, sayısal veri, tanık gösterme ile açıklama) ve sonuç (toparlama) bölümlerinden oluşur. Bilgiler güvenilir kaynaklardan alınır; taslak yazılıp gözden geçirilir ve düzeltilir."
q, t = yapici(K, ILKE, "bilgilendirici metin", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["plan"], "V01", "", "<b>Görseldeki metin planında en büyük bloğun üç alt bölmeye ayrılması neyi gösterir?</b>",
  ["Gelişme bölümünde konunun farklı yönlerinin ayrı paragraflarda açıklanacağını", "Girişin en uzun bölüm olacağını", "Sonucun üç cümle olacağını", "Metnin başlıksız olacağını"], "Gelişme.",
  {"B": "Ters.", "C": "Değil.", "D": "İlgisiz."}, "K1 plan yapısı"))
S.append(q("O", ["taslak"], "V02", "", "<b>Emre'nin masasındaki buruşturulmuş kâğıtlar yazma sürecinin hangi özelliğini gösterir?</b>",
  ["Metnin birkaç taslakla geliştirilip yeniden yazıldığını", "Emre'nin yazmayı bıraktığını", "Metnin tek seferde yazıldığını", "Kâğıt israfının önemsiz olduğunu"], "Taslak.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K2 taslak süreci"))
S.append(q("Z", ["sandviç"], "V03", "", "<b>Sandviç modeline göre bilgilendirici metnin bölümleri katmanlarla nasıl eşleşir?</b>",
  ["Üst ekmek giriş, iç malzemeler gelişme, alt ekmek sonuç", "Üst ekmek sonuç, iç malzemeler giriş, alt ekmek gelişme", "Hepsi gelişme bölümüdür", "Üst ekmek başlık, alt ekmek kaynakça"], "Yapı.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K3 model eşleme"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Metnin en uzun paragrafı giriş paragrafıdır.", "Giriş ve sonuç paragrafları eşit uzunluktadır.", "Gelişme paragrafları toplam 18 cümledir.", "Metin toplam 24 cümleden oluşur."], "7 en uzun.",
  {"B": "3=3.", "C": "18.", "D": "24."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["konu"], "V05", "", "<b>Kartlardaki konulardan biriyle bilgilendirici metin yazacak öğrenci için hangi başlık en uygundur?</b>",
  ["Güneş Panelleri Nasıl Elektrik Üretir?", "Benim Hayallerim", "Bir Yaz Tatili Anım", "En Sevdiğim Renk"], "Bilgi.",
  {"B": "Öznel.", "C": "Anı.", "D": "Öznel."}, "K5 konu-başlık"))
S.append(q("Z", ["yollar"], "V06", "\"Arılar, bitkilerin tozlaşmasını sağlayan böceklerdir. Dünyadaki tarım ürünlerinin yaklaşık üçte biri arıların tozlaşmasına bağlıdır.\"", "<b>Bu cümlelerde görseldeki kartlardan hangi iki yol kullanılmıştır?</b>",
  ["Sözlük (tanımlama) ve sütun grafik (sayısal veri)", "Terazi (karşılaştırma) ve tırnak (tanık gösterme)", "Üç nokta (örneklendirme) ve terazi", "Tırnak ve sözlük"], "Tanım+veri.",
  {"B": "Değil.", "C": "Değil.", "D": "Tanık yok."}, "K6 yol belirleme"))
S.append(q("K", ["pasta"], "V07", "\"Okulumuzda bir yılda kullanılan kâğıdın ...\"", "<b>Grafiğe dayanarak bu cümleyi bilgilendirici bir metne uygun biçimde tamamlayan seçenek hangisidir?</b>",
  ["%45'i geri dönüşüme gönderilirken %40'ı çöpe atılmaktadır.", "çoğu çok güzel resimlerle süslenmektedir.", "tamamı yeniden kullanılmaktadır.", "yarısından fazlası çöpe atılmaktadır."], "Veri.",
  {"B": "İlgisiz.", "C": "%15.", "D": "%40."}, "K7 veriyle cümle", tur="grafikli"))
S.append(q("O", ["çizgi"], "V08", "", "<b>Grafiğe dayanarak yazılabilecek en doğru bilgilendirici cümle hangisidir?</b>",
  ["İlçedeki güneş paneli sayısı 2019'dan 2024'e dokuz kat artmıştır.", "Güneş paneli sayısı her yıl azalmıştır.", "2022'de 450 panel vardır.", "Panel sayısı 2021'de en yüksek düzeydedir."], "50→450.",
  {"B": "Ters.", "C": "210.", "D": "2024."}, "K8 çizgi cümle", tur="grafikli"))
S.append(q("Z", ["zihin haritası"], "V09", "\"Elif 'Su kaynakları' konulu metni için zihin haritasının dallarına şunları yazdı: akarsular, göller, yer altı suları, buzullar, şiir yazmak.\"\n\nI. Zihin haritası metnin planlanmasına yardım eder.\nII. 'Şiir yazmak' dalı konuyla ilgisizdir.\nIII. Merkezdeki daireye 'Su kaynakları' yazılmalıdır.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "Hepsi.",
  {"B": "Eksik.", "C": "III de.", "D": "I de."}, "K9 öncüllü zihin haritası"))
S.append(q("K", ["düzeltme"], "V10", "", "<b>Görseldeki birinci sayfadan ikinci sayfaya geçiş, yazma sürecinin hangi aşamasını gösterir?</b>",
  ["Taslağın gözden geçirilip düzeltilerek son hâlinin yazılması", "Konunun seçilmesi", "Kaynak taranması", "Metnin sesli okunması"], "Düzeltme.",
  {"B": "Önce.", "C": "Önce.", "D": "Değil."}, "K10 düzeltme aşaması"))
S.append(q("O", ["pano"], "V11", "", "<b>Panodaki bilgilendirici yazıda resim alanının bulunması okura nasıl katkı sağlar?</b>",
  ["Anlatılan konuyu görselle somutlaştırarak anlaşılmasını kolaylaştırır.", "Yazıyı okumayı gereksiz kılar.", "Yazının bilgilerini çürütür.", "Yazıyı yalnızca süsler, anlamla ilgisi yoktur."], "Görsel destek.",
  {"B": "Ters.", "C": "Ters.", "D": "Değil."}, "K11 görsel katkı"))
S.append(q("Z", ["akış"], "V12", "", "<b>Akıştaki dört kutunun temsil ettiği yazma aşamaları sırasıyla hangisidir?</b>",
  ["Planlama – taslak yazma – düzeltme – paylaşma", "Paylaşma – planlama – düzeltme – taslak yazma", "Taslak yazma – paylaşma – planlama – düzeltme", "Düzeltme – taslak yazma – paylaşma – planlama"], "Sıra.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K12 süreç sırası"))
S.append(q("K", ["gruplu"], "V14", "", "<b>Grafiğe göre Zeynep'in metninde en çok gelişme gösterdiği ölçüt hangisidir?</b>",
  ["Kanıt kullanımı", "Dil ve anlatım", "Gelişme", "Giriş"], "1→4 (+3).",
  {"B": "+1.", "C": "+2.", "D": "+2."}, "K13 gruplu gelişim", tur="grafikli"))
S.append(t("O", ["öznel"], "\"Kutup ayıları Arktik bölgede yaşar. Bence kutup ayıları dünyanın en tatlı hayvanlarıdır. Vücutlarını kalın bir yağ tabakası korur.\"\n\n<b>Bu bilgilendirici metinden hangi cümle çıkarılmalıdır?</b>",
  ["\"Bence kutup ayıları dünyanın en tatlı hayvanlarıdır.\"", "\"Kutup ayıları Arktik bölgede yaşar.\"", "\"Vücutlarını kalın bir yağ tabakası korur.\"", "Hiçbiri"], "Öznel.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Var."}, "K14 öznel cümle ayıklama"))
S.append(t("Z", ["giriş"], "<b>\"Depremler\" konulu bilgilendirici bir metne en uygun giriş cümlesi hangisidir?</b>",
  ["Deprem, yer kabuğundaki kırılmalar sonucu oluşan ve yeryüzünü sarsan doğal bir olaydır.", "Deprem çok korkunç bir şeydir, hiç sevmem.", "Dün gece rüyamda deprem gördüm.", "Depremler hakkında yazacak çok şeyim yok."], "Tanım.",
  {"B": "Öznel.", "C": "Anı.", "D": "Zayıf."}, "K15 giriş cümlesi"))
S.append(t("K", ["olumsuz"], "<b>Bilgilendirici metin yazarken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Doğruluğu kontrol edilmemiş bilgileri kaynak göstermeden kullanmak", "Bilgileri güvenilir kaynaklardan almak", "Açık ve anlaşılır bir dil kullanmak", "Bilgileri örnek ve verilerle desteklemek"], "Kaynaksız.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["sonuç"], "\"Arılar tozlaşmayı sağlar, bal üretir ve ekosistemin dengesini korur.\"\n\n<b>Bu gelişme bilgilerinden sonra yazılacak en uygun sonuç cümlesi hangisidir?</b>",
  ["Görüldüğü gibi arılar, hem doğa hem de insan yaşamı için vazgeçilmez canlılardır.", "Arılar sarı-siyah çizgilidir.", "Ben bal yemeyi çok severim.", "Arılar hakkında başka bir şey söyleyemem."], "Toparlama.",
  {"B": "Yeni ayrıntı.", "C": "Öznel.", "D": "Zayıf."}, "K17 sonuç cümlesi"))
S.append(t("Z", ["sıralama"], "\"(1) Su kaynaklarımızın azalmasının nedenleri (2) Suyun canlılar için önemi (3) Suyu korumak için yapabileceklerimiz\"\n\n<b>Bilgilendirici bir metinde bu bölümlerin en mantıklı sırası hangisidir?</b>",
  ["2 – 1 – 3", "3 – 2 – 1", "1 – 3 – 2", "3 – 1 – 2"], "Önem-sorun-çözüm.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K18 bölüm sırası"))
S.append(t("K", ["dil"], "<b>Bilgilendirici metinlerde kullanılan dil için hangisi doğrudur?</b>",
  ["Açık, nesnel ve terimlerin doğru kullanıldığı bir dildir.", "Mecazlarla dolu, süslü bir dildir.", "Yazarın duygularını ön plana çıkaran öznel bir dildir.", "Konuşma dilindeki argo sözcükler ağırlıklıdır."], "Nesnel.",
  {"B": "Şiir.", "C": "Deneme.", "D": "Uygunsuz."}, "K19 dil özelliği"))
S.append(t("O", ["uzun şıklı"], "<b>Bilgilendirici metin yazacak öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Konuyu ve hedef okuru belirler; güvenilir kaynaklardan bilgi toplayıp not alır; giriş, gelişme ve sonuç bölümlerini planlar; bilgileri tanım, örnek ve verilerle açıklayarak nesnel bir dille taslağını yazar; gözden geçirip düzelttikten sonra kaynaklarını belirterek paylaşır.", "Konuyu araştırmadan aklına geleni yazar.", "Tek bir internet sayfasını kopyalar.", "Duygularını anlatan bir şiir yazar."], "Süreç.",
  {"B": "Kaynaksız.", "C": "İntihal.", "D": "Tür hatası."}, "K20 yazma süreci"))
O = []
O.append(om("K", "V13", [("a", "Okul gazetesi sayfası için 'Arılar' konulu metne uygun bir başlık yazınız.", "Uygun", 4), ("b", "Bu metnin giriş paragrafını yazınız (en az iki cümle).", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V15", [("a", "Can'ın çiftçiye sorabileceği iki soru yazınız.", "Uygun", 6), ("b", "Çiftçiden alınan bilgilerin metinde hangi düşünceyi geliştirme yoluyla kullanılabileceğini yazınız.", "Tanık gösterme", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V09", [("a", "\"Geri dönüşüm\" konulu metin için zihin haritasına beş dal yazınız.", "Uygun", 8), ("b", "Bu dalları kullanarak gelişme bölümünün planını sıralayınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V07", [("a", "Grafikteki üç oranı yazınız.", "%45, %40, %15", 5), ("b", "Bu verileri kullanan iki cümlelik bir bilgilendirici paragraf yazınız.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Güneş enerjisi\" konusunda giriş, gelişme ve sonuç bölümlerinden oluşan bilgilendirici bir metin yazınız. Metninizde en az bir tanım, bir örnek ve bir sayısal veri kullanınız; nesnel bir dil kullanmaya dikkat ediniz ve metninize uygun bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Yapı (12); tanım, örnek, veri (18); nesnel dil (10); başlık ve yazım (13).", "Metin yok.",
  puan=53, beklenen="Üç bölümlü, tanım-örnek-veri içeren nesnel bilgilendirici metin.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_2", "Bilgilendirici metin", S, O, kok)
