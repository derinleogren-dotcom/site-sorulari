# 5. sınıf · Theme 2 Classroom Life · Konuşma (S1–S6) · 20 test + 5 OYSS
GUN5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]
ELX, ELY = 0.668, 0.757    # Ece (O1) elindeki kalem
ELX2, ELY2 = 0.656, 0.74   # Elif (S2) elindeki cetvel

# 1
T("K2 En uygun", "kolay", "S1",
  "You are going to talk about your classroom objects. First, you prepare. Look at the picture.\n\n**Which words do you need for your talk?**",
  "pencil case, ruler, eraser, book",
  [("tiger, lion, monkey, bear", "Hayvan sözcükleri."), ("soup, rice, salad, cake", "Yiyecek sözcükleri."), ("bus, car, train, plane", "Taşıt sözcükleri.")],
  "Konuşmaya hazırlıkta konuya uygun sözcükleri topla.", "Resim: kalemlik, cetvel, silgi, kitap.", "pencil case, ruler, eraser, book.",
  g=ikon_satiri(["kalemlik", "cetvel", "silgi_kalem", "kitap_acik"], ["", "", "", ""], H=460), cizim="4 kart: kalemlik, cetvel, silgi, kitap.", uyaran="resim", beceri="konuşmaya hazırlık")

# 2
T("K8 Boşluk doldurma", "kolay", "S2",
  "Look at the picture and the model dialogue.\n\n**Which of the following completes Emre's question?**",
  "Can I borrow your ruler?",
  [("Can I borrow your guitar?", "Elif'in elindeki cetvel; gitar değil."), ("Where are you from?", "Ödünç isteme değil."), ("What time is it?", "Saat sorusu; 'Here you are' ile uyuşmaz.")],
  "Model kalıp: Can I borrow your ...? — Sure, here you are.", "Elif cetvel uzatıyor: 'Sure, here you are.'", "Can I borrow your ruler?",
  g=sahne(dict(bg="ap_sinif", kisiler=[("emre", "yan_duz", 0.3, 0.6), ("elif", "yan_duz", 0.68, 0.6, True)], nesneler=[("cetvel", ELX2, ELY2, 0.03, "merkez", -8)], balon=[(*B2[0], 0.3, 0.38), (*B2[1], 0.68, 0.38)]),
          [balon(*B2[0], "______"), balon(*B2[1], "Sure, here you are.")]),
  cizim="Emre ve cetvel uzatan Elif; Emre'nin balonu boş.", uyaran="resim", beceri="model kalıbı kullanma")

# 3
T("K6 Eşleştirme", "orta", "S3",
  "Match the situations with what you say.\n1. You are late for the lesson.\n2. You want to go to the toilet.\n3. You don't understand the word.\n4. You want to answer the question.\n"
  "a) Can I go out, please?  b) Sorry, I'm late. Can I come in?  c) Can I answer, please?  d) Can you repeat, please?\n\n**Which of the following is correct?**",
  "1 – b, 2 – a, 3 – d, 4 – c",
  [("1 – a, 2 – b, 3 – d, 4 – c", "Girme ve çıkmayı ters eşleme."), ("1 – b, 2 – a, 3 – c, 4 – d", "Tekrar isteme ile söz istemeyi karıştırma."), ("1 – b, 2 – d, 3 – a, 4 – c", "Çıkma ile tekrarı karıştırma.")],
  "Her duruma uygun sınıf dili kalıbını seç.", "late → come in; toilet → go out; not understand → repeat; answer → can I answer.", "1–b, 2–a, 3–d, 4–c.",
  g=panel([dict(bg="ap_sinif", kisiler=[("can", "yan_kapi_calan" if False else "yan_yuruyen", 0.5, 0.75)]), dict(bg="ap_sinif", kisiler=[("ece", "yan_yuruyen", 0.5, 0.75)]),
           dict(bg="ap_sinif", kisiler=[("ali", "yan_uzgun_otur", 0.5, 0.6)]), dict(bg="ap_sinif", kisiler=[("zeynep", "yan_yukari", 0.5, 0.75)])], 4, 1, ["1", "2", "3", "4"], W=1600, H=560),
  cizim="4 panel durum: gelen öğrenci, çıkan öğrenci, düşünceli öğrenci, el kaldıran öğrenci.", uyaran="resim", beceri="duruma uygun konuşma")

