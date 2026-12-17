"""8 · T.8.4.9 · Anlatım biçimleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.9"; MET = "Yazılarında anlatım biçimlerini kullanır."; H = "Yazma · anlatım biçimleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Anlatım biçimleri: öyküleyici anlatım (olayları zaman sırasıyla, kişi-yer-zaman unsurlarıyla anlatma; hareket ve eylem öne çıkar), betimleyici anlatım (varlıkları duyulara dayalı ayrıntılarla sözle resmetme), açıklayıcı anlatım (bilgi verme, öğretme; nesnel ve açık dil), tartışmacı anlatım (bir görüşü savunup karşıt görüşü çürütme, kanıtla okuru ikna etme). Yazar amacına uygun biçimi seçer."
q, t = yapici(K, ILKE, "anlatım biçimleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kartlar"], "V01", "", "<b>Karşılıklı konuşma balonlarında tik ve çarpı bulunan kart hangi anlatım biçimini temsil eder?</b>",
  ["Tartışmacı anlatım", "Öyküleyici anlatım", "Betimleyici anlatım", "Açıklayıcı anlatım"], "4. kart.",
  {"B": "Film.", "C": "Göz.", "D": "Ampul."}, "K1 simge-biçim"))
S.append(q("O", ["dağ köyü"], "V02", "", "<b>Görseldeki sahneyi betimleyici anlatımla aktaran cümle hangisidir?</b>",
  ["Kızıl yaprakların döküldüğü ahşap evin bacasından ince bir duman yükseliyor, yolda bir kağnı ağır ağır ilerliyordu.", "Köye vardığımızda önce dedemi aradık, sonra kağnıya bindik.", "Leylekler göçmen kuşlardır ve kışı sıcak ülkelerde geçirir.", "Bence köyde yaşamak şehirde yaşamaktan daha sağlıklıdır."], "Ayrıntı.",
  {"B": "Öyküleme.", "C": "Açıklama.", "D": "Tartışma."}, "K2 betimleme cümlesi"))
S.append(q("Z", ["kedi"], "V03", "", "<b>Panellerdeki olayı öyküleyici anlatımla aktaran bir metinde aşağıdakilerden hangisi öne çıkar?</b>",
  ["Olayların zaman sırasıyla, eylem bildiren sözcüklerle anlatılması", "Kedinin tüy renginin ayrıntılı tasviri", "Kedilerin beslenmesiyle ilgili bilgiler", "Sokak kedilerinin sahiplenilmesi gerektiğine dair kanıtlar"], "Olay akışı.",
  {"B": "Betimleme.", "C": "Açıklama.", "D": "Tartışma."}, "K3 öyküleme özelliği"))
S.append(q("K", ["kürsü"], "V04", "\"Ödev süresi azaltılmalıdır; çünkü araştırmalar, dinlenen öğrencinin daha verimli çalıştığını gösteriyor.\"", "<b>Ali'nin bu sözüne Elif'in tartışmacı anlatıma uygun karşılığı hangisi olur?</b>",
  ["Katılmıyorum; düzenli ödev yapan öğrencilerin sınav başarısının yüzde yirmi arttığını gösteren veriler var.", "Ödev deyince aklıma geçen yılki gezimiz geldi.", "Ödev, okul dışında yapılan çalışmalardır.", "Kürsünün rengi çok güzelmiş."], "Karşı görüş+kanıt.",
  {"B": "Öyküleme.", "C": "Açıklama.", "D": "İlgisiz."}, "K4 karşı görüş"))
S.append(q("O", ["döngü"], "V05", "", "<b>Görseldeki döngüyü anlatan bir metne en uygun anlatım biçimi hangisidir?</b>",
  ["Açıklayıcı anlatım", "Tartışmacı anlatım", "Betimleyici anlatım", "Öyküleyici anlatım ile mizah"], "Bilgi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 amaç-biçim"))
S.append(q("Z", ["market"], "V06", "I. Raflarda rengârenk meyveler diziliydi.\nII. Elif önce reyona gitti, sonra kasaya yöneldi.\nIII. Kasadaki satıcı bıyıklı, orta yaşlı bir adamdı.", "<b>Bu cümlelerden hangileri betimleyici anlatıma örnektir?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II öyküleme.",
  {"B": "Öyküleme.", "C": "II.", "D": "II."}, "K6 öncüllü betimleme"))
S.append(q("K", ["sütun"], "V07", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Açıklayıcı ve tartışmacı anlatım birlikte, öyküleyici anlatımdan fazla tercih edilmiştir.", "En çok öyküleyici anlatım tercih edilmiştir.", "En az tartışmacı anlatım tercih edilmiştir.", "Betimleyici anlatım açıklayıcıdan 5 puan fazladır."], "35<40.",
  {"B": "40.", "C": "15.", "D": "25-20."}, "K7 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["duyu kartları"], "V08", "\"Fırından yeni çıkmış ekmeğin kokusu bütün sokağı sarmıştı.\"", "<b>Bu cümle duyu kartlarından hangisinin altındaki kutuya yazılmalıdır?</b>",
  ["Burun", "Göz", "El", "Dil"], "Koku.",
  {"B": "Görme.", "C": "Dokunma.", "D": "Tatma."}, "K8 duyu eşleme"))
S.append(q("Z", ["sahil"], "V09", "", "<b>Görseli betimleyen bir paragrafa en uygun giriş cümlesi hangisidir?</b>",
  ["Pembe ve şeftali renklerine boyanan gökyüzünde güneş, denize yavaşça gömülüyordu.", "Deniz suyu tuzludur.", "Sahile gitmeliyiz, çünkü deniz havası sağlıklıdır.", "Önce eve döndük, sonra yemek yedik."], "Sözle resim.",
  {"B": "Açıklama.", "C": "Tartışma.", "D": "Öyküleme."}, "K9 betimleme girişi"))
S.append(q("K", ["cam"], "V10", "", "<b>Panellerdeki olayı anlatan öyküleyici metnin düğüm bölümüne hangisi yazılmalıdır?</b>",
  ["Can'ın vurduğu top pencereye çarpıp camı çatlattı.", "Can bahçede top oynuyordu.", "Can, dedesinden özür diledi.", "Camlar kumdan yapılır."], "Sorun.",
  {"B": "Serim.", "C": "Çözüm.", "D": "Bilgi."}, "K10 öykü düğümü"))
S.append(q("O", ["pasta"], "V11", "", "<b>Grafiğe göre bu kitap için hangisi söylenebilir?</b>",
  ["Sayfaların büyük bölümünde olaylar anlatılmış, ikinci sırada betimlemelere yer verilmiştir.", "Kitap çoğunlukla bilgi vermektedir.", "Kitapta tartışmacı anlatım baskındır.", "Betimleme hiç kullanılmamıştır."], "%55, %30.",
  {"B": "%10.", "C": "%5.", "D": "%30."}, "K11 pasta", tur="grafikli"))
S.append(q("Z", ["yorumlar"], "V12", "", "<b>Köşe yazısının altındaki tik ve çarpılı yorum kartları metnin hangi özelliğini gösterir?</b>",
  ["Yazının, okurları farklı görüşlere yönelten tartışmacı bir konu işlediğini", "Yazının bir masal olduğunu", "Yazının yalnızca betimleme içerdiğini", "Yazının bir kullanım kılavuzu olduğunu"], "Karşıt görüş.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K12 okur tepkisi"))
S.append(q("K", ["kanıt"], "V13", "", "<b>Grafikten tartışmacı yazı yazacak bir öğrenci için çıkarılabilecek en uygun sonuç hangisidir?</b>",
  ["Görüşünü destekleyen kanıt sayısını artırmak okuru ikna etmeyi kolaylaştırır.", "Kanıt kullanmak ikna oranını düşürür.", "Tek kanıt, üç kanıttan daha etkilidir.", "Kanıt sayısı ikna oranını etkilemez."], "20→80.",
  {"B": "Ters.", "C": "45<80.", "D": "Etkiler."}, "K13 kanıt-ikna", tur="grafikli"))
S.append(t("O", ["açıklayıcı"], "<b>Açıklayıcı anlatıma örnek olan cümle hangisidir?</b>",
  ["Fotosentez, bitkilerin güneş ışığını kullanarak besin ürettiği süreçtir.", "Güneş, mor dağların ardından altın bir top gibi yükseldi.", "Sabah erkenden kalktım, kahvaltımı yapıp yola çıktım.", "Bence herkes ağaç dikmeli; çünkü ağaçlar geleceğimizdir."], "Bilgi.",
  {"B": "Betimleme.", "C": "Öyküleme.", "D": "Tartışma."}, "K14 açıklayıcı tanıma"))
S.append(t("Z", ["dönüştürme"], "\"Bahçemizde bir elma ağacı var.\"\n\n<b>Bu cümlenin betimleyici anlatıma dönüştürülmüş biçimi hangisidir?</b>",
  ["Bahçemizde, dalları kırmızı elmalarla yüklü, gövdesi yosun tutmuş yaşlı bir elma ağacı var.", "Elma ağacı Gül'ler ailesindendir.", "Elma ağacını geçen yıl dedemle diktik.", "Herkes bahçesine elma ağacı dikmelidir."], "Ayrıntı.",
  {"B": "Açıklama.", "C": "Öyküleme.", "D": "Tartışma."}, "K15 betimlemeye dönüştürme"))
S.append(t("K", ["olumsuz"], "<b>Tartışmacı anlatımla yazılan bir metinde aşağıdakilerden hangisi <u>bulunmaz</u>?</b>",
  ["Görüşü desteklemeyen, kanıtsız ve hayalî olayların art arda sıralanması", "Savunulan görüş", "Karşıt görüşe yanıt", "Kanıt ve örnekler"], "Öyküleme.",
  {"B": "Bulunur.", "C": "Bulunur.", "D": "Bulunur."}, "K16 olumsuz tartışmacı"))
S.append(t("O", ["paragraf biçimi"], "\"Ayşe kapıyı açtı ve koridora çıktı. Merdivenlerden koşarak indi, bahçedeki arkadaşlarına katıldı. Birlikte okula doğru yürümeye başladılar.\"\n\n<b>Bu paragrafta ağırlıklı olarak kullanılan anlatım biçimi hangisidir?</b>",
  ["Öyküleyici anlatım", "Betimleyici anlatım", "Açıklayıcı anlatım", "Tartışmacı anlatım"], "Eylemler.",
  {"B": "Ayrıntı yok.", "C": "Bilgi yok.", "D": "Görüş yok."}, "K17 baskın biçim"))
S.append(t("Z", ["amaç"], "<b>Bir yazar, okurlarını plastik poşet kullanmamaya ikna etmek istiyorsa hangi anlatım biçimini ağırlıklı kullanmalıdır?</b>",
  ["Tartışmacı anlatım", "Öyküleyici anlatım", "Betimleyici anlatım", "Yalnızca diyalog"], "İkna.",
  {"B": "Olay.", "C": "Resim.", "D": "Değil."}, "K18 amaca uygun biçim"))
S.append(t("K", ["bisiklet"], "<b>Bir bisikletin parçalarını ve işlevlerini anlatan kılavuz metni hangi anlatım biçimine en uygundur?</b>",
  ["Açıklayıcı anlatım", "Tartışmacı anlatım", "Öyküleyici anlatım", "Mizahi anlatım"], "Bilgi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 kılavuz-biçim"))
S.append(t("O", ["uzun şıklı"], "<b>Anlatım biçimlerini yazılarında etkili kullanan bir öğrencinin tutumu hangisidir?</b>",
  ["Yazma amacını belirler; olay anlatırken öyküleyici, varlıkları sözle resmederken duyulara dayalı betimleyici, bilgi verirken açık ve nesnel açıklayıcı, okuru ikna ederken kanıta dayalı tartışmacı anlatımı seçer; gerektiğinde bunları metin içinde uyumla birleştirir.", "Her yazıda yalnızca öyküleyici anlatımı kullanır.", "Bilgilendirici metinde hayalî betimlemeler yapar.", "Tartışmacı yazıda kanıt kullanmaz."], "Bütüncül.",
  {"B": "Tek.", "C": "Uyumsuz.", "D": "Eksik."}, "K20 biçim seçimi"))
O = []
O.append(om("K", "V14", [("a", "Zeynep'in defterine yazabileceği betimleyici iki cümle yazınız.", "Uygun", 8), ("b", "Ressam ile Zeynep'in yaptığı işin benzerliğini açıklayınız.", "İkisi de resmeder; biri boyayla, diğeri sözle", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Dört etiket kutusuna parça adlarını yazınız.", "Tekerlek, gidon, sele, pedal", 4), ("b", "İki parçanın işlevini açıklayıcı anlatımla yazınız.", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V10", [("a", "Panellerdeki olayı öyküleyici anlatımla dört cümleyle anlatınız.", "Uygun", 9), ("b", "Kullandığınız zaman bildiren iki sözcüğü yazınız.", "Önce, sonra vb.", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V13", [("a", "Kanıtsız ve üç kanıtlı metinlerin ikna oranlarını yazınız.", "20 ve 80", 5), ("b", "Bu farkın nedenini açıklayınız.", "Kanıt, görüşü güçlendirir", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okul bahçeleri yeşil alana dönüştürülmeli mi?\" sorusu üzerine bir yazı yazınız. Girişte bahçenizi betimleyiniz; gelişmede görüşünüzü en az iki kanıtla savunup karşıt bir görüşe yanıt veriniz; sonuçta görüşünüzü özetleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Betimleyici giriş (12); görüş ve iki kanıt (16); karşıt görüşe yanıt (10); yazım ve akıcılık (15).", "Metin yok.",
  puan=53, beklenen="Betimleme ve tartışmacı anlatımı birleştiren yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_9", "Anlatım biçimleri", S, O, kok)
