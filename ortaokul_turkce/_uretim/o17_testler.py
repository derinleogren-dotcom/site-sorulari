"""T.O.5.17 · Şiirin biçim özelliklerini belirlemeye yönelik çözümleme · Test 01 (20) + OYSS 01 (5).
a) biçim özellikleri (dize, kıta, uyak, redif, hece sayısı, şekil) b) biçim özelliklerinin birbiriyle ve şiirsel söyleyişle ilişkisi."""
from ortak5 import *
K = "T.O.5.17"; MET = "Şiirin biçim özelliklerini belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · şiirin biçim özellikleri"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.17/"
ETIKETLI = {"V06": None}
TARIF = {
 "V01": "Şiir şeması: üç kıta, her kıta dört dize; dize sonu noktaları 1. kıtada kırmızı-mavi-kırmızı-mavi, 2. kıtada yeşil-turuncu-yeşil-turuncu, 3. kıtada kırmızı-mavi-kırmızı-mavi.",
 "V02": "Şiir şeması: iki kıta, dörder dize; noktalar 1. kıtada kırmızı-kırmızı-mavi-mavi, 2. kıtada yeşil-yeşil-turuncu-turuncu.",
 "V03": "Şiir şeması: tek kıta, dört dize; noktalar kırmızı-kırmızı-gri-kırmızı.",
 "V04": "Şiir şeması: üç kıta; 3, 5 ve 2 dize; dizeler farklı uzunlukta; bütün noktalar gri.",
 "V05": "Şiir şeması: dört dize; her dizenin üstünde yedi küçük hece dairesi; dize sonu noktaları kırmızı-mavi-kırmızı-mavi.",
 "V06": "İki şiir şeması: 1 dört dize, her biri sekiz hece dairesi, noktalar kırmızı-kırmızı-mavi-kırmızı; 2 dört dize, 6, 9, 4, 7 hece dairesi, noktalar gri.",
 "V07": "Şekil şiiri şeması: yeşil dizeler yukarıdan aşağı uzayarak üçgen oluşturur, altında üç kısa kahverengi dize gövde gibi; ağaç biçimi.",
 "V08": "Şiir şeması: dört kıta, sol kenarda renkli ayraçlar; kıtalar 4, 4, 4 ve 2 dizeli.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
AC = "Şemada her çizgi bir dizeyi, dize sonundaki aynı renkli noktalar birbiriyle uyaklı dizeleri, gri noktalar uyaksız dizeleri, küçük daireler heceleri gösterir."
SC = "Şemayı inceleyiniz.\n\n" + AC + "\n\n"
P1 = "Bahçede bir oyun kurduk,\nTop koşturup güldük durduk.\nAkşam olup gün batınca\nYorgun argın uyuduk."
P2 = "Uçurtmam gökte süzülür,\nRüzgâr eser, ip gerilir.\nBulutlara selam verir,\nSonra yavaşça iner, gelir."
S = []
S.append(Q("K", ["görselli", "metin", "kıta-dize"], "resim", SC + "<b>Şemadaki şiirin kıta ve dize sayısı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
  ["3 kıta · 12 dize", "3 kıta · 4 dize", "4 kıta · 12 dize", "12 kıta · 3 dize"], "A", "Kıta, boşlukla ayrılan dize gruplarıdır; dize şiirin her bir satırıdır.", "Üç dize grubu vardır, her birinde dört dize: 3 × 4 = 12.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: bir kıtanın dize sayısı verilmiştir.", "C": "Karıştırılan kavram: kıta sayısı üçtür.", "D": "Karıştırılan kavram: kıta ile dize karıştırılmıştır."}, beceri="kıta-dize", mantik="K5 çok sütunlu", **V("V01")))
