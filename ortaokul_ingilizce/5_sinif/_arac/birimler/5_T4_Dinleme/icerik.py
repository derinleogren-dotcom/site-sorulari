# 5. sınıf · Theme 4 Family Life · Dinleme (L1–L4) · 20 test + 5 OYSS (dinleme metni kâğıtta verilir)
exec(open(KOK + "/birimler/_t4ortak.py", encoding="utf-8").read())

# 1
T("K2 En uygun", "kolay", "L3",
  "On Sunday morning, Elif asks her mother a question about her father in the living room.\n\n**Which of the following is the best answer from her mother?**",
  "He plays chess with Grandpa.",
  [("He is a teacher at my school.", "Meslek bildirir; 'Pazar günleri ne yapar?' sorusuna cevap değil."),
   ("She cooks dinner every evening.", "'Dad' için 'she' kullanılmış; kişi uyumsuz."),
   ("Yes, he does. He likes it.", "Wh- sorusuna evet/hayır cevabı.")],
  "'What does … do on Sundays?' sorusu etkinlik bildiren geniş zaman cümlesiyle cevaplanır.",
  "Elif: 'What does Dad do on Sundays?'", "Uygun cevap 'He plays chess with Grandpa.'",
  g=iki_balon(dict(bg="ap_salon", kisiler=[("anne", "yan_oturan", 0.68, 0.6, True), ("elif", "yan_duz", 0.3, 0.56)]),
              "What does Dad do on Sundays?", "?", kx1=0.3, kx2=0.68),
  cizim="Salonda Elif annesine soru soruyor; annenin balonunda soru işareti.", uyaran="resim", beceri="aile rutini sorusuna uygun cevap")

# 2
T("K6 Eşleştirme", "orta", "L2",
  "Can talks about his family's hobbies on the school radio. The pictures (I–IV) show his family.\n"
  "<i>Can:</i> My family loves free time! 1) My father rides his bike in the park. 2) My grandmother reads books in the living room. "
  "3) My grandfather plays chess every evening. 4) My mother bakes cakes at the weekend.\n\n**Which matching of Can's sentences and the pictures is correct?**",
  "1 – I, 2 – II, 3 – III, 4 – IV",
  [("1 – I, 2 – III, 3 – II, 4 – IV", "Büyükanne ile büyükbabanın hobilerini karıştırma."),
   ("1 – IV, 2 – II, 3 – III, 4 – I", "Baba ile annenin hobilerini karıştırma."),
   ("1 – II, 2 – I, 3 – IV, 4 – III", "Kişiye bakmadan yeri esas alma.")],
  "Her cümledeki kişi ve hobiyi resimdeki kişi ve nesneyle eşle.",
  "I parkta bisikletli baba, II kitap okuyan büyükanne, III satranç oynayan büyükbaba, IV mutfakta pasta yapan anne.",
  "1–I, 2–II, 3–III, 4–IV.",
  g=panel([hobi("baba", "yan_duz", "ap_park", "bisiklet", nh=0.35),
           hobi("nine", "yan_oturan", "ap_salon", "kitap_acik", kx=0.35, nx=0.5, ny=0.5, nh=0.16, capa="merkez"),
           dict(bg="ap_salon", masa=[(0.42, 0.66, 0.36)], kisiler=[("dede", "yan_oturan", 0.3, 0.6)], nesneler=[("satranc", 0.62, 0.665, 0.18)]),
           dict(bg="ap_mutfak", kisiler=[("anne", "yan_duz", 0.3, 0.72)], masa=[(0.45, 0.66, 0.4)], nesneler=[("kek", 0.62, 0.665, 0.24)])],
          2, 2, ["I", "II", "III", "IV"]),
  cizim="4 panel aile hobisi: bisikletli baba, kitap okuyan büyükanne, satranç oynayan büyükbaba, pasta yapan anne.",
  uyaran="resim", beceri="dinlenen hobiyi resimle eşleme")

