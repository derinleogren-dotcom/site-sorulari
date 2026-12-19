# 5. sınıf · Theme 1 School Life · Konuşma (S1–S6) · 20 test + 5 OYSS
D = "ENG.5.1_Konusma/"
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]

T("K8 Boşluk doldurma", "kolay", "S2",
  "Ali and Defne meet in the school garden on the first day of school.\n\n**Which sentence completes Defne's speech bubble?**",
  "Hi, Ali! I'm Defne. Nice to meet you.",
  [("Goodbye, Ali! See you.", "Tanışmada veda."), ("I'm fine, thanks.", "'How are you?' cevabı."), ("It's in the library.", "Yer bildirir.")],
  "Tanışma kalıbı: ad + 'Nice to meet you'.", "Ali: 'Hello! I'm Ali. What's your name?'", "Defne adını söyler ve tanışma ifadesi kullanır.",
  g=havuz(D + "ING5_T1S_G01.png", [balon(*B2[0], "Hello! I'm Ali. What's your name?"), balon(*B2[1], "______")]),
  cizim="Okul bahçesinde Ali ve Defne karşılıklı; iki balon.", uyaran="resim", beceri="tanışma")

T("K2 En uygun", "orta", "S1",
  "After the lesson, Can wants to ask his teacher, Ms. Yılmaz, a question about the school clubs.\n\n**Which question is the most polite and suitable for Can?**",
  "Excuse me, Ms. Yılmaz. When does the chess club meet?",
  [("Hey! Chess club when?", "Kaba ve eksik."), ("Where are you from, Ms. Yılmaz?", "Kulüp sorusu değil."), ("Open your books, please.", "Öğretmen yönergesi; öğrenci sorusu değil.")],
  "Konuşmaya hazırlıkta nazik kalıp (Excuse me) ve amaca uygun soru seçilir.", "Can öğretmene kulüp hakkında soru soruyor.", "İlk seçenek.",
  g=havuz(D + "ING5_T1S_G02.png"), cizim="Sınıfta öğretmen tahta önünde; Can soru soruyor.", uyaran="resim", beceri="soru sormaya hazırlık")

T("K6 Eşleştirme", "orta", "S3",
  "Zeynep is texting her friend about the chess club, but two messages on the phone screen are missing.\na) It's on Wednesday after lunch.\nb) Yes, I'd love to!\nc) I'm from Germany.\nd) Goodbye, Zeynep.\n\n**Which messages go in gaps (1) and (2) on the phone screen?**",
  "(1) b, (2) a",
  [("(1) a, (2) b", "Soruların sırasını karıştırma."), ("(1) b, (2) c", "Gün sorusuna ülke cevabı."), ("(1) d, (2) a", "Davete veda ile cevap.")],
  "Her boşluk kendinden önceki mesaja cevap olmalı.", "1: 'Do you want to join the chess club?' 2: 'When does it meet?'", "(1) b, (2) a.",
  g=havuz(D + "ING5_T1S_G03.png", [telefon(0.52, 0.04, 0.28, 0.92, ["sol", "sag", "sol", "sag"], ["Do you want to join the chess club?", "(1) ______", "Great! When does it meet?", "(2) ______"])]),
  cizim="Telefonlu Zeynep; 4 mesajlık sohbet.", uyaran="sohbet ekranı", beceri="soru-cevap")

T("K2 En uygun", "kolay", "S4",
  "Emre is a new student. He can't find the library, so he asks a teacher at the door.\n\n**Which answer fits the teacher's empty speech bubble?**",
  "It's over there, next to the canteen.",
  [("I'm from Türkiye.", "Yer sorusuna ülke cevabı."), ("Yes, I am.", "Wh- sorusuna evet."), ("It's eight o'clock.", "Saat bildirir.")],
  "Yer sorusuna yer bildiren cümleyle cevap verilir.", "Emre: 'Excuse me, where is the library?'", "Yer tarifi.",
  g=havuz(D + "ING5_T1S_G05.png", [balon(*B2[0], "______"), balon(*B2[1], "Excuse me, where is the library?")]),
  cizim="Okul kapısında yön gösteren öğretmen ve Emre.", uyaran="resim", beceri="yer sorma-tarif")