S.append(Q("O", ["görselli", "metin", "uyak düzeni"], "resim", SC + "<b>Şemadaki şiirin uyak düzeni aşağıdakilerden hangisidir?</b>",
  ["abab / cdcd / abab", "aabb / ccdd / aabb", "aaaa / bbbb / aaaa", "abab / cdcd / efef"], "A", "Uyak düzeni, uyaklı dizelere aynı harf verilerek gösterilir.", "1. ve 3. kıtada kırmızı-mavi sırası (abab), 2. kıtada farklı renklerle yeşil-turuncu sırası (cdcd) vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: renkler art arda değil, almaşık gelir.", "C": "Karıştırılan kavram: her kıtada iki farklı uyak vardır.", "D": "Grafik okuma hatası: 3. kıtanın renkleri 1. kıtayla aynıdır."}, beceri="uyak düzeni", mantik="K2 belirleme", **V("V01")))
S.append(Q("K", ["görselli", "metin", "düz uyak"], "resim", SC + "<b>Bu şiirde uyaklı dizeler nasıl sıralanmıştır?</b>",
  ["Art arda gelen dizeler kendi aralarında uyaklıdır (aabb).", "Birer dize atlayarak uyaklıdır (abab).", "Bütün dizeler aynı uyakla biter (aaaa).", "Hiçbir dize uyaklı değildir."], "A", "Art arda gelen iki dizenin uyaklı olmasına düz uyak denir.", "Her kıtada önce iki dize, sonra diğer iki dize aynı renktedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: çapraz uyak tanımıdır.", "C": "Karıştırılan kavram: iki farklı renk vardır.", "D": "Ters ilişki: renkli noktalar uyak gösterir."}, beceri="uyak türü", mantik="K4 çıkarım", **V("V02")))
S.append(Q("Z", ["görselli", "metin", "mani"], "resim", SC + "Defne, şemaya uygun bir dörtlük yazacak.\n\n<b>Defne'nin dörtlüğü aşağıdakilerden hangisi olmalıdır?</b>",
  ["Bahçede güller açar / Kokusu dağa kaçar / Kuşlar ötüşür bütün gün / Dertlerimiz uçar kaçar", "Bahçede güller açar / Kuşlar ötüşür bütün gün / Kokusu dağa kaçar / Neşeyle geçer her gün", "Bahçede güller açar / Kokusu dağa kaçar / Dertlerimiz uçar kaçar / Mutluluk saçar", "Bahçede güller / Kuşlar ötüşür / Rüzgâr eser / Yapraklar düşer"], "A", "Şemadaki uyak düzeni dizelerin sonlarına bakılarak uygulanır.", "Şema aaxa'dır: 1, 2 ve 4. dizeler uyaklı, 3. dize uyaksızdır. A'da \"açar-kaçar-kaçar\" uyaklı, \"bütün gün\" uyaksızdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: abab düzenidir.", "C": "Eksik adım: 3. dize uyaksız olmalıdır.", "D": "Karıştırılan kavram: uyak düzeni farklıdır."}, beceri="uyak düzeni uygulama", mantik="K7 uygulama", **V("V03")))
S.append(Q("O", ["görselli", "metin", "serbest"], "resim", SC + "<b>Şemadaki şiirle ilgili aşağıdakilerden hangisi söylenebilir?</b>",
  ["Dizelerin uzunlukları ve kıtaların dize sayıları farklıdır; uyak kullanılmamıştır.", "Her kıta dört dizeden oluşur ve uyak düzeni abab'dır.", "Bütün dizeler eşit uzunluktadır.", "Şiir tek kıtadan oluşur."], "A", "Serbest biçimli şiirlerde dize uzunluğu, kıta yapısı ve uyak serbesttir.", "Kıtalar 3, 5, 2 dizeli; çizgiler farklı uzunlukta; bütün noktalar gridir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kıtalar farklı dizelidir ve uyak yoktur.", "C": "Grafik okuma hatası: dizeler farklı uzunluktadır.", "D": "Grafik okuma hatası: üç kıta vardır."}, beceri="serbest biçim", mantik="K12 şema okuma", **V("V04")))
