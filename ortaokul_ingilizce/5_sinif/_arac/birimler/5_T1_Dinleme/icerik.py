# 5. sınıf · Theme 1 School Life · Dinleme (L1–L4) · 20 test + 5 OYSS
# Dinleme maddeleri kâğıtta dinleme metni (transcript) olarak verilir.
D = "ENG.5.1_Dinleme/"
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]

# 1
T("K2 En uygun", "kolay", "L3",
  "Ali arrives at school in the morning. He greets his teacher, Ms. Yılmaz, at the school gate.\n\n**Which reply fits the empty speech bubble of Ms. Yılmaz best?**",
  "Good morning, Ali. Welcome to school!",
  [("Good night, Ali. Sleep well!", "Sabah karşılamasında akşam vedası (selamlaşma kalıbını karıştırma)."),
   ("I'm from Türkiye. I'm Turkish.", "Selama yanıt değil; ülke sorusunun cevabı."),
   ("Goodbye, Ali. See you tomorrow!", "Gelişte değil ayrılışta kullanılır.")],
  "Sabah okula gelen öğrenciye öğretmen sabah selamıyla karşılık verir.", "Ali'nin balonu: 'Good morning, Ms. Yılmaz!'; resimde okul kapısı, sabah gelişi.",
  "Uygun yanıt 'Good morning, Ali. Welcome to school!'.",
  g=havuz(D + "ING5_T1L_G01.png", [balon(*B2[0], "Good morning, Ms. Yılmaz!"), balon(*B2[1], "?")]),
  cizim="Okul kapısında öğretmen ve çantalı öğrenciler; Ali'nin balonunda selam, öğretmeninkinde soru işareti.", uyaran="resim",
  beceri="selamlaşmaya uygun karşılık")

# 2
T("K6 Eşleştirme", "orta", "L2",
  "On the school tour day, four students speak in four different places (I–IV).\n"
  "1. <i>Elif:</i> I'm hungry. I want a sandwich and some juice.\n"
  "2. <i>Ali:</i> I love running and playing football here.\n"
  "3. <i>Zeynep:</i> Shh! Be quiet, please. People are reading here.\n"
  "4. <i>Emre:</i> Look at this microscope! I love experiments.\n\n**Which option matches the speakers with the places in the pictures?**",
  "1 – III, 2 – IV, 3 – I, 4 – II",
  [("1 – III, 2 – I, 3 – IV, 4 – II", "Spor sahası ile kütüphaneyi karıştırma."),
   ("1 – II, 2 – IV, 3 – I, 4 – III", "Kantin ile laboratuvarı karıştırma."),
   ("1 – I, 2 – IV, 3 – III, 4 – II", "'reading' ile 'sandwich' ipuçlarını ters eşleme.")],
  "Her konuşmacının söylediği anahtar sözcük (sandwich, football, reading, microscope) yeri belirler.",
  "I kütüphane, II laboratuvar, III kantin, IV spor sahası.", "Doğru eşleme 1–III, 2–IV, 3–I, 4–II.",
  g=havuz(D + "ING5_T1L_G03.png", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]),
  cizim="4 panel okul yeri: kütüphane, laboratuvar, kantin, spor sahası; bantlarda I–IV.", uyaran="resim", beceri="konuşmacıyı okul yeriyle eşleme")

# 3
T("K1 Öncüllü", "orta", "L2",
  "Mr. Kaya talks to the students on their first visit to the school library. There are four signs (I–IV) near the door.\n"
  "<i>Mr. Kaya:</i> Welcome to our library! Please be quiet here. You can't use your phones in the library. And you can't eat or drink here, please.\n\n"
  "I. Sign I shows a library rule.\nII. Sign II shows a library rule.\nIII. Sign III shows a library rule.\n\n**According to Mr. Kaya's speech, which statements about the signs are correct?**",
  "I and II",
  [("I only", "İçecek yasağını ('you can't eat or drink') kaçırma."),
   ("II and III", "Telefon kuralını kaçırıp top işaretini kural sanma."),
   ("I, II and III", "Konuşmada geçmeyen top yasağını da kabul etme.")],
  "Konuşmadaki kurallar (telefon yok, yiyecek-içecek yok) işaretlerle tek tek karşılaştırılır.",
  "I telefon yasağı, II meyve suyu yasağı, III top yasağı, IV kamera yasağı.", "Konuşmada I ve II geçer; III geçmez.",
  g=havuz(D + "ING5_T1L_G04.png", [kutu(i / 4, 0.84, 0.25, 0.12, r, kalin=True, maks=44) for i, r in enumerate(["I", "II", "III", "IV"])]),
  cizim="4 yasak işareti: telefon, meyve suyu, futbol topu, kamera; altlarında I–IV.", uyaran="resim", beceri="dinlenen kuralı işaretle eşleme")

