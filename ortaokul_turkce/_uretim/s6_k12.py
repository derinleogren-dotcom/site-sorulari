"""6 · T.K.6.12 · Konuşmasında karşılaştırma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.12"; MET = "Konuşmasında karşılaştırma yapabilme"
H = "2. Tema Millî Kültürümüz · 7-12. hafta · konuşmada karşılaştırma"
ETIKETLI = {"V03": None}
TARIF = {
 "V01": "İkiye bölünmüş perde: solda ok-yay, çadır, at; sağda siper, top, kağnı; Emre perdeyi gösteriyor; altta terazi biçimli ayak.",
 "V02": "Solda eski radyo, sağda akıllı telefon; ortada dört ölçüt satırı (cetvel, hoparlör, göz, yürüyen insan) ve her satırda boş daire.",
 "V03": "İki numaralı panel: 1'de Can elinde mektup ve telefon, üstte ampuller; 2'de Defne yalnız telefon tutuyor, üstte soru işaretleri.",
 "V04": "İki sütunlu tablo: köy ve şehir görüntüleri; satırlar: ulaşım (kağnı / minibüs), eğlence (çalgıcı / tablet), iş (harman / baretli işçi), komşuluk (yan yana sohbet eden iki kişi / iki kişi).",
 "V05": "Gruplanmış sütun grafik: karşılaştırma ifadelerinin kullanım sayısı: daha Ali 2 Zeynep 5; en Ali 1 Zeynep 3; -e göre Ali 0 Zeynep 2; oysa Ali 1 Zeynep 2.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
PR = "Görselde Emre, ikiye bölünmüş bir perdenin önünde konuşmaktadır. Perdenin solunda Malazgirt Savaşı'nı (1071) temsil eden ok-yay, çadır ve at; sağında Büyük Taarruz'u (1922) temsil eden siper, top ve kağnı vardır. Perdenin ayağı terazi biçimindedir.\n\n"
OL = "Görselde Ece'nin \"Eski radyo ile akıllı telefon\" konulu karşılaştırma konuşması için hazırladığı kart vardır. Solda eski bir radyo, sağda bir akıllı telefon bulunur. Ortada dört ölçüt satırı vardır: cetvel (boyut), hoparlör (ses), göz (görüntü), yürüyen insan (taşınabilirlik). Her satırın yanında boş bir daire vardır.\n\n"
IK = "Görselde iki öğrenci \"Haberleşmenin dünü ve bugünü\" konusunda konuşmaktadır. 1. panelde Can bir elinde eski bir mektup, diğer elinde telefon tutmaktadır; dinleyicilerin üstünde ampuller yanmaktadır. 2. panelde Defne elinde yalnızca bir telefon tutmaktadır; dinleyicilerin üstünde soru işaretleri vardır.\n\n"
TB = "Görselde Ayşe'nin \"Köy hayatı ve şehir hayatı\" konuşması için hazırladığı tablo vardır. Sol sütun köyü, sağ sütun şehri gösterir. Satırlar ve simgeler şöyledir: ulaşım (köy: kağnı, şehir: minibüs); eğlence (köy: çalgı çalan bir köylü, şehir: tablet); iş (köy: harman, şehir: baretli fabrika işçisi); komşuluk (köy: yan yana oturup sohbet eden iki komşu, şehir: kısa bir selamlaşma yapan iki kişi).\n\n"
G1 = "Grafikte Ali ile Zeynep'in sınıfta yaptıkları karşılaştırma konuşmalarında \"daha\", \"en\", \"-e göre\" ve \"oysa\" ifadelerini kaç kez kullandıkları verilmiştir."
S = []
S.append(Q("K", ["görselli", "sunum", "teknik"], "resim", R + PR + "<b>Emre'nin perdeyi bu biçimde düzenlemesinin konuşmasına katkısı nedir?</b>",
  ["İki savaşın benzer ve farklı yönlerini dinleyicilerin yan yana görerek karşılaştırmasını sağlamak", "Yalnızca Malazgirt Savaşı'nı anlatmak", "Konuşmasını kısaltmak", "Dinleyicilerin dikkatini dağıtmak"], "A", "Karşılaştırma iki ögenin yan yana konmasıyla yapılır.", "Bölünmüş perde ve terazi karşılaştırmayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Aşırı daraltma: iki savaş vardır.", "C": "Doğru ama ilgisiz: süreyle ilgisizdir.", "D": "Ters ilişki: odaklanmayı sağlar."}, beceri="karşılaştırma sunumu", mantik="K6 katkı", **V("V01")))
S.append(Q("O", ["görselli", "sunum", "cümle"], "resim", R + PR + "<b>Emre'nin perdedeki görsellere dayanarak kurabileceği karşılaştırma cümlesi hangisidir?</b>",
  ["\"Malazgirt'te ordumuz ok, yay ve atlarla savaşırken Büyük Taarruz'da top ve siperler kullanılmıştır.\"", "\"Malazgirt Savaşı 1071'de yapılmıştır.\"", "\"Top çok ağır bir silahtır.\"", "\"Kağnılar öküzlerle çekilir.\""], "A", "Karşılaştırma cümlesinde iki öge birlikte değerlendirilir.", "İki savaşın silahları karşılaştırılmıştır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek ögeye ait bilgidir.", "C": "Eksik adım: tek ögeye ait bilgidir.", "D": "Eksik adım: tek ögeye ait bilgidir."}, beceri="karşılaştırma cümlesi", mantik="K7 uygulama", **V("V01")))
S.append(Q("Z", ["görselli", "sunum", "benzerlik"], "resim", R + PR + "<b>İki savaş arasındaki benzerliği vurgulayan cümle hangisidir?</b>",
  ["\"İki savaşta da milletimiz vatanı için büyük bir azimle savaşmış ve zafer kazanmıştır.\"", "\"Malazgirt'te at, Büyük Taarruz'da kağnı kullanılmıştır.\"", "\"Büyük Taarruz'da top vardı, Malazgirt'te yoktu.\"", "\"İki savaş arasında yüzyıllar vardır.\""], "A", "Karşılaştırma benzerlik ve farklılıkları kapsar.", "A, ortak noktayı belirtir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: farklılıktır.", "C": "Karıştırılan kavram: farklılıktır.", "D": "Karıştırılan kavram: farklılıktır."}, beceri="benzerlik belirleme", mantik="K5 benzerlik", **V("V01")))
S.append(Q("K", ["görselli", "ölçüt", "kavram"], "resim", R + OL + "<b>Kartın ortasındaki dört simgenin karşılaştırmadaki işlevi nedir?</b>",
  ["İki nesnenin hangi yönlerden karşılaştırılacağını gösteren ölçütleri belirlemek", "İki nesnenin fiyatlarını göstermek", "Konuşmanın süresini belirlemek", "Hangi nesnenin daha güzel olduğunu söylemek"], "A", "Karşılaştırma belli ölçütlere göre yapılır.", "Boyut, ses, görüntü ve taşınabilirlik ölçütlerdir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: fiyat simgesi yoktur.", "C": "Doğru ama ilgisiz: süre simgesi yoktur.", "D": "Karıştırılan kavram: kişisel beğenidir."}, beceri="ölçüt belirleme", mantik="Tip2 ölçüt", **V("V02")))
S.append(Q("O", ["görselli", "ölçüt", "uygulama"], "resim", R + OL + "<b>Ece'nin göz simgeli ölçüte göre kurabileceği en uygun cümle hangisidir?</b>",
  ["\"Radyo yalnızca ses iletirken telefonda görüntü de izleyebiliriz.\"", "\"Telefon radyodan daha küçüktür.\"", "\"Telefonu cebimizde taşıyabiliriz.\"", "\"Radyonun sesi daha boğuktur.\""], "A", "Her cümle ilgili ölçüte göre kurulur.", "Göz simgesi görüntü ölçütüdür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: boyut ölçütüdür.", "C": "Karıştırılan kavram: taşınabilirlik ölçütüdür.", "D": "Karıştırılan kavram: ses ölçütüdür."}, beceri="ölçüte göre cümle", mantik="K10 ölçüt uygulama", **V("V02")))
S.append(Q("Z", ["görselli", "iki öge", "karşılaştırma"], "resim", R + IK + "<b>Dinleyicilerin 2. panelde kafasının karışmasının nedeni nedir?</b>",
  ["Defne'nin karşılaştırma için gereken ikinci ögeyi konuşmasına katmaması", "Defne'nin çok yüksek sesle konuşması", "Can'ın daha uzun konuşması", "Telefonun konuyla ilgisiz olması"], "A", "Karşılaştırma en az iki öge gerektirir.", "Defne yalnız telefonu anlatmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ses bilgisi yoktur.", "C": "Doğru ama ilgisiz: başka paneldir.", "D": "Ters ilişki: konuyla ilgilidir."}, beceri="eksik ögeyi belirleme", mantik="K3 eksik öge", **V("V03")))
S.append(Q("K", ["görselli", "iki öge", "öneri"], "resim", R + IK + "<b>Defne'nin konuşmasını düzeltmesi için en uygun öneri hangisidir?</b>",
  ["Eski haberleşme araçlarından birini de ekleyip telefonla benzer ve farklı yönlerini anlatmak", "Telefonu daha ayrıntılı anlatmak", "Konuşmasını hiç yapmamak", "Dinleyicilere telefon dağıtmak"], "A", "Karşılaştırma için ikinci öge eklenmelidir.", "Konu dünü ve bugünü karşılaştırmayı gerektirir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yine tek ögedir.", "C": "Ters ilişki: sorun çözülmez.", "D": "Doğru ama ilgisiz: anlamsızdır."}, beceri="düzeltme önerisi", mantik="K9 öneri", **V("V03")))
S.append(Q("O", ["görselli", "tablo", "okuma"], "resim", R + TB + "<b>Tabloda köy ve şehir hayatı arasındaki farkın en belirgin biçimde \"insan ilişkileri\" bakımından gösterildiği satır hangisidir?</b>",
  ["Komşuluk", "Ulaşım", "Eğlence", "İş"], "A", "Tablo satırları ölçütleri gösterir.", "İnsan ilişkileri komşuluk satırındadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: taşıt ölçütüdür.", "C": "Karıştırılan kavram: boş zaman ölçütüdür.", "D": "Karıştırılan kavram: meslek ölçütüdür."}, beceri="tablo okuma", mantik="K11 tablo", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "tablo", "öncüllü"], "resim", R + TB + "I. Tabloda köy ve şehir hayatı dört ölçüte göre karşılaştırılmıştır.\nII. Ulaşım satırı, köyde daha yavaş, şehirde daha hızlı araçlar kullanıldığını düşündürür.\nIII. Tablo, şehir hayatının her yönden daha iyi olduğunu gösterir.\n\n<b>Numaralanmış yargılardan hangileri tabloya dayanılarak söylenebilir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar tabloya dayanmalıdır.", "Dört satır vardır (I); kağnı/minibüs (II); tabloda üstünlük yargısı yoktur (III).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III tabloya dayanmaz.", "D": "Aşırı genelleme: III tabloya dayanmaz."}, beceri="tablo yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
S.append(Q("K", ["görselli", "tablo", "cümle"], "resim", R + TB + "<b>Ayşe'nin tablonun komşuluk satırına dayanarak kurabileceği en uygun karşılaştırma cümlesi hangisidir?</b>",
  ["\"Köyde komşular kapı önünde uzun uzun sohbet ederken şehirde çoğu zaman kısa bir selamla yetiniliyor.\"", "\"Şehirde minibüsle ulaşım daha hızlıdır.\"", "\"Köyde harman zamanı çok yoğun çalışılır.\"", "\"Şehirde insanlar tablette oyun oynar.\""], "A", "Karşılaştırma ilgili ölçüte göre yapılır.", "Komşuluk satırı ilişkiyi karşılaştırır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ulaşım satırıdır.", "C": "Eksik adım: tek ögedir.", "D": "Eksik adım: tek ögedir."}, beceri="tablodan cümle", mantik="K7b cümle kurma", **V("V04")))
S.append(Q("O", ["grafikli", "ifadeler", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre Zeynep'in kullandığı karşılaştırma ifadelerinin toplamı Ali'ninkinden kaç fazladır?</b>",
  ["8", "4", "12", "6"], "A", "Toplamlar bulunup çıkarılır.", "Zeynep 5+3+2+2 = 12; Ali 2+1+0+1 = 4; 12 − 4 = 8", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Ali'nin toplamıdır.", "C": "Karıştırılan kavram: Zeynep'in toplamıdır.", "D": "İşlem hatası: hesap eksiktir."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "ifadeler", "yorum"], "grafik", G1 + "\n\n<b>Grafiğe göre Ali'nin konuşmasında hiç kullanmadığı ifade ve bu ifadeyle kurulabilecek bir cümle hangisidir?</b>",
  ["\"-e göre\": \"Mektuba göre telefon çok daha hızlıdır.\"", "\"daha\": \"Telefon daha hızlıdır.\"", "\"oysa\": \"Mektup yavaştır, oysa telefon hızlıdır.\"", "\"en\": \"En hızlı araç telefondur.\""], "A", "Değeri 0 olan ifade bulunur.", "Ali'nin \"-e göre\" değeri 0'dır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 2 kez kullanmıştır.", "C": "Grafik okuma hatası: 1 kez kullanmıştır.", "D": "Grafik okuma hatası: 1 kez kullanmıştır."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("K", ["grafikli", "ifadeler", "öneri"], "grafik", G1 + "\n\n<b>Grafiğe göre Ali'ye verilebilecek en uygun öneri hangisidir?</b>",
  ["Karşılaştırma yaparken \"-e göre, oysa, daha\" gibi ifadeleri daha çeşitli ve sık kullanmak", "Karşılaştırma ifadelerini hiç kullanmamak", "Yalnızca \"en\" ifadesini kullanmak", "Konuşmasını Zeynep'inkinden kısa tutmak"], "A", "Karşılaştırma ifadeleri konuşmayı açık kılar.", "Ali bu ifadeleri az kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: daha da azalır.", "C": "Aşırı daraltma: çeşitlilik gerekir.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="veriye dayalı öneri", mantik="K13 öneri", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıfta \"Geleneksel çocuk oyunları ile dijital oyunlar\" konusunda konuşma yapan Eren, önce iki oyun türünü tanıtmış; ardından oynandığı yer, oyuncu sayısı ve bedene etkisi bakımından ikisini karşılaştırmış; \"Saklambaç sokakta birçok arkadaşla oynanırken dijital oyunlar çoğu zaman evde, ekran başında oynanıyor.\" gibi cümleler kurmuş; sonunda da \"İki oyun türünün de eğlendirdiği doğru, ancak geleneksel oyunlar hem bedenimizi hem dostluklarımızı daha çok güçlendiriyor.\" diyerek sözünü bitirmiştir.\n\n<b>Eren'in karşılaştırma yapmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["İki ögeyi belirli ölçütlere göre karşılaştırmış, benzerlik ve farklılıkları karşılaştırma ifadeleriyle açıkça belirtmiş ve bir sonuca ulaşmıştır.", "Yalnızca dijital oyunları anlatmış, geleneksel oyunlardan hiç söz etmeden konuşmasını sonuçsuz bırakmıştır.", "İki oyun türünü hiçbir ölçüt belirlemeden, rastgele bilgilerle ve karşılaştırma ifadesi kullanmadan anlatmıştır.", "Konuşmasında yalnızca benzerliklere yer vermiş, iki oyun türü arasındaki farklara hiç değinmemiştir."], "A", "İyi karşılaştırma; ölçüt, benzerlik-farklılık, ifade ve sonuç içerir.", "Eren bunların hepsini kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: iki öge vardır.", "C": "Ters ilişki: ölçüt ve ifade vardır.", "D": "Ters ilişki: farklılıklar vardır."}, beceri="karşılaştırmayı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Eskiden mektupların ulaşması haftalar sürerdi; ---- bugün bir mesaj saniyeler içinde dünyanın öbür ucuna ulaşıyor.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["oysa", "çünkü", "bu yüzden", "örneğin"], "A", "Karşıtlık bildiren karşılaştırma ifadesi kullanılır.", "İki durum arasında karşıtlık vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: neden bildirir.", "C": "Karıştırılan kavram: sonuç bildirir.", "D": "Karıştırılan kavram: örnek bildirir."}, beceri="karşılaştırma ifadesi", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "karşılaştırma", "ayırt etme"], "metin", "<b>Aşağıdaki cümlelerden hangisinde karşılaştırma <u>yapılmamıştır</u>?</b>",
  ["\"Kilim, ince yünlerin dokunmasıyla elde edilen bir el sanatıdır.\"", "\"Kilim halıya göre daha ince ve hafiftir.\"", "\"Halı kalın ve havlıdır, oysa kilim düz dokunur.\"", "\"El dokuması kilimler, makine dokumalarından daha dayanıklıdır.\""], "A", "Karşılaştırmada iki öge birlikte değerlendirilir.", "A, tek ögeyi tanımlar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: \"-e göre, daha\" vardır.", "C": "Ters ilişki: \"oysa\" vardır.", "D": "Ters ilişki: \"daha\" vardır."}, beceri="karşılaştırma olmayanı ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("O", ["metin", "karşılaştırma", "sıralama"], "metin", "I. Karşılaştırılacak iki ögeyi belirlemek\nII. Benzerlik ve farklılıkları ölçütlere göre listelemek\nIII. Karşılaştırma ölçütlerini seçmek\nIV. Karşılaştırmadan bir sonuç çıkarıp konuşmayı bitirmek\n\n<b>Karşılaştırma konuşmasına hazırlanma adımları doğru sırayla hangisidir?</b>",
  ["I - III - II - IV", "II - I - III - IV", "I - II - III - IV", "IV - I - III - II"], "A", "Karşılaştırma planlı yapılır.", "Ögeler, ölçütler, liste, sonuç.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ögeler ve ölçütler belirlenmeden liste yapılamaz.", "C": "Karıştırılan kavram: ölçüt listeden önce seçilir.", "D": "Ters ilişki: sonuç sondadır."}, beceri="hazırlık sırası", mantik="K9b sıralama", sabit_sira=True))
S.append(Q("Z", ["metin", "karşılaştırma", "hata"], "metin", "Bir öğrenci \"Ayran ile limonata\" karşılaştırmasında şöyle demiştir: \"Ayran bizim millî içeceğimizdir. Limonata da bazı ülkelerde sevilir. Ben dün parkta top oynadım.\"\n\n<b>Bu karşılaştırmadaki en önemli eksiklik hangisidir?</b>",
  ["İki içeceği ortak bir ölçüte göre karşılaştırmaması ve konu dışı bir cümle eklemesi", "Çok fazla karşılaştırma ifadesi kullanması", "İki içeceği aynı ölçüte göre karşılaştırması", "Konuşmayı çok uzun tutması"], "A", "Karşılaştırma ortak ölçütle yapılır, konu dışına çıkılmaz.", "Ölçüt yoktur; top oynama konu dışıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hiç kullanmamıştır.", "C": "Ters ilişki: ölçüt yoktur.", "D": "Ters ilişki: kısa bir konuşmadır."}, beceri="hatayı belirleme", mantik="K4 hata"))
S.append(Q("K", ["metin", "karşılaştırma", "seçim"], "metin", "Hakan, \"Türk kahvesi ile çay\" karşılaştırması yapacaktır.\n\n<b>Hakan'ın seçeceği en uygun karşılaştırma ölçütleri hangisidir?</b>",
  ["Hazırlanış biçimi, içildiği durumlar, kültürümüzdeki yeri", "Fincanın rengi, Hakan'ın en sevdiği renk, dünkü hava", "Yalnızca kahvenin tarihi", "Çayın hangi bardakta satıldığı ve bardağın fiyatı"], "A", "Ölçütler iki ögede de karşılaştırılabilir ve konuyla ilgili olmalıdır.", "A'daki ölçütler iki içecek için de geçerlidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: konu dışıdır.", "C": "Aşırı daraltma: tek ögedir.", "D": "Doğru ama ilgisiz: içecekle ilgisizdir."}, beceri="ölçüt seçimi", mantik="Tip2b ölçüt seçimi", baglam=True))
S.append(Q("O", ["metin", "karşılaştırma", "çıkarım"], "metin", "\"Dedemin çocukluğunda radyo, bütün mahallenin toplandığı bir kahvehanede dinlenirdi; bugün ise herkes kendi telefonunda, kendi odasında istediğini dinliyor.\"\n\n<b>Bu karşılaştırmadan çıkarılabilecek en uygun sonuç hangisidir?</b>",
  ["Teknoloji geliştikçe dinleme alışkanlıkları ortak etkinlikten bireysel etkinliğe dönüşmüştür.", "Radyolar artık hiç dinlenmemektedir.", "Kahvehaneler tamamen kapanmıştır.", "Telefonlar radyodan daha ucuzdur."], "A", "Karşılaştırmadan genel bir sonuç çıkarılır.", "Toplu dinleme bireysel dinlemeye dönüşmüştür.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: metinde yoktur.", "C": "Aşırı genelleme: metinde yoktur.", "D": "Doğru ama ilgisiz: fiyattan söz edilmez."}, beceri="sonuç çıkarma", mantik="K4b sonuç"))
O = []
O.append(M("K", "resim", R + PR.strip(),
  [("a", "Perdede karşılaştırılan iki savaşın görsel ögelerini yazınız.", "Malazgirt: ok-yay, çadır, at · Büyük Taarruz: siper, top, kağnı", 6),
   ("b", "İki savaş arasında bir benzerlik ve bir farklılık cümlesi kurunuz.", "Benzerlik: İkisinde de vatan için zafer kazanıldı. · Farklılık: Malazgirt'te ok-yay, Büyük Taarruz'da top kullanıldı.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her cümle 3.", "Karşılaştırma yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + OL.strip(),
  [("a", "Karttaki dört karşılaştırma ölçütünü yazınız.", "Boyut · ses · görüntü · taşınabilirlik", 6),
   ("b", "Bu ölçütlerden ikisine göre radyo ile telefonu karşılaştıran birer cümle yazınız.", "Örnek: Telefon radyodan daha küçüktür. · Radyo yalnız ses iletir, oysa telefonda görüntü de vardır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her ölçüt 1,5; b'de her cümle 3.", "Ölçütler belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "İki öğrencinin karşılaştırma ifadelerini kullanma toplamlarını yazınız.", "Ali: 4 · Zeynep: 12", 6),
   ("b", "\"oysa\" ve \"-e göre\" ifadeleriyle birer karşılaştırma cümlesi kurunuz.", "Örnek: Köyde hava temizdir, oysa şehirde kirlidir. · Kağnıya göre minibüs çok daha hızlıdır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her toplam 3; b'de her cümle 3.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + TB.strip(),
  [("a", "Tablodaki dört karşılaştırma ölçütünü yazınız.", "Ulaşım · eğlence · iş · komşuluk", 5),
   ("b", "İki ölçüte göre köy ve şehir hayatını karşılaştıran birer cümle yazınız.", "Örnek: Köyde ulaşım kağnıyla yavaş, şehirde minibüsle hızlıdır. · Köyde komşular uzun sohbet eder, oysa şehirde kısa bir selamla yetinilir.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her cümle 3.", "Tablo okunamamış.", **W("V04")))
O.append(M("Z", "metin", "\"Dedelerimizin bayramları ile bugünün bayramları\" konusunda sınıfta karşılaştırma konuşması yapacağınızı düşününüz. Konuşmanızın metnini yazınız. Metninizde en az üç karşılaştırma ölçütü (örneğin bayram hazırlıkları, ziyaretler, ikramlar) belirleyiniz; her ölçütte benzerlik ya da farklılıkları \"daha, -e göre, oysa, ise\" gibi ifadelerle anlatınız ve karşılaştırmanızdan bir sonuç çıkararak konuşmanızı bitiriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki ögenin tanıtılması 6; üç ölçüt (her biri 6) 18; karşılaştırma ifadeleri 10; sonuç 9; en az 8 cümle 5; yazım-noktalama 5.", "Metin yazılmamış.",
  puan=53, beklenen="Üç ölçüte göre benzerlik ve farklılıkları karşılaştırma ifadeleriyle anlatan ve bir sonuçla biten en az 8 cümlelik konuşma metni.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K12", "Konuşmada Karşılaştırma", S, O, kok)