S.append(Q("K", ["görselli", "metin", "hece"], "resim", SC + "<b>Şemadaki şiirin her dizesi kaç hecelidir?</b>",
  ["7", "4", "8", "28"], "A", "Hece ölçüsünde her dizenin hece sayısı sayılır.", "Her dizenin üstünde yedi hece dairesi vardır.", "Doğru cevap 7'dir.",
  {"B": "Karıştırılan kavram: dize sayısıdır.", "C": "İşlem hatası: daireler yanlış sayılmıştır.", "D": "Karıştırılan kavram: toplam hece sayısıdır."}, beceri="hece sayısı", mantik="K15 sayma", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", SC + "I. 1. şiirde her dize eşit hecelidir.\nII. 2. şiirde dizelerin hece sayıları farklıdır ve uyak yoktur.\nIII. 1. şiirin 3. dizesi diğer dizelerle uyaklı değildir.\n\n<b>Hangileri doğrudur?</b>",
  ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "Şiirlerin biçimi; hece sayısı ve uyak bakımından karşılaştırılabilir.", "1. şiirde her dize 8 hecelidir (I). 2. şiirde 6, 9, 4, 7 hece ve gri noktalar vardır (II). 1. şiirde 3. dize mavi, diğerleri kırmızıdır (III).", "Üçü de doğrudur.",
  {"A": "Eksik adım: II ve III de doğrudur.", "B": "Eksik adım: III de doğrudur.", "C": "Eksik adım: I de doğrudur."}, beceri="biçim karşılaştırma", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
S.append(Q("O", ["görselli", "metin", "şekil şiiri"], "resim", "Şemayı inceleyiniz.\n\nŞema, Ece'nin \"Çınar\" adlı şiirinin dizelerinin sayfadaki dizilişini göstermektedir.\n\n<b>Ece'nin şiirinin bu biçimde yazılmasının amacı aşağıdakilerden hangisidir?</b>",
  ["Dizelerin dizilişiyle şiirin konusu olan ağacı görsel olarak canlandırmak", "Şiirin hece sayısını eşitlemek", "Şiire uyak kazandırmak", "Şiiri daha kısa göstermek"], "A", "Şekil şiirlerinde dizelerin dizilişi konuyu görsel olarak yansıtır; biçim ile anlam ilişkilidir.", "Dizeler tepe ve gövdeden oluşan bir ağaç biçiminde dizilmiştir; şiirin konusu çınardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dizeler farklı uzunluktadır.", "C": "Doğru ama ilgisiz: diziliş uyakla ilgili değildir.", "D": "Doğru ama ilgisiz: amaç uzunluk değildir."}, beceri="biçim-anlam ilişkisi", mantik="K4 çıkarım", **V("V07")))
S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", "Şemayı inceleyiniz.\n\nŞemada her çizgi bir dizeyi, sol kenardaki ayraçlar kıtaları gösterir.\n\n<b>Şemadaki şiirle ilgili aşağıdakilerden hangisi <u>yanlıştır</u>?</b>",
  ["Bütün kıtalar eşit sayıda dizeden oluşur.", "Şiir dört kıtadır.", "Son kıta iki dizedir.", "Şiirde toplam 14 dize vardır."], "A", "Kıtaların dize sayıları tek tek sayılır.", "Kıtalar 4, 4, 4, 2 dizelidir; toplam 14'tür. Son kıta diğerlerinden kısadır.", "Yanlış olan A'dır.",
  {"B": "Doğru görünen yanlış sanma: dört ayraç vardır.", "C": "Doğru görünen yanlış sanma: son kıta iki dizedir.", "D": "Doğru görünen yanlış sanma: 4 + 4 + 4 + 2 = 14."}, beceri="kıta-dize", mantik="K3 olumsuz", **V("V08")))
S.append(Q("O", ["metin", "şiir", "uyak bulma"], "metin", "Aşağıdaki dörtlüğü okuyunuz.\n\n" + P1 + "\n\n<b>Bu dörtlükte birbiriyle uyaklı olan dizeler hangileridir?</b>",
  ["1, 2 ve 4. dizeler", "1 ve 3. dizeler", "2 ve 3. dizeler", "Bütün dizeler"], "A", "Uyak, dize sonlarındaki ses benzerliğidir.", "\"kurduk-durduk-uyuduk\" sözcükleri -uk sesiyle uyaklıdır; \"batınca\" uyaksızdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 3. dize uyaksızdır.", "C": "Karıştırılan kavram: 3. dize uyaksızdır.", "D": "Aşırı genelleme: 3. dize uyaksızdır."}, beceri="uyak bulma", mantik="K2 belirleme", baglam=False))
