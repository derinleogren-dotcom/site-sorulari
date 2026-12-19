# 5. sınıf · Theme 3 Personal Life · Sözcük (V1) · 20 test + 5 OYSS
exec(open(KOK + "/birimler/_t3ortak.py", encoding="utf-8").read())
B2 = [(0.03, 0.04, 0.38, 0.22), (0.59, 0.04, 0.38, 0.22)]
V5 = [("1", (0.5, 0.05), "sol"), ("2", (0.4, 0.13), "sag"), ("3", (0.1, 0.52), "sol"), ("4", (0.62, 0.75), "sag"), ("5", (0.3, 0.97), "sol")]

# 1
T("Görsel seçenek", "kolay", "V1", "Zeynep's grandma knits winter clothes for her and says: \"These are your new gloves!\"\n\n**Which picture shows \"gloves\"?**", "II",
  [("I", "Şapka; başa giyilir."), ("III", "Çorap; ayağa giyilir."), ("IV", "Atkı; boyna takılır.")],
  "'gloves' ellere giyilen giysidir.", "I şapka, II eldiven, III çorap, IV atkı.", "Cevap II.",
  g=ikon_satiri(["sapka", "eldiven_kis", "corap", "atki"], ["I", "II", "III", "IV"]), cizim="4 kart: şapka, eldiven, çorap, atkı.", uyaran="resim", beceri="giysi sözcüğünü tanıma")

# 2
T("K6 Eşleştirme", "orta", "V1",
  "Ms. Kaya puts a poster of Can on the board for the body parts lesson. The numbers show five body parts.\na) leg  b) eye  c) foot  d) hair  e) arm\n\n**Which matching of the numbers and the words is correct?**",
  "1 – d, 2 – b, 3 – e, 4 – a, 5 – c",
  [("1 – d, 2 – b, 3 – a, 4 – e, 5 – c", "Kol ile bacağı karıştırma."), ("1 – b, 2 – d, 3 – e, 4 – a, 5 – c", "Saç ile gözü karıştırma."),
   ("1 – d, 2 – b, 3 – e, 4 – c, 5 – a", "Bacak ile ayağı karıştırma.")],
  "Her numaranın gösterdiği vücut bölümünü sözcükle eşle.", "1 saç, 2 göz, 3 kol, 4 bacak, 5 ayak.", "1–d, 2–b, 3–e, 4–a, 5–c.",
  g=vucut("can", V5), cizim="Can'ın önden çizimi; 1 saç, 2 göz, 3 kol, 4 bacak, 5 ayak.", uyaran="resim", beceri="vücut bölümleri")

