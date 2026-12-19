# 5. sınıf · Theme 3 Personal Life · Dinleme (L1–L4) · 20 test + 5 OYSS (dinleme metni kâğıtta verilir)
exec(open(KOK + "/birimler/_t3ortak.py", encoding="utf-8").read())
B2 = [(0.03, 0.04, 0.38, 0.22), (0.59, 0.04, 0.38, 0.22)]

# 1
T("K2 En uygun", "kolay", "L3",
  "Mert is talking about his best friend on the school radio.\n<i>Mert:</i> My best friend has got curly black hair and glasses. Today he is wearing a purple hoodie and jeans.\n\n**Which picture shows Mert's best friend?**",
  "III",
  [("I", "Kot pantolona bakıp gözlük ve kıvırcık saç ipucunu atlama."),
   ("II", "Konuşmacının erkek arkadaşından söz ettiğini ve gözlüğü atlama."),
   ("IV", "Siyah saça bakıp kıvırcık saç ve gözlüğü atlama.")],
  "Fiziksel özellik (kıvırcık siyah saç, gözlük) ve kıyafet (mor kapüşonlu) birlikte kullanılır.",
  "I turuncu tişörtlü düz saçlı çocuk, II pembe elbiseli kız, III gözlüklü kıvırcık saçlı mor kapüşonlu çocuk, IV yeşil hırkalı kız.", "Cevap III.",
  g=dizi([("ali", "on_duz"), ("ece", "on_duz"), ("can", "on_duz"), ("ayse", "on_duz")], ["I", "II", "III", "IV"]),
  cizim="Dört öğrenci yan yana (I–IV): Ali, Ece, Can, Ayşe.", uyaran="resim", beceri="betimlemeyi resimle eşleme")

# 2
T("K6 Eşleştirme", "orta", "L2",
  "On the first day of a school trip, four students introduce themselves on the bus.\n1. \"I'm wearing a striped T-shirt and beige trousers.\"\n2. \"I've got long red hair. I'm wearing a red jacket.\"\n3. \"I'm wearing a yellow jumper and a red hairband.\"\n4. \"I've got very short hair. My T-shirt is blue.\"\n\n**Which matching of the speakers and the pictures (I–IV) is correct?**",
  "1 – II, 2 – III, 3 – I, 4 – IV",
  [("1 – II, 2 – I, 3 – III, 4 – IV", "Kırmızı ceketi kırmızı saç bandıyla karıştırma."),
   ("1 – IV, 2 – III, 3 – I, 4 – II", "Çizgili tişört ile mavi tişörtü karıştırma."),
   ("1 – II, 2 – III, 3 – IV, 4 – I", "Sarı kazak ile mavi tişörtü ters eşleme.")],
  "Her konuşmacının kıyafet ve saç ipucunu resimle eşle.",
  "I sarı kazaklı saç bantlı kız, II çizgili tişörtlü çocuk, III kızıl saçlı kırmızı ceketli kız, IV mavi tişörtlü kısa saçlı çocuk.",
  "1–II, 2–III, 3–I, 4–IV.",
  g=V.kartlar([dict(baslik=e, kisi=a, poz="on_duz", renk=r) for e, a, r in (("I", "elif", V.TURUNCU), ("II", "emre", V.YESIL), ("III", "defne", V.KIRMIZI), ("IV", "kerem", V.MAVI))], sutun=4, ikon_boy=330),
  cizim="Dört kart (I–IV): Elif, Emre, Defne, Kerem tam boy.", uyaran="resim", beceri="konuşmacıyı resimle eşleme")

