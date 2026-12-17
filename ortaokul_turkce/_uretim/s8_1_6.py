"""8 · T.8.1.6 · Dinlediğinin ana fikri/ana duygusu."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.6"; MET = "Dinlediklerinin/izlediklerinin ana fikrini/ana duygusunu tespit eder."; H = "1. Tema · ana fikir ve ana duygu"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Ana fikir, metinde verilmek istenen temel iletidir; ana duygu ise özellikle şiir ve şarkı gibi metinlerde baskın olan duygudur. İkisi de metnin bütününden çıkarılır ve ayrıntılarla desteklenir."
q, t = yapici(K, ILKE, "ana fikir ve ana duygu", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["şiir"], "V01", "", "<b>Perdedeki görüntüye göre Zeynep'in okuduğu şiirin ana duygusu en çok hangisi olabilir?</b>",
  ["Hüzün", "Coşku", "Öfke", "Neşe"], "Yağmur + yapraksız ağaç.",
  {"B": "Uymaz.", "C": "Uymaz.", "D": "Uymaz."}, "K1 şiir duygusu"))
S.append(q("O", ["kart"], "V02", "Dinlenen şiir: \"Al bayrağım dalgalanır göklerde / Yıldızın parlar her bir yürekte\"\n\n", "<b>Bu dizelerin ana duygusu görseldeki hangi kartla eşleşir?</b>",
  ["4. kart", "1. kart", "2. kart", "3. kart"], "Vatan sevgisi.",
  {"B": "Sevinç.", "C": "Hüzün.", "D": "Sevgi."}, "K2 duygu kartı"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre öğrencilerin çoğunluğu şarkının ana duygusunu hangisi olarak belirlemiştir ve bunu belirten kaç kişidir?</b>",
  ["Özlem – 15", "Umut – 8", "Sevinç – 4", "Korku – 2"], "En çok.",
  {"B": "İkinci.", "C": "Az.", "D": "Az."}, "K3 sütun ana duygu", tur="grafikli"))
S.append(q("O", ["çizgi film"], "V04", "", "<b>Üç karelik çizgi filmin ana fikri en çok hangisidir?</b>",
  ["Yalnız kalan birine uzanan el, dostluğu başlatır.", "Parklar oyun oynamak için güzel yerlerdir.", "Yürüyüş yapmak sağlığa yararlıdır.", "Çocuklar parkta yalnız oturmamalıdır."], "Kareler bütünü.",
  {"B": "Ayrıntı.", "C": "İlgisiz.", "D": "Dar."}, "K4 çizgi film ana fikri"))
S.append(q("K", ["pasta"], "V05", "", "<b>Grafiğe göre izleyicilerin çoğunluğunun belirttiği ana fikir hangisidir?</b>",
  ["Doğayı korumalıyız.", "Hayvanlar çok güzeldir.", "Ormanlar büyüktür.", "Belgeseller uzundur."], "%55.",
  {"B": "%20.", "C": "%15.", "D": "%10."}, "K5 pasta ana fikir", tur="grafikli"))
S.append(q("Z", ["iki panel"], "V08", "", "<b>İki panelden oluşan videonun ana fikri en çok hangisidir?</b>",
  ["Kuraklığa karşı ağaç dikmek doğayı yeniden canlandırabilir.", "Güneş toprağı çatlatır.", "Çiftçiler fidan satar.", "Ağaçlar kuraklıkta kurur."], "Sorun + çözüm.",
  {"B": "Ayrıntı.", "C": "Yok.", "D": "Yalnız sol."}, "K6 iki panel ana fikir"))
S.append(q("O", ["bayram"], "V07", "", "<b>Bu sahneyi anlatan bir öykünün ana duygusu en çok hangisi olabilir?</b>",
  ["Sevinç ve aile sevgisi", "Korku", "Öfke", "Yalnızlık"], "Bayram, karşılama.",
  {"B": "Uymaz.", "C": "Uymaz.", "D": "Uymaz."}, "K7 bayram duygusu"))
S.append(q("Z", ["çizgi"], "V10", "", "<b>Grafiğe göre şarkının başındaki ve sonundaki baskın duygular sırasıyla hangisidir?</b>",
  ["Hüzün – umut", "Umut – hüzün", "Hüzün – hüzün", "Umut – umut"], "8>2; 9>2.",
  {"B": "Ters.", "C": "Son umut.", "D": "Baş hüzün."}, "K8 çizgi duygu değişimi", tur="grafikli"))
S.append(q("K", ["konser"], "V11", "", "<b>Ninenin yanındaki kalp simgesi dinlediği türküyle ilgili hangi duyguyu yansıtır?</b>",
  ["Sevgi ve beğeni", "Öfke", "Korku", "Sıkıntı"], "Kalp.",
  {"B": "Uymaz.", "C": "Uymaz.", "D": "Uymaz."}, "K9 duygu simgesi"))
S.append(q("O", ["gruplu sütun"], "V12", "", "<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Eşlik eden müzik, dinleyicinin metinden aldığı ana duyguyu etkileyebilir.", "Müzik, ana duyguyu hiç etkilemez.", "Ağır müzik sevinci artırır.", "Hızlı müzikte hüzün belirten kişi daha çoktur."], "18/4 – 6/16.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K10 gruplu yorum", tur="grafikli"))
S.append(q("Z", ["kısa film"], "V13", "", "<b>Kısa filmdeki sahnenin yansıttığı ana duygu en çok hangisidir?</b>",
  ["Kavuşma sevinci", "Ayrılık korkusu", "Yolculuk yorgunluğu", "Tren gecikmesine öfke"], "Koşup sarılma.",
  {"B": "Ters.", "C": "Yok.", "D": "Yok."}, "K11 kavuşma duygusu"))
S.append(q("O", ["form"], "V14", "", "<b>Dinleme notu formundaki ampul ve kalp kutularına sırasıyla ne yazılmalıdır?</b>",
  ["Ana fikir – ana duygu", "Ana duygu – ana fikir", "Başlık – konu", "Ayrıntı – başlık"], "Simge.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K12 form simgeleri"))
S.append(q("K", ["tören"], "V15", "Öğretmen: \"Cumhuriyetimiz bize özgürce düşünme ve geleceğimizi kurma hakkı verdi; onu korumak hepimizin görevidir.\"\n\n", "<b>Öğretmenin konuşmasının ana fikri hangisidir?</b>",
  ["Cumhuriyeti korumak hepimizin görevidir.", "Okul bahçesi süslenmiştir.", "Bayrak direği yüksektir.", "Öğrenciler sıraya girmiştir."], "İleti.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Ayrıntı."}, "K13 konuşma ana fikri"))
S.append(t("Z", ["metin"], "\"Dinlenen metin: 'Bir damla su küçüktür ama damlalar birleşince ırmaklar oluşur. İnsanlar da tek başına sınırlı şeyler yapabilir; el ele verdiklerinde ise büyük işler başarırlar.'\"\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Birlik içinde olanlar büyük işler başarır.", "Irmaklar damlalardan oluşur.", "Su küçük damlalardan meydana gelir.", "İnsanlar tek başına hiçbir şey yapamaz."], "Mecazi ileti.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Abartı."}, "K14 benzetmeli ana fikir"))
S.append(t("K", ["ayırt"], "<b>Aşağıdakilerden hangisi bir metnin ana fikri olarak <u>gösterilemez</u>?</b>",
  ["Çanakkale Savaşı", "Vatan sevgisi her şeyin üstündedir.", "Bilgi paylaştıkça çoğalır.", "Emek vermeden başarı kazanılmaz."], "Konu.",
  {"B": "Yargı.", "C": "Yargı.", "D": "Yargı."}, "K15 ana fikir olmayan"))
S.append(t("O", ["şiir duygu"], "\"Dinlenen dizeler: 'Gurbet elde yollar uzar / Gözüm hep sılayı arar'\"\n\n<b>Bu dizelerin ana duygusu hangisidir?</b>",
  ["Memleket özlemi", "Sevinç", "Korku", "Hayranlık"], "Gurbet + sıla.",
  {"B": "Uymaz.", "C": "Uymaz.", "D": "Uymaz."}, "K16 şiir ana duygu"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen metin: 'Dedem her sabah bahçesindeki ağaçları sular, kurumuş dalları budardı. Bir gün ona neden bu kadar uğraştığını sordum. \"Ağaç dikmek, senden sonrakilere gölge bırakmaktır.\" dedi.'\"\nI. İnsan gelecek kuşakları da düşünerek iyilik yapmalıdır.\nII. Dede her sabah ağaçları sular.\nIII. Ağaç dikmek, sonraki kuşaklara bırakılan bir mirastır.\n\n<b>Numaralanmış cümlelerden hangileri metnin ana fikri olarak söylenebilir?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II ayrıntı.",
  {"B": "Ayrıntı.", "C": "II ayrıntı.", "D": "II ayrıntı."}, "K17 öncüllü ana fikir"))
S.append(t("O", ["hatalı"], "\"Dinlediği bir masalın ana fikrini soran öğretmenine Selin, 'Masalda bir tilki ile karga vardı.' dedi.\"\n\n<b>Selin'in cevabındaki yanlış hangisidir?</b>",
  ["Ana fikir yerine masalın kahramanlarını söylemesi", "Cevabının kısa olması", "Masalı dinlemiş olması", "Tilkiden söz etmesi"], "Şahıs kadrosu.",
  {"B": "Değil.", "C": "Değil.", "D": "Kısmi."}, "K18 kahramanı ana fikir sanma"))
S.append(t("K", ["strateji"], "<b>Dinlediği bir metnin ana fikrini bulmak isteyen öğrenciye verilebilecek en uygun öneri hangisidir?</b>",
  ["\"Metinde yazarın bize vermek istediği temel iletiyi düşün.\"", "\"Metindeki en uzun cümleyi seç.\"", "\"Metinde geçen kişi adlarını say.\"", "\"Metnin ilk kelimesine bak.\""], "İleti.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 ana fikir stratejisi"))
S.append(t("Z", ["uzun şıklı"], "\"Dinlenen metin: 'Yarış başladığında herkes tavşanın kazanacağından emindi. Tavşan yolda uyuyakaldı; ağır ama durmadan yürüyen kaplumbağa ise bitiş çizgisine ilk vardı.'\"\n\n<b>Bu metnin ana fikrini en iyi açıklayan seçenek hangisidir?</b>",
  ["Yeteneğine güvenip çabayı bırakan kaybeder; azimle ve sürekli çalışan ise ağır da olsa hedefe ulaşır.", "Tavşanlar kaplumbağalardan daha hızlı koşar ama çok uyur.", "Yarışlarda herkes kazananı önceden tahmin edebilir.", "Kaplumbağalar yürürken hiç durmaz ve yorulmaz."], "İleti.",
  {"B": "Ayrıntı.", "C": "Ters.", "D": "Ayrıntı."}, "K20 fabl ana fikri"))
O = []
O.append(om("K", "V02", [("a", "Her kartın yansıttığı duyguyu yazınız.", "Sevinç; hüzün; sevgi; coşku/vatan sevgisi", 8), ("b", "Bu duygulardan birini taşıyan bir şarkı ya da şiir adı yazınız.", "Uygun örnek", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V09", [("a", "Tablodaki şemsiye ve damla simgelerinin neyi temsil ettiğini açıklayınız.", "Şemsiye kapsayıcı ana fikir; damla ayrıntı", 6), ("b", "'Spor sağlığa yararlıdır.' ana fikri için iki ayrıntı cümlesi yazınız.", "Uygun ayrıntılar", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V06", [("a", "Radyoda dinlediğiniz hüzünlü bir şarkı için ölçekte okun nereyi göstermesi gerektiğini belirtiniz.", "Sol, üzgün uç", 6), ("b", "Bir şarkının ana duygusunu belirlerken nelere dikkat edilmesi gerektiğini yazınız.", "Sözler, ezgi, tekrar eden imgeler", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V10", [("a", "Şarkının dört bölümünde hüzün ve umut değerlerini yazınız.", "Hüzün 8-7-4-2; umut 2-3-6-9", 5), ("b", "Şarkının bütünü için ana duygunun nasıl değiştiğini açıklayınız.", "Hüzünden umuda", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son dinlediğiniz bir şarkıyı, şiiri ya da izlediğiniz kısa bir filmi düşününüz. Bu eserin ana fikrini ve ana duygusunu belirleyiniz. Belirlediğiniz ana fikri ve ana duyguyu eserden en az ikişer ayrıntıyla destekleyen ve ana fikir ile ana duygu arasındaki ilişkiyi açıklayan bir yazı yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ana fikir (12); ana duygu (12); dört destekleyici ayrıntı (16); ilişki açıklaması (6); yazım (7).", "Metin yok.",
  puan=53, beklenen="Ana fikir ve ana duyguyu ayrıntılarla destekleyen yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_6", "Ana fikir ve ana duygu", S, O, kok)
