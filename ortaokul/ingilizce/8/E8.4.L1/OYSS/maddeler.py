# E8.4.L1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Listen to (read) the phone call between Can and Elif's mother.",
  [p("a", "Write what Elif's mother means by \"Hold on, please.\"", "She asks Can to wait a moment.", 2,
     "Beklemesini istediğini doğru yazar: 2 puan.", "Yalnızca 'wait' yazar, kişi/bağlam yok: 1 puan.", "Yanlış/boş: 0 puan."),
   p("b", "Write TWO other phrases that the person answering the phone can say.", "Who's calling, please? / I'll get her for you.", 2,
     "İki uygun ifade: 2 puan.", "Bir uygun ifade: 1 puan.", "Yok: 0 puan."),
   p("c", "Write how Can can end the call politely.", "Thank you. Bye for now.", 1, "Uygun kapanış: 1 puan.", "—", "Yok: 0 puan.")],
  "Telefon ifadelerini anlama ve kullanma.",
  g=lambda n: arama(n, "can", "anne", "ap_salon", "ap_mutfak", "Hello, this is Can. Can I speak to Elif, please?", "Hold on, please. She's in her room."),
  cizim="Can salonda, Elif'in annesi mutfakta.", beceri="ifade anlamı")

O("orta", "resim", "Look at the phone message note.",
  [p("a", "Write who called and who the message is for.", "Mr. Toprak called. The message is for Defne.", 2,
     "İki bilgi doğru: 2 puan.", "Bir bilgi doğru: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write what Defne must do and when.", "She must call Mr. Toprak back before 6 p.m.", 2,
     "Eylem + zaman: 2 puan.", "Yalnızca biri: 1 puan.", "Yok: 0 puan."),
   p("c", "Explain the phrase \"call back\" in your own words.", "To phone someone again after they called you.", 1, "Doğru açıklama: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Mesaj notundan bilgi çıkarma.",
  g=lambda n: ilan(n, dict(bg="ap_yatak_oda", nesneler=[("akilli_telefon", 0.85, 0.9, 0.3)]), (0.08, 0.1, 0.62, 0.78),
                   "PHONE MESSAGE\nTo: Defne\nFrom: Mr. Toprak (basketball coach)\nMessage: Please call me back before 6 p.m. The match time has changed."),
  cizim="Telefon mesajı notu.", beceri="not okuma")

O("orta", "grafik", "The graph shows how many phone calls four friends made last week. Listen to (read) Zeynep:\n\"I made more calls than Ali but fewer calls than Defne.\"",
  [p("a", "Write how many calls Zeynep made. Explain your answer.", "Zeynep made 8 calls, because Ali made 5 and Defne made 12.", 3,
     "Doğru sayı + gerekçe: 3 puan.", "Sayı doğru, gerekçe yok: 2 puan.", "Yanlış: 0 puan."),
   p("b", "Write ONE sentence comparing Emre and Ali.", "Emre made more calls than Ali.", 2, "Doğru karşılaştırma: 2 puan.", "Bilgi doğru, yapı hatalı: 1 puan.", "Yok: 0 puan.")],
  "Grafik + karşılaştırma.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [5, 8, 12, 15], ["ali_on_duz", "zeynep_on_duz", "defne_on_duz", "emre_on_duz"], 16, 8, adlar=["Ali", "?", "Defne", "Emre"]),
  cizim="Haftalık arama sayısı; Zeynep '?'.", beceri="grafik yorumlama")

O("zor", "metin", "Listen to (read) the situation.\n\"You call your friend Yusuf, but his sister answers. Yusuf is at football practice. You want him to bring your book to school tomorrow.\"",
  [p("a", "Write the phone conversation between you and Yusuf's sister in at least FOUR lines.",
     "Me: Hello, this is Ece. Can I speak to Yusuf, please? / Sister: Sorry, he's at football practice. Can I take a message? / Me: Yes, please. Can he bring my book to school tomorrow? / Sister: Sure, I'll tell him. Bye!", 4,
     "Selamlaşma + istek + mesaj + kapanış: 4 puan.", "Her uygun satır 1 puan.", "İlgisiz: 0 puan."),
   p("b", "Underline the phrase in your conversation that means \"leave a message\".", "Can I take a message? / Can you give him a message?", 1, "Doğru ifade: 1 puan.", "—", "Yok: 0 puan.")],
  "Telefon görüşmesi kurma.", beceri="diyalog yazma")

O("orta", "resim", "Look at pictures I–III. Each one is a clue to a problem during a phone call: a low battery, a noisy place, or a wrong number (you wanted the pizza shop, but a house answers).",
  [p("a", "Match each picture with ONE problem.", "I: low battery / II: noisy place (market) / III: wrong number", 2,
     "Üç doğru eşleme: 2 puan.", "Bir-iki doğru: 1 puan.", "Hiç: 0 puan."),
   p("b", "Write what you can say in each situation (ONE sentence for each).", "Sorry, my battery is low. I'll call you later. / Can you speak up, please? It's very noisy here. / Sorry, I have the wrong number.", 3,
     "Üç uygun cümle: 3 puan.", "Her uygun cümle 1 puan.", "Yok: 0 puan.")],
  "Telefon sorunlarını tanıma ve uygun ifade.",
  g=lambda n: adimlar(n, ["pil", "sepet", "pizza"], adlar=("I", "II", "III")),
  cizim="I pil, II alışveriş sepeti, III pizza.", beceri="sorun-ifade eşleme")
