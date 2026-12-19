# 5. sınıf · Theme 2 Classroom Life · Konuşma (S1–S6) · 20 test + 5 OYSS
GUN5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]
ELX, ELY = 0.668, 0.757    # Ece (O1) elindeki kalem
ELX2, ELY2 = 0.656, 0.74   # Elif (S2) elindeki cetvel

# 1
T("K2 En uygun", "kolay", "S1",
  "Ece is going to give a talk about her classroom objects. Before the talk, she draws the four things on her desk.\n\n**According to Ece's drawings, which words does she need for her talk?**",
  "pencil case, ruler, eraser, book",
  [("tiger, lion, monkey, bear", "Hayvan sözcükleri."), ("soup, rice, salad, cake", "Yiyecek sözcükleri."), ("bus, car, train, plane", "Taşıt sözcükleri.")],
  "Konuşmaya hazırlıkta konuya uygun sözcükleri topla.", "Resim: kalemlik, cetvel, silgi, kitap.", "pencil case, ruler, eraser, book.",
  g=ikon_satiri(["kalemlik", "cetvel", "silgi_kalem", "kitap_acik"], ["", "", "", ""], H=460), cizim="4 kart: kalemlik, cetvel, silgi, kitap.", uyaran="resim", beceri="konuşmaya hazırlık")

# 2
T("K8 Boşluk doldurma", "kolay", "S2",
  "In the Maths lesson, Emre can't find his ruler. Elif is holding one out to him.\n\n**Which question completes Emre's speech bubble?**",
  "Can I borrow your ruler?",
  [("Can I borrow your guitar?", "Elif'in elindeki cetvel; gitar değil."), ("Where are you from?", "Ödünç isteme değil."), ("What time is it?", "Saat sorusu; 'Here you are' ile uyuşmaz.")],
  "Model kalıp: Can I borrow your ...? — Sure, here you are.", "Elif cetvel uzatıyor: 'Sure, here you are.'", "Can I borrow your ruler?",
  g=sahne(dict(bg="ap_sinif", kisiler=[("emre", "yan_duz", 0.3, 0.6), ("elif", "yan_duz", 0.68, 0.6, True)], nesneler=[("cetvel", ELX2, ELY2, 0.03, "merkez", -8)], balon=[(*B2[0], 0.3, 0.38), (*B2[1], 0.68, 0.38)]),
          [balon(*B2[0], "______"), balon(*B2[1], "Sure, here you are.")]),
  cizim="Emre ve cetvel uzatan Elif; Emre'nin balonu boş.", uyaran="resim", beceri="model kalıbı kullanma")

# 3
T("K6 Eşleştirme", "orta", "S3",
  "There is a CLASSROOM LANGUAGE poster on the wall of 5/A. Students use it when they need help.\n1. You are late for the lesson.\n2. You want to go to the toilet.\n3. You don't understand the word.\n4. You want to answer the question.\n\n**Which matching of the situations with the poster phrases is correct?**",
  "1 – b, 2 – a, 3 – d, 4 – c",
  [("1 – a, 2 – b, 3 – d, 4 – c", "Girme ve çıkmayı ters eşleme."), ("1 – b, 2 – a, 3 – c, 4 – d", "Tekrar isteme ile söz istemeyi karıştırma."), ("1 – b, 2 – d, 3 – a, 4 – c", "Çıkma ile tekrarı karıştırma.")],
  "Her duruma uygun sınıf dili kalıbını seç.", "late → come in; toilet → go out; not understand → repeat; answer → can I answer.", "1–b, 2–a, 3–d, 4–c.",
  g=V.pano("CLASSROOM LANGUAGE", [("kapi_on", "a) Can I go out, please?"), ("saat_duvar", "b) Sorry, I'm late. Can I come in?"), ("el_acik_on", "c) Can I answer, please?"), ("ogrt_k_on_duz", "d) Can you repeat, please?")], renk=V.MAVI, punto=46),
  cizim="Sınıf dili afişi: a–d dört kalıp, her birinin yanında küçük resim.", uyaran="belge", beceri="duruma uygun konuşma")

