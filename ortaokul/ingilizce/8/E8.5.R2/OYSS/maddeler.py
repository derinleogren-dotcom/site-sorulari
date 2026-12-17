# E8.5.R2 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Look at the poster.",
  [p("a", "Write the date, the time and the place of the event.", "12 May / 2 p.m. – 5 p.m. / City Library", 3, "Üç bilgi: 3 puan.", "Her bilgi 1 puan.", "Yok: 0 puan."),
   p("b", "Write who can join and how much it costs.", "Students aged 12–16 can join. It's free.", 2, "İki bilgi: 2 puan.", "Bir: 1 puan.", "Yok: 0 puan.")],
  "Afişten özel bilgi.",
  g=lambda n: ilan(n, dict(bg="ap_kutuphane", nesneler=[("bilgisayar", 0.86, 0.92, 0.25)]), (0.06, 0.06, 0.66, 0.88),
                   "INTERNET SAFETY WORKSHOP\nDate: 12 May\nTime: 2 p.m. – 5 p.m.\nPlace: City Library\nFor students aged 12–16\nFree"),
  cizim="Atölye afişi.", beceri="bilgi tarama")

O("orta", "metin", "Read the text.\n\"YouTube started in 2005. The first video was only 19 seconds long, and it was about elephants at a zoo. Today, people watch more than one billion hours of videos on YouTube every day.\"",
  [p("a", "Write THREE pieces of specific information from the text.", "It started in 2005. / The first video was 19 seconds long. / It was about elephants at a zoo.", 3,
     "Üç bilgi: 3 puan.", "Her bilgi 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE question that the text does NOT answer.", "Who made the first video?", 2, "Uygun soru: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan.")],
  "Özel bilgi bulma.", beceri="bilgi tarama")

O("orta", "grafik", "The graph shows how many students used the school's online library each month.",
  [p("a", "Write in which month the most students used it and how many.", "In March. 400 students used it.", 2, "Ay + sayı: 2 puan.", "Biri: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write how many more students used it in March than in January.", "300 more students.", 2, "Doğru: 2 puan.", "İşlem hatası: 1 puan.", "Yok: 0 puan."),
   p("c", "Write ONE possible reason for the change.", "Maybe there were exams in March.", 1, "Uygun neden: 1 puan.", "—", "Yok: 0 puan.")],
  "Grafikten bilgi.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [100, 250, 400, 300], ["e_kitap"] * 4, 450, 9, adlar=["Jan", "Feb", "Mar", "Apr"]),
  cizim="Aylık çevrimiçi kütüphane kullanımı.", beceri="grafik okuma")

O("zor", "resim", "Read the messages between Can and an online shop.",
  [p("a", "Write what Can ordered, when he ordered it and when it will arrive.", "A keyboard / on Tuesday / on Saturday", 3, "Üç bilgi: 3 puan.", "Her bilgi 1 puan.", "Yok: 0 puan."),
   p("b", "Write Can's reply to the last message.", "Great, thank you very much!", 2, "Uygun yanıt: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan.")],
  "Mesajdan bilgi.",
  g=lambda n: U.sohbet_genis(n, "can", "ogrt_k", [("sol", "Hello, I ordered a keyboard on Tuesday. When will it arrive?"), ("sag", "We sent it today. It will arrive on Saturday."), ("sol", "......")]),
  cizim="Can–mağaza mesajı.", beceri="bilgi tarama")

O("orta", "resim", "Look at the information about the app 'PlanetQuiz'.",
  [p("a", "Write the price, the size and the age of the app.", "Free / 80 MB / 8+", 3, "Üç bilgi: 3 puan.", "Her bilgi 1 puan.", "Yok: 0 puan."),
   p("b", "Would you download this app? Write ONE reason.", "Yes, because it's free and I like space.", 2, "Görüş + gerekçe: 2 puan.", "Biri: 1 puan.", "Yok: 0 puan.")],
  "Bilgi kartı tarama.",
  g=lambda n: ilan(n, dict(bg="ap_yatak_oda", nesneler=[("akilli_telefon", 0.86, 0.9, 0.35)]), (0.08, 0.08, 0.64, 0.84),
                   "PlanetQuiz - Space Games\nRating: 4.8 / 5\nSize: 80 MB\nAge: 8+\nPrice: FREE"),
  cizim="Uygulama kartı.", beceri="bilgi tarama")
