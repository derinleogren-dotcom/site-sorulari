# 5. sınıf · Theme 4 Family Life · Yazma (W1–W6) · 20 test + 5 OYSS
exec(open("/home/user/ing5/birimler/_t4ortak.py", encoding="utf-8").read())

MODEL = ("<b>My Family's Sunday</b>\nHi! I'm Zeynep. There are five people in my family. On Sundays, my father gets up early and makes breakfast. "
         "My mother waters the flowers in the garden. My grandmother knits and my brother plays football. In the evening, we always watch a film together. I love Sundays!")

# 1
T("K2 En uygun", "kolay", "W1",
  "Your teacher says: \"Write a paragraph about your family's weekend.\" Before you write, you make a list of ideas.\n\n**Which idea is useful for this paragraph?**",
  "what my family members do on Saturdays",
  [("the rules of my school library", "Konu dışı (okul kuralları)."), ("the countries on the world map", "Konu dışı."), ("my timetable for Monday lessons", "Hafta sonu değil, ders programı.")],
  "Yazmaya hazırlıkta konuyla ilgili fikirler seçilir.", "Konu: ailenin hafta sonu.", "Aile üyelerinin Cumartesi etkinlikleri uygundur.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_gosteren", 0.25, 0.75), ("elif", "yan_oturan", 0.7, 0.55, True)]),
          [], ), cizim="Sınıfta yazma görevini veren öğretmen ve not alan Elif.", uyaran="resim", beceri="yazma öncesi fikir seçme")

# 2
T("K6 Eşleştirme", "orta", "W1",
  "Ali plans his paragraph about his family's hobbies. He looks at the pictures (I–IV) and writes notes.\n1. reads books  2. rides a bike  3. plays the piano  4. paints pictures\n\n**Which of the following matches the notes with the pictures correctly?**",
  "1 – II, 2 – IV, 3 – I, 4 – III",
  [("1 – IV, 2 – II, 3 – I, 4 – III", "Kitap ile bisikleti karıştırma."), ("1 – II, 2 – IV, 3 – III, 4 – I", "Piyano ile resmi karıştırma."), ("1 – I, 2 – IV, 3 – II, 4 – III", "Piyano ile kitabı karıştırma.")],
  "Notu resimdeki etkinlikle eşle.", "I piyano, II kitap, III tuval, IV bisiklet.", "1–II, 2–IV, 3–I, 4–III.",
  g=panel([dict(bg="ap_salon", kisiler=[("anne", "yan_oturan", 0.3, 0.6)], nesneler=[("piyano_dik", 0.65, 0.97, 0.5)]),
           hobi("dede", "yan_oturan", "ap_salon", "kitap_acik", kx=0.35, nx=0.5, ny=0.5, nh=0.16, capa="merkez"),
           dict(bg="ap_salon", kisiler=[("nine", "yan_duz", 0.3, 0.68)], nesneler=[("tuval_sovale", 0.65, 0.97, 0.55)]),
           hobi("baba", "yan_duz", "ap_park", "bisiklet", nh=0.35)], 2, 2, ["I", "II", "III", "IV"]),
  cizim="4 panel: piyano başında anne, kitap okuyan büyükbaba, tuvalde büyükanne, bisikletli baba.", uyaran="resim", beceri="yazma notu hazırlama")

# 3
T("K1 Öncüllü", "orta", "W2",
  "Read Zeynep's model paragraph.\n\n" + MODEL + "\n\nI. The paragraph has a title.\nII. Zeynep writes about each family member's activity.\nIII. Zeynep writes about her school subjects.\n\n**Which of the statements about the model are correct?**",
  "I and II",
  [("I only", "Aile üyelerinin etkinliklerini görmeme."), ("II and III", "Başlığı fark etmeme; okul derslerini varsayma."), ("I, II and III", "III'ü sınamama.")],
  "Modelin parçalarını (başlık, kişiler, etkinlikler) tanı.", "Başlık 'My Family's Sunday'; her üyenin etkinliği var; ders yok.", "I ve II doğru.",
  g=panel([dict(bg="ap_mutfak", kisiler=[("baba", "yan_duz", 0.4, 0.72)]), dict(bg="ap_park", kisiler=[("anne", "yan_duz", 0.35, 0.72)], nesneler=[("sulama_kabi", 0.6, 0.95, 0.2)]),
           dict(bg="ap_salon", kisiler=[("nine", "yan_oturan", 0.4, 0.62)], nesneler=[("atki", 0.55, 0.55, 0.18, "merkez")]), dict(bg="ap_park", kisiler=[("emre", "yan_kosan", 0.4, 0.6)], nesneler=[("futbol_topu", 0.7, 0.95, 0.15)])],
          4, 1, ["Dad", "Mum", "Grandma", "Brother"], H=480),
  cizim="4 panel: kahvaltı hazırlayan baba, çiçek sulayan anne, örgü ören büyükanne, futbol oynayan ağabey.", uyaran="resim", beceri="modeli anlama")