# 3
T("K1 Öncüllü", "orta", "L2",
  "Zeynep talks about her mother's daily routine. Her mother's day is also on a picture strip.\n"
  "<i>Zeynep:</i> My mother brushes her teeth at seven o'clock. She goes to work by bus at eight. She has lunch at half past one. She goes to bed at nine o'clock.\n\n"
  "I. Picture I shows the time she brushes her teeth.\nII. Picture II shows how she goes to work.\nIII. Picture III shows the time she has lunch.\n\n**Which of the statements above are correct?**",
  "I, II and III",
  [("I only", "Diğer saatleri kontrol etmeme."),
   ("I and II", "Yarım saati (13.30) okuyamama."),
   ("II and III", "07.00'ı diş fırçalama saatiyle eşlememe.")],
  "Dinlenen saatleri ve etkinlikleri şeritteki saat ve ikonlarla tek tek karşılaştır.",
  "Şerit: 07.00 diş fırçası, 08.00 otobüs, 13.30 çorba, 21.00 yatak.", "Üç ifade de doğru.",
  g=rutin([(7, 0), (8, 0), (13, 30), (21, 0)], ["dis_fircasi", "otobus", "corba_kase", "yatak_yan"], ["I", "II", "III", "IV"]),
  cizim="Günlük rutin şeridi: 07.00 diş fırçası, 08.00 otobüs, 13.30 çorba, 21.00 yatak.", uyaran="resim", beceri="dinlenen rutini şeritle karşılaştırma")

# 4
T("K3 Olumsuz kök", "orta", "L3", kt="olumsuz",
  kok="Kerem sends a voice message and a photo to his cousin.\n<i>Kerem:</i> It's Sunday evening. My family is in the living room. My father is reading a newspaper. My grandmother is watching TV. My sister and I are playing with our cat.\n\n**Which of the following is <u>NOT</u> correct according to the picture and Kerem's words?**",
  dogru="Kerem's grandmother is reading a newspaper in the kitchen.",
  celd=[("Kerem's father reads a newspaper in the evening.", "Konuşmada açıkça var."),
        ("The family is in the living room.", "Resim ve konuşma doğrular."),
        ("Kerem and his sister are playing with a cat.", "Konuşmada ve resimde var.")],
  ilke="Her ifadeyi hem resimle hem konuşmayla sına; kişi-etkinlik ve yer eşleşmesine dikkat et.",
  veri="Baba gazete okuyor; büyükanne televizyon izliyor; yer salon.", sonuc="Büyükanne gazete okumuyor ve mutfakta değil.",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.12, 0.58), ("nine", "yan_oturan", 0.45, 0.58, True), ("ece", "yan_oturan", 0.66, 0.5), ("kerem", "yan_oturan", 0.9, 0.5, True)],
               nesneler=[("gazete", 0.19, 0.55, 0.14, "merkez"), ("televizyon", 0.3, 0.62, 0.2), ("kedi", 0.78, 0.97, 0.13)])),
  cizim="Salonda gazete okuyan baba, televizyon izleyen büyükanne, kedinin iki yanında Kerem ve kız kardeşi.", uyaran="resim", beceri="dinlenen bilgiyi resimle doğrulama")

# 5
T("K8 Boşluk doldurma", "kolay", "L3",
  "Ali visits his grandfather and asks him about his mornings.\n\n**Which of the following completes Grandpa's answer?**",
  "I water the flowers in the garden.",
  [("I sleep in my bed.", "Resimdeki etkinlikle çelişir."),
   ("I go to school by bus.", "Büyükbabanın sabah rutini değil; resimle ilgisiz."),
   ("Yes, I do.", "Wh- sorusuna evet/hayır cevabı.")],
  "Resimdeki etkinlik, 'What do you do in the morning?' sorusunun cevabını verir.",
  "Ali: 'What do you do in the morning, Grandpa?' Grandpa: '______'", "Resim: bahçede sulama kabıyla çiçek sulayan büyükbaba.",
  g=iki_balon(dict(bg="ap_park", kisiler=[("ali", "yan_duz", 0.25, 0.55), ("dede", "yan_duz", 0.62, 0.68, True)],
                   nesneler=[("sulama_kabi", 0.5, 0.8, 0.14), ("cicek_saksi_pembe", 0.78, 0.95, 0.18)]),
              "What do you do in the morning, Grandpa?", "______", kx1=0.25, kx2=0.62),
  cizim="Bahçede büyükbaba çiçek suluyor, Ali soru soruyor.", uyaran="resim", beceri="rutin sorusuna cevap")

