# 5. sınıf · Theme 1 School Life · Yazma (W1–W6) · 20 test + 5 OYSS
D = "ENG.5.1_Yazma/"

T("K2 En uygun", "kolay", "W1",
  "Emre wants to write a short text about his school. Look at the picture. He is thinking about his school and a club.\n\n**Which title is the best for Emre's text?**",
  "My School and My Chess Club",
  [("My Summer Holiday", "Düşünce balonundaki okul ve kulüple ilgisiz."), ("My Favourite Food", "Konu dışı."), ("A Trip to Japan", "Konu dışı.")],
  "Yazmaya hazırlıkta konu ve başlık düşünce balonundan belirlenir.", "Düşünce balonu: okul binası ve satranç.", "Başlık okul ve satranç kulübünü içermeli.",
  g=havuz(D + "ING5_T1W_G07.png"), cizim="Masada yazan Emre; düşünce balonunda okul ve satranç.", uyaran="resim", beceri="yazmaya hazırlık")

T("K1 Öncüllü", "orta", "W2",
  "Read Zeynep's model text about her club.\n\"Hi! I'm Zeynep. I'm in 5/A at Atatürk Secondary School. I'm in the chess club. We meet on Wednesdays in Room 12. I love chess because it's a thinking game.\"\n\nI. The text gives the name of Zeynep's school.\nII. The text tells when the club meets.\nIII. The text tells why Zeynep likes chess.\n\n**Which of the statements above are correct?**",
  "I, II and III",
  [("I and II", "'because' ile verilen gerekçeyi kaçırma."), ("II and III", "Okul adını kaçırma."), ("I only", "Gün ve gerekçe bilgisini kaçırma.")],
  "Model metnin bölümlerini (tanıtım, kulüp, zaman, gerekçe) bul.", "Atatürk Secondary School; Wednesdays; because it's a thinking game.", "Üçü de doğru.",
  g=belgeli(D + "ING5_T1W_G08.png", [("metin", (0.17, 0.49, 0.68, 0.43), ["Hi! I'm Zeynep. I'm in 5/A at Atatürk Secondary School. I'm in the chess club. We meet on Wednesdays in Room 12. I love chess because it's a thinking game."], {"punto": 48, "cizgi": (0.5282, 0.05506)})]), cizim="Defterde satranç kulübü fotoğrafı ve metin satırları.", uyaran="model metin", beceri="modeli inceleme")

T("K6 Eşleştirme", "orta", "W3",
  "Elif's mind map has four branches: people, places, rules and clubs. Read her notes.\n1. Ms. Arslan, Mr. Kaya\n2. Don't use your phone.\n3. library, canteen\n4. music, chess\n\n**Which of the following matches the notes with the branches?**",
  "1 – people, 2 – rules, 3 – places, 4 – clubs",
  [("1 – people, 2 – clubs, 3 – places, 4 – rules", "Kural ile kulübü karıştırma."), ("1 – places, 2 – rules, 3 – people, 4 – clubs", "Kişi ile yeri karıştırma."), ("1 – people, 2 – rules, 3 – clubs, 4 – places", "Yer ile kulübü karıştırma.")],
  "Notları zihin haritası dallarına göre düzenle.", "Dallar: öğretmen (kişiler), kütüphane (yerler), telefon (kurallar), gitar (kulüpler).", "1–people, 2–rules, 3–places, 4–clubs.",
  g=havuz(D + "ING5_T1W_G09.png"), cizim="Zihin haritası: ortada okul; dallarda öğretmen, kütüphane, telefon, gitar.", uyaran="şema", beceri="içeriği düzenleme")

