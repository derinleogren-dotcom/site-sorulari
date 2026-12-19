from kit6 import *

# 1
Q("G1", "K8 have/has got", "kolay",
  'Defne is writing about her sister for a class poster. Her sister\'s card is next to her notebook.\n\n"My sister ______ got ______ hair and blue eyes."\n\n**Which words complete Defne\'s sentence about the card?**',
  'has – long',
  [('have – long', 'My sister tekil; has got.'),
      ('has – short', 'Kartta saç uzun.'),
      ('is – long', "'is got' yanlış yapı.")],
  'Karttaki veri (long) ve tekil özne + has got birlikte.', 'Kart: hair long, straight; eyes blue.', 'has – long.',
  g=KARTLAR([(None, "Defne's sister · Elif", [("Age:", "14"), ("Hair:", "long, straight"), ("Eyes:", "blue"), ("Height:", "tall")], "kamera")], su=1, W=900, H=640, punto=42, renk="#FDE2E4"), tarif='Kız kardeş kartı: uzun düz saç, mavi göz.', beceri="have/has got",
  surum=2,
  uyaran='belge')
# 2
Q("G1", "K2 Soru farkı", "orta",
  "Kerem asks Ayşe a question about her brother in the school garden.\n\n**Which answer is correct for Kerem's question in the speech bubble?**",
  "He's friendly and funny.",
  [("He's tall and slim.", "Görünüş: What does he look like?"),
   ("He likes pizza.", "Sevdiği şey."),
   ("He's wearing a cap.", "Kıyafet.")],
  "What is he like? = kişilik.", "Balon (görselde): 'What is your brother like?' → kişilik sorusu.", "friendly and funny.",
  g=SOHBET("kerem", "yusuf", [("sol", "What is your brother like?"), ("sag", "______")]), tarif="Kerem-Yusuf mesajı.", beceri="What is…like?",
  surum=2)
# 3
Q("G1", "K8 Şimdiki zaman", "kolay",
  'It is a cold winter morning, and Kerem is going out.\n\n**Which sentence about the picture is correct?**',
  "Kerem is wearing a coat and a hat.",
  [("Kerem wears shorts now.", "Şimdiki eylem + kıyafet yanlış."),
   ("Kerem are wearing a coat.", "is."),
   ("Kerem is wear a coat.", "wearing.")],
  "Şu an giyilen: is wearing.", "Montlu bereli Kerem.", "is wearing.",
  g=SC(dict(bg="ap_park", kisiler=[("kerem", "on_montlu_bereli", 0.5, 0.62)])), tarif="Kerem montlu bereli parkta.", beceri="present continuous",
  surum=2)
# 4
Q("G1", "K2 should", "orta",
  "Ayşe has got a cold. The doctor gives her a note with dos and don'ts.\n\n**Which advice is correct and matches the doctor's note?**",
  "You should drink warm tea and rest.",
  [("You should go swimming.", "Uygunsuz."),
   ("You shouldn't stay in bed.", "Ters."),
   ("You should to drink tea.", "should + yalın.")],
  "should + yalın fiil.", 'Not: drink warm tea ✓, rest in bed ✓; go swimming ✗, eat ice cream ✗.', "Doğru tavsiye.",
  g=TABLO(["Doctor's note · Ayşe (a cold)", "Do", "Don't"], [["!cay_takimi:drink warm tea", "@tik", ""], ["!yatak_yan:rest in bed", "@tik", ""], ["!mayo:go swimming", "", "@carpi"], ["!dondurma_koni:eat ice cream", "", "@carpi"]], renk="#D7F0FF", punto=36), tarif='Doktor notu: yapılacaklar ve yapılmayacaklar (tik/çarpı).', beceri="should",
  surum=2,
  uyaran='tablo')