# 3
T("K1 Öncüllü", "orta", "L3",
  "Zeynep tells the class about her daily routine. Her routine is also on a poster.\n<i>Zeynep:</i> I get up at seven o'clock and brush my teeth. I go to school by school bus at half past seven. I have lunch at half past twelve. I go to bed at nine o'clock in the evening.\n\n"
  "I. Zeynep brushes her teeth at seven o'clock.\nII. Zeynep has lunch at half past one.\nIII. Zeynep goes to school at half past seven.\n\n**Which statements are correct about Zeynep's routine?**",
  "I and III",
  [("I only", "Okula gidiş saatini (7.30) atlama."),
   ("II and III", "Öğle yemeği saatini yanlış okuma (12.30)."),
   ("I, II and III", "'half past twelve' ile 'half past one'ı karıştırma.")],
  "Her ifadedeki saati konuşmayla ve saat kadranıyla karşılaştır.", "7.00 diş fırçalama, 7.30 servis, 12.30 öğle yemeği, 9.00 yatma.",
  "I ve III doğru.",
  g=rutin([(7, 0), (7, 30), (12, 30), (9, 0)], ["dis_fircasi", "okul_servisi", "sandvic", "yatak_yan"], gece=[3]),
  cizim="Günlük rutin şeridi: 7.00 diş fırçası, 7.30 okul servisi, 12.30 sandviç, 9.00 yatak (analog saatler).", uyaran="resim", beceri="günlük rutinde saat bilgisi")

# 4
T("K8 Boşluk doldurma", "kolay", "L3",
  "It is a cold winter morning. Kerem is talking to his mother. Look at the picture.\n\n**Which of the following completes Kerem's answer?**",
  "OK, Mum. I'm wearing my coat, my scarf and my gloves.",
  [("OK, Mum. I'm wearing my shorts and my sandals.", "Soğuk havada yazlık kıyafet; resimle ve 'cold' ile çelişir."),
   ("I get up at seven o'clock every day.", "Rutin bildirir; annenin uyarısına cevap değil."),
   ("I've got short hair and brown eyes.", "Fiziksel betimleme; duruma uygun değil.")],
  "Soğuk hava uyarısına kışlık giysilerle uygun cevap verilir.",
  "Anne: 'It's very cold today. Put on warm clothes!' Kerem: '______'", "Mont, atkı ve eldiven resimle uyumludur.",
  g=sahne(dict(bg="ap_sokak", kisiler=[("anne", "yan_gosteren", 0.3, 0.72), ("kerem", "on_montlu_bereli", 0.68, 0.55)], balon=[(*B2[0], 0.3, 0.4), (*B2[1], 0.68, 0.45)]),
          [balon(*B2[0], "It's very cold today. Put on warm clothes!"), balon(*B2[1], "______")]),
  cizim="Sokakta anne ve mont, bere, atkı, eldivenli Kerem; iki balon.", uyaran="resim", beceri="kıyafetle ilgili diyalog")

# 5
T("Tip3k Karar", "zor", "L4",
  "Defne wants to call her friend Ece. She listens to Ece's voice message and looks at Ece's afternoon plan.\n<i>Ece:</i> Hi Defne! I'm busy this afternoon. I do my homework at four and I play football at five. I watch TV at six. I'm free then! I have dinner with my family at seven.\n\n**When can Defne call Ece?**",
  "at six o'clock",
  [("at four o'clock", "Ödev saatini boş saat sanma."),
   ("at five o'clock", "Futbol saatini boş saat sanma."),
   ("at seven o'clock", "Akşam yemeği saatini seçme; 'I'm free then' ifadesini atlama.")],
  "Mesajdaki 'I'm free then' ifadesinin hangi saate ait olduğunu bul.", "4.00 ödev, 5.00 futbol, 6.00 TV (boş), 7.00 akşam yemeği.",
  "Defne saat altıda arayabilir.",
  g=rutin([(4, 0), (5, 0), (6, 0), (7, 0)], ["kitap_acik", "futbol_topu", "televizyon", "corba_kase"]),
  cizim="Öğleden sonra planı: 4.00 kitap, 5.00 futbol, 6.00 televizyon, 7.00 çorba.", uyaran="resim", beceri="dinlediğine göre karar")

