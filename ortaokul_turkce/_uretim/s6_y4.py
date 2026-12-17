"""6 · T.Y.6.4 · Yazılı üretim ve yazılı etkileşiminde ön bilgilerinden yararlanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.4"; MET = "Yazılı üretim ve yazılı etkileşiminde ön bilgilerinden yararlanabilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · yazıda ön bilgiden yararlanma"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Elif masada; masada fotoğraf albümü, müze bileti, açık defter; düşünce balonunda köy evi ve Türk bayrağı.",
 "V02": "Kavram haritası: ortada bayrak; dallarda kitap, tablet ekranı, dede, top (müze), kalp; her dalda not satırları.",
 "V03": "İki taslak: solda başlık ve üç kısa satır; sağda dede ve kağnı çizimi, uzun satırlar ve köşede yıldız.",
 "V04": "Üç numaralı kare: Can boş kâğıt karşısında soru işaretiyle; düşünce balonunda dede ve at; Can satırlarla dolu kâğıtla.",
 "V05": "İki sütun grafik: ortalama kelime sayısı ön hazırlıksız 85, ön bilgi haritalı 140; kişisel örnek içeren yazı 4 ve 17.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
EL = "Görselde Elif, \"Vatan\" konulu yazısına başlamadan önce masasında oturmaktadır. Masada aile fotoğraf albümü (köydeki evleri ve dedesinin fotoğrafları), geçen yıl gittiği müzenin bileti ve açık bir okul defteri vardır. Elif'in düşünce balonunda köydeki taş ev ve Türk bayrağı görülmektedir.\n\n"
KH = "Görselde Kerem'in \"Vatan\" konulu yazısı için hazırladığı kavram haritası vardır. Ortadaki kutuda bayrak bulunur. Bu kutudan beş dal çıkar; dalların başında sırasıyla kitap (okuduklarım), tablet ekranı (izlediklerim), dede (dinlediklerim), eski bir top (müzede gezip gördüklerim) ve kalp (hissettiklerim) simgeleri, yanlarında da kısa notlar vardır.\n\n"
TK = "Görselde aynı konuda yazılmış iki taslak vardır. Soldaki taslakta başlığın altında yalnızca üç kısa, genel satır bulunur. Sağdaki taslakta başlığın altında dede ve kağnı çizimi, ardından uzun ve paragraflara ayrılmış satırlar vardır; kâğıdın köşesinde yıldız işareti bulunur.\n\n"
CR = "Görselde numaralanmış üç kare vardır: 1. karede Can, masada boş kâğıt karşısında oturmakta; başının üstünde soru işareti vardır. 2. karede Can'ın düşünce balonunda dedesi ve bir at görülmektedir. 3. karede Can'ın önündeki kâğıt satırlarla doludur.\n\n"
GR = "Grafiklerde 25 kişilik bir sınıfın iki yazma etkinliğine ait sonuçlar verilmiştir. Soldaki grafikte ortalama kelime sayısı (ön hazırlıksız: 85, ön bilgi haritalı: 140), sağdaki grafikte kişisel örnek içeren yazı sayısı (ön hazırlıksız: 4, ön bilgi haritalı: 17) gösterilmiştir."
S = []
S.append(Q("K", ["görselli", "kaynak"], "resim", R + EL + "<b>Elif'in yazısında yararlanmaya hazırlandığı ön bilgi kaynakları hangileridir?</b>",
  ["Aile anıları ve müze gezisinde öğrendikleri", "İnternetteki haberler ve televizyon programları", "Arkadaşlarıyla yaptığı röportajlar", "Ansiklopedi ve sözlükler"], "A", "Ön bilgi, kişinin daha önce yaşadığı ve öğrendiklerinden oluşur.", "Albüm ve müze bileti.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: masada yoktur.", "C": "Görsel yanlış okunmuş: dayanaksızdır.", "D": "Görsel yanlış okunmuş: masada yoktur."}, beceri="kaynak belirleme", mantik="K4 kaynak", **V("V01")))
S.append(Q("O", ["görselli", "kaynak", "uzun şıklı"], "resim", R + EL + "<b>Elif'in yazısına aşağıdaki cümlelerden hangisini eklemesi, ön bilgisinden yararlandığını en iyi gösterir?</b>",
  ["Dedemin köydeki taş evinin duvarında asılı bayrak, bana vatanın ilk anlamını öğretmişti.", "Vatan, bir milletin üzerinde yaşadığı topraklara verilen addır.", "Vatan sevgisi her insanda bulunması gereken önemli bir duygudur.", "Herkes vatanını sever ve onu korumak için çalışır."], "A", "Ön bilgi kişisel yaşantıyla yazıya taşınır.", "Albüm ve düşünce balonundaki ev ve bayrak.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: tanımdır.", "C": "Doğru ama ilgisiz: geneldir.", "D": "Aşırı genelleme: kişisel değildir."}, beceri="ön bilgiyi yazıya taşıma", mantik="K6 aktarım", **V("V01")))
S.append(Q("Z", ["görselli", "kavram haritası"], "resim", R + KH + "<b>Kerem'in haritasında hangi dal, ön bilgisini duygularından edindiğini gösterir?</b>",
  ["Kalp", "Kitap", "Dede", "Tablet"], "A", "Haritada her dal bir ön bilgi kaynağıdır.", "Kalp: hissettiklerim.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: okuduklarıdır.", "C": "Karıştırılan kavram: dinledikleridir.", "D": "Karıştırılan kavram: izledikleridir."}, beceri="harita okuma", mantik="K2 harita", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "kavram haritası", "bağlam"], "resim", R + KH + "Kerem yazısına \"Dedem, Sakarya'da savaşan büyük dedesinin cesaretini anlatırken gözleri dolardı.\" cümlesini eklemiştir.\n\n<b>Kerem bu cümleyi haritanın hangi dalından yararlanarak yazmıştır?</b>",
  ["Dede", "Kitap", "Top", "Tablet"], "A", "Cümledeki bilgi kaynağı belirlenir.", "Dedenin anlattıkları: dinlediklerim.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: okunmamıştır.", "C": "Karıştırılan kavram: müze gezisi değildir.", "D": "Karıştırılan kavram: izlenmemiştir."}, beceri="kaynak eşleme", mantik="K7 eşleme", baglam=True, **V("V02")))
S.append(Q("O", ["görselli", "kavram haritası", "öncüllü"], "resim", R + KH + "I. Kerem ön bilgisini farklı yollardan topladığını göstermiştir.\nII. Kerem'in haritası yazısında yalnızca okuduklarını kullanacağını gösterir.\nIII. Müze gezisi Kerem'in ön bilgi kaynaklarından biridir.\n\n<b>Numaralanmış yargılardan hangileri haritayla desteklenir?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "A", "Beş dal beş ayrı kaynaktır.", "II tek kaynak söylediği için yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: beş kaynak vardır.", "C": "Karıştırılan kavram: II yanlıştır.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="öncül değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V02")))
S.append(Q("Z", ["görselli", "taslak karşılaştırma"], "resim", R + TK + "<b>Sağdaki taslağın soldakinden daha başarılı olmasının temel nedeni hangisidir?</b>",
  ["Yazarın kişisel anısını ve ön bilgisini yazısına katması", "Daha büyük bir başlık kullanılması", "Daha kısa cümleler yazılması", "Konunun değiştirilmesi"], "A", "Ön bilgi içeriği zenginleştirir.", "Dede ve kağnı anısı, uzun paragraflar.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: başlıklar benzerdir.", "C": "Ters ilişki: metin uzamıştır.", "D": "Görsel yanlış okunmuş: konu aynıdır."}, beceri="taslak karşılaştırma", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("K", ["görselli", "taslak karşılaştırma", "olumsuz"], "resim", R + TK + "<b>Görsele göre aşağıdakilerden hangisi söylenemez?</b>",
  ["Soldaki taslakta yazar kendi yaşantısından örnekler vermiştir.", "Sağdaki taslak paragraflara ayrılmıştır.", "Sağdaki taslakta bir anıya ait çizim vardır.", "Soldaki taslak genel ifadelerle sınırlı kalmıştır."], "A", "Soldaki taslakta kişisel öge yoktur.", "Yalnızca üç kısa genel satır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: doğrudur.", "C": "Görsel yanlış okunmuş: doğrudur.", "D": "Görsel yanlış okunmuş: doğrudur."}, beceri="olumsuz yargı", mantik="K3 olumsuz", **V("V03")))
S.append(Q("O", ["görselli", "süreç", "sıralama"], "resim", R + CR + "<b>Karelerde anlatılan durum hangi yargıyı destekler?</b>",
  ["Yazmakta zorlanan kişi ön bilgilerini hatırladığında yazmaya başlayabilir.", "Dedelerin anlattıkları yazıya konu olamaz.", "Yazıya başlamadan önce mutlaka araştırma yapılmalıdır.", "Boş kâğıt karşısında beklemek yazmayı kolaylaştırır."], "A", "Kareler neden-sonuç zinciri kurar.", "Takılma → hatırlama → yazma.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konu olmuştur.", "C": "Doğru ama ilgisiz: araştırma yoktur.", "D": "Ters ilişki: beklemek sonuç vermemiştir."}, beceri="neden-sonuç", mantik="K9 süreç", **V("V04")))
S.append(Q("Z", ["görselli", "süreç", "bağlam"], "resim", R + CR + "<b>Can'ın yazma sürecinde dönüm noktası olan kare ve nedeni hangisidir?</b>",
  ["2; dedesinin anlattıklarını hatırlayarak yazacağı içeriği bulmuştur.", "1; boş kâğıdın karşısına oturmuştur.", "3; kâğıdı satırlarla doldurmuştur.", "1; soru işareti yazacaklarını bildiğini gösterir."], "A", "Ön bilginin harekete geçtiği an belirlenir.", "Düşünce balonunda dede ve at.", "Doğru cevap A'dır.",
  {"B": "Sıra hatası: sorunun başladığı yerdir.", "C": "Sıra hatası: sonuçtur.", "D": "Görsel yanlış okunmuş: soru işareti belirsizliktir."}, beceri="dönüm noktası", mantik="K10 dönüm", sabit_sira=True, baglam=True, **V("V04")))
S.append(Q("K", ["grafikli", "çift grafik"], "grafik", GR + "\n\n<b>Ön bilgi haritası çıkarıldığında ortalama kelime sayısı kaç artmıştır?</b>",
  ["55", "45", "65", "13"], "A", "İki değer arasındaki fark bulunur.", "140 − 85 = 55.", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: yanlış çıkarma.", "C": "İşlem hatası: yanlış çıkarma.", "D": "Görsel yanlış okunmuş: diğer grafiğin farkıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("O", ["grafikli", "çift grafik", "öncüllü"], "grafik", GR + "\n\nI. Ön bilgi haritalı etkinlikte öğrencilerin yarısından fazlası kişisel örnek kullanmıştır.\nII. Ön hazırlıksız etkinlikte her beş öğrenciden biri kişisel örnek kullanmıştır.\nIII. Kişisel örnek içeren yazı sayısı dört katından fazla artmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve III", "Yalnız I", "II ve III", "I, II ve III"], "A", "Oranlar 25 kişiye göre hesaplanır.", "17 > 12,5; 4/25 beşte birden azdır (5 olmalıydı); 17 > 16.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: III de doğrudur.", "C": "İşlem hatası: II yanlıştır.", "D": "İşlem hatası: II yanlıştır."}, beceri="grafik öncül", mantik="K16 oran", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "çift grafik", "uzun şıklı"], "grafik", GR + "\n\n<b>Grafiklerden çıkarılabilecek en kapsamlı yargı hangisidir?</b>",
  ["Yazmadan önce ön bilgileri harekete geçirmek, yazıların hem daha uzun hem de daha kişisel olmasını sağlamıştır.", "Ön bilgi haritası yalnızca kelime sayısını artırmış, yazıların içeriğini etkilememiştir.", "Kişisel örnek kullanmak yazıların daha kısa olmasına yol açmıştır.", "İki etkinlikte de öğrencilerin çoğu kişisel örnek kullanmıştır."], "A", "İki grafik birlikte yorumlanır.", "Kelime 85→140, kişisel örnek 4→17.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sağdaki grafik ihmal edilmiş.", "C": "Ters ilişki: yazılar uzamıştır.", "D": "İşlem hatası: ilkinde 4 kişidir."}, beceri="grafik genelleme", mantik="K14 genelleme", **V("V05")))
S.append(Q("K", ["görselli", "ön bilgi", "bağlam"], "resim", R + KH + "Kerem, yazısında yalnızca tabletten izlediği bir belgeselde duyduklarını aynen aktarmış; diğer dallardaki notlarını kullanmamıştır.\n\n<b>Kerem'in yazısıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Farklı ön bilgi kaynaklarını kullanmadığı için yazısı kişisel ve zengin olmaktan uzak kalmıştır.", "Belgesel en güvenilir kaynak olduğu için yazısı eksiksizdir.", "Haritadaki bütün dalları kullandığı için yazısı dengelidir.", "Duygularına yer verdiği için yazısı içten olmuştur."], "A", "Ön bilgi kaynakları birlikte kullanılmalıdır.", "Beş daldan yalnızca biri kullanılmıştır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: tek kaynak yeterli değildir.", "C": "Ters ilişki: tek dal kullanmıştır.", "D": "Ters ilişki: kalp dalı kullanılmamıştır."}, beceri="değerlendirme", mantik="K11 değerlendirme", baglam=True, **V("V02")))
T1 = "Melis, \"Çanakkale\" konulu yazısını yazarken geçen yıl ailesiyle gittiği Çanakkale gezisinde gördüğü şehitliği, Türkçe dersinde okuduğu \"Seyit Onbaşı\" metnini ve televizyonda izlediği bir belgeseli hatırlamış; bunları yazısında kullanmıştır."
S.append(Q("O", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Melis'in yazısında yararlandığı ön bilgi kaynakları arasında hangisi yoktur?</b>",
  ["Bir yakınıyla yaptığı söyleşi", "Gezi", "Okuma", "İzleme"], "A", "Metinde sayılan kaynaklar belirlenir.", "Gezi, metin, belgesel vardır; söyleşi yoktur.", "Doğru cevap A'dır.",
  {"B": "Metin yanlış okunmuş: gezi vardır.", "C": "Metin yanlış okunmuş: okuma vardır.", "D": "Metin yanlış okunmuş: belgesel vardır."}, beceri="kaynak belirleme", mantik="K4b metin kaynak", sabit_sira=True, baglam=True))
T2 = "Ön bilgi, yeni bir konuyu anlamamıza ve anlatmamıza yardım eden hazır bir hazinedir. Yazar, bu hazineyi açtığında yazısı kendi sesini kazanır; açmadığında ise başkalarının cümlelerini tekrarlamaktan öteye geçemez."
S.append(Q("Z", ["metin", "ana fikir"], "metin", T2 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Ön bilgilerden yararlanmak yazıya özgünlük kazandırır.", "Başkalarının cümleleri yazıyı güzelleştirir.", "Ön bilgi yalnızca okumada işe yarar.", "Yazarlar hazine aramayı sever."], "A", "Metin ön bilginin yazıya katkısını vurgular.", "'Kendi sesini kazanır' özgünlüktür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: metne aykırıdır.", "C": "Ters ilişki: anlatmada da işe yarar.", "D": "Doğru ama ilgisiz: mecazın gerçek anlamıdır."}, beceri="ana fikir", mantik="K12 ana fikir", sabit_sira=True))
T3 = "Arkadaşı Selim, Yusuf'a mektup yazarak Kurtuluş Savaşı'nda kağnıların görevini sormuştur. Yusuf geçen hafta okuduğu \"Kağnı\" hikâyesini ve dedesinin anlattıklarını hatırlayarak yanıt yazacaktır."
S.append(Q("K", ["metin", "bağlam", "yazılı etkileşim"], "metin", T3 + "\n\n<b>Yusuf'un yanıt mektubunda ön bilgisinden en etkili biçimde yararlandığı cümle hangisidir?</b>",
  ["Dedemin anlattığına göre köydeki kadınlar kağnılarla cepheye cephane taşımış; okuduğum hikâyedeki Elif Ana da bunlardan biriydi.", "Sorunu internetten araştırıp sana sonra yazacağım.", "Kağnı, iki tekerlekli bir öküz arabasıdır.", "Bu konuyu hiç bilmiyorum, öğretmenimize sorabilirsin."], "A", "Yazılı etkileşimde ön bilgi yanıtı zenginleştirir.", "Hem dede hem hikâye kullanılmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ön bilgi kullanılmamıştır.", "C": "Dar kapsam: soruya yanıt değildir.", "D": "Ters ilişki: bildiklerini yok saymıştır."}, beceri="yazılı etkileşim", mantik="K13 etkileşim", baglam=True))
T4 = "(I) Konuyla ilgili bildiklerimi bir kâğıda not aldım. (II) Notlarımı benzerliklerine göre gruplandırdım. (III) Eksik kalan bilgileri belirleyip araştırdım. (IV) Bildiklerimle yeni öğrendiklerimi birleştirerek yazımı yazdım."
S.append(Q("O", ["metin", "öncüllü"], "metin", T4 + "\n\n<b>Numaralanmış cümlelerin hangisinde ön bilginin yeni bilgiyle birleştirildiği anlatılmaktadır?</b>",
  ["IV", "I", "II", "III"], "A", "Birleştirme, ön bilginin yeni bilgiyle kaynaştırılmasıdır.", "IV: bildiklerimle yeni öğrendiklerimi birleştirerek.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: hatırlamadır.", "C": "Karıştırılan kavram: gruplamadır.", "D": "Karıştırılan kavram: araştırmadır."}, beceri="süreç belirleme", mantik="K17 birleştirme"))
T5 = "Defne, \"Bayram sabahı\" konulu yazısında yalnızca bayramın tanımını ve tarihlerini yazmış, yazısı kısa ve sıradan olmuştur. Öğretmeni ona bir öneride bulunmuştur."
S.append(Q("Z", ["metin", "bağlam", "öneri"], "metin", T5 + "\n\n<b>Öğretmenin önerisi aşağıdakilerden hangisi olmalıdır?</b>",
  ["Kendi bayram sabahlarında yaşadıklarını, duyduğu kokuları ve sesleri hatırlayıp yazısına eklemelisin.", "Bayramın tanımını daha uzun cümlelerle tekrar etmelisin.", "Yazının başlığını değiştirmen yeterli olur.", "Başka bir konu seçmelisin."], "A", "Ön bilgi kişisel yaşantıyı yazıya katar.", "Sıradanlık kişisel ayrıntıyla giderilir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorun tekrar değildir.", "C": "Eksik adım: içerik değişmez.", "D": "Doğru ama ilgisiz: gereksizdir."}, beceri="öneri", mantik="K18 öneri", baglam=True))
S.append(Q("K", ["görselli", "kaynak", "olumsuz"], "resim", R + EL + "<b>Görsele göre Elif'in yazısında aşağıdakilerden hangisine dayanarak yazdığı söylenemez?</b>",
  ["Bir uzmanla yaptığı görüşmeye", "Aile fotoğraflarına", "Müze gezisine", "Köydeki evle ilgili anılarına"], "A", "Masadaki ve balondaki ögeler kaynaktır.", "Görüşmeyi gösteren bir öge yoktur.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: albüm vardır.", "C": "Görsel yanlış okunmuş: bilet vardır.", "D": "Görsel yanlış okunmuş: balonda vardır."}, beceri="olumsuz yargı", mantik="K3b görsel olumsuz", **V("V01")))
T6 = "Okul blogunda \"En sevdiğim mevsim\" başlıklı bir yazı yayımlanmış, yorum bölümünde okurlardan kendi düşüncelerini yazmaları istenmiştir. Zehra, yorumunda \"Ben de kışı seviyorum.\" yazmakla yetinmiştir."
S.append(Q("O", ["metin", "bağlam", "yazılı etkileşim"], "metin", T6 + "\n\n<b>Zehra'nın yorumunu ön bilgisinden yararlanarak geliştirmesi için en uygun ekleme hangisidir?</b>",
  ["Geçen kış köyümüzde kardan adam yaparken yaşadığım sevinci hâlâ hatırlıyorum.", "Mevsimler dörttür.", "Yazınız güzel olmuş.", "Ben yaz mevsimini de severim."], "A", "Yazılı etkileşimde yaşantı aktarmak yanıtı güçlendirir.", "Kişisel kış anısı.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: genel bilgidir.", "C": "Doğru ama ilgisiz: değerlendirmedir.", "D": "Ters ilişki: düşünceyi desteklemez."}, beceri="yorum geliştirme", mantik="K19 yorum", baglam=True))
O = []
O.append(M("K", "resim", R + EL.strip(),
  [("a", "Elif'in masasındaki ön bilgi kaynaklarını ve her birinden edinebileceği bilgiyi yazınız.", "Albüm: köy, dede, aile anıları · Müze bileti: tarihî bilgiler · Defter: derste öğrendikleri", 6),
   ("b", "Elif'in yazısına ekleyebileceği, ön bilgisine dayanan iki cümle yazınız.", "Kişisel anı ve müze bilgisine dayanan iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her cümle 3.", "Kaynaklar belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + KH.strip(),
  [("a", "Haritadaki beş dalın hangi ön bilgi yollarını gösterdiğini yazınız.", "Okuduklarım, izlediklerim, dinlediklerim, gezdiklerim, hissettiklerim", 6),
   ("b", "Kendi \"Vatan\" haritanız için \"dinlediklerim\" ve \"hissettiklerim\" dallarına birer not yazınız.", "Kişisel, konuyla ilgili iki not", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her not 3.", "Harita okunamamış.", **W("V02")))
O.append(M("O", "grafik", GR,
  [("a", "İki etkinlik arasındaki kelime sayısı ve kişisel örnek farkını yazınız.", "Kelime: 55 · Kişisel örnek: 13", 6),
   ("b", "Bu sonuçlara göre yazmaya hazırlık için bir öneri yazınız.", "Örnek: Yazmadan önce ön bilgi haritası çıkarılmalıdır.", 6)],
  "a ve b doğru: 12 puan.", "a her fark 3; b 6.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + CR.strip(),
  [("a", "Karelerdeki durumu \"önce, sonra, en sonunda\" sözcükleriyle anlatınız.", "Önce boş kâğıt karşısında takılmış, sonra dedesinin anlattıklarını hatırlamış, en sonunda yazmaya başlamış.", 5),
   ("b", "Yazarken takıldığınızda ön bilginizi harekete geçirmek için kullanabileceğiniz iki yol yazınız.", "Örnek: Kavram haritası çıkarmak · yaşadıklarımı hatırlamak için fotoğraflara bakmak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b her yol 3.", "Süreç anlatılamamış.", **W("V04")))
O.append(M("Z", "metin", "\"Vatan sevgisi\" konulu bir yazı yazınız. Yazmadan önce okuduklarınızı, izlediklerinizi, büyüklerinizden dinlediklerinizi, gezip gördüklerinizi ve hissettiklerinizi düşününüz. Yazınızda bu ön bilgi kaynaklarından en az üçünü kullanınız ve yazınızın sonunda hangi kaynaklardan yararlandığınızı belirtiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "En az üç ön bilgi kaynağının yazıda kullanılması 18; kişisel anı veya gözlem 8; giriş-gelişme-sonuç düzeni 10; kaynakların belirtilmesi 6; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="En az üç ön bilgi kaynağına dayanan, düzenli, en az 8 cümlelik yazı ve kullanılan kaynakların listesi.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y4", "Ön Bilgiden Yararlanma", S, O, kok)