T("K9 D/Y dizisi", "orta", "S5",
  "Elif takes her little brother to the school library and tells him the rules.\n1. \"We can read books here.\"\n2. \"We can't use our phones here.\"\n3. \"We can shout here.\"\n4. \"We must be quiet here.\"\n\n**According to the picture of the library, which option shows True (T) and False (F) for Elif's sentences?**",
  "T – T – F – T",
  [("T – F – F – T", "Telefon yasağı işaretini görmeme."), ("T – T – T – T", "Bağırmanın yasak olduğunu atlama."), ("F – T – F – T", "Okumanın serbest olduğunu kaçırma.")],
  "Kütüphane kurallarını resimle birlikte değerlendir.", "Masada kitap okuyan çocuklar, duvarda telefon yasak işareti.", "T – T – F – T.",
  g=havuz(D + "ING5_T1S_G06.png"), cizim="Kütüphanede kitap okuyan Elif ve Can; duvarda telefon yasak işareti.", uyaran="resim", beceri="kuralları anlatma")

T("K6 Eşleştirme", "orta", "S5",
  "The class monitors check the school rules in four places (I–IV) and say these sentences.\n1. \"Well done! You can read here.\"\n2. \"Stop! You can't use your phone in class.\"\n3. \"OK, you can eat your sandwich here.\"\n4. \"No! Don't play ball in the classroom.\"\n\n**Which option matches the monitors' sentences with the pictures?**",
  "1 – II, 2 – I, 3 – III, 4 – IV",
  [("1 – II, 2 – IV, 3 – III, 4 – I", "Telefon ve top durumlarını karıştırma."), ("1 – III, 2 – I, 3 – II, 4 – IV", "Okuma ile yemeği karıştırma."), ("1 – I, 2 – II, 3 – III, 4 – IV", "Tik/çarpı işaretlerine bakmama.")],
  "Her sözü resimdeki durumla ve işaretle eşle.", "I sınıfta telefon ✗, II kütüphanede okuma ✓, III kantinde yemek ✓, IV sınıfta top ✗.", "1–II, 2–I, 3–III, 4–IV.",
  g=havuz(D + "ING5_T1S_G07.png", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel kural durumu, tik/çarpı.", uyaran="resim", beceri="kurala uygun söz")

T("K1 Öncüllü", "orta", "S6",
  "Defne is the class president. She is giving a short speech at the school ceremony on 29 October.\n\nI. Defne is speaking to the students.\nII. Defne is talking about a national day.\nIII. Defne is in the school canteen.\n\n**Which statements about Defne's speech are correct?**",
  "I and II",
  [("I only", "Balondaki bayram ifadesini kaçırma."), ("II and III", "Yeri kantin sanma."), ("I, II and III", "Yer bilgisini sınamama.")],
  "Resim ve balon birlikte yorumlanır.", "Sahnede Defne; bayrak dizileri; balonda 'Happy Republic Day!'", "I ve II.",
  g=havuz(D + "ING5_T1S_G08.png", [balon(0.6, 0.06, 0.34, 0.18, "Happy Republic Day, everyone!")]), cizim="Bayram töreni: sahnede konuşan Defne, bayrak dizileri.", uyaran="resim", beceri="tören konuşması")

T("K6 Eşleştirme", "kolay", "S6",
  "On the first day of school, three students (I–III) say how they feel.\na) \"I'm so happy! I love my new school.\"\nb) \"Wow! Is this our classroom? It's so big!\"\nc) \"I'm a bit sad. I miss my old friends.\"\n\n**Which option matches the students' faces with their sentences?**",
  "I – a, II – c, III – b",
  [("I – b, II – c, III – a", "Mutlu ve şaşkın yüzü karıştırma."), ("I – a, II – b, III – c", "Üzgün ve şaşkın yüzü karıştırma."), ("I – c, II – a, III – b", "Mutlu ve üzgün yüzü karıştırma.")],
  "Duygu cümlesini yüz ifadesiyle eşle.", "I Ali mutlu, II Elif üzgün, III Emre şaşkın.", "I–a, II–c, III–b.",
  g=havuz(D + "ING5_T1S_G09.png", [bant(3, 1, 0.14, ["I", "II", "III"])]), cizim="3 panel duygu: mutlu, üzgün, şaşkın.", uyaran="resim", beceri="duygu ifade etme")

T("K8 Boşluk doldurma", "orta", "S4",
  "Zeynep is interviewing the principal for the school newspaper.\n\n**Which question fits Zeynep's empty speech bubble?**",
  "How many clubs are there at our school?",
  [("How old are you?", "Kaba ve cevapla ilgisiz."), ("Where are you from?", "Cevap ülke değil."), ("What's your favourite colour?", "Cevapla ilgisiz.")],
  "Soru, verilen cevapla uyumlu olmalı.", "Principal: 'There are six clubs: music, chess, art, science, drama and football.'", "Sayı soran soru.",
  g=havuz(D + "ING5_T1S_G10.png", [balon(*B2[0], "______"), balon(*B2[1], "There are six clubs: music, chess, art, science, drama and football.")]),
  cizim="Kameralı Zeynep, müdüre soru soruyor; iki balon.", uyaran="resim", beceri="röportaj")

T("K10 Hata bulma", "orta", "S3", kt="olumsuz",
  kok="Elif is presenting her guitar to the class in a 'show and tell' activity.\n(I) \"This is my guitar. It's from my grandpa.\"\n(II) \"I play it every day after school.\"\n(III) \"I'm in the music club. We meet on Mondays.\"\n(IV) \"My favourite lesson is Maths because I like numbers.\"\n\n**Which sentence does <u>NOT</u> fit Elif's presentation?**",
  dogru="IV",
  celd=[("I", "Nesneyi tanıtır."), ("II", "Nesneyle ilgili alışkanlık."), ("III", "Müzik kulübüyle bağlantı.")],
  ilke="Sunumda konu bütünlüğü (gitar) korunur.", veri="Sunumun konusu gitar.", sonuc="IV konu dışı.",
  g=havuz(D + "ING5_T1S_G11.png", [balon(0.58, 0.05, 0.36, 0.18, "This is my guitar!")]), cizim="Tahta önünde gitarını gösteren Elif.", uyaran="resim", beceri="göster-anlat")

T("K8 Boşluk doldurma", "orta", "S4",
  "There is a club fair in the school garden. Ali loves thinking games, and he walks past the club tables.\n\n**Which sentence completes Ali's speech bubble?**",
  "I want to join the chess club. I love thinking games!",
  [("I want to join the music club. I can play the guitar.", "Ali'nin ilgisiyle uyumsuz."), ("I want to join the art club. I love painting.", "İlgisiyle uyumsuz."), ("I don't want to join any clubs.", "Durumla çelişir.")],
  "Tercih bildirirken ilgiyle uyumlu cümle seçilir.", "Masalar: gitar, satranç, resim; Ali düşünme oyunlarını seviyor.", "Satranç kulübü.",
  g=havuz(D + "ING5_T1S_G13.png", [balon(0.58, 0.04, 0.36, 0.18, "______")]), cizim="Kulüp fuarı: gitar, satranç, resim masaları; yürüyen Ali.", uyaran="resim", beceri="tercih bildirme")

T("K7 Sıralama", "orta", "S3",
  "Can spends a day with a new student. His photos (I–IV) and his words are mixed up.\n\n**Which is the correct order of Can's photos?**",
  "III – IV – II – I",
  [("III – II – IV – I", "Teneffüsü derse girmeden önceye koyma."), ("IV – III – II – I", "Selamı ikinci sıraya koyma."), ("III – IV – I – II", "Vedalaşmayı ortaya koyma.")],
  "Gün sırası: okul kapısında tanışma → sınıfı gösterme → teneffüste kantin → veda.", "I veda, II kantinde sohbet, III kapıda ilk selam, IV sınıfı gösterme.", "III – IV – II – I.",
  g=havuz(D + "ING5_T1S_G14.png", [balon(0.766, 0.035, 0.09, 0.14, "Come in!"), bant(4, 1, 0.14, ["I: \"Bye! See you tomorrow!\"", "II: \"Do you like the cakes here?\"", "III: \"Hi! I'm Can. Are you new?\"", "IV: \"This is our classroom.\""])]), cizim="4 panel karışık tanışma.", uyaran="resim", beceri="diyalog sırası")

T("K13 Görüş değerlendirme", "zor", "S6", kt="görüş",
  kok="Defne is telling her grandma about the 23 April show at school.\n<i>Defne:</i> We sing songs and dance in the show. Children from Japan and Italy are our guests. I'm very excited!\nFour students commented.\n<i>Ece:</i> Defne is sharing her feelings.\n<i>Kerem:</i> Defne is talking about a national day.\n<i>Yusuf:</i> Defne is giving rules for the library.\n<i>Ayşe:</i> Defne is telling her grandma about guests from other countries.\n\n**Which students' comments about Defne's talk are correct?**",
  dogru="Ece, Kerem and Ayşe",
  celd=[("Ece and Kerem", "Misafir bilgisini kaçırma."), ("Kerem, Yusuf and Ayşe", "Konuşmada kural yok."), ("Yusuf and Ayşe", "Duygu ifadesini görmeme.")],
  ilke="Her yorumu konuşmayla karşılaştır.", veri="duygu (excited), bayram (23 April), misafirler (Japan, Italy).", sonuc="Ece, Kerem, Ayşe.",
  g=havuz(D + "ING5_T1S_G15.png"), cizim="Evde ninesine bayram gösterisini anlatan Defne.", uyaran="resim", beceri="deneyimi anlatma")

T("K3 Olumsuz kök", "kolay", "S1", kt="olumsuz",
  kok="Can is going to introduce himself to his new class. He writes notes on a card before his talk, but one note is not about introducing himself.\n\n**Which of Can's notes should he <u>NOT</u> use in his introduction?**",
  dogru="the note about his new shoes",
  celd=[("the note about his name and class", "Tanıtımın temel bilgisi."), ("the note about his city", "Tanıtımda kullanılır."), ("the note about his club", "Okul hayatıyla ilgili uygun bilgi.")],
  ilke="Konuşmaya hazırlıkta konuya uygun bilgiler seçilir.", veri="Kart: Can Demir, 5/A; İzmir; science club; new shoes – 900 TL.", sonuc="Ayakkabı fiyatı tanıtıma uygun değil.",
  g=V.pano("MY TALK · NOTES", [("can_on_duz", "Name and class: Can Demir, 5/A"), ("kure", "City: İzmir"), ("mikroskop", "Club: the science club"), ("spor_ayakkabi", "New shoes: 900 TL")], mantar=False, renk=V.TURUNCU, punto=46),
  cizim="Can'ın konuşma notları kartı: ad-sınıf, şehir, kulüp, yeni ayakkabı fiyatı.", uyaran="belge", beceri="konuşmaya hazırlık")

T("K5 Çok sütunlu", "zor", "S2",
  "Students practise speaking with role cards in the English club.\nModel: \"Hi, I'm ___. I'm from ___. I'm in the ___ club.\"\nCan's card: Can · İzmir · science club\nDefne's card: Defne · Ankara · drama club\n\n**Which option uses the model and the role cards correctly?**",
  ["Hi, I'm Can. I'm from İzmir. I'm in the science club.", "Hi, I'm Defne. I'm from Ankara. I'm in the drama club."],
  [(["Hi, I'm Can. I'm from İzmir. I'm in the science club.", "Hi, I'm Defne. I'm from İzmir. I'm in the drama club."], "Defne'nin şehrini karıştırma."),
   (["Hi, I'm Can. I'm from Ankara. I'm in the drama club.", "Hi, I'm Defne. I'm from İzmir. I'm in the science club."], "Kartları değiştirme."),
   (["Hi, I'm Can. I from İzmir. I'm in the science club.", "Hi, I'm Defne. I'm from Ankara. I'm in the drama club."], "'I from' hatası.")],
  "Modeli karttaki bilgilerle doğru doldur.", "Kartlar.", "İlk seçenek.",
  sutun=["Can", "Defne"], uyaran="rol kartı", beceri="modeli kullanma")

T("K2 En uygun (grafik)", "zor", "S5", grafik=True,
  kok="Kerem is giving a short talk at the 23 April festival. His chart shows the countries of the guest students.\n\n**Which sentence can Kerem say about his chart?**",
  dogru="Most guests are from Germany, and the fewest guests are from Japan.",
  celd=[("Most guests are from Italy, and the fewest guests are from Japan.", "En yüksek sütunu yanlış okuma."),
        ("Most guests are from Germany, and the fewest guests are from England.", "En düşük sütunu yanlış okuma."),
        ("There are more guests from Japan than from Italy.", "2 < 5.")],
  ilke="Grafikteki bilgiyi konuşma cümlesine aktar.", veri="Germany 8, Italy 5, England 4, Japan 2.", sonuc="İlk seçenek.",
  g=cubuk([8, 5, 4, 2], ["kure", "kure", "kure", "kure"], ["Germany", "Italy", "England", "Japan"], 12, 6),
  cizim="Sütun grafiği: Almanya 8, İtalya 5, İngiltere 4, Japonya 2.", uyaran="grafik", beceri="bilgiyi aktarma")

T("K2 En uygun", "zor", "S6", uzun=True,
  kok="At the end of the first club meeting, your teacher asks: \"How do you feel about our new school club? Tell us.\"\n\n**Which answer shares your feelings and gives a reason?**",
  dogru="I feel really happy in the drama club because I can act and make new friends every week.",
  celd=[("The drama club is on Fridays, and it is in Room 8 next to the library.", "Yalnız bilgi; duygu yok."),
        ("I'm from Türkiye, and I'm eleven years old. My class is 5/A.", "Soruyla ilgisiz."),
        ("Don't run in the corridor, and don't use your phone in the drama club.", "Kural; duygu yok.")],
  ilke="Duygu + gerekçe içeren cevap seçilir.", veri="Soru duygu soruyor.", sonuc="İlk seçenek.", uyaran="durum", beceri="duygu ve gerekçe")

T("Tip3k Karar", "orta", "S4",
  "Yusuf wants to join a club, and the club days are on the board. Yusuf says: \"I'm busy on Mondays and Thursdays. I like sports.\"\n\n**According to the club days on the board, which club can you suggest to Yusuf?**",
  "the football club on Friday",
  [("the music club on Monday", "Pazartesi meşgul; spor değil."), ("the art club on Thursday", "Perşembe meşgul."), ("the chess club on Wednesday", "Spor değil.")],
  "Öneri, gün ve ilgi şartına uymalı.", "music Mon, chess Wed, art Thu, football Fri.", "Futbol, Cuma.",
  g=ikon_satiri(["gitar", "satranc", "boya_paleti", "futbol_topu"], ["Monday", "Wednesday", "Thursday", "Friday"]), cizim="4 kulüp ikonu ve günleri.", uyaran="resim", beceri="öneride bulunma")

T("Görsel seçenek", "kolay", "S2",
  "In the English club, each student takes a role card and says a sentence.\n\"Hi! I'm Ece. I love playing the guitar. I'm in the music club.\"\n\n**Which role card does Ece have?**",
  "II",
  [("I", "Farklı kişi/ilgi."), ("III", "Farklı kişi/ilgi."), ("IV", "Farklı kişi/ilgi.")],
  "Cümledeki ilgi alanını kart ikonlarıyla eşle.", "Kart II: kız portresi ve gitar.", "II.",
  g=panel([dict(nesneler=[("ali_on_duz", 0.5, 0.95, 0.75), ("futbol_topu", 0.8, 0.9, 0.25)]), dict(nesneler=[("ece_on_duz", 0.5, 0.95, 0.75), ("gitar", 0.82, 0.95, 0.45)]),
           dict(nesneler=[("can_on_duz", 0.5, 0.95, 0.75), ("satranc", 0.8, 0.9, 0.2)]), dict(nesneler=[("defne_on_duz", 0.5, 0.95, 0.75), ("boya_paleti", 0.8, 0.9, 0.25)])],
          4, 1, ["I", "II", "III", "IV"], H=600, bant_oran=0.16),
  cizim="4 rol kartı: Ali-top, Ece-gitar, Can-satranç, Defne-boya.", uyaran="resim", beceri="kendini tanıtma")

T("K1 Öncüllü", "orta", "S3",
  "Hans meets Kerem in the school corridor.\n<i>Hans:</i> Hi! I'm Hans. I'm from Germany.\n<i>Kerem:</i> Hi Hans! I'm Kerem. Welcome to our school. Which club do you like?\n<i>Hans:</i> I like football.\n<i>Kerem:</i> Great! Me too. Come to the football club on Friday.\n\nI. Kerem asks Hans about his club.\nII. Kerem invites Hans to a club.\nIII. Hans asks Kerem's age.\n\n**Which statements about Kerem and Hans's conversation are correct?**",
  "I and II",
  [("I only", "Davet ifadesini kaçırma."), ("II and III", "Yaş sorusu yok."), ("I, II and III", "III'ü sınamama.")],
  "Konuşmadaki işlevleri (soru, davet) bul.", "'Which club do you like?'; 'Come to the football club'.", "I ve II.",
  uyaran="diyalog", beceri="konuşma işlevleri")

# ---------------- OYSS
O("kolay", "S2", "Ali and Defne meet at the club fair for the first time. Each of them is wearing a name card.",
  [("Write what Ali says to Defne. Use his name card.", "Hello! I'm Ali. I'm in 5/A. What's your name?", 2, None),
   ("Write Defne's answer. Use her name card.", "Hi! I'm Defne. I'm in 5/B. Nice to meet you.", 2, None),
   ("Write one more question Ali can ask Defne.", "Where are you from? / Which club are you in? / Do you like painting?", 2, None)],
  "Karttaki bilgilerle tanışma diyaloğu yazma.",
  g=V.kartlar([dict(baslik="HELLO, I'M", kisi="ali", satirlar=["**Ali**", "Class: 5/A", "From: İzmir"], renk=V.MAVI), dict(baslik="HELLO, I'M", kisi="defne", satirlar=["**Defne**", "Class: 5/B", "From: Ankara"], renk=V.PEMBE)], W=1400, punto=40),
  cizim="İki isim kartı: Ali (5/A, İzmir) ve Defne (5/B, Ankara), tam boy karakterlerle.", uyaran="resim", beceri="tanışma")
O("orta", "S5", "You are standing in the music room. A new student comes in and asks you: \"Where is the library?\" There is a school map on the wall.",
  [("Write your answer. Use the map.", "It's on this floor, next to the canteen. / It's opposite the art room. (Uygun yer tarifi 3 puan.)", 3, "Yer var, cümle hatalı ise 1 puan."),
   ("Write one rule for the library to tell the new student.", "You must be quiet. / You can't use your phone.", 3, "Kural doğru, cümle hatalı ise 1 puan.")],
  "Haritaya göre yer tarifi ve kural aktarma.",
  g=V.kat_plani([("Library", "kitap_yigini"), ("Canteen", "sandvic"), ("Lab", "mikroskop"), ("Room 5A", "kalem"), ("Art room", "boya_paleti"), ("Music room", "gitar"), ("Office", "bilgisayar"), ("Gym", "futbol_topu")],
                baslik="School Map · Ground Floor", isaret={5: "You are here"}),
  cizim="Okul haritası: 8 adlı oda; müzik odasında 'buradasın' yıldızı.", uyaran="resim", beceri="yer tarifi")
O("orta", "S3", "There is a club fair in the school hall. Your friend reads the poster and asks: \"Which club do you want to join?\"",
  [("Write your answer with a reason.", "I want to join the art club because I love painting. (Kulüp 2 + gerekçe 2 puan.)", 4, "Gerekçesiz 2 puan."),
   ("Write one question to ask a club teacher. Use the poster.", "When does the chess club meet? / Is Ms. Ak the art teacher? / Where is the drama club?", 2, None)],
  "Afişe göre tercih ve soru.",
  g=V.pano("CLUB FAIR · JOIN US!", [("satranc", "Chess Club · Mr. Kaya · Room 12"), ("boya_paleti", "Art Club · Ms. Ak · Art room"), ("gitar", "Music Club · Mr. Öz · Music room"), ("futbol_topu", "Football Club · Mr. Tan · Sports field")], renk=V.MOR, punto=44),
  cizim="Kulüp fuarı afişi: dört kulüp, öğretmen ve yer.", uyaran="resim", beceri="tercih bildirme")
O("zor", "S4", "Mia is a new student from England. As a reporter for the school newspaper, you interview her. Some lines on your notes card are still empty.",
  [("Write three questions to complete the empty lines on your card.", "Where are you from? Which club are you in? What's your favourite lesson?", 6, "İki soru 4, bir soru 2 puan."),
   ("Write one sentence to thank Mia.", "Thank you very much, Mia! Welcome to our school.", 2, None)],
  "Not kartındaki boş bilgilere göre röportaj sorusu yazma.",
  g=V.form("INTERVIEW NOTES", [("Name", "Mia Brown"), ("Class", "5/B"), ("Country", ""), ("Club", ""), ("Favourite lesson", "")], renk=V.YESIL, ikon="kamera"),
  cizim="Röportaj not kartı: ad ve sınıf dolu; ülke, kulüp, sevdiği ders boş.", uyaran="belge", beceri="röportaj")
O("zor", "S6", "On the first day of school, the class teacher asks three students how they feel in the morning and after school. She shows their answers with faces.",
  [("Write how Ece feels in the morning and after school.", "She is sad in the morning. She is happy after school.", 2, None),
   ("Write 2–3 sentences: How do you feel at your new school? Why?", "I'm excited because my school is new and big. I have new friends. (Duygu 2 + gerekçe 2 + dil 2 puan.)", 6, "Duygu var, gerekçe yok ise 3 puan.")],
  "Çizelgeden duygu okuma ve duyguları ifade etme.",
  g=V.tablo(["Name", "Morning", "After school"], [["Ece", "yuz:uzgun", "yuz:mutlu"], ["Kerem", "yuz:saskin", "yuz:heyecanli"], ["Yusuf", "yuz:yorgun", "yuz:mutlu"]], satir_ikon=["ece", "kerem", "yusuf"], baslik="First Day · How do you feel?", renk=V.TURUNCU),
  cizim="Duygu çizelgesi: Ece, Kerem, Yusuf × sabah/okul sonrası yüz ifadeleri.", uyaran="tablo", beceri="duygu anlatma")

# Kısmi puan ölçütleri (her alt maddenin kendi cevabına göre)
_KISMI = {(2, 1): "Yeri doğru söyler (ör. 'next to the canteen') ama tam cümle kurmaz: 1 puan.", (2, 2): "Kütüphane kuralını sözcükle verir (ör. 'quiet', 'no phone'): 1 puan.", (3, 1): "Kulübü söyler (ör. 'I want to join the art club.') ama gerekçe yok: 2 puan.", (4, 1): 'Tanışma sorularından ikisi doğru: 4 puan; biri doğru: 2 puan.', (5, 2): "Duygusunu söyler (ör. 'I'm excited.') ama nedenini yazmaz: 3 puan."}
for (_i, _j), _k in _KISMI.items():
    _p = O_LIST[_i - 1]["parts"][_j - 1]
    O_LIST[_i - 1]["parts"][_j - 1] = (_p[0], _p[1], _p[2], _k)
