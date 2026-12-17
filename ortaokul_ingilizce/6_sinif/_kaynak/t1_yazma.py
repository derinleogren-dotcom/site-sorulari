from kit6 import *

Q("W1", "K2 Hazırlık", "kolay",
  "Kerem is going to write a list of classroom duties. He looks at the pictures on the list.\n\n**Which word should he write on the first line?**",
  "sweep the floor",
  [("play football", "Görev değil."),
   ("have breakfast", "Ev rutini."),
   ("go to bed", "Akşam rutini.")],
  "Liste satırındaki ikon yazılacak görevi gösterir.", "İlk satırda süpürge ikonu.", "sweep the floor.",
  g=TB("ING6_T1W_G01"), uyaran="belge", tarif="Görev listesi şablonu: ikonlu 5 satır.", beceri="yazma öncesi sözcük seçimi")

Q("W2", "K10 Model metin", "orta",
  "Read Zeynep's model paragraph.\n\n**What is the main idea of the paragraph?**",
  "Zeynep's duty as the library monitor",
  [("Zeynep's favourite books", "Kitaplar görev bağlamında geçiyor."),
   ("The school canteen", "Değinilmiyor."),
   ("A football match", "Yok.")],
  "Model metnin ilk cümlesi konuyu verir.", "'This term I'm the library monitor…'", "Kütüphane görevi.",
  g=BELGE("My School Duty", "This term I'm the library monitor. Every day at lunch break, I go to the library. I put the books on the shelves and I help the younger students. I like my duty because I love books. – Zeynep", ["kitap_yigini"], kisi="zeynep", renk="#E1F0FA"),
  uyaran="belge", tarif="Zeynep'in model paragrafı.", beceri="model metni anlama")

Q("W2", "K1 Öncüllü", "orta",
  "Read Zeynep's paragraph again.\n\n**I.** It has a topic sentence at the beginning.\n**II.** It gives a reason with \"because\".\n**III.** It has a title and a signature.\n\n**Which of the features above are in the model paragraph?**",
  "I, II and III",
  [("Only I", "II ve III de var."),
   ("I and II", "Başlık 'My School Duty' ve imza da var."),
   ("II and III", "Konu cümlesi de var.")],
  "Model metnin yapı ögeleri incelenir.", "Başlık, konu cümlesi, because, imza.", "Hepsi.",
  g=BELGE("My School Duty", "This term I'm the library monitor. Every day at lunch break, I go to the library. I put the books on the shelves and I help the younger students. I like my duty because I love books. – Zeynep", ["kitaplik"], kisi="zeynep", renk="#FFF0C9"),
  uyaran="belge", tarif="Model paragraf (sarı).", beceri="metin yapısı")

Q("W3", "K7 Sıralama", "orta",
  "Emre wants to write a paragraph about his school day. Look at the pictures.\n\n(1) After school, I do my homework.\n(2) I get up at seven and have breakfast.\n(3) At half past twelve, I eat a sandwich.\n(4) I get on the school bus at eight.\n\n**Which order is the best for his paragraph?**",
  "2 – 4 – 3 – 1",
  [("1 – 2 – 3 – 4", "Ödev en sonda."),
   ("2 – 3 – 4 – 1", "Servis öğleden önce."),
   ("4 – 2 – 3 – 1", "Önce kalkar.")],
  "Paragraf olayların zaman sırasıyla düzenlenir.", "Şerit: 7.00, 8.00, 12.30, 5.00.", "2-4-3-1.",
  g=TB("ING6_T1W_G02"), tarif="Rutin şeridi ve paragraf kâğıdı.", beceri="içerik düzenleme")

Q("W4", "K2 En uygun", "kolay",
  "Ece is writing a Republic Day card for her friend.\n\n**Which sentence is the best for the card?**",
  "Happy Republic Day! Let's celebrate together.",
  [("Happy birthday! You are eleven now.", "Doğum günü kartı değil."),
   ("Get well soon!", "Geçmiş olsun kartı."),
   ("Good luck in your exam!", "Sınav kartı.")],
  "Kart türü ve özel gün mesajı belirler.", "Kırmızı kart, bayrak, konfeti.", "Cumhuriyet Bayramı kutlaması.",
  g=TB("ING6_T1W_G03"), uyaran="belge", tarif="Cumhuriyet Bayramı tebrik kartı şablonu.", beceri="kart yazma")

