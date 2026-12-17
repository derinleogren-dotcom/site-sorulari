"""6 · T.Y.6.10 · Yazısında sınıflandırma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.10"; MET = "Yazısında sınıflandırma yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · yazıda sınıflandırma"
ETIKETLI = {}
TARIF = {
 "V01": "Şema: kökte ev simgesi; üç dalda iglo, düz damlı kerpiç ev, dik çatılı kırmızı ahşap ev; altlarında boş satırlar.",
 "V02": "Dağınık kartlar: köpek, kurt, fok, balık, kuş, yavru kurt; altta üç sütun: kar tanesi ve ayak izi, dalga, kuş simgeli.",
 "V03": "İki plan: solda ayak izi, dalga, kar tanesi başlıkları altında ikişer madde; sağda bu simgeler karışık sırayla tek liste.",
 "V04": "Altı kart: iglo, piramit, yel değirmeni, fiyort, kızak, kayık; altta yuvarlak işaretli iki satır, her satırda iki boş kutu.",
 "V05": "Daire grafik, 28 yazı: iklim 10, kıta/ülke 8, yaşam biçimi 6, ölçüt belirtilmemiş 4.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
SM = "Görselde \"Konutlar\" konulu yazı için hazırlanmış bir şema vardır. Kökte ev simgesi bulunur; bu kökten üç dal çıkar: buz bloklarından iglo, toprak/kerpiçten düz damlı ev ve ahşaptan dik çatılı kırmızı ev. Her dalın altında yazı için iki boş satır vardır.\n\n"
KH = "Görselde \"Kutup hayvanları\" yazısı için dağınık kartlar ve üç sütunlu bir tablo vardır. Kartlarda köpek, kurt, fok, balık, uçan kuş ve yavru kurt bulunur. Tablonun sütun başlıklarında sırasıyla kar tanesi ve ayak izi (karada yaşayan), dalga (denizde yaşayan) ve kuş (havada uçan) simgeleri vardır.\n\n"
PL = "Görselde \"Okula gidiş yolları\" konulu iki plan vardır. Soldaki planı yapan Zeynep bilgileri üç başlık altında toplamıştır: ayak izi (kara yolu), dalga (su yolu) ve kar tanesi (karlı yol); her başlığın altında iki madde vardır. Sağdaki planı yapan Emre aynı bilgileri başlık kullanmadan, dalga, ayak izi, kar tanesi simgeleri karışık sırada olacak biçimde tek liste hâlinde yazmıştır.\n\n"
OS = "Görselde üstte altı kart vardır: iglo, piramit, yel değirmeni, fiyort, kızak ve kayık. Altta iki satır vardır; her satırda kartların yerleştirileceği iki boş kutu bulunur. Üstteki satır \"doğal oluşum / insan yapımı\", alttaki satır \"ulaşım aracı / yapı\" ölçütüne göre düzenlenecektir.\n\n"
GR = "Grafikte bir sınıfta \"Farklı Dünyalar\" temasında yazılan 28 yazıda kullanılan sınıflandırma ölçütleri verilmiştir: iklim 10, kıta/ülke 8, yaşam biçimi 6, ölçüt belirtilmemiş 4."
S = []
S.append(Q("K", ["görselli", "şema"], "resim", R + SM + "<b>Şemadaki konutlar hangi ölçüte göre sınıflandırılmıştır?</b>",
  ["Yapım malzemesi", "Büyüklük", "Renk", "Yapılış tarihi"], "A", "Sınıflandırma tek bir ölçüte dayanır.", "Buz, kerpiç, ahşap.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: büyüklük belirtilmemiştir.", "C": "Doğru ama ilgisiz: ölçüt değildir.", "D": "Görsel yanlış okunmuş: tarih yoktur."}, beceri="ölçüt belirleme", mantik="K1 ölçüt", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "şema", "bağlam"], "resim", R + SM + "<b>Şemanın ikinci dalının altına yazılabilecek en uygun cümle hangisidir?</b>",
  ["Sıcak ve kurak bölgelerde evler, ısıyı içeri geçirmeyen kerpiçten yapılır.", "Kutup bölgesinde evler kar bloklarından yapılır.", "Ormanlık bölgelerde ahşap evler yaygındır.", "Bazı evlerin bahçesi geniştir."], "A", "Her dal kendi grubunun bilgisini içerir.", "İkinci dal kerpiç evdir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: birinci daldır.", "C": "Karıştırılan kavram: üçüncü daldır.", "D": "Doğru ama ilgisiz: ölçüt dışıdır."}, beceri="gruba uygun bilgi", mantik="K2 dal", baglam=True, **V("V01")))
S.append(Q("Z", ["görselli", "şema", "öncüllü"], "resim", R + SM + "I. Şemaya göre yazılacak metin, girişten sonra üç bölümden oluşabilir.\nII. Her dal aynı ölçüte göre belirlenmiştir.\nIII. Şemaya taş ev eklemek sınıflandırma ölçütünü bozar.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Malzemeye göre yeni bir dal eklenebilir.", "Taş da bir malzemedir; III yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: taş ölçüte uyar.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K3 öncül", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "gruplama"], "resim", R + KH + "<b>Kartlar sütunlara yerleştirildiğinde \"denizde yaşayan\" sütununa hangileri girer?</b>",
  ["Fok ve balık", "Köpek ve kurt", "Kuş ve balık", "Fok ve yavru kurt"], "A", "Her varlık ölçüte göre tek gruba girer.", "Fok ve balık denizde yaşar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: karada yaşar.", "C": "Karıştırılan kavram: kuş havadadır.", "D": "Karıştırılan kavram: yavru kurt karadadır."}, beceri="gruplama", mantik="K10 gruplama", **V("V02")))
S.append(Q("O", ["görselli", "gruplama", "olumsuz"], "resim", R + KH + "<b>Kartların gruplanmasıyla ilgili aşağıdakilerden hangisi söylenemez?</b>",
  ["Havada uçan grubu en kalabalık gruptur.", "Karada yaşayan grupta üç kart vardır.", "Her kart yalnızca bir sütuna yerleştirilebilir.", "Yavru kurt, kurtla aynı gruba girer."], "A", "Kartlar sayılarak gruplanır.", "Kara 3, deniz 2, hava 1.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: doğrudur.", "C": "Görsel yanlış okunmuş: doğrudur.", "D": "Görsel yanlış okunmuş: doğrudur."}, beceri="olumsuz yargı", mantik="K4 olumsuz", **V("V02")))
S.append(Q("Z", ["görselli", "gruplama", "bağlam"], "resim", R + KH + "Ali, yazısının \"karada yaşayan hayvanlar\" paragrafına şu cümleyi yazmıştır: \"Kurtlar sürü hâlinde avlanır; foklar ise buz üzerinde dinlenir.\"\n\n<b>Ali'nin cümlesindeki sınıflandırma hatası nedir?</b>",
  ["Denizde yaşayan fok, karada yaşayanlar paragrafında anlatılmıştır.", "Kurtlar havada uçan grubuna yazılmıştır.", "Cümlede hiçbir hayvan adı geçmemektedir.", "Kuşlar karada yaşayanlar paragrafına alınmıştır."], "A", "Her paragraf yalnız kendi grubunu anlatır.", "Fok deniz grubundadır.", "Doğru cevap A'dır.",
  {"B": "Metin yanlış okunmuş: kurt doğru yerdedir.", "C": "Metin yanlış okunmuş: hayvan adları vardır.", "D": "Metin yanlış okunmuş: kuş geçmez."}, beceri="hata bulma", mantik="K11 hata", baglam=True, **V("V02")))
S.append(Q("K", ["görselli", "plan karşılaştırma"], "resim", R + PL + "<b>Zeynep'in planının Emre'nin planına göre üstünlüğü hangisidir?</b>",
  ["Benzer bilgiler aynı başlık altında toplandığı için yazı düzenli ve kolay izlenir olur.", "Daha fazla bilgi içerir.", "Başlıkları kullanmadığı için daha kısadır.", "Simgeleri karışık olduğu için daha ilgi çekicidir."], "A", "Sınıflandırma bilgiyi düzenler.", "Üç başlık altında ikişer madde.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: bilgiler aynıdır.", "C": "Karıştırılan kavram: Emre'nin planıdır.", "D": "Ters ilişki: karışıklık okumayı zorlaştırır."}, beceri="plan karşılaştırma", mantik="K5 plan", **V("V03")))
S.append(Q("O", ["görselli", "plan karşılaştırma", "uzun şıklı"], "resim", R + PL + "<b>Emre'nin planını düzeltmesi için yapması gereken hangisidir?</b>",
  ["Maddeleri yol türüne göre üç başlık altında toplamak ve her başlığa yalnız o yola ait bilgileri yazmak", "Listedeki maddeleri alfabetik sıraya koymak ve simgeleri kaldırmak", "Bütün maddeleri tek bir uzun paragrafta birleştirmek", "Listeye yeni ve konuyla ilgisiz maddeler eklemek"], "A", "Düzeltme ölçüte göre gruplamaktır.", "Karışık simgeler gruplanmalıdır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: anlamca gruplamaz.", "C": "Ters ilişki: daha da karışır.", "D": "Doğru ama ilgisiz: sorun çözülmez."}, beceri="plan düzeltme", mantik="K12 düzeltme", **V("V03")))
S.append(Q("Z", ["görselli", "ölçüt seçimi"], "resim", R + OS + "<b>Üstteki satırın \"doğal oluşum\" kutusuna hangi kart yerleştirilmelidir?</b>",
  ["Fiyort", "İglo", "Piramit", "Kızak"], "A", "Doğal oluşum insan eliyle yapılmamıştır.", "Fiyort doğal bir oluşumdur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: insan yapımıdır.", "C": "Karıştırılan kavram: insan yapımıdır.", "D": "Karıştırılan kavram: insan yapımıdır."}, beceri="ölçüte göre yerleştirme", mantik="K6 doğal", sabit_sira=True, **V("V04")))
S.append(Q("K", ["görselli", "ölçüt seçimi", "bağlam"], "resim", R + OS + "<b>Alttaki satırın ölçütüne göre gruplama yapıldığında hangi kart iki kutudan hiçbirine girmez?</b>",
  ["Fiyort", "Kızak", "Kayık", "Yel değirmeni"], "A", "Ölçüt bütün ögeleri kapsamalıdır.", "Fiyort ne ulaşım aracı ne yapıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ulaşım aracıdır.", "C": "Karıştırılan kavram: ulaşım aracıdır.", "D": "Karıştırılan kavram: yapıdır."}, beceri="ölçüt dışı öge", mantik="K7 kapsam", **V("V04")))
S.append(Q("O", ["görselli", "ölçüt seçimi", "öncüllü"], "resim", R + OS + "I. Aynı kartlar farklı ölçütlere göre farklı biçimlerde gruplanabilir.\nII. Üstteki satırda \"insan yapımı\" kutusuna beş kart girer.\nIII. Alttaki satırda \"ulaşım aracı\" kutusuna üç kart girer.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Ölçüt değişince gruplar değişir.", "İnsan yapımı 5; ulaşım aracı 2 (kızak, kayık).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II de doğrudur.", "C": "İşlem hatası: ulaşım aracı ikidir.", "D": "İşlem hatası: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K3b ölçüt öncül", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["grafikli", "ölçüt"], "grafik", GR + "\n\n<b>Grafiğe göre yazıların yüzde kaçında sınıflandırma ölçütü belirtilmemiştir?</b>",
  ["Yaklaşık %14", "%4", "Yaklaşık %21", "%40"], "A", "Değer toplam yazıya bölünür.", "4/28 ≈ %14.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sayı yüzde sanılmıştır.", "C": "Görsel yanlış okunmuş: yaşam biçimidir.", "D": "İşlem hatası: 4/10 alınmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. Yazıların yarısından fazlasında iklim ya da kıta/ülke ölçütü kullanılmıştır.\nII. Yaşam biçimi ölçütünü kullanan yazılar, ölçüt belirtilmeyenlerin iki katıdır.\nIII. Ölçüt belirtilen yazı sayısı 24'tür.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "I, II ve III"], "A", "Değerler hesapla denetlenir.", "18 > 14; 6 ≠ 8; 28 − 4 = 24.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 6, 4'ün iki katı değildir.", "C": "İşlem hatası: II yanlıştır.", "D": "İşlem hatası: II yanlıştır."}, beceri="grafik öncül", mantik="K16 öncül grafik", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "uzun şıklı"], "grafik", GR + "\n\n<b>Grafiğe göre öğretmenin dört öğrenciye vermesi gereken geri bildirim hangisidir?</b>",
  ["Yazınızdaki bilgileri hangi ölçüte göre gruplandırdığınızı belirleyip her grubu ayrı bir paragrafta anlatmalısınız.", "Yazınızda iklim ölçütünü kullandığınız için çok başarılısınız.", "Yazınızdaki bütün grupları birleştirip tek bir paragraf yapmalısınız.", "Yazınızı kısaltarak yalnızca bir ülkeyi anlatmalısınız."], "A", "Ölçütsüz sınıflandırma düzensiz yazı demektir.", "Dört yazıda ölçüt belirtilmemiştir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: iklim kullanan on kişidir.", "C": "Ters ilişki: düzensizliği artırır.", "D": "Doğru ama ilgisiz: sorun ölçüttür."}, beceri="veriye dayalı geri bildirim", mantik="K14 geri bildirim", **V("V05")))
T1 = "Dünyadaki çocuklar okula farklı yollarla gider. Bazıları kara yolunu kullanır: yürür, bisiklete biner ya da otobüse biner. Bazıları su yolunu kullanır: kayıkla ya da teknesiyle nehri geçer. Kutup bölgesindeki bazı çocuklar ise kızakla karların üzerinden kayarak okula ulaşır."
S.append(Q("Z", ["metin", "çıkarım"], "metin", T1 + "\n\n<b>Bu metinde okula gidiş yolları kaç grupta sınıflandırılmıştır?</b>",
  ["3", "2", "4", "6"], "A", "Gruplar ölçüte göre sayılır.", "Kara, su, kar.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: kar yolu atlanmış.", "C": "İşlem hatası: dördüncü grup yoktur.", "D": "Karıştırılan kavram: araçlar sayılmıştır."}, beceri="grup sayısı", mantik="K13 grup sayısı", sabit_sira=True))
T2 = "(I) Kutup halklarının yemekleri genellikle balık ve fok etine dayanır. (II) Akdeniz ülkelerinde zeytinyağı, sebze ve ekmek ön plandadır. (III) Çöl halkları ise hurma ve deve sütünden yararlanır. (IV) Benim en sevdiğim yemek mantıdır."
S.append(Q("K", ["metin", "öncüllü"], "metin", T2 + "\n\n<b>Numaralanmış cümlelerden hangisi paragraftaki sınıflandırmanın ölçütüne uymamaktadır?</b>",
  ["IV", "I", "II", "III"], "A", "Ölçüt bölgeye göre beslenmedir.", "IV kişisel tercihtir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ölçüte uyar.", "C": "Ters ilişki: ölçüte uyar.", "D": "Ters ilişki: ölçüte uyar."}, beceri="ölçüt dışı cümle", mantik="K17 ölçüt dışı"))
T3 = "Sınıflandırma, okurun zihninde bilgileri raflara dizmek gibidir. Yazar her rafa benzer bilgileri koyduğunda okur aradığını kolayca bulur; rafları karıştırdığında ise okur bilgiler arasında kaybolur."
S.append(Q("O", ["metin", "ana fikir"], "metin", T3 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Yazıda bilgileri benzerliklerine göre gruplamak okurun anlamasını kolaylaştırır.", "Okurlar raflı kütüphaneleri sever.", "Yazar bilgilerini karıştırmalıdır.", "Sınıflandırma yalnızca kütüphanelerde yapılır."], "A", "Metin sınıflandırmanın okura katkısını anlatır.", "Raf benzetmesi gruplamadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: benzetmenin gerçek anlamıdır.", "C": "Ters ilişki: karışıklık kaybettirir.", "D": "Aşırı genelleme: benzetmedir."}, beceri="ana fikir", mantik="K5b ana fikir", sabit_sira=True))
T4 = "Deniz, \"Dünyadaki ilginç evler\" konulu yazısında evleri ilk paragrafta yapım malzemesine, ikinci paragrafta renklerine, üçüncü paragrafta ise sahiplerinin mesleklerine göre anlatmıştır."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T4 + "\n\n<b>Deniz'in yazısındaki sorun ve çözümü hangisinde doğru verilmiştir?</b>",
  ["Her paragrafta farklı bir ölçüt kullanmıştır; yazının tamamında tek ve anlamlı bir ölçüt (örneğin malzeme) seçmelidir.", "Paragraf sayısı azdır; aynı bilgileri tekrarlayan yeni paragraflar eklemelidir.", "Konusu çok geniştir; yalnızca tek bir evi anlatmalıdır.", "Ölçüt kullanmıştır; bunun yerine evleri rastgele anlatmalıdır."], "A", "Sınıflandırmada ölçüt birliği korunmalıdır.", "Malzeme, renk, meslek: üç ayrı ölçüt.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: sorun sayı değildir.", "C": "Aşırı genelleme: konu uygundur.", "D": "Ters ilişki: düzen bozulur."}, beceri="ölçüt birliği", mantik="K18 ölçüt birliği", baglam=True))
T5 = "Selin, \"Mevsimlere göre giysiler\" yazısı için şu başlıkları belirlemiştir: kış giysileri, yaz giysileri, bahar giysileri."
S.append(Q("K", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Selin'in sınıflandırmasını tamamlamak için eklemesi gereken başlık hangisidir?</b>",
  ["Sonbahar giysileri", "Spor giysileri", "Okul üniforması", "Pahalı giysiler"], "A", "Sınıflandırma ölçütün bütün gruplarını kapsamalıdır.", "Dördüncü mevsim eksiktir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ölçüt değişir.", "C": "Karıştırılan kavram: ölçüt değişir.", "D": "Karıştırılan kavram: ölçüt değişir."}, beceri="eksik grup", mantik="K8 eksik grup", baglam=True))
T6 = "Hayvanlar beslenme biçimlerine göre üç gruba ayrılır. Otçullar yalnızca bitkiyle, etçiller yalnızca etle beslenir. Hem bitki hem et yiyenlere ise hepçil denir."
S.append(Q("O", ["metin", "çıkarım"], "metin", T6 + "\n\n<b>Bu sınıflandırmaya göre aşağıdakilerden hangisi doğru eşleştirilmiştir?</b>",
  ["Hem balık hem meyve yiyen ayı - hepçil", "Yalnızca ot yiyen geyik - etçil", "Yalnızca et yiyen kurt - otçul", "Hem ot hem et yiyen domuz - otçul"], "A", "Ölçüte göre grup belirlenir.", "Ayı hem et hem bitki yer.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: otçuldur.", "C": "Karıştırılan kavram: etçildir.", "D": "Karıştırılan kavram: hepçildir."}, beceri="gruba yerleştirme", mantik="K19 yerleştirme"))
O = []
O.append(M("K", "resim", R + KH.strip(),
  [("a", "Kartları üç sütuna göre gruplayınız.", "Kara: köpek, kurt, yavru kurt · Deniz: fok, balık · Hava: kuş", 6),
   ("b", "\"Denizde yaşayan kutup hayvanları\" paragrafının ilk iki cümlesini yazınız.", "Fok ve balığı içeren, gruba uygun iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a her grup 2; b her cümle 3.", "Gruplama yapılamamış.", **W("V02")))
O.append(M("O", "resim", R + PL.strip(),
  [("a", "İki plan arasındaki farkı ve Zeynep'in kullandığı ölçütü yazınız.", "Zeynep gruplamış, Emre karışık yazmış · Ölçüt: yol türü (kara, su, kar)", 6),
   ("b", "Emre'nin planı için üç başlık ve her birine bir madde yazınız.", "Kara: yürüyerek · Su: kayıkla · Kar: kızakla", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her başlık 2.", "Planlar karşılaştırılamamış.", **W("V03")))
O.append(M("O", "resim", R + OS.strip(),
  [("a", "Üstteki satırın iki kutusuna girecek kartları yazınız.", "Doğal: fiyort · İnsan yapımı: iglo, piramit, yel değirmeni, kızak, kayık", 6),
   ("b", "Alttaki satır ölçütüne uymayan kartı ve nedenini yazınız.", "Fiyort; ne ulaşım aracı ne yapıdır, doğal oluşumdur.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b kart 2, neden 4.", "Kartlar yerleştirilememiş.", **W("V04")))
O.append(M("Z", "grafik", GR,
  [("a", "En çok ve en az kullanılan ölçütü yazınız.", "En çok: iklim (10) · En az: ölçüt belirtilmemiş (4) / ölçüt olarak yaşam biçimi (6)", 5),
   ("b", "\"Farklı Dünyalar\" yazısı için iklim dışında bir ölçüt önerip bu ölçüte göre üç grup yazınız.", "Örnek: Yaşam biçimi · göçebe, köylü, kentli", 6)],
  "a ve b doğru: 11 puan.", "a 5; b ölçüt 2, gruplar 4.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Farklı ülkelerde çocuk oyunları\" konulu bir yazı yazınız. Yazmadan önce oyunları sınıflandırmak için bir ölçüt seçiniz (oynandığı yer, oyuncu sayısı, kullanılan araç vb.) ve bu ölçüte göre en az üç grup belirleyiniz. Yazınızda her grubu ayrı bir paragrafta, en az birer örnekle anlatınız; giriş paragrafında hangi ölçütü kullandığınızı belirtiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ölçütün girişte belirtilmesi 8; ölçüt birliği 10; üç grup 9; her gruba örnek 9; her grubun ayrı paragrafta olması 6; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Ölçütü girişte belirtilmiş, en az üç grubu ayrı paragraflarda örnekleriyle anlatan en az 8 cümlelik sınıflandırma yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y10", "Yazıda Sınıflandırma", S, O, kok)
