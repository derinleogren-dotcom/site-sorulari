from t4_ortak import *
MODEL = ("**My Aunt's Job**\nMy aunt Selin is a vet. She works at an animal clinic in our town. She starts work at nine. "
         "First, she checks the animals. Then she gives them medicine. She sometimes works at weekends. "
         "She loves her job because she helps animals every day.")
# 1
Q("W1", "K2 Hazırlık", "kolay", "Zeynep is going to write about her father's job. She makes a word list first.\n\n**Which list is the most useful?**",
  "pilot, airport, fly, passengers",
  [("cake, party, candles", "Parti."), ("beach, swim, sun", "Tatil."), ("pencil, ruler, bag", "Okul.")],
  "Yazma öncesi konu sözcükleri.", "Konu: father's job.", "Meslek sözcükleri.",
  g=SC(dict(bg="ap_sehir", kisiler=[("zeynep", "yan_oturan", 0.25, 0.62)], nesneler=[("ucak", 0.65, 0.25, 0.35, "merkez")])), tarif="Zeynep ve gökyüzünde uçak.", beceri="yazmaya hazırlık")
# 2
Q("W2", "K10 Model metin", "orta", "Read the model text.\n\n**What does Selin do after she checks the animals?**", "She gives them medicine.",
  [("She starts work.", "Önce."), ("She goes home.", "Yok."), ("She cleans the clinic.", "Yok.")],
  "Model metinde sıra sözcükleri.", "First…Then…", "İlaç verir.", g=BELGE("Model Text", MODEL, ["kedi"], kisi="defne", renk="#E1F0FA"), uyaran="belge", tarif="Model metin.", beceri="model anlama")
# 3
Q("W2", "K1 Öncüllü", "orta", "Read the model text again.\n\n**I.** It tells the workplace.\n**II.** It uses a frequency adverb.\n**III.** It tells Selin's salary.\n\n**Which are features of the model?**", "I and II",
  [("Only III", "Maaş yok."), ("II and III", "III yok."), ("I, II and III", "III yok.")],
  "Metin yapısı.", "animal clinic; sometimes.", "I ve II.", g=BELGE("Model Text", MODEL, ["kopek"], kisi="defne", renk="#FFF0C9"), uyaran="belge", tarif="Model metin (sarı).", beceri="metin yapısı")
# 4
Q("W3", "K7 Sıralama", "orta", "Ali is planning a paragraph about his mother, a bus driver.\n\n(1) She drives around the city all day.\n(2) My mother is a bus driver.\n(3) She gets home at six and has dinner with us.\n(4) She starts work at seven in the morning.\n\n**Which is the best order?**", "2 – 4 – 1 – 3",
  [("1 – 2 – 3 – 4", "Önce tanıtım."), ("2 – 1 – 4 – 3", "Başlama önce."), ("4 – 2 – 1 – 3", "Tanıtım önce.")],
  "Tanıtım ve zaman sırası.", "Paragraf planı.", "2-4-1-3.", g=SC(dict(bg="ap_sehir", nesneler=[("otobus", 0.55, 0.65, 0.42, "merkez")], kisiler=[("ali", "yan_gosteren", 0.12, 0.62)])), tarif="Ali otobüsü gösteriyor.", beceri="içerik düzenleme")
# 5
Q("W4", "K2 En uygun", "kolay", "Kerem is writing about his home.\n\n**Which is the best topic sentence?**", "I live in a small wooden house near the forest.",
  [("My teacher is kind.", "Konu dışı."), ("I like pizza.", "Konu dışı."), ("It's Monday today.", "Konu dışı.")],
  "Konu cümlesi.", "Konu: home.", "Ev cümlesi.", g=SC(dict(bg="ap_orman", nesneler=[("ahsap_ev", 0.6, 0.55, 0.38, "merkez")], kisiler=[("kerem", "on_mutlu", 0.2, 0.62)])), tarif="Kerem ormandaki ahşap evinin önünde.", beceri="konu cümlesi")
