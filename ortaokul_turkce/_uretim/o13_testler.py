"""T.O.5.13 · Öyküleyici metinde hikâye unsurlarını belirlemeye yönelik çözümleme · Test 01 (20) + OYSS 01 (5).
a) kişi/varlık kadrosu, mekân, zaman, olay örgüsü b) unsurlar arası ilişki."""
from ortak5 import *
K = "T.O.5.13"; MET = "Öyküleyici metinde hikâye unsurlarını belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · hikâye unsurları"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.13/"
ETIKETLI = {"V09": None, "V11": None, "V12": None}
TARIF = {
 "V01": "Kış gecesi köy yolu: kar yağıyor, gökte dolunay; elinde fener tutan dede ve sırt çantalı Can yürüyor.",
 "V02": "Bakkal dükkânı: meyve-sebze kasaları, raflar; tezgâhın arkasında önlüklü bakkal; anne ve elinde alışveriş sepeti tutan Zeynep.",
 "V03": "Hastane odası: duvar saati 12'yi gösteriyor; doktor, anneyle konuşuyor; boş hasta yatağı.",
 "V04": "Ormanda kamp, akşam: mor gökyüzü, çadır, küçük kamp ateşi; Emre ve Ali ateşin iki yanında.",
 "V05": "Çiftlik sabahı: kırmızı ahır, tavuklar; çiftçi bir şey gösteriyor; Defne ineğin yanında.",
 "V06": "Fırtınalı sahil: yağmur, kara bulutlar, dalgalı deniz ve açıkta bir gemi; baba ile Ali kıyıda denize bakıyor.",
 "V07": "Ay yüzeyi: roket, astronot, dikilmiş bayrak; uzakta Dünya.",
 "V08": "Kervansaray kapısı önünde öküzlerin çektiği kağnı ve eski üniformalı, tüfekli bir asker.",
 "V09": "Üç resim: 1 Defne beslenme çantasını evde masada unutup çıkıyor; 2 okulda sırasında çantasını arıyor, soru işareti; 3 okul önünde annesi beslenme çantasını uzatıyor.",
 "V10": "Kişi şeması: ortada Zeynep; sol üstte anne (aralarında kalp), sağ üstte Elif (aralarında iki halka), altta kedi (aralarında pati).",
 "V11": "İki resim: 1 Ali kütüphanede kitap okuyor; 2 Ali parkta topla arkadaşının yanına geliyor.",
 "V12": "Dört resim, aynı ağaç ve bank: 1 çiçekli (ilkbahar), 2 yeşil ve güneşli (yaz), 3 turuncu yapraklı (sonbahar), 4 karlı (kış).",
 "G01": "Sütun grafik: 5-D öğrencilerinin okudukları öykülerde en çok ilgilerini çeken unsur: kişiler 12, olaylar 9, mekân 6, zaman 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_O13_G01.png", ["Kişiler", "Olaylar", "Mekân", "Zaman"], [12, 9, 6, 3], "Öyküde en çok ilgi çeken unsur", 14, "Öğrenci sayısı")
