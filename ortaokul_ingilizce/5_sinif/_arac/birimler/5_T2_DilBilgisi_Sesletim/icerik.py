# 5. sınıf · Theme 2 Classroom Life · Dil bilgisi ve sesletim (G1, P1) · 20 test + 5 OYSS
GUN5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# 1
T("K8 Boşluk doldurma", "kolay", "G1",
  "Look at the picture. The teacher gives an instruction.\n\n**Which of the following completes the teacher's sentence?**",
  "Close",
  [("Closes", "Emir cümlesinde fiil yalın kullanılır."), ("Closing", "-ing biçimi emir değildir."), ("Don't close", "Resimde öğrenci pencereyi kapatıyor; olumsuz emir uymaz.")],
  "Emir cümlesi fiilin yalın hâliyle başlar.", "Balon: '______ the window, please.'", "Close.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_gosteren", 0.25, 0.75), ("can", "yan_yukari", 0.62, 0.66)], balon=[(0.02, 0.04, 0.38, 0.18, 0.25, 0.3)]),
          [balon(0.02, 0.04, 0.38, 0.18, "______ the window, please.")]),
  cizim="Öğretmen gösteriyor, Can pencereye uzanıyor; öğretmenin balonunda boşluk.", uyaran="resim", beceri="emir kipi")

# 2
T("K3 Olumsuz kök", "orta", "G1", kt="olumsuz",
  kok="Look at the signs in the classroom (I–IV).\n\n**Which sentence does <u>NOT</u> match any sign?**",
  dogru="Don't read books.",
  celd=[("Don't eat in the classroom.", "Sandviç işareti."), ("Don't use your phone.", "Telefon işareti."), ("Don't play football here.", "Top işareti.")],
  ilke="Olumsuz emir cümlelerini yasak işaretleriyle eşle.", veri="İşaretler: telefon, sandviç, top, kamera.", sonuc="Kitap yasağı yok.",
  g=sahne(dict(ham=[lambda W, H: "".join(K.yasak_isareti(W * (i + 0.5) / 4, H * 0.42, H * 0.3, a) for i, a in enumerate(["akilli_telefon", "sandvic", "futbol_topu", "kamera"]))]),
          [kutu(i / 4, 0.82, 0.25, 0.14, r, kalin=True, maks=44) for i, r in enumerate(["I", "II", "III", "IV"])], W=1600, H=600),
  cizim="4 yasak işareti: telefon, sandviç, futbol topu, kamera.", uyaran="resim", beceri="olumsuz emir")

# 3
T("K2 En uygun", "kolay", "G1",
  "Look at the clock.\n\n**Which of the following is the correct answer to \"What time is it?\"**",
  "It's half past nine.",
  [("It's nine o'clock.", "Yelkovan 6'da; tam saat değil."), ("It's half past ten.", "Akrep 9 ile 10 arasında."), ("They are nine.", "Saat sorusu 'It's' ile cevaplanır.")],
  "Saat 'It's ... o'clock / half past ...' kalıbıyla söylenir.", "Saat 9.30.", "It's half past nine.",
  g=saatler([(9, 30)], [""], H=600), cizim="9.30'u gösteren analog saat.", uyaran="resim", beceri="saat sorma-söyleme yapısı")

# 4
T("K1 Öncüllü", "orta", "G1",
  "Look at the picture.\nI. There is a globe on the desk.\nII. There are two books under the desk.\nIII. There is a schoolbag next to the chair.\n\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "Çantayı görmeme."), ("II and III", "Kitapların masanın üstünde olduğunu kaçırma."), ("I, II and III", "Kitapların yerinde on/under ayrımını yapmama.")],
  "'There is/are' + yer edatını resimle sına.", "Masada küre ve iki kitap; sandalyenin yanında çanta.", "I ve III.",
  g=sahne(dict(zemin_renk=K.P["acik_gri"], masa=[(0.12, 0.55, 0.5)], nesneler=[("kure", 0.25, 0.555, 0.22), ("kitap_yigini", 0.47, 0.555, 0.12), ("sandalye_tahta", 0.8, 0.97, 0.45), ("okul_cantasi", 0.63, 0.97, 0.2)])),
  cizim="Masa üstünde küre ve kitaplar; sandalyenin altında okul çantası.", uyaran="resim", beceri="there is/are + in/on/under")