# 6
Q("W5", "K7 Düzeltme", "orta", "Defne's draft: \"my uncle work in a factory he make cars\"\n\n**Which is the correct version?**", "My uncle works in a factory. He makes cars.",
  [("My uncle work in a factory. He make cars.", "-s eksik."), ("my uncle works in a factory he makes cars", "Büyük harf, nokta."), ("My uncle works in a factory. He make cars.", "makes.")],
  "Büyük harf, -s, nokta.", "Taslak hataları.", "Doğru biçim.", g=BELGE("Defne's Draft", "my uncle work in a factory he make cars", ["kalem"], kisi="defne", renk="#FCE4EC"), uyaran="belge", tarif="Defne'nin taslağı.", beceri="taslak düzeltme", uzun=True)
# 7
Q("W4", "K3 Görsel betimleme", "orta", "Look at the picture. Ece is writing about the man.\n\n**Which sentence describes his job correctly?**", "He is a chef. He cooks meals in a restaurant kitchen.",
  [("He is a pilot. He flies planes.", "Mutfak."), ("He is a farmer. He grows wheat.", "Mutfak."), ("He is a doctor. He helps patients.", "Mutfak.")],
  "Görsele uygun cümle.", "Mutfak, aşçı.", "Aşçı.", g=SC(dict(bg="ap_mutfak", kisiler=[("esnaf", "on_duz", 0.5, 0.62)], ham=[MASA_HAM(0.32, 0.68, 0.36), lambda W, H: K.nesne("corba_kase", 0.4 * W, 0.685 * H, h=0.08 * H) + K.nesne("makarna_kase", 0.5 * W, 0.685 * H, h=0.08 * H) + K.nesne("sebze_tabak", 0.6 * W, 0.685 * H, h=0.06 * H)])), tarif="Mutfakta önlüklü aşçı.", beceri="betimleme", uzun=True)
# 8
Q("W4", "K4 Tamamlama", "orta", "Look at the job card.\n\n**Which sentence fits the card?**", "Mrs Er is a nurse. She works at night in a hospital.",
  [("Mrs Er is a nurse. She works in a school.", "Hastane."), ("Mrs Er is a teacher. She works at night.", "Hemşire."), ("Mrs Er is a nurse. She works in the morning.", "Gece.")],
  "Karttan cümle.", "nurse, hospital, night.", "Doğru cümle.",
  g=TABLO(["Name", "Job", "Workplace", "Time"], [["Mrs Er", "nurse", "hospital", "night"]], punto=34, renk="#D9F0D3"), uyaran="tablo", tarif="İş kartı.", beceri="bilgi aktarma", uzun=True)
# 9
Q("W5", "K2 Bağlaç", "orta", "\"My dad is a farmer, ___ he gets up very early.\"\n\n**Which word completes the sentence best?**", "so",
  [("but", "Zıtlık yok."), ("because", "Ters."), ("or", "Seçenek yok.")],
  "Sonuç bağlacı.", "farmer → early.", "so.", g=SC(dict(bg="ap_ciftlik", kisiler=[("ciftci", "yan_gosteren", 0.35, 0.62)], nesneler=[("tavuk", 0.68, 0.72, 0.12, "merkez")])), tarif="Sabah çiftlikte çiftçi.", beceri="bağlaç")
# 10
Q("W3", "K1 Öncüllü", "zor", "Emre is writing about his grandparents' village house.\n\n**I.** Describe the rooms and the garden.\n**II.** Add a sentence about his favourite football team.\n**III.** Say why he likes the house.\n\n**Which should he do?**", "I and III",
  [("Only II", "Konu dışı."), ("I and II", "II konu dışı."), ("I, II and III", "II konu dışı.")],
  "Paragraf bütünlüğü.", "Konu: village house.", "I ve III.", g=SC(dict(bg="ap_koy", nesneler=[("koy_evi", 0.6, 0.55, 0.35, "merkez")], kisiler=[("emre", "yan_gosteren", 0.2, 0.62)])), tarif="Emre köy evini gösteriyor.", beceri="planlama")
# 11
Q("W6", "K11 Grafik", "orta", "The teacher checked the \"My Family's Jobs\" paragraphs.\n\n**Which is true?**", "Most students forgot the -s in third person verbs.",
  [("Most students forgot full stops.", "6."), ("Capital letters and full stops have the same number.", "4 ≠ 6."), ("Nobody forgot capital letters.", "4.")],
  "Grafik yorumu.", "-s 13, full stops 6, capitals 4.", "-s en çok.",
  g=CUBUK([13, 6, 4], ["kalem", "silgi_kalem", "kitap_acik"], 14, 7, adlar=["-s ending", "full stops", "capital letters"], baslik="Common mistakes"), uyaran="grafik", tarif="Hata grafiği.", beceri="yansıtma")
