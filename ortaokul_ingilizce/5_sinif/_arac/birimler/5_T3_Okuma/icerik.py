# 5. sınıf · Theme 3 Personal Life · Okuma (R1–R4) · 20 test + 5 OYSS
exec(open(KOK + "/birimler/_t3ortak.py", encoding="utf-8").read())
B2 = [(0.03, 0.04, 0.38, 0.22), (0.59, 0.04, 0.38, 0.22)]

# 1
T("K2 En uygun", "kolay", "R2",
  "Elif finds a text in an English magazine. She looks quickly at the title and the pictures, but she doesn't read the text.\n\n**What is the text about?**",
  "a student's daily routine",
  [("a student's winter clothes", "Resimlerde kıyafet yok; saat ve günlük işler var."),
   ("a student's best friend", "Başlık ve resimler arkadaş betimlemesi değil."),
   ("a student's favourite sport", "Yalnız tek resme (yok) bakıp genelleme.")],
  "Hızlı bakışta başlık ve resimlerden konu çıkarılır.", "Başlık 'A Day in My Life'; resimler saatler ve günlük işler.", "Konu günlük rutin.",
  g=V.pano("A Day in My Life", [("dis_fircasi", "7:00 ..................................."), ("okul_servisi", "8:00 ..................................."), ("kitap_acik", "4:00 ..................................."), ("yatak_yan", "9:30 ...................................")], mantar=False, renk=V.TURUNCU, punto=46),
  cizim="Dergi sayfası: başlık 'A Day in My Life', saatler ve resimler; metin satırları noktalı (okunmuyor).", uyaran="resim", beceri="göz gezdirerek konu bulma")

# 2
T("K1 Öncüllü", "orta", "R3",
  "Defne writes an e-mail to her new pen friend and sends her photo too.\n\n"
  "I. Defne has got short hair.\nII. Defne wears jeans at weekends.\nIII. Defne wears a uniform at school.\n\n**According to Defne's e-mail, which statements are correct?**",
  "II and III",
  [("I only", "'long red hair' bilgisini yanlış okuma."), ("III only", "Hafta sonu kıyafetini atlama."), ("I and II", "Saç uzunluğunu yanlış okuma; okul kıyafetini atlama.")],
  "Her ifadeyi e-postadaki ilgili cümleyle karşılaştır.", "Uzun kızıl saç; okulda forma; hafta sonu kot ve kırmızı ceket.", "II ve III doğru.",
  belge=dict(baslik="New message", satirlar=[["To", "Sophie"], ["Subject", "Hello from Türkiye!"],
                                              ["", "Hi Sophie! I'm Defne. I'm eleven years old. I've got long red hair and green eyes. I'm tall. At school I wear a uniform, but at weekends I wear jeans and my red jacket. Write soon!"]]),
  g=sahne(dict(bg="ap_park", kisiler=[("defne", "on_el_sallama", 0.5, 0.72)])),
  cizim="Parkta el sallayan Defne (kızıl örgülü saç, kırmızı ceket, kot).", uyaran="e-posta + resim", beceri="e-postada ayrıntı")

# 3
T("K6 Eşleştirme", "orta", "R3",
  "Four students write notes about their clothes for the class newspaper.\n1. I've got a ponytail. I'm wearing a light blue jumper.\n2. I'm wearing a pink dress and pink trainers.\n3. My T-shirt has got green and white stripes.\n4. I'm wearing a red jumper and jeans.\n\n**Which matching of the notes and the pictures (I–IV) is correct?**",
  "1 – II, 2 – IV, 3 – III, 4 – I",
  [("1 – IV, 2 – II, 3 – III, 4 – I", "At kuyruğu ile iki yandan toplu saçı karıştırma."), ("1 – II, 2 – IV, 3 – I, 4 – III", "Çizgili tişört ile kırmızı kazağı karıştırma."),
   ("1 – III, 2 – IV, 3 – II, 4 – I", "Açık mavi kazak ile çizgili tişörtü karıştırma.")],
  "Her nottaki saç ve kıyafet ipucunu resimle eşle.", "I kırmızı kazaklı çocuk, II at kuyruklu açık mavi kazaklı kız, III çizgili tişörtlü çocuk, IV pembe elbiseli kız.",
  "1–II, 2–IV, 3–III, 4–I.",
  g=V.kartlar([dict(baslik=e, kisi=a, poz="on_duz", renk=V.YESIL) for e, a in (("I", "yusuf"), ("II", "zeynep"), ("III", "emre"), ("IV", "ece"))], sutun=4, ikon_boy=360),
  cizim="Dört kart (I–IV): Yusuf, Zeynep, Emre, Ece tam boy.", uyaran="resim", beceri="okuduğunu resimle eşleme")