# 6
T("K3 Olumsuz kök", "orta", "L3", kt="olumsuz",
  kok="Yusuf introduces himself in a video for his new pen friend.\n<i>Yusuf:</i> Hello! I'm Yusuf. I've got short hair. Today I'm wearing a red jumper and jeans.\n\n**Which of the following is <u>NOT</u> true about Yusuf?**",
  dogru="He is wearing glasses and a hat.",
  celd=[("He has got short hair.", "Hem resimde hem konuşmada var."),
        ("He is wearing a red jumper.", "Konuşmada ve resimde var."),
        ("He is wearing jeans.", "Konuşmada ve resimde var.")],
  ilke="Her ifadeyi resimle ve konuşmayla sına.", veri="Yusuf: kısa saç, kırmızı kazak, kot; gözlük ve şapka yok.", sonuc="Gözlük ve şapka yanlış.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("yusuf", "on_el_sallayan", 0.5, 0.72)])),
  cizim="Okul bahçesinde el sallayan Yusuf (kırmızı kazak, kot).", uyaran="resim", beceri="betimlemeyi doğrulama")

# 7
T("K5 Çok sütunlu", "zor", "L2",
  "The table shows the winter clothes of four students (✓ = has got it). The rows from top to bottom are Ali, Zeynep, Kerem and Ece. Listen to two of them.\n<i>Speaker 1:</i> I've got a hat and a scarf, but I haven't got gloves.\n<i>Speaker 2:</i> I've got only sunglasses.\n\n**Who are the speakers?**",
  ["Ali", "Kerem"],
  [(["Zeynep", "Kerem"], "Zeynep'te eldiven de var; 'haven't got gloves' bilgisini atlama."),
   (["Ali", "Ece"], "Ece'de atkı da var; 'only' sözcüğünü atlama."),
   (["Zeynep", "Ece"], "İki konuşmacıyı da olumsuz bilgiyi atlayarak bulma.")],
  "Her konuşmacının 'has / hasn't got' bilgisini satırlarla tek tek karşılaştır.",
  "Ali: şapka, atkı · Zeynep: şapka, atkı, eldiven · Kerem: güneş gözlüğü · Ece: atkı, güneş gözlüğü.", "Konuşmacı 1 Ali, konuşmacı 2 Kerem.",
  g=sahne(dict(ham=[lambda W, H: K.tablo_genel(W, H, ["ali", "zeynep", "kerem", "ece"], 4,
                                                 [["tik", "tik", "carpi", "carpi"], ["tik", "tik", "tik", "carpi"], ["carpi", "carpi", "carpi", "tik"], ["carpi", "tik", "carpi", "tik"]],
                                                 ["sapka", "atki", "eldiven_kis", "gunes_gozlugu"])])),
  sutun=["Speaker 1", "Speaker 2"], grafik=False,
  cizim="4 öğrenci portresi × 4 giysi ikonu (şapka, atkı, eldiven, güneş gözlüğü) tik/çarpı tablosu.", uyaran="tablo", beceri="dinlediğini tabloyla eşleme")

# 8
T("K7 Sıralama", "orta", "L2",
  "Kerem talks about his afternoon and evening. The sentences are mixed up.\na) I have dinner with my family.\nb) I ride my bike in the park.\nc) I go to bed at half past nine.\nd) After school, I read my books and do my homework.\n\n**Which order of the sentences matches pictures I, II, III and IV?**",
  "d – b – a – c",
  [("b – d – a – c", "Ödev ile parkı yer değiştirme."), ("d – a – b – c", "Akşam yemeğini parktan önce koyma."), ("d – b – c – a", "Yatmayı yemekten önce koyma.")],
  "Her cümleyi resimdeki eylemle (ödev, bisiklet, akşam yemeği, uyku) eşle.", "I kitap okuyan, II bisiklet süren, III yemek yiyen, IV uyuyan Kerem.",
  "Sıra d – b – a – c.",
  g=panel([dict(bg="ap_salon", kisiler=[("kerem", "yan_oturan", 0.45, 0.6, False, 0.92)], nesneler=[("kitap_acik", 0.6, 0.6, 0.12, "merkez")]),
           dict(bg="ap_park", kisiler=[("kerem", "yan_bisiklette", 0.5, 0.7)]),
           dict(bg="ap_mutfak", kisiler=[("kerem", "yan_yemek_yiyen", 0.45, 0.8)]),
           dict(bg="ap_salon", kisiler=[("kerem", "yan_uyuyan", 0.5, 0.55, False, 0.85)])], 4, 1, ["I", "II", "III", "IV"], H=560),
  cizim="4 panel: kitap okuma/ödev, parkta bisiklet, akşam yemeği, uyku.", uyaran="resim", beceri="olay sırasını kurma")