# 4
T("Tip3k Karar", "orta", "S4",
  "Your new classmate Mia wants to bring her guitar to school. She asks you: \"When do we have Music?\"\n\n**According to the timetable, what do you say to Mia?**",
  "We have Music on Tuesday and Thursday.",
  [("We have Music on Monday and Friday.", "Pazartesi ve Cuma müzik yok."), ("We have Music on Wednesday.", "Çarşamba resim ve fen."), ("We have Music every day.", "Programla çelişir.")],
  "Programdan bilgi alıp kendi cümleni kur.", "Müzik: Salı 1. ders, Perşembe 2. ders.", "Tuesday and Thursday.",
  g=program([["hesap_makinesi", "gitar", "boya_paleti", "kitap_acik", "futbol_topu"], ["mikroskop", "kure", "mikroskop", "gitar", "bilgisayar"]], GUN5, ["1st", "2nd"]),
  cizim="2 ders × 5 gün program; müzik Salı ve Perşembe.", uyaran="tablo", beceri="programdan konuşma")

# 5
T("K1 Öncüllü", "orta", "S2",
  "Defne prepares a cue card for her talk about her favourite lesson.\n\nI. With this card, Defne can say her favourite lesson.\nII. With this card, Defne can give a reason for her choice.\nIII. With this card, Defne can talk about her teacher's name.\n\n**Which of the statements are correct about Defne's cue card?**",
  "I and II",
  [("I only", "'Why?' satırındaki gerekçeyi kaçırma."), ("II and III", "Kartta öğretmen adı yok."), ("I, II and III", "Kartta olmayan bilgiyi ekleme.")],
  "Konuşma kartının bölümlerini (ders, gün, gerekçe) bul.", "Kart: favori ders Science, günler, gerekçe 'We do experiments'; öğretmen adı yok.", "I ve II.",
  g=V.pano("MY TALK · Defne", [("mikroskop", "Favourite lesson: Science"), ("okul_zili", "Days: Mondays and Wednesdays"), ("beherglas", "Why? We do experiments."), ("defne_on_el_sallama", "Say: Hello! … Thank you!")], mantar=False, renk=V.YESIL, punto=46),
  cizim="Defne'nin konuşma kartı: ders, günler, gerekçe, açılış-kapanış.", uyaran="belge", beceri="model konuşmayı anlama")

# 6
T("K7 Sıralama", "orta", "S3",
  "Kerem and his teacher Ms. Aydın practise a short dialogue. Kerem writes the lines on four cards, but the cards get mixed up on the board.\n\n**In which order do Kerem and Ms. Aydın say the cards?**",
  "II – I – IV – III",
  [("I – II – IV – III", "Cevabı sorudan önce koyma."), ("II – IV – I – III", "Teşekkürü cevaptan önce koyma."), ("II – I – III – IV", "'You're welcome'ı teşekkürden önce koyma.")],
  "Soru → cevap → teşekkür → karşılık.", "II soru, I cevap, IV teşekkür, III karşılık.", "II – I – IV – III.",
  g=V.pano("DIALOGUE CARDS", [("ogrt_k_on_duz", "I. It's at ten o'clock."), ("kerem_on_duz", "II. Excuse me, what time is the Art lesson?"), ("ogrt_k_on_duz", "III. You're welcome."), ("kerem_on_duz", "IV. Thank you!")], renk=V.TURUNCU, punto=46),
  cizim="Panoda karışık dört diyalog kartı; her kartın yanında konuşanın portresi.", uyaran="belge", beceri="diyalog kurma")

# 7
T("K3 Olumsuz kök", "orta", "S5", kt="olumsuz",
  kok="Ali makes a poster with four clocks for his talk \"My School Day\". Then he tells his friend about it.\n\n**Which of Ali's sentences does <u>NOT</u> match the clocks on his poster?**",
  dogru="\"The first lesson starts at nine o'clock.\"",
  celd=[("\"I get up at seven o'clock.\"", "I saati 7.00."), ("\"I have lunch at half past twelve.\"", "III saati 12.30."), ("\"I go home at three o'clock.\"", "IV saati 3.00.")],
  ilke="Her cümledeki saati kadranla karşılaştır.", veri="get up 7.00, first lesson 8.30, lunch 12.30, go home 3.00.", sonuc="İlk ders 8.30; 9.00 değil.",
  g=saatler([(7, 0), (8, 30), (12, 30), (3, 0)], ["get up", "first lesson", "lunch", "go home"]),
  cizim="4 saat: kalkış 7.00, ilk ders 8.30, öğle 12.30, eve dönüş 3.00.", uyaran="resim", beceri="bilgiyi konuşmada kullanma")

