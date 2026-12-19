# 5. sınıf · Theme 1 School Life · Yazma (W1–W6) · 20 test + 5 OYSS
D = "ENG.5.1_Yazma/"

T("K2 En uygun", "kolay", "W1",
  "Emre is sitting at his desk. He wants to write a short text for the school magazine, and he is thinking about his school and a club.\n\n**According to Emre's thought bubble, which title is the best for his text?**",
  "My School and My Chess Club",
  [("My Summer Holiday", "Düşünce balonundaki okul ve kulüple ilgisiz."), ("My Favourite Food", "Konu dışı."), ("A Trip to Japan", "Konu dışı.")],
  "Yazmaya hazırlıkta konu ve başlık düşünce balonundan belirlenir.", "Düşünce balonu: okul binası ve satranç.", "Başlık okul ve satranç kulübünü içermeli.",
  g=havuz(D + "ING5_T1W_G07.png"), cizim="Masada yazan Emre; düşünce balonunda okul ve satranç.", uyaran="resim", beceri="yazmaya hazırlık")

T("K1 Öncüllü", "orta", "W2",
  "Ms. Aydın shows Zeynep's notebook to the class as a model text.\n\"Hi! I'm Zeynep. I'm in 5/A at Atatürk Secondary School. I'm in the chess club. We meet on Wednesdays in Room 12. I love chess because it's a thinking game.\"\n\nI. The text gives the name of Zeynep's school.\nII. The text tells when the club meets.\nIII. The text tells why Zeynep likes chess.\n\n**Which statements about Zeynep's model text are correct?**",
  "I, II and III",
  [("I and II", "'because' ile verilen gerekçeyi kaçırma."), ("II and III", "Okul adını kaçırma."), ("I only", "Gün ve gerekçe bilgisini kaçırma.")],
  "Model metnin bölümlerini (tanıtım, kulüp, zaman, gerekçe) bul.", "Atatürk Secondary School; Wednesdays; because it's a thinking game.", "Üçü de doğru.",
  g=belgeli(D + "ING5_T1W_G08.png", [("metin", (0.17, 0.49, 0.68, 0.43), ["Hi! I'm Zeynep. I'm in 5/A at Atatürk Secondary School. I'm in the chess club. We meet on Wednesdays in Room 12. I love chess because it's a thinking game."], {"punto": 48, "cizgi": (0.5282, 0.05506)})]), cizim="Defterde satranç kulübü fotoğrafı ve metin satırları.", uyaran="model metin", beceri="modeli inceleme")

T("K6 Eşleştirme", "orta", "W3",
  "Before writing about her school, Elif draws a mind map with four branches: people, places, rules and clubs. She has four notes.\n1. Ms. Arslan, Mr. Kaya\n2. Don't use your phone.\n3. library, canteen\n4. music, chess\n\n**Which option matches Elif's notes with the branches of her mind map?**",
  "1 – people, 2 – rules, 3 – places, 4 – clubs",
  [("1 – people, 2 – clubs, 3 – places, 4 – rules", "Kural ile kulübü karıştırma."), ("1 – places, 2 – rules, 3 – people, 4 – clubs", "Kişi ile yeri karıştırma."), ("1 – people, 2 – rules, 3 – clubs, 4 – places", "Yer ile kulübü karıştırma.")],
  "Notları zihin haritası dallarına göre düzenle.", "Dallar: öğretmen (kişiler), kütüphane (yerler), telefon (kurallar), gitar (kulüpler).", "1–people, 2–rules, 3–places, 4–clubs.",
  g=havuz(D + "ING5_T1W_G09.png"), cizim="Zihin haritası: ortada okul; dallarda öğretmen, kütüphane, telefon, gitar.", uyaran="şema", beceri="içeriği düzenleme")

