# 5. sınıf · Theme 2 Classroom Life · Yazma (W1–W6) · 20 test + 5 OYSS
GUN5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# 1
T("K2 En uygun", "kolay", "W1",
  "Defne is going to write about her classroom. First, she looks at the picture and makes a word list.\n\n**Which list is the best for her writing?**",
  "board, desks, globe, computer",
  [("bed, sofa, kitchen, garden", "Ev sözcükleri; sınıfla ilgisiz."), ("apple, bread, milk, cheese", "Yiyecek sözcükleri."), ("lion, monkey, cat, bird", "Hayvan sözcükleri.")],
  "Yazmaya hazırlıkta konuya uygun sözcükleri topla.", "Resim: tahta, sıralar, küre, bilgisayar.", "board, desks, globe, computer.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.35, 0.68, 0.4)], nesneler=[("kure", 0.45, 0.685, 0.22), ("bilgisayar", 0.65, 0.685, 0.2)], kisiler=[("defne", "yan_duz", 0.2, 0.6)])),
  cizim="Sınıfta Defne; masada küre ve bilgisayar.", uyaran="resim", beceri="yazmaya hazırlık")

# 2
T("K8 Boşluk doldurma", "orta", "W2",
  "Read the model paragraph about a school day.\n\"My name is Can. I'm in 5/A. ______ We have Maths and Science on Mondays. My favourite lesson is Science because I like experiments.\"\n\n**Which sentence completes the paragraph best?**",
  "Our school starts at half past eight.",
  [("My cat is black and white.", "Konuyla (okul günü) ilgisiz."), ("I like pizza very much.", "Paragrafın konusu dışında."), ("My grandmother lives in İzmir.", "Akış dışı.")],
  "Boşluğa paragrafın konusunu sürdüren cümle gelir.", "Konu: okul günü, dersler.", "Okul saatini veren cümle.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("can", "on_el_sallama", 0.5, 0.66)]), [kutu(0.03, 0.05, 0.3, 0.12, "5/A", kalin=True, maks=56)]),
  cizim="Okul bahçesinde el sallayan Can; '5/A' etiketi.", uyaran="resim", beceri="model metni anlama")