# 9
T("K2 En uygun (grafik)", "orta", "L4", grafik=True,
  kok="Mr. Aksoy asked the students in 5/C: \"What time do you go to bed?\" The chart shows their answers. Then he said:\n<i>Mr. Aksoy:</i> Most students in our class go to bed at ______.\n\n**Which of the following completes his sentence?**",
  dogru="half past nine",
  celd=[("nine o'clock", "İkinci en yüksek sütunu seçme."),
        ("ten o'clock", "Saat kadranını yanlış okuma."),
        ("half past ten", "En kısa sütunu en çok sanma.")],
  ilke="En yüksek sütunun altındaki saati oku.", veri="9.00: 8, 9.30: 12, 10.00: 6, 10.30: 2 öğrenci.", sonuc="En çok öğrenci 9.30'da yatıyor.",
  g=cubuk([8, 12, 6, 2], ["saat_9", "saat_9_30", "saat_10", "saat_10_30"], ["9.00", "9.30", "10.00", "10.30"], 12, 6),
  cizim="Sütun grafiği; x ekseninde analog saatler (9.00, 9.30, 10.00, 10.30), değerler 8, 12, 6, 2.", uyaran="grafik", beceri="grafikten rutin bilgisi")

# 10
T("K13 Görüş değerlendirme", "zor", "L4", kt="görüş", grafik=True,
  kok="The chart shows the favourite weekend activities of the students in 5/B: playing football, watching TV, reading books and riding a bike. Four students commented on it.\n"
  "<i>Ece:</i> Playing football is the most popular activity.\n<i>Kerem:</i> Reading and riding a bike are equally popular.\n<i>Yusuf:</i> Half of the students like watching TV.\n<i>Ayşe:</i> More students like reading than playing football.\n\n**Whose comments are correct?**",
  dogru="Ece and Kerem",
  celd=[("Kerem and Yusuf", "%20'yi yarı sanma."), ("Ece and Ayşe", "%25 ile %30'u karşılaştırmama."), ("Ece, Kerem and Ayşe", "Ayşe'nin yorumunu sınamama.")],
  ilke="Her yorumu yüzdelerle tek tek sına.", veri="Futbol %30, TV %20, kitap %25, bisiklet %25.",
  sonuc="Ece (30 en çok) ve Kerem (25 = 25) doğru; Yusuf ve Ayşe yanlış.",
  g=pasta([30, 20, 25, 25], ["futbol_topu", "televizyon", "kitap_acik", "bisiklet"]),
  cizim="Daire grafiği: futbol %30, TV %20, kitap %25, bisiklet %25 (ikonlu).", uyaran="grafik", beceri="grafikle yorum sınama")

# 11
T("K9 D/Y dizisi", "orta", "L3",
  "Ayşe sends a voice message and a photo to her new classmates.\n<i>Ayşe:</i> Hi, I'm Ayşe. I've got short black hair and brown eyes. Today I'm wearing a green cardigan and a brown skirt. I go to school on foot every day.\n\n"
  "1. Ayşe has got long hair.\n2. Ayşe is wearing a skirt.\n3. Her cardigan is green.\n4. Ayşe goes to school by bus.\n\n**According to Ayşe's message, which shows True (T) and False (F) for the sentences in order?**",
  "F – T – T – F",
  [("T – T – T – F", "'short hair' bilgisini atlama."), ("F – T – F – F", "Hırka rengini kaçırma."), ("F – T – T – T", "'on foot' ile 'by bus'ı karıştırma.")],
  "Her cümleyi konuşma ve resimle karşılaştır.", "Kısa siyah saç, yeşil hırka, kahverengi etek, okula yürüyerek.", "Sıra F – T – T – F.",
  g=sahne(dict(bg="ap_okul_bahce", kisiler=[("ayse", "on_duz", 0.5, 0.72)])),
  cizim="Okul bahçesinde Ayşe (kısa siyah saç, yeşil hırka, kahverengi etek).", uyaran="resim", beceri="dinlenen betimlemede D/Y")

