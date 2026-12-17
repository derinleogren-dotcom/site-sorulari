"""7 · T.O.7.5 · Metnin yüzey anlamını belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.5"; MET = "Metnin yüzey anlamını belirleyebilme"
H = "1. Tema · 1-6. hafta · yüzey anlam (5N1K)"
ETIKETLI = {}
TARIF = {
 "V01": "Şafakta iskelede martı sürüsü; uzakta yüksekte dalış deneyen tek martı.",
 "V02": "Dört kare: martı suya çarpar; gece dinlenir; sabah yükselir; bulutların üstünde süzülür.",
 "V03": "Atletizm pisti: Defne koşuyor, öğretmen kronometre tutuyor, Ali su şişesiyle bekliyor.",
 "V04": "Akşam 8.00, dede ve Can fotoğraf albümüne bakıyor.",
 "V05": "Okul bahçesinde Emre model uçak uçuruyor; öğretmen süre tutuyor; Elif not alıyor.",
 "V06": "Bayrak töreni: Ali bayrağı çekiyor.",
 "V07": "Karlı dağ yolunda kağnının yanında yürüyen yaşlı kadın.",
 "V08": "Millî Mücadele sergisi: kağnı, telgraf, gazete; öğretmen telgrafı gösteriyor.",
 "V09": "Sabah sokakta eskici, pencerede nine, okula giden Can.",
 "V10": "İki kare: Elif 21.30'da mesaj yazıyor; Can sabah serviste okuyor.",
 "V11": "Kış akşamı nine örgü örerken Ali'ye anlatıyor.",
 "V12": "Beş duraklı zaman çizelgesi: ev, okul, asker, gemi, meclis.",
 "G01": "Sütun grafik: eylülde ödünç alınan kitaplar: roman 46, biyografi 34, bilim 28, mizah 20, şiir 12.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Metni ve görseli birlikte inceleyiniz.\n\n"
ILKE = "Yüzey anlam metinde açıkça verilen bilgilerdir (kim, ne, nerede, ne zaman, nasıl, neden)."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + metin + "\n\n" + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yüzey anlam", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yüzey anlam", mantik=mantik, **k)
S = []
S.append(q("K", ["kim"], "V01", "Şafak sökerken martı sürüsü iskeledeki balık artıklarının başına toplanmıştı. Yalnızca Gümüş adlı martı sürüden uzaktaydı; çok yükseklerde, denizin üstünde dalış denemeleri yapıyordu.",
  "<b>Metne göre sürüden ayrı davranan kimdir?</b>",
  ["Gümüş adlı martı", "Balıkçı", "Sürünün önderi", "Yavru martılar"], "Metin: \"Yalnızca Gümüş adlı martı sürüden uzaktaydı\".",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K1 kim"))
S.append(q("O", ["sıralama"], "V02", "Gümüş ilk denemesinde dengesini kaybedip suya çarptı. Bütün gece ıslak tüyleriyle suyun üstünde dinlendi. Sabah kanatlarını kısarak yeniden yükseldi ve sonunda bulutların üstünde tek başına süzüldü.",
  "<b>Metne göre Gümüş'ün suyun üstünde dinlenmesi hangi olaydan hemen sonra gerçekleşmiştir?</b>",
  ["Dalışta dengesini kaybedip suya çarpmasından", "Bulutların üstünde süzülmesinden", "Kanatlarını kısarak yükselmesinden", "Sürüye katılmasından"], "Çarpma → gece dinlenme → sabah yükselme → süzülme.",
  {"B": "Sıra hatası: en son olay.", "C": "Sıra hatası: dinlenmeden sonra.", "D": "Metinde yok."}, "K2 olay sırası"))
S.append(q("K", ["nerede"], "V03", "Sabah antrenmanında Defne, okulun atletizm pistinde 400 metre koştu. Beden eğitimi öğretmeni Yavuz Bey kronometreyle süresini tuttu; Ali ise kenarda su şişesiyle onu bekledi.",
  "<b>Metne göre antrenman nerede yapılmıştır?</b>",
  ["Okulun atletizm pistinde", "Spor salonunda", "Sahilde", "Mahalle parkında"], "\"okulun atletizm pistinde\".",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K3 nerede"))
S.append(q("K", ["ne zaman"], "V04", "Can, akşam saat sekizde dedesiyle birlikte eski fotoğraf albümüne baktı. Dedesi her fotoğrafın hikâyesini tek tek anlattı.",
  "<b>Metne göre Can albüme ne zaman ve kiminle bakmıştır?</b>",
  ["Akşam saat sekizde, dedesiyle", "Sabah, annesiyle", "Öğle arasında, arkadaşlarıyla", "Gece yarısı, tek başına"], "\"akşam saat sekizde dedesiyle\".",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K4 ne zaman-kiminle"))
S.append(q("O", ["öncüllü"], "V05", "Okul bahçesindeki gösteride Emre kırmızı model uçağını kumandayla tam dört dakika havada tuttu. Fen öğretmeni Selma Hanım süreyi kronometreyle ölçtü, Elif de sonuçları deftere yazdı.\n\nI. Uçağı Emre uçurmuştur.\nII. Süreyi Elif tutmuştur.\nIII. Uçak dört dakika havada kalmıştır.",
  "<b>Numaralanmış bilgilerden hangileri metinde açıkça yer alır?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "Süreyi Selma Hanım tuttu; Elif yazdı.",
  {"B": "Metin yanlış okunmuş: II yanlış.", "C": "Metin yanlış okunmuş: II yanlış.", "D": "Metin yanlış okunmuş: II yanlış."}, "K5 öncül doğrulama", sabit_sira=True))
S.append(q("K", ["ne"], "V06", "Pazartesi sabahı bayrak töreninde bayrağı göndere çekme görevi bu hafta Ali'ye verildi. Ali, İstiklâl Marşı boyunca ipi yavaş yavaş çekti.",
  "<b>Metne göre Ali'nin törendeki görevi nedir?</b>",
  ["Bayrağı göndere çekmek", "İstiklâl Marşı'nı okumak", "Öğrencileri sıraya dizmek", "Konuşma yapmak"], "\"bayrağı göndere çekme görevi\".",
  {"B": "Metin yanlış okunmuş: marş boyunca ipi çekti.", "C": "Metinde yok.", "D": "Metinde yok."}, "K6 ne"))
S.append(q("O", ["bağlam", "uzun şıklı"], "V07", "Millî Mücadele yıllarında Kastamonu'dan İnebolu yoluna uzanan karlı dağ yollarında kadınlar, kağnılarla cepheye cephane taşıdı. Kağnıların üstündeki sandıklar, kar ıslatmasın diye kendi yorganlarıyla örtülüydü.",
  "<b>Metne göre sandıkların yorganlarla örtülme nedeni hangisidir?</b>",
  ["Sandıklardaki cephanenin karla ıslanmasını önlemek", "Sandıkların düşmanlar tarafından görülmesini engellemek ve yolculuğu gizli tutmak", "Kadınların soğuk gecelerde yorganları yanlarında taşıyarak üşümemelerini sağlamak", "Kağnıların ağırlığını dengeleyerek dağ yollarında devrilmelerini önlemek"], "\"kar ıslatmasın diye\".",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K7 neden"))
S.append(q("O", ["bilgi"], "V08", "Okuldaki Millî Mücadele sergisinde üç çerçeve vardı: kağnı, telgraf makinesi ve eski bir gazete. Rehber öğretmen, ortadaki telgraf makinesinin cepheyle Ankara arasında haber ulaştırmak için kullanıldığını anlattı.",
  "<b>Metne göre telgraf makinesi ne için kullanılmıştır?</b>",
  ["Cephe ile Ankara arasında haber ulaştırmak için", "Cepheye cephane taşımak için", "Gazete basmak için", "Sergi düzenlemek için"], "Metin açıkça söylüyor.",
  {"B": "Karıştırma: kağnının işlevi.", "C": "Karıştırma: gazete.", "D": "Metinde yok."}, "K8 işlev"))
S.append(q("K", ["kim"], "V09", "Sabahın erken saatinde eskici el arabasını iterek \"Eskiler alırıııım!\" diye seslendi. İkinci kattaki pencereden Hatice Nine başını uzattı. Bu sırada Can, okula gitmek için kaldırımdan yürüyordu.",
  "<b>Metne göre eskicinin sesine pencereden kim karşılık vermiştir?</b>",
  ["Hatice Nine", "Can", "Can'ın annesi", "Bakkal"], "\"pencereden Hatice Nine başını uzattı\".",
  {"B": "Metin yanlış okunmuş: Can okula yürüyor.", "C": "Metinde yok.", "D": "Metinde yok."}, "K9 kim-kime"))
S.append(q("O", ["ne zaman"], "V10", "Elif akşam 21.30'da sınıf grubuna, ertesi günkü gezi için \"Yanınıza şapka almayı unutmayın!\" diye yazdı. Can mesajı ertesi sabah okul servisinde okudu.",
  "<b>Metne göre Can mesajı ne zaman ve nerede okumuştur?</b>",
  ["Ertesi sabah, okul servisinde", "Akşam 21.30'da, evinde", "Gezi dönüşünde, otobüste", "Öğle arasında, sınıfta"], "\"ertesi sabah okul servisinde\".",
  {"B": "Karıştırma: Elif'in yazdığı zaman.", "C": "Metinde yok.", "D": "Metinde yok."}, "K10 ne zaman-nerede"))
S.append(q("Z", ["nasıl"], "V11", "Kış akşamı Hatice Nine, elinde örgüsüyle Ali'ye çocukluğunda köyde nasıl ekmek pişirildiğini anlattı: Hamur gece yoğrulur, sabah tandırda pişirilirdi.",
  "<b>Metne göre köyde ekmek nasıl yapılırdı?</b>",
  ["Hamur gece yoğrulur, sabah tandırda pişirilirdi.", "Hamur sabah yoğrulur, akşam fırında pişirilirdi.", "Ekmek köyün fırınından satın alınırdı.", "Hamur örgüyle birlikte sobada pişirilirdi."], "Metin: gece yoğurma, sabah tandır.",
  {"B": "Metin yanlış okunmuş: sıra ters.", "C": "Metinde yok.", "D": "Metinde yok."}, "K11 nasıl"))
S.append(q("Z", ["sıralama"], "V12", "Selanik'te doğan Mustafa Kemal; Manastır Askerî İdadisinde okudu, ardından subay olarak orduya katıldı. 1919'da Bandırma Vapuru ile Samsun'a çıktı, 1920'de Büyük Millet Meclisini açtı.",
  "<b>Zaman çizelgesindeki dördüncü durağa (gemi) metne göre hangi bilgi yazılmalıdır?</b>",
  ["1919, Bandırma Vapuru ile Samsun'a çıkış", "1920, Büyük Millet Meclisinin açılışı", "Selanik'te doğum", "Manastır Askerî İdadisinde öğrenim"], "Gemi simgesi = Bandırma, 1919.",
  {"B": "Sıra hatası: meclis 5. durak.", "C": "Sıra hatası: 1. durak.", "D": "Sıra hatası: 2. durak."}, "K12 çizelge"))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Okul kütüphanesinin eylül raporunda şu cümle yer almaktadır: \"Bu ay en çok roman, en az şiir ödünç alındı.\" Grafikte eylülde ödünç alınan kitaplar türlerine göre verilmiştir: roman 46, biyografi 34, bilim 28, mizah 20, şiir 12.\n\nI. Raporun cümlesi grafikle uyumludur.\nII. Biyografi, bilim kitaplarından fazla ödünç alınmıştır.\nIII. Mizah kitapları şiir kitaplarının iki katından fazladır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", ILKE, "46 en çok, 12 en az; 34>28; 20 < 24.", "Doğru cevap A'dır.",
  {"B": "Grafik yanlış okunmuş: 20 < 24.", "C": "Grafik yanlış okunmuş: III yanlış.", "D": "Grafik yanlış okunmuş: III yanlış."}, beceri="grafik okuma", mantik="K13 grafik", sabit_sira=True, **V("G01")))
S.append(t("K", ["ne"], "Kütüphane haftasında 7/A sınıfı, okul bahçesine bir \"kitap ağacı\" kurdu. Her öğrenci en sevdiği kitabın adını bir kâğıt yaprağa yazıp ağacın dallarına astı.\n\n<b>Metne göre öğrenciler yapraklara ne yazmıştır?</b>",
  ["En sevdikleri kitabın adını", "Kendi adlarını", "Okudukları sayfa sayısını", "Kütüphane kurallarını"], "Metin açıkça söylüyor.",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K14 ne-metin"))
S.append(t("O", ["bağlam"], "Rize'nin yaylalarında mayıs ayında başlayan göç, haziran ortasına kadar sürer. Aileler hayvanlarıyla birlikte yaylaya çıkar ve ekim başına kadar orada kalır.\n\n<b>Metne göre aileler yaylada en geç ne zamana kadar kalır?</b>",
  ["Ekim başına kadar", "Haziran ortasına kadar", "Mayıs sonuna kadar", "Ağustos sonuna kadar"], "\"ekim başına kadar orada kalır\".",
  {"B": "Karıştırma: göçün bitişi.", "C": "Karıştırma: göçün başlangıcı.", "D": "Metinde yok."}, "K15 süre"))
S.append(t("Z", ["öncüllü"], "Ebru, kâğıdın üstüne damlatılan boyalarla yapılan bir sanattır. Boyalar, kitre adı verilen bir bitki özüyle koyulaştırılmış suyun yüzeyine serpilir. Desen, kâğıt bu yüzeye yavaşça yatırılarak alınır.\n\nI. Boyalar suyun dibine çöktürülür.\nII. Suyu koyulaştırmak için kitre kullanılır.\nIII. Desen, kâğıt bu yüzeye yatırılarak alınır.\n\n<b>Numaralanmış bilgilerden hangileri metinde açıkça yer alır?</b>",
  ["II ve III", "Yalnız I", "I ve II", "I, II ve III"], "Boyalar yüzeye serpilir.",
  {"B": "Metin yanlış okunmuş: yüzeye serpilir.", "C": "Metin yanlış okunmuş: I yanlış.", "D": "Metin yanlış okunmuş: I yanlış."}, "K16 süreç öncül", sabit_sira=True))
S.append(t("O", ["uzun şıklı"], "Sınıf başkanlığı seçiminde Defne 14, Emre 11, Zeynep 6 oy aldı. Öğretmenleri, en çok oyu alan öğrencinin başkan, ikinci olanın başkan yardımcısı olacağını açıkladı.\n\n<b>Metne göre seçim sonucu hangisidir?</b>",
  ["Defne başkan, Emre başkan yardımcısı seçilmiştir.", "Emre başkan, Defne başkan yardımcısı seçilmiş; Zeynep ise sınıfın sözcüsü olmuştur.", "Defne başkan, Zeynep başkan yardımcısı seçilmiş; Emre bir sonraki seçimi beklemektedir.", "Üç öğrenci de eşit oy aldığı için seçimin yeniden yapılmasına karar verilmiştir."], "14 > 11 > 6.",
  {"B": "Metin yanlış okunmuş: Emre ikinci.", "C": "Metin yanlış okunmuş: Zeynep üçüncü.", "D": "Metin yanlış okunmuş: oylar farklı."}, "K17 sonuç"))
S.append(t("K", ["neden"], "Ali, karne gününden önce kütüphaneden aldığı üç kitabı geri götürdü; çünkü kitapları yaz tatilinde başka öğrencilerin de okuyabilmesini istiyordu.\n\n<b>Metne göre Ali kitapları neden geri götürmüştür?</b>",
  ["Başka öğrenciler de yazın okuyabilsin diye", "Kitapları beğenmediği için", "Teslim süresi geçtiği için", "Kütüphaneci istediği için"], "\"çünkü ... başka öğrencilerin de okuyabilmesini istiyordu\".",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K18 neden-metin"))
S.append(t("O", ["kim"], "Bilim şenliğinde Zeynep güneş enerjisiyle çalışan bir fırın, Can ise yağmur suyunu biriktiren bir depo tasarladı. Jüri, birinciliği yağmur suyu deposuna verdi.\n\n<b>Metne göre bilim şenliğinde birinci olan kimdir?</b>",
  ["Can", "Zeynep", "Zeynep ve Can birlikte", "Jüri üyelerinden biri"], "Birincilik yağmur suyu deposuna → Can.",
  {"B": "Karıştırma: Zeynep fırını yaptı.", "C": "Metin yanlış okunmuş.", "D": "Metinde yok."}, "K19 eşleştirme"))
S.append(t("Z", ["bağlam"], "Mimar Sinan, Edirne'deki Selimiye Camisi'ni seksen yaşlarındayken tamamladı ve bu eseri için \"ustalık eserim\" dedi. Daha önce yaptığı Şehzade Camisi'ni \"çıraklık\", Süleymaniye Camisi'ni ise \"kalfalık\" eseri olarak anmıştı.\n\n<b>Metne göre Mimar Sinan'ın \"kalfalık eserim\" dediği yapı hangisidir?</b>",
  ["Süleymaniye Camisi", "Selimiye Camisi", "Şehzade Camisi", "Edirne Sarayı"], "Metin açıkça eşleştiriyor.",
  {"B": "Karıştırma: ustalık.", "C": "Karıştırma: çıraklık.", "D": "Metinde yok."}, "K20 eşleştirme-2"))
O = []
O.append(M("K", "resim", R + "Sabah antrenmanında Defne, okulun atletizm pistinde 400 metre koştu. Beden eğitimi öğretmeni Yavuz Bey kronometreyle süresini tuttu; Ali ise kenarda su şişesiyle onu bekledi.",
  [("a", "Metne göre \"kim, nerede, ne zaman\" sorularını yanıtlayınız.", "Defne; okulun atletizm pistinde; sabah antrenmanında", 6),
   ("b", "Yavuz Bey ve Ali'nin ne yaptığını yazınız.", "Yavuz Bey süre tuttu; Ali su şişesiyle bekledi", 6)],
  "a ve b doğru: 12 puan.", "a her öge 2; b her kişi 3.", "Bilgi verilmemiş.", **W("V03")))
O.append(M("O", "resim", R + "Gümüş ilk denemesinde dengesini kaybedip suya çarptı. Bütün gece ıslak tüyleriyle suyun üstünde dinlendi. Sabah kanatlarını kısarak yeniden yükseldi ve sonunda bulutların üstünde tek başına süzüldü.",
  [("a", "Olayları oluş sırasına göre dört madde hâlinde yazınız.", "Suya çarpma → gece dinlenme → sabah yükselme → bulutların üstünde süzülme", 6),
   ("b", "Olayları iki cümleyle özetleyiniz.", "Metne sadık iki cümlelik özet", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sıralama yapılmamış.", **W("V02")))
O.append(M("O", "resim", R + "Selanik'te doğan Mustafa Kemal; Manastır Askerî İdadisinde okudu, ardından subay olarak orduya katıldı. 1919'da Bandırma Vapuru ile Samsun'a çıktı, 1920'de Büyük Millet Meclisini açtı.",
  [("a", "Zaman çizelgesindeki beş durağa metindeki bilgileri yazınız.", "Doğum (Selanik) · Manastır İdadisi · Subay · 1919 Samsun · 1920 Meclis", 6),
   ("b", "Metinde yılı verilen iki olayı yazınız.", "1919 Samsun'a çıkış; 1920 Meclisin açılışı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Çizelge doldurulmamış.", **W("V12")))
O.append(M("Z", "grafik", "Grafikte eylülde ödünç alınan kitaplar türlerine göre verilmiştir: roman 46, biyografi 34, bilim 28, mizah 20, şiir 12.",
  [("a", "Eylülde toplam kaç kitap ödünç alındığını ve en çok ile en az alınan türü yazınız.", "140; roman; şiir", 5),
   ("b", "Grafikteki bilgilerden yola çıkarak kütüphane panosu için bir duyuru cümlesi yazınız.", "Grafikle uyumlu duyuru", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okulunuzda ya da mahallenizde geçen gerçek bir olayı haber metni olarak yazınız. Haberinizde \"kim, ne, nerede, ne zaman, nasıl, neden\" sorularının hepsinin yanıtı açıkça yer alsın. Haberinize uygun bir başlık koyunuz ve haberin sonunda bu altı sorunun yanıtını metninizden alıntılayarak madde madde gösteriniz. Haberiniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Altı sorunun metinde açıkça yanıtlanması (her biri 4) 24; başlık 5; madde madde gösterim 8; tutarlılık 5; en az 8 cümle 3; yazım-noktalama 8.", "Haber yazılmamış.",
  puan=53, beklenen="5N1K sorularının hepsini yanıtlayan, başlıklı, en az 8 cümlelik haber ve madde madde gösterim.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O5", "Yüzey Anlam", S, O, kok)
