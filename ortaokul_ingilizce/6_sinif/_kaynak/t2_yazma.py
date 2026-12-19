from kit6 import *

MODEL = ("**My Study Routine**\nI'm Ayşe. I study every day after school. First, I have a snack. Then I do my homework at my desk. "
         "I usually revise my notes for thirty minutes. After that, I check my bag for the next day. I like my routine because it helps me.")
# 1
Q("W1", "K2 Hazırlık", "kolay",
  "Ece is going to write about her study routine. She makes a list of words first.\n\n**Which word list is the most useful?**",
  "homework, desk, revise, notes",
  [("beach, sun, sea, swim", "Tatil."),
   ("doctor, hospital, medicine", "Hastane."),
   ("cake, party, balloon", "Parti.")],
  "Yazma öncesi konuya uygun sözcükler.", "Konu: study routine.", "Çalışma sözcükleri.",
  g=SC(dict(bg="ap_yatak_oda", masa=[(0.35, 0.64, 0.42)], kisiler=[("ece", "yan_oturan", 0.3, 0.56)], nesneler=[("kalem", 0.5, 0.645, 0.07)], dusunce=[(0.5, 0.05, 0.44, 0.3, 0.38, 0.38, ["kitap_acik", "kalem", "saat_duvar"])])),
  tarif="Ece yazmaya hazırlanıyor; düşüncede kitap, kalem, saat.", beceri="yazmaya hazırlık")
# 2
Q("W2", "K10 Model metin", "orta",
  "Read Ayşe's model text.\n\n**What does Ayşe do after she revises her notes?**",
  "She checks her bag for the next day.",
  [("She has a snack.", "İlk adım."),
   ("She does her homework.", "Revize öncesi."),
   ("She goes to bed.", "Metinde yok.")],
  "Model metindeki sıra sözcükleri izlenir.", "After that, I check my bag.", "Çantayı kontrol eder.",
  g=BELGE("Model Text", MODEL, ["okul_cantasi"], kisi="ayse", renk="#E1F0FA"), uyaran="belge", tarif="Ayşe'nin model metni.", beceri="model metni anlama")
# 3
Q("W2", "K1 Öncüllü", "orta",
  "Read the model text again.\n\n**I.** It uses sequence words (First, Then, After that).\n**II.** It gives a reason with \"because\".\n**III.** It talks about the weekend.\n\n**Which are features of the model?**",
  "I and II",
  [("Only I", "II de var."),
   ("I and III", "Hafta sonu yok."),
   ("I, II and III", "III yok.")],
  "Model metnin yapısı incelenir.", "First/Then/After that; because.", "I ve II.",
  g=BELGE("Model Text", MODEL, ["kitap_acik"], kisi="ayse", renk="#FFF0C9"), uyaran="belge", tarif="Model metin (sarı).", beceri="metin yapısı")
# 4
Q("W3", "K7 Sıralama", "orta",
  "Kerem is planning his paragraph. Look at his pictures.\n\n(1) Then I do my homework.\n(2) I get home at four.\n(3) Finally, I read a book in bed.\n(4) After dinner, I revise my notes.\n\n**Which is the best order?**",
  "2 – 1 – 4 – 3",
  [("1 – 2 – 3 – 4", "Önce eve gelir."),
   ("2 – 4 – 1 – 3", "Ödev yemekten önce."),
   ("2 – 1 – 3 – 4", "Finally en son.")],
  "Zaman sırasıyla düzenleme.", "4.00 eve, ödev, yemek sonrası tekrar, yatakta kitap.", "2-1-4-3.",
  g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: K.rutin_seridi(W, H, [(4, 0), (4, 30), (8, 0), (9, 30)], ["okul_cantasi", "kalem", "kitap_acik", "yatak_yan"], renk="#F3EEFB")])),
  tarif="Kerem'in akşam şeridi.", beceri="içerik düzenleme")
