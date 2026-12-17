# E8.5.W1 · 20 soru (internet alışkanlıklarını anlatan paragraf yazma).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])

# 1
Q("Kart → paragraf · uzun şıklı", "orta", "resim",
  "Kerem filled in this card. Now he is writing a paragraph about his Internet habits.\n**Which paragraph matches the card?**",
  "I go online every day for about two hours. I usually watch science videos, but I never play online games.",
  [("I go online once a week. I usually play online games with my friends.", "Her gün; oyun yok."), ("I never use the Internet because I don't have a computer.", "Kullanıyor."),
   ("I go online every day for five hours. I mostly chat with my friends.", "2 saat; video.")],
  "Karttan paragraf.", "Her gün, 2 saat, bilim videoları, oyun asla.", "Doğru paragraf.",
  g=lambda n: ilan(n, dict(bg="ap_sinif"), (0.15, 0.08, 0.7, 0.84),
                   "MY INTERNET HABITS\nName: Kerem\nHow often: every day\nHow long: 2 hours\nFavourite: science videos\nOnline games: never"),
  cizim="Kerem'in kartı.", beceri="bilgiden paragraf", uzun=True)

# 2
Q("Konu cümlesi", "orta", "metin",
  "Defne wants to write a paragraph about her Internet habits.\n**Which is the best TOPIC sentence?**",
  "I use the Internet a lot in my daily life.",
  [("My brother is twelve years old.", "Konu dışı."), ("Yesterday I went to the park.", "Konu dışı."), ("Pizza is my favourite food.", "Konu dışı.")],
  "Konu cümlesi.", "Paragrafın konusunu tanıtır.", "Doğru cümle.", g=None, beceri="konu cümlesi")

# 3
Q("Ekran · eksik cümle", "orta", "resim",
  "Look at Elif's paragraph on the screen. One sentence is missing.\n**Which sentence fits the gap?**",
  "I usually do research for my homework.",
  [("I don't have a computer.", "Çelişki."), ("My favourite colour is red.", "Konu dışı."), ("I never go online.", "Çelişki.")],
  "Akışa uygun cümle.", "Saat 5 → ödev; sonra video.", "Doğru cümle.",
  g=lambda n: bilgisayarda(n, "elif", "ap_yatak_oda", "I go online every day after school. ______ After that, I watch music videos for half an hour."),
  cizim="Elif bilgisayar başında; paragrafta boşluk.", beceri="paragraf tamamlama")

# 4
Q("Grafik → cümle", "orta", "grafik",
  "Ali is writing about his weekly Internet use. Look at the graph.\n**Which sentence should he write?**",
  "I spend the most time online on Saturdays.",
  [("I spend the most time online on Mondays.", "Pazartesi 1."), ("I never go online on Wednesdays.", "Çarşamba 2."), ("I spend the same time online every day.", "Farklı.")],
  "Grafikten cümle.", "Pzt 1, Çar 2, Cum 3, Cmt 4.", "Cumartesi.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [1, 2, 3, 4], ["bilgisayar"] * 4, 5, 5, adlar=["Mon", "Wed", "Fri", "Sat"]),
  cizim="Ali'nin gün gün saatleri.", beceri="grafikten cümle")

# 5
Q("Tablo → cümle", "orta", "tablo",
  "Emre is writing about his Internet habits. Look at the table (computer = games, camera = video calls, e-book = reading). Rows from top: Can, Elif, Emre.\n**Which sentence is correct for Emre's paragraph?**",
  "I play online games and read e-books, but I don't make video calls.",
  [("I make video calls every day.", "Video ✗."), ("I never play online games.", "Oyun ✓."), ("I don't read e-books.", "E-kitap ✓.")],
  "Tablodan cümle.", "Emre: oyun ✓, video ✗, e-kitap ✓.", "Doğru cümle.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["bilgisayar", "kamera", "e_kitap"],
                    [["carpi", "tik", "tik"], ["tik", "tik", "carpi"], ["tik", "carpi", "tik"]]),
  cizim="3 kişi × oyun/video/e-kitap.", beceri="tablodan cümle")

# 6
Q("Öncüllü", "orta", "metin",
  "Yusuf is writing a paragraph about his Internet habits.\nI. I usually go online after dinner.\nII. I mostly watch football videos.\nIII. My uncle lives in Ankara.\nIV. I think I should spend less time online.\n**Which sentences belong in his paragraph?**",
  "I, II and IV",
  [("I and III", "III konu dışı."), ("II and III", "III konu dışı."), ("III and IV", "III konu dışı.")],
  "Konu bütünlüğü.", "III ilgisiz.", "I, II, IV.", g=None, beceri="konu bütünlüğü")

