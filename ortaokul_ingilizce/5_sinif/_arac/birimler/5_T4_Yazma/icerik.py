# 5. sınıf · Theme 4 Family Life · Yazma (W1–W6) · 20 test + 5 OYSS
exec(open(KOK + "/birimler/_t4ortak.py", encoding="utf-8").read())

MODEL = ("<b>My Family's Sunday</b>\nHi! I'm Zeynep. There are five people in my family. On Sundays, my father gets up early and makes breakfast. "
         "My mother waters the flowers in the garden. My grandmother knits and my brother plays football. In the evening, we always watch a film together. I love Sundays!")

# 1
T("K2 En uygun", "kolay", "W1",
  "Ms Aydın writes a new writing task on the board. Before writing, Elif makes a list of ideas.\n\n**According to the task on the board, which idea is useful for the paragraph?**",
  "what my family members do on Saturdays",
  [("the rules of my school library", "Konu dışı (okul kuralları)."), ("the countries on the world map", "Konu dışı."), ("my timetable for Monday lessons", "Hafta sonu değil, ders programı.")],
  "Yazmaya hazırlıkta konuyla ilgili fikirler seçilir.", "Konu: ailenin hafta sonu.", "Aile üyelerinin Cumartesi etkinlikleri uygundur.",
  g=V.pano("Writing Task", [("kalem", "Topic: My Family's Weekend"), ("✓", "Who is in your family?"), ("✓", "What do they do on Saturday and Sunday?"), ("✓", "Write 5–6 sentences.")], renk=V.MAVI, punto=44),
  cizim="Tahtadaki yazma görevi: konu 'My Family's Weekend', kim, ne yapar, 5-6 cümle.", uyaran="yönerge panosu", beceri="yazma öncesi fikir seçme")

# 2
T("K6 Eşleştirme", "orta", "W1",
  "Ali plans his paragraph about his family's hobbies. He looks at the pictures (I–IV) and writes notes.\n1. reads books  2. rides a bike  3. plays the piano  4. paints pictures\n\n**Which of the following matches the notes with the pictures correctly?**",
  "1 – II, 2 – IV, 3 – I, 4 – III",
  [("1 – IV, 2 – II, 3 – I, 4 – III", "Kitap ile bisikleti karıştırma."), ("1 – II, 2 – IV, 3 – III, 4 – I", "Piyano ile resmi karıştırma."), ("1 – I, 2 – IV, 3 – II, 4 – III", "Piyano ile kitabı karıştırma.")],
  "Notu resimdeki etkinlikle eşle.", "I piyano, II kitap, III tuval, IV bisiklet.", "1–II, 2–IV, 3–I, 4–III.",
  g=panel([p_piyano(), p_kitap(), p_resim(), p_bisiklet(kisi="yusuf")], 2, 2, ["I", "II", "III", "IV"]),
  cizim="4 panel: piyano çalan anne, elinde kitapla okuyan büyükbaba, fırçayla tuvale resim yapan büyükanne, bisiklete binen çocuk.", uyaran="resim", beceri="yazma notu hazırlama")

# 3
T("K1 Öncüllü", "orta", "W2",
  "Zeynep writes a paragraph for her English class, and the teacher uses it as a model.\n\n" + MODEL + "\n\nI. The paragraph has a title.\nII. Zeynep writes about each family member's activity.\nIII. Zeynep writes about her school subjects.\n\n**Which statements about Zeynep's model are correct?**",
  "I and II",
  [("I only", "Aile üyelerinin etkinliklerini görmeme."), ("II and III", "Başlığı fark etmeme; okul derslerini varsayma."), ("I, II and III", "III'ü sınamama.")],
  "Modelin parçalarını (başlık, kişiler, etkinlikler) tanı.", "Başlık 'My Family's Sunday'; her üyenin etkinliği var; ders yok.", "I ve II doğru.",
  g=panel([p_kahvalti(kx=0.2, h=0.62, a=0.625), p_sula(kx=0.18, h=0.62, a=0.625, kisi="anne"), p_orgu(kx=0.35, h=0.6, a=1.0), p_futbol(kx=0.3, h=0.55)],
          4, 1, ["Dad", "Mum", "Grandma", "Brother"], H=480),
  cizim="4 panel: kahvaltı hazırlayan baba, çiçek sulayan anne, örgü ören büyükanne, futbol oynayan ağabey.", uyaran="resim", beceri="modeli anlama")