# 8
T("K2 En uygun (grafik)", "zor", "S5", grafik=True,
  kok="Elif asks her classmates: \"How do you come to school?\" She puts the answers in a chart and presents the results to the class.\n\n**According to the chart, which sentence should Elif say?**",
  dogru="Most students come to school on foot, and only three students come by car.",
  celd=[("Most students come to school by bus, and only three students come on foot.", "En yüksek sütunu yanlış seçme."),
        ("All students come to school by school bus, and nobody walks to school.", "Grafikle çelişir."),
        ("Most students come to school on foot, and only three students come by bus.", "3 değerini otobüse bağlama.")],
  ilke="Anket sonuçlarını sözlü sunuma doğru aktar.", veri="On foot 12, school bus 8, bus 5, car 3.", sonuc="İlk seçenek.", uzun=True,
  g=cubuk([12, 8, 5, 3], ["spor_ayakkabi", "okul_servisi", "otobus", "araba_kirmizi"], ["On foot", "School bus", "Bus", "Car"], 12, 6),
  cizim="Okula geliş anketi: yürüyerek 12, servis 8, otobüs 5, araba 3.", uyaran="grafik", beceri="anket sonucu sunma")

# 9
T("K13 Görüş değerlendirme", "zor", "S6", kt="görüş",
  kok="After their talks about their favourite lessons, four students write a note on the class reflection board.\n\n**Whose notes on the board show good reflection on speaking?**",
  dogru="Can, Ece and Yusuf",
  celd=[("Ece and Ayşe", "Gelişme planı olmayan Ayşe'yi seçme."), ("Can, Yusuf and Ayşe", "Ayşe'nin olumsuz tutumunu görmeme."), ("Can and Yusuf", "Ece'nin öz değerlendirmesini atlama.")],
  ilke="İyi öz değerlendirme sorunu fark eder ve çözüm önerir.", veri="Pano: Can pratik yaptı; Ece notlara az bakacak; Yusuf yavaş konuşacak; Ayşe hazırlanmadı ve çalışmak istemiyor.", sonuc="Can, Ece, Yusuf.",
  g=V.pano("HOW WAS MY TALK?", [("can_on_duz", "Can: I was nervous, but I practised before, so it was OK."), ("ece_on_duz", "Ece: I looked at my notes too much. Next time I'll look at the class more."), ("yusuf_on_duz", "Yusuf: I talked very fast. Next time I'll speak slowly."), ("ayse_on_duz", "Ayşe: I didn't prepare. I don't want to practise next time.")], renk=V.MOR, punto=40),
  cizim="Sınıf değerlendirme panosu: dört öğrencinin portresi ve notu.", uyaran="belge", beceri="konuşma sürecini değerlendirme")

# 10
T("K10 Hata bulma", "orta", "S4", kt="olumsuz",
  kok="Zeynep is going to talk about her classroom. She writes her sentences on a cue card, but one sentence has a mistake.\n\n**Which sentence on Zeynep's card is <u>NOT</u> correct?**",
  dogru="III",
  celd=[("I", "Doğru."), ("II", "Doğru."), ("IV", "Doğru.")],
  ilke="Tekil isimle 'There is' kullanılır.", veri="Kart (III): 'There are a computer on the desk.' hatalı.", sonuc="III.",
  g=V.pano("Zeynep · My Classroom", [("okul", "(I) This is my classroom."), ("akilli_tahta", "(II) There is a big board on the wall."), ("bilgisayar", "(III) There are a computer on the desk."), ("yildiz", "(IV) I like my classroom very much.")], mantar=False, renk=V.PEMBE, punto=46),
  cizim="Zeynep'in konuşma kartı: (I)–(IV) cümleleri.", uyaran="belge", beceri="konuşmada doğruluk")

