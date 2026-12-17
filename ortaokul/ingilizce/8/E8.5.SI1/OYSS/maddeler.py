# E8.5.SI1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Look at Defne's survey card. Imagine you are Defne. Answer the interviewer's questions.",
  [p("a", "How often do you go online?", "I go online every day.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "How long do you spend online?", "I spend about three hours online.", 2, "Doğru ve tam cümle: 2 puan.", "Bilgi doğru, yapı hatalı: 1 puan.", "Yanlış: 0 puan."),
   p("c", "What do you usually do online? Do you shop online?", "I usually make video calls. I sometimes shop online.", 2, "İki bilgi: 2 puan.", "Bir bilgi: 1 puan.", "Yok: 0 puan.")],
  "Karttan alışkanlık anlatma.",
  g=lambda n: ilan(n, dict(bg="ap_sinif"), (0.15, 0.08, 0.7, 0.84),
                   "INTERNET HABITS SURVEY\nName: Defne\nHow often: every day\nHours a day: 3\nFavourite activity: video calls\nOnline shopping: sometimes"),
  cizim="Defne'nin anket kartı.", beceri="alışkanlık anlatma")

O("orta", "metin", "Write answers about YOUR Internet habits.",
  [p("a", "How often do you go online? Use a frequency adverb.", "I usually go online after school.", 2, "Sıklık zarfı doğru: 2 puan.", "Zarf yanlış yerde: 1 puan.", "Yok: 0 puan."),
   p("b", "What do you mostly do online? Write TWO activities.", "I mostly watch videos and chat with my friends.", 2, "İki etkinlik: 2 puan.", "Bir etkinlik: 1 puan.", "Yok: 0 puan."),
   p("c", "Do you think you spend too much time online? Why?", "No, I don't, because I only go online for an hour.", 1, "Görüş + gerekçe: 1 puan.", "—", "Yok: 0 puan.")],
  "Kişisel alışkanlıklar.", beceri="kendini anlatma")

O("orta", "grafik", "The graph shows how many hours Emre spends online on different days.",
  [p("a", "Imagine you are Emre. Write THREE sentences about your Internet habits. Use the graph.",
     "I spend one hour online on Mondays. On Wednesdays I spend two hours. At weekends I spend five hours online.", 3, "Üç doğru cümle: 3 puan.", "Her doğru cümle 1 puan.", "Yok: 0 puan."),
   p("b", "Write a question you can ask Emre about his habits, and his possible answer.", "What do you do online at weekends? — I play games with my cousins.", 2, "Soru + yanıt: 2 puan.", "Biri: 1 puan.", "Yok: 0 puan.")],
  "Grafikle konuşma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [1, 2, 1, 5], ["bilgisayar"] * 4, 6, 6, adlar=["Mon", "Wed", "Fri", "Sat–Sun"]),
  cizim="Emre'nin çevrimiçi saatleri.", beceri="grafikten anlatma")

O("zor", "resim", "Read the conversation between Kerem and Elif. Complete Elif's answers.",
  [p("a", "Write Elif's answers to Kerem's THREE questions.", "Every evening. / About two hours. / I mostly read e-books and do research for school.", 3,
     "Üç uygun yanıt: 3 puan.", "Her uygun yanıt 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE more question Kerem can ask about Elif's Internet habits.", "Do you play online games?", 2, "Uygun soru: 2 puan.", "Hatalı ama anlaşılır: 1 puan.", "Yok: 0 puan.")],
  "Soru-yanıt.",
  g=lambda n: U.sohbet_genis(n, "kerem", "elif", [("sol", "How often do you go online?"), ("sag", "......"), ("sol", "How long do you stay online?"), ("sag", "......"), ("sol", "What do you usually do?"), ("sag", "......")]),
  cizim="Kerem–Elif; yanıtlar boş.", beceri="yanıt yazma")

O("orta", "resim", "Look at the picture. Grandpa Hasan has just started using the Internet.",
  [p("a", "Write THREE questions you can ask Grandpa about his Internet habits.", "How often do you go online? / What do you do online? / Who do you send e-mails to?", 3,
     "Üç uygun soru: 3 puan.", "Her uygun soru 1 puan.", "Yok: 0 puan."),
   p("b", "Write Grandpa's possible answer to ONE of your questions.", "I go online once a week to check my e-mails.", 2, "Uygun yanıt: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan.")],
  "Soru kurma.",
  g=lambda n: bilgisayarda(n, "dede", "ap_salon"),
  cizim="Dede bilgisayar başında.", beceri="soru kurma")