# 6
T("Tip3k Karar", "orta", "L3",
  "Defne checks the Demir family's weekend plan on the fridge and talks to her friend.\n<i>Defne:</i> I want to go to the park with my father, but on Saturday morning he plays football. On Sunday afternoon he is free!\n\n**When does Defne go to the park with her father?**",
  "on Sunday afternoon",
  [("on Saturday morning", "Babanın futbol saatini boş sanma."),
   ("on Saturday afternoon", "Planda alışveriş var; konuşmayı dikkate almama."),
   ("on Sunday morning", "Planda kahvaltıda ziyaret var; 'afternoon' bilgisini kaçırma.")],
  "Plandaki dolu zamanları ele, konuşmadaki 'free' bilgisini kullan.",
  "Plan: Cmt sabah futbol, Cmt öğleden sonra alışveriş, Paz sabah büyükbaba ziyareti, Paz öğleden sonra boş.", "Pazar öğleden sonra.",
  g=program([["futbol_topu", "dede_on_duz"], ["alisveris_sepeti", None]], ["Saturday", "Sunday"], ["morning", "afternoon"]),
  cizim="Hafta sonu planı: Cumartesi sabah futbol, öğleden sonra alışveriş; Pazar sabah büyükbaba ziyareti, öğleden sonra boş.",
  uyaran="tablo", beceri="plana göre karar")

# 7
T("K5 Çok sütunlu", "zor", "L2",
  "Four family members fill in a hobby table (✓ = likes it). The rows from top to bottom are Mum, Dad, Grandma and Grandpa. Two of them talk about their hobbies.\n"
  "<i>Speaker 1:</i> I love music. I play the guitar, and I ride my bike on Sundays.\n"
  "<i>Speaker 2:</i> I don't like sports. I play chess and I read books.\n\n**Who are the speakers?**",
  ["Dad", "Grandpa"],
  [(["Mum", "Grandpa"], "Mum bisiklet sürmüyor; 'ride my bike' bilgisini atlama."),
   (["Dad", "Grandma"], "Grandma satranç oynamıyor."),
   (["Grandma", "Mum"], "Satırları ters okuma.")],
  "Her konuşmacının hobilerini tablodaki satırla karşılaştır.",
  "Mum: gitar, kitap · Dad: gitar, bisiklet · Grandma: kitap · Grandpa: satranç, kitap.", "Konuşmacı 1 Dad, konuşmacı 2 Grandpa.",
  g=tablo_resim(["anne", "baba", "nine", "dede"], ["gitar", "satranc", "bisiklet", "kitap_acik"],
                [["tik", "carpi", "carpi", "tik"], ["tik", "carpi", "tik", "carpi"], ["carpi", "carpi", "carpi", "tik"], ["carpi", "tik", "carpi", "tik"]]),
  sutun=["Speaker 1", "Speaker 2"], cizim="4 aile bireyi portresi × 4 hobi ikonu (gitar, satranç, bisiklet, kitap) tik/çarpı tablosu.",
  uyaran="tablo", beceri="dinlenen bilgiyi tabloyla eşleme")

# 8
T("K7 Sıralama", "kolay", "L2",
  "Emre talks about his father's morning. The sentences are mixed up.\n"
  "a) Then he has breakfast with us at half past seven.\nb) My father gets up at seven o'clock.\nc) He goes to work by car at eight o'clock.\n\n**Which order of the sentences is correct?**",
  "b – a – c",
  [("a – b – c", "Kalkmadan kahvaltı etme."),
   ("b – c – a", "İşe gitmeyi kahvaltıdan önce koyma."),
   ("c – b – a", "Saatleri dikkate almama.")],
  "Saatlere (7.00, 7.30, 8.00) göre sırala; 'Then' bağlacı da ipucudur.",
  "b 7.00, a 7.30, c 8.00.", "Sıra b – a – c.",
  g=saatler([(7, 0), (7, 30), (8, 0)], ["1st", "2nd", "3rd"]),
  cizim="Üç analog saat: 07.00, 07.30, 08.00 (altlarında cümle harfleri).", uyaran="resim", beceri="olay sırasını kurma")