# 4
T("K8 Boşluk doldurma", "kolay", "R3",
  "Ali and Can are texting on Saturday morning.\n\n**Which of the following completes Can's message?**",
  "I get up at ten o'clock.",
  [("I get up at seven o'clock.", "Ali'nin 'Ten o'clock!' cevabıyla çelişir."), ("I go to school by bus.", "Saat sorusuna cevap değil."),
   ("I'm wearing a purple hoodie.", "Kıyafet bildirir; soruyla ilgisiz.")],
  "Boşluk soruya cevap vermeli ve sonraki mesajla uyumlu olmalı.", "Ali: 'What time do you get up on Sundays?' … Ali: 'Ten o'clock? You're lazy!'",
  "Saat on cümlesi uyar.",
  g=sohbet("ali", "can", [("sol", "What time do you get up on Sundays?"), ("sag", "______"), ("sol", "Ten o'clock? You're lazy! :)")]),
  cizim="Ali ile Can'ın mesajlaşma ekranı; Can'ın mesajı boş.", uyaran="sohbet ekranı", beceri="mesajda rutin bilgisi")

# 5
T("Tip3k Karar", "zor", "R4",
  "Elif wants to go to the cinema with Zeynep next week. She checks her after-school plan and writes a note.\n<i>Elif:</i> Let's go to the cinema after school next week! But I can't go on my activity days, and I've got a dentist appointment on Friday.\n\n**According to the plan and the note, which day can they go to the cinema?**",
  "Wednesday",
  [("Friday", "Plan boş ama dişçi randevusunu atlama."), ("Tuesday", "Futbol gününü boş sanma."), ("Monday", "Kitap kulübü gününü boş sanma.")],
  "İki bilgiyi (plan + not) birlikte kullanarak tek güne ulaş.", "Pzt kitap, Salı futbol, Çarş boş, Perş gitar, Cuma boş ama dişçi.", "Çarşamba.",
  g=program([["kitap_acik", "futbol_topu", None, "gitar", None]], ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], ["After school"], H=520),
  cizim="Haftalık okul sonrası planı: Pzt kitap, Salı futbol, Çarş boş, Perş gitar, Cuma boş.", uyaran="tablo", beceri="okuduğuna göre karar")

# 6
T("K3 Olumsuz kök", "orta", "R3", kt="olumsuz",
  kok="Ali's mother writes about Ali's day for the family album, and Ali adds pictures.\nAli gets up at half past six. He has breakfast at seven o'clock. He goes to school at half past seven. In the afternoon, he does his homework at five o'clock.\n\n**Which of the following is <u>NOT</u> true according to the text?**",
  dogru="Ali has breakfast at half past six.",
  celd=[("Ali gets up at half past six.", "Metinde açıkça var."), ("Ali goes to school at half past seven.", "Metinde ve resimde var."),
        ("Ali does his homework at five o'clock.", "Metinde var.")],
  ilke="Her ifadedeki saati metinle karşılaştır.", veri="6.30 kalkış, 7.00 kahvaltı, 7.30 okul, 5.00 ödev.", sonuc="Kahvaltı 6.30'da değil 7.00'de.",
  g=rutin([(6, 30), (7, 0), (7, 30), (5, 0)], ["yatak_yan", "sut_bardak", "okul_cantasi", "kitap_acik"]),
  cizim="Ali'nin rutin şeridi: 6.30 yatak, 7.00 süt, 7.30 okul çantası, 5.00 kitap.", uyaran="resim", beceri="metinde saat ayrıntısı")