# 4
T("K3 Olumsuz kök", "orta", "W2", kt="olumsuz",
  kok="Read Zeynep's model paragraph in question 3 again.\n\n**Which of the following is <u>NOT</u> in the model?**",
  dogru="the time Zeynep goes to bed",
  celd=[("the number of people in her family", "'five people' var."), ("an activity the whole family does together", "'watch a film together' var."), ("Zeynep's feeling about Sundays", "'I love Sundays!' var.")],
  ilke="Her öğeyi modelde ara.", veri="Modelde yatma saati yok.", sonuc="Yatma saati yok.",
  uyaran="metin", beceri="modeli çözümleme")

# 5
T("K8 Boşluk doldurma", "kolay", "W4",
  "Can is writing about his mother. Look at the picture.\nMy mother is a vet. She ______ sick animals every day.\n\n**Which of the following completes Can's sentence?**",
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
  kok="Four students wrote a sentence about the chart in question 9 and checked their own writing.\n<i>Ali:</i> \"Fathers cook dinner in five families.\" — I think my sentence is true.\n<i>Elif:</i> \"Grandmothers cook more than mothers.\" — I think my sentence is true.\n<i>Can:</i> \"Children cook in two families.\" — I think my sentence is true.\n<i>Emre:</i> \"Grandmothers cook in seven family.\" — I think my sentence has no mistakes.\n\n**Whose self-checks are right?**",
  dogru="Ali and Can",
  celd=[("Ali and Elif", "Elif'in cümlesini grafikle sınamama."), ("Can and Emre", "Emre'nin 'family' (çoğul) hatasını görmeme."), ("Ali, Can and Emre", "Emre'nin dil hatasını önemsememe.")],
  ilke="Hem bilginin doğruluğunu hem dil doğruluğunu değerlendir.", veri="babalar 5, çocuklar 2; büyükanneler 7 < anneler 12; 'seven family' hatalı.",
  sonuc="Ali ve Can'ın değerlendirmesi doğru.",
  g=cubuk([12, 5, 7, 2], ["anne_on_duz", "baba_on_duz", "nine_on_duz", "ali_on_duz"], ["mothers", "fathers", "grandmothers", "children"], 14, 7),
  cizim="Aynı grafik.", uyaran="grafik", beceri="yazıyı değerlendirme")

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
  "Ayşe checks her paragraph with a checklist.\n<i>Ayşe's paragraph:</i> My family is big. My father work in a bank. My mother is a nurse. On Saturdays, we visit my grandparents.\n\n"
  "1. My paragraph is about my family.\n2. All my verbs are correct.\n3. I write about my parents' jobs.\n4. I write about a weekend activity.\n\n**Which of the following shows True (T) and False (F) for Ayşe's checklist in order?**",
  "T – F – T – T",
  [("T – T – T – T", "'father work' hatasını görmeme."), ("T – F – F – T", "Meslek cümlelerini görmeme."), ("F – F – T – T", "Konuyu doğru belirlememe.")],
  "Kontrol listesini paragrafla tek tek karşılaştır.", "'My father work' -s eksik.", "T – F – T – T.",
  g=sahne(dict(bg="ap_salon", kisiler=[("ayse", "yan_oturan", 0.4, 0.55)], masa=[(0.5, 0.64, 0.35)], nesneler=[("kitap_acik", 0.66, 0.645, 0.1), ("kalem", 0.75, 0.645, 0.08)])),
  cizim="Masada yazısını kontrol eden Ayşe.", uyaran="resim", beceri="öz değerlendirme")