# 4
T("K3 Olumsuz kök", "orta", "W2", kt="olumsuz",
  kok="The class talks about Zeynep's model paragraph in question 3. They list the things in it.\n\n**Which thing is <u>NOT</u> in Zeynep's model?**",
  dogru="the time Zeynep goes to bed",
  celd=[("the number of people in her family", "'five people' var."), ("an activity the whole family does together", "'watch a film together' var."), ("Zeynep's feeling about Sundays", "'I love Sundays!' var.")],
  ilke="Her öğeyi modelde ara.", veri="Modelde yatma saati yok.", sonuc="Yatma saati yok.",
  uyaran="metin", beceri="modeli çözümleme")

# 5
T("K8 Boşluk doldurma", "kolay", "W4",
  "Can is writing about his mother, and he adds a photo of her at work.\nMy mother is a vet. She ______ sick animals every day.\n\n**Which word completes Can's sentence about the photo?**",
  "helps",
  [("help", "She ile -s ekini unutma."), ("cooks", "Mesleğe ve resme uymayan fiil."), ("plays", "Anlamca mesleğe uymuyor.")],
  "Mesleğe uygun fiili doğru biçimde seç.", "vet = veteriner; resim: köpeği muayene eden anne.", "helps.",
  g=sahne(dict(bg="ap_hastane", kisiler=[("anne", "yan_duz", 0.35, 0.72)], nesneler=[("kopek", 0.65, 0.95, 0.25)])),
  cizim="Klinikte köpeği muayene eden veteriner anne.", uyaran="resim", beceri="cümle kurma")

# 6
T("Tip3k Karar", "orta", "W5",
  "Elif wants to write an invitation to her grandparents for a family dinner. Look at her family's weekly evening plan. Each picture shows a course or a match <b>outside the house</b>. The dinner must be on an evening when <b>everyone in her family is free</b>.\n\n**Which sentence should Elif write in her invitation?**",
  "Please come to dinner on Friday evening.",
  [("Please come to dinner on Monday evening.", "Pazartesi annenin kursu var."), ("Please come to dinner on Wednesday evening.", "Çarşamba babanın futbolu var."), ("Please come to dinner on Thursday evening.", "Perşembe Elif'in piyanosu var.")],
  "Plandaki boş akşamı bularak davet cümlesine dönüştür.", "Pzt resim, Çar futbol, Per piyano, Cuma boş.", "Cuma akşamı.",
  g=program([["boya_paleti", "futbol_topu", "piyano_dik", None]], ["Monday", "Wednesday", "Thursday", "Friday"], ["evening"]),
  cizim="Haftalık akşam planı: Pzt resim, Çar futbol, Per piyano, Cuma boş.", uyaran="tablo", beceri="bilgiyi davete dönüştürme")

# 7
T("K5 Çok sütunlu", "zor", "W3",
  "Kerem uses Zeynep's model (question 3) to write about his own family. He needs a <b>title</b> and a <b>last sentence</b>.\n\n**Which of the following is the best choice?**",
  ["My Family's Saturday", "I love Saturdays!"],
  [(["My School Day", "I love Saturdays!"], "Başlık konuyla uyumsuz."), (["My Family's Saturday", "My school has a big garden."], "Son cümle konu dışı."), (["My Best Friend", "See you tomorrow!"], "İkisi de modele uymuyor.")],
  "Modeldeki başlık ve kapanış cümlesi kalıbını yeni konuya uyarla.", "Model: 'My Family's Sunday' … 'I love Sundays!'", "Başlık ve kapanış birlikte uyumlu.",
  sutun=["Title", "Last sentence"], uyaran="metin", beceri="modele göre düzenleme")

