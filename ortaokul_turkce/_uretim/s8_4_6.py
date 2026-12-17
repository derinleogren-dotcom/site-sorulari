"""8 · T.8.4.6 · İşlem basamaklarına göre yazma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.6"; MET = "Bir işi işlem basamaklarına göre yazar."; H = "Yazma · işlem basamakları"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Bir işi işlem basamaklarına göre yazarken önce gerekli malzeme ve hazırlık belirtilir; basamaklar mantıksal ve zamansal sırayla, numara ya da sıra bildiren sözcüklerle (önce, sonra, ardından, son olarak) yazılır. Her basamak tek bir işi anlatır, emir kipiyle kısa ve açık yazılır; güvenlik uyarıları ve son kontrol eklenir."
q, t = yapici(K, ILKE, "işlem basamakları", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["fidan"], "V01", "", "<b>Karelere göre fidan dikme işleminin üçüncü basamağı hangisidir?</b>",
  ["Fidanın dibini toprakla doldurunuz.", "Kürekle toprağa çukur açınız.", "Fidanı kova ile sulayınız.", "Fidanı çukura yerleştiriniz."], "3. kare.",
  {"B": "1.", "C": "4.", "D": "2."}, "K1 basamak sırası"))
S.append(q("O", ["tarif kartı"], "V02", "", "<b>Elif'in okuduğu tarif kartının satırlarının numaralı olması yazara hangi kolaylığı sağlar?</b>",
  ["Basamakların hangi sırayla yapılacağını açıkça göstermeyi", "Tarifi daha süslü göstermeyi", "Malzemeleri gizlemeyi", "Tarifi hikâyeye dönüştürmeyi"], "Sıra.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K2 numaralandırma"))
S.append(q("Z", ["kâğıt uçak"], "V03", "", "<b>Kâğıt uçak yapımını anlatan karışık kareler doğru sıraya hangisinde dizilmiştir?</b>",
  ["2 – 3 – 4 – 1", "1 – 2 – 3 – 4", "3 – 2 – 1 – 4", "2 – 4 – 3 – 1"], "Düz, katlı, kanat, uçuş.",
  {"B": "Uçak başta.", "C": "Ters.", "D": "Kanat önce."}, "K3 karışık sıralama"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Son kontrol basamağını atlayan öğrenci sayısı, ara kontrolü atlayandan fazladır.", "En çok atlanan basamak hazırlık/malzemedir.", "En az atlanan basamak temizliktir.", "Güvenlik uyarısını atlayanlar ara kontrolü atlayanlardan 3 kişi fazladır."], "4<6.",
  {"B": "12.", "C": "2.", "D": "9-6."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["deney"], "V05", "", "<b>Can'ın deney defterine yazacağı işlem basamaklarından hangisi görseldeki deneye uygun bir ölçüm basamağıdır?</b>",
  ["Bitkinin boyunu her gün cetvelle ölçüp kaydediniz.", "Saksıları boyayınız.", "Tohumları rastgele dağıtınız.", "Deneyi bir hikâye gibi anlatınız."], "Cetvel.",
  {"B": "İlgisiz.", "C": "Rastgele.", "D": "Tür."}, "K5 ölçüm basamağı"))
S.append(q("Z", ["pasta"], "V06", "", "<b>Grafiğe göre kılavuzla ilgili hangisi doğrudur?</b>",
  ["Kılavuzun yarısı işlem basamaklarına ayrılmıştır.", "Güvenlik uyarıları en büyük paya sahiptir.", "Parça listesi, sorun gidermeden fazla yer kaplar.", "Sorun giderme bölümü yoktur."], "%50.",
  {"B": "%20.", "C": "Eşit.", "D": "%15."}, "K6 pasta", tur="grafikli"))
S.append(q("K", ["diş"], "V07", "", "<b>Karelere göre diş fırçalama işleminde ağzı çalkalama hangi basamaktan hemen sonra gelir?</b>",
  ["Dişleri fırçalamaktan", "Fırçaya macun sürmekten", "Fırçayı bardağa koymaktan", "Musluğu kapatmaktan"], "2→3.",
  {"B": "1.", "C": "Sonra.", "D": "Yok."}, "K7 ardışık basamak"))
S.append(q("O", ["tablo"], "V08", "", "<b>Basamak tablosunda uyarı üçgeni simgesi bulunan satıra hangisi yazılmalıdır?</b>",
  ["Dikkat! Makası kullanırken parmaklarınızı bıçaktan uzak tutunuz.", "Kalemi alınız.", "On dakika bekleyiniz.", "İşlemi tamamladınız."], "Uyarı.",
  {"B": "Kalem.", "C": "Saat.", "D": "Onay."}, "K8 simge-basamak"))
S.append(q("Z", ["çizgi"], "V09", "", "<b>Grafikte 2. ve 3. gün arasında tamamlanma oranının değişmemesi en çok neyi düşündürür?</b>",
  ["O gün işlem basamaklarında ilerleme olmadığını", "Maketin bittiğini", "Maketin ilk gün tamamlandığını", "Basamakların atlandığını ve maketin bozulduğunu"], "30=30.",
  {"B": "100 5. gün.", "C": "10.", "D": "Kanıt yok."}, "K9 çizgi durağan", tur="grafikli"))
S.append(q("K", ["lastik"], "V10", "\"Önce pompanın ucunu lastiğin sibobuna takınız. Ardından ............ Son olarak pompayı çıkarıp sibop kapağını kapatınız.\"", "<b>Emre'nin notundaki boşluğa hangisi gelmelidir?</b>",
  ["pompaya basarak lastiği yeterince şişiriniz.", "bisikleti boyayınız.", "lastiği söküp atınız.", "pompayı satın alınız."], "Ara basamak.",
  {"B": "İlgisiz.", "C": "Ters.", "D": "Hazırlık."}, "K10 eksik basamak"))
S.append(q("O", ["akış"], "V11", "", "<b>Akış şemasındaki baklava biçimli kutunun işlem metnindeki karşılığı hangisidir?</b>",
  ["Sonuca göre farklı yola yönlendiren bir kontrol sorusu", "İşlemin başlangıcı", "İşlemin bittiği nokta", "Malzeme listesi"], "Karar.",
  {"B": "Oval.", "C": "Oval.", "D": "Değil."}, "K11 karar kutusu"))
S.append(q("Z", ["kılavuz"], "V12", "", "<b>Kılavuz sayfasında her basamağın yanına küçük şekil konmasının amacı hangisidir?</b>",
  ["Yazılı basamağı görselle destekleyerek anlaşılmasını kolaylaştırmak", "Sayfayı doldurmak", "Basamak sayısını artırmak", "Uyarıları gizlemek"], "Destek.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K12 görsel destek"))
S.append(q("K", ["gruplu"], "V13", "", "<b>Grafiğe göre Defne'nin metninin Ali'ninkinden daha başarılı olmasının sebebi hangisidir?</b>",
  ["Daha çok basamak, sıra sözcüğü ve uyarı kullanması", "Daha az basamak yazması", "Uyarı kullanmaması", "Sıra sözcüklerinden kaçınması"], "6-5-2.",
  {"B": "Ters.", "C": "Ali.", "D": "Ters."}, "K13 gruplu", tur="grafikli"))
S.append(t("O", ["emir kipi"], "<b>İşlem basamağı yazımına en uygun cümle hangisidir?</b>",
  ["Unu süzgeçten geçirerek kaba ekleyiniz.", "Dün unu kaba eklemiştim.", "Un kaba eklenseydi güzel olurdu.", "Acaba unu eklesem mi?"], "Emir.",
  {"B": "Anlatı.", "C": "Dilek.", "D": "Soru."}, "K14 emir kipi"))
S.append(t("Z", ["sıra sözcüğü"], "\"I. Önce\nII. Ardından\nIII. Ayrıca\nIV. Son olarak\"\n\n<b>Bu sözcüklerden hangileri basamaklar arasında zaman sırası bildirir?</b>",
  ["I, II ve IV", "Yalnız I", "II ve III", "I, III ve IV"], "Ayrıca ekleme.",
  {"B": "Eksik.", "C": "III.", "D": "III."}, "K15 öncüllü sıra sözcükleri"))
S.append(t("K", ["olumsuz"], "<b>İşlem basamakları yazarken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Birden fazla işi tek basamakta karışık biçimde anlatmak", "Gerekli malzemeyi başta belirtmek", "Basamakları numaralandırmak", "Güvenlik uyarısı eklemek"], "Tek iş.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["hata"], "\"1. Yumurtayı tavaya kırınız. 2. Tavayı ocağa koyup yağı ısıtınız. 3. Pişince tuz ekleyiniz.\"\n\n<b>Bu tarifteki sıra hatası nasıl düzeltilmelidir?</b>",
  ["1. ve 2. basamaklar yer değiştirmelidir.", "3. basamak başa alınmalıdır.", "2. basamak silinmelidir.", "Basamaklar doğrudur."], "Önce ısıt.",
  {"B": "Yanlış.", "C": "Gerekli.", "D": "Hata var."}, "K17 sıra hatası"))
S.append(t("Z", ["çay"], "\"Bardağa çay doldurma / suyu kaynatma / demliğe çay koyma / demliği kaynar suyun üstüne koyma\"\n\nYukarıdaki işlemler karışık verilmiştir.\n\n<b>Bu işlemler doğru sıraya konulduğunda üçüncü basamak hangisi olur?</b>",
  ["Demliği kaynar suyun üstüne koymak", "Suyu kaynatmak", "Bardağa çay doldurmak", "Demliğe çay koymak"], "Kaynat, koy, yerleştir, doldur.",
  {"B": "1.", "C": "Son.", "D": "2."}, "K18 çay sırası"))
S.append(t("K", ["son kontrol"], "<b>Bir montaj talimatının sonuna eklenen \"Bütün vidaların sıkıldığından emin olunuz.\" basamağının işlevi hangisidir?</b>",
  ["İşin doğru tamamlandığını denetlemek", "Malzemeleri tanıtmak", "İşe başlamak", "Okuru eğlendirmek"], "Son kontrol.",
  {"B": "Baş.", "C": "Baş.", "D": "Değil."}, "K19 son kontrol"))
S.append(t("O", ["uzun şıklı"], "<b>Bir işi işlem basamaklarına göre yazacak öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Önce gerekli malzeme ve hazırlığı belirtir; her basamakta tek bir işi emir kipiyle kısa ve açık yazar; basamakları numara ve sıra sözcükleriyle mantıksal sıraya koyar; gerekli yerlere güvenlik uyarısı ekler ve son kontrol basamağıyla işi tamamlar.", "Basamakları aklına geldiği sırayla yazar.", "Malzemeleri en sona saklar.", "Uyarıları gereksiz görerek çıkarır."], "Süreç.",
  {"B": "Sırasız.", "C": "Yanlış.", "D": "Eksik."}, "K20 yazma süreci"))
O = []
O.append(om("K", "V14", [("a", "Merdivenin dört basamağına, sevdiğiniz bir işi yapmanın işlem basamaklarını yazınız.", "Uygun", 8), ("b", "Kullandığınız sıra sözcüklerini belirtiniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Karışık karelerdeki çay demleme işlemini doğru sırayla, emir kipiyle yazınız.", "Kaynat, demliğe çay, demliği üste, doldur", 9), ("b", "Bir güvenlik uyarısı ekleyiniz.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V10", [("a", "Bisiklet lastiği şişirme işlemini en az dört basamakla yazınız.", "Uygun", 9), ("b", "Son kontrol basamağını yazınız.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V04", [("a", "En çok atlanan iki basamağı sayılarıyla yazınız.", "Hazırlık 12, güvenlik 9", 5), ("b", "Güvenlik uyarısının atlanmasının doğuracağı sonucu açıklayınız.", "Kaza, zarar", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Sınıf panosuna asılacak \"Okul bahçesine kuş yemliği kurma\" talimatını işlem basamaklarına göre yazınız. Malzeme listesi, en az beş numaralı basamak, sıra sözcükleri, bir güvenlik uyarısı ve son kontrol basamağı kullanınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Malzeme ve hazırlık (8); basamak sırası ve tek iş (18); sıra sözcükleri ve emir kipi (10); uyarı ve son kontrol (8); yazım (9).", "Metin yok.",
  puan=53, beklenen="Malzemeli, numaralı, uyarılı talimat.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_6", "İşlem basamakları", S, O, kok)
