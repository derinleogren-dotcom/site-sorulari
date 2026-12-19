# 5. sınıf · Theme 2 Classroom Life · Dinleme (L1–L4) · 20 test + 5 OYSS
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]
GUN5 = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# 1
T("K8 Boşluk doldurma", "kolay", "L3",
  "Ali is late for the English lesson. He knocks on the door, and the teacher looks at him.\n\n**Which sentence completes Ali's empty speech bubble?**",
  "Sorry, I'm late. Can I come in?",
  [("Can I go out, please?", "Sınıfa giren öğrenci dışarı çıkmak istemez (giriş-çıkış kalıbını karıştırma)."),
   ("How do you spell it?", "Harf harf söyletme kalıbı; duruma uymaz."),
   ("Good night, teacher.", "Ders saatinde veda/akşam kalıbı.")],
  "Derse geç kalan öğrenci özür diler ve içeri girmek için izin ister.",
  "Öğretmenin balonu: 'Yes, come in, Ali. Sit down, please.'", "Uygun satır 'Sorry, I'm late. Can I come in?'.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ali", "yan_duz", 0.25, 0.6), ("ogrt_k", "yan_duz", 0.7, 0.72, True)], balon=[(*B2[0], 0.25, 0.38), (*B2[1], 0.7, 0.3)]),
          [balon(*B2[0], "______"), balon(*B2[1], "Yes, come in, Ali. Sit down, please.")]),
  cizim="Sınıf kapısında Ali ve öğretmen; Ali'nin balonu boş.", uyaran="resim", beceri="sınıf dilini dinlemede tanıma")

# 2
T("K6 Eşleştirme", "orta", "L2",
  "At the start of the lesson, Ms. Aydın gives four instructions, and the students follow them in pictures I–IV.\n1. \"Open your books, please.\"\n2. \"Raise your hand.\"\n3. \"Look up at the window, please.\"\n4. \"Be quiet, please.\"\n\n**Which option matches Ms. Aydın's instructions with the pictures?**",
  "1 – II, 2 – IV, 3 – I, 4 – III",
  [("1 – II, 2 – III, 3 – I, 4 – IV", "'Raise your hand' ile 'Be quiet' resimlerini karıştırma."),
   ("1 – I, 2 – IV, 3 – II, 4 – III", "Kitap açma ile pencereye bakmayı ters eşleme."),
   ("1 – IV, 2 – II, 3 – I, 4 – III", "El kaldırma ile kitap açmayı karıştırma.")],
  "Her yönergenin eylemini (open book, raise hand, look up, be quiet) resimdeki hareketle eşle.",
  "I yukarı bakan öğrenci, II açık kitap, III susma işareti, IV kolu yukarıda öğrenci.", "1–II, 2–IV, 3–I, 4–III.",
  g=panel([dict(bg="ap_sinif", kisiler=[("can", "yan_yukari", 0.5, 0.75)]),
           dict(zemin_renk=K.P["acik_gri"], masa=[(0.2, 0.62, 0.6)], kisiler=[("elif", "yan_oturan", 0.22, 0.58)], nesneler=[("kitap_acik", 0.55, 0.625, 0.14)]),
           dict(bg="ap_sinif", kisiler=[("ayse", "on_sus_isareti", 0.5, 0.75)]),
           dict(bg="ap_sinif", kisiler=[("emre", "on_el_sallama", 0.5, 0.75)])], 2, 2, ["I", "II", "III", "IV"], bant_oran=0.12),
  cizim="4 panel: I yukarı (pencereye) bakan Can, II masada açık kitapla Elif, III susma işareti yapan Ayşe, IV elini kaldıran Emre.",
  uyaran="resim", beceri="yönergeyi resimle eşleme")