# 7
Q("Notlar → cümle", "orta", "resim",
  "Zeynep wrote notes for her paragraph in a message to herself.\n**Which sentence uses all her notes correctly?**",
  "I chat with my cousins online every Sunday for an hour.",
  [("I chat with my cousins online every day for five hours.", "Pazar, 1 saat."), ("My cousins never chat online.", "Çelişki."), ("I play games with my cousins on Monday.", "Sohbet, Pazar.")],
  "Notlardan cümle.", "kuzenler + Pazar + 1 saat + sohbet.", "Doğru cümle.",
  g=lambda n: sohbet_genis(n, "zeynep", "zeynep", [("sol", "Notes: chat / cousins / every Sunday / one hour")]),
  cizim="Zeynep'in notları.", beceri="nottan cümle")

# 8
Q("Sonuç cümlesi", "orta", "metin",
  "\"I go online every day. I usually watch videos and chat with my friends. Sometimes I stay online until midnight, and I feel tired at school.\"\n**Which is the best CONCLUDING sentence?**",
  "So, I think I need to spend less time online.",
  [("My best friend is Ali.", "Konu dışı."), ("First, I go online.", "Giriş cümlesi."), ("The Internet started in the 1960s.", "Bilgi; sonuç değil.")],
  "Sonuç cümlesi.", "Yorgunluk → az kullanmalı.", "Doğru cümle.", g=None, beceri="sonuç cümlesi")

# 9
Q("Bağlaç", "orta", "metin",
  "\"I love online games. ______, I only play them at weekends because I have a lot of homework on weekdays.\"\n**Which linker completes the sentence?**",
  "However",
  [("Because", "Cümle başı yanlış."), ("And", "Zıtlık gerekli."), ("So", "Zıtlık gerekli.")],
  "Zıtlık bağlacı.", "Seviyor ama sınırlı.", "However.", g=None, beceri="bağlaç")

# 10
Q("Plan → cümle", "orta", "resim",
  "Look at Ece's paragraph plan.\n1 how often  2 what I do  3 ?\n**Which sentence is best for step 3 (my opinion)?**",
  "I think the Internet is very useful, but we should use it carefully.",
  [("I go online every evening.", "Adım 1."), ("I mostly watch cooking videos.", "Adım 2."), ("My computer is grey.", "Konu dışı.")],
  "Plana göre cümle.", "Görüş.", "Doğru cümle.",
  g=lambda n: adimlar(n, ["kum_saati", "kamera", None], adlar=("1 how often", "2 what I do", "3 ?")),
  cizim="Paragraf planı: kum saati, kamera, boş.", beceri="planla yazma")

# 11
Q("Sıralama · uzun şıklı", "zor", "metin",
  "I. Finally, I read e-books before I go to sleep.\nII. The Internet is an important part of my day.\nIII. In the morning, I check the weather online.\nIV. After school, I use it for my homework.\n**Which is the best order for the paragraph?**",
  "II – III – IV – I",
  [("I – II – III – IV", "'Finally' başta olmaz."), ("III – II – IV – I", "Konu cümlesi önce."), ("II – IV – III – I", "Sabah okuldan önce.")],
  "Paragraf düzeni.", "Konu → sabah → okul sonrası → gece.", "II – III – IV – I.", g=None, beceri="paragraf düzeni", uzun=True)

# 12
Q("Grafik → cümle", "orta", "grafik",
  "Can is writing about how he spends his time online. Look at the chart (camera = videos, ball = games, book = homework).\n**Which sentence should Can write?**",
  "I spend half of my online time watching videos.",
  [("I spend most of my online time doing homework.", "20%."), ("I never play online games.", "30%."), ("I spend half of my online time playing games.", "30%.")],
  "Grafikten cümle.", "Video 50, oyun 30, ödev 20.", "Doğru cümle.",
  g=lambda n: grafik_pasta(f"{n:02d}", [50, 30, 20], ["kamera", "top_oyuncak", "kitap_acik"]),
  cizim="Can'ın çevrimiçi zamanı.", beceri="grafikten cümle")

# 13
Q("Hata düzeltme", "orta", "metin",
  "Kerem wrote: \"I am spend two hours online in every day.\"\n**Which is the correct sentence?**",
  "I spend two hours online every day.",
  [("I spending two hours online every day.", "Fiil hatası."), ("I am spend two hours online every day.", "am gereksiz."), ("I spend two hours online in every days.", "in + days hatalı.")],
  "Dilbilgisi.", "Geniş zaman, every day.", "Doğru cümle.", g=None, beceri="hata düzeltme")

# 14
Q("Ekran · konu dışı", "zor", "resim",
  "Look at Can's paragraph on the screen.\n**Which sentence does NOT belong in the paragraph?**",
  "My sister has a cat.",
  [("I go online after dinner.", "Uygun."), ("I mostly play chess with my friends.", "Uygun."), ("I never go online before school.", "Uygun.")],
  "Konu bütünlüğü.", "Kedi ilgisiz.", "Konu dışı cümle.",
  g=lambda n: bilgisayarda(n, "can", "ap_salon", "I go online after dinner. I mostly play chess with my friends. My sister has a cat. I never go online before school."),
  cizim="Can'ın paragrafı.", beceri="konu bütünlüğü")

