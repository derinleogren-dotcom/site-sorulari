"""6 · T.Y.6.21 · Yazım kuralları ve noktalama işaretlerini uygulayabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.6.21"; MET = "Yazım kuralları ve noktalama işaretlerini uygulayabilme"
H = "1-3. Tema · 1-18. hafta · yazım kuralları ve noktalama"
ETIKETLI = {}
TARIF = {
 "V01": "Sekiz kart, iki sıra: nokta, virgül, soru işareti, ünlem; iki nokta, tırnak, kesme işareti, üç nokta.",
 "V02": "Caddede dört dükkân; tabelalarda ekmek, kalem, artı, kitap simgeleri; tabela yazıları boş.",
 "V03": "Defter sayfası: satırlarda üç kırmızı daire, satır sonlarında iki kırmızı şapka işareti, bir sözcüğün altında dalgalı çizgi.",
 "V04": "Kitap simgeli davetiye: başlık bandı, takvim, saat ve konum simgeli kutular, imza çizgisi; yanda pullu zarf.",
 "V05": "Ali ile Elif arasında kâğıt: dört satır, her biri başında konuşma çizgisi, mavi ve turuncu çerçeveli sırayla; sonuncuda tırnak.",
 "V06": "Sütun grafik, hata sayısı: de/da 31, ki 24, kesme işareti 18, soru eki mi 15, büyük harf 12, virgül 9.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
NK = "Görselde iki sıra hâlinde sekiz noktalama kartı vardır. Üst sırada soldan sağa: 1 nokta, 2 virgül, 3 soru işareti, 4 ünlem; alt sırada soldan sağa: 5 iki nokta, 6 tırnak işareti, 7 kesme işareti, 8 üç nokta.\n\n"
TB = "Görselde bir caddede yan yana dört dükkân vardır. Soldan sağa dükkânların tabelalarına şunlar yazılacaktır:\n1. (ekmek simgeli) Lezzet Fırını\n2. (kalem simgeli) Kırtasiye Ece'nin Yeri\n3. (artı simgeli) Şifa eczanesi\n4. (kitap simgeli) Kitap Dünyası\n\n"
DV = "Görselde okul kütüphanesinin açılışı için hazırlanmış bir davetiye vardır: üstte kitap simgesi ve başlık bandı, altında takvim, saat ve konum simgeli kutular, en altta imza çizgisi; yanda pullu bir zarf bulunur.\n\n"
DY = "Görselde Ali ile Elif arasında bir kâğıt vardır. Kâğıtta dört konuşma satırı bulunur; her satır başında konuşma çizgisi (—) vardır. Satırlar sırasıyla mavi (Ali) ve turuncu (Elif) çerçevelidir; son satırda konuşma içinde tırnak işaretiyle bir söz aktarılmıştır.\n\n"
DF = "Görselde öğretmenin düzeltme işaretleri olan bir defter sayfası vardır: satır içinde üç sözcük kırmızı daireyle, iki satır sonu kırmızı şapka (^) işaretiyle gösterilmiş; bir sözcüğün altına da kırmızı dalgalı çizgi çekilmiştir.\n\n"
GR = "Grafikte 6/B sınıfının yazılı sınavda en çok hata yaptığı yazım ve noktalama konuları verilmiştir: de/da 31, ki 24, kesme işareti 18, soru eki mi 15, büyük harf 12, virgül 9."
S = []
S.append(Q("K", ["görselli", "işaret-işlev", "bağlam"], "resim", R + NK + "\"Çantama şunları koydum ... kalem, silgi, defter.\" cümlesindeki boşluğa hangi karttaki işaret gelmelidir?\n\n<b>Doğru kartın numarası hangisidir?</b>",
  ["5", "2", "6", "8"], "A", "Açıklama ve sıralamadan önce iki nokta konur.", "'şunları' açıklanmaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıralanan ögeler arasına konur.", "C": "Karıştırılan kavram: aktarma için kullanılır.", "D": "Karıştırılan kavram: tamamlanmamış cümlede kullanılır."}, beceri="işaret seçimi", mantik="K6 iki nokta", sabit_sira=True, baglam=True, **V("V01")))
S.append(Q("O", ["görselli", "işaret-işlev"], "resim", R + NK + "<b>7 numaralı karttaki işaretin doğru kullanıldığı yazım hangisidir?</b>",
  ["Atatürk'ün", "okul'a", "Kitap'ı", "kalem'den"], "A", "Kesme işareti özel adlara getirilen ekleri ayırır.", "Atatürk özel addır.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: cins ada kesme konmaz.", "C": "Kural ihlali: cins ada kesme konmaz.", "D": "Kural ihlali: cins ada kesme konmaz."}, beceri="kesme işareti", mantik="K10 kesme", **V("V01")))
S.append(Q("Z", ["görselli", "işaret-işlev", "öncüllü"], "resim", R + NK + "I. 3 numaralı işaret, soru eki \"mi\" bulunan cümlelerin sonuna konur.\nII. 4 numaralı işaret, sevinç ve şaşkınlık bildiren cümlelerin sonuna konur.\nIII. 8 numaralı işaret, cümlenin tamamlandığını gösterir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Üç nokta tamamlanmamış cümlede kullanılır.", "Soru, ünlem doğru; üç nokta tamamlanmamışlık.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: noktanın işlevidir.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="işlev denetimi", mantik="K1 öncül", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "tabela"], "resim", R + TB + "<b>Hangi tabelada yazım yanlışı vardır?</b>",
  ["3", "1", "2", "4"], "A", "Kurum ve kuruluş adlarındaki her sözcük büyük harfle başlar.", "'Şifa eczanesi' → Şifa Eczanesi.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali yok: doğrudur.", "C": "Kural ihlali yok: özel ad eki kesmeyle ayrılmıştır.", "D": "Kural ihlali yok: doğrudur."}, beceri="hatalı yazım bulma", mantik="K11 tabela", **V("V02")))
S.append(Q("O", ["görselli", "tabela", "bağlam"], "resim", R + TB + "Ece, 2. dükkânın tabelasını \"Kırtasiye Ece'nin Yeri\" biçiminde yazmıştır.\n\n<b>Bu tabeladaki kesme işaretinin kullanım nedeni hangisidir?</b>",
  ["Kişi adına getirilen eki ayırmak", "Cins adı vurgulamak", "Kısaltmayı göstermek", "Sayıya getirilen eki ayırmak"], "A", "Kişi adlarına gelen ekler kesmeyle ayrılır.", "Ece kişi adıdır.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: cins ada konmaz.", "C": "Karıştırılan kavram: kısaltma yoktur.", "D": "Karıştırılan kavram: sayı yoktur."}, beceri="kural gerekçesi", mantik="K12 gerekçe", baglam=True, **V("V02")))
S.append(Q("Z", ["görselli", "davetiye", "bağlam"], "resim", R + DV + "<b>Davetiyenin takvim ve saat kutularına yazılacak bilgilerin doğru yazımı hangisidir?</b>",
  ["15 Ekim 2026 Perşembe · 10.30", "15 ekim 2026 perşembe · 10,30", "15 Ekim 2026 perşembe · 10.30", "15.ekim.2026 · saat on otuz"], "A", "Belirli tarihlerde ay ve gün adları büyük harfle; saatte nokta kullanılır.", "Ekim ve Perşembe büyük, 10.30.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: ay ve gün küçük, saatte virgül.", "C": "Kural ihlali: gün adı küçük.", "D": "Kural ihlali: biçim yanlış."}, beceri="tarih-saat yazımı", mantik="K8 tarih", **V("V04")))
S.append(Q("K", ["görselli", "davetiye", "uzun şıklı"], "resim", R + DV + "<b>Davetiyenin konum kutusu ve zarfı için yazılan adreslerden hangisi yazım kurallarına uygundur?</b>",
  ["Atatürk Ortaokulu Kütüphanesi, Cumhuriyet Mahallesi, Gül Sokak No: 5, Çankaya/Ankara", "atatürk ortaokulu kütüphanesi, cumhuriyet mahallesi, gül sokak no 5, çankaya ankara", "Atatürk ortaokulu kütüphanesi, Cumhuriyet mah. gül sok. No:5 Çankaya-ankara", "ATATÜRK ORTAOKULU, cumhuriyet Mahallesi, Gül sokak, ÇANKAYA ankara"], "A", "Adres ögeleri büyük harfle başlar; numara ve il-ilçe kurala uygun yazılır.", "A'daki bütün özel adlar doğru yazılmıştır.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: özel adlar küçük harfle.", "C": "Kural ihlali: kurum adı ve sokak adı küçük.", "D": "Kural ihlali: büyük-küçük harf karışık."}, beceri="adres yazımı", mantik="K13 adres", **V("V04")))
S.append(Q("O", ["görselli", "diyalog"], "resim", R + DY + "<b>Kâğıttaki satır başı çizgilerinin işlevi hangisidir?</b>",
  ["Karşılıklı konuşmalarda konuşanların sözlerini ayırmak", "Bileşik sözcükleri birleştirmek", "Ara sözleri belirtmek", "Satır sonunda bölünen sözcüğü göstermek"], "A", "Konuşma çizgisi diyalogda kullanılır.", "Ali ve Elif'in sırayla konuşması.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kısa çizginin işlevidir.", "C": "Doğru ama ilgisiz: satır başında değildir.", "D": "Karıştırılan kavram: kısa çizgidir."}, beceri="konuşma çizgisi", mantik="K9 konuşma çizgisi", **V("V05")))
S.append(Q("Z", ["görselli", "diyalog", "bağlam"], "resim", R + DY + "<b>Kâğıttaki son satıra uygun olarak yazılmış seçenek hangisidir?</b>",
  ["— Öğretmenimiz \"Yarın kütüphaneye gideceğiz.\" dedi.", "— Öğretmenimiz yarın kütüphaneye gideceğiz dedi", "Öğretmenimiz, yarın kütüphaneye gideceğiz, dedi.", "— Öğretmenimiz: yarın kütüphaneye gideceğiz dedi"], "A", "Aktarılan söz tırnak içinde verilir.", "Konuşma çizgisi + tırnak içinde söz.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: tırnak ve nokta yok.", "C": "Kural ihlali: çizgi ve tırnak yok.", "D": "Kural ihlali: tırnak yok, iki nokta yanlış."}, beceri="aktarma yazımı", mantik="K14 tırnak", **V("V05")))
S.append(Q("K", ["görselli", "düzeltme işareti"], "resim", R + DF + "<b>Satır sonlarındaki kırmızı şapka (^) işaretleri öğrenciye ne yapması gerektiğini anlatır?</b>",
  ["Cümle sonuna eksik bıraktığı noktayı koymasını", "Sözcüğü büyük harfle yazmasını", "Sözcüğü bitişik yazmasını", "Paragraf başı yapmasını"], "A", "Şapka eksik ögeyi gösterir.", "Satır sonu: cümle sonu noktası.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: daire ile gösterilir.", "C": "Karıştırılan kavram: dalgalı çizgiyle gösterilir.", "D": "Doğru ama ilgisiz: satır sonundadır."}, beceri="düzeltme işareti", mantik="K15 işaret", **V("V03")))
S.append(Q("O", ["grafikli", "karar"], "grafik", GR + "\n\n<b>Grafiğe göre öğretmenin öncelikle tekrar ettirmesi gereken kural hangisidir?</b>",
  ["Bağlaç olan \"de/da\"nın ayrı, ek olan \"-de/-da\"nın bitişik yazılması", "Virgülün sıralı ögeler arasında kullanılması", "Cümlelerin büyük harfle başlaması", "Soru eki \"mi\"nin ayrı yazılması"], "A", "En çok hata yapılan konu önceliklidir.", "de/da 31 hatayla en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: en az hatadır.", "C": "Görsel yanlış okunmuş: 12'dir.", "D": "Görsel yanlış okunmuş: 15'tir."}, beceri="veriye dayalı karar", mantik="K16 karar", **V("V06")))
S.append(Q("Z", ["grafikli", "öncüllü"], "grafik", GR + "\n\nI. \"ki\" ile ilgili hata sayısı, büyük harf hatalarının iki katıdır.\nII. Toplam hata sayısı 109'dur.\nIII. Kesme işareti hataları, virgül hatalarının iki katıdır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I, II ve III", "Yalnız I", "I ve III", "II ve III"], "A", "Değerler hesaplanır.", "24 = 2 × 12; 31+24+18+15+12+9 = 109; 18 = 2 × 9.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II ve III de doğrudur.", "C": "İşlem hatası: II de doğrudur.", "D": "Eksik adım: I de doğrudur."}, beceri="grafik öncül", mantik="K17 öncül grafik", sabit_sira=True, **V("V06")))
S.append(Q("K", ["grafikli", "uygulama", "bağlam"], "grafik", GR + "\n\nÖğretmen, grafikteki ilk iki konuya ait yazımları denetlemek için şu cümleleri tahtaya yazmıştır.\n\n<b>Hangi cümlede bu konulara ait yazım yanlışı yoktur?</b>",
  ["Biliyorum ki sen de bu kitabı seveceksin.", "Ali'de bizimle gelecekmiş.", "Bilki her şey senin elinde.", "Evdede kitaplarım var."], "A", "Bağlaç ki ve de ayrı yazılır.", "A'da ki ve de doğru.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: bağlaç de ayrı ve kesmesiz yazılır.", "C": "Kural ihlali: bağlaç ki ayrı yazılır.", "D": "Kural ihlali: bağlaç da ayrı yazılır."}, beceri="kural uygulama", mantik="K18 ki-de", baglam=True, **V("V06")))
S.append(Q("O", ["metin", "boşluk"], "metin", "\"Eyvah, otobüsü kaçırdık ( ) Şimdi okula nasıl gideceğiz ( )\"\n\n<b>Ayraçlarla belirtilen yerlere sırasıyla hangi işaretler getirilmelidir?</b>",
  ["ünlem - soru işareti", "nokta - nokta", "soru işareti - ünlem", "virgül - soru işareti"], "A", "Şaşkınlık ünlemle, soru soru işaretiyle biter.", "Eyvah... ! / nasıl ...?", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: duygu ve soru belirtilmemiş.", "C": "Kural ihlali: yerleri ters.", "D": "Kural ihlali: cümle virgülle bitmez."}, beceri="boşluk doldurma", mantik="K2 boşluk", sabit_sira=True))
S.append(Q("Z", ["metin", "yazım"], "metin", "<b>Aşağıdaki cümlelerin hangisinde soru eki \"mi\"nin yazımı doğrudur?</b>",
  ["Yarın Norveç hakkında sunum yapacak mısın?", "Yarın Norveç hakkında sunum yapacakmısın?", "Fiyortları gördünmü hiç?", "Bu kitap senin mi'dir?"], "A", "Soru eki ayrı yazılır, kendisinden sonraki ekler ona bitişir.", "yapacak mısın.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: bitişik yazılmış.", "C": "Kural ihlali: bitişik yazılmış.", "D": "Kural ihlali: kesme işareti konmaz."}, beceri="soru eki yazımı", mantik="K3 soru eki", sabit_sira=True))
S.append(Q("K", ["metin", "öncüllü"], "metin", "(I) Dedem, geçen yaz Ağrı Dağı'na tırmandı. (II) Türkçe dersinde \"Bir Kelime Seyyahı\" metnini okuduk. (III) Annem pazardan elma, armut, ayva aldı. (IV) Kardeşim bana, oyun oynayalımmı, diye sordu.\n\n<b>Numaralanmış cümlelerin hangisinde yazım ya da noktalama yanlışı vardır?</b>",
  ["IV", "I", "II", "III"], "A", "Soru eki ayrı yazılır.", "'oynayalım mı' olmalıdır.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali yok: doğru yazılmıştır.", "C": "Kural ihlali yok: eser adı tırnak içindedir.", "D": "Kural ihlali yok: virgül doğrudur."}, beceri="hatalı cümle bulma", mantik="K4 hata bulma"))
S.append(Q("O", ["metin", "büyük harf"], "metin", "<b>Aşağıdaki cümlelerin hangisinde büyük harflerin kullanımı doğrudur?</b>",
  ["Mısır'daki Nil Nehri, Akdeniz'e dökülür.", "mısır'daki nil nehri, akdeniz'e dökülür.", "Mısır'daki nil Nehri, Akdeniz'e Dökülür.", "Mısır'daki Nil nehri, akdeniz'e dökülür."], "A", "Cümle başı, ülke, nehir ve deniz adları büyük harfle başlar.", "Mısır, Nil Nehri, Akdeniz.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: özel adlar küçük.", "C": "Kural ihlali: nil küçük, Dökülür büyük.", "D": "Kural ihlali: nehri ve akdeniz küçük."}, beceri="büyük harf", mantik="K5 büyük harf", sabit_sira=True))
S.append(Q("Z", ["metin", "virgül", "uzun şıklı"], "metin", "<b>Aşağıdaki cümlelerin hangisinde virgül yanlış yerde kullanılmıştır?</b>",
  ["Fiyortlar, Norveç'in en güzel doğal, güzellikleridir.", "Çocuklar, okula kayakla gider.", "Elif, Can, Zeynep ve Ali sunumu birlikte hazırladı.", "Evet, bu kitabı ben de okudum."], "A", "Virgül sıfat ile nitelediği ad arasına konmaz.", "'doğal, güzellikleridir' yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali yok: özneden sonra virgül uygundur.", "C": "Kural ihlali yok: sıralı ögeler.", "D": "Kural ihlali yok: onay sözünden sonra virgül."}, beceri="virgül denetimi", mantik="K7 virgül", baglam=True))
S.append(Q("K", ["metin", "bağlam"], "metin", "Defne, \"Bayram sabahı dedemlerede gittik ki o kadar mutlu olduk ki anlatamam.\" cümlesini yazmıştır.\n\n<b>Defne'nin cümlesinin doğru yazımı hangisidir?</b>",
  ["Bayram sabahı dedemlere de gittik; o kadar mutlu olduk ki anlatamam.", "Bayram sabahı dedemlerede gittik, o kadar mutlu olduk ki anlatamam.", "Bayram sabahı dedemlere de gittik, o kadar mutlu oldukki anlatamam.", "Bayram sabahı dedemlerede gittikki o kadar mutlu oldukki anlatamam."], "A", "Bağlaç de ayrı yazılır; gereksiz ki atılır.", "dedemlere de; tek ki.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: de bitişik.", "C": "Kural ihlali: ki bitişik yazılmış.", "D": "Kural ihlali: de ve ki bitişik."}, beceri="cümle düzeltme", mantik="K19 düzeltme", baglam=True))
S.append(Q("O", ["metin", "kısaltma"], "metin", "<b>Aşağıdakilerin hangisinde kısaltmaya getirilen ekin yazımı doğrudur?</b>",
  ["TDK'nin yayımladığı sözlüğü inceledik.", "TDK'nın yayımladığı sözlüğü inceledik.", "TDKnin yayımladığı sözlüğü inceledik.", "TDK nin yayımladığı sözlüğü inceledik."], "A", "Kısaltmaya gelen ek son harfin okunuşuna uyar ve kesmeyle ayrılır.", "TDK \"te-de-ke\" diye okunur; son ses e olduğundan 'nin gelir.", "Doğru cevap A'dır.",
  {"B": "Kural ihlali: okunuşa uymamış.", "C": "Kural ihlali: kesme yok.", "D": "Kural ihlali: ek ayrı yazılmış."}, beceri="kısaltma yazımı", mantik="K20 kısaltma"))
O = []
O.append(M("K", "resim", R + NK.strip(),
  [("a", "3, 5 ve 6 numaralı işaretlerin birer işlevini yazınız.", "3: soru cümlesi sonu · 5: açıklama/örnek öncesi · 6: aktarılan söz, eser adı", 6),
   ("b", "5 ve 6 numaralı işaretleri doğru kullandığınız birer cümle yazınız.", "Kurallara uygun iki cümle", 6)],
  "a ve b doğru: 12 puan.", "a her işlev 2; b her cümle 3.", "İşlevler yazılmamış.", **W("V01")))
O.append(M("O", "resim", R + TB.strip(),
  [("a", "Yanlış yazılan tabelayı bulup doğrusunu yazınız.", "3: Şifa Eczanesi", 6),
   ("b", "Kendi adınızla bir dükkân tabelası yazınız ve kesme işaretinin kullanım nedenini açıklayınız.", "Örnek: Selin'in Çiçekçisi; kişi adına gelen ek kesmeyle ayrılır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b tabela 3, açıklama 3.", "Yanlış bulunamamış.", **W("V02")))
O.append(M("O", "grafik", GR,
  [("a", "En çok hata yapılan iki konuyu ve hata sayılarını yazınız.", "de/da 31, ki 24", 6),
   ("b", "Bu iki konunun kuralını birer örnek cümleyle açıklayınız.", "Bağlaç de/da ve ki ayrı yazılır; örnek cümleler", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her kural 3.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "resim", R + DY.strip(),
  [("a", "Ali ile Elif arasında geçen dört satırlık bir konuşma yazınız; konuşma çizgilerini kullanınız.", "Konuşma çizgili dört satır", 5),
   ("b", "Son satırda öğretmenin bir sözünü tırnak işaretiyle aktarınız.", "Tırnak içinde aktarılmış söz", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Diyalog yazılmamış.", **W("V05")))
O.append(M("Z", "metin", "Okul kütüphanesinin açılışı için arkadaşlarınızı çağıran bir davetiye metni ve ardından bu açılışı anlatan kısa bir yazı yazınız. Davetiyede tarih, saat ve adresi kurallara uygun yazınız. Yazınızda en az bir kez iki nokta, virgül, ünlem ve tırnak işareti kullanınız; bağlaç olan \"de/da\" ve \"ki\" ile soru eki \"mi\"yi doğru yazınız. Toplamda en az 8 cümle yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Tarih, saat, adres yazımı 12; dört noktalama işaretinin doğru kullanımı (her biri 4) 16; de/da, ki, mi yazımı (her biri 4) 12; büyük harf kullanımı 5; en az 8 cümle 3; genel yazım 5.", "Metin yazılmamış.",
  puan=53, beklenen="Tarih, saat, adres ve noktalama işaretleri ile de/da, ki, mi yazımı kurallara uygun davetiye ve yazı (en az 8 cümle).", cevap_mm=120))
bitir(6, K, MET, H, "T6_Y21", "Yazım ve Noktalama", S, O, kok)