# 5
Q("W4", "K2 En uygun", "kolay",
  "Yusuf is writing about his favourite lesson.\n\n**Which sentence is the best topic sentence?**",
  "My favourite lesson is Science because I love experiments.",
  [("I have a cat.", "Konu dışı."),
   ("Yesterday it rained.", "Konu dışı."),
   ("My bag is blue.", "Konu dışı.")],
  "Konu cümlesi yazının ana fikrini verir.", "favourite lesson.", "Science cümlesi.",
  g=SC(dict(bg="ap_lab", kisiler=[("yusuf", "yan_duz", 0.4, 0.6)], nesneler=[("mikroskop", 0.56, 0.49, 0.17), ("kitap_acik", 0.7, 0.49, 0.06)])), tarif="Yusuf laboratuvarda.", beceri="konu cümlesi")
# 6
Q("W5", "K7 Düzeltme", "orta",
  "Ece's draft: \"on the 2 of october we have a quiz\"\n\n**Which is the correct version?**",
  "On the 2nd of October, we have a quiz.",
  [("On the 2 of October, we have a quiz.", "Sıra sayısı: 2nd."),
   ("on the 2nd of october we have a quiz.", "Büyük harf."),
   ("In the 2nd of October, we have a quiz.", "Tarihte on.")],
  "Büyük harf, sıra sayısı, edat düzeltilir.", "Taslak hataları.", "Doğru biçim.",
  g=BELGE("Ece's Draft", "on the 2 of october we have a quiz", ["kalem"], kisi="ece", renk="#FCE4EC"), uyaran="belge", tarif="Ece'nin taslağı.", beceri="taslak düzeltme")
# 7
Q("W4", "K13 Resimli", "orta",
  "Look at the picture. Can is writing a sentence for it.\n\n**Which sentence describes the picture best?**",
  "We are doing an experiment in the science lab.",
  [("We are playing football in the garden.", "Lab sahnesi."),
   ("We are eating in the canteen.", "Lab sahnesi."),
   ("We are reading in the library.", "Lab sahnesi.")],
  "Resim cümleyle anlatılır.", "Lab, deney.", "Deney cümlesi.",
  g=SC(dict(bg="ap_lab", kisiler=[("can", "yan_gosteren", 0.3, 0.6), ("elif", "yan_duz", 0.66, 0.6, True)], nesneler=[("deney_tupu_spor", 0.5, 0.49, 0.12), ("koruyucu_gozluk", 0.6, 0.49, 0.04)], ham=[TUP(0.383, 0.47)])), tarif="Lab'da deney.", beceri="resim betimleme")
# 8
Q("W5", "K10 E-posta", "zor",
  "Kerem writes to his pen friend about his classroom.\n\n**Which sentence should he add to give more information?**",
  "There are twenty-eight students and we sit in groups of four.",
  [("Bye for now!", "Kapanış; bilgi değil."),
   ("How are you?", "Selamlaşma."),
   ("I like pizza.", "Konu dışı.")],
  "E-posta içeriği konuya bilgi ekler.", "Konu: classroom.", "Sınıf bilgisi.",
  g=BELGE("To: Sam  |  From: Kerem", "Hi Sam,\nLet me tell you about my classroom. It's big and bright. ______\nWrite soon!\nKerem", ["saksi_bitki"], kisi="kerem", renk="#D7E8F7"),
  uyaran="belge", uzun=True, tarif="Kerem'in e-postası.", beceri="bilgi ekleme")
# 9
Q("W3", "K3 Plan", "orta",
  "Ayşe makes a plan for her paragraph \"My Classroom\".\n\n**Which heading does <u>NOT</u> belong?**",
  "My grandmother's garden",
  [("Things in the classroom", "Uygun."),
   ("Activities we do", "Uygun."),
   ("Our class rules", "Uygun.")],
  "Plan başlıkları konuya ait olmalı.", "Konu: classroom.", "Bahçe dışarıda.",
  g=SC(dict(_boyut=(1600, 800), ham=[lambda W, H: K.circle(0.5 * W, 0.5 * H, 0.15 * H, K.P["acik_mavi"], sw=3) + K.ikon("okul")(0.5 * W, 0.5 * H, 0.2 * H) + "".join(K.line(0.5 * W, 0.5 * H, x * W, y * H, sw=2) + K.circle(x * W, y * H, 0.1 * H, K.P["acik_sari"], sw=3) + K.ikon(a)(x * W, y * H, 0.12 * H) for x, y, a in [(0.2, 0.2, "kitap_acik"), (0.8, 0.2, "deney_tupu_spor"), (0.2, 0.8, "pano_bos"), (0.8, 0.8, "saksi_bitki")])])),
  kt="olumsuz", tarif="Yazma planı ağı.", beceri="plan")
