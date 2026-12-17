# E8.5.R1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Read Kerem's blog post.",
  [p("a", "Write the main idea of the post in ONE sentence.", "Kerem uses the Internet to learn about space.", 2, "Ana fikir: 2 puan.", "Ayrıntı yazılmış: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write TWO details that support the main idea.", "He watches videos about planets. / He follows a space website.", 2, "İki ayrıntı: 2 puan.", "Bir: 1 puan.", "Yok: 0 puan."),
   p("c", "Write a title for the post.", "My Online Space Lessons", 1, "Uygun başlık: 1 puan.", "—", "Yok: 0 puan.")],
  "Ana fikir + ayrıntı.",
  g=lambda n: ilan(n, dict(bg="ap_yatak_oda", nesneler=[("teleskop", 0.86, 0.92, 0.35)]), (0.06, 0.06, 0.66, 0.88),
                   "KEREM'S BLOG\nI love space! Every evening I watch videos about planets and stars. I also follow a space website, and I write my own notes about the Moon."),
  cizim="Kerem'in blogu; teleskop.", beceri="ana fikir")

O("orta", "metin", "Read the text.\n\"Many students use the Internet before bed. They watch videos or chat with friends until late. Experts say this is not healthy. The light from screens makes it hard to fall asleep, and students feel tired the next day.\"",
  [p("a", "Write the main idea of the text.", "Using screens before bed is not healthy for students.", 2, "Ana fikir: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write TWO problems mentioned in the text.", "It is hard to fall asleep. / Students feel tired the next day.", 2, "İki sorun: 2 puan.", "Bir: 1 puan.", "Yok: 0 puan."),
   p("c", "Write ONE piece of advice for these students.", "They should turn off their phones an hour before bed.", 1, "Uygun öneri: 1 puan.", "—", "Yok: 0 puan.")],
  "Ana fikir ve ayrıntı.", beceri="ana fikir")

O("orta", "grafik", "Read the text and look at the graph.\n\"Our class kept a diary of their screen time for a week. They used screens the most at the weekend and the least on Wednesday.\"",
  [p("a", "The graph has ONE mistake. Find it and explain.", "Wednesday's bar is wrong: it is higher than Monday's, but Wednesday should be the lowest.", 3,
     "Hata + açıklama: 3 puan.", "Hata bulunmuş, açıklama yok: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write the main idea of the text in ONE sentence.", "The class uses screens most at the weekend.", 2, "Ana fikir: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan.")],
  "Metin-grafik ana fikir.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [3, 4, 2, 6], ["bilgisayar"] * 4, 7, 7, adlar=["Mon", "Wed", "Fri", "Sat–Sun"]),
  cizim="Ekran süresi; Çarşamba hatalı (4).", beceri="karşılaştırma")

O("zor", "resim", "Read the messages between Elif and Can.",
  [p("a", "Write the main idea of Elif's first message.", "Elif thinks she spends too much time on social media.", 2, "Ana fikir: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write Can's advice in your own words.", "He tells her to turn off notifications and use the app only after homework.", 2, "Doğru: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Do you agree with Can? Write ONE sentence.", "Yes, I agree, because notifications take our attention.", 1, "Görüş + gerekçe: 1 puan.", "—", "Yok: 0 puan.")],
  "Mesajlarda ana fikir.",
  g=lambda n: U.sohbet_genis(n, "elif", "can", [("sol", "I check social media all the time. I can't focus on my homework. What should I do?"), ("sag", "Turn off the notifications and open the app only after your homework.")]),
  cizim="Elif–Can mesajı.", beceri="ana fikir")

O("orta", "resim", "Read Defne's post on the screen.",
  [p("a", "Write the main idea of the post.", "Defne uses the Internet to keep in touch with her cousin in Germany.", 2, "Ana fikir: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write a short reply to Defne (TWO sentences) about how YOU use the Internet to keep in touch.", "That's nice! I send messages to my grandparents every day.", 3,
     "İki uygun cümle: 3 puan.", "Bir cümle: 1-2 puan.", "Yok: 0 puan.")],
  "Ana fikir + yanıt.",
  g=lambda n: bilgisayarda(n, "defne", "ap_salon", "My cousin lives in Germany. We can't meet often, but we make video calls every Sunday and share photos. The Internet keeps us close!"),
  cizim="Defne'nin gönderisi.", beceri="ana fikir")
