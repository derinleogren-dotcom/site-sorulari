from t4_ortak import *
MODEL = ("**My Aunt's Job**\nMy aunt Selin is a vet. She works at an animal clinic in our town. She starts work at nine. "
         "First, she checks the animals. Then she gives them medicine. She sometimes works at weekends. "
         "She loves her job because she helps animals every day.")
# 1
Q("W1", "K2 Hazırlık", "kolay", "Zeynep is going to write about her father's job. First, she fills in a job card, and then she makes a word list.\n\n**Which word list matches the information on Zeynep's card?**",
  "pilot, airport, fly, passengers",
  [("cake, party, candles", "Parti."), ("beach, swim, sun", "Tatil."), ("pencil, ruler, bag", "Okul.")],
  "Yazma öncesi konu sözcükleri.", 'Kart: pilot, havaalanı, uçuş, yolcu → pilot, airport, fly, passengers.', "Meslek sözcükleri.",
  g=KARTLAR([("baba", "My Dad's Job", [("Job:", "pilot"), ("Workplace:", "Istanbul Airport"), ("Flies to:", "London, Paris, Tokyo"), ("Passengers:", "about 180 on every flight")], "ucak")], su=1, W=900, H=780, punto=36, renk="#D7F0FF"), tarif="Zeynep'in babasının iş kartı.", beceri="yazmaya hazırlık",
  surum=2,
  uyaran='belge')
# 2
Q("W2", "K10 Model metin", "orta", "In the writing lesson, Ms Kaya gives the class Defne's text about her aunt as a model.\n\n**According to the model text, what does Selin do after she checks the animals?**", "She gives them medicine.",
  [("She starts work.", "Önce."), ("She goes home.", "Yok."), ("She cleans the clinic.", "Yok.")],
  "Model metinde sıra sözcükleri.", "First…Then…", "İlaç verir.", g=BELGE("Model Text", MODEL, ["kedi"], kisi="defne", renk="#E1F0FA"), uyaran="belge", tarif="Model metin.", beceri="model anlama",
  surum=2)
# 3
Q("W2", "K1 Öncüllü", "orta", "Ms Kaya asks the class to find the features of Defne's model text.\n\n**I.** It tells the workplace.\n**II.** It uses a frequency adverb.\n**III.** It tells Selin's salary.\n\n**Which of the statements describe the model text?**", "I and II",
  [("Only III", "Maaş yok."), ("II and III", "III yok."), ("I, II and III", "III yok.")],
  "Metin yapısı.", "animal clinic; sometimes.", "I ve II.", g=BELGE("Model Text", MODEL, ["kopek"], kisi="defne", renk="#FFF0C9"), uyaran="belge", tarif="Model metin (sarı).", beceri="metin yapısı",
  surum=2)
# 4
Q("W3", "K7 Sıralama", "orta", "Ali is planning a paragraph about his mother, a bus driver. He follows the plan on his worksheet.\n\n(1) She drives around the city all day.\n(2) My mother is a bus driver.\n(3) She gets home at six and has dinner with us.\n(4) She starts work at seven in the morning.\n\n**Which order of Ali's sentences follows the plan?**", "2 – 4 – 1 – 3",
  [("1 – 2 – 3 – 4", "Önce tanıtım."), ("2 – 1 – 4 – 3", "Başlama önce."), ("4 – 2 – 1 – 3", "Tanıtım önce.")],
  "Tanıtım ve zaman sırası.", 'Plan: kim/meslek → başlama saati → gün içi → akşam = 2-4-1-3.', "2-4-1-3.", g=BELGE("Paragraph Plan · A Family Member's Job", "Step 1: Who is the person? What is his / her job?\nStep 2: When does he / she start work?\nStep 3: What does he / she do during the day?\nStep 4: What happens in the evening?", ["otobus"], kisi="ali", renk="#E1F0FA", punto=46), tarif='Dört adımlı paragraf planı.', beceri="içerik düzenleme",
  surum=2,
  uyaran='belge')