G1 = "5-D sınıfındaki 30 öğrenciye \"Okuduğunuz öykülerde en çok hangi unsur ilginizi çekiyor?\" diye soruldu. Sonuçlar grafikte verilmiştir."
OK = "Öykü bölümünü okuyunuz ve resmi inceleyiniz.\n\n"
T01 = "\"O kış akşamı köyün yolları bembeyazdı. Dedem elindeki feneri kaldırdı: 'Çabuk ol Can, kar bastırmadan eve varalım.' dedi. Gökteki dolunay, karın üstünde gümüş gibi parlıyordu.\""
T02 = "\"Cumartesi sabahı annemle mahallemizdeki bakkala gittik. Kasalardaki kıpkırmızı domatesleri sepetime doldururken bakkal Hasan Amca gülümsedi: 'Zeynep, bugün çok yardımcısın!'\""
T03 = "\"Gece yarısıydı. Hastane odasında yalnızca saatin tik takları duyuluyordu. Doktor Hanım anneme döndü: 'Merak etmeyin, kardeşiniz yarın sabah taburcu olacak.' Annemin yüzü bir anda aydınlandı.\""
T04 = "\"Güneş ağaçların ardında kaybolmuştu. Emre ile Ali çadırın önünde küçük bir ateş yaktılar. Uzaktan bir baykuş öttü. Ali ürperdi: 'Ya ormanda kaybolursak?' Emre güldü: 'Pusulamız var ya!'\""
T06 = "\"Fırtına başladığında babam ile ben kıyıdaydık. Açıktaki gemi dalgaların arasında bir görünüp bir kayboluyordu. Babam, 'Kaptan Rıza deneyimlidir, limana sağ salim girer.' dedi ama sesi titriyordu.\""
S = []
S.append(Q("K", ["görselli", "metin", "mekân-zaman"], "resim", OK + T01 + "\n\n<b>Bu öykü bölümünde olayın geçtiği yer ve zaman aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
  ["Köy yolu · kış akşamı", "Şehir sokağı · kış sabahı", "Köy yolu · yaz gecesi", "Okul bahçesi · kış akşamı"], "A", "Mekân ve zaman, metindeki ve resimdeki ipuçlarından belirlenir.", "\"Köyün yolları\", \"kış akşamı\", kar ve dolunay ipuçlarıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: mekân köydür, zaman akşamdır.", "C": "Karıştırılan kavram: kar yağmaktadır, mevsim kıştır.", "D": "Doğru ama ilgisiz: okul bahçesi geçmez."}, beceri="mekân-zaman", mantik="K5 çok sütunlu", **V("V01")))
S.append(Q("O", ["görselli", "metin", "kadro"], "resim", OK + T02 + "\n\n<b>Bu bölümün kişi kadrosu aşağıdakilerin hangisinde eksiksiz verilmiştir?</b>",
  ["Zeynep, annesi, bakkal Hasan Amca", "Zeynep, bakkal Hasan Amca", "Zeynep, annesi, babası", "Annesi, bakkal Hasan Amca"], "A", "Kişi kadrosu, olaylarda yer alan bütün kişilerden oluşur.", "Anlatıcı Zeynep, annesiyle bakkala gitmiş; bakkal Hasan Amca konuşmuştur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: anne atlanmıştır.", "C": "Karıştırılan kavram: baba metinde yoktur.", "D": "Eksik adım: anlatıcı Zeynep de kişidir."}, beceri="kişi kadrosu", mantik="K2 belirleme", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", OK + T03 + "\n\nI. Olay gece yarısı geçmektedir.\nII. Mekânın hastane olması, olaya merak ve kaygı havası katmıştır.\nIII. Bölümde olay, annenin rahatlamasıyla sonuçlanmıştır.\n\n<b>Hangileri bu bölüme göre doğrudur?</b>",
  ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "Hikâye unsurları birbiriyle ilişkilidir; mekân ve zaman olayın havasını etkiler.", "\"Gece yarısıydı\" (I); hastane ve sessizlik kaygı havası verir (II); \"annemin yüzü aydınlandı\" (III).", "Üçü de doğrudur.",
  {"A": "Eksik adım: II ve III de doğrudur.", "B": "Eksik adım: III de doğrudur.", "C": "Eksik adım: I de doğrudur."}, beceri="unsurlar arası ilişki", mantik="K1 öncüllü", sabit_sira=True, **V("V03")))
