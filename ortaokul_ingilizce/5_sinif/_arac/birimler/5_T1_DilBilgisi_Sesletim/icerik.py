# 5. sınıf · Theme 1 School Life · Dil bilgisi ve sesletim (G1, P1) · 20 test + 5 OYSS
D = "ENG.5.1_DilBilgisi_Sesletim/"
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]

T("K5 Çok sütunlu", "orta", "G1",
  "Ms. Aydın makes a 'likes' table for her new class. Happy faces show what Ali, Zeynep, Emre and Elif (rows from top to bottom) like; sad faces show what they don't like. The columns are reading, playing football, playing the guitar and painting.\n\n**According to Ms. Aydın's table, which answers to the questions are correct?**",
  ["Yes, he does.", "No, she doesn't."],
  [(["No, he doesn't.", "No, she doesn't."], "Ali'nin okuma sütunundaki mutlu yüzü kaçırma."),
   (["Yes, he does.", "Yes, she does."], "Elif'in futbol hücresini yanlış okuma."),
   (["Yes, he is.", "No, she isn't."], "'Do' sorusuna 'be' ile cevap verme.")],
  "'Does he/she like …ing?' sorusu 'Yes, he does / No, she doesn't' ile cevaplanır; cevabı tablo belirler.",
  "Ali: okuma mutlu · Elif: futbol üzgün.", "Ali: Yes, he does. Elif: No, she doesn't.",
  g=havuz(D + "ING5_T1G_G01.png"), sutun=["Does Ali like reading?", "Does Elif like playing football?"],
  cizim="Beğeni tablosu: 4 öğrenci × 4 etkinlik, mutlu/üzgün yüzler.", uyaran="tablo", beceri="like + -ing, kısa cevap")

