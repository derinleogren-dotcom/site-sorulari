# E8.4.L2 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Listen to (read) the phone call between Ali and Defne.\n**Ali:** Hi Defne! Do you want to go to the museum on Sunday?\n**Defne:** I'd love to, but I'm visiting my aunt on Sunday. What about Saturday?\n**Ali:** Saturday is fine. Let's meet at the bus stop at ten.",
  [p("a", "Write why Ali is calling Defne.", "He wants to invite her to the museum.", 1, "Doğru amaç: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write why Defne can't go on Sunday.", "Because she is visiting her aunt on Sunday.", 2, "Tam gerekçe: 2 puan.", "Eksik gerekçe: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Complete the plan: Day / Place to meet / Time.", "Saturday / at the bus stop / at ten", 2, "Üç bilgi doğru: 2 puan.", "İki bilgi doğru: 1 puan.", "Bir ya da hiç: 0 puan.")],
  "Telefon konuşmasında planı takip etme.",
  g=lambda n: arama(n, "ali", "defne", "ap_salon", "ap_park", "Do you want to go to the museum on Sunday?", "I'd love to, but I'm visiting my aunt on Sunday."),
  cizim="Ali salonda, Defne parkta.", beceri="plan takibi")

O("orta", "resim", "Listen to (read) the call. Then look at the note Kerem's sister wrote.\n**Mr. Arı:** Hello, this is Mr. Arı, Kerem's music teacher. Please tell Kerem that tomorrow's lesson starts at 2 p.m., not 3 p.m. He should bring his guitar and his notebook.",
  [p("a", "Find TWO mistakes in the note. Write them.", "The time is wrong (it should be 2 p.m.). / He must bring his guitar, not a football.", 2,
     "İki hata: 2 puan.", "Bir hata: 1 puan.", "Yok: 0 puan."),
   p("b", "Rewrite the note correctly.", "Message for Kerem — From: Mr. Arı (music teacher). Lesson: tomorrow at 2 p.m. Bring: guitar and notebook.", 3,
     "Tüm bilgiler doğru: 3 puan.", "Bir bilgi eksik/yanlış: 2 puan; iki: 1 puan.", "Çoğu yanlış: 0 puan.")],
  "Dinlenen ile notu karşılaştırma.",
  g=lambda n: ilan(n, dict(bg="ap_salon", nesneler=[("gitar", 0.86, 0.9, 0.4)]), (0.08, 0.1, 0.62, 0.78),
                   "MESSAGE for Kerem\nFrom: Mr. Arı (music teacher)\nLesson: tomorrow at 3 p.m.\nBring: football and notebook"),
  cizim="Hatalı not; arka planda gitar.", beceri="bilgi karşılaştırma")

O("orta", "grafik", "Zeynep called four friends to ask how many hours they study at the weekend. The graph shows her results. Listen to (read) Zeynep:\n\"Can studies the most. Elif studies two hours less than Can. Emre and Defne study the same.\"",
  [p("a", "Write how many hours Elif studies. Show how you found it.", "Elif studies 4 hours, because Can studies 6 hours.", 2, "Doğru sayı + açıklama: 2 puan.", "Yalnız sayı: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write which bar is WRONG according to Zeynep and correct it.", "Defne's bar is wrong. It should be 3 hours, like Emre.", 3,
     "Hatalı çubuk + doğru değer: 3 puan.", "Hatalı çubuk bulunmuş, değer yok: 1 puan.", "Yanlış: 0 puan.")],
  "Grafik ile dinleneni karşılaştırma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [6, 4, 3, 5], ["can_on_duz", "elif_on_duz", "emre_on_duz", "defne_on_duz"], 7, 7, adlar=["Can", "Elif", "Emre", "Defne"]),
  cizim="Hafta sonu çalışma saatleri; Defne çubuğu hatalı (5).", beceri="grafik yorumlama")

O("zor", "metin", "Listen to (read) the phone call.\n**Receptionist:** Good afternoon, Star Restaurant.\n**Mrs. Kaya:** Hello. I'd like to book a table for four on Friday evening.\n**Receptionist:** I'm afraid we're full on Friday. How about Saturday at 7 p.m.?\n**Mrs. Kaya:** That's fine. My name is Kaya.\n**Receptionist:** Thank you, Mrs. Kaya. See you on Saturday.",
  [p("a", "Fill in the booking form: Name / Number of people / Day / Time.", "Kaya / 4 / Saturday / 7 p.m.", 4, "Dört bilgi doğru: 4 puan.", "Her doğru bilgi 1 puan.", "Hiç: 0 puan."),
   p("b", "Write the phrase the receptionist uses to say 'sorry, no'.", "I'm afraid we're full.", 1, "Doğru ifade: 1 puan.", "—", "Yok: 0 puan.")],
  "Rezervasyon görüşmesini takip etme.", beceri="ayrıntı çıkarma")

O("orta", "resim", "Look at the picture. Emre is calling his friend Can. Can's father answers. Can is at the swimming pool.",
  [p("a", "Write the phone conversation in at least FOUR lines.", "Father: Hello? / Emre: Hello, this is Emre. Can I speak to Can, please? / Father: Sorry, he's at the swimming pool. Can I take a message? / Emre: Yes, please tell him to call me back. Thank you. Bye!", 4,
     "Açılış + istek + durum + mesaj/kapanış: 4 puan.", "Her uygun satır 1 puan.", "İlgisiz: 0 puan."),
   p("b", "Write what Can will probably do when he gets home.", "He will call Emre back.", 1, "Uygun tahmin: 1 puan.", "—", "Yok: 0 puan.")],
  "Telefon konuşmasını kurgulama.",
  g=lambda n: arama(n, "emre", "baba", "ap_yatak_oda", "ap_salon", None, None),
  cizim="Emre odasında telefonda; Can'ın babası salonda telefonda.", beceri="konuşma yazma")