# 7
T("K5 Çok sütunlu", "zor", "R3",
  "A school nurse makes a table about three students' school days.\n\n**According to the table, who gets up the earliest, and who goes to school by car?**",
  ["Ece", "Ali"],
  [(["Kerem", "Ali"], "6.30 ile 7.00'ı karşılaştırmama."), (["Ece", "Kerem"], "Ulaşım sütununu yanlış okuma."), (["Ali", "Ece"], "Sütunları ters okuma.")],
  "İki soruyu tablonun iki sütunuyla ayrı ayrı yanıtla.", "Kerem 7.00 otobüs, Ece 6.30 yürüyerek, Ali 7.30 araba.", "En erken Ece, arabayla Ali.",
  tablo=dict(baslik=["Name", "Gets up", "Goes to bed", "Goes to school"], satirlar=[["Kerem", "7.00", "21.30", "by bus"], ["Ece", "6.30", "21.00", "on foot"], ["Ali", "7.30", "22.00", "by car"]]),
  sutun=["Earliest", "By car"], uyaran="tablo", beceri="tablodan iki bilgi")

# 8
T("K7 Sıralama", "orta", "R2",
  "Ece writes about her Saturday in her diary, but the sentences are mixed up.\na) In the evening she is very tired, so she goes to bed early.\nb) In the morning she brushes her teeth.\nc) In the afternoon she rides her bike in the park.\n\n**Which order of the sentences matches pictures I, II and III?**",
  "b – c – a",
  [("c – b – a", "Sabah ile öğleden sonrayı karıştırma."), ("b – a – c", "Bisiklet ile yatmayı yer değiştirme."), ("a – c – b", "Akşamı başa koyma.")],
  "Cümlelerdeki zaman ifadelerini (morning, afternoon, evening) resimlerle eşle.", "I diş fırçalama, II parkta bisiklet, III uyuma.", "Sıra b – c – a.",
  g=panel([dict(zemin_renk=K.P["acik_mavi"], nesneler=[("lavabo_cocuk", 0.72, 0.97, 0.6)], kisiler=[("ece", "on_dis_fircalayan", 0.35, 0.85)]),
           dict(bg="ap_park", kisiler=[("ece", "yan_bisiklette", 0.5, 0.7)]),
           dict(bg="ap_salon", kisiler=[("ece", "yan_uyuyan", 0.5, 0.55, False, 0.85)])], 3, 1, ["I", "II", "III"], H=640),
  cizim="3 panel: Ece dişini fırçalıyor, parkta bisiklet sürüyor, uyuyor.", uyaran="resim", beceri="olay sırası")

# 9
T("K2 En uygun (grafik)", "orta", "R3", grafik=True,
  kok="The school newspaper asks the students in 5/A: \"How do you go to school?\" and shows the answers in a chart.\n\n**According to the chart, which of the following is correct?**",
  dogru="Most students go to school on foot, and the fewest go by bike.",
  celd=[("Most students go to school by bus, and the fewest go by car.", "Otobüs (10) ile yürüyerek (14)'ü karıştırma."),
        ("Most students go to school by car, and the fewest go on foot.", "Grafiği ters okuma."),
        ("Most students go to school on foot, and the fewest go by car.", "Araba (6) ile bisikleti (4) karıştırma.")],
  ilke="En yüksek ve en kısa sütunu bul.", veri="Otobüs 10, yürüyerek 14, araba 6, bisiklet 4.", sonuc="En çok yürüyerek, en az bisikletle.",
  g=cubuk([10, 14, 6, 4], ["okul_servisi", "spor_ayakkabi", "araba_kirmizi", "bisiklet"], ["by bus", "on foot", "by car", "by bike"], 14, 7),
  cizim="Sütun grafiği: otobüs 10, yürüyerek 14, araba 6, bisiklet 4.", uyaran="grafik", beceri="grafikli metinden bilgi", uzun=True)

