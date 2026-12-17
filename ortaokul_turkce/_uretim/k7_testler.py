"""T.K.5.7 · Hazırlıksız konuşma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.7"; MET = "Hazırlıksız konuşma yapabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · hazırlıksız konuşma"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.7/"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Sınıfta Zeynep'in üstünde roket resimli bir kart; yanında masada kum saati; öğretmenin elinde kart destesi.",
 "V02": "Sınıfta altı dilimli konu çarkı (müzik notası, roket, dalga, ağaç, top, kitap); çarkın yanında Can.",
 "V03": "Parkta bir adam Defne'ye mikrofon uzatıyor; Defne'nin başının üstünde yanan bir ampul.",
 "V04": "İki panel: 1. panelde oturan nine ev ve soru işareti balonuyla soru soruyor, Ali dinliyor; 2. panelde Ali'nin başında ampul ve konuşma balonu.",
 "V05": "Sınıfta Emre'nin düşünce balonunda oklarla bağlı üç kutu: mavi, yeşil, kırmızı.",
 "V06": "Tahtada karlı bir bahçede oturan turuncu kedi fotoğrafı; Elif fotoğrafı gösterip konuşuyor, iki arkadaşı dinliyor.",
 "V07": "Evde Zeynep kulağında telefonla konuşuyor; yuvarlak pencerede soru işaretiyle komşu nine.",
 "G01": "Sütun grafik: 5-B sınıfında hazırlıksız konuşma için çekilen kartların konusu: oyunlar 9, hayvanlar 6, spor 5, uzay 4.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K7_G01.png", ["Oyunlar", "Hayvanlar", "Spor", "Uzay"], [9, 6, 5, 4], "Hazırlıksız konuşmada çekilen kart konuları", 10, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-B sınıfındaki 24 öğrenci hazırlıksız konuşma etkinliğinde birer konu kartı çekti. Kartların konuları grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "tür"], "resim", R + "Zeynep, öğretmeninin destesinden çektiği kartta gördüğü konu hakkında, kum saati bitene kadar konuşacak.\n\n<b>Zeynep'in yapacağı konuşma hangi türdendir?</b>",
  ["Hazırlıksız konuşma", "Günler öncesinden hazırlanmış sunum", "Ezberlenmiş şiir okuma", "Yazılı metni sesli okuma"], "A", "Hazırlıksız konuşmada konu o anda öğrenilir ve kısa sürede konuşulur.", "Konu karttan o an çıkmıştır; kum saati süre sınırını gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önceden hazırlık yoktur.", "C": "Karıştırılan kavram: ezber okumadır.", "D": "Karıştırılan kavram: okuma becerisidir."}, beceri="konuşma türünü belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "giriş"], "resim", R + "Zeynep'in kartından roket resmi çıktı.\n\n<b>Zeynep'in konuşmasına başlarken kurabileceği en uygun ilk cümle hangisidir?</b>",
  ["\"Kartımda bir roket var; ben de size bir gün uzaya gitseydim neler yapacağımı anlatmak istiyorum.\"", "\"Ne diyeceğimi hiç bilmiyorum, başka kart çekebilir miyim?\"", "\"Şey... yani... roket işte.\"", "\"Dün akşam yemekte makarna yedik.\""], "A", "Hazırlıksız konuşmada ilk cümle konuyu açıkça ortaya koymalıdır.", "A, kartla ilgili konuyu ve konuşmanın yönünü söyler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuşmadan kaçmaktır.", "C": "Eksik adım: düşünce kurulmamıştır.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="ilk cümle kurma", mantik="K5 giriş", **V("V01")))
S.append(Q("K", ["görselli", "metin", "çıkış noktası"], "resim", R + "Öğretmen çarkı çevirdi ve ok yeşil ağaç simgeli dilimde durdu.\n\n<b>Can'ın hazırlıksız konuşmasının konusu en uygun biçimde hangisi olur?</b>",
  ["Ormanların önemi", "Sevdiğim müzik", "Uzay yolculuğu", "En sevdiğim kitap"], "A", "Hazırlıksız konuşmanın çıkış noktası, o an verilen uyarandır.", "Ok ağaç dilimindedir; konu orman olmalıdır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: nota dilimidir.", "C": "Grafik okuma hatası: roket dilimidir.", "D": "Grafik okuma hatası: kitap dilimidir."}, beceri="çıkış noktasını belirleme", mantik="K4c görsel ipucu", **V("V02")))
S.append(Q("O", ["görselli", "metin", "neden"], "resim", R + "<b>Konuşma konusunun çarkla belirlenmesinin amacı en çok hangisidir?</b>",
  ["Öğrencinin beklemediği bir konuda anında düşünüp konuşabilmesini sağlamak", "Öğrencinin konuşmasını evde uzun uzun hazırlamasını sağlamak", "Konuşmanın yazılı olarak yapılmasını sağlamak", "Sınıfta yalnızca öğretmenin konuşmasını sağlamak"], "A", "Hazırlıksız konuşma anlık iletişim durumlarında esneklik kazandırır.", "Çarkın nerede duracağı önceden bilinmez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hazırlıklı konuşmadır.", "C": "Karıştırılan kavram: yazma becerisidir.", "D": "Ters ilişki: öğrenci konuşur."}, beceri="amaç belirleme", mantik="K6 neden", **V("V02")))
S.append(Q("O", ["görselli", "metin", "uygulama"], "resim", R + "Parkta bir muhabir Defne'ye \"Parkınızda en çok neyi değiştirmek isterdin?\" diye soruyor.\n\n<b>Defne'nin bu beklenmedik soruya vereceği en uygun cevap hangisidir?</b>",
  ["\"Parkımızda çok az oyun alanı var; bence küçük çocuklar için bir kaydırak ve salıncak eklenmeli, böylece daha çok çocuk burada vakit geçirebilir.\"", "\"Bilmiyorum.\"", "\"Bunu annem bilir, ona sorun.\"", "\"Parklar, parklar... çok güzel, yani işte.\""], "A", "Hazırlıksız konuşmada görüş açıkça söylenir ve gerekçelendirilir.", "A, görüş, öneri ve gerekçe içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: cevap verilmemiştir.", "C": "Ters ilişki: konuşmadan kaçmaktır.", "D": "Eksik adım: düşünce düzenlenmemiştir."}, beceri="anlık cevap", mantik="K7 uygulama", **V("V03")))
S.append(Q("K", ["görselli", "metin", "sembol"], "resim", R + "<b>Resimde Defne'nin başının üstündeki ampul neyi anlatmaktadır?</b>",
  ["Defne'nin soruya kısa sürede bir fikir bulduğunu", "Parkın akşam ışıklandırıldığını", "Defne'nin soruyu anlamadığını", "Muhabirin Defne'ye kızdığını"], "A", "Ampul, aklına bir fikir gelmesini simgeler.", "Ampul Defne'nin başının üstündedir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: gerçek lamba değildir.", "C": "Ters ilişki: ampul fikir bulmayı gösterir.", "D": "Doğru ama ilgisiz: resimde ipucu yoktur."}, beceri="görsel sembol", mantik="K4 çıkarım", **V("V03")))
S.append(Q("O", ["görselli", "metin", "süreç"], "resim", R + "1. resimde nine Ali'ye beklenmedik bir soru soruyor; 2. resimde Ali cevap veriyor.\n\n<b>Ali'nin iki resim arasında yaptığı en doğru davranış hangisidir?</b>",
  ["Kısa bir süre düşünüp söyleyeceklerini zihninde sıraladı.", "Soruyu duymazdan gelip odadan çıktı.", "Ninesinden soruyu yazılı olarak vermesini istedi.", "Cevabı ertesi güne erteledi."], "A", "Hazırlıksız konuşmada kısa bir düşünme anı konuşmayı düzenler.", "2. resimdeki ampul Ali'nin kısa sürede fikir bulduğunu gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: iletişim kesilmiştir.", "C": "Karıştırılan kavram: yazılı iletişimdir.", "D": "Ters ilişki: konuşma anlıktır."}, beceri="kısa düşünme", mantik="K7b süreç", **V("V04")))
S.append(Q("Z", ["görselli", "metin", "uygun cevap"], "resim", R + "Nine, Ali'ye ev resmini gösterip \"Yeni evinize alıştın mı?\" diye soruyor.\n\n<b>Ali'nin cevaplarından hangisi hazırlıksız konuşmada beklenen özellikleri en iyi taşır?</b>",
  ["\"Evet nineciğim, ilk günler biraz yabancılık çektim; ama odamı kendim düzenleyince alıştım. En çok da balkondan görünen parkı seviyorum.\"", "\"Evet.\"", "\"Bilmem, sonra konuşalım.\"", "\"Evler tuğla, çimento ve demirden yapılır.\""], "A", "Hazırlıksız konuşmada cevap soruyla ilgili, açık ve ayrıntılı olmalıdır.", "A, soruya doğrudan cevap verir ve duygu ile ayrıntı ekler.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ayrıntı yoktur.", "C": "Ters ilişki: konuşmadan kaçmaktır.", "D": "Doğru ama ilgisiz: soruyla ilgisi yoktur."}, beceri="soruya uygun cevap", mantik="K13 içerik üretme", **V("V04")))
S.append(Q("K", ["görselli", "şema", "plan"], "resim", R + "Emre, hazırlıksız konuşmaya başlamadan önce zihninde üç bölümlük kısa bir plan yaptı.\n\n<b>Düşünce balonundaki üç kutunun sırasıyla gösterdiği bölümler hangisidir?</b>",
  ["Giriş - gelişme - sonuç", "Sonuç - giriş - gelişme", "Gelişme - sonuç - giriş", "Sonuç - gelişme - giriş"], "A", "Kısa konuşmalar da giriş, gelişme ve sonuç düzeninde yapılır.", "Oklar soldan sağa ilerler: ilk kutu giriş, son kutu sonuçtur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıra bozulmuştur.", "C": "Ters ilişki: sıra bozulmuştur.", "D": "Ters ilişki: sıra tersine çevrilmiştir."}, beceri="zihinsel plan", mantik="K12b şema", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "metin", "yerleştirme"], "resim", R + "Emre'nin konusu \"Teneffüste oynadığım oyun\"dur. Kırmızı kutuya bir cümle yerleştirecek.\n\n<b>Kırmızı kutuya en uygun cümle hangisidir?</b>",
  ["\"Bu oyun bana arkadaşlarımla birlikte hareket etmenin ne kadar eğlenceli olduğunu öğretti.\"", "\"Size teneffüste oynadığım oyunu anlatacağım.\"", "\"Oyunda önce iki takıma ayrılıyoruz, sonra ebe seçiyoruz.\"", "\"Merhaba arkadaşlar, adım Emre.\""], "A", "Sonuç bölümü konuşmayı bir yargı ya da duyguyla bağlar.", "Kırmızı kutu son kutudur, yani sonuçtur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriş cümlesidir.", "C": "Karıştırılan kavram: gelişme cümlesidir.", "D": "Karıştırılan kavram: selamlamadır."}, beceri="bölüm cümlesi", mantik="K8 bölüm", **V("V05")))
S.append(Q("K", ["görselli", "metin", "betimleme"], "resim", R + "Elif, tahtadaki fotoğraf hakkında hazırlıksız konuşuyor.\n\n<b>Elif'in fotoğrafa dayanarak söyleyebileceği en uygun cümle hangisidir?</b>",
  ["\"Karlı bir bahçede turuncu bir kedi oturmuş; belki de sıcak bir yuva arıyordur.\"", "\"Yazın denizde yüzen bir köpek görüyoruz.\"", "\"Kediler genellikle balık sever.\"", "\"Bu fotoğrafı ben çekmedim.\""], "A", "Resimden konuşmada önce görülen anlatılır, sonra yorum eklenir.", "Fotoğrafta karlı bahçe ve turuncu kedi vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: resimle çelişir.", "C": "Doğru ama ilgisiz: resme dayanmaz.", "D": "Doğru ama ilgisiz: içerik yoktur."}, beceri="resimden konuşma", mantik="K4b ipucu", **V("V06")))
S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Elif'in bu konuşma sırasında yapması <u>uygun olmayan</u> davranış hangisidir?</b>",
  ["Fotoğraftaki kediyle ilgisi olmayan bir futbol maçını uzun uzun anlatmak", "Fotoğrafı göstererek dinleyicilerle göz teması kurmak", "Kedinin karda üşüyüp üşümediğine dair tahminini söylemek", "Konuşmasını kısa bir dilekle bitirmek"], "A", "Hazırlıksız konuşmada çıkış noktasından uzaklaşılmamalıdır.", "Futbol maçı fotoğrafla ilgisizdir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="konu dışına çıkmama", mantik="K3 olumsuz", **V("V06")))
S.append(Q("O", ["görselli", "metin", "iletişim"], "resim", R + "Komşu nine telefonda Zeynep'e \"Annen evde mi kızım?\" diye soruyor; annesi markete gitmiştir.\n\n<b>Zeynep'in vereceği en uygun cevap hangisidir?</b>",
  ["\"Merhaba Ayşe Teyze, annem markete gitti; gelince sizi aramasını söyleyeyim mi?\"", "\"Yok.\"", "\"Kimsiniz, neden soruyorsunuz?\"", "\"Annem her sabah yedide kalkar.\""], "A", "Telefonda hazırlıksız konuşmada nazik, açık ve soruya uygun cevap verilir.", "A, selamlar, bilgiyi verir ve yardım önerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: nezaket ve bilgi eksiktir.", "C": "Ters ilişki: kaba bir tepkidir.", "D": "Doğru ama ilgisiz: soruyla ilgisi yoktur."}, beceri="telefonda konuşma", mantik="K9 nezaket", **V("V07")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok çekilen kart konusu hangisidir?</b>",
  ["Oyunlar", "Hayvanlar", "Spor", "Uzay"], "A", "En uzun sütun en çok değeri gösterir.", "Oyunlar 9 ile en uzundur.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 6'dır.", "C": "Grafik okuma hatası: 5'tir.", "D": "Ters ilişki: en az çekilendir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Oyunlar konusunu çekenler, uzay konusunu çekenlerden kaç kişi fazladır?</b>",
  ["5", "4", "3", "6"], "A", "İki sütunun farkı alınır.", "9 - 4 = 5", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: oyunlar ile spor farkıdır.", "C": "Karıştırılan kavram: oyunlar ile hayvanlar farkıdır.", "D": "Karıştırılan kavram: uzay sayısına 2 eklenmiştir."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Öğrencilerin yarısından fazlası oyunlar ya da hayvanlar konusunu çekmiştir.\nII. Spor konusunu çekenler, uzay konusunu çekenlerden 1 kişi fazladır.\nIII. Hayvanlar konusunu çekenler, oyunlar konusunu çekenlerin yarısıdır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "9 + 6 = 15 > 12 (I doğru). 5 - 4 = 1 (II doğru). 9'un yarısı 4,5'tir; 6 değildir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Okul gezisinde bir müze görevlisi beklenmedik bir anda Arda'ya \"Bugün en çok neyi merak ettin?\" diye soruyor.\n\n<b>Arda'nın davranışlarından hangisi hazırlıksız konuşmanın gerekleriyle en uyumludur?</b>",
  ["Birkaç saniye düşünüp önce merak ettiği eseri söylemek, ardından neden merak ettiğini bir örnekle açıklamak ve sözünü kısa bir soruyla bitirmek", "Görevliden kendisine bir gün süre vermesini isteyip cevabı ertesi gün yazılı olarak getirmek", "Merak ettiği şeyi söylemek yerine arkadaşlarının ne düşündüğünü sırayla anlatmak", "Soruyla ilgisi olmayan bir konudan uzun uzun söz edip görevlinin sorusunu cevapsız bırakmak"], "A", "Hazırlıksız konuşmada kısa düşünülür; görüş açık söylenir ve gerekçelendirilir.", "A, kısa plan, açık görüş ve gerekçe içerir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuşma anlıktır.", "C": "Doğru ama ilgisiz: kendi görüşü yoktur.", "D": "Ters ilişki: konu dışına çıkılmıştır."}, beceri="anlık konuşma davranışı", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci hazırlıksız konuşma etkinliğinde şöyle davrandı:\n\nEge: Konusunu duyunca birkaç saniye düşünüp konuşmaya başladı.\nNil: Konuşurken konudan uzaklaşmamaya dikkat etti.\nBerk: Konuyu beğenmediği için hiç konuşmadan yerine oturdu.\nAda: Arkadaşlarının sorularını dinleyip kısa cevaplar verdi.\n\n<b>Hangi öğrencinin davranışı hazırlıksız konuşmaya <u>uygun değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Hazırlıksız konuşmada beklenmedik konuya da açık fikirli yaklaşılır.", "Berk konuşmaktan kaçmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="uygunsuz davranış", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Selin şöyle diyor: \"Hazırlıksız konuşmada düşünmeye hiç gerek yok, aklıma ilk gelen sözleri sırasız söylerim.\"\n\n<b>Selin'in düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Hazırlıksız konuşmada kısa bir an düşünüp söyleyeceklerimi zihnimde sıralarım.\"", "\"Hazırlıksız konuşmadan önce birkaç gün hazırlanırım.\"", "\"Hazırlıksız konuşmada yalnızca ezberlediğim sözleri söylerim.\"", "\"Hazırlıksız konuşmada hiç konuşmam.\""], "A", "Hazırlıksız konuşmada da kısa bir zihinsel plan yapılır.", "A, anlık düşünme ve sıralamayı anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hazırlıklı konuşmadır.", "C": "Karıştırılan kavram: ezber konuşmadır.", "D": "Ters ilişki: konuşma yoktur."}, beceri="kısa zihinsel plan", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Hazırlıksız konuşmada konu, konuşmadan hemen önce öğrenilir.\nII. Hazırlıksız konuşmada da giriş, gelişme ve sonuç düzenine dikkat edilir.\nIII. Hazırlıksız konuşmada konudan uzaklaşmak konuşmayı güçlendirir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Hazırlıksız konuşma anlık ama düzenlidir.", "I ve II doğrudur; konudan uzaklaşmak konuşmayı zayıflatır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="hazırlıksız konuşma bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
O = []
O.append(M("K", "resim", R + "Resimde Zeynep, öğretmenin destesinden roket resimli kartı çekmiş; masada bir kum saati duruyor.",
  [("a", "Zeynep'in konuşmasının neden hazırlıksız konuşma olduğunu iki ipucuyla açıklayınız.", "Konu karttan o an çıkmıştır; kum saati kısa süre verildiğini gösterir.", 6),
   ("b", "Zeynep'in kartla ilgili konuşmasına uygun bir giriş cümlesi yazınız.", "Örnek: Kartımda bir roket var; size uzaya gitseydim neler yapacağımı anlatacağım.", 6)],
  "a ve b doğru: 12 puan.", "a'da her ipucu 3; b 6 puan.", "Tür açıklanamamış.", **W("V01")))
O.append(M("O", "resim", R + "Resimde parkta bir muhabir Defne'ye mikrofon uzatıyor ve \"Okulunuzda bir gün her şey sizin elinizde olsa ne yapardınız?\" diye soruyor.",
  [("a", "Defne'nin bu soruya vereceği cevabın kısa planını giriş, gelişme ve sonuç olarak yazınız.", "Giriş: görüşünü söyler · Gelişme: yapacaklarını örnekle açıklar · Sonuç: dileğini söyler.", 6),
   ("b", "Bu cevabın ilk iki cümlesini yazınız.", "Örnek: Okulda bir gün her şey benim elimde olsa önce bahçeye bir kitap köşesi kurardım. Çünkü teneffüste kitap okumayı çok severim.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bölüm 2; b'de her cümle 3 puan.", "Plan kurulamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az çekilen kart konusunu sayılarıyla yazınız.", "En çok: oyunlar (9) · En az: uzay (4)", 6),
   ("b", "Uzay kartını çeken bir arkadaşınıza konuşmaya başlamadan önce yapması gereken iki şeyi öneriniz.", "Kısa bir an düşünmek; söyleyeceklerini giriş-gelişme-sonuç olarak zihninde sıralamak; konudan uzaklaşmamaya karar vermek (herhangi ikisi)", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her öneri 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resimde komşu nine telefonda Zeynep'e soru soruyor.",
  [("a", "Nine \"Akşam bize gelmek ister misin?\" diye sorduğunda Zeynep'in verebileceği nazik ve açık bir cevap yazınız.", "Örnek: Çok teşekkür ederim Ayşe Teyze; annemden izin alıp size haber vereyim.", 6),
   ("b", "Telefonda hazırlıksız konuşurken dikkat edilmesi gereken iki kural yazınız.", "Selamlaşmak; soruya açık cevap vermek; nazik bir dil kullanmak; konuşmayı uygun biçimde bitirmek (herhangi ikisi)", 5)],
  "a ve b doğru: 11 puan.", "a 6; b'de birinci kural 3, ikinci kural 2 puan.", "Cevap kurulamamış.", **W("V07")))
O.append(M("Z", "metin", "Öğretmeniniz sınıfta konu çarkını çevirdi ve ok \"Bir günlüğüne öğretmen olsaydım\" konusunda durdu. Bu konuda iki dakikalık hazırlıksız bir konuşma yapacağınızı düşününüz. Konuşmanızın metnini en az 7 cümleyle yazınız. Önce konuşmanızın kısa planını (giriş, gelişme, sonuç) üç madde hâlinde yazınız. Ardından konuyu açıkça ortaya koyan bir giriş cümlesiyle başlayınız; gelişmede en az iki düşüncenizi örnekle açıklayınız; sonuçta duygunuzu ya da dileğinizi belirtiniz. Konudan uzaklaşmayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç maddelik plan 9; konuyu açan giriş 8; iki düşünce 12; örnekler 8; duygu/dilek içeren sonuç 6; konudan sapmama 4; en az 7 cümle 3; yazım-noktalama 3.", "Yazı yazılmamış.",
  puan=53, beklenen="Kısa üç maddelik plan; konuyu açan bir giriş; örneklerle açıklanmış en az iki düşünce; duygu ya da dilekle biten, konudan sapmayan, en az 7 cümlelik konuşma metni.", cevap_mm=130))
bitir(5, K, MET, H, "T5_K7", "Hazırlıksız Konuşma", S, O, kok)
