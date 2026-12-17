"""7 · T.K.7.8 · Hazırlıksız konuşma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.8"; MET = "Hazırlıksız konuşma yapabilme"
H = "1. Tema · 3-4. hafta · hazırlıksız konuşma"
ETIKETLI = {}
TARIF = {
 "V01": "Ece kavanozdan futbol konusunu çekiyor.", "V02": "Can'ın telefonu çalıyor.", "V03": "Öğretmen Defne'ye ani soru soruyor.",
 "V04": "Yeni öğrenci Yusuf kendini tanıtıyor.", "V05": "Elif'e sokak röportajı.", "V06": "Kerem bir dakika konuşma yapıyor.",
 "G01": "Sütun grafik: hazırlıksız konuşmada yaşanan zorluklar.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.8/"
bar(GK + "T7_K8_G01.png", ["Heyecan", "Söz bulamama", "Konudan sapma", "Süreyi aşma"], [13, 8, 5, 4], "Hazırlıksız konuşmada en çok yaşanan zorluk", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "masada katlanmış kâğıtlarla dolu bir cam kavanoz vardır; Ece'ye çıkan konu futbol topu resmiyle gösterilmiştir; yanında bir dakikaya ayarlı kronometre bulunur.",
"V02": "salonda kitap okuyan Can'ın telefonu çalmaktadır; Can telefonu kulağına götürmüştür; konuşma balonunda selamlaşan bir çocuk ve saat simgeleri vardır.",
"V03": "öğretmen birden Defne'yi göstermektedir; Defne sırasından kalkmıştır, başının üstünde ampul vardır; diğer öğrenciler ona dönmüştür.",
"V04": "sınıfa yeni gelen Yusuf sınıfın önündedir; konuşma balonunda bisiklet, kitap ve futbol topu simgeleri vardır; sınıf arkadaşları gülümseyerek bakmaktadır.",
"V05": "bir muhabir Elif'e dönmüş soru sormaktadır; yerde bir kamera vardır; Elif'in konuşma balonunda ağaçlı, banklı bir park resmi vardır.",
"V06": "kronometrede bir dakikalık dilim vardır ve yarısı dolmuştur; Kerem'in elinde deniz ve martı resimli bir konu kartı vardır; arkadaşları onu dinlemektedir.",
}.items()}
ILKE = "Hazırlıksız konuşmada konuşmacı; konuyu hızla belirler, düşüncelerini kısa bir giriş-gelişme-sonuç düzeninde toparlar, heyecanını yönetir, konudan sapmadan ve süreyi aşmadan konuşur."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="hazırlıksız konuşma", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="hazırlıksız konuşma", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="hazırlıksız konuşma", mantik=mantik, **k)
GT = "Grafikte 30 öğrenciye hazırlıksız konuşmada en çok hangi zorluğu yaşadıkları sorulmuş; her öğrenci bir cevap vermiştir.\n\n"
S = []
S.append(q("K", ["tür"], "V01", "", "<b>Görseldeki etkinlik hangi tür konuşmaya örnektir?</b>",
  ["Hazırlıksız konuşma", "Hazırlıklı sunum", "Münazara", "Panel"], "Kura + bir dakika.", {"B": "Hazırlık yok.", "C": "Yok.", "D": "Yok."}, "K1 tür tanıma"))
S.append(q("O", ["strateji"], "V01", "", "<b>Ece'nin bir dakikada etkili konuşabilmesi için ilk yapması gereken hangisidir?</b>",
  ["Futbolla ilgili söyleyeceği iki üç ana düşünceyi zihninde hızla sıralamak", "Futbolun tarihini baştan sona anlatmaya çalışmak", "Konuyu değiştirmek", "Süre bitene kadar susmak"], "Hızlı plan.",
  {"B": "Sığmaz.", "C": "Kural dışı.", "D": "Kaçınma."}, "K2 hızlı plan"))
S.append(q("K", ["telefon"], "V02", "", "<b>Can'ın konuşma balonundaki simgelere göre telefon konuşmasının içeriği nedir?</b>",
  ["Selamlaşıp bir buluşma zamanı belirlemek", "Bir haber okumak", "Bir tartışma yapmak", "Bir şiir okumak"], "Selamlaşma + saat.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K3 telefon içeriği"))
S.append(q("O", ["nezaket"], "V02", "", "<b>Can'ın beklenmedik bu telefon konuşmasına en uygun başlangıcı hangisidir?</b>",
  ["\"Alo, merhaba, buyurun; ben Can.\"", "\"Ne var?\"", "\"Kimsin sen?\"", "Hiçbir şey söylemeden dinlemek"], "Nezaket.",
  {"B": "Kaba.", "C": "Kaba.", "D": "Uygunsuz."}, "K4 nazik başlangıç"))
S.append(q("K", ["ani soru"], "V03", "", "<b>Defne'nin başının üstündeki ampul neyi göstermektedir?</b>",
  ["Hazırlıksız soruya hızla bir cevap bulduğunu", "Sınıfın karanlık olduğunu", "Defne'nin yorgun olduğunu", "Öğretmenin ışığı açtığını"], "Fikir.",
  {"B": "Yüzey.", "C": "Yok.", "D": "Yüzey."}, "K5 ampul anlamı"))
S.append(q("Z", ["öncüllü"], "V03", "I. Defne konuşmaya önceden hazırlanmıştır.\nII. Diğer öğrencilerin ona dönmesi, dinlemeye hazır olduklarını gösterir.\nIII. Defne'den beklenmedik bir anda söz alması istenmiştir.\n\n", "<b>Numaralanmış yargılardan hangileri görsele uygundur?</b>",
  ["II ve III", "Yalnız I", "I ve II", "I, II ve III"], "I yanlış.", {"B": "Yanlış.", "C": "I yanlış.", "D": "I yanlış."}, "K6 öncüllü ani soru"))
S.append(q("O", ["tanıtma"], "V04", "", "<b>Yusuf'un kendini tanıtırken balonundaki simgelerle anlattığı bilgiler hangisidir?</b>",
  ["İlgi alanları: bisiklet sürmek, kitap okumak, futbol oynamak", "Ailesinin meslekleri", "Daha önceki okulunun adı", "Sevdiği yemekler"], "Simgeler.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K7 kendini tanıtma"))
S.append(q("K", ["sıra"], "V04", "", "<b>Yusuf'un kendini tanıtma konuşması için en uygun sıra hangisidir?</b>",
  ["Selamlama ve adını söyleme – ilgi alanlarını anlatma – tanışmaktan memnuniyetini belirtme", "İlgi alanları – adını söyleme – selamlama", "Teşekkür – ilgi alanları – adını söyleme", "Adını söylemeden yalnızca ilgi alanlarını sayma"], "Giriş-gelişme-sonuç.",
  {"B": "Ters.", "C": "Ters.", "D": "Eksik."}, "K8 tanıtma sırası"))
S.append(q("O", ["röportaj"], "V05", "", "<b>Muhabirin sorusu en çok hangisi olabilir?</b>",
  ["\"Mahallenizdeki yeni park hakkında ne düşünüyorsunuz?\"", "\"Bugün hava kaç derece?\"", "\"Hangi takımı tutuyorsunuz?\"", "\"En sevdiğiniz yemek nedir?\""], "Park.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K9 röportaj sorusu"))
S.append(q("Z", ["cevap"], "V05", "", "<b>Elif'in bu hazırlıksız soruya vereceği en etkili cevap hangisidir?</b>",
  ["\"Bence çok güzel oldu; çünkü artık çocuklar güvenle oynayabiliyor. Yine de biraz daha ağaç dikilse daha iyi olur.\"", "\"Bilmiyorum.\"", "\"Parklar, şehirlerdeki yeşil alanlardır.\"", "\"Dün akşam çok güzel bir film izledim.\""], "Görüş + gerekçe + öneri.",
  {"B": "Kaçınma.", "C": "Tanım.", "D": "Konu dışı."}, "K10 etkili cevap"))
S.append(q("K", ["süre"], "V06", "", "<b>Kronometreye göre Kerem'in konuşmasında hangi aşamaya gelmesi beklenir?</b>",
  ["Konuşmasının ortasına; düşüncelerini açıklayıp örneklemeye", "Konuşmasını bitirmeye", "Henüz konuşmaya başlamaya", "Süreyi aşmaya"], "Yarı.",
  {"B": "Erken.", "C": "Geç.", "D": "Yok."}, "K11 süre aşaması"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre öğrencilerin hazırlıksız konuşmada en çok yaşadığı zorluk hangisidir?</b>",
  ["Heyecan", "Söz bulamama", "Konudan sapma", "Süreyi aşma"], "13.", {"B": "8.", "C": "5.", "D": "4."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Konudan sapma ve süreyi aşma zorluklarını yaşayan öğrenci sayısı, heyecan yaşayanlardan kaç eksiktir?</b>",
  ["4", "9", "13", "8"], "13-9.", {"B": "Toplam.", "C": "Değer.", "D": "Yanlış."}, "K13 grafik fark"))
S.append(gr("Z", ["öneri"], "<b>Grafiğe göre öğretmenin öncelikli olarak yapması gereken çalışma hangisidir?</b>",
  ["Kısa ve sık hazırlıksız konuşma etkinlikleriyle öğrencilerin heyecanlarını yönetmelerine yardımcı olmak", "Süreyi aşmayı önlemek için konuşma süresini kısaltmak", "Hazırlıksız konuşma etkinliklerini kaldırmak", "Yalnızca konudan sapmaya odaklanmak"], "En büyük sorun.",
  {"B": "Küçük sorun.", "C": "Kaçınma.", "D": "Küçük sorun."}, "K14 grafikten öncelik"))
S.append(t("K", ["örnek"], "<b>Aşağıdakilerden hangisi hazırlıksız konuşmaya örnektir?</b>",
  ["Bir düğünde birden söz verilen birinin gelin ve damada iyi dileklerini söylemesi", "Bir haftadır hazırlanan öğrencinin bilim şenliğinde sunum yapması", "Bir öğretmenin ders planına göre konu anlatması", "Bir sunucunun yazılı metinden haber okuması"], "Ani.",
  {"B": "Hazırlıklı.", "C": "Hazırlıklı.", "D": "Okuma."}, "K15 hazırlıksız örnek"))
S.append(t("O", ["heyecan"], "\"Nisa, sınıfta birden söz verildiğinde çok heyecanlanıp elleri titremeye başlamıştır.\"\n\n<b>Nisa'nın heyecanını yönetmek için yapabileceği en uygun davranış hangisidir?</b>",
  ["Derin bir nefes alıp ilk cümlesini sakin ve yavaş söylemek", "Hiçbir şey söylemeden oturmak", "Çok hızlı konuşarak hemen bitirmek", "Başkasının adına konuşmasını istemek"], "Nefes + yavaşlık.",
  {"B": "Kaçınma.", "C": "Anlaşılmaz.", "D": "Kaçınma."}, "K16 heyecan yönetimi"))
S.append(t("Z", ["öncüllü"], "\"Selim'e 'Okulumuzun en sevdiğin yeri' konusunda bir dakika konuşma verilmiştir. Selim şunları yapmıştır: (I) Kütüphaneyi seçip neden sevdiğini iki gerekçeyle açıkladı. (II) Konuşmanın ortasında dünkü maçtan söz etmeye başladı. (III) 'Kısacası kütüphane benim için okulun kalbidir.' diyerek bitirdi.\"\n\n<b>Numaralanmış davranışlardan hangileri başarılı bir hazırlıksız konuşmaya uygundur?</b>",
  ["I ve III", "Yalnız I", "II ve III", "I, II ve III"], "II sapma.", {"B": "III de.", "C": "II sapma.", "D": "II sapma."}, "K17 öncüllü hazırlıksız"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi hazırlıksız konuşmayı en başarılı biçimde yapmıştır?</b>",
  ["\"Kar\" konusu çıkan Esra, karın sevdiği yönünü bir anısıyla anlatıp karın trafiğe etkisini de ekleyerek bir dakikada konuşmasını toparladı.", "\"Kar\" konusu çıkan Okan, konuyu beğenmeyip başka bir konudan bahsetti.", "\"Kar\" konusu çıkan Ece, \"Kar beyazdır.\" deyip sustu.", "\"Kar\" konusu çıkan Hakan, süreyi iki katına çıkarıp karla ilgili bildiği her şeyi sıraladı."], "Düzen + süre.",
  {"B": "Sapma.", "C": "Yetersiz.", "D": "Süre aşımı."}, "K18 başarılı örnek"))
S.append(t("K", ["toparlama"], "<b>Hazırlıksız konuşmayı bitirirken kullanılabilecek en uygun ifade hangisidir?</b>",
  ["\"Kısacası…\"", "\"Bir de şunu da anlatayım, uzun bir hikâye…\"", "\"Neyse, ne diyordum?\"", "\"Başka bir şey bilmiyorum.\""], "Sonuç ifadesi.",
  {"B": "Uzatır.", "C": "Dağınık.", "D": "Zayıf."}, "K19 kapanış ifadesi"))
S.append(t("Z", ["düzen"], "\"Berk'e birden 'Teknoloji hayatımızı nasıl değiştirdi?' sorusu sorulmuştur.\"\n\n<b>Berk'in kısa sürede düzenli bir cevap vermesi için en uygun yapı hangisidir?</b>",
  ["Görüşünü bir cümleyle söyleme – iki örnekle destekleme – kısa bir sonuçla bağlama", "Aklına gelen ilk örnekleri sırasız sıralama", "Yalnızca \"Çok değiştirdi.\" deme", "Soruyu yanıtlamadan başka bir soru sorma"], "Mini yapı.",
  {"B": "Dağınık.", "C": "Yetersiz.", "D": "Kaçınma."}, "K20 mini yapı"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Ece'nin konuşması için iki ana düşünce yazınız.", "Futbolun takım ruhu; sağlığa yararı vb.", 6),
   ("b", "Konuşma için bir giriş ve bir kapanış cümlesi yazınız.", "Özgün cümleler", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Yusuf'un ilgi alanlarını yazınız.", "Bisiklet, kitap, futbol", 6),
   ("b", "Yusuf'un yerinde olsaydınız söyleyeceğiniz üç cümlelik bir tanıtma konuşması yazınız.", "Selam + ilgi + memnuniyet", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Muhabirin sorabileceği bir soru yazınız.", "Yeni park hakkında ne düşünüyorsunuz?", 6),
   ("b", "Elif'in görüş, gerekçe ve öneri içeren cevabını yazınız.", "Özgün cevap", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: heyecan 13, söz bulamama 8, konudan sapma 5, süreyi aşma 4.",
  [("a", "En çok ve en az yaşanan zorluk arasındaki farkı yazınız.", "13-4=9", 5),
   ("b", "Söz bulamama sorununu aşmak için iki öneri yazınız.", "Anahtar kelime düşünme, 5N1K soruları", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Sınıfta kuradan \"Bir günlüğüne öğretmen olsaydım\" konusu çıktığını ve bir dakika hazırlıksız konuşacağınızı düşününüz. Konuşmanızın metnini yazınız. Metninizde kısa bir girişle ilgiyi çekiniz, en az iki düşünceyi örnekle destekleyiniz ve \"Kısacası…\" gibi bir ifadeyle toparlayınız. Ardından böyle bir konuşmada heyecanınızı yönetmek için uygulayacağınız iki yolu yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "İlgi çekici giriş (8); iki düşünce ve örnek (18); toparlayıcı sonuç (8); heyecan yönetimi iki yol (12); yazım (7).", "Metin yok.",
  puan=53, beklenen="Kısa, düzenli, örnekli hazırlıksız konuşma metni ve heyecan yönetimi önerileri.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K8", "Hazırlıksız Konuşma", S, O, kok)
