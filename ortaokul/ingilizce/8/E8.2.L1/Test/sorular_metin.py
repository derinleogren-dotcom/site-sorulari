# E8.2.L1 · 20 soru (gençlerin düzenli etkinlikleri; ifadeleri anlama).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
BS = (0.5, 0.04, 0.46, 0.2, 0.55, 0.33)   # sağ tek balon
BL = (0.03, 0.04, 0.4, 0.2, 0.3, 0.33)

# 1
Q("K8 Boşluk doldurma", "kolay", "resim",
  "Emre asks Elif: \"What do you usually do after school?\" Look at the picture.\n**Which of the following completes Elif's answer?**",
  "play the guitar in my room",
  [("go swimming with my cousin", "Resimde havuz ya da deniz yok."), ("watch TV in the living room", "Elif yatak odasında, televizyon yok."),
   ("play chess with my dad", "Satranç ve baba yok.")],
  "Yanıt resimdeki etkinlik ve yerle uyuşmalı.", "Yatak odasında gitarlı Elif.", "Odasında gitar çalıyor.",
  g=lambda n: sahne(n, dict(bg="ap_yatak_oda", kisiler=[("elif", "yan_oturan", 0.4, 0.82)], nesneler=[("gitar", 0.53, 0.82, 0.34)], balon=[BS]),
                    ogeler=[balon(*BS[:4], "I usually ______ .")]),
  cizim="Yatak odasında gitar çalan Elif; balon.", beceri="düzenli etkinlik ifadesi")

# 2
Q("K6 Eşleştirme", "orta", "resim",
  "Look at the pictures I–IV and read what the teenagers say.\na) I'm keen on art. I paint every weekend.\nb) I can't stand sitting still. I love ball games.\nc) I'm fond of reading novels.\nd) Music is my passion. I practise every day.\n**Which of the following matches them correctly?**",
  "I–c, II–a, III–b, IV–d",
  [("I–a, II–c, III–b, IV–d", "Kitap ile boya paletini karıştırma."), ("I–c, II–a, III–d, IV–b", "Futbol ile piyanoyu karıştırma."),
   ("I–c, II–d, III–b, IV–a", "Sanat ile müziği karıştırma.")],
  "Her ifadedeki anahtar sözcük (art, ball games, novels, music) bir resimle eşlenir.", "I kitap, II boya, III futbol, IV piyano.", "I–c, II–a, III–b, IV–d.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=2, paneller=[
      dict(bg="ap_kutuphane", kisiler=[("can", "yan_oturan", 0.45, 0.85)], nesneler=[("kitap_acik", 0.62, 0.62, 0.14, "merkez")]),
      dict(bg="ap_sinif", kisiler=[("defne", "yan_duz", 0.4, 0.85)], nesneler=[("boya_paleti", 0.62, 0.55, 0.2, "merkez")]),
      dict(bg="ap_park", kisiler=[("emre", "yan_kosan", 0.4, 0.88)], nesneler=[("futbol_topu", 0.65, 0.9, 0.12)]),
      dict(bg="ap_salon", kisiler=[("elif", "yan_oturan", 0.35, 0.85)], nesneler=[("piyano_dik", 0.65, 0.88, 0.45)])]), 1600, 1200,
                    ogeler=[bant(2, 2, 0.12, ["I", "II", "III", "IV"])]),
  cizim="4 panel hobi.", beceri="ilgi ifadelerini anlama")

# 3
Q("Takvim · sıklık", "orta", "resim",
  "The table shows Can's activities in a usual week.\n**Which of the following is correct?**",
  "Can plays football three times a week.",
  [("Can rides his bike every day.", "Bisiklet yalnız cumartesi."), ("Can never reads books.", "Perşembe kitap okuyor."),
   ("Can plays the guitar twice a week.", "Gitar yalnız salı.")],
  "Sıklık: simgeyi taşıyan gün sayısı.", "Pzt, Çarş, Cuma futbol; Salı gitar; Perş kitap; Cmt bisiklet.", "Haftada üç kez futbol.",
  g=lambda n: sahne(n, dict(takvim=(0.25, 0.25, 0.72, 0.45, 7, 1, {(0, 0): "futbol_topu", (1, 0): "gitar", (2, 0): "futbol_topu", (3, 0): "kitap_acik", (4, 0): "futbol_topu", (5, 0): "bisiklet"}),
                            kisiler=[("can", "on_gosteren", 0.12, 0.8)], bant=[(0.25, 0.25, 0.72, 0.07)]), ogeler=gunler(0.25, 0.25, 0.72, 0.07)),
  cizim="Can'ın haftalık etkinlik çizelgesi.", beceri="sıklık zarfları")