Q("W4", "K2 En uygun", "orta",
  "Yusuf is writing a Teachers' Day card.\n\n**Which message is the most suitable?**",
  "Dear Mr Demir, thank you for your help and patience. Happy Teachers' Day!",
  [("Dear Mr Demir, the canteen is closed today.", "Kutlama yok."),
   ("Dear Mr Demir, can I borrow your pen?", "Kart mesajı değil."),
   ("Dear Mr Demir, I don't like homework.", "Uygunsuz.")],
  "Mesaj amaca (teşekkür, kutlama) uygun olmalı.", "Kart: hediye ve kalem ikonu.", "Teşekkür + kutlama.",
  g=TB("ING6_T1W_G04"), uyaran="belge", uzun=True, tarif="Öğretmenler Günü kartı şablonu.", beceri="kart mesajı")

Q("W5", "K7 Düzeltme", "orta",
  "Look at Can's draft and the clean copy. He corrected the mistakes.\n\nDraft: \"my sister go to school at eight\"\n\n**Which is the correct clean copy?**",
  "My sister goes to school at eight.",
  [("my sister goes to school at eight", "Büyük harf ve nokta eksik."),
   ("My sister go to school at eight.", "-s eki eksik."),
   ("My sister goes to school in eight.", "Saatte 'at'.")],
  "Gözden geçirmede büyük harf, noktalama ve dil bilgisi düzeltilir.", "Taslakta kırmızı düzeltme işaretleri.", "My sister goes … at eight.",
  g=TB("ING6_T1W_G05"), tarif="Taslak ve temiz kopya.", beceri="taslağı düzeltme")

Q("W5", "K10 E-posta", "zor",
  "Emre is writing an e-mail to his pen friend Tom about his school duty.\n\n**Which sentence should Emre write in the e-mail?**",
  "This week I'm the recycling monitor, so I collect the rubbish every day.",
  [("Yesterday, I go to the cinema with my dad.", "Konu dışı ve dil hatalı."),
   ("Tom, you must clean your classroom now!", "Emir; e-posta amacına uymaz."),
   ("My recycling monitor this week is the bin.", "Anlamsız.")],
  "E-posta içeriği amaçla (kendi görevini anlatma) uyumlu olmalı.", "Resimde Emre ve süpürge + çöp kutusu.", "Görevini anlatan cümle.",
  g=TB("ING6_T1W_G06"), uyaran="belge", uzun=True, tarif="E-posta penceresi; Emre ve görev nesneleri.", beceri="e-posta yazma")

Q("W3", "K3 Plan", "orta",
  "Ece makes a word web before she writes about her school.\n\n**Which heading does <u>NOT</u> belong to her plan?**",
  "My favourite cartoon",
  [("School times", "Saat-zil dalı var."),
   ("Duties", "Süpürge dalı var."),
   ("Celebrations", "Bayrak dalı var.")],
  "Plan dalları yazının alt başlıklarıdır.", "Dallar: zil-saat, süpürge, bayrak, satranç.", "Çizgi film yok.",
  g=TB("ING6_T1W_G07"), kt="olumsuz", tarif="Yazma planı kelime ağı.", beceri="yazma planı")

Q("W4", "K13 Resimli öykü", "orta",
  "Look at the four pictures of Elif's day. Elif is writing a sentence for picture III.\n\n**Which sentence is the best?**",
  "At noon, I have lunch in the canteen with my friends.",
  [("In the morning, I go to school by bus.", "Resim I."),
   ("In the evening, I do my homework.", "Resim IV."),
   ("In the lesson, I look at the board.", "Resim II.")],
  "Her resim tek bir cümleyle anlatılır.", "I servis, II tahta, III kantin, IV ödev.", "III = kantin.",
  g=TB("ING6_T1W_G09", ["I", "II", "III", "IV"]), tarif="4 panel Elif'in günü.", beceri="resimli anlatım")