# 11
T("K5 Çok sütunlu", "zor", "S4",
  "Two friends talk about their school bags. The table shows what four students have in their bags.\n<i>Ali:</i> \"I have a ruler and a calculator, but I don't have a globe.\"\n<i>Elif:</i> \"I have a computer and a ruler.\"\n\n**According to the table, which rows show Ali and Elif? (rows from top: 1, 2, 3, 4)**",
  ["Row 2", "Row 4"],
  [(["Row 1", "Row 4"], "Satır 1'de küre var."), (["Row 2", "Row 3"], "Satır 3'te bilgisayar yok."), (["Row 4", "Row 2"], "Ali ile Elif'i ters eşleme.")],
  "Her konuşmacının söylediklerini tablodaki tik/çarpılarla sına.", "Satırlar (cetvel, hesap m., küre, bilgisayar): 1 ✓✓✓✗, 2 ✓✓✗✗, 3 ✓✗✗✗, 4 ✓✗✗✓.", "Ali Row 2, Elif Row 4.", sutun=["Ali", "Elif"],
  g=tablo_resim(["ece", "kerem", "defne", "yusuf"], ["cetvel", "hesap_makinesi", "kure", "bilgisayar"],
                [["tik", "tik", "tik", "carpi"], ["tik", "tik", "carpi", "carpi"], ["tik", "carpi", "carpi", "carpi"], ["tik", "carpi", "carpi", "tik"]]),
  cizim="4 satır × 4 eşya (cetvel, hesap makinesi, küre, bilgisayar) tik/çarpı tablosu.", uyaran="tablo", beceri="tablodan konuşmacıyı bulma")

# 12
T("Görsel seçenek", "kolay", "S3",
  "Kerem shows his classmates something new: \"Look! My new schoolbag is blue and yellow. I carry my books in it.\"\n\n**Which picture is Kerem talking about?**",
  "II",
  [("I", "Kalemlik; çanta değil."), ("III", "Kitap; çanta değil."), ("IV", "Hesap makinesi.")],
  "Söylenen nesneyi resimle eşle.", "II mavi okul çantası.", "II.",
  g=ikon_satiri(["kalemlik", "okul_cantasi", "kitap_yigini", "hesap_makinesi"], ["I", "II", "III", "IV"]), cizim="4 kart: kalemlik, okul çantası, kitap, hesap makinesi.", uyaran="resim", beceri="nesneyi betimleme")

# 13
T("K2 En uygun", "zor", "S6", uzun=True,
  kok="At the end of the first month, your English teacher talks to every student. She asks you: \"How do you feel about speaking English in class?\"\n\n**Which answer best shares your feelings and a plan?**",
  dogru="I feel a bit shy, but I want to practise more. I'll speak with my friends every break.",
  celd=[("We have English on Tuesdays and Thursdays, and the lesson starts at ten o'clock.", "Bilgi verir; duygu ve plan yok."),
        ("My schoolbag is blue, and there are three books and a pencil case in it.", "Konu dışı."),
        ("Can I go out, please? I want to drink some water before the next lesson.", "İzin isteği; soruya cevap değil.")],
  ilke="Duygunu ve gelişme planını birlikte ifade et.", veri="Soru: duygular.", sonuc="İlk seçenek.",
  uyaran="durum", beceri="duygu ve plan bildirme")