# 10
Q("W6", "K10 Yansıtma", "orta",
  "Can checks his writing.\n\n\"✓ I used capital letters. ☐ I used sequence words. ✓ I checked spelling.\"\n\n**What should Can do now?**",
  "Add words like first, then and finally.",
  [("Check the spelling again.", "Tikli."),
   ("Add capital letters.", "Tikli."),
   ("Nothing, it's perfect.", "Bir madde eksik.")],
  "Boş madde sonraki adımdır.", "sequence words ☐.", "Sıra sözcükleri ekle.",
  g=BELGE("My Checklist", "[x] capital letters\n[  ] sequence words\n[x] spelling", ["kalem"], kisi="can", renk="#E8F5E1"), uyaran="belge", tarif="Kontrol listesi.", beceri="yansıtma")
# 11
Q("W4", "K2 En uygun", "orta",
  "Ece is writing a note to her classmate who was absent.\n\n**Which note is the best?**",
  "Hi Ayşe! We had English today. The homework is page 125, exercises 1–3. See you tomorrow!",
  [("Hi Ayşe! I like ice cream.", "Bilgi yok."),
   ("Hi Ayşe! Where are you?", "Gerekli bilgi yok."),
   ("Hi Ayşe! Today is Monday.", "Bilgi yetersiz.")],
  "Not, okurun ihtiyacına göre bilgi verir.", "absent friend.", "Ödev bilgili not.",
  g=SC(dict(bg="ap_salon", masa=[(0.36, 0.68, 0.24)], kisiler=[("ece", "yan_oturan", 0.3, 0.56)], nesneler=[("kitap_acik", 0.45, 0.685, 0.07), ("kalem", 0.53, 0.685, 0.05, "alt", 75), ("akilli_telefon", 0.57, 0.685, 0.06)])), uzun=True, tarif="Ayşe evde, telefon.", beceri="not yazma")
# 12
Q("W5", "K3 Tablo → metin", "zor",
  "Look at the survey table.\n\n**Which sentence reports the table correctly?**",
  "Most students prefer group work, and only four students prefer working alone.",
  [("Most students prefer working alone.", "Yalnız 4."),
   ("Group work and pair work have the same number.", "16 ≠ 10."),
   ("Nobody likes pair work.", "10 kişi.")],
  "Tablo bilgisi cümleye aktarılır.", "group 16, pair 10, alone 4.", "Çoğu grup çalışması.",
  g=TABLO(["How do you like to work?", "Students"], [["group work", "16"], ["pair work", "10"], ["alone", "4"]], renk="#D9F0D3"), uyaran="tablo", uzun=True, tarif="Anket tablosu.", beceri="bilgiyi yeni metne aktarma")
# 13
Q("W2", "K10 Model", "zor",
  "Read the model invitation.\n\n**Which information is <u>NOT</u> in the model?**",
  "the price of the tickets",
  [("the date", "15th November var."),
   ("the place", "Room 12 var."),
   ("the time", "3.30 var.")],
  "Model metnin bileşenleri.", "Date, time, place.", "Fiyat yok.",
  g=BELGE("Invitation", "Dear parents,\nPlease come to our class presentation day!\nDate: 15th November\nTime: 3.30 pm\nPlace: Room 12\n6B Students", ["sahne_konferans" if False else "projeksiyon"], renk="#FFF2C2"),
  kt="olumsuz", uyaran="belge", tarif="Davet model metni.", beceri="model inceleme")
# 14
Q("W1", "K5 Hazırlık", "kolay",
  "Before writing about \"Numbers in My School\", Yusuf collects information.\n\n**Which note is useful?**",
  "There are 420 students and 25 classrooms.",
  [("My cat is black.", "İlgisiz."),
   ("I like summer.", "İlgisiz."),
   ("My dad is tall.", "İlgisiz.")],
  "Hazırlık bilgisi konuya uygun.", "Numbers in school.", "Sayı bilgisi.",
  g=SC(dict(bg="ap_okul_bahce", kisiler=[("yusuf", "on_duz", 0.2, 0.5)], nesneler=[("kalem", 0.32, 0.6, 0.1, "merkez")])), tarif="Yusuf okul önünde not alıyor.", beceri="bilgi toplama")