Q("W1", "K2 Hazırlık", "orta",
  "Before writing about class rules, Ali makes a list.\n\n**Which word does he need for picture 1 on the poster?**",
  "read books",
  [("use phones", "İzinli resimler kitap, kalem, saksı."),
   ("eat sandwiches", "Afişte yok."),
   ("run in class", "Yasak değil izin afişi.")],
  "Afişteki ikon yazılacak kuralı gösterir.", "İzin: kitap, kalem, saksı.", "read books.",
  g=TB("ING6_T1W_G12"), uyaran="belge", tarif="Kural afişi şablonu, 3 izin ikonu.", beceri="yazma öncesi plan")

Q("W6", "K10 Yansıtma", "orta",
  "Defne checks her writing with this checklist. She ticked two items.\n\n\"✓ I used capital letters.  ✓ I wrote the time correctly.  ☐ I checked the order of events.  ☐ I wrote about a national day.\"\n\n**What should Defne do next?**",
  "Check the order of events and add information about a national day.",
  [("Write the times again.", "Saatler zaten tikli."),
   ("Change all capital letters.", "Büyük harf tikli."),
   ("Stop writing because everything is done.", "İki madde eksik.")],
  "Yansıtma listesindeki boş maddeler sonraki adımı gösterir.", "2 tikli, 2 boş.", "Eksik maddeleri tamamlamalı.",
  g=TB("ING6_T1W_G13"), uyaran="belge", uzun=True, tarif="Kontrol listesi.", beceri="yazmayı değerlendirme")

Q("W4", "K2 En uygun", "kolay",
  "Ali is planning his writing. Look at his thought bubble.\n\n**What is Ali going to write about?**",
  "Republic Day celebrations at school",
  [("His summer holiday", "Düşüncede bayrak ve balon."),
   ("His favourite food", "Yok."),
   ("A football match", "Yok.")],
  "Düşünce balonu yazının konusunu verir.", "Bayrak ve balonlar.", "Bayram kutlaması.",
  g=TB("ING6_T1W_G14"), tarif="Ali masada; düşüncede bayrak ve balonlar.", beceri="konu belirleme")

Q("W5", "K8 Boşluk doldurma", "orta",
  "Kerem is turning his notes into a dialogue for picture I.\n\n**Which line is the best for the teacher?**",
  "The bell is ringing. Come in, everyone!",
  [("Thank you for the flowers!", "Resim II/III bağlamı."),
   ("Let's play in the garden.", "Teneffüs IV."),
   ("Good night, students.", "Saat ve bağlam uymaz.")],
  "Diyalog, resimdeki duruma göre yazılır.", "I: zil çalıyor.", "Zil çaldı, içeri gelin.",
  g=TB("ING6_T1W_G15", ["I", "II", "III", "IV"]), tarif="4 panel: zil, görev, sulama, teneffüs; boş balonlar.", beceri="diyalog yazma")

Q("W3", "K3 Tablo", "zor",
  "Read Ms Kaya's notes and look at the table Ece made.\n\nNotes: \"Monday – Kerem: board. Tuesday – Yusuf: plants. Wednesday – Ece: books. Thursday – Ayşe: rubbish.\"\n\n**Which row of Ece's table is <u>NOT</u> correct?**",
  "Yusuf – Wednesday – plants",
  [("Kerem – Monday – board", "Doğru."),
   ("Ece – Wednesday – books", "Doğru."),
   ("Ayşe – Thursday – rubbish", "Doğru.")],
  "Notlar tabloya doğru aktarılmalı.", "Yusuf Salı.", "Yusuf satırı yanlış.",
  g=TABLO(["Name", "Day", "Duty"], [["Kerem", "Monday", "board"], ["Yusuf", "Wednesday", "plants"], ["Ece", "Wednesday", "books"], ["Ayşe", "Thursday", "rubbish"]],
          ikon_sutun=["kerem_on_duz", "yusuf_on_duz", "ece_on_duz", "ayse_on_duz"], renk="#E1F0FA"), kt="olumsuz", uyaran="tablo", tarif="Ece'nin görev tablosu.", beceri="notları düzenleme")

