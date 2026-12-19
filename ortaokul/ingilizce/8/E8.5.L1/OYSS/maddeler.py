# E8.5.L1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Listen to (read) Yusuf in the picture.",
  [p("a", "Write the main idea of Yusuf's talk in ONE sentence.", "Yusuf uses the Internet to learn how to play the guitar.", 2, "Ana fikir doğru: 2 puan.", "Ayrıntı yazılmış: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write TWO details that support the main idea.", "He watches guitar lessons online. / He practises for an hour every day.", 2, "İki ayrıntı: 2 puan.", "Bir ayrıntı: 1 puan.", "Yok: 0 puan."),
   p("c", "Write a title for his talk.", "Learning Guitar Online", 1, "Uygun başlık: 1 puan.", "—", "Yok: 0 puan.")],
  "Ana fikir + destekleyici ayrıntı.",
  g=lambda n: bilgisayarda(n, "yusuf", "ap_yatak_oda", "I don't have a guitar teacher. I watch free guitar lessons online and practise for an hour every day. Now I can play five songs!", ek_nesne=[("gitar", 0.82, 0.95, 0.4)]),
  cizim="Yusuf bilgisayar başında, yanında gitar.", beceri="ana fikir")

O("orta", "metin", "Listen to (read) the radio programme.\n\"Many families now have 'no-screen evenings'. On these evenings, they turn off their phones, computers and TVs. Instead, they cook together, play board games or go for a walk. Parents say they talk to their children more on these evenings.\"",
  [p("a", "Write what the programme is mainly about.", "Families who have evenings without screens.", 2, "Ana konu: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write THREE things families do on these evenings.", "They cook together, play board games and go for a walk.", 3, "Üç etkinlik: 3 puan.", "Her etkinlik 1 puan.", "Yok: 0 puan.")],
  "Ana fikir + ayrıntı.", beceri="ana fikir")

O("orta", "grafik", "Listen to (read) the class report and look at the graph.\n\"We asked our class how many hours they spend online on Saturdays. Most students spend 3 hours online. Only a few spend more than 5 hours.\"",
  [p("a", "Write the main finding of the report in ONE sentence.", "Most students spend 3 hours online on Saturdays.", 2, "Doğru bulgu: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write how many students spend 1 hour and how many spend more than 5 hours online.", "4 students spend 1 hour; 2 students spend more than 5 hours.", 2, "İki sayı: 2 puan.", "Bir sayı: 1 puan.", "Yok: 0 puan."),
   p("c", "Write your own answer to the survey question.", "I spend about two hours online on Saturdays.", 1, "Uygun cümle: 1 puan.", "—", "Yok: 0 puan.")],
  "Grafikle ana bulgu.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [4, 12, 6, 2], ["bilgisayar"] * 4, 14, 7, adlar=["1 h", "3 h", "5 h", "5+ h"]),
  cizim="Cumartesi çevrimiçi saatler.", beceri="ana bulgu")

O("zor", "resim", "Listen to (read) Defne and Ali on the phone.",
  [p("a", "Write what the conversation is mainly about.", "Ali got a message from a stranger who asked for his address.", 2, "Ana konu: 2 puan.", "Kısmen: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write Defne's advice and explain why it is good advice.", "She tells him not to answer and to tell his parents, because strangers online can be dangerous.", 3,
     "Öneri + gerekçe: 3 puan.", "Yalnız öneri: 2 puan.", "Yok: 0 puan.")],
  "Konuşmanın ana fikri ve öneri.",
  g=lambda n: arama(n, "ali", "defne", "ap_yatak_oda", "ap_salon", "Defne, a stranger sent me a message online. He wants my home address!", "Don't answer him! Tell your parents right now."),
  cizim="Ali odasında, Defne salonda.", beceri="ana fikir")

O("orta", "resim", "Look at the pictures I–III. Each one shows the topic of a short talk.\nTalk 1: \"I talk to my cousin in Germany every Sunday. We can see each other on the screen.\"\nTalk 2: \"I read the news online every morning before school.\"\nTalk 3: \"I buy my school books on a website. It's cheaper.\"",
  [p("a", "Match each talk with a picture (I, II or III).", "Talk 1: II (video call) / Talk 2: III (news) / Talk 3: I (shopping)", 3,
     "Üç doğru eşleme: 3 puan.", "Her doğru eşleme 1 puan.", "Hiç: 0 puan."),
   p("b", "Write ONE sentence about your own favourite Internet activity.", "I like watching science videos online.", 2, "Uygun cümle: 2 puan.", "Hatalı ama anlaşılır: 1 puan.", "Yok: 0 puan.")],
  "Konu eşleme.",
  g=lambda n: adimlar(n, ["sepet", "kamera", "kitap_acik"], adlar=("I", "II", "III")),
  cizim="I sepet, II kamera, III kitap.", beceri="konu eşleme")