# 3
T("Tip3k Karar", "orta", "L3",
  "Zeynep shows her timetable to her new friend.\n<i>Zeynep:</i> I love music, so I take my guitar to school on that day. We also have Science on the same day.\n\n**According to the timetable, which day is Zeynep talking about?**",
  "Thursday",
  [("Monday", "Pazartesi müzik yok; fen dersi tek başına yetmez."),
   ("Tuesday", "Salı müzik var ama fen yok; ikinci şartı atlama."),
   ("Friday", "Cuma beden eğitimi ve fen; müzik yok.")],
  "İki bilgiyi (müzik + fen aynı gün) programda birlikte ara.",
  "Program: Pzt fen–matematik, Salı müzik–Türkçe, Çar matematik–resim, Per müzik–fen, Cuma beden–fen.", "İki şartı yalnız Perşembe sağlar.",
  g=program([["mikroskop", "gitar", "hesap_makinesi", "gitar", "futbol_topu"], ["hesap_makinesi", "kitap_acik", "boya_paleti", "mikroskop", "mikroskop"]],
            GUN5, ["1st", "2nd"]),
  cizim="2 ders × 5 gün ders programı (ikonlarla): Pzt fen/mat, Salı müzik/Türkçe, Çar mat/resim, Per müzik/fen, Cuma beden/fen.",
  uyaran="tablo", beceri="programa göre karar")

# 4
T("Görsel seçenek", "kolay", "L3",
  "Can opens his schoolbag before the lesson.\n<i>Can:</i> Oh no! I need my ruler for the Maths lesson. Where is it?\n\n**Which picture shows the thing Can is looking for?**",
  "III",
  [("I", "Silgi; 'ruler' sözcüğünü tanımama."), ("II", "Kalemlik; nesneleri karıştırma."), ("IV", "Okul çantası; aranan nesne değil, aranan yer.")],
  "Dinlenen nesne adını (ruler) resimle eşle.", "I silgili kalem, II kalemlik, III cetvel, IV okul çantası.", "Cevap III.",
  g=ikon_satiri(["silgi_kalem", "kalemlik", "cetvel", "okul_cantasi"], ["I", "II", "III", "IV"]),
  cizim="4 kart: silgili kalem, kalemlik, cetvel, okul çantası; altlarında I–IV.", uyaran="resim", beceri="sınıf eşyasını tanıma")

# 5
T("K1 Öncüllü", "orta", "L2",
  "Mr. Kaya walks into the classroom at the beginning of the lesson.\n<i>Mr. Kaya:</i> Good morning, class! Today is Wednesday. We have two Maths lessons today. Please take out your notebooks and your rulers. Don't use your calculators.\n\n"
  "I. The students need their rulers.\nII. The students can use calculators.\nIII. The lesson is on Wednesday.\n\n**According to Mr. Kaya's words, which statements are correct?**",
  "I and III",
  [("I only", "Gün bilgisini atlama."), ("II and III", "'Don't use' olumsuz yönergesini kaçırma."), ("I, II and III", "Hesap makinesi yasağını kaçırma.")],
  "Her ifadeyi konuşmadaki gün, eşya ve yasak bilgisiyle sına.", "Wednesday; notebooks and rulers; don't use calculators.", "I ve III doğru.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.45, 0.68, 0.4)], kisiler=[("ogrt_e", "yan_gosteren", 0.3, 0.75)], nesneler=[("cetvel", 0.6, 0.685, 0.035), ("hesap_makinesi", 0.76, 0.685, 0.15)], ham=[levha(0.715, 0.07, 0.265, 0.2)]),
          [kutu(0.72, 0.08, 0.255, 0.18, "Maths\nWednesday", kalin=True, maks=48)]),
  cizim="Sınıfta konuşan Mr. Kaya; yanda cetvel ve hesap makinesi, 'Maths · Wednesday' etiketi.", uyaran="resim", beceri="öğretmen konuşmasından ayrıntı")