# 5
Q("G1", "K8 Olumsuz", "orta",
  'Can describes his classmate Yusuf in his homework, and the teacher checks the sentences.\n\n**Which sentence is correct?**',
  "Yusuf hasn't got curly hair.",
  [("Yusuf haven't got curly hair.", "3. tekil hasn't."),
   ("Yusuf hasn't curly hair got.", "Dizim."),
   ("Yusuf doesn't got curly hair.", "Yapı.")],
  "Olumsuz: hasn't got.", "he.", "hasn't got.",
  uyaran="metin", beceri="have got olumsuz",
  surum=2)
# 6
Q("G1", "K1 Öncüllü", "zor",
  'Two children are walking home on a rainy afternoon.\n\n**I.** The girl is wearing a skirt.\n**II.** The boy is holding an umbrella.\n**III.** They are wearing raincoats.\n\n**Which of the sentences about the picture are correct?**',
  "Only II",
  [("Only I", "Kızın eteği yok (pantolon)."),
   ("II and III", "Yağmurluk yok."),
   ("I, II and III", "I ve III yanlış.")],
  "Resim dikkatle incelenir.", "Kerem şemsiyeli; Ece şemsiyeli değil.", "Yalnız II.",
  g=SC(dict(bg="ap_sokak", kisiler=[("kerem", "yan_semsiyeli", 0.35, 0.6), ("ece", "yan_yuruyen", 0.65, 0.55, True)])), tarif="Şemsiyeli Kerem ve Ece.", beceri="present continuous",
  surum=2)
# 7
Q("P1", "K5 Sessiz harf", "zor",
  'Ms Kaya shows four word cards in the pronunciation lesson.\n\n**In which word is the letter "k" silent?**',
  "knee",
  [("kind", "k okunur."),
   ("kite", "k okunur."),
   ("skirt", "k okunur.")],
  "kn- başında k okunmaz.", "knee /niː/.", "knee.",
  g=SC(dict(_boyut=(1600, 700), ham=[lambda W, H: "".join(K.rect((0.03 + i * 0.245) * W, 0.05 * H, 0.2 * W, 0.9 * H, "#FFFFFF", rx=18, sw=3) for i in range(4)),
                                      lambda W, H: K.ikon("hediye_kutusu")(0.13 * W, 0.42 * H, 0.42 * H) + K.ikon("ucurtma")(0.375 * W, 0.42 * H, 0.46 * H) + K.ikon("etek")(0.62 * W, 0.42 * H, 0.42 * H),
                                      lambda W, H: K.kisi("can", "yan_duz", 0.865 * W, 0.76 * H, 0.66 * H) + K.circle(0.868 * W, 0.6 * H, 0.05 * H, "none", sw=5).replace('stroke="#3A3A3A"', 'stroke="#E8453C"')]),
       [kutu(0.03 + i * 0.245, 0.79, 0.2, 0.12, t, kalin=True, maks=44) for i, t in enumerate(["kind", "kite", "skirt", "knee"])]), tarif="Dört resimli sözcük kartı: kind, kite, skirt, knee (diz işaretli).", beceri="sessiz harf",
  surum=2)
# 8
Q("G1", "K8 Soru", "orta",
  'Ece asks her friend about her family.\n\n"______ your mother got brown eyes?" – "Yes, she has."\n\n**Which word completes Ece\'s question?**',
  "Has",
  [("Have", "3. tekil."),
   ("Does", "Cevap has."),
   ("Is", "got ile has.")],
  "Soru: Has + özne + got.", "Yes, she has.", "Has.",
  uyaran="metin", beceri="have got soru",
  surum=2)
# 9
Q("G1", "Grafikli", "zor",
  'Students in 6C counted the colours of their clothes today, and the results are in a graph.\n\n**Which sentence about the graph is correct?**',
  "More students are wearing blue than red.",
  [("Most students are wearing green.", "Yeşil en az."),
   ("The same number are wearing red and black.", "7 ≠ 5."),
   ("Nobody is wearing black.", "5 kişi.")],
  "Grafik + present continuous.", "blue 11, red 7, black 5, green 3.", "Mavi > kırmızı.",
  g=CUBUK([11, 7, 5, 3], ["tisort", "mont", "pantolon", "etek"], 12, 6, adlar=["blue", "red", "black", "green"], baslik="Colours we are wearing today"), uyaran="grafik", tarif="Renk grafiği.", beceri="karşılaştırma",
  surum=2)
