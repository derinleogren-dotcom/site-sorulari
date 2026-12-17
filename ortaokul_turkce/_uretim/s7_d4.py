"""7 · T.D.7.4 · Bilinmeyen söz varlığının anlamını tahmin · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.4"; MET = "Dinlediğinde/izlediğinde geçen anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme"
H = "1. Tema · 1-2. hafta · bağlamdan anlam tahmini"
ETIKETLI = {}
TARIF = {
 "V01": "Göç eden leylek sürüsü.", "V02": "Heyelanın kapattığı yol.", "V03": "Ebru sanatı.", "V04": "Müzede telgraf makinesi.",
 "V05": "Taş fırın ve tahta kürek (pal).", "V06": "Kilim dokuma tezgâhı.", "G01": "Sütun grafik: anlam tahmininde kullanılan ipuçları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.4/"
bar(GK + "T7_D4_G01.png", ["Cümlenin geneli", "Görüntü", "Kelimenin kökü", "Sözlüğe bakma"], [15, 11, 6, 8], "Öğrencilerin bilinmeyen kelimede kullandığı ipucu", 18, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "televizyonda bir belgesel karesi vardır: gökyüzünde V düzeninde uçan bir leylek sürüsü, aşağıda tarlalar ve kuzeyden güneye doğru kesik çizgili bir ok görülmektedir.",
"V02": "bir haber görüntüsü vardır: dağ yamacından kayan toprak bir yolu kapatmıştır; önünde bir kamyon ve turuncu yelekli bir işçi bulunmaktadır.",
"V03": "tablet ekranında bir sanat videosu vardır: su dolu bir tepsinin üzerinde boyalı desenler, yanda fırça ve küçük boya kâseleri; sağda bitmiş, desenli bir kâğıt asılıdır.",
"V04": "bir müze gezisi videosu vardır: camekânda eski bir telgraf makinesi; görevli eliyle makineyi göstermektedir. Tuşun yanında nokta-çizgi işaret dizisi ve tel üzerinde uzaklara giden bir ok vardır.",
"V05": "bir yemek programı vardır: taş fırın ve fırına dayalı uzun saplı tahta kürek; bir nine eliyle fırını göstermektedir; tezgâhta yuvarlak ekmekler ve pide vardır.",
"V06": "bir röportaj videosu vardır: kilim dokuma tezgâhının başında bir dede oturmakta, karşısında Ece onu dinlemektedir. Tezgâhta dokunan bir kilim, yanda yün yumakları vardır.",
}.items()}
ILKE = "Dinleyici, anlamını bilmediği kelime ve kelime gruplarının anlamını cümlenin bağlamından, görüntülerden ve kelimenin yapısından yararlanarak tahmin eder."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="anlam tahmini", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="anlam tahmini", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="anlam tahmini", mantik=mantik, **k)
GT = "Grafikte bir sınıftaki öğrencilerin dinledikleri bir metinde anlamını bilmedikleri kelimeyle karşılaştıklarında en çok kullandıkları yol verilmiştir.\n\n"
S = []
S.append(q("K", ["bağlam"], "V01", "Belgeselde \"Leylekler, sonbaharda sıcak ülkelere doğru uzun bir <u>göç</u> yolculuğuna çıkar.\" denmektedir.\n\n", "<b>Görüntü ve cümleye göre altı çizili kelimenin anlamı hangisidir?</b>",
  ["Mevsime bağlı olarak bir yerden başka bir yere toplu hâlde gitme", "Yuva yapma", "Yiyecek arama", "Kışı uyuyarak geçirme"], "Ok + sıcak ülkeler.",
  {"B": "Yuva yok.", "C": "İpucu yok.", "D": "Kış uykusu."}, "K1 göç"))
S.append(q("O", ["ipucu"], "V01", "", "<b>\"göç\" kelimesinin anlamını tahmin etmede görseldeki en yararlı ipucu hangisidir?</b>",
  ["Kuzeyden güneye uzanan kesik çizgili ok", "Tarlaların rengi", "Kuşların beyaz renkli olması", "Ekranın büyüklüğü"], "Yön/yer değiştirme.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K2 en yararlı görsel ipucu"))
S.append(q("K", ["haber"], "V02", "Spiker \"Bölgede etkili olan yağışların ardından meydana gelen <u>heyelan</u> nedeniyle yol ulaşıma kapandı.\" demektedir.\n\n", "<b>Altı çizili kelimenin anlamı hangisidir?</b>",
  ["Toprağın yamaçtan aşağı kayması", "Dereden taşan su", "Şiddetli rüzgâr", "Yolda oluşan çukur"], "Görüntü.",
  {"B": "Sel.", "C": "Fırtına.", "D": "Görüntüyle uyuşmaz."}, "K3 heyelan"))
S.append(q("O", ["öncüllü"], "V02", "Spiker \"Ekipler, yolu açmak için <u>seferber</u> oldu.\" demektedir.\n\nI. Görüntüdeki işçi ve kamyon\nII. Cümledeki \"yolu açmak için\" ifadesi\nIII. Toprağın renginin kahverengi olması\n\n", "<b>\"seferber olmak\" sözünün anlamını tahmin etmede numaralanmış ipuçlarından hangileri yararlıdır?</b>",
  ["I ve II", "Yalnız I", "Yalnız III", "I, II ve III"], "III ilgisiz.", {"B": "II de.", "C": "İlgisiz.", "D": "III ilgisiz."}, "K4 öncüllü ipucu"))
S.append(q("K", ["sanat"], "V03", "Videoda \"<u>Ebru</u>, su yüzeyine serpilen boyaların kâğıda aktarılmasıyla yapılır.\" denmektedir.\n\n", "<b>Altı çizili kelime için en uygun tanım hangisidir?</b>",
  ["Su üzerinde oluşturulan desenlerin kâğıda aktarıldığı bir süsleme sanatı", "Bir tür çömlek yapımı", "Tuvale yağlı boya ile resim yapma", "Kumaşa ipekle nakış işleme"], "Görüntü + cümle.",
  {"B": "Çamur yok.", "C": "Su yok.", "D": "Kumaş yok."}, "K5 ebru"))
S.append(q("O", ["eşleştirme"], "V03", "Ebru ustası \"Boyaları tepsideki suyun üzerine fırçayla <u>serpiyorum</u>.\" demektedir.\n\n", "<b>Altı çizili kelimeyle anlatılan hareket hangisidir?</b>",
  ["Fırçayı silkeleyerek boyayı damlalar hâlinde dağıtma", "Boyayı kalın bir tabaka hâlinde sürme", "Boyayı suyla karıştırıp içme", "Boyayı kâseden kâseye boşaltma"], "Serpmek = dağıtmak.",
  {"B": "Sürmek.", "C": "Saçma.", "D": "Aktarma."}, "K6 eylem anlamı"))
S.append(q("K", ["müze"], "V04", "Görevli \"Bu <u>telgraf</u> makinesiyle haberler, tel aracılığıyla uzak şehirlere iletilirdi.\" demektedir.\n\n", "<b>Altı çizili kelimenin anlamı hangisidir?</b>",
  ["Elektrik işaretleriyle tel üzerinden uzağa haber gönderme aracı", "Fotoğraf çekme makinesi", "Daktilo", "Radyo yayını yapan araç"], "Tel, uzak, haber.",
  {"B": "İlgisiz.", "C": "Yazı yazar, iletmez.", "D": "Tel yok."}, "K7 telgraf"))
S.append(q("Z", ["yapı ipucu"], "V04", "Görevli \"Makinenin başındaki <u>telgrafçı</u> mesajı nokta ve çizgilerle yazardı.\" demektedir.\n\n", "<b>Altı çizili kelimenin anlamını tahmin etmeyi en çok kolaylaştıran ipucu hangisidir?</b>",
  ["Kelimenin \"telgraf\" köküne meslek bildiren \"-çı\" ekinin getirilmiş olması", "Kelimenin uzun olması", "Kelimenin cümlenin başında yer alması", "Görevlinin eliyle makineyi göstermesi"], "Kök + ek.",
  {"B": "İpucu değil.", "C": "Sırf yer.", "D": "Makineyi gösterir, kişiyi değil."}, "K8 kelime yapısı"))
S.append(q("O", ["araç"], "V05", "Nine \"Ekmekleri <u>pal</u> ile fırının içine sürer, pişince yine onunla çıkarırız.\" demektedir.\n\n", "<b>Görsele göre \"pal\" ne olabilir?</b>",
  ["Fırına dayalı uzun saplı tahta kürek", "Hamur yoğurma teknesi", "Tezgâhtaki yuvarlak ekmek", "Fırının kapağı"], "Ekmeği sürüp çıkaran.",
  {"B": "Görselde yok.", "C": "Ürün.", "D": "Sürülmez."}, "K9 araç adı"))
S.append(q("Z", ["bağlam"], "V05", "Nine \"Hamuru gece <u>mayalayıp</u> sabaha kadar bekletiriz, böylece hamur kabarır.\" demektedir.\n\n", "<b>Altı çizili kelimenin anlamını tahmin etmede en çok yararlanılacak ipucu hangisidir?</b>",
  ["\"böylece hamur kabarır\" sözü", "\"gece\" sözcüğü", "Ninenin eliyle fırını göstermesi", "Tezgâhtaki pideler"], "Sonuç ifadesi.",
  {"B": "Zaman.", "C": "Fırın.", "D": "Ürün."}, "K10 sonuç ipucu"))
S.append(q("K", ["röportaj"], "V06", "Dede \"Bu <u>tezgâh</u> babamdan kaldı; kilimlerimin hepsini burada dokudum.\" demektedir.\n\n", "<b>Altı çizili kelime bu cümlede hangi anlamda kullanılmıştır?</b>",
  ["Dokuma yapılan düzenek", "Mutfaktaki çalışma yüzeyi", "Pazarda ürünlerin konduğu masa", "Bir tür yün yumağı"], "Görüntü + dokudum.",
  {"B": "Bağlam dışı.", "C": "Bağlam dışı.", "D": "Yanlış."}, "K11 çok anlamlı kelime"))
S.append(q("O", ["deyim"], "V06", "Dede \"Bu desen yarım kaldı ama torunum Ece öğrenirse, bu sanat <u>yaşamaya devam eder</u>.\" demektedir.\n\n", "<b>Altı çizili sözle anlatılmak istenen hangisidir?</b>",
  ["Sanatın yeni kuşaklara aktarılarak unutulmaması", "Ece'nin uzun yaşaması", "Kilimin yıpranmaması", "Tezgâhın onarılması"], "Mecaz.",
  {"B": "Gerçek anlam.", "C": "Nesne.", "D": "Nesne."}, "K12 mecaz anlam"))
S.append(gr("K", ["sütun"], GT, "<b>Grafiğe göre öğrencilerin en çok kullandığı yol hangisidir?</b>",
  ["Cümlenin genelinden yararlanma", "Görüntüden yararlanma", "Kelimenin kökünü inceleme", "Sözlüğe bakma"], "15.", {"B": "11.", "C": "6.", "D": "8."}, "K13 grafik en çok"))
S.append(gr("O", ["hesaplama"], GT, "<b>Bağlamdan (cümleden ya da görüntüden) yararlanan öğrenci sayısı, diğer yolları kullananlardan kaç fazladır?</b>",
  ["12", "26", "14", "4"], "(15+11)-(6+8)=12.", {"B": "Toplam.", "C": "Diğerleri.", "D": "15-11."}, "K14 grafik karşılaştırma"))
S.append(t("K", ["bağlam"], "\"Dinlenen bir hikâyede: 'Yorgun çoban, ağacın altında <u>şekerleme</u> yaptıktan sonra dinç bir şekilde kalktı.'\"\n\n<b>Altı çizili kelimenin bu cümledeki anlamı hangisidir?</b>",
  ["Kısa süreli uyku", "Tatlı yiyecek", "Bir tür oyun", "Şarkı söyleme"], "Yorgun→dinç.", {"B": "Gerçek anlam, bağlam dışı.", "C": "Yanlış.", "D": "Yanlış."}, "K15 bağlamdan anlam"))
S.append(t("O", ["karşıt ipucu"], "\"Bir programda: 'Kardeşi çok konuşkandı; o ise tam tersine oldukça <u>ketum</u> biriydi.'\"\n\n<b>Altı çizili kelimenin anlamı hangisidir?</b>",
  ["Sır saklayan, az konuşan", "Çok neşeli", "Çalışkan", "Öfkeli"], "Karşıtlık.", {"B": "İpucu yok.", "C": "İpucu yok.", "D": "İpucu yok."}, "K16 karşıtlık ipucu"))
S.append(t("Z", ["öncüllü"], "\"Bir belgeselde: 'Çöl tilkisi, gündüzün kavurucu sıcağından korunmak için yuvasında kalır; <u>nokturnal</u> bir hayvan olduğundan avını gece arar.'\"\n\nI. Bu hayvan gece etkindir.\nII. Bu hayvan gündüz avlanır.\nIII. Kelimenin anlamı cümlenin devamından çıkarılabilir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "Gece avlanır.", {"B": "III de.", "C": "II yanlış.", "D": "II yanlış."}, "K17 öncüllü bilimsel terim"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi bilmediği kelimenin anlamını tahmin etmek için en uygun yolu izlemiştir?</b>",
  ["Ece, 'pazar' kelimesinin bulunduğu cümlede alışverişten söz edildiğini fark ederek kelimenin haftanın günü değil, alışveriş yeri anlamında kullanıldığını çıkardı.", "Can, bilmediği her kelimede dinlemeyi durdurup arkadaşına sordu.", "Ayşe, bilmediği kelimeleri dikkate almadan dinlemeyi sürdürdü.", "Ali, kelimenin sesini beğenmediği için olumsuz bir anlamı olduğunu düşündü."], "Bağlam.",
  {"B": "Akışı bozar.", "C": "Tahmin yok.", "D": "Dayanaksız."}, "K18 doğru yöntem"))
S.append(t("Z", ["sınama"], "\"Defne, bir programda geçen '<u>misafirperver</u>' kelimesinin 'misafir' ve 'perver' kısımlarından oluştuğunu fark etmiş; konuşmacının 'Köylüler bize kapılarını açtı, sofralarını paylaştı.' sözünü de dikkate almıştır.\"\n\n<b>Defne'nin ulaşacağı en doğru anlam hangisidir?</b>",
  ["Konuklarını ağırlamayı seven", "Yolculuğu seven", "Sık sık misafirliğe giden", "Konuk istemeyen"], "Yapı + bağlam.",
  {"B": "İlgisiz.", "C": "Yön ters.", "D": "Ters."}, "K19 yapı + bağlam"))
S.append(t("K", ["sıralama"], "I. Tahmini sözlükten doğrulama\nII. Kelimenin geçtiği cümleyi yeniden düşünme\nIII. Bilinmeyen kelimeyi fark etme\nIV. Bağlama göre bir anlam tahmin etme\n\n<b>Bilinmeyen kelimenin anlamını bulma sürecinin doğru sıralaması hangisidir?</b>",
  ["III – II – IV – I", "II – III – IV – I", "IV – III – II – I", "I – III – II – IV"], "Fark, bağlam, tahmin, doğrulama.",
  {"B": "Fark önce.", "C": "Fark önce.", "D": "Doğrulama sonda."}, "K20 süreç sırası"))
O = []
O.append(M("K", "resim", R + D["V01"].strip() + " Belgeselde \"göç\" kelimesi geçmektedir.",
  [("a", "\"göç\" kelimesinin anlamını tahmin ediniz.", "Toplu hâlde yer değiştirme", 6),
   ("b", "Tahmininizde yararlandığınız iki ipucunu yazınız.", "Ok, sürü, sıcak ülkeler", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip() + " Videoda \"ebru\" kelimesi geçmektedir.",
  [("a", "\"ebru\" kelimesinin anlamını görsele dayanarak tanımlayınız.", "Su üzerindeki desenin kâğıda aktarıldığı sanat", 6),
   ("b", "Tanımınızı görseldeki iki ayrıntıyla destekleyiniz.", "Su dolu tepsi, boyalar, desenli kâğıt", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip() + " Nine \"Ekmekleri pal ile fırına süreriz.\" demektedir.",
  [("a", "\"pal\" kelimesinin neyi karşıladığını yazınız.", "Uzun saplı tahta kürek", 6),
   ("b", "Bu kelimeyi kendi kurduğunuz bir cümlede kullanınız.", "Fırıncı ekmekleri pal ile çıkardı.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: cümlenin geneli 15, görüntü 11, kelimenin kökü 6, sözlüğe bakma 8.",
  [("a", "Grafikte kaç öğrencinin verisi vardır ve en az kullanılan yol hangisidir?", "40; kelimenin kökü", 5),
   ("b", "Kelimenin kökünü incelemenin yararını bir örnekle açıklayınız.", "Örn. telgrafçı: telgraf + -çı", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Dinlediğiniz bir belgeselde şu cümle geçmektedir: \"Kurak geçen yazın ardından köylüler, <u>imece</u> usulüyle hep birlikte su kanalını onardı; kimse ücret almadı, herkes elinden geleni yaptı.\" Bu cümledeki altı çizili kelimenin anlamını tahmin ettiğiniz bir açıklama yazısı yazınız. Yazınızda tahmininizi, dayandığınız en az üç ipucunu, tahmininizi nasıl doğrulayacağınızı ve kelimeyi kendi kurduğunuz iki cümlede kullanımına yer veriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Doğru tahmin (12); üç ipucu (15); doğrulama yolu (8); iki örnek cümle (10); düzen ve yazım (8).", "Yazı yok.",
  puan=53, beklenen="İmeceyi 'karşılıksız ortak yardımlaşma' olarak açıklayan, ipuçlarını ve doğrulamayı içeren yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D4", "Bağlamdan Anlam Tahmini", S, O, kok)
