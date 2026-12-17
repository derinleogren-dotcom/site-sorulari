"""6 · T.K.6.1 · Konuşma sürecini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.1"; MET = "Konuşma sürecini yönetebilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · konuşma sürecini yönetme"
GK = "/mnt/project-files/gorseller/turkce/6/T.K.6.1/"
ETIKETLI = {"V01": None, "V03": None}
TARIF = {
 "V01": "İki numaralı panel: 1'de Zeynep konuşurken Ali araya giriyor, iki konuşma balonu üst üste, karışık çizgiler; 2'de Ali parmak kaldırıp bekliyor, tek balon.",
 "V02": "Sahnede kürsüde konuşan Emre; ön tarafta oturan öğretmen, yanında kum saati; perdede sarı kart kaldırılmış; önde dinleyen öğrenciler.",
 "V03": "Dört numaralı kare: 1 aynanın karşısında prova, 2 kütüphanede kaynak tarama, 3 sınıfa konuşma, 4 not kartlarına yazma.",
 "V04": "Sınıfta sunum yapan Can, düşünce balonunda soru işareti; önde iki öğrenci dikkatle bakıyor, arkada bir öğrenci esniyor, bir öğrenci başını sıraya eğmiş.",
 "V05": "Konuşma değerlendirme formu: saat 3 yıldız, kulak 1 yıldız, sıralı kutular 2 yıldız, ses dalgası 3 yıldız.",
 "V06": "Sunum sonunda öne eğilerek selam veren Zeynep, elinde not kartı; perdede kalp ve el sallayan el; alkışlayan arkadaşlar.",
 "G01": "Sütun grafik: 3 dakika süre verilen konuşmalarda öğrencilerin konuştuğu süre: Ali 3, Zeynep 5, Emre 2, Elif 3, Can 4 dakika.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_K1_G01.png", ["Ali", "Zeynep", "Emre", "Elif", "Can"], [3, 5, 2, 3, 4], "Öğrencilerin konuşma süreleri", 6, "Süre (dakika)")
R = "Görseli inceleyiniz.\n\n"
SA = "Bir sınıf tartışmasından iki an verilmiştir. 1. panelde Zeynep konuşurken Ali araya girmiş, ikisi aynı anda konuştuğu için balonlar üst üste binmiş ve sözler karışmıştır. 2. panelde Ali parmağını kaldırmış, Zeynep'in sözünü bitirmesini beklemektedir.\n\n"
SU = "Görselde okul sahnesinde kürsüde konuşan Emre vardır. Her konuşmacıya 3 dakika verilmiştir. Ön tarafta oturan öğretmenin yanında bir kum saati durmaktadır. Perdede sarı bir kart kaldırılmıştır; sarı kart \"Son 1 dakika\", kırmızı kart \"Süre doldu\" anlamına gelmektedir.\n\n"
HZ = "Defne'nin bir konuşmaya hazırlık sürecinden dört kare karışık olarak verilmiştir: 1. karede aynanın karşısında prova yapmakta, 2. karede kütüphanede kaynak taramakta, 3. karede sınıfa konuşmasını yapmakta, 4. karede ana fikirleri not kartlarına yazmaktadır.\n\n"
DI = "Görselde sunum yapan Can vardır. Ön sıradaki iki öğrenci dikkatle dinlemekte, arka sıralardaki bir öğrenci esnemekte, bir öğrenci de başını sıraya eğmektedir. Can'ın düşünce balonunda bir soru işareti vardır.\n\n"
FO = "Görselde Ece'nin konuşmasına öğretmeninin doldurduğu değerlendirme formu vardır (3 yıldız üzerinden). Satırlar: saat (süreye uyma) 3 yıldız, kulak (dinleyicinin ilgisini gözetme) 1 yıldız, sıralı kutular (konuşmanın düzeni) 2 yıldız, ses dalgası (ses tonu ve gürlük) 3 yıldız.\n\n"
KP = "Görselde sunumunu bitiren Zeynep, elindeki not kartlarıyla öne doğru hafifçe eğilerek dinleyicileri selamlamaktadır. Perdedeki son slaytta büyük bir kalp ve el sallayan bir el vardır. Arkadaşları alkışlamaktadır.\n\n"
G1 = "Grafikte, her birine 3 dakika konuşma süresi verilen beş öğrencinin gerçekte kaç dakika konuştuğu verilmiştir."
S = []
S.append(Q("K", ["görselli", "söz alma", "karşılaştırma"], "resim", R + SA + "<b>İki panel karşılaştırıldığında Ali'nin 2. paneldeki davranışının doğru olmasının nedeni nedir?</b>",
  ["Söz sırasına uyarak konuşmanın düzenli ve anlaşılır sürmesini sağlaması", "Tartışmayı tamamen bırakması", "Zeynep'ten daha yüksek sesle konuşması", "Konuyu değiştirmesi"], "A", "Konuşmada söz sırasına uyulur.", "Tek balon, düzenli konuşmayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: söz almayı beklemektedir.", "C": "Ters ilişki: aynı anda konuşmamaktadır.", "D": "Doğru ama ilgisiz: konu değişmemiştir."}, beceri="söz alma kuralı", mantik="K5 karşılaştırma", **V("V01")))
S.append(Q("O", ["görselli", "söz alma", "sonuç"], "resim", R + SA + "<b>1. paneldeki durumun tartışmaya etkisi en çok hangisidir?</b>",
  ["Sözler birbirine karıştığı için iki konuşmacı da anlaşılamaz.", "Tartışma daha düzenli olur.", "Dinleyiciler iki görüşü de daha iyi anlar.", "Zeynep konuşmasını daha kısa sürede bitirir."], "A", "Aynı anda konuşmak iletişimi bozar.", "Balonlar üst üste ve karışıktır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: düzen bozulmuştur.", "C": "Ters ilişki: anlaşılmaz.", "D": "Doğru ama ilgisiz: süreyle ilgili bilgi yoktur."}, beceri="kural ihlalinin sonucu", mantik="K4 sonuç", **V("V01")))
S.append(Q("Z", ["görselli", "süre", "uygulama"], "resim", R + SU + "<b>Sarı kartı gören Emre'nin konuşmasını nasıl yönetmesi gerekir?</b>",
  ["Asıl söylemek istediklerini kısaca tamamlayıp sözünü toparlamaya başlamalıdır.", "Konuşmasına yeni bir konu eklemelidir.", "Konuşmasını hemen yarıda kesip sahneden inmelidir.", "Kartı görmezden gelip istediği kadar konuşmalıdır."], "A", "Konuşmacı süreyi yönetir.", "Sarı kart son dakikayı bildirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süre azalmaktadır.", "C": "Aşırı genelleme: henüz süre bitmemiştir.", "D": "Ters ilişki: süreye uyulmalıdır."}, beceri="süreyi yönetme", mantik="K7 uygulama", **V("V02")))
S.append(Q("K", ["görselli", "süre", "işlev"], "resim", R + SU + "<b>Görseldeki kum saati ve renkli kartların konuşma sürecindeki işlevi nedir?</b>",
  ["Konuşmacının süresini takip edip konuşmasını zamanında bitirmesine yardımcı olmak", "Konuşmanın konusunu belirlemek", "Dinleyicilerin oturacağı yeri göstermek", "Konuşmacının sesini yükseltmek"], "A", "Süre araçları konuşmayı düzenler.", "Kartlar kalan süreyi bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: konu seçimidir.", "C": "Doğru ama ilgisiz: oturma düzenidir.", "D": "Karıştırılan kavram: ses kullanımıdır."}, beceri="süre araçları", mantik="K6 işlev", **V("V02")))
S.append(Q("O", ["görselli", "hazırlık", "sıralama"], "resim", R + HZ + "<b>Defne'nin hazırlık sürecindeki karelerin doğru sırası hangisidir?</b>",
  ["2 - 4 - 1 - 3", "4 - 2 - 1 - 3", "2 - 1 - 4 - 3", "1 - 2 - 4 - 3"], "A", "Hazırlık: bilgi topla, plan yap, prova et, konuş.", "Kaynak tarama, not kartı, prova, konuşma.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bilgi toplanmadan not yazılamaz.", "C": "Karıştırılan kavram: prova nottan sonradır.", "D": "Ters ilişki: prova sona yakındır."}, beceri="hazırlık sırası", mantik="K9 sıralama", sabit_sira=True, **V("V03")))
S.append(Q("Z", ["görselli", "hazırlık", "neden"], "resim", R + HZ + "<b>Defne'nin 1. karedeki aynanın karşısında prova yapmasının konuşmasına katkısı en çok nedir?</b>",
  ["Konuşmasını önceden deneyerek akıcılığını, beden dilini ve süresini kontrol etmek", "Konuşmasının konusunu bulmak", "Kaynaklardan bilgi toplamak", "Dinleyicilerin sorularını önceden yanıtlamak"], "A", "Prova, konuşmanın denenmesidir.", "Akıcılık ve süre provada kontrol edilir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: konu önce belirlenir.", "C": "Karıştırılan kavram: 2. karenin işidir.", "D": "Doğru ama ilgisiz: sorular önceden bilinemez."}, beceri="provanın amacı", mantik="K2 neden", **V("V03")))
S.append(Q("K", ["görselli", "dinleyici", "uyarlama"], "resim", R + DI + "<b>Can'ın dinleyicilerdeki bu durumu fark ettikten sonra yapması en uygun olan hangisidir?</b>",
  ["Dinleyicilere bir soru yöneltip ilgi çekici bir örnekle konuşmasını canlandırmak", "Konuşmasını aynı biçimde sürdürmek", "Esneyen arkadaşına kızmak", "Konuşmasını hiçbir açıklama yapmadan bitirmek"], "A", "Konuşmacı dinleyici tepkisine göre konuşmasını uyarlar.", "İlgi azalmıştır; etkileşim kurulmalıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ilgi düşmektedir.", "C": "Ters ilişki: iletişimi bozar.", "D": "Aşırı genelleme: sorun çözülmez."}, beceri="dinleyiciye göre uyarlama", mantik="K7b uyarlama", **V("V04")))
S.append(Q("O", ["görselli", "dinleyici", "çıkarım"], "resim", R + DI + "<b>Can'ın düşünce balonundaki soru işareti en çok neyi gösterir?</b>",
  ["Dinleyicilerin ilgisinin azaldığını fark edip ne yapması gerektiğini düşündüğünü", "Konuşmasının konusunu unuttuğunu", "Dinleyicilere soru sormak istemediğini", "Sunumunun bittiğini"], "A", "Konuşmacı dinleyiciyi izler.", "Esneyen ve başını eğen öğrenciler vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Ters ilişki: dayanaksızdır.", "D": "Ters ilişki: sunum sürmektedir."}, beceri="dinleyiciyi izleme", mantik="K4b çıkarım", **V("V04")))
S.append(Q("Z", ["görselli", "form", "yorum"], "resim", R + FO + "<b>Forma göre Ece'nin bir sonraki konuşmasında en çok geliştirmesi gereken yön hangisidir?</b>",
  ["Dinleyicilerin ilgisini gözetmek", "Süreye uymak", "Ses tonunu ayarlamak", "Konuşmasını düzenlemek"], "A", "En düşük puanlı ölçüt belirlenir.", "Kulak satırı 1 yıldızdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 3 yıldızdır.", "C": "Ters ilişki: 3 yıldızdır.", "D": "Eksik adım: 2 yıldızdır, en düşüğü değildir."}, beceri="formu yorumlama", mantik="K13 form", **V("V05")))
S.append(Q("K", ["görselli", "form", "öncüllü"], "resim", R + FO + "I. Ece konuşmasını kendisine verilen sürede tamamlamıştır.\nII. Ece'nin konuşmasının düzeni tam puan almamıştır.\nIII. Ece'nin sesi dinleyicilere yetersiz gelmiştir.\n\n<b>Numaralanmış yargılardan hangileri forma göre doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar formla sınanır.", "Saat 3 (I); düzen 2 (II); ses 3 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: ses 3 yıldızdır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="formdan yargı", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "kapanış", "değerlendirme"], "resim", R + KP + "<b>Zeynep'in konuşmasını bitirme biçimiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Dinleyicilere teşekkür edip selam vererek konuşmasını nazik ve düzenli biçimde kapatmıştır.", "Konuşmasını yarıda bırakmıştır.", "Kapanışta yeni bir konuya başlamıştır.", "Dinleyicilerle hiç iletişim kurmamıştır."], "A", "Konuşma uygun bir kapanışla bitirilir.", "Selam, kalp ve el sallama teşekkürü gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: son slayttadır.", "C": "Doğru ama ilgisiz: yeni konu yoktur.", "D": "Ters ilişki: selam vermektedir."}, beceri="kapanışı değerlendirme", mantik="K13b değerlendirme", **V("V06")))
S.append(Q("Z", ["grafikli", "süre", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre süreyi en çok aşan öğrenci ve aştığı süre hangisidir?</b>",
  ["Zeynep, 2 dakika", "Can, 1 dakika", "Zeynep, 5 dakika", "Emre, 1 dakika"], "A", "Verilen süre ile karşılaştırılır.", "5 − 3 = 2", "Doğru cevap A'dır.",
  {"B": "Eksik adım: Can daha az aşmıştır.", "C": "İşlem hatası: toplam süre yazılmıştır.", "D": "Ters ilişki: Emre süreden az konuşmuştur."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("K", ["grafikli", "süre", "yorum"], "grafik", G1 + "\n\n<b>Grafiğe göre konuşma süresini doğru yöneten öğrenciler hangileridir?</b>",
  ["Ali ve Elif", "Zeynep ve Can", "Emre ve Ali", "Yalnız Emre"], "A", "Tam süreye uyanlar bulunur.", "Ali ve Elif 3 dakikadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süreyi aşmışlardır.", "C": "Eksik adım: Emre erken bitirmiştir.", "D": "Ters ilişki: süreyi kullanamamıştır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "Sınıf başkanlığı seçiminde Bora'ya konuşması için 2 dakika verilmiştir. Bora konuşmasına kendini tanıtarak başlamış, ardından sınıf kitaplığını yenileme ve teneffüs oyunları düzenleme projelerini anlatmıştır. Konuşma sırasında bir arkadaşı soru sorunca \"Sorunu konuşmamın sonunda yanıtlayacağım.\" demiş, sonunda soruyu yanıtlamış ve dinleyicilere teşekkür ederek sözünü 2 dakikada bitirmiştir.\n\n<b>Bora'nın konuşma sürecini yönetmesiyle ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Konuşmasını giriş, gelişme ve sonuç düzeninde yapmış, soruyu uygun zamana bırakarak akışı korumuş ve süreye uyarak teşekkürle kapatmıştır.", "Arkadaşının sorusunu hiç yanıtlamadığı için dinleyicilerle iletişim kuramamış, konuşmayı da süresinden önce bitirmiştir.", "Konuşmasında yalnızca kendini tanıtmış, projelerinden hiç söz etmemiş ve konuşmasını teşekkür etmeden bitirmiştir.", "Arkadaşı soru sorunca konuşmasını yarıda kesmiş, ardından süresini aşarak konuşmasını sürdürmüştür."], "A", "Konuşma süreci; düzen, etkileşim ve süre yönetimini kapsar.", "Bora tüm unsurları gözetmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: soruyu yanıtlamıştır.", "C": "Ters ilişki: projelerini anlatmıştır.", "D": "Ters ilişki: süreye uymuştur."}, beceri="süreci değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"İyi bir konuşmacı yalnızca ne söyleyeceğini değil, ---- da önceden planlar; böylece konuşmasını verilen sürede tamamlar.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["her bölüme ne kadar zaman ayıracağını", "hangi kıyafeti giyeceğini", "kimin alkışlayacağını", "dinleyicilerin adlarını"], "A", "Süre planlaması konuşma yönetiminin parçasıdır.", "Cümle süre ile sonuçlanmaktadır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreyle ilgisizdir.", "C": "Doğru ama ilgisiz: konuşmacı belirleyemez.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="süre planlama", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "kural", "olumsuz"], "metin", "<b>Bir sınıf tartışmasında konuşma sürecini doğru yönetmek için yapılanlardan hangisi <u>yanlıştır</u>?</b>",
  ["Karşı görüşteki arkadaşının sözünü keserek kendi görüşünü hemen söylemek", "Söz almak için parmak kaldırmak", "Konuşurken dinleyicilerle göz teması kurmak", "Konuya bağlı kalmak"], "A", "Söz kesmek konuşma kurallarına aykırıdır.", "A dışındakiler doğru davranıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğru davranıştır.", "C": "Ters ilişki: doğru davranıştır.", "D": "Ters ilişki: doğru davranıştır."}, beceri="yanlış davranışı belirleme", mantik="K3 olumsuz"))
S.append(Q("O", ["metin", "süreç", "aşama"], "metin", "\"Konuşmamın konusunu belirledim, hangi kaynaklardan yararlanacağımı seçtim ve ana başlıklarımı sıraladım.\"\n\n<b>Bu sözleri söyleyen öğrenci konuşma sürecinin hangi aşamasındadır?</b>",
  ["Konuşma öncesi hazırlık", "Konuşma sırası", "Konuşma sonrası değerlendirme", "Dinleyicilerle soru-cevap"], "A", "Konuşma süreci öncesi, sırası ve sonrası olarak yönetilir.", "Konu, kaynak ve başlık belirlemek hazırlıktır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: henüz konuşmamıştır.", "C": "Karıştırılan kavram: konuşma yapılmamıştır.", "D": "Karıştırılan kavram: sonraki aşamadır."}, beceri="süreç aşaması", mantik="K10 aşama"))
S.append(Q("Z", ["metin", "süreç", "durum"], "metin", "Sunum yaparken Selin'in elindeki not kartları yere düşmüş ve kartların sırası karışmıştır. Dinleyiciler Selin'e bakmaktadır.\n\n<b>Selin'in bu durumda konuşma sürecini yönetmek için yapması en uygun olan hangisidir?</b>",
  ["Sakin kalıp kısa bir özür dileyerek hatırladığı ana başlıktan konuşmasını sürdürmek", "Ağlayarak sahneden inmek", "Kartları toplarken dinleyicilere sırtını dönüp uzun süre beklemek", "Konuşmayı bırakıp başka bir konuya geçmek"], "A", "Konuşmacı beklenmedik durumları sakinlikle yönetir.", "Ana başlıklar hazırlıkta belirlenmiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: süreç yönetilmez.", "C": "Ters ilişki: iletişim kopar.", "D": "Ters ilişki: konu dağılır."}, beceri="beklenmedik durum", mantik="K11 durum yönetimi", baglam=True))
S.append(Q("K", ["metin", "süreç", "ayırt etme"], "metin", "I. Konuşmaya bir selamlama ile başlamak\nII. Konuşma boyunca saate hiç bakmamak\nIII. Dinleyicilerin sorularını uygun zamanda yanıtlamak\nIV. Konuşmayı bir teşekkürle bitirmek\n\n<b>Numaralanmış davranışlardan hangisi konuşma sürecini yönetmeye uygun <u>değildir</u>?</b>",
  ["II", "I", "III", "IV"], "A", "Süre takibi konuşma yönetiminin parçasıdır.", "Saate bakmamak süreyi aşmaya yol açar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="uygun olmayanı ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "süreç", "eşleştirme"], "metin", "I. Giriş   a) Ana düşünceleri örneklerle açıklamak\nII. Gelişme   b) Konuyu tanıtıp dinleyicinin ilgisini çekmek\nIII. Sonuç   c) Söylenenleri toparlayıp teşekkür etmek\n\n<b>Konuşma bölümleri yapılması gerekenlerle doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"], "A", "Konuşma bölümlerinin işlevleri farklıdır.", "Giriş ilgi çeker, gelişme açıklar, sonuç toparlar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: giriş ve sonuç karışmıştır.", "D": "Karıştırılan kavram: gelişme ve sonuç karışmıştır."}, beceri="bölüm-işlev eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
O = []
O.append(M("K", "resim", R + SA.strip(),
  [("a", "İki paneldeki Ali'nin davranışlarını karşılaştırınız.", "1'de Zeynep'in sözünü kesip aynı anda konuşuyor; 2'de parmak kaldırıp sırasını bekliyor.", 6),
   ("b", "Söz sırasına uymanın tartışmaya katkısını yazınız.", "Herkes anlaşılır, görüşler düzenli dinlenir, saygılı bir ortam oluşur.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Karşılaştırma yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + HZ.strip(),
  [("a", "Kareleri doğru sıraya koyunuz.", "2 - 4 - 1 - 3", 6),
   ("b", "Not kartlarının konuşma sırasında Defne'ye nasıl yardımcı olacağını yazınız.", "Ana fikirleri sırayla hatırlatır, konudan sapmasını önler.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Sıralama yapılamamış.", **W("V03")))
O.append(M("O", "resim", R + DI.strip(),
  [("a", "Dinleyicilerin tepkilerini yazınız.", "İkisi dikkatle dinliyor; biri esniyor, biri başını sıraya eğmiş.", 6),
   ("b", "Can'ın konuşmasını sürdürmek için yapabileceği iki uyarlamayı yazınız.", "Dinleyicilere soru sormak · ilginç bir örnek ya da görsel göstermek · sesini canlandırmak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her uyarlama 3.", "Tepkiler belirlenememiş.", **W("V04")))
O.append(M("Z", "grafik", G1,
  [("a", "Süreyi aşan ve süreyi tam kullanmayan öğrencileri yazınız.", "Aşan: Zeynep, Can · Tam kullanmayan: Emre", 5),
   ("b", "Zeynep'in bir sonraki konuşmasında süreye uyması için bir öneri yazınız.", "Prova yaparken süre tutmalı, her bölüme ayıracağı zamanı önceden planlamalıdır.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Sınıfınızda \"Türkçemizin güzel sözcükleri\" konulu 3 dakikalık bir konuşma yapacağınızı düşününüz. Konuşma sürecinizi nasıl yöneteceğinizi anlatan bir plan yazınız. Planınızda konuşma öncesi hazırlığınızı, konuşmanızın giriş-gelişme-sonuç bölümlerini, süreyi nasıl kullanacağınızı ve dinleyicilerin tepkilerine ya da sorularına nasıl yaklaşacağınızı açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Hazırlık 10; giriş-gelişme-sonuç planı 15; süre yönetimi 10; dinleyici tepkisi ve sorular 10; en az 8 cümle 3; yazım-noktalama 5.", "Plan yazılmamış.",
  puan=53, beklenen="Hazırlık, bölümler, süre ve dinleyici yönetimini içeren en az 8 cümlelik konuşma planı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K1", "Konuşma Sürecini Yönetme", S, O, kok)