# 5
T("K10 Hata bulma", "orta", "G1", kt="olumsuz",
  kok="Read Emre's sentences about his timetable.\n(I) We have Maths on Monday.\n(II) We have Art in Wednesday.\n(III) My favourite lesson is Science.\n(IV) The lesson starts at nine o'clock.\n\n**Which sentence is <u>NOT</u> correct?**",
  dogru="II",
  celd=[("I", "Günle 'on' doğru."), ("III", "Doğru yapı."), ("IV", "Saatle 'at' doğru.")],
  ilke="Günlerle 'on', saatlerle 'at' kullanılır.", veri="(II) 'in Wednesday' yanlış.", sonuc="II.",
  uyaran="metin", beceri="on/at edatları")

# 6
T("K6 Eşleştirme", "orta", "G1",
  "Match the questions with the answers.\n1. What time is it?\n2. What lessons do we have today?\n3. Can I come in?\n4. Where is my ruler?\n"
  "a) Yes, come in, please.  b) It's under your desk.  c) It's ten o'clock.  d) We have Maths and Art.\n\n**Which of the following is correct?**",
  "1 – c, 2 – d, 3 – a, 4 – b",
  [("1 – c, 2 – a, 3 – d, 4 – b", "Ders sorusu ile izin sorusunu karıştırma."), ("1 – b, 2 – d, 3 – a, 4 – c", "Yer ile saati karıştırma."), ("1 – d, 2 – c, 3 – a, 4 – b", "Saat ile dersi ters eşleme.")],
  "Soru sözcüğü (What time, What lessons, Can, Where) cevabın türünü belirler.", "time → It's ten; lessons → Maths and Art; Can → Yes; Where → under.", "1–c, 2–d, 3–a, 4–b.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ece", "yan_duz", 0.3, 0.6), ("yusuf", "yan_duz", 0.68, 0.6, True)])),
  cizim="Sınıfta konuşan Ece ve Yusuf.", uyaran="resim", beceri="soru-cevap yapıları")

# 7
T("Görsel seçenek", "kolay", "G1",
  "Read the sentence: \"The ruler is <b>on</b> the book.\"\n\n**Which picture shows the sentence?**",
  "I",
  [("II", "'under' anlamı."), ("III", "'next to' anlamı."), ("IV", "'in' anlamı (çantanın içinde).")],
  "Yer edatlarını resimle eşle.", "I cetvel kitabın üstünde, II altında, III yanında, IV çantada.", "I.",
  g=panel([dict(zemin_renk=K.P["acik_gri"], nesneler=[("kitap_yigini", 0.5, 0.9, 0.3), ("cetvel", 0.5, 0.6, 0.06)]),
           dict(zemin_renk=K.P["acik_gri"], masa=[(0.15, 0.4, 0.7, 0.9)], nesneler=[("cetvel", 0.5, 0.88, 0.06)]),
           dict(zemin_renk=K.P["acik_gri"], nesneler=[("kitap_yigini", 0.35, 0.9, 0.3), ("cetvel", 0.75, 0.88, 0.06)]),
           dict(zemin_renk=K.P["acik_gri"], nesneler=[("okul_cantasi", 0.5, 0.9, 0.6)])], 4, 1, ["I", "II", "III", "IV"], W=1600, H=560),
  cizim="4 panel: cetvel kitabın üstünde, masanın altında, kitabın yanında, çanta.", uyaran="resim", beceri="yer edatları")

# 8
T("K5 Çok sütunlu", "zor", "G1",
  "Complete the dialogue.\n<i>Ali:</i> ______ I borrow your pencil?\n<i>Elif:</i> Sure. Here you are.\n<i>Ali:</i> Thanks. And ______ is the Science lesson?\n<i>Elif:</i> It's at eleven o'clock.\n\n**Which words complete the gaps?**",
  ["Can", "what time"],
  [(["Can", "where"], "Cevap saat; 'where' yer sorar."), (["Do", "what time"], "İzin istemek 'Can I' ile olur."), (["May", "who"], "Cevap saat; 'who' kişi sorar.")],
  "İzin: Can I ...? Saat: What time ...?", "Cevaplar: 'Sure' (izin), 'It's at eleven o'clock' (saat).", "Can – what time.", sutun=["Gap 1", "Gap 2"],
  g=sohbet("ali", "elif", [("sol", "______ I borrow your pencil?"), ("sag", "Sure. Here you are."), ("sol", "Thanks. And ______ is the Science lesson?"), ("sag", "It's at eleven o'clock.")]),
  cizim="Ali ile Elif'in mesajlaşması; iki boşluk.", uyaran="sohbet ekranı", beceri="soru yapıları")