# 10
Q("G1", "K7 Dizim", "orta",
  "Zeynep's sentence is on word cards, but the cards are mixed: long / she / has / hair / got / black\n\n**Which is the correct order of the cards?**",
  "She has got long black hair.",
  [("She has got black long hair.", "Sıfat sırası: uzunluk önce."),
   ("She long black hair has got.", "Dizim."),
   ("Has she got hair long black.", "Dizim.")],
  "Sıfat sırası: boyut + renk + isim.", "long black hair.", "Doğru dizim.",
  uyaran="metin", beceri="sıfat sırası",
  surum=2)
# 11
Q("G1", "K2 shouldn't", "orta",
  "There is a sign on the wall at the dentist's.\n\n**Which sentence about the sign is correct?**",
  "You shouldn't eat a lot of sweets.",
  [("You should eat a lot of sweets.", "Yasak işareti."),
   ("You shouldn't brush your teeth.", "Ters."),
   ("You shouldn't to eat sweets.", "Yapı.")],
  "Yasak → shouldn't.", "Şeker yasak işareti.", "shouldn't eat.",
  g=SC(dict(bg="ap_hastane", kisiler=[("doktor", "yan_gosteren", 0.3, 0.72)], ham=[lambda W, H: K.yasak_isareti(0.75 * W, 0.3 * H, 0.15 * H, "cikolata_kare")])), tarif="Dişçide şeker yasak işareti.", beceri="shouldn't",
  surum=2)
# 12
Q("P1", "K8 Vurgu", "orta",
  'Ayşe is practising word stress with adjectives for personality.\n\n**In which word is the stress on the second syllable?**',
  "polite",
  [("honest", "HON-est."),
   ("funny", "FUN-ny."),
   ("lazy", "LA-zy.")],
  "Vurgu yeri.", "po-LITE.", "polite.",
  uyaran="metin", beceri="vurgu",
  surum=2)
# 13
Q("G1", "K4 Doğru cümle", "orta",
  'Students write sentences with have got and has got, but one sentence has a mistake.\n\n**Which sentence is <u>NOT</u> correct?**',
  "They has got blue eyes.",
  [("We have got a cat.", "Doğru."),
   ("He has got a beard.", "Doğru."),
   ("I have got two brothers.", "Doğru.")],
  "have/has uyumu.", "they → have.", "They has yanlış.",
  kt="olumsuz", uyaran="metin", beceri="have got",
  surum=2)
# 14
Q("G1", "K8 Tablo", "orta",
  "Kerem makes a table about his classmates' appearance.\n\n**According to Kerem's table, which sentence is correct?**",
  "Ece has got glasses, but Yusuf hasn't.",
  [("Yusuf has got glasses.", "Çarpı."),
   ("Ece hasn't got a bike.", "Tik."),
   ("Yusuf has got a bike and glasses.", "İkisi de çarpı.")],
  "Tablodan has/hasn't got.", "Ece: glasses ✓ bike ✓; Yusuf: ✗ ✗.", "Doğru.",
  g=TABLO(["", "glasses", "bike"], [["Ece", "@tik", "@tik"], ["Yusuf", "@carpi", "@carpi"]], ikon_sutun=["ece_on_duz", "yusuf_on_duz"]), uyaran="tablo", uzun=True, tarif="Sahiplik tablosu.", beceri="has got / hasn't got",
  surum=2)