# 9
T("K2 En uygun (grafik)", "orta", "L4", grafik=True,
  kok="Students in 5/C asked their families about their favourite free-time activity. The chart shows the results. The teacher talks about it.\n<i>Teacher:</i> ______ is the most popular activity, and ______ families like gardening.\n\n**Which of the following completes the teacher's sentence?**",
  dogru="Watching TV – six",
  celd=[("Reading – six", "Kitap okumayı (8) en yüksek sanma."),
        ("Watching TV – four", "Bahçe işinin sayısını yanlış okuma."),
        ("Gardening – ten", "En çok ile bahçe işini karıştırma.")],
  ilke="En yüksek sütunu ve bahçe işi sütununun değerini bul.", veri="TV 10, kitap 8, bahçe 6, bisiklet 4.",
  sonuc="En popüler TV izlemek; bahçe işi 6 aile.",
  g=cubuk([10, 8, 6, 4], ["televizyon", "kitap_acik", "sulama_kabi", "bisiklet"], ["TV", "Reading", "Gardening", "Cycling"], 12, 6),
  cizim="İkonlu sütun grafiği: TV 10, okuma 8, bahçe işi 6, bisiklet 4.", uyaran="grafik", beceri="grafikten bilgi")

# 10
T("K13 Görüş değerlendirme", "zor", "L4", kt="görüş", grafik=True,
  kok="The chart shows how Yusuf's family spends a Saturday: sleeping, working, family time and other activities. Four students commented on it.\n"
  "<i>Ece:</i> They spend half of the day sleeping.\n<i>Ali:</i> They spend more time on family time than on work.\n"
  "<i>Can:</i> Other activities take the least time.\n<i>Elif:</i> Family time and other activities together are more than sleeping.\n\n**Whose comments are correct?**",
  dogru="Ali, Can and Elif",
  celd=[("Ece and Ali", "%35'i 'yarı' sanma."),
        ("Ali and Can", "Toplama gerektiren Elif'in yorumunu hesaplamama (30+15=45 > 35)."),
        ("Can and Elif", "Aile zamanı (%30) ile işi (%20) karşılaştırmama.")],
  ilke="Her yorumu grafikteki yüzdelerle tek tek sına.",
  veri="Uyku %35, iş %20, aile zamanı %30, diğer %15.",
  sonuc="Ali (30>20), Can (15 en az), Elif (30+15=45>35) doğru; Ece yanlış (35≠50).",
  g=pasta([35, 20, 30, 15], ["yatak_yan", "bilgisayar", "yemek_sofrasi", "bisiklet"]),
  cizim="Daire grafiği: uyku %35, iş %20, aile zamanı %30, diğer %15 (ikonlu).", uyaran="grafik", beceri="grafikle yorum sınama")

# 11
T("Görsel seçenek", "kolay", "L3",
  "Ayşe talks about her grandmother in class.\n<i>Ayşe:</i> My grandmother has a hobby. She likes plants and flowers. She waters them every morning.\n\n**Which picture shows Ayşe's grandmother's hobby?**",
  "II",
  [("I", "Kitap okumayı seçme."), ("III", "Yemek yapmayı seçme."), ("IV", "Örgü ya da müzik sanma.")],
  "'plants, flowers, waters' sözcükleri bahçe işini gösterir.", "I kitap, II sulama kabı ve saksı, III tencere/çorba, IV gitar.", "Cevap II.",
  g=ikon_satiri(["kitap_acik", "sulama_kabi", "corba_kase", "gitar"], ["I", "II", "III", "IV"]),
  cizim="Dört ikon kartı: kitap, sulama kabı, çorba, gitar; altlarında I–IV.", uyaran="resim", beceri="dinlenen ipucundan hobiyi bulma")