# 3
T("K7 Sıralama", "orta", "W3",
  "Elif wants to write a paragraph about her classroom. She organises her sentences.\nI. There are twenty desks and a big board.\nII. Hi! My name is Elif, and this is my classroom.\nIII. I love my classroom. It's very nice!\nIV. There is also a computer on the teacher's desk.\n\n**Which order is the best?**",
  "II – I – IV – III",
  [("I – II – IV – III", "Tanıtımdan önce ayrıntı verme."), ("II – III – I – IV", "Sonuç cümlesini ortaya koyma."), ("II – IV – III – I", "'also' cümlesini ilk ayrıntı yapma.")],
  "Giriş → ayrıntılar ('also' ile ek ayrıntı) → duygu/sonuç.", "II giriş, I ayrıntı, IV ek ayrıntı, III sonuç.", "II – I – IV – III.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("elif", "on_kollar_acik", 0.5, 0.65)])), cizim="Sınıfında kollarını açan Elif.", uyaran="resim", beceri="yazıyı düzenleme")

# 4
T("K10 Hata bulma", "orta", "W4", kt="olumsuz",
  kok="Read Kerem's writing about his timetable.\n(I) We have English on Tuesdays. (II) The lesson start at ten o'clock. (III) My favourite lesson is PE. (IV) We play football in the garden.\n\n**Which sentence has a mistake?**",
  dogru="II",
  celd=[("I", "Doğru."), ("III", "Doğru."), ("IV", "Doğru.")],
  ilke="Özne-fiil uyumunu kontrol et: The lesson starts.", veri="'The lesson start' hatalı.", sonuc="II.",
  g=program([["kitap_acik", "kure", "hesap_makinesi", "mikroskop", "futbol_topu"]], GUN5, ["10:00"]),
  cizim="Kerem'in tek satırlık programı.", uyaran="tablo", beceri="yazıyı denetleme")

# 5
T("K1 Öncüllü", "orta", "W3",
  "Ayşe is planning a poster: \"Our Classroom Rules\". Look at her notes.\nI. Raise your hand to speak.\nII. My brother likes football.\nIII. Keep your desk clean.\n\n**Which notes can Ayşe use on her poster?**",
  "I and III",
  [("I only", "Temizlik kuralını atlama."), ("II and III", "Kural olmayan cümleyi seçme."), ("I, II and III", "Konu dışı cümleyi ayıklamama.")],
  "Afişte yalnız konuya (sınıf kuralı) uygun cümleler yer alır.", "II kural değil, kişisel bilgi.", "I ve III.",
  g=sahne(dict(bg="ap_sinif", ham=[lambda W, H: K.rect(W * 0.22, H * 0.08, W * 0.56, H * 0.55, "#FFF8E1", rx=18, sw=4)], kisiler=[("ayse", "on_gosteren", 0.88, 0.72)]),
          [kutu(0.24, 0.1, 0.52, 0.12, "Our Classroom Rules", kalin=True, maks=50)]),
  cizim="Boş 'Our Classroom Rules' afişi ve Ayşe.", uyaran="afiş", beceri="içerik seçme")

# 6
T("K8 Boşluk doldurma", "kolay", "W4",
  "Ali is completing a form for the school club.\n\n**What does Ali write in the gap \"Class: ______\"?**",
  "5/C",
  [("Ali Yılmaz", "Ad alanına yazılır."), ("Thursday", "Gün alanı."), ("eleven", "Yaş alanı.")],
  "Formdaki her alana uygun bilgi yazılır.", "Name: Ali Yılmaz · Age: eleven · Class: ? · Day: Thursday; Ali 5/C'de.", "5/C.",
  g=sahne(dict(ham=[lambda W, H: K.rect(W * 0.03, H * 0.05, W * 0.66, H * 0.9, "#FFFFFF", rx=18, sw=4)], kisiler=[("ali", "on_gosteren", 0.84, 0.72)]),
          [kutu(0.08, 0.08, 0.6, 0.12, "CHESS CLUB FORM", kalin=True, maks=50), kutu(0.08, 0.25, 0.6, 0.1, "Name: Ali Yılmaz", maks=60),
           kutu(0.08, 0.38, 0.6, 0.1, "Age: eleven", maks=60), kutu(0.08, 0.51, 0.6, 0.1, "Class: ______", maks=60),
           kutu(0.08, 0.64, 0.6, 0.1, "Day: Thursday", maks=60), kutu(0.7, 0.05, 0.28, 0.14, "I'm in 5/C!", kalin=True, maks=56)]),
  cizim="Satranç kulübü formu (Class boş) ve 'I'm in 5/C!' diyen Ali.", uyaran="form", beceri="form doldurma")

# 7
T("Tip3k Karar", "zor", "W5",
  "Look at the timetable. Emre writes a message to his friend: \"Don't forget your guitar and your calculator tomorrow!\"\n\n**Which day is tomorrow?**",
  "Tuesday",
  [("Monday", "Pazartesi matematik var ama müzik yok."), ("Thursday", "Perşembe müzik var ama matematik yok."), ("Friday", "Cuma beden eğitimi ve fen.")],
  "Mesajdaki eşyaları derse çevir; ikisinin aynı gün olduğunu bul.", "Pzt mat/Türkçe, Salı müzik/mat, Çar resim/fen, Per müzik/sosyal, Cuma beden/fen.", "Salı.",
  g=program([["hesap_makinesi", "gitar", "boya_paleti", "gitar", "futbol_topu"], ["kitap_acik", "hesap_makinesi", "mikroskop", "kure", "mikroskop"]], GUN5, ["1st", "2nd"]),
  cizim="2 ders × 5 gün program.", uyaran="tablo", beceri="bilgiyi yeni mesajda kullanma")

# 8
T("K2 En uygun", "zor", "W5", uzun=True,
  kok="Your new classmate Lucy doesn't know the timetable. Look at the timetable in question 7 again. You write her a short note about Wednesday.\n\n**Which note is the best?**",
  dogru="Hi Lucy! On Wednesdays we have Art first and then Science. Bring your paints and your lab coat.",
  celd=[("Hi Lucy! On Wednesdays we have Music first and then Maths. Bring your guitar and calculator.", "Salı dersleri; Çarşamba değil."),
        ("Hi Lucy! On Wednesdays we don't have any lessons, so you can stay at home and rest.", "Programla çelişir."),
        ("Hi Lucy! My favourite colour is blue, and I have a cat. Her name is Pamuk.", "Konu dışı; programla ilgisiz.")],
  ilke="Tablodaki bilgiyi doğru biçimde yeni bir notta kullan.", veri="Çarşamba: resim, fen.", sonuc="Resim + fen ve eşyaları belirten not.",
  uyaran="durum", beceri="bilgiyi yeniden düzenleme")

# 9
T("K13 Görüş değerlendirme", "zor", "W6", kt="görüş",
  kok="After writing their paragraphs, four students talk about their writing process.\n<i>Can:</i> I made a word list before writing. It helped me.\n<i>Ece:</i> I checked my spelling at the end.\n<i>Yusuf:</i> I wrote about my pet, not my classroom.\n<i>Zeynep:</i> I read the model paragraph first.\n\n**Which students followed good writing steps for a paragraph about their classroom?**",
  dogru="Can, Ece and Zeynep",
  celd=[("Can and Yusuf", "Konu dışına çıkan Yusuf'u seçme."), ("Ece, Yusuf and Zeynep", "Yusuf'un konu hatasını görmeme."), ("Ece and Zeynep", "Sözcük listesi hazırlayan Can'ı atlama.")],
  ilke="Yazma sürecini değerlendir: hazırlık, model, kontrol, konuya bağlılık.", veri="Yusuf konu dışına çıktı.", sonuc="Can, Ece, Zeynep.",
  uyaran="metin", beceri="yazma sürecini değerlendirme")

# 10
T("K3 Olumsuz kök", "orta", "W2", kt="olumsuz",
  kok="Read the model e-mail.\n\"Hi Tom! I'm in 5/B. We have six lessons every day. My favourite lesson is Art because I love painting. What's your favourite lesson? Write soon! Ece\"\n\n**Which of the following is <u>NOT</u> in the model e-mail?**",
  dogru="the name of Ece's teacher",
  celd=[("a greeting", "'Hi Tom!' var."), ("a question to the friend", "'What's your favourite lesson?' var."), ("a reason for the favourite lesson", "'because I love painting' var.")],
  ilke="Model metnin bölümlerini tanı.", veri="Selam, sınıf, ders sayısı, favori ders + gerekçe, soru, kapanış.", sonuc="Öğretmen adı yok.",
  g=sohbet("ece", "kerem", [("sol", "Hi Tom! I'm in 5/B. We have six lessons every day."), ("sol", "My favourite lesson is Art because I love painting."), ("sol", "What's your favourite lesson? Write soon! Ece")], renk=K.P["acik_sari"]),
  cizim="E-posta ekranı: Ece'nin Tom'a üç bölümlük mesajı.", uyaran="e-posta", beceri="model metni çözümleme")

# 11
T("K6 Eşleştirme", "orta", "W3",
  "Match the parts of a short paragraph with their jobs.\n1. \"Hello! I'm Yusuf.\"\n2. \"We have PE on Fridays. We play football.\"\n3. \"I love Fridays!\"\n"
  "a) feeling / ending  b) introduction  c) details\n\n**Which of the following is correct?**",
  "1 – b, 2 – c, 3 – a",
  [("1 – c, 2 – b, 3 – a", "Giriş ile ayrıntıyı karıştırma."), ("1 – b, 2 – a, 3 – c", "Ayrıntı ile sonucu karıştırma."), ("1 – a, 2 – c, 3 – b", "Selamı sonuç sanma.")],
  "Paragrafın bölümlerini işlevleriyle eşle.", "Selam giriş, bilgi ayrıntı, duygu sonuç.", "1–b, 2–c, 3–a.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("yusuf", "on_el_sallayan", 0.35, 0.65)], nesneler=[("futbol_topu", 0.6, 0.95, 0.12)])),
  cizim="Bahçede el sallayan Yusuf ve futbol topu.", uyaran="resim", beceri="paragraf yapısı")

# 12
T("K9 D/Y dizisi", "orta", "W4",
  "Look at the picture. Zeynep wrote these sentences about it.\n1. There are two students in the classroom.\n2. The teacher is next to the board.\n3. There is a globe on the desk.\n4. The students are in the garden.\n\n**Which of the following shows True (T) and False (F) for her sentences in order?**",
  "T – T – T – F",
  [("T – T – F – F", "Küreyi görmeme."), ("F – T – T – F", "Öğrenci sayısını yanlış sayma."), ("T – F – T – F", "Öğretmenin yerini görmeme.")],
  "Yazdığın cümleleri resimle kontrol et.", "Sınıfta iki öğrenci, tahta yanında öğretmen, masada küre.", "T – T – T – F.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.45, 0.68, 0.3)], nesneler=[("kure", 0.6, 0.685, 0.2)], kisiler=[("ogrt_k", "yan_gosteren", 0.15, 0.76), ("ali", "yan_duz", 0.82, 0.58, True), ("ece", "yan_duz", 0.93, 0.6, True)])),
  cizim="Sınıfta tahtanın yanında öğretmen, masada küre, iki öğrenci.", uyaran="resim", beceri="resmi betimleyen cümleleri denetleme")

# 13
T("K2 En uygun (grafik)", "zor", "W5", grafik=True,
  kok="The chart shows the favourite lessons in 5/D. Can is writing a report.\n\n**Which sentence should Can write in his report?**",
  dogru="Most students in 5/D like Science, and Music is the least popular lesson.",
  celd=[("Most students in 5/D like Maths, and Science is the least popular lesson.", "Sütunları ters okuma."),
        ("All lessons in 5/D are equally popular with the students in our class.", "Sütunlar eşit değil."),
        ("Most students in 5/D like Science, and Art is the least popular lesson.", "En kısa sütunu (Music) bulamama.")],
  ilke="Grafikteki bilgiyi rapor cümlesine doğru aktar.", veri="Science 10, Maths 7, Art 5, Music 2.", sonuc="İlk seçenek.",
  uzun=True,
  g=cubuk([7, 10, 5, 2], ["hesap_makinesi", "mikroskop", "boya_paleti", "gitar"], ["Maths", "Science", "Art", "Music"], 10, 5),
  cizim="5/D sevilen ders grafiği: Maths 7, Science 10, Art 5, Music 2.", uyaran="grafik", beceri="grafikten rapor yazma")

# 14
T("K5 Çok sütunlu", "zor", "W4",
  "Elif writes a timetable note for her little brother. Look at the clocks.\n\"School starts at ___(1)___ and finishes at ___(2)___.\"\n\n**Which of the following completes the note?**",
  ["half past eight", "three o'clock"],
  [(["eight o'clock", "three o'clock"], "Buçuğu görmeme."), (["half past eight", "half past three"], "Bitiş saatini yanlış okuma."), (["three o'clock", "half past eight"], "Başlangıç ve bitişi ters yazma.")],
  "Saatleri doğru okuyup yazıya dök.", "Start 8.30, finish 3.00.", "half past eight – three o'clock.", sutun=["(1)", "(2)"],
  g=saatler([(8, 30), (3, 0)], ["start", "finish"], H=600), cizim="İki saat: başlangıç 8.30, bitiş 3.00.", uyaran="resim", beceri="saat yazma")

# 15
T("Görsel seçenek", "kolay", "W1",
  "Emre will write a short text: \"Things in My Schoolbag\".\n\n**Which picture can help him before writing?**",
  "IV",
  [("I", "Mutfak eşyaları; konu dışı."), ("II", "Hayvan; konu dışı."), ("III", "Futbol sahası; çantayla ilgisiz.")],
  "Yazmaya hazırlıkta konuya uygun görseli seç.", "IV kalem, cetvel, kitap.", "IV.",
  g=panel([dict(zemin_renk=K.P["acik_gri"], nesneler=[("catal", 0.35, 0.8, 0.4), ("kasik", 0.65, 0.8, 0.4)]), dict(zemin_renk=K.P["cimen"], nesneler=[("kedi", 0.5, 0.9, 0.6)]),
           dict(zemin_renk=K.P["cimen"], nesneler=[("futbol_kale_yan", 0.5, 0.9, 0.6)]), dict(zemin_renk=K.P["acik_gri"], nesneler=[("kalem", 0.3, 0.6, 0.35, "merkez", 30), ("cetvel", 0.6, 0.6, 0.08, "merkez"), ("kitap_acik", 0.5, 0.9, 0.25)])],
          4, 1, ["I", "II", "III", "IV"], W=1600, H=560),
  cizim="4 panel: çatal-kaşık, kedi, futbol kalesi, kalem-cetvel-kitap.", uyaran="resim", beceri="yazmaya hazırlık")

# 16
T("K1 Öncüllü", "zor", "W6",
  "Ali wrote a paragraph about his classroom. His teacher wrote a note.\n<i>Teacher's note:</i> \"Good ideas, Ali! Check your capital letters: 'monday' and 'english'. Add one sentence about your favourite lesson.\"\n\nI. Ali must write 'Monday' and 'English' with capital letters.\nII. Ali's paragraph needs more sentences about his favourite lesson.\nIII. The teacher doesn't like Ali's ideas.\n\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "Ek cümle önerisini atlama."), ("II and III", "'Good ideas' övgüsünü görmeme."), ("I, II and III", "III'ün öğretmen notuyla çeliştiğini görmeme.")],
  "Geri bildirimi okuyup yazını geliştirme adımlarını belirle.", "Not: büyük harf, favori ders cümlesi, fikirler iyi.", "I ve II.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.35, 0.68, 0.35)], kisiler=[("ali", "yan_oturan", 0.3, 0.6), ("ogrt_e", "yan_duz", 0.75, 0.75, True)], nesneler=[("kitap_acik", 0.5, 0.685, 0.1)])),
  cizim="Masasında yazan Ali ve yanında öğretmen.", uyaran="resim", beceri="yazıyı geri bildirimle düzeltme")

# 17
T("K3 Olumsuz kök", "orta", "W5", kt="olumsuz",
  kok="Defne is writing a 'Welcome' card for a new student, Lucy.\n\n**Which sentence should Defne <u>NOT</u> write on the card?**",
  dogru="Don't come to our classroom. It's very small.",
  celd=[("Welcome to 5/A, Lucy!", "Karşılama cümlesi uygun."), ("Our teacher is Ms. Demir. She is very kind.", "Yararlı bilgi."), ("You can sit next to me.", "Arkadaşça teklif.")],
  ilke="Karşılama kartında olumlu ve yardımcı cümleler olur.", veri="Amaç: yeni öğrenciyi karşılamak.", sonuc="Olumsuz/kırıcı cümle yazılmaz.",
  g=sahne(dict(ham=[lambda W, H: K.davetiye_kart(W * 0.2, H * 0.08, W * 0.6, H * 0.84, K.P["acik_mavi"], ["balonlar", "kitap_acik"])]),
          [kutu(0.3, 0.34, 0.4, 0.12, "WELCOME!", kalin=True, maks=56)]),
  cizim="Mavi kenarlı karşılama kartı, 'WELCOME!' başlığı.", uyaran="kart", beceri="amaca uygun yazma")

# 18
T("K7 Sıralama", "zor", "W6",
  "Kerem wrote a paragraph. Put his writing steps in the best order.\nI. I checked my spelling and capital letters.\nII. I made a list of classroom words.\nIII. I wrote my sentences.\nIV. I read a model paragraph.\n\n**Which is the best order?**",
  "IV – II – III – I",
  [("II – IV – I – III", "Kontrolü yazmadan önce yapma."), ("IV – III – II – I", "Sözcük listesini yazdıktan sonra hazırlama."), ("III – IV – II – I", "Yazmayı ilk adım yapma.")],
  "Model okuma → hazırlık → yazma → kontrol.", "IV, II, III, I.", "IV – II – III – I.", uyaran="metin", beceri="yazma süreci")

# 19
T("K9 D/Y dizisi", "kolay", "W2",
  "Read the model note on the board.\n\"Dear students, tomorrow is Friday. We have PE in the garden. Wear your sports shoes. — Mr. Kaya\"\n1. The note is from Mr. Kaya.\n2. The PE lesson is in the classroom.\n3. The students need sports shoes.\n4. The note is about Friday.\n\n**Which of the following shows True (T) and False (F) in order?**",
  "T – F – T – T",
  [("T – T – T – T", "Yer bilgisini kaçırma."), ("F – F – T – T", "İmzayı görmeme."), ("T – F – F – T", "Ayakkabı bilgisini kaçırma.")],
  "Model notun bölümlerini (kimden, ne, nerede) bul.", "Mr. Kaya; garden; sports shoes; Friday.", "T – F – T – T.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_gosteren", 0.15, 0.76)], nesneler=[("spor_ayakkabi", 0.85, 0.95, 0.15)])),
  cizim="Sınıfta tahtayı gösteren Mr. Kaya; köşede spor ayakkabısı.", uyaran="resim", beceri="model not")