# 4
T("Tip3k Karar", "orta", "S4",
  "Look at the timetable. Your friend asks: \"When do we have Music?\"\n\n**What do you say?**",
  "We have Music on Tuesday and Thursday.",
  [("We have Music on Monday and Friday.", "Pazartesi ve Cuma müzik yok."), ("We have Music on Wednesday.", "Çarşamba resim ve fen."), ("We have Music every day.", "Programla çelişir.")],
  "Programdan bilgi alıp kendi cümleni kur.", "Müzik: Salı 1. ders, Perşembe 2. ders.", "Tuesday and Thursday.",
  g=program([["hesap_makinesi", "gitar", "boya_paleti", "kitap_acik", "futbol_topu"], ["mikroskop", "kure", "mikroskop", "gitar", "bilgisayar"]], GUN5, ["1st", "2nd"]),
  cizim="2 ders × 5 gün program; müzik Salı ve Perşembe.", uyaran="tablo", beceri="programdan konuşma")

# 5
T("K1 Öncüllü", "orta", "S2",
  "Read the model talk.\n<i>Defne:</i> Hi, I'm Defne. My favourite lesson is Science. We have it on Mondays and Wednesdays. I like it because we do experiments.\n\n"
  "I. Defne says her favourite lesson.\nII. Defne gives a reason.\nIII. Defne talks about her teacher's name.\n\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "'because' ile verilen gerekçeyi kaçırma."), ("II and III", "Öğretmen adı geçmiyor."), ("I, II and III", "Konuşmada olmayan bilgiyi ekleme.")],
  "Model konuşmanın bölümlerini (ders, gün, gerekçe) bul.", "Favori ders, günler, gerekçe var; öğretmen adı yok.", "I ve II.",
  g=sahne(dict(bg="ap_lab", kisiler=[("defne", "on_konusan", 0.35, 0.66)], nesneler=[("mikroskop", 0.7, 0.75, 0.25)])),
  cizim="Laboratuvarda konuşan Defne ve mikroskop.", uyaran="resim", beceri="model konuşmayı anlama")

# 6
T("K7 Sıralama", "orta", "S3",
  "Put the dialogue in order.\nI. It's at ten o'clock.\nII. Excuse me, what time is the Art lesson?\nIII. You're welcome.\nIV. Thank you!\n\n**Which is the correct order?**",
  "II – I – IV – III",
  [("I – II – IV – III", "Cevabı sorudan önce koyma."), ("II – IV – I – III", "Teşekkürü cevaptan önce koyma."), ("II – I – III – IV", "'You're welcome'ı teşekkürden önce koyma.")],
  "Soru → cevap → teşekkür → karşılık.", "II, I, IV, III.", "II – I – IV – III.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("kerem", "yan_duz", 0.3, 0.6), ("ogrt_k", "yan_duz", 0.7, 0.74, True)], balon=[(0.03, 0.04, 0.36, 0.2, 0.3, 0.38), (0.61, 0.04, 0.36, 0.2, 0.7, 0.26)]),
          [balon(0.03, 0.04, 0.36, 0.2, "Excuse me, what time is the Art lesson?"), balon(0.61, 0.04, 0.36, 0.2, "It's at ten o'clock.")]), cizim="Öğretmenle konuşan Kerem; balonlarda ilk iki satırın başı.", uyaran="resim", beceri="diyalog kurma")