# 12
T("K9 D/Y dizisi", "orta", "L3",
  "Defne introduces her family in a short video for her new classmates.\n<i>Defne:</i> I live with my parents and my little brother. My mother is a doctor. She works at a hospital and she comes home at six o'clock. My father cooks dinner every evening. On Sundays, we always visit my grandparents.\n\n"
  "1. Defne has a little brother.\n2. Defne's father is a doctor.\n3. Defne's father cooks dinner in the evening.\n4. The family visits the grandparents on Saturdays.\n\n**According to Defne's video, which shows True (T) and False (F) for the sentences in order?**",
  "T – F – T – F",
  [("T – T – T – F", "Mesleği babaya verme."),
   ("T – F – T – T", "'Sundays' yerine 'Saturdays' kabul etme."),
   ("F – F – T – F", "'little brother' bilgisini kaçırma.")],
  "Her cümleyi konuşmadaki ilgili bilgiyle karşılaştır.", "Anne doktor; baba akşam yemeği pişirir; Pazar ziyareti.", "Sıra T – F – T – F.",
  g=V.kartlar([dict(baslik="Mum", avatar="anne", satirlar=["a doctor", "home at 6:00"], renk=V.MAVI), dict(baslik="Dad", avatar="baba", satirlar=["cooks dinner", "every evening"], renk=V.TURUNCU), dict(baslik="Sundays", avatar="dede", satirlar=["visit Grandma", "and Grandpa"], renk=V.YESIL)], sutun=3, punto=42, ikon_boy=220),
  cizim="Defne'nin video kartları: anne doktor, 6.00'da eve gelir; baba her akşam yemek pişirir; pazarları büyükanne-büyükbaba ziyareti.", uyaran="resim", beceri="dinlenen metinde D/Y")

# 13
T("K10 Hata bulma", "orta", "L1", kt="olumsuz",
  kok="Elif is asking her friend about his family. Read the conversation.\n\n**Which line does <u>NOT</u> fit the conversation?**",
  dogru="III",
  celd=[("I", "Kardeş sorusuna uygun cevap."), ("II", "Yaş sorusuna uygun cevap."), ("IV", "Hobi sorusuna uygun cevap.")],
  ilke="Her satırın önceki soruya cevap olup olmadığına bak.",
  veri="Elif: 'What does your father do?' → (III) 'He is forty years old.'", sonuc="III meslek sorusuna yaş ile cevap veriyor.",
  belge=dict(baslik="At break time", satirlar=[["Elif", "Have you got any brothers or sisters?"], ["Yusuf", "(I) Yes, I've got a little sister."],
                                                ["Elif", "How old is she?"], ["Yusuf", "(II) She's six."],
                                                ["Elif", "What does your father do?"], ["Yusuf", "(III) He is forty years old."],
                                                ["Elif", "What's his hobby?"], ["Yusuf", "(IV) He plays the guitar."]]),
  uyaran="diyalog", beceri="dinleme öncesi aile soruları")

# 14
T("K2 En uygun", "zor", "L4", uzun=True,
  kok="You listen to your friend Ece. She says: \"My father works every day. He comes home late and he is always tired. He never has time for his hobby, playing the guitar.\"\n\n**What is the best thing to say to Ece?**",
  dogru="That's a pity. Maybe your family can listen to his music together at the weekend.",
  celd=[("Great! My father plays football with me every Saturday afternoon in the park.", "Kendi babasını anlatır; Ece'nin durumuna duyarsız."),
        ("Your father gets up at seven o'clock and goes to work by bus every day.", "Konuşmada olmayan bilgi; tepki değil."),
        ("I don't like music, so I never listen to the guitar at home or at school.", "Olumsuz, konuyla ilgisiz tepki.")],
  ilke="Dinlediğin duruma (yorgun, hobisine zaman ayıramayan baba) uygun, duyarlı ve öneri içeren cevap ver.",
  veri="Baba hep çalışıyor, hobisine zaman yok.", sonuc="Duyarlı öneri cümlesi en uygundur.",
  uyaran="durum", beceri="dinlediğine duyarlı tepki")

# 15
T("K8 Boşluk doldurma", "kolay", "L2",
  "Kerem and his mother are texting.\n\n**Which of the following completes Kerem's message?**",
  "At the park with Grandpa. We're riding our bikes.",
  [("At home. I'm sleeping in my room.", "Annenin cevabındaki 'Have fun in the park' ile çelişir."),
   ("He's a teacher.", "Yer sorusuna meslek cevabı."),
   ("I get up at seven o'clock.", "Rutin bildirir; soruyla ilgisiz.")],
  "Boşluk önceki soruya cevap vermeli ve sonraki mesajla uyumlu olmalı.",
  "Mum: 'Where are you?' Kerem: '______' Mum: 'OK! Have fun in the park. Come home at six.'", "Park ve büyükbaba cevabı uyar.",
  g=sohbet("anne", "kerem", [("sol", "Hi, Kerem! Where are you?"), ("sag", "______"), ("sol", "OK! Have fun in the park. Come home at six.")]),
  cizim="Anne ile Kerem'in mesajlaşma ekranı; Kerem'in mesajı boş.", uyaran="sohbet ekranı", beceri="mesajı tamamlama")