# 5
Q("W4", "K2 En uygun", "kolay", "Kerem is writing about his home for the school magazine. He has made a small poster with notes.\n\n**Which topic sentence fits Kerem's notes best?**", "I live in a small wooden house near the forest.",
  [("My teacher is kind.", "Konu dışı."), ("I like pizza.", "Konu dışı."), ("It's Monday today.", "Konu dışı.")],
  "Konu cümlesi.", 'Notlar: ormanın yanında küçük ahşap ev.', "Ev cümlesi.", g=ILAN("Kerem's Notes · My Home", "• a small wooden house\n• near the forest\n• two bedrooms and a fireplace\n• birds in the garden every morning", sahne=dict(bg="ap_orman", nesneler=[("ahsap_ev", 0.5, 0.58, 0.55, "merkez")]), renk="#E2F7D5"), tarif="Kerem'in evi hakkındaki notlar afişi.", beceri="konu cümlesi",
  surum=2,
  uyaran='belge')
# 6
Q("W5", "K7 Düzeltme", "orta", "Defne wrote a sentence about her uncle, but her draft has some mistakes.\n\n**Which is the correct version of Defne's draft?**", "My uncle works in a factory. He makes cars.",
  [("My uncle work in a factory. He make cars.", "-s eksik."), ("my uncle works in a factory he makes cars", "Büyük harf, nokta."), ("My uncle works in a factory. He make cars.", "makes.")],
  "Büyük harf, -s, nokta.", "Taslak hataları.", "Doğru biçim.", g=BELGE("Defne's Draft", "my uncle work in a factory he make cars", ["kalem"], kisi="defne", renk="#FCE4EC"), uyaran="belge", tarif="Defne'nin taslağı.", beceri="taslak düzeltme", uzun=True,
  surum=2)
# 7
Q("W4", "K3 Görsel betimleme", "orta", "Ece visits a restaurant kitchen with her class, and she writes about a man there.\n\n**Which sentence describes the man's job correctly, according to the picture?**", "He is a chef. He cooks meals in a restaurant kitchen.",
  [("He is a pilot. He flies planes.", "Mutfak."), ("He is a farmer. He grows wheat.", "Mutfak."), ("He is a doctor. He helps patients.", "Mutfak.")],
  "Görsele uygun cümle.", "Mutfak, aşçı.", "Aşçı.", g=SC(dict(bg="ap_mutfak", kisiler=[("esnaf", "on_duz", 0.5, 0.62)], ham=[MASA_HAM(0.32, 0.68, 0.36), lambda W, H: K.nesne("corba_kase", 0.4 * W, 0.685 * H, h=0.08 * H) + K.nesne("makarna_kase", 0.5 * W, 0.685 * H, h=0.08 * H) + K.nesne("sebze_tabak", 0.6 * W, 0.685 * H, h=0.06 * H)])), tarif="Mutfakta önlüklü aşçı.", beceri="betimleme", uzun=True,
  surum=2)
# 8
Q("W4", "K4 Tamamlama", "orta", 'Kerem is writing about his neighbour for the class newspaper. He uses her job card.\n\n**Which sentence fits the information on the job card?**', "Mrs Er is a nurse. She works at night in a hospital.",
  [("Mrs Er is a nurse. She works in a school.", "Hastane."), ("Mrs Er is a teacher. She works at night.", "Hemşire."), ("Mrs Er is a nurse. She works in the morning.", "Gece.")],
  "Karttan cümle.", "nurse, hospital, night.", "Doğru cümle.",
  g=TABLO(["Name", "Job", "Workplace", "Time"], [["Mrs Er", "nurse", "hospital", "night"]], punto=34, renk="#D9F0D3"), uyaran="tablo", tarif="İş kartı.", beceri="bilgi aktarma", uzun=True,
  surum=2)
# 9
Q("W5", "K2 Bağlaç", "orta", 'Can is writing about his dad. He looks at his dad\'s card and joins two facts:\n\n"My dad is a farmer, ___ he gets up very early."\n\n**Which word joins the two facts best?**', "so",
  [("but", "Zıtlık yok."), ("because", "Ters."), ("or", "Seçenek yok.")],
  "Sonuç bağlacı.", 'Kart: çiftçi; inekleri kahvaltıdan önce besliyor → bu yüzden erken kalkıyor (sonuç: so).', "so.", g=KARTLAR([("ciftci", "Can's Dad · Farmer", [("Gets up:", "5 a.m."), ("Why:", "He feeds the cows before breakfast."), ("Works in:", "the fields, until 7 p.m.")], "inek")], su=1, W=900, H=720, punto=36, renk="#E2F7D5"), tarif="Can'ın babasının çiftçi kartı.", beceri="bağlaç",
  surum=2,
  uyaran='belge')