# 10
T("K13 Görüş değerlendirme", "zor", "R4", kt="görüş",
  kok="Yusuf writes a blog post about his day.\n\"I get up at seven every day. I always have breakfast: eggs, cheese and milk. I walk to school with my friends. After school, I play football for an hour. I go to bed at half past nine.\"\n"
  "Four students compared themselves with Yusuf.\n<i>Ali:</i> I walk to school too, so Yusuf and I have the same way to school.\n<i>Ece:</i> I go to bed at ten, so I go to bed later than Yusuf.\n<i>Can:</i> I get up at half past seven, so I get up earlier than Yusuf.\n<i>Elif:</i> I never have breakfast, so I have the same morning as Yusuf.\n\n**Whose comments are correct?**",
  dogru="Ali and Ece",
  celd=[("Ali and Can", "7.30'u 7.00'dan erken sanma."), ("Ece and Elif", "'always have breakfast' bilgisini atlama."), ("Ali, Ece and Can", "Can'ın karşılaştırmasını sınamama.")],
  ilke="Her öğrencinin cümlesini metindeki bilgiyle karşılaştır.", veri="Yusuf 7.00 kalkar, her gün kahvaltı eder, yürüyerek gider, 9.30'da yatar.",
  sonuc="Ali ve Ece doğru.", uyaran="blog yazısı", beceri="okuduğunu kendine uyarlama")

# 11
T("K9 D/Y dizisi", "orta", "R3",
  "Before the school trip, the teacher puts a notice on the board with pictures of things to bring.\n\n1. Students can wear sandals on the trip.\n2. Students need a hat.\n3. It can be cold in the evening.\n4. Students should bring a jacket.\n\n**According to the notice, which shows True (T) and False (F) for the sentences in order?**",
  "F – T – T – T",
  [("T – T – T – T", "'Don't wear sandals' olumsuzluğunu atlama."), ("F – T – F – T", "Akşam soğuk olabileceğini kaçırma."), ("F – F – T – T", "Şapka bilgisini kaçırma.")],
  "Her cümleyi duyurudaki ilgili yönergeyle karşılaştır.", "Rahat ayakkabı, şapka ve güneş gözlüğü getir, sandalet giyme, ceket getir.", "Sıra F – T – T – T.",
  belge=dict(baslik="SCHOOL TRIP: WHAT TO WEAR", satirlar=[["", "Wear comfortable trainers. Don't wear sandals."], ["", "Bring a hat and sunglasses. It's sunny in the afternoon."],
                                                          ["", "Bring a jacket. It can be cold in the evening."]]),
  g=ikon_satiri(["spor_ayakkabi", "gunes_sapkasi", "gunes_gozlugu", "mont"], ["", "", "", ""], H=420),
  cizim="Gezi için eşya kartları: spor ayakkabı, şapka, güneş gözlüğü, mont.", uyaran="duyuru + resim", beceri="duyuruda D/Y")

# 12
T("K10 Hata bulma", "orta", "R1", kt="olumsuz",
  kok="Elif writes about her grandfather for a family project and adds his photo.\nMy grandfather is a kind man. (I) He has got grey hair and a white moustache. (II) He wears a cap every day. (III) Penguins live in very cold places. (IV) He likes his brown vest very much.\n\n**Which sentence does <u>NOT</u> belong in the text?**",
  dogru="III",
  celd=[("I", "Dedenin görünüşü; konuya uygun."), ("II", "Dedenin kıyafeti; konuya uygun."), ("IV", "Dedenin yeleği; konuya uygun.")],
  ilke="Metnin konusu (dedenin görünüşü) ile ilgisiz cümleyi bul.", veri="(III) penguenlerden söz ediyor.", sonuc="III konudan kopuk.",
  g=sahne(dict(bg="ap_salon", kisiler=[("dede", "on_duz", 0.5, 0.75)])),
  cizim="Oturma odasında kasketli, bıyıklı, kahverengi yelekli dede.", uyaran="metin + resim", beceri="metnin konusunu belirleme")

# 13
T("K2 En uygun", "zor", "R4", uzun=True,
  kok="Can writes a post on the class blog.\n\"I go to bed at midnight because I watch TV a lot. In the morning I can't get up, and I'm always late for school. I don't have time for breakfast.\"\n\n**Which comment is the best for Can's post?**",
  dogru="Turn off the TV early and go to bed at half past nine. Then you can have breakfast and be on time.",
  celd=[("I've got long brown hair and I usually wear a blue jumper and black trousers to school.", "Kendini betimler; Can'ın sorununa yanıt değil."),
        ("Watch TV until two o'clock and don't have breakfast. It's fun to be late for school.", "Sorunu büyütür; mantıksız."),
        ("My favourite clothes are my red trainers and my yellow raincoat. I wear them when it rains.", "Kıyafet; konu dışı.")],
  ilke="Okuduğun sorunu çözen öneriyi seç.", veri="Geç yatma, geç kalma, kahvaltı yapamama.", sonuc="Erken yatmayı öneren yorum en uygunu.",
  uyaran="blog yazısı", beceri="okuduğuna tepki verme")

