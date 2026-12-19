# 5. sınıf · Theme 4 Family Life · Konuşma (S1–S6) · 20 test + 5 OYSS
exec(open("/home/user/ing5/birimler/_t4ortak.py", encoding="utf-8").read())

# 1
T("K2 En uygun", "kolay", "S1",
  "Your class is going to interview a classmate about his family's routines. You prepare a question.\n\n**Which question is the best for the interview?**",
  "What time does your father go to work?",
  [("What is your favourite colour?", "Aile rutiniyle ilgisiz."), ("Where is the school library?", "Konu dışı."), ("Can you swim in the sea?", "Rutin değil, yetenek sorusu.")],
  "Konuşmaya hazırlıkta konuya uygun soru seçilir.", "Konu: aile rutinleri.", "Babanın işe gitme saati sorusu uygundur.",
  g=iki_balon(dict(bg="ap_sinif", kisiler=[("ece", "yan_duz", 0.3, 0.56), ("kerem", "yan_duz", 0.68, 0.56, True)]), "?", "Let's start the interview!"),
  cizim="Sınıfta röportaj yapan Ece ve Kerem; Ece'nin balonunda soru işareti.", uyaran="resim", beceri="konuşmaya hazırlık")

# 2
T("K8 Boşluk doldurma", "kolay", "S2",
  "Look at the model dialogue and complete Emre's answer in the same way.\n<i>Model:</i> A: Who is this? B: This is my aunt. She is a dentist.\n\n**Which of the following completes Emre's answer?**",
  "This is my uncle. He is a pilot.",
  [("This is my uncle. She is a pilot.", "Zamir uyumsuz (uncle → he)."), ("He is my uncle. This is a pilot.", "Model kalıbını bozma."), ("This my uncle. He pilot.", "Fiil (is) eksik.")],
  "Modelin kalıbını (This is my … . He/She is a … .) yeni bilgiye uyarla.", "Elif: 'Who is this?' Fotoğrafta pilot kıyafetli amca.", "This is my uncle. He is a pilot.",
  g=iki_balon(dict(bg="ap_salon", kisiler=[("elif", "yan_duz", 0.25, 0.56), ("emre", "yan_gosteren", 0.6, 0.56, True)]),
              "Who is this in the photo?", "______", kx1=0.25, kx2=0.6),
  cizim="Salonda duvardaki fotoğrafı gösteren Emre ve soran Elif.", uyaran="resim", beceri="modeli kullanma")

# 3
T("K1 Öncüllü", "orta", "S3",
  "Defne is going to talk about her grandmother. She has some notes.\n<i>Notes:</i> lives in Konya – 68 years old – makes bread – walks every morning\n\nI. My grandmother lives in Konya.\nII. She is sixty-eight years old.\nIII. She makes cakes every morning.\n\n**Which sentences can Defne say using her notes?**",
  "I and II",
  [("I only", "Yaş bilgisini görmeme."), ("II and III", "Ekmeği pasta sanma."), ("I, II and III", "III'ü notlarla sınamama.")],
  "Notlardaki bilgiyi doğru cümlelere dönüştür.", "Konya, 68, ekmek, yürüyüş.", "I ve II notlara uygun.",
  g=sahne(dict(bg="ap_mutfak", kisiler=[("nine", "yan_duz", 0.4, 0.7)], masa=[(0.55, 0.68, 0.3)], nesneler=[("ekmek", 0.7, 0.685, 0.12)])),
  cizim="Mutfakta ekmek yapan büyükanne.", uyaran="resim", beceri="konuşmayı düzenleme")