# 8
T("K7 Sıralama", "kolay", "W3",
  "Ece writes about her grandfather's day. Put her sentences in order.\nI. After lunch, he sleeps for an hour.\nII. My grandfather gets up at six o'clock.\nIII. In the evening, he tells us stories.\nIV. In the morning, he walks in the park.\n\n**Which is the correct order?**",
  "II – IV – I – III",
  [("IV – II – I – III", "Kalkmadan yürüyüş."), ("II – I – IV – III", "Öğleden sonrayı sabahtan önce koyma."), ("II – IV – III – I", "Akşamı öğleden önce koyma.")],
  "Zaman ifadeleri (six o'clock, morning, after lunch, evening) sırayı verir.", "kalkış → sabah → öğle → akşam.", "II – IV – I – III.",
  uyaran="metin", beceri="paragraf düzenleme")

# 9
T("K2 En uygun (grafik)", "orta", "W5", grafik=True,
  kok="Defne asked her classmates: <b>Who cooks dinner in your family?</b> She wants to write one sentence for the class newspaper using the chart.\n\n**Which sentence should Defne write?**",
  dogru="In most families, mothers cook dinner.",
  celd=[("In most families, grandmothers cook dinner.", "İkinci sütunu en yüksek sanma."), ("Fathers never cook dinner in our class.", "Babalar sütunu 5; 'never' yanlış."),
        ("Children cook dinner in most families.", "En kısa sütunu genelleme.")],
  ilke="Grafikteki en büyük değeri doğru bir cümleyle aktar.", veri="anneler 12, babalar 5, büyükanneler 7, çocuklar 2.", sonuc="Çoğu ailede anneler yemek yapar.",
  g=cubuk([12, 5, 7, 2], ["anne_on_duz", "baba_on_duz", "nine_on_duz", "ali_on_duz"], ["mothers", "fathers", "grandmothers", "children"], 14, 7),
  cizim="Portreli sütun grafiği: anneler 12, babalar 5, büyükanneler 7, çocuklar 2.", uyaran="grafik", beceri="grafiği yazıya aktarma")

# 10
T("K13 Görüş değerlendirme", "zor", "W6", kt="görüş", grafik=True,
  kok="Defne also writes her survey results in a table. Four students write a sentence about the results and check their own writing.\n<i>Ali:</i> \"Fathers cook dinner in five families.\" — I think my sentence is true.\n<i>Elif:</i> \"Grandmothers cook more than mothers.\" — I think my sentence is true.\n<i>Can:</i> \"Children cook in two families.\" — I think my sentence is true.\n<i>Emre:</i> \"Grandmothers cook in seven family.\" — I think my sentence has no mistakes.\n\n**According to the table, whose self-checks are right?**",
  dogru="Ali and Can",
  celd=[("Ali and Elif", "Elif'in cümlesini grafikle sınamama."), ("Can and Emre", "Emre'nin 'family' (çoğul) hatasını görmeme."), ("Ali, Can and Emre", "Emre'nin dil hatasını önemsememe.")],
  ilke="Hem bilginin doğruluğunu hem dil doğruluğunu değerlendir.", veri="babalar 5, çocuklar 2; büyükanneler 7 < anneler 12; 'seven family' hatalı.",
  sonuc="Ali ve Can'ın değerlendirmesi doğru.",
  g=V.tablo(["Who cooks dinner?", "Number of families"], [["mothers", "12"], ["fathers", "5"], ["grandmothers", "7"], ["children", "2"]], baslik="Defne's Survey · Dinner at Home", renk=V.TURUNCU, punto=42,
             satir_ikon=["ikon:anne_on_duz", "ikon:baba_on_duz", "ikon:nine_on_duz", "ikon:ali_on_duz"]),
  cizim="Tablo: anneler 12, babalar 5, büyükanneler 7, çocuklar 2.", uyaran="grafik", beceri="yazıyı değerlendirme")

# 11
T("Görsel seçenek", "kolay", "W4",
  "Yusuf wrote: \"My uncle is a farmer. He gets up early and feeds the cows.\"\n\n**Which picture can Yusuf use with his text?**",
  "IV",
  [("I", "Mutfak; çiftçi değil."), ("II", "Hastane; meslek uyuşmaz."), ("III", "Okul; ilgisiz.")],
  "Yazının içeriğine uygun resmi seç.", "I mutfak, II hastane, III okul bahçesi, IV çiftlik ve inek.", "Cevap IV.",
  g=panel([dict(bg="ap_mutfak"), dict(bg="ap_hastane"), dict(bg="ap_okul_bahce"), dict(bg="ap_ciftlik", nesneler=[("inek", 0.6, 0.95, 0.4)])], 4, 1, ["I", "II", "III", "IV"], H=480),
  cizim="4 panel yer: mutfak, hastane, okul bahçesi, inekli çiftlik.", uyaran="resim", beceri="metin-görsel uyumu")