# 10
Q("W3", "K1 Öncüllü", "zor", "Emre is writing about his grandparents' village house. He puts his notes on the board, and Ms Kaya gives him some advice.\n\n**I.** Describe the rooms and the garden.\n**II.** Add the note about his favourite football team.\n**III.** Say why he likes the house.\n\n**Which pieces of advice help Emre write a good paragraph?**", "I and III",
  [("Only II", "Konu dışı."), ("I and II", "II konu dışı."), ("I, II and III", "II konu dışı.")],
  "Paragraf bütünlüğü.", 'Notlar: odalar, bahçe, konu dışı futbol notu, sevme nedeni → I ve III.', "I ve III.", g=PANO("Emre's Notes · Grandparents' House", [("koy_evi", "a stone house, 3 bedrooms, a big kitchen", "#FFF6B3"), ("elma", "a garden with apple trees", "#E2F7D5"), (None, "My team won 3–0 on Sunday!", "#D7F0FF"), ("yatak_yan", "I like it because it is quiet and I sleep well.", "#FDE2E4")]), tarif="Emre'nin köy evi notları panosu.", beceri="planlama",
  surum=2,
  uyaran='belge')
# 11
Q("W6", "K11 Grafik", "orta", 'Ms Kaya checked the "My Family\'s Jobs" paragraphs and made a chart of the common mistakes.\n\n**Which statement is true according to Ms Kaya\'s chart?**', "Most students forgot the -s in third person verbs.",
  [("Most students forgot full stops.", "6."), ("Capital letters and full stops have the same number.", "4 ≠ 6."), ("Nobody forgot capital letters.", "4.")],
  "Grafik yorumu.", "-s 13, full stops 6, capitals 4.", "-s en çok.",
  g=CUBUK([13, 6, 4], ["kalem", "silgi_kalem", "kitap_acik"], 14, 7, adlar=["-s ending", "full stops", "capital letters"], baslik="Common mistakes"), uyaran="grafik", tarif="Hata grafiği.", beceri="yansıtma",
  surum=2)
# 12
Q("W2", "K10 Model", "orta", "Defne is checking an e-mail from Ms Kaya to a factory manager about a class trip.\n\n**What information is missing in Ms Kaya's e-mail?**", "the time of the visit",
  [("the place", "Fabrika."), ("the day", "Friday."), ("who is visiting", "6A.")],
  "Eksik bilgi.", "Saat yok.", "Saat.", g=BELGE("New Message", "Dear Mr Tan,\nOur class, 6A, wants to visit your factory on Friday.\nWe want to learn about your workers' jobs.\nThank you,\nMs Kaya", ["fabrika"], renk="#E1F0FA"), uyaran="belge", tarif="Fabrika ziyaret e-postası.", beceri="model metin",
  surum=2)
# 13
Q("W1", "K3 Görsel", "kolay", 'Can chooses a picture for his writing project.\n\n**What is Can going to write about, according to the picture?**', "A day in the life of an astronaut",
  [("A trip to the beach", "Uzay."), ("A football match", "Uzay."), ("A visit to a farm", "Uzay.")],
  "Görsel → konu.", "Astronot, istasyon.", "Astronot.", g=SC(dict(bg="ap_uzay", kisiler=[("astronot", "yan_gosteren", 0.3, 0.65)], nesneler=[("uydu", 0.72, 0.35, 0.22, "merkez")])), tarif="Uzayda astronot ve uydu.", beceri="konu belirleme",
  surum=2)
# 14
Q("W5", "K7 Düzeltme", "orta", 'Ece looks at her table about her mum and writes: "My mum always is busy at work."\n\n**What is the problem in Ece\'s sentence?**', "\"always\" must come after \"is\".",
  [("\"mum\" must be \"mums\".", "Tekil."), ("\"busy\" must be \"busily\".", "Sıfat doğru."), ("It needs a question mark.", "Soru değil.")],
  "Zarf be'den sonra.", "Tablo: her gün meşgul → always; 'be' fiilinden sonra gelir: is always busy.", "Zarf yeri.", g=TABLO(["Mum at work", "Mon", "Tue", "Wed", "Thu", "Fri"], [["busy?", "@tik", "@tik", "@tik", "@tik", "@tik"]], punto=34, renk="#FDE2E4"), tarif='Annenin her gün meşgul olduğunu gösteren tablo.', beceri="taslak düzeltme", uzun=True,
  surum=2,
  uyaran='tablo')
