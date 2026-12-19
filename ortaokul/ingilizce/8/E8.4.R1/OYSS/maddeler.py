# E8.4.R1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Read the text messages between Ali and Kerem.",
  [p("a", "Write why Kerem didn't answer Ali's call.", "Because he was at the cinema and his phone was on silent.", 2, "Tam gerekçe: 2 puan.", "Eksik: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write what Ali wants Kerem to do.", "He wants Kerem to bring his football to school tomorrow.", 2, "Doğru istek: 2 puan.", "Eksik: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Find a phone word in the messages and write its meaning.", "silent: no sound", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Mesajları anlama.",
  g=lambda n: U.sohbet_genis(n, "ali", "kerem", [("sol", "Kerem, I called you twice. Why didn't you answer?"), ("sag", "Sorry! I was at the cinema. My phone was on silent."), ("sol", "No problem. Can you bring my football to school tomorrow?"), ("sag", "Sure, I will!")]),
  cizim="Ali–Kerem mesajları.", beceri="ayrıntı")

O("orta", "metin", "Read the text.\n\"Before mobile phones, people used phone boxes in the streets. You needed coins or a phone card to make a call. Today, there are not many phone boxes because almost everyone has a mobile phone. Some old phone boxes are now small libraries!\"",
  [p("a", "Write TWO things people needed to use a phone box.", "Coins and a phone card.", 2, "İki bilgi: 2 puan.", "Bir bilgi: 1 puan.", "Yok: 0 puan."),
   p("b", "Write why there are not many phone boxes today.", "Because almost everyone has a mobile phone.", 2, "Doğru gerekçe: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Write what some old phone boxes are used for now.", "They are used as small libraries.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Kısa metinden bilgi çıkarma.", beceri="ayrıntı")

O("orta", "grafik", "Read the text and look at the graph.\n\"Our class did a survey: how many hours do students use their phones every day? 10 students use them for 1 hour, 8 students for 2 hours, 5 students for 3 hours, and 2 students for more than 3 hours.\"",
  [p("a", "One bar in the graph is WRONG. Write which bar and its correct value.", "The '2 hours' bar is wrong. It should be 8.", 3, "Çubuk + doğru değer: 3 puan.", "Yalnız çubuk: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write how many students there are in the class.", "There are 25 students.", 2, "Doğru toplam: 2 puan.", "İşlem hatası: 1 puan.", "Yok: 0 puan.")],
  "Metin-grafik karşılaştırma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [10, 6, 5, 2], ["akilli_telefon"] * 4, 12, 6, adlar=["1 h", "2 h", "3 h", "3+ h"]),
  cizim="Günlük telefon saati anketi; 2 saat çubuğu hatalı (6).", beceri="karşılaştırma")

O("zor", "resim", "Read the notice at the school entrance.",
  [p("a", "Write THREE rules from the notice in your own words.", "You must turn off your phone in lessons. / You can't take photos in class. / You can use your phone in the garden at break.", 3,
     "Üç kural: 3 puan.", "Her kural 1 puan.", "Yok: 0 puan."),
   p("b", "Write what happens if a student breaks the rules.", "The teacher keeps the phone until the end of the day.", 2, "Doğru: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan.")],
  "Bildiri anlama.",
  g=lambda n: ilan(n, dict(bg="ap_okul_bahce"), (0.1, 0.06, 0.8, 0.84),
                   "PHONE RULES\n1. Turn off your phone in lessons.\n2. Don't take photos in class.\n3. You can use your phone in the garden at break.\nIf you break the rules, your teacher will keep your phone until the end of the day."),
  cizim="Okul telefon kuralları.", beceri="kural anlama")

O("orta", "resim", "Look at the voicemail note for Zeynep.",
  [p("a", "Write who called and why.", "Ms. Tan from the library called because Zeynep's book is ready.", 2, "Kişi + neden: 2 puan.", "Biri: 1 puan.", "Yok: 0 puan."),
   p("b", "Write a short text message from Zeynep to Ms. Tan. Say when she will come.", "Hello Ms. Tan, thank you! I'll come to the library on Friday after school. Zeynep", 3,
     "Uygun mesaj + zaman + will: 3 puan.", "Eksik öğe: 1-2 puan.", "Yok: 0 puan.")],
  "Sesli mesajı anlayıp yanıt.",
  g=lambda n: ilan(n, dict(bg="ap_kutuphane", nesneler=[("akilli_telefon", 0.86, 0.9, 0.3)]), (0.06, 0.1, 0.66, 0.8),
                   "VOICEMAIL\n\"Hi Zeynep, this is Ms. Tan from the city library.\nThe book you asked for is ready.\nYou can collect it this week.\""),
  cizim="Kütüphane sesli mesajı.", beceri="yanıt yazma")
