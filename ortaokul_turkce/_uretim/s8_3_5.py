"""8 · T.8.3.5 · Bağlamdan kelime anlamı tahmini."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.5"; MET = "Bağlamdan yararlanarak bilmediği kelime ve kelime gruplarının anlamını tahmin eder."; H = "1. Tema · bağlamdan anlam tahmini"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Bilinmeyen bir kelimenin anlamı; cümlenin geri kalanı, çevresindeki ipuçları (tanım, örnek, karşıtlık, benzetme, sonuç) ve durum bağlamı kullanılarak tahmin edilir; tahmin cümleye yerleştirilerek sınanır."
q, t = yapici(K, ILKE, "bağlamdan anlam tahmini", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["seyyar"], "V01", "\"Seyyar satıcı, simit arabasıyla sokak sokak dolaşarak simitlerini satıyordu.\"", "<b>Görsel ve cümle birlikte düşünüldüğünde \"seyyar\" kelimesinin anlamı hangisidir?</b>",
  ["Bir yerde durmayıp gezerek iş yapan", "Dükkânı çok büyük olan", "Yalnızca sabah çalışan", "Fiyatı yüksek tutan"], "Sokak sokak dolaşmak.",
  {"B": "Dükkân yok.", "C": "İpucu yok.", "D": "İpucu yok."}, "K1 seyyar görsel"))
S.append(q("O", ["kervansaray"], "V02", "\"Uzun yoldan gelen tüccarlar, yüklerini indirip geceyi kervansarayda geçirdi.\"", "<b>\"Kervansaray\" kelimesinin anlamını tahmin etmeye yarayan bağlam ipucu hangisidir?</b>",
  ["Tüccarların yüklerini indirip orada geceyi geçirmesi", "Avluda bir çeşmenin bulunması", "Dedenin konuşuyor olması", "Kapının taştan yapılması"], "Konaklama.",
  {"B": "Yan ayrıntı.", "C": "İlgisiz.", "D": "Yan ayrıntı."}, "K2 ipucunu bulma"))
S.append(q("Z", ["telgraf"], "V03", "\"Memur tuşa kısa ve uzun aralıklarla basarak haberi uzak şehre telgrafla iletti.\"", "<b>Bu cümleye göre \"telgraf\" ile ilgili hangisi çıkarılabilir?</b>",
  ["Uzak yerlere işaretlerle hızlı haber ileten bir araçtır.", "Mektupları elle taşıyan bir ulaktır.", "Saatleri ayarlayan bir alettir.", "Askerlerin kullandığı bir silahtır."], "Tuş, uzak şehre iletme.",
  {"B": "Tuş var.", "C": "Saat duvarda.", "D": "İlgisiz."}, "K20 telgraf çıkarım"))
S.append(q("K", ["çözelti"], "V04", "\"Bilimci, tuzu suda eritip elde ettiği renkli çözeltiyi damlalıkla karıştırdı.\"", "<b>\"Çözelti\" kelimesinin anlamı hangisidir?</b>",
  ["Bir maddenin başka bir maddede erimesiyle oluşan karışım", "Bir sorunun cevabı", "Cam bir laboratuvar kabı", "Koruyucu bir gözlük"], "Eritip elde etmek.",
  {"B": "Çok anlamlılık tuzağı.", "C": "Kap.", "D": "Gözlük."}, "K4 terim çözelti"))
S.append(q("O", ["terazi"], "V05", "\"Esnaf, domatesleri teraziye koyup tarttıktan sonra nineye <i>dara</i>yı düşmeyi unutmadığını söyledi.\"", "<b>Görseldeki tartma işi dikkate alındığında \"dara\" kelimesinin anlamı en uygun biçimde hangisidir?</b>",
  ["Tartılan malın kabının ağırlığı", "Malın satış fiyatı", "Tezgâhtaki fiyat kartı", "Pazarın kurulduğu gün"], "Tartıdan düşülen.",
  {"B": "Tartı ile düşülmez.", "C": "Kart.", "D": "İlgisiz."}, "K5 dara"))
S.append(q("Z", ["kök"], "V06", "\"Fidenin kökleri toprağın derinlerine dallanmıştı. Bu sorunun kökü de yıllar öncesine dayanıyordu.\"", "<b>\"Kök\" kelimesinin iki cümledeki anlamlarıyla ilgili hangisi doğrudur?</b>",
  ["Birincide bitkinin toprak altındaki bölümü, ikincide bir şeyin temeli ve başlangıcıdır.", "İki cümlede de bitkinin toprak altındaki bölümüdür.", "Birincide başlangıç, ikincide bitki bölümüdür.", "İki cümlede de bir şeyin temeli anlamındadır."], "Gerçek/mecaz.",
  {"B": "İkinci mecaz.", "C": "Ters.", "D": "Birinci gerçek."}, "K6 kök iki anlam"))
S.append(q("K", ["rasathane"], "V07", "\"Gece rasathanenin kubbesi açıldı ve teleskop yıldızlara çevrildi.\"", "<b>\"Rasathane\" kelimesinin anlamı hangisidir?</b>",
  ["Gök cisimlerinin gözlendiği yapı", "Gemilere yol gösteren kule", "Yıldız resimlerinin sergilendiği müze", "Hava durumunu duyuran radyo"], "Teleskop, yıldız.",
  {"B": "Fener.", "C": "Sergi değil.", "D": "İlgisiz."}, "K7 rasathane"))
S.append(q("O", ["fener"], "V08", "\"Fenerin ışığı, karanlıkta yolunu şaşıran gemilere <i>kılavuzluk</i> ediyordu.\"", "<b>\"Kılavuzluk etmek\" kelime grubunun bu cümledeki anlamı hangisidir?</b>",
  ["Yol göstermek", "Engel olmak", "Korkutmak", "Hız kazandırmak"], "Yön bulma.",
  {"B": "Ters.", "C": "İlgisiz.", "D": "İlgisiz."}, "K8 kelime grubu kılavuzluk"))
S.append(q("Z", ["öncüllü"], "V09", "\"Nine, <i>çözgü</i> iplerinin arasından renkli <i>atkı</i> iplerini geçirerek kilimi dokuyordu.\"\n\nI. Çözgü, tezgâhta gergin duran iplerdir.\nII. Atkı, bu iplerin arasından geçirilen iplerdir.\nIII. Atkı, kilimi asmaya yarayan çividir.", "<b>Bağlama göre yapılan tahminlerden hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III ip değil.",
  {"B": "II de doğru.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü iki terim"))
S.append(q("K", ["çini"], "V10", "\"Usta, beyaz tabaklara fırçayla desen çizdi; tabaklar fırından çıkınca rafa dizilen çiniler pırıl pırıl parladı.\"", "<b>Bu bağlama göre \"çini\" kelimesinin anlamı hangisidir?</b>",
  ["Desenli ve fırında pişirilmiş seramik eşya", "Ahşaptan oyulmuş tabak", "Fırça yapımında kullanılan kıl", "Rafları süsleyen kumaş"], "Fırın, desen.",
  {"B": "Fırın yok.", "C": "Fırça değil.", "D": "Kumaş değil."}, "K10 çini"))
S.append(q("O", ["pergel"], "V11", "\"Zeynep pergelin sivri ucunu kâğıda sabitleyip diğer kolunu döndürerek iç içe daireler çizdi.\"", "<b>Bağlamdaki hangi ifade \"pergel\"in işlevini açıklar?</b>",
  ["Sivri ucu sabitleyip diğer kolu döndürerek daire çizmesi", "Kâğıdın sıranın üstünde olması", "Yanında cetvel bulunması", "Ali'nin onu izlemesi"], "İşlev cümlesi.",
  {"B": "Yan.", "C": "Yan.", "D": "Yan."}, "K11 işlev ipucu"))
S.append(q("Z", ["arıcı"], "V12", "\"Arıcı, yüzünü tülle örtüp kovandan petekle dolu <i>çıtayı</i> çıkardı.\"", "<b>Görsel ve bağlam dikkate alındığında \"çıta\" kelimesinin anlamı hangisidir?</b>",
  ["Peteğin içinde örüldüğü ince ahşap çerçeve", "Arıların topladığı çiçek tozu", "Arıcının yüzündeki tül", "Kovanın boyası"], "Petekle dolu, çıkarılan.",
  {"B": "Çıkarılmaz.", "C": "Tül ayrı.", "D": "İlgisiz."}, "K12 çıta"))
S.append(q("K", ["barometre"], "V13", "\"Barometrede basınç hızla düşünce bilimci, bulutlara bakıp yakında fırtına çıkacağını söyledi.\"", "<b>Bu cümleye göre \"barometre\" ne işe yarar?</b>",
  ["Hava basıncını ölçmeye", "Sıcaklığı ölçmeye", "Bulutların fotoğrafını çekmeye", "Rüzgârı durdurmaya"], "Basınç.",
  {"B": "Termometre.", "C": "İlgisiz.", "D": "İlgisiz."}, "K13 barometre"))
S.append(t("O", ["karşıtlık"], "\"Kardeşi her şeyi hemen anlatırdı; o ise tam tersine son derece <i>ketum</i> biriydi.\"\n\n<b>\"Ketum\" kelimesinin anlamını tahmin etmeye yarayan ipucu ve anlam hangisidir?</b>",
  ["\"Tam tersine\" karşıtlığı; sır saklayan, az konuşan", "\"Kardeşi\" kelimesi; çok konuşan", "\"Hemen\" kelimesi; aceleci", "\"Biriydi\" kelimesi; yalnız"], "Karşıtlık.",
  {"B": "Ters.", "C": "Yanlış ipucu.", "D": "İlgisiz."}, "K14 karşıtlık ipucu"))
S.append(t("Z", ["tanım"], "\"Köyde kullanılan <i>değirmen taşı</i>, yani buğdayı ezerek una çeviren büyük yuvarlak taş, yüzyıllardır yerinde duruyordu.\"\n\n<b>Bu cümlede bilinmeyen kelime grubunun anlamı hangi yolla verilmiştir?</b>",
  ["\"Yani\" ile yapılan açıklama (tanım)", "Karşıt anlamlı bir kelime", "Bir benzetme", "Bir sonuç cümlesi"], "Yani.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K15 tanım ipucu"))
S.append(t("K", ["örnek"], "\"Pazarda <i>baklagiller</i>, örneğin nohut, mercimek ve fasulye, ucuzlamıştı.\"\n\n<b>\"Baklagiller\" kelimesinin anlamı hangisidir?</b>",
  ["Nohut, mercimek gibi kabuklu tanelerden oluşan besin grubu", "Pazardaki meyveler", "Pahalı yiyecekler", "Kurutulmuş otlar"], "Örnekler.",
  {"B": "Değil.", "C": "Ucuzlamış.", "D": "Değil."}, "K16 örnek ipucu"))
S.append(t("O", ["sonuç"], "\"Yağmurlar aylarca yağmayınca tarlalar <i>kurak</i> kaldı ve ürün yetişmedi.\"\n\n<b>Bu cümlede \"kurak\" kelimesinin anlamı aşağıdakilerin hangisinde <u>yoktur</u>?</b>",
  ["Çok bereketli", "Susuz", "Kuru", "Yağışsız"], "Bereketli ters.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K3 olumsuz anlam"))
S.append(t("Z", ["deyim"], "\"Sınav sonuçlarını beklerken Elif'in <i>yüreği ağzına geldi</i>; sonucu görünce derin bir nefes aldı.\"\n\n<b>Eğik yazılmış kelime grubunun anlamı hangisidir?</b>",
  ["Çok heyecanlanıp korkmak", "Çok sevinmek", "Kalbi ağrımak", "Konuşmaya başlamak"], "Bekleyiş, nefes.",
  {"B": "Sonra rahatlama.", "C": "Gerçek değil.", "D": "İlgisiz."}, "K17 deyim tahmini"))
S.append(t("K", ["sınama"], "\"Kütüphaneci, raflardaki <i>nadir</i> kitapların, dünyada yalnızca birkaç örneği kaldığı için camlı dolapta saklandığını söyledi.\"\n\n<b>\"Nadir\" kelimesi için yapılan tahmin hangisiyle değiştirildiğinde cümlenin anlamı korunur?</b>",
  ["Az bulunan", "Eski kapaklı", "Çok satan", "Kalın"], "Birkaç örnek.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K18 yerine koyarak sınama"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu metinde \"müsamaha\" kelimesini bilmeyen bir öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Kelimenin geçtiği cümleyi ve önceki-sonraki cümleleri okuyup tanım, örnek ya da karşıtlık ipuçlarını arar; bir anlam tahmin eder, bu anlamı cümleye yerleştirip uyup uymadığını sınar, gerekirse sözlükle doğrular.", "Kelimeyi atlayıp metni okumaya devam eder.", "Kelimenin yalnızca ilk hecesine bakarak anlamını belirler.", "Metni okumayı bırakıp başka bir metne geçer."], "Tam süreç.",
  {"B": "Tahmin yok.", "C": "Yanlış yol.", "D": "Yanlış."}, "K19 tahmin süreci"))
O = []
O.append(om("K", "V14", [("a", "\"Vinç, rıhtımdaki konteyneri kaldırıp gemiye yerleştirdi.\" cümlesindeki \"rıhtım\" kelimesinin anlamını tahmin ediniz.", "Gemilerin yanaştığı kıyı yapısı", 6), ("b", "Tahmininizde kullandığınız iki ipucunu yazınız.", "Gemi yanaşması, vinç/kamyon", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "\"Dede, fidanlıktan söktüğü fidanı kökü topraklı olarak Emre'ye verdi.\" cümlesine göre \"fidanlık\" kelimesinin anlamını yazınız.", "Fidan yetiştirilen yer", 6), ("b", "\"-lık\" ekinin tahmininize nasıl yardım ettiğini açıklayınız.", "Yer bildirir (kitaplık, çiçeklik)", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V07", [("a", "\"Rasathane\" kelimesinin anlamını görseldeki ipuçlarıyla açıklayınız.", "Gök gözlem yeri; teleskop, kubbe", 6), ("b", "Bu kelimeyi kendi kurduğunuz bir cümlede kullanınız.", "Uygun cümle", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V13", [("a", "\"Barometredeki ani düşüş, fırtınanın habercisiydi.\" cümlesinde \"haberci\" kelimesinin anlamını yazınız.", "Önceden haber veren işaret", 5), ("b", "Bu tahmini cümlenin hangi bölümüne dayanarak yaptığınızı açıklayınız.", "Ani düşüş → fırtına ilişkisi", 6)], "a ve b doğru: 11 puan.", "a 5; b 6."))
O.append(M("Z", "metin", "Okuduğunuz bir metinde anlamını bilmediğiniz bir kelimeyle karşılaştığınızı düşününüz. Bu kelimeyi içeren üç cümlelik kısa bir paragraf yazınız ve kelimenin anlamını tahmin etmeyi sağlayacak tanım, örnek ya da karşıtlık ipuçlarından en az ikisini paragrafınıza yerleştiriniz. Ardından bir arkadaşınızın bu kelimenin anlamını nasıl tahmin edeceğini adım adım açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Paragraf ve kelime (15); iki ipucu türü (18); tahmin adımları (13); yazım (7).", "Metin yok.",
  puan=53, beklenen="İpuçlu paragraf ve bağlamdan anlam tahmini adımları.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_5", "Bağlamdan anlam tahmini", S, O, kok)