S.append(Q("Z", ["metin", "şiir", "redif"], "metin", "Aşağıdaki dizeleri okuyunuz.\n\n\"Sabah olunca kuşlar ötüşür neşeyle\nÇocuklar okula koşuşur neşeyle\"\n\n<b>Bu dizelerle ilgili aşağıdakilerden hangisi doğrudur?</b>",
  ["\"neşeyle\" redif, \"-üşür / -uşur\" uyaktır.", "\"neşeyle\" uyak, \"ötüşür\" rediftir.", "Dizelerde uyak yoktur, yalnızca redif vardır.", "\"Sabah\" ve \"Çocuklar\" sözcükleri rediftir."], "A", "Dize sonlarında aynı görevde tekrar eden sözcük ya da eklere redif, redifin önündeki ses benzerliğine uyak denir.", "\"neşeyle\" aynen tekrar eder (redif); önündeki \"ötüşür-koşuşur\" sözcüklerinde -şür/-şur benzerliği uyaktır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: redif ile uyak yer değiştirmiştir.", "C": "Eksik adım: uyak da vardır.", "D": "Karıştırılan kavram: redif dize sonunda olur."}, beceri="uyak-redif", mantik="K10 kavram ayırt", baglam=False))
S.append(Q("O", ["metin", "şiir", "hece sayma"], "metin", "Aşağıdaki dörtlüğü okuyunuz.\n\n" + P2 + "\n\n<b>Bu dörtlükte hece sayısı diğerlerinden farklı olan dize hangisidir?</b>",
  ["4. dize", "1. dize", "2. dize", "3. dize"], "A", "Hece sayısı, dizedeki ünlüler sayılarak bulunur.", "1, 2 ve 3. dizeler 8 hecelidir (Uçurtmam gökte süzülür: U-çurt-mam-gök-te-sü-zü-lür). 4. dize \"Son-ra-ya-vaş-ça-i-ner-ge-lir\" 9 hecelidir.", "Doğru cevap 4. dizedir.",
  {"B": "İşlem hatası: 8 hecelidir.", "C": "İşlem hatası: 8 hecelidir.", "D": "İşlem hatası: 8 hecelidir."}, beceri="hece sayısı", mantik="K15b hece sayma", baglam=False))
S.append(Q("K", ["görselli", "metin", "eşleştirme"], "resim", "Şemaları inceleyiniz.\n\n" + AC + "\n\n<b>Aşağıdaki dörtlüklerden hangisi 2. şemaya uyar?</b>",
  ["Sabah / Pencereden süzülen güneşle uyandım / Kuşlar / Kapımın önünde benimle konuşmak istiyordu", "Dağlarda kar var / Ovada bahar var / Yüreğimde sen / Gözümde ışık var", "Gel gidelim bahçeye / Çiçek açmış her köşe / Kuşlar ötsün neşeyle / Güneş doğsun her şeye", "Okulun yolu uzun / Arkadaşım yanımda / Yağmur yağsa da bugün / Şarkı var dudağımda"], "A", "Biçim özellikleri birlikte değerlendirilir: hece sayısı ve uyak.", "2. şemada hece sayıları farklı ve uyak yoktur. A'daki dizeler 2, 13, 2 ve 16 hecelidir ve uyaksızdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: uyaklı dizeler vardır.", "C": "Karıştırılan kavram: dizeler eşit heceli ve uyaklıdır.", "D": "Karıştırılan kavram: dizeler 7 hecelidir ve 2, 4. dizeler uyaklıdır."}, beceri="şema-şiir eşleme", mantik="K6 eşleştirme", **V("V06")))