# 4
Q("K1 Öncüllü · grafikli", "zor", "grafik",
  "A school asked its students: \"What do you do every day in your free time?\" The graph shows the answers.\n(TV = watching TV, computer = using the computer, book = reading, bike = cycling)\nI. Fewer students read every day than ride a bike.\nII. Twice as many students use the computer as ride a bike.\nIII. Watching TV is the most popular activity.\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "II: 18 = 2 × 9."), ("II and III", "En yüksek çubuk bilgisayar (18); III yanlış."), ("I, II and III", "TV 12, bilgisayar 18.")],
  "Çubuk değerleri karşılaştırılır.", "TV 12, bilgisayar 18, kitap 6, bisiklet 9.", "I ve II doğru.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [12, 18, 6, 9], ["televizyon", "bilgisayar", "kitap_acik", "bisiklet"], 20, 10, adlar=["TV", "computer", "reading", "cycling"]),
  cizim="Serbest zaman etkinlikleri sütun grafiği.", beceri="grafikten çıkarım")

# 5
Q("Diyalog · sıklık", "kolay", "resim",
  "Read the chat between Defne and Can.\n**How often does Can go to the cinema?**",
  "about once a month",
  [("every Saturday", "Cumartesi geç uyuyor ve parka gidiyor."), ("never", "'Not very often' hiç değil demek değil."), ("twice a week", "Metinde geçmiyor.")],
  "'Not very often. Maybe once a month.' sıklığı verir.", "Can'ın son mesajı.", "Ayda bir kez.",
  g=lambda n: sohbet_genis(n, "defne", "can", [("sol", "What do you usually do at weekends?"), ("sag", "I usually sleep late on Saturdays. Then I meet my friends at the park."),
                                               ("sol", "Do you ever go to the cinema?"), ("sag", "Not very often. Maybe once a month.")]),
  cizim="Defne–Can mesajları.", beceri="sıklık ifadesini anlama")

# 6
Q("Resim + diyalog", "kolay", "resim",
  "It is Saturday morning. Look at the picture and read the conversation.\n**Which of the following is correct?**",
  "Emre usually gets up late at weekends.",
  [("Emre gets up early every day.", "'I always sleep late at weekends' diyor."), ("Emre's mum sleeps late on Saturdays.", "Uyuyan Emre."),
   ("It is a school day today.", "Bugün cumartesi.")],
  "'always … at weekends' düzenli alışkanlığı gösterir.", "Saat 11; Emre yatakta.", "Emre hafta sonları geç kalkar.",
  g=lambda n: sahne(n, dict(bg="ap_yatak_oda", kisiler=[("emre", "yan_uyuyan", 0.6, 0.85), ("anne", "yan_gosteren", 0.18, 0.88)], nesneler=[("saat_11", 0.85, 0.3, 0.16, "merkez")],
                            balon=[BL, (0.45, 0.04, 0.32, 0.22, 0.6, 0.45)]),
                    ogeler=[balon(*BL[:4], "Emre, it's eleven o'clock! Wake up!"), balon(0.45, 0.04, 0.32, 0.22, "But Mum, I always sleep late at weekends!")]),
  cizim="Yatakta Emre, kapıda anne, duvarda saat 11.", beceri="alışkanlık ifadesi")