# 9
T("K2 En uygun (grafik)", "orta", "G1", grafik=True,
  kok="The chart shows the objects in Class 5/B.\n\n**Which sentence is correct according to the chart?**",
  dogru="There are twelve chairs in the classroom.",
  celd=[("There is twelve chairs in the classroom.", "Çoğul isimle 'There are' kullanılır."), ("There are two board in the classroom.", "Tahta tek; çoğul eki de yok."), ("There are eight computers in the classroom.", "Bilgisayar sayısı 4.")],
  ilke="Grafikteki sayıyı ve tekil/çoğul yapıyı birlikte kontrol et.", veri="Chairs 12, books 6, computers 4, board 1.", sonuc="'There are twelve chairs' doğru.",
  g=cubuk([12, 6, 4, 1], ["sandalye_tahta", "kitap_yigini", "bilgisayar", "akilli_tahta"], ["Chairs", "Books", "Computers", "Board"], 12, 6),
  cizim="Sınıf eşyası grafiği: sandalye 12, kitap 6, bilgisayar 4, tahta 1.", uyaran="grafik", beceri="there is/are + sayılar")

# 10
T("K7 Sıralama", "orta", "G1",
  "Put the words in order to make a correct sentence.\nI. on  II. We  III. Fridays  IV. have PE\n\n**Which is the correct order?**",
  "II – IV – I – III",
  [("II – I – III – IV", "Zaman ifadesini fiilden önce koyma."), ("IV – II – I – III", "Özneyi sona alma."), ("III – II – IV – I", "Edatı en sona koyma.")],
  "Özne + fiil + nesne + zaman (on + gün).", "We have PE on Fridays.", "II – IV – I – III.", uyaran="metin", beceri="cümle dizilişi")

# 11
T("K13 Görüş değerlendirme", "zor", "G1", kt="görüş",
  kok="The teacher wrote the sentence: \"Don't run in the classroom.\" Four students commented.\n<i>Can:</i> It is an instruction.\n<i>Defne:</i> It tells us what we mustn't do.\n<i>Kerem:</i> 'Don't' makes the sentence negative.\n<i>Ayşe:</i> It is a question.\n\n**Whose comments are correct?**",
  dogru="Can, Defne and Kerem",
  celd=[("Can and Ayşe", "Soru işareti yok; soru değil."), ("Defne and Kerem", "Emir olduğunu belirten Can'ı atlama."), ("Can, Kerem and Ayşe", "Ayşe'nin yanlışını görmeme.")],
  ilke="Olumsuz emrin biçim ve işlevini düşün.", veri="'Don't + fiil' olumsuz emir; soru değil.", sonuc="Can, Defne, Kerem.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_gosteren", 0.25, 0.76), ("emre", "yan_kosan", 0.62, 0.6, True)], ham=[levha(0.715, 0.07, 0.265, 0.2)]),
          [kutu(0.72, 0.08, 0.255, 0.18, "Don't run in the classroom.", kalin=True, maks=44)]),
  cizim="Koşan Emre'yi uyaran öğretmen; üstte kural cümlesi.", uyaran="resim", beceri="olumsuz emrin işlevi")

