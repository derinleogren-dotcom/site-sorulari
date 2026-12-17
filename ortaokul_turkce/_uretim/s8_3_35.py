"""8 · T.8.3.35 · İş ve işlem basamakları."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.35"; MET = "Metindeki iş ve işlem basamaklarını kavrar."; H = "2. Tema · kullanım kılavuzları"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Kullanım kılavuzları ve yönergeler; bir işin hangi sırayla yapılacağını numaralı basamaklar, görseller ve uyarılarla anlatır. Basamaklar sırasıyla izlenmeli, uyarı işaretleri dikkate alınmalı, sorun çıktığında 'sorun giderme' bölümüne başvurulmalıdır. İyi bir kılavuz açık, kısa, görselli ve sıralıdır."
q, t = yapici(K, ILKE, "kullanım kılavuzları", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["söndürücü"], "V01", "", "<b>Kılavuza göre yangın söndürücünün kola basılmadan hemen önceki basamağı hangisidir?</b>",
  ["Hortumu ateşin dibine yöneltmek", "Pimi çekmek", "Hortumu sağa sola gezdirmek", "Söndürücüyü dolaba kaldırmak"], "2. basamak.",
  {"B": "1.", "C": "4.", "D": "Yok."}, "K1 önceki basamak"))
S.append(q("O", ["montaj"], "V02", "", "<b>Montaj kılavuzunun en üstünde parça listesinin yer almasının amacı hangisidir?</b>",
  ["Kuruluma başlamadan önce bütün parçaların eksiksiz olduğunun kontrol edilmesi", "Kitaplığın fiyatını göstermek", "Montajın sonunda parçaları saymak", "Kitaplığın rengini seçmek"], "Ön kontrol.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K2 parça listesi"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Kılavuza göz atanlar, dikkatle okuyanlardan daha az sorun yaşamıştır.", "En çok sorunu kılavuzu okumayanlar yaşamıştır.", "En az sorunu kılavuzu dikkatle okuyanlar yaşamıştır.", "Okumayanların sorunu, göz atanlarınkinin iki katıdır."], "9>2.",
  {"B": "18.", "C": "2.", "D": "18=2x9."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["çadır"], "V04", "", "<b>Görseldeki baba ile Can'ın çadırı sorunsuz kurabilmesi için en doğru davranış hangisidir?</b>",
  ["Kılavuz kartındaki basamakları sırasıyla izlemek", "Kılavuzu kenara koyup rastgele denemek", "Önce kazıkları atıp sonra çubukları birleştirmeyi unutmak", "Çadır bezini katlayıp eve dönmek"], "Sıra.",
  {"B": "Hata.", "C": "Hata.", "D": "Kaçış."}, "K4 sıralı izleme"))
S.append(q("O", ["pasta"], "V05", "", "<b>Grafiğe göre kılavuzda en fazla yer kaplayan bölüm ve bunun nedeni hangisi olabilir?</b>",
  ["Kurulum basamakları; kullanıcının cihazı doğru çalıştırması öncelikli olduğu için", "Garanti bilgisi; en önemli bölüm olduğu için", "Sorun giderme; cihaz sürekli bozulduğu için", "Bakım-temizlik; en uzun işlem olduğu için"], "%40.",
  {"B": "%10.", "C": "%15.", "D": "%15."}, "K5 pasta en çok", tur="grafikli"))
S.append(q("Z", ["karışık"], "V06", "", "<b>Masa lambası kurulumunu gösteren karışık kareler doğru sıraya konursa sıralama hangisi olur?</b>",
  ["2 – 3 – 4 – 1", "1 – 2 – 3 – 4", "3 – 2 – 1 – 4", "4 – 2 – 3 – 1"], "Kutu, ampul, fiş, yanma.",
  {"B": "Sonuç başta.", "C": "Yanlış.", "D": "Kutu açılmadan fiş."}, "K6 sıralama"))
S.append(q("K", ["sorun giderme"], "V07", "\"Cihaz açılmıyor (çarpılı ampul) → Olası neden: Fiş takılı değil → Çözüm: Fişi prize takın.\"", "<b>Kılavuzun bu bölümü kullanıcıya hangi konuda yardımcı olur?</b>",
  ["Karşılaştığı bir sorunun nedenini bulup kendi kendine çözmesine", "Cihazın fiyatını öğrenmesine", "Cihazı ilk kez kutudan çıkarmasına", "Cihazın rengini değiştirmesine"], "Sorun giderme.",
  {"B": "Değil.", "C": "Kurulum.", "D": "Değil."}, "K7 sorun giderme"))
S.append(q("O", ["çizgi"], "V08", "", "<b>Grafiğe göre Defne'nin en çok zorlandığı basamak hangisidir ve bu basamak için kılavuza ne eklenebilir?</b>",
  ["3. basamak; daha ayrıntılı açıklama ve görsel eklenebilir", "1. basamak; uyarı işareti eklenebilir", "5. basamak; garanti bilgisi eklenebilir", "4. basamak; parça listesi eklenebilir"], "8 dk.",
  {"B": "2.", "C": "1.", "D": "2."}, "K8 çizgi zorluk", tur="grafikli"))
S.append(q("Z", ["uyarılar"], "V09", "\"Bir saç kurutma makinesinin kılavuzunda şu uyarılar yer alıyor.\"\n\nI. Cihaz banyoda su dolu küvetin yakınında kullanılmamalıdır.\nII. Cihaz çocukların ulaşamayacağı yerde saklanmalıdır.\nIII. Cihaz sobanın hemen üstünde bekletilebilir.", "<b>Görseldeki uyarı kartlarına göre hangi davranışlar doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III ateş çarpısı.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü uyarı"))
S.append(q("K", ["gruplu"], "V10", "", "<b>Grafiğe göre B kılavuzunun A kılavuzundan daha kullanışlı olduğunu gösteren özellikler hangileridir?</b>",
  ["Daha az basamakla, daha çok görsel ve uyarı içermesi", "Daha çok basamak içermesi", "Hiç görsel içermemesi", "Daha az uyarı içermesi"], "8/8/4.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K10 gruplu kılavuz", tur="grafikli"))
S.append(q("O", ["telefon"], "V11", "", "<b>Ekranlardaki kurulum basamaklarına göre parmak izi tanıtılmadan önce hangi işlem yapılmalıdır?</b>",
  ["Kablosuz ağa bağlanmak", "Telefonu kapatmak", "Parmak izini silmek", "Dil seçimini en sona bırakmak"], "2. ekran.",
  {"B": "Değil.", "C": "Değil.", "D": "İlk."}, "K11 ekran sırası"))
S.append(q("Z", ["ilk yardım"], "V12", "", "<b>İlk yardım afişine göre yanık durumunda aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Yanığın üzerine buz koymak", "Yanan bölgeyi musluk altında soğutmak", "Yanığı temiz bir bezle örtmek", "Telefonla yardım çağırmak"], "Çarpılı.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K12 olumsuz basamak"))
S.append(q("K", ["çay makinesi"], "V13", "\"Kılavuzda: 1) Haznenin MAX çizgisine kadar su doldurun. 2) Demliğe çay koyun. 3) Açma düğmesine basın. 4) Su kaynayınca demliği üste yerleştirin.\"", "<b>Nine, kılavuzdaki hangi basamağı atlarsa makine boş çalışarak zarar görebilir?</b>",
  ["1. basamak", "2. basamak", "3. basamak", "4. basamak"], "Su.",
  {"B": "Çay.", "C": "Açma.", "D": "Son."}, "K13 kritik basamak"))
S.append(t("O", ["yönerge"], "\"Kekin yapılışı: Önce yumurtaları şekerle çırpın. Ardından süt ve yağı ekleyin. Daha sonra unu yavaş yavaş katın. Son olarak karışımı yağlanmış kalıba döküp 180 derecede 40 dakika pişirin.\"\n\n<b>Bu yönergede basamaklar arasındaki sırayı gösteren sözcükler hangileridir?</b>",
  ["Önce, ardından, daha sonra, son olarak", "Yumurta, süt, un, kalıp", "Çırpın, ekleyin, katın, pişirin", "180, 40"], "Sıra sözcükleri.",
  {"B": "Malzeme.", "C": "Eylem.", "D": "Sayı."}, "K14 sıra sözcükleri"))
S.append(t("Z", ["olumsuz"], "<b>İyi bir kullanım kılavuzunda aşağıdaki özelliklerden hangisinin bulunması <u>beklenmez</u>?</b>",
  ["Basamakların karışık sırayla verilmesi", "Basamakların numaralandırılması", "Görsellerle desteklenmesi", "Güvenlik uyarılarına yer verilmesi"], "Karışık.",
  {"B": "Beklenir.", "C": "Beklenir.", "D": "Beklenir."}, "K15 olumsuz özellik"))
S.append(t("K", ["hata"], "\"Can, yeni oyun konsolunu kılavuzu okumadan kurmaya çalıştı; kabloları yanlış yerlere taktı ve cihaz açılmadı.\"\n\n<b>Can'ın yaşadığı sorunun temel nedeni hangisidir?</b>",
  ["İşlem basamaklarını kılavuzdan izlemeden rastgele uygulaması", "Konsolun bozuk olması", "Kabloların kısa olması", "Kılavuzun çok uzun olması"], "Okumama.",
  {"B": "Bilinmiyor.", "C": "Yok.", "D": "Yok."}, "K16 hata nedeni"))
S.append(t("O", ["eksik"], "\"Bitki sulama yönergesi: 1) Toprağın kuruluğunu parmağınızla kontrol edin. 2) ... 3) Fazla suyun saksı altından akmasını bekleyin.\"\n\n<b>Yönergedeki boş bırakılan 2. basamak hangisi olmalıdır?</b>",
  ["Toprak kuruysa saksıya yavaş yavaş su dökün.", "Bitkiyi saksıdan çıkarın.", "Yaprakları koparın.", "Saksıyı güneşe koyup bir hafta bekleyin."], "Mantıklı sıra.",
  {"B": "Yanlış.", "C": "Zarar.", "D": "Sıra dışı."}, "K17 eksik basamak"))
S.append(t("Z", ["görsel"], "<b>Kullanım kılavuzlarında basamakların yanına görsel eklenmesinin en önemli yararı hangisidir?</b>",
  ["Yazılı anlatımı somutlaştırarak işlemin daha kolay anlaşılmasını sağlamak", "Kılavuzu daha kalın göstermek", "Okurun yazıyı okumasını engellemek", "Ürünün fiyatını artırmak"], "Somutlaştırma.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K18 görsel yararı"))
S.append(t("K", ["sıralama"], "\"(1) Bilgisayarı kapatın. (2) Kaydet düğmesine basın. (3) Çalışmanızı bitirin. (4) Bilgisayarın fişini çekin.\"\n\n<b>Bu basamakların doğru sırası hangisidir?</b>",
  ["3 – 2 – 1 – 4", "1 – 2 – 3 – 4", "4 – 1 – 3 – 2", "3 – 1 – 2 – 4"], "Bitir, kaydet, kapat, çek.",
  {"B": "Kayıp.", "C": "Önce fiş.", "D": "Kaydetmeden kapatma."}, "K19 basamak sıralama"))
S.append(t("O", ["uzun şıklı"], "<b>Yeni aldığı bir cihazı kılavuzdan yararlanarak kuracak kişinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Önce kılavuzu baştan sona gözden geçirir ve parça listesini kontrol eder; güvenlik uyarılarını okur; basamakları numara sırasıyla, görsellerle karşılaştırarak uygular; sorun çıkarsa sorun giderme bölümüne başvurur.", "Kılavuzu hiç açmadan cihazı çalıştırmaya çalışır.", "Yalnızca son basamağı okur.", "Uyarıları önemsiz görüp atlar."], "Süreç.",
  {"B": "Hata.", "C": "Eksik.", "D": "Tehlike."}, "K20 kılavuz kullanma yolu"))
O = []
O.append(om("K", "V14", [("a", "Kontrol listesindeki dört maddeyi kendi cümlelerinizle yazınız.", "Uygun", 8), ("b", "En önemli bulduğunuz maddeyi gerekçelendiriniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Bisikletin üç parçası için birer bakım basamağı yazınız.", "Zincir yağlama, fren kontrolü, lastik şişirme", 9), ("b", "Kılavuzdaki simgelerin bu basamaklarla ilişkisini yazınız.", "Yağdanlık-zincir, pompa-lastik", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V01", [("a", "Yangın söndürücü kullanım basamaklarını sırayla yazınız.", "Pim, yönelt, bas, gezdir", 8), ("b", "Hortumun neden ateşin dibine yöneltildiğini açıklayınız.", "Kaynağı söndürmek", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V08", [("a", "Defne'nin kurulumu toplam kaç dakikada tamamladığını yazınız.", "16", 5), ("b", "3. basamağın uzun sürmesinin olası iki nedenini yazınız.", "Karmaşık işlem, görsel eksikliği", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Sınıfınızdaki yeni gelen bir öğrenciye \"okul kütüphanesinden kitap ödünç alma\" işlemini anlatan bir kullanım kılavuzu yazınız. Kılavuzunuzda en az beş numaralı basamak, sıra bildiren sözcükler ve en az bir uyarı bulunsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Beş mantıklı basamak (20); sıra sözcükleri (10); uyarı (8); açıklık ve yazım (15).", "Metin yok.",
  puan=53, beklenen="Numaralı basamaklı, uyarılı kılavuz metni.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_35", "Kullanım kılavuzları", S, O, kok)