# 4
T("K3 Olumsuz kök", "orta", "L3", kt="olumsuz",
  kok="The students of Atatürk Secondary School are at a celebration. Their teacher speaks to them.\n<i>Mr. Demir:</i> Today is 29 October, Republic Day. We are in the school garden. There are flags and balloons everywhere. Let's sing our songs together!\n\n**Which of the following is <u>NOT</u> correct according to the picture and the speech?**",
  dogru="The students are celebrating Republic Day in their classroom.",
  celd=[("There are balloons and flags in the school garden.", "Resimde ve konuşmada açıkça var; doğru ifade."),
        ("The students are celebrating a national day at school.", "Konuşmadaki 'Republic Day' ile doğrulanır."),
        ("The celebration is on 29 October.", "Konuşmada tarih verilmiş; doğru ifade.")],
  ilke="Her ifadeyi hem resimle hem konuşmayla sına; yer bilgisine dikkat et.",
  veri="Konuşma: 'We are in the school garden'; resim: bahçede bayraklar, balonlar.", sonuc="Kutlama sınıfta değil bahçededir.",
  g=havuz(D + "ING5_T1L_G06.png"), cizim="Okul bahçesinde Cumhuriyet Bayramı kutlaması: bayrak dizileri, balonlar, öğrenciler, öğretmen.",
  uyaran="resim", beceri="dinlenen bilgiyi resimle doğrulama")

# 5
T("K8 Boşluk doldurma", "kolay", "L3",
  "Can meets Lena, a new student, in the school garden.\n\n**Which sentence completes Lena's answer in the speech bubble?**",
  "I'm from Germany.",
  [("I'm from Italy.", "Arkasından gelen 'I'm German' ile çelişir (ülke-milliyet uyumsuzluğu)."),
   ("I'm ten years old.", "Yaş bildirir; 'Where are you from?' sorusunun cevabı değil."),
   ("I'm in the chess club.", "Kulüp bilgisi; soruyla ilgisiz.")],
  "'Where are you from?' sorusuna ülke adıyla cevap verilir; ülke milliyetle uyumlu olmalı.",
  "Can: 'Hi! I'm Can. Where are you from?' Lena: '______ I'm German.'", "Germany – German uyumludur.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("can", "yan_duz", 0.3, 0.6), ("elif", "yan_duz", 0.68, 0.6, True)], balon=[(*B2[0], 0.3, 0.38), (*B2[1], 0.68, 0.38)]),
          [balon(*B2[0], "Hi! I'm Can. Where are you from?"), balon(*B2[1], "______ I'm German.")]),
  cizim="Okul bahçesinde Can ve yeni öğrenci Lena konuşuyor; iki balon.", uyaran="resim", beceri="ülke-milliyet bilgisi")