# 14
T("Görsel seçenek", "kolay", "R3",
  "On a snowy day, Ece sends a message to her friend.\n\"It's snowy today! I'm wearing these on my hands. They are red and very warm.\"\n\n**Which picture shows Ece's clothes?**",
  "II",
  [("I", "Çorap ayağa giyilir."), ("III", "Bere başa giyilir."), ("IV", "Güneş gözlüğü göze takılır ve kışlık değil.")],
  "'on my hands' ve 'red, warm' ipuçları eldiveni gösterir.", "I çorap, II kırmızı eldiven, III bere, IV güneş gözlüğü.", "Cevap II.",
  g=ikon_satiri(["corap", "eldiven_kis", "bere", "gunes_gozlugu"], ["I", "II", "III", "IV"]),
  cizim="4 kart: çorap, kırmızı eldiven, bere, güneş gözlüğü (I–IV).", uyaran="resim", beceri="okuduğunu resimle eşleme")

# 15
T("K3 Olumsuz kök", "kolay", "R1", kt="olumsuz",
  kok="Before reading a text called <b>Getting Ready for Winter</b>, look at the pictures.\n\n**Which word will <u>NOT</u> probably be in the text?**",
  dogru="swimsuit",
  celd=[("coat", "Resimde mont var."), ("scarf", "Resimde atkı var."), ("boots", "Resimde bot var.")],
  ilke="Başlık ve resimlerden metinde geçecek sözcükleri tahmin et.", veri="Mont, atkı, bere, bot.", sonuc="Mayo kışla ilgisiz.",
  g=ikon_satiri(["mont", "atki", "bere", "bot"], ["", "", "", ""], H=420),
  cizim="Kışlık eşya kartları: mont, atkı, bere, bot.", uyaran="resim", beceri="okuma öncesi tahmin")

# 16
T("K6 Eşleştirme", "orta", "R2",
  "The class magazine has four short texts, but the titles are missing.\n1. I get up at seven. I wash my face and have breakfast.\n2. My favourite jumper is yellow. I wear it with my black jeans.\n3. My best friend is short. She has got curly hair and big brown eyes.\n4. On Saturdays I visit my grandma, and on Sundays I play football.\n"
  "a) My Weekend  b) My Morning  c) My Favourite Clothes  d) My Best Friend\n\n**Which matching of the texts and the titles is correct?**",
  "1 – b, 2 – c, 3 – d, 4 – a",
  [("1 – a, 2 – c, 3 – d, 4 – b", "Sabah ile hafta sonunu karıştırma."), ("1 – b, 2 – d, 3 – c, 4 – a", "Kıyafet ile arkadaş betimlemesini karıştırma."),
   ("1 – b, 2 – c, 3 – a, 4 – d", "Hafta sonu metnini arkadaş sanma.")],
  "Hızlı okumada her metnin ana fikrini başlıkla eşle.", "1 sabah rutini, 2 kıyafet, 3 arkadaş betimlemesi, 4 hafta sonu.", "1–b, 2–c, 3–d, 4–a.",
  uyaran="metin", beceri="göz gezdirerek başlık eşleme")

# 17
T("K8 Boşluk doldurma", "orta", "R3",
  "It's a sunny day in the park. Ece and her mum are talking.\n\n**Which of the following completes Mum's words?**",
  "Don't forget your sun hat!",
  [("Put on your coat and gloves!", "Sıcak güneşli havaya uymaz."), ("Go to bed early!", "Ece'nin şapka cevabıyla bağlantısız."), ("Brush your teeth!", "Ece'nin cevabıyla uyumsuz.")],
  "Boşluk, hava durumuyla ve Ece'nin cevabıyla uyumlu olmalı.", "Anne: 'It's sunny and hot today. ______' Ece: 'OK, Mum. I'm wearing my sun hat.'",
  "Şapka hatırlatması uyar.",
  g=sahne(dict(bg="ap_park", kisiler=[("anne", "yan_gosteren", 0.3, 0.72), ("ece", "on_duz", 0.7, 0.55)], balon=[(*B2[0], 0.3, 0.4), (*B2[1], 0.7, 0.45)]),
          [balon(*B2[0], "It's sunny and hot today. ______"), balon(*B2[1], "OK, Mum. I'm wearing my sun hat.")]),
  cizim="Parkta anne ve Ece; iki balon (annenin balonunda boşluk).", uyaran="resim", beceri="diyalog tamamlama")