# 15
Q("W4", "K8 Boşluk doldurma", "orta",
  "Complete Kerem's paragraph.\n\n\"I am in the ______ grade. My classroom is on the ______ floor.\"\n\n**Which words complete the paragraph?**",
  "sixth – second",
  [("six – two", "Sıra sayısı gerekir."),
   ("sixth – two", "floor için sıra sayısı."),
   ("six – second", "grade için sıra sayısı.")],
  "Sıra bildiren yerlerde sıra sayısı.", "grade, floor.", "sixth, second.",
  g=SC(dict(bg="ap_okul_bahce", kisiler=[("kerem", "yan_duz", 0.2, 0.42)],
             ham=[lambda W, H: K.circle(0.583 * W, 0.395 * H, 0.06 * H, "none", sw=6).replace('stroke="#3A3A3A"', 'stroke="#E8453C"'),
                  lambda W, H: "".join(K.rect(0.885 * W, y * H, 0.09 * W, 0.06 * H, "#FFFFFF", rx=8, sw=2.5) for y in (0.49, 0.37, 0.25)),
                  lambda W, H: K.rect(0.62 * W, 0.62 * H, 0.3 * W, 0.12 * H, "#FFFFFF", rx=10, sw=3) + K.rect(0.765 * W, 0.74 * H, 0.012 * W, 0.2 * H, "#8A8F98", sw=2)]),
       [kutu(0.885, 0.49, 0.09, 0.06, "1st", kalin=True, maks=34), kutu(0.885, 0.37, 0.09, 0.06, "2nd", kalin=True, maks=34), kutu(0.885, 0.25, 0.09, 0.06, "3rd", kalin=True, maks=34),
        kutu(0.62, 0.62, 0.3, 0.12, "6th grade: 6-A", kalin=True, maks=46)]), tarif="Okul binası.", beceri="sıra sayıları yazımı")
# 16
Q("W6", "Grafikli", "zor",
  "6B students answered: \"Which part of writing do you need help with?\"\n\n**Which conclusion is correct?**",
  "More students need help with ideas than with punctuation.",
  [("Nobody needs help with spelling.", "Spelling 9."),
   ("Most students need help with punctuation.", "Punctuation 5."),
   ("Ideas and spelling have the same number.", "12 ≠ 9.")],
  "Grafik yorumlanır.", "ideas 12, spelling 9, punctuation 5.", "Fikir > noktalama.",
  g=CUBUK([12, 9, 5], ["ampul", "kalem", "silgi_kalem"], 14, 7, adlar=["ideas", "spelling", "punctuation"], baslik="We need help with…"), uyaran="grafik", tarif="Yazma yardım grafiği.", beceri="yansıtma")
# 17
Q("W5", "K2 En uygun", "orta",
  "Elif is writing a poster for the reading club.\n\n**Which slogan is the best?**",
  "Join us! Read 10 pages a day, every day!",
  [("Don't read books!", "Amaca aykırı."),
   ("Books are heavy.", "Çağrı yok."),
   ("Reading is boring.", "Olumsuz.")],
  "Poster çağrı içerir.", "Reading club.", "Katılım çağrısı.",
  g=SC(dict(bg="ap_kutuphane", nesneler=[("pano_bos", 0.5, 0.45, 0.5, "merkez")], kisiler=[("elif", "yan_gosteren", 0.15, 0.6)])), tarif="Kütüphanede pano.", beceri="afiş yazma")
# 18
Q("W3", "K7 Sıralama", "zor",
  "**Put the parts of a short e-mail in the correct order.**\n\n(a) Love, Ece\n(b) Hi Ayşe,\n(c) Our class trip is on the 21st. Can you come?\n(d) How are you?",
  "b – d – c – a",
  [("a – b – c – d", "İmza sonda."),
   ("b – c – d – a", "Hal hatır önce."),
   ("d – b – c – a", "Hitap önce.")],
  "E-posta: hitap, hal hatır, içerik, kapanış.", "Yapı.", "b-d-c-a.",
  uyaran="metin", beceri="metin düzenleme")
