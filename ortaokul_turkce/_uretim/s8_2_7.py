"""8 · T.8.2.7 · Konuşmada geçiş ve bağlantı ifadeleri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.2.7"; MET = "Konuşmalarında uygun geçiş ve bağlantı ifadelerini kullanır."; H = "1. Tema · geçiş ve bağlantı ifadeleri (konuşma)"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Geçiş ve bağlantı ifadeleri (öncelikle, ayrıca, üstelik, ancak, oysa, bu nedenle, sonuç olarak, kısacası) düşünceler arasında ekleme, karşıtlık, sebep-sonuç ve özetleme ilişkisi kurarak konuşmayı akıcı ve tutarlı kılar."
q, t = yapici(K, ILKE, "geçiş ve bağlantı ifadeleri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["köprü"], "V01", "", "<b>Köprü benzetmesi bağlantı ifadelerinin konuşmadaki hangi işlevini anlatır?</b>",
  ["Düşünceler arasında geçiş sağlayıp onları birbirine bağlamasını", "Konuşmayı ikiye bölmesini", "Konuşmayı bitirmesini", "Dinleyiciyi konudan uzaklaştırmasını"], "Bağlama.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K1 köprü benzetmesi"))
S.append(q("O", ["sunum"], "V03", "Defne birinci slayttan (dünya) ikinci slayta (fabrika) geçerken çevre kirliliğinin nedenine değinecektir.\n\n", "<b>Defne'nin birinci oka yazabileceği en uygun geçiş ifadesi hangisidir?</b>",
  ["\"Peki bu sorunun nedeni ne?\"", "\"Kısacası\"", "\"Sonuç olarak\"", "\"Son olarak\""], "Neden geçişi.",
  {"B": "Özet.", "C": "Sonuç.", "D": "Kapanış."}, "K2 slayt geçişi"))
S.append(q("Z", ["sütun"], "V04", "", "<b>Grafiğe göre öğrencinin konuşmasıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Dolgu sözcükleri bağlantı ifadelerinden daha sık kullanmıştır; bağlantı ifadelerini artırmalıdır.", "Hiç dolgu sözcük kullanmamıştır.", "En çok \"ayrıca\" ifadesini kullanmıştır.", "\"Sonuç olarak\" ifadesini en çok kullanmıştır."], "Dolgu 9.",
  {"B": "9.", "C": "3.", "D": "1."}, "K3 sütun değerlendirme", tur="grafikli"))
S.append(q("K", ["tren"], "V05", "", "<b>Tren görselinde vagonları birbirine bağlayan halkalar konuşmada neyi temsil eder?</b>",
  ["Bağlantı ifadelerini", "Konuşmacıyı", "Dinleyicileri", "Konuşmanın konusunu"], "Bağlayıcı.",
  {"B": "Lokomotif değil.", "C": "Değil.", "D": "Değil."}, "K4 tren benzetmesi"))
S.append(q("O", ["pasta"], "V06", "", "<b>Grafiğe göre münazarada en çok kullanılan bağlantı ifadesi türü ve örneği hangisidir?</b>",
  ["Ekleme – \"üstelik\"", "Karşıtlık – \"ancak\"", "Sebep-sonuç – \"bu nedenle\"", "Özetleme – \"kısacası\""], "%35.",
  {"B": "%25.", "C": "%25.", "D": "%15."}, "K5 pasta tür", tur="grafikli"))
S.append(q("Z", ["kırık zincir"], "V07", "", "<b>Zincirdeki kırık halka bir konuşma için neyi anlatır?</b>",
  ["Bağlantı ifadesi eksik olduğunda düşünceler arasındaki akışın kopmasını", "Konuşmanın çok iyi olduğunu", "Konuşmacının sesinin kısıldığını", "Dinleyicinin konuşmayı sevdiğini"], "Kopukluk.",
  {"B": "Ters.", "C": "İlgisiz.", "D": "İlgisiz."}, "K6 kırık zincir"))
S.append(q("O", ["radyo"], "V08", "", "<b>Sunucunun ikinci konu kartına geçerken kullanabileceği en uygun ifade hangisidir?</b>",
  ["\"Gelelim ikinci konumuza...\"", "\"Kısacası program bitti.\"", "\"Oysa ilk konu yoktu.\"", "\"Bu nedenle yayını kapatıyoruz.\""], "Geçiş.",
  {"B": "Kapanış.", "C": "Mantıksız.", "D": "Kapanış."}, "K7 konu geçişi"))
S.append(q("K", ["çizgi"], "V10", "", "<b>Grafiğe göre konuşma eğitimi süresince hangi değişim gerçekleşmiştir?</b>",
  ["Dolgu sözcük azalmış, bağlantı ifadesi artmıştır.", "Dolgu sözcük artmış, bağlantı ifadesi azalmıştır.", "İkisi de artmıştır.", "İkisi de değişmemiştir."], "12→3; 3→9.",
  {"B": "Ters.", "C": "Dolgu azaldı.", "D": "Değişti."}, "K8 çizgi değişim", tur="grafikli"))
S.append(q("Z", ["iki panel"], "V11", "", "<b>Zeynep'in soldaki panelde soru işareti, sağdaki panelde tik ile gösterilmesinin nedeni hangisidir?</b>",
  ["Sağda Ali'nin düşüncelerini bağlantı ifadeleriyle birbirine bağladığı için konuşmanın anlaşılır olması", "Solda Ali'nin daha yüksek sesle konuşması", "Sağda Ali'nin konuşmayı kısaltması", "Solda Zeynep'in dinlememesi"], "Bağlantı.",
  {"B": "Bilgi yok.", "C": "Bilgi yok.", "D": "Bilgi yok."}, "K9 bağlı/kopuk"))
S.append(q("O", ["domino"], "V12", "", "<b>Domino görselinin anlattığı ilişkiyi kuran bağlantı ifadesi hangisidir?</b>",
  ["Bu nedenle", "Oysa", "Ayrıca", "Kısacası"], "Sebep-sonuç.",
  {"B": "Karşıtlık.", "C": "Ekleme.", "D": "Özet."}, "K10 domino sebep-sonuç"))
S.append(q("Z", ["gruplu sütun"], "V13", "", "<b>Grafiğe göre bağlantı ifadesi türlerini daha dengeli kullanan konuşmacı ve gerekçesi hangisidir?</b>",
  ["B; ekleme, karşıtlık ve sebep-sonuç ifadelerini eşit sayıda kullandığı için", "A; en çok ekleme ifadesi kullandığı için", "A; toplamda daha çok ifade kullandığı için", "İkisi de aynı dengeyi göstermiştir."], "3-3-3.",
  {"B": "Dengesiz.", "C": "Eşit toplam (8/9).", "D": "Değil."}, "K11 gruplu denge", tur="grafikli"))
S.append(q("K", ["tabela"], "V14", "", "<b>Bitiş bayrağı tabelasının altına konuşmanın sonuç bölümüne geçiş için yazılabilecek en uygun ifade hangisidir?</b>",
  ["Sonuç olarak", "Öncelikle", "Ayrıca", "İlk olarak"], "Sonuç.",
  {"B": "Giriş.", "C": "Gelişme.", "D": "Giriş."}, "K12 sonuç geçişi"))
S.append(q("O", ["hikâye zinciri"], "V15", "Ali: \"Bir gün ormanda kaybolan bir tavşan vardı.\" Sıra Defne'ye geldi; tavşanın karşılaştığı bir zorluğu anlatacak.\n\n", "<b>Defne'nin hikâyeyi sürdürmek için kullanacağı en uygun bağlayıcı hangisidir?</b>",
  ["\"Ancak tavşan, karanlık çökünce yolunu hiç bulamadı.\"", "\"Kısacası hikâye bitti.\"", "\"Sonuç olarak herkes mutlu oldu.\"", "\"Öncelikle hikâyeye başlayalım.\""], "Karşıtlık + sürdürme.",
  {"B": "Erken bitiş.", "C": "Erken sonuç.", "D": "Başlangıç."}, "K13 hikâyede bağlayıcı"))
S.append(t("K", ["işlev"], "\"Spor sağlığımızı korur; ___ ruhsal olarak da bizi rahatlatır.\"\n\n<b>Boşluğa ekleme işlevi gören hangi ifade getirilmelidir?</b>",
  ["üstelik", "oysa", "bu nedenle", "kısacası"], "Ekleme.",
  {"B": "Karşıtlık.", "C": "Sonuç.", "D": "Özet."}, "K14 ekleme"))
S.append(t("O", ["karşıtlık"], "\"Herkes yağmur yağacağını düşünüyordu; ___ gün boyu güneş açtı.\"\n\n<b>Boşluğa getirilmesi gereken bağlantı ifadesi hangisidir?</b>",
  ["oysa", "ayrıca", "bu yüzden", "örneğin"], "Karşıtlık.",
  {"B": "Ekleme.", "C": "Sonuç.", "D": "Örnek."}, "K15 karşıtlık"))
S.append(t("Z", ["öncüllü"], "\"I. Çok çalıştı; bu nedenle sınavı kazandı.\nII. Hava çok güzeldi; oysa dışarı çıkıp piknik yaptık.\nIII. Kitap okumak bilgi verir; ayrıca hayal gücünü geliştirir.\"\n\n<b>Numaralanmış cümlelerin hangilerinde bağlantı ifadesi doğru kullanılmıştır?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II'de karşıtlık yok.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K16 öncüllü doğru kullanım"))
S.append(t("O", ["özetleme"], "<b>Konuşmasının sonunda söylediklerini toparlamak isteyen konuşmacının kullanması gereken ifade hangisidir?</b>",
  ["\"Kısacası\"", "\"Öncelikle\"", "\"Ayrıca\"", "\"Örneğin\""], "Özet.",
  {"B": "Giriş.", "C": "Ekleme.", "D": "Örnek."}, "K17 özetleme ifadesi"))
S.append(t("K", ["hatalı"], "\"Kerem, 'Çok yorulmuştum; üstelik erkenden uyudum.' dedi.\"\n\n<b>Cümlede sebep-sonuç ilişkisinin doğru kurulması için \"üstelik\" yerine hangi ifade kullanılmalıdır?</b>",
  ["bu yüzden", "oysa", "ama", "örneğin"], "Sebep-sonuç.",
  {"B": "Karşıtlık.", "C": "Karşıtlık.", "D": "Örnek."}, "K18 yanlış bağlayıcı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki konuşmalardan hangisinde geçiş ve bağlantı ifadeleri en uygun biçimde kullanılmıştır?</b>",
  ["\"Öncelikle su tasarrufunun neden önemli olduğunu anlatacağım. Su kaynaklarımız giderek azalıyor; bu nedenle her damla değerlidir. Ayrıca tasarruf faturaları da düşürür. Kısacası suyu korumak hepimizin görevidir.\"", "\"Su önemlidir. Oysa su azalıyor. Kısacası fatura. Öncelikle tasarruf.\"", "\"Su tasarrufu şey yani önemli, ııı, işte su azalıyor.\"", "\"Sonuç olarak suyu konuşacağız. Öncelikle konuşmamı bitiriyorum.\""], "Düzenli.",
  {"B": "Karışık.", "C": "Dolgu.", "D": "Ters sıra."}, "K19 doğru kullanım"))
S.append(t("O", ["dolgu"], "<b>Konuşmasında sık sık \"şey\", \"ııı\" diyen bir öğrenciye yapılabilecek en uygun öneri hangisidir?</b>",
  ["Düşünceleri arasında \"ayrıca, bu nedenle, ancak\" gibi bağlantı ifadeleri kullanması", "Daha hızlı konuşması", "Konuşmayı yarıda bırakması", "Daha çok dolgu sözcük kullanması"], "Bağlayıcı.",
  {"B": "Kötüleşir.", "C": "Kaçış.", "D": "Ters."}, "K20 dolgu yerine bağlayıcı"))
O = []
O.append(om("K", "V09", [("a", "Tablonun dört işlev sütununa birer bağlantı ifadesi yazınız.", "Ayrıca; ancak; bu nedenle; kısacası", 8), ("b", "Bu ifadelerden birini kullanan bir cümle kurunuz.", "Uygun cümle", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V02", [("a", "Yapbozun boş parçalarına uygun iki bağlantı ifadesi yazınız.", "Uygun ifadeler", 6), ("b", "Yapboz benzetmesinin konuşmayla ilişkisini açıklayınız.", "Parçalar bağlayıcıyla bütünleşir", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V14", [("a", "Üç tabelanın altına giriş, gelişme ve sonuç geçişleri için birer ifade yazınız.", "Öncelikle; ayrıca/bunun yanında; sonuç olarak", 8), ("b", "Geçiş ifadelerinin dinleyiciye katkısını yazınız.", "Akışı izlemesini sağlar", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V10", [("a", "1. ve 5. haftadaki dolgu ve bağlantı sayılarını yazınız.", "Dolgu 12→3; bağlantı 3→9", 5), ("b", "Bu değişimin konuşmanın akıcılığına etkisini açıklayınız.", "Akıcılık arttı", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Sınıfta \"Kitap okumanın faydaları\" konulu kısa bir konuşma yapacaksınız. Konuşmanızın metnini yazınız. Metninizde giriş, gelişme ve sonuç bölümleri arasında geçiş ifadeleri kullanınız; ayrıca ekleme, karşıtlık, sebep-sonuç ve özetleme işlevli birer bağlantı ifadesine yer veriniz ve kullandığınız ifadelerin altını çiziniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Bölüm geçişleri (12); dört işlevli bağlayıcı (24); tutarlılık (9); yazım (8).", "Metin yok.",
  puan=53, beklenen="Geçiş ve dört işlevli bağlantı ifadesi içeren düzenli konuşma metni.", cevap_mm=140))
bitir(8, K, MET, H, "T8_2_7", "Geçiş ve bağlantı ifadeleri", S, O, kok)
