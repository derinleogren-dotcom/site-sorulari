# E8.5.W1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Look at Elif's computer screen. She is writing about her Internet habits.",
  [p("a", "Complete her sentence: \"I usually ____ online after school.\"", "I usually do my homework online after school.", 2, "Uygun eylem: 2 puan.", "Anlaşılır ama hatalı: 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE more sentence about how often she chats with friends. Use a frequency adverb.", "She sometimes chats with her friends.", 2, "Doğru zarf + cümle: 2 puan.", "Zarf var, hata var: 1 puan.", "Yok: 0 puan."),
   p("c", "Write a title for her paragraph.", "My Internet Habits", 1, "Uygun başlık: 1 puan.", "—", "Yok: 0 puan.")],
  "Alışkanlık cümlesi yazma.",
  g=lambda n: bilgisayarda(n, "elif", "ap_yatak_oda", "My Internet Habits: I go online every day. I usually ..."),
  cizim="Elif bilgisayar başında yazıyor.", beceri="paragraf yazma")

O("orta", "grafik", "Look at the graph. It shows how many hours Can spends on each activity online in a week.",
  [p("a", "Write TWO sentences about what Can does most and least online.", "Can watches videos most. He reads news least.", 2, "İki doğru cümle: 2 puan.", "Bir cümle: 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE piece of advice for Can about his Internet use.", "He should spend less time watching videos.", 2, "Uygun öneri: 2 puan.", "Anlaşılır ama hatalı: 1 puan.", "Yok: 0 puan.")],
  "Grafikten paragraf yazma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [10, 6, 4, 2], ["kamera", "bilgisayar", "kitap_acik", "akilli_telefon"], 12, 6, adlar=["videos", "games", "homework", "news"]),
  cizim="Can'ın haftalık çevrimiçi saatleri.", beceri="grafik yorumlama")

O("orta", "metin", "Read the notes of Zeynep.\nNOTES: wake up 7:00 → check messages (always) → online lessons (on weekdays) → games (rarely) → video call with grandma (once a week)",
  [p("a", "Turn the notes into a paragraph of at least FOUR sentences.", "I always check my messages after I wake up. I have online lessons on weekdays. I rarely play games. I have a video call with my grandma once a week.", 4,
     "Dört doğru cümle: 4 puan.", "Her doğru cümle 1 puan.", "Yok: 0 puan."),
   p("b", "Write a closing sentence for the paragraph.", "I think I use the Internet in a useful way.", 1, "Uygun kapanış: 1 puan.", "—", "Yok: 0 puan.")],
  "Notlardan paragraf.", beceri="paragraf yazma")

O("zor", "resim", "Read the messages between Kerem and his mother.",
  [p("a", "Write what the problem is.", "Kerem spends too much time online and goes to bed late.", 2, "Sorun doğru: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan."),
   p("b", "Write Kerem's reply. Promise TWO changes in his habits.", "You are right, Mum. I will turn off my phone at 10 and I will play games only at weekends.", 3,
     "İki değişiklik: 3 puan.", "Bir değişiklik: 2 puan.", "Yok: 0 puan.")],
  "Duruma uygun yanıt yazma.",
  g=lambda n: arama(n, "emre", "anne", "ap_yatak_oda", "ap_salon", None, "It's midnight! You are always online. You never sleep early!"),
  cizim="Annenin mesajı.", beceri="yanıt yazma")

O("orta", "resim", "Look at the pictures I–III. They show Defne's online activities.",
  [p("a", "Write ONE sentence for each picture. Use always, sometimes or never.", "I always learn the guitar online. / I sometimes shop online. / I never play computer games.", 3,
     "Üç doğru cümle: 3 puan.", "Her cümle 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE sentence about your own online habit.", "I usually watch science videos.", 2, "Uygun cümle: 2 puan.", "Hatalı ama anlaşılır: 1 puan.", "Yok: 0 puan.")],
  "Görselden cümle yazma.",
  g=lambda n: adimlar(n, ["gitar", "sepet", "bilgisayar"], adlar=("I", "II", "III")),
  cizim="I gitar, II alışveriş, III bilgisayar oyunu.", beceri="cümle yazma")
