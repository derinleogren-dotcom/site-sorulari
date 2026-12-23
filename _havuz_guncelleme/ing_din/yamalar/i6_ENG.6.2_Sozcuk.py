# İngilizce 6 · ENG.6.2_Sozcuk
def R(h, cd, ilke, veri, sonuc, **k): return dict(karar="onar", celdiriciler=dict(zip([x for x in "ABCD" if x != h], cd)), ilke=ilke, veri=veri, sonuc=sonuc, **k)
def RS(s, ilke, veri, sonuc, **k): return dict(karar="onar", **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def N(kg, alan, neden, kok, s, ilke, veri, sonuc, **k):
    assert "g" in k or "gorsel" in k, kok[:40]
    k.setdefault("uyaran", "metin")
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def P(kg, *parts, **k): return dict(karar="onar", kurgu=kg, parts=list(parts), **k)
def ON(kg, alan, neden, kok, *parts, **k):
    assert "g" in k or "gorsel" in k, kok[:40]
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, parts=list(parts), **k)
BT = []; BO = []
T = {
1: N("KG3", "çekmecedeki defter", "Tek nesne-sözcük eşlemesi; laboratuvar sözcükleri bu temanın listesinde yok",
  "Defne writes in it every evening. She writes the date first, and then she writes about her day and her feelings. She keeps it in her drawer because it is only for her.\n\n**What does Defne write in?**",
  sec("D", "a diary", [
    ("a dictionary", "'Di-' ile başlayan benzer sözcüğü seçer; sözlükte sözcük anlamları bulunur."),
    ("a worksheet", "'Writes' eylemine bakar; çalışma kâğıdı öğretmene ve derse aittir."),
    ("a timetable", "'Date' sözcüğünü ders saatleriyle bağdaştırır; programda duygular yazılmaz.")]),
  "Sözcüğün anlamı, metindeki bütün ipuçları birlikte kullanılarak bulunur.", "Her akşam, tarih, gün ve duygular, yalnız kendisi için.", "Bu özellikler günlüğü (diary) anlatır.", gorsel=None),
2: R("C", ["'Fifteen' ile 'fifty' yazımlarını karıştırır; bu sayı 450'dir.", "Yüzler basamağını atlar; 415'i 41 gibi okur.", "Onlar basamağındaki 1'i görmez; bu sayı 405'tir."],
  "Üç basamaklı sayı 'yüzler + hundred + and + kalan' biçiminde söylenir.", "storybooks: 415 → 400 + 15.", "415, four hundred and fifteen diye yazılır."),
3: R("B", ["Sayıyı doğru okur; tarihte sayma sayısı değil sıra sayısı gerekir.", "Takvimde kitap kulübünün işaretli olduğu 12. günü okur.", "Onlar basamağını yazar, birler basamağındaki 2'yi atlar."],
  "Birleşik sıra sayısında yalnız son bölüm sıra ekini alır: two → second.", "Takvim: 22 – Ece's birthday; 12 – Book club; 24 – Teachers' Day.", "Tarih the twenty-second of November'dır."),
4: R("B", ["Resim sehpasını deney aracı sanır; I. resimde öğrenci resim yapıyor.", "Okuma etkinliğini Science dersi sanır; III. resimde kitap vardır.", "Sahnedeki etkinliği seçer; IV. resimde gitar vardır."],
  "'Do an experiment' laboratuvarda, araçlarla yapılan bir denemedir.", "I sehpa, II laboratuvar tezgâhı ve kap, III kitaplık, IV gitar.", "Deney yapılan resim II'dir."),
5: R("A", ["Kapı ya da kitap için kullanılan fiili seçer; el 'close' ile kullanılmaz.", "'Close' ile karşıt olan 'open' fiilini dener; söz isterken el açılmaz, kaldırılır.", "'Your hand' ifadesini ödünç alınan eşya gibi okur."],
  "Bazı fiiller belirli adlarla birlikte kullanılır: raise your hand.", "'… your hand before you speak' konuşmadan önce söz istemeyi anlatır.", "Boşluğa 'Raise' gelir."),
6: N("KG4", "evde bir öğleden sonra", "Kategori dışı sözcük tek bakışta görülüyor (breakfast); 7 ile aynı iş",
  "Mina looks at her family and friends in the study room and writes four sentences. In one of them, the verb in [ ] is wrong.\n\n**Which sentence has the wrong verb?**",
  sec("B", "sentence 2", [
    ("sentence 1", "'Focus on' ifadesini bilmez; dikkatini veren kişi zili duymayabilir."),
    ("sentence 3", "'Mark' fiilinin yanıt denetlemek anlamını bilmez; kırmızı kalem ve test ipucudur."),
    ("sentence 4", "'Share' fiilini yanlış sanır; tek sözlüğü iki kişi kullanıyor.")]),
  "Fiilin anlamı, cümledeki öteki ipuçlarıyla uyuşmalıdır.", "2. cümle: tired, on the sofa, eyes closed → 'continue' (sürdürmek) değil 'rest' (dinlenmek).", "Yanlış fiil 2. cümlededir; doğrusu 'resting' olur.",
  uyaran="belge", gorsel_islev="Denetlenecek dört cümle yalnız sayfadadır.",
  g=lambda y: F.belge(y, "In the study room", "1.  Mert is [focusing] on his homework, so he doesn't hear the door.\n2.  Naz is tired. She is [continuing] on the sofa with her eyes closed.\n3.  Can is [marking] his test answers with a red pencil.\n4.  Ece and Ali are [sharing] a dictionary.", ust="Mina's page", renk="#B5527A", boy=40)),
7: R("A", ["Sabah hazırlığını ders çalışma düzeni sanır; bunlar kişisel bakım işleridir.", "Düzenli yapılan her işi 'study' sayar; bu grup spordur.", "Okulda da yapıldığına bakar; bu grup yeme içmeyle ilgilidir."],
  "Bir grubun adı, içindeki bütün ifadelerin ortak özelliğini anlatmalıdır.", "revise notes, do homework, check answers: üçü de ders çalışırken yapılır.", "Çalışma düzenini gösteren grup A'dır."),
8: R("A", ["En uzun çubuğu seçer; A okulunda 480 öğrenci vardır.", "'Three hundred' yerine iki yüzlü çubuğu okur; B okulu 240'tır.", "'Sixty' bölümünü yüz altmış gibi düşünür; D okulu 120'dir."],
  "Yazıyla verilen sayı rakama çevrilir, sonra grafikte aynı değer aranır.", "three hundred and sixty = 360; 300 ile 400 arasındaki tek çubuk C.", "360 öğrencili okul C'dir."),
9: R("B", ["Ayşe'nin önündeki kişileri sayar, Ayşe'yi saymayı unutur.", "Sıradaki toplam öğrenci sayısını Ayşe'nin yeri sanır.", "Kapıya değil sağa göre düşünüp yanlış uçtan saymaya başlar."],
  "Yer, sayımın başladığı uçtan kişinin kendisi de sayılarak bulunur.", "Soldan: Kerem, Ece, Can, Ali, Ayşe, Yusuf.", "Ayşe soldan beşinci (fifth) sıradadır.",
  kok="Six students are waiting in a line in the classroom. Ms Kaya counts them from the left.\n\n**What is Ayşe's place in the line from the left?**"),
10: R("A", ["Yazılışı benzeyen 'diary' sözcüğünü seçer; günlükte kişinin günü anlatılır.", "Okulda her gün bakılan bir liste düşünür; program ders saatlerini verir.", "İçinde sözcükler olan her kâğıdı düşünür; tanım bir kitabı anlatıyor."],
  "Tanımda önce türü (book), sonra ayırt edici özelliği (meanings of words) aranır.", "'A book that gives the meanings of words.'", "Bu tanım sözlüğü (dictionary) anlatır."),
11: R("D", ["I'i doğrular, öteki iki resmi denetlemeden bırakır.", "3. resimdeki öğrencinin sınıfa konuştuğunu fark etmez.", "1. resimdeki kalem ve kâğıdın not almayı gösterdiğini kaçırır."],
  "Her ifade, resimdeki kişi sayısı ve yapılan işle karşılaştırılır.", "1: tek öğrenci yazıyor; 2: iki öğrenci masada; 3: öğrenci ayakta anlatıyor.", "Üç eşleştirme de doğrudur."),
12: N("KG3", "İngilizce okuma köşesi", "Yanıt resimden değil ezber eşlemeden bulunuyor; Okuma birimiyle aynı program çizelgesi",
  "There are three groups of books in the English corner of the library. Ms Kaya writes a sign for them. One word is missing:\n\n<i>\"The colour shows the ________ of the book. Look at it before you choose!\"</i>\n\n**Which word completes the sign?**",
  sec("D", "level", [
    ("topic", "Kitapların içeriğini düşünür; tabloda konu bilgisi yoktur."),
    ("method", "Öğrenme yolu anlamındaki sözcüğü seçer; renk bir çalışma yöntemi göstermez."),
    ("exercise", "Kitaplardaki alıştırmaları düşünür; renkler kitabın zorluğuna göre verilmiştir.")]),
  "Eksik sözcük, renkler değişirken değişen özelliğin adıdır.", "Yeşil: kolay, 200 sözcük → kırmızı: zor, 500 sözcük.", "Renk kitabın düzeyini (level) gösterir.",
  uyaran="tablo", gorsel_islev="Renklerin neyi gösterdiği yalnız tablodan çıkar.",
  g=lambda y: K8.tablo(y, "ENGLISH CORNER", ["Colour", "Words in the book", "Good for"], [["Green", "200", "students who start English"], ["Yellow", "350", "students who know some English"], ["Red", "500", "students who know a lot of words"]], ilk_gen=0.18, renk="yesil", H=600)),
13: RS(sec("C", "revise: to start a new topic", [("absent: not at school", "'Absent' ile 'present' sözcüklerini karıştırır; tanım doğrudur."), ("quiz: a short test in class", "'Quiz' sözcüğünü yalnız yarışma sanır; kısa sınav anlamı da vardır."), ("pair work: work for two students", "'Pair' ile 'group' sözcüklerini karıştırır; 'pair' iki kişidir.")]),
  "Tanımın doğru olması için sözcüğün gerçek anlamını vermesi gerekir.", "revise = öğrenilen konuyu yeniden çalışmak; 'start a new topic' bunun tersidir.", "Yanlış tanım 'revise' için yazılandır."),
14: RS(sec("B", "two hundred", [("one hundred and ninety", "125 + 75 işleminde birler basamağından gelen eldeyi unutur."), ("one hundred and twenty-five", "Yalnız albümdeki sayıyı okur; hediyeyi eklemez."), ("one hundred and fifty", "Hediyedeki 75'i iki kez toplar, albümdeki sayıyı kullanmaz.")]),
  "Mesajlardaki sayı sözcükleri rakama çevrilir, toplanır ve yeniden sözcükle söylenir.", "one hundred and twenty-five = 125; seventy-five = 75; 125 + 75 = 200.", "Ayşe'nin two hundred çıkartması olur."),
15: RS(sec("D", "Excuse me, what does this word mean?", [("Excuse me, how do I spell this word?", "Yazılışı sorar; sözcük metinde zaten yazılıdır."), ("Excuse me, which page is this word on?", "Sözcüğün yerini sorar; Kerem yerini biliyor."), ("Excuse me, can I read this word aloud?", "Okumak için izin ister; anlamı öğrenmeye yardım etmez.")]),
  "Sorulacak soru, öğrencinin eksik bilgisini istemelidir.", "Not: 'volcano = ???' eşitliğin karşısında anlam eksik.", "Anlam sormak için 'What does this word mean?' denir."),
16: N("KG8", "bebek uyurken çalışma", "Bağlamsız zıt anlam eşlemesi; öteki şıklar yalnız eş anlamlı",
  "Selin's baby brother is sleeping in her room, and her book is in the same room. Selin wants to read a text there without any noise. She also wants to find the new words easily tomorrow.\n\n**What does Selin do?**",
  sec("A", "She reads silently and marks the new words.", [
    ("She reads aloud and marks the new words.", "İkinci isteği karşılar; 'aloud' sesli demektir ve bebeği uyandırır."),
    ("She reads silently and counts the pages.", "Sessizliği sağlar; sayfa saymak yeni sözcükleri göstermez."),
    ("She reads aloud and repeats the new words.", "'New words' ifadesine bakar; iki eylem de ses çıkarır.")]),
  "Uygun davranış iki koşulu da sağlar: ses çıkarmamak ve sözcükleri belli etmek.", "without any noise → silently; find the new words easily → mark.", "Selin sessizce okur ve yeni sözcükleri işaretler.", gorsel=None),
17: N("KG5", "bilim sergisi kuyruğu", "3 ile aynı takvimden tarih okuma işi",
  "Many students are waiting in a line for the science show. Can is the seventeenth student in the line. Then two students in front of him leave the line and go back to their class.\n\n**What is Can's place in the line now?**",
  sec("C", "fifteenth", [
    ("sixteenth", "Ayrılanlardan yalnız birini hesaba katar; iki öğrenci gitmiştir."),
    ("seventeenth", "Değişikliği uygulamaz; önündekiler ayrılınca sırası ilerler."),
    ("nineteenth", "İkiyi çıkarmak yerine ekler; Can öne doğru ilerlemiştir.")]),
  "Öndeki kişiler ayrılınca sıra numarası ayrılan kişi sayısı kadar küçülür.", "seventeenth = 17.; 17 − 2 = 15.", "Can artık on beşinci (fifteenth) sıradadır.", gorsel=None),
18: N("KG14", "afiş yorumları", "Konuşma ve Dinleme birimlerindeki hastalık bağlamı yineleniyor; tek sözcükle çözülüyor",
  "In 6C, a <b>creative</b> student finds new and different ideas. Ms Kaya writes comments about four posters.\n\n**Which comment is about a creative student?**",
  sec("C", "Your clock has leaves for numbers. Nobody else has this idea!", [
    ("Your poster is on time, and you always bring your homework!", "Düzenli olmayı yaratıcılık sanır; yorumda yeni bir fikir yoktur."),
    ("Your letters are clear, and I can read every word easily!", "Okunaklı yazıyı yaratıcılık sanır; bu özellik düzenle ilgilidir."),
    ("Your poster has the same pictures as the ones in our book!", "Resim kullanılmasına bakar; aynı resimler yeni fikir sayılmaz.")]),
  "Tanımdaki özellik (yeni ve farklı fikir), yorumlardaki örneklerde aranır.", "'leaves for numbers', 'Nobody else has this idea' → yeni ve farklı.", "Yaratıcı öğrenciyi anlatan yorum C'dir.", gorsel=None),
19: RS(sec("D", "I revise my notes before the exam.", [("I revise my teeth before I go to bed.", "'Revise' yerine 'brush' gereken cümleyi doğru sanır."), ("I revise a book from the library.", "'Revise' yerine 'borrow' gereken cümleyi doğru sanır."), ("I revise my hand in the lesson.", "'Revise' yerine 'raise' gerekir; yazılışı benzeyen fiilleri karıştırır.")]),
  "'Revise' öğrenilmiş bir şeyi yeniden çalışmak demektir; nesnesi not ya da konu olur.", "revise + my notes; before the exam.", "Sözcüğü anlamına uygun kullanan cümle D'dir."),
20: N("KG7", "eşli okuma planı", "Laboratuvar araçları temanın sözcük listesinde yok; 1 ile aynı resim eşleme",
  "Ece and Mert are reading a story aloud together. The table shows who reads each page.\n\n**How do Ece and Mert read the story?**",
  sec("B", "in turns", [
    ("at the same time", "'Together' sözcüğüne bakar; her sayfanın karşısında tek ad vardır."),
    ("in silence", "Okumanın her zaman sessiz yapıldığını düşünür; 'aloud' sesli demektir."),
    ("in a group of four", "Sayfa sayısını kişi sayısı sanır; tabloda yalnız iki kişi var.")]),
  "İki kişinin bir işi birbiri ardına yapması 'in turns' ile anlatılır.", "Sayfa 101 Ece, 102 Mert, 103 Ece, 104 Mert.", "Ece ile Mert sırayla okuyor.",
  uyaran="tablo", gorsel_islev="Okuma sırası yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "The Night Train · reading plan", ["Page", "Reader"], [["101", "Ece"], ["102", "Mert"], ["103", "Ece"], ["104", "Mert"]], ilk_gen=0.4, renk="mavi", H=640)),
}
O = {
1: P("KG14",
  ("Write the names of objects 1–4.", "1 ruler, 2 calculator, 3 books, 4 pencil case", 4, (2, "Her doğru ad 1 puandır; iki nesneyi doğru yazan cevap 2 puan alır.")),
  ("Choose two of the objects. Write what you do with each one.", "I draw lines with a ruler. I put my pencils in my pencil case.", 2, (1, "Nesnelerden yalnız birinin kullanımını yazan cevap 1 puan alır."))),
2: P("KG7",
  ("Write 130, 275 and 490 in words.", "one hundred and thirty / two hundred and seventy-five / four hundred and ninety", 3, (2, "Her doğru sayı 1 puandır; \"and\" sözcüğünü unutan ama sayıları doğru yazan cevap 2 puan alır.")),
  ("Write 21st and 43rd in words.", "twenty-first / forty-third", 2, (1, "Yalnız birini doğru yazan ya da \"twenty-one, forty-three\" yazan cevap 1 puan alır.")),
  ("Ece writes \"twenty-oneth\" for 21st. Explain her mistake.", "Only the last part changes, and \"one\" changes to \"first\". The correct form is \"twenty-first\". (Türkçe açıklama kabul edilir.)", 2, (1, "Doğru biçimi yazıp kuralı açıklamayan cevap 1 puan alır."))),
3: P("KG2",
  ("Write the activities in pictures I–III.", "I do an experiment, II work in groups, III give a presentation", 3, (1, "Her doğru ifade 1 puandır; yalnız fiili (\"do, work, give\") yazan cevap toplam 1 puan alır.")),
  ("Write which activity helps you learn best and explain why.", "Working in groups helps me learn best because my friends explain the difficult parts.", 3, (1, "Etkinliği seçip neden yazmayan ya da yalnız \"it is fun\" diyen cevap 1 puan alır."))),
4: ON("KG14", "sınıf sözcük duvarı", "Kutudan sözcük yerleştirme açık uçlu soru türü değil; tek sözcüklük yanıtlar",
  "6A is making a word wall. This week, there are three new cards on it. Each student writes personal examples for the cards.",
  ("Write a sentence about one of your study habits. Use the word \"habit\" or \"regularly\".", "I review my notes regularly. / Reading before bed is a good habit of mine.", 2, (1, "Bir çalışma alışkanlığı yazıp kart sözcüğünü kullanmayan cevap 1 puan alır.")),
  ("Write a sentence about an effective method and explain why it is effective.", "Making word cards is an effective method because I remember the words quickly.", 3, (1, "Yöntemi yazıp neden etkili olduğunu açıklamayan cevap 1 puan alır.")),
  ("Write one classroom activity you do in turns. Explain what happens when students don't do it in turns.", "We speak in turns in group work. When all of us speak at the same time, nobody understands.", 3, (1, "Etkinliği yazıp sıraya uyulmadığında ne olduğunu açıklamayan cevap 1 puan alır.")),
  uyaran="belge", gorsel_islev="Üç sözcüğün anlamı yalnız duvar kartlarındadır.",
  g=lambda y: F.belge(y, "WORD WALL · 6A", "habit:  something you do regularly\neffective:  something that works well\nin turns:  one after another, not at the same time", renk="#3F7D5B", boy=44)),
5: P("KG7",
  ("Write each student's place in words.", "Kerem – first, Ece – second, Ayşe – third, Yusuf – fourth", 4, (2, "Her doğru yer 1 puandır; \"one, two, three, four\" yazan cevap 2 puan alır.")),
  ("The judge makes a mistake: Ayşe is faster than Ece. Write the new places of Ayşe and Ece, and explain why Kerem's place doesn't change.", "Ayşe is second, and Ece is third. Kerem is still the fastest, so he is first.", 3, (2, "Yeni yerleri doğru yazıp Kerem'in yerini açıklamayan cevap 2 puan alır."))),
}