# 12
T("K9 D/Y dizisi", "orta", "W6",
  "Ayşe finishes her paragraph about her family. Then she checks it with a checklist.\n\n"
  "1. My paragraph is about my family.\n2. All my verbs are correct.\n3. I write about my parents' jobs.\n4. I write about a weekend activity.\n\n**According to Ayşe's paragraph, which shows True (T) and False (F) for her checklist in order?**",
  "T – F – T – T",
  [("T – T – T – T", "'father work' hatasını görmeme."), ("T – F – F – T", "Meslek cümlelerini görmeme."), ("F – F – T – T", "Konuyu doğru belirlememe.")],
  "Kontrol listesini paragrafla tek tek karşılaştır.", "'My father work' -s eksik.", "T – F – T – T.",
  g=V.pano("Ayşe's Paragraph · My Family", [(None, "My family is big."), ("baba_on_duz", "My father work in a bank."), ("anne_on_duz", "My mother is a nurse."), ("dede_on_duz", "On Saturdays, we visit my grandparents.")], renk=V.PEMBE, punto=44),
  cizim="Ayşe'nin paragrafı panoda (father work hatası dahil).", uyaran="metin panosu", beceri="öz değerlendirme")

# 13
T("K10 Hata bulma", "orta", "W3", kt="olumsuz",
  kok="Emre writes a paragraph about his mother for the school magazine, but one sentence does not fit.\n\n**Which sentence in Emre's paragraph should he <u>remove</u>?**",
  dogru="III",
  celd=[("I", "Anneyle ilgili; uyumlu."), ("II", "Annenin rutini; uyumlu."), ("IV", "Annenin akşam etkinliği; uyumlu.")],
  ilke="Paragraf tek konu (anne) etrafında düzenlenir.", veri="(III) Emre'nin sevdiği renk.", sonuc="III çıkarılmalı.",
  g=V.pano("Emre's Paragraph · My Mother", [("ogrt_k_on_duz", "(I) My mother is a teacher."), ("okul_servisi", "(II) She goes to school by bus every morning."), ("boya_paleti", "(III) My favourite colour is blue."), ("kitap_acik", "(IV) In the evening, she reads books.")], renk=V.YESIL, punto=42),
  cizim="Emre'nin paragrafı (I-IV) ikonlu panoda.", uyaran="metin panosu", beceri="paragraf bütünlüğü")

# 14
T("K2 En uygun", "zor", "W4", uzun=True,
  kok="Elif wants to write about her father's hobby in two sentences. The notes are: <i>father – photography – takes photos of birds – on Sundays</i>\n\n**Which of the following is the best text?**",
  dogru="My father's hobby is photography. He takes photos of birds on Sundays.",
  celd=[("My father hobby is photography. He take photos of birds on Sundays.", "İyelik (-'s) ve -s eki hataları."),
        ("My father is a photographer at a bank. He never takes photos at the weekend.", "Notlarla çelişir."),
        ("Photography is my hobby. I take photos of birds with my father on Sundays.", "Babanın değil kendi hobisini anlatır.")],
  ilke="Notların hepsini doğru dil bilgisiyle cümleye dönüştür.", veri="Notlar: baba, fotoğrafçılık, kuş fotoğrafları, Pazar.", sonuc="İlk metin notlara ve dile uygun.",
  uyaran="metin", beceri="notlardan cümle kurma")

# 15
T("K8 Boşluk doldurma", "kolay", "W5",
  "Can is writing a message to his cousin about his family's plan.\n\n**Which of the following completes Can's message?**",
  "We visit Grandma every Sunday. Come with us!",
  [("I'm from Türkiye. I'm Turkish.", "Mesajın konusu (Pazar planı) ile ilgisiz."), ("My favourite lesson is maths.", "Konu dışı."), ("He is a doctor at a hospital.", "Kim olduğu belirsiz; plana cevap değil.")],
  "Mesaj soruya cevap vermeli ve sonraki mesajla uyumlu olmalı.", "Cousin: 'What do you do on Sundays?' Can: '______' Cousin: 'Great! I love Grandma's cakes.'", "Büyükanne ziyareti cümlesi uyar.",
  g=sohbet("emre", "can", [("sol", "What do you usually do on Sundays?"), ("sag", "______"), ("sol", "Great! I love Grandma's cakes. See you on Sunday!")]),
  cizim="Can ile kuzeninin mesajlaşma ekranı.", uyaran="sohbet ekranı", beceri="mesaj yazma")