S.append(Q("O", ["görselli", "metin", "ilişki"], "resim", OK + T04 + "\n\n<b>Ali'nin \"Ya ormanda kaybolursak?\" diye endişelenmesinde hangi iki unsurun etkisi vardır?</b>",
  ["Mekânın orman, zamanın akşam olması", "Kişilerin kardeş olması", "Olayın yazın geçmesi", "Mekânın ev olması"], "A", "Kişilerin duyguları çoğu zaman mekân ve zamanla ilişkilidir.", "Güneş batmış, ormanda karanlık başlamış ve baykuş ötmüştür; bunlar Ali'yi ürpertir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: metinde kardeşlik bilgisi yoktur.", "C": "Doğru ama ilgisiz: mevsim bilgisi yoktur.", "D": "Karıştırılan kavram: mekân ormandır."}, beceri="unsurlar arası ilişki", mantik="K4 çıkarım", **V("V04")))
S.append(Q("K", ["görselli", "metin", "varlık"], "resim", "Resmi inceleyiniz.\n\nDefne'nin \"Çiftlikte Bir Sabah\" öyküsünde çiftçi dedesi, Defne'ye ineği nasıl sağacağını öğretiyor.\n\n<b>Resme göre bu öyküdeki varlık kadrosunda aşağıdakilerden hangisi <u>yer almaz</u>?</b>",
  ["Köpek", "İnek", "Tavuk", "Civciv"], "A", "Varlık kadrosu, öyküde yer alan insan dışı varlıklardan oluşur.", "Resimde inek, tavuk ve civcivler vardır; köpek yoktur.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: inek resimdedir.", "C": "Doğru görünen yanlış sanma: tavuk resimdedir.", "D": "Doğru görünen yanlış sanma: civcivler resimdedir."}, beceri="varlık kadrosu", mantik="K3 olumsuz", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", OK + T06 + "\n\nÖğrenciler bu bölümle ilgili şunları söyledi:\nSelin: \"Kaptan Rıza olayda adı geçen ama resimde görünmeyen bir kişidir.\"\nKerem: \"Babanın sesinin titremesi, fırtınanın onu da kaygılandırdığını gösterir.\"\nEce: \"Olay, güneşli ve sakin bir günde geçmektedir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
  ["Selin ve Kerem", "Yalnız Kerem", "Kerem ve Ece", "Selin, Kerem ve Ece"], "A", "Kişi kadrosu ve kişilerin duyguları metindeki ipuçlarından çıkarılır.", "Kaptan Rıza gemidedir, resimde görünmez (Selin). Titreyen ses kaygıyı gösterir (Kerem). Fırtına vardır; Ece yanlıştır.", "Doğru söyleyenler Selin ve Kerem'dir.",
  {"B": "Eksik adım: Selin de doğrudur.", "C": "Ters ilişki: Ece yanlıştır.", "D": "Ters ilişki: Ece yanlıştır."}, beceri="kişi-olay ilişkisi", mantik="K13 görüş", sabit_sira=True, **V("V06")))
S.append(Q("O", ["görselli", "metin", "zaman"], "resim", "Resmi inceleyiniz.\n\nBerk'in okuduğu öyküde bir köylü, kervansaray önünde kağnısıyla cephane taşıyan bir askere yardım ediyor.\n\n<b>Resme göre bu öykünün zamanıyla ilgili hangisi söylenebilir?</b>",
  ["Öykü, kağnıların kullanıldığı eski bir dönemde geçmektedir.", "Öykü, günümüzde bir şehirde geçmektedir.", "Öykü, gelecekte bir uzay üssünde geçmektedir.", "Öykünün zamanı hakkında hiçbir ipucu yoktur."], "A", "Zaman yalnızca saat ya da mevsim değil, olayın geçtiği dönem de olabilir.", "Kağnı, eski üniformalı asker ve kervansaray, öykünün geçmişte geçtiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipuçları geçmişi gösterir.", "C": "Ters ilişki: uzayla ilgili ipucu yoktur.", "D": "Aşırı genelleme: resimde dönem ipuçları vardır."}, beceri="zaman-dönem", mantik="K4 çıkarım", **V("V08")))