# 12
Q("W2", "K10 Model", "orta", "Read the e-mail.\n\n**What information is missing?**", "the time of the visit",
  [("the place", "Fabrika."), ("the day", "Friday."), ("who is visiting", "6A.")],
  "Eksik bilgi.", "Saat yok.", "Saat.", g=BELGE("New Message", "Dear Mr Tan,\nOur class, 6A, wants to visit your factory on Friday.\nWe want to learn about your workers' jobs.\nThank you,\nMs Kaya", ["fabrika"], renk="#E1F0FA"), uyaran="belge", tarif="Fabrika ziyaret e-postası.", beceri="model metin")
# 13
Q("W1", "K3 Görsel", "kolay", "Can looks at the picture before he writes.\n\n**What is he going to write about?**", "A day in the life of an astronaut",
  [("A trip to the beach", "Uzay."), ("A football match", "Uzay."), ("A visit to a farm", "Uzay.")],
  "Görsel → konu.", "Astronot, istasyon.", "Astronot.", g=SC(dict(bg="ap_uzay", kisiler=[("astronot", "yan_gosteren", 0.3, 0.65)], nesneler=[("uydu", 0.72, 0.35, 0.22, "merkez")])), tarif="Uzayda astronot ve uydu.", beceri="konu belirleme")
# 14
Q("W5", "K7 Düzeltme", "orta", "\"My mum always is busy at work.\"\n\n**What is the problem in this sentence?**", "\"always\" must come after \"is\".",
  [("\"mum\" must be \"mums\".", "Tekil."), ("\"busy\" must be \"busily\".", "Sıfat doğru."), ("It needs a question mark.", "Soru değil.")],
  "Zarf be'den sonra.", "is always busy.", "Zarf yeri.", g=SC(dict(bg="ap_salon", kisiler=[("anne", "yan_oturan", 0.4, 0.62)], nesneler=[("bilgisayar", 0.62, 0.52, 0.12, "merkez")])), tarif="Anne bilgisayarla çalışıyor.", beceri="taslak düzeltme", uzun=True)
# 15
Q("W4", "K12 Bağlam", "zor", "Your e-pal asks: \"What do your parents do?\"\n\n**Which reply is the most complete?**", "My mum is an engineer at a factory, and my dad is a teacher at a primary school.",
  [("My parents are nice.", "Meslek yok."), ("My mum likes tea.", "İlgisiz."), ("We live in a flat.", "İlgisiz.")],
  "Amaca uygun yanıt.", "Meslek + yer.", "Tam yanıt.", g=SOHBET("ece", "kerem", [("sol", "What do your parents do?"), ("sag", "______")]), uyaran="metin", tarif="E-posta arkadaşı soruyor.", beceri="amaca uygun yazma", uzun=True)
# 16
Q("W6", "K2 Yansıtma", "orta", "**Which sentence shows reflection on writing?**", "I used \"first\" and \"then\" well, but next time I will check the -s endings.",
  [("My uncle is a mechanic.", "Bilgi."), ("We live on the third floor.", "Bilgi."), ("Doctors work in hospitals.", "Bilgi.")],
  "Yansıtma.", "next time.", "Değerlendirme.", uyaran="metin", uzun=True, beceri="yansıtma")
# 17
Q("W3", "K8 Not alma", "orta", "Yusuf is making notes about his home.\n\nType: ___ · Rooms: 3 bedrooms, kitchen · Extra: lift, balcony\n\n**Which note fits \"Type\"?**", "a flat on the 6th floor",
  [("very comfortable", "Görüş."), ("my family and I", "Kişiler."), ("big windows", "Özellik.")],
  "Başlığa göre not.", "Type = ev türü.", "Daire.", g=SC(dict(zemin_renk="#E1F0FA", nesneler=[("apartman", 0.6, 0.5, 0.42, "merkez")], kisiler=[("yusuf", "on_duz", 0.2, 0.8)])), tarif="Yusuf ve apartman.", beceri="not alma")