# 20
T("K13 Görüş değerlendirme", "orta", "W1", kt="görüş",
  kok="The teacher says: \"Write a paragraph about your school timetable.\" Four students prepare.\n<i>Ali:</i> I'm looking at my timetable.\n<i>Elif:</i> I'm writing the days of the week.\n<i>Can:</i> I'm drawing my cat.\n<i>Defne:</i> I'm writing the names of the lessons.\n\n**Who are preparing correctly for the writing task?**",
  dogru="Ali, Elif and Defne",
  celd=[("Ali and Can", "Kedi çizmek konuyla ilgisiz."), ("Elif, Can and Defne", "Can'ın hazırlığını kabul etme."), ("Elif and Defne", "Programa bakan Ali'yi atlama.")],
  ilke="Hazırlık konuyla (ders programı) ilgili olmalı.", veri="Can'ın hazırlığı konu dışı.", sonuc="Ali, Elif, Defne.",
  uyaran="metin", beceri="yazmaya hazırlık")

# ---------------- OYSS
O("kolay", "W4", "Look at the picture of the classroom.",
  [("Write two sentences about the classroom. Use 'There is' or 'There are'.", "There is a board. There is a computer on the desk. (Her cümle 2 puan.)", 4, "Resimdeki bir nesneyle 'There is/are' doğru kullanılmış tek cümle 2 puan; resimde olmayan bir nesne yazılmışsa o cümle puan almaz."),
   ("Write one classroom rule.", "Don't run in the classroom. / Raise your hand.", 2, None)],
  "Resme göre cümle ve kural yazma.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.35, 0.68, 0.35)], nesneler=[("bilgisayar", 0.52, 0.685, 0.2), ("okul_cantasi", 0.88, 0.97, 0.25)])),
  cizim="Sınıf: masada bilgisayar, yerde çanta.", uyaran="resim", beceri="betimleme")
