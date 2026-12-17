"""7 · T.K.7.15 · Sözlü özetleme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.15"; MET = "Sözlü olarak özetleyebilme"
H = "1. Tema · sözlü özetleme"
ETIKETLI = {}
TARIF = {
 "V01": "Özet hunisi.", "V02": "Filmi arkadaşına özetleme.", "V03": "5N1K kartlarıyla özet.",
 "V04": "Hikâye haritası.", "V05": "Uzun metinden kısa karta.", "V06": "Sesli mesajla özet.",
 "G01": "Sütun grafik: özet süresine göre ana fikri doğru anlayan dinleyiciler.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.K.7.15/"
bar(GK + "T7_K15_G01.png", ["30 saniye", "1 dakika", "3 dakika", "5 dakika"], [8, 14, 9, 4], "Özet süresine göre ana fikri doğru anlayan dinleyici", 16, "Dinleyici sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir huni vardır: huninin geniş ağzında çok sayıda karışık simge (kedi, ağaç, ev, saat, top, bulut, kitap, kalem, güneş vb.) bulunur; dar ucundan yalnızca üç simge (kedi, ağaç, ev) çıkmaktadır.",
"V02": "okul koridorunda Ece, filmi kaçıran Ali'ye filmi anlatmaktadır; Ece'nin konuşma balonunda sırayla üç küçük kare vardır: kediler, kediyi arayan çocuk, kucaklaşma; duvarda filmin afişi asılıdır.",
"V03": "masada altı soru kartı vardır; Can bunlardan dördünü (kim, nerede, ne zaman, ne) kalın çerçeveyle öne çekmiş, ikisini (nasıl, niçin) soluk biçimde geride bırakmıştır.",
"V04": "soldan sağa oklarla bağlı üç kutu vardır: 1. başlangıç kutusunda mutlu bir kedi ve çocuk; 2. sorun kutusunda boş bir sepet ve üzgün bir yüz; 3. çözüm kutusunda ağacın yanında bulunan kedi ve bir kalp bulunur.",
"V05": "solda yere kadar uzanan, satırlarla dolu uzun bir parşömen; ortada sağa doğru daralan bir ok; sağda yalnızca üç maddelik küçük bir kart vardır.",
"V06": "Zeynep, telefonunu ağzına yakın tutarak sesli mesaj kaydetmektedir; kırmızı mikrofon düğmesi basılıdır; ekrandaki 30 saniyelik süre çubuğunun yarısı dolmuştur.",
}.items()}
GT = "Grafikte aynı hikâyenin farklı sürelerdeki dört sözlü özetini dinleyen gruplardan ana fikri doğru anlayan dinleyici sayıları gösterilmiştir; her grupta 16 dinleyici vardır.\n\n"
ILKE = "Sözlü özetleme; dinlenen, okunan ya da izlenen bir metnin ana fikrini ve temel olaylarını gereksiz ayrıntılardan arındırarak, olay sırasını koruyup kendi cümleleriyle kısaca aktarmaktır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sözlü özetleme", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sözlü özetleme", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="sözlü özetleme", mantik=mantik, **k)
S = []
S.append(q("K", ["benzetme"], "V01", "", "<b>Huni görseli sözlü özetlemenin hangi özelliğini anlatmaktadır?</b>",
  ["Çok sayıdaki bilgiden yalnızca temel olanların seçilip aktarılmasını", "Metindeki bütün ayrıntıların eksiksiz aktarılmasını", "Özete metinde olmayan bilgilerin eklenmesini", "Bilgilerin rastgele bir sırayla söylenmesini"], "Seçicilik.",
  {"B": "Ters.", "C": "Ekleme yok.", "D": "Sıra korunur."}, "K1 özet benzetmesi"))
S.append(q("O", ["öncüllü"], "V01", "I. Huniye giren simgelerin çoğu dışarıda kalmıştır.\nII. Huniden çıkan simgeler girenlerden biridir.\nIII. Huniden girenden daha fazla simge çıkmıştır.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "Çok giren, 3 çıkan.", {"B": "II de doğru.", "C": "III yanlış.", "D": "III yanlış."}, "K2 öncüllü huni"))
S.append(q("K", ["film"], "V02", "", "<b>Ece'nin balonundaki üç kare, filmi özetlerken hangi kurala uyduğunu gösterir?</b>",
  ["Olayların başından sonuna doğru sırasını koruduğunu", "Yalnızca filmin sonunu anlattığını", "Afişi betimlediğini", "Filmi sahne sahne ayrıntılı anlattığını"], "Kronoloji.",
  {"B": "Üç kare var.", "C": "İlgisiz.", "D": "Üç kare kısa."}, "K3 olay sırası"))
S.append(q("Z", ["uzun şıklı"], "V02", "", "<b>Ece'nin Ali'ye yapacağı en uygun sözlü özet hangisidir?</b>",
  ["\"Filmde bir çocuğun kedisi kayboluyor; çocuk kediyi her yerde arıyor ve sonunda bulup ona sarılıyor.\"", "\"Film çok güzeldi, kesinlikle izlemelisin, ben çok beğendim, oyuncular da çok iyiydi.\"", "\"Filmin sonunda çocuk ile kedi kucaklaşıyor; zaten afişte de bu sahne var.\"", "\"Filmde önce çocuk kediyi buluyor, sonra kedi kayboluyor, en sonunda çocuk onu arıyor.\""], "Ana olaylar sıralı.",
  {"B": "Yorum.", "C": "Eksik.", "D": "Sıra bozuk."}, "K4 en uygun özet"))
S.append(q("O", ["5N1K"], "V03", "", "<b>Can'ın soru kartlarını kullanma biçimi aşağıdakilerden hangisini gösterir?</b>",
  ["Kısa bir özet için en temel soruların cevaplarını öne aldığını", "Özetinde hiçbir soruya cevap vermeyeceğini", "Bütün kartlara aynı önemi verdiğini", "Yalnızca niçin sorusunu cevaplayacağını"], "Seçim.",
  {"B": "Ters.", "C": "İkisi soluk.", "D": "Niçin geride."}, "K5 5N1K seçimi"))
S.append(q("Z", ["uygulama"], "V03", "Can'ın özetleyeceği haber: \"Pazartesi sabahı okul bahçesinde Ali, kaybolan bir köpek yavrusu buldu ve onu hayvan barınağına teslim etti.\"\n\n", "<b>Can'ın öne çektiği kartlara göre yapacağı özet hangisidir?</b>",
  ["\"Ali, pazartesi sabahı okul bahçesinde kayıp bir köpek yavrusu buldu.\"", "\"Köpek yavrusu çok sevimliydi ve Ali onu çok sevdi.\"", "\"Barınaklar hayvanlar için önemli yerlerdir.\"", "\"Ali yavruyu nasıl ve niçin barınağa götürdüğünü uzun uzun anlattı.\""], "Kim, ne zaman, nerede, ne.",
  {"B": "Yorum.", "C": "Genelleme.", "D": "Soluk kartlar."}, "K6 5N1K uygulama"))
S.append(q("O", ["hikâye haritası"], "V04", "", "<b>Hikâye haritasına göre yapılacak sözlü özette \"sorun\" bölümünde hangisi anlatılmalıdır?</b>",
  ["Kedinin kaybolması ve çocuğun üzülmesi", "Kedinin bulunması", "Çocuğun evde kediyle mutlu olması", "Kedinin ve çocuğun sevinmesi"], "2. kutu.",
  {"B": "Çözüm.", "C": "Başlangıç.", "D": "Çözüm."}, "K7 sorun bölümü"))
S.append(q("K", ["yapı"], "V04", "", "<b>Kutuların arasındaki okların özetleme açısından anlamı hangisidir?</b>",
  ["Özette olayların neden-sonuç ve zaman sırasıyla bağlanması gerektiği", "Her kutunun ayrı bir hikâye olduğu", "Kutuların istenen sırayla anlatılabileceği", "Özetin yalnızca ilk kutuyla bitirilebileceği"], "Bağlantı.",
  {"B": "Ters.", "C": "Sıra var.", "D": "Eksik."}, "K8 oklar ve bağlantı"))
S.append(q("O", ["kısaltma"], "V05", "", "<b>Görselde uzun parşömenden küçük karta geçiş neyi anlatmaktadır?</b>",
  ["Uzun bir metnin temel noktalarıyla birkaç maddeye indirilmesini", "Kısa bir metnin uzatılmasını", "Metnin başka bir dile çevrilmesini", "Metnin ezberlenmesini"], "Özet.",
  {"B": "Ters.", "C": "İlgisiz.", "D": "İlgisiz."}, "K9 uzun-kısa dönüşüm"))
S.append(q("Z", ["sesli mesaj"], "V06", "", "<b>Zeynep'in kayıt süresine bakıldığında özetini hazırlarken öncelikle dikkat etmesi gereken nokta hangisidir?</b>",
  ["Sınırlı sürede ana fikri ve temel olayları aktarması", "Kalan sürede metni kelimesi kelimesine okuması", "Süre bitene kadar aynı cümleyi tekrarlaması", "Özete kendi düşüncelerini eklemesi"], "Süre sınırlı.",
  {"B": "Özet değil.", "C": "Gereksiz.", "D": "Ekleme yok."}, "K10 süre sınırı"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre ana fikrin en iyi anlaşıldığı özet süresi hangisidir?</b>",
  ["1 dakika", "30 saniye", "3 dakika", "5 dakika"], "14.", {"B": "8.", "C": "9.", "D": "4."}, "K11 grafik en çok"))
S.append(gr("O", ["hesap"], "<b>5 dakikalık özeti dinleyenlerden kaç kişi ana fikri doğru anlayamamıştır?</b>",
  ["12", "4", "11", "7"], "16-4.", {"B": "Anlayan.", "C": "Yanlış.", "D": "Yanlış."}, "K12 grafik hesap"))
S.append(gr("Z", ["yorum"], "<b>Grafikteki verilerden çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Özet ne çok kısa ne çok uzun olduğunda ana fikir daha iyi anlaşılır.", "Özet uzadıkça ana fikir her zaman daha iyi anlaşılır.", "Özetin süresi anlamayı hiç etkilemez.", "En kısa özet en iyi anlaşılan özettir."], "1 dk zirve.",
  {"B": "5 dk düşük.", "C": "Değişiyor.", "D": "30 sn < 1 dk."}, "K13 grafik yorumu"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi iyi bir sözlü özetin özelliklerinden biri değildir?</b>",
  ["Metindeki bütün örnek ve ayrıntılara yer vermesi", "Ana fikri içermesi", "Olay sırasını koruması", "Konuşmacının kendi cümleleriyle yapılması"], "Ayrıntı ayıklanır.",
  {"B": "Özellik.", "C": "Özellik.", "D": "Özellik."}, "K14 özet özellikleri"))
S.append(t("O", ["hatalı"], "\"Derya, okuduğu masalı sınıfa özetlerken şöyle dedi: 'Bence masaldaki kurt aslında iyi biriydi; ben olsam onu affederdim. Masalda bir kız büyükannesine gidiyordu.'\"\n\n<b>Derya'nın özetindeki temel yanlış hangisidir?</b>",
  ["Özete kişisel yorumunu katıp olayları eksik aktarması", "Masalın kahramanını adıyla anmaması", "Masalı çok kısa anlatması", "Masalı kendi cümleleriyle anlatması"], "Yorum + eksik.",
  {"B": "Değil.", "C": "Değil.", "D": "Doğru davranış."}, "K15 hatalı özet"))
S.append(t("Z", ["öncüllü"], "\"Mustafa bir belgeseli özetlerken: (I) Belgeselin ana konusunu ilk cümlede söyledi. (II) Belgeseldeki bütün sayıları tek tek okudu. (III) Konuyu kendi cümleleriyle, sırasını bozmadan anlattı.\"\n\n<b>Numaralanmış davranışlardan hangileri sözlü özetlemeye uygundur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II ayrıntı.", {"B": "III de.", "C": "II hatalı.", "D": "II hatalı."}, "K16 öncüllü davranış"))
S.append(t("O", ["ana fikir"], "\"Ormanda yaşayan küçük bir karınca, kış gelmeden yiyecek toplamak için her gün çalıştı. Ağustosböceği ise yaz boyunca şarkı söyleyip eğlendi. Kış gelince ağustosböceği aç kaldı, karınca ise yuvasında rahat etti.\"\n\n<b>Bu metnin en uygun bir cümlelik sözlü özeti hangisidir?</b>",
  ["Geleceği düşünüp çalışan karınca kışı rahat geçirdi, yazı eğlenerek geçiren ağustosböceği ise aç kaldı.", "Ağustosböceği yaz boyunca güzel şarkılar söyledi.", "Ormanda birçok hayvan yaşar.", "Karınca her gün çok çalıştığı için yoruldu."], "Bütün.",
  {"B": "Eksik.", "C": "İlgisiz.", "D": "Dayanaksız."}, "K17 tek cümlelik özet"))
S.append(t("K", ["amaç"], "<b>Bir arkadaşının kaçırdığı dersi ona sözlü olarak özetleyen öğrencinin amacı hangisidir?</b>",
  ["Dersin temel bilgilerini kısa sürede anlaşılır biçimde aktarmak", "Dersi öğretmenden daha uzun anlatmak", "Arkadaşının derse ilgisini azaltmak", "Ders hakkında yalnızca kendi görüşünü söylemek"], "Amaç.",
  {"B": "Ters.", "C": "Ters.", "D": "Yorum."}, "K18 özetleme amacı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi sözlü özetleme yaparken doğru bir yol izlemiştir?</b>",
  ["Elif, okuduğu romanı anlatmadan önce önemli olayları not aldı; ardından ana karakteri, temel sorunu ve çözümü sırasıyla kendi cümleleriyle anlattı.", "Kaan, okuduğu romanın ilk sayfasını sınıfa yüksek sesle okuyarak özetini yaptığını söyledi.", "Nehir, romandaki olayları hatırladığı sırayla karışık biçimde anlattı.", "Umut, romanı anlatırken her yan karakterin giysisini ayrıntılı biçimde betimledi."], "Doğru yol.",
  {"B": "Okuma.", "C": "Sıra bozuk.", "D": "Gereksiz ayrıntı."}, "K19 doğru yol"))
S.append(t("O", ["dönüşüm"], "\"Öğretmen, 'Su döngüsünde güneşin ısıttığı su buharlaşır, buhar yükselip soğuyunca bulutlar oluşur, bulutlardaki su damlaları yağmur ya da kar olarak yeryüzüne düşer ve döngü yeniden başlar.' dedi.\"\n\n<b>Bu açıklamanın en doğru sözlü özeti hangisidir?</b>",
  ["Su buharlaşır, bulut olur, yağış olarak yeryüzüne döner ve döngü sürer.", "Güneş suyu ısıtır.", "Bulutlar yağmur ve kar getirir; kar beyazdır.", "Yağış olur, sonra su buharlaşır, en son güneş ısıtır."], "Sıralı ve tam.",
  {"B": "Eksik.", "C": "Ekleme.", "D": "Ters sıra."}, "K20 bilgi metni özeti"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Huniden yalnızca üç simgenin çıkmasını özetleme açısından açıklayınız.", "Temel bilgiler seçilir, ayrıntı elenir", 6),
   ("b", "Özette ayıklanması gereken iki bilgi türü yazınız.", "Ayrıntı, tekrar, örnek, kişisel yorum", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Hikâye haritasına göre hikâyeyi üç cümleyle sözlü olarak özetleyiniz.", "Başlangıç, sorun, çözüm sırasıyla", 8),
   ("b", "Özetinizde olay sırasını nasıl koruduğunuzu belirtiniz.", "Başlangıç-sorun-çözüm", 4)],
  "a ve b doğru: 12 puan.", "a 8; b 4.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Zeynep'in 30 saniyelik mesajında bir okul gezisini özetlemesi için iki öneri yazınız.", "Ana olayları seç, sırayla ve kısa söyle", 6),
   ("b", "Kalan sürede eklememesi gereken bir şeyi gerekçesiyle yazınız.", "Gereksiz ayrıntı / yorum", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "grafik", GT.strip(),
  [("a", "Grafiğe göre en etkili özet süresini ve ana fikri doğru anlayan dinleyici sayısını yazınız.", "1 dakika; 14", 5),
   ("b", "5 dakikalık özetin daha az anlaşılmasının olası nedenini açıklayınız.", "Gereksiz ayrıntı ana fikri gölgeler", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Son okuduğunuz kitabı ya da izlediğiniz bir filmi, onu bilmeyen bir arkadaşınıza sözlü olarak özetleyeceksiniz. Yapacağınız özetin metnini yazınız. Metninizde ana fikri belirtiniz, temel olayları başlangıç-sorun-çözüm sırasıyla aktarınız, gereksiz ayrıntı ve kişisel yorum eklemeyiniz, özeti kendi cümlelerinizle ve bir dakikada söylenebilecek uzunlukta yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ana fikir (12); olay sırası (14); ayrıntı ayıklama (10); kendi cümleleri ve uygun uzunluk (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Ana fikri ve temel olayları sırayla, kısa ve kendi cümleleriyle aktaran özet metni.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K15", "Sözlü özetleme", S, O, kok)