# 12
T("K10 Hata bulma", "orta", "L1", kt="olumsuz",
  kok="Before a listening activity, the teacher asks Elif about her best friend. Read the conversation.\n\n**Which line does <u>NOT</u> fit the conversation?**",
  dogru="IV",
  celd=[("I", "Boy sorusuna uygun cevap."), ("II", "Göz rengi sorusuna uygun cevap."), ("III", "Saç sorusuna uygun cevap.")],
  ilke="Her cevabın kendinden önceki soruya uyup uymadığına bak.", veri="Teacher: 'What is she wearing today?' → (IV) 'She gets up at seven.'",
  sonuc="IV soruya cevap vermiyor.",
  belge=dict(baslik="My best friend", satirlar=[["Teacher", "Is your best friend tall or short, Elif?"], ["Elif", "(I) She is tall."],
                                                  ["Teacher", "What colour are her eyes?"], ["Elif", "(II) They are green."],
                                                  ["Teacher", "Has she got long hair?"], ["Elif", "(III) Yes, she has. It's long and curly."],
                                                  ["Teacher", "What is she wearing today?"], ["Elif", "(IV) She gets up at seven."]]),
  uyaran="diyalog", beceri="dinleme öncesi betimleme soruları")

# 13
T("K2 En uygun", "zor", "L4", uzun=True,
  kok="It is snowing. Your friend Emre calls you and says: \"I'm going to the park now. I'm wearing a T-shirt and shorts. Oh, I'm cold!\"\n\n**What is the best answer for Emre?**",
  dogru="It's very cold today. Put on your coat, your scarf and your gloves before you go out.",
  celd=[("Wear your T-shirt and shorts. It's hot and sunny today, so go swimming.", "Karlı havayla çelişir."),
        ("I get up at seven o'clock and I have breakfast with my family every day.", "Rutin anlatır; Emre'nin sorununa yanıt değil."),
        ("My sister has got long hair and green eyes, and she is very tall.", "Betimleme; duruma uygun değil.")],
  ilke="Dinlediğin sorunu (soğukta ince giysi) çözen öneriyi seç.", veri="Kar yağıyor; Emre tişört ve şortla dışarı çıkıyor; üşüyor.",
  sonuc="Kalın giysileri öneren cevap en uygunudur.", uyaran="durum", beceri="dinlediğine göre öneri")

# 14
T("K8 Boşluk doldurma", "kolay", "L2",
  "Elif and Zeynep are texting about Sunday mornings.\n\n**Which of the following completes Zeynep's message?**",
  "I usually get up at nine o'clock.",
  [("I usually get up at seven o'clock.", "Elif'in 'Nine!' yanıtıyla çelişir."),
   ("I'm wearing a red skirt.", "Kıyafet; soruya cevap değil."),
   ("I've got green eyes.", "Betimleme; soruyla ilgisiz.")],
  "Boşluk, önceki soruya cevap vermeli ve sonraki mesajla uyumlu olmalı.",
  "Elif: 'What time do you get up on Sundays?' Zeynep: '______' Elif: 'Nine! That's late. I get up at eight.'", "Saat dokuz cümlesi uyar.",
  g=sohbet("elif", "zeynep", [("sol", "What time do you get up on Sundays?"), ("sag", "______"), ("sol", "Nine! That's late. I get up at eight.")]),
  cizim="Elif ile Zeynep'in mesajlaşma ekranı; Zeynep'in mesajı boş.", uyaran="sohbet ekranı", beceri="rutin konuşmasını tamamlama")

