"""7 · T.O.7.15 · Bilgilendirici metinde anahtar kelimeler · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.15"; MET = "Bilgilendirici metinde anahtar kelimeleri belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · anahtar kelimeler"
ETIKETLI = {}
TARIF = {
 "V01": "Kavram haritası: madalya, kronometre, koşu ayakkabısı, kupa, hedef; merkez boş.", "V02": "Kavram haritası: bayrak, kağnı, telgraf, siper, gazete, meclis; merkez boş.",
 "V03": "Kavram haritası: telefon, mektup, konuşma balonları, el sıkışma, kulak; merkez boş.", "V04": "Kavram haritası: kum saati, saat, takvim, büyüyen fidan, yaşlı-genç el; merkez boş.",
 "V05": "Ayak izi içinde dijital simgeler; arkada silikleşen izler.", "V06": "Emre metinde dört yeri fosforlu kalemle işaretliyor, not kartına yazıyor.",
 "V07": "Bulmaca ızgarası; ipucu simgeleri martı, kanat, bulut.", "V08": "Kelime bulutu: büyük kırmızı oval, iki orta mavi, küçük griler.",
 "V09": "Sınıf panosu: eskici, ikinci el kitap, geri dönüşüm, tamir; başlık boş.", "V10": "Tablette arama kutusu boş; sonuçlar martı, uçak kanadı, kuş tüyü.",
 "G01": "Sütun grafik: metinde sözcüklerin geçme sayısı (göç 9, leylek 7, rota 5, kanat 3, gökyüzü 2).",
 "G02": "Sütun grafik: metin özetlerinde öğrencilerin kullandığı anahtar kelime sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.15/"
bar(GK + "T7_O15_G01.png", ["göç", "leylek", "rota", "kanat", "gökyüzü"], [9, 7, 5, 3, 2], "Metinde sözcüklerin geçme sayısı", 10, "Sayı")
bar(GK + "T7_O15_G02.png", ["Ali", "Zeynep", "Can", "Elif"], [2, 5, 1, 4], "Özetinde kullandığı anahtar kelime sayısı", 6, "Sayı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "merkezi boş bırakılmış bir kavram haritası vardır; çevresindeki kutularda madalya, kronometre, koşu ayakkabısı, kupa ve hedef tahtası bulunmaktadır.",
"V02": "merkezi boş bırakılmış bir kavram haritası vardır; çevresindeki kutularda bayrak, kağnı, telgraf, siper, eski gazete ve meclis binası bulunmaktadır.",
"V03": "merkezi boş bırakılmış bir kavram haritası vardır; çevresindeki kutularda akıllı telefon, mektup zarfı, iki konuşma balonu, el sıkışan iki el ve kulak bulunmaktadır.",
"V04": "merkezi boş bırakılmış bir kavram haritası vardır; çevresindeki kutularda kum saati, duvar saati, takvim yaprağı, üç evrede büyüyen fidan ve yaşlı-genç iki el bulunmaktadır.",
"V05": "büyük bir ayak izi biçimi vardır; içinde kamera, kalp, konum iğnesi, mesaj balonu ve oynatma tuşu simgeleri bulunmaktadır; arkasında giderek silikleşen küçük izler vardır.",
"V06": "Emre masada açık bir bilgilendirici metnin dört yerini sarı fosforlu kalemle işaretlemiş, yanındaki not kartlarından birine yazmaktadır.",
"V07": "boş bir bulmaca ızgarası ve yanında üç ipucu simgesi (martı, kanat, bulut) vardır.",
"V08": "yazısız bir kelime bulutu vardır: ortada en büyük kırmızı oval, yanında iki orta boy mavi oval ve çevresinde küçük gri ovaller bulunmaktadır. Oval ne kadar büyükse kelime metinde o kadar çok geçmektedir.",
"V09": "bir sınıf panosu vardır: eskiciye verilen eşyalar, ikinci el kitap tezgâhı, geri dönüşüm kutuları ve tamir edilen bir sandalyenin fotoğrafları; panonun üstündeki başlık kartı boştur.",
"V10": "Defne bir tabletin başında düşünmektedir; ekrandaki arama kutusu boştur; altında martı resmi, uçak kanadı ve kuş tüyü sonuçları görünmektedir.",
}.items()}
ILKE = "Anahtar kelimeler metnin konusunu taşıyan, sık tekrarlanan ve ögeleri birbirine bağlayan kavramlardır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="anahtar kelime", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="anahtar kelime", mantik=mantik, **k)
S = []
S.append(q("K", ["kavram haritası"], "V01", "", "<b>Kavram haritasının merkezine yazılabilecek en uygun anahtar kelime hangisidir?</b>",
  ["Spor başarısı", "Ayakkabı", "Zaman", "Hedef"], "Tüm ögeler yarışma/başarı ile ilgili.",
  {"B": "Dar kapsam: tek öge.", "C": "Dar kapsam: kronometre.", "D": "Dar kapsam: tek öge."}, "K1 merkez-spor"))
S.append(q("O", ["kavram haritası"], "V02", "", "<b>Kavram haritasının merkezine yazılabilecek en uygun anahtar kelime hangisidir?</b>",
  ["Millî Mücadele", "Tarım", "Ulaşım", "Gazetecilik"], "Bayrak, siper, kağnı, meclis: Millî Mücadele.",
  {"B": "İlgisiz kavram.", "C": "Dar kapsam: kağnı.", "D": "Dar kapsam."}, "K2 merkez-tarih"))
S.append(q("O", ["kavram haritası"], "V03", "", "<b>Kavram haritasının merkezine yazılabilecek en uygun anahtar kelime hangisidir?</b>",
  ["İletişim", "Teknoloji", "Dostluk", "Posta"], "Telefon, mektup, konuşma, dinleme: iletişim.",
  {"B": "Dar kapsam: telefon.", "C": "Dar kapsam: el sıkışma.", "D": "Dar kapsam: mektup."}, "K3 merkez-iletişim"))
S.append(q("Z", ["kavram haritası"], "V04", "", "<b>Kavram haritasının merkezine yazılabilecek en uygun anahtar kelime hangisidir?</b>",
  ["Zaman", "Bitki", "Saat", "Yaşlılık"], "Kum saati, takvim, büyüme, yaşlanma: zaman.",
  {"B": "Dar kapsam: fidan.", "C": "Dar kapsam: iki öge.", "D": "Dar kapsam: el."}, "K4 merkez-soyut"))
S.append(q("Z", ["bağlam", "uzun şıklı"], "V05", "\"İnternette paylaştığımız her fotoğraf, beğeni, konum ve mesaj geride bir iz bırakır. Bu izlerin tümüne dijital ayak izi denir. Dijital ayak izi kolay kolay silinmez ve yıllar sonra bile karşımıza çıkabilir.\"\n\n",
  "<b>Metnin ve görselin anahtar kelimesi ile görseldeki silikleşen izlerin anlamı hangisinde doğru verilmiştir?</b>",
  ["Dijital ayak izi; izlerin zamanla görünmez gibi olsa da tamamen kaybolmadığı", "Fotoğraf; internette paylaşılan fotoğrafların zamanla otomatik olarak silindiği", "Konum; telefonların bulunduğumuz yeri her zaman gizli tuttuğu ve paylaşmadığı", "Beğeni; sosyal medyada beğeni sayısının zamanla giderek azaldığı ve kaybolduğu"], "Tanımlanan kavram = anahtar kelime; \"kolay kolay silinmez\".",
  {"B": "Ters yorum: silinmez.", "C": "Metinde yok.", "D": "Dar kapsam."}, "K5 tanımlanan kavram"))
S.append(q("K", ["okuma stratejisi"], "V06", "", "<b>Emre'nin yaptığı çalışmanın amacı en çok hangisidir?</b>",
  ["Metindeki anahtar kelimeleri belirleyip not almak", "Metnin yazım yanlışlarını düzeltmek", "Metni süslemek", "Metindeki görselleri saymak"], "İşaretleme + not kartı.",
  {"B": "İlgisiz amaç.", "C": "İlgisiz amaç.", "D": "İlgisiz amaç."}, "K6 işaretleme"))
S.append(q("O", ["bulmaca"], "V07", "\"Martılar, kanatlarını açarak rüzgârla süzülür; bu sayede az enerji harcayarak bulutların arasında uzun süre kalabilirler.\"\n\n",
  "<b>Bulmacadaki üç ipucu simgesinin hepsini kapsayan anahtar kelime hangisidir?</b>",
  ["Süzülme", "Rüzgâr", "Enerji", "Deniz"], "Martı + kanat + bulut → süzülerek uçma.",
  {"B": "Dar kapsam.", "C": "Dar kapsam.", "D": "Metinde yok."}, "K7 kapsayıcı"))
S.append(q("O", ["kelime bulutu"], "V08", "", "<b>Kelime bulutu bir metinden oluşturulduysa metnin anahtar kelimesi hangisidir?</b>",
  ["Ortadaki büyük kırmızı ovaldeki kelime", "Küçük gri ovallerdeki kelimeler", "Mavi ovallerden herhangi biri", "En sağdaki ovaldeki kelime"], "Büyüklük = sıklık.",
  {"B": "Ters okuma: en az geçen.", "C": "Dar kapsam: ikinci derece.", "D": "Dayanaksız: konum önemsiz."}, "K8 sıklık-bulut"))
S.append(q("Z", ["başlık"], "V09", "", "<b>Panonun başlık kartına yazılabilecek en uygun anahtar kelime hangisidir?</b>",
  ["Yeniden kullanım", "Eskici", "Kitap", "Mobilya"], "Dört fotoğraf: eşyaları atmadan yeniden kullanma.",
  {"B": "Dar kapsam.", "C": "Dar kapsam.", "D": "Dar kapsam."}, "K9 pano başlığı"))
S.append(q("K", ["arama"], "V10", "\"Defne, kuşların uçarken nasıl havada kaldığını araştıran bir ödev hazırlıyor.\"\n\n",
  "<b>Defne'nin arama kutusuna yazması gereken en uygun anahtar kelimeler hangisidir?</b>",
  ["kuş uçuşu kanat", "Defne ödev", "tablet kullanımı", "martı resmi indir"], "Araştırma konusunun kavramları.",
  {"B": "Konu dışı.", "C": "Konu dışı.", "D": "Dar kapsam."}, "K10 arama"))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte \"Leyleklerin Uzun Yolculuğu\" adlı bir metinde bazı sözcüklerin kaç kez geçtiği verilmiştir: göç 9, leylek 7, rota 5, kanat 3, gökyüzü 2.\n\nI. Metnin en güçlü anahtar kelime adayı \"göç\"tür.\n\"II. \"Gökyüzü\" metnin en önemli kavramıdır.\nIII. \"Göç\" ve \"leylek\" birlikte, diğer üç sözcüğün toplamından fazla geçmiştir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>".replace('\n"II.', '\nII.'),
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "A", ILKE, "9 en büyük; 16 > 10.", "Doğru cevap A'dır.",
  {"B": "Ters okuma: 2 en az.", "C": "Ters okuma: II yanlış.", "D": "Ters okuma: II yanlış."}, beceri="sıklık", mantik="K11 grafik-sıklık", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "bağlam"], "grafik", "Öğretmen, öğrencilerden okudukları bilgilendirici metni özetlemelerini istemiş ve metinde beş anahtar kelime belirlemiştir. Grafikte her öğrencinin özetinde bu anahtar kelimelerden kaçını kullandığı verilmiştir: Ali 2, Zeynep 5, Can 1, Elif 4.\n\n<b>Grafiğe göre hangi öğrencinin özeti metnin ana bilgilerini en eksiksiz yansıtmaktadır?</b>",
  ["Zeynep", "Elif", "Ali", "Can"], "A", ILKE, "5/5 anahtar kelime.", "Doğru cevap A'dır.",
  {"B": "Grafik yanlış okunmuş: 4.", "C": "Grafik yanlış okunmuş: 2.", "D": "Ters okuma: en az."}, beceri="anahtar kelime-özet", mantik="K12 grafik-özet", **V("G02")))
S.append(t("K", ["metin"], "\"Fotosentez, bitkilerin güneş ışığını kullanarak su ve karbondioksitten besin ürettiği olaydır. Fotosentez sırasında havaya oksijen verilir. Fotosentez olmasaydı yeryüzünde yaşam sürmezdi.\"\n\n<b>Bu metnin anahtar kelimesi hangisidir?</b>",
  ["Fotosentez", "Oksijen", "Su", "Yaşam"], "Tanımlanan ve üç kez geçen kavram.",
  {"B": "Dar kapsam.", "C": "Dar kapsam.", "D": "Dar kapsam."}, "K13 tekrar"))
S.append(t("O", ["öncüllü"], "\"Lale, Orta Asya'dan Anadolu'ya gelmiş bir çiçektir. Osmanlı döneminde lale o kadar sevilmiştir ki bir döneme Lale Devri adı verilmiştir. Bu dönemde lale soğanları çok yüksek fiyatlara satılmış, bahçelerde lale bayramları düzenlenmiştir.\"\n\nI. Lale\nII. Lale Devri\nIII. Orta Asya\n\n<b>Metnin anahtar kelimeleri hangileridir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Lale ve Lale Devri metni taşıyor; Orta Asya ayrıntı.",
  {"B": "Ayrıntı.", "C": "Ayrıntı: III.", "D": "Ayrıntı: III."}, "K14 öncül-anahtar", sabit_sira=True))
S.append(t("Z", ["uzun şıklı"], "\"Mercan resifleri, denizlerin yalnızca yüzde birini kaplar ama deniz canlılarının dörtte birine ev sahipliği yapar. Ne var ki deniz suyunun ısınması mercanların renk kaybetmesine, yani ağarmasına neden olur. Ağaran mercanlar zamanla ölür ve resifte yaşayan canlılar yuvasız kalır.\"\n\n<b>Bu metnin anahtar kelimeleri hangisinde doğru ve eksiksiz verilmiştir?</b>",
  ["Mercan resifi, deniz suyunun ısınması, ağarma", "Deniz, yüzde bir, dörtte bir, ev sahipliği", "Renk, canlı, yuva, deniz suyu, zaman", "Mercan resifi, balık türleri, dalgıçlar, turizm"], "Konu + sorun + sonuç kavramları.",
  {"B": "Ayrıntı: sayısal veriler.", "C": "Genel sözcükler.", "D": "Metinde yok."}, "K15 eksiksiz set"))
S.append(t("O", ["bağlam"], "\"Bir öğrenci, okuduğu bilgilendirici metnin anahtar kelimelerini belirlerken her paragrafın ilk cümlesine, kalın yazılmış sözcüklere ve metinde tanımı yapılan kavramlara dikkat ediyor.\"\n\n<b>Öğrencinin bu yöntemi seçmesinin nedeni hangisidir?</b>",
  ["Bu yerlerde metnin temel kavramları genellikle öne çıkarılır.", "Bu yerlerde yazım yanlışı daha çoktur.", "Bu yerler metnin en kısa bölümleridir.", "Bu yerlerde yalnızca örnekler bulunur."], "Vurgu ve tanım = anahtar kavram.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Ters yorum."}, "K16 strateji"))
S.append(t("K", ["metin"], "\"Kağnı, iki tekerlekli ve genellikle öküzlerle çekilen bir yük arabasıdır. Millî Mücadele'de kağnılar cepheye cephane taşımıştır.\"\n\n<b>Bu metinde tanımı yapılan anahtar kavram hangisidir?</b>",
  ["Kağnı", "Öküz", "Cephe", "Cephane"], "\"... bir yük arabasıdır\" tanımı.",
  {"B": "Tanımın içindeki öge.", "C": "Ayrıntı.", "D": "Ayrıntı."}, "K17 tanım"))
S.append(t("Z", ["öncüllü"], "\"Uyku, vücudumuzun dinlendiği ve beynimizin gün içinde öğrendiklerini düzenlediği bir süreçtir. Yetersiz uyku dikkat dağınıklığına, unutkanlığa ve bağışıklığın zayıflamasına yol açar. Uzmanlar, 12-14 yaşındaki çocukların günde 9-11 saat uyumasını önerir.\"\n\n<b>Bu metin için hazırlanacak bir kavram haritasının merkezine ve dallarına yazılacaklar hangisinde doğru verilmiştir?</b>",
  ["Merkez: uyku · Dallar: dinlenme, öğrenmeyi düzenleme, yetersiz uykunun zararları, önerilen süre", "Merkez: uzmanlar · Dallar: çocuk, yaş, saat", "Merkez: bağışıklık · Dallar: uyku, dikkat", "Merkez: unutkanlık · Dallar: beyin, vücut"], "Konu merkez; işlev, zarar, öneri dallar.",
  {"B": "Dar kapsam.", "C": "Dar kapsam.", "D": "Dar kapsam."}, "K18 harita kurma"))
S.append(t("O", ["ayrım"], "\"Erciyes Dağı, Kayseri'de bulunan sönmüş bir volkandır. Yüksekliği 3917 metredir. Kışın kayak merkezi olarak kullanılır ve her yıl binlerce kişiyi ağırlar.\"\n\n<b>Bu metinde anahtar kelime olmayıp ayrıntı niteliği taşıyan bilgi hangisidir?</b>",
  ["3917 metre", "Erciyes Dağı", "Sönmüş volkan", "Kayak merkezi"], "Sayısal veri ayrıntıdır.",
  {"B": "Konu.", "C": "Temel nitelik.", "D": "Temel işlev."}, "K19 ayrıntı ayırt"))
S.append(t("K", ["başlık"], "\"Bal arıları, kovanda iş bölümüyle yaşar. Kraliçe arı yumurtlar, işçi arılar bal yapar ve kovanı temizler, erkek arılar ise kraliçeyi döller.\"\n\n<b>Bu metne anahtar kelimelerden yararlanılarak konulabilecek en uygun başlık hangisidir?</b>",
  ["Arı Kovanında İş Bölümü", "Balın Faydaları", "Kraliçe Arının Hayatı", "Çiçekler ve Arılar"], "Anahtar: arı, kovan, iş bölümü.",
  {"B": "Metinde yok.", "C": "Dar kapsam.", "D": "Metinde yok."}, "K20 başlık"))
O = []
O.append(M("K", "resim", R + D["V02"].strip(),
  [("a", "Kavram haritasının merkezine yazılacak anahtar kelimeyi yazınız.", "Millî Mücadele / Kurtuluş Savaşı", 6),
   ("b", "Çevredeki ögelerden üçünün bu kavramla ilişkisini açıklayınız.", "Kağnı: cephane taşıma; telgraf: haberleşme; meclis: TBMM'nin açılışı vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her öge 2.", "Anahtar kelime yazılmamış.", **W("V02")))
O.append(M("O", "metin", "\"Mercan resifleri, denizlerin yalnızca yüzde birini kaplar ama deniz canlılarının dörtte birine ev sahipliği yapar. Ne var ki deniz suyunun ısınması mercanların renk kaybetmesine, yani ağarmasına neden olur. Ağaran mercanlar zamanla ölür ve resifte yaşayan canlılar yuvasız kalır.\"",
  [("a", "Metnin üç anahtar kelimesini yazınız.", "Mercan resifi, ısınma, ağarma", 6),
   ("b", "Bu anahtar kelimeleri kullanarak metni bir cümleyle özetleyiniz.", "Deniz suyunun ısınması mercan resiflerini ağartarak yok ediyor.", 6)],
  "a ve b doğru: 12 puan.", "a her biri 2; b 6.", "Anahtar kelime yazılmamış."))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Görselin anahtar kavramını yazınız.", "Dijital ayak izi", 6),
   ("b", "Silikleşen izlerin ne anlattığını yazınız.", "İzler unutulsa da tamamen silinmez", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Kavram belirlenmemiş.", **W("V05")))
O.append(M("Z", "grafik", "Grafikte \"Leyleklerin Uzun Yolculuğu\" adlı bir metinde bazı sözcüklerin kaç kez geçtiği verilmiştir: göç 9, leylek 7, rota 5, kanat 3, gökyüzü 2.",
  [("a", "Metnin iki anahtar kelimesini gerekçesiyle yazınız.", "Göç ve leylek; en sık geçenler", 5),
   ("b", "Bu anahtar kelimelerle metne bir başlık yazınız.", "Leyleklerin Göç Yolculuğu vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "İlginizi çeken bir konuyu (ör. bir hayvan, bir buluş, bir tarihî olay) anlatan bilgilendirici bir metin yazınız. Metninizde üç anahtar kelime belirleyip bunları metin boyunca tutarlı biçimde kullanınız; en az birinin tanımını yapınız. Metninizin altına anahtar kelimelerinizi yazıp her birinin neden anahtar kelime olduğunu birer cümleyle açıklayınız ve bunlarla bir kavram haritası çiziniz. Metniniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç anahtar kelimenin tutarlı kullanımı (her biri 5) 15; tanım 6; gerekçeler 9; kavram haritası 9; en az 8 cümle 6; yazım-noktalama 8.", "Metin yazılmamış.",
  puan=53, beklenen="Üç anahtar kelimeyi tutarlı kullanan, en az birini tanımlayan, en az 8 cümlelik metin; gerekçeler ve kavram haritası.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O15", "Anahtar Kelimeler", S, O, kok)
