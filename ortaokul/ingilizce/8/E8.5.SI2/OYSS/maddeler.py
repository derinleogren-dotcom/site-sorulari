# E8.5.SI2 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
O("kolay", "resim", "Look at the poster about the Internet. Your friend asks you questions about it.",
  [p("a", "Friend: \"How many people use the Internet?\" Write your answer.", "More than five billion people use it.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Friend: \"What do people mostly do online?\" Write your answer.", "They mostly watch videos.", 2, "Doğru ve tam: 2 puan.", "Bilgi doğru, yapı hatalı: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write ONE question you can ask your friend about the poster.", "How long do people spend online every day?", 2, "Uygun soru: 2 puan.", "Hatalı ama anlaşılır: 1 puan.", "Yok: 0 puan.")],
  "Bilgi alışverişi.",
  g=lambda n: ilan(n, dict(bg="ap_sinif", nesneler=[("akilli_telefon", 0.86, 0.92, 0.3)]), (0.06, 0.06, 0.66, 0.88),
                   "INTERNET FACTS\nUsers: more than 5 billion\nTime online: 6 hours a day\nMost popular activity: watching videos"),
  cizim="İnternet bilgileri afişi.", beceri="bilgi alışverişi")

O("orta", "metin", "Write TWO advantages and TWO disadvantages of the Internet.",
  [p("a", "Two advantages.", "We can find information quickly. / We can talk to friends in other countries.", 2, "İki avantaj: 2 puan.", "Bir: 1 puan.", "Yok: 0 puan."),
   p("b", "Two disadvantages.", "Some people spend too much time online. / Some websites have wrong information.", 2, "İki dezavantaj: 2 puan.", "Bir: 1 puan.", "Yok: 0 puan."),
   p("c", "Write your opinion in ONE sentence. Use 'In my opinion' or 'I think'.", "In my opinion, the Internet is useful if we use it carefully.", 1, "Uygun görüş: 1 puan.", "—", "Yok: 0 puan.")],
  "Görüş ve bilgi.", beceri="bilgi + görüş")

O("orta", "grafik", "The graph shows how many hours students in four classes spend online every day. You are telling your teacher about it.",
  [p("a", "Write TWO sentences giving information from the graph.", "Class 8A spends four hours online. Class 8C spends the least time, only one hour.", 2, "İki doğru cümle: 2 puan.", "Bir: 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE sentence comparing two classes.", "8A spends more time online than 8B.", 1, "Doğru: 1 puan.", "—", "Yok: 0 puan."),
   p("c", "Write ONE piece of advice for the class that spends the most time online.", "They should spend less time online and do more sports.", 2, "Uygun öneri: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan.")],
  "Grafikle bilgi verme.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [4, 3, 1, 2], ["bilgisayar"] * 4, 5, 5, adlar=["8A", "8B", "8C", "8D"]),
  cizim="Sınıflara göre günlük saat.", beceri="bilgi + öneri")

O("zor", "resim", "Read the messages between Ali and Zeynep. Complete the conversation.",
  [p("a", "Write Zeynep's answers (TWO lines).", "It's a website for learning maths with games. / Yes, it's free. You just need an e-mail address.", 3,
     "İki uygun yanıt: 3 puan.", "Bir uygun yanıt: 1-2 puan.", "Yok: 0 puan."),
   p("b", "Write ONE more question Ali can ask about the website.", "Is it safe to use?", 2, "Uygun soru: 2 puan.", "Hatalı ama anlaşılır: 1 puan.", "Yok: 0 puan.")],
  "Bilgi isteme/verme.",
  g=lambda n: U.sohbet_genis(n, "ali", "zeynep", [("sol", "What's 'Math Planet'? Everyone is talking about it."), ("sag", "......"), ("sol", "Sounds great! Is it free?"), ("sag", "......")]),
  cizim="Ali–Zeynep; yanıtlar boş.", beceri="bilgi verme")

O("orta", "resim", "Look at the picture. Elif's little brother wants to start using the Internet. Elif gives him information and advice.",
  [p("a", "Write THREE safety tips Elif can give him.", "Never share your password. / Don't talk to strangers. / Tell Mum or Dad if something is strange.", 3,
     "Üç öneri: 3 puan.", "Her öneri 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE useful thing he can do online.", "He can watch science videos for his lessons.", 2, "Uygun: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan.")],
  "Öneri verme.",
  g=lambda n: O8.elif_kardes(U.GD, n),
  cizim="Elif bilgisayar başında; kardeşinin sorusu.", beceri="öneri")