S.append(Q("K", ["görselli", "metin", "mekân"], "resim", "Resmi inceleyiniz.\n\nAyşe \"Ay'daki İlk Bayrak\" adlı öyküsünü bu resimden yola çıkarak yazdı.\n\n<b>Ayşe'nin öyküsünün mekânı aşağıdakilerden hangisidir?</b>",
  ["Ay yüzeyi", "Dünya'daki bir uzay merkezi", "Roketin içi", "Bir gözlemevi"], "A", "Mekân, olayların geçtiği yerdir.", "Astronot Ay yüzeyinde bayrak dikmektedir; Dünya uzakta görünmektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: Dünya uzaktadır.", "C": "Doğru ama ilgisiz: astronot roketin dışındadır.", "D": "Doğru ama ilgisiz: resimde gözlemevi yoktur."}, beceri="mekân", mantik="K2 belirleme", **V("V07")))
S.append(Q("O", ["görselli", "metin", "olay örgüsü"], "resim", "Resimleri inceleyiniz.\n\nResimler, \"Unutulan Çanta\" öyküsünün olaylarını göstermektedir.\n\n<b>Öykünün olay örgüsü aşağıdakilerin hangisinde doğru verilmiştir?</b>",
  ["Defne beslenme çantasını evde unutur; okulda çantasını bulamaz; annesi çantayı okula getirir.", "Annesi çantayı okula getirir; Defne çantasını evde unutur; okulda bulamaz.", "Defne okulda çantasını bulamaz; çantayı evde unutur; annesi getirir.", "Defne çantasını okulda unutur; annesi eve getirir; Defne sevinir."], "A", "Olay örgüsü, olayların oluş sırasıdır.", "1. resimde unutma, 2. resimde arama, 3. resimde annenin çantayı getirmesi vardır.", "Doğru sıra A'dadır.",
  {"B": "Eksik adım: sıra bozulmuştur.", "C": "Eksik adım: sıra bozulmuştur.", "D": "Ters ilişki: çanta evde unutulmuştur."}, beceri="olay örgüsü", mantik="K14 sıralama", **V("V09")))
S.append(Q("Z", ["görselli", "metin", "neden-sonuç"], "resim", "Resimleri inceleyiniz.\n\nResimler, \"Unutulan Çanta\" öyküsünün olaylarını göstermektedir.\n\n<b>Öyküde 3. resimdeki olayın gerçekleşmesinin nedeni aşağıdakilerden hangisidir?</b>",
  ["Defne'nin sabah beslenme çantasını evde unutması", "Defne'nin okula geç kalması", "Annesinin Defne'yi okuldan alacak olması", "Defne'nin arkadaşının çantasını alması"], "A", "Olay örgüsünde olaylar neden-sonuç ilişkisiyle bağlanır.", "Annenin çantayı okula getirmesi, Defne'nin çantayı evde unutmasının sonucudur.", "Neden A'dır.",
  {"B": "Doğru ama ilgisiz: resimlerde geç kalma yoktur.", "C": "Karıştırılan kavram: anne çantayı getirmiştir.", "D": "Doğru ama ilgisiz: resimlerde böyle bir olay yoktur."}, beceri="olaylar arası ilişki", mantik="K4b neden-sonuç", **V("V09")))
S.append(Q("K", ["görselli", "metin", "ilişki şeması"], "resim", "Şemayı inceleyiniz.\n\nŞema, \"Zeynep'in Kedisi\" öyküsündeki kişileri ve aralarındaki ilişkileri göstermektedir. Ortada Zeynep, sol üstte annesi, sağ üstte Elif, altta kedisi vardır. Kalp sevgiyi, iki halka arkadaşlığı, pati evcil hayvanı gösterir.\n\n<b>Şemaya göre aşağıdakilerden hangisi söylenebilir?</b>",
  ["Öykünün merkezinde Zeynep vardır; diğer kişiler ve varlık onunla ilişkilidir.", "Elif ile anne arasında arkadaşlık vardır.", "Kedi, Elif'in evcil hayvanıdır.", "Öyküde yalnızca iki kişi vardır."], "A", "Kişi şeması, öykünün ana kişisini ve kişiler arasındaki ilişkileri gösterir.", "Bütün çizgiler ortadaki Zeynep'e bağlanmaktadır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: anne ile Elif arasında çizgi yoktur.", "C": "Grafik okuma hatası: kedi Zeynep'e bağlıdır.", "D": "Grafik okuma hatası: üç kişi ve bir kedi vardır."}, beceri="kişiler arası ilişki", mantik="K12 şema okuma", **V("V10")))