S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", SC + "Öğrenciler şemadaki şiirle ilgili şunları söyledi:\nSelin: \"Şiirin dizeleri eşit heceli olduğu için okurken düzenli bir ritim oluşur.\"\nKaan: \"Uyak düzeni abab'dır.\"\nEce: \"Şiir 7'li hece ölçüsüyle yazılmıştır, bu yüzden 4 kıtadır.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
  ["Selin ve Kaan", "Yalnız Kaan", "Kaan ve Ece", "Selin, Kaan ve Ece"], "A", "Eşit hece sayısı ve uyak, şiire ahenk kazandırır; ölçü kıta sayısını belirlemez.", "Dizeler 7'şer hecelidir; ritim oluşur (Selin). Kırmızı-mavi-kırmızı-mavi: abab (Kaan). Şemada tek kıta vardır; ölçü kıta sayısını belirlemez (Ece yanlış).", "Doğru söyleyenler Selin ve Kaan'dır.",
  {"B": "Eksik adım: Selin de doğrudur.", "C": "Aşırı genelleme: Ece yanlıştır.", "D": "Aşırı genelleme: Ece yanlıştır."}, beceri="biçim-ahenk ilişkisi", mantik="K13 görüş", sabit_sira=True, **V("V05")))
S.append(Q("O", ["metin", "şiir", "tamamlama"], "metin", "Aşağıdaki dörtlüğün son dizesi boş bırakılmıştır. Dörtlüğün uyak düzeni aaba'dır.\n\n\"Bahar geldi kırlara\nÇiçek açtı dallara\nArılar uçuşuyor\n________\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["Kelebekler yollara", "Güneş doğuyor her gün", "Kuşlar ötüyor neşeyle", "Rüzgâr esiyor serin"], "A", "Uyak düzenine göre dize, uyaklı olduğu dizelerle aynı sesle bitmelidir.", "aaba düzeninde 4. dize 1 ve 2. dizelerle (-lara) uyaklı olmalıdır: \"yollara\".", "Doğru cevap A'dır.",
  {"B": "Eksik adım: uyak sesi yoktur.", "C": "Eksik adım: uyak sesi yoktur.", "D": "Eksik adım: uyak sesi yoktur."}, beceri="uyak düzeni uygulama", mantik="K8 tamamlama", baglam=False))
S.append(Q("K", ["metin", "şiir", "ilişki"], "metin", "Aşağıdaki şiiri okuyunuz.\n\n\"Damla\ndamla\nyağmur\ndüşüyor\npencereme\nyavaş\nyavaş...\"\n\n<b>Şairin dizeleri tek sözcüklük ve alt alta yazmasının şiirsel söyleyişe katkısı aşağıdakilerden hangisidir?</b>",
  ["Yağmur damlalarının tek tek, yavaşça düşüşünü okura hissettirmek", "Şiire düzenli bir uyak kazandırmak", "Şiirin hece sayısını eşitlemek", "Şiiri kıtalara ayırmak"], "A", "Biçim, şiirin anlamını ve okurda uyandırdığı duyguyu destekleyebilir.", "Her dizede tek sözcük olması, damlaların tek tek düşüşünü okumaya yansıtır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: şiirde uyak yoktur.", "C": "Ters ilişki: dizelerin hece sayıları farklıdır.", "D": "Ters ilişki: şiir tek kıtadır."}, beceri="biçim-anlam ilişkisi", mantik="K4b ilişki", baglam=False))
S.append(Q("O", ["metin", "şiir", "biçim özellikleri"], "metin", "Aşağıdaki şiiri okuyunuz.\n\n\"Topumu aldım koştum\nArkadaşlarla buluştum\nGüneş battı, eve döndüm\n\nAnnem kapıda bekliyor\nGözleri gülümsüyor\nSofra hazır diyor\"\n\n<b>Bu şiirin biçim özellikleri aşağıdakilerin hangisinde doğru verilmiştir?</b>",
  ["İki kıta · her kıtada üç dize", "Üç kıta · her kıtada iki dize", "Tek kıta · altı dize", "İki kıta · her kıtada dört dize"], "A", "Kıta sayısı boşluklardan, dize sayısı satırlardan bulunur.", "Bir boşlukla ayrılmış iki kıta vardır; her kıtada üç dize bulunur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kıta ile dize sayısı yer değiştirmiştir.", "C": "Eksik adım: aradaki boşluk dikkate alınmamıştır.", "D": "İşlem hatası: her kıta üç dizedir."}, beceri="kıta-dize", mantik="K5 çok sütunlu", baglam=False))