# 7
T("K3 Olumsuz kök", "orta", "S5", kt="olumsuz",
  kok="Look at the clocks. Ali tells his friend about his school day.\n\n**Which sentence is <u>NOT</u> correct according to the clocks?**",
  dogru="\"The first lesson starts at nine o'clock.\"",
  celd=[("\"I get up at seven o'clock.\"", "I saati 7.00."), ("\"I have lunch at half past twelve.\"", "III saati 12.30."), ("\"I go home at three o'clock.\"", "IV saati 3.00.")],
  ilke="Her cümledeki saati kadranla karşılaştır.", veri="get up 7.00, first lesson 8.30, lunch 12.30, go home 3.00.", sonuc="İlk ders 8.30; 9.00 değil.",
  g=saatler([(7, 0), (8, 30), (12, 30), (3, 0)], ["get up", "first lesson", "lunch", "go home"]),
  cizim="4 saat: kalkış 7.00, ilk ders 8.30, öğle 12.30, eve dönüş 3.00.", uyaran="resim", beceri="bilgiyi konuşmada kullanma")

# 8
T("K2 En uygun (grafik)", "zor", "S5", grafik=True,
  kok="The chart shows a class survey: \"How do you come to school?\" Elif presents the results to the class.\n\n**Which sentence should Elif say?**",
  dogru="Most students come to school on foot, and only three students come by car.",
  celd=[("Most students come to school by bus, and only three students come on foot.", "En yüksek sütunu yanlış seçme."),
        ("All students come to school by school bus, and nobody walks to school.", "Grafikle çelişir."),
        ("Most students come to school on foot, and only three students come by bus.", "3 değerini otobüse bağlama.")],
  ilke="Anket sonuçlarını sözlü sunuma doğru aktar.", veri="On foot 12, school bus 8, bus 5, car 3.", sonuc="İlk seçenek.", uzun=True,
  g=cubuk([12, 8, 5, 3], ["spor_ayakkabi", "okul_servisi", "otobus", "araba_kirmizi"], ["On foot", "School bus", "Bus", "Car"], 12, 6),
  cizim="Okula geliş anketi: yürüyerek 12, servis 8, otobüs 5, araba 3.", uyaran="grafik", beceri="anket sonucu sunma")

# 9
T("K13 Görüş değerlendirme", "zor", "S6", kt="görüş",
  kok="After their talks about their favourite lessons, four students said how they felt.\n<i>Can:</i> I was nervous, but I practised before, so it was OK.\n<i>Ece:</i> I looked at my notes too much. Next time I'll look at the class more.\n<i>Yusuf:</i> I talked very fast. Next time I'll speak slowly.\n<i>Ayşe:</i> I didn't prepare. I don't want to practise next time.\n\n**Whose comments show good reflection on speaking?**",
  dogru="Can, Ece and Yusuf",
  celd=[("Ece and Ayşe", "Gelişme planı olmayan Ayşe'yi seçme."), ("Can, Yusuf and Ayşe", "Ayşe'nin olumsuz tutumunu görmeme."), ("Can and Yusuf", "Ece'nin öz değerlendirmesini atlama.")],
  ilke="İyi öz değerlendirme sorunu fark eder ve çözüm önerir.", veri="Ayşe hazırlanmadı ve çalışmak istemiyor.", sonuc="Can, Ece, Yusuf.",
  g=panel([dict(bg="ap_sinif", kisiler=[("can", "on_konusan", 0.5, 0.82)]), dict(bg="ap_sinif", kisiler=[("ece", "on_mutlu", 0.5, 0.82)]),
           dict(bg="ap_sinif", kisiler=[("yusuf", "on_mutlu", 0.5, 0.82)]), dict(bg="ap_sinif", kisiler=[("ayse", "on_uzgun", 0.5, 0.82)])], 4, 1, ["Can", "Ece", "Yusuf", "Ayşe"], W=1600, H=560),
  cizim="4 panel portre: Can, Ece, Yusuf, Ayşe.", uyaran="resim", beceri="konuşma sürecini değerlendirme")