# 6
T("Tip3k Karar", "orta", "L3",
  "Zeynep is standing next to the club timetable in the corridor.\n<i>Zeynep:</i> I want to join a club. I'm only free on Wednesdays and Fridays. I don't like sports, but I love thinking games.\n\n**According to the club timetable, which club does Zeynep join?**",
  "the chess club",
  [("the football club", "Cuma boş ama spor sevmiyor; ikinci şartı atlama."),
   ("the music club", "Pazartesi kulübü; boş günler şartını atlama."),
   ("the art club", "Perşembe kulübü; gün şartına uymaz.")],
  "İki şartı (boş gün + ilgi) birlikte kullanarak tek kulübe ulaş.",
  "Programda Pazartesi gitar, Salı boş, Çarşamba satranç, Perşembe resim, Cuma futbol.", "Çarşamba + düşünme oyunu = satranç kulübü.",
  g=havuz(D + "ING5_T1L_G09.png", [kutu(0.22 + i * 0.15, 0.22, 0.15, 0.08, d, kalin=True, maks=30) for i, d in enumerate(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]),
  cizim="5 günlük kulüp programı (gitar, boş, satranç, resim, futbol) ve gösteren Zeynep.", uyaran="tablo", beceri="programa göre karar")

# 7
T("K5 Çok sütunlu", "zor", "L2",
  "The club teacher has a table of four students' clubs. The rows from top to bottom are Ali, Zeynep, Elif and Emre (✓ = in the club). Two of them introduce themselves at the club fair.\n"
  "<i>Speaker 1:</i> I'm in two clubs. I play chess and I paint pictures.\n"
  "<i>Speaker 2:</i> I'm very busy! I'm in three clubs: music, chess and football.\n\n**According to the club table, who are the speakers?**",
  ["Zeynep", "Emre"],
  [(["Elif", "Emre"], "Elif yalnız resim kulübünde; 'two clubs' bilgisini atlama."),
   (["Zeynep", "Ali"], "Ali iki kulüpte (müzik, futbol); 'three clubs' ile çelişir."),
   (["Ali", "Emre"], "Ali'de satranç ve resim yok; birinci konuşmacıyı yanlış bulma.")],
  "Her konuşmacının kulüp sayısını ve adlarını tablodaki satırla karşılaştır.",
  "Ali: müzik, futbol · Zeynep: satranç, resim · Elif: resim · Emre: müzik, satranç, futbol.", "Konuşmacı 1 Zeynep, konuşmacı 2 Emre.",
  g=havuz(D + "ING5_T1L_G11.png"), sutun=["Speaker 1", "Speaker 2"],
  cizim="4 öğrenci portresi × 4 kulüp ikonu (gitar, satranç, boya, futbol) tik/çarpı tablosu.", uyaran="tablo", beceri="dinlenen bilgiyi tabloyla eşleme")

# 8
T("K7 Sıralama", "kolay", "L2",
  "Ali records a video about his school day. His sentences are mixed up.\n"
  "a) It's break time. I'm hungry, so I buy a sandwich.\nb) Good morning! I'm at the school gate now.\nc) Now we're in the classroom. Our teacher is starting the lesson.\n\n**Which order of Ali's sentences matches pictures I, II and III?**",
  "b – c – a",
  [("c – b – a", "Sınıf sahnesini okul kapısından önce koyma."),
   ("b – a – c", "Teneffüs ile dersi yer değiştirme."),
   ("a – b – c", "Panel sırasını dikkate almama.")],
  "Her cümleyi resimdeki yerle (kapı, sınıf, kantin) eşleyip sıraya koy.",
  "I okul kapısı, II sınıfta ders, III kantinde sandviç.", "Sıra b – c – a.",
  g=havuz(D + "ING5_T1L_G12.png", [bant(3, 1, 0.14, ["I", "II", "III"])]),
  cizim="3 panel okul günü: kapıya geliş, sınıfta ders, kantinde teneffüs.", uyaran="resim", beceri="olay sırasını kurma")

# 9
T("K2 En uygun (grafik)", "orta", "L4", grafik=True,
  kok="Ms. Aydın shows the students a chart of the members of four school clubs.\n<i>Ms. Aydın:</i> The ______ club is the most popular club in our school, and the ______ club has eight members.\n\n**Which option completes Ms. Aydın's sentence about the chart?**",
  dogru="music – chess",
  celd=[("art – chess", "Resim kulübünü (10) en kalabalık sanma."),
        ("music – science", "Bilim kulübünün sayısını (6) yanlış okuma."),
        ("science – art", "En az ile en çok üyeyi karıştırma.")],
  ilke="En yüksek sütunu ve 8'e karşılık gelen sütunu bul.", veri="Müzik 12, satranç 8, resim 10, bilim 6.",
  sonuc="En kalabalık müzik; 8 üyeli satranç.",
  g=cubuk([12, 8, 10, 6], ["gitar", "satranc", "boya_paleti", "mikroskop"], ["Music", "Chess", "Art", "Science"], 12, 6),
  cizim="İkonlu sütun grafiği: müzik 12, satranç 8, resim 10, bilim 6; y ekseni 0–12.", uyaran="grafik", beceri="grafikten bilgi")

# 10
T("K13 Görüş değerlendirme", "zor", "L4", kt="görüş", grafik=True,
  kok="The school radio talks about a survey: \"What is your favourite place at school?\" The results for the sports field, the library, the canteen and the lab are on a pie chart. Four students comment on it.\n"
  "<i>Ece:</i> Half of the students like the sports field best.\n<i>Kerem:</i> The canteen is more popular than the library.\n"
  "<i>Yusuf:</i> The lab is the least popular place.\n<i>Ayşe:</i> The library and the lab together are less popular than the sports field.\n\n**According to the pie chart, whose comments are correct?**",
  dogru="Kerem, Yusuf and Ayşe",
  celd=[("Ece and Kerem", "%40'ı 'yarı' sanma."),
        ("Ece, Yusuf and Ayşe", "Kantin %25 ile kütüphane %20'yi karşılaştırmama."),
        ("Kerem and Yusuf", "Toplama gerektiren Ayşe'nin yorumunu hesaplamama (20+15=35<40).")],
  ilke="Her yorumu grafikteki yüzdelerle tek tek sına.", veri="Spor sahası %40, kütüphane %20, kantin %25, laboratuvar %15.",
  sonuc="Kerem (25>20), Yusuf (15 en az), Ayşe (35<40) doğru; Ece yanlış (40 ≠ 50).",
  g=pasta([40, 20, 25, 15], ["futbol_topu", "kitap_yigini", "sandvic", "mikroskop"]),
  cizim="Daire grafiği: spor sahası %40, kütüphane %20, kantin %25, laboratuvar %15 (ikonlu).", uyaran="grafik", beceri="grafikle yorum sınama")

# 11
T("Görsel seçenek", "kolay", "L3",
  "On the first day of school, a woman speaks to a group of students.\n<i>Woman:</i> Shh! You must be quiet here. You can take two books, and you can keep them for two weeks.\n\n**In which picture is the woman speaking?**",
  "III",
  [("I", "Sınıfı seçme: 'books' sözcüğüne takılma."),
   ("II", "Laboratuvarı seçme."),
   ("IV", "Kantini seçme.")],
  "Kitap ödünç alma ve sessizlik kuralı kütüphaneye aittir.", "I sınıf, II laboratuvar, III kütüphane, IV kantin.", "Cevap III.",
  g=havuz(D + "ING5_T1L_G10.png", [bant(4, 1, 0.16, ["I", "II", "III", "IV"])]),
  cizim="4 panel okul yeri: sınıf, laboratuvar, kütüphane, kantin; bantlarda I–IV.", uyaran="resim", beceri="dinlenen ipucundan yeri bulma")

# 12
T("K9 D/Y dizisi", "orta", "L3",
  "Elif talks about a special day in a video for her pen friend's school. Her pen friend's profile card is on the screen next to her.\n<i>Elif:</i> Hi! I'm Elif. I'm from Türkiye. We celebrate National Sovereignty and Children's Day on 23 April. Children from different countries visit Türkiye on this day. This year my pen friend Yuki is visiting my school!\n\n"
  "1. Elif celebrates a national day in April.\n2. Yuki is Turkish.\n3. Yuki is Elif's pen friend.\n4. Yuki is eleven years old.\n\n**According to Elif's talk and the profile card, which option shows True (T) and False (F) for the sentences in order?**",
  "T – F – T – T",
  [("T – T – T – F", "Karttaki 'Japanese' bilgisini kaçırma."),
   ("F – F – T – T", "23 Nisan'ı Nisan ayında görmeme."),
   ("T – F – F – T", "'pen friend' bilgisini kaçırma.")],
  "Her cümleyi konuşmadaki ya da karttaki ilgili bilgiyle karşılaştır.", "Konuşma: 23 April, pen friend Yuki. Kart: Japan, Japanese, age 11.",
  "Sıra T – F – T – T.",
  g=V.form("PEN FRIEND PROFILE", [("Name", "Yuki Sato"), ("Country", "Japan"), ("Nationality", "Japanese"), ("Age", "11"), ("Visit", "Elif's school · April")], foto="zeynep", renk=V.PEMBE),
  cizim="Yuki'nin mektup arkadaşı profil kartı: ad, ülke Japonya, milliyet, yaş 11, ziyaret.", uyaran="belge", beceri="dinlenen metin + kart ile D/Y")

# 13
T("K10 Hata bulma", "orta", "L1", kt="olumsuz",
  kok="Kerem meets the new school principal at the school gate. One of Kerem's lines is wrong.\n\n**Which of Kerem's lines does <u>NOT</u> fit the conversation?**",
  dogru="III",
  celd=[("I", "Tanışmaya uygun selam; doğru satır."), ("II", "İsim sorusuna uygun cevap."), ("IV", "Sınıf sorusuna uygun cevap.")],
  ilke="Her satırın kendinden önceki soruya cevap olup olmadığına bak.",
  veri="Principal: 'Where are you from?' → (III) 'I'm in the chess club.'", sonuc="III soruya cevap vermiyor.",
  belge=dict(baslik="At the school gate", satirlar=[["Principal", "Hello! I'm Mr. Öztürk, the new principal."], ["Kerem", "(I) Hello, Mr. Öztürk. Nice to meet you."],
                                                    ["Principal", "Nice to meet you too. What's your name?"], ["Kerem", "(II) My name is Kerem."],
                                                    ["Principal", "Where are you from, Kerem?"], ["Kerem", "(III) I'm in the chess club."],
                                                    ["Principal", "Which class are you in?"], ["Kerem", "(IV) I'm in 5/B."]]),
  uyaran="diyalog", beceri="dinleme öncesi tanışma kalıpları")

# 14
T("K2 En uygun", "zor", "L4", uzun=True,
  kok="Your new classmate Tom is from England. In the break, he says: \"I love chess. I play it every day with my dad.\" You are in the school chess club, and the club meets every Wednesday.\n\n**Which reply to Tom fits the situation best?**",
  dogru="That's great! Come and join our chess club. We play every Wednesday after lunch.",
  celd=[("Really? I don't like sports at all, so I never go to the football club.", "Satranç ile ilgisiz; konuşmayı sürdürmez."),
        ("Nice to meet you. I'm from Türkiye, and my best friend is from England too.", "Tanışma kalıbı; Tom'un ilgisine yanıt değil."),
        ("You must be quiet in the library, and you can't use your phone there.", "Kural bildirir; duruma uygun değil.")],
  ilke="Dinlediğin bilgiyi (satranç sevgisi) kendi durumunla (kulüp) birleştirip davet et.",
  veri="Tom satranç seviyor; sen satranç kulübündesin; kulüp Çarşamba.", sonuc="En uygun yanıt kulübe davet eden cümle.",
  uyaran="durum", beceri="dinlediğine göre tepki verme")

# 15
T("K8 Boşluk doldurma", "kolay", "L2",
  "Defne and Kerem are texting in the evening about the new school clubs.\n\n**Which message completes Defne's empty message on the screen?**",
  "I want to join the music club. I play the guitar.",
  [("I want to join the football club. I love sports.", "Kerem'in 'you love music' cevabıyla çelişir."),
   ("I'm from Türkiye. I'm Turkish.", "Kulüp sorusunun cevabı değil."),
   ("The library is next to the canteen.", "Yer bildirir; soruyla ilgisiz.")],
  "Boşluk, önceki soruya cevap vermeli ve sonraki mesajla uyumlu olmalı.",
  "Kerem: 'Which club do you want to join?' Defne: '______' Kerem: 'Oh, you love music! Me too.'", "Müzik kulübü cümlesi uyar.",
  g=sohbet("kerem", "defne", [("sol", "Which club do you want to join this year?"), ("sag", "______"), ("sol", "Oh, you love music! Me too. See you on Monday!")]),
  cizim="Kerem ile Defne'nin mesajlaşma ekranı; Defne'nin mesajı boş.", uyaran="sohbet ekranı", beceri="kulüp konuşmasını tamamlama")

# 16
T("K3 Olumsuz kök", "kolay", "L1", kt="olumsuz",
  kok="The club teacher is going to give a talk about school clubs. Before the talk, the students see four pictures (I–IV) on the screen.\n\n**Which word will the students probably <u>NOT</u> hear in the talk?**",
  dogru="swimming",
  celd=[("guitar", "I. resimde gitar var."), ("chess", "II. resimde satranç var."), ("microscope", "IV. resimde mikroskop var.")],
  ilke="Dinleme öncesi resimlerden konuyu ve sözcükleri tahmin et.", veri="Resimler: gitar, satranç, resim, mikroskop.",
  sonuc="Yüzme resimlerde yok.",
  g=havuz(D + "ING5_T1L_G05.png"), cizim="4 panel kulüp: gitar çalan Ali, satranç oynayan Zeynep ve Emre, resim yapan Elif, mikroskopla bakan Emre.",
  uyaran="resim", beceri="dinleme öncesi tahmin")

# 17
T("K1 Öncüllü", "orta", "L3",
  "On 28 October, the students hear an announcement in the morning.\n<i>Announcer:</i> Good morning, students! Tomorrow is 29 October, Republic Day. Please wear your school uniforms and bring a Turkish flag. The celebration starts at ten o'clock in the school garden.\n\n"
  "I. The celebration is in the school garden.\nII. The students wear their own clothes.\nIII. The celebration is in the morning.\n\n**Which statements about the announcement are correct?**",
  "I and III",
  [("I only", "'ten o'clock' sabah saatini atlama."),
   ("II and III", "'school uniforms' bilgisini kaçırma."),
   ("I, II and III", "Kıyafet bilgisini yanlış anlama.")],
  "Duyurudaki yer, kıyafet ve saat bilgisini ayrı ayrı sına.", "Garden; school uniforms; ten o'clock (morning).", "I ve III doğru.",
  g=saatler([(10, 0)], ["The celebration starts"], W=1600, H=700), cizim="Saat 10.00'u gösteren analog saat (duyuru saati).",
  uyaran="resim", beceri="duyurudan ayrıntı")

# 18
T("K7 Sıralama", "orta", "L2",
  "Hans is a new student. Ali writes down their first conversation, but the lines are mixed up.\nI. Nice to meet you, Hans. Where are you from?\nII. Hi! I'm Hans. I'm new here.\nIII. I'm from Germany. And you?\nIV. I'm from Türkiye. Welcome to our school!\n\n**Which is the correct order of the conversation lines?**",
  "II – I – III – IV",
  [("I – II – III – IV", "Tanışmadan önce 'Nice to meet you' deme."),
   ("II – III – I – IV", "Soru sorulmadan ülke söyleme."),
   ("II – I – IV – III", "'And you?' sorusunu cevaptan sonra koyma.")],
  "Selam → tanışma ve soru → cevap ve karşı soru → cevap sırası izlenir.", "Satır II tanışmayı başlatır; III 'And you?' ile biter.",
  "Sıra II – I – III – IV.", uyaran="diyalog", beceri="diyalog sırası")

# 19
T("K13 Görüş değerlendirme", "zor", "L3", kt="görüş",
  kok="Elif is in the school library after lessons.\n<i>Elif:</i> Excuse me, I'm looking for a book about countries.\n<i>Librarian:</i> Books about countries are on that shelf, next to the window.\n"
  "Four students commented.\n<i>Ali:</i> Elif wants a book about countries.\n<i>Can:</i> The librarian is showing the shelf.\n<i>Ece:</i> Elif is borrowing a book about animals.\n<i>Emre:</i> They are in the school canteen.\n\n**According to the conversation and the picture, whose comments are correct?**",
  dogru="Ali and Can",
  celd=[("Ali and Ece", "Kitabın konusunu karıştırma."), ("Can and Emre", "Yeri kantin sanma."), ("Ali, Can and Ece", "Ece'nin yorumunu sınamama.")],
  ilke="Her yorumu konuşmayla ve resimle karşılaştır.", veri="Elif ülkeler hakkında kitap istiyor; görevli rafı gösteriyor; yer kütüphane.",
  sonuc="Ali ve Can doğru.",
  g=havuz(D + "ING5_T1L_G14.png", [balon(*B2[0], "Excuse me, I'm looking for a book about countries."), balon(*B2[1], "Books about countries are on that shelf, next to the window.")]),
  cizim="Kütüphanede Elif ve rafı gösteren görevli; iki balon.", uyaran="resim", beceri="dinlenen diyalogu yorumlama")

# 20
T("K6 Eşleştirme", "zor", "L4",
  "Four students answer a question on the school radio: \"Where do you like spending time at school?\"\n1. \"I love reading stories, so I go there every break.\"\n2. \"I like experiments. Science is my favourite lesson.\"\n3. \"I play football with my friends there after lunch.\"\n4. \"I'm always hungry at break time!\"\n"
  "a) the canteen  b) the library  c) the sports field  d) the lab\n\n**Which option matches the students with the places?**",
  "1 – b, 2 – d, 3 – c, 4 – a",
  [("1 – b, 2 – a, 3 – c, 4 – d", "Laboratuvar ile kantini karıştırma."),
   ("1 – c, 2 – d, 3 – b, 4 – a", "Kütüphane ile spor sahasını ters eşleme."),
   ("1 – d, 2 – b, 3 – c, 4 – a", "'reading' ve 'experiments' ipuçlarını ters eşleme.")],
  "Her konuşmadaki ipucu sözcüğü (reading, experiments, football, hungry) yerle eşle.",
  "reading → library, experiments → lab, football → sports field, hungry → canteen.", "1–b, 2–d, 3–c, 4–a.",
  uyaran="metin", beceri="dinlediğini yorumlayıp ilişkilendirme")

# ---------------- OYSS
O("kolay", "L2",
  "Two students talk about their favourite places at school. A new student looks for these places on the school map.\n<i>Ali:</i> I play football here after lunch.\n<i>Zeynep:</i> I read books here. I must be quiet.",
  [("Find Ali's place on the school map. Write its letter and its name.", "D – the sports field", 2, None),
   ("Find Zeynep's place on the school map. Write its letter and its name.", "A – the library", 2, None),
   ("Write one rule for the library.", "You must be quiet. / You can't eat or drink. / Don't use your phone. (Kurala uygun cümle 2, dil 1 puan.)", 3,
    "Kural doğru ama cümle eksik/hatalı ise 1 puan.")],
  "Konuşmacının ipucu sözcüğü (football, read) yeri belirler; kütüphane kuralı yazılır.",
  g=V.kat_plani([("A", "kitap_yigini"), ("B", "sandvic"), ("C", "mikroskop"), ("D", "futbol_topu"), ("E", "gitar"), ("F", "boya_paleti"), ("G", "bilgisayar"), ("H", "saksi_bitki")], baslik="School Map"),
  cizim="Okul haritası: A–H harfli 8 alan, her alanda yerin eşyası; yer adı yazmaz.", uyaran="resim", beceri="dinlenen ipucundan yer adı")
O("orta", "L3",
  "The principal makes an announcement in the morning. Then she puts the programme on the notice board.\n<i>Principal:</i> Hello, students! On 23 April, we have a big celebration for National Sovereignty and Children's Day. Please bring a flag. Children from Japan and Germany are coming to our school!",
  [("Write the date of the celebration.", "23 April", 2, None),
   ("Write the place and time of the start of the celebration. Use the programme.", "In the school hall, at nine o'clock.", 4, None),
   ("Write the names of two countries in the announcement.", "Japan and Germany", 4, None)],
  "Duyurudan tarih ve ülke, programdan yer ve saat bilgisi bulunur.", uyaran="duyuru", beceri="duyurudan ayrıntı",
  g=V.pano("23 APRIL · OUR PROGRAMME", [(None, "9:00 · Welcome · school hall"), (None, "10:00 · Songs and poems · school hall"), (None, "11:00 · Folk dances · school garden"), (None, "12:00 · Lunch with our guests · canteen")], renk=V.KIRMIZI, punto=46),
  cizim="Panoda 23 Nisan programı: saat, etkinlik, yer (dört satır).")
O("orta", "L1",
  "Before a talk about school clubs, the students check the weekly club timetable on the school website.",
  [("Write the club on Wednesday.", "the chess club", 2, None),
   ("Write the free day in the timetable.", "Tuesday", 2, None),
   ("Write two words you can hear in the talk.", "guitar, chess, paint, football, music, art … (her doğru sözcük 2 puan)", 4, None)],
  "Dinleme öncesi programdan bilgi ve tahmin edilecek sözcükler.",
  g=V.tablo(["Day", "Club", "Room", "Time"], [["Monday", "ikon:gitar", "Music room", "3:30"], ["Tuesday", "—", "—", "—"], ["Wednesday", "ikon:satranc", "Room 12", "3:30"],
                                              ["Thursday", "ikon:boya_paleti", "Art room", "3:30"], ["Friday", "ikon:futbol_topu", "Sports field", "4:00"]], baslik="Club Timetable", renk=V.YESIL, punto=40),
  cizim="Haftalık kulüp çizelgesi: gün, kulüp resmi, oda, saat; Salı boş.", uyaran="tablo", beceri="dinleme öncesi hazırlık")
O("zor", "L4",
  "Can introduces himself at the science club meeting.\n<i>Can:</i> Hi, I'm Can. I'm in 5/A. I'm from Türkiye. My favourite place at school is the lab because I love experiments. I'm in the science club. It meets on Thursdays.",
  [("Write Can's class and his favourite place at school.", "He is in 5/A. His favourite place is the lab.", 4, "Yalnız biri doğru ise 2 puan."),
   ("Why does Can like the lab? Write one sentence.", "Because he loves experiments.", 2, None),
   ("Now write about yourself: your favourite place at school and your club (2–3 sentences).",
    "My favourite place is the library. I love reading. I'm in the chess club. (Yer 2 + kulüp 2 + dil 2 puan.)", 6,
    "İçerik var, dil hatalı ise 3 puan.")],
  "Dinlenen modeli kendi okul hayatına uyarlayarak yazma.", uyaran="dinleme metni", beceri="dinlediğini kendine uyarlama")
O("zor", "L4",
  "At a parents' meeting, the head of Cumhuriyet Secondary School talks about the clubs and shows a chart of the club members.",
  [("Which club has the most members? Write it.", "the chess club (14)", 2, None),
   ("Which club has the fewest members? Write it.", "the art club (7)", 2, None),
   ("Which club do you want to join? Write one sentence and give a reason.", "I want to join the music club because I love playing the guitar. (Kulüp 2 + gerekçe 2 puan.)", 4,
    "Gerekçesiz cevap 2 puan.")],
  "Grafikten en çok/en az, ardından kişisel tercih.", uyaran="grafik", beceri="grafik yorumu ve kişisel görüş",
  g=V.grafik(["Music", "Chess", "Art", "Science"], [9, 14, 7, 11], 16, 2, baslik="Cumhuriyet Secondary School · Club Members", ikonlar=["gitar", "satranc", "boya_paleti", "mikroskop"], eksen="members"),
  cizim="Kulüp üyeleri sütun grafiği: müzik 9, satranç 14, resim 7, bilim 11.")

# Kısmi puan ölçütleri (her alt maddenin kendi cevabına göre)
_KISMI = {(1, 3): "Kütüphane kuralı doğru ama cümle eksik/hatalı (ör. 'phone no', 'quiet'): 1 puan.", (2, 2): "Programdan yalnız yeri (school hall) ya da yalnız saati (nine o'clock) yazar: 2 puan.", (2, 3): "Japan ya da Germany'den yalnız birini yazar: 2 puan.", (3, 3): "Programdan çıkarılabilen tek bir uygun sözcük yazar (ör. yalnız 'chess'): 2 puan.", (4, 1): 'Yalnız sınıfı (5/A) ya da yalnız favori yeri (the lab) yazar: 2 puan.', (4, 3): "Favori yer ve kulübü yazar ama cümle yapısı hatalı (ör. 'My favourite place library'): 3 puan; yalnız biri doğru cümleyle: 2 puan."}
for (_i, _j), _k in _KISMI.items():
    _p = O_LIST[_i - 1]["parts"][_j - 1]
    O_LIST[_i - 1]["parts"][_j - 1] = (_p[0], _p[1], _p[2], _k)