# 6
T("K3 Olumsuz kök", "orta", "L3", kt="olumsuz",
  kok="Elif makes a poster of her school day with four clocks (I–IV) and talks about it.\n<i>Elif:</i> I get up at seven o'clock. School starts at half past eight. Lunch is at twelve o'clock, and I go home at three o'clock.\n\n**Which clock on Elif's poster does <u>NOT</u> show a time in her talk?**",
  dogru="IV",
  celd=[("I", "Saat 7.00 konuşmada var."), ("II", "8.30 'half past eight'."), ("III", "12.00 öğle yemeği.")],
  ilke="Her saati konuşmadaki saatle karşılaştır.", veri="I 7.00, II 8.30, III 12.00, IV 4.00.", sonuc="16.00 (IV) konuşmada yok; eve dönüş 3.00.",
  g=saatler([(7, 0), (8, 30), (12, 0), (4, 0)], ["I", "II", "III", "IV"]),
  cizim="4 analog saat: 7.00, 8.30, 12.00, 4.00; altlarında I–IV.", uyaran="resim", beceri="saat dinleme")

# 7
T("K2 En uygun (grafik)", "orta", "L4", grafik=True,
  kok="The teacher of 5/C shows a chart of the students' favourite school subjects.\n<i>Teacher:</i> ______ is the most popular subject in our class, and only four students like ______ best.\n\n**Which option completes the teacher's sentence about the chart?**",
  dogru="Art – Maths",
  celd=[("Music – Maths", "Müzik (7) ile resmi (9) karıştırma."), ("Art – Science", "Fen (6) sayısını yanlış okuma."), ("Maths – Art", "En çok ile en azı ters okuma.")],
  ilke="En yüksek sütunu ve 4 değerindeki sütunu bul.", veri="Art 9, Music 7, Science 6, Maths 4.", sonuc="Art – Maths.",
  g=cubuk([9, 7, 6, 4], ["boya_paleti", "gitar", "mikroskop", "hesap_makinesi"], ["Art", "Music", "Science", "Maths"], 10, 5),
  cizim="İkonlu sütun grafiği: Art 9, Music 7, Science 6, Maths 4.", uyaran="grafik", beceri="grafik hakkındaki konuşmayı anlama")

# 8
T("K7 Sıralama", "kolay", "L2",
  "Emre talks about his school day on the school radio, but his sentences are mixed up here.\na) At ten o'clock, we have PE. We play football.\nb) At half past eight, the first lesson starts. It's Maths.\nc) At twelve o'clock, I have lunch with my friends.\n\n**According to the clocks, which is the correct order of Emre's sentences?**",
  "b – a – c",
  [("a – b – c", "Saatleri sıralamama."), ("b – c – a", "12.00'yi 10.00'dan önce koyma."), ("c – b – a", "Öğle yemeğini güne başlangıç sanma.")],
  "Saatlere göre (8.30 → 10.00 → 12.00) sırala.", "b 8.30, a 10.00, c 12.00.", "b – a – c.",
  g=saatler([(8, 30), (10, 0), (12, 0)], ["Maths", "PE", "lunch"], H=560), cizim="Üç saat: 8.30 Maths, 10.00 PE, 12.00 lunch.",
  uyaran="resim", beceri="zaman sırası")

# 9
T("K9 D/Y dizisi", "orta", "L3",
  "Kerem talks about his week in a video call with his cousin. His timetable is on the wall behind him.\n<i>Kerem:</i> My favourite day is Friday. I love computers! I don't like Mondays because we have Maths in the first lesson.\n\n"
  "1. Kerem likes Fridays best.\n2. Kerem has IT on Fridays.\n3. Kerem has PE on Fridays.\n4. Kerem likes computers.\n\n**According to Kerem's words and his timetable, which option shows True (T) and False (F) in order?**",
  "T – T – F – T",
  [("T – T – T – T", "Programda beden eğitimi Salı'da; Cuma'da değil."), ("T – F – F – T", "Cuma 2. dersteki IT'yi görmeme."), ("F – T – F – T", "'My favourite day is Friday' cümlesini kaçırma.")],
  "Her cümleyi konuşmadaki ya da programdaki bilgiyle karşılaştır.", "Konuşma: favori gün Cuma, bilgisayar sever. Program: Cuma English–IT, Salı PE–Science.", "T – T – F – T.",
  g=V.tablo(["Day", "1st lesson", "2nd lesson"], [["Monday", "Maths", "Turkish"], ["Tuesday", "PE", "Science"], ["Wednesday", "Art", "Maths"], ["Thursday", "Music", "English"], ["Friday", "English", "IT"]], baslik="Kerem's Timetable · 5/C", renk=V.YESIL, punto=40),
  cizim="Kerem'in haftalık programı: 5 gün × 2 ders.", uyaran="tablo", beceri="dinlenen metin + program ile D/Y")