Q("W2", "K10 Model metin", "zor",
  "Read the model blog post.\n\n\"Our class celebrated Teachers' Day yesterday. We made a big card and wrote messages on it. Then we gave flowers to our teachers. Everybody was very happy.\"\n\n**Which word shows the order of events in the model?**",
  "Then",
  [("big", "Sıfat."),
   ("very", "Zarf; sıralama değil."),
   ("our", "İyelik sıfatı.")],
  "Sıralama sözcükleri olayları bağlar.", "'Then we gave flowers'.", "Then.",
  g=BELGE("6B Class Blog", "Our class celebrated Teachers' Day yesterday. We made a big card and wrote messages on it. Then we gave flowers to our teachers. Everybody was very happy.", ["vazo_cicekli"], renk="#FCE4EC"),
  uyaran="belge", tarif="Sınıf blogu model metni.", beceri="bağlaç ve sıra sözcükleri")

Q("W6", "K2 En uygun", "zor",
  "After writing about her school, Ayşe says:\n\n**Which sentence shows that she is reflecting on her writing?**",
  "I think my paragraph is good, but next time I'll use more linking words.",
  [("My school has two hundred students.", "Bilgi; yansıtma değil."),
   ("My teacher's name is Ms Kaya.", "Bilgi."),
   ("We have Maths on Monday.", "Bilgi.")],
  "Yansıtma, kendi yazısını değerlendirme ve hedef koymadır.", "'next time I'll…'", "Değerlendirme cümlesi.",
  g=SC(dict(bg="ap_yatak_oda", masa=[(0.3, 0.64, 0.45)], kisiler=[("ayse", "yan_oturan", 0.27, 0.56)], nesneler=[("kalem", 0.52, 0.645, 0.06), ("e_kitap" if False else "mektup", 0.6, 0.645, 0.08)],
            dusunce=[(0.5, 0.05, 0.42, 0.28, 0.35, 0.36, ["yuz:mutlu", "el_kalem_dogru"])])), uzun=True,
  tarif="Ayşe yazısını değerlendiriyor.", beceri="yansıtma")

Q("W5", "K2 En uygun", "zor",
  "Kerem wrote a note for the school board. He wants to find a new member for the eco-team.\n\n**Which note is the best?**",
  "Do you like nature? Join the eco-team! We meet every Friday at 3.30 in Room 5.",
  [("I like nature. I have a cat.", "Çağrı ve bilgi yok."),
   ("The eco-team is in Room 5. Bye.", "Gün/saat ve çağrı eksik."),
   ("Nature is beautiful and the sky is blue.", "Amaç yok.")],
  "Duyuru notu amaç, çağrı ve bilgi içerir.", "Pano notu amacı: üye bulmak.", "Tam bilgili çağrı.",
  g=SC(dict(bg="ap_okul_bahce", nesneler=[("pano_bos", 0.55, 0.45, 0.5, "merkez")], kisiler=[("kerem", "on_gosteren", 0.15, 0.6)])), uzun=True,
  tarif="Kerem okul panosu önünde.", beceri="bilgiyi yeni metinde kullanma")

Q("W1", "K5 Farklı olan", "kolay",
  "Yusuf is going to write about \"Duties at School\". He collects words.\n\n**Which word does he <u>NOT</u> need?**",
  "swimming pool",
  [("monitor", "Görev sözcüğü."),
   ("responsible", "Görev sözcüğü."),
   ("tidy", "Görev sözcüğü.")],
  "Yazma öncesi sözcük seçimi konuya göre yapılır.", "Konu: duties at school.", "swimming pool.",
  kt="olumsuz", uyaran="metin", beceri="yazma öncesi sözcük")