# 15
Q("Sözcük bankası", "orta", "resim",
  "Look at the word bank. Defne wants to write a sentence about her online habits with words from it.\n**Which sentence uses the words correctly and tells about her habit?**",
  "I usually chat with my friends online.",
  [("I chat usually my friends.", "Dilbilgisi hatalı."), ("I never download.", "Tek sözcük; eksik."), ("Usually I never chat download.", "Anlamsız.")],
  "Sözcükleri doğru kullanma.", "usually + chat.", "Doğru cümle.",
  g=lambda n: ilan(n, dict(bg="ap_sinif"), (0.15, 0.15, 0.7, 0.6), "WORD BANK\nusually   never   chat   download   online"),
  cizim="Sözcük bankası.", beceri="sözcük kullanımı")

# 16
Q("Görsel seçenek", "kolay", "resim",
  "\"I mostly use the Internet to listen to music and learn new songs on my guitar.\"\n**Which picture shows the writer's Internet habit?**",
  "C",
  [("A", "Yemek."), ("B", "Spor."), ("D", "Hayvanlar.")],
  "Paragraf-görsel.", "Müzik + gitar.", "Gitar (C).",
  g=lambda n: P4(n, [dict(bg="ap_mutfak", nesneler=[("corba_kase", 0.5, 0.75, 0.3)]), dict(bg="ap_park", nesneler=[("futbol_topu", 0.5, 0.85, 0.25)]),
                     dict(bg="ap_sahne", nesneler=[("gitar", 0.5, 0.85, 0.45)]), dict(bg="ap_orman", nesneler=[("aslan", 0.5, 0.85, 0.4)])]),
  cizim="4 panel: çorba, top, gitar, aslan.", beceri="anlam kontrolü")

# 17
Q("Birleştirme", "orta", "metin",
  "\"I read the news online. I watch science videos online.\"\n**Which is the best way to join the sentences?**",
  "I read the news and watch science videos online.",
  [("I read the news but watch science videos online.", "Zıtlık yok."), ("I read the news because watch science videos online.", "Hatalı."), ("I read the news or I watch science videos online yesterday.", "Hatalı.")],
  "and ile birleştirme.", "İki etkinlik.", "Doğru birleştirme.", g=None, beceri="birleştirme")

# 18
Q("Mesaj → paragraf cümlesi", "orta", "resim",
  "Ali asked Elif a question. Elif wants to use her answer in her paragraph.\n**Which sentence is best for her paragraph?**",
  "I usually go online after I finish my homework.",
  [("After homework.", "Tam cümle değil."), ("You go online after homework.", "Özne yanlış."), ("I went online yesterday.", "Alışkanlık değil.")],
  "Tam ve doğru cümle.", "Yanıt: after homework.", "Doğru cümle.",
  g=lambda n: sohbet_genis(n, "ali", "elif", [("sol", "When do you usually go online?"), ("sag", "After I finish my homework.")]),
  cizim="Ali–Elif mesajı.", beceri="yanıttan cümle")

# 19
Q("En iyi paragraf · uzun şıklı", "zor", "metin",
  "**Which is the best paragraph about someone's Internet habits?**",
  "I use the Internet every day. I usually do research for school and sometimes chat with friends. I think it is useful, but I try not to stay online too long.",
  [("The Internet is big. My cat is black. I like pizza. School starts at 8.", "Konu bütünlüğü yok."),
   ("Yesterday I went to the cinema with my family, and we ate popcorn.", "Konu değil."),
   ("I online every day. I research school and chat friend. It useful.", "Dilbilgisi hatalı.")],
  "Konu + destek + sonuç, doğru dil.", "Bütünlüklü paragraf.", "Doğru paragraf.", g=None, beceri="paragraf değerlendirme", uzun=True)

# 20
Q("Ekran · sonuç cümlesi", "orta", "resim",
  "Look at Zeynep's paragraph on the screen. It doesn't have a concluding sentence.\n**Which sentence is the best ending?**",
  "In short, the Internet helps me learn many new things.",
  [("My favourite food is pasta.", "Konu dışı."), ("First, I turn on my computer.", "Başlangıç."), ("Sometimes I chat.", "Sonuç değil.")],
  "Sonuç cümlesi.", "Öğrenme odaklı paragraf.", "Doğru cümle.",
  g=lambda n: bilgisayarda(n, "zeynep", "ap_kutuphane", "I use the Internet to learn. I watch history videos and read science articles. I also learn English words with an app. ______"),
  cizim="Zeynep'in paragrafı.", beceri="sonuç cümlesi")