# 16
T("K3 Olumsuz kök", "kolay", "W1", kt="olumsuz",
  kok="Kerem is going to write about his grandmother's day. Look at the pictures he chose.\n\n**Which word does Kerem <u>NOT</u> need for his text?**",
  dogru="swim",
  celd=[("cook", "Mutfak/çorba resmi var."), ("water", "Sulama kabı resmi var."), ("knit", "Atkı resmi var.")],
  ilke="Yazmaya hazırlıkta resimlere uygun sözcükleri seç.", veri="Resimler: çorba, sulama kabı, atkı.", sonuc="Yüzme yok.",
  g=ikon_satiri(["corba_kase", "sulama_kabi", "atki"], ["", "", ""], H=480),
  cizim="Üç ikon kartı: çorba, sulama kabı, atkı.", uyaran="resim", beceri="yazma öncesi sözcük seçme")

# 17
T("K1 Öncüllü", "zor", "W5",
  "Yusuf is writing about his family's weekend. He uses a table (✓ = does it at the weekend) and writes:\nI. My dad rides his bike at the weekend.\nII. My grandpa plays chess and does gardening at the weekend.\nIII. My mum doesn't do gardening at the weekend.\n\n**Which of Yusuf's sentences are true according to the table?**",
  "I and II",
  [("I only", "Büyükbabanın iki etkinliğini görmeme."), ("II and III", "Annenin bahçe ✓ işaretini görmeme; I'i atlama."), ("I, II and III", "III'ü sınamama.")],
  "Tablodaki bilgiyi cümlelerle karşılaştır.", "Mum: ✓ ✗ ✗ · Dad: ✗ ✓ ✗ · Grandpa: ✓ ✗ ✓.", "I ve II doğru; III yanlış.",
  g=tablo_resim(["anne", "baba", "dede"], ["sulama_kabi", "bisiklet", "satranc"], [["tik", "carpi", "carpi"], ["carpi", "tik", "carpi"], ["tik", "carpi", "tik"]]),
  cizim="Tablo: anne, baba, büyükbaba × bahçe, bisiklet, satranç.", uyaran="tablo", beceri="tablodan yazıya aktarma")

# 18
T("K7 Sıralama", "orta", "W2",
  "Defne writes an e-mail about her family to her pen friend Lisa. Her teacher cuts the e-mail into four parts for a class activity.\n\n**Which is the correct order of the parts?**",
  "II – III – IV – I",
  [("II – IV – I – III", "Kapanıştan sonra gövde yazma."), ("III – II – IV – I", "Hitaptan önce gövde."), ("I – II – III – IV", "Kapanışı başa koyma.")],
  "E-posta: hitap → gövde → soru → kapanış.", "Hi Lisa → aile → soru → Love, Defne.", "II – III – IV – I.",
  g=V.kartlar([dict(baslik="I", satirlar=["Write soon!", "Love, Defne"], renk=V.MOR), dict(baslik="II", satirlar=["Hi Lisa,"], renk=V.MAVI),
               dict(baslik="III", satirlar=["My family is small.", "My mum is a pilot and", "my dad is a cook."], renk=V.YESIL), dict(baslik="IV", satirlar=["How is your family?"], renk=V.TURUNCU)], sutun=2, W=1600, H=760, punto=42),
  cizim="Dört kesik e-posta parçası kartı (I-IV).", uyaran="kart", beceri="e-posta modeli")