# 14
T("K9 D/Y dizisi", "orta", "S5",
  "Can tells his grandmother about his Fridays. He shows her his Friday plan.\n1. \"On Fridays, we have PE first.\"\n2. \"Then we have IT.\"\n3. \"We don't have Maths on Fridays.\"\n4. \"We have three lessons on Fridays.\"\n\n**According to Can's Friday plan, which shows True (T) and False (F) for his sentences in order?**",
  "T – T – T – F",
  [("T – T – F – F", "Cuma matematik olmadığını görmeme."), ("T – F – T – F", "Bilgisayar dersini görmeme."), ("T – T – T – T", "Öğle yemeğini ders sayma; ders sayısı 2.")],
  "Her cümleyi Cuma planıyla sına.", "Cuma: 9.00 PE, 10.00 IT, 12.00 öğle yemeği, 3.00 eve dönüş.", "T – T – T – F.",
  g=V.zaman_seridi([("9:00", "futbol_topu", "PE"), ("10:00", "bilgisayar", "IT"), ("12:00", "sandvic", "lunch"), ("3:00", "okul_servisi", "go home")], baslik="Can's Friday", renk=V.TURUNCU, H=700),
  cizim="Can'ın Cuma şeridi: 9.00 beden, 10.00 bilişim, 12.00 öğle yemeği, 3.00 eve dönüş.", uyaran="tablo", beceri="bilgiyi aktarma")