S.append(Q("O", ["görselli", "metin", "mekân değişimi"], "resim", "Resimleri inceleyiniz.\n\nResimler, \"Ali'nin Cumartesisi\" öyküsünün iki bölümünü göstermektedir.\n\n<b>Mekânın değişmesi Ali'nin davranışını nasıl etkilemiştir?</b>",
  ["Kütüphanede sessizce kitap okurken parkta arkadaşıyla oyuna yönelmiştir.", "İki mekânda da sessizce kitap okumuştur.", "Kütüphanede top oynamış, parkta kitap okumuştur.", "Mekân değişse de Ali hep yalnız kalmıştır."], "A", "Mekân, kişilerin davranışlarını etkiler.", "1. resimde Ali kütüphanede okur; 2. resimde parkta topla arkadaşının yanına gelir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: parkta kitap okumaz.", "C": "Ters ilişki: yerler karıştırılmıştır.", "D": "Ters ilişki: parkta arkadaşı vardır."}, beceri="mekân-kişi ilişkisi", mantik="K7 karşılaştırma", **V("V11")))
S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", "Resimleri inceleyiniz.\n\n\"Parktaki Ağaç\" öyküsünden cümleler:\na) \"Dallarındaki pembe çiçekler arıları çağırıyordu.\"\nb) \"Kurumuş yapraklar bankın üstüne bir bir düşüyordu.\"\nc) \"Bank da ağaç da bembeyaz bir örtüye bürünmüştü.\"\n\n<b>Cümleler, anlattıkları zamanı gösteren resimlerle nasıl eşleştirilmelidir?</b>",
  ["a-1, b-3, c-4", "a-2, b-3, c-4", "a-1, b-4, c-3", "a-1, b-2, c-4"], "A", "Zaman, mevsim ipuçlarıyla belirlenebilir.", "Çiçekler ilkbahar (1), dökülen yapraklar sonbahar (3), bembeyaz örtü kış (4).", "Doğru eşleştirme A'dadır.",
  {"B": "Karıştırılan kavram: çiçekler ilkbaharı gösterir.", "C": "Karıştırılan kavram: sonbahar ile kış yer değiştirmiştir.", "D": "Karıştırılan kavram: yaprak dökümü sonbahardır."}, beceri="zaman", mantik="K6 eşleştirme", **V("V12")))
S.append(Q("O", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
  ["Kişileri seçenler, zamanı seçenlerin dört katıdır.", "Olayları seçenler, mekânı seçenlerden azdır.", "Öğrencilerin yarısı mekânı seçmiştir.", "En az seçilen unsur mekândır."], "A", "Grafikteki değerler karşılaştırılır.", "Kişiler 12, zaman 3'tür; 12 = 4 × 3. Olaylar 9 > mekân 6. Yarı 15'tir. En az seçilen zamandır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: olaylar fazladır.", "C": "İşlem hatası: mekânı 6 kişi seçmiştir.", "D": "Grafik okuma hatası: en az zaman seçilmiştir."}, beceri="grafik okuma", mantik="K15 grafik hesap", **V("G01")))