# 4
T("K3 Olumsuz kök", "orta", "S4", kt="olumsuz",
  kok="Can is talking about his family at the weekend. Look at the picture.\n\n**Which sentence can Can <u>NOT</u> say about the picture?**",
  dogru="My grandfather is sleeping on the sofa.",
  celd=[("My father is playing chess with my grandfather.", "Resimde var."), ("My mother is reading a book.", "Resimde var."), ("Our cat is on the carpet.", "Resimde var.")],
  ilke="Her cümleyi resimle karşılaştır.", veri="Baba ve büyükbaba satranç; anne kitap; kedi halıda.", sonuc="Büyükbaba uyumuyor.",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.25, 0.58), ("dede", "yan_oturan", 0.55, 0.56, True), ("anne", "yan_oturan", 0.85, 0.58, True)],
               masa=[(0.32, 0.66, 0.16)], nesneler=[("satranc", 0.4, 0.665, 0.08), ("kitap_acik", 0.787, 0.595, 0.075, "merkez", 14), ("kedi", 0.65, 0.97, 0.12)])),
  cizim="Salonda satranç oynayan baba ve büyükbaba, kitap okuyan anne, halıda kedi.", uyaran="resim", beceri="resmi anlatma")

# 5
T("K2 En uygun", "kolay", "S4",
  "Your friend asks: \"Do you help your parents at home?\"\n\n**Which is the best answer?**",
  "Yes, I do. I sometimes wash the dishes.",
  [("Yes, I am. I wash the dishes.", "'Do' sorusuna 'am' ile cevap."), ("No, I don't. I always help them.", "Olumsuz cevap ile 'always help' çelişir."), ("My parents are teachers.", "Soruya cevap değil.")],
  "Kısa cevap soruyla uyumlu olmalı ve ek bilgi çelişmemeli.", "Soru: 'Do you help …?'", "Yes, I do. I sometimes wash the dishes.",
  g=sahne(dict(bg="ap_mutfak", kisiler=[("ali", "yan_duz", 0.5, 0.56)], nesneler=[("lavabo_cocuk", 0.75, 0.95, 0.4)])),
  cizim="Mutfakta lavabo başında Ali.", uyaran="resim", beceri="kısa cevap verme")

# 6
T("Tip3k Karar", "orta", "S5",
  "Zeynep wants to call her grandmother. Look at Grandma's daily plan. An empty box means Grandma is <b>at home and free</b>. Zeynep says: \"I want to call Grandma when she is free.\"\n\n**When should Zeynep call?**",
  "at 4 p.m.",
  [("at 9 a.m.", "Büyükanne markette."), ("at 1 p.m.", "Öğle yemeği pişiriyor."), ("at 9 p.m.", "Uyuyor.")],
  "Plandaki her saati kontrol et; boş kutuyu bul.", "09.00 market, 13.00 yemek, 16.00 boş kutu, 21.00 uyku.", "Saat 16.00.",
  g=rutin([(9, 0), (13, 0), (16, 0), (21, 0)], ["market_rafi", "corba_kase", None, "yatak_yan"], bos=[2]),
  cizim="Büyükannenin planı: 09.00 market, 13.00 yemek, 16.00 boş kutu, 21.00 uyku.", uyaran="tablo", beceri="bilgiyi kullanarak karar")

# 7
T("K5 Çok sütunlu", "zor", "S5",
  "Ali interviewed his friend Ece. Read his notes.\n<i>Ece's mother:</i> doctor – works at night\n<i>Ece's father:</i> cook – works in a restaurant\nAli tells the class about Ece's parents.\n\n**Which of the following is correct?**",
  ["works at night", "cooks in a restaurant"],
  [(["works in a restaurant", "cooks in a restaurant"], "Anne ile babanın iş yerini karıştırma."), (["works at night", "works at night"], "Babanın bilgisini annenin bilgisiyle karıştırma."),
   (["cooks at night", "is a doctor"], "Meslekleri ters aktarma.")],
  "Notlardaki bilgiyi doğru kişiye aktar.", "Anne doktor, gece çalışır; baba aşçı, restoranda.", "works at night – cooks in a restaurant.",
  sutun=["Ece's mother …", "Ece's father …"],
  g=panel([dict(bg="ap_hastane", kisiler=[("anne", "yan_duz", 0.4, 0.72)], nesneler=[("ay_hilal_ilk", 0.8, 0.25, 0.15, "merkez")]), dict(bg="ap_mutfak", kisiler=[("baba", "yan_duz", 0.4, 0.72)], nesneler=[("corba_kase", 0.7, 0.6, 0.12, "merkez")])],
          2, 1, ["mother", "father"], H=560),
  cizim="2 panel: gece hastanede anne (ay), mutfakta aşçı baba.", uyaran="resim", beceri="bilgiyi aktarma")

