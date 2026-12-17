"""6 · T.Y.6.5 · Yazılı etkileşiminde uygun tepki verebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.5"; MET = "Yazılı etkileşiminde uygun tepki verebilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · yazılı etkileşimde uygun tepki"
ETIKETLI = {}
TARIF = {
 "V01": "Telefonda sınıf grubu: bayrak simgeli uzun öğretmen duyurusu; altında üç yanıt: kalpli teşekkür, yalnızca gülen yüzler, yalnızca soru işareti.",
 "V02": "Solda mühürlü, üç soru işaretli mektup; sağda selamlama, üç renkli paragraf ve imza yeri olan yanıt; sorularla paragraflar renkli çizgilerle eşleşmiş.",
 "V03": "Blogda anıt fotoğraflı yazı; altında dört yorum: kitap simgeli, kalın kırmızı satırlı, futbol topu simgeli, soru işareti ve gülen yüzlü.",
 "V04": "Emre'ye gelen kızgın yüzlü yorum; Emre'nin solunda kızgın yüz ve ünlemli, sağında gülen yüz ve kalpli iki düşünce balonu.",
 "V05": "Yatay çubuk grafik, 40 mesaj: bilgi paylaşımı 14, teşekkür/tebrik 10, soru 8, yalnız emoji 6, kırıcı ifade 2.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
MG = "Görselde sınıfın mesaj grubu vardır. Öğretmen, bayrak simgeli uzun bir mesajla 29 Ekim törenine ilişkin görev dağılımını duyurmuştur. Altında üç öğrenci yanıtı vardır: 1. yanıtta teşekkür cümlesi ve kalp, 2. yanıtta yalnızca art arda gülen yüzler, 3. yanıtta yalnızca bir soru işareti bulunmaktadır.\n\n"
MK = "Görselde iki kâğıt vardır: solda askerdeki ağabeyinden Zeynep'e gelen mühürlü mektup, sağda Zeynep'in yanıt taslağı. Mektupta üç soru işareti (kırmızı, mavi, yeşil) vardır. Yanıt taslağında üstte selamlama satırı, ortada kırmızı, mavi ve yeşil çerçeveli üç paragraf, altta imza yeri bulunmaktadır; her soru aynı renkteki paragrafa kesik çizgiyle bağlanmıştır.\n\n"
BL = "Görselde okul blogunda yayımlanmış, anıt fotoğraflı \"Ulus'taki Zafer Anıtı\" yazısı ve altında dört yorum vardır: 1. yorumda yazara teşekkür edilip kitap simgesiyle ek bir kaynak önerilmiştir; 2. yorum kalın, kırmızı ve tamamı büyük harflerle yazılmıştır; 3. yorumda futbol topu simgesiyle konu dışı bir maç yazılmıştır; 4. yorumda gülen yüzle kibar bir soru sorulmuştur.\n\n"
TP = "Görselde Emre'nin okul gazetesi sayfasındaki yazısına kızgın yüzlü, kırıcı bir yorum gelmiştir. Emre iki yanıt arasında düşünmektedir: solundaki balonda kızgın yüz ve art arda ünlemler, sağındaki balonda sakin, gülen yüz ve kalp vardır.\n\n"
GR = "Grafikte bir sınıf mesaj grubunda bir hafta içinde yazılan 40 mesajın türlere göre dağılımı verilmiştir."
S = []
S.append(Q("K", ["görselli", "uygun yanıt"], "resim", R + MG + "<b>Öğretmenin duyurusuna verilen yanıtlardan hangisi yazılı etkileşime en uygundur?</b>",
  ["1. yanıt", "2. yanıt", "3. yanıt", "2. ve 3. yanıt"], "A", "Uygun tepki, mesajın amacına uygun ve anlaşılır olandır.", "Teşekkür ve alındı bildirimi.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: yalnızca emoji ciddi duyuruya uymaz.", "C": "Uygunsuz tepki: neyin sorulduğu anlaşılmaz.", "D": "Uygunsuz tepki: ikisi de yetersizdir."}, beceri="uygun yanıt seçme", mantik="K6 uygun", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "uygun yanıt", "uzun şıklı"], "resim", R + MG + "3. yanıtı yazan öğrenci, kendisine verilen görevi anlamamıştır.\n\n<b>Bu öğrencinin yanıtını nasıl düzenlemesi en uygun olur?</b>",
  ["\"Öğretmenim, bana verilen şiir okuma görevinin hangi saatte olacağını öğrenebilir miyim?\" biçiminde açık bir soru yazmalıdır.", "Soru işaretinin sayısını artırarak anlamadığını daha güçlü göstermelidir.", "Gruba hiçbir şey yazmayıp törene katılmamalıdır.", "Diğer arkadaşlarının gülen yüzlerini kopyalayarak yanıtını değiştirmelidir."], "A", "Yazılı soruda ne sorulduğu açık olmalıdır.", "Tek soru işareti belirsizdir.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: belirsizlik sürer.", "C": "Ters ilişki: sorun çözülmez.", "D": "Uygunsuz tepki: anlamsızdır."}, beceri="yanıt düzenleme", mantik="K7 düzenleme", **V("V01")))
S.append(Q("Z", ["görselli", "olumsuz"], "resim", R + MG + "<b>Görseldeki yanıtlarla ilgili aşağıdakilerden hangisi söylenemez?</b>",
  ["2. yanıt, duyurudaki görevi anladığını açıkça bildirmektedir.", "1. yanıt kibar bir teşekkür içermektedir.", "3. yanıt, yazanın ne sormak istediğini belirsiz bırakmaktadır.", "2. yanıt, ciddi bir duyuruya uygun düşmemektedir."], "A", "Yalnızca emoji içerik iletmez.", "Gülen yüzler anladığını açıkça bildirmez.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: doğrudur.", "C": "Görsel yanlış okunmuş: doğrudur.", "D": "Görsel yanlış okunmuş: doğrudur."}, beceri="olumsuz yargı", mantik="K3 olumsuz", **V("V01")))
S.append(Q("K", ["görselli", "mektup", "eşleştirme"], "resim", R + MK + "<b>Zeynep'in yanıt taslağındaki renkli çizgiler hangi yazılı etkileşim ilkesini göstermektedir?</b>",
  ["Mektuptaki her soruya ayrı ayrı ve sırasıyla yanıt verilmesi", "Mektubun yalnızca ilk sorusuna yanıt verilmesi", "Yanıtın mektuptan daha kısa tutulması", "Selamlama ve imzanın yazılmaması"], "A", "Yanıt, gelen iletinin bütün sorularını karşılamalıdır.", "Üç soru üç paragrafla eşleşmiştir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: üç eşleşme vardır.", "C": "Doğru ama ilgisiz: çizgiler bunu göstermez.", "D": "Görsel yanlış okunmuş: selamlama ve imza vardır."}, beceri="eşleştirme ilkesi", mantik="K2 eşleştirme", **V("V02")))
S.append(Q("O", ["görselli", "mektup", "bağlam"], "resim", R + MK + "Ağabeyin mektubundaki mavi soru \"Okulda bu yıl hangi kulübe katıldın?\" sorusudur.\n\n<b>Zeynep'in mavi çerçeveli paragrafa yazması en uygun cümle hangisidir?</b>",
  ["Bu yıl kitap okuma kulübüne katıldım; her hafta bir kitap okuyup tartışıyoruz.", "Annemle babam sana çok selam söylüyor.", "Sen de bana askerlik günlerini anlatır mısın?", "Seni çok özledik, bir an önce dönmeni bekliyoruz."], "A", "Her paragraf eşleştiği soruyu yanıtlamalıdır.", "Mavi soru kulüple ilgilidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: soruyu yanıtlamaz.", "C": "Uygunsuz tepki: soruya soruyla karşılık verir.", "D": "Doğru ama ilgisiz: kapanışa uygundur."}, beceri="soruya uygun yanıt", mantik="K8 içerik", baglam=True, **V("V02")))
S.append(Q("Z", ["görselli", "mektup", "öncüllü"], "resim", R + MK + "I. Zeynep'in yanıtında mektup türünün biçim özelliklerine uyulmuştur.\nII. Zeynep'in yanıtı ağabeyinin bütün sorularını karşılayacak biçimde planlanmıştır.\nIII. Zeynep'in yanıt taslağında imza bölümüne yer verilmemiştir.\n\n<b>Numaralanmış yargılardan hangileri görselle desteklenir?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "A", "Görselde kesin olarak görülenler değerlendirilir.", "Selamlama-imza ve üç eşleşme vardır; imza yeri bulunduğu için III yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: imza yeri vardır.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "blog yorumu"], "resim", R + BL + "<b>Hangi yorumlar yazılı etkileşim kurallarına uygundur?</b>",
  ["1 ve 4", "2 ve 3", "1 ve 3", "2 ve 4"], "A", "Uygun yorum konuyla ilgili, kibar ve katkı sağlayıcıdır.", "1 ek bilgi, 4 kibar soru; 2 bağırma, 3 konu dışı.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: ikisi de kurala aykırıdır.", "C": "Uygunsuz tepki: 3 konu dışıdır.", "D": "Uygunsuz tepki: 2 bağırmadır."}, beceri="yorum değerlendirme", mantik="K9 yorum", sabit_sira=True, **V("V03")))
S.append(Q("O", ["görselli", "blog yorumu", "bağlam"], "resim", R + BL + "<b>2. yorumun yazılı etkileşimde uygun olmamasının nedeni hangisidir?</b>",
  ["Tamamı büyük harfle ve kalın yazılması, yazılı iletişimde bağırma etkisi uyandırır.", "Yorumun çok kısa olması okuru sıkar.", "Yorumda ek kaynak önerilmesi yazarı üzer.", "Yorumda soru sorulması konuyu dağıtır."], "A", "Yazıda biçim de tutumu yansıtır.", "Kalın, kırmızı, büyük harfli satırlar.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: uzunluk sorun değildir.", "C": "Karıştırılan kavram: 1. yorumdur.", "D": "Karıştırılan kavram: 4. yorumdur."}, beceri="biçim ve tutum", mantik="K10 biçim", baglam=True, **V("V03")))
S.append(Q("Z", ["görselli", "blog yorumu", "uzun şıklı"], "resim", R + BL + "<b>3. yorumu yazan kişi yorumunu uygun hâle getirmek için hangisini yazmalıdır?</b>",
  ["Yazınızı okuyunca Zafer Anıtı'nı ailemle görmeye karar verdim; anıtın hangi yıl dikildiğini de ekleyebilir misiniz?", "Dün akşamki maçta takımımız iki gol attı, hepiniz izlediniz mi?", "BU YAZI ÇOK UZUN OLMUŞ, KİMSE OKUMAZ!", "Ben bu konuyla ilgilenmiyorum, başka yazı yazın."], "A", "Yorum yazının konusuyla ilgili olmalıdır.", "A konuya bağlı ve kibardır.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: yine konu dışıdır.", "C": "Uygunsuz tepki: bağırmadır.", "D": "Uygunsuz tepki: kabadır."}, beceri="yorum düzeltme", mantik="K11 düzeltme", **V("V03")))
S.append(Q("K", ["görselli", "çatışma"], "resim", R + TP + "<b>Emre'nin seçmesi gereken yanıt ve nedeni hangisidir?</b>",
  ["Sağdaki; sakin ve saygılı bir yanıt tartışmanın büyümesini önler.", "Soldaki; kırıcı yoruma aynı biçimde karşılık vermek gerekir.", "Soldaki; ünlemler düşüncesini daha iyi anlatır.", "Hiçbiri; yazısını gazeteden kaldırmalıdır."], "A", "Kırıcı iletiye sakin tepki uygundur.", "Sağ balon: sakin yüz ve kalp.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: kırıcılığı sürdürür.", "C": "Uygunsuz tepki: öfkeyi büyütür.", "D": "Aşırı genelleme: gereksiz geri çekilmedir."}, beceri="tepki seçimi", mantik="K12 çatışma", **V("V04")))
S.append(Q("O", ["görselli", "çatışma", "bağlam"], "resim", R + TP + "Kırıcı yorumda \"Bu yazı hiç olmamış, bilgiler eksik!\" yazmaktadır.\n\n<b>Emre'nin sağdaki balona uygun olarak yazabileceği yanıt hangisidir?</b>",
  ["Yorumun için teşekkürler; hangi bilgilerin eksik olduğunu yazarsan bir sonraki yazımda eklemeye çalışırım.", "Sen daha iyisini yazabilir misin bakalım!", "Yorumunu hemen sil, yoksa şikâyet ederim!", "Senin ne düşündüğün beni hiç ilgilendirmiyor."], "A", "Uygun tepki eleştiriden yararlanmaya açıktır.", "Teşekkür ve somut bilgi isteği.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: meydan okumadır.", "C": "Uygunsuz tepki: tehdittir.", "D": "Uygunsuz tepki: kabadır."}, beceri="yapıcı yanıt", mantik="K13 yapıcı", baglam=True, **V("V04")))
S.append(Q("Z", ["grafikli", "mesaj türü"], "grafik", GR + "\n\n<b>Grafiğe göre mesajların yüzde kaçı bilgi paylaşımı veya soru türündedir?</b>",
  ["%55", "%35", "%20", "%60"], "A", "İlgili değerler toplanıp 40'a oranlanır.", "14 + 8 = 22; 22/40 = %55.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız bilgi paylaşımı.", "C": "Eksik adım: yalnız soru.", "D": "İşlem hatası: 24 alınmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("K", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. Teşekkür/tebrik mesajları, kırıcı ifadelerin beş katıdır.\nII. Yalnız emoji içeren mesajlar soru mesajlarından fazladır.\nIII. Kırıcı ifade içeren mesajlar toplam mesajların %5'idir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "I, II ve III"], "A", "Değerler karşılaştırılır.", "10 = 5 × 2; 6 < 8; 2/40 = %5.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: 6, 8'den azdır.", "C": "Görsel yanlış okunmuş: II yanlıştır.", "D": "Görsel yanlış okunmuş: II yanlıştır."}, beceri="grafik öncül", mantik="K16 öncül grafik", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "uzun şıklı"], "grafik", GR + "\n\n<b>Grafiğe dayanarak sınıfa yapılabilecek en uygun öneri hangisidir?</b>",
  ["Grup büyük ölçüde amacına uygun kullanılmaktadır; kırıcı ifadeler tamamen bırakılmalı, yalnız emoji yerine açık cümlelerle yanıt verilmelidir.", "Soru sorulması grubu karıştırdığı için soru mesajları yasaklanmalıdır.", "Teşekkür mesajları gereksiz olduğundan hiç yazılmamalıdır.", "Bilgi paylaşımı çok az olduğu için grup kapatılmalıdır."], "A", "Öneri verideki sorunlara yönelmelidir.", "Kırıcı 2, emoji 6; bilgi paylaşımı en yüksek.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: soru gereklidir.", "C": "Ters ilişki: nezaket gereklidir.", "D": "Görsel yanlış okunmuş: en yüksek türdür."}, beceri="veriye dayalı öneri", mantik="K14 öneri", **V("V05")))
T1 = "Sevgili Ayşe,\nBu yaz köyümüze gelmeni çok isterim. Bahçemizdeki kirazlar kızardı, derede yüzebiliriz. Gelip gelemeyeceğini bana yazarsan sevinirim.\nArkadaşın Selin"
S.append(Q("Z", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Ayşe, bu yaz ailesiyle tatile gideceği için Selin'in davetine katılamayacaktır. Ayşe'nin yanıtında yer alması gereken en uygun cümle hangisidir?</b>",
  ["Davetin için çok teşekkür ederim; bu yaz ailemle tatile gideceğim için gelemeyeceğim, gelecek yaz mutlaka gelmek isterim.", "Köyler sıkıcı olduğu için gelmek istemiyorum.", "Gelip gelmeyeceğimi henüz düşünmedim, belki gelirim.", "Kirazları çok severim, bana biraz gönderir misin?"], "A", "Davete kibar ve açık yanıt verilir.", "Teşekkür, açık ret, gerekçe, iyi dilek.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: kırıcıdır.", "C": "Uygunsuz tepki: belirsizdir.", "D": "Uygunsuz tepki: soruyu yanıtlamaz."}, beceri="davete yanıt", mantik="K17 davet", baglam=True))
T2 = "Yazılı etkileşimde karşımızdakinin yüzünü göremeyiz, ses tonunu duyamayız. Bu yüzden kelimelerimizi özenle seçmeli, yanlış anlaşılabilecek ifadelerden kaçınmalıyız. Kısa ve sert bir cümle, yüz yüze söylendiğinde şaka gibi algılansa da yazıda kırıcı olabilir."
S.append(Q("K", ["metin", "ana fikir"], "metin", T2 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Yazılı iletişimde yanlış anlaşılmayı önlemek için kelimeler özenle seçilmelidir.", "Yazılı iletişim yüz yüze iletişimden daha kolaydır.", "Şakalar yalnızca yazıyla yapılmalıdır.", "Kısa cümleler her zaman kırıcıdır."], "A", "Metin yazılı iletişimde özenin gerekliliğini anlatır.", "'Kelimelerimizi özenle seçmeli'.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: zorluk anlatılır.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Aşırı genelleme: her zaman denmez."}, beceri="ana fikir", mantik="K5 ana fikir", sabit_sira=True))
T3 = "(I) Okul gazetesinde yayımlanan şiirini okuyan Ali, \"Şiirin çok güzel, özellikle son dörtlüğü beni duygulandırdı.\" diye yazdı. (II) Elif, \"Bence başlık biraz uzun olmuş, daha kısa olabilir mi?\" diye sordu. (III) Can, \"Böyle şiir mi olur, saçma!\" diye yazdı. (IV) Deniz, \"Şiirindeki doğa betimlemeleri bana köyümü hatırlattı.\" dedi."
S.append(Q("O", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerin hangisinde uygun olmayan bir yazılı tepki verilmiştir?</b>",
  ["III", "I", "II", "IV"], "A", "Eleştiri kırıcı olmadan yapılabilir.", "III aşağılayıcıdır; II nazik eleştiridir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: övgüdür.", "C": "Ters ilişki: kibar eleştiridir.", "D": "Ters ilişki: kişisel bağ kurar."}, beceri="uygunsuz tepki bulma", mantik="K18 uygunsuz"))
T4 = "Ece, öğretmenine e-posta ile ödevini gönderecektir. Taslağında konu satırı boş, mesajı \"ödev ektedir\" diye küçük harfle başlıyor ve hitap ile imza bulunmuyor."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T4 + "\n\n<b>Ece'nin e-postasını uygun hâle getirmesi için yapması gerekenler hangisinde doğru verilmiştir?</b>",
  ["Konu satırına \"Türkçe ödevi\" yazmalı, \"Sayın Öğretmenim\" diye hitap etmeli, cümleye büyük harfle başlamalı ve adını yazarak bitirmelidir.", "Mesajı daha da kısaltmalı, yalnızca ödev dosyasını göndermelidir.", "Mesajını tamamen büyük harflerle yazarak önemini vurgulamalıdır.", "Mesajına emojiler ekleyerek samimi bir hava katmalıdır."], "A", "Resmî yazılı iletişimin biçim kuralları vardır.", "Konu, hitap, büyük harf, imza.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sorunlar sürer.", "C": "Uygunsuz tepki: bağırma etkisi.", "D": "Uygunsuz tepki: resmî yazışmaya uymaz."}, beceri="resmî yazışma", mantik="K19 resmî", baglam=True))
T5 = "Bir arkadaşınız mesaj grubunda doğum gününü kutlamanız için teşekkür etmiştir."
S.append(Q("K", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Bu mesaja verilecek en uygun yanıt hangisidir?</b>",
  ["Rica ederim, nice mutlu yaşlara!", "Ne zaman pasta yiyeceğiz?", "Ben de doğum günümü unuttun sanmıştım.", "Tamam."], "A", "Teşekküre karşılık nezaketle verilir.", "Rica ve iyi dilek.", "Doğru cevap A'dır.",
  {"B": "Uygunsuz tepki: konuyu çevirir.", "C": "Uygunsuz tepki: sitemdir.", "D": "Uygunsuz tepki: soğuktur."}, beceri="nezaket yanıtı", mantik="K4 nezaket", baglam=True))
S.append(Q("O", ["görselli", "çatışma", "olumsuz"], "resim", R + TP + "<b>Emre'nin soldaki balona uygun bir yanıt yazması durumunda aşağıdakilerden hangisinin olması beklenmez?</b>",
  ["Yorumu yazan kişiyle aralarındaki anlaşmazlığın hemen çözülmesi", "Tartışmanın büyümesi", "Okurların Emre hakkında olumsuz düşünmesi", "Emre'nin kendisinin de kırıcı görünmesi"], "A", "Öfkeli yanıt çatışmayı büyütür.", "Kızgın yüz ve ünlemler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: beklenen sonuçtur.", "C": "Ters ilişki: beklenen sonuçtur.", "D": "Ters ilişki: beklenen sonuçtur."}, beceri="sonuç öngörme", mantik="K20 sonuç", **V("V04")))
O = []
O.append(M("K", "resim", R + MG.strip(),
  [("a", "Üç yanıtı uygun ve uygun değil olarak sınıflandırıp nedenlerini yazınız.", "1 uygun: teşekkür, alındı · 2 uygun değil: yalnız emoji · 3 uygun değil: belirsiz soru", 6),
   ("b", "Duyuruya kendi adınıza uygun bir yanıt yazınız.", "Örnek: Teşekkürler öğretmenim, görevimi aldım; provaya zamanında geleceğim.", 6)],
  "a ve b doğru: 12 puan.", "a her yanıt 2; b 6.", "Yanıtlar değerlendirilmemiş.", **W("V01")))
O.append(M("O", "resim", R + BL.strip(),
  [("a", "Dört yorumdan uygun olmayanları ve nedenlerini yazınız.", "2: büyük harfle bağırma · 3: konu dışı", 6),
   ("b", "Yazıya katkı sağlayan, kibar bir yorum yazınız.", "Konuyla ilgili, kibar, katkı sunan bir yorum", 6)],
  "a ve b doğru: 12 puan.", "a her yorum 3; b 6.", "Yorumlar ayırt edilememiş.", **W("V03")))
O.append(M("O", "grafik", GR,
  [("a", "Kırıcı ifade ve yalnız emoji içeren mesajların toplam içindeki yüzdesini yazınız.", "Kırıcı %5, yalnız emoji %15", 6),
   ("b", "Grup için iki yazılı etkileşim kuralı yazınız.", "Örnek: Kırıcı ifade kullanmamak · açık ve anlaşılır cümlelerle yanıt vermek", 6)],
  "a ve b doğru: 12 puan.", "a her yüzde 3; b her kural 3.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + TP.strip(),
  [("a", "Emre'nin iki seçeneğinin olası sonuçlarını yazınız.", "Sol: tartışma büyür, kırgınlık artar · Sağ: gerginlik azalır, yapıcı iletişim kurulur", 5),
   ("b", "Emre'nin yerinde olsanız yazacağınız yanıtı yazınız.", "Sakin, saygılı, eleştiriden yararlanmaya açık yanıt", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Sonuçlar belirlenememiş.", **W("V04")))
O.append(M("Z", "metin", "Askerde görev yapan ya da başka bir şehirde yaşayan bir yakınınızdan size bir mektup geldiğini düşününüz. Mektupta size okulunuzu, son okuduğunuz kitabı ve 29 Ekim'i nasıl kutladığınızı sormuştur. Bu mektuba yanıt yazınız. Yanıtınızda uygun bir hitap ve kapanış kullanınız, üç soruyu ayrı paragraflarda yanıtlayınız ve yakınınıza duygularınızı ileten bir cümleyle bitiriniz. Yanıtınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Hitap ve kapanış 6; üç sorunun her biri ayrı paragrafta yanıtlanması (her biri 9) 27; duygu ileten kapanış 5; nazik ve uygun dil 4; en az 8 cümle 3; yazım-noktalama 8.", "Mektup yazılmamış.",
  puan=53, beklenen="Hitap ve kapanışı olan, üç soruyu ayrı paragraflarda yanıtlayan, nazik dilli, en az 8 cümlelik yanıt mektubu.", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y5", "Yazılı Etkileşimde Tepki", S, O, kok)