T("K1 Öncüllü", "orta", "G1",
  "The school puts a sign in four places (I–IV). A new student writes three sentences about the signs.\n\nI. You can't use your phone in the library.\nII. You can eat sandwiches in the lab.\nIII. You can't play football in the classroom.\n\n**Which of the student's sentences describe the signs correctly?**",
  "I and III",
  [("I only", "Sınıftaki top yasağını kaçırma."), ("II and III", "Laboratuvardaki sandviç yasağını izin sanma."), ("I, II and III", "Yasak işaretini 'can' ile ifade etme.")],
  "Yasak işareti 'can't', izin 'can' ile anlatılır.", "I kütüphane/telefon ✗, II laboratuvar/sandviç ✗, III sınıf/top ✗, IV bahçe/kamera ✗.", "I ve III doğru.",
  g=havuz(D + "ING5_T1G_G02.png", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel: yer + yasak işareti.", uyaran="resim", beceri="can / can't kuralları")

T("K7 Sıralama", "kolay", "G1",
  "Mr. Kaya gives three instructions at the start of the lesson, and a student follows them in pictures I–III.\na) Open your book.\nb) Sit down, please.\nc) Write in your notebook.\n\n**Which order of Mr. Kaya's instructions matches pictures I, II and III?**",
  "b – a – c",
  [("a – b – c", "Önce oturmayı atlama."), ("b – c – a", "Yazma ile kitap açmayı karıştırma."), ("c – a – b", "Panel sırasını ters okuma.")],
  "Her emir cümlesini resimdeki hareketle eşle.", "I oturuyor, II kitabı açıyor, III yazıyor.", "b – a – c.",
  g=havuz(D + "ING5_T1G_G03.png", [bant(3, 1, 0.14, ["I", "II", "III"])]), cizim="3 panel: oturma, kitap açma, yazma.", uyaran="resim", beceri="emir cümleleri")

T("K6 Eşleştirme", "orta", "G1",
  "Defne is making a pronoun poster for her English class. Each picture (I–IV) needs a pronoun. In picture IV, the teacher is talking about the children.\n\n**Which option gives the correct pronouns for Defne's poster?**",
  "I – She, II – He, III – They, IV – They",
  [("I – He, II – She, III – They, IV – They", "Kız ve erkek zamirini karıştırma."), ("I – She, II – He, III – They, IV – We", "Öğretmen öğrencilerden söz ediyor; kendisi dahil değil, 'we' olmaz."),
   ("I – She, II – It, III – They, IV – We", "İnsan için 'it' kullanma.")],
  "Tek kız → she, tek erkek → he, başkaları → they; konuşan gruba dahil değilse 'we' kullanılmaz.", "I Elif, II Ali, III Zeynep ve Emre, IV öğretmen kendi öğrencilerini tanıtıyor ('___ are my students').", "She – He – They – They.",
  g=havuz(D + "ING5_T1G_G04.png", [bant(4, 1, 0.14, ["I", "II", "III", "IV (teacher): \"___ are my students.\""])]), cizim="4 panel: kız, erkek, iki çocuk, öğretmen ve öğrenciler.", uyaran="resim", beceri="kişi zamirleri")

T("K10 Hata bulma", "orta", "G1", kt="olumsuz",
  kok="Zeynep writes a sentence under each picture on her vocabulary cards.\n(I) It is a book.\n(II) It is an apple.\n(III) It is a ice cream.\n(IV) It is a globe.\n\n**Which of Zeynep's sentences is <u>NOT</u> correct?**",
  dogru="III",
  celd=[("I", "Sessiz harf → a book doğru."), ("II", "Sesli harf → an apple doğru."), ("IV", "Sessiz harf → a globe doğru.")],
  ilke="Sesli harfle başlayan sözcükten önce 'an', sessizden önce 'a' gelir.", veri="ice cream sesli harfle başlar.", sonuc="'an ice cream' olmalı.",
  g=ikon_satiri(["kitap_acik", "elma", "dondurma_koni", "kure"], ["I", "II", "III", "IV"]), cizim="Kökteki sırayla dört nesne kartı (kitap, elma, dondurma, küre) ve altlarında I–IV.", uyaran="resim", beceri="a / an")

T("K2 En uygun", "kolay", "G1",
  "Four students are thinking about their favourite lessons. From left to right, they are Ali, Zeynep, Emre and Elif.\n<i>Teacher:</i> What is your favourite lesson, Zeynep?\n\n**According to the thought bubbles, what does Zeynep say?**",
  "My favourite lesson is Science.",
  [("My favourite lesson is Music.", "Elif'in düşünce balonu (gitar)."), ("I'm from Türkiye.", "Soruyla ilgisiz."), ("Yes, I do.", "Wh- sorusuna evet/hayır cevabı.")],
  "Wh- sorusu tam bilgiyle cevaplanır; bilgiyi düşünce balonu verir.", "Soldan: Ali kitap, Zeynep mikroskop, Emre küre, Elif gitar.", "Science.",
  g=havuz(D + "ING5_T1G_G06.png"), cizim="4 öğrenci; düşünce balonlarında kitap, mikroskop, küre, gitar.", uyaran="resim", beceri="What is your favourite …?")

T("K8 Boşluk doldurma", "kolay", "G1",
  "It is Zeynep's first day in an international summer school. The teacher points at the globe and asks her a question.\n\n**Which question completes the teacher's speech bubble?**",
  "Where are you from?",
  [("How old are you?", "Cevap ülke bildiriyor."), ("What's your name?", "Cevap ad değil."), ("Are you a teacher?", "Cevapla uyumsuz.")],
  "Cevaptaki 'I'm from …' kalıbı 'Where are you from?' sorusunu gerektirir.", "Zeynep: 'I'm from Türkiye. I'm Turkish.'", "Where are you from?",
  g=havuz(D + "ING5_T1G_G08.png", [balon(0.02, 0.02, 0.3, 0.16, "Zeynep, ______"), balon(0.6, 0.02, 0.36, 0.18, "I'm from Türkiye. I'm Turkish.")]),
  cizim="Sınıfta küre; öğretmen gösteriyor; iki balon.", uyaran="resim", beceri="Where are you from?")

T("K3 Olumsuz kök", "zor", "G1", kt="olumsuz",
  kok="Can and Ece play 'Find the differences' with two photos of their classroom (left and right). There are three differences.\n\n**Which sentence about the RIGHT photo is <u>NOT</u> correct?**",
  dogru="There is a globe on the desk.",
  celd=[("There is a clock on the wall.", "Sağ resimde saat var (sağda)."), ("There is a bag on the desk.", "Sağ resimde çanta masada."), ("There is a desk in the classroom.", "Sağ resimde masa var.")],
  ilke="'There is' cümlesini resimde nesneyi arayarak sına.", veri="Sağ resim: küre yok; saat sağda; çanta masada.", sonuc="Küre cümlesi yanlış.",
  g=havuz(D + "ING5_T1G_G09.png"), cizim="Farkı bul: iki sınıf resmi.", uyaran="resim", beceri="There is / are")

T("Görsel seçenek", "kolay", "G1",
  "Can wants to find a friend for the music club. He asks Ali in the corridor.\n<i>Can:</i> Do you like playing the guitar, Ali?\n<i>Ali:</i> Yes, I do. I play it every day.\n\n**Which picture shows Ali after school?**",
  "III",
  [("I", "Kitap okuyan Zeynep."), ("II", "Futbol oynayan Emre."), ("IV", "Resim yapan Elif.")],
  "Cevaptaki etkinliği resimde bul.", "I okuma, II futbol, III gitar, IV resim.", "III.",
  g=havuz(D + "ING5_T1G_G10.png", [bant(4, 1, 0.14, ["I", "II", "III", "IV"])]), cizim="4 panel etkinlik.", uyaran="resim", beceri="like + -ing")

T("K6 Eşleştirme (sesletim)", "orta", "P1",
  "Ms. Aydın puts four pictures with similar-sounding names on the board.\nI. top left  II. top right  III. bottom left  IV. bottom right\n\n**Which option matches the words with Ms. Aydın's pictures?**",
  "I – sheep, II – ship, III – tree, IV – three",
  [("I – ship, II – sheep, III – tree, IV – three", "/iː/ ile /ɪ/ sesini karıştırma."), ("I – sheep, II – ship, III – three, IV – tree", "/t/ ile /θ/ sesini karıştırma."),
   ("I – ship, II – sheep, III – three, IV – tree", "İki ses çiftini de karıştırma.")],
  "Uzun /iː/ (sheep) – kısa /ɪ/ (ship); /t/ (tree) – /θ/ (three).", "I koyun, II gemi, III ağaç, IV üç elma.", "sheep, ship, tree, three.",
  g=havuz(D + "ING5_T1G_G11.png"), cizim="Sesletim çiftleri: koyun, gemi, ağaç, üç elma.", uyaran="resim", beceri="benzer sesler")

T("K1 Öncüllü (sesletim)", "zor", "P1",
  "Ali and Elif practise a short dialogue for the club fair. The arrows in their speech bubbles show the intonation: ↗ rising, ↘ falling.\n\nI. Ali's sentence is a question, so his voice goes up.\nII. Elif's sentence is an answer, so her voice goes down.\nIII. Both speakers use rising intonation.\n\n**Which statements about the intonation arrows are correct?**",
  "I and II",
  [("I only", "Cevaptaki alçalan oku kaçırma."), ("II and III", "Ok yönlerini karıştırma."), ("III only", "Soru ve cevap tonlamasını ayırmama.")],
  "Evet/hayır sorusunda ses yükselir, düz cümlede alçalır.", "Ali: 'Are you in the chess club?' ↗; Elif: 'Yes, I am.' ↘", "I ve II.",
  g=havuz(D + "ING5_T1G_G12.png", [balon(*B2[0], "Are you in the chess club?"), balon(*B2[1], "Yes, I am.")]), cizim="İki öğrenci, balonlar ve yükselen/alçalan oklar.", uyaran="resim", beceri="tonlama")

T("K2 En uygun (grafik)", "orta", "G1", grafik=True,
  kok="The students in 5/B vote for their favourite lessons: Turkish, Science, Social Studies and Music. Their class president shows the results on a pie chart.\n\n**Which sentence is true according to the pie chart?**",
  dogru="Turkish is the most popular lesson in 5/B.",
  celd=[("Social Studies is the most popular lesson in 5/B.", "En küçük dilimi en büyük sanma."), ("Music is more popular than Science.", "%25 = %25; eşit."), ("Science is the least popular lesson.", "En az sevilen Sosyal Bilgiler (%20).")],
  ilke="Dilim yüzdelerini karşılaştır.", veri="Türkçe %30, Fen %25, Sosyal %20, Müzik %25.", sonuc="Türkçe en çok sevilen.",
  g=pasta([30, 25, 20, 25], ["kitap_acik", "mikroskop", "kure", "gitar"]), cizim="Daire grafiği: Türkçe 30, Fen 25, Sosyal 20, Müzik 25.", uyaran="grafik", beceri="favourite + karşılaştırma")

T("K2 En uygun", "orta", "G1",
  "The lesson starts, and the students are sitting at their desks. The teacher is pointing at the board.\n\n**Which instruction completes the teacher's speech bubble?**",
  "Look at the board, please.",
  [("Open the window, please.", "Öğretmen pencereyi göstermiyor."), ("Don't look at the board.", "Gösterdiği şeyle çelişir."), ("Go to the canteen, please.", "Sınıf durumuyla ilgisiz.")],
  "Emir cümlesi durumla uyumlu olmalı.", "Öğretmen tahtayı gösteriyor; öğrenciler oturuyor.", "Look at the board.",
  g=havuz(D + "ING5_T1G_G15.png", [balon(0.28, 0.03, 0.38, 0.18, "Students, ______")]), cizim="Sınıfta tahtayı gösteren öğretmen ve oturan öğrenciler.", uyaran="resim", beceri="emir cümleleri")

T("K9 D/Y dizisi", "orta", "G1",
  "Kerem writes four sentences about his new classmate Ece for the class newspaper.\n1. Ece are from Türkiye.\n2. She is in 5/C.\n3. Her brother am in 7/A.\n4. They are good students.\n\n**Which option shows Kerem's grammatically Correct (C) and Wrong (W) sentences in order?**",
  "W – C – W – C",
  [("C – C – W – C", "'Ece are' hatasını görmeme."), ("W – C – C – C", "'Her brother am' hatasını görmeme."), ("W – W – W – C", "'She is' doğrusunu yanlış sanma.")],
  "Tekil özne → is, çoğul özne → are.", "1 'Ece is' olmalı; 3 'Her brother is' olmalı.", "W – C – W – C.",
  uyaran="metin", beceri="to be uyumu")

T("K8 Boşluk doldurma", "zor", "G1",
  "Kerem is a new student. In the evening, he sends messages to his classmate Yusuf, but two question words are missing in his messages.\n\n**Which option completes Kerem's messages on the phone screen?**",
  "Where – Who",
  [("What – Who", "Yer için 'where' gerekir."), ("Where – What", "Kişi için 'who' gerekir."), ("Who – Where", "Soru sözcüklerini ters koyma.")],
  "Cevaplar soru sözcüğünü belirler: yer → where, kişi → who.", "Yusuf: 'It's on the first floor, next to the library.' (yer); 'Mr. Demir. He teaches English.' (kişi).", "Where – Who.",
  g=V.telefon_sohbet("Yusuf", [("Kerem", "Hi Yusuf! ______ is the chess club room?", "19:02", "sag"), ("Yusuf", "It's on the first floor, next to the library.", "19:03", "sol"),
                               ("Kerem", "Thanks! ______ is the club teacher?", "19:04", "sag"), ("Yusuf", "Mr. Demir. He teaches English, too.", "19:05", "sol")], kisi="yusuf"),
  cizim="Kerem ile Yusuf'un telefon mesajlaşması; Kerem'in iki sorusunda soru sözcüğü boş.", uyaran="sohbet ekranı", beceri="wh- soruları")

T("K13 Görüş değerlendirme", "zor", "G1", kt="görüş",
  kok="Four students write school rules for the class poster. Each student writes one rule next to his or her photo.\n\n**Whose rules on the poster are grammatically correct?**",
  dogru="Ece and Yusuf",
  celd=[("Ece, Kerem and Yusuf", "'can't uses' hatasını görmeme."), ("Yusuf and Ayşe", "Olumsuz emirde 'Don't' gerekir."), ("Kerem and Ayşe", "Hatalı iki cümleyi doğru sanma.")],
  ilke="Olumsuz emir 'Don't + fiil'; 'can't' + yalın fiil.", veri="Ece: Don't run in the corridor. Kerem: You can't uses your phone in class. Yusuf: Please be quiet in the library. Ayşe: Not eat in the lab.", sonuc="Ece ve Yusuf doğru.",
  g=V.pano("OUR CLASS RULES · 5/A", [("ece_on_duz", "Ece: Don't run in the corridor."), ("kerem_on_duz", "Kerem: You can't uses your phone in class."),
                                    ("yusuf_on_duz", "Yusuf: Please be quiet in the library."), ("ayse_on_duz", "Ayşe: Not eat in the lab.")], renk=V.YESIL, punto=44),
  cizim="Sınıf kuralları panosu: dört öğrencinin portresi ve yazdığı kural.", uyaran="resim", beceri="emir ve can't yapıları")

T("K2 En uygun", "zor", "G1", uzun=True,
  kok="A new student, Mia, is talking to you in the canteen on her first day.\n<i>Mia:</i> Hi! I'm Mia. I'm from England. I'm in 5/B.\n\n**Which reply to Mia uses the correct grammar and fits the situation?**",
  dogru="Nice to meet you, Mia! I'm Can. I'm from Türkiye, and I'm in 5/B too.",
  celd=[("Nice to meet you, Mia! I is Can. I am from Türkiye, and I in 5/B too.", "'I is' ve 'I in' hataları."),
        ("Nice to meet you, Mia! My name are Can, and we is in the same class.", "'name are', 'we is' hataları."),
        ("Nice to meet you, Mia! He's Can. He's from Türkiye, and he's in 5/B too.", "Kendini tanıtırken 'he' kullanma.")],
  ilke="Kendini tanıtmada 'I am / I'm' ve doğru özne-fiil uyumu.", veri="Mia kendini tanıtıyor.", sonuc="İlk seçenek doğru ve uygun.", uyaran="durum", beceri="to be ile tanışma")

T("Tip3k Karar", "orta", "G1",
  "At break time, Defne wants to eat her sandwich and play with her ball. She checks the school rules table (green circle = can, red line = can't).\n\n**According to the rules table, where can Defne do both?**",
  "in the school garden",
  [("in the library", "Kütüphanede ikisi de yasak."), ("in the lab", "Laboratuvarda sandviç yasak."), ("in the classroom", "Tabloda yok.")],
  "İki etkinliğin de ✓ olduğu satırı bul.", "Kurallar tablosu.", "Okul bahçesi.",
  g=sahne(dict(ham=[lambda W, H: "".join((K.izin_isareti if v else K.yasak_isareti)(W * (0.4 + c * 0.2), H * (0.3 + r * 0.25), H * 0.09, a)
                   for r, row in enumerate([[0, 0, 0], [0, 0, 0], [0, 1, 1]]) for c, (v, a) in enumerate(zip(row, ["akilli_telefon", "sandvic", "futbol_topu"])))]),
          [kutu(0.02, 0.24 + r * 0.25, 0.26, 0.12, t, kalin=True, maks=44) for r, t in enumerate(["library", "lab", "school garden"])]),
  cizim="Kural tablosu: kütüphane, laboratuvar, bahçe × telefon, sandviç, top.", uyaran="tablo", beceri="can / can't")

T("K7 Sıralama", "orta", "G1",
  "Emre wants to ask his new friend a question, but the words on his cards are mixed up.\nI. your  II. is  III. club  IV. What  V. favourite\n\n**In which order should Emre put his cards to make a question?**",
  "IV – II – I – V – III",
  [("IV – I – II – V – III", "'is' yardımcı fiilini yanlış yere koyma."), ("II – IV – I – V – III", "Soru sözcüğünü başa almama."), ("IV – II – V – I – III", "Sıfatı iyelikten önce koyma.")],
  "Wh- + is + your + favourite + isim.", "What is your favourite club?", "IV – II – I – V – III.",
  uyaran="metin", beceri="soru kurma")

T("K3 Olumsuz kök", "kolay", "P1", kt="olumsuz",
  kok="Yusuf reads four words aloud in the pronunciation club. In three of them, the letters \"th\" sound the same as in \"three\".\n\n**Which word that Yusuf reads does <u>NOT</u> have the same \"th\" sound?**",
  dogru="mother",
  celd=[("thank", "/θ/ sesi, 'three' ile aynı."), ("Thursday", "/θ/ sesi."), ("think", "/θ/ sesi.")],
  ilke="'th' iki sesle okunur: /θ/ (three) ve /ð/ (mother).", veri="mother /ð/.", sonuc="mother farklı.",
  uyaran="metin", beceri="th sesleri")

# ---------------- OYSS
O("kolay", "G1", "The chess club teacher asks three new members about their hobbies and fills in a table (✓ = likes, ✗ = doesn't like).",
  [("Answer: Does Defne like playing chess?", "Yes, she does.", 2, None), ("Answer: Does Kerem like riding a bike?", "No, he doesn't.", 2, None),
   ("Write one sentence about yourself. Use \"I like … -ing\".", "I like playing chess. (Uygun cümle 3 puan.)", 3, "-ing eksikse 1 puan.")],
  "Tablodan kısa cevap ve like + -ing.",
  g=V.tablo(["Name", "chess", "football", "painting", "bike"], [["Can", "✗", "✓", "✓", "✓"], ["Defne", "✓", "✗", "✓", "✗"], ["Kerem", "✓", "✓", "✗", "✗"]],
            ikon_baslik=[None, "satranc", "futbol_topu", "boya_paleti", "bisiklet"], satir_ikon=["can", "defne", "kerem"], baslik="Chess Club · New Members", renk=V.TURUNCU, punto=44),
  cizim="Hobi tablosu: Can, Defne, Kerem × satranç, futbol, resim, bisiklet (✓/✗).", uyaran="tablo", beceri="like + -ing")
O("orta", "G1", "There is a rules table at the school entrance. It shows what students can (✓) and can't (✗) do in four places.",
  [("Write a rule for the library and a rule for the canteen. Use \"You can't …\".", "You can't use your phone / eat in the library. You can't play football / play music in the canteen.", 4, "Biri doğru ise 2 puan."),
   ("Write one thing you can do in the music room.", "You can play the guitar / music in the music room.", 2, None)],
  "Tablodan can / can't kuralı yazma.",
  g=V.tablo(["Place", "phone", "food", "ball", "music"], [["Library", "✗", "✗", "✗", "✗"], ["Canteen", "✓", "✓", "✗", "✗"], ["Garden", "✓", "✓", "✓", "✓"], ["Music room", "✗", "✗", "✗", "✓"]],
            ikon_baslik=[None, "akilli_telefon", "sandvic", "futbol_topu", "gitar"], baslik="School Rules", renk=V.KIRMIZI, punto=42),
  cizim="Kural tablosu: kütüphane, kantin, bahçe, müzik odası × telefon, yiyecek, top, müzik (✓/✗).", uyaran="tablo", beceri="can / can't")
O("orta", "G1", "Elif labels the pictures in her picture dictionary. She needs \"a\" or \"an\" before each name.",
  [("Write the top row: apple, plane, book.", "an apple, a plane, a book", 3, "İki doğru ise 2, bir doğru ise 1 puan."),
   ("Write the bottom row: clock, globe, ice cream.", "a clock, a globe, an ice cream", 3, "İki doğru ise 2, bir doğru ise 1 puan.")],
  "a / an kuralı.", g=havuz(D + "ING5_T1G_G05.png"), cizim="a/an ızgarası.", uyaran="resim", beceri="a / an")
O("zor", "G1", "Yusuf answers a reporter from the school newspaper. Only his answers are in the newspaper.",
  [("Question 1 → \"I'm from Türkiye.\"", "Where are you from?", 2, None), ("Question 2 → \"My favourite lesson is Music.\"", "What is your favourite lesson?", 2, None),
   ("Question 3 → \"Yes, I do. I love chess.\"", "Do you like (playing) chess?", 3, "Anlam doğru, dil hatalı ise 1 puan.")],
  "Cevaptan soru kurma.", uyaran="metin", beceri="soru kurma")
O("zor", "P1", "In the pronunciation corner, Ms. Aydın puts four cards (1–4) on the wall. The names of cards 1–2 and 3–4 sound similar.",
  [("Write the names of cards 1 and 2. They have the /iː/ and /ɪ/ sounds.", "sheep, ship", 2, None),
   ("Write the names of cards 3 and 4. They have the /t/ and /θ/ sounds.", "tree, three", 2, None),
   ("Write one more word with the \"th\" sound in \"three\".", "thank / Thursday / think / thirty …", 2, None)],
  "Benzer sesli sözcükler.",
  g=V.kartlar([dict(baslik="1", ikon="koyun"), dict(baslik="2", ikon="gemi"), dict(baslik="3", ikon="sonbahar_agaci"), dict(baslik="4", ikon="elma", satirlar=["× 3"])], punto=56),
  cizim="Sesletim kartları: koyun, gemi, ağaç, üç elma (×3).", uyaran="resim", beceri="sesletim")

# Kısmi puan ölçütleri (her alt maddenin kendi cevabına göre)
_KISMI = {(1, 3): "'I like play chess' gibi -ing eki eksik ama etkinlik doğru: 1 puan.", (2, 1): "Kütüphane ya da laboratuvar kuralından yalnız biri doğru (ör. yalnız 'You can't use your phone in the library'): 2 puan.", (3, 1): "'an apple, a plane, a book' sözcüklerinden ikisinde a/an doğru: 2 puan; birinde doğru: 1 puan.", (3, 2): "'a clock, a globe, an ice cream' sözcüklerinden ikisinde a/an doğru: 2 puan; birinde doğru: 1 puan.", (4, 3): "'Do you like chess?' anlamı var ama yapı hatalı (ör. 'You like chess?' ya da 'Are you like chess?'): 1 puan."}
for (_i, _j), _k in _KISMI.items():
    _p = O_LIST[_i - 1]["parts"][_j - 1]
    O_LIST[_i - 1]["parts"][_j - 1] = (_p[0], _p[1], _p[2], _k)