T("K10 Hata bulma", "orta", "L1", kt="olumsuz",
  kok="A student and the teacher talk in the English lesson. One of the student's lines is wrong.\n\n**Which line does <u>NOT</u> fit the conversation?**",
  dogru="II",
  celd=[("I", "'Can you repeat?' isteğine uygun."), ("III", "Harf harf söyleme isteğine uygun cevap."), ("IV", "Teşekküre uygun karşılık.")],
  ilke="Her satır önceki cümleye cevap olmalı.", veri="Öğretmen sözcüğü tekrar eder; Ayşe (II) 'It's half past nine.' der.",
  sonuc="II saat bildirir, tekrar isteğine cevap değildir.",
  belge=dict(baslik="In the English lesson", satirlar=[["Teacher", "Today's new word is 'eraser'."], ["Ayşe", "(I) Sorry, can you repeat, please?"],
             ["Teacher", "Of course. Eraser."], ["Ayşe", "(II) It's half past nine."], ["Teacher", "Ayşe, how do you spell it?"],
             ["Ayşe", "(III) E-R-A-S-E-R."], ["Teacher", "Well done!"], ["Ayşe", "(IV) Thank you, teacher."]]),
  uyaran="diyalog", beceri="sınıf dili kalıpları")

# 11
T("K5 Çok sütunlu", "zor", "L2",
  "Ece and Yusuf are looking at their class timetable.\n<i>Ece:</i> On my favourite day, we have Art in the first lesson.\n<i>Yusuf:</i> I don't like the day with two Maths lessons.\n\n**According to the timetable, which days are Ece and Yusuf talking about?**",
  ["Wednesday", "Monday"],
  [(["Wednesday", "Thursday"], "Perşembe tek matematik; 'two Maths lessons' bilgisini atlama."),
   (["Tuesday", "Monday"], "Salı ilk ders müzik; Ece'yi yanlış bulma."),
   (["Friday", "Monday"], "Cuma ilk ders beden eğitimi.")],
  "Her konuşmacının ipucunu programdaki satır ve sütunlarla karşılaştır.",
  "1. ders: Pzt mat, Salı müzik, Çar resim, Per Türkçe, Cuma beden · 2. ders: Pzt mat, Salı fen, Çar Türkçe, Per mat, Cuma bilgisayar.",
  "Ece Çarşamba, Yusuf Pazartesi.", sutun=["Ece", "Yusuf"],
  g=program([["hesap_makinesi", "gitar", "boya_paleti", "kitap_acik", "futbol_topu"], ["hesap_makinesi", "mikroskop", "kitap_acik", "hesap_makinesi", "bilgisayar"]],
            GUN5, ["1st", "2nd"]),
  cizim="2 ders × 5 gün program: Pzt mat/mat, Salı müzik/fen, Çar resim/Türkçe, Per Türkçe/mat, Cuma beden/bilgisayar.",
  uyaran="tablo", beceri="programdan bilgi bulma")

# 12
T("K13 Görüş değerlendirme", "zor", "L3", kt="görüş",
  kok="The students come back to the classroom after the break.\n<i>Ms. Demir:</i> Please put your schoolbags under your desks. Don't eat in the classroom. Now, look at the board.\n"
  "Four students commented.\n<i>Ali:</i> The teacher is pointing at the board.\n<i>Elif:</i> The students can eat in the classroom.\n<i>Can:</i> Schoolbags go under the desks.\n<i>Defne:</i> The teacher is outside the classroom.\n\n**According to the picture and Ms. Demir's words, whose comments are correct?**",
  dogru="Ali and Can",
  celd=[("Ali and Elif", "'Don't eat' yasağını kaçırma."), ("Can and Defne", "Resimdeki yeri yanlış okuma."), ("Ali, Elif and Can", "Elif'in yorumunu sınamama.")],
  ilke="Her yorumu konuşma ve resimle karşılaştır.", veri="Öğretmen tahtayı gösteriyor; yer sınıf; yemek yasak; çantalar sıranın altına.",
  sonuc="Ali ve Can doğru.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_gosteren", 0.68, 0.75, True)], nesneler=[("akilli_tahta", 0.32, 0.45, 0.3, "merkez")])),
  cizim="Sınıfta akıllı tahtayı gösteren öğretmen.", uyaran="resim", beceri="kuralları dinleyip yorumlama")