# 13
T("K10 Hata bulma", "orta", "W3", kt="olumsuz",
  kok="Read Emre's paragraph about his mother. One sentence does not fit.\n(I) My mother is a teacher. (II) She goes to school by bus every morning. (III) My favourite colour is blue. (IV) In the evening, she reads books.\n\n**Which sentence should Emre <u>remove</u>?**",
  dogru="III",
  celd=[("I", "Anneyle ilgili; uyumlu."), ("II", "Annenin rutini; uyumlu."), ("IV", "Annenin akşam etkinliği; uyumlu.")],
  ilke="Paragraf tek konu (anne) etrafında düzenlenir.", veri="(III) Emre'nin sevdiği renk.", sonuc="III çıkarılmalı.",
  g=sahne(dict(bg="ap_sinif", kisiler=[("anne", "yan_duz", 0.35, 0.72), ("defne", "yan_oturan", 0.7, 0.5, True)])),
  cizim="Sınıfta öğretmen anne ve öğrenci.", uyaran="resim", beceri="paragraf bütünlüğü")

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
  "Look at the table about Yusuf's family (✓ = does it at the weekend). The rows are Mum, Dad, Grandpa; the columns are gardening, cycling and chess. Yusuf writes:\nI. My dad rides his bike at the weekend.\nII. My grandpa plays chess and does gardening at the weekend.\nIII. My mum doesn't do gardening at the weekend.\n\n**Which of Yusuf's sentences are true according to the table?**",
  "I and II",
  [("I only", "Büyükbabanın iki etkinliğini görmeme."), ("II and III", "Annenin bahçe ✓ işaretini görmeme; I'i atlama."), ("I, II and III", "III'ü sınamama.")],
  "Tablodaki bilgiyi cümlelerle karşılaştır.", "Mum: ✓ ✗ ✗ · Dad: ✗ ✓ ✗ · Grandpa: ✓ ✗ ✓.", "I ve II doğru; III yanlış.",
  g=tablo_resim(["anne", "baba", "dede"], ["sulama_kabi", "bisiklet", "satranc"], [["tik", "carpi", "carpi"], ["carpi", "tik", "carpi"], ["tik", "carpi", "tik"]]),
  cizim="Tablo: anne, baba, büyükbaba × bahçe, bisiklet, satranç.", uyaran="tablo", beceri="tablodan yazıya aktarma")

# 18
T("K7 Sıralama", "orta", "W2",
  "These are the parts of a model e-mail about a family.\nI. Write soon! Love, Defne\nII. Hi Lisa,\nIII. My family is small. My mum is a pilot and my dad is a cook.\nIV. How is your family?\n\n**Which is the correct order of the e-mail?**",
  "II – III – IV – I",
  [("II – IV – I – III", "Kapanıştan sonra gövde yazma."), ("III – II – IV – I", "Hitaptan önce gövde."), ("I – II – III – IV", "Kapanışı başa koyma.")],
  "E-posta: hitap → gövde → soru → kapanış.", "Hi Lisa → aile → soru → Love, Defne.", "II – III – IV – I.",
  g=sahne(dict(bg="ap_salon", kisiler=[("defne", "yan_oturan", 0.4, 0.55)], masa=[(0.5, 0.64, 0.35)], nesneler=[("bilgisayar", 0.66, 0.645, 0.22)])),
  cizim="Bilgisayarda e-posta yazan Defne.", uyaran="resim", beceri="e-posta modeli")

# 19
T("K13 Görüş değerlendirme", "zor", "W6", kt="görüş",
  kok="Look at the picture. Four students wrote one sentence about it for their homework.\n<i>Ali:</i> The father is reading a newspaper.\n<i>Can:</i> The boy is holding a cat.\n<i>Ece:</i> The mother is watching TV.\n<i>Emre:</i> The family is having a picnic in the park.\n\n**Whose sentences describe the picture correctly?**",
  dogru="Ali and Can",
  celd=[("Ali and Ece", "Resimde anne yok."), ("Can and Emre", "Yeri park sanma."), ("Ali, Can and Ece", "Ece'nin cümlesini sınamama.")],
  ilke="Yazdığın cümleyi resimle karşılaştırarak değerlendir.", veri="Salonda baba gazete okuyor; oğlu kucağında kedi tutuyor; anne yok.", sonuc="Ali ve Can doğru.",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "yan_oturan", 0.3, 0.6), ("can", "yan_kedi_kucakta", 0.68, 0.56, True)], nesneler=[("gazete", 0.38, 0.55, 0.16, "merkez")])),
  cizim="Salonda gazete okuyan baba ve kucağında kedi tutan oğlu.", uyaran="resim", beceri="yazıyı değerlendirme")

