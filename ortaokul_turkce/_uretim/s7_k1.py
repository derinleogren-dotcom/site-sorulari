"""7 · T.K.7.1 · Konuşma sürecini yönetme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.1"; MET = "Konuşma sürecini yönetebilme"
H = "1. Tema · 1-2. hafta · konuşma süreci"
ETIKETLI = {}
TARIF = {
 "V01": "Konuşma süreci: araştırma, plan, prova, sunum.", "V02": "Zeynep not kartlarıyla konuşuyor.", "V03": "Ali ayna karşısında prova yapıyor.",
 "V04": "Kerem'in 5 dakikalık süresi doluyor.", "V05": "Defne çocuklara ve velilere farklı anlatıyor.", "V06": "Konuşma planı: giriş, ana bölüm, kapanış.",
 "G01": "Sütun grafik: konuşma hazırlığında aşamalara ayrılan süre.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.1/"
bar(GK + "T7_K1_G01.png", ["Araştırma", "Plan", "Prova", "Sunum"], [30, 15, 20, 5], "Konuşma hazırlığında aşamalara ayrılan süre", 35, "Süre (dakika)")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "oklarla birbirine bağlanmış dört kutu vardır: 1. kutuda kitap ve büyüteç, 2. kutuda maddeli not kartları, 3. kutuda ayna ve kum saati, 4. kutuda kürsü ve ses dalgası bulunur.",
"V02": "Zeynep kürsüde konuşmaktadır; elinde ve kürsünün üstünde üç küçük not kartı vardır; kartlarda sırasıyla el sallama, ampul ve tik simgeleri bulunur.",
"V03": "Ali evde boy aynasının önünde konuşmaktadır; komodinde bir kronometre vardır; Ece koltukta oturmuş onu dinlemektedir.",
"V04": "Kerem kürsüde konuşmaktadır; sınıfın arka duvarındaki saatte konuşmaya ayrılan 5 dakikalık dilim boyanmıştır; öğretmen kumunun çoğu akmış bir kum saatini göstermektedir.",
"V05": "iki kare vardır: 1. karede Defne halıda oturan anaokulu çocuklarına büyük resimli bir kitap göstererek anlatmaktadır; 2. karede Defne veli toplantısında sıralarda oturan yetişkinlere grafikli bir sunum yapmaktadır.",
"V06": "soldan sağa üç kutudan oluşan bir şema vardır (dar-geniş-dar): 1. kutuda el sallayan figür ve soru işareti, 2. geniş kutuda ampul, grafik ve resim, 3. kutuda tik ve el sallama simgesi bulunur.",
}.items()}
ILKE = "Konuşma süreci; konuyu araştırma, plan yapma, prova etme, sunma ve süreyi, dinleyiciyi dikkate alarak yönetme aşamalarından oluşur."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="konuşma süreci", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="konuşma süreci", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="konuşma süreci", mantik=mantik, **k)
GT = "Grafikte Selin'in 5 dakikalık bir sınıf konuşması için hazırlık aşamalarına ayırdığı süreler verilmiştir.\n\n"
S = []
S.append(q("K", ["aşama"], "V01", "", "<b>Şemadaki 3. kutu konuşma sürecinin hangi aşamasını göstermektedir?</b>",
  ["Prova", "Araştırma", "Plan", "Sunum"], "Ayna + kum saati.", {"B": "1.", "C": "2.", "D": "4."}, "K1 aşama tanıma"))
S.append(q("O", ["sıra mantığı"], "V01", "", "<b>Şemadaki sıralamanın mantığı ile ilgili en doğru açıklama hangisidir?</b>",
  ["Her aşama bir öncekinin üzerine kurulur; araştırmadan plana, plandan provaya, provadan sunuma geçilir.", "Aşamaların sırası önemli değildir.", "Sunum en başta yapılmalıdır.", "Prova, araştırmadan önce yapılır."], "Sıralı süreç.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K2 süreç mantığı"))
S.append(q("K", ["not kartı"], "V02", "", "<b>Zeynep'in kartlarındaki simgeler konuşmanın hangi bölümlerini temsil etmektedir?</b>",
  ["Giriş – gelişme – sonuç", "Sonuç – giriş – gelişme", "Gelişme – sonuç – giriş", "Giriş – sonuç – gelişme"], "El sallama, ampul, tik.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K3 kart-bölüm"))
S.append(q("O", ["yarar"], "V02", "", "<b>Not kartı kullanmanın Zeynep'e sağladığı en önemli yarar hangisidir?</b>",
  ["Konuşmanın akışını kaybetmeden, metni ezberden okumadan konuşabilmesi", "Konuşmasını daha kısa tutması", "Dinleyicilerle göz teması kurmaması", "Konuşmayı kâğıttan okuması"], "Akış.",
  {"B": "İlgisiz.", "C": "Ters.", "D": "Ters."}, "K4 not kartı yararı"))
S.append(q("K", ["prova"], "V03", "", "<b>Ali'nin prova sırasında kronometre kullanmasının amacı hangisidir?</b>",
  ["Konuşmasının kendisine ayrılan süreye sığıp sığmadığını kontrol etmek", "Ece'nin ne kadar dinlediğini ölçmek", "Aynanın önünde ne kadar durduğunu görmek", "Konuşmasını hızlandırmak"], "Süre kontrolü.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Amaç değil."}, "K5 prova süresi"))
S.append(q("Z", ["öncüllü"], "V03", "I. Ayna, Ali'nin beden dilini gözlemlemesini sağlar.\nII. Ece'nin dinlemesi, Ali'ye bir dinleyiciden geri bildirim alma fırsatı verir.\nIII. Prova, konuşmanın gerçek sunumda daha akıcı olmasına katkı sağlar.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız I", "I ve II", "II ve III"], "Üçü de.", {"B": "Eksik.", "C": "III de.", "D": "I de."}, "K6 öncüllü prova"))
S.append(q("O", ["süre"], "V04", "", "<b>Görsele göre Kerem'in bu anda yapması gereken en uygun davranış hangisidir?</b>",
  ["Konuşmasını kısa bir sonuç cümlesiyle toparlayıp bitirmek", "Yeni bir konuya başlamak", "Süreyi dikkate almadan konuşmayı sürdürmek", "Konuşmayı yarıda bırakıp yerine oturmak"], "Süre dolmak üzere.",
  {"B": "Süre yok.", "C": "Kural dışı.", "D": "Sonuçsuz."}, "K7 süre yönetimi"))
S.append(q("K", ["dinleyici"], "V05", "", "<b>Defne'nin iki karedeki konuşmasında neyi farklılaştırdığı anlaşılmaktadır?</b>",
  ["Dinleyicinin yaşına ve ihtiyacına göre anlatım biçimini ve materyalini", "Konuşmanın yapıldığı günü", "Giydiği kıyafeti", "Konuşmanın konusunu tamamen"], "Uyarlama.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Biçim değişiyor."}, "K8 dinleyiciye uyarlama"))
S.append(q("Z", ["seçim"], "V05", "Defne şimdi de ortaokul öğrencilerine aynı konuda konuşma yapacaktır.\n\n", "<b>Defne'nin bu dinleyiciler için en uygun tercihi hangisi olur?</b>",
  ["Yaşlarına uygun örnekler, görseller ve kısa sorularla etkileşimli bir anlatım", "Yalnızca büyük resimli bir masal kitabı okumak", "Yetişkinler için hazırlanmış ayrıntılı grafikleri olduğu gibi kullanmak", "Hiç materyal kullanmadan uzun bir konuşma yapmak"], "Ara yaş grubu.",
  {"B": "Çok küçük.", "C": "Ağır.", "D": "Sıkıcı."}, "K9 yeni dinleyici"))
S.append(q("O", ["plan"], "V06", "", "<b>Şemadaki ortadaki kutunun diğerlerinden geniş olmasının nedeni hangisidir?</b>",
  ["Konuşmanın en uzun ve ayrıntılı bölümünün ana bölüm olması", "Girişin en uzun bölüm olması", "Kapanışın en önemli bölüm olması", "Ortadaki kutuda daha az bilgi bulunması"], "Gelişme.",
  {"B": "Dar.", "C": "Dar.", "D": "Ters."}, "K10 plan oranı"))
S.append(q("K", ["giriş"], "V06", "", "<b>Şemanın 1. kutusundaki soru işareti, girişte hangi tekniğin kullanılacağını göstermektedir?</b>",
  ["Dinleyiciye merak uyandıran bir soru sorarak ilgi çekme", "Konuyu özetleme", "Teşekkür etme", "Grafik gösterme"], "Soru.",
  {"B": "Sonuç.", "C": "Kapanış.", "D": "Ana bölüm."}, "K11 giriş tekniği"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre Selin hazırlıkta en çok zamanı hangi aşamaya ayırmıştır?</b>",
  ["Araştırma", "Plan", "Prova", "Sunum"], "30.", {"B": "15.", "C": "20.", "D": "5."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Selin'in sunum öncesi aşamalara (araştırma, plan, prova) ayırdığı toplam süre kaç dakikadır?</b>",
  ["65", "70", "50", "45"], "30+15+20.", {"B": "Sunum dahil.", "C": "Yanlış.", "D": "Yanlış."}, "K13 grafik toplam"))
S.append(gr("Z", ["yorum"], "<b>Grafikle ilgili en doğru yorum hangisidir?</b>",
  ["5 dakikalık bir konuşma için hazırlığa sunum süresinin çok katı zaman ayrılmıştır; bu, iyi bir konuşmanın emek istediğini gösterir.", "Selin hazırlığa hiç zaman ayırmamıştır.", "Prova, araştırmadan daha uzun sürmüştür.", "Plan aşaması gereksiz görülmüştür."], "65 vs 5.",
  {"B": "Ters.", "C": "20<30.", "D": "15 dk."}, "K14 grafik yorum"))
S.append(t("K", ["araştırma"], "\"Emre, 'Kuşların göçü' konulu bir konuşma yapacaktır.\"\n\n<b>Emre'nin konuşma sürecinin ilk aşamasında yapması gereken hangisidir?</b>",
  ["Konuyla ilgili güvenilir kaynaklardan bilgi toplamak", "Hemen sınıfın önüne çıkıp konuşmak", "Konuşmanın sonunda ne diyeceğini ezberlemek", "Dinleyicilere teşekkür cümlesi hazırlamak"], "Araştırma.",
  {"B": "Hazırlıksız.", "C": "Ezber.", "D": "Son."}, "K15 ilk aşama"))
S.append(t("O", ["sorun"], "\"Ayşe, konuşması sırasında heyecanlanıp ne diyeceğini unutmuş, uzun süre sessiz kalmıştır.\"\n\n<b>Ayşe'nin bir sonraki konuşmasında bu durumu önlemek için yapabileceği en etkili hazırlık hangisidir?</b>",
  ["Anahtar kelimeleri not kartlarına yazıp birkaç kez prova yapmak", "Konuşmayı hiç hazırlanmadan yapmak", "Konuşmasını kelimesi kelimesine ezberlemek", "Konuşma yapmayı reddetmek"], "Kart + prova.",
  {"B": "Ters.", "C": "Ezber kırılgan.", "D": "Kaçınma."}, "K16 sorun-çözüm"))
S.append(t("Z", ["öncüllü"], "\"Burak'ın konuşma hazırlığı: (I) Konuyu üç kaynaktan araştırdı. (II) Konuşmasını giriş, gelişme, sonuç bölümlerine ayırdı. (III) Hiç prova yapmadı. (IV) Konuşma sırasında süreyi kontrol etmedi.\"\n\n<b>Numaralanmış davranışlardan hangileri konuşma sürecini iyi yönettiğini göstermektedir?</b>",
  ["I ve II", "III ve IV", "I ve IV", "II ve III"], "I, II olumlu.", {"B": "Olumsuz.", "C": "IV olumsuz.", "D": "III olumsuz."}, "K17 öncüllü süreç"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi konuşma sürecini en iyi yönetmiştir?</b>",
  ["Elif, konusunu araştırıp plan yaptı, ailesine prova etti ve sunumda süreyi saatinden takip ederek zamanında bitirdi.", "Can, konuşmasını sunumdan bir gün önce hazırlayıp hiç prova yapmadan sundu.", "Deniz, konuşmasını kâğıttan okuyarak ve dinleyicilere hiç bakmadan sundu.", "Kemal, plan yapmadan aklına gelenleri anlatıp süresini aştı."], "Tüm aşamalar.",
  {"B": "Prova yok.", "C": "Okuma.", "D": "Plansız."}, "K18 iyi yönetim örneği"))
S.append(t("K", ["uyarlama"], "\"Zehra konuşurken dinleyicilerin esnediğini ve sıkıldığını fark etmiştir.\"\n\n<b>Zehra'nın konuşma sırasında yapabileceği en uygun uyarlama hangisidir?</b>",
  ["Dinleyicilere bir soru yöneltip konuya ilginç bir örnek eklemek", "Daha hızlı ve monoton konuşmak", "Konuşmayı hemen bitirip çıkmak", "Dinleyicilere kızmak"], "Etkileşim.",
  {"B": "Kötüleştirir.", "C": "Kaçınma.", "D": "Uygunsuz."}, "K19 anlık uyarlama"))
S.append(t("Z", ["sıralama"], "I. Konuşmanın planını hazırlama\nII. Konuyu ve amacı belirleme\nIII. Konuşmayı sunma\nIV. Prova yapma\nV. Konu hakkında bilgi toplama\n\n<b>Konuşma sürecinin doğru sıralaması hangisidir?</b>",
  ["II – V – I – IV – III", "V – II – I – III – IV", "II – I – V – IV – III", "I – II – V – IV – III"], "Amaç, araştırma, plan, prova, sunum.",
  {"B": "Amaç önce, prova sunumdan önce.", "C": "Araştırma plandan önce.", "D": "Amaç önce."}, "K20 süreç sıralama"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Dört kutunun gösterdiği aşamaları sırasıyla yazınız.", "Araştırma, plan, prova, sunum", 6),
   ("b", "Prova aşamasında yapılması gereken iki şeyi yazınız.", "Süre tutmak, beden dilini kontrol etmek", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Kerem'in durumunu süre yönetimi açısından açıklayınız.", "Süresi dolmak üzere", 6),
   ("b", "Kerem için uygun bir kapanış cümlesi yazınız.", "Kısacası … Dinlediğiniz için teşekkür ederim.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Defne'nin iki dinleyici grubuna göre yaptığı iki değişikliği yazınız.", "Materyal (resimli kitap/grafik), dil düzeyi", 6),
   ("b", "Dinleyiciye göre uyarlama yapmanın önemini açıklayınız.", "Anlaşılırlık ve ilgi", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: araştırma 30, plan 15, prova 20, sunum 5 dakika.",
  [("a", "Hazırlık süresinin sunum süresinin kaç katı olduğunu yazınız.", "65/5 = 13 kat", 5),
   ("b", "Selin'in süre dağılımını değerlendirip bir öneri yazınız.", "Dengeli; plan biraz artırılabilir vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okulunuzda \"Kitap okumanın faydaları\" konulu 3 dakikalık bir konuşma yapacaksınız. Konuşma sürecinizi yönetmek için bir hazırlık planı yazınız. Planınızda araştırma (kaynaklar), konuşma planı (giriş, gelişme, sonuç için birer madde), prova yöntemi ve süre yönetimi aşamalarını açıklayınız; dinleyicilerin ilgisini kaybettiğinizi fark ederseniz ne yapacağınızı belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Araştırma (9); konuşma planı (12); prova yöntemi (9); süre yönetimi (9); anlık uyarlama (8); yazım (6).", "Plan yok.",
  puan=53, beklenen="Araştırma, plan, prova, süre ve uyarlamayı kapsayan konuşma hazırlık planı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K1", "Konuşma Süreci", S, O, kok)