# 19
Q("W6", "K2 Yansıtma", "orta",
  "**Which sentence shows reflection on writing?**",
  "My paragraph was clear, but I want to use more linking words next time.",
  [("I have Science on Monday.", "Bilgi."),
   ("My pencil is red.", "Bilgi."),
   ("Our teacher is Ms Kaya.", "Bilgi.")],
  "Yansıtma = değerlendirme + hedef.", "next time.", "Değerlendirme cümlesi.",
  uyaran="metin", uzun=True, beceri="yansıtma")
# 20
Q("W1", "K2 Hazırlık", "orta",
  "Ayşe looks at the class photo before she writes.\n\n**What is she going to write about?**",
  "Our class presentation day",
  [("A football match", "Yok."),
   ("A birthday party", "Yok."),
   ("A holiday by the sea", "Yok.")],
  "Resim yazının konusunu verir.", "Sunum yapan öğrenci, izleyenler.", "Sunum günü.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ece", "on_gosteren", 0.5, 0.62), ("ali", "arka", 0.2, 0.45), ("defne", "arka", 0.8, 0.45)], nesneler=[("projeksiyon", 0.85, 0.045, 0.12, "ust")], ham=[PERDE(0.3, 0.07, 0.38, 0.25), FOTO_CERCEVE()])), tarif="Sınıf sunumu.", beceri="konu belirleme")

# ---------------- OYSS
OY("W4", "OYSS (görselli)", "orta",
   "Look at the timetable. **Write** a paragraph (4–5 sentences) about your favourite school day.",
   [P("**Write** the paragraph. Include the day, lessons, what you do and why you like it.", "My favourite day is Wednesday. We have Science and Music. In Science we do experiments. I like Wednesdays because they are fun.", 10, "İçerik 4, dil 4, düzen 2 puan.")],
   "Tablodan paragraf.", g=TABLO(["", "Mon", "Tue", "Wed", "Thu", "Fri"], [["1st", "Maths", "English", "Science", "Turkish", "Art"], ["2nd", "Turkish", "Maths", "Music", "Science", "P.E."]], punto=34, renk="#E1F0FA"),
   uyaran="tablo", tarif="Ders programı.", beceri="paragraf yazma")

OY("W5", "OYSS (görselli)", "orta",
   "Ayşe was absent today. **Write** a message to her.",
   [P("**Write** 3 sentences: what you did in class, the homework, the next exam date.", "We did an experiment in Science. The homework is page 230. The exam is on the 12th of December.", 6, "Her bilgi 2 puan.")],
   "Bilgi aktaran mesaj.", g=SOHBET("ece", "ayse", [("sag", "I was ill today. What did I miss?"), ("sol", "______")]), tarif="Ayşe-Ece mesajı.", beceri="mesaj yazma")

OY("W2", "OYSS (görselli)", "kolay",
   "Read the model invitation. **Answer** the questions.",
   [P("**Write** the date and place.", "The 15th of November, Room 12.", 2),
    P("**Write** who the invitation is for.", "Parents.", 1)],
   "Model metin.", g=BELGE("Invitation", "Dear parents,\nCome to our Science Day!\nDate: 15th November\nPlace: Room 12\n6A Students", ["mikroskop"], renk="#D9F0D3"), uyaran="belge", tarif="Davet.", beceri="model anlama")

OY("W3", "OYSS (bağlam)", "orta",
   "You are going to write about your study routine.",
   [P("**Write** four notes in order (what you do first, then, after that, finally).", "First: have a snack; Then: homework; After that: revise; Finally: check bag", 4, "Her uygun not 1 puan.")],
   "Plan oluşturma.", uyaran="metin", beceri="içerik düzenleme")

OY("W6", "OYSS (bağlam)", "orta",
   "Think about your paragraph about your favourite day.",
   [P("**Write** one strength of your writing.", "I used sequence words.", 2),
    P("**Write** one goal for next time.", "I will check my spelling.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma")