# 19
T("K13 Görüş değerlendirme", "zor", "W6", kt="görüş",
  kok="For homework, four students write one sentence about a photo of a family at home.\n<i>Ali:</i> The father is reading a newspaper.\n<i>Can:</i> The boy is holding a cat.\n<i>Ece:</i> The mother is watching TV.\n<i>Emre:</i> The family is having a picnic in the park.\n\n**Whose sentences describe the photo correctly?**",
  dogru="Ali and Can",
  celd=[("Ali and Ece", "Resimde anne yok."), ("Can and Emre", "Yeri park sanma."), ("Ali, Can and Ece", "Ece'nin cümlesini sınamama.")],
  ilke="Yazdığın cümleyi resimle karşılaştırarak değerlendir.", veri="Salonda baba gazete okuyor; oğlu kucağında kedi tutuyor; anne yok.", sonuc="Ali ve Can doğru.",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.3, 0.6), ("can", "yan_kedi_kucakta", 0.68, 0.56, True)], nesneler=[("gazete", 0.38, 0.55, 0.16, "merkez")])),
  cizim="Salonda gazete okuyan baba ve kucağında kedi tutan oğlu.", uyaran="resim", beceri="yazıyı değerlendirme")

# 20
T("K6 Eşleştirme", "orta", "W4",
  "Defne is writing about her family's interests. She needs to join the sentence beginnings with the endings.\n1. My brother loves music, so  2. My grandmother likes plants, so  3. My father loves sports, so  4. My mother likes animals, so\n"
  "a) he goes to the gym.  b) she works at a zoo.  c) he plays the guitar.  d) she has a big garden.\n\n**Which option joins Defne's sentences correctly?**",
  "1 – c, 2 – d, 3 – a, 4 – b",
  [("1 – a, 2 – d, 3 – c, 4 – b", "Müzik ile sporu ters eşleme."), ("1 – c, 2 – b, 3 – a, 4 – d", "Bitki ile hayvanı karıştırma."), ("1 – c, 2 – d, 3 – b, 4 – a", "Zamir (he/she) uyumuna bakmama.")],
  "'so' sonucu bildirir; ilgi ile etkinliği ve zamiri eşle.", "music→guitar, plants→garden, sports→gym, animals→zoo.", "1–c, 2–d, 3–a, 4–b.",
  uyaran="metin", beceri="cümle kurma")

# ---------------- OYSS
O("kolay", "W1", "You are going to write about your family. Look at the example mind map and make notes.",
  [("Write the names of three family members.", "mother, father, brother / Ayşe, Mehmet, Ali", 3, "Üç yerine iki aile üyesi yazılmışsa 2, bir üye yazılmışsa 1 puan."),
   ("Write one hobby or routine for each of them.", "Mum: cooks; Dad: rides a bike; brother: plays football.", 3, "İki üye için hobi/rutin yazılmışsa 2, bir üye için yazılmışsa 1 puan.")],
  "Yazma öncesi fikir haritası.",
  g=sahne(dict(ham=[lambda W, H: K.ikon("ali_on_duz")(0.5 * W, 0.5 * H, 0.22 * H) + K.line(0.5 * W, 0.4 * H, 0.5 * W, 0.22 * H, sw=4) + K.line(0.43 * W, 0.55 * H, 0.22 * W, 0.72 * H, sw=4) + K.line(0.57 * W, 0.55 * H, 0.78 * W, 0.72 * H, sw=4)
                    + K.ikon("anne_on_duz")(0.5 * W, 0.12 * H, 0.18 * H) + K.ikon("baba_on_duz")(0.18 * W, 0.8 * H, 0.18 * H) + K.ikon("nine_on_duz")(0.82 * W, 0.8 * H, 0.18 * H)
                    + K.ikon("kek")(0.65 * W, 0.12 * H, 0.14 * H) + K.ikon("bisiklet")(0.33 * W, 0.9 * H, 0.14 * H) + K.ikon("atki")(0.67 * W, 0.9 * H, 0.14 * H)]),
        [kutu(0.4, 0.62, 0.2, 0.06, "My family", kalin=True, maks=34)]),
  cizim="Fikir haritası örneği: ortada çocuk; anne (pasta), baba (bisiklet), büyükanne (atkı).", uyaran="şema", beceri="yazmaya hazırlık")