O("orta", "W3", "Complete the form for the school art club.",
  [("Write your name, age and class.", "Name: … Age: … Class: … (Her alan 1 puan.)", 3, "Ad, yaş ve sınıf alanlarından her doğru doldurulan 1 puan; yaş sayı yerine yazıyla da kabul."),
   ("Write your favourite lesson and one reason.", "My favourite lesson is Art because I like painting. (Ders 1 + gerekçe 2.)", 3, "Ders adı doğru ama 'because …' gerekçesi yoksa 1 puan.")],
  "Form doldurma.", g=sahne(dict(ham=[lambda W, H: K.rect(W * 0.05, H * 0.05, W * 0.9, H * 0.9, "#FFFFFF", rx=18, sw=4)], nesneler=[("boya_paleti", 0.85, 0.25, 0.2, "merkez")]),
                       [kutu(0.08, 0.08, 0.6, 0.12, "ART CLUB FORM", kalin=True, maks=50), kutu(0.08, 0.28, 0.6, 0.1, "Name: ______", maks=60),
                        kutu(0.08, 0.42, 0.6, 0.1, "Age: ______   Class: ______", maks=60), kutu(0.08, 0.56, 0.6, 0.1, "Favourite lesson: ______", maks=60)]),
  cizim="Boş resim kulübü formu.", uyaran="form", beceri="form doldurma")