Q("W6", "Grafikli", "zor",
  "After a writing task, 6A students answered: \"What was difficult for you?\" Look at the graph.\n\n**Which sentence is correct?**",
  "Most students found spelling difficult, and only a few found ideas difficult.",
  [("Most students found ideas difficult.", "Fikir en kısa çubuk (3)."),
   ("Grammar was more difficult than spelling for most students.", "Dil bilgisi 8 < yazım 12."),
   ("The same number of students chose spelling and punctuation.", "12 ≠ 6.")],
  "Yansıtma anketinin grafiği yorumlanır.", "Spelling 12, Grammar 8, Punctuation 6, Ideas 3.", "Yazım en zor, fikir en az.",
  g=CUBUK([12, 8, 6, 3], ["el_kalem_dogru", "kitap_acik", "silgi_kalem", "ampul"], 14, 7, adlar=["Spelling", "Grammar", "Punctuation", "Ideas"], baslik="What was difficult?"),
  uyaran="grafik", uzun=True, tarif="Yazmada zorlanılan alanlar grafiği.", beceri="yazma sürecini değerlendirme")

# ---------------- OYSS
OY("W4", "OYSS (görselli)", "orta",
   "Look at Kerem's day. **Write** a paragraph (4–5 sentences) about his school day.",
   [P("**Write** the paragraph. Use times and sequence words (first, then, after school).", "First, Kerem gets up at seven. Then he goes to school by bus at eight. At half past twelve, he has lunch. After school, he reads a book.", 10, "İçerik 4, dil 4 (3. tekil, at + saat), düzen 2 puan; eksik bölüm puanı düşülür.")],
   "Resimden rutin paragrafı.", g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: K.rutin_seridi(W, H, [(7, 0), (8, 0), (12, 30), (4, 0)], ["yatak_yan", "otobus", "pizza_dilim", "kitap_acik"], renk="#FFF0F5")])),
   tarif="Kerem'in rutin şeridi.", beceri="paragraf yazma")

OY("W4", "OYSS (görselli)", "kolay",
   "Look at the blank Teachers' Day card. **Write** a message to your teacher.",
   [P("**Write** a card message (2–3 sentences) with a greeting and a thank-you.", "Dear Ms Kaya, Happy Teachers' Day! Thank you for everything. – Ece", 6, "Hitap 1, kutlama 2, teşekkür 2, imza 1 puan.")],
   "Kart mesajı yazma.", g=BELGE("Happy Teachers' Day!", "Dear ____________,\n\n______________________\n______________________\n\nFrom: ____________", ["vazo_cicekli", "hediye_kutusu"], renk="#FFF0C9"),
   uyaran="belge", tarif="Boş kart şablonu.", beceri="kart yazma")

OY("W3", "OYSS (görselli)", "orta",
   "Look at the empty duty table. It has three duties: sweep the floor, water the plants, empty the bin.",
   [P("**Write** the names of four classmates and **tick** one duty for each.", "Ali – sweep the floor; Elif – water the plants; Can – empty the bin; Ece – sweep the floor", 4, "Her uygun satır 1 puan."),
    P("**Write** two sentences from your table.", "Ali sweeps the floor on Mondays. Elif waters the plants on Fridays.", 4, "Her doğru cümle 2 puan.")],
   "Plan → cümle.", g=TB("ING6_T1W_G10"), uyaran="tablo", tarif="Boş görev dağılım tablosu.", beceri="içerik düzenleme")

OY("W5", "OYSS (görselli)", "zor",
   "Look at the blog template. **Write** a blog post about a celebration at your school.",
   [P("**Write** a title.", "Republic Day at Our School", 1),
    P("**Write** 4 sentences: when, what you did, who joined, how you felt.", "On 29th October, we celebrated Republic Day. We sang the National Anthem. All students and teachers joined. We felt proud.", 8, "Her doğru içerik ögesi 2 puan.")],
   "Blog yazısı.", g=TB("ING6_T1W_G11"), uyaran="belge", tarif="Blog şablonu.", beceri="blog yazma")

OY("W6", "OYSS (bağlam)", "orta",
   "Think about your paragraph about your school day.",
   [P("**Write** one thing you did well in your writing.", "I used capital letters and full stops correctly.", 2),
    P("**Write** one thing you want to do better next time.", "Next time, I want to use more linking words like 'then' and 'after that'.", 2)],
   "Yazmayı değerlendirme.", uyaran="metin", beceri="yansıtma")