# 15
T("K8 Boşluk doldurma", "orta", "S3",
  "Yusuf misses the teacher's announcement about the Art lesson, so he sends a message to his friend Ece.\n\n**Which reply completes Ece's message?**",
  "It's in the school garden at eleven o'clock.",
  [("It's my favourite lesson.", "'Where' ve 'what time' sorusuna cevap değil."), ("Yes, I have a ruler.", "Soruyla ilgisiz."), ("It's on the teacher's desk.", "Ders yeri değil; nesne yeri.")],
  "Soruda istenen iki bilgiyi (yer + saat) ver.", "Yusuf: 'Where is the Art lesson today, and what time?'", "Bahçe + 11.00 cevabı.",
  g=sohbet("yusuf", "ece", [("sol", "Where is the Art lesson today, and what time?"), ("sag", "______"), ("sol", "Great! I'll bring my paints.")]),
  cizim="Yusuf ile Ece mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="soruya uygun yanıt")

# 16
T("K1 Öncüllü", "zor", "S1",
  "Three students are getting ready to talk about their timetables. They share their plans.\nI. Ece: \"I'll look at my timetable and write the lesson names.\"\nII. Kerem: \"I'll learn the days of the week.\"\nIII. Can: \"I'll practise words about animals.\"\n\n**Which students are preparing well?**",
  "I and II",
  [("I only", "Gün adlarını öğrenmenin de gerektiğini atlama."), ("II and III", "Hayvan sözcükleri konu dışı."), ("I, II and III", "Can'ın hazırlığını kabul etme.")],
  "Hazırlık konuyla ilgili olmalı.", "Ders programı: dersler ve günler.", "I ve II.",
  uyaran="metin", beceri="konuşmaya hazırlık")

# 17
T("K6 Eşleştirme", "zor", "S2",
  "Defne and Yusuf practise a model interview about favourite lessons.\n1. What's your favourite lesson?\n2. Why do you like it?\n3. When do you have it?\n"
  "a) Because I love numbers.  b) On Mondays and Wednesdays.  c) It's Maths.\n\n**Which matching of Defne's questions and Yusuf's answers is correct?**",
  "1 – c, 2 – a, 3 – b",
  [("1 – a, 2 – c, 3 – b", "Ders ile gerekçeyi karıştırma."), ("1 – c, 2 – b, 3 – a", "Gerekçe ile zamanı karıştırma."), ("1 – b, 2 – a, 3 – c", "Zaman ile dersi karıştırma.")],
  "Soru sözcüğü (What, Why, When) cevabı belirler.", "What → It's Maths; Why → Because; When → On Mondays.", "1–c, 2–a, 3–b.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("defne", "yan_duz", 0.3, 0.6), ("yusuf", "yan_duz", 0.68, 0.6, True)], masa=[(0.42, 0.7, 0.16)], nesneler=[("hesap_makinesi", 0.5, 0.705, 0.12)])),
  cizim="Konuşan Defne ve Yusuf; üstte hesap makinesi.", uyaran="resim", beceri="model soru-cevap")

# 18
T("K3 Olumsuz kök", "kolay", "S1", kt="olumsuz",
  kok="Your English teacher gives you a topic for a short talk: \"My Classroom\".\n\n**Which question do you <u>NOT</u> need to answer in your talk?**",
  dogru="What is your favourite food?",
  celd=[("What is in your classroom?", "Konuyla ilgili."), ("How many students are there?", "Konuyla ilgili."), ("Do you like your classroom?", "Konuyla ilgili.")],
  ilke="Konuşmanın konusuna uygun soruları belirle.", veri="Konu: sınıf.", sonuc="Yemek sorusu konu dışı.",
  g=sahne(dict(bg="ap_sinif", ham=[levha(0.715, 0.07, 0.265, 0.2)]), [kutu(0.72, 0.08, 0.255, 0.18, "My Classroom", kalin=True, maks=56)]), cizim="'My Classroom' başlıklı boş sınıf resmi.", uyaran="resim", beceri="konuşma planı")

# 19
T("K7 Sıralama", "zor", "S4",
  "Emre is planning his talk about his school day. His ideas are mixed up in his notebook.\nI. \"In the end, I go home at three o'clock.\"\nII. \"Hello! I'm Emre, and I'm in 5/C.\"\nIII. \"At half past eight, our first lesson starts.\"\nIV. \"At twelve o'clock, I have lunch with my friends.\"\n\n**Which is the best order for Emre's talk?**",
  "II – III – IV – I",
  [("II – IV – III – I", "12.00'yi 8.30'dan önce koyma."), ("III – II – IV – I", "Tanıtımı sonraya bırakma."), ("II – III – I – IV", "'In the end'i ortaya koyma.")],
  "Giriş → saat sırasıyla olaylar → bitiş.", "II, III (8.30), IV (12.00), I (3.00).", "II – III – IV – I.",
  g=saatler([(8, 30), (12, 0), (3, 0)], ["", "", ""], H=520), cizim="Üç saat: 8.30, 12.00, 3.00.", uyaran="resim", beceri="konuşmayı düzenleme")

# 20
T("K9 D/Y dizisi", "orta", "S6",
  "After his talk, Kerem fills in a self-check list.\n1. Kerem spoke loudly.\n2. Kerem used new words.\n3. Kerem looked at his friends.\n4. Kerem spoke slowly.\n\n**According to Kerem's self-check list, which shows True (T) and False (F) for the sentences in order?**",
  "T – T – F – T",
  [("T – T – T – T", "Çarpıyı görmeme."), ("F – T – F – T", "İlk tiki görmeme."), ("T – F – F – T", "İkinci tiki görmeme.")],
  "Öz değerlendirme listesindeki işaretleri cümlelerle karşılaştır.", "Liste: loudly ✓, new words ✓, looked at friends ✗, slowly ✓.", "T – T – F – T.",
  g=sahne(dict(ham=[lambda W, H: K.rect(W * 0.1, H * 0.05, W * 0.8, H * 0.9, "#FFFFFF", rx=18, sw=4) + "".join(K.isaret(W * 0.8, H * y, H * 0.06, t) for y, t in ((0.3, "tik"), (0.48, "tik"), (0.66, "carpi"), (0.84, "tik")))]),
          [kutu(0.12, 0.08, 0.6, 0.12, "My speaking check", kalin=True, maks=52), kutu(0.12, 0.24, 0.6, 0.12, "I spoke loudly.", maks=48),
           kutu(0.12, 0.42, 0.6, 0.12, "I used new words.", maks=48), kutu(0.12, 0.6, 0.6, 0.12, "I looked at my friends.", maks=48),
           kutu(0.12, 0.78, 0.6, 0.12, "I spoke slowly.", maks=48)]),
  cizim="Konuşma öz değerlendirme listesi: 4 madde, tik-tik-çarpı-tik.", uyaran="tablo", beceri="öz değerlendirme")

# ---------------- OYSS
O("kolay", "S2", "Emre needs a pencil in the Art lesson. His friend Ece has one on her desk.",
  [("Write what Emre says to borrow a pencil.", "Can I borrow your pencil, please?", 3, "'pencil' ve izin isteme anlamı var ama yapı eksik (ör. 'Give pencil please') ise 1 puan."),
   ("Write what Ece says when she gives it.", "Sure, here you are.", 2, None),
   ("Write what Emre says after that.", "Thank you!", 1, None)],
  "Ödünç isteme diyaloğu.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("emre", "yan_duz", 0.3, 0.6), ("ece", "yan_duz", 0.7, 0.6, True)], nesneler=[("kalem", ELX, ELY, 0.075, "merkez", 45)])),
  cizim="Emre ve Ece; aralarında kalem.", uyaran="resim", beceri="model diyalog")
O("orta", "S3", "You are in the English lesson. Some problems happen during the lesson. Write what you say in each situation.",
  [("You are late for the lesson.", "Sorry, I'm late. Can I come in?", 2, None),
   ("You don't hear the teacher.", "Can you repeat, please?", 2, None),
   ("You want to know the spelling of a word.", "How do you spell it?", 2, None)],
  "Sınıf dili kalıplarını duruma göre kullanma.", uyaran="durum", beceri="sınıf dili")
O("orta", "S4", "Your pen friend from another school wants to learn about your week. You check the timetable of your class, 5/B.",
  [("Your pen friend asks: 'When do you have Music?' Write your answer.", "We have Music on Tuesday and Thursday.", 3, "Tuesday ve Thursday'den yalnız biri yazılmışsa 1 puan; iki gün doğru ama tam cümle değilse 2 puan."),
   ("Write two sentences about Friday.", "On Friday we have English first. Then we have PE. (Her cümle 2 puan.)", 4, "Cuma dersleri (English, PE) için yalnız bir doğru cümle 2 puan; iki ders doğru ama tek cümlede ise 3 puan.")],
  "Programdan sözlü/yazılı cevap.",
  g=V.tablo(["Day", "1st lesson", "2nd lesson"], [["Monday", "Turkish", "Maths"], ["Tuesday", "Science", "Music"], ["Wednesday", "Art", "Turkish"], ["Thursday", "Maths", "Music"], ["Friday", "English", "PE"]], baslik="Class 5/B · Timetable", renk=V.MOR, punto=40),
  cizim="5/B ders programı: 5 gün × 2 ders, ders adları yazılı.", uyaran="tablo", beceri="programı anlatma")
O("zor", "S5", "Class 5/B does a survey: \"How do you come to school?\" You are going to present the results.",
  [("Write the most common way.", "by school bus", 2, None),
   ("Write two sentences to present the results to your class.", "Eleven students come by school bus. Six students come on foot. (Her cümle 2 puan.)", 4, "Grafikteki bir sonucu (ör. by school bus 11, by car 7) doğru sayıyla veren tek cümle 2 puan; sayı yanlış ama ulaşım yolu doğru ise o cümle 1 puan.")],
  "Anket sonucunu sunma.",
  g=V.grafik(["On foot", "School bus", "Bus", "Car"], [6, 11, 4, 7], 12, 2, baslik="5/B · How do you come to school?", ikonlar=["spor_ayakkabi", "okul_servisi", "otobus", "araba_kirmizi"]),
  cizim="5/B okula geliş anketi: yürüyerek 6, servis 11, otobüs 4, araba 7.", uyaran="grafik", beceri="anket sunumu")
O("zor", "S6", "Ece gives a short talk in the English lesson. After the talk, she fills in her speaking checklist.",
  [("Write one thing Ece did well.", "She said hello. / She spoke clearly.", 2, None),
   ("Write one thing Ece can do better next time and how.", "She can look at the class. She can practise in front of her family. (Hedef 2 + yol 2.)", 4, "Yalnız hedef (ör. 'She can look at the class') yazılmış, nasıl yapacağı yoksa 2 puan.")],
  "Konuşma sürecini değerlendirme.",
  g=V.tablo(["Ece's speaking checklist", "Yes / No"], [["I said hello.", "✓"], ["I spoke clearly.", "✓"], ["I looked at the class.", "✗"], ["I finished in two minutes.", "✗"]], baslik="After my talk", renk=V.YESIL, sol_gen=1150, punto=40, satir_ikon=None),
  cizim="Ece'nin konuşma kontrol listesi: iki tik, iki çarpı.", uyaran="tablo", beceri="öz değerlendirme")