# 8
T("K7 Sıralama", "kolay", "S3",
  "Kerem is preparing a short talk: <b>My Dad's Day</b>. Put his sentences in order.\nI. He comes home at six and we have dinner.\nII. My dad gets up at seven.\nIII. He goes to work at eight.\nIV. Before bed, he reads me a story.\n\n**Which is the correct order?**",
  "II – III – I – IV",
  [("III – II – I – IV", "Kalkmadan işe gitme."), ("II – I – III – IV", "Eve dönüşü işe gidişten önce koyma."), ("II – III – IV – I", "Yatmadan önceyi akşam yemeğinden önce koyma.")],
  "Konuşmayı zaman sırasına göre düzenle.", "7 kalkış → 8 iş → 6 eve dönüş → yatmadan önce hikâye.", "II – III – I – IV.",
  uyaran="metin", beceri="konuşmayı sıralama")

# 9
T("K2 En uygun (grafik)", "orta", "S5", grafik=True,
  kok="Elif asked 20 classmates: <b>Who do you spend the most time with at the weekend?</b> She presents the results to the class.\n\n**Which sentence should Elif say?**",
  dogru="Half of my classmates spend the most time with their parents.",
  celd=[("Most of my classmates spend the most time with their cousins.", "Kuzen dilimini en büyük sanma."), ("Nobody spends time with grandparents.", "%25'lik dilimi yok sayma."),
        ("A quarter of my classmates spend time with their friends.", "Arkadaş dilimi %10; yanlış okuma.")],
  ilke="Daire grafiğindeki en büyük dilimi doğru ifadeyle sun.", veri="anne-baba %50, büyükanne-büyükbaba %25, kuzen %15, arkadaş %10.", sonuc="Yarısı anne-babasıyla.",
  g=pasta_etiketli([50, 25, 15, 10], ["anne_on_duz", "nine_on_duz", "emre_on_duz", "futbol_topu"], ["parents", "grandparents", "cousins", "friends"]),
  cizim="Daire grafiği: anne-baba %50, büyük ebeveyn %25, kuzen %15, arkadaş %10 (ikonlu).", uyaran="grafik", beceri="anket sonucunu sunma")

# 10
T("K13 Görüş değerlendirme", "zor", "S6", kt="görüş", grafik=True,
  kok="After Elif's presentation (question 9), four students shared their thoughts.\n<i>Ali:</i> I'm like half of my classmates. I spend the most time with my parents.\n<i>Can:</i> I spend the most time with my cousins, like 15% of the class.\n<i>Ece:</i> I'm in the biggest group because I play with my friends.\n<i>Emre:</i> Grandparents are the second biggest group. I'm in that group too.\n\n**Whose thoughts match the chart?**",
  dogru="Ali, Can and Emre",
  celd=[("Ali and Ece", "Arkadaş dilimini en büyük sanma."), ("Can and Ece", "Ece'nin yorumunu sınamama."), ("Ali and Can", "Emre'nin 'second biggest' yorumunu sınamama.")],
  ilke="Kendini grafikteki gruba doğru yerleştiren yorumları bul.", veri="anne-baba %50 > büyük ebeveyn %25 > kuzen %15 > arkadaş %10.", sonuc="Ali, Can, Emre doğru; Ece yanlış.",
  g=pasta_etiketli([50, 25, 15, 10], ["anne_on_duz", "nine_on_duz", "emre_on_duz", "futbol_topu"], ["parents", "grandparents", "cousins", "friends"]),
  cizim="Aynı daire grafiği.", uyaran="grafik", beceri="duygu ve düşünceyi paylaşma")