# 10
T("K10 Hata bulma", "orta", "S4", kt="olumsuz",
  kok="Read Zeynep's talk about her classroom.\n(I) \"This is my classroom.\" (II) \"There is a big board on the wall.\" (III) \"There are a computer on the desk.\" (IV) \"I like my classroom very much.\"\n\n**Which sentence is <u>NOT</u> correct?**",
  dogru="III",
  celd=[("I", "Doğru."), ("II", "Doğru."), ("IV", "Doğru.")],
  ilke="Tekil isimle 'There is' kullanılır.", veri="'There are a computer' hatalı.", sonuc="III.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.4, 0.68, 0.35)], kisiler=[("zeynep", "on_gosteren", 0.2, 0.64)], nesneler=[("bilgisayar", 0.57, 0.685, 0.2)])),
  cizim="Sınıfını tanıtan Zeynep; masada bilgisayar.", uyaran="resim", beceri="konuşmada doğruluk")

# 11
T("K5 Çok sütunlu", "zor", "S4",
  "Look at the table. Two friends talk about their school bags.\n<i>Ali:</i> \"I have a ruler and a calculator, but I don't have a globe.\"\n<i>Elif:</i> \"I have a computer and a ruler.\"\n\n**Which rows show Ali and Elif? (rows from top: 1, 2, 3, 4)**",
  ["Row 2", "Row 4"],
  [(["Row 1", "Row 4"], "Satır 1'de küre var."), (["Row 2", "Row 3"], "Satır 3'te bilgisayar yok."), (["Row 4", "Row 2"], "Ali ile Elif'i ters eşleme.")],
  "Her konuşmacının söylediklerini tablodaki tik/çarpılarla sına.", "Satırlar (cetvel, hesap m., küre, bilgisayar): 1 ✓✓✓✗, 2 ✓✓✗✗, 3 ✓✗✗✗, 4 ✓✗✗✓.", "Ali Row 2, Elif Row 4.", sutun=["Ali", "Elif"],
  g=tablo_resim(["ece", "kerem", "defne", "yusuf"], ["cetvel", "hesap_makinesi", "kure", "bilgisayar"],
                [["tik", "tik", "tik", "carpi"], ["tik", "tik", "carpi", "carpi"], ["tik", "carpi", "carpi", "carpi"], ["tik", "carpi", "carpi", "tik"]]),
  cizim="4 satır × 4 eşya (cetvel, hesap makinesi, küre, bilgisayar) tik/çarpı tablosu.", uyaran="tablo", beceri="tablodan konuşmacıyı bulma")

# 12
T("Görsel seçenek", "kolay", "S3",
  "Kerem says: \"Look! My new schoolbag is blue and yellow. I carry my books in it.\"\n\n**Which picture is Kerem talking about?**",
  "II",
  [("I", "Kalemlik; çanta değil."), ("III", "Kitap; çanta değil."), ("IV", "Hesap makinesi.")],
  "Söylenen nesneyi resimle eşle.", "II mavi okul çantası.", "II.",
  g=ikon_satiri(["kalemlik", "okul_cantasi", "kitap_yigini", "hesap_makinesi"], ["I", "II", "III", "IV"]), cizim="4 kart: kalemlik, okul çantası, kitap, hesap makinesi.", uyaran="resim", beceri="nesneyi betimleme")

# 13
T("K2 En uygun", "zor", "S6", uzun=True,
  kok="Your teacher asks: \"How do you feel about speaking English in class?\"\n\n**Which answer best shares your feelings and a plan?**",
  dogru="I feel a bit shy, but I want to practise more. I'll speak with my friends every break.",
  celd=[("We have English on Tuesdays and Thursdays, and the lesson starts at ten o'clock.", "Bilgi verir; duygu ve plan yok."),
        ("My schoolbag is blue, and there are three books and a pencil case in it.", "Konu dışı."),
        ("Can I go out, please? I want to drink some water before the next lesson.", "İzin isteği; soruya cevap değil.")],
  ilke="Duygunu ve gelişme planını birlikte ifade et.", veri="Soru: duygular.", sonuc="İlk seçenek.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_duz", 0.3, 0.74), ("ece", "on_mutlu", 0.7, 0.6)])), cizim="Öğretmen ve Ece sınıfta.", uyaran="resim", beceri="duygu ve plan bildirme")