# 15
T("K3 Olumsuz kök", "kolay", "L1", kt="olumsuz",
  kok="You are going to listen to a song about body parts. Before listening, look at the picture.\n\n**Which body part is <u>NOT</u> numbered in the picture?**",
  dogru="mouth",
  celd=[("hair", "1 numara saçı gösteriyor."), ("arm", "3 numara kolu gösteriyor."), ("foot", "5 numara ayağı gösteriyor.")],
  ilke="Dinleme öncesi resimdeki numaralı bölümleri adlandır.", veri="1 saç, 2 göz, 3 kol, 4 bacak, 5 ayak.", sonuc="Ağız numaralanmamış.",
  g=vucut("ali", [("1", (0.5, 0.05), "sol"), ("2", (0.4, 0.13), "sag"), ("3", (0.1, 0.52), "sol"), ("4", (0.62, 0.75), "sag"), ("5", (0.3, 0.97), "sol")]),
  cizim="Ali'nin önden çizimi; 1 saç, 2 göz, 3 kol, 4 bacak, 5 ayak çizgilerle numaralı.", uyaran="resim", beceri="dinleme öncesi sözcük hazırlığı")

# 16
T("K6 Eşleştirme", "orta", "L3",
  "In the PE lesson, the teacher gives four instructions, and the students (I–IV) follow them.\na) \"Jump!\"\nb) \"Open your arms!\"\nc) \"Wave your hand!\"\nd) \"Put your hand on your heart!\"\n\n**Which matching of the instructions and the students is correct?**",
  "a – III, b – I, c – IV, d – II",
  [("a – III, b – IV, c – I, d – II", "Kolları açmak ile el sallamayı karıştırma."), ("a – I, b – III, c – IV, d – II", "Zıplama ile kol açmayı karıştırma."),
   ("a – III, b – I, c – II, d – IV", "El sallama ile eli kalbe koymayı karıştırma.")],
  "Her yönergedeki hareketi resimdeki öğrenciyle eşle.", "I kollarını açmış, II eli kalbinde, III zıplıyor, IV el sallıyor.", "a–III, b–I, c–IV, d–II.",
  g=dizi([("ali", "on_kollar_acik"), ("can", "on_el_goguste"), ("defne", "on_sevinc_zipla"), ("emre", "on_el_sallama")], ["I", "II", "III", "IV"]),
  cizim="4 öğrenci: kollarını açan Ali, elini kalbine koyan Can, zıplayan Defne, el sallayan Emre.", uyaran="resim", beceri="yönergeyi hareketle eşleme")

# 17
T("Görsel seçenek", "kolay", "L3",
  "Ali hears the weather report on the radio at breakfast. Then his mother says something to him.\n<i>Reporter:</i> It's rainy and windy in Ankara tomorrow.\n<i>Mum:</i> Ali, don't forget to take this to school tomorrow!\n\n**What does Ali take to school?**",
  "I",
  [("II", "Güneşli hava giysisi (güneş gözlüğü)."), ("III", "Yazlık şort; yağmura uygun değil."), ("IV", "Sandalet; yağmura uygun değil.")],
  "Yağmurlu havada yağmurluk giyilir.", "I yağmurluk, II güneş gözlüğü, III şort, IV sandalet.", "Cevap I.",
  g=ikon_satiri(["yagmurluk", "gunes_gozlugu", "sort", "sandalet"], ["I", "II", "III", "IV"]),
  cizim="4 giysi kartı: yağmurluk, güneş gözlüğü, şort, sandalet (I–IV).", uyaran="resim", beceri="hava durumuna göre giysi")

# 18
T("K7 Sıralama", "orta", "L2",
  "Ali and Can are talking about a new student. The sentences are mixed up.\nI. She's tall and she's got long red hair.\nII. Who is the new girl in our class?\nIII. What is she wearing today?\nIV. Her name is Defne. She's very nice.\nV. A red jacket and jeans.\n\n**Which is the correct order?**",
  "II – IV – I – III – V",
  [("II – I – IV – III – V", "Ad söylenmeden betimleme yapma."), ("II – IV – III – I – V", "Kıyafet sorusunun cevabını yanlış yere koyma."),
   ("IV – II – I – III – V", "Soru sorulmadan cevap verme.")],
  "Soru → ad → betimleme → kıyafet sorusu → cevap sırası izlenir.", "II soru, IV ad, I görünüş, III soru, V kıyafet.", "Sıra II – IV – I – III – V.",
  uyaran="diyalog", beceri="diyalog sırası")

