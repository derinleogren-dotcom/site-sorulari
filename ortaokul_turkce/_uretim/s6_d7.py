"""6 · T.D.6.7 · Dinlediğinin/izlediğinin derin anlamını belirlemeye yönelik basit çıkarımlar yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.7"; MET = "Dinlediğinin/izlediğinin derin anlamını belirlemeye yönelik basit çıkarımlar yapabilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · dinlediğinden basit çıkarım"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.7/"
ETIKETLI = {}
TARIF = {
 "V01": "Video karesi: yoğun kar altında yaşlı bir kadın, öküzlerin çektiği sandık yüklü kağnının yanında yürüyor.",
 "V02": "Film şeridi, üç kare: 1 ahırda at, yerde beyaz bir parça; 2 at karlı yolda ilerliyor; 3 at cephedeki bir askerin yanına varmış, yanında sandıklar.",
 "V03": "Sınıfta projeksiyonda okul bahçesinde bayrağın göndere çekilişi; izleyen üç öğrenci ayakta, hazır olda perdeye bakıyor.",
 "V04": "Gece, karlı ve yıldızlı; çadırın önünde nöbet tutan asker; çadırın içindeki masada bir mektup, küçük bir fotoğraf ve yanan fener.",
 "V05": "Köy meydanında yüklü kağnı; yanında bir çocuk, bir kadın ve elini uzatan bir dede; yerde sandık; gökyüzünde aynı yöne giden kırmızı ok.",
 "G01": "Sütun grafik: belgeseli izleyen öğrencilerin nineye ilişkin çıkarımları: kararlılık 12, fedakârlık 9, yorgunluk 5, korku 2.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D7_G01.png", ["Kararlılık", "Fedakârlık", "Yorgunluk", "Korku"], [12, 9, 5, 2], "Nineye ilişkin çıkarımlar", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
NN = "Belgeselde yoğun kar altında yaşlı bir kadın, mermi sandıklarıyla yüklü bir kağnının yanında yürümektedir. Anlatıcı şöyle der: \"Kar dizlerine kadar çıkmıştı. Ayşe Nine bir an bile durmadı; sandıklar cepheye ulaşmalıydı.\"\n\n"
AT = "Hikâyenin film şeridinde üç kare vardır: 1'de ahırda huzursuz bir at, 2'de karlı yolda yalnız ilerleyen at, 3'te cephedeki bir askerin yanına varmış at. Anlatıcı şöyle der: \"Sahibi cepheye gittiğinden beri Kır At yemini yemiyordu. Bir gece ipini kopardı. Günler sonra cephede, sahibinin bölüğünün yanında görüldü.\"\n\n"
BY = "Sınıfta bayrağın göndere çekildiği bir video izlenmektedir. Video başlayınca Ali, Zeynep ve Can kimse söylemeden ayağa kalkıp hazır olda perdeye bakmaya başlamıştır.\n\n"
NB = "Filmde karlı ve yıldızlı bir gecede bir asker çadırın önünde nöbet tutmaktadır. Çadırın içindeki masada yarım kalmış bir mektup, küçük bir çocuk fotoğrafı ve yanan bir fener vardır. Asker ara sıra çadıra dönüp bakmakta, sonra yeniden nöbet yerine dönmektedir.\n\n"
KY = "Belgeselde köy meydanında kadınlar, çocuklar ve yaşlılar kağnılara sandık yüklemektedir. Bir dede elindeki çuvalı uzatmakta, küçük bir çocuk sandıkları taşımaya çalışmaktadır. Gökyüzündeki ok, herkesin cepheye doğru yöneldiğini göstermektedir.\n\n"
G1 = "Grafikte, Ayşe Nine'nin anlatıldığı belgeseli izleyen 28 öğrencinin nineye ilişkin yaptığı çıkarımlar ve öğrenci sayıları verilmiştir."
S = []
S.append(Q("K", ["görselli", "tutum", "çıkarım"], "resim", R + NN + "<b>Ayşe Nine'nin davranışından onun hangi özelliğine ulaşılabilir?</b>",
  ["Kararlılık ve fedakârlık", "Korku ve kararsızlık", "Tembellik ve isteksizlik", "Bencillik ve öfke"], "A", "Derin anlam, davranışlardan çıkarılır.", "Dizine kadar kara rağmen durmadan yürümesi kararlılığı ve fedakârlığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: durmamıştır.", "C": "Ters ilişki: yorulmadan yürümektedir.", "D": "Ters ilişki: başkaları için çalışmaktadır."}, beceri="karakter çıkarımı", mantik="K6 tutum", **V("V01")))
S.append(Q("O", ["görselli", "neden", "çıkarım"], "resim", R + NN + "<b>Anlatıcının \"sandıklar cepheye ulaşmalıydı\" sözünden hangi çıkarım yapılabilir?</b>",
  ["Cephedeki askerlerin bu sandıklara çok ihtiyaç duyduğu", "Sandıkların çok hafif olduğu", "Kağnının yeni yapıldığı", "Ninenin cepheye taşınmak istediği"], "A", "Basit çıkarım, söylenenin arkasındaki anlamı bulmaktır.", "\"Ulaşmalıydı\" zorunluluk bildirir; askerlerin ihtiyacını gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Karıştırılan kavram: taşınan sandıklardır."}, beceri="sözden çıkarım", mantik="K4 çıkarım", **V("V01")))
S.append(Q("K", ["görselli", "karakter", "değerlendirme"], "resim", R + AT + "<b>Kır At'ın davranışlarından ona yüklenebilecek en uygun özellik hangisidir?</b>",
  ["Sahibine bağlılık, sadakat", "Korkaklık", "İnatçılık ve yaramazlık", "Tembellik"], "A", "Hayvan kahramanların davranışları da çıkarımla yorumlanır.", "Sahibinden ayrılınca yememesi ve günlerce yürüyüp ona ulaşması bağlılığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tek başına zor bir yolculuk yapmıştır.", "C": "Karıştırılan kavram: ip koparma yaramazlık değildir.", "D": "Ters ilişki: günlerce yürümüştür."}, beceri="karakter özelliği", mantik="K13b değerlendirme", **V("V02")))
S.append(Q("O", ["görselli", "neden", "sonuç"], "resim", R + AT + "<b>Kır At'ın ipini koparmasının en olası nedeni nedir?</b>",
  ["Sahibinin yanına gitmek istemesi", "Ahırın çok sıcak olması", "Yeni bir ahır araması", "Karlı yolları sevmesi"], "A", "Neden-sonuç ilişkisi dinlenenden çıkarılır.", "Sahibi gittikten sonra yememiş, sonunda sahibinin bölüğüne varmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Ters ilişki: cepheye gitmiştir.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="neden çıkarımı", mantik="K2 neden", **V("V02")))
S.append(Q("O", ["görselli", "duygu", "ipucu"], "resim", R + BY + "<b>Öğrencilerin hangi davranışı, bayrağa karşı duydukları saygıyı en açık biçimde gösterir?</b>",
  ["Kimse söylemeden kendiliğinden ayağa kalkıp hazır olda durmaları", "Videoyu sınıfta izlemeleri", "Perdeye yakın durmaları", "Üç kişi olmaları"], "A", "Duygu, kendiliğinden yapılan davranışlardan çıkarılır.", "Kimse söylemeden ayağa kalkmak içten gelen saygıyı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ortam bilgisidir.", "C": "Doğru ama ilgisiz: konum bilgisidir.", "D": "Doğru ama ilgisiz: sayı bilgisidir."}, beceri="duygu ipucu", mantik="K4c görsel ipucu", **V("V03")))
S.append(Q("Z", ["görselli", "duygu", "olumsuz"], "resim", R + BY + "<b>Bu durumdan hareketle öğrenciler için aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Videodan sıkıldıkları için ayağa kalkmışlardır.", "Bayrağa karşı saygı duymaktadırlar.", "Görüntüden etkilenmişlerdir.", "Milli değerlere önem vermektedirler."], "A", "Olumsuz soruda davranışla çelişen çıkarım bulunur.", "Hazır olda perdeye bakmak sıkılmayı değil saygıyı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çıkarılabilir.", "C": "Ters ilişki: çıkarılabilir.", "D": "Ters ilişki: çıkarılabilir."}, beceri="yanlış çıkarımı bulma", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "duygu", "ipucu"], "resim", R + NB + "<b>Çadırın içindeki hangi ögeler, askerin ailesini özlediğini düşündürür?</b>",
  ["Yarım kalmış mektup ve küçük çocuk fotoğrafı", "Yanan fener ve masa", "Kar ve yıldızlar", "Çadırın ipleri"], "A", "Görseldeki nesneler duyguya ipucu verir.", "Mektup ve fotoğraf, uzaktaki aileyle bağı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ortam ögesidir.", "C": "Doğru ama ilgisiz: hava durumudur.", "D": "Doğru ama ilgisiz: ayrıntıdır."}, beceri="özlem ipucu", mantik="K4b ipucu", **V("V04")))
S.append(Q("Z", ["görselli", "duygu", "uygulama"], "resim", R + NB + "<b>Askerin ara sıra çadıra bakıp yeniden nöbet yerine dönmesi onun hakkında hangi çıkarımı yapmayı sağlar?</b>",
  ["Ailesini özlese de görevini bırakmamaktadır.", "Nöbetten sıkılıp uyumak istemektedir.", "Çadırda biri olduğu için korkmaktadır.", "Feneri söndürmeyi unutmuştur."], "A", "Davranışlar birlikte yorumlanarak çıkarım yapılır.", "Çadıra bakış özlemi, nöbete dönüş görev bilincini gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: uyuma ipucu yoktur.", "C": "Doğru ama ilgisiz: çadırda kimse yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="davranıştan çıkarım", mantik="K7 uygulama", **V("V04")))
S.append(Q("O", ["görselli", "dayanışma", "kavram"], "resim", R + KY + "<b>Belgeseldeki bu sahneden en çok hangi değere ulaşılır?</b>",
  ["Dayanışma ve ortak amaç için birlikte çalışma", "Rekabet ve yarışma", "Bireysel başarı", "Eğlence ve oyun"], "A", "Toplu davranışlar bir değeri yansıtır.", "Kadın, çocuk ve yaşlı birlikte cepheye yardım hazırlamaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yarış yoktur.", "C": "Ters ilişki: toplu bir çabadır.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="değer çıkarımı", mantik="K11 kavram", **V("V05")))
S.append(Q("Z", ["görselli", "dayanışma", "karşılaştırma"], "resim", R + KY + "Önceki belgeselde Ayşe Nine'nin karlı yolda tek başına sandıklı kağnıyla cepheye yürüdüğü gösterilmiştir.\n\n<b>Bu sahne ile Ayşe Nine'nin sahnesinin ortak iletisi hangisidir?</b>",
  ["Kurtuluş Savaşı'nda halkın her kesimi cepheye destek olmuştur.", "Kağnılar çok hızlı araçlardır.", "Köylerde her zaman kar yağar.", "Savaşa yalnızca askerler katılmıştır."], "A", "İki sahne karşılaştırılarak ortak derin anlam bulunur.", "Nine, kadınlar, çocuklar ve yaşlılar cepheye yardım taşımaktadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: hız yoktur.", "C": "Aşırı genelleme: köy sahnesinde kar yoktur.", "D": "Ters ilişki: halk da katılmıştır."}, beceri="ortak ileti", mantik="Tip2 karşılaştırma", **V("V05")))
S.append(Q("K", ["grafikli", "çıkarım", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin nineye ilişkin en çok yaptığı çıkarım hangisidir?</b>",
  ["Kararlılık", "Fedakârlık", "Yorgunluk", "Korku"], "A", "En uzun sütun okunur.", "Kararlılık 12'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 9'dur.", "C": "Grafik okuma hatası: 5'tir.", "D": "Ters ilişki: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", sabit_sira=True, **V("G01")))
S.append(Q("O", ["grafikli", "çıkarım", "hesap"], "grafik", G1 + "\n\n<b>Nineye olumlu bir kişilik özelliği (kararlılık ya da fedakârlık) yükleyen öğrenci sayısı kaçtır?</b>",
  ["21", "12", "17", "26"], "A", "İlgili sütunlar toplanır.", "12 + 9 = 21", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız kararlılıktır.", "C": "İşlem hatası: yorgunluk eklenmiştir.", "D": "İşlem hatası: fazla toplanmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "çıkarım", "öncüllü"], "grafik", G1 + "\n\nI. Öğrencilerin çoğu nineyi olumlu özellikleriyle değerlendirmiştir.\nII. Nineyi korkmuş bulan öğrenci sayısı en azdır.\nIII. Öğrencilerin yarısı nineyi yorgun bulmuştur.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "21/28 olumlu (I), korku 2 (II); yorgunluk 5, yarısı 14 olurdu (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Bir radyo tiyatrosunda şu bölüm dinlenir: \"Mehmet Çavuş, cepheden gelen mektubu titreyen ellerle açtı. Okudukça gözleri doldu; sonra mektubu katlayıp göğüs cebine, kalbinin üstüne koydu. Ertesi sabah herkesten önce uyanıp siperdeki yerini aldı.\"\n\n<b>Bu bölümden Mehmet Çavuş hakkında yapılabilecek en kapsamlı çıkarım hangisidir?</b>",
  ["Mektup ona çok değerli birinden gelmiş ve onu derinden duygulandırmış; ancak bu duygular görev bilincini zayıflatmamış, aksine onu daha kararlı kılmıştır.", "Mektubu okuyunca çok kızmış, mektubu yazan kişiye bir daha cevap vermemeye karar vermiş ve görevini bırakmıştır.", "Mektubu okumayı bilmediği için gözleri dolmuş, ertesi gün birinden mektubu okumasını rica etmiştir.", "Mektuptaki haber yüzünden çok korkmuş, gece hiç uyuyamamış ve sabah siperine geç gelmiştir."], "A", "Derin anlam, davranışlar birlikte yorumlanarak bulunur.", "Titreyen eller ve dolan gözler duygulanmayı, kalbinin üstüne koyma değeri, erken uyanma kararlılığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: öfke ve görevi bırakma yoktur.", "C": "Ters ilişki: mektubu okumuştur.", "D": "Ters ilişki: herkesten önce uyanmıştır."}, beceri="kapsamlı çıkarım", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Dinlediğim hikâyede kahraman, kazandığı ödülü sessizce hasta arkadaşının çantasına koydu. Bu davranıştan onun ---- biri olduğunu çıkardım.\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["yardımsever ve gösterişten uzak", "kıskanç ve bencil", "unutkan ve dağınık", "övünmeyi seven"], "A", "Çıkarım, davranışın anlamına dayanır.", "Ödülü sessizce vermek yardımseverliği ve alçakgönüllülüğü gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: paylaşmıştır.", "C": "Doğru ama ilgisiz: bilerek yapmıştır.", "D": "Ters ilişki: sessizce yapmıştır."}, beceri="davranıştan özellik", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "yüzey-derin", "ayırt etme"], "metin", "Dinlenen metin: \"Emre, maçtan sonra yerdeki çöpleri tek tek topladı.\"\nI. Emre çöpleri toplamıştır.\nII. Emre çevreye duyarlıdır.\nIII. Çöpler maçtan sonra toplanmıştır.\nIV. Emre çöpleri tek tek toplamıştır.\n\n<b>Numaralanmış yargılardan hangisi metinde açıkça söylenmeyip çıkarımla ulaşılan bir yargıdır?</b>",
  ["II", "I", "III", "IV"], "A", "Çıkarım, açıkça söylenmeyen anlamdır.", "Duyarlılık davranıştan çıkarılır; diğerleri açıkça söylenmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: açık bilgidir.", "C": "Karıştırılan kavram: açık bilgidir.", "D": "Karıştırılan kavram: açık bilgidir."}, beceri="çıkarımı ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "açık-örtük", "sınıflama"], "metin", "Dinlenen metin: \"Zeynep, yarışma sonuçları okunurken ellerini sıkıca kenetlemişti. Adını duyunca yerinden fırladı ve annesine sarıldı.\"\n\n<b>Bu metinden yapılabilecek çıkarımlar hangisinde doğru verilmiştir?</b>",
  ["Sonuçlar okunurken heyecanlıydı; yarışmayı kazanınca çok sevindi.", "Sonuçlar okunurken sıkılmıştı; kazanınca üzüldü.", "Yarışmaya katılmamıştı; annesini yeni görmüştü.", "Elleri üşüdüğü için kenetlemişti; adını duymamıştı."], "A", "Beden dili duyguya ipucu verir.", "Kenetlenmiş eller heyecanı, yerinden fırlayıp sarılmak sevinci gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: duygular terstir.", "C": "Ters ilişki: adı okunmuştur.", "D": "Ters ilişki: adını duymuştur."}, beceri="duygu çıkarımı", mantik="K5 sınıflama", baglam=True))
S.append(Q("Z", ["metin", "çıkarım", "üretme"], "metin", "Dinlenen metin: \"Dede, her sabah bahçesindeki yaşlı çınarın altında oturur, gelip geçen çocuklara masallar anlatırdı. Çocuklar da okuldan çıkınca koşa koşa o çınarın altına gelirdi.\"\n\n<b>Bu metinden hareketle yapılabilecek en uygun basit çıkarım hangisidir?</b>",
  ["Çocuklar dedenin masallarını çok sevmektedir.", "Dede her gün ağaç dikmektedir.", "Çocuklar okula gitmeyi sevmemektedir.", "Çınar ağacı yakında kesilecektir."], "A", "Çıkarım metindeki ipuçlarına dayanmalıdır.", "Çocukların koşa koşa gelmesi masallara duydukları ilgiyi gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Aşırı genelleme: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="çıkarım üretme", mantik="K13 içerik üretme", baglam=True))
S.append(Q("O", ["metin", "beden dili", "eşleştirme"], "metin", "I. Başını öne eğip omuzlarını düşürmek   a) Öfke\nII. Yumruklarını sıkıp kaşlarını çatmak   b) Şaşkınlık\nIII. Gözlerini kocaman açıp elini ağzına götürmek   c) Üzüntü\n\n<b>İzlenen bir filmdeki davranışlar, en çok çağrıştırdıkları duygularla eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-c, II-a, III-b", "I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"], "A", "Beden dili duygu çıkarımına ipucudur.", "Eğik baş üzüntüyü, çatık kaş öfkeyi, açık göz şaşkınlığı gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra eşleştirilmiştir.", "C": "Karıştırılan kavram: duygular karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="davranış-duygu eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
S.append(Q("K", ["metin", "neden-sonuç", "çıkarım"], "metin", "Dinlenen metin: \"Köyün yolu sel yüzünden kapanınca öğretmen, iki saat yürüyerek okula geldi. O gün sınıfta tek bir öğrenci bile eksik değildi.\"\n\n<b>Bu metinden hangi neden-sonuç çıkarımı yapılabilir?</b>",
  ["Öğretmenin örnek davranışı, öğrencileri de okula gelmeye özendirmiştir.", "Sel yüzünden okul tatil edilmiştir.", "Öğretmen okula arabayla gelmiştir.", "Öğrenciler okula gelmek istememiştir."], "A", "Olaylar arasındaki ilişki çıkarımla kurulur.", "Öğretmenin zorluğa rağmen gelmesi ve tam katılım birlikte anlatılmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: okul açıktır.", "C": "Ters ilişki: yürüyerek gelmiştir.", "D": "Ters ilişki: herkes gelmiştir."}, beceri="neden-sonuç çıkarımı", mantik="K6b neden-sonuç", baglam=True))
O = []
O.append(M("K", "resim", R + NN.strip(),
  [("a", "Ayşe Nine'nin iki kişilik özelliğini yazınız.", "Kararlı, fedakâr (yurtsever, cesur)", 6),
   ("b", "Bu özelliklere hangi davranışlardan ulaştığınızı yazınız.", "Dizine kadar karda durmadan yürüdü; sandıkları cepheye ulaştırmak istedi.", 6)],
  "a ve b doğru: 12 puan.", "a'da her özellik 3; b 6 puan.", "Çıkarım yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + NB.strip(),
  [("a", "Askerin duygusunu ve bu duyguya ipucu veren iki ögeyi yazınız.", "Özlem · mektup ve çocuk fotoğrafı", 6),
   ("b", "Askerin görevine bakışıyla ilgili bir çıkarım yazınız ve gerekçesini belirtiniz.", "Görevine bağlıdır; çadıra bakıp yeniden nöbet yerine dönmektedir.", 6)],
  "a ve b doğru: 12 puan.", "a'da duygu 2, ögeler 4; b'de çıkarım 3, gerekçe 3 puan.", "Çıkarım yapılamamış.", **W("V04")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az yapılan çıkarımları öğrenci sayılarıyla yazınız.", "En çok: Kararlılık (12) · En az: Korku (2)", 6),
   ("b", "\"Korku\" çıkarımının belgeseldeki ipuçlarıyla desteklenip desteklenmediğini açıklayınız.", "Desteklenmez; nine bir an bile durmadan yürümüştür.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + KY.strip(),
  [("a", "Sahneden çıkarılabilecek değeri ve bunu gösteren iki davranışı yazınız.", "Dayanışma · dedenin çuval uzatması, çocuğun sandık taşıması", 5),
   ("b", "Bu sahnenin günümüzle bağlantısını kuran bir cümle yazınız.", "Örnek: Bugün de afetlerde herkesin yardıma koşması aynı dayanışmayı gösterir.", 6)],
  "a ve b doğru: 11 puan.", "a'da değer 2, davranışlar 3; b 6 puan.", "Çıkarım yapılamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Bağımsızlık Yolu\" temasında izlediğiniz ya da dinlediğiniz bir film, belgesel veya hikâyedeki bir kahramanı düşününüz. Bu kahramanın davranışlarından yola çıkarak onun duyguları ve kişilik özellikleri hakkında çıkarımlar yapan bir yazı yazınız. Her çıkarımınızı izlediğiniz ya da dinlediğiniz bir davranışla destekleyiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Kahraman ve bağlamın tanıtılması 6; en az üç çıkarım (her biri 6) 18; her çıkarımın davranışla desteklenmesi 15; düzenli anlatım 5; en az 8 cümle 3; yazım-noktalama 6.", "Yazı yazılmamış.",
  puan=53, beklenen="Bir kahramanın duygu ve özelliklerine ilişkin en az üç çıkarımı davranışlarla destekleyen en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D7", "Dinlediğinden Basit Çıkarım", S, O, kok)
