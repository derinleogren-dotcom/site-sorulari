"""8 · T.8.3.1 · Noktalamaya dikkat ederek sesli/sessiz okuma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.1"; MET = "Noktalama işaretlerine dikkat ederek sesli ve sessiz okur."; H = "1. Tema · noktalamaya dikkat ederek okuma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K, {"V06": "sahnede ellerinde metin olan Defne ve Can rol okuması yapmaktadır; Defne'nin yanındaki balonda ünlem, Can'ın yanındaki balonda soru işareti vardır.", "V07": "sahnede kitap okuyan Zeynep ve önde jüri masasında puan kartlarıyla üç jüri üyesi vardır."})
ILKE = "Sesli okumada noktalama işaretleri duraklama ve tonlamayı belirler: virgülde kısa, noktada uzun durulur; soru işaretinde ses yükselir, ünlemde duygu vurgulanır. Sessiz okuma daha hızlıdır ve anlamaya odaklanır."
q, t = yapici(K, ILKE, "okuma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["sesli-sessiz"], "V01", "", "<b>Ali ve Elif'in okuma biçimleri sırasıyla hangisidir?</b>",
  ["Sesli okuma – sessiz okuma", "Sessiz okuma – sesli okuma", "Sesli okuma – sesli okuma", "Sessiz okuma – sessiz okuma"], "Ses dalgası/kapalı dudak.",
  {"B": "Ters.", "C": "Elif sessiz.", "D": "Ali sesli."}, "K1 okuma türü"))
S.append(q("O", ["tonlama"], "V03", "", "<b>Üst çizginin sonunda sesin yükselmesi hangi noktalama işaretiyle biten cümleyi okurken gerçekleşir?</b>",
  ["Soru işareti", "Nokta", "Virgül", "İki nokta"], "Soru tonu.",
  {"B": "Alçalır.", "C": "Kısa durak.", "D": "Açıklama."}, "K2 soru tonu"))
S.append(q("Z", ["sütun"], "V04", "", "<b>Grafiğe göre sesli okumada en uzun ve en kısa duraklama sırasıyla hangi durumlarda yapılır?</b>",
  ["Paragraf sonu – virgül", "Nokta – virgül", "Paragraf sonu – noktalı virgül", "Virgül – paragraf sonu"], "2,5 / 0,5.",
  {"B": "Nokta 1,5.", "C": "Noktalı virgül 1.", "D": "Ters."}, "K3 duraklama süreleri", tur="grafikli"))
S.append(q("K", ["trafik ışığı"], "V05", "", "<b>Görseldeki benzetmeye göre virgül ve nokta okumada sırasıyla neyi ifade eder?</b>",
  ["Kısa duraklama – tam duruş", "Tam duruş – kısa duraklama", "Hızlanma – yavaşlama", "Ses yükseltme – ses alçaltma"], "Sarı/kırmızı.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K4 trafik benzetmesi"))
S.append(q("O", ["rol okuma"], "V06", "", "<b>Defne ve Can'ın okudukları cümleler sırasıyla hangi noktalama işaretleriyle bitiyor olabilir?</b>",
  ["Ünlem – soru işareti", "Soru işareti – ünlem", "Nokta – virgül", "Üç nokta – nokta"], "Heyecan/soru.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K5 rol okumada işaret"))
S.append(q("Z", ["kayıt"], "V08", "", "<b>İki kayıttan hangisi noktalamaya uygun okunmuştur ve neden?</b>",
  ["B; noktalama yerlerinde kısa sessiz boşluklar bırakıldığı için", "A; hiç durmadan hızlı okunduğu için", "A; dalga formu daha uzun olduğu için", "İkisi de; aynı metin okunduğu için"], "Duraklama.",
  {"B": "Ters.", "C": "Değil.", "D": "A durmuyor."}, "K6 kayıt karşılaştırma"))
S.append(q("O", ["masal"], "V09", "", "<b>Ninenin balonundaki işaretler okuma biçimiyle ilgili neyi gösterir?</b>",
  ["Masalı ünlem ve soru cümlelerinin duygusuna uygun tonlamayla okuduğunu", "Masalı tek düze bir sesle okuduğunu", "Masalı sessiz okuduğunu", "Masalı okumayı bıraktığını"], "Duygulu.",
  {"B": "Ters.", "C": "Sesli.", "D": "Değil."}, "K7 duygulu okuma"))
S.append(q("K", ["gruplu sütun"], "V10", "", "<b>Grafiğe göre bütün öğrenciler için hangi yargı doğrudur?</b>",
  ["Sessiz okuma hızları sesli okuma hızlarından fazladır.", "Sesli okuma hızları sessiz okumadan fazladır.", "İki okuma hızı eşittir.", "En hızlı sessiz okuyan Defne'dir."], "Hepsinde sessiz>sesli.",
  {"B": "Ters.", "C": "Değil.", "D": "Zeynep 200."}, "K8 gruplu hız", tur="grafikli"))
S.append(q("Z", ["haber"], "V11", "Haber metni: \"Yarın, şehrimizde kar yağışı bekleniyor; okullar tatil edildi.\"\n\n", "<b>Spikerin bu cümleyi okurken noktalı virgülde yapması gereken davranış hangisidir?</b>",
  ["Virgülden biraz uzun, noktadan kısa duraklamak", "Hiç durmadan devam etmek", "Sesini yükseltip soru sorar gibi okumak", "Okumayı bitirmek"], "Noktalı virgül.",
  {"B": "Yanlış.", "C": "Soru değil.", "D": "Cümle sürüyor."}, "K9 noktalı virgül"))
S.append(q("O", ["pasta"], "V13", "", "<b>Grafiğe göre sınıfın sesli okuma hatalarının en büyük bölümü hangisidir?</b>",
  ["Noktalamaya uymama – %40", "Yanlış vurgu – %25", "Satır atlama – %20", "Sözcük değiştirme – %15"], "En büyük.",
  {"B": "İkinci.", "C": "Üçüncü.", "D": "En az."}, "K10 pasta en büyük", tur="grafikli"))
S.append(q("K", ["öz değerlendirme"], "V14", "", "<b>Emre'nin kendi okumasını kaydetmesinin en önemli yararı hangisidir?</b>",
  ["Kaydı dinleyerek duraklama ve tonlama hatalarını fark etmesi", "Telefonun belleğini doldurması", "Kitabı daha hızlı bitirmesi", "Okumayı gereksiz kılması"], "Öz değerlendirme.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K11 kayıtla öz değerlendirme"))
S.append(q("Z", ["şiir"], "V12", "Dize: \"Ey mavi deniz, ne çok sırrın var...\"\n\n", "<b>Elif'in bu dizeyi okurken üç noktada yapması gereken davranış hangisidir?</b>",
  ["Sesini yavaşça alçaltıp düşündürücü bir duraklama yapmak", "Sesini birden yükseltmek", "Hiç durmadan sonraki dizeye geçmek", "Soru sorar gibi sesi yükseltmek"], "Üç nokta.",
  {"B": "Ünlem değil.", "C": "Yanlış.", "D": "Soru değil."}, "K12 üç nokta okuması"))
S.append(q("O", ["yarışma"], "V07", "", "<b>Jürinin Zeynep'in okumasını değerlendirirken kullanacağı en uygun ölçüt hangisidir?</b>",
  ["Noktalama işaretlerine uygun duraklama ve tonlama", "Kitabın kapak rengi", "Zeynep'in kıyafeti", "Kitabın sayfa sayısı"], "Okuma ölçütü.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K13 jüri ölçütü"))
S.append(t("K", ["virgül"], "\"Pazardan elma, armut, portakal ve muz aldık.\"\n\n<b>Bu cümle sesli okunurken virgüllerde nasıl davranılmalıdır?</b>",
  ["Kısa duraklamalar yapılmalıdır.", "Uzun süre durulmalıdır.", "Ses yükseltilmelidir.", "Hiç durulmamalıdır."], "Virgül.",
  {"B": "Nokta.", "C": "Soru.", "D": "Yanlış."}, "K14 virgülde durak"))
S.append(t("O", ["anlam"], "\"Ali, Can'ı çağır.\" ve \"Ali Can'ı çağır.\"\n\n<b>Bu iki cümle arasındaki anlam farkını oluşturan öge hangisidir?</b>",
  ["Virgülün varlığı ve buna bağlı duraklama", "Cümlelerin uzunluğu", "Yüklemin farklı olması", "Özne sayısı"], "Hitap.",
  {"B": "Aynı.", "C": "Aynı.", "D": "Değil."}, "K15 virgül ve anlam"))
S.append(t("Z", ["öncüllü"], "\"Sesli okuma yapan Selin: (I) Soru cümlelerinin sonunda sesini yükseltti. (II) Noktalarda hiç durmadan okudu. (III) Ünlem cümlelerini duygusuna uygun vurguyla okudu.\"\n\n<b>Selin'in hangi davranışları noktalamaya uygun okumadır?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II yanlış.",
  {"B": "Yanlış.", "C": "II.", "D": "II."}, "K16 öncüllü okuma"))
S.append(t("O", ["sessiz"], "<b>Sessiz okumanın sesli okumaya göre en belirgin üstünlüğü hangisidir?</b>",
  ["Daha hızlı okunması ve anlamaya odaklanılabilmesi", "Tonlamanın daha iyi yapılması", "Dinleyicilere seslenilmesi", "Noktalamanın gereksiz olması"], "Hız.",
  {"B": "Sesli.", "C": "Sesli.", "D": "Yanlış."}, "K17 sessiz okuma üstünlüğü"))
S.append(t("K", ["iki nokta"], "\"Çantama şunları koydum: kalem, defter, silgi.\"\n\n<b>Bu cümle sesli okunurken iki noktadan sonra nasıl bir okuma yapılmalıdır?</b>",
  ["Kısa bir duraklamadan sonra sıralanan ögeler açıklayıcı bir tonla okunmalıdır.", "Cümle bitmiş gibi ses alçaltılmalıdır.", "Soru tonu kullanılmalıdır.", "Ögeler hiç durmadan okunmalıdır."], "İki nokta.",
  {"B": "Nokta.", "C": "Soru.", "D": "Virgül var."}, "K18 iki nokta okuması"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi sesli okumayı noktalama işaretlerine en uygun biçimde yapmıştır?</b>",
  ["Nehir, virgüllerde kısa, noktalarda daha uzun durdu; soru cümlelerinde sesini yükseltti, ünlem cümlelerini coşkuyla okudu ve paragraf geçişlerinde biraz daha uzun bekledi.", "Kaan, metni hiç durmadan tek solukta okudu.", "Ece, bütün cümleleri aynı tonla okudu.", "Umut, noktalarda sesini yükseltip soru sorar gibi okudu."], "Tam uyum.",
  {"B": "Durak yok.", "C": "Tekdüze.", "D": "Yanlış ton."}, "K19 noktalamaya uygun okuma"))
S.append(t("O", ["tırnak"], "\"Öğretmen, 'Yarın sınav var.' dedi.\"\n\n<b>Bu cümle sesli okunurken tırnak içindeki bölüm nasıl okunmalıdır?</b>",
  ["Aktarılan söz olduğu belli olacak biçimde, kısa bir duraklamayla ve konuşma tonuyla", "Hiç fark gözetmeden", "Fısıldayarak", "Soru sorar gibi"], "Aktarma.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "Bildirme."}, "K20 tırnak okuması"))
O = []
O.append(om("K", "V02", [("a", "Altı noktalama kartının altındaki kutulara işaretlerin adlarını yazınız.", "Nokta, virgül, soru, ünlem, iki nokta, üç nokta", 6), ("b", "Her işaretin sesli okumada nasıl okunacağını birer ifadeyle yazınız.", "Uygun açıklamalar", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Panodaki dört adımı doğru sıraya koyunuz.", "Göz gezdir, nefes al, dinleyiciye uygun oku, süreyi denetle", 6), ("b", "Her adımın sesli okumaya katkısını yazınız.", "Uygun açıklamalar", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V01", [("a", "Ali ve Elif'in okuma türlerini ve kullanıldıkları ortamları yazınız.", "Sesli/sınıf; sessiz/kütüphane", 6), ("b", "Sesli okumada noktalamanın önemini açıklayınız.", "Anlam, duraklama, tonlama", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V10", [("a", "Her öğrencinin sessiz ve sesli okuma hızı arasındaki farkı yazınız.", "70, 80, 55, 40", 5), ("b", "Sessiz okumanın neden daha hızlı olduğunu açıklayınız.", "Seslendirme yok", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Sınıfınızda sesli okunacak kısa bir öykü paragrafı yazınız. Paragrafınızda en az bir virgül, nokta, soru işareti, ünlem, iki nokta ve tırnak işareti kullanınız. Ardından paragrafı sesli okuyacak bir arkadaşınız için her noktalama işaretinde nasıl duraklayıp tonlama yapması gerektiğini açıklayan bir okuma rehberi yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Altı işaretin doğru kullanımı (24); okuma rehberi (20); yazım (9).", "Metin yok.",
  puan=53, beklenen="Noktalama işaretlerini doğru kullanan paragraf ve sesli okuma rehberi.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_1", "Noktalamaya dikkat ederek okuma", S, O, kok)