# 16
T("K3 Olumsuz kök", "kolay", "L1", kt="olumsuz",
  kok="Before listening to a talk about family hobbies, look at the pictures.\n\n**Which word will you <u>NOT</u> probably hear in the talk?**",
  dogru="swimming",
  celd=[("chess", "Resimlerde satranç var."), ("cake", "Resimlerde pasta var."), ("bike", "Resimlerde bisiklet var.")],
  ilke="Dinleme öncesi resimlerden konuyu ve sözcükleri tahmin et.", veri="Resimler: bisiklet, kitap, satranç, pasta.",
  sonuc="Yüzme resimlerde yok.",
  g=ikon_satiri(["bisiklet", "kitap_acik", "satranc", "kek"], ["", "", "", ""], kutulu=True),
  cizim="Dört ikon kartı: bisiklet, kitap, satranç, pasta.", uyaran="resim", beceri="dinleme öncesi tahmin")

# 17
T("K1 Öncüllü", "orta", "L3",
  "Can tells the class about his grandparents' life in the village.\n<i>Can:</i> My grandparents live in a village. My grandfather gets up very early, at six o'clock. He feeds the chickens. My grandmother makes bread every morning. In the evening, they usually watch TV.\n\n"
  "I. Can's grandparents live in the city.\nII. Can's grandmother makes bread in the morning.\nIII. Can's grandfather gets up at six o'clock.\n\n**Which of the statements above are correct?**",
  "II and III",
  [("I only", "'village' bilgisini kaçırma."), ("I and II", "Köy ile şehri karıştırma."), ("III only", "Büyükannenin rutinini atlama.")],
  "Konuşmadaki yer, kişi ve saat bilgilerini ayrı ayrı sına.", "Köyde yaşıyorlar; büyükanne sabah ekmek yapar; büyükbaba 6'da kalkar.", "II ve III doğru.",
  g=sahne(dict(bg="ap_koy", kisiler=[("dede", "yan_duz", 0.3, 0.6), ("nine", "yan_duz", 0.65, 0.58, True)], nesneler=[("tavuk", 0.48, 0.95, 0.14), ("ekmek", 0.78, 0.62, 0.08, "merkez")])),
  cizim="Köyde büyükbaba tavukların yanında, büyükanne elinde ekmekle.", uyaran="resim", beceri="dinlenen metinden ayrıntı")

# 18
T("K7 Sıralama", "orta", "L2",
  "The sentences of a phone call between Ali and his grandmother are mixed up.\nI. I'm fine, thanks. What are you doing, Grandma?\nII. Hello, Ali! How are you?\nIII. Wow! I love your cakes. See you on Sunday!\nIV. I'm making a cake for your visit on Sunday.\n\n**Which is the correct order?**",
  "II – I – IV – III",
  [("I – II – IV – III", "Selamdan önce cevap verme."), ("II – IV – I – III", "Soru sorulmadan etkinlik anlatma."), ("II – I – III – IV", "Tepkiyi bilgiden önce koyma.")],
  "Selam → cevap ve soru → bilgi → tepki ve veda.", "II selam, I cevap+soru, IV pasta, III tepki.", "Sıra II – I – IV – III.",
  uyaran="diyalog", beceri="diyalog sırası")