# 19
T("K2 En uygun", "kolay", "L1",
  "You are going to listen to a story. The title is \"Sami's Busy Day\".\n\n**Which sentence will you probably hear in the story?**",
  "I get up at seven and go to school by bus.",
  [("Lions and elephants live in Africa.", "Başlıktaki 'busy day' ile ilgisiz."), ("Turn left at the bank.", "Yön tarifi; başlıkla ilgisiz."),
   ("Pizza is my favourite food.", "Yiyecek tercihi; günlük program değil.")],
  "Dinleme öncesi başlıktan konuyu tahmin et.", "Başlık: 'Sami's Busy Day' (günlük program).", "Rutin cümlesi en olası.",
  uyaran="başlık", beceri="dinleme öncesi tahmin")

# 20
T("K13 Görüş değerlendirme", "zor", "L3", kt="görüş",
  kok="It's snowy today. The teacher describes Kerem in the school garden.\n<i>Teacher:</i> Kerem is ready for school. He's wearing a blue coat, a woolly hat and a red scarf.\nFour students commented.\n"
  "<i>Ali:</i> Kerem's scarf is red.\n<i>Ece:</i> Kerem is wearing a T-shirt and shorts.\n<i>Can:</i> Kerem is wearing gloves.\n<i>Elif:</i> Kerem's coat is green.\n\n**Whose comments are correct?**",
  dogru="Ali and Can",
  celd=[("Ali and Elif", "Mont rengini karıştırma."), ("Can and Ece", "Kış kıyafetini görmeyip yazlık kıyafet sanma."), ("Ali, Can and Elif", "Elif'in yorumunu sınamama.")],
  ilke="Her yorumu resimle ve konuşmayla karşılaştır.", veri="Mavi mont, mavi bere, kırmızı atkı, mavi eldiven.", sonuc="Ali ve Can doğru.",
  g=sahne(dict(bg="ap_okul_bahce", zemin_renk="#FFFFFF", kisiler=[("kerem", "on_montlu_bereli", 0.5, 0.72)])),
  cizim="Okul bahçesinde mont, bere, kırmızı atkı ve eldivenli Kerem.", uyaran="resim", beceri="dinlenen betimlemeyi yorumlama")

# ---------------- OYSS
O("kolay", "L3",
  "Ece and Can describe themselves in a class video.\n<i>Ece:</i> I'm wearing a pink dress today.\n<i>Can:</i> I've got curly black hair and I wear glasses.",
  [("Write the number of the picture for Ece.", "II", 2, None),
   ("Write the number of the picture for Can.", "III", 2, None),
   ("Describe picture I. Write two sentences.", "He has got short brown hair. He is wearing an orange T-shirt and jeans. (Her doğru cümle 2 puan.)", 4, "Saç rengi/uzunluğu ya da kıyafetten (orange T-shirt, jeans) yalnız biri doğru cümleyle verilmişse 2 puan.")],
  "Dinlenen betimlemeyi resimle eşleme ve benzer betimleme yazma.",
  g=V.kartlar([dict(baslik=e, kisi=a, poz="on_duz", renk=V.MOR) for e, a in (("I", "ali"), ("II", "ece"), ("III", "can"), ("IV", "ayse"))], sutun=2, W=1400, ikon_boy=380),
  cizim="2×2 kart (I–IV): Ali, Ece, Can, Ayşe tam boy.", uyaran="resim", beceri="betimlemeyi eşleme")