# 11
T("Görsel seçenek", "kolay", "S4",
  "Yusuf says: \"My grandfather loves music. He plays an instrument every evening.\"\n\n**Which picture shows Yusuf's grandfather's hobby?**",
  "II",
  [("I", "Satranç; müzik değil."), ("III", "Bahçe işi."), ("IV", "Kitap okuma.")],
  "'music, instrument' ipuçları çalgıyı gösterir.", "I satranç, II gitar, III sulama kabı, IV kitap.", "Cevap II.",
  g=ikon_satiri(["satranc", "gitar", "sulama_kabi", "kitap_acik"], ["I", "II", "III", "IV"]),
  cizim="Dört ikon kartı: satranç, gitar, sulama kabı, kitap.", uyaran="resim", beceri="konuşmayı resimle eşleme")

# 12
T("K9 D/Y dizisi", "orta", "S2",
  "Read the model talk.\n<i>Model:</i> \"Hello, everyone! I want to talk about my sister. Her name is Nil. She is eight. She loves dancing. She goes to a dance class on Fridays. I love my sister!\"\n\n"
  "1. The talk starts with a greeting.\n2. The speaker gives the sister's name and age.\n3. The speaker talks about the sister's school subjects.\n4. The talk ends with a feeling.\n\n**Which of the following shows True (T) and False (F) for the sentences in order?**",
  "T – T – F – T",
  [("T – T – T – T", "Okul derslerini varsayma."), ("F – T – F – T", "'Hello, everyone!' selamını görmeme."), ("T – F – F – T", "Ad ve yaşı görmeme.")],
  "Model konuşmanın parçalarını tanı.", "Selam, ad-yaş, hobi, gün, duygu; ders yok.", "T – T – F – T.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("defne", "on_konusan", 0.5, 0.62)])),
  cizim="Sınıfın önünde sunum yapan Defne.", uyaran="resim", beceri="model konuşmayı anlama")

# 13
T("K10 Hata bulma", "orta", "S4", kt="olumsuz",
  kok="Read the conversation between Can and his mother.\n\n**Which line does <u>NOT</u> fit the conversation?**",
  dogru="III",
  celd=[("I", "Soruya uygun cevap."), ("II", "Ödev sorusuna uygun."), ("IV", "Akşam yemeği teklifine uygun.")],
  ilke="Her satırın önceki satıra uygun yanıt olup olmadığına bak.", veri="Mother: 'Do you want to help me with dinner?' → (III) 'I'm eleven years old.'", sonuc="III uymuyor.",
  belge=dict(baslik="At home", satirlar=[["Mother", "Hi, Can! How was school?"], ["Can", "(I) It was great, Mum."], ["Mother", "Have you got any homework?"],
                                         ["Can", "(II) Yes, a little. I'm doing it now."], ["Mother", "Do you want to help me with dinner later?"], ["Can", "(III) I'm eleven years old."],
                                         ["Mother", "We're making pasta."], ["Can", "(IV) Yummy! I love pasta."]]),
  g=sahne(dict(bg="ap_mutfak", kisiler=[("anne", "yan_duz", 0.35, 0.72), ("can", "yan_duz", 0.68, 0.56, True)])),
  cizim="Mutfakta anne ve Can.", uyaran="diyalog", beceri="uygun yanıt verme")

# 14
T("K2 En uygun", "zor", "S6", uzun=True,
  kok="After your talk about your family, your teacher asks: \"How did you feel during your talk, and what can you do better next time?\"\n\n**Which is the best answer?**",
  dogru="I was a bit nervous at first, but then I felt good. Next time, I want to use more family words.",
  celd=[("My father gets up at seven and goes to work by car, and my mother is a nurse.", "Soruya değil, konuşmanın içeriğini tekrar eder."),
        ("I don't like my family, so I never talk about them with my friends at school.", "Olumsuz ve soruyla ilgisiz."),
        ("The talk was about my family. My family is big. There are six people in it.", "Duygu ve gelişim önerisi yok.")],
  ilke="Konuşma sürecine dair duygu ve gelişim hedefi içeren yanıt seç.", veri="Soru: Nasıl hissettin, neyi daha iyi yapabilirsin?", sonuc="İlk seçenek iki parçayı da karşılar.",
  uyaran="durum", beceri="konuşma sürecini değerlendirme")