# 19
T("K13 Görüş değerlendirme", "zor", "L3", kt="görüş",
  kok="Zeynep sends a photo of her family to her friend and says:\n<i>Zeynep:</i> This is my family on Saturday morning. My father is cleaning the floor. My mother is watering the plants. I'm helping her.\n"
  "Four students commented.\n<i>Ali:</i> Zeynep's father is cleaning.\n<i>Can:</i> Zeynep's mother is cooking breakfast.\n<i>Ece:</i> Zeynep is helping her mother.\n<i>Emre:</i> The family is in the park.\n\n**Whose comments are correct?**",
  dogru="Ali and Ece",
  celd=[("Ali and Can", "Annenin etkinliğini karıştırma."), ("Ece and Emre", "Yeri park sanma."), ("Ali, Can and Ece", "Can'ın yorumunu sınamama.")],
  ilke="Her yorumu konuşmayla ve resimle karşılaştır.", veri="Baba süpürüyor, anne çiçek suluyor, Zeynep yardım ediyor; yer ev.",
  sonuc="Ali ve Ece doğru.",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "yan_duz", 0.2, 0.7), ("anne", "yan_duz", 0.62, 0.68, True), ("zeynep", "yan_duz", 0.85, 0.55, True)],
               masa=[(0.455, 0.8, 0.1)],
               nesneler=[("supurge", 0.2547, 0.785, 0.4, "merkez", -31.5), ("saksi_bitki", 0.505, 0.805, 0.11), ("sulama_kabi", 0.572, 0.695, 0.11, "merkez", -22), ("cicek_saksi_pembe", 0.826, 0.752, 0.085, "merkez")],
               ham=[lambda W, H: "".join(K.line(x * W, y * H, (x - 0.004) * W, (y + 0.025) * H, sw=4, color="#4FA3D8") for x, y in [(0.522, 0.69), (0.53, 0.705), (0.514, 0.705)])])),
  cizim="Salonda süpüren baba, çiçek sulayan anne, yardım eden Zeynep.", uyaran="resim", beceri="dinlenen metni yorumlama")

# 20
T("K6 Eşleştirme", "zor", "L4",
  "Four children talk about a family member.\n1. \"She makes delicious soup and bread for us.\"\n2. \"He reads the newspaper every morning with his tea.\"\n3. \"He plays football with me in the park on Saturdays.\"\n4. \"She paints beautiful pictures in her free time.\"\n"
  "a) an artistic aunt  b) a grandpa who likes the news  c) a sporty dad  d) a grandma who loves cooking\n\n**Which of the following is correct?**",
  "1 – d, 2 – b, 3 – c, 4 – a",
  [("1 – a, 2 – b, 3 – c, 4 – d", "Yemek yapan ile resim yapanı ters eşleme."),
   ("1 – d, 2 – c, 3 – b, 4 – a", "Gazete ile futbolu karıştırma."),
   ("1 – b, 2 – d, 3 – c, 4 – a", "Zamir (she/he) uyumuna bakmama.")],
  "İpucu sözcükleri (soup, newspaper, football, paints) ve zamirleri kullanarak eşle.",
  "soup → cooking grandma, newspaper → grandpa, football → sporty dad, paints → artistic aunt.", "1–d, 2–b, 3–c, 4–a.",
  uyaran="metin", beceri="dinlediğini yorumlayıp ilişkilendirme")

# ---------------- OYSS
O("kolay", "L2",
  "Can talks about his family's hobbies on the phone.\n<i>Can:</i> My father rides his bike in the park. My grandmother reads books in the living room.",
  [("Write the hobby of Can's father.", "riding a bike / He rides his bike.", 2, None),
   ("Write where Can's grandmother reads books.", "in the living room", 2, None),
   ("Look at pictures III and IV. Write one sentence about each person's hobby.",
    "Grandpa plays chess. Mum makes/bakes cakes. (Her cümle 2 puan.)", 4, "Yalnız 'Grandpa plays chess' ya da yalnız 'Mum makes cakes' doğruysa 2 puan.")],
  "Resim ve dinleme metninden hobi bilgisi.",
  g=V.kartlar([dict(baslik=e, ikon=ik, renk=r) for e, ik, r in (("I · Dad", "bisiklet", V.MAVI), ("II · Grandma", "kitap_acik", V.YESIL), ("III · Grandpa", "satranc", V.TURUNCU), ("IV · Mum", "kek", V.PEMBE))], sutun=4, ikon_boy=230),
  cizim="Dört hobi kartı: I Dad bisiklet, II Grandma kitap, III Grandpa satranç, IV Mum kek.", uyaran="resim", beceri="dinlenen hobiyi yazma")
