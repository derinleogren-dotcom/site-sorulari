"""T.D.5.3 · Dinleyeceğinin/izleyeceğinin içeriğine yönelik tahminde bulunabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.3"; MET = "Dinleyeceğinin/izleyeceğinin içeriğine yönelik tahminde bulunabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · dinleme/izleme öncesi tahmin"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.3/"
ETIKETLI = {}
TARIF = {
 "V01": "Televizyonda başlamamış video: Ay yüzeyinde fırlatılan roket, astronot, gökyüzünde gezegen; ortada oynat simgesi.",
 "V02": "Tablette çizgi film karesi: kırmızı ahır, saman balyaları, çit; çimende kedi ve köpek; yerde devrilmiş kap.",
 "V03": "Radyo stüdyosu: karşılıklı oturan iki kişi, biri beyaz önlüklü bilim insanı; masada mikrofonlar ve teleskop maketi; yayın lambası yanıyor.",
 "V04": "Kız kulaklık takmış; telefonda gece ormanı ve ay olan sesli kitap kapağı.",
 "V05": "Dört video küçük resmi: sol üst denizde yüzen şişeler; sağ üst buharı tüten tencere; sol alt futbol sahası ve top; sağ alt renkli sütunlar.",
 "V06": "Kapalı kırmızı perdenin önünde taç ve tahta kılıç; seyirci çocuklar arkadan.",
 "V07": "Televizyonda yarıda durdurulmuş video: evde anne ile çocuk, yerde deprem çantası, su şişesi, el feneri ve ilk yardım kutusu.",
 "G01": "Sütun grafik: 5-D sınıfının bir belgeselin konusunu tahmin ederken en çok yararlandığı ipucu: başlık 11, görsel 7, ön bilgi 4, müzik 2.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D3_G01.png", ["Başlık", "Görsel", "Ön bilgi", "Müzik"], [11, 7, 4, 2], "Konuyu tahmin ederken en çok yararlanılan ipucu", 13, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-D sınıfındaki 24 öğrenciye, bir belgeseli izlemeden önce konusunu tahmin ederken en çok hangi ipucundan yararlandıkları soruldu. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "tahmin"], "resim", R + "Ozan, henüz başlatmadığı bir belgeselin açılış karesine bakıyor.\n\n<b>Ozan'ın bu kareye bakarak yapabileceği en uygun tahmin hangisidir?</b>",
  ["Belgeselde uzay yolculuğu ve astronotların çalışmaları anlatılacaktır.", "Belgeselde deniz canlıları tanıtılacaktır.", "Belgeselde bir futbol maçı gösterilecektir.", "Belgeselde yemek tarifleri verilecektir."], "A", "Tahmin, izlemeden önce görseldeki ipuçlarına dayanılarak yapılır.", "Karede roket, astronot, gezegen ve Ay yüzeyi vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: karede deniz yoktur.", "C": "Grafik okuma hatası: karede maç yoktur.", "D": "Grafik okuma hatası: karede yemek yoktur."}, beceri="görselden tahmin", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "başlık"], "resim", R + "<b>Bu belgeselin adı aşağıdakilerden hangisi olabilir?</b>",
  ["Yıldızlara Yolculuk", "Okyanusun Derinlikleri", "Çiftlikte Bir Gün", "Ormanın Sessiz Sakinleri"], "A", "Başlık ile görsel arasındaki ilişki tahmine yardım eder.", "Roket ve astronot, uzaya yolculuğu düşündürür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: deniz konusudur.", "C": "Doğru ama ilgisiz: çiftlik konusudur.", "D": "Doğru ama ilgisiz: orman konusudur."}, beceri="başlık-görsel ilişkisi", mantik="K5 başlık", **V("V01")))
S.append(Q("K", ["görselli", "metin", "yer"], "resim", R + "Elif'in izleyeceği çizgi filmin ilk karesi resimde görülmektedir.\n\n<b>Bu kareye göre çizgi filmin geçtiği yer en çok hangisi olabilir?</b>",
  ["Bir çiftlik", "Bir şehir merkezi", "Bir okul bahçesi", "Bir orman kampı"], "A", "Görseldeki mekân ipuçları, olayın geçeceği yeri tahmin ettirir.", "Kırmızı ahır, saman balyaları ve çit çiftliği gösterir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: binalar yoktur.", "C": "Grafik okuma hatası: okul yoktur.", "D": "Grafik okuma hatası: çadır ve orman yoktur."}, beceri="mekân tahmini", mantik="K4 çıkarım", **V("V02")))
S.append(Q("O", ["görselli", "metin", "kişiler"], "resim", R + "<b>Elif bu kareye bakarak çizgi filmin kahramanlarıyla ilgili hangi tahmini yapabilir?</b>",
  ["Çizgi filmin kahramanları bir kedi ile bir köpektir.", "Çizgi filmin kahramanı bir astronottur.", "Çizgi filmde hiç hayvan yoktur.", "Çizgi filmin kahramanları iki çocuktur."], "A", "Karede öne çıkan varlıklar, olası kahramanları gösterir.", "Karenin önünde bir kedi ve bir köpek vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: astronot yoktur.", "C": "Ters ilişki: iki hayvan vardır.", "D": "Grafik okuma hatası: çocuk yoktur."}, beceri="kişi tahmini", mantik="K6 kişi", **V("V02")))
S.append(Q("K", ["görselli", "metin", "ipucu"], "resim", R + "Radyo stüdyosunda yayın başlamak üzeredir.\n\n<b>Stüdyodaki ipuçlarına göre programın konusu en çok hangisi olabilir?</b>",
  ["Gökyüzü ve yıldızlar", "Futbol maçları", "Yemek tarifleri", "Müzik aletleri"], "A", "Konuk ve ortamdaki nesneler, programın konusunu tahmin ettirir.", "Konuk beyaz önlüklü bir bilim insanıdır; masada teleskop maketi vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="ipucundan tahmin", mantik="K4b ipucu", **V("V03")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Programın konusunu tahmin etmek için aşağıdaki ipuçlarından hangisi <u>işe yaramaz</u>?</b>",
  ["Sandalyelerin rengi", "Masadaki teleskop maketi", "Konuğun beyaz önlüğü", "Programın adı"], "A", "Tahminde içerikle ilişkili ipuçları kullanılır.", "Sandalye rengi programın içeriği hakkında bilgi vermez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuyu gösterir.", "C": "Ters ilişki: konuğun mesleğini gösterir.", "D": "Ters ilişki: en güçlü ipuçlarından biridir."}, beceri="ipucu ayırt etme", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "metin", "tür"], "resim", R + "Defne, dinlemeye başlamadan önce sesli kitabın kapağına bakıyor.\n\n<b>Kapağa göre Defne'nin dinleyeceği öyküyle ilgili en uygun tahmin hangisidir?</b>",
  ["Öykü, gece ormanda geçen gizemli bir macera olabilir.", "Öykü, bir futbol takımının başarısını anlatır.", "Öykü, kalabalık bir şehirde gündüz geçer.", "Öykü, denizde yaşayan balıkları tanıtır."], "A", "Kapaktaki zaman ve mekân ipuçları tahmine yön verir.", "Kapakta karanlık orman ve ay vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kapakta spor yoktur.", "C": "Ters ilişki: gece ve orman vardır.", "D": "Grafik okuma hatası: deniz yoktur."}, beceri="kapaktan tahmin", mantik="K13 tahmin", **V("V04")))
S.append(Q("O", ["görselli", "metin", "seçim"], "resim", R + "Selin, \"Deniz kirliliği\" konulu ödevi için bir video izleyecek.\n\n<b>Küçük resimlere göre Selin'in izlemesi gereken video hangisidir?</b>",
  ["Sol üstteki, denizde yüzen şişelerin olduğu video", "Sağ üstteki, tencerenin olduğu video", "Sol alttaki, futbol sahasının olduğu video", "Sağ alttaki, renkli sütunların olduğu video"], "A", "Küçük resim, videonun içeriğini tahmin etmeyi sağlar.", "Denizde yüzen şişeler deniz kirliliğini düşündürür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: yemek konusudur.", "C": "Doğru ama ilgisiz: spor konusudur.", "D": "Doğru ama ilgisiz: deniz kirliliğini göstermez."}, beceri="küçük resimden tahmin", mantik="K8 durum", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", R + "Videoların başlıkları karışık verilmiştir:\nI. Annemin Mercimek Çorbası\nII. Maç Günü Heyecanı\nIII. Mavi Denizler Ağlıyor\n\n<b>Başlıklar ile küçük resimlerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: sağ üst · II: sol alt · III: sol üst", "I: sol üst · II: sol alt · III: sağ üst", "I: sağ üst · II: sağ alt · III: sol üst", "I: sol alt · II: sağ üst · III: sol üst"], "A", "Başlıktaki anahtar sözcük, küçük resimdeki görüntüyle eşleştirilir.", "Çorba: tencere (sağ üst); maç: futbol sahası (sol alt); deniz: şişeli deniz (sol üst).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile III karışmıştır.", "C": "Karıştırılan kavram: II yanlış eşleşmiştir.", "D": "Karıştırılan kavram: I ile II karışmıştır."}, beceri="başlık-görsel eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "metin", "ipucu birleştirme"], "resim", R + "Okul tiyatrosunda perde henüz açılmamıştır.\n\n<b>Perdenin önündeki nesnelere bakarak oyunla ilgili hangi tahmin yapılabilir?</b>",
  ["Oyunda bir kral ya da şövalyenin yer aldığı bir masal anlatılabilir.", "Oyun bir uzay yolculuğunu anlatır.", "Oyun bir yemek yarışmasıdır.", "Oyunda hiç kostüm kullanılmayacaktır."], "A", "Birden çok ipucu birleştirilerek tahmin yapılır.", "Taç ve tahta kılıç; kral, şövalye ve masal dünyasını düşündürür.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: uzay ipucu yoktur.", "C": "Grafik okuma hatası: yemek ipucu yoktur.", "D": "Ters ilişki: taç ve kılıç kostüm parçasıdır."}, beceri="ipucu birleştirme", mantik="K4d birleştirme", **V("V06")))
S.append(Q("O", ["görselli", "metin", "sonraki bölüm"], "resim", R + "Can, ailesiyle izlediği videoyu yarıda durdurdu.\n\n<b>Videonun devamında en çok hangisinin anlatılması beklenir?</b>",
  ["Deprem çantasına konulması gereken diğer malzemeler", "Bir futbol maçının sonucu", "Bir kekin nasıl yapıldığı", "Bir hayvanat bahçesi gezisi"], "A", "Yarıda kalan içeriğin devamı, o ana kadar görülenlere dayanarak tahmin edilir.", "Videoda aile deprem çantası hazırlıyor; yerde su, el feneri ve ilk yardım kutusu var.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: konu dışıdır.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="devamını tahmin", mantik="K13b devam", **V("V07")))
S.append(Q("K", ["görselli", "metin", "amaç"], "resim", R + "<b>Durdurulan videonun amacı en çok hangisi olabilir?</b>",
  ["İzleyicileri depreme karşı hazırlıklı olmaya yönlendirmek", "İzleyicileri bir yolculuğa davet etmek", "Yeni bir oyuncağı tanıtmak", "Bir şarkıyı öğretmek"], "A", "İçerikteki ipuçları, metnin amacını tahmin ettirir.", "Deprem çantası ve ilk yardım kutusu, afete hazırlığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="amaç tahmini", mantik="K4c amaç", **V("V07")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin en çok yararlandığı ipucu hangisidir?</b>",
  ["Başlık", "Görsel", "Ön bilgi", "Müzik"], "A", "En yüksek sütun en çok tercihi gösterir.", "Başlık 11 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 7'dir.", "C": "Grafik okuma hatası: 4'tür.", "D": "Grafik okuma hatası: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Görselden ve ön bilgiden yararlanan öğrencilerin toplamı, başlıktan yararlananlardan kaç fazladır?</b>",
  ["0", "3", "4", "7"], "A", "Önce toplam bulunur, sonra karşılaştırılır.", "7 + 4 = 11; 11 − 11 = 0, yani eşittir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: işlem hatası.", "C": "Karıştırılan kavram: başlık-görsel farkıdır.", "D": "Eksik adım: yalnızca başlık-ön bilgi farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Öğrencilerin yarısından azı başlıktan yararlanmıştır.\nII. Görselden yararlananlar, müzikten yararlananların üç katından fazladır.\nIII. Ön bilgiden yararlananlar, görselden yararlananlardan fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "11 < 12 (I doğru). 7 > 6 (II doğru). 4 < 7 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıfta \"Kayıp Anahtarın Peşinde\" adlı bir radyo tiyatrosu dinlenecek. Öğretmen, dinlemeden önce öğrencilerden başlığa bakarak tahminde bulunmalarını istedi.\n\n<b>Aşağıdaki tahminlerden hangisi başlıktaki ipuçlarına en iyi dayanmaktadır?</b>",
  ["\"Bir anahtar kaybolmuş; kahramanlar onu bulmak için ipuçlarını izleyerek bir arayışa çıkacaklar.\"", "\"Tiyatroda bir futbol takımının şampiyon olması anlatılacak; çünkü radyo tiyatroları heyecanlıdır.\"", "\"Tiyatroda yağmurlu bir günde evde kalan çocukların resim yapması anlatılacak.\"", "\"Tiyatroda hiç olay yaşanmayacak, yalnızca müzik çalınacak.\""], "A", "Tahmin, başlıktaki anahtar sözcüklere dayandırılır.", "\"Kayıp anahtar\" ve \"peşinde\" sözcükleri bir arayışı düşündürür.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: başlıkla ilişkisi yoktur.", "C": "Eksik adım: başlıkla ilişkisi yoktur.", "D": "Ters ilişki: tiyatroda olay olur."}, beceri="başlıktan tahmin", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "dayanaksız tahmin"], "metin", "\"Kutup Ayılarının Zor Yaşamı\" adlı belgeseli izlemeden önce dört öğrenci tahminde bulundu:\n\nEge: Buzların erimesi ayıları zorlayabilir.\nNil: Ayıların karlı ortamda nasıl avlandığı anlatılabilir.\nBerk: Çölde yaşayan develerin su bulması anlatılacak.\nAda: Yavru ayıların soğuktan nasıl korunduğu gösterilebilir.\n\n<b>Hangi öğrencinin tahmini başlıkla <u>desteklenmez</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Tahmin, başlıktaki ipuçlarıyla tutarlı olmalıdır.", "Başlık kutup ayılarından söz eder; çöl ve develer ilgisizdir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kutupla ilgilidir.", "C": "Ters ilişki: ayılarla ilgilidir.", "D": "Ters ilişki: ayılarla ilgilidir."}, beceri="dayanaksız tahmin", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Ece, bir sesli kitabı dinlerken tahmin stratejisini kullanacak; adımlar karışık verilmiştir:\n1. Dinlerken tahmininin doğru olup olmadığını kontrol eder.\n2. Kitabın adına ve kapağına bakar.\n3. Gerekirse tahminini dinlediklerine göre düzeltir.\n4. İçerikle ilgili bir tahminde bulunur.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 4 - 1 - 3", "4 - 2 - 1 - 3", "2 - 1 - 4 - 3", "2 - 4 - 3 - 1"], "A", "İpuçlarına bakma, tahmin, kontrol ve düzeltme sırası izlenir.", "Ad ve kapak (2), tahmin (4), kontrol (1), düzeltme (3).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce ipuçlarına bakılır.", "C": "Eksik adım: kontrol, tahminden sonra yapılır.", "D": "Ters ilişki: düzeltme kontrolden sonra olur."}, beceri="tahmin süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Videoyu izlemeden önce yaptığım tahmin tutmadıysa izlemem boşa gitmiş demektir.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Tahminim tutmadıysa izlediklerime göre tahminimi düzeltir, yeni bilgiler öğrenirim.\"", "\"Tahminim tutmadıysa videoyu hemen kapatırım.\"", "\"Tahmin yapmak gereksizdir, hiç yapmam.\"", "\"Tahminim her zaman doğru çıkmalıdır.\""], "A", "Tahmin, dinleme/izleme sırasında kontrol edilip düzeltilebilir.", "Tutmayan tahmin bir başarısızlık değil, düzeltme fırsatıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: izlemeyi bırakmaktır.", "C": "Aşırı genelleme: tahmin dinlemeye yardım eder.", "D": "Aşırı genelleme: tahmin yanlış çıkabilir."}, beceri="tahmini düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Tahmin, dinlemeden önce başlık ve görsellerden yararlanılarak yapılabilir.\nII. Tahmin, dinleme bittikten sonra yapılır.\nIII. Yapılan tahmin dinlerken kontrol edilip gerekirse düzeltilir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Tahmin, dinleme öncesinde yapılır ve dinlerken kontrol edilir.", "I ve III doğrudur; II yanlıştır çünkü tahmin dinlemeden önce yapılır.", "Doğru olanlar I ve III'tür.",
  {"B": "Eksik adım: III de doğrudur.", "C": "Karıştırılan kavram: II yanlıştır.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="tahmin bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", R + "Ozan'ın izleyeceği belgeselin açılış karesinde roket, astronot ve gezegen görülmektedir.",
  [("a", "Belgeselin konusuyla ilgili bir tahmin yazınız ve dayandığınız iki ipucunu belirtiniz.", "Uzay yolculuğu; roket, astronot (gezegen, Ay yüzeyi)", 6),
   ("b", "Belgesel için bir başlık öneriniz.", "Örnek: Yıldızlara Yolculuk / Uzayda Bir Gün", 6)],
  "a ve b doğru: 12 puan.", "a'da tahmin 2, her ipucu 2; b'de konuya uygun başlık 6 puan.", "Tahmin yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + "Okul tiyatrosunda perde kapalıdır; perdenin önünde taç ve tahta kılıç vardır.",
  [("a", "Oyunun konusu ve kişileriyle ilgili bir tahmin yazınız.", "Bir kralın/şövalyenin yer aldığı masal; kahramanlar kral, prenses, şövalye olabilir.", 6),
   ("b", "Perde açıldıktan sonra tahmininizi nasıl kontrol edeceğinizi yazınız.", "Oyunu izlerken kişileri ve olayları tahminimle karşılaştırırım; farklıysa düzeltirim.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de karşılaştırma 3, düzeltme 3 puan.", "Tahmin yapılamamış.", **W("V06")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az yararlanılan ipucunu sayılarıyla yazınız.", "En çok: başlık (11) · En az: müzik (2)", 6),
   ("b", "Başlığın tahmin için neden en çok kullanılan ipucu olabileceğini açıklayınız.", "Başlık, içeriğin konusunu kısaca ve doğrudan bildirir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Can, ailesiyle izlediği deprem hazırlığı videosunu yarıda durdurdu.",
  [("a", "Videonun devamında ne anlatılabileceğini tahmin ederek yazınız.", "Çantaya konacak diğer malzemeler, deprem anında yapılacaklar, toplanma alanı.", 5),
   ("b", "Tahmininizi resimdeki hangi ipuçlarına dayandırdığınızı yazınız.", "Deprem çantası, su şişesi, el feneri, ilk yardım kutusu", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de en az iki ipucu 6 puan.", "Tahmin yapılamamış.", **W("V07")))
O.append(M("Z", "metin", "Okulunuzda \"Gizemli Mağaradaki Ses\" adlı bir radyo tiyatrosu dinlenecek. Dinlemeden önce yaptığınız tahminleri anlatan, en az 8 cümlelik bir yazı yazınız. Yazınızda başlıktaki ipuçlarına dayanarak olayın nerede geçeceğini, kişilerin kimler olabileceğini ve olayın nasıl gelişebileceğini tahmin ediniz. Dinlerken tahminlerinizi nasıl kontrol edeceğinizi ve tutmayan bir tahmini nasıl düzelteceğinizi de belirtiniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; başlıktaki ipuçlarını belirtme 8; yer tahmini 6; kişi tahmini 6; olay tahmini 10; kontrol yolu 6; düzeltme 6; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="\"Gizemli\", \"mağara\" ve \"ses\" sözcüklerine dayanarak mağarada geçen, merak uyandırıcı bir olay, kişiler ve gelişme tahmin eden; dinlerken tahminlerini karşılaştırıp gerektiğinde düzelteceğini belirten, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D3", "Dinleme/İzleme Öncesi Tahmin", S, O, kok)
