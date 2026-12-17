"""6 · T.Y.6.11 · Yorumunu yazılı olarak ifade edebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.11"; MET = "Yorumunu yazılı olarak ifade edebilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · yorumu yazılı ifade etme"
ETIKETLI = {}
TARIF = {
 "V01": "Kuru toprakta yükselen ağaç; kırmızı yaprakları ay-yıldız biçimini oluşturuyor; dibinde toprağa gömülü kağnı tekerleği.",
 "V02": "Dört renkli blok, oklarla bağlı: ampul, zincir halkası, büyüteç, bayrak simgeli; yanlarında satırlar.",
 "V03": "Üstte uzun masada çocuklara ekmek dağıtan yaşlı kadın; altta iki kâğıt: Ali'nin iki satır ve soru işaretli kâğıdı, Zeynep'in uzun, büyüteç ve yıldızlı kâğıdı.",
 "V04": "Gazete sayfası: solda fidan diken iki öğrenci; sağda üç yorum kutusu: başparmak yukarı, başparmak aşağı, ikisi birden.",
 "V05": "Daire grafik, 28 öğrenci: gerekçesiz görüş 9, tek gerekçeli 12, iki ve daha fazla gerekçeli 7.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
AG = "Görselde kuru, çatlamış bir topraktan yükselen bir ağaç vardır. Ağacın kırmızı yaprakları dalların ucunda ay ve yıldız biçimini oluşturmaktadır. Ağacın dibinde, toprağa yarı gömülü eski bir kağnı tekerleği görülmektedir.\n\n"
YP = "Görselde bir yorum paragrafının yapısı gösterilmiştir. Yukarıdan aşağıya oklarla bağlı dört blok vardır: ampul simgeli (görüş), zincir halkası simgeli (gerekçe), büyüteç simgeli (örnek) ve bayrak simgeli (sonuç) bloklar.\n\n"
KK = "Görselde üstte bir karikatür vardır: uzun bir masada oturan çocuklara yaşlı bir kadın ekmek dağıtmaktadır. Altta bu karikatüre yazılmış iki yorum kâğıdı vardır: Ali'nin kâğıdında yalnızca iki kısa satır ve büyük bir soru işareti, Zeynep'in kâğıdında paragraf hâlinde altı satır, büyüteç (örnek) simgesi ve köşede yıldız bulunmaktadır.\n\n"
GZ = "Görselde okul gazetesinin \"Sizin Yorumunuz\" köşesi vardır. Solda okul bahçesine fidan diken iki öğrencinin resmi, sağda üç okur yorumu kutusu bulunur: 1. kutuda başparmak yukarı (olumlu), 2. kutuda başparmak aşağı (olumsuz), 3. kutuda hem yukarı hem aşağı başparmak (iki yönü de ele alan) simgesi vardır.\n\n"
GR = "Grafikte 28 öğrencinin yazdığı yorum yazılarında gerekçe kullanımı verilmiştir: gerekçesiz görüş 9, tek gerekçeli 12, iki ve daha fazla gerekçeli 7 öğrenci."
S = []
S.append(Q("K", ["görselli", "sembolik yorum"], "resim", R + AG + "<b>Bu resim için yazılabilecek en uygun yorum hangisidir?</b>",
  ["Zor günlerde gösterilen fedakârlık, bağımsız bir vatanın filizlenip büyümesini sağlamıştır.", "Ağaçlar kuru toprakta da yetişebilir.", "Kağnı tekerlekleri ahşaptan yapılır.", "Sonbaharda yapraklar kızarır."], "A", "Sembolik resimde ögeler mecaz anlam taşır.", "Kuru toprak zorluk, kağnı fedakârlık, ay-yıldız vatan.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: gerçek anlamda kalmıştır.", "C": "Doğru ama ilgisiz: yorum değildir.", "D": "Dar kapsam: simge okunmamıştır."}, beceri="sembol yorumlama", mantik="K7 sembol", **V("V01")))
S.append(Q("O", ["görselli", "sembolik yorum", "öncüllü"], "resim", R + AG + "I. Kağnı tekerleği, Kurtuluş Savaşı'nda halkın verdiği desteği simgeleyebilir.\nII. Çatlamış toprak, zor koşulları anlatmak için kullanılmış olabilir.\nIII. Resim, bir ağacın nasıl dikileceğini anlatmaktadır.\n\n<b>Numaralanmış yorumlardan hangileri resimle desteklenir?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "Yorum resimdeki ipuçlarına dayanmalıdır.", "Tekerlek ve toprak simgedir; III gerçek anlamda kalır.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: simge okunmamıştır.", "C": "Dar kapsam: III yanlıştır.", "D": "Dar kapsam: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "sembolik yorum", "bağlam"], "resim", R + AG + "Elif bu resim için \"Bence bu resim çok güzel.\" diye yazmıştır.\n\n<b>Elif'in yorumunu geliştirmesi için en uygun ekleme hangisidir?</b>",
  ["Çünkü toprağa gömülü kağnı tekerleği, bugünkü özgürlüğümüzün geçmişteki fedakârlıklardan doğduğunu hatırlatıyor.", "Resimdeki renkler kırmızı ve kahverengidir.", "Ben de resim yapmayı çok severim.", "Bu resmi bir sanatçı çizmiştir."], "A", "Yorum gerekçeyle desteklenir.", "Çünkü ile resimdeki ögeye dayalı gerekçe.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: betimlemedir.", "C": "Doğru ama ilgisiz: kişisel bilgidir.", "D": "Doğru ama ilgisiz: gerekçe değildir."}, beceri="gerekçe ekleme", mantik="K8 gerekçe", baglam=True, **V("V01")))
S.append(Q("K", ["görselli", "yorum yapısı"], "resim", R + YP + "<b>Bloklardaki sıra hangi yorum paragrafı düzenini gösterir?</b>",
  ["Görüş - gerekçe - örnek - sonuç", "Örnek - görüş - sonuç - gerekçe", "Sonuç - örnek - gerekçe - görüş", "Gerekçe - sonuç - görüş - örnek"], "A", "Yorum paragrafı görüşle başlar, sonuçla biter.", "Ampul, zincir, büyüteç, bayrak.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: görüş başta olmalıdır.", "C": "Sıra hatası: tersine çevrilmiştir.", "D": "Sıra hatası: karışıktır."}, beceri="yapı sıralama", mantik="K2 yapı", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "yorum yapısı", "bağlam"], "resim", R + YP + "Görüş bloğuna \"Ağaç dikmek, geleceğe bırakılan en güzel mirastır.\" yazılmıştır.\n\n<b>Büyüteç simgeli bloğa yazılabilecek en uygun cümle hangisidir?</b>",
  ["Örneğin dedemin yıllar önce diktiği ceviz ağacı, bugün hem bize hem komşularımıza gölge ve meyve veriyor.", "Çünkü ağaçlar havayı temizler ve canlılara yaşam alanı sağlar.", "Bu yüzden hepimiz her yıl en az bir fidan dikmeliyiz.", "Ağaçlar bitkiler âlemine aittir."], "A", "Büyüteç somut örnek bloğudur.", "'Örneğin' ile somut durum.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerekçe bloğudur.", "C": "Karıştırılan kavram: sonuç bloğudur.", "D": "Doğru ama ilgisiz: bilgi cümlesidir."}, beceri="bloğa uygun cümle", mantik="K9 blok", baglam=True, **V("V02")))
S.append(Q("Z", ["görselli", "yorum yapısı", "olumsuz"], "resim", R + YP + "<b>Bu yapıya göre yazılmış bir yorum paragrafıyla ilgili aşağıdakilerden hangisi söylenemez?</b>",
  ["Paragrafta yazarın görüşüne yer verilmez.", "Görüş bir gerekçeyle desteklenir.", "Gerekçe somut bir örnekle güçlendirilir.", "Paragraf bir sonuç cümlesiyle tamamlanır."], "A", "Yorumun temeli yazarın görüşüdür.", "İlk blok görüştür.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: doğrudur.", "C": "Görsel yanlış okunmuş: doğrudur.", "D": "Görsel yanlış okunmuş: doğrudur."}, beceri="olumsuz yargı", mantik="K3 olumsuz", **V("V02")))
S.append(Q("K", ["görselli", "gerekçeli yorum"], "resim", R + KK + "<b>Zeynep'in yorumunun Ali'nin yorumundan daha başarılı olmasının nedeni hangisidir?</b>",
  ["Görüşünü gerekçe ve örnekle desteklemiş, paragraf düzeninde yazmıştır.", "Daha az kelime kullanmıştır.", "Karikatürdeki kişilerin sayısını yazmıştır.", "Yorumunu soru işaretiyle bitirmiştir."], "A", "Yorum gerekçe ve örnekle güçlenir.", "Altı satır, büyüteç, yıldız.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: daha uzundur.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Karıştırılan kavram: soru işareti Ali'dedir."}, beceri="yorum karşılaştırma", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("O", ["görselli", "gerekçeli yorum", "uzun şıklı"], "resim", R + KK + "<b>Karikatür için yazılmış en uygun gerekçeli yorum hangisidir?</b>",
  ["Karikatür paylaşmanın önemini anlatıyor; çünkü yaşlı kadın tek ekmeği bile herkese bölüştürüyor. Kurtuluş Savaşı'nda da halk elindekini cepheyle paylaşmıştı.", "Karikatürde bir kadın ve beş çocuk var; masada ekmekler duruyor ve herkes oturuyor.", "Bence karikatür güzel değil çünkü öyle düşünüyorum ve bu konuda başka söyleyeceğim bir şey yok.", "Ekmek buğdaydan yapılır; buğday tarlalarda yetişir ve değirmende una dönüştürülür."], "A", "Gerekçeli yorum görüş, neden ve örnek içerir.", "Paylaşma görüşü, çünkü gerekçesi, tarih örneği.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: betimlemedir.", "C": "Eksik adım: gerekçe döngüseldir.", "D": "Doğru ama ilgisiz: bilgi metnidir."}, beceri="gerekçeli yorum seçme", mantik="K10 gerekçeli", **V("V03")))
S.append(Q("Z", ["görselli", "gerekçeli yorum", "bağlam"], "resim", R + KK + "Ali'nin yorumu şöyledir: \"Güzel bir karikatür. Beğendim.\"\n\n<b>Ali'ye verilecek en yararlı geri bildirim hangisidir?</b>",
  ["Karikatürün sana ne anlattığını yaz ve bunu neden düşündüğünü bir örnekle açıkla.", "Yorumunu daha kısa yaz.", "Yorumuna resim çiz.", "Başka bir karikatür seç."], "A", "Geri bildirim eksik ögeleri göstermelidir.", "Ali'de görüş belirsiz, gerekçe ve örnek yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: zaten kısadır.", "C": "Doğru ama ilgisiz: yazılı yorum gerekir.", "D": "Doğru ama ilgisiz: sorun karikatür değildir."}, beceri="geri bildirim", mantik="K11 geri bildirim", baglam=True, **V("V03")))
S.append(Q("K", ["görselli", "dengeli yorum"], "resim", R + GZ + "<b>Hangi yorum kutusu konuya dengeli bir bakış sunmaktadır?</b>",
  ["3", "1", "2", "1 ve 2"], "A", "Dengeli yorum farklı yönleri birlikte ele alır.", "3. kutuda iki simge vardır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: yalnız olumludur.", "C": "Görsel yanlış okunmuş: yalnız olumsuzdur.", "D": "Görsel yanlış okunmuş: ayrı ayrı tek yönlüdür."}, beceri="dengeli yorum", mantik="K6 dengeli", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "dengeli yorum", "uzun şıklı"], "resim", R + GZ + "<b>3. kutuya uygun yorum hangisidir?</b>",
  ["Fidan dikmek okul bahçesini yeşillendirdiği için çok değerli; ancak fidanların yaşaması için düzenli sulanması da planlanmalı.", "Fidan dikmek harika bir fikir, herkes bu etkinliğe katılmalı.", "Bu etkinlik zaman kaybı, derslerden geri kaldık.", "Fidanların türünü merak ediyorum, hangi ağaç olduğunu yazar mısınız?"], "A", "Dengeli yorum olumlu ve eksik yönü birlikte verir.", "Değerli; ancak sulama.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yalnız olumludur (1).", "C": "Karıştırılan kavram: yalnız olumsuzdur (2).", "D": "Doğru ama ilgisiz: sorudur."}, beceri="dengeli yorum yazma", mantik="K12 denge", **V("V04")))
S.append(Q("Z", ["grafikli", "gerekçe"], "grafik", GR + "\n\n<b>Grafiğe göre öğrencilerin yüzde kaçı yorumunu en az bir gerekçeyle desteklemiştir?</b>",
  ["Yaklaşık %68", "Yaklaşık %43", "Yaklaşık %25", "Yaklaşık %32"], "A", "Tek ve çok gerekçeli toplanır.", "12 + 7 = 19; 19/28 ≈ %68.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız tek gerekçeli.", "C": "Eksik adım: yalnız çok gerekçeli.", "D": "Karıştırılan kavram: gerekçesizlerin oranıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. Gerekçesiz görüş yazan öğrenci sayısı, iki ve daha fazla gerekçe kullananlardan 2 fazladır.\nII. En çok öğrenci tek gerekçe kullanmıştır.\nIII. Öğrencilerin yarısından fazlası gerekçesiz görüş yazmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Değerler karşılaştırılır.", "9 − 7 = 2; 12 en büyük; 9 < 14.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 9, 14'ten azdır.", "C": "İşlem hatası: III yanlıştır.", "D": "İşlem hatası: III yanlıştır."}, beceri="grafik öncül", mantik="K16 öncül grafik", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "öneri"], "grafik", GR + "\n\n<b>Grafiğe göre öğretmenin sınıfa öncelikle vereceği çalışma hangisi olmalıdır?</b>",
  ["Görüşlerini \"çünkü\" ile başlayan gerekçelerle destekleme alıştırması", "Yazım kurallarını tekrar etme", "Şiir ezberleme", "Yorum yazmayı bırakıp özet yazma"], "A", "Çalışma, verideki sorunu hedeflemelidir.", "Dokuz öğrenci gerekçe kullanmamıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: grafikte yoktur.", "C": "Doğru ama ilgisiz: grafikte yoktur.", "D": "Ters ilişki: beceri bırakılmamalıdır."}, beceri="veriye dayalı karar", mantik="K14 karar", **V("V05")))
T1 = "Atasözü: \"Bir elin nesi var, iki elin sesi var.\"\nDeniz'in yorumu: \"Bu atasözü, birlikte çalışmanın gücünü anlatıyor. Çünkü tek başımıza yapamadığımız işleri başkalarıyla kolayca başarabiliriz. Örneğin sınıfça hazırladığımız şenlik, herkes bir görev üstlendiği için başarılı oldu. Bu yüzden yardımlaşmayı hayatımızın bir parçası yapmalıyız.\""
S.append(Q("Z", ["metin", "yorum yapısı"], "metin", T1 + "\n\n<b>Deniz'in yorumunda aşağıdakilerden hangisi yoktur?</b>",
  ["Karşıt görüşün değerlendirilmesi", "Görüş", "Gerekçe", "Örnek"], "A", "Yorumun ögeleri aranır.", "Görüş, çünkü, örneğin, bu yüzden; karşıt görüş yok.", "Doğru cevap A'dır.",
  {"B": "Metin yanlış okunmuş: ilk cümle görüştür.", "C": "Metin yanlış okunmuş: 'çünkü' cümlesidir.", "D": "Metin yanlış okunmuş: 'örneğin' cümlesidir."}, beceri="yapı ögesi bulma", mantik="K4 öge", sabit_sira=True))
T2 = "(I) Bence İstiklal Marşı, bir milletin kendine olan inancının en güzel ifadesidir. (II) Mehmet Akif Ersoy bu şiiri 1921'de yazmıştır. (III) Çünkü şiirde zor günlerde bile umudun kaybedilmediği vurgulanır. (IV) Bu nedenle marşımızı okurken onun anlamını da düşünmeliyiz."
S.append(Q("K", ["metin", "öncüllü"], "metin", T2 + "\n\n<b>Numaralanmış cümlelerden hangisi yorum değil, bilgi bildirmektedir?</b>",
  ["II", "I", "III", "IV"], "A", "Bilgi kanıtlanabilir, yorum kişiseldir.", "II tarih bilgisidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: görüştür.", "C": "Karıştırılan kavram: gerekçedir.", "D": "Karıştırılan kavram: sonuçtur."}, beceri="bilgi-yorum ayrımı", mantik="K17 bilgi-yorum"))
T3 = "Yorum yazmak, bir konuda yalnızca \"beğendim\" ya da \"beğenmedim\" demek değildir. Yazar, düşüncesini nedenleriyle açıklar, okurun da düşünmesini sağlar. Gerekçesiz bir yorum, okurda iz bırakmadan unutulur gider."
S.append(Q("O", ["metin", "ana fikir"], "metin", T3 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Etkili bir yorum, düşüncenin gerekçeleriyle açıklanmasını gerektirir.", "Yorum yazarken yalnızca beğeni belirtilmelidir.", "Okurlar yorumları hemen unutur.", "Yorum yazmak çok zordur."], "A", "Metin gerekçenin önemini vurgular.", "'Nedenleriyle açıklar'.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: metne aykırıdır.", "C": "Aşırı genelleme: yalnız gerekçesiz yorum unutulur.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="ana fikir", mantik="K13 ana fikir", sabit_sira=True))
T4 = "Selin, \"Okulda cep telefonu kullanımı\" konusunda okul gazetesine yorum yazacaktır. Selin telefonların ders sırasında dikkati dağıttığını düşünmekte, ancak acil durumlarda aileyle iletişim için gerekli olabileceğini de kabul etmektedir."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T4 + "\n\n<b>Selin'in düşüncelerini en iyi yansıtan yorum hangisidir?</b>",
  ["Telefonlar ders sırasında dikkati dağıttığı için derslerde kapalı tutulmalı; ancak acil durumlar için okulda bir iletişim düzeni kurulmalıdır.", "Telefonlar tamamen yasaklanmalı, hiçbir durumda okula getirilmemelidir.", "Telefonlar her zaman serbest olmalı; öğrenciler istediği zaman kullanabilmelidir.", "Telefonlar hakkında düşüncem yok; herkes istediğini yapabilir."], "A", "Yorum yazarın gerçek ve dengeli görüşünü yansıtmalıdır.", "Dikkat dağıtma ve acil durum birlikte.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: acil durum yok sayılmıştır.", "C": "Ters ilişki: dikkat sorunu yok sayılmıştır.", "D": "Ters ilişki: görüş yoktur."}, beceri="dengeli görüş", mantik="K18 görüş", baglam=True))
T5 = "\"Dağ ne kadar yüksek olsa yol üstünden aşar.\" atasözü için kısa bir yorum yazılacaktır."
S.append(Q("K", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Bu atasözü için yazılmış en uygun yorum cümlesi hangisidir?</b>",
  ["Bence bu atasözü, ne kadar büyük olursa olsun her zorluğun kararlılıkla aşılabileceğini anlatır.", "Türkiye'nin en yüksek dağı Ağrı Dağı'dır.", "Dağlara yol yapmak çok pahalıdır.", "Atasözleri kısa ve öz sözlerdir."], "A", "Yorum, sözün mecaz anlamını kişisel görüşle açıklar.", "Zorluğu aşma yorumu.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: bilgidir.", "C": "Dar kapsam: gerçek anlamda kalmıştır.", "D": "Doğru ama ilgisiz: tanımdır."}, beceri="atasözü yorumlama", mantik="K19 atasözü", baglam=True))
T6 = "\"Bence kitap okumak televizyon izlemekten daha yararlıdır.\""
S.append(Q("O", ["metin", "gerekçe"], "metin", "Ayşe yorumuna şu cümleyle başlamıştır: " + T6 + "\n\n<b>Bu görüşü destekleyen en güçlü gerekçe hangisidir?</b>",
  ["Çünkü okurken olayları kendi hayal gücümüzle canlandırır, kelime hazinemizi geliştiririz.", "Çünkü kitapların kapakları çok renklidir.", "Çünkü benim kitaplığımda yüz kitap var.", "Çünkü televizyonu annem açar."], "A", "Gerekçe görüşle doğrudan ilişkili olmalıdır.", "Hayal gücü ve kelime hazinesi yarar gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: yararı göstermez.", "C": "Doğru ama ilgisiz: kişisel bilgidir.", "D": "Doğru ama ilgisiz: ilgisizdir."}, beceri="gerekçe seçme", mantik="K20 güçlü gerekçe"))
O = []
O.append(M("K", "resim", R + AG.strip(),
  [("a", "Resimdeki üç ögenin neyi simgeleyebileceğini yazınız.", "Kuru toprak: zor koşullar · kağnı tekerleği: halkın fedakârlığı · ay-yıldızlı ağaç: bağımsız vatan", 6),
   ("b", "Resim için görüş ve gerekçe içeren iki cümlelik bir yorum yazınız.", "Görüş + çünkü ile resme dayalı gerekçe", 6)],
  "a ve b doğru: 12 puan.", "a her öge 2; b görüş 3, gerekçe 3.", "Simgeler yorumlanamamış.", **W("V01")))
O.append(M("O", "resim", R + YP.strip(),
  [("a", "Dört bloğun yorum paragrafındaki görevlerini sırasıyla yazınız.", "Görüş, gerekçe, örnek, sonuç", 6),
   ("b", "\"Spor yapmak\" konusunda bu yapıya uygun dört cümlelik bir yorum paragrafı yazınız.", "Görüş, gerekçe, örnek ve sonuç cümleleri", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her cümle 1,5.", "Yapı belirlenememiş.", **W("V02")))
O.append(M("O", "grafik", GR,
  [("a", "Gerekçesiz ve iki ve daha fazla gerekçeli yorumların yüzdesini yazınız (yaklaşık).", "Gerekçesiz yaklaşık %32 · iki ve daha fazla yaklaşık %25", 6),
   ("b", "Gerekçesiz yorum yazan bir öğrenciye bir öneri yazınız.", "Örnek: Görüşünü yazdıktan sonra 'çünkü' ile nedenini, 'örneğin' ile bir örneğini eklemelisin.", 6)],
  "a ve b doğru: 12 puan.", "a her yüzde 3; b 6.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + GZ.strip(),
  [("a", "Üç yorum kutusunun tutumlarını yazınız.", "1 olumlu, 2 olumsuz, 3 dengeli (iki yönü de ele alan)", 5),
   ("b", "Fidan dikme etkinliği için dengeli bir yorum yazınız.", "Olumlu yön ve eksik/öneri içeren yorum", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Tutumlar belirlenememiş.", **W("V04")))
O.append(M("Z", "metin", "\"Vatan sevgisi sözle değil, davranışla gösterilir.\" sözünü yorumlayan bir yazı yazınız. Yazınızda sözle ilgili görüşünüzü açıkça belirtiniz, görüşünüzü en az iki gerekçeyle destekleyiniz, gerekçelerinizden birini günlük hayattan ya da tarihten bir örnekle somutlaştırınız ve yazınızı bir sonuç cümlesiyle bitiriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Açık görüş 8; iki gerekçe (her biri 7) 14; somut örnek 9; sonuç cümlesi 6; yorumun söze uygunluğu 5; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Açık görüş, iki gerekçe, somut örnek ve sonuç içeren en az 8 cümlelik yorum yazısı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y11", "Yorumu Yazılı İfade Etme", S, O, kok)