O("orta", "L3",
  "Elif's mother talks about her job and her day at the school's career day.\n<i>Mother:</i> I'm a nurse. I work at a hospital. I get up at half past six and I start work at eight. I come home at five o'clock. In the evening, I usually read a book or play the piano.",
  [("Write the job of Elif's mother.", "She is a nurse.", 2, None),
   ("Write the time she starts work and the time she comes home.", "At eight o'clock; at five o'clock.", 4, "İşe başlama (eight) ya da eve gelme (five) saatinden yalnız biri doğruysa 2 puan."),
   ("Write two things she does in the evening.", "She reads a book and plays the piano.", 4, "'reads a book' ya da 'plays the piano'dan yalnız biri yazılmışsa 2 puan.")],
  "Dinleme metninden meslek, saat ve akşam etkinlikleri.",
  g=saatler([(6, 30), (8, 0), (17, 0)], ["gets up", "starts work", "comes home"]),
  cizim="Üç analog saat: 06.30, 08.00, 17.00.", uyaran="resim", beceri="dinlenen rutinden ayrıntı")
O("orta", "L1",
  "You are going to listen to a talk about the Demir family's weekend. Look at the plan first.",
  [("Write what the family does on Saturday morning.", "They play football. / Dad plays football.", 2, None),
   ("Write when the family is free.", "on Sunday afternoon", 2, None),
   ("Write two words you can hear in the talk.", "football, shopping, grandpa, park, Sunday … (her doğru sözcük 2 puan)", 4, "Plandaki etkinliklere uygun yalnız bir sözcük (ör. football) yazılmışsa 2 puan.")],
  "Dinleme öncesi plandan bilgi ve tahmin edilecek sözcükler.",
  g=V.tablo(["Day", "Morning", "Afternoon"], [["Saturday", "ikon:futbol_topu", "ikon:alisveris_sepeti"], ["Sunday", "ikon:dede_on_duz", "free"]], baslik="The Demir Family · Weekend", renk=V.MOR, punto=44),
  cizim="Demir ailesi hafta sonu tablosu: Cmt sabah futbol, öğleden sonra alışveriş; Paz sabah dede ziyareti, öğleden sonra boş.", uyaran="tablo", beceri="dinleme öncesi hazırlık")
O("zor", "L4",
  "Emre talks about his grandfather in a class presentation.\n<i>Emre:</i> My grandfather is seventy years old. He lives with us. Every morning he walks in the park. In the afternoon, he plays chess with me. I love spending time with him because he tells funny stories.",
  [("Write two things Emre's grandfather does every day.", "He walks in the park. He plays chess with Emre.", 4, "'walks in the park' ya da 'plays chess'ten yalnız biri yazılmışsa 2 puan."),
   ("Why does Emre love spending time with his grandfather? Write one sentence.", "Because he tells funny stories.", 2, None),
   ("Now write about a family member you love (2–3 sentences): who, what he/she does, and why you love him/her.",
    "My grandmother lives in Bursa. She makes cakes on Sundays. I love her because she is kind. (Kişi 2 + etkinlik 2 + dil 2.)", 6, "Kişi ve etkinlik yazılmış, gerekçe (because …) yoksa 4; kişi ve etkinlik var ama fiiller -s almamışsa (She make cakes) 3 puan.")],
  "Dinlenen modeli kendi ailesine uyarlayarak yazma.", uyaran="dinleme metni", beceri="dinlediğini kendine uyarlama",
  g=sahne(dict(bg="ap_park", kisiler=[("dede", "yan_duz", 0.35, 0.68), ("emre", "yan_yuruyen", 0.65, 0.56, True)])),
  cizim="Parkta yürüyen büyükbaba ve Emre.")
O("zor", "L4",
  "The students in 5/C ask their families about their favourite free-time activity and make a chart.",
  [("Which activity is the most popular? Write it.", "watching TV (10)", 2, None),
   ("How many families like cycling? Write the number.", "four (4)", 2, None),
   ("What does your family do in its free time? Write one sentence and give a reason.",
    "We go cycling at the weekend because it is fun. (Etkinlik 2 + gerekçe 2.)", 4, "Aile etkinliği yazılmış ama 'because …' gerekçesi yoksa 2 puan.")],
  "Grafikten en çok ve sayı okuma, ardından kişisel bilgi.", uyaran="grafik", beceri="grafik yorumu ve kişisel görüş",
  g=V.grafik(["TV", "Reading", "Gardening", "Cycling"], [10, 8, 6, 4], 12, 2, baslik="5/C Families · Favourite Free-Time Activity", ikonlar=["televizyon", "kitap_acik", "sulama_kabi", "bisiklet"], eksen="families"),
  cizim="5/C aileleri serbest zaman grafiği: TV 10, okuma 8, bahçe 6, bisiklet 4.")