# 7
Q("K2 En uygun yanıt", "orta", "resim",
  "Elif sees Defne in the park early in the morning. Look at the picture.\n**Elif:** Do you go jogging every morning, Defne?\n**Which is the best answer for Defne?**",
  "Yes, I do. I always take my dog with me.",
  [("No, I don't. I hate running.", "Resimde koşuyor."), ("Yes, I am. I love it.", "'Do you…?' sorusuna 'Yes, I do' ile yanıt verilir."),
   ("I go swimming every morning.", "Resimde yüzme yok.")],
  "Yanıt; soru yapısına (Do you…?) ve resme uygun olmalı.", "Parkta köpeğiyle koşan Defne.", "Yes, I do + köpek.",
  g=lambda n: sahne(n, dict(bg="ap_park", kisiler=[("defne", "yan_kosan", 0.45, 0.88)], nesneler=[("kopek", 0.68, 0.9, 0.16)])),
  cizim="Parkta köpeğiyle koşan Defne.", beceri="düzenli etkinlik sorusuna yanıt", uzun=True)

# 8
Q("K10 Uyumsuz cümle", "orta", "resim",
  "Can is talking about himself.\n(I) I'm a real couch potato. (II) I spend hours watching TV on the sofa. (III) I go to the gym every day after school. (IV) I don't like doing exercise.\n**Which sentence does NOT match the others?**",
  "III",
  [("I", "Konuyu veren cümle (hareketsiz biri)."), ("II", "Couch potato ile uyumlu."), ("IV", "Spor sevmeme uyumlu.")],
  "Diğer cümleler hareketsiz bir yaşamı anlatıyor; III çelişiyor.", "Resim: koltukta TV izleyen Can.", "III uyumsuz.",
  g=lambda n: sahne(n, dict(bg="ap_salon", kisiler=[("can", "yan_oturan", 0.35, 0.85)], nesneler=[("televizyon", 0.75, 0.75, 0.3)])),
  cizim="Salonda TV izleyen Can.", beceri="metin bütünlüğü")

# 9
Q("K7 Panel sıralama", "kolay", "resim",
  "Look at Elif's day in the pictures I, II and III.\na) She practises the piano in the evening.\nb) She goes jogging early in the morning.\nc) She has lessons at school during the day.\n**Which sentences go with pictures I, II and III in order?**",
  "b – c – a",
  [("a – b – c", "Sıra resimlerle uyuşmuyor."), ("c – b – a", "Sabah koşusu ile okul yer değiştirmiş."), ("b – a – c", "Piyano ile okul yer değiştirmiş.")],
  "I park/koşu, II sınıf, III piyano.", "Panel içerikleri.", "b – c – a.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_park", kisiler=[("elif", "yan_kosan", 0.5, 0.88)]),
      dict(bg="ap_sinif", kisiler=[("elif", "yan_oturan", 0.5, 0.88)], nesneler=[("kitap_acik", 0.7, 0.65, 0.12, "merkez")]),
      dict(bg="ap_salon", kisiler=[("elif", "yan_oturan", 0.35, 0.88)], nesneler=[("piyano_dik", 0.68, 0.9, 0.5)])]), 1800, 700,
                    ogeler=[bant(3, 1, 0.14, ["I", "II", "III"])]),
  cizim="Elif'in günü: koşu, okul, piyano.", beceri="günlük rutin")

# 10
Q("Tablo · kim?", "orta", "resim",
  "The table shows what three teenagers like (✓) and don't like (✗). (Rows from top: Can, Elif, Emre)\nOne of them says: \"I'm keen on music and reading, but I'm not interested in football at all.\"\n**Who is speaking?**",
  "Elif",
  [("Can", "Can futbolu seviyor."), ("Emre", "Emre gitar ve kitabı sevmiyor."), ("All of them", "Yalnız bir kişi uyuyor.")],
  "Üç bilgi aynı satırda doğrulanmalı.", "Elif: gitar ✓, top ✗, bilgisayar ✓, kitap ✓.", "Elif.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["gitar", "futbol_topu", "bilgisayar", "kitap_acik"],
                    [["tik", "tik", "carpi", "tik"], ["tik", "carpi", "tik", "tik"], ["carpi", "tik", "tik", "carpi"]]),
  cizim="3 genç × 4 ilgi tik/çarpı tablosu.", beceri="beğeni ifadelerini eşleme")

