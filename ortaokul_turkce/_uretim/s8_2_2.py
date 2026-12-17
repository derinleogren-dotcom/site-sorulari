"""8 · T.8.2.2 · Hazırlıksız konuşma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.2.2"; MET = "Hazırlıksız konuşma yapar."; H = "1. Tema · hazırlıksız konuşma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K, {"V11": "altı dilimli renkli bir konu çarkı vardır; dilimlerde kitap, top, ağaç, telefon, kalp ve ev simgeleri bulunur; tepedeki ok işaretçisi kitap simgeli kırmızı dilimi göstermektedir; yanında çarkı çeviren Defne vardır."})
ILKE = "Hazırlıksız konuşmada konuşmacı, önceden hazırlık yapmadan duruma uygun, kısa, açık ve anlaşılır biçimde konuşur; düşüncelerini hızla düzenler, dolgu sözcüklerden kaçınır ve dinleyiciye saygı gösterir."
q, t = yapici(K, ILKE, "hazırlıksız konuşma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["kura"], "V01", "", "<b>Ali'nin kavanozdan çektiği konu hakkında konuşması hangi tür konuşmaya örnektir?</b>",
  ["Hazırlıksız konuşma", "Hazırlıklı konuşma", "Panel", "Münazara"], "Anında konu.",
  {"B": "Hazırlık yok.", "C": "Değil.", "D": "Değil."}, "K1 tür belirleme"))
S.append(q("O", ["bayram"], "V02", "", "<b>Zeynep'in bayram sofrasında büyüklerine söyleyebileceği en uygun söz hangisidir?</b>",
  ["\"Hepinizin bayramını kutlarım; sağlıklı ve mutlu nice bayramlar dilerim.\"", "\"Bu yemek çok tuzlu olmuş.\"", "\"Ben artık kalkıyorum, sıkıldım.\"", "\"Bayramlar gereksiz bence.\""], "Duruma uygun.",
  {"B": "Uygunsuz.", "C": "Saygısız.", "D": "Uygunsuz."}, "K2 duruma uygun söz"))
S.append(q("K", ["yol tarifi"], "V03", "", "<b>Can'ın yolcuya yol tarif ederken dikkat etmesi gereken en önemli nokta hangisidir?</b>",
  ["Kısa, açık ve sıralı yönergeler vermek", "Şehrin tarihini uzun uzun anlatmak", "Yolcuyla hiç göz teması kurmamak", "Tarifi karışık sırayla söylemek"], "Açıklık.",
  {"B": "Gereksiz.", "C": "Ters.", "D": "Ters."}, "K3 yol tarifi"))
S.append(q("Z", ["röportaj"], "V04", "Muhabir: \"Okulunuzun bahçesine ne tür değişiklikler yapılmasını isterdiniz?\"\n\n", "<b>Defne'nin bu soruya vereceği en uygun hazırlıksız cevap hangisidir?</b>",
  ["\"Bahçemize daha çok ağaç ve oturma alanı yapılmasını isterim; böylece teneffüslerde gölgede dinlenebiliriz.\"", "\"Iıı, şey, bilmem, yani işte...\"", "\"Bu soruya cevap vermek istemiyorum, kamerayı kapatın.\"", "\"Dün akşam televizyonda güzel bir film izledim.\""], "Açık + gerekçe.",
  {"B": "Dolgu.", "C": "Kaba.", "D": "İlgisiz."}, "K4 röportaj cevabı"))
S.append(q("O", ["acil durum"], "V05", "", "<b>Emre'nin telefonda yardım isterken söylemesi gereken en uygun ifade hangisidir?</b>",
  ["\"Merkez Parkı'ndayız; bir çocuk bisikletten düştü, dizi kanıyor, yardım gönderir misiniz?\"", "\"Merhaba, nasılsınız, bugün hava çok güzel...\"", "\"Bir şey oldu, gelin.\"", "\"Arkadaşım düştü ama önemli değil, sonra ararım.\""], "Yer + durum + istek.",
  {"B": "Gereksiz.", "C": "Belirsiz.", "D": "Ters."}, "K5 acil durum konuşması"))
S.append(q("K", ["konu kartı"], "V06", "Defne kumsal ve deniz kartını çekmiştir.\n\n", "<b>Defne'nin hazırlıksız konuşmasına en uygun başlangıç cümlesi hangisidir?</b>",
  ["\"Deniz kenarında geçirdiğim yaz tatili bana doğanın ne kadar huzur verici olduğunu öğretti.\"", "\"Kütüphaneler sessiz yerlerdir.\"", "\"Futbol en sevdiğim spordur.\"", "\"Kış aylarında köy yolları kapanır.\""], "Konuya uygun.",
  {"B": "Diğer kart.", "C": "Diğer kart.", "D": "Diğer kart."}, "K6 konuya uygun başlangıç"))
S.append(q("O", ["müze"], "V08", "", "<b>Zeynep'in müzede rehbere soru sorarken uyması gereken kural hangisidir?</b>",
  ["Parmak kaldırıp söz aldıktan sonra kısa ve açık bir soru sormak", "Rehberin sözünü kesip hemen sormak", "Sorusunu arkadaşına fısıldamak", "Aynı soruyu birkaç kez tekrar etmek"], "Söz alma.",
  {"B": "Kural dışı.", "C": "Değil.", "D": "Gereksiz."}, "K7 soru sorma kuralı"))
S.append(q("Z", ["tanışma"], "V09", "", "<b>Emre'nin kendini sınıfa tanıtırken yapacağı en uygun konuşma hangisidir?</b>",
  ["\"Merhaba, ben Emre. İzmir'den taşındık. Kitap okumayı ve basketbol oynamayı seviyorum; sizinle tanıştığıma sevindim.\"", "\"Ben Emre. Başka bir şey söylemek istemiyorum.\"", "\"Eski okulum bu okuldan çok daha güzeldi.\"", "\"Iıı... şey... ben... yani...\""], "Kısa, olumlu tanıtım.",
  {"B": "Eksik.", "C": "Kırıcı.", "D": "Dolgu."}, "K8 kendini tanıtma"))
S.append(q("O", ["sütun"], "V10", "", "<b>Grafiğe göre Ali'nin konuşmasında en çok kullandığı dolgu ifadesi ve sayısı hangisidir?</b>",
  ["\"ııı\" – 9", "\"şey\" – 7", "\"yani\" – 5", "\"işte\" – 4"], "En çok.",
  {"B": "İkinci.", "C": "Üçüncü.", "D": "En az."}, "K9 dolgu grafiği", tur="grafikli"))
S.append(q("K", ["çark"], "V11", "", "<b>Defne'nin çarkı çevirdikten sonra konuşacağı konu en çok hangisi olabilir?</b>",
  ["Sevdiğim bir kitap", "Ağaçların ve doğanın önemi", "Telefon kullanımı", "Evimiz"], "Ok kitapta.",
  {"B": "Ağaç dilimi.", "C": "Telefon dilimi.", "D": "Ev dilimi."}, "K10 çark konusu"))
S.append(q("O", ["sohbet"], "V12", "", "<b>Ali'nin komşusu nineyle sohbetinde göstermesi gereken en uygun tutum hangisidir?</b>",
  ["Saygılı bir dil kullanıp ninesini dinleyerek sohbete katılmak", "Sürekli telefona bakmak", "Ninenin sözünü kesmek", "Hiç konuşmadan otobüsü beklemek"], "Saygı.",
  {"B": "Saygısız.", "C": "Saygısız.", "D": "Katılım yok."}, "K11 sohbet tutumu"))
S.append(q("Z", ["çizgi"], "V13", "", "<b>Grafiğe göre Zeynep'in takılmadan konuşabildiği süre 1. haftaya göre 5. haftada kaç katına çıkmıştır?</b>",
  ["3", "2", "4", "5"], "120/40.",
  {"B": "Az.", "C": "Fazla.", "D": "Fazla."}, "K12 çizgi kat", tur="grafikli"))
S.append(q("O", ["iade"], "V14", "", "<b>Can'ın esnafa durumu açıklarken kullanabileceği en uygun ifade hangisidir?</b>",
  ["\"Dün aldığım bu arabanın tekerleği ilk gün koptu; değiştirmeniz mümkün mü?\"", "\"Bana bozuk mal sattınız, hemen paramı verin!\"", "\"Bu araba bozuk.\"", "\"Tekerlek koptu ama önemli değil, kalsın.\""], "Kibar, açık.",
  {"B": "Kaba.", "C": "Eksik.", "D": "Amaçsız."}, "K13 iade konuşması"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi hazırlıksız konuşmanın özelliklerinden biri <u>değildir</u>?</b>",
  ["Önceden kaynak taranıp not kartları hazırlanır.", "Konuşma anında düşünceler düzenlenir.", "Günlük hayatta sık karşılaşılır.", "Kısa ve duruma uygun olmalıdır."], "Hazırlıklı.",
  {"B": "Özellik.", "C": "Özellik.", "D": "Özellik."}, "K14 özellik değil"))
S.append(t("O", ["dolgu"], "<b>Hazırlıksız konuşmasında sık sık 'şey', 'yani', 'ııı' diyen bir öğrenciye yapılabilecek en uygun öneri hangisidir?</b>",
  ["Düşünmek için kısa bir süre durup sonra konuşması", "Daha hızlı konuşması", "Konuşmayı hemen bitirmesi", "Daha çok dolgu sözcüğü kullanması"], "Sessiz duraklama.",
  {"B": "Kötüleşir.", "C": "Kaçış.", "D": "Ters."}, "K15 dolgu sözcük önerisi"))
S.append(t("Z", ["öncüllü"], "\"Telefonda beklenmedik bir soruyla karşılaşan Elif: (I) Sakin bir ses tonuyla cevap verdi. (II) Bilmediği konuda uydurma bilgi verdi. (III) Cevabını kısa ve açık tuttu.\"\n\n<b>Elif'in hangi davranışları hazırlıksız konuşmaya uygundur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II yanlış.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K16 öncüllü davranış"))
S.append(t("O", ["planlama"], "<b>Hazırlıksız konuşmaya başlamadan önceki birkaç saniyede konuşmacının yapması gereken en uygun şey hangisidir?</b>",
  ["Ana düşüncesini ve söyleyeceği iki üç noktayı zihninde sıralamak", "Konuşmayı reddetmek", "Rastgele söze başlamak", "Dinleyicilere arkasını dönmek"], "Zihinsel plan.",
  {"B": "Kaçış.", "C": "Plansız.", "D": "Ters."}, "K17 anlık plan"))
S.append(t("K", ["durum"], "<b>Aşağıdaki durumların hangisinde hazırlıksız konuşma yapılır?</b>",
  ["Sokakta yolunu kaybetmiş birine yol tarif etmek", "Okul töreninde önceden yazılmış konuşmayı yapmak", "Sınıfta haftalardır hazırlanılan sunumu yapmak", "Münazarada önceden hazırlanmış savunmayı okumak"], "Beklenmedik.",
  {"B": "Hazırlıklı.", "C": "Hazırlıklı.", "D": "Hazırlıklı."}, "K18 hazırlıksız durum"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi kendisinden beklenmedik biçimde istenen konuşmayı en başarılı biçimde yapmıştır?</b>",
  ["Nehir, öğretmeninin 'En sevdiğin mevsim hangisi?' sorusu üzerine birkaç saniye düşündü; sonbaharı sevdiğini söyleyip bunu iki gerekçe ve kısa bir anısıyla açıkladı.", "Kaan, soru üzerine uzun süre sustu ve hiçbir şey söylemedi.", "Ece, soruyla ilgisi olmayan bir film hakkında konuştu.", "Umut, sürekli 'şey', 'yani' diyerek aynı cümleyi tekrarladı."], "Düzenli, gerekçeli.",
  {"B": "Sessiz.", "C": "Konu dışı.", "D": "Dolgu."}, "K19 başarılı hazırlıksız konuşma"))
S.append(t("O", ["hatalı"], "\"Arkadaşının doğum günü kutlamasında kendisinden birkaç söz söylemesi istenen Arda, beş dakika boyunca kendi başarılarını anlattı.\"\n\n<b>Arda'nın konuşmasındaki temel yanlış hangisidir?</b>",
  ["Konuşmanın duruma ve amaca uygun olmaması", "Konuşmanın çok kısa olması", "Arkadaşını kutlaması", "Hazırlıksız konuşma yapması"], "Duruma uygunsuz.",
  {"B": "Uzun.", "C": "Yapmadı.", "D": "Sorun değil."}, "K20 duruma uygunsuzluk"))
O = []
O.append(om("K", "V06", [("a", "Kartlardan birini seçip hazırlıksız konuşmanız için üç maddelik zihinsel plan yazınız.", "Uygun plan", 8), ("b", "Konuşmanın giriş cümlesini yazınız.", "Uygun cümle", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V07", [("a", "Teneffüs sohbetinde uyulması gereken iki konuşma kuralı yazınız.", "Söz kesmeme, saygı", 6), ("b", "Sohbete katılmak isteyen birinin kullanabileceği uygun bir cümle yazınız.", "Uygun cümle", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Elif'in beklenmedik telefon görüşmesinde kullanabileceği uygun bir açılış cümlesi yazınız.", "Kibar selamlaşma", 6), ("b", "Elif'in ödevi yarıda kaldığı için görüşmeyi kibarca kısa tutması için ne söyleyebileceğini yazınız.", "Uygun cümle", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V10", [("a", "Ali'nin toplam dolgu ifadesi sayısını hesaplayınız.", "25", 5), ("b", "Ali'ye dolgu ifadelerini azaltması için iki öneri yazınız.", "Duraklama, prova", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okul gezisinde bir muhabir size yaklaşıp \"Okulunuzu bir cümleyle tanıtır mısınız, sonra da en sevdiğiniz dersi anlatır mısınız?\" diye soruyor. Bu soruya vereceğiniz hazırlıksız cevabı yazınız. Cevabınızda okulunuzu kısa bir cümleyle tanıtınız, en sevdiğiniz dersi iki gerekçeyle açıklayınız ve konuşmanızı nazik bir kapanışla bitiriniz; dolgu ifadelerden kaçınınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Okul tanıtımı (10); iki gerekçe (18); kapanış (8); dolgusuz akıcılık (8); yazım (9).", "Metin yok.",
  puan=53, beklenen="Kısa, düzenli, gerekçeli ve nazik hazırlıksız konuşma metni.", cevap_mm=140))
bitir(8, K, MET, H, "T8_2_2", "Hazırlıksız konuşma", S, O, kok)