# 13
T("K2 En uygun", "zor", "L4", uzun=True,
  kok="In the Science lesson, your teacher speaks very fast. You don't understand the new word, and you want to hear it again.\n\n**Which sentence is the best to say to your teacher?**",
  dogru="Excuse me, teacher. Can you repeat the word, please? I didn't understand it.",
  celd=[("Excuse me, teacher. Can I go out, please? I want to drink some water.", "İzin isteme; tekrar isteği değil."),
        ("Good morning, teacher. Today is Monday, and we have Science and Maths.", "Selam ve bilgi; isteği karşılamaz."),
        ("Sorry, I'm late. The bus didn't come, so I walked to school today.", "Geç kalma özrü; duruma uymaz.")],
  ilke="Anlamadığın bir sözcüğü tekrar etmesini kibarca iste.", veri="Durum: öğretmen hızlı konuşuyor, sözcüğü anlamadın.",
  sonuc="En uygun: 'Can you repeat the word, please?'", uyaran="durum", beceri="dinlediğine göre tepki")

# 14
T("K6 Eşleştirme", "orta", "L4",
  "Four students talk about their favourite lessons on the school radio. The class timetable is on the classroom wall.\n1. \"My favourite lesson is on Monday at nine o'clock.\"\n2. \"I love the lesson on Tuesday at ten o'clock.\"\n3. \"My favourite is on Thursday at nine o'clock.\"\n4. \"I like the lesson on Friday at ten o'clock best.\"\n"
  "a) Music  b) PE  c) Maths  d) Art\n\n**According to the timetable, which option matches the students with their favourite lessons?**",
  "1 – c, 2 – a, 3 – d, 4 – b",
  [("1 – c, 2 – d, 3 – a, 4 – b", "Salı 10.00 ile Perşembe 9.00'ı karıştırma."), ("1 – b, 2 – a, 3 – d, 4 – c", "Pazartesi ile Cuma satırını karıştırma."), ("1 – c, 2 – a, 3 – b, 4 – d", "Perşembe ile Cuma'yı karıştırma.")],
  "Her konuşmadaki gün ve saati programda bul, ders resmini adlandır.", "Mon 9 hesap makinesi (Maths), Tue 10 gitar (Music), Thu 9 palet (Art), Fri 10 top (PE).", "1–c, 2–a, 3–d, 4–b.",
  g=V.tablo(["Time", "Mon", "Tue", "Wed", "Thu", "Fri"], [["9:00", "ikon:hesap_makinesi", "ikon:kitap_acik", "ikon:mikroskop", "ikon:boya_paleti", "ikon:kure"], ["10:00", "ikon:kure", "ikon:gitar", "ikon:bilgisayar", "ikon:kitap_acik", "ikon:futbol_topu"]], baslik="Class 5/A · Timetable", renk=V.MAVI, H=700),
  cizim="Ders programı: 2 saat × 5 gün, ders resimleri; ders adı yazmaz.", uyaran="tablo", beceri="dinlediğini yorumlayıp ilişkilendirme")