O("orta", "W2", "Zeynep's teacher shares her paragraph with the class as a model.\n\n" + MODEL,
  [("Write the title of the paragraph.", "My Family's Sunday", 2, None),
   ("Write what Zeynep's father and mother do on Sundays.", "Her father makes breakfast. Her mother waters the flowers.", 4, "Babanın (breakfast) ya da annenin (flowers) etkinliğinden yalnız biri doğruysa 2 puan."),
   ("Write what the family does together in the evening.", "They watch a film together.", 2, None)],
  "Modeldeki başlık ve içerik öğeleri.", uyaran="metin", beceri="modeli anlama",
  g=panel([p_kahvalti(kx=0.25, h=0.66, a=0.625), p_sula(bg="ap_koy", kx=0.2, h=0.6, a=0.625, kisi="anne"), p_orgu(bg="ap_yatak_oda", kx=0.4, h=0.6, a=1.0), p_futbol(bg="ap_okul_bahce", kx=0.32, h=0.55)],
          4, 1, ["Dad", "Mum", "Grandma", "Brother"], H=480),
  cizim="Zeynep'in ailesi 4 panel.")
O("orta", "W5", "Yusuf's family is busy at the weekend. Yusuf makes a chart of their activities (✓ = does it at the weekend).",
  [("Write a sentence about Grandpa.", "Grandpa plays chess and does gardening at the weekend.", 3, "Satranç ya da bahçe işinden yalnız biri yazılmışsa 2 puan."),
   ("Write a negative sentence about Dad.", "Dad doesn't play chess at the weekend.", 3, "Babanın yapmadığı etkinlik doğru ama 'don't play' / 'doesn't plays' yazılmışsa 1 puan."),
   ("Write a short message (2 sentences) to Yusuf's grandpa. Invite him to a chess game.", "Hi Grandpa! Do you want to play chess with me on Saturday? (Davet 2 + gün/etkinlik 2.)", 4, "Satranç daveti var ama gün belirtilmemişse 2 puan.")],
  "Tablodaki bilgiyi yeni yazılara dönüştürme.",
  g=V.tablo(["", "gardening", "cycling", "chess"], [["Mum", "✓", "✗", "✗"], ["Dad", "✗", "✓", "✗"], ["Grandpa", "✓", "✗", "✓"]], baslik="Yusuf's Family · Weekend", renk=V.MOR, punto=40,
             ikon_baslik=["", "sulama_kabi", "bisiklet", "satranc"], satir_ikon=["anne", "baba", "dede"]),
  cizim="Başlık ikonlu tablo: Mum bahçe; Dad bisiklet; Grandpa bahçe ve satranç.", uyaran="tablo", beceri="bilgiyi yazıya dönüştürme")
O("zor", "W4", "Write a paragraph (4–5 sentences) about your family's weekend. Use Zeynep's model. Include a title, family members, their activities and a last sentence.",
  [("Write your paragraph.", "My Family's Saturday. There are four people in my family. My father plays tennis. My mother reads books. We have dinner together in the evening. I love Saturdays! (Başlık 2 + üye/etkinlik 4 + kapanış 2 + dil 2.)", 10,
    "Başlık yoksa 8; kapanış cümlesi yoksa 8; yalnız bir aile üyesi ve etkinliği varsa 6; üye-etkinlik var ama fiiller -s almamışsa 5; yalnız başlık ve bir cümle ise 2 puan.")],
  "Modele göre bireysel paragraf yazma.", uyaran="yönerge", beceri="paragraf yazma",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "on_duz", 0.2, 0.7), ("anne", "on_duz", 0.4, 0.66), ("kerem", "on_el_sallayan", 0.6, 0.5), ("ece", "on_mutlu", 0.8, 0.48)])),
  cizim="Salonda dört kişilik aile.")
O("zor", "W6", "Ayşe writes a paragraph about her family, but she makes some verb mistakes.\nMy family is big. My father work in a bank. My mother is a nurse. She go to the hospital by car. On Saturdays, we visits my grandparents.",
  [("Find three verb mistakes and write the correct forms.", "works, goes, visit", 6, "Her doğru düzeltme (works / goes / visit) 2 puan; iki düzeltme 4, bir düzeltme 2 puan."),
   ("Write one sentence Ayşe can add to make her paragraph better.", "My grandmother makes cakes for us. / I love my family.", 2, None)],
  "Yazıyı değerlendirip düzeltme.", uyaran="metin", beceri="öz değerlendirme ve düzeltme")
