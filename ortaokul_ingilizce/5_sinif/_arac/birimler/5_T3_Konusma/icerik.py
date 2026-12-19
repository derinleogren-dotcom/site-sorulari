# 5. sınıf · Theme 3 Personal Life · Konuşma (S1–S6) · 20 test + 5 OYSS
exec(open(KOK + "/birimler/_t3ortak.py", encoding="utf-8").read())
B2 = [(0.03, 0.04, 0.38, 0.22), (0.59, 0.04, 0.38, 0.22)]

# 1
T("K2 En uygun", "kolay", "S1", "Ali prepares picture notes for his talk in the English lesson.\n\n**What is Ali going to talk about?**", "his daily routine",
  [("his winter clothes", "Notlarda giysi yok."), ("his best friend", "Notlarda kişi betimlemesi yok."), ("his favourite food", "Yalnız sandviç resmine bakıp genelleme.")],
  "Konuşma notlarından konuyu çıkar.", "Saatler + diş fırçalama, okul, öğle yemeği, yatma.", "Günlük rutin.",
  g=V.kartlar([dict(baslik=h, ikon=ik, renk=r) for h, ik, r in (("7:00", "dis_fircasi", V.MAVI), ("8:00", "okul_servisi", V.TURUNCU), ("12:30", "sandvic", V.YESIL), ("10:00", "yatak_yan", V.MOR))], sutun=4, ikon_boy=230), cizim="Ali'nin resimli konuşma notları: 7.00 diş fırçası, 8.00 servis, 12.30 sandviç, 10.00 yatak.", uyaran="resim", beceri="konuşmaya hazırlık")

# 2
T("K8 Boşluk doldurma", "kolay", "S2", "Ali and Can are talking in the school garden about Can's family.\n\n**Which of the following completes Can's answer?**",
  "She's tall and she has got long hair.",
  [("She's eleven years old.", "Yaş bildirir; görünüş sorusunun cevabı değil."), ("She gets up at seven.", "Rutin; soruyla ilgisiz."), ("Yes, she has.", "Evet/hayır sorusu değil.")],
  "'What does she look like?' görünüş sorar.", "Ali: 'What does your sister look like?'", "İlk seçenek.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("ali", "yan_duz", 0.3, 0.6), ("can", "yan_duz", 0.68, 0.6, True)], balon=[(*B2[0], 0.3, 0.38), (*B2[1], 0.68, 0.38)]),
          [balon(*B2[0], "What does your sister look like?"), balon(*B2[1], "______")]), cizim="Okul bahçesinde Ali ve Can; iki balon.", uyaran="resim", beceri="model diyalog")

# 3
T("K6 Eşleştirme", "orta", "S3",
  "What do you say in these situations?\n1. You like your friend's new jacket.\n2. Your friend is cold.\n3. You want to know the time.\n4. You want to describe your brother.\na) \"What time is it?\"  b) \"Nice jacket! It looks great.\"  c) \"Take my scarf.\"  d) \"He's short and he has got curly hair.\"\n\n**Which of the following is correct?**",
  "1 – b, 2 – c, 3 – a, 4 – d",
  [("1 – c, 2 – b, 3 – a, 4 – d", "Beğeni ile yardım teklifini karıştırma."), ("1 – b, 2 – a, 3 – c, 4 – d", "Saat sorusu ile atkı teklifini karıştırma."), ("1 – b, 2 – c, 3 – d, 4 – a", "Betimleme ile saat sorusunu karıştırma.")],
  "Her duruma uygun ifadeyi seç.", "Beğeni, yardım, saat sorma, betimleme.", "1–b, 2–c, 3–a, 4–d.", uyaran="durum", beceri="duruma uygun ifade")