T("K8 Boşluk doldurma", "kolay", "L2",
  "Defne and Ece are texting about the next day's timetable.\n\n**Which message completes Ece's empty message on the screen?**",
  "We have Music and Science.",
  [("It's ten o'clock.", "Saat bildirir; 'What lessons' sorusunun cevabı değil."),
   ("I have a pencil and a ruler.", "Eşya bildirir; soruyla ilgisiz."),
   ("We have PE and Maths.", "Defne'nin 'bring my guitar' cevabıyla uyuşmaz (müzik yok).")],
  "Boşluk soruya cevap olmalı ve sonraki mesajla uyumlu olmalı.",
  "Defne: 'What lessons do we have tomorrow?' Ece: '______' Defne: 'Great! I'll bring my guitar and my lab coat.'", "Müzik ve fen uyar.",
  g=sohbet("defne", "ece", [("sol", "What lessons do we have tomorrow?"), ("sag", "______"), ("sol", "Great! I'll bring my guitar and my lab coat.")]),
  cizim="Defne ile Ece'nin mesajlaşma ekranı; Ece'nin mesajı boş.", uyaran="sohbet ekranı", beceri="ders programı konuşması")

# 16
T("K3 Olumsuz kök", "kolay", "L1", kt="olumsuz",
  kok="The class is going to listen to a talk about the objects on a teacher's desk. The teacher shows a photo of the desk first.\n\n**Which word will the students probably <u>NOT</u> hear in the talk?**",
  dogru="ball",
  celd=[("ruler", "Resimde cetvel var."), ("schoolbag", "Resimde okul çantası var."), ("book", "Resimde kitap var.")],
  ilke="Dinleme öncesi resimdeki nesnelerden sözcük tahmin et.", veri="Masada kitap, cetvel, kalemlik; yerde okul çantası.", sonuc="Top resimde yok.",
  g=sahne(dict(zemin_renk=K.P["acik_gri"], masa=[(0.2, 0.55, 0.6)], nesneler=[("kitap_acik", 0.35, 0.555, 0.14), ("cetvel", 0.55, 0.55, 0.05), ("kalemlik", 0.7, 0.555, 0.2), ("okul_cantasi", 0.88, 0.97, 0.3)])),
  cizim="Masada açık kitap, cetvel, kalemlik; yerde okul çantası.", uyaran="resim", beceri="dinleme öncesi tahmin")

# 17
T("K1 Öncüllü", "zor", "L3",
  "On Monday afternoon, the students hear an announcement.\n<i>Announcer:</i> Attention, students! Tomorrow is Tuesday. The Art lesson is not in the classroom. It's in the school garden at ten o'clock. Bring your paints and brushes. Don't forget your hats!\n\n"
  "I. The Art lesson is on Tuesday.\nII. The students paint in the classroom.\nIII. The students need hats.\n\n**Which statements about the announcement are correct?**",
  "I and III",
  [("I only", "Şapka bilgisini atlama."), ("II and III", "'not in the classroom' olumsuzunu kaçırma."), ("I, II and III", "Yer bilgisini yanlış anlama.")],
  "Duyurudaki gün, yer ve eşya bilgisini ayrı ayrı sına.", "Tuesday; school garden; paints, brushes, hats.", "I ve III doğru.",
  g=sahne(dict(bg="ap_okul_bahce", nesneler=[("tuval_sovale", 0.45, 0.95, 0.55), ("boya_paleti", 0.7, 0.8, 0.14, "merkez"), ("gunes_sapkasi", 0.85, 0.8, 0.14, "merkez")]),
          [kutu(0.05, 0.05, 0.4, 0.12, "Art · 10:00", kalin=True, maks=48)]),
  cizim="Okul bahçesinde şövale, boya paleti ve şapka; 'Art · 10:00' etiketi.", uyaran="resim", beceri="duyurudan ayrıntı")

# 18
T("K7 Sıralama", "orta", "L2",
  "Elif needs an eraser in the Art lesson. The lines of her conversation with Ali are mixed up.\nI. Yes, of course. Here you are.\nII. Excuse me, Ali. Can I borrow your eraser?\nIII. You're welcome.\nIV. Thank you very much!\n\n**Which is the correct order of the conversation?**",
  "II – I – IV – III",
  [("I – II – IV – III", "Rica gelmeden vermek."), ("II – IV – I – III", "Teşekkürü vermeden önce koyma."), ("II – I – III – IV", "'You're welcome'ı teşekkürden önce koyma.")],
  "Rica → verme → teşekkür → karşılık sırası.", "II rica, I verme, IV teşekkür, III karşılık.", "II – I – IV – III.",
  uyaran="diyalog", beceri="sınıf dili diyalog sırası")

