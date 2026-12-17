"""6 · T.Y.6.3 · Yazısında içerik ve yapıya yönelik seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.3"; MET = "Yazısında içerik ve yapıya yönelik seçimlerini yönetebilme"
H = "1. Tema Dilimizin Zenginliği · 1-18. hafta · içerik ve yapı seçimleri"
ETIKETLI = {"V04": None, "V05": None}
TARIF = {
 "V01": "Hamburger paragraf modeli: üst ekmek, marul, domates, köfte, alt ekmek; her katmanın yanında boş etiket bandı.",
 "V02": "Üstte üç kare: yolda cephane taşıyan kağnı, kar fırtınası, bayrak ve cephane sandığı; altta üç boş başlık kartı; Zeynep ve ampul.",
 "V03": "İki kâğıt: solda girintisiz tek blok metin; sağda mavi oklu girintilerle başlayan, aralarında boşluk olan üç paragraf.",
 "V04": "Üç numaralı panel: büyük kedi resimli, iki kalın satırlı masal sayfası; sağ üstte tarih, altta imza çizgisi olan dilekçe; telefonda emojili mesaj balonları.",
 "V05": "Üç numaralı kare, okul önü: Can tek başına; Can'a bir çocuk top uzatıyor; Can dört arkadaşla birlikte.",
 "V06": "Ağaç: gövdede boş ana fikir kutusu, tepede dallarda üç beyaz kutu ve kırmızı soru işaretli pembe bir kutu.",
 "G01": "Sütun grafik: 6-C sınıfının yazılarında en sık görülen yapı sorunları: paragraf girintisi yok 11, başlık konuya uymuyor 7, konu dışı cümle 9, sonuç yok 5.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/6/T.Y.6.3/"
bar(GK + "T6_Y3_G01.png", ["Girinti yok", "Başlık uymuyor", "Konu dışı cümle", "Sonuç yok"], [11, 7, 9, 5], "Yazılarda en sık görülen yapı sorunları", 12, "Yazı sayısı")
R = "Görseli inceleyiniz.\n\n"
HB = "Görselde paragraf yapısını anlatan bir hamburger modeli vardır: yukarıdan aşağıya üst ekmek, marul, domates, köfte ve alt ekmek katmanları; her katmanın yanında boş bir etiket bandı bulunmaktadır.\n\n"
BS = "Görselde Zeynep'in yazdığı hikâyenin üç resimli karesi vardır: yolda cephane taşıyan bir kağnı, kar fırtınası ve cephe başında dalgalanan bayrakla cephane sandığı. Altta başlık yazılacak üç boş kart vardır; Zeynep'in yanında bir ampul yanmaktadır.\n\n"
PD = "Görselde iki kâğıt vardır: soldaki kâğıtta metin, paragraf başı girintisi olmadan tek bir blok hâlinde yazılmıştır. Sağdaki kâğıtta metin üç paragraftan oluşur; her paragraf başı mavi okla gösterilen girintiyle başlar ve paragraflar arasında boşluk vardır.\n\n"
HK = "Görselde üç numaralı panel vardır: 1. panelde kocaman bir kedi resmi ve altında iki kalın, kısa satır bulunan bir masal sayfası; 2. panelde sağ üstte tarih, ortada hitap ve metin, altta imza çizgisi olan resmî bir yazı (dilekçe); 3. panelde telefon ekranında emojili mesaj balonları vardır.\n\n"
OA = "Görselde okul önünde geçen üç numaralı kare vardır: 1. karede okula yeni gelen Can tek başına durmaktadır; 2. karede Ali, Can'a top uzatmaktadır; 3. karede Can dört arkadaşıyla birlikte durmaktadır.\n\n"
AG = "Görselde bir paragrafın yapısını gösteren ağaç vardır: gövdedeki büyük kutu ana fikri, tepedeki dallarda yer alan üç beyaz kutu destekleyici cümleleri göstermektedir. Dallardaki dördüncü kutu ise pembe renkte ve yanında kırmızı bir soru işareti vardır.\n\n"
GT = "Grafikte 6-C sınıfında öğretmenin incelediği yazılarda en sık görülen yapı sorunları ve görüldükleri yazı sayısı verilmiştir."
S = []
S.append(Q("K", ["görselli", "paragraf yapısı"], "resim", R + HB + "<b>Modelde üst ve alt ekmeğin paragraftaki karşılıkları sırasıyla hangisidir?</b>",
  ["Giriş (konu) cümlesi - sonuç cümlesi", "Destekleyici cümle - giriş cümlesi", "Başlık - destekleyici cümle", "Sonuç cümlesi - giriş cümlesi"], "A", "Paragraf konu cümlesiyle açılır, sonuçla kapanır.", "Ekmekler başlangıç ve bitişi, iç katmanlar desteği gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: iç katmanlar destektir.", "C": "Karıştırılan kavram: başlık paragraf parçası değildir.", "D": "Sıra hatası: tersine çevrilmiştir."}, beceri="yapı eşleme", mantik="K8 yapı", **V("V01")))
S.append(Q("O", ["görselli", "paragraf yapısı", "bağlam"], "resim", R + HB + "Hamburger modeline göre \"Türkçe zengin bir dildir.\" cümlesiyle başlayan bir paragraf yazılacaktır.\n\n<b>Köfte katmanına yazılabilecek en uygun cümle hangisidir?</b>",
  ["Türkçede bir kökten ekler yoluyla yüzlerce yeni kelime türetilebilir.", "Bu nedenle dilimizi korumak hepimizin görevidir.", "Benim en sevdiğim ders matematiktir.", "Dilimizin zenginliği konusunu bu yazıda ele alacağım."], "A", "İç katmanlar ana fikri destekleyen örnek ve açıklamalardır.", "A destekleyici bir örnektir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sonuç cümlesidir.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Karıştırılan kavram: giriş cümlesidir."}, beceri="destek cümlesi", mantik="K9 destek", baglam=True, **V("V01")))
S.append(Q("Z", ["görselli", "başlık"], "resim", R + BS + "<b>Zeynep'in hikâyesine en uygun başlık hangisidir?</b>",
  ["Karda Cepheye Giden Kağnı", "Kış Mevsiminin Güzellikleri", "Bayrağımızın Renkleri", "Hayvanların Dostluğu"], "A", "Başlık metnin tamamını kapsamalıdır.", "Kağnı, kar ve cephe karelerinin hepsini içerir.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: yalnız 2. kare.", "C": "Dar kapsam: yalnız 3. kare.", "D": "Doğru ama ilgisiz: ana konu değildir."}, beceri="başlık seçimi", mantik="K2 başlık", **V("V02")))
S.append(Q("K", ["görselli", "başlık", "öncüllü"], "resim", R + BS + "I. Başlık hikâyenin bütün olaylarını kapsamalıdır.\nII. Başlık okurda merak uyandırmalıdır.\nIII. Başlık, hikâyenin son karesindeki olayın ayrıntılı özeti olmalıdır.\n\n<b>Numaralanmış yargılardan hangileri Zeynep'in başlık seçerken dikkate alması gereken ölçütlerdir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Başlık kısa, kapsayıcı ve ilgi çekici olur.", "III başlığı özete dönüştürür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başlık özet değildir.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="ölçüt değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "paragraf düzeni"], "resim", R + PD + "<b>Sağdaki kâğıdın soldakine göre üstünlüğü hangisidir?</b>",
  ["Düşüncelerin paragraflara ayrılması metnin okunmasını ve izlenmesini kolaylaştırır.", "Daha az kelime kullanılmıştır.", "Yazı daha büyük harflerle yazılmıştır.", "Metin daha kısa sürede yazılmıştır."], "A", "Paragraf düzeni metnin yapısını görünür kılar.", "Girinti ve boşlukla üç paragraf.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: dayanaksızdır.", "C": "Görsel yanlış okunmuş: harf boyu aynıdır.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="yapı karşılaştırma", mantik="K11 düzen", **V("V03")))
S.append(Q("Z", ["görselli", "paragraf düzeni", "olumsuz"], "resim", R + PD + "<b>Soldaki kâğıt için aşağıdakilerden hangisi söylenemez?</b>",
  ["Paragraf başlarında girinti kullanılmıştır.", "Metin tek blok hâlindedir.", "Paragraflar arasında boşluk yoktur.", "Okurun düşünce geçişlerini izlemesi zordur."], "A", "Soldaki kâğıtta girinti yoktur.", "Tek blok, girintisiz, boşluksuz.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: doğrudur.", "C": "Görsel yanlış okunmuş: doğrudur.", "D": "Görsel yanlış okunmuş: doğrudur."}, beceri="olumsuz yargı", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "hedef kitle", "bağlam"], "resim", R + HK + "Ece, okul müdürüne kütüphane saatlerinin uzatılması isteğini yazılı olarak iletecektir.\n\n<b>Ece'nin yazısının yapısı hangi paneldeki örneğe uygun olmalıdır?</b>",
  ["2", "1", "3", "1 ve 3"], "A", "Okura ve amaca göre biçim seçilir.", "Müdüre resmî istek dilekçeyle yazılır.", "Doğru cevap A'dır.",
  {"B": "Okur dikkate alınmamış: masal küçük çocuklar içindir.", "C": "Okur dikkate alınmamış: resmî değildir.", "D": "Okur dikkate alınmamış: ikisi de uygun değildir."}, beceri="okura göre yapı", mantik="K6 okur", sabit_sira=True, baglam=True, **V("V04")))
S.append(Q("O", ["görselli", "hedef kitle", "uzun şıklı"], "resim", R + HK + "<b>1. paneldeki sayfanın içerik ve yapı seçimlerinin nedeni hangisidir?</b>",
  ["Okurları henüz okumayı yeni öğrenen küçük çocuklar olduğu için büyük resim, büyük harf ve kısa cümleler seçilmiştir.", "Okuru resmî bir kurum olduğu için tarih ve imza bölümleri eklenmiştir.", "Okuru yakın bir arkadaş olduğu için kısa mesaj ve emojiler kullanılmıştır.", "Okuru yetişkinler olduğu için uzun ve ayrıntılı paragraflar tercih edilmiştir."], "A", "İçerik ve yapı okura göre belirlenir.", "Kocaman resim ve iki kalın satır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 2. paneldir.", "C": "Karıştırılan kavram: 3. paneldir.", "D": "Görsel yanlış okunmuş: kısa satırlar vardır."}, beceri="seçim gerekçesi", mantik="K12 gerekçe", **V("V04")))
S.append(Q("Z", ["görselli", "olay akışı"], "resim", R + OA + "<b>Karelerle yazılacak hikâyenin gelişme bölümünde anlatılması gereken olay hangisidir?</b>",
  ["Ali'nin Can'a top uzatarak onu oyuna çağırması", "Can'ın okula yeni gelip tek başına durması", "Can'ın arkadaşlarıyla birlikte mutlu olması", "Can'ın eski okulundaki arkadaşlarını özlemesi"], "A", "Gelişmede olay ilerler, dönüm noktası yaşanır.", "2. kare dönüm noktasıdır.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: giriş bölümüdür.", "C": "Sıra hatası: sonuç bölümüdür.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="bölüm belirleme", mantik="K7 bölüm", **V("V05")))
S.append(Q("K", ["görselli", "olay akışı", "bağlam"], "resim", R + OA + "Defne, bu karelerle yazdığı hikâyesini \"Can o gün yeni okulunda gerçek dostlar bulduğunu anladı.\" cümlesiyle bitirmek istemektedir.\n\n<b>Bu cümle hikâyenin hangi bölümünde ve hangi kareye dayanarak yer almalıdır?</b>",
  ["Sonuç bölümünde, 3. kareye dayanarak", "Giriş bölümünde, 1. kareye dayanarak", "Gelişme bölümünde, 2. kareye dayanarak", "Gelişme bölümünde, 1. kareye dayanarak"], "A", "Sonuç, olayın çözümünü verir.", "3. karede Can arkadaşlarıyla birliktedir.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: başlangıçtır.", "C": "Sıra hatası: dönüm noktasıdır.", "D": "Sıra hatası: hem bölüm hem kare yanlış."}, beceri="sonuç cümlesi", mantik="K13 sonuç", sabit_sira=True, baglam=True, **V("V05")))
S.append(Q("O", ["görselli", "konu dışı"], "resim", R + AG + "<b>Pembe kutunun paragraf yapısındaki anlamı hangisidir?</b>",
  ["Ana fikirle ilgisi olmayan, paragraftan çıkarılması gereken cümle", "Paragrafın ana fikrini veren cümle", "Paragrafın en güçlü destekleyici cümlesi", "Paragrafın sonuç cümlesi"], "A", "Paragraftaki her cümle ana fikre bağlı olmalıdır.", "Soru işareti ilgisizliği gösterir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: ana fikir gövdededir.", "C": "Ters ilişki: destek beyaz kutulardır.", "D": "Karıştırılan kavram: dayanaksızdır."}, beceri="konu dışı cümle", mantik="K10 konu dışı", **V("V06")))
S.append(Q("Z", ["görselli", "konu dışı", "bağlam"], "resim", R + AG + "Gövdedeki kutuya \"Kitap okumak kelime hazinemizi zenginleştirir.\" yazılmıştır.\n\n<b>Pembe kutuya yerleştirilmiş olabilecek cümle hangisidir?</b>",
  ["Kütüphanemizin duvarları geçen yıl maviye boyandı.", "Okudukça yeni kelimelerle tanışırız.", "Kitaplardaki deyimleri konuşmalarımızda kullanmaya başlarız.", "Bilmediğimiz kelimeleri sözlükten bulup öğreniriz."], "A", "Konu dışı cümle ana fikre katkı sağlamaz.", "A kelime hazinesiyle ilgisizdir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: destekleyicidir.", "C": "Ters ilişki: destekleyicidir.", "D": "Ters ilişki: destekleyicidir."}, beceri="konu dışı bulma", mantik="K10b ilgisiz cümle", baglam=True, **V("V06")))
S.append(Q("O", ["grafikli", "yapı sorunu"], "grafik", GT + "\n\n<b>Grafiğe göre öğretmenin sınıfa öncelikle hatırlatması gereken kural hangisidir?</b>",
  ["Her paragrafa girintiyle başlanmalıdır.", "Yazının bir sonuç bölümü olmalıdır.", "Başlık konuya uygun seçilmelidir.", "Konu dışı cümle yazılmamalıdır."], "A", "En sık sorun önceliklidir.", "Girinti yok 11 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: en az görülen sorundur.", "C": "Görsel yanlış okunmuş: 7'dir.", "D": "Görsel yanlış okunmuş: 9'dur."}, beceri="grafik yorumu", mantik="K14 grafik", **V("G01")))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", GT + "\n\nI. Konu dışı cümle sorunu, başlık sorunundan 2 yazı fazladır.\nII. Sonucu olmayan yazı sayısı, girintisi olmayan yazı sayısının yarısından azdır.\nIII. Grafikteki sorunların hepsi içerikle değil biçimle ilgilidir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Değerler karşılaştırılır; konu dışı cümle içerik sorunudur.", "9 − 7 = 2; 5 < 5,5; III yanlış.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="grafik öncül", mantik="K15 hesap", sabit_sira=True, **V("G01")))
T1 = "(I) Anadolu'da kağnı, yüzyıllar boyunca köylülerin en önemli taşıtıydı. (II) Ağır yükleri öküzler çeker, tekerlekler gıcırdayarak ilerlerdi. (III) Günümüzde şehirlerde trafik sorunu giderek artmaktadır. (IV) Kurtuluş Savaşı'nda kağnılar cepheye cephane taşıyarak büyük bir görev üstlendi."
S.append(Q("O", ["metin", "öncüllü"], "metin", T1 + "\n\n<b>Numaralanmış cümlelerin hangisi paragrafın konusuyla ilgisizdir?</b>",
  ["III", "I", "II", "IV"], "A", "Paragrafın konusu kağnıdır.", "III trafikle ilgilidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konu cümlesidir.", "C": "Ters ilişki: destekleyicidir.", "D": "Ters ilişki: destekleyicidir."}, beceri="konu dışı cümle", mantik="K16 metin konu dışı"))
T2 = "(I) Böylece dilimiz yüzyıllar içinde zenginleşerek bugüne ulaştı. (II) Türkçe, dünyanın en eski dillerinden biridir. (III) Orhun Yazıtları bu dilin bilinen en eski yazılı belgeleri arasındadır. (IV) Zamanla farklı kültürlerle etkileşen Türkçe, söz varlığını genişletti."
S.append(Q("Z", ["metin", "sıralama"], "metin", T2 + "\n\n<b>Numaralanmış cümlelerle anlamlı bir paragraf oluşturulduğunda sıralama hangisi olur?</b>",
  ["II - III - IV - I", "I - II - III - IV", "II - IV - III - I", "III - II - I - IV"], "A", "Paragraf genel yargıyla açılır, sonuç cümlesiyle kapanır.", "Giriş II, örnek III, gelişim IV, sonuç I (Böylece).", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: 'Böylece' başta olamaz.", "C": "Sıra hatası: kronoloji bozulur.", "D": "Sıra hatası: sonuç ortadadır."}, beceri="paragraf sıralama", mantik="K17 sıralama", sabit_sira=True))
T3 = "Burak, \"Spor yapmanın yararları\" konulu yazısına giriş paragrafında sporun yararlarını tek tek sayarak başlamış, gelişme paragrafında aynı yararları yeniden yazmış, sonuç paragrafını ise yazmadan yazısını bitirmiştir."
S.append(Q("K", ["metin", "bağlam", "uzun şıklı"], "metin", T3 + "\n\n<b>Burak'ın yazısındaki yapı sorunlarını gidermek için en uygun öneri hangisidir?</b>",
  ["Girişte konuyu kısaca tanıtmalı, yararları gelişmede örneklerle açıklamalı ve sonuçta düşüncelerini özetleyen bir paragraf eklemelidir.", "Yazısının başlığını değiştirmeli, paragrafların sırasını korumalı ve hiçbir bölümü değiştirmemelidir.", "Gelişme paragrafını silip yalnızca giriş paragrafını bırakmalı, yazıyı tek paragraf hâline getirmelidir.", "Yararları daha fazla tekrarlayarak okurun bunları akılda tutmasını sağlamalıdır."], "A", "Her bölümün kendine özgü görevi vardır.", "Tekrar ve eksik sonuç giderilir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sorun çözülmez.", "C": "Ters ilişki: yapı daha da bozulur.", "D": "Ters ilişki: tekrar sorundur."}, beceri="yapı önerisi", mantik="K18 öneri", baglam=True))
T4 = "Bir yazının içeriği, yazarın ne söylediğidir; yapısı ise bunu nasıl düzenlediğidir. Güçlü fikirler, düzensiz bir yapı içinde okura ulaşamaz. Bu yüzden yazar, ne söyleyeceğine karar verdiği kadar bunu hangi sırayla ve hangi bölümlerde söyleyeceğine de karar vermelidir."
S.append(Q("O", ["metin", "ana fikir"], "metin", T4 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["İyi bir yazı için içerik kadar yapı seçimleri de önemlidir.", "Yazının içeriği yapısından daha önemlidir.", "Okurlar yalnızca yazının yapısına dikkat eder.", "Güçlü fikirler her yapıda okura ulaşır."], "A", "Metin içerik ve yapının birlikte önemini vurgular.", "'Kadar ... da' ifadesi.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: eşit önem vurgulanır.", "C": "Aşırı genelleme: dayanaksızdır.", "D": "Ters ilişki: metne aykırıdır."}, beceri="ana fikir", mantik="K5 ana fikir", sabit_sira=True))
T5 = "Sena, okul gazetesi için \"Mahallemizdeki eski çeşme\" konulu bir yazı yazacaktır. Yazısında çeşmenin tarihini, kim tarafından yaptırıldığını, bugünkü durumunu ve korunması için önerilerini anlatmak istemektedir."
S.append(Q("Z", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Sena'nın yazısının gelişme bölümünde yer vermesi en uygun içerik hangisidir?</b>",
  ["Çeşmenin tarihi, yaptıranı ve bugünkü durumu", "Yalnızca okura bir soru sorarak dikkat çekmesi", "Yalnızca yazının neden yazıldığını açıklaması", "Okuldaki diğer etkinliklere dair haberler"], "A", "Gelişme, konunun ayrıntılarının işlendiği bölümdür.", "Tarih, yaptıran, durum ayrıntıdır; öneriler sonuca uygundur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriş tekniğidir.", "C": "Karıştırılan kavram: giriş içeriğidir.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="bölüme göre içerik", mantik="K4 içerik", baglam=True))
T6 = "Yazar, okurun dikkatini çekmek için yazısına bazen bir soruyla, bazen ilginç bir bilgiyle, bazen de kısa bir anıyla başlar. Hangi girişi seçeceği konusuna ve okuruna bağlıdır."
S.append(Q("K", ["metin", "çıkarım"], "metin", T6 + "\n\n<b>Aşağıdaki giriş cümlelerinden hangisi ilginç bir bilgiyle başlama yoluna örnektir?</b>",
  ["Türkçede yalnızca \"göz\" kelimesiyle kurulmuş yüzlerce deyim bulunur.", "Hiç düşündünüz mü, konuşamasaydık ne olurdu?", "Geçen yaz dedemle köyde bir akşam otururken ilk kez bir mani duydum.", "Bu yazımda dilimizi anlatacağım."], "A", "Giriş türleri farklı yollarla dikkat çeker.", "A şaşırtıcı bir bilgi verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: soruyla giriştir.", "C": "Karıştırılan kavram: anıyla giriştir.", "D": "Ters ilişki: dikkat çekmez."}, beceri="giriş türü", mantik="K19 giriş"))
O = []
O.append(M("K", "resim", R + HB.strip(),
  [("a", "Hamburger modelindeki katmanların paragraftaki karşılıklarını yazınız.", "Üst ekmek: giriş (konu) cümlesi · marul, domates, köfte: destekleyici cümleler · alt ekmek: sonuç cümlesi", 6),
   ("b", "\"Okumak insanı geliştirir.\" konu cümlesi için bir destekleyici, bir sonuç cümlesi yazınız.", "Örnek destek: Okudukça yeni bilgiler öğreniriz. · Sonuç: Bu yüzden okumayı alışkanlık hâline getirmeliyiz.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her cümle 3.", "Model okunamamış.", **W("V01")))
O.append(M("O", "resim", R + OA.strip(),
  [("a", "Karelerin hikâyenin hangi bölümlerine karşılık geldiğini yazınız.", "1 giriş, 2 gelişme, 3 sonuç", 6),
   ("b", "Hikâye için kapsayıcı bir başlık ve gelişme bölümüne uygun bir cümle yazınız.", "Örnek: Yeni Okulun İlk Dostları · Ali'nin uzattığı top Can'ın yüzünü güldürdü.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b başlık 3, cümle 3.", "Bölümler belirlenememiş.", **W("V05")))
O.append(M("O", "grafik", GT,
  [("a", "En sık ve en az görülen yapı sorunlarını sayılarıyla yazınız.", "En sık: girinti yok (11) · En az: sonuç yok (5)", 6),
   ("b", "Konu dışı cümle sorununu önlemek için bir öneri yazınız.", "Örnek: Her cümleyi yazdıktan sonra ana fikri destekleyip desteklemediğini kontrol etmek", 6)],
  "a ve b doğru: 12 puan.", "a her bilgi 3; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + HK.strip(),
  [("a", "2. ve 3. paneldeki yazıların okurunu ve yapısal farklarını yazınız.", "2: resmî kurum, tarih-hitap-imza · 3: arkadaş, kısa mesaj, emoji", 5),
   ("b", "Anaokulu öğrencileri için \"diş fırçalama\" konulu yazacağınız sayfanın içerik ve yapısını nasıl seçeceğinizi yazınız.", "Örnek: Büyük resimler, büyük harfler, kısa ve basit cümleler, eğlenceli anlatım", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Okur-yapı ilişkisi kurulmamış.", **W("V04")))
O.append(M("Z", "metin", "\"Türkçemizi doğru kullanalım\" konulu, okul panosu için bir yazı yazınız. Yazınıza konuya uygun ve ilgi çekici bir başlık koyunuz. Yazınız giriş, gelişme ve sonuç bölümlerinden oluşsun; her paragrafa girintiyle başlayınız. Gelişme bölümünde ana fikri destekleyen en az iki örnek veriniz ve konu dışı cümle kullanmayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Uygun başlık 5; giriş 7; gelişme ve iki örnek 14; sonuç 7; konu bütünlüğü (konu dışı cümle yok) 8; paragraf düzeni ve girinti 4; en az 8 cümle 3; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Başlıklı, girintili, giriş-gelişme-sonuç bölümlü, iki örnekli ve konu bütünlüğü olan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y3", "İçerik ve Yapı Seçimleri", S, O, kok)