O("orta", "W5", "Look at your friend's timetable for Wednesday: Art, then Science.",
  [("Write a short note to your friend about Wednesday (2 sentences).", "On Wednesday we have Art and Science. Bring your paints and lab coat. (Bilgi 2 + hatırlatma 2.)", 4, "Yalnız Çarşamba derslerini (Art, Science) veren ya da yalnız getirilecekleri hatırlatan tek cümle 2 puan."),
   ("Write what your friend must bring.", "paints and a lab coat", 2, "'paints' ya da 'lab coat'tan yalnız biri yazılmışsa 1 puan.")],
  "Programdaki bilgiyi nota dönüştürme.", g=program([["boya_paleti"], ["mikroskop"]], ["Wednesday"], ["1st", "2nd"], W=900, H=700),
  cizim="Çarşamba: resim, fen.", uyaran="tablo", beceri="bilgiyi yeni metinde kullanma")
O("zor", "W2", "Read the model paragraph.\n\"Hi! I'm Ece. I'm in 5/B. We have Maths on Mondays and PE on Fridays. My favourite lesson is Music because I love singing.\"",
  [("Write Ece's favourite lesson and the reason.", "Music, because she loves singing.", 3, "Ders (Music) doğru, gerekçe (singing) yoksa 1 puan."),
   ("Write a similar paragraph about yourself (3–4 sentences).", "Hi! I'm … I'm in 5/… We have … on … My favourite lesson is … because … (İçerik 4 + dil 3.)", 7, "Ad, sınıf, ders ve gerekçe bilgilerinden en az üçü var ama cümle yapılarında hata çoksa 3 puan; yalnız iki bilgi varsa 2 puan.")],
  "Modeli inceleyip kendine uyarlama.", uyaran="metin", beceri="model temelli yazma")
O("zor", "W6", "Read Kerem's paragraph and the teacher's note.\nKerem: \"my school is big. We have english on tuesday. I like it.\"\nTeacher: \"Check your capital letters, Kerem.\"",
  [("Rewrite Kerem's paragraph with correct capital letters.", "My school is big. We have English on Tuesday. I like it.", 4, "Her düzeltilen sözcük 1 puan (My, English, Tuesday)."),
   ("Write one more sentence for Kerem's paragraph.", "My teacher is very kind. / There are 25 students in my class.", 2, None)],
  "Geri bildirime göre yazıyı düzeltme.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.35, 0.68, 0.35)], kisiler=[("kerem", "yan_oturan", 0.3, 0.6)], nesneler=[("kitap_acik", 0.5, 0.685, 0.1)])),
  cizim="Masasında yazan Kerem.", uyaran="resim", beceri="yazıyı gözden geçirme")