S.append(Q("K", ["grafikli", "metin", "yorum"], "grafik", G1 + "\n\nÖğretmen, öğrencilerin en az dikkat ettiği unsuru fark etmelerini sağlayacak bir etkinlik hazırlayacak.\n\n<b>Öğretmenin hazırlaması gereken etkinlik aşağıdakilerden hangisidir?</b>",
  ["Öyküdeki olayların ne zaman geçtiğini gösteren ipuçlarını bulma", "Öykünün kahramanlarını tanıtma", "Öyküdeki olayları sıralama", "Öykünün geçtiği yeri çizme"], "A", "Grafikteki en düşük değer, desteklenmesi gereken unsuru gösterir.", "En az seçilen unsur zamandır (3).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kişiler en çok seçilendir.", "C": "Doğru ama ilgisiz: olaylar ikinci sıradadır.", "D": "Doğru ama ilgisiz: mekân en az seçilen değildir."}, beceri="grafik yorumu", mantik="K12 grafik yorum", **V("G01")))
S.append(Q("Z", ["metin", "paragraf", "olumsuz"], "metin", "Aşağıdaki öykü bölümünü okuyunuz.\n\n\"Teneffüs zili çaldığında Kaan bahçeye ilk koşan oldu. Elinde, dedesinin ona hediye ettiği eski bir topaç vardı. Arkadaşları hemen çevresinde toplandı. Kaan ipi topaca sardı ve bir hamlede fırlattı. Topaç, taşların üstünde vızır vızır dönmeye başladı.\"\n\n<b>Bu bölümle ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Olay okulun bir sınıfında, ders sırasında geçmektedir.", "Ana kişi Kaan'dır.", "Olay teneffüste geçmektedir.", "Topaç, olay örgüsünde önemli bir varlıktır."], "A", "Hikâye unsurları metindeki ipuçlarıyla belirlenir; ipucuyla çelişen yargı söylenemez.", "Olay teneffüste, okul bahçesinde geçer; sınıfta ve ders sırasında değil.", "Söylenemeyecek olan A'dır.",
  {"B": "Doğru görünen yanlış sanma: Kaan ana kişidir.", "C": "Doğru görünen yanlış sanma: zil teneffüsü bildirir.", "D": "Doğru görünen yanlış sanma: olay topaç etrafında gelişir."}, beceri="unsur belirleme", mantik="K3 olumsuz", baglam=False))
S.append(Q("O", ["metin", "paragraf", "unsur sorusu"], "metin", "\"Yağmur durmuş, gökyüzünde renkli bir yay belirmişti. Elif, köpeği Karabaş'la birlikte bahçeye koştu. Çamurlu su birikintisine basan Karabaş, Elif'in beyaz eteğini lekeledi. Elif önce kızdı, sonra gülmeye başladı.\"\n\n<b>Bu bölümde aşağıdaki sorulardan hangisinin cevabı <u>yoktur</u>?</b>",
  ["Olay hangi şehirde geçmektedir?", "Olaydaki varlık kimdir?", "Olay nerede geçmektedir?", "Elif'in eteği neden lekelenmiştir?"], "A", "Bir öykü bölümü her unsur için ayrıntılı bilgi vermeyebilir.", "Varlık Karabaş'tır, mekân bahçedir, neden çamurdur; şehir belirtilmemiştir.", "Cevabı olmayan A'dır.",
  {"B": "Doğru görünen yanlış sanma: Karabaş vardır.", "C": "Doğru görünen yanlış sanma: bahçe belirtilmiştir.", "D": "Doğru görünen yanlış sanma: çamur birikintisi nedendir."}, beceri="unsur belirleme", mantik="K16 cevabı olmayan soru", baglam=False))