# 19
T("K9 D/Y dizisi", "zor", "L4", grafik=True,
  kok="The teacher of 5/A draws a chart of the things students forgot last week and says four sentences about it.\n"
  "1. \"Eight students forgot their rulers.\"\n2. \"More students forgot their pencils than their books.\"\n3. \"Erasers are the least forgotten things.\"\n4. \"Twenty students forgot something in total.\"\n\n**According to the chart, which option shows True (T) and False (F) for the teacher's sentences?**",
  dogru="F – T – T – T",
  celd=[("T – T – T – T", "Cetvel sütununu (6) 8 okuma."), ("F – T – F – T", "En küçük sütunu bulmama."), ("F – F – T – F", "Toplamı (6+8+4+2=20) hesaplamama.")],
  ilke="Her cümleyi grafikteki sayıyla sına; toplamı hesapla.", veri="Rulers 6, pencils 8, books 4, erasers 2.", sonuc="F – T – T – T.",
  g=cubuk([6, 8, 4, 2], ["cetvel", "kalem", "kitap_acik", "silgi_kalem"], ["Rulers", "Pencils", "Books", "Erasers"], 10, 5),
  cizim="İkonlu sütun grafiği: cetvel 6, kalem 8, kitap 4, silgi 2.", uyaran="grafik", beceri="grafikli dinlemede D/Y")

# 20
T("K2 En uygun", "zor", "L1",
  "Before a listening activity, the students see a photo: in a classroom, a girl is raising her hand, and the teacher is looking at her.\n\n**What is the girl in the photo probably going to say?**",
  "Excuse me, can I answer the question?",
  [("Good night, see you tomorrow.", "Ders sırasında veda; resimle uyumsuz."), ("I'm from Germany.", "Konuyla ilgisiz."), ("Let's play football in the garden.", "Sınıf sahnesiyle uyumsuz.")],
  "Dinleme öncesi resimdeki eylemden (el kaldırma) konuşmayı tahmin et.", "Resim: sınıfta el kaldıran kız, tahtada soru işareti.", "Söz isteme cümlesi.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("elif", "on_el_sallama", 0.35, 0.65), ("ogrt_e", "yan_duz", 0.75, 0.75, True)]),
          [kutu(0.42, 0.1, 0.16, 0.16, "?", kalin=True, maks=90)]),
  cizim="Sınıfta elini kaldıran Elif ve öğretmen; üstte soru işareti.", uyaran="resim", beceri="dinleme öncesi tahmin")

# ---------------- OYSS
O("kolay", "L3",
  "Ali talks about his school day in a video for his e-pal.\n<i>Ali:</i> School starts at half past eight. We have lunch at twelve o'clock. School finishes at three o'clock.",
  [("Write the time school starts.", "half past eight (8.30)", 2, None),
   ("Write the time of lunch.", "twelve o'clock (12.00)", 2, None),
   ("Write the time school finishes.", "three o'clock (3.00)", 2, None)],
  "Konuşmadaki saatler saat kadranlarıyla eşleşir.",
  g=saatler([(8, 30), (12, 0), (3, 0)], ["start", "lunch", "finish"], H=560), cizim="Üç saat: 8.30, 12.00, 3.00.", uyaran="resim", beceri="saat dinleme")