# 15
Q("G1", "K8 Boşluk doldurma", "zor",
  'Elif sees Ayşe at school and texts her mum:\n\n"Look! Ayşe ______ (wear) her new dress today. She usually ______ (wear) jeans."\n\n**Which words complete Elif\'s message?**',
  "is wearing – wears",
  [("wears – is wearing", "Ters."),
   ("is wearing – is wearing", "usually → geniş zaman."),
   ("wear – wear", "Ek eksik.")],
  "Şimdi vs genellikle.", "Look!, usually.", "is wearing – wears.",
  g=SC(dict(bg="ap_salon", kisiler=[("ece", "on_mutlu", 0.45, 0.62)], ham=AD_ETIKET([("Ayşe", 0.45, 0.28)])[0]), AD_ETIKET([("Ayşe", 0.45, 0.28)])[1]), uzun=True, tarif="Ayşe yeni elbisesiyle.", beceri="zaman karşılaştırma",
  surum=2)
# 16
Q("P1", "K5 Ses", "orta",
  'In the Science lesson, Ms Kaya labels four body words on a skeleton model. Then she asks about their vowel sounds.\n\n**Which word on the model has a different vowel sound?**',
  "head",
  [("feet", "/iː/."),
   ("knee", "/iː/."),
   ("teeth", "/iː/.")],
  "Ünlü sesleri karşılaştırılır.", "head /e/.", "head.",
  g=SC(dict(zemin_renk="#EEF4FA", nesneler=[("insan_iskeleti_on", 0.5, 0.97, 0.92)], ham=[lambda W, H: K.line(0.25 * W, 0.12 * H, 0.47 * W, 0.12 * H, sw=3) + K.line(0.75 * W, 0.19 * H, 0.52 * W, 0.18 * H, sw=3) + K.line(0.25 * W, 0.7 * H, 0.46 * W, 0.7 * H, sw=3) + K.line(0.75 * W, 0.93 * H, 0.56 * W, 0.95 * H, sw=3)]), [kutu(0.08, 0.08, 0.17, 0.08, "head", kalin=True, maks=48), kutu(0.75, 0.15, 0.17, 0.08, "teeth", kalin=True, maks=48), kutu(0.08, 0.66, 0.17, 0.08, "knee", kalin=True, maks=48), kutu(0.75, 0.89, 0.17, 0.08, "feet", kalin=True, maks=48)]), tarif='İskelet modelinde dört etiket: head, teeth, knee, feet.', beceri="ünlü sesler",
  surum=2,
  uyaran='sema')
# 17
Q("G1", "K2 En uygun", "orta",
  'Ece is describing her grandfather. His card is in her family album.\n\n**Which sentence uses the correct grammar and matches the card?**',
  "He's got grey hair and he's very patient.",
  [("He have got grey hair.", "has."),
   ("He is got grey hair.", "has got."),
   ("He has grey hair got.", "Dizim.")],
  "has got + kişilik.", "Dede.", "Doğru.",
  g=KARTLAR([("dede", "Ece's grandfather · Ahmet", [("Age:", "70"), ("Hair:", "grey"), ("Personality:", "very patient")], "baston" if False else "cay_takimi")], su=1, W=900, H=760, punto=40, renk="#E2F7D5"), tarif='Dede kartı: 70 yaş, gri saç, çok sabırlı.', beceri="betimleme dili",
  surum=2,
  uyaran='belge')
# 18
Q("G1", "K3 Sınıflandırma", "orta",
  'Kerem prepares questions for an interview about a famous person.\n\n**Which question asks about appearance?**',
  "What does she look like?",
  [("What is she like?", "Kişilik."),
   ("What does she like?", "Sevdikleri."),
   ("Where is she?", "Yer.")],
  "look like = görünüş.", "appearance.", "look like.",
  uyaran="metin", beceri="soru türleri",
  surum=2)
# 19
Q("P1", "K8 Kısaltma", "orta",
  'Ece is writing a message quickly, so she uses short forms.\n\n**Which is the correct short form of "She has got"?**',
  "She's got",
  [("She've got", "has → 's."),
   ("Shes got", "Kesme işareti."),
   ("She'd got", "had."),],
  "has → 's.", "She has got.", "She's got.",
  uyaran="metin", beceri="kısaltma",
  surum=2)