# 12
T("K9 D/Y dizisi", "orta", "G1",
  "Look at the picture and read the sentences.\n1. There is a computer on the desk.\n2. There are three books on the desk.\n3. There is a globe next to the computer.\n4. The schoolbag is on the desk.\n\n**Which of the following shows True (T) and False (F) in order?**",
  "T – F – T – F",
  [("T – T – T – F", "Kitap sayısını (2) yanlış sayma."), ("T – F – T – T", "Çantanın yerde olduğunu görmeme."), ("F – F – T – F", "Bilgisayarı görmeme.")],
  "Her cümleyi sayı ve yer bakımından resimle sına.", "Masada bilgisayar, yanında küre, iki kitap; çanta yerde.", "T – F – T – F.",
  g=sahne(dict(zemin_renk=K.P["acik_gri"], masa=[(0.1, 0.55, 0.62)], nesneler=[("bilgisayar", 0.22, 0.555, 0.28), ("kure", 0.42, 0.555, 0.22), ("kitap_acik", 0.56, 0.555, 0.08), ("kitap_acik", 0.66, 0.555, 0.08), ("okul_cantasi", 0.87, 0.97, 0.3)])),
  cizim="Masada bilgisayar, küre, iki kitap; yerde çanta.", uyaran="resim", beceri="there is/are doğrulama")

# 13
T("K2 En uygun", "zor", "G1", uzun=True,
  kok="Your friend Lucy from England asks you about your school timetable.\n\n**Which answer is grammatically correct and complete?**",
  dogru="We have English on Tuesdays and Thursdays, and the lesson starts at ten o'clock.",
  celd=[("We has English in Tuesdays and Thursdays, and the lesson start on ten o'clock.", "has/start ve in/on edat hataları."),
        ("We have English at Tuesdays and Thursdays, and the lessons starts in ten o'clock.", "at/in edatı ve 'lessons starts' uyumsuzluğu."),
        ("We are have English on Tuesdays and Thursdays, and the lesson is start at ten.", "'are have' ve 'is start' hatalı.")],
  ilke="Özne-fiil uyumu ve gün/saat edatlarını birlikte kontrol et.", veri="have (we), on + gün, at + saat, the lesson starts.", sonuc="İlk seçenek tamamen doğru.",
  uyaran="durum", beceri="dil bilgisi doğruluğu")

# 14 — sesletim
T("K3 Olumsuz kök", "orta", "P1", kt="olumsuz",
  kok="Read the words aloud.\n\n**Which word does <u>NOT</u> have the same first sound as \"Thursday\"?**",
  dogru="Tuesday",
  celd=[("thirty", "/θ/ ile başlar."), ("thank", "/θ/ ile başlar."), ("three", "/θ/ ile başlar.")],
  ilke="'th' /θ/ sesi ile 't' /t/ sesini ayırt et.", veri="Thursday /θ/; Tuesday /t/ (ya da /tʃ/).", sonuc="Tuesday.",
  uyaran="metin", beceri="/θ/ sesi")

# 15
T("K2 En uygun", "zor", "P1",
  "Say the words aloud and count the syllables (parts): <b>Maths – Music – Computer</b>.\n\n**Which of the following shows the number of syllables in order?**",
  "1 – 2 – 3",
  [("1 – 2 – 2", "Com-pu-ter'ı iki hece sayma."), ("2 – 2 – 3", "Tek heceli Maths'i iki sayma."), ("1 – 1 – 3", "Mu-sic'i tek sayma.")],
  "Sözcükleri sesli söyleyip heceleri say.", "Maths (1), Mu-sic (2), com-pu-ter (3).", "1 – 2 – 3.",
  uyaran="metin", beceri="hece sayma")

# 16
T("K1 Öncüllü", "zor", "P1",
  "Read the sentences about silent letters (letters we write but don't say).\nI. We don't say the 'w' in \"write\".\nII. We don't say the 'k' in \"know\".\nIII. We don't say the 'b' in \"book\".\n\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "know'daki sessiz k'yı atlama."), ("II and III", "write'taki sessiz w'yu atlama; book'ta b okunur."), ("I, II and III", "book'taki b okunur.")],
  "Yazım ile söyleniş farkını düşün.", "write /raɪt/, know /nəʊ/, book /bʊk/.", "I ve II.",
  uyaran="metin", beceri="sessiz harf")

