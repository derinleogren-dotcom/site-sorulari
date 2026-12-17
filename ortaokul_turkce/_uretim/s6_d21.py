"""6 · T.D.6.21 · Dinlediğini/izlediğini özetleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.21"; MET = "Dinlediğini/izlediğini özetleyebilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · dinlediğini/izlediğini özetleme"
ETIKETLI = {"V03": None}
TARIF = {
 "V01": "Film şeridi, 4 kare: sandalla nehir geçen çocuklar; dağ patikasında yürüyen çocuklar; karlı yolda köpekli kızakla giden çocuk; okul bahçesinde bayrak töreninde öğrenciler.",
 "V02": "Özet kartı şablonu: üstte kulaklık; solda üç bölme (kapı simgeli giriş 1 satır, yol simgeli gelişme 3 satır, bayrak simgeli sonuç 1 satır); sağda yıldızlı ana düşünce kutusu.",
 "V03": "İki numaralı panel: 1'de Can dinlerken kâğıda sıkışık çok satır yazıyor, alnında ter damlası; 2'de Defne yalnızca sandal, dağ, kızak simgeleri ve oklarla kısa not alıyor.",
 "V04": "Sütun grafik: dört öğrencinin özetindeki ana olay (6 ana olaydan) ve gereksiz ayrıntı sayısı: Ali 6/1, Zeynep 4/5, Emre 2/0, Elif 5/2.",
 "V05": "Soldan sağa oklarla bağlı 5 kare: karanlık sabah, ay ışığında kahvaltı eden çocuk; köpekli kızak; yeşil tahtalı sınıf; buz deliğinde olta; kuzey ışıkları altında iglo. Altlarında boş kutular.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
BF = "Sınıfta \"Okula Giden Yollar\" adlı bir belgesel izlenmiştir. Görseldeki film şeridinin kareleri soldan sağa belgeselin bölümlerini göstermektedir: 1. karede sandalla nehir geçen çocuklar, 2. karede dağ patikasında yürüyen çocuklar, 3. karede karlı yolda köpekli kızakla giden bir çocuk, 4. karede okul bahçesinde bayrak törenindeki öğrenciler vardır.\n\n"
OK = "Görselde dinlenen bir metnin özetini yazmak için hazırlanmış bir kart vardır. Kartın solunda üç bölme bulunur: kapı simgeli 1 satırlık giriş bölmesi, yol simgeli 3 satırlık gelişme bölmesi ve bayrak simgeli 1 satırlık sonuç bölmesi. Sağda yıldızlı bir \"ana düşünce\" kutusu vardır.\n\n"
NA = "Can ve Defne aynı belgeseli dinlerken not almaktadır. 1. panelde Can, duyduğu her şeyi yazmaya çalışmakta; kâğıdı sıkışık satırlarla dolmuş, alnından ter damlamaktadır. 2. panelde Defne yalnızca sandal, dağ ve kızak simgeleri çizip bunları oklarla bağlamakta, yanlarına birkaç anahtar sözcük yazmaktadır.\n\n"
KG = "Görselde \"Kutupta Bir Gün\" belgeselinin bölümleri soldan sağa oklarla sıralanmıştır: 1. karede karanlık sabahta ay ışığında kahvaltı eden çocuk, 2. karede köpekli kızak, 3. karede sınıfta ders, 4. karede buz deliğine sarkıtılmış olta, 5. karede kuzey ışıkları altında iglo vardır.\n\n"
G1 = "Grafikte, \"Okula Giden Yollar\" belgeselini dinleyip özetleyen dört öğrencinin özetlerinde yer alan ana olay sayısı (belgeselde 6 ana olay vardır) ve gereksiz ayrıntı sayısı verilmiştir."
S = []
S.append(Q("K", ["görselli", "film şeridi", "ana düşünce"], "resim", R + BF + "<b>Bu belgeselin özetinde yer alması gereken ana düşünce hangisidir?</b>",
  ["Dünyanın farklı yerlerindeki çocuklar zorluklara rağmen okula gitmektedir.", "Nehirler sandalla geçilmelidir.", "Kızak köpekleri çok güçlüdür.", "Bayrak törenleri her gün yapılır."], "A", "Özet, metnin ana düşüncesini içerir.", "Dört karenin ortak noktası zorlu yollardan okula gitmektir.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: yalnız 1. kareye dayanır.", "C": "Doğru ama ilgisiz: ayrıntıdır.", "D": "Doğru ama ilgisiz: ayrıntıdır."}, beceri="ana düşünceyi belirleme", mantik="K1 ortak düşünce", **V("V01")))
S.append(Q("O", ["görselli", "film şeridi", "ayrıntı"], "resim", R + BF + "Bir öğrenci özetine şu cümleyi yazmıştır: \"Sandaldaki çocukların biri mavi, diğeri kırmızı tişört giymişti.\"\n\n<b>Bu cümle ile ilgili hangisi söylenebilir?</b>",
  ["Ana düşünceye katkısı olmayan gereksiz bir ayrıntı olduğundan özetten çıkarılmalıdır.", "Özetin en önemli cümlesidir.", "Belgeselin sonucunu bildirir.", "Belgeselin ana düşüncesini verir."], "A", "Özette gereksiz ayrıntılara yer verilmez.", "Kıyafet rengi ana düşünceyle ilgisizdir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önemsiz ayrıntıdır.", "C": "Karıştırılan kavram: sonuç bilgisi değildir.", "D": "Karıştırılan kavram: ana düşünce değildir."}, beceri="gereksiz ayrıntıyı ayıklama", mantik="K3b ayrıntı ayıklama", **V("V01")))
S.append(Q("Z", ["görselli", "film şeridi", "başlık"], "resim", R + BF + "<b>Bu belgeselin özetine konabilecek en uygun başlık hangisidir?</b>",
  ["Her Yol Okula Çıkar", "Karlı Bir Gece", "Nehirde Balık Avı", "Köpeğimle Oyunlar"], "A", "Başlık, özetin tamamını kapsamalıdır.", "Bütün yolların ortak hedefi okuldur.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: yalnız 3. kareyi kapsar.", "C": "Doğru ama ilgisiz: belgeselde yoktur.", "D": "Aşırı daraltma: tek ayrıntıya dayanır."}, beceri="özete başlık bulma", mantik="K6b başlık", **V("V01")))
S.append(Q("O", ["görselli", "özet kartı", "yapı"], "resim", R + OK + "<b>Bu kartla yazılan bir özette gelişme bölmesine en çok satır ayrılmasının nedeni nedir?</b>",
  ["Olayların ve önemli bilgilerin büyük bölümü gelişmede yer aldığı için", "Gelişme bölmesine başlık yazıldığı için", "Ana düşünce gelişme bölmesine yazıldığı için", "Gelişmede yalnızca sonuç anlatıldığı için"], "A", "Özette giriş ve sonuç kısa, gelişme daha geniştir.", "Ana olaylar gelişmede toplanır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başlık bölmesi yoktur.", "C": "Karıştırılan kavram: ana düşünce yıldızlı kutudadır.", "D": "Karıştırılan kavram: sonuç bayraklı bölmededir."}, beceri="özet yapısı", mantik="Tip2 yapı", **V("V02")))
S.append(Q("K", ["görselli", "özet kartı", "yerleştirme"], "resim", R + OK + "\"Belgesel, bütün çocukların sonunda okula ulaşıp bayrak törenine katılmasıyla bitiyordu.\"\n\n<b>Bu cümle kartın hangi bölümüne yazılmalıdır?</b>",
  ["Bayrak simgeli sonuç bölmesine", "Kapı simgeli giriş bölmesine", "Yol simgeli gelişme bölmesine", "Yıldızlı ana düşünce kutusuna"], "A", "Her bilgi özetin uygun bölümüne yerleştirilir.", "Cümle belgeselin bitişini anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: başlangıç değildir.", "C": "Karıştırılan kavram: olay akışı değil bitiştir.", "D": "Karıştırılan kavram: bir olaydır, ana düşünce değildir."}, beceri="bilgiyi bölüme yerleştirme", mantik="K10 yerleştirme", **V("V02")))
S.append(Q("Z", ["görselli", "not alma", "karşılaştırma"], "resim", R + NA + "<b>İki paneldeki not alma biçimleri karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Anahtar sözcük ve simgelerle not almak, dinlemeyi aksatmadan özet çıkarmayı kolaylaştırır.", "Her şeyi kelimesi kelimesine yazmak en etkili yoldur.", "Not almak dinlemeyi her zaman zorlaştırır.", "Simgeyle alınan notlar özet yazarken işe yaramaz."], "A", "Etkili not alma, özetlemenin ilk adımıdır.", "Can zorlanmakta, Defne rahatça ana olayları yakalamaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Can bu yüzden zorlanmaktadır.", "C": "Aşırı genelleme: Defne zorlanmamaktadır.", "D": "Ters ilişki: simgeler ana olayları göstermektedir."}, beceri="not alma yöntemini değerlendirme", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("O", ["görselli", "not alma", "çıkarım"], "resim", R + NA + "<b>Defne'nin notlarındaki okların işlevi en çok nedir?</b>",
  ["Olayların sırasını göstermek", "Önemsiz bilgileri silmek", "Konuşmacının adını yazmak", "Belgeselin süresini hesaplamak"], "A", "Notlarda oklar sıra ve bağlantı gösterir.", "Sandal, dağ, kızak sırayla oklarla bağlanmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: silme işareti değildir.", "C": "Doğru ama ilgisiz: ad yazılmamıştır.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="not işaretlerini yorumlama", mantik="K2 işlev", **V("V03")))
S.append(Q("Z", ["görselli", "not alma", "olumsuz"], "resim", R + NA + "<b>Can'ın not alma biçimiyle ilgili hangisi söylenemez?</b>",
  ["Anahtar sözcükleri seçerek kısa ve düzenli notlar almıştır.", "Duyduğu her şeyi yazmaya çalışmıştır.", "Not alırken zorlanmıştır.", "Notları özet yazmak için kullanışlı değildir."], "A", "Özetlemede seçici not almak gerekir.", "Can seçici davranmamıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: panelde görülmektedir.", "C": "Ters ilişki: ter damlası bunu gösterir.", "D": "Ters ilişki: sıkışık satırlar ayıklanmamıştır."}, beceri="not alma hatasını belirleme", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["grafikli", "özet", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre belgeselin bütün ana olaylarını özetine alan öğrenci kimdir?</b>",
  ["Ali", "Elif", "Zeynep", "Emre"], "A", "Ana olay sütunu 6 olan bulunur.", "Ali'nin ana olay sayısı 6'dır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 5'tir.", "C": "Grafik okuma hatası: 4'tür.", "D": "Grafik okuma hatası: 2'dir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V04")))
S.append(Q("O", ["grafikli", "özet", "değerlendirme"], "grafik", G1 + "\n\n<b>Grafiğe göre Emre'nin özetiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Gereksiz ayrıntı yoktur ancak ana olayların çoğu eksik olduğundan özet yetersizdir.", "Ana olayların tamamını içerdiği için en iyi özettir.", "Gereksiz ayrıntı en çok onun özetindedir.", "Özeti Zeynep'inkinden daha fazla ana olay içerir."], "A", "İyi özet hem eksiksiz hem yalın olmalıdır.", "Emre: 2 ana olay, 0 ayrıntı.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 2 ana olay vardır.", "C": "Karıştırılan kavram: en çok ayrıntı Zeynep'tedir.", "D": "İşlem hatası: 2 < 4."}, beceri="özeti değerlendirme", mantik="K13b değerlendirme", **V("V04")))
S.append(Q("Z", ["grafikli", "özet", "öncüllü"], "grafik", G1 + "\n\nI. Zeynep'in özetinde gereksiz ayrıntı sayısı ana olay sayısından fazladır.\nII. Elif'in özetinde belgeselin bir ana olayı eksiktir.\nIII. Dört öğrencinin özetlerindeki gereksiz ayrıntıların toplamı 10'dur.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "5 > 4 (I); 6 − 5 = 1 (II); 1 + 5 + 0 + 2 = 8 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "İşlem hatası: toplam 8'dir.", "D": "İşlem hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1b öncüllü", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "zaman şeridi", "sıralama"], "resim", R + KG + "Bir öğrenci belgeseli şu cümlelerle özetlemiştir:\nI. Gün, kuzey ışıkları altında igloda aileyle birlikte sona erer.\nII. Okulda dersler yapılır.\nIII. Karanlık sabahta kahvaltı edilir ve kızakla okula gidilir.\nIV. Okuldan sonra buzda balık tutulur.\n\n<b>Cümleler belgeselin akışına göre nasıl sıralanmalıdır?</b>",
  ["III - II - IV - I", "III - IV - II - I", "II - III - IV - I", "I - III - II - IV"], "A", "Özet, olayların akış sırasını korur.", "Kareler: kahvaltı/kızak, ders, balık, iglo.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: balık tutma dersten sonradır.", "C": "Ters ilişki: gün kahvaltıyla başlar.", "D": "Ters ilişki: iglo sahnesi sondadır."}, beceri="özette sıra", mantik="K9 sıralama", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "zaman şeridi", "tek cümle"], "resim", R + KG + "<b>Bu belgeseli tek cümleyle en iyi özetleyen hangisidir?</b>",
  ["Kutupta yaşayan bir çocuk, karanlık ve soğuğa rağmen okula gider, ailesine yardım eder ve gününü igloda tamamlar.", "Kutupta kızak köpekleri çok hızlı koşar.", "Kuzey ışıkları gökyüzünü renklendirir.", "Buzda balık tutmak için delik açılır."], "A", "Tek cümlelik özet, bütün ana bölümleri kapsar.", "Sabah, okul, balık, akşam kapsanmalıdır.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: yalnız 2. kare.", "C": "Aşırı daraltma: yalnız 5. kare.", "D": "Aşırı daraltma: yalnız 4. kare."}, beceri="tek cümlelik özet", mantik="K14 kapsayıcılık", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Ece, radyoda dinlediği \"Çöl Okulu\" programını sınıfa özetleyecektir. Programda Afrika'daki bir köyde okul olmadığı, çocukların her gün kilometrelerce yürüdüğü, köylülerin bir araya gelip kerpiçten bir okul yaptığı ve okul açıldıktan sonra okuma bilen çocuk sayısının arttığı anlatılmıştır. Programda ayrıca sunucunun o gün kahve içtiği ve stüdyonun klimasının bozuk olduğu söylenmiştir.\n\n<b>Ece'nin yapacağı özetle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Okulun olmayışını, köylülerin dayanışmayla okul yapmasını ve okuma oranının artmasını sırasıyla anlatmalı; sunucunun kahvesi ve klima gibi konuyla ilgisiz ayrıntıları dışarıda bırakmalıdır.", "Programda söylenen her şeyi, sunucunun kahvesi ve klima da dahil olmak üzere aynı sırayla ve tek tek anlatmalıdır.", "Yalnızca stüdyodaki klimanın bozuk olduğunu anlatmalı, programın konusuna hiç değinmemelidir.", "Olayları karışık sırayla anlatmalı, programın sonucunu ise hiç söylememelidir."], "A", "Özette ana olaylar sırayla verilir, ilgisiz ayrıntılar çıkarılır.", "Kahve ve klima konuyla ilgisizdir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özet her şeyi içermez.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Ters ilişki: sıra ve sonuç korunmalıdır."}, beceri="özetin ölçütleri", mantik="K14b uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Özet yaparken dinlediğimiz metni kendi cümlelerimizle ----; konuşmacının sözlerini olduğu gibi ezberleyip tekrar etmeyiz.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["kısaca yeniden anlatırız", "kelimesi kelimesine yazarız", "uzatarak süsleriz", "tamamen değiştiririz"], "A", "Özet, metnin kendi cümlelerimizle kısaltılmış anlatımıdır.", "Ezber tekrarın karşıtı, kendi cümleleriyle kısa anlatımdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ezbere tekrardır.", "C": "Ters ilişki: özet kısadır.", "D": "Aşırı genelleme: anlam korunmalıdır."}, beceri="özet kavramı", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "özet", "kavram"], "metin", "<b>İyi bir özetin özelliği olarak hangisi <u>gösterilemez</u>?</b>",
  ["Asıl metinden daha uzun olması", "Ana düşünceyi içermesi", "Olayların sırasını koruması", "Kendi cümlelerimizle yazılması"], "A", "Özet asıl metinden kısadır.", "Uzunluk özetin doğasına aykırıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özelliğidir.", "C": "Ters ilişki: özelliğidir.", "D": "Ters ilişki: özelliğidir."}, beceri="özetin özellikleri", mantik="K11 kavram"))
S.append(Q("O", ["metin", "özet", "eksik"], "metin", "Dinlenen masal: Karıncalar yaz boyunca yiyecek toplar. Ağustos böceği ise şarkı söyleyip eğlenir. Kış gelince ağustos böceği aç kalır ve karıncalardan yardım ister. Karıncalar ona yiyecek verir ve çalışmanın önemini anlatır.\n\nÖğrencinin özeti: \"Karıncalar yazın çalışır, ağustos böceği eğlenir. Kış gelir.\"\n\n<b>Bu özetin en önemli eksiği nedir?</b>",
  ["Masalın sonucu ve verdiği ders yazılmamıştır.", "Karıncaların adı yazılmamıştır.", "Mevsimler belirtilmemiştir.", "Ağustos böceğinin şarkıları yazılmamıştır."], "A", "Özet, sonucu ve ana düşünceyi içermelidir.", "Yardım isteme ve çalışmanın önemi eksiktir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: masalda ad yoktur.", "C": "Ters ilişki: yaz ve kış yazılmıştır.", "D": "Doğru ama ilgisiz: gereksiz ayrıntıdır."}, beceri="özetteki eksiği bulma", mantik="K4 eksik bulma"))
S.append(Q("Z", ["metin", "özet", "süreç"], "metin", "I. Notlardaki ana olayları sıraya koymak\nII. Dinlerken anahtar sözcükleri not almak\nIII. Özeti yazıp asıl metinle karşılaştırarak kontrol etmek\nIV. Ana düşünceyi belirlemek\n\n<b>Dinlediği bir metni özetleyecek öğrencinin izleyeceği adımlar doğru sırayla hangisidir?</b>",
  ["II - I - IV - III", "I - II - III - IV", "IV - III - II - I", "II - III - I - IV"], "A", "Özetleme planlı bir süreçtir.", "Not alınır, sıralanır, ana düşünce bulunur, yazılıp kontrol edilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: not almadan sıralanamaz.", "C": "Ters ilişki: kontrol sondadır.", "D": "Karıştırılan kavram: yazma, sıralamadan sonradır."}, beceri="özetleme süreci", mantik="K9b süreç", sabit_sira=True))
S.append(Q("K", ["metin", "özet", "seçme"], "metin", "Dinlenen metin: \"Japonya'da öğrenciler okul temizliğine katılır. Ders bitince sınıfları, koridorları ve bahçeyi birlikte temizlerler. Böylece sorumluluk almayı ve ortak alanlara saygı göstermeyi öğrenirler. Bazı okullarda öğrenciler öğle yemeğini de sırayla dağıtır.\"\n\n<b>Bu metnin en uygun özeti hangisidir?</b>",
  ["Japonya'da öğrenciler okulu birlikte temizleyerek sorumluluk ve ortak alanlara saygıyı öğrenir.", "Japonya'da öğle yemeği sırayla dağıtılır.", "Japonya'daki okulların bahçeleri büyüktür.", "Japonya'da dersler erken biter."], "A", "Özet, metnin ana fikrini kısa verir.", "Temizlik ve kazanılan değerler ana fikirdir.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: yan ayrıntıdır.", "C": "Doğru ama ilgisiz: metinde yoktur.", "D": "Doğru ama ilgisiz: metinde yoktur."}, beceri="uygun özeti seçme", mantik="K7 seçme", baglam=True))
S.append(Q("O", ["metin", "özet", "düzeltme"], "metin", "Bir öğrenci dinlediği hikâyenin özetini şöyle yazmıştır: \"Bence hikâye çok güzeldi. Ben de bir gün köye gitmek isterim. Ali köye gider, dedesine yardım eder ve tarlayı birlikte sürerler.\"\n\n<b>Bu özette yapılması gereken düzeltme hangisidir?</b>",
  ["Öğrencinin kendi görüş ve isteklerini bildiren ilk iki cümle çıkarılmalıdır.", "Ali'nin adı çıkarılmalıdır.", "Hikâyenin olayları çıkarılmalıdır.", "Özet daha uzun yazılmalıdır."], "A", "Özette kişisel yorum yer almaz.", "İlk iki cümle öğrencinin görüşüdür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kahraman özette yer alır.", "C": "Ters ilişki: olaylar özetin temelidir.", "D": "Ters ilişki: özet kısa olmalıdır."}, beceri="özeti düzeltme", mantik="K15 düzeltme"))
O = []
O.append(M("K", "resim", R + BF.strip(),
  [("a", "Belgeselin dört bölümünü birer cümleyle yazınız.", "Çocuklar sandalla nehir geçer · Dağ patikasından yürür · Karlı yolda kızakla gider · Okulda bayrak törenine katılır.", 6),
   ("b", "Belgeselin ana düşüncesini yazınız.", "Çocuklar her türlü zorluğa rağmen okula gitmektedir; eğitim çok değerlidir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bölüm 1,5; b 6 puan.", "Bölümler ve ana düşünce belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + NA.strip(),
  [("a", "Can ve Defne'nin not alma biçimlerinin farkını yazınız.", "Can her şeyi yazmaya çalışıyor; Defne yalnızca simge ve anahtar sözcüklerle kısa not alıyor.", 6),
   ("b", "Hangi yöntemin özet yazmaya daha uygun olduğunu nedeniyle açıklayınız.", "Defne'nin yöntemi; ana olayları sırasıyla gösterir, dinlemeyi aksatmaz.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de seçim 2, gerekçe 4.", "Karşılaştırma yapılamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "Ana olayların tamamını içeren ve gereksiz ayrıntısı en az olan öğrenciyi yazınız.", "Ali (6 ana olay, 1 gereksiz ayrıntı)", 6),
   ("b", "Zeynep'in özetinin nasıl düzeltilmesi gerektiğini açıklayınız.", "5 gereksiz ayrıntıyı çıkarmalı, eksik 2 ana olayı eklemelidir.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her düzeltme 3.", "Grafik okunamamış.", **W("V04")))
O.append(M("Z", "resim", R + KG.strip(),
  [("a", "Karelerin altındaki kutulara yazılabilecek birer kısa başlık yazınız.", "Sabah kahvaltısı · Kızakla yolculuk · Okulda ders · Buzda balık · Igloda akşam", 5),
   ("b", "Belgeseli üç cümleyle özetleyiniz.", "Kutuptaki çocuk karanlık sabahta kahvaltı edip kızakla okula gider. Derslerden sonra buzda balık tutar. Gün, kuzey ışıkları altında igloda sona erer.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Özet yazılamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında izlediğiniz ya da dinlediğiniz bir belgeseli, programı veya hikâyeyi düşününüz. Bunun özetini yazınız. Özetinizde giriş, gelişme ve sonuç bölümlerine; ana olayları akış sırasına göre vermeye ve ana düşünceyi belirtmeye dikkat ediniz. Gereksiz ayrıntılara ve kişisel yorumlara yer vermeyiniz. Yazınız en az 6 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Giriş-gelişme-sonuç yapısı 12; ana olayların sırayla verilmesi 12; ana düşünce 10; gereksiz ayrıntı ve yorum olmaması 8; kendi cümleleriyle yazma 6; yazım-noktalama 5.", "Özet yazılmamış.",
  puan=53, beklenen="İzlenen/dinlenen bir metnin giriş-gelişme-sonuç yapısında, ana olayları sırayla veren, ana düşünceyi belirten, en az 6 cümlelik özeti.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D21", "Dinlediğini/İzlediğini Özetleme", S, O, kok)