# 15
T("K8 Boşluk doldurma", "kolay", "S3",
  "Ece is chatting with her cousin about her dad's hobby.\n\n**Which of the following completes Ece's message?**",
  "He goes fishing with his friends every Saturday.",
  [("He works at a bank in the city.", "Hobi değil meslek; cevap balıkla çelişir."), ("She knits scarves for us.", "'Dad' için 'she'."), ("Yes, he does.", "Wh- sorusuna evet/hayır.")],
  "Boşluk soruya (hobi) cevap vermeli ve sonraki mesajla (fish) uyumlu olmalı.", "Cousin: 'What's your dad's hobby?' … 'Wow! Does he catch big fish?'", "Balık tutma cümlesi uyar.",
  g=sohbet("defne", "ece", [("sol", "What's your dad's hobby?"), ("sag", "______"), ("sol", "Wow! Does he catch big fish?")]),
  cizim="Ece ile kuzeninin mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="konuşmayı sürdürme")

# 16
T("K3 Olumsuz kök", "kolay", "S1", kt="olumsuz",
  kok="Before a speaking activity about family hobbies, the teacher shows some pictures.\n\n**Which word is <u>NOT</u> useful for the activity?**",
  dogru="blackboard",
  celd=[("piano", "Resimde piyano var."), ("bike", "Resimde bisiklet var."), ("camera", "Resimde kamera var.")],
  ilke="Konuşma öncesi resimlerden gereken sözcükleri hazırla.", veri="Resimler: piyano, bisiklet, kamera.", sonuc="Kara tahta hobiyle ilgisiz.",
  g=ikon_satiri(["piyano_dik", "bisiklet", "kamera"], ["", "", ""], H=480),
  cizim="Üç ikon kartı: piyano, bisiklet, kamera.", uyaran="resim", beceri="konuşmaya hazırlık")

# 17
T("K1 Öncüllü", "zor", "S5",
  "Look at the table about Mert's family (✓ = does it every day). The rows are Mum, Dad and Grandma; the columns are walking, cooking and reading the newspaper. Mert tells his friend:\nI. \"My mum walks and cooks every day.\"\nII. \"My dad reads the newspaper every day, but he doesn't cook.\"\nIII. \"My grandma reads the newspaper every day.\"\n\n**Which of Mert's sentences are true?**",
  "I and II",
  [("I only", "Babanın satırını kontrol etmeme."), ("II and III", "Büyükannenin gazete ✗ işaretini görmeme."), ("I, II and III", "III'ü sınamama.")],
  "Tablodaki bilgiyi Mert'in cümleleriyle karşılaştır.", "Mum ✓ ✓ ✗ · Dad ✗ ✗ ✓ · Grandma ✓ ✓ ✗.", "I ve II doğru.",
  g=tablo_resim(["anne", "baba", "nine"], ["spor_ayakkabi", "corba_kase", "gazete"], [["tik", "tik", "carpi"], ["carpi", "carpi", "tik"], ["tik", "tik", "carpi"]]),
  cizim="Tablo: anne, baba, büyükanne × yürüyüş, yemek, gazete.", uyaran="tablo", beceri="bilgiyi sözlü aktarma")

# 18
T("K7 Sıralama", "orta", "S2",
  "Put the lines of a phone conversation in order.\nI. Sure! What time?\nII. Hi Grandpa! It's me, Ali. Can we play chess this evening?\nIII. At seven. See you, Grandpa!\nIV. Hello, Ali! How nice!\n\n**Which is the correct order?**",
  "II – IV – I – III",
  [("IV – II – I – III", "Arayan kişiden önce cevap."), ("II – I – IV – III", "Selamdan önce kabul."), ("II – IV – III – I", "Saat sorusundan önce saat verme.")],
  "Telefon konuşması kalıbı: arayan kendini tanıtır → karşılık → kabul ve soru → cevap ve veda.", "Ali arar, büyükbaba karşılar, kabul eder, saat sorar.", "II – IV – I – III.",
  g=panel([dict(bg="ap_salon", kisiler=[("ali", "yan_telefon", 0.45, 0.7)]), dict(bg="ap_salon", kisiler=[("dede", "yan_oturan", 0.4, 0.62)], nesneler=[("akilli_telefon", 0.55, 0.4, 0.1, "merkez")])],
          2, 1, ["Ali", "Grandpa"], H=560),
  cizim="2 panel: telefonla konuşan Ali ve büyükbaba.", uyaran="resim", beceri="model diyalog")

# 19
T("K13 Görüş değerlendirme", "zor", "S6", kt="görüş",
  kok="Four students talk about their feelings about family time.\n<i>Ali:</i> I feel happy when I cook with my mum.\n<i>Can:</i> I love Sundays because we visit my grandparents.\n<i>Ece:</i> I feel sad because my dad works on Saturdays, but we play games in the evening.\n<i>Emre:</i> My brother is fifteen.\n\n**Whose sentences share a feeling about family time?**",
  dogru="Ali, Can and Ece",
  celd=[("Ali and Can", "Ece'nin 'sad' duygusunu görmeme."), ("Can and Emre", "Emre'nin cümlesinde duygu yok."), ("Ali, Ece and Emre", "Bilgi cümlesini duygu sanma.")],
  ilke="Duygu bildiren (happy, love, sad) ifadeleri bul.", veri="Emre yalnız yaş bilgisi veriyor.", sonuc="Ali, Can, Ece.",
  g=ikon_satiri(["ali_on_duz", "can_on_duz", "ece_on_duz", "emre_on_duz"], ["Ali", "Can", "Ece", "Emre"], H=480),
  cizim="Dört öğrenci portresi adlarıyla.", uyaran="resim", beceri="duyguları ifade etme")

# 20
T("K6 Eşleştirme", "orta", "S3",
  "Match the questions with the best answers in a family interview.\n1. How many people are there in your family?\n2. What does your mother do?\n3. What do you do together at the weekend?\n4. How often do you visit your grandparents?\n"
  "a) We usually go for a picnic.  b) She is an engineer.  c) Once a month.  d) There are four.\n\n**Which of the following is correct?**",
  "1 – d, 2 – b, 3 – a, 4 – c",
  [("1 – c, 2 – b, 3 – a, 4 – d", "Sayı ile sıklığı karıştırma."), ("1 – d, 2 – a, 3 – b, 4 – c", "Meslek ile etkinliği karıştırma."), ("1 – d, 2 – b, 3 – c, 4 – a", "Etkinlik ile sıklığı karıştırma.")],
  "Soru sözcüğüne (How many, What … do, How often) uygun cevabı seç.", "How many→sayı, mother do→meslek, weekend→etkinlik, How often→sıklık.", "1–d, 2–b, 3–a, 4–c.",
  uyaran="metin", beceri="röportaj soru-cevabı")

# ---------------- OYSS
O("kolay", "S1", "You are going to interview a friend about his or her family. Prepare your questions.",
  [("Write a question about the number of people in the family.", "How many people are there in your family?", 2, None),
   ("Write a question about a family member's job.", "What does your father/mother do?", 2, None),
   ("Write a question about a family member's hobby.", "What is your sister's hobby? / What does your grandpa do in his free time?", 2, None)],
  "Konuşma öncesi soru hazırlığı.",
  g=iki_balon(dict(bg="ap_sinif", kisiler=[("ece", "yan_duz", 0.3, 0.56), ("kerem", "yan_duz", 0.68, 0.56, True)]), "?", "Let's start the interview!"),
  cizim="Röportaj yapan iki öğrenci.", uyaran="resim", beceri="konuşmaya hazırlık")
O("orta", "S2", "Read the model talk.\n\"Hello, everyone! I want to talk about my sister. Her name is Nil. She is eight. She loves dancing. She goes to a dance class on Fridays. I love my sister!\"",
  [("Write the greeting and the last sentence of the talk.", "Hello, everyone! / I love my sister!", 4, "Selamlama (Hello, everyone!) ya da kapanıştan (I love my sister!) yalnız biri yazılmışsa 2 puan."),
   ("Use the model. Write a short talk (4 sentences) about a family member.", "Hello, everyone! I want to talk about my grandpa. He is seventy. He loves fishing. I love my grandpa! (Model parçaları 4 + dil 2.)", 6, "Selamlama ve kapanış var ama yaş/hobi cümlelerinden biri eksikse 4; model kullanılmış ama fiiller -s almamışsa 3 puan.")],
  "Modeli yeni konuşmaya uyarlama.", uyaran="metin", beceri="modeli kullanma",
  g=sahne(dict(bg="ap_sinif", kisiler=[("defne", "on_konusan", 0.5, 0.62)])), cizim="Sunum yapan Defne.")
O("orta", "S5", "Look at Grandma's daily plan. An empty box means she is at home and free. Your friend asks you about it.",
  [("Answer: What does Grandma do at 9 a.m.?", "She goes to the market / She goes shopping.", 2, None),
   ("Answer: Is Grandma free at 4 p.m.? Where is she?", "Yes, she is. She is at home.", 3, "'Yes, she is' ya da 'She is at home'dan yalnız biri yazılmışsa 1 puan."),
   ("Tell your friend the best time to call Grandma and why.", "Call her at 4 p.m. because she is at home and free.", 3, "Saat 4 p.m. doğru ama 'because she is at home and free' gerekçesi yoksa 1 puan.")],
  "Plandaki bilgiyi yeniden düzenleyip aktarma.",
  g=rutin([(9, 0), (13, 0), (16, 0), (21, 0)], ["market_rafi", "corba_kase", None, "yatak_yan"], bos=[2]),
  cizim="Büyükannenin günlük planı (16.00 boş kutu = evde ve boş).", uyaran="tablo", beceri="bilgiyi aktarma")
O("zor", "S4", "Look at the picture. Imagine this is your family on Sunday.",
  [("Write three sentences about what your family members are doing.", "My father is playing chess with my grandfather. My mother is reading a book. Our cat is on the carpet.", 6, "Resimdeki üç durumdan (satranç, kitap, kedi) her biri için doğru cümle 2 puan; iki cümle 4, bir cümle 2 puan."),
   ("Write one sentence about how you feel on Sundays and why.", "I feel happy on Sundays because we are all together.", 2, None)],
  "Resimden sözlü anlatım cümleleri kurma.",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.25, 0.58), ("dede", "yan_oturan", 0.55, 0.56, True), ("anne", "yan_oturan", 0.85, 0.58, True)],
               masa=[(0.32, 0.66, 0.16)], nesneler=[("satranc", 0.4, 0.665, 0.08), ("kitap_acik", 0.787, 0.595, 0.075, "merkez", 14), ("kedi", 0.65, 0.97, 0.12)])),
  cizim="Pazar günü salonda aile.", uyaran="resim", beceri="resmi anlatma")
O("zor", "S6", "You give a short talk about your family in class.",
  [("Write how you feel before and after a talk in class.", "I feel nervous before my talk, but I feel happy after it.", 3, "Önceki ya da sonraki duygudan yalnız biri yazılmışsa 1 puan."),
   ("Write one thing you did well.", "I used family words correctly. / I spoke clearly.", 2, None),
   ("Write one thing you want to do better next time.", "Next time I want to speak more slowly and look at my friends.", 3, "Geliştirmek istediği şey yazılmış ama somut değilse (I want to be better) 1 puan.")],
  "Konuşma sürecine dair duygu ve öz değerlendirme.", uyaran="yönerge", beceri="öz değerlendirme")
