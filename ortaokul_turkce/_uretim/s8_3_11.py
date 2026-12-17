"""8 · T.8.3.11 · Anlatım biçimleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.11"; MET = "Metindeki anlatım biçimlerini belirler."; H = "2. Tema · anlatım biçimleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Öyküleyici anlatım olayları zaman sırasıyla anlatır (kişi, yer, zaman, olay). Betimleyici anlatım bir varlığın görünümünü duyulara seslenerek söz ile resmeder. Açıklayıcı anlatım bilgi verir, öğretir. Tartışmacı anlatım bir görüşü kanıtlarla savunup karşıt görüşü çürütmeye çalışır."
q, t = yapici(K, ILKE, "anlatım biçimleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(t("K", ["eşleştirme"], "\"Bir kitabın dört sayfası: (1) Bir çocuğun başından geçenler, olay sırasıyla kare kare anlatılıyor. (2) Bir manzara renkleri ve sesleriyle resmediliyor. (3) Bir sürecin aşamaları kutu ve oklarla bilgi olarak veriliyor. (4) Bir konudaki iki karşıt görüş kanıtlarıyla savunuluyor.\"\n\n<b>Bu sayfalar, en uygun anlatım biçimleriyle sırasıyla (1-2-3-4) nasıl eşleştirilir?</b>",
  ["öyküleyici – betimleyici – açıklayıcı – tartışmacı", "betimleyici – öyküleyici – tartışmacı – açıklayıcı", "açıklayıcı – betimleyici – öyküleyici – tartışmacı", "öyküleyici – açıklayıcı – betimleyici – tartışmacı"], "Çizgi roman, manzara, şema, tik-çarpı.",
  {"B": "Değil.", "C": "Değil.", "D": "2-3 ters."}, "K1 görsel eşleştirme"))
S.append(q("O", ["sütun"], "V02", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Metinlerin yarısından fazlası bilgi verme amacıyla yazılmıştır.", "En az görülen biçim, bir görüşü savunan anlatımdır.", "Olay anlatan metinler, varlıkları resmeden metinlerin iki katıdır.", "Temada dört anlatım biçimi de bulunmaktadır."], "5/12 yarıdan az.",
  {"B": "1.", "C": "4-2.", "D": "Doğru."}, "K2 grafik olumsuz", tur="grafikli"))
S.append(q("Z", ["betimleme"], "V03", "\"Kar, köyün damlarına beyaz bir yorgan gibi serilmişti. Ahşap evin bacasından ince, gri bir duman yükseliyor; ay, buz kesmiş göğe gümüş bir ışık serpiyordu.\"", "<b>Bu metnin anlatım biçimi ve buna kanıt olan özellik hangisidir?</b>",
  ["Betimleyici; varlıkların görünümü renk ve benzetmelerle göz önünde canlandırılmıştır.", "Öyküleyici; olaylar zaman sırasıyla verilmiştir.", "Açıklayıcı; kar hakkında bilimsel bilgi verilmiştir.", "Tartışmacı; bir görüş kanıtlarla savunulmuştur."], "Sözle resim.",
  {"B": "Olay yok.", "C": "Bilgi yok.", "D": "Görüş yok."}, "K3 betimleme gerekçe"))
S.append(q("K", ["öyküleme"], "V04", "", "<b>Dört paneldeki olaylar bir metinde anlatılırsa bu metnin anlatım biçimiyle ilgili hangisi doğru olur?</b>",
  ["Kişi, yer ve olaylar zaman sırası içinde verildiği için öyküleyicidir.", "Kanıtlarla bir görüş savunduğu için tartışmacıdır.", "Bilimsel bilgi aktardığı için açıklayıcıdır.", "Yalnızca parkı resmettiği için betimleyicidir."], "Olay örgüsü.",
  {"B": "Değil.", "C": "Değil.", "D": "Olay var."}, "K4 öyküleme gerekçe"))
S.append(q("O", ["açıklayıcı"], "V05", "\"Çiçeğin taç yaprakları böcekleri çeker; erkek organ çiçek tozunu üretir, dişi organ ise tohumun oluştuğu bölümdür.\"", "<b>Bu metnin amacı ve anlatım biçimi hangisidir?</b>",
  ["Okura bilgi vermek; açıklayıcı", "Okuru bir görüşe inandırmak; tartışmacı", "Bir olay anlatmak; öyküleyici", "Duyguları canlandırmak; betimleyici"], "Bilgi.",
  {"B": "Görüş yok.", "C": "Olay yok.", "D": "Değil."}, "K5 amaç-biçim"))
S.append(q("Z", ["tartışmacı"], "V06", "\"Bazıları ödevin gereksiz olduğunu savunur. Oysa yapılan araştırmalar, düzenli ödev yapan öğrencilerin bilgiyi daha kalıcı öğrendiğini göstermektedir. Öyleyse ödev kaldırılmamalıdır.\"", "<b>Görselle de ilişkilendirilen bu metinde tartışmacı anlatımın hangi özelliği <u>yoktur</u>?</b>",
  ["Olayların zaman sırasıyla anlatılması", "Karşıt görüşe yer verilmesi", "Görüşün kanıtla desteklenmesi", "Bir yargıya varılması"], "Olay yok.",
  {"B": "Var.", "C": "Araştırma.", "D": "Öyleyse."}, "K6 olumsuz özellik"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre romanın ilk bölümüyle ilgili en doğru çıkarım hangisidir?</b>",
  ["Bölümde olay anlatımı ağırlıktadır; bunu en çok yer ve kişileri resmeden paragraflar desteklemektedir.", "Bölüm çoğunlukla bilgi veren paragraflardan oluşmaktadır.", "Bölümde tartışmacı paragraflar betimleyicilerden fazladır.", "Bölümdeki anlatım biçimleri eşit dağılmıştır."], "%50, %35.",
  {"B": "%10.", "C": "Ters.", "D": "Değil."}, "K7 pasta çıkarım", tur="grafikli"))
S.append(q("O", ["tablo"], "V08", "", "<b>Tablodaki simgeler (film şeridi, göz, ampul, tik–çarpı balonları) sırasıyla hangi anlatım biçimlerini temsil eder?</b>",
  ["öyküleyici – betimleyici – açıklayıcı – tartışmacı", "betimleyici – öyküleyici – tartışmacı – açıklayıcı", "açıklayıcı – öyküleyici – betimleyici – tartışmacı", "öyküleyici – açıklayıcı – betimleyici – tartışmacı"], "Simge-anlam.",
  {"B": "Değil.", "C": "Değil.", "D": "Göz betimleme."}, "K8 simge eşleştirme"))
S.append(q("Z", ["halı"], "V10", "\"Atölyenin duvarında kırmızısı solmuş, mavi çiçek desenli eski bir halı asılıydı. Tezgâhın başındaki nine, nasırlı parmaklarıyla düğümleri birer birer atıyordu.\"\n\nI. Metinde görme duyusuna seslenen ayrıntılar vardır.\nII. Metin, okuru bir görüşe inandırmaya çalışmaktadır.\nIII. Metinde betimleyici anlatım ağırlıktadır.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II yanlış.",
  {"B": "III de.", "C": "II yanlış.", "D": "II yanlış."}, "K9 öncüllü betimleme"))
S.append(q("K", ["zaman"], "V11", "\"Defne sabah erkenden okula gitti. Öğle arasında bahçede arkadaşlarıyla oynadı. Akşam olunca odasına çekilip kitabını okudu.\"", "<b>Bu metni öyküleyici yapan en belirgin unsur hangisidir?</b>",
  ["Olayların zaman sırasına göre art arda dizilmesi", "Okula ait bilgilerin verilmesi", "Bir görüşün savunulması", "Ayın renginin anlatılması"], "Zaman sırası.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K10 öyküleme unsuru"))
S.append(q("O", ["su döngüsü"], "V12", "", "<b>Şemayı anlatan bir metin yazılırsa bu metnin en uygun anlatım biçimi ve kullanılacak yardımcı düşünceyi geliştirme yolu hangisi olur?</b>",
  ["Açıklayıcı anlatım; tanımlama ve süreç sıralaması", "Tartışmacı anlatım; karşılaştırma ve karşıt görüş", "Betimleyici anlatım; benzetme ve kişileştirme", "Öyküleyici anlatım; diyalog"], "Bilgi süreci.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 şema-biçim"))
S.append(q("Z", ["gruplu"], "V13", "", "<b>Grafiğe göre çalışmadan sonra doğru belirleme oranında en büyük artış hangi anlatım biçiminde olmuştur?</b>",
  ["Tartışmacı", "Betimleyici", "Açıklayıcı", "Öyküleyici"], "35→70 (+35).",
  {"B": "+25.", "C": "+25.", "D": "+10."}, "K12 gruplu artış", tur="grafikli"))
S.append(q("K", ["program"], "V14", "\"Konuşmacılardan biri 'Okul formaları eşitlik sağlar.' derken diğeri 'Formalar öğrencilerin kendini ifade etmesini kısıtlar.' diyerek görüşünü örneklerle savundu.\"", "<b>Bu programdaki konuşmaların anlatım biçimi hangisidir?</b>",
  ["Tartışmacı", "Betimleyici", "Öyküleyici", "Açıklayıcı"], "Karşıt görüş.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K13 sözlü tartışma"))
S.append(t("O", ["karışık"], "\"Kapıyı açtığımda karşımda kocaman, yeşil gözlü bir kedi duruyordu. Kediyi kucağıma alıp içeri götürdüm.\"\n\n<b>Bu metinde hangi anlatım biçimleri birlikte kullanılmıştır?</b>",
  ["Öyküleyici ve betimleyici", "Açıklayıcı ve tartışmacı", "Yalnız açıklayıcı", "Tartışmacı ve betimleyici"], "Olay + görünüm.",
  {"B": "Değil.", "C": "Değil.", "D": "Görüş yok."}, "K14 karma biçim"))
S.append(t("Z", ["dönüştürme"], "\"Çınar ağacı uzun ömürlü bir ağaçtır; bazı türleri yüzlerce yıl yaşayabilir.\"\n\n<b>Bu açıklayıcı cümle betimleyici anlatıma nasıl dönüştürülür?</b>",
  ["Meydandaki yaşlı çınar, kalın ve yarık gövdesiyle, gölgesini dev bir şemsiye gibi açmıştı.", "Çınar ağacının bilimsel adı Platanus'tur.", "Bence çınarlar korunmalıdır, çünkü ekosisteme katkı sağlar.", "Dün çınarın altında arkadaşlarımla buluştum."], "Görünüm.",
  {"B": "Açıklayıcı.", "C": "Tartışmacı.", "D": "Öyküleyici."}, "K15 biçim dönüştürme"))
S.append(t("K", ["ayırt"], "<b>Aşağıdakilerin hangisinde tartışmacı anlatım vardır?</b>",
  ["Kimileri teknolojinin çocukları yalnızlaştırdığını söylüyor; ancak doğru kullanıldığında teknoloji, uzaktaki insanları birbirine yaklaştırır.", "Telefon, 1876 yılında Graham Bell tarafından icat edildi.", "Telefonun ekranı kırık, kenarları çizik çizikti.", "Telefonu çalınca koşup açtım."], "Karşıt görüş.",
  {"B": "Açıklayıcı.", "C": "Betimleyici.", "D": "Öyküleyici."}, "K16 tartışmacı ayırt"))
S.append(t("O", ["açıklayıcı tuzak"], "<b>Açıklayıcı anlatımla ilgili hangisi <u>yanlıştır</u>?</b>",
  ["Okurun duygularını harekete geçirmek için öznel benzetmeler ağırlıktadır.", "Amaç okuru bilgilendirmektir.", "Tanımlama ve örneklemeden yararlanılır.", "Ders kitaplarında ve ansiklopedilerde sıkça kullanılır."], "Nesnel.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K17 olumsuz özellik"))
S.append(t("Z", ["yer"], "\"(1) Bir gün dedemle balığa gittik. (2) Göl, cam gibi durgun ve masmaviydi. (3) Göller, tatlı su kaynaklarının önemli bir bölümünü oluşturur. (4) Bence her okul, öğrencileri doğaya götürmelidir; çünkü doğa en iyi öğretmendir.\"\n\n<b>Numaralı cümlelerin anlatım biçimleri sırasıyla hangisidir?</b>",
  ["öyküleyici – betimleyici – açıklayıcı – tartışmacı", "betimleyici – öyküleyici – açıklayıcı – tartışmacı", "öyküleyici – açıklayıcı – betimleyici – tartışmacı", "öyküleyici – betimleyici – tartışmacı – açıklayıcı"], "Sıra.",
  {"B": "1-2 ters.", "C": "2-3 ters.", "D": "3-4 ters."}, "K18 cümle eşleme"))
S.append(t("K", ["metin türü"], "<b>Aşağıdaki metin türlerinin hangisinde baskın anlatım biçimi öyküleyicidir?</b>",
  ["Masal", "Ansiklopedi maddesi", "Deneme", "Kullanım kılavuzu"], "Olay.",
  {"B": "Açıklayıcı.", "C": "Tartışmacı/açıklayıcı.", "D": "Açıklayıcı."}, "K19 tür-biçim"))
S.append(t("O", ["uzun şıklı"], "<b>\"Plastik kirliliği\" konulu bir metin yazacak öğrenci için en uygun anlatım biçimi planı hangisidir?</b>",
  ["Girişte kirlenmiş bir sahili betimleyerek okurun dikkatini çekmek, gelişmede plastiğin doğada çözünme süresi gibi bilgileri açıklayıcı anlatımla vermek, sonuçta plastik kullanımının azaltılması gerektiği görüşünü kanıtlarla tartışmacı anlatımla savunmak", "Metni yalnızca bir kumsal betimlemesiyle sınırlı tutmak", "Konuyla ilgisiz bir olayı öyküleyici anlatımla aktarmak", "Hiçbir bilgi vermeden yalnızca görüş bildirmek"], "Amaca uygun.",
  {"B": "Eksik.", "C": "İlgisiz.", "D": "Kanıtsız."}, "K20 yazı planı"))
O = []
O.append(om("K", "V09", [("a", "Dört renkli şeridin her biri için bir anlatım biçimi seçip birer örnek cümle yazınız.", "Dört biçime uygun cümleler", 8), ("b", "Hangi biçimi neden seçtiğinizi bir cümleyle açıklayınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Zeynep'in dört renkli kalemle hangi anlatım biçimlerini işaretleyebileceğini yazınız.", "Dört biçim", 6), ("b", "Bu yöntemin metni anlamaya katkısını açıklayınız.", "Ayırt etme, yapı", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V03", [("a", "Görseli en az üç duyuya seslenen betimleyici bir paragrafla anlatınız.", "Uygun betimleme", 8), ("b", "Paragrafınızdaki iki betimleme ögesini belirtiniz.", "Renk, ses vb.", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V13", [("a", "Çalışmadan sonra en düşük orana sahip anlatım biçimini ve oranını yazınız.", "Tartışmacı %70", 5), ("b", "Bu biçimin neden daha zor ayırt edilebileceğini açıklayınız.", "Karşıt görüş, kanıt yapısı", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okul kütüphanesi\" konulu dört paragraflık bir metin yazınız. Birinci paragrafta kütüphaneyi betimleyiniz, ikincide orada yaşadığınız bir olayı öyküleyiniz, üçüncüde kütüphanelerin işlevini açıklayınız, dördüncüde okul kütüphanelerinin daha uzun süre açık kalması gerektiği görüşünü kanıtlarla savununuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört biçim doğru (32); konu bütünlüğü (8); kanıt (6); yazım (7).", "Metin yok.",
  puan=53, beklenen="Dört anlatım biçimini sırayla kullanan metin.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_11", "Anlatım biçimleri", S, O, kok)
