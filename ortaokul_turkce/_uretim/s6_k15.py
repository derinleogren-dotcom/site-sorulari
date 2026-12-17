"""6 · T.K.6.15 · Sözlü olarak özetleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.15"; MET = "Sözlü olarak özetleyebilme"
H = "2. Tema Millî Kültürümüz · 7-12. hafta · sözlü özetleme"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Mutfakta akşam yemeği masası: Ali konuşuyor, balonunda üç kare (kağnı, karda yürüyen nine, Türk bayrağı); anne ve baba dinliyor.",
 "V02": "Üç satır: üstte Can ve çok uzun kırmızı çubuk, yanında daire içinde nokta; ortada Elif ve tek küçük nokta, yanında soru işareti; altta Zeynep ve orta uzunlukta yeşil çubuk, yanında onay işareti.",
 "V03": "Oklarla bağlı üç kart: at, kar tanesi ve dalga çizgisi, Türk bayrağı; altta mikrofon ve kum saati.",
 "V04": "İki numaralı panel: 1'de Emre parmağıyla gösteriyor, balonunda üç büyük kırmızı daire; 2'de Can'ın balonunda çok sayıda küçük renkli daire.",
 "V05": "Çizgi grafik, 4 hafta: ana olay sayısı 2, 3, 4, 5; özet süresi 4, 3, 2,5, 2 dakika.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
AK = "Görselde Ali, akşam yemeğinde okulda izlediği \"Cepheye Koşan Kadınlar\" belgeselini ailesine sözlü olarak özetlemektedir. Konuşma balonunda üç kare vardır: cepheye cephane taşıyan kağnı, karlı yolda yürüyen yaşlı bir kadın ve Türk bayrağı. Annesi ve babası onu dinlemektedir.\n\n"
UZ = "Görselde üç öğrencinin aynı hikâyeyi sözlü özetleme süreleri çubuklarla gösterilmiştir. Üst sıradaki Can'ın çubuğu çok uzundur; yanındaki simge dinleyicinin sıkıldığını gösterir. Orta sıradaki Elif'in çubuğu tek bir noktadır; yanında soru işareti vardır. Alt sıradaki Zeynep'in çubuğu orta uzunluktadır; yanında onay işareti vardır.\n\n"
KR = "Görselde Defne'nin sözlü özet için hazırladığı kart vardır. Oklarla bağlı üç anahtar kart soldan sağa şunlardır: at (kim?), kar tanesi ve dalga çizgisi (ne oldu? karlı yollarda yolculuk), Türk bayrağı (sonuç). Altta bir mikrofon ve 1 dakikayı gösteren bir kum saati vardır.\n\n"
AN = "Görselde iki öğrenci, müzede rehberden dinlediklerini arkadaşlarına sözlü olarak aktarmaktadır. 1. panelde Emre parmağıyla saymaktadır; konuşma balonunda üç büyük kırmızı daire (üç ana olay) vardır. 2. panelde Can'ın balonunda birbirine karışmış çok sayıda küçük, renkli daire vardır.\n\n"
G1 = "Grafikte bir sınıfın dört haftalık sözlü özet çalışmalarındaki ortalama değerler verilmiştir: özette yer alan ana olay sayısı (dinlenen metinde 5 ana olay vardır) ve özetin süresi (dakika)."
S = []
S.append(Q("K", ["görselli", "aile", "ana olaylar"], "resim", R + AK + "<b>Ali'nin balonundaki üç kare, sözlü özetin hangi özelliğini gösterir?</b>",
  ["Belgeselin yalnızca ana olaylarının sırayla aktarıldığını", "Belgeselin bütün ayrıntılarının anlatıldığını", "Ali'nin belgeseli beğenmediğini", "Belgeselin hiç anlatılmadığını"], "A", "Sözlü özet ana olayları sırayla aktarır.", "Üç kare, belgeselin temel aşamalarıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yalnız üç kare vardır.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Ters ilişki: anlatılmaktadır."}, beceri="özetin özelliği", mantik="K1 ana olay", **V("V01")))
S.append(Q("O", ["görselli", "aile", "özet cümlesi"], "resim", R + AK + "<b>Ali'nin balonundaki karelere dayanarak yapabileceği en uygun sözlü özet hangisidir?</b>",
  ["\"Belgeselde, Kurtuluş Savaşı'nda Anadolu kadınlarının karlı yollarda kağnılarla cepheye cephane taşıdığı ve bu fedakârlığın zafere katkı sağladığı anlatılıyordu.\"", "\"Belgeselde bir kağnı vardı.\"", "\"Belgeselde çok kar yağıyordu, ben de karı severim.\"", "\"Belgesel 45 dakika sürdü ve öğretmenimiz bize mısır ikram etti.\""], "A", "Sözlü özet ana olayları ve sonucu kapsar.", "Kağnı, karlı yol ve bayrak birleştirilmiştir.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: tek ayrıntıdır.", "C": "Doğru ama ilgisiz: kişisel yorum eklenmiştir.", "D": "Doğru ama ilgisiz: konu dışı ayrıntıdır."}, beceri="uygun özet", mantik="K14b özet seçme", **V("V01")))
S.append(Q("Z", ["görselli", "uzunluk", "karşılaştırma"], "resim", R + UZ + "<b>Görsele göre hangi öğrencinin özeti uygun uzunluktadır ve neden?</b>",
  ["Zeynep'in; çünkü ne gereksiz ayrıntıyla uzamış ne de önemli bilgileri atlayacak kadar kısalmıştır.", "Can'ın; çünkü her şeyi anlatmıştır.", "Elif'in; çünkü en kısa özet en iyisidir.", "Hiçbirinin; çünkü özetin uzunluğu önemli değildir."], "A", "Özet ne çok uzun ne çok kısa olmalıdır.", "Zeynep'in çubuğu orta uzunlukta, yanında onay vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dinleyici sıkılmıştır.", "C": "Ters ilişki: dinleyici anlamamıştır.", "D": "Ters ilişki: uzunluk önemlidir."}, beceri="uygun uzunluk", mantik="K5 karşılaştırma", **V("V02")))
S.append(Q("K", ["görselli", "uzunluk", "sorun"], "resim", R + UZ + "<b>Orta sıradaki Elif'in özetini dinleyen kişinin soru işaretiyle gösterilmesinin nedeni en çok nedir?</b>",
  ["Özet çok kısa olduğu için hikâyenin ne anlattığını anlayamaması", "Özetin çok uzun sürmesi", "Elif'in yüksek sesle konuşması", "Hikâyenin çok bilinen bir hikâye olması"], "A", "Çok kısa özet ana olayları eksik bırakır.", "Elif'in çubuğu tek noktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Can'ın sorunudur.", "C": "Doğru ama ilgisiz: ses bilgisi yoktur.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="kısa özetin sorunu", mantik="K2 neden", **V("V02")))
S.append(Q("O", ["görselli", "özet kartı", "sıralama"], "resim", R + KR + "I. \"Sonunda bu fedakârlık zaferle taçlandı.\"\nII. \"Bu belgesel, cepheye yük taşıyan atları anlatıyor.\"\nIII. \"Atlar karlı ve dalgalı yollarda günlerce yol aldı.\"\n\n<b>Defne'nin kartına göre bu cümleleri hangi sırayla söylemesi gerekir?</b>",
  ["II - III - I", "I - II - III", "III - II - I", "II - I - III"], "A", "Sözlü özet akış sırasını korur.", "Kim, ne oldu, sonuç.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sonuç sondadır.", "C": "Ters ilişki: kim önce tanıtılır.", "D": "Karıştırılan kavram: olay sonuçtan önce gelir."}, beceri="özet sırası", mantik="K9 sıralama", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "özet kartı", "işlev"], "resim", R + KR + "<b>Kartın altındaki kum saatinin Defne'nin sözlü özetine katkısı nedir?</b>",
  ["Özetini kısa sürede, gereksiz ayrıntıya girmeden tamamlamasını hatırlatmak", "Özetini uzatması gerektiğini göstermek", "Dinleyicilerin sorularını göstermek", "Konuşmanın konusunu belirlemek"], "A", "Özet sınırlı sürede yapılır.", "Kum saati 1 dakikalık süreyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kısa tutmalıdır.", "C": "Doğru ama ilgisiz: soru simgesi yoktur.", "D": "Karıştırılan kavram: konuyu kartlar gösterir."}, beceri="süre aracı", mantik="K6 işlev", **V("V03")))
S.append(Q("K", ["görselli", "ana nokta", "karşılaştırma"], "resim", R + AN + "<b>İki panel karşılaştırıldığında Emre'nin sözlü özetinin daha başarılı olmasının nedeni nedir?</b>",
  ["Rehberin anlattıklarından yalnızca ana olayları seçip aktarması", "Rehberin bütün sözlerini tek tek aktarması", "Arkadaşlarına daha çok renk göstermesi", "Özetini Can'dan daha uzun tutması"], "A", "Sözlü özette ana noktalar seçilir.", "Üç büyük daire üç ana olayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Can'ın yaptığıdır.", "C": "Doğru ama ilgisiz: renk ölçüt değildir.", "D": "Ters ilişki: daha kısadır."}, beceri="ana noktaları seçme", mantik="K3 ana nokta", **V("V04")))
S.append(Q("O", ["görselli", "ana nokta", "öneri"], "resim", R + AN + "<b>Can'ın özetini düzeltmesi için en uygun öneri hangisidir?</b>",
  ["Önemsiz ayrıntıları çıkarıp yalnızca ana olayları sırayla anlatmak", "Daha çok ayrıntı eklemek", "Ayrıntıları karışık sırayla anlatmak", "Özet yapmaktan vazgeçmek"], "A", "Gereksiz ayrıntılar ayıklanır.", "Can'ın balonu karışık ayrıntılarla doludur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu artırır.", "C": "Ters ilişki: karışıklık artar.", "D": "Ters ilişki: sorun çözülmez."}, beceri="özet düzeltme", mantik="K7b öneri", **V("V04")))
S.append(Q("Z", ["grafikli", "gelişim", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre sınıf, hangi haftada dinlediği metnin bütün ana olaylarını özetine almayı başarmıştır?</b>",
  ["4. hafta", "1. hafta", "2. hafta", "3. hafta"], "A", "Ana olay sayısı 5 olan hafta bulunur.", "4. haftada ana olay 5'tir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 2'dir.", "C": "Grafik okuma hatası: 3'tür.", "D": "Grafik okuma hatası: 4'tür."}, beceri="grafik okuma", mantik="K12 grafik", sabit_sira=True, **V("V05")))
S.append(Q("K", ["grafikli", "gelişim", "öncüllü"], "grafik", G1 + "\n\nI. Haftalar ilerledikçe özetlerdeki ana olay sayısı artmıştır.\nII. Haftalar ilerledikçe özetlerin süresi kısalmıştır.\nIII. 2. haftada ana olay sayısı ile özet süresi aynı değerdedir.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Yargılar grafikle sınanır.", "2-3-4-5 artış (I); 4-3-2,5-2 azalış (II); 2. hafta 3 ve 3 (III).", "Üç yargı da doğrudur.",
  {"B": "Eksik adım: II ve III de doğrudur.", "C": "Eksik adım: III de doğrudur.", "D": "Eksik adım: I de doğrudur."}, beceri="grafik yorumu", mantik="K1b öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "gelişim", "sonuç"], "grafik", G1 + "\n\n<b>Grafikten çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Öğrenciler zamanla hem daha kısa hem daha eksiksiz özet yapmayı öğrenmiştir.", "Özet uzadıkça ana olay sayısı artmıştır.", "Öğrencilerin özetleri her hafta daha uzun sürmüştür.", "Öğrenciler hiçbir haftada gelişme göstermemiştir."], "A", "Sonuç iki çizgi birlikte yorumlanarak çıkarılır.", "Süre azalırken ana olay sayısı artmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süre azalmıştır.", "C": "Ters ilişki: süre kısalmıştır.", "D": "Ters ilişki: gelişme vardır."}, beceri="iki değişkeni yorumlama", mantik="K13b sonuç", **V("V05")))
S.append(Q("Z", ["görselli", "uzunluk", "uygulama"], "resim", R + UZ + "Öğretmen, Can'a özetini kısaltması için bir yöntem önerecektir.\n\n<b>En uygun öneri hangisidir?</b>",
  ["\"Önce hikâyenin kim, ne oldu, nasıl bitti sorularının cevaplarını belirle; sadece bunları anlat.\"", "\"Hikâyeyi baştan sona ezberle ve aynen anlat.\"", "\"Konuşurken hızlan, böylece süre kısalır.\"", "\"Hikâyenin sadece ilk cümlesini söyle.\""], "A", "Ana soruların cevapları özetin iskeletidir.", "Can'ın sorunu gereksiz uzunluktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özet değildir.", "C": "Ters ilişki: anlaşılırlık bozulur.", "D": "Aşırı daraltma: Elif'in sorununa düşer."}, beceri="kısaltma yöntemi", mantik="K7 uygulama", **V("V02")))
S.append(Q("K", ["görselli", "aile", "dinleyici"], "resim", R + AK + "<b>Ali'nin belgeseli ailesine özetlerken dikkat etmesi gereken en önemli nokta hangisidir?</b>",
  ["Belgeseli izlememiş olan ailesinin anlayabileceği açıklıkta ve sırada anlatmak", "Belgeseldeki bütün konuşmaları kelimesi kelimesine aktarmak", "Yalnızca kendi duygularını anlatmak", "Belgeselin sonunu söylememek"], "A", "Sözlü özet, dinleyicinin anlamasına göre düzenlenir.", "Ailesi belgeseli izlememiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özet değildir.", "C": "Karıştırılan kavram: yorumdur.", "D": "Ters ilişki: sonuç özetin parçasıdır."}, beceri="dinleyiciye uygun özet", mantik="K11 dinleyici", **V("V01")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıfta Dede Korkut'tan \"Basat'ın Tepegöz'ü Öldürmesi\" hikâyesi dinlenmiştir. Öğretmen, Kerem'den hikâyeyi bir dakikada sözlü olarak özetlemesini istemiştir. Kerem önce kahramanları ve olayın geçtiği yeri tanıtmış, sonra Tepegöz'ün halka zulmünü ve Basat'ın onunla savaşmaya karar vermesini anlatmış, ardından Basat'ın zekâsıyla Tepegöz'ü yenmesini aktarmış ve \"Hikâye bize, zekâ ve cesaretin kaba güçten üstün olduğunu anlatıyor.\" diyerek bitirmiştir.\n\n<b>Kerem'in sözlü özetiyle ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Kahramanları ve yeri tanıtıp ana olayları sırasıyla kendi cümleleriyle aktarmış, verilen sürede ana düşünceyle özetini tamamlamıştır.", "Hikâyedeki bütün konuşmaları sırayla ezberden okumuş ve verilen süreyi çok aşmıştır.", "Yalnızca hikâyenin sonunu anlatmış, kahramanları ve olayların başlangıcını hiç söylememiştir.", "Hikâyeyi karışık bir sırayla anlatmış, kendi yorumlarını olaylardan daha çok öne çıkarmıştır."], "A", "İyi sözlü özet; kahraman, yer, sıralı ana olaylar ve ana düşünce içerir.", "Kerem bunların hepsini kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kendi cümleleriyle özetlemiştir.", "C": "Ters ilişki: başlangıç vardır.", "D": "Ters ilişki: sıralıdır."}, beceri="sözlü özeti değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Sözlü özet yaparken dinlediğimiz ya da okuduğumuz metni ---- ; metindeki cümleleri ezberleyip aynen tekrar etmeyiz.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["kendi cümlelerimizle kısaca anlatırız", "baştan sona yeniden okuruz", "uzatarak süsleriz", "hiç anlatmayız"], "A", "Sözlü özet kendi cümlelerimizle kısa anlatımdır.", "Ezberin karşıtı kendi cümleleridir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: okumadır.", "C": "Ters ilişki: özet kısadır.", "D": "Ters ilişki: özet anlatımdır."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "özet", "eksik"], "metin", "Dinlenen fıkra: Nasreddin Hoca bir gün komşusundan kazan ödünç alır. Geri verirken içine küçük bir tencere koyar ve \"Kazanınız doğurdu.\" der. Komşu sevinir. Bir süre sonra Hoca kazanı yine alır ama geri getirmez. Komşu sorunca \"Kazanınız öldü.\" der. Komşu \"Kazan ölür mü?\" diye itiraz edince Hoca \"Doğurduğuna inandın da öldüğüne neden inanmıyorsun?\" der.\n\nÖzet: \"Nasreddin Hoca komşusundan kazan alır, içine tencere koyup geri verir.\"\n\n<b>Bu sözlü özetin en önemli eksiği hangisidir?</b>",
  ["Fıkranın sonucu ve verdiği ders anlatılmamıştır.", "Komşunun adı söylenmemiştir.", "Tencerenin rengi belirtilmemiştir.", "Fıkranın geçtiği gün söylenmemiştir."], "A", "Özet sonucu ve ana düşünceyi içermelidir.", "Kazanın \"ölmesi\" ve Hoca'nın cevabı eksiktir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: fıkrada ad yoktur.", "C": "Doğru ama ilgisiz: gereksiz ayrıntıdır.", "D": "Doğru ama ilgisiz: gereksiz ayrıntıdır."}, beceri="eksiği bulma", mantik="K4 eksik"))
S.append(Q("O", ["metin", "özet", "ayırt etme"], "metin", "Bir öğrencinin dinlediği \"Yörük göçü\" belgeselinin sözlü özeti:\nI. Yörükler yazın yaylaya, kışın sıcak ovalara göç eder.\nII. Göçte develer ve atlarla eşyalar taşınır.\nIII. Ben de geçen yaz yaylaya gitmiştim, çok güzeldi.\nIV. Göç, Yörüklerin doğayla uyum içinde yaşamasını sağlar.\n\n<b>Numaralanmış cümlelerden hangisi sözlü özette yer almamalıdır?</b>",
  ["III", "I", "II", "IV"], "A", "Özette kişisel anı ve yorum yer almaz.", "III öğrencinin kendi anısıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ana bilgidir.", "C": "Ters ilişki: ana bilgidir.", "D": "Ters ilişki: sonuçtur."}, beceri="özete girmeyeni ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("Z", ["metin", "özet", "süreç"], "metin", "I. Dinlerken anahtar sözcükleri not almak\nII. Notlardaki ana olayları sıraya koymak\nIII. Özeti kendi cümleleriyle sesli olarak anlatmak\nIV. Ana düşünceyi belirlemek\n\n<b>Sözlü özet yapacak bir öğrencinin izleyeceği adımlar doğru sırayla hangisidir?</b>",
  ["I - II - IV - III", "II - I - III - IV", "IV - III - I - II", "I - III - II - IV"], "A", "Sözlü özet planlı hazırlanır.", "Not al, sırala, ana düşünceyi bul, anlat.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: not almadan sıralanamaz.", "C": "Ters ilişki: anlatma sondadır.", "D": "Karıştırılan kavram: anlatma hazırlıktan sonradır."}, beceri="özet süreci", mantik="K10 süreç", sabit_sira=True))
S.append(Q("K", ["metin", "özet", "seçme"], "metin", "Dinlenen metin: \"Ahilik, Anadolu'da esnaf ve zanaatkârları bir araya getiren bir dayanışma örgütüdür. Ahiler dürüst ticaret yapar, çıraklarını yetiştirir ve ihtiyaç sahiplerine yardım ederdi. Bugün de Ahilik değerleri, iş hayatında güvenin ve dayanışmanın örneği olarak anılır. Ahilerin toplantılarında yemek de yenirdi.\"\n\n<b>Bu metnin en uygun sözlü özeti hangisidir?</b>",
  ["\"Ahilik, Anadolu'da esnafı dürüstlük ve dayanışma ilkeleriyle bir araya getiren, değerleri bugün de örnek alınan bir örgüttür.\"", "\"Ahilerin toplantılarında yemek yenirdi.\"", "\"Ahiler çırak yetiştirirdi.\"", "\"Anadolu'da çok sayıda esnaf vardı.\""], "A", "Özet metnin ana düşüncesini kısaca verir.", "A ana bilgileri ve önemini kapsar.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: yan ayrıntıdır.", "C": "Aşırı daraltma: tek bilgidir.", "D": "Doğru ama ilgisiz: metinde yoktur."}, beceri="uygun özeti seçme", mantik="K6b seçme", baglam=True))
S.append(Q("O", ["metin", "özet", "fark"], "metin", "<b>Sözlü özetin yazılı özetten farklı olarak gerektirdiği özellik hangisidir?</b>",
  ["Ses tonu, vurgu ve akıcılıkla dinleyicinin anlayacağı biçimde anlatmak", "Ana düşünceyi belirtmek", "Olayları sırasıyla aktarmak", "Gereksiz ayrıntıları çıkarmak"], "A", "Sözlü anlatım ses kullanımını gerektirir.", "B, C, D iki özet türünde de ortaktır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ikisinde de ortaktır.", "C": "Doğru ama ilgisiz: ikisinde de ortaktır.", "D": "Doğru ama ilgisiz: ikisinde de ortaktır."}, beceri="sözlü özetin özelliği", mantik="K5b fark"))
O = []
O.append(M("K", "resim", R + AK.strip(),
  [("a", "Ali'nin balonundaki üç kareyi sırasıyla yazınız.", "Kağnı · karlı yolda yürüyen kadın · Türk bayrağı", 6),
   ("b", "Bu karelere dayanarak belgeseli iki cümleyle sözlü özetleyiniz.", "Örnek: Kurtuluş Savaşı'nda Anadolu kadınları karlı yollarda kağnılarla cepheye cephane taşıdı. Onların fedakârlığı zafere büyük katkı sağladı.", 6)],
  "a ve b doğru: 12 puan.", "a'da her kare 2; b 6 puan.", "Özet yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + UZ.strip(),
  [("a", "Üç öğrencinin özet uzunluklarını ve dinleyicilerin tepkilerini yazınız.", "Can: çok uzun, dinleyici sıkılmış · Elif: çok kısa, dinleyici anlamamış · Zeynep: uygun, dinleyici onaylamış", 6),
   ("b", "Uygun uzunlukta bir sözlü özetin iki özelliğini yazınız.", "Ana olayların hepsini içerir · gereksiz ayrıntı içermez · verilen süreye uyar", 6)],
  "a ve b doğru: 12 puan.", "a'da her öğrenci 2; b'de her özellik 3.", "Karşılaştırma yapılamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "1. ve 4. haftadaki ana olay sayısı ve özet sürelerini yazınız.", "1. hafta: 2 ana olay, 4 dk · 4. hafta: 5 ana olay, 2 dk", 6),
   ("b", "Grafikteki değişimi bir cümleyle yorumlayınız.", "Öğrenciler zamanla daha kısa sürede daha çok ana olayı içeren özetler yapmayı öğrenmiştir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değer 1,5; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + AN.strip(),
  [("a", "Emre ve Can'ın özetleri arasındaki farkı yazınız.", "Emre yalnızca üç ana olayı aktarmış; Can birçok önemsiz ayrıntıyı karışık biçimde anlatmıştır.", 5),
   ("b", "Ana noktaları seçmek için kendinize sorabileceğiniz iki soru yazınız.", "Örnek: Bu bilgi çıkarılırsa olay anlaşılır mı? · Bu, olayın akışını değiştiren bir bilgi mi?", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her soru 3.", "Fark belirlenememiş.", **W("V04")))
O.append(M("Z", "metin", "Millî kültürümüze ait bildiğiniz bir halk hikâyesini, masalı ya da Dede Korkut hikâyesini düşününüz. Bu hikâyeyi arkadaşlarınıza bir dakikada sözlü olarak özetleyecekmiş gibi yazınız. Özetinizde kahramanları ve yeri tanıtınız, ana olayları sırasıyla kendi cümlelerinizle anlatınız, gereksiz ayrıntılara ve kişisel yorumlara yer vermeyiniz, hikâyenin ana düşüncesini belirterek bitiriniz. Yazınız en az 6 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Kahraman ve yer 8; ana olayların sıralı verilmesi 15; kendi cümleleriyle anlatım 8; ana düşünce 10; gereksiz ayrıntı ve yorum olmaması 7; yazım-noktalama ve uzunluk 5.", "Özet yazılmamış.",
  puan=53, beklenen="Kahraman, yer, sıralı ana olaylar ve ana düşünceyi içeren, kendi cümleleriyle yazılmış en az 6 cümlelik sözlü özet metni.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K15", "Sözlü Özetleme", S, O, kok)