S.append(Q("Z", ["metin", "uzun şıklı", "karşılaştırma"], "metin", "Kaan iki şiir okudu. Birinci şiirin bütün dizeleri 7 heceli ve abab uyaklıydı. İkinci şiirin dizeleri farklı uzunluktaydı ve uyak yoktu.\n\n<b>Bu iki şiir için aşağıdaki değerlendirmelerden hangisi doğrudur?</b>",
  ["Birinci şiir eşit hece ve düzenli uyak sayesinde şarkı gibi ritimli okunur; ikinci şiirde ahenk daha çok sözcük seçimi ve dizelerin dizilişiyle sağlanır.", "Birinci şiirde uyak olmadığı için ritim yoktur; ikinci şiir ise eşit heceli olduğundan şarkı gibi düzenli ve ritimli okunur.", "İki şiir de aynı biçim özelliklerine sahiptir; çünkü bütün şiirler dize ve kıtalardan oluşur, aralarında fark yoktur.", "İkinci şiir uyaksız olduğu için şiir sayılmaz; şiir olabilmesi için dizelerinin eşit heceli ve uyaklı olması gerekir."], "A",
  "Hece sayısı ve uyak şiire ahenk katar; serbest şiirde ahenk başka yollarla sağlanır.", "A biçim özelliklerinin söyleyişle ilişkisini doğru kurar. B özellikleri ters vermiştir; C farkı görmezden gelir; D serbest şiiri yok sayar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özellikler yer değiştirmiştir.", "C": "Aşırı genelleme: biçimleri farklıdır.", "D": "Aşırı genelleme: serbest şiir de şiirdir."}, beceri="biçim-söyleyiş ilişkisi", mantik="Tip3k karar", baglam=False))
S.append(Q("K", ["görselli", "metin", "dönüştürme"], "resim", SC + "Zeynep, 2. kıtanın uyak düzeninin 1. kıtadakinden farklı olduğunu düşünüyor.\n\n<b>Zeynep'in düşüncesiyle ilgili aşağıdakilerden hangisi doğrudur?</b>",
  ["Yanlıştır; iki kıtada da art arda gelen dizeler uyaklıdır, yalnızca uyak sesleri farklıdır.", "Doğrudur; 2. kıtada dizeler birer atlayarak uyaklıdır.", "Doğrudur; 2. kıtada uyak yoktur.", "Doğrudur; 2. kıtanın bütün dizeleri aynı uyakla biter."], "A", "Uyak düzeni, uyaklı dizelerin sırasıyla belirlenir; farklı renk yalnızca farklı uyak sesi demektir.", "1. kıta aabb, 2. kıta ccdd'dir; ikisi de düz uyaktır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: renkler art arda gelir.", "C": "Ters ilişki: renkli noktalar uyak gösterir.", "D": "Grafik okuma hatası: iki farklı renk vardır."}, beceri="uyak düzeni karşılaştırma", mantik="K16 tuzaklı karşılaştırma", **V("V02")))
S.append(Q("O", ["görselli", "metin", "dize uzunluğu"], "resim", "Şemayı inceleyiniz.\n\nŞema, Ece'nin \"Çınar\" adlı şiirinin dizelerinin sayfadaki dizilişini göstermektedir.\n\n<b>Şemaya göre şiirdeki dizelerle ilgili aşağıdakilerden hangisi söylenebilir?</b>",
  ["Yeşil dizeler yukarıdan aşağıya doğru uzar; kahverengi dizeler kısa ve eşit uzunluktadır.", "Bütün dizeler aynı uzunluktadır.", "Dizeler aşağıdan yukarıya doğru uzar.", "Şiirde yalnızca üç dize vardır."], "A", "Şekil şiirinde dizelerin uzunluğu çizilmek istenen şekle göre ayarlanır.", "Yeşil dizeler ağacın tepesi gibi genişler; alttaki üç kısa dize gövdeyi oluşturur.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: dizeler farklı uzunluktadır.", "C": "Grafik okuma hatası: yeşil dizeler aşağı doğru uzar.", "D": "Grafik okuma hatası: dokuz dize vardır."}, beceri="şekil şiiri", mantik="K12 şema okuma", **V("V07")))

