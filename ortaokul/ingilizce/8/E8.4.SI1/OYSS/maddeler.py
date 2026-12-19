# E8.4.SI1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))
BOS = "______________"

O("kolay", "resim", "Look at the picture. Defne calls Ali's house. Ali's father answers. Ali is at the swimming pool.",
  [p("a", "Write what Ali's father says in the empty box.", "Sorry, he's at the swimming pool. Can I take a message?", 2,
     "Durum + uygun teklif: 2 puan.", "Yalnızca durum: 1 puan.", "Uygunsuz: 0 puan."),
   p("b", "Write Defne's answer. She wants Ali to call her back.", "Yes, please. Can you tell him to call me back?", 2, "Uygun istek: 2 puan.", "Anlaşılır ama hatalı: 1 puan.", "Yok: 0 puan."),
   p("c", "Write how Defne ends the call.", "Thank you. Bye!", 1, "Uygun kapanış: 1 puan.", "—", "Yok: 0 puan.")],
  "Telefonda soru-yanıt.",
  g=lambda n: arama(n, "defne", "baba", "ap_salon", "ap_salon", "Hello, this is Defne. Can I speak to Ali, please?", BOS),
  cizim="Defne arıyor; Ali'nin babası (boş balon).", beceri="yanıt yazma")

O("orta", "resim", "Look at the information about the swimming course. You want to join it. Call the sports centre.",
  [p("a", "Write THREE questions to ask on the phone about the course.", "When does the course start? / How much is it? / What should I bring?", 3,
     "Üç uygun soru: 3 puan.", "Her uygun soru 1 puan.", "Yok: 0 puan."),
   p("b", "Write the receptionist's answer to ONE of your questions, using the information.", "It starts on 5 July. / It costs 500 liras. / Bring a swimsuit and a towel.", 2,
     "Bilgiye uygun yanıt: 2 puan.", "Kısmen doğru: 1 puan.", "Yanlış: 0 puan.")],
  "Bilgi almak için soru sorma.",
  g=lambda n: ilan(n, dict(bg="ap_sahil"), (0.1, 0.1, 0.8, 0.78),
                   "SWIMMING COURSE\nStarts: 5 July\nDays: Monday and Wednesday, 10 a.m.\nPrice: 500 liras\nBring: swimsuit and towel\nCall: 0212 333 44 55"),
  cizim="Yüzme kursu ilanı.", beceri="soru sorma")

O("orta", "grafik", "Your friend calls you and asks about your class survey. The graph shows how many students in your class like each kind of film.",
  [p("a", "Answer your friend's question: \"Which kind of film is the most popular?\"", "Comedy is the most popular. 12 students like it.", 2,
     "Tür + sayı: 2 puan.", "Yalnız tür: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Answer: \"How many students like science fiction films?\"", "Four students like them.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Ask your friend ONE question about his class survey.", "Which kind of film is the most popular in your class?", 2, "Uygun soru: 2 puan.", "Dilbilgisi hatalı ama anlaşılır: 1 puan.", "Yok: 0 puan.")],
  "Grafiğe dayalı soru-yanıt.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [12, 8, 6, 4], ["kek", "aslan", "kitap_acik", "teleskop"], 14, 7, adlar=["comedy", "animal", "drama", "sci-fi"]),
  cizim="Film türleri anketi.", beceri="grafik + yanıt")

O("zor", "metin", "Write a phone conversation. You call a restaurant to book a table for your family. Use the information:\n- Day: Saturday\n- Time: 8 p.m.\n- People: 5\n- The restaurant is full at 8, but has a table at 9.",
  [p("a", "Write the conversation in at least SIX lines.",
     "R: Good evening, Lezzet Restaurant. / You: Hello, I'd like to book a table for five on Saturday at 8 p.m. / R: I'm afraid we're full at 8. Is 9 OK? / You: Yes, that's fine. / R: What's your name, please? / You: It's Kaya. Thank you!", 5,
     "Altı uygun satır, tüm bilgiler: 5 puan.", "Her uygun satır ~1 puan (en çok 4).", "İlgisiz: 0 puan.")],
  "Telefonda rezervasyon görüşmesi.", beceri="diyalog yazma")

O("orta", "resim", "Look at the picture. Elif calls Kerem. He can't talk now because he is in the library.",
  [p("a", "Write what Kerem says to Elif.", "Sorry Elif, I'm in the library. I can't talk now. Can I call you back later?", 3,
     "Durum + gerekçe + öneri: 3 puan.", "İkisi: 2 puan; biri: 1 puan.", "Yok: 0 puan."),
   p("b", "Write Elif's answer.", "Sure, no problem. Talk to you later.", 2, "Uygun yanıt: 2 puan.", "Anlaşılır ama eksik: 1 puan.", "Yok: 0 puan.")],
  "Kibar erteleme.",
  g=lambda n: arama(n, "elif", "emre", "ap_park", "ap_kutuphane", "Hi Kerem! Are you free to talk?", BOS),
  cizim="Elif parkta; Kerem (Emre figürü) kütüphanede.", beceri="erteleme yanıtı")