# 15
Q("W4", "K12 Bağlam", "zor", "Your new e-pal Mia from England writes to you about her family and asks you a question.\n\n**Which reply answers Mia's questions best?**", "My mum is an engineer at a factory, and my dad is a teacher at a primary school.",
  [("My parents are nice.", "Meslek yok."), ("My mum likes tea.", "İlgisiz."), ("We live in a flat.", "İlgisiz.")],
  "Amaca uygun yanıt.", 'Mia iki şey soruyor: meslek ve iş yeri → A ikisini de veriyor.', "Tam yanıt.", g=EPOSTA("mia@mail.co.uk", "you", "Our families", "Hi!\nMy mum is a vet. She works at an animal clinic. My dad is a bus driver.\nWhat do your parents do? Where do they work?\nMia", renk="#FDE2E4", ikonlar=["kedi"]), uyaran='belge', tarif="Mia'nın aile meslekleri e-postası.", beceri="amaca uygun yazma", uzun=True,
  surum=2)
# 16
Q("W6", "K2 Yansıtma", "orta", "After the writing lesson, Ms Kaya asks the students to think about their paragraphs.\n\n**Which student's sentence shows reflection on writing?**", "I used \"first\" and \"then\" well, but next time I will check the -s endings.",
  [("My uncle is a mechanic.", "Bilgi."), ("We live on the third floor.", "Bilgi."), ("Doctors work in hospitals.", "Bilgi.")],
  "Yansıtma.", "next time.", "Değerlendirme.", uyaran="metin", uzun=True, beceri="yansıtma",
  surum=2)
# 17
Q("W3", "K8 Not alma", "orta", 'Yusuf is making notes about his home for a paragraph:\n\nType: ___ · Rooms: 3 bedrooms, kitchen · Extra: lift, balcony\n\n**Which note goes under "Type", according to the picture?**', "a flat on the 6th floor",
  [("very comfortable", "Görüş."), ("my family and I", "Kişiler."), ("big windows", "Özellik.")],
  "Başlığa göre not.", "Type = ev türü.", "Daire.", g=SC(dict(zemin_renk="#E1F0FA", nesneler=[("apartman", 0.6, 0.5, 0.42, "merkez")], kisiler=[("yusuf", "on_duz", 0.2, 0.8)])), tarif="Yusuf ve apartman.", beceri="not alma",
  surum=2)
# 18
Q("W5", "K2 Noktalama", "kolay", "Defne's aunt travels a lot for work. Defne looks at her aunt's calendar and writes a sentence.\n\n**Which of Defne's sentences is punctuated correctly?**", "My aunt works in Ankara, Izmir and Bursa.",
  [("my aunt works in ankara izmir and bursa", "Büyük harf, virgül."), ("My aunt works in Ankara Izmir, and Bursa", "Virgül, nokta."), ("My aunt, works in Ankara Izmir and Bursa.", "Gereksiz virgül.")],
  "Özel isim, virgül, nokta.", 'Takvim: Ankara, Izmir, Bursa (özel isimler, liste virgülü).', "Doğru cümle.", g=ILAN("Aunt Leyla's Work Trips · May", "3 May: Ankara\n12 May: Izmir\n24 May: Bursa", ikonlar=["ucak"], renk="#FFF0C9", punto=56), uyaran='belge', tarif='Teyzenin mayıs ayı iş gezileri.', beceri="noktalama",
  surum=2)
# 19
Q("W4", "K4 Tamamlama", "orta", 'Elif writes about her grandpa under a photo: "My grandpa is retired. Every morning he ___."\n\n**Which words complete Elif\'s sentence, according to the photo?**', "reads the newspaper",
  [("flies a plane", "Emekli, gazete."), ("goes to the factory", "Emekli."), ("teaches students", "Emekli.")],
  "Görsele uygun.", "Dede, gazete.", "Gazete okur.", g=SC(dict(bg="ap_salon", kisiler=[("dede", "yan_oturan", 0.42, 0.62)], nesneler=[("gazete", 0.5, 0.56, 0.1, "merkez")])), tarif="Dede gazete ile.", beceri="bağlama uygun",
  surum=2)