O = []
O.append(M("K", "metin", "Aşağıdaki dörtlüğü okuyunuz.\n\n" + P1,
  [("a", "Dörtlüğün uyak düzenini harflerle gösteriniz.", "aaba", 4),
   ("b", "Uyaklı sözcükleri yazınız ve uyağı oluşturan sesleri belirtiniz.", "kurduk, durduk, uyuduk · -uk sesi (-duk eki redif)", 6)],
  "a ve b doğru: 10 puan.", "a 4; b'de sözcükler 3, sesler 3 puan.", "Uyak belirlenemedi.", baglam=False))
O.append(M("O", "metin", "Aşağıdaki dörtlüğü okuyunuz.\n\n" + P2,
  [("a", "Her dizenin hece sayısını yazınız.", "8 - 8 - 8 - 9", 8),
   ("b", "Dördüncü dizeyi, anlamı değiştirmeden 8 heceli olacak biçimde yeniden yazınız.", "Örnek: Sonra yavaşça iner gelir → Yavaş yavaş iner gelir. (8 hece)", 5)],
  "a ve b doğru: 13 puan.", "a'da her dize 2; b 5 puan.", "Hece sayılamamış."))
O.append(M("O", "resim", SC.replace("Şemayı inceleyiniz.", "Şemaları inceleyiniz."),
  [("a", "İki şiiri hece sayısı ve uyak bakımından karşılaştırınız.", "1. şiir: her dize 8 hece, uyaklı (aaba) · 2. şiir: dizeler farklı hecede (6, 9, 4, 7), uyaksız", 8),
   ("b", "Hangisi okunduğunda daha düzenli bir ritim oluşur? Nedenini yazınız.", "1. şiir; dizelerin eşit heceli ve uyaklı olması ritim kazandırır.", 5)],
  "a ve b doğru: 13 puan.", "a'da her şiir 4; b'de seçim 2, neden 3 puan.", "Karşılaştırma yapılamamış.", **W("V06")))
O.append(M("Z", "resim", "Şemayı inceleyiniz.\n\nŞemada her çizgi bir dizeyi, sol kenardaki ayraçlar kıtaları gösterir.",
  [("a", "Şiirin kıta sayısını ve her kıtanın dize sayısını yazınız.", "4 kıta · 4, 4, 4, 2 dize", 6),
   ("b", "Son kıtanın diğerlerinden kısa olması okurda nasıl bir etki uyandırabilir? Bir cümleyle yazınız.", "Örnek: Şiirin sonunu vurgular, okurun son dizeler üzerinde durmasını sağlar.", 6)],
  "a ve b doğru: 12 puan.", "a 6 (kıta 2, dizeler 4); b 6 puan.", "Kıta ve dize belirlenememiş.", **W("V08")))
O.append(M("Z", "resim", "Şemayı inceleyiniz.\n\n" + AC + "\n\nŞemadaki biçime uygun, \"Oyun\" konulu bir şiir yazınız. Şiiriniz tek kıta ve dört dizeden oluşsun; her dizesi 7 heceli olsun; uyak düzeni abab olsun. Ardından şiirinizin her dizesinin hece sayısını dizenin yanına yazınız ve uyaklı sözcüklerin altını çiziniz. Son olarak eşit hece sayısının şiirinize ne kattığını bir cümleyle açıklayınız.",
  [], "Ölçütlerin tamamı: 52 puan.", "Konuya uygunluk 6; tek kıta ve dört dize 6; her dize 7 hece 16 (her dize 4); abab uyak düzeni 12; hece sayılarının yazılması ve uyakların işaretlenmesi 6; açıklama cümlesi 6.", "Şiir yazılmamış.",
  puan=52, beklenen="Örnek: Bahçede saklambaç var (7) / Ebe sayıyor yüze (7) / Ağaç arkası bir yar (7) / Kimse görünmez göze (7) — var/yar, yüze/göze uyaklı; açıklama: eşit hece şiire düzenli bir ritim kazandırır.", cevap_mm=110, **W("V05")))

bitir(5, K, MET, H, "T5_O17", "Şiirin Biçim Özellikleri", S, O, kok)