# 11
Q("Duygu çıkarma", "kolay", "resim",
  "Defne is at the supermarket with her mum. She says: \"Oh no, not again! This is so boring!\"\n**How does Defne feel about shopping with her mum?**",
  "She dislikes it.",
  [("She enjoys it a lot.", "'so boring' sevmediğini gösterir."), ("She prefers it to other activities.", "Tercih değil, şikâyet."),
   ("She does it every day.", "Sıklık bilgisi yok.")],
  "'boring', 'Oh no, not again!' olumsuz tutum bildirir.", "Markette anne ve Defne.", "Sevmiyor.",
  g=lambda n: sahne(n, dict(bg="ap_market", kisiler=[("anne", "yan_gosteren", 0.3, 0.88), ("defne", "yan_duz", 0.7, 0.88, True)], nesneler=[("alisveris_sepeti", 0.47, 0.88, 0.18)],
                            balon=[(0.55, 0.04, 0.42, 0.2, 0.68, 0.35)]), ogeler=[balon(0.55, 0.04, 0.42, 0.2, "Oh no, not again! This is so boring!")]),
  cizim="Markette annesiyle sıkılan Defne.", beceri="beğenmeme ifadesi")

# 12
Q("Görsel seçenek", "orta", "resim",
  "Zeynep: \"I'm crazy about technology. I spend most of my free time designing websites and chatting with my online friends.\"\n**Which picture shows Zeynep's favourite free-time activity?**",
  "D",
  [("A", "Televizyon izlemekten söz etmiyor."), ("B", "Bisiklet yok."), ("C", "Müzik yok.")],
  "'technology, websites, online' → bilgisayar.", "Anahtar sözcükler.", "D (bilgisayar).",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(nesneler=[("televizyon", 0.5, 0.7, 0.5)]), dict(nesneler=[("bisiklet", 0.5, 0.75, 0.45)]),
      dict(nesneler=[("gitar", 0.5, 0.8, 0.6)]), dict(nesneler=[("bilgisayar", 0.5, 0.7, 0.5)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 etkinlik nesnesi.", beceri="ilgi alanı çıkarma")

# 13
Q("Diyalog · tercih", "orta", "resim",
  "Read the chat between Emre and Elif.\n**What does Elif prefer?**",
  "watching films at the cinema",
  [("watching films at home", "Emre evde izlemeyi tercih ediyor."), ("reading books instead of films", "Kitap geçmiyor."),
   ("watching films on her phone", "Telefondan söz edilmiyor.")],
  "'I prefer … because …' tercihi ve nedeni verir.", "Elif: 'I prefer the cinema because the screen is huge.'", "Sinemada izlemeyi tercih ediyor.",
  g=lambda n: sohbet_genis(n, "emre", "elif", [("sol", "Do you prefer watching films at home or at the cinema?"), ("sag", "I prefer the cinema because the screen is huge. What about you?"),
                                              ("sol", "I prefer my sofa! It's more comfortable.")]),
  cizim="Emre–Elif mesajları.", beceri="tercih ifadesi")

# 14
Q("Resim + olumsuz kök", "zor", "resim",
  "Look at the picture. Emre says: \"I spend too much time on my phone. I check it every five minutes, even at school.\"\n**Which of the following is NOT true about Emre?**",
  "He rarely uses his phone.",
  [("He uses his phone very often.", "'every five minutes' sık kullanım."), ("He checks his phone at school too.", "'even at school'."),
   ("He thinks he uses it too much.", "'too much time' kendi düşüncesi.")],
  "Sıklık ifadeleri (every five minutes) ile 'rarely' çelişir.", "Okul bahçesinde telefona bakan Emre.", "Nadiren kullanmıyor.", kt="olumsuz",
  g=lambda n: sahne(n, dict(bg="ap_okul_bahce", kisiler=[("emre", "yan_telefon", 0.5, 0.88)])), cizim="Okul bahçesinde telefonlu Emre.", beceri="sıklık çıkarımı")

# 15
Q("Metin · ayrıntı", "kolay", "metin",
  "\"Hi, I'm Kerem. I'm fourteen. I go to the swimming pool three times a week. On Sundays, I usually visit my grandparents. I never miss my favourite TV show on Friday nights.\"\n**What does Kerem do on Friday nights?**",
  "He watches his favourite TV show.",
  [("He goes swimming.", "Yüzme haftada üç gün; cuma gecesi değil."), ("He visits his grandparents.", "Pazar günleri."), ("He sleeps early.", "Geçmiyor.")],
  "'never miss … on Friday nights' her cuma izlediğini gösterir.", "Metin.", "Cuma geceleri dizisini izler.", g=None, beceri="ayrıntı")

# 16
Q("Sözcük · anlam", "orta", "metin",
  "\"My sister is a bookworm. She reads at least two books every week.\"\n**What does 'bookworm' mean?**",
  "someone who loves reading",
  [("someone who writes books", "Okumaktan söz ediliyor."), ("someone who sells books", "Satış yok."), ("someone who hates books", "Haftada iki kitap okuyor.")],
  "Anlam, ardından gelen açıklamayla tahmin edilir.", "'reads at least two books every week'", "Okumayı seven kişi.", g=None, beceri="kalıp ifade")

# 17
Q("Diyalog · uygun yanıt", "kolay", "metin",
  "**Ali:** How often do you play computer games?\n**Ece:** ______\n**Which is the best answer?**",
  "Only at weekends, for an hour or so.",
  [("Yes, I do. I play them.", "'How often' sorusu evet/hayır yanıtı istemez."), ("I'm playing now.", "Şu anı anlatıyor, sıklığı değil."),
   ("Because they're fun.", "Neden bildiriyor.")],
  "'How often' → sıklık ifadesi.", "Soru sıklık soruyor.", "Sıklık bildiren yanıt.", g=None, beceri="sıklık sorusu")

# 18
Q("Bağlam · tercih", "orta", "metin",
  "\"I like playing basketball, but I prefer swimming because it's more relaxing. I hate getting up early, so I always go to the pool in the afternoon.\"\n**Which of the following is correct?**",
  "The speaker likes swimming more than basketball.",
  [("The speaker goes to the pool early in the morning.", "Öğleden sonra gidiyor."), ("The speaker doesn't like basketball.", "'I like playing basketball'."),
   ("The speaker thinks basketball is more relaxing.", "Yüzmeyi daha rahatlatıcı buluyor.")],
  "'prefer' tercih edilen etkinliği gösterir.", "Yüzme > basketbol; öğleden sonra.", "Yüzmeyi daha çok seviyor.", g=None, beceri="tercih ve neden", uzun=True)

# 19
Q("Metin · çıkarım", "zor", "metin",
  "\"Zeynep is a busy teenager. She has violin lessons on Mondays and Wednesdays, and she goes to drama club on Tuesdays. On Thursdays, she helps her grandmother with shopping. She keeps Fridays free for her friends.\"\n**On which day can Zeynep go to the cinema with her friends?**",
  "Friday",
  [("Monday", "Keman dersi."), ("Tuesday", "Drama kulübü."), ("Thursday", "Büyükannesine yardım.")],
  "Boş gün metindeki son cümleden çıkarılır.", "Cuma arkadaşlara ayrılmış.", "Cuma.", g=None, beceri="çıkarım")

# 20
Q("Bağlam · zor", "zor", "metin",
  "\"When I was younger, I watched cartoons every afternoon. Now I'm fourteen, and I prefer spending my free time outside. I play tennis twice a week and go hiking with my dad once a month.\"\n**What can we understand from the text?**",
  "The speaker's free-time activities have changed.",
  [("The speaker still watches cartoons every afternoon.", "Artık dışarıda vakit geçirmeyi tercih ediyor."),
   ("The speaker plays tennis every day.", "Haftada iki kez."), ("The speaker goes hiking twice a week.", "Ayda bir kez.")],
  "Geçmiş (When I was younger) ile şimdi (Now) karşılaştırılır.", "Çizgi film → dış mekân etkinlikleri.", "Etkinlikleri değişmiş.", g=None, beceri="çıkarım", uzun=True)