# 4
T("K1 Öncüllü", "orta", "S4", "Emre is talking about himself in class, and his photo is on the board.\n\nI. \"I'm wearing a striped T-shirt.\"\nII. \"I've got long hair.\"\nIII. \"I'm wearing beige trousers.\"\n\n**Which sentences can Emre say about himself?**",
  "I and III",
  [("I only", "Bej pantolonu görmeme."), ("II and III", "Kısa saçı uzun sanma."), ("I, II and III", "Saç bilgisini sınamama.")],
  "Konuşmacının söyleyebileceği cümleleri resimle sına.", "Çizgili tişört, kısa siyah saç, bej pantolon.", "I ve III.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("emre", "on_konusan", 0.5, 0.72)])), cizim="Sınıfta konuşan Emre.", uyaran="resim", beceri="kendini anlatma")

# 5
T("Tip3k Karar", "zor", "S5",
  "Elif and Can are playing a \"Guess Who?\" game with four picture cards.\n<i>Elif:</i> Is it a boy?  <i>Can:</i> Yes, it is.\n<i>Elif:</i> Is he wearing a T-shirt?  <i>Can:</i> Yes, he is.\n<i>Elif:</i> Is it striped?  <i>Can:</i> No, it isn't.\n<i>Elif:</i> Is it orange?  <i>Can:</i> No, it isn't.\n\n**Who is Can thinking of?**",
  "Kerem",
  [("Emre", "Çizgili tişört; 'No, it isn't' cevabıyla elenir."), ("Ali", "Turuncu tişört; son cevapla elenir."), ("Yusuf", "Kazak giyiyor; tişört sorusuyla elenir.")],
  "Her cevapla adayları ele.", "Ali turuncu tişört, Emre çizgili tişört, Kerem mavi tişört, Yusuf kırmızı kazak.", "Kerem.",
  g=V.kartlar([dict(baslik=a.capitalize(), kisi=a, poz="on_duz", renk=r) for a, r in (("ali", V.TURUNCU), ("emre", V.YESIL), ("kerem", V.MAVI), ("yusuf", V.KIRMIZI))], sutun=4, ikon_boy=330), cizim="Dört 'Guess Who?' kartı: Ali, Emre, Kerem, Yusuf tam boy.", uyaran="resim", beceri="soru-cevapla bilgi kullanma")

# 6
T("K3 Olumsuz kök", "orta", "S2", kt="olumsuz", kok="On the phone, Ece describes her mum to a friend. She has a photo of her mum next to her.\n\n**Which sentence can Ece <u>NOT</u> say?**",
  dogru="She's wearing a blue dress.",
  celd=[("She's wearing an orange top.", "Resimle uyumlu."), ("She's wearing beige trousers.", "Resimle uyumlu."), ("She has got dark hair.", "Resimle uyumlu.")],
  ilke="Betimleme cümlelerini resimle sına.", veri="Anne turuncu üst, bej pantolon, koyu saç.", sonuc="Mavi elbise yok.",
  g=sahne(dict(bg="ap_salon", kisiler=[("anne", "on_duz", 0.65, 0.75), ("ece", "on_duz", 0.25, 0.55)])), cizim="Oturma odasında anne ve Ece.", uyaran="resim", beceri="kişi betimleme")

# 7
T("K5 Çok sütunlu", "zor", "S4", "Defne and Emre are making short videos about themselves for the school website.\n\n**Which sentences can they say about themselves?**",
  ["I've got long red hair.", "I'm wearing a striped T-shirt."],
  [(["I'm wearing a striped T-shirt.", "I've got long red hair."], "Kişileri ters eşleme."), (["I've got short black hair.", "I'm wearing a striped T-shirt."], "Defne'nin saçını yanlış betimleme."),
   (["I've got long red hair.", "I'm wearing a red jacket."], "Defne'nin ceketini Emre'ye verme.")],
  "Her konuşmacının cümlesini kendi resmiyle eşle.", "Defne uzun kızıl saç, kırmızı ceket · Emre kısa siyah saç, çizgili tişört.", "İlk seçenek.",
  g=dizi([("defne", "on_duz"), ("emre", "on_duz")], ["Defne", "Emre"]), sutun=["Defne", "Emre"], cizim="Defne ve Emre.", uyaran="resim", beceri="kendini betimleme")

# 8
T("K7 Sıralama", "orta", "S3", "It's a rainy morning. Ece and her mum are talking at the door. Ece's teacher writes their lines on cards, but the cards are mixed up.\n\n**Which is the correct order of the conversation?**",
  "II – IV – III – I",
  [("II – III – IV – I", "Soruyu tavsiyeden önce koyma."), ("IV – II – III – I", "Tavsiyeyi durumdan önce verme."), ("II – IV – I – III", "Cevabı sorudan önce koyma.")],
  "Durum → tavsiye → soru → cevap.", "II durum (Ece), IV tavsiye (anne), III soru (Ece), I cevap (anne).", "II – IV – III – I.",
  g=V.kartlar([dict(baslik="Card " + e, avatar=a, satirlar=[m], renk=r) for e, a, m, r in (("I", "anne", "It's in your room.", V.MOR), ("II", "ece", "Oh no, Mum! It's raining.", V.PEMBE), ("III", "ece", "OK. Where's my raincoat?", V.PEMBE), ("IV", "anne", "Take your umbrella and your raincoat.", V.MOR))], sutun=4, punto=34, ikon_boy=150),
  cizim="Karışık dört konuşma kartı (I–IV); her kartta konuşanın portresi (anne/Ece) ve repliği.", uyaran="resim", beceri="diyalog düzenleme")

# 9
T("K2 En uygun (grafik)", "orta", "S5", grafik=True,
  kok="Kerem asked his classmates: \"What do you usually do after school?\" Now he is telling the class about the results.\n<i>Kerem:</i> Most of my classmates ______ after school.\n\n**Which of the following completes Kerem's sentence?**",
  dogru="do their homework",
  celd=[("play football", "İkinci en yüksek sütunu seçme."), ("watch TV", "6 öğrencilik sütunu seçme."), ("read books", "En kısa sütunu seçme.")],
  ilke="En yüksek sütunu konuşmada kullan.", veri="Ödev 12, futbol 8, TV 6, kitap 4.", sonuc="do their homework.",
  g=cubuk([12, 8, 6, 4], ["kitap_yigini", "futbol_topu", "televizyon", "kitap_acik"], ["homework", "football", "TV", "reading"], 12, 6),
  cizim="Okul sonrası etkinlik sütun grafiği: ödev 12, futbol 8, TV 6, kitap 4.", uyaran="grafik", beceri="anket sonucunu sözlü aktarma")

# 10
T("K13 Görüş değerlendirme", "zor", "S6", kt="görüş",
  kok="Emre gives a talk about his day with the help of his talk notes. After the talk, four friends comment.\n<i>Ali:</i> You talked about your daily routine.\n<i>Can:</i> You used times in your talk.\n<i>Ece:</i> You talked about your clothes.\n<i>Defne:</i> You didn't say what time you go to bed.\n\n**Whose comments are correct?**",
  dogru="Ali, Can and Defne",
  celd=[("Ali and Ece", "Konuşmada kıyafet yok."), ("Can and Ece", "Ece'nin yorumunu doğru sanma."), ("Ali and Can", "Eksik olan yatma saatini fark etmeme.")],
  ilke="Yorumları konuşma notlarıyla karşılaştır.", veri="Notlar: 7 kalkış, 8 okul, 12.30 öğle yemeği, 5 ödev; kıyafet ve yatma saati yok.", sonuc="Ali, Can ve Defne.",
  g=V.pano("Emre · My Day", [("saat_duvar", "I get up at seven."), ("okul_servisi", "I go to school at eight."), ("sandvic", "I have lunch at half past twelve."), ("kitap_acik", "I do my homework at five.")], mantar=False, renk=V.YESIL, punto=48),
  cizim="Emre'nin konuşma notları: dört rutin cümlesi ve resimleri.", uyaran="belge", beceri="konuşmayı değerlendirme")

# 11
T("K9 D/Y dizisi", "orta", "S4", "On a snowy day, Ece describes her winter clothes in a short video.\n1. \"I'm wearing a pink coat.\"\n2. \"My hat is blue.\"\n3. \"I'm wearing boots.\"\n4. \"I'm wearing a scarf.\"\n\n**Which of the following shows True (T) and False (F) for her sentences in order?**",
  "T – F – T – T",
  [("T – T – T – T", "Bere rengini yanlış okuma."), ("T – F – F – T", "Botları görmeme."), ("F – F – T – T", "Pembe montu görmeme.")],
  "Her cümleyi resimle karşılaştır.", "Pembe mont, pembe bere, pembe bot, pembe atkı.", "T – F – T – T.",
  g=sahne(dict(bg="ap_sokak", kisiler=[("ece", "on_montlu_bereli", 0.5, 0.72)])), cizim="Sokakta pembe mont, bere, atkı ve botlu Ece.", uyaran="resim", beceri="giysi betimleme")

# 12
T("K10 Hata bulma", "zor", "S5", kt="olumsuz", kok="Ayşe is in a clothes shop. Read the conversation.\n\n**Which line does <u>NOT</u> fit the conversation?**", dogru="III",
  celd=[("I", "Yardım teklifine uygun cevap."), ("II", "Renk sorusuna uygun cevap."), ("IV", "Teşekkür; uygun kapanış.")],
  ilke="Her cevabın soruya uyup uymadığına bak.", veri="Assistant: 'What size are you?' → (III) 'I get up at seven.'", sonuc="III.",
  belge=dict(baslik="In a clothes shop", satirlar=[["Assistant", "Can I help you?"], ["Ayşe", "(I) Yes, please. I'm looking for a jumper."], ["Assistant", "What colour do you like?"],
                                                  ["Ayşe", "(II) Green, please."], ["Assistant", "What size are you?"], ["Ayşe", "(III) I get up at seven."], ["Assistant", "Here you are."], ["Ayşe", "(IV) Thank you very much!"]]),
  uyaran="diyalog", beceri="alışverişte konuşma")

# 13
T("K2 En uygun", "zor", "S6", uzun=True, kok="After your talk about your daily routine, your teacher says: \"Good job! But you spoke very fast.\"\n\n**What is the best thing to do next time?**",
  dogru="I can practise my talk at home and speak more slowly so that my friends understand me.",
  celd=[("I can speak even faster next time because then my talk finishes very quickly.", "Öneriyle çelişir."), ("I can stop giving talks in English lessons and only listen to my friends.", "Gelişim değil, kaçınma."),
        ("I can write a new talk about my clothes and read it very quickly in class.", "Sorun (hız) çözülmez.")],
  ilke="Geri bildirime uygun gelişim adımını seç.", veri="Öğretmen: çok hızlı konuştun.", sonuc="Yavaş konuşmayı öneren seçenek.", uyaran="durum", beceri="öz değerlendirme")

# 14
T("K8 Boşluk doldurma", "kolay", "S5", "Yusuf and Ali are talking on a video call.\n\n**Which of the following completes Ali's answer?**", "I'm doing my homework.",
  [("I do my homework at five every day.", "Şimdi ne yaptığı soruluyor; geniş zaman cevabı uymaz."), ("I'm wearing my orange T-shirt.", "Kıyafet; soruya cevap değil."), ("I've got short brown hair.", "Betimleme; soruya cevap değil.")],
  "'What are you doing?' şimdiki eylemi sorar.", "Yusuf: 'What are you doing?' … 'Oh, homework! Call me later.'", "I'm doing my homework.",
  g=sohbet("yusuf", "ali", [("sol", "Hi Ali! What are you doing?"), ("sag", "______"), ("sol", "Oh, homework! OK, call me later.")]), cizim="Yusuf ile Ali'nin görüntülü görüşme ekranı.", uyaran="sohbet ekranı", beceri="şimdiki eylemi anlatma")

# 15
T("Görsel seçenek", "kolay", "S3", "In a classroom game, a student says: \"I'm wearing a blue hat and a red scarf.\"\n\n**Which picture shows the student?**", "III",
  [("I", "Gri bere ve gri atkı."), ("II", "Pembe bere ve pembe atkı."), ("IV", "Bere ve atkı yok.")],
  "Renk ve giysi bilgisini birlikte kullan.", "I Yusuf gri, II Ece pembe, III Kerem mavi bere-kırmızı atkı, IV Ali tişört.", "III.",
  g=dizi([("yusuf", "on_montlu_bereli"), ("ece", "on_montlu_bereli"), ("kerem", "on_montlu_bereli"), ("ali", "on_duz")], ["I", "II", "III", "IV"]), cizim="Yusuf, Ece, Kerem (kışlık), Ali.", uyaran="resim", beceri="betimlemeyi eşleme")

# 16
T("K3 Olumsuz kök", "kolay", "S1", kt="olumsuz", kok="You are going to describe your best friend to the class.\n\n**Which word will you <u>NOT</u> need?**", dogru="kitchen",
  celd=[("tall", "Boy betimlemesi için gerekli."), ("curly", "Saç betimlemesi için gerekli."), ("glasses", "Görünüş betimlemesi için gerekli.")],
  ilke="Konuşma öncesi konuya uygun sözcükleri seç.", veri="Betimleme: boy, saç, gözlük.", sonuc="kitchen.", uyaran="durum", beceri="konuşmaya hazırlık")

# 17
T("K1 Öncüllü", "orta", "S6", "Zeynep gave a talk and filled in her checklist.\n\nI. Zeynep spoke loudly.\nII. Zeynep looked at her friends.\nIII. Zeynep used new words.\n\n**Which of the statements above are correct?**", "I and II",
  [("I only", "Göz temasını atlama."), ("II and III", "Yeni sözcüklerde çarpı olduğunu görmeme."), ("I, II and III", "Tabloyu dikkatli okumama.")],
  "Kontrol listesindeki işaretleri oku.", "loudly ✓, looked at friends ✓, new words ✗.", "I ve II.",
  tablo=dict(baslik=["My speaking checklist", "✓ / ✗"], satirlar=[["I spoke loudly.", "✓"], ["I looked at my friends.", "✓"], ["I used new words.", "✗"]]), uyaran="tablo", beceri="öz değerlendirme")

# 18
T("K6 Eşleştirme", "zor", "S2", "Can prepares four model sentences for his talk and a picture strip (I–IV).\n1. I have lunch at half past twelve.\n2. I go to bed at ten o'clock.\n3. I get up at half past six.\n4. I do my homework at five o'clock.\n\n**Which matching of the sentences and the pictures is correct?**",
  "1 – II, 2 – IV, 3 – I, 4 – III",
  [("1 – II, 2 – I, 3 – IV, 4 – III", "Kalkma ile yatmayı karıştırma."), ("1 – III, 2 – IV, 3 – I, 4 – II", "12.30 ile 5.00'ı karıştırma."), ("1 – II, 2 – IV, 3 – III, 4 – I", "6.30 ile 5.00'ı karıştırma.")],
  "Cümledeki saat ve eylemi resimle eşle.", "I 6.30 yatak, II 12.30 sandviç, III 5.00 kitap, IV 10.00 yatak.", "1–II, 2–IV, 3–I, 4–III.",
  g=rutin([(6, 30), (12, 30), (5, 0), (10, 0)], ["saat_duvar", "sandvic", "kitap_acik", "yatak_yan"], ["I", "II", "III", "IV"]), cizim="Rutin şeridi: 6.30 duvar saati, 12.30 sandviç, 5.00 kitap, 10.00 yatak (I–IV).", uyaran="resim", beceri="model cümle")

# 19
T("K2 En uygun", "kolay", "S1", "Your teacher shows a picture to the class and says: \"You are going to talk about it.\"\n\n**What is the topic of your talk?**", "my morning routine",
  [("my favourite sport", "Resimde spor yok."), ("my winter clothes", "Resimde kışlık giysi yok."), ("my family members", "Resimde aile yok.")],
  "Resimden konuşma konusunu belirle.", "Banyoda diş fırçalayan çocuk.", "Sabah rutini.",
  g=sahne(dict(zemin_renk=K.P["acik_mavi"], nesneler=[("lavabo_cocuk", 0.68, 0.97, 0.6), ("havlu", 0.88, 0.5, 0.14, "merkez")], kisiler=[("kerem", "on_dis_fircalayan", 0.38, 0.85)])),
  cizim="Banyoda diş fırçalayan Kerem.", uyaran="resim", beceri="konuşma konusunu belirleme")

# 20
T("K1 Öncüllü", "orta", "S3", "Ece is preparing a talk: <b>My Winter Clothes</b>. She draws picture notes.\n\nI. \"In winter, I wear a coat.\"\nII. \"In winter, I wear sandals.\"\nIII. \"In winter, I wear gloves.\"\n\n**Which sentences can Ece say in her talk?**",
  "I and III",
  [("I only", "Eldiveni görmeme."), ("II and III", "Sandaleti kışlık sanma."), ("I, II and III", "Resimde sandalet olmadığını görmeme.")],
  "Konuşma notlarıyla uyumlu cümleleri seç.", "Notlar: mont, atkı, eldiven, bot.", "I ve III.",
  g=ikon_satiri(["mont", "atki", "eldiven_kis", "bot"], ["", "", "", ""], H=420), cizim="Kışlık eşya notları: mont, atkı, eldiven, bot.", uyaran="resim", beceri="konuşma düzenleme")

# ---------------- OYSS
O("kolay", "S2", "Ali asks Can: \"What does your sister look like?\" Can shows him a photo of his sister, Defne.",
  [("Write Can's answer. Use 'tall/short' and 'hair'.", "She's tall and she has got long red hair.", 4, "Boy (tall/short) ya da saç bilgisinden yalnız biri cevapta varsa 2 puan."),
   ("Write the question you ask to learn about someone's clothes.", "What is she/he wearing?", 3, "Kıyafet sorusu ('What is she wearing?') anlaşılır ama yardımcı fiil eksikse ('What she wearing?') 1 puan.")],
  "Model diyalogu kullanma.", g=V.kartlar([dict(baslik="Can's sister, Defne", kisi="defne", poz="on_duz", renk=V.KIRMIZI)], sutun=1, W=1000, ikon_boy=560), cizim="Can'ın kız kardeşi Defne'nin fotoğraf kartı (uzun kızıl saç, kırmızı ceket).", uyaran="resim", beceri="soru-cevap")
O("orta", "S5", "You and your friend play \"Guess Who?\" with four portrait cards.",
  [("Choose one person. Write three yes/no questions to find him.", "Is he wearing a T-shirt? Is it blue? Has he got short hair? (Her soru 2 puan.)", 6, "Seçilen kişiye uyan her doğru yes/no sorusu 2 puan."),
   ("Write the name of the person and one sentence about him.", "Kerem. He's wearing a blue T-shirt.", 2, None)],
  "Soru sorarak bilgi kullanma.", g=V.kartlar([dict(baslik=a.capitalize(), avatar=a, satirlar=sa, renk=V.MOR) for a, sa in (("ali", ["orange T-shirt", "jeans"]), ("emre", ["striped T-shirt", "beige trousers"]), ("kerem", ["blue T-shirt", "dark blue trousers"]), ("yusuf", ["red jumper", "jeans"]))], sutun=2, punto=40, ikon_boy=200), cizim="2×2 portre kartı: Ali, Emre, Kerem, Yusuf ve giysileri.", uyaran="resim", beceri="oyunla konuşma")
O("orta", "S4", "Ece draws picture notes for her talk 'My Winter Clothes'.",
  [("Write three sentences for Ece's talk 'My Winter Clothes'.", "In winter I wear a coat. I wear a scarf and gloves. I wear boots. (Her cümle 2 puan.)", 6, "Kış giysisi (coat, scarf, gloves, boots) içeren her doğru cümle 2 puan.")],
  "Notlardan konuşma metni kurma.", g=V.pano("Ece · My Winter Clothes", [("mont", "coat"), ("atki", "scarf"), ("eldiven_kis", "gloves"), ("bot", "boots")], mantar=False, renk=V.PEMBE, punto=52), cizim="Ece'nin kış giysileri not sayfası: mont, atkı, eldiven, bot.", uyaran="resim", beceri="konuşma metni")
O("zor", "S3", "You are going to talk about your daily routine in class.",
  [("Write four sentences for your talk. Use times.", "I get up at seven. I go to school at eight. I have lunch at half past twelve. I go to bed at ten. (Her cümle 2 puan.)", 8, "Saatli her doğru rutin cümlesi 2 puan; saat yazılmamış cümle 1 puan.")],
  "Rutin konuşmasını düzenleme.", uyaran="durum", beceri="konuşma hazırlığı")
O("zor", "S6", "Emre gave a talk: \"I get up at seven. I go to school at eight. I have lunch at half past twelve. I do my homework at five.\"",
  [("Write one good thing about Emre's talk.", "He used times. / He talked about his routine in order.", 3, None),
   ("Write one thing Emre can add to his talk.", "What time he goes to bed / what he does in the evening.", 3, None)],
  "Konuşmayı değerlendirme.", uyaran="konuşma metni", beceri="akran değerlendirme")