S.append(Q("Z", ["metin", "uzun şıklı", "ilişki"], "metin", "\"Bayram sabahı, dedemin köydeki evine vardığımızda bahçede uzun bir sofra kurulmuştu. Bütün akrabalar oradaydı. Kuzenim Mert, sofranın ucunda tek başına oturuyordu. Şehirden geldiği için kimseyi tanımıyordu. Ben yanına oturup ona köyün oyunlarını anlatınca yüzü güldü.\"\n\n<b>Bu bölümde hikâye unsurları arasındaki ilişkiyi en iyi açıklayan hangisidir?</b>",
  ["Mert'in yalnızlığı, şehirden gelip köydeki akrabaları tanımamasından kaynaklanır; anlatıcının ona yaklaşmasıyla olay mutlu bir yöne döner.", "Mert'in yalnızlığı bayram sabahı olmasından kaynaklanır; çünkü bayramlarda insanlar sofrada genellikle yalnız oturmayı tercih eder.", "Olayın köyde geçmesi Mert'i hiç etkilemez; Mert sofranın ucunda oturduğu için sevinçlidir ve kimseyle konuşmak istemez.", "Olayların akrabalar arasında geçmesi bölümün sonunu belirsiz bırakır; anlatıcı Mert'le konuşmadığı için Mert üzgün kalır."], "A",
  "Kişi, mekân ve olaylar birbirini etkiler.", "Mert şehirden gelmiştir (kişi-mekân), kimseyi tanımaz (olay), anlatıcının yaklaşmasıyla yüzü güler (sonuç).", "En iyi açıklama A'dır.",
  {"B": "Doğru ama ilgisiz: bayram yalnızlığın nedeni değildir.", "C": "Ters ilişki: Mert yalnız ve tanıdıksızdır.", "D": "Ters ilişki: anlatıcı Mert'le konuşmuştur."}, beceri="unsurlar arası ilişki", mantik="Tip3k karar", baglam=False))
S.append(Q("K", ["görselli", "metin", "kişi"], "resim", OK + T01 + "\n\n<b>Bu bölümde Can'a yol gösteren kişi ve bunu gösteren ayrıntı aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
  ["Dede · elindeki feneri kaldırması", "Can · sırt çantası taşıması", "Dede · karın yağması", "Anne · Can'ı çağırması"], "A", "Kişilerin öyküdeki görevi, yaptıklarından anlaşılır.", "Dede feneri kaldırıp Can'ı eve doğru yönlendirmektedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Can yol gösterilen kişidir.", "C": "Doğru ama ilgisiz: kar yağması kişinin davranışı değildir.", "D": "Doğru ama ilgisiz: anne bölümde yoktur."}, beceri="kişi kadrosu", mantik="K5 çok sütunlu", **V("V01")))
S.append(Q("O", ["görselli", "metin", "tamamlama"], "resim", OK + T06 + "\n\n<b>Bu bölümün olay örgüsüne göre bir sonraki bölümde en olası gelişme aşağıdakilerden hangisidir?</b>",
  ["Fırtına diner, gemi limana girer ve baba rahatlar.", "Baba ile Ali kayakla kaymaya gider.", "Ali okulda matematik sınavına girer.", "Kaptan Rıza hiç gemide değildir, köyde çiftçilik yapar."], "A", "Olay örgüsü, kurulan merakın çözülmesiyle ilerler.", "Bölümde merak, geminin limana girip giremeyeceğidir; doğal çözüm geminin limana girmesidir.", "En olası gelişme A'dır.",
  {"B": "Doğru ama ilgisiz: olayla ilgisizdir.", "C": "Doğru ama ilgisiz: olayla ilgisizdir.", "D": "Ters ilişki: metinle çelişir."}, beceri="olay örgüsü", mantik="K17 tahmin", **V("V06")))

O = []
O.append(M("K", "resim", OK + T02,
  [("a", "Bölümdeki kişi kadrosunu, mekânı ve zamanı yazınız.", "Kişiler: Zeynep, annesi, bakkal Hasan Amca · Mekân: mahalledeki bakkal · Zaman: cumartesi sabahı", 9),
   ("b", "Hasan Amca'nın \"Bugün çok yardımcısın!\" demesine neden olan olayı yazınız.", "Zeynep'in domatesleri sepetine doldurarak annesine yardım etmesi", 4)],
  "a ve b doğru: 13 puan.", "a'da her unsur 3; b 4 puan.", "Unsurlar belirlenememiş.", **W("V02")))