# 18
T("K1 Öncüllü", "zor", "R3",
  "Can makes a plan for weekdays and the weekend.\n\nI. Can reads books on weekday afternoons.\nII. Can goes to school by bus at the weekend.\nIII. Can plays football on weekend afternoons.\n\n**According to Can's plan, which statements are correct?**",
  "I and III",
  [("I only", "Hafta sonu öğleden sonrasını atlama."), ("II and III", "Hafta sonu satırında servis olmadığını görmeme."), ("I, II and III", "Satırları karıştırma.")],
  "Satır (weekdays/weekend) ve sütunu (morning/afternoon/evening) birlikte oku.",
  "Hafta içi: servis, kitap, TV · Hafta sonu: bisiklet, futbol, kitap.", "I ve III doğru.",
  g=program([["okul_servisi", "kitap_acik", "televizyon"], ["bisiklet", "futbol_topu", "kitap_acik"]], ["Morning", "Afternoon", "Evening"], ["Weekdays", "Weekend"], H=760),
  cizim="Can'ın planı: hafta içi servis/kitap/TV, hafta sonu bisiklet/futbol/kitap.", uyaran="tablo", beceri="tablodan çıkarım")

# 19
T("K7 Sıralama", "kolay", "R2",
  "The parts of Defne's letter to her grandma are mixed up.\nI. Love, Defne\nII. Dear Grandma,\nIII. I'm fine. I get up early every day and walk to school.\nIV. How are you?\n\n**Which is the correct order of Defne's letter?**",
  "II – IV – III – I",
  [("II – III – IV – I", "Hal hatır sorusunu cevaptan sonra koyma."), ("IV – II – III – I", "Hitabı başa koymama."), ("II – IV – I – III", "Kapanışı ortaya koyma.")],
  "Mektup: hitap → hal hatır → içerik → kapanış.", "II hitap, IV soru, III içerik, I kapanış.", "Sıra II – IV – III – I.",
  uyaran="mektup", beceri="mektup düzeni")

# 20
T("K2 En uygun", "kolay", "R1",
  "Zeynep's English book has a picture before a new text.\n\n**What is the text probably about?**",
  "things we need on a rainy day",
  [("a birthday party", "Resimde parti öğesi yok."), ("a football match", "Resimde top ya da saha yok."), ("a trip to the beach", "Yağmurlu sokakla çelişir.")],
  "Okuma öncesi resimden konuyu tahmin et.", "Sokakta şemsiyeli, yağmurluklu çocuk.", "Konu yağmurlu günde gerekenler.",
  g=sahne(dict(bg="ap_sokak", kisiler=[("ece", "yan_semsiyeli", 0.5, 0.7)])),
  cizim="Sokakta şemsiyeli Ece.", uyaran="resim", beceri="okuma öncesi tahmin")

# ---------------- OYSS
O("kolay", "R3",
  "Defne writes an e-mail to her new pen friend, Sophie.",
  [("Write Defne's hair and eye colour.", "Her hair is red. Her eyes are green.", 4, "'red hair' ya da 'green eyes' bilgilerinden yalnız biri doğruysa 2 puan."),
   ("Write what Defne wears at weekends.", "She wears jeans and a red jacket.", 3, "'jeans' ve 'red jacket'ten yalnız biri yazılmışsa 1 puan."),
   ("Write one sentence about your hair or eyes.", "I've got short black hair. / My eyes are brown.", 3, "Saç ya da göz bilgisi var ama 'have got/are' yapısı hatalıysa 1 puan.")],
  "E-postadan betimleme bilgisi bulma ve kendini betimleme.",
  g=V.eposta("Defne", "Sophie", "Hello from Türkiye!", ["Hi Sophie!", "I'm Defne. I'm eleven years old.", "I've got long red hair and green eyes. I'm tall.", "At school I wear a uniform, but at weekends", "I wear jeans and my red jacket.", "Write soon! Defne"], ikonlar=("mont",)), cizim="Defne'nin Sophie'ye e-postası: yaş, saç-göz, boy, okul ve hafta sonu kıyafeti.", uyaran="e-posta", beceri="e-postada ayrıntı")
