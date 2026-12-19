# E8.5.SP1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Look at the invitation. You can't go because you have a piano concert on that day.",
  [p("a", "Write a polite reply that refuses the invitation with an excuse.", "Thank you for the invitation, but I can't come. I have a piano concert that day.", 3,
     "Teşekkür + ret + bahane: 3 puan.", "Bir öğe eksik: 2 puan; iki öğe eksik: 1 puan.", "Kaba/ilgisiz: 0 puan."),
   p("b", "Suggest another time to meet.", "Maybe we can meet next weekend?", 2, "Uygun öneri: 2 puan.", "Anlaşılır ama hatalı: 1 puan.", "Yok: 0 puan.")],
  "Kibar ret + öneri.",
  g=lambda n: ilan(n, dict(bg="ap_salon", nesneler=[("pizza", 0.86, 0.92, 0.2)]), (0.08, 0.08, 0.64, 0.84),
                   "PIZZA PARTY!\nSaturday, 3 p.m.\nat Kerem's house\nPlease come!"),
  cizim="Pizza partisi davetiyesi.", beceri="ret yazma")

O("orta", "metin", "Write a reply for each offer.\n1. \"Would you like some cake?\" (You accept.)\n2. \"Shall I carry your bag?\" (You refuse politely.)\n3. \"Do you want to watch a horror film?\" (You refuse with an excuse.)",
  [p("a", "Write THREE replies.", "1. Yes, please! I love cake. / 2. No, thanks. It isn't heavy. / 3. Sorry, I can't. I get scared easily.", 3,
     "Üç uygun yanıt: 3 puan.", "Her uygun yanıt 1 puan.", "Yok: 0 puan."),
   p("b", "Underline the excuse in reply 3 and explain why it is polite.", "I get scared easily — it gives a reason, so it is polite.", 2, "Bahane + açıklama: 2 puan.", "Biri: 1 puan.", "Yok: 0 puan.")],
  "Kabul/ret/bahane.", beceri="teklife yanıt")

O("orta", "grafik", "The graph shows how many hours Can is busy on each day this week. His friend Elif invites him to the cinema.",
  [p("a", "Elif: \"Can you come to the cinema on Tuesday?\" Write Can's answer using the graph.", "Sorry, I can't. I'm very busy on Tuesday.", 2, "Grafiğe uygun ret: 2 puan.", "Bahane eksik: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write which day is best for Can and suggest it to Elif.", "How about Thursday? I'm free that day.", 3, "Doğru gün + öneri: 3 puan.", "Gün doğru, öneri eksik: 2 puan.", "Yanlış: 0 puan.")],
  "Grafiğe dayalı ret ve öneri.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [3, 6, 4, 0], ["kitap_acik"] * 4, 7, 7, adlar=["Mon", "Tue", "Wed", "Thu"]),
  cizim="Can'ın meşgul saatleri.", beceri="ret + öneri")

O("zor", "resim", "Read the messages between Defne and Yusuf. Complete Yusuf's lines.",
  [p("a", "Yusuf refuses the first offer with an excuse. Write his first line.", "Sorry, I can't. I have to help my dad in the shop.", 2, "Ret + bahane: 2 puan.", "Biri: 1 puan.", "Yok: 0 puan."),
   p("b", "Yusuf accepts the second offer. Write his second line.", "Sounds great! See you on Sunday.", 2, "Uygun kabul: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan."),
   p("c", "Write the phrase Defne uses to make an offer.", "Do you want to…? / What about…?", 1, "Doğru: 1 puan.", "—", "Yok: 0 puan.")],
  "Ret ve kabul.",
  g=lambda n: U.sohbet_genis(n, "defne", "yusuf", [("sol", "Do you want to go skating on Saturday?"), ("sag", "......"), ("sol", "What about Sunday then?"), ("sag", "......")]),
  cizim="Defne–Yusuf; Yusuf'un satırları boş.", beceri="ret/kabul")

O("orta", "resim", "Look at the picture. Ali's mother asks him to turn off the computer and help in the kitchen.",
  [p("a", "Write a short conversation (FOUR lines). Ali makes an excuse first, then accepts.",
     "Mum: Ali, can you help me in the kitchen? / Ali: Just a minute, Mum. I'm finishing my homework. / Mum: OK, but come quickly. / Ali: All right, I'm coming!", 4,
     "Bahane + kabul + dört satır: 4 puan.", "Bir öğe eksik: 2-3 puan.", "İlgisiz: 0 puan."),
   p("b", "Write another excuse Ali could use.", "I'm on a video call with my teacher.", 1, "Uygun bahane: 1 puan.", "—", "Yok: 0 puan.")],
  "Bahane + kabul.",
  g=lambda n: bilgisayarda(n, "ali", "ap_salon", "Mum: Ali, turn off the computer and help me in the kitchen, please!"),
  cizim="Ali bilgisayar başında; annenin çağrısı.", beceri="diyalog yazma")