# 20
Q("G1", "K9 Doğru/Yanlış", "orta",
  "Kerem is waiting at the doctor's, and he looks around the room.\n\n**Which sentence about the picture is correct?**",
  "The doctor is wearing a white coat.",
  [("The doctor is wearing a red jumper.", "Beyaz önlük."),
   ("The boy is wearing a hat.", "Şapka yok."),
   ("The doctor are wearing glasses.", "is.")],
  "Resimden doğru cümle.", "Beyaz önlüklü doktor.", "white coat.",
  g=SC(dict(bg="ap_hastane", kisiler=[("doktor", "yan_duz", 0.65, 0.72, True), ("yusuf", "yan_duz", 0.3, 0.55)])), tarif="Doktor ve Yusuf.", beceri="present continuous",
  surum=2)

# ---------------- OYSS
OY("G1", "OYSS (görselli)", "orta",
   'Two people are in the pictures I and II. **Write** two sentences for each with has got / is wearing.',
   [P("**Write** about person I.", "She has got long hair. She is wearing a pink dress.", 3, "Her doğru cümle 1,5 puan; biri doğruysa 1."),
    P("**Write** about person II.", "He has got white hair. He is wearing a waistcoat.", 3, "Her doğru cümle 1,5 puan; biri doğruysa 1.")],
   "has got / is wearing.", g=SC(dict(tur="panel", sutun=2, satir=1, paneller=[dict(zemin_renk=K.P["acik_sari"], kisiler=[("ece", "on_duz", 0.5, 0.78)]), dict(zemin_renk=K.P["acik_sari"], kisiler=[("dede", "on_duz", 0.5, 0.8)])]),
                                    [bant(2, 1, 0.12, ["I", "II"])], boyut=(1600, 800)), tarif="Ece ve dede.", beceri="betimleme",
  surum=2)

OY("G1", "OYSS (bağlam)", "orta",
   "Three friends tell you their problems. **Write** advice with should / shouldn't.",
   [P("\"I've got a headache.\"", "You should rest. You shouldn't watch TV.", 2), P("\"I've got a toothache.\"", "You should go to the dentist.", 2), P("\"I'm tired.\"", "You should go to bed early.", 2)],
   "should/shouldn't.", uyaran="metin", beceri="tavsiye",
  surum=2)

OY("G1", "OYSS (bağlam)", "zor",
   'Kerem wrote about his brother, but he made three mistakes:\n"My brother have got short hair. He are very funny. Today he wear a green T-shirt."',
   [P("**Rewrite** correctly.", "My brother has got short hair. He is very funny. Today he is wearing a green T-shirt.", 6, "Her düzeltme 2 puan.")],
   "Dil bilgisi düzeltme.", uyaran="metin", beceri="düzeltme",
  surum=2)

OY("P1", "OYSS (bağlam)", "kolay",
   'Ms Kaya writes six words on the board: **knee – know – kind – kite – knife – keep**',
   [P("**Write** the words with a silent k.", "knee, know, knife", 3, "Her doğru 1 puan.")],
   "Sessiz harf.", uyaran="metin", beceri="sesletim",
  surum=2)

OY("G1", "OYSS (görselli)", "orta",
   "Kerem and Ayşe make a table about their pets. **Write** sentences with has got / hasn't got.",
   [P("**Write** three sentences.", "Kerem has got a dog. Ayşe hasn't got a dog. Ayşe has got a cat.", 6, "Her doğru 2 puan.")],
   "has/hasn't got.", g=TABLO(["", "dog", "cat"], [["Kerem", "@tik", "@carpi"], ["Ayşe", "@carpi", "@tik"]], ikon_sutun=["kerem_on_duz", "ayse_on_duz"], renk="#D9F0D3"), uyaran="tablo", tarif="Evcil hayvan tablosu.", beceri="has got",
  surum=2)