# 20
Q("W6", "K1 Öncüllü", "orta", 'Ece checks her paragraph about her mother\'s job. She looks at the checklist on the classroom wall.\n\n**I.** Did I add -s to verbs after "she"?\n**II.** Did I write the workplace?\n**III.** Is my paragraph longer than my friend\'s?\n\n**Which of Ece\'s questions come from the class checklist?**', "I and II",
  [("Only III", "Gereksiz."), ("II and III", "III gereksiz."), ("I, II and III", "III gereksiz.")],
  "Kontrol listesi.", 'Liste: -s eki, iş ve iş yeri, sıra sözcükleri, büyük harf/nokta; uzunluk karşılaştırması yok.', "I ve II.", g=ILAN("6A Checklist · My Family's Jobs", "1. -s after he / she / it\n2. job and workplace\n3. first / then / after that\n4. capital letters and full stops", sahne=dict(bg="ap_sinif", kisiler=[("ece", "on_duz", 0.5, 0.75)]), renk="#F3EEFB", punto=44), uyaran='belge', tarif='Sınıf duvarındaki yazma kontrol listesi.', beceri="öz değerlendirme",
  surum=2)

# ---------------- OYSS
OY("W4", "OYSS (görselli)", "orta", "Can visits the hospital with his grandma, and he takes a photo of the woman who helps her. **Write** a paragraph (4–5 sentences) about this person's job.",
   [P("**Write** the paragraph. Include job, workplace, routine and one opinion.", "She is a doctor. She works at a hospital. She starts work at eight. She checks patients every day. I think her job is important.", 10, "İçerik 4, dil 4, düzen 2 puan.")],
   "Görselden paragraf.", g=yer("ap_hastane", [("doktor", "yan_gosteren", 0.3, 0.62), ("nine", "yan_oturan", 0.68, 0.62)]), tarif="Doktor yaşlı hastayla.", beceri="paragraf yazma",
  surum=2)
OY("W5", "OYSS (görselli)", "orta", 'Zeynep asks you, "What\'s your home like?" Use the plan of your family\'s flat and **write** a reply.',
   [P("**Write** 3 sentences: type of home, number of rooms, what you like.", "I live in a flat. It has got four rooms. I like our balcony.", 6, "Her bilgi 2 puan.")],
   "Mesaj.", g=KAT_PLANI([("4th floor", [("televizyon", "living room", None), ("yemek_masasi_yan", "kitchen", None), ("yatak_yan", "bedroom 1", "#FDE2E4"), ("yatak_yan", "bedroom 2", "#D7F0FF"), ("saksi_bitki", "balcony", "#E2F7D5")])], baslik="Our Flat · 4th floor", H=700), tarif='Ailenin dairesinin planı: 4 oda + balkon.', beceri="mesaj yazma",
  surum=2,
  uyaran='grafik')
OY("W2", "OYSS (görselli)", "kolay", "The town newspaper has a page about Defne's aunt Selin. **Answer** the questions.",
   [P("**Write** Selin's job and workplace.", "She is a vet; at an animal clinic.", 2),
    P("**Write** why she loves her job.", "Because she helps animals every day.", 2)],
   "Model metin.", g=ILAN("Town News · Meet Our Vet", "• Selin works at the Town Animal Clinic.\n• She opens the clinic at 9 a.m.\n• She checks cats, dogs and birds.\n• \"I love my job because I help animals every day.\"", sahne=dict(bg="ap_hastane", kisiler=[("doktor", "yan_gosteren", 0.35, 0.62)], nesneler=[("kedi", 0.65, 0.8, 0.14, "merkez"), ("kopek", 0.85, 0.82, 0.16, "merkez")]), renk="#FFF6B3"), uyaran='belge', tarif='Kasaba gazetesi: veteriner Selin.', beceri="model anlama",
  surum=2)
OY("W3", "OYSS (bağlam)", "orta", 'Ms Kaya\'s class is making a "Family Jobs" wall. You are going to write about a family member\'s job.',
   [P("**Write** notes: job, workplace, start time, two routines.", "Job: cook; Place: restaurant; Start: 4 p.m.; cooks meals, buys vegetables", 5, "Her not 1 puan.")],
   "Plan.", uyaran="metin", beceri="içerik düzenleme",
  surum=2)
OY("W6", "OYSS (bağlam)", "orta", "Ms Kaya asks the class to look back at their paragraphs about a family member's job.",
   [P("**Write** one strength of your writing.", "I used sequence words.", 2),
    P("**Write** one goal for next time.", "I will check the -s endings.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma",
  surum=2)