# 3
T("K8 Boşluk doldurma", "kolay", "V1",
  "Ece and Zeynep are texting on a cold day.\n\n**Which word completes Ece's message?**", "scarf",
  [("sandals", "Soğuk günde ve 'neck' ile uyumsuz."), ("sunglasses", "Boyna takılmaz."), ("shorts", "Boyna takılmaz; soğuğa uygun değil.")],
  "Boyna takılan, ısıtan giysi atkıdır.", "Ece: 'My neck is cold. Can I borrow your ______?' Zeynep: 'Sure! Here's my red scarf.'", "Cevap scarf.",
  g=sohbet("ece", "zeynep", [("sol", "It's so cold! My neck is cold. Can I borrow your ______?"), ("sag", "Sure! Here's my red scarf.")]),
  cizim="Ece ile Zeynep'in mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="bağlamda giysi sözcüğü")

# 4
T("K3 Olumsuz kök", "orta", "V1", kt="olumsuz",
  kok="Kerem writes a word under each picture in his vocabulary notebook, but he makes one mistake.\n\n**Which picture and word in Kerem's notebook do <u>NOT</u> match?**",
  dogru="III – scarf",
  celd=[("I – coat", "Resim I mont; eşleşme doğru."), ("II – boots", "Resim II bot; eşleşme doğru."), ("IV – shorts", "Resim IV şort; eşleşme doğru.")],
  ilke="Her resmi verilen sözcükle karşılaştır.", veri="I mont, II bot, III bere, IV şort.", sonuc="III bere (hat), atkı değil.",
  g=ikon_satiri(["mont", "bot", "bere", "sort"], ["I", "II", "III", "IV"]), cizim="4 kart: mont, bot, bere, şort.", uyaran="resim", beceri="giysi sözcükleri")

# 5
T("K1 Öncüllü", "orta", "V1",
  "Three friends, Ali (I), Defne (II) and Kerem (III), are going to the cinema. Defne's mum takes a photo of them.\n\nI. Ali is wearing a T-shirt.\nII. Kerem is wearing a jumper.\nIII. Defne is wearing a jacket.\n\n**Which statements are correct about the photo?**",
  "I and III",
  [("I only", "Defne'nin ceketini tanımama."), ("II and III", "Tişört ile kazağı karıştırma."), ("I, II and III", "Kerem'in kıyafetini kazak sanma.")],
  "Her giysi sözcüğünü resimdeki giysiyle karşılaştır.", "Ali turuncu tişört, Defne kırmızı ceket, Kerem mavi tişört.", "I ve III doğru.",
  g=dizi([("ali", "on_duz"), ("defne", "on_duz"), ("kerem", "on_duz")], ["I", "II", "III"]), cizim="Ali, Defne, Kerem yan yana (I–III).", uyaran="resim", beceri="giysi sözcükleri")

# 6
T("K5 Çok sütunlu", "zor", "V1",
  "Can (I) and Ayşe (II) are in the school play. Their teacher checks their hair for the costumes.\n\n**Which words describe their hair?**", ["curly", "straight"],
  [(["straight", "curly"], "İki kişiyi ters eşleme."), (["curly", "long"], "Ayşe'nin kısa saçını uzun sanma."), (["long", "straight"], "Can'ın kıvırcık saçını uzun sanma.")],
  "Saç biçimini (curly/straight) ve uzunluğunu (long/short) ayırt et.", "Can kıvırcık kısa siyah saçlı, Ayşe düz kısa siyah saçlı.", "Can curly, Ayşe straight.",
  g=dizi([("can", "on_duz"), ("ayse", "on_duz")], ["I", "II"]), sutun=["Can", "Ayşe"], cizim="Can ve Ayşe yan yana.", uyaran="resim", beceri="fiziksel özellik sözcükleri")

# 7
T("K7 Sıralama", "kolay", "V1",
  "Kerem's mum takes four photos of his day for a school project.\na) have lunch  b) brush my teeth  c) go to bed  d) go to school\n\n**Which order of the phrases matches Kerem's photos from left to right?**",
  "b – d – a – c",
  [("d – b – a – c", "Diş fırçası ile servisi karıştırma."), ("b – d – c – a", "Öğle yemeği ile yatmayı karıştırma."), ("b – a – d – c", "Okul ile öğle yemeğini karıştırma.")],
  "Her resmi rutin ifadesiyle eşle.", "7.00 diş fırçalama, 8.00 okula yürüme, 12.30 yemek, 9.30 uyku.", "Sıra b – d – a – c.",
  g=V.kartlar([dict(baslik=h, kisi="kerem", poz=p, renk=r) for h, p, r in (("7:00", "on_dis_fircalayan", V.MAVI), ("8:00", "yan_yuruyen", V.TURUNCU), ("12:30", "yan_yemek_yiyen", V.YESIL), ("9:30", "yan_uyuyan", V.MOR))], sutun=4, ikon_boy=300), cizim="Kerem'in dört fotoğrafı: 7.00 diş fırçalıyor, 8.00 okula yürüyor, 12.30 yemek yiyor, 9.30 uyuyor.", uyaran="resim", beceri="rutin ifadeleri")

# 8
T("K2 En uygun (grafik)", "orta", "V1", grafik=True,
  kok="The class president counts the hair colours of the students in 5/D and draws a chart.\n\n**According to the chart, which of the following completes the sentence?**\nMost students have got ______ hair, and the fewest have got ______ hair.",
  dogru="brown – red",
  celd=[("black – red", "Siyah (9) ile kahverengiyi (12) karıştırma."), ("brown – fair", "Sarı (4) ile kızılı (3) karıştırma."), ("red – brown", "Grafiği ters okuma.")],
  ilke="En yüksek ve en kısa sütunun saç rengini adlandır.", veri="Kahverengi 12, siyah 9, kızıl 3, sarı 4.", sonuc="brown – red.",
  g=cubuk([12, 9, 3, 4], ["ali_on_duz", "can_on_duz", "defne_on_duz", "yusuf_on_duz"], ["brown", "black", "red", "fair"], 12, 6),
  cizim="Saç rengi sütun grafiği (portre ikonlu): kahverengi 12, siyah 9, kızıl 3, sarı 4.", uyaran="grafik", beceri="renk ve saç sözcükleri")

# 9
T("K13 Görüş değerlendirme", "zor", "V1", kt="görüş",
  kok="Elif (I), Emre (II), Ece (III) and Kerem (IV) are waiting in the school garden. Four students comment on their clothes and hair.\n<i>Ali:</i> Elif is wearing a yellow jumper.\n<i>Can:</i> Emre's T-shirt is striped.\n<i>Defne:</i> Ece is wearing trousers.\n<i>Yusuf:</i> Kerem has got long hair.\n\n**Whose comments are correct?**",
  dogru="Ali and Can",
  celd=[("Ali and Defne", "Elbise ile pantolonu karıştırma."), ("Can and Yusuf", "Kısa saçı uzun sanma."), ("Ali, Can and Defne", "Defne'nin yorumunu sınamama.")],
  ilke="Her yorumdaki sözcüğü resimle sına.", veri="Elif sarı kazak, Emre çizgili tişört, Ece pembe elbise, Kerem kısa saç.", sonuc="Ali ve Can doğru.",
  g=dizi([("elif", "on_duz"), ("emre", "on_duz"), ("ece", "on_duz"), ("kerem", "on_duz")], ["I", "II", "III", "IV"], bg="ap_okul_bahce"), cizim="Okul bahçesinde Elif, Emre, Ece, Kerem (I–IV).", uyaran="resim", beceri="betimleme sözcükleri")

# 10
T("K9 D/Y dizisi", "orta", "V1",
  "There are four photos (1–4) in the class album. Ece writes a sentence for each photo.\n1. He is sleeping.\n2. He is washing his face.\n3. She is eating.\n4. He is playing football.\n\n**Which shows True (T) and False (F) for Ece's sentences in order?**",
  "T – F – T – F",
  [("T – T – T – F", "Diş fırçalamayı yüz yıkama sanma."), ("T – F – T – T", "Bisikleti futbol sanma."), ("F – F – T – F", "Uyuma resmini tanımama.")],
  "Her eylem sözcüğünü resimle karşılaştır.", "1 uyuyor, 2 dişini fırçalıyor, 3 yemek yiyor, 4 bisiklet sürüyor.", "Sıra T – F – T – F.",
  g=panel([dict(bg="ap_salon", kisiler=[("ali", "yan_uyuyan", 0.5, 0.55, False, 0.85)]),
           dict(zemin_renk=K.P["acik_mavi"], nesneler=[("lavabo_cocuk", 0.72, 0.97, 0.6)], kisiler=[("yusuf", "on_dis_fircalayan", 0.35, 0.85)]),
           dict(bg="ap_mutfak", kisiler=[("ece", "yan_yemek_yiyen", 0.45, 0.8)]),
           dict(bg="ap_park", kisiler=[("kerem", "yan_bisiklette", 0.5, 0.7)])], 2, 2, ["1", "2", "3", "4"], H=1000, bant_oran=0.12),
  cizim="4 panel: uyuyan Ali, diş fırçalayan Yusuf, yemek yiyen Ece, bisiklet süren Kerem.", uyaran="resim", beceri="eylem sözcükleri")

# 11
T("K10 Hata bulma", "zor", "V1", kt="olumsuz",
  kok="A mother is giving advice about the weather.\n(I) It's cold. Wear your coat.\n(II) It's rainy. Take your umbrella.\n(III) It's sunny. Wear your gloves and boots.\n(IV) It's hot. Wear your shorts and a T-shirt.\n\n**Which sentence has a clothes word that does <u>NOT</u> fit?**",
  dogru="III",
  celd=[("I", "Soğuğa mont uygun."), ("II", "Yağmura şemsiye uygun."), ("IV", "Sıcağa şort ve tişört uygun.")],
  ilke="Hava durumu ile giysi sözcüğünü eşleştir.", veri="Güneşli havada eldiven ve bot uygun değil.", sonuc="III uyumsuz.",
  uyaran="metin", beceri="hava-giysi sözcük ilişkisi")

# 12
T("K2 En uygun", "zor", "V1", uzun=True,
  kok="Mia is playing a dictionary game. She must explain the word \"tall\" to her team.\n\n**Which sentence explains the word \"tall\" best?**",
  dogru="A tall person is higher than most people, so he or she can reach the top shelf easily.",
  celd=[("A tall person has got curly hair, and he or she usually wears glasses at school.", "Saç biçimi ve gözlük; 'tall' ile ilgisiz."),
        ("A tall person gets up very early every day and goes to bed late in the evening.", "Rutin; boy bilgisi değil."),
        ("A tall person wears a coat, a scarf and gloves on cold and snowy winter days.", "Giysi; 'tall' anlamı değil.")],
  ilke="Sözcüğün anlamını en iyi açıklayan cümleyi seç.", veri="tall = uzun boylu.", sonuc="Boy yüksekliğini anlatan cümle doğru.",
  uyaran="metin", beceri="sözcük anlamı")

# 13
T("Tip3k Karar", "zor", "V1",
  "Ece is going to a snowy mountain. She needs something for her feet. It must be warm, and she must walk in the snow with it.\n\n**Which one does Ece buy?**",
  "III",
  [("I", "Çorap ısıtır ama karda yürünmez."), ("II", "Sandalet sıcak tutmaz."), ("IV", "Spor ayakkabı karda yürüyüşe uygun değil, sıcak tutmaz.")],
  "Üç şartı (ayak, sıcak, karda yürüme) birlikte sağlayan eşyayı seç.", "I çorap, II sandalet, III bot, IV spor ayakkabı.", "Bot (III).",
  g=ikon_satiri(["corap", "sandalet", "bot", "spor_ayakkabi"], ["I", "II", "III", "IV"]), cizim="4 kart: çorap, sandalet, bot, spor ayakkabı.", uyaran="resim", beceri="şarta göre giysi seçimi")

# 14
T("K8 Boşluk doldurma", "kolay", "V1",
  "Kerem and Yusuf are going to school on a snowy day. They are talking about their coats.\n\n**Which word completes Yusuf's sentence?**", "black",
  [("red", "Kerem'in atkısının rengi; Yusuf'un montu değil."), ("blue", "Kerem'in montunun rengi."), ("yellow", "Resimde sarı mont yok.")],
  "Renk sözcüğünü resimdeki montla eşle.", "Kerem'in montu mavi, Yusuf'un montu siyah.", "Cevap black.",
  g=sahne(dict(bg="ap_sokak", kisiler=[("kerem", "on_montlu_bereli", 0.3, 0.6), ("yusuf", "on_montlu_bereli", 0.7, 0.6)], balon=[(*B2[0], 0.3, 0.42), (*B2[1], 0.7, 0.42)]),
          [balon(*B2[0], "Look! My coat is blue."), balon(*B2[1], "And my coat is ______.")]),
  cizim="Karlı sokakta Kerem (mavi mont, kırmızı atkı) ve Yusuf (siyah mont); iki balon.", uyaran="resim", beceri="renk ve giysi sözcükleri")

# 15
T("K3 Olumsuz kök", "kolay", "V1", kt="olumsuz", kok="Ece's little brother writes a list of body parts for his homework, but one word in his list is wrong.\n\n**Which word is <u>NOT</u> a body part?**", dogru="scarf",
  celd=[("hand", "Vücut bölümü."), ("nose", "Vücut bölümü."), ("ear", "Vücut bölümü.")],
  ilke="Sözcükleri anlam grubuna göre ayır.", veri="hand, nose, ear vücut bölümü; scarf giysi.", sonuc="scarf.", uyaran="metin", beceri="sözcük grupları")

# 16
T("K6 Eşleştirme", "orta", "V1",
  "Yusuf plays a word game. He must match the verbs with the words to make daily routine phrases.\n1. brush   2. wash   3. go   4. have\na) my face   b) my teeth   c) breakfast   d) to bed\n\n**Which matching makes correct routine phrases?**",
  "1 – b, 2 – a, 3 – d, 4 – c",
  [("1 – a, 2 – b, 3 – d, 4 – c", "'brush my face' gibi yanlış öbek."), ("1 – b, 2 – a, 3 – c, 4 – d", "'go breakfast' gibi yanlış öbek."), ("1 – b, 2 – c, 3 – d, 4 – a", "'wash breakfast' gibi yanlış öbek.")],
  "Fiilleri doğal eşdizimleriyle eşle.", "brush my teeth, wash my face, go to bed, have breakfast.", "1–b, 2–a, 3–d, 4–c.",
  uyaran="metin", beceri="rutin eşdizimleri")

# 17
T("K1 Öncüllü", "zor", "V1",
  "Elif makes a family tree for her English project with photos of Grandma (I), Grandpa (II), Dad (III) and Mum (IV).\n\nI. Grandma has got grey hair.\nII. Grandpa has got a moustache.\nIII. Dad has got a beard.\n\n**Which statements are correct about the photos?**",
  "I and II",
  [("I only", "Dedenin bıyığını görmeme."), ("II and III", "Bıyık ile sakalı (beard) karıştırma."), ("I, II and III", "Babanın sakalı olduğunu sanma.")],
  "'moustache' ve 'beard' sözcüklerini ayırt et.", "Nine gri saçlı, dede bıyıklı, baba bıyıklı (sakalsız).", "I ve II doğru.",
  g=V.kartlar([dict(baslik=e, avatar=a, renk=V.YESIL) for e, a in (("I · Grandma", "nine"), ("II · Grandpa", "dede"), ("III · Dad", "baba"), ("IV · Mum", "anne"))], sutun=4, ikon_boy=300), cizim="Aile ağacı portre kartları: nine (gri saç), dede (bıyık), baba (bıyık), anne.", uyaran="resim", beceri="fiziksel özellik sözcükleri")

# 18
T("K7 Sıralama", "orta", "V1",
  "Zeynep packs four clothes for a school trip and puts them on her bed.\n\n**Which order shows Zeynep's clothes from head to feet?**",
  "II – III – IV – I",
  [("II – IV – III – I", "Tişört ile pantolonu ters sıralama."), ("I – IV – III – II", "Ayaktan başa sıralama."), ("III – II – IV – I", "Bereyi başa koymama.")],
  "Her giysinin vücudun neresine giyildiğini düşün.", "I spor ayakkabı (ayak), II bere (baş), III tişört (gövde), IV pantolon (bacak).", "II – III – IV – I.",
  g=ikon_satiri(["spor_ayakkabi", "bere", "tisort", "pantolon"], ["I", "II", "III", "IV"]), cizim="4 kart: spor ayakkabı, bere, tişört, pantolon.", uyaran="resim", beceri="giysi-vücut ilişkisi")

# 19
T("K2 En uygun", "kolay", "V1", "Ece's dad takes a photo of her on a rainy morning.\nIt's raining. Ece is walking to school. She is holding her ______.\n\n**Which word completes the sentence?**", "umbrella",
  [("scarf", "Boyna takılır; yağmurdan korumaz."), ("gloves", "Ellere giyilir; resimde tutulan nesne değil."), ("boots", "Ayağa giyilir; elde tutulmaz.")],
  "Resimdeki nesneyi adlandır.", "Yağmur bulutu; Ece elinde şemsiye tutuyor.", "umbrella.",
  g=sahne(dict(bg="ap_sokak", nesneler=[("yagmur_bulutu", 0.3, 0.18, 0.25, "merkez"), ("yagmur_bulutu", 0.75, 0.15, 0.22, "merkez")], kisiler=[("ece", "yan_semsiyeli", 0.5, 0.7)])),
  cizim="Yağmur bulutları altında şemsiyeli Ece.", uyaran="resim", beceri="eşya sözcüğü")

# 20
T("K2 En uygun", "kolay", "V1", "Ece's mum takes a photo of her in the bathroom.\nEce gets up at seven o'clock. Then she goes to the bathroom and brushes her ______.\n\n**Which word completes the sentence?**", "teeth",
  [("hair", "Saç taranır; resimde diş fırçası var."), ("feet", "Ayak fırçalanmaz; resimle uyumsuz."), ("ears", "Resimde kulak gösterilmiyor.")],
  "Resimdeki eylemi (diş fırçalama) sözcükle eşle.", "Ece elinde diş fırçası ve bardak tutuyor.", "teeth.",
  g=sahne(dict(zemin_renk=K.P["acik_mavi"], nesneler=[("lavabo_cocuk", 0.72, 0.97, 0.6)], kisiler=[("ece", "on_dis_fircalayan", 0.38, 0.88)])),
  cizim="Banyoda dişini fırçalayan Ece.", uyaran="resim", beceri="rutin ve vücut sözcüğü")

# ---------------- OYSS
O("kolay", "V1", "Your little brother is learning body parts in English. He shows you a picture of Emre with five numbers.",
  [("Write the names of the body parts 1–5.", "1 hair, 2 eye, 3 arm, 4 leg, 5 foot (her doğru ad 1 puan).", 5, "1 hair, 2 eye, 3 arm, 4 leg, 5 foot adlarından her doğru ad 1 puan."),
   ("Write two more body parts.", "nose, mouth, ear, hand, head … (her biri 1 puan)", 2, None)],
  "Vücut bölümü sözcükleri.", g=vucut("emre", [("1", (0.5, 0.05), "sag"), ("2", (0.6, 0.13), "sol"), ("3", (0.1, 0.52), "sol"), ("4", (0.62, 0.75), "sag"), ("5", (0.3, 0.97), "sol")]), cizim="Emre'nin önden çizimi; 1 saç, 2 göz, 3 kol, 4 bacak, 5 ayak numaralı.", uyaran="resim", beceri="vücut sözcükleri")
O("orta", "V1", "Your cousin from England packs her suitcase for a trip to Türkiye. She shows you four clothes.",
  [("Write the names of the clothes I–IV.", "I coat, II boots, III hat, IV shorts (her biri 1 puan).", 4, "I coat, II boots, III hat, IV shorts adlarından her doğru ad 1 puan."),
   ("Write one sentence: What do you wear on a cold day?", "I wear my coat, scarf and gloves.", 3, "Soğuk hava giysisi (coat, scarf, gloves) var ama cümle kurulmamışsa yalnız sözcük ise 1 puan.")],
  "Giysi sözcükleri ve hava ilişkisi.", g=V.kartlar([dict(baslik=e, ikon=ik, renk=V.TURUNCU) for e, ik in (("I", "mont"), ("II", "bot"), ("III", "bere"), ("IV", "sort"))], sutun=4, ikon_boy=240), cizim="Bavul kartları I–IV: mont, bot, bere, şort.", uyaran="resim", beceri="giysi sözcükleri")
O("orta", "V1", "Four friends send photos (1–4) to the class group. Each photo shows what they are doing now.",
  [("Write what each person is doing (1–4).", "1 sleeping, 2 brushing his teeth, 3 eating, 4 riding a bike (her biri 1 puan).", 4, "1 sleeping, 2 brushing his teeth, 3 eating, 4 riding a bike eylemlerinden her doğru eylem 1 puan."),
   ("Write two things you do every morning.", "I get up. I brush my teeth. (Her biri 2 puan.)", 4, "Sabah rutini (get up, brush my teeth, have breakfast…) ifadelerinden yalnız biri doğruysa 2 puan.")],
  "Rutin eylem sözcükleri.",
  g=V.kartlar([dict(baslik=e, kisi=k, poz=p, renk=r) for e, k, p, r in (("1", "ali", "yan_uyuyan", V.MAVI), ("2", "yusuf", "on_dis_fircalayan", V.TURUNCU), ("3", "ece", "yan_yemek_yiyen", V.YESIL), ("4", "kerem", "yan_bisiklette", V.MOR))], sutun=4, ikon_boy=300),
  cizim="Dört fotoğraf kartı: uyuyan Ali, diş fırçalayan Yusuf, yemek yiyen Ece, bisiklet süren Kerem.", uyaran="resim", beceri="eylem sözcükleri")
O("zor", "V1", "Ms. Kaya writes three word groups on the board. Write one more word for each group.\nBody parts: arm, nose, ______\nClothes: skirt, jumper, ______\nDaily routines: get up, have lunch, ______",
  [("Write one word for each group.", "Body parts: leg/hand/ear … · Clothes: coat/shirt … · Routines: go to bed/brush my teeth … (her biri 2 puan)", 6, "Üç gruptan her birine anlamca uygun sözcük 2 puan (ör. yalnız 'leg' ve 'coat' doğruysa 4 puan).")],
  "Sözcükleri anlam gruplarına göre sınıflandırma.", uyaran="metin", beceri="sözcük grupları")
O("zor", "V1", "Your school magazine wants a short text about a person in your family or a friend.",
  [("Describe the person. Use three words from the box: tall, short, long, curly, straight, glasses, moustache.", "My dad is tall. He has got short black hair and a moustache. (Her doğru sözcük kullanımı 2 puan.)", 6, "Kutudaki sözcüklerden (tall, curly, glasses…) yalnız biri ya da ikisi kişiyi anlatan cümlede doğru kullanılmışsa sözcük başına 2 puan.")],
  "Betimleme sözcüklerini kullanarak kişi anlatma.", uyaran="metin", beceri="betimleme sözcükleri")