O("orta", "L2",
  "Ms. Demir starts the first lesson of the week.\n<i>Ms. Demir:</i> Good morning! Today is Monday. We have Maths, then Science. Please open your books to page 12. Don't talk, and raise your hand to answer.",
  [("Write the day and the two lessons.", "Monday; Maths and Science", 4, "Gün (Monday) doğru ama derslerden biri eksik ya da yanlış ise 2 puan; gün yanlış, iki ders (Maths, Science) doğru ise 2 puan."),
   ("Write two classroom rules from the talk.", "Don't talk. / Raise your hand to answer. / Open your books.", 4, "Konuşmadaki kurallardan (Don't talk / Raise your hand / Open your books) yalnız biri doğru yazılmışsa 2 puan.")],
  "Konuşmadan gün, ders ve kural bilgisi bulunur.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.45, 0.68, 0.4)], kisiler=[("ogrt_k", "yan_duz", 0.25, 0.75)], nesneler=[("kitap_acik", 0.6, 0.685, 0.12), ("hesap_makinesi", 0.75, 0.685, 0.15)], ham=[levha(0.715, 0.07, 0.265, 0.2)]),
          [kutu(0.72, 0.08, 0.255, 0.18, "Monday", kalin=True, maks=56)]),
  cizim="Sınıfta öğretmen masası yanında Ms. Demir; masada kitap ve hesap makinesi; 'Monday' etiketi.", uyaran="resim", beceri="öğretmen konuşmasından bilgi")
O("orta", "L4",
  "The students of 5/D vote for their favourite school subjects, and the class president shows the results on a chart.",
  [("Write the most popular subject.", "Music", 2, None),
   ("Write the number of students who like Art best.", "five (5)", 2, None),
   ("Write your favourite subject and give a reason (1–2 sentences).", "My favourite subject is Science because I like experiments. (Ders 2 + gerekçe 2 puan.)", 4, "Ders adı doğru yazılmış ama 'because …' gerekçesi yoksa 2 puan; gerekçe var ama ders adı bir ders değilse 2 puan.")],
  "Grafikten bilgi ve kişisel görüş.", g=cubuk([5, 10, 8, 3], ["boya_paleti", "gitar", "mikroskop", "hesap_makinesi"], ["Art", "Music", "Science", "Maths"], 10, 5),
  cizim="5/D sevilen ders grafiği: Art 5, Music 10, Science 8, Maths 3.", uyaran="grafik", beceri="grafik ve görüş")
O("zor", "L1",
  "Before a listening activity about a classroom, the teacher shows the class a photo of a classroom.",
  [("Write the names of three objects in the picture.", "globe, computer, schoolbag, board, desk (her doğru sözcük 1 puan, en çok 3)", 3, "Resimdeki nesnelerden (globe, computer, schoolbag, board, desk) her doğru yazılan 1 puan; yazımda tek harf hatası olan sözcük 1 puan alır."),
   ("Write one question you can ask about the classroom.", "Where is the globe? / What is on the desk? / Is there a computer?", 3, "Sınıftaki bir nesneyi soran soru anlaşılır ama soru yapısı bozuksa (ör. 'Where globe?') 1 puan.")],
  "Dinleme öncesi resimden sözcük ve soru üretme.",
  g=sahne(dict(bg="ap_sinif", masa=[(0.3, 0.68, 0.45)], nesneler=[("kure", 0.42, 0.685, 0.22), ("bilgisayar", 0.62, 0.685, 0.2), ("okul_cantasi", 0.88, 0.97, 0.28), ("akilli_tahta", 0.5, 0.3, 0.25, "merkez")])),
  cizim="Sınıfta masa üzerinde küre ve bilgisayar, yerde çanta, duvarda akıllı tahta.", uyaran="resim", beceri="dinleme öncesi hazırlık")
O("zor", "L4",
  "Yusuf talks about his week in the English club.\n<i>Yusuf:</i> My favourite day is Thursday. We have IT and English. I don't like Mondays because we have two Maths lessons.",
  [("Write Yusuf's favourite day and the reason.", "Thursday, because they have IT and English.", 4, "Gün (Thursday) doğru, gerekçede IT ve English'ten yalnız biri ya da hiçbiri yoksa 2 puan."),
   ("Write about your favourite school day (2–3 sentences).", "My favourite day is Friday. We have PE and Music. I love playing football. (Gün 2 + dersler 2 + dil 2.)", 6, "Gün ve o günün dersleri yazılmış ama 'We have' yapısında ya da gün adında hata varsa 4 puan; yalnız gün adı yazılmışsa 2 puan.")],
  "Dinlenen modeli kendine uyarlama.", uyaran="dinleme metni", beceri="dinlediğini kendine uyarlama")
