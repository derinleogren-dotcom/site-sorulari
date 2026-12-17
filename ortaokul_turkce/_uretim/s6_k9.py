"""6 · T.K.6.9 · Konuşmasında sesini uygun şekilde kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.9"; MET = "Konuşmasında sesini uygun şekilde kullanabilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · sesi uygun kullanma"
ETIKETLI = {"V01": None, "V03": None, "V04": None}
TARIF = {
 "V01": "Üç numaralı panel: 1 konfeti ve geniş dalgalı çizgiyle konuşan Elif; 2 başı eğik, alçak düz dalga; 3 eliyle dur işareti, keskin kısa dalga.",
 "V02": "Üç satır, her satırda beş sözcük kutusu: üst satırda 1., orta satırda 3., alt satırda 5. kutu büyük, kırmızı ve üstünde ses dalgası.",
 "V03": "İki numaralı panel: 1'de ağzında sakızla konuşan Defne, balondaki harf kutuları bulanık ve karışık; 2'de sakız peçetede, harf kutuları net ve ayrık.",
 "V04": "Üç numaralı panel: 1 hastane koridorunda küçük dalgayla konuşan iki çocuk; 2 maç sahasında büyük dalgalarla bağıran çocuk; 3 bekleme salonunda masada alçak sesle konuşan iki kişi.",
 "V05": "Çizgi grafik: Emre'nin sunumunda dakikalara göre ses düzeyi: 62, 64, 48, 45, 63 desibel; 55-70 arası gri uygun aralık bandı.",
 "V06": "Zeynep sunum kartını okuyor: satırlarda tek (/) ve çift (//) eğik çizgiler; bir satırda bir sözcüğün altı kırmızı çizili.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
DT = "Görselde Elif üç farklı durumda konuşmaktadır. 1. panelde konfetiler arasında, sesi yükselip alçalan geniş bir dalga çizgisiyle konuşmaktadır. 2. panelde başı öne eğik, sesi alçak ve düz, yavaş bir dalga çizgisiyle konuşmaktadır. 3. panelde eliyle \"dur\" işareti yapmakta, sesi keskin ve kısa bir dalga çizgisiyle gösterilmektedir.\n\n"
VG = "Görselde Can, \"Ali yarın Ankara'ya trenle gidecek.\" cümlesini üç farklı biçimde söylemektedir. Her satırdaki beş kutu cümlenin beş sözcüğünü sırasıyla gösterir. Vurgulanan sözcük büyük ve kırmızı kutuyla, üstünde ses dalgasıyla gösterilmiştir: üst satırda 1. sözcük, orta satırda 3. sözcük, alt satırda 5. sözcük vurgulanmıştır.\n\n"
BG = "Görselde Defne iki farklı biçimde konuşmaktadır. 1. panelde ağzında sakızla konuşmakta, konuşma balonundaki harf kutuları bulanık ve birbirine karışmış görünmektedir. 2. panelde sakızını peçeteye koymuş, ağzını açarak konuşmakta; balondaki harf kutuları net ve ayrıktır.\n\n"
MK = "Görselde üç farklı ortam numaralandırılmıştır: 1. panelde hastane koridorunda iki çocuk küçük bir ses dalgasıyla konuşmaktadır. 2. panelde maç sahasında bir çocuk büyük ses dalgalarıyla tezahürat yapmaktadır. 3. panelde bir bekleme salonunda masada oturan iki kişi küçük bir ses dalgasıyla konuşmaktadır.\n\n"
G1 = "Grafikte Emre'nin 5 dakikalık sunum kaydındaki ses düzeyi dakika dakika verilmiştir. Gri bant, sınıfta rahatça duyulabilmek için uygun ses aralığını (55-70 desibel) göstermektedir."
KR = "Görselde Zeynep'in sunumundan önce hazırladığı konuşma kartı vardır. Kartın satırlarında tek eğik çizgi (/) kısa duraklamayı, çift eğik çizgi (//) uzun duraklamayı gösterir. Bir satırda bir sözcüğün altı kırmızıyla çizilmiştir; bu sözcük vurgulanacaktır.\n\n"
S = []
S.append(Q("K", ["görselli", "duygu-ton", "eşleştirme"], "resim", R + DT + "<b>Paneller, Elif'in seslendirdiği duygularla doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["1 sevinç, 2 üzüntü, 3 uyarı", "1 uyarı, 2 sevinç, 3 üzüntü", "1 üzüntü, 2 uyarı, 3 sevinç", "1 sevinç, 2 uyarı, 3 üzüntü"], "A", "Ses tonu duyguya göre değişir.", "Konfeti sevinç, eğik baş üzüntü, dur işareti uyarıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: hepsi karışmıştır.", "C": "Karıştırılan kavram: hepsi karışmıştır.", "D": "Karıştırılan kavram: 2 ile 3 karışmıştır."}, beceri="duygu-ton eşleştirme", mantik="K6 duygu-ton", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "duygu-ton", "uygulama"], "resim", R + DT + "\"Dikkat edin, merdivenler ıslak!\"\n\n<b>Bu cümle hangi paneldeki ses tonuyla söylenmelidir?</b>",
  ["3", "1", "2", "Üçünde de aynı tonla söylenebilir."], "A", "Uyarı cümlesi keskin ve kısa tonla söylenir.", "3. panel uyarı tonudur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sevinç tonudur.", "C": "Karıştırılan kavram: üzüntü tonudur.", "D": "Aşırı genelleme: ton duyguya göre değişir."}, beceri="cümleye uygun ton", mantik="K7 uygulama", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "vurgu", "anlam"], "resim", R + VG + "<b>Orta satırdaki okunuşta Can'ın vermek istediği anlam hangisidir?</b>",
  ["Ali'nin gideceği yerin başka bir şehir değil, Ankara olduğu", "Gidecek kişinin başkası değil, Ali olduğu", "Ali'nin otobüsle değil, trenle gideceği", "Ali'nin bugün değil, yarın gideceği"], "A", "Vurgulanan sözcük cümlenin anlam merkezidir.", "Orta satırda 3. sözcük (Ankara'ya) vurgulanmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: üst satırın anlamıdır.", "C": "Karıştırılan kavram: 4. sözcüğün vurgusudur.", "D": "Karıştırılan kavram: 2. sözcüğün vurgusudur."}, beceri="vurgu-anlam", mantik="K2 vurgu", **V("V02")))
S.append(Q("K", ["görselli", "vurgu", "uygulama"], "resim", R + VG + "\"Ali yarın Ankara'ya trenle mi gidecek, yoksa uçakla mı?\" sorusuna Can \"Ali yarın Ankara'ya trenle gidecek.\" diye cevap verecektir.\n\n<b>Can'ın cevabında vurgulaması gereken sözcük hangisidir?</b>",
  ["trenle", "Ali", "Ankara'ya", "gidecek"], "A", "Vurgu, soruda bilinmeyen ögeye yapılır.", "Soru taşıtı sormaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kişi sorulmamıştır.", "C": "Karıştırılan kavram: yer sorulmamıştır.", "D": "Karıştırılan kavram: eylem sorulmamıştır."}, beceri="soruya göre vurgu", mantik="K11 vurgu seçimi", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "boğumlama", "karşılaştırma"], "resim", R + BG + "<b>İki panel karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Sesleri doğru boğumlamak, sözcüklerin anlaşılır olmasını sağlar.", "Sakız çiğnemek konuşmayı daha anlaşılır yapar.", "Ağzı açmadan konuşmak sesleri netleştirir.", "Konuşmanın anlaşılması sesle ilgili değildir."], "A", "Doğru boğumlama anlaşılırlığın temelidir.", "Sakızsız, ağız açık konuşmada harfler nettir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bulanıklaştırır.", "C": "Ters ilişki: sesleri bozar.", "D": "Ters ilişki: sesle doğrudan ilgilidir."}, beceri="boğumlama", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("Z", ["görselli", "boğumlama", "olumsuz"], "resim", R + BG + "<b>Aşağıdakilerden hangisi sözcüklerin net anlaşılmasına engel olan bir davranış <u>değildir</u>?</b>",
  ["Sesleri ağzı yeterince açarak çıkarmak", "Ağızda sakızla konuşmak", "Sözcüklerin sonunu yutarak söylemek", "Elini ağzının önüne kapatarak konuşmak"], "A", "Net boğumlama ağız açık konuşmayı gerektirir.", "A, anlaşılırlığı artıran bir davranıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: engeldir.", "C": "Ters ilişki: engeldir.", "D": "Ters ilişki: engeldir."}, beceri="engel olmayanı ayırt etme", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "mekân", "uygunluk"], "resim", R + MK + "<b>Panellerdeki ses kullanımlarıyla ilgili hangisi doğrudur?</b>",
  ["Üç panelde de ses, bulunulan ortama uygun ayarlanmıştır.", "1. panelde ses çok yüksektir.", "2. panelde fısıltı kullanılmalıydı.", "3. panelde bağırarak konuşulmalıydı."], "A", "Ses düzeyi ortama göre ayarlanır.", "Hastanede ve bekleme salonunda alçak, sahada yüksek ses uygundur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: küçük dalgadır.", "C": "Ters ilişki: sahada tezahürat yüksek yapılır.", "D": "Ters ilişki: kapalı ortamda bağırılmaz."}, beceri="ortama uygun ses", mantik="K13b değerlendirme", **V("V04")))
S.append(Q("O", ["görselli", "mekân", "neden"], "resim", R + MK + "<b>1. paneldeki çocukların alçak sesle konuşmasının en önemli nedeni nedir?</b>",
  ["Hastanedeki hastaların dinlenmesine saygı göstermek", "Birbirlerini duyamamak", "Konuşmayı gizli tutmak istemek", "Seslerinin kısılmış olması"], "A", "Ortamdaki kişilere saygı, ses düzeyini belirler.", "Hastane sessizlik gerektirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: birbirlerini duymaktadırlar.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="ortam-ses gerekçesi", mantik="K4 gerekçe", **V("V04")))
S.append(Q("Z", ["grafikli", "ses düzeyi", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre Emre'nin sesi hangi dakikalarda uygun aralığın altına düşmüştür?</b>",
  ["3. ve 4. dakikalarda", "1. ve 2. dakikalarda", "Yalnızca 5. dakikada", "2. ve 5. dakikalarda"], "A", "Değerler gri bantla karşılaştırılır.", "48 ve 45, 55'in altındadır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 62 ve 64 uygundur.", "C": "Grafik okuma hatası: 63 uygundur.", "D": "Grafik okuma hatası: ikisi de uygundur."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("K", ["grafikli", "ses düzeyi", "öncüllü"], "grafik", G1 + "\n\nI. Emre'nin sesi sunumun ortasında kısılmış, sonunda yeniden yükselmiştir.\nII. En yüksek ses düzeyi 2. dakikadadır.\nIII. Emre'nin sesi sunum boyunca uygun aralığın üstüne çıkmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "48-45 sonra 63 (I); 64 en yüksek (II); hiçbiri 70'i aşmaz (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "ses düzeyi", "öneri"], "grafik", G1 + "\n\n<b>Emre'ye sunumunu geliştirmesi için verilebilecek en uygun öneri hangisidir?</b>",
  ["Sunumun ortasında da sesini arka sıralardakilerin duyabileceği düzeyde tutması", "Sunum boyunca bağırarak konuşması", "Sunumun başında daha alçak sesle konuşması", "Sesini hiç değiştirmeden fısıltıyla konuşması"], "A", "Öneri, verideki soruna yönelmelidir.", "Sorun ortadaki ses düşüşüdür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: aralığın üstüne çıkar.", "C": "Ters ilişki: başlangıç uygundur.", "D": "Ters ilişki: duyulmaz."}, beceri="veriye dayalı öneri", mantik="K7b öneri", **V("V05")))
S.append(Q("Z", ["görselli", "duraklama", "işlev"], "resim", R + KR + "<b>Zeynep'in kartındaki çift eğik çizgilerin (//) konuşmasına katkısı nedir?</b>",
  ["Bir düşünceden diğerine geçerken uzun duraklayıp dinleyiciye düşünme fırsatı vermek", "Sesini yükseltmesi gereken yeri göstermek", "Konuşmayı bitirmesi gereken yeri göstermek", "Sözcükleri hızlı okuması gereken yeri göstermek"], "A", "Duraklamalar anlamı belirginleştirir.", "Çift çizgi uzun duraklamadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: vurgu işaretidir.", "C": "Doğru ama ilgisiz: kartın ortasında da vardır.", "D": "Ters ilişki: duraklamadır."}, beceri="duraklama işareti", mantik="K8 işaret", **V("V06")))
S.append(Q("K", ["görselli", "duraklama", "hazırlık"], "resim", R + KR + "<b>Zeynep'in bu kartı hazırlamasıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Duraklama ve vurgu yerlerini önceden belirleyerek sesini bilinçli kullanmaya hazırlanmıştır.", "Konuşmasını ezberlemek için hazırlamıştır.", "Kart yalnızca konuşmanın konusunu gösterir.", "Kartta ses kullanımıyla ilgili hiçbir işaret yoktur."], "A", "Ses kullanımı önceden planlanabilir.", "Kartta duraklama ve vurgu işaretleri vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç ses kullanımıdır.", "C": "Ters ilişki: işaretler vardır.", "D": "Ters ilişki: işaretler vardır."}, beceri="hazırlığı değerlendirme", mantik="K13 hazırlık", **V("V06")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul töreninde \"İstiklal Marşı'nın kabulü\" konulu konuşma yapan Oya, konuşmasının başında sesini salonun en arkasına ulaşacak kadar yükseltmiş, Mehmet Âkif'in marşı yazdığı günleri anlatırken sesini yavaşlatıp duygulu bir tona geçmiş, \"Bu marş bizim ortak sesimizdir.\" cümlesinde \"ortak\" sözcüğünü vurgulamış ve önemli yerlerde kısa duraklamalar yapmıştır.\n\n<b>Oya'nın sesini kullanmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Sesinin gürlüğünü ortama, tonunu ve hızını anlattığı duyguya göre ayarlamış; vurgu ve duraklamalarla da anlamı güçlendirmiştir.", "Konuşması boyunca aynı ses tonunu ve hızı kullanmış, vurgu ve duraklamaya hiç yer vermemiştir.", "Salon büyük olduğu halde sesini hiç yükseltmemiş, bu yüzden arka sıralardakiler onu duyamamıştır.", "Duygulu bölümde sesini hızlandırıp bağırmış, vurguyu da yanlış sözcüğe yapmıştır."], "A", "Ses kullanımı gürlük, ton, hız, vurgu ve duraklamayı kapsar.", "Oya bu ögelerin hepsini yerinde kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ton ve hız değişmiştir.", "C": "Ters ilişki: sesini yükseltmiştir.", "D": "Ters ilişki: yavaşlamıştır."}, beceri="ses kullanımını değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Konuşurken anlatmak istediğimiz duyguya göre sesimizin inip çıkmasına ---- denir; tekdüze bir ses dinleyiciyi sıkar.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["tonlama", "boğumlama", "vurgu", "duraklama"], "A", "Sesin duyguya göre inip çıkması tonlamadır.", "Tekdüzeliğin karşıtı tonlamadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: seslerin doğru çıkarılmasıdır.", "C": "Karıştırılan kavram: bir sözcüğün öne çıkarılmasıdır.", "D": "Karıştırılan kavram: konuşmada ara vermedir."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "ses", "eşleştirme"], "metin", "I. Gürlük   a) Seslerin ağız ve dil yardımıyla doğru çıkarılması\nII. Boğumlama   b) Sesin yüksekliği ya da alçaklığı\nIII. Hız   c) Belli bir sürede söylenen sözcük miktarı\n\n<b>Kavramlar açıklamalarıyla doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"], "A", "Ses kullanımı kavramları ayırt edilir.", "Gürlük yükseklik, boğumlama doğru çıkarma, hız sözcük miktarıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: I ve III karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="kavram eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
S.append(Q("O", ["metin", "ses", "durum"], "metin", "Kemal, yaşlı dedesine akşam yemeğinde gün içinde okulda olanları anlatmaktadır. Dedesi \"Evladım, biraz yavaş anlat, yetişemiyorum.\" demiştir.\n\n<b>Kemal'in sesini kullanırken yapması gereken değişiklik hangisidir?</b>",
  ["Konuşma hızını azaltıp sözcükleri tane tane söylemek", "Daha hızlı konuşarak anlatmayı çabuk bitirmek", "Fısıldayarak konuşmak", "Konuşmayı bırakıp yazarak anlatmak"], "A", "Ses kullanımı dinleyicinin ihtiyacına göre ayarlanır.", "Dede hızdan yakınmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu artırır.", "C": "Karıştırılan kavram: sorun gürlük değildir.", "D": "Ters ilişki: konuşma sürmelidir."}, beceri="dinleyiciye göre ses", mantik="K9 durum"))
S.append(Q("Z", ["metin", "ses", "ayırt etme"], "metin", "<b>Bir sınıf sunumunda sesin kullanılmasıyla ilgili aşağıdakilerden hangisi <u>yanlıştır</u>?</b>",
  ["Sunum boyunca hiç değişmeyen, aynı tonda bir ses kullanmak dinleyicinin ilgisini artırır.", "Önemli sözcükleri vurgulamak anlamı güçlendirir.", "Cümle aralarında kısa duraklamalar yapmak anlaşılırlığı artırır.", "Sesin arka sıralardan duyulacak düzeyde olması gerekir."], "A", "Tekdüze ses ilgiyi azaltır.", "A, ses kullanımına aykırıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlışı ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("K", ["metin", "ses", "çıkarım"], "metin", "\"Sen bu ödevi yaptın mı?\" sorusunda vurgu \"sen\" sözcüğüne yapıldığında soranın merak ettiği şey en çok hangisidir?\n\n<b>Buna göre doğru cevap hangisidir?</b>",
  ["Ödevi yapan kişinin gerçekten karşısındaki kişi olup olmadığı", "Ödevin hangi ders için olduğu", "Ödevin ne zaman yapıldığı", "Ödevin nasıl yapıldığı"], "A", "Vurgulanan sözcük sorulan ögeyi belirler.", "\"Sen\" vurgulanınca yapan kişi sorgulanır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: vurguyla ilgisizdir.", "C": "Doğru ama ilgisiz: vurguyla ilgisizdir.", "D": "Doğru ama ilgisiz: vurguyla ilgisizdir."}, beceri="vurgudan anlam çıkarma", mantik="K4b çıkarım"))
S.append(Q("O", ["metin", "ses", "sıralama"], "metin", "I. Konuşma metninde vurgulanacak sözcükleri ve duraklama yerlerini işaretlemek\nII. Konuşmanın yapılacağı ortamı ve dinleyici sayısını öğrenmek\nIII. Sesli prova yapıp kendini kaydederek dinlemek\nIV. Kayda göre ses düzeyini ve hızını düzeltmek\n\n<b>Sesini uygun kullanmak için hazırlanan bir öğrencinin adımları doğru sırayla hangisidir?</b>",
  ["II - I - III - IV", "I - II - IV - III", "III - II - I - IV", "II - III - IV - I"], "A", "Ses kullanımı planlanıp denenir.", "Ortam, işaretleme, prova, düzeltme.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: düzeltme provadan sonradır.", "C": "Ters ilişki: prova önce yapılmaz.", "D": "Karıştırılan kavram: işaretleme provadan önce gelir."}, beceri="hazırlık sırası", mantik="K10 sıralama", sabit_sira=True))
O = []
O.append(M("K", "resim", R + DT.strip(),
  [("a", "Panellerdeki duyguları ve ses tonunun özelliklerini yazınız.", "1 sevinç: yükselip alçalan canlı ses · 2 üzüntü: alçak, yavaş ses · 3 uyarı: keskin, kısa ses", 6),
   ("b", "Üzücü bir haberi verirken sesimizi nasıl kullanmamız gerektiğini açıklayınız.", "Alçak, yavaş ve yumuşak bir tonla, aceleye getirmeden konuşmalıyız.", 6)],
  "a ve b doğru: 12 puan.", "a'da her panel 2; b 6 puan.", "Duygular belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + VG.strip(),
  [("a", "Üç satırda vurgulanan sözcükleri yazınız.", "Üst: Ali · Orta: Ankara'ya · Alt: gidecek", 6),
   ("b", "Vurgunun cümlenin anlamını nasıl değiştirdiğini bir satır üzerinden açıklayınız.", "Örnek: Üst satırda \"Ali\" vurgulanınca gidecek kişinin başkası değil Ali olduğu anlatılır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her sözcük 2; b 6 puan.", "Vurgular belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Emre'nin sesinin uygun aralığın altında kaldığı dakikaları ve değerleri yazınız.", "3. dakika 48 dB · 4. dakika 45 dB", 6),
   ("b", "Ses düzeyinin düşmesinin dinleyicilere etkisini açıklayınız.", "Arka sıralar konuşmayı duyamaz, dikkat dağılır, konuşmanın o bölümü anlaşılmaz.", 6)],
  "a ve b doğru: 12 puan.", "a'da her değer 3; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + MK.strip(),
  [("a", "Üç ortamda kullanılması gereken ses düzeyini yazınız.", "1 hastane: alçak/fısıltı · 2 maç sahası: yüksek · 3 bekleme salonu: alçak", 5),
   ("b", "Sınıfta sunum yaparken ses düzeyini nasıl belirleyeceğinizi açıklayınız.", "En arka sıradakilerin rahatça duyabileceği ama bağırmadan, sınıfın büyüklüğüne uygun bir düzeyde konuşurum.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Ortamlar değerlendirilememiş.", **W("V04")))
O.append(M("Z", "metin", "\"Türkçemizin zenginliği\" konulu kısa bir konuşma metni yazınız. Metninizde en az bir sevinç, bir uyarı ya da bir hüzün bildiren cümle bulunsun. Ardından metninizin altına; vurgulayacağınız iki sözcüğü, duraklama yapacağınız iki yeri, hangi cümlede sesinizin tonunu nasıl değiştireceğinizi ve sınıfın büyüklüğüne göre ses düzeyinizi nasıl ayarlayacağınızı açıklayan bir \"ses planı\" yazınız. Toplam en az 8 cümle yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konuşma metni ve duygu cümlesi 12; iki vurgu (her biri 4) 8; iki duraklama (her biri 4) 8; ton değişimi açıklaması 10; ses düzeyi açıklaması 7; en az 8 cümle 3; yazım-noktalama 5.", "Metin ve plan yazılmamış.",
  puan=53, beklenen="Duygu cümlesi içeren kısa konuşma metni ile vurgu, duraklama, ton ve ses düzeyini açıklayan ses planı (en az 8 cümle).", cevap_mm=120))
bitir(6, K, MET, H, "T6_K9", "Sesi Uygun Kullanma", S, O, kok)
