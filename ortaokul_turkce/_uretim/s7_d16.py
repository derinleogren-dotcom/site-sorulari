"""7 · T.D.7.16 · Metnin bölümlerini belirleme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.16"; MET = "Metnin bölümlerini belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-2. hafta · metnin bölümleri"
ETIKETLI = {}
TARIF = {
 "V01": "Ses dalgası: giriş, gelişme, sonuç.", "V02": "Kayıp kedi video zaman çizelgesi.", "V03": "Olay örgüsü dağı.",
 "V04": "Sunumun üç slaytı.", "V05": "Ters piramit haber yapısı.", "V06": "Podcastin dört bölümü.",
 "G01": "Sütun grafik: podcast bölümlerinin süresi.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.16/"
bar(GK + "T7_D16_G01.png", ["Selamlama", "Konuk", "Dinleyici soruları", "Veda"], [2, 14, 6, 1], "Podcast bölümlerinin süresi", 16, "Süre (dakika)")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir ses kaydının dalga çizgisi üç renkli bölüme ayrılmıştır: kısa mavi, uzun turuncu, kısa yeşil. Bölümlerin üstünde sırasıyla ampul, dağ zirvesi ve bayraklı tepe simgeleri vardır.",
"V02": "bir videonun zaman çizelgesinde sırayla dört küçük resim vardır: 1. boş kedi sepeti; 2. Zeynep elinde büyüteçle bahçede arıyor; 3. ağacın dalında kedi; 4. Zeynep kediyi kucaklamış, evde.",
"V03": "bir olay örgüsü dağı vardır: sol eteğin dibinde başlangıç simgesi, yükselen yamaçta üç durak, zirvede ünlem simgesi, inen yamaçta iki durak, sağ dipte bitiş bayrağı bulunur.",
"V04": "bir sunumun üç slaytı yan yana verilmiştir: 1. büyük resimli kapak slaytı (kitap ve ampul); 2. dört maddeli ve küçük grafikli içerik slaytı; 3. el sallayan figür ve tik bulunan kapanış slaytı.",
"V05": "baş aşağı duran ve üç kata bölünmüş bir üçgen (ters piramit) vardır: üstteki geniş katta kim, nerede, ne zaman, ne simgeleri; orta katta ayrıntı satırları; alttaki dar katta küçük bir artı simgesi bulunur. Yanda gazete ve televizyon simgesi vardır.",
"V06": "telefondaki podcast oynatıcısının ilerleme çubuğu dört bölüme ayrılmıştır; altında sırasıyla el sallama (selamlama), mikrofonlu konuk bilim insanı, soru işareti (dinleyici soruları) ve çıkış oku (veda) simgeleri vardır.",
}.items()}
ILKE = "Dinlenen/izlenen metinler giriş, gelişme ve sonuç (ya da serim, düğüm, çözüm) bölümlerinden oluşur; her bölümün işlevini belirlemek metnin bütününü anlamayı kolaylaştırır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metnin bölümleri", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metnin bölümleri", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metnin bölümleri", mantik=mantik, **k)
GT = "Grafikte 23 dakikalık bir bilim podcastinin bölümlerinin süreleri verilmiştir.\n\n"
S = []
S.append(q("K", ["bölüm adı"], "V01", "", "<b>Ses kaydındaki turuncu bölüm metnin hangi bölümüdür?</b>",
  ["Gelişme", "Giriş", "Sonuç", "Başlık"], "Ortadaki uzun.", {"B": "Mavi.", "C": "Yeşil.", "D": "Bölüm değil."}, "K1 bölüm adı"))
S.append(q("O", ["uzunluk"], "V01", "", "<b>Turuncu bölümün en uzun olmasının nedeni hangisidir?</b>",
  ["Konunun ayrıntılarının ve örneklerin bu bölümde anlatılması", "Konuşmacının bu bölümde yavaş konuşması", "Metnin bu bölümle başlaması", "Dinleyicilerin bu bölümde soru sorması"], "Gelişme işlevi.",
  {"B": "Dayanaksız.", "C": "Giriş.", "D": "İpucu yok."}, "K2 bölüm uzunluğu"))
S.append(q("K", ["serim"], "V02", "", "<b>1. resim, hikâyenin hangi bölümünü göstermektedir?</b>",
  ["Serim (sorunun ortaya çıkışı: kedinin kaybolması)", "Çözüm", "Düğüm", "Hikâyenin ana fikri"], "Boş sepet.",
  {"B": "Son.", "C": "Arama.", "D": "Bölüm değil."}, "K3 serim"))
S.append(q("O", ["eşleştirme"], "V02", "", "<b>Resimlerin hikâye bölümleriyle eşleştirilmesi hangisinde doğru verilmiştir?</b>",
  ["1 serim – 2 ve 3 düğüm – 4 çözüm", "1 ve 2 serim – 3 çözüm – 4 düğüm", "1 düğüm – 2 serim – 3 ve 4 çözüm", "1 serim – 2 çözüm – 3 ve 4 düğüm"], "Akış.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K4 resim-bölüm eşleme"))
S.append(q("K", ["doruk"], "V03", "", "<b>Dağın zirvesindeki ünlem simgesi hikâyenin hangi anını gösterir?</b>",
  ["Merakın ve gerilimin en yüksek olduğu doruk noktasını", "Hikâyenin başladığı anı", "Kahramanların tanıtıldığı anı", "Hikâyenin sona erdiği anı"], "Zirve.",
  {"B": "Sol etek.", "C": "Serim.", "D": "Bayrak."}, "K5 doruk noktası"))
S.append(q("Z", ["öncüllü"], "V03", "I. Yükselen yamaçtaki duraklar düğüm bölümündeki olaylardır.\nII. İnen yamaçtaki duraklar çözüme giden olaylardır.\nIII. Bitiş bayrağı hikâyenin başlangıcını gösterir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III ters.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K6 öncüllü olay dağı"))
S.append(q("O", ["sunum"], "V04", "", "<b>Slaytların sunumun bölümleriyle eşleştirilmesi hangisidir?</b>",
  ["1 giriş – 2 gelişme – 3 sonuç", "1 gelişme – 2 giriş – 3 sonuç", "1 giriş – 2 sonuç – 3 gelişme", "1 sonuç – 2 gelişme – 3 giriş"], "Sıra.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K7 slayt-bölüm"))
S.append(q("Z", ["işlev"], "V04", "", "<b>1. slayttaki ampul simgesi giriş bölümünün hangi işlevine işaret eder?</b>",
  ["Konuyu tanıtıp dinleyicinin ilgisini uyandırma", "Konuyu ayrıntılarıyla açıklama", "Sunumu özetleyip bitirme", "Dinleyicilere veda etme"], "Giriş işlevi.",
  {"B": "Gelişme.", "C": "Sonuç.", "D": "Sonuç."}, "K8 giriş işlevi"))
S.append(q("K", ["haber"], "V05", "", "<b>Ters piramit yapısına göre bir haberin en başında hangi bilgiler verilir?</b>",
  ["Kim, ne, nerede, ne zaman gibi en önemli temel bilgiler", "Ek ve önemsiz ayrıntılar", "Haberle ilgili yorumlar", "Haberin kaynakçası"], "Üst kat.",
  {"B": "Alt kat.", "C": "Yok.", "D": "Yok."}, "K9 ters piramit üst"))
S.append(q("O", ["çıkarım"], "V05", "", "<b>Haberlerin bu yapıyla hazırlanmasının dinleyiciye en önemli yararı hangisidir?</b>",
  ["Haberin yalnızca başını dinleyen biri bile en önemli bilgiyi öğrenir.", "Haber daha uzun sürer.", "Dinleyici haberin sonunu merak eder.", "Haber bir hikâye gibi anlatılmış olur."], "En önemli başta.",
  {"B": "İlgisiz.", "C": "Ters.", "D": "Ters piramit hikâye değil."}, "K10 ters piramit yararı"))
S.append(q("K", ["podcast"], "V06", "", "<b>Podcastin gelişme bölümü hangi kısımlardan oluşur?</b>",
  ["Konuk konuşması ve dinleyici soruları", "Selamlama ve veda", "Yalnızca selamlama", "Yalnızca veda"], "Orta kısımlar.",
  {"B": "Giriş/sonuç.", "C": "Giriş.", "D": "Sonuç."}, "K11 podcast gelişme"))
S.append(gr("K", ["sütun"], GT, "<b>Grafiğe göre podcastin en uzun bölümü hangisidir?</b>",
  ["Konuk bölümü", "Selamlama", "Dinleyici soruları", "Veda"], "14 dk.", {"B": "2.", "C": "6.", "D": "1."}, "K12 grafik en uzun"))
S.append(gr("O", ["hesaplama"], GT, "<b>Giriş (selamlama) ve sonuç (veda) bölümleri toplam kaç dakika sürmektedir?</b>",
  ["3", "20", "8", "15"], "2+1.", {"B": "Gelişme.", "C": "Yanlış.", "D": "Yanlış."}, "K13 grafik toplam"))
S.append(gr("Z", ["yorum"], GT, "<b>Grafikteki süre dağılımıyla ilgili en doğru yorum hangisidir?</b>",
  ["Podcastin büyük bölümü konunun işlendiği gelişme kısmına ayrılmıştır.", "Giriş bölümü gelişmeden uzundur.", "Bütün bölümler eşit sürededir.", "Veda bölümü podcastin yarısını kaplar."], "20/23.",
  {"B": "Ters.", "C": "Farklı.", "D": "1 dk."}, "K14 grafik yorum"))
S.append(t("K", ["giriş"], "\"Bir konuşma şöyle başlamaktadır: 'Hiç düşündünüz mü, bir arı ömrü boyunca yalnızca bir çay kaşığı bal üretir? Bugün size arıların şaşırtıcı dünyasını anlatacağım.'\"\n\n<b>Bu bölüm konuşmanın hangi bölümüdür ve işlevi nedir?</b>",
  ["Giriş; dinleyicinin ilgisini çekip konuyu tanıtma", "Gelişme; konuyu ayrıntılandırma", "Sonuç; konuyu özetleme", "Gelişme; örnek verme"], "Merak sorusu + konu.",
  {"B": "Ayrıntı yok.", "C": "Başlangıç.", "D": "Giriş."}, "K15 girişi tanıma"))
S.append(t("O", ["sonuç"], "\"Dinlenen bir konuşmadan: 'Gördüğünüz gibi arılar olmadan pek çok bitki yaşayamaz. O hâlde arıları korumak hepimizin görevi. Dinlediğiniz için teşekkür ederim.'\"\n\n<b>Bu bölümde aşağıdakilerden hangisi yapılmamıştır?</b>",
  ["Yeni bir bilgi ve örnek sunulmuştur.", "Konu özetlenmiştir.", "Dinleyiciye bir çağrıda bulunulmuştur.", "Dinleyicilere teşekkür edilmiştir."], "Sonuçta yeni bilgi yok.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K16 sonucun özellikleri"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen hikâye: (I) Ayşe, köyden şehre taşınan bir kızdı. (II) Yeni okulunda kimseyi tanımıyordu ve teneffüslerde yalnız kalıyordu. (III) Bir gün resim yarışmasına katıldı; sınıf arkadaşları onun çizimlerine hayran kaldı. (IV) Artık teneffüslerde etrafı arkadaşlarıyla doluydu.\"\n\n<b>Numaralanmış cümlelerden hangileri hikâyenin düğüm bölümüne aittir?</b>",
  ["II ve III", "Yalnız I", "I ve II", "III ve IV"], "Sorun ve gelişme.",
  {"B": "Serim.", "C": "I serim.", "D": "IV çözüm."}, "K17 öncüllü düğüm"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdakilerden hangisi bir hikâyenin çözüm bölümünden alınmış olabilir?</b>",
  ["\"Sonunda kayıp anahtar, kardeşinin oyuncak kutusundan çıktı; herkes rahat bir nefes aldı ve gülüşmeye başladı.\"", "\"Bir zamanlar küçük bir kasabada, saatçi dükkânı olan yaşlı bir adam yaşardı.\"", "\"Kapıyı açmaya çalıştı ama anahtar yerinde yoktu; evdeki herkes telaşla aramaya koyuldu.\"", "\"Anahtarı aramaya devam ederken dışarıda şimşek çaktı ve elektrikler kesildi.\""], "Sorun çözülmüş.",
  {"B": "Serim.", "C": "Düğüm.", "D": "Düğüm."}, "K18 çözüm bölümü"))
S.append(t("K", ["sıralama"], "I. \"Sonuç olarak düzenli uyku, başarının anahtarıdır.\"\nII. \"Bugün sizlerle uykunun önemini konuşacağız.\"\nIII. \"Araştırmalar, yeterli uyuyan öğrencilerin daha iyi odaklandığını gösteriyor.\"\n\n<b>Bu cümleler bir konuşmanın bölümlerine göre nasıl sıralanmalıdır?</b>",
  ["II – III – I", "I – II – III", "III – II – I", "II – I – III"], "Giriş-gelişme-sonuç.",
  {"B": "Sonuç başta.", "C": "Giriş önce.", "D": "Sonuç ortada."}, "K19 bölüm sıralama"))
S.append(t("Z", ["eksik bölüm"], "\"Bir öğrencinin sunumu: 'Merhaba arkadaşlar, bugün Ankara'nın tarihini anlatacağım. Ankara, Kurtuluş Savaşı'nın yönetildiği şehirdir. 1923'te başkent olmuştur. Bugün nüfusu beş milyonu aşmaktadır.'\"\n\n<b>Bu sunumda eksik olan bölüm hangisidir ve sunum nasıl tamamlanmalıdır?</b>",
  ["Sonuç; anlatılanları özetleyen ve sunumu kapatan bir bölüm eklenmelidir.", "Giriş; konuyu tanıtan bir cümle eklenmelidir.", "Gelişme; Ankara hakkında bilgi verilmelidir.", "Hiçbir bölüm eksik değildir."], "Kapanış yok.",
  {"B": "Var.", "C": "Var.", "D": "Sonuç eksik."}, "K20 eksik bölüm"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Üç renkli bölümün adlarını sırasıyla yazınız.", "Giriş, gelişme, sonuç", 6),
   ("b", "Her bölümün işlevini birer cümleyle yazınız.", "Tanıtma; ayrıntılandırma; toparlama", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Resimleri serim, düğüm, çözüm bölümleriyle eşleştiriniz.", "1 serim; 2-3 düğüm; 4 çözüm", 6),
   ("b", "Hikâyenin düğüm bölümünü iki cümleyle anlatınız.", "Zeynep kedisini her yerde aradı, sonunda ağaçta buldu.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Ters piramidin üç katında hangi bilgilerin yer aldığını yazınız.", "Temel bilgiler; ayrıntılar; ek bilgiler", 6),
   ("b", "Bu yapıyı hikâyenin yapısıyla karşılaştırınız.", "Haberde en önemli bilgi başta; hikâyede doruk ortada/sonda", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: selamlama 2, konuk 14, dinleyici soruları 6, veda 1 dakika.",
  [("a", "Giriş, gelişme ve sonuç bölümlerinin sürelerini yazınız.", "2; 20; 1 dakika", 5),
   ("b", "Gelişme bölümünün en uzun olmasının nedenini açıklayınız.", "Konu ayrıntılarıyla burada işlenir", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Aşağıdaki hikâyenin dinlendiğini düşününüz:\n\"Emre, babasının hediye ettiği bisikletiyle mahallede tur atmayı çok severdi. Bir sabah bisikletinin yerinde olmadığını gördü. Bütün mahalleyi dolaştı, komşulara sordu, hatta kayıp ilanı astı. Akşamüstü yaşlı komşusu Fatma Teyze kapıyı çaldı: Bisiklet, yağmurda ıslanmasın diye onun garajına konmuştu. Emre teşekkür etti; ertesi gün Fatma Teyze'nin bahçesindeki yaprakları birlikte topladılar.\"\nBu hikâyenin bölümlerini çözümleyen bir yazı yazınız. Yazınızda serim, düğüm ve çözüm bölümlerini hikâyeden örneklerle belirleyiniz, doruk noktasını gösteriniz ve her bölümün hikâyedeki işlevini açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Serim (10); düğüm (10); çözüm (10); doruk (8); bölüm işlevleri (10); yazım (5).", "Yazı yok.",
  puan=53, beklenen="Serim (Emre ve bisiklet), düğüm (kaybolma, arama), doruk (kapı çalınması), çözüm (garaj, yardımlaşma) bölümlerini işlevleriyle açıklayan yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D16", "Metnin Bölümleri", S, O, kok)