# 14
T("K9 D/Y dizisi", "orta", "S5",
  "Look at the timetable. Can tells his grandmother about his Fridays.\n1. \"On Fridays, we have PE first.\"\n2. \"Then we have IT.\"\n3. \"We don't have Maths on Fridays.\"\n4. \"We have three lessons on Fridays.\"\n\n**Which of the following shows True (T) and False (F) for Can's sentences in order?**",
  "T – T – T – F",
  [("T – T – F – F", "Cuma matematik olmadığını görmeme."), ("T – F – T – F", "Bilgisayar dersini görmeme."), ("T – T – T – T", "Ders sayısını (2) yanlış sayma.")],
  "Her cümleyi Cuma sütunuyla sına.", "Cuma: 1. beden, 2. bilgisayar.", "T – T – T – F.",
  g=program([["hesap_makinesi", "gitar", "boya_paleti", "kitap_acik", "futbol_topu"], ["mikroskop", "kure", "hesap_makinesi", "gitar", "bilgisayar"]], GUN5, ["1st", "2nd"]),
  cizim="2 ders × 5 gün program; Cuma beden ve bilgisayar.", uyaran="tablo", beceri="bilgiyi aktarma")

# 15
T("K8 Boşluk doldurma", "orta", "S3",
  "Read the messages between Yusuf and Ece.\n\n**Which of the following completes Ece's message?**",
  "It's in the school garden at eleven o'clock.",
  [("It's my favourite lesson.", "'Where' ve 'what time' sorusuna cevap değil."), ("Yes, I have a ruler.", "Soruyla ilgisiz."), ("It's on the teacher's desk.", "Ders yeri değil; nesne yeri.")],
  "Soruda istenen iki bilgiyi (yer + saat) ver.", "Yusuf: 'Where is the Art lesson today, and what time?'", "Bahçe + 11.00 cevabı.",
  g=sohbet("yusuf", "ece", [("sol", "Where is the Art lesson today, and what time?"), ("sag", "______"), ("sol", "Great! I'll bring my paints.")]),
  cizim="Yusuf ile Ece mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="soruya uygun yanıt")

# 16
T("K1 Öncüllü", "zor", "S1",
  "Before talking about your timetable, you prepare. Look at the plans of three students.\nI. Ece: \"I'll look at my timetable and write the lesson names.\"\nII. Kerem: \"I'll learn the days of the week.\"\nIII. Can: \"I'll practise words about animals.\"\n\n**Which students are preparing well?**",
  "I and II",
  [("I only", "Gün adlarını öğrenmenin de gerektiğini atlama."), ("II and III", "Hayvan sözcükleri konu dışı."), ("I, II and III", "Can'ın hazırlığını kabul etme.")],
  "Hazırlık konuyla ilgili olmalı.", "Ders programı: dersler ve günler.", "I ve II.",
  uyaran="metin", beceri="konuşmaya hazırlık")

# 17
T("K6 Eşleştirme", "zor", "S2",
  "Match the model questions with the answers.\n1. What's your favourite lesson?\n2. Why do you like it?\n3. When do you have it?\n"
  "a) Because I love numbers.  b) On Mondays and Wednesdays.  c) It's Maths.\n\n**Which of the following is correct?**",
  "1 – c, 2 – a, 3 – b",
  [("1 – a, 2 – c, 3 – b", "Ders ile gerekçeyi karıştırma."), ("1 – c, 2 – b, 3 – a", "Gerekçe ile zamanı karıştırma."), ("1 – b, 2 – a, 3 – c", "Zaman ile dersi karıştırma.")],
  "Soru sözcüğü (What, Why, When) cevabı belirler.", "What → It's Maths; Why → Because; When → On Mondays.", "1–c, 2–a, 3–b.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("defne", "yan_duz", 0.3, 0.6), ("yusuf", "yan_duz", 0.68, 0.6, True)], masa=[(0.42, 0.7, 0.16)], nesneler=[("hesap_makinesi", 0.5, 0.705, 0.12)])),
  cizim="Konuşan Defne ve Yusuf; üstte hesap makinesi.", uyaran="resim", beceri="model soru-cevap")

# 18
T("K3 Olumsuz kök", "kolay", "S1", kt="olumsuz",
  kok="You are going to give a short talk: \"My Classroom\".\n\n**Which question do you <u>NOT</u> need to answer in your talk?**",
  dogru="What is your favourite food?",
  celd=[("What is in your classroom?", "Konuyla ilgili."), ("How many students are there?", "Konuyla ilgili."), ("Do you like your classroom?", "Konuyla ilgili.")],
  ilke="Konuşmanın konusuna uygun soruları belirle.", veri="Konu: sınıf.", sonuc="Yemek sorusu konu dışı.",
  g=sahne(dict(bg="ap_sinif", ham=[levha(0.715, 0.07, 0.265, 0.2)]), [kutu(0.72, 0.08, 0.255, 0.18, "My Classroom", kalin=True, maks=56)]), cizim="'My Classroom' başlıklı boş sınıf resmi.", uyaran="resim", beceri="konuşma planı")

# 19
T("K7 Sıralama", "zor", "S4",
  "Emre is planning his talk about his school day. Put his ideas in order.\nI. \"In the end, I go home at three o'clock.\"\nII. \"Hello! I'm Emre, and I'm in 5/C.\"\nIII. \"At half past eight, our first lesson starts.\"\nIV. \"At twelve o'clock, I have lunch with my friends.\"\n\n**Which is the best order?**",
  "II – III – IV – I",
  [("II – IV – III – I", "12.00'yi 8.30'dan önce koyma."), ("III – II – IV – I", "Tanıtımı sonraya bırakma."), ("II – III – I – IV", "'In the end'i ortaya koyma.")],
  "Giriş → saat sırasıyla olaylar → bitiş.", "II, III (8.30), IV (12.00), I (3.00).", "II – III – IV – I.",
  g=saatler([(8, 30), (12, 0), (3, 0)], ["", "", ""], H=520), cizim="Üç saat: 8.30, 12.00, 3.00.", uyaran="resim", beceri="konuşmayı düzenleme")

# 20
T("K9 D/Y dizisi", "orta", "S6",
  "Look at the self-check list Kerem filled in after his talk.\n1. Kerem spoke loudly.\n2. Kerem used new words.\n3. Kerem looked at his friends.\n4. Kerem spoke slowly.\n\n**Which of the following shows True (T) and False (F) for the sentences in order?**",
  "T – T – F – T",
  [("T – T – T – T", "Çarpıyı görmeme."), ("F – T – F – T", "İlk tiki görmeme."), ("T – F – F – T", "İkinci tiki görmeme.")],
  "Öz değerlendirme listesindeki işaretleri cümlelerle karşılaştır.", "Liste: loudly ✓, new words ✓, looked at friends ✗, slowly ✓.", "T – T – F – T.",
  g=sahne(dict(ham=[lambda W, H: K.rect(W * 0.1, H * 0.05, W * 0.8, H * 0.9, "#FFFFFF", rx=18, sw=4) + "".join(K.isaret(W * 0.8, H * y, H * 0.06, t) for y, t in ((0.3, "tik"), (0.48, "tik"), (0.66, "carpi"), (0.84, "tik")))]),
          [kutu(0.12, 0.08, 0.6, 0.12, "My speaking check", kalin=True, maks=52), kutu(0.12, 0.24, 0.6, 0.12, "I spoke loudly.", maks=48),
           kutu(0.12, 0.42, 0.6, 0.12, "I used new words.", maks=48), kutu(0.12, 0.6, 0.6, 0.12, "I looked at my friends.", maks=48),
           kutu(0.12, 0.78, 0.6, 0.12, "I spoke slowly.", maks=48)]),
  cizim="Konuşma öz değerlendirme listesi: 4 madde, tik-tik-çarpı-tik.", uyaran="tablo", beceri="öz değerlendirme")

# ---------------- OYSS
O("kolay", "S2", "Look at the picture. Emre needs a pencil.",
  [("Write what Emre says to borrow a pencil.", "Can I borrow your pencil, please?", 3, "'pencil' ve izin isteme anlamı var ama yapı eksik (ör. 'Give pencil please') ise 1 puan."),
   ("Write what Ece says when she gives it.", "Sure, here you are.", 2, None),
   ("Write what Emre says after that.", "Thank you!", 1, None)],
  "Ödünç isteme diyaloğu.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("emre", "yan_duz", 0.3, 0.6), ("ece", "yan_duz", 0.7, 0.6, True)], nesneler=[("kalem", ELX, ELY, 0.075, "merkez", 45)])),
  cizim="Emre ve Ece; aralarında kalem.", uyaran="resim", beceri="model diyalog")
O("orta", "S3", "Read the situations. Write what you say.",
  [("You are late for the lesson.", "Sorry, I'm late. Can I come in?", 2, None),
   ("You don't hear the teacher.", "Can you repeat, please?", 2, None),
   ("You want to know the spelling of a word.", "How do you spell it?", 2, None)],
  "Sınıf dili kalıplarını duruma göre kullanma.", uyaran="durum", beceri="sınıf dili")
O("orta", "S4", "Look at the timetable.",
  [("Your friend asks: 'When do we have Music?' Write your answer.", "We have Music on Tuesday and Thursday.", 3, "Tuesday ve Thursday'den yalnız biri yazılmışsa 1 puan; iki gün doğru ama tam cümle değilse 2 puan."),
   ("Write two sentences about Friday.", "On Friday we have PE first. Then we have IT. (Her cümle 2 puan.)", 4, "Cuma dersleri (PE, IT) için yalnız bir doğru cümle 2 puan; iki ders doğru ama tek cümlede ise 3 puan.")],
  "Programdan sözlü/yazılı cevap.",
  g=program([["hesap_makinesi", "gitar", "boya_paleti", "kitap_acik", "futbol_topu"], ["mikroskop", "kure", "mikroskop", "gitar", "bilgisayar"]], GUN5, ["1st", "2nd"], W=1600, H=1001),
  cizim="Ders programı.", uyaran="tablo", beceri="programı anlatma")
O("zor", "S5", "The chart shows how students in 5/A come to school.",
  [("Write the most common way.", "on foot", 2, None),
   ("Write two sentences to present the results to your class.", "Twelve students come on foot. Three students come by car. (Her cümle 2 puan.)", 4, "Grafikteki bir sonucu (on foot 12 ya da by car 3) doğru sayıyla veren tek cümle 2 puan; sayı yanlış ama ulaşım yolu doğru ise o cümle 1 puan.")],
  "Anket sonucunu sunma.",
  g=cubuk([12, 8, 5, 3], ["spor_ayakkabi", "okul_servisi", "otobus", "araba_kirmizi"], ["On foot", "School bus", "Bus", "Car"], 12, 6, W=1600, H=1001),
  cizim="Okula geliş anketi.", uyaran="grafik", beceri="anket sunumu")
O("zor", "S6", "Think about your last talk in the English lesson.",
  [("Write one thing you did well.", "I spoke loudly. / I used new words.", 2, None),
   ("Write one thing you want to do better next time and how.", "I'll speak slowly. I'll practise with my friend. (Hedef 2 + yol 2.)", 4, "Yalnız hedef (ör. 'I'll speak slowly') yazılmış, nasıl yapacağı yoksa 2 puan.")],
  "Konuşma sürecini değerlendirme.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ece", "on_mutlu", 0.5, 0.66)])), cizim="Sınıfta konuşan Ece.", uyaran="resim", beceri="öz değerlendirme")