O("orta", "L2",
  "Zeynep talks about her daily routine in a voice message to her cousin.\n<i>Zeynep:</i> I get up at seven o'clock. I go to school at half past seven. I have lunch at half past twelve. I go to bed at nine o'clock.",
  [("Write the time Zeynep gets up.", "At seven o'clock.", 2, None),
   ("Write what Zeynep does at half past twelve.", "She has lunch.", 3, "'have lunch' eylemi doğru ama saat ya da özne eksik (ör. yalnız 'lunch') ise 1 puan."),
   ("Write two sentences about your own daily routine. Use times.", "I get up at half past seven. I go to bed at ten o'clock. (Her cümle 2 puan.)", 4, "Saatli iki rutin cümlesinden biri doğruysa ya da iki cümle saatsiz yazılmışsa 2 puan.")],
  "Rutin şeridinden saat-eylem eşleme; kendi rutinini yazma.",
  g=V.zaman_seridi([("7:00", "dis_fircasi", "get up"), ("7:30", "okul_servisi", "go to school"), ("12:30", "sandvic", "have lunch"), ("9:00", "yatak_yan", "go to bed (evening)")], baslik="Zeynep's Day", renk=V.YESIL, H=720),
  cizim="Zeynep'in zaman şeridi: 7.00 kalkış, 7.30 okul, 12.30 öğle yemeği, akşam 9.00 yatma.", uyaran="resim", beceri="rutin bilgisi")
O("orta", "L1",
  "You are going to hear a PE lesson. Before listening, you prepare the body words with a picture of Zeynep.",
  [("Write the names of the numbered body parts (1–5).", "1 hair, 2 eye, 3 arm, 4 leg, 5 foot (her doğru ad 1 puan).", 5, "1 hair, 2 eye, 3 arm, 4 leg, 5 foot adlarından her doğru ad 1 puan."),
   ("Write one instruction you can hear in a PE lesson.", "Touch your toes! / Move your arms! / Stamp your feet!", 3, "Vücut bölümü içeren emir cümlesi ('Touch your…') yazılmış ama fiil ya da 'your' eksikse 1 puan.")],
  "Dinleme öncesi vücut bölümü sözcüklerini hazırlama.",
  g=vucut("zeynep", [("1", (0.5, 0.05), "sag"), ("2", (0.6, 0.13), "sol"), ("3", (0.9, 0.52), "sag"), ("4", (0.38, 0.75), "sol"), ("5", (0.7, 0.97), "sag")]),
  cizim="Zeynep'in önden çizimi; 1 saç, 2 göz, 3 kol, 4 bacak, 5 ayak numaralı (etiketler ters yanda).", uyaran="resim", beceri="dinleme öncesi hazırlık")
O("zor", "L4",
  "Emre talks to the school counsellor about his routine.\n<i>Emre:</i> I'm always tired at school. I play computer games until midnight, and I get up at seven. I don't have breakfast because I haven't got time.",
  [("Write two problems in Emre's routine.", "He goes to bed very late. He doesn't have breakfast. (Her sorun 2 puan.)", 4, "'goes to bed late' ya da 'doesn't have breakfast' sorunlarından yalnız biri yazılmışsa 2 puan."),
   ("Write two pieces of advice for Emre.", "Go to bed early. Have breakfast every morning. (Her öneri 2 puan.)", 4, "'Go to bed early' ya da 'Have breakfast' önerilerinden yalnız biri yazılmışsa 2 puan.")],
  "Dinlenen rutindeki sorunu bulup öneri yazma.", uyaran="dinleme metni", beceri="dinlediğine göre öneri")
O("zor", "L4",
  "Mr. Aksoy shares the results of the bedtime survey of 5/C with the parents.",
  [("Write the time most students go to bed.", "At half past nine.", 2, None),
   ("How many students go to bed at ten o'clock? Write the number.", "Six (6).", 2, None),
   ("What time do you go to bed? Is it early or late? Write two sentences.", "I go to bed at ten o'clock. It's a little late. (Saat 2 + yorum 2 puan.)", 4, "Yatma saati yazılmış ama 'early/late' yorumu yoksa 2 puan.")],
  "Grafikten bilgi ve kişisel yorum.",
  g=V.grafik(["9:00", "9:30", "10:00", "10:30"], [8, 12, 6, 2], 12, 2, baslik="5/C · What time do you go to bed?", ikonlar=["yatak_yan"] * 4),
  cizim="5/C yatma saatleri sütun grafiği: 9.00→8, 9.30→12, 10.00→6, 10.30→2.", uyaran="grafik", beceri="grafik yorumu")
