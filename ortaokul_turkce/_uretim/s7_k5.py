"""7 · T.K.7.5 · Konuşmada uygun tepki verme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.5"; MET = "Konuşmasında uygun tepki verebilme"
H = "1. Tema · 1-2. hafta · uygun tepki"
ETIKETLI = {}
TARIF = {
 "V01": "Söz kesme ve sıra bekleme.", "V02": "Telefona bakma ve göz teması.", "V03": "Ali üzgün Ece'ye empati gösteriyor.",
 "V04": "Zeynep'in sunumu beğeniliyor.", "V05": "Kerem ve Defne farklı görüşlerde ama gülümsüyor.", "V06": "Konuşma çubuğuyla sıra.",
 "G01": "Sütun grafik: grup çalışmasında gözlenen davranışlar.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.5/"
bar(GK + "T7_K5_G01.png", ["Söz kesme", "Göz teması", "Sıra bekleme", "Alay etme"], [9, 15, 18, 2], "Grup çalışmasında gözlenen davranış sayısı", 20, "Gözlem sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "iki kare vardır: 1. karede Emre ve Ayşe aynı anda konuşmaktadır, konuşma balonları üst üste binmiştir ve kırmızıdır; 2. karede yalnızca Ayşe konuşmaktadır, Emre dinlemektedir, Emre'nin üstünde küçük bir kum saati vardır.",
"V02": "iki kare vardır: 1. karede Can konuşurken Kerem başını eğmiş telefona bakmaktadır; 2. karede Kerem telefonu cebine koymuş, Can'a dönmüştür; aralarında göz temasını gösteren kesik çizgi vardır.",
"V03": "bankta oturan Ece üzgündür, elinde kırık bir oyuncak araba vardır; yanına oturan Ali ona dönmüştür, Ali'nin konuşma balonunda kalp vardır.",
"V04": "sunumunu bitiren Zeynep kürsüde gülümsemektedir; dinleyicilerin başlarının üstünde yıldızlar ve kalpler vardır; öğretmen kenarda gülen yüz kartı tutmaktadır.",
"V05": "Kerem ve Defne masada karşılıklı oturmaktadır; Kerem'in balonunda güneş paneli, Defne'nin balonunda rüzgâr gülü vardır; ikisi de gülümsemektedir.",
"V06": "yuvarlak bir masada dört öğrenci vardır; elinde renkli bir konuşma çubuğu olan Ayşe'nin üstünde konuşma balonu, diğerlerinin üstünde kulak simgesi vardır.",
}.items()}
ILKE = "Konuşmacı; söz sırasına uyar, göz teması kurar, karşısındakinin duygularını anlar, farklı görüşlere nazikçe karşılık verir ve durumun gerektirdiği tepkiyi saygı çerçevesinde verir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="uygun tepki", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="uygun tepki", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="uygun tepki", mantik=mantik, **k)
GT = "Grafikte bir grup çalışması sırasında öğretmenin gözlediği davranışların sayısı verilmiştir.\n\n"
S = []
S.append(q("K", ["söz kesme"], "V01", "", "<b>1. karede yaşanan iletişim sorunu hangisidir?</b>",
  ["İki kişinin aynı anda konuşarak birbirinin sözünü kesmesi", "Kimsenin konuşmaması", "Emre'nin çok alçak sesle konuşması", "Ayşe'nin konuyu değiştirmesi"], "Üst üste balon.",
  {"B": "Ters.", "C": "Yok.", "D": "Yok."}, "K1 söz kesme"))
S.append(q("O", ["sembol"], "V01", "", "<b>2. karede Emre'nin üstündeki kum saati neyi göstermektedir?</b>",
  ["Konuşmak için sırasını sabırla beklediğini", "Konuşmanın bittiğini", "Ayşe'nin çok uzun konuştuğunu", "Emre'nin acelesi olduğunu"], "Sıra bekleme.",
  {"B": "Yok.", "C": "Yorum.", "D": "Ters."}, "K2 sıra bekleme"))
S.append(q("K", ["göz teması"], "V02", "", "<b>Kerem'in iki kare arasındaki davranış değişikliği hangi iletişim kuralını gösterir?</b>",
  ["Konuşan kişiye ilgi göstererek göz teması kurma", "Konuşma sırasında telefonla ilgilenme", "Konuşmacının sözünü kesme", "Konuşmadan ayrılma"], "Değişim.",
  {"B": "1. kare.", "C": "Yok.", "D": "Yok."}, "K3 göz teması"))
S.append(q("Z", ["öncüllü"], "V02", "I. 1. karede Kerem, Can'ı dinlemiyormuş izlenimi vermektedir.\nII. 2. karede Can kendini daha değerli hissedebilir.\nIII. Göz teması kurmak konuşmanın akışını bozar.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K4 öncüllü göz teması"))
S.append(q("O", ["empati"], "V03", "", "<b>Ali'nin Ece'ye söyleyebileceği en uygun söz hangisidir?</b>",
  ["\"Arabanın kırılmasına çok üzüldüğünü görüyorum; istersen birlikte onarmayı deneyelim.\"", "\"Bu kadar küçük bir şey için üzülme, saçma.\"", "\"Benim arabam hiç kırılmaz.\"", "\"Zaten eski bir oyuncaktı.\""], "Empati + yardım.",
  {"B": "Küçümseme.", "C": "Övünme.", "D": "Küçümseme."}, "K5 empatik söz"))
S.append(q("K", ["tebrik"], "V04", "", "<b>Dinleyicilerin ve öğretmenin Zeynep'e verdiği tepki hangisidir?</b>",
  ["Sunumu beğendiklerini göstererek onu tebrik etmek", "Sunumu eleştirmek", "Sunumla ilgilenmemek", "Sunumun tekrar edilmesini istemek"], "Yıldız, kalp, gülen yüz.",
  {"B": "Ters.", "C": "Ters.", "D": "Yok."}, "K6 tebrik"))
S.append(q("O", ["söz"], "V04", "", "<b>Zeynep'in bu tepkilere karşılık vermesi en uygun söz hangisidir?</b>",
  ["\"İlginiz için çok teşekkür ederim.\"", "\"Zaten en iyisi benim.\"", "\"Beğenmenize gerek yoktu.\"", "\"Bir daha sunum yapmayacağım.\""], "Teşekkür.",
  {"B": "Kibir.", "C": "Uygunsuz.", "D": "İlgisiz."}, "K7 tebrike karşılık"))
S.append(q("Z", ["katılmama"], "V05", "", "<b>Görseldeki durumdan çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Farklı görüşler, saygı ve nezaket korunarak tartışılabilir.", "Kerem ve Defne birbirine kızmıştır.", "Defne, Kerem'in görüşünü kabul etmiştir.", "İki görüşten biri kesinlikle yanlıştır."], "Gülümseme.",
  {"B": "Ters.", "C": "Farklı.", "D": "Kesinlik."}, "K8 nazik katılmama"))
S.append(q("K", ["söz"], "V05", "", "<b>Defne'nin Kerem'in görüşüne katılmadığını nazikçe ifade ettiği söz hangisi olabilir?</b>",
  ["\"Güneş enerjisinin yararlarını haklı olarak anlattın; ben de rüzgâr enerjisinin bölgemize daha uygun olabileceğini düşünüyorum.\"", "\"Söylediğin her şey yanlış.\"", "\"Güneş paneli fikri çok saçma.\"", "\"Senin fikrin beni hiç ilgilendirmiyor.\""], "Saygılı karşı görüş.",
  {"B": "Kaba.", "C": "Kaba.", "D": "Kaba."}, "K9 nazik karşı görüş"))
S.append(q("O", ["konuşma çubuğu"], "V06", "", "<b>Konuşma çubuğu kullanılmasının amacı hangisidir?</b>",
  ["Herkesin sırayla ve kesintisiz konuşabilmesini sağlamak", "Konuşmacının sesini yükseltmek", "Kimin daha çok konuştuğunu ölçmek", "Dinleyicileri susturmak için ceza vermek"], "Sıra düzeni.",
  {"B": "Yok.", "C": "Yok.", "D": "Ters."}, "K10 konuşma çubuğu"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre en çok gözlenen davranış hangisidir?</b>",
  ["Sıra bekleme", "Göz teması", "Söz kesme", "Alay etme"], "18.", {"B": "15.", "C": "9.", "D": "2."}, "K11 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Olumsuz davranışların (söz kesme ve alay etme) toplam gözlem sayısı kaçtır?</b>",
  ["11", "9", "33", "18"], "9+2.", {"B": "Tek.", "C": "Olumlu.", "D": "Yanlış."}, "K12 grafik toplam"))
S.append(gr("Z", ["öneri"], "<b>Grafiğe göre bir sonraki grup çalışmasında en çok üzerinde durulması gereken davranış hangisidir?</b>",
  ["Söz kesme", "Sıra bekleme", "Göz teması", "Alay etme ve sıra bekleme eşit"], "En sık olumsuz.",
  {"B": "Olumlu.", "C": "Olumlu.", "D": "Eşit değil."}, "K13 grafikten öncelik"))
S.append(t("K", ["durum"], "\"Arkadaşınız size heyecanla yarışmada birinci olduğunu anlatıyor.\"\n\n<b>Bu durumda verilecek en uygun tepki hangisidir?</b>",
  ["\"Tebrik ederim, emeklerinin karşılığını aldın!\"", "\"Ben de katılsaydım ben kazanırdım.\"", "\"Önemli bir yarışma değil zaten.\"", "Telefonla ilgilenip cevap vermemek"], "Paylaşma.",
  {"B": "Kıskançlık.", "C": "Küçümseme.", "D": "İlgisizlik."}, "K14 sevince tepki"))
S.append(t("O", ["yanlış anlaşılma"], "\"Sınıf toplantısında arkadaşınız sizin söylediğinizi yanlış anlayıp farklı biçimde aktarmıştır.\"\n\n<b>Bu durumda verilecek en uygun tepki hangisidir?</b>",
  ["\"Sanırım tam anlatamadım; demek istediğim şuydu…\" diyerek sakince açıklamak", "Arkadaşına bağırarak itiraz etmek", "Toplantıyı terk etmek", "Arkadaşını herkesin önünde suçlamak"], "Sakin açıklama.",
  {"B": "Kaba.", "C": "Kaçınma.", "D": "Kırıcı."}, "K15 yanlış anlaşılmaya tepki"))
S.append(t("Z", ["öncüllü"], "\"Bir tartışmada Berk şu davranışları göstermiştir: (I) Karşı görüşteki arkadaşını sonuna kadar dinledi. (II) 'Haklı olduğun noktalar var ama…' diyerek söze başladı. (III) Arkadaşı konuşurken gözlerini devirdi.\"\n\n<b>Numaralanmış davranışlardan hangileri uygun tepkilerdir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III saygısız.", {"B": "II de.", "C": "III saygısız.", "D": "III saygısız."}, "K16 öncüllü tepki"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki durumların hangisinde verilen tepki uygundur?</b>",
  ["Öğretmeni bir konuyu yeniden açıklayınca Selin, \"Şimdi daha iyi anladım, teşekkür ederim.\" dedi.", "Arkadaşı sunumda heyecanlanıp takılınca Mehmet yüksek sesle güldü.", "Komşusu selam verince Can başını çevirip yürümeye devam etti.", "Kardeşi bir soru sorunca Aylin, \"Bunu da mı bilmiyorsun?\" dedi."], "Teşekkür.",
  {"B": "Alay.", "C": "Kayıtsız.", "D": "Küçümseme."}, "K17 uygun tepki seçme"))
S.append(t("K", ["beden dili"], "<b>Aşağıdakilerden hangisi konuşmacıyı dinlediğimizi gösteren uygun bir beden dili tepkisidir?</b>",
  ["Başı hafifçe sallayarak onaylamak ve göz teması kurmak", "Kollarını kavuşturup başka yöne bakmak", "Sürekli saate bakmak", "Esneyip arkasına yaslanmak"], "Etkin dinleme.",
  {"B": "Kapalı.", "C": "Sabırsız.", "D": "İlgisiz."}, "K18 beden dili"))
S.append(t("Z", ["eleştiriye tepki"], "\"Ahmet'in sunumundan sonra bir arkadaşı 'Slaytların çok kalabalıktı, okumakta zorlandım.' demiştir.\"\n\n<b>Ahmet'in vermesi en uygun tepki hangisidir?</b>",
  ["\"Haklısın, bir dahaki sefere slaytlarımı daha sade hazırlayacağım.\"", "\"Sen de hiç sunum yapamıyorsun ki!\"", "\"Benim slaytlarım mükemmeldi.\"", "Hiç cevap vermeden yerine oturmak"], "Yapıcı kabul.",
  {"B": "Saldırı.", "C": "İnkâr.", "D": "Kayıtsız."}, "K19 eleştiriye tepki"))
S.append(t("O", ["ortam"], "\"Bir taziye ziyaretinde bulunuyorsunuz.\"\n\n<b>Bu ortamda en uygun konuşma tepkisi hangisidir?</b>",
  ["Alçak sesle \"Başınız sağ olsun, acınızı paylaşıyorum.\" demek", "Yüksek sesle şakalar yapmak", "Gündelik konulardan uzun uzun söz etmek", "Telefonla yüksek sesle konuşmak"], "Ortama uygun.",
  {"B": "Uygunsuz.", "C": "Uygunsuz.", "D": "Uygunsuz."}, "K20 ortama uygun tepki"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "İki kare arasındaki iletişim farkını açıklayınız.", "1'de söz kesme; 2'de sıra bekleme", 6),
   ("b", "Söz almak için kullanılabilecek nazik bir ifade yazınız.", "Sözünü bitirdiysen ben de bir şey ekleyebilir miyim?", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Ali'nin Ece'ye gösterdiği tutumu adlandırınız.", "Empati", 6),
   ("b", "Ali'nin söyleyebileceği empatik iki cümle yazınız.", "Çok üzüldüğünü anlıyorum. Birlikte onaralım mı?", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Kerem ve Defne'nin görüşlerini ve tutumlarını açıklayınız.", "Güneş / rüzgâr; farklı görüş, saygılı", 6),
   ("b", "Kerem'in Defne'ye nazikçe katılmadığını gösteren bir cümle yazınız.", "Rüzgâr enerjisi de önemli ama bence…", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: söz kesme 9, göz teması 15, sıra bekleme 18, alay etme 2.",
  [("a", "Olumlu ve olumsuz davranışların toplamlarını karşılaştırınız.", "Olumlu 33, olumsuz 11", 5),
   ("b", "Söz kesmeyi azaltmak için iki öneri yazınız.", "Konuşma çubuğu, el kaldırma", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Sınıfınızda \"Okul gezisi nereye yapılmalı?\" konusunda bir grup tartışması yapıldığını düşününüz. Tartışmada bir arkadaşınız sizin önerinize sert bir dille karşı çıkıyor, bir başkası sürekli söz kesiyor, bir diğeri ise üzgün görünüyor çünkü önerisi dikkate alınmadı. Bu üç durumun her birinde vereceğiniz uygun tepkileri, kullanacağınız cümlelerle birlikte açıklayan bir yazı yazınız ve tepkilerinizin nedenlerini belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Sert karşı çıkışa tepki (14); söz kesmeye tepki (14); üzgün arkadaşa empati (14); gerekçeler ve yazım (11).", "Yazı yok.",
  puan=53, beklenen="Üç durum için saygılı, empatik ve gerekçeli tepkiler içeren yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K5", "Uygun Tepki", S, O, kok)