T("K8 Boşluk doldurma", "kolay", "W4",
  "The class makes a photo album. Ali writes a caption for photo I.\n\"Ali is ______ .\"\n\n**Which words complete Ali's caption for photo I?**",
  "in the library",
  [("in the lab", "II. resim."), ("in the sports field", "III. resim."), ("in the art room", "IV. resim.")],
  "Resimdeki yeri doğru sözcükle yaz.", "I Ali kütüphanede.", "in the library.",
  g=havuz(D + "ING5_T1W_G10.png", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel: Ali kütüphanede, Zeynep laboratuvarda, Emre spor sahasında, Elif resim odasında.", uyaran="resim", beceri="resme göre cümle")

T("K10 Hata bulma", "orta", "W6", kt="olumsuz",
  kok="Can uses a checklist after writing his text. He ticks the things in his text.\n1. I introduced myself.  2. I wrote about a place at school.  3. I wrote a school rule.  4. I wrote about my club.\nThe first and third boxes are ticked.\n\n**According to the checklist, what is <u>NOT</u> in Can's text yet?**",
  dogru="a place at school and his club",
  celd=[("his name and a school rule", "Bunlar işaretli; metinde var."), ("a school rule and his club", "Kural işaretli."), ("his name and his club", "Tanıtım işaretli.")],
  ilke="İşaretsiz maddeler metinde eksik olanlardır.", veri="Kutu 1 ve 3 işaretli; 2 ve 4 boş.", sonuc="Yer ve kulüp eksik.",
  g=belgeli(D + "ING5_T1W_G11.png", [("baslik", (0.17, 0.04, 0.66, 0.12), "MY WRITING CHECKLIST", {"punto": 52})] + [("metin", (0.27, 0.215 + i * 0.18, 0.45, 0.13), [t], {"punto": 44}) for i, t in enumerate(["1. I introduced myself.", "2. I wrote about a place at school.", "3. I wrote a school rule.", "4. I wrote about my club."])]), cizim="Yazma kontrol listesi: 4 satır, 1. ve 3. kutu işaretli.", uyaran="kontrol listesi", beceri="yazmayı değerlendirme")

T("Görsel seçenek", "kolay", "W5",
  "Defne writes a text for a school poster.\n\"Happy 23 April! Today is a great day for all children. We are singing songs and dancing in the school garden.\"\n\n**Which of the four posters on the board is the best for Defne's text?**",
  "III",
  [("I", "Kurallar afişi."), ("II", "Kulüp afişi."), ("IV", "Ülkeler (küre) afişi.")],
  "Metnin türü ve konusu (bayram) afişle eşleşir.", "I kurallar, II kulüp, III bayram, IV ülkeler.", "III.",
  g=belgeli(D + "ING5_T1W_G12.png", [("baslik", (0.0512 + i * 0.2467, 0.307, 0.148, 0.068), t, {"punto": 30}) for i, t in enumerate(["CLASS RULES", "MUSIC CLUB", "CHILDREN'S DAY", "PEN FRIENDS"])] + [("metin", (0.048 + i * 0.2467, 0.43, 0.16, 0.25), [m], {"punto": 34, "hiza": "orta"}) for i, m in enumerate(["Don't use your phone in class.", "Come and sing with us!", "Join the celebration!", "Write to a friend in another country!"])], [bant(4, 1, 0.14, ["I", "II", "III", "IV"])]), cizim="4 küçük afiş: kurallar, kulüp, bayram, küre.", uyaran="resim", beceri="metin türü")

T("K7 Sıralama", "kolay", "W1",
  "Elif's teacher takes photos (I–III) while Elif is working on her text.\na) Elif reads her text to the class.\nb) Elif sits at the table and writes her text.\nc) Elif stands up and checks her text for mistakes.\n\n**Which order of sentences matches photos I, II and III?**",
  "b – c – a",
  [("c – b – a", "Yazmadan önce kontrol etme."), ("b – a – c", "Kontrol etmeden sınıfa okuma."), ("a – b – c", "Süreci tersten kurma.")],
  "Yazma süreci: yazma → kontrol → paylaşma; resimler de bu sırayı gösterir.", "I masada oturup yazıyor, II ayakta kâğıtlarına eğilip kontrol ediyor, III sınıfta okuyor.", "b – c – a.",
  g=havuz(D + "ING5_T1W_G13.png", [bant(3, 1, 0.14, ["I", "II", "III"])]), cizim="3 panel yazma süreci.", uyaran="resim", beceri="yazma süreci")

T("K3 Olumsuz kök", "orta", "W4", kt="olumsuz",
  kok="There is an empty rules poster on the classroom wall. Kerem writes a rule for each sign on it.\n\n**Which of Kerem's rules does <u>NOT</u> match a sign on the poster?**",
  dogru="Don't run in the corridor.",
  celd=[("Don't use your phone.", "Telefon işareti var."), ("Don't eat in class.", "Sandviç işareti var."), ("Don't take photos.", "Kamera işareti var.")],
  ilke="Her kuralı işaretle karşılaştır.", veri="İşaretler: telefon, sandviç, top, kamera.", sonuc="Koşma işareti yok.",
  g=belgeli(D + "ING5_T1W_G02.png", [("baslik", (0.08, 0.03, 0.84, 0.13), "OUR CLASS RULES", {"punto": 90})] + [("metin", (0.29, 0.19 + i * 0.188 + 0.03, 0.6, 0.13), [f"{i + 1}.  ______________________"], {"punto": 60}) for i in range(4)]), cizim="Kurallar afişi: telefon, yiyecek, top, kamera yasak işaretleri.", uyaran="afiş", beceri="kural yazma")

T("K8 Boşluk doldurma", "orta", "W5",
  "Elif writes an e-mail to her new pen friend in England.\n\"Dear Lucy,\nMy name is Elif. I'm ______ Türkiye. I'm eleven years old. My school is in İzmir. I'm in the music club.\nBest wishes,\nElif\"\n\n**Which word completes the gap in Elif's e-mail?**",
  "from",
  [("in", "'I'm in Türkiye' bulunduğu yeri anlatır; tanıtım kalıbı 'from'."), ("at", "Ülke adıyla kullanılmaz."), ("on", "Ülke adıyla kullanılmaz.")],
  "Kendini tanıtırken 'I'm from + ülke' kalıbı kullanılır.", "I'm ___ Türkiye.", "from.",
  g=belgeli(D + "ING5_T1W_G03.png", [("baslik", (0.0572, 0.1504 + i * 0.0644, 0.0816, 0.046), a, {"punto": 30}) for i, a in enumerate(["From", "To", "Subject"])] + [("metin", (0.1524, 0.1504 + i * 0.0644, 0.5304, 0.046), [v], {"punto": 30, "temiz": False, "ic": 0.02}) for i, v in enumerate(["elif.demir@mail.com", "lucy.brown@mail.com", "My first e-mail"])] + [("metin", (0.058, 0.385, 0.625, 0.53), ["Dear Lucy,", "My name is Elif. I'm ______ Türkiye. I'm eleven years old. My school is in İzmir. I'm in the music club.", "Best wishes,", "Elif"], {"punto": 40, "aralik": 1.5})]), cizim="E-posta penceresi; yanda küre ve Elif portresi.", uyaran="e-posta", beceri="e-posta yazma")

T("K2 En uygun", "orta", "W5",
  "Defne is writing a postcard to her grandma on 29 October.\n\n**Which sentence is the best for Defne's postcard?**",
  "Happy Republic Day! Long live the Republic!",
  [("Happy birthday! Have a nice party!", "Doğum günü kartı."), ("Welcome to our library!", "Kütüphane duyurusu."), ("Don't use your phone in class.", "Kural cümlesi.")],
  "Kart, bayramın adını ve kutlama ifadesini içerir.", "Kartpostal: bayram süslü okul bahçesi; 29 October.", "Republic Day kutlaması.",
  g=havuz(D + "ING5_T1W_G05.png"), cizim="Kartpostal: ön yüzde bayram süslü okul bahçesi, arka yüzde satırlar.", uyaran="kartpostal", beceri="kutlama kartı")

T("K9 D/Y dizisi", "orta", "W2",
  "Kerem reads his text in the English club.\n\"My name is Kerem. I'm from Türkiye. I'm in 5/C. My favourite place at school is the sports field. I'm in the football club. We play every Friday.\"\n1. Kerem writes his class.\n2. Kerem writes his favourite lesson.\n3. Kerem writes the day of his club.\n4. Kerem writes his age.\n\n**Which option shows True (T) and False (F) for the sentences about Kerem's text?**",
  "T – F – T – F",
  [("T – T – T – F", "Favori yer ile favori dersi karıştırma."), ("T – F – T – T", "Metinde yaş bilgisi yok."), ("F – F – T – F", "'5/C' sınıf bilgisini kaçırma.")],
  "Modelde hangi bilgilerin olduğunu tek tek sına.", "Sınıf 5/C ✓; favori ders yok; Friday ✓; yaş yok.", "T – F – T – F.",
  uyaran="model metin", beceri="modeli inceleme")

T("K5 Çok sütunlu", "zor", "W3",
  "Ece is planning her text about her school. She has four sticky notes (a–d), and she wants to put them into two parts of her plan: \"My school\" and \"My club\".\n\n**Which option puts Ece's sticky notes into the correct parts?**",
  ["a, c", "b, d"],
  [(["a, b", "c, d"], "Kulüp gününü okul bilgisi sanma."), (["a, d", "b, c"], "Kantin bilgisini kulüp sanma."), (["c, d", "a, b"], "Bölümleri tersine çevirme.")],
  "Notları konusuna göre gruplandır.", "a kütüphane, b kulüp günü Salı, c kantin, d deney.", "Okul: a, c · Kulüp: b, d.",
  sutun=["My school", "My club"],
  g=V.kartlar([dict(baslik="a", ikon="kitap_yigini", satirlar=["There is a big library."]), dict(baslik="b", ikon="mikroskop", satirlar=["We meet on Tuesdays."]),
               dict(baslik="c", ikon="sandvic", satirlar=["Our canteen is next to the gym."]), dict(baslik="d", ikon="beherglas", satirlar=["We do experiments."])], punto=34),
  cizim="Ece'nin dört yapışkan notu (a–d): resim ve cümle; bölüm adı yazmaz.", uyaran="şema", beceri="içerik düzenleme")

T("K2 En uygun (grafik)", "zor", "W4", grafik=True,
  kok="Yusuf asks his classmates about their favourite school club and draws a chart. He wants to write one sentence about the results for his report.\n\n**Which sentence about the chart is correct for Yusuf's report?**",
  dogru="The football club is the most popular club, and only three students like the chess club.",
  celd=[("The music club is the most popular club, and only three students like the art club.", "En yüksek sütunu yanlış okuma."),
        ("The football club is the most popular club, and only three students like the art club.", "Resim kulübü 5; satranç 3."),
        ("All of my classmates like the chess club, and nobody likes the football club.", "Grafikle çelişir.")],
  ilke="Grafikteki bilgileri doğru cümleye aktar.", veri="Football 10, music 7, art 5, chess 3.", sonuc="Futbol en çok, satranç 3.",
  g=cubuk([10, 7, 5, 3], ["futbol_topu", "gitar", "boya_paleti", "satranc"], ["Football", "Music", "Art", "Chess"], 12, 6), cizim="Sütun grafiği: futbol 10, müzik 7, resim 5, satranç 3.", uyaran="grafik", beceri="grafikten yazma")

T("K13 Görüş değerlendirme", "zor", "W6", kt="görüş",
  kok="Ayşe writes a short text in her notebook. Four friends read it and give feedback.\n<i>Ece:</i> You should start \"türkiye\" with a capital letter.\n<i>Kerem:</i> You should start \"my\" with a capital letter.\n<i>Yusuf:</i> You should write your phone number too.\n<i>Can:</i> You should not use full stops.\n\n**Whose feedback on Ayşe's text is useful and correct?**",
  dogru="Ece and Kerem",
  celd=[("Ece, Kerem and Yusuf", "Telefon numarası tanıtım yazısına gerekmez; kişisel bilgi paylaşılmaz."), ("Kerem, Yusuf and Can", "Nokta kullanılmalı; Can yanlış."), ("Ece and Can", "Can'ın önerisi yanlış.")],
  ilke="Yazıyı yazım, noktalama ve içerik bakımından değerlendir.", veri="Defter: 'I'm from türkiye.' ve 'my favourite place…' küçük harfle; telefon numarası gereksiz.", sonuc="Ece ve Kerem doğru.",
  g=V.pano("Ayşe's notebook", ["I'm Ayşe. I'm from türkiye.", "I'm in 5/B.", "my favourite place is the library.", "I love reading."], mantar=False, renk=V.PEMBE, punto=52),
  cizim="Ayşe'nin defter sayfası: dört cümle, iki büyük harf hatası.", uyaran="metin", beceri="yazmayı değerlendirme")

T("K2 En uygun", "zor", "W5", uzun=True,
  kok="Hans from Germany sends you an e-mail: \"Hi! Tell me about your school, please. Is it big? What clubs are there?\"\n\n**Which reply answers all of Hans's questions?**",
  dogru="Hi Hans! My school is very big. There is a library and a gym. There are music, chess and science clubs.",
  celd=[("Hi Hans! I'm from Türkiye. I'm eleven years old, and my favourite lesson is Maths.", "Okul ve kulüp sorularını cevaplamaz."),
        ("Hi Hans! My school is very big. There is a library, a lab and a canteen in my school.", "Kulüp sorusunu cevaplamaz."),
        ("Hi Hans! There are music and chess clubs. You can't use your phone in the library.", "Büyüklük sorusunu cevaplamaz.")],
  ilke="Yanıt e-postadaki her soruyu karşılamalı.", veri="Sorular: büyük mü? hangi kulüpler?", sonuc="İlk seçenek ikisini de cevaplar.",
  uyaran="e-posta", beceri="e-postaya yanıt")

T("Tip3k Karar", "orta", "W4",
  "Zeynep wants to join the art club. She must write the day and the room of her club on her form, so she checks the club table.\n\n**According to the club table, what does Zeynep write on her form?**",
  "Thursday – Room 3",
  [("Monday – Music room", "Gitar: müzik kulübü."), ("Wednesday – Room 12", "Satranç kulübü."), ("Thursday – Room 12", "Gün doğru, oda satranç kulübünün.")],
  "Kulüp adını tablodaki resimle eşle; gün ve odayı aynı satırdan oku.", "Gitar Mon Music room · Satranç Wed Room 12 · Palet Thu Room 3 · Top Fri Sports field.", "Thursday – Room 3.",
  g=V.tablo(["Club", "Day", "Room", "Teacher"], [["ikon:gitar", "Monday", "Music room", "Mr. Öz"], ["ikon:satranc", "Wednesday", "Room 12", "Mr. Kaya"], ["ikon:boya_paleti", "Thursday", "Room 3", "Ms. Ak"], ["ikon:futbol_topu", "Friday", "Sports field", "Mr. Tan"]],
            baslik="Our Clubs", renk=V.TURUNCU, punto=40),
  cizim="Kulüp tablosu: kulüp resmi, gün, oda, öğretmen.", uyaran="tablo", beceri="form doldurma")

T("K7 Sıralama", "orta", "W3",
  "Can writes four sentences for the school website, but they are not in order.\nI. I'm in the science club, and we meet on Mondays.\nII. Hello! My name is Can, and I'm in 5/D.\nIII. See you at the science fair!\nIV. In the club, we do experiments in the lab.\n\n**Which order makes a good paragraph from Can's sentences?**",
  "II – I – IV – III",
  [("II – IV – I – III", "Kulübü tanıtmadan ayrıntı verme."), ("I – II – IV – III", "Tanıtmayı başa koymama."), ("II – I – III – IV", "Kapanışı ortaya koyma.")],
  "Paragraf: tanıtım → konu → ayrıntı → kapanış.", "II tanıtım, I kulüp, IV ayrıntı, III kapanış.", "II – I – IV – III.",
  uyaran="metin", beceri="paragraf düzeni")

T("K3 Olumsuz kök", "zor", "W2", kt="olumsuz",
  kok="Elif is filling in a club form at the school office. She has already written some of her information.\n\n**Which information does Elif <u>NOT</u> need to write on the form?**",
  dogru="her favourite food",
  celd=[("her age", "Formda yaş satırı var."), ("her class", "Formda sınıf satırı var."), ("the reason for her choice", "Formda 'Why?' satırı var.")],
  ilke="Form alanlarını incele; formda olmayan bilgiyi bul.", veri="Form: Name, Class, Age, Club, Why this club?", sonuc="Yemek bilgisi istenmez.",
  g=V.form("CLUB APPLICATION FORM", [("Name", "Elif Demir"), ("Class", "5/B"), ("Age", ""), ("Club", "music club"), ("Why?", "")], foto="elif", renk=V.MOR),
  cizim="Kulüp başvuru formu: ad, sınıf, yaş, kulüp, neden; bazıları dolu.", uyaran="form", beceri="form inceleme")

T("K6 Eşleştirme", "orta", "W5",
  "Mr. Kaya collects four short texts from the school.\n1. \"Join the music club! Mondays at 3 p.m.\"\n2. \"Dear Marco, how are you? I'm fine.\"\n3. \"Happy Republic Day, Grandma!\"\n4. \"Don't run in the corridor.\"\na) a postcard  b) a poster  c) a rule  d) an e-mail\n\n**Which option matches Mr. Kaya's texts with their types?**",
  "1 – b, 2 – d, 3 – a, 4 – c",
  [("1 – b, 2 – a, 3 – d, 4 – c", "E-posta ile kartpostalı karıştırma."), ("1 – c, 2 – d, 3 – a, 4 – b", "Afiş ile kuralı karıştırma."), ("1 – d, 2 – b, 3 – a, 4 – c", "Afiş ile e-postayı karıştırma.")],
  "Metin türünü amacından tanı.", "Davet → afiş; Dear → e-posta; kutlama → kart; Don't → kural.", "1–b, 2–d, 3–a, 4–c.", uyaran="metin", beceri="metin türleri")

T("K1 Öncüllü", "kolay", "W1",
  "Before writing a short text about Zeynep, Can looks at her profile card.\n\nI. Zeynep likes music.\nII. Zeynep likes reading.\nIII. Zeynep likes football.\n\n**According to the profile card, which ideas can Can use in his text?**",
  "I and II",
  [("I only", "Kitap ikonunu kaçırma."), ("II and III", "Gitar ikonunu kaçırma; top ikonu yok."), ("I, II and III", "Kartta olmayan futbolu ekleme.")],
  "Yazmadan önce kaynaktaki bilgileri topla.", "Kartta gitar ve kitap ikonu var.", "I ve II.",
  g=havuz(D + "ING5_T1W_G04.png"), cizim="Profil kartı: Zeynep portresi, gitar ve kitap ikonları.", uyaran="resim", beceri="yazmaya hazırlık")

# ---------------- OYSS
O("kolay", "W4", "At 10 o'clock, the teacher checks where four students are and writes it on a table for the school magazine.",
  [("Write one sentence about Ali.", "Ali is in the library.", 2, None),
   ("Write one sentence about Zeynep.", "Zeynep is in the lab.", 2, None),
   ("Write one sentence each about Emre and Elif.", "Emre is in the sports field. Elif is in the art room.", 4, "Biri doğru ise 2 puan.")],
  "Çizelgeye bakıp cümle yazma.",
  g=V.tablo(["Student", "Where?", "What?"], [["Ali", "ikon:kitap_yigini", "reading"], ["Zeynep", "ikon:mikroskop", "experiment"], ["Emre", "ikon:futbol_topu", "football"], ["Elif", "ikon:boya_paleti", "painting"]],
            satir_ikon=["ali", "zeynep", "emre", "elif"], baslik="10:00 · Where are they?", renk=V.MAVI, punto=40),
  cizim="Çizelge: dört öğrenci, bulunduğu yerin resmi ve yaptığı iş.", uyaran="tablo", beceri="resme göre cümle")
O("orta", "W4", "The students of 5/C draw four signs for the class rules poster, but they don't write the rules yet.",
  [("Write three rules for the signs. Use \"Don't …\".", "Don't use your phone. Don't eat pizza in class. Don't take photos. / Don't play ball.", 6, "İki doğru 4, bir doğru 2 puan."),
   ("Write one more rule for your school.", "Keep the school clean. / Be on time. (Uygun kural 2 puan.)", 2, None)],
  "İşaretlerden kural cümlesi yazma.",
  g=V.isaretler([("akilli_telefon", False, None), ("pizza", False, None), ("kamera", False, None), ("futbol_topu", False, None)], H=460),
  cizim="Dört yasak işareti: telefon, pizza, kamera, top; kural yazılmamış.", uyaran="afiş", beceri="kural yazma")
O("orta", "W5", "The school office gives every new student a club application form. Fill it in for yourself.",
  [("Write your name, class and age.", "My name is … I'm in 5/… I'm … years old.", 3, "İki bilgi doğru ise 2, bir bilgi 1 puan."),
   ("Write which club you want to join and why.", "I want to join the chess club because I love thinking games. (Kulüp 2 + gerekçe 2 puan.)", 4, "Gerekçesiz 2 puan.")],
  "Form doldurma ve gerekçe yazma.",
  g=V.form("NEW STUDENT · CLUB FORM", [("Name", ""), ("Class", ""), ("Age", ""), ("Club", ""), ("Because…", "")], ikon="okul", renk=V.YESIL),
  cizim="Boş kulüp başvuru formu: ad, sınıf, yaş, kulüp, gerekçe satırları.", uyaran="form", beceri="form doldurma")
O("zor", "W5", "Lucy is your new pen friend. Her profile card is on the pen friend website. Write an e-mail to her (4–5 sentences).",
  [("Introduce yourself: your name, country and class.", "Hi Lucy! I'm Can. I'm from Türkiye. I'm in 5/A.", 4, "İki bilgi 2 puan."),
   ("Write about your school and your club.", "My school is big. There is a library. I'm in the music club.", 4, "Yalnız biri 2 puan."),
   ("Ask Lucy one question about her card.", "Do you like drama? / What is London like? / When does your drama club meet?", 2, None)],
  "Profil kartına göre e-posta: tanıtım + okul/kulüp + soru.",
  g=V.form("PEN FRIEND PROFILE", [("Name", "Lucy Brown"), ("Country", "England"), ("City", "London"), ("Age", "11"), ("Club", "drama club")], foto="ayse", renk=V.KIRMIZI),
  cizim="Mektup arkadaşı Lucy'nin profil kartı: ülke, şehir, yaş, kulüp.", uyaran="e-posta", beceri="e-posta yazma")
O("zor", "W6", "Your friend Ali writes a short text for the class blog and asks for your feedback: \"I'm ali. I'm in 5/C. My school is big.\"",
  [("Find one mistake in Ali's text and write it correctly.", "ali → Ali (özel ad büyük harfle)", 2, None),
   ("What information can Ali add to his text? Write two ideas.", "his country / his club / his favourite place / a school rule", 4, "Bir fikir 2 puan."),
   ("Write one sentence to tell Ali what you like about his text.", "I like your text because it is short and clear.", 2, None)],
  "Arkadaş metnini değerlendirme.", uyaran="metin", beceri="yazmayı değerlendirme")

# Kısmi puan ölçütleri (her alt maddenin kendi cevabına göre)
_KISMI = {(1, 3): 'Emre (sports field) ya da Elif (art room) için yalnız biri doğru cümle: 2 puan.', (2, 1): 'İşaretlerdeki yasaklardan ikisi doğru emir cümlesiyle: 4 puan; biri: 2 puan.', (3, 1): 'Ad, sınıf ve yaştan ikisi doğru: 2 puan; biri: 1 puan.', (3, 2): "Kulübü yazar (ör. 'I want to join the chess club.') ama 'because' ile gerekçe yok: 2 puan.", (4, 1): 'Ad, ülke ve sınıftan yalnız ikisini yazar: 2 puan.', (4, 2): 'Okulunu ya da kulübünü yazar, ikisini birlikte yazmaz: 2 puan.', (5, 2): "Ali'nin metnine eklenecek tek bir uygun fikir (ör. his club): 2 puan."}
for (_i, _j), _k in _KISMI.items():
    _p = O_LIST[_i - 1]["parts"][_j - 1]
    O_LIST[_i - 1]["parts"][_j - 1] = (_p[0], _p[1], _p[2], _k)