# 18
Q("W5", "K2 Noktalama", "kolay", "**Which sentence is punctuated correctly?**", "My aunt works in Ankara, Izmir and Bursa.",
  [("my aunt works in ankara izmir and bursa", "Büyük harf, virgül."), ("My aunt works in Ankara Izmir, and Bursa", "Virgül, nokta."), ("My aunt, works in Ankara Izmir and Bursa.", "Gereksiz virgül.")],
  "Özel isim, virgül, nokta.", "Liste.", "Doğru cümle.", g=TABLO(["My aunt's work trips", ""], [["Ankara", "@tik"], ["Izmir", "@tik"], ["Bursa", "@tik"]], punto=36, renk="#FFF0C9"), uyaran="tablo", tarif="Teyzenin iş gezileri.", beceri="noktalama")
# 19
Q("W4", "K4 Tamamlama", "orta", "Look at the picture. Elif writes: \"My grandpa is retired. Every morning he ___.\"\n\n**Which completes it?**", "reads the newspaper",
  [("flies a plane", "Emekli, gazete."), ("goes to the factory", "Emekli."), ("teaches students", "Emekli.")],
  "Görsele uygun.", "Dede, gazete.", "Gazete okur.", g=SC(dict(bg="ap_salon", kisiler=[("dede", "yan_oturan", 0.42, 0.62)], nesneler=[("gazete", 0.5, 0.56, 0.1, "merkez")])), tarif="Dede gazete ile.", beceri="bağlama uygun")
# 20
Q("W6", "K1 Öncüllü", "orta", "Ece checks her paragraph about her mother's job.\n\n**I.** Did I add -s to verbs after \"she\"?\n**II.** Did I write the workplace?\n**III.** Is my paragraph longer than my friend's?\n\n**Which are useful questions?**", "I and II",
  [("Only III", "Gereksiz."), ("II and III", "III gereksiz."), ("I, II and III", "III gereksiz.")],
  "Kontrol listesi.", "Dil + içerik.", "I ve II.", g=TABLO(["Checklist", "Yes / No"], [["-s endings", "[  ]"], ["workplace", "[  ]"], ["first / then", "[  ]"]], punto=34, renk="#F3EEFB"), uyaran="tablo", tarif="Kontrol listesi.", beceri="öz değerlendirme")

# ---------------- OYSS
OY("W4", "OYSS (görselli)", "orta", "Look at the picture. **Write** a paragraph (4–5 sentences) about this person's job.",
   [P("**Write** the paragraph. Include job, workplace, routine and one opinion.", "She is a doctor. She works at a hospital. She starts work at eight. She checks patients every day. I think her job is important.", 10, "İçerik 4, dil 4, düzen 2 puan.")],
   "Görselden paragraf.", g=yer("ap_hastane", [("doktor", "yan_gosteren", 0.3, 0.62), ("nine", "yan_oturan", 0.68, 0.62)]), tarif="Doktor yaşlı hastayla.", beceri="paragraf yazma")
OY("W5", "OYSS (görselli)", "orta", "Your friend asks about your home. **Write** a reply.",
   [P("**Write** 3 sentences: type of home, number of rooms, what you like.", "I live in a flat. It has got four rooms. I like our balcony.", 6, "Her bilgi 2 puan.")],
   "Mesaj.", g=SOHBET("zeynep", "can", [("sol", "What's your home like?"), ("sag", "______")]), tarif="Zeynep soruyor.", beceri="mesaj yazma")
OY("W2", "OYSS (görselli)", "kolay", "Read the model text. **Answer** the questions.",
   [P("**Write** Selin's job and workplace.", "She is a vet; at an animal clinic.", 2),
    P("**Write** why she loves her job.", "Because she helps animals every day.", 2)],
   "Model metin.", g=BELGE("Model Text", MODEL, ["kalem"], kisi="defne", renk="#D9F0D3"), uyaran="belge", tarif="Model metin (yeşil).", beceri="model anlama")
OY("W3", "OYSS (bağlam)", "orta", "You are going to write about a family member's job.",
   [P("**Write** notes: job, workplace, start time, two routines.", "Job: cook; Place: restaurant; Start: 4 p.m.; cooks meals, buys vegetables", 5, "Her not 1 puan.")],
   "Plan.", uyaran="metin", beceri="içerik düzenleme")
OY("W6", "OYSS (bağlam)", "orta", "Think about your paragraph about a family member's job.",
   [P("**Write** one strength of your writing.", "I used sequence words.", 2),
    P("**Write** one goal for next time.", "I will check the -s endings.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma")