O("orta", "R3",
  "A school nurse makes a table about three students' school days.",
  [("Who goes to school on foot? Write the name.", "Ece", 2, None),
   ("What time does Ali go to bed? Write it.", "At ten o'clock (22.00).", 2, None),
   ("Write two sentences about Kerem's day.", "Kerem gets up at seven. He goes to school by bus. (Her cümle 2 puan.)", 4, "Kerem'in kalkış saati (7.00) ya da otobüsle gitmesinden yalnız biri doğru cümleyle verilmişse 2 puan.")],
  "Tablodan bilgi bulma ve cümle kurma.",
  tablo=dict(baslik=["Name", "Gets up", "Goes to bed", "Goes to school"], satirlar=[["Kerem", "7.00", "21.30", "by bus"], ["Ece", "6.30", "21.00", "on foot"], ["Ali", "7.30", "22.00", "by car"]]),
  uyaran="tablo", beceri="tablodan bilgi")
O("orta", "R2",
  "Ece draws three pictures of her Saturday for her diary.",
  [("Write a title for the pictures.", "Ece's Saturday / My Saturday / A Busy Saturday", 2, None),
   ("Write one sentence for each picture (I, II, III).", "I: She brushes her teeth in the morning. II: She rides her bike in the park. III: She goes to bed early. (Her cümle 2 puan.)", 6, "I, II, III resimleri için (brushes her teeth, rides her bike, goes to bed) her doğru cümle 2 puan.")],
  "Resimlerden ana fikir ve olay sırası.",
  g=V.zaman_seridi([(None, "dis_fircasi", "I · morning"), (None, "bisiklet", "II · afternoon"), (None, "yatak_yan", "III · evening")], baslik="Ece's Saturday", renk=V.PEMBE, H=640, ikon_oran=0.55),
  cizim="Ece'nin cumartesi şeridi: I sabah diş fırçası, II öğleden sonra bisiklet, III akşam yatak.", uyaran="resim", beceri="göz gezdirme")
O("zor", "R4",
  "Can writes a post on the class blog.\n\"I go to bed at midnight because I watch TV a lot. In the morning I can't get up, and I'm always late for school. I don't have time for breakfast.\"",
  [("Why is Can late for school? Write the reason.", "Because he goes to bed at midnight / he watches TV a lot.", 3, "Yalnız 'he watches TV' yazılmış, geç yatma (midnight) bağlantısı kurulmamışsa 1 puan."),
   ("Write a comment for Can's post. Give two pieces of advice.", "Don't watch TV at night. Go to bed early and have breakfast. (Her öneri 2 + dil 1 puan.)", 5, "'Go to bed early', 'Don't watch TV at night', 'Have breakfast' önerilerinden yalnız biri doğruysa 2 puan.")],
  "Okuduğu sorunu bulup öneri yazma.", uyaran="blog yazısı", beceri="okuduğuna tepki")
O("zor", "R3",
  "The school newspaper shows how the students in 5/A go to school.",
  [("How many students go to school by bus? Write the number.", "Ten (10).", 2, None),
   ("Write one sentence to compare 'by car' and 'by bike'.", "More students go to school by car than by bike.", 3, "'by car' ile 'by bike' doğru karşılaştırılmış ama 'more … than' yapısı hatalıysa 1 puan."),
   ("How do you go to school? Write one sentence.", "I go to school on foot / by bus.", 3, None)],
  "Grafikten bilgi ve kişisel cevap.",
  g=V.grafik(["by bus", "on foot", "by car", "by bike"], [10, 14, 6, 4], 14, 2, baslik="5/A · How do you go to school?", ikonlar=["okul_servisi", "spor_ayakkabi", "araba_kirmizi", "bisiklet"]),
  cizim="5/A okula ulaşım grafiği: otobüs 10, yürüyerek 14, araba 6, bisiklet 4.", uyaran="grafik", beceri="grafik okuma")