# 17
T("K8 Boşluk doldurma", "orta", "P1",
  "We say questions with different intonation. Read the questions.\n\"Can I come in?\" (voice goes up)\n\"What time is it?\" (voice goes down)\n\n**Which question also ends with the voice going up?**",
  "Do you have a ruler?",
  [("Where is my ruler?", "Wh- sorusu; ses düşer."), ("What lessons do we have?", "Wh- sorusu; ses düşer."), ("When is the exam?", "Wh- sorusu; ses düşer.")],
  "Evet/hayır sorularında ses yükselir, wh- sorularında düşer.", "Do you ...? evet/hayır sorusu.", "Do you have a ruler?",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ayse", "yan_duz", 0.3, 0.62), ("ogrt_k", "yan_duz", 0.72, 0.74, True)], balon=[(0.02, 0.04, 0.4, 0.2, 0.3, 0.38)]),
          [balon(0.02, 0.04, 0.4, 0.2, "Can I come in?")]),
  cizim="Ayşe öğretmene soruyor; balonda yükselen tonlamalı soru.", uyaran="resim", beceri="tonlama")

# 18
T("K9 D/Y dizisi", "zor", "P1",
  "Read the sentences about word stress (the strong part of a word).\n1. In \"pencil\", we stress PEN.\n2. In \"computer\", we stress COM.\n3. In \"ruler\", we stress RU.\n4. In \"Science\", we stress SCI.\n\n**Which of the following shows True (T) and False (F) in order?**",
  "T – F – T – T",
  [("T – T – T – T", "com-PU-ter vurgusunu bilmeme."), ("F – F – T – T", "PEN-cil vurgusunu bilmeme."), ("T – F – F – T", "RU-ler vurgusunu bilmeme.")],
  "Sözcükleri sesli söyleyip vurgulu heceyi bul.", "PEN-cil, com-PU-ter, RU-ler, SCI-ence.", "T – F – T – T.",
  g=ikon_satiri(["kalem", "bilgisayar", "cetvel", "mikroskop"], ["pencil", "computer", "ruler", "Science"], H=500),
  cizim="4 kart: kalem, bilgisayar, cetvel, mikroskop ve adları.", uyaran="resim", beceri="sözcük vurgusu")

# 19
T("Görsel seçenek", "kolay", "P1",
  "The teacher reads the letters of a word: R – U – L – E – R.\n\n**Which picture shows the word?**",
  "III",
  [("I", "Kalem: P-E-N-C-I-L."), ("II", "Silgi: E-R-A-S-E-R."), ("IV", "Kitap: B-O-O-K.")],
  "Harfleri birleştirip sözcüğü bul.", "R-U-L-E-R = ruler.", "III.",
  g=ikon_satiri(["kalem", "silgi_kalem", "cetvel", "kitap_acik"], ["I", "II", "III", "IV"], H=480),
  cizim="4 kart: kalem, silgi, cetvel, kitap.", uyaran="resim", beceri="harf sesleri ve heceleme")

# 20
T("Tip3k Karar", "orta", "G1",
  "Look at the timetable. Elif wants to write a sentence about Thursday.\n\n**Which sentence should she write?**",
  "We have Science at nine o'clock on Thursday.",
  [("We have Music at nine o'clock on Thursday.", "Perşembe 9.00 fen; müzik değil."), ("We have Science in nine o'clock in Thursday.", "Edat hataları."), ("We have Science at ten o'clock on Tuesday.", "Gün ve saat yanlış.")],
  "Programdaki bilgiyi doğru edatlarla cümleye dök.", "Perşembe 9:00 fen, 10:00 resim.", "We have Science at nine o'clock on Thursday.",
  g=program([["hesap_makinesi", "gitar", "kitap_acik", "mikroskop", "futbol_topu"], ["kure", "hesap_makinesi", "bilgisayar", "boya_paleti", "gitar"]], GUN5, ["9:00", "10:00"]),
  cizim="2 saat × 5 gün program; Perşembe 9:00 fen.", uyaran="tablo", beceri="programdan doğru cümle")