T("K8 Boşluk doldurma", "kolay", "W4",
  "Look at the pictures (I–IV). Ali writes one sentence for picture I.\n\"Ali is ______ .\"\n\n**Which of the following completes Ali's sentence?**",
  "in the library",
  [("in the lab", "II. resim."), ("in the sports field", "III. resim."), ("in the art room", "IV. resim.")],
  "Resimdeki yeri doğru sözcükle yaz.", "I Ali kütüphanede.", "in the library.",
  g=havuz(D + "ING5_T1W_G10.png", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel: Ali kütüphanede, Zeynep laboratuvarda, Emre spor sahasında, Elif resim odasında.", uyaran="resim", beceri="resme göre cümle")

T("K10 Hata bulma", "orta", "W6", kt="olumsuz",
  kok="Look at Can's writing checklist. He ticked the things in his text.\n1. I introduced myself.  2. I wrote about a place at school.  3. I wrote a school rule.  4. I wrote about my club.\nThe first and third boxes are ticked.\n\n**What is <u>NOT</u> in Can's text yet?**",
  dogru="a place at school and his club",
  celd=[("his name and a school rule", "Bunlar işaretli; metinde var."), ("a school rule and his club", "Kural işaretli."), ("his name and his club", "Tanıtım işaretli.")],
  ilke="İşaretsiz maddeler metinde eksik olanlardır.", veri="Kutu 1 ve 3 işaretli; 2 ve 4 boş.", sonuc="Yer ve kulüp eksik.",
  g=belgeli(D + "ING5_T1W_G11.png", [("baslik", (0.17, 0.04, 0.66, 0.12), "MY WRITING CHECKLIST", {"punto": 52})] + [("metin", (0.27, 0.215 + i * 0.18, 0.45, 0.13), [t], {"punto": 44}) for i, t in enumerate(["1. I introduced myself.", "2. I wrote about a place at school.", "3. I wrote a school rule.", "4. I wrote about my club."])]), cizim="Yazma kontrol listesi: 4 satır, 1. ve 3. kutu işaretli.", uyaran="kontrol listesi", beceri="yazmayı değerlendirme")

T("Görsel seçenek", "kolay", "W5",
  "Read Defne's text.\n\"Happy 23 April! Today is a great day for all children. We are singing songs and dancing in the school garden.\"\n\n**Which poster is the best for Defne's text?**",
  "III",
  [("I", "Kurallar afişi."), ("II", "Kulüp afişi."), ("IV", "Ülkeler (küre) afişi.")],
  "Metnin türü ve konusu (bayram) afişle eşleşir.", "I kurallar, II kulüp, III bayram, IV ülkeler.", "III.",
  g=belgeli(D + "ING5_T1W_G12.png", [("baslik", (0.0512 + i * 0.2467, 0.307, 0.148, 0.068), t, {"punto": 30}) for i, t in enumerate(["CLASS RULES", "MUSIC CLUB", "CHILDREN'S DAY", "PEN FRIENDS"])] + [("metin", (0.048 + i * 0.2467, 0.43, 0.16, 0.25), [m], {"punto": 34, "hiza": "orta"}) for i, m in enumerate(["Don't use your phone in class.", "Come and sing with us!", "Join the celebration!", "Write to a friend in another country!"])], [bant(4, 1, 0.14, ["I", "II", "III", "IV"])]), cizim="4 küçük afiş: kurallar, kulüp, bayram, küre.", uyaran="resim", beceri="metin türü")

T("K7 Sıralama", "kolay", "W1",
  "Look at the pictures of Elif's writing process (I–III).\na) Elif reads her text to the class.\nb) Elif sits at the table and writes her text.\nc) Elif stands up and checks her text for mistakes.\n\n**Which order matches pictures I, II and III?**",
  "b – c – a",
  [("c – b – a", "Yazmadan önce kontrol etme."), ("b – a – c", "Kontrol etmeden sınıfa okuma."), ("a – b – c", "Süreci tersten kurma.")],
  "Yazma süreci: yazma → kontrol → paylaşma; resimler de bu sırayı gösterir.", "I masada oturup yazıyor, II ayakta kâğıtlarına eğilip kontrol ediyor, III sınıfta okuyor.", "b – c – a.",
  g=havuz(D + "ING5_T1W_G13.png", [bant(3, 1, 0.14, ["I", "II", "III"])]), cizim="3 panel yazma süreci.", uyaran="resim", beceri="yazma süreci")

T("K3 Olumsuz kök", "orta", "W4", kt="olumsuz",
  kok="Look at the rules poster. Kerem writes a rule for each sign.\n\n**Which rule does <u>NOT</u> match a sign on the poster?**",
  dogru="Don't run in the corridor.",
  celd=[("Don't use your phone.", "Telefon işareti var."), ("Don't eat in class.", "Sandviç işareti var."), ("Don't take photos.", "Kamera işareti var.")],
  ilke="Her kuralı işaretle karşılaştır.", veri="İşaretler: telefon, sandviç, top, kamera.", sonuc="Koşma işareti yok.",
  g=belgeli(D + "ING5_T1W_G02.png", [("baslik", (0.08, 0.03, 0.84, 0.13), "OUR CLASS RULES", {"punto": 90})] + [("metin", (0.29, 0.19 + i * 0.188 + 0.03, 0.6, 0.13), [f"{i + 1}.  ______________________"], {"punto": 60}) for i in range(4)]), cizim="Kurallar afişi: telefon, yiyecek, top, kamera yasak işaretleri.", uyaran="afiş", beceri="kural yazma")

T("K8 Boşluk doldurma", "orta", "W5",
  "Elif writes an e-mail to her new pen friend in England.\n\"Dear Lucy,\nMy name is Elif. I'm ______ Türkiye. I'm eleven years old. My school is in İzmir. I'm in the music club.\nBest wishes,\nElif\"\n\n**Which word completes the e-mail?**",
  "from",
  [("in", "'I'm in Türkiye' bulunduğu yeri anlatır; tanıtım kalıbı 'from'."), ("at", "Ülke adıyla kullanılmaz."), ("on", "Ülke adıyla kullanılmaz.")],
  "Kendini tanıtırken 'I'm from + ülke' kalıbı kullanılır.", "I'm ___ Türkiye.", "from.",
  g=belgeli(D + "ING5_T1W_G03.png", [("baslik", (0.0572, 0.1504 + i * 0.0644, 0.0816, 0.046), a, {"punto": 30}) for i, a in enumerate(["From", "To", "Subject"])] + [("metin", (0.1524, 0.1504 + i * 0.0644, 0.5304, 0.046), [v], {"punto": 30, "temiz": False, "ic": 0.02}) for i, v in enumerate(["elif.demir@mail.com", "lucy.brown@mail.com", "My first e-mail"])] + [("metin", (0.058, 0.385, 0.625, 0.53), ["Dear Lucy,", "My name is Elif. I'm ______ Türkiye. I'm eleven years old. My school is in İzmir. I'm in the music club.", "Best wishes,", "Elif"], {"punto": 40, "aralik": 1.5})]), cizim="E-posta penceresi; yanda küre ve Elif portresi.", uyaran="e-posta", beceri="e-posta yazma")

T("K2 En uygun", "orta", "W5",
  "Defne is writing a card for Republic Day. Look at the postcard.\n\n**Which sentence is the best for her card?**",
  "Happy Republic Day! Long live the Republic!",
  [("Happy birthday! Have a nice party!", "Doğum günü kartı."), ("Welcome to our library!", "Kütüphane duyurusu."), ("Don't use your phone in class.", "Kural cümlesi.")],
  "Kart, bayramın adını ve kutlama ifadesini içerir.", "Kartpostal: bayram süslü okul bahçesi; 29 October.", "Republic Day kutlaması.",
  g=havuz(D + "ING5_T1W_G05.png"), cizim="Kartpostal: ön yüzde bayram süslü okul bahçesi, arka yüzde satırlar.", uyaran="kartpostal", beceri="kutlama kartı")

T("K9 D/Y dizisi", "orta", "W2",
  "Read Kerem's model text.\n\"My name is Kerem. I'm from Türkiye. I'm in 5/C. My favourite place at school is the sports field. I'm in the football club. We play every Friday.\"\n1. Kerem writes his class.\n2. Kerem writes his favourite lesson.\n3. Kerem writes the day of his club.\n4. Kerem writes his age.\n\n**Which of the following shows True (T) and False (F) for the sentences in order?**",
  "T – F – T – F",
  [("T – T – T – F", "Favori yer ile favori dersi karıştırma."), ("T – F – T – T", "Metinde yaş bilgisi yok."), ("F – F – T – F", "'5/C' sınıf bilgisini kaçırma.")],
  "Modelde hangi bilgilerin olduğunu tek tek sına.", "Sınıf 5/C ✓; favori ders yok; Friday ✓; yaş yok.", "T – F – T – F.",
  uyaran="model metin", beceri="modeli inceleme")

T("K5 Çok sütunlu", "zor", "W3",
  "Ece is planning her text about her school. She puts her sentences into two parts: \"My school\" and \"My club\".\na) There is a big library.\nb) We meet on Tuesdays.\nc) Our canteen is next to the gym.\nd) We do experiments.\n\n**Which of the following is correct?**",
  ["a, c", "b, d"],
  [(["a, b", "c, d"], "Kulüp gününü okul bilgisi sanma."), (["a, d", "b, c"], "Kantin bilgisini kulüp sanma."), (["c, d", "a, b"], "Bölümleri tersine çevirme.")],
  "Cümleleri konusuna göre gruplandır.", "Okul: kütüphane, kantin · Kulüp: gün, deney.", "a, c / b, d.",
  sutun=["My school", "My club"],
  g=sahne(dict(ham=[lambda W, H: K.rect(0.03 * W, 0.08 * H, 0.44 * W, 0.84 * H, "#FFFFFF", rx=18, sw=3) + K.rect(0.53 * W, 0.08 * H, 0.44 * W, 0.84 * H, "#FFFFFF", rx=18, sw=3)
                     + K.ikon("okul")(0.25 * W, 0.5 * H, 0.45 * H) + K.ikon("mikroskop")(0.75 * W, 0.5 * H, 0.45 * H)]),
          [kutu(0.03, 0.1, 0.44, 0.14, "My school", kalin=True, maks=50), kutu(0.53, 0.1, 0.44, 0.14, "My club", kalin=True, maks=50)], H=600),
  cizim="İki bölmeli plan: okul ve kulüp (mikroskop).", uyaran="şema", beceri="içerik düzenleme")

T("K2 En uygun (grafik)", "zor", "W4", grafik=True,
  kok="Yusuf asked his classmates about their favourite school club. Look at the chart. He wants to write one sentence about the results.\n\n**Which sentence is correct for his report?**",
  dogru="The football club is the most popular club, and only three students like the chess club.",
  celd=[("The music club is the most popular club, and only three students like the art club.", "En yüksek sütunu yanlış okuma."),
        ("The football club is the most popular club, and only three students like the art club.", "Resim kulübü 5; satranç 3."),
        ("All of my classmates like the chess club, and nobody likes the football club.", "Grafikle çelişir.")],
  ilke="Grafikteki bilgileri doğru cümleye aktar.", veri="Football 10, music 7, art 5, chess 3.", sonuc="Futbol en çok, satranç 3.",
  g=cubuk([10, 7, 5, 3], ["futbol_topu", "gitar", "boya_paleti", "satranc"], ["Football", "Music", "Art", "Chess"], 12, 6), cizim="Sütun grafiği: futbol 10, müzik 7, resim 5, satranç 3.", uyaran="grafik", beceri="grafikten yazma")

T("K13 Görüş değerlendirme", "zor", "W6", kt="görüş",
  kok="Ayşe wrote this text: \"I'm Ayşe. I'm from türkiye. I'm in 5/B. my favourite place is the library. I love reading.\"\nFour friends gave feedback.\n<i>Ece:</i> You should start \"türkiye\" with a capital letter.\n<i>Kerem:</i> You should start \"my\" with a capital letter.\n<i>Yusuf:</i> You should write your phone number too.\n<i>Can:</i> You should not use full stops.\n\n**Whose feedback is useful and correct?**",
  dogru="Ece and Kerem",
  celd=[("Ece, Kerem and Yusuf", "Telefon numarası tanıtım yazısına gerekmez; kişisel bilgi paylaşılmaz."), ("Kerem, Yusuf and Can", "Nokta kullanılmalı; Can yanlış."), ("Ece and Can", "Can'ın önerisi yanlış.")],
  ilke="Yazıyı yazım, noktalama ve içerik bakımından değerlendir.", veri="Özel ad ve cümle başı büyük harf; telefon numarası gereksiz ve paylaşılmaz.", sonuc="Ece ve Kerem doğru.",
  g=ikon_satiri(["ece_on_duz", "kerem_on_duz", "yusuf_on_duz", "can_on_duz"], ["Ece", "Kerem", "Yusuf", "Can"], H=480), cizim="Geri bildirim veren dört öğrenci.", uyaran="resim", beceri="yazmayı değerlendirme")

T("K2 En uygun", "zor", "W5", uzun=True,
  kok="Hans from Germany sends you an e-mail: \"Hi! Tell me about your school, please. Is it big? What clubs are there?\"\n\n**Which reply answers all of his questions?**",
  dogru="Hi Hans! My school is very big. There is a library and a gym. There are music, chess and science clubs.",
  celd=[("Hi Hans! I'm from Türkiye. I'm eleven years old, and my favourite lesson is Maths.", "Okul ve kulüp sorularını cevaplamaz."),
        ("Hi Hans! My school is very big. There is a library, a lab and a canteen in my school.", "Kulüp sorusunu cevaplamaz."),
        ("Hi Hans! There are music and chess clubs. You can't use your phone in the library.", "Büyüklük sorusunu cevaplamaz.")],
  ilke="Yanıt e-postadaki her soruyu karşılamalı.", veri="Sorular: büyük mü? hangi kulüpler?", sonuc="İlk seçenek ikisini de cevaplar.",
  uyaran="e-posta", beceri="e-postaya yanıt")

T("Tip3k Karar", "orta", "W4",
  "Zeynep wants to join the art club. Look at the club days. She must write the day of her club on her form.\n\n**Which day does Zeynep write?**",
  "Thursday",
  [("Monday", "Müzik kulübü günü."), ("Wednesday", "Satranç kulübü günü."), ("Friday", "Futbol kulübü günü.")],
  "Formdaki işareti program bilgisiyle birleştir.", "Kulüp günleri: music Mon, chess Wed, art Thu, football Fri.", "Thursday.",
  g=ikon_satiri(["gitar", "satranc", "boya_paleti", "futbol_topu"], ["Monday", "Wednesday", "Thursday", "Friday"]), cizim="4 kulüp ikonu ve günleri.", uyaran="resim", beceri="form doldurma")

T("K7 Sıralama", "orta", "W3",
  "Put Can's sentences in order to make a good paragraph.\nI. I'm in the science club, and we meet on Mondays.\nII. Hello! My name is Can, and I'm in 5/D.\nIII. See you at the science fair!\nIV. In the club, we do experiments in the lab.\n\n**Which is the correct order?**",
  "II – I – IV – III",
  [("II – IV – I – III", "Kulübü tanıtmadan ayrıntı verme."), ("I – II – IV – III", "Tanıtmayı başa koymama."), ("II – I – III – IV", "Kapanışı ortaya koyma.")],
  "Paragraf: tanıtım → konu → ayrıntı → kapanış.", "II tanıtım, I kulüp, IV ayrıntı, III kapanış.", "II – I – IV – III.",
  uyaran="metin", beceri="paragraf düzeni")

T("K3 Olumsuz kök", "zor", "W2", kt="olumsuz",
  kok="Look at Elif's club form. It has a photo box, three lines for personal information (name, class, age), four club boxes and lines for a short text.\n\n**Which information does she <u>NOT</u> need to write on the form?**",
  dogru="her favourite food",
  celd=[("her name", "Formda ad satırı var."), ("her class", "Formda sınıf satırı var."), ("the club she wants", "Formda kulüp kutuları var.")],
  ilke="Form alanlarını incele; formda olmayan bilgiyi bul.", veri="Form: fotoğraf, ad, sınıf, yaş, kulüp kutuları, yazma satırları.", sonuc="Yemek bilgisi istenmez.",
  g=havuz(D + "ING5_T1W_G01.png"), cizim="Kulüp başvuru formu: fotoğraf yeri, bilgi satırları, 4 kulüp ikonu ve kutular.", uyaran="form", beceri="form inceleme")

T("K6 Eşleştirme", "orta", "W5",
  "Match the texts with their types.\n1. \"Join the music club! Mondays at 3 p.m.\"\n2. \"Dear Marco, how are you? I'm fine.\"\n3. \"Happy Republic Day, Grandma!\"\n4. \"Don't run in the corridor.\"\na) a postcard  b) a poster  c) a rule  d) an e-mail\n\n**Which of the following is correct?**",
  "1 – b, 2 – d, 3 – a, 4 – c",
  [("1 – b, 2 – a, 3 – d, 4 – c", "E-posta ile kartpostalı karıştırma."), ("1 – c, 2 – d, 3 – a, 4 – b", "Afiş ile kuralı karıştırma."), ("1 – d, 2 – b, 3 – a, 4 – c", "Afiş ile e-postayı karıştırma.")],
  "Metin türünü amacından tanı.", "Davet → afiş; Dear → e-posta; kutlama → kart; Don't → kural.", "1–b, 2–d, 3–a, 4–c.", uyaran="metin", beceri="metin türleri")

T("K1 Öncüllü", "kolay", "W1",
  "Before writing a short text about Zeynep, Can looks at her profile card.\n\nI. Zeynep likes music.\nII. Zeynep likes reading.\nIII. Zeynep likes football.\n\n**Which ideas can Can use in his text?**",
  "I and II",
  [("I only", "Kitap ikonunu kaçırma."), ("II and III", "Gitar ikonunu kaçırma; top ikonu yok."), ("I, II and III", "Kartta olmayan futbolu ekleme.")],
  "Yazmadan önce kaynaktaki bilgileri topla.", "Kartta gitar ve kitap ikonu var.", "I ve II.",
  g=havuz(D + "ING5_T1W_G04.png"), cizim="Profil kartı: Zeynep portresi, gitar ve kitap ikonları.", uyaran="resim", beceri="yazmaya hazırlık")

# ---------------- OYSS
O("kolay", "W4", "Look at the pictures (I–IV).",
  [("Write one sentence for picture I.", "Ali is in the library. / Ali is reading a book.", 2, None),
   ("Write one sentence for picture II.", "Zeynep is in the lab.", 2, None),
   ("Write one sentence for pictures III and IV.", "Emre is in the sports field. Elif is in the art room.", 4, "Biri doğru ise 2 puan.")],
  "Resme bakıp cümle yazma.", g=havuz(D + "ING5_T1W_G10.png", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel yazma ipucu.", uyaran="resim", beceri="resme göre cümle")
O("orta", "W4", "Look at the rules poster.",
  [("Write three rules for the signs. Use \"Don't …\".", "Don't use your phone. Don't eat in class. Don't play ball. / Don't take photos.", 6, "İki doğru 4, bir doğru 2 puan."),
   ("Write one more rule for your school.", "Keep the school clean. / Be on time. (Uygun kural 2 puan.)", 2, None)],
  "Kural cümlesi yazma.", g=havuz(D + "ING5_T1W_G02.png"), cizim="Boş kurallar afişi.", uyaran="afiş", beceri="kural yazma")
O("orta", "W5", "Fill in the club form for yourself.",
  [("Write your name, class and age.", "My name is … I'm in 5/… I'm … years old.", 3, "İki bilgi doğru ise 2, bir bilgi 1 puan."),
   ("Write which club you want to join and why.", "I want to join the chess club because I love thinking games. (Kulüp 2 + gerekçe 2 puan.)", 4, "Gerekçesiz 2 puan.")],
  "Form doldurma ve gerekçe yazma.", g=havuz(D + "ING5_T1W_G01.png"), cizim="Kulüp başvuru formu.", uyaran="form", beceri="form doldurma")
O("zor", "W5", "Write an e-mail to your new pen friend from another country (4–5 sentences).",
  [("Introduce yourself: your name, country and class.", "Hi Lucy! I'm Can. I'm from Türkiye. I'm in 5/A.", 4, "İki bilgi 2 puan."),
   ("Write about your school and your club.", "My school is big. There is a library. I'm in the music club.", 4, "Yalnız biri 2 puan."),
   ("Ask your pen friend one question.", "Where are you from? / What is your favourite club?", 2, None)],
  "E-posta: tanıtım + okul/kulüp + soru.", g=havuz(D + "ING5_T1W_G03.png"), cizim="E-posta penceresi, küre, Elif.", uyaran="e-posta", beceri="e-posta yazma")
O("zor", "W6", "Read your friend Ali's text: \"I'm ali. I'm in 5/C. My school is big.\"",
  [("Find one mistake in Ali's text and write it correctly.", "ali → Ali (özel ad büyük harfle)", 2, None),
   ("What information can Ali add to his text? Write two ideas.", "his country / his club / his favourite place / a school rule", 4, "Bir fikir 2 puan."),
   ("Write one sentence to tell Ali what you like about his text.", "I like your text because it is short and clear.", 2, None)],
  "Arkadaş metnini değerlendirme.", uyaran="metin", beceri="yazmayı değerlendirme")

# Kısmi puan ölçütleri (her alt maddenin kendi cevabına göre)
_KISMI = {(1, 3): 'Emre (sports field) ya da Elif (art room) için yalnız biri doğru cümle: 2 puan.', (2, 1): 'Resimdeki yasaklardan ikisi doğru emir cümlesiyle: 4 puan; biri: 2 puan.', (3, 1): 'Ad, sınıf ve yaştan ikisi doğru: 2 puan; biri: 1 puan.', (3, 2): "Kulübü yazar (ör. 'I want to join the chess club.') ama 'because' ile gerekçe yok: 2 puan.", (4, 1): 'Ad, ülke ve sınıftan yalnız ikisini yazar: 2 puan.', (4, 2): 'Okulunu ya da kulübünü yazar, ikisini birlikte yazmaz: 2 puan.', (5, 2): "Ali'nin metnine eklenecek tek bir uygun fikir (ör. his club): 2 puan."}
for (_i, _j), _k in _KISMI.items():
    _p = O_LIST[_i - 1]["parts"][_j - 1]
    O_LIST[_i - 1]["parts"][_j - 1] = (_p[0], _p[1], _p[2], _k)