# 20
T("K6 Eşleştirme", "orta", "W4",
  "Match the sentence beginnings with the endings to write about Defne's family.\n1. My brother loves music, so  2. My grandmother likes plants, so  3. My father loves sports, so  4. My mother likes animals, so\n"
  "a) he goes to the gym.  b) she works at a zoo.  c) he plays the guitar.  d) she has a big garden.\n\n**Which of the following is correct?**",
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
O("orta", "W2", "Read Zeynep's model paragraph.\n\n" + MODEL,
  [("Write the title of the paragraph.", "My Family's Sunday", 2, None),
   ("Write what Zeynep's father and mother do on Sundays.", "Her father makes breakfast. Her mother waters the flowers.", 4, "Babanın (breakfast) ya da annenin (flowers) etkinliğinden yalnız biri doğruysa 2 puan."),
   ("Write what the family does together in the evening.", "They watch a film together.", 2, None)],
  "Modeldeki başlık ve içerik öğeleri.", uyaran="metin", beceri="modeli anlama",
  g=panel([dict(bg="ap_mutfak", kisiler=[("baba", "yan_duz", 0.4, 0.72)]), dict(bg="ap_park", kisiler=[("anne", "yan_duz", 0.35, 0.72)], nesneler=[("sulama_kabi", 0.6, 0.95, 0.2)]),
           dict(bg="ap_salon", kisiler=[("nine", "yan_oturan", 0.4, 0.62)], nesneler=[("atki", 0.55, 0.55, 0.18, "merkez")]), dict(bg="ap_park", kisiler=[("emre", "yan_kosan", 0.4, 0.6)], nesneler=[("futbol_topu", 0.7, 0.95, 0.15)])],
          4, 1, ["Dad", "Mum", "Grandma", "Brother"], H=480),
  cizim="Zeynep'in ailesi 4 panel.")
O("orta", "W5", "Look at the table about Yusuf's family's weekend activities.",
  [("Write a sentence about Grandpa.", "Grandpa plays chess and does gardening at the weekend.", 3, "Satranç ya da bahçe işinden yalnız biri yazılmışsa 2 puan."),
   ("Write a negative sentence about Dad.", "Dad doesn't play chess at the weekend.", 3, "Babanın yapmadığı etkinlik doğru ama 'don't play' / 'doesn't plays' yazılmışsa 1 puan."),
   ("Write a short message (2 sentences) to Yusuf's grandpa. Invite him to a chess game.", "Hi Grandpa! Do you want to play chess with me on Saturday? (Davet 2 + gün/etkinlik 2.)", 4, "Satranç daveti var ama gün belirtilmemişse 2 puan.")],
  "Tablodaki bilgiyi yeni yazılara dönüştürme.",
  g=tablo_resim(["anne", "baba", "dede"], ["sulama_kabi", "bisiklet", "satranc"], [["tik", "carpi", "carpi"], ["carpi", "tik", "carpi"], ["tik", "carpi", "tik"]]),
  cizim="Hafta sonu etkinlik tablosu.", uyaran="tablo", beceri="bilgiyi yazıya dönüştürme")
O("zor", "W4", "Write a paragraph (4–5 sentences) about your family's weekend. Use Zeynep's model. Include a title, family members, their activities and a last sentence.",
  [("Write your paragraph.", "My Family's Saturday. There are four people in my family. My father plays tennis. My mother reads books. We have dinner together in the evening. I love Saturdays! (Başlık 2 + üye/etkinlik 4 + kapanış 2 + dil 2.)", 10,
    "Başlık yoksa 8; kapanış cümlesi yoksa 8; yalnız bir aile üyesi ve etkinliği varsa 6; üye-etkinlik var ama fiiller -s almamışsa 5; yalnız başlık ve bir cümle ise 2 puan.")],
  "Modele göre bireysel paragraf yazma.", uyaran="yönerge", beceri="paragraf yazma",
  g=sahne(dict(bg="ap_salon", kisiler=[("baba", "on_duz", 0.2, 0.7), ("anne", "on_duz", 0.4, 0.66), ("kerem", "on_el_sallayan", 0.6, 0.5), ("ece", "on_mutlu", 0.8, 0.48)])),
  cizim="Salonda dört kişilik aile.")
O("zor", "W6", "Read Ayşe's paragraph.\nMy family is big. My father work in a bank. My mother is a nurse. She go to the hospital by car. On Saturdays, we visits my grandparents.",
  [("Find three verb mistakes and write the correct forms.", "works, goes, visit", 6, "Her doğru düzeltme (works / goes / visit) 2 puan; iki düzeltme 4, bir düzeltme 2 puan."),
   ("Write one sentence Ayşe can add to make her paragraph better.", "My grandmother makes cakes for us. / I love my family.", 2, None)],
  "Yazıyı değerlendirip düzeltme.", uyaran="metin", beceri="öz değerlendirme ve düzeltme")