O.append(M("O", "resim", OK + T04,
  [("a", "Olayın geçtiği mekânı ve zamanı yazınız; her biri için metinden bir ipucu gösteriniz.", "Mekân: orman, çadırın önü (çadır, ağaçlar, baykuş) · Zaman: akşam (güneşin ağaçların ardında kaybolması)", 8),
   ("b", "Mekân ve zamanın, Ali'nin duygusunu nasıl etkilediğini açıklayınız.", "Karanlık basan ormanda baykuş sesi Ali'yi ürpertmiş, kaybolma korkusuna yol açmıştır.", 5)],
  "a ve b doğru: 13 puan.", "a'da her unsur 2, her ipucu 2; b 5 puan.", "İlişki kurulamamış.", **W("V04")))
O.append(M("O", "resim", "Resimleri inceleyiniz.\n\nResimler, \"Unutulan Çanta\" öyküsünün olaylarını göstermektedir.",
  [("a", "Olay örgüsünü üç cümleyle, oluş sırasına göre yazınız.", "Defne sabah beslenme çantasını evde unuttu. Okulda çantasını aradı ama bulamadı. Annesi çantayı okula getirdi.", 9),
   ("b", "Öyküde Defne'nin duygusunun nasıl değiştiğini yazınız.", "Önce şaşkın ve üzgündür, annesi çantayı getirince sevinir/rahatlar.", 4)],
  "a ve b doğru: 13 puan.", "a'da her cümle 3; b 4 puan.", "Olay örgüsü yazılamamış.", **W("V09")))
O.append(M("Z", "grafik", G1,
  [("a", "En çok ve en az ilgi çeken unsurları sayılarıyla yazınız.", "En çok: kişiler (12) · En az: zaman (3)", 4),
   ("b", "Bir öyküde zaman unsurunun okura neler kazandırdığını bir örnekle açıklayınız.", "Örnek: Olayın gece geçtiğini bilmek, kişinin korkusunu anlamamızı sağlar.", 7)],
  "a ve b doğru: 11 puan.", "a'da her bilgi 2; b'de açıklama 4, örnek 3 puan.", "Grafik yorumlanamamış.", **W("G01")))
O.append(M("Z", "resim", "Resmi inceleyiniz.\n\nResimden yola çıkarak kısa bir öykü yazınız. Öykünüzde kişi kadrosunu (en az iki kişi), mekânı ve zamanı açıkça belirtiniz; olay örgüsü bir sorunla başlasın, gelişsin ve bir çözümle bitsin. Öykünüzün sonunda, mekân ya da zamanın olayları nasıl etkilediğini bir cümleyle açıklayınız. Öykünüz en az 8 cümle olsun ve bir başlığı bulunsun.",
  [], "Ölçütlerin tamamı: 50 puan.", "Başlık 3; kişi kadrosu 7; mekân 6; zaman 6; sorun-gelişme-çözüm içeren olay örgüsü 14; mekân/zaman-olay ilişkisi cümlesi 6; en az 8 cümle 3; yazım-noktalama 5.", "Öykü yazılmamış.",
  puan=50, beklenen="Fırtınalı sahilde geçen; baba, Ali ve gemideki kişileri kadroya alan; zamanı (ör. sonbahar akşamı) belirten; geminin tehlikeye girmesiyle başlayıp limana sağ salim girmesiyle biten; fırtınanın olayı nasıl etkilediğini açıklayan, başlıklı, en az 8 cümlelik öykü.", cevap_mm=130, **W("V06")))

bitir(5, K, MET, H, "T5_O13", "Hikâye Unsurları", S, O, kok)