# ---------------- OYSS
O("kolay", "G1", "Look at the signs. Write a classroom rule for each sign.",
  [("Write the rule for sign I.", "Don't use your phone.", 2, None),
   ("Write the rule for sign II.", "Don't eat in the classroom.", 2, None),
   ("Write a positive rule (Do…) for your classroom.", "Raise your hand. / Listen to your teacher. (Emir yapısı doğru 2 puan.)", 2, None)],
  "Olumlu ve olumsuz emir cümlesi yazma.",
  g=sahne(dict(ham=[lambda W, H: "".join(K.yasak_isareti(W * (i + 0.5) / 2, H * 0.42, H * 0.3, a) for i, a in enumerate(["akilli_telefon", "sandvic"]))]),
          [kutu(i / 2, 0.82, 0.5, 0.14, r, kalin=True, maks=44) for i, r in enumerate(["I", "II"])], W=1200, H=600),
  cizim="2 yasak işareti: telefon, sandviç.", uyaran="resim", beceri="emir kipi")
O("orta", "G1", "Look at the picture. Write sentences with 'There is' or 'There are'.",
  [("Write a sentence about the books.", "There are two books on the desk.", 3, "'There are' ile başlayıp kitapların sayısını (two) ya da yerini (on the desk) yanlış yazarsa 1 puan; 'There is two books' gibi yapı hatası varsa ama sayı ve yer doğruysa 2 puan."),
   ("Write a sentence about the schoolbag.", "There is a schoolbag under the chair.", 3, "'There is a schoolbag' doğru, yer 'under the chair' yerine başka edat ise 1 puan; yer doğru ama 'There are a schoolbag' yazılmışsa 2 puan.")],
  "there is/are + yer edatı.",
  g=sahne(dict(zemin_renk=K.P["acik_gri"], masa=[(0.08, 0.55, 0.5)], nesneler=[("kitap_acik", 0.22, 0.555, 0.08), ("kitap_acik", 0.38, 0.555, 0.08), ("sandalye_tahta", 0.78, 0.97, 0.45), ("okul_cantasi", 0.78, 0.97, 0.2)])),
  cizim="Masada iki kitap; sandalyenin yanında çanta.", uyaran="resim", beceri="there is/are")
O("orta", "G1", "Look at the clocks and Ali's day.",
  [("Write a question to ask the time.", "What time is it?", 2, None),
   ("Write the time on clock I and clock II.", "I: It's eight o'clock. II: It's half past twelve.", 4, "Yalnız I (eight o'clock) ya da yalnız II (half past twelve) doğru ise 2 puan; 'twelve thirty' da tam kabul edilir.")],
  "Saat sorma ve söyleme.", g=saatler([(8, 0), (12, 30)], ["I", "II"], H=600), cizim="İki saat: 8.00 ve 12.30.", uyaran="resim", beceri="saat yapıları")
O("zor", "P1", "Read the words: Thursday, Tuesday, three, ten, thank, teacher.",
  [("Write the words that start with the 'th' sound.", "Thursday, three, thank", 3, "Thursday, three, thank sözcüklerinden her doğru seçilen 1 puan; listeye 't' sesli bir sözcük (ör. ten) eklenirse o sözcük için 1 puan düşülür."),
   ("Write the words that start with the 't' sound.", "Tuesday, ten, teacher", 3, "Tuesday, ten, teacher sözcüklerinden her doğru seçilen 1 puan; listeye 'th' sesli bir sözcük eklenirse o sözcük için 1 puan düşülür.")],
  "/θ/ ve /t/ seslerini ayırma.", uyaran="metin", beceri="ses ayırt etme")
O("zor", "G1", "Look at your own school timetable.",
  [("Write two sentences about your lessons. Use 'on' and 'at'.", "We have English on Monday at ten o'clock. We have PE on Friday. (Her doğru cümle 3 puan.)", 6, "Gün için 'on', saat için 'at' doğru kullanılmış tek cümle 3 puan; iki cümle var ama 'in Monday / on ten o'clock' gibi edat hatası birinde ise 4 puan."),
   ("Write a question about the timetable to your friend.", "What lessons do we have on Tuesday? / What time is the Art lesson?", 2, None)],
  "Gün ve saat edatlarını kullanma.",
  g=program([["kitap_acik", "hesap_makinesi", "gitar", "mikroskop", "futbol_topu"], ["boya_paleti", "kure", "hesap_makinesi", "bilgisayar", "kitap_acik"]], GUN5, ["9:00", "10:00"]),
  cizim="Örnek program.", uyaran="tablo", beceri="on/at")
